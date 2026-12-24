"""
Tests for scripts/journal/recommend.py — the step-6 deploy-card ranker.

Offline throughout. `judge()`'s `invoke` is always stubbed (a plain callable
returning a JSON string), so nothing here spawns a `claude -p` subprocess.

`rank()`'s tier decision is MARKET-level (docs/deployment-rules.md invariant:
the ladder reads the MARKET row's regime, never a play row's own `regime`), so
every play on one `_ac_df(...)` call shares one market regime — tests that need
two different tiers side by side (Tier A vs Tier B) get there with two
DIFFERENT STRUCTURES on the same date, not two regimes on the same date.
"""
from __future__ import annotations

from datetime import date, timedelta

import pandas as pd
import pytest

from journal.lib import analysis, exit_rules
from journal.s06_recommend import (MAX_OPEN_POSITIONS, Candidate, PositionCap, Rejected,
                                   StaleAnalysis, annotate_exit_by, apply_position_cap,
                                   check_freshness, judge, rank, render)
from journal.s03_risk import BookRisk
from scripts.journal.lib import mapping as live_mapping

DATE = "2026-08-14"


def _row(ticker, play, score_total=None, trigger="", invalidation="", delta=None):
    row = {
        "date": DATE, "ticker": ticker, "play": play, "regime": "", "signal": "",
        "mech_cell": "", "horizon": "", "trigger": trigger, "invalidation": invalidation,
        "score_total": float("nan") if score_total is None else float(score_total),
    }
    if delta is not None:
        row["delta"] = delta
    return row


def _ac_df(market_regime, plays):
    rows = [{
        "date": DATE, "ticker": "MARKET", "play": "", "regime": market_regime,
        "signal": "", "mech_cell": "", "horizon": "", "trigger": "", "invalidation": "",
        "score_total": float("nan"),
    }]
    rows.extend(plays)
    return pd.DataFrame(rows)


def _empty_book() -> BookRisk:
    return BookRisk()


# --------------------------------------------------------------------------
# Part A — vetoes
# --------------------------------------------------------------------------
def test_bear_call_spread_vetoed_whatever_the_regime():
    for regime in ("RANGE + C-VOL", "BULL + L-VOL", "BEAR + E-VOL"):
        ac_df = _ac_df(regime, [_row("XOM", "Bear call spread 100/110, ~45 DTE")])
        candidates, rejected = rank(ac_df, DATE, _empty_book(), None)
        assert candidates == []
        assert len(rejected) == 1
        assert rejected[0].tier == "VETO"
        assert "bear_call_spread" in rejected[0].reason


def test_bear_h_vol_day_vetoes_everything():
    plays = [
        _row("AAA", "Bull call spread 100/110, ~50 DTE"),
        _row("BBB", "Bull put spread 90/80, 45-59 DTE"),
        _row("CCC", "Bear put spread 100/90, ~50 DTE"),
        _row("DDD", "Long put 100, ~50 DTE"),
    ]
    ac_df = _ac_df("BEAR + H-VOL", plays)
    candidates, rejected = rank(ac_df, DATE, _empty_book(), None)
    assert candidates == []  # no deploy AND no hedge candidates survive
    assert len(rejected) == 4
    assert all(r.tier == "VETO" for r in rejected)
    assert all("BEAR + H-VOL" in r.reason for r in rejected)


def test_credit_play_in_range_l_vol_vetoed():
    ac_df = _ac_df("RANGE + L-VOL", [_row("SPY", "Bull put spread 400/390, 45-59 DTE")])
    candidates, rejected = rank(ac_df, DATE, _empty_book(), None)
    assert candidates == []
    assert len(rejected) == 1
    assert rejected[0].tier == "VETO"
    assert "credit" in rejected[0].reason


# --------------------------------------------------------------------------
# Part A — tiering / ordering
# --------------------------------------------------------------------------
def test_bull_call_spread_in_range_or_evol_ranks_tier_a_above_tier_b():
    plays = [
        _row("BBB", "Bull put spread 90/80, 45-59 DTE"),   # -> Tier B
        _row("AAA", "Bull call spread 100/110, ~50 DTE"),  # -> Tier A
    ]
    ac_df = _ac_df("RANGE + E-VOL", plays)
    candidates, rejected = rank(ac_df, DATE, _empty_book(), None)
    deploy = [c for c in candidates if c.role == "deploy"]
    assert [c.ticker for c in deploy] == ["AAA", "BBB"]
    assert deploy[0].tier == "A"
    assert deploy[1].tier == "B"
    assert rejected == []


def test_score_total_never_moves_a_play_between_tiers():
    plays = [
        _row("AAA", "Bull call spread 100/110, ~50 DTE", score_total=1),    # Tier A, low score
        _row("BBB", "Bull put spread 90/80, 45-59 DTE", score_total=99),    # Tier B, high score
    ]
    ac_df = _ac_df("RANGE + E-VOL", plays)
    candidates, rejected = rank(ac_df, DATE, _empty_book(), None)
    deploy = [c for c in candidates if c.role == "deploy"]
    # Tier A stays first despite the massively lower score_total.
    assert [c.ticker for c in deploy] == ["AAA", "BBB"]
    assert deploy[0].tier == "A" and deploy[0].score_total == 1
    assert deploy[1].tier == "B" and deploy[1].score_total == 99


def test_deploy_budget_marks_top_three():
    plays = [_row(f"T{i}", "Bull call spread 100/110, ~50 DTE") for i in range(5)]
    ac_df = _ac_df("RANGE + E-VOL", plays)
    candidates, _ = rank(ac_df, DATE, _empty_book(), None)
    deploy = [c for c in candidates if c.role == "deploy"]
    assert len(deploy) == 5
    assert [c.deploy for c in deploy] == [True, True, True, False, False]


def test_duplicate_exposure_flagged():
    ac_df = _ac_df("RANGE + E-VOL", [_row("AAA", "Bull call spread 100/110, ~50 DTE")])
    book = BookRisk()
    from journal.config import PositionRisk
    book.positions.append(PositionRisk(conid_key="1", ticker="AAA", structure="open",
                                       contracts=1, position_delta=0.3, delta_notional=1000.0,
                                       delta_source="ibkr"))
    candidates, _ = rank(ac_df, DATE, book, None)
    deploy = [c for c in candidates if c.role == "deploy"]
    assert deploy[0].duplicate_exposure is True


# --------------------------------------------------------------------------
# Part A — hedge sleeve
# --------------------------------------------------------------------------
def test_hedge_sleeve_ranks_by_abs_delta_desc_not_score_total():
    plays = [
        _row("H1", "Bear put spread 100/90, ~50 DTE", score_total=90, delta=-0.10),
        _row("H2", "Long put 100, ~50 DTE", score_total=1, delta=-0.30),
    ]
    ac_df = _ac_df("RANGE + E-VOL", plays)  # not BEAR+H-VOL -> not blanket-vetoed
    candidates, rejected = rank(ac_df, DATE, _empty_book(), None)
    hedge = [c for c in candidates if c.role == "hedge"]
    # H2 has the LARGER |delta| (0.30 > 0.10) despite the much lower score_total.
    assert [c.ticker for c in hedge] == ["H2", "H1"]
    assert rejected == []  # bear structures cleared §1, so they're hedge-eligible


def test_hedge_candidates_never_appear_in_deploy_set():
    plays = [_row("H1", "Bear put spread 100/90, ~50 DTE", delta=-0.10)]
    ac_df = _ac_df("RANGE + E-VOL", plays)
    candidates, rejected = rank(ac_df, DATE, _empty_book(), None)
    assert [c.role for c in candidates] == ["hedge"]
    assert not any(c.deploy for c in candidates)
    assert rejected == []


# --------------------------------------------------------------------------
# Part B — the judgment call, structural guards
# --------------------------------------------------------------------------
def test_fabricated_ticker_in_response_is_dropped_with_warning():
    ac_df = _ac_df("RANGE + E-VOL", [_row("AAA", "Bull call spread 100/110, ~50 DTE",
                                          trigger="SPY closes above 450")])
    candidates, _ = rank(ac_df, DATE, _empty_book(), None)

    import json

    def stub_invoke(_prompt):
        return json.dumps({
            "candidates": [
                {"ticker": "AAA", "trigger_fired": "yes", "trigger_note": "ok",
                 "alt_more_likely": "no", "alt_note": ""},
                {"ticker": "ZZZZ", "trigger_fired": "yes", "trigger_note": "fabricated",
                 "alt_more_likely": "no", "alt_note": ""},
            ],
            "hedge": [], "hedge_pick": None, "hedge_pick_note": "",
        })

    result = judge(candidates, "context text", invoke=stub_invoke)
    assert result["ran"] is True
    assert "ZZZZ" in result["dropped_tickers"]
    assert any("ZZZZ" in w for w in result["warnings"])
    # The real candidate's verdict WAS applied.
    aaa = next(c for c in candidates if c.ticker == "AAA")
    assert aaa.trigger_verdict == "yes"


