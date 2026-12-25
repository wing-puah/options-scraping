# earnings_vol — per-era record

**Question.** Across 11 earnings seasons on a fixed list of 25 names, does a long ATM straddle or a long ATM double calendar, entered 5 sessions before the report and closed the session after, earn a positive mean return whose daily P&L does not move with the deployed book?

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../README.md) for why this folder exists.


## era v4 · inputs a5f1fab · sha 65e4d0d — recorded 2026-10-13
<!-- key era=v4 sha=65e4d0d inputs=a5f1fab -->

population  1,020 results · 2,021 proxy · 3,417 analysis · 845 spy_vix_daily_full  (inputs dated 2026-10-06 23:39 … 2026-10-12 22:05)
run         2026-10-13 00:56:55 · git 65e4d0d (main, working tree dirty) · exit 0 · 12.0s
command     python -m scripts.backtest_study.f3_structure.earnings_vol
excerpt     verdict

```
VERDICT
  ARM S (mid, exit E, in-sample): n 271  mean +0.019  CI95 [-0.085, +0.123] over 11 seasons;  H1 +0.064  H2 -0.036;  G1 corr -0.066 -> PASS
  ARM K (mid, exit E, in-sample): n 161  mean +0.073  CI95 [-0.024, +0.170] over 11 seasons;  H1 +0.079  H2 +0.067;  G1 corr -0.018 -> PASS
  >>> earnings_vol ARM S NULL / ARM K NULL <<<
  secondary, ARM S natural fill: NULL
  secondary, ARM S run-up exit (close of E-1): NULL
  secondary, ARM S with unknown-as-amc events: NULL
  secondary, ARM S at the 0.10 gate: NULL
  secondary, ARM K natural fill: CONTRARY
  secondary, ARM K run-up exit (close of E-1): NULL
  secondary, ARM K with unknown-as-amc events: NULL
  secondary, ARM K at the 0.10 gate: NULL
  forward (2 sealed events): STILL-OPEN
  Nothing ships.
```


## era v4 · inputs 61bda3a · sha 3dae88d — recorded 2026-10-26
<!-- key era=v4 sha=3dae88d inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 19:25:17 · git 3dae88d (main, working tree dirty) · exit 0 · 187.7s
command     python -m scripts.backtest_study.f3_structure.earnings_vol
excerpt     verdict

```
VERDICT
  ARM S (mid, exit E, in-sample): n 271  mean +0.019  CI95 [-0.085, +0.123] over 11 seasons;  H1 +0.064  H2 -0.036;  G1 corr -0.093 -> PASS
  ARM K (mid, exit E, in-sample): n 161  mean +0.073  CI95 [-0.024, +0.170] over 11 seasons;  H1 +0.079  H2 +0.067;  G1 corr -0.024 -> PASS
  >>> earnings_vol ARM S NULL / ARM K NULL <<<
  secondary, ARM S natural fill: NULL
  secondary, ARM S run-up exit (close of E-1): NULL
  secondary, ARM S with unknown-as-amc events: NULL
  secondary, ARM S at the 0.10 gate: NULL
  secondary, ARM K natural fill: CONTRARY
  secondary, ARM K run-up exit (close of E-1): NULL
  secondary, ARM K with unknown-as-amc events: NULL
  secondary, ARM K at the 0.10 gate: NULL
  forward (2 sealed events): STILL-OPEN
  Nothing ships.
```


## era v4 · inputs 2f45ae6 · sha 436c8f7 — recorded 2026-11-26
<!-- key era=v4 sha=436c8f7 inputs=2f45ae6 -->

population  1,214 results · 2,286 proxy · 3,826 analysis · 878 spy_vix_daily_full · 703 BaselineDaily  (inputs dated 2026-11-26 11:38 … 2026-11-26 14:01)
run         2026-11-26 15:26:28 · git 436c8f7 (main, working tree clean) · exit 0 · 23.7s
command     python -m scripts.backtest_study.f3_structure.earnings_vol
excerpt     verdict

