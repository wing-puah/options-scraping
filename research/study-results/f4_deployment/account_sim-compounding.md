# account_sim-compounding — per-era record

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../README.md) for why this folder exists.


## era v3 — recorded 2026-08-15
<!-- key era=v3 sha=53b7167 -->

population  1,926 results · 4,533 proxy · 11,836 analysis · 805 spy_vix_daily_full  (inputs dated 2026-08-15 12:38 … 2026-08-15 19:03)
run         2026-08-15 23:47:27 · git 53b7167 (main, working tree dirty) · exit 0 · 3.8s
command     python -m scripts.backtest_study.f4_deployment.account_sim --compounding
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
run         2026-08-22 18:16:47 · git d47e227 (main, working tree dirty) · exit 0 · 3.6s
command     python -m scripts.backtest_study.f4_deployment.account_sim --compounding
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
run         2026-08-24 18:23:03 · git c841a01 (main, working tree dirty) · exit 0 · 2.3s
command     python -m scripts.backtest_study.f4_deployment.account_sim --compounding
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
run         2026-08-27 20:42:43 · git 25f3e27 (main, working tree dirty) · exit 0 · 3.2s
command     python -m scripts.backtest_study.f4_deployment.account_sim --compounding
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


## era v4 · inputs 1b1ba3c · sha e59356f — recorded 2026-09-04
<!-- key era=v4 sha=e59356f inputs=1b1ba3c -->

population  535 results · 1,303 proxy · 2,212 analysis · 819 spy_vix_daily_full  (inputs dated 2026-09-04 11:10 … 2026-09-04 20:31)
run         2026-09-04 20:44:45 · git e59356f (main, working tree dirty) · exit 0 · 3.1s
command     python -m scripts.backtest_study.f4_deployment.account_sim --compounding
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


## era v4 · inputs 1b1ba3c · sha b007f95 — recorded 2026-09-04
<!-- key era=v4 sha=b007f95 inputs=1b1ba3c -->

population  535 results · 1,303 proxy · 2,212 analysis · 819 spy_vix_daily_full  (inputs dated 2026-09-04 11:10 … 2026-09-04 20:31)
run         2026-09-04 22:26:47 · git b007f95 (main, working tree clean) · exit 0 · 5.5s
command     python -m scripts.backtest_study.f4_deployment.account_sim --compounding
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


## era v4 · inputs 271c4b5 · sha 8e9b6a7 — recorded 2026-09-20
<!-- key era=v4 sha=8e9b6a7 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-19 23:50:29 · git 8e9b6a7 (main, working tree clean) · exit 0 · 6.0s
command     python -m scripts.backtest_study.f4_deployment.account_sim --compounding
excerpt     verdict

```
VERDICT (PRIMARY dense episodes population — the primary)
  A1  MET
  A2  MET
  A3  NOT MET
  A4  MET
  A5  NOT MET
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
run         2026-09-20 12:15:53 · git 1c163c5 (main, working tree clean) · exit 0 · 9.7s
command     python -m scripts.backtest_study.f4_deployment.account_sim --compounding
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
  $ 25,000  n= 253  $    35,233  meanR +0.281 CI-lo +0.170  attrition  204%  maxDD 34.2%  A1 MET  A2 MET  A3 no   [241 inexact-stop positions]
  $ 35,000  n= 266  $    28,010  meanR +0.241 CI-lo +0.129  attrition  109%  maxDD 31.0%  A1 MET  A2 MET  A3 no   [265 inexact-stop positions]
  $ 50,000  n= 276  $    63,442  meanR +0.285 CI-lo +0.157  attrition   94%  maxDD 24.3%  A1 MET  A2 MET  A3 MET
  smallest capital passing A1 AND A2: $25,000
  smallest capital passing A1 AND A2 AND A3 (disclosed addition): $50,000
```


## era v4 · inputs 7373cdb · sha de5a6f3 — recorded 2026-09-28
<!-- key era=v4 sha=de5a6f3 inputs=7373cdb -->

population  1,012 results · 2,029 proxy · 3,346 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-27 15:57 … 2026-09-28 12:45)
run         2026-09-28 14:18:32 · git de5a6f3 (main, working tree dirty) · exit 0 · 26.7s
command     python -m scripts.backtest_study.f4_deployment.account_sim --compounding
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
  $ 25,000  n= 364  $     9,864  meanR +0.108 CI-lo +0.016  attrition -49320%  maxDD 82.0%  A1 no   A2 no   A3 no   [353 inexact-stop positions]
  $ 35,000  n= 400  $    20,125  meanR +0.108 CI-lo +0.016  attrition   90%  maxDD 50.9%  A1 no   A2 MET  A3 no   [246 inexact-stop positions]
  $ 50,000  n= 426  $    22,588  meanR +0.082 CI-lo -0.014  attrition   56%  maxDD 44.4%  A1 no   A2 no   A3 no
  smallest capital passing A1 AND A2: none of the three
  smallest capital passing A1 AND A2 AND A3 (disclosed addition): none of the three
