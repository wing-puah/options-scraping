# bear_rewrap — per-era record

**Question.** A bear SPREAD sells the lower put, giving away the vol expansion that makes a bear position pay. What if the short leg goes?

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../README.md) for why this folder exists.


## era v3 — recorded 2026-08-15
<!-- key era=v3 sha=53b7167 -->

population  1,926 results · 4,533 proxy · 11,836 analysis · 805 spy_vix_daily_full  (inputs dated 2026-08-15 12:38 … 2026-08-15 19:03)
run         2026-08-15 23:46:18 · git 53b7167 (main, working tree dirty) · exit 0 · 22.2s
command     python -m scripts.backtest_study.f3_structure.bear_rewrap
excerpt     matched

```
  P1 worst-decile: n= 21  meanR +0.262  CI [-0.273, +0.730]  $+9,450   -> not met
  P2 correlation with deployed sleeve: -0.089 over 84 shared dates   -> MET
  P1 worst-decile: n= 13  meanR +0.160  CI [-0.306, +0.527]  $+2,505   -> not met
  P2 correlation with deployed sleeve: -0.130 over 74 shared dates   -> MET
  P1 worst-decile: n= 10  meanR -0.188  CI [-0.746, +0.318]  $-2,458   -> not met
  P2 correlation with deployed sleeve: -0.070 over 65 shared dates   -> MET
```

## era v4 · inputs dd4c8aa · sha d47e227 — recorded 2026-08-22
<!-- key era=v4 sha=d47e227 inputs=dd4c8aa -->

population  1,212 results · 2,967 proxy · 8,470 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-22 10:37 … 2026-08-22 18:08)
run         2026-08-22 18:11:20 · git d47e227 (main, working tree dirty) · exit 0 · 16.7s
command     python -m scripts.backtest_study.f3_structure.bear_rewrap
excerpt     matched

```
  P1 worst-decile: n= 18  meanR -0.068  CI [-0.587, +0.449]  $+316   -> not met
  P2 correlation with deployed sleeve: -0.183 over 68 shared dates   -> MET
  P1 worst-decile: n= 13  meanR -0.178  CI [-0.548, +0.223]  $-2,692   -> not met
  P2 correlation with deployed sleeve: -0.192 over 52 shared dates   -> MET
  P1 worst-decile: n= 11  meanR +0.815  CI [+0.212, +1.371]  $+11,946   -> MET
  P2 correlation with deployed sleeve: -0.257 over 51 shared dates   -> MET
```


## era v4 · inputs 46cc19b · sha c841a01 — recorded 2026-08-24
<!-- key era=v4 sha=c841a01 inputs=46cc19b -->

population  280 results · 627 proxy · 1,146 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-24 17:09 … 2026-08-24 18:08)
run         2026-08-24 18:21:21 · git c841a01 (main, working tree dirty) · exit 0 · 10.8s
command     python -m scripts.backtest_study.f3_structure.bear_rewrap
excerpt     matched

```
  P1 worst-decile: n= 18  meanR -0.068  CI [-0.587, +0.449]  $+316   -> not met
  P2 correlation with deployed sleeve: -0.156 over 73 shared dates   -> MET
  P1 worst-decile: n= 14  meanR -0.096  CI [-0.426, +0.284]  $-1,387   -> not met
  P2 correlation with deployed sleeve: -0.221 over 57 shared dates   -> MET
  P1 worst-decile: n= 10  meanR +0.902  CI [+0.275, +1.498]  $+12,004   -> MET
  P2 correlation with deployed sleeve: -0.275 over 54 shared dates   -> MET
```


## era v4 · inputs 44c76b5 · sha 25f3e27 — recorded 2026-08-27
<!-- key era=v4 sha=25f3e27 inputs=44c76b5 -->

population  485 results · 1,111 proxy · 1,893 analysis · 813 spy_vix_daily_full  (inputs dated 2026-08-27 11:31 … 2026-08-27 20:34)
run         2026-08-27 20:38:45 · git 25f3e27 (main, working tree dirty) · exit 0 · 27.5s
command     python -m scripts.backtest_study.f3_structure.bear_rewrap
excerpt     matched

```
  P1 worst-decile: n= 26  meanR +0.201  CI [-0.292, +0.743]  $+8,585   -> not met
  P2 correlation with deployed sleeve: -0.199 over 120 shared dates   -> MET
  P1 worst-decile: n= 18  meanR +0.053  CI [-0.311, +0.420]  $+119   -> not met
  P2 correlation with deployed sleeve: -0.252 over 106 shared dates   -> MET
  P1 worst-decile: n= 12  meanR +0.186  CI [-0.124, +0.505]  $+3,242   -> not met
  P2 correlation with deployed sleeve: -0.285 over 93 shared dates   -> MET
```


## era v4 · inputs 1b1ba3c · sha e59356f — recorded 2026-09-04
<!-- key era=v4 sha=e59356f inputs=1b1ba3c -->