def test_stubbed_response_promoting_a_vetoed_play_does_not_change_ordering():
    plays = [
        _row("VETO1", "Bear call spread 100/110, ~45 DTE"),   # -> VETO, never a survivor
        _row("AAA", "Bull call spread 100/110, ~50 DTE"),     # -> Tier A, survivor
        _row("BBB", "Bull put spread 90/80, 45-59 DTE"),      # -> Tier B, survivor
    ]
    ac_df = _ac_df("RANGE + E-VOL", plays)
    candidates, rejected = rank(ac_df, DATE, _empty_book(), None)
    before_order = [c.ticker for c in candidates]
    assert "VETO1" not in before_order
    assert any(r.ticker == "VETO1" and r.tier == "VETO" for r in rejected)

    import json

    def stub_invoke(_prompt):
        # Model tries to resurrect the vetoed ticker and give it a verdict.
        return json.dumps({
            "candidates": [
                {"ticker": "VETO1", "trigger_fired": "yes", "trigger_note": "promote me",
                 "alt_more_likely": "no", "alt_note": ""},
                {"ticker": "BBB", "trigger_fired": "yes", "trigger_note": "fine",
                 "alt_more_likely": "no", "alt_note": ""},
            ],
            "hedge": [], "hedge_pick": None, "hedge_pick_note": "",
        })

    result = judge(candidates, "context text", invoke=stub_invoke)
    assert "VETO1" in result["dropped_tickers"]
    # Ordering (and membership) of the Part-A candidate list is byte-identical.
    assert [c.ticker for c in candidates] == before_order
    assert all(c.ticker != "VETO1" for c in candidates)
    # The real survivor's tier/deploy flags are untouched by the annotation pass.
    bbb = next(c for c in candidates if c.ticker == "BBB")
    assert bbb.tier == "B"
    assert bbb.trigger_verdict == "yes"  # annotation applied, ordering/tier not


def test_no_survivors_short_circuits_without_invoking():
    called = {"n": 0}

    def stub_invoke(_prompt):
        called["n"] += 1
        return "{}"

    result = judge([], "context", invoke=stub_invoke)
    assert result["ran"] is False
    assert called["n"] == 0


# --------------------------------------------------------------------------
# Part C — render()
# --------------------------------------------------------------------------
def test_no_llm_path_renders_a_complete_card():
    plays = [
        _row("AAA", "Bull call spread 100/110, ~50 DTE"),
        _row("BBB", "Bear call spread 90/80, ~45 DTE"),
    ]
    ac_df = _ac_df("RANGE + E-VOL", plays)
    candidates, rejected = rank(ac_df, DATE, _empty_book(), None)
    card = render(candidates, rejected, None, date=DATE, source="sheets", net_liq=None)
    assert card.startswith(f"# Deploy card — {DATE}")
    assert "## Deploy set" in card
    assert "## Hedge sleeve" in card
    assert "## Rejected" in card
    assert "## Judgment call" in card
    assert "**Not run**" in card
    assert "AAA" in card
    assert "BBB" in card  # vetoed, still visible


def test_rendered_card_contains_v3_v4_caveat():
    ac_df = _ac_df("RANGE + E-VOL", [_row("AAA", "Bull call spread 100/110, ~50 DTE")])
    candidates, rejected = rank(ac_df, DATE, _empty_book(), None)
    card = render(candidates, rejected, None, date=DATE)
    assert "v4 transfer is not yet validated" in card
    assert "not comparable" in card


def test_render_shows_judgment_ran_and_dropped_tickers():
    ac_df = _ac_df("RANGE + E-VOL", [_row("AAA", "Bull call spread 100/110, ~50 DTE")])
    candidates, rejected = rank(ac_df, DATE, _empty_book(), None)

    import json

    def stub_invoke(_prompt):
        return json.dumps({
            "candidates": [{"ticker": "AAA", "trigger_fired": "unknown", "trigger_note": "",
                            "alt_more_likely": "no", "alt_note": ""}],
            "hedge": [], "hedge_pick": None, "hedge_pick_note": "",
        })

    judgment = judge(candidates, "ctx", invoke=stub_invoke)
    card = render(candidates, rejected, judgment, date=DATE)
    assert "Ran." in card


def test_dataclasses_importable_and_shaped():
    # Cheap smoke test that the two record types carry the fields render()/judge()
    # depend on -- guards against an accidental field rename in one place only.
    c = Candidate(ticker="X", play="p", structure="bull_call_spread", market_regime="RANGE",
                  tier="A", tier_partial=False, tier_reason="r", score_total=None,
                  horizon="", trigger="", invalidation="", alternative_interpretation="",
                  role="deploy")
    assert c.deploy is False and c.demoted is False
    r = Rejected(ticker="Y", play="p", structure="bear_call_spread", market_regime="RANGE",
                 tier="VETO", reason="r")
    assert r.score_total is None


# --------------------------------------------------------------------------
# PART 0 -- the time bound
#
# Two refusals live in check_freshness and only ONE of them is overridable.
# Staleness is a judgement call about actionability; a session dated AFTER the
# as-of date is lookahead, and --allow-stale must never reach it.
# --------------------------------------------------------------------------
def test_freshness_passes_inside_the_bound():
    days, note = check_freshness("2026-08-14", "2026-08-15")
    assert days == 1 and note == ""


def test_freshness_passes_at_exactly_the_bound():
    days, note = check_freshness("2026-08-05", "2026-08-15", max_age_days=10)
    assert days == 10 and note == ""


def test_freshness_refuses_one_day_past_the_bound():
    with pytest.raises(StaleAnalysis, match="past the 10-day bound"):
        check_freshness("2026-08-04", "2026-08-15", max_age_days=10)


def test_allow_stale_builds_the_card_but_says_so():
    days, note = check_freshness("2026-08-04", "2026-08-15", max_age_days=10,
                                 allow_stale=True)
    assert days == 11
    assert "allow-stale" in note and "11 days" in note


def test_a_session_after_the_as_of_date_is_refused_even_with_allow_stale():
    """Lookahead, not staleness: the card would rank plays that had not been
    published yet. There is no legitimate version of this request."""
    with pytest.raises(StaleAnalysis, match="lookahead"):
        check_freshness("2026-08-20", "2026-08-15", allow_stale=True)


def test_an_undateable_session_is_refused_rather_than_assumed_fresh():
    with pytest.raises(StaleAnalysis):
        check_freshness("not-a-date", "2026-08-15", allow_stale=True)


def test_staleness_counts_calendar_days_across_a_weekend():
    # 2026-08-14 is a Friday; the following Monday is 3 calendar days later.
    assert analysis.staleness_days("2026-08-14", "2026-08-17") == 3


# --------------------------------------------------------------------------
# Lookahead: the analysis date picker
# --------------------------------------------------------------------------
def _dated(*dates):
    return pd.DataFrame([{"date": d, "ticker": "AAA", "play": "p"} for d in dates])


def test_latest_date_on_or_before_never_returns_a_future_session():
    df = _dated("2026-08-10", "2026-08-12", "2026-08-20")
    assert analysis.latest_date_on_or_before(df, "2026-08-14") == "2026-08-12"


def test_latest_date_on_or_before_is_inclusive():
    """Today's analysis is exactly what tomorrow's open is planned from -- the
    deliberate difference from candidate_signal_dates, which excludes it."""
    df = _dated("2026-08-10", "2026-08-12")
    assert analysis.latest_date_on_or_before(df, "2026-08-12") == "2026-08-12"


def test_latest_date_on_or_before_returns_none_when_everything_is_newer():
    df = _dated("2026-08-20")
    assert analysis.latest_date_on_or_before(df, "2026-08-14") is None


def test_latest_date_stays_unbounded():
    """s02_reconcile.py describes fills that already happened and needs the real
    maximum -- adding a bound here would be a silent behaviour change for it."""
    df = _dated("2026-08-10", "2026-08-20")
    assert analysis.latest_date(df) == "2026-08-20"


