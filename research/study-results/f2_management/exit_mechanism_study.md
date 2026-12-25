# exit_mechanism_study — per-era record

**Question.** The original grid: replay stored daily marks under alternative exit rules, real-priced rows only.

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../README.md) for why this folder exists.


## era v3 — recorded 2026-08-15
<!-- key era=v3 sha=53b7167 -->

population  1,926 results · 4,533 proxy · 11,836 analysis · 805 spy_vix_daily_full  (inputs dated 2026-08-15 12:38 … 2026-08-15 19:03)
run         2026-08-15 23:45:53 · git 53b7167 (main, working tree dirty) · exit 0 · 2.1s
command     python -m scripts.backtest_study.f2_management.exit_mechanism_study --side debit
excerpt     tail

```
    per-month Δ vs prod: 2024-06:-1137  2024-07:-330  2024-08:+887  2024-12:-1005  2025-03:+427  2025-04:-1472  2025-05:+1802  2025-08:+60  2025-11:+…
    biggest movers (41 rows changed):
         -1230  2024-06-17 AAPL  bull_call_spread   time_exit($+273 d32) → stop_loss($-957 d36)
          -844  2024-12-19 MSTR  bull_call_spread   time_exit($+223 d33) → time_exit($-621 d37)
          -749  2025-04-21 XLE   bear_put_spread    time_exit($-532 d32) → dollar_stop($-1281 d36)
          +638  2024-08-22 NU    bear_put_spread    time_exit($-600 d45) → time_exit($+38 d51)
          +775  2024-08-12 META  bull_call_spread   time_exit($-821 d20) → time_exit($-46 d24)
         +1227  2025-05-15 COIN  bull_call_spread   time_exit($+220 d22) → profit_target($+1447 d24)
```

## era v4 · inputs dd4c8aa · sha d47e227 — recorded 2026-08-22
<!-- key era=v4 sha=d47e227 inputs=dd4c8aa -->

population  1,212 results · 2,967 proxy · 8,470 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-22 10:37 … 2026-08-22 18:08)
run         2026-08-22 18:10:38 · git d47e227 (main, working tree dirty) · exit 0 · 2.1s
command     python -m scripts.backtest_study.f2_management.exit_mechanism_study --side debit
excerpt     tail

```
    per-month Δ vs prod: 2024-01:+570  2024-02:-300  2024-03:-1493  2024-04:-680  2024-10:-90  2025-01:+356  2025-02:+1712  2025-05:-810  2025-06:-47…
    biggest movers (21 rows changed):
         -1292  2024-03-15 ADBE  bear_put_spread    time_exit($+548 d31) → time_exit($-744 d36)
         -1102  2024-04-11 AAPL  bear_put_spread    time_exit($+111 d15) → stop_loss($-991 d16)
          -675  2025-05-19 IBIT  bull_call_spread   time_exit($-321 d20) → stop_loss($-996 d22)
          +455  2025-08-14 QQQ   bull_call_spread   time_exit($+639 d33) → profit_target($+1095 d37)
          +570  2024-01-29 PDD   bear_put_spread    time_exit($+261 d25) → time_exit($+831 d28)
         +1712  2025-02-04 GLD   bull_call_spread   time_exit($-108 d24) → profit_target($+1603 d27)
```


## era v4 · inputs 46cc19b · sha c841a01 — recorded 2026-08-24
<!-- key era=v4 sha=c841a01 inputs=46cc19b -->

population  280 results · 627 proxy · 1,146 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-24 17:09 … 2026-08-24 18:08)
run         2026-08-24 18:20:53 · git c841a01 (main, working tree dirty) · exit 0 · 1.2s
command     python -m scripts.backtest_study.f2_management.exit_mechanism_study --side debit
excerpt     tail

```
    per-month Δ vs prod: 2024-01:+570  2024-02:-300  2024-03:-263  2024-04:-680  2024-10:-90  2025-01:+356  2025-02:+1712  2025-05:-810  2025-06:-474…
    biggest movers (22 rows changed):
         -1292  2024-03-15 ADBE  bear_put_spread    time_exit($+548 d31) → time_exit($-744 d36)
         -1102  2024-04-11 AAPL  bear_put_spread    time_exit($+111 d15) → stop_loss($-991 d16)
          -675  2025-05-19 IBIT  bull_call_spread   time_exit($-321 d20) → stop_loss($-996 d22)
          +570  2024-01-29 PDD   bear_put_spread    time_exit($+261 d25) → time_exit($+831 d28)
         +1230  2024-03-13 IWM   bear_put_spread    time_exit($-492 d19) → time_exit($+738 d22)
         +1712  2025-02-04 GLD   bull_call_spread   time_exit($-108 d24) → profit_target($+1603 d27)
```


