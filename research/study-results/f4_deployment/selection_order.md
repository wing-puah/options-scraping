# selection_order — per-era record

**Question.** account_sim's rejected picks outperformed its taken ones. Does a different BLIND entry-side ORDER of the same candidate set spend the scarce delta budget better — or was that read an artifact?

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../README.md) for why this folder exists.


## era v3 — recorded 2026-08-15
<!-- key era=v3 sha=53b7167 -->

population  1,926 results · 4,533 proxy · 11,836 analysis · 805 spy_vix_daily_full  (inputs dated 2026-08-15 12:38 … 2026-08-15 19:03)
run         2026-08-15 23:47:51 · git 53b7167 (main, working tree dirty) · exit 0 · 2.7s
command     python -m scripts.backtest_study.f4_deployment.selection_order
excerpt     verdict

```
VERDICT (PRIMARY dense episodes — grammar worded in the pre-registration)
  arms powered (G0):  none
  arms clearing all seven: none
  Best-powered arm reached 11 affected dates against a threshold of 25.
  CENSUS OBSERVATION, explicitly NOT a verdict upgrade: the reason the arms are
  under-powered is itself informative — each one changes only 7-14% of O0's
  taken positions, because on most contested dates the caps exclude the same
  picks whatever the order. That texture is what CAP-BOUND-NOT-ORDER-BOUND
  describes. It may NOT be recorded as that verdict: the label requires arms
  that CLEAR G0, and reading a blocked arm's shape as a conclusion is exactly
  the move the power stop exists to prevent. It is a carry-forward for a
  re-registration on a materially larger book, nothing more.
```

## era v4 · inputs dd4c8aa · sha d47e227 — recorded 2026-08-22
<!-- key era=v4 sha=d47e227 inputs=dd4c8aa -->

population  1,212 results · 2,967 proxy · 8,470 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-22 10:37 … 2026-08-22 18:08)
run         2026-08-22 20:13:34 · git d47e227 (main, working tree dirty) · exit 0 · 3.3s
command     python -m scripts.backtest_study.f4_deployment.selection_order
excerpt     verdict

```
VERDICT (PRIMARY dense episodes — grammar worded in the pre-registration)
  arms powered (G0):  none
  arms clearing all seven: none
  Best-powered arm reached 17 affected dates against a threshold of 25.
  CENSUS OBSERVATION, explicitly NOT a verdict upgrade: the reason the arms are
  under-powered is itself informative — each one changes only 7-14% of O0's
  taken positions, because on most contested dates the caps exclude the same
  picks whatever the order. That texture is what CAP-BOUND-NOT-ORDER-BOUND
  describes. It may NOT be recorded as that verdict: the label requires arms
  that CLEAR G0, and reading a blocked arm's shape as a conclusion is exactly
  the move the power floor exists to prevent. It is a carry-forward for a
  re-registration on a materially larger book, nothing more.
```


## era v4 · inputs 46cc19b · sha c841a01 — recorded 2026-08-24
<!-- key era=v4 sha=c841a01 inputs=46cc19b -->

population  280 results · 627 proxy · 1,146 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-24 17:09 … 2026-08-24 18:08)
run         2026-08-24 18:23:20 · git c841a01 (main, working tree dirty) · exit 0 · 2.1s
command     python -m scripts.backtest_study.f4_deployment.selection_order
excerpt     verdict

```
VERDICT (PRIMARY dense episodes — grammar worded in the pre-registration)
  arms powered (G0):  none
  arms clearing all seven: none
  Best-powered arm reached 20 affected dates against a threshold of 25.
  CENSUS OBSERVATION, explicitly NOT a verdict upgrade: the reason the arms are
  under-powered is itself informative — each one changes only 18%-27% of O0's
  taken positions (this run's measured range across the 4 ordering
  arms), because on most contested dates the caps exclude the same picks
  whatever the order. That
  texture is what CAP-BOUND-NOT-ORDER-BOUND describes. It may NOT be recorded
  as that verdict: the label requires arms that CLEAR G0, and reading a
  blocked arm's shape as a conclusion is exactly the move the power floor
```


## era v4 · inputs 44c76b5 · sha 25f3e27 — recorded 2026-08-27
<!-- key era=v4 sha=25f3e27 inputs=44c76b5 -->

population  485 results · 1,111 proxy · 1,893 analysis · 813 spy_vix_daily_full  (inputs dated 2026-08-27 11:31 … 2026-08-27 20:34)
run         2026-08-27 20:43:13 · git 25f3e27 (main, working tree dirty) · exit 0 · 4.5s
command     python -m scripts.backtest_study.f4_deployment.selection_order
excerpt     verdict

```
VERDICT (PRIMARY dense episodes — grammar worded in the pre-registration)
  arms powered (G0):  O1, O2, O3, O1b
  arms clearing all seven: none
  VERDICT: ORDERING-IS-NOISE — no arm separates from the O4 band. The adverse-ordering read from account_sim was an ARTIFACT of which picks the cap h…
```