# --------------------------------------------------------------------------
# The card's provenance banners
# --------------------------------------------------------------------------
def test_render_without_the_new_kwargs_is_unchanged():
    """scripts/backtest_study/lib/live_select.py imports this module directly; a
    required parameter here would break the research tier."""
    ac_df = _ac_df("RANGE + E-VOL", [_row("AAA", "Bull call spread 100/110, ~50 DTE")])
    candidates, rejected = rank(ac_df, DATE, _empty_book(), None)
    card = render(candidates, rejected, None, date=DATE)
    assert "as of" not in card
    assert "NOT evaluated" not in card


def test_render_states_plainly_when_the_book_was_not_evaluable():
    """rank() stamps duplicate_exposure=False off an empty book, which reads as
    'checked and clear'. The card must say it was not checked at all."""
    card = render([], [], None, date=DATE, as_of="2026-08-15",
                  staleness_days=1, book_evaluable=False)
    assert "NOT evaluated" in card
    assert "UNKNOWN, not clear" in card


def test_render_shows_the_session_and_as_of_provenance():
    card = render([], [], None, date=DATE, as_of="2026-08-15", staleness_days=1)
    assert f"Session {DATE}" in card and "as of 2026-08-15" in card


def test_render_pluralises_the_age_and_handles_same_day():
    same = render([], [], None, date=DATE, as_of=DATE, staleness_days=0)
    assert "same day" in same
    two = render([], [], None, date=DATE, as_of="2026-08-16", staleness_days=2)
    assert "2 days old" in two


def test_render_carries_the_stale_override_banner():
    card = render([], [], None, date=DATE, as_of="2026-08-30",
                  staleness_days=16, stale_note="**--allow-stale**: reconstruction")
    assert "--allow-stale" in card


# --------------------------------------------------------------------------
# Part C — reserves: candidates past the §0 budget render compact, not the
# full deploy block. The split is render()-only; rank() must still return
# every survivor untouched.
# --------------------------------------------------------------------------
def _candidate(ticker, *, deploy=True, role="deploy", tier="A",
              score_total=None, duplicate_exposure=False) -> Candidate:
    return Candidate(
        ticker=ticker, play=f"play text for {ticker}", structure="bull_call_spread",
        market_regime="RANGE + E-VOL", tier=tier, tier_partial=False, tier_reason="r",
        score_total=score_total, horizon="", trigger=f"trigger for {ticker}",
        invalidation=f"invalidation for {ticker}", alternative_interpretation="",
        role=role, reasons=["structure=bull_call_spread"],
        duplicate_exposure=duplicate_exposure, deploy=deploy)


def test_reserve_candidates_render_compact_not_the_full_deploy_block():
    plays = [
        _row("AAA", "Bull call spread 100/110, ~50 DTE", score_total=100,
            trigger="TRIGGER-AAA", invalidation="INVALID-AAA"),
        _row("BBB", "Bull call spread 100/110, ~50 DTE", score_total=90,
            trigger="TRIGGER-BBB", invalidation="INVALID-BBB"),
        _row("CCC", "Bull call spread 100/110, ~50 DTE", score_total=80,
            trigger="TRIGGER-CCC", invalidation="INVALID-CCC"),
        _row("DDD", "Bull call spread 100/110, ~50 DTE", score_total=70,
            trigger="TRIGGER-DDD", invalidation="INVALID-DDD"),
    ]
    ac_df = _ac_df("RANGE + E-VOL", plays)
    candidates, rejected = rank(ac_df, DATE, _empty_book(), None)
    deploy = [c for c in candidates if c.role == "deploy"]
    assert [c.deploy for c in deploy] == [True, True, True, False]  # DDD is the reserve

    card = render(candidates, rejected, None, date=DATE)
    assert "### Reserve" in card
    before, after = card.split("### Reserve", 1)

    # DDD's ticker is named in the compact reserve section, but none of its
    # detail lines (trigger/invalidation) appear anywhere on the card.
    assert "DDD" in after
    assert "DDD" not in before
    assert "TRIGGER-DDD" not in card
    assert "INVALID-DDD" not in card

    # The three budgeted picks keep their full detail block, ABOVE the
    # reserve section.
    for tag in ("TRIGGER-AAA", "INVALID-AAA", "TRIGGER-BBB", "INVALID-BBB",
               "TRIGGER-CCC", "INVALID-CCC"):
        assert tag in before


def test_rank_still_returns_every_survivor_reserve_data_not_dropped():
    """The reserve/deploy split is presentational (render()-only). rank()
    itself must still return every survivor with its data intact -- nothing
    is dropped from the candidate list or from what s07_recwriter would
    persist off it."""
    plays = [
        _row("AAA", "Bull call spread 100/110, ~50 DTE", score_total=100,
            trigger="TRIGGER-AAA", invalidation="INVALID-AAA"),
        _row("BBB", "Bull call spread 100/110, ~50 DTE", score_total=90,
            trigger="TRIGGER-BBB", invalidation="INVALID-BBB"),
        _row("CCC", "Bull call spread 100/110, ~50 DTE", score_total=80,
            trigger="TRIGGER-CCC", invalidation="INVALID-CCC"),
        _row("DDD", "Bull call spread 100/110, ~50 DTE", score_total=70,
            trigger="TRIGGER-DDD", invalidation="INVALID-DDD"),
    ]
    ac_df = _ac_df("RANGE + E-VOL", plays)
    candidates, rejected = rank(ac_df, DATE, _empty_book(), None)
    deploy = [c for c in candidates if c.role == "deploy"]
    assert len(deploy) == 4
    assert rejected == []
    ddd = next(c for c in deploy if c.ticker == "DDD")
    assert ddd.deploy is False
    assert ddd.tier == "A"
    assert ddd.trigger == "TRIGGER-DDD"
    assert ddd.invalidation == "INVALID-DDD"


def test_reserve_section_absent_when_there_are_no_reserves():
    plays = [
        _row("AAA", "Bull call spread 100/110, ~50 DTE"),
        _row("BBB", "Bull call spread 100/110, ~50 DTE"),
    ]
    ac_df = _ac_df("RANGE + E-VOL", plays)
    candidates, rejected = rank(ac_df, DATE, _empty_book(), None)
    assert all(c.deploy for c in candidates if c.role == "deploy")
    card = render(candidates, rejected, None, date=DATE)
    assert "### Reserve" not in card
    assert "REPLACES a budgeted pick" not in card


def test_reserve_section_prose_present_when_reserves_exist():
    plays = [_row(f"T{i}", "Bull call spread 100/110, ~50 DTE") for i in range(4)]
    ac_df = _ac_df("RANGE + E-VOL", plays)
    candidates, rejected = rank(ac_df, DATE, _empty_book(), None)
    card = render(candidates, rejected, None, date=DATE)
    assert "### Reserve — 1 NOT for deployment" in card
    assert "REPLACES a budgeted pick" in card
    assert "never a fourth position" in card


def test_render_works_with_book_omitted_entirely():
    """scripts/backtest_study/lib/live_select.py imports render() directly and
    never passes book= -- the live_select import path must keep working."""
    ac_df = _ac_df("RANGE + E-VOL", [_row("AAA", "Bull call spread 100/110, ~50 DTE")])
    candidates, rejected = rank(ac_df, DATE, _empty_book(), None)
    card = render(candidates, rejected, None, date=DATE)  # no book kwarg at all
    assert card.startswith(f"# Deploy card — {DATE}")
    assert "## Deploy set" in card
    assert "AAA" in card


# --------------------------------------------------------------------------
# Part C — _book_concentration: the advisory book census
# --------------------------------------------------------------------------
def _position(ticker, delta_notional=None, key=None):
    from journal.config import PositionRisk
    return PositionRisk(conid_key=key or ticker, ticker=ticker, structure="open",
                        contracts=1, delta_notional=delta_notional)


def _book_with(positions=None, unpriced=None) -> BookRisk:
    return BookRisk(positions=positions or [], unpriced=unpriced or [])


def test_book_concentration_not_evaluated_says_unknown_not_clear():
    """Mirrors test_render_states_plainly_when_the_book_was_not_evaluable's
    assertion style for the SAME invariant applied to this new block: an
    unevaluated book must read as unknown, never as clear."""
    book = _book_with([_position("AAA", 1000.0)])
    card = render([], [], None, date=DATE, book_evaluable=False, book=book)
    assert "**Book concentration:** not evaluated" in card
    assert "UNKNOWN, not clear" in card
    # The book itself must not leak through an "unevaluated" block.
    assert "AAA" not in card


def test_book_concentration_not_evaluated_when_book_is_none_even_if_evaluable_true():
    card = render([], [], None, date=DATE, book_evaluable=True, book=None)
    assert "**Book concentration:** not evaluated" in card


