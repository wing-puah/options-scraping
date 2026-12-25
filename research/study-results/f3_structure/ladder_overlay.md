# ladder_overlay — per-era record

**Question.** Does selling a shorter-dated short call against a long-dated bull call spread — and rolling that short call as each one expires — beat simply running the spread to the shipped §5 exits, and would a naked put beat both?

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../README.md) for why this folder exists.


## era v4 · inputs b462dfe · sha 8aed569 — recorded 2026-09-10
<!-- key era=v4 sha=8aed569 inputs=b462dfe -->

population  598 results · 1,665 proxy · 2,677 analysis · 823 spy_vix_daily_full  (inputs dated 2026-09-08 22:38 … 2026-09-10 11:32)
run         2026-09-10 22:17:35 · git 8aed569 (main, working tree dirty) · exit 0 · 210.1s
command     python -m scripts.backtest_study.f3_structure.ladder_overlay
excerpt     matched

```
  >= 8 shared dates required; fewer means E3 is NOT EVALUABLE and the cell
```


## era v3 · inputs e5140f3 · sha 2d72047 — recorded 2026-09-16
<!-- key era=v3 sha=2d72047 inputs=e5140f3 -->

population  406 results · 796 proxy · 1,607 analysis · 827 spy_vix_daily_full  (inputs dated 2026-08-15 19:03 … 2026-09-16 11:32)
run         2026-09-16 23:11:29 · git 2d72047 (main, working tree dirty) · exit 0 · 254.5s
command     python -m scripts.backtest_study.f3_structure.ladder_overlay
excerpt     matched

```
  >= 8 shared dates required; fewer means E3 is NOT EVALUABLE and the cell
```


## era v4 · inputs 271c4b5 · sha 6d8dfc6 — recorded 2026-09-19
<!-- key era=v4 sha=6d8dfc6 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-19 17:08:08 · git 6d8dfc6 (main, working tree dirty) · exit 0 · 354.5s
command     python -m scripts.backtest_study.f3_structure.ladder_overlay
excerpt     matched

```
  >= 8 shared dates required; fewer means E3 is NOT EVALUABLE and the cell
```


## era v4 · inputs 271c4b5 · sha 8e9b6a7 — recorded 2026-09-20
<!-- key era=v4 sha=8e9b6a7 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-19 23:44:37 · git 8e9b6a7 (main, working tree clean) · exit 0 · 347.1s
command     python -m scripts.backtest_study.f3_structure.ladder_overlay
excerpt     matched

```
  >= 8 shared dates required; fewer means E3 is NOT EVALUABLE and the cell
```


## era v4 · inputs 7373cdb · sha de5a6f3 — recorded 2026-09-28
<!-- key era=v4 sha=de5a6f3 inputs=7373cdb -->

population  1,012 results · 2,029 proxy · 3,346 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-27 15:57 … 2026-09-28 12:45)
run         2026-09-28 13:27:56 · git de5a6f3 (main, working tree dirty) · exit 0 · 2627.5s
command     python -m scripts.backtest_study.f3_structure.ladder_overlay
excerpt     verdict

```
VERDICTS
  L-BASE          NULL
  L-F4            NULL
  L-T0            NULL
  L-GAP           NULL
  L-RUN           NULL
  L-T0-TEF        NULL
  L-GAP-TEF       NULL
  L-RUN-TEF       NULL
  N-CORE          NULL
  N-ROLL          NULL
  CANDIDATE is not a ship. Nothing ships from a research-tier study, and a
  RE-WRAP or BREACH-DOMINATED cell closes its own thread for these dates.
per-row per-cell results: 2837 rows -> backtests/study_output/ladder_overlay-rows.csv
```


## era v4 · inputs e0297c0 · sha 45455fa — recorded 2026-10-20
<!-- key era=v4 sha=45455fa inputs=e0297c0 -->

population  1,093 results · 2,131 proxy · 3,534 analysis  (inputs dated 2026-10-20 05:13)
run         2026-10-20 06:47:51 · git 45455fa (claude/awesome-cori-bhcchi, working tree clean) · exit 0 · 1213.4s
command     python -m scripts.backtest_study.f3_structure.ladder_overlay
missing     backtests/mech_regime/spy_vix_daily_full.csv
excerpt     verdict

