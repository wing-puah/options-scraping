# hedge_timing — per-era record

**Question.** The bear hedge sleeve is deployed on discretionary triggers — chop, a SPY gap-up, a 4-5-day SPY down-run. Does any of them, made mechanical, pick a day on which the hedge earns more than the SAME day's ladder-eligible long?

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../README.md) for why this folder exists.


## era v4 · inputs 3c7de59 · sha 1d9b40c — recorded 2026-08-28
<!-- key era=v4 sha=1d9b40c inputs=3c7de59 -->

population  485 results · 1,111 proxy · 1,893 analysis · 814 spy_vix_daily_full  (inputs dated 2026-08-27 20:34 … 2026-08-28 10:40)
run         2026-08-28 11:41:06 · git 1d9b40c (main, working tree dirty) · exit 0 · 11.7s
command     python -m scripts.backtest_study.f4_deployment.hedge_timing
excerpt     verdict

```
VERDICT (pre-registered grammar, pre-registrations/f4_deployment/hedge_timing.md)
  ARM H1-CHOP        : NULL
  ARM H3-CHOP        : NULL
  ARM H4-CHOP        : UNSTABLE
  ARM H2-CHOP        : NULL   (control, not a headline)
  ARM H1-GAP         : NULL
  ARM H3-GAP         : CONTRARY
  ARM H4-GAP         : CONTRARY
  ARM H2-GAP         : NULL   (control, not a headline)
  ARM H1-DECLINE     : NULL
  ARM H3-DECLINE     : NULL
  ARM H4-DECLINE     : UNSTABLE
```


## era v3 · inputs aadab56 · sha 1d9b40c — recorded 2026-08-28
<!-- key era=v3 sha=1d9b40c inputs=aadab56 -->

population  406 results · 796 proxy · 1,607 analysis · 814 spy_vix_daily_full  (inputs dated 2026-08-15 19:03 … 2026-08-28 10:40)
run         2026-08-28 11:41:54 · git 1d9b40c (main, working tree dirty) · exit 0 · 8.9s
command     python -m scripts.backtest_study.f4_deployment.hedge_timing
excerpt     verdict

```
VERDICT (pre-registered grammar, pre-registrations/f4_deployment/hedge_timing.md)
  ARM H1-CHOP        : NULL
  ARM H3-CHOP        : NULL
  ARM H4-CHOP        : NULL
  ARM H2-CHOP        : NULL   (control, not a headline)
  ARM H1-GAP         : NULL
  ARM H3-GAP         : UNDERPOWERED
  ARM H4-GAP         : NULL
  ARM H2-GAP         : NULL   (control, not a headline)
  ARM H1-DECLINE     : NULL
  ARM H3-DECLINE     : NULL
  ARM H4-DECLINE     : NULL
```


## era v4 · inputs 3c7de59 · sha 1fe4923 — recorded 2026-08-28
<!-- key era=v4 sha=1fe4923 inputs=3c7de59 -->

population  485 results · 1,111 proxy · 1,893 analysis · 814 spy_vix_daily_full  (inputs dated 2026-08-27 20:34 … 2026-08-28 10:40)
run         2026-08-28 11:54:06 · git 1fe4923 (main, working tree dirty) · exit 0 · 4.4s
command     python -m scripts.backtest_study.f4_deployment.hedge_timing
excerpt     verdict

```
VERDICT (pre-registered grammar, pre-registrations/f4_deployment/hedge_timing.md)
  ARM H1-CHOP        : NULL
  ARM H3-CHOP        : NULL
  ARM H4-CHOP        : UNSTABLE
  ARM H2-CHOP        : NULL   (control, not a headline)
  ARM H1-GAP         : NULL
  ARM H3-GAP         : CONTRARY
  ARM H4-GAP         : CONTRARY
  ARM H2-GAP         : NULL   (control, not a headline)
  ARM H1-DECLINE     : NULL
  ARM H3-DECLINE     : NULL
  ARM H4-DECLINE     : UNSTABLE
```


