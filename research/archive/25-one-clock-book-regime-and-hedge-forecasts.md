# Archive 25 — 2026-10-20 to 10-26: the one-clock book, the regime and hedge-flow forecasts, and the suite re-run

_Status: historical (covers 2026-10-20 to 10-26). Not re-reviewed when cut on 2026-12-22: entries were moved verbatim, and a later entry or volume may supersede one here. Check a figure against later volumes first. Live record: [current.md](../current.md)._

Covers 2026-10-20 to 10-26: the one-clock book, the regime and hedge-flow forecasts, and the suite re-run. Moved here verbatim from `current.md` on 2026-12-22; only its
relative links were re-based one level. Sections run newest first, as they did in `current.md`.

---

## 2026-10-26 — suite re-run on the one-clock book: 16 verdicts moved, nothing ships

**The suite was re-run on the re-priced v4 book and 16 of 54 reports moved
their verdict; nothing ships.** Most of the moves are leads that went away:
the GLD flag, `adaptive_ladder`'s `ADAPTS`, `portfolio_delta`'s
dose-response, `trigger_entry`'s late-entry penalty and `text_features`'
two candidates. Four new candidates appeared. Each one needs a forward or
independent-window read before it means anything.

_Era v4, exports of 2026-10-26 01:06. Rows: 1,053 results and 2,223 proxy.
They follow the one-clock `--redo` of
[2026-10-23](#2026-10-23--every-leg-of-an-entry-now-fills-at-the-same-close).
Reports: `backtests/study_output/<name>-latest.txt`. Fifty sections are
appended to [study-results](../study-results/README.md), uncommitted._

**In production.** Nothing changes. The `bear_arm` rollback census still
prints `REVERT CONDITION FIRED`, now on the per-year clause alone (2025 at
−0.0014). Clauses (a) and (b) pass. The operator keeps the bear rule
(2026-10-27).

**The two gates the re-price was meant to fix both pass.**

| Gate | Result |
|---|---|
| [`bear_rewrap`](../arm-index.md#bear_rewrap) reproduction gate ("G-REPRO" in next-steps §2.15) | 686 of 686 bear debit rows rebuilt (100.0%) |
| [`narrow_to_fit`](../arm-index.md#narrow_to_fit) GN3 pricing mirror | 477 of 477 candidates reproduced; GN1–GN5 also print |

**What the "old" column means.** It is the last recorded section in
`study-results/`. For about half the studies that is the 2026-09-28 run. So a
move here mixes the one-clock fill with the 2026-10-21 open-row rules and four
weeks of new dates. It is not the one-clock effect alone.

### Verdicts that moved

| Object | Old verdict (record date) | New verdict |
|---|---|---|
| [`ticker_pattern`](../arm-index.md#ticker_pattern) P1 / P2 | `TICKER-EFFECT`, GLD flagged (10-23) | P1 `NULL` (p 0.124); P2 none graded |
| [`adaptive_ladder`](../arm-index.md#adaptive_ladder) walk-forward | `ADAPTS` (10-12) | `NULL`; adapter − M0 +0.014 [−0.017, +0.047] |
| [`regime_map`](../arm-index.md#regime_map) replicated cells | 2 cells (10-12) | 3 cells; adds B × RM-RVOL=C-VOL |
| [`spy_benchmark`](../arm-index.md#spy_benchmark) | `DOES-NOT-BEAT` (10-15) | `NOT BUILT — AWAITING SCRAPE`, 28 pairs need 26 contracts |
| [`emission_timing`](../arm-index.md#emission_timing) ARM L | `LAG-TOLERANT` (09-28) | `STALE-ENTRY-PENALTY` candidate; L=1 vs L=0 −0.039 [−0.081, −0.007] |
| [`text_features`](../arm-index.md#text_features) ARM A | 2 candidates, bear_put_spread/C (09-28) | none; both cells `NULL` |
| [`trigger_entry`](../arm-index.md#trigger_entry) | `LATE-ENTRY` at N=1, 3, 5 (09-28) | N=1 `CONFOUND-EXPLAINED`; N=3, N=5 `NULL` |
| [`exit_drawdown`](../arm-index.md#exit_drawdown) | 4 `UNDERPOWERED`, 2 `REACTIVE-AGAIN` (09-28) | W/wf and U/b `NULL`; ARM W token `PROD-ROBUST` |
| [`staged_exit`](../arm-index.md#staged_exit) E5 R≥+0.50 | `REACTIVE-AGAIN` (09-28) | `UNDERPOWERED`, 54 rows / 43 dates |
| `volume_signal` | `NULL` (09-28) | `LIQUIDITY-PROXY`; the split is Amihud illiquidity |
| [`ladder_overlay`](../arm-index.md#ladder_overlay) | 9 cells awaiting scrape (10-20) | all 10 cells `NULL` |
| [`hedge_sizing`](../arm-index.md#hedge_sizing) D4 | `NOT MET` (09-28) | adopted, "dte short first", +0.091 [+0.018, +0.164]; 1 of 10 rankers |
| [`hedge_structure`](../arm-index.md#hedge_structure) H2 | `NOT EVALUABLE` (10-20) | `NOT MET`; worst-decile cell now 12 positions |
| [`hedge_timing`](../arm-index.md#hedge_timing) | 0 survivors (09-28) | 1, `H1-DECLINE` `TIMING-CANDIDATE` (~0.45 by chance) |
| [`narrow_to_fit`](../arm-index.md#narrow_to_fit) F3 cells | `NULL` / `NARROW-FEASIBLE` (10-10) | `AWAITING SCRAPE`; GN5 fires, 23% of over-budget picks unpriced |
| [`portfolio_delta`](../arm-index.md#portfolio_delta) | `DELTA-DOSE-RESPONSE` (09-28) | `NOISE`; ARM D no longer monotone |

- **`ticker_pattern`, the owed re-run.** GLD is no longer flagged. Its
  permutation p is 0.0065 but the Holm-adjusted p is 0.065, above the bar.
  Both half-years stay positive and PBO is 0.314. The study closes on these
  dates.
### Four studies refused on one row, then held their verdict

`bear_position_study`, `exit_mechanism_study`, `exit_switch_mech_study` and
`exit_switch_structure_study` first stopped at calibration on one row. After
the ruling below, all four calibrate and print their old verdicts:
`DEMOTE TO VETO`, and `STAYS GATED` for both exit switches.

- **The row.** GOOG bear_put_spread 2026-03-25 now enters at 11.60. Its
  day-10 mark of 1.60 is a loss of exactly $1,000.00, the dollar stop.
  Production booked `dollar_stop`.
- **Why the replay missed it.** The frozen harness rounds P&L to 10 decimals,
  which leaves the loss at $999.99999998. It fires `stop_loss` instead, on the
  same day at the same P&L.
- **The ruling (operator, 2026-10-27).** This is a boundary tie, like the
  profit-target and stop-loss ties `lib/replay_basis.py` already allows.
  `_dollar_stop_tie` accepts a stored `dollar_stop` within $0.001 of the line,
  on the same day at the same P&L. One mark tick ($0.01) short stays HARD.
  Tested in `tests/test_exit_replay_gate.py`.
- None of the four studies has a registration file; their gate is in code. So
  the ruling lives in the classifier's docstring and here, not in a
  `Resolved at build` tag.
- **Resolved at build (2026-11-27).** The same tie also lands a day late.
  META bull_put_spread 2026-09-21: credit 9.10, day-24 mark 19.10, loss
  −$1000.0000000000002. Production stops on day 24. The harness rounds first,
  misses, and stops on day 25. `_dollar_stop_tie` now also accepts a replay
  `dollar_stop` on a later day when the stored day's loss is within $0.001 of
  the line and the stored P&L reproduces. A replay on an earlier day, or a
  stored loss off the line, stays HARD.

| Calibration on 731 debit rows | Exact | Superseded | Boundary tie | Deferred fill | HARD |
|---|---|---|---|---|---|
| Before the ruling | 700 | 9 | 1 | 20 | 1 |
| After | 700 | 9 | 2 | 20 | 0 |

### Gate changes under a verdict that held

| Object | Verdict | What changed |
|---|---|---|
| [`account_sim`](../arm-index.md#account_sim) | `NOT FEASIBLE AT $25,000` | A5 now MET; G2–G5 pass |
| `account_sim-compounding` | `NOT FEASIBLE AT $25,000` | A2, A5, A6 now MET; A1, A3 still fail |
| [`bear_arm`](../arm-index.md#bear_arm) | B1 not met | B2 best variant is now the BE ratchet at .20, +0.038 [+0.001, +0.074] |
| [`bear_fast_exit`](../arm-index.md#bear_fast_exit) | `BLEED-CUT` | C6 flips to yes for TP 0.20 and 0.30 |
| [`bear_rewrap`](../arm-index.md#bear_rewrap) ARM W long_put | no single banner | CI now clears 0, +0.043 [+0.001, +0.085]; fails sign-stability by year |
| [`hedge_portfolio`](../arm-index.md#hedge_portfolio) admitted arm | `PRECONDITION-NULL` | criteria 1–3 now pass; criterion 5 still fails |

The other 32 reports kept their verdict. Some numbers moved, for example
`pbo_ledger`'s +F3 PBO[bar] rising from 23.8% to 61.4%.

### `structure_sweep` S2: `ARM B` is a pricing artifact

[`structure_sweep`](../arm-index.md#structure_sweep) was graded and recorded by
`study_review` (both analysts and the validator agree on `WIDE-NET-NULL`).
The `ARM C` lead from the interim S1 run did not replicate. Its S2 dR is
negative, with a CI that excludes 0.

| Arm | S2 n / dates | S2 dR | CI95 |
|---|---|---|---|
| `ARM C` short condor | 219 / 73 | −0.755 | [−1.747, −0.162] |
| `ARM B` short iron fly | 247 / 79 | +2.680 | [+1.495, +4.179] |

`ARM B`'s S2 figure is descriptive only. It comes from flies sold for nearly
the whole wing.

| ARM B S2, credit as share of wing width | n | Mean R | Median R | Net $ |
|---|---|---|---|---|
| ≤ 0.6 | 30 | −0.78 | +0.16 | −35,053 |
| 0.6–0.8 | 66 | +0.96 | +1.41 | +54,733 |
| > 0.8 | 157 | +3.92 | +0.08 | +594,951 |

The ten largest wins all collected 95–99% of the wing and exited at the profit
target.

**Row check, 2026-10-29: the S2 figure is almost all artifact.** A descriptive
check read every leg's quotes from the cache. It ran no test and changes no
verdict. 109 of 260 priced S2 rows are implausible:

| Reason | Rows |
|---|---|
| Exit marks break vertical-spread bounds, firing the target | 94 |
| Entry outside the fly's value range (credit > width, or a debit) | 11 |
| Entry credit over the no-arbitrage limit (width at 4%) | 4 |

The exit fault is the main one. Each leg is marked on its own print, so the
fly can show an impossible value. LRCX 2026-04-24 sold a 10-wide fly for 9.90
on 100 contracts. On exit the long 270C was marked 60.47 against the short
260C at 57.35, a fly worth −0.98. The target fired for R +88.7. Entry legs all
had bids, but at bid/ask the median >0.8-bucket credit is only 0.77 of width.

| ARM B, primary | n | Mean R | Median R | Net $ |
|---|---|---|---|---|
| S2 as recorded | 253 | +2.59 | +0.20 | +616,584 |
| S2, implausible rows out | 151 | +0.71 | −0.42 | +98,182 |
| S1 as recorded | 62 | +0.68 | — | +40,858 |
| S1, implausible rows out | 46 | +0.15 | −0.26 | +6,626 |

The surviving S2 median is negative. The remaining +$98k is tail rows sized
on width minus credit. With sizing floored at 0.2 × width it is +$41k. Scripts
and the row file were scratch work and were not kept.

Two review notes. The four no-lookahead criteria could not be graded: the
report prints no test outcome, only the split instant and join counts. All 7
G-REPRO failures are `bear_put_spread` rows; six carry `exit_fill=deferred_*`.

### What is unresolved

- **Production exits can fire on a mixed-clock mark (checked 2026-10-29).**
  Production clamps every spread's daily mark to its value range, so the
  `ARM B` impossible marks cannot occur there: 0 of 1,991 stored v4
  verticals leave their range. But a leg with a junk quote is marked at its
  last trade (`barchart_last`) or carried stale. Fired exits land on such a
  day more often than ordinary held days do:

  | Tab | Held days before exit | Exit day |
  |---|---|---|
  | v4 results | 19.4% of 15,695 | 28.7% of 696 |
  | v4 proxy | 24.2% of 18,541 | 34.0% of 697 |

  On results, 86 profit targets (+$123k) and 88 dollar stops (−$110k) fired on
  one.

  **Replay, 2026-10-29: a closing-mid exit mark lifts the book, mostly by
  cancelling dollar stops.** Production's own `_simulate` re-ran every v4 row
  from the cache. The one change: a junk-quote leg with a bid is marked at its
  closing mid, not its last trade or a stale mark. Unpatched, the engine
  reproduced 99.9% of results rows. It reproduced 98.4% of proxy rows.

  | Multi-leg, reproduced | Exits changed | Book net now | Close-mid | Change |
  |---|---|---|---|---|
  | v4 results | 137 of 1,035 | −$49,787 | −$22,306 | +$27.5k |
  | v4 proxy | 199 of 1,006 | −$138,666 | −$99,320 | +$39.3k |

  | Results, by original exit | n | Changed | Net before | Net after |
  |---|---|---|---|---|
  | `profit_target` | 347 | 49 | +$70,872 | +$54,473 |
  | `dollar_stop` | 177 | 50 | −$62,692 | −$32,126 |
  | `stop_loss` | 167 | 20 | −$17,835 | −$15,387 |

  Net is summed over the changed rows only. Median days held rises by 1.

  This is not yet a clean fix. Exits under the patch still land on a junk-quote
  day 28% (results) and 34% (proxy) of the time, now at a wide mid. More
  profit targets end with a negative net, from 2 to 7 across both tabs.
  The change picks one marking rule after seeing its effect, so it needs a
  forward grade before it counts as evidence. Adopting it is a pricing ruling,
  as the entry one-clock ruling was, and the operator's call.
- **Two scrapes are queued behind the `ARM U` loop.** They cover
  `spy_benchmark`'s 26 SPY contracts and `narrow_to_fit`'s 111 substitute
  legs (GN5). `backtests/run_logs/after_armu_queue.sh` waits for the loop and
  any other writer to exit, fetches both, pushes the backup, and re-runs
  `spy_benchmark`, `narrow_to_fit` and `mechanical_benchmark`. The log is
  `backtests/run_logs/after-armu-20261027.log`.
- `mechanical_benchmark`'s 101 pairs need no separate fetch. The `ARM U` loop
  runs the same collector over the same arms.
- **`bear_arm`'s rollback census.** The operator keeps the bear rule
  (2026-10-27). The one clause still firing is a near-zero miss in 2025. It is
  checked again at the next suite re-run.
- **The new candidates** (`emission_timing` ARM L, `hedge_timing`
  `H1-DECLINE`, `hedge_sizing` D4, `bear_rewrap` long_put) each sit at a CI
  edge or among many tries. Each one gets a PBO read and a forward grade
  before it is taken seriously.

**Next.** The re-price owed by [next-steps §2.15](../next-steps.md#s2-15) is
done. The queued scrapes are not filed in `next-steps.md`; their re-runs get
an addendum here when they land.

### Addendum 2026-11-10: the scrapes landed and unblocked nothing that grades

**The `ARM U` scrape finished, but `ARM U` still cannot be graded, and the
fetch cannot fix it.** Census floor 3 needs a median priceable share of 0.75.
It stands at 0.695 now, and at most 0.757 if every remaining contract were
fetched. The remaining contracts return empty feeds. `spy_benchmark` is back to
`DOES-NOT-BEAT`. `narrow_to_fit`'s F3 cells still await legs Barchart does not
have.

_Era v4, the bare exports of 2026-10-26 (book 1,806 rows, 279 dates), code
bb945a6. The loop ran 2026-10-22 to 2026-11-09 with `--no-v3`. The queue ran
2026-11-10 02:43–03:11Z. Each report is appended to
[study-results](../study-results/README.md), uncommitted._

| Study | Verdict | What blocks the rest |
|---|---|---|
| [`spy_benchmark`](../arm-index.md#spy_benchmark) | `DOES-NOT-BEAT`, by pick and by date | nothing; 382 SPY wraps built, 0 awaiting |
| [`mechanical_benchmark`](../arm-index.md#mechanical_benchmark) | `SAME-TICKER READ — ARM U NOT BUILT` | floors 3 and 4b, on `ARM U` |
| [`narrow_to_fit`](../arm-index.md#narrow_to_fit) F3 cells | `AWAITING SCRAPE` | GN5; the substitute fetch got 1 of 31 legs |

- **Why the `ARM U` fetch stopped.** The loop stopped itself at 243
  contracts, after nine chunks fetched none of them. Every one returned an
  empty feed, not a 404. Floor 4b counts 242 of them as still to fetch, and
  1,672 universe wraps wait on them.
- **The floor is not lowered.** The registration fixes 0.75. So `ARM U` and the
  study-level verdict stay unread unless a later registration changes the
  universe or the floor before any `ARM U` outcome is seen.
- **The same-ticker arms do not clear.** Neither `ARM M1` nor `ARM M2` clears
  C1–C2. The gains are gross of costs.

| Arm | Pairs | Gain in mean R, CI95 |
|---|---|---|
| `ARM M1` | 384 | +0.015 [−0.065, +0.092] |
| `ARM M2` | 350 | −0.009 [−0.121, +0.103] |
| `ARM M2L`, declared secondary | 373 | −0.021 [−0.119, +0.070] |

- **v3 is not read.** Its `ARM U` legs were left out of the loop on purpose.
  Its same-ticker floors also stay `AWAITING`.

**Next.** [`mechanical_baseline`](#2026-10-26--mechanical_baseline-registered-a-weekly-spy-call-spread-as-the-replacement-candidate)'s
fetch was waiting on this loop and can now run. `selloff_put_diagonal`'s leg
fetch follows it.

---

## 2026-10-26 — mechanical_baseline registered: a weekly SPY call spread as the replacement candidate

**`mechanical_baseline` is registered, and no module exists yet.** It asks whether a fixed SPY
ATM/+5% call spread, bought weekly, makes money on its own. It also asks whether that spread beats
SPY's drift, a random ticker and the v4 book. Nothing ships.

_Registration: [`mechanical_baseline.md`](../pre-registrations/f1_selection/benchmark/mechanical_baseline.md),
accepted by the operator 2026-10-26 · census counted offline from the option cache index the same
day, while `mechanical_benchmark`'s `ARM U` fetch loop was running._

**In production.** Nothing changes. It is not a
[`programme_gate`](../pre-registrations/f4_deployment/programme_gate.md) input. The gate still reads
`WAIT`, and retiring the analysis before it fires stays an operator decision.

**Why.** On 2026-10-23 the operator chose to go fully mechanical.
[`mechanical_benchmark` ARM M1](../arm-index.md#mechanical_benchmark) and `spy_benchmark` showed the
mechanical spread at least matching the picks. Both were relative and gross, and both ran on the
picks' dates. This study tests the spread on its own schedule, net of commission.

**The design.** [`ARM X`](../arm-index.md#mechanical_baseline) is the rule. It is graded against
zero, against SPY shares by monthly Jensen alpha (`ARM H`), against `ARM U`'s random tickers
(`ARM RND`), and against the v4 book (`ARM BK`). Universe, cadence and target DTE are parameters
printed both ways; PBO runs across the twelve cells.

**The census.** The primary is nearly cached.

| Object | Count |
|---|---|
| Weekly SPY trades built, `window A` (2024-01-10 → 2026-09-22) | 116 of 141 |
| Weekly SPY trades built, `window B` (2022-03-01 → 2024-01-09) | 90 of 97 |
| Contracts to fetch, primary | 42 |
| Contracts to fetch, every parameter cell | about 3,000 |
| `ARM U` slot dates sharing the rule's date and expiry, daily cadence | 147 |

**Next.** A new item in [`next-steps.md`](../next-steps.md): build the module, then run the 42-contract
fetch after the `ARM U` loop finishes. The forward read starts 2026-10-27.

---

## 2026-10-23 — heavy hedging in the flow does not forecast SPY; it arrives after the fall has begun

**Finding.** The operator remembers heavy hedging in the flow coming before
market falls. [`baseline_read`](../arm-index.md#baseline_read) tested the
mechanical form of that memory and prints `NO-FORECAST`. Heavy index put
flow, read as the top fifth of its own trailing 60-session window, was
followed by a slightly higher SPY return and a slightly deeper drawdown over
21 sessions. Both sit inside their intervals. Nothing ships.

The memory is real, but it runs the other way. Over the five sessions before
a heavy-hedging date SPY had already fallen, against a rise before the rest.
The hedging shows up with the fall, not ahead of it.

**What it read.** The `BaselineDaily` tab, built by `lib/baseline.py` from
each day's own scrape with no model involved. Three metrics, each as a
trailing percentile: index put premium share (SPY, QQQ, IWM), the ETF
section's put share, and the share of the top fifty stocks whose put premium
beats their call premium. A `HEAVY` date sits at or above the 0.80 point of
its own window; every contrast is `HEAVY` minus `REST`.

| Population | Count |
|---|---|
| Baseline rows exported 2026-10-23 | 681, from 2024-01-04 to 2026-10-22 |
| In-sample signal dates, pre-seal, closed windows | 599 in 31 blocks |
| Dates with an index put-share percentile | 590 |
| `HEAVY` dates / blocks on the index put share | 149 / 28 |
| Rows built after the fact, lag over 7 days | 584 of 681 |

```
>>> baseline_read P1 (index put share, top quintile of 60-session window vs rest, 21d SPY return): NULL <<<
>>> baseline_read P2 (same cut, 21d drawdown depth): NULL <<<
>>> baseline_read READ (P1+P2, Holm m=2): NO-FORECAST <<<
>>> baseline_read SECONDARY (ETF put share S1/S2, breadth S3/S4, Holm m=4): S1 NULL S2 NULL S3 NULL S4 NULL <<<
>>> baseline_read FORWARD (signal dates from 2026-09-23, read after the seal lifts): STILL-OPEN <<<
```

| Contrast | Heavy minus rest, pp | 95% CI | Word |
|---|---|---|---|
| P1, 21-session return, index put share | +0.52 | −1.00 to +1.90 | `NULL` |
| P2, 21-session drawdown depth, index put share | +0.71 | −0.38 to +2.08 | `NULL` |
| S1, return, ETF put share | +1.07 | −0.56 to +2.54 | `NULL` |
| S2, drawdown, ETF put share | +0.64 | −0.41 to +2.03 | `NULL` |
| S3, return, breadth | +0.74 | −0.29 to +1.79 | `NULL` |
| S4, drawdown, breadth | +0.08 | −0.52 to +0.74 | `NULL` |

Intervals are 95% block bootstraps on shared draws, where a block is 21
sessions of the SPY calendar. Holm runs over the two primaries and over the
four secondaries. Planted power passes: a 3-point shift on the heavy dates is
detected in every one of 200 simulations. The design-power table detects a
2-point warning-side shift in every simulation. A 1-point one is detected in
78 of 100.

**Why the memory feels true.** Printed only, never graded.

| Tape around a heavy index-hedging date | `HEAVY` | `REST` | Difference | 95% CI |
|---|---|---|---|---|
| Same-day SPY move, pp | −0.61 | +0.29 | −0.90 | −1.23 to −0.66 |
| Prior five sessions, pp | −1.29 | +0.85 | −2.13 | −2.80 to −1.56 |
| Mechanical label on the date, `BULL` / `RANGE` / `BEAR` | 56 / 20 / 73 | 339 / 41 / 61 | — | — |

Heavy put flow arrives on down days inside down weeks, and 93 of the 149
heavy dates carry a mechanical `RANGE` or `BEAR` label. The hedging is a
response to a fall already under way. By the time it is heavy, the next 21
sessions look like any other.

**Hedging near highs and hedging in a fall.** The framework's hedge-pressure
qualifier means hedging while the indexes sit near highs. Inside the
mechanical `BULL` stratum, heavy hedging was followed by a shallower drawdown.
Inside the non-`BULL` stratum it was followed by a deeper one. Both intervals
span zero. The first half matches the printed twin in `market_read`, where
hedge-pressure-labelled dates drew down less.

| Stratum, index put share | P1 return, pp | P2 drawdown, pp |
|---|---|---|
| Mech `BULL`, 56 heavy vs 339 rest | +0.81 [−0.15, +1.70] | −0.32 [−0.93, +0.30] |
| Mech non-`BULL`, 93 heavy vs 102 rest | −0.52 [−1.57, +0.91] | +0.98 [−0.06, +2.02] |

**Printed cuts.** The dose-response by percentile fifth is not monotone: the
lightest and the heaviest fifths both earned the most, and the heaviest fifth
drew down the deepest. Spearman rho between percentile and either outcome
stays within ±0.10 for every metric. The level twin, the nine-cell
threshold-by-window grid, both halves by time, the 42-session block and the
next-close start all print `NULL` with the same signs.

Two window cuts print `HEDGE-CONTRARIAN` on a secondary: heavy ETF put flow
excluding March–April 2025, and heavy breadth excluding February–April 2026,
each followed by a higher return. Printed only; they re-grade nothing. The
`LIVE`-only cut holds 4 blocks and reads `UNDERPOWERED`. The mean put share
shows no step at the `LIVE` boundary, so the two collection modes look alike.

**Sizing.** Nothing changes. The shipped
[sizing rule](../../docs/deployment-rules.md#s2-sizing) keys on the mechanical
[dip flag](../glossary.md#dip-date); the day's put flow adds no forecast on these
dates. The two studies together say the same thing from both sides: neither
the model's label nor the flow metric behind it forecasts SPY.

**Provenance.** Registration
`research/pre-registrations/f1_selection/regime/baseline_read.md`, written
before the first run; module
`scripts/backtest_study/f1_selection/regime/baseline_read.py`; report
`backtests/study_output/baseline_read-latest.txt`; record
[`study-results/f1_selection/regime/baseline_read.md`](../study-results/f1_selection/regime/baseline_read.md).
`study_review`: both analysts agree on every criterion, no verdict
disagreements, no number mismatches; one disclosure violation on an incomplete
header quote. The runner labels the run era v4 and its fingerprint omits the
baseline export ([`next-steps.md`](../next-steps.md) §2.17). The report's line
`SPY sessions spanned (readable)` counts readable rows; the registration's 703
is the spanned-session count.

**Next steps.** The forward read opens when the seal lifts and needs 20 heavy
dates in 6 blocks. No second study follows from a `NO-FORECAST`.

## 2026-10-23 — the market regime label does not forecast SPY; the ten names show one fragile flag

**Finding.** Two studies were registered and run today, on v4 with a v3
replication. Nothing ships.

[`market_read`](../arm-index.md#market_read) asks whether the model's MARKET
[regime](../glossary.md#regime) label forecasts SPY over the next 21 sessions.
On v4 it does not. It also adds nothing beyond the
[mechanical label](../glossary.md#mech_cell) computed from the same closes. The
study prints `READ NO-FORECAST`.

[`ticker_pattern`](../arm-index.md#ticker_pattern) asks whether the ten
most-traded names carry an effect of their own once the week, the play's
direction and its side are held fixed. On v4 the omnibus test clears 5% and
flags GLD. The flag sits within simulation error of its bar, disappears on
real-priced rows, spans zero in effect size and rests on backfilled dates. v3
reads `NULL`.

The operator asked for push-back on unreliable evidence. The largest item is
not a verdict but a census: most of the regime labels in the book were not
forecasts when they were written.

### The regime labels were mostly written after the fact

Only the labels written within a day of their date were forecasts. The rest
were produced in August and September 2026 for dates back to January 2024, by
a model whose training data may cover those months.

| MARKET rows, by lag from date to `created_datetime` | v4 | v3 |
|---|---|---|
| LIVE, 0 or 1 day | 47 (28 before the seal) | 23 |
| NEAR, 2 to 7 days | 3 | 1 |
| RETRO, more than 7 days | 251 | 116 |
| BEAR labels in the LIVE bin | 0 | 0 |
| BEAR labels in the RETRO bin | 13 | 30 |

Every BEAR label ever written is retrospective. The live sample has only ever
said BULL or RANGE, on a bull tape. The repo acknowledged this risk in
`ticker_class` and had never tested it. `market_read` registers the test as
its recall contrast, which prints `STILL-OPEN` today because LIVE holds 28
pre-seal dates in two bootstrap blocks. It reaches its floor around April 2027
at the earliest.

Two more items on the label itself:

- The label is free text with 49 distinct heads on v4. The loader and the
  production tier rule read it by whole-string substring, which finds BEAR on
  22 pre-seal dates where the head says 13. Filed as
  [next-steps §2.16](../next-steps.md#216-the-regime-label-is-read-by-substring-in-four-places--open-filed-2026-10-23).
- On v3, both dates that carry two MARKET rows disagree on direction, BEAR
  against RANGE. The same tape, analysed twice, got opposite regimes.

### `market_read` on v4: neither label forecasts the next 21 sessions

Figures are percentage points of 21-session forward SPY log return, or of
drawdown depth for P3. Intervals are 95% block bootstraps on shared draws. A
block is 21 sessions of the SPY calendar, and v4 has 33 of them.

| Contrast | Estimate | [CI](../glossary.md#ci) | Arms (dates / blocks) |
|---|---|---|---|
| P1, model BULL minus non-BULL | −1.00 | [−2.26, +0.39] | 157/32 vs 123/30 |
| P1m, mechanical BULL minus non-BULL, same dates | −0.75 | [−2.66, +1.27] | 184/29 vs 96/21 |
| P1 minus P1m, paired | −0.25 | [−1.25, +0.78] | shared draws |
| P2, P1 inside mechanical-direction strata | −0.72 | [−1.69, +0.33] | BULL stratum weight 0.81 |
| P3, drawdown depth, model E-VOL minus other | +1.08 | [−0.13, +3.08] | 68/22 vs 212/33 |
| P4, recall, RETRO minus LIVE on P2 | +0.11 | [−0.99, +1.35] | floors not met |

```
>>> market_read P1 (model BULL - non-BULL, 21d fwd SPY, v4 pre-seal): NULL <<<
>>> market_read P2 (P1 within mech direction): NULL <<<
>>> market_read READ (P1+P2): NO-FORECAST <<<
>>> market_read P3 (sizing, E-VOL, 21d drawdown, Holm m=2): NULL <<<
>>> market_read P4 (recall, RETRO - LIVE): STILL-OPEN <<<
>>> market_read FORWARD (P1, P2, dates after registration): STILL-OPEN <<<
```

The point estimates run the wrong way. SPY rose about one point less after a
model-BULL date than after the rest, and the mechanical label reads the same.
The printed cut excluding February to April 2026 is `CONTRARY`, with its
interval below zero; it is printed only and re-grades nothing. P3 says E-VOL
dates fell about one point deeper, but the interval spans zero and the
Holm-adjusted p is 0.20. On v3, P1 is `UNDERPOWERED` because its BULL arm
covers 11 blocks against a floor of 12; P2 and P3 read `NULL`.

**Sizing.** The operator sizes trades on this label. The shipped
[sizing rule](../../docs/deployment-rules.md#s2-sizing) never read it: it keys on
the mechanical [dip flag](../glossary.md#dip-date). On this evidence the label
carries no measured information about SPY's next month, in direction or in
drawdown. The mechanical cell is causal, on every row, and reads the same
closes.

### `ticker_pattern`: one omnibus pass, one flag that does not hold its weight

```
>>> ticker_pattern P1 (omnibus, ten names, v4): TICKER-EFFECT <<<
>>> ticker_pattern P2 (per-name, Holm m=10, split-half): FLAGGED GLD <<<
>>> ticker_pattern PBO (CSCV, pick-the-best-name): 0.274 <<<
```

| Gate or check, v4 | Value |
|---|---|
| P1 permutation p (T 0.817) | 0.0383, "selection fragile" |
| GP0 names at the floor | 10 of 10, bar 8 |
| GP1 informative share | 0.823 |
| GP2 planted +0.50 R detected | 0.975 |
| PBO, pick the best name | 0.274 (fragile band) |
| PBO on monthly meanR, diagnostic | 0.674 |
| GLD Holm-adjusted p | 0.047 against a bar of 0.05 |
| GLD effect size, θ | +0.281, CI [−0.074, +0.606] |

| P1 on a different cut, v4 | p |
|---|---|
| strata by date and direction | 0.0585 |
| strata by month, direction and side | 0.0022 |
| without March to April 2025 | 0.0306 |
| without February to April 2026 | 0.0602 |
| real-priced rows only | 0.356 |
| complete rows only | 0.0474 |

Why the GLD flag is weak:

- Its Holm-adjusted p is within Monte Carlo error of the bar; another seed
  could unflag it. The seed is fixed, so the record stands.
- On real-priced rows the omnibus reads p = 0.356, and GLD is 27 real rows
  against 66 tweak-proxy rows, which price a substituted contract.
- Its effect-size interval includes zero.
- 61 of its 64 graded rows are RETRO. Gold's 2024 to 2026 rally is the plain
  explanation, and holding week, direction and side fixed cannot remove one
  underlying's own move.
- v3 reads `NULL` (omnibus p 0.072, PBO veto 0.533). TLT is negative in both
  eras but fails Holm; it is printed, not flagged.
- The exports predate the one-clock re-price. The registration names the
  post-re-price export as the read of record, so step 3 waits on that run.

The ten names, described (v4, outcome rows, never graded):

| Name | n | real / proxy | Main direction | Credit | Win | [meanR](../glossary.md#meanr) | Median R | LIVE / RETRO |
|---|---|---|---|---|---|---|---|---|
| IWM | 132 | 75 / 57 | bear 85% | 5% | 36% | −0.151 | −0.758 | 3 / 106 |
| SMH | 91 | 54 / 37 | bear 65% | 22% | 56% | +0.215 | +0.644 | 6 / 74 |
| TLT | 73 | 36 / 37 | bull 52% | 12% | 33% | −0.350 | −0.640 | 2 / 58 |
| QQQ | 50 | 34 / 16 | bear 62% | 14% | 52% | +0.091 | +0.292 | 3 / 39 |
| GLD | 93 | 27 / 66 | bull 88% | 56% | 78% | +0.252 | +0.673 | 3 / 61 |
| NVDA | 135 | 87 / 48 | bull 73% | 16% | 52% | +0.073 | +0.031 | 4 / 92 |
| TSLA | 81 | 47 / 34 | bull 51% | 27% | 44% | −0.107 | −0.175 | 0 / 59 |
| META | 62 | 39 / 23 | bull 74% | 29% | 45% | −0.199 | −0.155 | 3 / 47 |
| MU | 63 | 36 / 27 | bull 78% | 62% | 46% | +0.029 | −0.195 | 9 / 47 |
| AMD | 50 | 24 / 26 | bull 76% | 46% | 44% | −0.299 | −0.421 | 4 / 42 |

Read the table as description. The design-power print says a `NULL` here
would still leave room for a single-name shift of about 0.4 R, and the
`TICKER-EFFECT` it did print is carried by the proxy rows.

**Step 3, "analyse more".** The registered rule opens a second registration
when the omnibus passes and a name is flagged, on the read of record. That read
is the post-re-price run, not this one. If GLD stays flagged there, the next
ten names get their own registration and GLD gets a closed cut list. If it
drops, step 3 closes on these dates.

**Provenance.** Registrations
[`market_read.md`](../pre-registrations/f1_selection/regime/market_read.md) and
[`ticker_pattern.md`](../pre-registrations/f1_selection/benchmark/ticker_pattern.md),
both dated today, written before either study ran. Reports
`backtests/study_output/market_read-latest.txt` and
`ticker_pattern-latest.txt` (v4), with the v3 runs beside them as
`-v3-20261023.txt`. Records under `study-results/`. Exports dated 2026-10-21.
Working tree, uncommitted at the time of writing.

**Next steps.** [§2.16](../next-steps.md#216-the-regime-label-is-read-by-substring-in-four-places--open-filed-2026-10-23)
is filed. `ticker_pattern` owes a re-run on the post-re-price export.
`market_read`'s recall and forward contrasts open as live dates accrue and the
[sealed window](../glossary.md#sealed-window) lifts.

## 2026-10-23 — every leg of an entry now fills at the same close

**Every leg of an entry now fills at the entry day's closing bid/ask, and the
v4 book loses more on it, most of all on the proxy tab.** The code is built and tested; no stored row is re-priced yet.
The operator ruled twice on 2026-10-23. A spread is one combo order at mid,
so its legs share one clock. A bought leg on a wide but two-sided quote fills
at that mid too ("option C"). This resolves
[next-steps §2.15](../next-steps.md#s2-15).

_Offline re-simulation of the v4 exports of 2026-10-21 16:32, old code
against new on the option cache as it stood, with no fetch. Results: all
1,103 rows. Proxy: the 904 `strike_expiry_tweak` rows. The old code
reproduces every stored entry price._

### The rule

| A leg's closing quote | Fill |
|---|---|
| Two-sided, not junk | The mid of Bid and Ask, `barchart_close_mid` |
| Junk, leg sold | The bid, 0 with none, `barchart_close_side` |
| Junk with a bid, leg bought | The mid, `barchart_close_mid_wide` |
| Junk with no bid, leg bought | Refused, `junk_entry_quote` |
| None that day | The entry waits for a day every leg quotes |

No `Open` print, no `Latest` and no earlier day's snap fills a leg. A bounded
structure that nets outside its payoff range is refused
(`entry_outside_bounds`). Daily marks and exits do not change. The rule
lives in `simulate.entry_day_fill`, and the research mirrors import it.
Detail: [`docs/backtest-reference.md`](../../docs/backtest-reference.md#one-clock-at-entry-2026-10-23).

### What it does to the stored rows

| Export | Rows | Entry changed | Newly refused | Entry day moved | Net P&L, old | Net P&L, new |
|---|---|---|---|---|---|---|
| v4 results | 1,103 | 1,070 | 16 | 2 | −$15,725 | −$30,954 |
| v4 proxy | 904 | 880 | 11 | 0 | −$30,260 | −$111,492 |

| Export, old `entry_source` | Rows | Entry changed | Newly refused | P&L, old | P&L, new |
|---|---|---|---|---|---|
| Results, all Open | 1,056 | 1,037 | 10 | −$4,763 | −$14,710 |
| Results, Open + side | 35 | 29 | 6 | −$11,100 | −$15,632 |
| Results, other | 12 | 4 | 0 | +$137 | −$612 |
| Proxy, all Open | 858 | 843 | 7 | −$9,032 | −$96,077 |
| Proxy, Open + side | 42 | 37 | 4 | −$27,611 | −$21,798 |
| Proxy, other | 4 | 0 | 0 | +$6,383 | +$6,383 |

- **The new prices drive the move.** Re-pricing alone moves results by
  −$19,307 and proxy by −$84,752. The refused rows held little either way.
- **The wide-mid legs carry most of it.**

  | Export | `barchart_close_mid_wide` legs | On rows | Those rows, old P&L | New P&L |
  |---|---|---|---|---|
  | v4 results | 215 | 209 | −$37,841 | −$58,579 |
  | v4 proxy | 178 | 177 | −$38,222 | −$83,867 |

- **The refusals:** results 11 `junk_entry_quote`, 4
  `credit_priced_to_debit` and 1 `entry_outside_bounds`. Proxy has 6, 3
  and 2. Each junk refusal is a bought leg with no bid on its fill day.
- The two motivating rows: VST 2025-01-22 now enters at 10.08, its close,
  not 29.10. SMH 2026-06-04 enters at 21.10 instead of 4.25. Its +$6,277
  becomes −$1,518.

### Why not refuse the wide quotes

The first build refused every bought leg on a junk quote. That dropped 225
results rows and 188 proxy rows. Those rows had lost $41,919 and $41,741
under the old prints, so **refusing would have flattered the book by about
$42,000 per tab**. It removes losers, which is survivorship, not a better
price.

| Choice | Results rows priced, their P&L | Proxy rows priced, their P&L |
|---|---|---|
| A. Refuse | 0 of 225 | 0 of 188 |
| B. Wait for a later day all legs price | 115, −$26,888 | 91, −$14,546 |
| C. Mid when a bid exists (ruled) | 209, −$58,579 | 177, −$83,867 |

**Next.** [next-steps §2.15](../next-steps.md#s2-15) is resolved, and both v4
tabs wait for a `--redo`. Until then `bear_rewrap`'s G-REPRO and
`narrow_to_fit`'s GN3 fail on stored rows.

---

## 2026-10-22 — spread entries mix times of day, a few rows carry large P&L

**About 1% to 2% of v4 spread rows enter at a price the same day's close
disagrees with by more than a quarter of the payoff range.** On those rows
the realized P&L is mostly that gap. Nothing ships: production is
unchanged, and a three-part fix is filed for the operator in
[next-steps §2.15](../next-steps.md#s2-15).

_Era v4, exports of 2026-10-21 16:32. Only rows with a bounded payoff
count; the table gives the row counts. The v3 frozen exports were run for
comparison._

**What happens.** The backtest prices each leg of a spread on its own.

- A clean leg fills at its `Open` column, the contract's first trade of the
  day at whatever time it came.
- A junk sold leg fills at the closing bid (rule of
  [2026-09-24](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-24-earlier--backtest-pricing--a-junk-quote-is-no-longer-a-price-a-mark-or-a-spread),
  built on the side-aware fill of
  [2026-09-19](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-19--backtest-entry-pricing--a-sold-leg-with-no-bid-fills-at-0-and-a-debit-that-prices-to-a-credit-is-refused)).
  One spread can pair a morning print with a closing bid.
- On a day with no volume, Barchart repeats the last trade in `Open`, and
  the clean-leg path takes it without a volume test.

SMH 2026-06-04 shows the first case. The 600P was bought at its 74.95 Open,
and the 565P sold at its 70.70 closing bid after SMH fell 9%.

| Row | Fill | Closing mark | Width | Contracts | Realized |
|---|---|---|---|---|---|
| SMH 2026-06-04 bear put 600/565 | 4.25 debit | 25.20 | 35 | 3 | +$6,277, [R](../glossary.md#r) 4.9 |
| VST 2025-01-22 bear put 150/110, stale Open | 29.10 debit | 10.08 | 40 | 1 | −$1,905 |

**Evidence.**

| Export | Rows | Gap > a quarter | Of them, Open print beside a closing bid | Gap rows P&L | All rows P&L |
|---|---|---|---|---|---|
| v4 results | 1,056 | 10 | 5 | −$307 | −$3,460 |
| v4 proxy | 869 | 15 | 9 | −$12,031 | −$29,845 |

- Rows that pair an Open print with a closing bid are 4% of the v4 book
  and hold 14 of its 25 gaps.
- No v4 row lies outside its payoff range. On v3, 9 rows do, and today's
  gates would refuse 3 of them.
- A row near a bound is usually a cheap far-out spread the close agrees
  with, not a bad fill.

**Studies.** `structure_sweep`, `bear_rewrap`, `narrow_to_fit` and the
studies that call `bear_rewrap.net_entry` share the per-leg fill. The
`structure_sweep` iron-butterfly arm leans on credits above 0.8 of the
wing width, the shape this fault can produce. Its rows were not checked
one by one.

**Next.** New item [next-steps §2.15](../next-steps.md#s2-15): a bounds gate,
one clock per entry, and a gap backstop, each printed both ways on the next
re-price.

---

## 2026-10-22 — the 2026 book, described: break-even before one strangle, no cut proven better

**Finding.** The 366 closed 2026 plays on v4 BacktestResults lost $18.7k net.
One CAR short strangle lost $17.9k of that. Without it the book is flat.
No strategy cut beats the book with a 95% interval clear of zero.

This is a descriptive pass, not a study. Nothing was registered. About 30
cuts were read, so one or two intervals clear of zero is chance-sized.

Population: `analysis - BacktestResults.csv` exported 2026-10-21, signal dates
2026-01-06 to 2026-10-20, 111 sessions. All rows are `commission_only`. The 87
2026 rows on `v3_BacktestResults` predate the cost model and are not pooled.

**This pass read sealed rows.** It read the bare export, not `load_book()`, so
the [holdout seal](../glossary.md#sealed-window) did not apply.

| Sealed rows read (signal ≥ 2026-09-23) | Count |
|---|---|
| rows | 83 |
| signal dates | 17 |
| closed rows | 12, net −$15,695 |

The seal's census stays a count. Every table below includes those rows. The
seal's own first read is still unspent, but its rows are no longer unseen by
the drafter, and `structure_sweep` discloses that.

| Book | n | Win rate | Net | Avg / trade (95% CI) | Profit factor |
|---|---|---|---|---|---|
| closed | 366 | 48% | −$18,690 | −$51 (−219, +93) | 0.90 |
| closed, CAR strangle removed | 365 | 48% | −$823 | about −$2 | 0.99 |
| open, marked at data end | 130 | 39% | −$8,764 | −$67 (−133, +1) | 0.63 |

Average win $1,018, average loss $1,020. Closed max drawdown −$26.8k,
in exit order. Median hold 21 days. Commissions were $2,239.

| Cut (closed) | n | Net | Avg (95% CI) | PF |
|---|---|---|---|---|
| bear direction | 150 | +$6,670 | +$44 (−151, +261) | 1.09 |
| bull direction | 209 | −$16,100 | −$77 (−216, +59) | 0.84 |
| [tier](../glossary.md#tier) A | 44 | +$8,566 | +$195 (−139, +515) | 1.47 |
| tier B | 91 | −$20,032 | −$220 (−425, −20) | 0.61 |
| tier C | 201 | −$8,850 | −$44 (−323, +179) | 0.92 |
| VETO | 30 | +$1,625 | +$54 (−286, +384) | 1.15 |
| `score_total` ≤ 25 | 177 | +$20,174 | +$114 (−167, +350) | 1.23 |
| `score_total` > 30 | 132 | −$39,852 | about −$300, CI below 0 | 0.55 |

Tiers come from `ladder_tier()` with no short-leg delta. Tier B is the only
ladder tier whose interval is clear of zero, and it is clear on the losing side.

Two leads are worth a registration, not a rule:

- Higher `score_total` lost more. Both buckets above 30 sit below zero.
- The vetoed plays made money in 2026 (n = 30).

The exit rule earned about 10 points of premium per trade over holding to the
path end: −0.7% against −10.9%. Profit targets took 97% where holding gave 62%.
The dollar stop cost the other way: −80% against −60% held.

### Market cuts: the regime labels read contrary; VIX and SPY at entry do not

Same closed book, CAR strangle removed (n = 359 bull or bear plays). Intervals
below resample whole sessions, because plays on one date share one tape.

| Cut | n | Net | Avg (95% CI, by session) |
|---|---|---|---|
| play agrees with its ticker's `regime` | 201 | −$45,329 | −$226 (−377, −76) |
| play against it, or label neutral | 158 | +$35,900 | +$227 (+52, +412) |
| bull play, analysis market BULL | 108 | −$30,320 | −$281 (−491, −80) |
| bear play, analysis market BULL | 48 | +$21,514 | +$448 (+43, +898) |
| bull play, analysis market RANGE | 95 | +$14,699 | +$155 (−39, +330) |

Agreeing with the label loses in both halves of the year. Only July–October is
clear of zero on its own (−$365, CI −576 to −162). The open marks agree.

VIX level, VIX 5-day change, SPY 20-day return and SPY versus its 50-day mean
show no rank correlation with return on risk (all |ρ| ≤ 0.12, p ≥ 0.09). SPY's
move over the hold does: ρ +0.36 for bull plays, −0.43 for bear. That move is
not known at entry, so the book is a direction bet on SPY.

The ticker `regime` is free text. "Agrees" means it starts with the play's
direction word; 73 labels start with neither. This is post hoc, about 40 cuts
in, and needs a registration before it can mean anything.

### `price_vector` (PxVec): trading with the ticker's trend lost

`price_vector` is joined from AnalysisClaude on the shared identity key (495 of
496 rows match). "Aligned" is PxVec times the play's sign: + means the play
follows the ticker's own price trend. Same 358-row closed book.

| Aligned PxVec | n | Net | Avg (95% CI, by session) | PF |
|---|---|---|---|---|
| −1 to −0.6, strongly against trend | 48 | +$28,268 | +$589 (+124, +1,052) | 2.93 |
| −0.6 to −0.2 | 45 | +$11,067 | +$246 (+4, +510) | 1.72 |
| −0.2 to +0.2 | 41 | +$8,928 | +$218 (−142, +616) | 1.56 |
| +0.2 to +0.6 | 81 | −$15,925 | −$197 (−418, +50) | 0.66 |
| +0.6 to +1, strongly with trend | 143 | −$42,458 | −$297 (−470, −115) | 0.49 |

The order is monotone across all five buckets. Spearman ρ with return on risk
is −0.20 (p < 0.001). It is strongest on bull plays (ρ −0.29) and weak on bear
plays (ρ +0.13, p 0.12). Both halves of the year keep the order; only
July–October is clear of zero alone. The open marks agree.

Most plays (224 of 358) follow the trend. This is likely the mechanical form of
the regime-label result above, since the labels quote PxVec. Same caveat: post
hoc, unregistered.

### The 2026 tape: an index uptrend, then a flat band

SPY rose 12.6% from January to 20 October, with a March low of 632. From May
it held a 747–779 band. The mechanical labels read 115 BULL, 43 RANGE and 43
BEAR sessions. So the range is mostly at the ticker level and in the second half.

VIX closed above the next 20 sessions' SPY realized vol on 96% of days, by 5.5
points on average. That gap is not a tradable premium on its own:
[`index_vrp`](24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-12--index_vrp-a-short-spy-condor-shares-the-books-bad-months-not-its-bad-days)
found none in SPY straddles settled at expiry. A neutral structure on the
flagged single names is untested.

### `structure_sweep` S1, interim: `WIDE-NET-NULL`

Registered the same day
([registration](../pre-registrations/f3_structure/structure_sweep.md)). S1 only;
S2 waits on a fetch of about 5,000 contracts.

| Arm | n / dates | Paired dR (95% CI, by date) | Holm p |
|---|---|---|---|
| `ARM F` flipped | 331 / 90 | +0.011 (−0.115, +0.140) | 1.000 |
| `ARM C` short condor | 36 / 30 | +0.259 (+0.047, +0.440) | 0.125 |
| `ARM B` short iron fly | 65 / 43 | +1.044 (+0.027, +2.451) | 0.239 |
| `ARM K` call calendar | 70 / 46 | +0.181 (−0.118, +0.448) | 1.000 |
| `ARM D` long straddle | 105 / 57 | −0.073 (−0.253, +0.105) | 1.000 |
| `ARM G` long strangle | 88 / 53 | −0.037 (−0.270, +0.219) | 1.000 |

- **Run 1 was wrong and is kept aside.** Its pickers had no tolerance, so a
  sparse cache gave a "0.16-delta" leg at 0.93. The tolerances came after it.
- **`ARM B` is a fill artifact.** Its median R is −0.09. The mean comes from
  flies whose four legs filled at separate `Open` prints and netted nearly the
  full wing. That is production's entry rule, so stored rows may carry it too.
- **`ARM C` is the one lead.** It needs S2 to replicate.

---

## 2026-10-21 — pending open rows leave the outcome book

**A trade still inside its path window is no longer graded as an outcome.**
The study loader drops it and says how many it dropped. Nothing ships:
production, the backtest and the tabs are unchanged.

Operator ruling, 2026-10-21, made by the main session on the operator's
delegation. Population: the pre-reprice v4 exports in
`backtests/to_evaluate/`, exported 2026-10-21 13:34, before the in-place
re-price finished. Their latest `path_data_end` is 2026-10-16.

### The rule

- An `open_at_data_end` row whose path window has NOT closed is **pending**.
  Outcome studies exclude it.
- An `open_at_data_end` row whose window HAS closed stays a
  [`cap_open`](../glossary.md#cap_open) outcome at its last mark, as ruled on
  [2026-09-28](23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-09-28--loader-rulings-and-suite-re-run--the-book-reads-again).
  Its data simply stopped, often because the contract stopped quoting.
  Dropping it would drop illiquid losers.

Why: a trade still inside its window is graded on an interim mark. Since
`308be6a` the daily loop re-prices these rows in place, so each one becomes
an outcome on its own once it finishes.

### How the window is decided

- **Window end.** `signal + min(nearest leg DTE, path cap)`. The loader calls
  production's own `path_end()` in `scripts/backtest/shared/history.py`. That
  is the function `plays.build_needed_ends` uses, and the same end
  `simulate._simulate` computes. The [path cap](../glossary.md#path-cap) is 120
  days.
- **As-of.** The latest `path_data_end` across both exports, called the
  export's data end. It is a property of the data. A file's mtime changes on
  a copy, and the latest signal date can trail the data.
- **Closed.** No weekday session falls after the as-of and on or before the
  window end. A window ending on a Saturday is closed by the Friday before.

### What it does to the current exports

Counts are rows in each file, before the loader's own filters.

| Export | `open_at_data_end` | Pending, excluded | Window closed, kept |
|---|---|---|---|
| `BacktestResults` | 210 | 163 | 47 |
| `BacktestProxy` | 84 | 65 | 19 |

These are the pre-reprice exports. The re-price running now will finish
some pending rows and move their data end, so the next export's counts
will differ.

### What moved on the refreshed exports (2026-10-21 14:48)

**The flow layer's keep-or-retire picture did not move, but `PG-M` is now
unread.** The gate still reads `WAIT`. Nothing ships.

The exports now hold 1,103 results, 2,142 proxy and 3,546 analysis rows. The
re-price and the 10-19/10-20 plays finished. The loader excludes 188 pending
rows and keeps 16 closed-window `cap_open` rows.

| Input | Before (2026-10-15 / 10-12) | Now (2026-10-21) |
|---|---|---|
| `dip_buy` forward | `STILL-OPEN`, 0 of 30 dates per arm | `STILL-OPEN`, 0 of 30 dates per arm; 27 rows on 11 signal dates sealed |
| `dip_buy` SPY census | 2 days since 2026-09-23, 0 below | 20 days, 3 below the 50-day SMA |
| `dip_buy` v4 Tier A+B, below - above (post hoc) | `+0.096  CI95 [-0.164, +0.322]`, n 112 / 630 | `+0.091  CI95 [-0.187, +0.334]`, n 105 / 598 |
| `dip_buy` v4 Tier A, below - above (post hoc) | `+0.306  CI95 [+0.062, +0.537]` | `+0.280  CI95 [+0.007, +0.538]` |
| `mechanical_benchmark` | `SAME-TICKER READ`, `ARM M1` `CONTRARY` | `NOT BUILT — AWAITING SCRAPE` |
| `programme_gate` | `WAIT`, row 4 (`PG-M` `CONTRARY`) | `WAIT`, row 5 (`PG-M` `NOT READ`) |

- **Why `mechanical_benchmark` lost its read.** The re-price replaced rows and
  the new plays added others. Floor 4a now counts 15 `ARM M1`/`ARM M2` pairs
  awaiting a fetch, where it counted 0. No arm prints a grade until they are
  fetched. The fetch plan lists 6 `M1` and 25 `M2` current-era contracts.
- **After the fetch, still `NOT BUILT`.** Five fetch rounds took `ARM M1` to 0
  awaiting, `ARM M2` to 2 and `ARM M2L` to 9, with no network errors. Floor 4a
  still counts 2 `ARM M2` pairs, so no arm is graded. One more round may close it.
- **A G5 failure in between was stale marks, now fixed.** The open-row re-price
  refetched four cache files that five finished picks shared. Their rows kept
  the old marks, so the G5 mirror failed on 5 of 440 picks. Rows whose cache
  changed now re-price in place: 11 `BacktestResults` and 2 `BacktestProxy` rows
  were replaced. Only marks moved; no `exit_reason` or realized P&L changed. G5
  run directly now passes, 0 of 441 differ.
- **Three more rounds, still `NOT BUILT`.** Floor 4a counts 1 pair. Each round
  names new strikes and most return empty feeds, so the walk closes slowly.
- **The 2026-10-15 `CONTRARY` stands.** This run neither confirms nor
  reverses it. It cannot be re-read on the new exports until the operator runs
  the fetch.
- **The gate.** `PG-M` is `NOT READ`, `PG-D` is `STILL-OPEN`, so row 5 reads
  `WAIT`. Under `PG-UNPOWERED` set to `burden on the picks`, a `NOT BUILT`
  would count as `DOES NOT BEAT` and row 4 would read `WAIT` too. The outcome
  is the same. `dip_buy` needs about 138 more forward signal dates for its
  below arm, and the seal has not lifted.

### The rulings as built

| Ruling | What the code does now | Where |
|---|---|---|
| Pending rows leave the book | `load_book` drops them by default and prints a `pending:` line to stderr. `diag["pending"]` holds the counts by source and the as-of. | `lib/book.py::is_pending`, `load_book` |
| Closed-window open rows stay | Admitted as `cap_open` on the Trade cut at `path_data_end`, unchanged since 2026-09-28. | `lib/book.py`, `replay_basis.bounded` |
| One window rule | The window end comes from production's `path_end()`, never a second copy. | `lib/book.py::window_end` |
| Studies that grade open rows themselves keep them | `adaptive_ladder`, `refuse_floor_forward` and `index_bear_hedge` pass `include_pending=True`. Each record carries `pending`. | the three study modules |

### What is unresolved

- **Three registered studies keep pending rows.** Their registrations say
  what to do with an open row, and the new default would change what their
  gates read.
  - [`adaptive_ladder`](../arm-index.md#adaptive_ladder) counts an open row at
    its stored mark and never treats it as known.
  - [`refuse_floor_forward`](../arm-index.md#refuse_floor_forward) stops its
    complete prefix before the first date holding an open position.
  - `index_bear_hedge`'s G-OPEN gate counts open rows in the sleeve.

  None of the three registrations was tagged. Decided 2026-10-21 (operator
  delegated): `adaptive_ladder` stays as registered. Bringing it under the
  ruling would change its graded book, and that needs a new registration.
- **Four registrations were tagged.** `account_sim`, `hedge_timing`,
  `exit_from_text` and `volume_signal` each carry the 2026-09-28 calibration
  clause. Each gained a `Resolved at build (2026-10-21)` line: pending rows
  leave the book, and the gate's bar is unchanged.
- **Recent dates keep their fast exits.** On a date inside the window, the
  rows that already hit a stop or target stay, while their still-open
  siblings leave. A study pooling recent dates leans toward quick exits until
  the re-price finishes those rows. `refuse_floor_forward`'s complete prefix
  guards against this; the default loader does not.
- **`ticker_class_regime` is a draft.** Its GR1 counts open rows and now sees
  only closed-window ones. Its author should say which it means before it is
  accepted.

Next: the item in [`next-steps.md` §2.11](../next-steps.md#s2-11)
is marked resolved.

## 2026-10-21 — regime_confirm: a BEAR flip that persists is not a proven sell-off signal

**Waiting for a mech BEAR flip to hold, with other stress signs agreeing, did
not reliably pick out the flips that became a 10% fall.** Nothing ships.
`regime_watch` keeps printing, but on this result it should not call a flip
"confirmed". The thresholds in `lib/regime_watch.py` stay as they are.

Population: yfinance daily closes to 2026-10-20, no book export. Run
2026-10-21, git `a323040`. Record:
[`regime_confirm.md`](../study-results/f1_selection/regime/regime_confirm.md).

A [real shift](../glossary.md#real-shift) is a close at least 10% below the
decision close within 60 sessions. `RC0` acts on every
[flip](../glossary.md#regime-flip). The two graded rules
([`regime_confirm`](../arm-index.md#regime_confirm)) are below.

| Rule | Data | Events (clusters) | Real-shift rate | Every flip | Difference, 95% CI | Token |
|---|---|---|---|---|---|---|
| `RC1`: 3 BEAR sessions and 2 of 4 stress signs | QQQ + IWM | 35 (23) | 34.3% | 21.2% | +0.131 [−0.034, +0.327] | `NULL` |
| `RC-200`: 3 BEAR sessions and below the 200-day SMA | ^GSPC 1950–1992 | 22 (19) | 13.6% | 9.3% | +0.043 [−0.074, +0.182] | `NULL` |

- **Retrospective verdict: `RETRO-NULL`.** Both rules point the right way,
  but neither interval clears zero. Both rules passed their floors.
- **The clean holdout is the weak one.** Before 1993 the 200-day break added
  about four points to a 9% base rate.
- **No secondary survives BH.** The stress signs alone at the flip
  (`RC-C` on QQQ + IWM) printed `SUPPORTED` before correction, at BH q 0.12.
- **Forward: `STILL-OPEN`.** No flip after 2026-10-21 yet. The SPY flip of
  2026-10-19 lasted one session and is printed as a case only.

Next: nothing joins [`next-steps.md`](../next-steps.md). A forward re-run needs
`-- --refresh`, because the close cache does not refetch on its own.

## 2026-10-20 — direction_hit re-run on fresh stock bars: still NULL

**`direction_hit` still prints `NULL` after the stock-bar refresh.** The
265 v4 rows that had no bar now carry one, and the model still ranks hits
no better than chance. Nothing ships.

_Registration: [`direction_hit.md`](../pre-registrations/f1_selection/signal/direction_hit.md) ·
era v4, exports 2026-10-20 07:29, with v3 beside it · report:
`backtests/study_output/direction_hit-latest.txt` · recorded in
[study-results](../study-results/f1_selection/signal/direction_hit.md)._

| Population | Rows with a hit |
|---|---|
| v4 directional | 1,793 |
| v3 directional | 779 |
| stock bars | refreshed 2026-10-20, through 2026-10-19 |

**In production.** Nothing changes.

**Why it was re-run.** The [2026-10-12 run](24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-12--direction_hit-nothing-known-at-entry-predicts-the-underlyings-direction)
read bars that ended in August 2026, so 265 v4 rows were dropped for having
no bar at the signal or the exit. This was [next-steps item 7](../next-steps.md#pick-up).

**The refresh.** `fetch_underlying_ohlc.py --backfill` fetched all 184 book
tickers, 0 failed. The cache is not in the Drive backup, so a fresh checkout
has to fetch it whole.

| Split check | Tickers |
|---|---|
| bars on an adjusted basis (`rescaled_tickers.txt`) | 14, was 6 |
| no cached option price to compare against (GLD, IWM) | 2 |

A rescaled ticker's rows stay in. The study measures ratios, which a
constant adjustment factor does not change.

| Object | Run | v4 rows with a hit | [AUC](../glossary.md#auc), CI95 | [Brier skill](../glossary.md#brier-skill), CI95 | [PBO](../arm-index.md#pbo_ledger) |
|---|---|---|---|---|---|
| [`direction_hit`](../arm-index.md#direction_hit) model, all directional | 2026-10-12 | 1,528 | 0.525 [0.484, 0.563] | −0.077 [−0.123, −0.032] | 0.085 |
| Same | 2026-10-20 | 1,793 | 0.526 [0.492, 0.562] | −0.069 [−0.108, −0.030] | 0.120 |
| Tier A/B, secondary | 2026-10-12 | — | 0.519 [0.468, 0.576] | −0.128 [−0.203, −0.051] | — |
| Tier A/B, secondary | 2026-10-20 | — | 0.505 [0.458, 0.555] | −0.129 [−0.195, −0.065] | — |

- **The extra rows change nothing.** The AUC CI still spans 0.5, and every
  Brier skill is still below zero.
- **The book did not grow in-sample.** The 1,850-row v4 book is the same;
  the seal withholds the 122 rows dated from 2026-09-23. The new rows are
  old rows that now have bars.
- **The same two screen features pass BH**, index ETF (`F14`) and sector
  (`F17`). The 2026-10-12 entry explains why neither is a usable signal.

**Seal census, same exports.** 17 of 40 sealed dates are priced, so the
[holdout seal](../pre-registrations/f4_deployment/holdout_seal.md) stays shut.
The P5 suite re-run and the §7 table refresh still wait on it.

**Next.** Item 7 in [`next-steps.md`](../next-steps.md#pick-up) closes. The
forward read stays `STILL-OPEN` behind the seal.

---

## 2026-10-20 — analysis rows now name the prompt and model that wrote them

**Every new `AnalysisClaude` row records the framework digest, the method
digest and the model.** Robustness item A3 closes
([review](../robustness-review.md)). Nothing in the analysis changes.

**In production.** The tab gains three columns, appended at the end:
`framework_sha256`, `method_sha256` and `model`. The live header was
realigned from 26 to 29 columns with `align_tab_headers.py`; no data moved.
Rows written before today leave the three cells blank, which means "not
recorded".

**What each column holds.**

| Column | Value |
|---|---|
| `framework_sha256` | first 12 hex chars of the sha256 of `config/prompts/analysis-framework.md` |
| `method_sha256` | the same for the engine's method file |
| `model` | the model id the `claude` CLI reports serving, else the requested name |

- **The digests match the manifest.** They are the values `--output-dir`
  already wrote to `manifest.jsonl`, so a local run and a tab row can be
  compared directly.
- **`model` is the served id.** An alias such as `opus` does not name a
  version. The CLI's result event lists the models it billed, and the
  pipeline takes the one with the most output tokens.
- **The values are the same on every row of a run**, MARKET included.

**Why it matters.** Before today a prompt edit or a model change left no
trace on the rows. Two populations could share a tab, and only the date
would tell them apart.

**Order of deployment.** The header is extended now. The laptop's `main`
checkout writes 26 cells under the 29-cell header, leaving the new columns
blank. That is harmless, and it is the only order that works: this branch
also carries A2, which refuses an append under a header that differs from
the rows.

**Next.** Nothing new in the queue. A study can now split rows by prompt
digest instead of by date.

---

## 2026-10-20 — bear_rewrap: substitutions obey the entry window; only long_diag's count moves

**The research mirror now fills a substitution inside production's entry
window, and no verdict moves.** Until today `bear_rewrap.entry_date_for` took
the first day every leg had a cached bar, however late, so a substitution
could be filled weeks after the signal it is compared against. It now imports
production's rule (`simulate.fresh_entry_date`, operator ruling 2026-10-01).
A leg quoted before the signal but not by the 5th trading day after it is no
fill. A leg first quoted later inside the window moves the fill to that day,
and a common day past the window is no fill. The gap was filed in
[§2.11](../next-steps.md#s2-11); it closes.

_Era v4 · exports 2026-10-20 05:13 · the population in the table below ·
reports `backtests/study_output/<study>-latest.txt` · recorded in
[study-results](../study-results/f3_structure/bear_rewrap.md)._

| Export | Rows | Withheld by the seal |
|---|---|---|
| `BacktestResults` | 1,093 | 73 |
| `BacktestProxy` | 2,131 | 49 |

**In production.** Nothing changes. Production has applied the window since
2026-10-01; this brings the mirror to it.

**What moved.** Each study ran twice on the same exports, before and after the
change, with nothing else different.

| Study | Count | Before | After |
|---|---|---|---|
| [`bear_rewrap`](../arm-index.md#bear_rewrap) `long_diag` | priced substitutions | 275 | 91 |
| `bear_rewrap` `long_diag` | unpriceable | 294 | 478 |
| `bear_rewrap` `wider` | priced substitutions | 304 | 278 |
| `bear_rewrap` `wider` | unpriceable | 134 | 160 |
| `bear_rewrap` `long_put` | priced substitutions | 185 unpriceable | unchanged |
| `bear_rewrap` reconstruction gate | rows reproduced | 686 of 686 | 686 of 686 |
| [`financed_spread`](../pre-registrations/f3_structure/financed_spread.md) | cells built, every shape | 230 to 496 | unchanged |
| `financed_spread` | `entry_day_mismatch`, per shape | 33 to 181 | 13 to 21 |
| `financed_spread` | `no_common_entry_day`, per shape | 43 to 1,012 | 140 to 1,032 |
| [`ladder_overlay`](../pre-registrations/f3_structure/ladder_overlay.md) | whole report | — | identical |
| [`hedge_structure`](../pre-registrations/f5_hedging/hedge_structure.md) | whole report | — | identical, re-priced from an empty checkpoint |

**The `long_diag` candidate loses most of its rows.** The far-dated long leg
of a diagonal is the leg most often first cached late, so the window refuses
the fill. The criteria it met before rested on those fills.

| Object | Before | After |
|---|---|---|
| `bear_rewrap` `wider`, dR [CI] | +0.006 [−0.046, +0.058] | +0.028 [−0.016, +0.072] |
| `bear_rewrap` `wider`, criteria met | 0 of 5 | 3 of 5 |
| `bear_rewrap` `long_diag`, dR [CI] | +0.079 [−0.015, +0.171] | +0.018 [−0.097, +0.125] |
| `bear_rewrap` `long_diag`, criteria met | 4 of 5 | 2 of 5 |
| [`bear_rewrap` ARM P](../arm-index.md#bear_rewrap-arm-p), `long_diag` | P1 not met, P2 met | P1 not met, P2 not met |

Neither substitution clears the CI criterion on either run, so the study's
standing verdict holds: the naive re-wraps are dead and the diagonal is a
candidate that keeps failing. It now fails on fewer rows.

**Caveats.**

- A cached contract's first bar is the first day the scraper saw it, not the
  first day the market quoted it. "No quote in the window" can be a cache gap.
  Production reads the same cache, so the mirror now shares its blind spot
  rather than a different one.
- `financed_spread` builds the same cells because a variant that filled late
  already failed `entry_day_mismatch` against its baseline. The window
  relabels that exclusion as `no_common_entry_day`.
- `hedge_structure` already bounds the entry lag at 5 calendar days
  (`sleeve_synth`, `entry_lag_too_long`), so only the stale-leg half of the
  rule can bind there.

**Next.** [§2.11](../next-steps.md#s2-11) loses one open item. No new item.