## era v4 · inputs 44c76b5 · sha 25f3e27 — recorded 2026-08-27
<!-- key era=v4 sha=25f3e27 inputs=44c76b5 -->

population  485 results · 1,111 proxy · 1,893 analysis · 813 spy_vix_daily_full  (inputs dated 2026-08-27 11:31 … 2026-08-27 20:34)
run         2026-08-27 23:00:00 · git 25f3e27 (main, working tree dirty) · exit 0 · 5.1s
command     python -m scripts.backtest_study.f2_management.exit_mechanism_study --side debit
excerpt     tail

```
    per-month Δ vs prod: 2024-01:+570  2024-02:-300  2024-03:-263  2024-04:-680  2024-05:-688  2024-06:+453  2024-07:-45  2024-08:-751  2024-09:-1641…
    biggest movers (46 rows changed):
         -1292  2024-03-15 ADBE  bear_put_spread    time_exit($+548 d31) → time_exit($-744 d36)
         -1102  2024-04-11 AAPL  bear_put_spread    time_exit($+111 d15) → stop_loss($-991 d16)
          -770  2025-10-17 TSLA  bear_put_spread    time_exit($-402 d31) → dollar_stop($-1171 d34)
          +570  2024-01-29 PDD   bear_put_spread    time_exit($+261 d25) → time_exit($+831 d28)
         +1230  2024-03-13 IWM   bear_put_spread    time_exit($-492 d19) → time_exit($+738 d22)
         +1712  2025-02-04 GLD   bull_call_spread   time_exit($-108 d24) → profit_target($+1603 d27)
```


## era v4 · inputs 1b1ba3c · sha e59356f — recorded 2026-09-04
<!-- key era=v4 sha=e59356f inputs=1b1ba3c -->

population  535 results · 1,303 proxy · 2,212 analysis · 819 spy_vix_daily_full  (inputs dated 2026-09-04 11:10 … 2026-09-04 20:31)
run         2026-09-04 20:38:48 · git e59356f (main, working tree dirty) · exit 0 · 1.6s
command     python -m scripts.backtest_study.f2_management.exit_mechanism_study --side debit
excerpt     tail

```
    per-month Δ vs prod: 2024-01:+570  2024-02:-300  2024-03:-263  2024-04:-680  2024-05:-688  2024-06:+453  2024-07:-45  2024-08:-751  2024-09:-1641…
    biggest movers (52 rows changed):
         -1292  2024-03-15 ADBE  bear_put_spread    time_exit($+548 d31) → time_exit($-744 d36)
         -1184  2026-01-14 TSM   bear_put_spread    time_exit($+275 d15) → stop_loss($-909 d17)
         -1102  2024-04-11 AAPL  bear_put_spread    time_exit($+111 d15) → stop_loss($-991 d16)
          +570  2024-01-29 PDD   bear_put_spread    time_exit($+261 d25) → time_exit($+831 d28)
         +1230  2024-03-13 IWM   bear_put_spread    time_exit($-492 d19) → time_exit($+738 d22)
         +1712  2025-02-04 GLD   bull_call_spread   time_exit($-108 d24) → profit_target($+1603 d27)
```


## era v4 · inputs 271c4b5 · sha 8e9b6a7 — recorded 2026-09-20
<!-- key era=v4 sha=8e9b6a7 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-19 23:32:46 · git 8e9b6a7 (main, working tree clean) · exit 0 · 2.5s
command     python -m scripts.backtest_study.f2_management.exit_mechanism_study --side debit
excerpt     tail

