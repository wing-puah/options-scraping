"""weak_close_reversal — does a US equity ETF still bounce the session after a close near its low?

Registration: research/pre-registrations/f1_selection/signal/weak_close_reversal.md.
Every constant, window, gate, seed and verdict word below is that file's. Read
it before changing anything here. While `REGISTERED` is None the default run
refuses before it computes any outcome; only `--calibrate` works.

WHAT IT ASKS
------------
IBS_s = (C_s - L_s) / (H_s - L_s) on raw prices. An event is IBS_s <= 0.20,
with a 1e-5 tolerance for feed rounding (Pagonidis 2013). Graded on SPY, QQQ and IWM, signal sessions 2013-05-13 to
2026-12-22, close to next close on adjusted closes, net of 2 bps a side.

Per ETF: mean net event return - mean return of that ETF's other sessions.
Delta is the EQUAL-WEIGHT mean of the three per-ETF deltas, never a pool of raw
returns. Joint bootstrap over fixed blocks of 5 sessions (10,000 draws).

GATES
-----
  GE   data: spans, close/adj ratio, pinned sha256 of the raw rows (exit 3)
  GC   share of no-effect sims with lo > 0 at most 3.75%, on two scrambled nulls
  GPW  power at least 80% at the published size, on both nulls
  GL   leave one calendar year out; GR 2022 on; GP flags moved 7 sessions later

Clock C needs the close it trades at. It replicates the published effect and is
not shown to be executable. SMH, clock O and the rest are printed only.

The holdout seal does not apply: no flow signal, play or backtest row is read.
Nothing ships from this study. Run:

    python -m scripts.backtest_study.f1_selection.signal.weak_close_reversal --calibrate
    python -m scripts.backtest_study run weak_close_reversal               (first graded run)
    python -m scripts.backtest_study run weak_close_reversal --refresh     (later forward reads)

The first graded run takes NO --refresh: the cache already ends 2026-12-23, and a
new fetch would replace every adjusted close.
"""
from __future__ import annotations

import argparse
import hashlib
import math
import sys
from dataclasses import dataclass, fields
from datetime import date, timedelta
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.backtest_study.f1_selection.regime.tail_breach import ratio_problems  # noqa: E402
from scripts.backtest_study.f1_selection.regime.tail_breach_intraday import read_ohlc  # noqa: E402
from scripts.backtest_study.f1_selection.signal import calendar_drift as CD  # noqa: E402
from scripts.backtest_study.lib import confidence_sequence as CS  # noqa: E402
from scripts.backtest_study.lib import era as era_mod  # noqa: E402
from scripts.backtest_study.lib import pbo as PBO  # noqa: E402
from scripts.backtest_study.lib.provenance import git as _git  # noqa: E402

REGISTRATION = "research/pre-registrations/f1_selection/signal/weak_close_reversal.md"
REGISTERED: str | None = "2026-12-24"

# --- constants fixed by the registration -------------------------------------
GRADED_ETFS = ("SPY", "QQQ", "IWM")
PRINTED_ETF = "SMH"
THRESHOLD = 0.20                 # event: IBS <= THRESHOLD + TIE_TOL
TIE_TOL = 1e-5                   # feed rounding: a true tie at the threshold is an event
THRESHOLD_LOW = 0.10             # printed only: IBS < THRESHOLD_LOW
COST = 0.0004                    # per event session: 2 bps a side
REF_NET = 0.00188                # published in-sample size, net of COST
POP_RANGES = {                   # by SIGNAL session, inclusive
    "PRIOR": ("1900-01-01", "2013-05-10"),
    "GRADED": ("2013-05-13", "2026-12-22"),
    "FORWARD": ("2026-12-23", "9999-12-31"),
}
GRADED_LAST_CLOSE = "2026-12-23"  # the close the last graded return ends at
BLOCK = 5
BLOCK_SENSITIVITY = (1, 21)
BOOT_N = 10_000
MAX_DROPPED = 0.01               # unusable draws above this share: the interval is not finite
SEED = 20261224
RV = 21                          # sessions in the trailing sigma

CAL_SIMS = 2000                  # GC, GPW
CAL_DRAWS = 1000
OFFSET_MIN = 22
GC_MAX = 0.0375
POWER_MIN = 0.80
RECENT_START = "2022-01-03"      # GR
PLACEBO_SHIFT = 7                # GP

FWD_BASE = 252                   # forward read: daily returns in the trailing mean
FWD_ALPHA = 0.05
FWD_T_STAR = 300                 # event dates the sequence is tuned to
FWD_MIN_DATES = 120
FWD_LAPSE = "2031-12-31"

# printed only
SMA_N = 200
HALF_LIFE_YEARS = 3.0
PBO_THRESHOLDS = (0.10, 0.20, 0.30)
PBO_S = 16
BUCKET_EDGES = (0.2, 0.4, 0.6, 0.8)

# GE
START_LATEST = {"SPY": "1993-01-29", "QQQ": "1999-03-10", "IWM": "2000-05-26"}
CLOSE_TOL = 1e-6
RAW_SHA256 = {                   # raw rows to GRADED_LAST_CLOSE; SMH's is printed, never refuses
    "SPY": "0a36e74b8bc3b660b498cc6562b352d5c049bcea7ed12d83492b713007586c8c",
    "QQQ": "24b456ccbfa4d890f07706565d6311721f74069cac7349369fea64742875bc53",
    "IWM": "43d7af1fc2ce0399b23cb5454fc730403f87c2f976a8c5e26bcef40e23d8990f",
    "SMH": "d33b5d91c2dee1a3fed553f1f2a263d14d4b6af425ae26c1f269b541f504b42a",
}
FETCH_START = "1993-01-01"
CACHE_DIR = ROOT / "backtests" / "weak_close_reversal"

CANDIDATE, DECAYED, FRAGILE, NULL = "CANDIDATE", "DECAYED", "FRAGILE", "NULL"
REVERSED, UNDERPOWERED = "REVERSED", "UNDERPOWERED"
HOLDS, GONE, STILL_OPEN, LAPSED = "HOLDS", "GONE", "STILL-OPEN", "LAPSED"
BANNER = ("SPY, QQQ and IWM next-session return after IBS <= 0.20, close to close, net 2 bps a side, "
          "vs other sessions, signals 2013-05-13 to 2026-12-22")
BANNER_FWD = "signal sessions from 2026-12-23, confidence sequence"

# Exit 2: any era but `current`. Exit 3: GE. Exit 4: not registered yet.
EXIT_INPUT = era_mod.EXIT_ERA_MISMATCH
EXIT_UNREGISTERED = 4
DESIGNED_REFUSAL_EXIT_CODES = {2, 3, 4}
# Header provenance the runner reads by ast (docs/architecture.md, Header declarations).
HEADER_ERA = "none (daily market bars only)"
HEADER_INPUTS = ["backtests/weak_close_reversal/SPY.csv", "backtests/weak_close_reversal/QQQ.csv",
                 "backtests/weak_close_reversal/IWM.csv", "backtests/weak_close_reversal/SMH.csv"]


