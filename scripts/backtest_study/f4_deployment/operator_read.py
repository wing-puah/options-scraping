"""Forward-only test: do the plays the operator takes beat the ones passed over, from 2026-12-10?

Registration: `research/pre-registrations/f4_deployment/operator_read.md`
(accepted by default and second-read 2026-12-10, before the build and before
any outcome). Every registered constant below is fixed there; none may move.
`MIN_COUNT` moves only by gate G5's ladder, run once at build (`--calibrate`).

Population: the v4 book through `load_book` (`include_bs=False`,
`include_pending=True`, sources `real` and `tweak`), every tier. Each book row
is labelled from the private journal, read in place:
  TAKEN      a journal `OPEN` row with a play-attempt confidence joins it by
             `identity_key` and its fill date is on or before the first
             session after the signal date `D`;
  LATE       every joining `OPEN` row filled later (in neither arm);
  HELD       not TAKEN, and the newest `open_book` snapshot dated on or
             before `D` lists a position in its ticker (in neither arm);
  NOT TAKEN  anything else on an active date.
A date whose newest snapshot is more than 7 days older than `D` (or has none)
gives no observation. `X_i` is a date's mean R of closed TAKEN rows minus its
mean R of closed NOT TAKEN rows. The graded figure is the running
intersection of the asymptotic confidence sequence (`lib/confidence_sequence`)
over `X_1..X_t`, from `t = MIN_COUNT`, on the complete prefix.

PRIVACY. `/journal/` is gitignored account data. The report and the look log
carry counts, means and intervals only: never a ticker, a play, a fill or a
per-row figure. The look log holds the registered fields only (run date, C,
prefix end, t, rows per arm, token). The previous sequence, which a re-price
is checked against, is kept in the private, gitignored
`journal/operator_read-state.json`, never under backtests/study_output.

Run: `python3 -m scripts.backtest_study run operator_read`. G5 calibration
(build only): `python3 -m scripts.backtest_study.f4_deployment.operator_read --calibrate`.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from datetime import date as _date, timedelta
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
for _p in (ROOT, ROOT / "scripts"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

from scripts.backtest.shared.identity import identity_key  # noqa: E402
from scripts.backtest_study.f4_deployment import tier_contrast_forward as TCF  # noqa: E402
from scripts.backtest_study.lib import book as book_mod  # noqa: E402
from scripts.backtest_study.lib import confidence_sequence as CS  # noqa: E402
from scripts.backtest_study.lib import era as era_mod  # noqa: E402
from scripts.backtest_study.lib import protocol as P  # noqa: E402
from scripts.backtest_study.lib.book import book_tier, load_book, norm_play  # noqa: E402
from scripts.journal.lib import mapping  # noqa: E402
from scripts.journal.s05b_bookwriter import latest_snapshot  # noqa: E402

REGISTRATION = "research/pre-registrations/f4_deployment/operator_read.md"
ACCEPTED = "2026-12-10"
STUDY_ERA = "v4"

# --- registered constants (fixed 2026-12-10) ------------------------------------
START = "2026-12-10"          # first graded signal date
SUNSET = "2028-12-10"         # signal dates after it never count
ALPHA = 0.05                  # two-sided
T_STAR = 75                   # rho tuned here (Eq. 50): 0.3253
REF_EFFECT = 0.25             # R; NULL needs the interval inside +-0.25
SIGMA_PLAN = 1.10             # planning sigma, R (power table only)
STOP_AFTER_DAYS = 45          # emission / journal stopped past this silence
SNAPSHOT_MAX_AGE_DAYS = 7     # an older open_book snapshot is "no snapshot"
FINAL_ANALYSIS_DATES = 3      # labels final at the 3rd analysis date after D ...
FINAL_CALENDAR_DAYS = 10      # ... or D + 10 calendar days, whichever is earlier
TAKEN_CONFIDENCES = ("EXACT", "STRUCTURE", "CORE", "SUBSTITUTED")
assert set(TAKEN_CONFIDENCES) <= set(mapping.CONFIDENCES)

# MIN_COUNT starts at 30 and moves only by the G5 ladder (30, 50, 75).
# Set by the one `--calibrate` run at build, 2026-12-10 (operator_read-g5.json).
MIN_COUNT = 30

# --- gate G5 (registered; run at build) ----------------------------------------
G5_START, G5_END = "2026-08-28", "2026-11-25"
G5_BLOCK, G5_BLOCK_SHORT, G5_SHORT_BELOW = 5, 3, 15
G5_SEQ_LEN = 150
G5_N = 1000
G5_BOUND = 0.075
G5_LADDER = (30, 50, 75)
G5_SEED = 20261210
G5_AC_SHUFFLES = 200          # build choice: shuffles behind the median lag-1 figure

# --- build choices (2026-12-10), not registered constants -----------------------
PRICED_GAP_FLAG = 0.10        # priced-share gap between arms that is flagged

TAKEN, LATE, HELD, NOT_TAKEN = "TAKEN", "LATE", "HELD", "NOT_TAKEN"

STILL_OPEN = "STILL-OPEN"
LAPSED = "LAPSED"
REFUSED = "REFUSED (gate)"
CS_EMPTY = "CS EMPTY"
SELECTS = "READ-SELECTS"
INVERTED = "READ-INVERTED"
NULL = "NULL"
UNDERPOWERED = "UNDERPOWERED-BY-DESIGN"
STORED_TOKENS = (SELECTS, INVERTED, NULL)

OUT_DIR = ROOT / "backtests" / "study_output"
VERDICT_JSON = OUT_DIR / "operator_read-verdict.json"
LOOKS_JSONL = OUT_DIR / "operator_read-looks.jsonl"
G5_JSON = OUT_DIR / "operator_read-g5.json"
STATE_JSON = ROOT / "journal" / "operator_read-state.json"   # private: per-date X values
TRADES_CSV = ROOT / "journal" / "trades.csv"
OPEN_BOOK_CSV = ROOT / "journal" / "open_book.csv"

EXIT_WRONG_ERA = 3
EXIT_G5_FAILED = 5
DESIGNED_REFUSAL_EXIT_CODES = {3}


# ════════════════════════════════════════════════════════════════════════════
# Dates (pure)
# ════════════════════════════════════════════════════════════════════════════

def _d(s: str) -> _date:
    return _date.fromisoformat(str(s)[:10])


def _iso_ok(s) -> bool:
    try:
        _d(s)
        return True
    except (TypeError, ValueError):
        return False


def _days(later: str, earlier: str) -> int:
    return (_d(later) - _d(earlier)).days


def next_weekday(d: str) -> str:
    x = _d(d) + timedelta(days=1)
    while x.weekday() >= 5:
        x += timedelta(days=1)
    return x.isoformat()


def first_session_after(d: str, sessions: list[str]) -> str:
    """The first trading session after `D`: the first date after `D` in the
    session calendar (the SPY underlying-OHLC cache, as `hedge_portfolio` uses
    it; `spy_sessions`), else the next weekday when the calendar holds no date
    after `D`. It never depends on whether the analysis ran, so a missed scrape
    cannot push the bound past the backtest's entry. An earlier bound is
    always safe."""
    nxt = next((s for s in sessions if s > d), None)
    return nxt if nxt is not None else next_weekday(d)


def spy_sessions() -> list[str]:
    """Dates in the SPY underlying-OHLC cache (cache only; never fetches)."""
    from scripts.backtest_study.lib.underlying import _load_ohlc_cache
    return sorted(d.isoformat() for d in _load_ohlc_cache("SPY"))


def labels_final(d: str, c: str | None, analysis_dates: list[str]) -> bool:
    """`C` on or after the earlier of the 3rd analysis date after `D` and D + 10."""
    if c is None:
        return False
    later = [a for a in analysis_dates if a > d]
    bound = (_d(d) + timedelta(days=FINAL_CALENDAR_DAYS)).isoformat()
    if len(later) >= FINAL_ANALYSIS_DATES:
        bound = min(bound, later[FINAL_ANALYSIS_DATES - 1])
    return c >= bound


# ════════════════════════════════════════════════════════════════════════════
# The journal, read in place (paths injectable)
# ════════════════════════════════════════════════════════════════════════════

def read_csv(path: Path) -> list[dict]:
    with Path(path).open(newline="") as fh:
        return list(csv.DictReader(fh))


def coverage_end(open_book: list[dict]) -> str | None:
    """`C`: the newest `as_of_date` in `open_book.csv` (never the newest fill)."""
    ds = [r.get("as_of_date", "")[:10] for r in open_book if _iso_ok(r.get("as_of_date", ""))]
    return max(ds) if ds else None


def clean_book(open_book: list[dict]) -> tuple[list[dict], int]:
    """(`open_book` rows with a readable `as_of_date`, count of the others)."""
    ok = [r for r in open_book if _iso_ok(r.get("as_of_date", ""))]
    return ok, len(open_book) - len(ok)


def held_on(open_book: list[dict], d: str) -> frozenset | None:
    """Tickers in the journal writer's own snapshot on or before `D`
    (`s05b_bookwriter.latest_snapshot`: the newest `as_of_date`, the current
    generation of every position seen that day); None when there is no such
    snapshot or its date is more than SNAPSHOT_MAX_AGE_DAYS before `D`."""
    snap = latest_snapshot(open_book, on_or_before=d)
    if not snap:
        return None
    if _days(d, str(snap[0]["as_of_date"])) > SNAPSHOT_MAX_AGE_DAYS:
        return None
    return frozenset((r.get("ticker") or "").strip().upper() for r in snap
                     if (r.get("ticker") or "").strip())


def journal_opens(trades: list[dict]) -> tuple[list[dict], int]:
    """(journal rows that can make a book row TAKEN or LATE: `action == OPEN`
    with a play-attempt confidence, never OVERLAY or NONE; count of such rows
    whose fill or signal date cannot be read, which are counted, not used)."""
    out, bad = [], 0
    for r in trades:
        if (r.get("action") or "").strip().upper() != "OPEN":
            continue
        if (r.get("match_confidence") or "").strip().upper() not in TAKEN_CONFIDENCES:
            continue
        if not _iso_ok(r.get("signal_date", "")) or not _iso_ok(r.get("date", "")):
            bad += 1
            continue
        out.append(r)
    return out, bad


# ════════════════════════════════════════════════════════════════════════════
# Rows and labels (pure)
# ════════════════════════════════════════════════════════════════════════════

def row_of(rec: dict) -> dict:
    """A slim book row: date, ticker, identity key, R, pending, source, tier."""
    t = rec.get("t")
    play = t.row.get("play", "") if t is not None else ""
    d = str(rec["date"])[:10]
    ticker = str(rec.get("ticker") or "").strip().upper()
    R = rec.get("R")
    return dict(date=d, ticker=ticker, ident=identity_key(d, ticker, play),
                key=f"{d}|{ticker}|{norm_play(play) or rec.get('structure')}",
                R=float(R) if R is not None else None,
                pending=bool(rec.get("pending", False)), source=rec.get("source", "real"),
                tier=book_tier(rec), structure=rec.get("structure"))


def label_rows(rows: list[dict], trades: list[dict], open_book: list[dict],
               sessions: list[str], analysis_dates: list[str] = (),
               lo: str = START, hi: str = SUNSET) -> dict:
    """Label every book row dated `lo..hi`. Returns `{"rows": labelled rows,
    "no_snapshot": set of dates, "unpriced": int, "unpriced_keys": {date:
    {"taken"|"late": set of identity keys}}, "bad_dates": int, "book_end": the
    newest signal date in the whole book, "analysis_dates": those in lo..hi}`.

    A journal row whose identity key matches no book row is UNPRICED and joins
    nothing (no ticker-and-date fallback)."""
    book_end = max((r["date"] for r in rows), default=None)
    rows = [dict(r) for r in rows if lo <= r["date"] <= hi]
    index = defaultdict(list)
    for r in rows:
        index[r["ident"]].append(r)
    opens, bad_dates = journal_opens(trades)
    unpriced = 0
    unpriced_keys = defaultdict(lambda: {"taken": set(), "late": set()})
    taken_fill: dict = {}
    late_keys: set = set()
    for j in opens:
        sd = j["signal_date"][:10]
        if not lo <= sd <= hi:
            continue
        k = identity_key(sd, j.get("ticker", ""), j.get("ac_play", ""))
        fill = j["date"][:10]
        in_time = fill <= first_session_after(sd, sessions)
        if k not in index:
            unpriced += 1
            unpriced_keys[sd]["taken" if in_time else "late"].add(k)
            continue
        if in_time:
            taken_fill[k] = min(taken_fill.get(k, fill), fill)
        else:
            late_keys.add(k)
    no_snap = set()
    held_cache: dict = {}
    for r in rows:
        d = r["date"]
        if d not in held_cache:
            held_cache[d] = held_on(open_book, d)
        held = held_cache[d]
        if held is None:
            no_snap.add(d)
        r["fill"] = taken_fill.get(r["ident"])
        if r["ident"] in taken_fill:
            r["label"] = TAKEN
        elif r["ident"] in late_keys:
            r["label"] = LATE
        elif held is not None and r["ticker"] in held:
            r["label"] = HELD
        else:
            r["label"] = NOT_TAKEN
    return {"rows": rows, "no_snapshot": no_snap, "unpriced": unpriced,
            "unpriced_keys": dict(unpriced_keys), "bad_dates": bad_dates, "held": held_cache,
            "book_end": book_end,
            "analysis_dates": sorted(a for a in analysis_dates if lo <= a <= hi)}


def by_date(rows: list[dict]) -> dict:
    out = defaultdict(list)
    for r in rows:
        out[r["date"]].append(r)
    return out


def date_observation(taken_R: list[float], other_R: list[float]) -> float | None:
    """`X_i`: the date's mean TAKEN R minus its mean NOT TAKEN R; None when a
    side is empty."""
    if not taken_R or not other_R:
        return None
    return float(np.mean(taken_R) - np.mean(other_R))


def observations(labelled: dict, final_fn, taken=(TAKEN,), other=(NOT_TAKEN,)) -> dict:
    """The complete prefix and its observations.

    Walk signal dates in order. Stop BEFORE the first analysis date later than
    the newest signal date in the book (the backtest has not priced it yet),
    the first date whose labels are not final, or the first active date
    holding a pending TAKEN or NOT TAKEN row. A no-snapshot date gives no
    observation; an active date whose TAKEN or NOT TAKEN rows all lack an R
    is empty after drops."""
    groups = by_date(labelled["rows"])
    no_snap = labelled["no_snapshot"]
    book_end = labelled.get("book_end")
    analysed = set(labelled.get("analysis_dates", ()))
    obs, stall, reason = [], None, None
    n = defaultdict(int)
    active, prefix_end = [], None
    for d in sorted(set(groups) | analysed):
        if d in analysed and book_end is not None and d > book_end:
            stall, reason = d, "not priced yet"
            break
        if not final_fn(d):
            stall, reason = d, "labels not final"
            break
        if d not in groups:
            continue
        rs = groups[d]
        T = [r for r in rs if r["label"] in taken]
        N = [r for r in rs if r["label"] in other]
        if d in no_snap:
            n["no_snapshot_dates"] += 1 if T else 0
            continue
        if not T or not N:
            continue
        if any(r["pending"] for r in T + N):
            stall, reason = d, "pending row"
            break
        active.append(d)
        prefix_end = d
        tR = [r["R"] for r in T if r["R"] is not None]
        nR = [r["R"] for r in N if r["R"] is not None]
        n["rows_taken"] += len(tR)
        n["rows_not_taken"] += len(nR)
        n["no_R_taken"] += len(T) - len(tR)
        n["no_R_not_taken"] += len(N) - len(nR)
        x = date_observation(tR, nR)
        if x is None:
            n["empty_after_drops"] += 1
            continue
        obs.append((d, x, len(tR), len(nR)))
    prefix = [d for d in sorted(groups) if stall is None or d < stall]
    n["late"] = sum(1 for r in labelled["rows"] if r["label"] == LATE and r["date"] in prefix)
    n["held"] = sum(1 for r in labelled["rows"] if r["label"] == HELD and r["date"] in prefix)
    return dict(obs=obs, active=active, stall=stall, stall_reason=reason,
                prefix_end=prefix_end, counts=dict(n))


def run_sequence(xs: list[float], min_count: int) -> dict:
    """The confidence sequence over `xs`; the graded interval is the running
    intersection from `t = min_count` (None below it)."""
    if not xs:
        return dict(t=0, mean=None, run_lo=None, run_hi=None, empty=False, lo=None, hi=None)
    start = min_count if len(xs) >= min_count else len(xs) + 1
    steps = CS.sequence(xs, ALPHA, T_STAR, start=start)
    last = steps[-1]
    return dict(t=len(xs), mean=last.mean, lo=last.lo, hi=last.hi,
                run_lo=last.run_lo, run_hi=last.run_hi, empty=bool(last.empty))


def lag1(xs) -> float | None:
    xs = np.asarray(list(xs), dtype=float)
    if len(xs) < 3 or np.std(xs[:-1]) == 0 or np.std(xs[1:]) == 0:
        return None
    return float(np.corrcoef(xs[:-1], xs[1:])[0, 1])


def read_ended(rows_window: list[dict], all_final: bool, today: str, emission_stopped: bool,
               c: str | None) -> bool:
    """No window row pending, every date's labels final, and one of: the run
    date is after the sunset; v4 emission stopped; the journal stopped."""
    if any(r["pending"] for r in rows_window) or not all_final:
        return False
    journal_stopped = c is None or _days(today, c) > STOP_AFTER_DAYS
    return today > SUNSET or emission_stopped or journal_stopped


def verdict(seq: dict, ended: bool, min_count: int = None) -> str:
    """First match wins (registration, Verdicts worded now). Gates are checked
    by the caller before this."""
    min_count = MIN_COUNT if min_count is None else min_count
    graded = seq["t"] >= min_count and seq["run_lo"] is not None
    if graded and seq["empty"]:
        return CS_EMPTY
    if graded and seq["run_lo"] > 0:
        return SELECTS
    if graded and seq["run_hi"] < 0:
        return INVERTED
    if graded and seq["run_lo"] > -REF_EFFECT and seq["run_hi"] < REF_EFFECT:
        return NULL
    if ended and seq["t"] >= min_count:
        return UNDERPOWERED
    if ended:
        return LAPSED
    return STILL_OPEN


# ════════════════════════════════════════════════════════════════════════════
# Re-prices: the previous sequence, kept in the private journal folder
# ════════════════════════════════════════════════════════════════════════════
#
# The per-date X values identify active dates, and with the book exports they
# could identify the taken plays, so they never go to backtests/study_output.
# They live in `journal/operator_read-state.json` (gitignored with `/journal/`).

def read_state(path: Path) -> tuple[dict | None, str | None]:
    """(the previous run's sequence or None, a problem in words or None)."""
    if not Path(path).exists():
        return None, None
    try:
        st = json.loads(Path(path).read_text())
        if not isinstance(st, dict) or not isinstance(st.get("obs"), dict):
            raise ValueError("no obs table")
        return st, None
    except (ValueError, OSError) as exc:
        return None, f"the re-price state is unreadable ({type(exc).__name__}); not compared"


def write_state(path: Path, obs: list[tuple], prefix_end: str | None, today: str) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps({"run_date": today, "prefix_end": prefix_end,
                                      "obs": {d: x for d, x, *_ in obs}}, sort_keys=True))


