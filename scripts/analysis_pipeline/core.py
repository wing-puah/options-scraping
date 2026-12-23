"""
Core logic for the options flow analysis pipeline.

    fetch    → fetch.fetch_data                        (deterministic)
    analyze  → headless engine call (claude)          (LLM, isolated context)
    write    → sheets_client.append_rows(tab)         (deterministic)

The only LLM touchpoint is a single headless call per date, run from a neutral
working directory so the framework, method file, and raw flow data are never
loaded into the *calling* agent's context. All operator-facing knobs live in
`config.py`; this module is the plumbing that wires them together.

Determinism note: the plumbing (fetch, prompt assembly, row expansion, write) is
deterministic; the analysis step is not — there is no temperature knob over the
headless CLIs, so expect run-to-run variation. We constrain it with a fixed
prompt + explicit JSON contract and retry on parse failure, nothing more.
"""
from .fetch import (
    _last_n_trading_days,
    _latest_available_date,
    fetch_data,
    load_flow_rows_for_scoring,
)
from lib.drive_client import get_drive_client
from lib import sheets_client
from lib.logger import setup_logging
from lib.mech_regime import cell_for_date
from lib.price_catalyst import compute_play_scores, price_catalyst_from_flow_rows
from lib.vol_snapshot import VixNotPublished
import argparse
import csv
import hashlib
import json
import logging
import math
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import date, datetime, timedelta
from pathlib import Path

from dotenv import load_dotenv

from . import config
from .config import ENGINES, ROW_COLUMNS

load_dotenv(config.ROOT / ".env")
sys.path.insert(0, str(config.ROOT))


log = logging.getLogger("analysis_pipeline")


def _strip_output_section(framework_md: str) -> str:
    """Drop the framework's flat-schema '## Output Format' tail; we supply our own."""
    return framework_md.split("## Output Format", 1)[0].rstrip()


def build_prompt(framework_md: str, method_md: str, data_md: str, date_str: str,
                 focus_tickers: list[str] | None = None) -> str:
    """Assemble the full self-contained analysis prompt for the headless engine.

    When ``focus_tickers`` is set, the coverage section of the contract is
    overridden so the model returns plays only for those tickers.
    """
    contract = config.ANALYSIS_PROMPT_CONTRACT
    if focus_tickers:
        contract += "\n" + config.ANALYSIS_FOCUS_OVERRIDE.format(
            tickers=", ".join(t.upper() for t in focus_tickers))
    return "\n\n".join([
        "# Options flow analysis",
        "You are analyzing options flow data. Apply the method to the "
        "data and return the JSON described at the end. Work only from what is "
        "in this prompt — do not run commands or read files.",
        f"Date being analyzed: {date_str}",
        "## Method (judgment)\n\n" + method_md,
        "## Framework (vocabulary)\n\n" + _strip_output_section(framework_md),
        contract,
        "## Fetched data\n\n" + data_md,
    ])


def _extract_json(text: str) -> dict:
    """Pull the model's JSON object out of raw text, tolerating stray fences/prose."""
    s = text.strip()
    if s.startswith("```"):
        s = s.split("```", 2)[1] if s.count("```") >= 2 else s.strip("`")
        if s.lstrip().startswith("json"):
            s = s.lstrip()[4:]
    start, end = s.find("{"), s.rfind("}")
    if start == -1 or end == -1 or end < start:
        raise ValueError("no JSON object found in model output")
    return json.loads(s[start:end + 1])


# Per-play keys the JSON contract (config.ANALYSIS_PROMPT_CONTRACT) requires on
# every element of `plays`. This checks PRESENCE only, never non-empty content:
# `regime` is explicitly allowed to be blank ("Leave EMPTY if there is nothing
# ticker-specific to add" — config.py), and treating every field as
# non-empty-or-bust invites "fixing" a blank one by copying the MARKET-level
# regime/signal onto it, which is the exact regression `analysis_to_rows`
# guards against (see the INVARIANT comment there and CLAUDE.md Invariants).
_PLAY_REQUIRED_KEYS = (
    "ticker", "asset_class", "pattern", "regime", "signal", "structure",
    "thesis", "trigger", "invalidation", "score", "key_level", "direction",
    "flow_intent", "horizon", "alternative_interpretation",
)

# Enum vocabularies from the same contract. A play outside one of these breaks
# a downstream reader silently rather than loudly — e.g. an off-vocabulary
# `structure` qualifier breaks the backtest's structure parser (see the
# `debit`/`credit`-in-the-name warning in config.ANALYSIS_PROMPT_CONTRACT) and
# an off-vocabulary `horizon` can't be bucketed at all. `structure` itself is
# free text (a name plus strikes, not a closed set) and is deliberately not
# enum-checked here.
_ASSET_CLASSES = {"stock", "etf"}
_PATTERNS = {"TF", "TF-S", "MR", "GE", "VC", "PU", "DP"}
_DIRECTIONS = {"bullish", "bearish", "neutral"}
_FLOW_INTENTS = {"DIRECTIONAL", "VOLATILITY", "HEDGE", "SYNTHETIC STOCK"}
_HORIZONS = {"14", "60", "180", "720"}


