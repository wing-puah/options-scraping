# index_vrp — per-era record

**Question.** On the deployed ladder book's worst days and in its stress windows, does a monthly short SPY iron condor on real cached quotes lose money alongside the book?

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../README.md) for why this folder exists.


## era v4 · inputs a5f1fab · sha 65e4d0d — recorded 2026-10-12
<!-- key era=v4 sha=65e4d0d inputs=a5f1fab -->

population  1,020 results · 2,021 proxy · 3,417 analysis · 845 spy_vix_daily_full  (inputs dated 2026-10-06 23:39 … 2026-10-12 22:05)
run         2026-10-12 22:38:47 · git 65e4d0d (main, working tree dirty) · exit 0 · 68.6s
command     python -m scripts.backtest_study.f3_structure.index_vrp
excerpt     verdict

```
VERDICT
  M1 premium (context) SPY: NO-PREMIUM
  M1 premium (context) GLD: NO-PREMIUM
  book loses in 3 covered window(s) ['W2', 'W3', 'W4']; sleeve loses in 2 of them
  T1 -7.66 CI95 [-54.90, +44.31]; T4 max DD book 58.2% vs book+sleeve 55.7%
  >>> index_vrp NO-TAIL-LINK (SPY condor d0.16, mid fill, v4 deployed book) <<<
  secondary, GLD condor d0.16 mid vs deployed: NO-TAIL-LINK
  secondary, SPY condor d0.16 natural vs deployed: NO-TAIL-LINK
  secondary, SPY condor d0.30 mid vs deployed (contested delta): NO-TAIL-LINK
  secondary, SPY condor d0.16 mid vs stored book: NO-TAIL-LINK
  secondary, SPY condor d0.16 mid vs deployed at yml net 2.50 (NOT REGISTERED): NO-TAIL-LINK
  secondary, SPY condor d0.16 mid vs v3 deployed (replication): NO-TAIL-LINK
  secondary, graded read at T1 block 5: NO-TAIL-LINK
  secondary, graded read at T1 block 20: NO-TAIL-LINK
  Nothing ships.
```


## era v4 · inputs 61bda3a · sha dc9defa — recorded 2026-10-26
<!-- key era=v4 sha=dc9defa inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 21:16:36 · git dc9defa (main, working tree dirty) · exit 0 · 280.3s
command     python -m scripts.backtest_study.f3_structure.index_vrp
excerpt     verdict

```
VERDICT
  M1 premium (context) SPY: NO-PREMIUM
  M1 premium (context) GLD: NO-PREMIUM
  book loses in 3 covered window(s) ['W2', 'W3', 'W4']; sleeve loses in 2 of them
  T1 -6.19 CI95 [-60.82, +46.40]; T4 max DD book 57.8% vs book+sleeve 55.6%
  >>> index_vrp NO-TAIL-LINK (SPY condor d0.16, mid fill, v4 deployed book) <<<
  secondary, GLD condor d0.16 mid vs deployed: NO-TAIL-LINK
  secondary, SPY condor d0.16 natural vs deployed: NO-TAIL-LINK
  secondary, SPY condor d0.30 mid vs deployed (contested delta): NO-TAIL-LINK
  secondary, SPY condor d0.16 mid vs stored book: NO-TAIL-LINK
  secondary, SPY condor d0.16 mid vs deployed at yml net 2.50 (NOT REGISTERED): NO-TAIL-LINK
  secondary, SPY condor d0.16 mid vs v3 deployed (replication): NO-TAIL-LINK
  secondary, graded read at T1 block 5: NO-TAIL-LINK
  secondary, graded read at T1 block 20: NO-TAIL-LINK
  Nothing ships.
```


## era v4 · inputs e7318a6 · sha f04686e — recorded 2026-11-27
<!-- key era=v4 sha=f04686e inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:39:51 · git f04686e (main, working tree clean) · exit 0 · 56.3s
command     python -m scripts.backtest_study.f3_structure.index_vrp
excerpt     verdict

