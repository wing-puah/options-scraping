"""position_cap_replay — does the three-position cap keep a $13,000 account inside the ruin bounds?

Registration: `research/pre-registrations/f4_deployment/position_cap_replay.md`
(2026-12-24). That file is the spec; this module implements it and adds
nothing to its bar. RESEARCH TIER: a reading for the operator. The deploy
card, the cap and every config file stay as they are whatever it prints.

ONE GRADED CONFIGURATION, `C3`: the card's first three picks a day, at most
three open positions, one per ticker, no reserve promoted, on a $13,000
account with a $1,000 budget and stop, the F1 floor and no delta caps. Four
more lines are printed as context and never graded: `NOCAP`, `C2`, `C1` and
`C3-TIGHT` (F2 with the tracked delta caps as refusals).

The bounds, the overlays, the resample, the candidate table and the ledger
are `ruin_bound`'s, imported and unchanged. The cap lives in
`lib/ruin_walk.py` as optional fields that default to off. Gate R2 holds that
vectorised walk equal to `account_sim.simulate()` driven through its `ranker`
hook by `card_ranker` below, a second copy of the cap written independently.

SAMPLE. Signal dates before 2026-08-12 only: later ladder-eligible rows are
still open on the 2026-12-09 export, and gate P1 refuses a sample that is not
final.

CALIBRATION. Before any outcome is printed, the joint drawdown rule (B1, B3
and B4 under O0 at every readable block length) is run on simulated books
whose true p95 drawdown is planted at 0.24 and at 0.36. The two error rates
gate the verdict's wording only.

Usage:
  python3 -m scripts.backtest_study run position_cap_replay
  python3 -m scripts.backtest_study.f4_deployment.position_cap_replay [--workers N]
  ... --calibrate-only     gates and calibration, no outcome figure
  ... --paths N            a smoke run; prints no verdict
"""
from __future__ import annotations

import argparse
import contextlib
import dataclasses
import io
import logging
import os
import re
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from scripts.backtest_study.f4_deployment import account_sim as AS  # noqa: E402
from scripts.backtest_study.f4_deployment import ruin_bound as RB  # noqa: E402
from scripts.backtest_study.lib import era  # noqa: E402
from scripts.backtest_study.lib import forward_drawdown as FD  # noqa: E402
from scripts.backtest_study.lib import mtm_curve as MC  # noqa: E402
from scripts.backtest_study.lib import protocol as P  # noqa: E402
from scripts.backtest_study.lib import ruin_walk as RW  # noqa: E402
from scripts.backtest_study.lib.book import load_book  # noqa: E402

DESIGNED_REFUSAL_EXIT_CODES = {2, 3}

hdr, sub = AS.hdr, AS.sub
pct, money, ci_str = RB.pct, RB.money, RB.ci_str

# ── registered constants (2026-12-24) ───────────────────────────────────────

SEED = 20261224
CAL_SEED = 20261225
N_PATHS = 5000
CAPITAL = 13000.0
BUDGET = 1000.0
CAP = 3
TIGHT_PER_POS = 0.25
TIGHT_NET = 2.50
#: Signal dates on or after this are not read (registration, "Dates").
SAMPLE_END = "2026-08-12"
INF = float("inf")

# The bounds and overlay sizes are `ruin_bound`'s own objects, never re-typed.
X_RUIN = RB.X_RUIN
P_RUIN = RB.P_RUIN
P_RUIN_STRESS = RB.P_RUIN_STRESS
D95 = RB.D95
D99 = RB.D99
R_MAX = RB.R_MAX
G_GAP = RB.G_GAP
MIN_BLOCKS = RB.MIN_BLOCKS

POPS = ("PRIMARY", "SECONDARY")
OVERLAYS = ("O0", "O1", "O2", "O3")
CLAUSES = ("B1", "B2", "B3", "B4", "B5")
#: The clauses the calibration covers (the joint drawdown rule).
CALIBRATED = frozenset({"B1", "B3", "B4"})

# Calibration (registration, "Calibration of the drawdown clause").
CAL_LOSS = 1160.0
CAL_GAIN = 600.0
CAL_RESERVE = 1160.0
CAL_STRESS_SHARE = 0.20
CAL_STRESS_SPELL = 20.0
CAL_STRESS_MULT = 2.0
CAL_STOP_MAX = 0.95
CAL_S_LO, CAL_S_HI = 0.02, 0.90
CAL_TOL = 0.005
CAL_MAX_ITER = 20
CAL_SAFE, CAL_BREACH = 0.24, 0.36
CAL_TRUTH_HIST = 2000
CAL_TRUTH_CHUNK = 100
CAL_TEST_HIST = 200
CAL_TEST_CHUNK = 20
CAL_TEST_PATHS = 500
CAL_RATE_MAX = 0.20

V_UNDER = "UNDERPOWERED"
V_FAIL = "DOES NOT MEET THE BOUNDS"
V_FAIL_SIZE = "DOES NOT MEET THE BOUNDS — ENTRY SIZE ONLY"
V_FAIL_NR = "DOES NOT MEET THE BOUNDS — NOT RELIABLE"
V_MEETS = "MEETS THE BOUNDS"
V_MEETS_NR = "MEETS THE BOUNDS — NOT RELIABLE"

log = logging.getLogger("position_cap_replay")


@dataclass(frozen=True)
class Line:
    """One printed configuration. Only the graded one feeds the verdict."""
    label: str
    max_open: int | None
    per_ticker: bool
    f1: bool
    tight: bool = False
    graded: bool = False

    @property
    def basis(self) -> str:
        return "tight" if self.tight else "open"

    def walk_cfg(self) -> RW.WalkCfg:
        return RW.WalkCfg(label=self.label, net_cap=TIGHT_NET if self.tight else INF,
                          take_floor=self.f1, ruin_frac=X_RUIN, card_cut=True,
                          one_per_ticker=self.per_ticker, max_open=self.max_open)


LINES = (Line("C3", CAP, True, True, graded=True),
         Line("NOCAP", None, False, True),
         Line("C2", 2, True, True),
         Line("C1", 1, True, True),
         Line("C3-TIGHT", CAP, True, False, tight=True))
GRADED = LINES[0]


