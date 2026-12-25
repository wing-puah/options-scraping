# ruin_bound — per-era record

**Question.** The operator will accept a deeper drawdown for more return if a guardrail prevents ruin. Among six cap cells x four guardrails, which earns the most while P(ruin of half the account), the p95 and p99 marked drawdown and a total-loss day stay under bounds fixed first? $500 headline, $1,000 declared secondary.

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../README.md) for why this folder exists.


## era v4 · inputs 27a655c · sha 167f963 — recorded 2026-10-10
<!-- key era=v4 sha=167f963 inputs=27a655c -->

population  1,020 results · 2,021 proxy · 3,417 analysis  (inputs dated 2026-10-06 23:39)
run         2026-10-09 23:51:40 · git 167f963 (worktree-wf_c8ce3d2e-793-5, working tree dirty) · exit 0 · 621.1s
command     python -m scripts.backtest_study.f4_deployment.ruin_bound
missing     backtests/mech_regime/spy_vix_daily_full.csv
excerpt     verdict

```
VERDICT
  HEADLINE ($500 budget and stop): >>> SAFEST ELIGIBLE CELL: N250-F2 G-none <<<
  DECLARED SECONDARY ($1,000 budget and stop): NO CELL MEETS THE BOUNDS
  A reading for the operator. The tracked cap in config/account-sim.yml
  is unchanged whatever these lines say.
  run time 620s
```


## era v4 · inputs 61bda3a · sha 2664ebd — recorded 2026-10-26
<!-- key era=v4 sha=2664ebd inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 19:48:18 · git 2664ebd (main, working tree dirty) · exit 0 · 4642.6s
command     python -m scripts.backtest_study.f4_deployment.ruin_bound
excerpt     verdict

```
VERDICT
  HEADLINE ($500 budget and stop): >>> SAFEST ELIGIBLE CELL: N250-F2 G-none <<<
  DECLARED SECONDARY ($1,000 budget and stop): NO CELL MEETS THE BOUNDS
  A reading for the operator. The tracked cap in config/account-sim.yml
  is unchanged whatever these lines say.
  run time 4,640s
```


## era v4 · inputs e7318a6 · sha f04686e — recorded 2026-11-27
<!-- key era=v4 sha=f04686e inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 15:36:28 · git f04686e (main, working tree clean) · exit 0 · 464.0s
command     python -m scripts.backtest_study.f4_deployment.ruin_bound
excerpt     verdict

```
VERDICT
  HEADLINE ($500 budget and stop): >>> SAFEST ELIGIBLE CELL: N250-F2 G-C <<<
  DECLARED SECONDARY ($1,000 budget and stop): NO CELL MEETS THE BOUNDS
  A reading for the operator. The tracked cap in config/account-sim.yml
  is unchanged whatever these lines say.
  run time 463s
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 23:19:35 · git e8626ed (main, working tree dirty) · exit 0 · 1424.0s
command     python -m scripts.backtest_study.f4_deployment.ruin_bound
excerpt     verdict

```
VERDICT
  HEADLINE ($500 budget and stop): >>> SAFEST ELIGIBLE CELL: N250-F2 G-none <<<
  DECLARED SECONDARY ($1,000 budget and stop): NO CELL MEETS THE BOUNDS
  A reading for the operator. The tracked cap in config/account-sim.yml
  is unchanged whatever these lines say.
  run time 1,423s
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:40:02 · git 79e087e (main, working tree dirty) · exit 0 · 453.4s
command     python -m scripts.backtest_study.f4_deployment.ruin_bound
excerpt     verdict

```
VERDICT
  HEADLINE ($500 budget and stop): >>> SAFEST ELIGIBLE CELL: N250-F2 G-none <<<
  DECLARED SECONDARY ($1,000 budget and stop): NO CELL MEETS THE BOUNDS
  A reading for the operator. The tracked cap in config/account-sim.yml
  is unchanged whatever these lines say.
  run time 453s
```

