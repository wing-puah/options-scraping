# account_sim — per-era record

**Question.** The ladder assumes infinite capital. Does a real $25,000 account — paying for positions, holding reserve, respecting a delta cap — still produce a book?

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../README.md) for why this folder exists.


## era v3 — recorded 2026-08-15
<!-- key era=v3 sha=53b7167 -->

population  1,926 results · 4,533 proxy · 11,836 analysis · 805 spy_vix_daily_full  (inputs dated 2026-08-15 12:38 … 2026-08-15 19:03)
run         2026-08-15 23:47:23 · git 53b7167 (main, working tree dirty) · exit 0 · 3.7s
command     python -m scripts.backtest_study.f4_deployment.account_sim
excerpt     verdict

```
VERDICT (PRIMARY dense episodes population — the primary)
  A1  MET
  A2  MET
  A3  MET
  A4  MET
  A5  NOT MET
  A6  NOT MET
  >>> FEASIBILITY NOT CONFIRMED (A1-A3 hold; A5 and/or A6 fail; stability/robustness not established on this window) <<<
  2026-08-14 AMENDMENT (labelled, not a redefinition — see the comment above
  print_verdict): the pre-registered grammar (FEASIBLE = A1^A2^A3^A5^A6;
  FEASIBLE-BUT-DEGRADED = A1^A3 with A2 failing; NOT FEASIBLE AT $25,000 = A1 fails)
  did not name this combination and previously printed "NO VERDICT MATCHES"
```

## era v4 · inputs dd4c8aa · sha d47e227 — recorded 2026-08-22
<!-- key era=v4 sha=d47e227 inputs=dd4c8aa -->

population  1,212 results · 2,967 proxy · 8,470 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-22 10:37 … 2026-08-22 18:08)
run         2026-08-22 18:16:43 · git d47e227 (main, working tree dirty) · exit 0 · 3.4s
command     python -m scripts.backtest_study.f4_deployment.account_sim
excerpt     verdict

```
VERDICT (PRIMARY dense episodes population — the primary)
  A1  MET
  A2  MET
  A3  MET
  A4  MET
  A5  MET
  A6  MET
  >>> FEASIBLE <<<
```


## era v4 · inputs 46cc19b · sha c841a01 — recorded 2026-08-24
<!-- key era=v4 sha=c841a01 inputs=46cc19b -->

population  280 results · 627 proxy · 1,146 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-24 17:09 … 2026-08-24 18:08)
run         2026-08-24 18:23:01 · git c841a01 (main, working tree dirty) · exit 0 · 1.9s
command     python -m scripts.backtest_study.f4_deployment.account_sim
excerpt     verdict

```
VERDICT (PRIMARY dense episodes population — the primary)
  A1  MET
  A2  MET
  A3  MET
  A4  MET
  A5  MET
  A6  MET
  >>> FEASIBLE <<<
```


## era v4 · inputs 44c76b5 · sha 25f3e27 — recorded 2026-08-27
<!-- key era=v4 sha=25f3e27 inputs=44c76b5 -->

population  485 results · 1,111 proxy · 1,893 analysis · 813 spy_vix_daily_full  (inputs dated 2026-08-27 11:31 … 2026-08-27 20:34)
run         2026-08-27 20:42:40 · git 25f3e27 (main, working tree dirty) · exit 0 · 2.9s
command     python -m scripts.backtest_study.f4_deployment.account_sim
excerpt     verdict

```
VERDICT (PRIMARY dense episodes population — the primary)
  A1  MET
  A2  MET
  A3  MET
  A4  MET
  A5  MET
  A6  MET
  >>> FEASIBLE <<<
```


## era v4 · inputs 1b1ba3c · sha e59356f — recorded 2026-09-04
<!-- key era=v4 sha=e59356f inputs=1b1ba3c -->

