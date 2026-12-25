# exit_from_text — per-era record

**Question.** Do the model's OWN stated invalidation level, trigger condition and horizon make better exits than the shipped mechanical profile — an underlying-close stop at the invalidation level (E1), entering only when the trigger was met (E2, a selection effect), and the emitted horizon as the time exit (E3)?

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../README.md) for why this folder exists.


## era v4 · inputs b995259 · sha 01dcb97 — recorded 2026-09-03
<!-- key era=v4 sha=01dcb97 inputs=b995259 -->

population  494 results · 1,144 proxy · 1,975 analysis · 817 spy_vix_daily_full  (inputs dated 2026-09-02 12:00 … 2026-09-02 14:53)
run         2026-09-03 11:41:32 · git 01dcb97 (main, working tree dirty) · exit 0 · 81.8s
command     python -m scripts.backtest_study.f2_management.exit_from_text
excerpt     verdict

```
VERDICT SUMMARY — every cell, every arm, regardless of outcome
  arm family cell                                  grid              verdict
  E1  ALL    ALL                                   buf0%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf0%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf0%/ne_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf1%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf1%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf1%/ne_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf2%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf2%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf2%/ne_strike   NOT A CRITERION (pooled): NULL
  E1  CROSS  bear_put_spread|BEAR_HE               buf0%/ne_strike   UNDERPOWERED
```


## era v4 · inputs 1b1ba3c · sha e59356f — recorded 2026-09-04
<!-- key era=v4 sha=e59356f inputs=1b1ba3c -->

population  535 results · 1,303 proxy · 2,212 analysis · 819 spy_vix_daily_full  (inputs dated 2026-09-04 11:10 … 2026-09-04 20:31)
run         2026-09-04 20:37:57 · git e59356f (main, working tree dirty) · exit 0 · 50.8s
command     python -m scripts.backtest_study.f2_management.exit_from_text
excerpt     verdict

```
VERDICT SUMMARY — every cell, every arm, regardless of outcome
  arm family cell                                  grid              verdict
  E1  ALL    ALL                                   buf0%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf0%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf0%/ne_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf1%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf1%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf1%/ne_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf2%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf2%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf2%/ne_strike   NOT A CRITERION (pooled): CONTRARY
  E1  CROSS  bear_put_spread|BEAR_HE               buf0%/ne_strike   UNDERPOWERED
```


## era v4 · inputs 1b1ba3c · sha b007f95 — recorded 2026-09-04
<!-- key era=v4 sha=b007f95 inputs=1b1ba3c -->

population  535 results · 1,303 proxy · 2,212 analysis · 819 spy_vix_daily_full  (inputs dated 2026-09-04 11:10 … 2026-09-04 20:31)
run         2026-09-04 22:27:02 · git b007f95 (main, working tree clean) · exit 0 · 86.7s
command     python -m scripts.backtest_study.f2_management.exit_from_text
excerpt     verdict

```
VERDICT SUMMARY — every cell, every arm, regardless of outcome
  arm family cell                                  grid              verdict
  E1  ALL    ALL                                   buf0%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf0%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf0%/ne_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf1%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf1%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf1%/ne_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf2%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf2%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf2%/ne_strike   NOT A CRITERION (pooled): CONTRARY
  E1  CROSS  bear_put_spread|BEAR_HE               buf0%/ne_strike   UNDERPOWERED
```


## era v4 · inputs 271c4b5 · sha 8e9b6a7 — recorded 2026-09-20
<!-- key era=v4 sha=8e9b6a7 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-19 23:31:08 · git 8e9b6a7 (main, working tree clean) · exit 0 · 98.4s
command     python -m scripts.backtest_study.f2_management.exit_from_text
excerpt     verdict

```
VERDICT SUMMARY — every cell, every arm, regardless of outcome
  arm family cell                                  grid              verdict
  E1  ALL    ALL                                   buf0%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf0%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf0%/ne_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf1%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf1%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf1%/ne_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf2%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf2%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf2%/ne_strike   NOT A CRITERION (pooled): CONTRARY
  E1  CROSS  bear_put_spread|BEAR_HE               buf0%/eq_strike   UNDERPOWERED
```


## era v4 · inputs 7373cdb · sha de5a6f3 — recorded 2026-09-28
<!-- key era=v4 sha=de5a6f3 inputs=7373cdb -->

