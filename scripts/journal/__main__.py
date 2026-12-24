"""
Entry point for the daily trade journal.

    python3 -m scripts.journal                     fetch -> reconcile -> risk -> report -> write
    python3 -m scripts.journal --date 2026-08-14
    python3 -m scripts.journal pull                broker pull only
    python3 -m scripts.journal recommend           deploy card for the NEXT session
    python3 -m scripts.journal recommend --as-of 2026-08-15   replay a past morning
    python3 -m scripts.journal recommend --no-persist         print it, record nothing
    python3 -m scripts.journal --offline           read portfolio/input/ only, no network
    python3 -m scripts.journal --from-raw <path>   replay a past pull, no network
    python3 -m scripts.journal --dry-run           write nothing; show what it would write
    python3 -m scripts.journal --no-llm            deterministic only
    python3 -m scripts.journal --quiet             print nothing; Drive holds the output
    python3 -m scripts.journal pull-page           fetch the latest page back from Drive
    python3 -m scripts.journal relabel             P1 label-fix diagnostic; journal/trades.csv
    python3 -m scripts.journal relabel --csv PATH  same, against a different trades CSV
    python3 -m scripts.journal repair              dry-run the TradeJournal row repair
                                                   (--merge-drive, --apply: lib/repair.py)

`relabel` is OFFLINE-ONLY and PRINT-ONLY (see `scripts/journal/lib/relabel.py`):
it says which already-journalled rows the 2026-09-07 CLOSE-orientation fix
would relabel, and touches no network and no CSV. It bypasses the flags below
entirely — dispatched before argument parsing, so `--csv` is its own and not
one of this module's.

WHERE THE OUTPUT GOES. Locally, `journal/` and `site/`. With
JOURNAL_DRIVE_FOLDER_ID set, every artefact is ALSO mirrored to that private
Drive folder — reports and deploy cards grouped one file per month, broker pulls
one line per month's JSONL, the three append-only archives whole. That mirror is
what lets this pipeline run somewhere its disk does not survive the run, and the
archives round-trip (pulled before the writers, pushed after) so generations keep
counting across machines. `--quiet` goes further and prints NOTHING: the report
and the card are written and uploaded but never put on stdout, for a run whose
log other people can read. See `scripts/journal/lib/drive_sync.py`.

DATA SOURCE. Flex, and only Flex — a statement fetched with `IBKR_FLEX_TOKEN`
by default, or read off disk with `--offline`. It needs no local software and
no daily login, which is the whole reason it is the transport; what it costs is
greeks (enriched from Barchart) and NetLiquidation (`JOURNAL_NET_LIQUIDATION`
in .env; `--net-liq` overrides it for one run).

THE CARD'S TIME BOUND. `recommend` is built AS OF a date (default today) and may
read nothing published after it — not a later analysis session, not a later
broker pull. Analysis older than RECOMMENDATION_MAX_AGE_DAYS is refused unless
`--allow-stale`; analysis dated AFTER the as-of date is refused unconditionally,
because that is lookahead rather than staleness. Every card is recorded to the
Recommendations tab and journal/recommendations.csv, append-only.

EXIT CODES. 0 success; 2 a usage/config problem, INCLUDING a broker pull this
pipeline will not stand behind, and an analysis book too old (or too new) to
build a deploy card from — an OpenPositions statement that declares a flat
book while the fills say otherwise is refused rather than journalled. A journal
recording an empty day because a source came back empty looks exactly like a day
you chose not to trade, and nothing about it prompts a second look. 3 the broker
refused us: a bad token, an unknown query, or the Flex Web Service's per-token
rate limit (error 1018), which a default run now meets far more often than the
old read-from-disk one did. 4 the Drive mirror failed on a `--quiet` run, which
means the output went nowhere at all — the local files are still written, but
re-run it or read them off this machine. 5 Barchart refused the login and
JOURNAL_GREEKS_REQUIRED was set (see config.py) — a CI workflow's signal to
retry on a fresh runner rather than journal without greeks; unset, the same
refusal degrades to a greeks-less journal and exits 0 instead.
"""

from __future__ import annotations

import argparse
import logging
import sys
from datetime import date, timedelta
from pathlib import Path

from dotenv import load_dotenv

from lib.barchart.session import BARCHART_AUTH_EXIT_CODE, BarchartAuthError
from lib.ibkr.flex import FlexError

from . import s03_risk as risk
from . import s04a_report as report
from . import s05_writer as writer
from . import s05b_bookwriter as bookwriter
from .lib import analysis, book, drive_sync, flexparse, rawpull
from .config import (CARDS_DIR, DRIVE_FOLDER_ENV, FLEX_INPUT_DIR,
                     FLEX_INPUT_GLOB, GREEKS_REQUIRED_ENV, NET_LIQUIDATION_ENV,
                     RAW_DIR, REPORTS_DIR, ROOT, SITE_DIR, BookContext)

