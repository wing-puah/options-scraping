# regime_gap_reread — per-era record

**Question.** Numbers only, no interpretation: build the pooled book and print the report.

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../../README.md) for why this folder exists.


## era v3 — recorded 2026-08-15
<!-- key era=v3 sha=53b7167 -->

population  1,926 results · 4,533 proxy · 11,836 analysis · 805 spy_vix_daily_full  (inputs dated 2026-08-15 12:38 … 2026-08-15 19:03)
run         2026-08-15 23:45:44 · git 53b7167 (main, working tree dirty) · exit 0 · 1.8s
command     python -m scripts.backtest_study.f1_selection.regime.regime_gap_reread
excerpt     tail

```
    |delta| vs mfe_pct | side=debit                         n=  566  rho= 0.1931  p= 0.0000
    |delta| vs mae_pct | side=debit                         n=  566  rho=-0.1794  p= 0.0000
5c. real-priced bull_put iv_skew vs realized — all rows
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, all n=   78  rho= 0.2321  p= 0.0409
5c. real-priced bull_put iv_skew vs realized — post-13c
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, post-13c n=   53  rho=-0.0219  p= 0.8761
5d. bear_put_spread x iv_spread vs mae_pct — pooled (continuity check of Tier-C rule)
    iv_spread vs mae_pct | bear_put_spread, pooled          n=  380  rho=-0.2149  p= 0.0000
```

## era v4 · inputs dd4c8aa · sha d47e227 — recorded 2026-08-22
<!-- key era=v4 sha=d47e227 inputs=dd4c8aa -->

population  1,212 results · 2,967 proxy · 8,470 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-22 10:37 … 2026-08-22 18:08)
run         2026-08-22 18:10:31 · git d47e227 (main, working tree dirty) · exit 0 · 1.7s
command     python -m scripts.backtest_study.f1_selection.regime.regime_gap_reread
excerpt     tail

```
    |delta| vs mfe_pct | side=debit                         n=  392  rho= 0.1305  p= 0.0097
    |delta| vs mae_pct | side=debit                         n=  392  rho=-0.1610  p= 0.0014
5c. real-priced bull_put iv_skew vs realized — all rows
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, all n=   63  rho=-0.0133  p= 0.9177
5c. real-priced bull_put iv_skew vs realized — post-13c
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, post-13c n=   63  rho=-0.0133  p= 0.9177
5d. bear_put_spread x iv_spread vs mae_pct — pooled (continuity check of Tier-C rule)
    iv_spread vs mae_pct | bear_put_spread, pooled          n=  169  rho=-0.0662  p= 0.3928
```


## era v4 · inputs 46cc19b · sha c841a01 — recorded 2026-08-24
<!-- key era=v4 sha=c841a01 inputs=46cc19b -->

population  280 results · 627 proxy · 1,146 analysis · 810 spy_vix_daily_full  (inputs dated 2026-08-24 17:09 … 2026-08-24 18:08)
run         2026-08-24 18:20:49 · git c841a01 (main, working tree dirty) · exit 0 · 1.1s
command     python -m scripts.backtest_study.f1_selection.regime.regime_gap_reread
excerpt     tail

```
    |delta| vs mfe_pct | side=debit                         n=  436  rho= 0.1341  p= 0.0050
    |delta| vs mae_pct | side=debit                         n=  436  rho=-0.1642  p= 0.0006
5c. real-priced bull_put iv_skew vs realized — all rows
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, all n=   66  rho= 0.0108  p= 0.9313
5c. real-priced bull_put iv_skew vs realized — post-13c
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, post-13c n=   66  rho= 0.0108  p= 0.9313
5d. bear_put_spread x iv_spread vs mae_pct — pooled (continuity check of Tier-C rule)
    iv_spread vs mae_pct | bear_put_spread, pooled          n=  196  rho=-0.0820  p= 0.2533
```


## era v4 · inputs 44c76b5 · sha 25f3e27 — recorded 2026-08-27
<!-- key era=v4 sha=25f3e27 inputs=44c76b5 -->

population  485 results · 1,111 proxy · 1,893 analysis · 813 spy_vix_daily_full  (inputs dated 2026-08-27 11:31 … 2026-08-27 20:34)
run         2026-08-27 20:37:37 · git 25f3e27 (main, working tree dirty) · exit 0 · 1.2s
command     python -m scripts.backtest_study.f1_selection.regime.regime_gap_reread
excerpt     tail

```
    |delta| vs mfe_pct | side=debit                         n=  772  rho= 0.0975  p= 0.0067
    |delta| vs mae_pct | side=debit                         n=  772  rho=-0.1964  p= 0.0000
5c. real-priced bull_put iv_skew vs realized — all rows
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, all n=  101  rho= 0.0944  p= 0.3476
5c. real-priced bull_put iv_skew vs realized — post-13c
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, post-13c n=  101  rho= 0.0944  p= 0.3476
5d. bear_put_spread x iv_spread vs mae_pct — pooled (continuity check of Tier-C rule)
    iv_spread vs mae_pct | bear_put_spread, pooled          n=  322  rho=-0.0550  p= 0.3250
```