def _validate_play(play: dict, index: int) -> None:
    """Raise ValueError on a play missing a contract key or off-vocabulary enum."""
    label = str(play.get("ticker") or "").strip() or f"play[{index}]"
    missing = [k for k in _PLAY_REQUIRED_KEYS if k not in play]
    if missing:
        raise ValueError(f"{label}: missing required key(s) {missing}")
    if not str(play.get("ticker", "")).strip():
        raise ValueError(f"play[{index}]: blank ticker")
    for field, normalize, allowed in (
        ("asset_class", str.lower, _ASSET_CLASSES),
        ("pattern", str.upper, _PATTERNS),
        ("direction", str.lower, _DIRECTIONS),
        ("flow_intent", str.upper, _FLOW_INTENTS),
        ("horizon", str.strip, _HORIZONS),
    ):
        value = normalize(str(play.get(field, "")).strip())
        if value not in allowed:
            raise ValueError(
                f"{label}: {field}={play.get(field)!r} not in {sorted(allowed)}")
    # `trigger`/`invalidation` carry the entry and exit conditions; a blank one is
    # an unusable play. (`regime`/`signal` stay presence-only — blank by design.)
    for field in ("trigger", "invalidation"):
        value = play.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{label}: {field} must be a non-blank string")
    score = play.get("score")
    if not isinstance(score, dict):
        raise ValueError(f"{label}: score must be an object")
    vol = score.get("vol")
    cap = (config.SCORE_VOL_CAP_VOLATILITY
           if str(play["flow_intent"]).strip().upper() == "VOLATILITY"
           else config.SCORE_VOL_CAP)
    if isinstance(vol, bool) or not isinstance(vol, int) or not 0 <= vol <= cap:
        raise ValueError(f"{label}: score.vol={vol!r} must be an integer in 0..{cap}")
    key_level = play.get("key_level")
    if (isinstance(key_level, bool) or not isinstance(key_level, (int, float))
            or not math.isfinite(key_level)):
        raise ValueError(f"{label}: key_level={key_level!r} must be a finite number")


def _validate_themes(themes: object) -> None:
    """Raise ValueError on a malformed `themes` list (contract: objects whose
    `breadth` is an integer). A missing `breadth` is tolerated; a wrong type is not."""
    if not isinstance(themes, list):
        raise ValueError("analysis 'themes' must be a list")
    for i, t in enumerate(themes):
        if not isinstance(t, dict):
            raise ValueError(f"themes[{i}] is not an object")
        b = t.get("breadth")
        if "breadth" in t and (isinstance(b, bool) or not isinstance(b, int)):
            raise ValueError(f"themes[{i}]: breadth={b!r} must be an integer")


def _parse_and_validate(text: str) -> dict:
    """Extract the JSON object from a model's final message and check it against
    the output contract (config.ANALYSIS_PROMPT_CONTRACT): the top-level keys,
    then every play's required keys and enum vocabulary.

    A zero-length `plays` list is NOT rejected here — a thin day can
    legitimately return none, and rejecting it here would make a retry the
    only way to paper over a genuinely empty day. `core.main()` instead
    refuses the WRITE for a zero-play analysis (see the zero-plays guard).
    """
    analysis = _extract_json(text)
    for key in ("regime", "signals", "themes", "plays"):
        if key not in analysis:
            raise ValueError(f"analysis missing '{key}' key")
    _validate_themes(analysis["themes"])
    plays = analysis["plays"]
    if not isinstance(plays, list):
        raise ValueError("analysis 'plays' must be a list")
    for i, p in enumerate(plays):
        if not isinstance(p, dict):
            raise ValueError(f"play[{i}] is not an object")
        _validate_play(p, i)
    return analysis


def _claude_bin() -> str:
    """Path to the `claude` CLI: $CLAUDE_BIN, then PATH, then known install dirs.

    Raises FileNotFoundError naming every place looked, so a missing CLI fails
    with a readable message instead of a bare Errno 2 on each retry.
    """
    override = os.environ.get("CLAUDE_BIN")
    if override:
        return override
    found = shutil.which("claude")
    if found:
        return found
    for cand in config.CLAUDE_BIN_FALLBACKS:
        if cand.is_file() and os.access(cand, os.X_OK):
            return str(cand)
    raise FileNotFoundError(
        "claude CLI not found on PATH or in "
        + ", ".join(str(c) for c in config.CLAUDE_BIN_FALLBACKS)
        + "; set CLAUDE_BIN")


def _invoke_claude(prompt: str, model: str | None, cwd: str) -> tuple[dict, str]:
    """One `claude -p` call. Prompt on stdin; stdout is a JSON array of events.

    Returns ``(analysis, raw_text)`` — the parsed JSON object AND the model's
    raw final message. The raw text is returned rather than logged/discarded so
    a ``--output-dir`` run can archive exactly what the engine said (a prompt
    evaluation is only auditable if the response is kept alongside the parse).
    """
    proc = subprocess.run(
        [_claude_bin(), "-p", "--output-format", "json", "--model", model or config.ENGINES["claude"].default_model or "opus"],
        input=prompt, capture_output=True, text=True, cwd=cwd,
        timeout=config.REQUEST_TIMEOUT_S, check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            f"claude exited {proc.returncode}: {proc.stderr[:500]}")
    parsed = json.loads(proc.stdout)
    # New Claude CLI emits a JSON array of events; find the result entry.
    if isinstance(parsed, list):
        result_events = [e for e in parsed if isinstance(e, dict) and e.get("type") == "result"]
        wrapper = result_events[-1] if result_events else {}
    else:
        wrapper = parsed
    if wrapper.get("is_error"):
        raise RuntimeError(f"claude reported error: {wrapper.get('result')}")
    raw_text = wrapper.get("result", "")
    global _last_served_model
    _last_served_model = _served_model(wrapper)
    return _parse_and_validate(raw_text), raw_text


# Maps each engine name in config.ENGINES to the function that invokes its CLI.
_RUNNERS = {"claude": _invoke_claude}

# Set by a real run_engine() call to the attempt number that produced the
# accepted analysis, so a --output-dir manifest can record which attempt won
# without changing run_engine's return type (every existing test that stubs
# out run_engine returns a bare 2-tuple, and main() must keep unpacking it the
# same way regardless). Left at its previous value — stale or None — when
# run_engine is stubbed out, so a reader must treat that as "unknown", not
# load-bearing.
_last_attempt: int | None = None

