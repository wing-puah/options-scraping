VENV := .venv
PY   := $(VENV)/bin/python3


# ── scrape ─────────────────────────────────────────────────────────────────────
.PHONY: scrape
scrape:
ifeq ($(strip $(ARGS)),)
	$(PY) scripts/collector/daily/scrape_flow.py --mode flow
	$(PY) scripts/collector/daily/scrape_flow.py --mode unusual
else
	$(PY) scripts/collector/daily/scrape_flow.py $(ARGS)
endif

.PHONY: scrape-flow
scrape-flow:
	$(PY) scripts/collector/daily/scrape_flow.py --mode flow $(ARGS)

.PHONY: scrape-unusual
scrape-unusual:
	$(PY) scripts/collector/daily/scrape_flow.py --mode unusual $(ARGS)

# ── compile & gc ───────────────────────────────────────────────────────────────
.PHONY: compile
compile:
	$(PY) scripts/compile_flow.py $(ARGS)

.PHONY: gc
gc:
	$(PY) scripts/gc_flow.py

# ── enrich ─────────────────────────────────────────────────────────────────────
.PHONY: enrich
enrich:
	$(PY) scripts/collector/daily/enrich_oi.py $(ARGS)

# ── counterpart iv ───────────────────────────────────────────────────────────────
.PHONY: counterpart-iv
counterpart-iv:
	$(PY) scripts/collector/daily/fetch_counterpart_iv.py $(ARGS)


# ── iv percentile ────────────────────────────────────────────────────────────────
.PHONY: iv-percentile
iv-percentile:
	$(PY) scripts/collector/daily/fetch_iv_percentile.py $(ARGS)

# ── both iv enrichments, one after another ──────────────────────────────────────
.PHONY: iv-all
iv-all: counterpart-iv iv-percentile

# ── price catalyst ────────────────────────────────────────────────────────────────
.PHONY: price-catalyst
price-catalyst:
	$(PY) scripts/collector/daily/fetch_price_catalyst.py $(ARGS)

# ── all enrichments: oi + counterpart-iv + iv-percentile + price-catalyst ────────
.PHONY: enrich-all
enrich-all: enrich counterpart-iv iv-percentile price-catalyst

# ── mech regime table ──────────────────────────────────────────────────────────
# SPY/VIX closes behind the BEAR_HE exit override. Refreshed nightly by the
# Compile Flow workflow (yfinance -> Drive); this pulls the current copy down.
# backtest/analyze depend on it so the table can never be silently stale — the
# Python stays offline and pure, the freshness step lives here in make.
.PHONY: mech-regime
mech-regime:
	$(PY) scripts/collector/daily/fetch_mech_regime.py --download

# ── regime watch ───────────────────────────────────────────────────────────────
# A daily REPORT on whether a SPY BEAR flip is holding (streak, 200d SMAs, credit,
# VIX). Changes no tier, sizing or exit; thresholds UNVALIDATED. Needs the network
# (yfinance) and the mech table. ARGS="--as-of YYYY-MM-DD" replays a past date, --json.
.PHONY: regime-watch
regime-watch:
	$(PY) scripts/regime_watch.py $(ARGS)

# Fill `mech_cell` on rows written before the column shipped, or while the table
# was stale (NO_DATA). Pure function of the date, so it is safe to re-run; also
# runs nightly after Compile Flow (.github/workflows/backfill-mech-cell.yml).
.PHONY: backfill-mech-cell
backfill-mech-cell: mech-regime
	$(PY) scripts/backfill_mech_cell.py $(ARGS)

# Repair an analysis tab whose header drifted behind config.ROW_COLUMNS (appends
# are positional, so a short header mislabels every column after the gap).
# ── daily production loop (laptop half) ───────────────────────────────────────
# mech-regime -> bounded backtest + proxy -> journal -> deploy card -> cache backup.
# START bounds the backtest (default today-45d); DRY=1 prints the plan only.
.PHONY: daily-loop
daily-loop:
	DRY=$(DRY) START=$(START) ./scripts/daily_loop.sh $(ARGS)

# ── flow pacemaker (laptop twin of .github/workflows/flow-pacemaker.yml) ──────
# One run paces today's hourly flow scrapes + the close scrape, then compiles the
# day. Start it before 23:00 SGT and leave the terminal open. DRY=1 prints the plan.
.PHONY: pacemaker
pacemaker:
	./scripts/pacemaker/pacemaker.sh $(if $(filter 1,$(DRY)),--dry-run) $(ARGS)

