# dip_buy — per-era record

**Question.** Among non-vetoed Tier A/B positions, is meanR higher when SPY closed below its 50-day SMA on the signal date than when it closed above? Picked post hoc from 28 rules, so only signal dates from the holdout seal's start are graded.

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../../README.md) for why this folder exists.


## era v4 · inputs 4b1c61f · sha f59b776 — recorded 2026-10-12
<!-- key era=v4 sha=f59b776 inputs=4b1c61f -->

population  1,020 results · 2,021 proxy · 3,417 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-28 12:45 … 2026-10-06 23:39)
run         2026-10-12 20:26:14 · git f59b776 (main, working tree dirty) · exit 0 · 3.0s
command     python -m scripts.backtest_study.f1_selection.regime.dip_buy
excerpt     verdict

```
VERDICT
  In-sample v4 and v3: post hoc context only. They carry no verdict.
  forward below arm: 0 of 30 dates, 0 of 60 positions
  forward above arm: 0 of 30 dates, 0 of 60 positions
  >>> dip_buy PRIMARY (forward, Tier A+B, below - above): STILL-OPEN <<<
  STILL-OPEN because the forward dates are sealed and no arm has reached its floor.
  The verdict of record is the first run printing a token other than STILL-OPEN; later runs are descriptive (dip_buy.md).
  Nothing ships from this study. A forward SUPPORTED lets the operator consider a deployment-rules change.
```


## era v4 · inputs 75061b4 · sha d55d1cb — recorded 2026-10-21
<!-- key era=v4 sha=d55d1cb inputs=75061b4 -->

population  1,103 results · 2,142 proxy · 3,546 analysis · 852 spy_vix_daily_full  (inputs dated 2026-10-21 14:30 … 2026-10-21 14:48)
run         2026-10-21 14:48:11 · git d55d1cb (main, working tree clean) · exit 0 · 2.7s
command     python -m scripts.backtest_study.f1_selection.regime.dip_buy
excerpt     verdict

```
VERDICT
  In-sample v4 and v3: post hoc context only. They carry no verdict.
  forward below arm: 0 of 30 dates, 0 of 60 positions
  forward above arm: 0 of 30 dates, 0 of 60 positions
  >>> dip_buy PRIMARY (forward, Tier A+B, below - above): STILL-OPEN <<<
  STILL-OPEN because the forward dates are sealed and no arm has reached its floor.
  The verdict of record is the first run printing a token other than STILL-OPEN; later runs are descriptive (dip_buy.md).
  Nothing ships from this study. A forward SUPPORTED lets the operator consider a deployment-rules change.
```


## era v4 · inputs 61bda3a · sha 3dae88d — recorded 2026-10-26
<!-- key era=v4 sha=3dae88d inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 19:09:16 · git 3dae88d (main, working tree dirty) · exit 0 · 8.9s
command     python -m scripts.backtest_study.f1_selection.regime.dip_buy
excerpt     verdict

```
VERDICT
  In-sample v4 and v3: post hoc context only. They carry no verdict.
  forward below arm: 0 of 30 dates, 0 of 60 positions
  forward above arm: 0 of 30 dates, 0 of 60 positions
  >>> dip_buy PRIMARY (forward, Tier A+B, below - above): STILL-OPEN <<<
  STILL-OPEN because the forward dates are sealed and no arm has reached its floor.
  The verdict of record is the first run printing a token other than STILL-OPEN; later runs are descriptive (dip_buy.md).
  Nothing ships from this study. A forward SUPPORTED lets the operator consider a deployment-rules change.
```


## era v4 · inputs 2f45ae6 · sha 436c8f7 — recorded 2026-11-26
<!-- key era=v4 sha=436c8f7 inputs=2f45ae6 -->

population  1,214 results · 2,286 proxy · 3,826 analysis · 878 spy_vix_daily_full · 703 BaselineDaily  (inputs dated 2026-11-26 11:38 … 2026-11-26 14:01)
run         2026-11-26 15:09:17 · git 436c8f7 (main, working tree clean) · exit 0 · 1.7s
command     python -m scripts.backtest_study.f1_selection.regime.dip_buy
excerpt     verdict

```
VERDICT
  In-sample v4 and v3: post hoc context only. They carry no verdict.
  forward below arm: 14 of 30 dates, 26 of 60 positions
  forward above arm: 19 of 30 dates, 52 of 60 positions
  >>> dip_buy PRIMARY (forward, Tier A+B, below - above): STILL-OPEN <<<
  The verdict of record is the first run printing a token other than STILL-OPEN; later runs are descriptive (dip_buy.md).
  Nothing ships from this study. A forward SUPPORTED lets the operator consider a deployment-rules change.
```


## era v4 · inputs e7318a6 · sha 49ea5c9 — recorded 2026-11-27
<!-- key era=v4 sha=49ea5c9 inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:15:54 · git 49ea5c9 (main, working tree dirty) · exit 0 · 1.8s
command     python -m scripts.backtest_study.f1_selection.regime.dip_buy
excerpt     verdict

```
VERDICT
  In-sample v4 and v3: post hoc context only. They carry no verdict.
  forward below arm: 14 of 30 dates, 27 of 60 positions
  forward above arm: 19 of 30 dates, 57 of 60 positions
  >>> dip_buy PRIMARY (forward, Tier A+B, below - above): STILL-OPEN <<<
  The verdict of record is the first run printing a token other than STILL-OPEN; later runs are descriptive (dip_buy.md).
  Nothing ships from this study. A forward SUPPORTED lets the operator consider a deployment-rules change.
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 20:57:19 · git e8626ed (main, working tree clean) · exit 0 · 2.7s
command     python -m scripts.backtest_study.f1_selection.regime.dip_buy
excerpt     verdict

```
VERDICT
  In-sample v4 and v3: post hoc context only. They carry no verdict.
  forward below arm: 26 of 30 dates, 55 of 60 positions
  forward above arm: 19 of 30 dates, 60 of 60 positions
  >>> dip_buy PRIMARY (forward, Tier A+B, below - above): STILL-OPEN <<<
  The verdict of record is the first run printing a token other than STILL-OPEN; later runs are descriptive (dip_buy.md).
  Nothing ships from this study. A forward SUPPORTED lets the operator consider a deployment-rules change.
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:13:21 · git 79e087e (main, working tree clean) · exit 0 · 1.7s
command     python -m scripts.backtest_study.f1_selection.regime.dip_buy
excerpt     verdict

```
VERDICT
  In-sample v4 and v3: post hoc context only. They carry no verdict.
  forward below arm: 26 of 30 dates, 55 of 60 positions
  forward above arm: 19 of 30 dates, 61 of 60 positions
  >>> dip_buy PRIMARY (forward, Tier A+B, below - above): STILL-OPEN <<<
  The verdict of record is the first run printing a token other than STILL-OPEN; later runs are descriptive (dip_buy.md).
  Nothing ships from this study. A forward SUPPORTED lets the operator consider a deployment-rules change.
```