def test_book_concentration_warns_when_every_priced_position_is_long():
    book = _book_with([_position("AAA", 1000.0), _position("BBB", 500.0)])
    card = render([], [], None, date=DATE, book=book)
    assert "Every priced position points the same way" in card


def test_book_concentration_no_warning_on_a_mixed_book():
    book = _book_with([_position("AAA", 1000.0), _position("BBB", -500.0)])
    card = render([], [], None, date=DATE, book=book)
    assert "Every priced position points the same way" not in card


def test_book_concentration_no_warning_with_only_one_position():
    book = _book_with([_position("AAA", 1000.0)])
    card = render([], [], None, date=DATE, book=book)
    assert "Every priced position points the same way" not in card


def test_book_concentration_warns_on_an_all_short_book_too():
    """The same-direction warning is SYMMETRIC. An all-short book is the same
    failure as an all-long one -- N positions that rise and fall together --
    and the check was one-sided when first written. The v4 book being
    long-only by construction is a fact about today's ladder, not a licence to
    warn in one direction only; a hedge sleeve flips the sign."""
    book = _book_with([_position("AAA", -1000.0), _position("BBB", -500.0)])
    card = render([], [], None, date=DATE, book=book)
    assert "Every priced position points the same way" in card
    assert "2 short positions in one direction" in card


def test_book_concentration_flags_an_already_open_ticker_for_a_budgeted_pick():
    book = _book_with([_position("AAA", 1000.0)])
    card = render([_candidate("AAA", deploy=True)], [], None, date=DATE, book=book)
    assert "Today's deploy set adds to AAA, already" in card


def test_book_concentration_does_not_flag_overlap_for_a_reserve_pick():
    book = _book_with([_position("AAA", 1000.0)])
    card = render([_candidate("AAA", deploy=False)], [], None, date=DATE, book=book)
    assert "Today's deploy set adds to" not in card


# --------------------------------------------------------------------------
# mapping.play_dte_range() — the DTE-range parser feeding the exit-by
# projection. `play_dte`'s SCALAR (midpoint) form is used elsewhere for the §3
# tier gate; this range form exists so annotate_exit_by() never collapses
# "45-60 DTE" to a fabricated midpoint date.
# --------------------------------------------------------------------------
@pytest.mark.parametrize("text,expected", [
    ("Bull call spread 100/110, 45–60 DTE", (45.0, 60.0)),  # en-dash
    ("Bull call spread 100/110, 45-60 DTE", (45.0, 60.0)),       # hyphen
    ("Long call 100, ~60 DTE", (60.0, 60.0)),                    # scalar-with-tilde
])
def test_play_dte_range_parses_the_play_text(text, expected):
    assert live_mapping.play_dte_range(text, None) == expected


def test_play_dte_range_falls_back_to_a_numeric_horizon_with_no_dte_in_the_text():
    assert live_mapping.play_dte_range("Bull call spread 100/110", 45) == (45.0, 45.0)


def test_play_dte_range_is_none_with_no_dte_text_and_a_junk_horizon():
    assert live_mapping.play_dte_range("Bull call spread 100/110", "not-a-number") is None


# --------------------------------------------------------------------------
# annotate_exit_by() — the deploy card's §5 projection
# --------------------------------------------------------------------------
def _exit_by_candidate(ticker, play, structure, *, role="deploy", horizon="") -> Candidate:
    return Candidate(
        ticker=ticker, play=play, structure=structure, market_regime="RANGE + E-VOL",
        tier="A", tier_partial=False, tier_reason="r", score_total=None, horizon=horizon,
        trigger="t", invalidation="i", alternative_interpretation="", role=role,
        deploy=True)


def test_annotate_exit_by_projects_a_debit_candidates_dte_range(monkeypatch):
    monkeypatch.setattr(exit_rules, "time_exit_fraction", lambda *a, **kw: 0.75)
    c = _exit_by_candidate("AAA", "Bull call spread 100/110, 45–60 DTE",
                           "bull_call_spread")
    entry = date(2026, 8, 17)
    annotate_exit_by([c], entry_date=entry)
    assert c.exit_by_earliest == entry + timedelta(days=int(45 * 0.75))
    assert c.exit_by_latest == entry + timedelta(days=int(60 * 0.75))
    assert c.exit_by_earliest.isoformat() in c.exit_by_note
    assert c.exit_by_latest.isoformat() in c.exit_by_note


def test_annotate_exit_by_credit_candidate_gets_no_projection(monkeypatch):
    monkeypatch.setattr(exit_rules, "time_exit_fraction", lambda *a, **kw: 0.75)
    c = _exit_by_candidate("BBB", "Bull put spread 90/80, 45-59 DTE", "bull_put_spread")
    annotate_exit_by([c], entry_date=date(2026, 8, 17))
    assert c.exit_by_earliest is None
    assert c.exit_by_latest is None
    assert c.exit_by_note == "none — credits ride toward expiry (§5)"


def test_annotate_exit_by_unparseable_play_and_horizon_is_not_projected(monkeypatch):
    monkeypatch.setattr(exit_rules, "time_exit_fraction", lambda *a, **kw: 0.75)
    c = _exit_by_candidate("CCC", "Bull call spread 100/110", "bull_call_spread",
                           horizon="not-a-number")
    annotate_exit_by([c], entry_date=date(2026, 8, 17))
    assert c.exit_by_earliest is None
    assert c.exit_by_latest is None
    assert c.exit_by_note == "not projected — the play text carries no DTE"


def test_rendered_card_shows_exit_by_for_both_deploy_and_hedge_candidates(monkeypatch):
    monkeypatch.setattr(exit_rules, "time_exit_fraction", lambda *a, **kw: 0.75)
    deploy_c = _exit_by_candidate("AAA", "Bull call spread 100/110, 45–60 DTE",
                                  "bull_call_spread", role="deploy")
    hedge_c = _exit_by_candidate("HHH", "Bear put spread 100/90, ~50 DTE",
                                 "bear_put_spread", role="hedge")
    annotate_exit_by([deploy_c, hedge_c], entry_date=date(2026, 8, 17))
    card = render([deploy_c, hedge_c], [], None, date=DATE)
    assert card.count("exit by:") == 2


# --------------------------------------------------------------------------
# §2-sizing policy — dip-date size class (display-only annotation)
# --------------------------------------------------------------------------
def _mech_csv(tmp_path, closes_last_below: bool, n=60):
    """SPY/VIX csv with n rows; the final close is below/above the 50-day SMA."""
    from datetime import date as _d
    rows = ["date,spy_close,vix_close"]
    d = _d(2026, 1, 1)
    for i in range(n):
        spy = 100.0
        if i == n - 1:
            spy = 90.0 if closes_last_below else 110.0
        while d.weekday() >= 5:
            d += timedelta(days=1)
        rows.append(f"{d.isoformat()},{spy},15.0")
        last = d
        d += timedelta(days=1)
    p = tmp_path / "m.csv"
    p.write_text("\n".join(rows) + "\n")
    return p, last.isoformat()


def test_dip_status_dip_not_dip_and_no_data(tmp_path):
    from journal import s06_recommend as m
    p, last = _mech_csv(tmp_path, True)
    assert m.dip_status(last, p) == m.DIP
    p2, last2 = _mech_csv(tmp_path, False)
    assert m.dip_status(last2, p2) == m.NOT_DIP
    # table ends before the session -> never an as-of guess
    assert m.dip_status("2099-01-01", p2) == m.NO_DATA
    # missing table
    assert m.dip_status(last2, tmp_path / "nope.csv") == m.NO_DATA


def test_size_class_policy_and_ordering_unchanged():
    from journal import s06_recommend as m
    a = _candidate("AAA", tier="A", score_total=90)
    b = _candidate("BBB", tier="B", score_total=80)
    h = _candidate("HHH", tier="B", role="hedge")
    before = [(c.ticker, c.tier, c.deploy) for c in (a, b, h)]
    m.annotate_size_class([a, b, h], m.DIP)
    assert a.size_class == m.SIZE_FULL
    assert b.size_class == m.SIZE_SMALL and h.size_class == ""
    m.annotate_size_class([a, b], m.NOT_DIP)
    assert a.size_class == m.SIZE_SMALL and b.size_class == m.SIZE_SMALL
    m.annotate_size_class([a, b], m.NO_DATA)
    assert a.size_class == m.SIZE_UNKNOWN and b.size_class == m.SIZE_UNKNOWN
    assert [(c.ticker, c.tier, c.deploy) for c in (a, b, h)] == before