# The model id the engine reports having served the accepted analysis, set by
# the runner (``_invoke_claude`` reads it off the result event's
# ``modelUsage``). Reset to None at the start of every run_engine() call, so a
# stubbed runner or a CLI that does not report it leaves None — never a stale
# id from an earlier date. main() then falls back to the requested model name.
_last_served_model: str | None = None


def _served_model(wrapper: dict) -> str | None:
    """The main model in a ``claude -p`` result event's ``modelUsage``.

    The CLI can bill side calls to a smaller model in the same session, so the
    entry with the most output tokens is taken as the one that wrote the answer.
    """
    usage = wrapper.get("modelUsage")
    if not isinstance(usage, dict) or not usage:
        return None
    def _out(k):
        v = usage[k]
        return (v.get("outputTokens") or 0) if isinstance(v, dict) else 0
    return max(usage, key=_out)


def run_engine(engine: str, prompt: str, model: str | None) -> tuple[dict, str]:
    """Run one headless analysis via the chosen engine, with retries.

    Returns ``(analysis, raw_text)``: the parsed analysis plus the engine's raw
    final message, so ``--output-dir`` runs can persist the response verbatim.
    The winning attempt number is recorded separately in the module-level
    ``_last_attempt`` (see its comment) rather than added to this tuple.

    The engine step is the only LLM touchpoint. The runner executes from a
    throwaway cwd so the project's CLAUDE.md / AGENTS.md and skills never load
    into the isolated session. Retries on non-zero exit, timeout, or unparseable
    output (which now includes a play missing a contract key or off-vocabulary
    enum — see ``_parse_and_validate`` — so a badly-shaped response gets a
    fresh attempt exactly like an unparseable one).
    """
    global _last_attempt, _last_served_model
    _last_served_model = None
    invoke = _RUNNERS[engine]
    cfg = config.ENGINES.get(engine)
    last_err: Exception | None = None
    with tempfile.TemporaryDirectory() as neutral_cwd:
        for attempt in range(1, config.MAX_ATTEMPTS + 1):
            # On retries, drop to fallback_model if the caller didn't pin a model.
            effective_model = model
            if effective_model is None and attempt > 1 and cfg and cfg.fallback_model:
                effective_model = cfg.fallback_model
            log.info("%s analyze attempt %d/%d (model=%s)",
                     engine, attempt, config.MAX_ATTEMPTS, effective_model or "engine default")
            _last_served_model = None
            try:
                result = invoke(prompt, effective_model, neutral_cwd)
                _last_attempt = attempt
                return result
            except (subprocess.TimeoutExpired, json.JSONDecodeError, ValueError,
                    RuntimeError, OSError) as e:
                last_err = e
                log.warning("%s attempt %d failed: %s", engine, attempt, e)
                continue
    _last_attempt = None
    raise RuntimeError(
        f"{engine} analysis failed after {config.MAX_ATTEMPTS} attempts: {last_err}")


def _join(value) -> str:
    """Sheets cells are strings; flatten a list field into a readable string."""
    if isinstance(value, list):
        return " | ".join(str(v) for v in value)
    return str(value or "")


def _multiline_signal(value) -> str:
    """Format the pipe-separated tagged-evidence signal onto multiple lines.

    The model returns signals like '[FLOW] x | [FLOW] y | [PRICE] z' — readable
    as a stream but cramped in a Sheets cell. One tag per line is much easier to
    scan when sheet wrap is on.
    """
    joined = _join(value).strip()
    if not joined:
        return ""
    parts = [p.strip() for p in joined.split("|")]
    return "\n".join(p for p in parts if p)


def _load_rollup_metrics(audit_path: Path) -> dict[str, dict]:
    """Read a date's scored-rollup CSV → ``{SYMBOL: {oi_confirm_pct, cpir, iv_spread, iv_skew, iv_pct}}``.

    The rollup is written by the fetch step at ``audit/<date>-rollup.csv`` before
    this runs, so the metrics are available to join onto the play rows. Returns
    ``{}`` when the file is missing (e.g. a fetch that wrote no audit). One row per
    ticker per section (stocks/etfs); keyed by upper-cased ``Symbol``."""
    if not audit_path.exists():
        return {}
    out: dict[str, dict] = {}
    with audit_path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            sym = (row.get("Symbol") or "").strip().upper()
            if not sym:
                continue
            out[sym] = {k: (row.get(col) or "").strip()
                        for k, col in config.ROLLUP_METRIC_COLS.items()}
    return out


def _score_cells(score: object, computed: dict | None = None) -> dict:
    """Turn a play's ``score`` object ({vol} points, model-emitted — flow/dealer
    were dropped in v4) plus ``computed`` ({score_price,score_catalyst},
    pipeline-computed from lib.price_catalyst.compute_play_scores) into the sheet
    cells score_price/score_vol/score_catalyst + score_total (summed here, never
    trusted to the model). Missing/non-numeric components → blank; the total is
    the sum of whichever of the 3 final components are present (blank if none),
    so it runs 0–50 (0–55 for VOLATILITY intent) and is NOT comparable to a v3
    row's 0–100 total."""
    obj = score if isinstance(score, dict) else {}
    computed = computed or {}

    def _int(v):
        try:
            return int(round(float(v)))
        except (TypeError, ValueError):
            return None

    comps = {col: _int(obj.get(key)) for col, key in config.SCORE_COMPONENT_COLS.items()}
    comps["score_price"] = _int(computed.get("score_price"))
    comps["score_catalyst"] = _int(computed.get("score_catalyst"))
    present = [v for v in comps.values() if v is not None]
    cells = {"score_total": sum(present) if present else ""}
    cells.update({col: (v if v is not None else "") for col, v in comps.items()})
    return cells