```


## era v4 · inputs 61bda3a · sha 3dae88d — recorded 2026-10-26
<!-- key era=v4 sha=3dae88d inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 19:08:47 · git 3dae88d (main, working tree dirty) · exit 0 · 92.3s
command     python -m scripts.backtest_study.f4_deployment.account_sim --compounding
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
  $ 25,000  n= 353  $    25,182  meanR +0.138 CI-lo +0.037  attrition   78%  maxDD 69.8%  A1 no   A2 MET  A3 no   [230 inexact-stop positions]
  $ 35,000  n= 383  $    20,439  meanR +0.116 CI-lo +0.020  attrition   85%  maxDD 52.7%  A1 no   A2 MET  A3 no   [194 inexact-stop positions]
  $ 50,000  n= 406  $    28,434  meanR +0.110 CI-lo +0.010  attrition  108%  maxDD 42.6%  A1 no   A2 MET  A3 no
  smallest capital passing A1 AND A2: none of the three
  smallest capital passing A1 AND A2 AND A3 (disclosed addition): none of the three
```


## era v4 · inputs fe17826 · sha 332786e — recorded 2026-11-26
<!-- key era=v4 sha=332786e inputs=fe17826 -->

population  1,178 results · 2,273 proxy · 3,792 analysis · 873 spy_vix_daily_full · 703 BaselineDaily  (inputs dated 2026-11-21 12:09 … 2026-11-26 11:54)
run         2026-11-26 12:16:16 · git 332786e (main, working tree dirty) · exit 0 · 107.3s
command     python -m scripts.backtest_study.f4_deployment.account_sim --compounding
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
  $ 25,000  n= 353  $    15,740  meanR +0.109 CI-lo +0.009  attrition   68%  maxDD 72.5%  A1 no   A2 MET  A3 no   [229 inexact-stop positions]
  $ 35,000  n= 385  $    17,301  meanR +0.103 CI-lo +0.006  attrition   99%  maxDD 52.7%  A1 no   A2 MET  A3 no   [210 inexact-stop positions]
  $ 50,000  n= 404  $    17,682  meanR +0.087 CI-lo -0.013  attrition  101%  maxDD 45.0%  A1 no   A2 MET  A3 no
  smallest capital passing A1 AND A2: none of the three
  smallest capital passing A1 AND A2 AND A3 (disclosed addition): none of the three
```


## era v4 · inputs e7318a6 · sha f04686e — recorded 2026-11-27
<!-- key era=v4 sha=f04686e inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:42:02 · git f04686e (main, working tree clean) · exit 0 · 15.7s
command     python -m scripts.backtest_study.f4_deployment.account_sim --compounding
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
  $ 25,000  n= 385  $      -147  meanR +0.063 CI-lo -0.031  attrition   -3%  maxDD 134.5%  A1 no   A2 no   A3 no   [260 inexact-stop positions]
  $ 35,000  n= 408  $    -8,778  meanR +0.050 CI-lo -0.045  attrition   67%  maxDD 113.0%  A1 no   A2 MET  A3 no   [203 inexact-stop positions]
  $ 50,000  n= 443  $   -18,249  meanR +0.022 CI-lo -0.075  attrition   76%  maxDD 114.9%  A1 no   A2 MET  A3 no
  smallest capital passing A1 AND A2: none of the three
  smallest capital passing A1 AND A2 AND A3 (disclosed addition): none of the three
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 23:09:30 · git e8626ed (main, working tree clean) · exit 0 · 16.3s
command     python -m scripts.backtest_study.f4_deployment.account_sim --compounding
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
  $ 25,000  n= 397  $       852  meanR +0.069 CI-lo -0.021  attrition   68%  maxDD 149.3%  A1 no   A2 MET  A3 no   [272 inexact-stop positions]
  $ 35,000  n= 427  $    -4,324  meanR +0.060 CI-lo -0.031  attrition   35%  maxDD 116.9%  A1 no   A2 no   A3 no   [219 inexact-stop positions]
  $ 50,000  n= 461  $   -11,983  meanR +0.039 CI-lo -0.051  attrition   50%  maxDD 118.6%  A1 no   A2 no   A3 no   [6 inexact-stop positions]
  smallest capital passing A1 AND A2: none of the three
  smallest capital passing A1 AND A2 AND A3 (disclosed addition): none of the three
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:33:14 · git 79e087e (main, working tree clean) · exit 0 · 16.8s
command     python -m scripts.backtest_study.f4_deployment.account_sim --compounding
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
  $ 25,000  n= 398  $       241  meanR +0.067 CI-lo -0.025  attrition  -58%  maxDD 151.7%  A1 no   A2 no   A3 no   [273 inexact-stop positions]
  $ 35,000  n= 427  $    -4,324  meanR +0.060 CI-lo -0.031  attrition   37%  maxDD 116.9%  A1 no   A2 no   A3 no   [219 inexact-stop positions]
  $ 50,000  n= 461  $   -11,535  meanR +0.040 CI-lo -0.051  attrition   49%  maxDD 118.1%  A1 no   A2 no   A3 no   [6 inexact-stop positions]
  smallest capital passing A1 AND A2: none of the three
  smallest capital passing A1 AND A2 AND A3 (disclosed addition): none of the three
```

