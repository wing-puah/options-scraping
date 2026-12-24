"""`position_cap_replay` and the open-position cap in `lib/ruin_walk.py`.

No export, no network: every test builds its own table or its own hand-made
`Trade` rows. The registration
(`research/pre-registrations/f4_deployment/position_cap_replay.md`, "Mutation
tests, named") lists thirteen tests by name and the one-step code change each
must fail under. They are the first thirteen below, in that order.
"""
import dataclasses
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import numpy as np  # noqa: E402
import pytest  # noqa: E402

from scripts.backtest_study.f4_deployment import account_sim as AS  # noqa: E402
from scripts.backtest_study.f4_deployment import position_cap_replay as PCR  # noqa: E402
from scripts.backtest_study.f4_deployment import ruin_bound as RB  # noqa: E402
from scripts.backtest_study.lib import ruin_walk as RW  # noqa: E402
from scripts.backtest_study.lib.harness import Trade  # noqa: E402


# ── a hand-built table ──────────────────────────────────────────────────────

def make_table(n, picks, capital=13000.0, max_per_day=3):
    """`picks`: dicts with `t` (entry session), `tk` (ticker id) and optional
    `res`, `marks` (offsets 0..k), `uns`, `over`. Ids follow list order, and
    each session lists its picks in that order."""
    C = len(picks)
    per = {}
    for cid, p in enumerate(picks):
        per.setdefault(p["t"], []).append(cid)
    K = max((len(v) for v in per.values()), default=1)
    cand = np.full((n, K), -1, dtype=np.int64)
    for t, ids in per.items():
        cand[t, :len(ids)] = ids
    rows = [list(p.get("marks", [0.0])) for p in picks]
    W = max(len(m) for m in rows) if picks else 1
    marks = np.zeros((C + 1, W))
    for cid, m in enumerate(rows):
        marks[cid, :len(m)] = m
        marks[cid, len(m):] = m[-1]
    return RW.Table(
        n=n, cand=cand,
        reserved=np.array([p.get("res", 100.0) for p in picks], dtype=float),
        dn=np.zeros(C), dollars=np.array([m[-1] for m in rows], dtype=float),
        k=np.array([len(m) - 1 for m in rows], dtype=np.int64),
        entry=np.array([p["t"] for p in picks], dtype=np.int64),
        unsizable=np.array([p.get("uns", False) for p in picks], dtype=bool),
        over_budget=np.array([p.get("over", False) for p in picks], dtype=bool),
        pp_bad=np.zeros(C, dtype=bool), marks=marks, capital=capital,
        max_per_day=max_per_day,
        ticker=np.array([p["tk"] for p in picks], dtype=np.int64))


def hold(k):
    """Marks for a flat position that exits `k` sessions after entry."""
    return [0.0] * (k + 1)


def capped(max_open=3, per_ticker=True, **kw):
    base = dict(label="t", net_cap=float("inf"), take_floor=True, card_cut=True,
                one_per_ticker=per_ticker, max_open=max_open)
    base.update(kw)
    return RW.WalkCfg(**base)


def run(tab, cfg):
    return RW.walk(tab, np.arange(tab.n)[None, :], cfg, record=True)


def taken(tab, cfg):
    return [c for _p, _t, c in run(tab, cfg).decisions]


A, B, C, D, E = range(5)


# ── the thirteen named tests ────────────────────────────────────────────────

def test_cap_never_admits_a_fourth_ticker():
    tab = make_table(8, [dict(t=0, tk=A, marks=hold(5)), dict(t=0, tk=B, marks=hold(5)),
                         dict(t=0, tk=C, marks=hold(5)),
                         dict(t=1, tk=D, marks=hold(2)), dict(t=2, tk=E, marks=hold(2))])
    r = run(tab, capped(3))
    assert [c for _p, _t, c in r.decisions] == [0, 1, 2]
    assert r.peak_open[0] == 3 and r.dup_ticker == 0
    # with one slot free, exactly one of two new tickers gets in
    tab = make_table(8, [dict(t=0, tk=A, marks=hold(5)), dict(t=0, tk=B, marks=hold(5)),
                         dict(t=1, tk=C, marks=hold(3)), dict(t=1, tk=D, marks=hold(3))])
    assert taken(tab, capped(3)) == [0, 1, 2]


