# Archive 23 — 2026-09-27 to 10-09: suite re-runs, operator rulings, `narrow_to_fit`, and the parked drafts run

_Status: historical (covers 2026-09-27 to 10-09). Not re-reviewed when cut on 2026-12-22: entries were moved verbatim, and a later entry or volume may supersede one here. Check a figure against later volumes first. Live record: [current.md](../current.md)._

Covers 2026-09-27 to 10-09: suite re-runs, operator rulings, `narrow_to_fit`, and the parked drafts run. Moved here verbatim from `current.md` on 2026-12-22; only its
relative links were re-based one level. Sections run newest first, as they did in `current.md`.

---

## 2026-10-09 — parked drafts accepted by default and run

**Seven parked items were accepted on their drafters' defaults, built and run.
Nothing ships.** Two studies find a loss that is cut but not removed. One gives
the operator a sizing reading. Four wait: on the holdout seal, on forward
dates, or on a fetch.

**In production.** Nothing changes. Every default can be revisited by the
operator; a revisit after a result is a new registration, never an edit.

| Item | What it asks | As printed | Entry |
|---|---|---|---|
| `holdout_seal` (N5) | Hide outcomes on new dates until 40 have priced | `priced sealed dates: 0 of 40` | [entry](#2026-10-09--holdout_seal-accepted-by-default-sealed-from-2026-09-23) |
| `narrow_to_fit` floor (item 14) | Refuse a narrowed debit under 20% of its width | `NULL` at $1,000, `NARROW-FEASIBLE` at $500, as before | [entry](#2026-10-09--narrow_to_fit-a-20-net-floor-changes-no-verdict) |
| `index_bear_hedge` (item 13) | Do index bears pay as crash insurance? | `STILL-OPEN`, forward only | [entry](#2026-10-09--index_bear_hedge-forward-still-open-in-sample-the-insurance-cost-more-than-it-paid) |
| `bear_fast_exit` (§2.4) | Does a fast bear-debit exit pay after costs? | `BLEED-CUT (C7 PENDING)` | [entry](#2026-10-09--bear_fast_exit--a-session-1-exit-cuts-the-bear-debit-loss-and-still-loses) |
| `ruin_bound` (item 5) | Which cap cell keeps ruin under a fixed bound? | `SAFEST ELIGIBLE CELL: N250-F2 G-none` at $500 | [entry](#2026-10-09--ruin_bound--refusing-the-unaffordable-pick-keeps-ruin-away-nothing-passes-at-1000) |
| `cost_sensitivity` (N1) | At what cost does the Tier A/B edge vanish? | `VANISHES` on both tiers | [entry](#2026-10-09--cost-sensitivity-n1-both-tiers-vanish-and-there-was-no-gross-edge-to-lose) |
| `mechanical_benchmark` (N2) | Do the picks beat a mechanical call spread? | `NOT BUILT — AWAITING SCRAPE` | [entry](#2026-10-09--mechanical_benchmark--not-built-yet-awaiting-a-scrape-nothing-ships) |

What the operator should look at:

- **`ruin_bound` at $1,000.** No cell meets the bounds at the operator's own
  sizing. At $500 only the F2 cells (refuse the unaffordable pick) pass.
- **`cost_sensitivity`.** Neither tier clears zero even before costs on v4.
- **`mechanical_benchmark`.** Its verdict waits on a fetch only the operator
  can approve ([next-steps item 15](../next-steps.md#pick-up)).

---

## 2026-10-09 — `holdout_seal` accepted by default: sealed from 2026-09-23

**The holdout seal now starts on 2026-09-23, not 2026-08-11.** Research code
reads no outcome on a signal date from 2026-09-23 on until 40 of those dates
have priced and the one registered Tier A/B read has run. Nothing ships.

_Registration: [`holdout_seal.md`](../pre-registrations/f4_deployment/holdout_seal.md),
accepted by default 2026-10-09 on the drafter's defaults · census of the
2026-10-06 exports, counts only._

**In production.** Nothing changes. The journal and the deploy card are
outside the seal.

**Why the start moved.** Runs from 2026-09-28 to 2026-10-07 printed outcomes
on 2026-08-11 → 2026-09-22: `account_sim`'s episode E9, the 2026 column,
`narrow_to_fit` and `pbo_ledger`. No export has held a priced row on
2026-09-23 or later.

| Export (2026-10-06) | Rows on sealed dates | Priced sealed dates |
|---|---|---|
| `BacktestResults` | 0 | 0 |
| `BacktestProxy` | 10, on one date | 0 |
| `AnalysisClaude` | 105, on 9 dates | — |

**Who may read sealed dates.**

| Reader | From | What |
|---|---|---|
| The unseal read | 2026-09-23 | Tier A and B meanR and PF on the deployed set, once |
| `refuse_floor_forward` | 2026-10-08 | Its registered cells |
| `ticker_class` | 2026-10-08 | Forward P1 only |
| `narrow_to_fit` | 2026-10-08 | Its forward sign read, not yet built |
| `v4_bridge` | any date | Its five composition tests, no outcome |

The list is closed: a forward read accepted from today waits for the unseal.
Only 2026-09-23 → 2026-10-07 stays unread by everyone. From 2026-10-08 the
named readers print pooled cells, never the tier split.

**The guard.** `lib/era.py` holds the dates and the reader list. `load_book`
withholds sealed records by default and prints a `SEAL:` line. The four
studies that open the exports themselves filter with `drop_sealed`.
`tests/test_holdout_seal.py` fails on any study that resolves an export path
without the filter. `make seal-census` prints the unseal count.

**Next.** [§2.2](../next-steps.md#s2-2) can run `v4_bridge` now on
2026-08-11 → 2026-09-22. [§2.6](../next-steps.md#s2-6)'s triggers read unsealed
dates only until the unseal.

---

## 2026-10-09 — narrow_to_fit: a 20% net floor changes no verdict

**A floor on a narrowed spread's net debit changes no `narrow_to_fit`
verdict.** The registered no-floor rule stays the headline in both
registrations. The floored line prints beside it as a declared secondary.

**In production.** Nothing ships. The report closes "Nothing in this report
is a shippable rule."

_Era v4, exports `2026-10-06 23:39`, a 1,850-row book. Reports:
`backtests/study_output/narrow_to_fit-latest.txt` (run `2026-10-09 22:58`)
and `refuse_floor_forward-latest.txt`. Labels in
[arm-index](../arm-index.md#narrow_to_fit)._

### The rule

- A narrowed debit spread whose net debit is under 20% of its width is
  refused into `narrow_no_fit`, reason `below_net_floor`. The walk does not
  step on to a narrower strike.
- Credit spreads are never floored. A tiny credit leaves max loss near the
  width, so it cannot size up.
- It answers [next-steps §0, item 14](../next-steps.md#pick-up): MU 2026-09-21
  fit at $0.06 on a 40-wide spread and sized to 83 contracts.
- Both registrations carry it as `Resolved at build (2026-10-09)`. No signal
  date on or after 2026-10-08 had a row in any export when it was fixed.

### Verdicts, PRIMARY

| Line | Role | Verdict | Narrowed subset N4 meanR [CI95] | Positions / dates |
|---|---|---|---|---|
| (R, F3, $1,000) | headline | `NULL` | +0.110 [−0.117, +0.338] | 70 / 58 |
| (R, F3, $1,000) + 20% floor | declared secondary | `NULL` | +0.084 [−0.153, +0.322] | 67 / 55 |
| (R, F3, $500) | secondary | `NARROW-FEASIBLE` | +0.248 [+0.113, +0.383] | 198 / 141 |
| (R, F3, $500) + 20% floor | declared secondary | `NARROW-FEASIBLE` | +0.249 [+0.110, +0.388] | 187 / 133 |
| `refuse_floor_forward` (R, F3, $500) + 20% floor | declared secondary | `STILL-OPEN` | no forward date yet | 0 / 0 |

| Account, net 1.50, PRIMARY | n | Total $ | meanR | maxDD $ | N2 median maxDD |
|---|---|---|---|---|---|
| (R, F3, $1,000) | 203 | 21,576 | +0.184 | −9,685 | 31.8% |
| (R, F3, $1,000) + 20% floor | 197 | 18,298 | +0.169 | −9,685 | 32.5% |
| (R, F3, $500) | 304 | 24,661 | +0.221 | −3,882 | 13.6% |
| (R, F3, $500) + 20% floor | 296 | 24,320 | +0.219 | −4,411 | 14.3% |

| Picks the floor refused, PRIMARY | Count |
|---|---|
| At $1,000 | 12 |
| At $500 | 31 |

### What this does not mean

- On this book the floored line is seen, not tested. The 20% was picked after
  item 14's in-sample read. Its test is `refuse_floor_forward`'s forward
  line.
- The no-floor output is unchanged line for line from the 2026-10-07 run.

**Next.** Next-steps item 14 closes. Nothing new is queued.

---

## 2026-10-09 — `index_bear_hedge`: forward STILL-OPEN; in-sample, the insurance cost more than it paid

**Graded on future sell-offs only, the index bear sleeve reads `STILL-OPEN`.** No sell-off has
started since acceptance, and the holdout seal keeps the forward window shut until it lifts.

**In production.** Nothing ships. No verdict here can remove the
[§4](../../docs/deployment-rules.md#s4) bear sleeve.

_Era v4 · exports 2026-10-06 23:39 · book 1,850 rows · report
`backtests/study_output/index_bear_hedge-latest.txt` · recorded in
[study-results](../study-results/f5_hedging/index_bear_hedge.md) · labels in
[arm-index](../arm-index.md#index_bear_hedge). The v3 run is filed as
`backtests/study_output/index_bear_hedge-v3-20261009.txt`._

### The forward lines

| Line | As printed |
|---|---|
| headline | `FORWARD VERDICT (headline, floor 5 episodes): STILL-OPEN` |
| declared secondary | `FORWARD EARLY READ (declared secondary, floor 2 episodes): STILL-OPEN` |

The registration was accepted by default on 2026-10-09 with OD4 set to forward only. Every
open decision is answered beside the text it amends in the
[registration](../pre-registrations/f5_hedging/index_bear_hedge.md).

### The in-sample description, which is not a verdict

The sleeve cut the deployed book's drawdown in every sell-off on both eras, and lost more
between sell-offs than it made inside them. These sell-offs may sit in the analysing model's
training data, so the study prints them as a description and grades nothing (OD4).

| Figure | v4 | v3, same sell-offs |
|---|---|---|
| evaluable E-DD5 episodes | 5 | 4 |
| episodes where the sleeve cut drawdown | 5 | 4 |
| sum of drawdown cut, `ΔDD_e` | +$51,428 | +$23,936 |
| permutation p, one-sided | 0.001 | 0.002 |
| carry outside episodes, `C` | −$84,041 | −$26,972 |
| ten sessions after each trough | −$30,513 | −$21,864 |
| NET over the span | −$43,947 | −$6,365 |
| full-span [MTM](../glossary.md#mark-to-market-basis) [maxDD](../glossary.md#maxdd), book alone | −$52,075 | −$17,456 |
| the same, hedged | −$67,770 | −$11,424 |
| break-even sell-offs per 252 sessions, `f*` | 2.72 | 1.67 |
| corr(sleeve, book) outside episodes | −0.579 | −0.596 |
| observed sell-offs per 252 sessions, SPY/VIX file | 1.96 | 1.96 |
| OD5 base rate, SPY since 1993 | 1.92 | 1.92 |

- Sell-offs come about twice a year. On v4 the sleeve needs more than markets give to break
  even. On v3 it needs fewer, but the post-trough sessions still make NET negative.
- The post-trough loss is the bear spreads giving back their gains as the market bounces.
  It counts on neither side of `f*`.
- `RB1` to `RB4` hold on both eras and `RB5` is quiet: single-stock bears protected less
  than index bears.

### What it changes

Item 13 in [`next-steps.md`](../next-steps.md) closes. The forward read re-runs when the holdout
seal lifts and a sell-off that starts after 2026-10-09 has closed its buffer.

---

## 2026-10-09 — `bear_fast_exit` — a session-1 exit cuts the bear-debit loss and still loses

**Every fast exit loses less than the shipped bear-debit exit, and none pays
after commission.** The registered verdict is `BLEED-CUT (C7 PENDING)`, carried
by `TS 1` alone: exit at the entry-day close.

**In production.** Nothing changes. A BLEED-CUT ships nothing, and the forward
criterion C7 waits on the holdout seal.

_Report `backtests/study_output/bear_fast_exit-20261009-225853.txt`, sha
4699bd9, exports 2026-10-06 23:39. The registration was
[accepted by default](../pre-registrations/f2_management/bear_fast_exit.md)
on 2026-10-09._

| Era | Role | Bear-debit rows | Dates |
|---|---|---|---|
| v4 | Primary | 686 | 261 |
| v3 | Replication | 329 | 109 |

### Headline: $0.65 per contract, no slippage

[Net R](../glossary.md#net-r) with date-clustered [CIs](../glossary.md#ci). ΔR is
paired against the shipped exit.

| Arm | v4 net meanR | v4 ΔR | v3 net meanR | v3 ΔR |
|---|---|---|---|---|
| Shipped | −0.144 [−0.215, −0.071] | — | −0.113 [−0.231, +0.010] | — |
| TP 0.10 | −0.033 [−0.078, +0.012] | +0.111 [+0.056, +0.167] | −0.028 [−0.097, +0.038] | +0.085 [−0.014, +0.183] |
| TP 0.20 | −0.050 [−0.102, +0.003] | +0.094 [+0.045, +0.145] | −0.036 [−0.113, +0.040] | +0.076 [−0.006, +0.160] |
| TP 0.30 | −0.054 [−0.113, +0.006] | +0.090 [+0.047, +0.134] | −0.045 [−0.134, +0.043] | +0.068 [−0.000, +0.136] |
| TS 1 | −0.017 [−0.049, +0.016] | +0.127 [+0.063, +0.190] | +0.018 [−0.017, +0.052] | +0.130 [+0.012, +0.246] |
| TS 2 | −0.010 [−0.040, +0.022] | +0.134 [+0.071, +0.198] | +0.000 [−0.043, +0.044] | +0.113 [−0.001, +0.222] |
| TS 3 | −0.011 [−0.042, +0.023] | +0.133 [+0.069, +0.199] | −0.022 [−0.074, +0.033] | +0.091 [−0.016, +0.194] |
| TS 5 | −0.028 [−0.067, +0.013] | +0.116 [+0.057, +0.174] | −0.036 [−0.105, +0.033] | +0.077 [−0.023, +0.173] |
| OP 0.25 or session 5 | −0.014 [−0.049, +0.023] | +0.130 [+0.068, +0.192] | −0.009 [−0.069, +0.049] | +0.104 [−0.007, +0.213] |

What it says:

- **Every arm cuts the v4 loss.** Each paired CI clears zero, and the C5
  folds stay positive.
- **No arm pays.** No net level clears zero on either era.
- **Only `TS 1` replicates on v3, and only just.** Eight arms on two eras
  give about one such pass by chance, which is why C7 is required.
- **The declared 25%-of-spread line prints the same verdict.** Its levels sit
  lower, close to the plan-time read.
- **The hedge-sleeve conflict stands.** A fast exit removes the protection
  the §4 sleeve is held for, and only
  [`hedge_portfolio`](../arm-index.md#hedge_portfolio) can price that.

**Next.** The fast-exit bullet in [`next-steps.md`](../next-steps.md) §2.4 is
closed as a loss cut. C7 reads once, when the seal lifts. No new item.

---

## 2026-10-09 — `ruin_bound` — refusing the unaffordable pick keeps ruin away; nothing passes at $1,000

**At $500 the safest eligible cell is net cap 2.50 with the F2 refusal and no
guardrail (`SAFEST ELIGIBLE CELL: N250-F2 G-none`). At the operator's $1,000
sizing no cell meets the bounds.** Nothing ships: the study is a reading for
the operator, and `config/account-sim.yml` is unchanged.

_Era v4, exports of `2026-10-06`. The book holds 1,850 rows on 280 dates,
none on or after the seal. The
[registration](../pre-registrations/f4_deployment/ruin_bound.md) was accepted by
default on `2026-10-09`. The run drew 5,000 paths, seed `20261009`._

The study resamples the account walk in blocks. It asks which of 24
configurations earns the most while ruin stays under fixed bounds. Ruin means
losing half the account. The configurations are six cap cells times four
guardrails ([arms](../arm-index.md#ruin_bound)).

| Cell, PRIMARY, L = 45, $500 | P(ruin) | p95 marked DD | p99 | Median $ over H |
|---|---|---|---|---|
| N250-F2 G-none (chosen) | 0.0% [0.0, 0.1] | 24.1% | 30.6% | +$14,268 |
| N150-F2 G-none | 0.0% | 24.3% | 30.6% | +$11,345 |
| N150-F1 G-none (registered headline) | 17.8% | 86.7% | 101.5% | +$6,062 |
| N250-F1 G-none (tracked config) | 25.8% | 102.9% | 123.4% | +$10,408 |
| N250-F2 G-none at $1,000 | 5.6% | 74.0% | 94.9% | +$24,551 |

- **The ruin risk sits in the one-contract floor.** Every F1 cell fails the
  bar at $500. Taking a pick whose one contract costs more than the budget
  (F1) loses half the account on about one path in six.
- **Refusing that pick (F2) keeps ruin near zero.** All eight N150-F2 and
  N250-F2 configurations meet every clause on both populations at every block
  length. N100-F2 fails only A1.
- **No riskier cell earns its drawdown.** N150-F2 against S has a per-date CI
  of [-31.4, +3.7] dollars, -$2,816 in total.
- **The guardrails add little at $500.** On the eligible cells they rarely
  fire. At $1,000 the kill switch cuts ruin to zero but leaves the p95
  drawdown past 30%.

Two gate rulings followed a 100-path smoke run and are tagged in the
registration. The reserve now includes commission (R3), and R5 is read path by
path up to the shock. On the 5,000-path run the full-H R5 order held in 288 of
288 cells anyway. All gates pass, R2 matches `simulate()` on all 24 cells, and
576 truncation checks pass.

**Next.** [Next-steps item 5](../next-steps.md#waiting-on-the-operator) gains this
reading. Whether F2 should be the primary arm stays a question for a new
registration. Nothing changes the tracked cap until the operator does it by
hand.

---

## 2026-10-09 — cost sensitivity (N1): both tiers vanish, and there was no gross edge to lose

**Neither tier has a measured edge on v4, net of costs or before them.**
[`cost_sensitivity`](../arm-index.md#cost_sensitivity) printed `VANISHES` for
Tier A and Tier B at $0.65 per contract with no slippage. Both tiers' gross
intervals already include zero, so commission does not remove an edge.

**In production.** Nothing changes; the registration ships no rule. Under its
`VANISHES` wording, exit tuning on both tiers stops until a later book shows an
edge. Deployment stays an operator decision
([deployment-evidence](../deployment-evidence.md#caveats-on-the-ladder-as-a-whole)).

_Era v4, exports `2026-10-06 23:39`, sha `4004356`. The deployed top-3/day set
is 582 positions on 249 dates, `2024-01-10 → 2026-09-22`.
[Record](../study-results/f2_management/cost_sensitivity.md)._

### Registration

Accepted by default on 2026-10-09
([registration](../pre-registrations/f2_management/cost_sensitivity.md)). The
draft predated the 2026-09-24 commission-only re-price, so the stored R is
already net of the `ARM X` commission. The study adds `cost_total` back to get
gross R and charges every arm on that.

### ARM X, the graded arm

[meanR](../glossary.md#meanr), [CI](../glossary.md#ci) and [PF](../glossary.md#pf) are
net of $0.65 per contract per leg per side.

| Tier | Positions | Dates | Net meanR | 95% CI | Net PF | PF CI |
|---|---|---|---|---|---|---|
| A | 187 | 95 | +0.108 | [−0.016, +0.237] | 1.37 | [0.95, 1.98] |
| B | 395 | 177 | +0.088 | [−0.026, +0.193] | 1.25 | [0.94, 1.67] |

### The contour

| Tier | Gross meanR (`ARM Z`) | Gross CI | Point estimate first below zero | Positions in slippage cells |
|---|---|---|---|---|
| A | +0.114 | [−0.010, +0.243] | slippage 0.50 of the spread, any commission | 180 of 187 |
| B | +0.095 | [−0.019, +0.201] | slippage 0.50 of the spread, any commission | 371 of 395 |

The quote census passed G4: 6.4% of leg-sides needed fallback 2 or were
uncostable, against a 25% bar.

### What did not grade

- **C4, era stability.** The frozen v3 export has no `cost_basis`, so G3
  refuses it. Both verdict lines agree anyway, because C1 and C2 fail first.
- **C3, leave-one-out.** Not graded, since it only applies to a tier that
  passed C1 or C2.

### Next

N1 closes in [next-steps](../next-steps.md). It adds no new item. The missing
gross edge on v4 is the existing "v4 transfer is unvalidated" caveat, now
measured.

---

## 2026-10-09 — mechanical_benchmark — not built yet, awaiting a scrape; nothing ships

The study cannot yet say whether the picks beat a mechanical call spread. Its
census runs first and stops at `NOT BUILT — AWAITING SCRAPE`, because most
counterpart legs are not cached. Nothing ships.

_Era v4, with v3 as the stability read · exports 2026-10-06 23:39 · report:
`backtests/study_output/mechanical_benchmark-latest.txt` · recorded in
[study-results](../study-results/f1_selection/benchmark/mechanical_benchmark.md)._

**In production.** Nothing changes.

**What the census found (v4).**

| Arm | Built | Awaiting fetch | Dropped | Contracts to fetch |
|---|---|---|---|---|
| [`ARM M1`](../arm-index.md#mechanical_benchmark) | 168 | 275 | 139 | 399 |
| `ARM M2` | 39 | 365 | 178 | 311 |
| `ARM M2L` | 277 | 133 | 172 | 51 |
| `ARM U` (universe wraps) | 1,162 | 51,107 | 56 | 32,106 |

The population is 582 deployed picks on 249 dates. 111 of the drops are picks
with DTE of 180 or more, which the registration puts out of scope.

**Why it stops.** A pair whose nearest listed strike is not cached waits for a
fetch instead of being built on another strike. The cached strikes are the ones
the book traded, so reading the cached subset would bias the comparison toward
zero. `ARM U` is the arm that decides the question, and it needs stock bars for
1,978 universe tickers before its strikes can even be named.

**The registration.** Accepted by default on the drafter's defaults. The
rulings sit beside the text they amend in the
[pre-registration](../pre-registrations/f1_selection/benchmark/mechanical_benchmark.md). Two
matter most. The counterpart uses the pick's own expiry. The strike choice
reads only rows dated on or before the signal date.

**Next.** A new queue item in [`next-steps.md`](../next-steps.md) (item 15): the
operator decides whether to run the fetch, starting with the 710 same-ticker
contracts.

---

## 2026-10-07 — narrow_to_fit graded: headline NULL, $500 NARROW-FEASIBLE

**Narrowing an unaffordable spread does not rescue the $1,000 cell, and at
$500 it reads as feasible in-sample.** The headline (R, F3, $1,000) prints
`NULL`. The secondary (R, F3, $500) prints `NARROW-FEASIBLE`, meeting all five
criteria. The registration says the secondary never changes the headline.

**In production.** Nothing ships. The report closes "Nothing in this report is
a shippable rule." (R, F3, $500) becomes a candidate to be tested forward,
beside F2.

_Era v4 · exports 2026-10-06 23:39 · reports:
`backtests/study_output/narrow_to_fit-latest.txt` and
`pbo_ledger-latest.txt` · recorded in
[study-results](../study-results/f4_deployment/narrow_to_fit.md) · labels in
[arm-index](../arm-index.md#narrow_to_fit)._

### The scrape that cleared GN5

Two confirming passes of `fetch_substitute_legs.py --scope between` ran after
commit `fc716c3`. That commit made an expired contract's empty feed count as
evidence that the strike is unlisted. It counts only after two separate runs
agree, as the registration's `Resolved at build (2026-10-07)` clause states.
Commit `3412470` had already stopped the tracker dropping 404s older than an
hour.

| Pass | Empty strikes re-asked | Returned rows |
|---|---|---|
| 1 | about 1,934 | 2 |
| 2 | 1,950 | 0 |

An empty feed is therefore reliable evidence. The two strikes in pass 1 are
probably the NVDA pre-split feed-error strikes, or one RKLB 2025-10-31 68.50C.

| Skip-list entry | Count |
|---|---|
| `no_rows`, two checks | 1,623 |
| `no_rows`, one check | 327 |
| `http_404` | 3,271 |

The cache was pushed as `research-caches-20261007-1954`.

### Verdicts, PRIMARY

| Object | Q1: N1 / N2 median maxDD / N3 | Q2: N4 meanR, CI95 | N5 | Verdict |
|---|---|---|---|---|
| (R, F3, $1,000), net 1.50 | no / 31.8% / no | +0.110 [−0.117, +0.338] | not met | `NULL` |
| (R, F3, $500), net 1.50 | met / 13.6% / met | +0.248 [+0.113, +0.383] | met | `NARROW-FEASIBLE` |
| (R, F1, $1,000), stop basis | no / 34.0% / no | — | — | `NOT FEASIBLE` |
| F4, $500 budget, $1,000 stop | no / 31.5% / no | — | — | `NOT FEASIBLE` |

[N1–N5](../arm-index.md#narrow_to_fit) are the registered criteria;
[meanR](../glossary.md#meanr) and [maxDD](../glossary.md#maxdd) are in the glossary.
Both gates that print rather than exit now clear.

| Gate | $1,000 | $500 | Bar |
|---|---|---|---|
| GN5, unpriced share of over-budget picks | 5% | 9% | 10% or less |
| GN0, narrowed positions / dates | 70 / 58 | 198 / 141 | 60 / 25 |

| Cell, PRIMARY | Positions | Total $ | meanR | maxDD $ |
|---|---|---|---|---|
| (R, F3, $500), net 1.50 | 304 | 24,661 | 0.221 | −3,882 |
| (R, F3, $500), net 2.50 | 383 | 37,505 | 0.261 | −4,391 |
| (R, F2, $500), net 1.50 | 163 | 12,837 | 0.207 | −2,808 |
| (R, F1, $500), net 1.50 | 234 | 4,719 | 0.114 | −11,050 |

### Overfitting read

`pbo_ledger` now carries the four F3 cells as a third configuration set. The
[probability of backtest overfitting](../arm-index.md#pbo_ledger) (PBO) is the
share of splits whose in-sample best lands at or below the out-of-sample
median.

| Set | N | PBO total | PBO maxdd | PBO meanR | PBO bar |
|---|---|---|---|---|---|
| PRIMARY, ledger | 51 | 78.4% | 0.0% | 41.4% | 53.8% |
| PRIMARY, + ticker-cap | 59 | 69.4% | 0.0% | 32.4% | 42.2% |
| PRIMARY, + ticker-cap + F3 | 63 | 47.0% | 0.2% | 33.6% | 23.8% |
| SECONDARY, ledger | 51 | 71.5% | 0.0% | 58.2% | 40.6% |
| SECONDARY, + ticker-cap | 59 | 55.7% | 0.0% | 47.5% | 29.0% |
| SECONDARY, + ticker-cap + F3 | 63 | 35.0% | 0.0% | 33.9% | 15.5% |

PBO falls because one F3 cell wins most splits and keeps winning out of
sample. In PRIMARY, (R, F3, $500) at net 2.50 is the in-sample pick as below.

| Metric | In-sample pick | Below OOS median when picked | Full-path rank |
|---|---|---|---|
| total | 48% | 0% | 1 of 63 |
| maxdd | 4% | 2% | 9 of 63 |
| meanR | 24% | 1% | 1 of 63 |
| bar | 69% | 0% | 1 of 63 |

SECONDARY reads the same way. The registered cap cell, (R, F3, $500) at net
1.50, is almost never the in-sample pick, though it ranks near the top on the
full path.

| (R, F3, $500), net 1.50 | PRIMARY | SECONDARY |
|---|---|---|
| In-sample pick, any metric | 1% or less | 9% or less |
| Full-path rank, of 63 | 3rd to 8th | 3rd to 7th |

The bare-ledger PBO moved from 78.9% to 78.4% since 2026-10-06. That run read
the earlier 1,795-row book, so the two are not the same population.

### What this does not mean

- **It is the secondary.** The headline is `NULL`, and the registration says
  the secondary verdict never changes it.
- **It is one of many.** The sizing ledger has scored more than 60
  configurations on this one path. A low PBO says the F3 $500 cells rank
  persistently here, not that they will earn on new dates.
- **The 2026 year is weak.** N5 passes, but the narrowed subset's 2026 meanR,
  +0.095, is the lowest of its three years.
- **It is not shippable.** Only a forward grade on dates after acceptance can
  make it a rule.

**Next.** [`next-steps.md`](../next-steps.md) §0 replaces the scrape state with
this result. The operator decides whether (R, F3, $500) joins the F2 forward
registration draft. The cap cell stays at 1.50.

---

## 2026-10-07 — `ticker_class`: index ETFs are not more reliable

**Index ETFs carry no more reliable edge than single stocks once direction is held
fixed.** The primary contrast reads NULL. The four secondary contrasts read NULL or
UNDERPOWERED. Picking a best group is fragile, with a PBO of 0.367. The v3 replication
reads NULL as well, with a PBO of 0.845.

**In production.** Nothing changes. A NULL files nothing, by the registration's ship
criteria.

_Era v4 · exports 2026-10-06 23:39 · reports: `backtests/study_output/ticker_class-latest.txt`
and the v3 file beside it · registration
[`ticker_class`](../pre-registrations/f1_selection/benchmark/ticker_class.md), labels in
[arm-index](../arm-index.md#ticker_class)._

### Rulings

| Item | Ruling |
|---|---|
| In-sample book | Signal dates before 2026-08-11: 1,721 rows over 251 dates |
| Registration | Accepted 2026-10-07 with all seven recommendations |
| Group table | Fixed and hashed before any outcome was read; GT3 checks the hash |
| Trial ledger | A separate selection ledger, five trials, outside the three-arm cap |
| Forward window | Signal dates after 2026-10-07; 2026-08-11 to 2026-10-07 is in neither window |

### Contrasts, v4, net of cost

| Object | G1 meanR | Comparison meanR | Difference, CI95 | Verdict |
|---|---|---|---|---|
| P1, G1 vs single stocks | −0.089 | −0.058 | −0.031 [−0.149, +0.086] | NULL |
| S1, bear, G1 vs big tech | −0.187 | −0.170 | −0.017 [−0.194, +0.171] | NULL |
| S2, bear, G1 vs semis | −0.187 | −0.177 | −0.010 [−0.182, +0.155] | NULL |
| S3, bear, G1 vs rest | −0.187 | +0.018 | −0.205 [−0.382, −0.026] | NULL |
| S4, bull, G1 vs country | +0.295 | +0.320 | −0.024 [−0.359, +0.321] | UNDERPOWERED |

S3's CI is unadjusted. At its Holm level it is [−0.423, +0.025], so it is not CONTRARY.
S4 fails power on the index side, which has 48 bull positions.

### What did move

| Reading | Value |
|---|---|
| G1 share of the book's drawdown episode, 2025-12 → 2026-08 | 46% of the R, on 12% of positions |
| Median exit capture, bear: G1 / big tech / semis / rest | −1.22 / −0.66 / −0.67 / +0.10 |
| P1 difference by year: 2024 / 2025 / 2026 | +0.055 / +0.105 / −0.382 |
| v3 P1, bear in effect | +0.215 [+0.005, +0.427], voided by PBO |

These are printed readings, not verdicts. The two eras disagree in sign on P1.

### Unresolved

- **Index bear puts and the drawdown.** G1 carries a large share of the 2025-12 → 2026-08
  drawdown. This overlaps the existing [bear_position_study](../study-results/f1_selection/bear/bear_position_study.md)
  demotion, since 80% of G1 is bear. No new cut is graded here.
- **PBO ties.** 2,333 of 12,870 CSCV splits land exactly on the median, and PBO counts them
  against the selection.
- **The forward read** is STILL-OPEN with 0 forward dates.

**Next.** No queue change. The forward grade re-runs P1 once each side has 30 signal
dates after 2026-10-07.

### Addendum: regime, exploratory

**The `mech_cell` regime does not explain the gap; the late-2025 period does.** This read is
exploratory. It grades nothing and files nothing. The forward study
[`ticker_class_regime`](../pre-registrations/f1_selection/benchmark/ticker_class_regime.md) was drafted and
hashed before it ran.

_Same in-sample book as above · script and output in the session scratchpad, not the repo ·
raw CIs with no multiplicity control._

| Cut, bear plays, G1 vs S | G1 / S positions | Difference, CI95 |
|---|---|---|
| LVOL | 149 / 210 | −0.088 [−0.242, +0.067] |
| BEAR_HE | 27 / 46, thin | +0.109 [−0.185, +0.420] |
| BEAR_HE minus LVOL | — | +0.197 [−0.142, +0.542] |
| Before 2025-12-01 | 135 / 183 | +0.028 [−0.132, +0.197] |
| 2025-12-01 → 2026-08-10 | 54 / 97, thin | −0.378 [−0.589, −0.165] |
| LVOL, 2025-12-01 → 2026-08-10 | 41 / 71, thin | −0.406 [−0.621, −0.179] |
| Bull plays, LVOL | 41 / 582, thin | +0.256 [+0.065, +0.437] |

The 2025-12-01 boundary was taken from the drawdown episode, so it is outcome-informed. The
late-period loss sits inside LVOL. There, index bear puts hit 20% against 43% for single stocks.

`load_book()` labels unmapped rows `PROD`, not `NONE`. The draft was corrected for that and the
change is logged in it.

### Addendum: regime, all dates, exploratory

**No regime pattern survives the number of looks, and the two eras disagree in sign.** The
operator set the forward study aside and asked for every existing date instead. This read
spends the 2026-08-11 → 2026-09-22 dates the draft had kept unread. It grades nothing.

_Every v4 and v3 backtest date · script and output in the session scratchpad._

| Era | Rows | Dates |
|---|---|---|
| v4, all dates | 1,850 | 280 |
| v3 | 790 | 118 |

| Era | Tests run | Smallest BH q | Survives BH q ≤ 0.10 | Survives Bonferroni |
|---|---|---|---|---|
| v4 | 51 | 0.122 | none | none |
| v3 | 45 | 0.099 | bear BEAR × H-VOL grid cell | none |

The v3 survivor fails three robustness checks: median R, the exit-free E, and the later half
all flip sign. v4 cannot test it, since its G1 side is thin there.

| Bear plays, G1 − S | v4 all dates | v3 |
|---|---|---|
| BULL trend | −0.132 | −0.012 |
| Non-BULL trend | −0.035 | +0.280 |
| L-VOL | −0.088 | +0.120 |
| H/E-VOL | −0.162 | +0.202 |

On v4 every bear gap is negative. On v3, three of four are positive. Five of seven contrasts
disagree in sign across eras. Closed positions only change no sign on v4.

The strongest v4 reads are the 2025-12 → 2026-08 period: −0.410 non-BULL, −0.406 L-VOL. Both
pass every robustness check they can take, but their boundary is outcome-informed and their q
is 0.122. On v3 the same months read positive.

**Next.** No queue change. The forward draft stays a draft; the operator set it aside.

### Addendum: root cause of the late loss, exploratory

**The market shifted: no index sell-off came, and index bear spreads need one.** The loss is
not in the model's picks or the backtest. Almost all of it falls in 2026-04-08 → 2026-08-10,
after v3's last date.

| v4 bear plays | G1 positions | G1 meanR | S meanR | Gap |
|---|---|---|---|---|
| Before 2025-12-01 | 135 | −0.114 | −0.142 | +0.028 |
| 2025-12-01 → 2026-04-07 | 23 | −0.129 | +0.053 | −0.18, CI crosses 0 |
| 2026-04-08 → 2026-08-10 | 31 | −0.547 | −0.015 | −0.53 [−0.74, −0.32] |

| Market, from `spy_vix_daily_full.csv` | Before 2025-12-01 | 2026-04-08 → 2026-08-10 |
|---|---|---|
| Days followed by a 20-day SPY drop of 5% or more | 5.9% | 0% |
| Worst 20-day SPY move | −12.3% | −3.4% |

Over the late stretch SPY rose 14% and VIX fell from 21 to 15.5.

| Candidate cause | Finding | Knowable at entry |
|---|---|---|
| No sell-off | Realised move in sigma units absorbs 84–89% of the G1 × period interaction | No |
| Single-stock bears improved | About 37% of the gap change; skill or luck not separable | No |
| Exit timing, Dec–Apr | Time exits fired before the March 2026 sell-off; 22 positions | No |
| Strikes, tier, mix, pricing basis, cost, open marks | Unchanged, or the gap survives removing them | — |
| Put richness, skew, VIX, momentum | Higher late, but they do not predict within the earlier period | Yes, but null |

v3 is not counter-evidence. On the 13 dates both eras analysed, G1 bear reads the same:
v3 −0.137, v4 −0.125.

An index bear spread loses on average unless a crash arrives. A G1-vs-S contrast therefore
mostly counts how many sell-offs fell in its sample. Its effective sample size is the
number of sell-off episodes, not positions.

**Next.** No queue change. Any future test of index bear plays needs power counted in
sell-off episodes, and belongs with the hedge programme rather than selection.

---

## 2026-10-06 — sizing levers: ticker cap, credit census, overfitting

**No sizing lever is proven, and picking one from the ledger is mostly luck.**
Capping a ticker's signed total changes no verdict. The credit stop census now
has its floor and does not fire. The probability of backtest overfitting on the
sizing ledger is 74% to 79% on total return.

**In production.** Nothing changes. Every item is filed in
[deployment-evidence](../deployment-evidence.md#sizing-and-drawdown-candidates--open-2026-10-06),
marked concrete or to be tested.

_Era v4 · exports 2026-09-27 15:57 · 2026-09-28 book · reports:
`backtests/study_output/account_sim-ticker-cap-20261006.txt` and the
`pbo_ledger` run._

### Rulings

| Item | Ruling |
|---|---|
| F2, refuse the floor | Graded continuously on post-acceptance dates; forward; registration is a draft |
| Overfitting tests | Standing: a candidate from many configurations carries a PBO read plus forward grading |
| Ticker cap | Read as conformance with production `s03_risk`, not a new arm |
| F3 scrape scope | Owed |

### Ticker cap, primary, ARM R

| Cell | maxDD before → after | meanR before → after |
|---|---|---|
| (R, F1, $500), net 1.50 | 50.4% → 61.7% | +0.099 → +0.144 |
| (R, F2, $500), net 1.50 | 11.0% → 11.2% | +0.200 → +0.230 |
| (R, F1, $1,000), net 1.50 | 33.9% → 35.5% | +0.111 → +0.104 |
| (R, F2, $1,000), net 1.50 | 34.9% → 19.7% | +0.178 → +0.207 |
| (R, F2, $1,000), net 2.50 | 48.2% → 19.7% | +0.182 → +0.222 |

### Credit sl-none census

| Population | sl-none | `sl 1x` | Δ |
|---|---|---|---|
| Real rows, 50 over 23 dates (census code) | +$12,753 | +$10,781 | −$1,972 |
| Registered, 56 rows over 25 dates | +$13,710 | +$10,910 | −$2,799 |

`NOT FIRED`, not settled: 23 of 50 rows are still open. If XLE 07-22 and GLD
08-25 both finish at max loss, the gap is about +$16.

### Probability of backtest overfitting

| Ledger | PBO total | PBO maxdd | PBO meanR | PBO bar |
|---|---|---|---|---|
| Primary | 78.9% | 0.0% | 44.9% | 50.0% |
| Primary plus ticker-cap | 79.1% | 0.0% | 39.8% | 47.4% |
| Secondary | 73.9% | 0.0% | 60.6% | 41.7% |
| Secondary plus ticker-cap | 73.0% | 0.0% | 57.6% | 39.7% |

The 0% on maxdd is mechanical, since sizing sets drawdown.

### Unresolved

- **Tweak rows in the credit census.** The code reads real rows only. The
  default stays real-only until the operator decides.
- **The F3 scrape scope.** 862 contracts, or about 4,411 with `--scope between`.
- **F2 acceptance.** `refuse_floor_forward.md` is a draft.
- **Four items to be tested:** resting stops, the credit veto, earnings-in-hold
  exclusion, and F3. Details in deployment-evidence.

**Next.** No queue change. The credit census is re-read after the entry-window
redo ([`next-steps.md`](../next-steps.md) §0 step 2).

---

## 2026-10-01 — entry window, and `narrow_to_fit`'s cached cells

**A bigger stop does not rescue the 1-contract floor.** Every cached
take-the-floor cell of [`narrow_to_fit`](../pre-registrations/f4_deployment/narrow_to_fit.md)
reads `NOT FEASIBLE`, because A1's CI crosses zero. The headline F3 cells wait
on the substitute-leg scrape.

**In production.** The backtest now refuses a leg with no real quote by the
5th trading day after the signal, as `stale_leg_at_entry`. A leg first quoted
later inside that window moves the entry to that day. The redo of the affected
dates is not run yet.

### Rulings

| Item | Ruling |
|---|---|
| Entry window | 5 trading days; a late entry inside it is allowed |
| Seeded skip-list entries | Drop all 2,703; the redo re-checks them |
| `narrow_to_fit` | Registered; headline `(R, F3, $1,000)` |

### Cached cells, primary, ARM R

| Cell | Cap net | n | A1 meanR [CI] | A3 maxDD |
|---|---|---|---|---|
| F1, $500 | 1.50 | 226 | +0.099 [−0.015, +0.211] | 50.4% |
| F1, $1,000 | 1.50 | 181 | +0.111 [−0.037, +0.253] | 33.9% |
| F4, $500 sizing, $1,000 stop | 1.50 | 213 | +0.094 [−0.048, +0.226] | 31.1% |
| F2, $500 | 1.50 | 158 | +0.200 [+0.071, +0.326] | 11.0% |
| F2, $1,000 | 1.50 | 170 | +0.178 [+0.037, +0.308] | 34.9% |

- The $1,000 stop alone cuts maxDD from 50.4% to 31.1%. It does not lift A1.
- F2 at $500 still passes every gate but A5. It stays a post-hoc comparator.
- The 2.50 cap cell reads the same way. The full report is
  `backtests/study_output/narrow_to_fit-cached-20261001.txt`.
- The cached cells ran before the registration was committed. Their text was
  final when they ran, and the headline cells have not run.

### Profit factor

| Cell | n | PF ($) | PF (R) | A3 maxDD |
|---|---|---|---|---|
| F1, $500 | 226 | 1.04 | 1.32 | 50.4% |
| F1, $1,000 | 181 | 1.20 | 1.32 | 33.9% |
| F4, $500 sizing, $1,000 stop | 213 | 1.20 | 1.26 | 31.1% |
| F2, $500 | 158 | 1.75 | 1.73 | 11.0% |
| F2, $1,000 | 170 | 1.36 | 1.64 | 34.9% |

PF ($) is gross winning dollars over gross losing dollars; PF (R) is the same on per-trade R, ignoring size. The 2.50 cell and SECONDARY are in `narrow_to_fit-cached-pf-20261001.csv`.

- F2 at $500 has the best PF on both bases.
- F1 at $500 earns less per dollar lost than per R lost. The likely cause is
  the 1-contract floor's oversize positions. That cause is inferred, not
  tested.

### Unresolved

- **The F3 scrape is not funded.** It is about 867 contracts, about 3.6 h.
- **`bear_rewrap` does not apply the entry window**
  ([next-steps §2.11](../next-steps.md#s2-11)).

---

## 2026-09-29 — operator rulings, the 1.50 cell and the 2026 column

**Nothing ships, and the registered 1.50 cap cell is no longer feasible.**
The operator ruled on the five open items from the
[09-28 entry](#2026-09-28--loader-rulings-and-suite-re-run--the-book-reads-again).
A re-run of the registered cell on the 09-28 book fails A1 and A3. In 2026 the
A/B ladder reads flat, and its losses sit in one pocket.

**In production.** Nothing changes.

### Rulings

| Item | Ruling |
|---|---|
| Bear debit stop | No config change. The census is about `be_after`, off since 2026-08-24. `sl .50` is not adopted |
| `path_data_end` cut | Kept in every study's replays |
| VETO rows in `regime_gap_reread` | No registration. The study's real-only and post-13c cuts now print the pooled numbers, so fix the split first |
| BEAR_HE clause | [§5](../../docs/deployment-rules.md#s5) stands; an observation until its census is powered |
| `account_sim` cap cell | Open; the re-run below changes the question |

### The registered 1.50 cell on the 09-28 book

Run once with a copied config. The `-latest` files and site pages were
restored after it, and the report is not recorded.

| Primary, $25k, (R, F1) | Net cap 1.50 | Net cap 2.50 |
|---|---|---|
| Positions / dates | 226 / 135 | 321 / 170 |
| A1 meanR, CI | +0.099 [−0.015, +0.211] | +0.106 [+0.003, +0.206] |
| A1 2026 | −0.205 | −0.260 |
| A3 maxDD | 50.4% | 74.8% |
| Verdict | `NOT FEASIBLE` | `NOT FEASIBLE` |

On 09-21 the same cell read `FEASIBLE` at 20.3% on 142 positions. The book
has since gained June to September 2026 and the 09-24 re-price. No rung of the
capital ladder passes A1 under 1.50. (R, F2) meets A1, A2, A3, A4 and A6 under
both caps, failing A5; adopting it would need a new registration.

### The 2026 column, descriptive

Stored `realized_pnl_pct`, `load_book` defaults, date-clustered CI.

| Tier A+B | n | meanR [CI] |
|---|---|---|
| 2024 | 279 | +0.170 [+0.041, +0.296] |
| 2025 | 240 | +0.218 [+0.073, +0.354] |
| 2026 | 229 | −0.066 [−0.212, +0.073] |
| 2026, real `bull_call_spread` | 129 | +0.129 [+0.027, +0.232] |
| 2026, tweak `bull_put_spread` | 21 | −1.045 |
| 2026, clipped at −1 R | 229 | +0.02 (2025: +0.26) |
| 2026, the 20 rows past −1 R | 20 | −40 R summed (all 229: −15 R) |

- A+B no longer separates from tier C in 2026.
- The loss is credit-tail severity: a handful of rows past −1 R outweigh
  the rest. The worst 12 are tier-B `bull_put_spread`, most of them GLD and AMD.
- Selection holds: median MFE is +0.89 against +1.00 in 2025.
- Clipped at −1 R, 2026 is still weaker than 2025: flat, not negative.
- 103 of the 229 rows are marks rather than closed trades.

### Unresolved

- **`pnl_at_cap_pct` is not a current mark on `open_at_data_end` rows.** It
  runs on carried marks, and differs by more than one point on 58 of 148
  rows (operator count, 2026-09-28).
- **Two rows were entered after their last real quote.** GLD
  `bull_call_spread` (signal 2026-09-18, data end 08-14) and FSLR
  `bear_put_spread` (signal 09-15, data end 07-06). No other stored row has
  `path_data_end` before its signal date. Proposed rule, not built: refuse
  an entry when `path_data_end` precedes the entry day, as
  `stale_leg_at_entry`. Operator ruling owed.
- **The open rows concentrate in SMH.** Five of the ten largest
  `open_at_data_end` losers are SMH `bear_put_spread` rows, −$4,233
  together. They are one bet, not five.
- **The unlisted skip-list holds 2,703 seeded entries** that never passed the
  evidence gate; 651 carry a 2026-09-25 first-seen date, the outage day.
  Operator ruling owed on dropping them.
- **The study loader carries a second tier encoding.**
  `lib/book.py::ladder_tier` is a port, not an import, of
  `mapping.ladder_tier()`, and it lacks the credit-in-RANGE+L-VOL veto. Every
  tier cut in the research tier, the 2026 table above included, uses it.
  Pointing it at `mapping` changes study output, so it waits on the operator.
- **The backfill supervisor is not stuck; it is stopped.** Nothing has run it
  since 2026-09-24. Its GLD empties are deep in-the-money puts that the
  near-money filter admitted, not 404s or a range bug.

---

## 2026-09-28 — loader rulings and suite re-run — the book reads again

**The suite reads the re-priced book again, and 13 verdicts moved.** The
operator's three loader rulings and the mirror ruling are built, every
calibration gate passes, and the suite was re-run and recorded. This entry
supersedes the [2026-09-27 entry](#2026-09-27--suite-re-run--ten-studies-stop-and-the-other-22-read-a-book-the-loader-misreads),
whose run was never recorded.

**In production.** Nothing changes. Two moves bear on shipped rules and are
flagged below for the operator; neither edits
[`deployment-rules.md`](../../docs/deployment-rules.md).

| Provenance | Value |
|---|---|
| Era, exports | v4, pulled 2026-09-27 15:57 |
| Rows | 1,012 real, 2,029 proxy, 3,346 analysis |
| Pooled book | 1,795 rows over 280 dates, 2024-01-10 to 2026-09-22 |
| Code | `de5a6f3` plus the uncommitted work of 09-24 to 09-28 |
| Records | [study-results](../study-results/), one new v4 section per study |

### The rulings as built

Each is folded as `Resolved at build (2026-09-28)` into the
[architecture](../../docs/architecture.md) and the registrations whose gate it
changes.

| Ruling | What the code does now | Where |
|---|---|---|
| Add the row's cost back | The replay is compared with the stored figure plus `cost_total`, in production's own rounding. Blank `cost_basis` compares as before. | `lib/replay_basis.py::reproduces_pnl` |
| `open_at_data_end` rows stay as `cap_open` | Every replay runs on the Trade cut at `path_data_end`, the calibration's and every study's. `carried` rows are compared on the same cut. | `replay_basis.bounded`, `lib/book.py` |
| Count how much is marks | `load_book` prints a `book outcomes:` line into every report that loads the book. | `book.path_outcomes` |
| Deferred fills are a superseded basis | Their own `deferred_fill` class: kept, counted, never compared. `no_two_sided` rows are compared, because production filled them on the trigger day. | `replay_basis.classify` |
| Mirrors follow production | `hedge_instrument` fills and marks through `simulate`'s shared functions. `open_fill_legs` asks what `entry_day_fill` would do. | `lib/hedge_instrument.py`, `lib/reprice_targets.py` |

| Returned book, 1,795 rows | Count |
|---|---|
| `open_at_data_end`, a mark at the data end | 192 |
| `carried` | 126 |
| Deferred exit fills | 43 |
| `no_two_sided` | 21 |

### Calibration before and after

| Debit rows | 09-27 loader | 09-28 loader |
|---|---|---|
| Real, 762 | 3 reproduce, 745 hard | 722 reproduce; 25 deferred, 14 superseded, 1 boundary tie, 0 hard |
| Proxy tweak, 575 | 0 reproduce | 541 reproduce, 14 deferred admitted, 1 hard |
| Credit, 250 | not reported | 247 exact, 3 deferred |

The one hard proxy row is AAPL 2025-04-09, a `dollar_stop` and `stop_loss`
tie at the same pnl. The boundary-tie check nudges only the pt and sl
thresholds, so it stays excluded; nothing was loosened to admit it.

### What moved

Every run exited 0 after three fixes made during the run (below). Drivers:
population (a), the 09-24 re-price (b), today's loader basis (c). No move can
split (a) from (b), because both changed in one run.

| Study | 09-19 | 09-28 | Likely driver |
|---|---|---|---|
| `bear_arm` B2 | `NOT met` | `MET`, `sl .50` Δ=+0.033 | (b) or (c) |
| `mech_regime_recut` | `OR-VETO REJECTED` | `OR-veto passes this criterion` | not separable |
| `text_features` | every feature NULL | `invalidation_level`, `trigger_level` CANDIDATE | (a); label coverage 51.1% |
| `exit_drawdown` | 7 `UNDERPOWERED` | U/a, U/b `REACTIVE-AGAIN` | (a) |
| `exit_from_text` E2 | `CANDIDATE` | `NULL` | not separable |
| `staged_exit` | NULL in substance | `REACTIVE-AGAIN` | (c) or (a) |
| `volume_signal` | `PATH-VOL-PROXY` | `NULL — the volume column is CLOSED` | not separable |
| `financed_spread` | F4-d20 $100 `RE-WRAP` | every cell `NULL` | not separable |
| `account_sim` | A1 holds, A3 fails | `NOT FEASIBLE`, A1 fails too | (a) and (b); 2026 at −0.260 |
| `concurrency_correlation` | `RESTATEMENT` | `NOISE` | not separable |
| `portfolio_delta` | `NOISE` | `DELTA-DOSE-RESPONSE`, descriptive | (a) |
| `hedge_sizing` | D1 4 candidates | D1 `NOT MET` | not separable |
| `hedge_timing` H4 | `NULL` | `UNSTABLE` | (b): H4 is the dollar arm |

Unchanged tokens: `bear_position_study`, `emission_timing`,
`macro_event_study`, `trigger_entry`, `v4_bridge`, `exit_switch_*`,
`selection_order`, `ladder_overlay`, `hedge_portfolio` (both),
`hedge_structure`, `bear_rewrap`. The rest moved numbers only. Verbatim
lines are in each record and in `catalog.py`.

### Moves that touch shipped rules

- **Gap-up prohibition, [§4](../../docs/deployment-rules.md#s4).**
  `hedge_timing` H3-GAP is `CONTRARY` again, −0.457 CI [−0.744, −0.177]. The
  09-27 `NULL` was a loader artifact, so the prohibition keeps its support.
- **Bear debit stop.** `bear_arm` B2 now meets its exit-fix criteria at
  `sl .50`, while the rollback census still prints
  `REVERT CONDITION FIRED`. The 2026 cell alone straddles zero. Operator
  decision; the default is no config change.
- **BEAR_HE clause.** `exit_switch_structure_study` Q2 reads Δ=−5.0875
  with 23% retained. It is still an observation, because its census is
  underpowered at 12 affected dates.
- **Ladder.** A and B still beat C, but VETO rows now average the same as A
  (`regime_gap_reread`). No study prints a verdict on a `bull_call_spread`
  tier cell.

### Fixes made during the run

- `trigger_entry` G-SYNTH failed on 275 rows, because
  `emission_timing.synth_trade` rebuilt from the cut Trade. It now builds
  from the uncut row and cuts the synthetic at the same date.
- `account_sim`'s chart pages refused the report, because the loader's
  stderr line landed inside the CONFIGURATION block. The book now loads
  before that block prints.
- `config/macro-events.yml` gained the Jul 2026 FOMC minutes, released
  2026-08-19 per the Fed's calendar page, so `macro_event_study` G0 passes.
  `make mech-regime` now runs through 2026-09-25.

### Unresolved

- **Variant replays of open rows stop at the data end.** The loader hands
  studies the cut Trade, which follows production's rule. The default was
  chosen so a `cap_open` outcome stays one under every profile; reverting
  means handing `t` uncut in `book.py`.
- **`prompt_eval`** was skipped as designed; it needs its own invocation.
- The AAPL 2025-04-09 dollar-stop tie is one excluded proxy row.

**Next.** [`next-steps.md`](../next-steps.md) §2.11 closes the loader and
mirror items. The two rule-bearing moves wait on the operator.

---

## 2026-09-27 — suite re-run — ten studies stop, and the other 22 read a book the loader misreads

**The first suite run on the re-priced book cannot be read.** The re-price
changed what a stored row means, and the research book loader still compares
each row with the frozen harness on the old terms. So 745 of 762 real debit
rows fail calibration, and 575 proxy rows fall out of the pooled book. Ten
studies stop on their gates. The other 22 print, but on a book that is not the
one they name.

**In production.** Nothing changes. No verdict in `catalog.py` was edited, and
nothing was appended to [study-results](../study-results/). A verdict printed on
this book would be recorded as the v4 answer and then have to be disowned.

| Provenance | Value |
|---|---|
| Era, exports | v4, pulled 2026-09-27 15:57 |
| Rows | 1,012 real, 2,029 proxy, 3,346 analysis |
| Pooled book | 1,241 rows over 269 dates; 1,325 over 207 on 09-19 |
| Code | `de5a6f3` plus the uncommitted mirror work |
| Reports | `backtests/study_output/`; the 09-19 set was copied aside first |

### Why the calibration fails

The loader replays every stored debit row under the frozen
[harness](../../scripts/backtest_study/lib/harness.py) and admits it only if the
exit, the day and `realized_pnl_pct` match. Three changes since 09-19 break
that match, and none is a pricing error.

| Cause | Real debit rows | Proxy debit rows |
|---|---|---|
| Stored P&L is net of commission; the replay is gross | 559 | 469 |
| `path_status` is `open_at_data_end` | 119 | 32 |
| `path_status` is `carried` | 51 | 44 |
| The exit filled on a later day (`exit_fill` `deferred_n`) | 16 | 12 |
| Reproduces, or differs only by an old exit rule | 17 | 18 |

- **Cost.** Every row now carries `cost_basis` `commission_only`. The replay
  matches the exit and the day, and misses the P&L by exactly the row's cost.
  `lib/mtm_curve.py` already adds the cost back for the same reason
  (2026-09-23), and the loader does not.
- **Open rows.** 148 real rows and 44 proxy rows are positions still open
  when their data ran out, stamped `cap_open` at `path_data_end`. Their stored
  mark path still runs the full grid on carried marks, so the replay keeps
  going past the data end. The real ones enter every study as closed outcomes.
- **Deferred fills.** The frozen harness fills on the trigger day. Production
  has filled on the next two-sided day since 2026-09-19.

### What each study did

| Study | Outcome | Cause |
|---|---|---|
| `bear_position_study`, `exit_switch_mech_study`, `exit_switch_structure_study` | `*** HARNESS VALIDATION FAILED — STOPPING per pre-registration. ***` | calibration |
| `exit_mechanism_study`, and its credit arm | `CALIBRATION FAILED — variant numbers below are NOT trustworthy.` | calibration |
| `account_sim`, and its compounding arm | `GATES: FAILED — G2`, on `calibrated debit picks re-replayed: 0` | calibration |
| `exit_drawdown` | `*** G-CAL FAILED: account_sim's own G2-G5 did not pass` | inherits `account_sim` |
| `trigger_entry` | crashed: `StatisticsError: fmean requires at least one data point` | no row passed its calibration gate |
| `hedge_structure` | `reconstructs: 1239 / 1241  (99.8%)`, `R2 FAIL` | two open QQQ bear puts; see below |
| `macro_event_study` | `*** G0 REFUSAL: calendar does not cover the book span for ['fomc_minutes'] — extend config/macro-events.yml, do not narrow the book. ***` | the book now ends 2026-09-22 |
| `prompt_eval` | usage error, no sub-command | designed; not a study run |
| 22 others | exit 0 | on the misread book |

**The two `hedge_structure` failures are a different cause.** QQQ 2026-08-26
and 2026-09-14 are open positions priced on 2026-09-24. The cache gained
quotes for 09-23 and 09-24 after that, so the mirror's marks and the stored
carried marks disagree from 09-23 on. A row priced on a still-growing cache
will keep doing this until its options expire.

### The 22 that printed

None of these moves can be read. The population changed (+19 analysis dates,
+40 result rows) and the loader dropped three quarters of the proxy debit rows
in the same run, so no move can be split into the two. They are listed so
the next valid run has something to compare with.

| Study | 09-19 record | This run |
|---|---|---|
| [`hedge_timing`](../arm-index.md#hedge_timing) | H3-GAP `CONTRARY` | H3-GAP `NULL`; H4-CHOP and H4-GAP `UNSTABLE` |
| [`hedge_sizing`](../arm-index.md#hedge_sizing) | D1 candidates 4; D2, D3 `NOT MET` | D1 `NOT MET`; D2, D3 `MET` |
| `mech_regime_recut` | `OR-VETO REJECTED` | `OR-veto passes this criterion` |
| `volume_signal` | `PATH-VOL-PROXY` | `NULL` |
| `selection_order` | `ORDERING-IS-NOISE` | `UNDERPOWERED` |
| `concurrency_correlation` | `RESTATEMENT` | `NOISE` |
| `hedge_portfolio` admitted arm | `PRECONDITION-NULL` | `UNDERPOWERED` |
| [`financed_spread`](../arm-index.md#financed_spread) | F4-d20 $100 `RE-WRAP` | F4-d10 pt50 and $100 `RE-WRAP`; every F4-d20 cell `UNDERPOWERED` |
| [`exit_from_text`](../arm-index.md#exit_from_text) | E2 MECH LVOL N=3 `CANDIDATE` | every cell `UNDERPOWERED`; 5 of 1,241 rows passed its gate |
| `ladder_overlay` | every v4 cell `NULL` | L-F4, L-T0 and L-T0-TEF `UNDERPOWERED` |
| `bear_arm`, `v4_bridge`, `hedge_portfolio`, `portfolio_delta`, `ml_combination`, `bear_rewrap` | — | same verdict tokens, numbers moved |
| `text_features`, `staged_exit`, `next_day_move`, `bear_giveback`, `regime_gap_reread`, `emission_timing` | — | numbers only |

The `hedge_timing` line matters most once the book is fixed. H3-GAP is the only
support left for the gap-up prohibition in
[§4](../../docs/deployment-rules.md#s4). If a valid run also prints `NULL`, the
prohibition has no study behind it.

### What changed since the 09-19 run

The re-price and the pricing rules are in the 2026-09-23 and 2026-09-24
entries below. In one list:

- **The whole book was re-priced on 2026-09-24.** It first ran at $0.65 a
  contract plus 25% of the quoted spread, then again commission-only
  ([entry](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-24-latest--backtest-costs--commission-only-the-operator-fills-spreads-at-the-mid)).
  The end-of-data guard stamps `path_status` and `path_data_end`. BacktestResults went
  from 603 to 972 rows.
- **Repairs on the tabs.** Two concurrent sessions left 461 duplicate keys,
  repaired by a `--cache-only --redo`. The 2025-07-29 EEM and COIN orphans and
  the corrupt IBIT "bot" row were deleted. All 99 plays that left
  BacktestResults are on BacktestProxy.
- **Junk quotes** ([entry](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-24-earlier--backtest-pricing--a-junk-quote-is-no-longer-a-price-a-mark-or-a-spread)).
  A bought leg into a junk quote with no trade is refused as
  `junk_entry_quote`. A junk side pays commission only.
- **Proxy `skip_reason`.** A row the snap or probe priced from real history now
  reads `snap_priced`, not `no_history`.
- **The `bear_rewrap` mirror follows the junk rule.** Production's entry and
  junk-mark choices are shared functions in `scripts/backtest/simulate.py`,
  and the mirror imports them. Production output was byte-identical over
  10,156 simulations. Reconstruction on the 09-24 book went from 1,154 to
  1,159 of 1,159. `overlay_campaign._row_spread` now calls production's
  `_leg_spread`. The three registrations that promised an unchanged
  `bear_rewrap` carry a `Resolved at build (2026-09-24)` note.
- **Nineteen analysis dates were added**, 2026-06-01 to 2026-07-14. That
  brought AnalysisClaude to 3,346 rows and BacktestResults to 1,012.
- **An unlisted-contract skip list.** `_unlisted.jsonl` records contracts
  Barchart does not list, and `--retry-unlisted` overrides it. A dead contract
  now costs 1 to 3 seconds instead of about 15
  ([architecture](../../docs/architecture.md)).

### A descriptive read of the re-priced book

Not a registered study, and computed on the 972-row export, before the 19 new
dates. It was not recomputed on this export.

| Cut | Result |
|---|---|
| Closed book | −$25 a trade, CI −$108 to +$59: no edge |
| A/B against C ([ladder](../glossary.md#tier-ladder-abcveto)) | holds |
| `bull_call_spread` | +$167 a trade, CI +$32 to +$306, about half its old edge |
| `bull_call_spread` by tier | neither tier clears zero alone; NVDA carries it |
| 2026 loss | one CAR strangle, −$17.9k |
| 2026 closed trades | 39% reached +10% MFE and still closed at a loss |

### Unresolved

- **The loader and the stored rows disagree.** Three rulings are owed before
  the suite can run. Should calibration add the row's cost back, as
  `mtm_curve` does? What is an `open_at_data_end` row to a study: excluded, or
  an outcome? Is a deferred fill a superseded basis, like a `trailing_stop`
  row? The default is that nothing runs. Each changes what a gate admits,
  which is why none was changed here.
- **Two research mirrors are deferred.** `lib/hedge_instrument.py` still marks
  at the raw mid, and what G-FILL calls "fillable" depends on the ruling.
  `lib/reprice_targets.py::open_fill_legs` still uses the pre-junk entry test.
- **2026-06-29 has a partial counterpart IV.** Repeated SSL errors stopped
  the fetch, so that date was analysed with some IV columns blank.
- **The 06-01 to 06-08 scrapes hit the 500-row cap.** Six sessions' flow
  files may be truncated, and their analyses read what survived.
- **29 old proxy rows on the double-analysis dates were deleted** by another
  session on 2026-09-24. Copies are in the `_snapshot-*` files.
- **Legacy `no_history`.** Proxy rows written before 2026-09-24 keep the old
  label, even when the snap priced them.
- **The 7-ETF backfill supervisor is stuck** in a loop on GLD 2022-06-03
  puts.
- **`macro_event_study` needs its calendar extended** for `fomc_minutes`, and
  the mech-regime table ends 2026-09-18 (`make mech-regime`).
- **Operator decisions owed from the 09-19 run.** The `account_sim` capital
  question, the `bear_arm` revert print and the BEAR_HE observation are still
  open. The four stored-book re-price items are done
  ([next-steps](../next-steps.md) §0).

**Next.** The loader rulings go to the top of
[next-steps](../next-steps.md#s2-11) §2.11. The suite re-runs, and records, after
them.

---
