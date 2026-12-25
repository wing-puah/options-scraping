# exit_mechanism_study-credit — per-era record

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../README.md) for why this folder exists.


## era v4 · inputs 46cc19b · sha c841a01 — recorded 2026-08-24
<!-- key era=v4 sha=c841a01 inputs=46cc19b -->

population  280 results · 627 proxy · 1,146 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-24 17:09 … 2026-08-24 18:08)
run         2026-08-24 18:20:55 · git c841a01 (main, working tree dirty) · exit 0 · 1.2s
command     python -m scripts.backtest_study.f2_management.exit_mechanism_study --side credit
excerpt     tail

```
    per-month Δ vs prod: 2024-02:-326  2024-03:-651  2024-04:-471  2024-07:-408  2024-10:-907  2024-11:+937  2025-06:-87  2025-08:-1143
    biggest movers (17 rows changed):
         -1143  2025-08-14 ETHA  bull_put_spread    profit_target($+1436 d37) → underlying_stop($+292 d3)
          -800  2024-10-07 TSLA  bull_put_spread    profit_target($+376 d13) → underlying_stop($-424 d12)
          -758  2024-03-15 SMH   bull_put_spread    profit_target($+290 d36) → underlying_stop($-467 d25)
          +621  2024-03-14 BITO  bull_put_spread    expired($-846 d46) → underlying_stop($-225 d3)
          +857  2024-03-25 IWM   bear_put_spread    expired($-933 d24) → underlying_stop($-76 d1)
          +937  2024-11-21 TSLA  bull_put_spread    dollar_stop($-1363 d77) → underlying_stop($-425 d69)
```


## era v4 · inputs 44c76b5 · sha 25f3e27 — recorded 2026-08-27
<!-- key era=v4 sha=25f3e27 inputs=44c76b5 -->

population  485 results · 1,111 proxy · 1,893 analysis · 813 spy_vix_daily_full  (inputs dated 2026-08-27 11:31 … 2026-08-27 20:34)
run         2026-08-27 20:44:40 · git 25f3e27 (main, working tree dirty) · exit 0 · 1.3s
command     python -m scripts.backtest_study.f2_management.exit_mechanism_study --side credit
excerpt     tail

```
    per-month Δ vs prod: 2024-02:-326  2024-03:-651  2024-04:-471  2024-06:-374  2024-07:-253  2024-08:-1272  2024-09:+578  2024-10:-560  2024-11:+93…
    biggest movers (36 rows changed):
         -1143  2025-08-14 ETHA  bull_put_spread    profit_target($+1436 d37) → underlying_stop($+292 d3)
          -875  2024-08-15 TLT   iron_condor        profit_target($+784 d43) → underlying_stop($-91 d18)
          -800  2024-10-07 TSLA  bull_put_spread    profit_target($+376 d13) → underlying_stop($-424 d12)
          +857  2024-03-25 IWM   bear_put_spread    expired($-933 d24) → underlying_stop($-76 d1)
          +937  2024-11-21 TSLA  bull_put_spread    dollar_stop($-1363 d77) → underlying_stop($-425 d69)
         +3948  2025-03-06 TSLA  short_put          dollar_stop($-3125 d2) → underlying_stop($+822 d1)
```


## era v4 · inputs 1b1ba3c · sha e59356f — recorded 2026-09-04
<!-- key era=v4 sha=e59356f inputs=1b1ba3c -->

population  535 results · 1,303 proxy · 2,212 analysis · 819 spy_vix_daily_full  (inputs dated 2026-09-04 11:10 … 2026-09-04 20:31)
run         2026-09-04 20:38:50 · git e59356f (main, working tree dirty) · exit 0 · 1.2s
command     python -m scripts.backtest_study.f2_management.exit_mechanism_study --side credit
excerpt     tail