population  535 results · 1,303 proxy · 2,212 analysis · 819 spy_vix_daily_full  (inputs dated 2026-09-04 11:10 … 2026-09-04 20:31)
run         2026-09-04 20:44:42 · git e59356f (main, working tree dirty) · exit 0 · 2.8s
command     python -m scripts.backtest_study.f4_deployment.account_sim
excerpt     verdict

```
VERDICT (PRIMARY dense episodes population — the primary)
  A1  MET
  A2  MET
  A3  MET
  A4  MET
  A5  MET
  A6  MET
  >>> FEASIBLE <<<
```


## era v4 · inputs 1b1ba3c · sha b007f95 — recorded 2026-09-04
<!-- key era=v4 sha=b007f95 inputs=1b1ba3c -->

population  535 results · 1,303 proxy · 2,212 analysis · 819 spy_vix_daily_full  (inputs dated 2026-09-04 11:10 … 2026-09-04 20:31)
run         2026-09-04 22:26:42 · git b007f95 (main, working tree clean) · exit 0 · 4.7s
command     python -m scripts.backtest_study.f4_deployment.account_sim
excerpt     verdict

```
VERDICT (PRIMARY dense episodes population — the primary)
  A1  MET
  A2  MET
  A3  MET
  A4  MET
  A5  MET
  A6  MET
  >>> FEASIBLE <<<
```

## era v4 · inputs 76cc867 · sha d69a802 — recorded 2026-09-05
<!-- key era=v4 sha=d69a802 inputs=76cc867 -->

population  535 results · 1,303 proxy · 2,212 analysis · 820 spy_vix_daily_full  (inputs dated 2026-09-04 23:34 … 2026-09-05 09:48)
run         2026-09-05 16:33:43 · git d69a802 (main, working tree dirty) · exit 0 · 4.6s
command     python -m scripts.backtest_study.f4_deployment.account_sim
excerpt     verdict

```
VERDICT (PRIMARY dense episodes population — the primary)
  A1  MET
  A2  MET
  A3  MET
  A4  MET
  A5  MET
  A6  MET
  >>> FEASIBLE <<<
```


## era v4 · inputs 271c4b5 · sha 8e9b6a7 — recorded 2026-09-20
<!-- key era=v4 sha=8e9b6a7 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-19 23:50:24 · git 8e9b6a7 (main, working tree clean) · exit 0 · 5.0s
command     python -m scripts.backtest_study.f4_deployment.account_sim
excerpt     verdict

```
VERDICT (PRIMARY dense episodes population — the primary)
  A1  MET
  A2  MET
  A3  NOT MET
  A4  MET
  A5  MET
  A6  MET
  >>> NOT FEASIBLE AT $25,000 — BLOWUP RISK (A1 holds, A3 fails) <<<
  2026-08-14 AMENDMENT (labelled, not a redefinition — see the comment above
  print_verdict): the pre-registered grammar (FEASIBLE = A1^A2^A3^A5^A6;
  FEASIBLE-BUT-DEGRADED = A1^A3 with A2 failing; NOT FEASIBLE AT $25,000 = A1 fails)
  did not name this combination and previously printed "NO VERDICT MATCHES"
```


## era v4 · inputs 271c4b5 · sha 1c163c5 — recorded 2026-09-20
<!-- key era=v4 sha=1c163c5 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-20 12:15:44 · git 1c163c5 (main, working tree clean) · exit 0 · 8.6s
command     python -m scripts.backtest_study.f4_deployment.account_sim
excerpt     verdict

