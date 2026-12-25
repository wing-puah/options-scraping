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

**2026-12-24: `weak_close_reversal` prints `UNDERPOWERED`; the bounce after a weak close is smaller since its 2013 publication and is not shown, and its forward read is `STILL-OPEN`**
([entry](#2026-12-24--weak_close_reversal-the-weak-close-bounce-is-smaller-since-publication-and-not-shown)).

---

**2026-12-24: `position_cap_replay` prints `DOES NOT MEET THE BOUNDS`; three open positions at a $1,000 stop do not keep a $13,000 account inside the risk limits, and the card is unchanged**
([entry](#2026-12-24--position_cap_replay-the-three-position-cap-is-not-enough-at-a-1000-stop)).

**2026-12-25: `selloff_put_diagonal` is built again and still prints `NO-EDGE (PROVISIONAL)`; the seven calm weeks left out by the freeze agree in sign**
([entry](#2026-12-25--selloff_put_diagonal-re-built-the-left-out-calm-weeks-agree)).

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

## 2026-12-24 — weak_close_reversal: the weak-close bounce is smaller since publication and not shown

**Conclusion.** After SPY, QQQ or IWM closes in the bottom fifth of its day's range, the next
session's extra return is not shown since 2013. The estimate is positive and its interval spans
zero. `weak_close_reversal` prints `UNDERPOWERED`, and nothing ships.

_Era none (daily market bars only) · signal sessions 2013-05-13 to 2026-12-22 · first graded
run 2026-12-24 from a clean tree at `b3cac1f` · report:
`backtests/study_output/weak_close_reversal-latest.txt` · recorded in
[study-results](study-results/f1_selection/signal/weak_close_reversal.md) ·
[pre-registration](pre-registrations/f1_selection/signal/weak_close_reversal.md)._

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
the [2026-12-24 plan](next-steps.md#plan-20261224), `selloff_risk_budget`, failed its power screen
the same day and is not registered ([item 27](next-steps.md#selloff-risk-budget)). The operator
ruled the same day that the card caps open positions at three while the stop is $1,000
([rule](../docs/deployment-rules.md#position-cap)). The cap is arithmetic on `ruin_bound`, not a
tested result.

## 2026-12-24 — position_cap_replay: the three-position cap is not enough at a $1,000 stop

**Conclusion.** The cap of three open positions does not keep a $13,000 account inside the five
risk limits at a $1,000 budget and stop. `position_cap_replay` prints `DOES NOT MEET THE BOUNDS`,
and all five limits fail. The cap cuts the risk a great deal, and it is still not enough alone.

_Era v4 · signal dates 2024-01-10 to 2026-08-11 · first graded run 2026-12-24 from a clean tree at
`95e180b` · report: `backtests/study_output/position_cap_replay-latest.txt` · recorded in
[study-results](study-results/f4_deployment/position_cap_replay.md) ·
[pre-registration](pre-registrations/f4_deployment/position_cap_replay.md)._

**In production.** Nothing changes. The [cap](../docs/deployment-rules.md#position-cap) stays at
three. The card already calls it "necessary, not shown sufficient", and this run agrees.

**Operator ruling, 2026-12-24.** Keep the cap at three and the $1,000 stop, with no card change.
The operator read this result first. A smaller stop, a refusal of oversized contracts or a lower
cap stays a separate ruling, and none is open.

**Evidence.** The graded line `C3` is the cap as the card applies it: at most three open, one per
ticker, the day's first three picks, one contract taken even when its max loss is over $1,000.
The history was reshuffled 5,000 times in blocks of 80 sessions.

| Limit | Bound | PRIMARY | SECONDARY |
|---|---|---|---|
| B1: chance the account halves | at most 1% | 4.6% | 9.7% |
| B2: the same after a 10% gap | at most 5% | 7.9% | 17.0% |
| B3: drawdown in 1 path of 20 | at most 30% | 67.0% | 82.3% |
| B4: drawdown in 1 path of 100 | at most 45% | 88.3% | 101.6% |
| B5: every open position at max loss | at most 60% of equity | 80.0% | 90.1% |

- **The history in its real order already breaks the 30% line.** The capped account's marked
  drawdown was 35.7% on PRIMARY and 36.2% on SECONDARY. It still ended ahead on both, by
  $13,298 and by $9,960.
- **The failure is not a close call.** Every limit fails on both date sets, at blocks of 80 and of
  40 sessions.
- **The test can be trusted to fail.** On simulated books with a safe true drawdown it failed
  wrongly 15.0% of the time. The limit for that rate was 20%. The report's second line reads
  `DRAWDOWN READING: RELIABLE; B2 not calibrated; B5 not calibrated`.
- **A pass would not have been trusted.** The same test passed a breaching simulated book 34.0%
  of the time.

**Printed only, never graded.** The same reshuffles at blocks of 80. No line here may be adopted
on this print.

| Line | Chance of halving, PRIMARY / SECONDARY | Drawdown in 1 path of 20 | Median dollars |
|---|---|---|---|
| `NOCAP`, the first three picks a day with no cap | 25.7% / 38.8% | 233.0% / 301.6% | $30,454 / $24,544 |
| `C3`, the cap as ruled | 4.6% / 9.7% | 67.0% / 82.3% | $9,460 / $6,768 |
| `C2`, a cap of two | 1.9% / 6.7% | 52.5% / 71.9% | $6,807 / $4,330 |
| `C1`, a cap of one | 0.2% / 1.4% | 37.0% / 50.5% | $3,807 / $2,282 |
| `C3-TIGHT`, the cap plus refusing contracts over $1,000 | 0.5% / 1.1% | 38.4% / 44.8% | $3,379 / $2,482 |

- **The cap does most of the work.** Without it the account halves on a quarter to two fifths of
  paths. No difference between lines was tested.
- **No printed line meets the 30% line either.** `C3-TIGHT` and `C1` come closest, at 37% to 50%.
- **Refusing oversized contracts matters about as much as the cap's size.** `C3-TIGHT` reads close
  to a cap of one, with twice the positions. It also applies the two delta caps as refusals.

**Caveats.**

- A reshuffle recombines one history. It cannot show a market this history did not hold.
- The sample stops at 2026-08-11, because later eligible plays are still open. The sell-off of
  late 2026 is not in it.
- The replay's book holds card picks only. It has no hedge and no hand-opened trade.
- The edge test A1 is not met on the capped line (meanR +0.308, CI [-0.027, +0.576] on PRIMARY).
  The median dollars above are not evidence of an edge.
- The calibration describes simulated books whose stops cluster less than a real sell-off might.
- `NOCAP` opens a few more positions net of cost than in the gross identity check: 427 against
  425 on SECONDARY. That line is short of cash, so a cost changes which picks fit. The capped
  lines open the same positions on both bases.
- This was a one-off fourth arm on this era, by operator ruling. About 100 configurations have now
  read this history.

## 2026-12-25 — selloff_put_diagonal: re-built, the left-out calm weeks agree

**Conclusion.** `selloff_put_diagonal` is built again and prints `NO-EDGE (PROVISIONAL)`, the same
verdict as on 2026-11-16. The check on the seven calm weeks that the freeze leaves out now runs on
all 154 weeks, and it agrees in sign with the graded comparison.

_Era v4 · in-sample 2022-03-01 to 2026-09-22 · run 2026-12-25 from a clean tree at `1d49254` ·
report: `backtests/study_output/selloff_put_diagonal-latest.txt` · recorded in
[study-results](study-results/f1_selection/regime/selloff_put_diagonal.md) ·
[pre-registration](pre-registrations/f1_selection/regime/selloff_put_diagonal.md)._

**In production.** Nothing changes. Nothing ships from this study.

**Why it ran.** The study had printed `NOT BUILT — AWAITING SCRAPE` since 2026-11-26
([archive/27](archive/27-trend-overlay-state-map-and-the-mechanical-rules.md)). The calm-week
check was also due after 2026-12-18 ([§2.23](next-steps.md#s2-23)). Nine fetch rounds at
`--scope all` cleared 282 awaiting contracts, and every cell now builds.

**Evidence.** Net [meanR](glossary.md#meanr) on the primary cell. Arms are defined under
[`selloff_put_diagonal`](arm-index.md#selloff_put_diagonal).

| Object | n | meanR or gap | CI95 | Token |
|---|---|---|---|---|
| `ARM K` vs zero | 9 | +0.188 | [+0.068, +0.293] | `PAYS` |
| `ARM K` minus `ARM C`, graded | 9 / 147 | +0.120 | [-0.004, +0.233] | `NULL` |
| Put contribution, `ARM K` minus `ARM K-diag` | 9 | -0.050 | [-0.195, +0.135] | `NULL` |
| `ARM K` minus `ARM C`, all calm weeks (printed only) | 9 / 154 | +0.136 | not printed | same sign |

- **The numbers moved in the third decimal only.** The 2026-11-16 gap against calm weeks was
  +0.119. PBO over the ten cells is 0.058.
- **The one secondary candidate is unchanged.** The six-cycle horizon still prints
  `CANDIDATE (SECONDARY)`. It needs a forward confirmation and a new registration.
- **Forward.** The run counts one forward trigger, with none closed and priced. It prints
  `STILL-OPEN`, and the rule is armed at 2026-12-23.

**Two defects found on the way.** Neither changes a graded number.

- **The first print of the check was empty.** It read `all calm weeks: 147`, because all seven
  left-out weeks failed at pricing with `roll_unfilled`. The check drops such weeks without
  saying so.
- **The cause was four stale cache files.** The fetch plan names only contracts with no cache
  file. A file that exists but stops before the roll day is never fetched again. I refreshed the
  four files by hand with the shared forward-stale test, and the check then priced all seven.

**Next.** [§2.23](next-steps.md#s2-23) records the check as done and files the two defects. The
forward read stays open.
