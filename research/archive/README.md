# Archive — the tuning log by period

Everything older than [`../current.md`](../current.md) is split by period into
the volumes below. When `current.md` grows past about 400 lines, its oldest
sections move into a new volume here and gain a row in the section index at the
foot of this page.

**Every volume carries a status line** directly under its title. It reads
`_Status: historical (covers …). Conclusions stand as of <date>._`, or says the
volume was cut without a review (volumes 22 to 28, 2026-12-22; volumes 29 and 30, 2026-12-26), or names
what superseded it after a `Superseded / qualified by:` label, as a link to the
document and section that changed plus a few words on what changed. Read the top
of any volume for the shape. The line exists because an agent sometimes reaches
a volume by grep rather than by link, and a confident conclusion with no marker
reads as current. Add the line when a volume is created. When later work
qualifies or refutes something in an older volume, update THAT volume's line.
The status stamp is the only thing in `archive/` that is meant to change.

Paths in these volumes predate 2026-08-11 and still say `backtests/study/`. The
code they name is now under `scripts/backtest_study/`.

## The volumes

| Volume | Covers | Topic |
|---|---|---|
| [`00-backtest-engine-backlog-2026-06.md`](00-backtest-engine-backlog-2026-06.md) | 2026-06-24/25, triaged 2026-08-15 | Backtest-engine backlog, triaged; not the live queue |
| [`01-exit-rules-attempts-1-7.md`](01-exit-rules-attempts-1-7.md) | 2026-06 | Baseline through Attempt 7: the first exit-rule grid |
| [`02-credit-debit-split-attempts-8-12.md`](02-credit-debit-split-attempts-8-12.md) | 2026-07-04 to 07-07 | Credit/debit split, Attempts 8 to 12, next-open entry basis |
| [`03-evaluations-attempt-13.md`](03-evaluations-attempt-13.md) | 2026-07-08 to 07-17 | MFE/MAE framework evaluations, Attempt 13, scoring keep/drop |
| [`04-pooled-evals-and-ladder.md`](04-pooled-evals-and-ladder.md) | 2026-07-18 to 07-20 | Pooled evaluations and the first deployment ladder |
| [`05-pooled-evals-762-and-regime-labels.md`](05-pooled-evals-762-and-regime-labels.md) | 2026-07-21 to 07-22 | The 762-row gate, regime-label validation, regime-gap backfill |
| [`06-mech-regime-and-shipped-exits.md`](06-mech-regime-and-shipped-exits.md) | 2026-07-22 | 25-date gate closed, mechanical-regime overlay, shipped exits |
| [`07-bear-put-demotion-thread-and-holdout.md`](07-bear-put-demotion-thread-and-holdout.md) | 2026-07-22 to 2026-08-04 | The bear_put demotion thread and the Feb to Apr 2026 holdout |
| [`08-pre-engine-book-and-year-split.md`](08-pre-engine-book-and-year-split.md) | 2026-07-27 to 2026-08-08 | Pre-engine discretionary book, year split, long-dated blind spot |
| [`09-v3-closeout.md`](09-v3-closeout.md) | 2026-08-11 | Completed book, the ML null, the DEPLOY arm, v3 close-out |
| [`10-post-closeout-ops-and-live-evals.md`](10-post-closeout-ops-and-live-evals.md) | 2026-08-12 | Rules split, v4 bridge deviation, live loop, live-vs-analysis evals |
| [`11-exit-conditioning.md`](11-exit-conditioning.md) | 2026-08-12 | Edge status, bear MFE give-back, the `be_after` grid, day-0 conditioning |
| [`12-wrappers-and-vol-sleeve.md`](12-wrappers-and-vol-sleeve.md) | 2026-08-12 | The `bear_rewrap` wrapper and the `vol_sleeve` study |
| [`13-account-sim-and-calendar-hedge.md`](13-account-sim-and-calendar-hedge.md) | 2026-08-13 | `account_sim` and `calendar_hedge`: registrations, runs, caps |
| [`14-volume-signal-demotion-and-audit.md`](14-volume-signal-demotion-and-audit.md) | 2026-08-13 | `volume_signal`, the demotion mechanism, method audit, compounding arm |
| [`15-era-scoping-suite-repair-and-selection-order.md`](15-era-scoping-suite-repair-and-selection-order.md) | 2026-08-14 to 08-15 | Era scoping, study-suite repair, `selection_order`, `--live-select` |
| [`16-first-runs-on-v3.md`](16-first-runs-on-v3.md) | 2026-08-19 | First runs of the v3-era studies, plus their replication reviews |
| [`17-v4-refresh-bear-deploy-and-vocabulary.md`](17-v4-refresh-bear-deploy-and-vocabulary.md) | 2026-08-22 to 08-27 | Verdict vocabulary, the v4 refresh, `bear_deploy`, `concurrency_correlation` |
| [`18-hedge-programme-exit-basis-and-text-loop.md`](18-hedge-programme-exit-basis-and-text-loop.md) | 2026-08-28 to 09-02 | The hedge programme, `exit_basis` re-measured, the text loop closed |
| [`19-2026-column-exit-drawdown-and-duplicate-repairs.md`](19-2026-column-exit-drawdown-and-duplicate-repairs.md) | 2026-09-04 to 09-07 | `hedge_concentration` GRADED, `exit_drawdown` UNDERPOWERED, the 2026 column, duplicate-row repairs |
| [`20-hedge-programme-reorg-queues-cde-and-cache-loss.md`](20-hedge-programme-reorg-queues-cde-and-cache-loss.md) | 2026-09-08 | Hedge studies renamed, robustness fold landed, queues C/D/E, the scraper-range cache loss and restore |
| [`21-ladder-overlay-closed-the-journal-walk-forward-and-the-pricer-mirror.md`](21-ladder-overlay-closed-the-journal-walk-forward-and-the-pricer-mirror.md) | 2026-09-09 to 09-17 | `ladder_overlay` CLOSED null on both eras, the journal walk-forward's first mapped rows, `live_loop/` folded into the journal, B5 mirrored into `bear_rewrap` |
| [`22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md`](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) | 2026-09-19 to 09-24 | Backtest pricing rebuilt, `account_sim` re-runs, and the stored-book repairs |
| [`23-suite-re-runs-operator-rulings-and-parked-drafts.md`](23-suite-re-runs-operator-rulings-and-parked-drafts.md) | 2026-09-27 to 10-09 | Suite re-runs, operator rulings, `narrow_to_fit`, and the parked drafts run |
| [`24-dip-buy-programme-gate-and-the-spy-benchmark.md`](24-dip-buy-programme-gate-and-the-spy-benchmark.md) | 2026-10-12 to 10-17 | `dip_buy` and the exploratory read, `programme_gate`, and the mechanical and SPY benchmarks |
| [`25-one-clock-book-regime-and-hedge-forecasts.md`](25-one-clock-book-regime-and-hedge-forecasts.md) | 2026-10-20 to 10-26 | The one-clock book, the regime and hedge-flow forecasts, and the suite re-run |
| [`26-profit-factor-review-and-the-tail-studies.md`](26-profit-factor-review-and-the-tail-studies.md) | 2026-10-29 to 11-18 | Profit-factor review, `mechanical_baseline`, the tail and rebound studies, and `focus_list` |
| [`27-trend-overlay-state-map-and-the-mechanical-rules.md`](27-trend-overlay-state-map-and-the-mechanical-rules.md) | 2026-11-21 to 11-28 | `trend_overlay`, `state_map`, the unsealed-date suite re-run, and the mechanical rules off the picks |
| [`28-state-of-play-headlines-and-the-2026-09-20-block.md`](28-state-of-play-headlines-and-the-2026-09-20-block.md) | 2026-08-31 to 2026-11-28 (headlines) and 2026-09-20 (block) | The state-of-play headline list through 2026-11-28, and the 2026-09-20 block |
| [`29-calendar-drift.md`](29-calendar-drift.md) | 2026-12-10 | `calendar_drift`: neither calendar window still pays on SPY |
| [`30-focus-structures-and-weak-close-reversal.md`](30-focus-structures-and-weak-close-reversal.md) | 2026-12-23 to 12-24 | `focus_structures`: no option structure beats shares; `weak_close_reversal`: the weak-close bounce is not shown |

