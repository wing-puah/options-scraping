"""
Compile a trading day's hourly flow snapshots into one deduped CSV per type.

The scraper (scrape_flow.py, run ~hourly by GitHub Actions) drops a separate
`{prefix}-YYYYMMDD-HHMM.csv` into the date folder on every run. Each export is
capped at 500 rows and consecutive snapshots overlap heavily, so the same trade
appears many times across the day. This script gathers all snapshots for a date,
concatenates them, removes duplicate trades, and uploads one compiled file per
flow type:

    etfs-flow-YYYYMMDD-*.csv   →  etfs-flow-YYYYMMDD-compiled.csv
    stocks-flow-YYYYMMDD-*.csv →  stocks-flow-YYYYMMDD-compiled.csv

A duplicate is decided by TRADE IDENTITY — the columns that pin a single trade
execution (Symbol, Type, Strike, Expires, Trade, Size, Side, Premium, Time) —
not by an exact full-row match, so scrape-time columns that drift between
snapshots (Volume, Open Int, Price~, IV, Delta, quote sizes) don't keep an
otherwise-identical trade as two rows. The newest snapshot's copy of each trade
is kept, so the most-settled Volume/OI values win.

Compiling only produces the compiled artifact; it never removes the raw
snapshots. Reclaiming the raw files is a separate, independently-verified step —
see scripts/gc_flow.py.

Two guards keep a WRONG compiled file from being written, because once one
exists `--skip-existing` never revisits the date (2026-12-06: three dates were
found compiled from the previous session's trades, and one from a half-day).

  * STALE SNAPSHOTS ARE LEFT OUT. The live page shows the previous session's
    tape until the next one prints, so a scrape taken before the open or on a
    holiday is filed under today while holding yesterday's trades. Each snapshot
    is tested with lib.csv_utils.stale_snapshot_reason before it is used; a date
    whose snapshots are ALL stale compiles to nothing, which is the truth.
  * AN OPEN SESSION IS NOT COMPILED under `--skip-existing`. GitHub can deliver
    the 22:30 UTC cron many hours late, at which point "today (ET)" is the next
    session and only its first snapshots exist. Compiling then would freeze a
    partial file, so the scheduled mode waits for COMPILE_AFTER_ET.

A snapshot that passes the stale test can still carry a few of yesterday's rows
(one taken in the session's first minutes). Those rows are dropped one by one,
by the same identity match against the previous compiled file.

Usage:
  python3 scripts/compile_flow.py                 # today's trading day (ET)
  python3 scripts/compile_flow.py --date 2026-06-09
  python3 scripts/compile_flow.py --start 2026-06-09 --end 2026-06-13   # weekdays in range
  python3 scripts/compile_flow.py --date 2026-06-09 --dry-run     # report, no upload
"""
import argparse
import logging
import sys
import re
from datetime import date, datetime, time, timedelta
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent.parent / ".env")

sys.path.insert(0, str(Path(__file__).parent.parent))
from lib.logger import setup_logging
from lib.csv_utils import (DEDUP_KEY, drop_prior_rows, identity_keys, normalize_flow_rows,
                           parse_csv, stale_snapshot_reason)
from lib.drive_client import ET, get_drive_client, trading_day

log = logging.getLogger("compile_flow")

# Flow types to compile (Drive filename prefix).
FLOW_PREFIXES = ["etfs-flow", "stocks-flow"]

# Columns that identify a unique trade execution. Everything else (Price~, DTE,
# Volume, Open Int, IV, Delta, quote columns) can drift between snapshots and is
# deliberately excluded from the dedup key. Defined in lib.csv_utils so the
# scrape-time staleness fingerprint hashes exactly the columns dedup keys on.

COMPILED_SUFFIX = "compiled"

# How many date folders to walk back looking for the previous compiled file. A
# stale snapshot can only hold the session immediately before it, so this is a
# bound on Drive round-trips across a long weekend or a short outage, not a
# search depth: past it the content check simply has nothing to compare against.
PRIOR_LOOKBACK_FOLDERS = 10

# Earliest ET time the scheduled (`--skip-existing`) mode will compile TODAY's
# session: the regular close. Both callers clear it when on time — the Compile
# Flow cron is 22:30 UTC (17:30 ET at the earliest), and the laptop pacemaker
# compiles after its last flow scrape at 21:00 UTC, which is 16:00 ET in winter
# and 17:00 ET in summer. What it holds back is a late-delivered cron that has
# drifted into the NEXT session, hours before that session's close.
COMPILE_AFTER_ET = time(16, 0)

_SNAPSHOT_HHMM_RE = re.compile(r"-(\d{4})\.csv$")


