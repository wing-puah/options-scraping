# focus_structures — per-era record

**Question.** On NVDA, GOOGL, SMH, TSM and GLD, does any of six weekly option structures beat shares matched to its delta, and does a 50-day-average rule time these names?

Append-only. One section per (export era, git sha); newest last. The excerpts are quoted verbatim from the study's own report — see [README.md](../README.md) for why this folder exists.


## era none · inputs 1fe736b · sha 013d9b1 — recorded 2026-12-23
<!-- key era=none sha=013d9b1 inputs=1fe736b -->

population  7,022 NVDA · 5,621 GOOGL · 6,677 SMH · 7,035 TSM · 5,557 GLD · 7,028 IRX · 90,569 _unlisted  (inputs dated 2026-12-23 12:19 … 2026-12-23 15:37)
run         2026-12-23 15:41:45 · git 013d9b1 (main, working tree clean) · exit 0 · 23.1s
command     python -m scripts.backtest_study.f3_structure.focus_structures
excerpt     verdict

```
VERDICT — R is dollars / $1,000, per trade, net of commission
  ARM A bull call spread: n 610  theta -0.004 CI95 [-0.033, +0.026]  Holm p 1.0000  MDE 0.054  raw +0.137
>>> focus_structures ARM A (bull call spread): NULL <<<
  ARM B bull put spread, sold: n 617  theta -0.002 CI95 [-0.008, +0.004]  Holm p 1.0000  MDE 0.011  raw +0.050
>>> focus_structures ARM B (bull put spread, sold): NULL <<<
  ARM C PMCC: n 447  theta +0.036 CI95 [-0.009, +0.081]  Holm p 0.6596  MDE 0.080  raw +0.320
>>> focus_structures ARM C (PMCC): NULL <<<
  ARM D bear put spread: n 590  theta -0.006 CI95 [-0.028, +0.016]  Holm p 1.0000  MDE 0.040  raw -0.127
>>> focus_structures ARM D (bear put spread): NULL <<<
  ARM E long call + bear put spread: n 589  theta +0.012 CI95 [-0.069, +0.093]  Holm p 1.0000  MDE 0.145  raw +0.173
>>> focus_structures ARM E (long call + bear put spread): UNDERPOWERED <<<
  ARM F long put + bull call spread: n 585  theta +0.036 CI95 [-0.070, +0.143]  Holm p 1.0000  MDE 0.192  raw -0.067
>>> focus_structures ARM F (long put + bull call spread): UNDERPOWERED <<<
>>> focus_structures PBO: 0.410 <<<
```


## era none · inputs 1fe736b · sha 29053fe — recorded 2026-12-23
<!-- key era=none sha=29053fe inputs=1fe736b -->

population  7,022 NVDA · 5,621 GOOGL · 6,677 SMH · 7,035 TSM · 5,557 GLD · 7,028 IRX · 90,569 _unlisted  (inputs dated 2026-12-23 12:19 … 2026-12-23 15:37)
run         2026-12-23 15:46:29 · git 29053fe (main, working tree clean) · exit 0 · 26.2s
command     python -m scripts.backtest_study.f3_structure.focus_structures
excerpt     verdict

```
VERDICT — R is dollars / $1,000, per trade, net of commission
  ARM A bull call spread: n 610 in 134 signal weeks  theta -0.004 CI95 [-0.033, +0.026]  Holm p 1.0000  MDE 0.054  raw +0.137
>>> focus_structures ARM A (bull call spread): NULL <<<
  ARM B bull put spread, sold: n 617 in 136 signal weeks  theta -0.002 CI95 [-0.008, +0.004]  Holm p 1.0000  MDE 0.011  raw +0.050
>>> focus_structures ARM B (bull put spread, sold): NULL <<<
  ARM C PMCC: n 447 in 138 signal weeks  theta +0.036 CI95 [-0.009, +0.081]  Holm p 0.6596  MDE 0.080  raw +0.320
>>> focus_structures ARM C (PMCC): NULL <<<
  ARM D bear put spread: n 590 in 134 signal weeks  theta -0.006 CI95 [-0.028, +0.016]  Holm p 1.0000  MDE 0.040  raw -0.127
>>> focus_structures ARM D (bear put spread): NULL <<<
  ARM E long call + bear put spread: n 589 in 134 signal weeks  theta +0.012 CI95 [-0.069, +0.093]  Holm p 1.0000  MDE 0.145  raw +0.173
>>> focus_structures ARM E (long call + bear put spread): UNDERPOWERED <<<
  ARM F long put + bull call spread: n 585 in 134 signal weeks  theta +0.036 CI95 [-0.070, +0.143]  Holm p 1.0000  MDE 0.192  raw -0.067
>>> focus_structures ARM F (long put + bull call spread): UNDERPOWERED <<<
>>> focus_structures PBO: 0.410 <<<
```


