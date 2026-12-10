"""Mechanics tests for `tier_contrast_forward`, on SYNTHETIC rows only.

Each test names the one-step mutation it must fail under
(research/pre-registrations/f4_deployment/tier_contrast_forward.md,
Required mechanics tests). No test reads an export or writes the real
look log or stored read: both go to tmp_path.
"""
from __future__ import annotations

import json
from datetime import date, timedelta

from types import SimpleNamespace

import numpy as np
import pytest

from scripts.backtest import simulate as SIM
from scripts.backtest_study.f4_deployment import tier_contrast_forward as T
from scripts.backtest_study.lib import book


def day(i: int) -> str:
    return (date(2026, 12, 1) + timedelta(days=i)).isoformat()


def mk(d, tier, R, pending=False, source="real", key=None):
    return dict(date=d, tier=tier, arm=T.arm_of(tier), R=R, R_capped=None,
                pending=pending, source=source, key=key or f"{d}|{tier}|{R}|{id(object())}")


def book_rows(n_dates=130, per_arm=4, effect=0.0, spread=1.0, seed=1):
    """Closed rows: `per_arm` AB and `per_arm` C rows on each of `n_dates` dates."""
    rng = np.random.default_rng(seed)
    rows = []
    for i in range(n_dates):
        for j in range(per_arm):
            rows.append(mk(day(i), "A" if j % 2 else "B", effect + spread * rng.standard_normal(),
                           key=f"{day(i)}|AB|{j}"))
            rows.append(mk(day(i), "C", spread * rng.standard_normal(), key=f"{day(i)}|C|{j}"))
    return rows


SMALL = dict(boot_n=300, calib_n=20, perm_n=300)
FRESH = "2099-12-31"   # an emission and export date no run date is past


def em(newest, export=FRESH, exists=True):
    """A synthetic `emission_state`."""
    return {"exists": exists, "newest": newest, "export_date": export}


@pytest.fixture(autouse=True)
def _no_real_exports(monkeypatch):
    """No test reads the AnalysisClaude export or replays the option cache:
    the emission state is fresh and the capped replay returns no value."""
    monkeypatch.setattr(T, "emission_state", lambda *a, **k: em(FRESH))
    monkeypatch.setattr(T, "_default_capped", lambda rows, recs: {})


def test_registered_constants():
    assert (T.START, T.SUNSET, T.MIN_POS, T.MIN_DATES) == ("2026-11-28", "2028-11-27", 377, 120)
    assert (T.BOOT_N, T.CALIB_N, T.PERM_N, T.CALIB_BOUND) == (10_000, 500, 10_000, 0.075)
    assert (T.SIGMA, T.DE, T.REF_EFFECT, T.STUDY_ERA) == (1.0, 1.5, 0.25, "v4")
    assert T.FORWARD_JSON.name == "tier_contrast_forward-forward-read.json"
    assert T.LOOKS_JSONL.name == "tier_contrast_forward-looks.jsonl"


# Mutation: the module recomputes the tier from score fields.
def test_tier_comes_from_ladder_tier(monkeypatch):
    calls = []

    def fake(structure, regime, dte_proxy=float("nan"), short_leg_delta=None):
        calls.append((structure, regime, dte_proxy, short_leg_delta))
        return "B", False, "fake"
    monkeypatch.setattr(book.mapping, "ladder_tier", fake)
    rec = dict(structure="long_call", market_regime="BEAR H-VOL", dte=30, delta=0.4,
               score_total=1, score_flow=0, date="2026-12-01", R=0.1, source="real", ticker="X")
    assert T.tier_of(rec) == "B"
    assert calls == [("long_call", "BEAR H-VOL", 30, 0.4)]
    assert T.row_of(rec)["tier"] == "B"


# Mutation: the date filter becomes `>= 2026-11-27`, or is removed.
def test_rows_dated_on_or_before_2026_11_27_are_out():
    rows = [mk("2026-11-26", "A", 1.0), mk("2026-11-27", "A", 1.0), mk("2026-11-28", "C", 0.0)]
    assert [r["date"] for r in T.forward_rows(rows)] == ["2026-11-28"]