```
VERDICT
  M1 premium (context) SPY: NO-PREMIUM
  M1 premium (context) GLD: NO-PREMIUM
  book loses in 3 covered window(s) ['W2', 'W3', 'W4']; sleeve loses in 2 of them
  T1 -8.71 CI95 [-65.93, +45.56]; T4 max DD book 82.7% vs book+sleeve 78.1%
  >>> index_vrp NO-TAIL-LINK (SPY condor d0.16, mid fill, v4 deployed book) <<<
  secondary, GLD condor d0.16 mid vs deployed: NO-TAIL-LINK
  secondary, SPY condor d0.16 natural vs deployed: NO-TAIL-LINK
  secondary, SPY condor d0.30 mid vs deployed (contested delta): NO-TAIL-LINK
  secondary, SPY condor d0.16 mid vs stored book: NO-TAIL-LINK
  secondary, SPY condor d0.16 mid vs deployed at yml net 2.50 (NOT REGISTERED): NO-TAIL-LINK
  secondary, SPY condor d0.16 mid vs v3 deployed (replication): NO-TAIL-LINK
  secondary, graded read at T1 block 5: NO-TAIL-LINK
  secondary, graded read at T1 block 20: NO-TAIL-LINK
  Nothing ships.
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 22:31:02 · git e8626ed (main, working tree clean) · exit 0 · 58.1s
command     python -m scripts.backtest_study.f3_structure.index_vrp
excerpt     verdict

```
VERDICT
  M1 premium (context) SPY: NO-PREMIUM
  M1 premium (context) GLD: NO-PREMIUM
  book loses in 3 covered window(s) ['W2', 'W3', 'W4']; sleeve loses in 2 of them
  T1 -16.96 CI95 [-77.65, +39.41]; T4 max DD book 82.8% vs book+sleeve 78.0%
  >>> index_vrp NO-TAIL-LINK (SPY condor d0.16, mid fill, v4 deployed book) <<<
  secondary, GLD condor d0.16 mid vs deployed: NO-TAIL-LINK
  secondary, SPY condor d0.16 natural vs deployed: NO-TAIL-LINK
  secondary, SPY condor d0.30 mid vs deployed (contested delta): NO-TAIL-LINK
  secondary, SPY condor d0.16 mid vs stored book: NO-TAIL-LINK
  secondary, SPY condor d0.16 mid vs deployed at yml net 2.50 (NOT REGISTERED): NO-TAIL-LINK
  secondary, SPY condor d0.16 mid vs v3 deployed (replication): NO-TAIL-LINK
  secondary, graded read at T1 block 5: NO-TAIL-LINK
  secondary, graded read at T1 block 20: NO-TAIL-LINK
  Nothing ships.
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:30:15 · git 79e087e (main, working tree clean) · exit 0 · 60.3s
command     python -m scripts.backtest_study.f3_structure.index_vrp
excerpt     verdict

```
VERDICT
  M1 premium (context) SPY: NO-PREMIUM
  M1 premium (context) GLD: NO-PREMIUM
  book loses in 3 covered window(s) ['W2', 'W3', 'W4']; sleeve loses in 2 of them
  T1 -16.96 CI95 [-77.65, +39.41]; T4 max DD book 82.8% vs book+sleeve 78.0%
  >>> index_vrp NO-TAIL-LINK (SPY condor d0.16, mid fill, v4 deployed book) <<<
  secondary, GLD condor d0.16 mid vs deployed: NO-TAIL-LINK
  secondary, SPY condor d0.16 natural vs deployed: NO-TAIL-LINK
  secondary, SPY condor d0.30 mid vs deployed (contested delta): NO-TAIL-LINK
  secondary, SPY condor d0.16 mid vs stored book: NO-TAIL-LINK
  secondary, SPY condor d0.16 mid vs deployed at yml net 2.50 (NOT REGISTERED): NO-TAIL-LINK
  secondary, SPY condor d0.16 mid vs v3 deployed (replication): NO-TAIL-LINK
  secondary, graded read at T1 block 5: NO-TAIL-LINK
  secondary, graded read at T1 block 20: NO-TAIL-LINK
  Nothing ships.
```

