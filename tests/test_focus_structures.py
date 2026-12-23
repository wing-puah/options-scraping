"""focus_structures — synthetic prices only; no real-quote figure."""
from __future__ import annotations

import math
from datetime import date, timedelta

import numpy as np
import pytest

from scripts.backtest.legs import Leg
from scripts.backtest_study.f3_structure import focus_structures as F

D0 = date(2024, 1, 2)


def sessions(n, start=D0):
    out, d = [], start
    while len(out) < n:
        if d.weekday() < 5:
            out.append(d)
        d += timedelta(days=1)
    return out


def shares(closes, start=D0, div=None):
    c = np.asarray(closes, float)
    return F.Shares(sessions(len(c), start), c, c.copy(), div or {})


class Chain:
    """`{(opt, strike, expiry): {day: row}}`"""

    def __init__(self, rows):
        self.rows = rows

    def cached(self, tk, e, k, o):
        return (o, k, e) in self.rows

    def history(self, lg):
        det = self.rows.get((lg.opt_type, lg.strike, lg.expiration), {})
        return [(d, 1.0) for d in sorted(det)], det


def q(mid, delta, half=0.05, und=100.0):
    return {"Bid": str(mid - half), "Ask": str(mid + half), "Delta": str(delta),
            "Price~": str(und)}


def flat_rate(r, n=400):
    return shares([r * 100] * n, date(2023, 6, 1))


# ── strikes ──────────────────────────────────────────────────────────────────

@pytest.mark.parametrize("opt", ["Call", "Put"])
@pytest.mark.parametrize("delta", [0.10, 0.25, 0.50, 0.75])
def test_strike_at_inverts_the_model_delta(opt, delta):
    s, sig, t = 200.0, 0.4, 65 / 365
    k = F.strike_at(s, sig, t, delta, opt)
    bump = 0.01
    got = (F.model_price(s + bump, k, sig, t, opt) - F.model_price(s - bump, k, sig, t, opt)
           ) / (2 * bump)
    assert abs(got) == pytest.approx(delta, abs=1e-3)


@pytest.mark.parametrize("arm", F.ARMS)
@pytest.mark.parametrize("spot,sig", [(100, 0.35), (185, 0.12), (450, 0.45), (140, 0.6)])
def test_shapes_and_budgets(arm, spot, sig):
    fill, near, far = date(2024, 3, 5), date(2024, 5, 17), date(2025, 1, 17)
    t = (near - fill).days / 365
    legs = F.target_legs(arm, spot, sig, fill, near, far)
    assert all(k % 5 == 0 for _o, _e, k, _q in legs)
    assert F.ordered(arm, [Leg(qn, "X", e, k, o) for o, e, k, qn in legs])
    debit = sum(qn * F.model_price(spot, k, sig, t, o) for o, _e, k, qn in legs)
    if arm in "ADEF":
        assert 0 < debit <= F.BUDGET + 1e-9
    if arm == "B":
        assert legs[0][2] - legs[1][2] == F.B_WIDTH and debit < 0


def test_strikes_ignore_prices_after_the_signal():
    rng = np.random.default_rng(1)
    c = 100 * np.exp(np.cumsum(rng.normal(0, 0.02, 120)))
    a, b = shares(c), shares(np.concatenate([c[:90], c[90:] * 3]))
    d = a.dates[89]
    assert a.rv(d) == b.rv(d) and a.above(d) == b.above(d)
    ch = Chain({})
    ta, tb = (F.select(ch, set(), s, "A", "X", d, a.dates[90], 65, None) for s in (a, b))
    assert ta.fetch == tb.fetch and ta.status == "await"


def test_expiry_after_the_cut_is_dropped():
    s = shares(np.linspace(100, 120, 120) + np.sin(np.arange(120)))
    d = s.dates[100]
    assert F.select(Chain({}), set(), s, "A", "X", d, s.dates[101], 65,
                    d + timedelta(days=30)).reason == "ends_after_cut"


# ── marks ────────────────────────────────────────────────────────────────────