# Mutation: the bootstrap resamples rows instead of dates.
def test_bootstrap_resamples_dates():
    rows = []
    for j in range(50):
        rows += [mk(day(0), "A", 1.0), mk(day(0), "C", 0.0),
                 mk(day(1), "A", 0.0), mk(day(1), "C", 1.0)]
    draws = T.boot_draws(rows, n=2000, seed=3)
    # Two dates: half the draws pick one date twice, so the contrast is exactly +-1.
    assert np.mean(np.isclose(np.abs(draws), 1.0)) > 0.35
    assert np.std(draws) > 0.5


# Mutation: the contrast is computed as C minus AB.
def test_sign_of_the_contrast_on_a_planted_ab_effect():
    rows = book_rows(n_dates=40, effect=0.5, spread=0.2)
    assert T.contrast(rows) == pytest.approx(0.5, abs=0.1)
    assert np.median(T.boot_draws(rows, n=500)) > 0.3


# Mutation: the floor check uses `>` 376 on rows only, or drops the date floor.
def test_floor_376_positions_or_119_dates_stays_open():
    assert not T.floors_met(376, 200)
    assert not T.floors_met(377, 119)
    assert T.floors_met(377, 120)
    # 119 dates x 4 AB rows = 476 positions: rows clear the floor, dates do not.
    rows = book_rows(n_dates=119, per_arm=4)
    prefix, _ = T.complete_prefix(rows)
    assert T.find_dstar(rows, prefix) is None


def test_floors_unmet_prints_counts_only_and_still_open(tmp_path, capsys):
    rows = book_rows(n_dates=119, per_arm=4)
    fwd, looks = tmp_path / "fwd.json", tmp_path / "looks.jsonl"
    tok = T.run(rows, "2026-12-30", forward_path=fwd, looks_path=looks,
                cache_fn=lambda: {"n_files": 1}, **SMALL)
    out = capsys.readouterr().out
    bare = out.replace("tier_contrast_forward", "")
    assert tok == T.STILL_OPEN and ">>> tier_contrast_forward STILL-OPEN <<<" in out
    assert "contrast" not in bare and "mean" not in bare.lower()
    assert not fwd.exists()
    look = json.loads(looks.read_text().splitlines()[-1])
    assert look["token"] == T.STILL_OPEN and look["counts"]["AB"] == [476, 119]


def test_lapsed_after_sunset_with_nothing_pending(tmp_path):
    rows = book_rows(n_dates=10)
    tok = T.run(rows, "2028-11-28", forward_path=tmp_path / "f.json",
                looks_path=tmp_path / "l.jsonl")
    assert tok == T.LAPSED
    assert T.open_token("2027-05-01", False, True) == T.LAPSED
    assert T.open_token("2027-05-01", False, False) == T.STILL_OPEN


# Mutation: D* is the run date's prefix end.
def test_dstar_is_the_earliest_prefix_date_meeting_the_floors():
    rows = book_rows(n_dates=200, per_arm=4)
    prefix, _ = T.complete_prefix(rows)
    assert prefix[-1] == day(199)
    assert T.find_dstar(rows, prefix) == day(119)


# Mutation: pending rows are dropped and later dates still count.
def test_a_pending_row_ends_the_prefix():
    rows = book_rows(n_dates=200, per_arm=4)
    rows.append(mk(day(50), "C", None, pending=True))
    prefix, stall = T.complete_prefix(rows)
    assert stall == day(50) and prefix[-1] == day(49)
    assert T.find_dstar(rows, prefix) is None


# Mutation: the calibration shuffle runs across the whole window.
def test_calibration_shuffles_within_date():
    rows = ([mk(day(0), "A", 1.0) for _ in range(5)] + [mk(day(1), "C", 0.0) for _ in range(5)]
            + [mk(day(2), "B", 0.3), mk(day(2), "C", 0.1), mk(day(2), "C", 0.2)])
    rng = np.random.default_rng(0)
    for _ in range(20):
        labels = T.shuffle_within_date(rows, rng)
        assert labels[:10] == ["AB"] * 5 + ["C"] * 5
        assert sorted(labels[10:]) == ["AB", "C", "C"]


