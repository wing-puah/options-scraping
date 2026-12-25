# operator_read — per-era record

**Question.** On signal dates from 2026-12-10, do the emitted plays the operator takes earn more backtest R than the plays emitted on the same date that the operator passes over (one confidence sequence on per-date differences, v4, forward only)?

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../README.md) for why this folder exists.


## era v4 · inputs 68cdf72 · sha 5e22dbc — recorded 2026-12-10
<!-- key era=v4 sha=5e22dbc inputs=68cdf72 -->

population  1,254 results · 2,315 proxy · 3,902 analysis · 885 spy_vix_daily_full · 711 BaselineDaily  (inputs dated 2026-12-05 06:01 … 2026-12-10 13:03)
run         2026-12-10 14:21:03 · git 5e22dbc (main, working tree clean) · exit 0 · 2.2s
command     python -m scripts.backtest_study.f4_deployment.operator_read
excerpt     tail

```
SEAL: lifted 2026-11-26; nothing withheld
book outcomes: 2319 rows; 270 open_at_data_end (cap_open marks at the data end, not closes), 192 carried, 55 deferred exit fills (calibration skipped…
8. counts: active dates 0; observations t=0 (minimum 30); rows TAKEN 0, NOT TAKEN 0; LATE 0; HELD 0; dates with no snapshot 0; unpriced journal rows …
  priced share: TAKEN None (unpriced taken plays 0), NOT TAKEN None (unpriced emitted plays passed over 0)
9. coverage end C 2026-11-25; option-cache files 233355
complete prefix ends at None
below the minimum count (0 of 30): counts only
>>> operator_read STILL-OPEN <<<
```


## era v4 · inputs 2f409ba · sha e8626ed — recorded 2026-12-25
<!-- key era=v4 sha=e8626ed inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-25 16:41)
run         2026-12-25 23:11:03 · git e8626ed (main, working tree clean) · exit 0 · 1.8s
command     python -m scripts.backtest_study.f4_deployment.operator_read
excerpt     tail

```
SEAL: lifted 2026-11-26; nothing withheld
book outcomes: 2405 rows; 305 open_at_data_end (cap_open marks at the data end, not closes), 194 carried, 56 deferred exit fills (calibration skipped…
8. counts: active dates 0; observations t=0 (minimum 30); rows TAKEN 0, NOT TAKEN 0; LATE 0; HELD 0; dates with no snapshot 0; unpriced journal rows …
  priced share: TAKEN None (unpriced taken plays 0), NOT TAKEN None (unpriced emitted plays passed over 0)
9. coverage end C 2026-12-09; option-cache files 235608
complete prefix ends at None; the date that ends it is 2026-12-10 (labels not final)
below the minimum count (0 of 30): counts only
>>> operator_read STILL-OPEN <<<
```


## era v4 · inputs 2f409ba · sha 79e087e — recorded 2026-12-26
<!-- key era=v4 sha=79e087e inputs=2f409ba -->

population  1,337 results · 2,356 proxy · 4,038 analysis · 899 spy_vix_daily_full · 722 BaselineDaily  (inputs dated 2026-12-25 07:17 … 2026-12-26 00:25)
run         2026-12-26 01:34:53 · git 79e087e (main, working tree clean) · exit 0 · 2.0s
command     python -m scripts.backtest_study.f4_deployment.operator_read
excerpt     tail

```
SEAL: lifted 2026-11-26; nothing withheld
book outcomes: 2405 rows; 299 open_at_data_end (cap_open marks at the data end, not closes), 194 carried, 56 deferred exit fills (calibration skipped…
8. counts: active dates 0; observations t=0 (minimum 30); rows TAKEN 0, NOT TAKEN 0; LATE 0; HELD 0; dates with no snapshot 0; unpriced journal rows …
  priced share: TAKEN None (unpriced taken plays 0), NOT TAKEN None (unpriced emitted plays passed over 0)
9. coverage end C 2026-12-09; option-cache files 235711
complete prefix ends at None; the date that ends it is 2026-12-10 (labels not final)
below the minimum count (0 of 30): counts only
>>> operator_read STILL-OPEN <<<
```

