# weak_close_reversal — per-era record

**Question.** After SPY, QQQ or IWM closes in the bottom fifth of its day's range (IBS at or below 0.20), is its next close-to-close return higher than on that ETF's other sessions, net of 2 bps a side, on signal sessions 2013-05-13 to 2026-12-22, after the 2013 paper's sample?

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../../README.md) for why this folder exists.


## era none · inputs 4fda8cd · sha b3cac1f — recorded 2026-12-24
<!-- key era=none sha=b3cac1f inputs=4fda8cd -->

population  8,534 SPY · 6,992 QQQ · 6,684 IWM · 6,679 SMH  (inputs dated 2026-12-24 15:23)
run         2026-12-24 16:10:38 · git b3cac1f (main, working tree clean) · exit 0 · 82.8s
command     python -m scripts.backtest_study.f1_selection.signal.weak_close_reversal
excerpt     verdict

```
VERDICT
  gates failed: none (GL, GP and GR are read only when the interval is above zero)
  graded Delta +8.49 bps  CI95 [-2.39 bps, +20.06 bps]  p 0.1288  (1891 events, 8384 other)
  VOL-SCALED Delta +0.0509 sigma  CI95 [-0.0353 sigma, +0.1381 sigma]  p 0.2466  (1891 events, 8384 other)
  C verdict: UNDERPOWERED
  FORWARD verdict: STILL-OPEN
>>> weak_close_reversal C (SPY, QQQ and IWM next-session return after IBS <= 0.20, close to close, net 2 bps a side, vs other sessions, signals 2013-…
>>> weak_close_reversal FORWARD (signal sessions from 2026-12-23, confidence sequence): STILL-OPEN <<<
  The best word this study can print is not a confirmation: a public audit has read this window.
  Clock C needs the close it trades at; it is not shown to be executable.
  Nothing ships from this study (weak_close_reversal.md).
```


## era none · inputs 4fda8cd · sha e8626ed — recorded 2026-12-25
<!-- key era=none sha=e8626ed inputs=4fda8cd -->

population  8,534 SPY · 6,992 QQQ · 6,684 IWM · 6,679 SMH  (inputs dated 2026-12-24 15:23)
run         2026-12-25 21:08:45 · git e8626ed (main, working tree clean) · exit 0 · 131.1s
command     python -m scripts.backtest_study.f1_selection.signal.weak_close_reversal
excerpt     verdict

```
VERDICT
  gates failed: none (GL, GP and GR are read only when the interval is above zero)
  graded Delta +8.49 bps  CI95 [-2.39 bps, +20.06 bps]  p 0.1288  (1891 events, 8384 other)
  VOL-SCALED Delta +0.0509 sigma  CI95 [-0.0353 sigma, +0.1381 sigma]  p 0.2466  (1891 events, 8384 other)
  C verdict: UNDERPOWERED
  FORWARD verdict: STILL-OPEN
>>> weak_close_reversal C (SPY, QQQ and IWM next-session return after IBS <= 0.20, close to close, net 2 bps a side, vs other sessions, signals 2013-…
>>> weak_close_reversal FORWARD (signal sessions from 2026-12-23, confidence sequence): STILL-OPEN <<<
  The best word this study can print is not a confirmation: a public audit has read this window.
  Clock C needs the close it trades at; it is not shown to be executable.
  Nothing ships from this study (weak_close_reversal.md).
```


## era none · inputs 4fda8cd · sha 79e087e — recorded 2026-12-26
<!-- key era=none sha=79e087e inputs=4fda8cd -->

population  8,534 SPY · 6,992 QQQ · 6,684 IWM · 6,679 SMH  (inputs dated 2026-12-24 15:23)
run         2026-12-26 01:19:47 · git 79e087e (main, working tree clean) · exit 0 · 78.1s
command     python -m scripts.backtest_study.f1_selection.signal.weak_close_reversal
excerpt     verdict

```
VERDICT
  gates failed: none (GL, GP and GR are read only when the interval is above zero)
  graded Delta +8.49 bps  CI95 [-2.39 bps, +20.06 bps]  p 0.1288  (1891 events, 8384 other)
  VOL-SCALED Delta +0.0509 sigma  CI95 [-0.0353 sigma, +0.1381 sigma]  p 0.2466  (1891 events, 8384 other)
  C verdict: UNDERPOWERED
  FORWARD verdict: STILL-OPEN
>>> weak_close_reversal C (SPY, QQQ and IWM next-session return after IBS <= 0.20, close to close, net 2 bps a side, vs other sessions, signals 2013-…
>>> weak_close_reversal FORWARD (signal sessions from 2026-12-23, confidence sequence): STILL-OPEN <<<
  The best word this study can print is not a confirmation: a public audit has read this window.
  Clock C needs the close it trades at; it is not shown to be executable.
  Nothing ships from this study (weak_close_reversal.md).
```

