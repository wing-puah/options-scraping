# Archive 30 — 2026-12-23 to 2026-12-24: `focus_structures` and `weak_close_reversal`

_Status: historical (covers 2026-12-23 to 2026-12-24). Not re-reviewed when cut: moved verbatim on 2026-12-26. Live record: [current.md](../current.md)._

Moved here verbatim from `current.md` on 2026-12-26 when the log passed its 400-line limit. Only its
relative links were re-based one level.

---

## 2026-12-23 — focus_structures: no option structure beats shares on the five focus names

**Conclusion.** On NVDA, GOOGL, SMH, TSM and GLD, none of six weekly option
structures beat shares matched to its delta. The structures that made money made
it from the names rising. Nothing ships, and the forward read stays open.

The study is [`focus_structures`](../pre-registrations/f3_structure/focus_structures.md),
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
Listed in the [forward-reads table](../pre-registrations/README.md#open-forward-reads).

## 2026-12-24 — weak_close_reversal: the weak-close bounce is smaller since publication and not shown

**Conclusion.** After SPY, QQQ or IWM closes in the bottom fifth of its day's range, the next
session's extra return is not shown since 2013. The estimate is positive and its interval spans
zero. `weak_close_reversal` prints `UNDERPOWERED`, and nothing ships.

_Era none (daily market bars only) · signal sessions 2013-05-13 to 2026-12-22 · first graded
run 2026-12-24 from a clean tree at `b3cac1f` · report:
`backtests/study_output/weak_close_reversal-latest.txt` · recorded in
[study-results](../study-results/f1_selection/signal/weak_close_reversal.md) ·
[pre-registration](../pre-registrations/f1_selection/signal/weak_close_reversal.md)._

**In production.** Nothing changes. No rule on the operator card uses a weak close.

**Evidence.** Delta is the mean next-session return after a weak close minus the mean on the
ETF's other sessions. It is net of 2 bps a side and equal-weighted over the three ETFs.

| Object | Population | Events | Delta, bps | CI95 | p | Verdict |
|---|---|---|---|---|---|---|
| `weak_close_reversal` C | graded, 2013-05 on | 1,891 | +8.49 | [-2.39, +20.06] | 0.1288 | `UNDERPOWERED` |
| `weak_close_reversal` C | published years, to 2013-05, printed only | 2,571 | +20.46 | [+10.17, +31.09] | 0.0000 | none |

- **The effect was there before publication and is smaller after.** The published years
  reproduce the 2013 paper's bucket table to within a few basis points.
- **The verdict is "could not see one", not "no effect".** The interval's upper bound, 20.06 bps,
  sits just above the published size of 18.80 bps net. So the published size is not ruled out.
- **The test could see the published size.** On scrambled pairings it detected 18.80 bps in
  97.60% and 91.65% of runs. Its false-positive rates were 3.30% and 2.65%, under the 3.75% limit.
- **The vol-scaled line spans zero.** It reads +0.0509 sigma, CI95 [-0.0353, +0.1381].

**Printed only, never graded.** These lines cannot move the verdict, and they were not picked in
advance.

| Line, graded window | Delta, bps | CI95 |
|---|---|---|
| Entry at the next open, exit at that close | +1.83 | [-6.23, +9.97] |
| QQQ alone | +16.58 | [+1.83, +32.06] |
| SPY alone | +4.33 | [-7.62, +16.93] |
| IWM alone | +4.58 | [-6.76, +16.26] |
| Hold two sessions | +19.36 | [+6.11, +32.54] |
| IBS below 0.10 | +15.30 | [+0.03, +31.52] |
| SMH, not in the paper | +30.48 | [+11.87, +49.90] |

- **Nothing is left at the next open.** A rule that cannot trade the closing minutes earned about
  nothing. In the published years the same entry earned +15.28 bps.
- **Four lines clear zero, and none is evidence.** They are four of about a dozen printed cuts on
  a window a public audit has already read. PBO over the nine threshold-by-hold cells is 0.189.

**Caveats.**

- Clock `C` trades at the close its signal needs. It is not shown to be executable.
- The reference size is the paper's in-sample size. A real but smaller effect was always likely
  to miss it.
- Delta was above zero in 8 of 14 years. About half is expected under no effect.

**Grading.** Two graders and a validator matched every printed number and both verdict words.
One row stayed unresolved: whether the risk-premium qualifier is graded when no `CANDIDATE`
prints. Ruling: it is not, because the registration ties the qualifier to the `CANDIDATE` banner.

**Checks before the run.** A second reader passed the registration with seven blockers and twelve
fixes, all folded in. A pre-run code review rebuilt the statistic on synthetic data and found no
blocker. All 14 registered mutations fail a test.

**Forward.** `STILL-OPEN`, with no event date yet against a floor of 120. The registration expects
the floor around the third quarter of 2028. The read lapses on 2031-12-31.

**Next.** The option-cost registration does not open, because no `CANDIDATE` printed. Step W3 of
the [2026-12-24 plan](../next-steps.md#plan-20261224), `selloff_risk_budget`, failed its power screen
the same day and is not registered ([item 27](../next-steps.md#selloff-risk-budget)). The operator
ruled the same day that the card caps open positions at three while the stop is $1,000
([rule](../../docs/deployment-rules.md#position-cap)). The cap is arithmetic on `ruin_bound`, not a
tested result.