# Repo convention: the entry point loads .env (see scripts/build_baseline.py,
# scripts/auth_drive.py). Without this, IBKR_FLEX_TOKEN / the two query ids /
# IBKR_ACCOUNT_ID / TRADE_JOURNAL_SPREADSHEET_ID never reach os.environ, and the
# default (fetching) run fails as though no token had ever been configured.
load_dotenv(ROOT / ".env")

log = logging.getLogger("journal")

EXIT_USAGE = 2
EXIT_BROKER = 3
EXIT_DRIVE = 4
# Shared with every Barchart-touching scraper (lib/barchart/session.py::
# BARCHART_AUTH_EXIT_CODE) — a CI workflow greps for this exact number to tell
# "Barchart refused the login" apart from any other failure and retry on a
# fresh runner. Only reachable with JOURNAL_GREEKS_REQUIRED set (config.py);
# otherwise a refused login degrades to a greeks-less journal instead (see
# s01_pull.py::pull_flex) and this code is never returned.
EXIT_BARCHART_AUTH = BARCHART_AUTH_EXIT_CODE

# The Flex service's own code for "you have asked for too many statements".
# Named because the remedy is nothing like the other failures': wait, then
# re-run. Nothing is misconfigured.
FLEX_RATE_LIMITED = 1018


def _parse_args(argv=None):
    p = argparse.ArgumentParser(
        prog="python3 -m scripts.journal",
        description="Daily trade journal: what you traded, what proposed it, what you now hold.")
    p.add_argument("command", nargs="?", default="run",
                   choices=["run", "pull", "recommend", "pull-page"],
                   help="run (default) | pull | recommend | pull-page")
    p.add_argument("--date", help="session to journal (YYYY-MM-DD); default today")
    p.add_argument("--from-raw", metavar="PATH",
                   help="replay an existing broker pull instead of calling the API")
    p.add_argument("--account", help="IBKR account id (default: IBKR_ACCOUNT_ID)")

    src = p.add_argument_group(
        "data source",
        "Flex, fetched with IBKR_FLEX_TOKEN by default: no local gateway, no daily "
        "browser login. It carries no greeks (Barchart fills them in) and no equity "
        "(see --net-liq).")
    src.add_argument("--from-flex", nargs="+", metavar="CSV",
                     help=f"Flex export file(s) to net the open book from; defaults to "
                          f"every {FLEX_INPUT_GLOB} in {FLEX_INPUT_DIR.name}/, which the "
                          "fetched statement is netted together with. Naming files here "
                          "implies --offline unless --flex-web is also passed")
    src.add_argument("--from-flex-positions", metavar="CSV",
                     help="Flex OpenPositions export; when given, the open book is "
                          "READ from it (a declared book) instead of reconstructed "
                          "by netting --from-flex fills, and the netted book "
                          "becomes a cross-check instead. Also implies --offline")
    src.add_argument("--flex-web", action=argparse.BooleanOptionalAction, default=None,
                     help="fetch the statement with IBKR_FLEX_TOKEN/"
                          "IBKR_FLEX_QUERY_TRADES_ID (and "
                          "IBKR_FLEX_OPEN_POSITIONS_QUERY_ID if set). On by default; "
                          "--no-flex-web reads only what is on disk")
    # SUPPRESS so this alias contributes no default of its own — the tri-state
    # (None = "decide from whether files were named") belongs to --flex-web.
    src.add_argument("--offline", dest="flex_web", action="store_false",
                     default=argparse.SUPPRESS,
                     help="alias for --no-flex-web: touch no broker network at all")
    src.add_argument("--net-liq", type=float, metavar="USD",
                     help=f"account equity for the exposure caps. A Flex trades query "
                          f"carries none; without it (or ${NET_LIQUIDATION_ENV}) the caps "
                          "report 'not evaluable' rather than guessing")
    src.add_argument("--no-greeks", action="store_true",
                     help="skip the Barchart greek fetch; positions stay unpriced and "
                          "the exposure totals are reported as a floor")
    rc = p.add_argument_group(
        "recommend",
        "The deploy card's time bound. Every card is built AS OF a date and may "
        "never read anything published after it.")
    rc.add_argument("--as-of", metavar="YYYY-MM-DD",
                    help="the day the card stands on (default today). Bounds BOTH the "
                         "analysis session and the broker book. Pair it with --date to "
                         "replay a past morning honestly: --date alone leaves as-of at "
                         "today, so an old session is correctly refused as stale")
    rc.add_argument("--allow-stale", action="store_true",
                    help="build the card even though the analysis is past the max-age "
                         "bound. Marked as stale on the card and on every persisted row. "
                         "Does NOT permit a session dated after --as-of; that is "
                         "lookahead and is always refused")
    rc.add_argument("--no-persist", action="store_true",
                    help="print the deploy card but record it nowhere")
    p.add_argument("--dry-run", action="store_true",
                   help="compute and report, but write nothing. (For `run` this also "
                        "skips saving the broker pull; for `recommend` it means the "
                        "card is printed and not recorded.)")
    p.add_argument("--no-llm", action="store_true", help="skip the judgment pass entirely")
    p.add_argument("--no-sheets", action="store_true", help="write the local CSV only")
    p.add_argument("--no-page", action="store_true", help="skip the HTML page")
    p.add_argument("--page-only", action="store_true",
                   help="rebuild the report and page from the newest pull; write nothing else")
    p.add_argument("--quiet", action="store_true",
                   help="print no report and no card — for a run whose log is "
                        f"readable by others; needs {DRIVE_FOLDER_ENV}")
    p.add_argument("--no-drive", action="store_true",
                   help="skip the Drive mirror even when it is configured")
    p.add_argument("-v", "--verbose", action="store_true")
    return p.parse_args(argv)


