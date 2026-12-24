# Architecture reference

Detailed per-file responsibilities, data contracts, and resume/idempotency semantics.
`CLAUDE.md` keeps only the compact map — **read the relevant section here before editing
`lib/` or `scripts/` code**, and keep this file in sync when responsibilities move.

Sections: File layout · Research tier (studies) · Daily trade journal · Command variants (incl. local-only prompt evaluation runs) ·
Analysis pipeline data contract.

## File layout (detailed)

```
lib/                        ← shared modules, imported by scripts, never run directly
  barchart/                 ← Barchart scrapers + feed parsers ONLY (scrape/parse, no logic).
                              `from lib.barchart import BarchartSession` re-exported from __init__
    session.py              — BarchartSession (Playwright login + CSV download). Also holds the
                              feed-interception fetchers: fetch_history_fast (ONE page navigation
                              captures the authenticated historical feed, later contracts re-issue
                              it with `symbol=` swapped — no per-contract page load) and
                              fetch_options_overview_history (IV history)
    options.py              — per-contract historical option prices (price-history URL + parse,
                              mark-to-mid)
    iv_history.py           — pure URL builder + feed-row parser for the options-overview IV
                              history (daily IV / IV rank / IV percentile, up to ~2yr)
    underlying.py           — underlying-stock price-history URL builder (reuses the option
                              price-history feed + options.parse_history_series)
    corporate_actions.py    — corporate-actions (earnings/dividend) feed URL + JSON parser
  parsing.py                — `to_float`: the single Barchart numeric-cell parser (strips , $ %
                              and sentinels); imported across barchart/, flow_summary, backtest
  baseline.py               — market-level daily baseline: per-date aggregate row schema,
                              staleness-aware trailing window, percentile context markdown
                              (pure; tab I/O in scripts/build_baseline.py)
  iv_history.py             — per-ticker IV-percentile enrichment (pure; consumes
                              lib/barchart/iv_history.py, kept OUT of the barchart package).
                              `IV_ENRICH_COLUMNS`/`IV_MARKER_COLUMN` = the iv/iv_rank/iv_pct +
                              `iv_pct_enriched_on` columns appended to the compiled flow file.
                              `as_of_iv_cells_with_status` picks a ticker's values AS OF trade
                              date D (most-recent on/before, staleness-windowed; rank/pct as
                              decimals, iv in points) plus WHY: ok | stale_fallback |
                              out_of_window | empty_series | fetch_error → `iv_pct_status`
                              (`out_of_window` = the feed's ~2yr window, measured from the RUN
                              date, starts after D — that date's IVpct is gone for good).
                              `iv_pct_from_flow_rows` / `iv_coverage_from_flow_rows` read the
                              enrichment back off the rows for the analysis
  csv_utils.py              — parse_csv (strips Barchart footer)
  counterpart_iv.py         — pure logic for the IV-spread counterpart fetch: which missing legs
                              to fetch (`needed_counterparts`), the per-date sidecar schema/name,
                              and the `build_iv_lookup` the rollup folds in. Shared by
                              scripts/collector/daily/fetch_counterpart_iv.py (producer) and
                              lib/flow_summary/core.py (consumer) so keys + IV units agree
  price_catalyst.py         — pure logic for the price/earnings-catalyst enrichment grounding
                              the two pipeline-computed Step-5 score components: column
                              constants, `as_of_price_cells`/`as_of_earnings_cells` pickers
                              (NO LOOK-AHEAD: only bars/events on/before D), read-back reader,
                              and the `score_price`/`score_catalyst` scorers keyed off each
                              play's `key_level`/`direction`. I/O in fetch_price_catalyst.py
  structure_names.py        — the ONE canonicalisation of the structure name a play's text uses
                              (models write "bear put debit spread" etc., which the downstream
                              substring matchers don't key on — the silent-wrong case priced a
                              vertical as its naked long leg). Called by BOTH
                              scripts/backtest/classify.py and the journal's mapping play parser,
                              so backtest and live match can never disagree about a play's name
  mech_regime.py            — mechanical market-regime label (`mech_cell`), a pure function of
                              signal date + the frozen SPY/VIX table
  regime_watch.py           — pure logic for `scripts/regime_watch.py`, a daily REPORT (no tier, sizing or
                              exit reads it): BEAR streak from the mech table + SPY/IWM vs 200d SMA, HYG/IEF
                              20d, VIX >= 20 -> CONFIRMED / WATCH / CLEAR. Thresholds UNVALIDATED (exploratory
                              2026-10-21; pre-registration pending). Causal for `--as-of`; drops partial bars
  drive_client.py           — DriveClient, StorageClient protocol, file naming helpers
  sheets_client.py          — read/write Google Sheets tabs; `_get_spreadsheet(id)` targets the
                              journal workbook, `_ensure_tab(min_cols=)` sizes new tabs,
                              `RetryingHTTPClient` absorbs Google's transient 5xx/429

scripts/                    ← entry points, each maps to a workflow step
  collector/daily/scrape_flow.py — scrape barchart → Drive; live (--mode) or historical (--date/--start)
  regime_watch.py           — `make regime-watch [ARGS="--as-of D --json"]`: yfinance SPY/IWM/HYG/IEF/^VIX/^VIX3M +
                              the frozen mech label -> checklist table + status; appends one deduped row per date
                              to backtests/regime_watch/history.csv. Non-fatal step 1b of daily_loop.sh.
                              `--backfill N` replays the last N sessions causally into that file
  compile_flow.py           — compile a day's hourly etfs-flow + stocks-flow snapshots into one
                              deduped CSV per type (trade-identity dedup) →
                              {prefix}-{YYYYMMDD}-compiled.csv in Drive. NOTE: a compile re-run
                              regenerates the file and DROPS every enrichment column; the next
                              enrichment --backfill restores them. Leaves STALE snapshots out
                              (the prior session's tape under today's date) and, under
                              --skip-existing, will not compile a session that is still open
                              — see §The wrong-compile trap
  gc_flow.py                — garbage-collect raw snapshots: re-verifies every raw trade is in
                              the compiled file, then trashes the raws (recoverable). --all
                              sweeps all compiled dates. Daily after compile (GitHub Actions).
                              A STALE snapshot is trashed first, on its own evidence, with or
                              without a compiled file.
                              Second pass, for the unusual sections (nothing compiles those):
                              keeps the day's RICHEST snapshot and trashes the extras —
                              a thinning pass, no coverage proof; --skip-unusual turns it off
  build_baseline.py         — one market-level aggregate row per trading date (lib/baseline.py)
                              → BaselineDaily tab. Idempotent by date; --backfill self-heals
  backfill_mech_cell.py     — fill `mech_cell` on analysis rows that predate the column or were
                              written with a missing/stale SPY/VIX table. Writes ONLY that
                              column (add_or_update_column). A stored label that no longer
                              reproduces is KEPT and logged as DRIFT (exit 2), never silently
                              replaced, unless --force. Needs a fresh table — `make mech-regime`
                              refreshes it. Daily after compile via Actions
  align_tab_headers.py      — realign an analysis tab's header row with config.ROW_COLUMNS
                              (append_rows writes POSITIONALLY, so a short header mislabels
                              every later column). Repairs only when drifted columns are empty
                              or are schema columns in the wrong position; else aborts that tab
                              untouched. --dry-run first
  collector/daily/enrich_oi.py    — for every distinct contract in a day's compiled flow file, scrape
                              the per-contract price-history (fetch_history_fast) and APPEND:
                              `oi_d`, `oi_prev` (last trading day before D), `oi_change`
                              (open-confirmation signal), `vol_d`, EOD-settlement greeks
                              `eod_iv`/`eod_delta`/`eod_gamma`/`eod_vega` (prefixed to
                              distinguish from the intraday snapshot greeks), `oi_enriched_on`
                              (provenance + resume marker). NO separate cache — the compiled
                              file on Drive is the only store; checkpointed back every 50
                              contracts + on exit (incl. interrupt). Resume is per-contract via
                              the marker (empty results marked attempted); --force clears.
                              D vs D-1, so the newest compiled date is enriched the same evening
  collector/daily/fetch_iv_percentile.py
                            — for every distinct TICKER in a compiled flow file, scrape a small
                              window of its Barchart IV history around D and APPEND the
                              lib/iv_history.py columns (above). Same enrich-in-place /
                              checkpoint-every-50 / per-ticker-marker / --force pattern as
                              enrich_oi (the latest date is enriched too).
                              Prints a DEPTH EXHAUSTED banner when `out_of_window` covers more
                              than DEPTH_EXHAUSTED_SHARE of a date's pending tickers. Needs
                              BARCHART_EMAIL/PASSWORD. One-shot backfill: `make
                              fetch-iv-percentile-all`
  collector/daily/fetch_counterpart_iv.py
                            — the paper-faithful IV spread needs a matched call+put at the same
                              (strike, expiration); traded flow almost never carries both legs.
                              For each single-sided in-window (10–60 DTE) (strike, expiry),
                              scrape the MISSING opposite leg's history and store its settlement
                              IV/OI/volume/delta as-of D in a per-date Drive sidecar
                              `counterpart-iv-{YYYYMMDD}.csv` (lib/counterpart_iv.COUNTERPART_COLUMNS;
                              IV in points; `price` = day-D mark for the paper's min-price
                              filter). Paper filters applied at consumption (build_iv_lookup):
                              IV in [3, 200] pts, OI > 0, price ≥ $0.125 when known; sub-$5
                              underlyings skipped at selection. Idempotent via `fetched_on`;
                              --force clears. Date-keyed so backtest and live share one path
  collector/daily/fetch_price_catalyst.py
                            — per TICKER, scrape underlying price history + earnings feed, pick
                              as-of-D cells (no look-ahead; yfinance forward-earnings fallback
                              only near-live) and APPEND the price/earnings columns. Same
                              checkpoint/resume/--force pattern (marker:
                              `price_catalyst_enriched_on`). Feeds score_price/score_catalyst.
                              `make price-catalyst` wraps it
  collector/history/fetch_underlying_ohlc.py
                            — underlying stock OHLC cache for studies that need real bars →
                              backtests/underlying_ohlc_cache/. Date flags select TICKERS and
                              drive the coverage gate; they do not window the feed.
                              Split-adjusted tickers land in rescaled_tickers.txt (a basis
                              warning — % moves stay valid, $ moves are withheld)
  collector/history/fetch_counterpart_history.py
                            — fetches the opposite-type same-strike mirror of every book entry
                              leg into the SAME backtests/option_history_cache/ under the SAME
                              filename convention, so the existing pricing path reads them with
                              no code change (makes VOL structures priceable). Resumable
                              (--limit N)
  collector/study_legs/f4_deployment/fetch_substitute_legs.py
                            — narrow_to_fit's F3 substitute strikes. Targets come from
                              narrow_to_fit.substitute_targets; fetches go through
                              backtest/shared/history.fetch_option_histories. The cache is
                              the resume state. --dry-run, --limit N, --scope
  collector/study_legs/f3_structure/fetch_structure_sweep_legs.py
                            — structure_sweep's S2 legs (C/B/D/G/S/K/T strikes + wings), found by a
                              probe walk, not a guessed grid. DRY-RUN by default; --live, --limit N
  collector/study_legs/f1_selection/fetch_mechanical_baseline_legs.py
                            — mechanical_baseline's rule legs. Targets come from
                              mechanical_baseline.plan; fetches go through
                              backtest/shared/history.fetch_option_histories. --dry-run (offline),
                              --limit N, --scope primary|all. A real fetch exits 3 while another
                              cache writer runs
  collector/study_legs/f1_selection/fetch_selloff_put_diagonal_legs.py
                            — selloff_put_diagonal's package legs, calls and puts. Targets
                              come from selloff_put_diagonal.plan; the writer check and the
                              fetch loop are fetch_mechanical_baseline_legs'. --dry-run
                              (offline), --limit N, --scope primary|all
  analysis_pipeline/        — full pipeline (run via `python3 -m scripts.analysis_pipeline`):
                              fetch → headless engine call (isolated session) → expand to
                              per-ticker rows → append to the engine's tab.
                              · config.py    — ALL user-tunable settings: engine registry
                                (model/method/tab), retries, timeout, fetch defaults, sheet
                                schema, prompt contract
                              · fetch.py     — Drive → markdown: scored rollups, top-N raw
                                trades, cross-section, hedge pressure, baseline, persistence
                              · core.py      — implementation (fetch/analyze/write, engine
                                runners, row expansion, CLI)
                              · __main__.py  — entry point
  backtest.py               — analysis-driven: reads analysis plays → models each as signed legs
                              (`scripts/backtest/legs.py`: `TKR:exp:strike:C|P ±qty` per line,
                              serialized to the `legs` column; fully generic in leg count —
                              single/vertical/ratio/butterfly/condor/box/calendar/diagonal;
                              same-contract legs merged) → per-leg pricing from REAL quotes only
                              (Barchart history → flow reappearance; NO model tier — Black-Scholes
                              abolished 2026-09-23, `bs` in a source list is refused by
                              `simulate.validate_pricing_config`) → netted signed position value → unified P&L
                              `(V−entry_net)/abs(entry_net)` over the path to min(nearest-leg
                              DTE, cap); daily marks clamped to the arbitrage-free range for
                              single-expiration defined-risk structures (`_defined_risk_bounds`)
                              → realized exit + MFE/MAE; per-day series in `daily_price_csv`
                              (docs/backtest-reference.md). Shared internals (analysis load,
                              history fetch, results writer, classify_and_build) in
                              `scripts/backtest/shared/` — imported by core.py and proxy.py,
                              never cross-imported.
                              THE PRICE GRID ORIGIN IS THE WEEKDAY AFTER THE SIGNAL AND NEVER
                              MOVES; every day index (`days_held`/`mfe_day`/`mae_day`/
                              `time_exit_day`/`path_cap_days`) is signal-relative. Moving it
                              would break the FROZEN `backtest_study/lib/harness.py`
                              (`len(marks) == len(_weekday_grid(signal_date, end))`) and the
                              index-0 readers `backtest_study/lib/mtm_curve.py` and
                              `f4_deployment/concurrency_correlation.py`, and would pool two
                              day-index conventions on one tab.
                              What DOES change (robustness review B2, 2026-09-07): a grid day
                              BEFORE `_entry_date` (stamped by
                              `classify.py::_entry_row_from_history`, up to 5 days after the
                              signal) is present but UNPRICED — blank mark, source tag
                              `pre_entry` — so no P&L, MFE/MAE or realized exit can be booked
                              before the fill, and no stale quote is carried backwards into it.
                              It used to carry an old mark forward against an entry struck
                              later, booking excursions and, on ~4% of positions, a realized
                              exit on days the position did not exist. `pct_real_days`/
                              `pct_stale_days` count PRICED days, so pre-entry days leave the
                              denominator. Rows written before the fix may hold pre-entry P&L;
                              a dated `--redo` re-price is the cleanup.
                              Three further pricing rules, all in `simulate.py`: a Barchart mark
                              carried past `simulation.max_price_carry_days` (default 5) is
                              tagged `barchart_stale` and counted in `pct_stale_days` (B3); a
                              zero-bid contract is marked `ask/2`, or 0 when nothing is offered,
                              instead of falling through to its last trade (B5 — a LIQUIDATION
                              rule, and DAILY MARKS ONLY since 2026-09-19); and
                              `simulation.commission_per_contract` +
                              `slippage_frac_of_spread` charge a round trip against the realized
                              columns only — BOTH DEFAULT 0, so the COST TERM alone changes no
                              recorded number (B1); B2/B3/B5 above do, at zero cost, so expect a
                              re-run diff. `pct_stale_days`/`cost_total`/`cost_basis` are appended
                              in that order at the END of `core._KEY_ORDER` and
                              `proxy._PROXY_KEY_ORDER`, so `cost_basis` is the last column on both
                              tabs; the BacktestResults/BacktestProxy tab HEADERS must gain the
                              three before the next append (`align_tab_headers.py --dry-run`).
                              An empty `cost_basis` means the realized columns are GROSS.
                              ENTRY pricing is SIDE-AWARE on a one-sided quote (2026-09-19,
                              `_entry_side_mark`): a leg whose entry-day quote has no bid is
                              filled on the side it trades — BID (0) when sold, ASK when
                              bought — because B5's sign-independent `ask/2` handed a leg
                              being SOLD half the ask as premium RECEIVED. (Since 2026-10-23 the
                              junk rule below owns that case, on the CLOSING quote.) Then a
                              GATE: a structure whose canonical name
                              fixes it as a DEBIT (`classify.DEBIT_STRUCTURES`, off
                              `lib/structure_names.canonical_debit_spreads()`) that prices to
                              `entry_net < 0` is NOT PRICEABLE — refused before
                              `_effective_sim_cfg`, so it can never take the credit profile or
                              be labelled `exit_basis = CREDIT`. `core.py` tallies it as
                              `debit_priced_to_credit`; `proxy.py` writes that into the row's
                              `skip_reason`. Since 2026-09-23 three more entry refusals share
                              that path (`simulate.ENTRY_REFUSALS`): `no_real_entry_price` (a leg
                              with no real price — there is no model to fall back to),
                              `credit_priced_to_debit` (the mirror, off
                              `classify.CREDIT_STRUCTURES`; sizing a mispriced credit on its
                              "premium" oversized TLT 2025-04-04 to 38 contracts), and
                              `non_monotonic_entry_quote` (same-expiry legs priced against strike
                              order). JUNK QUOTES (2026-09-24): `simulate._is_junk_quote` —
                              `bid <= 0`, `ask − bid > mid`, or `ask − bid > 2 × W(bid)` with W the legacy
                              Cboe width table `QUOTE_WIDTH_LIMITS` — is the ONE test for cost, marks and
                              entry. A junk leg-side pays commission only (`cost_basis`
                              `no_spread_<side>`). A junk day marks at its Latest when the
                              contract traded (`barchart_last`), else carries the last good mark
                              (`barchart_stale`), capped by `_zero_bid_mark` when there is no bid.
                              At entry `_junk_entry_fill` sells into no bid at 0, sells at a real
                              bid, fills a bought leg at its mid when it has a bid
                              (`barchart_close_mid_wide`, 2026-10-23) and refuses one with no
                              bid (`junk_entry_quote`).
                              ENTRY WINDOW (operator ruling 2026-10-01): every leg needs a real
                              quote from the signal day to the 5th trading day after it
                              (`simulation.stale_entry_max_trading_days`, default
                              `STALE_ENTRY_MAX_TRADING_DAYS`; null = off). A leg whose first
                              fresh quote is after the anchor's entry day moves the whole entry
                              to that day, and `dte_entry` shrinks with it. A leg whose quotes
                              all precede the signal refuses the play as `stale_leg_at_entry`,
                              the sixth refusal and the first checked (GLD 2026-09-18 had
                              filled a leg off a 08-14 mark). The rule is the pure function
                              `simulate.fresh_entry_date`, called once in `_simulate`, so the
                              real backtest, the proxy and `reprice_targets` share it.
                              ONE CLOCK (operator ruling 2026-10-23): every leg fills at the
                              entry day's CLOSING quote, `simulate.entry_day_fill` — the bid/ask
                              mid when two-sided and clean (`barchart_close_mid`), the junk rule
                              above otherwise (`barchart_close_side`, `barchart_close_mid_wide`).
                              No `Open` print, no
                              `Latest`, no snap carried from an earlier day (`carried_entry_fill`
                              is gone). The entry day is the first day from the anchor's
                              `_entry_date` to the window end on which EVERY leg has a closing
                              quote (`common_entry_day`), else `no_common_entry_day`.
                              `entry_timing` still picks the starting day (`next_open` = the next
                              trading day's close, `signal_eod` = the signal day's close). A
                              bounded structure netting outside `helpers._defined_risk_bounds`
                              is refused `entry_outside_bounds`. Eight refusals in all.
                              `bear_rewrap`, `narrow_to_fit` and `hedge_instrument` import
                              `entry_day_fill` (and `bear_rewrap.entry_date_for` the day
                              picker). Detail: `docs/backtest-reference.md`.
                              `_zero_bid_mark` and `_entry_side_mark` keep their bodies because
                              `backtest_study/f3_structure/bear_rewrap.py` imports both.
                              Per-leg entry greeks (`delta`, `iv`, `entry_leg_detail`) are
                              read off EACH leg's own history row, all-or-nothing into `delta`;
                              `entry_underlying` is the MEDIAN of the legs' `Price~`, never the
                              split-adjusted underlying OHLC cache. `shared/history.py` refuses a
                              fetched history whose `Price~` is >25% off its same-expiry siblings
                              (`underlying_mismatch`) — nothing written, nothing unlinked.
                              Its plan checks BOTH ends of a cached file: the start against
                              the earliest signal date, and the END against `needed_ends`
                              (`plays.build_needed_ends`: path end capped at the last
                              completed weekday). A file >3 sessions short of its end is
                              refetched unless its mtime is on/after that end (final).
                              `shared/unlisted.py` is the NEGATIVE cache beside it:
                              `option_history_cache/_unlisted.jsonl` (see §Cleaning).
                              THE PATH MAY NOT OUTLIVE THE PRICE DATA (2026-09-23). No exit rule
                              fires on a day after the last real quote, and neither does the
                              `exit_fill` deferral. A position still open at that point is marked
                              there — `days_held` and the realized P&L are that day's,
                              `exit_reason` is `cap_open` rather than `expired` — and the row is
                              labelled, never dropped. `simulate._leg_data_end` defines the last
                              real quote for a POSITION as the earliest of its legs' last real
                              sessions, because a spread is only as live as its deadest leg;
                              interior gaps truncate nothing. Two columns report it, appended at
                              the END of both key orders after `exit_fill`: `path_status`
                              (`complete` / `carried` / `open_at_data_end`) and `path_data_end`
                              (the ISO date). Both are BLANK on every row written earlier, which
                              means unknown, not clean — the tab HEADERS must gain the pair
                              before the next append (`align_tab_headers.py --dry-run`). The
                              marked path, MFE/MAE and `pnl_at_cap_pct` still span the whole
                              grid, so a play that exits before its data ends is unchanged.
  backtest/proxy.py         — proxy-backtests plays the real backtest never covered: diffs the
                              analysis tab against BacktestResults (identity =
                              signal_date+ticker+play-prefix), records WHY skipped
                              (`unsupported`/`no_strike`/`no_expiry`/`no_history`/`unpriced`/
                              any of `simulate.ENTRY_REFUSALS`; a `no_history` play that
                              the snap then prices real is relabelled `snap_priced`),
                              then evaluates via a fallback chain — (1) snap legs to nearest
                              listed contract with history (bounded by proxy.max_strike_steps/
                              max_expiry_deviation_days, real-first), (2) direction-only trend
                              verdict, (3) unevaluable. The Black-Scholes rung
                              (`bs_options_hist`) was deleted 2026-09-23; `proxy.bs_fallback: true`
                              is refused — same exit
                              rules as the real backtest → BacktestProxy tab +
                              backtests/proxy_results.csv, idempotent; cache-first, scrapes
                              missing neighbors unless --cache-only
  journal/                  — PRODUCTION tier; steps are numbered sNN_*.py and its
                              helpers live in journal/lib/ (incl. mapping.py::ladder_tier());
                              see §Daily trade journal below
  backtest_study/ · study_review/ · study_map/ · study_charts/
                            — RESEARCH tier; see §Research tier below
  auth_drive.py             — one-time OAuth2 flow for Drive
```

## Sheets transport — what a 503 is and is not

