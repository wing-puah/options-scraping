"""Mechanics tests for `operator_read`, on SYNTHETIC fixtures only.

Each test names, in a comment above it, the one-step mutation it must fail
under (research/pre-registrations/f4_deployment/operator_read.md, Required
mechanics tests). No journal row enters a test: every ticker, play and fill
below is invented. The journal files, the look log and the verdict file all
live under tmp_path.
"""
from __future__ import annotations

import csv
import json
from datetime import date, timedelta

import numpy as np
import pytest

from scripts.backtest.shared.identity import identity_key
from scripts.backtest_study.f4_deployment import operator_read as OR
from scripts.backtest_study.lib import confidence_sequence as CS

FRESH = "2099-12-31"
TRADE_COLS = ["date", "ticker", "action", "signal_date", "ac_play", "match_confidence"]
BOOK_COLS = ["as_of_date", "ticker", "snapshot_utc", "conid_key", "generation"]


def weekdays(n: int, start: str = "2026-12-14") -> list[str]:
    out, d = [], date.fromisoformat(start)
    while len(out) < n:
        if d.weekday() < 5:
            out.append(d.isoformat())
        d += timedelta(days=1)
    return out


def plus(d: str, k: int) -> str:
    return (date.fromisoformat(d) + timedelta(days=k)).isoformat()


def mk(d, ticker, R, play=None, pending=False, tier="C", source="real"):
    play = play or f"buy {ticker} synthetic play"
    return dict(date=d, ticker=ticker, ident=identity_key(d, ticker, play),
                key=f"{d}|{ticker}|{play}", R=R, pending=pending, source=source,
                tier=tier, structure="long_call", play=play)


def opened(row, fill, conf="EXACT", action="OPEN", play=None):
    return dict(date=fill, ticker=row["ticker"], action=action, signal_date=row["date"],
                ac_play=play if play is not None else row["play"], match_confidence=conf)


def snap(as_of, tickers, utc=None, generation=1):
    utc = f"{as_of}T22:00:00+00:00" if utc is None else utc
    return [dict(as_of_date=as_of, ticker=t, snapshot_utc=utc, conid_key=f"{t}-c1",
                 generation=str(generation)) for t in tickers]


def write(path, cols, rows):
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    return path


def world(n_dates=40, effect=0.0, spread=0.3, seed=3, n_other=3, start="2026-12-14",
          effects=None):
    """`n_dates` dates; on each, one TAKEN row (filled next session) and
    `n_other` passed-over rows. Every date has a fresh snapshot listing a
    hedge ticker no play uses."""
    rng = np.random.default_rng(seed)
    dates = weekdays(n_dates + 5, start)
    rows, trades, book = [], [], []
    for i, d in enumerate(dates[:n_dates]):
        e = effects[i] if effects is not None else effect
        t = mk(d, f"QT{i}", e + spread * rng.standard_normal())
        rows.append(t)
        trades.append(opened(t, dates[i + 1]))
        for j in range(n_other):
            rows.append(mk(d, f"QN{i}x{j}", spread * rng.standard_normal()))
        book += snap(d, ["QHEDGE"])
    book += snap(plus(dates[-1], 20), ["QHEDGE"])   # C well past every date
    return rows, trades, book, dates


def journal(tmp_path, trades, book):
    return (write(tmp_path / "trades.csv", TRADE_COLS, trades),
            write(tmp_path / "open_book.csv", BOOK_COLS, book))


def go(tmp_path, rows, trades, book, dates, min_count=5, today="2027-02-01", **kw):
    tp, bp = journal(tmp_path, trades, book)
    kw.setdefault("era_ok", True)
    kw.setdefault("sessions", dates)
    return OR.run(rows, today, trades_path=tp, open_book_path=bp, analysis_dates=dates,
                  state_path=tmp_path / "state.json", cache_fn=lambda: {"n_files": 7}, verdict_path=tmp_path / "v.json",
                  looks_path=tmp_path / "looks.jsonl", min_count=min_count,
                  emission_fn=lambda: {"exists": True, "newest": FRESH, "export_date": FRESH},
                  capped_fn=lambda rows, recs: {}, **kw)


