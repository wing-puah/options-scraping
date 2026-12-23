"""The focus briefing: arithmetic, honest gaps, and dates that cannot pass as today's."""
from datetime import date, timedelta

import pytest

from scripts import dashboard
from scripts.briefing_page import build as b


def series(px, start=date(2026, 1, 1)):
    return [((start + timedelta(days=i)).isoformat(), float(p)) for i, p in enumerate(px)]


def row(call=70, put=30, **kw):
    return {"ExtCallPremium": call, "ExtPutPremium": put, "Trades": "10", "TotalPremium": "100",
            "FinancingShare": "0.1", "IVPct": "0.5", "DaysToEarn": "30", "BiggestTrade": "x", **kw}


def note(sym="NVDA", d="2026-07-19", **kw):
    return {"date": d, "ticker": sym, "regime": "BULL + L-VOL — why <b>", "signal": "[FLOW] a\n[PRICE] b",
            "play": "bull call spread", "trigger": "Hold 100", "invalidation": "Close below 90",
            "created_datetime": f"{d} 9:30:00", **kw}


def page_data(closes=None, rollups=None, analysis=None, watch=None):
    closes = closes if closes is not None else {s: series([100 + i % 3 for i in range(200)])
                                                for s, _n in b.FOCUS + b.MARKET}
    if rollups is None:
        rollups = {d: {s: row() for s, _n in b.FOCUS} for d in ("2026-07-18", "2026-07-19")}
    if analysis is None:
        analysis = [note("MARKET"), note()]
    return b.assemble(closes, rollups, analysis, [], {}, watch, "2026-07-20")


def test_price_stats():
    p = b.price_stats(series([100] * 50 + [110]))
    assert p["d1"] == pytest.approx(0.10) and p["sma50"] == pytest.approx(100.2)
    assert p["crossed"] == "above" and p["sma200"] is None and p["d5"] == pytest.approx(0.10)
    assert b.price_stats([]) is None
    assert b.price_stats(series([100, 101]))["d5"] is None


def test_the_usual_day_leaves_out_the_day_it_is_compared_with():
    calm = [100 * (1.001 if i % 2 else 1.0) for i in range(60)]
    assert b.price_stats(series(calm + [130]))["usual"] == pytest.approx(
        b.price_stats(series(calm + [100.05]))["usual"])


def test_flow_lean_uses_time_value_and_never_invents_a_split():
    f = b.flow_stats(row(call=20, put=80, CallPremium=900, PutPremium=100))
    assert f["call_share"] == pytest.approx(0.2) and f["lean"] == "put-heavy"
    assert b.flow_stats(row(call=0, put=0))["lean"] is None
    assert b.flow_stats(None) is None
    assert [b.lean(x) for x in (0.35, 0.36, 0.64, 0.65)] == ["put-heavy", "balanced", "balanced", "call-heavy"]


def test_latest_note_takes_the_newest_run_and_knows_alphabet_has_two_tickers():
    rows = [note(d="2026-07-01"), note(d="2026-07-02", created_datetime="2026-07-03 9:30:00", play="old"),
            note(d="2026-07-02", created_datetime="2026-07-03 10:30:00", play="new"), note("GOOG")]
    assert b.latest_note(rows, "NVDA")["play"] == "new"
    assert b.latest_note(rows, "GOOGL")["ticker"] == "GOOG"
    assert b.latest_note(rows, "TSM") is None


def test_changes_are_reported_only_when_a_line_is_crossed():
    a, z = b.flow_stats(row(call=70, IVPct="0.5")), b.flow_stats(row(call=10, put=90, IVPct="0.9"))
    assert b.changes("X", None, z, a, True) == [
        "X flow went from call-heavy to put-heavy.", "X options went from normal to expensive."]
    assert b.changes("X", None, z, a, False) == ["X flow went from call-heavy to put-heavy."]
    assert b.changes("X", None, a, a, True) == []


