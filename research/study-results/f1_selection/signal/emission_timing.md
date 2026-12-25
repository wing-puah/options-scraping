# emission_timing — per-era record

**Question.** Does entry TIMING carry risk the columns never saw: the same (ticker, structure) re-emitted across consecutive analysis dates (am I late?), and a fill delayed 1-3 sessions past the signal (does the edge decay?)?

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../../README.md) for why this folder exists.


## era v3 · inputs cd647ce · sha bfcd512 — recorded 2026-08-19
<!-- key era=v3 sha=bfcd512 inputs=cd647ce -->

population  1,926 results · 4,533 proxy · 11,836 analysis · 807 spy_vix_daily_full  (inputs dated 2026-08-15 19:03 … 2026-08-19 11:10)
run         2026-08-19 17:10:53 · git bfcd512 (main, working tree dirty) · exit 0 · 15.0s
command     python -m scripts.backtest_study.f1_selection.signal.emission_timing
excerpt     matched

```
G3 — NO-DAY-0-MOVE ASSERTION (runs first; it is a guard, not a report)
  not license a tercile read. A cell under the floor is POWER-STOPPED: its n prints and
  MISSING   n=  73 /  16 dates  POWER-STOPPED (census only)
G2 — SIZING CENSUS (contracts per lag; NO dollar figure is quoted across lags, anywhere)
    POWER-STOPPED (floor 25 dates) — census only, no criterion evaluated.
```


## era v4 · inputs dd4c8aa · sha d47e227 — recorded 2026-08-22
<!-- key era=v4 sha=d47e227 inputs=dd4c8aa -->

population  1,212 results · 2,967 proxy · 8,470 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-22 10:37 … 2026-08-22 18:08)
run         2026-08-22 20:18:04 · git d47e227 (main, working tree dirty) · exit 0 · 10.9s
command     python -m scripts.backtest_study.f1_selection.signal.emission_timing
excerpt     matched

```
G3 — NO-DAY-0-MOVE ASSERTION (runs first; it is a guard, not a report)
G2 — SIZING CENSUS (contracts per lag; NO dollar figure is quoted across lags, anywhere)
```


## era v4 · inputs 46cc19b · sha c841a01 — recorded 2026-08-24
<!-- key era=v4 sha=c841a01 inputs=46cc19b -->

population  280 results · 627 proxy · 1,146 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-24 17:09 … 2026-08-24 18:08)
run         2026-08-24 18:20:28 · git c841a01 (main, working tree dirty) · exit 0 · 7.2s
command     python -m scripts.backtest_study.f1_selection.signal.emission_timing
excerpt     matched

```
G3 — NO-DAY-0-MOVE ASSERTION (runs first; it is a guard, not a report)
G2 — SIZING CENSUS (contracts per lag; NO dollar figure is quoted across lags, anywhere)
```


## era v4 · inputs 44c76b5 · sha 25f3e27 — recorded 2026-08-27
<!-- key era=v4 sha=25f3e27 inputs=44c76b5 -->

population  485 results · 1,111 proxy · 1,893 analysis · 813 spy_vix_daily_full  (inputs dated 2026-08-27 11:31 … 2026-08-27 20:34)
run         2026-08-27 20:36:42 · git 25f3e27 (main, working tree dirty) · exit 0 · 12.2s
command     python -m scripts.backtest_study.f1_selection.signal.emission_timing
excerpt     matched

```
G3 — NO-DAY-0-MOVE ASSERTION (runs first; it is a guard, not a report)
G2 — SIZING CENSUS (contracts per lag; NO dollar figure is quoted across lags, anywhere)
```


## era v4 · inputs 1b1ba3c · sha e59356f — recorded 2026-09-04
<!-- key era=v4 sha=e59356f inputs=1b1ba3c -->

population  535 results · 1,303 proxy · 2,212 analysis · 819 spy_vix_daily_full  (inputs dated 2026-09-04 11:10 … 2026-09-04 20:31)
run         2026-09-04 20:35:43 · git e59356f (main, working tree clean) · exit 0 · 13.1s
command     python -m scripts.backtest_study.f1_selection.signal.emission_timing
excerpt     matched

```
G3 — NO-DAY-0-MOVE ASSERTION (runs first; it is a guard, not a report)
G2 — SIZING CENSUS (contracts per lag; NO dollar figure is quoted across lags, anywhere)
```


## era v4 · inputs 271c4b5 · sha 8e9b6a7 — recorded 2026-09-20
<!-- key era=v4 sha=8e9b6a7 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-19 23:26:00 · git 8e9b6a7 (main, working tree clean) · exit 0 · 24.6s
command     python -m scripts.backtest_study.f1_selection.signal.emission_timing
excerpt     matched

```
G3 — NO-DAY-0-MOVE ASSERTION (runs first; it is a guard, not a report)
G2 — SIZING CENSUS (contracts per lag; NO dollar figure is quoted across lags, anywhere)
```


## era v4 · inputs 7373cdb · sha de5a6f3 — recorded 2026-09-28
<!-- key era=v4 sha=de5a6f3 inputs=7373cdb -->

population  1,012 results · 2,029 proxy · 3,346 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-27 15:57 … 2026-09-28 12:45)
run         2026-09-28 14:19:14 · git de5a6f3 (main, working tree dirty) · exit 0 · 31.4s
command     python -m scripts.backtest_study.f1_selection.signal.emission_timing
excerpt     verdict