def _setup_logging(verbose: bool) -> None:
    logging.basicConfig(
        level=logging.DEBUG if verbose else logging.INFO,
        format="%(levelname)s %(name)s: %(message)s", stream=sys.stderr)


def _latest_raw():
    """Newest pull on disk, for --page-only / a --from-raw with no path."""
    pulls = sorted(RAW_DIR.glob("ibkr-*.json")) if RAW_DIR.exists() else []
    return pulls[-1] if pulls else None


def _raw_on_or_before(session: str):
    """Newest pull whose trade_date is NOT AFTER `session`, or None.

    The deploy card's book picker, and the reason it exists is that
    `_latest_raw()` is a lookahead the moment you plan anything but today:
    ranking a past session against the newest pull on disk shows the card
    positions that were opened after that session, then reports cap headroom
    and duplicate exposure against them.

    The filename carries the trade date (`pull.raw_path`), so it prefilters
    cheaply — but the filename is a CONVENIENCE and `raw["trade_date"]` is the
    truth, so each candidate is confirmed after loading and skipped if the two
    disagree.
    """
    if not RAW_DIR.exists():
        return None
    for path in sorted(RAW_DIR.glob("ibkr-*.json"), reverse=True):
        stamp = path.stem.split("-")
        if len(stamp) >= 4 and "-".join(stamp[1:4]) > session:
            continue
        try:
            raw = rawpull.load(path)
        except Exception as exc:  # noqa: BLE001 - a bad pull is not this step's problem
            log.warning("Skipping unreadable pull %s (%s)", path.name, exc)
            continue
        trade_date = str(raw.get("trade_date") or "")
        if trade_date and trade_date > session:
            log.debug("Skipping %s — its trade_date %s is after the session %s",
                      path.name, trade_date, session)
            continue
        return path, raw
    return None


def _book_context(session: str):
    """`(book_risk, net_liq, provenance)` for a deploy card's session.

    Falls back to an EMPTY book rather than a newer one. That degradation is
    deliberate and must stay visible downstream: `rank()` derives duplicate
    exposure from the open book, so an empty book makes every candidate look
    un-duplicated. `provenance["evaluable"]` is what lets the card and the
    persisted rows say "not checked" instead of "clear".
    """
    found = _raw_on_or_before(session)
    if found is None:
        log.warning("No broker pull dated on or before %s — ranking WITHOUT cap "
                    "headroom or duplicate-exposure checks (they will be reported "
                    "as not evaluated, never as clear)", session)
        return risk.BookRisk(), None, {
            "evaluable": False, "source": "", "as_of": "",
            "note": "No broker pull dated on or before this session was available."}

    path, raw = found
    # Mark the book AT THE SESSION, not at date.today(): `as_of` drives DTE and
    # the expired-contract drop in book.open_positions, so today's date would
    # stamp a past-session card with today's DTE. cmd_run has always done this.
    book_risk, _, _ = _build_book(raw, date.fromisoformat(session))
    return book_risk, raw.get("net_liquidation"), {
        "evaluable": True, "source": path.name,
        "as_of": str(raw.get("trade_date") or ""), "note": ""}


def _use_web_service(args) -> bool:
    """Whether this invocation fetches, or reads only what is on disk.

    Fetching is the default: the exports in `portfolio/input/` go stale the
    moment a fill lands, and a journal quietly built from last month's book is
    the failure this pipeline exists to avoid. Naming files, though, is a
    statement of intent — an offline replay of a specific export — so it turns
    the fetch OFF unless `--flex-web` says otherwise explicitly.
    """
    if args.flex_web is not None:
        return args.flex_web
    return not (args.from_flex or args.from_flex_positions)