def labelled_of(rows, trades, book, dates):
    return OR.label_rows(rows, trades, book, dates, dates)


def obs_of(lab, c="2099-01-01", dates=()):
    return OR.observations(lab, lambda d: OR.labels_final(d, c, list(dates)))


def test_registered_constants():
    assert (OR.START, OR.SUNSET, OR.ALPHA, OR.T_STAR, OR.REF_EFFECT) == \
        ("2026-12-10", "2028-12-10", 0.05, 75, 0.25)
    assert (OR.STOP_AFTER_DAYS, OR.SNAPSHOT_MAX_AGE_DAYS) == (45, 7)
    assert (OR.G5_START, OR.G5_END, OR.G5_BLOCK, OR.G5_BLOCK_SHORT, OR.G5_SEQ_LEN, OR.G5_N) == \
        ("2026-08-28", "2026-11-25", 5, 3, 150, 1000)
    assert OR.G5_LADDER == (30, 50, 75) and OR.MIN_COUNT in OR.G5_LADDER
    assert OR.VERDICT_JSON.name == "operator_read-verdict.json"
    assert OR.LOOKS_JSONL.name == "operator_read-looks.jsonl"
    assert abs(CS.rho_for(OR.ALPHA, OR.T_STAR) - 0.3253) < 5e-4


# Mutation: LATE rows join TAKEN.
def test_late_fill_is_in_neither_arm():
    d = weekdays(5)
    t, n = mk(d[0], "QA", 5.0), mk(d[0], "QB", 0.0)
    on_time, late = mk(d[1], "QC", 1.0), mk(d[1], "QD", 0.0)
    trades = [opened(t, d[2]), opened(on_time, d[2])]       # t: two sessions late
    lab = labelled_of([t, n, on_time, late], trades, snap(d[0], ["QZ"]) + snap(d[1], ["QZ"]), d)
    labels = {r["ticker"]: r["label"] for r in lab["rows"]}
    assert labels == {"QA": OR.LATE, "QB": OR.NOT_TAKEN, "QC": OR.TAKEN, "QD": OR.NOT_TAKEN}
    o = obs_of(lab, dates=d)
    assert [x for _d, x, *_ in o["obs"]] == [1.0]
    assert o["counts"]["late"] == 1


# Mutation: the bound follows the next ANALYSIS date (a missed scrape widens it).
def test_first_session_ignores_a_missed_scrape():
    sessions = ["2027-03-01", "2027-03-02", "2027-03-03"]       # Mon, Tue, Wed traded
    assert OR.first_session_after("2027-03-01", sessions) == "2027-03-02"
    d = mk("2027-03-01", "QA", 1.0)
    n = mk("2027-03-01", "QB", 0.0)
    analysis = ["2027-03-01", "2027-03-03"]                       # no Tuesday analysis
    lab = OR.label_rows([d, n], [opened(d, "2027-03-03")], snap("2027-03-01", ["QZ"]),
                        sessions, analysis)
    assert {r["ticker"]: r["label"] for r in lab["rows"]}["QA"] == OR.LATE


def test_first_session_after_a_friday_signal_and_a_holiday():
    sessions = ["2027-03-26", "2027-03-29", "2027-04-01", "2027-04-05"]
    assert OR.first_session_after("2027-03-26", sessions) == "2027-03-29"    # Fri -> Mon
    assert OR.first_session_after("2027-04-01", sessions) == "2027-04-05"    # Good Friday
    assert OR.first_session_after("2027-04-05", sessions) == "2027-04-06"    # past the cache
    assert OR.first_session_after("2027-04-09", []) == "2027-04-12"          # Fri, no cache


