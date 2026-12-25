# bear_giveback — per-era record

**Question.** 82% of bear rows go green and then give it back. Can a peak-triggered breakeven stop capture that, and does the underlying path explain it?

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../README.md) for why this folder exists.


## era v3 — recorded 2026-08-15
<!-- key era=v3 sha=53b7167 -->

population  1,926 results · 4,533 proxy · 11,836 analysis · 805 spy_vix_daily_full  (inputs dated 2026-08-15 12:38 … 2026-08-15 19:03)
run         2026-08-15 23:45:48 · git 53b7167 (main, working tree dirty) · exit 0 · 5.7s
command     python -m scripts.backtest_study.f2_management.bear_giveback
excerpt     tail

```
  RANGE + E-VOL                  n=  50  win   66%  PF  2.99  meanR +0.543  $    25,423  MFE  +1.47  MAE  -0.47  gb  0.32  cap  +0.37
  RANGE + H-VOL                  n=  13  win   77%  PF  9.80  meanR +0.644  $    10,425  MFE  +1.08  MAE  -0.25  gb  0.23  cap  +0.60
  RANGE + L-VOL                  n=  15  win   53%  PF  1.81  meanR +0.197  $     3,700  MFE  +1.26  MAE  -0.68  gb  0.54  cap  +0.16
  RANGE + C-VOL                  n=  32  win   56%  PF  1.35  meanR +0.179  $     4,926  MFE  +1.02  MAE  -0.60  gb  0.59  cap  +0.18
  BULL + L-VOL                   n=  60  win   43%  PF  1.07  meanR +0.033  $     1,919  MFE  +0.99  MAE  -0.71  gb  0.71  cap  +0.03
  BULL + C-VOL                   n=  40  win   75%  PF  5.01  meanR +0.544  $    24,507  MFE  +1.37  MAE  -0.31  gb  0.22  cap  +0.40
  BEAR + E-VOL                   n=  20  win   65%  PF  2.37  meanR +0.446  $     6,760  MFE  +1.56  MAE  -0.38  gb  0.25  cap  +0.29
  BEAR + H-VOL                   n=   9  win   67%  PF  2.27  meanR +0.389  $     2,948  MFE  +1.50  MAE  -0.43  gb  0.29  cap  +0.26
```

## era v4 · inputs dd4c8aa · sha d47e227 — recorded 2026-08-22
<!-- key era=v4 sha=d47e227 inputs=dd4c8aa -->

population  1,212 results · 2,967 proxy · 8,470 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-22 10:37 … 2026-08-22 18:08)
run         2026-08-22 18:10:34 · git d47e227 (main, working tree dirty) · exit 0 · 4.1s
command     python -m scripts.backtest_study.f2_management.bear_giveback
excerpt     tail

```
  RANGE + H-VOL                  n=  17  win   41%  PF  0.40  meanR -0.110  $    -6,242  MFE  +0.67  MAE  -0.74  gb  1.11  cap  -0.16
  RANGE + L-VOL                  n=  77  win   56%  PF  1.09  meanR +0.070  $     2,408  MFE  +0.99  MAE  -0.75  gb  0.76  cap  +0.07
  RANGE + C-VOL                  n=  23  win   48%  PF  0.95  meanR +0.050  $      -507  MFE  +0.89  MAE  -0.68  gb  0.77  cap  +0.06
--- the deploy-time cell: bull_call_spread by model regime x vol ------------
  RANGE + E-VOL                  n=  10  win   60%  PF  2.14  meanR +0.338  $     4,375  MFE  +1.02  MAE  -0.45  gb  0.44  cap  +0.33
  RANGE + L-VOL                  n=  30  win   57%  PF  1.18  meanR +0.123  $     2,073  MFE  +0.99  MAE  -0.53  gb  0.53  cap  +0.12
  BULL + L-VOL                   n= 114  win   54%  PF  1.40  meanR +0.126  $    18,524  MFE  +0.92  MAE  -0.60  gb  0.66  cap  +0.14
  BULL + C-VOL                   n=  10  win   80%  PF  4.93  meanR +0.651  $     7,699  MFE  +1.36  MAE  -0.34  gb  0.25  cap  +0.48
```


## era v4 · inputs 46cc19b · sha c841a01 — recorded 2026-08-24
<!-- key era=v4 sha=c841a01 inputs=46cc19b -->

population  280 results · 627 proxy · 1,146 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-24 17:09 … 2026-08-24 18:08)
run         2026-08-24 18:20:51 · git c841a01 (main, working tree dirty) · exit 0 · 2.5s
command     python -m scripts.backtest_study.f2_management.bear_giveback
excerpt     tail

