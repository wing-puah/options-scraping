# direction_hit — per-era record

**Question.** Does anything known at entry (17 fixed features: market labels, SPY and VIX, the rollup columns, DTE, index ETF, the underlying's own 20-day return and 50-SMA position, sector) predict that the underlying moves the play's way over the hold? One walk-forward logistic model, graded by out-of-sample AUC.

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../../README.md) for why this folder exists.


## era v4 · inputs 4b1c61f · sha 92d5bc8 — recorded 2026-10-12
<!-- key era=v4 sha=92d5bc8 inputs=4b1c61f -->

population  1,020 results · 2,021 proxy · 3,417 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-28 12:45 … 2026-10-06 23:39)
run         2026-10-12 21:14:57 · git 92d5bc8 (main, working tree dirty) · exit 0 · 27.8s
command     python -m scripts.backtest_study.f1_selection.signal.direction_hit
excerpt     verdict

```
VERDICT
  v4 OOS AUC 0.525 CI95 [0.484, 0.563]; v3 OOS AUC 0.564; PBO 0.085
  >>> direction_hit MODEL (all directional, v4): NULL <<<
  secondary, Tier A/B: NULL (AUC 0.519 [0.468, 0.576])
  forward: STILL-OPEN
  Nothing ships from this study. PREDICTS would let the operator consider a registered filter or tie-break.
```


## era v4 · inputs 680ab84 · sha 6673795 — recorded 2026-10-20
<!-- key era=v4 sha=6673795 inputs=680ab84 -->

population  1,093 results · 2,131 proxy · 3,534 analysis · 851 spy_vix_daily_full  (inputs dated 2026-10-20 07:29 … 2026-10-20 07:36)
run         2026-10-20 07:36:09 · git 6673795 (claude/awesome-cori-bhcchi, working tree clean) · exit 0 · 68.0s
command     python -m scripts.backtest_study.f1_selection.signal.direction_hit
excerpt     verdict

```
VERDICT
  v4 OOS AUC 0.526 CI95 [0.492, 0.562]; v3 OOS AUC 0.563; PBO 0.120
  >>> direction_hit MODEL (all directional, v4): NULL <<<
  secondary, Tier A/B: NULL (AUC 0.505 [0.458, 0.555])
  forward: STILL-OPEN
  Nothing ships from this study. PREDICTS would let the operator consider a registered filter or tie-break.
```


## era v4 · inputs 61bda3a · sha 3dae88d — recorded 2026-10-26
<!-- key era=v4 sha=3dae88d inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 19:34:08 · git 3dae88d (main, working tree dirty) · exit 0 · 166.6s
command     python -m scripts.backtest_study.f1_selection.signal.direction_hit
excerpt     verdict

```
VERDICT
  v4 OOS AUC 0.526 CI95 [0.491, 0.562]; v3 OOS AUC 0.564; PBO 0.043
  >>> direction_hit MODEL (all directional, v4): NULL <<<
  secondary, Tier A/B: NULL (AUC 0.499 [0.447, 0.552])
  forward: STILL-OPEN
  Nothing ships from this study. PREDICTS would let the operator consider a registered filter or tie-break.
```


## era v4 · inputs 2f45ae6 · sha 436c8f7 — recorded 2026-11-26
<!-- key era=v4 sha=436c8f7 inputs=2f45ae6 -->

population  1,214 results · 2,286 proxy · 3,826 analysis · 878 spy_vix_daily_full · 703 BaselineDaily  (inputs dated 2026-11-26 11:38 … 2026-11-26 14:01)
run         2026-11-26 15:10:35 · git 436c8f7 (main, working tree clean) · exit 0 · 27.6s
command     python -m scripts.backtest_study.f1_selection.signal.direction_hit
excerpt     verdict

```
VERDICT
  v4 OOS AUC 0.514 CI95 [0.480, 0.549]; v3 OOS AUC 0.564; PBO 0.028
  >>> direction_hit MODEL (all directional, v4): NULL <<<
  secondary, Tier A/B: NULL (AUC 0.488 [0.437, 0.540])
  forward: STILL-OPEN
  Nothing ships from this study. PREDICTS would let the operator consider a registered filter or tie-break.
```


## era v4 · inputs e7318a6 · sha f04686e — recorded 2026-11-27
<!-- key era=v4 sha=f04686e inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:20:58 · git f04686e (main, working tree clean) · exit 0 · 36.7s
command     python -m scripts.backtest_study.f1_selection.signal.direction_hit
excerpt     verdict

```
VERDICT
  v4 OOS AUC 0.513 CI95 [0.477, 0.550]; v3 OOS AUC 0.564; PBO 0.047
  >>> direction_hit MODEL (all directional, v4): NULL <<<
  secondary, Tier A/B: NULL (AUC 0.491 [0.440, 0.542])
  forward: STILL-OPEN
  Nothing ships from this study. PREDICTS would let the operator consider a registered filter or tie-break.
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 21:00:04 · git e8626ed (main, working tree clean) · exit 0 · 49.9s
command     python -m scripts.backtest_study.f1_selection.signal.direction_hit
excerpt     verdict

```
VERDICT
  v4 OOS AUC 0.510 CI95 [0.475, 0.546]; v3 OOS AUC 0.564; PBO 0.036
  >>> direction_hit MODEL (all directional, v4): NULL <<<
  secondary, Tier A/B: NULL (AUC 0.487 [0.439, 0.537])
  forward: STILL-OPEN
  Nothing ships from this study. PREDICTS would let the operator consider a registered filter or tie-break.
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:15:06 · git 79e087e (main, working tree clean) · exit 0 · 28.5s
command     python -m scripts.backtest_study.f1_selection.signal.direction_hit
excerpt     verdict

```
VERDICT
  v4 OOS AUC 0.510 CI95 [0.475, 0.546]; v3 OOS AUC 0.564; PBO 0.036
  >>> direction_hit MODEL (all directional, v4): NULL <<<
  secondary, Tier A/B: NULL (AUC 0.487 [0.439, 0.537])
  forward: STILL-OPEN
  Nothing ships from this study. PREDICTS would let the operator consider a registered filter or tie-break.
```