def _fetch(args) -> dict:
    """Get a pull from Flex, the pipeline's one transport — see _parse_args."""
    from . import s01_pull as pull_mod

    return pull_mod.pull_flex(
        args.from_flex, trade_date=args.date, net_liquidation=args.net_liq,
        account_id=args.account, use_web_service=_use_web_service(args),
        enrich=not args.no_greeks, positions_source=args.from_flex_positions,
        # Keep the fetched statements beside the pull, so a parse that goes
        # wrong can still be looked at afterwards. Never in a dry run.
        statement_dir=None if args.dry_run else RAW_DIR)


def _load_raw(args) -> dict:
    """Get a validated pull, from disk or from the broker."""
    if args.from_raw:
        return rawpull.load(args.from_raw)
    if args.page_only:
        latest = _latest_raw()
        if latest is None:
            raise SystemExit("--page-only needs an existing pull in journal/raw/ — run a pull first")
        log.info("Rebuilding from %s", latest)
        return rawpull.load(latest)

    raw = _fetch(args)
    if not args.dry_run:
        from . import s01_pull as pull_mod
        raw["_path"] = str(pull_mod.save(raw))
    return raw


def _cap_book_context(as_of: str):
    """`(book_risk, provenance)` for the open-position cap.

    Bounded by the card's AS-OF date, not its analysis session. `_book_context`
    marks the book at the session because duplicate exposure and DTE are read
    against the plays of that session. The cap asks a different question: how
    many positions are open on the day the operator deploys. A pull taken
    between the session and the as-of date answers that better, and it is still
    not lookahead, because nothing after the as-of date is read.

    `provenance["caveat"]` names anything that makes the count unreliable: a
    pull much older than the card, a book rebuilt from fills, or a pull that
    carries warnings. The count is still applied; the card prints the caveat.
    """
    from . import s06_recommend as rec

    found = _raw_on_or_before(as_of)
    if found is None:
        return risk.BookRisk(), {"evaluable": False, "as_of": "", "caveat": ""}
    _, raw = found
    book_risk, _, _ = _build_book(raw, date.fromisoformat(as_of))

    caveats = []
    pulled = str(raw.get("pulled_at_utc") or raw.get("trade_date") or "")[:10]
    try:
        age = (date.fromisoformat(as_of) - date.fromisoformat(pulled)).days
    except ValueError:
        age = None
    if age is None:
        caveats.append("The pull carries no usable date, so its age is unknown.")
    elif age > rec.POSITION_CAP_MAX_PULL_AGE_DAYS:
        caveats.append(f"The pull is {age} days older than this card. Positions "
                       "opened or closed since then are not counted.")
    if raw.get("book_reconstructed", True):
        caveats.append("The book was rebuilt from fills, not declared by the "
                       "broker, so it can miss a position.")
    n_warn = len(raw.get("book_warnings") or [])
    if n_warn:
        caveats.append(f"The pull carries {n_warn} book warning(s).")
    return book_risk, {"evaluable": True, "as_of": str(raw.get("trade_date") or ""),
                       "caveat": " ".join(caveats)}


def _build_book(raw: dict, as_of: date):
    """Open positions marked for exposure, plus the caps they are judged against.

    A missing NetLiquidation does not abort the run — the journal itself is still
    worth writing. It degrades the exposure section to 'not evaluable' and says
    so, rather than inventing an equity figure to divide by. It does NOT skip
    `risk.assess()` — passing `caps=None` still runs the real totals (net,
    gross, per-ticker delta-notional), and only the breach check is skipped.
    Building a `BookRisk` by hand here used to leave those totals at their
    0.0 dataclass default with real priced positions sitting alongside them,
    which the report printed as a flat book it was not.
    """
    greeks = rawpull.greeks_map(raw)
    positions, notes = book.open_positions(raw, greeks, as_of=as_of)
    net_liq = raw.get("net_liquidation")
    caps = None
    if net_liq is None:
        log.error("No NetLiquidation in the pull — exposure caps cannot be evaluated")
        notes.append("NetLiquidation missing from the broker pull — the exposure caps could "
                     "not be evaluated. Position deltas below are still real.")
    else:
        caps = risk.load_caps(net_liq)
    return risk.assess(positions, caps), positions, notes


def _drive_on(args) -> bool:
    """Whether this run mirrors to Drive. A dry run never does — it writes
    nothing locally either, and a mirror of nothing is a lie about what ran."""
    return not args.dry_run and not args.no_drive and drive_sync.enabled()


