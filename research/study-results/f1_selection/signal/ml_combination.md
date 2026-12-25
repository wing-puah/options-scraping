# ml_combination — per-era record

**Question.** Does any learned combination of structure × regime × geometry × enrichment beat the score-free ladder out of sample?

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../../README.md) for why this folder exists.


## era v3 — recorded 2026-08-15
<!-- key era=v3 sha=53b7167 -->

population  1,926 results · 4,533 proxy · 11,836 analysis · 805 spy_vix_daily_full  (inputs dated 2026-08-15 12:38 … 2026-08-15 19:03)
run         2026-08-15 23:45:14 · git 53b7167 (main, working tree dirty) · exit 0 · 29.7s
command     python -m scripts.backtest_study.f1_selection.signal.ml_combination
excerpt     verdict

```
PHASE 5 — pre-registered ship decision (ml-plan.md, written before the run)
  M3 out-of-fold paired R gain vs B0: -0.155 CI95 [-0.314, -0.001]  -> CI excludes zero: False
  positive in >=2 of 3 years: False  ({'2025': 0.3612206349206349, '2026': -0.12093899999999999})
  survives both ex-window cuts: True
  B1  gain -0.173 CI [-0.374, +0.010]
  B2  gain -0.180 CI [-0.363, -0.024]
  M1  gain -0.096 CI [-0.228, +0.023]
  M2  gain -0.113 CI [-0.268, +0.035]
  VERDICT: NULL RESULT — the ladder is at/near the ceiling of this data
  (ADOPT-AS-TIE-BREAK requires a within-tier ordering gain at the same CI standard —
   evaluate only if a model's gain CI excludes zero while M3's does not.)
Dataset written to /Users/wing/claude_playground/options-trading/backtests/study_output/dataset.csv
```

## era v4 · inputs dd4c8aa · sha d47e227 — recorded 2026-08-22
<!-- key era=v4 sha=d47e227 inputs=dd4c8aa -->

population  1,212 results · 2,967 proxy · 8,470 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-22 10:37 … 2026-08-22 18:08)
run         2026-08-22 20:12:26 · git d47e227 (main, working tree dirty) · exit 0 · 13.9s
command     python -m scripts.backtest_study.f1_selection.signal.ml_combination
excerpt     verdict

```
PHASE 5 — pre-registered ship decision (ml-plan.md, written before the run)
  M3 out-of-fold paired R gain vs B0: -0.012 CI95 [-0.151, +0.119]  -> CI excludes zero: False
  positive in >=2 of 3 years: False  ({'2024': -0.15548333333333333, '2025': 0.15194141414141413})
  survives both ex-window cuts: True
  B1  gain -0.030 CI [-0.173, +0.106]
  B2  gain -0.071 CI [-0.178, +0.035]
  M1  gain +0.006 CI [-0.105, +0.116]
  M2  gain +0.003 CI [-0.151, +0.145]
  VERDICT: NULL RESULT — the ladder is at/near the ceiling of this data
  (ADOPT-AS-TIE-BREAK requires a within-tier ordering gain at the same CI standard —
   evaluate only if a model's gain CI excludes zero while M3's does not.)
Dataset written to /Users/wing/claude_playground/options-trading/backtests/study_output/dataset.csv
```


## era v4 · inputs 46cc19b · sha c841a01 — recorded 2026-08-24
<!-- key era=v4 sha=c841a01 inputs=46cc19b -->

population  280 results · 627 proxy · 1,146 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-24 17:09 … 2026-08-24 18:08)
run         2026-08-24 18:20:39 · git c841a01 (main, working tree dirty) · exit 0 · 9.4s
command     python -m scripts.backtest_study.f1_selection.signal.ml_combination
excerpt     verdict

```
PHASE 5 — pre-registered ship decision (ml-plan.md, written before the run)
  M3 out-of-fold paired R gain vs B0: -0.103 CI95 [-0.239, +0.023]  -> CI excludes zero: False
  positive in >=2 of 3 years: False  ({'2024': -0.2699555555555555, '2025': 0.06473838383838383})
  survives both ex-window cuts: True
  B1  gain -0.045 CI [-0.191, +0.102]
  B2  gain -0.097 CI [-0.213, +0.019]
  M1  gain -0.078 CI [-0.207, +0.049]
  M2  gain -0.004 CI [-0.145, +0.132]
  VERDICT: NULL RESULT — the ladder is at/near the ceiling of this data
  (ADOPT-AS-TIE-BREAK requires a within-tier ordering gain at the same CI standard —
   evaluate only if a model's gain CI excludes zero while M3's does not.)
Dataset written to /Users/wing/claude_playground/options-trading/backtests/study_output/dataset.csv
```