```
CAPITAL LADDER — operator note, printed because the verdict is NOT FEASIBLE
  Same anti-tuning rule: this is the smallest capital in {$25k, $35k, $50k} at
  which A1 AND A2 pass, not a recommendation to trade any of them. A rung whose
  dollar stop does not divide the frozen $1,000 harness stop evenly (e.g. $700
  on a $35k rung at 2%) is rounded UP to a TIGHTER stop, the conservative
  direction, and the affected position count is printed.
  The maxDD and A3 columns and the A3 summary line below are DISCLOSED
  ADDITIONS (2026-09-20), not part of the registered operator note: the
  registration names A1 AND A2 only, and a verdict can be NOT FEASIBLE on A3
  alone. No threshold moved — A3 here is `a3_no_blowup`, the clause
  `evaluate()` scores, measured against the RUNG's capital. Read a rung that
  passes A1 AND A2 while failing A3 as an account size that keeps the edge and
  still breaches the drawdown bar, never as a feasible one.
  $ 25,000  n= 211  $    28,049  meanR +0.277 CI-lo +0.150  attrition  116%  maxDD 35.0%  A1 MET  A2 MET  A3 no
  $ 35,000  n= 249  $    32,439  meanR +0.267 CI-lo +0.155  attrition  125%  maxDD 26.7%  A1 MET  A2 MET  A3 no   [247 inexact-stop positions]
  $ 50,000  n= 253  $    44,975  meanR +0.246 CI-lo +0.111  attrition   73%  maxDD 27.1%  A1 MET  A2 MET  A3 no
  smallest capital passing A1 AND A2: $25,000
  smallest capital passing A1 AND A2 AND A3 (disclosed addition): none of the three
```


## era v4 · inputs 271c4b5 · sha 4c7db30 — recorded 2026-09-22
<!-- key era=v4 sha=4c7db30 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-22 16:27:38 · git 4c7db30 (main, working tree clean) · exit 0 · 16.8s
command     python -m scripts.backtest_study.f4_deployment.account_sim
excerpt     verdict

```
CAPITAL LADDER — operator note, printed because the verdict is NOT FEASIBLE
  Same anti-tuning rule: this is the smallest capital in {$25k, $35k, $50k} at
  which A1 AND A2 pass, not a recommendation to trade any of them. A rung whose
  dollar stop does not divide the frozen $1,000 harness stop evenly (e.g. $700
  on a $35k rung at 2%) is rounded UP to a TIGHTER stop, the conservative
  direction, and the affected position count is printed.
  The maxDD and A3 columns and the A3 summary line below are DISCLOSED
  ADDITIONS (2026-09-20), not part of the registered operator note: the
  registration names A1 AND A2 only, and a verdict can be NOT FEASIBLE on A3
  alone. No threshold moved — A3 here is `a3_no_blowup`, the clause
  `evaluate()` scores, measured against the RUNG's capital. Read a rung that
  passes A1 AND A2 while failing A3 as an account size that keeps the edge and
  still breaches the drawdown bar, never as a feasible one.
  $ 25,000  n= 211  $    28,049  meanR +0.277 CI-lo +0.150  attrition  116%  maxDD 35.0%  A1 MET  A2 MET  A3 no
  $ 35,000  n= 249  $    32,439  meanR +0.267 CI-lo +0.155  attrition  125%  maxDD 26.7%  A1 MET  A2 MET  A3 no   [247 inexact-stop positions]
  $ 50,000  n= 253  $    44,975  meanR +0.246 CI-lo +0.111  attrition   73%  maxDD 27.1%  A1 MET  A2 MET  A3 no
  smallest capital passing A1 AND A2: $25,000
  smallest capital passing A1 AND A2 AND A3 (disclosed addition): none of the three
```


## era v4 · inputs 7373cdb · sha de5a6f3 — recorded 2026-09-28
<!-- key era=v4 sha=de5a6f3 inputs=7373cdb -->

population  1,012 results · 2,029 proxy · 3,346 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-27 15:57 … 2026-09-28 12:45)
run         2026-09-28 14:18:10 · git de5a6f3 (main, working tree dirty) · exit 0 · 21.8s
command     python -m scripts.backtest_study.f4_deployment.account_sim
excerpt     verdict