def _drive_pull(args) -> None:
    """Restore the append-only archives BEFORE the writers read them.

    Never fatal: an archive that could not be restored costs generation
    continuity, not the run. It IS logged as an error, because a run that
    silently restarts every generation at 1 is the failure this whole mirror
    exists to prevent.
    """
    if not _drive_on(args):
        return
    try:
        log.info("Drive archives: %s", drive_sync.pull_archives())
    except Exception as exc:  # noqa: BLE001 — the journal stands without Drive
        log.error("Could not restore the archives from Drive (%s) — this run's "
                  "generations count from whatever is on this disk", exc)


def _drive_push(args, session: str, **artefacts) -> int:
    """Mirror this run's output. Returns an exit code, not None: on `--quiet`
    Drive is the ONLY place the report went, so a failure there is a failed run
    rather than a warning to scroll past."""
    if not _drive_on(args):
        return 0
    try:
        summary = drive_sync.push(session, **artefacts)
    except Exception as exc:  # noqa: BLE001 — see the docstring
        if args.quiet:
            log.error("Drive push failed (%s). --quiet printed nothing, so this "
                      "run's report exists only on this machine, under journal/.", exc)
            return EXIT_DRIVE
        log.warning("Drive push failed (%s) — the local files and the Sheets tabs "
                    "are unaffected", exc)
        return 0
    log.info("Drive: %s", ", ".join(f"{k} {v}" for k, v in summary.items()))
    forked = [k for k, v in summary.items() if v == "diverged"]
    if forked:
        # Not a lost run — the conflict copy is on Drive — but it needs a person,
        # and on a quiet run nobody is watching the log, so fail the job.
        log.error("Drive and this machine have forked on: %s", ", ".join(forked))
        if args.quiet:
            return EXIT_DRIVE
    return 0


def cmd_run(args) -> int:
    _drive_pull(args)
    raw = _load_raw(args)
    session = raw.get("trade_date") or args.date or date.today().isoformat()

    ac_df, ac_source = analysis.load()

    from . import s02_reconcile as reconcile_mod
    events = reconcile_mod.reconcile(raw, ac_df)
    log.info("Reconciled %d position event(s) from %d fill(s)",
             len(events), len(raw.get("trades") or []))

    as_of = date.fromisoformat(session)
    book_risk, positions, notes = _build_book(raw, as_of)

    meta = {
        "date": session,
        "pull_source": raw.get("source"),
        "pull_file": raw.get("_path", "(unsaved — dry run)"),
        "analysis_source": ac_source,
        "net_liquidation": raw.get("net_liquidation"),
        "dropped_settlement": getattr(reconcile_mod, "LAST_DROPPED_SETTLEMENT", 0),
        "skipped_non_option": raw.get("skipped_non_option") or [],
        # Which book this pull carries. The report reads it to say whether the
        # non-option names it lists are unmodelled FILLS (netted book — all it
        # ever saw were trades) or unmodelled HOLDINGS (declared book).
        # Defaulting True on absence keeps every pre-existing pull's wording.
        "book_reconstructed": raw.get("book_reconstructed", True),
        "book_notes": notes + _source_caveats(raw),
        # The declared-vs-netted cross-check, classified into
        # not_cross_checkable / coverage_explained / unexplained (see
        # `flexparse._book_diff_warnings`). Absent on any pull written before
        # the cross-check was classified, so `.get()` and an empty default —
        # never a KeyError on replaying an older raw file.
        "book_diagnostics": raw.get("book_diagnostics") or {},
    }

    text = report.build(events, book_risk, meta)
    if not args.dry_run:
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)
        log.info("Report written to %s", report.write(text, session))
    # --quiet keeps the report off stdout entirely: it holds ticker-level
    # positions and P&L, and a cloud run's log is not a private place to put
    # them. The report itself is unchanged — it goes to journal/reports/ and to
    # Drive, and `pull-page` brings the page back when you want to read it.
    if not args.quiet:
        print(text)

    page_path = None
    if not args.no_page and not args.dry_run:
        SITE_DIR.mkdir(parents=True, exist_ok=True)
        from . import s04b_page as page
        out = page.build(events, book_risk, meta, SITE_DIR / f"journal-{session}.html")
        page_path = page.build(events, book_risk, meta, SITE_DIR / "journal-latest.html")
        log.info("Page written to %s", out)

    if args.page_only:
        # Nothing was written to the archives, so nothing of theirs to push.
        return _drive_push(args, session, report_text=text,
                           raw_path=raw.get("_path"), page=page_path,
                           archives=False)

    summary = writer.write(
        events, {p.conid_key: p for p in positions}, raw.get("net_liquidation"),
        dry_run=args.dry_run, skip_sheets=args.no_sheets)
    log.info("Journal write: %s", summary)
    if summary.get("sheets_error"):
        # Not fatal: the local CSV already holds every row.
        log.warning("Sheets copy did not update (%s) — rows are safe locally",
                    summary["sheets_error"])

    # The open book, recorded as its own snapshot. Separate from the trades
    # write above and never fatal to it: a day on which nothing was traded still
    # has a book worth marking, and a failure here must not cost the fills.
    book_summary = bookwriter.write(
        book_risk,
        BookContext(
            as_of_date=session,
            net_liq=raw.get("net_liquidation"),
            # The pull this book was marked from. `_path` is stamped only by a
            # saving run, so a replay (--from-raw) names the file it replayed
            # and a dry run leaves the cell blank rather than claiming a file
            # that was never written.
            book_source=Path(raw.get("_path") or args.from_raw or "").name,
            book_reconstructed=bool(meta["book_reconstructed"]),
            notes="; ".join(meta["book_notes"]),
        ),
        dry_run=args.dry_run, skip_sheets=args.no_sheets)
    log.info("Open-book write: %s", book_summary)
    if book_summary.get("sheets_error"):
        log.warning("OpenBook tab did not update (%s) — rows are safe locally",
                    book_summary["sheets_error"])
    if book_summary["attention"] or book_summary["watch"]:
        log.info("Open book: %d position(s) need ATTENTION, %d on WATCH — see the "
                 "OpenBook tab's status column",
                 book_summary["attention"], book_summary["watch"])

    return _drive_push(args, session, report_text=text, raw_path=raw.get("_path"),
                       page=page_path)