# Mutation: a tripped G2 refuses, or keeps the bootstrap p-value.
def test_g2_fallback_grades_by_permutation_p(monkeypatch):
    rows = book_rows(n_dates=30, per_arm=2, effect=0.2)
    monkeypatch.setattr(T, "calibration_rate", lambda *a, **k: 0.2)
    monkeypatch.setattr(T, "permutation_p", lambda *a, **k: 0.5)
    figs = T.grade(rows, day(29), True, {"n_files": 1}, **SMALL)
    assert figs["token"] != T.REFUSED
    assert figs["p_source"].startswith("permutation") and figs["p"] == 0.5


# Mutation: the realized MDE comes from the frozen sigma.
def test_realized_mde_comes_from_the_bootstrap_se():
    draws = np.array([0.1, -0.2, 0.4, 0.0, 0.3])
    assert T.realized_mde(draws) == pytest.approx(2.80 * np.std(draws, ddof=1))
    rows = book_rows(n_dates=30, per_arm=2, spread=5.0)
    figs = T.grade(rows, day(29), True, {"n_files": 1}, **SMALL)
    assert figs["realized_mde"] > 3 * figs["planning_mde"]
    assert figs["realized_mde"] == pytest.approx(
        T.realized_mde(T.boot_draws(rows, SMALL["boot_n"])))


# Mutation: the refused run prints the contrast.
def test_a_refused_run_prints_no_contrast(tmp_path, capsys):
    rows = book_rows(n_dates=125, per_arm=4, effect=0.5)
    fwd, looks = tmp_path / "fwd.json", tmp_path / "looks.jsonl"
    tok = T.run(rows, "2027-09-01", forward_path=fwd, looks_path=looks,
                cache_fn=lambda: None, **SMALL)
    out = capsys.readouterr().out.replace("tier_contrast_forward", "")
    assert tok == T.REFUSED and "G4" in out
    assert "contrast" not in out and " p " not in out and "MDE" not in out
    assert not fwd.exists()
    assert "contrast" not in looks.read_text()


# Mutation: the second run recomputes from the export.
def test_one_shot_second_run_prints_the_stored_read(tmp_path, capsys, monkeypatch):
    fwd, looks = tmp_path / "fwd.json", tmp_path / "looks.jsonl"
    rows = book_rows(n_dates=125, per_arm=4, effect=0.5, spread=0.5)
    tok1 = T.run(rows, "2027-09-01", forward_path=fwd, looks_path=looks,
                 cache_fn=lambda: {"n_files": 1}, **SMALL)
    assert tok1 == T.SELECTS and fwd.exists()
    stored = fwd.read_text()
    capsys.readouterr()
    flipped = [dict(r, R=-r["R"]) for r in rows]

    def boom(*a, **k):
        raise AssertionError("regraded")
    monkeypatch.setattr(T, "grade", boom)
    tok2 = T.run(flipped, "2027-10-01", forward_path=fwd, looks_path=looks,
                 cache_fn=lambda: {"n_files": 1}, **SMALL)
    out = capsys.readouterr().out
    assert tok2 == tok1 and "stored read" in out and fwd.read_text() == stored
    assert [json.loads(x)["token"] for x in looks.read_text().splitlines()] == [tok1, tok1]


# Mutation: vetoed rows join arm C.
def test_vetoed_rows_are_in_neither_arm():
    rows = [mk(day(0), "A", 1.0), mk(day(0), "C", 0.0), mk(day(0), "VETO", -5.0),
            mk(day(0), "B", 0.5, source="tweak")]
    primary, proxy, census = T.split_rows(rows)
    assert [r["tier"] for r in primary] == ["A", "C"]
    assert [r["tier"] for r in proxy] == ["B"]
    assert census["tier_VETO"] == 1
    assert T.arm_of("VETO") is None
    assert T.contrast(primary) == pytest.approx(1.0)


# ── capped exit marks (printed figure 3, build ruling 2026-12-10) ─────────────────

def _boom(*a, **k):
    raise AssertionError("capped replay called")


def caps_of(rows, capped_of, prod_of=None):
    """Supplier output: production R = stored R unless `prod_of` says otherwise."""
    return {r["key"]: {"R_prod": (prod_of or (lambda r: r["R"]))(r), "R_capped": capped_of(r)}
            for r in rows}