```
CAPITAL LADDER — operator note, printed because the verdict is NOT FEASIBLE
  Same anti-tuning rule: this is the smallest capital in {$25k, $35k, $50k} at
  which A1 AND A2 pass, not a recommendation to trade any of them. A rung whose
  dollar stop does not divide the frozen $1,000 harness stop evenly (e.g. $700
  on a $35k rung at 2%) is rounded UP to a TIGHTER stop, the conservative
  direction, and the affected position count is printed.
  The maxDD and A3 columns and the A3 summary line below are DISCLOSED
  ADDITIONS (2026-09-20), not part of the registered operator note: the
  registration names A1 AND A2 only, and a verdict can be NOT FEASIBLE on A3
  alone. No threshold moved — A3 here is `a3_no_blowup`, the clause
  `evaluate()` scores, measured against the RUNG's capital. Read a rung that
  passes A1 AND A2 while failing A3 as an account size that keeps the edge and
  still breaches the drawdown bar, never as a feasible one.
  $ 25,000  n= 321  $     6,860  meanR +0.106 CI-lo +0.003  attrition   39%  maxDD 74.8%  A1 no   A2 no   A3 no
  $ 35,000  n= 371  $    14,484  meanR +0.115 CI-lo +0.020  attrition  107%  maxDD 62.9%  A1 no   A2 MET  A3 no   [365 inexact-stop positions]
  $ 50,000  n= 387  $    27,937  meanR +0.087 CI-lo -0.012  attrition   70%  maxDD 35.7%  A1 no   A2 MET  A3 no
  smallest capital passing A1 AND A2: none of the three
  smallest capital passing A1 AND A2 AND A3 (disclosed addition): none of the three
```


## era v4 · inputs 61bda3a · sha 3dae88d — recorded 2026-10-26
<!-- key era=v4 sha=3dae88d inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 19:02:11 · git 3dae88d (main, working tree dirty) · exit 0 · 394.9s
command     python -m scripts.backtest_study.f4_deployment.account_sim
excerpt     verdict

```
CAPITAL LADDER — operator note, printed because the verdict is NOT FEASIBLE
  Same anti-tuning rule: this is the smallest capital in {$25k, $35k, $50k} at
  which A1 AND A2 pass, not a recommendation to trade any of them. A rung whose
  dollar stop does not divide the frozen $1,000 harness stop evenly (e.g. $700
  on a $35k rung at 2%) is rounded UP to a TIGHTER stop, the conservative
  direction, and the affected position count is printed.
  The maxDD and A3 columns and the A3 summary line below are DISCLOSED
  ADDITIONS (2026-09-20), not part of the registered operator note: the
  registration names A1 AND A2 only, and a verdict can be NOT FEASIBLE on A3
  alone. No threshold moved — A3 here is `a3_no_blowup`, the clause
  `evaluate()` scores, measured against the RUNG's capital. Read a rung that
  passes A1 AND A2 while failing A3 as an account size that keeps the edge and
  still breaches the drawdown bar, never as a feasible one.
  $ 25,000  n= 308  $    16,465  meanR +0.121 CI-lo +0.013  attrition   52%  maxDD 55.6%  A1 no   A2 no   A3 no
  $ 35,000  n= 346  $    25,400  meanR +0.117 CI-lo +0.018  attrition   69%  maxDD 44.8%  A1 no   A2 MET  A3 no   [342 inexact-stop positions]
  $ 50,000  n= 369  $    31,968  meanR +0.121 CI-lo +0.015  attrition   86%  maxDD 38.3%  A1 no   A2 MET  A3 no
  smallest capital passing A1 AND A2: none of the three
  smallest capital passing A1 AND A2 AND A3 (disclosed addition): none of the three
```


## era v4 · inputs fe17826 · sha 332786e — recorded 2026-11-26
<!-- key era=v4 sha=332786e inputs=fe17826 -->