```
    per-month Δ vs prod: 2024-02:-326  2024-03:-651  2024-04:-471  2024-06:-374  2024-07:-253  2024-08:-1272  2024-09:+578  2024-10:-560  2024-11:+93…
    biggest movers (42 rows changed):
         -1143  2025-08-14 ETHA  bull_put_spread    profit_target($+1436 d37) → underlying_stop($+292 d3)
          -875  2024-08-15 TLT   iron_condor        profit_target($+784 d43) → underlying_stop($-91 d18)
          -800  2024-10-07 TSLA  bull_put_spread    profit_target($+376 d13) → underlying_stop($-424 d12)
          +857  2024-03-25 IWM   bear_put_spread    expired($-933 d24) → underlying_stop($-76 d1)
          +937  2024-11-21 TSLA  bull_put_spread    dollar_stop($-1363 d77) → underlying_stop($-425 d69)
         +3948  2025-03-06 TSLA  short_put          dollar_stop($-3125 d2) → underlying_stop($+822 d1)
```


## era v4 · inputs 271c4b5 · sha 8e9b6a7 — recorded 2026-09-20
<!-- key era=v4 sha=8e9b6a7 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-19 23:32:49 · git 8e9b6a7 (main, working tree clean) · exit 0 · 2.1s
command     python -m scripts.backtest_study.f2_management.exit_mechanism_study --side credit
excerpt     tail

```
    per-month Δ vs prod: 2024-02:-326  2024-03:-651  2024-04:-471  2024-06:-374  2024-07:-1157  2024-08:-1877  2024-09:+578  2024-10:-560  2024-11:+9…
    biggest movers (50 rows changed):
         -1143  2025-08-14 ETHA  bull_put_spread    profit_target($+1436 d37) → underlying_stop($+292 d3)
          -904  2024-07-22 TSLA  bull_put_spread    profit_target($+356 d63) → underlying_stop($-548 d9)
          -884  2025-03-24 TSLA  bull_put_spread    profit_target($+379 d24) → underlying_stop($-505 d9)
          +857  2024-03-25 IWM   bear_put_spread    expired($-933 d24) → underlying_stop($-76 d1)
          +937  2024-11-21 TSLA  bull_put_spread    dollar_stop($-1363 d77) → underlying_stop($-425 d69)
         +3948  2025-03-06 TSLA  short_put          dollar_stop($-3125 d2) → underlying_stop($+822 d1)
```


## era v4 · inputs 7373cdb · sha de5a6f3 — recorded 2026-09-28
<!-- key era=v4 sha=de5a6f3 inputs=7373cdb -->

population  1,012 results · 2,029 proxy · 3,346 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-27 15:57 … 2026-09-28 12:45)
run         2026-09-28 12:58:41 · git de5a6f3 (main, working tree dirty) · exit 0 · 1.9s
command     python -m scripts.backtest_study.f2_management.exit_mechanism_study --side credit
excerpt     tail

```
    per-month Δ vs prod: 2024-02:-318  2024-03:-1780  2024-04:-2782  2024-06:-832  2024-07:-2602  2024-08:-1001  2024-09:+594  2024-10:-210  2024-11:…
    biggest movers (114 rows changed):
         -9560  2025-08-01 UNH   short_put          expired($+9560 d35) → underlying_stop($+0 d1)
         -2735  2024-04-24 HUM   short_put          profit_target($+2763 d14) → underlying_stop($+28 d1)
         -2663  2026-07-10 MU    bull_put_spread    profit_target($+1781 d9) → underlying_stop($-882 d4)
         +1160  2026-02-13 MU    bull_put_spread    dollar_stop($-1170 d31) → underlying_stop($-10 d2)
         +1222  2026-07-13 META  bull_put_spread    dollar_stop($-1834 d13) → underlying_stop($-612 d8)
         +2062  2025-03-06 TSLA  short_put          dollar_stop($-1337 d2) → underlying_stop($+725 d1)
```


## era v4 · inputs 61bda3a · sha 3dae88d — recorded 2026-10-26
<!-- key era=v4 sha=3dae88d inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 19:37:25 · git 3dae88d (main, working tree dirty) · exit 0 · 4.8s
command     python -m scripts.backtest_study.f2_management.exit_mechanism_study --side credit
excerpt     tail

