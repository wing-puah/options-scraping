# next_day_move — per-era record

**Question.** Move the give-back question to day 0, where it is knowable at the close: cut positions the stock did not confirm?

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../README.md) for why this folder exists.


## era v3 — recorded 2026-08-15
<!-- key era=v3 sha=53b7167 -->

population  1,926 results · 4,533 proxy · 11,836 analysis · 805 spy_vix_daily_full  (inputs dated 2026-08-15 12:38 … 2026-08-15 19:03)
run         2026-08-15 23:46:01 · git 53b7167 (main, working tree dirty) · exit 0 · 8.6s
command     python -m scripts.backtest_study.f2_management.next_day_move
excerpt     tail

```
  inside apply_day0_cut, not by pre-filtering the row list. Pre-filtering would
  make this vacuous — the rule could not touch a row it was never handed. Here
  it could, and must not.
  cut when wrong sign                         bear rows changed  170   non-bear changed    0   OK
  cut when worse than -0.5 sigma              bear rows changed   90   non-bear changed    0   OK
  cut when inside the flat band (+0.5 sigma)  bear rows changed  234   non-bear changed    0   OK
  0 in the non-bear column is the only acceptable number.
  ARM R population note: 787 of 795 book rows carry a day-0 move; the rest are counted in the coverage table above.
```

## era v4 · inputs dd4c8aa · sha d47e227 — recorded 2026-08-22
<!-- key era=v4 sha=d47e227 inputs=dd4c8aa -->

population  1,212 results · 2,967 proxy · 8,470 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-22 10:37 … 2026-08-22 18:08)
run         2026-08-22 18:10:45 · git d47e227 (main, working tree dirty) · exit 0 · 7.0s
command     python -m scripts.backtest_study.f2_management.next_day_move
excerpt     tail

```
  inside apply_day0_cut, not by pre-filtering the row list. Pre-filtering would
  make this vacuous — the rule could not touch a row it was never handed. Here
  it could, and must not.
  cut when wrong sign                         bear rows changed   89   non-bear changed    0   OK
  cut when worse than -0.5 sigma              bear rows changed   39   non-bear changed    0   OK
  cut when inside the flat band (+0.5 sigma)  bear rows changed  126   non-bear changed    0   OK
  0 in the non-bear column is the only acceptable number.
  ARM R population note: 479 of 517 book rows carry a day-0 move; the rest are counted in the coverage table above.
```


## era v4 · inputs 46cc19b · sha c841a01 — recorded 2026-08-24
<!-- key era=v4 sha=c841a01 inputs=46cc19b -->

population  280 results · 627 proxy · 1,146 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-24 17:09 … 2026-08-24 18:08)
run         2026-08-24 18:20:59 · git c841a01 (main, working tree dirty) · exit 0 · 4.4s
command     python -m scripts.backtest_study.f2_management.next_day_move
excerpt     tail

```
  inside apply_day0_cut, not by pre-filtering the row list. Pre-filtering would
  make this vacuous — the rule could not touch a row it was never handed. Here
  it could, and must not.
  cut when wrong sign                         bear rows changed   97   non-bear changed    0   OK
  cut when worse than -0.5 sigma              bear rows changed   42   non-bear changed    0   OK
  cut when inside the flat band (+0.5 sigma)  bear rows changed  138   non-bear changed    0   OK
  0 in the non-bear column is the only acceptable number.
  ARM R population note: 525 of 567 book rows carry a day-0 move; the rest are counted in the coverage table above.
```


## era v4 · inputs 44c76b5 · sha 25f3e27 — recorded 2026-08-27
<!-- key era=v4 sha=25f3e27 inputs=44c76b5 -->

population  485 results · 1,111 proxy · 1,893 analysis · 813 spy_vix_daily_full  (inputs dated 2026-08-27 11:31 … 2026-08-27 20:34)
run         2026-08-27 20:37:50 · git 25f3e27 (main, working tree dirty) · exit 0 · 7.3s
command     python -m scripts.backtest_study.f2_management.next_day_move
excerpt     tail