```
  RANGE + H-VOL                  n=  17  win   41%  PF  0.40  meanR -0.110  $    -6,242  MFE  +0.67  MAE  -0.74  gb  1.11  cap  -0.16
  RANGE + L-VOL                  n=  77  win   56%  PF  1.09  meanR +0.070  $     2,408  MFE  +0.99  MAE  -0.75  gb  0.76  cap  +0.07
  RANGE + C-VOL                  n=  23  win   48%  PF  0.95  meanR +0.050  $      -507  MFE  +0.89  MAE  -0.68  gb  0.77  cap  +0.06
--- the deploy-time cell: bull_call_spread by model regime x vol ------------
  RANGE + E-VOL                  n=  10  win   60%  PF  2.14  meanR +0.338  $     4,375  MFE  +1.02  MAE  -0.45  gb  0.44  cap  +0.33
  RANGE + L-VOL                  n=  30  win   57%  PF  1.18  meanR +0.123  $     2,073  MFE  +0.99  MAE  -0.53  gb  0.53  cap  +0.12
  BULL + L-VOL                   n= 127  win   54%  PF  1.45  meanR +0.142  $    22,511  MFE  +0.92  MAE  -0.61  gb  0.65  cap  +0.15
  BULL + C-VOL                   n=  10  win   80%  PF  4.93  meanR +0.651  $     7,699  MFE  +1.36  MAE  -0.34  gb  0.25  cap  +0.48
```


## era v4 · inputs 44c76b5 · sha 25f3e27 — recorded 2026-08-27
<!-- key era=v4 sha=25f3e27 inputs=44c76b5 -->

population  485 results · 1,111 proxy · 1,893 analysis · 813 spy_vix_daily_full  (inputs dated 2026-08-27 11:31 … 2026-08-27 20:34)
run         2026-08-27 20:37:40 · git 25f3e27 (main, working tree dirty) · exit 0 · 4.6s
command     python -m scripts.backtest_study.f2_management.bear_giveback
excerpt     tail

```
  RANGE + C-VOL                  n=  34  win   38%  PF  0.68  meanR -0.165  $    -5,176  MFE  +0.81  MAE  -0.80  gb  0.98  cap  -0.20
--- the deploy-time cell: bull_call_spread by model regime x vol ------------
  RANGE + E-VOL                  n=  22  win   55%  PF  1.94  meanR +0.269  $     7,554  MFE  +1.00  MAE  -0.55  gb  0.55  cap  +0.27
  RANGE + L-VOL                  n=  43  win   58%  PF  1.33  meanR +0.178  $     5,509  MFE  +1.03  MAE  -0.53  gb  0.52  cap  +0.17
  RANGE + C-VOL                  n=  12  win   50%  PF  1.50  meanR +0.104  $     2,355  MFE  +1.18  MAE  -0.56  gb  0.48  cap  +0.09
  BULL + E-VOL                   n=   8  win   25%  PF  0.22  meanR -0.272  $    -4,464  MFE  +0.23  MAE  -0.64  gb  2.72  cap  -1.16
  BULL + L-VOL                   n= 244  win   56%  PF  1.55  meanR +0.182  $    51,973  MFE  +0.94  MAE  -0.59  gb  0.62  cap  +0.19
  BULL + C-VOL                   n=  37  win   70%  PF  4.12  meanR +0.566  $    28,081  MFE  +1.39  MAE  -0.52  gb  0.37  cap  +0.41
```


## era v4 · inputs 1b1ba3c · sha e59356f — recorded 2026-09-04
<!-- key era=v4 sha=e59356f inputs=1b1ba3c -->

population  535 results · 1,303 proxy · 2,212 analysis · 819 spy_vix_daily_full  (inputs dated 2026-09-04 11:10 … 2026-09-04 20:31)
run         2026-09-04 20:37:53 · git e59356f (main, working tree dirty) · exit 0 · 4.0s
command     python -m scripts.backtest_study.f2_management.bear_giveback
excerpt     tail

