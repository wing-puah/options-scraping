"""
Fetcher for the option legs `focus_structures`'s weekly trades need.

`focus_structures` (research/pre-registrations/f3_structure/focus_structures.md)
opens six structures a week on NVDA, GOOGL, SMH, TSM and GLD on a $5 strike
grid. While a primary trade awaits a contract, the study prints NOT BUILT —
AWAITING SCRAPE. Targets come from `focus_structures.fetch_targets`, recomputed
from the cache on every run, so the loop resumes and a strike proven unlisted
moves the walk to the next one.

  --scope primary  (default) the graded trades, 2024 on
  --scope all      also the 45-day cells and GLD 2022-2023

A real fetch REFUSES (exit 3) while another option-cache writer runs. A network
outage stops it (exit 6). `--dry-run` touches no network and no file. Needs
BARCHART_EMAIL/BARCHART_PASSWORD. Run `python3 scripts/backup_research_caches.py
push` after it.

Usage:
  python3 scripts/collector/study_legs/f3_structure/fetch_focus_structures_legs.py --dry-run
  python3 scripts/collector/study_legs/f3_structure/fetch_focus_structures_legs.py --limit 100
"""
from __future__ import annotations

import argparse
import asyncio
import logging
import os
import sys
from collections import Counter
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[4]
load_dotenv(ROOT / ".env")
sys.path.insert(0, str(ROOT))

from lib.logger import setup_logging  # noqa: E402
from scripts.backtest_study.f3_structure import focus_structures as FS  # noqa: E402
from scripts.collector.study_legs.f1_selection.fetch_mechanical_baseline_legs import (  # noqa: E402
    EXIT_OTHER_WRITER, other_writers,
)
from scripts.collector.study_legs.f1_selection.fetch_mechanical_legs import (  # noqa: E402
    BACKUP_REMINDER, to_contracts,
)

log = logging.getLogger("fetch_focus_structures_legs")

SCOPES = ("primary", "all")


async def fetch(targets: list[dict], headless: bool, timeout_ms: int) -> int:
    from scripts.backtest.shared.history import fetch_option_histories
    contracts = to_contracts(targets)
    needed = {c["key"]: t["needed"] for c, t in zip(contracts, targets) if t.get("needed")}
    series, _details = await fetch_option_histories(
        contracts, headless, timeout_ms, needed_dates=needed, retry_unlisted=True)
    return sum(1 for c in contracts if series.get(c["key"]))


def main(argv=None) -> int:
    setup_logging()
    log.setLevel(logging.INFO)
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true",
                    help="Print the contract count; no network, no write.")
    ap.add_argument("--list", action="store_true",
                    help="With --dry-run, also print every contract.")
    ap.add_argument("--scope", default="primary", choices=SCOPES,
                    help="primary (default): graded trades; all: also 45 DTE and GLD 2022-23.")
    ap.add_argument("--limit", type=int, default=None,
                    help="Fetch at most N contracts this run (resumable).")
    ap.add_argument("--no-headless", action="store_true", help="Visible browser.")
    ap.add_argument("--timeout-ms", type=int, default=15000)
    args = ap.parse_args(argv)

    if not args.dry_run:
        busy = other_writers()
        if busy:
            pid, pat = busy[0]
            print(f"REFUSED: another option-cache writer is running (PID {pid}, "
                  f"matched {pat!r}). One writer at a time.", file=sys.stderr)
            return EXIT_OTHER_WRITER

    targets = FS.plan(args.scope)
    todo = targets if args.limit is None else targets[:args.limit]
    by = Counter(t["category"] for t in targets)
    cats = "  ".join(f"{k}={v}" for k, v in sorted(by.items()))
    kinds = Counter(t["opt_type"] for t in targets)
    print(f"unique contracts to fetch ({args.scope}): {len(targets)}  "
          f"calls={kinds['Call']} puts={kinds['Put']}  "
          f"re-fetches={sum(1 for t in targets if t.get('needed'))}  {cats}")
    exps = Counter(t["expiration"] for t in targets)
    print(f"expiries named: {len(exps)}  "
          f"({min(exps).isoformat() if exps else '-'} -> {max(exps).isoformat() if exps else '-'})")
    if args.limit is not None:
        print(f"this run fetches at most {args.limit}")
    if args.dry_run:
        if args.list:
            for t in todo:
                print(f"  {t['ticker']:<6} {t['expiration'].isoformat()} "
                      f"{t['strike']:>9.2f}{t['opt_type'][0]}  {t['category']}"
                      + (f"  re-fetch from {t['needed']}" if t.get("needed") else ""))
        print("[dry-run] nothing fetched")
        print(BACKUP_REMINDER)
        return 0
    if not todo:
        print("Nothing to fetch.")
        return 0
    from scripts.backtest.shared.history import EXIT_NETWORK_OUTAGE, NetworkOutage
    headless = not args.no_headless and os.getenv("SCRAPE_HEADLESS", "true").lower() == "true"
    try:
        got = asyncio.run(fetch(todo, headless, args.timeout_ms))
    except NetworkOutage as e:
        log.error("network outage: %d of %d fetches failed — stopped; what was "
                  "written is kept, re-run when online", e.n_failed, e.n_total)
        print(BACKUP_REMINDER)
        return EXIT_NETWORK_OUTAGE
    print(f"fetched {got} of {len(todo)} requested; "
          f"{len(targets) - len(todo)} left for a later run")
    print(BACKUP_REMINDER)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
