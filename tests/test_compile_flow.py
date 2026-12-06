from datetime import datetime
from unittest.mock import MagicMock

from lib.csv_utils import parse_csv
from lib.drive_client import ET, DriveClient
from compile_flow import (PRIOR_LOOKBACK_FOLDERS, compile_date, compile_prefix, compiled_name,
                          dedup_rows, prior_compiled_keys, session_closed, snapshot_hhmm)
from tests.fake_flow_drive import FakeFlowDrive, flow_csv


# ── compiled_name ─────────────────────────────────────────────────────────────

def test_compiled_name():
    assert compiled_name("etfs-flow", "2026-06-09") == "etfs-flow-20260609-compiled.csv"
    assert compiled_name("stocks-flow", "2026-06-09") == "stocks-flow-20260609-compiled.csv"


# ── dedup_rows ────────────────────────────────────────────────────────────────

def _trade(symbol, time, volume, premium="1000"):
    """A minimal flow row; Volume drifts between snapshots, identity columns don't."""
    return {
        "Symbol": symbol, "Type": "Call", "Strike": "100", "Expires": "2026-07-17",
        "Trade": "2.50", "Size": "10", "Side": "ask", "Premium": premium,
        "Time": time, "Volume": volume, "Open Int": "5",
    }


def test_dedup_rows_empty():
    df, n = dedup_rows([])
    assert n == 0 and df.empty


def test_dedup_drops_same_trade_despite_volume_drift():
    # Same trade identity seen in two snapshots; Volume differs (scrape-time drift).
    rows = [
        _trade("AAA", "10:00:00 ET", "100"),   # earlier snapshot
        _trade("BBB", "10:05:00 ET", "200"),
        _trade("AAA", "10:00:00 ET", "175"),   # later snapshot — same trade
    ]
    df, n = dedup_rows(rows)
    assert n == 1
    assert len(df) == 2


def test_dedup_keeps_latest_snapshot_values():
    # keep='last' → the most-settled Volume wins for a recurring trade.
    rows = [_trade("AAA", "10:00:00 ET", "100"), _trade("AAA", "10:00:00 ET", "175")]
    df, n = dedup_rows(rows)
    assert n == 1
    assert df.iloc[0]["Volume"] == "175"


def test_dedup_distinct_trades_kept():
    rows = [_trade("AAA", "10:00:00 ET", "100"), _trade("AAA", "10:01:00 ET", "100")]
    df, n = dedup_rows(rows)
    assert n == 0
    assert len(df) == 2


# ── DriveClient.list_files_for_date ───────────────────────────────────────────

def _svc_with(files):
    svc = MagicMock()
    svc.files.return_value.list.return_value.execute.return_value = {"files": files}
    return svc


def test_list_files_for_date_filters_and_sorts():
    svc = _svc_with([
        {"id": "3", "name": "etfs-flow-20260609-1218.csv"},
        {"id": "1", "name": "etfs-flow-20260609-1050.csv"},
        {"id": "x", "name": "etfs-flow-20260609-compiled.csv"},  # derived — excluded
        {"id": "y", "name": "etfs-flow-20260610-0930.csv"},      # other date — excluded
    ])
    client = DriveClient(svc, "root")
    files = client.list_files_for_date("etfs-flow", "2026-06-09")
    assert [f["name"] for f in files] == [
        "etfs-flow-20260609-1050.csv",
        "etfs-flow-20260609-1218.csv",
    ]


def test_list_files_for_date_empty():
    client = DriveClient(_svc_with([]), "root")
    assert client.list_files_for_date("stocks-flow", "2026-06-09") == []


# ── stale snapshots: the prior session's tape must never be compiled as today's ──
#
# The live page shows yesterday's flow until today prints. Every case below is a
# shape that reached Drive on 2026-11-26, 2026-12-02 or 2026-12-04.

_D0, _D1 = "2026-12-03", "2026-12-04"
_TAPE_D0 = [("AAA", "10:00:00"), ("BBB", "11:00:00"), ("CCC", "14:00:00"), ("DDD", "15:59:00")]
_TAPE_D1 = [("AAA", "10:00:07"), ("EEE", "10:20:00")]


def _symbols(drive, date_str, prefix="stocks-flow"):
    return sorted(r["Symbol"] for r in parse_csv(drive.folders[date_str][compiled_name(prefix, date_str)]))


def test_snapshot_hhmm():
    assert snapshot_hhmm("stocks-flow-20261204-0400.csv") == "0400"
    assert snapshot_hhmm("stocks-flow-20261204-compiled.csv") is None