```
  RANGE + C-VOL                  n=  43  win   40%  PF  0.60  meanR -0.190  $    -8,153  MFE  +0.76  MAE  -0.82  gb  1.08  cap  -0.25
--- the deploy-time cell: bull_call_spread by model regime x vol ------------
  RANGE + E-VOL                  n=  22  win   55%  PF  1.94  meanR +0.269  $     7,554  MFE  +1.00  MAE  -0.55  gb  0.55  cap  +0.27
  RANGE + L-VOL                  n=  58  win   50%  PF  0.97  meanR +0.067  $      -737  MFE  +0.91  MAE  -0.60  gb  0.66  cap  +0.07
  RANGE + C-VOL                  n=  13  win   46%  PF  1.33  meanR +0.038  $     1,751  MFE  +1.08  MAE  -0.60  gb  0.55  cap  +0.03
  BULL + E-VOL                   n=  11  win   18%  PF  0.16  meanR -0.380  $    -6,690  MFE  +0.22  MAE  -0.71  gb  3.25  cap  -1.74
  BULL + L-VOL                   n= 262  win   56%  PF  1.50  meanR +0.174  $    50,817  MFE  +0.93  MAE  -0.59  gb  0.63  cap  +0.19
  BULL + C-VOL                   n=  40  win   72%  PF  4.41  meanR +0.598  $    30,780  MFE  +1.38  MAE  -0.49  gb  0.35  cap  +0.43
```


## era v4 · inputs 271c4b5 · sha 8e9b6a7 — recorded 2026-09-20
<!-- key era=v4 sha=8e9b6a7 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-19 23:30:38 · git 8e9b6a7 (main, working tree clean) · exit 0 · 7.8s
command     python -m scripts.backtest_study.f2_management.bear_giveback
excerpt     tail

```
  RANGE + C-VOL                  n=  48  win   40%  PF  0.59  meanR -0.196  $    -9,314  MFE  +0.76  MAE  -0.82  gb  1.08  cap  -0.26
--- the deploy-time cell: bull_call_spread by model regime x vol ------------
  RANGE + E-VOL                  n=  33  win   61%  PF  2.24  meanR +0.334  $    12,805  MFE  +1.01  MAE  -0.49  gb  0.49  cap  +0.33
  RANGE + L-VOL                  n=  64  win   47%  PF  0.92  meanR +0.040  $    -2,411  MFE  +0.97  MAE  -0.61  gb  0.63  cap  +0.04
  RANGE + C-VOL                  n=  15  win   47%  PF  1.26  meanR +0.009  $     1,573  MFE  +1.10  MAE  -0.60  gb  0.55  cap  +0.01
  BULL + E-VOL                   n=  11  win   18%  PF  0.16  meanR -0.380  $    -6,690  MFE  +0.22  MAE  -0.71  gb  3.25  cap  -1.74
  BULL + L-VOL                   n= 261  win   56%  PF  1.50  meanR +0.177  $    51,075  MFE  +0.91  MAE  -0.59  gb  0.65  cap  +0.20
  BULL + C-VOL                   n=  49  win   65%  PF  2.92  meanR +0.419  $    27,265  MFE  +1.27  MAE  -0.55  gb  0.43  cap  +0.33
```


## era v4 · inputs 7373cdb · sha de5a6f3 — recorded 2026-09-28
<!-- key era=v4 sha=de5a6f3 inputs=7373cdb -->

population  1,012 results · 2,029 proxy · 3,346 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-27 15:57 … 2026-09-28 12:45)
run         2026-09-28 12:55:14 · git de5a6f3 (main, working tree dirty) · exit 0 · 9.4s
command     python -m scripts.backtest_study.f2_management.bear_giveback
excerpt     tail

```
--- the deploy-time cell: bull_call_spread by model regime x vol ------------
  RANGE + E-VOL                  n=  71  win   46%  PF  1.15  meanR +0.086  $     4,635  MFE  +0.84  MAE  -0.49  gb  0.58  cap  +0.10
  RANGE + L-VOL                  n=  95  win   51%  PF  1.11  meanR +0.092  $     3,924  MFE  +0.87  MAE  -0.51  gb  0.59  cap  +0.11
  RANGE + C-VOL                  n=  17  win   53%  PF  1.27  meanR +0.062  $     1,633  MFE  +0.97  MAE  -0.60  gb  0.63  cap  +0.06
  BULL + E-VOL                   n=   8  win   25%  PF  0.34  meanR -0.274  $    -2,672  MFE  +0.39  MAE  -0.75  gb  1.94  cap  -0.71
  BULL + L-VOL                   n= 329  win   54%  PF  1.35  meanR +0.119  $    44,934  MFE  +0.80  MAE  -0.56  gb  0.69  cap  +0.15
  BULL + C-VOL                   n=  52  win   62%  PF  2.52  meanR +0.344  $    23,145  MFE  +1.13  MAE  -0.54  gb  0.48  cap  +0.30
  BEAR + E-VOL                   n=   8  win   75%  PF  5.05  meanR +0.481  $     4,803  MFE  +1.06  MAE  -0.35  gb  0.33  cap  +0.46
```