.PHONY: pacemaker-kick
pacemaker-kick:
	bash scripts/pacemaker/kick_github.sh $(if $(filter 1,$(DRY)),--dry-run)

# ── pipeline health ─────────────────────────────────────────────────────────────
.PHONY: check-pipeline
check-pipeline:
	$(PY) scripts/check_pipeline.py $(ARGS)

.PHONY: align-headers
align-headers:
	$(PY) scripts/align_tab_headers.py $(ARGS)

.PHONY: check-doc-links
check-doc-links:
	$(PY) scripts/check_doc_links.py $(ARGS)

# Readability of research/ + docs/ prose against research/writing-guide.md. Defaults to the
# blocks touched since HEAD, because the files predate the check; ARGS="research/current.md"
# checks whole files.
.PHONY: check-prose
check-prose:
	$(PY) scripts/check_prose.py $(if $(ARGS),$(ARGS),--since HEAD)

# The holdout seal's census (research/pre-registrations/f4_deployment/holdout_seal.md):
# rows and priced dates in the sealed window, counts only, against the 40-date unseal condition.
.PHONY: seal-census
seal-census:
	$(PY) -m scripts.backtest_study.lib.era

# ── analysis ───────────────────────────────────────────────────────────────────
.PHONY: analyze
analyze: 
	$(PY) -m scripts.analysis_pipeline $(ARGS)

# ── analyze then full backtest ───────────────────────────────────────────────────
.PHONY: analyze-bt
analyze-bt: analyze backtest-all

# ── backtest ───────────────────────────────────────────────────────────────────
.PHONY: backtest
backtest: 
	$(PY) -m scripts.backtest --config config/backtest.yml $(ARGS)

.PHONY: backtest-proxy
backtest-proxy: 
	$(PY) -m scripts.backtest.proxy --config config/backtest.yml $(ARGS)

# ── full backtest: real + proxy, then combined chart ────────────────────────────
.PHONY: backtest-all
backtest-all: backtest backtest-proxy
	$(PY) scripts/chart_backtest.py --csv backtests/results.csv --csv backtests/proxy_results.csv

# ── chart ──────────────────────────────────────────────────────────────────────
.PHONY: chart
chart:
	$(PY) scripts/chart_backtest.py $(ARGS)

# ── chart both real + proxy results (no re-run) ─────────────────────────────────
.PHONY: chart-all
chart-all:
	$(PY) scripts/chart_backtest.py --csv backtests/results.csv --csv backtests/proxy_results.csv $(ARGS)

# ── chart the full-book tab exports in backtests/to_evaluate/ ───────────────────
# backtests/results.csv + proxy_results.csv are PER-RUN scratch (each run
# rewrites them with only its own increment) — the complete book lives in the
# Sheets tab exports under backtests/to_evaluate/. This charts THOSE (the bare
# exports = the current era), into their own dir so a later per-run chart
# never overwrites a full-book read.
.PHONY: chart-evaluate
chart-evaluate:
	$(PY) scripts/chart_backtest.py \
	  --csv "backtests/to_evaluate/analysis - BacktestResults.csv" \
	  --csv "backtests/to_evaluate/analysis - BacktestProxy.csv" \
	  --out backtests/charts/to_evaluate $(ARGS)

# ── export tabs → backtests/to_evaluate/ ───────────────────────────────────────
# Pull the analysis workbook's tabs down as the CSV exports every study reads
# (lib/era.py resolves "analysis - <Tab>.csv" under backtests/to_evaluate/).
# Overwrites a file of the same name — the bare exports mean "whatever the live
# tabs hold NOW", which is the whole point of re-pulling them.
#
# Downloads to a temp dir first and installs only once every tab succeeded AND
# the set agrees about its prompt-version era, so a failed or mid-rename pull
# can never leave the half-finished mix `era.enforce()` refuses (exit 3). A
# legitimate era change is reported loudly, not blocked — re-run the study
# suite afterwards, since the old reports now describe a different population.
#
#   make export-tabs                          the three era exports
#   make export-tabs ARGS="--dry-run"         fetch + report, install nothing
#   make export-tabs ARGS="--list"            tab names in the workbook
#   make export-tabs ARGS="--tabs v3_AnalysisClaude,v3_BacktestResults"
.PHONY: export-tabs
export-tabs:
	$(PY) scripts/export_tabs.py $(ARGS)

