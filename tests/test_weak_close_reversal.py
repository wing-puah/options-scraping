"""weak_close_reversal: the signal, the clocks, the equal-weight statistic, the
joint block bootstrap, the gates, the scrambled nulls, the verdict table, the
refresh merge and the forward read, on SYNTHETIC bars only. Nothing here reads
backtests/ or the network. A test numbered M1..M14 names in its docstring the
one-step code change it must fail under (the registration's mutation table)."""
from __future__ import annotations

import hashlib
import math
import sys
from dataclasses import replace
from datetime import date, datetime, timedelta
from types import SimpleNamespace

import numpy as np
import pytest

from scripts.backtest_study.f1_selection.signal import weak_close_reversal as W
from scripts.study_map import summary


def weekdays(start: str, end: str) -> list[str]:
    d, e, out = date.fromisoformat(start), date.fromisoformat(end), []
    while d <= e:
        if d.weekday() < 5:
            out.append(d.isoformat())
        d += timedelta(days=1)
    return out


def bars(dates, ret, ibs, start=100.0, factor=1.0):
    """(date, o, h, l, c, adj) rows whose close-to-close return is `ret` and whose
    range position is `ibs`. `factor` scales the adjusted close."""
    c = start * np.cumprod(1 + np.asarray(ret, dtype=float))
    rng = 0.01 * c
    lo = c - np.asarray(ibs, dtype=float) * rng
    return [(d, float(x + 0.4 * r), float(x + r), float(x), float(k), float(k * factor))
            for d, x, r, k in zip(dates, lo, rng, c)]


def panel_of(dates, ret, ibs) -> W.Panel:
    """ret, ibs: (T, N)."""
    names = tuple(f"E{j}" for j in range(ret.shape[1]))
    return W.build_panel({n: bars(dates, ret[:, j], ibs[:, j]) for j, n in enumerate(names)}, names)


def random_panel(n=400, k=3, seed=0, start="2018-01-01") -> W.Panel:
    rng = np.random.default_rng(seed)
    dates = weekdays(start, "2030-12-31")[:n]
    return panel_of(dates, rng.normal(0, 0.01, (n, k)), rng.uniform(0.01, 0.99, (n, k)))


def events(p: W.Panel):
    el = W.eligible(p.ibs, p.r)
    return W.flags(p.ibs) & el, el


# ── M1-M4: signal, boundary, cost ───────────────────────────────────────────

def test_m1_flag_at_s_is_paired_with_the_return_from_s_to_the_next_close():
    """Guards: the signal shifted one session, to R(s+1 -> s+2) or to the same-session return."""
    dates = weekdays("2020-01-01", "2020-03-31")
    ret = np.zeros(len(dates))
    ret[10], ret[11], ret[12] = 0.01, 0.05, -0.03
    ibs = np.full(len(dates), 0.5)
    ibs[10] = 0.1                                      # the only event
    p = panel_of(dates, ret[:, None], ibs[:, None])
    assert p.r[10, 0] == pytest.approx(0.05)
    assert p.ends[10] == dates[11]
    n_other = len(dates) - 2                           # the last session has no return
    want = 0.05 - W.COST - (0.01 - 0.03) / n_other
    ev, el = events(p)
    assert W.delta(p.r, ev, el) == pytest.approx(want, abs=1e-12)


def test_m2_ibs_reads_the_raw_close():
    """Guards: IBS built from the adjusted close with raw high and low."""
    dates = weekdays("2020-01-01", "2020-02-28")
    ibs = np.linspace(0.05, 0.95, len(dates))
    rows = {"E": bars(dates, np.zeros(len(dates)), ibs, factor=0.997)}
    p = W.build_panel(rows, ("E",))
    np.testing.assert_allclose(p.ibs[:, 0], ibs, atol=1e-9)


def test_m3_the_threshold_is_at_or_below_a_fifth():
    """Guards: `<= 0.20` swapped for `< 0.20`, or for `>= 0.80`."""
    ibs = W.session_ibs(np.full(5, 10.0), np.zeros(5), np.array([2.0, 2.001, 8.0, 10.0, 0.0]))
    assert W.flags(ibs).tolist() == [True, False, False, False, True]
    assert not W.flags(np.array([np.nan]))[0]
    # The printed-only 0.10 line is strict.
    assert W.flags(np.array([0.10, 0.09]), 0.10, strict=True).tolist() == [False, True]


def test_m3_strictly_below_the_threshold_would_drop_the_tolerance_edge(monkeypatch):
    """Guards: `<=` swapped for `<` with no tolerance in play."""
    monkeypatch.setattr(W, "TIE_TOL", 0.0)
    assert W.flags(np.array([0.20]))[0]


def test_m3_a_rounded_tie_is_an_event():
    """Guards: the 1e-5 tolerance dropped. 0.36 / 1.80 in cents, stored as 0.2000017."""
    assert W.flags(np.array([0.2000017, 0.20002])).tolist() == [True, False]


def test_m4_cost_is_four_bps_on_event_sessions_only():
    """Guards: cost charged on one side only (2 bps), or on non-event sessions too (0 bps net)."""
    r = np.full((20, 2), 0.001)
    ev = np.zeros((20, 2), dtype=bool)
    ev[[3, 4, 9]] = True                               # consecutive events each pay
    el = np.ones((20, 2), dtype=bool)
    assert W.delta(r, ev, el) == pytest.approx(-0.0004, abs=1e-15)
    s = W.daily_sums(r, ev, el).sum(axis=0)
    assert s[0, 0] == pytest.approx(3 * (0.001 - 0.0004)) and s[2, 0] == pytest.approx(17 * 0.001)


# ── M5-M6: equal weight, joint blocks ───────────────────────────────────────

def test_m5_delta_is_the_equal_weight_mean_of_per_etf_deltas():
    """Guards: ETFs pooled by raw returns. No ETF has any effect here, but the
    high-return ETF has most of the events, so a pool prints a false gain."""
    t = 100
    r = np.column_stack([np.full(t, 0.01), np.full(t, 0.0)])
    ev = np.zeros((t, 2), dtype=bool)
    ev[:60, 0] = True
    ev[:5, 1] = True
    el = np.ones((t, 2), dtype=bool)
    assert W.delta(r, ev, el, cost=0.0) == pytest.approx(0.0, abs=1e-12)
    assert r[ev].mean() - r[el & ~ev].mean() > 0.005
    r[ev[:, 1], 1] += 0.002                            # ETF 2 alone gains 20 bps
    assert W.delta(r, ev, el, cost=0.0) == pytest.approx(0.001, abs=1e-12)