## era v4 · inputs 61bda3a · sha 3dae88d — recorded 2026-10-26
<!-- key era=v4 sha=3dae88d inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 19:17:36 · git 3dae88d (main, working tree dirty) · exit 0 · 43.7s
command     python -m scripts.backtest_study.f2_management.bear_giveback
excerpt     tail

```
--- the deploy-time cell: bull_call_spread by model regime x vol ------------
  RANGE + E-VOL                  n=  64  win   41%  PF  0.85  meanR +0.028  $    -5,044  MFE  +0.84  MAE  -0.61  gb  0.73  cap  +0.03
  RANGE + L-VOL                  n=  83  win   53%  PF  1.54  meanR +0.169  $    17,167  MFE  +1.22  MAE  -0.57  gb  0.47  cap  +0.14
  RANGE + C-VOL                  n=  16  win   50%  PF  0.97  meanR +0.067  $      -216  MFE  +0.74  MAE  -0.65  gb  0.88  cap  +0.09
  BULL + E-VOL                   n=   9  win   11%  PF  0.22  meanR -0.431  $    -4,836  MFE  +0.34  MAE  -0.78  gb  2.32  cap  -1.29
  BULL + L-VOL                   n= 332  win   47%  PF  1.11  meanR +0.078  $    16,368  MFE  +0.83  MAE  -0.61  gb  0.74  cap  +0.09
  BULL + C-VOL                   n=  52  win   65%  PF  2.92  meanR +0.415  $    28,272  MFE  +1.29  MAE  -0.49  gb  0.38  cap  +0.32
  BEAR + E-VOL                   n=   8  win   75%  PF  7.03  meanR +0.600  $     6,911  MFE  +0.96  MAE  -0.55  gb  0.57  cap  +0.63
```


## era v4 · inputs 2f45ae6 · sha 436c8f7 — recorded 2026-11-26
<!-- key era=v4 sha=436c8f7 inputs=2f45ae6 -->

population  1,214 results · 2,286 proxy · 3,826 analysis · 878 spy_vix_daily_full · 703 BaselineDaily  (inputs dated 2026-11-26 11:38 … 2026-11-26 14:01)
run         2026-11-26 15:15:26 · git 436c8f7 (main, working tree clean) · exit 0 · 6.0s
command     python -m scripts.backtest_study.f2_management.bear_giveback
excerpt     tail

```
--- the deploy-time cell: bull_call_spread by model regime x vol ------------
  RANGE + E-VOL                  n=  84  win   36%  PF  0.61  meanR -0.079  $   -20,395  MFE  +0.71  MAE  -0.63  gb  0.88  cap  -0.11
  RANGE + L-VOL                  n= 121  win   37%  PF  0.76  meanR -0.070  $   -16,571  MFE  +0.90  MAE  -0.64  gb  0.72  cap  -0.08
  RANGE + C-VOL                  n=  16  win   50%  PF  0.97  meanR +0.067  $      -216  MFE  +0.74  MAE  -0.65  gb  0.88  cap  +0.09
  BULL + E-VOL                   n=   9  win   11%  PF  0.22  meanR -0.431  $    -4,836  MFE  +0.34  MAE  -0.78  gb  2.32  cap  -1.29
  BULL + L-VOL                   n= 375  win   42%  PF  0.86  meanR -0.002  $   -26,246  MFE  +0.76  MAE  -0.64  gb  0.85  cap  -0.00
  BULL + C-VOL                   n=  59  win   61%  PF  2.38  meanR +0.368  $    26,730  MFE  +1.22  MAE  -0.53  gb  0.43  cap  +0.30
  BEAR + E-VOL                   n=  10  win   70%  PF  2.79  meanR +0.440  $     5,313  MFE  +0.84  MAE  -0.50  gb  0.60  cap  +0.53
```


## era v4 · inputs e7318a6 · sha f04686e — recorded 2026-11-27
<!-- key era=v4 sha=f04686e inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:24:30 · git f04686e (main, working tree clean) · exit 0 · 6.3s
command     python -m scripts.backtest_study.f2_management.bear_giveback
excerpt     tail

