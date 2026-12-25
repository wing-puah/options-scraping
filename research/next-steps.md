# Next steps — the queue

This file is the queue and nothing else. Every item leads with its status, then
what it is waiting on, then the decision or finding in one line, then links.
Nothing here restates a result: for where the research stands, read the
[State of play](current.md#state-of-play) block at the top of
[`current.md`](current.md), which is authoritative. Section numbers are
**stable labels** cited from code, tests and the archive, so a closed item keeps
its number as a one-line stub with a link. Written 2026-08-31, cut to queue-only
2026-09-05.

<a id="s0"></a>
## 0. Repo state — read first

<a id="plan-20261224"></a>
### Plan from 2026-12-24 — one gated edge study, then S6

**The position.** The operator approved a plan on 2026-12-24 that lifts the cap from one new study
to two. The first is `weak_close_reversal`, and the second is `selloff_risk_budget`. This plan adds
to the [2026-12-10 plan](#plan-20261210) and replaces none of it.

| Step | What | Waits on |
|---|---|---|
| W0 | DONE 2026-12-24 — round 0 passed: the source check, and a power screen that read no outcome | nothing |
| W1 | DONE 2026-12-24 — [`weak_close_reversal`](pre-registrations/f1_selection/signal/weak_close_reversal.md) prints `UNDERPOWERED`, forward `STILL-OPEN`; recorded and graded ([entry](archive/30-focus-structures-and-weak-close-reversal.md#2026-12-24--weak_close_reversal-the-weak-close-bounce-is-smaller-since-publication-and-not-shown)) | nothing |
| W2 | CLOSED 2026-12-24 — the option-cost registration does not open, because W1 printed no `CANDIDATE` | nothing |
| W3 | DROPPED 2026-12-24 — `selloff_risk_budget` failed its power screen and is not registered ([item 27](#selloff-risk-budget)). The operator adopted a cap of three open positions the same day ([rule](../docs/deployment-rules.md#position-cap)) | nothing |
| W4 | DONE 2026-12-24 — [`position_cap_replay`](pre-registrations/f4_deployment/position_cap_replay.md) prints `DOES NOT MEET THE BOUNDS`: the cap of three is not enough at a $1,000 stop on $13,000 ([entry](current.md#2026-12-24--position_cap_replay-the-three-position-cap-is-not-enough-at-a-1000-stop)). The operator ruled the same day: no card change | nothing |

**W4 is an exception to the arm cap.** The [feasibility plan](account-sim-feasibility-plan.md) caps
new arms on this era at three, and `ruin_bound` used all three. The operator approved
`position_cap_replay` as a one-off fourth on 2026-12-24. A fifth needs its own ruling. The study
changes no rule: the card, the cap and the stop stay as they are, whatever it prints.

**What S6 would have stated.** It was dropped at its power screen on 2026-12-24, so nothing here
is owed. The plan had asked its registration for three things:

- 2026 is printed only, never graded;
- the conversion from its shares result to `ruin_bound` dollars is written down;
- a note says how survivorship affects the single-name sample.

**Why this is an exception to item 28.** [Item 28](#close-state-forecast-family) proposes to close
the market-state forecast family, and `weak_close_reversal` belongs to it. The exception rests on
power alone: the screen says the test can see an effect of the published size. The published size is
the in-sample size. The audit shows the annual return falling from 18.19% to 5.05%, so the true
effect is probably smaller than the one this power covers.

**Dropped while planning.** Do not propose these again without a new argument.

- **Weekend option decay.** It is worth under 1% of premium, on a fifth of entries.
- **An IV-rich or IV-cheap structure switch on the focus names.** It is a re-cut of
  `focus_structures`.
- **Single-stock option momentum.** It needs option chains for hundreds of names.
- **Aggregate call buying as a contrarian signal.** It needs paid open/close data.

<a id="plan-20261210"></a>
### Plan from 2026-12-10 — clear the owed runs, track the forward reads, one new study

**The position.** No research ran between 2026-11-28 and 2026-12-10, and the
study exports still end at 2026-11-25. This plan clears the owed runs first,
then builds one table of the open forward reads, then drafts at most one new
study. It adds to the [2026-10-13 plan](#plan-20261013) and replaces none of it.

**What a read-only check found on 2026-12-10.**

- The analysis and backtest exports were last written on 2026-11-27. They hold
  no row dated after 2026-11-25.
- The shares-only price files under `backtests/<study>/` also end at
  2026-11-25. So `calendar_drift` never had its graded run.
- `BaselineDaily` runs to 2026-12-08. It has no row for 2026-12-02, because
  that session has no scrape.
- The analyses for 2026-12-07 and 2026-12-08 were written on 2026-12-10. Both
  label the market `BEAR` with expanding volatility. The 2026-12-09 analysis
  waits on its compile.

| Step | What | Waits on |
|---|---|---|
| S1 | DONE 2026-12-10 — backtest and proxy ran from 2026-10-26, the exports were refreshed and the cache was backed up. The watchdog fails only on 2026-12-09, whose compile had not yet run | one more pass after the 2026-12-09 analysis |
| S2 | DONE 2026-12-10 — `calendar_drift` prints `NULL` on both arms, forward `STILL-OPEN`; recorded and graded ([entry](archive/29-calendar-drift.md#2026-12-10--calendar_drift-neither-calendar-window-still-pays-on-spy)) | nothing |
| S3 | DONE 2026-12-10 — [the table](pre-registrations/README.md#open-forward-reads) holds 37 open reads; 14 rows need a ruling (item 26) | nothing |
| S4 | DONE 2026-12-10 — both owed parts of `tier_contrast_forward` are built and reviewed, and suite looks are logged by hand ([item 25](#tier-contrast-forward)) | nothing |
| S5 | DONE 2026-12-10 — [`operator_read`](pre-registrations/f4_deployment/operator_read.md) is registered forward-only and built; first run `STILL-OPEN` ([§2.5](#s2-5)) | forward dates |
| S6 | DROPPED 2026-12-24 — `selloff_risk_budget` failed its planted-effect power check ([item 27](#selloff-risk-budget)) | nothing |
| S7 | Dated items. DONE 2026-12-25: the `selloff_put_diagonal` calm weeks ([§2.23](#s2-23)). Still due: the FOMC minutes top-up near 2026-12-30 (§2.36) | the date |

**Why this order.**

- **S2 loses nothing by running late.** Gate `GE` fixes the final session, and
  each refreshed run counts forward events by event date. The 2026-12-09 FOMC
  day still counts.
- **S3 comes before any re-run on refreshed exports.** The 2026-11-21 peek
  spent three forward reads
  ([entry](archive/27-trend-overlay-state-map-and-the-mechanical-rules.md#2026-11-21--bear-strategies-in-2026-peek-ungraded-sealed-dates)).
  This sell-off is the first on the v4 book, so the same mistake is cheap to
  repeat.
- **The full-suite hold is lifted (S4, 2026-12-10).** On refreshed exports,
  `regime_map` and `v4_bridge` print v4 tier means that include rows dated from
  2026-11-28. The registration already rules that such a print cannot move the
  result. After a suite run, add one to the "Looks spent" cell of the
  `tier_contrast_forward` row in the forward-reads table.
- **S5 is the most direct test of the flow layer.** It grades the plays the
  operator took. The journal now holds more mapped closes than the gate in §2.5
  asks for. The registration is forward-only, because the operator has seen the
  realized results.
- **S6 is the only new study.** Three other candidates failed a power screen;
  item 27 names them so they are not proposed again.

**Noted on the S1 run.** The exports now hold 1,254 results rows and 2,315 proxy rows, through
signal date 2026-12-08. The backtest's closing summary prints pooled P&L and its five best and
worst rows for the whole bounded window, and that window now includes dates from 2026-11-28.
The summary carries no tier label, so it is not the tier contrast. S4 should still decide
whether the daily loop's summary needs a cut at the forward start.

**Do not look before the read.**

- Tier A and B against Tier C on rows dated from 2026-11-28.
- `focus_list` outcomes inside its forward window.
- Option P&L on a sell-off trigger or a volatility onset dated after its
  study's registration.
- Any ad hoc bear or index-hedge tally for this sell-off.

`refuse_floor_forward` is the exception. It is graded by a confidence sequence,
so each suite run may read it.

**Owed by the operator, most blocking first.**

1. [Item 22](#exit-mark-clock), the exit-mark rule. It holds `selection_order`
   O3 and the capped line of `tier_contrast_forward`.
2. Item 20: the `spy_dip_forward` evidence line, the §4 gap-up prohibition, and
   the DBC ruling.
3. Item 28: close the market-state forecast family to new registrations.
4. §2.34 and §2.16, two production changes that wait on a go-ahead.
5. The scraper: keep or stop. Undecided since 2026-10-23.

<a id="plan-20261013"></a>
### Plan from 2026-10-13 — decide whether the flow layer earns its keep

**The question.** The infrastructure is sound, but no tested edge survives on
v4 except the vetoes and Tier A on dip dates. The plan spends effort only on
the reads that decide whether to keep the flow-selection layer. No new idea
studies until P1 and P2 are read.

| Step | Who | What | Blocks |
|---|---|---|---|
| P0 | DONE 2026-10-13 | Kill rule registered as [`programme_gate`](pre-registrations/f4_deployment/programme_gate.md), before any result | nothing |
| P1 | DONE 2026-10-14, corrected 2026-10-15 | `mechanical_benchmark` same-ticker read: `ARM M1` meets `CONTRARY` on the corrected run; the gate reads `WAIT` | the operator reads the `CONTRARY` |
| P2 | DONE 2026-10-15 | `spy_benchmark` prints `DOES-NOT-BEAT`, post hoc; recorded beside the gate | nothing |
| P3 | Claude | DONE 2026-10-13 — the study book's tier port is retired (item 8) | nothing; P5 carries the moved tiers |
| P4 | Both | Keep the daily loop running at the card's sizes | forward grades |
| P5 | Claude | Suite re-run once sealed dates price | `dip_buy` read |
| P6 | Claude, when asked | Housekeeping: backup pruning, operator item 16. Items 7 and 11 DONE (2026-10-20, 2026-10-18) | nothing |

**P0 — the kill rule. DONE 2026-10-13.** Registered as
[`programme_gate`](pre-registrations/f4_deployment/programme_gate.md),
accepted by default before any P1 result existed. It reads `WAIT` today
([entry](archive/24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-13--programme_gate-registered-before-any-p1-result)).

- If the picks do not beat the mechanical spread in P1, and `dip_buy` grades
  `NULL` or `CONTRARY`, retire the flow-selection layer.
- Retiring it means trading a mechanical dip rule at $500, or stopping.
- If either read is positive, keep the pipeline and keep both forward grades
  running.
- P1 alone cannot retire anything: the gate waits for `dip_buy`. The backstop
  is 2027-10-13.

**Gate read, 2026-10-15: still `WAIT`, "P1 negative, `dip_buy` open".**
On the corrected P1 run, `PG-M` reads `CONTRARY` because `ARM M1` still
meets the `CONTRARY` condition. `PG-D` is `STILL-OPEN`, so row 4 of the gate
applies. Nothing retires until `dip_buy` grades, or until the 2027-10-13
backstop ([entry](archive/24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-15--mechanical_benchmark-p1-corrected-the-contrary-survives-the-spot-fix-and-the-tier-port)). The first read, on 2026-10-14, gave the same answer
([entry](archive/24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-14--mechanical_benchmark-the-mechanical-spread-beats-the-picks-on-their-own-tickers)).

**P1 — `mechanical_benchmark`, same-ticker arms. DONE 2026-10-14, corrected
2026-10-15.** The same-ticker path was ruled in `mechanical_benchmark.md` on
2026-10-13, before the run. The v4 fetch ran in about 64 batches over
2026-10-13/14, and the first run prints `SAME-TICKER READ — ARM U NOT BUILT`
([entry](archive/24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-14--mechanical_benchmark-the-mechanical-spread-beats-the-picks-on-their-own-tickers)).
The run of record is now the 2026-10-15 correction, after the spot fix and
P3. It prints the same verdict, and `ARM M1` still meets `CONTRARY`
([entry](archive/24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-15--mechanical_benchmark-p1-corrected-the-contrary-survives-the-spot-fix-and-the-tier-port)).

- `ARM M1` meets the `CONTRARY` condition: the ATM/+5% call spread on the same
  ticker and expiry beat the picks, gross of costs. `ARM M2` clears neither
  C1 nor `CONTRARY`.
- **The registration requires the `CONTRARY` to reach the operator before any
  further study runs.** P2 and P5 wait on that.
- The same-ticker arms test strike, expiry and timing on the book's own
  tickers. They do not test ticker choice. Only ARM U does.
- Not fetched: the v3 legs, `ARM M2L`'s legs and `ARM U`. Item 15 holds the
  commands.

**P2 — the ticker-choice read. DONE 2026-10-15.** The operator chose the
SPY-only benchmark, registered post hoc as
[`spy_benchmark`](pre-registrations/f1_selection/benchmark/spy_benchmark.md)
([entry](archive/24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-14--spy-only-benchmark-registered-post-hoc)).
After the v4 fetch it prints `DOES-NOT-BEAT`
([entry](archive/24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-15--spy_benchmark-the-picks-do-not-beat-a-spy-call-spread-gross)).

- Across the same dates the picks did not beat a SPY call spread, gross. The
  CI spans zero, so it is not `CONTRARY`.
- It is not a `programme_gate` input, and it does not change the gate.
- `ARM U` as registered stays unfetched. Ticker choice against a random name
  is still untested.
- The v3 SPY legs are optional and not fetched:
  `python3 scripts/collector/study_legs/f1_selection/fetch_mechanical_legs.py --arms SPY --limit N`.

**P3 — the tier port. DONE 2026-10-13.** The study book now takes its tier
from `mapping.ladder_tier()`; item 8 has the counts. P5 is the first suite
re-run on the new tiers.

**P4 — the daily loop.** Run `make analyze`, the backtest and the journal as
usual. Size by the card: Tier A on a dip date at the $1,000 stop, everything
else at $500. Run `backup_research_caches.py push` after every scrape.

**P5 — the suite re-run.** Run it once new dates past 2026-09-23 price.
`dip_buy` needs about seven more months of dates. Until then its forward
grade stays `STILL-OPEN`.

**External read, 2026-10-13.** The SOTA paper adds no evidence for this
book ([entry](archive/24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-13--external-read-sota-paper-adds-no-evidence-for-this-book)).

<a id="pick-up"></a>
### Pick up here — 2026-10-10

Seven parked drafts were accepted by default and run on 2026-10-09. The
operator no longer signs drafts: Claude accepts each on its recommended
defaults, and the operator may revisit later. A revisit after a result is a
new registration
([entry](archive/23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-10-09--parked-drafts-accepted-by-default-and-run)).

The finding that matters most: on v4, neither Tier A nor Tier B has a mean R
clearly above zero, even before costs. `cost_sensitivity` reads `VANISHES`.
No rule changes on it.

| Item | Result |
|---|---|
| `holdout_seal` | sealed from 2026-09-23; 0 of 40 dates priced |
| item 14, price floor | 20% floor is a declared secondary; verdicts unchanged |
| `index_bear_hedge` | `STILL-OPEN`; in-sample it cuts every sell-off but nets −$43,947 |
| `bear_fast_exit` | `BLEED-CUT`; loses less, still loses after cost |
| `ruin_bound` | $500 safe with the F2 refusal; $1,000 has no cell in bounds |
| `cost_sensitivity` | `VANISHES` on both tiers |
| `mechanical_benchmark` | same-ticker read 2026-10-14: `ARM M1` `CONTRARY`; ARM U not built, item 15 |
| `regime_map` | two Tier A cells replicate, both falling-market dates; forward `STILL-OPEN` |
| `direction_hit` | `NULL`; nothing at entry predicts the underlying's direction |

**To do next, in order.**

1. **DONE 2026-10-14 for the same-ticker arms — item 15.** The v4 M1 and M2
   legs were fetched and the study read; see P1 above. The random-ticker
   arm still needs about 39,000 contracts plus 1,978 tickers of history.
   Default: it is not fetched.
2. **Operator, optional: the seal start.** It is 2026-09-23, not the draft's
   2026-08-11, because earlier runs had read the earlier dates. Default: it
   stands.
3. **Operator, optional: read the `VANISHES` result** and the `ruin_bound`
   $1,000 reading. Neither changes a rule; ask questions.
4. **DONE 2026-10-12 — the four new studies read the seal date from
   `lib/era.py`.** `index_bear_hedge`, `bear_fast_exit`, `ruin_bound` and
   `mechanical_benchmark` no longer copy 2026-09-23.
5. **DONE 2026-10-10 — seven stale worktrees removed.** Every commit on
   them was already on main by patch id.
6. **Waits on dates:** the forward grades in item 12, §2.2, §2.6, the
   seal count, `dip_buy`
   ([entry](archive/24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-12--dip_buy-accepted-by-default-forward-still-open-behind-the-seal))
   `adaptive_ladder`
   ([entry](archive/24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-12--adaptive_ladder-the-walk-forward-adapter-beats-m0-once-on-a-menu-built-in-hindsight))
   and the two replicated `regime_map` cells
   ([entry](archive/24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-12--regime_map-tier-a-on-falling-market-dates-is-the-one-cell-both-eras-agree-on)).
   Run the suite once new dates price.
7. **DONE 2026-10-20 — stock bars refreshed, `direction_hit` re-run.**
   The 265 rows without a bar now have one, and the verdict is still `NULL`
   ([entry](archive/25-one-clock-book-regime-and-hedge-forecasts.md#2026-10-20--direction_hit-re-run-on-fresh-stock-bars-still-null)).
   The bar cache is not in the Drive backup; a fresh checkout refetches it
   with `fetch_underlying_ohlc.py --backfill`.
8. **DONE 2026-10-13 — the study book's tier port is retired.**
   `lib/book.py::book_tier` now calls `mapping.ladder_tier()`, the one
   encoding. The only rule that moved a row is the §1.3 credit veto: credit
   plays in a RANGE + L-VOL market now read VETO.

   | Era | Rows | B → VETO | C → VETO | Unchanged |
   |---|--:|--:|--:|--:|
   | v4 | 1,850 | 34 | 53 | 1,763 |
   | v3 | 795 | 3 | 10 | 782 |

   The movers are `bull_put_spread` rows, plus two v4 `short_put` rows.
   - **§1.4 is not in `ladder_tier()`.** Bear debits stay Tier C in the book.
     `s06_recommend.rank()` applies the hedge-only rule on top of the tier.
   - **Four v4 credits stay Tier C.** Three `iron_condor` rows and one credit
     `butterfly` sit in RANGE + L-VOL, but `mapping.SIDE` does not list those
     structures as credit. That gap is production's; no rule was changed here.
   - **Still owed.** Every study that reads `rec["tier"]` moves on the P5
     re-run. The §7 tables in `docs/deployment-rules.md` still describe the
     old port; regenerate them on that run.
   - **Three other ports remain.** `v4_bridge.ladder_tier`,
     `regime_gap_reread.ladder_tier` and `bear_position_study.ladder_tier`
     each carry their own copy. None feeds the book.
9. **DONE 2026-10-12 — `index_vrp` prints `NO-TAIL-LINK`.** Short index
   vol is closed for this book
   ([entry](archive/24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-12--index_vrp-a-short-spy-condor-shares-the-books-bad-months-not-its-bad-days)).
10. **DONE 2026-10-13 — `earnings_vol` prints `NULL` on both arms**
    ([entry](archive/24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-13--earnings_vol-neither-earnings-structure-pays-and-the-calendars-edge-is-the-spread)).
    The leg planner and fetcher is `scripts/collector/study_legs/f3_structure/fetch_earnings_legs.py`,
    with its own manifest in `backtests/sweep_cache/`.
11. **Done 2026-10-18: `scripts/collector/` regrouped** (commit 3bca8e7). Its
    18 entries now sit in `daily/` (the scheduled scrapes), `history/` (the
    price caches) and `study_legs/` (each study's legs). Every workflow and
    reference was fixed in the same commit.

**Where things stand.**

- The cached `narrow_to_fit` cells of 2026-10-01 read `NOT FEASIBLE`
  ([entry](archive/23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-10-01--entry-window-and-narrow_to_fits-cached-cells)).

- **Era and population.** `v4`, the 193-date backfilled book, all three exports
  re-pulled 2026-09-19. The results tab is 598 rows over 193 dates. The
  analysis tab is 2,781 rows over 237 dates, with one analysis run per date.
  Both are deduplicated, tab and export agree on each, and every result
  row joins its play except two kept on purpose. Counts and the date range:
  [the population](archive/28-state-of-play-headlines-and-the-2026-09-20-block.md#the-population).
- **Most of the queue waits on genuinely new dates.** `AnalysisClaude` carries
  2026-08-11 → 2026-09-18 from the daily pipeline with no backtest rows, because
  those options have not expired. §2.2 and §2.6 wait on them. The 42 dates
  queues C, D and E just added do NOT qualify — they sit inside
  `[2024-01, 2026-05]`, the same correlated window
  ([where the 2026 column bit](archive/28-state-of-play-headlines-and-the-2026-09-20-block.md#where-the-2026-column-bit)).
- **The suite reads the re-priced book again (2026-09-28).** The three
  loader rulings are built and the suite was re-run and recorded
  ([entry](archive/23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-09-28--loader-rulings-and-suite-re-run--the-book-reads-again)).
  The 2026-09-27 run it replaces was never recorded
  ([entry](archive/23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-09-27--suite-re-run--ten-studies-stop-and-the-other-22-read-a-book-the-loader-misreads)).
- **Tests green, and the suite ran 2026-09-19 on these exports.** Every
  non-retired study ran, and 18 of 31 verdicts moved
  ([entry](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-20--suite-re-run-read-in-full--18-of-31-verdicts-moved-two-touch-shipped-rules),
  [per-study rows](study-map.md#operator-reading-2026-09-20)). The previous
  full run was 2026-09-04 on the 166-date book
  ([`current.md` 2026-09-04 late](archive/19-2026-column-exit-drawdown-and-duplicate-repairs.md#2026-09-04-late--first-book-with-2026-dates-export-refreshed-suite-re-run-nothing-ships-the-year-clause-bites-campaign-b-closed)).
- **How this book was built.** `BacktestResults` lost 16 duplicate rows and
  gained 4 re-priced ones on 2026-09-06. It then lost the 12 stale rows and
  gained the daily pipeline's on 2026-09-07. It gained the 42 queue dates on
  2026-09-08, and `BacktestProxy` had its 9 rows on 2025-04-09 re-priced on
  2026-09-19. The analysis tab lost the 37 rows of a duplicated run on
  2026-09-07 and gained the same 42 dates. The population moves next only when
  the operator decides one of the re-price items below.
- **The option-history cache LOST 178 FILES between the 2026-09-05 snapshot and
  2026-09-08, and the scraper was asking Barchart for three months of history.**
  Found 2026-09-08 ([record](archive/20-hedge-programme-reorg-queues-cde-and-cache-loss.md#2026-09-08-eighth--far-call-fetch-run-twice-the-scraper-was-re-issuing-the-pages-three-month-default-range-fixed-178-lost-cache-files-restored-hedge_structure-stays-blocked-at-r2)). The captured price-history feed request
  carries the page's default `startDate=` three months back, so a re-issued request for
  an expired contract returned no rows; `lib/barchart/session.py` now pins the floor at
  2020-01-01. `scripts/backtest/shared/history.py` unlinks a shallow cache file before that
  refetch, so every empty refetch deleted a file. The 178 were restored from the snapshot;
  every file scraped since it has no copy until `backup_research_caches.py push` runs.
  The unlink is filed in [§2.11](#s2-11).
- **RESOLVED 2026-09-07 — six missing option-history files, not two, restored from the `research-caches-20260905-1111.tar.gz` Drive snapshot; `hedge_structure` then read `reconstructs: 1180 / 1180 (100.0%)` and `R2 PASS` on that export, until the 2026-09-08 retries deleted three more (above; restored again)** ([record](archive/19-2026-column-exit-drawdown-and-duplicate-repairs.md#2026-09-07-fifth--hedge-programme--criteria-consolidated-two-studies-deleted)).
- **Two hardcoded date tables are still PARTLY no-ops.**
  [`mech_regime_recut`](study-results/f1_selection/regime/mech_regime_recut.md) §(b)
  and [`regime_gap_reread`](study-results/f1_selection/regime/regime_gap_reread.md)
  §0 both list `2026-03-06`, `03-12`, `03-20`, `03-27`. Queue C added `03-20`
  with real rows and `03-12` with analysis rows only. `03-06` and `03-27` are in
  no export and were never in the neutral-date selection, so both tables stay
  half-empty however the suite is re-run.
- **Robustness review, 2026-09-07.** [`robustness-review.md`](robustness-review.md).
  Two of its items changed every number a run prints: the backtest had no cost
  model, and it could book P&L on days before the fill. Both were built
  2026-09-07 in a worktree and landed on main 2026-09-08 (`3e5c2dc`), so the
  2026-09-19 suite run read code that carries them. Only the rows written
  since carry the columns, which is why the book mixes pricing regimes. Status
  of every item: §2.11.
- **Rescaled tickers.** `backtests/underlying_ohlc_cache/rescaled_tickers.txt`
  lists 13 tickers after the 2026-09-05 rebuild, NVDA and GE newly among them.
  Every OHLC consumer withholds absolute dollars and cross-series comparisons on
  those; ratios stay valid
  ([`current.md` 2026-09-05](archive/19-2026-column-exit-drawdown-and-duplicate-repairs.md#2026-09-05-later--overviewmd-and-glossarymd-rewritten-for-a-reader-who-has-lost-the-thread-the-long-dated-blind-spot-is-scoped-debit-only)).

### Waiting on the operator

Decisions owed. None of these is a study.

1. **DONE 2026-09-06** — four missing rows re-priced, 16 `BacktestResults`
   duplicates dropped, export refreshed to 524 rows / 159 dates; the re-priced
   724-DTE TSLA row is one row inside the §2.7 long-dated blind spot, not a
   lifting of it
   ([record](archive/19-2026-column-exit-drawdown-and-duplicate-repairs.md#2026-09-06-later--the-spy-duplicate-and-15-older-duplicate-rows-are-dropped-the-export-is-524-rows-analysisclaude-keeps-both-runs)).

2. **DONE 2026-09-07** — the 12 stale rows dropped, `BacktestResults` 543 rows
   over 168 dates, every row joins its play; `COIN` and `EEM` on `2025-07-29`
   still fail to join and are KEPT on purpose (their analysis rows went missing
   from an unrelated cause); `scripts.backtest` now refuses a play its results
   tab already holds
   ([record](archive/19-2026-column-exit-drawdown-and-duplicate-repairs.md#2026-09-07-later--the-12-stale-backtest-rows-are-dropped-and-the-backtest-can-no-longer-double-a-row)).

3. **DONE 2026-09-08** — queues C, D and E are run. C added 13 dates inside
   2026. D added 24 before it, and E 5 at the moved right edge. That is 42
   dates, of which 35 priced. The results tab is 598 rows over 193 dates. The
   2026 column went from 11 to 26 dates, with five March sessions inside the
   drawdown. Seven of the 42 produced only `BacktestProxy` rows, which is the
   pricer rather than a half-run date. The suite measured them on 2026-09-19
   ([record](archive/20-hedge-programme-reorg-queues-cde-and-cache-loss.md#2026-09-08-fifth--queues-c-d-and-e-are-run-42-dates-added-and-the-2026-column-now-samples-march)).

4. **RESOLVED 2026-09-08** — `exit_drawdown` ARM P's dollars ban is SCOPED:
   account-level drawdown prints in dollars by default, `--arm-p-share` for the
   share-of-capital presentation; no graded cell changes, every ARM P cut was
   UNDERPOWERED
   ([pre-registration](pre-registrations/f2_management/exit_drawdown.md), ARM
   P's STATUS bullet).

5. **OPEN — the `NOT FEASIBLE AT $25,000` print belongs to an unregistered cap
   cell.** The tracked config carries a net cap of 2.50 × equity, raised by the
   operator on 2026-08-13. The registration's headline cell is (0.25, 1.50)
   ([entry](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-21--account_sim--the-registered-cap-cell-prints-feasible-the-run-on-record-does-not),
   [plan](account-sim-feasibility-plan.md)).

   - **What the registered cell prints.** Run on 2026-09-21 it reads
     `>>> FEASIBLE <<<`, meeting every criterion on both populations, at 20.3%
     PRIMARY. Marked to market rather than realized on close, the same cell
     reads 25.9% PRIMARY and 44.8% SECONDARY, past the bar on that basis.
   - **First decision.** Fold the cap change and the 2026-08-14 verdict
     wording into the registration as `Resolved at build` tags, and say which
     cell the tracked config should carry.
   - **Second decision.** Change capital or sizing, or accept the drawdown.
   - **Neither the 1.50 cell nor the registered arm F2 may be adopted on its
     P&L.** The registration forbids adopting a cap value that way. Both
     figures had also been seen before this run: 20.3% in the cap grid, and
     F2's 8.7% in the arms table on every run.
   - **Default if nothing is decided.** Nothing changes, and the study keeps
     printing the verdict on the tracked cell.
   - **Re-run 2026-09-29 on the 09-28 book: the 1.50 cell is NOT FEASIBLE
     too.** A1 fails, its CI crossing zero, and A3 fails at 50.4%. The cap choice no longer decides feasibility; whether F2
     should be the primary arm is a question for a new registration
     ([entry](archive/23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-09-29--operator-rulings-the-150-cell-and-the-2026-column)).
   - **Sizing throttles closed 2026-09-22.** A Turtle-ladder or ARM D-shaped
     drawdown throttle does not fix this
     ([entry](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-22--account_sim--a-turtle-drawdown-throttle-is-inert-at-25000-closed-unregistered)).
   - **`ruin_bound` ran 2026-10-09 (accepted by default).** At $500 it reads
     `SAFEST ELIGIBLE CELL: N250-F2 G-none`: the tracked net cap with the F2
     refusal, P(ruin) 0.0% and a p95 marked drawdown of 24.1%. Every F1 cell
     fails, with ruin on about one path in six. At $1,000 no cell meets the
     bounds. It is a reading; the tracked cap is unchanged
     ([entry](archive/23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-10-09--ruin_bound--refusing-the-unaffordable-pick-keeps-ruin-away-nothing-passes-at-1000),
     [registration](pre-registrations/f4_deployment/ruin_bound.md)).

6. **DONE 2026-09-24 by the whole-book re-price;** the loader now counts 0
   pre-fill exits. **DECIDED 2026-09-22 — re-price the pre-fill rows.** Stale or incorrect
   data should not sit on the sheet, so exclusion is no longer the plan: the
   fuller census widened the count from 14 to 17. Waits on item 8's
   Barchart refetch
   ([decision](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-22-evening--journal-repair-lands-cost-model-on-five-queue-items-decided),
   [census](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-20-later--stored-book--a-cache-only-re-price-moves-370-of-2234-rows)).

7. **DONE 2026-09-24 by the whole-book re-price;** IWM 2024-03-25 now reads
   200/185. **DECIDED 2026-09-22 — re-price the six wrong-strike rows.** They are `NVDA`
   2024-11-26, `IWM` 2024-03-25 and `SPY` 2025-05-09 on `BacktestResults`, and
   `FCX` 2024-08-23, `PINS` 2024-02-27 and `IWM` 2024-02-06 on `BacktestProxy`.
   Same operator ruling as item 6: re-price, do not leave them
   ([decision](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-22-evening--journal-repair-lands-cost-model-on-five-queue-items-decided),
   [entry](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-20-third--backtest-classifier--six-priced-rows-used-strikes-from-the-narrative-fixed)).

8. **DONE 2026-09-24 — the whole book is re-priced, commission-only**
   ([entry](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-24-latest--backtest-costs--commission-only-the-operator-fills-spreads-at-the-mid)).
   The text below is the plan as it stood. **OPEN, cost model now ON — the whole-book re-price.** The backtest prices
   net of $0.65 a contract plus 25% of the quoted spread from 2026-09-22
   onward (`8831f96`); every stored row stays gross until this re-price runs.
   Still blocked on a Barchart refetch: 80 `BacktestResults` rows cannot be
   priced offline, 57 with no cache file and 20 a shallow one. The `--redo`
   plan itself is written, not run
   ([decision + plan](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-22-evening--journal-repair-lands-cost-model-on-five-queue-items-decided),
   [census](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-20-later--stored-book--a-cache-only-re-price-moves-370-of-2234-rows)).

9. **DONE 2026-09-24 by the whole-book re-price.** **DECIDED 2026-09-22 — re-price the 49 `Open`-fill rows.** The entry rule
   is now side-aware ahead of the `Open` print (`0a68bdf`); the operator's
   ruling is to re-price rather than leave them, same as items 6 and 7. Waits
   on item 8
   ([decision](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-22-evening--journal-repair-lands-cost-model-on-five-queue-items-decided),
   [census](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-20-later--stored-book--a-cache-only-re-price-moves-370-of-2234-rows)).
   Resolved at build (2026-09-28), operator ruling: the `open_fill` set in
   `lib/reprice_targets.py` now means an `Open` fill that production's current
   entry rule would not make. It imports `simulate.open_print_allowed` and
   `entry_day_fill`, so it follows the junk-quote rule rather than the
   one-sided test.

10. **DECIDED 2026-09-29 — no config change.** The census concerns `be_after`,
    which is already off; `sl .50` meets B2 (Δ=+0.033) but 2026 straddles zero,
    and it is not adopted
    ([entry](archive/23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-09-29--operator-rulings-the-150-cell-and-the-2026-column)).
    The text below is the item as it stood.
    **OPEN — `bear_arm` prints `REVERT CONDITION FIRED`.** The report asks for
    a production config change on the bear-debit `be_after 0.50` stop, which
    was already reverted on 2026-08-24. The operator still deploys bear debits
    and closes them fast; that belief is now a draft study, not a config
    change: [`bear_fast_exit`](pre-registrations/f2_management/bear_fast_exit.md)
    (§2.4). Default: no config change
    ([record](study-results/f1_selection/bear/bear_arm.md)).

11. **DECIDED 2026-09-29 — §5 stands; logged as an observation.** Q2 now
    reads Δ=−5.0875, 23% retained, on a census of 12 affected dates. It is
    revisited only when that census is powered.
    The text below is the item as it stood.
    **OPEN — the shipped BEAR_HE clause reads negative.**
    `exit_switch_structure_study` Q2 prints Δ=−4.5205 with 47% retained on the
    shipped key. That is an observation rather than a registered trigger: the
    census in `exit_switch_mech_study` is underpowered at 8 affected dates of
    25. Stays open behind the same bear-debit question as item 10; the
    default is that §5 stands
    ([operator reading](study-map.md#operator-reading-2026-09-20)).

12. **DECIDED 2026-10-07 — F2 and (R, F3, $500) are graded forward.**
    [`refuse_floor_forward`](pre-registrations/f4_deployment/refuse_floor_forward.md)
    was ACCEPTED on 2026-10-07, with all ten open decisions answered as
    recommended. It grades `account_sim` F2 and `narrow_to_fit`'s
    (R, F3, $500) on every suite run, each with its own verdict line, through
    a confidence sequence valid under repeated looks. The first forward date
    is 2026-10-08. It was built in `dda11fb` and reads `STILL-OPEN` until a
    forward date prices.

13. **DONE 2026-10-09 — `index_bear_hedge` accepted by default, built and run.**
    [`index_bear_hedge`](pre-registrations/f5_hedging/index_bear_hedge.md) grades the
    SPY/QQQ/IWM bear spreads as crash insurance. OD4 was set to forward only, so the five
    in-sample sell-offs print as a description. Both forward lines read `STILL-OPEN` and stay
    there until the holdout seal lifts and a sell-off after 2026-10-09 closes. The
    description is in [`archive/23`](archive/23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-10-09--index_bear_hedge-forward-still-open-in-sample-the-insurance-cost-more-than-it-paid).
    Nothing ships.

14. **CLOSED 2026-10-09 — a 20% net floor prints as a declared secondary.**
    The registered no-floor rule stays the headline in `narrow_to_fit` and
    `refuse_floor_forward`. A narrowed debit spread whose net debit is under
    20% of its width is refused on the floored line only. On the seen book
    the floor changes no verdict; its test is the forward line. It was fixed
    before any forward date had a row
    ([entry](archive/23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-10-09--narrow_to_fit-a-20-net-floor-changes-no-verdict)).

15. **RESOLVED 2026-10-14 for `ARM M1` and `ARM M2` on v4; the rest stays
    OPEN.** The v4 same-ticker legs were fetched, and the run of record prints
    `SAME-TICKER READ — ARM U NOT BUILT`, with `ARM M1` meeting `CONTRARY`
    ([entry](archive/24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-14--mechanical_benchmark-the-mechanical-spread-beats-the-picks-on-their-own-tickers)).
    The registration requires that `CONTRARY` to reach the operator before any
    further study runs. Built 2026-10-09
    ([entry](archive/23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-10-09--mechanical_benchmark--not-built-yet-awaiting-a-scrape-nothing-ships)).
    Corrected 2026-10-15; P1 now cites that run
    ([entry](archive/24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-15--mechanical_benchmark-p1-corrected-the-contrary-survives-the-spot-fix-and-the-tier-port)). Still unfetched, with sizes from its fetch plan:

    | Step | Volume | Command |
    |---|---|---|
    | v3 same-ticker legs (M1, M2) | `M1:v3=130`, `M2:v3=322` | `python3 scripts/collector/study_legs/f1_selection/fetch_mechanical_legs.py --arms M1,M2 --limit N` |
    | `ARM M2L` legs, a declared secondary | `M2L:current=163`, `M2L:v3=70` | `python3 scripts/collector/study_legs/f1_selection/fetch_mechanical_legs.py --arms M2L --limit N` |
    | Universe stock bars for ARM U | 1961 tickers | `python3 scripts/collector/history/fetch_underlying_ohlc.py --tickers $(python3 scripts/collector/study_legs/f1_selection/fetch_mechanical_legs.py --list-underlying)` |
    | ARM U legs, v4 and v3 | `U:current=31909`, `U:v3=7139`, more after the bars land | `python3 scripts/collector/study_legs/f1_selection/fetch_mechanical_legs.py --arms U --limit N` |
    | Missing universe files | 2 dates | `python3 -m scripts.analysis_pipeline --skip-llm --date <D>` |

    Push the cache after each batch (`backup_research_caches.py push`) and
    re-run the study. A fetch can expose a nearer strike, so expect more than
    one round. For P2 the operator chose the SPY-only benchmark, not the
    ARM U scrape ([P2](#plan-20261013)).

16. **DONE 2026-10-17 — the cache backup now prunes.** `push` trashes
    every snapshot beyond the newest three after a successful upload
    (`--keep N`, `--no-prune`); `prune` runs the same step on its own.
    Trash, not delete, so a mistake is recoverable for about 30 days. The
    first prune trashed the three 2026-10-14 per-batch snapshots and freed
    1.6GB. Filed 2026-10-15, when those pushes filled the operator's Drive.
17. **DECIDED 2026-10-15 — the spot stays calls-only; not adopted.**
    `mechanical_benchmark`'s spot is the median `Price~` of cached calls.
    Adding puts would cut `ARM M1`'s `no_spot_at_signal` drops from 8 to 6
    on v4. Default: calls only, as in the run of record. Adopting puts would
    change which pairs exist after outcomes have printed, so it would need
    its own build ruling and a re-run.

18. **REGISTERED 2026-11-27 as
    [`vol_expansion_long_vol`](pre-registrations/f3_structure/vol_expansion_long_vol.md),
    accepted on the defaults below. RUN 2026-11-27 on in-sample onsets
    2022-03-01 to 2026-09-22: `ARM S` `NULL`, `ARM BC` `NULL`, `ARM BP`
    `CONTRARY` as registered (`meanR -0.043 CI95 [-0.072, -0.015]`; `NULL` when two
    off-clock exit marks are kept inside the closing quote, post-run review), PBO 0.572. Forward is
    `STILL-OPEN` with no onset yet. Nothing ships
    ([entry](archive/27-trend-overlay-state-map-and-the-mechanical-rules.md#2026-11-27--four-mechanical-rules-off-the-picks-none-ships)).**
    The text below is the 2026-11-06 proposal, kept as written. The question is
    whether long straddles and ratio backspreads earn a net return after an
    expanding-vol label that calm weeks do not. Evidence and literature:
    [`archive/26`](archive/26-profit-factor-review-and-the-tail-studies.md#2026-11-06--long-straddles-and-backspreads-after-a-vol-expansion-untested-one-spy-study-proposed).
    Default if accepted: draft the registration, then queue the build.

    Design in compact form:

    | Item | Proposal |
    |---|---|
    | Underlying, window | SPY; in-sample 2022-03-01 to 2026-09-22, forward from registration |
    | Trigger | `E-VOL` onset at D's close, 5-session re-arm |
    | Fill | every leg at the D+1 closing mid |
    | Expiry | monthly nearest 30 DTE, at least 21 DTE at fill |
    | Arms | S straddle; BC short 1 ATM call, long 2 calls at spot × 1.05; BP short 1 ATM put, long 2 puts at spot × 0.95 |
    | Exit | fixed D+6 close, no target or stop; 10 sessions printed |
    | Controls | calm-week ARM C; implied-move ratio; ATM IV change, MFE and MAE per trade |
    | Gates C0, C1 | C0 power: 20 trades per arm, 60 calm weeks. C1 sign: Holm over arms, and the difference from ARM C |
    | Gates C2-C4 | C2 leave-one-out. C3 sign survives cutting `vol_sleeve`'s windows 2025-03-01 to 04-30 and 2026-02-01 to 04-30. C4 PBO by CSCV over 12 cells, 0.5 or more bars promotion |

    Build traps found while drafting:

    - **The CREDIT exit profile.** `_exit_basis` returns `"CREDIT"` when
      `entry_net < 0` (`scripts/backtest/simulate.py:784-785`). Such a row takes
      `CREDIT_PROD`: a 65% target, no stop, no time exit
      (`scripts/backtest_study/lib/book.py:187-188`). The call 1x2 can open as
      a credit or a debit, so one arm could split across two profiles. The
      study needs its own fixed exit, as `earnings_vol.run_trade` has, and
      must not use the harness exit scan.
    - **A side asymmetry.** `_defined_risk_bounds` returns `None` for the call
      ratio and a bound for the put ratio, because it tests net call quantity
      only (`scripts/backtest/helpers.py:53-54`). `entry_outside_bounds` can
      therefore refuse ARM BP rows and never ARM BC rows. Print refusals by
      arm and take no capital-at-risk figure from the helper.

    Coverage and power:

    - A read-only census of the option cache found 29 onsets with a 5-session
      re-arm. Straddle legs were quoted at entry and exit for 29, and each 1x2
      for 28. It is an upper bound: it took the nearest cached strike with a
      positive bid and applied no strike tolerance, junk-quote rule or 21-DTE
      floor. The calm grid was not censused.
    - Power is thin. Assuming a five-session R standard deviation of 0.25
      (unmeasured), 29 trades give a CI half-width near 0.09 R. A `NULL`
      means no large effect. About six onsets a year make the forward grade slow.

    Open decisions, each with its default:

    | Decision | Default | If changed |
    |---|---|---|
    | Reopen the closed straddle line (`hedge_structure.md:33`, `archive/12:323-327`)? | Yes, as a new question: the closure concerned flow dates | Declining cancels ARM S |
    | Hold length | 5 sessions, 10 printed; no source supports either | Changes the graded result |
    | Does the operator trade within the session? | Next-close entry only; end-of-day data | Intraday practice stays ungraded |
    | Sizing above the $1,000 stop | R at one unit, which risks roughly $3,500 on SPY (unverified arithmetic) | A printed stop cell shows the effect; a narrower width is a new cell |

    Queue position: behind the running ARM U fetch, `after_armu_queue.sh`,
    `mechanical_baseline`, `selloff_put_diagonal` and the daily loop. Any leg
    fetch refuses while another cache writer runs
    (`research/next-steps.md:1419`). Drafting needs no cache access.

    Unchecked, unrelated to the study: whether the journal's `ratio` label for
    unequal leg quantities, named at `research/robustness-review.md:80`, was
    ever added. The reconcile code counts contracts by gcd
    (`scripts/journal/s02_reconcile.py:469-475`), which is a different fix. A
    live 1x2 would otherwise read as a 1-lot vertical.

19. **DECIDED 2026-11-21 — the `state_map` `TURN-ON` table is vacuous; the post-hoc table was
    added at the operator's go-ahead.** The registered table still reads `followed 0.000`,
    and it is left as printed. Below it the report now prints a labelled post-hoc table over
    all sessions, split by before the peak and peak-to-trigger. Evidence:
    [`archive/27`](archive/27-trend-overlay-state-map-and-the-mechanical-rules.md#2026-11-21--state_map-no-market-state-warned-before-a-top)
    (addendum). Nothing is left to decide.

20. **OPEN 2026-11-28 — three operator calls owed after the shares-only rules; the rerun is done.**
    Evidence:
    [`archive/27`](archive/27-trend-overlay-state-map-and-the-mechanical-rules.md#2026-11-28--two-more-shares-only-rules-volatility-scaling-is-null-dips-pay-a-risk-premium).
    Defaults are the status quo in each case.

    | Call | Default | If changed |
    |---|---|---|
    | File the `spy_dip_forward` line in `deployment-evidence.md` as risk premium, not timing | Not filed; the file is untouched | Filing carries the registration's own rule into the evidence file |
    | Keep or withdraw the [§4](../docs/deployment-rules.md#s4) gap-up prohibition; `hedge_timing` H3-GAP now reads `NULL`, the card cites the September `CONTRARY` | Keep; the card is untouched | Withdrawing edits the operator card |
    | Rule on the DBC 2024-12-23 distribution in `multi_asset_trend` (gate GB passed it on a feed-implied jump; see the 2026-11-27 entry). The review confirms the distribution is real and worth 0.003 Sharpe at most; dropping DBC would make the study `UNDERPOWERED` | Ruling stands as built | Leaving the study `REFUSED` is the stricter choice |

    The rerun ran on 2026-12-10: `calendar_drift` prints `NULL` on both arms
    ([entry](archive/29-calendar-drift.md#2026-12-10--calendar_drift-neither-calendar-window-still-pays-on-spy)).
    Later forward runs use `python3 -m scripts.backtest_study run calendar_drift --refresh`.
    The runner passes `--` through, so the flag goes without it.

<a id="drawdown-power-check"></a>
21. **DONE 2026-11-28 — the power of the drawdown-difference bootstrap in `trend_overlay` and
    `multi_asset_trend`.** There is no p floor, but the test is weak, and a static mix that holds
    less passes it in all four windows. Passing it therefore does not show timing skill. Both
    printed verdicts stand. Evidence:
    [`archive/27`](archive/27-trend-overlay-state-map-and-the-mechanical-rules.md#drawdown-tests-on-the-two-trend-studies-holding-less-passes-them).

<a id="exit-mark-clock"></a>
22. **OPEN 2026-11-28 — the exit mark can rest on a `Latest` outside the closing quote.** The shared
    rule in `scripts/backtest/simulate.py` (`junk_day_mark`) marks a junk-wide leg at that day's
    `Latest` when it traded, even outside the closing bid and ask. The exit fill is the same daily
    mark the stop and target rules scan. A post-hoc census (unregistered) found 7.5% of closed
    Results rows and 7.1% of Proxy tweak rows exit on such a leg, and the tier means move by 0.002
    R or less. About 3% of rows would change exit day or reason. It is immaterial for headline
    means and material for single-row reads.

    The cap changes one live token (`selection_order` O3,
    via one NVDA stop), and leaves `emission_timing` ARM L and the `regime_map` tallies in place. So
    the ruling matters for candidates resting on thin margins, not for the tier means. `ruin_bound`
    was checked too: the cell `N250-F2` holds, and its guard label is a tie-break.

    The operator rules among four options. Any change needs a re-price (`--redo`) of the v4 book and
    a suite re-run. Figures are tier-mean R change (Results / Proxy), from a post-hoc, unregistered
    what-if; see
    [the side-by-side](archive/27-trend-overlay-state-map-and-the-mechanical-rules.md#the-exit-mark-options-side-by-side-no-option-is-free-and-none-clearly-gives-a-better-mark).

    - **K, keep the rule.** Fixes nothing and costs nothing. 45 and 73 dollar stops stay print-triggered.
    - **C, cap exit and path marks to the closing quote.** Fixes the print-triggered stops (33 and 65 left) and
      lets the NVDA row run, which removes `selection_order` O3. Tier mean moves +0.0006 / +0.0021.
      The change reaches `junk_day_mark` and its callers.
    - **R10, relative-width junk test at 10%.** Cuts print-triggered stops to 13 and 30 and leaves the NVDA row
      stopped. It changes the exit of 74 and 89 rows. The tier mean moves
      +0.0069 / +0.0080. It also changes entry fills. `_is_junk_quote` is imported by about ten research modules. The rescued
      closing mid is not clearly a better mark than the `Latest` it replaces.
    - **R10+C, both.** Changes the exit of 79 and 94 rows and lets the NVDA row run. The tier mean moves +0.0054 / +0.0110. It carries both costs.

    Evidence:
    [`archive/27`](archive/27-trend-overlay-state-map-and-the-mechanical-rules.md#exit-marks-on-a-print-outside-the-closing-quote-common-mean-unmoved).
    The test
    `test_known_limitation_exit_marks_a_junk_wide_quote_at_latest_outside_bid_ask` pins today's behaviour.
    Also: the study await gates should check that a cached file reaches the fill and exit dates.

<a id="drawdown-vs-static-mix"></a>
23. **OPEN 2026-11-28 — grade a drawdown-difference test against a static mix at the rule's own
    average exposure.** The fully invested benchmark is the wrong bar, because any smaller
    position cuts the drawdown. `vol_managed_spy` did this with `MIX`. It applies to every future
    overlay study. Also, the `multi_asset_trend` options arm needs a DTE band before it is cited.
    Evidence:
    [`archive/27`](archive/27-trend-overlay-state-map-and-the-mechanical-rules.md#drawdown-tests-on-the-two-trend-studies-holding-less-passes-them).

<a id="spy-put-write-cache"></a>
24. **OPEN 2026-11-28 — complete the `spy_put_write` sample, and record the cache state a study ran
    on.** (a) Fetching the legs for the 2026-11-20 and 2026-10-16 cycles and the two unpriced
    winning weeks (2024-08-05, 2026-03-30) would complete the registered sample. It needs a
    `Resolved at build` note. The expected effect is a cycle-mean near zero and an unchanged
    verdict. (b) A cache top-up changes which strike a nearest-listed-strike rule picks. Any
    study on the SPY option cache should record the cache state it ran on, as a file count or
    manifest hash in the report header. This is a tooling item. Evidence:
    [`archive/27`](archive/27-trend-overlay-state-map-and-the-mechanical-rules.md#spy_put_write-a-beta-trade-with-nothing-left-over).

    (c) Added 2026-12-10: the runner counts its inputs before a study's own `--refresh`. The
    `calendar_drift` record shows the SPY file's row count from before the fetch. The report
    body is right. The runner should count again after the study returns.

<a id="tier-contrast-forward"></a>
25. **REGISTERED 2026-11-28 as
    [`tier_contrast_forward`](pre-registrations/f4_deployment/tier_contrast_forward.md); built
    the same day, `STILL-OPEN`. Both owed parts were built on 2026-12-10.** The v4 tier gate had no graded A/B-versus-C contrast. `v4_bridge`
    prints `LADDER UNVALIDATED`, and `regime_map` tests cells against zero. The tier means are
    now printed, so an in-sample contrast would be graded after a look. No existing forward read
    covers it. The new read is forward-only, on rows dated from 2026-11-28. It fires once, when
    each arm holds 377 closed positions on 120 signal dates. That is expected near September
    2027. Evidence:
    [`archive/27`](archive/27-trend-overlay-state-map-and-the-mechanical-rules.md#regime_map-against-uninformative-labels-the-cells-show-the-tier-not-the-regime).

    - **The capped line (2026-12-10).** On the firing run each graded row is replayed from the
      cache with junk-day last trades moved inside the closing quote. It prints beside the
      uncapped contrast on the same rows, and it is never graded.
    - **Pipeline stop (2026-12-10).** Emission has stopped when a fresh v4 export holds no
      signal date in the last 45 days. The `--pipeline-stopped` flag now only records a reason.
    - **Review.** An independent code review found three faults in the first build, all fixed
      before commit. The rulings are in the registration under
      [Resolved at build](pre-registrations/f4_deployment/tier_contrast_forward.md#resolved-at-build-2026-12-10).
    - **Second look, 2026-12-10.** The run printed counts only and `STILL-OPEN`: 45 forward
      rows, and one closed position in the complete prefix.
    - **Not fixed.** `main()` never passes `era_ok`, so gate G1 always passes. The module
      still refuses any other era at start. Worth one line at the next touch.

<a id="forward-reads-table"></a>
26. **DONE 2026-12-10 — the open forward reads are listed in one table; 14 rows need a ruling.**
    [The table](pre-registrations/README.md#open-forward-reads) holds 37 open reads. Each row
    gives the window start, fire condition, sunset, looks spent, and whether the sell-off that
    began in October 2026 counts. It was built from the registration text alone, and nine rows
    were checked against their source lines. No census was run.

    - **What it shows about this sell-off.** `index_bear_hedge`, `state_map` and `operator_read`
      exclude it by their start dates. Nine rows depend on a census. The book-based reads count it.
    - **Rulings owed.** The list under the table names 14 rows whose registration is silent or
      contradicts itself. The two that matter first are `mechanical_baseline` and
      `spy_put_write`: each has a clause saying a null verdict never earned its forward read.
    - **Upkeep.** Add a row when a registration with a forward read is accepted. Edit the row
      when a read fires, lapses, or a look is spent.

<a id="selloff-risk-budget"></a>
27. **DROPPED AT THE POWER SCREEN 2026-12-24 — `selloff_risk_budget` is not registered.** It
    asked how many fixed-stop long positions stop out together when volatility spikes. A
    planted-effect screen on synthetic returns could not see an effect of the published size.
    It was step S6, and step W3 of the [2026-12-24 plan](#plan-20261224). The text below the
    screen is the 2026-12-10 candidate, kept as written.

    - **The screen (2026-12-24, one run, not independently rebuilt).** It planted a pairwise
      correlation rising from 0.578 in calm states to 0.767 in high-volatility states. That size
      is a one-factor conversion of Ang and Chen (2002). The test detected it in 18% of
      calibration-fold runs and 11% of test-fold runs. It read no stop count on real prices.
    - **Why it is weak.** High volatility means VIX at or above 20.75, the top-tercile cut on
      2000 to 2019. Episodes merge across gaps of 21 sessions. The calibration fold holds 25
      of them. The test fold, 2020 to 2025, holds 11. A 95th percentile rests on about four
      windows.
    - **The papers, verified.** Longin and Solnik (2001) report an average exceedance correlation
      of 0.505 in the lower tail and 0.124 in the upper. They tie it to the market trend, not to
      volatility, so "when volatility spikes" was the wrong frame. Ang and Chen (2002) report a
      downside correlation near 87.6%, against 76% under a normal distribution.
    - **What arithmetic already gives.** `ruin_bound` allows a 95th-percentile drawdown of 30%.
      On $13,000 that is $3,900. If every open position stops at the published mean stop loss of
      $1,160, three positions fit. At a $500 maximum loss, seven fit. No measurement is needed
      for either figure, and none could raise them.
    - **Ruled 2026-12-24: adopted.** The card holds at most three open positions while the
      stop is $1,000 ([rule](../docs/deployment-rules.md#position-cap)). It counts open tickers
      and moves a pick with no free slot to the Reserve list. A second ruling the same day
      holds back any pick on a ticker that is already open. `ruin_bound` already printed
      `NO CELL MEETS THE BOUNDS` at that stop, so the cap is necessary there and not sufficient.
    - **Do not propose it again** without a new power argument. A test of nine of nine sectors
      stopping together reached 78% power in the same screen, but only with the calm-state
      correlation assumed known.

    - **Anchor.** Published work finds equity correlations rise in falling markets (Longin and
      Solnik 2001; Ang and Chen 2002). Verify both citations and their effect sizes before the
      draft.
    - **Nearest studies.** `concurrency_correlation` and `ruin_bound` both read the 2024 to 2026
      book. This one would read about 25 years of shares data, split by volatility state.
    - **Power.** A rough screen says the test can see an effect of the published size. The
      draft must confirm that with a planted effect before any outcome.
    - **Data.** Sector, index and VIX histories are cached. Single names need a fetch.
    - **Dropped at the power screen.** The variance risk premium as a SPY predictor, staged
      re-entry against a lump sum, and a stop-loss rule on SPY. Do not propose them again
      without a new power argument.

<a id="close-state-forecast-family"></a>
28. **OPEN 2026-12-10 — proposed: close the market-state forecast family to new
    registrations.** Ten studies asked whether a market state forecasts SPY or times an entry,
    and none printed a positive verdict. They are `market_read`, `baseline_read`, `state_map`,
    `regime_confirm`, `tail_breach`, `tail_breach_intraday`, `tail_rebound`,
    `tail_rebound_etf`, `ticker_regime_move` and `signal_call_calendar`. Their forward reads
    keep accruing, and no decision waits on them. Recommended: adopt. The `daily_vol_structure`
    forward fetch stays: its LIVE read grades rows after the holdout once their legs are
    fetched, so stopping the fetch would freeze that read at `UNDERPOWERED`.

<a id="focus-structures"></a>
29. **RUN 2026-12-23 — [`focus_structures`](pre-registrations/f3_structure/focus_structures.md)
    is `NULL` or `UNDERPOWERED` on all six arms.** The record is in
    [`current.md`](current.md). What is left:
    - **The forward read,** once, on the first 52 signal weeks from 2026-12-28. It needs a leg
      fetch and a share-price refresh first.
    - **ANT** joins the forward print from its 60th session. It is never pooled with the five.
    - **The daily market briefing page** for the focus names is built (2026-12-23): `make briefing`.
      It is context only and grades nothing.

<a id="suite-20261226"></a>
30. **OPEN 2026-12-26 — the suite re-run leaves three rulings and four defects.** The record
    is in
    [`current.md`](current.md#2026-12-26--suite-re-run-on-the-exports-to-2026-12-24-one-forward-read-fires-and-does-not-confirm).
    Nothing ships and the card is unchanged.
    - **Staged dip-date size.** `regime_map`'s forward read on Tier A, falling-market dates,
      printed `NOT-CONFIRMED`. The card still stages dip-date size (ruling of 2026-11-26).
      Current default: leave it. Recommended: the operator decides whether it stays.
    - **`ticker_pattern` step 3.** A later look printed `TICKER-EFFECT` with no name flagged.
      The read of record is the 2026-10-26 `NULL`, which closed step 3. Current default: the
      "to be tested" line is not filed. Recommended: keep it closed, since this is a repeat
      look on the same hypothesis.
    - **The GN3 scope** in [§2.40](#s2-40). Until it is ruled, `narrow_to_fit` exits non-zero.
    - **The four defects** are [§2.37](#s2-37) to [§2.40](#s2-40). Each fix changes stored rows
      or a registered gate.
    - **Leg fetches not run:** `mechanical_benchmark`, `spy_benchmark`, the rest of
      `mechanical_baseline`, and the lagging AMZN and AMD legs in [§2.39](#s2-39).

<a id="s0c"></a>
## 0c. Study suite — historical, resolved 2026-08-14

The 2026-08-14 six-failure diagnosis. Nothing here is a live task. Code and
tests still cite it as "§0c(A)", "§0c(B)", "§0c(C)", so the labels stay and
point at the record:

- **(A) The `DEBIT_PROD` exact-replay gate** — fixed by classifying rows
  exact / near / superseded / HARD instead of asserting bit-exact replay. The
  diagnosis, the measured 12 superseded rows and why they are kept:
  [archive/15 §study-suite triage FIXED](archive/15-era-scoping-suite-repair-and-selection-order.md#2026-08-14--study-suite-triage-fixed-the-exact-replay-gate-now-classifies-instead-of-asserting-bear_position_studys-r-is-re-replayed-and-the-exit_basis-column-turns-out-to-be-unusable).
  Pinned by `tests/test_exit_replay_gate.py`.
- **(B) `combined_exit_study` and `underlying_exit_study`** — retired
  2026-08-14, deleted 2026-09-05; inputs unrecoverable. The record is
  [`study-map.md` §management](study-map.md#management), the trail
  [archive/02](archive/02-credit-debit-split-attempts-8-12.md). Do not
  resurrect them against surviving files.
- **(C) `v4_bridge` exit 3** is a designed refusal, not a defect. How the
  runner learned the word:
  [archive/15 §`run --all` is GREEN](archive/15-era-scoping-suite-repair-and-selection-order.md#2026-08-14--run---all-is-green-two-dead-studies-retired-and-designed-refusal-is-now-a-status-the-runner-understands-rather-than-a-failure).
- **`exit_basis`** is readable on `v4`, unreadable on `v3`, and never the way
  to ask whether a row replays. Rule and evidence: §3 below and
  [archive/18 §`exit_basis` re-measured](archive/18-hedge-programme-exit-basis-and-text-loop.md#2026-09-02--exit_basis-re-measured-the-ban-was-right-for-v3-and-wrong-for-v4-the-proxy-half-never-wrote-at-all).

<a id="s1"></a>
## 1. Closed since the last handoff

One line each. Do not re-open; follow the link for the detail.

| Closed | Date | Outcome | Record |
|---|---|---|---|
| `AnalysisClaude` doubled dates | 2026-09-07 | 37 rows of the earlier run deleted on 3 dates; the pipeline now REFUSES a date it has analysed. One decision left behind, §0 | [`current.md`](archive/19-2026-column-exit-drawdown-and-duplicate-repairs.md#2026-09-07--the-three-doubled-analysis-dates-are-repaired-the-pipeline-now-refuses-a-date-it-has-analysed) |
| Neutral-date campaign, queue b | 2026-09-04 | COMPLETE; exports refreshed to 166 dates; suite re-run; nothing ships | [`current.md`](archive/19-2026-column-exit-drawdown-and-duplicate-repairs.md#2026-09-04-late--first-book-with-2026-dates-export-refreshed-suite-re-run-nothing-ships-the-year-clause-bites-campaign-b-closed) |
| `concurrency_correlation` | 2026-09-04 | NOISE on both eras; `RESTATEMENT` on 2026-09-19, still nothing queued | §2.0 |
| `hedge_concentration` | 2026-09-04 | PRECONDITION-NULL, graded | §2.1 |
| `trigger_entry` | 2026-09-04 | LATE-ENTRY on v4 and v3 | [record](study-results/f1_selection/signal/trigger_entry.md) |
| Text thread as an edge search | 2026-09-04 | `text_features` NULL, `exit_from_text` E1 CONTRARY, `prompt_eval` variance floor set. §2.9 survives as a stability item only | [archive/18](archive/18-hedge-programme-exit-basis-and-text-loop.md#2026-09-02--the-text--backtest-loop-built-and-first-run-text-is-the-last-untested-column-family-and-it-nulls-the-models-own-stop-is-contrary-on-bull-calls), [`current.md`](archive/19-2026-column-exit-drawdown-and-duplicate-repairs.md#2026-09-04--hedge_concentration-graded-and-21-closed-concurrency_correlation-built-and-first-run-noise) |
| `exit_drawdown` | 2026-09-05 | UNDERPOWERED on PRIMARY; the two powered `all` cells NULL | [record](study-results/f2_management/exit_drawdown.md), [`current.md`](archive/19-2026-column-exit-drawdown-and-duplicate-repairs.md#2026-09-05--exit_drawdown-new-f2-walk-forward-exit-hypotheses-on-account-level-drawdown--underpowered-on-primary-the-two-powered-all-cells-are-null) |
| `hedge_portfolio` | 2026-08-31 | UNDERPOWERED, and ARM M MEASUREMENT-ONLY; population `all` ratified | [record](study-results/f5_hedging/hedge_portfolio.md), [pre-registration](pre-registrations/f5_hedging/hedge_portfolio.md) |
| `hedge_timing` | 2026-08-28 | GAP-UP CONTRARY; §4 prohibition ACCEPTED 2026-09-06. The hedge stays; its trigger is §2.10 | [`deployment-evidence.md`](deployment-evidence.md#hedge-timing-triggers-2026-08-28--one-prohibition-accepted-2026-09-06-one-closed-question-one-untestable-habit) |
| `hedge_sizing` | 2026-08-24 | pick line PULLED; far-OTM prohibition retained; sleeve is operator policy | [archive/17](archive/17-v4-refresh-bear-deploy-and-vocabulary.md#2026-08-24-late--bear_deploy-registered-and-graded-pick-line-pulled-sleeve-relabelled-operator-policy-far-otm-prohibition-retained) |
| `selection_order` | 2026-08-14 | UNDERPOWERED at G0; do not re-run on these dates | [archive/15](archive/15-era-scoping-suite-repair-and-selection-order.md#2026-08-14--selection_order-run-power-stopped-at-g0-every-re-ordering-moves-714-of-the-book-so-no-arm-reaches-the-pre-registered-floor--nothing-read-nothing-refuted) |
| `volume_signal` | 2026-08-13 | NULL; the volume column is closed | [archive/14](archive/14-volume-signal-demotion-and-audit.md#2026-08-13--volume_signal-run-null--the-volume-column-is-closed) |

<a id="s2"></a>
## 2. Open queue

The numbers are stable labels, not a ranking. Pick-up order is roughly §2.14,
§2.2, §2.5, §2.10, §2.9, then the parked items as dates arrive.

<a id="s2-0"></a>
### 2.0 `concurrency_correlation` — CLOSED, nothing ships

CLOSED and still closed. The 2026-09-19 run prints `RESTATEMENT`: K 5 /
same-direction-and-sector clears X2 and X3, then loses the gain under the X7
delta control, so it restates `portfolio_delta`'s ARM B and ARM D rather than
adding anything. No arm clears the whole conjunction and nothing is queued.

One thing did change. X4, the era-stability criterion, prints `PENDING` by
construction on a single-era run, so the 2026-09-04 hand settlement of it is
withdrawn. Nothing rested on it: every arm was already capped below adoption
([record](study-results/f4_deployment/concurrency_correlation.md),
[entry](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-20--suite-re-run-read-in-full--18-of-31-verdicts-moved-two-touch-shipped-rules),
[arm labels](arm-index.md#concurrency_correlation)).

<a id="s2-1"></a>
### 2.1 The max-drawdown hedge question — CLOSED 2026-09-04

CLOSED 2026-09-04. `hedge_concentration` Stage 1 is PRECONDITION-NULL on a
powered read, graded clean under the two-analyst protocol; Stage 2 never ran.
Do not re-open, and do not register a fourth trigger study over these dates and
columns: every mechanical rule for WHEN to hedge is tested and none survives,
WHETHER the sleeve pays has never been powered, and the operator's hedge-open
request is §2.10
([closure](deployment-evidence.md#the-queued-max-drawdown-question-is-closed-for-concentration-gated-hedging-2026-09-04-hedge_concentration-stage-1),
[the distinction it rests on](deployment-evidence.md#the-hedge-trigger-is-dead-the-hedge-instrument-is-unmeasured-closing-note-2026-09-04),
[DELETED row in `study-map.md`](study-map.md#hedging); the record was deleted
2026-09-08 and is held in git at `44bbfb2`). The deferred ARM C prose control is
parked in §2.7.

<a id="s2-2"></a>
### 2.2 v4 composition bridge — OPEN, waits on new dates

`v4_bridge` prints `VERDICT: LADDER UNVALIDATED ON v4`, and on the 2026-09-19
book four of the five pre-registered composition tests shift. The exception is
credit share, which is within noise; structure mix, plays per day, bear share
and ladder tier mix all move
([record](study-results/f1_selection/benchmark/v4_bridge.md)). Per the
[pre-registration](pre-registrations/f1_selection/benchmark/v4_bridge.md): keep deploying
under the v3-derived rules and do not re-derive the ladder on v4 rows yet.

- **Unblocks when** the live 2026-08/09 dates price, or later ones. Backfill
  dates do not count (§0), with one exception the operator ruled on 2026-09-22:
  a backfilled date outside `[2024-01, 2026-05]` counts as v4 evidence, because
  no shipped rule was fitted on it. June and July 2026 are the first such dates
  ([entry](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-23--junejuly-2026-backfill--24-dates-analysed-on-v4-11-priced-the-rest-pending)).
  The model-recall caveat is resolved for them: the engine's default model is
  `claude-opus-5`, whose knowledge cutoff is May 2026, so a June or July 2026
  session sits after it and the analysis cannot be recall of that day's tape.
  The cutoff is stated by the running agent's own session context; neither this
  repo nor the `claude-api` skill documents it.
- **Seal (2026-10-09).** The awaited live dates 2026-08-11 → 2026-09-22
  are unsealed, and 29 of their 30 dates have priced, so it can run now. Its
  five composition tests may also read sealed dates
  ([`holdout_seal`](pre-registrations/f4_deployment/holdout_seal.md), Option 2).
- **Do not** lower `MIN_V4_DATES`, and do not point `--v4-csv` at a v3 export.
  Its exit 3 is the designed refusal (§0c(C)).

<a id="s2-3"></a>
### 2.3 Calendar-as-hedge — BLOCKED ON NEW DATES

Nothing to run until the book has materially more dates. What the study asked,
what each gate last read, and why the fill rate rather than the date count is
the wall are in the spine,
[Q2](../scripts/backtest_study/f5_hedging/README.md#q2-what-to-hedge-with).

- **Unblocks when** the book grows: the worst-decile cell needs roughly 320
  deployed dates, twice the book
  ([walls](../scripts/backtest_study/f5_hedging/README.md#known-walls)).
- **The far leg is fetchable.** `fetch_far_legs.py` (2026-09-08) fetches the calendar's
  far call for every anchor whose near-expiry grid names K*; the study's R2 gate, not
  the cache, is what blocks the post-fetch read ([record](archive/20-hedge-programme-reorg-queues-cde-and-cache-loss.md#2026-09-08-eighth--far-call-fetch-run-twice-the-scraper-was-re-issuing-the-pages-three-month-default-range-fixed-178-lost-cache-files-restored-hedge_structure-stays-blocked-at-r2)). The 601 anchors
  with no paired grid still need `fetch_sweep_legs.py`'s near put.
- **Read H3 with this caveat:** its drawdown basis is qualified in the spine,
  [Q3](../scripts/backtest_study/f5_hedging/README.md#q3-how-much-to-hedge), and in
  [`deployment-evidence.md`](deployment-evidence.md#the-curve-d3-was-read-on-understates-drawdown-2026-08-31-hedge_portfolio-arm-m).
- Carry-forwards, post-hoc and not candidates: the RANGE+C/L-VOL calendar cell
  and the H2 clause amendment, both in the
  [record](study-results/f5_hedging/hedge_structure.md).

<a id="s2-4"></a>
### 2.4 Bear sub-0.50 give-back — the `be_after` route is closed; the pattern is not

CLOSED as a route, with nothing to run: `bear_giveback` found the give-back
lives in the underlying's path, not the option mark
([record](study-results/f2_management/bear_giveback.md)), and the shipped
breakeven stop was reverted 2026-08-24 when its rollback trigger fired
([`deployment-evidence.md`](deployment-evidence.md#the-bear-debit-peak-triggered-breakeven-stop-shipped-2026-08-11--reverted-2026-08-24)).

- **The trigger** fired 08-24, un-fired 08-27, fired again 09-04 on the 2026
  column alone, and on 2026-09-19 fires on all three of its clauses. The stop
  is already reverted, so there is nothing to do, and nothing un-reverts
  without a fresh registration. The lesson is that a 60-row floor on a
  backfilling book is not a decision procedure (§2.6).
- **No longer held:** [`bear_arm` B2](arm-index.md#bear_arm)'s exit-fix
  criteria were met by `sl .50` on 2026-09-04 and are `NOT met` on 2026-09-19,
  at Δ=+0.030 with CI [−0.003, +0.061]
  ([record](study-results/f1_selection/bear/bear_arm.md)).
- **Run 2026-10-09: a fast exit cuts the loss and still loses.**
  [`bear_fast_exit`](pre-registrations/f2_management/bear_fast_exit.md)
  prints `BLEED-CUT (C7 PENDING)` on `TS 1`, the entry-day close. No arm's
  net level clears zero on either era, so nothing ships. C7 reads once, when
  the holdout seal lifts
  ([entry](archive/23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-10-09--bear_fast_exit--a-session-1-exit-cuts-the-bear-debit-loss-and-still-loses)).

<a id="s2-5"></a>
### 2.5 Live walk-forward — the journal is collecting it; Stage 2 is not written

OPEN, waiting on live fills. v3 tuning is closed and live fills are meant to be
the evidence. The `SUBSTITUTED` match category shipped 2026-08-11
([archive/10](archive/10-post-closeout-ops-and-live-evals.md)). Still open: the
Stage 1/2 fill mapping, and the live-vs-tier eval of whether realized live P&L
orders A > B > C. Also worth tracking: the operator substituting a naked leg
where a spread was emitted, an untested instrument.

The daily journal (`make journal`) IS the Stage 1 fill mapping: every run
matches the day's Flex fills to the emitted plays, stamps a tier, and appends to
`journal/trades.csv`. On 2026-09-09 the 26 sessions from 2026-07-01 to
2026-08-13 that predate the daily loop were replayed into it, so the journal now
covers every session since analysis coverage began on 2026-07-08
([entry](archive/21-ladder-overlay-closed-the-journal-walk-forward-and-the-pricer-mirror.md#2026-09-09--journal--the-july-to-mid-august-fills-are-journalled-the-live-walk-forward-has-55-mapped-rows-over-20-signal-dates)).
Stage 2, the live-vs-tier P&L reading, is NOT written: nothing tallies the
journal by tier. Census on 2026-09-09:

| | Count | Gate |
|---|---|---|
| Mapped rows over signal dates | 55 over 20 | `operator_read` floor 25 dates |
| Mapped closes with realized P&L | 22, all tier B or C | Stage 2 gate 30 to 50 closes |
| Tier-A closes | 0 | the A > B > C question needs at least one |

**The operator-read test belongs here** — to pre-register before any code, f4,
`operator_read`. `text_features` showed the signal text carries no
machine-readable edge ([record](study-results/f1_selection/signal/text_features.md)).
The operator reads it qualitatively to decide what to trade, so its value is
realised in the PICK and only the journal can measure that.

- **Design.** Among ladder-eligible plays per date, compare TAKEN (journal
  `EXACT`, `STRUCTURE`, `CORE`, `SUBSTITUTED`) against NOT TAKEN, paired by
  date, on [R](glossary.md#r) and [PF](glossary.md#pf) with
  `protocol.pf_paired_by_date` never without mean R. The declared covariate is
  the entry-session price move, because `next_day_move` showed day-0
  confirmation is a confound
  ([record](study-results/f2_management/next_day_move.md)).
- **Floor:** at least 25 dates with 2 eligible plays and 1 taken. Census first;
  the journal may not have it yet.
- A positive result is a statement about the operator's read, not the prompt.
  Do NOT test this with a stripped-text `prompt_eval` candidate, which would
  remove exactly what the operator reads.

**REGISTERED 2026-12-10 as
[`operator_read`](pre-registrations/f4_deployment/operator_read.md), forward-only.** The design above changed in three ways, each for a
reason the census or the second reader found.

- **Every tier counts.** A counts-only census on 2026-12-10 found 7 dates with
  two Tier A or B plays and one of them taken. The operator mostly takes plays
  the ladder refuses. The floor of 25 ladder-eligible dates could not be met
  for years.
- **It is graded by a confidence sequence, not one look.** The operator sees
  the account daily, so a single-look test would be spoiled. Every run is a
  look, and the interval is read after 30 active dates.
- **Late fills and held tickers are in neither arm.** A fill after the first
  session after the signal date is LATE. A ticker already in the open book is
  HELD.

What it can see is limited. About 4.5 active dates a month are expected, so
about 108 by the sunset of 2028-12-10. That resolves an effect of 0.41 R four
times in five. The likely word for a smaller effect is `UNDERPOWERED-BY-DESIGN`,
and `NULL` cannot print in the window. Nothing ships under any outcome.

**BUILT 2026-12-10.** The module, its 43 tests and the catalog entry are in.
The first run prints `STILL-OPEN` with no observation
([record](study-results/f4_deployment/operator_read.md)).

- **Calibration.** Gate G5 kept the minimum count at 30. Its false-alarm share
  was 0.032 against a bound of 0.075.
- **Its limit.** Only 9 in-sample dates were usable, and G5 does not test
  day-to-day dependence. The registration says what covers that instead.
- **Review.** An independent code review found five faults, all fixed before
  commit. One was a lookahead: after a missed scrape, a late fill could have
  counted as taken.
- **Private state.** The re-price state is kept in
  `journal/operator_read-state.json`, which is gitignored.

**The journal is current (2026-12-10).** It had not stopped. The scheduled job
journalled every session to 2026-12-07; only the laptop copy ended 2026-11-25. A
laptop run pulled the archive and journalled 2026-12-09. The 2026-12-08 session
had no fills, so the scheduled run that failed on it lost nothing.

**Next:** nothing is owed. The study runs with the suite. Its first labelled
date needs a book row dated from 2026-12-10 and a fill from the session after.

<a id="s2-6"></a>
### 2.6 Rollback triggers — a trigger that printed nothing has not been checked

OPEN; three of the four triggers wait on new dates. The census prints on every
relevant study run. The table of triggers and floors is
[`deployment-evidence.md` §Open pre-registered rollback triggers](deployment-evidence.md#open-pre-registered-rollback-triggers);
the plan is the
[pre-registration](pre-registrations/f2_management/rollback_triggers.md).
Reading on the 2026-09-19 book:

| Trigger | Reading | What it waits on |
|---|---|---|
| bear-debit `be_after 0.50` | all three clauses fire on 242 arming rows over 134 dates; already reverted (§2.4) | an operator confirmation, item 10 in §0 |
| LVOL tef-null | `STAYS GATED` on 80 affected dates, median −0.011; one of its four clauses fails | new dates |
| BEAR_HE trail | `UNDERPOWERED`, 8 affected dates of 25 | new dates |
| credit sl-none | 0 fresh `bull_put` rows of 15; the window starts after 2026-07-13, unreachable by backfill | live dates after July 2026 |

**Seal (2026-10-09).** Every trigger reads signal dates before 2026-09-23
only, until the [`holdout_seal`](pre-registrations/f4_deployment/holdout_seal.md)
unseal read runs. Credit `sl-none` keeps 2026-07-14 → 2026-09-22. A trigger
rewritten as a forward-only grade would need its own registration and would
still wait for the unseal.

The `be_after` census has now given four answers on four runs, which is the
lesson recorded in §2.4: a 60-row floor on a backfilling book is not a
decision procedure. The LVOL cell's one failing clause is the median among
affected dates; the 08-24 `CLEARED` never survived two exports, so the
operator's hold was right.

<a id="s2-7"></a>
### 2.7 Parked or blocked long-term

Each of these is blocked on what its bullet names; none is scheduled.

- **Credit exit knobs** — unvalidated; needs a credit-heavy window. The v4
  credit book calibrates exactly and the corrected baseline is in place, but the
  fresh window starts after 2026-07-13, so no backfill can reach it. Census and
  the `sl 1x` comparator print on every credit run
  ([record](study-results/f2_management/exit_mechanism_study-credit.md)).
- **Long-dated blind spot** — `h ≥ 180` is unpriceable with real data and the
  BS proxy tier is OFF. Never read BS proxy rows as long-dated evidence.
  **Debit side only** (operator, 2026-09-05): the credit knobs above do not wait
  on this
  ([`current.md` 2026-09-05](archive/19-2026-column-exit-drawdown-and-duplicate-repairs.md#2026-09-05-later--overviewmd-and-glossarymd-rewritten-for-a-reader-who-has-lost-the-thread-the-long-dated-blind-spot-is-scoped-debit-only)).
- **Per-regime exit switch** — `STAYS GATED` on the 2026-09-19 book. The
  mech-keyed switch fails two of six criteria; the structure-keyed one now
  fails four of six, and its Q2 line reads the shipped BEAR_HE clause
  negative, which is item 11 in §0
  ([mech](study-results/f2_management/exit_switch_mech_study.md),
  [structure](study-results/f2_management/exit_switch_structure_study.md)).
- **`portfolio_delta` ARM B ceiling 1.00 — CLOSED 2026-09-19.** The study
  prints `NOISE` and no ceiling clears, so the parked
  CANDIDATE-FOR-INDEPENDENT-WINDOW is withdrawn and nothing waits on a window.
  Criterion 1 alone fails. Its paired mean gain is +0.0519 R, on a CI of
  [−0.0333, +0.1407]
  ([record](study-results/f4_deployment/portfolio_delta.md),
  [arm labels](arm-index.md#portfolio_delta)).
- **`exit_drawdown`'s design** — parked on dates, not design. Any CANDIDATE
  from it would need the independent window, never a re-cut of these dates.
  The ARM P ack is owed first (§0).
- **Prompt and infra** — the `analysis_pipeline/core.py` refactor is deferred;
  the PostToolUse hook still never runs pytest; the delegation-nudge hook is
  advisory by design.
- **`hedge_portfolio` ARM C prose control** — deferred from §2.1, not dropped:
  concentration-matched sessions with no hedge-pressure signal. Register it
  only when the book has materially more parsed dates; today it would be
  another arm that cannot bite
  ([pre-registration](pre-registrations/f5_hedging/hedge_portfolio.md)).
- **`scripts.backtest` already-run guard — DONE 2026-09-07.** The backtest
  refuses a play its results tab already holds (`_drop_already_backtested`,
  commit `a9b51c8`), matching the analysis-side guard shipped the same day; the
  2025-12-22 `SPY` row came from a backtest re-run, not a doubled analysis.

<a id="s2-8"></a>
### 2.8 Per-play `invalidation` exits — CLOSED 2026-09-02, do not build

CLOSED 2026-09-02, do not build. `exit_from_text` answered it: the model's own
invalidation level as an underlying-close stop is CONTRARY on
`bull_call_spread` / LVOL and NULL or UNDERPOWERED elsewhere on v4. The
`bear_put_spread` cells are still NULL on the 2026-09-19 book, but the only
criterion they now fail is the CI, and the year column is positive at the 1%
and 2% buffers ([record](study-results/f2_management/exit_from_text.md),
[arm labels](arm-index.md#exit_from_text); the original gap and its two parser
cautions: [archive/00](archive/00-backtest-engine-backlog-2026-06.md)).

The study did print its first `CANDIDATE` on 2026-09-19, but on E2 rather than
E1. E2 is an intake filter and can never ship as an exit rule, so this section
stays closed
([entry](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-20--suite-re-run-read-in-full--18-of-31-verdicts-moved-two-touch-shipped-rules)).

<a id="s2-9"></a>
### 2.9 `prompt_eval` — a STABILITY item, not an edge item

OPEN but do not pick it up ahead of §2.2: it is a v5 prompt bump if adopted, and
nothing in the book says it changes P&L. Harness built 2026-09-03
([pre-registration](pre-registrations/f1_selection/signal/prompt_eval.md)). The
PROD × 3 variance run is DONE: floor 0.0419 on paired ΔR, below which no
difference may be claimed ([record](study-results/f1_selection/signal/prompt_eval.md)).

- **The one candidate worth writing:** a WRITTEN decision rule for
  BULL/RANGE/BEAR over rollup fields the model already cites, so identical
  inputs give an identical label. The variance run's tier-mix swing traced to
  that label flipping on 2 of 5 dates
  ([`current.md`](archive/19-2026-column-exit-drawdown-and-duplicate-repairs.md#2026-09-04--hedge_concentration-graded-and-21-closed-concurrency_correlation-built-and-first-run-noise)).
- **Do not write** the "adopt `mech_regime`" candidate: mech-only selection is
  refuted on v3 and null on v4
  ([record](study-results/f1_selection/regime/mech_regime_recut.md)).
- **Test repeatability before P&L.** Read the candidate's per-date regime labels
  and tier mix across three repeats against PROD's. Only a steady label goes on
  to the 40-date backfill score.

```bash
# repeatability first (~30 opus calls); a used --run-dir is refused
python -m scripts.backtest_study run prompt_eval -- run --candidate <dir> \
  --dates backtests/prompt_eval/variance-dates.txt --repeats 3 --date-set OTHER \
  --run-dir backtests/prompt_eval/repeat-$(date +%Y%m%d) \
  --variance-json backtests/prompt_eval/variance-20260903/variance.json
# then the backfill score (~80 opus calls)
python -m scripts.backtest_study run prompt_eval -- run --candidate <dir> \
  --dates backtests/prompt_eval/backfill-dates.txt \
  --run-dir backtests/prompt_eval/backfill-$(date +%Y%m%d) \
  --variance-json backtests/prompt_eval/variance-20260903/variance.json
# and per new live date
python -m scripts.backtest_study run prompt_eval -- accumulate --candidate <dir> \
  --date YYYY-MM-DD --run-dir backtests/prompt_eval/live
```

<a id="s2-10"></a>
### 2.10 A hedge-open indicator — OPEN, no candidate yet

The sleeve stays and WHEN to open one is an open question with nothing in it:
the operator accepted the [§4](../docs/deployment-rules.md#s4) gap-up
prohibition on 2026-09-06 and keeps hedging. It waits on a signal the book does
not carry yet. The four candidates that have been tested, and why each died, are
in the spine,
[Q1](../scripts/backtest_study/f5_hedging/README.md#q1-when-to-open-a-hedge).

- **What does NOT count as a candidate:** another timing rule cut from these
  dates and these columns (§2.1), or a re-read of the close-bucketed curve
  ([basis](../scripts/backtest_study/f5_hedging/README.md#q3-how-much-to-hedge)).
- **What would count:** hedge flow in the analysis, or a live exposure reading
  from the journal — measured on the mark-to-market curve
  (`backtest_study/lib/mtm_curve.py`), on dates chosen without a rule. Both
  sources are the same ones §2.5 waits on.
- **Census first, as with `operator_read`.** Before any registration, count how
  many book dates carry the proposed signal at all. Three of the four dead
  triggers died on power, not on sign.

<a id="s2-11"></a>
### 2.11 Robustness follow-ups — OPEN, nothing waits on dates

The queue from [`robustness-review.md`](robustness-review.md), in its
[suggested order](robustness-review.md#order). The seven investigations there
(cost sensitivity, same-date benchmark, beta decomposition, live slippage,
sealed holdout, join attrition, programme-wide null) are candidates, not
registered studies: each gets its own pre-registration before it runs. The code
fixes are not studies and need none.

**Status 2026-09-07 (later).** Twelve items built and reviewer-approved, none
committed ([log](archive/19-2026-column-exit-drawdown-and-duplicate-repairs.md#2026-09-07-later--robustness-review-twelve-items-built-six-landed-in-the-tree-six-wait-in-two-worktrees-for-the-campaign-to-end)).

| Where | Items | Next |
|---|---|---|
| Main, committed | P1, P2, P3, P6, P8, A5 | done |
| Main, merged `3e5c2dc` | B1, B2, B3, B5, A1, A4 | done |
| Accepted by default and run | N1 | `VANISHES` on both tiers, 2026-10-09 ([entry](archive/23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-10-09--cost-sensitivity-n1-both-tiers-vanish-and-there-was-no-gross-edge-to-lose)) |
| Accepted by default, built | N2 | `NOT BUILT — AWAITING SCRAPE`; the fetch is §0 item 15 |
| Accepted by default 2026-10-09 | N5 | seal from 2026-09-23; unseal read at 40 priced dates (`make seal-census`) |
| Not started | A2, A3, B4, B6, B7, P4, P5, P7, N3, N4, N6, N7 | A2/A3 need the tab header; P5 is the Stage 2 build |

The `3e5c2dc` merge landed 2026-09-08, after the queue-D campaign stopped with
six failed dates. Both results-tab headers gained `pct_stale_days`,
`cost_total` and `cost_basis`, and the suite is 3,878 green. The six failed
queue-D dates (2025-03-19, 03-24, 03-27, 04-09, 04-23, 04-28) were retried after
the merge and all six priced, so they are the only rows in the book that ran
under the cost model and the pre-entry grid fix.

**What the merge left.** Found 2026-09-08 when the queues finished; the list
has grown since. One line each, with the entry that holds the story.

| Item | Status | Date | Story |
|---|---|---|---|
| The split is not readable on `cost_basis` | prose only, done | 2026-09-08 | below |
| `history.py` unlinks a cache file before a refetch that can fail | RESOLVED | 2026-09-19 | [entry](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-19-later--the-option-history-cache-is-no-longer-deleted-before-a-refetch-and-proxy-rows-carry-the-cost-columns) |
| Proxy rows carry none of the three cost columns | RESOLVED; backfilled by the 09-24 re-price | 2026-09-19 | [entry](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-19-later--the-option-history-cache-is-no-longer-deleted-before-a-refetch-and-proxy-rows-carry-the-cost-columns) |
| B5's zero-bid re-mark is not mirrored by `bear_rewrap` | RESOLVED | 2026-09-17 | [archive/21](archive/21-ladder-overlay-closed-the-journal-walk-forward-and-the-pricer-mirror.md#2026-09-17--bear_rewrap-pricer--b5-zero-bid-re-mark-mirrored-r2-at-1320--1321) |
| B5 on a stale one-sided quote fabricates a credit | RESOLVED; the stored row re-priced | 2026-09-19 | [entry](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-19--backtest-entry-pricing--a-sold-leg-with-no-bid-fills-at-0-and-a-debit-that-prices-to-a-credit-is-refused), [re-price](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-19-later-still--the-2025-04-09-re-price-and-the-two-mirror-drifts-it-exposed-hedge_structure-unblocked) |
| `bear_rewrap`'s mirror derived the entry day instead of reading it | RESOLVED, verdict-neutral | 2026-09-19 | [entry](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-19-later-still--the-2025-04-09-re-price-and-the-two-mirror-drifts-it-exposed-hedge_structure-unblocked) |
| The exit fill keeps the sign-independent liquidation mark | RESOLVED, not backfilled | 2026-09-19 | [entry](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-19-fourth--the-exit-fills-on-the-next-two-sided-day-not-on-the-trigger-days-bid-less-mark), [column](../docs/backtest-reference.md#how-the-exit-was-filled--exit_fill) |
| The 17 legacy rows whose exit was booked before their fill | DETECTED, 14 reach the book | 2026-09-19 | [diagnosis](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-19-fifth--tlt-2025-04-01-is-not-a-new-defect-it-is-a-phantom-pre-entry-exit-and-16-others-like-it), [detector](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-19-sixth--the-14-pre-fill-exits-are-now-detected-not-just-counted) |
| The stored book no longer reproduces under current code | RESOLVED by the 09-24 re-price | 2026-09-20 | [census](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-20-later--stored-book--a-cache-only-re-price-moves-370-of-2234-rows), §0 items 6 to 9 |
| A third of the suite was truncated in its own record | FIXED | 2026-09-20 | below |
| Two per-era records carried a junk excerpt | FIXED | 2026-09-20 | below |
| A `bear_put_spread` can be built strike-inverted | RESOLVED | 2026-09-20 | [entry](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-20-third--backtest-classifier--six-priced-rows-used-strikes-from-the-narrative-fixed), below |
| Six `bear put spread` plays classify as `bear_call_spread` | OPEN | 2026-09-20 | below |
| A leg quoted `bid == 0` can still fill at that day's `Open` print | OPEN, operator decision | 2026-09-08 | below, §0 item 9 |
| The debit-to-credit gate also fires on BS-modelled legs | MOOT: BS abolished | 2026-09-23 | below |
| A credit priced to a debit was sized on its fake premium (TLT 2025-04-04) | RESOLVED in code, not re-priced | 2026-09-23 | [entry](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-23--backtest-pricing--black-scholes-is-abolished-four-entry-refusals-real-per-leg-greeks) |
| One corrupt cache file (META 630P) set a position's underlying and greeks | RESOLVED, file quarantined | 2026-09-23 | [entry](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-23--backtest-pricing--black-scholes-is-abolished-four-entry-refusals-real-per-leg-greeks) |
| Junk quotes set the cost, the daily mark and the entry fill | RESOLVED, `ad701d7`; both tabs re-priced | 2026-09-24 | [entry](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-24-earlier--backtest-pricing--a-junk-quote-is-no-longer-a-price-a-mark-or-a-spread) |
| Research mirrors do not follow the junk-quote rule | RESOLVED, all four import production's functions | 2026-09-28 | below |
| The book loader misreads the re-priced rows | RESOLVED by the three loader rulings | 2026-09-28 | [entry](archive/23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-09-28--loader-rulings-and-suite-re-run--the-book-reads-again) |
| Open rows still inside their path window were graded on an interim mark | RESOLVED: the loader excludes them as pending | 2026-10-21 | [entry](archive/25-one-clock-book-regime-and-hedge-forecasts.md#2026-10-21--pending-open-rows-leave-the-outcome-book) |
| Proxy `skip_reason` said `no_history` for snap-priced rows | RESOLVED for new rows; older rows keep the label | 2026-09-24 | [entry](archive/23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-09-27--suite-re-run--ten-studies-stop-and-the-other-22-read-a-book-the-loader-misreads) |
| The mirror's substitutions ignored the entry window | RESOLVED; one study's count moves, no verdict | 2026-10-20 | [entry](archive/25-one-clock-book-regime-and-hedge-forecasts.md#2026-10-20--bear_rewrap-substitutions-obey-the-entry-window-only-long_diags-count-moves) |
| Wide quotes just inside the junk line still dominate cost | RESOLVED by the width line | 2026-09-24 | [entry](archive/22-backtest-pricing-rebuild-account-sim-and-the-stored-book.md#2026-09-24-earlier--backtest-pricing--a-junk-quote-is-no-longer-a-price-a-mark-or-a-spread) |

The rest of this section is the detail that lives nowhere else.

**RESOLVED 2026-09-28 — the three rulings below are built.** Calibration
adds the cost back, the replay stops at `path_data_end`, and a deferred fill
is its own class. Real debit rows reproducing went from 3 to 722 of 762
([entry](archive/23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-09-28--loader-rulings-and-suite-re-run--the-book-reads-again)).

**The book loader misreads the re-priced rows (2026-09-27).** Every stored
row is now net of commission and stops at its last real quote. The loader's
calibration still compares it with the gross, full-length frozen replay, so
745 of 762 real debit rows fail and 575 proxy debit rows leave the book. Three
rulings are owed before the suite can run.

| Ruling | Rows it touches | Default |
|---|---|---|
| Add the row's cost back before comparing, as `lib/mtm_curve.py` does | 559 real, 469 proxy | not changed |
| Exclude `open_at_data_end` rows from outcome studies, or treat them as outcomes | 148 real, 44 proxy | admitted as outcomes; from 2026-10-21 a row still inside its window is excluded as pending ([entry](archive/25-one-clock-book-regime-and-hedge-forecasts.md#2026-10-21--pending-open-rows-leave-the-outcome-book)) |
| Count a deferred exit fill as a superseded basis | 16 real, 12 proxy | HARD |

`carried` rows (51 real, 44 proxy) fail with the open rows, on the same
carried marks. The counts and the study-by-study outcome are in the
[entry](archive/23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-09-27--suite-re-run--ten-studies-stop-and-the-other-22-read-a-book-the-loader-misreads).

**Research mirrors do not follow the junk-quote rule (2026-09-24).** Production
now judges every quote with `simulate._is_junk_quote`. On 2026-09-27
`bear_rewrap` and `overlay_campaign` follow it through production's shared
functions, uncommitted. The other two are deferred for an operator ruling.

| Mirror | Status |
|---|---|
| `f3_structure/bear_rewrap.py` | DONE 2026-09-27: imports production's entry and junk-mark functions; 1,159 of 1,159 reconstruct on the 09-24 book |
| `lib/overlay_campaign.py::CachePrices` | DONE 2026-09-27: prices through `bear_rewrap`; `_row_spread` calls production's `_leg_spread` |
| `lib/hedge_instrument.py` | DONE 2026-09-28: entry fill and daily mark import production's functions; G-FILL reads them |
| `lib/reprice_targets.py` | DONE 2026-09-28: `open_fill_legs` imports `entry_day_fill` and `open_print_allowed` |

`tests/test_bear_rewrap_zero_bid.py::test_the_mirror_and_production_agree_on_an_open_print_entry`
failed for this reason until the mirror followed production.

**The `cost_basis` split.** `_apply_costs` writes `cost_basis` empty whenever
both cost knobs are 0, which they are, so it is blank on every
`BacktestResults` row. Split the two populations on `cost_total` or
`pct_stale_days` being non-blank instead. That is 14 rows, the six retried
queue-D dates.

**A third of the suite was truncated in its own record.** The recorder cut the
conclusion block at `MAX_EXCERPT_LINES = 12` with no marker, so a section
quoting 12 of 358 lines read as complete. Thirteen of 35 studies sat exactly
at the cap, and three separate readers reported that truncation as ambiguity
in the study: `staged_exit` ("only 10 grid cells are recorded"),
`text_features` ("ARM B is not determinable") and `exit_from_text`.

Fixed 2026-09-20 in three parts. The cap is now 40 lines, which quotes 11 of
the 13 whole. That costs about 11 KB a suite run. The section now states what
it cut
(`40 of 357 block lines; 317 not quoted`). A block that is still cut carries a
tally of the study's own verdict words
(`UNDERPOWERED 294, NULL 27, CONTRARY 15, CANDIDATE 4`). The tally is a count
rather than a paraphrase, and it renders outside the fence so the quote stays
verbatim. The two that stay truncated enumerate a parameter grid rather than
state an answer, which is the argument for a tally over a higher cap.

**Two per-era records carried a junk excerpt and could not detect a verdict
change.** The title regex in `scripts/study_map/summary.py` matched
`\bVERDICT\b`, which does not match the plural `VERDICTS`, because `\b` wants
a non-word character after the T. Both `financed_spread` and `ladder_overlay`
title their banner `VERDICTS`. So both fell through to the `matched` fallback
and recorded a line of the report's own explanatory prose as their answer, for
four runs. One of them reads "...say POWER-STOPPED and mean the".

Found 2026-09-20 comparing the suite re-run against the previous one, when the
record could not answer whether either study had moved. Both now record their
real `VERDICTS` block, every cell token. The disclaimer regex was widened in
step, because widening the positive rule alone would have made
`NO VERDICTS ARE READ FROM ANYTHING BELOW` a conclusion — the in-sample leak
it exists to stop, and a test caught it.

Both fixes land a commit later than the run they were found on. The recorder
keys on (era, sha, inputs), so the `8e9b6a7` sections keep their truncated and
junk excerpts, and the first usable before/after is the next suite run's.

**A `bear_put_spread` can be built strike-inverted — resolved 2026-09-20.**
`IWM` 2024-03-25 on `BacktestResults` is labelled `bear_put_spread` with legs
long 204P / short 210P, which is a bull put spread's leg order. It priced to a
−2.89 credit and was labelled CREDIT. The root cause turned out to be strike
extraction rather than leg order: those strikes came from the play's
narrative, while its header names a 200/185 bear put. The parser now reads the
header, and a vertical whose strikes are in the wrong order for its direction
is refused with `skip_reason = inverted_vertical`.

**Six `bear put spread` plays classify as `bear_call_spread`.** Their
narrative mentions bear call spreads and the classifier takes the label from
it. They are AVGO, ITB, LLY, MU, TLT and SMH. All six are vetoed before
pricing, so nothing prices wrong today. Count them again after any change to
the structure parser.

**A leg quoted `bid == 0` can still fill at that day's `Open` print.** The
2026-09-19 entry rule sits below the entry-day `Open` fill, so it reaches only
legs that had no print. A census of the 2026-09-08 exports found legs quoted
`bid 0` with an ask on the entry day that filled at a print anyway.

| Tab | Rows | Share | Sign flips | Median move | Max move | Predate the B5 fold |
|---|---|---|---|---|---|---|
| `BacktestResults` | 22 of 598 | 3.7% | 3 | 0.65 | 4.06 | 21 of 22 |
| `BacktestProxy`, priced | 27 of 776 | 3.5% | 3 | 0.99 | 4.89 | 26 of 27 |

They concentrate in illiquid ETF puts: HYG dominates both, then LQD, XLI, XLE,
EEM and FXI. A print on a contract nobody bids for is as questionable as the
mid was. This was deliberately not changed, because almost every one of those
rows predates the B5 fold, so extending the rule there would re-price four
months of already-recorded pre-fold evidence. The decision is item 9 in §0:
leave the `Open` fill alone, or extend the side rule with a before and after.

**The exit-fill census is approximate.** It reconstructs the exit day from
`days_held` over a business-day grid rather than reading it from the stored
grid, so its counts are an order of magnitude and not a row list.

**Black-Scholes is abolished (2026-09-23).** The backtest has no model tier
now, so the note below is moot for new rows. It stays because the stored rows
it counts still exist. Re-pricing them is a `--redo` the operator has not
ordered.

**The debit-to-credit gate also fires on BS-modelled legs.**
`_refuse_debit_priced_to_credit` cannot tell a modelled mark from a quoted
one, and in the proxy's method-2 `bs` tier a modelled short leg can
legitimately price above a real long leg. Such a play is now refused rather
than written. Two committed test fixtures built exactly this shape and had to
be corrected. A deliberate `bs_fallback: true` study will see fewer rows than
it did before 2026-09-19.

Measured 2026-09-19, it is effectively moot.

| Population | BS-tagged leg-days |
|---|---|
| `BacktestResults` | 17 of 33,548 (0.05%) |
| `BacktestProxy` | 101 of 47,010 (0.21%) |

591 of 598 results rows are 100% real-priced. The `bs` tier is off in the
proxy (`bs_fallback: false` since 2026-08-11), studies load `include_bs=False`,
and BS survives only as the last entry in
`exit_sources: [barchart, reappearance, bs]`. Note this in any `bs_fallback`
study's write-up. No exemption is worth building for a population this size
unless such a study is actually registered.

All three drafts were accepted by default on 2026-10-09.
[`cost_sensitivity.md`](pre-registrations/f2_management/cost_sensitivity.md)
ran and printed `VANISHES` on both tiers.
[`mechanical_benchmark.md`](pre-registrations/f1_selection/benchmark/mechanical_benchmark.md)
is built and prints `NOT BUILT — AWAITING SCRAPE` (§0 item 15).
[`holdout_seal.md`](pre-registrations/f4_deployment/holdout_seal.md) seals
dates from 2026-09-23, takes Option 2 for `v4_bridge`, and keeps the rollback
triggers sealed
([entry](archive/23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-10-09--holdout_seal-accepted-by-default-sealed-from-2026-09-23)).

**RESOLVED 2026-10-20 — `bear_rewrap` applies the entry window.**
`entry_date_for` imports `simulate.fresh_entry_date` and `entry_window_end`;
every caller passes the record's signal date. `financed_spread`,
`ladder_overlay` and `hedge_structure` print the same cells; `bear_rewrap`'s
`long_diag` keeps 91 of 275 substitutions and no verdict moves
([entry](archive/25-one-clock-book-regime-and-hedge-forecasts.md#2026-10-20--bear_rewrap-substitutions-obey-the-entry-window-only-long_diags-count-moves)).
The gap was: production refuses a play as `stale_leg_at_entry` when a leg has
no quote by the 5th trading day after the signal (operator ruling
2026-10-01), and the mirror's substitutions took the first common day with no
bound.

<a id="s2-12"></a>
### 2.12 Hedge programme follow-ups — both picked up 2026-09-08; one read still blocked

Two items left over from the 2026-09-07 consolidation, both worked 2026-09-08. The
plan was deleted once executed; the programme's four questions are
[`f5_hedging/README.md`](../scripts/backtest_study/f5_hedging/README.md).

| Item | What it is | Why it is open |
|---|---|---|
| Far-call fetch (Q2) — COLLECTOR BUILT AND RUN 2026-09-08; the read is blocked | `scripts/collector/study_legs/f5_hedging/fetch_far_legs.py`: for every (date, ticker, near expiry) the book entered, the call at the paired ATM strike on the ticker's first later cached expiry; imports `fetch_sweep_legs.py`'s manifest and scrape loop, own manifest `backtests/sweep_cache/far_legs_manifest.csv`. | Pre-run note and outcome in `current.md` ([note](archive/20-hedge-programme-reorg-queues-cde-and-cache-loss.md#2026-09-08-seventh--far-call-fetch-for-hedge_structure-q2-pre-run-note-then-the-fetch-r2-fails-on-the-new-export-before-any-of-it), [outcome](archive/20-hedge-programme-reorg-queues-cde-and-cache-loss.md#2026-09-08-eighth--far-call-fetch-run-twice-the-scraper-was-re-issuing-the-pages-three-month-default-range-fixed-178-lost-cache-files-restored-hedge_structure-stays-blocked-at-r2)). The first run fetched almost nothing because the scraper re-issued the page's three-month default range; fixed in `session.py` and re-run. `hedge_structure` cannot print H0 on this export because R2 fails on five post-fold rows (§2.11); re-run the study once that is decided. |
| Two sleeve-sizing bodies outside the library — CLOSED 2026-09-08 | `account_sim` and `portfolio_delta` each picked one position a day in its own sorted copy. | Both call `lib/hedge_criteria.sleeve_pick` now, and both printed identically before and after on the 2026-09-08 export ([record](archive/20-hedge-programme-reorg-queues-cde-and-cache-loss.md#2026-09-08-sixth--the-two-sleeve-sizing-bodies-in-account_sim--portfolio_delta-are-folded-onto-libhedge_criteriasleeve_pick-identical-print)). |

<a id="s2-13"></a>
### 2.13 `ladder_overlay` — CLOSED 2026-09-16; nothing ships, no cell beats the plain spread

CLOSED 2026-09-16, nothing ships: registered 2026-09-10, run on v4 the same
evening once the 11,551-contract scrape finished and the cache snapshot was
pushed, and on v3 on 2026-09-16; all ten graded cells print `NULL` on v4, six
print `NULL` and the four sell-at-entry cells are `UNDERPOWERED` on v3, and two
analysts and the validator agreed on every number. Three build rulings are
folded into the registration tagged `Resolved at build`; nothing is left open,
and the thread re-opens only on genuinely new dates (§0)
([write-up](archive/21-ladder-overlay-closed-the-journal-walk-forward-and-the-pricer-mirror.md#2026-09-16--ladder_overlay--nothing-ships-no-ladder-or-naked-put-cell-beats-the-plain-spread-on-v4-or-v3),
[record](study-results/f3_structure/ladder_overlay.md),
[registration](pre-registrations/f3_structure/ladder_overlay.md)).

<a id="s2-14"></a>
### 2.14 Operator trades vs the card vs the mechanical spread — OPEN, first read 2026-10-20

**First read: the overlays lose more than the card trades make.** Too few
trades overlap the card's priced plays to say whether the operator's changes
beat the card or the mechanical spread. The operator asked for this read on
2026-10-20 and does not follow the card closely.

The inputs are the journal's `_history/` archives on Drive, restored into the
gitignored `journal/` folder. Dollar figures stay out of this tracked file,
because they reveal position sizes; re-run the script to see them.

| Bucket, closed 2026-07-01 to 2026-10-16 | Positions | Result |
|---|---|---|
| Traded off a card play | 26 | net gain, 81% win rate |
| The operator's own ideas | 28 | net gain |
| Short-call overlays | 16 | net loss larger than either gain |
| Opened before 2026-07-01 | 14 | net loss |

| Paired read, R on debit | Positions | Result |
|---|---|---|
| Operator minus card, net | 5 | −0.065, CI95 [−0.60, +0.37] |
| Operator, card, mechanic (PLTR, QQQ) | 2 | +0.30, −0.02, +0.59 |

**Why the overlap is thin.**

- The mechanical arm is a call spread, so it pairs only bullish Tier A/B
  picks. Most card-linked trades are bear hedges.
- Many card plays sit on `BacktestProxy` with a skip reason and no R.
- Card dates on or after the seal (2026-09-23) are excluded.

**How to re-run.** The draft is `scripts/journal/draft_compare_card.py`. It
is untested and not wired into the CLI.

1. `JOURNAL_DRIVE_FOLDER_ID` is not set in the cloud environment. On
   2026-10-20 the folder was found by searching Drive for `_history` and
   taking its parent. Then call `drive_sync.pull_archives()`.
2. Run `python3 -m scripts.backtest_study run mechanical_benchmark` for the
   pairs CSV.
3. Run the draft from the repo root.

**Next, in order.**

1. Break down the overlay losses: which positions, which strikes, and
   whether the short call was sold before a rally.
2. Price the proxied card plays so more trades pair.
3. Add a put-side mechanical arm for bear hedges, or state why not.
4. Turn the draft into a tested `scripts.journal` command whose output
   stays in `journal/`.
5. Re-read as sealed dates unseal, never before.

<a id="s2-15"></a>
### 2.15 Spread entries mix times of day — RESOLVED 2026-10-23, re-price pending

**Resolved by the operator rulings of 2026-10-23: every leg of an entry fills
at the entry day's closing quote.** The code is built and tested. No stored
row is re-priced yet.

#### The ruling as built

- A clean two-sided closing quote fills at its bid/ask mid. No `Open` print
  and no `Latest` reaches an entry fill.
- A junk closing quote fills a sold leg at its bid, 0 with none.
- A bought leg on a junk quote with a bid fills at its mid, tagged
  `barchart_close_mid_wide`. With no bid it refuses the play
  (`junk_entry_quote`).
- A leg with no closing quote moves the entry to the first day in the window
  on which every leg has one. Otherwise the play is refused
  (`no_common_entry_day`).
- Part 1 below, the bounds gate, is built as `entry_outside_bounds`. Parts 2
  and 3 are superseded: the fill is the close, so the gap is zero.

Detail: [`docs/backtest-reference.md`](../docs/backtest-reference.md#one-clock-at-entry-2026-10-23)
and the [entry](archive/25-one-clock-book-regime-and-hedge-forecasts.md#2026-10-23--every-leg-of-an-entry-now-fills-at-the-same-close).

**The junk choice: option C.** A traded `Open` print used to fill a bought
leg on a junk quote. With the print gone, the build first refused it, which
dropped about a fifth of the v4 rows. The operator chose C.

| Choice | Results rows priced, their P&L | Proxy rows priced, their P&L |
|---|---|---|
| A. Refuse | 0 of 225 | 0 of 188 |
| B. Wait for a later day all legs price | 115, −$26,888 | 91, −$14,546 |
| C. Mid when a bid exists (chosen) | 209, −$58,579 | 177, −$83,867 |

Choice A would have flattered the book by dropping about $42,000 of losses
per tab.

The original finding, kept for its census:

`structure_sweep` found it on 2026-10-22: iron butterflies netted credits
of 0.8 to 0.998 of the wing width. The audit is in the
[entry](archive/25-one-clock-book-regime-and-hedge-forecasts.md#2026-10-22--spread-entries-mix-times-of-day-a-few-rows-carry-large-pl).

#### How a leg is priced today

`simulate.entry_day_fill` takes, for each leg on its own:

1. a junk quote: a sold leg at its bid (0 with no bid); a bought leg at its
   Open print if it traded that day, else the play is refused;
2. otherwise the leg's `Open` column;
3. otherwise the end-of-day mark.

Three things go wrong.

- **Mixed clocks.** An Open print is that contract's first trade of the
  day, whenever it came. The junk rule's bid is the closing quote. SMH
  2026-06-04 bought the 600P at its 74.95 Open and sold the 565P at its
  70.70 closing bid, after SMH fell 9%.
- **Stale Open.** On a day with no volume, the Barchart history row repeats
  the last trade in `Open`. Step 2 takes it without the volume test step 1
  applies. VST 2025-01-22 bought the 150P at 33.00, its last trade; that
  day's quote was 13.40 × 14.45.
- **Crash days.** Both legs at Open prints on a day the stock moved hard
  (APP 2025-04-04, SMCI 2024-02-16). This is real if the prints were close
  in time, and the data cannot show whether they were.

Daily marks are clamped to `helpers._defined_risk_bounds`; the entry is
not. The polarity gates cover only the zero end of that range.

#### The census

_The v4 exports are of 2026-10-21 16:32. The v3 exports are of 2026-08-15 19:03. Rows with
a bounded payoff only: verticals, flies and condors. P&L is
`realized_pnl_abs` summed over the same rows. Script and row-level CSVs:
the session notes folder `entry-fill-bounds-audit/`._

- **Outside bounds**: the net entry is outside the payoff range at expiry.
- **Near a bound**: inside the range but within 10% of either end.
- **Gap**: the entry day's closing mark differs from the fill by more than
  a quarter of the payoff range. The closing mark is the first value of
  `daily_price_csv`.
- **Day-0 jump**: (closing mark − fill) × contracts × 100, the P&L the gap
  books before any market move.

| Export | Leg prices | Rows | Outside | Near | Gap | Gap rate | Gap rows P&L | Day-0 jump | All rows P&L |
|---|---|---|---|---|---|---|---|---|---|
| v4 results | all Open | 1,009 | 0 | 18 | 5 | 0.5% | −$4,662 | −$3,949 | +$6,523 |
| v4 results | Open + side | 35 | 0 | 0 | 5 | 14.3% | +$4,354 | +$3,691 | −$10,120 |
| v4 proxy | all Open | 824 | 0 | 12 | 6 | 0.7% | −$863 | −$183 | −$2,088 |
| v4 proxy | Open + side | 42 | 0 | 1 | 9 | 21.4% | −$11,168 | −$10,692 | −$27,612 |
| v3 results | all Open | 396 | 4 | 13 | 2 | 0.5% | +$1,892 | +$2,350 | +$25,143 |
| v3 proxy | all Open | 395 | 5 | 7 | 13 | 3.3% | +$696 | −$370 | −$2,073 |

Rows priced another way are left out: 15 on v4, and 295 Black-Scholes rows
on v3 proxy, none flagged.

What the table says:

- **A flagged row's P&L is mostly its day-0 jump.** Across the 25 v4 gap
  rows the jump sums to −$11,134 against −$12,338 realized.
- **Mixing an Open print with a closing bid is the risk.** Those rows are
  4% of the v4 book and hold 14 of its 25 gaps.
- **Near a bound is not by itself a pricing fault.** Of 31 v4 rows near a
  bound, 2 also gap. The rest are cheap far-out spreads the closing mark
  agrees with.
- **No v4 row is outside its bounds**, but no gate stops one. Of the 9 v3
  rows, today's polarity gates refuse 3; the other 6 are debits above the
  width.
- **Stale Opens are common.** About 3% to 4% of v4 Open-print legs filled
  on a day the contract did not trade (table below).

| Export | Open-print legs | No volume that day | Rows with one | Median gap, those rows | Median gap, the rest |
|---|---|---|---|---|---|
| v4 results | 2,063 | 66 | 56 | 0.064 | 0.026 |
| v4 proxy | 1,691 | 75 | 62 | 0.060 | 0.027 |

#### The proposed rule (replaced by the ruling)

Three parts, smallest first. Each prints both ways on the next re-price, so
the operator can take any of them alone.

1. **Bounds gate.** Refuse an entry whose net lies outside
   `_defined_risk_bounds(legs)`, as `entry_outside_bounds`. It generalises
   the two polarity gates and touches no v4 row.
2. **One clock per entry.** Fill every leg at its Open print only when
   every leg traded that day and no leg's quote is junk. Otherwise fill
   every leg off the entry day's closing quote: mid when clean, the junk
   rules when not. This removes the mixed clocks and the stale Opens.
3. **Gap backstop.** When the fill still differs from the entry day's
   closing mark by more than a quarter of the payoff range, take the
   closing mark as the fill and tag it `barchart_close_repriced`.

The quarter is a judgement call; the table shows how the flag count moves
with it. Re-pricing is preferred to refusing, because refusing would drop
exactly the crash days.

| Gap threshold | v4 results rows | v4 proxy rows |
|---|---|---|
| a tenth of the range | 87 | 98 |
| 0.15 | 38 | 44 |
| a quarter (proposed) | 10 | 15 |
| 0.35 | 6 | 3 |

**How much part 3 moves**, first order, with contracts held fixed and
costs ignored. The results move is small because its gap rows cancel.

| Export | P&L now | After part 3 | Largest rows |
|---|---|---|---|
| v4 results | −$3,460 | about −$3,200 | SMH 2026-06-04 +$6,277 ([R](glossary.md#r) 4.9), LLY 2025-07-16 +$2,099, SMCI 2024-02-15 −$2,692 |
| v4 proxy | −$29,845 | about −$18,970 | MSTR 2024-06-06 −$5,171 |

#### Studies that share these functions

`bear_rewrap.net_entry` calls production's `entry_day_fill` and
`carried_entry_fill` leg by leg. It is the choke point for most research
re-pricers. None of them applies the polarity, strike-order or bounds
refusals at entry, except `narrow_to_fit`'s polarity check.

| Study | How it prices an entry | If the rule ships |
|---|---|---|
| `structure_sweep` | `BR.net_entry`, every arm multi-leg | ARM B iron fly likely shrinks, unchecked row by row: its credit > 0.8 of width bucket (n 32, mean R +1.785, median −0.765) carries the arm. Verdict already NULL |
| `bear_rewrap` | `net_entry`, put debits and substitutions | G-REPRO fails on re-priced rows until the mirror follows production |
| `financed_spread`, `ladder_overlay`, `sleeve_synth` | through `BR.net_entry` | numbers move with the mirror; size unknown until re-run |
| `narrow_to_fit` | own `entry_fill`, leg by leg, then `_simulate` | GN3 fails until it follows; the $500 NARROW-FEASIBLE cell is the fragile one |
| `reprice_targets` | `entry_day_fill` per leg | needs a row-level test to pick re-price targets |
| `earnings_vol`, `index_vrp`, `hedge_instrument` | one closing row for every leg, or a single leg | unaffected |

`structure_sweep` sizes a credit on width minus credit, uncapped. Its
largest ARM B row is META 2026-04-08: a 20-wide fly sold for 19.96, 250
contracts, R +28.3.

**Next.** `--redo` both v4 tabs; v3 stays frozen. Until that re-price, `bear_rewrap`'s G-REPRO and
`narrow_to_fit`'s GN3 fail on stored rows, because the mirrors already
import the new fill.

### 2.16 The regime label is read by substring in four places — OPEN, filed 2026-10-23

**Finding.** Four places read the [market regime](glossary.md#regime) string
by substring over its whole text. The label's head and its prose disagree on
BEAR, because RANGE labels mention BEAR in their prose.

- Production: `scripts/journal/lib/mapping.py::ladder_tier` tests
  `"BEAR" in reg`, `"RANGE" in reg` and the vol tokens the same way.
- Studies: `lib/book.py::model_direction`, and its copies in
  `exit_switch_mech_study.py` and `mech_regime_recut.py`, scan the whole
  string in the order BULL, BEAR, RANGE.

| MARKET rows | Head says BEAR | Whole string says BEAR |
|---|---|---|
| v4, pre-seal dates | 13 | 22 |
| v4, all rows | 13 | 24 |
| v3, all rows | 29 | 34 |

Counted 2026-10-23 at the registration of
[`market_read`](pre-registrations/f1_selection/regime/market_read.md), which
parses the head only.

**Why it matters.** `ladder_tier` fires the BEAR + H-VOL veto and the RANGE +
L-VOL credit veto on these substrings. A RANGE label whose prose mentions BEAR
and H-VOL can veto a play. The study-side copies cut by model direction the
same way. How many tiers flip under a head parse is not measured; the planning
read estimated three v3 dates moving from VETO to A, unverified.

**What to do.** Measure the tier flips on both eras with the registered
tokeniser. Then an operator ruling: adopt the head parse in `ladder_tier()`
(a production change, with the stored rows re-tiered and the pinned tests
updated), or leave it and record that the veto reads prose. Nothing is changed
here.

### 2.17 The study runner's input fingerprint omits BaselineDaily — PARTLY DONE 2026-11-26

**2026-11-26.** BaselineDaily is now in every study's input list (`run.py::_input_csvs`), so it
moves the fingerprint. The per-study input declaration and the `unversioned` header are not built.
See `current.md` 2026-11-26.

`baseline_read` reads the `BaselineDaily` export and the SPY table, nothing else. The runner's
input fingerprint covers the results, proxy and analysis exports and the SPY table. A fresh
`BaselineDaily` export on its own therefore opens no new record section in `study-results`, and
the runner labels the run with the current book era although the inputs are unversioned.

What to do: let a study declare its own inputs for the fingerprint, and let the header say
`unversioned` when none of them carries an era. Until then, re-record by hand after a
`BaselineDaily` re-export. Nothing changed.

### 2.18 `mechanical_baseline` — RUN 2026-11-11, `NO-REPLACEMENT`; forward read `STILL-OPEN`

**Run 2026-11-11** ([entry](archive/26-profit-factor-review-and-the-tail-studies.md#2026-11-11--mechanical_baseline-the-weekly-spy-call-spread-does-not-replace-the-picks)). Steps 1–5 are done. Graded by `study_review` on 2026-11-16, and the verdict agrees. The forward read remains. `ARM RND` and C5 stay `NOT BUILT`.

The [registration](pre-registrations/f1_selection/benchmark/mechanical_baseline.md) is accepted
and the module is built (`dc9defa`). Its first run prints `NOT BUILT — AWAITING SCRAPE`: 31
primary trades need 42 contracts. It is the replacement candidate for the analysis picks.

**Resume here when the `ARM U` scrape is done.** That scrape is `mechanical_benchmark`'s
random-ticker fetch, `fetch_mechanical_legs.py`, started 2026-10-26 with about 5.6 days to run.

1. Check it has stopped: `pgrep -fl fetch_mechanical_legs` prints nothing, and
   `backtests/run_logs/armu-r1-loop-20261022.log` shows the last chunk.
2. Re-run `mechanical_benchmark` first. `ARM RND` reads its floors 3 and 4b.
3. Fetch: `python3 scripts/collector/study_legs/f1_selection/fetch_mechanical_baseline_legs.py --dry-run`,
   then without `--dry-run`. It plans 42 primary contracts and 1,874 for every cell, and exits 3
   while another cache writer runs.
4. Push the cache: `python3 scripts/backup_research_caches.py push`.
5. Run: `python3 -m scripts.backtest_study run mechanical_baseline` (about 21 minutes). The graded
   path has run only on synthetic tests, so expect to debug it on this first real run.
6. Record the result in [`current.md`](current.md) and grade it with `study_review`.

The forward read sits behind the [holdout seal](pre-registrations/f4_deployment/holdout_seal.md).
This study is not a named reader, so it prints `STILL-OPEN` until the unseal.

Open for the operator:

- [§0](../docs/deployment-rules.md#s0) still says entries fill at the next open, while the
  2026-10-23 one-clock ruling fills at the entry day's close. The registration follows the ruling.
- `research/study-results/f4_deployment/refuse_floor_forward-looks.jsonl` gained one look record
  at `2664ebd` from a run no session claimed. It is left uncommitted until the operator confirms
  where it came from.

<a id="s2-19"></a>
### 2.19 Grade `account_sim` and the forward record on F2 — OPEN, filed 2026-10-29

The deploy card trades F2: skip a play whose one contract risks more than $500
([sizing](../docs/deployment-rules.md#s2-sizing)). The tracked
[`account_sim`](arm-index.md#account_sim) headline is `(R, F1)`, which takes that play at one
contract. On the v4 PRIMARY walk (gross) that gap is the largest drawdown item in the record.

| v4 PRIMARY, gross, $25k | Positions | P&L | Realized maxDD |
|---|---|---|---|
| `(R, F1)`, the tracked headline | 308 | +$16,465 | 55.6% |
| `(R, F2)`, the deploy card | 167 | +$11,448 | 11.5% |

What to do: register `(R, F2)` as the headline cell of `account_sim` and of the forward record,
so the rule the operator trades is the one graded. This is a measurement alignment, not a new
rule. [`refuse_floor_forward`](arm-index.md#refuse_floor_forward) already grades `(R, F2)`
forward and is `STILL-OPEN`. Evidence:
[`archive/26`](archive/26-profit-factor-review-and-the-tail-studies.md#2026-10-29-later--profit-factor-review-shipped-rules-carry-the-edge-nothing-new-ships).

<a id="s2-20"></a>
### 2.20 The $1,000 stop-fit filter — OPEN, filed 2026-10-29, forward only

The filter refuses a pick whose risk unit does not fit the operator's $1,000 stop. It is the
strongest new candidate on v4 and does not replicate.

| Per trade, net, after tier A/B | ΔPF [paired CI] |
|---|---|
| v4 real + tweak | +0.38 [+0.16, +0.64] |
| v4 real only | +0.11 [−0.19, +0.45] |
| v3 real + tweak | −0.06 [−0.33, +0.27] |

What to do: pre-register it as a forward-only candidate behind the
[holdout seal](pre-registrations/f4_deployment/holdout_seal.md). Grade it against F2, and jointly
with the dip-date $1,000 rule, which sizes on the same stop. State the v3 failure and the v4-real
CI in the registration. It must not be adopted on the in-sample evidence.

<a id="s2-21"></a>
### 2.21 The F2 book's net delta-notional was not computed — OPEN, filed 2026-10-29

The 2026-10-29 delta-notional read measured the F1 book only: net above 1.0× equity on 75% of
sessions. Under F2 a net cap changes no drawdown, so the F2 book probably sits lower, but its
distribution is unmeasured. What to do: compute the per-session net
[delta-notional](glossary.md#delta-notional) of the `(R, F2)` walk, gross, on the same exports.
It needs no new data.

<a id="s2-22"></a>
### 2.22 `account_sim.signed_dn()` turns a missing delta into 0.0 — DONE 2026-11-26

**2026-11-26.** `signed_dn` returns `None`, and the re-run is recorded in `current.md` 2026-11-26.
Two of 308 positions are left out. Only the average delta-notional moved, from 3,073 to 3,093.

`scripts/backtest_study/f4_deployment/account_sim.py::signed_dn` returns 0.0 when delta or the
underlying price is missing. The repo rule is that a missing greek is `None`, never 0.0. This
breaks it in research code. Two v4 PRIMARY positions are affected, so the simulated net
delta-notional totals are a slight floor.

What to do: return `None`, exclude the position from the net totals, and print how many were
excluded, as production's `s03_risk.py` does. That changes `account_sim` output, so it needs a
test and a re-run recorded in `current.md`.

<a id="s2-23"></a>
### 2.23 `selloff_put_diagonal` — RUN 2026-11-13, `NO-EDGE (PROVISIONAL)`; forward read `STILL-OPEN`

**Re-built 2026-12-25** ([entry](current.md#2026-12-25--selloff_put_diagonal-re-built-the-left-out-calm-weeks-agree)).
The study had printed `NOT BUILT — AWAITING SCRAPE` since 2026-11-26. Nine fetch rounds cleared it,
and the verdict holds. The calm-week check below is done: all 154 weeks agree in sign with the
graded comparison. Only the forward read is left.

Two defects are filed here. Neither is fixed, and neither changes a graded number.

- **The calm-week check hides weeks that fail at pricing.** It printed `all calm weeks: 147` while
  pricing none of the seven left-out weeks. It should print how many priced and each drop reason.
- **The fetch plan cannot see a stale cache file.** It names only contracts with no file. A file
  that stops before a roll day stays as it is, and the trade drops with `roll_unfilled`. The
  forward trigger's legs will need the same refresh before the forward read is priced.

**Run 2026-11-13** ([entry](archive/26-profit-factor-review-and-the-tail-studies.md#2026-11-13--selloff_put_diagonal-a-sell-off-entry-pays-but-no-more-than-calm-weeks)). The primary fetch is done. Graded by `study_review` on 2026-11-16, and the verdict agrees. **2026-11-16: every cell built** after seven every-cell fetch rounds; the verdict holds and PBO over all ten cells is 0.053 ([entry](archive/26-profit-factor-review-and-the-tail-studies.md#2026-11-16--selloff_put_diagonal-every-cell-built-the-verdict-holds)). Graded by `study_review` the same day, and the verdict agrees.

The study is built and its first run stops at `NOT BUILT — AWAITING SCRAPE`, as designed.
It tests a near put plus a long-dated call diagonal opened on a SPY sell-off trigger
([pre-registration](pre-registrations/f1_selection/regime/selloff_put_diagonal.md)).

| Census item | Count |
|---|---|
| Trigger days, in-sample | 9 |
| Calm weeks | 154 |
| Primary trades awaiting a fetch | 153 |
| First-round contracts, primary scope | 177 |
| First-round contracts, all cells | 340 |

How to resume, after the ARM U loop and `after_armu_queue.sh` have both exited:

1. `python3 scripts/collector/study_legs/f1_selection/fetch_selloff_put_diagonal_legs.py --dry-run`, then
   without `--dry-run`. It refuses (exit 3) while another cache writer runs.
2. `python3 scripts/backup_research_caches.py push`.
3. `python3 -m scripts.backtest_study run selloff_put_diagonal`. Repeat steps 1–3 until nothing
   awaits, since a fetch can expose a nearer strike.

Operator answers of 2026-11-01, folded into the registration before any outcome:

- **OD1.** The call diagonal is confirmed; the put diagonal stays a secondary.
- **Long call.** The listed monthly nearest 365 DTE, at least 270, with no upper cap.
- **Put spread.** Added as a cell beside the naked put, which stays primary.
- **Secondary grades.** Every cell is graded, Holm-corrected within each question, and
  marked `(SECONDARY)`. None can be promoted without a forward read and a new registration.

- **Calm weeks frozen.** In-sample trades must close by 2026-10-22, so `ARM C` grades 147 of
  154 weeks. After about 2026-12-18, fetch the other 7 with `--scope all`; a printed check then
  compares all 154 and flags a change of sign.

No choice is left open.

### 2.24 `daily_vol_structure` — RUN 2026-11-18, all `NULL` — DONE

**Done 2026-11-18.** The fetch took ten rounds over 2026-11-16 to 11-18, and every trade built or
dropped. All 144 cells are `NULL`, and 19 of 20 unconditional sides are `NULL`. The QQQ 30-day put
ratio's long leg is `CONTRARY`. Nine trades reconciled by hand, and `study_review` agrees
([entry](archive/26-profit-factor-review-and-the-tail-studies.md#2026-11-18--daily_vol_structure-no-daily-straddle-or-ratio-pays-on-qqq-or-smh)).
Nothing ships. The text below is the plan as filed.

The study is built and its first run stops at `NOT BUILT — AWAITING SCRAPE`, as designed. It enters
a straddle and 1x2 ratios on QQQ and SMH every session, then scans for links to price, volume and
analysis text ([pre-registration](pre-registrations/f3_structure/daily_vol_structure.md)). No QQQ or
SMH option outcome has been read.

| Census item | Count |
|---|---|
| Sessions in the window | 632 |
| Uncached first-round contracts, with 48 re-fetches | 5,359 |
| Scaled estimate once OHLC is refreshed | about 5,620 |
| Graded cells in the scan | 144 |
| Descriptive analysis cells, `RETRO-ONLY` | 108 |
| LIVE analysis cells, graded forward | 36 |

Later fetch rounds add contracts, because a fetch can expose a nearer strike. If the refreshed dry run
passes 6,000, the cheapest cut is QQQ T30 at a $5 strike step. That changes the registration, so make
it before any outcome is read.

How to resume, after `mechanical_baseline` (§2.18) and `selloff_put_diagonal` (§2.23) have run:

1. Refresh the QQQ and SMH OHLC, which ends 2026-08-11. Another session had uncommitted OHLC refresh
   work on 2026-11-06, so check its state first.
2. `python3 scripts/collector/study_legs/f3_structure/fetch_daily_vol_structure_legs.py --dry-run`. Stop and ask
   the operator if the count exceeds 6,000. Otherwise run it without `--dry-run`, measure the rate
   from the first batch and report the ETA.
3. `python3 scripts/backup_research_caches.py push`, once.
4. `python3 -m scripts.backtest_study run daily_vol_structure`. Repeat the fetch and run until nothing
   awaits.
5. Reconcile three sampled trades per structure by hand, one with a credit entry. Then record the
   result. Run the replication pair on any `CANDIDATE`.

Analysis features cannot reach `CANDIDATE` on these dates: LIVE holds at most 28 MARKET dates and
the floor is 60.

### 2.25 Regroup `scripts/collector/study_legs/` — DONE 2026-11-16

The 11 scripts moved into four group folders on 2026-11-16, and every path and import was fixed.
The ARM U loop and the after-ARM-U queue had exited first.

| Group | Scripts (`fetch_*_legs.py`) |
|---|---|
| `f1_selection/` | `mechanical`, `mechanical_baseline`, `selloff_put_diagonal` |
| `f3_structure/` | `daily_vol_structure`, `earnings`, `financing`, `ladder`, `structure_sweep` |
| `f4_deployment/` | `substitute` |
| `f5_hedging/` | `far`, `sweep` |

Each script sits one level deeper, so `parents[3]` became `parents[4]`.
`fetch_earnings_legs.py` imports `fetch_sweep_legs`, so that import crosses groups.
Pre-registrations had their path strings updated too, with no change of substance.

### 2.26 `tail_breach` — RUN 2026-11-14, `UNDERPOWERED`; forward read `STILL-OPEN`

The first run on 2026-11-14 printed `UNDERPOWERED` on every graded object: the test window holds 9
independent breach episodes against a floor of 10 ([entry](archive/26-profit-factor-review-and-the-tail-studies.md#2026-11-14--tail_breach-tail-breaches-run-at-a-steady-rate-and-vol-state-does-not-forecast-them)).

`study_review` graded the 2026-11-27 re-run on the same day. Both analysts agree on every verdict, and
`UNDERPOWERED` stands. One check is filed from it: the report's dropped-row counts fall short of the
SPY session count, by 5 rows on Y5 and 1 on Y1.

The study was registered (accepted by default 2026-11-14). It counts
the sessions in 2024, 2025 and 2026 on which SPY fell more than twice the one-day move the prior
close's VIX implied. It then asks whether four VIX readings at that close forecast a breach in the
next five sessions ([pre-registration](pre-registrations/f1_selection/regime/tail_breach.md)).
A fresh second reader found no blocker and no leakage before the run; its fixes are in.

| Design choice | Default |
|---|---|
| Family | `f1_selection/regime`, beside `regime_confirm` and `baseline_read` |
| Price basis | SPY `Adj Close` from yfinance, a total return |
| Training, test | Outcome windows before 2024-01-02; test windows from 2024-01-02 to 2026-11-14 |
| Forward | Origins after 2026-11-14 |
| Metric | Brier skill against the training base rate, 21-session moving blocks |
| Power floor | 10 independent breach episodes in the test window |

How to resume:

1. Run and record: done 2026-11-14.
2. Optional: `python3 -m scripts.study_review tail_breach --skip-run` for the A/B grading.
3. Expect forward `STILL-OPEN` for about two years: 10 forward episodes are needed.

### 2.27 `tail_breach_intraday` — RUN 2026-11-14, `PA` `NO-FORECAST`, `PB` `UNDERPOWERED`

The first run on 2026-11-14 printed `NO-FORECAST` for intraday 2σ breaches, with the power gate met.
It printed `UNDERPOWERED` for 5% falls within five sessions: 3 test episodes against a floor of 10.
The forward reads print `STILL-OPEN` ([entry](archive/26-profit-factor-review-and-the-tail-studies.md#2026-11-14--tail_breach_intraday-intraday-breaches-not-forecastable-5-falls-too-rare)). `study_review` graded the 2026-11-27 re-run that day; the verdicts stand ([log](archive/27-trend-overlay-state-map-and-the-mechanical-rules.md#gradings-closed-2026-11-27)). The operator asked for it after
`tail_breach`: the same four VIX readings, on SPY's intraday low and on a 5% move
([pre-registration](pre-registrations/f1_selection/regime/tail_breach_intraday.md)). The operator
chose B down only, over five sessions. A fresh second reader found no leakage; its fixes are in.

| Design choice | Default |
|---|---|
| Family | `f1_selection/regime`, beside `tail_breach`, whose code it imports |
| Price basis | yfinance OHLC; the low scaled by `Adj Close / Close`, a total-return low |
| Co-primaries | `PA` (event A) and `PB` (event B), Holm m = 2 |
| Windows, metric | `tail_breach`'s: test 2024-01-02 to 2026-11-14, Brier skill, 21-session blocks |
| Power floor | 10 independent episodes per event in the test window |

How to resume:

1. Run and record: done 2026-11-14.
2. Optional: `python3 -m scripts.study_review tail_breach_intraday --skip-run` for the A/B grading.
3. Expect forward `STILL-OPEN` for years on B: 10 forward episodes of a 5% weekly fall are needed.

### 2.28 `tail_rebound` — RUN 2026-11-15, every arm `NO-EDGE`

The first run on 2026-11-15 printed `NO-EDGE` on `A21`, `B21` and the four secondaries. After an
intraday 2σ breach or a completed 5% fall, SPY's next one, four or twelve weeks did not detectably
beat a usual span, from 1993 on. The forward reads print `STILL-OPEN`
([entry](archive/26-profit-factor-review-and-the-tail-studies.md#2026-11-15--tail_rebound-no-rebound-edge-after-spy-tail-falls-1993-on)).
`study_review` graded the 2026-11-27 re-run that day; the verdicts stand ([log](archive/27-trend-overlay-state-map-and-the-mechanical-rules.md#gradings-closed-2026-11-27)). The operator asked for it after `tail_breach_intraday`
([pre-registration](pre-registrations/f1_selection/regime/tail_rebound.md)). A fresh second reader
found four blockers; all are folded in.

| Design choice | Default |
|---|---|
| Family | `f1_selection/regime`, beside `tail_breach_intraday`, whose cache and event A it imports |
| Sample | Every SPY session from 1993-01-29; no model is fitted |
| Co-primaries | `A21` (breach) and `B21` (5% fall), excess 21-session total return, Holm m = 2 |
| Statistic | Mean after each episode's first trigger minus the mean over every eligible session |
| Power floor | 10 clusters per arm, the largest at most a third of entries |

How to resume:

1. Run and record: done 2026-11-15.
2. Optional: `python3 -m scripts.study_review tail_rebound --skip-run` for the A/B grading.
3. Forward: refresh with `tail_breach_intraday -- --refresh`, then rerun. Expect `STILL-OPEN` for
   years: 10 forward clusters per arm are needed.

### 2.29 `tail_rebound_etf` — RUN 2026-11-15, every co-primary `NO-EDGE`

The first run on 2026-11-15 printed `NO-EDGE` on `QQQ-A21`, `QQQ-B21`, `SMH-A21` and `SMH-B21`.
After an intraday 2σ VXN breach or a completed 5% fall, neither ETF's next month detectably beat a
usual month, nor SPY's return on the same dates. Seven secondaries print `NO-EDGE` and `SMH-A63`
prints `UNDERPOWERED`. The forward reads print `STILL-OPEN`
([entry](archive/26-profit-factor-review-and-the-tail-studies.md#2026-11-15--tail_rebound_etf-no-rebound-edge-on-qqq-or-smh-either)).
`study_review` graded the 2026-11-27 re-run that day; the verdicts stand ([log](archive/27-trend-overlay-state-map-and-the-mechanical-rules.md#gradings-closed-2026-11-27)). A fresh second reader found two blockers and ten fixes; all
are folded in ([pre-registration](pre-registrations/f1_selection/regime/tail_rebound_etf.md)).

| Design choice | Default |
|---|---|
| Family | `f1_selection/regime`, importing `tail_rebound` unchanged |
| Data | yfinance QQQ, SMH and `^VXN` in `backtests/tail_rebound_etf/`, total-return basis |
| Vol for event A | VXN for both ETFs; VIX and 20-session realized vol printed only |
| Co-primaries | `QQQ-A21`, `QQQ-B21`, `SMH-A21`, `SMH-B21`, Holm m = 4 |
| SMH history | Full history primary; the post-2011-12-20 relaunch subset printed only |

How to resume:

1. Run and record: done 2026-11-15.
2. Optional: `python3 -m scripts.study_review tail_rebound_etf --skip-run` for the A/B grading.
3. Forward: refresh with this module's `--refresh` and `tail_breach_intraday -- --refresh`, then
   rerun. Expect `STILL-OPEN` for years.

### 2.30 `focus_list` — RUN 2026-11-15, v4 `FOCUS-BEATS-CARD`, v3 `NULL`; forward `STILL-OPEN`

The operator wants to trade only a fixed watchlist: semis, AI, GLD, QQQ and two traditional
names. [`focus_list`](pre-registrations/f1_selection/benchmark/focus_list.md) tests that list
against the card's own top three on the same dates and against random picks. The first run
printed `FOCUS-BEATS-CARD` on v4 and `NULL` on the v3 replication. Nothing ships
([entry](archive/26-profit-factor-review-and-the-tail-studies.md#2026-11-15--focus_list-first-run-beats-the-card-on-v4-not-on-v3)).

| Fact, from a counts-only census | Value |
|---|---|
| Watchlist share of live opening trades | 102 of 117 |
| Watchlist positions the card also takes | 244 of 289 |
| Dates on which both arms hold the same picks | 48 of 185 |

The list is close to what the card already takes, so `P1` mostly measures the card's off-list
picks. The in-sample run cannot confirm a list the operator chose after trading it. The forward
read is the test, and it waits for the holdout seal to lift.

How to resume:

1. Build, run on both eras and record: done 2026-11-15.
2. Owed: `python3 -m scripts.study_review focus_list --skip-run` for the A/B grading.
3. Re-run after the next export. 44 pending card picks were dropped before ranking, so the
   in-sample read can move as they close.
4. Forward: one read, at 60 closed forward positions after the seal lifts. Never delete
   `backtests/study_output/focus_list-forward-read.json` once it exists.

`operator_read` ([§2.5](#s2-5)) is still undrafted. The journal now holds 59 mapped closes,
above its 30 to 50 gate.

### 2.31 `state_map` — RUN 2026-11-21, Q2 `COINCIDENT`, Q3 `NULL`; forward read `STILL-OPEN`

No market state warned before an 8% SPY fall in 2016–2026, and SPY did not keep falling once
the bear or extreme-vol state printed. Nothing ships
([entry](archive/27-trend-overlay-state-map-and-the-mechanical-rules.md#2026-11-21--state_map-no-market-state-warned-before-a-top),
[pre-registration](pre-registrations/f1_selection/regime/state_map.md),
[record](study-results/f1_selection/regime/state_map.md)). `study_review` graded it on
2026-11-21 with no disagreement on a printed verdict, and re-graded the report with Q4 and
the post-hoc table the same day with the same result. Q4 printed `DESCRIPTIVE` after the fetch
of 2026-11-21 and decides nothing. The forward read is `STILL-OPEN`.

| Open item | State |
|---|---|
| Q4 fetch | DONE 2026-11-21: 12 contracts fetched, 39 of 39 onsets priced, none refused |
| `TURN-ON` table | registered table vacuous by construction; post-hoc all-sessions table added 2026-11-21 at the operator's go-ahead (item 19) |
| Forward read | 0 closed episodes against a floor of 10; the current sell-off is excluded |

How to resume:

1. Run, record and grade: done 2026-11-21.
2. Q4: done 2026-11-21. `fetch_state_map_legs.py` fetched 12 SPY puts in two rounds and the
   re-run is filed as `state_map-v4-20261121c.txt`. Q4 is descriptive and decides nothing.
3. `TURN-ON`: decided 2026-11-21. The post-hoc table is built and printed, descriptive only
   (re-run filed as `state_map-v4-20261121b.txt`).
4. Forward: expect `STILL-OPEN` for years. The first forward run that prints another word is the
   verdict of record.

### 2.32 `signal_call_calendar` — DONE 2026-11-21: `NULL` on both arms (era v4), forward `STILL-OPEN`

The study was registered, built and run on 2026-11-21. K-BEAR and K-EVOL both print `NULL`
(selection fragile, PBO 0.334), and neither beat the same calendar opened on a calm day. With the
put spread in `state_map` Q4, this signal set has had two structures and neither pays; no third
without a new pre-registered reason. See the
[entry in current.md](archive/27-trend-overlay-state-map-and-the-mechanical-rules.md#2026-11-21--signal_call_calendar-no-edge-after-a-bear-or-extreme-vol-signal)
and the [record](study-results/f1_selection/regime/signal_call_calendar.md). The plan text below
is kept as written.


The operator asked on 2026-11-21 whether an out-of-the-money call calendar pays after a bear
signal. Nothing has tested it. This item is the plan for a new session to execute. The name is a
placeholder until the registration is written.

**Question.** After a mechanical BEAR or extreme-vol signal, does a SPY call calendar make money,
and does it make more than the same calendar opened on a calm day?

**Why it is worth one study.** Near-dated options are rich after the signal, and a calendar sells
them. Its loss is capped at the debit. The put spread on the same signals showed no edge
(`state_map` Q4). Against it: `tail_rebound` found no rebound edge, and the earnings calendar's
edge was the bid-ask spread.

**What the operator has already seen.** List all of these in the registration's plan-time section.

- `state_map` Q2, Q3, Q4 and the post-hoc turn-on table, all on these same signals.
- `selloff_put_diagonal`: the package paid on 9 triggers and did not beat calm weeks.
- `tail_rebound` and `tail_rebound_etf`: no rebound edge.
- The 2026-11-21 peek at the current sell-off.
- The idea came after the put-spread result, so it is a second structure tried on one signal set.

| Design choice | Default |
|---|---|
| Family | `f1_selection/regime`, beside `state_map` |
| Signals | `state_map` Q3 onsets, imported: `S-BEAR` and `S-EVOL`, 10-session re-arm |
| Entry | The close one session after the signal, every leg at the closing mid |
| Window | Signals from 2022-02-01 to 2026-09-22; no close after 2026-09-22 is read |
| Short leg | Listed call nearest 30 DTE, at least 21 |
| Long leg | Same strike, listed expiry nearest 60 DTE; 90 DTE printed as a parameter |
| Strike | Listed strike nearest spot × 1.03; 1.05 and 1.00 printed as parameters |
| Exit | Closing mid after 21 sessions; 5 and 10 printed |
| Cost | $0.65 per contract per leg-side, slippage 0 |
| Control | The same calendar on calm days, `selloff_put_diagonal.calm_days` |
| Statistic | Mean R on signal entries, and that mean minus the calm-day mean |
| Unit | Calendar-month clusters; floor 10 per cell, else `UNDERPOWERED` |
| Family size | Holm m = 2: `S-EVOL` and `S-BEAR` at the headline cell |
| Overfitting | PBO over every printed cell; veto above 0.50 |
| Forward | Opens 2026-11-21, one shot; the current sell-off is excluded |

**Verdict words to fix before any outcome.** The first row that matches is the verdict.

| Word | Condition |
|---|---|
| `UNDERPOWERED` | Fewer than 10 month clusters |
| `CALENDAR-PAYS` | Mean R interval above 0, gain over calm days above 0, Holm p under 0.05, PBO at most 0.50 |
| `PAYS-NOT-SIGNAL` | Mean R interval above 0, gain over calm days not above 0 |
| `CONTRARY` | Mean R interval below 0 |
| `NULL` | Anything else |

**Printed only, no verdict.**

- MFE, MAE and exit capture on the daily mark path.
- R split by the sign of SPY's return over the hold. This shows whether the trade needs a rebound.
- R split by VIX above or below VIX3M at entry.

**Out of scope.** The operator's view that puts pay intraday cannot be tested here. Every price is
a daily close.

**Reuse.**

- `state_map.py`: `onsets`, `q4_select`, `q4_trades`, `q4_fetch_list` and `q4_price` are the
  pattern for the trade list, the fetch list and the pricing.
- The backtest's shared `entry_day_fill`, `junk_day_mark` and `_defined_risk_bounds`. Never
  re-derive a price rule. A debit priced to a credit is refused.
- `fetch_state_map_legs.py` is the collector to copy.
- `lib/pbo.py`, `holm` from `ticker_class.py`, `lib/ruin_walk.py::wilson`.

**Fetch size.** The estimate is about 700 contracts. Count it from the code before starting.
Unlisted strikes will move it.

| Entries | Count | Contracts each | Contracts |
|---|---|---|---|
| Signals | 39 | 2 strikes × 3 expiries | about 234 |
| Calm weeks | about 150 | 3 expiries at the headline strike | about 450 |

How to resume:

1. Draft the registration from this item on the fixed template. Compute no outcome.
2. Give it to a fresh second reader before the first outcome and before the commit.
3. Build the study and its tests on synthetic data only. Have the build reviewed for lookahead.
4. Fold build-time readings into the registration as `Resolved at build (date)` before the run.
5. Write the collector and fetch under `caffeinate -i`. Check for another writer first.
6. Push the caches once with `backup_research_caches.py push`.
7. Run, grade with `python3 -m scripts.study_review <name>`, and write the entry in `current.md`.
8. Add the catalog entry, the study-map row and the README row.

Three traps from 2026-11-21:

- A permission check denied a subagent's shell edit to a frozen registration. The operator had to
  approve it. Ask before editing one.
- The collector's other-writer guard matches its own launch line when the shell command names the
  script. Launch it from a Python heredoc.
- The price cache for SPY reaches 2026-11-20. Calm weeks need closes through the exit date.

<a id="s3"></a>
### 2.33 `ticker_regime_move` — RUN 2026-11-27: D `UNDERPOWERED`, S `NULL`; forward `STILL-OPEN`

The study was registered, built and run on 2026-11-27. The per-ticker regime label almost
always restates the ticker's own trend flag, so the direction test cannot be graded. The vol
tag misses the family bar. See the
[entry in current.md](archive/27-trend-overlay-state-map-and-the-mechanical-rules.md#2026-11-27--ticker_regime_move-the-per-ticker-regime-label-restates-the-trend-flag)
and the [record](study-results/f1_selection/regime/ticker_regime_move.md).

Open:

- The forward read. It needs LIVE labels after 2026-11-27, and S needs 12 blocks, about a year.
- `study_review` graded the v4 report on 2026-11-27. The graders agree on every word; see the
  disagreement log in the current.md entry.
- To be tested, not registered: does the E-VOL tag mark larger moves on LIVE labels? S's own
  interval on v4 sat just above zero, and v3 did not replicate it.

### 2.34 Partial bars still enter the option cache from the journal — OPEN, filed 2026-11-27

The backtest no longer prices a partial session bar (commit 49ea5c9). The journal's greeks
fetch still runs intraday and writes into the same cache folder. The studies read that cache
directly, without the 16:15 ET cutoff. So a study and the backtest can disagree on a contract
the journal touched mid-session. On 2026-11-27, 3,744 files were stripped by hand; see the
[entry](archive/27-trend-overlay-state-map-and-the-mechanical-rules.md#2026-11-27--re-price-partial-bar-strip-and-the-full-suite-on-the-unsealed-dates).

Two fixes, either one closes it:

- The journal strips the partial bar before it writes, and keeps the intraday row in memory.
  This is a production-tier change.
- The study readers apply `history.bar_cutoff`. `harness.py` is frozen, so this route cannot
  cover every reader.

Until then, a study gate failing on marks after a journal run points here first.

### 2.35 The proxy's stale check misses a nearer strike — OPEN, filed 2026-11-27

`--reprice-stale` re-prices a finished proxy row only when a leg file the row already holds
changes. A substituted leg is chosen from the strikes that are fresh at pricing time. A later
fetch can fill a nearer strike, and the stored row then disagrees with any rebuild. Three rows
needed a forced `--redo` on 2026-11-27: MU 08-14, MU 09-15 and AMZN 11-25. The study gates
(`narrow_to_fit` GN3, `exit_mark_clock` G-REPRO) caught all three.

The fix is to watch every strike the substitution walk could pick, not only the chosen one.

### 2.36 The FOMC minutes calendar needs a top-up every six weeks — standing, filed 2026-11-27

Minutes dates are entered only once released. `macro_event_study` refuses with `G0 REFUSAL`
when the book outruns the last entry. On 2026-11-27 the Sep and Oct 2026 minutes (Oct 7,
Nov 18) were added from the Fed's calendar pages. The next ones fall about 2026-12-30.

The 2026-12-25 suite run met this refusal, as expected: the book now reaches 2026-12-22 and
the December minutes are not out.

<a id="s2-37"></a>
### 2.37 The stale-cache watcher cannot read a one-digit hour — OPEN, filed 2026-12-26

**The watcher that re-prices a finished row after its cache changes skips most rows.** Sheets
hands back `created_datetime` as `2026-11-27 6:19:25`. `parse_created`
(`scripts/backtest/shared/identity.py`) returns `None` for an hour without a leading zero, and
`cache_changed_keys` then skips the row.

| Export, 2026-12-26 | Rows | Unreadable `created_datetime` |
|---|---|---|
| `BacktestResults` | 1,337 | 228 |
| `BacktestProxy` | 2,356 | 2,217 |

Found on the 2026-12-25 suite run: `narrow_to_fit` GN3 failed on MSFT 11-03 and MU 11-11,
whose leg files were rewritten after the rows were written. Neither row was flagged.

- **The fix is small.** Parse the stamp with a format that accepts a one-digit hour.
- **The fix has a cost, so it waits for the operator.** A re-priced finished row rewrites
  `daily_price_csv`, and MFE and MAE scan the whole mark grid, past the data end. On MU 11-11
  the rebuilt tail holds `0.0000` marks and would move MAE from -3,497.5 to -4,707.5.
  Bounding MFE and MAE at the data end first is cleaner, and it changes stored columns across
  the book.
- A subagent replayed the results tab with the stamp read correctly: 13 more rows count as
  changed and 9 would be replaced. None changes its exit or its P&L. The proxy tab was not
  replayed.

<a id="s2-38"></a>
### 2.38 An open row is re-priced on today's nearest expiry — OPEN, filed 2026-12-26

**A re-priced open row can be rebuilt on a different contract and then kept as stale.** When
the play text names no expiry, the backtest takes the nearest cached one. `pin_stored_expiry`
holds the stored expiry for finished rows only (`scripts/backtest/core.py`). For an open row a
later fetch can change the answer.

One row shows it, GLD 2026-08-11 (bull call spread, 400/420):

| Build | Expiry | Exit | P&L | Data end |
|---|---|---|---|---|
| Stored row | 2027-01-15 | `cap_open` | -530.1 | 2026-10-20 |
| Production re-price today | 2027-02-19 | `cap_open` | -425.1 | 2026-10-20 |
| Stored legs, cache as it stands | 2027-01-15 | `stop_loss` | -776.6 | 2026-11-20 |

The re-price saw the same data end and exit on the February contract, so it kept the old row.
The stored row is stale: on its own legs it is a stop-loss, $246 worse.

- **Fix: pin the stored expiry for open rows too,** then re-price. In a replay of the 198 open
  rows since 2026-01-01, only this row is then replaced. Check `proxy.py` for the same gap.
- **Do not use `--redo` on this date.** It does not pin, so it would store the February
  contract.

<a id="s2-39"></a>
### 2.39 The daily loop stops re-pricing an open row after 45 days — OPEN, filed 2026-12-26

**An open row can stay inside its path window for 120 days, and the loop looks back 45.**
`scripts/daily_loop.sh` sets `START` to today minus 45 days and passes it to both writers. Only
plays dated from `START` are candidates for a re-price. On 2026-12-26, 70 open results rows
were older than the cutoff, and 34 of those were still inside their window.

A second gap sits beside it. `--cache-only` skips the forward-stale check, so a leg whose file
ends early is never refetched on a cache-only run. Two rows carry such a leg:

| Row | Lagging leg | Its file ends | Other leg ends |
|---|---|---|---|
| AMZN 2026-08-19 | 285C | 2026-10-20 | 2026-12-24 |
| AMD 2026-08-20 | 470C | 2026-09-22 | 2026-11-25 |

- **On 2026-12-26 a cache-only re-price from 2026-01-01 was run by hand.** `hedge_structure`
  R2 then passed. The count of rows it replaced:

  | Tab | Rows checked | Replaced |
  |---|---|---|
  | `BacktestResults` | 216 | 7 |
  | `BacktestProxy` | 90 | 4 |

- **Still owed:** fetch the lagging legs of the two rows above, then re-price. A run from
  2026-08-19 without `--cache-only` does it and queues about 115 contracts.
- **The loop fix is the operator's:** a wider default `START`, or a separate pass over every
  open row whatever its date.

<a id="s2-40"></a>
### 2.40 `narrow_to_fit` GN3 compares marks past the data end — OPEN, filed 2026-12-26

**GN3 fails on rows whose entry, exit and P&L all reproduce.** It compares the whole
`daily_price_csv` string. Past `path_data_end` a stored row carries its last mark forward, and
a rebuild on a longer cache does not. MSFT 2026-11-03 and MU 2026-11-11 fail this way, from
mark 17 and mark 11.

The gate failed on the 2026-12-25 suite run and again after the re-price, on five rows:

| Row | Cause | Filed |
|---|---|---|
| GLD 2026-08-11 | stale row, other expiry re-priced | [§2.38](#s2-38) |
| AMZN 2026-08-19, AMD 2026-08-20 | one leg's file ends early | [§2.39](#s2-39) |
| MSFT 2026-11-03, MU 2026-11-11 | marks differ only past the data end | this item |

- **Proposed:** compare marks up to `path_data_end`, and also require the same
  `path_data_end`, `path_status` and exit. Without the second clause GLD would pass, because
  its first differing mark sits just past its stored end.
- **This needs a ruling.** The registration says "daily marks" with no limit, so the change is
  a dated `Resolved at build` note in
  [`narrow_to_fit.md`](pre-registrations/f4_deployment/narrow_to_fit.md), not a silent edit.
- Until then `narrow_to_fit` exits non-zero. A failed run deletes `narrow_to_fit-latest.txt`,
  so the dashboard shows the study as never run. The 2026-11-28 report is kept in
  `backtests/run_logs/suite-20261225/before/`.

## 3. Standing rules — settled, do not re-open

One line each, with the evidence.

**Selection and scoring**

- Trigger-gated entry is LATE-ENTRY; E2's census gap was the day-0 move, not
  the text ([`trigger_entry`](study-results/f1_selection/signal/trigger_entry.md)).
- The day-X / ±Y% / ±$Z exit formula is `staged_exit` and it is null; do not
  re-register it under a days or DTE anchor
  ([record](study-results/f2_management/staged_exit.md)).
- Walk-forward exit selection on account-level drawdown is UNDERPOWERED on
  PRIMARY and NULL where powered; do not re-register `exit_drawdown`'s arms on
  these dates ([record](study-results/f2_management/exit_drawdown.md)).
- No further text study (§1).
- `score_total` is decision-irrelevant; selection is structure × regime × entry
  geometry ([`deployment-evidence.md`](deployment-evidence.md#why-the-tiers)).
- The ML/selection search is closed; re-open on new columns only, tested within
  structure ([`ml_combination`](study-results/f1_selection/signal/ml_combination.md)).
- `bear_call_spread` is intake-vetoed; bear debit is selection-vetoed at
  [§1](../docs/deployment-rules.md#s1) and lives in the
  [§4](../docs/deployment-rules.md#s4) sleeve only
  ([archive/14](archive/14-volume-signal-demotion-and-audit.md#2026-08-13--bear_put-demotion-mechanism-chosen-card-level-selection-veto-14-hedge-sleeve-carved-out)).

**Populations and pricing**

- v3 and v4 rows are never pooled; the score scales differ
  ([glossary](glossary.md)).
- Real and tweak pricing tiers only; filter legacy `bs` rows by `proxy_method`.
- Studies are era-scoped and the bare export filename names no population;
  `lib/era.py` is the single encoding
  ([archive/15](archive/15-era-scoping-suite-repair-and-selection-order.md)).
- `exit_basis` is readable on v4, not v3, and never for a REPLAY question.
  Classify replay by unreachable exit reasons in `lib/replay_basis.py`;
  `lib/basis_audit.py` reports coherence and never gates (§0c,
  [archive/18](archive/18-hedge-programme-exit-basis-and-text-loop.md#2026-09-02--exit_basis-re-measured-the-ban-was-right-for-v3-and-wrong-for-v4-the-proxy-half-never-wrote-at-all)).
- `hedge_portfolio`'s registration describes the `real` stratum, not the
  ratified `all` book
  ([pre-registration](pre-registrations/f5_hedging/hedge_portfolio.md)).

**Vocabulary and process**

- ARM labels are study-local; always qualify with the study, and look labels up
  in [`arm-index.md`](arm-index.md)
  ([archive/17](archive/17-v4-refresh-bear-deploy-and-vocabulary.md#2026-08-24-docs--arm-labels-are-study-local-and-stay-single-letters-researcharm-indexmd-indexes-every-one-by-study)).
- A rollback trigger with no recorded census has not been checked. It is not
  "not met" until the numbers say so (§2.6).
- `study_review … --dry-run` CLOBBERS review artifacts; never use it as a
  read-only check
  ([archive/17](archive/17-v4-refresh-bear-deploy-and-vocabulary.md#2026-08-24--pre-registrations-consolidated-to-one-template-study_review-dry-run-clobbered-two-reviews-artifacts)).
- Never hardcode a figure off one export, in code or in report prose
  ([archive/17](archive/17-v4-refresh-bear-deploy-and-vocabulary.md#2026-08-24-late--bear_deploy-registered-and-graded-pick-line-pulled-sleeve-relabelled-operator-policy-far-otm-prohibition-retained)).