FIRE = dict(cache_fn=lambda: {"n_files": 1}, **SMALL)


# Mutation: the capped replay runs before the D* check (on every run).
def test_capped_replay_not_called_on_a_still_open_run(tmp_path):
    rows = book_rows(n_dates=119, per_arm=4)
    tok = T.run(rows, "2026-12-30", forward_path=tmp_path / "f.json",
                looks_path=tmp_path / "l.jsonl", capped_fn=_boom, **SMALL)
    assert tok == T.STILL_OPEN


# Mutation: the capped replay runs before the stored-read check.
def test_capped_replay_not_called_when_a_stored_read_exists(tmp_path):
    fwd, looks = tmp_path / "f.json", tmp_path / "l.jsonl"
    rows = book_rows(n_dates=125, per_arm=4, effect=0.5, spread=0.5)
    calls = []

    def stub(window, recs):
        calls.append(len(window))
        return {}
    T.run(rows, "2027-09-01", forward_path=fwd, looks_path=looks, capped_fn=stub, **FIRE)
    assert calls == [125 * 2 * 4 - 5 * 2 * 4] and fwd.exists()   # the window ends at D*
    T.run(rows, "2027-10-01", forward_path=fwd, looks_path=looks, capped_fn=_boom, **FIRE)


# Mutation: `capped_fn` is called before `grade()` (so a refused run still replays).
def test_a_refused_run_never_calls_the_capped_replay_and_prints_no_contrast(tmp_path, capsys):
    rows = book_rows(n_dates=125, per_arm=4, effect=0.5)
    tok = T.run(rows, "2027-09-01", forward_path=tmp_path / "f.json",
                looks_path=tmp_path / "l.jsonl", cache_fn=lambda: None,
                capped_fn=_boom, **SMALL)
    out = capsys.readouterr().out.replace("tier_contrast_forward", "")
    assert tok == T.REFUSED and "contrast" not in out


# Mutation: the try/except around `capped_fn` is dropped.
def test_a_failing_capped_replay_still_logs_stores_and_keeps_the_token(tmp_path, capsys):
    rows = book_rows(n_dates=125, per_arm=4, effect=0.5, spread=0.5)
    fwd, looks = tmp_path / "f.json", tmp_path / "l.jsonl"

    def fails(window, recs):
        raise KeyError("cache gone")
    tok = T.run(rows, "2027-09-01", forward_path=fwd, looks_path=looks, capped_fn=fails, **FIRE)
    out = capsys.readouterr().out
    assert tok == T.SELECTS and fwd.exists()
    assert json.loads(fwd.read_text())["capped_contrast"] == {"error": "KeyError: 'cache gone'"}
    assert json.loads(looks.read_text().splitlines()[-1])["token"] == T.SELECTS
    assert "the replay failed (KeyError" in out


# Mutation: the capped contrast is taken over every row (a None counted), or
# `verdict()` reads it.
def test_capped_line_uses_only_rows_with_both_values_and_never_moves_the_token(tmp_path, capsys):
    rows = book_rows(n_dates=125, per_arm=4, effect=0.5, spread=0.5)
    flip = {r["key"]: -10.0 * r["R"] for i, r in enumerate(rows) if i % 3}
    toks, figs = [], []
    for k, fn in enumerate((lambda w, recs: {},
                            lambda w, recs: caps_of(w, lambda r: flip.get(r["key"])))):
        fwd = tmp_path / f"f{k}.json"
        toks.append(T.run(rows, "2027-09-01", forward_path=fwd, looks_path=tmp_path / "l.jsonl",
                          capped_fn=fn, **FIRE))
        figs.append(json.loads(fwd.read_text()))
    out = capsys.readouterr().out
    assert toks[0] == toks[1] == T.SELECTS
    assert {k: v for k, v in figs[0].items() if k != "capped_contrast"} == \
        {k: v for k, v in figs[1].items() if k != "capped_contrast"}
    cap = figs[1]["capped_contrast"]
    window = [r for r in rows if r["date"] <= figs[1]["dstar"]]
    both = [dict(r, R_capped=flip[r["key"]]) for r in window if r["key"] in flip]
    assert cap["n_rows"] == len(both) and cap["n_not_rebuilt"] == len(window) - len(both)
    assert cap["capped"] == pytest.approx(T.contrast(both, field="R_capped"))
    assert cap["uncapped_same_rows"] == pytest.approx(T.contrast(both))
    assert cap["capped"] < 0 < cap["uncapped_same_rows"]
    assert figs[0]["capped_contrast"]["n_rows"] == 0
    assert "no row could be used" in out and "(owed)" not in out
    assert f"on the same {len(both)} rows" in out