```
    per-month Δ vs prod: 2024-02:+328  2024-03:-2177  2024-04:-6694  2024-06:-378  2024-07:-2666  2024-08:-1017  2024-09:+594  2024-10:+555  2024-11:…
    biggest movers (115 rows changed):
         -9560  2025-08-01 UNH   short_put          expired($+9485 d35) → underlying_stop($-75 d1)
         -7390  2024-04-15 TSLA  short_put          profit_target($+7390 d59) → underlying_stop($+0 d1)
         -1888  2026-07-08 SMH   iron_condor        profit_target($+1432 d53) → underlying_stop($-455 d15)
         +1176  2024-02-15 SMCI  bull_put_spread    dollar_stop($-1235 d3) → underlying_stop($-59 d1)
         +1221  2026-07-13 META  bull_put_spread    dollar_stop($-1722 d13) → underlying_stop($-500 d8)
         +2062  2025-03-06 TSLA  short_put          dollar_stop($-2362 d2) → underlying_stop($-300 d1)
```


## era v4 · inputs e7318a6 · sha 49ea5c9 — recorded 2026-11-27
<!-- key era=v4 sha=49ea5c9 inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 13:47:37 · git 49ea5c9 (main, working tree clean) · exit 0 · 1.3s
command     python -m scripts.backtest_study.f2_management.exit_mechanism_study --side credit
excerpt     tail

```
    per-month Δ vs prod: 2024-02:+328  2024-03:-2177  2024-04:-6694  2024-06:-378  2024-07:-2666  2024-08:-1017  2024-09:+594  2024-10:+555  2024-11:…
    biggest movers (140 rows changed):
         -9560  2025-08-01 UNH   short_put          expired($+9485 d35) → underlying_stop($-75 d1)
         -7390  2024-04-15 TSLA  short_put          profit_target($+7390 d59) → underlying_stop($+0 d1)
         -1888  2026-07-08 SMH   iron_condor        profit_target($+1432 d53) → underlying_stop($-455 d15)
         +1221  2026-07-13 META  bull_put_spread    dollar_stop($-1722 d13) → underlying_stop($-500 d8)
         +1345  2026-10-12 META  bull_put_spread    dollar_stop($-2053 d8) → underlying_stop($-707 d5)
         +2062  2025-03-06 TSLA  short_put          dollar_stop($-2362 d2) → underlying_stop($-300 d1)
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 21:17:59 · git e8626ed (main, working tree clean) · exit 0 · 1.3s
command     python -m scripts.backtest_study.f2_management.exit_mechanism_study --side credit
excerpt     tail

```
    per-month Δ vs prod: 2024-02:+328  2024-03:-2177  2024-04:-6694  2024-06:-378  2024-07:-2666  2024-08:-1017  2024-09:+594  2024-10:+555  2024-11:…
    biggest movers (144 rows changed):
         -9560  2025-08-01 UNH   short_put          expired($+9485 d35) → underlying_stop($-75 d1)
         -7390  2024-04-15 TSLA  short_put          profit_target($+7390 d59) → underlying_stop($+0 d1)
         -1888  2026-07-08 SMH   iron_condor        profit_target($+1432 d53) → underlying_stop($-455 d15)
         +1221  2026-07-13 META  bull_put_spread    dollar_stop($-1722 d13) → underlying_stop($-500 d8)
         +1345  2026-10-12 META  bull_put_spread    dollar_stop($-2053 d8) → underlying_stop($-707 d5)
         +2062  2025-03-06 TSLA  short_put          dollar_stop($-2362 d2) → underlying_stop($-300 d1)
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:25:21 · git 79e087e (main, working tree clean) · exit 0 · 0.8s
command     python -m scripts.backtest_study.f2_management.exit_mechanism_study --side credit
excerpt     tail

```
    per-month Δ vs prod: 2024-02:+328  2024-03:-2177  2024-04:-6694  2024-06:-378  2024-07:-2666  2024-08:-1017  2024-09:+594  2024-10:+555  2024-11:…
    biggest movers (144 rows changed):
         -9560  2025-08-01 UNH   short_put          expired($+9485 d35) → underlying_stop($-75 d1)
         -7390  2024-04-15 TSLA  short_put          profit_target($+7390 d59) → underlying_stop($+0 d1)
         -1888  2026-07-08 SMH   iron_condor        profit_target($+1432 d53) → underlying_stop($-455 d15)
         +1221  2026-07-13 META  bull_put_spread    dollar_stop($-1722 d13) → underlying_stop($-500 d8)
         +1345  2026-10-12 META  bull_put_spread    dollar_stop($-2053 d8) → underlying_stop($-707 d5)
         +2062  2025-03-06 TSLA  short_put          dollar_stop($-2362 d2) → underlying_stop($-300 d1)
```

