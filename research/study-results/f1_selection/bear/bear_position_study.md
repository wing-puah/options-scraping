# bear_position_study — per-era record

**Question.** Pre-registered cuts on bear_put: is it a SELECTION problem (E<0) or an EXIT problem (E>0 with R<0)?

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../../README.md) for why this folder exists.


## era v3 — recorded 2026-08-15
<!-- key era=v3 sha=53b7167 -->

population  1,926 results · 4,533 proxy · 11,836 analysis · 805 spy_vix_daily_full  (inputs dated 2026-08-15 12:38 … 2026-08-15 19:03)
run         2026-08-15 23:44:53 · git 53b7167 (main, working tree dirty) · exit 0 · 20.5s
command     python -m scripts.backtest_study.f1_selection.bear.bear_position_study
excerpt     verdict

```
DECISION (pre-registered rule, addendum 13)
    DEMOTE requires all three:
      [PASS]  ex-window mean E < 0            (-0.330)
      [PASS]  bootstrap 95% CI upper < 0      ([-0.429, -0.228])
      [PASS]  both time halves negative       (early -0.289, late -0.358)
    CONSTRAIN candidates (n>=30, both halves positive, EX-W): ['|delta| 0.30-0.45']
    VERDICT: DEMOTE TO VETO
```

## era v4 · inputs dd4c8aa · sha d47e227 — recorded 2026-08-22
<!-- key era=v4 sha=d47e227 inputs=dd4c8aa -->

population  1,212 results · 2,967 proxy · 8,470 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-22 10:37 … 2026-08-22 18:08)
run         2026-08-22 18:09:55 · git d47e227 (main, working tree dirty) · exit 0 · 13.2s
command     python -m scripts.backtest_study.f1_selection.bear.bear_position_study
excerpt     verdict

```
DECISION (pre-registered rule, addendum 13)
    DEMOTE requires all three:
      [PASS]  ex-window mean E < 0            (-0.269)
      [PASS]  bootstrap 95% CI upper < 0      ([-0.465, -0.037])
      [PASS]  both time halves negative       (early -0.448, late -0.037)
    CONSTRAIN candidates (n>=30, both halves positive, EX-W): NONE
    VERDICT: DEMOTE TO VETO
```


## era v4 · inputs 46cc19b · sha c841a01 — recorded 2026-08-24
<!-- key era=v4 sha=c841a01 inputs=46cc19b -->

population  280 results · 627 proxy · 1,146 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-24 17:09 … 2026-08-24 18:08)
run         2026-08-24 18:20:19 · git c841a01 (main, working tree dirty) · exit 0 · 8.3s
command     python -m scripts.backtest_study.f1_selection.bear.bear_position_study
excerpt     verdict

```
DECISION (pre-registered rule, addendum 13)
    DEMOTE requires all three:
      [PASS]  ex-window mean E < 0            (-0.288)
      [PASS]  bootstrap 95% CI upper < 0      ([-0.473, -0.076])
      [PASS]  both time halves negative       (early -0.495, late -0.033)
    CONSTRAIN candidates (n>=30, both halves positive, EX-W): NONE
    VERDICT: DEMOTE TO VETO
```


## era v4 · inputs 44c76b5 · sha 25f3e27 — recorded 2026-08-27
<!-- key era=v4 sha=25f3e27 inputs=44c76b5 -->

population  485 results · 1,111 proxy · 1,893 analysis · 813 spy_vix_daily_full  (inputs dated 2026-08-27 11:31 … 2026-08-27 20:34)
run         2026-08-27 23:00:28 · git 25f3e27 (main, working tree dirty) · exit 0 · 49.9s
command     python -m scripts.backtest_study.f1_selection.bear.bear_position_study
excerpt     verdict

```
DECISION (pre-registered rule, addendum 13)
    DEMOTE requires all three:
      [PASS]  ex-window mean E < 0            (-0.284)
      [PASS]  bootstrap 95% CI upper < 0      ([-0.413, -0.140])
      [PASS]  both time halves negative       (early -0.446, late -0.087)
    CONSTRAIN candidates (n>=30, both halves positive, EX-W): NONE
    VERDICT: DEMOTE TO VETO
```


## era v4 · inputs 1b1ba3c · sha e59356f — recorded 2026-09-04
<!-- key era=v4 sha=e59356f inputs=1b1ba3c -->

population  535 results · 1,303 proxy · 2,212 analysis · 819 spy_vix_daily_full  (inputs dated 2026-09-04 11:10 … 2026-09-04 20:31)
run         2026-09-04 20:35:28 · git e59356f (main, working tree dirty) · exit 0 · 14.5s
command     python -m scripts.backtest_study.f1_selection.bear.bear_position_study
excerpt     verdict

```
DECISION (pre-registered rule, addendum 13)
    DEMOTE requires all three:
      [PASS]  ex-window mean E < 0            (-0.222)
      [PASS]  bootstrap 95% CI upper < 0      ([-0.349, -0.087])
      [PASS]  both time halves negative       (early -0.388, late -0.045)
    CONSTRAIN candidates (n>=30, both halves positive, EX-W): NONE
    VERDICT: DEMOTE TO VETO
```


## era v4 · inputs 271c4b5 · sha b670ff5 — recorded 2026-09-20
<!-- key era=v4 sha=b670ff5 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-19 23:25:33 · git b670ff5 (main, working tree dirty) · exit 0 · 26.7s
command     python -m scripts.backtest_study.f1_selection.bear.bear_position_study
excerpt     verdict