population  535 results · 1,303 proxy · 2,212 analysis · 819 spy_vix_daily_full  (inputs dated 2026-09-04 11:10 … 2026-09-04 20:31)
run         2026-09-04 21:43:28 · git e59356f (main, working tree dirty) · exit 0 · 126.5s
command     python -m scripts.backtest_study.f3_structure.bear_rewrap
excerpt     matched

```
  P1 worst-decile: n= 32  meanR +0.280  CI [-0.118, +0.681]  $+15,642   -> not met
  P2 correlation with deployed sleeve: -0.197 over 140 shared dates   -> MET
  P1 worst-decile: n= 25  meanR +0.093  CI [-0.222, +0.335]  $+1,957   -> not met
  P2 correlation with deployed sleeve: -0.216 over 123 shared dates   -> MET
  P1 worst-decile: n= 16  meanR +0.499  CI [+0.202, +0.743]  $+9,681   -> MET
  P2 correlation with deployed sleeve: -0.326 over 106 shared dates   -> MET
```


## era v4 · inputs 271c4b5 · sha 6d8dfc6 — recorded 2026-09-19
<!-- key era=v4 sha=6d8dfc6 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-19 17:28:00 · git 6d8dfc6 (main, working tree dirty) · exit 0 · 66.1s
command     python -m scripts.backtest_study.f3_structure.bear_rewrap
excerpt     matched

```
  P1 worst-decile: n= 36  meanR +0.168  CI [-0.230, +0.540]  $+12,479   -> not met
  P2 correlation with deployed sleeve: -0.155 over 166 shared dates   -> MET
  P1 worst-decile: n= 27  meanR +0.021  CI [-0.310, +0.276]  $-392   -> not met
  P2 correlation with deployed sleeve: -0.154 over 145 shared dates   -> MET
  P1 worst-decile: n= 21  meanR +0.196  CI [-0.212, +0.547]  $+4,897   -> not met
  P2 correlation with deployed sleeve: -0.230 over 129 shared dates   -> MET
```


## era v4 · inputs 271c4b5 · sha 8e9b6a7 — recorded 2026-09-20
<!-- key era=v4 sha=8e9b6a7 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-19 23:35:14 · git 8e9b6a7 (main, working tree clean) · exit 0 · 65.5s
command     python -m scripts.backtest_study.f3_structure.bear_rewrap
excerpt     matched

```
  P1 worst-decile: n= 36  meanR +0.168  CI [-0.230, +0.540]  $+12,479   -> not met
  P2 correlation with deployed sleeve: -0.155 over 166 shared dates   -> MET
  P1 worst-decile: n= 27  meanR +0.021  CI [-0.310, +0.276]  $-392   -> not met
  P2 correlation with deployed sleeve: -0.154 over 145 shared dates   -> MET
  P1 worst-decile: n= 21  meanR +0.196  CI [-0.212, +0.547]  $+4,897   -> not met
  P2 correlation with deployed sleeve: -0.230 over 129 shared dates   -> MET
```


## era v4 · inputs 7373cdb · sha de5a6f3 — recorded 2026-09-28
<!-- key era=v4 sha=de5a6f3 inputs=7373cdb -->

population  1,012 results · 2,029 proxy · 3,346 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-27 15:57 … 2026-09-28 12:45)
run         2026-09-28 13:02:31 · git de5a6f3 (main, working tree dirty) · exit 0 · 174.7s
command     python -m scripts.backtest_study.f3_structure.bear_rewrap
excerpt     matched

```
  P1 worst-decile: n= 38  meanR -0.049  CI [-0.349, +0.253]  $+911   -> not met
  P2 correlation with deployed sleeve: -0.115 over 198 shared dates   -> MET
  P1 worst-decile: n= 23  meanR +0.028  CI [-0.343, +0.414]  $+775   -> not met
  P2 correlation with deployed sleeve: -0.157 over 164 shared dates   -> MET
  P1 worst-decile: n= 21  meanR -0.084  CI [-0.464, +0.297]  $-3,239   -> not met
  P2 correlation with deployed sleeve: -0.083 over 151 shared dates   -> MET
```


## era v4 · inputs e0297c0 · sha 1a7ebd2 — recorded 2026-10-20
<!-- key era=v4 sha=1a7ebd2 inputs=e0297c0 -->

population  1,093 results · 2,131 proxy · 3,534 analysis  (inputs dated 2026-10-20 05:13)
run         2026-10-20 06:30:41 · git 1a7ebd2 (claude/awesome-cori-bhcchi, working tree clean) · exit 0 · 117.4s
command     python -m scripts.backtest_study.f3_structure.bear_rewrap
missing     backtests/mech_regime/spy_vix_daily_full.csv
excerpt     matched

```
  P1 worst-decile: n= 43  meanR +0.105  CI [-0.134, +0.347]  $+10,133   -> not met
  P2 correlation with deployed sleeve: -0.158 over 197 shared dates   -> MET
  P1 worst-decile: n= 21  meanR +0.172  CI [-0.191, +0.536]  $+4,693   -> not met
  P2 correlation with deployed sleeve: -0.177 over 159 shared dates   -> MET
  P1 worst-decile: n=  5  meanR -0.323  CI [-0.576, -0.012]  $-1,427   -> not met
  P2 correlation with deployed sleeve: +0.036 over 64 shared dates   -> not met
```


