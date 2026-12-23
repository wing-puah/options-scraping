"""An analysis never reads an earlier session's VIX as its own date's."""
import json
import sys
import types

import pandas as pd
import pytest

from lib import vol_snapshot as vs
from scripts.analysis_pipeline import core, fetch

D, PREV = "2026-12-22", "2026-12-21"
NAN = float("nan")
OLD = {"^VIX": 17.0, "^VIX9D": 14.83, "^VIX3M": 19.89, "^VVIX": 87.38}
NEW = {"^VIX": 21.0, "^VIX9D": 22.0, "^VIX3M": 20.0, "^VVIX": 105.0}


@pytest.fixture
def yahoo(monkeypatch, tmp_path):
    """Set what Yahoo returns: `yahoo({date: {ticker: close}})`; `.calls` counts downloads."""
    monkeypatch.setattr(vs, "_CACHE_DIR", tmp_path)
    state = types.SimpleNamespace(calls=0, frame=pd.DataFrame())

    def download(*_a, **_k):
        state.calls += 1
        return state.frame

    monkeypatch.setitem(sys.modules, "yfinance", types.SimpleNamespace(download=download))

    def serve(days):
        f = pd.DataFrame.from_dict(days, orient="index")
        f.index = pd.to_datetime(f.index)
        f.columns = pd.MultiIndex.from_product([["Close"], f.columns])
        state.frame = f

    serve.state, serve.dir = state, tmp_path
    return serve


@pytest.mark.parametrize("days", [
    {PREV: OLD},                                  # the row is not there yet
    {PREV: OLD, D: dict.fromkeys(OLD, NAN)},      # the row is there and blank
    {PREV: OLD, D: {**dict.fromkeys(OLD, NAN), "^VVIX": 90.0}},   # only VIX is late
])
def test_an_unpublished_vix_is_refused_and_not_cached(yahoo, days):
    yahoo(days)
    with pytest.raises(vs.VixNotPublished, match=f"{D}.*17.0.*{PREV}"):
        vs.fetch_vol_snapshot(D)
    assert not list(yahoo.dir.iterdir())
    yahoo({PREV: OLD, D: NEW})                    # published later: the retry sees it
    assert vs.fetch_vol_snapshot(D)["VIX"] == 21.0


def test_the_override_labels_the_older_reading_and_does_not_cache_it(yahoo):
    yahoo({PREV: OLD})
    snap = vs.fetch_vol_snapshot(D, allow_stale=True)
    assert snap["VIX"] == 17.0 and snap["as_of"] == PREV
    md = vs.vol_snapshot_md(snap, D)
    assert f"from {PREV}, not {D}" in md
    assert not list(yahoo.dir.iterdir())


def test_a_published_reading_is_cached_and_unlabelled(yahoo):
    yahoo({PREV: OLD, D: NEW})
    snap = vs.fetch_vol_snapshot(D)
    assert snap["as_of"] == D and snap["term_ratio"] == 1.05
    assert vs.fetch_vol_snapshot(D) == snap and yahoo.state.calls == 1
    assert ", not " not in vs.vol_snapshot_md(snap, D)


def test_a_partial_reading_is_used_but_asked_for_again(yahoo):
    yahoo({D: {**NEW, "^VIX3M": NAN}})
    assert "term_ratio" not in vs.fetch_vol_snapshot(D)
    yahoo({D: NEW})
    assert vs.fetch_vol_snapshot(D)["term_ratio"] == 1.05


def test_caches_written_before_the_check(yahoo):
    (yahoo.dir / f"vol_snapshot_{PREV}.json").write_text(json.dumps({"VIX": 17.0}))
    assert vs.fetch_vol_snapshot(PREV) == {"VIX": 17.0} and yahoo.state.calls == 0
    (yahoo.dir / f"vol_snapshot_{D}.json").write_text(json.dumps({"VVIX": 87.0}))   # no VIX in it
    yahoo({D: NEW})
    assert vs.fetch_vol_snapshot(D)["VIX"] == 21.0


def test_an_outage_is_still_soft(yahoo):
    assert vs.fetch_vol_snapshot(D) is None       # Yahoo returned nothing at all


@pytest.fixture
def run(monkeypatch):
    """core.main over two dates, the second with no VIX. Returns the dates that reached each step."""
    seen = types.SimpleNamespace(engine=[], written=[], allow=[])

    def fake_fetch(*, date_str, allow_stale_vix, **_k):
        seen.allow.append(allow_stale_vix)
        if date_str == D and not allow_stale_vix:
            raise vs.VixNotPublished(D, 17.0, PREV)
        return "## stocks-flow\n\nmarkdown\n"

    def engine(*_a):
        seen.engine.append(1)
        return {"plays": [{"ticker": "NVDA"}]}, "raw"

    monkeypatch.setattr(core, "get_drive_client", lambda: None)
    monkeypatch.setattr(core, "_dates_to_process", lambda a, c: [a.date] if a.date else [PREV, D])
    monkeypatch.setattr(core, "_drop_already_analysed", lambda a, t, dates, f: (dates, []))
    monkeypatch.setattr(core, "fetch_data", fake_fetch)
    monkeypatch.setattr(core, "run_engine", engine)
    monkeypatch.setattr(core, "_compute_play_scores", lambda *a: {})
    monkeypatch.setattr(core, "_load_rollup_metrics", lambda *a: {})
    monkeypatch.setattr(core, "_mech_cell", lambda d: "")
    monkeypatch.setattr(core, "_warn_if_below_targets", lambda a: None)
    monkeypatch.setattr(core, "_print_report", lambda *a, **k: None)
    monkeypatch.setattr(core, "analysis_to_rows", lambda a, d, *r, **k: [[d]])
    monkeypatch.setattr(core.sheets_client, "append_rows", lambda t, rows: seen.written.extend(rows))
    return seen


def test_the_run_stops_before_the_model_and_the_sheet(run, capsys):
    with pytest.raises(SystemExit) as e:
        core.main(["--date", D])
    assert e.value.code == 1 and run.engine == [] and run.written == []
    out = capsys.readouterr().out
    assert D in out and PREV in out and "--allow-stale-vix" in out


def test_a_late_vix_stops_only_its_own_date_but_the_run_still_fails(run):
    with pytest.raises(SystemExit) as e:
        core.main([])
    assert e.value.code == 1 and run.written == [[PREV]]


def test_the_override_reaches_the_fetch_and_writes(run):
    core.main(["--date", D, "--allow-stale-vix"])
    assert run.allow == [True] and run.written == [[D]]


def test_fetch_data_asks_for_the_dates_own_vix(monkeypatch):
    got = []

    class Stop(Exception):
        pass

    def snap(d, allow_stale=False):
        got.append((d, allow_stale))
        raise Stop

    client = types.SimpleNamespace(download_for_date=lambda *a, **k: None, file_exists=lambda *a, **k: False)
    monkeypatch.setattr(fetch, "get_drive_client", lambda: client)
    monkeypatch.setattr(fetch, "_load_rows", lambda *a, **k: [])
    monkeypatch.setattr(fetch, "fetch_vol_snapshot", snap)
    monkeypatch.setattr(fetch, "_load_counterpart_iv", lambda *a: {})
    for allow in (False, True):
        with pytest.raises(Stop):
            fetch.fetch_data(date_str=D, allow_stale_vix=allow)
    assert got == [(D, False), (D, True)]
