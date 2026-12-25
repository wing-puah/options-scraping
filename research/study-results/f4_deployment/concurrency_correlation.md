# concurrency_correlation — per-era record

**Question.** max_positions_per_day caps the FLOW of new positions; nothing caps the STOCK of open ones. Does the SIZE and internal SIMILARITY of the open book degrade per-position outcome, independently of what was selected?

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../README.md) for why this folder exists.


## era v4 · inputs 88c8d65 · sha 64689d0 — recorded 2026-09-04
<!-- key era=v4 sha=64689d0 inputs=88c8d65 -->

population  494 results · 1,144 proxy · 1,975 analysis · 819 spy_vix_daily_full  (inputs dated 2026-09-02 14:53 … 2026-09-04 11:10)
run         2026-09-04 17:14:18 · git 64689d0 (main, working tree dirty) · exit 0 · 38.5s
command     python -m scripts.backtest_study.f4_deployment.concurrency_correlation
excerpt     verdict

```
VERDICT
  arms run (PRIMARY): 13   powered past X1: 11   clearing X2/X3/X6/X7: 0
    C ceiling 5                  gain +0.0006 R   criteria met ----
    C ceiling 8                  gain +0.0345 R   criteria met --6-
    C ceiling 12                 gain -0.0430 R   criteria met ----
    C ceiling 20                 gain +0.0292 R   criteria met --6-
    K 2 / same-direction         gain -0.2174 R   criteria met ----
    K 3 / same-direction         gain -0.0255 R   criteria met ----
    K 5 / same-direction         gain +0.0006 R   criteria met ----
    K 2 / same-direction-and-sector gain +0.0190 R   criteria met ----
    K 3 / same-direction-and-sector gain +0.0054 R   criteria met ----
    K 5 / same-direction-and-sector gain +0.0031 R   criteria met ----
```


## era v3 · inputs 8c64cab · sha e59356f — recorded 2026-09-04
<!-- key era=v3 sha=e59356f inputs=8c64cab -->

population  406 results · 796 proxy · 1,607 analysis · 819 spy_vix_daily_full  (inputs dated 2026-08-15 19:03 … 2026-09-04 11:10)
run         2026-09-04 21:55:33 · git e59356f (main, working tree dirty) · exit 0 · 13.1s
command     python -m scripts.backtest_study.f4_deployment.concurrency_correlation
excerpt     verdict

```
VERDICT
  arms run (PRIMARY): 13   powered past X1: 8   clearing X2/X3/X6/X7: 0
    C ceiling 5                  gain -0.1546 R   criteria met ----
    C ceiling 8                  gain -0.1182 R   criteria met ----
    C ceiling 12                 gain -0.1141 R   criteria met ----
    C ceiling 20                 UNDERPOWERED (19 moved dates, 41 moved positions)
    K 2 / same-direction         gain -0.0729 R   criteria met ----
    K 3 / same-direction         gain -0.0001 R   criteria met ----
    K 5 / same-direction         gain -0.1546 R   criteria met ----
    K 2 / same-direction-and-sector gain +0.0864 R   criteria met ----
    K 3 / same-direction-and-sector gain -0.0478 R   criteria met ----
    K 5 / same-direction-and-sector UNDERPOWERED (19 moved dates, 25 moved positions)
```


## era v4 · inputs 1b1ba3c · sha e59356f — recorded 2026-09-04
<!-- key era=v4 sha=e59356f inputs=1b1ba3c -->

population  535 results · 1,303 proxy · 2,212 analysis · 819 spy_vix_daily_full  (inputs dated 2026-09-04 11:10 … 2026-09-04 20:31)
run         2026-09-04 21:55:49 · git e59356f (main, working tree dirty) · exit 0 · 36.0s
command     python -m scripts.backtest_study.f4_deployment.concurrency_correlation
excerpt     verdict

```
VERDICT
  arms run (PRIMARY): 13   powered past X1: 11   clearing X2/X3/X6/X7: 0
    C ceiling 5                  gain +0.0006 R   criteria met ----
    C ceiling 8                  gain +0.0155 R   criteria met ----
    C ceiling 12                 gain -0.0564 R   criteria met ----
    C ceiling 20                 gain +0.0174 R   criteria met ----
    K 2 / same-direction         gain -0.2174 R   criteria met ----
    K 3 / same-direction         gain -0.0255 R   criteria met ----
    K 5 / same-direction         gain +0.0006 R   criteria met ----
    K 2 / same-direction-and-sector gain +0.0250 R   criteria met ----
    K 3 / same-direction-and-sector gain +0.0109 R   criteria met ----
    K 5 / same-direction-and-sector gain +0.0080 R   criteria met ----
```


