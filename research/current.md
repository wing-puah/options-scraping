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
([entry](archive/29-calendar-drift.md#2026-12-10--calendar_drift-neither-calendar-window-still-pays-on-spy)).

**2026-12-22: `current.md` was archived to its 400-line limit.** Every entry from 2026-09-19 to 2026-11-28 moved
verbatim into [archive volumes 22 to 27](archive/README.md), and the older state-of-play headlines and the
2026-09-20 block moved into
[archive/28](archive/28-state-of-play-headlines-and-the-2026-09-20-block.md). The headline for each
archived entry links to its new home there. Studies and their last verdicts are in the
[study map](study-map.md); the open queue is [`next-steps.md`](next-steps.md) §2.

**2026-12-24: `weak_close_reversal` prints `UNDERPOWERED`; the bounce after a weak close is smaller since its 2013 publication and is not shown, and its forward read is `STILL-OPEN`**
([entry](archive/30-focus-structures-and-weak-close-reversal.md#2026-12-24--weak_close_reversal-the-weak-close-bounce-is-smaller-since-publication-and-not-shown)).

---

**2026-12-24: `position_cap_replay` prints `DOES NOT MEET THE BOUNDS`; three open positions at a $1,000 stop do not keep a $13,000 account inside the risk limits, and the card is unchanged**
([entry](#2026-12-24--position_cap_replay-the-three-position-cap-is-not-enough-at-a-1000-stop)).

**2026-12-25: `selloff_put_diagonal` is built again and still prints `NO-EDGE (PROVISIONAL)`; the seven calm weeks left out by the freeze agree in sign**
([entry](#2026-12-25--selloff_put_diagonal-re-built-the-left-out-calm-weeks-agree)).

**2026-12-26: the suite re-run on exports to 2026-12-24 shows no edge; `regime_map`'s forward read on Tier A, falling-market dates, printed `NOT-CONFIRMED`, and four re-price defects are filed**
([entry](#2026-12-26--suite-re-run-on-the-exports-to-2026-12-24-one-forward-read-fires-and-does-not-confirm)).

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

---

## 2026-12-26 — suite re-run on the exports to 2026-12-24: one forward read fires and does not confirm

**The suite ran twice on the refreshed book, and the picks still show no edge.** Nothing
ships and the card is unchanged. One forward read fired for good: `regime_map`'s Tier A cell
on falling-market dates printed `NOT-CONFIRMED`. The one in-sample candidate from 2026-11-27,
`selection_order` O3, went away. One self-check fails, `narrow_to_fit` GN3, and its causes are
filed as four defects.

Provenance: era v4, exports of 2026-12-26 00:25, signal dates to 2026-12-24.

| Export | Rows |
|---|---|
| BacktestResults | 1,337 |
| BacktestProxy | 2,356 |
| AnalysisClaude | 4,038 |
| Pooled study book | 2,203 |

### What ran

The operator approved the run on 2026-12-25, knowing that one-shot forward reads could fire.

| Pass | When | Studies run | Exit 0 | Exit non-zero |
|---|---|---|---|---|
| First | 2026-12-25, 20:25 to 23:49 | 77 | 75 | `narrow_to_fit`, `hedge_structure` |
| Second | 2026-12-26, 00:28 to 02:11 | 77 | 76 | `narrow_to_fit` |

`prompt_eval` and the retired studies were not run. `macro_event_study` exits 0 at the
runner and prints its designed refusal ([§2.36](next-steps.md#236-the-fomc-minutes-calendar-needs-a-top-up-every-six-weeks--standing-filed-2026-11-27)): the book now reaches
2026-12-22 and the December FOMC minutes are not out.

Three things happened between the passes:

- **Leg fetches for three SPY studies.** An earlier SPY fetch in the same session had exposed
  nearer strikes, so `signal_call_calendar` and `state_map` fell back to `AWAITING SCRAPE` on
  the first pass. Their fetchers and `mechanical_baseline`'s were re-run until none awaited.
- **A cache-only re-price of both tabs from 2026-01-01.** This is the documented remedy when a
  pricing mirror fails after a cache refresh.
- **A cache push.** `research-caches-20261226-0029.tar.gz` is on Drive.

| Re-price | Rows checked | Rows replaced |
|---|---|---|
| BacktestResults | 216 | 7 |
| BacktestProxy | 90 | 4 |

The first pass is in `research/study-results/` (commit 5c68114). The second pass is the one
quoted below. The two passes agree on every verdict in the table below. They differ on the
three re-built studies, on `hedge_structure`, and on one `account_sim` compounding cell.

### Self-checks

No gate was loosened.

| Gate | First pass | Second pass |
|---|---|---|
| `narrow_to_fit` GN3 | 623 of 630, `FAIL` | 626 of 631, `FAIL` |
| `hedge_structure` R2 | 1 `mark_mismatch`, `FAIL` | 2,203 of 2,203, `PASS` |
| `exit_mechanism_study` calibration, debit | | 0 HARD of 1,043 |
| `exit_mechanism_study` calibration, credit | | 0 HARD of 294 |
| `exit_mark_clock` G-REPRO | | 263 of 263 and 24 of 24 |

GN3 still fails on five rows after the re-price. A failed run deletes the study's current
report, so the dashboard shows `narrow_to_fit` as never run. Its 2026-11-28 report is kept in
`backtests/run_logs/suite-20261225/before/`. The five rows have three causes, and a fourth
defect was found beside them:

| Defect | Filed as |
|---|---|
| The stale-cache watcher cannot read a one-digit hour | [§2.37](next-steps.md#s2-37) |
| An open row is re-priced on today's nearest expiry | [§2.38](next-steps.md#s2-38) |
| The daily loop stops re-pricing an open row after 45 days | [§2.39](next-steps.md#s2-39) |
| GN3 compares marks past the data end | [§2.40](next-steps.md#s2-40) |

None is fixed. Each fix changes stored rows or a registered gate, so each is the operator's call.

### Verdicts that moved

"Before" is each study's last report on the earlier exports. Causes: F is forward data and a
larger book; L is a leg fetch.

| Study | Before | Now | Cause |
|---|---|---|---|
| `regime_map` forward, A x BEAR | `STILL-OPEN` | `NOT-CONFIRMED`, of record | F |
| `selection_order` | `ORDERING-MATTERS — O3 clears all seven` | `ORDERING-IS-NOISE` | F |
| `ticker_pattern` P1 | `NULL` | `TICKER-EFFECT`, no name flagged | F |
| `adaptive_ladder` forward | `NULL`, of record | `HURTS`, descriptive | F |
| `hedge_sizing` D1 | `NOT MET` | `candidate(s) found — 1` | F |
| `hedge_timing` H3-CHOP | `NULL` | `UNSTABLE` | F |
| `hedge_timing` H1-DECLINE | `UNSTABLE` | `NULL` | F |
| `ruin_bound`, $500 | `N250-F2 G-C` | `N250-F2 G-none` | F |
| `bear_position_study` | `NO ACTION`, 1 of 3 clauses | `NO ACTION`, 2 of 3 clauses | F |
| `mechanical_baseline` | 18 primary trades await | `ARM X NULL`, `ARM H NEGATIVE-ALPHA` | L |
| `macro_event_study` | graded | `G0 REFUSAL` | calendar |

Every other study kept its verdict tokens. Notes on the table:

- **`regime_map`.** The first run printing a token other than `STILL-OPEN` is of record, and
  that was the first pass. The B x C-VOL cell is still open at 7 positions on 1 date.
- **`selection_order`.** O3 now sits inside the random band, so the 2026-11-27 candidate did
  not hold. The study's own text says to record it and close the thread.
- **`ticker_pattern`.** The registration names the 2026-10-26 run as the read of record, and
  that read is `NULL`. This is a later look on a longer book. No name is flagged, and MU prints
  `NOT REPLICABLE`. I did not file the "to be tested" line that step 3 names. Whether a later
  look can reopen step 3 is a ruling the operator owes.
- **`adaptive_ladder`.** The forward verdict of record stays `NULL`.
- **`hedge_sizing`.** The D1 candidate is in-sample and one of a grid. D2 and D3 are still
  `NOT MET`, so nothing ships.
- **`mechanical_baseline`.** The study token is still `NOT BUILT — AWAITING SCRAPE`. Ten of its
  twelve cells and `ARM BK` wait on legs.

| Figure | Value |
|---|---|
| `regime_map` A x BEAR, forward mean R | -0.305 [-0.486, -0.087], n=44 on 24 dates |
| `selection_order` O3, paired gain | +0.0611, at the 92nd percentile of the band |
| `selection_order` band 95th percentile | +0.0660 |
| `ticker_pattern` P1, p | 0.0411, where it read 0.0938 |
| `ticker_pattern` PBO | 0.328, "selection fragile" |
| `adaptive_ladder` forward, adapter minus M0 | -0.0384 [-0.1052, -0.0041], 60 dates |

### The dip-date cell

This continues the table in the
[2026-11-27 entry](archive/27-trend-overlay-state-map-and-the-mechanical-rules.md#2026-11-27--re-price-partial-bar-strip-and-the-full-suite-on-the-unsealed-dates).

| Read | A x below-SMA, in-sample | A x BEAR, forward |
|---|---|---|
| 2026-11-27 | +0.270 [+0.054, +0.498], `NULL` | n=20 on 12 dates, -0.603, `STILL-OPEN` |
| 2026-12-26 | unchanged, the in-sample dates are fixed | n=44 on 24 dates, -0.305, `NOT-CONFIRMED` |

Tier A picks on falling-market dates lost money forward. The card stages dip-date size
(operator ruling 2026-11-26). I did not change it. Whether staged dip-date size stays is the
operator's call.

### Forward reads still open

Every count below is the study's own census line.

| Study | Count now | Floor |
|---|---|---|
| `dip_buy`, below arm | 26 dates, 55 positions | 30 dates, 60 positions |
| `dip_buy`, above arm | 19 dates, 61 positions | 30 dates, 60 positions |
| `direction_hit` | 88 positions on 42 dates | 100 positions |
| `baseline_read` | 44 dates in 3 blocks | 20 dates and 6 blocks per arm |
| `market_read` | 21 dates in 2 blocks | 60 dates in 8 blocks |
| `ticker_class` | 26 and 44 dates | 30 dates per side |
| `exit_mark_clock` | 21 affected dates | 25 |
| `tier_contrast_forward` | 1 closed position on 1 date | 377 positions on 120 dates |
| `refuse_floor_forward` F2 | 3 positions, t=2 | 30 dates, 60 positions |
| `mechanical_baseline` | 0 dates with a closed trade | 30 |
| `focus_list` | 0 forward dates | 30 dates, 60 closed positions |

`dip_buy` is the nearest to firing, and `programme_gate` reads it. `focus_list`'s single read
is not spent: no `focus_list-forward-read.json` exists. The looks are recorded in the
[forward-reads table](pre-registrations/README.md#open-forward-reads).

### Still waiting on legs

None of these was fetched. Each needs the operator's go-ahead.

| Study | Verdict | Waiting |
|---|---|---|
| `mechanical_baseline` | `NOT BUILT — AWAITING SCRAPE` | 10 of 12 cells and `ARM BK` |
| `mechanical_benchmark` | `NOT BUILT — AWAITING SCRAPE` | v4 M1 17, M2 34, M2L 13 |
| `spy_benchmark` | `NOT BUILT — AWAITING SCRAPE` | 31 pairs, 28 contracts |
| `narrow_to_fit` F3 | no current report | unpriced 25%, bar 10% |
| `refuse_floor_forward` F3 | `AWAITING SCRAPE` | unpriced 65%, bar 10% |

**Next.** [§2.37](next-steps.md#s2-37) to [§2.40](next-steps.md#s2-40) hold the four defects.
The operator owes three rulings: the GN3 scope in §2.40, the `ticker_pattern` step 3 question,
and whether staged dip-date size stays. `macro_event_study` runs again once the December
minutes are added, about 2026-12-30.