# Mutation: any joined journal row makes it TAKEN (OVERLAY and NONE included).
def test_overlay_and_none_never_take():
    d = weekdays(4)
    a, b, c = mk(d[0], "QA", 1.0), mk(d[0], "QB", 0.0), mk(d[0], "QC", 0.0)
    trades = [opened(a, d[1], conf="OVERLAY"), opened(b, d[1], conf="NONE")]
    lab = labelled_of([a, b, c], trades, snap(d[0], ["QZ"]), d)
    assert all(r["label"] == OR.NOT_TAKEN for r in lab["rows"])


# Mutation: CLOSE or ROLL rows count.
def test_only_open_counts():
    d = weekdays(4)
    a, b, c = mk(d[0], "QA", 1.0), mk(d[0], "QB", 0.0), mk(d[0], "QC", 0.0)
    trades = [opened(a, d[1], action="CLOSE"), opened(b, d[1], action="ROLL")]
    lab = labelled_of([a, b, c], trades, snap(d[0], ["QZ"]), d)
    assert all(r["label"] == OR.NOT_TAKEN for r in lab["rows"])


# Mutation: HELD is read from the last trades.csv row.
def test_held_comes_from_the_newest_snapshot_on_or_before_d():
    d = weekdays(12)
    old = mk(d[0], "QH", 0.2)             # opened long ago; expired with no CLOSE row
    t, held, gone, new = (mk(d[8], "QT", 1.0), mk(d[8], "QH", 0.3), mk(d[8], "QG", 0.0),
                          mk(d[8], "QN", 0.0))
    trades = [opened(old, d[1]), opened(t, d[9])]
    book = (snap(d[5], ["QH", "QG"]) + snap(d[7], ["QX"])        # newest date <= D: QX only
            + snap(d[9], ["QN"]))                                   # after D: ignored
    lab = OR.label_rows([t, held, gone, new], trades, book, d, d)
    labels = {r["ticker"]: r["label"] for r in lab["rows"]}
    assert labels == {"QT": OR.TAKEN, "QH": OR.NOT_TAKEN, "QG": OR.NOT_TAKEN, "QN": OR.NOT_TAKEN}
    book2 = book + snap(d[8], ["QH"])
    lab2 = OR.label_rows([t, held, gone, new], trades, book2, d, d)
    assert {r["ticker"]: r["label"] for r in lab2["rows"]}["QH"] == OR.HELD


def test_partial_rerun_snapshot_keeps_an_untouched_position_held():
    d = weekdays(4)
    t, h, n = mk(d[1], "QT", 1.0), mk(d[1], "QH", 0.0), mk(d[1], "QN", 0.0)
    book = (snap(d[1], ["QH", "QX"], utc="run1")
            + snap(d[1], ["QX"], utc="run2", generation=2))      # re-run re-marks QX only
    lab = OR.label_rows([t, h, n], [opened(t, d[2])], book, d, d)
    assert {r["ticker"]: r["label"] for r in lab["rows"]}["QH"] == OR.HELD


def test_blank_snapshot_utc_rows_do_not_merge_into_one_book():
    d = weekdays(6)
    t, h, n = mk(d[4], "QT", 1.0), mk(d[4], "QH", 0.0), mk(d[4], "QN", 0.0)
    book = snap(d[1], ["QH"], utc="") + snap(d[3], ["QX"], utc="")
    lab = OR.label_rows([t, h, n], [opened(t, d[5])], book, d, d)
    assert {r["ticker"]: r["label"] for r in lab["rows"]}["QH"] == OR.NOT_TAKEN


# Mutation: HELD rows join NOT TAKEN.
def test_held_not_taken_is_in_neither_arm():
    d = weekdays(4)
    t, n, h = mk(d[0], "QT", 1.0), mk(d[0], "QN", 0.0), mk(d[0], "QH", -9.0)
    lab = labelled_of([t, n, h], [opened(t, d[1])], snap(d[0], ["QH"]), d)
    o = obs_of(lab, dates=d)
    assert [x for _d, x, *_ in o["obs"]] == [1.0]
    assert o["counts"]["held"] == 1