def _format_themes(themes: object) -> str:
    """Render the market-level ``themes`` array into a labeled block for the
    MARKET row's signal cell. Returns "" when there is nothing to show. Breadth is
    shown as a plain count — it is deliberately NOT a score multiplier."""
    if not isinstance(themes, list):
        return ""
    lines: list[str] = []
    for t in themes:
        if not isinstance(t, dict):
            continue
        name = str(t.get("theme", "")).strip()
        if not name:
            continue
        tickers = t.get("tickers") or []
        if isinstance(tickers, str):
            tickers = [tickers]
        tickers_str = ", ".join(str(x).strip() for x in tickers if str(x).strip())
        breadth = str(t.get("breadth", "")).strip()
        read = str(t.get("read", "")).strip()
        head = f"{name} (breadth {breadth})" if breadth else name
        line = f"{head}: {tickers_str}" if tickers_str else head
        if read:
            line += f" — {read}"
        lines.append(f"  {line}")
    return "Themes:\n" + "\n".join(lines) if lines else ""


def _mech_cell(date_str: str) -> str:
    """Mechanical regime cell for `date_str`, logged loudly when unavailable.

    The value lands on every row of the run and is read by a person at deploy
    time (deployment-rules.md §"Exit management"), so a missing/stale SPY/VIX
    table must be noisy — a silently wrong exit profile is the failure this
    column exists to prevent. Never raises: the analysis is still worth writing
    without the label.
    """
    value, warning = cell_for_date(config.MECH_REGIME_CSV, date_str)
    if warning:
        log.warning("mech_cell unavailable for %s: %s", date_str, warning)
    return value


def analysis_to_rows(analysis: dict, date_str: str, window_start: str, window_end: str,
                     rollup_metrics: dict[str, dict] | None = None,
                     play_scores: dict[str, dict] | None = None,
                     mech_cell: str = "",
                     provenance: dict | None = None) -> list[dict]:
    """Expand one analysis JSON into the per-ticker rows (schema = config.ROW_COLUMNS).

    INVARIANT — do not regress (fixed June 2026):
      - The MARKET row carries the top-level `regime` and `signals` (+ folded
        themes).
      - Each play row carries its OWN `regime` and `signal` from inside the play
        dict — NOT the market-level fields. Either may be empty.
      - Never replace `p.get("regime")` / `p.get("signal")` with `market_regime`
        / `market_signal` (or hardcoded "") as a "simplification" — that
        collapses ticker-specific evidence into a duplicated market read, which
        is the exact regression this guards against.
    """
    market_regime = _join(analysis.get("regime")).strip()
    market_signal = _multiline_signal(analysis.get("signals"))

    # themes has no dedicated column; fold the market-level thematic
    # breakdown into the MARKET row's signal cell (which backtest.py does not
    # parse) so the information survives. Presentation only — breadth is a
    # count of independent names, never a score multiplier.
    themes_text = _format_themes(analysis.get("themes"))
    if themes_text:
        market_signal = f"{market_signal}\n\n{themes_text}" if market_signal else themes_text

    created_datetime = datetime.now().isoformat(timespec="seconds")
    rollup_metrics = rollup_metrics or {}
    prov = provenance or {}

    def _row(ticker, regime, signal, play, trigger, invalidation,
             horizon="", metrics=None, scores=None):
        m = metrics or {}
        s = scores or {}
        return dict(zip(ROW_COLUMNS, [
            date_str, ticker, regime, signal, play, horizon, trigger, invalidation,
            window_start, window_end, created_datetime,
            # Deterministic per-ticker rollup context (blank on the MARKET row —
            # these are per-name flow metrics, not a market-level read).
            m.get("oi_confirm_pct", ""), m.get("cpir", ""), m.get("iv_spread", ""), m.get("iv_skew", ""),
            m.get("iv_pct", ""),
            # Evidence-quality score, component breakdown + summed total (blank on
            # the MARKET row and whenever the play omits `score`). v4 dropped
            # score_flow/score_dealer, so the total sums three factors and runs
            # 0–50 — not comparable to a v3 row's 0–100.
            s.get("score_total", ""),
            s.get("score_price", ""), s.get("score_vol", ""), s.get("score_catalyst", ""),
            # Deterministic conviction Score/ScoreLabel (lib/flow_summary/core.py),
            # joined by ticker just like the rollup-context block above.
            m.get("conviction_score", ""), m.get("conviction_score_label", ""),
            # Deterministic per-ticker price read (lib/price_catalyst.py), joined by
            # ticker like the block above: signed price-trend vector + days-to-earnings.
            m.get("price_vector", ""), m.get("days_to_earnings", ""),
            # Mechanical regime cell for the date — market-level, so the same
            # value on every row including MARKET (unlike the per-ticker blocks
            # above, which are blank there). Passed in by the caller, not read
            # here, so tests stay independent of the local SPY/VIX table.
            mech_cell,
            # Why `iv_pct` reads the way it does (blank on the MARKET row, like the
            # per-ticker block above). Carried so a blank IVpct caused by Barchart's
            # rolling-window retention (`out_of_window`) is separable from a genuine
            # one — they imply different Step-4 structure choices.
            m.get("iv_pct_status", ""),
            # Run provenance (A3): prompt digests + served model. Run-level, so
            # the same on every row including MARKET.
            prov.get("framework_sha256", ""), prov.get("method_sha256", ""),
            prov.get("model", ""),
        ]))

    rows = [_row("MARKET", market_regime, market_signal, "", "", "")]
    for p in analysis.get("plays", []) or []:
        ticker = str(p.get("ticker", "")).strip().upper()
        if not ticker:
            continue
        # Build the play cell as labeled lines so each part is scannable in Sheets.
        # First line: [flow_intent] — the intent classification, upper-cased. The
        # numeric score (component breakdown) and horizon now have their OWN sheet
        # columns, so they no longer clutter the bracket (and the backtest reads
        # horizon off its column instead of regex-scraping this line).
        play_lines: list[str] = []
        flow_intent = str(p.get("flow_intent", "")).strip().upper()
        if flow_intent:
            play_lines.append(f"[{flow_intent}]")
        headline_parts = [str(p.get(k, "")).strip() for k in ("pattern", "structure", "thesis")]
        headline = " | ".join(x for x in headline_parts if x)
        if headline:
            play_lines.append(headline)
        # `trigger` now has its own sheet column (after `play`), so it is no longer
        # folded into the play cell — only the Alt line stays inline.
        alt = str(p.get("alternative_interpretation", "")).strip()
        if alt:
            play_lines.append(f"Alt: {alt}")
        play_text = "\n".join(play_lines)
        trigger = str(p.get("trigger", "")).strip()
        horizon = str(p.get("horizon", "")).strip()
        scores = _score_cells(p.get("score"), play_scores.get(ticker) if play_scores else None)
        play_regime = _join(p.get("regime")).strip()
        play_signal = _multiline_signal(p.get("signal"))
        rows.append(_row(ticker, play_regime, play_signal, play_text, trigger,
                         str(p.get("invalidation", "")).strip(), horizon=horizon,
                         metrics=rollup_metrics.get(ticker, {}), scores=scores))
    return rows