def test_stale_snapshot_is_left_out_and_the_genuine_ones_compile():
    # A late-evening re-export of D0's tape, filed under D1, next to D1's real one.
    # Its timestamp is unremarkable, so only the content can give it away.
    drive = FakeFlowDrive({
        _D0: {compiled_name("stocks-flow", _D0): flow_csv(*_TAPE_D0)},
        _D1: {"stocks-flow-20261204-1000.csv": flow_csv(*_TAPE_D0, ("ZZZ", "16:10:00")),
              "stocks-flow-20261204-1100.csv": flow_csv(*_TAPE_D1)},
    })
    stats = compile_prefix(drive, "stocks-flow", _D1)
    assert (stats["snapshots"], stats["stale"], stats["rows_out"]) == (1, 1, 2)
    # ZZZ is D0's after-close print: not in D0's compiled file, still not D1's trade.
    assert _symbols(drive, _D1) == ["AAA", "EEE"]


def test_a_date_with_only_stale_snapshots_compiles_to_nothing():
    # 2026-11-26 (a holiday) and 2026-12-02: no compiled file is the truth.
    drive = FakeFlowDrive({
        _D0: {compiled_name("stocks-flow", _D0): flow_csv(*_TAPE_D0)},
        _D1: {"stocks-flow-20261204-2301.csv": flow_csv(*_TAPE_D0)},
    })
    assert compile_prefix(drive, "stocks-flow", _D1) is None
    assert compiled_name("stocks-flow", _D1) not in drive.folders[_D1]


def test_pre_open_snapshot_is_left_out_even_with_no_prior_file():
    # The prior session was never scraped, so there is nothing to match against.
    drive = FakeFlowDrive({
        _D1: {"stocks-flow-20261204-0400.csv": flow_csv(*_TAPE_D0),
              "stocks-flow-20261204-1029.csv": flow_csv(*_TAPE_D1)},
    })
    stats = compile_prefix(drive, "stocks-flow", _D1)
    assert stats["stale"] == 1
    assert _symbols(drive, _D1) == ["AAA", "EEE"]


def test_genuine_snapshots_compile_exactly_as_before():
    drive = FakeFlowDrive({
        _D0: {compiled_name("stocks-flow", _D0): flow_csv(*_TAPE_D0)},
        _D1: {"stocks-flow-20261204-1000.csv": flow_csv(_TAPE_D1[0]),
              "stocks-flow-20261204-1100.csv": flow_csv(*_TAPE_D1)},
    })
    stats = compile_prefix(drive, "stocks-flow", _D1)
    assert (stats["snapshots"], stats["stale"], stats["rows_in"], stats["duplicates"]) == (2, 0, 3, 1)


def test_yesterdays_rows_in_a_mostly_genuine_snapshot_are_dropped_one_by_one():
    # A snapshot from the session's first minutes: today's prints have not yet
    # pushed all of yesterday's off the page. Under the snapshot threshold
    # (1 of 3 rows), so the snapshot is kept and only BBB goes.
    drive = FakeFlowDrive({
        _D0: {compiled_name("stocks-flow", _D0): flow_csv(*_TAPE_D0)},
        _D1: {"stocks-flow-20261204-0931.csv": flow_csv(_TAPE_D0[1], *_TAPE_D1)},
    })
    stats = compile_prefix(drive, "stocks-flow", _D1)
    assert (stats["snapshots"], stats["stale"], stats["prior_rows"]) == (1, 0, 1)
    assert _symbols(drive, _D1) == ["AAA", "EEE"]


def test_dry_run_reports_the_stale_snapshot_and_uploads_nothing():
    drive = FakeFlowDrive({
        _D1: {"stocks-flow-20261204-0400.csv": flow_csv(*_TAPE_D0),
              "stocks-flow-20261204-1029.csv": flow_csv(*_TAPE_D1)},
    })
    assert compile_prefix(drive, "stocks-flow", _D1, dry_run=True)["stale"] == 1
    assert compiled_name("stocks-flow", _D1) not in drive.folders[_D1]


def test_prior_compiled_keys_skips_a_date_with_no_compiled_file():
    # 12-02 was a session with no usable scrape; 12-03's prior file is 12-01's.
    drive = FakeFlowDrive({
        "2026-12-01": {compiled_name("etfs-flow", "2026-12-01"): flow_csv(*_TAPE_D0)},
        "2026-12-02": {"unusual-etfs-20261202-1220.csv": "x"},
        "2026-12-03": {},
    })
    prior_date, keys = prior_compiled_keys(drive, "etfs-flow", "2026-12-03")
    assert prior_date == "2026-12-01" and len(keys) == 4
    # The other prefix has no compiled file anywhere: no evidence, not an error.
    assert prior_compiled_keys(drive, "stocks-flow", "2026-12-03") == (None, set())