## era v4 · inputs 44c76b5 · sha 25f3e27 — recorded 2026-08-27
<!-- key era=v4 sha=25f3e27 inputs=44c76b5 -->

population  485 results · 1,111 proxy · 1,893 analysis · 813 spy_vix_daily_full  (inputs dated 2026-08-27 11:31 … 2026-08-27 20:34)
run         2026-08-27 20:37:13 · git 25f3e27 (main, working tree dirty) · exit 0 · 24.1s
command     python -m scripts.backtest_study.f1_selection.signal.ml_combination
excerpt     verdict

```
PHASE 5 — ship decision, pre-registered BEFORE the run (pre-registrations/f1_selection/signal/ml_combination.md)
  M3 out-of-fold paired R gain vs B0: -0.028 CI95 [-0.139, +0.081]  -> CI excludes zero: False
  positive in >=2 of 3 years: True  ({'2024': 0.29991927710843375, '2025': 0.10605722891566265})
  survives both ex-window cuts: True
  B1  gain -0.037 CI [-0.159, +0.086]
  B2  gain -0.058 CI [-0.180, +0.064]
  M1  gain -0.013 CI [-0.140, +0.110]
  M2  gain -0.010 CI [-0.125, +0.101]
  VERDICT: NULL RESULT — the ladder is at/near the ceiling of this data
  (ADOPT-AS-TIE-BREAK requires a within-tier ordering gain at the same CI standard —
   evaluate only if a model's gain CI excludes zero while M3's does not.)
Dataset written to /Users/wing/claude_playground/options-trading/backtests/study_output/dataset.csv
```


## era v4 · inputs 1b1ba3c · sha e59356f — recorded 2026-09-04
<!-- key era=v4 sha=e59356f inputs=1b1ba3c -->

population  535 results · 1,303 proxy · 2,212 analysis · 819 spy_vix_daily_full  (inputs dated 2026-09-04 11:10 … 2026-09-04 20:31)
run         2026-09-04 20:36:24 · git e59356f (main, working tree dirty) · exit 0 · 20.6s
command     python -m scripts.backtest_study.f1_selection.signal.ml_combination
excerpt     verdict

```
PHASE 5 — ship decision, pre-registered BEFORE the run (pre-registrations/f1_selection/signal/ml_combination.md)
  M3 out-of-fold paired R gain vs B0: -0.045 CI95 [-0.160, +0.074]  -> CI excludes zero: False
  positive in >=2 of 3 years: True  ({'2024': 0.29991927710843375, '2025': 0.07033484848484849, '2026': -0.2513212121212121})
  survives both ex-window cuts: True
  B1  gain -0.041 CI [-0.162, +0.077]
  B2  gain -0.057 CI [-0.182, +0.066]
  M1  gain +0.027 CI [-0.096, +0.147]
  M2  gain +0.002 CI [-0.113, +0.115]
  VERDICT: NULL RESULT — the ladder is at/near the ceiling of this data
  (ADOPT-AS-TIE-BREAK requires a within-tier ordering gain at the same CI standard —
   evaluate only if a model's gain CI excludes zero while M3's does not.)
Dataset written to /Users/wing/claude_playground/options-trading/backtests/study_output/dataset.csv
```


## era v4 · inputs 271c4b5 · sha 8e9b6a7 — recorded 2026-09-20
<!-- key era=v4 sha=8e9b6a7 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-19 23:27:40 · git 8e9b6a7 (main, working tree clean) · exit 0 · 45.6s
command     python -m scripts.backtest_study.f1_selection.signal.ml_combination
excerpt     verdict

```
PHASE 5 — ship decision, pre-registered BEFORE the run (pre-registrations/f1_selection/signal/ml_combination.md)
  M3 out-of-fold paired R gain vs B0: -0.063 CI95 [-0.168, +0.042]  -> CI excludes zero: False
  positive in >=2 of 3 years: True  ({'2024': 0.1672831168831169, '2025': 0.14814139344262298, '2026': -0.16339135802469135})
  survives both ex-window cuts: True
  B1  gain -0.055 CI [-0.160, +0.050]
  B2  gain -0.096 CI [-0.193, +0.003]
  M1  gain -0.055 CI [-0.159, +0.051]
  M2  gain -0.072 CI [-0.178, +0.039]
  VERDICT: NULL RESULT — the ladder is at/near the ceiling of this data
  (ADOPT-AS-TIE-BREAK requires a within-tier ordering gain at the same CI standard —
   evaluate only if a model's gain CI excludes zero while M3's does not.)
Dataset written to /Users/wing/claude_playground/options-trading/backtests/study_output/dataset.csv
```