def test_marks():
    assert F.day_mark(q(2.0, 0.5)) == pytest.approx(2.0)
    assert F.day_mark({"Bid": "0", "Ask": "0.10"}) == pytest.approx(0.05)
    assert F.day_mark({"Bid": "0", "Ask": "4"}) is None
    assert F.day_mark({"Bid": "8", "Ask": "19.6", "Latest": "10"}) is None
    assert F.quote_mid({"Bid": "0", "Ask": "0.10"}) is None
    assert F.row_delta({"Delta": "0"}, "Call") is None
    assert F.row_delta({"Delta": "-0.3"}, "Call") is None


# ── hedged P&L ───────────────────────────────────────────────────────────────

EXP = date(2024, 5, 17)


def one_trade(sh, rows, legs, arm="A"):
    fill = sh.dates[1]
    last = sh.dates[max(i for i, d in enumerate(sh.dates) if d < EXP)]
    return F.Trade(arm, "X", sh.dates[0], fill, 65, legs=tuple(legs), last=last)


def test_a_position_that_is_shares_has_no_hedged_pnl_before_commission():
    """A spread that moves exactly 0.4 for each $1 of stock, financed: hedged
    P&L is commission only, whichever way the stock goes."""
    for drift in (0.15, -0.15):
        c = 100 + drift * np.arange(110)
        sh = shares(c)
        rows = {("Call", 100.0, EXP): {}, ("Call", 110.0, EXP): {}}
        for d, s in zip(sh.dates, c):
            rows[("Call", 100.0, EXP)][d] = q(20 + 0.6 * (s - 100), 0.6)
            rows[("Call", 110.0, EXP)][d] = q(10 + 0.2 * (s - 100), 0.2)
        legs = [Leg(1, "X", EXP, 100.0, "Call"), Leg(-1, "X", EXP, 110.0, "Call")]
        p = F.price_trade(Chain(rows), sh, flat_rate(0.0), one_trade(sh, rows, legs))
        assert p.hedged * 1000 == pytest.approx(-2 * 2 * 0.65, abs=1e-6)
        assert math.copysign(1, p.raw + 0.0026) == math.copysign(1, drift)
        # the matched shares cost money to hold: charging that helps the option
        p5 = F.price_trade(Chain(rows), sh, flat_rate(0.05), one_trade(sh, rows, legs))
        assert p5.hedged > p.hedged


def test_dividend_is_paid_to_the_matched_shares():
    c = np.full(110, 100.0)
    ds = sessions(110)
    rows = {("Call", 100.0, EXP): {d: q(20, 0.6) for d in ds},
            ("Call", 110.0, EXP): {d: q(10, 0.2) for d in ds}}
    legs = [Leg(1, "X", EXP, 100.0, "Call"), Leg(-1, "X", EXP, 110.0, "Call")]
    a, b = shares(c), shares(c, div={ds[5]: 0.5})
    pa, pb = (F.price_trade(Chain(rows), s, flat_rate(0.0), one_trade(s, rows, legs))
              for s in (a, b))
    assert (pa.hedged - pb.hedged) * 1000 == pytest.approx(40 * 0.5)


def test_dollar_stop_fires_and_missing_quotes_never_exit():
    c = np.full(110, 100.0)
    ds = sessions(110)
    lo = {d: q(80 if i < 10 else 60, 0.9, 0.5) for i, d in enumerate(ds)}
    hi = {d: q(1, 0.1) for d in ds}
    lo[ds[10]] = {"Bid": "0", "Ask": "60", "Delta": "0.9"}      # junk: no exit here
    rows = {("Call", 100.0, EXP): lo, ("Call", 110.0, EXP): hi}
    legs = [Leg(1, "X", EXP, 100.0, "Call"), Leg(-1, "X", EXP, 110.0, "Call")]
    sh = shares(c)
    p = F.price_trade(Chain(rows), sh, flat_rate(0.0), one_trade(sh, rows, legs, "C"))
    assert p.reason == "dollar_stop" and p.exit_day == ds[11]


def test_entry_refusals():
    ds = sessions(110)
    sh = shares(np.full(110, 100.0))
    legs = [Leg(1, "X", EXP, 100.0, "Call"), Leg(-1, "X", EXP, 110.0, "Call")]
    good = {d: q(20, 0.6) for d in ds}

    def go(short):
        rows = {("Call", 100.0, EXP): good, ("Call", 110.0, EXP): short}
        return F.price_trade(Chain(rows), sh, flat_rate(0.0), one_trade(sh, rows, legs))
    assert go({ds[5]: q(10, 0.2)}) == "no_entry_quote"
    assert go({d: q(25, 0.2) for d in ds}) == "non_monotonic"
    assert go({d: q(10, 0) for d in ds}) == "no_delta"