population  1,178 results · 2,273 proxy · 3,792 analysis · 873 spy_vix_daily_full · 703 BaselineDaily  (inputs dated 2026-11-21 12:09 … 2026-11-26 11:54)
run         2026-11-26 12:11:30 · git 332786e (main, working tree dirty) · exit 0 · 283.6s
command     python -m scripts.backtest_study.f4_deployment.account_sim
excerpt     verdict

```
CAPITAL LADDER — operator note, printed because the verdict is NOT FEASIBLE
  Same anti-tuning rule: this is the smallest capital in {$25k, $35k, $50k} at
  which A1 AND A2 pass, not a recommendation to trade any of them. A rung whose
  dollar stop does not divide the frozen $1,000 harness stop evenly (e.g. $700
  on a $35k rung at 2%) is rounded UP to a TIGHTER stop, the conservative
  direction, and the affected position count is printed.
  The maxDD and A3 columns and the A3 summary line below are DISCLOSED
  ADDITIONS (2026-09-20), not part of the registered operator note: the
  registration names A1 AND A2 only, and a verdict can be NOT FEASIBLE on A3
  alone. No threshold moved — A3 here is `a3_no_blowup`, the clause
  `evaluate()` scores, measured against the RUNG's capital. Read a rung that
  passes A1 AND A2 while failing A3 as an account size that keeps the edge and
  still breaches the drawdown bar, never as a feasible one.
  $ 25,000  n= 308  $    15,793  meanR +0.119 CI-lo +0.011  attrition   52%  maxDD 52.3%  A1 no   A2 no   A3 no
  $ 35,000  n= 345  $    21,363  meanR +0.106 CI-lo +0.008  attrition   80%  maxDD 45.9%  A1 no   A2 MET  A3 no   [341 inexact-stop positions]
  $ 50,000  n= 367  $    23,150  meanR +0.097 CI-lo -0.007  attrition  107%  maxDD 38.3%  A1 no   A2 MET  A3 no
  smallest capital passing A1 AND A2: none of the three
  smallest capital passing A1 AND A2 AND A3 (disclosed addition): none of the three
```


## era v4 · inputs e7318a6 · sha f04686e — recorded 2026-11-27
<!-- key era=v4 sha=f04686e inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:41:49 · git f04686e (main, working tree clean) · exit 0 · 13.0s
command     python -m scripts.backtest_study.f4_deployment.account_sim
excerpt     verdict