# Mutation: the reproduction filter is dropped (a row whose production replay
# differs from the stored R is used).
def test_a_row_whose_production_replay_differs_from_stored_r_is_excluded_and_counted():
    rows = [mk(day(0), "A", 1.0, key="a"), mk(day(0), "C", 0.0, key="c"),
            mk(day(0), "B", 0.5, key="b"), mk(day(0), "C", 0.2, key="d")]
    caps = caps_of(rows, lambda r: r["R"] - 0.1,
                   prod_of=lambda r: r["R"] + (0.01 if r["key"] in ("b", "d") else 0.0))
    caps["d"] = {"R_prod": None, "R_capped": None}
    cap = T.capped_figures(rows, caps)
    assert (cap["n_rows"], cap["n_not_rebuilt"], cap["n_not_reproduced"]) == (2, 1, 1)
    assert cap["uncapped_same_rows"] == pytest.approx(1.0)
    assert cap["capped"] == pytest.approx(1.0)
    assert "1 rebuilt but not reproducing" in T.capped_line(cap)


# ── pipeline stop read from the export (build rulings 2026-12-10) ─────────────────

def _old(today: str, days: int) -> str:
    return (date.fromisoformat(today) - timedelta(days=days)).isoformat()


# Mutation: the declared reason alone lapses the read (`bool(pipeline_stopped) or stopped`).
def test_a_declared_stop_with_a_fresh_export_stays_still_open(tmp_path, capsys):
    rows = book_rows(n_dates=10)
    today = "2027-05-01"
    tok = T.run(rows, today, forward_path=tmp_path / "f.json", looks_path=tmp_path / "l.jsonl",
                pipeline_stopped="moved to mechanical",
                emission_fn=lambda: em(_old(today, 3), today))
    out = capsys.readouterr().out
    assert tok == T.STILL_OPEN
    assert "not yet confirmed by the export" in out and "3 days old" in out and "45" in out


# Mutation: the stop bound is `>=` 45 days (or 46 is not past it).
def test_export_46_days_old_lapses_and_45_does_not(tmp_path, capsys):
    rows = book_rows(n_dates=10)
    today = "2027-05-01"
    looks = tmp_path / "l.jsonl"
    t46 = T.run(rows, today, forward_path=tmp_path / "f.json", looks_path=looks,
                emission_fn=lambda: em(_old(today, 46), today))
    out = capsys.readouterr().out
    t45 = T.run(rows, today, forward_path=tmp_path / "f.json", looks_path=looks,
                emission_fn=lambda: em(_old(today, 45), today))
    assert (t46, t45) == (T.LAPSED, T.STILL_OPEN)
    assert f"newest v4 emission date {_old(today, 46)}, 46 days old" in out
    logged = [json.loads(x) for x in looks.read_text().splitlines()]
    assert [(lk["newest_emission"], lk["emission_stopped"], lk["export_age_days"])
            for lk in logged] == [(_old(today, 46), True, 0), (_old(today, 45), False, 0)]


# Mutation: the export-freshness test is dropped (an 8-day-old export reads a stop).
def test_a_stale_export_never_lapses_by_stop(tmp_path, capsys):
    rows = book_rows(n_dates=10)
    today = "2027-05-01"
    tok = T.run(rows, today, forward_path=tmp_path / "f.json", looks_path=tmp_path / "l.jsonl",
                emission_fn=lambda: em(_old(today, 200), _old(today, 8)))
    out = capsys.readouterr().out
    assert tok == T.STILL_OPEN and "8 days old; refresh it" in out
    assert T.emission_stopped(em(None, _old(today, 8)), today)["stopped"] is False
    assert T.emission_stopped(em(_old(today, 200), _old(today, 7)), today)["stopped"] is True


