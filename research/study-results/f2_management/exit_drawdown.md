# exit_drawdown — per-era record

**Question.** Does any exit rule — chosen WITHOUT look-ahead, on TRAIN dates only — reduce the ACCOUNT-LEVEL mark-to-market drawdown of the deployed account_sim book without giving back its edge? Five arms: W (walk-forward selection over the shipped pt x sl x tef grid, the honesty baseline), U (an underlying ATR stop with ATR14 FROZEN at entry), O (a flow-unwind exit off the entry long leg's own Open Int path, read LAGGED one session, plus one volume-climax variant), P (partial scale-out, exact), and D (a SECONDARY drawdown THROTTLE on sizing, which can never ship from an f2 study).

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../README.md) for why this folder exists.


## era v4 · inputs 76cc867 · sha e19d3b4 — recorded 2026-09-05
<!-- key era=v4 sha=e19d3b4 inputs=76cc867 -->

population  535 results · 1,303 proxy · 2,212 analysis · 820 spy_vix_daily_full  (inputs dated 2026-09-04 23:34 … 2026-09-05 09:48)
run         2026-09-05 12:53:26 · git e19d3b4 (main, working tree dirty) · exit 0 · 7.0s
command     python -m scripts.backtest_study.f2_management.exit_drawdown
excerpt     verdict

```
VERDICT SUMMARY
  ARM W/wf         UNDERPOWERED
  ARM W/prod       UNDERPOWERED
  ARM U/a          UNDERPOWERED
  ARM U/b          UNDERPOWERED
  ARM O/oi         UNDERPOWERED
  ARM O/vol        UNDERPOWERED
  ARM P/half       UNDERPOWERED
  ARM D/throttle   SECONDARY-UNDERPOWERED
  ARM W arm-level token: UNDERPOWERED
  PROD-ROBUST is NOT claimed — too few dates to say whether PROD survived.
  tally: {'UNDERPOWERED': 7, 'SECONDARY-UNDERPOWERED': 1}
```


## era v3 · inputs e400b13 · sha e19d3b4 — recorded 2026-09-05
<!-- key era=v3 sha=e19d3b4 inputs=e400b13 -->

population  406 results · 796 proxy · 1,607 analysis · 820 spy_vix_daily_full  (inputs dated 2026-08-15 19:03 … 2026-09-05 09:48)
run         2026-09-05 12:53:48 · git e19d3b4 (main, working tree dirty) · exit 0 · 3.5s
command     python -m scripts.backtest_study.f2_management.exit_drawdown
excerpt     verdict

```
VERDICT SUMMARY
  ARM W/wf         UNDERPOWERED   (no OOS dates)
  ARM W/prod       UNDERPOWERED   (no OOS dates)
  ARM U/a          UNDERPOWERED   (no OOS dates)
  ARM U/b          UNDERPOWERED   (no OOS dates)
  ARM O/oi         UNDERPOWERED   (no OOS dates)
  ARM O/vol        UNDERPOWERED   (no OOS dates)
  ARM P/half       UNDERPOWERED   (no OOS dates)
  ARM D/throttle   SECONDARY-UNDERPOWERED   (no OOS dates)
```

## era v4 · inputs 76cc867 · sha efd9b76 — recorded 2026-09-05
<!-- key era=v4 sha=efd9b76 inputs=76cc867 -->

population  535 results · 1,303 proxy · 2,212 analysis · 820 spy_vix_daily_full  (inputs dated 2026-09-04 23:34 … 2026-09-05 09:48)
run         2026-09-05 16:18:31 · git efd9b76 (main, working tree dirty) · exit 0 · 17.4s
command     python -m scripts.backtest_study.f2_management.exit_drawdown
excerpt     verdict

```
VERDICT SUMMARY
  population: PRIMARY  (PRIMARY — the cut the verdicts are read from)
  ARM W/wf         UNDERPOWERED
  ARM W/prod       UNDERPOWERED
  ARM U/a          UNDERPOWERED
  ARM U/b          UNDERPOWERED
  ARM O/oi         UNDERPOWERED
  ARM O/vol        UNDERPOWERED
  ARM P/half       UNDERPOWERED
  ARM D/throttle   SECONDARY-UNDERPOWERED
  ARM W arm-level token: UNDERPOWERED
  PROD-ROBUST is NOT claimed — too few dates to say whether PROD survived.
```