# ════════════════════════════════════════════════════════════════════════════
# The cap, twice: ticker ids for the vectorised walk, and an independent
# ranker for `account_sim.simulate()` (gate R2)
# ════════════════════════════════════════════════════════════════════════════

_SEPARATORS = re.compile(r"[\s./\-_]+")


def norm_ticker(ticker) -> str:
    """Upper case with spaces, dots, slashes, dashes and underscores removed.

    Written here on its own; the journal's `_cap_ticker` is never imported.
    """
    return _SEPARATORS.sub("", str(ticker or "").upper())


def ticker_ids(recs: list) -> np.ndarray:
    ids: dict[str, int] = {}
    return np.array([ids.setdefault(norm_ticker(r["ticker"]), len(ids)) for r in recs],
                    dtype=np.int64)


def card_ranker(line: Line, k: int):
    """The day's picks as the card would leave them, for `simulate()`'s hook.

    The card cuts to its first `k` picks, then holds back a pick whose ticker
    is open or was kept above it, and any pick past the free slots. It
    promotes nothing. `open_pos` is the book after `release_before`, which is
    what the card reads.
    """
    def ranker(_d, ranked, open_pos, _led, _net_open, _marked):
        picks = list(ranked)[:k]
        if line.max_open is None and not line.per_ticker:
            return picks
        taken = {norm_ticker(p.rec["ticker"]) for p in open_pos}
        free = None if line.max_open is None else max(0, line.max_open - len(open_pos))
        kept: list = []
        for rec in picks:
            tk = norm_ticker(rec["ticker"])
            if line.per_ticker and tk in taken:
                continue
            if free is not None and len(kept) >= free:
                continue
            kept.append(rec)
            taken.add(tk)
        return kept
    return ranker


def sample(recs: list) -> tuple[list, int]:
    """Drop every row dated on or after `SAMPLE_END`. Returns `(kept, n_dropped)`."""
    kept = [r for r in recs if str(r["date"])[:10] < SAMPLE_END]
    return kept, len(recs) - len(kept)


def account(st: AS.Settings, tight: bool) -> AS.Settings:
    """The registered $13,000 account; `tight` restores the tracked delta caps."""
    out = dataclasses.replace(
        st, capital=CAPITAL, risk_pct=BUDGET / CAPITAL, dollar_stop=None,
        per_pos_cap=TIGHT_PER_POS if tight else INF,
        net_cap=TIGHT_NET if tight else INF)
    if out.budget != BUDGET or out.stop != BUDGET:
        raise ValueError(f"budget {out.budget!r} / stop {out.stop!r} is not exactly {BUDGET}")
    return out


def as_cfg(st_x: AS.Settings, line: Line) -> AS.Cfg:
    return st_x.cfg(line.label, take_floor=line.f1, compound=False)


def build(pop_recs: list, st_x: AS.Settings, cache: dict, charge_cost: bool = True) -> RB.Built:
    """`ruin_bound.build`, plus the ticker id of every candidate."""
    b = RB.build(pop_recs, st_x, cache, charge_cost=charge_cost)
    b.table.ticker = ticker_ids(b.recs)
    return b


def identity(b: RB.Built, line: Line) -> RW.Result:
    return RW.walk(b.table, np.arange(b.table.n)[None, :], line.walk_cfg(), record=True)


# ════════════════════════════════════════════════════════════════════════════
# The bar and the verdict — pure, so the tests can reach them
# ════════════════════════════════════════════════════════════════════════════

def clause_flags(out: dict, readable: dict, Ls) -> dict:
    """`{(clause, pop, L): bool}` for every READABLE (pop, L) of the graded line.

    `out[(pop, L)]` is one `ruin_walk.run_task` result.
    """
    flags = {}
    for pop in POPS:
        for L in Ls:
            if not readable[(pop, L)]:
                continue
            o = out[(pop, L)]
            o2 = o["O2"]["o2_99"]
            flags[("B1", pop, L)] = o["O0"]["p_ruin"] <= P_RUIN
            flags[("B2", pop, L)] = (o["O1"]["p_ruin"] <= P_RUIN_STRESS
                                     and o["O3"]["p_ruin"] <= P_RUIN_STRESS)
            flags[("B3", pop, L)] = o["O0"]["dd95"] <= D95
            flags[("B4", pop, L)] = o["O0"]["dd99"] <= D99
            flags[("B5", pop, L)] = (o2 != o2) or o2 <= R_MAX
    return flags


def failing(flags: dict) -> set:
    return {c for (c, _pop, _L), ok in flags.items() if not ok}


def verdict(primary_readable: bool, fails: set, false_fail, false_pass) -> str:
    """The registered table, first match wins. A rate of `None` was not measured.

    `primary_readable` is True only when the primary L is readable on BOTH
    populations.
    """
    if not primary_readable:
        return V_UNDER
    if fails == {"B5"}:
        return V_FAIL_SIZE
    if fails:
        weak = false_fail is None or false_fail > CAL_RATE_MAX
        return V_FAIL_NR if (fails <= CALIBRATED and weak) else V_FAIL
    weak = false_pass is None or false_pass > CAL_RATE_MAX
    return V_MEETS_NR if weak else V_MEETS


def decide(g_out: dict, readable: dict, Ls, L_primary: int, false_fail, false_pass) -> dict:
    """The whole grading step, pure: clause flags -> failing set -> the two lines.

    Every readable L on both populations enters the flags, and the primary L
    must be readable on BOTH populations or the token is UNDERPOWERED.
    """
    flags = clause_flags(g_out, readable, Ls)
    fails = failing(flags)
    return dict(flags=flags, fails=fails,
                token=verdict(all(readable[(pop, L_primary)] for pop in POPS), fails,
                              false_fail, false_pass),
                reading=drawdown_reading(fails, false_fail, false_pass))


def rate_interval(name: str, rate, n: int = CAL_TEST_HIST) -> str:
    """A calibration rate with its Wilson 95% interval, for the caveat line."""
    if rate is None:
        return f"{name} not measured"
    lo, hi = RW.wilson(int(round(rate * n)), n)
    return f"{name} {100 * rate:.1f}% (95% interval {100 * lo:.0f}% to {100 * hi:.0f}%)"