## era v3 · inputs aadab56 · sha 1fe4923 — recorded 2026-08-28
<!-- key era=v3 sha=1fe4923 inputs=aadab56 -->

population  406 results · 796 proxy · 1,607 analysis · 814 spy_vix_daily_full  (inputs dated 2026-08-15 19:03 … 2026-08-28 10:40)
run         2026-08-28 11:54:11 · git 1fe4923 (main, working tree dirty) · exit 0 · 3.6s
command     python -m scripts.backtest_study.f4_deployment.hedge_timing
excerpt     verdict

```
VERDICT (pre-registered grammar, pre-registrations/f4_deployment/hedge_timing.md)
  ARM H1-CHOP        : NULL
  ARM H3-CHOP        : NULL
  ARM H4-CHOP        : NULL
  ARM H2-CHOP        : NULL   (control, not a headline)
  ARM H1-GAP         : NULL
  ARM H3-GAP         : UNDERPOWERED
  ARM H4-GAP         : NULL
  ARM H2-GAP         : NULL   (control, not a headline)
  ARM H1-DECLINE     : NULL
  ARM H3-DECLINE     : NULL
  ARM H4-DECLINE     : NULL
```


## era v4 · inputs 1b1ba3c · sha e59356f — recorded 2026-09-04
<!-- key era=v4 sha=e59356f inputs=1b1ba3c -->

population  535 results · 1,303 proxy · 2,212 analysis · 819 spy_vix_daily_full  (inputs dated 2026-09-04 11:10 … 2026-09-04 20:31)
run         2026-09-04 20:46:54 · git e59356f (main, working tree dirty) · exit 0 · 4.6s
command     python -m scripts.backtest_study.f4_deployment.hedge_timing
excerpt     verdict

```
VERDICT (pre-registered grammar, pre-registrations/f4_deployment/hedge_timing.md)
  ARM H1-CHOP        : NULL
  ARM H3-CHOP        : NULL
  ARM H4-CHOP        : NULL
  ARM H2-CHOP        : NULL   (control, not a headline)
  ARM H1-GAP         : CONTRARY
  ARM H3-GAP         : CONTRARY
  ARM H4-GAP         : NULL
  ARM H2-GAP         : NULL   (control, not a headline)
  ARM H1-DECLINE     : NULL
  ARM H3-DECLINE     : NULL
  ARM H4-DECLINE     : NULL
```


## era v4 · inputs 271c4b5 · sha 8e9b6a7 — recorded 2026-09-20
<!-- key era=v4 sha=8e9b6a7 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-20 00:38:46 · git 8e9b6a7 (main, working tree clean) · exit 0 · 9.0s
command     python -m scripts.backtest_study.f5_hedging.hedge_timing
excerpt     verdict

```
VERDICT (pre-registered grammar, pre-registrations/f5_hedging/hedge_timing.md)
  ARM H1-CHOP        : NULL
  ARM H3-CHOP        : NULL
  ARM H4-CHOP        : NULL
  ARM H2-CHOP        : NULL   (control, not a headline)
  ARM H1-GAP         : NULL
  ARM H3-GAP         : CONTRARY
  ARM H4-GAP         : NULL
  ARM H2-GAP         : TIMING-CANDIDATE   (control, not a headline)
  ARM H1-DECLINE     : NULL
  ARM H3-DECLINE     : NULL
  ARM H4-DECLINE     : NULL
```


## era v4 · inputs 7373cdb · sha de5a6f3 — recorded 2026-09-28
<!-- key era=v4 sha=de5a6f3 inputs=7373cdb -->

population  1,012 results · 2,029 proxy · 3,346 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-27 15:57 … 2026-09-28 12:45)
run         2026-09-28 14:16:54 · git de5a6f3 (main, working tree dirty) · exit 0 · 10.3s
command     python -m scripts.backtest_study.f5_hedging.hedge_timing
excerpt     verdict