```
VERDICTS
  L-BASE          NULL
  L-F4            AWAITING SCRAPE
  L-T0            AWAITING SCRAPE
  L-GAP           AWAITING SCRAPE
  L-RUN           AWAITING SCRAPE
  L-T0-TEF        AWAITING SCRAPE
  L-GAP-TEF       AWAITING SCRAPE
  L-RUN-TEF       AWAITING SCRAPE
  N-CORE          AWAITING SCRAPE
  N-ROLL          AWAITING SCRAPE
  CANDIDATE is not a ship. Nothing ships from a research-tier study, and a
  RE-WRAP or BREACH-DOMINATED cell closes its own thread for these dates.
per-row per-cell results: 1789 rows -> backtests/study_output/ladder_overlay-rows.csv
```


## era v4 · inputs 61bda3a · sha a360724 — recorded 2026-10-26
<!-- key era=v4 sha=a360724 inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 21:33:12 · git a360724 (main, working tree dirty) · exit 0 · 2219.4s
command     python -m scripts.backtest_study.f3_structure.ladder_overlay
excerpt     verdict

```
VERDICTS
  L-BASE          NULL
  L-F4            NULL
  L-T0            NULL
  L-GAP           NULL
  L-RUN           NULL
  L-T0-TEF        NULL
  L-GAP-TEF       NULL
  L-RUN-TEF       NULL
  N-CORE          NULL
  N-ROLL          NULL
  CANDIDATE is not a ship. Nothing ships from a research-tier study, and a
  RE-WRAP or BREACH-DOMINATED cell closes its own thread for these dates.
per-row per-cell results: 2700 rows -> backtests/study_output/ladder_overlay-rows.csv
```


## era v4 · inputs e7318a6 · sha f04686e — recorded 2026-11-27
<!-- key era=v4 sha=f04686e inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:49:22 · git f04686e (main, working tree clean) · exit 0 · 2824.1s
command     python -m scripts.backtest_study.f3_structure.ladder_overlay
excerpt     verdict

```
VERDICTS
  L-BASE          NULL
  L-F4            NULL
  L-T0            NULL
  L-GAP           NULL
  L-RUN           NULL
  L-T0-TEF        NULL
  L-GAP-TEF       NULL
  L-RUN-TEF       NULL
  N-CORE          NULL
  N-ROLL          NULL
  CANDIDATE is not a ship. Nothing ships from a research-tier study, and a
  RE-WRAP or BREACH-DOMINATED cell closes its own thread for these dates.
per-row per-cell results: 2886 rows -> backtests/study_output/ladder_overlay-rows.csv
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 22:32:02 · git e8626ed (main, working tree clean) · exit 0 · 2128.7s
command     python -m scripts.backtest_study.f3_structure.ladder_overlay
excerpt     verdict

```
VERDICTS
  L-BASE          NULL
  L-F4            NULL
  L-T0            NULL
  L-GAP           NULL
  L-RUN           NULL
  L-T0-TEF        NULL
  L-GAP-TEF       NULL
  L-RUN-TEF       NULL
  N-CORE          NULL
  N-ROLL          NULL
  CANDIDATE is not a ship. Nothing ships from a research-tier study, and a
  RE-WRAP or BREACH-DOMINATED cell closes its own thread for these dates.
per-row per-cell results: 2947 rows -> backtests/study_output/ladder_overlay-rows.csv
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:27:46 · git 79e087e (main, working tree clean) · exit 0 · 2296.5s
command     python -m scripts.backtest_study.f3_structure.ladder_overlay
excerpt     verdict

```
VERDICTS
  L-BASE          NULL
  L-F4            NULL
  L-T0            NULL
  L-GAP           NULL
  L-RUN           NULL
  L-T0-TEF        NULL
  L-GAP-TEF       NULL
  L-RUN-TEF       NULL
  N-CORE          NULL
  N-ROLL          NULL
  CANDIDATE is not a ship. Nothing ships from a research-tier study, and a
  RE-WRAP or BREACH-DOMINATED cell closes its own thread for these dates.
per-row per-cell results: 2948 rows -> backtests/study_output/ladder_overlay-rows.csv
```

