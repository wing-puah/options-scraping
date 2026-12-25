# pbo_ledger — per-era record

**Question.** The feasibility plan's trial ledger scored more than 70 account-sizing configurations against the 25% drawdown bar on one path. How likely is it that the one chosen as best, in particular (R, F2, $500), was luck?

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../README.md) for why this folder exists.


## era v4 · inputs 4b1c61f · sha 89bf4e4 — recorded 2026-10-07
<!-- key era=v4 sha=89bf4e4 inputs=4b1c61f -->

population  1,020 results · 2,021 proxy · 3,417 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-28 12:45 … 2026-10-06 23:39)
run         2026-10-07 20:04:24 · git 89bf4e4 (main, working tree dirty) · exit 0 · 188.7s
command     python -m scripts.backtest_study.f4_deployment.pbo_ledger
excerpt     tail

```
  PRIMARY | ledger + ticker-cap + F3   N=63  PBO[total] 47.0%  PBO[maxdd] 0.2%  PBO[meanR] 33.6%  PBO[bar] 23.8%
  SECONDARY | ledger                   N=51  PBO[total] 71.5%  PBO[maxdd] 0.0%  PBO[meanR] 58.2%  PBO[bar] 40.6%
  SECONDARY | ledger + ticker-cap      N=59  PBO[total] 55.7%  PBO[maxdd] 0.0%  PBO[meanR] 47.5%  PBO[bar] 29.0%
  SECONDARY | ledger + ticker-cap + F3 N=63  PBO[total] 35.0%  PBO[maxdd] 0.0%  PBO[meanR] 33.9%  PBO[bar] 15.5%
  Caveats: one market path; CSCV assumes the S blocks are exchangeable,
  which serial dependence in open positions strains; many configurations
  differ by one knob, so their series are correlated and the effective N is
  smaller than the count. Nothing in this report is a shippable rule.
```


## era v4 · inputs 61bda3a · sha 3dae88d — recorded 2026-10-26
<!-- key era=v4 sha=3dae88d inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 19:19:23 · git 3dae88d (main, working tree dirty) · exit 0 · 1431.2s
command     python -m scripts.backtest_study.f4_deployment.pbo_ledger
excerpt     tail

```
  PRIMARY | ledger + ticker-cap + F3   N=61  PBO[total] 64.3%  PBO[maxdd] 0.4%  PBO[meanR] 60.8%  PBO[bar] 61.4%
  SECONDARY | ledger                   N=50  PBO[total] 51.0%  PBO[maxdd] 0.2%  PBO[meanR] 48.4%  PBO[bar] 31.3%
  SECONDARY | ledger + ticker-cap      N=58  PBO[total] 55.1%  PBO[maxdd] 0.1%  PBO[meanR] 31.0%  PBO[bar] 31.9%
  SECONDARY | ledger + ticker-cap + F3 N=62  PBO[total] 55.4%  PBO[maxdd] 0.1%  PBO[meanR] 30.3%  PBO[bar] 33.7%
  Caveats: one market path; CSCV assumes the S blocks are exchangeable,
  which serial dependence in open positions strains; many configurations
  differ by one knob, so their series are correlated and the effective N is
  smaller than the count. Nothing in this report is a shippable rule.
```


## era v4 · inputs e7318a6 · sha f04686e — recorded 2026-11-27
<!-- key era=v4 sha=f04686e inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:45:58 · git f04686e (main, working tree clean) · exit 0 · 202.1s
command     python -m scripts.backtest_study.f4_deployment.pbo_ledger
excerpt     tail

```
  PRIMARY | ledger + ticker-cap + F3   N=62  PBO[total] 70.4%  PBO[maxdd] 1.8%  PBO[meanR] 51.1%  PBO[bar] 44.7%
  SECONDARY | ledger                   N=51  PBO[total] 53.8%  PBO[maxdd] 0.3%  PBO[meanR] 42.6%  PBO[bar] 16.6%
  SECONDARY | ledger + ticker-cap      N=59  PBO[total] 49.5%  PBO[maxdd] 0.5%  PBO[meanR] 27.2%  PBO[bar] 18.2%
  SECONDARY | ledger + ticker-cap + F3 N=63  PBO[total] 51.1%  PBO[maxdd] 0.5%  PBO[meanR] 26.1%  PBO[bar] 20.2%
  Caveats: one market path; CSCV assumes the S blocks are exchangeable,
  which serial dependence in open positions strains; many configurations
  differ by one knob, so their series are correlated and the effective N is
  smaller than the count. Nothing in this report is a shippable rule.
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 23:11:07 · git e8626ed (main, working tree clean) · exit 0 · 301.7s
command     python -m scripts.backtest_study.f4_deployment.pbo_ledger
excerpt     tail

```
  PRIMARY | ledger + ticker-cap + F3   N=62  PBO[total] 86.9%  PBO[maxdd] 0.4%  PBO[meanR] 49.4%  PBO[bar] 47.1%
  SECONDARY | ledger                   N=51  PBO[total] 75.6%  PBO[maxdd] 0.1%  PBO[meanR] 50.1%  PBO[bar] 23.2%
  SECONDARY | ledger + ticker-cap      N=59  PBO[total] 66.9%  PBO[maxdd] 0.2%  PBO[meanR] 31.7%  PBO[bar] 24.6%
  SECONDARY | ledger + ticker-cap + F3 N=63  PBO[total] 66.1%  PBO[maxdd] 0.2%  PBO[meanR] 30.3%  PBO[bar] 23.8%
  Caveats: one market path; CSCV assumes the S blocks are exchangeable,
  which serial dependence in open positions strains; many configurations
  differ by one knob, so their series are correlated and the effective N is
  smaller than the count. Nothing in this report is a shippable rule.
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:34:57 · git 79e087e (main, working tree clean) · exit 0 · 201.0s
command     python -m scripts.backtest_study.f4_deployment.pbo_ledger
excerpt     tail

```
  PRIMARY | ledger + ticker-cap + F3   N=62  PBO[total] 86.9%  PBO[maxdd] 0.4%  PBO[meanR] 49.3%  PBO[bar] 47.1%
  SECONDARY | ledger                   N=51  PBO[total] 75.4%  PBO[maxdd] 0.1%  PBO[meanR] 50.1%  PBO[bar] 23.1%
  SECONDARY | ledger + ticker-cap      N=59  PBO[total] 66.8%  PBO[maxdd] 0.2%  PBO[meanR] 31.7%  PBO[bar] 24.6%
  SECONDARY | ledger + ticker-cap + F3 N=63  PBO[total] 65.9%  PBO[maxdd] 0.2%  PBO[meanR] 30.3%  PBO[bar] 23.7%
  Caveats: one market path; CSCV assumes the S blocks are exchangeable,
  which serial dependence in open positions strains; many configurations
  differ by one knob, so their series are correlated and the effective N is
  smaller than the count. Nothing in this report is a shippable rule.
```