## Section index

| Section | File |
|---------|------|
| Baseline | [archive/01](01-exit-rules-attempts-1-7.md) |
| Attempt 1 — WORSE ❌ | [archive/01](01-exit-rules-attempts-1-7.md) |
| Attempt 2 — WORSE ❌ | [archive/01](01-exit-rules-attempts-1-7.md) |
| Attempt 3 — BETTER, exit config now stable ✓ | [archive/01](01-exit-rules-attempts-1-7.md) |
| Attempt 4 — WORSE ❌ (trailing-on-profit-target) | [archive/01](01-exit-rules-attempts-1-7.md) |
| Attempt 5 — IDENTICAL ❌ | [archive/01](01-exit-rules-attempts-1-7.md) |
| Attempt 6 — BETTER ✓ (profit_target 0.60) | [archive/01](01-exit-rules-attempts-1-7.md) |
| Rules of thumb learned so far | [archive/01](01-exit-rules-attempts-1-7.md) |
| What actually drives losses — confidence, not regime | [archive/01](01-exit-rules-attempts-1-7.md) |
| The real next step: confidence-based position sizing | [archive/01](01-exit-rules-attempts-1-7.md) |
| Financing & IVSpread gates (2026-06-19) | [archive/01](01-exit-rules-attempts-1-7.md) |
| Attempt 7 — BETTER ✓ (profit_target=0.90 + trailing stop) | [archive/01](01-exit-rules-attempts-1-7.md) |
| Attempt 8 — Credit/debit split (2026-07-04) | [archive/02](02-credit-debit-split-attempts-8-12.md) |
| Attempt 9 — underlying-price exit study for credits ❌ | [archive/02](02-credit-debit-split-attempts-8-12.md) |
| Attempt 10 — BETTER ✓ (debit trailing stop removed) | [archive/02](02-credit-debit-split-attempts-8-12.md) |
| Attempt 11 — credit re-check on 18 rows ❌ | [archive/02](02-credit-debit-split-attempts-8-12.md) |
| Proxy backtest for untested plays (2026-07-06) | [archive/02](02-credit-debit-split-attempts-8-12.md) |
| Entry basis changed: EOD → next-day OPEN (2026-07-06) | [archive/02](02-credit-debit-split-attempts-8-12.md) |
| Attempt 12 — next_open re-baseline + grouped exit study | [archive/02](02-credit-debit-split-attempts-8-12.md) |
| 2026-07-08 — Framework evaluation on MFE/MAE basis | [archive/03](03-evaluations-attempt-13.md) |
| 2026-07-12 — Three-run evaluation (v1 / v2 / v3) | [archive/03](03-evaluations-attempt-13.md) |
| Attempt 13 — bear_call vetoed + credit stop removed ✓ | [archive/03](03-evaluations-attempt-13.md) |
| 2026-07-17 — Power check; scoring-column keep/drop | [archive/03](03-evaluations-attempt-13.md) |
| 2026-07-19 — Final evaluation at 607 pooled rows | [archive/04](04-pooled-evals-and-ladder.md) |
| 2026-07-18 — Early pooled power check at 523 rows | [archive/04](04-pooled-evals-and-ladder.md) |
| 2026-07-19 — Deployment ladder (`docs/deployment-rules.md`) | [archive/04](04-pooled-evals-and-ladder.md) |
| 2026-07-20 — Next-25 backtest dates: regime-gap selection | [archive/04](04-pooled-evals-and-ladder.md) |
| 2026-07-21 — ≥800-GATE EVALUATION at 762 pooled priced rows | [archive/05](05-pooled-evals-762-and-regime-labels.md) |
| 2026-07-21 — Edge status: honest assessment + priority queue | [archive/05](05-pooled-evals-762-and-regime-labels.md) |
| 2026-07-21 — Regime-label validation: 86 MARKET rows | [archive/05](05-pooled-evals-762-and-regime-labels.md) |
| 2026-07-22 — Regime-gap backfill: the 13 remaining dates | [archive/05](05-pooled-evals-762-and-regime-labels.md) |
| 2026-07-22 — 25-date gate CLOSED at 913 pooled priced | [archive/06](06-mech-regime-and-shipped-exits.md) |
| 2026-07-22 addenda 1–10 — mech_regime overlay, shipped BEAR_HE trail, `exit_basis`, `mech_cell`, SPY/VIX in Drive | [archive/06](06-mech-regime-and-shipped-exits.md) |
| 2026-07-22 addenda 11–14 — bear_put: cancellation, structure-keyed trail, pre-registration, DEMOTE verdict | [archive/07](07-bear-put-demotion-thread-and-holdout.md) |
| 2026-07-22 — Feb–Apr 2026 bear holdout: coverage + backfill status | [archive/07](07-bear-put-demotion-thread-and-holdout.md) |
| 2026-07-27 — the pre-engine discretionary book, and the long-dated blind spot | [archive/08](08-pre-engine-book-and-year-split.md) |
| 2026-08-08 — year-split evaluation on refreshed exports: 2025 IS the outlier | [archive/08](08-pre-engine-book-and-year-split.md) |
| 2026-08-11 — completed-book analysis: holdout coverage FULL, DEMOTE fires at n=164 | [archive/09](09-v3-closeout.md) |
| 2026-08-11 addendum — `bs_options_hist` DROPPED: attenuating + replay-contaminating | [archive/09](09-v3-closeout.md) |
| 2026-08-11 addendum — `mech_cell` BACKFILLED across the analysis tabs | [archive/09](09-v3-closeout.md) |
| 2026-08-11 — ML combination search RUN: NULL RESULT; bear `be_after` finding | [archive/09](09-v3-closeout.md) |
| 2026-08-11 — DEPLOY arm: hedge is real, `|delta| high` pick adopted | [archive/09](09-v3-closeout.md) |
| 2026-08-11 — v4 emission-composition bridge: PRE-REGISTRATION | [pre-registrations/f1_selection/benchmark/v4_bridge.md](../pre-registrations/f1_selection/benchmark/v4_bridge.md) |
| 2026-08-11 — v3 CLOSE-OUT: three findings SHIPPED, production delta measured | [archive/09](09-v3-closeout.md) |
| 2026-08-12 — deployment rules split: operator card vs evidence | [archive/10](10-post-closeout-ops-and-live-evals.md) |
| 2026-08-12 — v4 bridge: RECORDED DEVIATION from the pre-registration | [archive/10](10-post-closeout-ops-and-live-evals.md) |
| 2026-08-12 — live loop promoted to tracked code + fill mapper | [archive/10](10-post-closeout-ops-and-live-evals.md) |
| 2026-08-12 — v1 → v2 → v3 prompt-version comparison + June live-vs-analysis audit | [archive/10](10-post-closeout-ops-and-live-evals.md) |
| 2026-08-12 — Stage 1 live-vs-tier eval on July | [archive/10](10-post-closeout-ops-and-live-evals.md) |
| 2026-08-12 — deployment reference stats added to the operator card | [archive/10](10-post-closeout-ops-and-live-evals.md) |
| 2026-08-12 — edge status after close-out: real, narrow, NOT selection-tunable | [archive/11](11-exit-conditioning.md) |
| 2026-08-12 — bear MFE give-back below the breakeven-stop threshold (candidate, not run) | [archive/11](11-exit-conditioning.md) |
| 2026-08-12 — `be_after` grid RUN: does NOT ship; give-back pattern is in the underlying | [archive/11](11-exit-conditioning.md) |
| 2026-08-12 — day-0 underlying move: ARM C does not clear, no rule; sensitivity is structural | [archive/11](11-exit-conditioning.md) |
| 2026-08-12 — `bear_rewrap`: the WRAPPER is worth +0.085 but does not hold up | [archive/12](12-wrappers-and-vol-sleeve.md) |
| 2026-08-12 — `vol_sleeve`: PRE-REGISTRATION | [pre-registrations/f5_hedging/vol_sleeve.md](../study-map.md#hedging) |
| 2026-08-12 — `vol_sleeve` RUN: the sleeve DOUBLES DOWN; the calendar is the only survivor | [archive/12](12-wrappers-and-vol-sleeve.md) |
| 2026-08-13 — `account_sim`: PRE-REGISTRATION ($25k feasibility, caps, nothing ships) | [pre-registrations/f4_deployment/account_sim.md](../pre-registrations/f4_deployment/account_sim.md) |
| 2026-08-13 — `account_sim` RUN: caps survive, window doesn't; delta binds, not cash; grammar gap | [archive/13](13-account-sim-and-calendar-hedge.md) |
| 2026-08-13 — `calendar_hedge` RUN: R4 exact; H2 power-stopped at n=6, corr wrong-signed; needs new dates | [archive/13](13-account-sim-and-calendar-hedge.md) |
| 2026-08-13 — `calendar_hedge --arm S` RUN: 30/30 cells power-stopped; condor NOT EVALUABLE (39.9%); hedge programme blocked on new dates | [archive/13](13-account-sim-and-calendar-hedge.md) |
| 2026-08-13 — `calendar_hedge`: PRE-REGISTRATION (calendar candidate + gated ARM S sweep) | [pre-registrations/f5_hedging/hedge_structure.md](../pre-registrations/f5_hedging/hedge_structure.md) |
| 2026-08-13 — `account_sim` SIZING ARM ($1,000/position, per-pos 0.40x, net 3.00x) | [archive/13](13-account-sim-and-calendar-hedge.md) |
| 2026-08-13 — `account_sim` made CONFIG-DRIVEN (`config/account-sim.yml`) | [archive/13](13-account-sim-and-calendar-hedge.md) |
| 2026-08-13 — `account_sim` caps reconfigured to 0.25x / 2.50x | [archive/13](13-account-sim-and-calendar-hedge.md) |
| 2026-08-13 — method-config audit: −25 veto RETIRED, OIConfirm dropped, codex engine retired | [archive/14](14-volume-signal-demotion-and-audit.md) |
| 2026-08-13 — bear_put demotion mechanism CHOSEN: card veto §1.4, hedge sleeve carved out | [archive/14](14-volume-signal-demotion-and-audit.md) |
| 2026-08-13 — `volume_signal`: PRE-REGISTRATION | [pre-registrations/f2_management/volume_signal.md](../pre-registrations/f2_management/volume_signal.md) |
| 2026-08-13 — `volume_signal` RUN: NULL — the volume column is closed | [archive/14](14-volume-signal-demotion-and-audit.md) |
| 2026-08-13 — `account_sim` COMPOUNDING arm: costs money on this book; A2/A5 do not transfer | [archive/14](14-volume-signal-demotion-and-audit.md) |
| 2026-08-14 — `selection_order`: PRE-REGISTRATION (six ordering arms, O4 random control, G0 power pre-check) | [pre-registrations/f4_deployment/selection_order.md](../pre-registrations/f4_deployment/selection_order.md) |
| 2026-08-14 — `selection_order` RUN: POWER-STOPPED at G0 — 7–14% of the book moves, nothing read, nothing refuted | [archive/15](15-era-scoping-suite-repair-and-selection-order.md) |
| 2026-08-14 — study-suite triage: DEBIT_PROD exact-replay gate unsatisfiable; `bear_position_study` R partly contaminated | [archive/15](15-era-scoping-suite-repair-and-selection-order.md) |
| 2026-08-15 — structure-name defect FIXED: `bear put debit spread` backtested as a single long option; v4 re-run, v3 frozen | [archive/15](15-era-scoping-suite-repair-and-selection-order.md) |
| 2026-08-14 — three carried follow-ups closed: verdict grammar TOTAL, ARM H sizing floor skips, criterion (4) reworded | [archive/15](15-era-scoping-suite-repair-and-selection-order.md) |
| 2026-08-14 — `run --all` GREEN: two dead studies RETIRED, designed refusal now a runner status | [archive/15](15-era-scoping-suite-repair-and-selection-order.md) |
| 2026-08-14 — study-suite triage FIXED: gate classifies instead of asserting; `exit_basis` column UNUSABLE | [archive/15](15-era-scoping-suite-repair-and-selection-order.md) |
| 2026-08-15 — `account_sim --live-select` ARM ADDED: shipped selector run under history; 150 unpriceable candidates, 37 below-top-3 slots, §1.3 veto gap | [archive/15](15-era-scoping-suite-repair-and-selection-order.md) |
| 2026-08-15 — `enrich_queue_pilot` COMPLETE: kill switch NOT fired (deployed yield 9/10); queues a/b GO | [archive/15](15-era-scoping-suite-repair-and-selection-order.md) |
| 2026-08-19 — `account_sim` on v4: the date floor is not a density floor | [archive/16](16-first-runs-on-v3.md) |
| 2026-08-19 — `calendar_hedge` R4: a gate keyed to a snapshot is not a gate | [archive/16](16-first-runs-on-v3.md) |
| 2026-08-19 — `macro_event_study` first run (v3): tight windows UNDERPOWERED; NFP only readable cell; ARM X trigger fired, then killed by the survival control | [archive/16](16-first-runs-on-v3.md) |
| 2026-08-19 — `staged_exit` first run (v3): reactive-exit null EXTENDS to scheduled switches; 0 of 36 powered cells clears the CI | [archive/16](16-first-runs-on-v3.md) |
| 2026-08-19 — `emission_timing` first run (v3): ARM L LAG-TOLERANT (no decay within three sessions); ARM P NULL | [archive/16](16-first-runs-on-v3.md) |
| 2026-08-19 — `financed_spread` first run (v3): all seven cells NULL; naked short HARMFUL; post-scrape run’s one CANDIDATE (F4-d20 HOLD) | [archive/16](16-first-runs-on-v3.md) |
| 2026-08-19 — `portfolio_delta` first run (v3): NOISE on the primary; ladder is LONG-ONLY BY CONSTRUCTION | [archive/16](16-first-runs-on-v3.md) |
| 2026-08-19 — Disagreement logs, four-study + `financed_spread` replication reviews | [archive/16](16-first-runs-on-v3.md) |
| 2026-08-22 — "POWER STOP" RETIRED for UNDERPOWERED; `ml_combination` v4 debut FIXED | [archive/17](17-v4-refresh-bear-deploy-and-vocabulary.md) |
| 2026-08-22 — `concurrency_correlation`: PRE-REGISTRATION (ladder DEPTH is not the problem, book SIZE is unmeasured) | [pre-registrations/f4_deployment/concurrency_correlation.md](../pre-registrations/f4_deployment/concurrency_correlation.md) · [archive/17](17-v4-refresh-bear-deploy-and-vocabulary.md) |
| 2026-08-24 — v4 refresh evaluated: first rollback-trigger census (`be_after` REVERTED), credit book calibrates, `exit_mechanism_study` repaired; ARM P "candidate" OFF-BASIS | [archive/17](17-v4-refresh-bear-deploy-and-vocabulary.md) |
| 2026-08-24 — `bear_deploy` registered and graded: pick line PULLED, sleeve = operator policy, far-OTM prohibition retained; D1 window check made fail-closed | [archive/17](17-v4-refresh-bear-deploy-and-vocabulary.md) |
| 2026-08-24 — docs: ARM labels STUDY-LOCAL (`arm-index.md`); pre-registrations consolidated to one template; `ml-plan.md` split and deleted | [archive/17](17-v4-refresh-bear-deploy-and-vocabulary.md) |
| 2026-08-27 — full-suite re-run on the 140-date book; one HARD row blocks the debit exit family; two fixes (reports repaired, HYG boundary-tie widened) unblock it | [archive/17](17-v4-refresh-bear-deploy-and-vocabulary.md) |
| 2026-08-28 — `hedge_timing` (f4, NEW): GAP-UP CONTRARY, §4 prohibition drafted and HELD; chop / broad decline NULL; strict streak UNTESTABLE | [archive/18](18-hedge-programme-exit-basis-and-text-loop.md) |
| 2026-08-29 — feasibility pass for the queued max-drawdown hedge study (design notes, not a registration) | [archive/18](18-hedge-programme-exit-basis-and-text-loop.md) |
| 2026-08-31 — `hedge_exposure`: built, run, verdict-less by design; two errata; independent audit F8–F16; RATIFIED population `all` → UNDERPOWERED + MEASUREMENT-ONLY (curve understates max DD by 40.2%) | [archive/18](18-hedge-programme-exit-basis-and-text-loop.md) |
| 2026-08-31 — `study_review` inlines a study’s errata as authority; ARM M’s understatement recorded against D3 / H3 / H4 | [archive/18](18-hedge-programme-exit-basis-and-text-loop.md) |
| 2026-08-31 — `hedge_concentration` REGISTERED off a plan-time census, then BUILT and RUN the same night: PRECONDITION-NULL, and a POWERED one | [archive/18](18-hedge-programme-exit-basis-and-text-loop.md) |
| 2026-09-02 — `exit_basis` re-measured: the ban was right for v3 and WRONG for v4 (485/485 labelled); the proxy half never wrote at all | [archive/18](18-hedge-programme-exit-basis-and-text-loop.md) |
| 2026-09-02 — `exit_basis` now AUDITED, not trusted: three one-directional checks, reporting only | [archive/18](18-hedge-programme-exit-basis-and-text-loop.md) |
| 2026-09-02 — the text ↔ backtest loop BUILT and first-run: text NULLS (`exit_from_text` CONTRARY on bull calls, `prompt_eval` at the variance floor); thread closed | [archive/18](18-hedge-programme-exit-basis-and-text-loop.md) |
| 2026-09-04 — `hedge_concentration` GRADED and §2.1 CLOSED; `concurrency_correlation` BUILT and first-run: NOISE | [archive/19](19-2026-column-exit-drawdown-and-duplicate-repairs.md) |
| 2026-09-04 — first export with 2026 signal dates (166 dates, 13 in 2026); full-suite re-run: no headline verdict moves, the per-year clause bites for the first time (bear-debit `be_after` census re-FIRES on 2026, `next_day_move` ARM R and `exit_from_text` E2 lose their candidates, `portfolio_delta` keeps only B 1.00); campaign b closed | [archive/19](19-2026-column-exit-drawdown-and-duplicate-repairs.md) |
| 2026-09-05 — `exit_drawdown` (NEW, f2): walk-forward exit hypotheses on account-level drawdown — UNDERPOWERED on PRIMARY; the two powered `all` cells are NULL | [archive/19](19-2026-column-exit-drawdown-and-duplicate-repairs.md) |
| 2026-09-05 (later) — `overview.md` and `glossary.md` rewritten for a reader who has lost the thread; the long-dated blind spot is scoped DEBIT-ONLY | [archive/19](19-2026-column-exit-drawdown-and-duplicate-repairs.md) |
| 2026-09-06 — the gap-up hedge prohibition is ACCEPTED; the four missing rows are re-priced; a hedge-open indicator becomes the open item | [archive/19](19-2026-column-exit-drawdown-and-duplicate-repairs.md) |
| 2026-09-06 (later) — the SPY duplicate and 15 older duplicate rows are DROPPED; the export is 524 rows; `AnalysisClaude` keeps both runs | [archive/19](19-2026-column-exit-drawdown-and-duplicate-repairs.md) |
| 2026-09-06 (third) — 40 pre-registered dates were never run; the 2026 sample misses its own crash | [archive/19](19-2026-column-exit-drawdown-and-duplicate-repairs.md) |
| 2026-09-07 later — the 12 stale backtest rows are dropped, and the backtest can no longer double a row | [archive/19](19-2026-column-exit-drawdown-and-duplicate-repairs.md) |
| 2026-09-07 — the three doubled analysis dates are repaired; the pipeline now REFUSES a date it has analysed | [archive/19](19-2026-column-exit-drawdown-and-duplicate-repairs.md) |
| 2026-09-07 (later) — robustness review: twelve items built, six landed in the tree, six wait in two worktrees for the campaign to end | [archive/19](19-2026-column-exit-drawdown-and-duplicate-repairs.md) |
| 2026-09-07 (fourth) — hedge_structure — the new dates do not unblock it; two cached legs have gone missing | [archive/19](19-2026-column-exit-drawdown-and-duplicate-repairs.md) |
| 2026-09-07 (fifth) — hedge programme — criteria consolidated, two studies deleted | [archive/19](19-2026-column-exit-drawdown-and-duplicate-repairs.md) |
| 2026-09-08 — hedge programme — three studies renamed after their question; the two deleted studies lose their leftover files | [archive/20](20-hedge-programme-reorg-queues-cde-and-cache-loss.md) |
| 2026-09-08 (later) — robustness fold LANDED on main; results-tab headers aligned; queue D stopped with six failed dates | [archive/20](20-hedge-programme-reorg-queues-cde-and-cache-loss.md) |
| 2026-09-08 (third) — hedge programme: plan deleted, spine moved into `f5_hedging/README.md`, follow-ups filed in §2.12 | [archive/20](20-hedge-programme-reorg-queues-cde-and-cache-loss.md) |
| 2026-09-08 (fourth) — `exit_drawdown` ARM P dollars ACK recorded; the SCOPED reading is in force | [archive/20](20-hedge-programme-reorg-queues-cde-and-cache-loss.md) |
| 2026-09-08 (fifth) — `exit_drawdown` errata FOLDED into the registration; the file is gone | [archive/20](20-hedge-programme-reorg-queues-cde-and-cache-loss.md) |
| 2026-09-08 (fifth) — queues C, D and E are run: 42 dates added, and the 2026 column now samples March | [archive/20](20-hedge-programme-reorg-queues-cde-and-cache-loss.md) |
| 2026-09-08 (sixth) — the two sleeve-sizing bodies in `account_sim` / `portfolio_delta` are folded onto `lib/hedge_criteria.sleeve_pick`; identical print | [archive/20](20-hedge-programme-reorg-queues-cde-and-cache-loss.md) |
| 2026-09-08 (seventh) — far-call fetch for `hedge_structure` Q2: pre-run note, then the fetch; R2 fails on the new export before any of it | [archive/20](20-hedge-programme-reorg-queues-cde-and-cache-loss.md) |
| 2026-09-08 (eighth) — far-call fetch run twice: the scraper was re-issuing the page's three-month default range, fixed; 178 lost cache files restored; hedge_structure stays blocked at R2 | [archive/20](20-hedge-programme-reorg-queues-cde-and-cache-loss.md) |
| 2026-09-24 (latest) — backtest costs — commission only; the operator fills spreads at the mid | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-09-24 (earlier) — backtest pricing — a junk quote is no longer a price, a mark or a spread | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-09-23 (evening) — mtm_curve — the book equity curve was gross of costs, the rows were net | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-09-23 (later) — backtest engine — a simulated path may no longer outlive its price data | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-09-23 — backtest pricing — Black-Scholes is abolished; four entry refusals, real per-leg greeks | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-09-23 — June–July 2026 backfill — 24 dates analysed on v4, 11 priced, the rest pending | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-09-22 (evening) — journal repair lands, cost model on, five queue items decided | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-09-22 (later) — bear debits — a fast exit cuts the loss, still loses after costs | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-09-22 — account_sim — a Turtle drawdown throttle is inert at $25,000, closed unregistered | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-09-21 — account_sim — the registered cap cell prints FEASIBLE, the run on record does not | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-09-20 (sixth) — account_sim — re-run identical; the floor carries the drawdown; a plan is filed | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-09-20 (fifth) — check_prose — unreadable prose is rejected when it is written | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-09-20 (fourth) — account_sim — the capital ladder prints again; no registered rung passes A3 | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-09-20 (third) — backtest classifier — six priced rows used strikes from the narrative; fixed | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-09-20 (later) — stored book — a cache-only re-price moves 370 of 2,234 rows | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-09-20 — suite re-run read in full — 18 of 31 verdicts moved, two touch shipped rules | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-09-19 (sixth) — the 14 pre-fill exits are now detected, not just counted | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-09-19 (fifth) — TLT 2025-04-01 is not a new defect: it is a phantom pre-entry exit, and 16 others like it | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-09-19 (fourth) — the exit FILLS on the next two-sided day, not on the trigger day's bid-less mark | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-09-19 (later still) — the 2025-04-09 re-price, and the two mirror drifts it exposed; `hedge_structure` unblocked | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-09-19 (later) — the option-history cache is no longer deleted before a refetch, and proxy rows carry the cost columns | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-09-19 — backtest entry pricing — a sold leg with no bid fills at 0, and a debit that prices to a credit is refused | [archive/22](22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md) |
| 2026-10-09 — parked drafts accepted by default and run | [archive/23](23-suite-re-runs-operator-rulings-and-parked-drafts.md) |
| 2026-10-09 — `holdout_seal` accepted by default: sealed from 2026-09-23 | [archive/23](23-suite-re-runs-operator-rulings-and-parked-drafts.md) |
| 2026-10-09 — narrow_to_fit: a 20% net floor changes no verdict | [archive/23](23-suite-re-runs-operator-rulings-and-parked-drafts.md) |
| 2026-10-09 — `index_bear_hedge`: forward STILL-OPEN; in-sample, the insurance cost more than it paid | [archive/23](23-suite-re-runs-operator-rulings-and-parked-drafts.md) |
| 2026-10-09 — `bear_fast_exit` — a session-1 exit cuts the bear-debit loss and still loses | [archive/23](23-suite-re-runs-operator-rulings-and-parked-drafts.md) |
| 2026-10-09 — `ruin_bound` — refusing the unaffordable pick keeps ruin away; nothing passes at $1,000 | [archive/23](23-suite-re-runs-operator-rulings-and-parked-drafts.md) |
| 2026-10-09 — cost sensitivity (N1): both tiers vanish, and there was no gross edge to lose | [archive/23](23-suite-re-runs-operator-rulings-and-parked-drafts.md) |
| 2026-10-09 — mechanical_benchmark — not built yet, awaiting a scrape; nothing ships | [archive/23](23-suite-re-runs-operator-rulings-and-parked-drafts.md) |
| 2026-10-07 — narrow_to_fit graded: headline NULL, $500 NARROW-FEASIBLE | [archive/23](23-suite-re-runs-operator-rulings-and-parked-drafts.md) |
| 2026-10-07 — `ticker_class`: index ETFs are not more reliable | [archive/23](23-suite-re-runs-operator-rulings-and-parked-drafts.md) |
| 2026-10-06 — sizing levers: ticker cap, credit census, overfitting | [archive/23](23-suite-re-runs-operator-rulings-and-parked-drafts.md) |
| 2026-10-01 — entry window, and `narrow_to_fit`'s cached cells | [archive/23](23-suite-re-runs-operator-rulings-and-parked-drafts.md) |
| 2026-09-29 — operator rulings, the 1.50 cell and the 2026 column | [archive/23](23-suite-re-runs-operator-rulings-and-parked-drafts.md) |
| 2026-09-28 — loader rulings and suite re-run — the book reads again | [archive/23](23-suite-re-runs-operator-rulings-and-parked-drafts.md) |
| 2026-09-27 — suite re-run — ten studies stop, and the other 22 read a book the loader misreads | [archive/23](23-suite-re-runs-operator-rulings-and-parked-drafts.md) |
| 2026-10-17 — results moved out of pre-registrations | [archive/24](24-dip-buy-programme-gate-and-the-spy-benchmark.md) |
| 2026-10-15 — spy_benchmark: the picks do not beat a SPY call spread, gross | [archive/24](24-dip-buy-programme-gate-and-the-spy-benchmark.md) |
| 2026-10-15 — mechanical_benchmark P1 corrected: the CONTRARY survives the spot fix and the tier port | [archive/24](24-dip-buy-programme-gate-and-the-spy-benchmark.md) |
| 2026-10-14 — SPY-only benchmark registered (post hoc) | [archive/24](24-dip-buy-programme-gate-and-the-spy-benchmark.md) |
| 2026-10-14 — mechanical_benchmark: the mechanical spread beats the picks on their own tickers | [archive/24](24-dip-buy-programme-gate-and-the-spy-benchmark.md) |
| 2026-10-13 — programme_gate registered before any P1 result | [archive/24](24-dip-buy-programme-gate-and-the-spy-benchmark.md) |
| 2026-10-13 — external read: SOTA paper adds no evidence for this book | [archive/24](24-dip-buy-programme-gate-and-the-spy-benchmark.md) |
| 2026-10-13 — earnings_vol: neither earnings structure pays, and the calendar's edge is the spread | [archive/24](24-dip-buy-programme-gate-and-the-spy-benchmark.md) |
| 2026-10-12 — index_vrp: a short SPY condor shares the book's bad months, not its bad days | [archive/24](24-dip-buy-programme-gate-and-the-spy-benchmark.md) |
| 2026-10-12 — direction_hit: nothing known at entry predicts the underlying's direction | [archive/24](24-dip-buy-programme-gate-and-the-spy-benchmark.md) |
| 2026-10-12 — regime_map: Tier A on falling-market dates is the one cell both eras agree on | [archive/24](24-dip-buy-programme-gate-and-the-spy-benchmark.md) |
| 2026-10-12 — adaptive_ladder: the walk-forward adapter beats M0 once, on a menu built in hindsight | [archive/24](24-dip-buy-programme-gate-and-the-spy-benchmark.md) |
| 2026-10-12 — exploratory read: v4 is a bull tape, and the vetoes are its only ladder edge | [archive/24](24-dip-buy-programme-gate-and-the-spy-benchmark.md) |
| 2026-10-12 — dip_buy accepted by default: forward STILL-OPEN behind the seal | [archive/24](24-dip-buy-programme-gate-and-the-spy-benchmark.md) |
| 2026-10-26 — suite re-run on the one-clock book: 16 verdicts moved, nothing ships | [archive/25](25-one-clock-book-regime-and-hedge-forecasts.md) |
| 2026-10-26 — mechanical_baseline registered: a weekly SPY call spread as the replacement candidate | [archive/25](25-one-clock-book-regime-and-hedge-forecasts.md) |
| 2026-10-23 — heavy hedging in the flow does not forecast SPY; it arrives after the fall has begun | [archive/25](25-one-clock-book-regime-and-hedge-forecasts.md) |
| 2026-10-23 — the market regime label does not forecast SPY; the ten names show one fragile flag | [archive/25](25-one-clock-book-regime-and-hedge-forecasts.md) |
| 2026-10-23 — every leg of an entry now fills at the same close | [archive/25](25-one-clock-book-regime-and-hedge-forecasts.md) |
| 2026-10-22 — spread entries mix times of day, a few rows carry large P&L | [archive/25](25-one-clock-book-regime-and-hedge-forecasts.md) |
| 2026-10-22 — the 2026 book, described: break-even before one strangle, no cut proven better | [archive/25](25-one-clock-book-regime-and-hedge-forecasts.md) |
| 2026-10-21 — pending open rows leave the outcome book | [archive/25](25-one-clock-book-regime-and-hedge-forecasts.md) |
| 2026-10-21 — regime_confirm: a BEAR flip that persists is not a proven sell-off signal | [archive/25](25-one-clock-book-regime-and-hedge-forecasts.md) |
| 2026-10-20 — direction_hit re-run on fresh stock bars: still NULL | [archive/25](25-one-clock-book-regime-and-hedge-forecasts.md) |
| 2026-10-20 — analysis rows now name the prompt and model that wrote them | [archive/25](25-one-clock-book-regime-and-hedge-forecasts.md) |
| 2026-10-20 — bear_rewrap: substitutions obey the entry window; only long_diag's count moves | [archive/25](25-one-clock-book-regime-and-hedge-forecasts.md) |
| 2026-11-18 — daily_vol_structure: no daily straddle or ratio pays on QQQ or SMH | [archive/26](26-profit-factor-review-and-the-tail-studies.md) |
| 2026-11-16 — selloff_put_diagonal: every cell built, the verdict holds | [archive/26](26-profit-factor-review-and-the-tail-studies.md) |
| 2026-11-15 — focus_list first run: beats the card on v4, not on v3 | [archive/26](26-profit-factor-review-and-the-tail-studies.md) |
| 2026-11-15 — focus_list registered: a fixed watchlist against the card | [archive/26](26-profit-factor-review-and-the-tail-studies.md) |
| 2026-11-15 — tail_rebound_etf: no rebound edge on QQQ or SMH either | [archive/26](26-profit-factor-review-and-the-tail-studies.md) |
| 2026-11-15 — tail_rebound: no rebound edge after SPY tail falls, 1993 on | [archive/26](26-profit-factor-review-and-the-tail-studies.md) |
| 2026-11-14 — tail_breach_intraday: intraday breaches not forecastable, 5% falls too rare | [archive/26](26-profit-factor-review-and-the-tail-studies.md) |
| 2026-11-14 — tail_breach: tail breaches run at a steady rate, and vol state does not forecast them | [archive/26](26-profit-factor-review-and-the-tail-studies.md) |
| 2026-11-13 — selloff_put_diagonal: a sell-off entry pays, but no more than calm weeks | [archive/26](26-profit-factor-review-and-the-tail-studies.md) |
| 2026-11-11 — mechanical_baseline: the weekly SPY call spread does not replace the picks | [archive/26](26-profit-factor-review-and-the-tail-studies.md) |
| 2026-11-06 — the operator views flow inside baseline_read's forward window | [archive/26](26-profit-factor-review-and-the-tail-studies.md) |
| 2026-11-06 — long straddles and backspreads after a vol expansion: untested, one SPY study proposed | [archive/26](26-profit-factor-review-and-the-tail-studies.md) |
| 2026-10-29 (later) — profit factor review: shipped rules carry the edge, nothing new ships | [archive/26](26-profit-factor-review-and-the-tail-studies.md) |
| 2026-10-29 — bear put spreads carry the v4 book's loss, and they lose on direction | [archive/26](26-profit-factor-review-and-the-tail-studies.md) |
| 2026-11-28 — two more shares-only rules: volatility scaling is null, dips pay a risk premium | [archive/27](27-trend-overlay-state-map-and-the-mechanical-rules.md) |
| 2026-11-27 — four mechanical rules off the picks: none ships | [archive/27](27-trend-overlay-state-map-and-the-mechanical-rules.md) |
| 2026-11-27 — re-price, partial-bar strip, and the full suite on the unsealed dates | [archive/27](27-trend-overlay-state-map-and-the-mechanical-rules.md) |
| 2026-11-27 — ticker_regime_move: the per-ticker regime label restates the trend flag | [archive/27](27-trend-overlay-state-map-and-the-mechanical-rules.md) |
| 2026-11-26 — seal lifted; suite re-run on the unsealed dates (44 of 63 studies) | [archive/27](27-trend-overlay-state-map-and-the-mechanical-rules.md) |
| 2026-11-26 — data refresh, seal condition met, two bug fixes | [archive/27](27-trend-overlay-state-map-and-the-mechanical-rules.md) |
| 2026-11-21 — trend_overlay: a slow trend rule roughly halves drawdown, but not clear of noise | [archive/27](27-trend-overlay-state-map-and-the-mechanical-rules.md) |
| 2026-11-21 — signal_call_calendar: no edge after a bear or extreme-vol signal | [archive/27](27-trend-overlay-state-map-and-the-mechanical-rules.md) |
| 2026-11-21 — state_map: no market state warned before a top | [archive/27](27-trend-overlay-state-map-and-the-mechanical-rules.md) |
| 2026-11-21 — bear strategies in 2026: peek, ungraded, sealed dates | [archive/27](27-trend-overlay-state-map-and-the-mechanical-rules.md) |
| 2026-12-10 — calendar_drift: neither calendar window still pays on SPY | [archive/29](29-calendar-drift.md) |
| 2026-12-23 — focus_structures: no option structure beats shares on the five focus names | [archive/30](30-focus-structures-and-weak-close-reversal.md) |
| 2026-12-24 — weak_close_reversal: the weak-close bounce is smaller since publication and not shown | [archive/30](30-focus-structures-and-weak-close-reversal.md) |
