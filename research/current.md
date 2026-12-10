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
| P1, same-ticker read | `ARM M1` `CONTRARY`, corrected 2026-10-15 ([entry](#2026-10-15--mechanical_benchmark-p1-corrected-the-contrary-survives-the-spot-fix-and-the-tier-port)) |
| P2, SPY read | `DOES-NOT-BEAT`, post hoc ([entry](#2026-10-15--spy_benchmark-the-picks-do-not-beat-a-spy-call-spread-gross)) |
| P3, the tier port | done 2026-10-13 |

Two follow-ups are filed in [`next-steps.md`](next-steps.md) under *Waiting
on the operator*, items 16 and 17:

- The cache backup never prunes. Each push is a full archive of about 530MB,
  and the per-batch pushes filled the operator's Drive on 2026-10-13/14.
- The spot reads calls only. Adding puts would cut `ARM M1`'s
  `no_spot_at_signal` drops from 8 to 6; it is not adopted.

**2026-12-10: `calendar_drift` prints `NULL` on both arms; neither the pre-FOMC day nor the turn of the month beat SPY's other days after publication, and both forward reads are `STILL-OPEN`**
([entry](#2026-12-10--calendar_drift-neither-calendar-window-still-pays-on-spy)).

**2026-11-27: four mechanical rules that use no picks were registered, built and run; `multi_asset_trend` prints `PBO-VETO`, `spy_put_write` prints `NULL`, `vol_expansion_long_vol` prints `NULL` and `CONTRARY`, and `calendar_drift` has no verdict yet. Two more shares-only rules ran after: `vol_managed_spy` prints `NULL`, and `spy_dip_forward` prints P `SUPPORTED`, filed as risk premium, not timing. A third, `sector_momentum`, prints `UNDERPOWERED-BY-DESIGN`**
([entry](#2026-11-27--four-mechanical-rules-off-the-picks-none-ships); [two more](#2026-11-28--two-more-shares-only-rules-volatility-scaling-is-null-dips-pay-a-risk-premium)).

**2026-11-27: the full suite re-ran on a repaired book; all 61 studies pass their self-checks, `selection_order` O3 prints an in-sample `CANDIDATE`, and five studies still wait on option legs**
([entry](#2026-11-27--re-price-partial-bar-strip-and-the-full-suite-on-the-unsealed-dates)).

**2026-11-27: `ticker_regime_move` prints D `UNDERPOWERED` and S `NULL` on v4 and v3; the per-ticker regime label almost always restates the ticker's own trend, and its vol tag does not clear the bar**
([entry](#2026-11-27--ticker_regime_move-the-per-ticker-regime-label-restates-the-trend-flag)).

**2026-11-21: `trend_overlay` prints `NO-DRAWDOWN-BENEFIT` in discovery and holdout; Faber's 10-month rule roughly halved the S&P 500's worst drawdown for about 1.5 points of CAGR a year, but the bootstrap lower bound sits just below zero, and the book's net-cap switch is underpowered**
([entry](#2026-11-21--trend_overlay-a-slow-trend-rule-roughly-halves-drawdown-but-not-clear-of-noise)).

**2026-11-21: `signal_call_calendar` prints `NULL` on both arms; the SPY call calendar after a bear or extreme-vol signal did not beat a calm-day calendar, and with the put spread this signal set has now had two structures and neither pays**
([entry](#2026-11-21--signal_call_calendar-no-edge-after-a-bear-or-extreme-vol-signal)).

**2026-11-21: `state_map` prints Q2 `COINCIDENT` and Q3 `NULL`; no market state warned before an 8% SPY fall, and the bear state does not time an entry**
([entry](#2026-11-21--state_map-no-market-state-warned-before-a-top)).

**2026-11-21 (peek, ungraded, sealed dates): every 2026 bear set was losing until the seal, and the current sell-off alone turns it positive; the index hedge cut the book's sell-off drawdown by about two fifths, but the hedged book still lost money in 2026**
([entry](#2026-11-21--bear-strategies-in-2026-peek-ungraded-sealed-dates)).

**2026-11-18: `daily_vol_structure` finds nothing that pays; all 144 cells and 19 of 20 daily QQQ and SMH straddle and ratio sides are `NULL`**
([entry](#2026-11-18--daily_vol_structure-no-daily-straddle-or-ratio-pays-on-qqq-or-smh)).

**2026-11-15: `tail_rebound_etf` prints `NO-EDGE` on all four QQQ and SMH co-primaries; tech ETFs did not detectably rebound after tail falls either, nor beat SPY's rebound on the same dates**
([entry](#2026-11-15--tail_rebound_etf-no-rebound-edge-on-qqq-or-smh-either)).

**2026-11-15: `tail_rebound` prints `NO-EDGE` on every arm; after an intraday 2σ breach or a 5% fall, SPY's next weeks did not detectably beat a usual span of the same length**
([entry](#2026-11-15--tail_rebound-no-rebound-edge-after-spy-tail-falls-1993-on)).

**2026-11-14: `tail_breach_intraday` prints `NO-FORECAST` for intraday 2σ breaches and `UNDERPOWERED` for 5% weekly falls; neither is forecastable from vol state on this evidence**
([entry](#2026-11-14--tail_breach_intraday-intraday-breaches-not-forecastable-5-falls-too-rare)).

**2026-11-14: `tail_breach` prints `UNDERPOWERED`; twice-implied-move SPY breaches ran at a steady rate through 2024–2026, and vol state does not detectably forecast them**
([entry](#2026-11-14--tail_breach-tail-breaches-run-at-a-steady-rate-and-vol-state-does-not-forecast-them)).

**2026-11-13: `selloff_put_diagonal` prints `NO-EDGE (PROVISIONAL)`; the call diagonal pays after a sell-off, but not detectably more than in calm weeks, and the put adds nothing**
([entry](#2026-11-13--selloff_put_diagonal-a-sell-off-entry-pays-but-no-more-than-calm-weeks)).

**2026-11-11: `mechanical_baseline` prints `NO-REPLACEMENT`; the weekly SPY call spread is `NULL` against zero and against the v4 book, and trails SPY on alpha**
([entry](#2026-11-11--mechanical_baseline-the-weekly-spy-call-spread-does-not-replace-the-picks)).

**2026-11-06: the operator now views BaselineDaily flow from 2026-09-23, so `baseline_read`'s forward read is no longer blind**
([entry](#2026-11-06--the-operator-views-flow-inside-baseline_reads-forward-window)).

**2026-11-06: no repo result or source found tests long straddles or ratio backspreads after a vol expansion; one SPY study is proposed and awaits the operator**
([entry](#2026-11-06--long-straddles-and-backspreads-after-a-vol-expansion-untested-one-spy-study-proposed)).

**2026-10-26: on the one-clock book 16 of 54 study reports move their verdict and nothing ships; the GLD flag is gone, and both repro gates pass**
([entry](#2026-10-26--suite-re-run-on-the-one-clock-book-16-verdicts-moved-nothing-ships)).

**2026-10-23: the model's MARKET regime label does not forecast SPY; `market_read` prints `NO-FORECAST`, and 251 of its 301 labels were written after the fact**
([entry](#2026-10-23--the-market-regime-label-does-not-forecast-spy-the-ten-names-show-one-fragile-flag)).

**2026-10-23: among the ten most-traded names, `ticker_pattern` flags GLD on v4, within simulation error of its bar and gone on real-priced rows; v3 reads `NULL`**
([entry](#2026-10-23--the-market-regime-label-does-not-forecast-spy-the-ten-names-show-one-fragile-flag)).

**2026-10-23: heavy hedging in the day's flow does not forecast SPY either; `baseline_read` prints `NO-FORECAST`, and the heavy dates arrive after SPY has already fallen**
([entry](#2026-10-23--heavy-hedging-in-the-flow-does-not-forecast-spy-it-arrives-after-the-fall-has-begun)).

**2026-10-20: `direction_hit` still prints `NULL` on refreshed stock bars; the seal stands at 17 of 40 priced dates**
([entry](#2026-10-20--direction_hit-re-run-on-fresh-stock-bars-still-null)).

**2026-10-20: analysis rows now record their prompt digests and model (robustness A3)**
([entry](#2026-10-20--analysis-rows-now-name-the-prompt-and-model-that-wrote-them)).

**2026-10-20: the research mirror fills substitutions inside production's entry window; `bear_rewrap`'s `long_diag` keeps 91 of 275 rows and no verdict moves**
([entry](#2026-10-20--bear_rewrap-substitutions-obey-the-entry-window-only-long_diags-count-moves)).

**2026-10-14: the SPY-only benchmark is registered post hoc and built; it awaits a 149-contract fetch**
([entry](#2026-10-14--spy-only-benchmark-registered-post-hoc)).

**2026-10-14: a mechanical ATM/+5% call spread on the same tickers beat the picks, gross; `mechanical_benchmark` `ARM M1` meets `CONTRARY`, and `programme_gate` reads `WAIT`**
([entry](#2026-10-14--mechanical_benchmark-the-mechanical-spread-beats-the-picks-on-their-own-tickers)).

**2026-10-13: the keep-or-retire rule for the flow layer is registered before any P1 result; `programme_gate` reads `WAIT`**
([entry](#2026-10-13--programme_gate-registered-before-any-p1-result)).

**2026-10-13: the SOTA paper's 18.3% rests on one seed and a checkpoint picked on its test window; it adds no evidence for this book**
([entry](#2026-10-13--external-read-sota-paper-adds-no-evidence-for-this-book)).

**2026-10-13: neither a long earnings straddle nor a calendar pays; `earnings_vol` prints `NULL` on both arms**
([entry](#2026-10-13--earnings_vol-neither-earnings-structure-pays-and-the-calendars-edge-is-the-spread)).

**2026-10-12: a short SPY condor loses in the book's bad months but not on its bad days; `index_vrp` prints `NO-TAIL-LINK`**
([entry](#2026-10-12--index_vrp-a-short-spy-condor-shares-the-books-bad-months-not-its-bad-days)).

**2026-10-12: nothing known at entry predicts whether the underlying moves the play's way; `direction_hit` prints `NULL`**
([entry](#2026-10-12--direction_hit-nothing-known-at-entry-predicts-the-underlyings-direction)).

**2026-10-12: the regime map finds one condition both eras agree on: Tier A makes money on falling-market dates**
([entry](#2026-10-12--regime_map-tier-a-on-falling-market-dates-is-the-one-cell-both-eras-agree-on)).

**2026-10-12: a walk-forward rule-switching adapter prints `ADAPTS` on v4
in-sample dates, from one switch onto a hindsight rule; v3 never switches,
and the forward read waits behind the seal**
([entry](#2026-10-12--adaptive_ladder-the-walk-forward-adapter-beats-m0-once-on-a-menu-built-in-hindsight)).

**2026-10-12: an exploratory read found v4 a bull tape where only the vetoes
lift the ladder above random picks; its one lead, `dip_buy`, is registered
and waits behind the seal**
([entry](#2026-10-12--exploratory-read-v4-is-a-bull-tape-and-the-vetoes-are-its-only-ladder-edge)).

**2026-10-09: seven parked drafts were accepted by default and run; nothing
ships** ([entry](#2026-10-09--parked-drafts-accepted-by-default-and-run)).

**The suite reads the re-priced book again (2026-09-28), and 13 verdicts
moved.** On 2026-10-01 a bigger stop failed to rescue the 1-contract floor
([entry](#2026-10-01--entry-window-and-narrow_to_fits-cached-cells)). On 2026-09-29 the operator ruled on the five items it raised, and
the registered `account_sim` cell re-ran `NOT FEASIBLE`
([entry](#2026-09-29--operator-rulings-the-150-cell-and-the-2026-column)). The loader rulings are built, every calibration gate passes, and the
run is recorded
([entry](#2026-09-28--loader-rulings-and-suite-re-run--the-book-reads-again)).
The tables below still describe the 09-19 book until this block is rewritten.

The suite was re-run on 2026-09-19 and **18 of 31 verdicts moved**. Nothing
ships. Two of the moves bear on shipped rules, and seven decisions now wait on
the operator: those two, the capital question, and four about the stored book
([entry](#2026-09-20--suite-re-run-read-in-full--18-of-31-verdicts-moved-two-touch-shipped-rules)).

This block is the authoritative summary of where the research stands.
[`overview.md`](overview.md) restates parts of it, and
[`next-steps.md`](next-steps.md) §0 points here. If either disagrees with this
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
([census](#2026-09-20-later--stored-book--a-cache-only-re-price-moves-370-of-2234-rows)).

### Where the 2026 column bit

The 2026 column is negative in most per-year cells and still costs cells their
year clause. It is no longer the only thing moving verdicts: on
`portfolio_delta` the duplicate and stale-row repairs of 2026-09-06 and 09-07
carried most of the drop, and the 39 added dates the rest. Per-study rows are
in the [study map](study-map.md#operator-reading-2026-09-20).
[meanR](glossary.md#meanr) and [CI](glossary.md#ci) are defined in the
glossary; arm labels are study-local, so each is given with its study.

| Study | Arm or cut | What it prints now | Record |
|---|---|---|---|
| `next_day_move` | [ARM R](arm-index.md#next_day_move) bear debit | `worse than -0.5 sigma` has its `**` back and clears all six criteria | [record](study-results/f2_management/next_day_move.md) |
| `exit_from_text` | [E2](arm-index.md#exit_from_text) | a first `CANDIDATE`, and the pooled cell clears again | [record](study-results/f2_management/exit_from_text.md) |
| `portfolio_delta` | [ARM B](arm-index.md#portfolio_delta) | `NOISE`; no ceiling clears, criterion 1 alone failing at +0.0519 R, CI [−0.0333, +0.1407] | [record](study-results/f4_deployment/portfolio_delta.md) |
| `concurrency_correlation` | [K 5](arm-index.md#concurrency_correlation) same direction and sector | `RESTATEMENT` of `portfolio_delta`; X4 prints `PENDING`, so the 2026-09-04 hand settlement is withdrawn | [record](study-results/f4_deployment/concurrency_correlation.md) |
| `emission_timing` | [ARM P](arm-index.md#emission_timing) sub-cut 2 | repeats that had already moved against the play clear all six, at −0.2579 | [record](study-results/f1_selection/signal/emission_timing.md) |
| `bear_rewrap` | [long_diag](arm-index.md#bear_rewrap) | 4 of 5 again, failing the year clause; the P1 portfolio check is met on no substitution | [record](study-results/f3_structure/bear_rewrap.md) |
| `bear_arm` | [B2](arm-index.md#bear_arm) exit fix | `NOT met`: `sl .50` Δ=+0.030, CI [−0.003, +0.061] | [record](study-results/f1_selection/bear/bear_arm.md) |
| `account_sim` | [A3](arm-index.md#account_sim) | `NOT FEASIBLE AT $25,000` on the tracked cap cell; the registered cell prints `FEASIBLE` | [entry](#2026-09-21--account_sim--the-registered-cap-cell-prints-feasible-the-run-on-record-does-not), [plan](account-sim-feasibility-plan.md) |
| `exit_switch_structure_study` | Q1 and Q2 | `STAYS GATED`, now failing four of six; Q2 reads the shipped BEAR_HE clause at Δ=−4.5205, 47% retained | [record](study-results/f2_management/exit_switch_structure_study.md) |

Two of these bear on shipped rules. The `bear_arm` rollback census fires all
three of its clauses, and the report asks for a production config change on a
stop that was reverted in 2026-08. In `exit_switch_structure_study` the Q2
line is an observation rather than a registered trigger, because the census
that would fire is underpowered. Both are filed in
[`next-steps.md`](next-steps.md) under
*Waiting on the operator*, with `account_sim`'s capital question.

### Two firsts that hold rather than ship

Both 2026-09-04 firsts are gone: `bear_arm` B2 no longer meets its criteria,
and `financed_spread`'s `RE-WRAP` token left F3 off1, which is now `NULL`. Two
other cells clear in their place, and neither promotes a rule.

| Study | Arm | What it prints |
|---|---|---|
| `exit_from_text` | [E2](arm-index.md#exit_from_text) MECH LVOL N=3 | a first `CANDIDATE`, ΔR +0.071, CI [+0.011, +0.128], every criterion passing. An intake filter, never an exit rule |
| `financed_spread` | [F4-d20 $100](arm-index.md#financed_spread) | `RE-WRAP` at 6/7, failing only the anti-re-wrap E3 correlation at +0.180; its fixed-contracts control excludes zero |

### The hedge programme

The trigger studies are closed and the instrument is unchanged. The gap-up
prohibition in [§4](../docs/deployment-rules.md#s4) was accepted on 2026-09-06
and now rests on `hedge_timing`'s H3-GAP arm alone, because H1-GAP moved from
`CONTRARY` to `NULL` on this run. The sleeve stays, so finding an indicator for
when to open a hedge is an open queue item with nothing in it
([`next-steps.md`](next-steps.md) §2.10). On 2026-11-27 `H3-GAP` read `NULL`:
`HEADLINE difference -0.278  CI95 [-0.566, +0.005]`. The §4 gap-up prohibition
no longer has a `CONTRARY` read behind it. Keeping or withdrawing it is the
operator's call.

The spine is [`f5_hedging/README.md`](../scripts/backtest_study/f5_hedging/README.md):
the four studies grouped by the question each answers, what each one last
printed, why each stopped, and what would unblock it.

### Rollback triggers

Each trigger is checked at its gate, with numbers. A trigger that printed
nothing has not been checked, and that is not the same as "not met". The
[plan](pre-registrations/f2_management/rollback_triggers.md) holds each floor.

| Trigger | On this export |
|---|---|
| LVOL tef-null | `STAYS GATED` on 106 rows over 80 affected dates, median −0.011; one of its four clauses fails, the median among affected dates |
| BEAR_HE trail | `UNDERPOWERED` at 8 affected dates of 25 |
| bear-debit `be_after` | 242 arming rows over 134 dates, and all three clauses fire |
| credit sl-none | floor met on 2026-10-06 (50 rows over 23 dates); not fired, not settled ([evidence](deployment-evidence.md#open-pre-registered-rollback-triggers)) |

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
  2025-04-09 carry them. [`next-steps.md`](next-steps.md) §2.11.
- **Four groups of stored rows are wrong or unverifiable**: the 14 pre-fill
  exits, the six wrong-strike rows, the 49 `Open`-fill rows, and 80
  `BacktestResults` rows that cannot be priced offline at all. Each is a
  decision in [`next-steps.md`](next-steps.md) under *Waiting on the operator*;
  the numbers are in the
  [census](#2026-09-20-later--stored-book--a-cache-only-re-price-moves-370-of-2234-rows).
- **Six `bear put spread` plays classify as `bear_call_spread`**, because their
  narrative mentions bear call spreads. All six are vetoed before pricing, so
  nothing prices wrong today
  ([entry](#2026-09-20-third--backtest-classifier--six-priced-rows-used-strikes-from-the-narrative-fixed)).
- **The 5 surviving 2025-09-18 rows carry a `market_regime` from a later
  analysis run than their own play.** That date was analysed twice and the
  backtest stamps the newest `MARKET` row, so the rows read `BULL + C-VOL`
  where the run that proposed them read `RANGE + L-VOL`.
- **Two rows on 2025-07-29 cannot join, and are kept on purpose.** `COIN` and
  `EEM` lost the analysis rows that proposed them, so the backtest row is the
  only surviving record of the play. Studies count them as unjoined.
- 2025-12-26 produced no analysis rows.
- `text_features` [ARM B](arm-index.md#text_features) label coverage is 74.9%,
  992 of 1,325 priced rows, because the label cache does not cover the new
  rows.

### The open queue

The queue itself is [`next-steps.md`](next-steps.md) §2. `ladder_overlay`,
registered 2026-09-10, ran on both eras and closed 2026-09-16 with every graded
cell `NULL`
([entry](archive/21-ladder-overlay-closed-the-journal-walk-forward-and-the-pricer-mirror.md#2026-09-16--ladder_overlay--nothing-ships-no-ladder-or-naked-put-cell-beats-the-plain-spread-on-v4-or-v3)).

- The v4 composition bridge and the rollback triggers wait on genuinely new
  dates. Those are the live analysis dates 2026-08-11 → 2026-09-18, which have
  no backtest rows until their options expire.
- `prompt_eval` ([§2.9](next-steps.md#s2-9)) is open but is not an edge search.
  It tests whether a prompt gives the same regime label on the same inputs,
  because the variance run traced the tier-mix swing to that label flipping.
  Nothing in the book says a prompt change moves P&L, so it waits behind §2.2.
- `operator_read` ([§2.5](next-steps.md#s2-5)) waits on the journal.

### Known traps carried forward

Each is a way to misread the data that has already caught someone once. None
blocks any work; each has its full entry in an archive volume.

- **`exit_basis` is era-scoped, not corrupt.** It is unlabelled and scrambled
  on the frozen `v3` exports
  ([archive/15](archive/15-era-scoping-suite-repair-and-selection-order.md)),
  and clean on `v4`, re-measured 2026-09-02 at 485/485 labelled. `BacktestProxy`
  carries it only for rows written after the 2026-09-02 writer fix.
- **Studies are era-scoped.** The bare export name does not name a population;
  `lib/era.py` is the single encoding (archive/15).
- **Arm labels are study-local.** Cite `emission_timing ARM P`, never a bare
  `ARM P` ([archive/17](archive/17-v4-refresh-bear-deploy-and-vocabulary.md),
  [`arm-index.md`](arm-index.md)).
- **`study_review --dry-run` overwrites** the review and digest artifacts
  (archive/17).
- **The `hedge_portfolio` registration describes the wrong stratum.** Its
  plan-time observations describe the `real` stratum, not the ratified book.
  The ruling that says so was folded out of `hedge-exposure-errata.md` into
  [the registration](pre-registrations/f5_hedging/hedge_portfolio.md) on
  2026-09-02. The errata file is deleted; dated entries below keep its name.

### What was pruned from this log

- Pruned 2026-08-31: everything up to 2026-08-27.
  [archive/15](archive/15-era-scoping-suite-repair-and-selection-order.md) took
  08-14 and 08-15, being era-scoping, suite repair and `selection_order`.
  [archive/16](archive/16-first-runs-on-v3.md) took 08-19, the first runs of
  the `v3`-era studies.
  [archive/17](archive/17-v4-refresh-bear-deploy-and-vocabulary.md) took 08-22
  to 08-27, being vocabulary, `concurrency_correlation`, the `v4` refresh and
  `hedge_sizing`.
- Pruned 2026-09-04: 2026-08-28 to 2026-09-02, into
  [archive/18](archive/18-hedge-programme-exit-basis-and-text-loop.md). That
  volume holds the hedge programme (`hedge_timing`, `hedge_portfolio`,
  `hedge_concentration`), the `exit_basis` re-measure and audit, and the text
  to backtest loop.
- Pruned 2026-09-09: 2026-09-04 to 2026-09-07, into
  [archive/19](archive/19-2026-column-exit-drawdown-and-duplicate-repairs.md),
  and 2026-09-08, into
  [archive/20](archive/20-hedge-programme-reorg-queues-cde-and-cache-loss.md).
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

## 2026-11-28 — two more shares-only rules: volatility scaling is null, dips pay a risk premium

Nothing ships. `vol_managed_spy` prints `NULL`. `spy_dip_forward` prints P `SUPPORTED`, filed as "risk premium, not timing", because dip entries pay more and also hurt more.

Both ran on SPY shares on 2026-11-27 late evening, on SPY closes to 2026-11-25. Each registration passed a fresh second reader before any outcome existed. `study_review` agreed with the printed words in both; the analysts did not re-derive the final words.

| Study | Rule | Verdict |
|---|---|---|
| [`vol_managed_spy`](study-results/f4_deployment/vol_managed_spy.md) | cut SPY exposure when trailing volatility is high | `NULL`, `ARM R` `NO-ALPHA` |
| [`spy_dip_forward`](study-results/f1_selection/signal/spy_dip_forward.md) | enter SPY the close after a close below the 50-session SMA | P `SUPPORTED`, T `DEEPER-DRAWDOWN`, Z `NULL` |

### `vol_managed_spy`: scaling down in volatile months did not beat a constant smaller position

The headline cell is `VOL-21-12` against `MIX`, a constant SPY and T-bill mix at the same average weight, at 5 bp a side. The verdict line reads `>>> vol_managed_spy HEADLINE (VOL-21-12 vs MIX, holdout 2010-01 to 2026-08, 5 bp): NULL <<<`.

| Window | dSharpe vs MIX | dMDD vs MIX |
|---|---|---|
| Discovery, 1993-05 to 2009-12 | +0.112 [-0.076, +0.320] | +0.100 [-0.002, +0.216] |
| Holdout, 2010-01 to 2026-08 | +0.012 [-0.135, +0.149] | +0.053 [-0.021, +0.081] |

- The holdout drawdown p is 0.0816 against a first Holm threshold of 0.0125. The Sharpe p is 0.4732.
- Both discovery signs were positive, so the rule faded out of sample. Cederburg et al. 2020 found the same fade.
- `ARM R` is `NO-ALPHA`. Alpha is +0.008 a year, CI [-0.008, +0.022].
- Beta on SPY is 0.68.
- PBO over the 12 cells is 0.630, above the 0.50 veto line.
- All 11 other cells print `NULL`.
- The four sensitivities print `NULL` too: two bootstrap block lengths and two cost levels.
- Against plain SPY the cell gave up 3.19 points of CAGR for a 0.091 smaller drawdown. This is printed only.
- The forward read is `STILL-OPEN` from 2026-12 and needs 36 months.

Post-run review (unregistered, by an independent reader who rebuilt the numbers from the cached prices):

- The review matched every headline figure and found no lookahead. The `NULL` mapping is correct.
- The drawdown half was untestable at this holdout length. It does not show "no drawdown benefit".
- A planted perfect effect, the rule in cash through every SPY trough, gave a bootstrap p of about 0.039. That is above both Holm thresholds, 0.0125 and 0.025.
- The cause is 3 drawdown episodes in 200 months.
- The Sharpe test is honestly sized. It rejects 1.3% to 2.8% of no-effect draws at a nominal 5%, so it is not anti-conservative like the `spy_dip_forward` bootstrap.
- It is underpowered. 80% power needs a true Sharpe difference near 0.25, about twice the discovery estimate. `NULL` here means "could not see one", not "no effect".
- On simulated markets with clustered volatility and no edge, the rule still cuts the mean drawdown by +0.020 to +0.025 while its Sharpe falls. A shallower drawdown is a real property of the rule, paid for in growth, not alpha.
- The holdout's +0.053 is about twice that no-edge level and cannot be told apart from it. The rule gave up 1.19 points of CAGR against the matched mix.
- `trend_overlay` and `multi_asset_trend` grade a drawdown difference with the same bootstrap bar. A later check found no such floor in either. It found that holding less passes both tests, and their verdicts stand as printed. See [the drawdown-test check](#drawdown-tests-on-the-two-trend-studies-holding-less-passes-them).

This is a second shares rule that cuts drawdown only by holding less. [`multi_asset_trend`](#2026-11-27--four-mechanical-rules-off-the-picks-none-ships) showed the same shape.

### `spy_dip_forward`: the dip entry pays more and hurts more

The rule is the live dip-date flag on SPY shares: the unadjusted close is strictly below the 50-session SMA, entry is the next close, and the outcome is the 21-session excess return over T-bills, dip entries minus other entries. Cost is 4 bps a round trip. The holdout holds 4,002 entries, 1,157 of them dip entries in 68 episodes.

| Arm | Holdout 2010-2025 | Holm p | Verdict |
|---|---|---|---|
| P, excess return | +1.226% [+0.419%, +1.962%] | 0.0054 | `SUPPORTED` |
| T, worst-decile drawdown | -2.765% [-5.123%, -0.746%] | 0.0080 | `DEEPER-DRAWDOWN` |
| Z, dips above minus below the 200-day SMA | -1.060% [-2.890%, +0.551%] | 0.1732 | `NULL` |

- PRE-BOOK 2010-2023 is P +1.288% [+0.420%, +2.090%].
- PBO over 12 cells is 0.0720, below the fragile bar.

What limits the result:

- **Discovery did not replicate.** 1993-2009 is P +0.035% [-1.089%, +1.151%]. The registration required only a positive sign, and it passed by a hair.
- **The gain may be a risk premium.** VOL-SCALED P is +0.1475 [-0.0472, +0.3248] and spans zero. The registration's own rule therefore files the `SUPPORTED` as "risk premium, not timing".
- **The reported strength is overstated.** See the post-run review below.

An independent post-run review, not registered, checked the result:

- It rebuilt the +1.226% from the cached prices in plain pandas and matched it. It found no lookahead.
- It ran the module on 1,000 simulated paths with no predictability. The per-year count is biased: about 69% of years come out positive under the null, about 11 of 16.
- So "16 of 16 holdout years" must not be cited as independent support. "15 of 17 discovery years" is no evidence either, with a null probability of about 0.067.
- The bootstrap is mildly anti-conservative: a nominal 5% test rejected about 7.5%.
- A rotation null on the real rows gives p about 0.009 where the bootstrap prints 0.0018. Holm-adjusted that is about 0.018, still below 0.05. The token stands, and its strength is overstated about fivefold.
- Descriptive only: trailing volatility is 0.209 on dip entries against 0.122 on others in the holdout. Controlling for it roughly halves the dip coefficient (+0.506%, t 1.05).

What it means for the live dip-date sizing rule:

- A shares result cannot validate an options sizing rule.
- It is consistent with staging, the 2026-11-26 ruling never to enter at full size at once, because dip entries carry deeper drawdowns.
- It does not support sizing up. No live rule changes.
- The forward read decides. It needs 20 dip episodes, roughly four to seven years.

One build ruling: an episode continues through exactly 5 non-dip sessions, the conservative of two readings (`Resolved at build (2026-11-27)` in the registration).

Owed, the operator's call: the registration says a `SUPPORTED` whose VOL-SCALED CI spans zero files as "risk premium, not timing" in [`deployment-evidence.md`](deployment-evidence.md). That file was left untouched.

### Drawdown tests on the two trend studies: holding less passes them

Both printed verdicts stand. This post-hoc check, not registered, changes how they are worded and never re-grades them.

A static mix that simply holds less passes the same drawdown-difference test in all four windows. So passing it does not show timing skill. Each study tests its rule's maximum drawdown against a fully invested benchmark, and any smaller position cuts that drawdown too.

Each study's own bootstrap was run on a static mix. The mixes are fixed, untimed, and hold cash or T-bills for the rest.

| Study, window | Static mix | Static dMDD | Rule dMDD |
|---|---|---|---|
| `trend_overlay`, discovery | 77% SPY, cash | +0.102 [+0.065, +0.115] | +0.273 |
| `trend_overlay`, holdout | 68% ^GSPC, cash | +0.125 [+0.087, +0.152] | +0.150 |
| `multi_asset_trend`, discovery | 45% EW-9, T-bills | +0.174 [+0.048, +0.265] | +0.231 |
| `multi_asset_trend`, holdout | 45% EW-9, T-bills | +0.112 [+0.051, +0.180] | +0.131 |

- The `multi_asset_trend` holdout mix is matched to the rule's beta of 0.45.
- Holding less explains part of `trend_overlay`'s cut in both windows.
- In discovery it explains +0.102 of the rule's +0.273.
- In the holdout it explains +0.125 of the rule's +0.150.
- The fair wording for `multi_asset_trend` is a shallower drawdown, mostly from holding less. The timing part is not shown.

`multi_asset_trend`, on simulated panels with no edge:

- The mean holdout dMDD is +0.056 to +0.072.
- Between 13% and 20% of paths reach the real +0.131.
- The "counts" rule is met in 13% to 16% of no-edge paths, against a nominal 2.5%. The rule is the holdout lower bound above 0 and the discovery point above 0.
- Power is not the problem. With real trend persistence at a true dMDD near +0.15, the rule counts 77% of the time.

`trend_overlay`, on the same kind of panels:

- `NO-DRAWDOWN-BENEFIT` means "could not see one", not "no benefit".
- There is no p floor. A planted perfect protection reaches p 0.011 in discovery and 0.0068 in the holdout.
- The test is still weak. With no edge it passes 0.5% to 1% of the time.
- With real trend persistence and a true mean dMDD near +0.29, the 1993-2026 window passes about 50% of the time.
- The 1950-1992 window passes 17.5% of the time at a true +0.19.
- It passes 9% of the time at a true +0.14.
- The real 1993-2026 result missed narrowly. The share of draws at or below 0 was 0.029.
- Its +0.273 sits near the 98th percentile of no-edge paths.

Limits:

- The simulated rates depend on the market models: iid, GJR with mean proportional to variance, a bull and bear regime model, and block or sign-flip transforms of the real nine-ETF panel.
- The reproductions and the static comparators are exact.

This answers [next-steps item 21](next-steps.md#drawdown-power-check). A drawdown-difference test belongs against a static mix at the rule's own average exposure, as `vol_managed_spy` did with `MIX`: [item 23](next-steps.md#drawdown-vs-static-mix).

### `regime_map` against uninformative labels: the cells show the tier, not the regime

The eight NEGATIVE cells restate that Tier C loses money. They do not show that a regime matters. This is a post-hoc check of the 2026-11-27 map, and it can never re-grade it.

The method reproduced the map exactly in memory: `POSITIVE 2, NEGATIVE 8, NULL 37, THIN 29`, with 47 graded cells. Then the labels were made uninformative and the map was regraded with the module's own `build_map`. Null A shuffles which date's labels go to which date. Null B shifts the date-ordered label table by 60 to 221 dates, which keeps the labels' persistence.

The cell test is sized correctly, slightly on the safe side. With each tier's mean removed, the raw two-sided rejection rate is below the nominal 0.05. After BH the null almost never prints a POSITIVE or NEGATIVE cell.

| Null | Runs | 2+ POSITIVE | 8+ NEGATIVE | Mean NEGATIVE | Size, demeaned R |
|---|---|---|---|---|---|
| A, shuffle | 1,500 | 0.076 | 0.327 | 7.18 | 0.026 |
| B, shift | 162 | 0.093 | 0.358 | 7.29 | 0.037 |

The counts do not beat uninformative labels. The null prints about seven NEGATIVE cells, almost all in Tier C (7.16 and 7.23). The reason is that each cell's mean R is tested against zero, not against its own tier.

| Tier | Mean R | 95% interval | Rows | Dates |
|---|---|---|---|---|
| A | +0.081 | -0.033, +0.199 | 207 | 94 |
| B | +0.063 | -0.035, +0.160 | 538 | 163 |
| C | -0.115 | -0.171, -0.060 | 1,052 | 269 |
| VETO | -0.005 | -0.287, +0.249 | 96 | 40 |
| A+B | +0.068 | -0.011, +0.147 | 745 | 236 |

No cell shows a regime effect beyond its tier. Regrading R minus the tier mean with the observed labels gives 0 POSITIVE and 0 NEGATIVE. The within-tier contrast is the cell mean minus the tier mean. The share is the part of Null B shifts at or above the observed contrast, one-sided and not corrected for picking three cells from 47.

- A x BEAR: contrast +0.222, share 0.105. It reads POSITIVE mostly because Tier A is positive overall, and Tier A alone is not clear of zero.
- B x C-VOL: contrast +0.300, share 0.025.
- A x below-SMA, the dip cell: contrast +0.189, share 0.080.

What this means:

- The Tier C evidence stands as evidence for the tier gate. It is about the tier, in every regime that can be cut.
- The dip cell and the two POSITIVE cells are not shown to be regime effects.
- The dip-date sizing rule rests on the operator's ruling and on the risk-premium reading of `spy_dip_forward`. It does not rest on a regime cell.

Limits: the check used the recorded, uncapped book. The v3 replication, the forward read and the ex-stress re-cut were not redone. The three cells were chosen after seeing the data.

Unregistered. The registered verdicts stand.

### `sector_momentum`: could not see one

Nothing ships. Holding the top three SPDR sectors by 12-1 momentum, rebalanced monthly, did not visibly beat holding all nine in equal weight, and the test could only have seen a large gain. This is a third shares-only rule in this entry, run on 2026-11-28 on closes to 2026-11-25.

The registration is [`sector_momentum.md`](pre-registrations/f1_selection/signal/sector_momentum.md). Both arms are fully invested, so a difference cannot come from holding less. The verdict line reads `>>> sector_momentum HEADLINE (12-1-T3 vs EW-9, pooled 2000-01 to 2026-08, 5 bp): UNDERPOWERED-BY-DESIGN (could not see one: delta80 above REF) <<<`.

| Read | Result |
|---|---|
| Pooled excess, 2000-01 to 2026-08 | +0.19% a year, CI [-2.20%, +2.62%], p 0.8676 |
| Early half, 2000-01 to 2012-12 | -0.75% |
| Late half, 2013-01 to 2026-08 | +1.08% |
| Power (`delta80`) | 4.5% a year; planning reference 3.0% |
| Calibration (bound 0.075) | 0.070, 0.074, 0.056 |
| PBO | 0.656 |

- The information ratio is +0.026. The test would usually see a gain of 4.5% a year or more. A true size of 1% to 1.5% a year is more plausible, so the result never means "no effect".
- The calibration gate passed. Two generators sit just under the bound, and at a 12-month block it would refuse (0.086).
- Alpha against `EW-9` is +0.91% a year (se 1.24%), with beta 0.908.
- Turnover is 5.38 a year, against 0.31 for the benchmark. At 15 bp a side the excess is -0.32%.
- Removing one sector-month (`XLE` 2021-02) turns the excess to -0.38%.
- Years with a positive excess: 11 of 27, against a null base rate of about 0.48.
- All three 3-1 formation cells read `CONTRARY` on the grid, which grades nothing. `3-1-T3` is at -2.96%, p 0.0280.
- Every gate passed. The suite adds 27 tests, and 16 one-step code mutations each fail a named test. A clean-tree rerun reproduced every number.

**What it means.** Momentum among nine sectors shows no visible edge over equal weight after costs, and the test could only have seen a large one. It gives no reason to rank sectors by momentum when choosing an underlying. It gives no reason to avoid doing so either.

The forward read covers 2026-12 to 2029-11 and sunsets 2030-11-30. It reads `STILL-OPEN` with 0 of 36 months complete.

This is the first study built on the 2026-11-28 lessons: a fully invested benchmark, no drawdown test, calibration before any real statistic, power printed with a distinct token, PBO on the graded statistic, and required mutation tests.

#### Grading and post-run review

- The two-analyst grading agrees with the verdict on all 21 criteria.
- An independent review (unregistered) rebuilt every headline figure in plain pandas. They match.
- It found no lookahead. With no delay the excess is +0.38%, and with a two-session delay it is +0.42%.
- The test is about one point liberal. The review ran 2,000 null paths at block 6. Its size there is 0.059, give or take 0.005.
- So the gate did not pass by luck. The module's 0.070 and 0.074 are about one standard error above the true size.
- Power at the 3.0% reference is about 0.46 to 0.56. The 80% figure of 4.5% a year reproduces.
- The registered fallback is the wrong way round. A 12-month block makes the test more liberal, not less. A later registration should fall back to a shorter block.
- The null generators and the power path had no tests. The current code is right, and tests are being added.
- A one-month-stale signal gives about +1% in both halves. It was not registered and is not evidence.

### Also done on 2026-11-27 and 2026-11-28

- The `vol_expansion_long_vol` fetch and result are in the entry below, not repeated here.
- Stale index records were brought to their 2026-11-27 reads for `selection_order`, `hedge_timing`, `emission_timing`, `trigger_entry` and `exit_drawdown`.
- The operator card's [§4](../docs/deployment-rules.md#s4) gap-up prohibition still cites the September `CONTRARY` read, while H3-GAP now reads `NULL`. The card is untouched; keeping or withdrawing the prohibition is the operator's call.
- The `calendar_drift` rerun is still owed after the 2026-11-30 US close.

The three operator calls and the rerun are next-steps item 20 in [`next-steps.md`](next-steps.md).

### Exit marks on a print outside the closing quote: common, mean unmoved

Post-hoc and unregistered: a read-only census, no study was run and nothing was re-simulated. On the v4 book about 7% of closed rows have an exit leg marked at a `Latest` outside that day's closing bid and ask. The tier means do not move. Single rows move by up to about 0.4 R, so it is immaterial for headline means and material for single-row reads and small samples such as `vol_expansion_long_vol` `ARM BP` (two such marks in 28 trades).

| Tier | Recorded mean R | Exit-day cap | Full-path cap | Rows with an outside exit leg | Rows whose exit would change |
|---|---|---|---|---|---|
| Results, exact | -0.0202 | -0.0209 | -0.0196 | 79 of 1,051 (7.5%) | 31 |
| Proxy, tweak | -0.0670 | -0.0653 | -0.0649 | 70 of 990 (7.1%) | 30 |

- About 3.2% of all path leg-days are marked that way, and the stop and target rules scan those same marks. Errors run both ways, and no closed row's R changes sign.
- On an affected row the mean absolute change is 0.093 R (Results) and 0.134 R (Proxy). About half of the changed exits are `dollar_stop` fires, mostly pushed later.
- Rows still open at the data end are worse: 11.2% (Results) and 8.0% (Proxy).
- Who they are: 88% of the outside legs have a bid of $20 or more, with a median relative spread of 5.3%. They are expensive, mostly in-the-money legs that the absolute width cap calls junk, not broken quotes. Side observation, not a recommendation: a relative-width cap would remove most of them.
- `spy_put_write`: 0 of 2,310 target-cell exit legs are outside the quote, the hold cells settle at intrinsic, and the primary cell's cycle-mean R recomputes to +0.0194 unchanged. Its `NULL` cannot move.
- Method: every leg's daily mark was re-derived from the cache with production's own functions. It matched the recorded marks on all but 14 rows per tab. The exit scan replay matched the recorded exit on all but 2 Results rows and 1 Proxy row. The capped figures are a recompute on stored marks.

The operator rules; nothing was changed. See next-steps item 22.

### Capped exit marks and the live candidates: `selection_order` O3 does not survive

Capping exit marks to the closing quote changes one live token on the v4 book: `selection_order` O3 stops being a candidate. `emission_timing` ARM L and the `regime_map` tallies keep their tokens. Post-hoc and unregistered: each study was recomputed twice, and all three reproduced their 2026-11-27 reports byte for byte before any cap. Cap (a) caps only the recorded exit day's mark. Cap (b) caps every daily mark and replays the exits.

| Verdict | Recorded | (a) exit day | (b) every mark | Token under the cap |
|---|---|---|---|---|
| `selection_order` O3 paired gain | +0.0744 [+0.0018, +0.1516] | +0.0660 [-0.0081, +0.1452] | +0.0718 [-0.0029, +0.1510] | Fails c1 and c7: `ORDERING-IS-NOISE` |
| O4 band 95th percentile | +0.0696 (O3 at 98th) | +0.0731 (94th) | +0.0748 (94th) | Moves with it |
| `emission_timing` L1 minus L0, pooled | -0.0449 [-0.0862, -0.0113] | -0.0420 [-0.0833, -0.0082] | -0.0439 [-0.0851, -0.0104] | Holds: `STALE-ENTRY-PENALTY (CANDIDATE, NOT A SHIP)` |
| `regime_map` dip cell, A x below-SMA, q | 0.054 | 0.058 | 0.058 | `NULL`, further from passing |
| `regime_map` A x BEAR, q | 0.044 | 0.046 | 0.046 | `POSITIVE` holds |
| `regime_map` B x C-VOL, q | 0.028 | 0.037 | 0.019 | `POSITIVE` holds |

- O3's criteria c2 to c6 pass under all three runs.
- `emission_timing`: the tercile cells that carry the candidate mark change (T1 L3 drops out, T2 L1 comes in).
- `regime_map`: tallies are unchanged under both caps, and the same 8 Tier C cells stay NEGATIVE. The tally stays POSITIVE 2 and NEGATIVE 8. NULL stays 37 and THIN 29.
- `regime_map`: on the printed-not-graded gross basis the dip cell loses its `REPLICATED` mark (q 0.044 to 0.053).

**The row that moves O3.** NVDA 2024-11-26 `bull_call_spread` exited on a day-16 `stop_loss`, set off by a short-leg last print of 34.80 above a closing quote of 30.40/33.65. Capped, it stays open to day 86 and earns +0.680 R. The longer hold changes which later trades the delta cap admits, and O3 swaps MSTR 2025-01-16 for TSM 2025-01-22. The candidate rested on an interval floor of +0.0018, and one exit mark removes it.

- `focus_list` (`FOCUS-BEATS-CARD`) was not recomputed. Its stored report ran 2026-11-26, before the 11-27 re-price, and it was not in the 11-27 suite's re-run set (see that entry). Today's exports give +0.1199, on 193 dates and 318 positions. The report has +0.126, on 190 dates and 310 positions.
- `bear_position_study` (`NO ACTION`) was bounded by arithmetic, not run. Capping cannot make DEMOTE fire: the late half is +0.110 on about 400 rows, and capping moves it by about 0.014 per row at most.
- Not checked: `text_features` (3 in-sample candidates picked from many) and `hedge_timing` (zero survivors).
- `ruin_bound`, checked in a second pass: the cell `N250-F2` holds under both caps, and the guard label does not.
  - The recorded token is `SAFEST ELIGIBLE CELL: N250-F2 G-C`. Under (a) it reads `N250-F2 G-none`. Under (b) it stays `G-C`.
  - The four guard cells of `N250-F2` share one realized walk of 173 positions. Their p95 drawdowns differ by about a dollar in the resample.
  - Under (a) the capped exit timing moves the block length from 60 to 65 sessions. The four cells then tie exactly, and the tie-break picks `G-none`.
  - So the guard label is a tie-break, not evidence for one guard. It already read `G-none` on 2026-10-26.
  - At the $1,000 stop the answer stays `NO CELL MEETS THE BOUNDS` in all three runs.
- `focus_list`, on today's exports only: the token is `FOCUS-BEATS-CARD` from recorded R and under both caps. The gain is +0.1199 recorded, +0.1248 under (a) and +0.1295 under (b). This is not the report of record.
- `pbo_ledger` could not be reproduced to printed precision on today's exports, so no sensitivity is reported for the account-sizing headline.
- No graded v4 A/B-versus-C tier contrast exists (`v4_bridge` prints `LADDER UNVALIDATED`), so the Tier C cells in `regime_map` stand in as the tier-gate evidence on v4.

These are unregistered sensitivities. The registered verdicts stand. O3 should bear no weight until the exit-mark rule is ruled on (next-steps item 22).

### The exit-mark options side by side: no option is free, and none clearly gives a better mark

Every option moves the tier mean by 0.011 R or less, and every one changes the exit of 30 to 94 rows per tier. The relative-width rescue (R10) swaps one imperfect mark for a slightly different one, so the data do not show it is a better mark. Post-hoc and unregistered, read-only: a recompute on rebuilt marks with production's own exit scan, not a re-simulation. K reproduces the recorded exit on 1049 of 1051 Results rows. It does so on 987 of 988 Proxy rows.

Variants on the v4 book, closed rows, Results/exact and Proxy/strike_expiry_tweak tiers. K keeps the rule. C caps a `Latest` mark to that day's closing bid and ask. R10 rescues a quote from junk when its relative spread is 10% or less. R5 and R15 use 5% and 15%, and appear in the bullets below.

| Option | Tier mean R change (Results / Proxy) | Rows changing exit | Rows moving over 0.20 R | Print-triggered stops | `Latest` outside quote | NVDA row |
|---|---|---|---|---|---|---|
| K | 0 / 0 | 0 / 0 | 0 / 0 | 45 / 73 | 3.2% / 3.2% | stopped, day 16 |
| C | +0.0006 / +0.0021 | 31 / 30 | 17 / 18 | 33 / 65 | 3.2% / 3.2% | runs, day 86 |
| R10 | +0.0069 / +0.0080 | 74 / 89 | 37 / 52 | 13 / 30 | 0.9% / 1.0% | stopped, day 16 |
| R10+C | +0.0054 / +0.0110 | 79 / 94 | 41 / 55 | 13 / 29 | 0.9% / 1.0% | runs, day 86 |

- Print-triggered means the $1,000 stop fired on a day when all-closing-mid marks would not have breached it. The totals are 237 Results and 232 Proxy stops.
- `Latest` outside quote is the share of path leg-days marked at such a print. The class table shows C unchanged from K. Under R10 the closing-mid share rises from about 68% to about 74-75%.
- Rows changing the sign of R (Results / Proxy): C 2 / 8.
- The same count under R10 is 8 / 22.
- R5 gives +0.0044 / +0.0070 on the tier mean.
- R15 gives +0.0108 / +0.0053, so the Proxy gain is not monotone in the threshold.
- The NVDA 2024-11-26 `bull_call_spread` row decided the `selection_order` O3 candidate. K, R5 and R10 leave it stopped on day 16. C, R15 and R10+C let it run to day 86. So O3 depends on whether the cap is applied, and the 10% relative rule alone does not change it.

**Mark quality.** On the 13,088 leg-days R10 rescues, the closing mid is not clearly better than the `Latest` it replaces.

- The spread of the one-day change differs by under 1% (0.1692 for `Latest`, 0.1682 for the mid).
- The mid is nearer the next session's mid on 50.9% of leg-days.
- The next mid moves about a third of the way toward `Latest` (slope +0.33, standard error 0.04; +0.31 when `Latest` is outside the quote).
- Inferred reading: `Latest` is not pure noise, and R10 swaps one imperfect mark for a slightly different one.

**Reach.** C touches `junk_day_mark` and its callers. The R variants change `_is_junk_quote`, which about ten research modules import. They also change entry fills: a sold leg that is junk at entry fills at its bid today, and fills at the closing mid once rescued. Under R10 that is 66 Results and 72 Proxy rows. The rough extra tier-mean effect is +0.004 and +0.010, which the table leaves out.

**Cost.** Every non-K option needs the code change with tests, a `--redo` re-price of the v4 book (snapshot first, AC power, no other writer) and a full suite re-run. v3 is frozen and out of scope.

**Limits.** Entry fills, max loss and costs are held fixed. The figures are one recompute on one era, not a forward test.

No option is recommended here. The operator rules (next-steps item 22).

## 2026-11-27 — four mechanical rules off the picks: none ships

Nothing ships. Two rules have a verdict and neither clears its bar. Two have no
verdict yet: one waits for a price bar and one waits for a leg fetch.

The operator asked for fresh mechanisms that use neither the picks nor the flow
layer. The four were chosen on 2026-11-27 and accepted on their defaults. Each
registration passed a fresh second reader before any outcome existed.

| Study | Rule | Verdict |
|---|---|---|
| [`multi_asset_trend`](study-results/f4_deployment/multi_asset_trend.md) | monthly 12-month trend on nine ETFs | `PBO-VETO` |
| [`spy_put_write`](study-results/f3_structure/spy_put_write.md) | weekly SPY put credit spread | `NULL`, `ARM H` `NO-ALPHA` |
| [`calendar_drift`](study-results/f1_selection/signal/calendar_drift.md) | pre-FOMC day and turn of the month on SPY | none: refused at `GE` |
| [`vol_expansion_long_vol`](study-results/f3_structure/vol_expansion_long_vol.md) | SPY straddle and 1x2 after an `E-VOL` onset | `NULL` straddle and call backspread, `CONTRARY` put backspread (`NULL` with two exit marks inside the closing quote) |

### Why these four

The option cache covers 2022 to 2026, which is one bull tape. Every study on it
is short of power, and a gain there reads as beta. So two of the four are graded
on long price histories, where shares are an acceptable result.

The sibling desk in `agent-trading` was read first. It holds 87 research notes
and 45 rejections, across credit spreads, condors, strangles, covered calls and
debit spreads. It runs no strategy today. One of its lessons is reused here:
split any apparent edge into beta and residual before accepting it.

### `multi_asset_trend`: a shallower drawdown, mostly from holding less; timing not shown

The headline cell is `TB-12-EW` against `EW-9`, at 5 bp a side. `EW-9` is the nine ETFs at equal weight, rebalanced at every execution close.

The drawdown cut is not evidence of timing: a static 45% mix gets most of it ([Findings](#drawdown-tests-on-the-two-trend-studies-holding-less-passes-them)). The selection is not shown either.

| Window | Sharpe | Max drawdown | CAGR |
|---|---|---|---|
| Discovery, 2007-03 to 2016-12 | 0.638 vs 0.484 | 10.1% vs 33.1% | 4.95% vs 5.70% |
| Holdout, 2017-01 to 2026-08 | 0.950 vs 0.763 | 6.9% vs 20.0% | 8.55% vs 10.59% |

- The holdout drawdown difference counts: +0.131, CI [+0.021, +0.235].
- The holdout Sharpe difference does not: +0.187, CI [−0.165, +0.491].
- In-sample PBO is 0.746, above the 0.50 veto line. The verdict is `PBO-VETO`.
- The rule gave up about 2 points of CAGR a year in the holdout. Beta is 0.45.
- Each window holds exactly two benchmark drawdowns, which is the floor.
- The options arm priced 36 of 191 trades. It is descriptive and too thin to read.
- The forward read starts 2026-12 and needs 36 months.

One build ruling needs the operator's eye. Gate GB refused on DBC's adjustment
ratio, which jumped 5.34% on 2024-12-23. The dividend feed lists a distribution
that implies the same jump. The ruling passes a jump above 5% only when the feed
implies it within 0.1 points. The stricter choice is to leave the study `REFUSED`.

#### Post-run review (unregistered)

Every graded figure was rebuilt, and the verdict `PBO-VETO` stands as printed. An independent reader rebuilt them in plain pandas without the module's functions. They match to the printed precision, including the bootstrap intervals and PBO 0.746.

- There is no lookahead. With no execution delay the holdout dMDD is +0.131, and with a two-session delay it is +0.122.
- PBO ranks the 12 cells by Sharpe, while the counted statistic is drawdown. The veto says the grid's Sharpe ranking is noise. It does not say the drawdown cut is overfit.
- The headline cell was fixed in advance. All 12 cells have a holdout dMDD lower bound above zero, from +0.021 to +0.043.
- The benchmark is rebalanced to equal weight at every execution close, as registered. "Buy-and-hold" is the wrong name for it.
- The stored report predates the commit: a dirty tree and a `<first month>` placeholder in the header. The numbers are unaffected.

DBC ruling:

- The 2024-12-23 jump is a real cash distribution. The raw close fell 5.0% while the adjusted close moved +0.08%.
- The raw close went from 22.02 to 20.92.
- The coded check is circular on yfinance data, because yfinance builds the adjusted close from the same dividend feed. It cannot fail.
- Treating that row as a fake dividend moves the holdout dSharpe by 0.003 and the dMDD by 0.000.
- A non-circular check is being added to the gate by another agent. The check is that the adjusted return on the ex-date is near zero.
- Dropping DBC from rule and benchmark gives eight assets, with these holdout figures:

| Measure | Eight assets |
|---|---|
| dSharpe | +0.129 [-0.188, +0.415] |
| dMDD | +0.165 [+0.018, +0.248] |
| PBO | 0.639 |

- Discovery then holds one drawdown episode, below the floor of two. The eight-asset word would be `UNDERPOWERED`, not `PBO-VETO`.
- The second discovery episode is only 11.4% deep, so the floor sits on a knife edge.

Options arm:

- The arm has no DTE band. The earliest cached SPY third-Friday expiry is 2022-03-18, so every 2007-2020 entry picks it.
- Both strikes then collapse. The 136 "strikes coincide" cases are really "no expiry near 65 DTE".
- Thirteen of the 36 priced trades are verticals of 107 to 472 DTE, pooled into the printed mean.
- The arm grades nothing. The honest coverage figure is "from the first cached SPY expiry: 22/41".

### `spy_put_write`: a beta trade with nothing left over

The window is signal weeks 2022-01-31 to 2026-10-26. The primary cell priced 232
trades on 55 monthly cycles.

- `ARM Z` is `NULL`: cycle-mean R +0.019, CI [−0.072, +0.095].
- Dropping 2024's cycles turns the mean to −0.004.
- `ARM H` is `NO-ALPHA`: alpha −0.034 a month, CI [−0.069, +0.000]. Beta is 4.49.
- That alpha is per $25,000 of reference capital, about −$853 a month.
- PBO is 0.829. No other cell shows an edge.
- One lot never fits the $1,000 stop. The median max loss is $4,398.

The sample leans favourable. Thirteen 2026 weeks are unpriced, mostly the October
and November expiries. On those weeks SPY fell 2.4% from fill to expiry. On the
30 priced 2026 weeks it rose 1.1%.

`index_vrp` closed short index vol as a hedge. This study closes the other half:
on these quotes the put spread does not pay beyond its beta.

#### Post-run review (unregistered)

Numbers confirmed; the cycle-mean is about zero once the uncached November 2026 cycle is
counted; `NULL` stands. This review was not registered and changes no verdict.

- Rebuild: all 232 primary entries were rebuilt from the raw quote files with separate code.
  Expiry, strikes, fill date, credit, max loss and R match. Cycle-mean R is +0.0194, CI
  [-0.0710, +0.0947]. ARM H alpha is -0.03414 and beta 4.4943. PBO 0.829 reproduces.
- The cache holes are not neutral. Two in-window cycles have no priced trade: 2026-11-20 (5
  weekly entries) and 2026-10-16 (4 entries). SPY fell 9.7% to 11.5% from those fills to the
  11-20 expiry, so every planned spread there settles within $0.20 of full width.
- Counting the 11-20 cycle at about -1 R moves the cycle-mean from +0.0194 to +0.0012. Its
  credits are estimated at the 2026 median of 0.157 of width, not quoted.
- Two winning weeks are also unpriced (2024-08-05, 2026-03-30). The verdict is `NULL` either way.
- ARM H months stop at 2026-08, so the October-November fall is in neither arm.
- Reading ARM H: alpha is per $25,000 of reference capital, not R. Beta 4.49 is not a units
  error: about 4.65 spreads are open at a month-end, each worth about 45 SPY shares. At a
  $100,000 reference, beta is about 1.12.
- Short gamma shows. The slope is 5.50 in down months (n 19). It is 3.37 in up months (n 35).
- The comparator is SPY levered 4.49 times with no financing cost, as registered. With the
  T-bill rate charged, alpha is -0.019. With dividends added too, it is -0.024 [-0.059,
  +0.010]. Do not quote -0.034 as the cost against SPY without this.
- `NO-ALPHA` is borderline: the interval's upper bound is +0.00043, and one bootstrap seed in
  20 prints `NEGATIVE-ALPHA`. The financing-adjusted reading moves away from zero.
- Power: a true cycle-mean R of +0.05 is detected about 22% of the time.
  A true +0.10 is detected about 65%. About +0.12 is needed for 80%. The test rules out a cycle-mean above about +0.095. It cannot
  tell a small positive edge from zero.
- PBO 0.829 is not near-identical cells (median cross-cell correlation 0.53).
- The likely cause is rank reversal by regime. Target exits lead in 2022 and 2025. Hold exits
  lead in 2023, 2024 and 2026. PBO does not enter a `NULL`.
- Two entries filled the short leg at its bid under the junk-quote rule (2024-07-29,
  2025-02-03), as registered. The trades file has no column that shows it.
- Test gaps (closed by another agent): the monthly mark-to-market series behind ARM H, the
  cycle as the bootstrap unit, and the D+1 wiring in the pick step.
- Run of record: the stored report ran on a dirty tree, but the code behind it is committed.
  A rerun would re-pick strikes, because the 2026-11-27 fetch added $1-strike SPY contracts
  (the same cause moved four descriptive option trades in `multi_asset_trend`). Do not rerun
  without saying so.

Size, plain fact, with the short strike at spot. The primary cell's max loss per lot has median
$4,398 and minimum $2,330. No recommendation.

| Spread width | Weeks that fit a $1,000 stop |
|---|---|
| $10 | 100% of 230 (median max loss $682, max $866) |
| $15 | 29% |
| $20 or wider | never |

### `calendar_drift`: built, no verdict

Gate `GE` requires SPY closes through the registration date, 2026-11-27. The
fetch ended at 2026-11-25, so the run refused before any return was computed.
The rerun is owed after the 2026-11-30 US close, the first session after the registration date. GE now requires that session, so the graded sets are final on the first run.

A pre-run review on simulated returns found the test correctly sized, with a gross rejection rate near 5.5% at a nominal 5% and no p-value floor.
Its power is about 0.80 for a pre-FOMC effect of 40 bp a day and for a turn-of-month effect of 15 bp a day.
At 20 bp a day the pre-FOMC power is about 0.21. At 10 bp a day the turn-of-month power is about 0.36. The review added the build rulings before any outcome.

`config/fomc-history.yml` holds 234 scheduled decision days from 1994 to 2023-05.
It was committed before any price was downloaded. 2020 is the one year with seven.

### `vol_expansion_long_vol`: the put backspread's loss rests on two exit marks; the other two are noise

The long straddle and the call backspread print `NULL`. The put backspread prints `CONTRARY`: it lost money after a SPY `E-VOL` onset. Nothing ships.

The window is in-sample onset dates 2022-03-01 to 2026-09-22: 28 onsets and 175 calm weeks. The headline cell is a 5-session hold on a monthly expiry near 30 DTE. All 12 cells priced 28 of 28 onsets. One calm-week put-backspread entry dropped as `no_entry_quote`, so that control has n 174.

| Arm | n | meanR | CI95 | Gain vs calm weeks | Verdict |
|---|---|---|---|---|---|
| `ARM S`, long ATM straddle | 28 | -0.018 | [-0.095, +0.108] | -0.006 [-0.087, +0.122] | `NULL` |
| `ARM BC`, call 1x2 backspread | 28 | +0.009 | [-0.057, +0.077] | +0.023 [-0.047, +0.094] | `NULL` |
| `ARM BP`, put 1x2 backspread | 28 | -0.043 | [-0.072, -0.015] | -0.039 [-0.069, -0.008] | `CONTRARY` |

- `ARM BP` clears Holm correction: p 0.0102 on the arm, 0.0456 on the gain.
- PBO over the 12 cells is 0.572, above the 0.50 bar. It bars promotion of all three arms.
- The forward read starts with onsets from 2026-11-27. None has occurred, so all three arms are `STILL-OPEN`.
- Every verdict line carries the disclosure that VIX direction after 23 in-window onsets was printed before registration.
- The fetch took about 486 SPY contracts from Barchart over six rounds on 2026-11-27.
- A `CONTRARY` long-straddle result is no evidence for selling straddles, because no short side is graded.
- The backspread result says nothing about tail loss beyond five sessions or about margin.

This closes next-steps item 18 as run. Only the forward read remains.

#### Post-run review (unregistered)

The put backspread's `CONTRARY` rests on two off-clock exit marks. It reads `NULL` when they are kept inside the closing quote. The registered word `CONTRARY` stays the verdict of record, and it must not be cited without this line. Any revisit is a new registration.

An independent review re-priced all 608 headline trades (84 onset, 524 calm) from the raw cache files with separate code. There were 0 mismatches, and the statistics and PBO 0.5723 reproduce. Calm weeks are defined looking back only, so there is no lookahead.

Two `ARM BP` exit marks are intraday `Latest` prints outside that day's closing bid and ask. Both sit on legs whose quote was wider than twice the legacy Cboe width for that bid (about $2 for a bid of $20 or more), so the junk rule marked them at `Latest`. The trade's other leg was marked at its closing mid, so one exit mixes two clocks. Both marks go against `ARM BP`.

- Onset 2025-03-31, exit 2025-04-08: the long 533 put was marked at 34.00. The closing bid was 41.18, and 34.00 is below intrinsic.
- Onset 2025-02-24, exit 2025-03-04: the short 594 put was marked at 21.00. The closing ask was 19.87.

| `ARM BP` exit mark | meanR | CI95 | Verdict |
|---|---|---|---|
| As run | -0.043 | [-0.072, -0.015] | `CONTRARY` |
| `Latest` kept inside bid and ask | -0.022 | [-0.067, +0.046] | `NULL` |
| Liquidation side | -0.022 | [-0.067, +0.046] | `NULL` |
| Closing mid | -0.014 | [-0.064, +0.068] | `NULL` |

- Under the bid and ask cap the gain against calm weeks is -0.018, Holm p 1.0.
- `ARM S` and `ARM BC` stay `NULL` under every mark.
- `ARM BP` lost on 21 of 28 onsets, about $103 a unit over five sessions. That is about 10% of the short put's premium. Calm weeks averaged about $12.5.
- Twenty-eight calm entries have an `E-VOL` day inside their hold. This understates the `ARM S` and `ARM BC` gains by about 0.012 and 0.028. It does not create `ARM BP`'s result: against truly calm weeks its gain is -0.045, not -0.039.
- One calm `ARM BP` entry (2026-07-06) dropped as `no_entry_quote`. Its cache file `SPY_20260821_710.00P.csv` ends 2026-06-12. The await gate does not check that a file reaches the fill and exit dates, so "fetch plan 0" does not prove full coverage. One trade of 175 is affected.
- `backtests/study_output/vol_expansion_long_vol-latest.txt` predates the print-order change. Its numbers are unaffected.

The off-clock exit mark comes from the shared junk-quote rule in `scripts/backtest/simulate.py`. A quote is junk if the bid is 0 or less, if ask minus bid exceeds the mid, or if ask minus bid exceeds twice the legacy Cboe width for that bid ($0.50 under $2, $0.80 under $5, $1.00 under $10, $1.60 under $20, $2.00 at $20 and above). Since 2026-10-23 an entry never uses `Latest`: a junk bought leg with a bid fills at the closing mid, a junk sold leg at its bid, and a bought leg with no bid is refused. There is no separate exit pricing. The exit fill is the same daily mark the stop and target rules scan, and `junk_day_mark` gives a junk leg that day's `Latest` when it traded. Deep in-the-money legs on big-move days are wide, so the main book may carry the same marks. The main-book census below measured it. Changing the rule is the operator's call and needs a re-price: next-steps item 22.

### What this adds to the programme's picture

- Shares-based trend is the one rule here with a measured benefit, and it is a
  drawdown benefit paid for in return.
- Selling SPY puts adds leverage to SPY and nothing else.
- The move to mechanical rules still has no rule that beats holding the index.

## 2026-11-27 — re-price, partial-bar strip, and the full suite on the unsealed dates

**The suite now runs clean on a repaired book, and the picks still show no edge.** All 61 studies
exit 0 and pass their own self-checks. `prompt_eval`, `book` and `focus_list` were not re-run.
One new in-sample `CANDIDATE` printed (`selection_order` O3). The reason for one retired rule
weakened (`bear_position_study`). Five studies still wait on option legs.

### What was wrong with the book

- **Partial bars priced as closes.** A cache file fetched during the US session ends in a
  partial bar for that day. The backtest priced it as a close. Commit 49ea5c9 judges sessions in
  ET and treats a bar as final only after 16:15 ET.
- **3,744 cache files still held such a bar.** The studies read the cache directly, so they
  disagreed with the fixed backtest. The bars were stripped in place. The originals are in
  `backtests/run_logs/partial_bar_originals-20261127.tar.gz` and in the 10:00 cache push.
- **Rows priced before a refetch.** Re-pricing one date refetched contracts that rows on other
  dates share. Those rows went stale.

### What was re-priced

| Step | Rows |
|---|---|
| `--redo` on BacktestResults | 37 dates |
| `--redo` on BacktestProxy | 24 dates |
| Cache-only stale re-price after the strip | 12 results rows; 9 proxy rows replaced, 3 added |
| Forced cache-only proxy `--redo` | 2026-08-14, 09-15, 11-25 |

The self-check gates now pass, with none loosened:

| Gate | Result |
|---|---|
| `narrow_to_fit` GN3 | 591 of 591 rows reproduce |
| `hedge_structure` R2 | 2,073 of 2,073 reconstruct |
| `exit_mechanism_study` calibration, debit | 0 HARD of 930 |
| `exit_mechanism_study` calibration, credit | 0 HARD of 281 |
| `exit_mark_clock` G-REPRO | 137 of 137 and 7 of 7 |

Three gaps were found and filed:

- The journal still writes partial bars into the cache ([next-steps 2.34](next-steps.md#234-partial-bars-still-enter-the-option-cache-from-the-journal--open-filed-2026-11-27)).
- The proxy's stale check misses a nearer strike ([2.35](next-steps.md#235-the-proxys-stale-check-misses-a-nearer-strike--open-filed-2026-11-27)).
- `macro_event_study` refused on a short FOMC minutes calendar until two 2026 dates were
  added ([2.36](next-steps.md#236-the-fomc-minutes-calendar-needs-a-top-up-every-six-weeks--standing-filed-2026-11-27)).

### Verdicts that moved

Compared with the pre-unseal reports and the first post-unseal pass. Causes: F is forward data
and a larger book; R is today's re-price and strip.

| Study | Before | Now | Cause |
|---|---|---|---|
| `selection_order` | `ORDERING-IS-NOISE` | `ORDERING-MATTERS — O3 clears all seven. CANDIDATE, NOT a ship` | F |
| `bear_position_study` | `DEMOTE TO VETO` | `NO ACTION` | F |
| `regime_map` | 3 `REPLICATED` cells | 2; A x below-SMA dropped | F |
| `hedge_timing` | H1-DECLINE `TIMING-CANDIDATE` | `TIMING-CANDIDATE survivors: 0` | F, R |
| `text_features` | 2 `CANDIDATE` | 3: `thesis_len` added | R |
| `volume_signal` | `LIQUIDITY-PROXY` | `NULL — the volume column is CLOSED` | F |
| `adaptive_ladder` forward | `STILL-OPEN` | `NULL` | F |
| `spy_benchmark` | `DOES-NOT-BEAT` | `NOT BUILT — AWAITING SCRAPE` | F |
| `selloff_put_diagonal` | `NO-EDGE (PROVISIONAL)` | `NOT BUILT — AWAITING SCRAPE` | F |
| `staged_exit` | one `REACTIVE-AGAIN` cell | none | R |
| `ruin_bound` | `N250-F2 G-none` | `N250-F2 G-C`, a near tie | R |
| `portfolio_delta` | crashed on a missing delta | `NOISE` | fix 5e94277 |

Notes on the table:

- **`selection_order`:** the paired gain is +0.0744 [+0.0018, +0.1516]. The CI floor sits near
  zero. It passes criterion 7 because the random band's 95th percentile fell
  further than the arm did:

  | | Arm | Band p95 |
  |---|---|---|
  | First pass | +0.0829 | +0.0854 |
  | Now | +0.0744 | +0.0696 |
- **`bear_position_study`:** the ex-window mean is now -0.089 [-0.182, +0.011]. It was -0.306.
- **`thesis_len`:** the cell is `bull_call_spread` Tier B, dR +0.302 [+0.062, +0.537]. It is
  in-sample, picked from many, and needs PBO and a forward grade.

`hedge_sizing`, `exit_from_text` and `ladder_overlay` moved at cell level only. Every other
study's verdict tokens held.

### The dip-date cell

| Read | A x below-SMA, in-sample | A x BEAR, forward |
|---|---|---|
| 2026-10-26 | +0.333, adjusted p 0.029 | n=0 |
| 2026-11-26 | +0.270, adjusted p 0.076 | n=19, -0.591 |
| 2026-11-27 | +0.270 [+0.054, +0.498], adjusted p 0.054, `NULL` | n=20 on 12 dates, -0.603 [-0.690, -0.522], `STILL-OPEN` |

The cell still misses its threshold. The card now stages dip-date size and never goes full size
at once (operator ruling 2026-11-26, commit 943f8dc).

### `bear_arm`

`REVERT CONDITION FIRED` still prints, on condition (c). The 2026 year delta is now -0.0056,
against +0.0050 before the unseal. The rule it guards has been off since 2026-08-24.

### Still waiting on legs

Each fetch exposes the next strikes, so fetch and re-run alternate. Three rounds ran on
2026-11-27, and a fourth for `mechanical_baseline` alone. Most of the rest are unlisted on
Barchart.

| Study | Verdict | Waiting, first pass → now |
|---|---|---|
| `mechanical_baseline` | `NOT BUILT — AWAITING SCRAPE` | 84 → 18 primary trades |
| `mechanical_benchmark` | `NOT BUILT — AWAITING SCRAPE` | v4 M2 38 → 9, M1 6 → 1, M2L 2 → 0 |
| `spy_benchmark` | `NOT BUILT — AWAITING SCRAPE` | 179 → 17 pairs |
| `narrow_to_fit` F3 | `AWAITING SCRAPE` | unpriced 42% → 20%, bar 10% |
| `refuse_floor_forward` F3 | `AWAITING SCRAPE` | unpriced 85% → 43%, bar 10% |

`mechanical_baseline` reached 6 after round 2. Another session's SPY fetch then cached new
strikes, its strike walk picked them, and the count rose to 78 before round 4.

The substitute pool for `narrow_to_fit` is exhausted: the last pass fetched 0 of 1. Its F3
cells cannot grade on this book. `daily_vol_structure` fetches forward legs only once a
`CANDIDATE` prints, so none was fetched.

---

## 2026-11-27 — ticker_regime_move: the per-ticker regime label restates the trend flag

**The play's own regime label cannot be shown to forecast the ticker's stock move.** The
direction test prints `UNDERPOWERED` and the size test prints `NULL`, on v4 and on v3. Nothing
ships, and nothing changes on the deploy card.

_Report: `backtests/study_output/ticker_regime_move-v4-20261127.txt` · record:
[`ticker_regime_move.md`](study-results/f1_selection/regime/ticker_regime_move.md) ·
registration:
[`ticker_regime_move.md`](pre-registrations/f1_selection/regime/ticker_regime_move.md) · code
3d2cae8._

The operator asked for a movement test by regime or signal, on stock prices where the option
route had nothing left. The market-level label was already closed by `market_read`,
`state_map` and `direction_hit`. The per-ticker label had never been tested.

```
>>> ticker_regime_move D (BULL - BEAR, 21d beta-adjusted return, own-trend strata, v4 in-sample): UNDERPOWERED <<<
>>> ticker_regime_move S (E-VOL - other vol, scaled 10d move, v4 in-sample): NULL <<<
>>> ticker_regime_move READ (D): UNDERPOWERED <<<
>>> ticker_regime_move FORWARD (LIVE signal dates after 2026-11-27): D STILL-OPEN, S STILL-OPEN <<<
```

### What was tested

- **D, direction.** BULL-labelled tickers against BEAR-labelled ones, on the 21-session
  return net of beta to SPY. It is read inside own-trend strata, so the label must add to a
  50-close trend flag.
- **S, size.** E-VOL-labelled tickers against other vol tokens, on the 10-session absolute
  move over trailing realised vol.
- Stock closes only. No option price, tier or R is read.

### Results

| Era | Rows / dates | D [95% CI] | D word | S [95% CI] | Holm adj p | S word |
|---|---|---|---|---|---|---|
| v4 | 2,923 / 303 | +3.77 pp [+0.66, +6.38] | `UNDERPOWERED` | +0.102 [+0.010, +0.203] | 0.0572 | `NULL` |
| v3 | 1,314 / 141 | -1.00 pp [-5.45, +2.20] | `UNDERPOWERED` | +0.118 [-0.056, +0.310] | 0.3616 | `NULL` |

**D is ungradable because the label and the trend flag almost never disagree.**

| v4 cell | Rows |
|---|---|
| BULL, above own trend | 1,310 |
| BEAR, below own trend | 483 |
| BULL, below own trend | 50 |
| BEAR, above own trend | 27 |

- The floor is 50 rows per cell, and BEAR above trend holds 27. The floor was fixed before
  any outcome and was not lowered.
- So D's point estimate rests on 77 disagreeing rows. Do not read it as an edge. v3 has the
  opposite sign.
- Without the strata the label shows nothing on v4: D-raw is -0.51 pp [-2.67, +1.68].
- On v3 both D-raw (-2.06 pp) and the trend flag itself (-2.47 pp) lean the wrong way. Names
  in an uptrend did slightly worse. These lines are printed, not graded.

**S is `NULL` by the registered family rule.** Its own interval on v4 sits just above zero
(raw p 0.0286). D enters the Holm family at p = 1, so S needed p under 0.025. v3 does not
replicate it. The effect is also small: E-VOL names moved about a tenth more than their
trailing vol implied.

### What it means

- The per-ticker label is a restatement of the ticker's trend. It carries no separate
  information that this data can detect.
- Do not size or pick on the per-ticker direction label.
- The E-VOL tag is a weak lead at most. It is in-sample and mostly on backfilled labels. It
  waits on the forward read, which uses LIVE labels only.
- The `signal` column cannot be tested as a category: 2,907 of 2,923 rows are tagged `FLOW`.

### Limits

- 2,442 of 2,923 v4 rows carry RETRO labels. The model may have known the path.
- 366 rows left for a missing bar inside the 21-session window, about one in eight.
- The LIVE cut has 3 blocks. Its lines are noise and are not read.

### Second reader

A fresh reader checked the registration before any outcome. Five rulings were folded in:
the beta-adjusted outcome, a split guard that keeps real crashes, a frozen in-sample set,
LIVE-only forward rows, and the `IN-SAMPLE-ONLY` word in place of an in-sample `SUPPORTED`.

### Disagreement log

`study_review` graded the v4 report on 2026-11-27 (two analysts, one validator). The files are
`backtests/study_output/ticker_regime_move-review-*-latest.md`.

- **Agreed:** every gate and every in-sample word. D's floor is not met, S's floor is met, S
  misses the Holm bar, and no `SUPPORTED` prints in-sample.
- **Disagreed, unresolved by the validator:** the two forward floors. With zero forward rows,
  analyst A wrote `NOT EVALUABLE` and analyst B wrote `NOT MET`.
- **Ruling:** this is wording only. The registration prints `STILL-OPEN` until a forward
  floor is met, and both readings give that word. No verdict moves.
- **Defects:** analyst A dropped a colon in one quote and collapsed spacing in two. Analyst B
  named the v3 run as the "next read", which the v4 report does not say. All digits match.

### Also seen today: the `night3-suite` re-run

Another session re-ran the suite on 2026-11-27 (61 studies, `financed_spread` still running
at 16:45). This session only read its reports. It did not update `catalog.py` or
`study-map.md` for those studies; that pass is owed by the suite's owner.

Among the 21 regime, signal and ticker studies, 17 print the catalog's words. Four differ
from the catalog:

| Study | Catalog | Today's report |
|---|---|---|
| `regime_map` | A x below-SMA replicated | `B x RM-RVOL=C-VOL POSITIVE` replicates instead; NEGATIVE cells 1 → 8 |
| `hedge_timing` | `VERDICT H3-GAP: CONTRARY` | `VERDICT H3-GAP: NULL` |
| `adaptive_ladder` | `ADAPTS` | `NULL`, as already logged on 11-26 |
| `macro_event_study` | `SURVIVAL-ARTIFACT` | `G0 REFUSAL`, exit 4: the macro calendar no longer covers the book |

- `exit_mark_clock` exited rc=4 on `G-REPRO: 5/6 = 83.3% (bar 98%) FAIL` on the SECONDARY
  tab. It is a designed refusal, not a crash.
- `hedge_timing` matters most: `H3-GAP: CONTRARY` is the support for the §4 gap-up
  prohibition.
- **A slip to know about.** This session ran `make study-record` with no study name. It
  appended the suite's current reports for 62 other studies to `research/study-results/`.
  The appends are verbatim and append-only, and were left uncommitted for the suite's owner.

### Gradings closed 2026-11-27

Four owed `study_review` gradings ran on the suite's 2026-11-27 reports (next-steps 2.26 to
2.29). No verdict moved. The files are `backtests/study_output/<study>-review-*-latest.md`.

| Study | Verdict that stands | Analysts |
|---|---|---|
| `tail_breach` | `UNDERPOWERED` | agree on every verdict |
| `tail_breach_intraday` | PA `NO-FORECAST`, PB `UNDERPOWERED` | agree on every verdict |
| `tail_rebound` | every arm `NO-EDGE` | agree on every verdict |
| `tail_rebound_etf` | every co-primary `NO-EDGE` | agree on every verdict |

Three things the validators could not settle, none of which touches a verdict:

- **Zero forward rows.** One analyst writes `NOT MET` and the other `NOT EVALUABLE` for a
  forward floor with no rows. Ruling: both mean `STILL-OPEN`, the word the reports print.
- **Two provenance blocks.** The runner's header lists five export files these studies do
  not read. The study's own block lists the real inputs. This is next-steps 2.17, still open.
- **Gates that print a bare `pass`.** `tail_breach_intraday` GX does not show its two
  sub-checks, so a grader cannot confirm them from the report.

One arithmetic check is filed: `tail_breach`'s printed drop counts fall short of the SPY
session count, by 5 rows on Y5 and 1 on Y1.

## 2026-11-26 — seal lifted; suite re-run on the unsealed dates (44 of 63 studies)

**The seal's one read is `UNDERPOWERED` on both tiers, and the seal is lifted.** On the sealed
window the deployed set holds 38 Tier A and 26 Tier B positions, against a floor of 40 per tier.
That leaves a census only ([record](study-results/f4_deployment/holdout_seal.md)). The operator
approved the lift and a full re-grade. `SEAL_LIFTED = "2026-11-26"` (commit 436c8f7).

**The re-run stopped at 44 of 63 studies.** Claude Code killed it when the machine ran low on
memory. Not run yet:
- `financed_spread`, `index_vrp`, `ladder_overlay`, `structure_sweep`
- every f4 study
- every f5 study

`exit_mechanism_study` returned rc=1 under the runner but exits 0 when run directly. It needs a
re-check. All 46 available reports are recorded in `study-results/`.

### What moved

| Study | Before | After the lift |
|---|---|---|
| `adaptive_ladder` | forward `STILL-OPEN`, 0 of 30 dates | forward `NULL`: 41 dates, 91 M0 positions |
| `regime_map` | 3 `REPLICATED` cells | 2 cells; A x below-SMA dropped (see below) |
| `regime_map` A x BEAR forward | n=0 | n=19 on 12 dates, meanR -0.591 [-0.678, -0.518], `STILL-OPEN` |
| `text_features` | every feature `NULL` | `invalidation_level` and `trigger_level` `CANDIDATE` |
| `dip_buy` forward | 0 of 30 dates | below arm 14 of 30, above arm 19 of 30; `STILL-OPEN` |
| `baseline_read` forward | 0 dates | 25 dates in 2 blocks; `STILL-OPEN` |
| `mechanical_baseline` | `NO-REPLACEMENT` | `NOT BUILT — AWAITING SCRAPE`, 84 primary trades |
| `mechanical_benchmark` | ARM M1/M2 graded | census only; legs await a fetch |
| `daily_vol_structure` | 144 cells `NULL` | 163 forward trades await a fetch |
| `selloff_put_diagonal` | armed 2026-11-13 | re-armed 2026-11-25 at dd -0.080; forward `STILL-OPEN` |

`exit_drawdown`, `exit_from_text` and `staged_exit` shifted at cell level only. More cells moved
from `UNDERPOWERED` to `NULL`, and no cell reached `CANDIDATE`. `staged_exit` prints
`REACTIVE-AGAIN` once. Of the 44 studies, 32 show no change in their verdict tokens.

### The sizing cell lost its in-sample replication

The card's dip-date full-size rule rests on `regime_map` Tier A on dates when SPY is below its
50-day SMA.

| Read of v4 A x below-SMA | meanR | p |
|---|---|---|
| 2026-10-26 | +0.333 | 0.029 |
| 2026-11-26 | +0.270 | 0.076 |

This is in-sample movement, not forward data. Rows dated before 09-23 that were open in October
have now closed, and they closed worse. The cell now misses the registered threshold, so it is no
longer `REPLICATED`. The v3 side is unchanged at +0.383. Nothing changes on the card without an
operator ruling.

### The two text candidates

- **Both sit in `bear_put_spread` Tier C**, which the card already vetoes as a selection.
- **The contrast is T3 vs T1:**
  - `invalidation_level`: dR +0.303 [+0.158, +0.450], all criteria `PASS`.
  - `trigger_level`: dR +0.288 [+0.137, +0.435], all criteria `PASS`.
- **Both are in-sample candidates** on a book that grew by 235 rows. They need PBO and a forward
  grade before any weight. An earlier text candidate vanished after the one-clock re-price.

## 2026-11-26 — data refresh, seal condition met, two bug fixes

**The holdout seal's condition is now met, and the seal is not lifted.** After the refresh,
`era.seal_census()` returns `priced_dates: 44` against `need: 40`, `condition_met: True` and
`lifted: None`. Lifting it is a code change to `SEAL_LIFTED` plus the one registered read. That
is the operator's call ([holdout_seal](pre-registrations/f4_deployment/holdout_seal.md)).

### What ran

- **Analysis backfill.** AnalysisClaude had nothing for 2026-11-19, 11-23 or 11-25. Each date
  ran on 2026-11-26 through `python3 -m scripts.analysis_pipeline --date D`. These three rows
  were written after the fact, so treat their MARKET labels as retro labels.
- **Daily loop** (`START=2026-11-18`). It finished all eight steps. The backtest simulated 36
  plays, and the proxy ran too. The deploy card is now session 2026-11-25, with analysis one day
  old. The caches were pushed once as `research-caches-20261126-1328`.
- **Exports.** The new exports hold BacktestResults 1,214 rows, BacktestProxy 2,286 rows and
  AnalysisClaude 3,826 rows.

### Bug fixes

- **2.22, `signed_dn`.** A missing delta or underlying now gives `None`, not 0.0.
  - Cap admission keeps the old reading through `signed_dn_or_zero`.
  - On the default config, `account_sim` now leaves out 2 of 308 taken positions.
  - The average delta-notional total rose slightly on both arms, as the table below shows.
  - No P&L, census, taken count or session gross/net figure moved.

  | `account_sim` arm | Taken positions | Avg delta-notional before | After |
  |---|---|---|---|
  | First (308 taken) | 308 | 3,073 | 3,093 |
  | Second (345 taken) | 345 | 2,991 | 3,009 |
- **2.17, fingerprint.** The runner's input list now names the BaselineDaily export, so a fresh
  BaselineDaily export changes the fingerprint. Every study opens one new `study-results` section
  on its next record. The "unversioned" header that 2.17 proposed is not built.
- **Stale verdicts.** `catalog.py` and `study-map.md` now carry the latest verdicts for these
  studies: `mechanical_baseline`, `selloff_put_diagonal`, `daily_vol_structure`, `structure_sweep`,
  `spy_benchmark` (2026-11-10 run, `DOES-NOT-BEAT`) and `ticker_pattern` (P1 `NULL`). The GLD flag
  is gone. `structure_sweep` and `daily_vol_structure` moved from `open` to `null`.

### `bear_arm` re-check

The operator asked for this on 2026-10-27. Clause (c) still fires on 2025 at -0.0014:
`REVERT CONDITION FIRED`. The census prints `n_rows=338 n_dates=181 -> FLOOR MET`. Clauses (a) and
(b) pass, at $+4,869.50 and +0.0895. The failing year is closed data, so new rows can never clear
clause (c). The rule it guards has been off since 2026-08-24 (`structure_exit.enabled` false).

## 2026-11-21 — trend_overlay: a slow trend rule roughly halves drawdown, but not clear of noise

**Faber's 10-month trend rule cut the S&P 500's worst drawdown by about half in both windows, but the bootstrap cannot rule out zero, so it prints `NO-DRAWDOWN-BENEFIT`.** Discovery and holdout agree. The cost was about 1.5 points of CAGR a year, mostly whipsaw. **Nothing ships, and the live net cap stays at 2.50.**

_Report: `backtests/study_output/trend_overlay-latest.txt` · record:
[`trend_overlay.md`](study-results/f4_deployment/trend_overlay.md) · code aee4477 (working tree
clean) · run 2026-11-21 23:17._

_Era: Population A reads unversioned market closes (`^GSPC` from 1948, SPY, `^IRX`), cut at
2026-09-22. Population B reads the v4 book, 279 pre-seal signal dates, with 170 sealed rows
withheld. Forward opens 2026-11-21._

_Graded by two analysts and a validator: every verdict and gate agrees. They split only on
whether PBO is a graded line; the registration says it is not._

**In production.** Nothing changes. `caps.net` stays 2.50 in `config/account-sim.yml` and in the
journal's risk step.

### What was asked

Every earlier trend test asked whether a trend break forecasts returns, and all were null. This
[pre-registration](pre-registrations/f4_deployment/trend_overlay.md) asks the published question
instead: does a slow trend rule, used as a switch to cash, lower the maximum drawdown at about the
same return? The sources are Faber (2007), Moskowitz, Ooi and Pedersen (2012), and Hurst, Ooi and
Pedersen (2017).

The headline rule is [`trend_overlay T-10M`](arm-index.md#trend_overlay): hold the index while the
`^GSPC` month-end close is above its 10-month SMA, else cash at 0%. It trades one session after
the signal and pays 10 bp per switch. A pass needs the 2.5th percentile of the bootstrapped
drawdown cut above zero.

### Result

| Object | Window | MDD long → overlay | ΔMDD [CI] | ΔCAGR | Word |
|---|---|---|---|---|---|
| `T-10M` | discovery 1993–2026, SPY total return | 55.2% → 27.9% | +0.273 [−0.009, +0.457] | −1.53 pts | `NO-DRAWDOWN-BENEFIT` |
| `T-10M` | holdout 1950–1992, `^GSPC` price | 48.2% → 33.2% | +0.150 [−0.042, +0.335] | −1.38 pts | `NO-DRAWDOWN-BENEFIT` |
| `T-200D` | discovery | 55.2% → 25.6% | +0.296 [−0.030, +0.443] | −2.78 pts | not graded |
| `T-200D` | holdout | 48.2% → 19.0% | +0.292 [+0.026, +0.390] | −0.73 pts | not graded |
| `T-12M` | discovery | 55.2% → 33.7% | +0.215 [−0.042, +0.410] | −1.26 pts | not graded |

- **The shape is the published one.** Calmar (CAGR over maximum drawdown) rose in both windows:
  0.197 to 0.336 in discovery. In holdout it rose from 0.164 to 0.196. The rule held cash about a
  quarter to a third of the time.
- **The interval is the problem.** Both lower bounds sit just below zero. One drawdown figure is a
  noisy order statistic, and four or seven bear markets do not pin it down.
- **Two printed-only lines would have passed.** Discovery with T-bill cash and discovery with a
  504-session block both clear zero. Neither re-grades the headline.
- **PBO is 0.828 in discovery and 0.261 in holdout.** The three rules swap places between
  halves, so no "best rule" claim is allowed. With three rules the noise baseline is about 0.67.

### Where the savings and the cost come from

| Episode (long falls 20%+) | Long depth | `T-10M` drawdown | Saved, peak to trough | Saved, peak to recovery |
|---|---|---|---|---|
| 2000-03 → 2002-10 | 47.5% | 12.4% | +0.533 | +0.332 |
| 2007-10 → 2009-03 | 55.2% | 17.8% | +0.744 | +0.205 |
| 2020-02 → 2020-03 | 33.7% | 12.4% | +0.320 | +0.004 |
| 2022-01 → 2022-10 | 24.5% | 27.9% | +0.084 | −0.213 |
| 1987-08 → 1987-12 (holdout) | 33.5% | 33.2% | +0.132 | −0.063 |

Savings are in log points against the long position.

- **Long bears paid.** The slow, grinding bear markets are where the rule earns its keep: the
  dot-com bust, the financial crisis, and 1973–74 in the holdout.
- **Fast crashes did not.** The rule was still in for October 1987 and late for the 2022 low.
- **Whipsaw is the price.** Short OUT spells that re-entered within a quarter cost about 3.1
  points a year in discovery. In holdout they cost 2.3 points a year.

| Window | Whipsaw spells | Whipsaw cost, log points a year | Given up outside every episode, log points |
|---|---|---|---|
| Discovery | 16 | −0.031 | −0.794 |
| Holdout | 19 | −0.023 | −0.702 |

### Population B, the book's net cap

`B-SWITCH` cuts the net cap to 1.00 on entries while `T-10M` is OUT. Too few signal dates fell
under it: 15, against a floor of 20. They sit in two spells, April–May 2025 and March–April 2026.
So it prints `UNDERPOWERED` and concludes nothing.

The census points the other way from Population A. The switch took 10 fewer positions, made
$14,120 less and deepened the realised drawdown by $4,572. The refused entries were dip entries
that later paid, which matches the [`dip_buy`](study-results/f1_selection/regime/dip_buy.md) lead.
`account_sim`'s artifacts were byte-identical after the run (gate GA), and gate GW showed the
wrapper is neutral.

### What this means

For an index holder, the rule behaved as published: shallower worst drawdown, a modest return
cost, paid for in whipsaw. The study cannot call that cut clear of noise at the registered bar.

For the live book, nothing supports a trend-keyed net cap. The only in-sample read is too thin and
leans against it, because the book's below-trend entries were dips that recovered.

**Caveats.** `^IRX` has no close on 28 discovery sessions; those earn 0% in the T-bill line, and
the report's note blames pre-1960 dates. Holdout returns are price-only.

**Next.** No new item in [`next-steps.md`](next-steps.md). The forward read waits for a forward
20% bear market or the 2029-11-21 sunset.

---

## 2026-11-21 — signal_call_calendar: no edge after a bear or extreme-vol signal

**A SPY call calendar opened after a mechanical BEAR or E-VOL signal did not pay in 2022-02-01 to 2026-09-22.** Both arms print `NULL`, and neither beat the same calendar opened on a calm day. The put spread (`state_map` Q4) and this calendar are two structures on one signal set, and neither pays. **No third structure should go on these signals without a new pre-registered reason. Nothing ships.**

_Report: `backtests/study_output/signal_call_calendar-latest.txt` · record:
[`signal_call_calendar.md`](study-results/f1_selection/regime/signal_call_calendar.md) · code e5e0e3c
(working tree clean) · run 2026-11-21 20:24._

_Era: current (v4 bare exports). Inputs: unversioned market closes and option quotes, in-sample
signal dates 2022-02-01 to 2026-09-22, forward from 2026-11-21._

_Graded by two analysts and a validator: both arms `NULL`, no disagreement._

**In production.** Nothing changes. The study opens a forward watch only: the first forward run
that prints a word other than `STILL-OPEN` is the verdict of record.

### What was asked

After a mechanical BEAR or E-VOL onset, does a SPY call calendar pay net of commission, and does
it pay more than the same calendar opened on a calm day? The calendar sells a near monthly call
and buys the same strike a month further out, near spot, and
exits at the earlier of 21 sessions and the short expiry. The settings are in the registration.

### Result

**Verdict.**
`>>> signal_call_calendar K-BEAR (call calendar after S-BEAR, 1.03 strike, 30/60 DTE, 21 sessions or short expiry, 2022-02-01 to 2026-09-22): NULL <<<`
and the same line for `K-EVOL`, each tagged `selection fragile`.
`>>> signal_call_calendar PBO: 0.334 <<<`.

| Arm | Calendars priced | Mean R [CI] | Gain over calm days [CI] | Holm p (mean, gain) |
|---|---|---|---|---|
| K-BEAR | 13 | +0.004 [-0.347, +0.358] | -0.171 [-0.576, +0.240] | 0.9834, 0.8468 |
| K-EVOL | 22 | +0.118 [-0.165, +0.403] | -0.057 [-0.398, +0.294] | 0.8204, 0.8468 |
| CALM | 122 | +0.175 [-0.023, +0.374] | n/a | n/a |

- **Both gains are negative.** The calm-day calendar earned more than either signal arm, and no
  Holm p is below 0.8.
- **The intervals are wide.** The half-widths are 0.353 and 0.284, so this is a null on thin
  samples, not proof of no effect.
- **Forward.** Both arms print `STILL-OPEN` with 0 clusters, against a floor of 10.

### What the printed-only tables show

No verdict reads these.

- **The calendar is a direction bet here.** In every arm, including CALM, R is positive when SPY
  rose over the hold (about +0.5) and negative when it was flat or down (about -0.55). The
  calendar did not harvest a vol crush after the signal.
- **VIX above VIX3M is too rare to read.** Only 1 K-BEAR and 4 K-EVOL entries had it.
- **The short leg often expired first.** It did so in 30 to 50% of exits, in every arm.

### Data notes

- `long_strike_unlisted` dropped calm entries, mostly in 2024 to 2026, and a few K-EVOL entries.
  The counts are in the report.
- The fetch took seven rounds, because the nearest-listed walk moved after
  each round. The caches were pushed to Drive once (`research-caches-20261121-2013`).

### What this means

The signal set has now had two structures, a put spread and a call calendar, and neither shows an
edge. Further structures on the same onsets would be a third look at one sample. Any new one needs
its own pre-registered reason, and the forward read is the only clean test left.

## 2026-11-21 — state_map: no market state warned before a top

**No state variable warned before an 8% SPY sell-off in 2016–2026.** The VIX and trend flags
turn on while the fall is under way, not before the top. Once the mechanical BEAR or E-VOL
state prints, SPY did not keep falling on average. So the labels describe a fall in progress;
they do not time an entry or an exit. **Nothing ships.**

_Report: `backtests/study_output/state_map-latest.txt` (v4) and
`state_map-v3-20261121.txt` (Q5 only) · record:
[`state_map.md`](study-results/f1_selection/regime/state_map.md) · code 744433f (working
tree dirty) · run 2026-11-21 16:11._

_Inputs: Q1–Q4 read unversioned market closes to 2026-11-20. Q5 read the v4 exports of
2026-11-21 13:06._

_Windows: discovery to 2015-12-31, test 2016-01-01 to 2026-09-22, forward from 2026-11-21._

_Graded by `study_review` 2026-11-21: no grader disagrees with a printed verdict
([Grading](#state_map-grading))._

**In production.** Nothing changes. The deployed rules stay as they are, and no entry, exit or
hedge trigger comes out of these flags.

### What was asked

The operator asked whether the bear and extreme-vol states could have been caught early.

- **Q2.** Does any of nine state variables turn on more often in the 10 sessions before the
  top of an 8% fall than on matched calm days?
- **Q3.** After the mechanical BEAR or E-VOL state first prints, does SPY keep falling?

### Q2: the variables confirm the fall, they do not precede the top

**Verdict.** `>>> state_map Q2 READ (state variables before E-DD8 onsets, 10-session lead,
test 2016-01-01 to 2026-09-22): COINCIDENT <<<`. The test window holds 10 closed `E-DD8`
episodes, exactly the floor of 10.

| Candidate | Lead lift [CI] | Coincident lift [CI] | Word |
|---|---|---|---|
| C1 VIX >= 20 | -0.90 [-15.55, +15.85] | +25.72 [+10.44, +39.52] | `COINCIDENT` |
| C2 VIX 252-day percentile >= 0.80 | -3.44 [-8.87, +2.61] | +36.39 [+18.17, +54.54] | `COINCIDENT` |
| C3 VIX up >= 25% in 5 sessions | -4.05 [-5.57, -1.95] | +20.21 [+8.70, +34.27] | `COINCIDENT` |
| C4 VIX > VIX3M | -1.62 [-2.53, -0.79] | +19.81 [+7.74, +33.08] | `COINCIDENT` |
| C5 SPY < 50-day SMA | -10.14 [-14.74, -5.64] | +35.57 [+21.46, +48.04] | `NO-FORECAST` |
| C6 SPY < 200-day SMA | +3.85 [-7.11, +22.14] | +13.31 [+0.64, +31.55] | `NO-FORECAST` |
| C7 SPY < its close 20 sessions ago | -15.11 [-22.32, -5.71] | +37.17 [+24.86, +48.79] | `NO-FORECAST` |
| C8 21-session realised vol > VIX | +0.40 [-7.46, +11.37] | -4.51 [-6.67, -2.67] | `NO-FORECAST` |
| C9 HYG/IEF down > 1% in 20 sessions | -2.23 [-13.63, +15.16] | +13.26 [-8.32, +37.33] | `NO-FORECAST` |

Lifts are percentage points of sessions. C5 to C7 print `COINCIDENT (mechanical)` beside the
word, because a price-trend flag is true after a fall by construction.

- **No candidate leads.** No lead-lift CI sits above 0.
- **Four lead less than calm days.** C3, C4, C5 and C7 have lead lifts significantly below 0.
  The tops came from calmer-than-average VIX: the lead windows held no `Extreme` sessions.
- **Selection is fragile.** `Q2 PBO (27 configs, T = 32 years, S = 16): 0.395  -> selection
  fragile`.
- **The other side.** The printed-only G-LEAD table anchors the window on the trigger session
  instead of the top. It is strongly positive for C1 to C5 and C7. The variables are on in the
  sessions before the -8% trigger, which is during the fall.

| G-LEAD, W = 5 | Lift [CI] |
|---|---|
| C5 SPY < 50-day SMA | +59.69 [+39.03, +78.83] |
| C7 SPY < its close 20 sessions ago | +59.07 [+44.93, +73.22] |
| C1 VIX >= 20 | +47.87 [+31.46, +64.38] |

### Q3: after the state prints, SPY did not keep falling

**Verdict.** `>>> state_map Q3 READ (B10: SPY 10 sessions after a mech BEAR onset vs other
days, test 2016-01-01 to 2026-09-22): NULL <<<`. All six cells print `NULL (PBO veto)`, and
`Q3 PBO (6 configs, T = 32, S = 16): 0.603  -> PBO veto`.

| Cell | Onsets | Mean r after onset | D vs other days [CI] |
|---|---|---|---|
| B5 S-BEAR, 5 sessions | 36 | +0.71 | +0.43 [-0.26, +1.09] |
| B10 S-BEAR, 10 sessions | 35 | +0.39 | -0.19 [-1.44, +0.98] |
| B21 S-BEAR, 21 sessions | 35 | +1.04 | -0.18 [-2.29, +1.61] |
| V5 S-EVOL, 5 sessions | 64 | +0.02 | -0.27 [-0.95, +0.35] |
| V10 S-EVOL, 10 sessions | 64 | +0.26 | -0.32 [-1.28, +0.58] |
| V21 S-EVOL, 21 sessions | 64 | +1.10 | -0.13 [-1.58, +1.17] |

The mean return after an onset is positive in every cell, and no cell differs from other days.
This is a null, not proof of no effect: the intervals are wide. The printed "done" table
says the median share of an episode's fall already made at the BEAR entry close was 0.36 for
`E-DD8`. That uses known episode ends, so it is hindsight.

### Q5: the book by market state, descriptive only

Lag bins on v4: `LIVE 124  NEAR 6  RETRO 1740`. So 93% of the rows are labelled after the fact,
and the v3 export has `LIVE 0`. The Q5 tables carry no verdict and no multiple-comparison
correction. One lag-ALL reading, from the real-priced rows on v4:

| Bear rows entered in state | Rows | R [CI] |
|---|---|---|
| BEAR | 108 | -10.80% [-29.48, +8.21] |
| BULL | 207 | -14.51% [-25.51, -3.38] |
| RANGE | 55 | -6.20% [-26.80, +15.56] |

Bear rows have a negative mean R in all three direction states. One cell split by vol reads
positive, and its interval spans 0.

| Cell, real bear rows, lag ALL | Rows | R [CI] |
|---|---|---|
| v4 BEAR/L-VOL | 47 | +4.30% [-24.97, +33.27] |
| v3 BEAR state | 133 | -9.66% [-26.80, +8.97] |

### Q4 and the forward read

- **Q4 is `AWAITING SCRAPE`.** 11 contracts are missing, for 10 of 39 onsets. No collector
  script exists for them, so nothing priced.
  _Addendum 2026-11-21 (later): see the Q4 addendum below. Q4 now prints `DESCRIPTIVE`._
- **Forward is `STILL-OPEN`.** `>>> state_map FORWARD (episodes and onsets after 2026-11-20):
  Q2 STILL-OPEN Q3 STILL-OPEN <<<`. The forward count is 0 against a floor of 10 episodes.

### Limits

- **10 episodes, at the floor.** Every Q2 interval is wide, and one episode moves the lift.
- **Case-control design.** The lift compares lead windows with matched calm days. It does not
  test a rule that trades on the flag.
- **Hindsight peak.** An episode's top is known only after the fall, so the lead window is
  anchored on information a trader lacks.
- **PBO is fragile or vetoing.** Q2 is 0.395 and Q3 is 0.603. The Q3 veto is why its cells
  print `NULL (PBO veto)`.
- **Q5 labels are 93% RETRO.** A model that may know what came next wrote them.

### Q4 addendum, 2026-11-21 (later): the put spreads priced, and they decide nothing

**Q4 is descriptive and decides nothing.** After the fetch, all 39 onsets priced and the
verdict line moved from `AWAITING SCRAPE` to `DESCRIPTIVE`. The mean returns are small, change
sign across horizons and carry no interval. No other verdict line moved.

- **Fetch.** `fetch_state_map_legs.py` requested 12 SPY puts in two rounds. The first round took
  11 and exposed one nearer strike (2026-04-17 638P), which the second round took. None was
  unlisted and none errored. Report: `state_map-v4-20261121c.txt`.
- **Priced.** 39 onsets built, none awaiting, none dropped. One onset is cut at horizons 10
  and 21 because the exit falls past the data.
- **Refused.** 0 of 39. Every priced cell lists `unpriced 0`.
- **Flag.** Each cell holds 13 to 25 trades, above the floor of 10, so none prints `THIN`.
  The section title still reads "THIN-flagged"; that is the registered wording, not a result.

```
  >>> state_map Q4 (SPY put spread on Q3 signals, 2022 on): DESCRIPTIVE <<<
  onsets from 2022-02-01: 39; strikes built 39, awaiting a fetch 0, dropped 0 {}
  contracts to fetch: 0
  n_truncated (onsets with D + 1 + h past the data, left out): h 5: 0  h 10: 1  h 21: 1
  commission $0.65 per contract per leg-side; R = P&L over the entry debit
    S-BEAR  h  5  priced  14  unpriced   0 {}  mean R -0.078
    S-BEAR  h 10  priced  13  unpriced   0 {}  mean R +0.115
    S-BEAR  h 21  priced  13  unpriced   0 {}  mean R -0.022
    S-EVOL  h  5  priced  25  unpriced   0 {}  mean R +0.005
    S-EVOL  h 10  priced  25  unpriced   0 {}  mean R +0.167
    S-EVOL  h 21  priced  25  unpriced   0 {}  mean R -0.208
```

### A flaw in the printed TURN-ON table

**The TURN-ON table answers nothing.** It reads `followed 0.000` for every candidate in both
windows, against a base rate of 0.080 (test) and 0.079 (discovery). The zero is a result of
how the table is built, not a finding.

- **Rule.** The registration defines `TURN-ON` as the share of a candidate's turn-ons followed
  by an `E-DD8` trigger within 21 sessions. It says turn-ons inside an exclusion zone are
  "counted separately".
- **Behaviour.** The table counts only turn-ons outside every exclusion zone. A zone starts
  at the onset minus 21 sessions, and a trigger always comes after its onset. A session
  outside every zone therefore cannot have a trigger within 21 sessions after it.
- **Implementation.** `report_other_side` in
  `scripts/backtest_study/f1_selection/regime/state_map.py` filters on `z8[t]` and then
  tests `followed(t)`. The in-zone counts print beside the zero, for example C1: 50 outside
  and 42 inside.
- **Effect.** No verdict reads this table. It was printed only. The registration's
  false-alarm question stays unanswered.
- **Unresolved.** A fix would be a disclosed post-hoc descriptive table that counts the
  in-zone turn-ons. It is not built. It needs the operator's decision
  ([`next-steps.md`](next-steps.md) under *Waiting on the operator*, item 19).

<a id="state_map-grading"></a>
### Grading

`study_review` ran on 2026-11-21 with two analysts and a validator. They found no graded
verdict contradicted by a printed figure, and no misquoted number.

- **The `COINCIDENT` words cannot be checked from the report.** Both analysts rated them
  `NOT EVALUABLE`, because the report prints one Holm p column and it belongs to the lead
  family. The coincident Holm p (m = 6) and the raw p for C5 to C7 are not printed. The
  printed coincident CI lower bounds for C1 to C7 are all above 0.
- **The `LEADS` word is not met on any candidate.** That part both analysts confirmed.
- **Two graders split on small points.** One analyst graded the GB gate MET, the other found
  its VIX half not evaluable. The Q4 gate read `NOT MET` for one and `NOT EVALUABLE` for the
  other. The validator left both unresolved.
- **The report differs from the registration in places.** The printed gap starts on
  2026-09-22, and the registration says 2026-09-23. The "selection fragile" tag sits on the
  PBO line, not beside the words. The Q4 banner reads `AWAITING SCRAPE`, not the template.
- **One count does not reconcile.** The discovery census says 22 `E-DD8` episodes, 19 after
  follow-ons. The printed discovery lift n is 15 or 16 for most candidates. The validator
  could not reconcile them from the report.
- **The tree was dirty at the run.** The header reads `744433f (main, working tree dirty)`.

Re-graded 2026-11-21 on the report with Q4 and the post-hoc table (`state_map-v4-20261121c.txt`).
The graders agree with every printed verdict, and the `COINCIDENT` words now grade `MET`.
They graded Q4 `DESCRIPTIVE` `MET` and did not grade the post-hoc table. Both said the
registered `TURN-ON` table prints `followed 0.000` throughout, and that the registered Q4
per-trade table is not printed. The first-run files are kept with a `-first-run-20261121` suffix.

### Next

- A new item, [`next-steps.md`](next-steps.md) §2.31: Q4 needs the 11 contracts fetched, and
  no collector script exists.
- Waiting on the operator, item 19: whether to build the in-zone TURN-ON table.
- The forward read needs 10 closed episodes after 2026-11-20, so it will take years. The
  current sell-off is excluded from it.

### Addendum 2026-11-21 (later): report gaps closed, and a post-hoc TURN-ON table

**The post-hoc table below was added after the first report had been read, at the operator's
go-ahead; it is descriptive only, has no verdict, no Holm family and no PBO grid, and the
registered TURN-ON table above stays printed as it was.** The registered verdict banner is
byte-identical after the re-run (apart from the git sha and timestamp header). The re-run is
filed as `state_map-v4-20261121b.txt`. The code changed in printing only, and no statistic moved.

**Gap 1: the coincident p-values are now printed.** They are the numbers behind the
`COINCIDENT` words. C5 to C7 are outside the family and print the raw p.

```
C1  coincident Holm p 0.0008 (raw 0.0004, n 10)
C2  coincident Holm p 0.0000 (raw 0.0000, n 10)
C3  coincident Holm p 0.0000 (raw 0.0000, n 10)
C4  coincident Holm p 0.0000 (raw 0.0000, n 10)
C5  coincident raw p 0.0000 (outside the family, n 10)
C6  coincident raw p 0.0326 (outside the family, n 10)
C7  coincident raw p 0.0000 (outside the family, n 10)
C8  coincident Holm p 0.0000 (raw 0.0000, n 10)
C9  coincident Holm p 0.2664 (raw 0.2664, n 10)
```

C8 has a tiny p because its coincident lift is negative (-4.51), so it prints
`NO-FORECAST`, not `COINCIDENT`. C9 has a positive lift and a wide CI, so its p does not clear
0.05.

**Gap 2: the 19 to 16 count reconciles, and it is a registered rule, not a bug.** The
registration says an episode with fewer than 20 control sessions leaves the cell and is
counted. Three of the 19 discovery episodes leave every candidate's cell for that reason. C2
loses one more because its 252-session window is not full. C4 and C9 lose 11 more because
VIX3M starts in 2006 and HYG in 2007.

```
discovery C1  19 -> n 16   missing  0   few_controls  3
discovery C2  19 -> n 15   missing  1   few_controls  3
discovery C4  19 -> n  6   missing 11   few_controls  2
```

The test window loses none: 10 to 10 for every candidate. The printed gap line now starts on
2026-09-23, as the registration says. That was a label only.

**The post-hoc table: a turn-on that precedes a trigger is almost always a fall already under
way, not a warning.** It counts every off-to-on turn-on over all sessions, with no zone
filter, and asks whether an `E-DD8` trigger session follows within 21 sessions. It then splits
the followed turn-ons by whether the turn-on came before the peak or between the peak and the
trigger. Test window, 21 sessions, quoted verbatim from the report:

```
H 21  all sessions: 2674 sessions  followed 213 0.080 [0.070, 0.091]  before peak  69 0.026 [0.020, 0.033]  peak-to-trigger 144 0.054 [0.046, 0.063]
C1        H 21  turn-ons   92  followed  16 0.174 [0.110, 0.264]  before peak   1 0.011 [0.002, 0.059]  peak-to-trigger  15 0.163 [0.101, 0.252]  (VIX >= 20)
C2        H 21  turn-ons   73  followed  13 0.178 [0.107, 0.281]  before peak   2 0.027 [0.008, 0.095]  peak-to-trigger  11 0.151 [0.086, 0.250]  (VIX 252-session percentile >= 0.80)
C3        H 21  turn-ons   92  followed  15 0.163 [0.101, 0.252]  before peak   1 0.011 [0.002, 0.059]  peak-to-trigger  14 0.152 [0.093, 0.239]  (VIX up >= 25% in 5 sessions)
C4        H 21  turn-ons   63  followed  13 0.206 [0.125, 0.322]  before peak   1 0.016 [0.003, 0.085]  peak-to-trigger  12 0.190 [0.112, 0.304]  (VIX > VIX3M)
S-BEAR    H 21  turn-ons   35  followed   8 0.229 [0.121, 0.390]  before peak   0 0.000 [0.000, 0.099]  peak-to-trigger   8 0.229 [0.121, 0.390]  (mech BEAR onset)
S-EVOL    H 21  turn-ons   64  followed  10 0.156 [0.087, 0.264]  before peak   0 0.000 [0.000, 0.057]  peak-to-trigger  10 0.156 [0.087, 0.264]  (E-VOL onset)
S-BEAR200 H 21  turn-ons   15  followed   4 0.267 [0.109, 0.520]  before peak   0 0.000 [0.000, 0.204]  peak-to-trigger   4 0.267 [0.109, 0.520]  (SMA-200 BEAR onset)
```

- **Turn-ons are followed about twice as often as an average session.** C1 to C4 and the
  mechanical BEAR onset all sit well above the 0.080 base, as the lines above show.
- **The excess is the fall already under way.** Of C1's 16 followed turn-ons, 1 came before
  the peak and 15 between the peak and the trigger. The before-peak share of all turn-ons
  (0.011 for C1, C3 and C4) is at or below the all-sessions 0.026. No candidate shows a
  before-peak share above the base.
- **The signals show the same split.** All 8 followed mechanical BEAR turn-ons, all 10 E-VOL
  turn-ons and all 4 SMA-200 turn-ons came after the peak. With a 10-session horizon the
  mechanical BEAR onset is followed 7 times in 35 (0.200), again all after the peak.
- **C8 and C9 sit below the base.** Their followed shares are 0.048 and 0.046.

Caveat: turn-ons cluster, so the shares are not independent and the Wilson intervals are too
narrow. The table was specified after the first report was read. The test-window `E-DD8`
count is small (10 closed episodes), so the interval widths understate the doubt.

**In production.** Nothing changes. A bear or E-VOL turn-on is a sign of a fall in progress,
and the table gives no entry or hedge trigger.

---

## 2026-11-21 — bear strategies in 2026: peek, ungraded, sealed dates

**In 2026 the bear strategies only made money because of the current sell-off.**
All three bear sets were losing from January to 2026-09-22. The fall since 2026-10-06 (SPY
779.09 to 689.81, −11.5%) turned the index hedge and the bear plays positive for the year.
The §4 sleeve stand-in ends flat. **Nothing ships.** This read is not a verdict.

_Report: `backtests/study_output/peek-bear-2026-20261121-1306.txt` · era v4 · exports of
2026-11-21 13:06, marks to 2026-11-20 · code 61ec15d (clean) · scratch script sha256
`fef19fa5…` · requested by the operator, who chose a disclosed peek and kept the seal._

**This read used sealed dates.** The script swapped out `era.drop_sealed` in its own
process, so that function counted the sealed rows and kept them. No repo file changed,
`SEAL_LIFTED` is still `None`, and no reader name was added.

| Sealed rows read (signal ≥ 2026-09-23) | Count |
|---|---|
| rows | 285 on 39 signal dates |
| by source | 207 real, 78 tweak (bs excluded) |

**In production.** Nothing changes. The §4 sleeve stays operator policy, and
`index_bear_hedge` stays a forward-only read.

### What was tested

| Set | What it is | Weight |
|---|---|---|
| Book | `index_bear_hedge`'s deployed book: top 3 a day, tier A or B, index bears removed | recorded size |
| A, index hedge | `index_bear_hedge`'s sleeve: SPY/QQQ/IWM bear put spreads | 1/n per signal date |
| B, §4 stand-in | every bear debit row, gap-up days skipped (`hedge_timing.t_gap`, 0.3%), stored production exit | 0.5/n per signal date |
| C, bear plays | every `direction == bear` row in the v4 book; 829 of 839 are bear put spreads | recorded size |

B has no pick rule because none is supported on v4. It also leaves out §4's
"no cheap far-OTM put" clause.

### Result, calendar mark-to-market

Each figure is the change in curve level across the window.

| Window | Book | A | Book + A | B | Book + B | C |
|---|---|---|---|---|---|---|
| 2026-01-01 → 09-22 | +$1,434 | −$30,071 | −$28,637 | −$9,430 | −$7,996 | −$76,819 |
| 2026-09-23 → 11-20 (sealed) | −$102,102 | +$42,198 | −$59,903 | +$9,273 | −$92,829 | +$90,375 |
| **2026 to date** | **−$100,668** | **+$12,127** | **−$88,540** | **−$157** | **−$100,825** | **+$13,556** |
| sell-off, 10-06 → 11-20 | −$98,406 | +$41,712 | −$56,694 | +$8,355 | −$90,052 | +$81,104 |

| Max drawdown inside the window | Book | Book + A | Book + B | C |
|---|---|---|---|---|
| 2026-01-01 → 09-22 | −$39,685 | −$60,209 | −$44,869 | −$96,148 |
| sell-off, 10-06 → 11-20 | −$100,035 | −$60,234 | −$91,193 | −$25,470 |

By signal date the picture is the same. Open rows are marked at 2026-11-20.

| Window | A | B | C |
|---|---|---|---|
| 2026-01-01 → 09-22 | −$12,494 (1 open) | −$4,016 (20 open) | −$42,009 (30 open) |
| sealed | +$29,392 (3 open) | +$5,876 (38 open) | +$61,867 (49 open, marked +$19,125) |

### What it means

- **The index hedge (A) did its job in the sell-off.** It cut the book's drawdown from
  −$100.0k to −$60.2k. That fits the in-sample read, where it cut every sell-off loss.
- **It paid for that between sell-offs.** Before 2026-09-22 it bled $32,100 on sessions
  outside any sell-off. For 2026 it is +$12.1k only because the fall came before year end.
  The whole-era net on the last official run is still −$49,254.
- **The §4 stand-in (B) is too small to matter.** At half size it made +$8.4k in the
  sell-off while the book lost $98.4k. For the year it is flat.
- **The bear plays (C) lost $76.8k before the seal.** Their sealed-window gain more than
  covers it, so 2026 ends positive (table above).
- **Part of that gain is not banked.** $19.1k of it is marks on 49 positions that are
  still open.
- **The deployed book is a bullish bet.** It lost $102k in two months. A hedge sized
  like A recovers about 40% of that. No hedge tested here turns 2026 positive for the book.

### Limits

- **This is one sell-off, still open.** The window was picked because the market had
  just fallen, which is the best moment to look at bears. A rebound would shrink every
  open mark.
- **The sell-off is not forward evidence for `index_bear_hedge`.** Its peak (2026-10-06)
  is before the 2026-10-09 forward cutoff.
- **The book and C overlap the seal's own read.** Sealed figures for them are printed as
  pooled dollars and drawdown only: no tier split, no mean R, no profit factor.
- **A is a subset of C.** The 225 index-bear rows in A are also in C, at a different
  weight.

**This peek spends these reads.** The forward reads of `index_bear_hedge`, `bear_arm`
B2 and `hedge_timing` are no longer blind on 2026-09-23 → 11-20. Nor is the seal's read
on pooled dollars. The disclosure is logged in
[`holdout_seal.md`](pre-registrations/f4_deployment/holdout_seal.md#disclosed-reads-of-sealed-dates).

**Checks.**

- With the seal on, the script matches the official `index_bear_hedge` run to the dollar.
  That holds on the 2026-01-27 sell-off and on every pre-seal figure.
- G-MTM passes on all four curve sets at the shipped tolerance.
- The official run reproduced −$49,254 before the refresh.

**Data note.** The refresh ran `make daily-loop START=2026-09-01`. The backtest and proxy
re-priced through 2026-11-20. The journal step then failed on Flex error 1003 ("Statement
is not available", a Saturday), so the deploy card was not rebuilt. The cache push was run
by hand.

**Queue.** Nothing new. Any rule change from this needs a registration whose window starts
after 2026-11-20.

---

## 2026-11-18 — daily_vol_structure: no daily straddle or ratio pays on QQQ or SMH

**`daily_vol_structure` finds nothing that pays.** All 144 graded cells are `NULL`, and 19 of
the 20 unconditional sides are `NULL`. Nothing ships, and there is no forward read to run.

_Report: `backtests/study_output/daily_vol_structure-latest.txt` · record:
[`daily_vol_structure.md`](study-results/f3_structure/daily_vol_structure.md) · era v4,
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
[`selloff_put_diagonal.md`](study-results/f1_selection/regime/selloff_put_diagonal.md) · era v4,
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
[`focus_list.md`](study-results/f1_selection/benchmark/focus_list.md) · era v4, bare exports of
2026-10-26, signal dates before 2026-09-23 · code abab7a3, working tree dirty · run 2026-11-15 ·
graded by `study_review` 2026-11-16, verdict agrees._

**In production.** Nothing changes. The card, its tiers and its caps stand.

**Evidence.** [R](glossary.md#r) is net of commission, and intervals resample signal dates.

| Object | v4, in-sample | v3 replication, same path |
|---|---|---|
| [`focus_list` P1](arm-index.md#focus_list) verdict | `FOCUS-BEATS-CARD` | `NULL` |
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

**Next.** [`next-steps.md`](next-steps.md) §2.30 stays open: grading is done (2026-11-16), and
the forward read waits for the seal. A new entry in
[`deployment-evidence.md`](deployment-evidence.md#a-fixed-watchlist-to-be-tested-forward).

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

_Registration: [`focus_list.md`](pre-registrations/f1_selection/benchmark/focus_list.md),
accepted by the operator 2026-11-15 · census on the v4 exports on disk that day, signal dates
before 2026-09-23, with no outcome column loaded · two fresh second readers, six blockers, all
fixed before acceptance._

**In production.** Nothing changes. The card, its tiers and its caps stand.

**Why.** The operator asked whether to trade on judgement instead of the system, then said the
trick is to take fewer trades and focus on a few names. A read of the journal the same day showed
trades matched to a card play near flat and unmatched trades carrying nearly all of the loss.
Dollar figures stay in `journal/`.

**The design.** [`focus_list` ARM F](arm-index.md#focus_list) takes up to three Tier A/B picks a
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

**Next.** A new item, [`next-steps.md`](next-steps.md) §2.30: build the module, run it on both
eras, then grade it. The forward read starts 2026-11-16 and waits for the holdout seal to lift.

---

## 2026-11-15 — tail_rebound_etf: no rebound edge on QQQ or SMH either

**`tail_rebound_etf` prints `NO-EDGE` on all four co-primaries and seven of eight secondaries.**
After the first intraday 2σ VXN breach of an episode, or the first session of a completed 5% fall,
neither QQQ nor SMH beat its usual one-month return detectably. Neither beat SPY's return on the
same dates either. Nothing ships.

_Report: `backtests/study_output/tail_rebound_etf-latest.txt` · record:
[`tail_rebound_etf.md`](study-results/f1_selection/regime/tail_rebound_etf.md) · unversioned
yfinance OHLC, QQQ 1999-03-10 and SMH 2000-06-05 to 2026-11-13, VXN from 2001-01-23 · code d273f1a
(tree dirty: this study and `tail_rebound`) · run 2026-11-15 20:27 · registered and accepted by
default 2026-11-15 after a fresh second reader · not yet graded by `study_review`._

The operator asked `tail_rebound`'s question on two tech ETFs after SPY's null. The
[registration](pre-registrations/f1_selection/regime/tail_rebound_etf.md) imports `tail_rebound`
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

**Next.** [`next-steps.md`](next-steps.md) gains a forward-read line beside `tail_rebound`'s. The
tail-rebound question is closed on SPY, QQQ and SMH for the sample.

---

## 2026-11-15 — tail_rebound: no rebound edge after SPY tail falls, 1993 on

**`tail_rebound` prints `NO-EDGE` on both co-primaries and all four secondaries.** After the first
intraday 2σ breach of an episode, or the first session of a completed 5% fall, SPY's total return
over the following one, four or twelve weeks did not differ detectably from its return over any
span of the same length. Nothing ships.

_Report: `backtests/study_output/tail_rebound-latest.txt` · record:
[`tail_rebound.md`](study-results/f1_selection/regime/tail_rebound.md) · unversioned yfinance OHLC,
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
[`tail_breach_intraday.md`](study-results/f1_selection/regime/tail_breach_intraday.md) · unversioned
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
[`tail_breach.md`](study-results/f1_selection/regime/tail_breach.md) · unversioned yfinance closes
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
[`selloff_put_diagonal.md`](study-results/f1_selection/regime/selloff_put_diagonal.md) · era v4,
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
[`mechanical_baseline.md`](study-results/f1_selection/benchmark/mechanical_baseline.md) · era v4,
bare exports of 2026-10-26 · code 5ac1a8e · run 2026-11-11 14:36 ·
graded by `study_review` 2026-11-16, verdict agrees._

**In production.** Nothing changes. The study is not a
[`programme_gate`](pre-registrations/f4_deployment/programme_gate.md) input, and the gate still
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
  ([addendum](#addendum-2026-11-10-the-scrapes-landed-and-unblocked-nothing-that-grades)).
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

**No repo result and no source found in this search shows that a long straddle or ratio backspread pays after volatility has started expanding.** Nothing ships. The repo's straddle verdicts are `NULL` or closed, but none of them conditions on an expanding-vol state, so none settles the question. The proposed test is one SPY study of `E-VOL` onsets, and it awaits the operator ([`next-steps.md`](next-steps.md#waiting-on-the-operator), item 18). Nothing is registered or built.

_Sources: the repo files cited per row · literature seen in the search of 2026-11-06 · model illustration and descriptive count described under each table. No option price from the proposed window was read._

**In production.** Nothing changes. The analysis prompt already recommends straddles and backspreads for its gamma-expansion playbook (`config/prompts/analysis-framework.md:186,227`). The repo holds no evidence for that advice.

### What the repo measured

| Object | Era, instrument | Entry trigger | Verbatim verdict | Source |
|---|---|---|---|---|
| [`structure_sweep` ARM D](arm-index.md#structure_sweep) | v4, flow-picked single names | the play's own signal date | `ARM D long straddle S1 n= 97/53d dR -0.015 [-0.182, +0.155] Holm p 1.000 S2 n=221 -> NULL` | `research/study-results/f3_structure/structure_sweep.md:22` |
| [`earnings_vol` ARM S](arm-index.md#earnings_vol) | v4, 25 mega-caps, 11 seasons | close of E−5, exit close of E | `ARM S (mid, exit E, in-sample): n 271 mean +0.019 CI95 [-0.085, +0.123]`; `earnings_vol ARM S NULL` | `research/study-results/f3_structure/earnings_vol.md:18,20` |
| [`index_vrp`](arm-index.md#index_vrp) short straddle | v4, SPY monthly cycles from 2022-03 | nearest-30-DTE monthly, held to expiry | `SPY \| +0.0019 \| [−0.0057, +0.0086] \| +1.15 [−0.85, +2.69] \| NO-PREMIUM` | `research/current.md:2300` |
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

**Next.** [`next-steps.md`](next-steps.md#waiting-on-the-operator) item 18 files the proposal, including the exit-profile trap, the bounds-helper asymmetry and the coverage census. It is a decision for the operator, not a registered study.

---

## 2026-10-29 (later) — profit factor review: shipped rules carry the edge, nothing new ships

**The book's profit factor improves only through rules that already ship:
tier A/B and the deploy card's $500 skip rule.** No new lever, exit or market
label holds on both eras. Everything is in-sample; v3 and v4 share dates.

_Era v4, exports of 2026-10-26 01:06, seal withheld; v3 a second sample,
never pooled. Per trade is net of costs; [`account_sim`](arm-index.md#account_sim)
is gross, at $25k. The seven working notes, the synthesis report and every
script are archived outside the repo at
`~/claude_playground/options-trading-research-archive/2026-10-29-profit-factor-review/`._

**In production.** Nothing changes. The research headline grades the F1 floor
while the deploy card trades [F2](glossary.md#f1-vs-f2)
([sizing](../docs/deployment-rules.md#s2-sizing)).

### One export, four profit factors

The v4 figures are nested cuts of one export; a [PF](glossary.md#pf) without
its population can be off by 0.45.

| Population | Rows | Dates | Net $ | PF [[CI](glossary.md#ci)] | Basis |
|---|---|---|---|---|---|
| v4 raw BacktestResults | 1,053 | 274 | — | — | — |
| v4 pre-seal results, pending open rows kept | 971 | 256 | −23,612 | 0.94 | net |
| v4, 57 pending open rows dropped | 914 | 251 | −18,912 | 0.95 [0.80, 1.13] | net |
| v4, plus 892 tweak proxy rows (the study book) | 1,806 | 279 | −152,977 | 0.82 [0.72, 0.94] | net |
| v4 [PRIMARY](glossary.md#primary-dense-episodes-vs-secondary-full-book) walk: tier A/B, top-3/day, $500 stop, F1 | 308 | 164 | +16,465 | 1.27 [0.92, 1.73] | gross |
| v3 real, plus 389 tweak rows | 795 | — | +12,329 | 1.04 [0.86, 1.26] | net = gross |

The tweak rows alone run at PF 0.71 and carry 88% of the v4 loss. Costs are
$14.5k of it, at commission-only.

### Per trade, only tier A/B replicates

Levers stacked in order, net. Dropping bears adds zero after tier A/B, since
no bear row is tier A/B. ΔPF rows carry [paired CIs](glossary.md#paired-ci).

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
  ([2026-10-12](#2026-10-12--exploratory-read-v4-is-a-bull-tape-and-the-vetoes-are-its-only-ladder-edge)).
- **"Fits $1,000" works on one tape.** On v4 the $1,000 line acts as an early
  stop on over-budget rows. On v3 the same rows are profitable, PF 2.36 on 51.
- **The $500 version (F2) refuses 477 of 699 v4 A/B rows.** Its value is at
  account level.

### At account level, F2 is the only lever that holds on both eras

`account_sim.simulate()`, gross, with 0 G-MTM mismatches.
[maxDD](glossary.md#maxdd) is realized and
[MTM](glossary.md#mark-to-market-basis), as a share of $25k.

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
  ([`refuse_floor_forward`](arm-index.md#refuse_floor_forward)); its
  in-sample 2026 [meanR](glossary.md#meanr) was +0.003.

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
[trigger-reference lesson](lessons.md)). The vol filter and the rolling pause
beat random on both walks, but each was the eighteenth or nineteenth
configuration tried. Book-level vol targeting lowered Sharpe, 0.39 against
0.42.

### Delta notional comes down through F2, not a new cap

| Measure | Value | Basis |
|---|---|---|
| Net [delta-notional](glossary.md#delta-notional) above 1.0× equity | 75% of sessions, median 1.81× | v4 PRIMARY F1, gross MTM |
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
at an [AUC](glossary.md#auc) above about 0.56. None does.

Nine new lookahead-free SPY/VIX labels, one a monthly re-fitted HMM, were
graded on the 914-row book (net) against a persistence-keeping rotation null.

| Label | v4 rotation p | v3 rotation p |
|---|---|---|
| [`mech_cell`](glossary.md#mech_cell), existing | 0.47 | 0.25 |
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

PBO by CSCV ([`pbo_ledger`](arm-index.md#pbo_ledger)); per trade it ranks 96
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
| Tier A/B and bear vetoes ([§1–§3](../docs/deployment-rules.md#s1)) | shipped | ΔPF CI above 0 everywhere; a finding on v3, not v4 |
| F2, skip if one contract risks more than $500 | shipped on the deploy card; not the research headline | realized maxDD 55.6% → 11.5% v4, 25.1% → 13.4% v3; forward open |
| Fits the $1,000 stop | new, in-sample | +0.38 v4, +0.11 v4 real, −0.06 v3 |
| Max-open, net caps; target 0.70 or 0.75 ([§5](../docs/deployment-rules.md#s5) ships 0.90) | new | nothing under F2; target CIs span 0 |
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

**Next.** [`next-steps.md`](next-steps.md) gains
[§2.19](next-steps.md#s2-19) to [§2.22](next-steps.md#s2-22); the queued
forward reads (`dip_buy`, `mechanical_baseline`, `exit_mark_clock`,
`index_bear_hedge`) keep their places. Candidates and dropped levers are in
[deployment-evidence](deployment-evidence.md#sizing-and-drawdown-candidates--open-2026-10-06).

---

## 2026-10-29 — bear put spreads carry the v4 book's loss, and they lose on direction

**Bear put spreads are almost the whole loss of the v4 book.** They lost
−$150,094 on 676 rows. Every other structure together nets −$2,886. The cause is
direction: the stock rose after most entries, and the spread needed a fall of
about 4% to break even. This is a descriptive split of the
[`bear_arm`](arm-index.md#bear_arm) book. It runs no test and moves no verdict.
It adds the mechanism to a settled lesson: bear debit has no standalone
selection edge ([lessons.md](lessons.md)).

_Era v4, exports of 2026-10-26. The bear-put rows are 354 real and 322
tweak. Report: `backtests/study_output/bear_arm-latest.txt`. Stock moves are
close to close from `backtests/underlying_ohlc_cache/`. The split script was
scratch work and was not kept._

**In production.** Nothing changes. The ladder already puts every bear row in
tier C or VETO, so none is deployed
([tier ladder](glossary.md#tier-ladder-abcveto)).

**Evidence.** The rows split cleanly on what the stock did between entry and
the end of the path window.

| Stock move, entry to path end | Rows | Mean [R](glossary.md#r) | Win | Net $ |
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
  [2026-10-23 finding](#2026-10-23--heavy-hedging-in-the-flow-does-not-forecast-spy-it-arrives-after-the-fall-has-begun)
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
[MFE](glossary.md#mfe--mae-max-favorable--adverse-excursion). They lost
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
appended to [study-results](study-results/README.md), uncommitted._

**In production.** Nothing changes. The `bear_arm` rollback census still
prints `REVERT CONDITION FIRED`, now on the per-year clause alone (2025 at
−0.0014). Clauses (a) and (b) pass. The operator keeps the bear rule
(2026-10-27).

**The two gates the re-price was meant to fix both pass.**

| Gate | Result |
|---|---|
| [`bear_rewrap`](arm-index.md#bear_rewrap) reproduction gate ("G-REPRO" in next-steps §2.15) | 686 of 686 bear debit rows rebuilt (100.0%) |
| [`narrow_to_fit`](arm-index.md#narrow_to_fit) GN3 pricing mirror | 477 of 477 candidates reproduced; GN1–GN5 also print |

**What the "old" column means.** It is the last recorded section in
`study-results/`. For about half the studies that is the 2026-09-28 run. So a
move here mixes the one-clock fill with the 2026-10-21 open-row rules and four
weeks of new dates. It is not the one-clock effect alone.

### Verdicts that moved

| Object | Old verdict (record date) | New verdict |
|---|---|---|
| [`ticker_pattern`](arm-index.md#ticker_pattern) P1 / P2 | `TICKER-EFFECT`, GLD flagged (10-23) | P1 `NULL` (p 0.124); P2 none graded |
| [`adaptive_ladder`](arm-index.md#adaptive_ladder) walk-forward | `ADAPTS` (10-12) | `NULL`; adapter − M0 +0.014 [−0.017, +0.047] |
| [`regime_map`](arm-index.md#regime_map) replicated cells | 2 cells (10-12) | 3 cells; adds B × RM-RVOL=C-VOL |
| [`spy_benchmark`](arm-index.md#spy_benchmark) | `DOES-NOT-BEAT` (10-15) | `NOT BUILT — AWAITING SCRAPE`, 28 pairs need 26 contracts |
| [`emission_timing`](arm-index.md#emission_timing) ARM L | `LAG-TOLERANT` (09-28) | `STALE-ENTRY-PENALTY` candidate; L=1 vs L=0 −0.039 [−0.081, −0.007] |
| [`text_features`](arm-index.md#text_features) ARM A | 2 candidates, bear_put_spread/C (09-28) | none; both cells `NULL` |
| [`trigger_entry`](arm-index.md#trigger_entry) | `LATE-ENTRY` at N=1, 3, 5 (09-28) | N=1 `CONFOUND-EXPLAINED`; N=3, N=5 `NULL` |
| [`exit_drawdown`](arm-index.md#exit_drawdown) | 4 `UNDERPOWERED`, 2 `REACTIVE-AGAIN` (09-28) | W/wf and U/b `NULL`; ARM W token `PROD-ROBUST` |
| [`staged_exit`](arm-index.md#staged_exit) E5 R≥+0.50 | `REACTIVE-AGAIN` (09-28) | `UNDERPOWERED`, 54 rows / 43 dates |
| `volume_signal` | `NULL` (09-28) | `LIQUIDITY-PROXY`; the split is Amihud illiquidity |
| [`ladder_overlay`](arm-index.md#ladder_overlay) | 9 cells awaiting scrape (10-20) | all 10 cells `NULL` |
| [`hedge_sizing`](arm-index.md#hedge_sizing) D4 | `NOT MET` (09-28) | adopted, "dte short first", +0.091 [+0.018, +0.164]; 1 of 10 rankers |
| [`hedge_structure`](arm-index.md#hedge_structure) H2 | `NOT EVALUABLE` (10-20) | `NOT MET`; worst-decile cell now 12 positions |
| [`hedge_timing`](arm-index.md#hedge_timing) | 0 survivors (09-28) | 1, `H1-DECLINE` `TIMING-CANDIDATE` (~0.45 by chance) |
| [`narrow_to_fit`](arm-index.md#narrow_to_fit) F3 cells | `NULL` / `NARROW-FEASIBLE` (10-10) | `AWAITING SCRAPE`; GN5 fires, 23% of over-budget picks unpriced |
| [`portfolio_delta`](arm-index.md#portfolio_delta) | `DELTA-DOSE-RESPONSE` (09-28) | `NOISE`; ARM D no longer monotone |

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
| [`account_sim`](arm-index.md#account_sim) | `NOT FEASIBLE AT $25,000` | A5 now MET; G2–G5 pass |
| `account_sim-compounding` | `NOT FEASIBLE AT $25,000` | A2, A5, A6 now MET; A1, A3 still fail |
| [`bear_arm`](arm-index.md#bear_arm) | B1 not met | B2 best variant is now the BE ratchet at .20, +0.038 [+0.001, +0.074] |
| [`bear_fast_exit`](arm-index.md#bear_fast_exit) | `BLEED-CUT` | C6 flips to yes for TP 0.20 and 0.30 |
| [`bear_rewrap`](arm-index.md#bear_rewrap) ARM W long_put | no single banner | CI now clears 0, +0.043 [+0.001, +0.085]; fails sign-stability by year |
| [`hedge_portfolio`](arm-index.md#hedge_portfolio) admitted arm | `PRECONDITION-NULL` | criteria 1–3 now pass; criterion 5 still fails |

The other 32 reports kept their verdict. Some numbers moved, for example
`pbo_ledger`'s +F3 PBO[bar] rising from 23.8% to 61.4%.

### `structure_sweep` S2: `ARM B` is a pricing artifact

[`structure_sweep`](arm-index.md#structure_sweep) was graded and recorded by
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

**Next.** The re-price owed by [next-steps §2.15](next-steps.md#s2-15) is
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
[study-results](study-results/README.md), uncommitted._

| Study | Verdict | What blocks the rest |
|---|---|---|
| [`spy_benchmark`](arm-index.md#spy_benchmark) | `DOES-NOT-BEAT`, by pick and by date | nothing; 382 SPY wraps built, 0 awaiting |
| [`mechanical_benchmark`](arm-index.md#mechanical_benchmark) | `SAME-TICKER READ — ARM U NOT BUILT` | floors 3 and 4b, on `ARM U` |
| [`narrow_to_fit`](arm-index.md#narrow_to_fit) F3 cells | `AWAITING SCRAPE` | GN5; the substitute fetch got 1 of 31 legs |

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

_Registration: [`mechanical_baseline.md`](pre-registrations/f1_selection/benchmark/mechanical_baseline.md),
accepted by the operator 2026-10-26 · census counted offline from the option cache index the same
day, while `mechanical_benchmark`'s `ARM U` fetch loop was running._

**In production.** Nothing changes. It is not a
[`programme_gate`](pre-registrations/f4_deployment/programme_gate.md) input. The gate still reads
`WAIT`, and retiring the analysis before it fires stays an operator decision.

**Why.** On 2026-10-23 the operator chose to go fully mechanical.
[`mechanical_benchmark` ARM M1](arm-index.md#mechanical_benchmark) and `spy_benchmark` showed the
mechanical spread at least matching the picks. Both were relative and gross, and both ran on the
picks' dates. This study tests the spread on its own schedule, net of commission.

**The design.** [`ARM X`](arm-index.md#mechanical_baseline) is the rule. It is graded against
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

**Next.** A new item in [`next-steps.md`](next-steps.md): build the module, then run the 42-contract
fetch after the `ARM U` loop finishes. The forward read starts 2026-10-27.

---

## 2026-10-23 — heavy hedging in the flow does not forecast SPY; it arrives after the fall has begun

**Finding.** The operator remembers heavy hedging in the flow coming before
market falls. [`baseline_read`](arm-index.md#baseline_read) tested the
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
[sizing rule](../docs/deployment-rules.md#s2-sizing) keys on the mechanical
[dip flag](glossary.md#dip-date); the day's put flow adds no forecast on these
dates. The two studies together say the same thing from both sides: neither
the model's label nor the flow metric behind it forecasts SPY.

**Provenance.** Registration
`research/pre-registrations/f1_selection/regime/baseline_read.md`, written
before the first run; module
`scripts/backtest_study/f1_selection/regime/baseline_read.py`; report
`backtests/study_output/baseline_read-latest.txt`; record
[`study-results/f1_selection/regime/baseline_read.md`](study-results/f1_selection/regime/baseline_read.md).
`study_review`: both analysts agree on every criterion, no verdict
disagreements, no number mismatches; one disclosure violation on an incomplete
header quote. The runner labels the run era v4 and its fingerprint omits the
baseline export ([`next-steps.md`](next-steps.md) §2.17). The report's line
`SPY sessions spanned (readable)` counts readable rows; the registration's 703
is the spanned-session count.

**Next steps.** The forward read opens when the seal lifts and needs 20 heavy
dates in 6 blocks. No second study follows from a `NO-FORECAST`.

## 2026-10-23 — the market regime label does not forecast SPY; the ten names show one fragile flag

**Finding.** Two studies were registered and run today, on v4 with a v3
replication. Nothing ships.

[`market_read`](arm-index.md#market_read) asks whether the model's MARKET
[regime](glossary.md#regime) label forecasts SPY over the next 21 sessions.
On v4 it does not. It also adds nothing beyond the
[mechanical label](glossary.md#mech_cell) computed from the same closes. The
study prints `READ NO-FORECAST`.

[`ticker_pattern`](arm-index.md#ticker_pattern) asks whether the ten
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
  [next-steps §2.16](next-steps.md#216-the-regime-label-is-read-by-substring-in-four-places--open-filed-2026-10-23).
- On v3, both dates that carry two MARKET rows disagree on direction, BEAR
  against RANGE. The same tape, analysed twice, got opposite regimes.

### `market_read` on v4: neither label forecasts the next 21 sessions

Figures are percentage points of 21-session forward SPY log return, or of
drawdown depth for P3. Intervals are 95% block bootstraps on shared draws. A
block is 21 sessions of the SPY calendar, and v4 has 33 of them.

| Contrast | Estimate | [CI](glossary.md#ci) | Arms (dates / blocks) |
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
[sizing rule](../docs/deployment-rules.md#s2-sizing) never read it: it keys on
the mechanical [dip flag](glossary.md#dip-date). On this evidence the label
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

| Name | n | real / proxy | Main direction | Credit | Win | [meanR](glossary.md#meanr) | Median R | LIVE / RETRO |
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
[`market_read.md`](pre-registrations/f1_selection/regime/market_read.md) and
[`ticker_pattern.md`](pre-registrations/f1_selection/benchmark/ticker_pattern.md),
both dated today, written before either study ran. Reports
`backtests/study_output/market_read-latest.txt` and
`ticker_pattern-latest.txt` (v4), with the v3 runs beside them as
`-v3-20261023.txt`. Records under `study-results/`. Exports dated 2026-10-21.
Working tree, uncommitted at the time of writing.

**Next steps.** [§2.16](next-steps.md#216-the-regime-label-is-read-by-substring-in-four-places--open-filed-2026-10-23)
is filed. `ticker_pattern` owes a re-run on the post-re-price export.
`market_read`'s recall and forward contrasts open as live dates accrue and the
[sealed window](glossary.md#sealed-window) lifts.

## 2026-10-23 — every leg of an entry now fills at the same close

**Every leg of an entry now fills at the entry day's closing bid/ask, and the
v4 book loses more on it, most of all on the proxy tab.** The code is built and tested; no stored row is re-priced yet.
The operator ruled twice on 2026-10-23. A spread is one combo order at mid,
so its legs share one clock. A bought leg on a wide but two-sided quote fills
at that mid too ("option C"). This resolves
[next-steps §2.15](next-steps.md#s2-15).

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
Detail: [`docs/backtest-reference.md`](../docs/backtest-reference.md#one-clock-at-entry-2026-10-23).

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

**Next.** [next-steps §2.15](next-steps.md#s2-15) is resolved, and both v4
tabs wait for a `--redo`. Until then `bear_rewrap`'s G-REPRO and
`narrow_to_fit`'s GN3 fail on stored rows.

---

## 2026-10-22 — spread entries mix times of day, a few rows carry large P&L

**About 1% to 2% of v4 spread rows enter at a price the same day's close
disagrees with by more than a quarter of the payoff range.** On those rows
the realized P&L is mostly that gap. Nothing ships: production is
unchanged, and a three-part fix is filed for the operator in
[next-steps §2.15](next-steps.md#s2-15).

_Era v4, exports of 2026-10-21 16:32. Only rows with a bounded payoff
count; the table gives the row counts. The v3 frozen exports were run for
comparison._

**What happens.** The backtest prices each leg of a spread on its own.

- A clean leg fills at its `Open` column, the contract's first trade of the
  day at whatever time it came.
- A junk sold leg fills at the closing bid (rule of
  [2026-09-24](#2026-09-24-earlier--backtest-pricing--a-junk-quote-is-no-longer-a-price-a-mark-or-a-spread),
  built on the side-aware fill of
  [2026-09-19](#2026-09-19--backtest-entry-pricing--a-sold-leg-with-no-bid-fills-at-0-and-a-debit-that-prices-to-a-credit-is-refused)).
  One spread can pair a morning print with a closing bid.
- On a day with no volume, Barchart repeats the last trade in `Open`, and
  the clean-leg path takes it without a volume test.

SMH 2026-06-04 shows the first case. The 600P was bought at its 74.95 Open,
and the 565P sold at its 70.70 closing bid after SMH fell 9%.

| Row | Fill | Closing mark | Width | Contracts | Realized |
|---|---|---|---|---|---|
| SMH 2026-06-04 bear put 600/565 | 4.25 debit | 25.20 | 35 | 3 | +$6,277, [R](glossary.md#r) 4.9 |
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

**Next.** New item [next-steps §2.15](next-steps.md#s2-15): a bounds gate,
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
the [holdout seal](glossary.md#sealed-window) did not apply.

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
| [tier](glossary.md#tier) A | 44 | +$8,566 | +$195 (−139, +515) | 1.47 |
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
[`index_vrp`](#2026-10-12--index_vrp-a-short-spy-condor-shares-the-books-bad-months-not-its-bad-days)
found none in SPY straddles settled at expiry. A neutral structure on the
flagged single names is untested.

### `structure_sweep` S1, interim: `WIDE-NET-NULL`

Registered the same day
([registration](pre-registrations/f3_structure/structure_sweep.md)). S1 only;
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
  [`cap_open`](glossary.md#cap_open) outcome at its last mark, as ruled on
  [2026-09-28](#2026-09-28--loader-rulings-and-suite-re-run--the-book-reads-again).
  Its data simply stopped, often because the contract stopped quoting.
  Dropping it would drop illiquid losers.

Why: a trade still inside its window is graded on an interim mark. Since
`308be6a` the daily loop re-prices these rows in place, so each one becomes
an outcome on its own once it finishes.

### How the window is decided

- **Window end.** `signal + min(nearest leg DTE, path cap)`. The loader calls
  production's own `path_end()` in `scripts/backtest/shared/history.py`. That
  is the function `plays.build_needed_ends` uses, and the same end
  `simulate._simulate` computes. The [path cap](glossary.md#path-cap) is 120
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
  - [`adaptive_ladder`](arm-index.md#adaptive_ladder) counts an open row at
    its stored mark and never treats it as known.
  - [`refuse_floor_forward`](arm-index.md#refuse_floor_forward) stops its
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

Next: the item in [`next-steps.md` §2.11](next-steps.md#s2-11)
is marked resolved.

## 2026-10-21 — regime_confirm: a BEAR flip that persists is not a proven sell-off signal

**Waiting for a mech BEAR flip to hold, with other stress signs agreeing, did
not reliably pick out the flips that became a 10% fall.** Nothing ships.
`regime_watch` keeps printing, but on this result it should not call a flip
"confirmed". The thresholds in `lib/regime_watch.py` stay as they are.

Population: yfinance daily closes to 2026-10-20, no book export. Run
2026-10-21, git `a323040`. Record:
[`regime_confirm.md`](study-results/f1_selection/regime/regime_confirm.md).

A [real shift](glossary.md#real-shift) is a close at least 10% below the
decision close within 60 sessions. `RC0` acts on every
[flip](glossary.md#regime-flip). The two graded rules
([`regime_confirm`](arm-index.md#regime_confirm)) are below.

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

Next: nothing joins [`next-steps.md`](next-steps.md). A forward re-run needs
`-- --refresh`, because the close cache does not refetch on its own.

## 2026-10-20 — direction_hit re-run on fresh stock bars: still NULL

**`direction_hit` still prints `NULL` after the stock-bar refresh.** The
265 v4 rows that had no bar now carry one, and the model still ranks hits
no better than chance. Nothing ships.

_Registration: [`direction_hit.md`](pre-registrations/f1_selection/signal/direction_hit.md) ·
era v4, exports 2026-10-20 07:29, with v3 beside it · report:
`backtests/study_output/direction_hit-latest.txt` · recorded in
[study-results](study-results/f1_selection/signal/direction_hit.md)._

| Population | Rows with a hit |
|---|---|
| v4 directional | 1,793 |
| v3 directional | 779 |
| stock bars | refreshed 2026-10-20, through 2026-10-19 |

**In production.** Nothing changes.

**Why it was re-run.** The [2026-10-12 run](#2026-10-12--direction_hit-nothing-known-at-entry-predicts-the-underlyings-direction)
read bars that ended in August 2026, so 265 v4 rows were dropped for having
no bar at the signal or the exit. This was [next-steps item 7](next-steps.md#pick-up).

**The refresh.** `fetch_underlying_ohlc.py --backfill` fetched all 184 book
tickers, 0 failed. The cache is not in the Drive backup, so a fresh checkout
has to fetch it whole.

| Split check | Tickers |
|---|---|
| bars on an adjusted basis (`rescaled_tickers.txt`) | 14, was 6 |
| no cached option price to compare against (GLD, IWM) | 2 |

A rescaled ticker's rows stay in. The study measures ratios, which a
constant adjustment factor does not change.

| Object | Run | v4 rows with a hit | [AUC](glossary.md#auc), CI95 | [Brier skill](glossary.md#brier-skill), CI95 | [PBO](arm-index.md#pbo_ledger) |
|---|---|---|---|---|---|
| [`direction_hit`](arm-index.md#direction_hit) model, all directional | 2026-10-12 | 1,528 | 0.525 [0.484, 0.563] | −0.077 [−0.123, −0.032] | 0.085 |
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
[holdout seal](pre-registrations/f4_deployment/holdout_seal.md) stays shut.
The P5 suite re-run and the §7 table refresh still wait on it.

**Next.** Item 7 in [`next-steps.md`](next-steps.md#pick-up) closes. The
forward read stays `STILL-OPEN` behind the seal.

---

## 2026-10-20 — analysis rows now name the prompt and model that wrote them

**Every new `AnalysisClaude` row records the framework digest, the method
digest and the model.** Robustness item A3 closes
([review](robustness-review.md)). Nothing in the analysis changes.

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
[§2.11](next-steps.md#s2-11); it closes.

_Era v4 · exports 2026-10-20 05:13 · the population in the table below ·
reports `backtests/study_output/<study>-latest.txt` · recorded in
[study-results](study-results/f3_structure/bear_rewrap.md)._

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
| [`bear_rewrap`](arm-index.md#bear_rewrap) `long_diag` | priced substitutions | 275 | 91 |
| `bear_rewrap` `long_diag` | unpriceable | 294 | 478 |
| `bear_rewrap` `wider` | priced substitutions | 304 | 278 |
| `bear_rewrap` `wider` | unpriceable | 134 | 160 |
| `bear_rewrap` `long_put` | priced substitutions | 185 unpriceable | unchanged |
| `bear_rewrap` reconstruction gate | rows reproduced | 686 of 686 | 686 of 686 |
| [`financed_spread`](pre-registrations/f3_structure/financed_spread.md) | cells built, every shape | 230 to 496 | unchanged |
| `financed_spread` | `entry_day_mismatch`, per shape | 33 to 181 | 13 to 21 |
| `financed_spread` | `no_common_entry_day`, per shape | 43 to 1,012 | 140 to 1,032 |
| [`ladder_overlay`](pre-registrations/f3_structure/ladder_overlay.md) | whole report | — | identical |
| [`hedge_structure`](pre-registrations/f5_hedging/hedge_structure.md) | whole report | — | identical, re-priced from an empty checkpoint |

**The `long_diag` candidate loses most of its rows.** The far-dated long leg
of a diagonal is the leg most often first cached late, so the window refuses
the fill. The criteria it met before rested on those fills.

| Object | Before | After |
|---|---|---|
| `bear_rewrap` `wider`, dR [CI] | +0.006 [−0.046, +0.058] | +0.028 [−0.016, +0.072] |
| `bear_rewrap` `wider`, criteria met | 0 of 5 | 3 of 5 |
| `bear_rewrap` `long_diag`, dR [CI] | +0.079 [−0.015, +0.171] | +0.018 [−0.097, +0.125] |
| `bear_rewrap` `long_diag`, criteria met | 4 of 5 | 2 of 5 |
| [`bear_rewrap` ARM P](arm-index.md#bear_rewrap-arm-p), `long_diag` | P1 not met, P2 met | P1 not met, P2 not met |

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

**Next.** [§2.11](next-steps.md#s2-11) loses one open item. No new item.

## 2026-10-17 — results moved out of pre-registrations

**Three run results left `trigger_entry`'s registration and are kept here.**
`study_review` hands the whole registration to two blind graders, so a
registration must not carry its own study's outcome. These lines were written
into the file with the first run's commit (`4fc17ac`, 2026-09-04). No other
record held them. Source:
[`trigger_entry.md`](pre-registrations/f1_selection/signal/trigger_entry.md),
"Wording corrections".

- Correction 2, G-SYNTH: "on v4 all 840 of them reproduce."
- Correction 4, pricing tiers: "On the v4 PRIMARY run every ARM T cell carries
  both tiers, so this makes no difference to any number recorded here".
- Correction 5, `first_cross` vs `trigger_met`: "0 disagreements on both eras."

## 2026-10-15 — spy_benchmark: the picks do not beat a SPY call spread, gross

**Across the same dates, the deployed picks did not beat a SPY ATM/+5% call
spread, gross of costs.** [`spy_benchmark`](arm-index.md#spy_benchmark)
prints `DOES-NOT-BEAT`. The point estimate is negative, but its CI spans zero,
so there is no evidence the picks add value over the index. It is not
`CONTRARY`. Nothing ships.

_Registration: [`spy_benchmark.md`](pre-registrations/f1_selection/benchmark/spy_benchmark.md),
accepted by default 2026-10-14, post hoc · era v4, exports of 2026-10-06,
post-P3 tiers · run 2026-10-15 at git `c8b1f4e`, working tree dirty · report:
`backtests/study_output/spy_benchmark-20261015.txt` · recorded in
[study-results](study-results/f1_selection/benchmark/spy_benchmark.md)._

**In production.** Nothing changes. The study is not a
[`programme_gate`](pre-registrations/f4_deployment/programme_gate.md) input;
its result is recorded beside the gate, which still reads `WAIT`.

**Evidence.** Gain is the picks' paired [meanR](glossary.md#meanr) minus the
SPY wrap's, with a date-clustered
[CI95](glossary.md#ci95-date-clustered-bootstrap). The headline is
`SB-UNIT = pick` on `DEBIT_PROD`, both sides gross.

| Cut | Pairs | Dates | Gain in R | CI95 | C0 | C1 | C2 | `CONTRARY` | Prints |
|---|---|---|---|---|---|---|---|---|---|
| Headline, `SB-UNIT = pick` | 381 | 190 | `-0.031` | `[-0.134, +0.074]` | Y | n | n | n | `DOES-NOT-BEAT` |
| `SB-UNIT = date` | 190 | 190 | `-0.030` | `[-0.144, +0.081]` | Y | n | n | n | `DOES-NOT-BEAT` |
| Declared secondary, own §5 row, per pick | 381 | 190 | `-0.019` | `[-0.134, +0.095]` | Y | n | n | n | `DOES-NOT-BEAT` |
| Declared secondary, own §5 row, per date | 190 | 190 | `-0.024` | `[-0.157, +0.099]` | Y | n | n | n | `DOES-NOT-BEAT` |

| Headline | meanR, picks | meanR, SPY | [PF](glossary.md#pf-profit-factor), picks | PF, SPY | Tier A gain | Tier B gain |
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

**Next.** P2 is done in [`next-steps.md`](next-steps.md#plan-20261013). The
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
[study-results](study-results/f1_selection/benchmark/mechanical_benchmark.md)._
The original P1 record, `mechanical_benchmark-p1-20261014.txt`, stays as
written; this correction sits beside it.

**In production.** Nothing changes.

**Why it was re-run.**

- **The spot fix.** `UniverseSpot` gave up after 20 probes. A pick whose
  expiry was not yet listed then dropped as `no_spot_at_signal`, even when
  other expiries priced that day. The
  [2026-10-15 build ruling](pre-registrations/f1_selection/benchmark/mechanical_benchmark.md)
  fixes the code; the rule is unchanged.
- **P3, the tier port.** It moved 34 v4 Tier B rows to VETO, out of the
  deployed set.
- About 30 more `ARM M1` contracts were fetched before the run.

**Evidence.** The run prints `SAME-TICKER READ — ARM U NOT BUILT`. Headline
basis: `DEBIT_PROD` on both sides, gross.
[meanR](glossary.md#meanr) and [CI95](glossary.md#ci95-date-clustered-bootstrap)
are as in the 2026-10-14 entry.

| Object | Run | Pairs | Dates | Gain in R | CI95 | C0 | C1 | C2 | `CONTRARY` |
|---|---|---|---|---|---|---|---|---|---|
| `ARM M1` (PRIMARY) | P1, 2026-10-14 | 405 | 208 | `-0.099` | `[-0.183, -0.023]` | Y | n | n | Y |
| `ARM M1` (PRIMARY) | corrected | 386 | 201 | `-0.101` | `[-0.187, -0.021]` | Y | n | n | Y |
| `ARM M2` (SECONDARY) | P1, 2026-10-14 | 345 | 191 | `-0.138` | `[-0.350, +0.032]` | Y | n | n | n |
| `ARM M2` (SECONDARY) | corrected | 329 | 184 | `-0.122` | `[-0.333, +0.048]` | Y | n | n | n |

| Corrected run | meanR, picks | meanR, mechanic | [PF](glossary.md#pf-profit-factor), picks | PF, mechanic | [LOO](glossary.md#loo--leave-one-date-out) share positive |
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

**Next.** In [`next-steps.md`](next-steps.md#plan-20261013), P1 and the gate
read cite this run. Item 15's fetch sizes now come from it.

---

## 2026-10-14 — SPY-only benchmark registered (post hoc)

**`spy_benchmark` is registered and built, and it prints `NOT BUILT —
AWAITING SCRAPE`.** It asks whether the deployed picks beat a SPY call spread
bought on the same dates. No outcome exists yet. Nothing ships.

_Registration: [`spy_benchmark.md`](pre-registrations/f1_selection/benchmark/spy_benchmark.md),
accepted by default 2026-10-14 · era v4, exports of 2026-10-06, post-P3 tiers
· report: `backtests/study_output/spy_benchmark-latest.txt`._

**In production.** Nothing changes. The study ships no rule, and it is not a
[`programme_gate`](pre-registrations/f4_deployment/programme_gate.md) input:
its result is recorded beside the gate.

**It is post hoc.** It was proposed after `cost_sensitivity`, `direction_hit`
and the P1 same-ticker read were seen. Those reads make a negative result more
likely, so it is weaker evidence than a planned test.

**The design.** [`ARM SPY`](arm-index.md#spy_benchmark) is
`mechanical_benchmark`'s `ARM M1` wrap moved onto SPY. The module imports that
study's strike choice, pricing, deployed set, seal and criteria.

| Choice | Default | Printed beside it |
|---|---|---|
| Expiry | the pick's own expiry, as `ARM M1` | — |
| `SB-UNIT`, a date with several picks | one row per pick; SPY repeats; date-clustered CI | one row per date: mean pick R against the top-ranked pick's SPY wrap |
| Exit profile | `DEBIT_PROD` on both sides, gross | each side under its own [§5](../docs/deployment-rules.md#s5) row |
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

**Next.** P2 in [`next-steps.md`](next-steps.md#plan-20261013) waits on the
operator's approval of the 149-contract v4 fetch.

---

## 2026-10-14 — mechanical_benchmark: the mechanical spread beats the picks on their own tickers

_Corrected 2026-10-15: the `CONTRARY` survives a re-run after the spot fix and P3 ([entry](#2026-10-15--mechanical_benchmark-p1-corrected-the-contrary-survives-the-spot-fix-and-the-tier-port))._

**On v4, a fixed ATM/+5% call spread on the same ticker and expiry beat the
picks, gross of costs.** [`mechanical_benchmark`](arm-index.md#mechanical_benchmark)'s
`ARM M1` meets the `CONTRARY` condition. The model's choice of structure,
strike, expiry and timing added no value on these tickers, and on `ARM M1` it
subtracted. Nothing ships.

_Era v4 · exports of 2026-10-06 · run 2026-10-14 at git `4536515` plus the
two uncommitted 2026-10-13 build rulings · report:
`backtests/study_output/mechanical_benchmark-p1-20261014.txt`, pairs in
`mechanical_benchmark-pairs-p1-20261014.csv` · recorded in
[study-results](study-results/f1_selection/benchmark/mechanical_benchmark.md)._

**In production.** Nothing changes. The study ships no rule under any outcome,
and [`programme_gate`](pre-registrations/f4_deployment/programme_gate.md)
reads `WAIT` (below).

**The operator reads this first.** The
[registration](pre-registrations/f1_selection/benchmark/mechanical_benchmark.md#verdicts-worded-now)
says a `CONTRARY` is surfaced to the operator before any further study runs.
The report prints the same line. P2 and the P5 suite re-run wait on that.

**Evidence.** The run prints `SAME-TICKER READ — ARM U NOT BUILT`. Headline
basis: `DEBIT_PROD` on both sides, gross. Gain is the picks' paired
[meanR](glossary.md#meanr) minus the counterpart's, with a date-clustered
[CI95](glossary.md#ci95-date-clustered-bootstrap).

| Object | Pairs | Dates | Gain in R | CI95 | C0 | C1 | C2 | `CONTRARY` |
|---|---|---|---|---|---|---|---|---|
| `mechanical_benchmark` `ARM M1` (PRIMARY) | 405 | 208 | `-0.099` | `[-0.183, -0.023]` | Y | n | n | Y |
| `mechanical_benchmark` `ARM M2` (SECONDARY) | 345 | 191 | `-0.138` | `[-0.350, +0.032]` | Y | n | n | n |

| Object | meanR, picks | meanR, mechanic | [PF](glossary.md#pf-profit-factor), picks | PF, mechanic | [LOO](glossary.md#loo--leave-one-date-out) share positive |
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
  [§5](../docs/deployment-rules.md#s5) row, brings the CI's upper end to zero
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
P0 row of [next-steps](next-steps.md#plan-20261013).

| Input | Reads | Why |
|---|---|---|
| `PG-M` | `CONTRARY` | `ARM M1` meets the `CONTRARY` condition |
| `PG-D` | `STILL-OPEN` | [`dip_buy`](study-results/f1_selection/regime/dip_buy.md) has no verdict of record |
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

**Next.** In [`next-steps.md`](next-steps.md#plan-20261013), P1 is done and
item 15 is resolved for `ARM M1` and `ARM M2` on v4. The v3 and `ARM M2L`
legs and `ARM U` stay unfetched. P2 is the operator's choice.

---

## 2026-10-13 — programme_gate registered before any P1 result

**The kill rule is registered, and it reads `WAIT`.** If the picks do not beat
`mechanical_benchmark`'s same-ticker arms and `dip_buy` grades `NULL` or
`CONTRARY`, the flow-selection layer retires. If either read is positive, it
stays. Nothing ships.

_Registration: [`programme_gate.md`](pre-registrations/f4_deployment/programme_gate.md),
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
[`mechanical_benchmark`](arm-index.md#mechanical_benchmark)'s C0, C1 and C2,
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
([next-steps](next-steps.md#plan-20261013)).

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
  no PBO read ([`pbo_ledger`](arm-index.md#pbo_ledger)).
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
[next-steps](next-steps.md#plan-20261013).

---

## 2026-10-13 — earnings_vol: neither earnings structure pays, and the calendar's edge is the spread

**`earnings_vol` prints `NULL` on both arms.** A long ATM straddle and a long
ATM double calendar held across 25 names' earnings reports earn no return
clear of zero over 11 seasons. Neither moves with the book. Nothing ships.

_Registration: [`earnings_vol.md`](pre-registrations/f3_structure/earnings_vol.md),
accepted by default 2026-10-12 and saved before the fetch and the first run ·
era v4, exports 2026-10-06 · 272 in-sample events, 2024-Q1 → 2026-Q3 ·
report: `backtests/study_output/earnings_vol-latest.txt` · recorded in
[study-results](study-results/f3_structure/earnings_vol.md)._

**In production.** Nothing changes. Earnings vol is not a non-directional
sleeve for this book at mid fills, and it loses at natural fills.

### The graded arms

Return is P&L over the entry debit. CIs are clustered by earnings season (11
clusters). [MFE and MAE](glossary.md#mfe) are shares of the debit.

| Object | n | Mean | CI95 | Halves | MFE / MAE | Token |
|---|---|---|---|---|---|---|
| [`earnings_vol` ARM S](arm-index.md#earnings_vol), straddle, mid | 271 | +0.019 | [−0.085, +0.123] | +0.064 / −0.036 | +0.315 / −0.269 | `NULL` |
| `earnings_vol` ARM K, [double calendar](glossary.md#double-calendar), mid | 161 | +0.073 | [−0.024, +0.170] | +0.079 / +0.067 | +0.361 / −0.296 | `NULL` |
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
- **[PBO](arm-index.md#pbo_ledger) is 0.262** over the 8 printed configs. The
  graded calendar cell is the in-sample best in 77% of splits, which says it
  was the strongest cell, not that it is real.

**Next.** No new queue item. [`next-steps.md`](next-steps.md) item 10 closes.
The two non-directional ideas this session tested are both `NULL`.

---

## 2026-10-12 — index_vrp: a short SPY condor shares the book's bad months, not its bad days

**`index_vrp` prints `NO-TAIL-LINK`.** A monthly short SPY iron condor lost
money in two of the three stress windows where the book lost. On the book's
worst 5% of days it neither lost nor gained. Nothing ships.

_Registration: [`index_vrp.md`](pre-registrations/f3_structure/index_vrp.md),
accepted by default 2026-10-12 and saved before the first run · era v4,
exports 2026-10-06 · deployed book: 253 positions, 707 sessions · sleeve:
55 monthly cycles per underlying from 2022-03, real cached quotes · report:
`backtests/study_output/index_vrp-latest.txt` · recorded in
[study-results](study-results/f3_structure/index_vrp.md)._

**In production.** Nothing changes. Short index vol is still rejected as a
standalone trade (agent-trading 0047), and this study gives no reason to add
it as a sleeve.

### The premium

Neither underlying shows a [variance risk premium](glossary.md#vrp) in this
sample once the straddle is settled at expiry.

| Underlying | Premium, share of spot | CI95 | IV − RV, vol points | Token |
|---|---|---|---|---|
| SPY | +0.0019 | [−0.0057, +0.0086] | +1.15 [−0.85, +2.69] | `NO-PREMIUM` |
| GLD | −0.0053 | [−0.0140, +0.0030] | +0.16 | `NO-PREMIUM` |

SPY's high-VIX tercile is the one cell with a clear premium in vol form,
+3.41 points, CI95 [+1.56, +5.33]. It holds 14 cycles and is a descriptive
cut.

### The overlap, graded

Graded object: [`index_vrp` ARM C](arm-index.md#index_vrp), the SPY condor at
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

- **T5 compares two different sessions.** The [O2](arm-index.md#ruin_bound)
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

_Registration: [`direction_hit.md`](pre-registrations/f1_selection/signal/direction_hit.md),
accepted by default 2026-10-12 and saved before the first run · era v4,
exports 2026-10-06, 1,528 directional rows with a hit · v3 beside it, 782
rows · report: `backtests/study_output/direction_hit-latest.txt` · recorded
in [study-results](study-results/f1_selection/signal/direction_hit.md)._

**In production.** Nothing changes. The [direction hit](glossary.md#direction-hit)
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

| Object | Era | Out-of-sample rows, dates | [AUC](glossary.md#auc), CI95 | [Brier skill](glossary.md#brier-skill), CI95 |
|---|---|---|---|---|
| [`direction_hit`](arm-index.md#direction_hit) model, all directional | v4 | 1,140, 202 | 0.525 [0.484, 0.563] | −0.077 [−0.123, −0.032] |
| Same | v3 | 584, 90 | 0.564 [0.514, 0.614] | −0.135 [−0.212, −0.054] |
| Tier A/B, secondary | v4 | 453, 166 | 0.519 [0.468, 0.576] | −0.128 [−0.203, −0.051] |
| Tier A/B, secondary | v3 | 169, 55 | 0.486 [0.389, 0.585] | −0.182 [−0.345, −0.006] |

- **Worse than knowing nothing.** Every Brier skill is below zero. Predicting
  the training months' own hit rate beats the model.
- **No feature group helps.** [PBO](arm-index.md#pbo_ledger) is 0.085 on v4,
  because the intercept-only model is the in-sample best in 72% of splits.
- **The alternatives agree.** Stronger shrinkage (C = 0.1) gives AUC 0.524.
  A fixed 10-session hit, which no exit touches, gives 0.522.
- **v3 alone clears 0.5**, but its Brier skill is negative too.

### The univariate screen

Two of the 17 features pass [BH](glossary.md#bh) on v4. Neither is a usable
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
  [`ticker_class`](arm-index.md#ticker_class) found them no different on R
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

**Next.** A new [next-steps](next-steps.md#pick-up) item: refresh the stock-bar
cache and re-run. The forward read is `STILL-OPEN` behind the seal.

---

## 2026-10-12 — regime_map: Tier A on falling-market dates is the one cell both eras agree on

**Tier A makes money when SPY is below its 50-day SMA, and on mechanical
BEAR dates, in both eras. No other tier and market condition replicates
after correction.** These are the dates `dip_buy` waits on, seen from the
map. Nothing ships.

_Registration: [`regime_map.md`](pre-registrations/f1_selection/regime/regime_map.md),
accepted by default 2026-10-12 and saved before the first run · era v4,
exports 2026-10-06, 1,850 rows over 280 dates, R net of cost · v3 beside it,
795 rows, R gross · report: `backtests/study_output/regime_map-latest.txt` ·
recorded in [study-results](study-results/f1_selection/regime/regime_map.md)._

**In production.** Nothing changes. The map describes; a rule taken from a
cell needs its own registration, a PBO read and forward dates.

### What was graded

Each tier (A, B, C, VETO) against each of six market labels, one at a time:
76 cells per era. Each cell is graded against zero, with [BH](glossary.md#bh)
across the era's whole map. A cell needs 30 positions and 10 dates, or it
prints `THIN` ([`regime_map`](arm-index.md#regime_map)).

### The two replicated cells

| Object | Era | Positions, dates | [meanR](glossary.md#meanr), CI95 | BH q | [MFE](glossary.md#mfe) / MAE | [Capture](glossary.md#capture) |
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
  ([§1.4](../docs/deployment-rules.md#s1)).
- [`dip_buy DB1`](arm-index.md#dip_buy) stays the graded dip-minus-above
  contrast. This map grades each half against zero only.

**Next.** The two cells are read forward once the seal lifts. They join
[next-steps item 6](next-steps.md#pick-up).

---

## 2026-10-12 — adaptive_ladder: the walk-forward adapter beats M0 once, on a menu built in hindsight

**The adapter prints `ADAPTS` on the in-sample v4 dates, but the whole gain
is one switch to a rule the exploratory read had already picked.** In April
2026 it left the shipped ladder for bull_call_spreads ranked lowest score
first, and stayed there. Before that it held the shipped ladder. On v3 it
never switches. Nothing ships.

_Registration: [`adaptive_ladder.md`](pre-registrations/f1_selection/regime/adaptive_ladder.md),
accepted by default 2026-10-12 · era v4, exports 2026-10-06, 1,753 non-veto
rows over 278 dates, 224 graded · v3 beside it, R gross of cost · report:
`backtests/study_output/adaptive_ladder-latest.txt` · recorded in
[study-results](study-results/f1_selection/regime/adaptive_ladder.md)._

**In production.** Nothing changes. A forward `ADAPTS` would at most let the
operator consider a deployment-rules change.

### What was graded

A fixed procedure, not a rule. Six selection rules form the menu
([`adaptive_ladder M0–M5`](arm-index.md#adaptive_ladder)). On the first
signal date of each month the adapter scores every rule on positions whose
exit came before that date, over the last 120 days. It switches when a
challenger with 20 positions has a lower bound above the incumbent's mean.
The graded figure is adapter minus `M0` in [slot R](glossary.md#slot-r) per
date, with a month-block [CI](glossary.md#ci).

### Walk-forward, v4, in-sample dates

| Book | Positions | [meanR](glossary.md#meanr) | Slot R per date | Total R | Max drawdown, R |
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
- **[PBO](arm-index.md#pbo_ledger) 0.16** over the 18 books. `M5` is the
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
[next-steps item 6](next-steps.md#pick-up).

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

Tier A+B [R](glossary.md#r), regressed on the underlying's own return over
the hold.

| Era | Slope | R² | R at zero move, [CI95](glossary.md#ci) | Positions |
|---|---|---|---|---|
| v4 | +4.68 | 0.47 | +0.005 [−0.057, +0.059] | 741 |
| v3 | +4.66 | 0.43 | +0.127 [+0.035, +0.238] | 294 |

The slope is the same in both eras. What v4 lacks is the intercept: with no
move, a v4 pick earns nothing. It also lacks the rising underlyings, so the
v3-to-v4 gap is mostly the tape.

### The vetoes carry the v4 edge

Each null draws three random plays per date from a pool, 10,000 times. The
table gives the percentile of the ladder's A/B-only top-3
[meanR](glossary.md#meanr) in that null.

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

A [PBO](arm-index.md#pbo_ledger) read over 28 single-feature selection rules
puts the selection's overfitting odds at 0.48 on v4 and 0.33 on v3. One rule
ranked high in both: Tier A/B on a [dip date](glossary.md#dip-date). It is
the most frequent in-sample winner on v3 and second on v4.

| Tier A, v4 | meanR, CI95 |
|---|---|
| Dip dates | +0.332 [+0.14, +0.52] |
| Above dates | +0.026 [−0.11, +0.17] |

### Three hypotheses, one registered

| Hypothesis | Where it went |
|---|---|
| Tier A/B do better on dip dates | Registered as [`dip_buy`](pre-registrations/f1_selection/regime/dip_buy.md), forward only |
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

_Registration: [`dip_buy.md`](pre-registrations/f1_selection/regime/dip_buy.md),
accepted by default 2026-10-12 · era v4, exports 2026-10-06, v3 beside it ·
report: `backtests/study_output/dip_buy-latest.txt` · recorded in
[study-results](study-results/f1_selection/regime/dip_buy.md)._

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
[seal](pre-registrations/f4_deployment/holdout_seal.md)'s list closed on
2026-10-09. Its forward read waits for the unseal.

**Expected wait.** SPY was below its SMA on 21% of v4 signal dates. At that
rate the dip arm needs about 142 forward signal dates, roughly seven months.
In a steady rally it may never fill.

### In-sample context, post hoc

| Object | v4 | v3 |
|---|---|---|
| [`dip_buy DB1`](arm-index.md#dip_buy), dip minus above | +0.096 [−0.164, +0.322] | +0.199 [−0.050, +0.428] |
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
[next-steps item 4](next-steps.md#pick-up).

**Next.** `dip_buy` joins the forward reads waiting on dates in
[next-steps item 6](next-steps.md#pick-up).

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
  can approve ([next-steps item 15](next-steps.md#pick-up)).

---

## 2026-10-09 — `holdout_seal` accepted by default: sealed from 2026-09-23

**The holdout seal now starts on 2026-09-23, not 2026-08-11.** Research code
reads no outcome on a signal date from 2026-09-23 on until 40 of those dates
have priced and the one registered Tier A/B read has run. Nothing ships.

_Registration: [`holdout_seal.md`](pre-registrations/f4_deployment/holdout_seal.md),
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

**Next.** [§2.2](next-steps.md#s2-2) can run `v4_bridge` now on
2026-08-11 → 2026-09-22. [§2.6](next-steps.md#s2-6)'s triggers read unsealed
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
[arm-index](arm-index.md#narrow_to_fit)._

### The rule

- A narrowed debit spread whose net debit is under 20% of its width is
  refused into `narrow_no_fit`, reason `below_net_floor`. The walk does not
  step on to a narrower strike.
- Credit spreads are never floored. A tiny credit leaves max loss near the
  width, so it cannot size up.
- It answers [next-steps §0, item 14](next-steps.md#pick-up): MU 2026-09-21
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
[§4](../docs/deployment-rules.md#s4) bear sleeve.

_Era v4 · exports 2026-10-06 23:39 · book 1,850 rows · report
`backtests/study_output/index_bear_hedge-latest.txt` · recorded in
[study-results](study-results/f5_hedging/index_bear_hedge.md) · labels in
[arm-index](arm-index.md#index_bear_hedge). The v3 run is filed as
`backtests/study_output/index_bear_hedge-v3-20261009.txt`._

### The forward lines

| Line | As printed |
|---|---|
| headline | `FORWARD VERDICT (headline, floor 5 episodes): STILL-OPEN` |
| declared secondary | `FORWARD EARLY READ (declared secondary, floor 2 episodes): STILL-OPEN` |

The registration was accepted by default on 2026-10-09 with OD4 set to forward only. Every
open decision is answered beside the text it amends in the
[registration](pre-registrations/f5_hedging/index_bear_hedge.md).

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
| full-span [MTM](glossary.md#mark-to-market-basis) [maxDD](glossary.md#maxdd), book alone | −$52,075 | −$17,456 |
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

Item 13 in [`next-steps.md`](next-steps.md) closes. The forward read re-runs when the holdout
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
[accepted by default](pre-registrations/f2_management/bear_fast_exit.md)
on 2026-10-09._

| Era | Role | Bear-debit rows | Dates |
|---|---|---|---|
| v4 | Primary | 686 | 261 |
| v3 | Replication | 329 | 109 |

### Headline: $0.65 per contract, no slippage

[Net R](glossary.md#net-r) with date-clustered [CIs](glossary.md#ci). ΔR is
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
  [`hedge_portfolio`](arm-index.md#hedge_portfolio) can price that.

**Next.** The fast-exit bullet in [`next-steps.md`](next-steps.md) §2.4 is
closed as a loss cut. C7 reads once, when the seal lifts. No new item.

---

## 2026-10-09 — `ruin_bound` — refusing the unaffordable pick keeps ruin away; nothing passes at $1,000

**At $500 the safest eligible cell is net cap 2.50 with the F2 refusal and no
guardrail (`SAFEST ELIGIBLE CELL: N250-F2 G-none`). At the operator's $1,000
sizing no cell meets the bounds.** Nothing ships: the study is a reading for
the operator, and `config/account-sim.yml` is unchanged.

_Era v4, exports of `2026-10-06`. The book holds 1,850 rows on 280 dates,
none on or after the seal. The
[registration](pre-registrations/f4_deployment/ruin_bound.md) was accepted by
default on `2026-10-09`. The run drew 5,000 paths, seed `20261009`._

The study resamples the account walk in blocks. It asks which of 24
configurations earns the most while ruin stays under fixed bounds. Ruin means
losing half the account. The configurations are six cap cells times four
guardrails ([arms](arm-index.md#ruin_bound)).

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

**Next.** [Next-steps item 5](next-steps.md#waiting-on-the-operator) gains this
reading. Whether F2 should be the primary arm stays a question for a new
registration. Nothing changes the tracked cap until the operator does it by
hand.

---

## 2026-10-09 — cost sensitivity (N1): both tiers vanish, and there was no gross edge to lose

**Neither tier has a measured edge on v4, net of costs or before them.**
[`cost_sensitivity`](arm-index.md#cost_sensitivity) printed `VANISHES` for
Tier A and Tier B at $0.65 per contract with no slippage. Both tiers' gross
intervals already include zero, so commission does not remove an edge.

**In production.** Nothing changes; the registration ships no rule. Under its
`VANISHES` wording, exit tuning on both tiers stops until a later book shows an
edge. Deployment stays an operator decision
([deployment-evidence](deployment-evidence.md#caveats-on-the-ladder-as-a-whole)).

_Era v4, exports `2026-10-06 23:39`, sha `4004356`. The deployed top-3/day set
is 582 positions on 249 dates, `2024-01-10 → 2026-09-22`.
[Record](study-results/f2_management/cost_sensitivity.md)._

### Registration

Accepted by default on 2026-10-09
([registration](pre-registrations/f2_management/cost_sensitivity.md)). The
draft predated the 2026-09-24 commission-only re-price, so the stored R is
already net of the `ARM X` commission. The study adds `cost_total` back to get
gross R and charges every arm on that.

### ARM X, the graded arm

[meanR](glossary.md#meanr), [CI](glossary.md#ci) and [PF](glossary.md#pf) are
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

N1 closes in [next-steps](next-steps.md). It adds no new item. The missing
gross edge on v4 is the existing "v4 transfer is unvalidated" caveat, now
measured.

---

## 2026-10-09 — mechanical_benchmark — not built yet, awaiting a scrape; nothing ships

The study cannot yet say whether the picks beat a mechanical call spread. Its
census runs first and stops at `NOT BUILT — AWAITING SCRAPE`, because most
counterpart legs are not cached. Nothing ships.

_Era v4, with v3 as the stability read · exports 2026-10-06 23:39 · report:
`backtests/study_output/mechanical_benchmark-latest.txt` · recorded in
[study-results](study-results/f1_selection/benchmark/mechanical_benchmark.md)._

**In production.** Nothing changes.

**What the census found (v4).**

| Arm | Built | Awaiting fetch | Dropped | Contracts to fetch |
|---|---|---|---|---|
| [`ARM M1`](arm-index.md#mechanical_benchmark) | 168 | 275 | 139 | 399 |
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
[pre-registration](pre-registrations/f1_selection/benchmark/mechanical_benchmark.md). Two
matter most. The counterpart uses the pick's own expiry. The strike choice
reads only rows dated on or before the signal date.

**Next.** A new queue item in [`next-steps.md`](next-steps.md) (item 15): the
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
[study-results](study-results/f4_deployment/narrow_to_fit.md) · labels in
[arm-index](arm-index.md#narrow_to_fit)._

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

[N1–N5](arm-index.md#narrow_to_fit) are the registered criteria;
[meanR](glossary.md#meanr) and [maxDD](glossary.md#maxdd) are in the glossary.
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
[probability of backtest overfitting](arm-index.md#pbo_ledger) (PBO) is the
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

**Next.** [`next-steps.md`](next-steps.md) §0 replaces the scrape state with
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
[`ticker_class`](pre-registrations/f1_selection/benchmark/ticker_class.md), labels in
[arm-index](arm-index.md#ticker_class)._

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
  drawdown. This overlaps the existing [bear_position_study](study-results/f1_selection/bear/bear_position_study.md)
  demotion, since 80% of G1 is bear. No new cut is graded here.
- **PBO ties.** 2,333 of 12,870 CSCV splits land exactly on the median, and PBO counts them
  against the selection.
- **The forward read** is STILL-OPEN with 0 forward dates.

**Next.** No queue change. The forward grade re-runs P1 once each side has 30 signal
dates after 2026-10-07.

### Addendum: regime, exploratory

**The `mech_cell` regime does not explain the gap; the late-2025 period does.** This read is
exploratory. It grades nothing and files nothing. The forward study
[`ticker_class_regime`](pre-registrations/f1_selection/benchmark/ticker_class_regime.md) was drafted and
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
[deployment-evidence](deployment-evidence.md#sizing-and-drawdown-candidates--open-2026-10-06),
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
redo ([`next-steps.md`](next-steps.md) §0 step 2).

---

## 2026-10-01 — entry window, and `narrow_to_fit`'s cached cells

**A bigger stop does not rescue the 1-contract floor.** Every cached
take-the-floor cell of [`narrow_to_fit`](pre-registrations/f4_deployment/narrow_to_fit.md)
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
  ([next-steps §2.11](next-steps.md#s2-11)).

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
| BEAR_HE clause | [§5](../docs/deployment-rules.md#s5) stands; an observation until its census is powered |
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
[`deployment-rules.md`](../docs/deployment-rules.md).

| Provenance | Value |
|---|---|
| Era, exports | v4, pulled 2026-09-27 15:57 |
| Rows | 1,012 real, 2,029 proxy, 3,346 analysis |
| Pooled book | 1,795 rows over 280 dates, 2024-01-10 to 2026-09-22 |
| Code | `de5a6f3` plus the uncommitted work of 09-24 to 09-28 |
| Records | [study-results](study-results/), one new v4 section per study |

### The rulings as built

Each is folded as `Resolved at build (2026-09-28)` into the
[architecture](../docs/architecture.md) and the registrations whose gate it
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

- **Gap-up prohibition, [§4](../docs/deployment-rules.md#s4).**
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

**Next.** [`next-steps.md`](next-steps.md) §2.11 closes the loader and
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
nothing was appended to [study-results](study-results/). A verdict printed on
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
[harness](../scripts/backtest_study/lib/harness.py) and admits it only if the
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
| [`hedge_timing`](arm-index.md#hedge_timing) | H3-GAP `CONTRARY` | H3-GAP `NULL`; H4-CHOP and H4-GAP `UNSTABLE` |
| [`hedge_sizing`](arm-index.md#hedge_sizing) | D1 candidates 4; D2, D3 `NOT MET` | D1 `NOT MET`; D2, D3 `MET` |
| `mech_regime_recut` | `OR-VETO REJECTED` | `OR-veto passes this criterion` |
| `volume_signal` | `PATH-VOL-PROXY` | `NULL` |
| `selection_order` | `ORDERING-IS-NOISE` | `UNDERPOWERED` |
| `concurrency_correlation` | `RESTATEMENT` | `NOISE` |
| `hedge_portfolio` admitted arm | `PRECONDITION-NULL` | `UNDERPOWERED` |
| [`financed_spread`](arm-index.md#financed_spread) | F4-d20 $100 `RE-WRAP` | F4-d10 pt50 and $100 `RE-WRAP`; every F4-d20 cell `UNDERPOWERED` |
| [`exit_from_text`](arm-index.md#exit_from_text) | E2 MECH LVOL N=3 `CANDIDATE` | every cell `UNDERPOWERED`; 5 of 1,241 rows passed its gate |
| `ladder_overlay` | every v4 cell `NULL` | L-F4, L-T0 and L-T0-TEF `UNDERPOWERED` |
| `bear_arm`, `v4_bridge`, `hedge_portfolio`, `portfolio_delta`, `ml_combination`, `bear_rewrap` | — | same verdict tokens, numbers moved |
| `text_features`, `staged_exit`, `next_day_move`, `bear_giveback`, `regime_gap_reread`, `emission_timing` | — | numbers only |

The `hedge_timing` line matters most once the book is fixed. H3-GAP is the only
support left for the gap-up prohibition in
[§4](../docs/deployment-rules.md#s4). If a valid run also prints `NULL`, the
prohibition has no study behind it.

### What changed since the 09-19 run

The re-price and the pricing rules are in the 2026-09-23 and 2026-09-24
entries below. In one list:

- **The whole book was re-priced on 2026-09-24.** It first ran at $0.65 a
  contract plus 25% of the quoted spread, then again commission-only
  ([entry](#2026-09-24-latest--backtest-costs--commission-only-the-operator-fills-spreads-at-the-mid)).
  The end-of-data guard stamps `path_status` and `path_data_end`. BacktestResults went
  from 603 to 972 rows.
- **Repairs on the tabs.** Two concurrent sessions left 461 duplicate keys,
  repaired by a `--cache-only --redo`. The 2025-07-29 EEM and COIN orphans and
  the corrupt IBIT "bot" row were deleted. All 99 plays that left
  BacktestResults are on BacktestProxy.
- **Junk quotes** ([entry](#2026-09-24-earlier--backtest-pricing--a-junk-quote-is-no-longer-a-price-a-mark-or-a-spread)).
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
  ([architecture](../docs/architecture.md)).

### A descriptive read of the re-priced book

Not a registered study, and computed on the 972-row export, before the 19 new
dates. It was not recomputed on this export.

| Cut | Result |
|---|---|
| Closed book | −$25 a trade, CI −$108 to +$59: no edge |
| A/B against C ([ladder](glossary.md#tier-ladder-abcveto)) | holds |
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
  ([next-steps](next-steps.md) §0).

**Next.** The loader rulings go to the top of
[next-steps](next-steps.md#s2-11) §2.11. The suite re-runs, and records, after
them.

---

## 2026-09-24 (latest) — backtest costs — commission only; the operator fills spreads at the mid

The backtest now charges commission and no slippage. The operator fills
spreads at the combo mid on entry and on exit, so the 25%-of-spread charge
was a cost the account does not pay. Both v4 tabs were re-priced. Net P&L
on BacktestResults moved from −$50.4k to −$7.1k. Gross is unchanged, so the
book still shows no edge before costs.

_Operator decision 2026-09-24 · `config/backtest.yml`
`slippage_frac_of_spread` 0.25 → 0, commission stays $0.65 · `--redo
--cache-only`, signals 2024-01-10 to 2026-09-23 · before:
`_snapshot-*-pre-commission-only-20260924.csv` in `backtests/to_evaluate/`._

### The re-run

Final tabs, after the 32 orphan rows below were deleted. "Before" is the
pre-change snapshot restricted to the rows still on the tab.

| Tab | Measure | Before (0.25) | After (commission only) |
|---|---|---|---|
| BacktestResults | Priced rows | 970 | 972 |
| BacktestResults | Net P&L | −$50,373 | −$7,137 |
| BacktestResults | Total cost | $51,410 | $7,214 |
| BacktestResults | Gross P&L | +$1,037 | +$77 |
| BacktestResults | Win rate | 47.9% | 49.6% |
| BacktestProxy | Priced rows | 697 | 697 |
| BacktestProxy | Net P&L | −$50,998 | −$14,955 |
| BacktestProxy | Total cost | $42,530 | $6,487 |
| BacktestProxy | Gross P&L | −$8,468 | −$8,468 |

On the 970 BacktestResults rows that match by identity key, gross moved on
one row. GLD 2026-08-25 held one day longer because its cache gained a day.
The rest of the gross change is two GLD rows that moved over from the proxy.
A commission-only row costs $2.60 at the median and $122.20 at most (HYG, 47
contracts).

### Why the change is not tuning

The [cost_sensitivity](pre-registrations/f2_management/cost_sensitivity.md)
anti-tuning rule bars a cost level chosen to make the edge survive. This one
rests on the operator's order practice, not on a result. It was still made
after the −$50.2k was seen, and the registration says so. The 25% point stays
in the sweep. The registration is still a DRAFT.

Not measured: mid orders that never fill, and the gap between the EOD mid and
the fill-time mid. Flex records the fill price, not the quote.

### 32 orphan rows deleted

- **32 orphan rows, 3 on BacktestResults and 29 on BacktestProxy.** No play on
  AnalysisClaude matched them, so no `--redo` could reach them. They were
  uncosted or on the old cost basis, and studies loaded them. The operator
  deleted them 2026-09-24. Both tabs now have 0 orphans and 0 duplicate keys.
  Copies are in `_snapshot-*-pre-orphan-delete-20260924.csv`.
- **BacktestResults.** IBIT with `signal_date = "bot"`, and EEM and COIN
  2025-07-29, `cost_basis = full`, written 2026-08-21.
- **The "bot" row was damaged on the Sheet, not written that way.** Another
  session's `--redo` wrote it as IBIT 2025-07-16. Its first 47 columns still
  matched that row. Its last six (`pct_stale_days` to `path_data_end`) came
  from a different row. No code in the repo writes "bot".

  | Cell | As the run wrote it | On the Sheet |
  |---|---|---|
  | `signal_date` | 2025-07-16 | bot |
  | `cost_total` | $36.60 | $450.80 |
  | `cost_basis` | full | no_spread_exit |
  | `path_data_end` | 2025-08-29 | 2026-09-16 |
  | Last six columns from | IBIT 2025-07-16 | LQD 2026-07-13 |
  | Time | written 12:52 | damaged before the 13:06 re-run |

  The pattern matches the 2026-09-23 partial-range sort in the Sheets UI,
  plus a typed cell.
- **The rest of the tab is clean.** The 13:06 `--redo` rewrote every other
  row. The final tab matches that run's output cell for cell on 972 rows. The
  "bot" row survived only because no `--redo` date range covers an
  unparseable date.
- **BacktestProxy.** All 29 are `no_history` rows from 2026-08-21 to 08-27.
  They sit on 2024-09-16, 2025-07-29, 2025-09-10 and 2025-09-18. Three of
  those are the known double-analysis dates, so those rows most likely
  backtest the discarded run's plays. 2025-07-29 is not on that list, and why
  its rows orphaned is unexplained. 7 of the 29 carry a realized P&L.
- **No row was lost.** A first reading said the re-run dropped 24 proxy rows
  on those dates. It did not: all 24 were rewritten at 13:06.
- **A second proxy `--redo` ran at the same time,** from another session,
  12:53, without `--cache-only`. Its rows do not appear on the tab, and the
  tab has no duplicate keys.

---

## 2026-09-24 (earlier) — backtest pricing — a junk quote is no longer a price, a mark or a spread

A quote with no bid, or wider than twice the legacy Cboe width limit, is now
JUNK. The backtest no longer charges slippage on its spread, marks a day at its
mid, or fills a bought leg at its ask. It ships in the working tree,
uncommitted; no stored row and no Sheets tab changed. Total cost on the local
re-run fell from $226k to $51k, and gross P&L fell to about zero.

_Local re-run, `--cache-only`, `sheet_tab: null` · signals 2024-01-01 to
2026-09-23 · before: `backtests/results.csv`, 1,020 rows (full-tab `--redo`
of 2026-09-24, copied aside as `results_pre-junkquote_20260924.csv`) · after:
993 rows · 985 rows match on (date, ticker, play, structure)._

### The rule

Two operator rulings, both 2026-09-24. A quote is junk when `bid <= 0`, or
`ask − bid > mid`, or `ask − bid > 2 × W(bid)`. W is the legacy Cboe maximum
bid/ask differential that market makers once had to quote inside (Cboe Rule 8.7
bid/ask differentials); the table is in the reference linked below. **The 2×
multiplier is a judgement call, not from the source**: the old limit bound a
live quote, and an end-of-day snapshot is looser. The mid test stays because it
catches tiny quotes the width test misses, such as `0.02 × 0.07`. One
predicate, `simulate._is_junk_quote`, feeds every consumer. The full table is in
[backtest-reference](../docs/backtest-reference.md#notes).

- **Cost.** A junk leg-side pays commission only. `cost_basis` reads
  `no_spread_<side>`.
- **Marks.** A junk day marks at its `Latest` when the contract traded that
  day. Otherwise the last good mark is carried and tagged `barchart_stale`.
- **B5.** When a junk quote has no bid, the carried mark is capped at
  `_zero_bid_mark` (`ask/2`, or 0). A dead contract is never carried at an
  older, higher mark.
- **Entry.** A sold leg into no bid fills at 0. A traded contract fills at its
  print. A sold leg with a bid fills at the bid. A bought leg with no trade is
  refused as `junk_entry_quote`.

### The HYG row that exposed it

HYG 2024-05-15, bull put spread 76/74, 5 contracts, 0.21 credit. The 74P was
quoted `0.09 × 5.00` against a 0.11 trade. Its mid of 2.545 clamped the spread's
value to 0, so the profit target fired on day one.

| | Before | After |
|---|---|---|
| Exit | profit_target, day 1 | profit_target, day 20 |
| Gross P&L | $105.00 | $85.00 |
| `cost_total` | $1,250.50 | $23.00 |
| `cost_basis` | full | no_spread_entry_exit |
| Net P&L | −$1,145.50 | +$62.00 |

### The re-run

| Measure | Before | After |
|---|---|---|
| Rows | 1,020 | 993 |
| Gross P&L, all rows | +$10,536 | +$20,546 |
| Total cost, all rows | $226,303 | $131,784 |
| Gross P&L, 985 matched rows | +$13,709 | +$18,474 |
| Cost, 985 matched rows | $193,759 | $130,895 |
| Matched rows whose net P&L moved > $1 | — | 98 |
| Refused `junk_entry_quote` | — | 22 (12 HYG) |
| Rows with cost > 50% of \|gross\| | — | 135 |

| Ticker | Cost before | Cost after |
|---|---|---|
| HYG | $62,876 | $14,040 |
| KRE | $10,592 | $3,852 |
| EWZ | $9,043 | $2,428 |
| XLE | $8,714 | $2,748 |
| EEM | $4,654 | $924 |
| MU | $6,592 | $6,516 |
| SMH | $6,498 | $6,565 |
| NVDA | $6,074 | $6,074 |

Of the 35 rows that left, 22 are junk refusals. The rest are cache state, not
this rule: GLD and MU contracts whose cached history no longer reaches the
signal date on a `--cache-only` run. The 8 new rows are the same effect.

### The width line, added the same day

The first line (`spread > mid` alone) left quotes like HYG 2024-04-12's 76P,
`1.88 × 5.00` against a 1.91 trade, as clean. Its mid fired the profit target
on day one and it paid $1,872 of slippage. The width line makes it junk.

| Measure | Mid line only | Mid + width line |
|---|---|---|
| Rows | 993 | 970 |
| Gross P&L | +$20,546 | +$1,037 |
| Total cost | $131,784 | $51,410 |
| HYG cost | $14,040 | $4,684 |
| Rows with cost > 50% of \|gross\| | 135 | 60 |
| Refused `junk_entry_quote` | 22 | 48 (16 HYG) |
| HYG 2024-04-12: exit | profit_target, day 1 | dollar_stop, day 44 |
| HYG 2024-04-12: cost, net | $1,903, −$175 | $31, −$499 |

Gross P&L fell because the mids of wide quotes had been booking profit
targets. What cost remains sits mostly on large counts of cheap spreads (22 to
33 contracts) against quotes inside the line.

Research mirrors now diverge from production; none was changed. They are
filed in [next-steps §2.11](next-steps.md#s2-11).

---

## 2026-09-23 (evening) — mtm_curve — the book equity curve was gross of costs, the rows were net

The mark-to-market curve now charges each row's `cost_total`, so it reconciles
against that row's own `realized_pnl_abs` again. Nothing ships: no study ran and
no stored row changed. `tests/test_mtm_curve.py` still fails on the export, for
a second and separate defect described below.

_Era v4 · exports as pulled 2026-09-23 · 669 result rows, 1,396 pooled
positions · no study run._

### The defect in the curve

`simulate.py::_apply_costs` charges commission and slippage once and subtracts
the total from `realized_pnl_abs` and `realized_pnl_pct`. It leaves
`daily_pnl_csv` gross, and says so. `lib/mtm_curve.py` builds the whole book
equity curve from `daily_pnl_csv`, and gate G-MTM compares that curve's exit
mark against `realized_pnl_abs`. Since the cost model was turned on
(2026-09-22, commit 8831f96) the two are on different bases, so G-MTM read every
transaction cost as a disagreement.

| Row | Marked exit | Booked | Gap | Row's `cost_total` |
|---|---|---|---|---|
| INTC 2026-06-12 bull put spread | 360.00 | 344.40 | 15.60 | 15.60 |
| MU 2026-07-07 bear put spread | -1,148.50 | -1,403.60 | 255.10 | 255.10 |

Both rows hold one contract, and each gap is that row's own round-trip charge to
the cent. All 71 mismatches on the export have this one cause.

### The fix

`book_curves` subtracts `row_cost(rec)` from a position's exit mark under target
`stored_row`. The charge lands on the exit session, because that is the only day
the row dates it: `_apply_costs` records one figure and no entry-side or
exit-side split. Under target `position_dollars` the marks stay gross, since
that target is a replay through the frozen harness, which predates the cost
model. A row whose `cost_total` is blank is charged nothing, so every figure
recorded before 2026-09-22 comes back unchanged. `BookCurves.n_cost_netted`
counts the positions that were charged.

### The second defect: the export's cost columns are corrupt

The last four columns of `BacktestResults` did not survive the write to the tab.
On the export, the 71 rows written 2026-09-22 carry a blank `pct_stale_days`,
`cost_total`, `cost_basis` and `exit_fill`, and 16 of those values landed on
unrelated rows, including rows written weeks earlier. The local run files
`backtests/results_20260922_*.csv` hold the right values: on all 80 of their
rows `cost_total` equals the marked exit minus the booked dollars, to the cent.

| Check on the export | Rows |
|---|---|
| Netted of costs | 71 |
| Of those, `cost_total` blank | 55 |
| Of those, carrying another row's `cost_total` | 16 |
| Older rows carrying a spilled `cost_total` | 54 |

A repaired copy of the export, rebuilt from the local run files, reconciles
1,396 of 1,396 positions at $0.00 and leaves the realized curve byte-identical
to `account_sim.equity_curve`. That is the evidence the code fix is right. The
repair was not installed: the tab itself still holds the corrupt copy, so the
next `export_tabs.py` run would undo it.

### What happens next

One queue item, not yet written into [`next-steps.md`](next-steps.md) because
another session holds that file. Repair the `BacktestResults` tab's last four
columns from the local run files, then re-export. Until that lands,
`hedge_portfolio` and `tests/test_mtm_curve.py` fail G-MTM, which is the right
answer on a book whose rows contradict themselves.

---

## 2026-09-23 (later) — backtest engine — a simulated path may no longer outlive its price data

No exit rule fires on a day after the last real quote. Nothing ships beyond the
code change: no stored row was re-priced, no study ran, and the two new columns
are blank on every row already written.

_Era v4 · code change only, no export re-pulled · the defect was measured on the
local run of 24 backfilled June–July 2026 dates recorded
[above](#2026-09-23--junejuly-2026-backfill--24-dates-analysed-on-v4-11-priced-the-rest-pending)._

**The defect.** `path_cap_days` is 120 and `_snap_asof` carries the last scrape
forward over every later day, so a July signal simulated into November against
frozen marks. The engine had no guard for it. Two kinds of row came out of that:
a rule fired on a session that had not happened, or a play with no exit was
stamped `cap_open` at the cap as if the path had genuinely run that long.

| In the local run of 24 dates | Count |
|---|---|
| Simulated | 154 |
| Genuine outcome | 133 |
| `cap_open` on carried marks | 11 |
| A rule fired after the last real quote | 10 |

**The rule.** The last real quote, for a position, is the earliest of its legs'
last real sessions. A spread is only as live as its deadest leg: once one leg
stops printing, the net mark is part frozen. Interior gaps truncate nothing —
this is each leg's last session, not a run of consecutive ones.

**The behaviour.** A position still open when the data stops is marked there and
kept. `days_held` and the realized P&L are that day's, and `exit_reason` is
`cap_open` rather than `expired`, because the path did not reach expiry. The
marked path, MFE/MAE and `pnl_at_cap_pct` still span the whole grid, so a play
that exits before its data ends is unchanged.

**The columns.** `path_status` and `path_data_end`, appended at the end of both
backtest tabs. `path_data_end` is the ISO date of that last real quote.
Definitions: [backtest-reference](../docs/backtest-reference.md).

| `path_status` | The exit |
|---|---|
| `complete` | fired on a day every leg quoted for itself |
| `carried` | fired on a day a leg's mark was carried into, which an interior gap can still produce |
| `open_at_data_end` | never fired; the data stopped first |

**Stored rows written before today may hold a fabricated exit, and nothing on
them says so.** Both columns are blank there, and blank means unknown rather
than clean. The known population is the June–July 2026 run in the table above:
11 rows stamped `cap_open` on carried marks and 10 whose rule fired after the
last quote. Two of those rows reached `BacktestResults` — `GLW` on 2026-07-16
and `VLO` on 2026-07-30. No count is claimed for v3 or for earlier v4 dates,
because the defect was never measured there.

**Next.** [`next-steps.md`](next-steps.md) gains nothing new; the re-price
decision on the stored book already sits with the operator. The tab headers owe
the two columns before the next append, which is
`python3 scripts/align_tab_headers.py`.

## 2026-09-23 — backtest pricing — Black-Scholes is abolished; four entry refusals, real per-leg greeks

The backtest no longer produces a model price, delta or IV. Nothing ships
beyond that code change: no stored row was re-priced and no study ran. The
operator ruled it; the proxy's `bs` tier was already off, and now the main
backtest's is gone too.

_Uncommitted working tree, `main`, 2026-09-23. Reference:
[No model prices](../docs/backtest-reference.md#no-model-prices-2026-09-23)._

### The rule

| Case | Behaviour |
|---|---|
| Entry leg with no real price | Refused, `no_real_entry_price` |
| Path day with no new quote | Last real mark carried, tagged stale past 5 days |
| `bs` in a source list, or `proxy.bs_fallback: true` | The run refuses to start |

### Two defects it exposed

**A credit priced to a debit was sized on a fake premium.** TLT 2025-04-04, a
90/85 bull put spread, filled the 85P at a stale 1.61 Open. Its quote was
0.68/0.81. The entry netted a 0.35 debit, and the sizer bought 38 contracts
against about $500 of risk each. The old docstring called this case
conservative. It was the opposite. It is now refused as `credit_priced_to_debit`.

**One corrupt cache file set a whole position's underlying and greeks.**
`META_20270115_630.00P.csv` held another contract's history: `Price~` near $155
against about $640 on every sibling. Non-anchor legs took a Black-Scholes delta
at the anchor's IV and underlying, so that one file reached every leg. The file
is quarantined in `backtests/option_history_cache/_quarantine/`, never deleted.

### What changed in code

| Change | Where |
|---|---|
| `bs` pricer, `_bs_delta`, yfinance underlying fetch deleted | `scripts/backtest/helpers.py`, `simulate.py` |
| Proxy `bs_options_hist` rung deleted | `scripts/backtest/proxy.py` |
| `credit_priced_to_debit` and `non_monotonic_entry_quote` refusals added | `simulate.py`, `classify.CREDIT_STRUCTURES` |
| Each leg's `delta`, `iv`, `Price~` read from its own row | `simulate.py` |
| `entry_underlying` = median of the legs' `Price~` | `simulate.py` |
| A fetch more than 25% off its same-expiry siblings is refused | `shared/history.py` |

The underlying OHLC cache was considered for `entry_underlying` and the guard,
and rejected. It is split-adjusted while `Price~` is as-traded, so it disagrees
with 2,112 good option files by exact split multiples.

### Dry-run check

| Date | Result |
|---|---|
| 2025-04-04 | TLT refused as `credit_priced_to_debit`; XLI refused as `no_real_entry_price` |
| 2026-07-16 | META unpriced: its 630P anchor is quarantined; 7 plays priced with real greeks |

Both runs were cache-only against a local-only config.

### What is unresolved

- The stored book was priced under the old rules. `bs`-tagged rows and the TLT
  row stay in the tabs until a dated `--redo`. That is an operator decision.
- A research sensitivity tier still prices by Black-Scholes:
  `overlay_campaign.ModelPrices` (`ladder_overlay`'s `[MODEL]` arm). Its pricer
  now lives in that module; production cannot import it.
- The live META 630P history has not been re-scraped. The next non-cache-only
  run will fetch it, and the sibling guard will judge it.

## 2026-09-23 — June–July 2026 backfill — 24 dates analysed on v4, 11 priced, the rest pending

June and July 2026 are now partly on the v4 book. Roughly half the sessions
carry analysis rows, and under half of those carry result rows. Nothing ships,
and no study ran. The operator ruled these dates admissible as v4 evidence, so
the population behind every study export has moved and the suite is owed a
re-run.

_Era v4 · exports re-pulled 2026-09-23 · caches pushed as
`research-caches-20260923-1202.tar.gz`._

| Export after the run | Rows | Dates |
|---|---|---|
| `AnalysisClaude` | 3,084 | 263 |
| `BacktestResults` | 669 | 204 |
| `BacktestProxy` (unchanged) | 1,665 | 208 |

**The operator ruling.** A backfilled session outside `[2024-01, 2026-05]`
counts as v4 evidence, because no shipped rule was fitted on it. That is the
exception to the "backfill dates do not count" line in
[next-steps.md](next-steps.md#s2-2) §2.2, and June–July 2026 are the first
dates it admits.

**What ran.**

| Step | Result |
|---|---|
| Sessions in scope | 43 (June–July, minus Juneteenth and the 3 July holiday) |
| Analysed into `AnalysisClaude` | 24 dates, 279 rows, one run per date |
| Refused as already analysed | 0 |
| Failed | 0 |
| Not attempted | 18, listed in `backtests/pending_analyze_dates_2026-06_07.txt` |
| Backtested | 11 dates, 71 rows |
| Proxy rows written | 0, see the frozen-tail finding below |

The 18 pending dates were stopped by the operator part-way through, to save
tokens, not by any guard. Enrichment for them is done except for four dates
noted below, so a resume is a plain loop over that file.

**The model-recall caveat is resolved for these dates.** The engine's default
model is `claude-opus-5` (`scripts/analysis_pipeline/config.py`), whose
knowledge cutoff is May 2026. A June or July 2026 session sits after that, so
the analysis cannot be recall of that day's tape, unlike the 2024–2025
backfill. Neither this repo nor the `claude-api` skill documents the cutoff;
it is stated by the running agent's own session context, which is the weakest
part of this claim.

**A backtest of a play that has not expired prices its tail from a frozen
quote.** This is the reason no proxy row was written and only 11 of 24 dates
were priced. `path_cap_days` is 120, so a July signal can run to November, and
`_snap_asof` carries the last real quote forward over every grid day past the
last scrape. The path then reaches its cap and the row is stamped `cap_open`
or `expired`, and a time exit can fire on a day that has not happened yet. A
local-only run of all 24 dates showed the size of it.

| Rows in the local run | Count |
|---|---|
| Simulated | 154 of 255 plays, the rest unpriced or vetoed |
| Genuine outcome, path closed on or before 2026-09-21 | 133 |
| Path runs past it: `cap_open` on carried marks | 11 |
| Path runs past it: a rule fired on a day after the last quote | 10 |

Only the 11 dates whose rows were all genuine were written to the tab. Two
rows still slipped in, because re-scraping priced two contracts that had timed
out in the local run: `GLW` on 2026-07-16 and `VLO` on 2026-07-30, both
`cap_open` at day 86, both keyed `created_datetime` 2026-09-22. They are not
final outcomes and the operator should decide whether to delete them; the
already-backtested guard means a later re-price needs `--redo`.

Two further columns read wrong on any row whose path outlives the data.
`pct_stale_days` counts the frozen tail as stale days, so it is inflated even
when the exit fired early, and `pnl_at_cap_pct` marks the cap at a carried
quote. Proxy rows have the same defect: every one of the 30 evaluated locally
sits on an expiry past the last quote, which is why none was written.

**Data gaps found on the way.**

| Gap | Dates |
|---|---|
| No flow on Drive at all, no date folder | 2026-06-08 |
| Historical scrape capped at 501 rows per file | 2026-06-01 to 2026-06-05 |
| Counterpart-IV and price-catalyst still unfilled after network errors | 06-25, 06-26, 06-29, 06-30 |

Barchart never refused a login, even with the SPY backfill chain holding the
same session. What failed was the network: 145 contract feeds timed out during
the backtest scrape, and an overnight run hit repeated SSL and read timeouts.

The 71 result rows were priced by the code at `f007ac2`. The working tree has
since abolished the Black-Scholes tier, so a re-price of these dates under the
new engine will not reproduce them.

**One test now fails, and these rows are what exposed it.**
`tests/test_mtm_curve.py::test_realized_basis_is_byte_identical_to_account_sim_equity_curve`
reports one mismatch, `GLW` on 2026-07-29, of $15.60. That is the cost charge
on the row: the research mark-to-market curve recomputes a gross path, while
the stored row is now net of commission and slippage. These are the first
cost-bearing rows in the export, so the gap had nothing to bite on before. The
fix belongs with the cost-model work, not here.

**Next.** [next-steps.md](next-steps.md#s2-2) §2.2 records the ruling. The
suite re-run is owed on the moved population, and the 18 pending dates plus
the unpriced plays stay open.

## 2026-09-22 (evening) — journal repair lands, cost model on, five queue items decided

A refused Barchart login no longer kills a journal run, the forked
TradeJournal is merged into one 156-row book, and the backtest cost model is
switched on. The operator also resolved five items in
[next-steps.md](next-steps.md#s0). No study ran; these are commits landing on
`main` plus the operator's own decisions.

_Commits `5c4c818` through `8831f96`, `main`, 2026-09-22. Reprice census:
`backtests/study_output/reprice-targets-2026-09-22.csv`._

**Journal: a Barchart login refusal degrades instead of failing.**
`BarchartAuthError` closes the browser and lets the run continue without
greeks (`5c4c818`). CI now chains three retry jobs on fresh runners,
degrading only the journal's last attempt; scrapers retry the same way with
no degrade path (`36d3a61`).

**TradeJournal: the forked halves are merged.** After 2026-09-08, the local
`trades.csv` held 149 rows (07-01 to 09-08) and Drive's copy held 30 (09-09
to 09-17), while the tab carried their 179-row union. Dedup keyed on the pull
filename rather than the fill ids, so the 08-14, 08-28 and 09-14 sessions
were written two to five times over (`9aeb036`).

`python3 -m scripts.journal repair --merge-drive --apply` (`aa30549`) merged
the two files and re-derived the pre-fix CLOSE rows from their original
pulls. Zero rows were refused, and the tab, the local CSV and Drive now all
hold 156 rows.

| What the repair did | Count |
|---|---|
| Duplicate rows collapsed | 23 (11 local, 12 Drive) |
| Pre-fix CLOSE rows re-derived | 10 |

| Row | Tier before | Tier after |
|---|---|---|
| GLD bull call | VETO | B |
| IWM bear put | B | C |
| GLD 445C buy-back | SUBSTITUTED B | NONE |
| NVDA 245C buy-back | SUBSTITUTED B | OVERLAY |
| TSM 470C buy-back | SUBSTITUTED B | OVERLAY |

`journal/open_book.csv` is forked the same way, 84 local rows against 171 on
Drive, and is not repaired yet.

**Operator decisions on the queue.** Five [next-steps.md](next-steps.md#s0)
items were resolved or given a plan; none ships without more work.

| §0 item | Decision |
|---|---|
| 6, 7, 9 | Re-price all of them; stale or wrong-strike rows should not sit on the sheet |
| 8 | Cost model on, $0.65 a contract plus 25% of the quoted spread, per leg per side (`8831f96`); a whole-book `--redo` follows the SPY backfill and a Barchart refetch |
| 5 | Draft [`ruin_bound`](pre-registrations/f4_deployment/ruin_bound.md): pick a cap cell and a guardrail by a rule fixed before any run |
| 10, 11 | Bear debits stay in use; the fast-exit draft is the study, not a config change |

**The re-price plan, not yet run.** `reprice_targets.py` (`0a68bdf`) is the
offline census behind items 6, 7 and 9. The stored book has not moved; the
script only writes the `--redo` plan.

| Category | Rows |
|---|---|
| Pre-fill | 17 (up from the earlier count of 14) |
| Wrong-strike | 6 |
| `Open`-fill | 49 |
| Total | 67 rows over 61 dates |
| Need a fresh Barchart fetch first | 6 |

The same commit makes a one-sided entry-day quote fill on its own side ahead
of the `Open` print, mirrored in `bear_rewrap`'s own write-time basis; no
stored row reconstructs differently under either change. A dated
`scripts.backtest --redo` now also deletes a proxy row whose play has since
priced on `BacktestResults`, so a re-price cannot leave a play on both tabs
(`ec9d515`).

**Stage 2 stays unbuilt.** The live-vs-tier P&L tally still has no
pre-registration.

| Tier | Closes |
|---|---|
| A | 2 |
| B | 4 |
| C | 14 |
| VETO | 2 |
| Total | 22 over 12 signal dates |

That is below the 25-date and 30-to-50-row floors in
[§2.5](next-steps.md#s2-5).

**Next.** [`next-steps.md`](next-steps.md) §0's re-price items stay open
pending the SPY backfill and the Barchart refetch. The capital item waits on
the operator's `ruin_bound` blanks, and the bear items wait on the
`bear_fast_exit` registration.

---

## 2026-09-22 (later) — bear debits — a fast exit cuts the loss, still loses after costs

A bear debit closed within a few sessions, or at a small profit, loses less
than one run on the shipped exit, but it does not make money once trading
costs are charged. This is an exploratory read, not a verdict. Nothing ships,
and a study is drafted to test it properly.

_Eras v4 and v3, never pooled. Exports 2026-09-19. Bear debit rows, real and
tweak: 483 rows on v4, 199 dates. On v3, 332 rows, 109 dates. Scratch
scripts in the session scratchpad, not committed. Draft:
[`bear_fast_exit`](pre-registrations/f2_management/bear_fast_exit.md)._

**In production.** Nothing changes. Bear debits stay vetoed as a selection
([§1.4](../docs/deployment-rules.md#s1)) and keep the shipped exit
([§5](../docs/deployment-rules.md#s5)).

**Why this was asked.** The operator still deploys some bear debit spreads
and closes them quickly. No bear-debit test had a profit target below 0.75 or
a stop measured in sessions. The closest were
[`staged_exit` ARM E](arm-index.md#staged_exit), whole book from session 5
on, and [`next_day_move` ARM R](arm-index.md#next_day_move), a day-0 cut.

**Evidence.** Paired against the shipped exit through the frozen harness.
Net is at $0.65 per contract plus 25% of the quoted spread, per leg per side,
on rows whose entry spread is at most half the debit.

| Arm | Era | Δ gross vs shipped | [CI](glossary.md#ci) | Net [meanR](glossary.md#meanr) | Net CI |
|---|---|---|---|---|---|
| Shipped | v4 | — | — | −0.207 | [−0.301, −0.114] |
| Close at session 3 | v4 | +0.112 | [+0.034, +0.191] | −0.061 | [−0.098, −0.021] |
| pt +0.20 or session 3 | v4 | +0.116 | [+0.035, +0.199] | −0.066 | [−0.099, −0.032] |
| Shipped | v3 | — | — | −0.172 | [−0.299, −0.038] |
| pt +0.20 or session 3 | v3 | +0.111 | [−0.003, +0.220] | −0.087 | [−0.134, −0.041] |

- Gross meanR under every fast exit is close to zero. The round trip costs
  more than that, so every fast arm is negative net of cost on both eras.
- The loss cut is real on v4 but thin on v3. On v3 real rows no fast exit
  separates from the shipped one.
- The cut comes from both tails: the fast exit stops the deep losers early
  and also cuts the big winners short. Bear debits that end profitable peak
  late, at a median of session 13 on v4.

| Shipped outcome (v4) | Rows | Mean R, shipped | Mean R, pt +0.20 or session 3 |
|---|---|---|---|
| Winners above +0.50 R | 146 | +1.17 | +0.29 |
| Losers at −0.50 R or worse | 259 | −0.79 | −0.11 |

**The operator's live bear debits.** Classified from opening fills, because
the journal mislabels some closing bull call spreads. The count is far too
small to judge an edge.

| Opened in | Opened | Closed | Median hold | Realized | Per dollar of debit |
|---|---|---|---|---|---|
| 2025-02 → 2026-09 | 31 | 29 | 5 calendar days | +$761 | +0.061 |
| 2025 | 15 | 15 | 4 calendar days | +$1,759 | +0.395 |
| 2026 | 16 | 14 | 5.5 calendar days | −$998 | −0.124 |

Two cheap spreads that returned several times their debit carry the 2025
figure.

**Caveats.** The arms were read before the draft was written, so this book
cannot confirm one; the draft requires a forward read on new dates. The cost
model here is a scratch copy on a subset of rows. The study must charge cost
on every row through `cost_sensitivity`'s quote fallback.

**Next.** [`next-steps.md`](next-steps.md) §2.4 gains the draft, which waits on
the operator and on the whole-book re-price.

## 2026-09-22 — account_sim — a Turtle drawdown throttle is inert at $25,000, closed unregistered

A Turtle-style position-size throttle does not shrink `account_sim`'s
drawdown at $25,000, and eighteen exploratory reads close the question.
Nothing ships and nothing is registered.

_Era v4. Exports 2026-09-19. Tracked cell: 211 PRIMARY positions, 292
SECONDARY. Registered cell: 142 PRIMARY, 206 SECONDARY. Exploratory scratch,
not a study: `backtests/feasibility_plan_20260922/turtle_exploratory/run_turtle.py`
→ `out.txt`, design memo `turtle_design_memo.md` (both gitignored). Plan:
[account-sim-feasibility-plan.md](account-sim-feasibility-plan.md)._

**In production.** Nothing changes. The shipped ladder
([§1](../docs/deployment-rules.md#s1)) and the exit profile
([§5](../docs/deployment-rules.md#s5)) stay as they are. No arm slot is
spent, because nothing was registered.

**Why this was tested.** [`exit_drawdown` ARM D](arm-index.md#exit_drawdown)
is a flat ×0.5 sizing throttle on realized equity. Its one powered read
already printed `SECONDARY-NULL`, $993 deeper than the shipped book.
*Original Turtle Trading Rules* (Curtis Faith), Ch. 3 "Adjusting Trading
Size," printed p. 17, describes a gentler step ladder that restores only at
the year's starting equity, so this test asks whether ARM D's slower cousin
fares any better.

**The 18 configs.** Three mechanisms — contracts only (the faithful
transcription), delta-cap scaling, and both together — run on two equity
bases, mark-to-market and realized-on-close, across the tracked and
registered cap cells and both populations. Eighteen reads in total, on the
trial ledger below.

| Cell | Variant | Basis | PRIMARY realized maxDD |
|---|---|---|---|
| tracked 0.25/2.50 | baseline | – | 35.0% |
| tracked 0.25/2.50 | T/ladder | mtm | 35.7% |
| tracked 0.25/2.50 | T/ladder | realized | 35.7% |
| tracked 0.25/2.50 | T/caps | mtm | 35.0% |
| tracked 0.25/2.50 | T/caps | realized | 35.0% |
| tracked 0.25/2.50 | T/both | mtm | 35.7% |
| tracked 0.25/2.50 | T/both | realized | 35.7% |

PRIMARY spans 35.0–35.7% across all six variants against a 35.0% baseline.
The baseline's own noise band, already on record, runs 21.0% to 34.7%
(block-bootstrap, block length 10).

| Cell | Variant | Basis | SECONDARY realized maxDD | Δ vs 40.8% baseline |
|---|---|---|---|---|
| tracked 0.25/2.50 | T/ladder | mtm | 41.5% | +0.7 |
| tracked 0.25/2.50 | T/ladder | realized | 41.5% | +0.7 |
| tracked 0.25/2.50 | T/caps | mtm | 37.9% | −2.9 |
| tracked 0.25/2.50 | T/caps | realized | 45.7% | +4.9 |
| tracked 0.25/2.50 | T/both | mtm | 38.0% | −2.8 |
| tracked 0.25/2.50 | T/both | realized | 53.5% | +12.7 |

SECONDARY moves −2.9 to +12.7 points across the six variants and flips sign
by basis, so the mechanism reads as unstable rather than protective.

**The faithful rule — contracts only — is nearly inert.** Scaling contracts
alone changes eight to seventeen rows per read on the tracked cell, out of
211 PRIMARY and 292 SECONDARY taken positions. Most of the book cannot get
smaller: 177 of 211 PRIMARY positions already sit at the one-contract floor
([capital adequacy](glossary.md#capital-adequacy)).

**Every criterion movement is a failure the throttle caused, never an
improvement.**

| Cell | Population | Variant, basis | Clause | Baseline | With throttle |
|---|---|---|---|---|---|
| tracked 0.25/2.50 | SECONDARY | T/both, realized | A1 edge survival | met | fails |
| tracked 0.25/2.50 | SECONDARY | T/both, realized | A2 attrition | met | fails |
| registered 0.25/1.50 | SECONDARY | T/ladder, realized | A3 no blowup | 23.5%, met | 25.4%, fails |

The registered cell's own A3 bar is 25% of capital; the faithful ladder
pushes SECONDARY's realized drawdown from 23.5% to 25.4%, over it.

**Why, structurally.**

- **The annual reference misses PRIMARY's second-deepest drawdown.** The
  ladder log shows no step between the 2024-01-10 and 2025-01-16 REBASE
  entries, on every tracked-cell variant, even though 2024-07-10 to
  2024-08-26 is a 22.4%-of-capital drawdown by the study's own episode
  table. A trigger keyed to the year's starting equity cannot fire inside a
  year it never re-crosses.
- **A late-window trigger buys one throttled entry.** The 2025-03-03 step
  lands inside DD1 (2025-01-10 to 2025-04-09). Only one entry inside that
  window falls after the step, before the window closes, costing $161
  against baseline. Every contract-scaling variant agrees on that figure.
- **Restoration lags for months.** Four of the six tracked-cell variants
  restore to full size; the gap from the first throttle step runs four to
  six months on those that do, and two never restore inside the run's
  window. Size comes back only after the market's own recovery is already
  underway.
- **Cutting contracts frees cap headroom, so the book grows.** The clearest
  case is the tracked cell's T/ladder read on the realized basis, where
  taken positions rise from 211 to 217 even though the throttle is meant to
  shrink risk.

**Verdict.** Closed 2026-09-22. Nothing is registered and no arm slot is
spent. The [feasibility plan](account-sim-feasibility-plan.md)'s trial
ledger gains all eighteen configurations.

**Next.** [`next-steps.md`](next-steps.md) item 5 notes the closure and
still points at the [plan](account-sim-feasibility-plan.md). No new queue
item opens.

---

## 2026-09-21 — account_sim — the registered cap cell prints FEASIBLE, the run on record does not

The registered cap cell prints `>>> FEASIBLE <<<` on all six criteria. The
`NOT FEASIBLE AT $25,000` verdict on record belongs to a different cell: since
2026-08-13 the tracked config has carried a net cap the registration never
named. Nothing ships. This is a conformance run, not a fix — the registration
forbids adopting a cap value on its P&L, and reconciling the config with the
registration is the operator's decision.

_Era v4. Exports 2026-09-19, 598 real and 1,665 proxy rows over 193 dates.
Reports: `backtests/study_output/account_sim-latest.txt` (the tracked cell) and
`net150/account_sim-latest.txt` (the registered cell), both at git `d8713ce`
with the working tree dirty. Evidence folder
`backtests/feasibility_plan_20260921/` (gitignored). Plan:
[account-sim-feasibility-plan.md](account-sim-feasibility-plan.md)._

**In production.** Nothing changes. The shipped ladder
([§1](../docs/deployment-rules.md#s1)) and the exit profile
([§5](../docs/deployment-rules.md#s5)) are untouched, and no criterion,
threshold, arm or verdict moved. The report gained seven disclosure blocks and
the study gained two pure modules under `scripts/backtest_study/lib/`.

**The two cap cells.** The registration fixes the headline at per-position 0.25
× net 1.50. The tracked config carries 2.50, raised by the operator on
2026-08-13 ([record](archive/13-account-sim-and-calendar-hedge.md)) with no
`Resolved at build` note in the registration.

| Cell, per-position × net | PRIMARY verdict | A3 realized | Positions | SECONDARY A3 |
|---|---|---|---|---|
| 0.25 × 2.50, the tracked config | `NOT FEASIBLE AT $25,000` | 35.0% | 211 | 40.8% |
| 0.25 × 1.50, the registered cell | `FEASIBLE` | 20.3% | 142 | 23.5% |

At the registered cell every criterion is met on both populations. At the
tracked cell [A3](arm-index.md#account_sim) alone fails on both. The registered
cell also turns the SECONDARY drawdown that never recovered into one that does:
38.4% becomes 22.9%, recovered 2026-07-27.

**Both bases.** A3's registered basis is realized on close, so every reading
above is realized. On the
[mark-to-market basis](glossary.md#mark-to-market-basis) — marked on every
session a position was open — each book is deeper, and the registered cell's
PRIMARY reading sits just above the bar. Every position reconciles on both
bases, with no stale mark and no missing price path.

| Book | Realized on close | Marked to market |
|---|---|---|
| Tracked cell, PRIMARY, 211 positions | 35.0% | 42.1% |
| Tracked cell, SECONDARY, 292 | 40.8% | 67.0% |
| Registered cell, PRIMARY, 142 | 20.3% | 25.9% |
| Registered cell, SECONDARY, 206 | 23.5% | 44.8% |
| v3 control, PRIMARY, 72 | 17.4% | 28.1% |
| v3 control, SECONDARY, 160 | 25.1% | 35.2% |

**The four arm cells, scored for the first time.**
[F2](arm-index.md#account_sim) refuses any pick whose one contract costs more
than the budget, and the registration calls the F1-against-F2 contrast the
study's central object. Until this run the report tabulated F2's dollars
against nothing.

| Cap cell | Arm | PRIMARY | SECONDARY |
|---|---|---|---|
| 2.50 | (R, F1) headline | A3 fails | A3 fails |
| 2.50 | (R, F2) | six of six met | A1, A5, A6 fail |
| 2.50 | (D, F1) | A3 fails | A3 fails |
| 2.50 | (D, F2) | A5 fails | A1, A5, A6 fail |
| 1.50 | (R, F1) headline | six of six met | six of six met |
| 1.50 | (R, F2) | A2 fails at 53% | A1, A2, A6 fail |
| 1.50 | (D, F1) | six of six met | A3, A5 fail |
| 1.50 | (D, F2) | A5 fails | A1, A5, A6 fail |

F2 is weaker than the plan hoped. Its best reading is the tracked cell's
PRIMARY, where it meets every criterion on 137 positions with
[A2](arm-index.md#account_sim) at 77% of B2. At the registered cell it fails A2
at 53%. The A2 denominator stays unresolved: B2 keeps the one-contract floor on
every cell, so F2 is measured against a book that still takes the picks it
refuses. That is the registered clause and it did not change.

**The bootstrap band.** The realized drawdown is resampled in blocks of 5, 10
and 20 exit sessions. One seed drives 2,000 draws on every cell, and the range
below spans the three block lengths.

| Cell and population | Realized | Its own percentile | Paths past 25% |
|---|---|---|---|
| Tracked, PRIMARY | 35.0% | 71st–82nd | 44–66% |
| Tracked, SECONDARY | 40.8% | 55th–70th | 73–88% |
| Registered, PRIMARY | 20.3% | 65th–79th | 8–12% |
| Registered, SECONDARY | 23.5% | 52nd–63rd | 30–42% |
| Tracked (R, F2), PRIMARY | 8.7% | 47th–66th | 0.0–0.1% |

Three caveats travel with those numbers. The resample holds each session's
dollar P&L as realized, so sizing, cap refusals and the dollar stop are not
re-simulated. A single max drawdown is a noisy order statistic, and this block
measures that noise and nothing else. There is no decision rule here: 25% is
the operator's own tolerance rather than an estimate, and a wide band never
licenses a pass. One seed drives every cell, so the bands are correlated and
must never be differenced.

**[Capital adequacy](glossary.md#capital-adequacy), outcome-blind.** This asks
only whether one contract of a play fits 2% of a given capital. It reads no
P&L, no exit reason and nothing about which plays the walk took. The cut below
is the ladder-eligible candidates on the PRIMARY dates, which is the population
A4 partitions.

| Capital | Share one contract fits |
|---|---|
| $25,000 | 39%, 175 of 444 |
| $35,000 | 51%, 225 of 444 |
| $50,000 | 70%, 313 of 444 |
| $34,600 | 50.0%, the smallest capital reaching half |
| $56,450 | 75.0% |
| $87,750 | 90.1% |

Every share is a FLOOR and every capital a lower bound. Before the census the
loaded book had already dropped 888 rows with no usable price path, 49 proxy
debit rows failing exact calibration and one duplicate. Those drops condition
on post-entry data and plausibly on cost. This is also not the capital ladder,
which asks which rung's simulation meets the criteria — an outcome-dependent
question. The two can disagree and neither answers the other.

**The bear sleeve, per window.** [ARM H](arm-index.md#account_sim) is reported,
never adopted; its live pick line was pulled on 2026-08-24. Availability binds
rather than size: inside the SECONDARY drawdown from 2025-11-03 the sleeve
filled 9 times, was refused 15 times by the caps, and lost $423. Over the whole
run the sleeve costs $6,311 on PRIMARY and $6,812 on SECONDARY. It buys 2.4 and
1.0 points of drawdown in return.

**The dollar stop is not a bound.** It is checked on daily marks, never
intraday, so a position that gaps through it books more than the stop.

| Population | Dollar-stop exits | Losing more than $500 | Mean loss | Mean overshoot |
|---|---|---|---|---|
| PRIMARY | 37 of 211 | 37 | −$659 | −$159 |
| SECONDARY | 61 of 292 | 61 | −$646 | −$146 |

**What the cache cannot confirm** (all figures here _exploratory_, from scratch
scripts in `census_join/`). No position in any drawdown window is one of the 14
pre-fill rows or the six wrong-strike rows. One window row carries a leg filled
at the `Open` price, on 2026-03-25, and it is immaterial. Four of DD1's 28
exits — `NVDA` three times and `TLT` — can no longer be re-priced offline, and
a Drive cache pull added no files. Two are missing a leg file outright and two
carry the shallow three-month history, so they need a Barchart refetch rather
than a pull.

Those four rows carry −$1,475 of DD1's −$8,755, or 16.8%. Read that as about
six of the 35 points resting on rows the cache cannot confirm. Do not read it
as a drawdown without them: removing rows changes which picks the walk takes.

**The v3 control** is a composition control, not an out-of-sample test — the
same market path, a different set of plays. It does not reproduce the v4
failure, because v3's dense episodes miss the January–February 2025 entries.
A3 is met at 17.4% on 72 positions, and SECONDARY reads 25.1%, just past the
bar. The verdict, quoted verbatim: `FEASIBILITY NOT CONFIRMED (A1-A3 hold; A5
and/or A6 fail; stability/robustness not established on this window)`. The
capital shortage is the same shape: 34% of ladder-eligible candidates fit one
contract at $25,000.

**`selection_order` on the current era**, quoted verbatim: `ORDERING-IS-NOISE —
no arm separates from the O4 band. The adverse-ordering read from account_sim
was an ARTIFACT of which picks the cap happened to exclude. Record it and CLOSE
the thread.` So adverse ordering is not an explanation for anything above.

**What is owed by the operator.**

- **Fold two rulings into the registration**, as `Resolved at build` tags: the
  2026-08-13 cap change and the 2026-08-14 verdict wording. Then decide which
  cap cell the tracked config should carry. Written as what was decided and
  when, never as "this passes A3". This is step 2 of the
  [plan](account-sim-feasibility-plan.md).
- **[Item 5](next-steps.md#waiting-on-the-operator) itself** — change capital or
  sizing, or accept the drawdown. It stays open, restated to this run.
- **The scrape decision** the four unpriceable rows wait on, which is
  [item 8](next-steps.md#waiting-on-the-operator).

**Next.** [`next-steps.md`](next-steps.md) item 5 stays open and is rewritten.
The plan's Phase 0 is done. So are steps 1, 3 and 5. Step 2 is the operator's
and step 4 is untouched. Phase 3 now starts from whether any new arm is needed
at all.

---

## 2026-09-20 (sixth) — account_sim — re-run identical; the floor carries the drawdown; a plan is filed

**The re-run prints the same verdict, and most of the 35.0% is the
one-contract floor.** Nothing ships. The work is ordered in
[`account-sim-feasibility-plan.md`](account-sim-feasibility-plan.md).

_Era v4 · exports 2026-09-19 · report `backtests/study_output/account_sim-latest.txt`
at git `1c163c5`, recorded in
[study-results](study-results/f4_deployment/account_sim.md) · evidence folder
`backtests/feasibility_plan_20260920/` (gitignored)._

**The re-run.** The report differs from the previous print only in its run
stamp and git line. The compounding arm also fails A3.

| Arm | Max drawdown | [A3](arm-index.md#account_sim) |
|---|---|---|
| Fixed capital, PRIMARY | 35.0% | not met |
| Fixed capital, SECONDARY | 40.8% | not met |
| Compounding, PRIMARY | 34.2% | not met |

**What the investigation found.** Figures marked _exploratory_ come from
scratch scripts over the positions CSV, not from the study.

| Finding | Figure |
|---|---|
| Positions whose one contract costs more than the $500 budget | 124 of 211 |
| Max drawdown with exact fractional contracts, any capital | 23.9% (_exploratory_) |
| Share of the window loss carried by floor positions | 90% (17 of 28 exits) |
| Second-deepest PRIMARY drawdown, July–August 2024 | 22.4% |
| SECONDARY drawdown from 2025-11-03, never recovered | 38.4% |
| Registered arm F2 (refuse the floor), PRIMARY | 8.7%, meanR +0.319, 137 positions |

**Three things the plan rests on.**

- Arm F2 is registered and printed on every run, and it has never been scored
  against A1–A6. It costs 39% of the dollars. Its A4 and A5 are unknown, and an
  _exploratory_ A1 fails on SECONDARY's thin 2026 slice.
- The run uses `caps.net` 2.50. The registration names (0.25, 1.50) as the
  headline cell and carries no note of the 2026-08-13 change.
- Lowering `risk_per_trade_pct` is mostly a tighter dollar stop, because most
  positions are already at one contract. The knob table in the fourth entry
  below called it "smaller positions"; that description is wrong.

**What is ruled out.** A value from the knob table, a Kelly or
volatility-scaled budget, a concentration cap, another de-risk trigger, and an
entry-side regime gate. The plan gives the reason for each.

**The 2026-09-05 flip.** Of the 28 window positions, 27 were priced in August
2026, before the last feasible print. The walk took different rows as the book
grew. The 09-05 export is gone, so this cannot be proved.

**Next.** [Item 5](next-steps.md#waiting-on-the-operator) stays open and
points at the plan. The first steps print what the study already computes and
need no registration.

## 2026-09-20 (fifth) — check_prose — unreadable prose is rejected when it is written

**A hook now checks every edit to `research/` and `docs/` prose against the
[writing guide](writing-guide.md#the-automatic-check).** Nothing in the
research changes.

**What it does.** `scripts/check_prose.py` counts words per table cell, per
sentence and per paragraph, figures per sentence, heading length and capitals
used for emphasis. It runs after every Edit or Write, in the main session and
in subagents. A failure goes back to the writer, who rewrites the block.

**What it does not do.** It cannot rewrite text, and it does not see edits made
through the shell. `make check-prose` covers those. It reports only the blocks
an edit touched, because the older files fail it wholesale.

**Next.** [`next-steps.md`](next-steps.md) §2.11 was the worst case and was
rewritten the same day. No new item.

## 2026-09-20 (fourth) — account_sim — the capital ladder prints again; no registered rung passes A3

**The drawdown fits the 25% bar from $75,000 up, and at no registered
capital.** Nothing ships: $75,000 is a post-hoc rung, printed in its own
labelled block.

_Era v4 · exports 2026-09-19 · report: `backtests/study_output/account_sim-latest.txt`
· [pre-registration](pre-registrations/f4_deployment/account_sim.md)._

**The rule.** The registration prints the ladder "On NOT FEASIBLE". Since the
2026-08-14 amendment that includes the case where
[A1](arm-index.md#account_sim) holds and A3 fails.

**What the code did.** It printed the ladder only when A1 failed, so today's
verdict printed no ladder. The ladder also tested A1 and A2 only.

**What changed.** The trigger is now the verdict itself. Each rung prints its
max drawdown and A3, from the same clause `evaluate()` uses. The registered
line about A1 and A2 is unchanged, word for word. Rungs above $50,000 come from
a new `grids.capital_ladder_posthoc` list and print under a post-hoc banner.

| Capital | Max drawdown | A3 | Set |
|---|---|---|---|
| $25,000 | 35.0% | no | registered |
| $35,000 | 26.7% | no | registered |
| $50,000 | 27.1% | no | registered |
| $75,000 | 22.1% | yes | post-hoc |
| $100,000 | 19.2% | yes | post-hoc |
| $150,000 | 19.7% | yes | post-hoc |
| $250,000 | 21.4% | yes | post-hoc |

A1 and A2 hold at every rung. The primary block did not move: the report diff
is the ladder, the config echo and the run stamp.

**Why capital matters at all.** Sizing is proportional, so drawdown as a share
of capital should not depend on capital. The exception is the one-contract
floor. At $25,000 the risk budget is $500, and most picks risk more than that
on a single contract. The floor still buys that contract, so a position carries
up to 3% of capital instead of the configured 2%.

**Where the drawdown is.** It is a January–April 2025 cluster, not the March
2026 sessions. The peak is 2025-01-10 and the trough 2025-04-09, across 28
one-contract bull call spreads. The worst single position is COIN at −$878.

**When it flipped.** The last FEASIBLE run was 2026-09-05 on 535 rows. The
first failing run was 2026-09-08 on 598 rows, and every run since is
numerically identical. The cost columns are not the cause: they are zero on
every row. Population growth and the re-marks landed in the same three days,
and the 09-05 export is gone, so the two cannot be separated.

**Open decision.** What to do about a book that is not feasible at the
operator's capital is not settled. The measured options at $25,000 are below;
none is a recommendation, and choosing one to clear the bar would be tuning.

| Knob | Value | Max drawdown | Cost |
|---|---|---|---|
| `risk_per_trade_pct` | 2% → 1.25% | 18.0% | smaller positions |
| `risk_per_trade_pct` | 2% → 1.5% | 25.1% | still fails |
| `caps.net` | 2.50 → 1.50 | 20.3% | positions 211 → 142 |
| `max_positions_per_day` | 3 → 2 | 26.7% | still fails |

**Next.** Filed in [`next-steps.md`](next-steps.md) under *Waiting on the
operator*.

## 2026-09-20 (third) — backtest classifier — six priced rows used strikes from the narrative; fixed

**The strike parser could take its numbers from a play's narrative instead of
its header, and six priced rows were priced on the wrong strikes.** The parser
is fixed. The six stored rows are not re-priced.

_Era v4 · exports 2026-09-19 · 2,545 play texts, 2,263 stored rows checked._

**The bug.** `classify.py::_extract_strikes` tried a three-strike pattern on
the whole play text before the two-strike one. A narrative such as "open
interest at 204/210/211" matched first. Nothing checked the result against the
structure, so a wrong pair that happened to be validly ordered passed every
gate.

| Date | Ticker | Tab | Header says | Priced on |
|---|---|---|---|---|
| 2024-11-26 | NVDA | BacktestResults | bull call 145/160 | 140/145 |
| 2024-03-25 | IWM | BacktestResults | bear put 200/185 | 204/210 |
| 2025-05-09 | SPY | BacktestResults | bear put 550/510 | 530/510 |
| 2024-08-23 | FCX | BacktestProxy | bull call 45/50 | 45/47 |
| 2024-02-27 | PINS | BacktestProxy | bull call 36/40 | 36/39 |
| 2024-02-06 | IWM | BacktestProxy | bull call 196/210 | 201/208 |

The three proxy rows are not strike tweaks. `proxy_detail` shows the tweak
changed the expiry only, or tweaked the strikes the parser had already grabbed.
None of the six is among the 14 pre-fill rows or the 49 `Open`-fill rows.

**The fix.** Strikes come from the header, the text before the second `|`. The
whole text is the fallback when the header has none, which happens on 5 of
2,545 texts. A vertical whose strikes are in the wrong order for its direction
is refused with `skip_reason = inverted_vertical`, the same way a debit priced
to a credit is refused. After the header fix no real text names a vertical
inverted, so the refusal drops nothing today.

**Effect on classification.** 12 of 2,545 texts classify to different strikes.
No structure label and no credit flag moves. All 12 butterfly and condor plays
are unchanged. `shared/identity.py` is untouched, so row identity is the same.

**Not fixed.** Six `bear put spread` plays are classified `bear_call_spread`
because their narrative mentions bear call spreads. All six are already vetoed
before pricing, so nothing prices wrong today. Filed in §2.11.

**Next.** The six rows join the re-price decision in the entry below.
`tests/test_backtest.py` gained 18 tests; the suite is 3,878 green.

## 2026-09-20 (later) — stored book — a cache-only re-price moves 370 of 2,234 rows

**The stored book does not reproduce under current code, and most of the
movement comes from the cache rather than the code.** Nothing was written: this
is a measurement, run from the cache with every Sheets writer disabled.

_Era v4 · exports 2026-09-19 · code `80b0f3f` · 598 BacktestResults + 1,636 of
1,665 BacktestProxy rows · per-row table and scripts:
`backtests/reprice_census_20260920/`._

| Tab | Rows | Moved | Moved > 0.10 [R](glossary.md#r) | Sign flips | Lost pricing | Newly priced |
|---|---|---|---|---|---|---|
| BacktestResults | 598 | 135 | 38 | 20 | 80 | 0 |
| BacktestProxy | 1,636 | 235 | 77 | 31 | 21 | 53 |

**Causes, moved rows.**

| Cause | Rows | Code or cache |
|---|---|---|
| Exit fill deferred to the next two-sided day | 61 | code (`51c95bd`) |
| Same entry, different exit path | 60 | cache is deeper |
| No local cache file | 57 | cache gap |
| Newly priceable | 53 | cache is deeper |
| Entry side rule | 41 | code (`09aa02c`) |
| Entry day moved | 39 | cache is deeper |
| Other unpriceable | 24 | cache gap |
| Falls to `underlying_trend` | 19 | cache is deeper |
| Exit booked before the fill | 14 | code (B2) |
| Refused, debit priced to a credit | 1 | code |

So about 117 rows move because the code changed, and the rest because the cache
did. A row that moved is not always a row that was wrong. HYG and LQD dominate
the largest moves, on thin one-sided quotes.

**The 14 pre-fill rows.** All 14 re-price cleanly, all 14 move, and 9 flip
sign. The choice between excluding and re-pricing them barely matters to the
book:

| Book | [meanR](glossary.md#meanr) | Rows |
|---|---|---|
| Stored as it is | +0.0395 | 1,364 |
| The 14 excluded | +0.0427 | 1,350 |
| The 14 re-priced | +0.0457 | 1,364 |
| Whole book re-priced, rows priced both times | +0.0329 → +0.0210 | 1,263 |
| The 14 alone | −0.2709 → +0.3377 | 14 |

**The `Open`-fill rows.** The census of 49 rows reproduces: 22 results and 27
proxy. 17 are HYG. Six would flip sign under the side rule, and three overlap
the 14. The shift in their mean cannot be estimated from the entry price alone,
because several stored entries are near zero.

**What blocks an honest full re-price.** 80 BacktestResults rows cannot be
priced offline at all. 57 have no cache file and 20 have a shallow one, the
damage the three-month `startDate` default left. A full re-price needs a
Barchart refetch first.

**Recommendation, not yet decided.** Exclude the 14 through `fill_trusted`
rather than `--redo` them. Re-price the six wrong-strike rows, because those
are wrong rather than old. Leave the whole-book re-price until the cache gap is
refetched.

**Next.** All three decisions are filed in [`next-steps.md`](next-steps.md)
under *Waiting on the operator*.

## 2026-09-20 — suite re-run read in full — 18 of 31 verdicts moved, two touch shipped rules

**The 2026-09-19 suite run moved far more than the two verdicts first
reported.** Nothing ships and no rule is changed here. Two results bear on
shipped rules and wait on the operator.

_Era v4 · exports 2026-09-19 · 598 real / 1,665 proxy rows · code `8e9b6a7` ·
every report under `backtests/study_output/` · recorded in
[study-results](study-results/)._

**In production.** Nothing changes. `docs/deployment-rules.md` is not edited.

**What was stale.** Commit `f27724d` recorded the run but no hand-written
surface was updated. [`study-map.md`](study-map.md), `catalog.py`,
[`overview.md`](overview.md) and
[`deployment-evidence.md`](deployment-evidence.md) now quote the new run. The per-study rows are in the
[study map](study-map.md#operator-reading-2026-09-20).

| Of 31 catalogued studies | Count |
|---|---|
| Moved a verdict token or a registered criterion | 18 |
| Moved numbers only | 9 |
| Unchanged | 4 |

**The two that touch a shipped rule.**

| Study | What it prints now | Rule | Standing |
|---|---|---|---|
| `exit_switch_structure_study` | `shipped BEAR_HE clause  Δ=-4.5205`, `retained 47%`; 09-04 read +0.7735 and 0% | [§5](../docs/deployment-rules.md#s5) BEAR_HE trail | an observation; the registered rollback census is still underpowered at 8 of 25 dates |
| `bear_arm` | [B2](arm-index.md#bear_arm) exit fix `NOT met`, and `REVERT CONDITION FIRED` | bear exit profile | the report asks for a production config change |

**Other moves worth knowing.**

| Study | Move |
|---|---|
| `account_sim` | FEASIBLE → `NOT FEASIBLE AT $25,000`; entry above |
| `portfolio_delta` | CANDIDATE → `NOISE`; criterion 1 alone fails at `+0.0519 R CI95 [-0.0333, +0.1407]` |
| `concurrency_correlation` | NOISE → `RESTATEMENT`; it restates `portfolio_delta` and does not ship |
| `exit_from_text` | first `CANDIDATE`, `E2 MECH LVOL N=3`; an intake filter, so a proposal only |
| `hedge_timing` | H1-GAP CONTRARY → `NULL`; the [§4](../docs/deployment-rules.md#s4) gap-up prohibition now rests on H3-GAP alone |
| `trigger_entry` | tally now `{'LATE-ENTRY': 3}` |

**Why `portfolio_delta` moved.** The candidate was never robust: its interval
cleared zero by 0.0131 on one arm. Restricting the new export to the old 166
dates already fails criterion 1, at `+0.0771 R CI95 [-0.0093, +0.1727]`. So the
duplicate and stale-row repairs of 2026-09-06 and 09-07 carried most of the
drop, and the 39 added dates the rest. The study code did not move the verdict.
Nothing in production depended on it.

**Caveats.** Every one of these was read on a book that mixes pricing regimes
(entry below). The moves were found by comparing the catalog with the newest
record, and the quoted lines were checked against the reports.

**Next.** The State of play block above is rewritten to this run. Two decisions
are filed under *Waiting on the operator* in [`next-steps.md`](next-steps.md).

## 2026-09-19 (sixth) — the 14 pre-fill exits are now detected, not just counted

**`scripts/backtest_study/lib/prefill_audit.py` finds every stored row whose
exit was booked before its fill, on every `load_book` call.** It reports and
never gates, the same contract as
[`basis_audit.py`](../scripts/backtest_study/lib/basis_audit.py).

_Population: v4, the 2026-09-19 exports. 14 of the 1,325-row pooled book._

### Why a detector rather than a fix

The defect is already fixed — B2 stamps pre-fill grid days `pre_entry`, and no
row written since 2026-09-08 can carry it. What was missing is that the rows
written BEFORE the fix are still in the book and nothing found them. A census
run by hand once is not a check; it does not run again next week.

| | Count |
|---|---|
| pooled book | 1,325 |
| `ok` | 1,311 |
| `pre_entry_exit` | **14** |
| unanswerable | 0 |

The 17 found in the raw tabs become 14 here: three never reach the book, dropped
by the proxy calibration gate or for having no path.

### The fill day is READ, never re-derived

`entry_day = legs[0].expiration - dte_entry`, off the row's own stamp. Deriving
it from the option cache would be wrong, because that cache has grown since
these rows were priced — the `HISTORY_START_DATE` fix, the far-call fetch and
178 restored files. That is the same mistake that cost a separate hunt earlier
the same day, in `bear_rewrap`'s mirror, and the module says so where someone
would otherwise repeat it.

One case is deliberately NOT flagged: a fill at or before the grid's first day
is position 1. That is the legacy `entry_timing: signal_eod` shape, where the
fill IS the signal day and the grid starts after it, so no exit on the grid can
precede it. Treating it as unanswerable would have blanked the audit on a whole
timing convention rather than cleared it.

### What a study should do

`python3 -m scripts.backtest_study.lib.book --validate` prints the tally and
names every offending row. A study that pools stored outcomes filters on
`fill_trusted`; one that re-replays from marks never reads the stored outcome
and is unaffected either way.

---

## 2026-09-19 (fifth) — TLT 2025-04-01 is not a new defect: it is a phantom pre-entry exit, and 16 others like it

**The −754% is the CORRECT number.** The stored +100% was a `profit_target`
booked two grid days BEFORE the position was filled, on a Black-Scholes mark.
That is the phantom pre-entry P&L the robustness fold's B2 removed on
2026-09-08, and TLT is one of 17 legacy rows still carrying it.

_Population: v4, the 2026-09-19 exports. 1,375 rows across both tabs carry a
path and a `days_held`._

### What actually happened

The entry did not move. It is byte-identical in both rows — `px=0.6` on the
short 89P, `px=0.25` on the long 86P, both `barchart_open`, `entry_option_price`
−0.35. The hypothesis filed earlier that day, that a −754% credit row meant its
entry had moved, was wrong.

| Grid day | Stored row | Current code |
|---|---|---|
| 1 | −1.6790, `bs+bs` | blank, `pre_entry` |
| 2 | **0.0000**, `barchart+bs` → `profit_target`, +100% | blank, `pre_entry` |
| 3 | −0.4650, `barchart+barchart` | −0.4650, the FILL |
| … | | runs to expiry |
| 38 | −2.9900 | −2.9900 → `expired`, −754% |

`dte_entry` puts the fill on grid day 3. The stored row exited on day 2, at a
net of exactly zero produced with one leg modelled. A bull put spread sold for
0.35 credit against a 3.00 width finishing at −2.99 is max loss, and
`pnl_on_risk_pct` −0.9962 says so.

### The census

Recovering each row's fill day from `dte_entry` and comparing it with
`days_held` finds every row of this shape exactly:

| | Count |
|---|---|
| rows with a path and a `days_held` | 1,375 |
| exit booked BEFORE the fill | **17** (15 proxy, 2 results) |
| of those, priced by `bs` on ≥1 leg that day | 13 |
| **created AFTER the 2026-09-08 fold** | **0** |

The newest is stamped 2026-09-07 00:18:58. **The fix holds** — no row written
since can carry this. The 17 are legacy rows to re-price or exclude, not a live
defect, and their P&L is where the damage sits: +4.97, +4.48, +3.60, +2.03,
+1.93 and −4.24, −2.35 among them, all on days the position did not exist.

### QQQ 2025-04-28 is a different and benign cause

Not pricing at all: the proxy's expiry SNAP moved, 2025-08-29 → 2025-10-24, as
the cache gained contracts. The new pick has no usable history for that strike
pair, so the row falls to `underlying_trend` and prints no P&L. Nothing is
mispriced; a different contract was chosen.

### What this changes for the queue

A deliberate re-price of the book is now better understood, not blocked. The
three causes that move a stored row are separated: the exit-fill rule (3 of 61
on April 2025), `09aa02c`'s entry rule, and these 17 phantom exits. Only the
last is a defect in the stored numbers, and it is bounded and enumerable.

---

## 2026-09-19 (fourth) — the exit FILLS on the next two-sided day, not on the trigger day's bid-less mark

**The exit trigger and the exit fill are now two different days.** A rule fires
on the marked path as it always did; if that day has no bid on every leg, the
FILL is carried to the next priced day that does, `days_held` becomes that day,
and a new `exit_fill` column says which happened. Nothing is backfilled.

_Population: v4. Measured on both tabs, and A/B'd on the April 2025 proxy rows._

### The rule

`_zero_bid_mark` values a leg quoted `bid 0 / ask N` at `ask/2`. That is the
right LIQUIDATION mark for a mark-to-market path and the wrong price for a FILL,
because nothing is bid — the same confusion between the two jobs that
[the entry fix](#2026-09-19--backtest-entry-pricing--a-sold-leg-with-no-bid-fills-at-0-and-a-debit-that-prices-to-a-credit-is-refused)
corrected at the other end of the trade.

| `exit_fill` | Meaning |
|---|---|
| `same_day` | the trigger day was fillable |
| `deferred_n` | carried n grid days to the next two-sided quote |
| `no_two_sided` | no fillable day ever arrived; the fill stays on the trigger mark and the row is flagged |
| `""` | written before 2026-09-19 |

The marked path, MFE/MAE and which rule fired are all untouched. A deferral
moves WHEN the position closed and AT WHAT, never WHY. `cap_open` / `expired`
take the last priced day by construction and are never deferred.

### Scale, measured both ways

| Measure | Result |
|---|---|
| one-sided exit-day leg quotes, both tabs | 79 / 2,707 (2.9%) |
| rows with at least one | 72 / 1,375 (5.2%) |
| April 2025 proxy rows moved, rule OFF vs ON, one cache | 3 / 61 (4.9%) |

The A/B is the honest number: same code, same cache, only the rule toggled. All
three movers are HYG bear put spreads, and they move in BOTH directions —
−0.379 → −0.571, −0.843 → −0.519, −0.552 → +0.698. This is not a bias. It
replaces a price nobody was bidding with one that was there.

The −0.552 → +0.698 row is the shape to understand: a trailing stop triggered on
day 6 into a dead market and could not be filled until day 10, by which time the
position had recovered. That is what being unable to get out actually does, and
it cuts the other way just as often.

### A separate divergence, found while measuring

Re-pricing April 2025 under current code moved **8 of 57** stored proxy rows,
and only 3 of those are the exit-fill rule. The other 5 are the entry rule of
`09aa02c` plus a cache that is deeper than the one those rows were priced on.
Two are large:

| Row | Stored | Re-priced now |
|---|---|---|
| TLT 2025-04-01 | `profit_target`, day 2, +100% | `expired`, day 38, −754% |
| QQQ 2025-04-28 | `stop_loss`, day 30, −75% | `direction_only`, unpriced |

**Not diagnosed, and not this change.** It is recorded because it says something
the queue should know: the stored book no longer reproduces under current code
on more rows than the mirror work implied, so a full re-price would move more
than the exit-fill rule alone. TLT at −754% in particular is a credit row whose
entry moved; it wants a look before anyone re-prices the book on purpose.

---

## 2026-09-19 (later still) — the 2025-04-09 re-price, and the two mirror drifts it exposed; `hedge_structure` unblocked

**`hedge_structure` runs again: R2 is 1,322 / 1,322 and the study reaches a
verdict for the first time since 2026-09-08.** Nothing ships — H0 FILL is NOT
MET and H2 is NOT EVALUABLE on a power floor (n=2 on the worst-decile dates).
Getting there took the stored HYG row re-priced and TWO drifts fixed in the
research mirror.

_Population: v4, the 2026-09-19 16:45 exports (598 results rows, 1,665 proxy
rows, 2,781 analysis rows). The book is the 2026-09-08 one with 2025-04-09
re-priced._

### The re-price

`proxy --date 2025-04-09 --redo --cache-only` replaced all 9 rows on that date.
Two changed materially.

| Ticker | Before | After | Why |
|---|---|---|---|
| HYG | −0.37 entry, CREDIT, +100% | +0.97 entry, BEAR_HE, −100% | the side-aware entry rule (09aa02c) |
| SPY | `underlying_trend`, blank P&L | `strike_expiry_tweak`, 6.20 entry, −77% | the cache is deeper than it was |

SPY is a side effect of the date-level `--redo`, not of the pricing change: the
restored and re-fetched cache now carries a priceable pair, so a direction-only
verdict became a real priced row. The other seven are unchanged but for the cost
columns, which populate for the first time.

### Drift 1 — the mirror priced the ENTRY with a liquidation rule

`bear_rewrap` imported `_zero_bid_mark` and applied it at entry. `09aa02c`
displaced it there with `_entry_side_mark`, and production's next branch is the
PLAIN mark, so `_zero_bid_mark` is now unreachable at entry. The mirror
therefore needs a SECOND write-time basis beside `B5_SINCE`:

| Row written | Daily marks | Entry fill |
|---|---|---|
| before 2026-09-08 15:05:25 | plain mark | plain mark |
| 09-08 15:05:25 → 09-19 12:50:45 | B5 re-mark | B5 re-mark |
| after 2026-09-19 12:50:45 | B5 re-mark | side-aware |

The boundary is not a judgement call: nothing was written between 2026-09-08
22:02:15 and the 16:45:19 re-price.

### Drift 2 — the mirror DERIVED the entry day instead of reading it

This is the one that mattered, and it is the more general lesson.
`entry_date_for` picks the first grid day on which EVERY leg has a cached bar.
Production picked its day from the bars it held AT PRICING TIME, off the ANCHOR
leg alone, and carried the other legs forward. Those are different questions,
and the cache has since gained bars production never saw — the
`HISTORY_START_DATE` fix, the far-call fetch, and the 178 restored files.

On HYG they diverge: production filled 2025-04-14 off the long leg's first bar;
the mirror waited until 04-16 for both legs and rebuilt a 0.47 debit against the
stored 0.97.

**The day never needed deriving — it is recorded.** `dte_entry` is stamped as
`(expiration − entry_day).days` on the anchor, so the day reads back exactly.
The gate now reads it.

| | agree | differ |
|---|---|---|
| recorded vs derived entry day, 1,325 records | 1,324 | 1 (HYG 2025-04-09) |

That 1,324 is why the drift went unnoticed for so long, and why a rule change
would have been the wrong fix: the first rule I tried — mirror production's
anchor rule — reproduced HYG and broke 13 `bull_put_spread` rows that pass
today, because for those the anchor leg has bars now that it did not have then.
Reading the stamp is immune to that; re-deriving never can be.

A SUBSTITUTION has no recorded entry day — it was never traded — so it keeps
deriving one.

### What moved

Both gates now pass everything: bear debit 483/483, full universe 1,325/1,325.

| Study | Before | After | Verdict |
|---|---|---|---|
| `bear_rewrap` `long_diag` | dR +0.153, CI [+0.025, +0.281] | dR +0.159, CI [+0.035, +0.288] | unchanged, still clear of 0 |
| `bear_rewrap` `long_put` | dR −0.027, CI spans 0 | dR −0.022, CI spans 0 | unchanged null |
| `bear_rewrap` `wider` | dR −0.065, CI spans 0 | dR −0.064, CI spans 0 | unchanged null |
| `financed_spread` baseline | n=918 | n=919 | unchanged |

The cell counts move because the BOOK was re-priced, not because the mirror was.
The mirror change is verdict-neutral by construction: the gate read 482 ok / 1
fail both with and without the side basis, and the recorded-day fix moves one
row.

---

## 2026-09-19 (later) — the option-history cache is no longer deleted before a refetch, and proxy rows carry the cost columns

**Two code fixes from the [§2.11](next-steps.md#s2-11) queue. Neither changes a
price, a verdict or a recorded row.** The first stops a failed refetch from
destroying a cache file; the second stops the proxy writer from dropping three
columns it already computes.

_No population: these are code-behaviour claims, pinned in `tests/`, not data
claims. Suite 3,757 green._

### The cache is kept until a complete fetch replaces it

`scripts/backtest/shared/history.py` unlinked a cache file whose history did not
reach back far enough, then refetched. When the refetch returned no rows, nothing
was kept. That is how 178 files were lost between the 2026-09-05 snapshot and
2026-09-08 ([record](archive/20-hedge-programme-reorg-queues-cde-and-cache-loss.md#2026-09-08-eighth--far-call-fetch-run-twice-the-scraper-was-re-issuing-the-pages-three-month-default-range-fixed-178-lost-cache-files-restored-hedge_structure-stays-blocked-at-r2)).

The file is now never unlinked on the way in. A fetched file is staged beside the
cache and installed with `os.replace`, the same way
[`export_tabs.py`](../scripts/export_tabs.py) installs a pulled tab.

The run's own behaviour is unchanged. A shallow series is still dropped from the
in-memory maps, so a play that needed the earlier dates still prices as no-data.
The fix is about what survives on disk, not what a run prices on.

The underlying trigger was already gone: the scraper was re-issuing the page's
default three-month `startDate`, fixed in `lib/barchart/session.py`. The unlink
was the second half of that loss and stayed fragile on its own.
`tests/test_backtest_history_cache.py` pins all four cases.

### Proxy rows carry `pct_stale_days`, `cost_total` and `cost_basis`

`proxy.py::_evaluate` copied `_RESULT_COLS + _BASIS_COLS` off the simulation and
never `_COST_COLS`, so all 1,665 stored proxy rows are blank in those three
columns even on the priced tiers. `BacktestResults` carried them. This is the
same shape as the `exit_basis` gap fixed 2026-09-02, and the comment two lines
above the copy loop describes it.

| | `BacktestResults` | `BacktestProxy` before | `BacktestProxy` after |
|---|---|---|---|
| `pct_stale_days` | written | blank | written |
| `cost_total` | written | blank | written |
| `cost_basis` | blank while both cost knobs are 0 | blank | blank while both cost knobs are 0 |

`cost_basis` staying blank is the costs-off convention, not a remaining gap.

**The fix does not backfill.** The 1,665 rows already on the tab stay blank until
a `--redo` re-run, so a study that splits the proxy book on `cost_total` reads
every stored row as "not run under the cost model" — which is true of all of
them today.

---

## 2026-09-19 — backtest entry pricing — a sold leg with no bid fills at 0, and a debit that prices to a credit is refused

**Two production changes to `scripts/backtest/`: entry pricing is side-aware on a
one-sided quote, and a debit structure that prices to a net credit is no longer
written at all.** Nothing about study conclusions ships — this changes what the
ENGINE does, so the next run of either writer will differ from the tab on a small
number of rows. No recorded row was re-priced; that stays an operator decision.

_Population: v4, the 2026-09-08 22:38 exports (598 results rows, 1,665 proxy
rows). Row counts below were taken over both exports._

### The rule

Two separate rules, in the order the engine applies them.

**Entry pricing.** A leg whose entry-day quote has no bid is filled on the side it
actually trades: the BID, which is 0, when the leg is SOLD, and the ASK when it is
BOUGHT. Before, entry reused `_zero_bid_mark` — a LIQUIDATION rule, written for
daily marks and sign-independent — which handed a leg being sold half the ask as
premium RECEIVED.

The scope is deliberately narrow. The rule governs only an entry that falls
through to the quote-derived mark. An entry-day `Open` print still wins ahead of
it, and a genuine two-sided quote prices exactly as before. A row with no Bid and
no Ask column at all is NO QUOTE DATA, not a zero bid, and keeps its existing
fallback — that distinction is the whole change and is pinned by test.

**The gate.** A structure whose canonical name fixes it as a DEBIT
(`bull_call_spread`, `bear_put_spread`, `long_call`, `long_put`) that prices to
`entry_net < 0` is not priceable. No row is written. The real backtest tallies it
`debit_priced_to_credit`; the proxy puts that in `skip_reason` and appends the
reason to `proxy_detail`. The gate runs before the exit profile is chosen, so
`exit_basis = CREDIT` can no longer be reached from a fabricated credit.

### What it changes on the three known rows

| Row | Before | After |
|---|---|---|
| HYG 2025-04-09 (proxy) | entry −0.37, `exit_basis` CREDIT, +100% | entry **+0.97**, `exit_basis` BEAR_HE, **−100%** |
| SMH 2024-07-17 (proxy) | entry −0.50, `exit_basis` CREDIT, +448% | **refused**, `debit_priced_to_credit` |
| IWM 2024-03-25 (results) | entry −2.89, `exit_basis` CREDIT, −108% | **refused**, `debit_priced_to_credit` |

HYG is the one the entry rule fixes: the short 72P had no bar on the fill day, so
the entry carried its 04-10 `bid 0 / ask 2.68` snap and `ask/2` gave 1.34. It now
prices at 0 and the spread is a 0.97 debit, tagged `barchart_side`.

SMH and IWM are different: both legs printed, two-sided, on the entry day, so the
entry rule does not touch them. SMH's short 235P printed 8.05 against its own 7.00
ask — a bad print. IWM's legs are strike-inverted for their label: a bear put
spread long the 204P and short the 210P is not one, which is a CLASSIFICATION
defect, not a quote defect. The gate catches both because the arithmetic is the
same. **The classifier was not fixed here**; that is a separate item.

### What was deliberately not done

Legs quoted `bid == 0` on the entry day but filled at an `Open` print number 22
rows in BacktestResults and 27 in BacktestProxy. Extending the side-aware rule
over the `Open` print would reprice all of them — and 21 of the 22 and 26 of the
27 PREDATE the B5 fold, so it would rewrite four months of already-recorded
pre-fold evidence. That was not asked for and was not done.

| Shape | BacktestResults | BacktestProxy | of which pre-B5 |
|---|---|---|---|
| entry through the zero-bid path (repriced by this change) | 0 | 1 | 0 |
| `bid == 0` at entry but filled at an `Open` print (untouched) | 22 | 27 | 21 / 26 |

The exit fill was also left alone. `_price_leg` still uses `_zero_bid_mark` on
every daily mark, including the one the exit is taken at, and the same asymmetry
exists there: closing a LONG leg into a 0 bid receives `ask/2` rather than 0. The
case for changing it is weaker — a liquidation mark is the right question for a
mark-to-market path, and the exit day is picked by rules that read that path — but
it is not settled, and it is filed rather than decided.

### What happens next

[`next-steps.md`](next-steps.md) §2.11: the HYG fabricated-credit row is closed,
one row is added for the exit-side asymmetry, and one for the strike-inverted
`bear_put_spread` classification. `hedge_structure`'s R2 blocker is NOT closed —
the stored HYG row still holds −0.37 and only a re-price changes that.
