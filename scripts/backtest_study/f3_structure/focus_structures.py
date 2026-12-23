"""focus_structures — on five focus tickers, does any option structure beat the same shares?

Registration: `research/pre-registrations/f3_structure/focus_structures.md`
(accepted 2026-12-23). That file is the spec; every constant and verdict word
here is its. RESEARCH TIER: nothing ships from this study.

Part 1 grades one direction rule (close against its 50-day average) on shares.
Part 2 opens six structures every week and grades each against shares matched
to its delta each day.

ONE CLOCK. A fill and a mark are the mid of the leg's own closing quote. The
production `Latest` mark never enters. Strikes come from a zero-rate
Black-Scholes on 60-day realised volatility; no model price reaches a P&L.

THE AWAIT GATE. `Book.price` raises until `open_outcomes` has seen no primary
trade await a contract.

THE CUT. Every price series and option history is cut at 2026-09-22 before the
in-sample read computes anything.

Usage:
  python3 -m scripts.backtest_study run focus_structures
  python3 -m scripts.backtest_study.f3_structure.focus_structures --refresh   # share prices
"""
from __future__ import annotations

import argparse
import bisect
import csv
import dataclasses
import math
import statistics
import sys
import types
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lib.parsing import to_float  # noqa: E402
from scripts.backtest import simulate as SIM  # noqa: E402
from scripts.backtest.legs import Leg  # noqa: E402
from scripts.backtest_study.f1_selection.benchmark import mechanical_benchmark as MB  # noqa: E402
from scripts.backtest_study.f3_structure import daily_vol_structure as DVS  # noqa: E402
from scripts.backtest_study.f4_deployment import narrow_to_fit as NTF  # noqa: E402
from scripts.backtest_study.lib.book import CREDIT_PROD, DEBIT_PROD  # noqa: E402
from scripts.backtest_study.lib.harness import replay  # noqa: E402

REGISTRATION = "research/pre-registrations/f3_structure/focus_structures.md"
DESIGNED_REFUSAL_EXIT_CODES = {2, 3}
HEADER_ERA = "none (option cache and market closes only)"
DATA = ROOT / "backtests" / "focus_structures"
HEADER_INPUTS = ["backtests/focus_structures/NVDA.csv", "backtests/focus_structures/GOOGL.csv",
                 "backtests/focus_structures/SMH.csv", "backtests/focus_structures/TSM.csv",
                 "backtests/focus_structures/GLD.csv", "backtests/focus_structures/IRX.csv",
                 "backtests/option_history_cache/_unlisted.jsonl"]

# ── registered constants ────────────────────────────────────────────────────
TICKERS = ("NVDA", "GOOGL", "SMH", "TSM", "GLD")
CUT = date(2026, 9, 22)
START = date(2024, 1, 8)
TICKER_START = {"NVDA": date(2024, 6, 10)}
GLD_CHECK = (date(2022, 3, 1), date(2023, 12, 31))
FORWARD_START = date(2026, 12, 28)
SUNSET = date(2028, 12, 31)
FORWARD_WEEKS = 52
ARMS = ("A", "B", "C", "D", "E", "F")
ARM_NAME = {"A": "bull call spread", "B": "bull put spread, sold", "C": "PMCC",
            "D": "bear put spread", "E": "long call + bear put spread",
            "F": "long put + bull call spread"}
BULL_ARMS = ("A", "B", "C", "E")
#: 45-day parameter cells exist for these arms only.
ALT_ARMS = ("A", "D", "E", "F")
STEP = 5.0
RV_N, SMA_N = 60, 50
BUDGET, SPREAD_BUDGET = 10.0, 4.0           # option points a share
B_WIDTH = 10.0
COMMISSION = 0.65
UNIT = 1000.0                               # R = dollars / $1,000


class AwaitingScrape(RuntimeError):
    """An outcome was asked for while a primary trade awaits a fetch."""


class Refused(RuntimeError):
    def __init__(self, code: int, message: str):
        super().__init__(message)
        self.code, self.message = code, message


# ════════════════════════════════════════════════════════════════════════════
# Shares
# ════════════════════════════════════════════════════════════════════════════

@dataclasses.dataclass
class Shares:
    """Split-adjusted closes, total-return closes and dividends, ascending."""
    dates: list
    close: np.ndarray
    adj: np.ndarray
    div: dict

    def __post_init__(self):
        self.pos = {d: i for i, d in enumerate(self.dates)}

    def cut(self, end: date) -> "Shares":
        k = bisect.bisect_right(self.dates, end)
        return Shares(self.dates[:k], self.close[:k], self.adj[:k],
                      {d: v for d, v in self.div.items() if d <= end})

    def rv(self, d: date) -> float | None:
        i = self.pos.get(d)
        if i is None or i < RV_N:
            return None
        lr = np.diff(np.log(self.close[i - RV_N:i + 1]))
        return float(np.std(lr, ddof=1) * math.sqrt(252))

    def above(self, d: date) -> bool | None:
        i = self.pos.get(d)
        if i is None or i < SMA_N - 1:
            return None
        return bool(self.close[i] > self.close[i - SMA_N + 1:i + 1].mean())