## era v4 · inputs 1b1ba3c · sha e59356f — recorded 2026-09-04
<!-- key era=v4 sha=e59356f inputs=1b1ba3c -->

population  535 results · 1,303 proxy · 2,212 analysis · 819 spy_vix_daily_full  (inputs dated 2026-09-04 11:10 … 2026-09-04 20:31)
run         2026-09-04 20:36:46 · git e59356f (main, working tree dirty) · exit 0 · 1.1s
command     python -m scripts.backtest_study.f1_selection.regime.regime_gap_reread
excerpt     tail

```
    |delta| vs mfe_pct | side=debit                         n=  877  rho= 0.0804  p= 0.0172
    |delta| vs mae_pct | side=debit                         n=  877  rho=-0.2038  p= 0.0000
5c. real-priced bull_put iv_skew vs realized — all rows
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, all n=  118  rho= 0.0960  p= 0.3012
5c. real-priced bull_put iv_skew vs realized — post-13c
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, post-13c n=  118  rho= 0.0960  p= 0.3012
5d. bear_put_spread x iv_spread vs mae_pct — pooled (continuity check of Tier-C rule)
    iv_spread vs mae_pct | bear_put_spread, pooled          n=  365  rho=-0.0686  p= 0.1912
```


## era v4 · inputs 271c4b5 · sha 8e9b6a7 — recorded 2026-09-20
<!-- key era=v4 sha=8e9b6a7 inputs=271c4b5 -->

population  598 results · 1,665 proxy · 2,781 analysis · 827 spy_vix_daily_full  (inputs dated 2026-09-16 11:32 … 2026-09-19 16:45)
run         2026-09-19 23:28:26 · git 8e9b6a7 (main, working tree clean) · exit 0 · 2.0s
command     python -m scripts.backtest_study.f1_selection.regime.regime_gap_reread
excerpt     tail

```
    |delta| vs mfe_pct | side=debit                         n= 1017  rho= 0.0985  p= 0.0017
    |delta| vs mae_pct | side=debit                         n= 1017  rho=-0.1864  p= 0.0000
5c. real-priced bull_put iv_skew vs realized — all rows
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, all n=  142  rho= 0.0847  p= 0.3165
5c. real-priced bull_put iv_skew vs realized — post-13c
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, post-13c n=  142  rho= 0.0847  p= 0.3165
5d. bear_put_spread x iv_spread vs mae_pct — pooled (continuity check of Tier-C rule)
    iv_spread vs mae_pct | bear_put_spread, pooled          n=  446  rho=-0.0774  p= 0.1027
```


## era v4 · inputs 7373cdb · sha de5a6f3 — recorded 2026-09-28
<!-- key era=v4 sha=de5a6f3 inputs=7373cdb -->

population  1,012 results · 2,029 proxy · 3,346 analysis · 835 spy_vix_daily_full  (inputs dated 2026-09-27 15:57 … 2026-09-28 12:45)
run         2026-09-28 12:52:26 · git de5a6f3 (main, working tree dirty) · exit 0 · 3.3s
command     python -m scripts.backtest_study.f1_selection.regime.regime_gap_reread
excerpt     tail

```
    |delta| vs mfe_pct | side=debit                         n= 1318  rho= 0.0352  p= 0.2017
    |delta| vs mae_pct | side=debit                         n= 1318  rho=-0.0744  p= 0.0069
5c. real-priced bull_put iv_skew vs realized — all rows
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, all n=  240  rho= 0.1336  p= 0.0386
5c. real-priced bull_put iv_skew vs realized — post-13c
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, post-13c n=  240  rho= 0.1336  p= 0.0386
5d. bear_put_spread x iv_spread vs mae_pct — pooled (continuity check of Tier-C rule)
    iv_spread vs mae_pct | bear_put_spread, pooled          n=  591  rho=-0.0428  p= 0.2994
```


## era v4 · inputs 61bda3a · sha 3dae88d — recorded 2026-10-26
<!-- key era=v4 sha=3dae88d inputs=61bda3a -->

population  1,053 results · 2,223 proxy · 3,546 analysis · 854 spy_vix_daily_full  (inputs dated 2026-10-21 14:48 … 2026-10-26 01:06)
run         2026-10-26 19:30:36 · git 3dae88d (main, working tree dirty) · exit 0 · 10.2s
command     python -m scripts.backtest_study.f1_selection.regime.regime_gap_reread
excerpt     tail