# Mutation: a stale snapshot is used.
def test_snapshot_older_than_seven_days_gives_no_observation():
    d = weekdays(12)
    t, n = mk(d[9], "QT", 1.0), mk(d[9], "QN", 0.0)
    book = snap(plus(d[9], -8), ["QZ"])
    lab = labelled_of([t, n], [opened(t, d[10])], book, d)
    o = obs_of(lab, dates=d)
    assert o["obs"] == [] and o["counts"]["no_snapshot_dates"] == 1
    lab7 = labelled_of([t, n], [opened(t, d[10])], snap(plus(d[9], -7), ["QZ"]), d)
    assert len(obs_of(lab7, dates=d)["obs"]) == 1


# Mutation: the only other book row on that ticker and date becomes TAKEN.
def test_unpriced_taken_play_joins_nothing():
    d = weekdays(4)
    other_play, n = mk(d[0], "QA", 2.0, play="sell QA put spread"), mk(d[0], "QB", 0.0)
    trades = [dict(date=d[1], ticker="QA", action="OPEN", signal_date=d[0],
                   ac_play="buy QA call", match_confidence="EXACT")]
    lab = labelled_of([other_play, n], trades, snap(d[0], ["QZ"]), d)
    assert lab["unpriced"] == 1
    assert all(r["label"] == OR.NOT_TAKEN for r in lab["rows"])


# Mutation: the date filter is removed.
def test_rows_before_start_are_out():
    early = ["2026-12-08", "2026-12-09"]
    d = early + weekdays(3)
    t, n = mk("2026-12-09", "QT", 1.0), mk("2026-12-09", "QN", 0.0)
    t2, n2 = mk(d[2], "QU", 1.0), mk(d[2], "QM", 0.0)
    trades = [opened(t, d[2]), opened(t2, d[3])]
    lab = labelled_of([t, n, t2, n2], trades, snap("2026-12-09", ["QZ"]) + snap(d[2], ["QZ"]), d)
    assert all(r["date"] >= OR.START for r in lab["rows"])
    assert len(lab["rows"]) == 2


# Mutation: a date with no TAKEN row enters with a zero.
def test_date_with_no_taken_row_gives_no_observation():
    d = weekdays(5)
    t, n = mk(d[0], "QT", 1.0), mk(d[0], "QN", 0.0)
    x1, x2 = mk(d[1], "QX", 3.0), mk(d[1], "QY", 3.0)
    lab = labelled_of([t, n, x1, x2], [opened(t, d[1])], snap(d[0], ["QZ"]) + snap(d[1], ["QZ"]), d)
    o = obs_of(lab, dates=d)
    assert [od for od, *_ in o["obs"]] == [d[0]]


# Mutation: rows are pooled across dates before the difference.
def test_observation_is_a_difference_of_per_date_means():
    d = weekdays(5)
    rows = [mk(d[0], "QA", 1.0), mk(d[0], "QB", 0.0), mk(d[0], "QC", 0.0), mk(d[0], "QD", 0.0),
            mk(d[1], "QE", 0.0), mk(d[1], "QF", 1.0)]
    trades = [opened(rows[0], d[1]), opened(rows[4], d[2])]
    lab = labelled_of(rows, trades, snap(d[0], ["QZ"]) + snap(d[1], ["QZ"]), d)
    o = obs_of(lab, dates=d)
    assert [x for _d, x, *_ in o["obs"]] == [1.0, -1.0]
    assert OR.run_sequence([x for _d, x, *_ in o["obs"]], 1)["mean"] == 0.0


# Mutation: X_i is NOT TAKEN minus TAKEN.
def test_sign_on_a_planted_taken_effect(tmp_path):
    rows, trades, book, dates = world(n_dates=40, effect=0.5, spread=0.05)
    lab = labelled_of(rows, trades, book, dates)
    o = obs_of(lab, dates=dates)
    xs = [x for _d, x, *_ in o["obs"]]
    assert len(xs) == 40 and np.mean(xs) == pytest.approx(0.5, abs=0.05)
    assert go(tmp_path, rows, trades, book, dates, min_count=30) == OR.SELECTS