def changed_dates(obs: list[tuple], state: dict | None) -> list[str]:
    """Dates, on or before the previous run's prefix end, whose observation
    differs from the previous run's (changed, new, or gone)."""
    if not state:
        return []
    was = {d: float(x) for d, x in state["obs"].items()}
    end = state.get("prefix_end") or ""
    now = {d: x for d, x, *_ in obs}
    out = {d for d, x in now.items() if d <= end and (d not in was or abs(x - was[d]) > 1e-12)}
    out |= {d for d in was if d not in now}
    return sorted(out)


# ════════════════════════════════════════════════════════════════════════════
# Printed, never graded (each wrapped: a failure never stops the run)
# ════════════════════════════════════════════════════════════════════════════

def _mean_x(obs) -> str:
    xs = [x for _d, x, *_ in obs]
    return f"mean {np.mean(xs):+.3f} R on t={len(xs)}" if xs else "no observation"


def _subset_obs(labelled: dict, final_fn, keep) -> dict:
    sub = dict(labelled, rows=[r for r in labelled["rows"] if keep(r)])
    return observations(sub, final_fn)


def line1_late_as_taken(labelled, final_fn) -> str:
    o = observations(labelled, final_fn, taken=(TAKEN, LATE))
    return f"1. LATE counted as TAKEN: {_mean_x(o['obs'])}"