def test_a_young_listing_gets_no_cheap_or_expensive():
    closes = {s: series([100, 101] * 11) for s, _n in b.FOCUS + b.MARKET}
    roll = {"2026-01-22": {s: row(IVPct="0.0") for s, _n in b.FOCUS}}
    html = b.fragment(page_data(closes, roll))
    assert "too little history" in html and "cheap." not in html
    assert "no 50-day average yet" in html


def test_an_old_note_carries_its_age():
    html = b.fragment(page_data(analysis=[note("MARKET", "2026-07-01"), note(d="2026-07-01")]))
    assert "18 sessions old, so it may be out of date" in html
    assert "The written market read is 18 sessions behind" in html
    assert "has not covered this name" in html


def test_regime_codes_in_words_only_when_all_are_known():
    assert b.plain("BEAR + E-VOL") == "falling, volatility expanding"
    assert b.plain("BEAR + rich IV") == "" and b.plain("") == ""


def test_text_from_the_model_is_escaped():
    html = b.fragment(page_data())
    assert "why &lt;b&gt;" in html and "why <b>" not in html


def test_price_and_flow_on_different_sessions_is_said():
    d = page_data(rollups={"2026-07-20": {}})
    assert any("Prices end 2026-07-19 and flow ends 2026-07-20" in w for w in b.warnings(d))


def test_every_source_can_be_missing():
    html = b.fragment(page_data(closes={}, analysis=[]))
    assert "The written analysis could not be read" in html and "No price for NVDA" in html
    assert "No flow file could be read" in b.fragment(page_data(rollups={}))


def test_calendar_window_and_its_published_end():
    ev = [{"date": x, "type": "cpi", "label": x} for x in ("2026-12-22", "2026-12-23", "2027-01-13", "2027-01-14")]
    assert [x["date"] for x in b.upcoming(ev, "2026-12-23")] == ["2026-12-23", "2027-01-13"]
    assert b.calendar_gaps({"cpi": "2026-12-31", "fomc": "2027-12-31", "fomc_minutes": "2026-11-27"},
                           "2026-12-23") == ["cpi"]


def test_rollups_cache_all_but_the_newest(tmp_path):
    seen = []

    def fetch(d):
        seen.append(d)
        return "Symbol,ExtCallPremium\nNVDA,1\nAAPL,2\n"

    days = ["2026-01-05", "2026-01-06", "2026-01-07"]
    for _ in range(2):
        got = b.load_rollups(n=2, folders=lambda: days, fetch=fetch, cache=tmp_path)
    assert sorted(got) == days[1:] and set(got["2026-01-07"]) == {"NVDA"}
    assert sorted(seen) == ["2026-01-06", "2026-01-07", "2026-01-07"]
    b.load_rollups(refresh=True, n=2, folders=lambda: days, fetch=fetch, cache=tmp_path)
    assert seen.count("2026-01-06") == 2


def test_a_late_yahoo_close_is_filled_but_never_replaced():
    closes = {"NVDA": series([1, 2]), "SPY": series([5, 6, 7]), "^VIX": series([9, 9])}
    extra = b.flow_closes([{"Symbol": "NVDA", "price_d": "3.5"}, {"Symbol": "SPY", "price_d": "8"},
                           {"Symbol": "TSM", "price_d": ""}])
    out, filled = b.fill_last(closes, "2026-01-03", extra)
    assert out["NVDA"][-1] == ("2026-01-03", 3.5) and filled == ["NVDA"]
    assert out["SPY"] == closes["SPY"] and out["^VIX"] == closes["^VIX"]


def test_the_sessions_owed_to_the_analysis_are_named():
    w = " ".join(b.warnings(page_data(analysis=[note("MARKET", "2026-07-18")])))
    assert "1 session behind" in w and "--date 2026-07-19" in w and "--date 2026-07-18" not in w


def test_the_bar_lists_the_page_only_once_it_exists(tmp_path):
    assert dashboard.BRIEFING_NAME == b.PAGE_NAME
    assert b.PAGE_NAME not in dashboard.site_pages(tmp_path)
    (tmp_path / b.PAGE_NAME).write_text("x")
    assert b.PAGE_NAME in dashboard.site_pages(tmp_path)