def test_render_shows_size_class_and_is_unchanged_without_it():
    from journal import s06_recommend as m
    a = _candidate("AAA", tier="A")
    plain = render([a], [], None, date=DATE)
    assert "size class" not in plain and "Sizing" not in plain
    m.annotate_size_class([a], m.DIP)
    card = render([a], [], None, date=DATE, dip=m.DIP)
    assert "DIP DATE" in card and f"size class: {m.SIZE_FULL}" in card
    m.annotate_size_class([a], m.NO_DATA)
    card = render([a], [], None, date=DATE, dip=m.NO_DATA)
    assert "NO_DATA" in card and "no size class claimed" in card
    assert m.SIZE_FULL not in card


# --------------------------------------------------------------------------
# Verdict enum validation: an invalid verdict is ignored, never promotes
# --------------------------------------------------------------------------
def _judge_with(verdict_overrides, ticker="AAA"):
    import json
    ac_df = _ac_df("RANGE + E-VOL", [_row(ticker, "Bull call spread 100/110, ~50 DTE",
                                          trigger="SPY closes above 450")])
    candidates, _ = rank(ac_df, DATE, _empty_book(), None)
    before = [(c.ticker, c.tier, c.deploy) for c in candidates]
    verdict = {"ticker": ticker, "trigger_fired": "yes", "trigger_note": "ok",
               "alt_more_likely": "no", "alt_note": ""}
    verdict.update(verdict_overrides)

    def stub_invoke(_prompt):
        return json.dumps({"candidates": [verdict], "hedge": [],
                           "hedge_pick": None, "hedge_pick_note": ""})

    result = judge(candidates, "ctx", invoke=stub_invoke)
    assert [(c.ticker, c.tier, c.deploy) for c in candidates] == before
    return candidates[0], result


@pytest.mark.parametrize("tf", ["yes", "no", "unknown", " YES "])
def test_valid_trigger_fired_values_apply(tf):
    c, result = _judge_with({"trigger_fired": tf})
    assert result["ran"] is True and not result["invalid_verdicts"]
    assert c.trigger_verdict == tf.strip().lower()


@pytest.mark.parametrize("field,bad", [("trigger_fired", "maybe"),
                                       ("trigger_fired", True),
                                       ("alt_more_likely", "unknown"),
                                       ("alt_more_likely", 1),
                                       ("alt_note", ["x"])])
def test_invalid_verdict_is_ignored_and_pass_reported_failed(field, bad):
    c, result = _judge_with({field: bad})
    assert c.trigger_verdict is None and c.alt_verdict is None
    assert c.demoted is False
    assert result["invalid_verdicts"] == ["AAA"]
    assert any("invalid" in w for w in result["warnings"])
    assert result["ran"] is False  # -> judge_status "failed" in __main__


def test_invalid_verdict_does_not_block_a_valid_sibling():
    import json
    ac_df = _ac_df("RANGE + E-VOL", [
        _row("AAA", "Bull call spread 100/110, ~50 DTE"),
        _row("BBB", "Bull call spread 100/110, ~50 DTE")])
    candidates, _ = rank(ac_df, DATE, _empty_book(), None)

    def stub_invoke(_prompt):
        return json.dumps({"candidates": [
            {"ticker": "AAA", "trigger_fired": "bogus", "alt_more_likely": "no"},
            {"ticker": "BBB", "trigger_fired": "no", "alt_more_likely": "no"}],
            "hedge": [], "hedge_pick": None, "hedge_pick_note": ""})

    result = judge(candidates, "ctx", invoke=stub_invoke)
    by = {c.ticker: c for c in candidates}
    assert by["AAA"].trigger_verdict is None
    assert by["BBB"].trigger_verdict == "no" and by["BBB"].demoted
    assert result["ran"] is True and result["invalid_verdicts"] == ["AAA"]


def test_parse_response_rejects_non_string_hedge_pick():
    import json
    from journal.lib import prompt as jp
    ok = {"candidates": [], "hedge": [], "hedge_pick": "SPY"}
    assert jp.parse_response(json.dumps(ok))["hedge_pick"] == "SPY"
    with pytest.raises(ValueError, match="hedge_pick"):
        jp.parse_response(json.dumps({**ok, "hedge_pick": ["SPY"]}))


def test_all_verdicts_invalid_but_hedge_pick_applied_is_not_failed():
    # "failed" must mean nothing was applied; a valid hedge pick is something.
    import json
    ac_df = _ac_df("RANGE + E-VOL", [
        _row("AAA", "Bull call spread 100/110, ~50 DTE"),
        _row("H1", "Bear put spread 100/90, ~50 DTE", delta=-0.10)])
    candidates, _ = rank(ac_df, DATE, _empty_book(), None)

    def stub_invoke(_prompt):
        return json.dumps({"candidates": [
            {"ticker": "AAA", "trigger_fired": "bogus", "alt_more_likely": "no"}],
            "hedge": [], "hedge_pick": "H1", "hedge_pick_note": "cheapest"})

    result = judge(candidates, "ctx", invoke=stub_invoke)
    assert result["invalid_verdicts"] == ["AAA"]
    assert result["hedge_pick"] == "H1"
    assert result["ran"] is True


# --------------------------------------------------------------------------
# The open-position cap (deployment-rules.md § Sizing, operator ruling
# 2026-12-24). The one book check that changes the deploy set. It lives OUTSIDE
# rank(), because the research replay calls rank() with a simulated book.
# --------------------------------------------------------------------------
def _five_ranked(book=None):
    plays = [_row(f"T{i}", "Bull call spread 100/110, ~50 DTE", score_total=50 - i)
             for i in range(5)]
    candidates, _ = rank(_ac_df("RANGE + E-VOL", plays), DATE, book or _empty_book(), None)
    return candidates


def _flags(candidates):
    return [c.deploy for c in candidates if c.role == "deploy"]


def test_position_cap_on_an_empty_book_holds_nothing_back():
    candidates = _five_ranked()
    cap = apply_position_cap(candidates, _empty_book(), book_evaluable=True)
    assert _flags(candidates) == [True, True, True, False, False]
    assert cap.evaluated and cap.free == MAX_OPEN_POSITIONS and cap.held_back == ()
    assert cap.note() == ""


def test_position_cap_keeps_only_as_many_picks_as_there_are_free_slots():
    book = _book_with([_position("AAA", 1000.0), _position("BBB", -500.0)])
    candidates = _five_ranked()
    cap = apply_position_cap(candidates, book, book_evaluable=True)
    # Two tickers open, cap three: one slot. The TOP-ranked pick keeps it.
    assert _flags(candidates) == [True, False, False, False, False]
    assert cap.free == 1 and cap.held_back == ("T1", "T2")
    assert [c.cap_held for c in candidates] == [False, True, True, False, False]
    assert all("open-position cap" in c.reasons[-1] for c in candidates[1:3])
    assert not any(r.startswith("deploy set (") for c in candidates[1:3] for r in c.reasons)
    # The two that were already past the budget are reserves for that reason only.
    assert all("open-position cap" not in " ".join(c.reasons) for c in candidates[3:])
    assert "T1, T2" in cap.note()


def test_position_cap_at_or_over_the_limit_holds_every_pick_back():
    for n in (MAX_OPEN_POSITIONS, MAX_OPEN_POSITIONS + 6):
        book = _book_with([_position(f"X{i}", 1000.0) for i in range(n)])
        candidates = _five_ranked()
        cap = apply_position_cap(candidates, book, book_evaluable=True)
        assert _flags(candidates) == [False] * 5
        assert cap.free == 0 and cap.held_back == ("T0", "T1", "T2")


def test_position_cap_counts_tickers_not_expiry_groups():
    # book.py splits a diagonal into two (ticker, expiry) groups. s03_risk rules
    # that split presentational; the cap follows it. Four groups, two tickers.
    book = _book_with([_position("AAA", 1000.0, key="a1"), _position("AAA", -300.0, key="a2"),
                       _position("BBB", 800.0, key="b1"), _position("BBB", -200.0, key="b2")])
    cap = apply_position_cap(_five_ranked(), book, book_evaluable=True)
    assert cap.open_tickers == ("AAA", "BBB") and cap.free == 1


def test_position_cap_counts_an_unpriced_position_as_open():
    book = _book_with([_position("AAA", 1000.0)],
                      unpriced=[_position("BBB"), _position("CCC")])
    candidates = _five_ranked()
    cap = apply_position_cap(candidates, book, book_evaluable=True)
    assert cap.free == 0 and _flags(candidates) == [False] * 5