def line2_ladder(labelled, final_fn) -> str:
    ab = _subset_obs(labelled, final_fn, lambda r: r["tier"] in ("A", "B"))
    cv = _subset_obs(labelled, final_fn, lambda r: r["tier"] not in ("A", "B"))
    return (f"2. within ladder arm: Tier A+B {_mean_x(ab['obs'])}; "
            f"Tier C+VETO {_mean_x(cv['obs'])}")


def line3_no_repeat(labelled, final_fn, analysis_dates) -> str:
    taken_on = defaultdict(set)
    for r in labelled["rows"]:
        if r["label"] == TAKEN:
            taken_on[r["date"]].add(r["ticker"])

    def keep(r):
        if r["label"] != NOT_TAKEN:
            return True
        nxt = [a for a in analysis_dates if a > r["date"]][:3]
        return not any(r["ticker"] in taken_on.get(a, ()) for a in nxt)
    o = _subset_obs(labelled, final_fn, keep)
    return f"3. without passed-over rows taken on a repeat within 3 analysis dates: {_mean_x(o['obs'])}"


def _graded_rows(labelled, seq_obs) -> tuple[list[dict], list[dict]]:
    dates = {d for d, *_ in seq_obs}
    T = [r for r in labelled["rows"] if r["date"] in dates and r["label"] == TAKEN
         and r["R"] is not None and not r["pending"]]
    N = [r for r in labelled["rows"] if r["date"] in dates and r["label"] == NOT_TAKEN
         and r["R"] is not None and not r["pending"]]
    return T, N