## era v4 · inputs 7373cdb · sha de5a6f3 — recorded 2026-09-28
<!-- key era=v4 sha=de5a6f3 inputs=7373cdb -->

population  1,012 results · 2,029 proxy · 3,346 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-27 15:57 … 2026-09-28 12:45)
run         2026-09-28 12:50:12 · git de5a6f3 (main, working tree dirty) · exit 0 · 133.3s
command     python -m scripts.backtest_study.f1_selection.signal.ml_combination
excerpt     verdict

```
PHASE 5 — ship decision, pre-registered BEFORE the run (pre-registrations/f1_selection/signal/ml_combination.md)
  M3 out-of-fold paired R gain vs B0: +0.062 CI95 [-0.031, +0.160]  -> CI excludes zero: False
  positive in >=2 of 3 years: False  ({'2024': -0.019689999999999992, '2025': 0.18043388429752066, '2026': -0.04937526501766785})
  survives both ex-window cuts: True
  B1  gain -0.000 CI [-0.081, +0.082]
  B2  gain +0.010 CI [-0.074, +0.095]
  M1  gain +0.021 CI [-0.053, +0.097]
  M2  gain +0.003 CI [-0.077, +0.085]
  VERDICT: NULL RESULT — the ladder is at/near the ceiling of this data
  (ADOPT-AS-TIE-BREAK requires a within-tier ordering gain at the same CI standard —
   evaluate only if a model's gain CI excludes zero while M3's does not.)
Dataset written to /Users/wing/claude_playground/options-trading/backtests/study_output/dataset.csv
```


## era v4 · inputs 61bda3a · sha 3dae88d — recorded 2026-10-26
<!-- key era=v4 sha=3dae88d inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 19:38:52 · git 3dae88d (main, working tree dirty) · exit 0 · 5369.8s
command     python -m scripts.backtest_study.f1_selection.signal.ml_combination
excerpt     verdict

```
PHASE 5 — ship decision, pre-registered BEFORE the run (pre-registrations/f1_selection/signal/ml_combination.md)
  M3 out-of-fold paired R gain vs B0: +0.013 CI95 [-0.074, +0.094]  -> CI excludes zero: False
  positive in >=2 of 3 years: False  ({'2024': -0.09629113924050633, '2025': 0.16856434426229508, '2026': -0.1463894366197183})
  survives both ex-window cuts: False
  B1  gain -0.024 CI [-0.116, +0.061]
  B2  gain +0.011 CI [-0.070, +0.088]
  M1  gain +0.014 CI [-0.072, +0.099]
  M2  gain -0.033 CI [-0.127, +0.054]
  VERDICT: NULL RESULT — the ladder is at/near the ceiling of this data
  (ADOPT-AS-TIE-BREAK requires a within-tier ordering gain at the same CI standard —
   evaluate only if a model's gain CI excludes zero while M3's does not.)
Dataset written to /Users/wing/claude_playground/options-trading/backtests/study_output/dataset.csv
```


## era v4 · inputs 2f45ae6 · sha 436c8f7 — recorded 2026-11-26
<!-- key era=v4 sha=436c8f7 inputs=2f45ae6 -->

population  1,214 results · 2,286 proxy · 3,826 analysis · 878 spy_vix_daily_full · 703 BaselineDaily  (inputs dated 2026-11-26 11:38 … 2026-11-26 14:01)
run         2026-11-26 15:11:25 · git 436c8f7 (main, working tree clean) · exit 0 · 54.2s
command     python -m scripts.backtest_study.f1_selection.signal.ml_combination
excerpt     verdict