```
VERDICT
  ARM S (mid, exit E, in-sample): n 271  mean +0.019  CI95 [-0.085, +0.123] over 11 seasons;  H1 +0.064  H2 -0.036;  G1 corr -0.098 -> PASS
  ARM K (mid, exit E, in-sample): n 161  mean +0.073  CI95 [-0.024, +0.170] over 11 seasons;  H1 +0.079  H2 +0.067;  G1 corr -0.023 -> PASS
  >>> earnings_vol ARM S NULL / ARM K NULL <<<
  secondary, ARM S natural fill: NULL
  secondary, ARM S run-up exit (close of E-1): NULL
  secondary, ARM S with unknown-as-amc events: NULL
  secondary, ARM S at the 0.10 gate: NULL
  secondary, ARM K natural fill: CONTRARY
  secondary, ARM K run-up exit (close of E-1): NULL
  secondary, ARM K with unknown-as-amc events: NULL
  secondary, ARM K at the 0.10 gate: NULL
  forward (2 sealed events): STILL-OPEN
  Nothing ships.
```


## era v4 · inputs e7318a6 · sha f04686e — recorded 2026-11-27
<!-- key era=v4 sha=f04686e inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:39:27 · git f04686e (main, working tree clean) · exit 0 · 22.5s
command     python -m scripts.backtest_study.f3_structure.earnings_vol
excerpt     verdict

```
VERDICT
  ARM S (mid, exit E, in-sample): n 271  mean +0.019  CI95 [-0.085, +0.123] over 11 seasons;  H1 +0.064  H2 -0.036;  G1 corr -0.086 -> PASS
  ARM K (mid, exit E, in-sample): n 161  mean +0.073  CI95 [-0.024, +0.170] over 11 seasons;  H1 +0.079  H2 +0.067;  G1 corr -0.013 -> PASS
  >>> earnings_vol ARM S NULL / ARM K NULL <<<
  secondary, ARM S natural fill: NULL
  secondary, ARM S run-up exit (close of E-1): NULL
  secondary, ARM S with unknown-as-amc events: NULL
  secondary, ARM S at the 0.10 gate: NULL
  secondary, ARM K natural fill: CONTRARY
  secondary, ARM K run-up exit (close of E-1): NULL
  secondary, ARM K with unknown-as-amc events: NULL
  secondary, ARM K at the 0.10 gate: NULL
  forward (2 sealed events): STILL-OPEN
  Nothing ships.
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 21:35:13 · git e8626ed (main, working tree clean) · exit 0 · 57.1s
command     python -m scripts.backtest_study.f3_structure.earnings_vol
excerpt     verdict

```
VERDICT
  ARM S (mid, exit E, in-sample): n 271  mean +0.019  CI95 [-0.085, +0.123] over 11 seasons;  H1 +0.064  H2 -0.036;  G1 corr -0.086 -> PASS
  ARM K (mid, exit E, in-sample): n 161  mean +0.073  CI95 [-0.024, +0.170] over 11 seasons;  H1 +0.079  H2 +0.067;  G1 corr -0.013 -> PASS
  >>> earnings_vol ARM S NULL / ARM K NULL <<<
  secondary, ARM S natural fill: NULL
  secondary, ARM S run-up exit (close of E-1): NULL
  secondary, ARM S with unknown-as-amc events: NULL
  secondary, ARM S at the 0.10 gate: NULL
  secondary, ARM K natural fill: CONTRARY
  secondary, ARM K run-up exit (close of E-1): NULL
  secondary, ARM K with unknown-as-amc events: NULL
  secondary, ARM K at the 0.10 gate: NULL
  forward (2 sealed events): STILL-OPEN
  Nothing ships.
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:29:32 · git 79e087e (main, working tree clean) · exit 0 · 23.9s
command     python -m scripts.backtest_study.f3_structure.earnings_vol
excerpt     verdict

```
VERDICT
  ARM S (mid, exit E, in-sample): n 271  mean +0.019  CI95 [-0.085, +0.123] over 11 seasons;  H1 +0.064  H2 -0.036;  G1 corr -0.086 -> PASS
  ARM K (mid, exit E, in-sample): n 161  mean +0.073  CI95 [-0.024, +0.170] over 11 seasons;  H1 +0.079  H2 +0.067;  G1 corr -0.013 -> PASS
  >>> earnings_vol ARM S NULL / ARM K NULL <<<
  secondary, ARM S natural fill: NULL
  secondary, ARM S run-up exit (close of E-1): NULL
  secondary, ARM S with unknown-as-amc events: NULL
  secondary, ARM S at the 0.10 gate: NULL
  secondary, ARM K natural fill: CONTRARY
  secondary, ARM K run-up exit (close of E-1): NULL
  secondary, ARM K with unknown-as-amc events: NULL
  secondary, ARM K at the 0.10 gate: NULL
  forward (2 sealed events): STILL-OPEN
  Nothing ships.
```

