# adaptive_ladder — per-era record

**Question.** Does a fixed procedure that re-picks one of six selection rules from trailing results known before each monthly rebalance beat the shipped ladder (M0), walk-forward, in R per budget slot per date?

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../../README.md) for why this folder exists.


## era v4 · inputs 4b1c61f · sha f59b776 — recorded 2026-10-12
<!-- key era=v4 sha=f59b776 inputs=4b1c61f -->

population  1,020 results · 2,021 proxy · 3,417 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-28 12:45 … 2026-10-06 23:39)
run         2026-10-12 20:41:50 · git f59b776 (main, working tree dirty) · exit 0 · 2.3s
command     python -m scripts.backtest_study.f1_selection.regime.adaptive_ladder
excerpt     verdict

```
VERDICT
  >>> adaptive_ladder WALK-FORWARD (in-sample dates, v4, adapter - M0): ADAPTS <<<
  oracle (hindsight): M5; switches 1; PBO 0.161
  >>> adaptive_ladder FORWARD (adapter - M0): STILL-OPEN <<<
  The forward verdict of record is the first run printing a token other than STILL-OPEN.
  Nothing ships from this study. An ADAPTS lets the operator consider a deployment-rules change.
```


## era v4 · inputs 61bda3a · sha 3dae88d — recorded 2026-10-26
<!-- key era=v4 sha=3dae88d inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 19:01:44 · git 3dae88d (main, working tree dirty) · exit 0 · 97.0s
command     python -m scripts.backtest_study.f1_selection.regime.adaptive_ladder
excerpt     verdict

```
VERDICT
  >>> adaptive_ladder WALK-FORWARD (in-sample dates, v4, adapter - M0): NULL <<<
  oracle (hindsight): M5; switches 1; PBO 0.586
  >>> adaptive_ladder FORWARD (adapter - M0): STILL-OPEN <<<
  The forward verdict of record is the first run printing a token other than STILL-OPEN.
  Nothing ships from this study. An ADAPTS lets the operator consider a deployment-rules change.
```


## era v4 · inputs 2f45ae6 · sha 436c8f7 — recorded 2026-11-26
<!-- key era=v4 sha=436c8f7 inputs=2f45ae6 -->

population  1,214 results · 2,286 proxy · 3,826 analysis · 878 spy_vix_daily_full · 703 BaselineDaily  (inputs dated 2026-11-26 11:38 … 2026-11-26 14:01)
run         2026-11-26 15:09:00 · git 436c8f7 (main, working tree clean) · exit 0 · 2.3s
command     python -m scripts.backtest_study.f1_selection.regime.adaptive_ladder
excerpt     verdict

```
VERDICT
  >>> adaptive_ladder WALK-FORWARD (in-sample dates, v4, adapter - M0): NULL <<<
  oracle (hindsight): M5; switches 1; PBO 0.782
  >>> adaptive_ladder FORWARD (adapter - M0): NULL <<<
  The forward verdict of record is the first run printing a token other than STILL-OPEN.
  Nothing ships from this study. An ADAPTS lets the operator consider a deployment-rules change.
```


## era v4 · inputs e7318a6 · sha 49ea5c9 — recorded 2026-11-27
<!-- key era=v4 sha=49ea5c9 inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:15:50 · git 49ea5c9 (main, working tree dirty) · exit 0 · 2.3s
command     python -m scripts.backtest_study.f1_selection.regime.adaptive_ladder
excerpt     verdict

```
VERDICT
  >>> adaptive_ladder WALK-FORWARD (in-sample dates, v4, adapter - M0): NULL <<<
  oracle (hindsight): M5; switches 1; PBO 0.767
  >>> adaptive_ladder FORWARD (adapter - M0): NULL <<<
  The forward verdict of record is the first run printing a token other than STILL-OPEN.
  Nothing ships from this study. An ADAPTS lets the operator consider a deployment-rules change.
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 20:56:50 · git e8626ed (main, working tree clean) · exit 0 · 3.8s
command     python -m scripts.backtest_study.f1_selection.regime.adaptive_ladder
excerpt     verdict

```
VERDICT
  >>> adaptive_ladder WALK-FORWARD (in-sample dates, v4, adapter - M0): NULL <<<
  oracle (hindsight): M5; switches 1; PBO 0.767
  >>> adaptive_ladder FORWARD (adapter - M0): HURTS <<<
  The forward verdict of record is the first run printing a token other than STILL-OPEN.
  Nothing ships from this study. An ADAPTS lets the operator consider a deployment-rules change.
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:13:03 · git 79e087e (main, working tree clean) · exit 0 · 2.3s
command     python -m scripts.backtest_study.f1_selection.regime.adaptive_ladder
excerpt     verdict

```
VERDICT
  >>> adaptive_ladder WALK-FORWARD (in-sample dates, v4, adapter - M0): NULL <<<
  oracle (hindsight): M5; switches 1; PBO 0.763
  >>> adaptive_ladder FORWARD (adapter - M0): HURTS <<<
  The forward verdict of record is the first run printing a token other than STILL-OPEN.
  Nothing ships from this study. An ADAPTS lets the operator consider a deployment-rules change.
```

