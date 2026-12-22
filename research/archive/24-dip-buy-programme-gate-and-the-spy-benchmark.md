# Archive 24 — 2026-10-12 to 10-17: `dip_buy` and the exploratory read, `programme_gate`, and the mechanical and SPY benchmarks

_Status: historical (covers 2026-10-12 to 10-17). Not re-reviewed when cut on 2026-12-22: entries were moved verbatim, and a later entry or volume may supersede one here. Check a figure against later volumes first. Live record: [current.md](../current.md)._

Covers 2026-10-12 to 10-17: `dip_buy` and the exploratory read, `programme_gate`, and the mechanical and SPY benchmarks. Moved here verbatim from `current.md` on 2026-12-22; only its
relative links were re-based one level. Sections run newest first, as they did in `current.md`.

---

## 2026-10-17 — results moved out of pre-registrations

**Three run results left `trigger_entry`'s registration and are kept here.**
`study_review` hands the whole registration to two blind graders, so a
registration must not carry its own study's outcome. These lines were written
into the file with the first run's commit (`4fc17ac`, 2026-09-04). No other
record held them. Source:
[`trigger_entry.md`](../pre-registrations/f1_selection/signal/trigger_entry.md),
"Wording corrections".

- Correction 2, G-SYNTH: "on v4 all 840 of them reproduce."
- Correction 4, pricing tiers: "On the v4 PRIMARY run every ARM T cell carries
  both tiers, so this makes no difference to any number recorded here".
- Correction 5, `first_cross` vs `trigger_met`: "0 disagreements on both eras."

## 2026-10-15 — spy_benchmark: the picks do not beat a SPY call spread, gross

