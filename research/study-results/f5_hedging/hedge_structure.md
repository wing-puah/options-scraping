# hedge_structure — per-era record

_Renamed from `calendar_hedge` on 2026-09-08; the sections below were recorded under the old name and quote it verbatim._

**Question.** Re-derive that one survivor under a pre-registered pick rule and a strict fill rule.

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../README.md) for why this folder exists.


## era v3 — recorded 2026-08-15
<!-- key era=v3 sha=53b7167 -->

population  1,926 results · 4,533 proxy · 11,836 analysis · 805 spy_vix_daily_full  (inputs dated 2026-08-15 12:38 … 2026-08-15 19:03)
run         2026-08-15 23:46:40 · git 53b7167 (main, working tree dirty) · exit 0 · 9.0s
command     python -m scripts.backtest_study.f3_structure.calendar_hedge
excerpt     verdict

```
VERDICT
  H0 FILL           MET
  H2 (primary)      NOT EVALUABLE
  H2 under hold     NOT EVALUABLE   (sensitivity — may not change the verdict)
  Ship ceiling per the pre-registration: an optional second hedge sleeve
  in docs/deployment-rules.md §4, requiring H0 MET and H0b not flipping
  the verdict and H2 MET and H3 deployable at f >= 0.25. Anything less is
  a candidate. Nothing here changes config/backtest.yml.
```

## era v4 · inputs 19941e0 · sha 6b6c652 — recorded 2026-08-19
<!-- key era=v4 sha=6b6c652 inputs=19941e0 -->

population  531 results · 1,326 proxy · 3,799 analysis · 807 spy_vix_daily_full  (inputs dated 2026-08-19 11:10 … 2026-08-19 11:15)
run         2026-08-19 13:03:40 · git 6b6c652 (main, working tree dirty) · exit 0 · 29.9s
command     python -m scripts.backtest_study.f3_structure.calendar_hedge
excerpt     verdict

```
VERDICT
  H0 FILL           NOT MET
  H2 (primary)      NOT EVALUABLE
  H2 under hold     NOT EVALUABLE   (sensitivity — may not change the verdict)
  Ship ceiling per the pre-registration: an optional second hedge sleeve
  in docs/deployment-rules.md §4, requiring H0 MET and H0b not flipping
  the verdict and H2 MET and H3 deployable at f >= 0.25. Anything less is
  a candidate. Nothing here changes config/backtest.yml.
```


## era v4 · inputs dd4c8aa · sha d47e227 — recorded 2026-08-22
<!-- key era=v4 sha=d47e227 inputs=dd4c8aa -->

population  1,212 results · 2,967 proxy · 8,470 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-22 10:37 … 2026-08-22 18:08)
run         2026-08-22 20:13:26 · git d47e227 (main, working tree dirty) · exit 0 · 7.7s
command     python -m scripts.backtest_study.f3_structure.calendar_hedge
excerpt     verdict

```
VERDICT
  H0 FILL           NOT MET
  H2 (primary)      NOT EVALUABLE
  H2 under hold     NOT EVALUABLE   (sensitivity — may not change the verdict)
  Ship ceiling per the pre-registration: an optional second hedge sleeve
  in docs/deployment-rules.md §4, requiring H0 MET and H0b not flipping
  the verdict and H2 MET and H3 deployable at f >= 0.25. Anything less is
  a candidate. Nothing here changes config/backtest.yml.
```


## era v4 · inputs 46cc19b · sha c841a01 — recorded 2026-08-24
<!-- key era=v4 sha=c841a01 inputs=46cc19b -->

population  280 results · 627 proxy · 1,146 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-24 17:09 … 2026-08-24 18:08)
run         2026-08-24 18:21:32 · git c841a01 (main, working tree dirty) · exit 0 · 4.9s
command     python -m scripts.backtest_study.f3_structure.calendar_hedge
excerpt     verdict

```
VERDICT
  H0 FILL           NOT MET
  H2 (primary)      NOT EVALUABLE
  H2 under hold     NOT EVALUABLE   (sensitivity — may not change the verdict)
  Ship ceiling per the pre-registration: an optional second hedge sleeve
  in docs/deployment-rules.md §4, requiring H0 MET and H0b not flipping
  the verdict and H2 MET and H3 deployable at f >= 0.25. Anything less is
  a candidate. Nothing here changes config/backtest.yml.
```