# Mutation: pending rows are dropped and later dates still count.
def test_pending_row_ends_the_prefix():
    rows, trades, book, dates = world(n_dates=10)
    for r in rows:
        if r["date"] == dates[4] and r["ticker"].startswith("QN"):
            r["pending"] = True
            break
    o = obs_of(labelled_of(rows, trades, book, dates), dates=dates)
    assert [d for d, *_ in o["obs"]] == dates[:4]
    assert (o["stall"], o["stall_reason"]) == (dates[4], "pending row")


# Mutation: unreconciled dates count, with every row NOT TAKEN.
def test_date_whose_labels_are_not_final_ends_the_prefix():
    rows, trades, book, dates = world(n_dates=10)
    c = dates[8]                       # dates 0..6 final (3rd analysis date after D <= C)
    lab = labelled_of(rows, trades, book, dates)
    o = OR.observations(lab, lambda d: OR.labels_final(d, c, dates))
    assert [d for d, *_ in o["obs"]] == dates[:6]
    assert (o["stall"], o["stall_reason"]) == (dates[6], "labels not final")


# Mutation: C is the newest fill date.
def test_coverage_end_is_the_newest_open_book_as_of(tmp_path):
    rows, trades, book, dates = world(n_dates=6)
    c = max(r["as_of_date"] for r in book)
    trades.append(dict(opened(rows[0], plus(c, 30)), action="CLOSE"))
    go(tmp_path, rows, trades, book, dates)
    look = json.loads((tmp_path / "looks.jsonl").read_text().splitlines()[-1])
    assert look["C"] == c == OR.coverage_end(book)


# Mutation: the interval prints at t = 1.
def test_below_minimum_count_no_mean_or_interval(tmp_path, capsys):
    rows, trades, book, dates = world(n_dates=6, effect=0.5)
    tok = go(tmp_path, rows, trades, book, dates, min_count=30)
    out = capsys.readouterr().out
    assert tok == OR.STILL_OPEN
    assert "interval" not in out and "mean" not in out and "printed, never graded" not in out
    assert "counts only" in out


# Mutation: the graded interval is the latest interval only.
def test_graded_interval_is_the_running_intersection_from_min_count():
    rng = np.random.default_rng(5)
    xs = list(np.r_[rng.normal(0.8, 0.2, 20), rng.normal(-0.8, 0.2, 40)])
    seq = OR.run_sequence(xs, 10)
    steps = CS.sequence(xs, OR.ALPHA, OR.T_STAR, start=10)
    lo = max(s.lo for s in steps[9:])
    hi = min(s.hi for s in steps[9:])
    assert (seq["run_lo"], seq["run_hi"]) == (lo, hi)
    assert (seq["run_lo"], seq["run_hi"]) != (steps[-1].lo, steps[-1].hi)
    assert OR.run_sequence(xs[:9], 10)["run_lo"] is None


# Mutation: NULL prints whenever the interval holds 0.
def test_null_needs_the_interval_inside_reference():
    s = dict(t=40, run_lo=-0.1, run_hi=0.2, empty=False)
    assert OR.verdict(s, ended=False, min_count=30) == OR.NULL
    wide = dict(t=40, run_lo=-0.4, run_hi=0.3, empty=False)
    assert OR.verdict(wide, ended=False, min_count=30) == OR.STILL_OPEN
    assert OR.verdict(wide, ended=True, min_count=30) == OR.UNDERPOWERED
    assert OR.verdict(dict(t=10, run_lo=None, run_hi=None, empty=False), True, 30) == OR.LAPSED


# Mutation: an empty intersection prints READ-SELECTS or UNDERPOWERED-BY-DESIGN.
def test_empty_intersection_prints_cs_empty():
    s = dict(t=40, run_lo=0.3, run_hi=0.1, empty=True)
    assert OR.verdict(s, ended=False, min_count=30) == OR.CS_EMPTY
    assert OR.verdict(s, ended=True, min_count=30) == OR.CS_EMPTY