Every Sheets call in this repo goes through `lib/sheets_client.py`, whose gspread client is a
`RetryingHTTPClient`. It exists because Google's Sheets frontend intermittently answers
`503 The service is currently unavailable` under its own load, and without a retry that blip
kills a whole backtest, analysis or journal run — most often on the FIRST call, since every
entry point opens the spreadsheet before doing anything else.

**A 503/500/429 is not an auth problem.** An expired or revoked token comes back as 401/403.
Reading a 503 as "the token needs re-authorising" sends the operator to
`python3 scripts/auth_drive.py` for a fault that fixes itself in seconds; the retry keeps that
mistake off the table by absorbing the transient case and letting the auth case fail fast.

The policy is narrow on purpose, in two directions:

| | Retried | Why |
|---|---|---|
| No HTTP response, 408, 429, 500, 502, 503, 504 | yes | transient — the server, not the request |
| 400, 401, 403, 404 | **no** | bad request, bad token, missing sheet — waiting cannot fix any of them |
| GET, PUT, `values:batchGet` / `values:batchUpdate` / `values:batchClear` / `values/…:clear` | yes | the effect is fixed by the request, so a repeat changes nothing |
| `values:append` | **no** | a repeat could duplicate a row, and AnalysisClaude has no date-level dedup |
| `<id>:batchUpdate` (create tab, insert/delete rows) | **no** | grid mutations are not repeatable |

A transient failure on one of the non-repeatable calls raises, with a log line saying the write
may be partial — check the tab before re-running rather than assuming nothing landed.

Backoff is exponential with full jitter (1s, 2s, 4s, … capped at 32s), 5 attempts, overridable
with `SHEETS_RETRY_ATTEMPTS` / `SHEETS_RETRY_BASE_DELAY`. A `Retry-After` header, which the API
sends with a 429, wins over the computed delay. The final failure re-raises the ORIGINAL
`gspread.APIError`, so the traceback still carries Google's own message.

gspread ships a `BackOffHTTPClient`. It is not used here: it documents itself as not production
ready, retries every verb including `values:append`, and treats some 403s as retryable.

## Pipeline health check — the collection-tier watchdog

`scripts/check_pipeline.py` + `.github/workflows/pipeline-health.yml`.
Answers one question: **did every collection stage actually run, and produce enough?**

It fires on TWO triggers. The primary one is `workflow_run` on all three enrichers
(`Enrich OI`, `Fetch Counterpart IV`, `Backfill Mech Cell`), so the check runs the moment
the night's chain is actually finished rather than at a guessed hour. Those three run in
PARALLEL and which finishes last varies (Fetch Counterpart IV ended 00:28 UTC while Enrich
OI ran to 01:19 on 2026-09-05; the order reversed on 09-03), and Enrich OI alone produces
three of the seven stages — so a `guard` step stands down every completion except the last
one still in flight, by asking the Actions API whether a sibling is queued or in progress.
It does NOT wait: waiting would idle a runner for the hour-plus Enrich OI routinely takes
(4h27m on 2026-09-02). No conclusion gate either — a sibling that FAILED is exactly when
the check is most worth running.

The cron (`45 1 * * 2-6`) is kept as a BACKSTOP, not the normal path: the chain above only
fires when Compile Flow succeeded, so if Compile Flow dies nothing completes and a watchdog
wired only to completions would go silent exactly when it is needed. (GitHub also delays
cron on this repo by hours — observed dispatch 06:26-13:22 UTC — which is the other reason
the chain, not the clock, is the primary trigger.)

### Why it exists

GitHub emails the repo owner when a SCHEDULED WORKFLOW FAILS. That covers a job that ran and
crashed, and nothing else. The gaps it leaves:

- `enrich-oi.yml`, `fetch-counterpart-iv.yml` and `backfill-mech-cell.yml` have **no cron**.
  All three fire on `workflow_run` off Compile Flow, gated on its success. If Compile Flow
  fails or is skipped they never run — and **a job that never ran emails nobody.**
- GitHub silently DROPS scheduled runs under load.
- GitHub DISABLES every schedule in a repo after 60 days with no commits.
- A step exits 0 having done nothing (auth quietly returning empty).

So the checker asserts the EVIDENCE in Drive/Sheets, never an exit status. A gap exits
non-zero, and that failure is the alert. No `continue-on-error`, no `|| true`.

### The two traps it is built around

**The stale-calendar trap.** The obvious "was this a trading session?" source is
`spy-vix-daily.csv` — but Compile Flow WRITES that file. A dead pipeline leaves a stale
calendar, so a checker reading it concludes "no session, nothing expected, all clear"
*precisely when everything is broken*. `sessions_from_yfinance()` therefore queries SPY live
and never reads pipeline output; a failed fetch is `EXIT_UNGROUNDED` (3), never a pass. This
also keeps the repo's no-holiday-table rule (§Daily trade journal, `journal/lib/analysis.py`):
a live SPY bar IS the calendar, and asking SPY alone sidesteps that CSV's known one-legged
holiday rows.

**The GC trap.** `gc_flow.py --last 3` runs inside Compile Flow and TRASHES raw snapshots once
they are verified present in the compiled file. For any past session `snapshots == 0` is the
HEALTHY steady state, so the `flow_present` check accepts a compiled file in their place.
Counting snapshots would fail on every historical date.

### The wrong-compile trap

A compiled file that EXISTS is weak evidence. `compile_flow.py --skip-existing` never revisits
a compiled date, so a wrong file is permanent, and every enricher fills it in without
complaint. Found 2026-12-06, after the watchdog had reported all four dates `ok`:

| Date | What the compiled file held | Cause |
|---|---|---|
| 2026-11-26 | 11-25's trades (500 of 500 rows) | A scrape on a holiday |
| 2026-12-02 | 12-01's trades (475 of 500 rows) | A scrape at 06:56 ET, before the open |
| 2026-12-04 | 12-03's trades | A 04:00 ET scrape, compiled by a cron delivered 13 hours late |
| 2026-11-30 | The session to 12:42 ET only | A 23:08 ET snapshot landed after the compile |

The first three share one cause. Barchart's LIVE flow page shows the previous session's tape
until the next session prints, and the scraper files a snapshot under the date it ran on.
The scraper's own staleness guard (Trap A in `lib/csv_utils.py`) passes such a payload: its
expiries are near-dated and its SPY price is plausible.

Three layers now cover it. All three use one predicate, `lib.csv_utils.stale_snapshot_reason`.

- **`compile_flow.py` leaves stale snapshots out.** A snapshot is stale when it was taken
  before 09:30 ET, or when at least half its trades are already in the newest earlier
  compiled file. A date whose snapshots are all stale compiles to nothing. A snapshot that
  passes can still carry a few of yesterday's rows (one from the first minutes of a
  session); those are dropped row by row with the same identity match.
- **`compile_flow.py --skip-existing` will not compile an open session.** Today's date is
  held until the regular close (`COMPILE_AFTER_ET`). Both callers clear it when on time:
  the Compile Flow cron fires after the close, and the laptop pacemaker compiles after its
  last flow scrape. Only a late-delivered cron that has drifted into the next session is
  held. A hand-run compile
  without the flag is still allowed and logs a warning.
- **`gc_flow.py` trashes a stale snapshot on its own evidence.** It re-reads both sides from
  Drive. Without this the stale rows would fail the subset check forever and keep the
  genuine raws beside them alive. With no compiled file for a date, readers
  (`download_for_date`) fall back to the newest raw snapshot, so a stale one left in a
  holiday folder would still be read as that date's flow. The sweep therefore covers dates
  that have a raw snapshot and no compiled file. Under `--last N` those ride along beside
  the N newest compiled dates and never take one of the N places (`flow_sweep_dates`).

**Known loss.** A stale snapshot is about 95% to 98% a copy of the prior compiled file. The
rest are the prior session's after-close prints, which that session's own snapshots missed
(25 rows on 2026-12-02). Trashing the snapshot drops them. They are recoverable from Drive
trash for about 30 days, and nothing folds them back into the prior date.

The half-share threshold is not a tuning knob, because the two populations do not overlap.
The measurement is in `lib/csv_utils.py` (Trap B):

| What was compared with the prior compiled file | Share of trades in common |
|---|---|
| A genuine day (30 consecutive session pairs to 2026-12-04) | 0.0% |
| The three stale files | 95% to 100% |

The pre-open rule exists for one case the content check cannot see: a prior session that
was never scraped leaves nothing to match.

The watchdog's `compile` stage then asserts the file is the RIGHT one, not merely present
(`_compile_integrity`, gathered in `collect_state`):

- **`STALE`** — at least 2% of the compiled file's trades are the prior compiled date's
  (`COMPILED_PRIOR_SHARE`). The bar is far below the per-snapshot one because a single stale
  snapshot among genuine ones taints well under half the file. Repair: rebuild the file from
  that session's snapshots, or trash it if none are genuine.
- **`PARTIAL`** — live raw snapshots hold trades the compiled file lacks, worth at least 5%
  of the file (`MIN_UNCOMPILED_SHARE`). Repair: re-run `compile_flow.py --date D`, then
  re-enrich. It counts missing TRADES, never snapshots: raws that are fully compiled but not
  yet collected are healthy. Below the floor the stage stays `ok` and its detail names the
  count, because the repair costs a full re-enrichment and a backup scrape that lands after
  the compile adds only a handful of after-close prints.

The late-snapshot case (2026-11-30) is detected, not prevented. Healing it needs a recompile
that keeps the enrichment columns, which does not exist yet. If the morning raws were already
collected, restore them from Drive trash before recompiling, or the recompile will hold only
the late snapshot's rows.

### Structure

Pure verdict logic, I/O in a thin shell — the `align_tab_headers.py::plan()` split, so every
false-alarm case is a plain unit test in `tests/test_check_pipeline.py` with nothing mocked.

- `evaluate(state, stages, sessions) -> [Finding]` — pure; no I/O, no clock.
- `summarise(findings, ...) -> (exit_code, report)` — pure.
- `silence_gap(state, sessions)` — how many newest sessions hold no flow data at all.
- `collect_state(client, stages, sessions)` — all Drive/Sheets I/O; one bounded
  `flow_corpus()` sweep plus one download per (session, prefix).

Coverage is computed live by importing `update_enrich_logs.py`'s `_oi_fields` / `_iv_fields` /
`_price_fields` / `_check_cp`. It deliberately does **not** read the `EnrichLog` tab: nothing
schedules `update_enrich_logs.py`, so that tab is only as fresh as the last manual run —
trusting it would be the stale-state false-all-clear bug all over again. `_price_fields()` was
added for this caller and is **not** written to `EnrichLog` (leaving that tab's schema, and
its hand-anchored spill formula, untouched).

### Config — `config/pipeline-health.yml`

One block per stage: `kind`, `lag_sessions`, `min_complete` (decimal fraction), `prefixes`.
Plus `lookback_sessions`, `max_silence_sessions`, `commit_age_warn_days` and
`chain_complete_utc_hour`.

`lookback_sessions` is **3**. The check runs nightly, so a longer sweep only re-reports gaps
already raised on earlier runs. The trade-off is that a gap AGES OUT of the window after three
sessions instead of nagging — a clean run means "the last 3 sessions are clean", not "the
pipeline is healthy" — and a stage's `lag_sessions` eats into it (a lag-1 stage is judged on 2 of
the 3), so a lag must never be raised to the window size or that stage stops being checked at
all.

`chain_complete_utc_hour` (23) handles the IN-FLIGHT session. Compile Flow fires at 22:30 UTC
on the session it compiles, so before that hour the current day's downstream evidence
legitimately does not exist. `settled_sessions()` drops it, and lag then counts back from the
newest SETTLED session, so an in-flight day never consumes a lagged stage's grace. This costs CI nothing (the chained run lands after midnight UTC,
by which point the newest session is already the previous UTC date); it exists so a hand-run
check during market hours stays quiet instead of teaching the operator to ignore it. Should
the chain ever complete BEFORE 23:00 UTC on the session's own date, that session is reported
not-due rather than missing — a less informative run, never a false alarm.

`lag_sessions` is the false-alarm defence — the newest N sessions of a stage report `not-due`,
never `MISSING`. **No shipped stage uses one.** Lag is counted in SESSIONS, not calendar days, so
a Monday check walks back to Friday rather than into the weekend.

The watchdog does not check the trade journal (removed 2026-10-06). The journal is production
tier, and `journal.yml` fails loudly on its own. `enrich_oi` carried `lag_sessions: 1` until
2026-09-15, on a stale "needs D+1" claim. OI change is D vs D-1 and lands the same evening. The
primary watchdog run chains off Enrich OI's completion, so that lag only left the newest session
permanently unchecked.

### Exit codes

| Code | Meaning |
|---|---|
| 0 | every due stage left its evidence |
| 1 | gaps — **this is the email** |
| 2 | bad config or arguments |
| 3 | could not ground the verdict (yfinance/Drive unreachable) — never a pass |

Failures also emit `::error` annotations, capped at `MAX_ANNOTATIONS` (GitHub renders only 10
per step) with an explicit line naming how many were dropped — a silent truncation would read
as "that was all of it", which is the exact lie this script exists to catch.

### The 60-day trap, and its accepted limit

The checker fails when the newest commit is older than `commit_age_warn_days` (45), giving
~2 weeks of warning before GitHub's 60-day rule disables every schedule here. Actions activity
does NOT reset that clock; only commits do. **Stated limit:** this warns *before* the cutoff
but cannot help *after* it — once the schedules are disabled, this workflow is disabled too.
Recovery is re-enabling them in the Actions tab. An external dead-man's-switch is the only
thing that would survive that, and it was deliberately not built (new secret, new third-party
dependency).

### Secrets

`GOOGLE_OAUTH_TOKEN_JSON_CONTENT`, `GOOGLE_DRIVE_FOLDER_ID`, `GOOGLE_SPREADSHEET_ID`. **Not**
`GOOGLE_SERVICE_ACCOUNT_JSON_CONTENT` — Sheets authenticates with the same OAuth2 token as
Drive (`lib/sheets_client.py::_get_client`), and no Python in this repo reads a
service-account variable, despite several older workflows still passing one.

The workflow installs the FULL `requirements.txt`, not `requirements-compile.txt`: importing
the coverage helpers transitively pulls `playwright` (via `lib/barchart`) and `scipy` (via
`backtest.helpers`) even though this job never scrapes. The pip packages satisfy the imports;
there is deliberately no `playwright install`, since no browser is ever launched.

## Research tier — backtest tuning studies

Never imported by production, never scheduled. Reports land in `backtests/study_output/`
(scratch, gitignored); conclusions in `research/current.md`; metric definitions
in `research/glossary.md`; the replication protocol in
`research/replication-protocol.md`.

**`scripts/backtest_study/`** — run via `python3 -m scripts.backtest_study {list,run}`. The studies
themselves sit in five family folders, `f1_selection/` → `f2_management/` → `f3_structure/` →
`f4_deployment/` → `f5_hedging/` (pick it, manage it, wrap it, fund it, protect it). That is
the same taxonomy `scripts/study_map/catalog.py::FAMILIES` renders onto the dashboard's study
map. The test suite asserts a module's folder equals its catalog `family`. `lib/` holds the shared
substrate: import-only (except `book.py
--validate`) and carries no verdict of its own — see `research/study-map.md` for what each study
in the family folders concluded.

- `run.py` — runner; every report carries a provenance header (git sha + era + input row
  counts). Flags: `--date`, `--dry-run`, `--cache-only` (no scraping), `--redo` (re-evaluate
  frozen rows), `--all`, `--era`. A designed refusal is PROMOTED to `-latest.txt`; a genuine
  failure DELETES it, so a study never has a report that no longer reproduces.
  **Header declarations.** A study that reads market closes or the option cache, not the book
  exports, may declare module-level literals that the runner reads by `ast` (never imports):
  `HEADER_ERA` (a string replacing the era line; its FIRST WORD is the machine-read era token,
  e.g. `none (market closes only)`), `HEADER_INPUTS` (repo-relative paths or globs replacing
  the default input list; a file that is absent prints `MISSING`) and `HEADER_CACHE`
  (`[("SPY", "backtests/option_history_cache/SPY_*.csv")]`; prints file count, newest mtime and
  a hash of the sorted file names, so a grown cache shows in the report). A study declaring
  none of them prints the default header unchanged.
- `lib/era.py` — **which export era a study runs on.** The single encoding; read its module
  docstring before touching any input path.

  A `vN_` prompt bump renames the LIVE Sheets tabs in place, so the bare export name
  `analysis - BacktestResults.csv` does not name a fixed population — it names whatever the
  live tab held when it was exported. On 2026-08-15 a refresh turned four months of v3
  evidence into 14 dates of v4 with no code change: five studies refused on calibration gates
  and fourteen silently promoted reports computed on a 74-row book.

  | era | prefix | detection |
  |---|---|---|
  | `current` (default) | none — the bare exports | whatever `detect_era` reports |
  | `v3` | `analysis - v3_*.csv` | `score_flow` present AND populated |
  | v4 | — | `score_flow` absent (analysis) or present-but-blank (results/proxy) |

  Presence alone is NOT the test: `RESULT_COLUMNS` deliberately keeps `score_flow` /
  `score_dealer` on v4 so loaders keep working, so the results exports carry the column in
  both eras and only the values separate them. A future v5 also lacks a populated
  `score_flow` and would report here as "v4" — add its discriminator at that bump.

  Two designed refusals, inherited by every study from the runner rather than restated per
  module: **exit 3** when the exports are not the era asked for, or disagree with each other
  (a half-finished re-export); **exit 2** when the era holds fewer than `MIN_ERA_DATES` (30)
  distinct signal dates. The floor is a POWER floor — permanently satisfied once an era
  reaches it — not a stored figure that rots on the next refresh. Studies needing more check
  again with their own number (`ml_combination` needs 31 and says so).

  Selected via `STUDY_ERA`, set for a whole run by `run --era v3`. `load_book(check_era=False)`
  is the escape hatch for a caller deliberately mixing eras (`v4_bridge`, and the studies that
  pin a v1/v2 comparison export); it must say why.

  **The holdout seal also lives here.** Every result row on a signal date from `SEAL_START`
  (2026-09-23) on is withheld from research code until the registered unseal read is
  recorded ([`holdout_seal.md`](../research/pre-registrations/f4_deployment/holdout_seal.md)).

  | Piece | What it does |
  |---|---|
  | `load_book(sealed_read=None)` | Drops sealed records before the date floor counts; `diag["seal"]` and one stderr line give the count |
  | `drop_sealed` / `drop_sealed_frame` | The same filter, for a study that opens the exports itself |
  | `SEALED_READERS` | The closed list of named readers, each with its own first date |
  | `SEAL_LIFTED` | `None` while sealed; set in the commit that records the unseal read |
  | `make seal-census` | Rows and priced dates in the sealed window, counts only, against 40 |

  It withholds instead of refusing, because analysis rows enter the exports daily and a
  refusal would stop the whole suite. `tests/test_holdout_seal.py` fails on any study module
  that resolves an export path without the filter or a census-only entry.
- `lib/harness.py` — FROZEN exit-replay engine. Do not edit: every recorded conclusion rests on
  it; changing it invalidates all prior tuning conclusions.
- `lib/book.py` — pooled real+proxy book loader with dedup + the exact-replay calibration gate
  (bs-tier rows excluded by default). Era-scoped: resolves its three exports from `lib/era.py`,
  enforces the era, and applies the date floor. `diag` carries `era`, `n_dates`, `date_range`.
  Each record's `tier` comes from `mapping.ladder_tier()` through the adapter `book_tier`;
  the loader's own port was retired 2026-10-13.
  `--validate` passes `min_dates=0` — the diagnostic's job is to describe whatever book is
  there, including one too thin to study.
- `lib/replay_basis.py` — the one classifier for "does a stored row reproduce under a
  profile". Resolved at build (2026-09-28), three operator rulings on the re-priced book:
  - The stored P&L is net of `cost_total`, so the comparison adds the cost back in
    production's own rounding (`reproduces_pnl`). A row with blank `cost_basis` is compared
    as before.
  - `bounded(t)` cuts a Trade at `path_data_end`, where production's exit scan stops. The
    loader hands studies that cut Trade, so an `open_at_data_end` row stays a `cap_open`
    outcome in every replay. `mtm_curve` reads it through `uncut_grid_len`.
  - A deferred exit fill is its own `deferred_fill` class: kept as an outcome, never
    compared. `no_two_sided` rows are compared as normal.
  `load_book` prints the returned book's `open_at_data_end`, `carried`, deferred and
  `no_two_sided` counts to stderr, so every report that loads the book carries them.
  Resolved at build (2026-10-21), operator ruling on open rows:
  - An `open_at_data_end` row still inside its path window is PENDING, and
    `load_book` drops it by default (`book.is_pending`). It prints a `pending:` line to
    stderr, and `diag["pending"]` holds the counts.
  - The window end is production's `shared/history.py::path_end`: signal plus
    min(nearest leg DTE, path cap). The as-of is the latest `path_data_end` across both
    exports. A window is closed when no weekday session falls after the as-of and on or
    before its end.
  - A closed-window open row stays a `cap_open` outcome at its last mark, as before.
  - `include_pending=True` keeps pending rows, flagged `pending` on each record.
    `adaptive_ladder`, `refuse_floor_forward` and `index_bear_hedge` pass it, because
    their registrations grade open rows themselves.
- `lib/underlying.py` — daily stock bars (real OHLC → `Price~` close-only fallback; the all-legs
  widening harness.py must not get). `lib/underlying_features.py` — as-of-entry price-STATE
  columns (rv20/rv_parkinson/semivar_dn/atr14_pct/eff_ratio/vrp/beta; the OHLC-only two carry
  a smaller denominator — always print `coverage()`).
- `lib/protocol.py` — purged walk-forward, date-clustered CIs, LOO; profit-factor helpers
  (`pf`/`pf_ci_by_date`/`pf_paired_by_date`, date-resampled like every CI here — a PF claim
  must also clear the mean-R criterion, PF is never printed alone).
- `lib/text_corpus.py` — the analysis model's PROSE re-attached to every priced row through
  book.py's own join helpers (imported by identity, never re-implemented): `parse_play`
  inverts the play cell (pinned against `analysis_to_rows`), `split_signal` the tagged
  evidence stream, `text_features` emits the regex-only features that have NO numeric
  counterpart already tested null, `load_corpus` also returns the UNPRICED analysis rows
  by reason (about half of what the model proposes is never priced), and `citation_check`
  re-fetches a date's raw analysis inputs into `backtests/analysis_inputs_cache/` (never
  `audit/`) to score whether cited `[FLOW]` figures exist in the feed. Feeds
  `text_features`, `exit_from_text` and `prompt_eval`.
- `lib/macro_calendar.py` — scheduled macro events (FOMC/minutes/CPI/NFP/PCE) as as-of
  features, from the hand-authored `config/macro-events.yml`; `next_event` is strictly-after
  and refuses past each type's `verified_through` (an unpublished schedule is never "nothing
  ahead"). Event distance keys off the ENTRY session; pre-open vs post-open decides day 0.