# ── baseline ───────────────────────────────────────────────────────────────────
.PHONY: baseline
baseline:
	$(PY) scripts/build_baseline.py $(ARGS)

# ── backtest tuning studies (research tier) ────────────────────────────────────
# Reports land in backtests/study_output/<name>-latest.txt with a provenance
# header; conclusions go to research/current.md. Never scheduled.
.PHONY: studies
studies:
	$(PY) -m scripts.backtest_study list

# RECORD=1 appends this run's report to research/study-results/ afterward, iff
# the run succeeds — bare `scripts.study_results` (records every study with a
# report, same as `make study-record` with no ARGS), chained here so a study
# run and its record don't need two commands. ARGS is NOT forwarded to this
# step: it belongs to the study invocation above (a study name, --dry-run,
# --era, …), none of which `scripts.study_results` understands. Idempotent on
# era+git-sha (see study-record below), so safe to over-run.
.PHONY: study
study:
	$(PY) -m scripts.backtest_study run $(ARGS)
ifneq ($(strip $(RECORD)),)
	$(PY) -m scripts.study_results
endif

.PHONY: study-all
study-all:
	$(PY) -m scripts.backtest_study run --all $(ARGS)
ifneq ($(strip $(RECORD)),)
	$(PY) -m scripts.study_results
endif

# ── focus briefing ─────────────────────────────────────────────────────────────
# One page on the few names the operator follows: price, trend, flow, option cost,
# earnings, and the newest written notes. No model call. ARGS="--refresh" re-reads
# earlier sessions from Drive.
.PHONY: briefing
briefing:
	$(PY) -m scripts.briefing_page.build $(ARGS)
	@open site/briefing.html 2>/dev/null || echo "built site/briefing.html"

# One plain-English page for the whole project (data freshness, regime, backtested
# book, keep-or-kill rule, studies, what waits on you). Local files only, never
# journal/ or portfolio/. Its studies section IS the study map: what each study asks,
# what it concluded, and what its last run printed (there is no separate study-map page
# since 2026-10-29). `make study` and `make study-review` rebuild it themselves, so run
# this after editing catalog.py or to open it. Also writes site/flow-edge-ledger.html,
# copied from the hand-maintained research/flow-edge-ledger.html, each study's digest
# page, and wrapper pages that show the study charts under the same sticky navigation
# bar (NAV in the script). Opens the dashboard at the end (the daily loop calls the
# script directly, so it never opens).
.PHONY: dashboard
dashboard:
	$(PY) scripts/dashboard.py $(ARGS)
	@open site/dashboard.html 2>/dev/null || echo "built site/dashboard.html"

# Per-study last-run status, no HTML — the check the map's data feeds but
# never itself gates on.
.PHONY: study-check
study-check:
	$(PY) -m scripts.study_map --check

# ── study record (per-era, TRACKED) ────────────────────────────────────────────
# backtests/study_output/ is gitignored scratch — a re-run overwrites it, and on
# 2026-08-15 one did, with nothing to recover from. This appends each study's
# CURRENT report to research/study-results/<family>/<name>.md — the tree mirrors
# scripts/backtest_study/, f1..f5 — one append-only section per
# (export era, git sha), quoted verbatim. Run it while an era is still current:
# once the suite is re-run on the next era, this is the only copy of this one's
# answer. Idempotent — a re-run with nothing changed appends nothing.
#
# This is the BULK target, for studies run without a review — after `make
# study-all`, say. `make study-review` records the study it reviews on its own,
# so it needs no follow-up here, and `make study RECORD=1` chains this after a
# bare run.
.PHONY: study-record
study-record:
	$(PY) -m scripts.study_results $(ARGS)

# ── clean study output ─────────────────────────────────────────────────────────
# Clear the study runner's scratch reports. Prompts before deleting, and pins
# any report the tuning log cites or a study's gate greps for (--force to
# override). Default keeps each study's -latest.txt; ARGS="--all" wipes the lot.
.PHONY: clean-studies
clean-studies:
ifeq ($(strip $(ARGS)),)
	$(PY) scripts/clean_study_output.py --keep-latest
else
	$(PY) scripts/clean_study_output.py $(ARGS)
endif