```
--- the deploy-time cell: bull_call_spread by model regime x vol ------------
  RANGE + E-VOL                  n=  85  win   36%  PF  0.63  meanR -0.068  $   -19,293  MFE  +0.71  MAE  -0.65  gb  0.91  cap  -0.09
  RANGE + L-VOL                  n= 125  win   36%  PF  0.71  meanR -0.077  $   -20,907  MFE  +0.88  MAE  -0.67  gb  0.77  cap  -0.09
  RANGE + C-VOL                  n=  16  win   50%  PF  0.97  meanR +0.067  $      -216  MFE  +0.74  MAE  -0.65  gb  0.88  cap  +0.09
  BULL + E-VOL                   n=   9  win   11%  PF  0.22  meanR -0.431  $    -4,836  MFE  +0.34  MAE  -0.78  gb  2.32  cap  -1.29
  BULL + L-VOL                   n= 386  win   41%  PF  0.83  meanR -0.013  $   -34,873  MFE  +0.75  MAE  -0.66  gb  0.88  cap  -0.02
  BULL + C-VOL                   n=  60  win   60%  PF  2.39  meanR +0.352  $    27,124  MFE  +1.21  MAE  -0.55  gb  0.46  cap  +0.29
  BEAR + E-VOL                   n=  10  win   70%  PF  2.79  meanR +0.440  $     5,313  MFE  +0.84  MAE  -0.50  gb  0.60  cap  +0.53
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 21:13:09 · git e8626ed (main, working tree clean) · exit 0 · 11.4s
command     python -m scripts.backtest_study.f2_management.bear_giveback
excerpt     tail

```
--- the deploy-time cell: bull_call_spread by model regime x vol ------------
  RANGE + E-VOL                  n=  99  win   35%  PF  0.62  meanR -0.073  $   -24,196  MFE  +0.67  MAE  -0.63  gb  0.94  cap  -0.11
  RANGE + L-VOL                  n= 134  win   36%  PF  0.72  meanR -0.078  $   -21,926  MFE  +0.85  MAE  -0.66  gb  0.78  cap  -0.09
  RANGE + C-VOL                  n=  16  win   50%  PF  0.97  meanR +0.067  $      -216  MFE  +0.74  MAE  -0.65  gb  0.88  cap  +0.09
  BULL + E-VOL                   n=   9  win   11%  PF  0.22  meanR -0.431  $    -4,836  MFE  +0.34  MAE  -0.78  gb  2.32  cap  -1.29
  BULL + L-VOL                   n= 395  win   41%  PF  0.82  meanR -0.022  $   -37,961  MFE  +0.74  MAE  -0.66  gb  0.88  cap  -0.03
  BULL + C-VOL                   n=  63  win   59%  PF  2.28  meanR +0.325  $    26,383  MFE  +1.18  MAE  -0.56  gb  0.47  cap  +0.28
  BEAR + E-VOL                   n=  15  win   67%  PF  2.47  meanR +0.419  $     6,816  MFE  +0.80  MAE  -0.48  gb  0.59  cap  +0.52
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:22:21 · git 79e087e (main, working tree clean) · exit 0 · 6.8s
command     python -m scripts.backtest_study.f2_management.bear_giveback
excerpt     tail

```
--- the deploy-time cell: bull_call_spread by model regime x vol ------------
  RANGE + E-VOL                  n=  99  win   35%  PF  0.62  meanR -0.073  $   -24,196  MFE  +0.67  MAE  -0.63  gb  0.94  cap  -0.11
  RANGE + L-VOL                  n= 135  win   36%  PF  0.71  meanR -0.083  $   -22,617  MFE  +0.85  MAE  -0.67  gb  0.79  cap  -0.10
  RANGE + C-VOL                  n=  16  win   50%  PF  0.97  meanR +0.067  $      -216  MFE  +0.74  MAE  -0.65  gb  0.88  cap  +0.09
  BULL + E-VOL                   n=   9  win   11%  PF  0.22  meanR -0.431  $    -4,836  MFE  +0.34  MAE  -0.78  gb  2.32  cap  -1.29
  BULL + L-VOL                   n= 395  win   41%  PF  0.82  meanR -0.022  $   -37,961  MFE  +0.74  MAE  -0.66  gb  0.88  cap  -0.03
  BULL + C-VOL                   n=  63  win   60%  PF  2.32  meanR +0.331  $    26,830  MFE  +1.18  MAE  -0.56  gb  0.47  cap  +0.28
  BEAR + E-VOL                   n=  15  win   67%  PF  2.47  meanR +0.419  $     6,816  MFE  +0.80  MAE  -0.48  gb  0.59  cap  +0.52
```