```
    per-month Δ vs prod: 2024-01:+570  2024-02:-300  2024-03:-263  2024-04:-680  2024-05:-688  2024-06:+453  2024-07:-45  2024-08:-1120  2024-09:-534…
    biggest movers (60 rows changed):
         -1292  2024-03-15 ADBE  bear_put_spread    time_exit($+548 d31) → time_exit($-744 d36)
         -1184  2026-01-14 TSM   bear_put_spread    time_exit($+275 d15) → stop_loss($-909 d17)
         -1102  2024-04-11 AAPL  bear_put_spread    time_exit($+111 d15) → stop_loss($-991 d16)
          +570  2024-01-29 PDD   bear_put_spread    time_exit($+261 d25) → time_exit($+831 d28)
         +1230  2024-03-13 IWM   bear_put_spread    time_exit($-492 d19) → time_exit($+738 d22)
         +1712  2025-02-04 GLD   bull_call_spread   time_exit($-108 d24) → profit_target($+1603 d27)
```


## era v4 · inputs 7373cdb · sha de5a6f3 — recorded 2026-09-28
<!-- key era=v4 sha=de5a6f3 inputs=7373cdb -->

population  1,012 results · 2,029 proxy · 3,346 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-27 15:57 … 2026-09-28 12:45)
run         2026-09-28 12:58:39 · git de5a6f3 (main, working tree dirty) · exit 0 · 1.6s
command     python -m scripts.backtest_study.f2_management.exit_mechanism_study --side debit
excerpt     tail

```
    per-month Δ vs prod: 2024-01:-216  2024-02:+1514  2024-03:-3473  2024-04:+422  2024-05:-95  2024-06:+192  2024-08:-968  2024-09:-192  2024-10:-90…
    biggest movers (91 rows changed):
         -1651  2026-07-14 BE    bear_put_spread    time_exit($+166 d34) → dollar_stop($-1485 d38)
         -1330  2024-03-15 ADBE  bear_put_spread    time_exit($+586 d31) → time_exit($-744 d36)
         -1243  2024-03-14 IWM   bear_put_spread    time_exit($+412 d33) → time_exit($-831 d37)
         +1077  2024-02-13 CHTR  bear_put_spread    time_exit($-10 d34) → profit_target($+1066 d39)
         +1160  2025-09-23 UTHR  bull_call_spread   time_exit($-450 d31) → time_exit($+710 d35)
         +1324  2026-08-19 SMH   bear_put_spread    time_exit($-803 d15) → time_exit($+521 d18)
```


## era v4 · inputs 61bda3a · sha a360724 — recorded 2026-10-27
<!-- key era=v4 sha=a360724 inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-27 11:38:24 · git a360724 (main, working tree dirty) · exit 0 · 3.0s
command     python -m scripts.backtest_study.f2_management.exit_mechanism_study --side debit
excerpt     tail

```
    per-month Δ vs prod: 2024-01:-347  2024-02:+893  2024-03:+877  2024-04:+422  2024-05:-102  2024-06:-1262  2024-07:-833  2024-08:-730  2024-09:-27…
    biggest movers (110 rows changed):
         -1651  2026-07-14 BE    bear_put_spread    time_exit($+413 d34) → dollar_stop($-1238 d38)
         -1244  2024-03-14 IWM   bear_put_spread    time_exit($+513 d33) → time_exit($-731 d37)
         -1201  2026-01-14 TSM   bear_put_spread    time_exit($+376 d15) → stop_loss($-825 d17)
         +1160  2025-09-23 UTHR  bull_call_spread   time_exit($-390 d31) → time_exit($+770 d35)
         +1324  2026-08-19 SMH   bear_put_spread    time_exit($-808 d15) → time_exit($+516 d18)
         +2520  2026-08-13 SPCX  bull_call_spread   time_exit($-180 d33) → profit_target($+2340 d37)
```


## era v4 · inputs 2f45ae6 · sha 436c8f7 — recorded 2026-11-26
<!-- key era=v4 sha=436c8f7 inputs=2f45ae6 -->

population  1,214 results · 2,286 proxy · 3,826 analysis · 878 spy_vix_daily_full · 703 BaselineDaily  (inputs dated 2026-11-26 11:38 … 2026-11-26 14:01)
run         2026-11-26 15:45:26 · git 436c8f7 (main, working tree clean) · exit 0 · 1.3s
command     python -m scripts.backtest_study.f2_management.exit_mechanism_study --side debit
excerpt     tail