## era v3 · inputs e400b13 · sha efd9b76 — recorded 2026-09-05
<!-- key era=v3 sha=efd9b76 inputs=e400b13 -->

population  406 results · 796 proxy · 1,607 analysis · 820 spy_vix_daily_full  (inputs dated 2026-08-15 19:03 … 2026-09-05 09:48)
run         2026-09-05 16:18:23 · git efd9b76 (main, working tree dirty) · exit 0 · 7.0s
command     python -m scripts.backtest_study.f2_management.exit_drawdown
excerpt     verdict

```
VERDICT SUMMARY
  population: PRIMARY  (PRIMARY — the cut the verdicts are read from)
  ARM W/wf         UNDERPOWERED   (no OOS dates)
  ARM W/prod       UNDERPOWERED   (no OOS dates)
  ARM U/a          UNDERPOWERED   (no OOS dates)
  ARM U/b          UNDERPOWERED   (no OOS dates)
  ARM O/oi         UNDERPOWERED   (no OOS dates)
  ARM O/vol        UNDERPOWERED   (no OOS dates)
  ARM P/half       UNDERPOWERED   (no OOS dates)
  ARM D/throttle   SECONDARY-UNDERPOWERED   (no OOS dates)
  ARM W arm-level token: UNDERPOWERED
  PROD-ROBUST is NOT claimed — too few dates to say whether PROD survived.
```


## era v4 · inputs 271c4b5 · sha 8e9b6a7 — recorded 2026-09-20
<!-- key era=v4 sha=8e9b6a7 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-19 23:30:46 · git 8e9b6a7 (main, working tree clean) · exit 0 · 21.9s
command     python -m scripts.backtest_study.f2_management.exit_drawdown
excerpt     verdict

```
VERDICT SUMMARY
  population: PRIMARY  (PRIMARY — the cut the verdicts are read from)
  ARM W/wf         UNDERPOWERED
  ARM W/prod       UNDERPOWERED
  ARM U/a          UNDERPOWERED
  ARM U/b          UNDERPOWERED
  ARM O/oi         UNDERPOWERED
  ARM O/vol        UNDERPOWERED
  ARM P/half       UNDERPOWERED
  ARM D/throttle   SECONDARY-UNDERPOWERED
  ARM W arm-level token: UNDERPOWERED
  PROD-ROBUST is NOT claimed — too few dates to say whether PROD survived.
```


## era v4 · inputs 7373cdb · sha de5a6f3 — recorded 2026-09-28
<!-- key era=v4 sha=de5a6f3 inputs=7373cdb -->

population  1,012 results · 2,029 proxy · 3,346 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-27 15:57 … 2026-09-28 12:45)
run         2026-09-28 12:55:23 · git de5a6f3 (main, working tree dirty) · exit 0 · 46.7s
command     python -m scripts.backtest_study.f2_management.exit_drawdown
excerpt     verdict

```
VERDICT SUMMARY
  population: PRIMARY  (PRIMARY — the cut the verdicts are read from)
  ARM W/wf         UNDERPOWERED
  ARM W/prod       UNDERPOWERED
  ARM U/a          REACTIVE-AGAIN
  ARM U/b          REACTIVE-AGAIN
  ARM O/oi         UNDERPOWERED
  ARM O/vol        NULL
  ARM P/half       UNDERPOWERED
  ARM D/throttle   SECONDARY-NULL
  ARM W arm-level token: UNDERPOWERED
  PROD-ROBUST is NOT claimed — too few dates to say whether PROD survived.
  tally: {'UNDERPOWERED': 4, 'REACTIVE-AGAIN': 2, 'NULL': 1, 'SECONDARY-NULL': 1}
  THE SECONDARY ERA IS v3, AND IT CARRIES NO VERDICT. It is RUN and
  REPORTED separately —
    python -m scripts.backtest_study run exit_drawdown --era v3
  — and its report is archived as
  backtests/study_output/exit_drawdown-v3-<date>.txt. Its cells
  reach THIS run only through exit_drawdown-cells-v3.json, the
  clause 5 referent named above the cells; when that file is absent clause 5 is
  VACUOUS and says so. The two eras are NEVER pooled.
  cells recorded for the other era's clause 5: backtests/study_output/exit_drawdown-cells-v4.json
  Nothing ships from this research-tier study. A CANDIDATE queues an
  independent-window confirmation (the live 2026-08/09 dates, once priced);
  REACTIVE-AGAIN closes the thread for these dates; NULL is recorded as such;
  UNDERPOWERED publishes its census and is not re-run on these dates. Every
  ARM D token is prefixed SECONDARY- and none of them is an exit finding.
  Clause 5 is read ACROSS the two eras: each run records its own PRIMARY cells
  and reads the SECONDARY era's if that run has been recorded (the referent is
  named above the cells). Where it printed VACUOUS, the v3 cell did not corroborate —
  it was not asked — and any CANDIDATE carries that annotation into the write-up.
```


