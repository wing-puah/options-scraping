# mechanical_baseline — per-era record

**Question.** Does a fixed rule with no model and no flow data make money on its own: one SPY ATM/+5% call vertical bought on the first session of each week, at the monthly expiry nearest 65 DTE, under the shipped debit exits? Graded against zero, against SPY's own drift (ARM H), a random flow ticker (ARM RND) and the v4 book (ARM BK).

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../../README.md) for why this folder exists.


## era v4 · inputs 61bda3a · sha 5ac1a8e — recorded 2026-11-11
<!-- key era=v4 sha=5ac1a8e inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-11-11 14:36:38 · git 5ac1a8e (main, working tree clean) · exit 0 · 563.1s
command     python -m scripts.backtest_study.f1_selection.benchmark.mechanical_baseline
excerpt     verdict

```
VERDICT: NO-REPLACEMENT
  ARM X NULL  ·  ARM H NEGATIVE-ALPHA  ·  ARM RND NOT BUILT — AWAITING SCRAPE (not in the study token)  ·  ARM BK NULL
  BOOK-BETTER takes precedence. Nothing ships from the retrospective.
```


## Graded by `study_review` — 2026-11-16

Two analysts and a validator graded the 2026-11-11 report (v4, sha 5ac1a8e) against the registration. They agree on every row, and the validator found no transcription errors.

- **Verdict:** `NO-REPLACEMENT` stands. `ARM X` fails C1 only. `ARM H` and `ARM BK` v3 meet their criteria. `ARM BK` v4 fails C1.
- **Not graded:** `ARM RND`, the C5 overfitting check and the forward read. Each prints no figure to grade.
- **Fault in the report:** the study token reads `NO-REPLACEMENT` while a line says `BOOK-BETTER takes precedence`. The registration ties `BOOK-BETTER` to `ARM BK` printing `TRAILS-BOOK`, and v4 prints `NULL`. Both analysts declined to grade the token. The wording needs a ruling.
- **Count mismatch:** the v3 census drops 1 date and the graded block drops 2, and the v4 graded block prints `no_spot=1` where the census does not.

## era v4 · inputs 2f45ae6 · sha 436c8f7 — recorded 2026-11-26
<!-- key era=v4 sha=436c8f7 inputs=2f45ae6 -->

population  1,214 results · 2,286 proxy · 3,826 analysis · 878 spy_vix_daily_full · 703 BaselineDaily  (inputs dated 2026-11-26 11:38 … 2026-11-26 14:01)
run         2026-11-26 14:47:32 · git 436c8f7 (main, working tree clean) · exit 0 · 658.5s
command     python -m scripts.backtest_study.f1_selection.benchmark.mechanical_baseline
excerpt     verdict

```
VERDICT: NOT BUILT — AWAITING SCRAPE
  PRIMARY: NOT BUILT — AWAITING SCRAPE — 84 primary trades await a fetch.
  No outcome was computed for any arm: no R, no P&L, no CI.
  Operator-run steps, in order (none runs from here):
    1. python3 scripts/collector/study_legs/f1_selection/fetch_mechanical_baseline_legs.py --dry-run   (then --limit N)
    2. python3 scripts/backup_research_caches.py push
    3. re-run this study; a fetch can expose a nearer strike, so steps 1-3
       repeat until no primary trade awaits
  It does not run while mechanical_benchmark's ARM U loop runs: one writer.
```


## era v4 · inputs e7318a6 · sha 49ea5c9 — recorded 2026-11-27
<!-- key era=v4 sha=49ea5c9 inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 13:49:46 · git 49ea5c9 (main, working tree clean) · exit 0 · 873.6s
command     python -m scripts.backtest_study.f1_selection.benchmark.mechanical_baseline
excerpt     verdict

```
VERDICT: NOT BUILT — AWAITING SCRAPE
  PRIMARY: NOT BUILT — AWAITING SCRAPE — 22 primary trades await a fetch.
  No outcome was computed for any arm: no R, no P&L, no CI.
  Operator-run steps, in order (none runs from here):
    1. python3 scripts/collector/study_legs/f1_selection/fetch_mechanical_baseline_legs.py --dry-run   (then --limit N)
    2. python3 scripts/backup_research_caches.py push
    3. re-run this study; a fetch can expose a nearer strike, so steps 1-3
       repeat until no primary trade awaits
  It does not run while mechanical_benchmark's ARM U loop runs: one writer.
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 20:30:32 · git e8626ed (main, working tree clean) · exit 0 · 762.2s
command     python -m scripts.backtest_study.f1_selection.benchmark.mechanical_baseline
excerpt     verdict

```
VERDICT: NOT BUILT — AWAITING SCRAPE
  PRIMARY: NOT BUILT — AWAITING SCRAPE — 17 primary trades await a fetch.
  No outcome was computed for any arm: no R, no P&L, no CI.
  Operator-run steps, in order (none runs from here):
    1. python3 scripts/collector/study_legs/f1_selection/fetch_mechanical_baseline_legs.py --dry-run   (then --limit N)
    2. python3 scripts/backup_research_caches.py push
    3. re-run this study; a fetch can expose a nearer strike, so steps 1-3
       repeat until no primary trade awaits
  It does not run while mechanical_benchmark's ARM U loop runs: one writer.
```


## era v4 · inputs 2f409ba · sha 5c68114 — recorded 2026-12-26
<!-- key era=v4 sha=5c68114 inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 00:30:27 · git 5c68114 (main, working tree clean) · exit 0 · 902.3s
command     python -m scripts.backtest_study.f1_selection.benchmark.mechanical_baseline
excerpt     verdict

```
VERDICT: NOT BUILT — AWAITING SCRAPE
  ARM X NULL  ·  ARM H NEGATIVE-ALPHA  ·  ARM RND NOT BUILT — AWAITING SCRAPE (not in the study token)  ·  ARM BK NOT BUILT — AWAITING SCRAPE
  BOOK-BETTER takes precedence. Nothing ships from the retrospective.
```