# Mutation: a later run replaces the stored verdict.
def test_stored_verdict_prints_first_and_is_never_replaced(tmp_path, capsys):
    stored = {"token": OR.SELECTS, "t": 31, "run_lo": 0.05, "run_hi": 0.9, "run_date": "2027-09-01"}
    (tmp_path / "v.json").write_text(json.dumps(stored))
    rows, trades, book, dates = world(n_dates=60, effect=0.0, spread=0.01)
    tok = go(tmp_path, rows, trades, book, dates, min_count=30)
    out = capsys.readouterr().out
    assert tok == OR.SELECTS
    assert out.splitlines()[0].startswith(">>> operator_read verdict of record: READ-SELECTS")
    assert "NULL (descriptive)" in out
    assert json.loads((tmp_path / "v.json").read_text()) == stored
    look = json.loads((tmp_path / "looks.jsonl").read_text().splitlines()[-1])
    assert look["token"] == OR.SELECTS


def test_first_selects_is_stored(tmp_path):
    rows, trades, book, dates = world(n_dates=40, effect=0.5, spread=0.05)
    go(tmp_path, rows, trades, book, dates, min_count=30)
    assert json.loads((tmp_path / "v.json").read_text())["token"] == OR.SELECTS


# Mutation: the sequence is recomputed silently after a re-price.
def test_reprice_lists_each_changed_date(tmp_path, capsys):
    rows, trades, book, dates = world(n_dates=8)
    go(tmp_path, rows, trades, book, dates)
    capsys.readouterr()
    for r in rows:
        if r["date"] == dates[2] and r["ticker"].startswith("QN"):
            r["R"] += 0.7
            break
    go(tmp_path, rows, trades, book, dates)
    out = capsys.readouterr().out
    assert f"changed dates {dates[2]}\n" in out
    look = json.loads((tmp_path / "looks.jsonl").read_text().splitlines()[-1])
    assert set(look) == {"run_date", "C", "prefix_end", "t", "counts", "token"}
    assert set(json.loads((tmp_path / "state.json").read_text())["obs"]) == set(dates[:8])


# Mutation: the G5 null contrasts the true labels, or draws single dates.
def test_g5_shuffles_within_date_and_resamples_blocks(monkeypatch):
    rows, trades, book, dates = world(n_dates=20, effect=5.0, spread=0.1, start="2026-09-07")
    lab = OR.label_rows(rows, trades, book, dates, dates, lo=OR.G5_START, hi=OR.G5_END)
    final = lambda d: True  # noqa: E731
    pool, n = OR.g5_pool(lab, final)
    assert n["active_dates"] == 20 and len(pool) == 20
    for _d, vals, k in pool:                         # no label survives into the pool
        assert list(vals) == sorted(vals) and k == 1

    # The true labels are never contrasted: the forward contrast is never called.
    def boom(*a, **k):
        raise AssertionError("the calibration called the labelled contrast")
    monkeypatch.setattr(OR, "date_observation", boom)
    monkeypatch.setattr(OR, "observations", boom)
    blocks = []
    real_draw = OR.draw_blocks
    monkeypatch.setattr(OR, "draw_blocks",
                        lambda m, n_, b, rng: blocks.append(b) or real_draw(m, n_, b, rng))
    res = OR.calibrate(lab, final, n_seq=20, seq_len=40, ac_shuffles=10)
    assert res["block"] == 5 and set(blocks) == {5}

    # Labels shuffled within date: k kept, the "taken" draw varies.
    rng = np.random.default_rng(0)
    xs = {round(OR.shuffled_x((0.0, 0.0, 0.0, 6.0), 1, rng), 6) for _ in range(200)}
    assert xs == {6.0, -2.0}

    # Moving blocks of consecutive dates.
    idx = OR.draw_blocks(20, 50, 5, np.random.default_rng(1))
    runs = [idx[i:i + 5] for i in range(0, 50, 5)]
    assert all(r == list(range(r[0], r[0] + 5)) for r in runs)
    assert OR.block_length(14) == 3 and OR.block_length(15) == 5