def _warn_if_below_targets(analysis: dict) -> None:
    """Log a non-fatal warning when a run returns fewer plays than the contract asks for.

    Counts are by the play's `asset_class` tag; the run is never blocked — thin
    days legitimately yield fewer setups, so this is operator visibility only.
    """
    plays = analysis.get("plays") or []
    stocks = sum(1 for p in plays if str(p.get("asset_class", "")).strip().lower() == "stock")
    etfs = sum(1 for p in plays if str(p.get("asset_class", "")).strip().lower() == "etf")
    if stocks < config.MIN_STOCK_PLAYS or etfs < config.MIN_ETF_PLAYS:
        log.warning(
            "Play coverage below target: %d stock (want >=%d), %d ETF (want >=%d)",
            stocks, config.MIN_STOCK_PLAYS, etfs, config.MIN_ETF_PLAYS,
        )


def _dates_to_process(args, client) -> list[str]:
    """Resolve the invocation flags into an ordered list of trading dates."""
    if args.date:
        return [args.date]
    if args.start and args.end:
        d, last, out = date.fromisoformat(
            args.start), date.fromisoformat(args.end), []
        while d <= last:
            if d.weekday() < 5:
                out.append(d.isoformat())
            d += timedelta(days=1)
        return out
    latest = _latest_available_date(client)
    if not latest:
        log.error("No data available in Drive to analyze")
        return []
    return [latest]


# ─── The already-analysed guard ────────────────────────────────────────────────
# `append_rows` appends. It does not upsert, and a Sheets tab has no undo, so a
# second run on a date that already has rows leaves the tab holding BOTH runs'
# plays — and because two runs of a non-deterministic LLM propose DIFFERENT
# plays rather than copies, that is not a duplicate anyone can dedupe later. It
# is two populations pooled into one, which is a decision about what the book
# IS, and it silently reaches every study that loads the export. It happened
# three times before this guard existed (2024-09-16, 2025-09-10, 2025-09-18);
# on 2025-09-18 the two runs disagreed about the MARKET regime itself.
#
# So the pipeline REFUSES a date the target tab already holds, and the refusal
# is checked ONCE, before the first fetch and long before any LLM spend.
# `--allow-duplicate-date` is the deliberate override; it appends anyway, which
# is almost never what you want — the repair for a bad run is to delete its rows
# from the tab first, keyed on `created_datetime`.

def _already_analysed(tab: str, dates: list[str],
                      focus_tickers: list[str] | None = None) -> set[str]:
    """Which of ``dates`` the tab already holds rows for.

    A ticker-focused run is narrowed to the tickers it was asked for: the
    ticker-specific tab is legitimately written many times for one date with
    different names, and only a repeat of the SAME name doubles anything.
    """
    wanted = {d for d in dates}
    rows = sheets_client.get_all_rows(tab)
    if focus_tickers:
        names = {t.upper() for t in focus_tickers}
        return {d for d in wanted
                if any(str(r.get("date", "")).strip() == d
                       and str(r.get("ticker", "")).strip().upper() in names
                       for r in rows)}
    return {d for d in wanted if any(str(r.get("date", "")).strip() == d for r in rows)}


def _drop_already_analysed(args, tab: str, dates: list[str],
                           focus_tickers: list[str] | None) -> tuple[list[str], list[str]]:
    """Split ``dates`` into (to run, already on the tab).

    Skipped entirely when the run cannot produce rows for the tab at all:
    `--skip-llm` writes no analysis, and `--output-dir` is a hard fork that
    never reaches `append_rows`. Neither should need Sheets credentials just to
    be told about a tab it will not touch. A `--dry-run` IS checked, so the
    refusal surfaces before the LLM call rather than after it, but it only warns
    — a run that writes nothing cannot double anything.
    """
    if args.skip_llm or args.output_dir or args.allow_duplicate_date:
        if args.allow_duplicate_date and not (args.skip_llm or args.output_dir):
            log.warning("--allow-duplicate-date: the already-analysed check is OFF; "
                        "rows for a date already on '%s' will be APPENDED beside it", tab)
        return dates, []

    present = _already_analysed(tab, dates, focus_tickers)
    if not present:
        return dates, []

    scope = f" for {', '.join(sorted(t.upper() for t in focus_tickers))}" if focus_tickers else ""
    if args.dry_run:
        log.warning("--dry-run: '%s' ALREADY holds rows%s for %s — a real run would refuse these",
                    tab, scope, ", ".join(sorted(present)))
        return dates, []

    for d in sorted(present):
        log.error("REFUSING %s: '%s' already holds rows%s for it. Re-analysing APPENDS a "
                  "second, DIFFERENT set of plays beside the first. Delete the unwanted "
                  "run's rows from the tab (keyed on created_datetime) first, or pass "
                  "--allow-duplicate-date if pooling both runs is really what you want.",
                  d, tab, scope)
    return [d for d in dates if d not in present], sorted(present)