def lines45_w0(labelled, seq_obs, w0_fn) -> list[str]:
    T, N = _graded_rows(labelled, seq_obs)
    w = {id(r): w0_fn(r) for r in T + N}
    wt = [w[id(r)] for r in T if w[id(r)] is not None]
    wn = [w[id(r)] for r in N if w[id(r)] is not None]
    out = ["4. signed W0_pct: TAKEN "
           + (f"{np.mean(wt):+.4f} on {len(wt)} rows" if wt else "n/a")
           + "; NOT TAKEN " + (f"{np.mean(wn):+.4f} on {len(wn)} rows" if wn else "n/a")
           + f" ({len(T) + len(N) - len(wt) - len(wn)} rows with no W0)"]
    xs = []
    for d in sorted({r["date"] for r in T}):
        tw = [w[id(r)] for r in T if r["date"] == d and w[id(r)] is not None]
        if not tw or np.mean(tw) == 0:
            continue
        s = np.sign(np.mean(tw))
        tR = [r["R"] for r in T if r["date"] == d and w[id(r)] is not None
              and np.sign(w[id(r)]) == s]
        nR = [r["R"] for r in N if r["date"] == d and w[id(r)] is not None
              and np.sign(w[id(r)]) == s]
        x = date_observation(tR, nR)
        if x is not None:
            xs.append(x)
    out.append("5. rows whose signed W0 has the sign of the date's TAKEN rows: "
               + (f"mean {np.mean(xs):+.3f} R on {len(xs)} dates" if xs else "no observation"))
    return out