```
PHASE 5 — ship decision, pre-registered BEFORE the run (pre-registrations/f1_selection/signal/ml_combination.md)
  M3 out-of-fold paired R gain vs B0: +0.028 CI95 [-0.057, +0.108]  -> CI excludes zero: False
  positive in >=2 of 3 years: False  ({'2024': -0.09629113924050633, '2025': 0.16856434426229508, '2026': -0.24974198473282444})
  survives both ex-window cuts: False
  B1  gain -0.010 CI [-0.099, +0.074]
  B2  gain +0.013 CI [-0.068, +0.088]
  M1  gain +0.004 CI [-0.082, +0.085]
  M2  gain +0.001 CI [-0.089, +0.087]
  VERDICT: NULL RESULT — the ladder is at/near the ceiling of this data
  (ADOPT-AS-TIE-BREAK requires a within-tier ordering gain at the same CI standard —
   evaluate only if a model's gain CI excludes zero while M3's does not.)
Dataset written to /Users/wing/claude_playground/options-trading/backtests/study_output/dataset.csv
```


## era v4 · inputs e7318a6 · sha f04686e — recorded 2026-11-27
<!-- key era=v4 sha=f04686e inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:22:00 · git f04686e (main, working tree clean) · exit 0 · 57.2s
command     python -m scripts.backtest_study.f1_selection.signal.ml_combination
excerpt     verdict

```
PHASE 5 — ship decision, pre-registered BEFORE the run (pre-registrations/f1_selection/signal/ml_combination.md)
  M3 out-of-fold paired R gain vs B0: +0.026 CI95 [-0.057, +0.105]  -> CI excludes zero: False
  positive in >=2 of 3 years: False  ({'2024': -0.09629113924050633, '2025': 0.16856434426229508, '2026': -0.2472460199004975})
  survives both ex-window cuts: False
  B1  gain -0.011 CI [-0.102, +0.073]
  B2  gain +0.009 CI [-0.071, +0.087]
  M1  gain +0.039 CI [-0.033, +0.111]
  M2  gain +0.004 CI [-0.086, +0.090]
  VERDICT: NULL RESULT — the ladder is at/near the ceiling of this data
  (ADOPT-AS-TIE-BREAK requires a within-tier ordering gain at the same CI standard —
   evaluate only if a model's gain CI excludes zero while M3's does not.)
Dataset written to /Users/wing/claude_playground/options-trading/backtests/study_output/dataset.csv
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 21:01:40 · git e8626ed (main, working tree clean) · exit 0 · 148.9s
command     python -m scripts.backtest_study.f1_selection.signal.ml_combination
excerpt     verdict

```
PHASE 5 — ship decision, pre-registered BEFORE the run (pre-registrations/f1_selection/signal/ml_combination.md)
  M3 out-of-fold paired R gain vs B0: -0.033 CI95 [-0.114, +0.046]  -> CI excludes zero: False
  positive in >=2 of 3 years: False  ({'2024': -0.09629113924050633, '2025': 0.16856434426229508, '2026': -0.26819604395604396})
  survives both ex-window cuts: False
  B1  gain -0.059 CI [-0.148, +0.022]
  B2  gain -0.049 CI [-0.129, +0.029]
  M1  gain -0.017 CI [-0.088, +0.053]
  M2  gain -0.046 CI [-0.136, +0.037]
  VERDICT: NULL RESULT — the ladder is at/near the ceiling of this data
  (ADOPT-AS-TIE-BREAK requires a within-tier ordering gain at the same CI standard —
   evaluate only if a model's gain CI excludes zero while M3's does not.)
Dataset written to /Users/wing/claude_playground/options-trading/backtests/study_output/dataset.csv
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:16:01 · git 79e087e (main, working tree clean) · exit 0 · 66.4s
command     python -m scripts.backtest_study.f1_selection.signal.ml_combination
excerpt     verdict

```
PHASE 5 — ship decision, pre-registered BEFORE the run (pre-registrations/f1_selection/signal/ml_combination.md)
  M3 out-of-fold paired R gain vs B0: -0.039 CI95 [-0.121, +0.039]  -> CI excludes zero: False
  positive in >=2 of 3 years: False  ({'2024': -0.09629113924050633, '2025': 0.16856434426229508, '2026': -0.27669186813186814})
  survives both ex-window cuts: False
  B1  gain -0.063 CI [-0.152, +0.018]
  B2  gain -0.053 CI [-0.133, +0.024]
  M1  gain -0.022 CI [-0.091, +0.048]
  M2  gain -0.050 CI [-0.139, +0.033]
  VERDICT: NULL RESULT — the ladder is at/near the ceiling of this data
  (ADOPT-AS-TIE-BREAK requires a within-tier ordering gain at the same CI standard —
   evaluate only if a model's gain CI excludes zero while M3's does not.)
Dataset written to /Users/wing/claude_playground/options-trading/backtests/study_output/dataset.csv
```