population  1,012 results · 2,029 proxy · 3,346 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-27 15:57 … 2026-09-28 12:45)
run         2026-09-28 12:56:10 · git de5a6f3 (main, working tree dirty) · exit 0 · 148.8s
command     python -m scripts.backtest_study.f2_management.exit_from_text
excerpt     verdict  (40 of 367 block lines; 327 not quoted)
tally       UNDERPOWERED 302, CONTRARY 26, NULL 21, CANDIDATE 1  (350 of 367 lines carried a token)

```
VERDICT SUMMARY — every cell, every arm, regardless of outcome
  arm family cell                                  grid              verdict
  E1  ALL    ALL                                   buf0%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf0%/eq_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf0%/ne_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf1%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf1%/eq_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf1%/ne_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf2%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf2%/eq_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf2%/ne_strike   NOT A CRITERION (pooled): CONTRARY
  E1  CROSS  bear_put_spread|BEAR_HE               buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|BEAR_HE               buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|BEAR_HE               buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf0%/eq_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf0%/ne_strike   NULL
  E1  CROSS  bear_put_spread|LVOL                  buf1%/eq_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf1%/ne_strike   NULL
  E1  CROSS  bear_put_spread|LVOL                  buf2%/eq_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf2%/ne_strike   NULL
  E1  CROSS  bear_put_spread|PROD                  buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|PROD                  buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|PROD                  buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|RB_EVOL               buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|RB_EVOL               buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|RB_EVOL               buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|BEAR_HE              buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|BEAR_HE              buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|BEAR_HE              buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf0%/eq_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf0%/ne_strike   CONTRARY
  E1  CROSS  bull_call_spread|LVOL                 buf1%/eq_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf1%/ne_strike   CONTRARY
  E1  CROSS  bull_call_spread|LVOL                 buf2%/eq_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf2%/ne_strike   CONTRARY
  E1  CROSS  bull_call_spread|PROD                 buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|PROD                 buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|PROD                 buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|RB_EVOL              buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|RB_EVOL              buf1%/ne_strike   UNDERPOWERED
```


## era v4 · inputs 61bda3a · sha 3dae88d — recorded 2026-10-26
<!-- key era=v4 sha=3dae88d inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 19:29:25 · git 3dae88d (main, working tree dirty) · exit 0 · 470.2s
command     python -m scripts.backtest_study.f2_management.exit_from_text
excerpt     verdict  (40 of 374 block lines; 334 not quoted)
tally       UNDERPOWERED 304, NULL 32, CONTRARY 20, CANDIDATE 1  (357 of 374 lines carried a token)

```
VERDICT SUMMARY — every cell, every arm, regardless of outcome
  arm family cell                                  grid              verdict
  E1  ALL    ALL                                   buf0%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf0%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf0%/ne_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf1%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf1%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf1%/ne_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf2%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf2%/eq_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf2%/ne_strike   NOT A CRITERION (pooled): CONTRARY
  E1  CROSS  bear_put_spread|BEAR_HE               buf0%/ne_strike   NULL
  E1  CROSS  bear_put_spread|BEAR_HE               buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|BEAR_HE               buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf0%/eq_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf0%/ne_strike   NULL
  E1  CROSS  bear_put_spread|LVOL                  buf1%/eq_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf1%/ne_strike   NULL
  E1  CROSS  bear_put_spread|LVOL                  buf2%/eq_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf2%/ne_strike   NULL
  E1  CROSS  bear_put_spread|PROD                  buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|PROD                  buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|PROD                  buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|RB_EVOL               buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|RB_EVOL               buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|RB_EVOL               buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|BEAR_HE              buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|BEAR_HE              buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|BEAR_HE              buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf0%/eq_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf0%/ne_strike   CONTRARY
  E1  CROSS  bull_call_spread|LVOL                 buf1%/eq_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf1%/ne_strike   CONTRARY
  E1  CROSS  bull_call_spread|LVOL                 buf2%/eq_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf2%/ne_strike   NULL
  E1  CROSS  bull_call_spread|PROD                 buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|PROD                 buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|PROD                 buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|RB_EVOL              buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|RB_EVOL              buf1%/ne_strike   UNDERPOWERED
```


## era v4 · inputs 2f45ae6 · sha 436c8f7 — recorded 2026-11-26
<!-- key era=v4 sha=436c8f7 inputs=2f45ae6 -->