def _compute_play_scores(analysis: dict, date_str: str) -> dict[str, dict]:
    """Per-ticker ``{"score_price": int, "score_catalyst": int}`` from fetched
    price-history/earnings data (lib.price_catalyst), keyed by upper-cased ticker.

    Re-downloads the compiled flow rows (scripts/collector/daily/fetch_price_catalyst.py's
    enrichment columns) independently of the earlier fetch step, same as the
    rollup-metrics / IV-percentile reads. Degrades to ``{}`` on any failure —
    e.g. a date not yet enriched — so a play's score_price/score_catalyst cells
    fall back to blank rather than crashing the run."""
    try:
        flow_rows = load_flow_rows_for_scoring(date_str)
        cells_by_ticker = price_catalyst_from_flow_rows(flow_rows)
        trade_date = date.fromisoformat(date_str)
        play_scores: dict[str, dict] = {}
        for p in analysis.get("plays", []) or []:
            ticker = str(p.get("ticker", "")).strip().upper()
            if ticker:
                play_scores[ticker] = compute_play_scores(cells_by_ticker.get(ticker, {}), p, trade_date)
        return play_scores
    except Exception:
        log.exception("Could not compute price/catalyst scores for %s", date_str)
        return {}


# ─── Local (non-Sheets) output ─────────────────────────────────────────────────
# `--output-dir` exists for PROMPT EVALUATION: run a candidate framework/method
# against a date and keep the whole artefact set locally. It is deliberately a
# hard fork of the write step, not a flavour of --dry-run: a run that names an
# output dir NEVER reaches sheets_client.append_rows, so a candidate prompt's
# rows can never land in AnalysisClaude. The already-analysed guard below is
# the other half of that protection and the two are deliberately independent:
# the guard refuses a date the tab already holds, but a candidate prompt's rows
# for a NEW date would pass it, and those must not reach the tab either.

def _file_digest(path: Path) -> str:
    """Short sha256 of a prompt file, recorded so a run is traceable to its inputs."""
    try:
        return hashlib.sha256(Path(path).read_bytes()).hexdigest()[:12]
    except OSError:
        return ""