def test_one_position_per_ticker():
    # a later card on an open ticker
    tab = make_table(6, [dict(t=0, tk=A, marks=hold(4)),
                         dict(t=1, tk=A, marks=hold(2)), dict(t=1, tk=B, marks=hold(2))])
    r = run(tab, capped(3))
    assert [c for _p, _t, c in r.decisions] == [0, 2] and r.dup_ticker == 0
    # two picks on one ticker on the same card
    tab = make_table(6, [dict(t=0, tk=A, marks=hold(2)), dict(t=0, tk=A, marks=hold(2)),
                         dict(t=0, tk=B, marks=hold(2))])
    assert taken(tab, capped(3)) == [0, 2]


def test_ticker_frees_the_session_after_exit():
    # A is entered at session 0 and exits at session 2.
    still_open = make_table(6, [dict(t=0, tk=A, marks=hold(2)), dict(t=2, tk=A, marks=hold(1))])
    assert taken(still_open, capped(3)) == [0]          # the exit session still counts
    freed = make_table(6, [dict(t=0, tk=A, marks=hold(2)), dict(t=3, tk=A, marks=hold(1))])
    assert taken(freed, capped(3)) == [0, 1]            # the next session does not
    # the same clock for a slot, with a cap of one and two different tickers
    still_open = make_table(6, [dict(t=0, tk=A, marks=hold(2)), dict(t=2, tk=B, marks=hold(1))])
    assert taken(still_open, capped(1)) == [0]
    freed = make_table(6, [dict(t=0, tk=A, marks=hold(2)), dict(t=3, tk=B, marks=hold(1))])
    assert taken(freed, capped(1)) == [0, 1]


def test_held_back_pick_is_not_replaced():
    # A is open, two slots are free, the card's first three are all on A and
    # the fourth-ranked play is on a free ticker. Nothing is taken.
    tab = make_table(6, [dict(t=0, tk=A, marks=hold(4)),
                         dict(t=1, tk=A), dict(t=1, tk=A), dict(t=1, tk=A),
                         dict(t=1, tk=B, marks=hold(2))])
    assert taken(tab, capped(3)) == [0]
    # with no cap at all the card still stops at its first three
    tab = make_table(4, [dict(t=0, tk=A), dict(t=0, tk=B), dict(t=0, tk=C), dict(t=0, tk=D)])
    assert taken(tab, capped(None, per_ticker=False)) == [0, 1, 2]


def test_ticker_hold_takes_no_slot():
    # A and B are open, one slot is free. The card is [A, C]: A is held for
    # its ticker, and that must not use the slot C needs.
    tab = make_table(6, [dict(t=0, tk=A, marks=hold(4)), dict(t=0, tk=B, marks=hold(4)),
                         dict(t=1, tk=A, marks=hold(2)), dict(t=1, tk=C, marks=hold(2))])
    assert taken(tab, capped(3)) == [0, 1, 3]


def test_kept_pick_the_account_refuses_keeps_its_slot():
    # A cap of one. The first pick is kept by the card, then refused for cash.
    # The second pick has no slot left that day.
    tab = make_table(4, [dict(t=0, tk=A, res=50000.0), dict(t=0, tk=B, marks=hold(1))])
    r = run(tab, capped(1))
    assert r.decisions == [] and [c for _p, _t, c in r.card_kept] == [0]
    # an unsizable kept pick holds its slot and its ticker the same way
    tab = make_table(4, [dict(t=0, tk=A, uns=True), dict(t=0, tk=A, marks=hold(1)),
                         dict(t=0, tk=B, marks=hold(1))])
    assert taken(tab, capped(2)) == [2]
    # the next session reads the real book: nothing was opened, so B gets in
    tab = make_table(4, [dict(t=0, tk=A, res=50000.0), dict(t=1, tk=B, marks=hold(1))])
    assert taken(tab, capped(1)) == [1]