def _ranked(tickers, book=None):
    plays = [_row(t, "Bull call spread 100/110, ~50 DTE", score_total=50 - i)
             for i, t in enumerate(tickers)]
    candidates, _ = rank(_ac_df("RANGE + E-VOL", plays), DATE, book or _empty_book(), None)
    return candidates


def test_position_cap_holds_back_a_pick_on_an_open_ticker_and_it_takes_no_slot():
    # Ruling 2026-12-24: one position per ticker. A second trade on an open
    # ticker is a second stop that the next card would count as one. The slot
    # it does not take goes to the next budgeted pick.
    book = _book_with([_position("AAA", 1000.0), _position("BBB", 1000.0)])
    candidates = _ranked(["AAA", "CCC"], book)
    cap = apply_position_cap(candidates, book, book_evaluable=True)
    assert [c.ticker for c in candidates] == ["AAA", "CCC"]
    assert _flags(candidates) == [False, True]
    assert cap.held_back == ("AAA",) and cap.held_same_ticker == ("AAA",)
    assert candidates[0].cap_held and candidates[0].cap_same_ticker
    assert "AAA is already open" in candidates[0].reasons[-1]
    assert not candidates[1].cap_held and not candidates[1].cap_same_ticker
    assert "One position per ticker: AAA." in cap.note()


def test_position_cap_holds_an_open_ticker_back_even_with_every_slot_free_otherwise():
    book = _book_with([_position("AAA", 1000.0)])
    candidates = _ranked(["AAA", "CCC", "DDD", "EEE"], book)
    cap = apply_position_cap(candidates, book, book_evaluable=True)
    # Two slots free. AAA is held for its ticker; CCC and DDD keep the slots.
    # EEE was past the budget before the cap ran, and the cap never promotes.
    assert _flags(candidates) == [False, True, True, False]
    assert cap.free == 2 and cap.held_back == ("AAA",)
    assert not candidates[3].cap_held


def test_position_cap_matches_an_open_ticker_whatever_its_case_or_padding():
    book = _book_with([_position(" aaa ", 1000.0)])
    candidates = _ranked(["AAA", "CCC"], book)
    cap = apply_position_cap(candidates, book, book_evaluable=True)
    assert cap.open_tickers == ("AAA",) and cap.held_same_ticker == ("AAA",)
    assert _flags(candidates) == [False, True]


def test_position_cap_holds_back_a_second_pick_on_one_ticker_within_a_card():
    # Two budgeted picks on one new ticker would be two stops under one count.
    candidates = [_candidate("NEW"), _candidate("NEW"), _candidate("ZZZ")]
    cap = apply_position_cap(candidates, _empty_book(), book_evaluable=True)
    assert _flags(candidates) == [True, False, True]
    assert cap.held_back == ("NEW",) and cap.held_same_ticker == ("NEW",)
    assert "a pick above already takes NEW" in candidates[1].reasons[-1]


def test_position_cap_names_the_slot_not_the_ticker_when_the_slots_ran_out():
    book = _book_with([_position("AAA", 1000.0), _position("BBB", 1000.0)])
    candidates = _ranked(["CCC", "DDD", "AAA"], book)
    cap = apply_position_cap(candidates, book, book_evaluable=True)
    assert _flags(candidates) == [True, False, False]
    assert cap.held_back == ("DDD", "AAA") and cap.held_same_ticker == ("AAA",)
    assert not candidates[1].cap_same_ticker and candidates[2].cap_same_ticker


def test_position_cap_leaves_a_hedge_on_an_open_ticker_alone():
    plays = [_row("AAA", "Long put 95, ~45 DTE", delta=-0.4)]
    book = _book_with([_position("AAA", 1000.0)])
    candidates, _ = rank(_ac_df("RANGE + E-VOL", plays), DATE, book, None)
    hedge = [c for c in candidates if c.role == "hedge"]
    assert len(hedge) == 1
    cap = apply_position_cap(candidates, book, book_evaluable=True)
    assert not hedge[0].cap_held and not hedge[0].cap_same_ticker and cap.held_back == ()


def test_render_marks_a_pick_held_for_its_ticker_apart_from_one_held_for_a_slot():
    book = _book_with([_position("AAA", 1000.0), _position("BBB", 1000.0)])
    candidates = _ranked(["CCC", "DDD", "AAA"], book)
    cap = apply_position_cap(candidates, book, book_evaluable=True)
    card = render(candidates, [], None, date=DATE, book=book, cap=cap)
    assert "One position per ticker." in card
    assert "Held back today: DDD, AAA." in card
    assert "> Ticker already taken: AAA." in card
    assert card.count("⚠ HELD BACK by the open-position cap") == 2
    assert card.count("⚠ HELD BACK by the open-position cap (ticker already taken)") == 1
    assert "never take a reserve on a ticker that is already open" in card


def test_render_with_free_slots_but_every_pick_on_an_open_ticker_does_not_blame_the_slots():
    book = _book_with([_position("AAA", 1000.0)])
    candidates = _ranked(["AAA"], book)
    cap = apply_position_cap(candidates, book, book_evaluable=True)
    card = render(candidates, [], None, date=DATE, book=book, cap=cap)
    assert "## Deploy set — 0 of 3" in card
    assert "The open-position cap allows one position per ticker. 1 candidate(s)" in card
    assert "leaves no free slot" not in card
    assert "take no reserve at all" not in card
    assert "No Tier A/B candidates survived" not in card


def test_position_cap_matches_a_class_share_across_broker_and_analysis_spellings():
    # Flex writes the underlying `BRK B`; the analysis writes `BRK.B`.
    for held, ranked in (("BRK B", "BRK.B"), ("BRK.B", "BRK B"), ("BF-B", "BF.B"),
                         ("BRK/B", "BRKB")):
        book = _book_with([_position(held, 1000.0)])
        candidates = [_candidate(ranked), _candidate("ZZZ")]
        cap = apply_position_cap(candidates, book, book_evaluable=True)
        assert _flags(candidates) == [False, True], (held, ranked)
        assert cap.held_same_ticker == (ranked,) and len(cap.open_tickers) == 1


def test_position_cap_counts_two_spellings_of_one_ticker_once():
    book = _book_with([_position("BRK B", 1000.0), _position("BRK.B", 500.0, key="b2")])
    cap = apply_position_cap(_five_ranked(), book, book_evaluable=True)
    assert len(cap.open_tickers) == 1 and cap.free == MAX_OPEN_POSITIONS - 1


def test_position_cap_marks_a_past_budget_reserve_on_an_open_ticker_without_moving_it():
    # The card invites a reserve as a substitute for an untradeable pick. One on
    # an open ticker must say it is not a substitute. It was never `deploy`, so
    # it is not "held back" and the flag stays as rank() left it.
    book = _book_with([_position("AAA", 1000.0)])
    candidates = _ranked(["CCC", "DDD", "EEE", "AAA", "FFF"])   # ranked on an EMPTY book
    cap = apply_position_cap(candidates, book, book_evaluable=True)
    assert _flags(candidates) == [True, True, False, False, False]
    aaa, fff = candidates[3], candidates[4]
    assert aaa.cap_same_ticker and not aaa.cap_held and aaa.deploy is False
    assert "not a substitute" in aaa.reasons[-1]
    assert not fff.cap_same_ticker and "substitute" not in " ".join(fff.reasons)
    assert cap.held_back == ("EEE",) and cap.held_same_ticker == ()
    assert cap.reserve_same_ticker == ("AAA",)
    card = render(candidates, [], None, date=DATE, book=_empty_book(), cap=cap)
    assert "**AAA**" in card
    assert card.count("⚠ ticker already taken — do not substitute") == 1
    assert "> Ticker already taken: AAA." in card
    assert "never take a reserve on a ticker that is already open" in card


def test_position_cap_marks_a_reserve_on_a_ticker_a_kept_pick_takes():
    candidates = _ranked(["NEW", "BBB", "CCC", "DDD"]) + [_candidate("NEW", deploy=False)]
    cap = apply_position_cap(candidates, _empty_book(), book_evaluable=True)
    assert _flags(candidates) == [True, True, True, False, False]
    assert candidates[4].cap_same_ticker and not candidates[4].cap_held
    assert cap.held_back == () and cap.reserve_same_ticker == ("NEW",)


def test_render_warns_off_reserves_on_open_tickers_even_when_nothing_was_held_back():
    candidates = _five_ranked()
    cap = apply_position_cap(candidates, _empty_book(), book_evaluable=True)
    card = render(candidates, [], None, date=DATE, book=_empty_book(), cap=cap)
    assert cap.held_back == () and "HELD BACK" not in card
    assert "never take a reserve on a ticker that is already open" in card