def fetch_shares(names) -> None:
    """yfinance -> DATA. A bar dated today is kept only after 16:30 New York."""
    import pandas as pd
    import yfinance as yf
    now = datetime.now(ZoneInfo("America/New_York"))
    today, settled = now.date(), now.strftime("%H:%M") >= "16:30"
    DATA.mkdir(parents=True, exist_ok=True)
    for name in names:
        tk = yf.Ticker("^IRX" if name == "IRX" else name)
        df = tk.history(start="1999-01-01", end=(today + timedelta(days=1)).isoformat(),
                        auto_adjust=False, actions=True)
        if df is None or df.empty:
            raise Refused(3, f"GE: yfinance returned no rows for {name}")
        tmp = DATA / f"{name}.tmp"
        with tmp.open("w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["date", "close", "adj_close", "dividend"])
            for ts, r in df.iterrows():
                d = pd.Timestamp(ts).date()
                if (d == today and not settled) or r["Close"] != r["Close"]:
                    continue
                w.writerow([d.isoformat(), repr(float(r["Close"])), repr(float(r["Adj Close"])),
                            repr(float(r.get("Dividends", 0.0) or 0.0))])
        tmp.replace(DATA / f"{name}.csv")
        print(f"fetched {name}: {len(df)} rows")


def load_shares(name: str) -> Shares:
    p = DATA / f"{name}.csv"
    if not p.exists():
        raise Refused(3, f"GE: {p} is missing; run with --refresh")
    with p.open(newline="") as fh:
        rows = sorted((date.fromisoformat(r["date"]), float(r["close"]), float(r["adj_close"]),
                       float(r["dividend"])) for r in csv.DictReader(fh))
    return Shares([r[0] for r in rows], np.array([r[1] for r in rows]),
                  np.array([r[2] for r in rows]), {r[0]: r[3] for r in rows if r[3]})


def rate_on(irx: Shares, d: date) -> float:
    """The T-bill yield known on `d`, as a decimal."""
    i = bisect.bisect_right(irx.dates, d) - 1
    return float(irx.close[i]) / 100.0 if i >= 0 else 0.0


# ════════════════════════════════════════════════════════════════════════════
# Strike choice — reads D's close and before
# ════════════════════════════════════════════════════════════════════════════

_N = statistics.NormalDist()


def strike_at(spot, sig, t, delta, opt) -> float:
    """The unrounded strike whose zero-rate model |delta| is `delta`."""
    z = _N.inv_cdf(delta) * (1 if opt == "Call" else -1)
    s = sig * math.sqrt(t)
    return spot * math.exp(-z * s + s * s / 2)


def model_price(spot, k, sig, t, opt) -> float:
    s = sig * math.sqrt(t)
    d1 = math.log(spot / k) / s + s / 2
    call = spot * _N.cdf(d1) - k * _N.cdf(d1 - s)
    return call if opt == "Call" else call - spot + k


def grid(k: float) -> float:
    return max(STEP, STEP * math.floor(k / STEP + 0.5))


def spread_strikes(spot, sig, t, opt, buy, sell, budget) -> tuple[float, float]:
    """`(bought, sold)`: the sold strike walks in until the model debit fits."""
    out = STEP if opt == "Call" else -STEP
    kb, ks = grid(strike_at(spot, sig, t, buy, opt)), grid(strike_at(spot, sig, t, sell, opt))
    if (ks - kb) * out <= 0:
        ks = kb + out
    while abs(ks - kb) > STEP and (model_price(spot, kb, sig, t, opt)
                                   - model_price(spot, ks, sig, t, opt)) > budget:
        ks -= out
    return kb, ks


def target_legs(arm, spot, sig, fill: date, near: date, far: date | None) -> list[tuple]:
    """`[(opt, expiry, target strike, qty)]` for one arm."""
    t = (near - fill).days / 365.0
    if arm == "A":
        b, s = spread_strikes(spot, sig, t, "Call", 0.50, 0.25, BUDGET)
        return [("Call", near, b, 1), ("Call", near, s, -1)]
    if arm == "D":
        b, s = spread_strikes(spot, sig, t, "Put", 0.50, 0.25, BUDGET)
        return [("Put", near, b, 1), ("Put", near, s, -1)]
    if arm == "B":
        s = grid(strike_at(spot, sig, t, 0.15, "Put"))
        return [("Put", near, s, -1), ("Put", near, s - B_WIDTH, 1)]
    if arm == "C":
        kl = grid(strike_at(spot, sig, (far - fill).days / 365.0, 0.75, "Call"))
        ks = grid(strike_at(spot, sig, t, 0.25, "Call"))
        return [("Call", far, kl, 1), ("Call", near, max(ks, kl + STEP), -1)]
    sp, single = ("Put", "Call") if arm == "E" else ("Call", "Put")
    b, s = spread_strikes(spot, sig, t, sp, 0.30, 0.10, SPREAD_BUDGET)
    debit = model_price(spot, b, sig, t, sp) - model_price(spot, s, sig, t, sp)
    k = grid(strike_at(spot, sig, t, 0.50, single))
    out = STEP if single == "Call" else -STEP
    while model_price(spot, k, sig, t, single) + debit > BUDGET and 0.3 * spot < k < 3 * spot:
        k += out
    return [(single, near, k, 1), (sp, near, b, 1), (sp, near, s, -1)]


def far_expiry(fill: date) -> date:
    """The first January or June monthly at least 180 days after the fill."""
    lo = fill + timedelta(days=180)
    return next(e for e in MB.monthly_expiries(lo, lo + timedelta(days=400))
                if e.month in (1, 6))


NEAR_RULE = {"B": (50, (25, 122)), "C": (35, (15, 122))}


def near_expiry(arm: str, fill: date, dte: int) -> date | None:
    want, band = NEAR_RULE.get(arm, (dte, (25, 122)))
    return MB.monthly_for(fill, want, band)


@dataclasses.dataclass
class Trade:
    arm: str
    ticker: str
    signal: date
    fill: date
    dte: int                             # 65 primary, 45 parameter cell
    status: str = "built"                # built | await | drop
    reason: str = ""
    legs: tuple = ()
    last: date | None = None             # session before the nearest expiry
    fetch: tuple = ()                    # ((opt, expiry, strike), ...)
    refetch: tuple = ()


def select(chain, evidence, sh: Shares, arm, ticker, signal: date, fill: date,
           dte: int, cut: date | None) -> Trade:
    """Expiry and strikes. Reads closes to `signal` and listings to `fill`."""
    tr = Trade(arm, ticker, signal, fill, dte)

    def drop(why):
        tr.status, tr.reason = "drop", why
        return tr

    near = near_expiry(arm, fill, dte)
    sig = sh.rv(signal)
    if near is None or sig is None:
        return drop("no_monthly" if near is None else "no_rv")
    if cut is not None and near > cut:
        return drop("ends_after_cut")
    tr.last = near                       # refined to a session by the book
    legs, fetch, refetch = [], [], []
    for opt, exp, k, q in target_legs(arm, float(sh.close[sh.pos[signal]]), sig, fill, near,
                                      far_expiry(fill) if arm == "C" else None):
        s = DVS.walk_strike(chain, evidence, ticker, exp, k, STEP, fill, (opt,))
        if s.status == "drop":
            return drop(s.reason)
        fetch += s.fetch
        refetch += s.refetch
        legs.append(Leg(q, ticker, exp, float(s.strike), opt))
    if fetch:
        tr.status, tr.reason = "await", "contract"
        tr.fetch, tr.refetch = tuple(fetch), tuple(refetch)
        return tr
    if not ordered(arm, legs):
        return drop("degenerate")
    tr.legs = tuple(legs)
    return tr


def ordered(arm: str, legs) -> bool:
    """The strikes still make the registered shape."""
    if arm in ("E", "F"):
        legs = legs[1:]
    if arm == "B":
        return legs[0].strike - legs[1].strike == B_WIDTH
    long, short = legs
    return short.strike > long.strike if long.opt_type == "Call" else short.strike < long.strike


# ════════════════════════════════════════════════════════════════════════════
# Marks and pricing — one clock
# ════════════════════════════════════════════════════════════════════════════

TINY_ASK = 0.50


def quote_mid(row) -> float | None:
    """The mid of a good closing quote, else None."""
    return None if row is None or SIM._is_junk_quote(row) else SIM._close_mid(row)


def day_mark(row) -> float | None:
    """A daily mark: a good quote's mid, or half the ask of a no-bid quote at
    $0.50 or less. Anything else is no mark."""
    m = quote_mid(row)
    if m is not None or row is None:
        return m
    bid, ask = to_float(row.get("Bid")), to_float(row.get("Ask"))
    if ask is not None and 0 < ask <= TINY_ASK and not (bid or 0) > 0:
        return ask / 2
    return None


def row_delta(row, opt: str) -> float | None:
    """The cached delta. Zero, missing or wrong-signed is None, never 0."""
    d = to_float((row or {}).get("Delta"))
    if d is None or not math.isfinite(d) or d == 0 or abs(d) > 1:
        return None
    return d if (d > 0) == (opt == "Call") else None


@dataclasses.dataclass
class Priced:
    tr: Trade
    net: float                           # points; negative is a credit
    exit_day: date
    reason: str
    raw: float                           # R, net of commission
    hedged: float                        # R, net of commission
    daily: list                          # [(day, hedged dollars)]
    mfe: float
    mae: float
    risk: float                          # dollars at risk at entry, capped by the stop
    delta0: float                        # position delta at the fill, in shares
    leg_deltas: tuple
    spot_gap: float | None               # share close against the option file's Price~


def price_trade(chain, sh: Shares, irx: Shares, tr: Trade) -> Priced | str:
    """Entry, exit scan and hedged P&L of one built trade, or a drop reason."""
    hist = [chain.history(lg)[1] for lg in tr.legs]
    px = [quote_mid(h.get(tr.fill)) for h in hist]
    if any(p is None for p in px):
        return "no_entry_quote"
    if SIM._monotonicity_violation(list(tr.legs), px, [SIM.CLOSE_MID_TAG] * len(px)):
        return "non_monotonic"
    dl = [row_delta(h.get(tr.fill), lg.opt_type) for h, lg in zip(hist, tr.legs)]
    if any(d is None for d in dl):
        return "no_delta"
    net = sum(lg.qty * p for lg, p in zip(tr.legs, px))
    if (net >= 0) == (tr.arm == "B") or net == 0:
        return "wrong_sign_net"
    i0, i1 = sh.pos[tr.fill], sh.pos[tr.last]
    days = sh.dates[i0 + 1:i1 + 1]
    marks = []
    for d in days:
        ms = [day_mark(h.get(d)) for h in hist]
        marks.append(None if any(m is None for m in ms)
                     else sum(lg.qty * m for lg, m in zip(tr.legs, ms)))
    if not any(m is not None for m in marks):
        return "no_marks"
    denom = abs(net)
    t = types.SimpleNamespace(
        dte_entry=(min(lg.expiration for lg in tr.legs) - tr.fill).days, signal_date=tr.fill,
        grid=days, marks=marks, cap_reached_expiry=False,
        pnl_of=lambda m: (m - net) / denom, dollars=lambda p: p * denom * 100)
    prof = {} if tr.arm == "C" else CREDIT_PROD if tr.arm == "B" else DEBIT_PROD
    out = replay(t, **prof)
    n = int(out["days_held"])
    comm = COMMISSION * sum(abs(lg.qty) for lg in tr.legs)

    v, share_delta = net * 100.0, 100.0 * sum(lg.qty * d for lg, d in zip(tr.legs, dl))
    delta0, leg0 = share_delta, tuple(dl)
    daily, path, prev = [], [], tr.fill
    for j in range(n):
        d = days[j]
        s0, s1 = float(sh.close[i0 + j]), float(sh.close[i0 + j + 1])
        v1 = marks[j] * 100.0 if marks[j] is not None else v
        carry = (share_delta * s0 - v) * rate_on(irx, prev) * (d - prev).days / 365.0
        h = (v1 - v) - share_delta * (s1 - s0 + sh.div.get(d, 0.0)) + carry
        h -= comm * ((j == 0) + (j == n - 1))
        daily.append((d, h))
        if marks[j] is not None:
            path.append(v1 - net * 100.0 - 2 * comm)
        v, prev = v1, d
        dl = [row_delta(hh.get(d), lg.opt_type) or old
              for hh, lg, old in zip(hist, tr.legs, dl)]
        share_delta = 100.0 * sum(lg.qty * x for lg, x in zip(tr.legs, dl))
    und = next((to_float(h[tr.fill].get("Price~")) for h in hist
                if to_float(h[tr.fill].get("Price~"))), None)
    s_f = float(sh.close[i0])
    risk = (B_risk(tr) + net) * 100.0 if tr.arm == "B" else net * 100.0
    return Priced(tr, net, days[n - 1], out["exit_reason"], (v - net * 100.0 - 2 * comm) / UNIT,
                  sum(h for _d, h in daily) / UNIT, daily, max(path) / UNIT, min(path) / UNIT,
                  min(risk, UNIT) if tr.arm != "C" else risk, delta0, leg0,
                  abs(s_f / und - 1) if und else None)


def B_risk(tr: Trade) -> float:
    return abs(tr.legs[0].strike - tr.legs[1].strike)


# ════════════════════════════════════════════════════════════════════════════
# The book
# ════════════════════════════════════════════════════════════════════════════

class CutChain:
    """Histories stop at `end`; None is no cut."""

    def __init__(self, chain, end):
        self.chain, self.end, self._memo = chain, end, {}

    def cached(self, *a):
        return self.chain.cached(*a)

    def history(self, leg):
        key = (leg.ticker, leg.expiration, leg.strike, leg.opt_type)
        if key not in self._memo:
            series, det = self.chain.history(leg)
            if self.end is not None:
                series = [(d, m) for d, m in series if d <= self.end]
                det = {d: r for d, r in det.items() if d <= self.end}
            self._memo[key] = (series, det)
        return self._memo[key]


def weekly(dates, lo: date, hi: date) -> list[date]:
    first = {}
    for d in dates:
        first.setdefault(d.isocalendar()[:2], d)
    return [d for d in sorted(first.values()) if lo <= d <= hi]


class Book:
    def __init__(self, chain, evidence, shares: dict, irx: Shares, cut: date | None):
        self.chain = CutChain(chain, cut)
        self.evidence, self.cut, self.irx = evidence, cut, irx
        self.sh = {t: s.cut(cut) if cut else s for t, s in shares.items()}
        self._sel, self._px, self._open = {}, {}, False

    def trades(self, arms=ARMS, dte=65, tickers=TICKERS, lo=START, hi=CUT) -> list[Trade]:
        out = []
        for tk in tickers:
            s = self.sh[tk]
            for d in weekly(s.dates, max(lo, TICKER_START.get(tk, lo)), hi):
                i = s.pos[d]
                if i + 1 >= len(s.dates):
                    continue
                for a in arms:
                    key = (a, tk, d, dte)
                    if key not in self._sel:
                        tr = select(self.chain, self.evidence, s, a, tk, d, s.dates[i + 1], dte,
                                    self.cut or s.dates[-1])
                        if tr.last:
                            tr.last = s.dates[bisect.bisect_left(s.dates, tr.last) - 1]
                        self._sel[key] = tr
                    out.append(self._sel[key])
        return out

    def open_outcomes(self) -> None:
        n = sum(t.status == "await" for t in self.trades())
        if n:
            raise AwaitingScrape(f"{n} primary trades await a contract")
        self._open = True

    def price(self, tr: Trade):
        if not self._open:
            raise AwaitingScrape("outcomes are closed until no primary trade awaits")
        key = (tr.arm, tr.ticker, tr.signal, tr.dte)
        if key not in self._px:
            self._px[key] = price_trade(self.chain, self.sh[tr.ticker], self.irx, tr)
        return self._px[key]

    def priced(self, trades) -> tuple[list[Priced], Counter]:
        out, drops = [], Counter()
        for t in trades:
            p = self.price(t) if t.status == "built" else t.reason
            if isinstance(p, str):
                drops[p] += 1
            else:
                out.append(p)
        return out, drops


#: Live contracts whose Barchart feed answered, empty, in two or more separate
#: runs on 2026-12-23. The shared skip-list never records a live contract, and a
#: history empty that late held no row on any 2026 fill, so the walk steps on.
EMPTY_FEED = frozenset({"TSM_20270115_285.00C", "TSM_20270115_295.00C", "TSM_20270115_315.00C"})


def build_book(cut: date | None = CUT) -> Book:
    return Book(NTF.Chain(), NTF.unlisted_evidence() | EMPTY_FEED, {t: load_shares(t) for t in TICKERS},
                load_shares("IRX"), cut)


def fetch_targets(book: Book, scope: str = "primary") -> list[dict]:
    """Unique contracts the awaiting trades name. The collector imports this."""
    groups = [("primary", book.trades())]
    if scope == "all":
        groups += [("dte45", book.trades(ALT_ARMS, 45)),
                   ("gld2022", book.trades(tickers=("GLD",), lo=GLD_CHECK[0], hi=GLD_CHECK[1]))]
    seen, needed = {}, {}
    for cat, trs in groups:
        for t in trs:
            if t.status != "await":
                continue
            for f in t.fetch:
                key = (t.ticker, *f)
                seen.setdefault(key, cat)
                if f in t.refetch:
                    d = t.fill - timedelta(days=DVS.REFETCH_MARGIN)
                    needed[key] = min(needed.get(key, d), d)
    return [dict(ticker=tk, opt_type=o, expiration=e, strike=k, category=c,
                 needed=needed.get((tk, o, e, k)))
            for (tk, o, e, k), c in sorted(seen.items(), key=lambda kv: (kv[1] != "primary",
                                                                         kv[0]))]


def plan(scope: str = "primary") -> list[dict]:
    return fetch_targets(build_book(), scope)


# ════════════════════════════════════════════════════════════════════════════
# The test: batch means, a two-sided t-test, Holm
# ════════════════════════════════════════════════════════════════════════════

ALPHA = 0.05
WEEK_BLOCK, MONTH_BLOCK = 4, 3
REF_R, REF_YEAR = 0.10, 0.05
GN_TRADES, GN_WEEKS = 200, 80
PBO_S, PBO_MAX = 16, 0.5
GC_PATHS, GC_MAX, GC_POWER, GC_SKEW_MAX = 20_000, 0.065, 0.90, 0.035
P1_START = date(2000, 6, 5)
P1_COST = 0.0005
ACCOUNT = 13_000.0


@dataclasses.dataclass
class Test:
    total: float                         # the summed series
    se: float                            # standard error of the total
    p: float
    half: float                          # CI95 half-width of the total
    n_blocks: int

    def mde(self, family: int) -> float:
        """The total found with 80% power at Holm's first step."""
        from scipy import stats
        df = self.n_blocks - 1
        return float(stats.t.ppf(1 - ALPHA / (2 * family), df) + stats.t.ppf(0.80, df)) * self.se


def block_sums(x: np.ndarray, block: int) -> np.ndarray:
    """Consecutive block sums on the last axis; a short last block joins the one before."""
    n = x.shape[-1] // block
    if n < 1:
        raise ValueError("fewer periods than one block")
    edges = np.arange(n) * block
    return np.add.reduceat(x, edges, axis=-1)


def t_test(x, block: int) -> Test:
    from scipy import stats
    x = np.asarray(x, float)
    b = block_sums(x, block)
    n = len(b)
    se = float(np.std(b, ddof=1) * math.sqrt(n))
    tot = float(b.sum())
    p = float(2 * stats.t.sf(abs(tot / se), n - 1)) if se > 0 else 1.0
    return Test(tot, se, p, float(stats.t.ppf(0.975, n - 1)) * se, n)


def holm(ps: dict) -> dict:
    """`{name: adjusted p}`, step-down and monotone."""
    out, hi = {}, 0.0
    for i, (k, p) in enumerate(sorted(ps.items(), key=lambda kv: kv[1])):
        hi = max(hi, min(1.0, (len(ps) - i) * p))
        out[k] = hi
    return out


def calibrate(n: int, block: int, paths: int = GC_PATHS, seed: int = 20261223):
    """GC: `(false-positive rate, power at 4 standard errors)` of `t_test` on
    fat-tailed series whose volatility clusters (GARCH 0.10 / 0.85, t5 shocks)."""
    from scipy import stats
    rng = np.random.default_rng(seed)
    z = rng.standard_t(5, size=(paths, n + 50)) / math.sqrt(5 / 3)
    h, x = np.ones(paths), np.empty((paths, n + 50))
    for j in range(n + 50):
        x[:, j] = np.sqrt(h) * z[:, j]
        h = 0.05 + 0.10 * x[:, j] ** 2 + 0.85 * h
    x = x[:, 50:]

    def rate(y):
        b = block_sums(y, block)
        m = b.shape[1]
        t = b.sum(axis=1) / (b.std(axis=1, ddof=1) * math.sqrt(m))
        return float(np.mean(2 * stats.t.sf(np.abs(t), m - 1) < ALPHA))
    return rate(x), rate(x + 4.0 / math.sqrt(n))


def skew_rate(n: int, block: int, paths: int = GC_PATHS, seed: int = 20261223) -> float:
    """GC-SKEW: how often a no-effect series with rare large losses looks good."""
    from scipy import stats
    rng = np.random.default_rng(seed)
    loss = (rng.random((paths, n)) < 0.02) * rng.exponential(8.0, (paths, n))
    b = block_sums(rng.normal(size=(paths, n)) - loss + 0.02 * 8.0, block)
    m = b.shape[1]
    t = b.sum(axis=1) / (b.std(axis=1, ddof=1) * math.sqrt(m))
    return float(np.mean(t > stats.t.ppf(0.975, m - 1)))


# ════════════════════════════════════════════════════════════════════════════
# Part 1 — direction on shares
# ════════════════════════════════════════════════════════════════════════════

def direction_daily(sh: Shares, irx: Shares) -> list[tuple]:
    """`[(day, w, w - mean w, excess return, turnover)]`; `w` is set at the prior close."""
    first = max(SMA_N - 1, bisect.bisect_left(sh.dates, P1_START))
    c = np.concatenate([[0.0], np.cumsum(sh.close)])
    rows, prev = [], 0
    for i in range(first, len(sh.dates) - 1):
        w = 1 if sh.close[i] > (c[i + 1] - c[i + 1 - SMA_N]) / SMA_N else -1
        d0, d1 = sh.dates[i], sh.dates[i + 1]
        rx = sh.adj[i + 1] / sh.adj[i] - 1 - rate_on(irx, d0) * (d1 - d0).days / 365.0
        rows.append((d1, w, float(rx), abs(w - prev) if prev else 0))
        prev = w
    mean_w = statistics.fmean(r[1] for r in rows)
    return [(d, w, w - mean_w, rx, t) for d, w, rx, t in rows]


def direction_monthly(series: dict) -> tuple[list, np.ndarray, np.ndarray]:
    """`(months, T1, T2)`: equal-weight across the tickers present each day."""
    day1, day2, k = defaultdict(float), defaultdict(float), Counter()
    for rows in series.values():
        for d, w, w_x, rx, turn in rows:
            day1[d] += w_x * rx - P1_COST * turn
            # the short leg alone trades one unit when w flips
            day2[d] += (-rx if w < 0 else 0.0) - P1_COST * turn / 2
            k[d] += 1
    m1, m2 = defaultdict(float), defaultdict(float)
    for d in k:
        m1[(d.year, d.month)] += day1[d] / k[d]
        m2[(d.year, d.month)] += day2[d] / k[d]
    months = sorted(m1)
    return months, np.array([m1[m] for m in months]), np.array([m2[m] for m in months])


def word_direction(t: Test, p_adj: float, years: float) -> str:
    if p_adj <= ALPHA:
        return "PAYS" if t.total > 0 else "CONTRARY"
    return "UNDERPOWERED-BY-DESIGN" if t.mde(2) / years > REF_YEAR else "NULL"


# ════════════════════════════════════════════════════════════════════════════
# Part 2 — grading
# ════════════════════════════════════════════════════════════════════════════

def week_axis(ps_by_arm: dict) -> list:
    """Every ISO week from the first to the last hedged day of any arm."""
    ds = [d for ps in ps_by_arm.values() for p in ps for d, _h in p.daily]
    lo = min(ds) - timedelta(days=min(ds).weekday())
    out = []
    while lo <= max(ds):
        out.append(lo)
        lo += timedelta(days=7)
    return out


def weekly_sums(ps: list, axis: list) -> np.ndarray:
    pos = {w: i for i, w in enumerate(axis)}
    out = np.zeros(len(axis))
    for p in ps:
        for d, h in p.daily:
            out[pos[d - timedelta(days=d.weekday())]] += h / UNIT
    return out


def theta(ps) -> float:
    return statistics.fmean(p.hedged for p in ps) if ps else float("nan")


def in_selloff(p: Priced) -> bool:
    return any(lo <= p.tr.signal <= hi for lo, hi in DVS.SELLOFF_WINDOWS)


def week_returns(axis: list, shares_: dict) -> np.ndarray:
    """Each ticker's simple return over each ISO week of `axis`, one column each."""
    out = np.zeros((len(axis), len(TICKERS)))
    for j, tk in enumerate(TICKERS):
        s = shares_[tk]
        for i, w in enumerate(axis):
            a = bisect.bisect_left(s.dates, w) - 1
            b = bisect.bisect_left(s.dates, w + timedelta(days=7)) - 1
            out[i, j] = s.close[b] / s.close[a] - 1 if b > a >= 0 else 0.0
    return out


def intercept(y: np.ndarray, x: np.ndarray) -> float:
    return float(np.linalg.lstsq(np.column_stack([np.ones(len(y)), x]), y, rcond=None)[0][0])


def failed_clauses(ps: list, pbo: float, axis: list, wret: np.ndarray,
                   skew_ok: bool) -> list[str]:
    """Clauses 2 to 7 of the bar that do not hold."""
    out = []
    y = weekly_sums(ps, axis)
    if not statistics.fmean(p.raw for p in ps) > 0:
        out.append("raw mean R not above zero")
    for tk in sorted({p.tr.ticker for p in ps}):
        if not theta([p for p in ps if p.tr.ticker != tk]) > 0:
            out.append(f"fails without {tk}")
    for lo, hi in DVS.SELLOFF_WINDOWS:
        keep = [not (w <= hi and w + timedelta(days=6) >= lo) for w in axis]
        if not y[keep].sum() > 0:
            out.append(f"fails without {lo:%Y-%m}")
    if not pbo < PBO_MAX:
        out.append(f"PBO {pbo:.3f}")
    if not intercept(y, wret) > 0:
        out.append("fails after removing leftover direction")
    if ps[0].tr.arm == "B" and not skew_ok:
        out.append("GC-SKEW")
    return out


def word_structure(ps: list, t: Test, p_adj: float, clauses) -> tuple[str, list[str]]:
    """`clauses()` returns the failed clauses; called only when it matters."""
    if len(ps) < GN_TRADES or len({p.tr.signal for p in ps}) < GN_WEEKS:
        return "UNDERPOWERED", ["GN floor"]
    if p_adj <= ALPHA:
        if t.total < 0:
            return "CONTRARY", []
        bad = clauses()
        return ("BEATS-SHARES, NOT A CANDIDATE", bad) if bad else ("CANDIDATE", [])
    return ("UNDERPOWERED" if t.mde(len(ARMS)) / len(ps) > REF_R else "NULL"), []


def pbo_of(ps_by_arm: dict, axis: list, shares_: dict) -> float:
    """PBO on theta: summed hedged R over trades opened, eighteen cells."""
    from scripts.backtest_study.lib import pbo as PBO
    pos = {w: i for i, w in enumerate(axis)}
    num, den = [], []
    for a in ARMS:
        ps = ps_by_arm[a]
        up = [p for p in ps if shares_[p.tr.ticker].above(p.tr.signal)]
        dn = [p for p in ps if shares_[p.tr.ticker].above(p.tr.signal) is False]
        for x in (ps, up, dn):
            n = np.zeros(len(axis))
            for p in x:
                n[pos[p.tr.fill - timedelta(days=p.tr.fill.weekday())]] += 1
            num.append(weekly_sums(x, axis))
            den.append(n)
    M = np.stack([np.column_stack(num), np.column_stack(den)], axis=2)
    M, _added = PBO.pad_head(M, PBO_S)
    return PBO.cscv(M, S=PBO_S, metric=PBO.ratio_metric).pbo


def cache_state(ps: list) -> str:
    """File count, skip-list size and one hash over the graded legs' files."""
    import hashlib
    import os
    from lib.barchart.options import cache_path
    from scripts.backtest.config import HISTORY_CACHE
    files = sorted({cache_path(HISTORY_CACHE, lg.ticker, lg.expiration, lg.strike, lg.opt_type)
                    for p in ps for lg in p.tr.legs})
    h = hashlib.sha256("".join(f"{f.name}:{f.stat().st_size};" for f in files).encode())
    n = sum(1 for _ in os.scandir(HISTORY_CACHE))
    return (f"cache: {n:,} files, skip-list {len(NTF.unlisted_evidence()):,}; graded legs "
            f"{len(files):,} files, sha256 {h.hexdigest()[:12]}")


def peak_risk(ps: list) -> float:
    """The largest sum of dollars at risk on any session."""
    ev = Counter()
    for p in ps:
        ev[(p.tr.fill, 0)] += p.risk
        ev[(p.exit_day, 1)] -= p.risk
    run = hi = 0.0
    for _k, v in sorted(ev.items()):
        run += v
        hi = max(hi, run)
    return hi


# ════════════════════════════════════════════════════════════════════════════
# Report
# ════════════════════════════════════════════════════════════════════════════

def hdr(s: str) -> None:
    print(f"\n{'=' * 78}\n{s}\n{'=' * 78}")


def line(name: str, ps: list) -> str:
    if not ps:
        return f"    {name:<26} n    0"
    med = statistics.median
    return (f"    {name:<26} n {len(ps):>4}  hedged {theta(ps):+.3f}  "
            f"raw {statistics.fmean(p.raw for p in ps):+.3f}  "
            f"win {sum(p.raw > 0 for p in ps) / len(ps):.0%}  "
            f"MFE {med(p.mfe for p in ps):+.2f}  MAE {med(p.mae for p in ps):+.2f}")


def report_direction(book: Book) -> None:
    hdr("PART 1 — direction: long above the 50-day average, short below it (shares)")
    series = {t: direction_daily(book.sh[t], book.irx) for t in TICKERS}
    months, x1, x2 = direction_monthly(series)
    yrs = len(months) / 12
    for nm, n in (("months", len(months)),):
        fp, pw = calibrate(n, MONTH_BLOCK)
        print(f"  GC {nm}: false positives {fp:.3f} (max {GC_MAX})  power {pw:.3f}")
        if fp > GC_MAX or pw < GC_POWER:
            raise Refused(2, "GC: the Part 1 test is not calibrated")
    ts = {"T1": t_test(x1, MONTH_BLOCK), "T2": t_test(x2, MONTH_BLOCK)}
    adj = holm({k: t.p for k, t in ts.items()})
    print(f"  {months[0]} to {months[-1]}, {len(months)} months; percent a year, net of cost")
    for k, what in (("T1", "switching against a constant position"), ("T2", "short side alone")):
        t = ts[k]
        print(f"  {k} {what}: {t.total / yrs:+.1%} CI95 [{(t.total - t.half) / yrs:+.1%}, "
              f"{(t.total + t.half) / yrs:+.1%}]  Holm p {adj[k]:.4f}  "
              f"MDE {t.mde(2) / yrs:.1%}")
        print(f">>> focus_structures {k} ({what}): {word_direction(t, adj[k], yrs)} <<<")
    print("  per ticker, printed only (percent a year):")
    for tk, rows in series.items():
        y = len(rows) / 252
        a = sum(wx * rx - P1_COST * tn for _d, _w, wx, rx, tn in rows) / y
        b = sum((-rx if w < 0 else 0) - P1_COST * tn / 2 for _d, w, _x, rx, tn in rows) / y
        lng = sum(rx for _d, _w, _x, rx, _t in rows) / y
        print(f"    {tk:<6} T1 {a:+7.1%}  T2 {b:+7.1%}  holding {lng:+7.1%}  "
              f"below average {sum(r[1] < 0 for r in rows) / len(rows):.0%} of days")


def census(book: Book, trades, label: str) -> int:
    c = Counter((t.arm, t.status if t.status != "drop" else t.reason) for t in trades)
    print(f"  {label}")
    for a in sorted({t.arm for t in trades}):
        print(f"    ARM {a}  " + "  ".join(f"{k[1]} {n}" for k, n in sorted(c.items())
                                           if k[0] == a))
    return sum(t.status == "await" for t in trades)


def reselect(book: Book, trades) -> tuple[int, int]:
    """GS: `(checked, moved)` when closes stop at the signal and listings at the fill."""
    chains, n, moved = {}, 0, 0
    for t in trades:
        if t.status != "built":
            continue
        ch = chains.setdefault(t.fill, CutChain(book.chain.chain, t.fill))
        s = book.sh[t.ticker].cut(t.signal)
        again = select(ch, book.evidence, s, t.arm, t.ticker, t.signal, t.fill, t.dte,
                       book.cut)
        n += 1
        moved += again.legs != t.legs
    return n, moved


def report_structures(book: Book) -> None:
    hdr("PART 2 — six structures against delta-matched shares")
    trades = book.trades()
    if census(book, trades, "census, primary trades"):
        print(">>> focus_structures PART 2: NOT BUILT — AWAITING SCRAPE <<<")
        return
    book.open_outcomes()
    ps = {a: [] for a in ARMS}
    for a in ARMS:
        ps[a], drops = book.priced([t for t in trades if t.arm == a])
        print(f"    ARM {a} priced {len(ps[a])}  dropped "
              + "  ".join(f"{k} {n}" for k, n in sorted(drops.items())))
    every = [p for x in ps.values() for p in x]
    gaps = [p.spot_gap for p in every if p.spot_gap is not None]
    ok = sum(g <= 0.01 for g in gaps) / len(gaps)
    print(f"  GP spot agreement within 1%: {ok:.1%} of {len(gaps)} entries")
    if ok < 0.98:
        raise Refused(2, "GP: share closes and option-file spots disagree")
    n, moved = reselect(book, trades)
    print(f"  GS strikes re-selected on data cut at D and F: {n} checked, {moved} moved")
    if moved:
        raise Refused(2, "GS: a strike moved when later data was removed")
    axis = week_axis(ps)
    fp, pw = calibrate(len(axis), WEEK_BLOCK)
    print(f"  GC weeks: false positives {fp:.3f} (max {GC_MAX})  power {pw:.3f}")
    if fp > GC_MAX or pw < GC_POWER:
        raise Refused(2, "GC: the Part 2 test is not calibrated")
    ts = {a: t_test(weekly_sums(ps[a], axis), WEEK_BLOCK) for a in ARMS}
    adj = holm({a: t.p for a, t in ts.items()})
    pbo = pbo_of(ps, axis, book.sh)
    wret = week_returns(axis, book.sh)
    skew = skew_rate(len(axis), WEEK_BLOCK)
    print(f"  GC-SKEW upper tail {skew:.3f} (max {GC_SKEW_MAX}): "
          f"{'PASS' if skew <= GC_SKEW_MAX else 'FAIL, ARM B cannot be a candidate'}")
    late = sum(p.exit_day < p.tr.last and p.reason == "cap_open" for p in every)
    print(f"  exits moved to an earlier marked session: {late} of {len(every)}")
    print("  " + cache_state(every))
    hdr("VERDICT — R is dollars / $1,000, per trade, net of commission")
    for a in ARMS:
        t, n = ts[a], len(ps[a])
        w, why = word_structure(ps[a], t, adj[a], lambda a=a: failed_clauses(
            ps[a], pbo, axis, wret, skew <= GC_SKEW_MAX))
        weeks = len({p.tr.signal for p in ps[a]})
        print(f"  ARM {a} {ARM_NAME[a]}: n {n} in {weeks} signal weeks  theta {t.total / n:+.3f} CI95 "
              f"[{(t.total - t.half) / n:+.3f}, {(t.total + t.half) / n:+.3f}]  "
              f"Holm p {adj[a]:.4f}  MDE {t.mde(len(ARMS)) / n:.3f}  "
              f"raw {statistics.fmean(p.raw for p in ps[a]):+.3f}")
        print(f">>> focus_structures ARM {a} ({ARM_NAME[a]}): {w}"
              + (f" ({'; '.join(why)})" if why else "") + " <<<")
    print(f">>> focus_structures PBO: {pbo:.3f} <<<")
    hdr("PRINTED ONLY — no line below is a finding")
    for a in ARMS:
        print(f"  ARM {a} {ARM_NAME[a]}")
        for tk in TICKERS:
            print(line(tk, [p for p in ps[a] if p.tr.ticker == tk]))
        for nm, want in (("above 50-day average", True), ("below 50-day average", False)):
            print(line(nm, [p for p in ps[a]
                            if book.sh[p.tr.ticker].above(p.tr.signal) is want]))
        for y in sorted({p.tr.signal.year for p in ps[a]}):
            print(line(str(y), [p for p in ps[a] if p.tr.signal.year == y]))
        print(line("inside sell-off windows", [p for p in ps[a] if in_selloff(p)]))
        print(line("outside sell-off windows", [p for p in ps[a] if not in_selloff(p)]))
        ex = Counter(p.reason for p in ps[a])
        dl = [statistics.median(abs(p.leg_deltas[i]) for p in ps[a])
              for i in range(len(ps[a][0].leg_deltas))]
        print(f"    exits {dict(ex)}  median leg deltas {[round(x, 2) for x in dl]}")
        pk = peak_risk(ps[a])
        print(f"    peak money at risk ${pk:,.0f}, {pk / ACCOUNT:.1f}x a ${ACCOUNT:,.0f} account; "
              f"median per trade ${statistics.median(p.risk for p in ps[a]):,.0f}")
    for lab, trs in (("45-day expiry", book.trades(ALT_ARMS, 45)),
                     ("GLD 2022-03 to 2023-12", book.trades(tickers=("GLD",), lo=GLD_CHECK[0],
                                                            hi=GLD_CHECK[1]))):
        if census(book, trs, lab):
            print("    NOT BUILT — AWAITING SCRAPE")
            continue
        for a in sorted({t.arm for t in trs}):
            print(line(f"ARM {a}", book.priced([t for t in trs if t.arm == a])[0]))


def report_forward() -> None:
    hdr("FORWARD — one read, from 2026-12-28")
    sh = load_shares("SMH")
    done = 0
    for d in weekly(sh.dates, FORWARD_START, SUNSET):
        i = sh.pos[d]
        near = [near_expiry(a, sh.dates[i + 1], 65) for a in ARMS] if i + 1 < len(sh.dates) else []
        done += bool(near) and max(near) <= sh.dates[-1]
    word = "STILL-OPEN" if done < FORWARD_WEEKS else "DUE — run the registered forward read"
    print(f"  signal weeks past their last session: {done} of {FORWARD_WEEKS}")
    print(f">>> focus_structures FORWARD: {word} <<<")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--refresh", action="store_true", help="re-download the share prices")
    args = ap.parse_args(argv)
    try:
        if args.refresh:
            fetch_shares(TICKERS + ("IRX",))
        book = build_book()
        short = [t for t in TICKERS if load_shares(t).dates[-1] < CUT]
        if short:
            raise Refused(3, f"GE: {short} end before {CUT}; run with --refresh")
        print(f"focus_structures — registration {REGISTRATION}. NOTHING SHIPS.")
        report_direction(book)
        report_structures(book)
        report_forward()
    except Refused as e:
        print(f"REFUSED: {e.message}. Exit {e.code}.")
        return e.code
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