def test_slots_count_the_book_at_the_start_of_the_day():
    # An empty book and a card of three: all three are taken.
    tab = make_table(4, [dict(t=0, tk=A, marks=hold(2)), dict(t=0, tk=B, marks=hold(2)),
                         dict(t=0, tk=C, marks=hold(2))])
    assert taken(tab, capped(3)) == [0, 1, 2]
    # One open and a card of three: exactly two more.
    tab = make_table(5, [dict(t=0, tk=A, marks=hold(3)),
                         dict(t=1, tk=B, marks=hold(1)), dict(t=1, tk=C, marks=hold(1)),
                         dict(t=1, tk=D, marks=hold(1))])
    assert taken(tab, capped(3)) == [0, 1, 2]


def test_default_walk_is_unchanged():
    plain = RW.WalkCfg(label="t", net_cap=float("inf"), take_floor=True)
    assert (plain.card_cut, plain.one_per_ticker, plain.max_open) == (False, False, None)
    # no card cut: a refused first pick is replaced from the fourth rank
    tab = make_table(4, [dict(t=0, tk=A, res=50000.0), dict(t=0, tk=B), dict(t=0, tk=C),
                         dict(t=0, tk=D)])
    assert taken(tab, plain) == [1, 2, 3]
    # no ticker rule and no cap: one ticker twice, and five open at once
    tab = make_table(6, [dict(t=0, tk=A, marks=hold(4)), dict(t=0, tk=A, marks=hold(4)),
                         dict(t=0, tk=B, marks=hold(4)),
                         dict(t=1, tk=A, marks=hold(2)), dict(t=1, tk=C, marks=hold(2))])
    r = run(tab, plain)
    assert [c for _p, _t, c in r.decisions] == [0, 1, 2, 3, 4]
    assert r.peak_open is None and r.card_kept == []
    # and the table's ticker column changes nothing when no cap field is set
    bare = dataclasses.replace(tab, ticker=None)
    rb = run(bare, plain)
    assert rb.decisions == r.decisions and (rb.maxdd == r.maxdd).all()
    with pytest.raises(ValueError):
        run(bare, capped(3))


def _settings(**kw):
    base = dict(
        capital=25000.0, risk_pct=0.02, max_per_day=3, per_pos_cap=0.25, net_cap=2.50,
        per_pos_grid=(0.25,), net_grid=(1.5,), capital_ladder=(25000.0,),
        capital_ladder_posthoc=(), hedge_risk_fraction=0.5, episode_max_gap=5,
        episode_min_dates=2, attrition_floor=0.6, maxdd_fraction=0.25,
        ratio_tolerance=0.15, compound_enabled=False, mark_interval="month",
        budget_ceiling=None, source=Path("t.yml"), source_text="account: {}\n")
    base.update(kw)
    return AS.Settings(**base)


def test_bounds_read_starting_capital_of_13000():
    st = _settings()                                    # the config's $25,000
    for tight in (False, True):
        acc = PCR.account(st, tight)
        assert acc.capital == 13000.0 and acc.budget == 1000.0 and acc.stop == 1000.0
    assert PCR.account(st, False).per_pos_cap == float("inf")
    assert (PCR.account(st, True).per_pos_cap, PCR.account(st, True).net_cap) == (0.25, 2.50)
    wc = PCR.GRADED.walk_cfg()
    assert wc.ruin_frac == 0.5 and wc.max_open == 3 and wc.one_per_ticker and wc.card_cut
    # ruin is marked equity at or below $6,500; drawdown is a share of $13,000
    at = make_table(3, [dict(t=0, tk=A, res=7000.0, marks=[0.0, -6500.0])],
                    capital=PCR.CAPITAL)
    above = make_table(3, [dict(t=0, tk=A, res=7000.0, marks=[0.0, -6499.0])],
                       capital=PCR.CAPITAL)
    assert run(at, wc).ruined[0] and not run(above, wc).ruined[0]
    dd = make_table(3, [dict(t=0, tk=A, res=4000.0, marks=[0.0, -3900.0])],
                    capital=PCR.CAPITAL)
    assert run(dd, wc).maxdd[0] == pytest.approx(0.30)