def _source_caveats(raw: dict) -> list[str]:
    """What this pull's transport could NOT see, in the report's own words.

    A Flex statement is a smaller thing than a Client Portal pull, and the
    differences all bias the same way — towards a book that looks more complete
    and cheaper than it was. Stating them beside the numbers is the only thing
    that stops a reader treating the two sources as interchangeable.

    One line here is PROVENANCE rather than limitation. This list is rendered
    under "This pull could not see everything", and a declared book is the one
    thing on this transport that IS complete — leaving that unsaid invites the
    reader to discount the book along with everything else in the block, so it
    is stated positively and in one line.
    """
    notes = list(raw.get("book_warnings") or [])
    if raw.get("book_reconstructed") is False:
        notes.append(
            "Open positions are the broker's DECLARED OpenPositions book, read "
            "straight from the Flex statement — authoritative, not reconstructed. "
            "The trades export is only a cross-check on it; where the two "
            "disagree is reported separately, not treated as doubt about the book.")
    if raw.get("book_reconstructed"):
        span = raw.get("flex_span") or []
        window = f" from fills spanning {span[0]} to {span[1]}" if len(span) == 2 else ""
        notes.append(
            f"Open positions were RECONSTRUCTED by netting{window}, not read from a "
            "broker positions endpoint. A position entered before that window would "
            "be missing or understated.")
    if raw.get("greeks_unavailable"):
        notes.append(
            f"NO GREEKS this run ({raw['greeks_unavailable']}). Every open position "
            "is unpriced, so every delta/exposure total below is a FLOOR, not the "
            "book's exposure. The next run that gets past the Barchart login "
            "re-marks the open book.")
    if raw.get("commissions_included") is False:
        notes.append(
            "This export carries no commission column, so net prices and realized "
            "P&L below EXCLUDE commission. They are not the cash that hit the account.")
    return notes


def cmd_pull(args) -> int:
    from . import s01_pull as pull_mod
    raw = _fetch(args)
    if args.dry_run:
        log.info("DRY RUN — pulled %d fill(s), %d open position(s); nothing written",
                 len(raw["trades"]), len(raw["positions"]))
        return 0
    print(pull_mod.save(raw))
    return 0


def _next_weekday(d: date) -> date:
    """The next Mon–Fri session strictly after `d` — §0's 'next trading day'
    to the precision this repo keeps (weekday-only; no holiday calendar)."""
    nxt = d + timedelta(days=1)
    while nxt.weekday() >= 5:
        nxt += timedelta(days=1)
    return nxt


def cmd_pull_page(args) -> int:
    """Bring the latest journal page back from Drive to `site/`.

    The counterpart of a `--quiet` run: the page was built on a machine you do
    not have, so this is how you read it. It overwrites site/journal-latest.html
    — generated output either way, rebuilt by the next local run.
    """
    if not drive_sync.enabled():
        log.error("%s is not set — there is no Drive folder to pull from",
                  DRIVE_FOLDER_ENV)
        return EXIT_USAGE
    try:
        dest = drive_sync.pull_page(SITE_DIR / "journal-latest.html")
    except drive_sync.DriveSyncError as exc:
        log.error("%s", exc)
        return EXIT_USAGE
    print(dest)
    return 0