# Mutation: a missing export file, or an emission reader that raises, reads as stopped.
def test_a_missing_or_unreadable_export_is_unknown_not_stopped(tmp_path, capsys):
    rows = book_rows(n_dates=10)
    today = "2027-05-01"
    t1 = T.run(rows, today, forward_path=tmp_path / "f.json", looks_path=tmp_path / "l.jsonl",
               emission_fn=lambda: em(None, None, exists=False))

    def raises():
        raise OSError("disk")
    t2 = T.run(rows, today, forward_path=tmp_path / "f.json", looks_path=tmp_path / "l.jsonl",
               emission_fn=raises)
    out = capsys.readouterr().out
    assert (t1, t2) == (T.STILL_OPEN, T.STILL_OPEN)
    assert "missing: emission unknown" in out and "unreadable (OSError: disk)" in out


# Mutation: the stop rule is checked before the pending test in `open_token`.
def test_a_pending_row_keeps_still_open_when_the_export_is_old(tmp_path):
    rows = book_rows(n_dates=10) + [mk(day(5), "C", None, pending=True)]
    today = "2027-05-01"
    tok = T.run(rows, today, forward_path=tmp_path / "f.json", looks_path=tmp_path / "l.jsonl",
                pipeline_stopped="declared", emission_fn=lambda: em(_old(today, 200), today))
    assert tok == T.STILL_OPEN


# Mutation: a fresh export holding no v4 date reads as "not stopped".
def test_no_v4_date_with_nothing_pending_lapses_and_names_the_declared_reason(tmp_path, capsys):
    tok = T.run(book_rows(n_dates=10), "2027-05-01", forward_path=tmp_path / "f.json",
                looks_path=tmp_path / "l.jsonl", pipeline_stopped="operator stop",
                emission_fn=lambda: em(None, "2027-05-01"))
    out = capsys.readouterr().out
    assert tok == T.LAPSED and "holds no v4 date" in out and "declared: operator stop" in out


# Mutation: the newest date ignores the era check (a v3 export answers as v4).
def test_newest_emission_date_reads_v4_only(tmp_path, monkeypatch):
    monkeypatch.undo()
    hdr = "date,ticker,play,created_datetime"
    v4 = tmp_path / "v4.csv"
    v4.write_text(f"{hdr}\n2026-12-01,NVDA,Buy call,2026-12-01\n2026-12-08,AMD,Buy put,2026-12-08\n")
    assert T.newest_emission_date(path=v4) == "2026-12-08"
    st = T.emission_state(path=v4)
    assert st["exists"] and st["newest"] == "2026-12-08" and st["export_date"] == date.today().isoformat()
    v3 = tmp_path / "v3.csv"
    v3.write_text(f"{hdr},score_flow\n2026-12-08,AMD,Buy put,2026-12-08,3\n")
    assert T.newest_emission_date(path=v3) is None
    empty = tmp_path / "empty.csv"
    empty.write_text(f"{hdr}\n")
    assert T.newest_emission_date(path=empty) is None
    assert T.newest_emission_date(path=tmp_path / "missing.csv") is None
    assert T.emission_state(path=tmp_path / "missing.csv")["exists"] is False


# ── the capped mark itself (synthetic quote rows; build ruling 2026-12-10) ───────

D0 = date(2026, 12, 1)


def capped(row, series=(), details=None):
    return T.cap_mark(SIM.junk_day_mark)(row, D0, list(series), details or {D0: row})


# Mutation: the cap is dropped (the wrapper returns production's mark as is).
def test_latest_above_the_ask_is_clipped_to_the_ask():
    row = {"Bid": "1.00", "Ask": "4.00", "Latest": "5.00", "Volume": "5"}
    assert SIM._is_junk_quote(row)
    assert SIM.junk_day_mark(row, D0, [], {D0: row}) == (5.0, "barchart_last", D0)
    assert capped(row) == (4.0, "barchart_last", D0)


# Mutation: the clip is one-sided, `min(price, ask)` without the `max(.., bid)`.
def test_latest_below_the_bid_is_clipped_to_the_bid():
    row = {"Bid": "1.00", "Ask": "4.00", "Latest": "0.50", "Volume": "5"}
    assert capped(row) == (1.0, "barchart_last", D0)