def drawdown_reading(fails: set, false_fail, false_pass) -> str:
    """The mandatory second verdict line (registration, "Verdicts").

    The rate that applies is the false-fail rate when B1, B3 or B4 fails and
    the false-pass rate when all three hold. A failing clause the calibration
    does not cover (B2, B5) is named.
    """
    rate = false_fail if fails & CALIBRATED else false_pass
    word = ("NOT MEASURED" if rate is None
            else "NOT RELIABLE" if rate > CAL_RATE_MAX else "RELIABLE")
    extra = "".join(f"; {c} not calibrated" for c in sorted(fails - CALIBRATED))
    return f"DRAWDOWN READING: {word}{extra}"


# ════════════════════════════════════════════════════════════════════════════
# Calibration — simulated books with a planted true p95 drawdown
# ════════════════════════════════════════════════════════════════════════════

@dataclass
class Synth:
    """The fixed part of `n_hist` simulated histories laid end to end.

    Everything except the outcomes: which sessions carry a card, each pick's
    ticker and holding period, whether it was entered in a stressed session,
    and the uniform draw its stop is read from. Holding these fixed while `s`
    moves makes the planted drawdown a smooth function of `s`.
    """
    n_hist: int
    H: int
    cand: np.ndarray
    entry: np.ndarray
    ticker: np.ndarray
    k: np.ndarray
    stressed: np.ndarray
    u: np.ndarray


def synth_structure(rng: np.random.Generator, n_hist: int, H: int, q: float,
                    pool_tk: np.ndarray, pool_k: np.ndarray,
                    pool_size: np.ndarray) -> Synth:
    """`pool_size` holds the real cards' pick counts (1 to 3); a simulated card
    draws its size from it and lists that many picks."""
    if len(np.unique(pool_tk)) < 3:
        raise ValueError("the pool needs three distinct tickers to fill a card")
    p_cs = 1.0 / (CAL_STRESS_SPELL * (1.0 - CAL_STRESS_SHARE) / CAL_STRESS_SHARE)
    p_sc = 1.0 / CAL_STRESS_SPELL
    state = np.zeros((n_hist, H), dtype=bool)
    cur = rng.random(n_hist) < CAL_STRESS_SHARE
    flips = rng.random((n_hist, H))
    for t in range(H):
        state[:, t] = cur
        cur = np.where(cur, flips[:, t] >= p_sc, flips[:, t] < p_cs)
    n = n_hist * H
    emit = np.nonzero(rng.random(n) < q)[0]
    m = len(emit)
    idx = rng.integers(0, len(pool_tk), size=(m, 3))
    for _ in range(500):
        tk = pool_tk[idx]
        dup = (tk[:, 0] == tk[:, 1]) | (tk[:, 0] == tk[:, 2]) | (tk[:, 1] == tk[:, 2])
        if not dup.any():
            break
        idx[dup] = rng.integers(0, len(pool_tk), size=(int(dup.sum()), 3))
    else:
        raise RuntimeError("could not draw three distinct tickers for every card")
    size = pool_size[rng.integers(0, len(pool_size), size=m)]
    ids = np.arange(3 * m).reshape(m, 3)
    cand = np.full((n, 3), -1, dtype=np.int64)
    cand[emit] = np.where(np.arange(3)[None, :] < size[:, None], ids, -1)
    entry = np.repeat(emit, 3)
    return Synth(n_hist=n_hist, H=H, cand=cand, entry=entry,
                 ticker=pool_tk[idx].reshape(-1).astype(np.int64),
                 k=pool_k[idx].reshape(-1).astype(np.int64),
                 stressed=state.reshape(-1)[entry], u=rng.random(3 * m))


def synth_table(sy: Synth, s: float) -> RW.Table:
    """The simulated book at calm-session stop probability `s`."""
    p_stop = np.where(sy.stressed, min(CAL_STOP_MAX, CAL_STRESS_MULT * s), s)
    final = np.where(sy.u < p_stop, -CAL_LOSS, CAL_GAIN)
    C = len(final)
    W = int(sy.k.max()) + 1 if C else 1
    offs = np.arange(W)[None, :]
    kk = sy.k[:, None]
    frac = np.where(kk > 0, np.minimum(offs, kk) / np.maximum(kk, 1), 1.0)
    marks = np.zeros((C + 1, W))
    marks[:C] = final[:, None] * frac
    zeros = np.zeros(C, dtype=bool)
    return RW.Table(n=sy.n_hist * sy.H, cand=sy.cand, reserved=np.full(C, CAL_RESERVE),
                    dn=np.zeros(C), dollars=final.astype(float), k=sy.k, entry=sy.entry,
                    unsizable=zeros, over_budget=zeros, pp_bad=zeros, marks=marks,
                    capital=CAPITAL, max_per_day=3, ticker=sy.ticker)


def ordered_paths(n_hist: int, H: int) -> np.ndarray:
    """One path per history: its own sessions, in order. The truth is read here."""
    return (np.arange(n_hist) * H)[:, None] + np.arange(H)[None, :]


def resampled_paths(rng: np.random.Generator, n_hist: int, H: int, L: float,
                    n_paths: int) -> np.ndarray:
    """`n_paths` stationary-block paths inside each history, history-major."""
    base = np.repeat(np.arange(n_hist) * H, n_paths)[:, None]
    return base + RW.stationary_indices(H, H, L, n_hist * n_paths, rng)


def rule_passes(maxdd: np.ndarray, ruined: np.ndarray) -> np.ndarray:
    """The joint drawdown rule on `[n_hist, n_paths]` arrays: B1, B3 and B4."""
    return ((np.percentile(maxdd, 95, axis=1) <= D95)
            & (np.percentile(maxdd, 99, axis=1) <= D99)
            & (ruined.mean(axis=1) <= P_RUIN))


def _cal_task(args: tuple):
    """One chunk of simulated histories.

    `truth`: each history walked once in order; returns its max drawdown and
    whether it was ruined. `test`: each history resampled at every L in `Ls`;
    returns whether the joint rule passed at all of them.
    """
    mode, kind, chunk, n_hist, H, q, pool_tk, pool_k, pool_size, s, Ls, n_paths = args
    rng = np.random.default_rng([CAL_SEED, kind, chunk])
    sy = synth_structure(rng, n_hist, H, q, pool_tk, pool_k, pool_size)
    tab = synth_table(sy, s)
    wc = GRADED.walk_cfg()
    if mode == "truth":
        r = RW.walk(tab, ordered_paths(n_hist, H), wc)
        return r.maxdd, r.ruined
    ok = np.ones(n_hist, dtype=bool)
    for L in Ls:
        r = RW.walk(tab, resampled_paths(rng, n_hist, H, L, n_paths), wc)
        ok &= rule_passes(r.maxdd.reshape(n_hist, n_paths),
                          r.ruined.reshape(n_hist, n_paths))
    return ok