## era v4 · inputs 61bda3a · sha 3dae88d — recorded 2026-10-26
<!-- key era=v4 sha=3dae88d inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 19:21:21 · git 3dae88d (main, working tree dirty) · exit 0 · 477.8s
command     python -m scripts.backtest_study.f2_management.exit_drawdown
excerpt     verdict

```
VERDICT SUMMARY
  population: PRIMARY  (PRIMARY — the cut the verdicts are read from)
  ARM W/wf         NULL
  ARM W/prod       UNDERPOWERED
  ARM U/a          UNDERPOWERED
  ARM U/b          NULL
  ARM O/oi         UNDERPOWERED
  ARM O/vol        NULL
  ARM P/half       UNDERPOWERED
  ARM D/throttle   SECONDARY-NULL
  ARM W arm-level token: PROD-ROBUST
  No walk-forward-selected configuration beat PROD out of sample on these dates.
  That is the affirmative reading of a null here, and it is what the rest of the
  study is measured against. It ships nothing: it RETAINS the shipped profile.
  tally: {'NULL': 3, 'UNDERPOWERED': 4, 'SECONDARY-NULL': 1}
  THE SECONDARY ERA IS v3, AND IT CARRIES NO VERDICT. It is RUN and
  REPORTED separately —
    python -m scripts.backtest_study run exit_drawdown --era v3
  — and its report is archived as
  backtests/study_output/exit_drawdown-v3-<date>.txt. Its cells
  reach THIS run only through exit_drawdown-cells-v3.json, the
  clause 5 referent named above the cells; when that file is absent clause 5 is
  VACUOUS and says so. The two eras are NEVER pooled.
  cells recorded for the other era's clause 5: backtests/study_output/exit_drawdown-cells-v4.json
  Nothing ships from this research-tier study. A CANDIDATE queues an
  independent-window confirmation (the live 2026-08/09 dates, once priced);
  REACTIVE-AGAIN closes the thread for these dates; NULL is recorded as such;
  UNDERPOWERED publishes its census and is not re-run on these dates. Every
  ARM D token is prefixed SECONDARY- and none of them is an exit finding.
  Clause 5 is read ACROSS the two eras: each run records its own PRIMARY cells
  and reads the SECONDARY era's if that run has been recorded (the referent is
  named above the cells). Where it printed VACUOUS, the v3 cell did not corroborate —
  it was not asked — and any CANDIDATE carries that annotation into the write-up.
```


## era v4 · inputs 2f45ae6 · sha 436c8f7 — recorded 2026-11-26
<!-- key era=v4 sha=436c8f7 inputs=2f45ae6 -->

population  1,214 results · 2,286 proxy · 3,826 analysis · 878 spy_vix_daily_full · 703 BaselineDaily  (inputs dated 2026-11-26 11:38 … 2026-11-26 14:01)
run         2026-11-26 15:15:51 · git 436c8f7 (main, working tree clean) · exit 0 · 29.5s
command     python -m scripts.backtest_study.f2_management.exit_drawdown
excerpt     verdict

