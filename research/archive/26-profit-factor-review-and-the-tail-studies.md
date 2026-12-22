# Archive 26 — 2026-10-29 to 11-18: profit-factor review, `mechanical_baseline`, the tail and rebound studies, and `focus_list`

_Status: historical (covers 2026-10-29 to 11-18). Not re-reviewed when cut on 2026-12-22: entries were moved verbatim, and a later entry or volume may supersede one here. Check a figure against later volumes first. Live record: [current.md](../current.md)._

Covers 2026-10-29 to 11-18: profit-factor review, `mechanical_baseline`, the tail and rebound studies, and `focus_list`. Moved here verbatim from `current.md` on 2026-12-22; only its
relative links were re-based one level. Sections run newest first, as they did in `current.md`.

---

## 2026-11-18 — daily_vol_structure: no daily straddle or ratio pays on QQQ or SMH

**`daily_vol_structure` finds nothing that pays.** All 144 graded cells are `NULL`, and 19 of
the 20 unconditional sides are `NULL`. Nothing ships, and there is no forward read to run.

_Report: `backtests/study_output/daily_vol_structure-latest.txt` · record:
[`daily_vol_structure.md`](../study-results/f3_structure/daily_vol_structure.md) · era v4,
in-sample window before the seal · code 847d0ef · run 2026-11-18 10:37 ·
graded by `study_review` 2026-11-18, verdict agrees._

**In production.** Nothing changes.

- **No structure pays on every day.** The long straddle and both 1x2 ratios were entered on
  each of 632 sessions, at 30 and 7 days to expiry. That gives 591–628 trades per series.
- **No price or volume reading moves the result.** Discovery ranks no cell; the smallest q is
  0.953. With no ranked cell, PBO is not computed.
- **One `CONTRARY`.** The long leg of the QQQ 30-day put ratio loses −0.065% a day
  [−0.105%, −0.024%]. That does not make selling it pay; the short leg reads +0.050%, `NULL`.
- **The LIVE analysis cells are all `UNDERPOWERED`.** They hold 16–28 LIVE dates against a
  floor of 60, as the registration expected.
- **Coverage is complete.** 2,498 of 2,528 trades built; 30 QQQ trades drop because no strike
  near spot was listed. No trade awaits a contract.
- **Nine trades reconcile by hand.** Three per structure match the trades file exactly,
  including six credit entries and four junk-quote exits.

**The fetch.** It took ten rounds and about 5,600 contracts over 2026-11-16 to 11-18. A Wi-Fi
drop at 03:05 on 11-17 stopped round 1 cleanly, and a restart picked up the rest. The cache
was pushed after round 1 and at the end.

**Next.** Nothing is queued behind this study. `exit_mark_clock` stays `UNDERPOWERED` until the
seal lifts.

---

## 2026-11-16 — selloff_put_diagonal: every cell built, the verdict holds

**`selloff_put_diagonal` still prints `NO-EDGE (PROVISIONAL)`.** All six cells that waited on
the every-cell fetch are now built. The primary objects did not move, because the fetch touched
only non-primary cells. Nothing ships.

_Report: `backtests/study_output/selloff_put_diagonal-latest.txt` · record:
[`selloff_put_diagonal.md`](../study-results/f1_selection/regime/selloff_put_diagonal.md) · era v4,
in-sample window before the seal · code 52842b4 · run 2026-11-16 19:27 ·
graded by `study_review` 2026-11-16, verdict agrees._

**In production.** Nothing changes. The forward read stays `STILL-OPEN`.

- **The primary objects are unchanged.** `ARM K` vs zero is `PAYS` at +0.188R. Its gain over
  calm weeks is +0.119R [−0.004, +0.232], so it stays `NULL`.
- **Overfitting can now be read as registered.** PBO across all ten cells is 0.053, below 0.5.
  The 2026-11-13 run had only four cells, and the review flagged that.
- **The put diagonal adds nothing.** It is `NULL` against zero, against its calm weeks and as a
  put contribution.
- **Horizon 6 cycles stays the one `CANDIDATE` (SECONDARY).** Its sell-off entry beats its own
  calm weeks at adjusted p 0.008. A secondary can never promote a cell. That needs a forward
  read and a new registration.
- **One new secondary token.** With the day-D close fill, the put costs money (`PUT-COSTS`,
  adjusted p 0.024).

**The fetch.** Seven rounds took 184 contracts. Each round exposed the next nearest strike, and
many of those are unlisted on Barchart. The cache was pushed once at the end.

**Next.** The `daily_vol_structure` fetch (§2.24). It ran 2026-11-16 to 11-18; see the entry above.

---

## 2026-11-15 — focus_list first run: beats the card on v4, not on v3

**`focus_list` prints `FOCUS-BEATS-CARD` on the v4 book, and the v3 replication prints `NULL` with
the opposite sign.** Nothing ships. The result is filed as "to be tested", and the forward read
behind the holdout seal is the test.

_Report: `backtests/study_output/focus_list-latest.txt` and `focus_list-v3-20261115.txt` · record:
[`focus_list.md`](../study-results/f1_selection/benchmark/focus_list.md) · era v4, bare exports of
2026-10-26, signal dates before 2026-09-23 · code abab7a3, working tree dirty · run 2026-11-15 ·
graded by `study_review` 2026-11-16, verdict agrees._

**In production.** Nothing changes. The card, its tiers and its caps stand.