def write_local_output(output_dir: Path, date_str: str, analysis: dict | None = None,
                       prompt_text: str | None = None, raw_response: str | None = None,
                       rows: list[dict] | None = None,
                       meta: dict | None = None) -> dict:
    """Write one date's analysis artefacts under ``output_dir``; append a manifest line.

    Files (each written only when its input was supplied, so a --skip-llm run
    snapshots the prompt alone):
      ``<date>.json``          parsed analysis
      ``<date>-prompt.md``     the assembled prompt, verbatim
      ``<date>-response.json`` the engine's raw final message (wrapped)
      ``<date>-rows.csv``      exactly the rows Sheets would have received,
                               in ROW_COLUMNS order

    Returns the manifest entry that was appended to ``manifest.jsonl``.
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    written: list[str] = []

    if analysis is not None:
        path = output_dir / f"{date_str}.json"
        path.write_text(json.dumps(analysis, indent=2), encoding="utf-8")
        written.append(path.name)
    if prompt_text is not None:
        path = output_dir / f"{date_str}-prompt.md"
        path.write_text(prompt_text, encoding="utf-8")
        written.append(path.name)
    if raw_response is not None:
        path = output_dir / f"{date_str}-response.json"
        path.write_text(json.dumps({"date": date_str, "raw": raw_response}, indent=2),
                        encoding="utf-8")
        written.append(path.name)
    if rows is not None:
        path = output_dir / f"{date_str}-rows.csv"
        with path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(ROW_COLUMNS), extrasaction="ignore")
            writer.writeheader()
            writer.writerows([{k: r.get(k, "") for k in ROW_COLUMNS} for r in rows])
        written.append(path.name)

    entry = {
        "date": date_str,
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "n_rows": len(rows) if rows is not None else 0,
        "files": written,
        **(meta or {}),
    }
    with (output_dir / "manifest.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")
    log.info("Local output for %s → %s (%s)", date_str, output_dir, ", ".join(written) or "manifest only")
    return entry


def _print_report(date_str: str, analysis: dict, *, tab: str, written: bool) -> None:
    print(f"\n=== {date_str} ===")
    print(f"Regime: {_join(analysis.get('regime'))}")
    signals = _join(analysis.get("signals"))
    if signals:
        print(f"Signals: {signals}")
    plays = analysis.get("plays") or []
    if plays:
        print("Plays:")
        for p in plays:
            line = " | ".join(str(x) for x in [p.get(
                "ticker"), p.get("structure"), p.get("trigger")] if x)
            print(f"  - {line}")
    else:
        print("Plays: none")
    print(f"Written to {tab}: {'yes' if written else 'no (dry-run)'}")


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="analysis_pipeline",
        description="Options flow analysis pipeline (fetch → headless claude → Sheets).")
    parser.add_argument("--engine", choices=sorted(ENGINES), default=config.DEFAULT_ENGINE,
                        help="Analysis engine: claude (→ AnalysisClaude). "
                             f"Default: {config.DEFAULT_ENGINE}.")
    parser.add_argument("--date", help="Single trading date YYYY-MM-DD.")
    parser.add_argument("--tickers",
                        help="Comma-separated symbols (e.g. NVDA,AMD,SPY) for a ticker-focused "
                             "run: narrows the per-ticker flow tables and returns plays only for "
                             f"these names. Writes to the {config.TICKER_SPECIFIC_TAB} tab "
                             "instead of the engine's daily tab. Full market context is retained.")
    parser.add_argument(
        "--start", help="Range start YYYY-MM-DD (use with --end).")
    parser.add_argument(
        "--end", help="Range end YYYY-MM-DD (use with --start).")
    parser.add_argument("--days", type=int, default=config.DEFAULT_DAYS,
                        help=f"Persistence window passed to the fetch step (default: {config.DEFAULT_DAYS}).")
    parser.add_argument("--top", type=int, default=config.DEFAULT_TOP_N,
                        help=f"Top-N tickers in rollup per flow section (default: {config.DEFAULT_TOP_N}).")
    parser.add_argument("--raw", type=int, default=config.DEFAULT_RAW_N,
                        help=f"Top-N raw trades per flow section (default: {config.DEFAULT_RAW_N}).")
    parser.add_argument("--model", default=None,
                        help="Model for the engine's headless call. Default: engine default "
                             "(claude→opus).")
    parser.add_argument("--dry-run", action="store_true",
                        help="Fetch + analyze but do not write to Sheets.")
    parser.add_argument("--allow-duplicate-date", action="store_true",
                        help="Analyse a date the target tab ALREADY holds rows for. Off by "
                             "default: the tab appends, so a second run leaves both runs' "
                             "plays on it, and two runs propose DIFFERENT plays rather than "
                             "copies. Use only when pooling both runs is the intent; the "
                             "usual repair is to delete the unwanted run's rows first.")
    parser.add_argument("--allow-stale-vix", action="store_true",
                        help="Analyse a date whose own VIX Yahoo has not published yet, using the "
                             "latest earlier VIX labelled with its date. Off by default: the date "
                             "is stopped before any model call and can be run again later.")
    parser.add_argument("--skip-llm", action="store_true",
                        help="Fetch data and write audit CSV only — skip LLM analysis entirely. "
                             "Prints the prepared markdown to stdout.")
    parser.add_argument("--output-dir", type=Path, default=None,
                        help="Write the analysis LOCALLY (json, prompt, raw response, rows CSV "
                             "in ROW_COLUMNS order, plus manifest.jsonl) and NEVER write to "
                             "Sheets — for prompt evaluation. The audit CSV is redirected under "
                             "<dir>/audit/ too. With --skip-llm, writes the prompt + manifest only.")
    parser.add_argument("--framework-file", type=Path, default=None,
                        help=f"Override the analysis framework file (default: {config.FRAMEWORK_FILE}). "
                             "Must exist. Use with --output-dir to score a candidate prompt.")
    parser.add_argument("--method-file", type=Path, default=None,
                        help="Override the engine's method file (default: the engine's own). "
                             "Must exist. Use with --output-dir to score a candidate prompt.")
    return parser


def main(argv: list[str] | None = None) -> None:
    setup_logging()
    args = _build_parser().parse_args(argv)

    cfg = ENGINES[args.engine]
    model = args.model or cfg.default_model
    focus_tickers = [t.strip() for t in args.tickers.split(",") if t.strip()] if args.tickers else None
    # Ticker-focused runs route to a dedicated tab so they don't mix with the
    # full-market daily runs that backtest.py reads.
    tab = config.TICKER_SPECIFIC_TAB if focus_tickers else cfg.tab
    # Prompt inputs: the shipped files unless overridden. An override that does
    # not exist is fatal here rather than silently falling back — a prompt
    # evaluation scored against the WRONG prompt is worse than no run at all.
    framework_file = Path(args.framework_file) if args.framework_file else config.FRAMEWORK_FILE
    method_file = Path(args.method_file) if args.method_file else cfg.method_file
    for label, path in (("--framework-file", framework_file), ("--method-file", method_file)):
        if not path.exists():
            log.error("%s: no such file: %s", label, path)
            sys.exit(2)

    framework_md = ""
    method_md = ""
    # --skip-llm normally needs no prompt files; with --output-dir it still
    # assembles (and saves) the prompt, which is the cheap way to snapshot one.
    if not args.skip_llm or args.output_dir:
        framework_md = framework_file.read_text()
        method_md = method_file.read_text()
    if not args.skip_llm:
        log.info("Engine=%s model=%s tab=%s", args.engine, model or "engine default", tab)
        if focus_tickers:
            log.info("Ticker-focused run: %s → %s", ", ".join(focus_tickers), tab)
    log.info("Prompt files: framework=%s (sha256:%s) method=%s (sha256:%s)",
             framework_file, _file_digest(framework_file),
             method_file, _file_digest(method_file))
    if args.output_dir:
        log.info("LOCAL-ONLY run: output → %s; nothing will be written to '%s'",
                 args.output_dir, tab)

    def _meta(attempt: int | None = None) -> dict:
        meta = {
            "engine": args.engine,
            "model": model or "engine default",
            "framework_file": str(framework_file),
            "framework_sha256": _file_digest(framework_file),
            "method_file": str(method_file),
            "method_sha256": _file_digest(method_file),
            "argv": list(argv) if argv is not None else sys.argv[1:],
        }
        # Which retry attempt produced the accepted analysis (None when no
        # engine call happened, e.g. --skip-llm, or when run_engine is a test
        # stub that bypasses the real retry loop — see `_last_attempt`).
        if attempt is not None:
            meta["analysis_attempt"] = attempt
            meta["analysis_max_attempts"] = config.MAX_ATTEMPTS
        return meta

    client = get_drive_client()
    dates = _dates_to_process(args, client)
    if not dates:
        sys.exit(1)

    # Checked ONCE, before the first fetch and before any LLM spend.
    dates, already = _drop_already_analysed(args, tab, dates, focus_tickers)
    if not dates:
        log.error("Nothing to analyse: every requested date is already on '%s'.", tab)
        sys.exit(1)
    log.info("Dates to process: %s", ", ".join(dates))

    done, skipped, zero_plays, no_vix = [], [], [], []   # `already` is reported on its own line, not as a skip
    for d in dates:
        # A local-only run keeps its audit CSV inside the run dir, so a prompt
        # evaluation never overwrites the production audit/ rollup for the date.
        audit_root = (Path(args.output_dir) / "audit") if args.output_dir else (config.ROOT / "audit")
        audit_path = audit_root / f"{d}-rollup.csv"
        try:
            data_md = fetch_data(
                date_str=d, top_n=args.top, raw_n=args.raw, days=args.days,
                focus_tickers=focus_tickers, audit_csv_path=audit_path,
                allow_stale_vix=args.allow_stale_vix,
            )
        except VixNotPublished as exc:
            log.error("STOPPED %s before the model call: %s", d, exc)
            no_vix.append(str(exc))
            continue
        except Exception:
            log.exception("Fetch failed for %s", d)
            skipped.append(d)
            continue

        # fetch_data's SCORED path (this call — never raw=True/ticker=) renders
        # a "_No data available._" marker only for the two FLOW-kind sections
        # (stocks-flow, etfs-flow): the unusual-kind sections feed scoring only
        # and never get their own heading here. So 2 is the ceiling this path
        # can ever produce, not 4 (that count only applies to --raw/--ticker's
        # 4-section dump, which this call never takes). Requiring 4 meant a
        # date whose Drive files are entirely missing/empty never tripped this
        # skip: it went on to be "analysed" on empty tables instead. Checked
        # BEFORE the LLM call below, same as every other skip in this loop.
        if data_md.count("_No data available._") >= 2:
            log.info("No flow data for %s (Drive files missing/empty for both "
                     "flow sections) — skipping before any LLM call", d)
            skipped.append(d)
            continue

        if args.skip_llm:
            if args.output_dir:
                write_local_output(
                    args.output_dir, d,
                    prompt_text=build_prompt(framework_md, method_md, data_md, d, focus_tickers),
                    meta={**_meta(), "skip_llm": True})
            else:
                print(f"\n{'='*60}\n=== {d} — fetched data (audit: {audit_path}) ===\n{'='*60}\n")
                print(data_md)
            done.append(d)
            continue

        window = _last_n_trading_days(d, args.days)
        window_start, window_end = window[0], window[-1]
        try:
            prompt = build_prompt(framework_md, method_md, data_md, d, focus_tickers)
            analysis, raw_response = run_engine(args.engine, prompt, model)
        except Exception:
            log.exception("Analysis failed for %s", d)
            skipped.append(d)
            continue
        if not focus_tickers:  # coverage minimums don't apply to focused runs
            _warn_if_below_targets(analysis)
        n_plays = len(analysis.get("plays") or [])
        attempt_used = _last_attempt
        play_scores = _compute_play_scores(analysis, d)
        rows = analysis_to_rows(analysis, d, window_start, window_end,
                                rollup_metrics=_load_rollup_metrics(audit_path),
                                play_scores=play_scores,
                                mech_cell=_mech_cell(d),
                                provenance={
                                    "framework_sha256": _file_digest(framework_file),
                                    "method_sha256": _file_digest(method_file),
                                    "model": _last_served_model or model or "engine default",
                                })
        if args.output_dir:
            # Hard fork: local artefacts, and NEVER the Sheets append below —
            # unconditionally, not merely when --dry-run happens to be set,
            # and regardless of play count. A prompt evaluation run wants to
            # SEE a zero-play result (it's evidence about the candidate
            # prompt), not have it silently dropped like the write below.
            write_local_output(args.output_dir, d, analysis=analysis, prompt_text=prompt,
                               raw_response=raw_response, rows=rows,
                               meta={**_meta(attempt_used), "n_plays": n_plays})
            done.append(d)
            _print_report(d, analysis, tab=str(args.output_dir), written=True)
            continue
        if n_plays == 0:
            # Refuse rather than write the MARKET row alone. A MARKET-only row
            # looks, to any later reader (including an already-analysed guard
            # keyed on "does the tab hold a row for this date", if/when one is
            # added ahead of this write), exactly like "this date was
            # analysed" — with no play evidence to show for it and no way to
            # tell that apart from a real, empty-conviction day after the
            # fact. Investigate the engine response (log above from
            # run_engine's attempts) or re-run instead of writing this.
            log.error(
                "REFUSING to write %s: the analysis returned ZERO plays. A "
                "MARKET-only row is not written for this date.", d)
            zero_plays.append(d)
            _print_report(d, analysis, tab=tab, written=False)
            continue
        if not args.dry_run:
            sheets_client.append_rows(tab, rows)
            log.info("Wrote %d row(s) for %s to %s", len(rows), d, tab)
        else:
            log.info("--dry-run: %d row(s) for %s NOT written to %s", len(rows), d, tab)
        done.append(d)
        _print_report(d, analysis, tab=tab, written=not args.dry_run)

    label = "Fetched" if args.skip_llm else "Analyzed"
    print(f"\n{label}: {', '.join(done) or 'none'}")
    if already:
        print(f"Refused:  {', '.join(already)} (already on {tab}; --allow-duplicate-date overrides)")
    if zero_plays:
        print(f"Refused (zero plays): {', '.join(zero_plays)} "
              "(MARKET-only row not written; date stays open for re-run)")
    if skipped:
        print(f"Skipped:  {', '.join(skipped)}")
    for why in no_vix:
        print(f"STOPPED:  {why}. Nothing was written. Run the date again later, or add "
              "--allow-stale-vix to use the older reading, labelled with its date.")
    if not done or no_vix:
        sys.exit(1)