def trading_days(start: date, end: date) -> list[date]:
    """Return all weekdays (Mon–Fri) between start and end, inclusive."""
    days, current = [], start
    while current <= end:
        if current.weekday() < 5:
            days.append(current)
        current += timedelta(days=1)
    return days


def compiled_name(prefix: str, date_str: str) -> str:
    """Output filename for a compiled day, e.g. 'etfs-flow-20260609-compiled.csv'."""
    return f"{prefix}-{date_str.replace('-', '')}-{COMPILED_SUFFIX}.csv"


def snapshot_hhmm(name: str) -> str | None:
    """The ET `HHMM` stamp of a snapshot filename, or None for anything else."""
    m = _SNAPSHOT_HHMM_RE.search(name)
    return m.group(1) if m else None


def prior_compiled_keys(client, prefix: str, date_str: str,
                        folders: dict[str, str] | None = None) -> tuple[str | None, set[tuple]]:
    """`(date, trade-identity keys)` of the newest compiled file before date_str.

    That file is what a stale snapshot is recognised against. Returns
    `(None, set())` when no earlier date within PRIOR_LOOKBACK_FOLDERS has one.
    `folders` is list_date_folders()'s map; pass it when compiling several dates
    so the folder listing is fetched once rather than once per date.
    """
    if folders is None:
        folders = client.list_date_folders()
    earlier = sorted((d for d in folders if d < date_str), reverse=True)
    for d in earlier[:PRIOR_LOOKBACK_FOLDERS]:
        name = compiled_name(prefix, d)
        file_id = client.file_exists(name, folders[d])
        if file_id:
            return d, identity_keys(parse_csv(client.download(file_id, name=name)))
    return None, set()


def session_closed(date_str: str, now: datetime | None = None) -> bool:
    """Has date_str's session finished, as far as compiling it is concerned?

    True for any past date and for today from COMPILE_AFTER_ET on. Knows nothing
    about holidays or half-days on purpose (the repo keeps no holiday table): it
    only has to stop a compile that runs while snapshots are still arriving.
    """
    now = now or datetime.now(ET)
    today = now.strftime("%Y-%m-%d")
    if date_str != today:
        return date_str < today
    return now.time() >= COMPILE_AFTER_ET


def dedup_rows(rows: list[dict]) -> tuple[pd.DataFrame, int]:
    """Deduplicate flow rows on trade identity.

    Returns (deduped DataFrame, number of duplicate rows removed). The last copy
    of each trade is kept, so callers should pass rows oldest→newest for the
    newest snapshot's values to survive. Key columns absent from the data are
    dropped from the key; if none remain it falls back to a full-row match.
    """
    if not rows:
        return pd.DataFrame(), 0
    df = pd.DataFrame(rows)
    key = [c for c in DEDUP_KEY if c in df.columns]
    before = len(df)
    deduped = df.drop_duplicates(subset=key or None, keep="last").reset_index(drop=True)
    return deduped, before - len(deduped)


def compile_prefix(client, prefix: str, date_str: str, dry_run: bool = False,
                   skip_existing: bool = False,
                   folders: dict[str, str] | None = None) -> dict | None:
    """Gather, dedup, and (unless dry_run) upload one flow type's snapshots.

    Returns a stats dict, or None when there is nothing to compile: no snapshots
    for the date, every snapshot stale (see the module docstring), or the
    compiled file already exists under skip_existing — recompiling would drop
    enrichment columns. The raw snapshots are left in place — reclaiming them
    is gc_flow.py's job.
    """
    if skip_existing:
        folder_id = client.find_date_folder(date_str)
        if folder_id and client.file_exists(compiled_name(prefix, date_str), folder_id):
            log.info("%s: %s already compiled — skipped (--skip-existing)", prefix, date_str)
            return None

    files = client.list_files_for_date(prefix, date_str)  # oldest→newest
    if not files:
        log.warning("%s: no snapshots for %s — nothing to compile", prefix, date_str)
        return None

    prior_date, prior_keys = prior_compiled_keys(client, prefix, date_str, folders)
    trade_date = date.fromisoformat(date_str)
    rows: list[dict] = []
    stale: list[str] = []
    prior_rows = 0
    for f in files:
        snap = normalize_flow_rows(parse_csv(client.download(f["id"], name=f["name"])),
                                   trade_date)
        reason = stale_snapshot_reason(snapshot_hhmm(f["name"]), snap, prior_keys, prior_date)
        if reason:
            log.warning("%s: leaving out stale snapshot '%s' — %s", prefix, f["name"], reason)
            stale.append(f["name"])
            continue
        snap, dropped = drop_prior_rows(snap, prior_keys)
        if dropped:
            log.warning("%s: dropped %d row(s) of %s's tape from '%s'",
                        prefix, dropped, prior_date, f["name"])
            prior_rows += dropped
        rows.extend(snap)

    if not rows:
        log.warning("%s: all %d snapshot(s) for %s are stale or empty — nothing to compile",
                    prefix, len(files), date_str)
        return None

    deduped, n_dups = dedup_rows(rows)
    name = compiled_name(prefix, date_str)

    if not dry_run:
        folder_id = client.get_or_create_date_folder(date_str)
        tmp = Path(f"/tmp/{name}")
        deduped.to_csv(tmp, index=False)
        client.upload(tmp, name, folder_id)
        tmp.unlink(missing_ok=True)

    stats = {
        "prefix": prefix,
        "snapshots": len(files) - len(stale),
        "stale": len(stale),
        "prior_rows": prior_rows,
        "rows_in": len(rows),
        "rows_out": len(deduped),
        "duplicates": n_dups,
        "name": name,
    }
    log.info(
        "%s: %d snapshot(s), %d rows → %d unique (%d duplicate row(s) removed)%s",
        prefix, stats["snapshots"], stats["rows_in"], stats["rows_out"],
        stats["duplicates"], "" if dry_run else f" → {name}",
    )
    return stats