**Evidence.** [R](../glossary.md#r) is net of commission, and intervals resample signal dates.

| Object | v4, in-sample | v3 replication, same path |
|---|---|---|
| [`focus_list` P1](../arm-index.md#focus_list) verdict | `FOCUS-BEATS-CARD` | `NULL` |
| Gain, `ARM F` minus `ARM C` | +0.140 [+0.061, +0.220] | −0.064 [−0.241, +0.096] |
| Dates, `ARM F` positions | 185, 289 | 64, 100 |
| `ARM N` band, 95th percentile | +0.090 | +0.009 |
| `ARM F` mean R per position | +0.196 [+0.075, +0.309] | +0.407 [+0.171, +0.663] |
| `ARM C` mean R per position | +0.067 | +0.411 |
| Gain without the largest name | +0.107, without NVDA | −0.116, without GLD |
| Criteria not met | none | 1, 2, 4, 6 |
| `D1`, list against the card's other names | +0.297 [+0.113, +0.495] | not printed |

**How to read it.**

- **The two eras disagree on one market path.** The same names beat the card's other picks under
  the v4 prompt and did not under the v3 prompt. So the v4 gain belongs to which plays v4 emitted
  off the list, not to the names alone.
- **The v4 card's off-list picks were weak.** `ARM C` earned +0.067 R a position against the
  list's +0.196. On v3 the two were level.
- **The list was chosen with hindsight.** The operator named it after trading these names, and
  every eligible row is a bull play on a rising tape. The registration says no in-sample figure
  can confirm it.
- **The pre-run expectation was wrong.** The registration expected `NULL` on v4.

**Caveats.**

- **Pending rows.** The loader dropped 44 pending `ARM C` picks on 29 dates before ranking, so the
  in-sample read can move as those rows close.
- **A pre-run review changed the code, not the bar.** An independent reviewer read the module
  before any outcome. It asked for an era guard, a pinned forward-read file and a count of
  displaced pending picks. Each is tagged `Resolved at build` in the registration.

**Next.** [`next-steps.md`](../next-steps.md) §2.30 stays open: grading is done (2026-11-16), and
the forward read waits for the seal. A new entry in
[`deployment-evidence.md`](../deployment-evidence.md#a-fixed-watchlist-to-be-tested-forward).

### Addendum, 2026-11-15: the per-ticker read, post hoc

**Two names carry the v4 result, and they are not the names the operator trades most.** The
operator asked for this table after the run. The registration grades no name, so it is a
description with no verdict.

_Same run and populations as above. `ARM F` picks only. "Against the card" is the pick's R minus
the card's mean R that date, averaged._

| Ticker | v4 picks | v4 mean R | v4 win rate | v4 total R | v4 against the card | v3 picks | v3 mean R | Live opens |
|---|---|---|---|---|---|---|---|---|
| NVDA | 83 | +0.232 | 63% | +19.23 | +0.115 | 23 | +0.271 | 9 |
| GLD | 50 | +0.359 | 82% | +17.94 | +0.257 | 31 | +0.766 | 3 |
| META | 29 | +0.268 | 59% | +7.76 | +0.112 | 9 | +0.460 | 3 |
| MU | 23 | +0.015 | 43% | +0.35 | +0.088 | 5 | +0.084 | 24 |
| AMD | 19 | −0.377 | 37% | −7.17 | −0.263 | 4 | +0.641 | 5 |
| SMH | 16 | −0.066 | 50% | −1.06 | −0.092 | 0 | — | 15 |
| TSM | 15 | +0.430 | 73% | +6.44 | +0.316 | 6 | +0.114 | 16 |
| GOOGL | 14 | +0.492 | 71% | +6.88 | +0.251 | 3 | −0.784 | 0 |
| QQQ | 11 | +0.109 | 64% | +1.19 | +0.264 | 5 | +0.068 | 11 |
| XLE | 10 | +0.158 | 60% | +1.58 | +0.074 | 4 | −0.250 | 0 |
| XLF | 8 | +1.082 | 100% | +8.66 | +0.638 | 3 | +0.776 | 0 |
| CRWV | 5 | −0.811 | 0% | −4.06 | −0.368 | 0 | — | 7 |
| PLTR | 5 | −0.060 | 40% | −0.30 | −0.082 | 6 | +0.371 | 3 |
| GOOG | 1 | −0.784 | 0% | −0.78 | −0.546 | 1 | +1.326 | 6 |

| The card's off-list picks | v4 | v3 |
|---|---|---|
| Picks, mean R | 299, −0.027 | 141, +0.337 |
| TLT picks, total R | 18, −13.85 | 11, −1.53 |
| TSLA picks, total R | 22, −7.58 | 5, +0.35 |

- **NVDA and GLD are 37 of the list's 57 R on v4.** The operator opened them 12 times live out of
  102 list opens.
- **The three names the operator opens most add little.** MU, TSM and SMH hold 55 live opens and
  about 6 R of the v4 total.
- **The v4 gain is partly the card's off-list losers.** TLT and TSLA alone cost the card about
  21 R on v4. On v3 the off-list picks earned as much as the list.
- **Most rows are too thin to read.** Ten of fourteen tickers have fewer than 20 picks.

A list changed after this table is a new registration, and its in-sample read would be chosen on
outcomes.

---

## 2026-11-15 — focus_list registered: a fixed watchlist against the card

**`focus_list` is registered, and no module exists yet.** It asks whether taking picks only from
a fixed 14-ticker watchlist beats the card's own top three on the same dates. Nothing ships.

_Registration: [`focus_list.md`](../pre-registrations/f1_selection/benchmark/focus_list.md),
accepted by the operator 2026-11-15 · census on the v4 exports on disk that day, signal dates
before 2026-09-23, with no outcome column loaded · two fresh second readers, six blockers, all
fixed before acceptance._

**In production.** Nothing changes. The card, its tiers and its caps stand.

**Why.** The operator asked whether to trade on judgement instead of the system, then said the
trick is to take fewer trades and focus on a few names. A read of the journal the same day showed
trades matched to a card play near flat and unmatched trades carrying nearly all of the loss.
Dollar figures stay in `journal/`.

**The design.** [`focus_list` ARM F](../arm-index.md#focus_list) takes up to three Tier A/B picks a
day from the watchlist. It is paired by date with `ARM C`, the card's top three. `ARM N` draws
random eligible picks on the same dates and tiers as the null band. Six criteria must hold for
`FOCUS-BEATS-CARD`.

| Group | Tickers | Eligible rows | Live opening trades |
|---|---|---|---|
| semis | MU, TSM, SMH, NVDA, AMD | 158 | 69 |
| AI | CRWV, GOOG, GOOGL, PLTR, META | 54 | 19 |
| GLD | GLD | 51 | 3 |
| QQQ | QQQ | 12 | 11 |
| traditional | XLE, XLF | 19 | 0 |
| The watchlist | 14 tickers | 294 of 699 | 102 of 117 |

| Overlap of `ARM F` with the card | Count |
|---|---|
| `ARM F` positions the card also takes | 244 of 289 |
| Dates on which both arms hold the same picks | 48 of 185 |

**Caveats.**

- **The watchlist is close to the card.** Most of its positions are card picks too, so `P1`
  mostly measures the card's off-list picks.
- **The in-sample run cannot confirm the list.** The operator chose it after trading these names,
  and `ticker_pattern` once flagged GLD. The forward read is the test.
- **Every eligible row is a bull play.** An in-sample pass may only record how these names moved
  in 2024–26.
- **The drafter filled two groups by counts.** The AI names are the non-semi stocks with three or
  more live opening trades. XLE and XLF have the most eligible rows in their sectors.

**Next.** A new item, [`next-steps.md`](../next-steps.md) §2.30: build the module, run it on both
eras, then grade it. The forward read starts 2026-11-16 and waits for the holdout seal to lift.

---

## 2026-11-15 — tail_rebound_etf: no rebound edge on QQQ or SMH either

**`tail_rebound_etf` prints `NO-EDGE` on all four co-primaries and seven of eight secondaries.**
After the first intraday 2σ VXN breach of an episode, or the first session of a completed 5% fall,
neither QQQ nor SMH beat its usual one-month return detectably. Neither beat SPY's return on the
same dates either. Nothing ships.

_Report: `backtests/study_output/tail_rebound_etf-latest.txt` · record:
[`tail_rebound_etf.md`](../study-results/f1_selection/regime/tail_rebound_etf.md) · unversioned
yfinance OHLC, QQQ 1999-03-10 and SMH 2000-06-05 to 2026-11-13, VXN from 2001-01-23 · code d273f1a
(tree dirty: this study and `tail_rebound`) · run 2026-11-15 20:27 · registered and accepted by
default 2026-11-15 after a fresh second reader · not yet graded by `study_review`._

The operator asked `tail_rebound`'s question on two tech ETFs after SPY's null. The
[registration](../pre-registrations/f1_selection/regime/tail_rebound_etf.md) imports `tail_rebound`
unchanged. VXN supplies the implied move for both ETFs, since SMH has no index of its own. The four
h = 21 arms form one Holm family, m = 4.

| Object | Entries (clusters) | After the event | Unconditional | Excess [95% CI] | Verdict |
|---|---|---|---|---|---|
| `tail_rebound_etf QQQ-A21`, breach | 138 (89) | +0.19% | +0.85% | −0.66% [−1.97%, +0.61%] | `NO-EDGE` |
| `tail_rebound_etf QQQ-B21`, 5% fall | 152 (96) | +1.39% | +0.83% | +0.56% [−0.86%, +1.94%] | `NO-EDGE` |
| `tail_rebound_etf SMH-A21`, breach | 335 (106) | +1.04% | +1.01% | +0.02% [−0.99%, +1.06%] | `NO-EDGE` |
| `tail_rebound_etf SMH-B21`, 5% fall | 223 (107) | +1.08% | +0.81% | +0.27% [−0.97%, +1.47%] | `NO-EDGE` |

- **Secondaries.** QQQ-A5's unadjusted CI sits wholly below 0, so a week after a QQQ breach ran
  weaker than usual. Its excess is −0.63% [−1.18%, −0.09%]. Holm m = 8 lifts its p to 0.18, so it
  prints `NO-EDGE`.
  SMH-A63 is `UNDERPOWERED`: 7 clusters, the largest holding 37% of entries. Every other secondary
  is `NO-EDGE`.
- **The answer matches SPY's.** Breach arms lean slightly negative and fall arms slightly positive,
  the same signs as `tail_rebound`. No interval excludes 0.
- **A choice that is not one.** The ETFs were picked after SPY's null, and QQQ's falls mostly share
  SPY's dates. The registration discloses this; a null leaves nothing to discount.

**Printed only, never graded.**

| Cut | What it showed at h = 21 |
|---|---|
| `VS-SPY`, the ETF's return minus SPY's on the same dates | All four CIs span 0; QQQ-A21 −0.30%, the rest within ±0.22% |
| VXN-scaled excess | All four point estimates slightly negative, every CI spans 0 |
| VIX and RV20 as the vol source | Every CI spans 0 for both ETFs |
| 7.5% and 10% falls | Every CI spans 0; the rarer falls do not change the answer |
| k = 1.5 and 2.5, next-open, hit rate, every trigger | Every CI spans 0 |
| SMH from its 2011 relaunch | A21 −0.32%, B21 +0.30%; both CIs span 0 |
| Decades and 2024+ | QQQ-A21 in 2020–2026 is −2.60% [−4.66%, −0.28%]; every other span's CI spans 0 |

- The QQQ-A21 2020–2026 cut is post-hoc, 21 clusters, inside a pooled `NO-EDGE`. It is not a
  finding.
- SMH before 2012 has no dividends in yfinance, which biases its excess down by under 0.2%. The
  relaunch subset agrees with the full history.

**In production.** Nothing changes. Forward entries start after 2026-11-15; all four forward reads
print `STILL-OPEN`. Forward runs refresh the cache with this module's `--refresh` and SPY's with
`tail_breach_intraday -- --refresh`.

**Next.** [`next-steps.md`](../next-steps.md) gains a forward-read line beside `tail_rebound`'s. The
tail-rebound question is closed on SPY, QQQ and SMH for the sample.

---

## 2026-11-15 — tail_rebound: no rebound edge after SPY tail falls, 1993 on

**`tail_rebound` prints `NO-EDGE` on both co-primaries and all four secondaries.** After the first
intraday 2σ breach of an episode, or the first session of a completed 5% fall, SPY's total return
over the following one, four or twelve weeks did not differ detectably from its return over any
span of the same length. Nothing ships.

_Report: `backtests/study_output/tail_rebound-latest.txt` · record:
[`tail_rebound.md`](../study-results/f1_selection/regime/tail_rebound.md) · unversioned yfinance OHLC,
1993-01-29 to 2026-11-13, 8,507 sessions · code d273f1a (tree dirty: the study itself) · run
2026-11-15 20:02 · registered and accepted by default 2026-11-15 after a fresh second reader · not
yet graded by `study_review`._

The question came from the operator after
[`tail_breach_intraday`](#2026-11-14--tail_breach_intraday-intraday-breaches-not-forecastable-5-falls-too-rare):
once such a fall has happened, does SPY rebound? The excess is the mean log return after each
episode's first trigger, entered at its close, minus the mean over every eligible session. Its CI
resamples clusters of entries whose windows overlap.

| Arm | Entries (clusters) | After the event | Unconditional | Excess [95% CI] | Verdict |
|---|---|---|---|---|---|
| `A21`, breach, 21 sessions | 151 (110) | +0.45% | +0.85% | −0.40% [−1.47%, +0.64%] | `NO-EDGE` |
| `B21`, 5% fall, 21 sessions | 107 (68) | +1.29% | +0.85% | +0.44% [−0.98%, +1.75%] | `NO-EDGE` |
| `A5` | 152 (152) | +0.05% | +0.20% | −0.15% [−0.59%, +0.27%] | `NO-EDGE` |
| `A63` | 151 (51) | +2.75% | +2.57% | +0.18% [−1.50%, +1.93%] | `NO-EDGE` |
| `B5` | 107 (107) | +0.63% | +0.20% | +0.43% [−0.21%, +1.05%] | `NO-EDGE` |
| `B63` | 107 (30) | +4.08% | +2.57% | +1.51% [−1.12%, +4.25%] | `NO-EDGE` |

- Every arm cleared its floor by a wide margin, so these are real answers on 34 years.
- `NO-EDGE` bounds the excess to its interval. After a 5% fall, a month's excess above about 1.75
  percentage points is ruled out; a smaller one is not.
- After a breach the point estimates are slightly negative; after a 5% fall they are positive and
  grow with h. Neither direction is detectable.
- The unconditional mean was held fixed in the bootstrap, as registered. Its own sampling error,
  printed in the report, would only widen every interval, so no verdict could move.

**Printed only, never graded.**

| Cut | What it showed |
|---|---|
| VIX-scaled excess | Every CI spans 0, with point estimates near zero or negative. Per unit of implied risk there is no excess |
| MAE and MFE after a 5% fall | Both larger: at 21 sessions the worst point averages 2.4 points deeper, the best 1.8 points higher. A wider range, not a direction |
| MAE after a breach | 1.4 points deeper at 21 sessions; the best point not detectably higher |
| Next-open entry, hit rate, every-trigger entry, k = 1.5 and 2.5 | Every CI spans 0 |
| Decades | B21 and B63 CIs sit above 0 in 1993–1999 and the 2010s, below their point in the 2000s. Printed only; the pooled verdict stands |
| 2024+ | 12 breach and 3 fall entries; below any floor |

- The decade split is the one place a rebound shows. It is a post-hoc cut of a pooled `NO-EDGE`,
  and the 2000s bear market pulls the other way, so it is not a finding.

**In production.** Nothing changes. Forward entries start after 2026-11-15 and need 10 clusters
per arm; both forward reads print `STILL-OPEN`. Forward runs must refresh the cache with
`tail_breach_intraday -- --refresh` first.

**Next.** `study_review tail_rebound --skip-run` when grading is wanted. An option study on the
wider post-fall range would be a new registration; none is queued.

---

## 2026-11-14 — tail_breach_intraday: intraday breaches not forecastable, 5% falls too rare

**`tail_breach_intraday` prints `NO-FORECAST` on `PA` and `UNDERPOWERED` on `PB`.** Event A is a
session on which SPY's intraday low fell more than twice the prior close's VIX-implied move. Event B
is SPY's low reaching 5% below a close within the next five sessions. The four `tail_breach` VIX
readings did not beat the base rate for A, with its power gate met. B had only 3 independent
episodes in the test window against a floor of 10, so no verdict is read. Nothing ships.

_Report: `backtests/study_output/tail_breach_intraday-latest.txt` · record:
[`tail_breach_intraday.md`](../study-results/f1_selection/regime/tail_breach_intraday.md) · unversioned
yfinance OHLC to 2026-11-13 · code 1b22bc2 (tree dirty: the study itself) · run 2026-11-14 23:52 ·
registered and accepted by default 2026-11-14 after a fresh second reader · not yet graded by
`study_review`._

**Part 1, how often.** Event A, the intraday 2σ breach, per year:

| Year | Sessions | Breaches | Rate [Wilson 95%] | Episodes |
|---|---|---|---|---|
| 2024 | 252 | 7 | 2.78% [1.35%, 5.62%] | 5 |
| 2025 | 250 | 6 | 2.40% [1.10%, 5.14%] | 4 |
| 2026 YTD | 219 | 5 | 2.28% [0.98%, 5.23%] | 4 |
| 2024–26 | 721 | 18 | 2.50% [1.58%, 3.91%] | 13 |
| 2006–2023 | 4,394 | 131 | 2.98% [2.52%, 3.53%] | 85 |

- The rate is steady, and slightly lower recently than in training. The 18 matches the plan-time
  count, and the raw low gives the same count in every test year.
- A low that dips 2σ is about half as common as a driftless random path predicts. The normal
  reference for a low is 4.55%; for a close it is 2.28%.

Event B, a 5% fall within five sessions, counted by the window's first session:

| Year | Windows | Rate | Episodes |
|---|---|---|---|
| 2024 | 4 of 252 | 1.59% | 1 |
| 2025 | 10 of 250 | 4.00% | 2 |
| 2026 YTD | 0 of 215 | 0.00% | 0 |
| 2006–2023 | 292 of 4,394 | 6.65% | 61 |

- Five-percent falls cluster into very few episodes: one in 2024, two in 2025, none so far in 2026.
- The recent years ran far below the training rate, and below the normal reference at VIX's level.
- A 5% intraday fall on a single session happened twice, in one 2025 episode.
- The upside and either-direction versions are printed only. Either direction gave 26 windows in
  the test years, in 7 episodes.

**Part 2, can it be forecast.** Coefficients frozen on 2006–2023, scored on 2024 onward:

| Object | Brier skill [95% CI] | AUC | Verdict |
|---|---|---|---|
| `PA`, four predictors, A in five sessions | +0.024 [−0.075, +0.114] | 0.595 | `NO-FORECAST` |
| `SA1`–`SA4`, one predictor each | every CI spans 0 | 0.52–0.61 | `NO-FORECAST` |
| `NA1`, A on the next session | +0.007 [−0.017, +0.028] | 0.644 | `NO-FORECAST` |
| `PB`, four predictors, B | +0.044 [−0.059, +0.226] | 0.891 | `UNDERPOWERED` |
| `SB1`–`SB4`, one predictor each | every CI spans 0 | 0.79–0.93 | `UNDERPOWERED` |

- A cleared both power gates (13 test episodes), so its answer is a real no on this window. The term
  structure, VIX/VIX3M, carries the largest coefficient again, as in `tail_breach`.
- B's high AUC rests on 3 episodes. Its ranking may be real, but the interval cannot say, and the
  registration fixed that before the run.
- B's test base rate (1.95%) is a third of training (6.65%). A forecast calibrated on 2006–2023 is
  therefore too high in a calm window.
- The printed-only upside and either-direction refits show CIs above zero on 7 episodes each. They
  are below every floor and never graded; they are a lead for the forward read, not a finding.

**In production.** Nothing changes. Forward origins start after 2026-11-14 and need 10 episodes of
each event; both forward reads print `STILL-OPEN`. For B that is likely several years away.

**Next.** `study_review tail_breach_intraday --skip-run` when grading is wanted.

---

## 2026-11-14 — tail_breach: tail breaches run at a steady rate, and vol state does not forecast them

**`tail_breach` prints `UNDERPOWERED` on every graded object.** A tail breach is a session on which
SPY fell more than twice the one-day move the prior close's VIX implied. Breaches ran at about the
same rate in each recent year as over the training years. A model of four VIX readings, fitted on 2006–2023,
scored a positive Brier skill on 2024 onward, but its interval spans zero. The test window holds 9
independent breach episodes, one short of the registered floor of 10, so no verdict is read. Nothing
ships.

_Report: `backtests/study_output/tail_breach-latest.txt` · record:
[`tail_breach.md`](../study-results/f1_selection/regime/tail_breach.md) · unversioned yfinance closes
to 2026-11-13 · code 1f89e6f (tree dirty: the study itself) · run 2026-11-14 13:27 · registered and
accepted by default 2026-11-14 after a fresh second reader · not yet graded by `study_review`._

**Part 1, how often.** Down breaches at twice the implied move, per year:

| Year | Sessions | Breaches | Rate [Wilson 95%] | Normal law | Episodes |
|---|---|---|---|---|---|
| 2024 | 252 | 4 | 1.59% [0.62%, 4.01%] | 2.28% | 4 |
| 2025 | 250 | 4 | 1.60% [0.62%, 4.04%] | 2.28% | 2 |
| 2026 YTD | 219 | 3 | 1.37% [0.47%, 3.95%] | 2.28% | 3 |
| 2024–26 | 721 | 11 | 1.53% [0.85%, 2.71%] | 2.28% | 9 |
| 2006–2023 | 4,394 | 70 | 1.59% [1.26%, 2.01%] | 2.28% | 56 |

- The rate is steady. No year differs from the others or from 2006–2023.
- VIX overstates the ordinary down day but understates the extreme one. At 1.5 times the implied
  move, breaches run below the normal law; at 2.5 times, above it.

| Threshold, 2024–26 | Breaches | Rate | Normal law |
|---|---|---|---|
| 1.5× implied move | 24 | 3.33% | 6.68% |
| 2.5× implied move | 6 | 0.83% | 0.62% |
| Upside, 2× | 3 | 0.42% | 2.28% |

- Breaches cluster mildly: a breach follows another within five sessions more often than
  independence implies, in the recent years and in training alike.

| Clustering | Near another breach | Independence implies |
|---|---|---|
| 2024–26 | 2 of 11 (18%) | 7% |
| 2006–2023 | 14 of 70 (20%) | 8% |
- Large upside surprises are rarer than large downside ones, as in 2006–2023.

**Part 2, can it be forecast.** Each object forecasts a breach in the next five sessions, scored on
2024 onward with coefficients frozen on 2006–2023:

| Object | Brier skill [95% CI] | AUC | Verdict |
|---|---|---|---|
| `P`, four predictors | +0.028 [−0.066, +0.116] | 0.593 | `UNDERPOWERED` |
| `S1`, VIX level | +0.006 [−0.005, +0.026] | 0.541 | `UNDERPOWERED` |
| `S2`, VIX percentile | +0.010 [−0.058, +0.049] | 0.619 | `UNDERPOWERED` |
| `S3`, VIX/VIX3M | +0.030 [−0.032, +0.117] | 0.551 | `UNDERPOWERED` |
| `S4`, realized vol / VIX | −0.000 [−0.000, +0.000] | 0.413 | `UNDERPOWERED` |
| `N1`, next session only | +0.008 [−0.018, +0.031] | 0.603 | `UNDERPOWERED` |

- The gate that failed is the episode count (`GN`: 9, floor 10). Every other gate passed, including
  the lookahead check.
- Even read past the gate, no interval clears zero. The widest point estimate, VIX/VIX3M, comes from
  the term structure inverting before a fall; in training it carried the largest coefficient.
- The test base rate matched training, so a calibration shift does not explain the result.
- Per-year skill swings sign: negative in 2024 and 2026, positive in 2025, each with an interval
  spanning zero.

**In production.** Nothing changes. Forward origins start after 2026-11-14 and need 10 episodes,
which the normal-law prior puts about two years away; the forward read prints `STILL-OPEN`.

**Next.** `study_review tail_breach --skip-run` when grading is wanted. A re-run when 2026 adds
breaches would only redraw the same test window; the registered answer arrives through the forward
read.

---

## 2026-11-13 — selloff_put_diagonal: a sell-off entry pays, but no more than calm weeks

**`selloff_put_diagonal` prints `NO-EDGE (PROVISIONAL)`.** A SPY call diagonal opened after a
sell-off made money on all nine triggers taken together. The same diagonal opened in calm weeks
did nearly as well, so the sell-off timing is not shown to help. The near put added nothing.
Nothing ships.

_Report: `backtests/study_output/selloff_put_diagonal-latest.txt` · record:
[`selloff_put_diagonal.md`](../study-results/f1_selection/regime/selloff_put_diagonal.md) · era v4,
in-sample window before the seal · code 102d6fb · run 2026-11-13 14:40 ·
graded by `study_review` 2026-11-16, verdict agrees._

**In production.** Nothing changes. The forward read prints `STILL-OPEN`. It has no forward
trigger yet and needs three closed ones.

| Primary object | Read | Token |
|---|---|---|
| `ARM K` vs zero, sell-off entry | 9 trades, mean R +0.188 [+0.069, +0.294] | `PAYS` |
| `ARM K` vs `ARM C`, calm-week entry | +0.188 vs +0.069, gain +0.119 [−0.004, +0.232] | `NULL` |
| Put contribution, `ARM K` minus `ARM K-diag` | −0.053 [−0.197, +0.130] | `NULL` |

- **The study token is `NO-EDGE` because the edge it asks about is the timing.** `ARM K` pays,
  but its gain over calm weeks misses C1 by a hair. Nine trades is a small sample.
- **The put mostly loses.** On its own it lost on seven of nine triggers. One trigger
  (2025-03-04) carries its whole mean.
- **The diagonal alone also pays.** `ARM K-diag` is printed as a check and is not graded.
- **Overfitting is low.** PBO across the four built cells is 0.06.

**Secondary grades** are Holm-corrected and can never promote a cell. That needs a forward read
and a new registration.

| Secondary | Token | Adjusted p |
|---|---|---|
| Horizon 6 cycles vs zero | `PAYS` | 0.001 |
| Horizon 6 cycles vs its own calm weeks | `SELLOFF-ENTRY-HELPS` | 0.003 |
| `ARM K-diag` vs zero | `PAYS` | 0.024 |
| `ARM K` vs SPY shares, same horizon | `WRAP-BEATS-SHARES` | 0.012 |

- **Horizon 6 cycles is the one `CANDIDATE`.** It is the only cell where the sell-off entry beats
  calm weeks after correction.
- **Six cells are `NOT BUILT`.** They are the put diagonal, horizon 1, strike ×0.95, the −8%
  trigger, the day-D close fill and the bear put spread. They wait on 157 every-cell contracts.

**The fetch.** It took 163 primary contracts on 2026-11-13 in eight rounds, until nothing
awaited. The cache was pushed once afterwards.

**Next.** The every-cell fetch for the six unbuilt cells is optional. The daily loop is next.

---

## 2026-11-11 — mechanical_baseline: the weekly SPY call spread does not replace the picks

**`mechanical_baseline` prints `NO-REPLACEMENT`.** A weekly SPY ATM/+5% call spread is not shown
to make money net of commission. It trails SPY shares on monthly alpha, and it does not beat the
v4 book. Nothing ships, and the analysis is not retired on this evidence.

_Report: `backtests/study_output/mechanical_baseline-latest.txt` · record:
[`mechanical_baseline.md`](../study-results/f1_selection/benchmark/mechanical_baseline.md) · era v4,
bare exports of 2026-10-26 · code 5ac1a8e · run 2026-11-11 14:36 ·
graded by `study_review` 2026-11-16, verdict agrees._

**In production.** Nothing changes. The study is not a
[`programme_gate`](../pre-registrations/f4_deployment/programme_gate.md) input, and the gate still
reads `WAIT`. The forward read sits behind the holdout seal and prints `STILL-OPEN`.

| Arm | Read | Verdict |
|---|---|---|
| `ARM X` vs zero, weekly SPY 65 DTE | 140 trades, mean R +0.062 [−0.054, +0.180] | `NULL` |
| `ARM H`, monthly Jensen alpha vs SPY | 33 months, −0.038 a month [−0.063, −0.018], beta 3.4 | `NEGATIVE-ALPHA` |
| `ARM BK` v4, daily SPY 65 vs the book | 230 pairs, gain +0.035 [−0.069, +0.138] | `NULL` |
| `ARM BK` v3, replication | 87 pairs, gain −0.375 [−0.551, −0.208] | `TRAILS-BOOK` |
| `ARM RND`, vs a random ticker | — | `NOT BUILT` |

- **`ARM X` fails C1 only.** Its interval crosses zero. Leave-one-out, both stress cuts and
  window B (+0.040, n 97) keep the same sign.
- **`ARM H` says the spread is levered SPY that costs money.** Its beta is 3.4, and it gives up
  3.8% a month against SPY held at that beta.
- **`ARM RND` cannot build.** It reads `mechanical_benchmark`'s floors 3 and 4b, and floor 3 is
  out of reach
  ([addendum](25-one-clock-book-regime-and-hedge-forecasts.md#addendum-2026-11-10-the-scrapes-landed-and-unblocked-nothing-that-grades)).
- **The overfitting check (C5, PBO across the twelve cells) is not read.** Three cells wait on 5
  trades whose 7 contracts did not fetch in two rounds.
- **One parameter cell clears zero, and it carries no verdict.** Daily SPY 65 DTE has an
  interval above zero on 675 trades. Its window B is near zero, and it is one cell of twelve.
- **The account layer is printed, not graded.** The 0.25 per-position cap refuses all 140 weekly
  trades. The $500 narrow-to-fit sizing (S-500-F3) takes 67 and nets +$1,536.
  Its worst MTM drawdown is −$2,917.

**The fetch.** The 31 primary contracts came in on 2026-11-10. The every-cell fetch on 2026-11-11
took 1,195 of 1,202 in eleven rounds, then stopped with 7 left and no progress. The cache was
pushed after each fetch.

**Next.** `selloff_put_diagonal`'s 177-contract leg fetch, then the daily loop.

---

## 2026-11-06 — the operator views flow inside baseline_read's forward window

The dashboard's ETF put/call page now shows BaselineDaily flow and ETF prices from
2026-09-23 on. The operator chose this to see current flow.

**What stays the same.** `baseline_read`'s forward read has fixed cells and thresholds,
so its computation does not change. The page reads no play outcome, so the seal on
book rows in `lib/era.py` is unchanged.

**What changes.** That forward read is no longer a blind first look. Report it with
this note. A new flow rule designed after today cannot use these viewed dates as
out-of-sample evidence.

---

## 2026-11-06 — long straddles and backspreads after a vol expansion: untested, one SPY study proposed

**No repo result and no source found in this search shows that a long straddle or ratio backspread pays after volatility has started expanding.** Nothing ships. The repo's straddle verdicts are `NULL` or closed, but none of them conditions on an expanding-vol state, so none settles the question. The proposed test is one SPY study of `E-VOL` onsets, and it awaits the operator ([`next-steps.md`](../next-steps.md#waiting-on-the-operator), item 18). Nothing is registered or built.

_Sources: the repo files cited per row · literature seen in the search of 2026-11-06 · model illustration and descriptive count described under each table. No option price from the proposed window was read._

**In production.** Nothing changes. The analysis prompt already recommends straddles and backspreads for its gamma-expansion playbook (`config/prompts/analysis-framework.md:186,227`). The repo holds no evidence for that advice.

### What the repo measured

| Object | Era, instrument | Entry trigger | Verbatim verdict | Source |
|---|---|---|---|---|
| [`structure_sweep` ARM D](../arm-index.md#structure_sweep) | v4, flow-picked single names | the play's own signal date | `ARM D long straddle S1 n= 97/53d dR -0.015 [-0.182, +0.155] Holm p 1.000 S2 n=221 -> NULL` | `research/study-results/f3_structure/structure_sweep.md:22` |
| [`earnings_vol` ARM S](../arm-index.md#earnings_vol) | v4, 25 mega-caps, 11 seasons | close of E−5, exit close of E | `ARM S (mid, exit E, in-sample): n 271 mean +0.019 CI95 [-0.085, +0.123]`; `earnings_vol ARM S NULL` | `research/study-results/f3_structure/earnings_vol.md:18,20` |
| [`index_vrp`](../arm-index.md#index_vrp) short straddle | v4, SPY monthly cycles from 2022-03 | nearest-30-DTE monthly, held to expiry | `SPY \| +0.0019 \| [−0.0057, +0.0086] \| +1.15 [−0.85, +2.69] \| NO-PREMIUM` | `research/current.md:2300` |
| `vol_sleeve` straddle | v3, 101 tickers, real-priced | the engine's signal dates | `straddle 758 +0.106 [+0.039, +0.172]`, then `ex_BOTH windows n=364 E +0.029 CI [-0.044, +0.101] <- dead` | `research/archive/12-wrappers-and-vol-sleeve.md:204,216` |

None of the four triggers is a volatility state. Four points follow.

- **ARM D measures a swap.** Its `dR` is the difference against the vertical it replaced on the same row, so a value near zero says the wrapper did not matter on flow dates.
- **The high-VIX cut points against entering after a spike, weakly.** SPY's high-VIX tercile paid sellers +3.41 points over 14 cycles, a descriptive cut (`research/current.md:2303-2305`). A premium for sellers is a cost for buyers.
- **`vol_sleeve` paid only in two volatility windows.** The record calls that a "textbook window artifact" (`research/archive/12-wrappers-and-vol-sleeve.md:222-223`) and closed the line (`:323-327`).
- **Ratio spreads have never been tested.** Searches of `research/`, `scripts/`, `docs/`, `config/`, `lib/` and `tests/` found only an out-of-scope line (`research/pre-registrations/f5_hedging/hedge_structure.md:30-33`), pricer unit tests (`tests/test_backtest.py:1379-1431`) and journal handling (`scripts/journal/s02_reconcile.py:469-475`).

### What the literature says

Published index evidence says long volatility loses on average. A study conditioning straddle returns on a just-occurred expansion day was not found in this search. Most sources were seen as abstracts or summaries only.

- **Verified at abstract level.** Coval and Shumway 2001: zero-beta ATM S&P straddles lose about 3% per week (sample period not confirmed). Goyal and Saretto 2009: stocks with realized above implied vol outperform in a straddle sort (qualitative; the 4.1% monthly net figure is secondary and unverified). Muravyev and Pearson 2020: timed executions pay under 40% of conventional spreads.
- **Search summary or secondary, magnitudes unverified.** Bakshi and Kapadia 2003 (delta-hedged index option gains are negative on average). Moreira and Muir 2017 (lagged vol relates to current vol). Johnson 2015 via CXO (VIX term slope and next-day straddle returns; sign not known). Dubinsky et al. 2019 (conference slides not opened).
- **Full text, limited.** Corsi 2009 HAR forecasts the level of realized vol, in-sample; the asset mapping is unconfirmed.
- **Not a test.** Fidelity's description of a 1x2 (max loss at the long strike, net positive vega, net negative theta) is retail education.

Not found in this search: a peer-reviewed or index-provider test of backspreads, a head-to-head against straddles, an exit study, and a figure for wing vol against ATM vol in a sell-off. The only backspread return argument is indirect and is inference: a net long-vega position pays the variance premium unless realized vol beats what was priced.

Coval and Shumway report a large weekly loss, while `index_vrp` finds no detectable premium. Samples, holds and instruments differ, and the two are not reconciled here. The repo figure stands for this repo's window, and a negative mean is the prior.

### Structure by view

**Model illustration only, not evidence of returns.** Black-Scholes, flat 25% vol, no skew, 4% rate, no dividends. The repo prices its backtests from real quotes only. All three structures are long volatility at 30 DTE near entry, and gamma per vega is the same for all of them at one spot and expiry. A pure volatility view therefore gives no reason to prefer a backspread. Choose by direction first.

The 1x2 call is short one 100 call and long two 105 calls. The 1x2 put is short one 100 put and long two 95 puts. The table gives the spot at or beyond which gamma and vega both turn negative, so the position is short volatility there. The straddle is long gamma and vega everywhere.

| Spot where vega and gamma turn negative | 7 DTE | 14 DTE | 30 DTE | 60 DTE |
|---|---|---|---|---|
| Call 1x2 | ≤ 100.5 | ≤ 98.5 | ≤ 94.5 | ≤ 87.5 |
| Put 1x2 | ≥ 99 | ≥ 100.5 | ≥ 104 | ≥ 111 |

At 7 DTE with spot at the short strike, both backspreads are short volatility. Fidelity's "net positive vega" holds near and beyond the long strike and at longer tenors.

| At entry, 30 DTE, spot 100 | Net value | Max loss | Vega | Vega per unit of max loss |
|---|---|---|---|---|
| Straddle | 5.71 debit | 5.71 | 0.228 | 0.040 |
| Call 1x2 | 0.69 credit | 4.31 | 0.077 | 0.018 |
| Put 1x2 | 0.90 credit | 4.10 | 0.052 | 0.013 |

A straddle carries two to three times the vega per unit of max loss. "Cheap" describes the backspread's entry cash, not its risk. The net sign also moves with the vol level and skew, so real quotes decide it trade by trade.

Inference from the model, five-session P&L as a share of max loss, entered at 35% vol and 30 DTE:

| View | Structure | Why, in the model | What hurts it |
|---|---|---|---|
| Vol rises, direction unknown | Long straddle | Most vega and gamma per max loss; pays on both sides | Spot flat with vol falling (−0.32 of max loss) |
| Vol rises as spot keeps falling | Put 1x2, 30 DTE or longer | Vega grows as spot nears the long strike (+0.31 on a −6% move with vol +8) | Stalling at the long strike near expiry; it buys the rich wing |
| Spot rallies hard through the long strike | Call 1x2, 30 DTE or longer | Largest payoff in that cell (+0.38) | A falling market moves it toward its short-vol zone, so it is a rebound trade |

### How to identify an expansion day

An expansion day cannot be known before it ends on this repo's data. The usable label is causal at the close, with the fill on the next close. It is a state label, not a forecast.

- **The label.** `lib/mech_regime.py:11-13` defines `E-VOL` as "VIX >= 30 OR 5-day VIX change >= +25%" from closes on or before D (`:5-6`). The repo already uses it and its thresholds are frozen.
- **After-the-fact definitions** (range over ATR, move larger than implied) use the day's own data and can only grade a trade.
- **Pre-open forecasts** (VIX/VIX3M, term slope) have only blog assertions and one unverified summary behind them. HAR's high R² is for the level of realized vol, in-sample.
- **Compression signals** (NR4, NR7, squeeze) have practitioner sources only.
- **Same-session work is out.** The option cache holds one row per contract per day and the frozen harness cannot test intraday stops (`research/deployment-evidence.md:820`).

### Descriptive count, 1993-2022

**Unregistered, not option P&L; VIX stands in for SPY implied vol.** The window ends before the option cache starts, so it touches none of the proposed test's option data.

_Method. Window 1993-02-08 to 2022-02-28. Input table `backtests/mech_regime/spy_base_rate_daily.csv`. An onset is an `E-VOL` close with no `E-VOL` in the prior five sessions. Moves are measured from the D+1 close over h sessions. Implied move = 0.8 × VIX × √(h/252). CIs are bootstrapped. The grid is every non-`E-VOL` day at the same spacing._

| Object | Horizon | n | Mean abs SPY move ÷ implied | CI95 | Median VIX change | CI95 | VIX fell |
|---|---|---|---|---|---|---|---|
| `E-VOL` onset | 5 sessions | 140 | 0.745 | [0.660, 0.837] | −7.0% | [−8.8, −4.8] | 72% |
| Non-`E-VOL` grid | 5 sessions | 1,285 | 0.746 | [0.715, 0.779] | −0.1% | [−0.8, +0.6] | 51% |
| `E-VOL` onset | 10 sessions | 140 | 0.787 | [0.691, 0.882] | −8.5% | [−12.5, −4.2] | 74% |
| Non-`E-VOL` grid | 10 sessions | 643 | 0.738 | [0.693, 0.783] | −0.2% | [−1.3, +1.1] | 51% |

After onsets SPY moved no more relative to implied than on other days, while VIX usually fell. A buyer at D+1 would see no extra gamma and would usually lose vega. The ten-session ratio is slightly higher with overlapping intervals, so the design also prints a ten-session hold. Inference: the expectation for the straddle arm is `NULL` or `CONTRARY`.

**Disclosure for any later registration.** While counting onsets, the SPY and VIX moves after 23 onsets from 2023-06 to 2026-09-22 were also printed, inside the proposed window. VIX fell in 15 of the 23. No option price was read and no design choice used those moves. A later registration lists this under plan-time observations.

**Next.** [`next-steps.md`](../next-steps.md#waiting-on-the-operator) item 18 files the proposal, including the exit-profile trap, the bounds-helper asymmetry and the coverage census. It is a decision for the operator, not a registered study.

---

## 2026-10-29 (later) — profit factor review: shipped rules carry the edge, nothing new ships

**The book's profit factor improves only through rules that already ship:
tier A/B and the deploy card's $500 skip rule.** No new lever, exit or market
label holds on both eras. Everything is in-sample; v3 and v4 share dates.

_Era v4, exports of 2026-10-26 01:06, seal withheld; v3 a second sample,
never pooled. Per trade is net of costs; [`account_sim`](../arm-index.md#account_sim)
is gross, at $25k. The seven working notes, the synthesis report and every
script are archived outside the repo at
`~/claude_playground/options-trading-research-archive/2026-10-29-profit-factor-review/`._

**In production.** Nothing changes. The research headline grades the F1 floor
while the deploy card trades [F2](../glossary.md#f1-vs-f2)
([sizing](../../docs/deployment-rules.md#s2-sizing)).

### One export, four profit factors

The v4 figures are nested cuts of one export; a [PF](../glossary.md#pf) without
its population can be off by 0.45.

| Population | Rows | Dates | Net $ | PF [[CI](../glossary.md#ci)] | Basis |
|---|---|---|---|---|---|
| v4 raw BacktestResults | 1,053 | 274 | — | — | — |
| v4 pre-seal results, pending open rows kept | 971 | 256 | −23,612 | 0.94 | net |
| v4, 57 pending open rows dropped | 914 | 251 | −18,912 | 0.95 [0.80, 1.13] | net |
| v4, plus 892 tweak proxy rows (the study book) | 1,806 | 279 | −152,977 | 0.82 [0.72, 0.94] | net |
| v4 [PRIMARY](../glossary.md#primary-dense-episodes-vs-secondary-full-book) walk: tier A/B, top-3/day, $500 stop, F1 | 308 | 164 | +16,465 | 1.27 [0.92, 1.73] | gross |
| v3 real, plus 389 tweak rows | 795 | — | +12,329 | 1.04 [0.86, 1.26] | net = gross |

The tweak rows alone run at PF 0.71 and carry 88% of the v4 loss. Costs are
$14.5k of it, at commission-only.

### Per trade, only tier A/B replicates

Levers stacked in order, net. Dropping bears adds zero after tier A/B, since
no bear row is tier A/B. ΔPF rows carry [paired CIs](../glossary.md#paired-ci).

| Step | v4 real + tweak | v4 real only | v3 real + tweak | v3 real only |
|---|---|---|---|---|
| Baseline | 0.82 [0.72, 0.94], n 1,806 | 0.95 [0.80, 1.13], n 914 | 1.04 [0.86, 1.26], n 795 | 1.12 [0.87, 1.44], n 406 |
| + tier A/B (shipped) | 1.21 [0.99, 1.48], n 699 | 1.30 [0.98, 1.77], n 347 | 2.06 [1.50, 2.82], n 294 | 2.24 [1.53, 3.32], n 154 |
| ΔPF of tier A/B | +0.38 [+0.19, +0.61] | +0.35 [+0.07, +0.76] | +1.03 [+0.52, +1.73] | +1.12 [+0.53, +2.06] |
| + fits $1,000 (new) | 1.59 [1.27, 1.98], n 513 | 1.41 [1.03, 1.94], n 254 | 2.01 [1.44, 2.81], n 243 | 2.27 [1.52, 3.49], n 129 |
| ΔPF of fits $1,000 | +0.38 [+0.16, +0.64] | +0.11 [−0.19, +0.45] | −0.06 [−0.33, +0.27] | +0.03 [−0.34, +0.56] |
| ΔPF of profit target 0.70 (new), added last | +0.05 [−0.07, +0.19] | +0.11 [−0.08, +0.32] | +0.07 [−0.16, +0.33] | −0.01 [−0.35, +0.56] |

- **Tier A/B is a finding on v3, not on v4**, where its CI touches 1 and its
  second half is 0.90. The v4 A/B edge is mostly beta to a rising tape
  ([2026-10-12](24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-12--exploratory-read-v4-is-a-bull-tape-and-the-vetoes-are-its-only-ladder-edge)).
- **"Fits $1,000" works on one tape.** On v4 the $1,000 line acts as an early
  stop on over-budget rows. On v3 the same rows are profitable, PF 2.36 on 51.
- **The $500 version (F2) refuses 477 of 699 v4 A/B rows.** Its value is at
  account level.

### At account level, F2 is the only lever that holds on both eras

`account_sim.simulate()`, gross, with 0 G-MTM mismatches.
[maxDD](../glossary.md#maxdd) is realized and
[MTM](../glossary.md#mark-to-market-basis), as a share of $25k.

| Config | v4 PRIMARY n / $ / PF [CI] | v4 realized / MTM maxDD | v3 SECONDARY n / $ / PF [CI] | v3 realized / MTM maxDD |
|---|---|---|---|---|
| Tier A/B, (R, F1), the tracked headline | 308 / +16,465 / 1.27 [0.92, 1.73] | 55.6% / 76.2% | 158 / +12,611 / 1.46 [1.00, 2.18] | 25.1% / 35.2% |
| + fits $1,000 | 287 / +23,390 / 1.51 [1.12, 2.04] | 42.8% / 45.0% | 145 / +14,580 / 1.64 [1.11, 2.40] | 19.8% / 29.3% |
| **+ F2 $500, (R, F2), the deploy card** | **167 / +11,448 / 1.60 [1.12, 2.31]** | **11.5% / 14.6%** | **93 / +10,846 / 2.19 [1.39, 3.60]** | **13.4% / 19.0%** |
| F2 + max-open 6 | 90 / +1,920 / 1.17 [0.73, 1.84] | 8.9% / 10.0% | 49 / +4,769 / 1.96 | 4.9% / 7.8% |
| Fits $1,000 + max-open 6 | 84 / +14,237 / 2.14 [1.24, 3.72] | 12.1% / 15.2% | 62 / +4,411 / 1.44 | 9.1% / 11.8% |

- **F2 keeps PF at 1.5 or more with a CI clear of 1** on both v4 walks and v3
  SECONDARY. It costs $5.0k (30%) on v4 PRIMARY.
- **Caps add nothing once F2 is in.** A 1.5× net cap leaves drawdown the same
  and costs $2.0k. Max-open 6 looks good only after "fits $1,000", an
  in-sample fit to the lever before it.
- **The F2 forward grade is still open**
  ([`refuse_floor_forward`](../arm-index.md#refuse_floor_forward)); its
  in-sample 2026 [meanR](../glossary.md#meanr) was +0.003.

### Drawdown is one high-beta bet; caps act by holding fewer positions

No F1 position is short delta, and the five best days are 90% of the total.
Each arm is compared with dropping as many positions at random. PRIMARY, F1,
gross.

| Arm | n | Total $ | MTM maxDD | Return / maxDD | Random control maxDD |
|---|---|---|---|---|---|
| Baseline | 308 | 16,465 | 76.2% | 0.86 | — |
| Per-ticker cap, one open per ticker | 204 | 7,379 | 66.8% | 0.44 | −$12,947 |
| Refuse underlying 20-day vol > 60% | 228 | 24,446 | 34.9% | 2.80 | −$14,160 |
| Pause while down 10% from a rolling 60-session peak | 206 | 24,380 | 39.5% | 2.47 | −$13,156 |
| Pause while down 10% from the running peak | 78 | 9,821 | 34.9% | 1.13 | −$5,938 |

The per-ticker cap is worse than random, because co-movement is market-wide.
A running-peak pause is absorbing, under water 594 of 724 sessions (the
[trigger-reference lesson](../lessons.md)). The vol filter and the rolling pause
beat random on both walks, but each was the eighteenth or nineteenth
configuration tried. Book-level vol targeting lowered Sharpe, 0.39 against
0.42.

### Delta notional comes down through F2, not a new cap

| Measure | Value | Basis |
|---|---|---|
| Net [delta-notional](../glossary.md#delta-notional) above 1.0× equity | 75% of sessions, median 1.81× | v4 PRIMARY F1, gross MTM |
| Daily P&L per unit of delta-notional × SPY return | 1.46× [1.30, 1.63] | same |
| Kelly leverage μ/σ²; annualised Sharpe | 0.97× current exposure; 0.47 [−0.55, +1.68] | same |
| F1, net cap 2.5 → 1.5 | $15,425 → $15,489 net; MTM maxDD 77.1% → 37.5% | net-cap grid |
| F2, net cap 2.5 / 1.5 / 1.0 | MTM maxDD 14.9% / 14.9% / 15.9% | net-cap grid, gross |
| Live per-ticker 0.25× cap, 23 snapshots | breached on all 23 | journal ratios |

The book runs at about full Kelly on an edge whose CI spans zero, so theory
favours less exposure (Thorp 2006). Under F2 a net cap buys nothing. Live net
averaged 0.96× NetLiq; the live problem is single-name concentration.

### No market label beats chance once direction is known

On the 971-row v4 results book (net), R regressed on the underlying's aligned
move gives R² 0.50. After it, every label family's mean residual is within
±0.04 R.

| Rows by the underlying's move over the hold | PF [CI] | Net $ |
|---|---|---|
| Moved the play's way | 10.03 [7.06, 15.34] | +297k |
| Moved against it | 0.05 | −303k |
| Hit rate: break-even / observed / needed for PF 1.2–1.3 | 53.3% / 52.9% / 58–60% | — |

So a label must forecast the traded underlying's sign over about 24 weekdays
at an [AUC](../glossary.md#auc) above about 0.56. None does.

Nine new lookahead-free SPY/VIX labels, one a monthly re-fitted HMM, were
graded on the 914-row book (net) against a persistence-keeping rotation null.

| Label | v4 rotation p | v3 rotation p |
|---|---|---|
| [`mech_cell`](../glossary.md#mech_cell), existing | 0.47 | 0.25 |
| `mech_vol`, existing part | 0.81 | **0.008** |
| `vrp_sign`, the best new label | 0.098 | 0.37 |
| `hmm2`, 2-state HMM | 0.39 | 0.35 |
| `rv_tercile` | 0.28 | 0.89 |
| `sma200`, `sma50`, `tsmom1m`, `tsmom3m`, `dd52w`, `vxx_mom20` | 0.59–0.98 | ≥ 0.25 |

| Gate (in-sample) | v4 PF [CI], n | v3 PF |
|---|---|---|
| HMM-aligned | 1.23 [0.96, 1.56], 549 | 0.98, second half 0.53 |
| Drop bears, no label | 1.16 [0.91, 1.49], 555 | 1.70 |
| Bull × realized vol low or mid (post hoc) | 1.50 [1.09, 2.06], 327 | 0.89 |
| Bear × `mech_vol` E-VOL | 0.40, 34; halves 0.03 / 0.98 | 0.28, 47 |

Most of the HMM gate is "drop bears", and it reverses on v3. Bear × E-VOL
recurs but removes zero rows once tier A/B is on. The literature agrees: vol
regimes forecast vol and tail size, not index sign.

### The overfitting reads permit almost nothing new

PBO by CSCV ([`pbo_ledger`](../arm-index.md#pbo_ledger)); per trade it ranks 96
configs on PF.

| Read | v4 real + tweak | v4 real only | v3 real + tweak | v3 real only |
|---|---|---|---|---|
| Per-trade PBO | 0.10 | 0.60 | 0.46 | 0.49 |
| In-sample best PF, in → out of sample | 1.66 → 1.52 | 1.73 → 1.31 | 2.53 → 1.79 | 3.30 → 2.24 |

| Other search | PBO |
|---|---|
| Account, 48 configs, total P&L, four walks | 0.19–0.60 |
| Drawdown stabilisers, 19 arms, return / maxDD | 52–73% |
| Market labels, 70 gates | about 0.30 |

The filters probably keep PF above 1, but which stack is best is noise.
Shapley attribution gives tier A/B the largest share in three of four
populations.

### Shipped doctrine against new and in-sample

| Lever | Status | Evidence here |
|---|---|---|
| Tier A/B and bear vetoes ([§1–§3](../../docs/deployment-rules.md#s1)) | shipped | ΔPF CI above 0 everywhere; a finding on v3, not v4 |
| F2, skip if one contract risks more than $500 | shipped on the deploy card; not the research headline | realized maxDD 55.6% → 11.5% v4, 25.1% → 13.4% v3; forward open |
| Fits the $1,000 stop | new, in-sample | +0.38 v4, +0.11 v4 real, −0.06 v3 |
| Max-open, net caps; target 0.70 or 0.75 ([§5](../../docs/deployment-rules.md#s5) ships 0.90) | new | nothing under F2; target CIs span 0 |
| New labels; bear in E-VOL | new | null against rotation; reverse on v3 |

### The four questions

| Question | Answer |
|---|---|
| Can PF and stability improve? | Yes, through tier A/B and F2 (both eras). |
| A better market classifier? | No; keep `mech_cell` for exits (v4 net, v3). |
| Cut delta notional? | Yes in total, via F2 (v4 account, gross); live, enforce the ticker cap. |
| What did the new tests find? | New levers are v4-only or noise; caps add nothing after F2; labels null. |

| Order | Item | Action |
|---|---|---|
| 1 | Grade `account_sim` and the forward record on F2 | register; a measurement change |
| 2 | "Fits the $1,000 stop", against F2 and with the dip-date rule | register, forward only |
| 3 | Live per-ticker 0.25× conformance; a net backstop near 1.5× on dip dates | operator decision |
| 4 | 20-day vol > 60% refusal; rolling 60-session drawdown pause | park |
| 5 | Profit target 0.70 or 0.75; caps under F2; peak pauses; vol targeting | drop |
| 6 | Every new label; bear × E-VOL | drop |

**Next.** [`next-steps.md`](../next-steps.md) gains
[§2.19](../next-steps.md#s2-19) to [§2.22](../next-steps.md#s2-22); the queued
forward reads (`dip_buy`, `mechanical_baseline`, `exit_mark_clock`,
`index_bear_hedge`) keep their places. Candidates and dropped levers are in
[deployment-evidence](../deployment-evidence.md#sizing-and-drawdown-candidates--open-2026-10-06).

---

## 2026-10-29 — bear put spreads carry the v4 book's loss, and they lose on direction

**Bear put spreads are almost the whole loss of the v4 book.** They lost
−$150,094 on 676 rows. Every other structure together nets −$2,886. The cause is
direction: the stock rose after most entries, and the spread needed a fall of
about 4% to break even. This is a descriptive split of the
[`bear_arm`](../arm-index.md#bear_arm) book. It runs no test and moves no verdict.
It adds the mechanism to a settled lesson: bear debit has no standalone
selection edge ([lessons.md](../lessons.md)).

_Era v4, exports of 2026-10-26. The bear-put rows are 354 real and 322
tweak. Report: `backtests/study_output/bear_arm-latest.txt`. Stock moves are
close to close from `backtests/underlying_ohlc_cache/`. The split script was
scratch work and was not kept._

**In production.** Nothing changes. The ladder already puts every bear row in
tier C or VETO, so none is deployed
([tier ladder](../glossary.md#tier-ladder-abcveto)).

**Evidence.** The rows split cleanly on what the stock did between entry and
the end of the path window.

| Stock move, entry to path end | Rows | Mean [R](../glossary.md#r) | Win | Net $ |
|---|---|---|---|---|
| Fell more than 5% | 151 | +0.38 | 66% | +64,912 |
| Fell 2–5% | 46 | +0.22 | 54% | +10,479 |
| Fell 0–2% | 70 | −0.16 | 36% | −13,350 |
| Rose 0–2% | 73 | −0.24 | 22% | −24,223 |
| Rose 2–5% | 87 | −0.26 | 28% | −27,386 |
| Rose more than 5% | 239 | −0.57 | 9% | −157,557 |

Ten rows have no stock bars. The stock rose after 59% of entries, with a
median move of +1.8%.

Three things made the direction bet hard to win.

- **The break-even was far away.** The median debit was 0.34 of the width.
  The long strike sat 1.4% below spot, so the median break-even was 3.8% below
  spot. A small fall in the right direction still lost money.
- **Entries came after a fall.** On dates the mechanical label called BEAR,
  the median stock rose 5.4% afterwards. That matches the
  [2026-10-23 finding](25-one-clock-book-regime-and-hedge-forecasts.md#2026-10-23--heavy-hedging-in-the-flow-does-not-forecast-spy-it-arrives-after-the-fall-has-begun)
  that heavy hedging arrives after the fall has begun.
- **The losses came from index ETFs in an uptrend.** IWM and SPY lead the
  table below. The top ten tickers carry 67% of the loss.

| Ticker | Rows | Net $ | Median stock move |
|---|---|---|---|
| IWM | 115 | −26,535 | +2.6% |
| SPY | 53 | −15,135 | +4.1% |
| NVDA | 34 | −12,620 | +10.4% |
| HYG | 41 | −11,305 | +0.1% |

The exits cut losses but cannot fix the direction.

| Exit | Rows | Mean R | Net $ |
|---|---|---|---|
| Profit target | 151 | +1.07 | +201,870 |
| Stop loss | 222 | −0.79 | −185,474 |
| Dollar stop | 130 | −0.69 | −145,925 |
| Time exit | 101 | −0.12 | −11,150 |
| Open at the data end | 65 | −0.15 | −9,863 |
| Trailing stop | 7 | +0.06 | +448 |

A quarter of the rows (170) never reached +10%
[MFE](../glossary.md#mfe--mae-max-favorable--adverse-excursion). They lost
−$145,817, close to the whole net loss.

**What it is not.** Costs total $6,833, under 5% of the loss. Pricing is not
the cause either: the real-priced rows lose on their own. Every year is
negative.

| Cut | Rows | Mean R | Net $ |
|---|---|---|---|
| Real-priced only | 354 | −0.14 | −53,183 |
| Tweak-priced only | 322 | −0.23 | −96,911 |
| 2024 | 250 | −0.25 | −69,005 |
| 2025 | 194 | −0.18 | −37,674 |
| 2026 | 232 | −0.11 | −43,416 |

**Caveats.** Each row is scored on its own. A bear put's value as a hedge
against the bull rows held at the same time is not in this sum;
`hedge_sizing` measures that separately.

**Next.** No new item.

---