```
VERDICT SUMMARY
  population: PRIMARY  (PRIMARY — the cut the verdicts are read from)
  ARM W/wf         NULL
  ARM W/prod       UNDERPOWERED
  ARM U/a          UNDERPOWERED
  ARM U/b          NULL
  ARM O/oi         UNDERPOWERED
  ARM O/vol        NULL
  ARM P/half       UNDERPOWERED
  ARM D/throttle   SECONDARY-NULL
  ARM W arm-level token: PROD-ROBUST
  No walk-forward-selected configuration beat PROD out of sample on these dates.
  That is the affirmative reading of a null here, and it is what the rest of the
  study is measured against. It ships nothing: it RETAINS the shipped profile.
  tally: {'NULL': 3, 'UNDERPOWERED': 4, 'SECONDARY-NULL': 1}
  THE SECONDARY ERA IS v3, AND IT CARRIES NO VERDICT. It is RUN and
  REPORTED separately —
    python -m scripts.backtest_study run exit_drawdown --era v3
  — and its report is archived as
  backtests/study_output/exit_drawdown-v3-<date>.txt. Its cells
  reach THIS run only through exit_drawdown-cells-v3.json, the
  clause 5 referent named above the cells; when that file is absent clause 5 is
  VACUOUS and says so. The two eras are NEVER pooled.
  cells recorded for the other era's clause 5: backtests/study_output/exit_drawdown-cells-v4.json
  Nothing ships from this research-tier study. A CANDIDATE queues an
  independent-window confirmation (the live 2026-08/09 dates, once priced);
  REACTIVE-AGAIN closes the thread for these dates; NULL is recorded as such;
  UNDERPOWERED publishes its census and is not re-run on these dates. Every
  ARM D token is prefixed SECONDARY- and none of them is an exit finding.
  Clause 5 is read ACROSS the two eras: each run records its own PRIMARY cells
  and reads the SECONDARY era's if that run has been recorded (the referent is
  named above the cells). Where it printed VACUOUS, the v3 cell did not corroborate —
  it was not asked — and any CANDIDATE carries that annotation into the write-up.
```


## era v4 · inputs e7318a6 · sha f04686e — recorded 2026-11-27
<!-- key era=v4 sha=f04686e inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:24:56 · git f04686e (main, working tree clean) · exit 0 · 30.4s
command     python -m scripts.backtest_study.f2_management.exit_drawdown
excerpt     verdict

```
VERDICT SUMMARY
  population: PRIMARY  (PRIMARY — the cut the verdicts are read from)
  ARM W/wf         NULL
  ARM W/prod       UNDERPOWERED
  ARM U/a          UNDERPOWERED
  ARM U/b          NULL
  ARM O/oi         UNDERPOWERED
  ARM O/vol        NULL
  ARM P/half       UNDERPOWERED
  ARM D/throttle   SECONDARY-NULL
  ARM W arm-level token: PROD-ROBUST
  No walk-forward-selected configuration beat PROD out of sample on these dates.
  That is the affirmative reading of a null here, and it is what the rest of the
  study is measured against. It ships nothing: it RETAINS the shipped profile.
  tally: {'NULL': 3, 'UNDERPOWERED': 4, 'SECONDARY-NULL': 1}
  THE SECONDARY ERA IS v3, AND IT CARRIES NO VERDICT. It is RUN and
  REPORTED separately —
    python -m scripts.backtest_study run exit_drawdown --era v3
  — and its report is archived as
  backtests/study_output/exit_drawdown-v3-<date>.txt. Its cells
  reach THIS run only through exit_drawdown-cells-v3.json, the
  clause 5 referent named above the cells; when that file is absent clause 5 is
  VACUOUS and says so. The two eras are NEVER pooled.
  cells recorded for the other era's clause 5: backtests/study_output/exit_drawdown-cells-v4.json
  Nothing ships from this research-tier study. A CANDIDATE queues an
  independent-window confirmation (the live 2026-08/09 dates, once priced);
  REACTIVE-AGAIN closes the thread for these dates; NULL is recorded as such;
  UNDERPOWERED publishes its census and is not re-run on these dates. Every
  ARM D token is prefixed SECONDARY- and none of them is an exit finding.
  Clause 5 is read ACROSS the two eras: each run records its own PRIMARY cells
  and reads the SECONDARY era's if that run has been recorded (the referent is
  named above the cells). Where it printed VACUOUS, the v3 cell did not corroborate —
  it was not asked — and any CANDIDATE carries that annotation into the write-up.
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 21:13:57 · git e8626ed (main, working tree clean) · exit 0 · 54.7s
command     python -m scripts.backtest_study.f2_management.exit_drawdown
excerpt     verdict

```
VERDICT SUMMARY
  population: PRIMARY  (PRIMARY — the cut the verdicts are read from)
  ARM W/wf         NULL
  ARM W/prod       UNDERPOWERED
  ARM U/a          UNDERPOWERED
  ARM U/b          NULL
  ARM O/oi         UNDERPOWERED
  ARM O/vol        NULL
  ARM P/half       UNDERPOWERED
  ARM D/throttle   SECONDARY-NULL
  ARM W arm-level token: PROD-ROBUST
  No walk-forward-selected configuration beat PROD out of sample on these dates.
  That is the affirmative reading of a null here, and it is what the rest of the
  study is measured against. It ships nothing: it RETAINS the shipped profile.
  tally: {'NULL': 3, 'UNDERPOWERED': 4, 'SECONDARY-NULL': 1}
  THE SECONDARY ERA IS v3, AND IT CARRIES NO VERDICT. It is RUN and
  REPORTED separately —
    python -m scripts.backtest_study run exit_drawdown --era v3
  — and its report is archived as
  backtests/study_output/exit_drawdown-v3-<date>.txt. Its cells
  reach THIS run only through exit_drawdown-cells-v3.json, the
  clause 5 referent named above the cells; when that file is absent clause 5 is
  VACUOUS and says so. The two eras are NEVER pooled.
  cells recorded for the other era's clause 5: backtests/study_output/exit_drawdown-cells-v4.json
  Nothing ships from this research-tier study. A CANDIDATE queues an
  independent-window confirmation (the live 2026-08/09 dates, once priced);
  REACTIVE-AGAIN closes the thread for these dates; NULL is recorded as such;
  UNDERPOWERED publishes its census and is not re-run on these dates. Every
  ARM D token is prefixed SECONDARY- and none of them is an exit finding.
  Clause 5 is read ACROSS the two eras: each run records its own PRIMARY cells
  and reads the SECONDARY era's if that run has been recorded (the referent is
  named above the cells). Where it printed VACUOUS, the v3 cell did not corroborate —
  it was not asked — and any CANDIDATE carries that annotation into the write-up.
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:22:50 · git 79e087e (main, working tree clean) · exit 0 · 32.8s
command     python -m scripts.backtest_study.f2_management.exit_drawdown
excerpt     verdict