```
CAPITAL LADDER — operator note, printed because the verdict is NOT FEASIBLE
  Same anti-tuning rule: this is the smallest capital in {$25k, $35k, $50k} at
  which A1 AND A2 pass, not a recommendation to trade any of them. A rung whose
  dollar stop does not divide the frozen $1,000 harness stop evenly (e.g. $700
  on a $35k rung at 2%) is rounded UP to a TIGHTER stop, the conservative
  direction, and the affected position count is printed.
  The maxDD and A3 columns and the A3 summary line below are DISCLOSED
  ADDITIONS (2026-09-20), not part of the registered operator note: the
  registration names A1 AND A2 only, and a verdict can be NOT FEASIBLE on A3
  alone. No threshold moved — A3 here is `a3_no_blowup`, the clause
  `evaluate()` scores, measured against the RUNG's capital. Read a rung that
  passes A1 AND A2 while failing A3 as an account size that keeps the edge and
  still breaches the drawdown bar, never as a feasible one.
  $ 25,000  n= 324  $     4,910  meanR +0.069 CI-lo -0.037  attrition   46%  maxDD 93.0%  A1 no   A2 no   A3 no
  $ 35,000  n= 374  $     8,799  meanR +0.060 CI-lo -0.036  attrition -295%  maxDD 77.9%  A1 no   A2 no   A3 no   [370 inexact-stop positions]
  $ 50,000  n= 399  $    -9,672  meanR +0.024 CI-lo -0.077  attrition   31%  maxDD 102.3%  A1 no   A2 no   A3 no
  smallest capital passing A1 AND A2: none of the three
  smallest capital passing A1 AND A2 AND A3 (disclosed addition): none of the three
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 23:09:16 · git e8626ed (main, working tree clean) · exit 0 · 13.3s
command     python -m scripts.backtest_study.f4_deployment.account_sim
excerpt     verdict

```
CAPITAL LADDER — operator note, printed because the verdict is NOT FEASIBLE
  Same anti-tuning rule: this is the smallest capital in {$25k, $35k, $50k} at
  which A1 AND A2 pass, not a recommendation to trade any of them. A rung whose
  dollar stop does not divide the frozen $1,000 harness stop evenly (e.g. $700
  on a $35k rung at 2%) is rounded UP to a TIGHTER stop, the conservative
  direction, and the affected position count is printed.
  The maxDD and A3 columns and the A3 summary line below are DISCLOSED
  ADDITIONS (2026-09-20), not part of the registered operator note: the
  registration names A1 AND A2 only, and a verdict can be NOT FEASIBLE on A3
  alone. No threshold moved — A3 here is `a3_no_blowup`, the clause
  `evaluate()` scores, measured against the RUNG's capital. Read a rung that
  passes A1 AND A2 while failing A3 as an account size that keeps the edge and
  still breaches the drawdown bar, never as a feasible one.
  $ 25,000  n= 336  $    10,670  meanR +0.085 CI-lo -0.018  attrition  115%  maxDD 93.4%  A1 no   A2 MET  A3 no
  $ 35,000  n= 389  $     8,948  meanR +0.062 CI-lo -0.034  attrition  -76%  maxDD 94.1%  A1 no   A2 no   A3 no   [385 inexact-stop positions]
  $ 50,000  n= 419  $   -15,115  meanR +0.017 CI-lo -0.080  attrition   57%  maxDD 124.8%  A1 no   A2 no   A3 no
  smallest capital passing A1 AND A2: none of the three
  smallest capital passing A1 AND A2 AND A3 (disclosed addition): none of the three
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:33:00 · git 79e087e (main, working tree clean) · exit 0 · 13.9s
command     python -m scripts.backtest_study.f4_deployment.account_sim
excerpt     verdict

```
CAPITAL LADDER — operator note, printed because the verdict is NOT FEASIBLE
  Same anti-tuning rule: this is the smallest capital in {$25k, $35k, $50k} at
  which A1 AND A2 pass, not a recommendation to trade any of them. A rung whose
  dollar stop does not divide the frozen $1,000 harness stop evenly (e.g. $700
  on a $35k rung at 2%) is rounded UP to a TIGHTER stop, the conservative
  direction, and the affected position count is printed.
  The maxDD and A3 columns and the A3 summary line below are DISCLOSED
  ADDITIONS (2026-09-20), not part of the registered operator note: the
  registration names A1 AND A2 only, and a verdict can be NOT FEASIBLE on A3
  alone. No threshold moved — A3 here is `a3_no_blowup`, the clause
  `evaluate()` scores, measured against the RUNG's capital. Read a rung that
  passes A1 AND A2 while failing A3 as an account size that keeps the edge and
  still breaches the drawdown bar, never as a feasible one.
  $ 25,000  n= 336  $    10,670  meanR +0.085 CI-lo -0.018  attrition  115%  maxDD 93.4%  A1 no   A2 MET  A3 no
  $ 35,000  n= 390  $     8,337  meanR +0.060 CI-lo -0.035  attrition  -62%  maxDD 95.9%  A1 no   A2 no   A3 no   [386 inexact-stop positions]
  $ 50,000  n= 418  $   -13,905  meanR +0.020 CI-lo -0.075  attrition   57%  maxDD 122.7%  A1 no   A2 no   A3 no
  smallest capital passing A1 AND A2: none of the three
  smallest capital passing A1 AND A2 AND A3 (disclosed addition): none of the three
```