- `lib/hedge_criteria.py` — the hedge programme's ONE contribution rule (`hedge_sizing` D2)
  and ONE sizing rule (D3), transcribed from that origin with every threshold and
  tie-break intact, plus `max_drawdown` re-exported from `lib/mtm_curve.py`. Two
  pieces of those rules are callable on their own because a study needs the cut
  without the measurement: `year_tails` (D2's per-year worst quartile, ordered by
  the caller's key) and `sleeve_pick` (the 1-per-day sleeve's chosen row, which
  `hedge_sizing` prices from a stored column and `hedge_structure` replays). Pure
  functions that PRINT NOTHING and own no fraction grid — each study keeps the report
  shape its `research/study-results/` record quotes, and a narrowed grid is a
  registered choice. Pinned by `tests/test_hedge_criteria.py` against a hand-computed
  fixture, the way `lib/harness.py` is pinned by `tests/test_harness_replay.py`.
- `lib/sleeve_synth.py` — the vol-sleeve synthesis layer: straddle/strangle/calendar leg
  building, the strike index, the trade synthesizer, and the correlation/CI helpers that read
  the result. It was `f5_hedging/vol_sleeve.py`'s until that study was deleted on
  2026-09-07, and it moved here byte-identical because `hedge_structure`'s gate `R4` runs it as
  the second side of a row-for-row comparison — a copy inside the study is exactly the copy
  `R4` exists to refuse. DELIBERATE exception to the `lib/` layering rule: it imports pricing
  helpers from `f3_structure/bear_rewrap`, on `lib/live_select.py`'s precedent, and its
  docstring says so. Its `daily()` does NOT defer to `hedge_criteria.daily_series` — that one
  sums only rows carrying a return, this one sums every row of the date, so importing would
  move a number.
- `lib/live_select.py` — the ONE sanctioned research→production import (see account_sim below).

**Two study modules were deleted on 2026-09-07 and their questions live elsewhere.**
`f5_hedging/vol_sleeve.py` was retired into `hedge_structure` gate `R4`, which already
rebuilds its calendar cell in-process; its synthesis layer is `lib/sleeve_synth.py`.
`f5_hedging/hedge_concentration.py` was merged into `f5_hedging/hedge_portfolio.py` as
that module's `--admitted` arm — the same question on the ADMITTED book `account_sim` takes
rather than the whole one, which is why it already imported 32 symbols from it. `main()`
dispatches on `--admitted` before any parser, so each arm keeps its own argparse surface and
its own registered labels, and the arm files its report under `hedge_portfolio-admitted`.
A bare `run hedge_portfolio` runs both arms; `run --all` does too. Verdicts for both deleted
studies are the **DELETED** rows in `research/study-map.md`.

### account_sim

Config-driven and stateless: `config/account-sim.yml` is the whole parameter surface —
capital, risk %, positions/day, the two delta-notional caps, the cap/capital grids, hedge
fraction, dense-episode definition, A2/A3/A5 thresholds, and the compounding arm's
`mark_interval`/`budget_ceiling`. Copy it and pass `--config` to simulate a different account;
there are no per-parameter CLI flags. Nothing under `gates:` — the gates are logic checks with
nothing to configure.

The **capital ladder** prints on every not-feasible primary verdict. That includes the
2026-08-14 blowup-risk label (A1 holds, A3 fails). The trigger reads the verdict string
(`is_not_feasible`) and is never re-derived from A1.

Registered rungs are `grids.capital_ladder` ({25k, 35k, 50k}), and the registered summary line
is unchanged. Each rung also prints its max drawdown and an A3 column. That column is scored
by `a3_no_blowup`, the one body `evaluate()` uses, against the rung's own capital. The A3
summary line beside the registered one is a disclosed addition, not a registered result.

`grids.capital_ladder_posthoc` holds rungs beyond the registered set. It is optional, and an
empty list prints nothing. Those rungs print in their own post-hoc block, labelled as not
pre-registered, and are never merged into the registered list.

The gates are **G2–G5**, and there is deliberately no G1. It was a checksum of the deployed
book line (`220 positions / 90 dates / $63,553`) against constants in
`config/account-sim.yml`; removed 2026-08-15 because those constants fingerprinted ONE export
and so fired on every legitimate data refresh, whose only fix was to re-type them. The
property it stood in for — the FROZEN `lib/harness.py` replay still behaving identically — is
a code property and moved to the pytest suite. The calibration numbers it printed
(`debit_calib`, `n_credit_ungated`, the B1 line) are still reported, in a **BOOK CALIBRATION**
section that renders no verdict; quote them as the provenance of the book, never as evidence
the book is unchanged. The survivors were NOT renumbered — G2–G5 name specific checks in the
pre-registration and in every recorded verdict.

ONE `run account_sim` produces BOTH BASES as two arms of the same run:

- `account_sim-latest.txt` — the FROZEN, pre-registered, path-INDEPENDENT book: the basis
  every recorded conclusion rests on. Still the default report.
- `account_sim-compounding-latest.txt` — the COMPOUNDING sensitivity (`--compounding` alone
  runs just that arm). Re-marks SIZING to realized equity at fixed calendar intervals
  (`mark_interval`): both delta caps scale with marked equity; the per-position risk budget
  scales but is ceilinged by `budget_ceiling`. The arm is a FLAG, not a config file — the
  yml's `compounding:` block only parameterises it. `marked_equity` counts only positions
  CLOSED BEFORE the mark session (open positions are never marked to market) and is a sizing
  number only, so G3 still balances against STARTING capital. Post-hoc: A1–A6 were
  pre-registered against the path-independent sim; A2/A5 DO NOT TRANSFER (their B2 benchmark
  compounds too, so the ratio stops isolating the caps) — the report says so inline. G2–G4
  stay pinned to the frozen basis; G5 runs sighted-vs-blind on BOTH bases and must match on
  each.

Each run exports deployed/skipped positions (incl. the market/ticker/mechanical regime block)
to `account_sim-positions-latest.csv` (compounding arm:
`account_sim-positions-compounding-latest.csv`). ARM H's sleeve rows go to their own file,
`account_sim-sleeve-latest.csv` (compounding arm:
`account_sim-sleeve-compounding-latest.csv`) — one row per sleeve position, so the sleeve can
be read without re-deriving it from the positions CSV. **G5 ENFORCES that selection/sizing
never read an outcome field — keep it passing; it is what makes the sim safe to drive a
live-position agent.** Every ARM gets its own CSV stem; a different `--config` does NOT — it
overwrites the default export (the report records which config produced it), and any
non-default `--config` run also rebuilds `site/account-sim-charts.html` from that arm.

**`--config` and `--era` both overwrite the default artifacts, and neither is undone by
re-running.** A non-default `--config` run and an `--era v3` run each write
`account_sim-latest.txt`, `account_sim-compounding-latest.txt`, both positions CSVs, both
sleeve CSVs, `account_sim-regime-latest.html` and the site chart pages under the SAME stems
the default run uses. The report's provenance header names the config and the era it read, so
a stray file is identifiable — but nothing restores it.

The procedure is: copy the whole set aside first, run the arm, copy the arm's output into its
own evidence folder, restore the default set, then `diff` the restored file against the copy
to prove the restore. Do the diff: a restore nobody checked is not a restore. `ladder_overlay`
follows the same convention — its `--era v3` output is filed as
`ladder_overlay-v3-2026-09-16.txt` and the v4 report put back.

The **disclosure blocks** (added 2026-09-21) print per population, alongside the registered
sections and scored by nothing. Each one carries its own `DISCLOSURE, NOT A CRITERION` header,
and the verdict, the criteria and the capital ladder read none of them:

- **A3 on the mark-to-market basis** — the same book marked on every session it was open, from
  `lib/mtm_curve.py::book_curves` with the `position_dollars` target, beside the realized
  curve A3 is scored on. Prints its own reconciliation: positions matched, stale marks carried
  forward, positions with no usable daily path.
- **Every peak-to-trough drawdown** — DD1…DDn on the realized curve, ranked by depth, listed
  down to 5% of starting capital and capped at 10 rows. Deliberately NOT keyed on the dense
  episodes, because the two large drawdowns straddle the gap between two of them. The run
  REFUSES to print if DD1 and the A3 figure disagree.
- **A1–A6 on all four cells** (R/D × F1/F2) — `print_arms` already returns the four
  simulations and `evaluate()` is pure, so the other three cells are scored without changing
  the verdict, which stays the headline cell's. The block states inline that A2 and A5 are
  ratios against B2, which keeps the one-contract floor on every cell including F2.
- **ARM H across the drawdown windows** — the sleeve's own max drawdown per window, with fills
  and cap refusals, reconciled against the census. A sleeve row is counted into a window by its
  SIGNAL date, and the sleeved run holds a DIFFERENT signal book, because the sleeve spends
  cash and cap headroom.
- **Dollar-stop overshoot and cost coverage** — the stop is checked on daily marks, never
  intraday, so this counts the exits that booked more than the stop and by how much. The cost
  line prints how many taken positions carry a non-blank `cost_total`, so the missing cost
  model is a stated fact rather than an assumption.
- **Capital adequacy** — two cuts, the loaded book and the ladder-eligible candidates,
  from `lib/capital_adequacy.py`.
- **Block bootstrap of the max drawdown** — from `lib/path_bootstrap.py`.

Two pure modules back the last two, both added 2026-09-21, both with no file I/O and no
printing — `account_sim.py` wires them to the real book and prints their `format_block()`
lines itself:

- **`lib/capital_adequacy.py`** — the outcome-blind census. It reads only each play's
  one-contract max loss, never a P&L column, an exit reason, or which plays the walk took, and
  answers "what capital would this book need". The fit test is `cost <= budget + EPS`,
  mirroring `admission()`'s own EPS-tolerant boundary and the same `EPS = 1e-9`.
  - It prints a per-structure cost census and the share of plays one contract of which fits
    2% of capital, at the ladder rungs and at the smallest capital reaching 50/75/90%.
  - TWO cuts: the loaded book (the universe, holding structures the ladder never takes) and
    the ladder-eligible candidates (the population A4 partitions, the deployment-relevant one).
  - Every share is a FLOOR, because the loaded book had already dropped unpriceable and
    model-priced rows, and that drop conditions on post-entry data.
  - It is NOT the capital ladder, which asks an outcome-dependent question about realized
    P&L. The two can disagree.
- **`lib/path_bootstrap.py`** — the noise measurement. `max_drawdown` is a re-export of
  `mtm_curve.max_drawdown`, the same function object A3 calls, never a second implementation,
  and `max_drawdown_fraction` uses A3's own starting-capital denominator.
  - Resampling is a moving/circular block bootstrap (Politis and Romano 1992): block starts
    are drawn uniformly over every row, and a block running past the end wraps to row 0.
  - `lib/forward_drawdown.py`'s `block_bootstrap` is deliberately NOT reused. It resamples
    paired rows off a fixed grid to CI a state-vs-outcome statistic, rather than rebuilding an
    ordered P&L path; only its generic `pctile` helper is borrowed.
  - A block length at or beyond the series length is clamped and taken deterministically at
    row 0, which makes "block length == n" reproduce the realized drawdown exactly. An empty
    series raises rather than returning 0.0.
  - One seed runs every block length, both cells and both populations, so the bands are
    reproducible and CORRELATED — never difference two of them.
  - Three caveats print with the block and must travel with the numbers anywhere else: P&L is
    held as realized, a single max drawdown is a noisy order statistic, and no decision rule
    attaches.

Other arms:

- `--ticker-cap` — a CONFORMANCE read, not an edge arm (operator ruling
  2026-10-06). The per-position cap binds on a ticker's signed open total plus
  the candidate, as `s03_risk.assess` does in production.
  - Same exposure measure (`signed_dn` at entry) and equity basis as the
    other caps. Written independently; the module never imports the journal.
  - ARM R refuses into a new `ticker_delta` bucket. ARM D downsizes to fit the
    ticker total. The ARM H sleeve is admitted on the same rule.
  - A long and a short on one ticker net, so a candidate over the cap alone
    can be admitted. The census prints that as `ticker_netted_in`.
  - `ticker_delta` joins the A4 partition only when the arm is on, so the
    default report stays byte-identical.
  - Own report stem (`account_sim-ticker-cap-latest.txt`, a `CALLER_ARMS`
    entry, no chart pages) and CSVs (`account_sim-positions-ticker-cap-latest.csv`,
    `account_sim-sleeve-ticker-cap-latest.csv`). A `--config` copy run
    directly still writes only those stems.
  - Prints a without-vs-with block per arm cell, refusals by ticker and
    refills, and a TRIAL LEDGER note marking the run as conformance.
- `--structure-universe` — admits proxy debit rows the exact-replay gate withheld (stale
  trailing_stop exports, not unpriceable rows). Widens the CANDIDATE SET only; bs rows stay
  dropped, gates still run on the frozen book; separate artifact
  (`account_sim-positions-structure-latest.csv`).