```
VERDICT (pre-registered grammar, pre-registrations/f5_hedging/hedge_timing.md)
  ARM H1-CHOP        : NULL
  ARM H3-CHOP        : NULL
  ARM H4-CHOP        : UNSTABLE
  ARM H2-CHOP        : NULL   (control, not a headline)
  ARM H1-GAP         : NULL
  ARM H3-GAP         : CONTRARY
  ARM H4-GAP         : UNSTABLE
  ARM H2-GAP         : TIMING-CANDIDATE   (control, not a headline)
  ARM H1-DECLINE     : NULL
  ARM H3-DECLINE     : NULL
  ARM H4-DECLINE     : UNSTABLE
  ARM H2-DECLINE     : NULL   (control, not a headline)
  headline tests: 9 (3 families x H1/H3/H4, fixed at registration)
  TIMING-CANDIDATE survivors: 0  (~0.45 expected by chance at 5%)
  Sensitivities and secondaries carry NO verdict and may never promote one.
  NOTHING SHIPS FROM THIS STUDY UNDER ANY OUTCOME. A TIMING-CANDIDATE queues an
  independent-window confirmation; a CONTRARY drafts a deployment-rules §4
  prohibition and HOLDS it for the operator; an all-NULL/UNDERPOWERED read adds
  one subtraction sentence to §4 plus the standing census finding that the
  4-5-day streak rule is not testable at this book's emission density.
```


## era v4 · inputs 61bda3a · sha a360724 — recorded 2026-10-26
<!-- key era=v4 sha=a360724 inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 21:32:14 · git a360724 (main, working tree dirty) · exit 0 · 33.9s
command     python -m scripts.backtest_study.f5_hedging.hedge_timing
excerpt     verdict

```
VERDICT (pre-registered grammar, pre-registrations/f5_hedging/hedge_timing.md)
  ARM H1-CHOP        : NULL
  ARM H3-CHOP        : UNSTABLE
  ARM H4-CHOP        : NULL
  ARM H2-CHOP        : NULL   (control, not a headline)
  ARM H1-GAP         : NULL
  ARM H3-GAP         : UNSTABLE
  ARM H4-GAP         : NULL
  ARM H2-GAP         : UNSTABLE   (control, not a headline)
  ARM H1-DECLINE     : TIMING-CANDIDATE
  ARM H3-DECLINE     : UNSTABLE
  ARM H4-DECLINE     : NULL
  ARM H2-DECLINE     : NULL   (control, not a headline)
  headline tests: 9 (3 families x H1/H3/H4, fixed at registration)
  TIMING-CANDIDATE survivors: 1  (~0.45 expected by chance at 5%)
  Sensitivities and secondaries carry NO verdict and may never promote one.
  NOTHING SHIPS FROM THIS STUDY UNDER ANY OUTCOME. A TIMING-CANDIDATE queues an
  independent-window confirmation; a CONTRARY drafts a deployment-rules §4
  prohibition and HOLDS it for the operator; an all-NULL/UNDERPOWERED read adds
  one subtraction sentence to §4 plus the standing census finding that the
  4-5-day streak rule is not testable at this book's emission density.
```


## era v4 · inputs e7318a6 · sha f04686e — recorded 2026-11-27
<!-- key era=v4 sha=f04686e inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:45:46 · git f04686e (main, working tree clean) · exit 0 · 6.9s
command     python -m scripts.backtest_study.f5_hedging.hedge_timing
excerpt     verdict