def test_latest_inside_the_quote_is_unchanged():
    row = {"Bid": "1.00", "Ask": "4.00", "Latest": "3.90", "Volume": "5"}
    assert capped(row) == (3.9, "barchart_last", D0)


# Mutation: the two-sided test is dropped, so a no-bid quote clips into [0, ask].
def test_a_no_bid_junk_day_is_unchanged():
    row = {"Bid": "0", "Ask": "0.40", "Latest": "0.60", "Volume": "3"}
    want = SIM.junk_day_mark(row, D0, [], {D0: row})
    assert want == (0.6, "barchart_last", D0)
    assert capped(row) == want


# Mutation: every carried mark is clipped, not only one carried from a junk day.
def test_a_mark_carried_from_a_non_junk_day_is_unchanged():
    prev = D0 - timedelta(days=1)
    good = {"Bid": "6.00", "Ask": "6.20"}
    row = {"Bid": "1.00", "Ask": "4.00", "Latest": "5.00", "Volume": "0"}
    series, details = [(prev, 6.1)], {prev: good, D0: row}
    want = SIM.junk_day_mark(row, D0, series, details)
    assert want == (6.1, "barchart_stale", prev)
    assert capped(row, series, details) == want


# Mutation: the `barchart_stale` branch is dropped (a carried junk last trade
# comes back unclipped), or it clips into today's quote instead of the source's.
def test_a_carried_junk_last_trade_is_clipped_into_its_source_quote():
    prev = D0 - timedelta(days=1)
    src = {"Bid": "1.00", "Ask": "4.00", "Latest": "5.00", "Volume": "5"}
    row = {"Bid": "0.50", "Ask": "3.00", "Latest": "5.00", "Volume": "0"}
    assert SIM._is_junk_quote(src) and SIM._is_junk_quote(row)
    series, details = [(prev, 2.5)], {prev: src, D0: row}
    assert SIM.junk_day_mark(row, D0, series, details) == (5.0, "barchart_stale", prev)
    assert capped(row, series, details) == (4.0, "barchart_stale", prev)
    one_sided = dict(src, Bid="0")
    details = {prev: one_sided, D0: row}
    assert capped(row, series, details) == SIM.junk_day_mark(row, D0, series, details)


# Mutation: the rule's own `_is_junk_quote` check is dropped.
def test_a_non_junk_day_is_unchanged():
    row = {"Bid": "1.00", "Ask": "1.10", "Latest": "5.00", "Volume": "5"}
    assert not SIM._is_junk_quote(row)

    def says_last(row, q_day, series, details, expiration=None):
        return 5.0, "barchart_last", q_day
    assert T.cap_mark(says_last)(row, D0, [], {D0: row}) == (5.0, "barchart_last", D0)


# Mutation: the swap restores the original outside `finally`.
def test_the_swap_is_restored_after_an_exception():
    orig_jdm, orig_snap = SIM.junk_day_mark, SIM._snap_asof
    with pytest.raises(RuntimeError):
        with T.capped_marks():
            assert SIM.junk_day_mark is not orig_jdm
            assert getattr(SIM.junk_day_mark, "capped", False)
            assert SIM._snap_asof is orig_snap
            raise RuntimeError("boom")
    assert SIM.junk_day_mark is orig_jdm


# ── the cap reaches production's simulator (synthetic path) ────────────────────

SIG, ENTRY, EXP = date(2026, 6, 1), date(2026, 6, 2), date(2026, 7, 17)
KEY = ("HYG", "Put", 74.0, "2026-07-17")
DD = {n: date(2026, 6, n) for n in (2, 3, 4, 5, 8)}


def _qrow(mark, bid, ask, latest=None, volume=None):
    row = {"Open": "", "_mark": mark, "Bid": str(bid), "Ask": str(ask)}
    if latest is not None:
        row["Latest"], row["Volume"] = str(latest), str(volume)
    return row