class Refused(Exception):
    def __init__(self, code: int, message: str):
        super().__init__(message)
        self.code = code
        self.message = message


# ════════════════════════════════════════════════════════════════════════════
# Data
# ════════════════════════════════════════════════════════════════════════════

CSV_HEADER = "date,open,high,low,close,adj_close"


def merge_lines(stored: list[str], fetched: list[tuple[str, list[float]]]) -> list[str]:
    """The refreshed file's data lines. A stored row keeps its first five fields
    exactly as stored; only sessions after the last stored one are appended. Every
    adjusted close comes from the one new fetch, so returns across the join are on
    one basis. A stored session the fetch lacks refuses."""
    adj = {d: v[4] for d, v in fetched}
    missing = [x[:10] for x in stored if x[:10] not in adj]
    if missing:
        raise Refused(EXIT_INPUT, f"GE: the new fetch lacks {len(missing)} stored session(s), first "
                                  f"{missing[0]}; the file is unchanged. Exit 3.")

    def num(v):
        return repr(v) if v == v else ""

    last = stored[-1][:10] if stored else ""
    kept = [",".join([*x.split(",")[:5], num(adj[x[:10]])]) for x in stored]
    return kept + [",".join([d, *map(num, v)]) for d, v in fetched if d > last]


def interior_dates(stored: list[str], fetched: list[tuple[str, list[float]]]) -> list[str]:
    """Fetched dates inside the stored span that the stored file lacks. The
    append-only rule never backfills them; they are only noted."""
    have = {x[:10] for x in stored}
    if not have:
        return []
    first, last = min(have), max(have)
    return [d for d, _ in fetched if first < d < last and d not in have]


def data_lines(path: Path) -> list[str]:
    return [x for x in path.read_text().splitlines()[1:] if x.strip()]


def raw_sha256(path: Path) -> str:
    """sha256 of `date,open,high,low,close` as stored, for rows to GRADED_LAST_CLOSE."""
    rows = [",".join(x.split(",")[:5]) for x in data_lines(path) if x[:10] <= GRADED_LAST_CLOSE]
    return hashlib.sha256("\n".join(rows).encode("utf-8")).hexdigest()


def fetch(name: str, cache_dir: Path) -> Path:
    """yfinance (auto_adjust=False) merged into `<cache_dir>/<name>.csv` by
    `merge_lines`. A bar dated today is kept only after 16:30 New York time."""
    import pandas as pd
    import yfinance as yf
    now = CD._ny_now()
    today = now.date().isoformat()
    df = yf.download(name, start=FETCH_START, end=(now.date() + timedelta(days=1)).isoformat(),
                     auto_adjust=False, progress=False)
    if df is None or df.empty:
        raise Refused(EXIT_INPUT, f"GE: yfinance returned no rows for {name}. Exit 3.")

    def col(c):
        x = df[c]
        return x.iloc[:, 0] if isinstance(df.columns, pd.MultiIndex) else x

    table = np.column_stack([col(c).to_numpy(dtype=float)
                             for c in ("Open", "High", "Low", "Close", "Adj Close")])
    keep_today = now.strftime("%H:%M") >= CD.NY_CLOSE_SETTLED
    fetched = []
    for ds, vals in zip(pd.DatetimeIndex(df.index).strftime("%Y-%m-%d"), table.tolist()):
        if ds < today or (ds == today and keep_today):
            if vals[3] == vals[3]:
                fetched.append((ds, vals))
    path = cache_dir / f"{name}.csv"
    stored = data_lines(path) if path.exists() else []
    lines = merge_lines(stored, fetched)
    gaps = interior_dates(stored, fetched)
    if gaps:
        print(f"note: the {name} fetch holds {len(gaps)} interior date(s) the stored file lacks, not "
              f"backfilled: {', '.join(gaps[:5])}")
    cache_dir.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text("\n".join([CSV_HEADER, *lines]) + "\n")
    tmp.replace(path)
    print(f"fetched {name} -> {path} ({len(lines)} rows)")
    return path


def load_rows(refresh: bool, cache_dir: Path) -> dict[str, list[tuple]]:
    """{ETF: (date, open, high, low, close, adj_close) rows}. A missing graded
    file refuses; a missing SMH file only drops the SMH lines. A failed SMH fetch
    is noted and the stored file, if any, is used."""
    names = (*GRADED_ETFS, PRINTED_ETF)
    if refresh:
        for name in names:
            try:
                fetch(name, cache_dir)
            except Exception as exc:  # empty, network, yfinance schema, or a merge refusal
                if name == PRINTED_ETF:
                    print(f"note: {name} was not refreshed ({exc}); it is printed only, so the run "
                          f"goes on with the stored file")
                    continue
                if isinstance(exc, Refused):
                    raise
                raise Refused(EXIT_INPUT, f"GE: fetching {name} failed ({exc}). Exit 3.")
    out = {}
    for name in names:
        path = cache_dir / f"{name}.csv"
        if path.exists():
            out[name] = read_ohlc(path)
        elif name in GRADED_ETFS:
            raise Refused(EXIT_INPUT, f"GE: {path} is missing; pass --refresh to fetch it. Exit 3.")
    return out


def bad_bars(high: np.ndarray, low: np.ndarray, close: np.ndarray) -> np.ndarray:
    """H < L, or a close outside [L, H] by more than CLOSE_TOL relative. Resolved at
    build (2026-12-24): a bar missing its high, low or close is not valid either."""
    with np.errstate(invalid="ignore"):
        return (~np.isfinite(high + low + close) | (high < low)
                | (close < low * (1 - CLOSE_TOL)) | (close > high * (1 + CLOSE_TOL)))


def ratio_lines(name: str, rows: list[tuple]) -> list[str]:
    return [f"{name}: {p}" for p in ratio_problems([(r[0], r[4], r[5]) for r in rows])]


def ge_problems(name: str, rows: list[tuple]) -> list[str]:
    """GE's refusals for one graded file. Resolved at build (2026-12-24): duplicate
    dates refuse too, as in calendar_drift."""
    if not rows:
        return [f"{name}: no rows"]
    dates = [r[0] for r in rows]
    out = []
    dup = sorted({a for a, b in zip(dates, dates[1:]) if a == b})
    if dup:
        out.append(f"{name}: duplicate dates {', '.join(dup[:5])}")
    if dates[0] > START_LATEST[name]:
        out.append(f"{name}: starts {dates[0]}, after {START_LATEST[name]}")
    if GRADED_LAST_CLOSE not in dates:
        out.append(f"{name}: has no {GRADED_LAST_CLOSE} session (last is {dates[-1]})")
    return out + ratio_lines(name, rows)


# ════════════════════════════════════════════════════════════════════════════
# Signal and return clocks. Pure; one ETF's sessions in, one value per SIGNAL session out.
# ════════════════════════════════════════════════════════════════════════════