population  1,214 results · 2,286 proxy · 3,826 analysis · 878 spy_vix_daily_full · 703 BaselineDaily  (inputs dated 2026-11-26 11:38 … 2026-11-26 14:01)
run         2026-11-26 15:16:22 · git 436c8f7 (main, working tree clean) · exit 0 · 86.7s
command     python -m scripts.backtest_study.f2_management.exit_from_text
excerpt     verdict  (40 of 374 block lines; 334 not quoted)
tally       UNDERPOWERED 302, NULL 36, CONTRARY 14, CANDIDATE 1  (353 of 374 lines carried a token)

```
VERDICT SUMMARY — every cell, every arm, regardless of outcome
  arm family cell                                  grid              verdict
  E1  ALL    ALL                                   buf0%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf0%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf0%/ne_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf1%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf1%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf1%/ne_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf2%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf2%/eq_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf2%/ne_strike   NOT A CRITERION (pooled): NULL
  E1  CROSS  bear_put_spread|BEAR_HE               buf0%/ne_strike   NULL
  E1  CROSS  bear_put_spread|BEAR_HE               buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|BEAR_HE               buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf0%/eq_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf0%/ne_strike   NULL
  E1  CROSS  bear_put_spread|LVOL                  buf1%/eq_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf1%/ne_strike   NULL
  E1  CROSS  bear_put_spread|LVOL                  buf2%/eq_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf2%/ne_strike   NULL
  E1  CROSS  bear_put_spread|PROD                  buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|PROD                  buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|PROD                  buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|RB_EVOL               buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|RB_EVOL               buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|RB_EVOL               buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|BEAR_HE              buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|BEAR_HE              buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|BEAR_HE              buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf0%/eq_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf0%/ne_strike   NULL
  E1  CROSS  bull_call_spread|LVOL                 buf1%/eq_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf1%/ne_strike   NULL
  E1  CROSS  bull_call_spread|LVOL                 buf2%/eq_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf2%/ne_strike   NULL
  E1  CROSS  bull_call_spread|PROD                 buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|PROD                 buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|PROD                 buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|RB_EVOL              buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|RB_EVOL              buf1%/ne_strike   UNDERPOWERED
```


## era v4 · inputs e7318a6 · sha f04686e — recorded 2026-11-27
<!-- key era=v4 sha=f04686e inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:25:28 · git f04686e (main, working tree clean) · exit 0 · 89.3s
command     python -m scripts.backtest_study.f2_management.exit_from_text
excerpt     verdict  (40 of 374 block lines; 334 not quoted)
tally       UNDERPOWERED 302, NULL 42, CONTRARY 12, CANDIDATE 1  (357 of 374 lines carried a token)

