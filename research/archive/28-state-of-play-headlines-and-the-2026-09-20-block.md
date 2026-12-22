# Archive 28 — the state-of-play headline list through 2026-11-28, and the 2026-09-20 block

_Status: historical (covers 2026-08-31 to 2026-11-28 for the headlines, and 2026-09-20 for the block). Not re-reviewed when cut on 2026-12-22: moved verbatim, and the 2026-09-20 block was already marked stale in `current.md` (it describes the 09-19 book). Check a figure against later volumes first. Live record: [current.md](../current.md)._

Moved here verbatim from `current.md` on 2026-12-22 when the log was archived to its ~400-line
limit. It holds the one-paragraph headlines that sat under "State of play" for every entry that
moved to archive volumes 22 to 27, and the 2026-09-20 state-of-play block (population, 2026 column,
hedge programme, rollback triggers, known defects, open queue, traps, and the prune notes). The
block was already marked stale in `current.md` ("The tables below still describe the 09-19 book").
Headline links point at the volume that now holds each entry.

---

**2026-11-27: four mechanical rules that use no picks were registered, built and run; `multi_asset_trend` prints `PBO-VETO`, `spy_put_write` prints `NULL`, `vol_expansion_long_vol` prints `NULL` and `CONTRARY`, and `calendar_drift` has no verdict yet. Two more shares-only rules ran after: `vol_managed_spy` prints `NULL`, and `spy_dip_forward` prints P `SUPPORTED`, filed as risk premium, not timing. A third, `sector_momentum`, prints `UNDERPOWERED-BY-DESIGN`**
([entry](27-trend-overlay-state-map-and-the-mechanical-rules.md#2026-11-27--four-mechanical-rules-off-the-picks-none-ships); [two more](27-trend-overlay-state-map-and-the-mechanical-rules.md#2026-11-28--two-more-shares-only-rules-volatility-scaling-is-null-dips-pay-a-risk-premium)).

**2026-11-27: the full suite re-ran on a repaired book; all 61 studies pass their self-checks, `selection_order` O3 prints an in-sample `CANDIDATE`, and five studies still wait on option legs**
([entry](27-trend-overlay-state-map-and-the-mechanical-rules.md#2026-11-27--re-price-partial-bar-strip-and-the-full-suite-on-the-unsealed-dates)).

**2026-11-27: `ticker_regime_move` prints D `UNDERPOWERED` and S `NULL` on v4 and v3; the per-ticker regime label almost always restates the ticker's own trend, and its vol tag does not clear the bar**
([entry](27-trend-overlay-state-map-and-the-mechanical-rules.md#2026-11-27--ticker_regime_move-the-per-ticker-regime-label-restates-the-trend-flag)).

**2026-11-21: `trend_overlay` prints `NO-DRAWDOWN-BENEFIT` in discovery and holdout; Faber's 10-month rule roughly halved the S&P 500's worst drawdown for about 1.5 points of CAGR a year, but the bootstrap lower bound sits just below zero, and the book's net-cap switch is underpowered**
([entry](27-trend-overlay-state-map-and-the-mechanical-rules.md#2026-11-21--trend_overlay-a-slow-trend-rule-roughly-halves-drawdown-but-not-clear-of-noise)).

**2026-11-21: `signal_call_calendar` prints `NULL` on both arms; the SPY call calendar after a bear or extreme-vol signal did not beat a calm-day calendar, and with the put spread this signal set has now had two structures and neither pays**
([entry](27-trend-overlay-state-map-and-the-mechanical-rules.md#2026-11-21--signal_call_calendar-no-edge-after-a-bear-or-extreme-vol-signal)).

**2026-11-21: `state_map` prints Q2 `COINCIDENT` and Q3 `NULL`; no market state warned before an 8% SPY fall, and the bear state does not time an entry**
([entry](27-trend-overlay-state-map-and-the-mechanical-rules.md#2026-11-21--state_map-no-market-state-warned-before-a-top)).

**2026-11-21 (peek, ungraded, sealed dates): every 2026 bear set was losing until the seal, and the current sell-off alone turns it positive; the index hedge cut the book's sell-off drawdown by about two fifths, but the hedged book still lost money in 2026**
([entry](27-trend-overlay-state-map-and-the-mechanical-rules.md#2026-11-21--bear-strategies-in-2026-peek-ungraded-sealed-dates)).

**2026-11-18: `daily_vol_structure` finds nothing that pays; all 144 cells and 19 of 20 daily QQQ and SMH straddle and ratio sides are `NULL`**
([entry](26-profit-factor-review-and-the-tail-studies.md#2026-11-18--daily_vol_structure-no-daily-straddle-or-ratio-pays-on-qqq-or-smh)).

**2026-11-15: `tail_rebound_etf` prints `NO-EDGE` on all four QQQ and SMH co-primaries; tech ETFs did not detectably rebound after tail falls either, nor beat SPY's rebound on the same dates**
([entry](26-profit-factor-review-and-the-tail-studies.md#2026-11-15--tail_rebound_etf-no-rebound-edge-on-qqq-or-smh-either)).

**2026-11-15: `tail_rebound` prints `NO-EDGE` on every arm; after an intraday 2σ breach or a 5% fall, SPY's next weeks did not detectably beat a usual span of the same length**
([entry](26-profit-factor-review-and-the-tail-studies.md#2026-11-15--tail_rebound-no-rebound-edge-after-spy-tail-falls-1993-on)).

**2026-11-14: `tail_breach_intraday` prints `NO-FORECAST` for intraday 2σ breaches and `UNDERPOWERED` for 5% weekly falls; neither is forecastable from vol state on this evidence**
([entry](26-profit-factor-review-and-the-tail-studies.md#2026-11-14--tail_breach_intraday-intraday-breaches-not-forecastable-5-falls-too-rare)).

**2026-11-14: `tail_breach` prints `UNDERPOWERED`; twice-implied-move SPY breaches ran at a steady rate through 2024–2026, and vol state does not detectably forecast them**
([entry](26-profit-factor-review-and-the-tail-studies.md#2026-11-14--tail_breach-tail-breaches-run-at-a-steady-rate-and-vol-state-does-not-forecast-them)).

**2026-11-13: `selloff_put_diagonal` prints `NO-EDGE (PROVISIONAL)`; the call diagonal pays after a sell-off, but not detectably more than in calm weeks, and the put adds nothing**
([entry](26-profit-factor-review-and-the-tail-studies.md#2026-11-13--selloff_put_diagonal-a-sell-off-entry-pays-but-no-more-than-calm-weeks)).

**2026-11-11: `mechanical_baseline` prints `NO-REPLACEMENT`; the weekly SPY call spread is `NULL` against zero and against the v4 book, and trails SPY on alpha**
([entry](26-profit-factor-review-and-the-tail-studies.md#2026-11-11--mechanical_baseline-the-weekly-spy-call-spread-does-not-replace-the-picks)).

**2026-11-06: the operator now views BaselineDaily flow from 2026-09-23, so `baseline_read`'s forward read is no longer blind**
([entry](26-profit-factor-review-and-the-tail-studies.md#2026-11-06--the-operator-views-flow-inside-baseline_reads-forward-window)).

**2026-11-06: no repo result or source found tests long straddles or ratio backspreads after a vol expansion; one SPY study is proposed and awaits the operator**
([entry](26-profit-factor-review-and-the-tail-studies.md#2026-11-06--long-straddles-and-backspreads-after-a-vol-expansion-untested-one-spy-study-proposed)).

**2026-10-26: on the one-clock book 16 of 54 study reports move their verdict and nothing ships; the GLD flag is gone, and both repro gates pass**
([entry](25-one-clock-book-regime-and-hedge-forecasts.md#2026-10-26--suite-re-run-on-the-one-clock-book-16-verdicts-moved-nothing-ships)).

**2026-10-23: the model's MARKET regime label does not forecast SPY; `market_read` prints `NO-FORECAST`, and 251 of its 301 labels were written after the fact**
([entry](25-one-clock-book-regime-and-hedge-forecasts.md#2026-10-23--the-market-regime-label-does-not-forecast-spy-the-ten-names-show-one-fragile-flag)).

**2026-10-23: among the ten most-traded names, `ticker_pattern` flags GLD on v4, within simulation error of its bar and gone on real-priced rows; v3 reads `NULL`**
([entry](25-one-clock-book-regime-and-hedge-forecasts.md#2026-10-23--the-market-regime-label-does-not-forecast-spy-the-ten-names-show-one-fragile-flag)).

**2026-10-23: heavy hedging in the day's flow does not forecast SPY either; `baseline_read` prints `NO-FORECAST`, and the heavy dates arrive after SPY has already fallen**
([entry](25-one-clock-book-regime-and-hedge-forecasts.md#2026-10-23--heavy-hedging-in-the-flow-does-not-forecast-spy-it-arrives-after-the-fall-has-begun)).

**2026-10-20: `direction_hit` still prints `NULL` on refreshed stock bars; the seal stands at 17 of 40 priced dates**
([entry](25-one-clock-book-regime-and-hedge-forecasts.md#2026-10-20--direction_hit-re-run-on-fresh-stock-bars-still-null)).

**2026-10-20: analysis rows now record their prompt digests and model (robustness A3)**
([entry](25-one-clock-book-regime-and-hedge-forecasts.md#2026-10-20--analysis-rows-now-name-the-prompt-and-model-that-wrote-them)).

**2026-10-20: the research mirror fills substitutions inside production's entry window; `bear_rewrap`'s `long_diag` keeps 91 of 275 rows and no verdict moves**
([entry](25-one-clock-book-regime-and-hedge-forecasts.md#2026-10-20--bear_rewrap-substitutions-obey-the-entry-window-only-long_diags-count-moves)).

**2026-10-14: the SPY-only benchmark is registered post hoc and built; it awaits a 149-contract fetch**
([entry](24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-14--spy-only-benchmark-registered-post-hoc)).

**2026-10-14: a mechanical ATM/+5% call spread on the same tickers beat the picks, gross; `mechanical_benchmark` `ARM M1` meets `CONTRARY`, and `programme_gate` reads `WAIT`**
([entry](24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-14--mechanical_benchmark-the-mechanical-spread-beats-the-picks-on-their-own-tickers)).

**2026-10-13: the keep-or-retire rule for the flow layer is registered before any P1 result; `programme_gate` reads `WAIT`**
([entry](24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-13--programme_gate-registered-before-any-p1-result)).

**2026-10-13: the SOTA paper's 18.3% rests on one seed and a checkpoint picked on its test window; it adds no evidence for this book**
([entry](24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-13--external-read-sota-paper-adds-no-evidence-for-this-book)).

**2026-10-13: neither a long earnings straddle nor a calendar pays; `earnings_vol` prints `NULL` on both arms**
([entry](24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-13--earnings_vol-neither-earnings-structure-pays-and-the-calendars-edge-is-the-spread)).

**2026-10-12: a short SPY condor loses in the book's bad months but not on its bad days; `index_vrp` prints `NO-TAIL-LINK`**
([entry](24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-12--index_vrp-a-short-spy-condor-shares-the-books-bad-months-not-its-bad-days)).

**2026-10-12: nothing known at entry predicts whether the underlying moves the play's way; `direction_hit` prints `NULL`**
([entry](24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-12--direction_hit-nothing-known-at-entry-predicts-the-underlyings-direction)).

**2026-10-12: the regime map finds one condition both eras agree on: Tier A makes money on falling-market dates**
([entry](24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-12--regime_map-tier-a-on-falling-market-dates-is-the-one-cell-both-eras-agree-on)).

**2026-10-12: a walk-forward rule-switching adapter prints `ADAPTS` on v4
in-sample dates, from one switch onto a hindsight rule; v3 never switches,
and the forward read waits behind the seal**
([entry](24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-12--adaptive_ladder-the-walk-forward-adapter-beats-m0-once-on-a-menu-built-in-hindsight)).

**2026-10-12: an exploratory read found v4 a bull tape where only the vetoes
lift the ladder above random picks; its one lead, `dip_buy`, is registered
and waits behind the seal**
([entry](24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-12--exploratory-read-v4-is-a-bull-tape-and-the-vetoes-are-its-only-ladder-edge)).

**2026-10-09: seven parked drafts were accepted by default and run; nothing
ships** ([entry](23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-10-09--parked-drafts-accepted-by-default-and-run)).

**The suite reads the re-priced book again (2026-09-28), and 13 verdicts
moved.** On 2026-10-01 a bigger stop failed to rescue the 1-contract floor
([entry](23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-10-01--entry-window-and-narrow_to_fits-cached-cells)). On 2026-09-29 the operator ruled on the five items it raised, and
the registered `account_sim` cell re-ran `NOT FEASIBLE`
([entry](23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-09-29--operator-rulings-the-150-cell-and-the-2026-column)). The loader rulings are built, every calibration gate passes, and the
run is recorded
([entry](23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-09-28--loader-rulings-and-suite-re-run--the-book-reads-again)).
The tables below still describe the 09-19 book until this block is rewritten.

The suite was re-run on 2026-09-19 and **18 of 31 verdicts moved**. Nothing
ships. Two of the moves bear on shipped rules, and seven decisions now wait on
the operator: those two, the capital question, and four about the stored book
([entry](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-20--suite-re-run-read-in-full--18-of-31-verdicts-moved-two-touch-shipped-rules)).

This block is the authoritative summary of where the research stands.
[`overview.md`](../overview.md) restates parts of it, and
[`next-steps.md`](../next-steps.md) §0 points here. If either disagrees with this
block, this block wins.

### The population

| Field | Value |
|---|---|
| Era | `v4`, the 193-date backfilled book |
| Exports | re-pulled 2026-09-19, deduplicated; every result row joins its play but two |
| Real results | 598 over 193 dates |
| Proxy rows | 1,665 |
| Analysis rows | 2,781 over 237 dates, one analysis run per date |
| Pooled study book | 1,325 rows over 207 dates, being 598 real plus 727 tweak |
| Signal dates | 2024-01-10 → 2026-05-07 |
| 2026 signal dates | 29 carry pooled rows, 26 of them real; 2026-01-06 to 2026-05-07, 155 pooled rows |

Every number below was read on a book that mixes pricing regimes. The cost
model, the entry side rule and the exit-fill rule each reached only part of it,
and a cache-only re-price moves 370 of 2,234 stored rows
([census](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-20-later--stored-book--a-cache-only-re-price-moves-370-of-2234-rows)).

### Where the 2026 column bit

The 2026 column is negative in most per-year cells and still costs cells their
year clause. It is no longer the only thing moving verdicts: on
`portfolio_delta` the duplicate and stale-row repairs of 2026-09-06 and 09-07
carried most of the drop, and the 39 added dates the rest. Per-study rows are
in the [study map](../study-map.md#operator-reading-2026-09-20).
[meanR](../glossary.md#meanr) and [CI](../glossary.md#ci) are defined in the
glossary; arm labels are study-local, so each is given with its study.

| Study | Arm or cut | What it prints now | Record |
|---|---|---|---|
| `next_day_move` | [ARM R](../arm-index.md#next_day_move) bear debit | `worse than -0.5 sigma` has its `**` back and clears all six criteria | [record](../study-results/f2_management/next_day_move.md) |
| `exit_from_text` | [E2](../arm-index.md#exit_from_text) | a first `CANDIDATE`, and the pooled cell clears again | [record](../study-results/f2_management/exit_from_text.md) |
| `portfolio_delta` | [ARM B](../arm-index.md#portfolio_delta) | `NOISE`; no ceiling clears, criterion 1 alone failing at +0.0519 R, CI [−0.0333, +0.1407] | [record](../study-results/f4_deployment/portfolio_delta.md) |
| `concurrency_correlation` | [K 5](../arm-index.md#concurrency_correlation) same direction and sector | `RESTATEMENT` of `portfolio_delta`; X4 prints `PENDING`, so the 2026-09-04 hand settlement is withdrawn | [record](../study-results/f4_deployment/concurrency_correlation.md) |
| `emission_timing` | [ARM P](../arm-index.md#emission_timing) sub-cut 2 | repeats that had already moved against the play clear all six, at −0.2579 | [record](../study-results/f1_selection/signal/emission_timing.md) |
| `bear_rewrap` | [long_diag](../arm-index.md#bear_rewrap) | 4 of 5 again, failing the year clause; the P1 portfolio check is met on no substitution | [record](../study-results/f3_structure/bear_rewrap.md) |
| `bear_arm` | [B2](../arm-index.md#bear_arm) exit fix | `NOT met`: `sl .50` Δ=+0.030, CI [−0.003, +0.061] | [record](../study-results/f1_selection/bear/bear_arm.md) |
| `account_sim` | [A3](../arm-index.md#account_sim) | `NOT FEASIBLE AT $25,000` on the tracked cap cell; the registered cell prints `FEASIBLE` | [entry](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-21--account_sim--the-registered-cap-cell-prints-feasible-the-run-on-record-does-not), [plan](../account-sim-feasibility-plan.md) |
| `exit_switch_structure_study` | Q1 and Q2 | `STAYS GATED`, now failing four of six; Q2 reads the shipped BEAR_HE clause at Δ=−4.5205, 47% retained | [record](../study-results/f2_management/exit_switch_structure_study.md) |

Two of these bear on shipped rules. The `bear_arm` rollback census fires all
three of its clauses, and the report asks for a production config change on a
stop that was reverted in 2026-08. In `exit_switch_structure_study` the Q2
line is an observation rather than a registered trigger, because the census
that would fire is underpowered. Both are filed in
[`next-steps.md`](../next-steps.md) under
*Waiting on the operator*, with `account_sim`'s capital question.

### Two firsts that hold rather than ship

Both 2026-09-04 firsts are gone: `bear_arm` B2 no longer meets its criteria,
and `financed_spread`'s `RE-WRAP` token left F3 off1, which is now `NULL`. Two
other cells clear in their place, and neither promotes a rule.

| Study | Arm | What it prints |
|---|---|---|
| `exit_from_text` | [E2](../arm-index.md#exit_from_text) MECH LVOL N=3 | a first `CANDIDATE`, ΔR +0.071, CI [+0.011, +0.128], every criterion passing. An intake filter, never an exit rule |
| `financed_spread` | [F4-d20 $100](../arm-index.md#financed_spread) | `RE-WRAP` at 6/7, failing only the anti-re-wrap E3 correlation at +0.180; its fixed-contracts control excludes zero |

### The hedge programme

The trigger studies are closed and the instrument is unchanged. The gap-up
prohibition in [§4](../../docs/deployment-rules.md#s4) was accepted on 2026-09-06
and now rests on `hedge_timing`'s H3-GAP arm alone, because H1-GAP moved from
`CONTRARY` to `NULL` on this run. The sleeve stays, so finding an indicator for
when to open a hedge is an open queue item with nothing in it
([`next-steps.md`](../next-steps.md) §2.10). On 2026-11-27 `H3-GAP` read `NULL`:
`HEADLINE difference -0.278  CI95 [-0.566, +0.005]`. The §4 gap-up prohibition
no longer has a `CONTRARY` read behind it. Keeping or withdrawing it is the
operator's call.

The spine is [`f5_hedging/README.md`](../../scripts/backtest_study/f5_hedging/README.md):
the four studies grouped by the question each answers, what each one last
printed, why each stopped, and what would unblock it.

### Rollback triggers

Each trigger is checked at its gate, with numbers. A trigger that printed
nothing has not been checked, and that is not the same as "not met". The
[plan](../pre-registrations/f2_management/rollback_triggers.md) holds each floor.

| Trigger | On this export |
|---|---|
| LVOL tef-null | `STAYS GATED` on 106 rows over 80 affected dates, median −0.011; one of its four clauses fails, the median among affected dates |
| BEAR_HE trail | `UNDERPOWERED` at 8 affected dates of 25 |
| bear-debit `be_after` | 242 arming rows over 134 dates, and all three clauses fire |
| credit sl-none | floor met on 2026-10-06 (50 rows over 23 dates); not fired, not settled ([evidence](../deployment-evidence.md#open-pre-registered-rollback-triggers)) |

`be_after` was already reverted on 2026-08-24, so the shipped stop is off
whatever the census says. The report prints `REVERT CONDITION FIRED` and asks
for a production config change all the same, which is an operator decision
rather than a new finding.

### Known defects in this export, not repaired

- **The rows did not all run under one code version.** The six queue-D dates
  retried on 2026-09-08 carry the cost columns and the pre-entry grid fix;
  every other row predates it. Split them on `cost_total` or `pct_stale_days`
  being non-blank — not on `cost_basis`, which is blank everywhere while both
  cost knobs are 0.
- **Almost every `BacktestProxy` row is blank in `pct_stale_days`, `cost_total`
  and `cost_basis`.** `proxy.py::_evaluate` never copied them onto the row;
  fixed 2026-09-19 but not backfilled, so only the 9 rows re-priced on
  2025-04-09 carry them. [`next-steps.md`](../next-steps.md) §2.11.
- **Four groups of stored rows are wrong or unverifiable**: the 14 pre-fill
  exits, the six wrong-strike rows, the 49 `Open`-fill rows, and 80
  `BacktestResults` rows that cannot be priced offline at all. Each is a
  decision in [`next-steps.md`](../next-steps.md) under *Waiting on the operator*;
  the numbers are in the
  [census](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-20-later--stored-book--a-cache-only-re-price-moves-370-of-2234-rows).
- **Six `bear put spread` plays classify as `bear_call_spread`**, because their
  narrative mentions bear call spreads. All six are vetoed before pricing, so
  nothing prices wrong today
  ([entry](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-20-third--backtest-classifier--six-priced-rows-used-strikes-from-the-narrative-fixed)).
- **The 5 surviving 2025-09-18 rows carry a `market_regime` from a later
  analysis run than their own play.** That date was analysed twice and the
  backtest stamps the newest `MARKET` row, so the rows read `BULL + C-VOL`
  where the run that proposed them read `RANGE + L-VOL`.
- **Two rows on 2025-07-29 cannot join, and are kept on purpose.** `COIN` and
  `EEM` lost the analysis rows that proposed them, so the backtest row is the
  only surviving record of the play. Studies count them as unjoined.
- 2025-12-26 produced no analysis rows.
- `text_features` [ARM B](../arm-index.md#text_features) label coverage is 74.9%,
  992 of 1,325 priced rows, because the label cache does not cover the new
  rows.

### The open queue

The queue itself is [`next-steps.md`](../next-steps.md) §2. `ladder_overlay`,
registered 2026-09-10, ran on both eras and closed 2026-09-16 with every graded
cell `NULL`
([entry](21-ladder-overlay-closed-the-journal-walk-forward-and-the-pricer-mirror.md#2026-09-16--ladder_overlay--nothing-ships-no-ladder-or-naked-put-cell-beats-the-plain-spread-on-v4-or-v3)).

- The v4 composition bridge and the rollback triggers wait on genuinely new
  dates. Those are the live analysis dates 2026-08-11 → 2026-09-18, which have
  no backtest rows until their options expire.
- `prompt_eval` ([§2.9](../next-steps.md#s2-9)) is open but is not an edge search.
  It tests whether a prompt gives the same regime label on the same inputs,
  because the variance run traced the tier-mix swing to that label flipping.
  Nothing in the book says a prompt change moves P&L, so it waits behind §2.2.
- `operator_read` ([§2.5](../next-steps.md#s2-5)) waits on the journal.

### Known traps carried forward

Each is a way to misread the data that has already caught someone once. None
blocks any work; each has its full entry in an archive volume.

- **`exit_basis` is era-scoped, not corrupt.** It is unlabelled and scrambled
  on the frozen `v3` exports
  ([archive/15](15-era-scoping-suite-repair-and-selection-order.md)),
  and clean on `v4`, re-measured 2026-09-02 at 485/485 labelled. `BacktestProxy`
  carries it only for rows written after the 2026-09-02 writer fix.
- **Studies are era-scoped.** The bare export name does not name a population;
  `lib/era.py` is the single encoding (archive/15).
- **Arm labels are study-local.** Cite `emission_timing ARM P`, never a bare
  `ARM P` ([archive/17](17-v4-refresh-bear-deploy-and-vocabulary.md),
  [`arm-index.md`](../arm-index.md)).
- **`study_review --dry-run` overwrites** the review and digest artifacts
  (archive/17).
- **The `hedge_portfolio` registration describes the wrong stratum.** Its
  plan-time observations describe the `real` stratum, not the ratified book.
  The ruling that says so was folded out of `hedge-exposure-errata.md` into
  [the registration](../pre-registrations/f5_hedging/hedge_portfolio.md) on
  2026-09-02. The errata file is deleted; dated entries below keep its name.

### What was pruned from this log

- Pruned 2026-08-31: everything up to 2026-08-27.
  [archive/15](15-era-scoping-suite-repair-and-selection-order.md) took
  08-14 and 08-15, being era-scoping, suite repair and `selection_order`.
  [archive/16](16-first-runs-on-v3.md) took 08-19, the first runs of
  the `v3`-era studies.
  [archive/17](17-v4-refresh-bear-deploy-and-vocabulary.md) took 08-22
  to 08-27, being vocabulary, `concurrency_correlation`, the `v4` refresh and
  `hedge_sizing`.
- Pruned 2026-09-04: 2026-08-28 to 2026-09-02, into
  [archive/18](18-hedge-programme-exit-basis-and-text-loop.md). That
  volume holds the hedge programme (`hedge_timing`, `hedge_portfolio`,
  `hedge_concentration`), the `exit_basis` re-measure and audit, and the text
  to backtest loop.
- Pruned 2026-09-09: 2026-09-04 to 2026-09-07, into
  [archive/19](19-2026-column-exit-drawdown-and-duplicate-repairs.md),
  and 2026-09-08, into
  [archive/20](20-hedge-programme-reorg-queues-cde-and-cache-loss.md).
- Archive 19 holds `hedge_concentration` GRADED, `concurrency_correlation`'s
  first run, the first book with 2026 dates, and `exit_drawdown`'s
  registration and UNDERPOWERED run. It also holds the overview/glossary
  rewrite, the gap-up hedge prohibition, and the SPY and stale-row duplicate
  repairs with their two new write guards. Last are the 40 unrun
  pre-registered dates, the robustness review, and the hedge-programme
  criteria consolidation.
- Archive 20 holds the hedge studies' rename, the robustness fold landing on
  main, and the hedge-programme plan's deletion into `f5_hedging/README.md`.
  It also holds `exit_drawdown`'s ARM P ACK and errata fold, queues C/D/E, and
  the sleeve-sizing fold onto `lib/hedge_criteria.sleeve_pick`. Last is the
  far-call fetch that restored 178 lost cache files while `hedge_structure`
  stayed blocked at R2.

---