## era none · inputs 87ae449 · sha e8626ed — recorded 2026-12-25
<!-- key era=none sha=e8626ed inputs=87ae449 -->

population  7,022 NVDA · 5,621 GOOGL · 6,677 SMH · 7,035 TSM · 5,557 GLD · 7,028 IRX · 91,713 _unlisted  (inputs dated 2026-12-23 12:19 … 2026-12-25 16:41)
run         2026-12-25 22:30:44 · git e8626ed (main, working tree clean) · exit 0 · 15.4s
command     python -m scripts.backtest_study.f3_structure.focus_structures
excerpt     verdict

```
VERDICT — R is dollars / $1,000, per trade, net of commission
  ARM A bull call spread: n 610 in 134 signal weeks  theta -0.004 CI95 [-0.033, +0.026]  Holm p 1.0000  MDE 0.054  raw +0.137
>>> focus_structures ARM A (bull call spread): NULL <<<
  ARM B bull put spread, sold: n 617 in 136 signal weeks  theta -0.002 CI95 [-0.008, +0.004]  Holm p 1.0000  MDE 0.011  raw +0.050
>>> focus_structures ARM B (bull put spread, sold): NULL <<<
  ARM C PMCC: n 447 in 138 signal weeks  theta +0.036 CI95 [-0.009, +0.081]  Holm p 0.6596  MDE 0.080  raw +0.320
>>> focus_structures ARM C (PMCC): NULL <<<
  ARM D bear put spread: n 590 in 134 signal weeks  theta -0.006 CI95 [-0.028, +0.016]  Holm p 1.0000  MDE 0.040  raw -0.127
>>> focus_structures ARM D (bear put spread): NULL <<<
  ARM E long call + bear put spread: n 589 in 134 signal weeks  theta +0.012 CI95 [-0.069, +0.093]  Holm p 1.0000  MDE 0.145  raw +0.173
>>> focus_structures ARM E (long call + bear put spread): UNDERPOWERED <<<
  ARM F long put + bull call spread: n 585 in 134 signal weeks  theta +0.036 CI95 [-0.070, +0.143]  Holm p 1.0000  MDE 0.192  raw -0.067
>>> focus_structures ARM F (long put + bull call spread): UNDERPOWERED <<<
>>> focus_structures PBO: 0.410 <<<
```


## era none · inputs 87ae449 · sha 79e087e — recorded 2026-12-26
<!-- key era=none sha=79e087e inputs=87ae449 -->

population  7,022 NVDA · 5,621 GOOGL · 6,677 SMH · 7,035 TSM · 5,557 GLD · 7,028 IRX · 91,713 _unlisted  (inputs dated 2026-12-23 12:19 … 2026-12-26 00:20)
run         2026-12-26 01:29:58 · git 79e087e (main, working tree clean) · exit 0 · 15.3s
command     python -m scripts.backtest_study.f3_structure.focus_structures
excerpt     verdict

```
VERDICT — R is dollars / $1,000, per trade, net of commission
  ARM A bull call spread: n 610 in 134 signal weeks  theta -0.004 CI95 [-0.033, +0.026]  Holm p 1.0000  MDE 0.054  raw +0.137
>>> focus_structures ARM A (bull call spread): NULL <<<
  ARM B bull put spread, sold: n 617 in 136 signal weeks  theta -0.002 CI95 [-0.008, +0.004]  Holm p 1.0000  MDE 0.011  raw +0.050
>>> focus_structures ARM B (bull put spread, sold): NULL <<<
  ARM C PMCC: n 447 in 138 signal weeks  theta +0.036 CI95 [-0.009, +0.081]  Holm p 0.6596  MDE 0.080  raw +0.320
>>> focus_structures ARM C (PMCC): NULL <<<
  ARM D bear put spread: n 590 in 134 signal weeks  theta -0.006 CI95 [-0.028, +0.016]  Holm p 1.0000  MDE 0.040  raw -0.127
>>> focus_structures ARM D (bear put spread): NULL <<<
  ARM E long call + bear put spread: n 589 in 134 signal weeks  theta +0.012 CI95 [-0.069, +0.093]  Holm p 1.0000  MDE 0.145  raw +0.173
>>> focus_structures ARM E (long call + bear put spread): UNDERPOWERED <<<
  ARM F long put + bull call spread: n 585 in 134 signal weeks  theta +0.036 CI95 [-0.070, +0.143]  Holm p 1.0000  MDE 0.192  raw -0.067
>>> focus_structures ARM F (long put + bull call spread): UNDERPOWERED <<<
>>> focus_structures PBO: 0.410 <<<
```

