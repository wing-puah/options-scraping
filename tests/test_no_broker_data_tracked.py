"""No real broker data in a tracked file.

This repo is public and the hourly autosync pushes every tracked file. On 2026-08-12 a real IBKR
snapshot (53 trades, 17 positions) was saved as `tests/fixtures/ibkr_snapshot_2026-07-22.json`
and sat on GitHub until it was purged from history on 2026-12-22. `.gitignore` protects the
folders where broker data belongs (`/journal/`, `portfolio/input/`), and the sync's own checks
look only for credentials, so nothing noticed a trade export saved somewhere else.

Two checks over `git ls-files`:

1. A tracked DATA file (json, csv, xml, ...) that carries two or more broker-export field names
   fails unless it is listed in ALLOWED_DATA with the reason it is synthetic.
2. An IBKR-style account number in ANY tracked text file fails unless it is one of the made-up
   ids in SYNTHETIC_ACCOUNT_IDS.

Code and docs are not checked for field names: they name those fields legitimately. A test that
needs broker-shaped rows builds them inline with made-up values, as tests/test_journal_flexparse.py
does.
"""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]

# File types that hold data rather than code or prose.
DATA_SUFFIXES = {".json", ".jsonl", ".csv", ".tsv", ".xml", ".txt", ".log", ".yml", ".yaml"}

# Field names an IBKR export carries: Flex XML attributes, Client Portal JSON keys, and the
# snake_case names the removed snapshot used. Compared case-insensitively.
EXPORT_FIELDS = (
    "realized_pnl", "realizedpnl", "fifopnlrealized", "unrealized_pnl", "unrealizedpnl",
    "trade_id", "tradeid", "order_id", "orderid", "iborderid", "contract_id", "conid",
    "accountid", "account_id", "acctalias", "netliquidation",
)
_FIELD = re.compile(r"(?<![A-Za-z0-9_])(" + "|".join(EXPORT_FIELDS) + r")(?![A-Za-z0-9_])", re.I)
MIN_FIELDS = 2  # one such word can be a coincidence; two is the shape of an export

# IBKR account numbers: U + digits (live), DU (paper), F (advisor master).
_ACCOUNT_ID = re.compile(r"(?<![A-Za-z0-9])[DF]?U\d{6,9}(?![A-Za-z0-9])")
# Made-up ids that tests and docstrings may use. Add a new one here, never a real one.
SYNTHETIC_ACCOUNT_IDS = {"U1234567"}

# Tracked data files that look like an export but are synthetic: path -> why.
ALLOWED_DATA: dict[str, str] = {}

MOVE_IT = (
    "Real broker data never goes in a tracked file: this repo is public. Keep it under /journal/ "
    "or portfolio/input/ (both gitignored). If the file is synthetic, list it in ALLOWED_DATA in "
    "tests/test_no_broker_data_tracked.py with the reason."
)


def export_fields(text: str) -> set[str]:
    """The distinct broker-export field names in `text`, lower-cased."""
    return {m.lower() for m in _FIELD.findall(text)}


def foreign_account_ids(text: str) -> set[str]:
    """Account-number-shaped strings in `text` that are not known made-up ids."""
    return set(_ACCOUNT_ID.findall(text)) - SYNTHETIC_ACCOUNT_IDS


def tracked_files(root: Path = ROOT) -> list[Path]:
    try:
        out = subprocess.run(["git", "ls-files", "-z"], cwd=root, capture_output=True,
                             text=True, check=True, timeout=30).stdout
    except (OSError, subprocess.SubprocessError):
        pytest.skip("not a git checkout, so there is no list of tracked files to check")
    return [root / name for name in out.split("\0") if name]


def read_text(path: Path) -> str | None:
    """The file's text, or None for a binary file or one deleted from the working tree."""
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None


# ---------- the detectors ----------

def _made_up_account(digits: str = "7654321") -> str:
    # Built at run time so this file does not itself contain an unlisted account number.
    return "U" + digits


def test_the_shape_of_the_removed_snapshot_is_caught():
    snapshot = {
        "snapshot_datetime_utc": "2026-01-01T00:00:00Z",
        "trades": [{"commission": -1.0, "net_amount": 100.0, "order_id": 1, "price": 1.0,
                    "realized_pnl": 0.0, "sec_type": "OPT", "side": "B", "size": 1,
                    "symbol": "XYZ", "trade_id": "t1", "trade_time": "2026-01-01"}],
        "open_positions": [{"average_price": 1.0, "contract_description": "XYZ", "contract_id": 1,
                            "market_price": 1.0, "position": 1, "unrealized_pnl": 0.0}],
    }
    found = export_fields(json.dumps(snapshot))
    assert {"order_id", "realized_pnl", "trade_id", "contract_id", "unrealized_pnl"} <= found
    assert len(found) >= MIN_FIELDS


def test_flex_xml_and_client_portal_names_are_caught():
    flex = '<Trade accountId="x" tradeID="1" ibOrderID="2" fifoPnlRealized="0" conid="3"/>'
    assert export_fields(flex) == {"accountid", "tradeid", "iborderid", "fifopnlrealized", "conid"}
    assert export_fields('{"NetLiquidation": {"amount": 1}, "acctAlias": "a"}') == {
        "netliquidation", "acctalias"}


def test_ordinary_data_is_not_caught():
    assert export_fields("date,ticker,strike,expiry,entry_price,exit_price,pnl_pct\n") == set()
    # A longer word that merely contains a field name is not a field name.
    assert export_fields("preorder_id_map, reconidered, trade_ideas") == set()


def test_account_numbers_are_told_from_made_up_ones_and_from_lookalikes():
    real_shaped = _made_up_account()
    assert foreign_account_ids(f'"account": "{real_shaped}"') == {real_shaped}
    assert foreign_account_ids("paper D" + real_shaped) == {"D" + real_shaped}
    assert foreign_account_ids('"account_id": "U1234567"') == set()      # the listed made-up id
    assert foreign_account_ids("U12345, UUID12345678, SKU1234567, 0xU1234567A") == set()


# ---------- the repo ----------

def test_no_tracked_data_file_looks_like_a_broker_export():
    hits = []
    for path in tracked_files():
        rel = path.relative_to(ROOT).as_posix()
        if path.suffix.lower() not in DATA_SUFFIXES or rel in ALLOWED_DATA:
            continue
        text = read_text(path)
        fields = export_fields(text) if text else set()
        if len(fields) >= MIN_FIELDS:
            hits.append(f"{rel}: {', '.join(sorted(fields))}")
    assert not hits, "tracked data file(s) with broker-export fields:\n  " + "\n  ".join(hits) + "\n" + MOVE_IT


def test_no_tracked_file_carries_an_account_number():
    hits = []
    for path in tracked_files():
        text = read_text(path)
        ids = foreign_account_ids(text) if text else set()
        if ids:
            # Say where, not what: the failure message may end up in a public CI log.
            hits.append(f"{path.relative_to(ROOT).as_posix()}: {len(ids)} account-number-shaped string(s)")
    assert not hits, "tracked file(s) with an IBKR-style account number:\n  " + "\n  ".join(hits) + "\n" + MOVE_IT


def test_every_allow_listed_file_still_exists_and_has_a_reason():
    for rel, why in ALLOWED_DATA.items():
        assert (ROOT / rel).is_file(), f"{rel} is allow-listed but gone: drop it from ALLOWED_DATA"
        assert why.strip(), f"{rel} is allow-listed with no reason"