def test_prior_compiled_keys_never_reads_the_date_itself_or_a_later_one():
    drive = FakeFlowDrive({
        _D1: {compiled_name("stocks-flow", _D1): flow_csv(*_TAPE_D1)},
        "2026-12-07": {compiled_name("stocks-flow", "2026-12-07"): flow_csv(*_TAPE_D1)},
    })
    assert prior_compiled_keys(drive, "stocks-flow", _D1) == (None, set())


def test_prior_compiled_lookup_is_bounded():
    # A compiled file further back than the bound is not worth the round-trips:
    # a stale snapshot can only hold the session right before it.
    empty = {f"2026-11-{d:02d}": {} for d in range(2, 2 + PRIOR_LOOKBACK_FOLDERS)}
    drive = FakeFlowDrive({"2026-11-01": {compiled_name("stocks-flow", "2026-11-01"): flow_csv(*_TAPE_D0)},
                           **empty, "2026-11-30": {}})
    assert prior_compiled_keys(drive, "stocks-flow", "2026-11-30") == (None, set())


# ── an open session is not compiled by the scheduled mode ────────────────────

def _et(iso, hh, mm):
    y, m, d = (int(x) for x in iso.split("-"))
    return datetime(y, m, d, hh, mm, tzinfo=ET)


def test_session_closed():
    assert session_closed("2026-12-03", _et(_D1, 6, 37))          # a past date
    assert not session_closed(_D1, _et(_D1, 6, 37))              # today, pre-market
    assert not session_closed(_D1, _et(_D1, 15, 59))
    assert session_closed(_D1, _et(_D1, 16, 0))                  # inclusive: the close
    assert not session_closed("2026-12-07", _et(_D1, 23, 0))     # a future date


def test_scheduled_mode_does_not_compile_an_open_session():
    # 2026-12-04: the 22:30 UTC cron arrived 13 hours late, at 06:37 ET, and
    # compiled "today" from the only snapshot there was.
    drive = FakeFlowDrive({_D1: {"stocks-flow-20261204-1029.csv": flow_csv(*_TAPE_D1)}})
    compile_date(drive, _D1, skip_existing=True, now=_et(_D1, 11, 0))
    assert compiled_name("stocks-flow", _D1) not in drive.folders[_D1]
    # The same pass after the close compiles it.
    compile_date(drive, _D1, skip_existing=True, now=_et(_D1, 17, 30))
    assert _symbols(drive, _D1) == ["AAA", "EEE"]


def test_the_laptop_pacemaker_compile_right_after_the_close_is_not_held_back():
    # pacemaker.sh --unusual-time "" compiles after its last flow scrape at
    # 21:00 UTC, which is 16:00 ET in winter. That pass must still compile today.
    drive = FakeFlowDrive({_D1: {"stocks-flow-20261204-1600.csv": flow_csv(*_TAPE_D1)}})
    compile_date(drive, _D1, skip_existing=True, now=_et(_D1, 16, 1))
    assert _symbols(drive, _D1) == ["AAA", "EEE"]


def test_a_hand_run_compile_of_an_open_session_is_still_allowed():
    drive = FakeFlowDrive({_D1: {"stocks-flow-20261204-1029.csv": flow_csv(*_TAPE_D1)}})
    compile_date(drive, _D1, now=_et(_D1, 11, 0))
    assert _symbols(drive, _D1) == ["AAA", "EEE"]


def test_a_range_compile_gives_each_date_the_file_before_it():
    # Dates compile oldest first, so D0's fresh compiled file is what exposes
    # the stale snapshot under D1 in the same run.
    drive = FakeFlowDrive({
        _D0: {"stocks-flow-20261203-1600.csv": flow_csv(*_TAPE_D0)},
        _D1: {"stocks-flow-20261204-1000.csv": flow_csv(*_TAPE_D0),
              "stocks-flow-20261204-1100.csv": flow_csv(*_TAPE_D1)},
    })
    folders = drive.list_date_folders()
    for d in (_D0, _D1):
        compile_date(drive, d, skip_existing=True, folders=folders, now=_et("2026-12-05", 9, 0))
    assert _symbols(drive, _D0) == ["AAA", "BBB", "CCC", "DDD"]
    assert _symbols(drive, _D1) == ["AAA", "EEE"]