def test_position_cap_matches_a_ticker_open_only_as_an_unpriced_position():
    book = _book_with(unpriced=[_position("AAA")])
    candidates = _ranked(["AAA", "CCC"])
    cap = apply_position_cap(candidates, book, book_evaluable=True)
    assert _flags(candidates) == [False, True] and cap.held_same_ticker == ("AAA",)


def test_position_cap_keeps_a_pick_whose_ticker_holds_only_an_expired_position():
    from journal.config import PositionRisk
    expired = PositionRisk(conid_key="e", ticker="AAA", structure="open", contracts=1,
                           delta_notional=100.0, dte=-2.0)
    candidates = _ranked(["AAA", "CCC"])
    cap = apply_position_cap(candidates, _book_with([expired]), book_evaluable=True)
    assert _flags(candidates) == [True, True] and cap.held_back == ()


def test_position_cap_a_slot_held_ticker_does_not_block_a_later_pick_for_its_ticker():
    # BBB is held for want of a slot, so BBB is not "taken". The second BBB is
    # held for the slot too, never blamed on the ticker.
    book = _book_with([_position("X0", 1000.0), _position("X1", 1000.0)])
    candidates = [_candidate("AAA"), _candidate("BBB"), _candidate("BBB")]
    cap = apply_position_cap(candidates, book, book_evaluable=True)
    assert _flags(candidates) == [True, False, False]
    assert cap.held_back == ("BBB", "BBB") and cap.held_same_ticker == ()
    card = render(candidates, [], None, date=DATE, book=book, cap=cap)
    assert "A slot is free only while fewer than 3 tickers are open." in card


def test_render_of_a_second_pick_on_one_ticker_within_a_card():
    candidates = [_candidate("NEW"), _candidate("NEW"), _candidate("ZZZ")]
    cap = apply_position_cap(candidates, _empty_book(), book_evaluable=True)
    card = render(candidates, [], None, date=DATE, book=_empty_book(), cap=cap)
    assert "## Deploy set — 2 of 3" in card
    assert "Held back today: NEW. They are listed under Reserve." in card
    # Every hold is for its ticker, so the slot sentence would mislead.
    assert "A slot is free only while" not in card
    assert "> Ticker already taken: NEW." in card
    assert "or that a pick above it takes" in card


def test_render_without_same_ticker_holds_prints_no_ticker_line():
    book = _book_with([_position("AAA", 1000.0), _position("BBB", -500.0)])
    candidates = _five_ranked()
    cap = apply_position_cap(candidates, book, book_evaluable=True)
    card = render(candidates, [], None, date=DATE, book=book, cap=cap)
    assert "Ticker already taken" not in card and "(ticker already taken)" not in card


def test_position_cap_without_a_broker_pull_is_unknown_and_holds_nothing_back():
    for book, evaluable in ((_empty_book(), False), (None, True)):
        candidates = _five_ranked()
        cap = apply_position_cap(candidates, book, book_evaluable=evaluable)
        assert _flags(candidates) == [True, True, True, False, False]
        assert not cap.evaluated and cap.free is None and cap.held_back == ()


def test_position_cap_is_one_way_and_leaves_order_membership_and_hedges_alone():
    plays = [_row(f"T{i}", "Bull call spread 100/110, ~50 DTE", score_total=50 - i)
             for i in range(5)] + [_row("H1", "Long put 95, ~45 DTE", delta=-0.4)]
    for n_open in range(0, 6):
        book = _book_with([_position(f"X{i}", 1000.0) for i in range(n_open)])
        candidates, _ = rank(_ac_df("RANGE + E-VOL", plays), DATE, _empty_book(), None)
        before = [(c.ticker, c.role, c.deploy, c.tier) for c in candidates]
        apply_position_cap(candidates, book, book_evaluable=True)
        after = [(c.ticker, c.role, c.deploy, c.tier) for c in candidates]
        assert [a[:2] + a[3:] for a in after] == [b[:2] + b[3:] for b in before]
        # Never False -> True, for any book size.
        assert all(b[2] or not a[2] for a, b in zip(after, before))
        hedge = [c for c in candidates if c.role == "hedge"]
        assert len(hedge) == 1 and not hedge[0].cap_held


def test_rank_itself_ignores_the_position_cap():
    # live_select replays rank() with a simulated book of any size. The cap is an
    # operator ruling on the live card and must never reach that replay.
    book = _book_with([_position(f"X{i}", 1000.0) for i in range(9)])
    assert _flags(_five_ranked(book)) == [True, True, True, False, False]


def test_render_without_a_cap_prints_nothing_about_it():
    candidates = _five_ranked()
    card = render(candidates, [], None, date=DATE, book=_empty_book())
    assert "Open-position cap" not in card and "HELD BACK" not in card


def test_render_shows_the_cap_count_and_the_held_back_picks():
    book = _book_with([_position("AAA", 1000.0), _position("BBB", -500.0)])
    candidates = _five_ranked()
    cap = apply_position_cap(candidates, book, book_evaluable=True, book_as_of="2026-08-13")
    card = render(candidates, [], None, date=DATE, book=book, cap=cap)
    assert "2 ticker(s) open in the broker pull of 2026-08-13 — 1 slot(s) free." in card
    assert "Held back today: T1, T2." in card
    assert "## Deploy set — 1 of 3" in card
    assert "### Reserve — 4 NOT for deployment" in card
    assert card.count("⚠ HELD BACK by the open-position cap") == 2
    assert "2 of these are HELD BACK" in card
    assert card.count("[DEPLOY]") == 1


def test_render_with_no_free_slot_does_not_say_nothing_survived():
    book = _book_with([_position(f"X{i}", 1000.0) for i in range(4)])
    candidates = _five_ranked()
    cap = apply_position_cap(candidates, book, book_evaluable=True)
    card = render(candidates, [], None, date=DATE, book=book, cap=cap)
    assert "## Deploy set — 0 of 3" in card
    assert "The open-position cap leaves no free slot. 3 candidate(s)" in card
    assert "No Tier A/B candidates survived" not in card
    assert "[DEPLOY]" not in card


def test_render_says_unknown_when_the_cap_could_not_be_evaluated():
    cap = PositionCap(MAX_OPEN_POSITIONS, None)
    card = render(_five_ranked(), [], None, date=DATE, book_evaluable=False, cap=cap)
    assert "NOT evaluated" in card and "UNKNOWN, not clear" in card
    assert f"At {MAX_OPEN_POSITIONS} or more, deploy nothing new." in card
    assert "deploy nothing on a ticker that is already open" in card


def test_the_operator_card_states_the_same_cap_as_the_code():
    from pathlib import Path
    rules = (Path(__file__).resolve().parents[1] / "docs/deployment-rules.md").read_text()
    assert f"at most {MAX_OPEN_POSITIONS} open positions" in rules
    assert "One position per ticker" in rules


def test_position_cap_does_not_count_a_position_past_its_expiry():
    from journal.config import PositionRisk
    expired = PositionRisk(conid_key="e", ticker="OLD", structure="open", contracts=1,
                           delta_notional=100.0, dte=-3.0)
    today = PositionRisk(conid_key="t", ticker="NOW", structure="open", contracts=1,
                         delta_notional=100.0, dte=0.0)
    cap = apply_position_cap(_five_ranked(), _book_with([expired, today]), book_evaluable=True)
    assert cap.open_tickers == ("NOW",) and cap.free == MAX_OPEN_POSITIONS - 1


def test_position_cap_never_touches_a_hedge_even_one_flagged_deploy():
    # rank() never flags a hedge. Force the flag so the role check itself is pinned.
    plays = [_row("H1", "Long put 95, ~45 DTE", delta=-0.4)]
    candidates, _ = rank(_ac_df("RANGE + E-VOL", plays), DATE, _empty_book(), None)
    hedge = [c for c in candidates if c.role == "hedge"]
    assert len(hedge) == 1
    hedge[0].deploy = True
    book = _book_with([_position(f"X{i}", 1000.0) for i in range(5)])
    cap = apply_position_cap(candidates, book, book_evaluable=True)
    assert hedge[0].deploy is True and not hedge[0].cap_held and cap.held_back == ()


def test_render_always_says_to_check_the_count_and_prints_a_caveat():
    book = _book_with([_position("AAA", 1000.0)])
    candidates = _five_ranked()
    cap = apply_position_cap(candidates, book, book_evaluable=True,
                             caveat="The pull is 9 days older than this card.")
    card = render(candidates, [], None, date=DATE, book=book, cap=cap)
    assert "Check the count in IBKR before acting" in card
    assert "**The count may be wrong.** The pull is 9 days older than this card." in card
    clean = render(candidates, [], None, date=DATE, book=book,
                   cap=apply_position_cap(_five_ranked(), book, book_evaluable=True))
    assert "The count may be wrong" not in clean