# ── the book ─────────────────────────────────────────────────────────────────

def test_outcomes_are_closed_while_a_trade_awaits():
    rng = np.random.default_rng(2)
    sh = shares(100 * np.exp(np.cumsum(rng.normal(0, 0.02, 300))))
    b = F.Book(Chain({}), set(), {t: sh for t in F.TICKERS}, flat_rate(0.05), F.CUT)
    trs = b.trades()
    assert any(t.status == "await" for t in trs)
    with pytest.raises(F.AwaitingScrape):
        b.price(trs[0])
    with pytest.raises(F.AwaitingScrape):
        b.open_outcomes()
    assert not [t for t in trs if t.ticker == "NVDA" and t.signal < date(2024, 6, 10)]


def test_nothing_after_the_cut_is_readable():
    ds = sessions(30, date(2026, 9, 10))
    ch = F.CutChain(Chain({("Call", 100.0, EXP): {d: q(1, .5) for d in ds}}), F.CUT)
    series, det = ch.history(Leg(1, "X", EXP, 100.0, "Call"))
    assert max(det) <= F.CUT and max(d for d, _ in series) <= F.CUT
    sh = shares(np.ones(30), date(2026, 9, 10))
    b = F.Book(Chain({}), set(), {t: sh for t in F.TICKERS}, sh, F.CUT)
    assert all(s.dates[-1] <= F.CUT for s in b.sh.values())


def test_reselect_sees_only_the_past_and_counts_a_moved_strike(monkeypatch):
    sh = shares(np.ones(200), date(2024, 1, 2))
    b = F.Book(Chain({}), set(), {t: sh for t in F.TICKERS}, sh, F.CUT)
    legs = (Leg(1, "SMH", EXP, 100.0, "Call"),)
    tr = F.Trade("A", "SMH", sh.dates[100], sh.dates[101], 65, legs=legs)
    seen = {}

    def fake(chain, _ev, s, *_a):
        seen["share"], seen["chain"] = s.dates[-1], chain.end
        return F.Trade("A", "SMH", tr.signal, tr.fill, 65, legs=seen["legs"])

    monkeypatch.setattr(F, "select", fake)
    seen["legs"] = legs
    assert F.reselect(b, [tr]) == (1, 0)
    assert (seen["share"], seen["chain"]) == (tr.signal, tr.fill)
    seen["legs"] = (Leg(1, "SMH", EXP, 105.0, "Call"),)
    assert F.reselect(b, [tr]) == (1, 1)


# ── the test and the verdicts ────────────────────────────────────────────────

def test_t_test_is_calibrated_and_sees_a_planted_effect():
    fp, pw = F.calibrate(140, F.WEEK_BLOCK, paths=4000)
    assert fp <= F.GC_MAX and pw >= F.GC_POWER


def test_short_last_block_joins_the_one_before():
    assert F.block_sums(np.ones(10), 4).tolist() == [4, 6]
    assert F.t_test(np.arange(10.0), 4).total == 45


def test_mde_is_stated_at_the_first_holm_step():
    t = F.Test(0, 1.0, 1, 1, 34)
    assert 3.5 < t.mde(6) < 3.9 and 2.8 < t.mde(1) < 3.0


def test_holm_is_monotone():
    assert F.holm({"a": 0.01, "b": 0.04, "c": 0.03}) == pytest.approx(
        {"a": 0.03, "c": 0.06, "b": 0.06})


def fake(arm, tk, day, hedged, raw):
    tr = F.Trade(arm, tk, day, day + timedelta(days=1), 65)
    return F.Priced(tr, 1.0, day + timedelta(days=20), "x", raw, hedged,
                    [(day + timedelta(days=1), hedged * 1000)], 0, 0, 100, 1, (0.5,), 0.0)