- `--live-select` — an arm of a different kind: it changes WHO CHOOSES. Selection runs through
  the SHIPPED decision function — `scripts/journal/s06_recommend.py`'s `rank()` then `judge()` —
  instead of account_sim's own tier-order walk, so the simulated decision is the live
  decision and the drift between them is a measured number. Ledger, caps, sizing, and the
  frozen exit replay are unchanged (`live_select.py`; a `ranker` hook on `simulate()` that is
  None on every other path).
  - Both sides read the tier from `mapping.ladder_tier()` since 2026-10-13, so the drift is
    the §3 entry check and the §1.4 hedge carve-out.
  - Own report (`account_sim-live-select-latest.txt`) and CSV; treated as a SINGLE-arm run
    (never files under account_sim's stem, never drags the compounding arm along).
  - G2–G4 stay pinned to the frozen basis; G5 is RE-RUN with the shipped selector in the
    loop; G6 (nothing reaches the ledger that rank() did not clear) runs on the arm. It
    evaluates NO pre-registered criterion — A1–A6 were registered against the frozen
    selector's candidate set and do not transfer.
  - `--live-select-entry-check {ibkr_verified,analysis_only}` — deployment-rules §3 reads the
    short-leg delta in IBKR at order entry and the analysis row does not carry it, so the
    default joins the book row's measured delta; the other supplies nothing. Both counts
    print either way.
  - `--live-select-no-llm` skips `judge()` entirely (fully offline). With judge() on, every
    prompt is cached by sha256 in `live-select-judgments.jsonl` — a re-run replays free, and
    the cache is the auditable record of what the model said. JUDGMENT_MODEL's cutoff
    OVERLAPS the analysis dates and G5 blinds record FIELDS, not a model's weights — it
    cannot detect a model that remembers an outcome. The arm bounds that with two ledger
    walks off one model pass (demote_policy skip vs ignore) and prints the delta; read that
    before reading anything the judge layer touched.

### narrow_to_fit

Registered 2026-10-01. It asks whether narrowing an over-budget spread beats
refusing it. Module `f4_deployment/narrow_to_fit.py`; the registration is the
spec.

**How it runs.** Seven cells, each a (floor rule, budget, dollar stop)
triple, on `account_sim.simulate` in process.

- `Settings` is copied with `dataclasses.replace`, never through a config
  file, so no `account_sim` artifact is written.
- The cap cells are the registered `(0.25, 1.50)` and `(0.25, 2.50)`. They
  are constants, not `caps.net` from the config.
- The report stem is `narrow_to_fit`.

**The floor rule.** `Cfg.floor` takes `take`, `refuse` or `narrow`.

- `None`, the default, derives the rule from `take_floor`. Every
  `account_sim` cell runs that way, and its default report stays
  byte-identical.
- `narrow` needs a `narrower` passed to `simulate()`.
- Its refusals land in `NARROW_EXCLUSIONS`, kept out of `CENSUS_BUCKETS`, so
  no default census block gains a row.

**F3 pricing.** The strike choice reads the entry day only. It fills each
leg off that day's closing quote through the imported `entry_day_fill`
(2026-10-23); a leg with no row that day is not filled.

- The narrowed path is built by production's own `_simulate` over the cache,
  loaded the way `fetch_option_histories` loads it.
- GN3 checks that builder against every over-budget stored row.
- A grid strike the walk meets that is not cached, and that the skip-list
  holds no evidence against, makes the pick `narrow_unpriced` (`unproven`).
  It is never stepped over.
- `seeded_from_log` skip-list entries are not evidence.

**The scrape.** `scripts/collector/study_legs/f4_deployment/fetch_substitute_legs.py` imports
`substitute_targets`. That census picks targets with a Black-Scholes estimate
and never prices with it.

- `--scope target_wider` (default) fetches the estimated strike plus the
  next-wider one. `--scope between` fetches every grid strike between the
  legs.
- It fetches through `history.fetch_option_histories` with
  `retry_unlisted=True`, after its own evidence-only skip-list filter.
- Run `backup_research_caches.py push` after it.

### refuse_floor_forward

Registered 2026-10-07. It grades `account_sim`'s F2 and `narrow_to_fit`'s
(R, F3, $500) on signal dates from 2026-10-08 onward only. Module
`f4_deployment/refuse_floor_forward.py`; the registration is the spec.

**How it runs.** `load_book` loads the whole era first, so the era refusals
still fire. The module then keeps only forward dates and runs a fresh $25,000
account on them.

- Cells run in process on `account_sim.simulate` through `narrow_to_fit`'s
  `settings_for` and `cfg_for`. F3 uses `narrow_to_fit`'s own `Narrower`,
  `Chain` and `unlisted_evidence`, never a copy.
- No `account_sim` or `narrow_to_fit` artifact and no site page is written.
  The report stem is `refuse_floor_forward`.
- With no forward row loaded it prints the census and `STILL-OPEN`, logs the
  look, and exits 4, a declared designed refusal.

**The grade.** `lib/confidence_sequence.py` is the pure confidence sequence:
ordered values in, every step and the running intersection out. The module
feeds it one value per forward date, the mean R of that date's positions. It
stops before the first date still holding a position open at the data end.

**The look log.** Every run appends one JSON line to
`research/study-results/f4_deployment/refuse_floor_forward-looks.jsonl`, a
tracked file, with each sequence's dates and values. Gate FW4 reads the
previous line and re-checks its interval. Never edit or truncate the file:
it is the record of every look.

### mechanical_baseline

Accepted by the operator 2026-10-26. It grades a fixed weekly SPY call
spread against zero, SPY's drift, a random flow ticker and the v4 book. Module
`f1_selection/benchmark/mechanical_baseline.py`; the registration is the spec.

**The await gate.** Stage 1 is a census of every cell, counts only. While any
primary trade awaits a fetch, the run prints `NOT BUILT — AWAITING SCRAPE` and
stops. `RuleBook.price` raises until `open_outcomes` finds no primary trade
waiting, so no outcome can be computed early.

- Strikes, spot and listing are `mechanical_benchmark`'s, read on the signal
  date. Pricing is production's `_simulate` through `mechanical_benchmark.finish`.
- Exits are production's merge through `structure_sweep.exit_profile`, replayed
  on the frozen harness. Commission is `structure_sweep.commission_dollars`.
- `ARM RND` reuses `mechanical_benchmark`'s `ARM U` build. The account layer is
  `account_sim.simulate` with `narrow_to_fit`'s narrower.
- The fetch plan is `fetch_targets()`; the collector imports `plan()`.

### selloff_put_diagonal

Accepted by default 2026-11-01. It grades a SPY package bought on a sell-off
trigger: a near ATM put plus a long-dated call diagonal, rolled three times.
Module `f1_selection/regime/selloff_put_diagonal.py`; the registration is the
spec.

**The await gate.** Stage 1 prints the trigger days, the calm weeks and a
census of every cell, counts only. While any primary trade (`ARM K` or
`ARM C`, in-sample) awaits a fetch, the run prints `NOT BUILT — AWAITING
SCRAPE` and stops. `Book.price` raises until `open_outcomes` finds none.

- The trigger is `index_bear_hedge`'s `E-DD5` threshold, imported and
  hash-checked, run as a real-time armed/disarmed state on the SPY close tables.
- Strikes use `mechanical_benchmark`'s listing grid, for calls and puts. A long
  expiry's listing is read off the cache and the skip-list.
- Pricing is production's shared functions in `simulate.py`: `entry_day_fill`,
  `common_entry_day`, `junk_day_mark`. The frozen harness replays one
  single-expiry path, so `walk_package` prices the legs on their event days.
- The put leg is a naked ATM put. One printed-only cell (`Geom.put_spread`)
  swaps in a bear put spread, short leg at spot × 0.95; the defined-risk clamp
  applies to that vertical and its moved values are counted.
- The fetch plan is `fetch_targets()`; the collector imports `plan()`.

### ruin_bound

Accepted by default 2026-10-09. It asks which cap cell and guardrail earns
the most while the chance of ruin stays under a bound fixed first. Module
`f4_deployment/ruin_bound.py`; the registration is the spec. The result is a
reading for the operator and moves no tracked cap.

**How it runs.** 24 configurations (six cap cells × four guardrails), each on
5,000 resampled paths. Every one runs under four overlays, at three block
lengths, on PRIMARY and SECONDARY, and at two budgets ($500 headline, $1,000
declared secondary).

- `Settings` is copied with `dataclasses.replace`, as `narrow_to_fit` does, so
  no `account_sim` artifact is written. The report stem is `ruin_bound`.
- `build()` sizes each ladder-eligible candidate, replays it with
  `account_sim.replay_sized` and marks it with `mtm_curve.position_marks`.
  The table it returns is all the walk reads.
- The walk is `lib/ruin_walk.py`: pure NumPy, every path of one configuration
  in lock-step. It is a second copy of `simulate()`'s ARM R loop, held equal
  to it by gate R2 on the real book. `simulate()` is unchanged.
- Opening a position schedules its marks and its release on the path, so a
  session costs O(paths). The overlays fit the same scheme, because each
  path's shock session is fixed by its own O0 walk.
- The resample fans out over worker processes (`--workers`, default cores
  minus one). A full run takes about 40 minutes; `--paths N` is a smoke run
  that prints no verdict.

**The seal.** It reads signal dates before `era.SEAL_START` only, dropping
any later row itself as well as through `load_book()`.

### exit_drawdown and the exit-overlay layer

`scripts/backtest_study/lib/exit_overlays.py` is the shared machinery for judging an exit
rule on the ACCOUNT curve. It is a **composition around the frozen harness, never a fork**:
`lib/harness.py::replay` stays the sole exit-scan loop, each overlay rule answers only "on
which 1-indexed grid session does my rule first fire?", and `compose_earlier()` takes the
EARLIER of the harness's own exit and the overlays'. Ties go to the harness (an overlay can
move an exit earlier, never relabel one), then to the caller's declared overlay order; every
session is clamped into the grid and advanced to the next PRICED session, or dropped.
`staged_exit.py` needed a profile-SWAP shape instead and paid for it with a verbatim copy of
the replay loop — earlier-of composition needs no copy, which is why G-FORK can assert
`replay_sized` field-for-field identity with every rule disabled.

- **Replayer factory.** `make_replayer(spec, **loaders)` returns a callable with
  `account_sim.replay_sized`'s exact signature, so `simulate(..., replayer=...)` drops it in
  transparently; `replayer.overlay` carries the spec back for inspection.
  `make_blockwise_replayer(block_of_date, spec_by_block, default=None, ...)` is the
  walk-forward form: it dispatches each position's overlay by the block its signal date falls
  in, which is what lets ONE `simulate()` run the stitched out-of-sample book. It RAISES on an
  unmapped date unless `default` is given — a burn-in date must never silently fall through to
  the shipped profile.
- **Extended memo key.** Every replay cache key here is `replay_sized`'s own
  `(id(rec), contracts, round(stop, 6), sorted profile items)` EXTENDED with the whole frozen
  `Overlay` (label included). Under-keying is the 2026-08-13 G5 bug class — one arm being
  served another arm's cached answer — and the extension is what makes a shared cache safe.
  It is also why an overlay key is a 5-tuple and `simulate`'s own skipped-counterfactual keys
  are 4-tuples: they cannot collide.
- **The OI lag helper.** `lagged_by_session(t, series)` is the ONE encoding of "read lagged one
  session": the value usable AT session `i` is the one dated `t.grid[i-2]`, the previous grid
  session, because Barchart publishes Open Int the next morning. Sessions 0 and 1 are `None`.
  Anything reading an OI path goes through it; G1 (the leak guard) shifts the series a further
  session and requires that no exit moves EARLIER.
- **`load_oi` keeps blank and 0 distinct.** A blank `Open Int` cell is `None` — MISSING, skipped
  exactly as an unpriced mark is — while a literal `0` is `0.0`, a VALID full unwind. Collapsing
  them would read every missing day as a 100% drop. `default_oi_for(rec)` is the series ARM O
  actually reads: it applies the >= 20%-blank exclusion AT THE READ BOUNDARY (returning an empty
  series, which makes `oi_unwind_session` return `None`), so an excluded row replays the shipped
  profile rather than carrying an exit only the census knew was forbidden. The blank share's
  denominator is `shipped_hold_sessions(rec)` — `days_held` under the SHIPPED profile, the one
  hold window ARM O's own exit does not depend on, never the weekday grid out to expiry.
  `atr_governs()` is the matching single test for ARM U: variant (b) may strip the shipped `sl`
  only on a row the ATR rule can govern, or the row would run with NEITHER stop.

`scripts/backtest_study/f2_management/exit_drawdown.py` runs that layer. **One invocation
prints BOTH populations**: `POP_PRIMARY` (dense episodes — the headline, the only cut a verdict
is read from, because `account_sim`'s FEASIBLE verdict is itself a dense-episode claim) and
`POP_ALL` (the full book, a DISCLOSED secondary cut carrying no verdict), with `--population`
overriding to one. Only the headline population's non-zero rc aborts the run, and only its
tally prints under `VERDICT SUMMARY`. Per population the COMPUTATION order is: POPULATION AND BASIS →
WALK-FORWARD DESIGN → the machinery gates (G-FORK, G-CAL, G1) → WALK-FORWARD FITS → G-MTM →
**G-COV** → G0 (power) → CELL RESULTS → in-sample DISCLOSURE. G-COV prints ABOVE every
conditional number even though ARM P's and ARM D's censuses can only be counted off books that
do not exist until the fits and sims have run: the body is executed first into a string buffer
via `redirect_stdout`, G-COV prints live, then the buffer is flushed. So the PRINTED order is
POPULATION AND BASIS → **G-COV** → everything else in the order above. Emission order changes,
semantics do not.

The **cells sidecar** is how the two eras exchange clause 5. `cells_artifact_path(era)` is
`backtests/study_output/exit_drawdown-cells-<era>.json`, written ONLY by a PRIMARY-population
run, recording `{"era", "population", "written", "cells"}`. A v4 run reads the `v3` file and
REFUSES it — clause 5 prints VACUOUS with the reason, never a silent substitution — if it
records another era, or if it records any population but `primary`, because the `all` cut
carries no verdict and so cannot contradict one. A v3 PRIMARY run with no surviving test block
still writes its all-UNDERPOWERED cells before returning: an honest named referent beats an
absent file.

Two `account_sim` hooks exist for this study and are no-ops everywhere else:

- **`simulate(..., replayer=None)`** — `None` reproduces `replay_sized` exactly. A supplied
  replayer must match `(rec, contracts, stop, profile=None, cache=None) -> dict`
  (`exit_reason`, `days_held`, `R`, `dollars`, `stop_exact`) and is called at the single
  position-open site for TAKEN positions only; `sim.skipped` counterfactuals always stay on
  the shipped profile.
- **`Cfg.dd_throttle: tuple | None = None`** — `(d, restore_fraction)`. `None` is byte-identical
  to pre-ARM-D behaviour and never touches `led.capital`. While the realized-equity mark
  (`cfg.capital + led.realized`, taken after that session's releases) sits `d` or more below its
  running peak, NEW positions size at HALF the live risk budget and stop; it restores with
  hysteresis once the mark is back within `d * restore_fraction` of the peak. It is recomputed
  from the raw budget each session (never carried over halved), is independent of `compound`,
  and every halved session is appended to `sim.throttle_dates` so a study can reconcile its own
  re-derivation against it. It is ONE value for a whole simulation — a ledger cannot carry a
  different `d` per walk-forward block — which is why a walk-forward selection over it must
  collapse before the stitched book runs.

`run_gates(recs, picked, st, cache, selftest=False)` is a plain in-process function returning
`{"G2": bool, "G3": bool, ...}`; a study calls it directly and prints its lines rather than
shelling out. **`--selftest-gates` is the opposite of that check**: it deliberately INVERTS
every gate's expectations (adds 1 to `days_held` in G2, injects a $1 leak into G3's identity,
inverts G4's and G5's comparisons) so a healthy build prints `GATES: FAILED`. It is a check on
the checker; a run of it that PASSES means the gates are broken. Never cite one as evidence a
host simulation is sound.

Finally, **`scripts/collector/history/fetch_underlying_ohlc.py --recheck-rescaled`** — OFFLINE, no
network call, standalone (it refuses every selection/fetch flag). It re-derives the
split-adjustment flag for every `backtests/underlying_ohlc_cache/<T>.csv` already on disk, via
the same `split_check` a live fetch uses, and is the ONLY path allowed to rewrite
`rescaled_tickers.txt` IN FULL. Every other run MERGES: `write_rescaled()` attests only the
tickers it actually split-checked this run and keeps every other prior line verbatim, and a run
that checked nothing writes nothing. Before that, a partial `--skip-existing` run rewrote the
whole file and silently dropped six still-rescaled tickers, so their ABSENCE read as "not
rescaled" (2026-09-05).

### Study review, map, charts

**`scripts/study_review/`** — two-analyst replication grading + digest:
`python3 -m scripts.study_review <name>` runs the study then analyst A/B + validator + digest
(`--skip-run` reuses `<name>-latest.txt`; `--dry-run` exercises the pipeline, no LLM).
Outputs `<name>-review-{analyst-a,analyst-b,validator}-latest.md` + `<name>-digest-latest.md`.

The analysts and the validator are ISOLATED — no filesystem, no tools — so they grade only
what the prompt inlines. Three artifacts go in, in this order:

- the pre-registration (`research/pre-registrations/<family>/<name>.md`), read whole except
  the outcome block at its top, which `strip_outcome` cuts so the graders never see a result;
- the ERRATA file (`research/<name>-errata.md`, `_` also tried as `-`) when one exists;
- the report.

The errata is inlined as AUTHORITY, not commentary. A registration is immutable, so a defect
found in it after commit is recorded there instead of being edited in. Examples are a
self-contradictory clause, a degenerate arm, or an operator's ratification of a population. A
grader shown only the registration is blind to the document that decides those clauses. That
gap was real: in the 2026-08-31 `hedge_portfolio` grading, all three graders said they could
not see the errata. They graded the report's own quoted RATIFICATION text instead.

The block says explicitly that the errata never RELAXES a commitment. Anything it does not
resolve is still graded against the registration as written. `--errata <path>` overrides
discovery; `--no-errata` skips it (only to reproduce a pre-errata grading run). A missing
errata is the normal case and warns on stderr. An EMPTY one is fatal, so a run cannot look
like it graded against one.

**`scripts/study_results.py`** — the per-ERA record: reads a `<name>-latest.txt` and appends
a section to `research/study-results/<family>/<name>.md`, tracked and append-only, keyed on
`(era, git sha)` so an unchanged re-run appends nothing. `study_review` calls `record()`
directly, right after it resolves the report and BEFORE the LLM calls, so the cheap durable
artifact lands even if grading fails; it is best-effort there (a failed record warns, never
costs a review) and `--no-record` / `--dry-run` skip it. `make study-record` is the BULK
path — every study with a report on disk — for runs made without a review, and
`make study RECORD=1` chains it after a bare run.
The folder MIRRORS `scripts/backtest_study/`'s `f1_selection/` → `f5_hedging/` layout, and
derives it from the module's real parent directory rather than a table, so the two cannot
drift. Fields come from `study_map.summary.summarize()` — the same extractor the map uses, so
excerpts stay verbatim and there is no second header parser to go stale.

Necessary because a study runs on the CURRENT era only: the moment v4 matures and the suite is
re-run, v3's reports are overwritten and the v3-vs-v4 comparison would have nothing on the v3
side. `backtests/study_output/` is gitignored scratch; this is where a result survives. The
tuning log holds the reasoning, this holds the index.

**`scripts/study_map/`** — builds the studies section of `site/dashboard.html`. It has had
no page of its own since 2026-10-29, when `site/study-map.html` was folded into the
dashboard. The section shows three things:

- what each study asks and concluded (`catalog.py`, hand-written; a study with no entry
  FAILS the test suite);
- what its last run printed (`summary.py`, quoted verbatim, never paraphrased; an excerpt
  with no VERDICT block is labelled as the report's tail);
- the newest `current.md` sections (`tuning.py`).

`render.py` emits markup only; `scripts/dashboard.py` supplies the page and the stylesheet.
Every file under `research/pre-registrations/` is also rendered to `site/prereg-<name>.html`
(`digest.write_prereg`, run by `scripts/dashboard.py`). A study whose registration is
`<study>.md` links to its page from its map entry; a study with no such file shows no link.
The dashboard is rebuilt after every study run and review (`build.refresh_quietly`).
`make dashboard` forces a rebuild and opens it. `python3 -m scripts.study_map --check` (or
`make study-check`) prints per-study last-run status, no HTML.

**`scripts/briefing_page/`** — builds `site/briefing.html`, one page of context on the six names
the operator follows (NVDA, GOOGL, SMH, TSM, GLD, ANT). Run it with `make briefing`; the daily loop
also runs it, non-fatally.

- Price, trend, flow, option cost and earnings are computed for every name every session, from
  yfinance and `analysis_pipeline.fetch.fetch_scored_csv`. No model is called.
- `AnalysisClaude` covers about ten tickers a date, so the page shows its market read and each
  name's newest row with that row's date and age.
- Yahoo can publish a close a day late. The page then uses the flow file's `price_d` for that
  session, and never replaces a close Yahoo has.
- Earlier sessions' rollups are cached in `backtests/briefing/`, which can be rebuilt with
  `ARGS="--refresh"`. The newest session is always read again.
- The page prints no play outcome, so it opens no sealed read.

**`scripts/regime_page/`** — builds the "Regime watch" section of `site/dashboard.html`, after
the regime section. It sets each regime-watch status run against SPY, QQQ and SMH, and lists
the 5, 10 and 21 session returns after every CONFIRMED onset. It reads
`backtests/regime_watch/history.csv` and the OHLC cache only. Sessions are counted on the
price calendar, because the history has gaps. A missing close shows a dash. The section
describes the past and forecasts nothing.

The section opens with a **Reading queue** for the operator. `catalog.Study.attention` is a
hand-written one-liner, the same authority tier as `verdict`. It says why the operator should
personally open a study's review artifacts NOW. It is set during the recording pass that
changed a card line, retracted a candidate, or left a decision pending. It is cleared back to
`None` once the operator has read or decided. Flagged studies render under "Read first".
Unflagged studies whose `study_review` artifacts (digest/validator/analyst memos) exist in
`backtests/study_output/` render under "Reviewed, nothing pending", with mtime dates only.
The flag points at artifacts, never summarises them — the render layer stays conclusion-free.

**`scripts/study_charts/`** — renders a study's result as self-contained HTML; adds no
conclusion.

- `report.py` — strict parser for the fixed-width report (a changed section raises, never a
  half-drawn chart). `series.py` — positions-CSV series + `reconcile()`, which must agree
  with the report or the build fails. `cli.py` — the shared pipeline: arm auto-pairing on
  BOTH axes (structure and compounding), reconcile-or-write-nothing, site copy rules.
  `assets/kit.js` = shared chart primitives, `assets/page.css` = tokens.
- Each run writes the study_output FRAGMENT (no doctype — what the Artifact publisher wants;
  `--standalone` wraps it) and a standalone `site/<page>.html` (`--no-site` skips; `--no-docs`
  survives as an alias). `site/` is generated output and gitignored in full.
- Pages: `account_sim.py` (feasibility readout; capital read from the report, not hardcoded);
  `regime.py` (deployed book by market regime — mech_cell vs the model's market_regime, plus
  what the caps skipped per cell; account_sim pre-registers NO regime cut, so the study
  prints the cut ITSELF, flagged post-hoc, and the page reconciles against it — never add a
  regime table to the page without adding it to the study first); `compounding.py` (the
  compounding arm's readout + its EQUITY MARKS series; post-hoc, not pre-registered, and the
  page says so). The structure arm writes ONLY the fragment (chart-identical to the frozen
  book's page); an explicit `--site` on it is refused.
- The compounding arm, by contrast, DOES get its own `site/` page. It is a different sizing
  basis, not a slightly different candidate set, so it must never be confused with the frozen
  book. A2/A5 do not transfer to it, because their B2 benchmark compounds too and the ratio
  stops isolating the caps (see §account_sim above). A reader who lands on a page must be able
  to tell which basis they are holding without checking a filename, so the page says so in its
  own banner and the two arms never share an artifact.
- Do not add a statistic the study refuses to print: no annualised figure, no Sharpe, no
  time-to-recover.

## Daily trade journal — data contracts

**Schedule.** `.github/workflows/journal.yml` runs `python3 -m scripts.journal` (the bare `run`
command, never `recommend`, so no model call happens here) at 22:15 UTC every weekday —
close+1h15m in EST, close+2h15m in EDT. That clears the 16:00 ET close and the Flex web
service's "generation in progress" window. It does not clear IBKR's own processing cycle, so
the run journals the PREVIOUS session, not the one that just closed (THE BROKER-LAG TRAP,
below).

The workflow runs as three chained jobs, not one. Each attempt is a fresh runner: a new IP
usually clears a refused Barchart login. The first two attempts retry on that basis; the third
and last falls back to journalling without greeks rather than lose the day (see "A refused
Barchart login does not lose the day", below).

Before this workflow (added 2026-09-07, research/robustness-review.md P8) the journal only ran
by hand: reports existed for 2026-08-25, 08-26, 08-28, 08-31 and 09-03, no other date.

It needs the full Playwright requirements set: `lib/greeks.py` backfills EOD greeks Flex
doesn't carry. It also needs the IBKR Flex secrets and the Google OAuth2 token every other
workflow here uses. That token is scoped to `GOOGLE_SPREADSHEET_ID` (the AnalysisClaude read)
and to `TRADE_JOURNAL_SPREADSHEET_ID` (the TradeJournal/OpenBook writes).

`journal/` stays gitignored and is never committed or uploaded as a workflow artifact. The
scheduled run is `--quiet` and requires `JOURNAL_DRIVE_FOLDER_ID`. An Actions log is readable
by anyone with repo access and kept for 90 days, and the report names tickers, position sizes
and P&L — so it goes to Drive instead (see The Drive mirror, below).

`scripts/check_pipeline.py` does NOT check the journal. It had a journal stage until 2026-10-06.
It was removed because the watchdog is collection tier and the journal is production tier. The
journal's alarm is its own workflow failing.

**THE BROKER-LAG TRAP.** The journal dates itself from the newest session IBKR has PUBLISHED
fills for (`flexparse.parse`: `trade_date` = the last session in the statement). IBKR's
processing cycle lands the morning ET after the close, so the scheduled run marks D-1 at best.

| Measured 2026-09-19 | Value |
|---|---|
| Flex trades query answered | 03:19 UTC (23:19 ET Friday, close+7h) |
| Newest session in it | 2026-09-17 (Friday 09-18 absent) |
| Journal cron | 22:15 UTC on session D |

The same lag is why a hand-run `make journal` in the SGT morning shows a session two LOCAL days
back. SGT morning is the previous evening ET, before the cycle. Running in the SGT evening gets
the previous session.

**Package layout — the listing IS the flow.** Files are named `sNN_<step>.py` and run in that
order, so `ls scripts/journal/` reads top-to-bottom as the pipeline instead of having to be
reconstructed from the imports. The `s` prefix carries no meaning beyond legality: a Python
module name may not begin with a digit, so `01_pull.py` would be unimportable.

```
scripts/journal/
  __main__.py       CLI + the four commands (run / pull / recommend / pull-page)
  config.py         the data contract every step reads — records, column orders, env names
  s01_pull.py       broker  -> journal/raw/<date>.json          (the only networked STEP)
  s02_reconcile.py  fills   -> PositionEvents, matched to the analysis that proposed them
  s03_risk.py       open book -> delta exposure vs the deployment caps
  s04a_report.py    -> journal/reports/<date>.md
  s04b_page.py      -> site/journal-<date>.html
  s05_writer.py     -> TradeJournal tab + journal/trades.csv
  s05b_bookwriter.py -> OpenBook tab + journal/open_book.csv   (the held book, triaged)
  s06_recommend.py  analysis + open book -> the deploy card   (the ONE model call)
  s07_recwriter.py  -> Recommendations tab + journal/recommendations.csv
  lib/              journal-only helpers the steps lean on — NOT the repo-root lib/
    rawpull.py      the on-disk pull schema; dependency-free, the boundary below
    flexparse.py    Flex export -> rawpull, plus the flat-book guards        (s01)
    greeks.py       Barchart EOD greeks for the open book, which Flex lacks  (s01)
    book.py         group the broker's flat legs into logical positions      (s03)
    analysis.py     the shared AnalysisClaude loader              (s02 AND s06)
    prompt.py       prompt text + response parsing for the judgment pass     (s06)
    drive_sync.py   the private Drive mirror — pulled before the writers,
                    pushed after; not a step, a transport that brackets the run
    relabel.py      offline diagnostic, NOT a step: which journalled rows the
                    CLOSE-orientation fix would relabel. Prints, never writes.
                    Exposed as `python3 -m scripts.journal relabel`
                    (__main__.py dispatches to relabel.main() before its own
                    argument parsing runs, since relabel owns its own --csv flag)
    repair.py       the WRITING half, NOT a step: collapses duplicate fills and
                    re-derives pre-fix CLOSE rows by re-running reconcile on
                    their pulls; dry run unless --apply. Exposed as
                    `python3 -m scripts.journal repair`
```

### The Drive mirror

**What it is for.** Every journal artefact is gitignored, so a run on a machine that is thrown
away afterwards — a CI runner, a cloud session — writes its record to a disk that ceases to
exist and prints the rest into a build log other people can read. `scripts/journal/lib/
drive_sync.py` gives that output one private destination instead: the Drive folder named by
`JOURNAL_DRIVE_FOLDER_ID`. Leave the variable unset and every function there no-ops, so a local
run behaves exactly as it did before the module existed.

**Not `GOOGLE_DRIVE_FOLDER_ID`.** That folder holds the Barchart flow scrapes and may be shared
on its own terms; this one holds account identifiers, position sizes and P&L. Same reasoning as
`TRADE_JOURNAL_SPREADSHEET_ID` being a separate workbook. The journal's DATA PRIVACY note
(`scripts/journal/config.py`) now names FOUR permitted destinations, not three.

**What lands there, and how it is grouped.** One file per day per artefact reaches four figures
inside two years, so everything datewise groups by MONTH:

| On Drive | Holds | Re-run of a date |
|---|---|---|
| `YYYY-MM/reports-YYYY-MM.md` | that month's daily reports, in date order, inside `<!-- journal:report <date> -->` markers | REPLACES that day's section |
| `YYYY-MM/cards-YYYY-MM.md` | that month's deploy cards, same shape | replaces |
| `YYYY-MM/raw-YYYY-MM.jsonl` | one broker pull per line, keyed on `_file` (its original filename) | skipped — pulls are immutable, and a second pull that day is a new filename, so a new line |
| `_history/trades.csv` · `open_book.csv` · `recommendations.csv` | the append-only archives, whole | appended |
| `journal-latest.html` | the current page | overwritten |

The dated three group by month twice over — into a folder as well as into a file — so the folder
root holds only `journal-latest.html`, one folder per month and `_history/`, however many years
accumulate behind it. The archives are deliberately NOT month-partitioned: each is one continuous
series that the next run, of any month, has to find in one known place. They sit under `_history/`
because they are the WRITERS' OWN RECORD rather than a second copy of the Sheets tabs — underscore-
led so it sorts away from the month folders and reads as machinery. `pull_archives()` resolves that
folder with `find_date_folder()`, not the create variant, so a read against a folder nothing has
ever been pushed to leaves no empty directory behind as its only effect. Month folders
are created on first write via `get_or_create_date_folder()` — named for the flow corpus's
YYYY-MM-DD folders, but it is just "find or make a subfolder of the root by name", and a month is
that same shape one level up. Nothing here ever lists or scans a folder: every read asks for one
exact name inside one known parent.

Extract one pull back out with `jq -r 'select(._file=="ibkr-2026-09-10-2215.json")'
2026-09/raw-2026-09.jsonl > /tmp/pull.json`, then `--from-raw /tmp/pull.json`.

**The round trip, and why it is not optional.** All three CSVs are append-only AND generational:
each writer reads the file's own history to assign `generation` and to drop rows it already
recorded. `pull_archives()` runs BEFORE the writers and restores them; `push()` runs after.

What a fresh checkout without them costs is narrower than "duplicate rows", because the two
append-only TABS guard themselves: `s05_writer.py` diffs against the tab's own `source_ref`s
(`read_sheet_source_refs`) and `s07_recwriter.py` against its `rec_id`s. What is genuinely lost is
(1) `open_book.csv` itself — the OpenBook tab is a MIRROR, replaced every run, so the history of
past marks exists in that CSV and NOWHERE else; (2) `generation` continuity, which is computed from
the CSV alone and then written INTO the Recommendations and OpenBook tabs, so a re-marked position
lands there as a first mark when it is a second; and (3) the repair path for a row that reached
disk but never Sheets, which later runs re-send from `existing` and could not otherwise reconsider.

**Divergence is reported, never guessed at.** Append-only makes "has this copy fallen behind?"
answerable exactly — one copy's lines are a prefix of the other's — so `relation()` returns
`same` / `local_ahead` / `remote_ahead` / `diverged` and each is acted on differently: a pull
that finds the local file behind replaces it, keeping a timestamped backup in `journal/drive/`; a
push that finds Drive behind overwrites it; a push that finds Drive AHEAD does not overwrite it
at all. A genuine fork — neither a prefix of the other, meaning two machines appended different
rows to the same base — is never merged. Drive's copy is left untouched and the local one goes up
as `<stem>-conflict-<stamp>.csv` for a person to reconcile. The same rule guards the monthly
files: one that holds text outside its markers is preserved as `-unreadable-<stamp>.md` rather
than rewritten.

**How a fork is reconciled (done once, 2026-10-17).** `open_book.csv` forked on 2026-09-22: CI
and the laptop both appended from the same base for three weeks, and every local run uploaded a
fresh conflict copy. The repair took Drive's series as the base, since CI had run every day,
and appended the laptop's rows whose `as_of_date` Drive did not hold, in date order. Appending
whole days keeps `generation` valid: it is numbered within one `as_of_date` and position, and a
later day is always a new row.

The pre-merge local copy was kept in `journal/drive/`, and the conflict copies were trashed
once the merged file pushed as `local_ahead` and read back as `same`. Resolve a fork by day,
never by row, and never on a guess about which machine was right.

**`--quiet`.** Prints no report and no card — for a run whose log other people can read. The
artefacts are still written and uploaded; only stdout is suppressed. It REFUSES to run without
`JOURNAL_DRIVE_FOLDER_ID`, checked before any network call, because a silent run with nowhere to
put its output produces nothing at all. It also inverts the "PRINT BEFORE PERSISTING" ordering in
`cmd_recommend`: with no screen to lose the card to, the card is written to
`journal/cards/<date>.md` first. And it makes a Drive failure FATAL — exit 4, the fourth exit
code — where an ordinary run only warns, because on a quiet run Drive is the only place the
report went. `--no-drive` skips the mirror entirely; `--dry-run` never mirrors, since it writes
nothing locally either and a mirror of nothing is a lie about what ran.

**Reading the result.** `make journal-page-pull` (`python3 -m scripts.journal pull-page`)
downloads `journal-latest.html` into `site/` and opens it. That is the only way to read a session
journalled on a machine you do not have. `make journal-page-open` is the different, older thing:
it REBUILDS the page from this machine's own pull.

`scripts/journal/lib/` and the repo-root `lib/` never collide: the former is only ever reached
relatively (`from .lib import rawpull`), so an absolute `from lib import sheets_client` inside a
journal module still resolves to the repo-root package. Anything that outgrows journal-only use
moves UP to the repo-root `lib/`; nothing moves the other way.

PRODUCTION tier. Closes the analysis → trade → evidence loop daily — there is no separate
fortnightly audit; `s02_reconcile.py` is the fill→play matcher. The deploy card
(`s06_recommend.py`), the reconcile step (`s02_reconcile.py`), and the research live-select arm
(`scripts/backtest_study/lib/live_select.py`) all import `scripts/journal/lib/mapping.py`, so
`ladder_tier()` (the sole encoding of `docs/deployment-rules.md` §1–§3) has exactly one
implementation.

**Pipeline and boundaries**

```
lib/ibkr/flex.py  ──►  s01_pull.py  ──►  journal/raw/ibkr-<date>-<HHMM>.json  ──►  everything else
                       (only networked module)     (immutable, schema v1)
```

`lib/rawpull.py` defines that file and is dependency-free — the boundary that keeps `lib.ibkr`
out of every later step (`s02`–`s07`); swapping broker transport is a change to
`s01_pull.py` alone. Pulls are written once and never overwritten (`rawpull.save()` raises on an
existing path) — a pull is the primary evidence for every journal row.

**One transport.** `s01_pull.py` holds `pull_flex()` — a Flex statement, fetched by default with
`IBKR_FLEX_TOKEN` (`--offline`/`--no-flex-web` reads only what is on disk). The Client Portal
Gateway transport was deleted 2026-08-15 (its native greeks and NetLiquidation are now
supplied by Barchart and `--net-liq`); pulls it wrote (`source: ibkr-cpapi`, greek
`source: ibkr`) still replay unchanged through `--from-raw` — the v1 schema didn't move —
which is why `DELTA_SOURCE_IBKR`/`DELTA_SOURCES_REAL` stay in `config.py`. The IBKR MCP is
**not** an alternative: it is claude.ai-hosted and absent from a CLI session's registry.
Every gap Flex does not close is filled from elsewhere, never silently — surfaced in the
report's §1 SOURCE LIMITS block (four gaps without the positions query configured, three
with it):

| Gap | Filled from |
|---|---|
| Greeks | Barchart EOD Delta/Gamma/Theta/Vega/IV per contract (`lib/greeks.py`), latest row **on or before** the session date — never after (lookahead) |
| Open positions | the declared `IBKR_FLEX_OPEN_POSITIONS_QUERY_ID` query, else reconstructed by netting fills (`lib/flexparse.py`) |
| NetLiquidation | `--net-liq` if passed (a one-run override), else a NAV/Account-Information section on the positions query if it carries one (detected, never assumed), else `JOURNAL_NET_LIQUIDATION` from `.env`, else the caps report "not evaluable" |
| Commission | nothing — recorded as `None`, never `0.0`; `net_cash` excludes it. `PositionEvent.commission` is all-or-nothing across a group's legs (same rule s03_risk.py applies to delta) |

**Two saved queries, one token — or one query carrying both sections.** A Flex query is
scoped to the sections it was saved with, so trades and open positions are normally separate
queries (`IBKR_FLEX_QUERY_TRADES_ID` + optional `IBKR_FLEX_OPEN_POSITIONS_QUERY_ID`). Point
BOTH vars at ONE query saved with BOTH sections and the pull costs ONE handshake: `s01_pull.py`
fetches once and hands the same statement to both readers, and `flexparse._csv_sections`
splits on each section's own header line (delimited statements carry no section marker).
This matters because two handshakes on one token is what trips IBKR's 1018 rate limit.

**Raw-pull schema (v1)** — `trades[]` (exec_id, conid, side, size, price, commission,
realized_pnl, trade_time, order_id, open_close), `positions[]` (conid, signed position,
avg_cost), `contracts{conid}` (symbol, strike, expiry, right, multiplier), `greeks{conid}`
(delta/gamma/theta/vega/iv + `source`), `underlying_prices{symbol}`, `net_liquidation`.
`validate()` refuses a pull whose fill conid has no contract detail (identity would be a
guess) or whose greek claims a `source` in `DELTA_SOURCES_REAL` with a null delta.
`DELTA_SOURCES_REAL` is a frozenset (`ibkr`, `barchart`) — membership, not equality, is what
everything downstream tests, so a third feed can never be added by mistyping
`== DELTA_SOURCE_IBKR` and silently dropping positions out of the net delta. The Flex pull's
extra keys are additive and optional: `trade_time_tz`, `commissions_included`,
`book_reconstructed`, `book_warnings`, `flex_sources`, `flex_span`.

A `PositionRisk.delta_source` is **derived from the legs** (`risk.delta_source`), never
assumed from the transport (a Flex pull marks every position from Barchart EOD; `ibkr` only
appears replaying old pulls). It is written to the permanent TradeJournal row — the only
thing telling a later reader how far to trust the exposure figure. Legs marked from
different feeds are reported joined (`barchart+ibkr`), never collapsed — a half-marked
spread is the case worth noticing, not averaging over.

**Flex path specifics** (`lib/flexparse.py`, `lib/greeks.py`, `lib/ibkr/flex.py`)

- *Contract identity stays exact.* A Flex trades export carries `Conid` (16 fields), so
  nothing is price-inferred. `TradeID` becomes `exec_id` — what the journal dedupes on. Flex
  carries no `OrderID`, so fill grouping falls back to exact `trade_time` equality (a combo
  order fills every leg at the same instant), which `reconcile._group_key()` supports.
- *Netted book (no positions query).* `pull_flex()` takes MULTIPLE trades files (default:
  every `portfolio/input/trades_*.csv`) and nets signed quantity per conid across all of
  them — pass EVERY year you still hold positions from. `_provenance_warnings()` names two
  failure modes rather than let a partial book pass: a conid whose rows begin with a CLOSE
  (entry predates the oldest export → net understated) and a contract already expired as of
  the session (netting has no concept of expiry/assignment; named AND dropped).
- *Declared book (positions query configured).* `parse_positions()` reads the OpenPositions
  section directly (`book_reconstructed=False`); the netted book is still computed as a
  cross-check. Each conid where they disagree is SORTED into one of three buckets by
  `_book_diff_warnings` — because a saved trades query's period is far shorter than a
  position's life, most disagreements only say "the export cannot see back that far":
  `not_cross_checkable` (no fill for that conid AT ALL in the export — test
  `conid not in by_conid`, NOT "netting gives absent"; a conid whose rows net to zero is a
  real contradiction), `coverage_explained` (declared-absent/netted-present with uncovered
  time after the last fill), and `unexplained` — a missing fill or a corporate action, the
  ACTUAL finding. Only `unexplained` is loud; all three are counted in §6 via
  `raw["book_diagnostics"]`. The check is DEMOTED, never removed:
  `_refuse_a_contradicted_flat_book` and both exit-2 guards are untouched.
  LevelOfDetail trap: SUMMARY rows win when present, LOT rows are summed only when no
  SUMMARY row exists, and an unlabelled duplicate conid raises rather than guessing.
- *Two guards against a book that reads flat when it is not — both exit 2.* An OpenPositions
  statement with no OpenPositions section at all raises naming
  `IBKR_FLEX_OPEN_POSITIONS_QUERY_ID` (a query saved without that section), rather than
  reading as an empty book. A DECLARED book that comes back empty while netting the trades
  export still finds unexpired positions raises instead of journalling a flat book (the
  2026-08-15 shipping bug: zero rows returned while 18 contracts were open, and the report
  printed "No open positions" with nothing to contradict it). Every fetched statement is
  kept verbatim at `journal/raw/flex-<date>-<HHMM>-{trades,positions}.{csv,xml}` (skipped
  on `--dry-run`) so a bad parse is diagnosable afterwards.
- *Timestamps are not UTC.* Flex writes `DateTime` as `YYYY-MM-DD;HHMMSS` in the account's
  configured timezone with no offset. `flexparse` emits a naive ISO-8601 string and sets
  `trade_time_tz` on the pull; nothing downstream compares across zones (grouping keys on
  equality, the journal on calendar date).
- *Two wire formats.* A saved query is defined as delimited text OR XML and the web service
  returns whichever it specifies. `flexparse._read_rows` detects the format from content
  (a fetched statement has no filename) and `XML_TRADE_ATTRS` renames the camelCase
  `<Trade>` attributes to the CSV column names — two renames are not case changes:
  `cost` → `CostBasis`, `assetCategory` → `AssetClass`.
- *Short statement windows.* `pull._web_sources` nets a fetched statement TOGETHER with the
  on-disk exports, not instead of them — a saved query's period ("Last Business Day") is far
  shorter than a position's life, and a contract untouched in the window leaves NO row at
  all, so the netted book would be short by a whole position with nothing anomalous to point
  at. `_window_warning` reads the `<FlexStatement>` window and says so — unless another
  export supplied fills predating it.
- *Coverage gaps between sources.* Earlier coverage is not contiguous coverage: a
  hand-export ending 07-24 plus a LastBusinessDay statement for 08-13 leaves 19 uncovered
  days, and a position CLOSED inside that span leaves no closing fill anywhere — it still
  nets non-zero and is presented as open (exactly how AMD/META/MU were mis-reported open on
  2026-08-15). `_coverage_gap_warnings` merges a per-source coverage interval (the declared
  statement window where there is one, else the observed min/max fill date across ALL rows
  read — any fill proves the day was covered) and names each uncovered span plus the
  tickers whose last fill precedes it. Weekend-only steps are not gaps; no holiday calendar
  is consulted, so a spurious one-day gap is possible — the safe direction to be wrong in.
  The remedy is always a fresh export in `portfolio/input/`, never re-scoping the saved
  query.
- *A refused Barchart login does not lose the day — by default.* Barchart sometimes refuses
  a fresh login from a GitHub runner's IP. `BarchartSession` then raises `BarchartAuthError`.
  `pull_flex()` catches only that error and degrades, as `--no-greeks` would: every greek
  stays `unavailable` and the exposure totals are a FLOOR. It also sets `greeks_unavailable`,
  which `_source_caveats` prints as a SOURCE LIMITS line. Any other enrichment error still
  crashes the run.
- *`JOURNAL_GREEKS_REQUIRED` turns that degrade into a hard failure instead.* Set it (see
  `config.py::GREEKS_REQUIRED_ENV`) and `pull_flex()` re-raises `BarchartAuthError` rather
  than degrading.
- `__main__.py` maps that raise to exit code `EXIT_BARCHART_AUTH` (5). Every
  Barchart-touching scraper exits with the same number on the same error, via
  `lib/barchart/session.py::BARCHART_AUTH_EXIT_CODE` — one constant, so the two sides can't
  drift apart.
- `.github/workflows/journal.yml` runs three chained jobs, each a fresh runner: a new IP
  usually clears the refusal. The first two set the flag, so a refusal retries instead of
  degrading. The third and last omits it, so a refusal there still degrades rather than
  losing the day.
- `scrape.yml`, `enrich-oi.yml` and `fetch-counterpart-iv.yml` chain the same three
  fresh-runner attempts on the same exit code. Their scripts have no degrade path, so a
  refusal on the third attempt just fails, as it always has.
- `lib/ibkr/flex.py::FlexClient` — the token-authenticated Flex Web Service transport:
  `SendRequest` → ReferenceCode → `GetStatement`, polling through IBKR error 1019
  ("generation in progress" — the only retryable code). Transport and parsing only, no
  business logic. The token is a secret and is redacted from every log line.

**Records** (`config.py`) — `Leg` (signed qty; `leg_string()` emits the
`TICKER:YYYY-MM-DD:STRIKE:C +N` grammar `scripts/backtest/legs.py` parses, so a journal row
feeds straight back into the backtest), `Greeks`, `PositionEvent` (one order group = one
journal row), `PositionRisk`.

**Reconciliation** — fills group by order_id, falling back to identical trade_time. Identity
is the broker conid. Signal date = the nearest prior date the analysis book HAS (no holiday
calendar needed), bounded BOTH by `SIGNAL_LOOKBACK_DAYS` (3 book dates) and
`MAX_SIGNAL_AGE_DAYS` (10 calendar days) — the second bound stops a gap in the book (e.g.
the v4 cut-over) reaching back years and stamping a fill with another prompt version's
signal date. Market regime always comes from the date's MARKET row, never a play row.
`lib/analysis.py` is the shared AnalysisClaude loader (Sheets → CSV fallback).

**A structure label names a POSITION, not an order.** The action (OPEN / CLOSE / ROLL /
PARTIAL) is decided FIRST, and a whole-group CLOSE is then classified on the position it
unwinds: `_entry_adapter()` inverts every leg's sign before handing the group to
`mapping.classify_structure()`. Without that inversion the label is the mirror image of what
was closed — selling the 170 and buying back the 180 of a bull call spread reads, sign for
sign, as a `bear_call_spread`, which `ladder_tier()` vetoes on sight, and every closed spread
journalled before 2026-09-07 carries the inverted name (robustness-review P1). The inversion
propagates by construction to the core decomposition, the overlay test, the analysis match
and the tier, so `mapping.py` is untouched: there is still ONE `ladder_tier()` and ONE
`CONFIDENCES`. Two things it must NOT change. Money: `net_price` is inverted back to the
fill's own cash, and `net_cash`/`realized_pnl` never pass through the adapter at all. And
scope: a ROLL closes one leg while opening another, and a PARTIAL does not know which it did,
so neither names one held position — both keep the fill-sign reading and say so in `notes`.
A CLOSE can now MATCH an analysis play, where before the fix its mirror label scored NONE by
accident. The match is kept — it names the play the group unwinds — but it is NOT a second
attempt to trade that play: the row says so in `notes`, and a "did I trade the plan" tally
must count attempts on `action == OPEN`. The MATCH VOCABULARY is unchanged by all of this:
no new confidence value, CORE still never promoted to EXACT, OVERLAY still out of both sides
of the ratio. `s04a_report.py`'s §3 ratio now enforces that population split: the displayed
per-confidence tally still counts every event, but the `matched/attempts` headline is
computed over `action == OPEN` events only, with the ratio line saying so explicitly
("attempts counted on OPEN events only") — a same-play open+close reports one attempt, not
two. `s04b_page.py::_attempt_figures()` is a DELIBERATE SECOND IMPLEMENTATION of that same
OPEN-only population (matching `_breach_count`'s existing pattern for the cap rule): it must
never call into `s04a_report.py`, and a future change to the population rule has to be made
in both places by hand or `ReconcileError` stops catching drift between them.

Rows already written keep their old label. `python3 -m scripts.journal relabel` (dispatched in
`__main__.py` before argument parsing, since it owns its own `--csv PATH` flag; the bare
`python3 -m scripts.journal.lib.relabel` module invocation still works too) reads
`journal/trades.csv` and PRINTS which rows the fix would change (structure, tier), writing
nothing — OFFLINE and PRINT-ONLY, no network and no CSV write. It declines a 3+-leg group,
whose core decomposition reads per-leg prices the CSV does not carry, rather than guessing
one. On a CLOSE row it DROPS any recorded `(overlay)` suffix and counts the row as
`overlay_unknown`: `_is_overlay()` only fires on a leg whose position is negative, so a
suffix recorded on a CLOSE was read off the FILL's sign and says the closed position was
long — which cannot be an overlay. Carrying it would print `single long call (overlay)`, a
label the live pipeline can never emit. The mirror case (a genuine overlay close recorded
without a suffix) is undetectable offline for the same reason.

**The pre-2026-09-07 CLOSE rows are a known-inverted cohort, not yet repaired.** The
diagnostic flags 18 CLOSE rows with an inverted `structure`. Three also carry an inverted
`tier`: two GLD rows VETOed as a bear call spread were a B-tier bull call spread closing, and
an IWM B-tier bull put spread was a C-tier bear put spread closing. No study or report
excludes this cohort. A structure- or tier-keyed join on pre-2026-09-07 CLOSE rows reads the
inverted label until the repair is applied.

`python3 -m scripts.journal repair` is that repair (`scripts/journal/lib/repair.py`). It
re-runs reconcile on each pre-fix CLOSE row's original pull, so the label, the match and the
tier all come from the live code path. The money columns must come back equal, or the row is
refused. It also collapses fills journalled more than once, keeping the first row. It is a dry
run unless `--apply`, and idempotent.

`--apply` rewrites `journal/trades.csv`, replaces the TradeJournal tab from it, and replaces
Drive's `_history/trades.csv`. Drive's previous copy is kept beside it as
`trades-pre-repair-<stamp>.csv`. It refuses unless every fill on the tab and on Drive is
already in the CSV. `--merge-drive` first appends the Drive rows whose fills the CSV lacks.
The replace is deliberate: an edited archive is not an append, so `drive_sync` would
otherwise read the repaired file as a fork.

**Open book** (`lib/book.py`) — legs group by (underlying, expiry). A vertical reassembles; a
calendar/diagonal is reported as two positions and the report says so. Grouping by
underlying alone would fuse a core long and a hedge overlay into a fictional structure.
Delta-notional is additive across legs, so the split changes position COUNT only, never net
exposure.

**Risk** — `signed_dn = delta × 100 × contracts × underlying`, identical to
`scripts/backtest_study/f4_deployment/account_sim.py::signed_dn`, so a live book and a simulated one
compare directly. Caps `per_position` 0.25 / `net` 2.50 are read from
`config/account-sim.yml` (that study calls them "a friction model, NOT a tuned parameter" —
why they transfer) but bind against the broker's NetLiquidation, not the study's $25k. The
per-position cap is evaluated on a TICKER's SIGNED total, not per (ticker, expiry) row —
lib/book.py splits a core vertical and the shorter-dated short leg financing it into two
positions, and that leg exists to cut the ticker's directional exposure. A position's delta
is all-or-nothing across legs: a spread priced on one leg would report the naked long's
delta, since the unpriced leg is precisely the hedge.

**Output** — `journal/reports/<date>.md` and `site/journal-<date>.html`. Both OPEN with a
per-ticker summary: the report's unnumbered `## At a glance` and the page's By ticker table.
There is one row per ticker, breaches first. Each row carries share-equivalent delta, signed
delta-notional, % NetLiq, % of the per-ticker cap, and the overage in dollars and
share-equivalent delta (`Over Cap By`). It also carries `Room Left`, the earliest §5 exit-by,
and the positions netted into the total. Status is BREACH / NEAR (≥ `CAP_NEAR_UTILISATION`) /
OK / UNPRICED.

Both render from `s04a_report._ticker_summaries()`, whose totals are `book.ticker_exposure`;
each ticker's delta-notional is reconciled as `ticker_dn:<T>`. The page recomputes each figure
from the records and reconciles against the report, writing nothing on a mismatch.
`s03_risk.py::assess` and `s04b_page.py::_breach_count` are two DELIBERATE implementations of
the cap rule — change both by hand, never share a helper.

The charts are Cap utilisation and Match confidence side by side, then Delta-notional by
position full-width beneath. A Recent recommendations panel follows. It shows the last
`PAGE_RECENT_REC_SESSIONS` analysis sessions' current-generation rows, read back via
`recwriter.recent_rows()`. They are filtered to `session_date <=` the page's own session, so a
rebuilt historical page never shows a recommendation that did not exist yet.

"Current" is judged per play, not per ticker. Two plays on one ticker and structure share a
generation counter, so the read-back also keys on the play text and shows both.

That panel is DELIBERATELY OUTSIDE the reconciled set `compute_figures()`/`reconcile()` cover.
It reads back a different artefact (`journal/recommendations.csv`) answering a different
question, and has no counterpart in the markdown report. It is rendered only after the
reconcile gate has already passed. So an unreadable recommendations record degrades to an
empty-state sentence rather than blocking the page or raising `ReconcileError`.

Rows go to the TradeJournal tab in `TRADE_JOURNAL_SPREADSHEET_ID` and `journal/trades.csv`.
They are deduped per-row on the broker exec ids inside `source_ref`
(`s05_writer.fill_identity()`). The pull filename in front of them is provenance, not
identity. Until 2026-09-22 it was part of the key, so a fill seen by two pulls was written
twice. The CSV is written first and its failure is fatal; a Sheets failure is reported but
never loses a row.

**Recommender** — `rank()` applies §1 VETO, §2 tiers, §3 geometry and cap headroom
deterministically; §1.4 routes bear debit to the hedge sleeve only. Its duplicate-exposure
and cap-headroom checks are ADVISORY — printed, filtered on neither. One book check does
bind, outside `rank()`: `apply_position_cap()`, which `cmd_recommend` calls next. It follows
the Sizing section of `deployment-rules.md` and can only remove a `deploy` flag.

`judge()` then makes
the pipeline's ONLY model call, sees only survivors, and applies verdicts as annotations
onto that ordering — it never sorts, filters, or rebuilds the list, and a returned ticker
outside the survivor set is dropped.

The card is built AS OF a date (`--as-of`, default today) and three lookahead leaks are
closed against it. The analysis session comes from `analysis.latest_date_on_or_before()`,
never the unbounded `latest_date()` (which stays correct for `s02_reconcile.py`'s
backward-looking match — a fill has already happened, so ranking off the newest book date is
fine there and wrong here). The broker book comes from `__main__._raw_on_or_before()` — the
newest pull whose `trade_date` is ≤ the session, the filename prefiltering cheaply but
`raw["trade_date"]` confirming each candidate — and is marked AT the session, not
`date.today()` (which would stamp a replayed past card with today's DTE). With no qualifying
pull, `rank()` is handed an EMPTY `BookRisk` rather than the newest one on disk, so cap
headroom and duplicate exposure report NOT EVALUABLE instead of reading as clear.
`recommend.check_freshness()` enforces two refusals, both `StaleAnalysis`, only one
overridable: analysis past `RECOMMENDATION_MAX_AGE_DAYS` (aliased to `MAX_SIGNAL_AGE_DAYS`)
is refused unless `--allow-stale`; analysis dated after as-of is refused unconditionally —
that is lookahead, not staleness, and `--allow-stale` cannot reach it. `judge()` itself stays
unbounded: `JUDGMENT_MODEL`'s training cutoff overlaps the analysis dates, so every row is
stamped `judge_status`/`judge_lookahead_risk` (`config.JUDGE_LOOKAHEAD_NOTE`) rather than
treated as clean — the same concern `scripts/backtest_study/lib/live_select.py` documents for its
own judge layer.

**Recommendation record** (`s07_recwriter.py`) — every evaluated candidate (role
`deploy`/`hedge`/`veto`/`tier_c`) is flattened to `RECOMMENDATION_COLUMNS` (column-by-column
definitions: [`recommendations-reference.md`](recommendations-reference.md)) and written to the
Recommendations tab in `TRADE_JOURNAL_SPREADSHEET_ID` (the same workbook as TradeJournal) and
to `journal/recommendations.csv`, mirroring `s05_writer.py`'s CSV-first/CSV-fatal,
Sheets-non-fatal split. The two are DELIBERATELY not shared code: `s05_writer.py`'s failure loses
the day's trades, so generalising its helpers over (key, tab, columns) to also serve a
non-trade record would risk that module for a feature that isn't one — `s07_recwriter.py` mirrors
its structure instead and stays independent. `rec_id` ends in a sha256 of the row's content
(`REC_IDENTITY_EXCLUDED` drops `rec_id`/`generation`/`generated_at_utc` from the hash before
hashing), so an unchanged re-run of the same card appends nothing at all — even on a later
day — while a card whose judge verdict or cap headroom changed appends a new row at
`generation = n+1`. APPEND-ONLY was chosen over REPLACE-ON-CHANGE deliberately: if the 07:00
card said DEPLOY and a 15:00 re-run says RESERVE, both are true statements about their own
moment, and overwriting the first would destroy the only record of what was actually acted
on. `book_evaluable=False` resolves the blank-vs-false seam at serialisation:
`duplicate_exposure`/`headroom_ok` write as an empty cell, never `False`, when the book that
would have proven them wasn't available — the same missing/zero discipline the greeks get,
applied one layer up.

**Open-book record** (`s05b_bookwriter.py`) — one row per OPEN POSITION, flattened to
`OPEN_BOOK_COLUMNS` (column-by-column definitions, and the full flag vocabulary:
[`open-book-reference.md`](open-book-reference.md)) and written to the OpenBook tab in
`TRADE_JOURNAL_SPREADSHEET_ID` and `journal/open_book.csv`. The two destinations have DIFFERENT
jobs: the tab is a MIRROR of the current book, replaced wholesale on every run, while the CSV is
the append-only, generational archive of every mark ever taken. It answers the question the other
two tabs structurally cannot: TradeJournal describes a trade at the instant it happened and is
never revisited, so nothing in it says that a position opened five weeks ago is now past its §5
exit date, sitting on an unpriced leg, or carrying the ticker that just breached its cap. Until
this step that only existed in `journal/reports/<date>.md` and the generated page — both local.

Same CSV-first/CSV-fatal, Sheets-non-fatal split as the other two writers, and the same
deliberate NON-sharing of their helpers, for the reason `s07_recwriter.py` states. Rows lead
with `status` (ATTENTION / WATCH / OK) and `flags`, derived by `flags_for()` from the numbers
beside them; the vocabulary and its three thresholds live in `config.BOOK_FLAG_SEVERITY` /
`EXIT_DUE_SOON_DAYS` / `EXPIRING_SOON_DTE` / `CAP_NEAR_UTILISATION`. FLAGS ARE ATTENTION, NEVER
VERDICTS — nothing downstream reads one, the caps still bind in `s03_risk.py` and the §5
deadline is still computed in `lib/exit_rules.py`, which is why those thresholds are allowed to
be round numbers with nothing fitted behind them.

**The tab is a mirror (2026-09-03).** It used to be append-only and generational like
Recommendations, and that was wrong for what it is FOR. The tab's job is to be sorted on
`status`; appending meant a position closed three weeks ago kept its last ATTENTION row at the
top of that sort forever, indistinguishable from a live one, and the operator had to filter on
`as_of_date` and `generation` before the column meant anything. `sheets_client.replace_rows()`
now rewrites the header and every data row from `OPEN_BOOK_COLUMNS` on each run, so what is on
the tab is what is held, and a FLAT book CLEARS it rather than leaving yesterday's positions
standing (a spuriously flat book cannot reach here — `flexparse._refuse_a_contradicted_flat_book`
already refused it). Nothing reads the tab back first: there is no positional-append defect
(the header is written with the rows it labels), so the old `ensure_header` "mismatch" refusal
and the `vN_OpenBook` rename it prescribed are both gone — a tab on an older layout is simply
rewritten. `replace_rows` writes the new block at A1 BEFORE clearing what is below and to the
right of it, so the tab is never momentarily empty; an empty book is a statement, not a gap.
This is a deliberate DIVERGENCE from `s05_writer.py` and `s07_recwriter.py`, which stay
append-only because a trade and a card are events, whereas a holding is a state.

**The CSV is the archive.** `book_id` ends in a sha256 of the row's content, covering only the
27 `OPEN_BOOK_COLUMNS` — identity and wall clock excluded (`book_id`, `generation`,
`snapshot_utc`) — so re-marking an unchanged POSITION appends nothing while a genuinely
re-marked one appends its own row at `generation = n+1`. That is narrower than it used to be:
the book-level facts (the net cap block, the book counts, NetLiquidation, whether the book was
reconstructed, the pull's notes) were dropped from the row rather than hashed, so a position
moving no longer re-appends the WHOLE book the way it did when every row carried those totals
identically — only the position that actually changed appends a new generation. A net-cap flag
flipping on a row still changes that row's hash and re-appends it. Read the current book out of
the archive as "largest `as_of_date`, then largest `generation` per position"
(`latest_snapshot()` does exactly that, bounded by `on_or_before` the same way
`recwriter.recent_rows()` is) — which is also, by construction, what the tab already shows. The
CSV is what answers "was this flagged before it went wrong?", and it costs nothing: it is
written first, its failure is fatal, and it is the copy that survives a Sheets outage. The
missing/zero discipline holds at this seam too: an unpriced position is written with BLANK delta
cells and `priced=False`, never a zero. As of 2026-09-07, `s03_risk.py::assess(positions,
caps)` takes `caps: Caps | None` and ALWAYS computes the real totals (net, gross, per-ticker
delta-notional) from priced positions — only the breach check is skipped when `caps` is
`None`. `__main__._build_book` now routes the missing-NetLiquidation path through
`assess(positions, None)` instead of hand-building a `BookRisk` directly; the old hand-built
shape left `net_delta_notional`/`gross_delta_notional`/`ticker_exposure` at their 0.0
dataclass default while real priced positions sat in `book.positions`, which is exactly the
"flat book that was not flat" this discipline exists to prevent (robustness-review P2 —
caught before this fix only by `s04b_page.py`'s reconcile-or-write-nothing gate, and only
after the report had already been built wrong). `s05b_bookwriter.py::_net_delta_notional()`/
`_ticker_exposure()` still recompute independently whenever `book.caps` is `None` — now
redundant with what `assess()` already guarantees for the totals, kept anyway as the same
kind of second, by-hand implementation as `_breach_count`.

**Privacy** — `/journal/` is gitignored in full (raw pulls carry account identifiers,
trades.csv carries live sizes and P&L; the TradeJournal tab is the only copy that leaves the
machine). The leading slash is load-bearing: a bare `journal/` would also exclude
`scripts/journal/`, the pipeline's own source.

## Command variants (full)

`CLAUDE.md` lists the canonical invocation per workflow; the full flag matrix is here.

```bash
# Compile a day's hourly flow snapshots into one deduped CSV per type (→ Drive)
python3 scripts/compile_flow.py                      # today (ET)
python3 scripts/compile_flow.py --date 2026-06-09
python3 scripts/compile_flow.py --start 2026-06-09 --end 2026-06-13   # weekdays in range
python3 scripts/compile_flow.py --date 2026-06-09 --dry-run   # report dup counts, no upload
python3 scripts/compile_flow.py --start D1 --end D2 --skip-existing   # what CI runs: never
                                                      # recompiles a date, never compiles an open session

# Garbage-collect raw snapshots once verified-present in their compiled file (→ Drive trash)
python3 scripts/gc_flow.py                            # today (ET)
python3 scripts/gc_flow.py --last 3                  # the 3 most recent dates with a compiled file
                                                      # or a raw flow snapshot (what CI runs)
python3 scripts/gc_flow.py --all                     # sweep every such date
python3 scripts/gc_flow.py --all --dry-run           # report what would be trashed
python3 scripts/gc_flow.py --all --skip-unusual      # flow pass only, no unusual thinning

# Append daily market-baseline rows to the BaselineDaily tab
python3 scripts/build_baseline.py                     # latest Drive date
python3 scripts/build_baseline.py --last 3            # 3 newest Drive dates (the scheduled mode)
python3 scripts/build_baseline.py --backfill          # every missing date (idempotent, UNBOUNDED — by hand only)
python3 scripts/build_baseline.py --backfill --dry-run

# Enrichments — all share: bare = latest date · --date · --backfill (idempotent) ·
# --dry-run · --force (clear columns/sidecar and re-scrape)
python3 scripts/collector/daily/fetch_iv_percentile.py      # one-shot backfill: make iv-percentile ARGS="--backfill"
python3 scripts/collector/daily/enrich_oi.py                # latest compiled date (D vs D-1)
python3 scripts/collector/daily/fetch_counterpart_iv.py
python3 scripts/collector/daily/fetch_price_catalyst.py     # make price-catalyst

# Full analysis pipeline
python3 -m scripts.analysis_pipeline                      # latest date, claude → AnalysisClaude
python3 -m scripts.analysis_pipeline --date 2026-04-21
python3 -m scripts.analysis_pipeline --date 2026-04-21 --tickers NVDA,AMD,SPY  # → AnalysisTickerSpecific
python3 -m scripts.analysis_pipeline --start 2026-04-14 --end 2026-04-18 --days 5
python3 -m scripts.analysis_pipeline --date 2026-04-21 --dry-run   # fetch+analyze, no write
python3 -m scripts.analysis_pipeline --model claude-opus-5         # override engine model
python3 -m scripts.analysis_pipeline --skip-llm                    # fetch + audit CSV only, no LLM
python3 -m scripts.analysis_pipeline --date 2026-04-21 --allow-duplicate-date  # analyse a date
                                                   # the tab ALREADY holds — see the guard below

# Local-only prompt-evaluation runs (never touch Sheets — see the note below)
python3 -m scripts.analysis_pipeline --date 2026-04-21 --output-dir backtests/prompt_eval/run1
python3 -m scripts.analysis_pipeline --date 2026-04-21 --output-dir backtests/prompt_eval/run1 \
    --framework-file config/prompts/candidate-framework.md \
    --method-file config/prompts/analysis-methods/candidate.md
python3 -m scripts.analysis_pipeline --date 2026-04-21 --output-dir <dir> --skip-llm  # prompt snapshot only

# Scrape historical data to Google Drive
python3 scripts/collector/daily/scrape_flow.py --date 2026-04-21
python3 scripts/collector/daily/scrape_flow.py --start 2026-01-02 --end 2026-05-30 --skip-existing

# Backtest (idempotent: a play already on the results tab is SKIPPED — see the guard below;
# an open_at_data_end row is re-priced in place unless --no-reprice-open; a finished row
# whose leg cache changed is re-priced, without a fetch, unless --no-reprice-stale)
python3 -m scripts.backtest --config config/backtest.yml
python3 -m scripts.backtest --config config/backtest.yml --date 2026-04-21
python3 -m scripts.backtest --config config/backtest.yml --dry-run           # no sheet/CSV write
python3 -m scripts.backtest --config config/backtest.yml --cache-only        # no Barchart scraping
python3 -m scripts.backtest --config config/backtest.yml --date 2026-04-21 --redo  # replace those rows

# Proxy-backtest untested plays
python3 -m scripts.backtest.proxy --config config/backtest.yml               # all dates, idempotent
python3 -m scripts.backtest.proxy --config config/backtest.yml --date 2026-04-21
python3 -m scripts.backtest.proxy --config config/backtest.yml --dry-run     # no sheet/CSV write
python3 -m scripts.backtest.proxy --config config/backtest.yml --cache-only  # no Barchart scraping
python3 -m scripts.backtest.proxy --config config/backtest.yml --date 2026-04-21 --redo

# Backtest a LOCAL analysis CSV instead of a Sheets tab (config analysis.csv, or the flag)
python3 -m scripts.backtest --config config/backtest-local.yml \
    --analysis-csv backtests/prompt_eval/run1/2026-04-21-rows.csv
python3 -m scripts.backtest.proxy --config config/backtest-local.yml \
    --analysis-csv backtests/prompt_eval/run1/2026-04-21-rows.csv

# Research-tier caches
python3 scripts/collector/history/fetch_underlying_ohlc.py     # every book ticker; --date/--dry-run; --merge keeps rolled-off dates
scripts/collector/daily/refresh_etf_prices.sh                  # launchd each morning: the six BaselineDaily ETFs, merged
python3 scripts/collector/history/fetch_counterpart_history.py --dry-run
python3 scripts/collector/history/fetch_counterpart_history.py --limit 200   # resumable
python3 scripts/collector/study_legs/f4_deployment/fetch_substitute_legs.py --dry-run   # narrow_to_fit F3; --limit N, --scope between
python3 scripts/collector/study_legs/f3_structure/fetch_structure_sweep_legs.py        # structure_sweep S2: dry-run; --live --limit N fetches
python3 scripts/collector/study_legs/f1_selection/fetch_mechanical_baseline_legs.py --dry-run   # mechanical_baseline; --limit N, --scope all
python3 scripts/collector/study_legs/f1_selection/fetch_selloff_put_diagonal_legs.py --dry-run  # selloff_put_diagonal; --limit N, --scope all

# Studies (see §Research tier for the account_sim arms)
python3 -m scripts.backtest_study list
python3 -m scripts.backtest_study run hedge_sizing      # also: --all, --date, --dry-run, --cache-only, --redo
python3 -m scripts.backtest_study run account_sim -- --config config/my-account.yml
python3 -m scripts.backtest_study run account_sim -- --compounding
python3 -m scripts.backtest_study run account_sim -- --structure-universe
python3 -m scripts.backtest_study run account_sim -- --live-select [--live-select-no-llm]
python3 -m scripts.backtest_study run hedge_portfolio -- --admitted   # bare run does both arms
python3 -m scripts.study_review account_sim            # --skip-run reuses report; --dry-run no LLM
python3 -m scripts.study_review <study>                # auto-inlines research/<study>-errata.md if one
                                                      # exists (`_`->`-` tried); --errata <path> ·
                                                      # --no-errata to override
python3 -m scripts.study_map --check                  # or: make study-check
make dashboard · make study-docs · make study-check
make study-chart CHART=regime OPEN=1 · make study-chart CHART=compounding OPEN=1 · make study-chart ARM=structure
python3 -m scripts.study_charts.account_sim [--standalone --open] [--positions <csv>] [--no-site]
python3 -m scripts.study_charts.regime
python3 -m scripts.study_charts.compounding

# Daily trade journal
python3 -m scripts.journal                        # fetch → reconcile → risk → report → write
python3 -m scripts.journal --date 2026-08-14
python3 -m scripts.journal --offline              # read portfolio/input/ only, no network (alias --no-flex-web)
python3 -m scripts.journal pull                   # broker pull only
python3 -m scripts.journal --from-raw journal/raw/ibkr-2026-08-14-1615.json   # offline replay
python3 -m scripts.journal --dry-run              # no Sheets/CSV write, no LLM
python3 -m scripts.journal --no-llm               # deterministic only
python3 -m scripts.journal recommend              # deploy card for the NEXT session
python3 -m scripts.journal --from-flex portfolio/input/trades_*.csv       # offline (naming files implies it)
python3 -m scripts.journal --from-flex-positions portfolio/input/positions_*.csv
python3 -m scripts.journal --from-flex portfolio/input/trades_*.csv --flex-web  # named files, still fetch
python3 -m scripts.journal --net-liq 52000        # Flex reports no account equity
python3 -m scripts.journal --no-greeks            # skip the Barchart fetch

# Cleaning
python3 scripts/clean_generated.py --list         # targets, sizes, rebuild commands
python3 scripts/clean_generated.py --dry-run
python3 scripts/clean_generated.py --caches --yes # + the refetchable network caches
python3 scripts/clean_generated.py --only logs,site
python3 scripts/clean_generated.py --force        # ignore the citation pin scan
```

### The already-analysed guard

`append_rows` appends. It does not upsert, and a Sheets tab has no undo, so a second
analysis run on a date the target tab already holds leaves BOTH runs' rows on it. That is
not a duplicate anyone can dedupe later: the analysis step is not deterministic (there is
no temperature knob over the headless CLIs), so two runs of one date propose **different
plays**, not copies. The tab then holds two populations pooled into one — a decision about
what the book IS, taken silently, reaching every study that loads the export.

It happened three times before the guard existed. 2024-09-16, 2025-09-10 and 2025-09-18
were each analysed twice in the 2026-08 backfill; on 2025-09-18 the two runs disagreed
about the `MARKET` regime itself (`RANGE + L-VOL` against `BULL + C-VOL`). The 37 rows of
the earlier run on each date were deleted on 2026-09-07 — see
[`research/current.md`](../research/current.md).

So the pipeline **refuses** a date the target tab already holds:

| | Behaviour |
|---|---|
| a date already on the tab | refused, and the run exits 1 if that leaves nothing to do |
| a `--start`/`--end` range | the analysed dates are refused, the new ones run, exit 0 |
| `--tickers` (→ `AnalysisTickerSpecific`) | keyed on (date, TICKER) — a new name on an analysed date runs |
| `--dry-run` | warns, then runs; a run that writes nothing cannot double anything |
| `--skip-llm`, `--output-dir` | not checked at all — neither can reach `append_rows` |
| `--allow-duplicate-date` | the deliberate override: appends beside the existing rows |

Two properties matter as much as the refusal itself. The check is **one** Sheets read, taken
**before the first fetch** and long before any LLM spend — a guard that costs a run to reach
is not a guard. And `--skip-llm` / `--output-dir` are exempt so that a prompt-evaluation or
a Drive probe never needs Sheets credentials to be told about a tab it will not touch.

`--allow-duplicate-date` is almost never the right answer. The repair for a bad run is to
delete its rows from the tab first, keyed on `created_datetime`, which is what that column
is for.

### The late-VIX guard

Yahoo can publish a session's close a day late. On 2026-12-22 the analysis read the 12-21 VIX as
its own date's, and labelled the regime from it. So a date with no VIX of its own is **stopped**
before any model call or write (`lib/vol_snapshot.py::VixNotPublished`).

| | Behaviour |
|---|---|
| Yahoo has no row for the date, or its VIX is blank | stopped, exit 1; run the date again later |
| one late date in a range | only that date is stopped; the others are written, and the run still exits 1 |
| `--allow-stale-vix` | runs on the latest earlier VIX, labelled in the prompt with its date |
| Yahoo returns nothing at all (an outage) | soft, as before: the run goes on with no volatility section |

Only a complete reading of the date itself is saved in `.cache/`, so a retry sees the late close.

### The already-backtested guard

The results tabs have the same hole for a different reason, and it is closed the same way.
`append_rows` appends there too, so re-running a date `BacktestResults` already holds used
to leave both runs' rows on it. The two are not copies: a re-run reprices the same play on
whatever the exit config, the cached Barchart history and the classifier say **today**, so
the rows can disagree about the exit, the basis and the P&L while looking equally
authoritative. `exit_basis` exists precisely because that happened once already — a row
written before 2026-07-22 carries a different exit profile from one written after it, on
the same tab.

It has bitten. The 2025-12-22 `SPY` duplicate found on 2026-09-06 came from a re-run of
`scripts.backtest`, and 15 older duplicates came with it. Nothing stopped it, because until
2026-09-07 that module never read its own destination tab.

Both writers now check, and both key on the **same** row identity:

| | Behaviour |
|---|---|
| a play already on `BacktestResults` | dropped before Pass 1 — `scripts.backtest` |
| a play already on `BacktestProxy` | dropped before evaluation — `scripts.backtest.proxy` |
| every candidate is a duplicate | logged, exit 0 |
| `--redo` | re-simulates them and **deletes** the existing rows before appending; needs `--date` or `--start`/`--end` |
| a play stored `open_at_data_end` | re-priced in place, on both tabs (below); `--no-reprice-open` skips it |
| a finished play whose leg cache changed | re-priced in place, no fetch (below); `--no-reprice-stale` skips it |
| `output.sheet_tab: null` | not checked, and no Sheets read at all — the local CSV is rewritten, not appended |

The check sits **before the Barchart fetch**, which is the expensive step, for the same
reason the analysis guard sits before the first LLM call.

`--redo` deletes and then appends, in that order; the reverse would produce exactly the
duplicate it exists to prevent. It refuses to run unbounded, because an unbounded `--redo`
rewrites the whole tab — that is a re-backtest of the book, not a repair.

**A play belongs on one tab, and a re-price can move it.** `scripts.backtest --redo` may now
price a play the proxy stood in for, because the history cache grew. The proxy then skips
that play as tested, but its old proxy row stays. The proxy handles that cross-tab duplicate
by mode:

| Proxy run | Proxy row whose play is now on `BacktestResults` |
|---|---|
| `--redo` | deleted, inside the date bound only; each deletion is logged |
| `--redo --dry-run` | logged as "would delete"; nothing deleted |
| plain run with a date bound | deleted, inside the bound (re-pricing is on by default) |
| plain run, unbounded or `--no-reprice-open` | warned, never deleted |
| `sheet_tab: null` | warned; the local CSV is not edited |

So re-price a date in this order: `scripts.backtest --redo`, then `scripts.backtest.proxy
--redo` on the same bound. The check reads `BacktestResults` as an input, as the proxy
already does, so the dependency still runs proxy → results.

**Open rows are the first exception to "backtested once".** Added 2026-10-21. A row stored
`path_status = open_at_data_end` ran out of price data before any exit fired. Before this,
the guard skipped it forever, and the cache never refetched its file, because the plan only
checked a file's start. Now both writers re-price such a row in place:

- **Candidates.** `identity.open_keys` picks the open rows; `core._split_already_backtested`
  and the proxy keep them as candidates. `core.py` re-prices only `BacktestResults` rows.
  The proxy re-prices only its own tab's rows.
- **Fresh data.** `plan_option_histories(needed_ends=...)` queues a file that stops short of
  its path end as `stale`. It is refetched only while the file predates that end; a fetch on
  or after the end is final. The proxy runs the same plan on the contracts its legs snap to
  (`proxy._refresh_forward`). A failed refetch keeps the file and its bars.
- **Replace only on change.** `identity.split_repriced` keeps a re-priced row only when
  `reprice_changed` holds: priced, no earlier `path_data_end`, and a later
  `path_data_end` or a new `path_status`/`exit_reason`. Only those keys are deleted, in the
  `--redo` order: local CSV, delete, append. An unchanged or unpriced re-price writes nothing.
- **Preview.** `--dry-run` on either CLI prints `re-price open: N (stale-forward caches: M)`.

**Finished rows whose cache changed are the second exception.** Added 2026-10-21. Plays
share cache files. A forward refresh for an open row rewrote four files that five finished
rows had been priced from, and `mechanical_benchmark`'s G5 mirror then disagreed with them.

- **Watched.** `identity.watch_keys` = priced rows that are not open. They stay candidates
  but add no start or forward demand; `FetchPlan.hold` keeps a contract only they use off
  the scrape queue. They are never fetched for, and the proxy evaluates them with no probe.
- **Changed.** `identity.cache_changed_keys`: a leg file (from the row's `legs`) whose mtime
  is at least one second past `created_datetime`, both local time. It is judged after the
  run's fetches, so a file this run refreshed moves the rows sharing it in the same run.
- **Same position.** `identity.pin_stored_expiry` pins the stored expiry, because a play
  naming none takes the nearest CACHED one and a new file can move it. A re-price that
  still rebuilds other legs keeps the stored row (`same_legs`); `--redo` decides those.
- **Replaced** when `reprice_changed` finds any `identity.SIMULATED_COLUMNS` cell changed
  (marks included). That list leaves out the identity, `created_datetime`, and columns
  copied off the analysis row.
- **Proxy stamp.** The proxy stamps `created_datetime` after its probes, so a row is not
  older than the files it read.
- **Restores.** `backup_research_caches.py pull` keeps archived mtimes. A restore that did
  not would turn every row into a candidate: one re-simulation each, writes only where changed.
- **Preview.** `--dry-run` prints `re-price cache-changed: N`. `--no-reprice-stale` opts out.

`path_data_end` reads only the option-history cache. The underlying OHLC cache does not feed
it, so it needs no forward check. Tests: `tests/test_backtest_dup_guard.py`,
`tests/test_backtest_proxy.py`, `tests/test_backtest_history_cache.py`.

**The identity key lives in `scripts/backtest/shared/identity.py` and there is exactly one
copy.** It is `(analysis date, TICKER, 60-char play prefix)`: the date is parsed on both
sides so the Sheets locale reparse (`6/25/2026` on the tab against `2026-06-25` in the
candidate) cannot cause a phantom re-test, and the play prefix separates two plays proposed
on the same ticker and date. `core.py` must not import `proxy.py` — the proxy reads
`BacktestResults` as an *input*, so that dependency runs one way only, which is why the key
lives in `shared/` rather than in either module. The prefix rule is deliberately the same
60-char normalisation `scripts/backtest_study/lib/book.py::norm_play` uses to join a book
row back to its `AnalysisClaude` row, so "a row the studies can join" and "a row the writers
call a duplicate" are the same notion of row identity in the reader and in the writer.
Contract and tests: `tests/test_backtest_dup_guard.py`.

### Local-only prompt evaluation runs

A candidate analysis prompt is scored by running the real pipeline on real dates and
backtesting the result — but neither half may reach Google Sheets. A Sheets tab appends
and has no undo, and BacktestResults / BacktestProxy are the evidence base every shipped
rule rests on, so the guard is structural rather than a `--dry-run` habit. It is
independent of the [already-analysed guard](#the-already-analysed-guard) and has to be:
that one refuses a date the tab already holds, but a candidate prompt's rows for a NEW
date would pass it and must not reach the tab either.

- **`--output-dir <dir>` on `scripts.analysis_pipeline` NEVER writes Sheets** —
  unconditionally, not only under `--dry-run`. The run writes `<date>.json` (the parsed
  analysis), `<date>-prompt.md` (the assembled prompt verbatim), `<date>-response.json`
  (the engine's raw final message), `<date>-rows.csv` (exactly the rows `append_rows`
  would have received, in `ROW_COLUMNS` order) and appends one line to
  `<dir>/manifest.jsonl` recording the date, engine, model, both prompt files with their
  short sha256, the argv and the row count. The audit rollup CSV is redirected to
  `<dir>/audit/` so a candidate run never overwrites the production `audit/` file for the
  date. `--framework-file` / `--method-file` override the prompt inputs (a path that does
  not exist exits 2 rather than falling back to the shipped file). `--skip-llm
  --output-dir` writes the prompt + manifest only — a cheap prompt snapshot for a date.
- **Every analysis row names its own prompt and model** (robustness A3, 2026-10-20). The
  last three `ROW_COLUMNS` are `framework_sha256` and `method_sha256` (the same 12-char
  sha256 prefixes the manifest records) and `model`: the id the CLI reports having served,
  read off the result event's `modelUsage` (the entry with the most output tokens), else
  the requested name. Run-level, so identical on every row of a run, MARKET included. Rows
  written before 2026-10-20 leave all three blank — that means "not recorded", never
  "the current prompt".
- **A derived backtest config with `sheet_tab: null` never writes Sheets** — the local CSV
  is still written (unlike `--dry-run`, which suppresses that too), and `output.local_csv`
  / `proxy.local_csv` may be any path, including one inside a run directory. Reading is
  bounded the same way: `analysis.csv` (or `--analysis-csv`) makes the analysis source a
  local rows CSV and WINS over `analysis.tab` / `--tab`; on the proxy,
  `proxy.results_source_csv` supplies the "already tested" set from a local CSV instead of
  `results_source_tab`, and a null `proxy.sheet_tab` makes the idempotency set come from
  `proxy.local_csv` (a missing file = nothing evaluated yet). Every one of these keys is
  documented as a commented example in `config/backtest.yml`; the shipped values are
  unchanged and still point at the production tabs.

Both halves are pinned by `tests/test_analysis_pipeline_local_output.py`,
`tests/test_analysis_io_csv.py` and `tests/test_backtest_local_only.py`, which wire the
`sheets_client` entry points to raise.

## Cleaning — what `make clean` may delete

`make clean` runs TWO cleaners, because the two halves need different rules:
`scripts/clean_generated.py` for the repo's scratch, and
`scripts/clean_study_output.py` for `backtests/study_output/` (whose pin scan protects
reports the tuning log cites or a study's gate greps for). The shared flags
`--dry-run` / `--yes` / `--force` in `ARGS` reach both; anything else goes to the first
alone, so `--caches` never hits the study cleaner's argparse.

`scripts/clean_generated.py` is a declarative table — one `Target` per class of output,
each recording `what` it is and the `regen` command that rebuilds it. The report prints
`regen` because that is the only question worth asking before deleting generated output.
**A target with no answer to "how do I get this back" does not belong in the table**, and
a test enforces it.

Two tiers: the default (local recompute — logs, `site/`, chart PNGs, stamped backtest
exports, bytecode, `portfolio/output/`) and `--caches` (needs the network to restore —
`audit/`, the sweep checkpoint, the regime table).

Four guards stand between a glob and an `unlink`. The first three run on EVERY candidate
on every run, dry or not, and a violation is a hard error that deletes nothing — not a
path quietly filtered out, because a glob matching a protected path is a bug in the table:

1. **inside the repo** — must resolve under the root; blocks `..` and symlink escape.
2. **not git-tracked** — `git ls-files` is the authority; a tracked file is source,
   whatever a glob thinks. Self-maintaining: it keeps `backtests/__init__.py` and
   `portfolio/*.py` safe without naming them.
3. **not protected** — `PROTECTED_PREFIXES`, matched by whole path SEGMENTS so root
   `journal` never shadows `scripts/journal`. These trees are all gitignored, so guard 2
   is blind to them; this list is their only protection.
4. **not cited** — the one soft guard. Files referenced by path in `research/`, `docs/`,
   `scripts/` or `config/` are PINNED and reported instead of deleted, because
   `backtests/` has no git history and a provenance line in the tuning log is the only
   thing marking an export as evidence. `--force` turns this off; nothing turns off 1–3.

**`backtests/` is not uniformly disposable.** Git tracks only `backtests/__init__.py` and
`.gitkeep`; everything else under it is ignored by `backtests/*` and has no git history.
Four trees are held out of the cleaner entirely, at no flag:

| Tree | Why it cannot be rebuilt |
|---|---|
| `option_history_cache/` | about 3.4GB (233,000 files, 2026-12-22) of scraped option history, hours to refetch |
| `to_evaluate/` | hand-exported Sheets CSVs every study loader reads by filename — an input |
| `live_loop/` | point-in-time IBKR snapshots; a past date cannot be refetched |
| `underlying_ohlc_cache/` | the stock feed serves only the newest 1000 bars, currently adjusted; a refetch drops old book dates and rewrites the basis `rescaled_tickers.txt` was checked on (protected since 2026-10-20) |

The frozen `v1_*`/`v2_*` evidence
exports and the hand-written date-list `*.md`s are not matched by any glob, and the pin
scan is the backstop if one ever is.

`option_history_cache/_unlisted.jsonl` is the negative cache: contracts Barchart does not
list. It lives inside the protected tree, so the cleaner never deletes it and
`backup_research_caches.py` archives it with the CSVs. Losing it costs hours of 15s
timeouts, not data.

| Aspect | Rule |
|---|---|
| Written by | `scripts/backtest/shared/unlisted.py`, from `fetch_option_histories` |
| Key | cache-file stem, e.g. `DRAM_20280915_59.00C` (ticker, expiry, strike, right) |
| Fields | `first_seen`, `last_checked`, `n_checks`, `reason` |
| Recorded | `no_feed`: page loaded 2xx, logged in, no feed fired; `http_404`: the page answered 404 |
| Never recorded | `net::ERR_*`/DNS/SSL, page 403/429/5xx, any feed status, login failures, "no rows" |
| Marker-less 404 | recorded only if the same session was logged in earlier |
| Page 404 cost | returns at once; no 15s wait for the feed |
| Online proof, both | no fetch failure within 2 min either side |
| Online proof, `no_feed` | also a later 2xx page and a live feed within 30 min |
| Online proof, `http_404` | a live feed within 30 min, either side; pending ones are flushed at exit |
| Why a 404 needs feed proof | a route change 404s every contract with no trouble in the run |
| Writes | merged under a `flock` on `_unlisted.jsonl.lock`, staged per process |
| Bad line | skipped on read, so dropped on the next write; never a crash |
| Re-check | after 30 days; expired and confirmed twice, after 180 days |
| Effect of a skip | identical to a failed fetch; one count line per call |
| Override | `--retry-unlisted` on `scripts.backtest` and `.proxy`, or `BACKTEST_RETRY_UNLISTED=1` |

A contract that later fetches rows is removed from the file.

`fetch_option_histories` also guards against a dead browser and a dead network:

| Aspect | Rule |
|---|---|
| Dead browser | `TargetClosedError`, "browser has been closed", or a `nav_error`/`error` whose `last_history_error` says so |
| Response | reopen the session (same login path), up to 2 times per call, retrying the same contract |
| After the budget, or a failed reopen | stop with one error line; the rest price as a failed fetch |
| Left unfetched | never cached as empty, never recorded as unlisted, existing cache files untouched |
| Network outage | after 20 fetches, more than 25% failing with `net::ERR_*`, DNS or timeouts raises `NetworkOutage` |
| Tuning | `BACKTEST_OUTAGE_MAX_SHARE` (0.25), `BACKTEST_OUTAGE_MIN_FETCHES` (20) |
| Callers | `scripts.backtest` and `.proxy` exit 6 before any write; 5 stays the Barchart login refusal |
| Skip-list | the `finally` commit still runs and drops the poisoned evidence |

Two exclusions worth knowing:

- `site/journal-*.html` is excluded from the `site` target. `make study-docs` rebuilds the
  study map and chart pages but NOT the journal pages — those need a real journal run
  against that date's broker pull, so a deleted page for a past date may be unrecoverable.
- `__pycache__` under a protected tree is PRUNED during the walk rather than collected and
  then refused. The bytecode there is genuinely disposable, but the guard is blunt by
  design; skipping a few KB is cheaper than carving an exception into a rule whose whole
  value is having none.

## Analysis pipeline — full data-contract detail

`python3 -m scripts.analysis_pipeline` (or `make analyze`) is the only way an analysis is
produced — it is never done in-context. The LLM step is an isolated headless session, so the
framework/method/raw data never enter the calling agent's context. Model-agnostic via
`--engine`: `claude` is the only registered engine and uses `claude -p` + `claude.md` →
AnalysisClaude. All operator-tunable settings live in
`scripts/analysis_pipeline/config.py`; `--model` overrides (default claude→`claude-opus-5`).

The prepared rollup carries, per ticker:

- a direction-agnostic conviction `Score` (0–12 raw), ranked on **extrinsic premium**
  (intrinsic stripped so deep-ITM financing flow can't buy rank) with an `otm` component
  crediting OTM-probability-weighted extrinsic flow
- pollution/exposure columns `Ext$`/`Fin%`/`ΔNot$`/`Hzn`/`OTM$`
- direction-bearing vol columns `IVspr`/`IVskew` (not scored)
- `IVpct` (Barchart options-overview IV percentile, 0–100 — the rich/cheap read that picks
  TF debit vs TF-S credit in framework Step 4; not scored, not directional) with its
  `iv_pct_status` provenance marker riding beside it (`IVPctStatus` in the rollup CSV) onto
  the analysis row
- a market-level **Hedge pressure** score (0–100) — see `docs/conviction-score.md`

Each play declares `flow_intent` (DIRECTIONAL/VOLATILITY/HEDGE/SYNTHETIC STOCK — a
classification of what the flow IS, **not** a confidence cap; folded upper-cased into the
play cell's bracket line) and emits `horizon` (14|60|180|720 — the DTE bucket of the
dominant expiry in the cited evidence) as its own column. Confidence is a `score` object
carrying the ONE model-scored Step-5 component (`{vol}`, intent-weighted: max 15 for
DIRECTIONAL/HEDGE/SYNTHETIC STOCK, 25 for VOLATILITY) plus required `key_level` +
`direction`; `price` and `catalyst` are pipeline-computed from fetched price-history and
earnings data grounded by those fields (`lib/price_catalyst.py`). All three land as
`score_price`/`score_vol`/`score_catalyst` beside `score_total` (0–50, 0–55 for VOLATILITY;
≥35 strong, 20–34 moderate, <20 weak — bands read, never emitted; decision-irrelevant, a
deterministic tie-break only).

**v4 trim (2026-08-11):** `score_flow` and `score_dealer` were dropped from the prompt AND
`ROW_COLUMNS` — the ML combination study found the score block adds nothing reproducible,
and `score_dealer` was judged off a vol-snapshot proxy rather than real per-name dealer
gamma. The cut-over is the standard `vN_` rename (see CLAUDE.md §Prompt versions): tabs
renamed in place, empty ones recreated with headers written fresh from `ROW_COLUMNS`, no
positional migration, `BaselineDaily` deliberately not versioned. The two names are KEPT in
`RESULT_COLUMNS` (`scripts/backtest/core.py`) so study loaders work on pooled v3+v4 exports
(blank on v4 rows). v4's 0–50 `score_total` is not comparable to v3's 0–100 — deliberate.

The analysis also emits a market-level `themes` array (`{theme, tickers, breadth, read}`)
grouping the day's flow into narrative clusters — presentation-only, never a multiplier on
any play's score. `--days N` (default 5) appends a multi-day persistence section tracking
recurring names.

### The no-data skip and the zero-plays refusal

Two guards sit in `core.main`'s per-date loop, both checked **before** they can do harm:
the first before the LLM call, the second before the Sheets write.

**No-data skip.** `fetch_data`'s SCORED path — the one `core.main` calls; never
`--raw`/`--ticker` — renders a `"_No data available._"` marker only for the two FLOW-kind
sections (stocks-flow, etfs-flow): the unusual-kind sections feed scoring only and never get
a heading of their own here. So this path can produce **at most 2** such markers, never the 4
a `--raw`/`--ticker` dump could. The skip used to require 4, which meant it could never fire
on the path the daily pipeline actually runs — a date whose Drive files were entirely
missing or empty got "analysed" on blank tables instead of skipped, and (once a
duplicate-date guard exists ahead of the write — see the note below) the empty result would
then lock the date against every future re-run. The check now requires 2: both flow sections
empty, which is what "no data for this date" actually means on this path. A focus run
(`--tickers`) narrowing to zero MATCHING tickers renders a different message
(`"_None of the focus tickers had flow in..._"`) and is correctly NOT caught here — that is
real market data with nothing for the requested names, not a missing Drive file.

**Zero-plays refusal.** An analysis that comes back with an empty `plays` list is not
rejected by validation (below) — a thin day can legitimately have nothing to say, and making
that a retry target would turn retrying into the only way to paper over a genuinely empty
day. Instead, `core.main` refuses to WRITE it: only the `MARKET` row would reach the tab, and
nothing distinguishes that later from "this date was analysed and had nothing", which is
exactly the state an already-analysed guard (keyed on "does the tab hold a row for this
date") would treat as done — locking the date against a real re-run with no play evidence to
show for it. `--output-dir` is exempt: it never reaches Sheets regardless of play count, and
for prompt evaluation a zero-play result is itself useful evidence about the candidate
prompt, so it is written to `<date>.json`/manifest like any other run (with `n_plays: 0`
recorded). A refused date is reported separately from a generic skip (`Refused (zero
plays): ...`) and, like a skip, does not count toward `done` — the run exits 1 if that leaves
nothing.

### Output validation

`_parse_and_validate` checks the parsed JSON against `config.ANALYSIS_PROMPT_CONTRACT`
before `run_engine` accepts it, and a failure here is retried exactly like an unparseable
response (`run_engine`'s except clause catches `ValueError`, which is what every check below
raises):

- **Top-level keys**: `regime`, `signals`, `themes`, `plays` must all be present (previously
  only `regime` was checked).
- **Per-play required keys**: every element of `plays` must carry all of `ticker`,
  `asset_class`, `pattern`, `regime`, `signal`, `structure`, `thesis`, `trigger`,
  `invalidation`, `score`, `key_level`, `direction`, `flow_intent`, `horizon`,
  `alternative_interpretation` — presence only, never non-empty content. `regime` in
  particular is allowed to be blank ("leave EMPTY if there is nothing ticker-specific to
  add"), and holding it to a non-empty bar would invite "fixing" a blank one by copying the
  MARKET-level `regime`/`signal` onto it — the exact regression `analysis_to_rows` guards
  against (CLAUDE.md Invariants).
- **Enum vocabulary**: `asset_class` (stock|etf), `pattern` (TF|TF-S|MR|GE|VC|PU|DP), `direction`
  (bullish|bearish|neutral), `flow_intent` (DIRECTIONAL|VOLATILITY|HEDGE|SYNTHETIC STOCK) and
  `horizon` (14|60|180|720) are checked against the contract's fixed vocabulary (normalised
  for case/whitespace/int-vs-string first). `structure` is deliberately NOT enum-checked — it
  is a name plus strikes, not a closed set — but an off-vocabulary `asset_class`/`pattern`/
  `flow_intent`/`horizon` breaks a downstream reader (the row expansion, the backtest's
  structure/horizon bucketing) silently rather than loudly, which is what this check is for.
- **Zero plays** is explicitly NOT a validation failure — see the zero-plays refusal above.

The winning retry attempt is recorded on the module-level `run_engine._last_attempt` (not
added to `run_engine`'s return tuple, to avoid changing its calling convention) and, on an
`--output-dir` run, persisted into that date's `manifest.jsonl` entry as `analysis_attempt` /
`analysis_max_attempts` — so a prompt evaluation can tell "won on the first try" from "took a
retry to get a conforming response" apart. `--skip-llm` runs (which never call the engine)
carry neither key.

Tests: `tests/test_analysis_guards_robustness.py`.

## Agent rules in full

`CLAUDE.md` keeps one line per rule. This section holds the full text, the reasons and the incidents behind each one.

### Commands, with notes

Canonical invocation per workflow. Full flag matrices: `docs/architecture.md` §Command variants.
Common flags on the data steps: `--date YYYY-MM-DD` · `--backfill` (all dates, idempotent) ·
`--dry-run` · `--force` (clear + redo).

```bash
source .venv/bin/activate       # required before any script
pytest                          # all tests; pytest tests/test_drive_client.py for one file
python3 scripts/auth_drive.py   # one-time Drive OAuth2

# Data collection (GitHub Actions: flow-pacemaker.yml paces each NYSE session's scrapes,
# self-started 10:00 UTC Mon-Fri; scrape.yml's hourly crons are the backup)
make pacemaker                                        # LAPTOP twin when Actions is down: paces today's
                                                      # scrapes + close scrape, then compiles (DRY=1 to preview)
SCRAPE_HEADLESS=false python3 scripts/collector/daily/scrape_flow.py --mode flow    # or --mode unusual
python3 scripts/collector/daily/scrape_flow.py --start 2026-01-02 --end 2026-05-30 --skip-existing  # historical
python3 scripts/compile_flow.py                       # dedupe hourly snapshots → compiled CSV (→ Drive)
python3 scripts/gc_flow.py                            # trash raws verified-present in compiled file;
                                                      # also thins unusual snapshots to the richest one
python3 scripts/build_baseline.py                     # market-baseline row → BaselineDaily tab
python3 scripts/collector/daily/enrich_oi.py                # next-day OI change + EOD greeks (needs D+1)
python3 scripts/collector/daily/fetch_iv_percentile.py      # per-ticker Barchart IV percentile (IVpct)
python3 scripts/collector/daily/fetch_counterpart_iv.py     # matched-pair leg settlement IV → sidecar
python3 scripts/collector/daily/fetch_price_catalyst.py     # price/earnings-catalyst columns
python3 scripts/backfill_mech_cell.py                 # fill mech_cell on older analysis rows
python3 scripts/regime_watch.py                    # daily REGIME-WATCH report (unvalidated; changes nothing); --as-of D, --json, --backfill N
python3 scripts/align_tab_headers.py --dry-run        # check tab headers against ROW_COLUMNS
python3 scripts/check_pipeline.py                     # WATCHDOG: did every collection stage run?
                                                      # exit!=0 = the GitHub failure email; --as-of to replay

# Full analysis pipeline: fetch → headless engine (claude) → write Sheets
python3 -m scripts.analysis_pipeline                  # latest date → AnalysisClaude
python3 -m scripts.analysis_pipeline --date 2026-04-21 --tickers NVDA,AMD   # → AnalysisTickerSpecific tab
python3 -m scripts.analysis_pipeline --skip-llm       # fetch + audit CSV only, no LLM
# A date the target tab ALREADY holds is REFUSED before the first fetch. --allow-duplicate-date
# is the override and is almost never right: delete the unwanted run's rows first.
python3 -m scripts.analysis_pipeline --date 2026-04-21 --allow-duplicate-date
# A date whose own VIX Yahoo has not published is STOPPED before the model call (§The late-VIX guard).
python3 -m scripts.analysis_pipeline --date 2026-04-21 --allow-stale-vix

# Backtest
python3 -m scripts.backtest --config config/backtest.yml            # add --dry-run to preview
python3 -m scripts.backtest.proxy --config config/backtest.yml      # untested plays → BacktestProxy tab
# BOTH are idempotent: a play already on the destination tab is SKIPPED. --redo re-simulates
# it and DELETES the existing rows first; it needs a date bound (--date, or --start/--end).
python3 -m scripts.backtest --config config/backtest.yml --date 2026-04-21 --redo
# --dry-run makes NO Barchart call (backtest and proxy): reads the tabs, prints per play cached vs
# to-scrape, writes nothing. Plays already on BacktestProxy are SKIPPED by default (no play has ever
# gone proxy -> real); --retry-proxied re-fetches them. --redo still touches BacktestResults only.
# An unbounded run that would scrape >500 contracts WARNS: bound it with --start.

# Research-tier caches (feed studies that need real bars / priceable counterparts)
python3 scripts/collector/history/fetch_underlying_ohlc.py        # stock OHLC per book ticker
python3 scripts/collector/history/fetch_counterpart_history.py    # opposite-leg option history (--limit N, resumable)
python3 scripts/backup_research_caches.py push            # dated Drive snapshot of the irreplaceable backtests/ caches;
                                                          # then PERMANENTLY deletes snapshots beyond the newest 3 + empties old ones from the trash (--keep N / --no-prune)
python3 scripts/backup_research_caches.py prune --dry-run # the prune step alone (permanent, bypasses the trash)
python3 scripts/backup_research_caches.py pull            # rehydrate them on a fresh checkout BEFORE any study/backtest run
                                                          # (additive — never clobbers newer local files; --force = full restore)

# Backtest tuning studies (research tier — reports, not production)
python3 scripts/export_tabs.py                        # re-pull the Sheets tabs → backtests/to_evaluate/
                                                      # (overwrites; staged + era-checked before install,
                                                      #  --dry-run/--list/--tabs A,B)
python3 -m scripts.backtest_study list                # available studies
python3 -m scripts.backtest_study run <name>          # → backtests/study_output/<name>-latest.txt
python3 -m scripts.backtest_study run account_sim -- --compounding   # arms: see docs/architecture.md §account_sim
python3 -m scripts.study_review <name>                # A/B replication grading + digest (--skip-run reuses report)
make dashboard                                        # rebuild site/dashboard.html (the study map is
                                                      # its studies section) + open
python3 -m scripts.study_charts.account_sim           # render a study result; never computes a new one

# Reset the checkout (both cleaners; see docs/architecture.md §Cleaning)
make clean-list                       # every clean target, its size, how to rebuild it
make clean-dry                        # preview; make clean ARGS="--yes" to skip prompts
make clean ARGS="--caches --yes"      # also drop the refetchable network caches

# Daily production loop, laptop half: mech-regime -> bounded backtest+proxy (START default today-45d)
# -> journal -> recommend -> cache backup. One writer (exit 3 if another runs), caffeinated,
# one log per run in backtests/run_logs/. DRY=1 previews; ARGS="--skip-backtest|--skip-backup".
make daily-loop
make daily-loop START=2026-09-23 ARGS="--skip-backup"

# Daily trade journal (PRODUCTION tier — the analysis → trade → evidence loop)
python3 -m scripts.journal                    # Flex fetch → reconcile → risk → report → write
python3 -m scripts.journal --offline          # read portfolio/input/ only, no network
python3 -m scripts.journal --quiet            # print NOTHING; output goes to Drive only
python3 -m scripts.journal pull-page          # download the latest page from Drive → site/
python3 -m scripts.journal recommend          # deploy card for the NEXT session — persisted to
                                               # the Recommendations tab + journal/recommendations.csv
python3 -m scripts.journal recommend --as-of 2026-08-14 --allow-stale  # replay a past morning
python3 -m scripts.journal recommend --no-persist                      # print only, record nothing
# recommend is built AS OF a date (--as-of, default today): analysis past
# RECOMMENDATION_MAX_AGE_DAYS is refused unless --allow-stale; analysis dated AFTER as-of is
# refused unconditionally (lookahead, not staleness — --allow-stale never reaches it).
# --dry-run/--no-sheets now also apply to recommend (skip/local-only the persisted row); --no-llm
# still skips the judge() annotation pass. Other: --date, --net-liq, --from-raw/--from-flex/
# --from-flex-positions

```

### Sharp edges per tier

Research tier (`backtest_study/`, `study_*`):

- `scripts/backtest_study/lib/harness.py` is the FROZEN exit-replay engine — do not edit; every
  recorded conclusion rests on it. `tests/test_harness_replay.py` pins its behaviour against a
  committed fixture; that test is the regression check, not a study gate. Write-ups go to
  `research/current.md`.
- **A study runs on ONE ERA, names it, and refuses if the exports are not it.**
  `scripts/backtest_study/lib/era.py` is the single encoding. The BARE export filename
  (`analysis - BacktestResults.csv`) does NOT name a fixed population — a `vN_` rename makes it
  mean whatever the live tab holds now, which on 2026-08-15 turned four months of v3 evidence
  into 14 dates of v4 with no code change, failing 5 studies loudly and silently rewriting 14
  more. `load_book()` resolves paths from `STUDY_ERA` (default `current`), refuses (exit 3)
  when the exports are not the era asked for or disagree with each other, and refuses (exit 2)
  an era too thin to conclude from. Run a past era with `--era v3`; every report's header names
  the era it ran on. Do NOT pin a study to a frozen snapshot to dodge this, and do not lower
  `MIN_ERA_DATES` to make a young era run.
- **Never hardcode an expected figure off one export.** A stored `expected_positions: 220`
  fingerprints a snapshot, not a hypothesis: the book grows, the constant breaks, and the
  operator learns to edit it — which is what destroyed it as a check. Four gates did this and
  are gone. A code-behaviour claim goes in `tests/`; a data claim goes in `research/` with its
  population stated. A pre-registration (`research/pre-registrations/`) is IMMUTABLE IN
  SUBSTANCE — no gate, bar, arm definition, or verdict changes meaning after it is written —
  but not in prose: the file may be consolidated editorially (a later refinement folded into
  the section it amends, so the file states one final design; what changed and when lives in
  git, not inline). A build-time ruling that changes what a gate refuses or how a clause is
  read is folded in too, tagged `Resolved at build (date)` beside the text it amends — never
  kept in a separate errata file (one was, for exit_drawdown, 2026-09-05 -> 2026-09-08, and
  was unreadable beside the registration). Read only by `scripts/study_review/` — no study code reads a number out
  of one.
- `account_sim` is config-driven and stateless: `config/account-sim.yml` IS the simulation.
  There are no `--capital`/`--risk-dollars`/cap flags. Every ARM (`--compounding`,
  `--structure-universe`, `--live-select`) writes its own report/CSV stem; a different
  `--config` does NOT — it overwrites the default export (the report records which config
  produced it). Arms, gates (G2–G5 — G1 was a stored book-calibration checksum, removed
  2026-08-15; the survivors were deliberately NOT renumbered), and the live-select judge
  cache: `docs/architecture.md` §account_sim.
- `site/` is GENERATED OUTPUT and gitignored — a fresh checkout has no pages until
  `make study-docs` or any study run. It was called `docs/` until 2026-08-15; `docs/` is now
  TRACKED hand-written prose, so never point a generator at it.
- Study-map verdicts are hand-written in `scripts/study_map/catalog.py`; a study with no entry
  there fails the test suite. Last-run excerpts are quoted verbatim, never paraphrased.
- **`backtests/` is NOT disposable.** Git tracks only `backtests/__init__.py` and `.gitkeep`;
  everything else is ignored by `backtests/*`, which the `.gitignore` comment used to call scratch.
  These trees have no git history to recover from:
  - `to_evaluate/` holds hand-exported study inputs.
  - `option_history_cache/` holds about 3.4GB of scraped option history.
  - `live_loop/` holds point-in-time broker snapshots.
  - `underlying_ohlc_cache/` holds stock bars from a rolling 1000-bar feed.
  - The `v1_*`/`v2_*` frozen evidence exports and the hand-written `*.md` date lists have no history either.

  `scripts/clean_generated.py` encodes which paths are safe. Extend its table rather than
  writing a new `rm -rf`, and never widen a glob without re-reading its `PROTECTED_PREFIXES`.
  Run `backup_research_caches.py push` after every scrape.

  A scrape can still lose cache files, and one did:
  - The price-history feed request the page fires carries the page's default range
    (`startDate=` three months back).
  - `lib/barchart/session.py::_augment_history_url` pins it to `HISTORY_START_DATE`, because a
    verbatim re-issue returns no rows for an expired contract.
  - `scripts/backtest/shared/history.py` unlinks a shallow cache file before refetching. That is
    how 178 files were lost between the 2026-09-05 snapshot and 2026-09-08. They were restored;
    the unlink fix is filed in `research/next-steps.md` §2.11.
- Study charts reconcile every CSV-recomputed figure against the report before writing —
  mismatch exits non-zero. Never add a statistic the study refuses to print (no annualised
  figure / Sharpe / time-to-recover), and never add a regime table to a page without adding
  the cut to the study first.
- **`lib/mtm_curve.py` and `account_sim.equity_curve` are TWO implementations of the same
  booked series, on purpose.** `tests/test_mtm_curve.py` reconciles them against the real
  export; G-MTM reconciles the marked exit against the row's own stored columns. Keep both
  and keep them INDEPENDENT — one must never call the other, and the comparison is never
  loosened to get a green test. Mind the BASIS: `daily_pnl_csv` is gross of transaction costs while
  `realized_pnl_abs` is net of them, so `book_curves` charges the row's `cost_total`
  (`row_cost`) under `TARGET_STORED` and leaves the marks gross under `TARGET_POSITION`,
  whose target is the pre-cost frozen harness. A G-MTM failure means the row's columns
  disagree — read it, never widen the tolerance.

Journal / production tier (`scripts/journal/`):

- Flex is the ONLY broker transport and it fetches by default (`IBKR_FLEX_TOKEN` +
  `IBKR_FLEX_QUERY_TRADES_ID`, optional `IBKR_FLEX_OPEN_POSITIONS_QUERY_ID`); `--offline`
  reads disk only. The IBKR MCP is claude.ai-hosted and unreachable from scripts. Transport
  details, netting/coverage semantics, and the flat-book guards: `docs/architecture.md` §Daily
  trade journal.
- A short Flex statement OMITS positions it didn't touch. Fix a coverage gap by dropping a
  fresh export into `portfolio/input/`, NEVER by re-scoping the saved Flex query.
- `journal/` is gitignored in full (account ids, live position sizes). The leading slash in
  the `.gitignore` rule is load-bearing: a bare `journal/` would also exclude
  `scripts/journal/`, the pipeline's own source.
- Exposure caps (0.25 per-position / 2.50 net) come from `config/account-sim.yml` but bind
  against live NetLiquidation, not the study's $25k. The per-position cap is evaluated on a
  TICKER's SIGNED total, not per (ticker, expiry) row. `s03_risk.py::assess` and
  `s04b_page.py::_breach_count` are two DELIBERATE implementations of that rule — s04b_page.py
  recomputes so drift surfaces as a ReconcileError; change both, by hand; never make s04b_page.py
  call s03_risk.py's helper.
- ONE model call in the whole pipeline: the judgment pass in `s06_recommend.py` (see Invariants).
- **`JOURNAL_DRIVE_FOLDER_ID` is the journal's OWN Drive folder, never
  `GOOGLE_DRIVE_FOLDER_ID`.** The flow folder holds Barchart scrapes and may be shared; this one
  holds account ids and live P&L. Unset = `lib/drive_sync.py` no-ops entirely. Reports and deploy
  cards group one file per MONTH inside a `YYYY-MM/` folder, broker pulls one line per that
  month's JSONL; the three archives go whole into `_history/`, un-partitioned, because each is one
  continuous series the next run of any month must find in one known place. They are the WRITERS'
  RECORD, not a copy of the tabs: the tabs dedup against themselves, but `generation` is computed
  from the CSV and written INTO them, and the OpenBook tab is a MIRROR so open_book.csv is the only
  place that book's past marks exist. Those archives ROUND-TRIP — pulled before the writers read their own history, pushed
  after — because a fresh checkout restarts every `generation` at 1 and re-appends rows it has
  already written. Divergence is never merged on a guess: append-only makes "behind or ahead"
  exact (`relation()`), and a genuine fork leaves Drive's copy untouched and uploads the local one
  under `-conflict-<stamp>`. `--quiet` prints no report and no card (an Actions log is not a
  private place for position sizes), REFUSES to run without the folder set, and makes a Drive
  failure fatal (exit 4) because Drive is then the only copy. Full contract:
  `docs/architecture.md` §The Drive mirror.
### Invariants (do not regress)

- **Per-play `regime` and `signal` are ticker-specific, never copies of the market read.** The
  MARKET row carries the top-level `regime` + `signals`; each play row carries its OWN, taken
  from inside the play dict — either may be empty, but they must NEVER fall back to the market
  values. See the invariant comment on `analysis_to_rows()` in
  `scripts/analysis_pipeline/core.py` and `ANALYSIS_PROMPT_CONTRACT` in its `config.py`. This
  regression has happened before — keep the JSON contract, row expansion, and claude.md in sync.

- **An analysis is written ONCE per date.** `append_rows` appends — no upsert, no undo —
  and the analysis step is not deterministic, so a second run on a date the target tab
  already holds does not duplicate it: it proposes DIFFERENT plays and the tab ends up
  pooling two populations, silently, into every study that loads the export. It happened
  on 2024-09-16, 2025-09-10 and 2025-09-18, and on 2025-09-18 the two runs disagreed about
  the `MARKET` regime itself. `scripts/analysis_pipeline/core.py::_drop_already_analysed`
  REFUSES such a date, checked in ONE Sheets read before the first fetch and long before
  any LLM spend — a guard that costs a run to reach is not a guard. `--tickers` runs key on
  (date, TICKER); `--dry-run` only warns; `--skip-llm` and `--output-dir` are exempt because
  neither can reach `append_rows`. `--allow-duplicate-date` is the override and is almost
  never right — delete the unwanted run's rows, keyed on `created_datetime`, instead.
  `--output-dir` remains a SEPARATE structural guard: a candidate prompt's rows for a NEW
  date pass this one and must still never reach the tab.

- **A play is backtested ONCE per results tab, and both writers key on the SAME row
  identity.** The results tabs append too, and a re-run is not a copy: it reprices the same
  play on whatever the exit config, the cached Barchart history and the classifier say
  TODAY, so the two rows can disagree about the exit, the basis and the P&L while looking
  equally authoritative — `exit_basis` exists because that already happened once. The
  2025-12-22 SPY duplicate found on 2026-09-06 came from a re-run of `scripts.backtest`,
  which until 2026-09-07 never read its own destination. `scripts/backtest/core.py::
  _drop_already_backtested` now drops a play already on `BacktestResults` BEFORE the
  Barchart fetch, mirroring `proxy.py`'s long-standing check against `BacktestProxy`.
  `--redo` is the override: it DELETES the existing rows and then appends, in that order,
  and refuses to run without a date bound because an unbounded `--redo` rewrites the whole
  tab. The key — `(date, TICKER, 60-char play prefix)` — lives in
  `scripts/backtest/shared/identity.py` and there is exactly ONE copy: two would let the
  real backtest and the proxy disagree about what a duplicate is. It is deliberately the
  same normalisation `backtest_study/lib/book.py::norm_play` joins on, so the writers'
  notion of row identity and the studies' are the same one. `core.py` must never import
  `proxy.py` — the proxy reads `BacktestResults` as an INPUT, so that dependency runs one
  way only. **Two exceptions are re-priced in place by default on both CLIs.** A row stored
  `path_status = open_at_data_end` (its data ran out before an exit fired); `--no-reprice-open`
  skips it. And a finished row whose leg cache file is newer than its `created_datetime`
  (another play's refresh rewrote a shared file), re-simulated on its stored legs with NO fetch;
  `--no-reprice-stale` skips it. An open row is replaced on a later data end or a new
  status/exit; a finished one when any `identity.SIMULATED_COLUMNS` cell changed; only replaced keys are
  deleted (CSV → delete → append). `shared/history.py` refetches a cached file that stops short
  of its path end, until a fetch dated on or after that end makes it final; it never unlinks a
  cache file. A cache file's mtime is its fetch time, so `backup_research_caches.py pull` keeps
  the archived mtimes.

- **A missing greek is `None`, never `0.0`.** A delta of `0.0` is a real value; an absent one
  is not, and conflating them silently UNDERSTATES book exposure — the single most dangerous
  way this pipeline could be wrong. Enforced at three layers, all of which must stay:
  `scripts/journal/lib/rawpull.py::validate` refuses a pull whose greek claims a `source` in
  `DELTA_SOURCES_REAL` with a null delta; `scripts/journal/s03_risk.py` computes a position's
  delta all-or-nothing across legs and excludes unpriceable positions from every total
  (`BookRisk.complete` → False); the report states such totals are a FLOOR. Never sum
  `delta_notional` without filtering on `PositionRisk.priced`, and test greek sources by
  membership in `DELTA_SOURCES_REAL`, never equality with one named source.

- **The model may annotate the deploy card; it may never promote a play.** `s06_recommend.py`
  ranks deterministically from `docs/deployment-rules.md` via `ladder_tier()`, then shows
  the headless model ONLY the survivors. Verdicts are applied as annotations onto that
  ordering — never a re-sort or rebuild, and a returned ticker outside the survivor set is
  dropped. The rules encode backtest evidence with confidence intervals; a model's read of
  today's tape does not outrank them.

- **A deploy card never sees anything dated after its as-of date.** `recommend` is built AS
  OF a date (`--as-of`, default today), and three things are bounded by it:
  `lib/analysis.py::latest_date_on_or_before()` picks the analysis session (never the unbounded
  `latest_date()`, which stays correct for `s02_reconcile.py`'s backward-looking match);
  `__main__._raw_on_or_before()` picks the broker pull — the newest one whose `trade_date` is
  ≤ the session, confirmed against that field rather than trusted from the filename — and
  marks the book AT the session, never `date.today()`. `check_freshness()` raises two
  different refusals and only one is overridable: analysis older than
  `RECOMMENDATION_MAX_AGE_DAYS` is refused unless `--allow-stale`; analysis dated AFTER as-of
  is refused UNCONDITIONALLY, because that is lookahead rather than staleness and
  `--allow-stale` must never reach it. With no broker pull dated on or before the session, the
  card ranks against an EMPTY book rather than the newest one on disk — `rank()` stamps
  `duplicate_exposure=False` off an empty book, which reads as "checked, clear", so both
  book-derived verdicts serialise as a BLANK cell (never `False`) whenever `book_evaluable` is
  False, on the card and in every persisted row. The one thing that CANNOT be bounded this way
  is `judge()`: `JUDGMENT_MODEL`'s training cutoff overlaps the analysis dates, so a verdict on
  a historical session may be recall rather than reasoning — every row carries `judge_status`
  and `judge_lookahead_risk` so a later reader can segregate judge-touched rows instead of
  discovering the contamination after building on them. `scripts/backtest_study/lib/live_select.py`
  documents the same concern for its own judge layer.

- **`ladder_tier()` is the ONLY encoding of `docs/deployment-rules.md` §1–§3.** It lives in
  `scripts/journal/lib/mapping.py`; the deploy card (`s06_recommend.py`), the reconcile step
  (`s02_reconcile.py`) and the research live-select arm (`scripts/backtest_study/lib/live_select.py`)
  all import it from there. One copy is what keeps those three from disagreeing about a tier —
  never inline a tier rule elsewhere. A financed multi-leg position is tiered off
  `event.core_structure` (the vertical `mapping.decompose_core()` finds at its centre), NOT
  off its `"3-leg combo (debit)"` label; `_live_to_canonical` matches bare substrings, so a
  cosmetic rename containing `"bull_call"` would flip a tier silently.

- **The match vocabulary is defined once, in `mapping.CONFIDENCES`.** `MATCH_CONFIDENCES`
  (`scripts/journal/config.py`) DERIVES from it. `EXACT`/`STRUCTURE` = the emitted play was
  traded; `CORE` = traded as the core of a larger financed position, never promoted to
  `EXACT`; `OVERLAY` = a financing/carry leg, excluded from BOTH sides of the matched/unmatched
  ratio. An ambiguous multi-leg group is reported undecidable rather than decomposed on a
  guess.
### Google Sheets tabs

- **AnalysisClaude** — `scripts.analysis_pipeline` output, one row per ticker/play per run.
  A date the tab already holds is REFUSED (see Invariants); `created_datetime` is what a
  bad run is deleted by. Also
  carries deterministic per-ticker rollup context (`oi_confirm_pct`/`cpir`/`iv_spread`/`iv_skew`/
  `iv_pct`) joined from that date's audit rollup CSV at row-expansion time — NOT
  model-produced, appended at the end of `ROW_COLUMNS`.
- **AnalysisTickerSpecific** — `--tickers` runs; same row schema, kept separate.
- **BacktestResults** / **BacktestProxy** — `backtest.py` / `backtest/proxy.py` (proxy rows:
  skip_reason + fallback-chain verdict; result columns mirror BacktestResults).
- **BaselineDaily** — one market-aggregate row per trading date. NOT versioned — regime
  history carries across prompt versions. `make dashboard` charts its six ETFs at
  `site/put-call.html` (`scripts/put_call_page/`): price, put/call ratio and premium by date.
- **TradeJournal** — journal rows, in **`TRADE_JOURNAL_SPREADSHEET_ID`, not
  `GOOGLE_SPREADSHEET_ID`** (separate workbook so the trade record can be shared, or kept
  unshared, independently). Schema = `JOURNAL_COLUMNS` in `scripts/journal/config.py`;
  deduped on `source_ref` (broker exec ids), so re-runs append only genuinely new fills.
- **Recommendations** — the deploy card's own record, in the SAME workbook as TradeJournal
  (one loop, two halves: what was recommended, what was actually traded). Schema =
  `RECOMMENDATION_COLUMNS`; append-only and GENERATIONAL — `rec_id` ends in a content hash so
  an unchanged re-run appends nothing, while a card whose verdict or cap headroom changed
  appends a new row at `generation = n+1` rather than overwriting the earlier one. Written to
  `journal/recommendations.csv` first (its failure is fatal); a Sheets failure is reported but
  never loses the row.
- **OpenBook** — the held book, in the SAME workbook as TradeJournal and Recommendations (one
  loop, three halves: recommended, traded, HELD). One row per open position, schema =
  `OPEN_BOOK_COLUMNS`. UNLIKE the other two tabs it is a MIRROR, not a record: every run
  REPLACES it with the book as marked, and a flat book clears it. That is because rows lead with
  `status` (ATTENTION/WATCH/OK) + `flags` so the tab can be SORTED to find what is amiss —
  overdue §5 exits, unpriced positions, breached caps — and appending puts a closed position's
  last ATTENTION row at the top of that sort forever. The append-only, GENERATIONAL history
  lives in `journal/open_book.csv` instead, which is written first and is the copy that survives
  a Sheets outage. Flags are ATTENTION, NEVER VERDICTS: nothing reads one, the caps still bind in
  `s03_risk.py`. Columns and the full flag vocabulary: `docs/open-book-reference.md`.
- **\_meta** — dedup hashes (`sheets_client.py`).

**Header rule:** `append_rows` writes positionally — adding a column to `ROW_COLUMNS` or
`JOURNAL_COLUMNS` means the tab HEADER must gain it too (append-at-end), or new rows write an
unlabelled trailing column. `align_tab_headers.py --dry-run` checks, and since 2026-10-20
`append_rows` REFUSES a tab whose live header differs from the rows' keys (`HeaderMismatch`).

**Prompt versions / `vN_` tabs.** Any change to the analysis prompt or its inputs is a version
bump: live tabs are renamed in place (`v3_AnalysisClaude`, …) and the pipeline recreates empty
ones — a rename, NOT a new spreadsheet; ids and tab names in code stay unchanged. Rows from
two prompt versions are never pooled.

- **v4 is current** (2026-08-11): `score_flow`/`score_dealer` dropped, so `score_total` runs
  0–50 (0–55 for VOLATILITY) — NOT comparable to v3's 0–100. `ROW_COLUMNS` is 29 since
  `framework_sha256`/`method_sha256`/`model` were appended 2026-10-20 (row provenance,
  append-at-end, not a version bump; blank on rows written before).
- **v3 is frozen** as the evidence base for every shipped rule in
  `docs/deployment-rules.md`. Pass `--tab v3_AnalysisClaude` to run against it; a bare
  backtest reads the (empty) v4 tab.
- Studies read CSV exports in `backtests/to_evaluate/` by filename — unaffected by renames.
- `RESULT_COLUMNS` (`scripts/backtest/core.py`) deliberately KEEPS `score_flow`/`score_dealer`
  (blank on v4) so study loaders work on pooled v3+v4 exports.
