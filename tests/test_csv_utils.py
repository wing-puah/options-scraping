import pytest

from lib.csv_utils import (PRIOR_SESSION_SHARE, drop_prior_rows, identity_keys, parse_csv,
                           prior_session_share, stale_snapshot_reason)


def test_basic_rows():
    raw = "Symbol,Volume\nAAPL,1000\nGOOGL,500\n"
    rows = parse_csv(raw)
    assert len(rows) == 2
    assert rows[0] == {"Symbol": "AAPL", "Volume": "1000"}
    assert rows[1] == {"Symbol": "GOOGL", "Volume": "500"}


def test_stops_at_footer():
    raw = "Symbol,Volume\nAAPL,1000\nDownloaded from barchart.com,\nGOOGL,500\n"
    rows = parse_csv(raw)
    assert len(rows) == 1
    assert rows[0]["Symbol"] == "AAPL"


def test_footer_as_first_row_returns_empty():
    raw = "Symbol,Volume\nDownloaded from barchart.com,\n"
    assert parse_csv(raw) == []


def test_empty_string_returns_empty():
    assert parse_csv("") == []


def test_header_only_returns_empty():
    assert parse_csv("Symbol,Volume\n") == []


def test_preserves_all_columns():
    raw = "Symbol,Type,Strike,DTE,IV\nAAPL,Call,200,30,0.35\n"
    rows = parse_csv(raw)
    assert rows[0] == {"Symbol": "AAPL", "Type": "Call", "Strike": "200", "DTE": "30", "IV": "0.35"}


def test_multiple_rows_before_footer():
    raw = "Symbol,Volume\nAAPL,100\nMSFT,200\nNVDA,300\nDownloaded from barchart.com,\n"
    rows = parse_csv(raw)
    assert len(rows) == 3
    assert rows[2]["Symbol"] == "NVDA"


def test_blank_line_is_skipped_not_crashed_on():
    raw = "Symbol,Volume\nAAPL,100\n\nMSFT,200\n"
    rows = parse_csv(raw)
    assert len(rows) == 2
    assert rows[0]["Symbol"] == "AAPL"
    assert rows[1]["Symbol"] == "MSFT"


# ── Trap B: the prior session's tape filed under today ───────────────────────

def _flow_rows(*pairs):
    """Normalized flow rows, one per (symbol, time); the pair is the identity."""
    return [{"Symbol": s, "Type": "Call", "Strike": "100", "Expires": "2026-12-18",
             "Trade": "2.50", "Size": "10", "Side": "ask", "Premium": "1000", "Time": t}
            for s, t in pairs]


_YESTERDAY = _flow_rows(("AAA", "10:00:00 ET"), ("BBB", "11:00:00 ET"),
                        ("CCC", "12:00:00 ET"), ("DDD", "15:59:00 ET"))


def test_genuine_snapshot_shares_nothing_with_the_prior_session():
    today = _flow_rows(("AAA", "10:00:01 ET"), ("EEE", "11:00:00 ET"))
    prior = identity_keys(_YESTERDAY)
    assert prior_session_share(today, prior) == 0.0
    assert stale_snapshot_reason("1030", today, prior, "2026-12-03") is None


def test_snapshot_of_yesterdays_tape_is_stale_and_names_the_date():
    # Yesterday's tape plus one after-close print its last snapshot missed —
    # the reason a real stale snapshot scores a little under 100%.
    snap = _YESTERDAY + _flow_rows(("ZZZ", "16:10:00 ET"))
    reason = stale_snapshot_reason("2301", snap, identity_keys(_YESTERDAY), "2026-11-25")
    assert reason is not None and "2026-11-25" in reason and "80%" in reason


def test_stale_threshold_is_inclusive():
    snap = _YESTERDAY[:2] + _flow_rows(("EEE", "10:00:00 ET"), ("FFF", "10:01:00 ET"))
    prior = identity_keys(_YESTERDAY)
    assert prior_session_share(snap, prior) == PRIOR_SESSION_SHARE
    assert stale_snapshot_reason("1030", snap, prior) is not None
    below = snap + _flow_rows(("GGG", "10:02:00 ET"))
    assert stale_snapshot_reason("1030", below, prior) is None


def test_pre_open_snapshot_is_stale_with_nothing_to_compare_against():
    # The prior session was never scraped, so the content check is blind. The
    # timestamp alone settles it.
    today = _flow_rows(("AAA", "15:00:00 ET"))
    assert stale_snapshot_reason("0400", today, set()) is not None
    assert stale_snapshot_reason("0929", today, set()) is not None
    assert stale_snapshot_reason("0930", today, set()) is None


def test_no_prior_file_and_no_timestamp_is_not_evidence_of_staleness():
    assert prior_session_share(_YESTERDAY, set()) == 0.0
    assert prior_session_share([], identity_keys(_YESTERDAY)) == 0.0
    assert stale_snapshot_reason(None, _YESTERDAY, set()) is None


def test_share_counts_distinct_trades_not_repeated_rows():
    # The same stale trade exported twice must not outvote one genuine trade.
    snap = _YESTERDAY[:1] * 3 + _flow_rows(("EEE", "10:00:00 ET"), ("FFF", "10:01:00 ET"))
    assert prior_session_share(snap, identity_keys(_YESTERDAY)) == pytest.approx(1 / 3)


def test_drop_prior_rows_removes_only_the_prior_sessions_trades():
    today = _flow_rows(("AAA", "10:00:01 ET"), ("EEE", "11:00:00 ET"))
    kept, dropped = drop_prior_rows(_YESTERDAY[:1] + today, identity_keys(_YESTERDAY))
    assert dropped == 1 and kept == today
    # Nothing to compare against: every row stays.
    assert drop_prior_rows(today, set()) == (today, 0)