```
VERDICT (pre-registered grammar, pre-registrations/f5_hedging/hedge_timing.md)
  ARM H1-CHOP        : NULL
  ARM H3-CHOP        : NULL
  ARM H4-CHOP        : NULL
  ARM H2-CHOP        : NULL   (control, not a headline)
  ARM H1-GAP         : NULL
  ARM H3-GAP         : NULL
  ARM H4-GAP         : NULL
  ARM H2-GAP         : UNSTABLE   (control, not a headline)
  ARM H1-DECLINE     : UNSTABLE
  ARM H3-DECLINE     : NULL
  ARM H4-DECLINE     : NULL
  ARM H2-DECLINE     : NULL   (control, not a headline)
  headline tests: 9 (3 families x H1/H3/H4, fixed at registration)
  TIMING-CANDIDATE survivors: 0  (~0.45 expected by chance at 5%)
  Sensitivities and secondaries carry NO verdict and may never promote one.
  NOTHING SHIPS FROM THIS STUDY UNDER ANY OUTCOME. A TIMING-CANDIDATE queues an
  independent-window confirmation; a CONTRARY drafts a deployment-rules §4
  prohibition and HOLDS it for the operator; an all-NULL/UNDERPOWERED read adds
  one subtraction sentence to §4 plus the standing census finding that the
  4-5-day streak rule is not testable at this book's emission density.
```


## era v4 · inputs 2f409ba · sha 78dbb6d — recorded 2026-12-25
<!-- key era=v4 sha=78dbb6d inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 23:49:11 · git 78dbb6d (main, working tree clean) · exit 0 · 12.0s
command     python -m scripts.backtest_study.f5_hedging.hedge_timing
excerpt     verdict

```
VERDICT (pre-registered grammar, pre-registrations/f5_hedging/hedge_timing.md)
  ARM H1-CHOP        : NULL
  ARM H3-CHOP        : UNSTABLE
  ARM H4-CHOP        : NULL
  ARM H2-CHOP        : NULL   (control, not a headline)
  ARM H1-GAP         : NULL
  ARM H3-GAP         : NULL
  ARM H4-GAP         : NULL
  ARM H2-GAP         : UNSTABLE   (control, not a headline)
  ARM H1-DECLINE     : NULL
  ARM H3-DECLINE     : NULL
  ARM H4-DECLINE     : NULL
  ARM H2-DECLINE     : NULL   (control, not a headline)
  headline tests: 9 (3 families x H1/H3/H4, fixed at registration)
  TIMING-CANDIDATE survivors: 0  (~0.45 expected by chance at 5%)
  Sensitivities and secondaries carry NO verdict and may never promote one.
  NOTHING SHIPS FROM THIS STUDY UNDER ANY OUTCOME. A TIMING-CANDIDATE queues an
  independent-window confirmation; a CONTRARY drafts a deployment-rules §4
  prohibition and HOLDS it for the operator; an all-NULL/UNDERPOWERED read adds
  one subtraction sentence to §4 plus the standing census finding that the
  4-5-day streak rule is not testable at this book's emission density.
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:50:44 · git 79e087e (main, working tree dirty) · exit 0 · 7.0s
command     python -m scripts.backtest_study.f5_hedging.hedge_timing
excerpt     verdict

```
VERDICT (pre-registered grammar, pre-registrations/f5_hedging/hedge_timing.md)
  ARM H1-CHOP        : NULL
  ARM H3-CHOP        : UNSTABLE
  ARM H4-CHOP        : NULL
  ARM H2-CHOP        : NULL   (control, not a headline)
  ARM H1-GAP         : NULL
  ARM H3-GAP         : NULL
  ARM H4-GAP         : NULL
  ARM H2-GAP         : UNSTABLE   (control, not a headline)
  ARM H1-DECLINE     : NULL
  ARM H3-DECLINE     : NULL
  ARM H4-DECLINE     : NULL
  ARM H2-DECLINE     : NULL   (control, not a headline)
  headline tests: 9 (3 families x H1/H3/H4, fixed at registration)
  TIMING-CANDIDATE survivors: 0  (~0.45 expected by chance at 5%)
  Sensitivities and secondaries carry NO verdict and may never promote one.
  NOTHING SHIPS FROM THIS STUDY UNDER ANY OUTCOME. A TIMING-CANDIDATE queues an
  independent-window confirmation; a CONTRARY drafts a deployment-rules §4
  prohibition and HOLDS it for the operator; an all-NULL/UNDERPOWERED read adds
  one subtraction sentence to §4 plus the standing census finding that the
  4-5-day streak rule is not testable at this book's emission density.
```