def _sim_long(rows):
    """One long HYG 74P entered 06-02 through `simulate._simulate`, as
    tests/test_backtest_junk_quotes.py runs it."""
    import backtest as bt
    legs = [bt.Leg(1, "HYG", EXP, 74.0, "Put")]
    series = {KEY: sorted((d, r["_mark"]) for d, r in rows.items())}
    entry_row = {"Strike": 74.0, "DTE": (EXP - ENTRY).days, "IV": "9", "Price~": "77",
                 "Expires": EXP.isoformat(), "_entry_date": ENTRY}
    cfg = {"profit_target": None, "stop_loss": None, "contracts": 1, "path_cap_days": 7,
           "entry_sources": ["barchart"], "exit_sources": ["barchart"]}
    res = SIM._simulate({"ticker": "HYG", "signal_date": SIG, "play": "long put"}, legs,
                        entry_row, {}, series, cfg, structure="long_put",
                        barchart_details={KEY: rows})
    return [float(x) for x in res["daily_price_csv"].split(",")]


# Mutation: `capped_marks()` installs nothing (or patches a name `_simulate` never reads).
def test_the_cap_reaches_the_simulator_and_its_carried_marks():
    rows = {DD[2]: _qrow(1.025, "1.00", "1.05"),
            DD[3]: _qrow(2.5, "1.00", "4.00", latest="5.00", volume="5"),   # junk, traded
            DD[4]: _qrow(2.5, "1.00", "4.00", latest="5.00", volume="0"),   # junk, carries
            DD[5]: _qrow(1.025, "1.00", "1.05"),
            DD[8]: _qrow(1.025, "1.00", "1.05")}
    prod = _sim_long(rows)
    with T.capped_marks():
        cap = _sim_long(rows)
    assert prod[1:3] == pytest.approx([5.0, 5.0])
    assert cap[1:3] == pytest.approx([4.0, 4.0])
    assert cap[0] == prod[0] and cap[3:] == prod[3:]


class FakeReplay:
    """Stands in for `exit_mark_clock.Replay`: records whether the cap was on."""

    def __init__(self, result_of):
        self.result_of = result_of
        self.capped_seen = []

    def results(self, rows):
        capped_on = getattr(SIM.junk_day_mark, "capped", False)
        self.capped_seen.append(capped_on)
        return {k: self.result_of(r, capped_on) for k, r in rows.items()}


STORED = {"signal_date": "2026-12-01", "ticker": "NVDA", "play": "Buy NVDA 150C",
          "legs": "NVDA:2027-01-15:150:C +1"}


# Mutation: the `same_legs` check is dropped, so a rebuilt-on-other-legs row reports an R.
def test_a_row_rebuilt_on_other_legs_gets_none():
    other = FakeReplay(lambda r, c: {"legs": "NVDA:2027-01-15:155:C +1", "realized_pnl_pct": "0.5"})
    assert T.replay_R({"k": STORED}, replay=other) == {"k": None}
    missing = FakeReplay(lambda r, c: None)
    assert T.replay_R({"k": STORED}, replay=missing) == {"k": None}


# Mutation: R is read from another column (e.g. `pnl_at_cap_pct`), or the cap is not installed.
def test_r_is_the_books_realized_pnl_pct_under_the_cap():
    rp = FakeReplay(lambda r, c: {"legs": r["legs"], "realized_pnl_pct": "0.25",
                                  "pnl_at_cap_pct": "0.9"})
    assert T.replay_R({"k": STORED}, capped=True, replay=rp) == {"k": 0.25}
    assert T.replay_R({"k": STORED}, capped=False, replay=rp) == {"k": 0.25}
    assert rp.capped_seen == [True, False]


# Mutation: the supplier replays only under the cap (no production replay to
# test reproduction against), or drops a row with no book record.
def test_capped_r_for_replays_under_both_marks_and_flags_rows_with_no_record():
    rp = FakeReplay(lambda r, c: {"legs": r["legs"],
                                  "realized_pnl_pct": "-0.2" if c else "-0.1"})
    rows = [{"key": "a"}, {"key": "b"}]
    recs = {"a": {"t": SimpleNamespace(row=STORED)}}
    assert T.capped_R_for(rows, recs, replay=rp) == {
        "a": {"R_prod": -0.1, "R_capped": -0.2}, "b": {"R_prod": None, "R_capped": None}}
    assert sorted(rp.capped_seen) == [False, True]