## era v4 · inputs 271c4b5 · sha 8e9b6a7 — recorded 2026-09-20
<!-- key era=v4 sha=8e9b6a7 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-19 23:50:35 · git 8e9b6a7 (main, working tree clean) · exit 0 · 28.7s
command     python -m scripts.backtest_study.f4_deployment.concurrency_correlation
excerpt     verdict

```
VERDICT
  arms run (PRIMARY): 13   powered past X1: 12   clearing X2/X3/X6/X7: 0
    C ceiling 5                  gain +0.0370 R   criteria met ----
    C ceiling 8                  gain +0.0047 R   criteria met ----
    C ceiling 12                 gain +0.0150 R   criteria met ----
    C ceiling 20                 gain +0.0030 R   criteria met ----
    K 2 / same-direction         gain -0.0072 R   criteria met ----
    K 3 / same-direction         gain +0.0416 R   criteria met ----
    K 5 / same-direction         gain +0.0370 R   criteria met ----
    K 2 / same-direction-and-sector gain +0.0218 R   criteria met ----
    K 3 / same-direction-and-sector gain +0.0432 R   criteria met ----
    K 5 / same-direction-and-sector gain +0.0663 R   criteria met 236-
```


## era v4 · inputs 7373cdb · sha de5a6f3 — recorded 2026-09-28
<!-- key era=v4 sha=de5a6f3 inputs=7373cdb -->

population  1,012 results · 2,029 proxy · 3,346 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-27 15:57 … 2026-09-28 12:45)
run         2026-09-28 14:12:37 · git de5a6f3 (main, working tree dirty) · exit 0 · 48.7s
command     python -m scripts.backtest_study.f4_deployment.concurrency_correlation
excerpt     verdict

```
VERDICT
  arms run (PRIMARY): 13   powered past X1: 13   clearing X2/X3/X6/X7: 0
    C ceiling 5                  gain +0.0098 R   criteria met ----
    C ceiling 8                  gain +0.0497 R   criteria met --6-
    C ceiling 12                 gain +0.0055 R   criteria met ----
    C ceiling 20                 gain -0.0016 R   criteria met ----
    K 2 / same-direction         gain -0.0274 R   criteria met ----
    K 3 / same-direction         gain -0.0249 R   criteria met ----
    K 5 / same-direction         gain +0.0069 R   criteria met ----
    K 2 / same-direction-and-sector gain -0.0041 R   criteria met ----
    K 3 / same-direction-and-sector gain -0.0373 R   criteria met ----
    K 5 / same-direction-and-sector gain -0.0060 R   criteria met ----
    K 2 / same-underlying        gain -0.0004 R   criteria met ----
    K 3 / same-underlying        gain -0.0107 R   criteria met ----
    K 5 / same-underlying        gain +0.0032 R   criteria met ----
>>> NOISE — all 13 powered arms sit inside ARM N's band. Neither the SIZE of the open book nor its internal similarity degrades per-position outcome …
```


## era v4 · inputs 61bda3a · sha 3dae88d — recorded 2026-10-26
<!-- key era=v4 sha=3dae88d inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 19:11:22 · git 3dae88d (main, working tree dirty) · exit 0 · 209.1s
command     python -m scripts.backtest_study.f4_deployment.concurrency_correlation
excerpt     verdict

```
VERDICT
  arms run (PRIMARY): 13   powered past X1: 12   clearing X2/X3/X6/X7: 0
    C ceiling 5                  gain +0.0282 R   criteria met --6-
    C ceiling 8                  gain -0.0060 R   criteria met ----
    C ceiling 12                 gain -0.0096 R   criteria met ----
    C ceiling 20                 gain -0.0142 R   criteria met ----
    K 2 / same-direction         gain +0.0127 R   criteria met ----
    K 3 / same-direction         gain -0.0019 R   criteria met ----
    K 5 / same-direction         gain +0.0120 R   criteria met ----
    K 2 / same-direction-and-sector gain -0.0341 R   criteria met ----
    K 3 / same-direction-and-sector gain -0.0348 R   criteria met ----
    K 5 / same-direction-and-sector gain +0.0068 R   criteria met ----
    K 2 / same-underlying        gain -0.0052 R   criteria met ----
    K 3 / same-underlying        gain -0.0068 R   criteria met ----
    K 5 / same-underlying        UNDERPOWERED (16 moved dates, 17 moved positions)
>>> NOISE — all 12 powered arms sit inside ARM N's band. Neither the SIZE of the open book nor its internal similarity degrades per-position outcome …
```