# ── clean everything regenerable ───────────────────────────────────────────────
# Two cleaners, because the two halves have different safety rules:
#   clean_generated.py    logs, site/, chart PNGs, stamped exports, bytecode —
#                         guarded by "never delete a git-tracked file" plus a
#                         protected-tree list (journal/, portfolio/input/,
#                         credentials/, backtests/option_history_cache/,
#                         to_evaluate/, live_loop/).
#   clean_study_output.py backtests/study_output/, which needs its own pin scan
#                         for reports the tuning log cites or a study's gate greps.
# Both prompt before deleting, and both pin files that are cited elsewhere
# (--force drops the pins in either). The shared flags --dry-run/--yes/--force
# in ARGS reach BOTH halves; every other flag goes to clean_generated.py alone,
# so `--caches` never reaches the study cleaner's argparse. Point the study half
# somewhere else with CLEAN_STUDY_ARGS="--all".
#
#   make clean ARGS="--dry-run"        preview both halves
#   make clean ARGS="--yes"            no prompts
#   make clean ARGS="--caches --yes"   also drop the refetchable network caches
#   make clean CLEAN_STUDY_ARGS="--all"  wipe study_output too (still keeps pinned)
CLEAN_STUDY_ARGS ?= --keep-latest
.PHONY: clean
clean:
	$(PY) scripts/clean_generated.py $(ARGS)
	$(PY) scripts/clean_study_output.py $(CLEAN_STUDY_ARGS) \
	  $(filter --dry-run --yes -y --force,$(ARGS))

# What `make clean` would delete, touching nothing.
.PHONY: clean-dry
clean-dry:
	$(MAKE) clean ARGS="--dry-run $(ARGS)"

# Every target and its rebuild command, with current sizes.
.PHONY: clean-list
clean-list:
	$(PY) scripts/clean_generated.py --list

# ── study review ────────────────────────────────────────────────────────────────
# The one command for a study you intend to conclude from: it RUNS the study,
# RECORDS the report to research/study-results/, grades it through the
# deterministic two-analyst replication protocol (headless `claude -p` calls,
# isolated sessions), writes the digest, and rebuilds the map. The record is
# folded in rather than left as a separate `make study-record` step because a
# review grades exactly the report worth keeping; --no-record opts out and
# --dry-run never records. ARGS="<study> [flags]" — see
# research/replication-protocol.md § Automated invocation.
# The study name defaults to $(STUDY_REVIEW_STUDY) when ARGS starts with a flag
# (or is empty), so `make study-review` and `make study-review ARGS="--skip-run"`
# both work; naming another study in ARGS overrides it.
STUDY_REVIEW_STUDY ?= account_sim
.PHONY: study-review
study-review:
	$(PY) -m scripts.study_review \
	  $(if $(filter-out -%,$(firstword $(ARGS))),,$(STUDY_REVIEW_STUDY)) $(ARGS)

# ── study charts (research tier) ───────────────────────────────────────────────
# Renders a study's EXISTING result as one self-contained HTML page; it never
# computes a new conclusion — every CSV-recomputed figure is reconciled against
# the report, and a mismatch exits non-zero. Run the study FIRST.
#
# All three CHART values render arms/cuts of the SAME account_sim study run —
# they never compute a second one:
#   CHART=account_sim (default)  the frozen, path-independent book →
#                                 site/account-sim-charts.html
#   CHART=regime                 the same run, re-grouped by the two market
#                                 regime readings the book carries — a cut the
#                                 study does NOT pre-register; the study prints
#                                 that cut itself, flagged, and this reconciles
#                                 against it → site/account-sim-regime.html
#   CHART=compounding            the POST-HOC compounding arm (sizing re-marked
#                                 to realized equity at fixed intervals), not
#                                 the pre-registered book, so it gets a page of
#                                 its own → site/account-sim-compounding.html;
#                                 cli.site_dest refuses either arm on the
#                                 other's page
#
# Each run writes TWO files: the scratch HTML FRAGMENT under
# backtests/study_output/ (what the Artifact publisher wants) and the
# standalone site/*.html page, generated output rebuilt by `make study-docs`,
# that opens on a double-click the way site/dashboard.html does. OPEN=1 adds
# --standalone --open (wraps it as a full page and opens it in a browser);
# ARGS="--no-site" writes only the scratch one.
#
# ARM points --positions at another arm's export instead of the default
# account_sim-positions-latest.csv: ARM=structure or ARM=compounding. The
# structure arm writes ONLY the scratch fragment, by design — its page reads
# the same as the frozen book's chart, so a second page would just cost a
# reader a diff; OPEN=1 still works to look at it standalone.
#
#   make study-chart                        account_sim readout
#   make study-chart CHART=regime OPEN=1    regime cut, opened in a browser
#   make study-chart ARM=structure          structure-universe arm (fragment only)
#   make study-chart ARGS="--out /tmp/page.html"   (also --report, --positions, --capital, --no-site)
VALID_CHARTS := account_sim regime compounding
CHART ?= account_sim
ARM ?=
OPEN ?=
.PHONY: study-chart
study-chart:
	$(if $(filter $(CHART),$(VALID_CHARTS)),,$(error study-chart: CHART=$(CHART) is not valid -- must be one of: $(VALID_CHARTS)))
	$(PY) -m scripts.study_charts.$(CHART) \
	  $(if $(ARM),--positions backtests/study_output/account_sim-positions-$(ARM)-latest.csv) \
	  $(if $(OPEN),--standalone --open) \
	  $(ARGS)