```
    per-month Δ vs prod: 2024-01:-347  2024-02:+893  2024-03:+877  2024-04:+422  2024-05:-102  2024-06:-1262  2024-07:-833  2024-08:-730  2024-09:-27…
    biggest movers (114 rows changed):
         -1651  2026-07-14 BE    bear_put_spread    time_exit($+413 d34) → dollar_stop($-1238 d38)
         -1244  2024-03-14 IWM   bear_put_spread    time_exit($+513 d33) → time_exit($-731 d37)
         -1201  2026-01-14 TSM   bear_put_spread    time_exit($+376 d15) → stop_loss($-825 d17)
         +1324  2026-08-19 SMH   bear_put_spread    time_exit($-808 d15) → time_exit($+516 d18)
         +1440  2026-09-10 SPY   bear_put_spread    time_exit($+168 d37) → profit_target($+1608 d40)
         +2520  2026-08-13 SPCX  bull_call_spread   time_exit($-180 d33) → profit_target($+2340 d37)
```


## era v4 · inputs e7318a6 · sha 49ea5c9 — recorded 2026-11-27
<!-- key era=v4 sha=49ea5c9 inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 13:47:35 · git 49ea5c9 (main, working tree clean) · exit 0 · 1.9s
command     python -m scripts.backtest_study.f2_management.exit_mechanism_study --side debit
excerpt     tail

```
    per-month Δ vs prod: 2024-01:-347  2024-02:+893  2024-03:+877  2024-04:+422  2024-05:-102  2024-06:-1262  2024-07:-833  2024-08:-730  2024-09:-27…
    biggest movers (115 rows changed):
         -1651  2026-07-14 BE    bear_put_spread    time_exit($+413 d34) → dollar_stop($-1238 d38)
         -1244  2024-03-14 IWM   bear_put_spread    time_exit($+513 d33) → time_exit($-731 d37)
         -1201  2026-01-14 TSM   bear_put_spread    time_exit($+376 d15) → stop_loss($-825 d17)
         +1324  2026-08-19 SMH   bear_put_spread    time_exit($-808 d15) → time_exit($+516 d18)
         +1440  2026-09-10 SPY   bear_put_spread    time_exit($+168 d37) → profit_target($+1608 d40)
         +2520  2026-08-13 SPCX  bull_call_spread   time_exit($-180 d33) → profit_target($+2340 d37)
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 21:17:58 · git e8626ed (main, working tree clean) · exit 0 · 1.5s
command     python -m scripts.backtest_study.f2_management.exit_mechanism_study --side debit
excerpt     tail

```
    per-month Δ vs prod: 2024-01:-347  2024-02:+893  2024-03:+877  2024-04:+422  2024-05:-102  2024-06:-1262  2024-07:-833  2024-08:-730  2024-09:-27…
    biggest movers (115 rows changed):
         -1651  2026-07-14 BE    bear_put_spread    time_exit($+413 d34) → dollar_stop($-1238 d38)
         -1244  2024-03-14 IWM   bear_put_spread    time_exit($+513 d33) → time_exit($-731 d37)
         -1201  2026-01-14 TSM   bear_put_spread    time_exit($+376 d15) → stop_loss($-825 d17)
         +1324  2026-08-19 SMH   bear_put_spread    time_exit($-808 d15) → time_exit($+516 d18)
         +1440  2026-09-10 SPY   bear_put_spread    time_exit($+168 d37) → profit_target($+1608 d40)
         +2520  2026-08-13 SPCX  bull_call_spread   time_exit($-180 d33) → profit_target($+2340 d37)
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:25:20 · git 79e087e (main, working tree clean) · exit 0 · 0.9s
command     python -m scripts.backtest_study.f2_management.exit_mechanism_study --side debit
excerpt     tail

```
    per-month Δ vs prod: 2024-01:-347  2024-02:+893  2024-03:+877  2024-04:+422  2024-05:-102  2024-06:-1262  2024-07:-833  2024-08:-730  2024-09:-27…
    biggest movers (115 rows changed):
         -1651  2026-07-14 BE    bear_put_spread    time_exit($+413 d34) → dollar_stop($-1238 d38)
         -1244  2024-03-14 IWM   bear_put_spread    time_exit($+513 d33) → time_exit($-731 d37)
         -1201  2026-01-14 TSM   bear_put_spread    time_exit($+376 d15) → stop_loss($-825 d17)
         +1324  2026-08-19 SMH   bear_put_spread    time_exit($-808 d15) → time_exit($+516 d18)
         +1440  2026-09-10 SPY   bear_put_spread    time_exit($+168 d37) → profit_target($+1608 d40)
         +2520  2026-08-13 SPCX  bull_call_spread   time_exit($-180 d33) → profit_target($+2340 d37)
```