## era v4 · inputs e7318a6 · sha f04686e — recorded 2026-11-27
<!-- key era=v4 sha=f04686e inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:42:28 · git f04686e (main, working tree clean) · exit 0 · 29.1s
command     python -m scripts.backtest_study.f4_deployment.concurrency_correlation
excerpt     verdict

```
VERDICT
  arms run (PRIMARY): 13   powered past X1: 13   clearing X2/X3/X6/X7: 0
    C ceiling 5                  gain +0.0600 R   criteria met --6-
    C ceiling 8                  gain -0.0017 R   criteria met ----
    C ceiling 12                 gain -0.0076 R   criteria met ----
    C ceiling 20                 gain -0.0006 R   criteria met ----
    K 2 / same-direction         gain +0.0508 R   criteria met --6-
    K 3 / same-direction         gain +0.0483 R   criteria met --6-
    K 5 / same-direction         gain +0.0474 R   criteria met --6-
    K 2 / same-direction-and-sector gain -0.0507 R   criteria met ----
    K 3 / same-direction-and-sector gain -0.0414 R   criteria met ----
    K 5 / same-direction-and-sector gain -0.0142 R   criteria met ----
    K 2 / same-underlying        gain -0.0208 R   criteria met ----
    K 3 / same-underlying        gain -0.0181 R   criteria met ----
    K 5 / same-underlying        gain +0.0043 R   criteria met ----
>>> NOISE — all 13 powered arms sit inside ARM N's band. Neither the SIZE of the open book nor its internal similarity degrades per-position outcome …
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 23:09:56 · git e8626ed (main, working tree clean) · exit 0 · 30.4s
command     python -m scripts.backtest_study.f4_deployment.concurrency_correlation
excerpt     verdict

```
VERDICT
  arms run (PRIMARY): 13   powered past X1: 13   clearing X2/X3/X6/X7: 0
    C ceiling 5                  gain +0.0427 R   criteria met --6-
    C ceiling 8                  gain -0.0066 R   criteria met ----
    C ceiling 12                 gain -0.0173 R   criteria met ----
    C ceiling 20                 gain -0.0053 R   criteria met ----
    K 2 / same-direction         gain +0.0277 R   criteria met ----
    K 3 / same-direction         gain +0.0284 R   criteria met ----
    K 5 / same-direction         gain +0.0311 R   criteria met --6-
    K 2 / same-direction-and-sector gain -0.0395 R   criteria met ----
    K 3 / same-direction-and-sector gain -0.0367 R   criteria met ----
    K 5 / same-direction-and-sector gain -0.0116 R   criteria met ----
    K 2 / same-underlying        gain -0.0120 R   criteria met ----
    K 3 / same-underlying        gain -0.0144 R   criteria met ----
    K 5 / same-underlying        gain +0.0119 R   criteria met --6-
>>> NOISE — all 13 powered arms sit inside ARM N's band. Neither the SIZE of the open book nor its internal similarity degrades per-position outcome …
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:33:42 · git 79e087e (main, working tree clean) · exit 0 · 32.3s
command     python -m scripts.backtest_study.f4_deployment.concurrency_correlation
excerpt     verdict

```
VERDICT
  arms run (PRIMARY): 13   powered past X1: 13   clearing X2/X3/X6/X7: 0
    C ceiling 5                  gain +0.0440 R   criteria met --6-
    C ceiling 8                  gain -0.0146 R   criteria met ----
    C ceiling 12                 gain -0.0113 R   criteria met ----
    C ceiling 20                 gain -0.0060 R   criteria met ----
    K 2 / same-direction         gain +0.0277 R   criteria met ----
    K 3 / same-direction         gain +0.0262 R   criteria met ----
    K 5 / same-direction         gain +0.0320 R   criteria met --6-
    K 2 / same-direction-and-sector gain -0.0404 R   criteria met ----
    K 3 / same-direction-and-sector gain -0.0375 R   criteria met ----
    K 5 / same-direction-and-sector gain -0.0122 R   criteria met ----
    K 2 / same-underlying        gain -0.0097 R   criteria met ----
    K 3 / same-underlying        gain -0.0154 R   criteria met ----
    K 5 / same-underlying        gain +0.0119 R   criteria met --6-
>>> NOISE — all 13 powered arms sit inside ARM N's band. Neither the SIZE of the open book nor its internal similarity degrades per-position outcome …
```

