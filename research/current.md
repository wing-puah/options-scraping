# Backtest tuning — current

The recent end of the log. Dated entries run below the state of play. Older
work is in [`archive/`](archive/), indexed by the [README](README.md).
Conventions for this folder: terms in [`glossary.md`](glossary.md), study-local
labels in [`arm-index.md`](arm-index.md), house style in
[`writing-guide.md`](writing-guide.md).

## State of play

**2026-10-15: where the programme stands.** The gate reads `WAIT` until
`dip_buy` grades, with a backstop of 2027-10-13
([plan](next-steps.md#plan-20261013)).

| Step | State |
|---|---|
| P0, the kill rule | registered 2026-10-13 as `programme_gate` |
| P1, same-ticker read | `ARM M1` `CONTRARY`, corrected 2026-10-15 ([entry](archive/24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-15--mechanical_benchmark-p1-corrected-the-contrary-survives-the-spot-fix-and-the-tier-port)) |
| P2, SPY read | `DOES-NOT-BEAT`, post hoc ([entry](archive/24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-15--spy_benchmark-the-picks-do-not-beat-a-spy-call-spread-gross)) |
| P3, the tier port | done 2026-10-13 |

Two follow-ups are filed in [`next-steps.md`](next-steps.md) under *Waiting
on the operator*, items 16 and 17:

- The cache backup never prunes. Each push is a full archive of about 530MB,
  and the per-batch pushes filled the operator's Drive on 2026-10-13/14.
- The spot reads calls only. Adding puts would cut `ARM M1`'s
  `no_spot_at_signal` drops from 8 to 6; it is not adopted.

**2026-12-10: `calendar_drift` prints `NULL` on both arms; neither the pre-FOMC day nor the turn of the month beat SPY's other days after publication, and both forward reads are `STILL-OPEN`**
([entry](#2026-12-10--calendar_drift-neither-calendar-window-still-pays-on-spy)).

**2026-12-22: `current.md` was archived to its 400-line limit.** Every entry from 2026-09-19 to 2026-11-28 moved
verbatim into [archive volumes 22 to 27](archive/README.md), and the older state-of-play headlines and the
2026-09-20 block moved into
[archive/28](archive/28-state-of-play-headlines-and-the-2026-09-20-block.md). The headline for each
archived entry links to its new home there. Studies and their last verdicts are in the
[study map](study-map.md); the open queue is [`next-steps.md`](next-steps.md) §2.

---

## 2026-12-10 — calendar_drift: neither calendar window still pays on SPY

Neither the pre-FOMC day nor the turn of the month beat SPY's other days after
publication. `calendar_drift` prints `NULL` on both arms, and nothing ships.

_Era none (market closes and the FOMC calendar only) · SPY sessions 1993-01-29
to 2026-12-09 · first graded run 2026-12-10 from a clean tree at `8a31992` ·
report: `backtests/study_output/calendar_drift-latest.txt` · recorded in
[study-results](study-results/f1_selection/signal/calendar_drift.md) ·
[pre-registration](pre-registrations/f1_selection/signal/calendar_drift.md)._

**In production.** Nothing changes. No rule on the operator card uses a
calendar window.

**Evidence.** Delta is the mean daily SPY return inside the window minus the
mean on other days. It is net of 2 bps a side.

- The `PF` window is the FOMC decision day, close to close.
- The `TOM` window is the last session of a month plus the first three of the
  next.

| Object | Population | Events | Delta, bps a day | CI95 | Holm p | Verdict |
|---|---|---|---|---|---|---|
| `calendar_drift` PF | graded, 2012 on | 118 | +0.99 | [-17.91, +20.17] | 1.0000 | `NULL` |
| `calendar_drift` TOM | graded, 2009 on | 214 | +0.45 | [-6.97, +7.86] | 1.0000 | `NULL` |
| `calendar_drift` PF | published years, 1994 to 2011, printed only | 144 | +27.44 | [+6.84, +48.23] | — | none |
| `calendar_drift` TOM | published years, 1993 to 2008, printed only | 191 | +5.75 | [-2.47, +13.88] | — | none |

- **The pre-FOMC drift was there before publication and is not there after.**
  The same close-to-close window shows it clearly in the published years.
- **Each `NULL` rules out an effect of the published size.** The pre-run review
  put 80% power at 40 bps a day for `PF` and 15 bps a day for `TOM`. Both upper
  bounds sit below those sizes. A smaller effect is not ruled out.
- **The leave-one-year-out gate fails on both arms.** The placebo and
  ex-overlap gates pass. These gates decide only a positive result, so the
  verdicts do not move.
- **The grading agrees.** Two graders and a validator matched every printed
  verdict and number.

**Caveats.**

- The `PF` window is close to close. Lucca and Moench measured 2pm to 2pm, so
  this window also holds the reaction after the release. The registration
  names that as a bias against `PF`.
- The record's `population` line counts the SPY file before the refresh. It
  shows 8,515 rows, and the run read 8,524. The report body is right.
- The record header prints `era none` and the report body prints
  `era: current`. Both mean unversioned market data. The header wording came
  with the 2026-11-28 runner change.

**Forward.** Both arms print `STILL-OPEN` with one event each, against a floor
of 40. The registration expects `TOM` to reach the floor around early 2030 and
`PF` around late 2031. Every later run needs `--refresh`, or the forward set
does not grow.

**Next.** The rerun owed in item 20 of [`next-steps.md`](next-steps.md) is
done, as step S2 of the [2026-12-10 plan](next-steps.md#plan-20261210). The
pre-refresh row count joins
[item 24](next-steps.md#spy-put-write-cache) as a tooling note.

## 2026-12-23 — focus_structures: no option structure beats shares on the five focus names

**Conclusion.** On NVDA, GOOGL, SMH, TSM and GLD, none of six weekly option
structures beat shares matched to its delta. The structures that made money made
it from the names rising. Nothing ships, and the forward read stays open.

The study is [`focus_structures`](pre-registrations/f3_structure/focus_structures.md),
registered 2026-12-23. Signal weeks run from 2024-01-08 to 2026-09-22. R is net
dollars over $1,000. Hedged R is the trade less its delta-matched shares.

| Arm | Trades | Hedged R | CI95 | MDE | Raw R | Verdict |
|---|---|---|---|---|---|---|
| A, bull call spread | 610 | -0.004 | [-0.033, +0.026] | 0.054 | +0.137 | `NULL` |
| B, bull put spread, sold | 617 | -0.002 | [-0.008, +0.004] | 0.011 | +0.050 | `NULL` |
| C, PMCC | 447 | +0.036 | [-0.009, +0.081] | 0.080 | +0.320 | `NULL` |
| D, bear put spread | 590 | -0.006 | [-0.028, +0.016] | 0.040 | -0.127 | `NULL` |
| E, long call + bear put spread | 589 | +0.012 | [-0.069, +0.093] | 0.145 | +0.173 | `UNDERPOWERED` |
| F, long put + bull call spread | 585 | +0.036 | [-0.070, +0.143] | 0.192 | -0.067 | `UNDERPOWERED` |

PBO is 0.410. Every Holm p is 0.66 or higher.

**Direction, on shares from 2000-06 to 2026-09.** The rule is long above the
50-day average and short below it.

- **Switching** (`T1`) returned -2.1% a year against a constant position, CI95
  [-13.3%, +9.0%].
- **The short side alone** (`T2`) returned -9.0% a year, CI95 [-17.4%, -0.7%]. It
  lost on all five names. Holm p is 0.068.
- Both print `UNDERPOWERED-BY-DESIGN`. The names were picked after they rose,
  which counts against any short.

**What the exits did.** The bull call spread's average best excursion was about
+0.44 R, and its raw result was +0.137 R. The bear put spread closed at its stop on
302 of 590 trades.

**Caveats.**

- **The PMCC sample is thin.** 221 of 668 entries had no usable quote, because the
  long call's closing quote was too wide. Its open risk also peaked at $160,272,
  against a $13,000 account.
- **The sold put spread cannot be a candidate in this window.** Its skew
  calibration fails: 0.093 against a limit of 0.035.
- **The window mostly rose.** Raw R says little about a flat or falling market.
- **"Naked" was read as a bought option.** Selling a naked option is not tested.
- NVDA, SMH and TSM move together, so five names are fewer than five bets.

**Grading.** Two graders and a validator matched every printed number. They
noted that the first report hid the signal-week count and the `GS` check. The
report now prints both. Every arm covers at least 134 weeks, against a floor of
80. No strike moved in the `GS` check. No other number changed.

**Checks.** An independent agent rebuilt one trade per arm from the registration
and the raw quotes. Legs, exits, raw and hedged P&L all matched. Three rulings
went into the registration before any Part 2 outcome: strike rounding, the June
2027 expiry and three strikes that never quoted.

**Next.** One forward read covers the first 52 signal weeks from 2026-12-28.
Listed in the [forward-reads table](pre-registrations/README.md#open-forward-reads).