## era v4 · inputs 44c76b5 · sha 25f3e27 — recorded 2026-08-27
<!-- key era=v4 sha=25f3e27 inputs=44c76b5 -->

population  485 results · 1,111 proxy · 1,893 analysis · 813 spy_vix_daily_full  (inputs dated 2026-08-27 11:31 … 2026-08-27 20:34)
run         2026-08-27 20:39:13 · git 25f3e27 (main, working tree dirty) · exit 0 · 10.7s
command     python -m scripts.backtest_study.f3_structure.calendar_hedge
excerpt     verdict

```
VERDICT
  H0 FILL           NOT MET
  H2 (primary)      NOT EVALUABLE
  H2 under hold     NOT EVALUABLE   (sensitivity — may not change the verdict)
  Ship ceiling per the pre-registration: an optional second hedge sleeve
  in docs/deployment-rules.md §4, requiring H0 MET and H0b not flipping
  the verdict and H2 MET and H3 deployable at f >= 0.25. Anything less is
  a candidate. Nothing here changes config/backtest.yml.
```


## era v4 · inputs 1b1ba3c · sha e59356f — recorded 2026-09-04
<!-- key era=v4 sha=e59356f inputs=1b1ba3c -->

population  535 results · 1,303 proxy · 2,212 analysis · 819 spy_vix_daily_full  (inputs dated 2026-09-04 11:10 … 2026-09-04 20:31)
run         2026-09-04 21:55:15 · git e59356f (main, working tree dirty) · exit 0 · 17.0s
command     python -m scripts.backtest_study.f3_structure.calendar_hedge
excerpt     verdict

```
VERDICT
  H0 FILL           NOT MET
  H2 (primary)      NOT EVALUABLE
  H2 under hold     NOT EVALUABLE   (sensitivity — may not change the verdict)
  Ship ceiling per the pre-registration: an optional second hedge sleeve
  in docs/deployment-rules.md §4, requiring H0 MET and H0b not flipping
  the verdict and H2 MET and H3 deployable at f >= 0.25. Anything less is
  a candidate. Nothing here changes config/backtest.yml.
```


## era v4 · inputs 271c4b5 · sha 6d8dfc6 — recorded 2026-09-19
<!-- key era=v4 sha=6d8dfc6 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-19 17:26:15 · git 6d8dfc6 (main, working tree dirty) · exit 0 · 15.4s
command     python -m scripts.backtest_study.f5_hedging.hedge_structure --redo
excerpt     verdict

```
VERDICT
  H0 FILL           NOT MET
  H2 (primary)      NOT EVALUABLE
  H2 under hold     NOT EVALUABLE   (sensitivity — may not change the verdict)
  Ship ceiling per the pre-registration: an optional second hedge sleeve
  in docs/deployment-rules.md §4, requiring H0 MET and H0b not flipping
  the verdict and H2 MET and H3 deployable at f >= 0.25. Anything less is
  a candidate. Nothing here changes config/backtest.yml.
```


## era v4 · inputs 271c4b5 · sha 8e9b6a7 — recorded 2026-09-20
<!-- key era=v4 sha=8e9b6a7 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-20 00:38:30 · git 8e9b6a7 (main, working tree clean) · exit 0 · 15.2s
command     python -m scripts.backtest_study.f5_hedging.hedge_structure
excerpt     verdict

```
VERDICT
  H0 FILL           NOT MET
  H2 (primary)      NOT EVALUABLE
  H2 under hold     NOT EVALUABLE   (sensitivity — may not change the verdict)
  Ship ceiling per the pre-registration: an optional second hedge sleeve
  in docs/deployment-rules.md §4, requiring H0 MET and H0b not flipping
  the verdict and H2 MET and H3 deployable at f >= 0.25. Anything less is
  a candidate. Nothing here changes config/backtest.yml.
```


## era v4 · inputs 7373cdb · sha de5a6f3 — recorded 2026-09-28
<!-- key era=v4 sha=de5a6f3 inputs=7373cdb -->