def cmd_recommend(args) -> int:
    from . import s06_recommend as rec
    from . import s07_recwriter as recwriter
    from .config import RecContext

    # Before s07_recwriter reads journal/recommendations.csv to number this
    # card's generation against the ones already recorded.
    _drive_pull(args)
    ac_df, ac_source = analysis.load()
    # The day the card STANDS ON. Everything it may look at is bounded by this:
    # the analysis session below, and the broker book in _book_context.
    as_of = args.as_of or date.today().isoformat()
    try:
        date.fromisoformat(as_of)
    except ValueError:
        log.error("--as-of must be YYYY-MM-DD, got %r", as_of)
        return EXIT_USAGE

    # NOT analysis.latest_date(): that is unbounded, and would hand the card a
    # session published after the day it is planning for.
    session = args.date or analysis.latest_date_on_or_before(ac_df, as_of)
    if not session:
        log.error("No analysis rows dated on or before %s — nothing to recommend from",
                  as_of)
        return EXIT_USAGE

    try:
        staleness, stale_note = rec.check_freshness(
            session, as_of, allow_stale=args.allow_stale)
    except rec.StaleAnalysis as exc:
        log.error("%s", exc)
        return EXIT_USAGE

    book_risk, net_liq, prov = _book_context(session)

    candidates, rejected = rec.rank(ac_df, session, book_risk, net_liq)

    # The open-position cap (deployment-rules.md § Sizing, operator ruling
    # 2026-12-24). Applied here and not in rank(): the research replay calls
    # rank() with a simulated book and must not inherit an operator ruling.
    # Before judge() and the writer, so both see the deploy set as capped.
    cap_book, cap_prov = _cap_book_context(as_of)
    cap = rec.apply_position_cap(candidates, cap_book,
                                 book_evaluable=cap_prov["evaluable"],
                                 book_as_of=cap_prov["as_of"],
                                 caveat=cap_prov["caveat"])

    # §5 exit-by projection, assuming entry at the next session's open (§0).
    # Stamped here — not in rank() — because only this command knows the as-of
    # date; live_select's historical replays therefore never carry one, which
    # is correct (a projection into the past is meaningless). Weekday-only, as
    # every "next trading day" in this repo is: there is no holiday calendar.
    rec.annotate_exit_by(candidates, entry_date=_next_weekday(date.fromisoformat(as_of)))

    # §2-sizing policy: print-only size class, never a sort/filter/tier change.
    dip = rec.dip_status(session)
    rec.annotate_size_class(candidates, dip)

    judged = None
    judge_status = "not_run"
    if not args.no_llm:
        context = _judgment_context(session, ac_source, book_risk)
        try:
            judged = rec.judge(candidates, context)
            judge_status = "ran" if judged.get("ran") else "failed"
        except Exception as exc:  # noqa: BLE001 - the card must stand without the model
            # The deterministic card IS the recommendation; the model only
            # annotates it. Losing the annotation must never lose the card.
            judge_status = "failed"
            log.warning("Judgment pass failed (%s) — printing the deterministic card", exc)

    card = rec.render(candidates, rejected, judged,
                      date=session, source=ac_source, net_liq=net_liq,
                      as_of=as_of, staleness_days=staleness, stale_note=stale_note,
                      book_evaluable=prov["evaluable"], book_note=prov["note"],
                      book=book_risk, dip=dip, cap=cap)
    # PRINT BEFORE PERSISTING. A disk error or a missing credential must never
    # cost you the card on screen — the record is a convenience, the card is the
    # product. Under --quiet there is no screen to lose it to, so the ordering
    # inverts: the card goes to journal/cards/<date>.md FIRST, and that file is
    # what the run has to show for itself if everything after it fails.
    if args.quiet:
        if not args.dry_run:
            CARDS_DIR.mkdir(parents=True, exist_ok=True)
            card_path = CARDS_DIR / f"{session}.md"
            card_path.write_text(card, encoding="utf-8")
            log.info("Card written to %s", card_path)
    else:
        print(card)

    if args.no_persist:
        return _drive_push(args, session, card_text=card, archives=False)

    notes = " ".join(n for n in (stale_note, prov["note"], cap.note()) if n)
    ctx = RecContext(
        session_date=session, as_of_date=as_of, staleness_days=staleness,
        analysis_source=ac_source, net_liq=net_liq,
        book_source=prov["source"], book_as_of=prov["as_of"],
        book_evaluable=prov["evaluable"], stale_override=bool(args.allow_stale),
        judgment=judged, judge_status=judge_status, notes=notes)

    summary = recwriter.write(candidates, rejected, ctx,
                              dry_run=args.dry_run, skip_sheets=args.no_sheets)
    log.info("Recommendations: %d row(s) → CSV, %d → Sheets, %d already recorded",
             summary["csv_written"], summary["sheets_written"],
             summary["skipped_duplicate"])
    if summary.get("sheets_error"):
        log.warning("Sheets copy did not update (%s) — rows are safe locally",
                    summary["sheets_error"])

    return _drive_push(args, session, card_text=card)