```
DECISION (pre-registered rule, addendum 13)
    DEMOTE requires all three:
      [PASS]  ex-window mean E < 0            (-0.256)
      [PASS]  bootstrap 95% CI upper < 0      ([-0.369, -0.135])
      [PASS]  both time halves negative       (early -0.285, late -0.220)
    CONSTRAIN candidates (n>=30, both halves positive, EX-W): NONE
    VERDICT: DEMOTE TO VETO
```


## era v4 · inputs 7373cdb · sha de5a6f3 — recorded 2026-09-28
<!-- key era=v4 sha=de5a6f3 inputs=7373cdb -->

population  1,012 results · 2,029 proxy · 3,346 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-27 15:57 … 2026-09-28 12:45)
run         2026-09-28 12:46:30 · git de5a6f3 (main, working tree dirty) · exit 0 · 33.3s
command     python -m scripts.backtest_study.f1_selection.bear.bear_position_study
excerpt     verdict

```
DECISION (pre-registered rule, addendum 13)
    DEMOTE requires all three:
      [PASS]  ex-window mean E < 0            (-0.292)
      [PASS]  bootstrap 95% CI upper < 0      ([-0.378, -0.202])
      [PASS]  both time halves negative       (early -0.361, late -0.230)
    CONSTRAIN candidates (n>=30, both halves positive, EX-W): NONE
    VERDICT: DEMOTE TO VETO
```


## era v4 · inputs 61bda3a · sha a360724 — recorded 2026-10-27
<!-- key era=v4 sha=a360724 inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-27 11:37:04 · git a360724 (main, working tree dirty) · exit 0 · 77.0s
command     python -m scripts.backtest_study.f1_selection.bear.bear_position_study
excerpt     verdict

```
DECISION (pre-registered rule, addendum 13)
    DEMOTE requires all three:
      [PASS]  ex-window mean E < 0            (-0.306)
      [PASS]  bootstrap 95% CI upper < 0      ([-0.387, -0.222])
      [PASS]  both time halves negative       (early -0.308, late -0.305)
    CONSTRAIN candidates (n>=30, both halves positive, EX-W): NONE
    VERDICT: DEMOTE TO VETO
```


## era v4 · inputs 2f45ae6 · sha 436c8f7 — recorded 2026-11-26
<!-- key era=v4 sha=436c8f7 inputs=2f45ae6 -->

population  1,214 results · 2,286 proxy · 3,826 analysis · 878 spy_vix_daily_full · 703 BaselineDaily  (inputs dated 2026-11-26 11:38 … 2026-11-26 14:01)
run         2026-11-26 14:46:59 · git 436c8f7 (main, working tree clean) · exit 0 · 25.1s
command     python -m scripts.backtest_study.f1_selection.bear.bear_position_study
excerpt     verdict

```
DECISION (pre-registered rule, addendum 13)
    DEMOTE requires all three:
      [PASS]  ex-window mean E < 0            (-0.111)
      [PASS]  bootstrap 95% CI upper < 0      ([-0.206, -0.013])
      [FAIL]  both time halves negative       (early -0.344, late +0.074)
    CONSTRAIN candidates (n>=30, both halves positive, EX-W): NONE
    VERDICT: NO ACTION
```


## era v4 · inputs e7318a6 · sha f04686e — recorded 2026-11-27
<!-- key era=v4 sha=f04686e inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:18:38 · git f04686e (main, working tree clean) · exit 0 · 25.9s
command     python -m scripts.backtest_study.f1_selection.bear.bear_position_study
excerpt     verdict

```
DECISION (pre-registered rule, addendum 13)
    DEMOTE requires all three:
      [PASS]  ex-window mean E < 0            (-0.089)
      [FAIL]  bootstrap 95% CI upper < 0      ([-0.182, +0.011])
      [FAIL]  both time halves negative       (early -0.344, late +0.110)
    CONSTRAIN candidates (n>=30, both halves positive, EX-W): NONE
    VERDICT: NO ACTION
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 20:28:45 · git e8626ed (main, working tree clean) · exit 0 · 79.8s
command     python -m scripts.backtest_study.f1_selection.bear.bear_position_study
excerpt     verdict

```
DECISION (pre-registered rule, addendum 13)
    DEMOTE requires all three:
      [PASS]  ex-window mean E < 0            (-0.124)
      [PASS]  bootstrap 95% CI upper < 0      ([-0.211, -0.031])
      [FAIL]  both time halves negative       (early -0.347, late +0.056)
    CONSTRAIN candidates (n>=30, both halves positive, EX-W): NONE
    VERDICT: NO ACTION
```


## era v4 · inputs 2f409ba · sha 78dbb6d — recorded 2026-12-26
<!-- key era=v4 sha=78dbb6d inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 00:29:39 · git 78dbb6d (main, working tree dirty) · exit 0 · 37.1s
command     python -m scripts.backtest_study.f1_selection.bear.bear_position_study
excerpt     verdict

```
DECISION (pre-registered rule, addendum 13)
    DEMOTE requires all three:
      [PASS]  ex-window mean E < 0            (-0.121)
      [PASS]  bootstrap 95% CI upper < 0      ([-0.209, -0.028])
      [FAIL]  both time halves negative       (early -0.347, late +0.061)
    CONSTRAIN candidates (n>=30, both halves positive, EX-W): NONE
    VERDICT: NO ACTION
```