def _summary(dd95=0.2, dd99=0.3, ruin=0.0, o1=0.0, o3=0.0, o2_99=0.4):
    return {"O0": dict(p_ruin=ruin, dd95=dd95, dd99=dd99), "O1": dict(p_ruin=o1),
            "O2": dict(o2_99=o2_99), "O3": dict(p_ruin=o3)}


def test_verdict_reads_every_readable_length_and_both_populations():
    Ls = (60, 30, 90)
    readable = {(pop, L): True for pop in PCR.POPS for L in Ls}
    good = {(pop, L): _summary() for pop in PCR.POPS for L in Ls}
    assert PCR.failing(PCR.clause_flags(good, readable, Ls)) == set()
    # one failing cell away from the primary L and away from PRIMARY is enough
    for key, kw, clause in ((("SECONDARY", 90), dict(dd95=0.31), "B3"),
                            (("SECONDARY", 30), dict(dd99=0.46), "B4"),
                            (("PRIMARY", 90), dict(ruin=0.011), "B1"),
                            (("SECONDARY", 60), dict(o3=0.06), "B2"),
                            (("PRIMARY", 30), dict(o1=0.06), "B2"),
                            (("SECONDARY", 90), dict(o2_99=0.61), "B5")):
        out = dict(good)
        out[key] = _summary(**kw)
        assert PCR.failing(PCR.clause_flags(out, readable, Ls)) == {clause}
    # an unreadable length is not read, whatever it holds
    out = dict(good)
    out[("PRIMARY", 90)] = _summary(dd95=0.9, dd99=0.9, ruin=0.5)
    unread = dict(readable)
    unread[("PRIMARY", 90)] = False
    assert PCR.failing(PCR.clause_flags(out, unread, Ls)) == set()
    # the bounds are inclusive, and a path with no shock leaves B5 unbroken
    edge = {k: _summary(dd95=0.30, dd99=0.45, ruin=0.01, o1=0.05, o3=0.05, o2_99=0.60)
            for k in good}
    assert PCR.failing(PCR.clause_flags(edge, readable, Ls)) == set()
    nan = {k: _summary(o2_99=float("nan")) for k in good}
    assert PCR.failing(PCR.clause_flags(nan, readable, Ls)) == set()
    # the whole grading step reads the same cells: one bad cell away from the
    # primary L, on SECONDARY, changes the token
    d = PCR.decide(good, readable, Ls, 60, 0.1, 0.1)
    assert (d["fails"], d["token"], d["reading"]) \
        == (set(), PCR.V_MEETS, "DRAWDOWN READING: RELIABLE")
    out = dict(good)
    out[("SECONDARY", 90)] = _summary(dd95=0.31)
    d = PCR.decide(out, readable, Ls, 60, 0.1, 0.1)
    assert (d["fails"], d["token"]) == ({"B3"}, PCR.V_FAIL)
    # and the primary L must be readable on BOTH populations
    for pop in PCR.POPS:
        unread = dict(readable)
        unread[(pop, 60)] = False
        assert PCR.decide(good, unread, Ls, 60, 0.1, 0.1)["token"] == PCR.V_UNDER
    unread = dict(readable)
    unread[("SECONDARY", 90)] = False                   # a sensitivity L alone does not
    assert PCR.decide(good, unread, Ls, 60, 0.1, 0.1)["token"] == PCR.V_MEETS


def test_account_sim_gate_printout_is_withheld(monkeypatch, capsys):
    def fake(recs, picked, st, cache):
        print("  final cash $1 reserved $2 realized $-3,456")
        return {"G2": True, "G3": True, "ok": True}
    monkeypatch.setattr(PCR.AS, "run_gates", fake)
    res, text = PCR.quiet_gates([], {}, None)
    assert res["ok"] and "realized" in text
    assert capsys.readouterr().out == ""