**Across the same dates, the deployed picks did not beat a SPY ATM/+5% call
spread, gross of costs.** [`spy_benchmark`](../arm-index.md#spy_benchmark)
prints `DOES-NOT-BEAT`. The point estimate is negative, but its CI spans zero,
so there is no evidence the picks add value over the index. It is not
`CONTRARY`. Nothing ships.

_Registration: [`spy_benchmark.md`](../pre-registrations/f1_selection/benchmark/spy_benchmark.md),
accepted by default 2026-10-14, post hoc · era v4, exports of 2026-10-06,
post-P3 tiers · run 2026-10-15 at git `c8b1f4e`, working tree dirty · report:
`backtests/study_output/spy_benchmark-20261015.txt` · recorded in
[study-results](../study-results/f1_selection/benchmark/spy_benchmark.md)._

**In production.** Nothing changes. The study is not a
[`programme_gate`](../pre-registrations/f4_deployment/programme_gate.md) input;
its result is recorded beside the gate, which still reads `WAIT`.

**Evidence.** Gain is the picks' paired [meanR](../glossary.md#meanr) minus the
SPY wrap's, with a date-clustered
[CI95](../glossary.md#ci95-date-clustered-bootstrap). The headline is
`SB-UNIT = pick` on `DEBIT_PROD`, both sides gross.

| Cut | Pairs | Dates | Gain in R | CI95 | C0 | C1 | C2 | `CONTRARY` | Prints |
|---|---|---|---|---|---|---|---|---|---|
| Headline, `SB-UNIT = pick` | 381 | 190 | `-0.031` | `[-0.134, +0.074]` | Y | n | n | n | `DOES-NOT-BEAT` |
| `SB-UNIT = date` | 190 | 190 | `-0.030` | `[-0.144, +0.081]` | Y | n | n | n | `DOES-NOT-BEAT` |
| Declared secondary, own §5 row, per pick | 381 | 190 | `-0.019` | `[-0.134, +0.095]` | Y | n | n | n | `DOES-NOT-BEAT` |
| Declared secondary, own §5 row, per date | 190 | 190 | `-0.024` | `[-0.157, +0.099]` | Y | n | n | n | `DOES-NOT-BEAT` |

| Headline | meanR, picks | meanR, SPY | [PF](../glossary.md#pf-profit-factor), picks | PF, SPY | Tier A gain | Tier B gain |
|---|---|---|---|---|---|---|
| `ARM SPY` | `+0.093` | `+0.124` | 1.28 | 1.53 | `-0.067` | `-0.015` |

**The census.** The population is 563 deployed picks on 243 dates. Every
v4 SPY leg is fetched: the run plans 0 more contracts.

| Object | Count |
|---|---|
| SPY wraps built | 388 |
| Dropped, `dte_ge_180` | 111 |
| Dropped, `expiry_not_listed_at_signal` | 59 |
| Dropped, `no_spot_at_signal` | 3 |
| Dropped, `no_listed_strike` or `dte_lt_7` | 1 each |
| Pairs after pricing | 381 on 190 dates |
| Floor 2 tier gap after pricing | 0.078 (max 0.1), pass |

**Build rulings, all made before any SPY outcome printed.** Each is in the
registration.

- **Ruling B.** A wrap whose expiry SPY had not yet listed on the signal date
  drops as `expiry_not_listed_at_signal`, instead of awaiting a fetch that
  cannot build it. It was amended the same day to need at least 5 cached
  contracts at that expiry, all first trading after the signal date.
- **The inherited no-spot drop.** When no cached SPY contract has a row on
  the signal date, the pair drops as `ARM M1`'s do. Three pairs drop this
  way, all on Sunday 2024-07-28.
- **The 613C fetch-planning fix.** The fetch planner now skips a strike the
  unlisted skip-list has evidence against. Without it, SPY 2025-04-25 613C
  was requested again on every run. It changes what is fetched, never what
  is built.

**What it means.**

- The picks did not show value over buying the index spread on the same
  dates. They did not clearly lose to it either.
- It is gross of costs, and post hoc: it was proposed after
  `cost_sensitivity`, `direction_hit` and the P1 read were seen.
- Ticker choice against a random name, `mechanical_benchmark`'s `ARM U`,
  stays untested.

**Next.** P2 is done in [`next-steps.md`](../next-steps.md#plan-20261013). The
v3 SPY legs stay unfetched; they are optional.

---

## 2026-10-15 — mechanical_benchmark P1 corrected: the CONTRARY survives the spot fix and the tier port

**The P1 result stands: `ARM M1` still meets `CONTRARY` after two fixes.**
On the book's own tickers and expiries, the mechanical ATM/+5% call spread
still beats the picks, gross. Nothing ships, and `programme_gate` still reads
`WAIT`.

_Era v4 · exports of 2026-10-06 · run 2026-10-15 at git `c8b1f4e`, working
tree dirty · report:
`backtests/study_output/mechanical_benchmark-p1corr-20261015.txt`, pairs in
`mechanical_benchmark-pairs-p1corr-20261015.csv` · recorded in
[study-results](../study-results/f1_selection/benchmark/mechanical_benchmark.md)._
The original P1 record, `mechanical_benchmark-p1-20261014.txt`, stays as
written; this correction sits beside it.

**In production.** Nothing changes.

**Why it was re-run.**

- **The spot fix.** `UniverseSpot` gave up after 20 probes. A pick whose
  expiry was not yet listed then dropped as `no_spot_at_signal`, even when
  other expiries priced that day. The
  [2026-10-15 build ruling](../pre-registrations/f1_selection/benchmark/mechanical_benchmark.md)
  fixes the code; the rule is unchanged.
- **P3, the tier port.** It moved 34 v4 Tier B rows to VETO, out of the
  deployed set.
- About 30 more `ARM M1` contracts were fetched before the run.

**Evidence.** The run prints `SAME-TICKER READ — ARM U NOT BUILT`. Headline
basis: `DEBIT_PROD` on both sides, gross.
[meanR](../glossary.md#meanr) and [CI95](../glossary.md#ci95-date-clustered-bootstrap)
are as in the 2026-10-14 entry.

| Object | Run | Pairs | Dates | Gain in R | CI95 | C0 | C1 | C2 | `CONTRARY` |
|---|---|---|---|---|---|---|---|---|---|
| `ARM M1` (PRIMARY) | P1, 2026-10-14 | 405 | 208 | `-0.099` | `[-0.183, -0.023]` | Y | n | n | Y |
| `ARM M1` (PRIMARY) | corrected | 386 | 201 | `-0.101` | `[-0.187, -0.021]` | Y | n | n | Y |
| `ARM M2` (SECONDARY) | P1, 2026-10-14 | 345 | 191 | `-0.138` | `[-0.350, +0.032]` | Y | n | n | n |
| `ARM M2` (SECONDARY) | corrected | 329 | 184 | `-0.122` | `[-0.333, +0.048]` | Y | n | n | n |

| Corrected run | meanR, picks | meanR, mechanic | [PF](../glossary.md#pf-profit-factor), picks | PF, mechanic | [LOO](../glossary.md#loo--leave-one-date-out) share positive |
|---|---|---|---|---|---|
| `ARM M1` | `+0.130` | `+0.231` | 1.42 | 1.84 | 0.00 |
| `ARM M2` | `+0.164` | `+0.286` | 1.56 | 1.69 | 0.00 |

**The census change, by cause.** Each arm cell is built / awaiting /
dropped. The middle column came from a scratch toggle, not a recorded run.

| Object | P1, 2026-10-14 | After P3 only | Corrected run |
|---|---|---|---|
| Deployed picks | 582 on 249 dates | — | 563 on 243 dates |
| `ARM M1` | 405 / 0 / 177 | 386 / 0 / 177 | 386 / 0 / 177 |
| `ARM M2` | 345 / 0 / 237 | 329 / 0 / 234 | 329 / 0 / 234 |

- **P3 carries the whole change in pairs.**
- **The spot fix built nothing.** It brought 27 `ARM M1` slots back from
  `no_spot_at_signal`. Fifteen of them awaited the fetch and then dropped;
  the other 12 dropped at once.

| Drop reason | P1, 2026-10-14 | Corrected run |
|---|---|---|
| `ARM M1` `no_spot_at_signal` | 35 | 8 |
| `ARM M1` `no_listed_strike` | 17 | 44 |
| `ARM M2` `no_spot_at_signal` | 35 | 8 |
| `ARM M2` `no_target_delta` | 31 | 58 |

**Caveats.** These cuts print beside the headline and carry no verdict.

| Object | Gain in R | CI95 |
|---|---|---|
| `ARM M1`, Tier A only | `-0.002` | not printed |
| `ARM M1`, Tier B only | `-0.150` | not printed |
| `ARM M1` ex 2026 Feb–Apr | `-0.068` | `[-0.146, +0.004]` |
| `ARM M1` ex 2025 Mar–Apr | `-0.123` | `[-0.212, -0.044]` |
| `ARM M1`, each side under its own §5 row | `-0.078` | `[-0.173, +0.012]` |

The gap still sits almost entirely in Tier B, as on 2026-10-14.

**The `programme_gate` read, 2026-10-15: `WAIT`, "P1 negative, `dip_buy`
open".**

| Input | Reads | Why |
|---|---|---|
| `PG-M` | `CONTRARY` | `ARM M1` still meets the `CONTRARY` condition |
| `PG-D` | `STILL-OPEN` | `dip_buy` has no verdict of record |
| Gate | `WAIT` | Row 4, unchanged; the backstop is still 2027-10-13 |

Both `PG-ARMS` settings give the same read, since `ARM M1` is in each.

**Next.** In [`next-steps.md`](../next-steps.md#plan-20261013), P1 and the gate
read cite this run. Item 15's fetch sizes now come from it.

---

## 2026-10-14 — SPY-only benchmark registered (post hoc)

**`spy_benchmark` is registered and built, and it prints `NOT BUILT —
AWAITING SCRAPE`.** It asks whether the deployed picks beat a SPY call spread
bought on the same dates. No outcome exists yet. Nothing ships.

_Registration: [`spy_benchmark.md`](../pre-registrations/f1_selection/benchmark/spy_benchmark.md),
accepted by default 2026-10-14 · era v4, exports of 2026-10-06, post-P3 tiers
· report: `backtests/study_output/spy_benchmark-latest.txt`._

**In production.** Nothing changes. The study ships no rule, and it is not a
[`programme_gate`](../pre-registrations/f4_deployment/programme_gate.md) input:
its result is recorded beside the gate.

**It is post hoc.** It was proposed after `cost_sensitivity`, `direction_hit`
and the P1 same-ticker read were seen. Those reads make a negative result more
likely, so it is weaker evidence than a planned test.

**The design.** [`ARM SPY`](../arm-index.md#spy_benchmark) is
`mechanical_benchmark`'s `ARM M1` wrap moved onto SPY. The module imports that
study's strike choice, pricing, deployed set, seal and criteria.

| Choice | Default | Printed beside it |
|---|---|---|
| Expiry | the pick's own expiry, as `ARM M1` | — |
| `SB-UNIT`, a date with several picks | one row per pick; SPY repeats; date-clustered CI | one row per date: mean pick R against the top-ranked pick's SPY wrap |
| Exit profile | `DEBIT_PROD` on both sides, gross | each side under its own [§5](../../docs/deployment-rules.md#s5) row |
| Era | v4 only | v3 with `--v3`, once its legs are fetched |

**The census.** It runs on an unpriced build, so no SPY wrap was priced.

| Object | Count |
|---|---|
| Deployed picks, post-P3 | 563 on 243 dates |
| Picks on SPY itself | 2 |
| SPY wraps built from the cache | 239 |
| Awaiting a fetch | 212 |
| Dropped by scope (DTE ≥ 180 or < 7) | 112 |
| SPY contracts to fetch, v4 | 149 |
| SPY contracts to fetch, v3, optional | 56 |

The fetch plan reads SPY's close from the mech-regime table when the stock
bars stop short. That only names strikes; the choice still reads SPY's cached
contracts.

**Next.** P2 in [`next-steps.md`](../next-steps.md#plan-20261013) waits on the
operator's approval of the 149-contract v4 fetch.

---

## 2026-10-14 — mechanical_benchmark: the mechanical spread beats the picks on their own tickers

_Corrected 2026-10-15: the `CONTRARY` survives a re-run after the spot fix and P3 ([entry](#2026-10-15--mechanical_benchmark-p1-corrected-the-contrary-survives-the-spot-fix-and-the-tier-port))._

**On v4, a fixed ATM/+5% call spread on the same ticker and expiry beat the
picks, gross of costs.** [`mechanical_benchmark`](../arm-index.md#mechanical_benchmark)'s
`ARM M1` meets the `CONTRARY` condition. The model's choice of structure,
strike, expiry and timing added no value on these tickers, and on `ARM M1` it
subtracted. Nothing ships.

_Era v4 · exports of 2026-10-06 · run 2026-10-14 at git `4536515` plus the
two uncommitted 2026-10-13 build rulings · report:
`backtests/study_output/mechanical_benchmark-p1-20261014.txt`, pairs in
`mechanical_benchmark-pairs-p1-20261014.csv` · recorded in
[study-results](../study-results/f1_selection/benchmark/mechanical_benchmark.md)._

**In production.** Nothing changes. The study ships no rule under any outcome,
and [`programme_gate`](../pre-registrations/f4_deployment/programme_gate.md)
reads `WAIT` (below).

**The operator reads this first.** The
[registration](../pre-registrations/f1_selection/benchmark/mechanical_benchmark.md#verdicts-worded-now)
says a `CONTRARY` is surfaced to the operator before any further study runs.
The report prints the same line. P2 and the P5 suite re-run wait on that.

**Evidence.** The run prints `SAME-TICKER READ — ARM U NOT BUILT`. Headline
basis: `DEBIT_PROD` on both sides, gross. Gain is the picks' paired
[meanR](../glossary.md#meanr) minus the counterpart's, with a date-clustered
[CI95](../glossary.md#ci95-date-clustered-bootstrap).

| Object | Pairs | Dates | Gain in R | CI95 | C0 | C1 | C2 | `CONTRARY` |
|---|---|---|---|---|---|---|---|---|
| `mechanical_benchmark` `ARM M1` (PRIMARY) | 405 | 208 | `-0.099` | `[-0.183, -0.023]` | Y | n | n | Y |
| `mechanical_benchmark` `ARM M2` (SECONDARY) | 345 | 191 | `-0.138` | `[-0.350, +0.032]` | Y | n | n | n |

| Object | meanR, picks | meanR, mechanic | [PF](../glossary.md#pf-profit-factor), picks | PF, mechanic | [LOO](../glossary.md#loo--leave-one-date-out) share positive |
|---|---|---|---|---|---|
| `ARM M1` | `+0.143` | `+0.242` | 1.47 | 1.89 | 0.00 |
| `ARM M2` | `+0.176` | `+0.314` | 1.60 | 1.77 | 0.00 |

The census, printed beside the outcome as the registration requires. The
population is 582 deployed picks on 249 dates.

| Object | Built | Dropped | Largest drop reason | Floor 2 tier gap |
|---|---|---|---|---|
| `ARM M1` | 405 | 177 | `dte_ge_180` 111 | 0.019 (max 0.1), pass |
| `ARM M2` | 345 | 237 | `dte_ge_180` 111 | — |

**What it means.**

- **The wrap did not earn its keep.** On the book's own tickers and expiries,
  a rule with no model made more R per pair than the picks' own structures.
- **It is gross of costs.** Both sides are priced the same way from the
  stored marks. Costs are `cost_sensitivity`'s question.
- **It does not test ticker choice.** Both sides trade the ticker the model
  chose. `ARM U`, the random-ticker null, answers that, and it is not built.

**Caveats.** These cuts print beside the headline and carry no verdict.

| Object | Gain in R | CI95 |
|---|---|---|
| `ARM M1`, Tier A only | `-0.002` | not printed |
| `ARM M1`, Tier B only | `-0.143` | not printed |
| `ARM M1` ex 2026 Feb–Apr | `-0.068` | `[-0.145, +0.002]` |
| `ARM M1` ex 2025 Mar–Apr | `-0.120` | `[-0.205, -0.043]` |
| `ARM M1`, each side under its own §5 row | `-0.078` | `[-0.167, +0.008]` |

- The gap sits almost entirely in Tier B.
- Dropping the 2026 Feb–Apr window, or replaying each side under its own
  [§5](../../docs/deployment-rules.md#s5) row, brings the CI's upper end to zero
  or just past it.

**What was not run.**

- v3 was not fetched (`--no-v3`), so v3 prints no outcome.
- `ARM M2L`, a declared secondary, still has pairs awaiting a fetch.
- `ARM U` is not built, so no study-level verdict prints.

**How the fetch ran.** About 64 batches over 2026-10-13/14, with one final
Drive backup pushed. The fetch order changed mid-fetch, under the 2026-10-13
ruling. That ruling changes the order only: a check on one cache built the
same pairs under both orders.

**After P3.** P3 moves 87 v4 rows to VETO. `mechanical_benchmark` reads the
book's tier directly, so its deployed set and its A/B tier-gain lines will
move on the next suite run. This record is the pre-P3 run.

**The `programme_gate` read, 2026-10-14: `WAIT`, "P1 negative, `dip_buy`
open".** The gate's registration says each read is recorded here and in the
P0 row of [next-steps](../next-steps.md#plan-20261013).

| Input | Reads | Why |
|---|---|---|
| `PG-M` | `CONTRARY` | `ARM M1` meets the `CONTRARY` condition |
| `PG-D` | `STILL-OPEN` | [`dip_buy`](../study-results/f1_selection/regime/dip_buy.md) has no verdict of record |
| Gate | `WAIT` | Row 4: `PG-M` is `CONTRARY` and `PG-D` is `STILL-OPEN` |

- **The parameters do not change it.** `PG-M` reads `CONTRARY` under both
  `PG-ARMS` settings, since `ARM M1` is in each. No arm clears C1, so
  `BEATS` is out either way. Both arms clear C0, so `PG-UNPOWERED` never
  applies.
- **Nothing retires until `dip_buy` grades.** That needs about seven months
  of forward dates after the seal lifts.
- **The backstop is 2027-10-13.** Under the default, a `dip_buy` still
  unread then counts as not positive, and row 4 becomes `RETIRE`. A
  prompt-version bump that freezes `dip_buy` brings it forward.

**Next.** In [`next-steps.md`](../next-steps.md#plan-20261013), P1 is done and
item 15 is resolved for `ARM M1` and `ARM M2` on v4. The v3 and `ARM M2L`
legs and `ARM U` stay unfetched. P2 is the operator's choice.

---

## 2026-10-13 — programme_gate registered before any P1 result

**The kill rule is registered, and it reads `WAIT`.** If the picks do not beat
`mechanical_benchmark`'s same-ticker arms and `dip_buy` grades `NULL` or
`CONTRARY`, the flow-selection layer retires. If either read is positive, it
stays. Nothing ships.

_Registration: [`programme_gate.md`](../pre-registrations/f4_deployment/programme_gate.md),
accepted by default 2026-10-13 · inputs: no `mechanical_benchmark` outcome
printed (`NOT BUILT — AWAITING SCRAPE`), `dip_buy` `STILL-OPEN`._

**In production.** Nothing changes. `RETIRE` would let the operator consider
a mechanical dip rule at $500, or stopping. Either needs its own registration.

**The gate.** The first matching row wins.

| `PG-M`, P1 on v4 | `PG-D`, `dip_buy` | Gate |
|---|---|---|
| `BEATS` | any | `KEEP` |
| any | `SUPPORTED` | `KEEP` |
| `CONTRARY` or `DOES NOT BEAT` | `NULL` or `CONTRARY` | `RETIRE` |
| `CONTRARY` or `DOES NOT BEAT` | `STILL-OPEN` | `WAIT` |
| `NOT READ` | not `SUPPORTED` | `WAIT` |

`BEATS` means `ARM M1` or `ARM M2` clears
[`mechanical_benchmark`](../arm-index.md#mechanical_benchmark)'s C0, C1 and C2,
with neither arm `CONTRARY`.

**Contested choices, printed both ways.**

| Parameter | Default | Other setting |
|---|---|---|
| `PG-ARMS` | `M1 or M2`, as that study's `STRUCTURE-ONLY` reads it | `M1 only` |
| `PG-UNPOWERED` | An `UNDERPOWERED` or `NOT BUILT` P1 counts as not beating | It leaves P1 unread |
| `PG-BACKSTOP` | On 2027-10-13 a missing read counts as not positive | The operator decides |

P2, the ticker-choice read, is not an input. The operator's rule names only
the same-ticker arms.

**Unresolved.** P1 cannot print per-arm grades yet. The study waits for every
census floor, including `ARM U`'s, so a same-ticker fetch alone still prints
`NOT BUILT — AWAITING SCRAPE`. Default: P1 adds a same-ticker path, ruled in
`mechanical_benchmark.md` before its run.

**Next.** P0 is done. P1 waits on the operator's yes and that build change
([next-steps](../next-steps.md#plan-20261013)).

---

## 2026-10-13 — external read: SOTA paper adds no evidence for this book

**The paper's 18.3% is one seed on one six-month window, with the checkpoint
picked on that window.** It does not show an LLM options edge, and nothing in
this repo changes on it. The Reddit title's "183%" misreads the paper's 18.32%.

_Source: Xie and Liu, "SOTA: Stock Options Trading Agents Guided by
Option-Implied Return Distributions", [arXiv:2610.10407](https://arxiv.org/abs/2610.10407),
7 October 2026. Read by Claude; not replicated._

**In production.** Nothing changes.

**What it claims.** A post-trained Qwen model picks a strategy family per name.
Deterministic resolvers pick the contracts. The test is nine large caps plus
SPY, 2025-03-03 to 2025-08-29.

| Policy | Total return | Sharpe | Max drawdown |
|---|---|---|---|
| SOTA, no news | +18.32% | 1.60 | 8.96% |
| SOTA, with news | −2.72% | −0.16 | 31.69% |
| Best rule baseline | −5.22% | −13.46 | 5.22% |

**Why it is weak evidence.**

- **The checkpoint was chosen on the test window.** Every saved checkpoint was
  scored on it and step 20 was reported. That is a pick from many configs with
  no PBO read ([`pbo_ledger`](../arm-index.md#pbo_ledger)).
- **One seed, no confidence intervals.** The trade count is not reported.
- **No buy-and-hold benchmark.** The window runs from the April 2025 sell-off
  through the rebound, when long SPY also gained.
- **The baselines lose 28–55%.** Beating them says little.
- **Training-cutoff leakage is not addressed.**

**Where it agrees with this repo.**

- **News hurt** (−2.72%). This repo's text studies also read `NULL` on
  news-driven text.
- **Fills at mid plus $0.65 a contract**, the same cost basis as the
  backtest.
- **A related benchmark, LiveOption**
  ([arXiv:2609.33470](https://arxiv.org/abs/2609.33470)), found LLM earnings
  bets negative for all six models. Small 0DTE gains vanished once the
  half-spread was charged. Both match `earnings_vol` and `cost_sensitivity`.

**Next.** None from the paper. The programme plan is
[next-steps](../next-steps.md#plan-20261013).

---

## 2026-10-13 — earnings_vol: neither earnings structure pays, and the calendar's edge is the spread

**`earnings_vol` prints `NULL` on both arms.** A long ATM straddle and a long
ATM double calendar held across 25 names' earnings reports earn no return
clear of zero over 11 seasons. Neither moves with the book. Nothing ships.

_Registration: [`earnings_vol.md`](../pre-registrations/f3_structure/earnings_vol.md),
accepted by default 2026-10-12 and saved before the fetch and the first run ·
era v4, exports 2026-10-06 · 272 in-sample events, 2024-Q1 → 2026-Q3 ·
report: `backtests/study_output/earnings_vol-latest.txt` · recorded in
[study-results](../study-results/f3_structure/earnings_vol.md)._

**In production.** Nothing changes. Earnings vol is not a non-directional
sleeve for this book at mid fills, and it loses at natural fills.

### The graded arms

Return is P&L over the entry debit. CIs are clustered by earnings season (11
clusters). [MFE and MAE](../glossary.md#mfe) are shares of the debit.

| Object | n | Mean | CI95 | Halves | MFE / MAE | Token |
|---|---|---|---|---|---|---|
| [`earnings_vol` ARM S](../arm-index.md#earnings_vol), straddle, mid | 271 | +0.019 | [−0.085, +0.123] | +0.064 / −0.036 | +0.315 / −0.269 | `NULL` |
| `earnings_vol` ARM K, [double calendar](../glossary.md#double-calendar), mid | 161 | +0.073 | [−0.024, +0.170] | +0.079 / +0.067 | +0.361 / −0.296 | `NULL` |
| ARM K, natural fill | 161 | −0.133 | [−0.225, −0.039] | −0.154 / −0.108 | +0.199 / −0.412 | `CONTRARY`, secondary |
| ARM S, run-up exit (close before the report) | 272 | +0.020 | [−0.019, +0.068] | +0.033 / +0.004 | +0.107 / −0.085 | `NULL`, secondary |

- **The calendar fails one clause.** Both halves are positive and the gate
  passes; only the CI reaches below zero. That is the closest any vol cell in
  this repo has come, and it is still not a result.
- **Its edge is the bid-ask spread.** The same trades lose 13% of debit when
  bought at the ask and sold at the bid. Four legs cross the spread twice.
- **The straddle is flat.** It wins 39% of the time, and the report's move
  pays for the run-up's decay and no more.

### The gate

| Object | Correlation with the book's daily MTM | CI95 | Token |
|---|---|---|---|
| `earnings_vol` G1, ARM S | −0.066 | [−0.159, +0.035] | PASS |
| `earnings_vol` G1, ARM K | −0.018 | [−0.117, +0.092] | PASS |

Unlike `vol_sleeve`, a calendar fixed by earnings dates does not re-wrap the
book.

**Caveats.**

- **85 calendars could not be built.** The back weekly was not yet quoted on
  the entry day, so ARM K keeps 161 of 272 events. The survivors lean towards
  events whose back expiry was a monthly.
- **The fetch ran twice.** The first plan took strikes from split-adjusted
  closes (NFLX, NVDA, AVGO) and from a strike grid guessed from a sparse cache.
  The planner was fixed and a second fetch probed the true nearest strike. No
  outcome was read in between; the ruling is folded into the registration.
- **The names are mega-caps.** Gao, Xing & Zhang (2018) found the straddle
  premium in small, volatile, illiquid firms, so this null does not contradict
  them.
- **The motivating hint was post hoc.** `vol_sleeve`'s calendar × earnings cut
  (archive/12) is not confirmed: the registered calendar here is `NULL`.
- **[PBO](../arm-index.md#pbo_ledger) is 0.262** over the 8 printed configs. The
  graded calendar cell is the in-sample best in 77% of splits, which says it
  was the strongest cell, not that it is real.

**Next.** No new queue item. [`next-steps.md`](../next-steps.md) item 10 closes.
The two non-directional ideas this session tested are both `NULL`.

---

## 2026-10-12 — index_vrp: a short SPY condor shares the book's bad months, not its bad days

**`index_vrp` prints `NO-TAIL-LINK`.** A monthly short SPY iron condor lost
money in two of the three stress windows where the book lost. On the book's
worst 5% of days it neither lost nor gained. Nothing ships.

_Registration: [`index_vrp.md`](../pre-registrations/f3_structure/index_vrp.md),
accepted by default 2026-10-12 and saved before the first run · era v4,
exports 2026-10-06 · deployed book: 253 positions, 707 sessions · sleeve:
55 monthly cycles per underlying from 2022-03, real cached quotes · report:
`backtests/study_output/index_vrp-latest.txt` · recorded in
[study-results](../study-results/f3_structure/index_vrp.md)._

**In production.** Nothing changes. Short index vol is still rejected as a
standalone trade (agent-trading 0047), and this study gives no reason to add
it as a sleeve.

### The premium

Neither underlying shows a [variance risk premium](../glossary.md#vrp) in this
sample once the straddle is settled at expiry.

| Underlying | Premium, share of spot | CI95 | IV − RV, vol points | Token |
|---|---|---|---|---|
| SPY | +0.0019 | [−0.0057, +0.0086] | +1.15 [−0.85, +2.69] | `NO-PREMIUM` |
| GLD | −0.0053 | [−0.0140, +0.0030] | +0.16 | `NO-PREMIUM` |

SPY's high-VIX tercile is the one cell with a clear premium in vol form,
+3.41 points, CI95 [+1.56, +5.33]. It holds 14 cycles and is a descriptive
cut.

### The overlap, graded

Graded object: [`index_vrp` ARM C](../arm-index.md#index_vrp), the SPY condor at
0.16 delta, mid fill, against the deployed v4 book.

| Measure | Book | Sleeve |
|---|---|---|
| W2 Aug 2024, window P&L | −$490 | +$266 |
| W3 Mar–Apr 2025 | −$1,556 | −$2,082 |
| W4 Feb–Apr 2026 | −$3,045 | −$959 |
| T1, sleeve $ per session on the book's worst 5% | — | −7.66 [−54.90, +44.31] |
| T3, daily correlation, all common sessions | — | −0.038 [−0.198, +0.130] |
| T4, realized max drawdown on $25,000 | 58.2% | 55.7% combined |

- **Same months, different days.** The condor lost in March–April 2025 and
  February–April 2026, which meets the window clause. It lost at expiry
  settlement, after the move, not on the days the book fell. So T1 straddles
  zero and the verdict is `NO-TAIL-LINK`, not `LOSES-TOGETHER`.
- **Every secondary prints the same token**: GLD, the natural fill, the 0.30
  delta, the stored book, the unregistered 2.50 cap cell, and v3.
- **2022 has no book.** The sleeve made +$484 there. A beta proxy fitted on
  later data puts the book at −$6,743 in 2022; it is descriptive only.

**Caveats.**

- **T5 compares two different sessions.** The [O2](../arm-index.md#ruin_bound)
  overlay picks each book's own peak-reserve session: 2024-01-30 for the book
  alone (57.1% of equity), 2026-06-05 with the sleeve (50.8%). The lower
  combined figure reflects higher equity before the shock, not
  diversification. A defined-risk condor can only add its max loss to an O2
  shock.
- **The SPY condor is roughly flat**: +$337 over 55 cycles at mid. Its five
  worst cycles expired in 2022-05, 2023-11, 2025-04, 2025-05 and 2026-04.
- **221 junk-quote marks** on the SPY condor fell back to `Latest`, mostly on
  the far wings. The build rulings are folded into the registration.

**Next.** No new queue item. Short index vol is closed for this book: it
neither pays on these quotes nor hedges the book's worst days.

---

## 2026-10-12 — direction_hit: nothing known at entry predicts the underlying's direction

**`direction_hit` prints `NULL`: a walk-forward model on 17 entry-time
features ranks the plays that hit no better than chance on v4.** Its
probabilities are worse than the base rate in every population. Nothing
ships.

_Registration: [`direction_hit.md`](../pre-registrations/f1_selection/signal/direction_hit.md),
accepted by default 2026-10-12 and saved before the first run · era v4,
exports 2026-10-06, 1,528 directional rows with a hit · v3 beside it, 782
rows · report: `backtests/study_output/direction_hit-latest.txt` · recorded
in [study-results](../study-results/f1_selection/signal/direction_hit.md)._

**In production.** Nothing changes. The [direction hit](../glossary.md#direction-hit)
decides most of R, and nothing the card can see at entry predicts it.

### The base rate

| Population | v4 hit | v3 hit |
|---|---|---|
| Bull plays | 58.7% | 62.7% |
| Bear plays | 42.5% | 36.5% |
| Tier A/B | 58.5% | 67.1% |
| All directional | 52.4% | 50.4% |

Bear plays lose the direction bet more often than they win it, in both eras.

### The graded model

| Object | Era | Out-of-sample rows, dates | [AUC](../glossary.md#auc), CI95 | [Brier skill](../glossary.md#brier-skill), CI95 |
|---|---|---|---|---|
| [`direction_hit`](../arm-index.md#direction_hit) model, all directional | v4 | 1,140, 202 | 0.525 [0.484, 0.563] | −0.077 [−0.123, −0.032] |
| Same | v3 | 584, 90 | 0.564 [0.514, 0.614] | −0.135 [−0.212, −0.054] |
| Tier A/B, secondary | v4 | 453, 166 | 0.519 [0.468, 0.576] | −0.128 [−0.203, −0.051] |
| Tier A/B, secondary | v3 | 169, 55 | 0.486 [0.389, 0.585] | −0.182 [−0.345, −0.006] |

- **Worse than knowing nothing.** Every Brier skill is below zero. Predicting
  the training months' own hit rate beats the model.
- **No feature group helps.** [PBO](../arm-index.md#pbo_ledger) is 0.085 on v4,
  because the intercept-only model is the in-sample best in 72% of splits.
- **The alternatives agree.** Stronger shrinkage (C = 0.1) gives AUC 0.524.
  A fixed 10-session hit, which no exit touches, gives 0.522.
- **v3 alone clears 0.5**, but its Brier skill is negative too.

### The univariate screen

Two of the 17 features pass [BH](../glossary.md#bh) on v4. Neither is a usable
signal.

| Feature | v4 lift | v4 BH q | v3 lift, raw p |
|---|---|---|---|
| Index ETF (`F14`), hit where 1 minus where 0 | −0.099 | 0.038 | −0.070, 0.210 |
| Sector (`F17`), between-level variance | +0.007 | 0.008 | +0.011, 0.001 |
| Own 20-day return, aligned (`F15`, reversal) | +0.030 | 0.963 | −0.131, 0.002 |
| Own close over its 50-day SMA (`F16`, trend) | −0.014 | 0.963 | −0.169, 0.000 |
| cpir, aligned (`F9`) | 0.000 | 1.000 | +0.004, 0.967 |
| iv_spread, aligned (`F10`) | +0.007 | 0.963 | −0.051, 0.292 |

- **Sector is composition.** Metals plays hit 73% on v4 and rates plays 37%.
  That is which underlyings trended in this sample, not a forward signal.
- **Index ETFs hit less often**, 44% against 54%.
  [`ticker_class`](../arm-index.md#ticker_class) found them no different on R
  with direction held fixed.
- **The literature features are flat on v4.** Short-term reversal shows on
  v3 only, and on v3 the trend feature points the wrong way for momentum.

**Caveats.**

- **Bars end in August 2026.** The stock-bar cache was last refreshed then, so
  265 v4 directional rows (120 of them Tier A/B) have no bar at the signal or
  the exit. Most are June to September 2026 signal dates.
- **The feature list was drawn up after** the exploratory read had tested 26
  features against R. The registration discloses it.
- **The papers measured a broad universe.** They sorted many stocks by each
  signal; this book holds only the analysis's own picks. A null here does not
  contradict them.

**Next.** A new [next-steps](../next-steps.md#pick-up) item: refresh the stock-bar
cache and re-run. The forward read is `STILL-OPEN` behind the seal.

---

## 2026-10-12 — regime_map: Tier A on falling-market dates is the one cell both eras agree on

**Tier A makes money when SPY is below its 50-day SMA, and on mechanical
BEAR dates, in both eras. No other tier and market condition replicates
after correction.** These are the dates `dip_buy` waits on, seen from the
map. Nothing ships.

_Registration: [`regime_map.md`](../pre-registrations/f1_selection/regime/regime_map.md),
accepted by default 2026-10-12 and saved before the first run · era v4,
exports 2026-10-06, 1,850 rows over 280 dates, R net of cost · v3 beside it,
795 rows, R gross · report: `backtests/study_output/regime_map-latest.txt` ·
recorded in [study-results](../study-results/f1_selection/regime/regime_map.md)._

**In production.** Nothing changes. The map describes; a rule taken from a
cell needs its own registration, a PBO read and forward dates.

### What was graded

Each tier (A, B, C, VETO) against each of six market labels, one at a time:
76 cells per era. Each cell is graded against zero, with [BH](../glossary.md#bh)
across the era's whole map. A cell needs 30 positions and 10 dates, or it
prints `THIN` ([`regime_map`](../arm-index.md#regime_map)).

### The two replicated cells

| Object | Era | Positions, dates | [meanR](../glossary.md#meanr), CI95 | BH q | [MFE](../glossary.md#mfe) / MAE | [Capture](../glossary.md#capture) |
|---|---|---|---|---|---|---|
| `A x RM-MDIR=BEAR` | v4 net | 59, 30 | +0.367 [+0.167, +0.565] | 0.010 | +1.17 / −0.38 | 0.33 |
| Same | v3 gross | 117, 46 | +0.393 [+0.205, +0.588] | 0.000 | +1.26 / −0.51 | 0.34 |
| `A x RM-SMA=below` | v4 net | 65, 35 | +0.332 [+0.133, +0.522] | 0.019 | +1.12 / −0.40 | 0.33 |
| Same | v3 gross | 119, 47 | +0.383 [+0.194, +0.582] | 0.000 | +1.26 / −0.51 | 0.33 |
| `A x RM-SMA=above`, for contrast | v4 net | 148, 60 | +0.026 [−0.112, +0.167] | 0.737 | +0.83 / −0.57 | 0.12 |

- **One finding, not two.** A mechanical BEAR date is always below the SMA.
- **The gain is in the path.** On dip dates Tier A runs further in its favour,
  falls less against it, and keeps a third of its peak instead of an eighth.
- **Part of it is the sell-off windows.** Without them both v4 cells stay
  positive on the raw CI but lose BH (q 0.160 and 0.192).

### The rest of the map

| Graded cells | `POSITIVE` | `NEGATIVE` | `NULL` | `THIN` |
|---|---|---|---|---|
| v4, net | 2 | 1 | 45 | 28 |
| v3, gross | 17 | 8 | 19 | 32 |

- **v4's one negative cell** is Tier C on the model's C-VOL dates, −0.261
  [−0.371, −0.142]. v3 reads `NULL` there.
- **Tier B in a calm bull tape is positive before correction.** On the raw
  CI, eight cells replicate. Five are Tier B, mostly on calm or rising-market
  labels, for example SPY above its SMA: +0.117 [+0.010, +0.218] on v4.
- **v3 grades far more cells.** It is mostly sell-off dates, where tiers
  separate sharply.

**Caveats.**

- **Not blind.** The exploratory read printed Tier A by these labels before
  the registration was written; the registration says so.
- **Tier C mixes in bear debits**, which the deploy card treats as hedge-only
  ([§1.4](../../docs/deployment-rules.md#s1)).
- [`dip_buy DB1`](../arm-index.md#dip_buy) stays the graded dip-minus-above
  contrast. This map grades each half against zero only.

**Next.** The two cells are read forward once the seal lifts. They join
[next-steps item 6](../next-steps.md#pick-up).

---

## 2026-10-12 — adaptive_ladder: the walk-forward adapter beats M0 once, on a menu built in hindsight

**The adapter prints `ADAPTS` on the in-sample v4 dates, but the whole gain
is one switch to a rule the exploratory read had already picked.** In April
2026 it left the shipped ladder for bull_call_spreads ranked lowest score
first, and stayed there. Before that it held the shipped ladder. On v3 it
never switches. Nothing ships.

_Registration: [`adaptive_ladder.md`](../pre-registrations/f1_selection/regime/adaptive_ladder.md),
accepted by default 2026-10-12 · era v4, exports 2026-10-06, 1,753 non-veto
rows over 278 dates, 224 graded · v3 beside it, R gross of cost · report:
`backtests/study_output/adaptive_ladder-latest.txt` · recorded in
[study-results](../study-results/f1_selection/regime/adaptive_ladder.md)._

**In production.** Nothing changes. A forward `ADAPTS` would at most let the
operator consider a deployment-rules change.

### What was graded

A fixed procedure, not a rule. Six selection rules form the menu
([`adaptive_ladder M0–M5`](../arm-index.md#adaptive_ladder)). On the first
signal date of each month the adapter scores every rule on positions whose
exit came before that date, over the last 120 days. It switches when a
challenger with 20 positions has a lower bound above the incumbent's mean.
The graded figure is adapter minus `M0` in [slot R](../glossary.md#slot-r) per
date, with a month-block [CI](../glossary.md#ci).

### Walk-forward, v4, in-sample dates

| Book | Positions | [meanR](../glossary.md#meanr) | Slot R per date | Total R | Max drawdown, R |
|---|---|---|---|---|---|
| Adapter, default | 424 | +0.075 | +0.048 | +32.0 | 23.6 |
| `M0`, shipped | 441 | +0.029 | +0.019 | +12.7 | 39.0 |
| `M1`, ascending | 441 | +0.096 | +0.063 | +42.5 | 24.7 |
| `M5`, oracle in hindsight | 385 | +0.137 | +0.078 | +52.7 | 14.1 |

| Comparison | Adapter − `M0` per date, CI95 | Verdict |
|---|---|---|
| All 224 graded dates | +0.029 [+0.001, +0.064] | **`ADAPTS`** |
| Ex Mar–Apr 2025 and Feb–Apr 2026 | +0.034 [+0.001, +0.074] | `ADAPTS`, not graded |
| 2024 and 2025 | 0.000 | No switch |
| 2026 | +0.064 [+0.007, +0.131] | `ADAPTS`, not graded |

- **One switch.** `M0` to `M5` on 2026-04-02; `M0` held 64% of graded dates
  and `M5` 36%.
- **The lower bound sits at the floor.** The CI clears zero by 0.001.
- **The grid agrees in sign, not in kind.** Of 12 configurations, 10 beat
  `M0` on the point estimate and 4 clear zero. The plain-mean margin switches
  11 to 30 times and clears zero in none.
- **[PBO](../arm-index.md#pbo_ledger) 0.16** over the 18 books. `M5` is the
  in-sample best in half the splits.

### Why this is weaker than it reads

- **The menu is hindsight.** `M1`, `M3`, `M4` and `M5` came from reading these
  dates on the same day. Static `M5` and `M1` beat `M0` in-sample by more than
  the adapter does.
- **v3 does not replicate.** The default never leaves `M0`, which is also the
  hindsight best there. `M5` loses to `M0` on v3, −0.052 [−0.087, −0.013].
- **The gain is one regime.** It is the 2026 tape, after a sell-off, on a
  rule that bets on bull_call_spreads.

**Forward.** `STILL-OPEN`: 0 of 30 forward dates, behind the seal. The rule
held entering the forward window is `M5`.

**Next.** `adaptive_ladder` joins the forward reads waiting on dates in
[next-steps item 6](../next-steps.md#pick-up).

---

## 2026-10-12 — exploratory read: v4 is a bull tape, and the vetoes are its only ladder edge

**On v4 the Tier A/B ladder is a bet on direction, and the vetoes carry
its whole lead over random picks.** A pick's R mostly tracks its underlying's
move over the hold. Among non-vetoed plays the ladder sits at the median of
random top-3 books, and below every random bull_call_spread book. This read is
exploratory and unregistered. Nothing ships.

_Era v4, exports 2026-10-06: 1,850 priced rows over 280 dates. Era v3 for
contrast: 795 rows over 118 dates. Tiers from `mapping.ladder_tier` · scripts
and outputs in the session scratchpad, not the repo · raw CIs, no
multiplicity control unless stated._

**In production.** Nothing changes. One lead was registered and run; see the
[next entry](#2026-10-12--dip_buy-accepted-by-default-forward-still-open-behind-the-seal).

### The tape

v4 is mostly a rising market, and v3 is mostly a falling one. Any v3-to-v4
comparison is partly a comparison of tapes.

| Measure | v4 | v3 |
|---|---|---|
| Signal dates with SPY above its 50-day SMA | 78% | 33% |
| Signal dates inside the Mar–Apr 2025 or Feb–Apr 2026 sell-offs | 12.5% | 53% |
| Tier A+B picks whose underlying rose over the hold | 52% | 67% |

### The ladder is a direction bet

Tier A+B [R](../glossary.md#r), regressed on the underlying's own return over
the hold.

| Era | Slope | R² | R at zero move, [CI95](../glossary.md#ci) | Positions |
|---|---|---|---|---|
| v4 | +4.68 | 0.47 | +0.005 [−0.057, +0.059] | 741 |
| v3 | +4.66 | 0.43 | +0.127 [+0.035, +0.238] | 294 |

The slope is the same in both eras. What v4 lacks is the intercept: with no
move, a v4 pick earns nothing. It also lacks the rising underlyings, so the
v3-to-v4 gap is mostly the tape.

### The vetoes carry the v4 edge

Each null draws three random plays per date from a pool, 10,000 times. The
table gives the percentile of the ladder's A/B-only top-3
[meanR](../glossary.md#meanr) in that null.

| Null pool | v4, all dates | v4, ex sell-offs | v3, all dates | v3, ex sell-offs |
|---|---|---|---|---|
| Every play | 99.7 | 99.7 | 100.0 | 100.0 |
| Every non-veto play | 55.3 | 42.3 | 97.2 | 48.6 |
| Every bull_call_spread | 0.0 | 0.7 | 95.6 | 63.1 |

- **The vetoes are the edge.** Against every play the ladder wins in both
  eras. Against non-vetoed plays it wins only on v3, and only inside the
  sell-off windows.
- **The tie-break picks worse spreads on v4.** Within tier the ladder
  ranks by `score_total`, highest first. Ranking lowest first lifts the v4
  ladder's meanR from +0.084 to +0.131, per the `dip_buy` run below.

### What survives the screen

A permutation screen tested 26 features, shuffled within date, with BH
correction. Only one survives on v4: bull_call_spread against every other
structure, q 0.013.

| Feature | v4 difference in meanR | v3 difference in meanR |
|---|---|---|
| bull_call_spread vs the rest | +0.189 | +0.424 |

A [PBO](../arm-index.md#pbo_ledger) read over 28 single-feature selection rules
puts the selection's overfitting odds at 0.48 on v4 and 0.33 on v3. One rule
ranked high in both: Tier A/B on a [dip date](../glossary.md#dip-date). It is
the most frequent in-sample winner on v3 and second on v4.

| Tier A, v4 | meanR, CI95 |
|---|---|
| Dip dates | +0.332 [+0.14, +0.52] |
| Above dates | +0.026 [−0.11, +0.17] |

### Three hypotheses, one registered

| Hypothesis | Where it went |
|---|---|
| Tier A/B do better on dip dates | Registered as [`dip_buy`](../pre-registrations/f1_selection/regime/dip_buy.md), forward only |
| A positive cpir helps | A printed split inside `dip_buy`, never graded |
| A lower `score_total` helps within bull_call_spread | A printed tie-break inside `dip_buy`, never graded |

**Caveats.** Every lead here was found by looking at these dates, so none can
be confirmed on them. The sell-off windows were chosen from the outcomes. The
v4 book holds 195 positions marked open at the data end. The PBO rule medians
used the full sample, a mild leak.

**Next.** `dip_buy` waits on forward dates and the seal. No queue item closes.

---

## 2026-10-12 — dip_buy accepted by default: forward STILL-OPEN behind the seal

**`dip_buy` prints `STILL-OPEN`: the forward dates it grades are sealed, and
neither arm has a date yet.** It grades one population, v4 signal dates from
the seal's start. The in-sample eras are printed as post hoc context only.
Nothing ships.

_Registration: [`dip_buy.md`](../pre-registrations/f1_selection/regime/dip_buy.md),
accepted by default 2026-10-12 · era v4, exports 2026-10-06, v3 beside it ·
report: `backtests/study_output/dip_buy-latest.txt` · recorded in
[study-results](../study-results/f1_selection/regime/dip_buy.md)._

**In production.** Nothing changes. A forward `SUPPORTED` would at most let
the operator consider a deployment-rules change.

### The registration's choices

| Choice | Default |
|---|---|
| Dip label | `lib/mech_regime.py` `below_sma`: SPY close strictly below its 50-day SMA, as of the signal date |
| Why not `mech_cell` | It does not encode this flag; its BEAR also needs a falling 20-day return |
| Graded statistic | Tier A+B meanR, dip minus above, date-clustered CI |
| Forward population | v4 signal dates on or after `era.SEAL_START`, readable once the seal lifts |
| Floor per arm | 30 signal dates and 60 positions |
| Verdict of record | The first run printing anything but `STILL-OPEN` |
| Printed both ways, not graded | `score_total` tie-break order; cpir split at 0.92 |

The study is not a named sealed reader, because the
[seal](../pre-registrations/f4_deployment/holdout_seal.md)'s list closed on
2026-10-09. Its forward read waits for the unseal.

**Expected wait.** SPY was below its SMA on 21% of v4 signal dates. At that
rate the dip arm needs about 142 forward signal dates, roughly seven months.
In a steady rally it may never fill.

### In-sample context, post hoc

| Object | v4 | v3 |
|---|---|---|
| [`dip_buy DB1`](../arm-index.md#dip_buy), dip minus above | +0.096 [−0.164, +0.322] | +0.199 [−0.050, +0.428] |
| Dip arm meanR | +0.192, 112 positions, 46 dates | +0.450, 161 positions, 53 dates |
| Above arm meanR | +0.096, 630 positions, 197 dates | +0.252, 131 positions, 35 dates |
| Ladder top-3 vs random bull_call_spreads, descending tie-break | 0.0th percentile | 94.8th percentile |
| The same, ascending tie-break | 12.9th percentile | 85.9th percentile |

The pooled sign agrees across eras, and neither interval clears zero. Tier A
and Tier B split in opposite directions in the two eras, so the graded object
is the pooled contrast.

**Also changed.** `lib/mech_regime.py` gained the `spy_below_sma` field,
the same SMA as before with no threshold moved. Four studies now read the seal
date from `lib/era.py` instead of a copy, closing
[next-steps item 4](../next-steps.md#pick-up).

**Next.** `dip_buy` joins the forward reads waiting on dates in
[next-steps item 6](../next-steps.md#pick-up).

---