```
VERDICT SUMMARY
  population: PRIMARY  (PRIMARY — the cut the verdicts are read from)
  ARM W/wf         NULL
  ARM W/prod       UNDERPOWERED
  ARM U/a          UNDERPOWERED
  ARM U/b          NULL
  ARM O/oi         UNDERPOWERED
  ARM O/vol        NULL
  ARM P/half       UNDERPOWERED
  ARM D/throttle   SECONDARY-NULL
  ARM W arm-level token: PROD-ROBUST
  No walk-forward-selected configuration beat PROD out of sample on these dates.
  That is the affirmative reading of a null here, and it is what the rest of the
  study is measured against. It ships nothing: it RETAINS the shipped profile.
  tally: {'NULL': 3, 'UNDERPOWERED': 4, 'SECONDARY-NULL': 1}
  THE SECONDARY ERA IS v3, AND IT CARRIES NO VERDICT. It is RUN and
  REPORTED separately —
    python -m scripts.backtest_study run exit_drawdown --era v3
  — and its report is archived as
  backtests/study_output/exit_drawdown-v3-<date>.txt. Its cells
  reach THIS run only through exit_drawdown-cells-v3.json, the
  clause 5 referent named above the cells; when that file is absent clause 5 is
  VACUOUS and says so. The two eras are NEVER pooled.
  cells recorded for the other era's clause 5: backtests/study_output/exit_drawdown-cells-v4.json
  Nothing ships from this research-tier study. A CANDIDATE queues an
  independent-window confirmation (the live 2026-08/09 dates, once priced);
  REACTIVE-AGAIN closes the thread for these dates; NULL is recorded as such;
  UNDERPOWERED publishes its census and is not re-run on these dates. Every
  ARM D token is prefixed SECONDARY- and none of them is an exit finding.
  Clause 5 is read ACROSS the two eras: each run records its own PRIMARY cells
  and reads the SECONDARY era's if that run has been recorded (the referent is
  named above the cells). Where it printed VACUOUS, the v3 cell did not corroborate —
  it was not asked — and any CANDIDATE carries that annotation into the write-up.
```