def line6_capped(labelled, seq_obs, capped_fn, recs_by_key) -> str:
    T, N = _graded_rows(labelled, seq_obs)
    real = [r for r in T + N if r["source"] == "real"]
    caps = capped_fn(real, recs_by_key) or {}
    used = []
    for r in real:
        c = caps.get(r["key"]) or {}
        if c.get("R_prod") is None or c.get("R_capped") is None:
            continue
        if abs(c["R_prod"] - r["R"]) > TCF.REPRO_TOL:
            continue
        used.append(dict(r, R_capped=c["R_capped"]))
    cap_x, unc_x = [], []
    for d, rs in sorted(by_date(used).items()):
        a = [r for r in rs if r["label"] == TAKEN]
        b = [r for r in rs if r["label"] == NOT_TAKEN]
        xc = date_observation([r["R_capped"] for r in a], [r["R_capped"] for r in b])
        xu = date_observation([r["R"] for r in a], [r["R"] for r in b])
        if xc is not None and xu is not None:
            cap_x.append(xc)
            unc_x.append(xu)
    tail = (f"{len(T) + len(N) - len(real)} rows not real-source (not replayed), "
            f"{len(real) - len(used)} real rows not rebuilt or not reproduced")
    if not cap_x:
        return f"6. capped exit marks: no date with both arms rebuilt ({tail})"
    return (f"6. capped exit marks: mean {np.mean(cap_x):+.3f} R vs uncapped {np.mean(unc_x):+.3f} R "
            f"on the same {len(cap_x)} dates; {tail}")


def line7_pf(labelled, seq_obs) -> str:
    T, N = _graded_rows(labelled, seq_obs)
    pt, pn = P.pf(T), P.pf(N)
    diff, lo, hi = P.pf_paired_by_date(T, N)

    def f(x):
        return "n/a" if x is None else f"{x:.2f}"
    return (f"7. profit factor (beside mean R, never alone): TAKEN {f(pt)} (mean R "
            f"{np.mean([r['R'] for r in T]):+.3f}), NOT TAKEN {f(pn)} (mean R "
            f"{np.mean([r['R'] for r in N]):+.3f}); difference {f(diff)} CI [{lo:.2f}, {hi:.2f}]")


def priced_shares(labelled, o, emitted_fn) -> str:
    """Priced share of each arm on the prefix's active dates, gap flagged.

    TAKEN: priced TAKEN rows over TAKEN rows plus the journal's unpriced in-time
    taken plays. NOT TAKEN: priced NOT TAKEN rows over NOT TAKEN rows plus the
    emitted plays with no book row that the journal did not take (in time or
    late) and whose ticker was not HELD."""
    dates = set(o["active"])
    rows = [r for r in labelled["rows"] if r["date"] in dates]
    t_all = [r for r in rows if r["label"] == TAKEN]
    n_all = [r for r in rows if r["label"] == NOT_TAKEN]
    emitted = emitted_fn() or {}
    book_idents = {r["ident"] for r in labelled["rows"]}
    uk = labelled.get("unpriced_keys", {})
    held = labelled.get("held", {})
    t_unpriced = sum(len(uk.get(d, {}).get("taken", ())) for d in dates)
    n_unpriced = 0
    for d in dates:
        journal_keys = uk.get(d, {}).get("taken", set()) | uk.get(d, {}).get("late", set())
        for k in emitted.get(d, ()):
            if k in book_idents or k in journal_keys or k[1] in (held.get(d) or ()):
                continue
            n_unpriced += 1
    t_den = len(t_all) + t_unpriced
    n_den = len(n_all) + n_unpriced
    st = sum(1 for r in t_all if r["R"] is not None) / t_den if t_den else None
    sn = sum(1 for r in n_all if r["R"] is not None) / n_den if n_den else None
    line = (f"priced share: TAKEN {st if st is None else round(st, 3)} (unpriced taken plays "
            f"{t_unpriced}), NOT TAKEN {sn if sn is None else round(sn, 3)} (unpriced emitted "
            f"plays passed over {n_unpriced})")
    if st is not None and sn is not None and abs(st - sn) > PRICED_GAP_FLAG:
        line += f"\n  FLAG: the arms' priced shares differ by more than {PRICED_GAP_FLAG:.2f}"
    return line


def tier_counts(labelled, o) -> dict:
    T, N = _graded_rows(labelled, o["obs"])
    out = {}
    for arm, rs in (("TAKEN", T), ("NOT_TAKEN", N)):
        out[arm] = {t: sum(1 for r in rs if r["tier"] == t) for t in ("A", "B", "C", "VETO")}
    return out


def _safe(label: str, fn, *a) -> list[str]:
    try:
        out = fn(*a)
        return out if isinstance(out, list) else [out]
    except Exception as exc:  # noqa: BLE001 - printed only; never stops the run
        # The exception TYPE only: a message can carry a ticker or an identity key.
        return [f"{label}: could not be computed ({type(exc).__name__})"]


# ════════════════════════════════════════════════════════════════════════════
# Gates, the read, the look log
# ════════════════════════════════════════════════════════════════════════════

def g3_clock(labelled, obs, sessions) -> bool:
    """Every graded TAKEN row filled on or before the first session after D."""
    dates = {d for d, *_ in obs}
    for r in labelled["rows"]:
        if r["date"] in dates and r["label"] == TAKEN:
            if r["fill"] is None or r["fill"] > first_session_after(r["date"], sessions):
                return False
    return True


