# spy_benchmark — per-era record

**Question.** Do the deployed picks beat a SPY call spread on the same dates: the ARM M1 wrap (ATM/+5%, the pick's own expiry, same entry day, same exit profile) on SPY instead of the pick's ticker? P2 of the 2026-10-13 plan; post hoc, and not a programme_gate input.

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../../README.md) for why this folder exists.


## era v4 · inputs a5f1fab · sha c8b1f4e — recorded 2026-10-15
<!-- key era=v4 sha=c8b1f4e inputs=a5f1fab -->

population  1,020 results · 2,021 proxy · 3,417 analysis · 845 spy_vix_daily_full  (inputs dated 2026-10-06 23:39 … 2026-10-12 22:05)
run         2026-10-15 12:15:18 · git c8b1f4e (main, working tree dirty) · exit 0 · 16.5s
command     python -m scripts.backtest_study.f1_selection.benchmark.spy_benchmark
excerpt     verdict

```
VERDICT (headline basis, SB-UNIT = pick): DOES-NOT-BEAT
  Not a programme_gate input: recorded beside the gate, never changing it.
  pairs written to backtests/study_output/spy_benchmark-pairs.csv
```


## era v4 · inputs 61bda3a · sha 3dae88d — recorded 2026-10-26
<!-- key era=v4 sha=3dae88d inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 19:31:35 · git 3dae88d (main, working tree dirty) · exit 0 · 35.0s
command     python -m scripts.backtest_study.f1_selection.benchmark.spy_benchmark
excerpt     verdict

```
VERDICT: NOT BUILT — AWAITING SCRAPE
  The census is the recorded result. No outcome was computed: no SPY
  wrap was priced or replayed.
  Operator-run steps, in order (none runs from here):
    1. python3 scripts/collector/study_legs/fetch_mechanical_legs.py --arms SPY --no-v3 --dry-run   (approve the count, then --limit N)
    2. python3 scripts/backup_research_caches.py push
    3. re-run this study; a fetch can expose nearer strikes, so steps 1-3 repeat until nothing awaits
```


## era v4 · inputs 61bda3a · sha bb945a6 — recorded 2026-11-10
<!-- key era=v4 sha=bb945a6 inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-11-10 10:55:55 · git bb945a6 (main, working tree clean) · exit 0 · 50.3s
command     python -m scripts.backtest_study.f1_selection.benchmark.spy_benchmark
excerpt     verdict

```
VERDICT (headline basis, SB-UNIT = pick): DOES-NOT-BEAT
  Not a programme_gate input: recorded beside the gate, never changing it.
  pairs written to backtests/study_output/spy_benchmark-pairs.csv
```


## era v4 · inputs 2f45ae6 · sha 436c8f7 — recorded 2026-11-26
<!-- key era=v4 sha=436c8f7 inputs=2f45ae6 -->

population  1,214 results · 2,286 proxy · 3,826 analysis · 878 spy_vix_daily_full · 703 BaselineDaily  (inputs dated 2026-11-26 11:38 … 2026-11-26 14:01)
run         2026-11-26 15:08:23 · git 436c8f7 (main, working tree clean) · exit 0 · 7.9s
command     python -m scripts.backtest_study.f1_selection.benchmark.spy_benchmark
excerpt     verdict

```
VERDICT: NOT BUILT — AWAITING SCRAPE
  The census is the recorded result. No outcome was computed: no SPY
  wrap was priced or replayed.
  Operator-run steps, in order (none runs from here):
    1. python3 scripts/collector/study_legs/f1_selection/fetch_mechanical_legs.py --arms SPY --no-v3 --dry-run   (approve the count, then --limit N)
    2. python3 scripts/backup_research_caches.py push
    3. re-run this study; a fetch can expose nearer strikes, so steps 1-3 repeat until nothing awaits
```


## era v4 · inputs e7318a6 · sha f04686e — recorded 2026-11-27
<!-- key era=v4 sha=f04686e inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:19:06 · git f04686e (main, working tree clean) · exit 0 · 7.9s
command     python -m scripts.backtest_study.f1_selection.benchmark.spy_benchmark
excerpt     verdict

```
VERDICT: NOT BUILT — AWAITING SCRAPE
  The census is the recorded result. No outcome was computed: no SPY
  wrap was priced or replayed.
  Operator-run steps, in order (none runs from here):
    1. python3 scripts/collector/study_legs/f1_selection/fetch_mechanical_legs.py --arms SPY --no-v3 --dry-run   (approve the count, then --limit N)
    2. python3 scripts/backup_research_caches.py push
    3. re-run this study; a fetch can expose nearer strikes, so steps 1-3 repeat until nothing awaits
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 20:55:39 · git e8626ed (main, working tree clean) · exit 0 · 12.8s
command     python -m scripts.backtest_study.f1_selection.benchmark.spy_benchmark
excerpt     verdict

```
VERDICT: NOT BUILT — AWAITING SCRAPE
  The census is the recorded result. No outcome was computed: no SPY
  wrap was priced or replayed.
  Operator-run steps, in order (none runs from here):
    1. python3 scripts/collector/study_legs/f1_selection/fetch_mechanical_legs.py --arms SPY --no-v3 --dry-run   (approve the count, then --limit N)
    2. python3 scripts/backup_research_caches.py push
    3. re-run this study; a fetch can expose nearer strikes, so steps 1-3 repeat until nothing awaits
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:12:04 · git 79e087e (main, working tree clean) · exit 0 · 14.1s
command     python -m scripts.backtest_study.f1_selection.benchmark.spy_benchmark
excerpt     verdict

```
VERDICT: NOT BUILT — AWAITING SCRAPE
  The census is the recorded result. No outcome was computed: no SPY
  wrap was priced or replayed.
  Operator-run steps, in order (none runs from here):
    1. python3 scripts/collector/study_legs/f1_selection/fetch_mechanical_legs.py --arms SPY --no-v3 --dry-run   (approve the count, then --limit N)
    2. python3 scripts/backup_research_caches.py push
    3. re-run this study; a fetch can expose nearer strikes, so steps 1-3 repeat until nothing awaits
```