```
VERDICT SUMMARY — every cell, every arm, regardless of outcome
  arm family cell                                  grid              verdict
  E1  ALL    ALL                                   buf0%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf0%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf0%/ne_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf1%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf1%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf1%/ne_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf2%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf2%/eq_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf2%/ne_strike   NOT A CRITERION (pooled): NULL
  E1  CROSS  bear_put_spread|BEAR_HE               buf0%/ne_strike   NULL
  E1  CROSS  bear_put_spread|BEAR_HE               buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|BEAR_HE               buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf0%/eq_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf0%/ne_strike   NULL
  E1  CROSS  bear_put_spread|LVOL                  buf1%/eq_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf1%/ne_strike   NULL
  E1  CROSS  bear_put_spread|LVOL                  buf2%/eq_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf2%/ne_strike   NULL
  E1  CROSS  bear_put_spread|PROD                  buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|PROD                  buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|PROD                  buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|RB_EVOL               buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|RB_EVOL               buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|RB_EVOL               buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|BEAR_HE              buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|BEAR_HE              buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|BEAR_HE              buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf0%/eq_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf0%/ne_strike   NULL
  E1  CROSS  bull_call_spread|LVOL                 buf1%/eq_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf1%/ne_strike   NULL
  E1  CROSS  bull_call_spread|LVOL                 buf2%/eq_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf2%/ne_strike   NULL
  E1  CROSS  bull_call_spread|PROD                 buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|PROD                 buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|PROD                 buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|RB_EVOL              buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|RB_EVOL              buf1%/ne_strike   UNDERPOWERED
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 21:14:56 · git e8626ed (main, working tree clean) · exit 0 · 155.7s
command     python -m scripts.backtest_study.f2_management.exit_from_text
excerpt     verdict  (40 of 374 block lines; 334 not quoted)
tally       UNDERPOWERED 302, NULL 42, CONTRARY 12, CANDIDATE 1  (357 of 374 lines carried a token)

```
VERDICT SUMMARY — every cell, every arm, regardless of outcome
  arm family cell                                  grid              verdict
  E1  ALL    ALL                                   buf0%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf0%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf0%/ne_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf1%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf1%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf1%/ne_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf2%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf2%/eq_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf2%/ne_strike   NOT A CRITERION (pooled): NULL
  E1  CROSS  bear_put_spread|BEAR_HE               buf0%/ne_strike   NULL
  E1  CROSS  bear_put_spread|BEAR_HE               buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|BEAR_HE               buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf0%/eq_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf0%/ne_strike   NULL
  E1  CROSS  bear_put_spread|LVOL                  buf1%/eq_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf1%/ne_strike   NULL
  E1  CROSS  bear_put_spread|LVOL                  buf2%/eq_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf2%/ne_strike   NULL
  E1  CROSS  bear_put_spread|PROD                  buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|PROD                  buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|PROD                  buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|RB_EVOL               buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|RB_EVOL               buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|RB_EVOL               buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|BEAR_HE              buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|BEAR_HE              buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|BEAR_HE              buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf0%/eq_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf0%/ne_strike   NULL
  E1  CROSS  bull_call_spread|LVOL                 buf1%/eq_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf1%/ne_strike   NULL
  E1  CROSS  bull_call_spread|LVOL                 buf2%/eq_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf2%/ne_strike   NULL
  E1  CROSS  bull_call_spread|PROD                 buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|PROD                 buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|PROD                 buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|RB_EVOL              buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|RB_EVOL              buf1%/ne_strike   UNDERPOWERED
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:23:25 · git 79e087e (main, working tree clean) · exit 0 · 92.4s
command     python -m scripts.backtest_study.f2_management.exit_from_text
excerpt     verdict  (40 of 374 block lines; 334 not quoted)
tally       UNDERPOWERED 302, NULL 42, CONTRARY 12, CANDIDATE 1  (357 of 374 lines carried a token)

```
VERDICT SUMMARY — every cell, every arm, regardless of outcome
  arm family cell                                  grid              verdict
  E1  ALL    ALL                                   buf0%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf0%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf0%/ne_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf1%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf1%/eq_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf1%/ne_strike   NOT A CRITERION (pooled): NULL
  E1  ALL    ALL                                   buf2%/breakeven   UNDERPOWERED
  E1  ALL    ALL                                   buf2%/eq_strike   NOT A CRITERION (pooled): CONTRARY
  E1  ALL    ALL                                   buf2%/ne_strike   NOT A CRITERION (pooled): NULL
  E1  CROSS  bear_put_spread|BEAR_HE               buf0%/ne_strike   NULL
  E1  CROSS  bear_put_spread|BEAR_HE               buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|BEAR_HE               buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf0%/eq_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf0%/ne_strike   NULL
  E1  CROSS  bear_put_spread|LVOL                  buf1%/eq_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf1%/ne_strike   NULL
  E1  CROSS  bear_put_spread|LVOL                  buf2%/eq_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|LVOL                  buf2%/ne_strike   NULL
  E1  CROSS  bear_put_spread|PROD                  buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|PROD                  buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|PROD                  buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|RB_EVOL               buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|RB_EVOL               buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bear_put_spread|RB_EVOL               buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|BEAR_HE              buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|BEAR_HE              buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|BEAR_HE              buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf0%/eq_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf0%/ne_strike   NULL
  E1  CROSS  bull_call_spread|LVOL                 buf1%/eq_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf1%/ne_strike   NULL
  E1  CROSS  bull_call_spread|LVOL                 buf2%/eq_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|LVOL                 buf2%/ne_strike   NULL
  E1  CROSS  bull_call_spread|PROD                 buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|PROD                 buf1%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|PROD                 buf2%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|RB_EVOL              buf0%/ne_strike   UNDERPOWERED
  E1  CROSS  bull_call_spread|RB_EVOL              buf1%/ne_strike   UNDERPOWERED
```