# Internal helper for study-docs: render one chart page, but only if its input
# export exists — a missing arm export is a SKIP, never a failure; a render
# that fails once its input exists still fails the target loudly.
# CHART = the study_charts module name; POS = the positions CSV it needs.
.PHONY: _chart-if
_chart-if:
	@if [ -f "$(POS)" ]; then \
	  $(PY) -m scripts.study_charts.$(CHART) || exit $$?; \
	else \
	  echo "skipped scripts.study_charts.$(CHART) — $(POS) not present (run the study first)"; \
	fi

# Every generated site page in one command: the account_sim readout, the regime
# breakdown, the compounding arm, then the dashboard (which carries the study map,
# wraps those chart pages, and writes a plain-language digest page for any study
# that has one: `backtests/study_output/<study>-digest-latest.md` →
# `site/<study>-digest.html`, hyphenated, skipped when absent). The dashboard goes
# last so its wrappers pick up the fresh charts. None runs a study — they only read
# what the last run left behind. site/ is generated output; this is the command that
# rebuilds it. The account_sim and regime pages need
# account_sim-positions-latest.csv; the compounding page needs its own arm's
# export — each is skipped (not failed) if its input is not present yet.
.PHONY: study-docs
study-docs:
	@$(MAKE) _chart-if CHART=account_sim POS=backtests/study_output/account_sim-positions-latest.csv
	@$(MAKE) _chart-if CHART=regime POS=backtests/study_output/account_sim-positions-latest.csv
	@$(MAKE) _chart-if CHART=compounding POS=backtests/study_output/account_sim-positions-compounding-latest.csv
	$(PY) scripts/dashboard.py --quiet

# ── Daily trade journal (PRODUCTION) ─────────────────────────────────────────
# Fetches the Flex statement with IBKR_FLEX_TOKEN — no gateway, no login — and
# nets it TOGETHER with the exports in portfolio/input/: a saved query's period
# is usually far shorter than the life of an open position, and the book is
# netted from fills, so the statement alone would omit every position it did not
# touch. Pass your account equity, which a Flex trades query does not carry:
# without it the exposure caps report "not evaluable" rather than guessing.
#   make journal ARGS="--net-liq 52000"
# `ARGS="--offline"` reads portfolio/input/ only and touches no network.
.PHONY: journal
journal:
	$(PY) -m scripts.journal $(ARGS)

.PHONY: journal-dry
journal-dry:
	$(PY) -m scripts.journal --dry-run $(ARGS)

# Replay a past broker pull with no network — the offline path for every
# downstream step. Pass ARGS="--from-raw journal/raw/ibkr-<date>-<HHMM>.json".
.PHONY: journal-replay
journal-replay:
	$(PY) -m scripts.journal $(ARGS)

# The deploy card for the next session. --no-llm gives the deterministic card alone.
.PHONY: journal-recommend
journal-recommend:
	$(PY) -m scripts.journal recommend $(ARGS)

.PHONY: journal-page-open
journal-page-open:
	$(PY) -m scripts.journal --page-only $(ARGS)
	@open site/journal-latest.html 2>/dev/null || echo "built site/journal-latest.html"