```
  inside apply_day0_cut, not by pre-filtering the row list. Pre-filtering would
  make this vacuous — the rule could not touch a row it was never handed. Here
  it could, and must not.
  cut when wrong sign                         bear rows changed  171   non-bear changed    0   OK
  cut when worse than -0.5 sigma              bear rows changed   74   non-bear changed    0   OK
  cut when inside the flat band (+0.5 sigma)  bear rows changed  248   non-bear changed    0   OK
  0 in the non-bear column is the only acceptable number.
  ARM R population note: 927 of 996 book rows carry a day-0 move; the rest are counted in the coverage table above.
```


## era v4 · inputs 1b1ba3c · sha e59356f — recorded 2026-09-04
<!-- key era=v4 sha=e59356f inputs=1b1ba3c -->

population  535 results · 1,303 proxy · 2,212 analysis · 819 spy_vix_daily_full  (inputs dated 2026-09-04 11:10 … 2026-09-04 20:31)
run         2026-09-04 20:38:55 · git e59356f (main, working tree dirty) · exit 0 · 7.8s
command     python -m scripts.backtest_study.f2_management.next_day_move
excerpt     tail

```
  inside apply_day0_cut, not by pre-filtering the row list. Pre-filtering would
  make this vacuous — the rule could not touch a row it was never handed. Here
  it could, and must not.
  cut when wrong sign                         bear rows changed  196   non-bear changed    0   OK
  cut when worse than -0.5 sigma              bear rows changed   83   non-bear changed    0   OK
  cut when inside the flat band (+0.5 sigma)  bear rows changed  285   non-bear changed    0   OK
  0 in the non-bear column is the only acceptable number.
  ARM R population note: 1064 of 1143 book rows carry a day-0 move; the rest are counted in the coverage table above.
```


## era v4 · inputs 271c4b5 · sha 8e9b6a7 — recorded 2026-09-20
<!-- key era=v4 sha=8e9b6a7 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-19 23:32:58 · git 8e9b6a7 (main, working tree clean) · exit 0 · 12.3s
command     python -m scripts.backtest_study.f2_management.next_day_move
excerpt     tail

```
  inside apply_day0_cut, not by pre-filtering the row list. Pre-filtering would
  make this vacuous — the rule could not touch a row it was never handed. Here
  it could, and must not.
  cut when wrong sign                         bear rows changed  262   non-bear changed    0   OK
  cut when worse than -0.5 sigma              bear rows changed  108   non-bear changed    0   OK
  cut when inside the flat band (+0.5 sigma)  bear rows changed  375   non-bear changed    0   OK
  0 in the non-bear column is the only acceptable number.
  ARM R population note: 1274 of 1325 book rows carry a day-0 move; the rest are counted in the coverage table above.
```


## era v4 · inputs 7373cdb · sha de5a6f3 — recorded 2026-09-28
<!-- key era=v4 sha=de5a6f3 inputs=7373cdb -->

population  1,012 results · 2,029 proxy · 3,346 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-27 15:57 … 2026-09-28 12:45)
run         2026-09-28 12:58:52 · git de5a6f3 (main, working tree dirty) · exit 0 · 16.8s
command     python -m scripts.backtest_study.f2_management.next_day_move
excerpt     tail

```
  inside apply_day0_cut, not by pre-filtering the row list. Pre-filtering would
  make this vacuous — the rule could not touch a row it was never handed. Here
  it could, and must not.
  cut when wrong sign                         bear rows changed  316   non-bear changed    0   OK
  cut when worse than -0.5 sigma              bear rows changed  133   non-bear changed    0   OK
  cut when inside the flat band (+0.5 sigma)  bear rows changed  473   non-bear changed    0   OK
  0 in the non-bear column is the only acceptable number.
  ARM R population note: 1607 of 1795 book rows carry a day-0 move; the rest are counted in the coverage table above.
```


## era v4 · inputs 61bda3a · sha 3dae88d — recorded 2026-10-26
<!-- key era=v4 sha=3dae88d inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 19:37:52 · git 3dae88d (main, working tree dirty) · exit 0 · 71.3s
command     python -m scripts.backtest_study.f2_management.next_day_move
excerpt     tail