## era v4 · inputs 61bda3a · sha 3dae88d — recorded 2026-10-26
<!-- key era=v4 sha=3dae88d inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 19:01:56 · git 3dae88d (main, working tree dirty) · exit 0 · 1390.4s
command     python -m scripts.backtest_study.f3_structure.bear_rewrap
excerpt     matched

```
  P1 worst-decile: n= 43  meanR +0.031  CI [-0.207, +0.290]  $+353   -> not met
  P2 correlation with deployed sleeve: -0.195 over 194 shared dates   -> MET
  P1 worst-decile: n= 33  meanR -0.070  CI [-0.345, +0.206]  $-6,418   -> not met
  P2 correlation with deployed sleeve: -0.086 over 165 shared dates   -> MET
  P1 worst-decile: n=  7  meanR -0.214  CI [-0.389, -0.098]  $-2,281   -> not met
  P2 correlation with deployed sleeve: -0.099 over 77 shared dates   -> MET
```


## era v4 · inputs 2f45ae6 · sha 436c8f7 — recorded 2026-11-26
<!-- key era=v4 sha=436c8f7 inputs=2f45ae6 -->

population  1,214 results · 2,286 proxy · 3,826 analysis · 878 spy_vix_daily_full · 703 BaselineDaily  (inputs dated 2026-11-26 11:38 … 2026-11-26 14:01)
run         2026-11-26 15:20:29 · git 436c8f7 (main, working tree clean) · exit 0 · 279.1s
command     python -m scripts.backtest_study.f3_structure.bear_rewrap
excerpt     matched

```
  P1 worst-decile: n= 41  meanR +0.015  CI [-0.227, +0.287]  $-462   -> not met
  P2 correlation with deployed sleeve: -0.207 over 202 shared dates   -> MET
  P1 worst-decile: n= 33  meanR -0.069  CI [-0.345, +0.213]  $-6,149   -> not met
  P2 correlation with deployed sleeve: -0.071 over 173 shared dates   -> MET
  P1 worst-decile: n=  7  meanR -0.214  CI [-0.389, -0.098]  $-2,281   -> not met
  P2 correlation with deployed sleeve: -0.104 over 84 shared dates   -> MET
```


## era v4 · inputs e7318a6 · sha f04686e — recorded 2026-11-27
<!-- key era=v4 sha=f04686e inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:30:00 · git f04686e (main, working tree clean) · exit 0 · 488.5s
command     python -m scripts.backtest_study.f3_structure.bear_rewrap
excerpt     matched

```
  P1 worst-decile: n= 40  meanR +0.034  CI [-0.214, +0.313]  $+638   -> not met
  P2 correlation with deployed sleeve: -0.208 over 205 shared dates   -> MET
  P1 worst-decile: n= 32  meanR -0.054  CI [-0.337, +0.238]  $-5,452   -> not met
  P2 correlation with deployed sleeve: -0.081 over 174 shared dates   -> MET
  P1 worst-decile: n=  6  meanR -0.258  CI [-0.429, -0.173]  $-2,315   -> not met
  P2 correlation with deployed sleeve: -0.101 over 83 shared dates   -> MET
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 21:22:47 · git e8626ed (main, working tree clean) · exit 0 · 515.0s
command     python -m scripts.backtest_study.f3_structure.bear_rewrap
excerpt     matched

```
  P1 worst-decile: n= 51  meanR +0.082  CI [-0.152, +0.339]  $+5,158   -> not met
  P2 correlation with deployed sleeve: -0.216 over 208 shared dates   -> MET
  P1 worst-decile: n= 36  meanR +0.025  CI [-0.232, +0.306]  $-1,847   -> not met
  P2 correlation with deployed sleeve: -0.089 over 181 shared dates   -> MET
  P1 worst-decile: n=  6  meanR -0.024  CI [-0.299, +0.595]  $-743   -> not met
  P2 correlation with deployed sleeve: -0.113 over 91 shared dates   -> MET
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 02:06:05 · git 79e087e (main, working tree dirty) · exit 0 · 298.3s
command     python -m scripts.backtest_study.f3_structure.bear_rewrap
excerpt     matched

```
  P1 worst-decile: n= 51  meanR +0.082  CI [-0.152, +0.339]  $+5,158   -> not met
  P2 correlation with deployed sleeve: -0.216 over 208 shared dates   -> MET
  P1 worst-decile: n= 36  meanR +0.025  CI [-0.232, +0.306]  $-1,847   -> not met
  P2 correlation with deployed sleeve: -0.089 over 181 shared dates   -> MET
  P1 worst-decile: n=  6  meanR -0.024  CI [-0.299, +0.595]  $-743   -> not met
  P2 correlation with deployed sleeve: -0.113 over 91 shared dates   -> MET
```