population  1,012 results · 2,029 proxy · 3,346 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-27 15:57 … 2026-09-28 12:45)
run         2026-09-28 14:16:13 · git de5a6f3 (main, working tree dirty) · exit 0 · 40.6s
command     python -m scripts.backtest_study.f5_hedging.hedge_structure
excerpt     verdict

```
VERDICT
  H0 FILL           NOT MET
  H2 (primary)      NOT EVALUABLE
  H2 under hold     NOT EVALUABLE   (sensitivity — may not change the verdict)
  Ship ceiling per the pre-registration: an optional second hedge sleeve
  in docs/deployment-rules.md §4, requiring H0 MET and H0b not flipping
  the verdict and H2 MET and H3 deployable at f >= 0.25. Anything less is
  a candidate. Nothing here changes config/backtest.yml.
```


## era v4 · inputs e0297c0 · sha 1a7ebd2 — recorded 2026-10-20
<!-- key era=v4 sha=1a7ebd2 inputs=e0297c0 -->

population  1,093 results · 2,131 proxy · 3,534 analysis  (inputs dated 2026-10-20 05:13)
run         2026-10-20 06:32:39 · git 1a7ebd2 (claude/awesome-cori-bhcchi, working tree dirty) · exit 0 · 41.8s
command     python -m scripts.backtest_study.f5_hedging.hedge_structure
missing     backtests/mech_regime/spy_vix_daily_full.csv
excerpt     verdict

```
VERDICT
  H0 FILL           NOT MET
  H2 (primary)      NOT EVALUABLE
  H2 under hold     NOT EVALUABLE   (sensitivity — may not change the verdict)
  Ship ceiling per the pre-registration: an optional second hedge sleeve
  in docs/deployment-rules.md §4, requiring H0 MET and H0b not flipping
  the verdict and H2 MET and H3 deployable at f >= 0.25. Anything less is
  a candidate. Nothing here changes config/backtest.yml.
```


## era v4 · inputs 61bda3a · sha a360724 — recorded 2026-10-26
<!-- key era=v4 sha=a360724 inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 21:25:45 · git a360724 (main, working tree dirty) · exit 0 · 380.2s
command     python -m scripts.backtest_study.f5_hedging.hedge_structure
excerpt     verdict

```
VERDICT
  H0 FILL           NOT MET
  H2 (primary)      NOT MET
  H2 under hold     NOT MET   (sensitivity — may not change the verdict)
  Ship ceiling per the pre-registration: an optional second hedge sleeve
  in docs/deployment-rules.md §4, requiring H0 MET and H0b not flipping
  the verdict and H2 MET and H3 deployable at f >= 0.25. Anything less is
  a candidate. Nothing here changes config/backtest.yml.
```


## era v4 · inputs e7318a6 · sha 49ea5c9 — recorded 2026-11-27
<!-- key era=v4 sha=49ea5c9 inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 13:48:29 · git 49ea5c9 (main, working tree clean) · exit 0 · 74.0s
command     python -m scripts.backtest_study.f5_hedging.hedge_structure
excerpt     verdict

```
VERDICT
  H0 FILL           MET
  H2 (primary)      NOT MET
  H2 under hold     NOT MET   (sensitivity — may not change the verdict)
  Ship ceiling per the pre-registration: an optional second hedge sleeve
  in docs/deployment-rules.md §4, requiring H0 MET and H0b not flipping
  the verdict and H2 MET and H3 deployable at f >= 0.25. Anything less is
  a candidate. Nothing here changes config/backtest.yml.
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 02:11:05 · git 79e087e (main, working tree dirty) · exit 0 · 46.3s
command     python -m scripts.backtest_study.f5_hedging.hedge_structure
excerpt     verdict

```
VERDICT
  H0 FILL           MET
  H2 (primary)      NOT MET
  H2 under hold     NOT MET   (sensitivity — may not change the verdict)
  Ship ceiling per the pre-registration: an optional second hedge sleeve
  in docs/deployment-rules.md §4, requiring H0 MET and H0b not flipping
  the verdict and H2 MET and H3 deployable at f >= 0.25. Anything less is
  a candidate. Nothing here changes config/backtest.yml.
```