def session_ibs(high: np.ndarray, low: np.ndarray, close: np.ndarray) -> np.ndarray:
    """(C - L) / (H - L) from RAW prices; NaN where H == L or the bar is bad."""
    rng = high - low
    ok = np.isfinite(rng) & (rng > 0) & np.isfinite(close) & ~bad_bars(high, low, close)
    return np.where(ok, (close - low) / np.where(ok, rng, 1.0), np.nan)


def flags(ibs: np.ndarray, thr: float = THRESHOLD, strict: bool = False) -> np.ndarray:
    with np.errstate(invalid="ignore"):
        return (ibs < thr) if strict else (ibs <= thr + TIE_TOL)


def clock_c(adj: np.ndarray, h: int = 1) -> np.ndarray:
    """R_h(s) = A_{s+h} / A_s - 1, stored at the signal session s."""
    out = np.full(len(adj), np.nan)
    if len(adj) > h:
        out[:-h] = adj[h:] / adj[:-h] - 1.0
    return out


def clock_o(open_: np.ndarray, close: np.ndarray) -> np.ndarray:
    """R_O(s) = C_{s+1} / O_{s+1} - 1 on raw prices, stored at s."""
    out = np.full(len(close), np.nan)
    out[:-1] = close[1:] / open_[1:] - 1.0
    return out


def overnight(r_c: np.ndarray, r_o: np.ndarray) -> np.ndarray:
    """R_N(s) = (1 + R_C) / (C_{s+1} / O_{s+1}) - 1. A dividend is inside R_C, so inside R_N."""
    return (1.0 + r_c) / (1.0 + r_o) - 1.0


def trailing(x: np.ndarray, n: int, fn) -> np.ndarray:
    """fn over the n values ending at s, inclusive; NaN until n finite values exist."""
    out = np.full(len(x), np.nan)
    if len(x) >= n:
        out[n - 1:] = fn(np.lib.stride_tricks.sliding_window_view(x, n), axis=1)
    return out


def realized(adj: np.ndarray) -> np.ndarray:
    """A_s / A_{s-1} - 1, which is R_C(s-1): the daily return already known at the close of s."""
    out = np.full(len(adj), np.nan)
    out[1:] = adj[1:] / adj[:-1] - 1.0
    return out