```
    |delta| vs mfe_pct | side=debit                         n= 1422  rho= 0.0520  p= 0.0501
    |delta| vs mae_pct | side=debit                         n= 1422  rho=-0.0808  p= 0.0023
5c. real-priced bull_put iv_skew vs realized — all rows
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, all n=  243  rho= 0.0903  p= 0.1607
5c. real-priced bull_put iv_skew vs realized — post-13c
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, post-13c n=  243  rho= 0.0903  p= 0.1607
5d. bear_put_spread x iv_spread vs mae_pct — pooled (continuity check of Tier-C rule)
    iv_spread vs mae_pct | bear_put_spread, pooled          n=  628  rho=-0.0486  p= 0.2238
```


## era v4 · inputs 2f45ae6 · sha 436c8f7 — recorded 2026-11-26
<!-- key era=v4 sha=436c8f7 inputs=2f45ae6 -->

population  1,214 results · 2,286 proxy · 3,826 analysis · 878 spy_vix_daily_full · 703 BaselineDaily  (inputs dated 2026-11-26 11:38 … 2026-11-26 14:01)
run         2026-11-26 15:09:44 · git 436c8f7 (main, working tree clean) · exit 0 · 1.5s
command     python -m scripts.backtest_study.f1_selection.regime.regime_gap_reread
excerpt     tail

```
    |delta| vs mfe_pct | side=debit                         n= 1688  rho= 0.0218  p= 0.3709
    |delta| vs mae_pct | side=debit                         n= 1688  rho=-0.0688  p= 0.0047
5c. real-priced bull_put iv_skew vs realized — all rows
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, all n=  272  rho= 0.1458  p= 0.0161
5c. real-priced bull_put iv_skew vs realized — post-13c
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, post-13c n=  272  rho= 0.1458  p= 0.0161
5d. bear_put_spread x iv_spread vs mae_pct — pooled (continuity check of Tier-C rule)
    iv_spread vs mae_pct | bear_put_spread, pooled          n=  765  rho= 0.0080  p= 0.8262
```


## era v4 · inputs e7318a6 · sha f04686e — recorded 2026-11-27
<!-- key era=v4 sha=f04686e inputs=e7318a6 -->

population  1,211 results · 2,289 proxy · 3,826 analysis · 878 spy_vix_daily_full · 704 BaselineDaily  (inputs dated 2026-11-26 12:31 … 2026-11-27 12:12)
run         2026-11-27 14:20:06 · git f04686e (main, working tree clean) · exit 0 · 1.4s
command     python -m scripts.backtest_study.f1_selection.regime.regime_gap_reread
excerpt     tail

```
    |delta| vs mfe_pct | side=debit                         n= 1712  rho= 0.0273  p= 0.2584
    |delta| vs mae_pct | side=debit                         n= 1712  rho=-0.0671  p= 0.0055
5c. real-priced bull_put iv_skew vs realized — all rows
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, all n=  273  rho= 0.1655  p= 0.0061
5c. real-priced bull_put iv_skew vs realized — post-13c
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, post-13c n=  273  rho= 0.1655  p= 0.0061
5d. bear_put_spread x iv_spread vs mae_pct — pooled (continuity check of Tier-C rule)
    iv_spread vs mae_pct | bear_put_spread, pooled          n=  774  rho= 0.0048  p= 0.8935
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 20:58:04 · git e8626ed (main, working tree clean) · exit 0 · 2.1s
command     python -m scripts.backtest_study.f1_selection.regime.regime_gap_reread
excerpt     tail

```
    |delta| vs mfe_pct | side=debit                         n= 1838  rho= 0.0415  p= 0.0751
    |delta| vs mae_pct | side=debit                         n= 1838  rho=-0.0691  p= 0.0030
5c. real-priced bull_put iv_skew vs realized — all rows
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, all n=  282  rho= 0.1507  p= 0.0113
5c. real-priced bull_put iv_skew vs realized — post-13c
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, post-13c n=  282  rho= 0.1507  p= 0.0113
5d. bear_put_spread x iv_spread vs mae_pct — pooled (continuity check of Tier-C rule)
    iv_spread vs mae_pct | bear_put_spread, pooled          n=  823  rho= 0.0010  p= 0.9766
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:13:48 · git 79e087e (main, working tree clean) · exit 0 · 1.3s
command     python -m scripts.backtest_study.f1_selection.regime.regime_gap_reread
excerpt     tail

```
    |delta| vs mfe_pct | side=debit                         n= 1838  rho= 0.0421  p= 0.0712
    |delta| vs mae_pct | side=debit                         n= 1838  rho=-0.0690  p= 0.0031
5c. real-priced bull_put iv_skew vs realized — all rows
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, all n=  282  rho= 0.1541  p= 0.0095
5c. real-priced bull_put iv_skew vs realized — post-13c
    iv_skew vs realized_pnl_pct | real-priced bull_put_spread, post-13c n=  282  rho= 0.1541  p= 0.0095
5d. bear_put_spread x iv_spread vs mae_pct — pooled (continuity check of Tier-C rule)
    iv_spread vs mae_pct | bear_put_spread, pooled          n=  823  rho= 0.0009  p= 0.9798
```