```
VERDICTS (worded in the pre-registration; nothing here is a ship)
  ARM P: NULL (no persistence effect) — no cell separates repeats from firsts
  ARM L: LAG-TOLERANT (PUBLISHABLE OPERATIONAL FINDING) — no lag in {1,2,3} separates from
      L=0 under the conjunction: THE SIGNAL DOES NOT DECAY WITHIN THREE SESSIONS. A missed
      same-day fill is not a lost trade. This is a finding in its own right, not a null.
  Worst-decile reads are FORBIDDEN as criteria by the registration (the 2026-08-13
  nine-date decile wall) and are not computed anywhere in this study.
  No annualised figure, Sharpe, or time-to-recover is printed above, by design.
```


## era v4 · inputs 61bda3a · sha 3dae88d — recorded 2026-10-26
<!-- key era=v4 sha=3dae88d inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 19:36:59 · git 3dae88d (main, working tree dirty) · exit 0 · 106.3s
command     python -m scripts.backtest_study.f1_selection.signal.emission_timing
excerpt     verdict

```
VERDICTS (worded in the pre-registration; nothing here is a ship)
  ARM P: NULL (no persistence effect) — no cell separates repeats from firsts
  ARM L: STALE-ENTRY-PENALTY (CANDIDATE, NOT A SHIP) — a lag reliably loses under the full
      conjunction; proposes a candidate INTAKE rule (fill same session), queued for an
      independent-window confirmation
  Worst-decile reads are FORBIDDEN as criteria by the registration (the 2026-08-13
  nine-date decile wall) and are not computed anywhere in this study.
  No annualised figure, Sharpe, or time-to-recover is printed above, by design.
```


## era v4 · inputs 2f45ae6 · sha 436c8f7 — recorded 2026-11-26
<!-- key era=v4 sha=436c8f7 inputs=2f45ae6 -->

population  1,214 results · 2,286 proxy · 3,826 analysis · 878 spy_vix_daily_full · 703 BaselineDaily  (inputs dated 2026-11-26 11:38 … 2026-11-26 14:01)
run         2026-11-26 15:11:04 · git 436c8f7 (main, working tree clean) · exit 0 · 19.7s
command     python -m scripts.backtest_study.f1_selection.signal.emission_timing
excerpt     verdict

```
VERDICTS (worded in the pre-registration; nothing here is a ship)
  ARM P: NULL (no persistence effect) — no cell separates repeats from firsts
  ARM L: STALE-ENTRY-PENALTY (CANDIDATE, NOT A SHIP) — a lag reliably loses under the full
      conjunction; proposes a candidate INTAKE rule (fill same session), queued for an
      independent-window confirmation
  Worst-decile reads are FORBIDDEN as criteria by the registration (the 2026-08-13
  nine-date decile wall) and are not computed anywhere in this study.
  No annualised figure, Sharpe, or time-to-recover is printed above, by design.
```


## era v4 · inputs e7318a6 · sha f04686e — recorded 2026-11-27
<!-- key era=v4 sha=f04686e inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:21:37 · git f04686e (main, working tree clean) · exit 0 · 21.0s
command     python -m scripts.backtest_study.f1_selection.signal.emission_timing
excerpt     verdict

```
VERDICTS (worded in the pre-registration; nothing here is a ship)
  ARM P: NULL (no persistence effect) — no cell separates repeats from firsts
  ARM L: STALE-ENTRY-PENALTY (CANDIDATE, NOT A SHIP) — a lag reliably loses under the full
      conjunction; proposes a candidate INTAKE rule (fill same session), queued for an
      independent-window confirmation
  Worst-decile reads are FORBIDDEN as criteria by the registration (the 2026-08-13
  nine-date decile wall) and are not computed anywhere in this study.
  No annualised figure, Sharpe, or time-to-recover is printed above, by design.
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 21:00:58 · git e8626ed (main, working tree clean) · exit 0 · 38.6s
command     python -m scripts.backtest_study.f1_selection.signal.emission_timing
excerpt     verdict

```
VERDICTS (worded in the pre-registration; nothing here is a ship)
  ARM P: NULL (no persistence effect) — no cell separates repeats from firsts
  ARM L: STALE-ENTRY-PENALTY (CANDIDATE, NOT A SHIP) — a lag reliably loses under the full
      conjunction; proposes a candidate INTAKE rule (fill same session), queued for an
      independent-window confirmation
  Worst-decile reads are FORBIDDEN as criteria by the registration (the 2026-08-13
  nine-date decile wall) and are not computed anywhere in this study.
  No annualised figure, Sharpe, or time-to-recover is printed above, by design.
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:15:36 · git 79e087e (main, working tree clean) · exit 0 · 22.4s
command     python -m scripts.backtest_study.f1_selection.signal.emission_timing
excerpt     verdict

```
VERDICTS (worded in the pre-registration; nothing here is a ship)
  ARM P: NULL (no persistence effect) — no cell separates repeats from firsts
  ARM L: STALE-ENTRY-PENALTY (CANDIDATE, NOT A SHIP) — a lag reliably loses under the full
      conjunction; proposes a candidate INTAKE rule (fill same session), queued for an
      independent-window confirmation
  Worst-decile reads are FORBIDDEN as criteria by the registration (the 2026-08-13
  nine-date decile wall) and are not computed anywhere in this study.
  No annualised figure, Sharpe, or time-to-recover is printed above, by design.
```