def quiet_base(r: np.ndarray, ibs: np.ndarray) -> np.ndarray:
    """Forward read's trailing mean at s: the mean of R_C over the eligible
    NON-EVENT sessions among s-252..s-1. Resolved at build (2026-12-24): NaN until
    252 earlier sessions exist on the calendar."""
    quiet = eligible(ibs, r) & ~flags(ibs)
    total = trailing(np.where(quiet, r, 0.0), FWD_BASE, np.sum)
    count = trailing(quiet.astype(float), FWD_BASE, np.sum)
    out = np.full(len(r), np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        out[1:] = (total / count)[:-1]                   # the window ends at s-1
    return out


def sample_sd(w: np.ndarray, axis: int) -> np.ndarray:
    return np.std(w, axis=axis, ddof=1)


# ════════════════════════════════════════════════════════════════════════════
# The panel: sessions x ETFs on the union calendar
# ════════════════════════════════════════════════════════════════════════════

@dataclass
class Panel:
    """Every array but `dates` is (sessions, ETFs), indexed by the SIGNAL session."""
    names: tuple[str, ...]
    dates: np.ndarray           # (T,) ISO strings
    ends: np.ndarray            # (T,) the next session's date, where R_C ends; "" at the last
    ibs: np.ndarray
    r: np.ndarray               # clock C
    r2: np.ndarray              # clock C over 2 and 3 sessions, printed only
    r3: np.ndarray
    ro: np.ndarray
    rn: np.ndarray
    sigma: np.ndarray           # SD of the RV daily returns ending at s
    base: np.ndarray            # quiet_base: the forward read's trailing mean
    above: np.ndarray           # 1 above its own 200-session average, 0 below
    open_edge: np.ndarray       # 1 when the session's open equals its high or low

    def take(self, mask: np.ndarray) -> "Panel":
        return Panel(self.names, *[getattr(self, f.name)[mask] for f in fields(self)[1:]])


def etf_columns(o, h, lo, c, a, dates: np.ndarray) -> dict[str, np.ndarray]:
    """One ETF's columns, from bars already on the union calendar (NaN where it has none)."""
    r = clock_c(a)
    ro = clock_o(o, c)
    ibs = session_ibs(h, lo, c)
    # Resolved at build (2026-12-24): the 200-session average reads adjusted closes, so an
    # ex-dividend day is not a fall below it.
    sma = trailing(a, SMA_N, np.mean)
    longer = {}
    for k in (2, 3):
        rk = clock_c(a, k)
        end_ok = np.zeros(len(dates), dtype=bool)
        end_ok[:-k] = dates[k:] <= GRADED_LAST_CLOSE
        longer[f"r{k}"] = np.where(end_ok, rk, np.nan)
    return {
        "ibs": ibs, "r": r, **longer, "ro": ro, "rn": overnight(r, ro),
        "sigma": trailing(realized(a), RV, sample_sd),
        "base": quiet_base(r, ibs),
        "above": np.where(np.isfinite(sma), (a > sma).astype(float), np.nan),
        "open_edge": np.where(np.isfinite(o + h + lo), ((o == h) | (o == lo)).astype(float), np.nan),
    }


def build_panel(rows: dict[str, list[tuple]], names: tuple[str, ...],
                calendar: np.ndarray | None = None) -> Panel:
    """Bars go on the union calendar first, so every distance in sessions is
    counted on it. A bad bar is blanked whole, so a return that starts or ends
    there is undefined."""
    dates = np.array(sorted({r[0] for n in names for r in rows[n]})) if calendar is None else calendar
    pos = {str(d): i for i, d in enumerate(dates)}
    cols = []
    for n in names:
        bars = np.full((5, len(dates)), np.nan)
        for r in rows[n]:
            if r[0] in pos:
                bars[:, pos[r[0]]] = [np.nan if v is None else v for v in r[1:6]]
        bars[:, bad_bars(bars[1], bars[2], bars[3])] = np.nan
        cols.append(etf_columns(*bars, dates))
    keys = [f.name for f in fields(Panel)[3:]]
    ends = np.append(dates[1:], "")
    return Panel(tuple(names), dates, ends, *[np.column_stack([c[k] for c in cols]) for k in keys])


def population(panel: Panel, pop: str) -> Panel:
    """Sessions whose SIGNAL date, never the return date, falls in the population."""
    a, b = POP_RANGES[pop]
    return panel.take((panel.dates >= a) & (panel.dates <= b))


def eligible(ibs: np.ndarray, r: np.ndarray) -> np.ndarray:
    return np.isfinite(ibs) & np.isfinite(r)


# ════════════════════════════════════════════════════════════════════════════
# Statistic. Sums carry four rows per ETF: net event sum, event count, other sum, other count.
# ════════════════════════════════════════════════════════════════════════════

def daily_sums(r: np.ndarray, event: np.ndarray, elig: np.ndarray, cost: float = COST,
               weight: np.ndarray | None = None) -> np.ndarray:
    """(T, 4, N). `event` must be a subset of `elig`. COST falls on event sessions only."""
    other = elig & ~event
    x = np.stack([np.where(event, r - cost, 0.0), event.astype(float),
                  np.where(other, r, 0.0), other.astype(float)], axis=1)
    return x if weight is None else x * weight[:, None, None]


def etf_deltas(sums: np.ndarray) -> np.ndarray:
    """(..., 4, N) -> (..., N): mean net event return less mean other return, per ETF."""
    with np.errstate(invalid="ignore", divide="ignore"):
        return sums[..., 0, :] / sums[..., 1, :] - sums[..., 2, :] / sums[..., 3, :]


def equal_weight(per_etf: np.ndarray) -> np.ndarray:
    """Delta: the plain mean over ETFs. NaN when any ETF has no delta."""
    return per_etf.mean(axis=-1)


def delta(r: np.ndarray, event: np.ndarray, elig: np.ndarray, cost: float = COST) -> float:
    return float(equal_weight(etf_deltas(daily_sums(r, event, elig, cost).sum(axis=0))))


def block_starts(n_sessions: int, block: int = BLOCK) -> np.ndarray:
    """Fixed non-overlapping blocks counted from the population's first session."""
    return np.arange(0, n_sessions, block)


def year_starts(dates: np.ndarray) -> tuple[list[str], np.ndarray]:
    years, first = np.unique([d[:4] for d in dates], return_index=True)
    return [str(y) for y in years], first


def group_sums(day: np.ndarray, starts: np.ndarray) -> np.ndarray:
    """(T, 4, N) -> (groups, 4, N) over contiguous groups."""
    return np.add.reduceat(day, starts, axis=0)


def draw_weights(rng: np.random.Generator, k: int, draws: int) -> np.ndarray:
    """(draws, k): how often each block is drawn when k blocks are resampled with replacement."""
    return rng.multinomial(k, np.full(k, 1.0 / k), size=draws).astype(float)


def boot_etf_deltas(blocks: np.ndarray, weights: np.ndarray) -> np.ndarray:
    """(draws, N). One weight vector per draw serves every ETF: the resample is joint."""
    k, _, n = blocks.shape
    return etf_deltas((weights @ blocks.reshape(k, 4 * n)).reshape(-1, 4, n))


def boot_all(blocks: np.ndarray, draws: int | None = None, seed: int = SEED) -> np.ndarray:
    draws = BOOT_N if draws is None else draws
    rng = np.random.default_rng(seed)
    return np.concatenate([
        boot_etf_deltas(blocks, draw_weights(rng, len(blocks), min(1000, draws - done)))
        for done in range(0, draws, 1000)])          # chunked to bound memory


def usable(draws: np.ndarray) -> np.ndarray:
    """The draws in which every ETF has an event and another session. More than
    MAX_DROPPED unusable: one NaN, so the interval is not finite."""
    ok = draws[np.isfinite(draws)]
    return ok if len(draws) - len(ok) <= MAX_DROPPED * len(draws) else np.array([np.nan])


@dataclass
class Read:
    res: CD.Result                 # Delta, its interval and p; `cycles` counts blocks
    etf: list[CD.Result]
    dropped: int = 0               # unusable draws


def measure(r: np.ndarray, event: np.ndarray, elig: np.ndarray, cost: float = COST,
            block: int = BLOCK, weight: np.ndarray | None = None,
            draws: int | None = None) -> Read:
    day = daily_sums(r, event, elig, cost, weight)
    blocks = group_sums(day, block_starts(len(r), block))
    per = etf_deltas(day.sum(axis=0))
    boot = boot_all(blocks, draws)
    k, n_ev, n_ot = len(blocks), event.sum(axis=0), (elig & ~event).sum(axis=0)
    etf = [CD.summarize(float(per[j]), usable(boot[:, j]), k, int(n_ev[j]), int(n_ot[j]))
           for j in range(len(per))]
    draws_d = equal_weight(boot)
    return Read(CD.summarize(float(equal_weight(per)), usable(draws_d), k, int(n_ev.sum()),
                             int(n_ot.sum())), etf, int(np.sum(~np.isfinite(draws_d))))


# ════════════════════════════════════════════════════════════════════════════
# Gates GL, GR, GP
# ════════════════════════════════════════════════════════════════════════════

def leave_year_out(day: np.ndarray, starts: np.ndarray) -> np.ndarray:
    """Delta without each calendar year in turn, by signal year."""
    yr = group_sums(day, starts)
    return equal_weight(etf_deltas(yr.sum(axis=0) - yr))


def gl_pass(estimates: np.ndarray) -> bool:
    return len(estimates) > 0 and bool(np.all(estimates > 0))      # NaN fails


def recent_delta(day: np.ndarray, dates: np.ndarray) -> float:
    return float(equal_weight(etf_deltas(day[dates >= RECENT_START].sum(axis=0))))


def placebo_sets(event: np.ndarray, elig: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """(placebo events, placebo eligible sessions). Every event flag moves
    PLACEBO_SHIFT sessions later on the union calendar, never past the population's
    last session, and stays only on an eligible session that is not
    itself an event. Real event sessions leave the reference set too."""
    moved = np.zeros_like(event)
    moved[PLACEBO_SHIFT:] = event[:-PLACEBO_SHIFT]
    clean = elig & ~event
    return moved & clean, clean


def gp_pass(lo: float) -> bool:
    return math.isfinite(lo) and lo <= 0


# ════════════════════════════════════════════════════════════════════════════
# Verdict
# ════════════════════════════════════════════════════════════════════════════

def verdict(lo: float, hi: float, calibrated: bool, gl_ok: bool, gp_ok: bool, gr_ok: bool) -> str:
    """The registration's table, read top to bottom; the first row that holds."""
    if not calibrated or not (math.isfinite(lo) and math.isfinite(hi)):
        return UNDERPOWERED
    if hi < 0:
        return REVERSED
    if lo > 0 and gl_ok and gp_ok and gr_ok:
        return CANDIDATE
    if lo > 0 and gl_ok and gp_ok:
        return DECAYED
    if lo > 0:
        return FRAGILE
    if hi < REF_NET:
        return NULL
    return UNDERPOWERED


# ════════════════════════════════════════════════════════════════════════════
# GC and GPW: scrambled nulls. Neither ever pairs a flag with its own next return.
# ════════════════════════════════════════════════════════════════════════════

def draw_offset(rng: np.random.Generator, n_sessions: int) -> int:
    """Uniform circular offset, at least OFFSET_MIN sessions from either end."""
    return int(rng.integers(OFFSET_MIN, n_sessions - OFFSET_MIN + 1))


def null_a(p: Panel, k: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(returns, events, eligible): flags moved by k for every ETF, returns in place."""
    el = eligible(p.ibs, p.r) & np.roll(np.isfinite(p.ibs), k, axis=0)
    return p.r, np.roll(flags(p.ibs), k, axis=0) & el, el


def null_b(p: Panel, k: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(returns, events, eligible): flags in place; the return is sigma_s times the
    standardized return of the session k earlier (circular), demeaned per ETF."""
    with np.errstate(invalid="ignore", divide="ignore"):
        z = np.where(eligible(p.ibs, p.r) & (p.sigma > 0), p.r / p.sigma, np.nan)
    zs = np.roll(z, k, axis=0)
    el = np.isfinite(z) & np.isfinite(zs)
    zs = zs - np.nanmean(np.where(el, zs, np.nan), axis=0)
    return np.where(el, p.sigma * zs, np.nan), flags(p.ibs) & el, el


def plant(r: np.ndarray, event: np.ndarray, net: float) -> np.ndarray:
    """Add an effect to event sessions only. Sims charge no COST, so it is net."""
    return np.where(event, r + net, r)


@dataclass
class SimRead:
    lo: float
    hi: float
    gl_min: float                 # lowest leave-one-year-out Delta
    recent: float                 # Delta from 2022 on

    @property
    def candidate(self) -> bool:
        """The study's own table with GP taken as passed (GP is not in the sims)."""
        return verdict(self.lo, self.hi, True, self.gl_min > 0, True, self.recent > 0) == CANDIDATE


def sim_read(r: np.ndarray, event: np.ndarray, elig: np.ndarray, dates: np.ndarray,
             ystarts: np.ndarray, weights: np.ndarray) -> SimRead:
    day = daily_sums(r, event, elig, cost=0.0)
    boot = equal_weight(boot_etf_deltas(group_sums(day, block_starts(len(r))), weights))
    lo, hi = np.percentile(usable(boot), [2.5, 97.5])
    return SimRead(float(lo), float(hi), float(np.min(leave_year_out(day, ystarts))),
                   recent_delta(day, dates))


@dataclass
class NullRead:
    fpr: float                    # GC: share with lo > 0 at zero net effect
    fpr_gated: float              # the same with GL and GR applied
    power: float                  # GPW: share printing CANDIDATE at REF_NET
    power_half: float             # the same at REF_NET / 2, ungated
    mde: float                    # net effect that prints CANDIDATE in POWER_MIN of sims
    years_up: float               # share of signal years with Delta above zero, zero net effect


def simulate(p: Panel, sims: int, draws: int, seed: int = SEED) -> dict[str, NullRead]:
    """Every sim runs the study's own statistic on a scrambled sample, once at
    zero net effect, and with REF_NET and half of it planted."""
    rng = np.random.default_rng(seed)
    n = len(p.dates)
    k_blocks = len(block_starts(n))
    _, ystarts = year_starts(p.dates)
    raw: dict = {key: [] for key in ("A", "B")}
    years: dict = {key: [] for key in ("A", "B")}
    for _ in range(sims):
        w = draw_weights(rng, k_blocks, draws)
        k = draw_offset(rng, n)
        for key, null in (("A", null_a), ("B", null_b)):
            r, ev, el = null(p, k)
            s0, s1, s_half = (sim_read(plant(r, ev, net), ev, el, p.dates, ystarts, w)
                              for net in (0.0, REF_NET, REF_NET / 2))
            # A constant e moves lo, each GL estimate and the 2022-on Delta by exactly e.
            need = max(-s0.lo, -s0.gl_min, -s0.recent)
            raw[key].append((s0.lo > 0, s0.candidate, s1.candidate, s_half.candidate, need))
            years[key].append(year_deltas(daily_sums(r, ev, el, cost=0.0), ystarts))
    out = {}
    for key, rows in raw.items():
        fpr, gated, power, half, need = np.array(rows, dtype=float).T
        y = np.concatenate(years[key])
        out[key] = NullRead(float(fpr.mean()), float(gated.mean()), float(power.mean()),
                            float(half.mean()), float(np.percentile(need, 100 * POWER_MIN)),
                            float(np.mean(y[np.isfinite(y)] > 0)))
    return out


def gc_pass(nulls: dict[str, NullRead]) -> bool:
    return all(x.fpr <= GC_MAX for x in nulls.values())


def gpw_pass(nulls: dict[str, NullRead]) -> bool:
    return all(x.power >= POWER_MIN for x in nulls.values())


NULL_LABEL = {"A": "null A (flags moved by one common offset, returns in place)",
              "B": "null B (flags in place, sigma x a standardized return from another date)"}


def calibrate(p: Panel) -> dict[str, NullRead]:
    """Runs and prints GC and GPW. Every figure comes from a scrambled pairing."""
    CD.section("GATES — calibration (GC, GPW) on scrambled pairings; no outcome")
    print(f"  {CAL_SIMS} sims, {CAL_DRAWS} draws each, blocks of {BLOCK} sessions "
          f"({len(block_starts(len(p.dates)))} blocks), seed {SEED}")
    print("  sims charge no cost; GP is not simulated")
    nulls = simulate(p, CAL_SIMS, CAL_DRAWS)
    for key, x in nulls.items():
        print(f"  {NULL_LABEL[key]}")
        print(f"    false-positive rate at zero net effect, lower bound above zero: {CD.pct(x.fpr)}; "
              f"with GL and GR applied {CD.pct(x.fpr_gated)}")
        print(f"    power at REF_NET {CD.bp(REF_NET)}: {CD.pct(x.power)}; at half of it "
              f"{CD.bp(REF_NET / 2)}: {CD.pct(x.power_half)} (ungated)")
        print(f"    planted net effect that prints CANDIDATE in {POWER_MIN:.0%} of sims: {CD.bp(x.mde)}")
    print(f"  GC: false-positive rate at most {GC_MAX:.2%} on both nulls — "
          f"{'pass' if gc_pass(nulls) else 'FAIL'}")
    print(f"  GPW: power at least {POWER_MIN:.0%} on both nulls — "
          f"{'pass' if gpw_pass(nulls) else 'FAIL'}")
    return nulls


# ════════════════════════════════════════════════════════════════════════════
# Forward read
# ════════════════════════════════════════════════════════════════════════════

def forward_values(p: Panel) -> tuple[list[str], list[float]]:
    """One value per event DATE: the mean over ETFs with an event of
    R_C - COST - that ETF's trailing non-event mean. Only returns ending on or
    before FWD_LAPSE count."""
    ev = flags(p.ibs) & eligible(p.ibs, p.r) & np.isfinite(p.base)
    ev &= ((p.dates >= POP_RANGES["FORWARD"][0]) & (p.ends <= FWD_LAPSE))[:, None]
    x = p.r - COST - p.base
    rows = np.flatnonzero(ev.any(axis=1))
    return [str(p.dates[i]) for i in rows], [float(x[i][ev[i]].mean()) for i in rows]


@dataclass
class Forward:
    word: str
    note: str = ""
    step: CS.Step | None = None    # the latest step


def forward_read(xs: list[float], lapsed: bool = False) -> Forward:
    """The first HOLDS or GONE on the running intersection is the verdict of
    record. An empty intersection concludes nothing (it stays empty for good)."""
    steps = CS.sequence(xs, FWD_ALPHA, FWD_T_STAR, start=FWD_MIN_DATES)
    last = steps[-1] if steps else None
    note = ""
    for s in steps[FWD_MIN_DATES - 1:]:
        if s.empty:
            note = "CS EMPTY"
            break
        if s.run_lo > 0:
            return Forward(HOLDS, f"of record at event date {s.t}", last)
        if s.run_hi < REF_NET:
            return Forward(GONE, f"of record at event date {s.t}", last)
    return Forward(LAPSED if lapsed else STILL_OPEN, note, last)


# ════════════════════════════════════════════════════════════════════════════
# Printed only
# ════════════════════════════════════════════════════════════════════════════

def bucket_table(ibs: np.ndarray, r: np.ndarray) -> list[tuple[int, float]]:
    """(sessions, mean gross next-session return) for five fixed-width IBS buckets of one ETF."""
    ok = eligible(ibs, r)
    # Resolved at build (2026-12-24): TIE_TOL applies to every edge, so the first bucket is the
    # event set.
    b = np.digitize(ibs[ok], np.array(BUCKET_EDGES) + TIE_TOL, right=True)
    return [(int(np.sum(b == i)), float(r[ok][b == i].mean()) if np.any(b == i) else float("nan"))
            for i in range(5)]


def recency_weight(dates: np.ndarray) -> np.ndarray:
    """0.5^(age / 3), age in years back from the last signal session."""
    last = date.fromisoformat(str(dates[-1]))
    age = np.array([(last - date.fromisoformat(str(d))).days for d in dates]) / 365.25
    return 0.5 ** (age / HALF_LIFE_YEARS)


def year_deltas(day: np.ndarray, starts: np.ndarray) -> np.ndarray:
    """Delta per signal year. Resolved at build (2026-12-24): a year before an ETF
    lists averages the ETFs it has, so PRIOR's early years still print."""
    per = etf_deltas(group_sums(day, starts))
    n = np.isfinite(per).sum(axis=1)
    return np.where(n > 0, np.nansum(per, axis=1) / np.maximum(n, 1), np.nan)


def vol_scaled(p: Panel) -> CD.Result:
    """Delta with every return divided by sigma_s; COST comes off before the division."""
    vel = eligible(p.ibs, p.r) & (np.nan_to_num(p.sigma) > 0)
    vev = flags(p.ibs) & vel
    with np.errstate(invalid="ignore", divide="ignore"):
        scaled = np.where(vev, p.r - COST, p.r) / p.sigma
    return measure(scaled, vev, vel, cost=0.0).res


def pbo_read(p: Panel) -> tuple[PBO.PBOResult, list[str], int]:
    """CSCV over thresholds x holds; each row is one session's sums and counts, so
    a cell's metric on any row subset is its own Delta divided by its hold.
    Resolved at build (2026-12-24): the 0.10 cells use the strict `<` of the 0.10 line."""
    cells, labels, holds = [], [], []
    for thr in PBO_THRESHOLDS:
        for h, r in ((1, p.r), (2, p.r2), (3, p.r3)):
            el = eligible(p.ibs, r)
            ev = flags(p.ibs, thr, strict=(thr == THRESHOLD_LOW)) & el
            cells.append(daily_sums(r, ev, el).reshape(len(r), -1))
            labels.append(f"IBS {thr:.2f}, hold {h}")
            holds.append(h)
    M = np.stack(cells, axis=1)[np.isfinite(p.r3).all(axis=1)]
    M = M[len(M) % PBO_S:]                                   # the oldest rows drop

    def metric(sub: np.ndarray) -> np.ndarray:
        s = sub.sum(axis=0)
        return equal_weight(etf_deltas(s.reshape(len(s), 4, -1))) / np.array(holds)

    return PBO.cscv(M, S=PBO_S, metric=metric), labels, len(M)


def res_txt(r: CD.Result, scale: str = "bps") -> str:
    def f(x):
        return CD.bp(x) if scale == "bps" else ("—" if not math.isfinite(x) else f"{x:+.4f} sigma")
    ci = f"[{f(r.lo)}, {f(r.hi)}]" if r.finite else "[—]"
    return f"Delta {f(r.point)}  CI95 {ci}  p {r.p:.4f}  ({r.n_in} events, {r.n_out} other)"


# ════════════════════════════════════════════════════════════════════════════
# The run
# ════════════════════════════════════════════════════════════════════════════

def check_era() -> None:
    requested = era_mod.requested_era()
    if requested != era_mod.CURRENT:
        raise Refused(era_mod.EXIT_THIN_ERA,
                      f"weak_close_reversal reads yfinance daily bars, which carry no era; era "
                      f"{requested!r} does not apply — run it without --era. Exit 2.")


def gate_ge(rows: dict[str, list[tuple]], cache_dir: Path) -> None:
    CD.section("GATES — data (GE)")
    probs = [x for n in GRADED_ETFS for x in ge_problems(n, rows[n])]
    for n in rows:
        sha = raw_sha256(cache_dir / f"{n}.csv")
        same = sha == RAW_SHA256[n]
        print(f"  {n} raw rows to {GRADED_LAST_CLOSE} sha256 {sha} — "
              f"{'matches the pin' if same else 'DIFFERS from the pin'}")
        if not same and n in GRADED_ETFS:
            probs.append(f"{n}: raw rows to {GRADED_LAST_CLOSE} differ from the registered sha256")
    if probs:
        for line in probs[:20]:
            print(f"  GE: {line}")
        raise Refused(EXIT_INPUT, f"GE: {len(probs)} input problem(s). Exit 3.")
    for n, rr in rows.items():
        if not rr:
            continue
        h, lo, c = (np.array([np.nan if r[k] is None else r[k] for r in rr], dtype=float)
                    for k in (2, 3, 4))
        bad = [rr[i][0] for i in np.flatnonzero(bad_bars(h, lo, c))]
        tag = "" if n in GRADED_ETFS else " (printed only, never refuses)"
        print(f"  {n}{tag}: {len(rr)} sessions {rr[0][0]} -> {rr[-1][0]}; high equals low on "
              f"{int(np.sum(h == lo))}; bad bars dropped {len(bad)}"
              f"{': ' + ', '.join(bad) if bad else ''}")
    for line in ratio_lines(PRINTED_ETF, rows.get(PRINTED_ETF, [])):
        print(f"    note: {line}")
    print("  GE: spans, unique dates, ratios and raw-row hashes of the graded files — pass")


def returns_sha256(p: Panel) -> str:
    """sha256 of the population's unconditional R_C values: ETF by ETF in panel
    order, sessions ascending, each rounded to 8 decimals and written `%.8f` (a
    negative zero as zero, an undefined return as `nan`), joined with newlines, no
    trailing newline, UTF-8."""
    vals = np.round(p.r, 8) + 0.0
    return hashlib.sha256("\n".join(f"{v:.8f}" for v in vals.T.ravel()).encode("utf-8")).hexdigest()


def print_returns_hash(p: Panel) -> None:
    # Resolved at build (2026-12-24): adj_close has no pin, because a refresh may restate it. This
    # print lets two runs be compared. It is not a gate and reads no signal.
    print(f"  GRADED R_C values sha256 {returns_sha256(p)} (printed, not a gate)")
    n = eligible(p.ibs, p.r).sum(axis=0)
    print("  eligible GRADED sessions: " + ", ".join(f"{e} {int(k)}" for e, k in zip(p.names, n)))


def print_counts(p: Panel) -> None:
    ev = flags(p.ibs) & eligible(p.ibs, p.r)
    rec = p.dates >= RECENT_START
    print(f"\n  GRADED signal sessions {p.dates[0]} -> {p.dates[-1]} ({len(p.dates)})")
    print("  events (IBS <= 0.20): " + ", ".join(f"{n} {int(ev[:, j].sum())}"
                                                 for j, n in enumerate(p.names)))
    print(f"  ETF-events {int(ev.sum())} on {int(ev.any(axis=1).sum())} dates, "
          f"{int(ev[rec].any(axis=1).sum())} of them from {RECENT_START}")


@dataclass
class PopRead:
    main: Read
    gross: float
    years: list[str]
    gl: np.ndarray
    recent: float
    placebo: CD.Result
    vol: CD.Result


def read_population(p: Panel) -> PopRead:
    el = eligible(p.ibs, p.r)
    ev = flags(p.ibs) & el
    day = daily_sums(p.r, ev, el)
    years, ystarts = year_starts(p.dates)
    pev, pel = placebo_sets(ev, el)
    return PopRead(measure(p.r, ev, el), delta(p.r, ev, el, cost=0.0), years,
                   leave_year_out(day, ystarts), recent_delta(day, p.dates),
                   measure(p.r, pev, pel).res, vol_scaled(p))


def print_population(pop: str, p: Panel, a: PopRead) -> None:
    head = "PRIOR (the paper's own sample, not graded)" if pop == "PRIOR" else pop
    print(f"\n  {head}: signal sessions {p.dates[0]} -> {p.dates[-1]} ({len(p.dates)}), "
          f"{a.main.res.cycles} blocks of {BLOCK}")
    print(f"    {res_txt(a.main.res)}; gross {CD.bp(a.gross)}; unusable draws {a.main.dropped} of "
          f"{BOOT_N}")
    for n, r in zip(p.names, a.main.etf):
        print(f"      {n}  {res_txt(r)}")
    if pop == "GRADED":
        low = int(np.nanargmin(a.gl)) if np.isfinite(a.gl).any() else 0
        neg = [y for y, v in zip(a.years, a.gl) if not v > 0]
        print(f"    GL leave-one-year-out: {len(a.gl)} estimates, lowest {CD.bp(float(a.gl[low]))} "
              f"(without {a.years[low]}); at or below zero without: "
              f"{', '.join(neg) if neg else 'none'} — {'pass' if gl_pass(a.gl) else 'FAIL'}")
        print(f"    GR signals from {RECENT_START}: Delta {CD.bp(a.recent)} — "
              f"{'pass' if a.recent > 0 else 'FAIL'}")
        print(f"    GP placebo (+{PLACEBO_SHIFT} sessions): {res_txt(a.placebo)} — "
              f"{'pass' if gp_pass(a.placebo.lo) else 'FAIL'} (passes when the lower bound is at or "
              f"below 0)")
    print(f"    VOL-SCALED {res_txt(a.vol, 'sigma')}")


def print_printed_only(pop: str, p: Panel, nulls: dict[str, NullRead]) -> None:
    print(f"\n  {pop}")
    el = eligible(p.ibs, p.r)
    ev = flags(p.ibs) & el

    def line(label, r, event, elig, **kw):
        print(f"    {label:<31} {res_txt(measure(r, event & elig, elig, **kw).res)}")

    line("IBS < 0.10", p.r, flags(p.ibs, THRESHOLD_LOW, strict=True), el)
    line("CLOCK O (next open to close)", p.ro, flags(p.ibs), eligible(p.ibs, p.ro))
    # Resolved at build (2026-12-24): the overnight piece is part of clock C, not a trade of its
    # own, so it carries no cost.
    line("OVERNIGHT piece (gross)", p.rn, flags(p.ibs), eligible(p.ibs, p.rn), cost=0.0)
    for h, r in ((2, p.r2), (3, p.r3)):
        line(f"hold {h} sessions", r, flags(p.ibs), eligible(p.ibs, r))
    # Resolved at build (2026-12-24): both events and other sessions come from the same side of
    # the average, so the split does not credit the signal with the trend.
    line("above own 200-session average", p.r, ev, el & (p.above == 1))
    line("below own 200-session average", p.r, ev, el & (p.above == 0))
    if pop == "GRADED":
        for b in BLOCK_SENSITIVITY:
            line(f"blocks of {b}", p.r, ev, el, block=b)
        line("recency-weighted (3y half-life)", p.r, ev, el, weight=recency_weight(p.dates))
        for label, a, b in (("2026 to 06-30", "2026-01-01", "2026-06-30"),
                            ("2026 from 07-01", "2026-07-01", "2026-12-22")):
            q = p.take((p.dates >= a) & (p.dates <= b))
            line(label, q.r, flags(q.ibs), eligible(q.ibs, q.r))
    print("    open equals the high or low: " + ", ".join(
        f"{n} {CD.pct(float(np.nanmean(p.open_edge[:, j])), 1)}" for j, n in enumerate(p.names)))
    print("    mean gross next-session return by IBS bucket (0-0.2, 0.2-0.4, 0.4-0.6, 0.6-0.8, 0.8-1)")
    for j, n in enumerate(p.names):
        print(f"      {n}  " + "  ".join(f"{CD.pct(m, 3)} (n {k})"
                                         for k, m in bucket_table(p.ibs[:, j], p.r[:, j])))
    years, starts = year_starts(p.dates)
    yd = year_deltas(daily_sums(p.r, ev, el), starts)
    base = ("; expected share with zero net effect, from the GC sims: "
            + ", ".join(f"null {k} {CD.pct(x.years_up, 1)}" for k, x in nulls.items())
            if pop == "GRADED" else "")
    print(f"    by year: Delta above zero in {int(np.sum(yd > 0))} of {len(yd)} years{base}")
    for y, v in zip(years, yd):
        print(f"      {y}  {CD.bp(float(v))}")


def print_smh(rows: dict[str, list[tuple]], calendar: np.ndarray) -> None:
    if not rows.get(PRINTED_ETF):
        print(f"\n  {PRINTED_ETF}: no data on disk")
        return
    smh = build_panel(rows, (PRINTED_ETF,), calendar)
    for pop in ("GRADED", "PRIOR"):
        q = population(smh, pop)
        el = eligible(q.ibs, q.r)
        print(f"\n  {PRINTED_ETF} {pop} (not in the 2013 paper): "
              f"{res_txt(measure(q.r, flags(q.ibs) & el, el).res)}")


def print_pbo(p: Panel) -> None:
    res, labels, n = pbo_read(p)
    sel = res.selection_share()
    top = int(np.argmax(sel))
    print(f"\n  PBO over {res.n_configs} cells ranked on Delta / hold, S={res.S}, {n} sessions: "
          f"{res.pbo:.3f}; most often best in-sample: {labels[top]} ({CD.pct(float(sel[top]), 1)})")


def print_forward(panel: Panel) -> Forward:
    CD.section("FORWARD — signal sessions from 2026-12-23 on")
    fdates, xs = forward_values(panel)
    f = forward_read(xs, lapsed=str(panel.dates[-1]) > FWD_LAPSE)
    print(f"  event dates {len(xs)} (floor {FWD_MIN_DATES})"
          f"{f', {fdates[0]} -> {fdates[-1]}' if fdates else ''}; the read lapses on {FWD_LAPSE}")
    if f.step is not None and f.step.run_lo is not None:
        print(f"  mean {CD.bp(f.step.mean)}, running intersection [{CD.bp(f.step.run_lo)}, "
              f"{CD.bp(f.step.run_hi)}] (alpha {FWD_ALPHA}, t_star {FWD_T_STAR}, start {FWD_MIN_DATES})")
    print(f"  forward: {f.word}{f' ({f.note})' if f.note else ''}")
    return f


def banner_word(g: PopRead, nulls: dict[str, NullRead]) -> str:
    """The verdict word with its qualifier. Resolved at build (2026-12-24): when
    several row 1 causes hold, the first of GC, GPW, INTERVAL is named, because the
    registered banner holds one."""
    gc, gpw = gc_pass(nulls), gpw_pass(nulls)
    word = verdict(g.main.res.lo, g.main.res.hi, gc and gpw, gl_pass(g.gl), gp_pass(g.placebo.lo),
                   g.recent > 0)
    if word == UNDERPOWERED:
        for cause, ok in (("GC", gc), ("GPW", gpw), ("INTERVAL", g.main.res.finite)):
            if not ok:
                return f"{UNDERPOWERED} ({cause})"
    if word == CANDIDATE and not g.vol.lo > 0:           # a non-finite bound qualifies too
        return f"{CANDIDATE} (RISK PREMIUM)"
    return word


def print_verdict(g: PopRead, nulls: dict[str, NullRead], f: Forward) -> None:
    CD.section("VERDICT")
    gates = {"GC": gc_pass(nulls), "GPW": gpw_pass(nulls), "GL": gl_pass(g.gl),
             "GP": gp_pass(g.placebo.lo), "GR": g.recent > 0}
    failed = [k for k, ok in gates.items() if not ok]
    word = banner_word(g, nulls)
    print(f"  gates failed: {', '.join(failed) if failed else 'none'} (GL, GP and GR are read only "
          f"when the interval is above zero)")
    print(f"  graded {res_txt(g.main.res)}")
    print(f"  VOL-SCALED {res_txt(g.vol, 'sigma')}")
    if word == REVERSED:
        print(f"  REVERSED: read with the gross Delta {CD.bp(g.gross)}; the cost alone moves Delta "
              f"down by {COST * 1e4:.0f} bps")
    print()
    # The recorder clips a line at 150 characters, before the banner's word.
    print(f"  C verdict: {word}")
    print(f"  FORWARD verdict: {f.word}{f' ({f.note})' if f.note else ''}")
    print(f">>> weak_close_reversal C ({BANNER}): {word} <<<")
    print(f">>> weak_close_reversal FORWARD ({BANNER_FWD}): {f.word} <<<")
    print()
    print("  The best word this study can print is not a confirmation: a public audit has read this "
          "window.")
    print("  Clock C needs the close it trades at; it is not shown to be executable.")
    print("  Nothing ships from this study (weak_close_reversal.md).")


def print_header(cache_dir: Path) -> None:
    print(__doc__.splitlines()[0])
    print(f"registration: {REGISTRATION} (registered {REGISTERED or 'NOT YET'})")
    print("era: current (inputs are unversioned market data)")
    dirty = "dirty" if _git("status", "--porcelain") else "clean"
    print(f"git: {_git('rev-parse', '--short', 'HEAD')} "
          f"({_git('rev-parse', '--abbrev-ref', 'HEAD')}, working tree {dirty})")
    print("inputs read:")
    for n in (*GRADED_ETFS, PRINTED_ETF):
        if (cache_dir / f"{n}.csv").exists():
            print(CD._inventory(cache_dir / f"{n}.csv"))
    print("SEAL: not applied — no flow signal, play or backtest row is read")
    print(f"cost {COST * 1e4:.0f} bps per event session (2 a side); block bootstrap {BOOT_N} draws, "
          f"seed {SEED}")


def run(calibrate_only: bool = False, refresh: bool = False, cache_dir: Path | None = None) -> int:
    cache_dir = cache_dir or CACHE_DIR
    check_era()
    if REGISTERED is None and not calibrate_only:
        raise Refused(EXIT_UNREGISTERED,
                      "weak_close_reversal is not registered yet (REGISTERED is None), so no outcome "
                      "may be computed or printed. Only --calibrate runs. Exit 4.")
    rows = load_rows(refresh, cache_dir)
    print_header(cache_dir)
    gate_ge(rows, cache_dir)
    panel = build_panel(rows, GRADED_ETFS)
    graded = population(panel, "GRADED")
    print_returns_hash(graded)
    print_counts(graded)
    nulls = calibrate(graded)
    if calibrate_only:
        print("\n  --calibrate: gates only. No return conditional on its own flag was computed.")
        return 0

    CD.section("GRADED — signals after the paper's sample")
    g = read_population(graded)
    print_population("GRADED", graded, g)
    CD.section("PRIOR — the published years (printed only, never graded)")
    prior = population(panel, "PRIOR")
    print_population("PRIOR", prior, read_population(prior))
    CD.section("PRINTED ONLY — no verdict")
    print_printed_only("GRADED", graded, nulls)
    print_printed_only("PRIOR", prior, nulls)
    print_smh(rows, panel.dates)
    print_pbo(graded)
    print_verdict(g, nulls, print_forward(panel))
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--calibrate", action="store_true",
                    help="run the data and calibration gates only (GE, GC, GPW); prints no outcome")
    ap.add_argument("--refresh", action="store_true",
                    help="append new sessions of the four ETFs from yfinance first; stored raw rows stay")
    args = ap.parse_args(argv)
    try:
        return run(calibrate_only=args.calibrate, refresh=args.refresh)
    except Refused as exc:
        print(f"REFUSED — {exc.message}")
        return exc.code


if __name__ == "__main__":
    sys.exit(main())
