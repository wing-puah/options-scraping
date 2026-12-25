# calendar_drift — per-era record

**Question.** Do the pre-FOMC drift (SPY's close-to-close return on scheduled FOMC decision days, 2012 on) and the turn of the month (the last session plus the first three of the next, 2009 on) still beat SPY's other days after publication, net of 2 bps a side?

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../../README.md) for why this folder exists.


## era v4 · inputs e7318a6 · sha 558da68 — recorded 2026-11-27
<!-- key era=v4 sha=558da68 inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 16:53)
run         2026-11-27 19:39:08 · git 558da68 (main, working tree dirty) · exit 3 (designed refusal) · 5.4s
command     python -m scripts.backtest_study.f1_selection.signal.calendar_drift --refresh
excerpt     refusal

```
     236 lines  2026-11-27 17:05  config/macro-events.yml
config/fomc-history.yml git blob: 0e8f84cfa1fff3c30795bc564ff685529f801807
SEAL: not applied — no flow signal, play or backtest row is read
cost 4 bps round trip (2 a side), charged COST/n per window day; cycle bootstrap 10000 draws, seed 20261127
transcription fixes to config/fomc-history.yml after the first report: none
GATES — refusals (GE, GB, GF)
  GE: SPY ends 2026-11-25, before the registration date 2026-11-27
REFUSED — GE: the SPY input check failed. Exit 3.
```


**No verdict yet: the first run refused at gate GE, as designed.** Nothing ships. The SPY file
fetched before the 2026-11-27 session ends on 2026-11-25. The registration requires data through
the registration date, so no return was computed. The graded run is owed after the 2026-11-27
close: rerun with `--refresh` after 16:30 New York time that day.

## era none · inputs 0a46a2b · sha 8a31992 — recorded 2026-12-10
<!-- key era=none sha=8a31992 inputs=0a46a2b -->

population  8,515 SPY · 313 fomc-history · 237 macro-events  (inputs dated 2026-11-27 17:05 … 2026-11-27 19:39)
run         2026-12-10 12:10:33 · git 8a31992 (main, working tree clean) · exit 0 · 2.5s
command     python -m scripts.backtest_study.f1_selection.signal.calendar_drift --refresh
excerpt     verdict

```
VERDICT
  GRADED: PF 118 decision days from 2012-01-01, TOM 214 month turns from 2009-01-01, through 2026-11-27; SPY sessions to 2026-12-09; 10000 cycle draw…
  >>> calendar_drift PF (SPY decision-day close-to-close return, net 2 bps a side, vs other days, 2012 on, Holm m=2): NULL <<<
  >>> calendar_drift TOM (SPY last session plus first three of the month, net 2 bps a side, vs other days, 2009 on, Holm m=2): NULL <<<
  >>> calendar_drift FORWARD (events after the registration date): PF STILL-OPEN TOM STILL-OPEN <<<
  STILL-PAYS needs the CI wholly above 0, a Holm-adjusted p below 0.05, and GL, GP
  and GV all passing. PRIOR lines are never graded.
  Nothing ships from this study (calendar_drift.md).
```


## era none · inputs c989e42 · sha e8626ed — recorded 2026-12-25
<!-- key era=none sha=e8626ed inputs=c989e42 -->

population  8,524 SPY · 313 fomc-history · 237 macro-events  (inputs dated 2026-11-27 17:05 … 2026-12-10 12:10)
run         2026-12-25 20:59:59 · git e8626ed (main, working tree clean) · exit 0 · 1.5s
command     python -m scripts.backtest_study.f1_selection.signal.calendar_drift
excerpt     verdict

```
VERDICT
  GRADED: PF 118 decision days from 2012-01-01, TOM 214 month turns from 2009-01-01, through 2026-11-27; SPY sessions to 2026-12-09; 10000 cycle draw…
  >>> calendar_drift PF (SPY decision-day close-to-close return, net 2 bps a side, vs other days, 2012 on, Holm m=2): NULL <<<
  >>> calendar_drift TOM (SPY last session plus first three of the month, net 2 bps a side, vs other days, 2009 on, Holm m=2): NULL <<<
  >>> calendar_drift FORWARD (events after the registration date): PF STILL-OPEN TOM STILL-OPEN <<<
  STILL-PAYS needs the CI wholly above 0, a Holm-adjusted p below 0.05, and GL, GP
  and GV all passing. PRIOR lines are never graded.
  Nothing ships from this study (calendar_drift.md).
```


## era none · inputs c989e42 · sha 79e087e — recorded 2026-12-26
<!-- key era=none sha=79e087e inputs=c989e42 -->

population  8,524 SPY · 313 fomc-history · 237 macro-events  (inputs dated 2026-11-27 17:05 … 2026-12-10 12:10)
run         2026-12-26 01:15:03 · git 79e087e (main, working tree clean) · exit 0 · 0.9s
command     python -m scripts.backtest_study.f1_selection.signal.calendar_drift
excerpt     verdict

```
VERDICT
  GRADED: PF 118 decision days from 2012-01-01, TOM 214 month turns from 2009-01-01, through 2026-11-27; SPY sessions to 2026-12-09; 10000 cycle draw…
  >>> calendar_drift PF (SPY decision-day close-to-close return, net 2 bps a side, vs other days, 2012 on, Holm m=2): NULL <<<
  >>> calendar_drift TOM (SPY last session plus first three of the month, net 2 bps a side, vs other days, 2009 on, Holm m=2): NULL <<<
  >>> calendar_drift FORWARD (events after the registration date): PF STILL-OPEN TOM STILL-OPEN <<<
  STILL-PAYS needs the CI wholly above 0, a Holm-adjusted p below 0.05, and GL, GP
  and GV all passing. PRIOR lines are never graded.
  Nothing ships from this study (calendar_drift.md).
```