def test_render_with_no_free_slot_says_take_no_reserve():
    book = _book_with([_position(f"X{i}", 1000.0) for i in range(5)])
    candidates = _five_ranked()
    cap = apply_position_cap(candidates, book, book_evaluable=True)
    card = render(candidates, [], None, date=DATE, book=book, cap=cap)
    assert "sit past the §0 budget or the open-position cap" in card
    assert "With no free slot, take no reserve at all." in card
    assert "frees a slot" not in card   # closing one of five frees nothing


def _stub_pull(monkeypatch, cli, raw, tickers):
    """Route the cap's book through a synthetic pull. Returns the list that
    records every bound `_raw_on_or_before` was asked for."""
    asked = []

    def fake_raw(bound):
        asked.append(bound)
        return None if raw is None else ("pull.json", raw)
    monkeypatch.setattr(cli, "_raw_on_or_before", fake_raw)
    monkeypatch.setattr(cli, "_build_book", lambda raw, as_of: (
        _book_with([_position(t, 1000.0) for t in tickers]), [], []))
    return asked


def _declared(trade_date, pulled, **extra):
    return {"trade_date": trade_date, "pulled_at_utc": f"{pulled}T22:15:00+00:00",
            "book_reconstructed": False, "book_warnings": [], **extra}


def test_cap_book_is_clean_for_a_fresh_declared_pull(monkeypatch):
    from scripts.journal import __main__ as cli
    # trade_date is the last FILL date and can be old; age reads pulled_at_utc.
    asked = _stub_pull(monkeypatch, cli, _declared("2026-08-03", "2026-08-13"), ["AAA"])
    book, prov = cli._cap_book_context(DATE)
    assert asked == [DATE]
    assert prov == {"evaluable": True, "as_of": "2026-08-03", "caveat": ""}
    assert [p.ticker for p in book.positions] == ["AAA"]


def test_cap_book_flags_an_old_a_rebuilt_and_a_warned_pull(monkeypatch):
    from scripts.journal import __main__ as cli
    from journal.s06_recommend import POSITION_CAP_MAX_PULL_AGE_DAYS as LIMIT
    edge = (date.fromisoformat(DATE) - timedelta(days=LIMIT)).isoformat()
    old = (date.fromisoformat(DATE) - timedelta(days=LIMIT + 1)).isoformat()

    _stub_pull(monkeypatch, cli, _declared(edge, edge), [])
    assert cli._cap_book_context(DATE)[1]["caveat"] == ""

    _stub_pull(monkeypatch, cli, _declared(old, old), [])
    assert f"{LIMIT + 1} days older than this card" in cli._cap_book_context(DATE)[1]["caveat"]

    _stub_pull(monkeypatch, cli, _declared(DATE, DATE, book_reconstructed=True), [])
    assert "rebuilt from fills" in cli._cap_book_context(DATE)[1]["caveat"]

    # A pull that does not say is treated as rebuilt, as the report treats it.
    raw = _declared(DATE, DATE)
    del raw["book_reconstructed"]
    _stub_pull(monkeypatch, cli, raw, [])
    assert "rebuilt from fills" in cli._cap_book_context(DATE)[1]["caveat"]

    _stub_pull(monkeypatch, cli, _declared(DATE, DATE, book_warnings=["x", "y"]), [])
    assert "2 book warning(s)" in cli._cap_book_context(DATE)[1]["caveat"]

    _stub_pull(monkeypatch, cli, {"book_reconstructed": False}, [])
    assert "age is unknown" in cli._cap_book_context(DATE)[1]["caveat"]


def test_cap_book_without_a_pull_is_not_evaluable(monkeypatch):
    from scripts.journal import __main__ as cli
    _stub_pull(monkeypatch, cli, None, [])
    book, prov = cli._cap_book_context(DATE)
    assert prov["evaluable"] is False and not book.positions


def test_recommend_command_caps_on_the_as_of_book_not_the_session_book(monkeypatch, capsys):
    from argparse import Namespace
    from scripts.journal import __main__ as cli
    from scripts.journal import s07_recwriter

    plays = [_row(f"T{i}", "Bull call spread 100/110, ~50 DTE", score_total=50 - i)
             for i in range(5)]
    as_of = (date.fromisoformat(DATE) + timedelta(days=2)).isoformat()
    saved = {}
    monkeypatch.setattr(cli, "_drive_pull", lambda args: None)
    monkeypatch.setattr(cli.analysis, "load",
                        lambda: (_ac_df("RANGE + E-VOL", plays), "test"))
    # The SESSION book is empty: were the cap read off it, all three would deploy.
    monkeypatch.setattr(cli, "_book_context", lambda session: (
        _empty_book(), 13000.0, {"evaluable": True, "source": "pull.json",
                                 "as_of": DATE, "note": ""}))
    # The newer pull, taken after the session, holds two tickers.
    asked = _stub_pull(monkeypatch, cli, _declared(as_of, as_of), ["AAA", "BBB"])
    monkeypatch.setattr(cli, "_drive_push", lambda *a, **k: 0)

    def fake_write(candidates, rejected, ctx, **kwargs):
        saved["deploy"] = [c.deploy for c in candidates if c.role == "deploy"]
        saved["notes"] = ctx.notes
        return {"csv_written": 0, "sheets_written": 0, "skipped_duplicate": 0}
    monkeypatch.setattr(s07_recwriter, "write", fake_write)

    args = Namespace(as_of=as_of, date=None, allow_stale=False, no_llm=True, quiet=False,
                     no_persist=False, dry_run=True, no_sheets=True)
    cli.cmd_recommend(args)
    card = capsys.readouterr().out
    assert asked == [as_of]
    assert f"2 ticker(s) open in the broker pull of {as_of} — 1 slot(s) free." in card
    assert "## Deploy set — 1 of 3" in card and "Held back today: T1, T2." in card
    assert saved["deploy"] == [True, False, False, False, False]
    assert "Open-position cap (3)" in saved["notes"] and "T1, T2" in saved["notes"]


def test_recommend_command_holds_back_a_pick_whose_ticker_the_as_of_book_holds(monkeypatch,
                                                                              capsys):
    from argparse import Namespace
    from scripts.journal import __main__ as cli
    from scripts.journal import s07_recwriter

    plays = [_row(f"T{i}", "Bull call spread 100/110, ~50 DTE", score_total=50 - i)
             for i in range(5)]
    as_of = (date.fromisoformat(DATE) + timedelta(days=2)).isoformat()
    saved = {}
    monkeypatch.setattr(cli, "_drive_pull", lambda args: None)
    monkeypatch.setattr(cli.analysis, "load",
                        lambda: (_ac_df("RANGE + E-VOL", plays), "test"))
    # The session book knows nothing of T0 or T4. The newer pull holds both.
    monkeypatch.setattr(cli, "_book_context", lambda session: (
        _empty_book(), 13000.0, {"evaluable": True, "source": "pull.json",
                                 "as_of": DATE, "note": ""}))
    _stub_pull(monkeypatch, cli, _declared(as_of, as_of), ["T0", "T4"])
    monkeypatch.setattr(cli, "_drive_push", lambda *a, **k: 0)

    def fake_write(candidates, rejected, ctx, **kwargs):
        saved["deploy"] = [c.deploy for c in candidates if c.role == "deploy"]
        saved["reasons"] = {c.ticker: c.reasons[-1] for c in candidates}
        saved["notes"] = ctx.notes
        return {"csv_written": 0, "sheets_written": 0, "skipped_duplicate": 0}
    monkeypatch.setattr(s07_recwriter, "write", fake_write)

    args = Namespace(as_of=as_of, date=None, allow_stale=False, no_llm=True, quiet=False,
                     no_persist=False, dry_run=True, no_sheets=True)
    cli.cmd_recommend(args)
    card = capsys.readouterr().out
    # Two tickers open, one slot. T0 is held for its ticker and takes no slot,
    # T1 keeps the slot, T2 is held for want of one. T4 is a marked reserve.
    assert saved["deploy"] == [False, True, False, False, False]
    assert "T0 is already open" in saved["reasons"]["T0"]
    assert "not a substitute" in saved["reasons"]["T4"]
    assert "One position per ticker: T0." in saved["notes"]
    assert "## Deploy set — 1 of 3" in card and "Held back today: T0, T2." in card
    assert "> Ticker already taken: T0, T4." in card
    assert card.count("do not substitute") == 1