def test_verdict_words():
    days = [date(2024, 1, 8) + timedelta(days=7 * i) for i in range(100)]
    good = [fake("A", tk, d, 0.1, 0.1) for d in days for tk in F.TICKERS]
    pos, neg = F.Test(50, 5, 0.001, 10, 30), F.Test(-50, 5, 0.001, 10, 30)
    assert F.word_structure(good, pos, 0.001, list)[0] == "CANDIDATE"
    assert F.word_structure(good, pos, 0.001, lambda: ["x"])[0].startswith("BEATS-SHARES")
    assert F.word_structure(good, neg, 0.001, list)[0] == "CONTRARY"
    assert F.word_structure(good, F.Test(5, 5, 0.3, 10, 30), 0.3, list)[0] == "NULL"
    assert F.word_structure(good, F.Test(5, 50, 0.9, 99, 30), 0.9, list)[0] == "UNDERPOWERED"
    assert F.word_structure(good[:50], pos, 0.001, list)[0] == "UNDERPOWERED"


def test_each_clause_can_fail():
    days = [date(2024, 1, 8) + timedelta(days=7 * i) for i in range(140)]
    rng = np.random.default_rng(5)

    def bad(ps, pbo=0.1, skew=True, wret=None):
        axis = F.week_axis({"A": ps})
        w = rng.normal(0, 0.03, (len(axis), 5)) if wret is None else wret
        return F.failed_clauses(ps, pbo, axis, w, skew)

    def make(arm, h, raw=0.1):
        return [fake(arm, tk, d, h(tk, d), raw) for d in days for tk in F.TICKERS]
    ok = make("A", lambda tk, d: 0.1)
    assert bad(ok) == []
    assert bad(ok, pbo=0.6) == ["PBO 0.600"]
    assert bad(make("D", lambda tk, d: 0.1, -0.1)) == ["raw mean R not above zero"]
    assert "fails without NVDA" in bad(make("A", lambda tk, d: 0.9 if tk == "NVDA" else -0.1))
    spring = make("A", lambda tk, d: 2.0 if date(2025, 3, 1) <= d <= date(2025, 4, 25) else -0.02)
    assert "fails without 2025-03" in bad(spring)
    assert bad(make("B", lambda tk, d: 0.1), skew=False) == ["GC-SKEW"]
    w = np.tile(np.linspace(0.01, 0.05, 140)[:, None], (1, 5))
    lev = [fake("A", tk, d, 3 * w[i, 0] - 0.02, 0.1) for i, d in enumerate(days)
           for tk in F.TICKERS]
    assert bad(lev, wret=w) == ["fails after removing leftover direction"]


def test_the_hedge_uses_the_delta_known_before_the_move():
    """Delta jumps on one day only; the hedge must act on the next move, not that day's."""
    ds = sessions(110)
    c = np.full(110, 100.0)
    c[5:] = 110.0                                   # the only move, from day 4 to day 5
    for jump, expect in ((5, 0.4), (4, 0.7)):
        lo = {d: q(20, 0.9 if i >= jump else 0.6) for i, d in enumerate(ds)}
        rows = {("Call", 100.0, EXP): lo, ("Call", 110.0, EXP): {d: q(10, 0.2) for d in ds}}
        legs = [Leg(1, "X", EXP, 100.0, "Call"), Leg(-1, "X", EXP, 110.0, "Call")]
        sh = shares(c)
        p = F.price_trade(Chain(rows), sh, flat_rate(0.0), one_trade(sh, rows, legs))
        assert p.hedged * 1000 == pytest.approx(-expect * 100 * 10 - 2.6)


def test_weekly_sums_add_up_to_theta():
    ps = [fake("A", "GLD", date(2024, 1, 8) + timedelta(days=7 * i), 0.1 * i, 0) for i in range(9)]
    axis = F.week_axis({"A": ps})
    assert F.weekly_sums(ps, axis).sum() == pytest.approx(F.theta(ps) * len(ps))


def test_direction_uses_the_prior_close_and_a_constant_position_scores_zero():
    n = 400
    up = shares(np.linspace(100, 200, n), date(2001, 1, 1))
    rows = F.direction_daily(up, flat_rate(0.0))
    assert {r[1] for r in rows} == {1} and all(r[2] == 0 for r in rows)
    c = np.linspace(100, 200, n)
    c[-1] = 10.0
    last = F.direction_daily(shares(c, date(2001, 1, 1)), flat_rate(0.0))[-1]
    assert last[1] == 1 and last[3] < -0.9