## era v4 · inputs 1b1ba3c · sha e59356f — recorded 2026-09-04
<!-- key era=v4 sha=e59356f inputs=1b1ba3c -->

population  535 results · 1,303 proxy · 2,212 analysis · 819 spy_vix_daily_full  (inputs dated 2026-09-04 11:10 … 2026-09-04 20:31)
run         2026-09-04 20:47:13 · git e59356f (main, working tree dirty) · exit 0 · 4.5s
command     python -m scripts.backtest_study.f4_deployment.selection_order
excerpt     verdict

```
VERDICT (PRIMARY dense episodes — grammar worded in the pre-registration)
  arms powered (G0):  O1, O2, O3, O1b
  arms clearing all seven: none
  VERDICT: ORDERING-IS-NOISE — no arm separates from the O4 band. The adverse-ordering read from account_sim was an ARTIFACT of which picks the cap h…
```


## era v4 · inputs 271c4b5 · sha 8e9b6a7 — recorded 2026-09-20
<!-- key era=v4 sha=8e9b6a7 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-19 23:51:34 · git 8e9b6a7 (main, working tree clean) · exit 0 · 9.2s
command     python -m scripts.backtest_study.f4_deployment.selection_order
excerpt     verdict

```
VERDICT (PRIMARY dense episodes — grammar worded in the pre-registration)
  arms powered (G0):  O1, O2, O3, O1b
  arms clearing all seven: none
  VERDICT: ORDERING-IS-NOISE — no arm separates from the O4 band. The adverse-ordering read from account_sim was an ARTIFACT of which picks the cap h…
```


## era v4 · inputs 7373cdb · sha de5a6f3 — recorded 2026-09-28
<!-- key era=v4 sha=de5a6f3 inputs=7373cdb -->

population  1,012 results · 2,029 proxy · 3,346 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-27 15:57 … 2026-09-28 12:45)
run         2026-09-28 14:14:06 · git de5a6f3 (main, working tree dirty) · exit 0 · 9.9s
command     python -m scripts.backtest_study.f4_deployment.selection_order
excerpt     verdict

```
VERDICT (PRIMARY dense episodes — grammar worded in the pre-registration)
  arms powered (G0):  O1, O2, O3, O1b
  arms clearing all seven: none
  VERDICT: ORDERING-IS-NOISE — no arm separates from the O4 band. The adverse-ordering read from account_sim was an ARTIFACT of which picks the cap h…
```


## era v4 · inputs 61bda3a · sha dc9defa — recorded 2026-10-26
<!-- key era=v4 sha=dc9defa inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 21:05:46 · git dc9defa (main, working tree dirty) · exit 0 · 21.5s
command     python -m scripts.backtest_study.f4_deployment.selection_order
excerpt     verdict

```
VERDICT (PRIMARY dense episodes — grammar worded in the pre-registration)
  arms powered (G0):  O1, O2, O3, O1b
  arms clearing all seven: none
  VERDICT: ORDERING-IS-NOISE — no arm separates from the O4 band. The adverse-ordering read from account_sim was an ARTIFACT of which picks the cap h…
```


## era v4 · inputs e7318a6 · sha f04686e — recorded 2026-11-27
<!-- key era=v4 sha=f04686e inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:42:58 · git f04686e (main, working tree clean) · exit 0 · 6.1s
command     python -m scripts.backtest_study.f4_deployment.selection_order
excerpt     verdict

```
VERDICT (PRIMARY dense episodes — grammar worded in the pre-registration)
  arms powered (G0):  O1, O2, O3, O1b
  arms clearing all seven: O3
  VERDICT: ORDERING-MATTERS — O3 clears all seven. CANDIDATE, NOT a ship: queues an independent-window confirmation, after which the ordering may be …
```


## era v4 · inputs 2f409ba · sha 78dbb6d — recorded 2026-12-25
<!-- key era=v4 sha=78dbb6d inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 23:43:22 · git 78dbb6d (main, working tree clean) · exit 0 · 11.1s
command     python -m scripts.backtest_study.f4_deployment.selection_order
excerpt     verdict

```
VERDICT (PRIMARY dense episodes — grammar worded in the pre-registration)
  arms powered (G0):  O1, O2, O3, O1b
  arms clearing all seven: none
  VERDICT: ORDERING-IS-NOISE — no arm separates from the O4 band. The adverse-ordering read from account_sim was an ARTIFACT of which picks the cap h…
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:47:38 · git 79e087e (main, working tree dirty) · exit 0 · 6.7s
command     python -m scripts.backtest_study.f4_deployment.selection_order
excerpt     verdict

```
VERDICT (PRIMARY dense episodes — grammar worded in the pre-registration)
  arms powered (G0):  O1, O2, O3, O1b
  arms clearing all seven: none
  VERDICT: ORDERING-IS-NOISE — no arm separates from the O4 band. The adverse-ordering read from account_sim was an ARTIFACT of which picks the cap h…
```