def append_look(rec: dict, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a") as fh:
        fh.write(json.dumps(rec, sort_keys=True) + "\n")


def _fmt(x) -> str:
    return "n/a" if x is None else f"{x:+.3f}"


def run(rows: list[dict], today: str, *, trades_path: Path = TRADES_CSV,
        open_book_path: Path = OPEN_BOOK_CSV, analysis_dates: list[str] | None = None,
        sessions: list[str] | None = None, era_ok: bool = True, cache_fn=None,
        emission_fn=None, verdict_path: Path = VERDICT_JSON, looks_path: Path = LOOKS_JSONL,
        state_path: Path = STATE_JSON, w0_fn=None, capped_fn=None,
        recs_by_key: dict | None = None, emitted_fn=None, min_count: int | None = None) -> str:
    """The whole forward read on slim rows (`row_of`). Returns the token.

    Prints the stored verdict of record first when there is one, then the
    current sequence labelled descriptive. Appends one look-log line."""
    min_count = MIN_COUNT if min_count is None else min_count
    analysis_dates = sorted(analysis_dates or [])
    sessions = sorted(sessions) if sessions is not None else spy_sessions()
    cache_fn = cache_fn or TCF.cache_state
    emission_fn = emission_fn or (lambda: TCF.emission_state())
    w0_fn = w0_fn or (lambda r: None)
    capped_fn = capped_fn or TCF.capped_R_for
    emitted_fn = emitted_fn or (lambda: {})

    stored, verdict_unreadable = None, False
    if verdict_path.exists():
        try:
            stored = json.loads(verdict_path.read_text())
            if not isinstance(stored, dict) or "token" not in stored:
                raise ValueError("no token")
        except (ValueError, OSError) as exc:
            stored, verdict_unreadable = None, True
            print(f"the verdict file is unreadable ({type(exc).__name__}): this run reads as "
                  f"having no stored verdict and will NOT store one over it")
    if stored:
        print(f">>> operator_read verdict of record: {stored['token']} (t={stored['t']}, "
              f"interval [{_fmt(stored['run_lo'])}, {_fmt(stored['run_hi'])}] R, stored "
              f"{stored['run_date']}) <<<")
        print("the current sequence below is DESCRIPTIVE; it never replaces the stored token")

    look = {"run_date": today, "C": None, "prefix_end": None, "t": 0, "counts": {}}

    def finish(token: str) -> str:
        out = stored["token"] if stored else token
        append_look({**look, "token": out}, looks_path)
        return out

    # G1, G2, G4 before any journal row is read into a figure.
    if not era_ok:
        print(f">>> operator_read {REFUSED}: G1 the export is not {STUDY_ERA} <<<")
        return finish(REFUSED)
    if not Path(trades_path).exists() or not Path(open_book_path).exists():
        print(f">>> operator_read {REFUSED}: G2 a journal file is missing <<<")
        return finish(REFUSED)
    trades, ob = read_csv(trades_path), read_csv(open_book_path)
    ob, bad_asof = clean_book(ob)
    c = coverage_end(ob)
    look["C"] = c
    if c is None:
        print(f">>> operator_read {REFUSED}: G2 the coverage end C cannot be read <<<")
        return finish(REFUSED)
    cache = cache_fn()
    if cache is None:
        print(f">>> operator_read {REFUSED}: G4 no option-cache folder <<<")
        return finish(REFUSED)

    labelled = label_rows(rows, trades, ob, sessions, analysis_dates)
    final_fn = lambda d: labels_final(d, c, analysis_dates)  # noqa: E731
    o = observations(labelled, final_fn)
    if not g3_clock(labelled, o["obs"], sessions):
        print(f">>> operator_read {REFUSED}: G3 a graded TAKEN row filled after the first "
              f"session after its signal date <<<")
        return finish(REFUSED)

    xs = [x for _d, x, *_ in o["obs"]]
    seq = run_sequence(xs, min_count)
    n = o["counts"]
    try:
        state = emission_fn()
    except Exception as exc:  # noqa: BLE001 - unknown, not stopped
        print(f"emission state unreadable ({type(exc).__name__}): unknown, not stopped")
        state = None
    em = TCF.emission_stopped(state, today)
    window = labelled["rows"]
    all_final = all(final_fn(d) for d in {r["date"] for r in window})
    ended = read_ended(window, all_final, today, em["stopped"], c)
    token = verdict(seq, ended, min_count)

    prev, problem = read_state(state_path)
    if problem:
        print(problem)
    changed = changed_dates(o["obs"], prev)
    write_state(state_path, o["obs"], o["prefix_end"], today)
    look.update(prefix_end=o["prefix_end"], t=seq["t"],
                counts={"TAKEN": n.get("rows_taken", 0), "NOT_TAKEN": n.get("rows_not_taken", 0)})

    # 8. counts (always printed)
    print(f"8. counts: active dates {len(o['active'])}; observations t={seq['t']} "
          f"(minimum {min_count}); rows TAKEN {n.get('rows_taken', 0)}, NOT TAKEN "
          f"{n.get('rows_not_taken', 0)}; LATE {n.get('late', 0)}; HELD {n.get('held', 0)}; "
          f"dates with no snapshot {n.get('no_snapshot_dates', 0)}; unpriced journal rows "
          f"{labelled['unpriced']}; rows with no R: TAKEN {n.get('no_R_taken', 0)}, NOT TAKEN "
          f"{n.get('no_R_not_taken', 0)}; dates empty after drops {n.get('empty_after_drops', 0)}; "
          f"journal rows with an unreadable date {labelled['bad_dates']}; open_book rows with "
          f"an unreadable as_of_date {bad_asof}")
    for ln in _safe("priced share", priced_shares, labelled, o, emitted_fn):
        print("  " + ln)
    # 9. coverage end, cache, tiers per arm (counts)
    print(f"9. coverage end C {c}; option-cache files {cache.get('n_files')}")
    if seq["run_lo"] is not None:       # below the minimum count a tier count can name a play
        for ln in _safe("tier counts", lambda: f"  rows per tier and arm {tier_counts(labelled, o)}"):
            print(ln)
    print(f"complete prefix ends at {o['prefix_end']}"
          + (f"; the date that ends it is {o['stall']} ({o['stall_reason']})" if o["stall"] else ""))
    if changed:
        print(f"re-price: the whole sequence was recomputed; changed dates {', '.join(changed)}")

    if seq["run_lo"] is not None:       # set by run_sequence only from t = min_count
        label = "descriptive" if stored else "graded"
        print(f"{label} interval (running intersection from t={min_count}): "
              f"[{seq['run_lo']:+.3f}, {seq['run_hi']:+.3f}] R; mean X {seq['mean']:+.3f} R; "
              f"lag-1 autocorrelation of X {_fmt(lag1(xs))}")
        print("printed, never graded:")
        for ln in (_safe("1", line1_late_as_taken, labelled, final_fn)
                   + _safe("2", line2_ladder, labelled, final_fn)
                   + _safe("3", line3_no_repeat, labelled, final_fn, analysis_dates)
                   + _safe("4-5", lines45_w0, labelled, o["obs"], w0_fn)
                   + _safe("6", line6_capped, labelled, o["obs"], capped_fn, recs_by_key)
                   + _safe("7", line7_pf, labelled, o["obs"])):
            print("  " + ln)
        if token == SELECTS and seq["run_lo"] < REF_EFFECT:
            print("  the pick adds value, and less than the reference size of 0.25 R")
    else:
        print(f"below the minimum count ({seq['t']} of {min_count}): counts only")

    if token == UNDERPOWERED:
        print("could not see one: the interval is above, not a finding of no effect")
    if token == LAPSED:
        print("the read ended below the minimum count; the pick stays ungraded")
    print(f">>> operator_read {token}{' (descriptive)' if stored else ''} <<<")
    if token in STORED_TOKENS and verdict_unreadable:
        print(f"{token} was NOT stored: the existing verdict file is unreadable; fix it by hand")
    elif token in STORED_TOKENS and not stored:
        verdict_path.parent.mkdir(parents=True, exist_ok=True)
        verdict_path.write_text(json.dumps({"token": token, "t": seq["t"], "run_lo": seq["run_lo"],
                                            "run_hi": seq["run_hi"], "run_date": today},
                                           indent=1, sort_keys=True))
    return finish(token)


# ════════════════════════════════════════════════════════════════════════════
# Gate G5: the calibration (build only; labels shuffled, never contrasted)
# ════════════════════════════════════════════════════════════════════════════
#
# THE TRUE LABELS ARE NEVER CONTRASTED. `g5_pool` strips every label: a date
# enters as its closed priced TAKEN-or-NOT-TAKEN R values, SORTED (so their
# order carries no label), and the count k of TAKEN among them. `shuffled_x`
# chooses which k are "taken" uniformly at random on every call. Nothing in
# this section calls `date_observation` or `observations`.

def g5_pool(labelled: dict, final_fn, lo: str = G5_START, hi: str = G5_END) -> tuple[list, dict]:
    """`([(date, sorted R values, k)], counts)` over in-sample active dates.
    Pending rows are left out (the closed rule); non-final dates are out."""
    groups = by_date(labelled["rows"])
    pool, n = [], defaultdict(int)
    for d in sorted(groups):
        if not lo <= d <= hi:
            continue
        rs = groups[d]
        n["late"] += sum(1 for r in rs if r["label"] == LATE)
        n["held"] += sum(1 for r in rs if r["label"] == HELD)
        if not final_fn(d):
            n["dates_not_final"] += 1
            continue
        has_t = any(r["label"] == TAKEN for r in rs)
        has_n = any(r["label"] == NOT_TAKEN for r in rs)
        if d in labelled["no_snapshot"]:
            n["no_snapshot_dates"] += 1 if has_t else 0
            continue
        if not (has_t and has_n):
            continue
        n["active_dates"] += 1
        use = [r for r in rs if r["label"] in (TAKEN, NOT_TAKEN)]
        n["pending_rows"] += sum(1 for r in use if r["pending"])
        use = [r for r in use if not r["pending"] and r["R"] is not None]
        k = sum(1 for r in use if r["label"] == TAKEN)
        if k == 0 or k == len(use):
            n["empty_after_drops"] += 1
            continue
        pool.append((d, tuple(sorted(r["R"] for r in use)), k))
    return pool, dict(n)


def shuffled_x(values, k: int, rng: np.random.Generator) -> float:
    """One within-date shuffle: k of the date's values drawn as "taken"
    uniformly at random; mean of those minus mean of the rest."""
    v = np.asarray(values, dtype=float)
    idx = rng.permutation(len(v))
    return float(v[idx[:k]].mean() - v[idx[k:]].mean())


def draw_blocks(m: int, n_obs: int, block: int, rng: np.random.Generator) -> list[int]:
    """Indices of moving blocks of `block` consecutive dates (start drawn with
    replacement), joined and cut to `n_obs`."""
    out: list[int] = []
    while len(out) < n_obs:
        s = int(rng.integers(0, m - block + 1))
        out.extend(range(s, s + block))
    return out[:n_obs]


def block_length(m: int) -> int:
    return G5_BLOCK if m >= G5_SHORT_BELOW else G5_BLOCK_SHORT


def null_sequences(pool: list, n_seq: int = G5_N, seq_len: int = G5_SEQ_LEN,
                   seed: int = G5_SEED) -> tuple[np.ndarray, int]:
    """`(n_seq x seq_len shuffled X, block length)`; labels re-shuffled for every
    drawn date."""
    m = len(pool)
    block = block_length(m)
    if m < block:
        raise ValueError(f"G5 needs at least {block} active dates; found {m}")
    rng = np.random.default_rng(seed)
    out = np.empty((n_seq, seq_len))
    for i in range(n_seq):
        for j, ix in enumerate(draw_blocks(m, seq_len, block, rng)):
            _d0, vals, k = pool[ix]
            out[i, j] = shuffled_x(vals, k, rng)
    return out, block


def ever_excludes_zero(xs, min_count: int) -> bool:
    """Does the running intersection from `min_count` exclude 0 at any t?"""
    for st in CS.sequence(list(xs), ALPHA, T_STAR, start=min_count):
        if st.run_lo is not None and (st.run_lo > 0 or st.run_hi < 0):
            return True
    return False


def exclusion_share(seqs: np.ndarray, min_count: int) -> float:
    return float(np.mean([ever_excludes_zero(s, min_count) for s in seqs]))


def shuffled_lag1(pool: list, n: int = G5_AC_SHUFFLES, seed: int = G5_SEED + 1) -> float | None:
    """Median over `n` shuffles of the lag-1 autocorrelation of the in-sample X
    in date order, each X on shuffled labels."""
    rng = np.random.default_rng(seed)
    vals = [lag1([shuffled_x(v, k, rng) for _d0, v, k in pool]) for _ in range(n)]
    vals = [v for v in vals if v is not None]
    return float(np.median(vals)) if vals else None


def calibrate(labelled: dict, final_fn, n_seq: int = G5_N, seq_len: int = G5_SEQ_LEN,
              seed: int = G5_SEED, ac_shuffles: int = G5_AC_SHUFFLES) -> dict:
    """G5. The ladder 30 -> 50 -> 75; the first rung at or below G5_BOUND wins;
    `chosen` None when none passes."""
    pool, n = g5_pool(labelled, final_fn)
    seqs, block = null_sequences(pool, n_seq, seq_len, seed)
    shares, chosen = {}, None
    for rung in G5_LADDER:
        shares[rung] = exclusion_share(seqs, rung)
        if shares[rung] <= G5_BOUND:
            chosen = rung
            break
    return {"counts": {**n, "unpriced_journal_rows": labelled["unpriced"],
                       "journal_rows_unreadable_date": labelled.get("bad_dates", 0),
                       "pool_dates": len(pool)},
            "block": block, "n_sequences": n_seq, "seq_len": seq_len, "seed": seed,
            "shares": {str(k): v for k, v in shares.items()}, "bound": G5_BOUND,
            "chosen_min_count": chosen,
            "lag1_shuffled_median": shuffled_lag1(pool, ac_shuffles, seed + 1)}


def print_g5(res: dict) -> None:
    n = res["counts"]
    print(f"G5 in-sample {G5_START}..{G5_END}: active dates {n.get('active_dates', 0)}; "
          f"dates lost to no snapshot {n.get('no_snapshot_dates', 0)}; LATE rows "
          f"{n.get('late', 0)}; HELD rows {n.get('held', 0)}; unpriced journal rows "
          f"{n.get('unpriced_journal_rows', 0)}; dates empty after drops "
          f"{n.get('empty_after_drops', 0)}; dates not final {n.get('dates_not_final', 0)}; "
          f"pending rows left out {n.get('pending_rows', 0)}; journal rows with an unreadable "
          f"date {n.get('journal_rows_unreadable_date', 0)}; usable dates in the resample pool "
          f"{n.get('pool_dates', 0)}")
    print(f"block length {res['block']}; {res['n_sequences']} sequences of {res['seq_len']}")
    for rung, share in res["shares"].items():
        print(f"  minimum count {rung}: share ever excluding zero {share:.4f} "
              f"({'passes' if share <= res['bound'] else 'fails'} at {res['bound']})")
    print(f"lag-1 autocorrelation of X on shuffled labels (median of {G5_AC_SHUFFLES}): "
          f"{_fmt(res['lag1_shuffled_median'])}")
    if res["chosen_min_count"] is None:
        print(">>> operator_read G5 FAILS at every rung: the build stops; a new registration "
              "is needed <<<")
    else:
        print(f">>> operator_read G5 chosen minimum count {res['chosen_min_count']} <<<")


# ════════════════════════════════════════════════════════════════════════════
# Export readers and main
# ════════════════════════════════════════════════════════════════════════════

def _analysis_rows(era: str | None = None, path: Path | None = None) -> list:
    path = Path(path) if path else era_mod.resolve_paths(era)["analysis"]
    if not path.exists():
        return []
    rows, _info = era_mod.drop_sealed(list(book_mod._build_analysis_lookup(path).values()), "date")
    return rows


def analysis_dates(era: str | None = None, path: Path | None = None) -> list[str]:
    """Every signal date in the v4 AnalysisClaude export, the source
    `tier_contrast_forward.newest_emission_date` reads."""
    return sorted({str(r.get("date"))[:10] for r in _analysis_rows(era, path)
                   if _iso_ok(str(r.get("date"))[:10])})


def emitted_keys(era: str | None = None) -> dict:
    """`{date: {identity_key}}` of every emitted play in the export."""
    out = defaultdict(set)
    for r in _analysis_rows(era):
        d = str(r.get("date"))[:10]
        if _iso_ok(d):
            out[d].add(identity_key(d, r.get("ticker", ""), r.get("play", "")))
    return out


def default_w0(rec_by_key: dict):
    """Signed entry-session move, as `next_day_move` signs `W0_pct`."""
    from scripts.backtest_study.f2_management.next_day_move import direction_sign
    from scripts.backtest_study.lib.underlying import load_bars, move_windows

    def w0(r):
        rec = rec_by_key.get(r["key"])
        s = direction_sign(r["structure"])
        if rec is None or s is None:
            return None
        mw = move_windows(rec["t"], load_bars(r["ticker"]))
        return mw["W0"]["pct"] * s if mw.get("W0") else None
    return w0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--calibrate", action="store_true",
                    help="gate G5 on in-sample dates (shuffled labels only); build only")
    ap.add_argument("--trades", type=Path, default=TRADES_CSV)
    ap.add_argument("--open-book", type=Path, default=OPEN_BOOK_CSV)
    args = ap.parse_args(argv)

    era = era_mod.requested_era()
    if era not in (era_mod.CURRENT, STUDY_ERA):
        print(f"operator_read refuses era {era!r}: it reads {STUDY_ERA} only; "
              f"{era} has no forward dates.", file=sys.stderr)
        return EXIT_WRONG_ERA
    print(f"operator_read — registration {REGISTRATION} (accepted {ACCEPTED}); era {STUDY_ERA}")
    recs, diag = load_book(era=era, include_bs=False, include_pending=True)
    era_ok = diag.get("era") == STUDY_ERA
    rows = [row_of(r) for r in recs]
    dates = analysis_dates(era)

    if args.calibrate:
        if not era_ok or not args.trades.exists() or not args.open_book.exists():
            print(f">>> operator_read G5 {REFUSED}: era or journal missing <<<")
            return 2
        trades, ob = read_csv(args.trades), read_csv(args.open_book)
        ob, _bad = clean_book(ob)
        c = coverage_end(ob)
        try:
            labelled = label_rows(rows, trades, ob, spy_sessions(), dates, lo=G5_START, hi=G5_END)
            res = calibrate(labelled, lambda d: labels_final(d, c, dates))
        except Exception as exc:  # noqa: BLE001 - the type only; a message can carry a key
            print(f">>> operator_read G5 could not run ({type(exc).__name__}) <<<")
            return EXIT_G5_FAILED
        print_g5(res)
        G5_JSON.parent.mkdir(parents=True, exist_ok=True)
        G5_JSON.write_text(json.dumps({**res, "run_date": _date.today().isoformat()},
                                      indent=1, sort_keys=True))
        return 0 if res["chosen_min_count"] is not None else EXIT_G5_FAILED

    by_key = {row["key"]: rec for rec, row in zip(recs, rows)}
    real_by_key = {row["key"]: rec for rec, row in zip(recs, rows) if row["source"] == "real"}
    run(rows, _date.today().isoformat(), trades_path=args.trades, open_book_path=args.open_book,
        analysis_dates=dates, era_ok=era_ok, emission_fn=lambda: TCF.emission_state(era),
        w0_fn=default_w0(by_key), recs_by_key=real_by_key, emitted_fn=lambda: emitted_keys(era))
    return 0


if __name__ == "__main__":
    sys.exit(main())