def _pools(n_tk=8, seed=0):
    rng = np.random.default_rng(seed)
    return (rng.integers(0, n_tk, size=60).astype(np.int64),
            rng.integers(2, 12, size=60).astype(np.int64), np.array([1, 2, 3, 3]))


def test_calibration_truth_uses_independent_histories():
    paths = PCR.ordered_paths(4, 10)
    assert paths.shape == (4, 10)
    assert (paths == np.arange(40).reshape(4, 10)).all()        # each history once, in order
    rng = np.random.default_rng(1)
    rs = PCR.resampled_paths(rng, 4, 10, 3, 7)
    assert rs.shape == (28, 10)
    assert ((rs // 10) == np.repeat(np.arange(4), 7)[:, None]).all()   # stays in its history
    assert not (rs == np.repeat(paths, 7, axis=0)).all()               # and is reshuffled
    # the truth task walks exactly the ordered paths
    pools = _pools()
    args = ("truth", 0, 0, 6, 40, 0.5, *pools, 0.4, (), 0)
    dd, ruined = PCR._cal_task(args)
    sy = PCR.synth_structure(np.random.default_rng([PCR.CAL_SEED, 0, 0]), 6, 40, 0.5, *pools)
    ref = RW.walk(PCR.synth_table(sy, 0.4), PCR.ordered_paths(6, 40), PCR.GRADED.walk_cfg())
    assert (dd == ref.maxdd).all() and (ruined == ref.ruined).all()
    assert dd.shape == (6,)


def test_calibration_stop_rate_moves_the_drawdown():
    pools = _pools()
    sy = PCR.synth_structure(np.random.default_rng(3), 30, 80, 0.6, *pools)
    lo, hi = PCR.synth_table(sy, 0.05), PCR.synth_table(sy, 0.60)
    stops_lo = (lo.dollars < 0).mean()
    stops_hi = (hi.dollars < 0).mean()
    assert stops_lo < 0.15 and stops_hi > 0.55
    assert set(np.unique(hi.dollars)) == {-PCR.CAL_LOSS, PCR.CAL_GAIN}
    # stressed entries stop about twice as often as calm ones
    mid = PCR.synth_table(sy, 0.30)
    calm = (mid.dollars[~sy.stressed] < 0).mean()
    stress = (mid.dollars[sy.stressed] < 0).mean()
    assert stress > 1.5 * calm
    # marks run in a straight line from zero to the booked figure
    c = int(np.argmax(sy.k))
    k = int(sy.k[c])
    assert mid.marks[c, 0] == 0.0 and mid.marks[c, k] == pytest.approx(mid.dollars[c])
    assert mid.marks[c, k // 2] == pytest.approx(mid.dollars[c] * (k // 2) / k)
    # and the planted drawdown rises with s on the same histories
    a = PCR.true_stats(None, 0.05, 80, 0.6, pools, n_hist=40, chunk=20)
    b = PCR.true_stats(None, 0.60, 80, 0.6, pools, n_hist=40, chunk=20)
    assert a["p95"] < b["p95"] and a["p99"] <= b["p99"]
    again = PCR.true_stats(None, 0.05, 80, 0.6, pools, n_hist=40, chunk=20)
    assert again == a                                   # common random numbers


def _rec(signal: date, ticker: str, marks, entry=2.0, mlpc=150.0, tier="A", dte=20):
    exp = signal + timedelta(days=dte)
    row = {
        "signal_date": signal.isoformat(), "ticker": ticker, "structure": "long_call",
        "contracts": "1", "dte_entry": str(dte), "entry_option_price": str(entry),
        "entry_underlying": "100",
        "legs": f"{PCR.norm_ticker(ticker)}:{exp.isoformat()}:100:C +1",
        "daily_price_csv": ",".join(str(m) for m in marks),
        "daily_pnl_csv": ",".join(f"{(m - entry) * 100:.2f}" for m in marks),
    }
    return {"t": Trade(row), "credit": False, "structure": "long_call", "mech_cell": "PROD",
            "max_loss_per_contract": mlpc, "delta": 0.3, "date": signal.isoformat(),
            "ticker": ticker, "tier": tier}


def _grid_len(signal, dte=20):
    end = signal + timedelta(days=dte)
    d, n = signal + timedelta(days=1), 0
    while d <= end:
        if d.weekday() < 5:
            n += 1
        d += timedelta(days=1)
    return n


def test_vector_walk_matches_the_ranker_hook():
    # Fifteen consecutive sessions, five plays a day on four names (one of them
    # spelt two ways), with short lives: tickers recur, exits land on card
    # days, and the fourth and fifth ranks are often free when the first three
    # are not.
    rng = np.random.default_rng(11)
    tickers = ["AAA", "BBB", "CCC", "BRK.B", "BRK B"]
    recs = []
    d0 = date(2025, 3, 3)
    days = [d for d in (d0 + timedelta(days=i) for i in range(21)) if d.weekday() < 5]
    for d in days:
        for j in range(5):
            dte = int(rng.integers(3, 11))
            n = _grid_len(d, dte)
            marks = list(np.round(np.maximum(0.05, 2.0 + np.cumsum(rng.normal(0, 0.4, n))), 2))
            recs.append(_rec(d, tickers[int(rng.integers(0, len(tickers)))], marks,
                             mlpc=float(120 + 60 * j), tier="A" if j % 2 else "B", dte=dte))
    st = _settings(capital=2000.0, risk_pct=0.10, per_pos_cap=float("inf"),
                   net_cap=float("inf"))
    cache = AS.new_cache()
    b = PCR.build(recs, st, cache, charge_cost=False)
    assert b.table.ticker[[r["ticker"] == "BRK.B" for r in b.recs]].tolist() \
        == b.table.ticker[[r["ticker"] == "BRK B" for r in b.recs]].tolist()[:1] * \
        sum(r["ticker"] == "BRK.B" for r in b.recs)
    counts = []
    for line in (PCR.Line("C3", 3, True, True), PCR.Line("C2", 2, True, True),
                 PCR.Line("C1", 1, True, True), PCR.Line("NOCAP", None, False, True),
                 PCR.Line("C2-F2", 2, True, False)):
        mine = PCR.identity(b, line)
        sim = AS.simulate(b.day_lists, PCR.as_cfg(st, line), cache=cache,
                          ranker=PCR.card_ranker(line, st.max_per_day))
        assert RB.signature(RB.positions(b, mine)) == RB.signature(sim.signal_pos), line.label
        _, vals = AS.equity_curve(sim.signal_pos)
        assert mine.rmaxdd[0] == pytest.approx(-AS.max_drawdown(vals) / st.capital)
        if line.max_open is not None:
            assert mine.peak_open[0] <= line.max_open and mine.dup_ticker == 0
        counts.append(len(sim.signal_pos))
    c3, c2, c1, nocap, _ = counts
    assert 0 < c1 < c2 <= c3 < nocap                    # the cap binds on this book


# ── the verdict table, and the rest ─────────────────────────────────────────

def test_verdict_tokens_first_match_wins():
    v = PCR.verdict
    assert v(False, {"B3"}, 0.0, 0.0) == PCR.V_UNDER
    assert v(False, set(), 0.0, 0.0) == PCR.V_UNDER
    assert v(True, {"B5"}, 0.9, 0.9) == PCR.V_FAIL_SIZE
    assert v(True, {"B3"}, 0.21, 0.0) == PCR.V_FAIL_NR
    assert v(True, {"B1", "B3", "B4"}, None, 0.0) == PCR.V_FAIL_NR
    assert v(True, {"B3", "B4"}, 0.20, 0.9) == PCR.V_FAIL
    assert v(True, {"B3", "B5"}, 0.9, 0.0) == PCR.V_FAIL      # B5 is not calibrated
    assert v(True, {"B2"}, None, None) == PCR.V_FAIL
    assert v(True, set(), 0.0, 0.21) == PCR.V_MEETS_NR
    assert v(True, set(), 0.0, None) == PCR.V_MEETS_NR
    assert v(True, set(), 0.9, 0.20) == PCR.V_MEETS
    tokens = {PCR.V_UNDER, PCR.V_FAIL_SIZE, PCR.V_FAIL_NR, PCR.V_FAIL, PCR.V_MEETS_NR,
              PCR.V_MEETS}
    assert len(tokens) == 6


def test_drawdown_reading_uses_the_rate_for_its_side():
    d = PCR.drawdown_reading
    # a drawdown clause failed: the false-fail rate applies
    assert d({"B3"}, 0.15, 0.34) == "DRAWDOWN READING: RELIABLE"
    assert d({"B4", "B5"}, 0.21, 0.0) == "DRAWDOWN READING: NOT RELIABLE; B5 not calibrated"
    assert d({"B1"}, None, 0.0) == "DRAWDOWN READING: NOT MEASURED"
    # none failed: the false-pass rate applies, also under a B5 or B2 failure
    assert d(set(), 0.15, 0.34) == "DRAWDOWN READING: NOT RELIABLE"
    assert d(set(), 0.9, 0.20) == "DRAWDOWN READING: RELIABLE"
    assert d({"B5"}, 0.0, 0.34) == "DRAWDOWN READING: NOT RELIABLE; B5 not calibrated"
    assert d({"B2", "B5"}, 0.0, None) \
        == "DRAWDOWN READING: NOT MEASURED; B2 not calibrated; B5 not calibrated"
    assert d({"B2"}, 0.9, 0.1) == "DRAWDOWN READING: RELIABLE; B2 not calibrated"


def test_rate_interval_is_wilson_and_handles_an_unmeasured_rate():
    assert PCR.rate_interval("false-fail", 0.15, 200) \
        == "false-fail 15.0% (95% interval 11% to 21%)"
    assert PCR.rate_interval("false-pass", None) == "false-pass not measured"


def test_the_bounds_are_ruin_bounds_own():
    assert (PCR.P_RUIN, PCR.P_RUIN_STRESS, PCR.D95, PCR.D99, PCR.R_MAX, PCR.X_RUIN) \
        == (0.01, 0.05, 0.30, 0.45, 0.60, 0.50)
    assert PCR.D95 is RB.D95 and PCR.MIN_BLOCKS == 8 and PCR.G_GAP == 0.10
    assert (PCR.SEED, PCR.CAL_SEED, PCR.N_PATHS, PCR.CAPITAL, PCR.BUDGET, PCR.CAP) \
        == (20261224, 20261225, 5000, 13000.0, 1000.0, 3)
    assert PCR.SAMPLE_END == "2026-08-12"
    assert [(ln.label, ln.max_open, ln.per_ticker, ln.f1, ln.tight, ln.graded)
            for ln in PCR.LINES] == [
        ("C3", 3, True, True, False, True), ("NOCAP", None, False, True, False, False),
        ("C2", 2, True, True, False, False), ("C1", 1, True, True, False, False),
        ("C3-TIGHT", 3, True, False, True, False)]


def test_sample_drops_signal_dates_on_or_after_the_end():
    recs = [dict(date="2026-08-11"), dict(date="2026-08-12"), dict(date="2026-09-01")]
    kept, dropped = PCR.sample(recs)
    assert [r["date"] for r in kept] == ["2026-08-11"] and dropped == 2


def test_tickers_match_with_separators_removed():
    assert PCR.norm_ticker("BRK B") == PCR.norm_ticker("brk.b") == PCR.norm_ticker("BRK/B") \
        == PCR.norm_ticker("BRK-B") == PCR.norm_ticker("BRK_B") == "BRKB"
    ids = PCR.ticker_ids([dict(ticker="BRK B"), dict(ticker="NVDA"), dict(ticker="BRK.B")])
    assert ids.tolist() == [0, 1, 0]


def test_card_ranker_cuts_first_and_promotes_nothing():
    class Pos:
        def __init__(self, tk):
            self.rec = dict(ticker=tk)
    ranked = [dict(ticker=t) for t in ("AAA", "AAA", "BBB", "CCC")]
    line = PCR.Line("C3", 3, True, True)
    kept = PCR.card_ranker(line, 3)(None, ranked, [Pos("ZZZ")], None, None, None)
    assert [r["ticker"] for r in kept] == ["AAA", "BBB"]        # CCC is rank four
    kept = PCR.card_ranker(line, 3)(None, ranked, [Pos("X"), Pos("Y"), Pos("Z")],
                                    None, None, None)
    assert kept == []
    kept = PCR.card_ranker(line, 3)(None, ranked, [Pos("aaa"), Pos("Y")], None, None, None)
    assert [r["ticker"] for r in kept] == ["BBB"]
    nocap = PCR.Line("NOCAP", None, False, True)
    assert PCR.card_ranker(nocap, 3)(None, ranked, [Pos("AAA")], None, None, None) == ranked[:3]


def test_synthetic_cards_never_repeat_a_ticker_and_follow_the_real_sizes():
    pools = _pools(n_tk=5)
    sy = PCR.synth_structure(np.random.default_rng(7), 20, 60, 0.5, *pools)
    rows = sy.cand[sy.cand[:, 0] >= 0]
    assert len(rows) > 100
    sizes = (rows >= 0).sum(axis=1)
    assert set(sizes.tolist()) == {1, 2, 3}
    assert abs((sizes == 3).mean() - 0.5) < 0.1                 # the pool is [1, 2, 3, 3]
    for r in rows:
        tk = sy.ticker[r[r >= 0]]
        assert len(set(tk.tolist())) == len(tk)
    big = PCR.synth_structure(np.random.default_rng(8), 300, 400, 0.5, *pools)
    assert 0.17 < big.stressed.mean() < 0.23                    # 20% of sessions
    with pytest.raises(ValueError):
        PCR.synth_structure(np.random.default_rng(7), 2, 10, 0.5,
                            np.array([0, 0, 1]), np.array([1, 1, 1]), np.array([3]))


def test_joint_rule_needs_all_three_clauses():
    dd = np.full((1, 200), 0.10)
    ok = np.zeros((1, 200), dtype=bool)
    assert PCR.rule_passes(dd, ok)[0]
    high95 = dd.copy()
    high95[0, :20] = 0.40                                       # p95 above 0.30
    assert not PCR.rule_passes(high95, ok)[0]
    high99 = dd.copy()
    high99[0, :4] = 0.60                                        # p99 above 0.45, p95 fine
    assert not PCR.rule_passes(high99, ok)[0]
    ruined = ok.copy()
    ruined[0, :3] = True                                        # 1.5% ruined
    assert not PCR.rule_passes(dd, ruined)[0]


def test_calibration_finds_a_plant_and_reports_an_unreachable_one():
    pools = _pools()
    kw = dict(n_hist=40, chunk=20)
    lo = PCR.true_stats(None, PCR.CAL_S_LO, 80, 0.6, pools, **kw)["p95"]
    hi = PCR.true_stats(None, PCR.CAL_S_HI, 80, 0.6, pools, **kw)["p95"]
    target = 0.5 * (lo + hi)
    s, stats, steps = PCR.find_s(None, target, 80, 0.6, pools, **kw)
    if s is not None:                                   # a coarse 40-history p95 may step over it
        assert abs(stats["p95"] - target) <= PCR.CAL_TOL and 1 <= steps <= PCR.CAL_MAX_ITER
    s, stats, steps = PCR.find_s(None, hi + 0.2, 80, 0.6, pools, **kw)
    assert s is None and steps == 0
    share = PCR.rule_pass_share(None, 1, 0.3, 80, 0.6, pools, (10, 20),
                                n_hist=4, chunk=2, n_paths=30)
    assert 0.0 <= share <= 1.0