def test_g5_ladder_picks_the_first_passing_rung(monkeypatch):
    shares = {30: 0.2, 50: 0.07, 75: 0.01}
    monkeypatch.setattr(OR, "exclusion_share", lambda seqs, rung: shares[rung])
    monkeypatch.setattr(OR, "g5_pool", lambda lab, f: ([("d", (0.0, 1.0), 1)] * 6, {}))
    res = OR.calibrate({"unpriced": 0}, None, n_seq=2, seq_len=10, ac_shuffles=3)
    assert res["chosen_min_count"] == 50 and set(res["shares"]) == {"30", "50"}


# Mutation: one pooled count of rows with no R prints.
def test_rows_with_no_r_are_counted_per_arm(tmp_path, capsys):
    rows, trades, book, dates = world(n_dates=6)
    t2 = mk(dates[0], "QT2", None)
    rows += [t2, mk(dates[0], "QN9", None), mk(dates[1], "QN8", None)]
    trades.append(opened(t2, dates[1]))
    go(tmp_path, rows, trades, book, dates)
    out = capsys.readouterr().out
    assert "rows with no R: TAKEN 1, NOT TAKEN 2" in out


# Mutation: the refused run prints the contrast.
def test_refused_run_prints_no_mean(tmp_path, capsys):
    rows, trades, book, dates = world(n_dates=40, effect=0.5, spread=0.05)
    tok = go(tmp_path, rows, trades, book, dates, min_count=30, era_ok=False)
    out = capsys.readouterr().out
    assert tok == OR.REFUSED and "G1" in out
    assert "mean" not in out and "interval" not in out and "+0." not in out
    tp, bp = journal(tmp_path, trades, book)
    bp.unlink()
    tok = OR.run(rows, "2027-02-01", trades_path=tp, open_book_path=bp, analysis_dates=dates,
                 sessions=dates, state_path=tmp_path / "state.json",
                 cache_fn=lambda: {"n_files": 1}, verdict_path=tmp_path / "v.json",
                 looks_path=tmp_path / "looks.jsonl", min_count=30)
    out = capsys.readouterr().out
    assert tok == OR.REFUSED and "G2" in out and "mean" not in out


# Mutation: a per-row table prints.
def test_report_lists_no_taken_play(tmp_path, capsys):
    rows, trades, book, dates = world(n_dates=40, effect=0.5, spread=0.05)
    go(tmp_path, rows, trades, book, dates, min_count=30,
       w0_fn=lambda r: 0.01, emitted_fn=lambda: {})
    out = capsys.readouterr().out
    log = (tmp_path / "looks.jsonl").read_text()
    assert "printed, never graded" in out
    for text in (out, log):
        assert "QT" not in text and "QN" not in text and "synthetic play" not in text


def test_printed_line_failure_never_stops_the_run(tmp_path, capsys):
    rows, trades, book, dates = world(n_dates=40, effect=0.5, spread=0.05)

    def bad(r):
        raise RuntimeError(f"no bars for {r['ticker']} {r['ident']}")
    tok = go(tmp_path, rows, trades, book, dates, min_count=30, w0_fn=bad)
    out = capsys.readouterr().out
    assert tok == OR.SELECTS and "4-5: could not be computed (RuntimeError)" in out
    assert "QT" not in out and "QN" not in out


# MIN_COUNT moves only by gate G5's ladder (operator_read-g5.json, run at build).
# The run itself is never gated on that file.
def test_min_count_is_pinned_by_g5():
    assert OR.MIN_COUNT == 30


# Mutation: priced shares count unpriced taken plays in the NOT TAKEN denominator.
def test_priced_shares_are_symmetric():
    d = weekdays(4)
    t, n1, n2, n3 = (mk(d[0], "QT", 1.0), mk(d[0], "QA", 0.0), mk(d[0], "QB", 0.0),
                     mk(d[0], "QC", 0.0))
    trades = [opened(t, d[1]),
              dict(date=d[1], ticker="QU", action="OPEN", signal_date=d[0],
                   ac_play="buy QU unpriced call", match_confidence="EXACT")]
    lab = labelled_of([t, n1, n2, n3], trades, snap(d[0], ["QZ"]), d)
    o = obs_of(lab, dates=d)
    emitted = {d[0]: {identity_key(d[0], "QU", "buy QU unpriced call"),
                      identity_key(d[0], "QV", "buy QV unpriced call")}}
    line = OR.priced_shares(lab, o, lambda: emitted)
    assert "TAKEN 0.5 (unpriced taken plays 1)" in line
    assert "NOT TAKEN 0.75 (unpriced emitted plays passed over 1)" in line