# The page as the LAST RUN left it, wherever that ran. journal-page-open above
# rebuilds it from this machine's own pull; this one downloads what the
# scheduled (--quiet) run uploaded to JOURNAL_DRIVE_FOLDER_ID, which is the only
# way to read a session journalled somewhere else.
.PHONY: journal-page-pull
journal-page-pull:
	$(PY) -m scripts.journal pull-page
	@open site/journal-latest.html 2>/dev/null || echo "pulled site/journal-latest.html"

.PHONY: help
help:
	@echo ""
	@echo "  make scrape        scrape flow + unusual activity (live)"
	@echo "  make scrape ARGS=\"--start 2026-02-01 --end 2026-02-28\"  historical range"
	@echo "  make scrape-flow   scrape flow only"
	@echo "  make scrape-unusual scrape unusual only"
	@echo ""
	@echo "  make compile       compile today's snapshots → Drive"
	@echo "  make compile ARGS=\"--date 2026-06-09\"  (or --start/--end for a range, --dry-run)"
	@echo "  make gc            garbage-collect raw snapshots"
	@echo ""
	@echo "  make enrich        enrich today's compiled flow with OI change + EOD greeks"
	@echo "  make enrich ARGS=\"--date 2026-06-09\"  (or --backfill, --dry-run, --force)"
	@echo ""
	@echo "  make counterpart-iv   fetch counterpart IV legs for today's date"
	@echo "  make counterpart-iv ARGS=\"--date 2026-06-26\"  (or --backfill, --dry-run, --force)"
	@echo ""
	@echo "  make iv-percentile   enrich today's compiled flow with per-ticker IV percentile"
	@echo "  make iv-percentile ARGS=\"--date 2026-06-10\"  (or --backfill, --dry-run, --force)"
	@echo ""
	@echo "  make iv-all        counterpart-iv + iv-percentile, one after another"
	@echo "  make iv-all ARGS=\"--date 2026-06-10\"  (same ARGS passed to both)"
	@echo ""
	@echo "  make price-catalyst   enrich today's compiled flow with price/earnings catalyst data"
	@echo "  make price-catalyst ARGS=\"--date 2026-06-10\"  (or --backfill, --dry-run, --force)"
	@echo ""
	@echo "  make enrich-all    enrich + counterpart-iv + iv-percentile + price-catalyst"
	@echo "  make enrich-all ARGS=\"--date 2026-06-10\"  (same ARGS passed to all four)"
	@echo ""
	@echo "  make analyze       run analysis pipeline (Claude)"
	@echo "  make analyze ARGS=\"--date 2026-02-14\"  (or --start/--end/--days/--dry-run/--model)"
	@echo ""
	@echo "  make analyze-bt    analyze, then backtest-all (real + proxy + chart)"
	@echo "  make analyze-bt ARGS=\"--date 2026-04-21\"  (ARGS passed to analyze and both backtest steps)"
	@echo ""
	@echo "  make mech-regime   pull the SPY/VIX regime table from Drive"
	@echo "  make backfill-mech-cell   fill mech_cell on older analysis rows (add ARGS=\"--dry-run\")"
	@echo "  make align-headers        realign analysis tab headers with ROW_COLUMNS (ARGS=\"--dry-run\")"
	@echo ""
	@echo "  make backtest      run backtest (pulls the regime table first)"
	@echo ""
	@echo "  make backtest-proxy   proxy-backtest untested plays → BacktestProxy tab"
	@echo "  make backtest-proxy ARGS=\"--date 2026-04-21\"  (or --dry-run, --cache-only)"
	@echo ""
	@echo "  make backtest-all  backtest + backtest-proxy, then chart the combined results"
	@echo "  make backtest-all ARGS=\"--date 2026-04-21\"  (ARGS passed to both backtest steps)"
	@echo ""
	@echo "  make chart         render backtest charts → backtests/charts/"
	@echo "  make chart ARGS=\"--csv backtests/results.csv --csv backtests/proxy_results.csv\"  combine multiple CSVs"
	@echo ""
	@echo "  make chart-all     chart results.csv + proxy_results.csv together (no re-run)"
	@echo ""
	@echo "  make chart-evaluate   chart the full-book tab exports in backtests/to_evaluate/ → backtests/charts/to_evaluate/"
	@echo ""
	@echo "  make studies       list available backtest tuning studies"
	@echo ""
	@echo "  make study ARGS=\"account_sim\"  RUN one study → backtests/study_output/<name>-latest.txt"
	@echo "  make study ARGS=\"account_sim --dry-run\"  (also --cache-only, --redo, --date)"
	@echo "  make study-all     RUN every study with its default args"
	@echo "  make study-all ARGS=\"--era v3\"  run them against a PAST export era"
	@echo "                     (default: the bare exports, i.e. the live tabs now;"
	@echo "                      a study refuses if the era on disk is not the one asked for)"
	@echo "  make study RECORD=1 / make study-all RECORD=1  also RECORD the run afterward (see below)"
	@echo ""
	@echo "  make study-record  BULK RECORD: every study with a report -> research/study-results/ (study-review records its own)"
	@echo "  make study-record ARGS=\"--dry-run\"  show what it would append, write nothing"
	@echo "  make study-record ARGS=\"--study bear_arm\"  record one study"
	@echo ""
	@echo "  make study-review  REVIEW: run account_sim, record it, then two-analyst replication grading + digest"
	@echo "  make study-review ARGS=\"--skip-run --dry-run\"  reuse existing report, no LLM calls"
	@echo "  make study-review ARGS=\"bear_arm\"  grade another study (see: make studies)"
	@echo ""
	@echo "  make dashboard      DASHBOARD: rebuild site/dashboard.html (incl. every study + its last run, the regime-watch table, and a prereg-<name>.html page per registration) and open it"
	@echo "  make study-check    per-study last-run status, no HTML"
	@echo ""
	@echo "  make study-chart    CHART: render account_sim's result → study_output fragment + site/account-sim-charts.html"
	@echo "  make study-chart CHART=regime OPEN=1     regime cut, opened in a browser (CHART: account_sim|regime|compounding)"
	@echo "  make study-chart ARM=structure            chart the --structure-universe arm's export (fragment only)"
	@echo "  make study-chart ARGS=\"--out /tmp/page.html\"  (also --report, --positions, --capital, --no-site)"
	@echo "  make study-docs     DOCS: rebuild every generated site page (chart pages, then the dashboard)"
	@echo ""
	@echo "  make check-doc-links   verify cross-links inside README.md/CLAUDE.md/GEMINI.md/docs/**/research/**"
	@echo "  make check-doc-links ARGS=\"--strict\"  also fail on links into the generated site/ (normally a warning)"
	@echo "  make check-prose       readability of the research/ + docs/ blocks touched since HEAD (writing-guide limits)"
	@echo "  make seal-census       holdout seal: sealed rows and priced dates, counts only (unseal at 40)"
	@echo ""
	@echo "  make clean        delete every regenerable file (scratch + study output)"
	@echo "  make clean-dry    preview it, delete nothing"
	@echo "  make clean-list   every clean target, its size, and how to rebuild it"
	@echo "  make clean ARGS=\"--caches --yes\"  also drop the refetchable scrape caches"
	@echo ""
	@echo "  make clean-studies clear backtests/study_output/, keeping each -latest.txt"
	@echo "  make clean-studies ARGS=\"--all\"  wipe it (add --force to drop cited/gate-marked reports, --dry-run to preview)"
	@echo ""
	@echo "  make export-tabs   pull the Sheets tabs → backtests/to_evaluate/ (overwrites same-named exports)"
	@echo "  make export-tabs ARGS=\"--dry-run\"  fetch + report, install nothing (also --list, --tabs A,B)"
	@echo ""
	@echo "  make baseline      append today's baseline row"
	@echo ""
	@echo "  make daily-loop    mech-regime, bounded backtest+proxy, journal, deploy card, backup (START=YYYY-MM-DD DRY=1 ARGS=\"--skip-backup|--skip-backtest\")"
	@echo "  make pacemaker     pace today's flow scrapes + close scrape on this laptop, then compile (DRY=1 ARGS=\"--force|--skip-compile\")"
	@echo "  make journal       fetch today's IBKR fills (Flex) → reconcile vs analysis → report + Sheets"
	@echo "  make journal-dry   same, but write nothing (shows the rows it would append)"
	@echo "  make journal ARGS=\"--offline\"  read portfolio/input/ only, no network"
	@echo "  make journal-replay ARGS=\"--from-raw journal/raw/ibkr-<date>-<HHMM>.json\"  offline replay"
	@echo "  make journal-page-pull  download the latest journal page from Drive and open it"
	@echo "  make journal-recommend  deploy card for the next session (add ARGS=\"--no-llm\")"
	@echo "  make journal-page-open  rebuild site/journal-latest.html and open it"
	@echo ""