def _judgment_context(session: str, ac_source: str, book_risk) -> str:
    """The situational text the judgment pass is allowed to reason over.

    Deliberately narrow: the date, where the analysis came from, and what is
    already open. It does NOT include tiers, scores or the ranking, because the
    model's job is to say whether each trigger has fired — not to re-rank a list
    the rules already ordered.
    """
    held = ", ".join(sorted({p.ticker for p in book_risk.positions})) or "none"
    lines = [f"Session being planned: {session}",
             f"Analysis source: {ac_source}",
             f"Tickers already held in the open book: {held}"]
    if book_risk.caps is not None:
        lines.append(f"Net delta-notional headroom: ${book_risk.net_headroom:,.0f}")
    if not book_risk.complete:
        lines.append(f"NOTE: {len(book_risk.unpriced)} open position(s) lack a broker "
                     "delta, so the exposure figures are a floor, not the full picture.")
    return "\n".join(lines)


def main(argv=None) -> int:
    # `relabel` is dispatched here, before `_parse_args()`, because it owns
    # its own argument surface (`--csv PATH`) rather than sharing this
    # module's — see the module docstring. It is OFFLINE and PRINT-ONLY:
    # `scripts/journal/lib/relabel.py` never writes journal/trades.csv or
    # touches Sheets/the network, so it needs none of the flags below.
    raw_argv = sys.argv[1:] if argv is None else list(argv)
    if raw_argv[:1] == ["relabel"]:
        from .lib import relabel
        return relabel.main(raw_argv[1:])
    # `repair` likewise owns its flags. Unlike relabel it WRITES, but only
    # with --apply — see scripts/journal/lib/repair.py.
    if raw_argv[:1] == ["repair"]:
        from .lib import repair
        return repair.main(raw_argv[1:])

    args = _parse_args(argv)
    _setup_logging(args.verbose)
    # Checked here, before any network call: --quiet with nowhere to put the
    # output is a run that produces nothing and says so only at the end.
    if args.quiet and not (drive_sync.enabled() and not args.no_drive) and not args.dry_run:
        log.error("--quiet suppresses the report and the card, so %s must be set "
                  "(and --no-drive not passed) — otherwise the run has nowhere to "
                  "put them.", DRIVE_FOLDER_ENV)
        return EXIT_USAGE
    try:
        if args.command == "pull":
            return cmd_pull(args)
        if args.command == "pull-page":
            return cmd_pull_page(args)
        if args.command == "recommend":
            return cmd_recommend(args)
        return cmd_run(args)
    except rawpull.RawPullError as exc:
        log.error("Unusable broker pull: %s", exc)
        return EXIT_USAGE
    except flexparse.FlexParseError as exc:
        # A statement this pipeline will not stand behind. Loud and fatal on
        # purpose — see the EXIT CODES note in the module docstring.
        log.error("%s", exc)
        log.error("Refusing to write a journal from that pull.")
        return EXIT_USAGE
    except FlexError as exc:
        # The service said no. A traceback here would read like a bug in this
        # pipeline; every one of these is a condition at IBKR's end, and the
        # rate limit in particular just wants a few minutes and a re-run.
        log.error("%s", exc)
        if exc.code == FLEX_RATE_LIMITED:
            log.error("The Flex token is rate-limited — wait a few minutes and "
                      "re-run, or use --offline to journal from the exports in "
                      "portfolio/input/ meanwhile.")
        return EXIT_BROKER
    except BarchartAuthError as exc:
        # Only reachable with JOURNAL_GREEKS_REQUIRED set — see s01_pull.py's
        # _greeks_required(). A distinct exit code, not EXIT_BROKER: this is
        # Barchart refusing a fresh login (often IP-specific), not IBKR, and a
        # CI workflow greps for exactly this number to retry on a fresh runner
        # rather than treat it as a bug in this pipeline.
        log.error("Barchart login refused and %s is set — refusing to journal "
                  "without greeks (%s)", GREEKS_REQUIRED_ENV, exc)
        return EXIT_BARCHART_AUTH


if __name__ == "__main__":
    sys.exit(main())