def test_m6_blocks_are_five_sessions_drawn_jointly(monkeypatch):
    """Guards: sessions resampled per ETF independently, or blocks of 1 in place of 5."""
    monkeypatch.setattr(W, "BOOT_N", 2000)
    assert W.block_starts(12).tolist() == [0, 5, 10]       # the partial block is kept
    rng = np.random.default_rng(3)
    n = 1000
    shock = np.repeat(rng.normal(0, 0.01, n // 5), 5)      # constant inside a block
    flag = np.repeat(rng.random(n // 5) < 0.3, 5)
    one_r, one_f = shock[:, None], flag[:, None]
    el1 = np.ones((n, 1), dtype=bool)
    single = W.measure(one_r, one_f, el1).res
    # Three copies of one ETF carry no new information: a joint resample gives the same interval.
    triple = W.measure(np.repeat(one_r, 3, 1), np.repeat(one_f, 3, 1), np.repeat(el1, 3, 1)).res
    assert triple.lo == pytest.approx(single.lo) and triple.hi == pytest.approx(single.hi)
    assert single.cycles == n // 5
    ones = W.measure(one_r, one_f, el1, block=1).res
    assert (single.hi - single.lo) > 1.7 * (ones.hi - ones.lo)   # about sqrt(5) wider


def test_bootstrap_matches_an_explicit_resample():
    p = random_panel(100, 2, seed=5)
    ev, el = events(p)
    day = W.daily_sums(p.r, ev, el)
    blocks = W.group_sums(day, W.block_starts(100))
    w = W.draw_weights(np.random.default_rng(2), len(blocks), 50)
    assert np.all(w.sum(axis=1) == len(blocks))        # as many blocks as the population has
    idx = np.repeat(np.arange(len(blocks)), w[0].astype(int))
    rows = np.concatenate([np.arange(5 * i, 5 * i + 5) for i in idx])
    want = W.etf_deltas(day[rows].sum(axis=0))
    np.testing.assert_allclose(W.boot_etf_deltas(blocks, w)[0], want)


def test_unusable_draws_are_dropped_and_above_one_percent_kill_the_interval():
    d = np.ones(1000)
    d[:10] = np.nan
    assert len(W.usable(d)) == 990
    d[10] = np.nan
    assert np.isnan(W.usable(d)).all()
    # One ETF with a single event is missing from about 37% of draws.
    n = 200
    r = np.random.default_rng(0).normal(0, 0.01, (n, 2))
    ev = np.zeros((n, 2), dtype=bool)
    ev[::4, 0], ev[7, 1] = True, True
    out = W.measure(r, ev, np.ones((n, 2), dtype=bool), draws=500)
    assert 100 < out.dropped < 260 and not out.res.finite and out.etf[0].finite


# ── M7: populations ─────────────────────────────────────────────────────────

def test_m7_populations_split_by_signal_date():
    """Guards: a population split by return date. The 2013-05-10 signal returns on
    2013-05-13 and the 2026-12-22 signal on 2026-12-23."""
    dates = weekdays("2013-05-06", "2013-05-17") + weekdays("2026-12-17", "2026-12-28")
    p = panel_of(dates, np.zeros((len(dates), 1)), np.full((len(dates), 1), 0.5))
    pops = {k: W.population(p, k).dates.tolist() for k in W.POP_RANGES}
    assert pops["PRIOR"][-1] == "2013-05-10"
    assert pops["GRADED"][0] == "2013-05-13" and pops["GRADED"][-1] == "2026-12-22"
    assert pops["FORWARD"][0] == "2026-12-23"
    assert sum(map(len, pops.values())) == len(dates)
    assert W.population(p, "GRADED").ends[-1] == "2026-12-23"


def test_longer_holds_end_by_the_last_graded_close():
    dates = weekdays("2026-12-01", "2026-12-31")
    p = panel_of(dates, np.full((len(dates), 1), 0.01), np.full((len(dates), 1), 0.5))
    last2 = dates[np.flatnonzero(np.isfinite(p.r2[:, 0]))[-1]]
    last3 = dates[np.flatnonzero(np.isfinite(p.r3[:, 0]))[-1]]
    assert (last2, last3) == ("2026-12-21", "2026-12-18")
    assert p.r2[0, 0] == pytest.approx(1.01 ** 2 - 1)


# ── M8: GL and GR ───────────────────────────────────────────────────────────

def _year_world(gain_by_year: dict[str, float]):
    dates = np.array(weekdays("2019-01-01", "2023-12-31"))
    n = len(dates)
    ev = np.zeros((n, 1), dtype=bool)
    ev[::5] = True
    gain = np.array([gain_by_year.get(d[:4], 0.0) for d in dates])
    r = np.where(ev, gain[:, None] + W.COST, 0.0)
    return dates, W.daily_sums(r, ev, np.ones((n, 1), dtype=bool))


def test_m8_gl_fails_when_one_left_out_year_flips_the_sign():
    """Guards: GL passing when a single year carries the result."""
    dates, day = _year_world({"2019": -0.001, "2020": 0.05, "2021": -0.001, "2022": -0.001,
                              "2023": -0.001})
    years, starts = W.year_starts(dates)
    assert years == ["2019", "2020", "2021", "2022", "2023"]
    est = W.leave_year_out(day, starts)
    assert W.equal_weight(W.etf_deltas(day.sum(axis=0))) > 0
    assert [y for y, v in zip(years, est) if v <= 0] == ["2020"]
    assert not W.gl_pass(est)
    _, good = _year_world(dict.fromkeys(years, 0.01))
    assert W.gl_pass(W.leave_year_out(good, starts))
    assert not W.gl_pass(np.array([0.1, np.nan]))


def test_m8_gr_reads_2022_on_only():
    """Guards: GR reading the full window in place of 2022 on."""
    dates, day = _year_world({"2019": 0.05, "2020": 0.05, "2021": 0.05, "2022": -0.001, "2023": -0.001})
    assert W.equal_weight(W.etf_deltas(day.sum(axis=0))) > 0
    assert W.recent_delta(day, dates) == pytest.approx(-0.001)


# ── M9: placebo ─────────────────────────────────────────────────────────────

def test_m9_placebo_drops_moved_flags_that_are_events_or_ineligible():
    """Guards: the placebo keeping a moved flag that is itself an event."""
    ev = np.zeros((40, 1), dtype=bool)
    ev[[3, 10, 20, 38]] = True                         # 3 + 7 = 10 is an event; 38 + 7 runs off
    el = np.ones((40, 1), dtype=bool)
    el[27] = False                                     # 20 + 7
    pev, pel = W.placebo_sets(ev, el)
    assert np.flatnonzero(pev[:, 0]).tolist() == [17]
    assert not (pel & ev).any() and not pel[27, 0]


def test_placebo_does_not_move_with_the_real_effect():
    p = random_panel(seed=4)
    ev, el = events(p)
    pev, pel = W.placebo_sets(ev, el)
    assert W.delta(p.r, pev, pel) == pytest.approx(W.delta(W.plant(p.r, ev, 0.05), pev, pel))
    assert W.gp_pass(0.0) and W.gp_pass(-1.0) and not W.gp_pass(1e-9) and not W.gp_pass(math.nan)


# ── M10: the verdict table and the banner word ──────────────────────────────

REF = W.REF_NET


@pytest.mark.parametrize("lo,hi,cal,gl,gp,gr,want", [
    (0.001, 0.003, False, 1, 1, 1, "UNDERPOWERED"),
    (-0.003, -0.001, False, 1, 1, 1, "UNDERPOWERED"),
    (math.nan, 0.003, True, 1, 1, 1, "UNDERPOWERED"),
    (-0.003, -0.001, True, 0, 0, 0, "REVERSED"),
    (0.0005, 0.003, True, 1, 1, 1, "CANDIDATE"),
    (0.0005, REF / 2, True, 1, 1, 1, "CANDIDATE"),
    (0.0005, 0.003, True, 1, 1, 0, "DECAYED"),
    (0.0005, REF / 2, True, 1, 1, 0, "DECAYED"),       # never NULL while lo > 0
    (0.0005, 0.003, True, 0, 1, 1, "FRAGILE"),
    (0.0005, 0.003, True, 1, 0, 0, "FRAGILE"),
    (-0.001, REF / 2, True, 1, 1, 1, "NULL"),
    (0.0, REF / 2, True, 1, 1, 1, "NULL"),
    (-0.001, REF, True, 1, 1, 1, "UNDERPOWERED"),
])
def test_m10_verdict_table_first_match(lo, hi, cal, gl, gp, gr, want):
    """Guards: the table read out of order (GR failing alone must print DECAYED)."""
    assert W.verdict(lo, hi, cal, bool(gl), bool(gp), bool(gr)) == want


def _nulls(fpr=0.02, power=0.99):
    return {k: W.NullRead(fpr, fpr, power, 0.5, 0.001, 0.5) for k in "AB"}


def _pop_read(lo=0.0005, hi=0.003, vol_lo=0.1):
    def res(a, b):
        return W.CD.Result((a + b) / 2, a, b, 0.0, 10, 10, 10)
    return W.PopRead(W.Read(res(lo, hi), []), 0.0, ["2020"], np.array([0.001]), 0.001,
                     res(-0.1, 0.1), res(vol_lo, 1.0))


@pytest.mark.parametrize("read,nulls,want", [
    ({}, _nulls(), "CANDIDATE"),
    ({"vol_lo": 0.0}, _nulls(), "CANDIDATE (RISK PREMIUM)"),
    ({"vol_lo": -0.1}, _nulls(), "CANDIDATE (RISK PREMIUM)"),
    ({}, _nulls(fpr=0.04), "UNDERPOWERED (GC)"),
    ({}, _nulls(fpr=0.04, power=0.5), "UNDERPOWERED (GC)"),
    ({}, _nulls(power=0.79), "UNDERPOWERED (GPW)"),
    ({"lo": math.nan}, _nulls(), "UNDERPOWERED (INTERVAL)"),
    ({"lo": -0.001}, _nulls(), "UNDERPOWERED"),         # row 7 names no cause
    ({"lo": -0.001, "hi": 0.001, "vol_lo": -1.0}, _nulls(), "NULL"),
])
def test_banner_word_names_the_cause_and_the_risk_premium(read, nulls, want):
    assert W.banner_word(_pop_read(**read), nulls) == want


# ── M11-M12: the nulls, the planted effect, GC and GPW ──────────────────────

def test_m11_no_null_ever_pairs_a_flag_with_its_own_return(monkeypatch):
    """Guards: null A (or B) run at offset zero, the real pairing."""
    n = 50
    rng = np.random.default_rng(0)
    ks = [W.draw_offset(rng, n) for _ in range(2000)]
    assert min(ks) == W.OFFSET_MIN and max(ks) == n - W.OFFSET_MIN
    p = random_panel(60, 1)
    f = W.flags(p.ibs)
    for k in (22, 30):
        r, ev, el = W.null_a(p, k)
        assert r is p.r
        for s in range(59):
            assert ev[s, 0] == (f[(s - k) % 60, 0] and el[s, 0])
    seen = []
    for name in ("null_a", "null_b"):
        real = getattr(W, name)
        monkeypatch.setattr(W, name, lambda q, k, real=real: (seen.append(k), real(q, k))[1])
    W.simulate(random_panel(300, start="2021-06-01"), 20, 100)
    assert len(seen) == 40 and all(W.OFFSET_MIN <= k <= 300 - W.OFFSET_MIN for k in seen)


def test_null_b_takes_the_standardized_return_of_another_date():
    p = random_panel(200, 2, seed=8)
    k = 40
    r, ev, el = W.null_b(p, k)
    z = p.r / p.sigma
    s = 120
    zs = np.array([[z[(i - k) % 200, j] for j in range(2)] for i in range(200)])
    want = p.sigma[s] * (zs[s] - np.array([zs[el[:, j], j].mean() for j in range(2)]))
    np.testing.assert_allclose(r[s], want)
    np.testing.assert_array_equal(ev, W.flags(p.ibs) & el)
    assert not el[W.RV - 1].any() and el[100].all()


def test_m12_the_planted_effect_lands_on_event_sessions_only():
    """Guards: the planted effect added to non-event sessions (Delta would not move)."""
    p = random_panel(500, 3, seed=2, start="2021-01-01")
    ev, el = events(p)
    _, ys = W.year_starts(p.dates)
    w = W.draw_weights(np.random.default_rng(0), 100, 200)
    a = W.sim_read(W.plant(p.r, ev, 0.0), ev, el, p.dates, ys, w)
    b = W.sim_read(W.plant(p.r, ev, REF), ev, el, p.dates, ys, w)
    for f in ("lo", "hi", "gl_min", "recent"):
        assert getattr(b, f) - getattr(a, f) == pytest.approx(REF, abs=1e-12)
    np.testing.assert_array_equal(W.plant(p.r, ev, REF)[el & ~ev], p.r[el & ~ev])


def test_sims_charge_no_cost():
    """Guards: COST charged inside the sims. The no-effect world has net effect zero."""
    p = random_panel(500, 3, seed=2, start="2021-01-01")
    ev, el = events(p)
    _, ys = W.year_starts(p.dates)
    flat = np.where(el, 0.001, np.nan)                 # no event differs from any other session
    w = W.draw_weights(np.random.default_rng(0), 100, 50)
    s = W.sim_read(W.plant(flat, ev, 0.0), ev, el, p.dates, ys, w)
    for v in (s.lo, s.hi, s.gl_min, s.recent):
        assert v == pytest.approx(0.0, abs=1e-12)
    s = W.sim_read(W.plant(flat, ev, REF), ev, el, p.dates, ys, w)
    assert s.lo == pytest.approx(REF, abs=1e-12) and s.recent == pytest.approx(REF, abs=1e-12)


def test_gc_counts_the_lower_bound_before_gl_and_gr(monkeypatch):
    """Guards: the false-positive rate read after GL and GR, which hides a narrow interval."""
    monkeypatch.setattr(W, "sim_read", lambda *a: W.SimRead(0.001, 0.002, -1.0, -1.0))
    out = W.simulate(random_panel(300, start="2021-06-01"), 3, 10)
    assert all(x.fpr == 1.0 and x.fpr_gated == 0.0 and x.power == 0.0 for x in out.values())


def test_simulation_is_sized_and_sees_a_large_effect(monkeypatch):
    monkeypatch.setattr(W, "REF_NET", 0.01)
    out = W.simulate(random_panel(1300, 3, seed=6), 100, 200)
    for x in out.values():
        assert x.fpr_gated <= x.fpr <= 0.08 and x.power > 0.95 and x.power >= x.power_half
        assert 0 < x.mde < 0.01 and 0.3 < x.years_up < 0.7


@pytest.mark.parametrize("fpr,power,gc,gpw", [
    ((0.0375, 0.0375), (0.80, 0.80), True, True),
    ((0.02, 0.038), (0.99, 0.79), False, False),
])
def test_gc_and_gpw_need_both_nulls(fpr, power, gc, gpw):
    base = W.NullRead(0, 0, 0, 0, 0.001, 0.5)
    nulls = {k: replace(base, fpr=f, power=w) for k, f, w in zip("AB", fpr, power)}
    assert W.gc_pass(nulls) is gc and W.gpw_pass(nulls) is gpw


# ── M13: the open clock and the overnight piece ─────────────────────────────

def test_m13_an_ex_dividend_open_is_not_an_overnight_loss():
    """Guards: R_O or R_N built so that a dividend shows as a loss. Session 1 is ex a
    2-dollar dividend: it opens and closes 2 lower and the holder has lost nothing."""
    close = np.array([100.0, 98.0, 98.0])
    open_ = np.array([100.0, 98.0, 98.0])
    adj = np.array([98.0, 98.0, 98.0])
    r_o = W.clock_o(open_, close)
    r_n = W.overnight(W.clock_c(adj), r_o)
    np.testing.assert_allclose(r_o[:2], 0.0, atol=1e-12)
    np.testing.assert_allclose(r_n[:2], 0.0, atol=1e-12)
    dates = weekdays("2020-01-01", "2020-01-03")       # the same through the panel
    rows = [(d, o, c + 1, c - 1, c, a) for d, o, c, a in zip(dates, open_, close, adj)]
    p = W.build_panel({"E": rows}, ("E",))
    np.testing.assert_allclose(p.rn[:2, 0], 0.0, atol=1e-12)
    np.testing.assert_allclose(p.ro[:2, 0], 0.0, atol=1e-12)
    # An ordinary day splits exactly: up 2% overnight, up 1% in the session.
    r_o = W.clock_o(np.array([100.0, 102.0]), np.array([100.0, 103.02]))
    r_n = W.overnight(W.clock_c(np.array([100.0, 103.02])), r_o)
    assert r_o[0] == pytest.approx(0.01) and r_n[0] == pytest.approx(0.02)


# ── known-at-s inputs, bad bars, printed-only pieces ────────────────────────

def test_sigma_and_base_use_only_returns_known_at_the_signal():
    dates = weekdays("2020-01-01", "2022-12-31")
    rng = np.random.default_rng(1)
    ret = rng.normal(0, 0.01, len(dates))
    ibs = rng.uniform(0.0, 1.0, len(dates))
    p = panel_of(dates, ret[:, None], ibs[:, None])
    s = 400
    assert p.sigma[s, 0] == pytest.approx(np.std(ret[s - 20:s + 1], ddof=1))
    quiet = [i for i in range(s - 252, s) if ibs[i] > 0.2 + 1e-5]
    assert 150 < len(quiet) < 252
    assert p.base[s, 0] == pytest.approx(np.mean([ret[i + 1] for i in quiet]))
    assert np.isnan(p.base[251, 0]) and np.isfinite(p.base[252, 0])
    ret2 = ret.copy()
    ret2[s + 1] = 0.5                                  # the outcome R_C(s)
    q = panel_of(dates, ret2[:, None], ibs[:, None])
    assert q.sigma[s, 0] == pytest.approx(p.sigma[s, 0]) and q.base[s, 0] == pytest.approx(p.base[s, 0])


def test_flat_and_bad_bars_leave_the_sample():
    h = np.array([10.0, 10.0, 9.0, 10.0, 10.0])
    lo = np.array([9.0, 10.0, 10.0, 9.0, 9.0])
    c = np.array([9.5, 10.0, 9.5, 10.1, 10.0 * (1 + 5e-7)])
    assert np.isfinite(W.session_ibs(h, lo, c)).tolist() == [True, False, False, False, True]
    assert W.bad_bars(h, lo, c).tolist() == [False, False, True, True, False]


def test_a_missing_or_bad_bar_undoes_the_returns_on_both_sides():
    """s+1 is the next session on the union calendar; without a valid bar on s or
    s+1 there is no return and s is not eligible."""
    dates = weekdays("2020-01-01", "2020-02-28")
    n = len(dates)
    full = bars(dates, np.full(n, 0.01), np.full(n, 0.5))
    broken = list(full)
    d, o, h, lo, c, a = broken[20]
    broken[20] = (d, o, lo, h, c, a)                   # high below low
    p = W.build_panel({"A": full, "B": broken[:10] + broken[11:]}, ("A", "B"))
    el = W.eligible(p.ibs, p.r)
    assert el[:-1, 0].all()
    assert np.flatnonzero(~el[:-1, 1]).tolist() == [9, 10, 19, 20]


def test_first_bucket_holds_the_event_set_and_recency_halves_every_three_years():
    ibs = np.array([0.0, 0.2000017, 0.21, 0.5, 0.8, 0.81, np.nan])
    r = np.array([1.0, 3.0, 5.0, 7.0, 9.0, 11.0, 13.0])
    t = W.bucket_table(ibs, r)
    assert [n for n, _ in t] == [2, 1, 1, 1, 1] and t[0][1] == 2.0
    w = W.recency_weight(np.array(["2020-12-22", "2023-12-22", "2026-12-22"]))
    np.testing.assert_allclose(w, [0.25, 0.5, 1.0], atol=1e-3)


def test_vol_scaled_takes_cost_off_before_dividing(monkeypatch):
    monkeypatch.setattr(W, "BOOT_N", 50)
    p = random_panel(300, 1, seed=9)
    ev, el = events(p)
    ok = el & (np.nan_to_num(p.sigma) > 0)
    e, o = ev & ok, ok & ~ev
    want = ((p.r[e] - W.COST) / p.sigma[e]).mean() - (p.r[o] / p.sigma[o]).mean()
    assert W.vol_scaled(p).point == pytest.approx(want)


def test_pbo_graded_cell_is_delta_itself(monkeypatch):
    monkeypatch.setattr(W, "PBO_S", 4)
    seen = {}
    monkeypatch.setattr(W.PBO, "cscv", lambda M, S, metric: seen.update(vals=metric(M)))
    p = random_panel(203, 2, seed=11)
    _, labels, n = W.pbo_read(p)
    assert n == 200                                    # 3 lack a 3-session hold
    q = p.take(np.arange(203) < 200)
    ev, el = events(q)
    j = labels.index("IBS 0.20, hold 1")
    assert seen["vals"][j] == pytest.approx(W.delta(q.r, ev, el))
    ev3 = W.flags(q.ibs) & W.eligible(q.ibs, q.r3)
    assert seen["vals"][j + 2] == pytest.approx(W.delta(q.r3, ev3, W.eligible(q.ibs, q.r3)) / 3)


# ── forward read ────────────────────────────────────────────────────────────

def test_forward_values_average_the_events_of_one_date_and_start_on_the_cutoff():
    dates = weekdays("2025-10-01", "2027-01-15")
    n = len(dates)
    rng = np.random.default_rng(2)
    ret, ibs = rng.normal(0, 0.01, (n, 2)), np.full((n, 2), 0.5)
    a, b, c = (dates.index(d) for d in ("2026-12-22", "2026-12-23", "2027-01-05"))
    ibs[a], ibs[b], ibs[c, 1] = 0.1, 0.1, 0.1
    fdates, xs = W.forward_values(panel_of(dates, ret, ibs))
    assert fdates == ["2026-12-23", "2027-01-05"]

    def base(s, j):                                    # non-event sessions among s-252..s-1
        return np.mean([ret[i + 1, j] for i in range(s - 252, s) if ibs[i, j] > 0.2])
    assert xs[0] == pytest.approx(np.mean([ret[b + 1, j] - W.COST - base(b, j) for j in (0, 1)]))
    assert xs[1] == pytest.approx(ret[c + 1, 1] - W.COST - base(c, 1))


def test_forward_counts_only_returns_ending_by_the_lapse_date():
    dates = weekdays("2030-11-01", "2032-01-30")
    ibs = np.full((len(dates), 1), 0.5)
    ibs[260:] = 0.1
    fdates, _ = W.forward_values(panel_of(dates, np.zeros((len(dates), 1)), ibs))
    assert fdates[-1] == "2031-12-30"                  # ends at the 2031-12-31 close


def test_forward_words():
    rng = np.random.default_rng(0)
    noise = rng.normal(0, 0.001, 400)
    assert W.forward_read([]).word == "STILL-OPEN"
    assert W.forward_read([], lapsed=True).word == "LAPSED"
    assert W.forward_read(list(noise[:119] + 0.05)).word == "STILL-OPEN"
    assert W.forward_read(list(noise[:120] + 0.05)).word == "HOLDS"
    assert W.forward_read(list(noise[:120] - 0.05)).word == "GONE"
    assert W.forward_read(list(noise[:120] * 0.1 + REF / 2)).word == "HOLDS"   # both bounds qualify
    wide = list(rng.normal(0, 0.02, 200))
    assert W.forward_read(wide).word == "STILL-OPEN"
    assert W.forward_read(wide, lapsed=True).word == "LAPSED"
    # The first word is of record, whatever follows and even after the lapse.
    later = list(noise[:120] + 0.05) + [-0.5] * 200
    assert W.forward_read(later, lapsed=True).word == "HOLDS"


def test_forward_empty_intersection_concludes_nothing(monkeypatch):
    step = W.CS.Step(120, 0.0, 1.0, -1.0, 1.0, 0.002, 0.001)
    monkeypatch.setattr(W.CS, "sequence", lambda *a, **k: [step] * 121)
    f = W.forward_read([0.0] * 121)
    assert (f.word, f.note) == ("STILL-OPEN", "CS EMPTY")


# ── refresh and the pinned raw rows ─────────────────────────────────────────

STORED = ["2026-12-22,1.10,2.0,1.0,1.5,1.4", "2026-12-23,1.5,2.5,1.25,2.0,1.9"]


def test_refresh_keeps_stored_raw_fields_and_takes_every_adjusted_close_from_the_fetch():
    fetched = [("2026-12-22", [9.0, 9.0, 9.0, 9.0, 1.3]), ("2026-12-23", [9.0, 9.0, 9.0, 9.0, 1.8]),
               ("2026-12-24", [2.0, 3.0, 1.0, 2.5, 2.5])]
    assert W.merge_lines(STORED, fetched) == [
        "2026-12-22,1.10,2.0,1.0,1.5,1.3", "2026-12-23,1.5,2.5,1.25,2.0,1.8",
        "2026-12-24,2.0,3.0,1.0,2.5,2.5"]
    assert W.merge_lines([], fetched[:1]) == ["2026-12-22,9.0,9.0,9.0,9.0,1.3"]
    with pytest.raises(W.Refused):
        W.merge_lines(STORED, fetched[1:])


def test_raw_hash_covers_five_stored_fields_to_the_last_graded_close(tmp_path):
    path = tmp_path / "SPY.csv"
    want = hashlib.sha256(b"2026-12-22,1.10,2.0,1.0,1.5\n2026-12-23,1.5,2.5,1.25,2.0").hexdigest()
    for eol in ("\n", "\r\n"):
        path.write_bytes(eol.join([W.CSV_HEADER, *STORED, "2026-12-24,1,1,1,1,1", ""]).encode())
        assert W.raw_sha256(path) == want


@pytest.mark.parametrize("clock,last", [("16:29", "2026-12-23"), ("16:30", "2026-12-24")])
def test_fetch_keeps_a_bar_dated_today_only_after_the_close_settles(tmp_path, monkeypatch, clock, last):
    pd = pytest.importorskip("pandas")
    idx = pd.to_datetime(["2026-12-22", "2026-12-23", "2026-12-24"])
    df = pd.DataFrame({c: [1.0, 2.0, 3.0] for c in ("Open", "High", "Low", "Close", "Adj Close")}, idx)
    monkeypatch.setitem(sys.modules, "yfinance",
                        SimpleNamespace(download=lambda *a, **k: df))
    monkeypatch.setattr(W.CD, "_ny_now", lambda: datetime.fromisoformat(f"2026-12-24T{clock}"))
    assert W.data_lines(W.fetch("SPY", tmp_path))[-1][:10] == last


def test_interior_dates_are_noted_not_backfilled():
    fetched = [(d, [1.0] * 5) for d in ("2026-12-21", "2026-12-22", "2026-12-23", "2026-12-24")]
    stored = ["2026-12-21,1,1,1,1,1", "2026-12-23,1,1,1,1,1"]
    assert W.interior_dates(stored, fetched) == ["2026-12-22"]
    assert [x[:10] for x in W.merge_lines(stored, fetched)] == ["2026-12-21", "2026-12-23", "2026-12-24"]
    assert W.interior_dates([], fetched) == []


# ── GE, the era check, M14 and the whole run ────────────────────────────────

@pytest.fixture(scope="module")
def world_rows():
    """Bars for four ETFs, 1993 to 2026, with 60 bps planted after weak closes."""
    dates = weekdays("1993-01-29", "2026-12-23")
    out = {}
    rng = np.random.default_rng(12)
    for name, start in (*W.START_LATEST.items(), ("SMH", "2000-06-05")):
        d = [x for x in dates if x >= start]
        ibs = rng.uniform(0.01, 0.99, len(d))
        ret = rng.normal(0, 0.01, len(d))
        ret[1:] += np.where(ibs[:-1] <= 0.2, 0.006, 0.0)
        out[name] = bars(d, ret, ibs)
    return out


@pytest.fixture
def world(tmp_path, monkeypatch, world_rows):
    for name, rows in world_rows.items():
        (tmp_path / f"{name}.csv").write_text("\n".join(
            [W.CSV_HEADER, *(",".join([r[0], *map(repr, r[1:])]) for r in rows)]) + "\n")
    monkeypatch.setattr(W, "RAW_SHA256", {n: W.raw_sha256(tmp_path / f"{n}.csv") for n in world_rows})
    monkeypatch.setattr(W, "CACHE_DIR", tmp_path)
    monkeypatch.delenv("STUDY_ERA", raising=False)
    for k, v in (("BOOT_N", 200), ("CAL_SIMS", 40), ("CAL_DRAWS", 100), ("PBO_S", 4)):
        monkeypatch.setattr(W, k, v)
    return tmp_path


OUTCOMES = ("read_population", "print_printed_only", "print_smh", "print_pbo", "forward_values",
            "measure", "delta", "vol_scaled", "bucket_table", "pbo_read")


def _forbid_outcomes(monkeypatch):
    def boom(*a, **k):
        raise AssertionError("an outcome was computed")
    for name in OUTCOMES:
        monkeypatch.setattr(W, name, boom)


def test_m14_the_default_run_refuses_while_unregistered(world, monkeypatch, capsys):
    """Guards: the default run computing or printing an outcome while REGISTERED is None."""
    monkeypatch.setattr(W, "REGISTERED", None)
    _forbid_outcomes(monkeypatch)
    rc = W.main([])
    out = capsys.readouterr().out
    assert rc == W.EXIT_UNREGISTERED and rc in W.DESIGNED_REFUSAL_EXIT_CODES
    assert "not registered" in out
    assert "Delta" not in out and ">>>" not in out and "bps" not in out


def test_calibrate_works_unregistered_and_computes_no_outcome(world, monkeypatch, capsys):
    monkeypatch.setattr(W, "REGISTERED", None)
    _forbid_outcomes(monkeypatch)
    assert W.main(["--calibrate"]) == 0
    out = capsys.readouterr().out
    assert "GC:" in out and "GPW:" in out and "ETF-events" in out
    assert ">>>" not in out and "Delta " not in out and "VERDICT" not in out


def test_registered_run_finds_the_planted_effect_and_prints_the_banner(world, monkeypatch, capsys):
    monkeypatch.setattr(W, "REGISTERED", "2026-12-24")
    # 40 sims are too few to size GC; the banner is what this test reads.
    monkeypatch.setattr(W, "GC_MAX", 0.10)
    assert W.main([]) == 0
    out = capsys.readouterr().out
    assert [ln for ln in out.splitlines() if ln.startswith(">>>")] == [
        ">>> weak_close_reversal C (SPY, QQQ and IWM next-session return after IBS <= 0.20, close to "
        "close, net 2 bps a side, vs other sessions, signals 2013-05-13 to 2026-12-22): CANDIDATE <<<",
        ">>> weak_close_reversal FORWARD (signal sessions from 2026-12-23, confidence sequence): "
        "STILL-OPEN <<<"]
    assert "PRIOR (the paper's own sample, not graded)" in out and "SMH GRADED" in out


@pytest.mark.parametrize("word,tally", [
    ("NULL", {"NULL": 2}),                  # the short line and the banner
    ("DECAYED", {}), ("FRAGILE", {}), ("REVERSED", {}),     # not in the recorder's vocabulary
])
def test_the_recorded_excerpt_carries_the_word(world, monkeypatch, capsys, word, tally):
    monkeypatch.setattr(W, "REGISTERED", "2026-12-24")
    monkeypatch.setattr(W, "verdict", lambda *a: word)
    assert W.main([]) == 0
    body = capsys.readouterr().out.splitlines()
    excerpt, kind = summary.extract(body, 0)
    assert kind == "verdict"
    assert f"  C verdict: {word}" in excerpt and "  FORWARD verdict: STILL-OPEN" in excerpt
    assert dict(summary.tally_tokens(summary.conclusion_block(body))) == tally


def _stub_feed(monkeypatch, world_rows, smh):
    """yfinance stand-in: the stored bars plus one new session; `smh()` answers for SMH."""
    pd = pytest.importorskip("pandas")

    def download(name, **kw):
        if name == "SMH":
            return smh(pd)
        rows = [*world_rows[name], ("2026-12-24", *world_rows[name][-1][1:])]
        return pd.DataFrame([r[1:] for r in rows], pd.to_datetime([r[0] for r in rows]),
                            ["Open", "High", "Low", "Close", "Adj Close"])
    monkeypatch.setitem(sys.modules, "yfinance", SimpleNamespace(download=download))
    monkeypatch.setattr(W.CD, "_ny_now", lambda: datetime(2026, 12, 24, 20, 0))


def _no_network(pd):
    raise OSError("no network")


@pytest.mark.parametrize("smh", [
    lambda pd: pd.DataFrame(), _no_network,
    lambda pd: pd.DataFrame([[1.0] * 5], pd.to_datetime(["2026-12-24"]),
                            ["Open", "High", "Low", "Close", "Adj Close"]),      # merge refusal
], ids=["empty", "network", "merge"])
def test_a_failed_smh_fetch_never_refuses(world, world_rows, monkeypatch, capsys, smh):
    _stub_feed(monkeypatch, world_rows, smh)
    before = (world / "SMH.csv").read_bytes()
    assert W.main(["--calibrate", "--refresh"]) == 0
    assert "note: SMH was not refreshed" in capsys.readouterr().out
    assert (world / "SMH.csv").read_bytes() == before
    assert W.data_lines(world / "SPY.csv")[-1][:10] == "2026-12-24"


def test_a_failed_graded_fetch_refuses(world, monkeypatch):
    monkeypatch.setitem(sys.modules, "yfinance",
                        SimpleNamespace(download=lambda *a, **k: _no_network(None)))
    assert W.main(["--calibrate", "--refresh"]) == 3


def _problems(rows, name="IWM"):
    return " ".join(W.ge_problems(name, rows))


def _split(rows):
    return [r if i < 3000 else (*r[:4], r[4] * 2, r[5]) for i, r in enumerate(rows)]


def test_ge_lists_each_problem(world_rows):
    good = world_rows["IWM"]
    assert W.ge_problems("IWM", good) == []
    assert "no 2026-12-23 session" in _problems(good[:-1])
    assert "starts" in _problems(good[1:])
    assert "duplicate dates" in _problems(good[:5] + good[4:])
    assert "close/adj step" in _problems(_split(good))
    assert "no rows" in _problems([])


def test_ge_refuses_on_graded_data_and_never_on_smh(world, world_rows, monkeypatch, capsys):
    rows = dict(world_rows, SMH=_split(world_rows["SMH"]))
    monkeypatch.setitem(W.RAW_SHA256, "SMH", "0" * 64)
    W.gate_ge(rows, world)
    out = capsys.readouterr().out
    assert "note: SMH" in out and "DIFFERS" in out
    with pytest.raises(W.Refused) as exc:
        W.gate_ge(dict(rows, SPY=world_rows["SPY"][:-1]), world)
    assert exc.value.code == 3
    monkeypatch.setitem(W.RAW_SHA256, "QQQ", "0" * 64)  # one changed raw row in a graded file
    with pytest.raises(W.Refused):
        W.gate_ge(rows, world)
    (world / "SMH.csv").unlink()
    assert set(W.load_rows(False, world)) == {"SPY", "QQQ", "IWM"}
    (world / "QQQ.csv").unlink()
    with pytest.raises(W.Refused) as exc:
        W.load_rows(False, world)
    assert exc.value.code == 3


def test_any_other_era_refuses(monkeypatch):
    monkeypatch.setenv("STUDY_ERA", "v3")
    assert W.main(["--calibrate"]) == 2


# ── the registered constants and the assembled graded path ──────────────────

def test_registered_constants():
    """Guards: any registered constant changed in the module."""
    assert (W.GRADED_ETFS, W.PRINTED_ETF) == (("SPY", "QQQ", "IWM"), "SMH")
    assert (W.THRESHOLD, W.TIE_TOL, W.THRESHOLD_LOW, W.COST, W.REF_NET) == (0.20, 1e-5, 0.10, 0.0004, 0.00188)
    assert (W.BLOCK, W.BOOT_N, W.SEED, W.MAX_DROPPED, W.RV) == (5, 10_000, 20261224, 0.01, 21)
    assert (W.CAL_SIMS, W.CAL_DRAWS, W.OFFSET_MIN, W.GC_MAX, W.POWER_MIN) == (2000, 1000, 22, 0.0375, 0.80)
    assert W.POP_RANGES["PRIOR"][1] == "2013-05-10"
    assert W.POP_RANGES["GRADED"] == ("2013-05-13", "2026-12-22")
    assert W.POP_RANGES["FORWARD"][0] == "2026-12-23"
    assert (W.GRADED_LAST_CLOSE, W.RECENT_START, W.PLACEBO_SHIFT) == ("2026-12-23", "2022-01-03", 7)
    assert (W.FWD_BASE, W.FWD_ALPHA, W.FWD_T_STAR, W.FWD_MIN_DATES, W.FWD_LAPSE) == (
        252, 0.05, 300, 120, "2031-12-31")
    assert (W.PBO_THRESHOLDS, W.PBO_S, W.HALF_LIFE_YEARS, W.SMA_N) == ((0.10, 0.20, 0.30), 16, 3.0, 200)
    assert W.START_LATEST == {"SPY": "1993-01-29", "QQQ": "1999-03-10", "IWM": "2000-05-26"}
    assert W.RAW_SHA256 == {
        "SPY": "0a36e74b8bc3b660b498cc6562b352d5c049bcea7ed12d83492b713007586c8c",
        "QQQ": "24b456ccbfa4d890f07706565d6311721f74069cac7349369fea64742875bc53",
        "IWM": "43d7af1fc2ce0399b23cb5454fc730403f87c2f976a8c5e26bcef40e23d8990f",
        "SMH": "d33b5d91c2dee1a3fed553f1f2a263d14d4b6af425ae26c1f269b541f504b42a"}


def _loop_delta(cells, sessions):
    """Equal-weight delta by plain loops. cells[etf][s] is (value, is_event) or None."""
    per = []
    for col in cells:
        inside = [col[s][0] for s in sessions if col[s] is not None and col[s][1]]
        other = [col[s][0] for s in sessions if col[s] is not None and not col[s][1]]
        if not inside or not other:
            return math.nan, per
        per.append(sum(inside) / len(inside) - sum(other) / len(other))
    return sum(per) / len(per), per


def _loop_boot(cells, n, weights):
    """[(Delta, per-ETF deltas)] over block draws, block sums rebuilt by plain loops."""
    sums = []
    for lo in range(0, n, 5):
        block = []
        for col in cells:
            four = [0.0, 0, 0.0, 0]
            for s in range(lo, min(lo + 5, n)):
                if col[s] is not None:
                    k = 0 if col[s][1] else 2
                    four[k] += col[s][0]
                    four[k + 1] += 1
            block.append(four)
        sums.append(block)
    assert len(sums) == weights.shape[1]
    out = []
    for w in weights:
        per = []
        for j in range(len(cells)):
            a, na, b, nb = (sum(c * blk[j][i] for c, blk in zip(w, sums) if c) for i in range(4))
            per.append(a / na - b / nb)
        out.append((sum(per) / len(per), per))
    return out


@pytest.fixture(scope="module")
def loop_world():
    """Three ETFs with staggered starts, different event rates and one missing bar.
    423 sessions end on a partial block. Everything but `panel` is by plain loops."""
    dates = weekdays("2021-06-01", "2023-12-31")[:423]
    rng = np.random.default_rng(21)
    rows = {}
    for name, start, top, drift in (("A", 0, 0.99, 0.004), ("B", 40, 0.6, 0.0), ("C", 90, 0.8, -0.003)):
        n = len(dates) - start
        rows[name] = bars(dates[start:], rng.normal(drift, 0.01, n), rng.uniform(0.01, top, n))
    del rows["B"][150]
    pos = {d: i for i, d in enumerate(dates)}
    ibs, ret, sigma = [], [], []
    for name in "ABC":
        bar = {pos[r[0]]: r for r in rows[name]}
        ibs.append([(bar[s][4] - bar[s][3]) / (bar[s][2] - bar[s][3]) if s in bar else None
                    for s in range(423)])
        ret.append([bar[s + 1][5] / bar[s][5] - 1 if s in bar and s + 1 in bar else None
                    for s in range(423)])
        sigma.append([np.std(ret[-1][s - 21:s], ddof=1)
                      if s >= 21 and None not in ret[-1][s - 21:s] else None for s in range(423)])
    event = [[i is not None and x is not None and i <= 0.20001 for i, x in zip(*c)] for c in zip(ibs, ret)]
    return SimpleNamespace(dates=dates, n=423, ret=ret, sigma=sigma, event=event,
                           panel=W.build_panel(rows, ("A", "B", "C")))


def _cells(w, fn):
    return [[None if w.ret[j][s] is None else fn(j, s) for s in range(w.n)] for j in range(3)]


def _check(res, cells, w, weights, cycles):
    point, per = _loop_delta(cells, range(w.n))
    draws = [d for d, _ in _loop_boot(cells, w.n, weights)]
    assert res.point == pytest.approx(point, abs=1e-12)
    assert (res.lo, res.hi) == pytest.approx(tuple(np.percentile(draws, [2.5, 97.5])), abs=1e-12)
    low, high = (sum(f(d) for d in draws) / len(draws) for f in (lambda d: d <= 0, lambda d: d >= 0))
    assert res.p == pytest.approx(min(1.0, 2 * min(low, high)))
    flat = [c for col in cells for c in col if c is not None]
    assert (res.cycles, res.n_in, res.n_out) == (cycles, sum(e for _, e in flat), sum(not e for _, e in flat))
    return per


def test_read_population_matches_plain_loops(loop_world, monkeypatch):
    """Guards the assembled graded path: a pooled headline, cost 0 or blocks of 1 in
    the headline, GL or GR replaced by a constant, a placebo that pays no cost."""
    w = loop_world
    monkeypatch.setattr(W, "BOOT_N", 1200)             # crosses the 1,000-draw chunk
    rng = np.random.default_rng(20261224)
    weights = np.concatenate([rng.multinomial(85, [1 / 85] * 85, size=k) for k in (1000, 200)])
    got = W.read_population(w.panel)

    net = _cells(w, lambda j, s: (w.ret[j][s] - (0.0004 if w.event[j][s] else 0.0), w.event[j][s]))
    per = _check(got.main.res, net, w, weights, 85)    # 423 sessions: 84 full blocks and a partial one
    boot = _loop_boot(net, w.n, weights)
    for j in range(3):
        e = got.main.etf[j]
        assert e.point == pytest.approx(per[j], abs=1e-12)
        assert (e.lo, e.hi) == pytest.approx(
            tuple(np.percentile([p[j] for _, p in boot], [2.5, 97.5])), abs=1e-12)
    assert got.main.dropped == 0

    gross = _cells(w, lambda j, s: (w.ret[j][s], w.event[j][s]))
    assert got.gross == pytest.approx(_loop_delta(gross, range(w.n))[0], abs=1e-12)

    assert got.years == ["2021", "2022", "2023"]
    for y, v in zip(got.years, got.gl, strict=True):
        left = [s for s in range(w.n) if w.dates[s][:4] != y]
        assert v == pytest.approx(_loop_delta(net, left)[0], abs=1e-12)
    recent = [s for s in range(w.n) if w.dates[s] >= "2022-01-03"]
    assert got.recent == pytest.approx(_loop_delta(net, recent)[0], abs=1e-12)

    def moved(j, s):
        hit = s >= 7 and w.event[j][s - 7]
        return None if w.event[j][s] else (w.ret[j][s] - (0.0004 if hit else 0.0), hit)
    _check(got.placebo, _cells(w, moved), w, weights, 85)

    def scaled(j, s):
        if w.sigma[j][s] is None:
            return None
        return (w.ret[j][s] - (0.0004 if w.event[j][s] else 0.0)) / w.sigma[j][s], w.event[j][s]
    _check(got.vol, _cells(w, scaled), w, weights, 85)


def test_sim_read_matches_plain_loops(loop_world):
    """Guards: sim_read reading the 5th and 95th percentiles, or charging COST."""
    w = loop_world
    ev, el = events(w.panel)
    weights = np.random.default_rng(5).multinomial(85, [1 / 85] * 85, size=300)
    _, ys = W.year_starts(w.panel.dates)
    got = W.sim_read(w.panel.r, ev, el, w.panel.dates, ys, weights.astype(float))
    cells = _cells(w, lambda j, s: (w.ret[j][s], w.event[j][s]))
    draws = [d for d, _ in _loop_boot(cells, w.n, weights)]
    assert (got.lo, got.hi) == pytest.approx(tuple(np.percentile(draws, [2.5, 97.5])), abs=1e-12)
    left = [_loop_delta(cells, [s for s in range(w.n) if w.dates[s][:4] != y])[0]
            for y in ("2021", "2022", "2023")]
    assert got.gl_min == pytest.approx(min(left), abs=1e-12)
    recent = [s for s in range(w.n) if w.dates[s] >= "2022-01-03"]
    assert got.recent == pytest.approx(_loop_delta(cells, recent)[0], abs=1e-12)


def test_simulate_plants_zero_full_and_half_size(monkeypatch):
    """Guards: the full REF_NET used for the half-size power. A sim passes above 10 bps here."""
    monkeypatch.setattr(W, "plant", lambda r, ev, net: net)
    monkeypatch.setattr(W, "sim_read", lambda net, *a: W.SimRead(net - 0.001, 1.0, 1.0, 1.0))
    out = W.simulate(random_panel(300, start="2021-06-01"), 2, 10)
    for x in out.values():
        assert (x.fpr, x.power, x.power_half) == (0.0, 1.0, 0.0) and x.mde == pytest.approx(0.001)


def test_returns_hash_is_defined_by_its_docstring(loop_world):
    p = loop_world.panel
    text = "\n".join("nan" if x is None else f"{round(x, 8) + 0.0:.8f}" for col in loop_world.ret for x in col)
    assert W.returns_sha256(p) == hashlib.sha256(text.encode()).hexdigest()
    q = replace(p, r=p.r + 1e-7)
    assert W.returns_sha256(q) != W.returns_sha256(p)