# Mutation: an analysis date the backtest has not priced yet is skipped, not a stop.
def test_unpriced_analysis_date_ends_the_prefix():
    rows, trades, book, dates = world(n_dates=8)
    book_end = max(r["date"] for r in rows)
    lab = labelled_of(rows, trades, book, dates)
    o = obs_of(lab, dates=dates)
    nxt = min(a for a in dates if a > book_end)
    assert (o["stall"], o["stall_reason"]) == (nxt, "not priced yet")
    assert len(o["obs"]) == 8


def test_tier_counts_print_only_from_the_minimum_count(tmp_path, capsys):
    rows, trades, book, dates = world(n_dates=6)
    go(tmp_path, rows, trades, book, dates, min_count=30)
    assert "rows per tier and arm" not in capsys.readouterr().out
    go(tmp_path, rows, trades, book, dates, min_count=5)
    assert "rows per tier and arm" in capsys.readouterr().out


def test_unreadable_verdict_file_is_never_overwritten(tmp_path, capsys):
    (tmp_path / "v.json").write_text("{not json")
    rows, trades, book, dates = world(n_dates=40, effect=0.5, spread=0.05)
    tok = go(tmp_path, rows, trades, book, dates, min_count=30)
    out = capsys.readouterr().out
    assert tok == OR.SELECTS and "verdict file is unreadable" in out and "NOT stored" in out
    assert (tmp_path / "v.json").read_text() == "{not json"


def test_unreadable_state_file_does_not_crash(tmp_path, capsys):
    (tmp_path / "state.json").write_text("garbage")
    rows, trades, book, dates = world(n_dates=6)
    assert go(tmp_path, rows, trades, book, dates) == OR.STILL_OPEN
    assert "re-price state is unreadable" in capsys.readouterr().out


def test_journal_rows_with_unreadable_dates_are_counted(tmp_path, capsys):
    rows, trades, book, dates = world(n_dates=6)
    trades.append(dict(opened(rows[0], "not-a-date")))
    trades.append(dict(opened(rows[0], dates[1]), signal_date=""))
    go(tmp_path, rows, trades, book, dates)
    assert "journal rows with an unreadable date 2" in capsys.readouterr().out


def test_run_reaches_lapsed(tmp_path):
    rows, trades, book, dates = world(n_dates=6)
    assert go(tmp_path, rows, trades, book, dates, min_count=30, today="2029-01-01") == OR.LAPSED


def test_run_reaches_underpowered(tmp_path, capsys):
    rows, trades, book, dates = world(n_dates=40, spread=3.0, seed=11)
    tok = go(tmp_path, rows, trades, book, dates, min_count=30, today="2029-01-01")
    assert tok == OR.UNDERPOWERED and "could not see one" in capsys.readouterr().out
    assert not (tmp_path / "v.json").exists()


def test_run_reaches_null_and_stores_it(tmp_path):
    rows, trades, book, dates = world(n_dates=60, spread=0.01)
    assert go(tmp_path, rows, trades, book, dates, min_count=30) == OR.NULL
    assert json.loads((tmp_path / "v.json").read_text())["token"] == OR.NULL


def test_run_reaches_cs_empty(tmp_path):
    rows, trades, book, dates = world(n_dates=70, spread=0.01, effects=[1.0] * 30 + [-1.0] * 40)
    assert go(tmp_path, rows, trades, book, dates, min_count=30) == OR.CS_EMPTY
    assert not (tmp_path / "v.json").exists()
