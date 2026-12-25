# position_cap_replay — per-era record

**Question.** The deploy card caps open positions at three while the stop is $1,000. Replayed as the card applies it, on a $13,000 account with a $1,000 budget and stop, does that account stay inside ruin_bound's five risk limits, on signal dates before 2026-08-12?

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../README.md) for why this folder exists.


## era v4 · inputs b3c38af · sha 95e180b — recorded 2026-12-24
<!-- key era=v4 sha=95e180b inputs=b3c38af -->

population  1,254 results · 2,315 proxy · 3,902 analysis · 898 spy_vix_daily_full · 721 BaselineDaily  (inputs dated 2026-12-10 13:03 … 2026-12-24 11:20)
run         2026-12-24 22:47:28 · git 95e180b (main, working tree clean) · exit 0 · 169.6s
command     python -m scripts.backtest_study.f4_deployment.position_cap_replay
excerpt     verdict

```
VERDICT
  C3 ($13,000, $1,000 budget and stop, at most 3 open, one per ticker): >>> DOES NOT MEET THE BOUNDS <<<
  >>> DRAWDOWN READING: RELIABLE; B2 not calibrated; B5 not calibrated <<<
  The second line says how far the drawdown and ruin clauses (B1, B3, B4)
  can be trusted on simulated books. Cite the two lines together.
  Each rate comes from 200 simulated histories on PRIMARY alone:
  false-fail 15.0% (95% interval 11% to 21%); false-pass 34.0% (95% interval 28% to 41%).
  One history, resampled. It is not a statement about future markets.
  A reading for the operator: the card and the cap are unchanged.
  run time 169s
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 23:17:03 · git e8626ed (main, working tree clean) · exit 0 · 127.8s
command     python -m scripts.backtest_study.f4_deployment.position_cap_replay
excerpt     verdict

```
VERDICT
  C3 ($13,000, $1,000 budget and stop, at most 3 open, one per ticker): >>> DOES NOT MEET THE BOUNDS <<<
  >>> DRAWDOWN READING: RELIABLE; B2 not calibrated; B5 not calibrated <<<
  The second line says how far the drawdown and ruin clauses (B1, B3, B4)
  can be trusted on simulated books. Cite the two lines together.
  Each rate comes from 200 simulated histories on PRIMARY alone:
  false-fail 15.0% (95% interval 11% to 21%); false-pass 34.0% (95% interval 28% to 41%).
  One history, resampled. It is not a statement about future markets.
  A reading for the operator: the card and the cap are unchanged.
  run time 127s
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:38:51 · git 79e087e (main, working tree clean) · exit 0 · 57.0s
command     python -m scripts.backtest_study.f4_deployment.position_cap_replay
excerpt     verdict

```
VERDICT
  C3 ($13,000, $1,000 budget and stop, at most 3 open, one per ticker): >>> DOES NOT MEET THE BOUNDS <<<
  >>> DRAWDOWN READING: RELIABLE; B2 not calibrated; B5 not calibrated <<<
  The second line says how far the drawdown and ruin clauses (B1, B3, B4)
  can be trusted on simulated books. Cite the two lines together.
  Each rate comes from 200 simulated histories on PRIMARY alone:
  false-fail 15.0% (95% interval 11% to 21%); false-pass 34.0% (95% interval 28% to 41%).
  One history, resampled. It is not a statement about future markets.
  A reading for the operator: the card and the cap are unchanged.
  run time 57s
```