def compile_date(client, date_str: str, dry_run: bool = False,
                 skip_existing: bool = False,
                 folders: dict[str, str] | None = None,
                 now: datetime | None = None) -> None:
    """Compile every flow type for one trading date and print the summary."""
    if not session_closed(date_str, now):
        if skip_existing:
            log.info("%s: session still open (before %s ET) — left for a later pass",
                     date_str, COMPILE_AFTER_ET.strftime("%H:%M"))
            return
        # A hand-run compile of an open session is allowed, but it is final as
        # far as the scheduled job is concerned, so say what that costs.
        log.warning("%s: compiling an OPEN session by hand. Snapshots that land after "
                    "this are not folded in by the scheduled job (--skip-existing); "
                    "re-run this command after the close.", date_str)
    log.info("Compiling flow for %s%s", date_str, " (dry-run)" if dry_run else "")
    results = [compile_prefix(client, prefix, date_str, dry_run=dry_run,
                              skip_existing=skip_existing, folders=folders)
               for prefix in FLOW_PREFIXES]

    compiled = [r for r in results if r]
    if not compiled:
        if not skip_existing:
            log.warning("No flow snapshots found for %s — nothing compiled", date_str)
        return

    total_dups = sum(r["duplicates"] for r in compiled)
    log.info(
        "Done — %d type(s) compiled, %d total duplicate row(s) removed",
        len(compiled), total_dups,
    )
    for r in compiled:
        print(
            f"{r['prefix']:<12} {r['snapshots']:>3} snapshot(s)  "
            f"{r['rows_in']:>5} → {r['rows_out']:>5} rows  "
            f"{r['duplicates']:>5} duplicate(s) removed"
            + (f"  {r['stale']} stale snapshot(s) left out" if r["stale"] else "")
            + ("" if dry_run else f"  → {r['name']}")
        )


def main() -> None:
    setup_logging()
    parser = argparse.ArgumentParser(
        description="Compile a day's hourly flow snapshots into one deduped CSV per type.",
    )
    parser.add_argument("--date", help="Trading date to compile (YYYY-MM-DD). Default: today (ET).")
    parser.add_argument("--start", help="Compile a date range: start date (YYYY-MM-DD). Weekends skipped.")
    parser.add_argument("--end", help="Range end date (YYYY-MM-DD), inclusive. Default: today.")
    parser.add_argument("--dry-run", action="store_true",
                        help="Report dedup counts without uploading the compiled files.")
    parser.add_argument("--skip-existing", action="store_true",
                        help="Skip dates whose compiled file already exists on Drive "
                             "(recompiling drops enrichment columns).")
    args = parser.parse_args()

    if args.date and (args.start or args.end):
        parser.error("--date cannot be combined with --start/--end")
    if args.end and not args.start:
        parser.error("--end requires --start")

    if args.start:
        start = date.fromisoformat(args.start)
        end = date.fromisoformat(args.end) if args.end else date.today()
        dates = [d.isoformat() for d in trading_days(start, end)]
        if not dates:
            log.warning("No weekdays between %s and %s — nothing to compile", args.start, args.end)
            return
    else:
        dates = [args.date or trading_day()]

    client = get_drive_client()
    # One folder listing for the whole run: every date's stale-snapshot check
    # looks up the compiled file before it, and dates are compiled oldest first
    # so that file is already there when the next date needs it.
    folders = client.list_date_folders()
    for date_str in dates:
        compile_date(client, date_str, dry_run=args.dry_run,
                     skip_existing=args.skip_existing, folders=folders)


if __name__ == "__main__":
    main()