```
  inside apply_day0_cut, not by pre-filtering the row list. Pre-filtering would
  make this vacuous — the rule could not touch a row it was never handed. Here
  it could, and must not.
  cut when wrong sign                         bear rows changed  340   non-bear changed    0   OK
  cut when worse than -0.5 sigma              bear rows changed  140   non-bear changed    0   OK
  cut when inside the flat band (+0.5 sigma)  bear rows changed  505   non-bear changed    0   OK
  0 in the non-bear column is the only acceptable number.
  ARM R population note: 1658 of 1806 book rows carry a day-0 move; the rest are counted in the coverage table above.
```


## era v4 · inputs 2f45ae6 · sha 436c8f7 — recorded 2026-11-26
<!-- key era=v4 sha=436c8f7 inputs=2f45ae6 -->

population  1,214 results · 2,286 proxy · 3,826 analysis · 878 spy_vix_daily_full · 703 BaselineDaily  (inputs dated 2026-11-26 11:38 … 2026-11-26 14:01)
run         2026-11-26 15:18:08 · git 436c8f7 (main, working tree clean) · exit 0 · 9.7s
command     python -m scripts.backtest_study.f2_management.next_day_move
excerpt     tail

```
  inside apply_day0_cut, not by pre-filtering the row list. Pre-filtering would
  make this vacuous — the rule could not touch a row it was never handed. Here
  it could, and must not.
  cut when wrong sign                         bear rows changed  379   non-bear changed    0   OK
  cut when worse than -0.5 sigma              bear rows changed  146   non-bear changed    0   OK
  cut when inside the flat band (+0.5 sigma)  bear rows changed  569   non-bear changed    0   OK
  0 in the non-bear column is the only acceptable number.
  ARM R population note: 1809 of 2041 book rows carry a day-0 move; the rest are counted in the coverage table above.
```


## era v4 · inputs e7318a6 · sha f04686e — recorded 2026-11-27
<!-- key era=v4 sha=f04686e inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:27:15 · git f04686e (main, working tree clean) · exit 0 · 18.6s
command     python -m scripts.backtest_study.f2_management.next_day_move
excerpt     tail

```
  inside apply_day0_cut, not by pre-filtering the row list. Pre-filtering would
  make this vacuous — the rule could not touch a row it was never handed. Here
  it could, and must not.
  cut when wrong sign                         bear rows changed  381   non-bear changed    0   OK
  cut when worse than -0.5 sigma              bear rows changed  146   non-bear changed    0   OK
  cut when inside the flat band (+0.5 sigma)  bear rows changed  573   non-bear changed    0   OK
  0 in the non-bear column is the only acceptable number.
  ARM R population note: 1823 of 2073 book rows carry a day-0 move; the rest are counted in the coverage table above.
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 21:18:19 · git e8626ed (main, working tree clean) · exit 0 · 17.5s
command     python -m scripts.backtest_study.f2_management.next_day_move
excerpt     tail

```
  inside apply_day0_cut, not by pre-filtering the row list. Pre-filtering would
  make this vacuous — the rule could not touch a row it was never handed. Here
  it could, and must not.
  cut when wrong sign                         bear rows changed  387   non-bear changed    0   OK
  cut when worse than -0.5 sigma              bear rows changed  147   non-bear changed    0   OK
  cut when inside the flat band (+0.5 sigma)  bear rows changed  589   non-bear changed    0   OK
  0 in the non-bear column is the only acceptable number.
  ARM R population note: 1859 of 2199 book rows carry a day-0 move; the rest are counted in the coverage table above.
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:25:33 · git 79e087e (main, working tree clean) · exit 0 · 10.7s
command     python -m scripts.backtest_study.f2_management.next_day_move
excerpt     tail

```
  inside apply_day0_cut, not by pre-filtering the row list. Pre-filtering would
  make this vacuous — the rule could not touch a row it was never handed. Here
  it could, and must not.
  cut when wrong sign                         bear rows changed  387   non-bear changed    0   OK
  cut when worse than -0.5 sigma              bear rows changed  147   non-bear changed    0   OK
  cut when inside the flat band (+0.5 sigma)  bear rows changed  590   non-bear changed    0   OK
  0 in the non-bear column is the only acceptable number.
  ARM R population note: 1862 of 2203 book rows carry a day-0 move; the rest are counted in the coverage table above.
```