def _map(ex, tasks):
    return list(map(_cal_task, tasks)) if ex is None else list(ex.map(_cal_task, tasks))


def true_stats(ex, s: float, H: int, q: float, pools: tuple,
               n_hist: int = CAL_TRUTH_HIST, chunk: int = CAL_TRUTH_CHUNK) -> dict:
    """The true p95, p99 and ruin share of the simulated book at `s`.

    The same chunks and seeds on every call, so only `s` moves between steps.
    """
    tasks = [("truth", 0, c, chunk, H, q, *pools, s, (), 0)
             for c in range(n_hist // chunk)]
    parts = _map(ex, tasks)
    dd = np.concatenate([a for a, _b in parts])
    ruined = np.concatenate([b for _a, b in parts])
    return dict(p95=float(np.percentile(dd, 95)), p99=float(np.percentile(dd, 99)),
                ruin=float(ruined.mean()))


def find_s(ex, target: float, H: int, q: float, pools: tuple, **kw):
    """Bisect `s` so the true p95 is `target`. Returns `(s, stats, steps)`;
    `s` is None when the target lies outside what [lo, hi] can produce or no
    step lands within the tolerance."""
    lo, hi = CAL_S_LO, CAL_S_HI
    f_lo = true_stats(ex, lo, H, q, pools, **kw)
    f_hi = true_stats(ex, hi, H, q, pools, **kw)
    if not f_lo["p95"] <= target <= f_hi["p95"]:
        return None, dict(p95=(f_lo["p95"], f_hi["p95"])), 0
    st = f_lo
    for step in range(1, CAL_MAX_ITER + 1):
        mid = 0.5 * (lo + hi)
        st = true_stats(ex, mid, H, q, pools, **kw)
        if abs(st["p95"] - target) <= CAL_TOL:
            return mid, st, step
        if st["p95"] < target:
            lo = mid
        else:
            hi = mid
    return None, st, CAL_MAX_ITER


def rule_pass_share(ex, kind: int, s: float, H: int, q: float, pools: tuple, Ls: tuple,
                    n_hist: int = CAL_TEST_HIST, chunk: int = CAL_TEST_CHUNK,
                    n_paths: int = CAL_TEST_PATHS) -> float:
    """Share of fresh histories on which the resample passes the joint rule."""
    tasks = [("test", kind, c, chunk, H, q, *pools, s, tuple(Ls), n_paths)
             for c in range(n_hist // chunk)]
    return float(np.mean(np.concatenate(_map(ex, tasks))))


def calibrate(ex, H: int, q: float, pools: tuple, Ls: tuple, **kw) -> dict:
    """Both plants. A rate is None when it was not measured: its plant could
    not be built, or the safe plant is not safe on its true p99 or ruin share."""
    out = {}
    for name, kind, target in (("safe", 1, CAL_SAFE), ("breach", 2, CAL_BREACH)):
        s, stats, steps = find_s(ex, target, H, q, pools)
        share = None if s is None else rule_pass_share(ex, kind, s, H, q, pools, Ls, **kw)
        out[name] = dict(target=target, s=s, stats=stats, steps=steps, pass_share=share)
    safe = out["safe"]
    safe["is_safe"] = (safe["s"] is not None and safe["stats"]["p99"] <= D99
                       and safe["stats"]["ruin"] <= P_RUIN)
    out["false_fail"] = (1.0 - safe["pass_share"]) if safe["is_safe"] else None
    out["false_pass"] = out["breach"]["pass_share"]
    return out


def print_calibration(cal: dict, H: int, q: float, n_pool: int, Ls: tuple) -> None:
    hdr("CALIBRATION OF THE DRAWDOWN RULE — simulated books, printed before any outcome")
    print(f"  The rule: B1, B3 and B4 under O0 at every readable L ({', '.join(map(str, Ls))}).\n"
          f"  Each simulated history: {H} sessions, a card on {100 * q:.1f}% of them, sized\n"
          f"  like the real cards. Each pick copies the ticker and holding period of one\n"
          f"  of {n_pool} real first-three candidates. A stop books -${CAL_LOSS:,.0f}, any "
          f"other pick\n  +${CAL_GAIN:,.0f}; stressed sessions ({100 * CAL_STRESS_SHARE:.0f}%, "
          f"spells of {CAL_STRESS_SPELL:.0f}) double the stop\n  probability. These are "
          f"assumptions, not estimates. Every pick reserves\n  ${CAL_RESERVE:,.0f}, so cash "
          f"rarely binds. True figures from {CAL_TRUTH_HIST} histories walked in\n  order. "
          f"Test: {CAL_TEST_HIST} fresh histories, {CAL_TEST_PATHS} paths each. Seed "
          f"{CAL_SEED}.\n  Limits: stops are independent given the market state, so stronger\n"
          f"  clustering in the real book would make the real test weaker. The density\n"
          f"  is PRIMARY's. B2 and B5 are not calibrated.")
    for name, label in (("safe", "SAFE plant"), ("breach", "BREACH plant")):
        c = cal[name]
        if c["s"] is None:
            print(f"  {label}: target {c['target']:.2f} NOT BUILT (search ended at "
                  f"{c['stats']['p95']}); that side is not measured.")
            continue
        z = c["stats"]
        print(f"  {label}: true p95 {z['p95']:.3f} (target {c['target']:.2f}), true p99 "
              f"{z['p99']:.3f}, true ruin {100 * z['ruin']:.2f}%, at s = {c['s']:.4f} in "
              f"{c['steps']} steps;\n      the rule passes {100 * c['pass_share']:.1f}% of "
              f"histories.")
    if cal["safe"]["s"] is not None and not cal["safe"]["is_safe"]:
        print(f"  The SAFE plant is not safe on its true p99 (bound {D99}) or ruin share "
              f"(bound {P_RUIN}),\n  so the false-fail rate is not measured.")

    def rate(x):
        return "not measured" if x is None else f"{100 * x:.1f}%"
    print(f"  FALSE-FAIL rate (a safe book fails the rule):     {rate(cal['false_fail'])}")
    print(f"  FALSE-PASS rate (a breaching book passes it):     {rate(cal['false_pass'])}")
    print(f"  A rate above {100 * CAL_RATE_MAX:.0f}%, or one not measured, marks that side "
          f"of the verdict NOT RELIABLE.")


# ════════════════════════════════════════════════════════════════════════════
# Worker processes for the resample
# ════════════════════════════════════════════════════════════════════════════

_TABLES: dict = {}


def _init(tables: dict) -> None:
    _TABLES.update(tables)


def _task(args: tuple) -> tuple:
    basis, pop, L, line, n_paths = args
    stream = (0, POPS.index(pop), int(L))
    out = RW.run_task(_TABLES[(basis, pop)], line.walk_cfg(), L, n_paths, SEED, stream, G_GAP)
    return pop, L, line.label, out


# ════════════════════════════════════════════════════════════════════════════
# main
# ════════════════════════════════════════════════════════════════════════════

def quiet_gates(recs, picked, st) -> tuple[dict, str]:
    """`account_sim`'s G2-G5 with their printout captured.

    The G3 block prints the probe account's realized dollars, which is an
    outcome of the uncapped book. The registration says no outcome prints
    before the calibration, so the text is returned and shown only on failure.
    """
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        res = AS.run_gates(recs, picked, st, AS.new_cache())
    return res, buf.getvalue()


def pending_in_sample() -> int:
    """Gate P1: ladder-eligible rows in the sample still inside their path window."""
    recs, _ = load_book(include_bs=False, include_pending=True)
    return sum(1 for r in recs if r.get("pending") and str(r["date"])[:10] < SAMPLE_END
               and P.ladder_eligible(r))


def main(argv=None) -> int:  # noqa: C901 — one linear report, gate by gate
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    ap.add_argument("--paths", type=int, default=N_PATHS,
                    help=f"paths per line (registered: {N_PATHS}); any other value is a "
                         f"smoke run and prints no verdict")
    ap.add_argument("--calibrate-only", action="store_true",
                    help="run the gates and the calibration, print no outcome figure")
    args = ap.parse_args(argv)
    logging.getLogger("backtest").setLevel(logging.ERROR)
    smoke = args.paths != N_PATHS
    t0 = time.time()

    st = AS.load_settings(AS.DEFAULT_CONFIG)
    if (abs(st.per_pos_cap - TIGHT_PER_POS) > 1e-9 or abs(st.net_cap - TIGHT_NET) > 1e-9
            or st.max_per_day != 3):
        print(f"REFUSED — config caps ({st.per_pos_cap}, {st.net_cap}) or picks per day "
              f"({st.max_per_day}) are not the registered ({TIGHT_PER_POS}, {TIGHT_NET}, 3)")
        return 2
    assert abs(BUDGET - AS.MAX_LOSS_ABS) < 1e-9, "BUDGET must be MAX_LOSS_ABS"
    st_x = {"open": account(st, False), "tight": account(st, True)}

    hdr("position_cap_replay — does the three-position cap keep a $13,000 account "
        "inside the ruin bounds?")
    print(f"""  Registration research/pre-registrations/f4_deployment/position_cap_replay.md
  (2026-12-24). A READING FOR THE OPERATOR: the card, the cap and every config
  file stay as they are whatever this prints.
  A resample recombines one history. It shows how bad the ORDER of this
  history could have been, not how bad a different market could be.
  Account: ${CAPITAL:,.0f}, ${BUDGET:,.0f} budget and stop, three picks a day, cash enforced.
  Graded line {GRADED.label}: at most {CAP} open, one per ticker, F1, no delta caps.
  Exit marks are the stored daily marks, not capped to the closing quote
  (next-steps item 22: about 3% of rows would change exit day).
  Seed {SEED}. Paths per line {args.paths}{'  (SMOKE RUN — no verdict)' if smoke else ''}.""")

    # ── R0 era, the seal, P1 ─────────────────────────────────────────────
    recs, diag = load_book(include_bs=False)
    recs, n_late = sample(recs)
    dates = sorted({str(r["date"])[:10] for r in recs})
    print(f"  era {diag.get('era')}  book {len(recs)} rows  {len(dates)} dates  "
          f"{dates[0] if dates else '-'} -> {dates[-1] if dates else '-'}")
    print(f"  This study read no signal date on or after {SAMPLE_END}; {n_late} later "
          f"rows dropped here.")
    print("  R0 ERA: PASS (load_book resolved and checked the era)")
    n_pending = pending_in_sample()
    print(f"  P1 FINAL SAMPLE: {n_pending} ladder-eligible rows before {SAMPLE_END} are still "
          f"pending -> {'PASS' if n_pending == 0 else 'FAIL'}")
    if n_pending:
        print("\nGATE FAILURE (P1) — the sample is not final. No verdict. Exit 1.")
        return 1

    episodes = AS.dense_episodes(
        (d for d, _ in P.ordered_by_day(recs, P.ladder_rank, P.ladder_eligible)),
        max_gap=st.episode_max_gap, min_dates=st.episode_min_dates)
    ep_dates = {d for ep in episodes for d in ep}
    all_dates = {r["date"] for r in recs}
    refusal = AS.primary_refusal(all_dates, ep_dates, st)
    if refusal:
        print(f"\nREFUSED — {refusal}")
        return era.EXIT_THIN_ERA
    pop_dates = {"PRIMARY": ep_dates, "SECONDARY": all_dates}
    picked = P.top_k_per_day(recs, P.ladder_rank, k=st.max_per_day,
                             eligible_fn=P.ladder_eligible)

    # ── R4 part 1: account_sim's G2-G5 on this account ──────────────────
    print(f"\n######## account_sim gates on the ${CAPITAL:,.0f} account ########")
    gates, gate_text = quiet_gates(recs, picked, st_x["open"])
    print("  " + "  ".join(f"{k}: {'PASS' if v else 'FAIL'}"
                           for k, v in sorted(gates.items()) if k != "ok"))
    if not gates["ok"]:
        print(gate_text)
        print("\nGATE FAILURE (account_sim G2-G5, part of R4) — no verdict. Exit 1.")
        return 1
    print("  account_sim's own gate printout is withheld: its G3 line carries a dollar\n"
          "  figure of the uncapped book. It is shown only when a gate fails.")

    # ── tables ───────────────────────────────────────────────────────────
    cache = AS.new_cache()
    built: dict[tuple, RB.Built] = {}
    gross: dict[tuple, RB.Built] = {}
    hdr("POPULATION AND SESSION SERIES (counts only)")
    print(f"  PRIMARY: {len(episodes)} dense episodes, {len(ep_dates)} signal dates.  "
          f"SECONDARY: {len(all_dates)} signal dates.")
    for basis in ("open", "tight"):
        for pop in POPS:
            pr = [r for r in recs if r["date"] in pop_dates[pop]]
            built[(basis, pop)] = build(pr, st_x[basis], cache, charge_cost=True)
            gross[(basis, pop)] = build(pr, st_x[basis], cache, charge_cost=False)
    for pop in POPS:
        b = built[("open", pop)]
        first3 = b.table.cand[:, :3]
        ids3 = first3[first3 >= 0]
        no_delta = sum(1 for cid in ids3 if b.recs[cid].get("delta") is None)
        print(f"  {pop:<9}  sessions H = {b.table.n:4d} ({b.series[0]} -> {b.series[-1]})  "
              f"signal sessions {len(b.table.signal_sessions()):3d}  card picks "
              f"{len(ids3)}  tickers {len(set(b.table.ticker[ids3].tolist()))}  "
              f"picks with no delta (O1 skips them) {no_delta}")

    ident = {(pop, ln.label): identity(built[(ln.basis, pop)], ln)
             for pop in POPS for ln in LINES}

    # ── R1 cost coverage ─────────────────────────────────────────────────
    hdr("R1 COST COVERAGE — every sizable first-three pick")
    r1_ok = True
    for pop in POPS:
        b = built[("open", pop)]
        ids3 = b.table.cand[:, :3]
        ids3 = [int(c) for c in ids3[ids3 >= 0] if not b.table.unsizable[c]]
        n_cov = sum(1 for cid in ids3 if b.has_cost[cid])
        ok = n_cov == len(ids3)
        r1_ok &= ok
        print(f"  {pop:<9}  sizable card picks {len(ids3):4d}  carrying cost_total + "
              f"cost_basis {n_cov:4d}  -> {'PASS' if ok else 'FAIL'}")
    print(f"  R1: {'PASS' if r1_ok else 'FAIL'}")

    # ── block length ─────────────────────────────────────────────────────
    hdr("BLOCK LENGTH — read before any outcome figure is printed")
    src = ident[("PRIMARY", GRADED.label)]
    bp = built[("open", "PRIMARY")]
    held = [bp.replays[cid]["days_held"] for _p, _t, cid in src.decisions]
    if not held:
        print("REFUSED — the graded line takes no position on PRIMARY")
        return era.EXIT_THIN_ERA
    p75 = FD.pctile(held, 75)
    Ls = RB.block_lengths(p75)
    L_primary = Ls[0]
    print(f"  p75 of held sessions, {GRADED.label}, PRIMARY: {p75:.1f} ({len(held)} positions)")
    print(f"  primary L = {L_primary}; sensitivity L = {Ls[1]} and {Ls[2]}")
    readable = {}
    for pop in POPS:
        n = built[("open", pop)].table.n
        cells = []
        for L in Ls:
            readable[(pop, L)] = n / L >= MIN_BLOCKS
            cells.append(f"L={L}: H/L={n / L:5.1f} "
                         f"{'read' if readable[(pop, L)] else 'TOO FEW BLOCKS, not read'}")
        print(f"  {pop:<9}  " + "   ".join(cells))

    # ── R2 identity against simulate() through its ranker hook ──────────
    hdr("R2 IDENTITY — the vectorised walk vs account_sim.simulate() with the cap "
        "in its ranker hook")
    r2_ok = True
    for pop in POPS:
        for ln in LINES:
            gb = gross[(ln.basis, pop)]
            mine = identity(gb, ln)
            mpos = RB.positions(gb, mine)
            sim = AS.simulate(gb.day_lists, as_cfg(st_x[ln.basis], ln), cache=cache,
                              ranker=card_ranker(ln, st.max_per_day))
            same = RB.signature(mpos) == RB.signature(sim.signal_pos)
            _, vals = AS.equity_curve(sim.signal_pos)
            rdd = -AS.max_drawdown(vals) / CAPITAL
            bc = MC.book_curves(sim.signal_pos, target=MC.TARGET_POSITION)
            mdd = -MC.max_drawdown(bc.mtm.daily) / CAPITAL
            tol = 0.01 * max(1, sum(p.contracts for p in sim.signal_pos)) / CAPITAL
            ok = (same and abs(rdd - mine.rmaxdd[0]) < 1e-9
                  and abs(mdd - mine.maxdd[0]) <= tol)
            r2_ok &= ok
            print(f"  {pop:<9} {ln.label:<9}: positions {len(mpos)} vs {len(sim.signal_pos)} "
                  f"{'same' if same else 'DIFFERENT'}  realized DD diff "
                  f"{abs(rdd - mine.rmaxdd[0]):.2e}  marked DD diff "
                  f"{abs(mdd - mine.maxdd[0]):.2e}  -> {'PASS' if ok else 'FAIL'}")
    print(f"  R2: {'PASS' if r2_ok else 'FAIL'}")

    # ── R4 part 2: truncation ────────────────────────────────────────────
    hdr("R4 TRUNCATION — outcomes after a cut scrambled; decisions up to it unchanged")
    r4_ok = True
    n_checks = 0
    for pop in POPS:
        bad = []
        for ln in LINES:
            tab = built[(ln.basis, pop)].table
            n = tab.n
            ref = ident[(pop, ln.label)]
            for cut in sorted({int(n * f) for f in (0.1, 0.25, 0.4, 0.55, 0.7, 0.85)}):
                pert = RW.walk(RB.perturbed(tab, cut), np.arange(n)[None, :], ln.walk_cfg(),
                               record=True)
                n_checks += 1
                if any([d for d in a if d[1] <= cut] != [d for d in b if d[1] <= cut]
                       for a, b in ((ref.decisions, pert.decisions),
                                    (ref.card_kept, pert.card_kept))):
                    bad.append((ln.label, cut))
        r4_ok &= not bad
        print(f"  {pop:<9}  {len(LINES)} lines: "
              f"{'all identical' if not bad else f'{len(bad)} DIFFER, e.g. {bad[:3]}'}")
    print(f"  R4 (G2-G5 above + {n_checks} truncation checks): {'PASS' if r4_ok else 'FAIL'}")

    if not (r1_ok and r2_ok and r4_ok):
        print("\nGATE FAILURE (R1, R2 or R4) — nothing further is run. Exit 1.")
        return 1

    ex = (ProcessPoolExecutor(max_workers=args.workers, initializer=_init,
                              initargs=({k: b.table for k, b in built.items()},))
          if args.workers > 1 else None)
    if ex is None:
        _init({k: b.table for k, b in built.items()})
    try:
        # ── C1 calibration, before any outcome ───────────────────────────
        tab = bp.table
        ids = tab.cand[:, :3]
        ids = ids[ids >= 0]
        ids = ids[~tab.unsizable[ids]]
        q = len(tab.signal_sessions()) / tab.n
        sizes = (tab.cand[tab.signal_sessions(), :3] >= 0).sum(axis=1)
        pools = (tab.ticker[ids].copy(), tab.k[ids].copy(), sizes[sizes > 0].copy())
        cal_Ls = tuple(L for L in Ls if readable[("PRIMARY", L)])
        t1 = time.time()
        cal = calibrate(ex, tab.n, q, pools, cal_Ls)
        print_calibration(cal, tab.n, q, len(ids), cal_Ls)
        print(f"  C1: PASS (both plants attempted)  done in {time.time() - t1:,.0f}s")
        if args.calibrate_only:
            print("\n  --calibrate-only: stopping before any outcome figure. No verdict.")
            return 0

        # ── the realized walk ────────────────────────────────────────────
        hdr("THE REALIZED WALK — net of cost, before any resample")
        print("  Card picks kept, positions opened, net dollars, marked and realized max\n"
              "  drawdown (fraction of starting capital), most open at once, ruined.")
        for pop in POPS:
            sub(pop)
            print(f"  {'line':<9} {'kept':>4} {'pos':>4} {'net $':>10} {'MTM DD':>7} "
                  f"{'real DD':>7} {'open':>4} {'ruined':>6}")
            for ln in LINES:
                r = ident[(pop, ln.label)]
                kept = len(r.card_kept) if (ln.per_ticker or ln.max_open is not None) else "—"
                tag = "" if ln.graded else "   (context)"
                print(f"  {ln.label:<9} {kept:>4} {int(r.taken[0]):4d} "
                      f"{money(float(r.dollars[0])):>10} {pct(float(r.maxdd[0])):>7} "
                      f"{pct(float(r.rmaxdd[0])):>7} {int(r.peak_open[0]):4d} "
                      f"{'yes' if r.ruined[0] else 'no':>6}{tag}")
        sub("A1, the account_sim edge test, on the graded line — printed, not in the verdict")
        for pop in POPS:
            gb = gross[("open", pop)]
            b2 = AS.simulate(gb.day_lists, st_x["open"].cfg("B2", compound=False,
                                                            **AS.UNCONSTRAINED), cache=cache)
            b = built[("open", pop)]
            pos = RB.positions(b, ident[(pop, GRADED.label)])
            sim = AS.Sim(cfg=as_cfg(st_x["open"], GRADED), taken=list(pos))
            sim.ledger = AS.Ledger(CAPITAL)
            s = AS.criteria_scores(sim, b2, st_x["open"])
            print(f"  {pop:<9} A1 {'MET' if s['A1'] else 'NOT MET'} (meanR {s['mean_R']:+.3f}, "
                  f"CI [{s['lo']:+.3f}, {s['hi']:+.3f}])")

        # ── the resample ─────────────────────────────────────────────────
        hdr("THE RESAMPLE")
        tasks = [(ln.basis, pop, L, ln, args.paths) for pop in POPS for ln in LINES
                 for L in (Ls if ln.graded else (L_primary,))]
        print(f"  {len(tasks)} tasks, each O0, O1, O2 and O3 on {args.paths} paths; "
              f"{args.workers} worker processes.")
        t1 = time.time()
        done = list(map(_task, tasks)) if ex is None else list(ex.map(_task, tasks, chunksize=1))
        out = {(pop, L, label): o for pop, L, label, o in done}
        print(f"  done in {time.time() - t1:,.0f}s")
    finally:
        if ex is not None:
            ex.shutdown()

    # ── R3, R5, R6 ───────────────────────────────────────────────────────
    hdr("R3 LEDGER / R5 OVERLAY ORDER / R6 THE CAP HELD")
    worst = max(o[ov]["ledger_err"] for o in out.values() for ov in OVERLAYS)
    negc = sum(o[ov]["neg_cash"] for o in out.values() for ov in OVERLAYS)
    r3_ok = worst <= 1e-6 and negc == 0
    print(f"  R3: worst |cash + reserved - capital - realized| ${worst:.2e}; sessions with "
          f"negative cash {negc} -> {'PASS' if r3_ok else 'FAIL'}")
    ruin_bad = sum(o["R5"]["ruin_bad"] for o in out.values())
    eq_bad = sum(o["R5"]["eq_bad"] for o in out.values())
    r5_ok = ruin_bad == 0 and eq_bad == 0
    print(f"  R5: {sum(o['R5']['paths'] for o in out.values()):,} shocked paths; equity at the "
          f"shock out of order on {eq_bad}; ruin by the shock out of order on {ruin_bad} "
          f"-> {'PASS' if r5_ok else 'FAIL'}")
    cap_of = {ln.label: ln for ln in LINES}
    over_cap = dup = 0
    for (_pop, _L, label), o in out.items():
        ln = cap_of[label]
        for ov in OVERLAYS:
            if ln.max_open is not None and o[ov]["peak_open"] > ln.max_open:
                over_cap += 1
            if ln.per_ticker:
                dup += o[ov]["dup_ticker"]
    r6_ok = over_cap == 0 and dup == 0
    print(f"  R6: walks with more open positions than their cap {over_cap}; opens on a "
          f"ticker already open {dup} -> {'PASS' if r6_ok else 'FAIL'}")
    if not (r3_ok and r5_ok and r6_ok):
        print("\nGATE FAILURE (R3, R5 or R6) — no verdict. Exit 1.")
        return 1

    # ── the tables ───────────────────────────────────────────────────────
    def row(label, o):
        z = o["O0"]
        return (f"  {label:<9} {pct(z['p_ruin']):>7} {ci_str(z['ci']):>13} "
                f"{pct(o['O1']['p_ruin']):>6} {pct(o['O2']['p_ruin']):>6} "
                f"{pct(o['O3']['p_ruin']):>6} {pct(z['dd50']):>6} {pct(z['dd95']):>6} "
                f"{pct(z['dd99']):>6} {money(z['dol50']):>9} {money(z['dol5']):>9} "
                f"{pct(o['O2']['o2_99']):>6} {z['taken50']:4.0f}")
    head = (f"  {'line':<9} {'O0 ruin':>7} {'95% CI':>13} {'O1':>6} {'O2':>6} {'O3':>6} "
            f"{'DD p50':>6} {'p95':>6} {'p99':>6} {'$ p50':>9} {'$ p5':>9} {'O2 p99':>6} "
            f"{'pos':>4}")
    hdr(f"THE GRADED LINE — {GRADED.label}")
    print("  P(ruin) with its Wilson 95% interval; marked max drawdown percentiles;\n"
          "  dollars over H realized on close (p50, p5); O2 p99 loss of equity; taken\n"
          "  positions (median).")
    for pop in POPS:
        for L in Ls:
            tag = "" if readable[(pop, L)] else "   (TOO FEW BLOCKS — printed, not read)"
            sub(f"{pop} — L = {L}{tag}")
            print(head)
            print(row(GRADED.label, out[(pop, L, GRADED.label)]))
    hdr("CONTEXT — not graded")
    print("  The same paths at the primary L. No line here is a candidate, and none may\n"
          "  be adopted on this print. A different cap, floor or stop is a new ruling.")
    for pop in POPS:
        sub(f"{pop} — L = {L_primary}")
        print(head)
        for ln in LINES:
            print(row(ln.label, out[(pop, L_primary, ln.label)]))

    # ── the bar ──────────────────────────────────────────────────────────
    hdr(f"BAR — {GRADED.label}, every readable L, both populations")
    print(f"  B1 O0 ruin <= {P_RUIN}; B2 O1 and O3 ruin <= {P_RUIN_STRESS}; B3 O0 p95 DD <= "
          f"{D95};\n  B4 O0 p99 DD <= {D99}; B5 O2 p99 loss <= {R_MAX}.")
    g_out = {(pop, L): out[(pop, L, GRADED.label)] for pop in POPS for L in Ls}
    graded = decide(g_out, readable, Ls, L_primary, cal["false_fail"], cal["false_pass"])
    flags, fails = graded["flags"], graded["fails"]
    print("  ok = the clause holds; -- = it fails.")
    print(f"  {'population':<10} {'L':>4}  " + "  ".join(CLAUSES))
    for pop in POPS:
        for L in Ls:
            if not readable[(pop, L)]:
                print(f"  {pop:<10} {L:4d}  not read")
                continue
            print(f"  {pop:<10} {L:4d}  "
                  + "  ".join("ok" if flags[(c, pop, L)] else "--" for c in CLAUSES))
    print(f"  failing clauses: {', '.join(sorted(fails)) if fails else 'none'}")

    control_v3(st_x)

    hdr("VERDICT")
    if smoke:
        print(f"  SMOKE RUN ({args.paths} paths, not {N_PATHS}) — no verdict printed.")
    else:
        v = graded["token"]
        print(f"  {GRADED.label} (${CAPITAL:,.0f}, ${BUDGET:,.0f} budget and stop, at most "
              f"{CAP} open, one per ticker): >>> {v} <<<")
        print(f"  >>> {graded['reading']} <<<")
        print("  The second line says how far the drawdown and ruin clauses (B1, B3, B4)\n"
              "  can be trusted on simulated books. Cite the two lines together.\n"
              f"  Each rate comes from {CAL_TEST_HIST} simulated histories on PRIMARY alone:\n"
              f"  {rate_interval('false-fail', cal['false_fail'])}; "
              f"{rate_interval('false-pass', cal['false_pass'])}.")
        print("  One history, resampled. It is not a statement about future markets.\n"
              "  A reading for the operator: the card and the cap are unchanged.")
    print(f"\n  run time {time.time() - t0:,.0f}s")
    return 0


def control_v3(st_x: dict) -> None:
    """The v3 composition control: realized walks only, never scored."""
    hdr("CONTROL — era v3, realized walk only (printed, never scored)")
    try:
        recs, diag = load_book(include_bs=False, era="v3")
    except SystemExit as exc:
        print(f"  era v3 refused by load_book (exit {exc.code}); no control printed.")
        return
    recs, _ = sample(recs)
    st = st_x["open"]
    episodes = AS.dense_episodes(
        (d for d, _ in P.ordered_by_day(recs, P.ladder_rank, P.ladder_eligible)),
        max_gap=st.episode_max_gap, min_dates=st.episode_min_dates)
    ep = {d for e in episodes for d in e}
    print(f"  era {diag.get('era')}  book {len(recs)} rows  {diag.get('date_range')}  "
          f"PRIMARY dates {len(ep)}")
    cache = AS.new_cache()
    for pop, dates in (("PRIMARY", ep), ("SECONDARY", {r["date"] for r in recs})):
        if not dates:
            continue
        pr = [r for r in recs if r["date"] in dates]
        tabs = {basis: build(pr, st_x[basis], cache) for basis in ("open", "tight")}
        sub(f"v3 — {pop}")
        for ln in LINES:
            r = identity(tabs[ln.basis], ln)
            print(f"  {ln.label:<9} pos {int(r.taken[0]):4d}  net "
                  f"{money(float(r.dollars[0])):>9}  MTM DD {pct(float(r.maxdd[0]))}  "
                  f"real DD {pct(float(r.rmaxdd[0]))}  ruined "
                  f"{'yes' if r.ruined[0] else 'no'}")


if __name__ == "__main__":
    sys.exit(main())
