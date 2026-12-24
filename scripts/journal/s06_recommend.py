"""
Step 6 — "what is the best position to take from the analysis?"

PRODUCTION TIER. Three parts, deliberately separated so the deterministic work
never depends on the model and the model can never see more than the rules
already cleared:

    rank()    PART A — the deterministic ranker. Reads one date's analysis
              plays plus the open book and applies `docs/deployment-rules.md`
              §0-§4 via `lib/mapping.py::ladder_tier` (the ONE
              encoding of §1-§3 — this module never reimplements a tier rule).
              Does all the real work; a `--no-llm` run is this function plus
              `render()` and nothing else.
    judge()   PART B — the ONE judgment call. Sees ONLY the survivors `rank()`
              returns (never a rejected/vetoed play) and is asked exactly three
              questions (see `lib/prompt.py`). Structurally cannot promote, re-tier,
              or resurrect anything — see the module-level note above
              `judge()` for exactly how that is enforced.
    apply_position_cap()
              The open-position cap (deployment-rules.md § Sizing). A separate
              step that `cmd_recommend` alone calls after `rank()`. It can
              only REMOVE a `deploy` flag. It is not inside `rank()` because
              the research replay (`lib/live_select.py`) calls `rank()` with
              a simulated book, and an operator ruling must not move it.
    render()  PART C — a markdown deploy card. Stands on its own with the
              judgment section marked "not run" when `judge()` was never
              called; the AI is an annotation layer, not a dependency.

WHY `score_total` NEVER MOVES A PLAY BETWEEN TIERS. §6 of the rules is
explicit that it is a within-tier tie-break only and otherwise
decision-irrelevant. `rank()` computes tier from `mapping.ladder_tier()` alone
and only ever uses `score_total` as a `sort()` key WITHIN an already-decided
tier bucket — it is never part of the tier decision itself, and the hedge
sleeve (§4) never reads it at all.
"""
from __future__ import annotations

import json
import logging
import re
import subprocess
import tempfile
from dataclasses import dataclass, field, replace
from datetime import date
from pathlib import Path

import pandas as pd

from .lib import analysis, mapping, prompt
from . import s03_risk as risk_mod
from .config import (JUDGMENT_MAX_ATTEMPTS, JUDGMENT_MODEL, JUDGMENT_TIMEOUT_S,
                     RECOMMENDATION_MAX_AGE_DAYS)

log = logging.getLogger(__name__)

# deployment-rules.md §0: "Budget: the analysis emits ~10 plays/day. Deploy 1-3."
DEPLOY_BUDGET = 3

# deployment-rules.md § Sizing, "Open-position cap". Operator ruling 2026-12-24:
# at most three open positions while the per-position stop is $1,000. It is
# arithmetic on `ruin_bound`'s 30% drawdown bound, not a tested result: 30% of a
# $13,000 account is $3,900, and three positions stopping out together at the
# $1,160 mean stop loss lose $3,480. The same arithmetic allows seven at a $500
# maximum loss. Revisit this number when the stop or the account size changes.
MAX_OPEN_POSITIONS = 3
POSITION_CAP_RULED = "2026-12-24"
# A broker pull older than this many calendar days before the card's as-of date
# is called out on the card. Four covers a Friday pull read on a Tuesday after a
# Monday holiday. The count is still applied; the card says it is unreliable.
POSITION_CAP_MAX_PULL_AGE_DAYS = 4

# deployment-rules.md §1.4: bear debit is a hedge, never a selection play. It
# stays emitted/visible and is eligible for the §4 hedge sleeve, but is NEVER a
# `rank()` deploy candidate no matter how thin the day's A/B supply — ladder_tier()
# itself has no opinion on "selection vs hedge" (it is tier-neutral, and the
# journal's reconciler and the research tier read the same one), so that split is
# this module's job, not mapping.py's.
_HEDGE_ONLY_STRUCTURES = ("bear_put_spread", "long_put")

# The caveat block PART C prints verbatim near the top of every card — see
# `render()`. Quoted from docs/deployment-rules.md's own top-of-file
# blockquote plus its §6 v3/v4 note, not paraphrased, so the two documents
# cannot silently drift apart.
_V3_V4_CAVEAT = (
    "> **Derived on v3 rows; v4 transfer is not yet validated.** The "
    "pre-registered composition bridge has not fired. Until it does, deploy "
    "under these rules unchanged and expect them to be re-confirmed, not "
    "re-derived. — `docs/deployment-rules.md`\n"
    ">\n"
    "> **v3 and v4 `score_total` are not comparable** (§6): v3 ran 0-100, v4 "
    "runs 0-50 (0-55 for VOLATILITY-intent plays). Every `score_total` on this "
    "card is a within-tier tie-break only and carries no other signal."
)


# --------------------------------------------------------------------------
# Records
# --------------------------------------------------------------------------
@dataclass
class Candidate:
    """One play that survived §1's vetoes — either a deploy candidate (Tier A/B,
    `role="deploy"`) or a §4 hedge-sleeve candidate (`role="hedge"`).

    Every field through `headroom_note` is set by `rank()` and is never
    touched again. Everything from `trigger_verdict` on down starts blank and
    is filled in ONLY by `judge()`'s annotation pass (see the guard note
    there) — `render()` treats a blank verdict as "judgment not run/not
    applicable", never as a "no".
    """

    ticker: str
    play: str
    structure: str
    market_regime: str
    tier: str                 # ladder_tier()'s own label: "A", "B", or "C"
    tier_partial: bool
    tier_reason: str
    score_total: float | None
    horizon: str
    trigger: str
    invalidation: str
    alternative_interpretation: str
    role: str                 # "deploy" | "hedge"
    reasons: list[str] = field(default_factory=list)
    duplicate_exposure: bool = False
    delta: float | None = None
    headroom_ok: bool | None = None
    headroom_note: str = ""
    deploy: bool = False      # top-DEPLOY_BUDGET flag, role="deploy" only
    cap_held: bool = False    # apply_position_cap() only: budgeted, then held back
    # apply_position_cap() only: the ticker is open in the book, or a kept pick
    # above takes it. Set on a held-back pick AND on a past-budget reserve, so
    # the card can say "do not substitute". On its own it never moves `deploy`.
    cap_same_ticker: bool = False

    # --- §5 exit-by projection (annotate_exit_by() only; display-only) ----
    # Set by neither rank() nor judge(): `cmd_recommend` stamps these after
    # ranking, from the as-of date it alone knows. A historical live_select
    # replay never calls it, so they stay None there — correct, since a
    # projection into the past is meaningless.
    exit_by_earliest: date | None = None
    exit_by_latest: date | None = None
    exit_by_note: str = ""

    # --- §2-sizing policy size class (annotate_size_class() only; display-only)
    size_class: str = ""

    # --- judgment annotations (judge() only; rank() never sets these) -----
    trigger_verdict: str | None = None
    trigger_note: str | None = None
    alt_verdict: str | None = None
    alt_note: str | None = None
    demoted: bool = False
    demote_reasons: list[str] = field(default_factory=list)
    hedge_pick: bool = False

    def to_prompt_dict(self) -> dict:
        """The subset of fields `judge()` shows the model — see `lib/prompt.py`."""
        return {
            "ticker": self.ticker, "tier": self.tier, "structure": self.structure,
            "play": self.play, "trigger": self.trigger,
            "invalidation": self.invalidation,
            "alternative_interpretation": self.alternative_interpretation,
            "delta": self.delta,
        }


@dataclass
class Rejected:
    """A play that did NOT survive §1-§4 as a deploy candidate: VETO (§1) or
    Tier C (capital-constrained). Kept visible in the card either way — a VETO
    is never hidden, and a thin day's Tier C plays are exactly what an operator
    would otherwise wonder about."""

    ticker: str
    play: str
    structure: str
    market_regime: str
    tier: str                 # "VETO" | "C"
    reason: str
    score_total: float | None = None


# --------------------------------------------------------------------------
# PART 0 — the time bound
# --------------------------------------------------------------------------
class StaleAnalysis(RuntimeError):
    """The chosen analysis session cannot support a deploy card: either too old
    to still be actionable, or — the unconditional case — dated AFTER the day
    the card is being built for."""


def check_freshness(session, as_of, *,
                    max_age_days: int = RECOMMENDATION_MAX_AGE_DAYS,
                    allow_stale: bool = False) -> tuple[int, str]:
    """`(staleness_days, note)` for a card. Raises `StaleAnalysis` if unusable.

    TWO REFUSALS, AND ONLY ONE OF THEM IS OVERRIDABLE. Keeping them apart is the
    whole point of this function:

      * `staleness > max_age_days` — the analysis is too cold to act on. A
        judgement call about actionability, so `allow_stale` may override it;
        an operator rebuilding a historical card, or coming back to a genuine
        11-day gap, has a real reason to look. The override is recorded on the
        card and on every persisted row, never silent.

      * `session > as_of` — the analysis did not EXIST yet. That is not
        staleness, it is lookahead, and there is no version of it that is a
        legitimate request. `allow_stale` does not reach it and must never be
        made to: a card ranked off plays published after the session it plans
        would look like foresight and be nothing of the kind.
    """
    days = analysis.staleness_days(session, as_of)
    if days is None:
        raise StaleAnalysis(
            f"Cannot date the analysis session ({session!r}) against as-of "
            f"({as_of!r}) — refusing to build a card whose age is unknown")

    if days < 0:
        raise StaleAnalysis(
            f"Analysis session {session} is AFTER the as-of date {as_of} "
            f"({-days} day(s) in the future). That is lookahead, not staleness: "
            "the card would rank plays that had not been published yet. "
            "--allow-stale does not override this.")

    if days > max_age_days:
        if not allow_stale:
            raise StaleAnalysis(
                f"Analysis session {session} is {days} days before the as-of "
                f"date {as_of}, past the {max_age_days}-day bound. Re-run the "
                "analysis pipeline, or pass --allow-stale to build the card "
                "anyway (it will be marked as stale).")
        return days, (f"**--allow-stale**: this card ranks analysis from {session}, "
                      f"{days} days before {as_of} and past the "
                      f"{max_age_days}-day bound. Treat it as a reconstruction, "
                      "not a read of today's tape.")

    return days, ""


# --------------------------------------------------------------------------
# PART A — the deterministic ranker
# --------------------------------------------------------------------------
def _optional_float(row, col: str) -> float | None:
    """Read an optional numeric column off an analysis row.

    Every analysis row today has none of the optional columns this looks for
    (`score_total` is the one exception, always present via
    `analysis._normalise`) — `delta` / `delta_notional` / `short_leg_delta` are
    not part of `config.ROW_COLUMNS`; deployment-rules.md §3 is explicit that
    delta and DTE are read at IBKR order entry, not off the analysis row. This
    helper exists so that IF a caller ever backfills one of those columns (or a
    test constructs a `ac_df` that has one), it is used; when the column is
    absent or blank, `None` comes back and nothing downstream pretends
    otherwise — see the "do not invent a delta" constraint in the module intro.
    """
    val = row.get(col) if hasattr(row, "get") else None
    if val is None:
        return None
    if isinstance(val, str) and not val.strip():
        return None
    try:
        f = float(val)
    except (TypeError, ValueError):
        return None
    return None if pd.isna(f) else f


def _extract_alt(play_text: str) -> str:
    """Pull the 'Alt: ...' alternative-interpretation line back out of the play
    cell. `core.py::analysis_to_rows` folds `alternative_interpretation` into
    the play text as its own line (there is no dedicated sheet column) and
    `scripts/backtest/classify.py::_primary_text` already strips it the other
    way — this is that operation's inverse."""
    m = re.search(r"\n\s*Alt:\s*(.*)", str(play_text or ""), re.DOTALL)
    return m.group(1).strip() if m else ""


def _score_sort_key(score: float | None) -> float:
    """Higher score_total sorts first WITHIN a tier; a missing score sorts
    last within its tier rather than being treated as a strong or weak score."""
    return float("inf") if score is None else -score


def _delta_sort_key(delta: float | None) -> float:
    """Larger |delta| sorts first; a missing delta sorts LAST — never assumed
    to be the closest-to-money pick just because it is unknown. Never a
    function of score_total (deployment-rules.md §4)."""
    return float("inf") if delta is None else -abs(delta)


def _ensure_caps(book: risk_mod.BookRisk, net_liq: float | None) -> risk_mod.BookRisk:
    """If `book` was built without caps, bind `config/account-sim.yml`'s caps to
    `net_liq` so headroom can still be checked. Leaves an already-capped book
    untouched — `book.caps` is the book builder's call, this only fills a gap."""
    if book.caps is not None or not net_liq:
        return book
    try:
        caps = risk_mod.load_caps(net_liq)
    except ValueError as exc:
        log.warning("Could not load caps for headroom check: %s", exc)
        return book
    return replace(book, caps=caps)


def _headroom(book: risk_mod.BookRisk, dn: float | None,
              ticker: str | None = None) -> tuple[bool | None, str]:
    """`(ok, note)` for one candidate's estimated delta-notional.

    `ok` is `None` — not False — whenever headroom cannot be evaluated at all
    (no delta-notional estimate, or no caps loaded), so a caller can never read
    "unknown" as "fits".

    `ticker` nets the candidate against that ticker's existing exposure, so this
    advisory line uses the same cap definition `risk.assess` flags breaches on.
    """
    if dn is None:
        return None, ("delta-notional not estimable from the analysis row — "
                      "verify cap headroom in IBKR at order entry (§3)")
    if book.caps is None:
        return None, "no caps loaded (net_liq unavailable) — cap headroom not checked"
    ok, binding = risk_mod.headroom_for(book, dn, ticker)
    if ok:
        return True, f"fits under caps (est. delta-notional ${dn:,.0f})"
    return False, f"would breach the {binding} cap (est. delta-notional ${dn:,.0f})"


def rank(ac_df: pd.DataFrame, date: str, book: risk_mod.BookRisk,
         net_liq: float | None) -> tuple[list[Candidate], list[Rejected]]:
    """Rank one date's analysis plays into deploy/hedge candidates + rejects.

    Returns `(candidates, rejected)`. `candidates` holds BOTH roles in one
    list — deploy-role entries first (Tier A before Tier B, `score_total`
    tie-break only, top `DEPLOY_BUDGET` flagged `deploy=True`), then
    hedge-role entries (§4 bear candidates, ordered by |delta| descending).
    Filter on `.role` to split them back apart; `render()` and `judge()` both
    do exactly that rather than assuming list order.
    """
    book = _ensure_caps(book, net_liq)
    open_tickers = {p.ticker for p in book.positions} | {p.ticker for p in book.unpriced}

    plays = analysis.plays_for_date(ac_df, date)
    market_regime = analysis.market_regime_by_date(ac_df).get(str(date), "")

    deploy_candidates: list[Candidate] = []
    hedge_candidates: list[Candidate] = []
    rejected: list[Rejected] = []

    for _, row in plays.iterrows():
        ticker = str(row.get("ticker", "")).strip().upper()
        play_text = row.get("play", "")
        structure = mapping.play_structure(play_text)
        dte_proxy = mapping.play_dte(play_text, row.get("horizon"))
        short_delta = _optional_float(row, "short_leg_delta")
        tier, partial, tier_reason = mapping.ladder_tier(
            structure, market_regime, dte_proxy, short_delta)
        score_total = _optional_float(row, "score_total")
        trigger = str(row.get("trigger", "")).strip()
        invalidation = str(row.get("invalidation", "")).strip()
        horizon = str(row.get("horizon", "")).strip()
        alt = _extract_alt(play_text)
        delta = _optional_float(row, "delta")
        dn_estimate = _optional_float(row, "delta_notional")

        reasons = [
            f"structure={structure}",
            # The LABEL only. The full market-regime cell is a paragraph of
            # justification and is identical on every play of the date, so
            # repeating it per candidate buries the reason chain it is part of.
            # The card prints it once, in the header. `ladder_tier()` above still
            # receives the untruncated string — this is display, not logic.
            f"market regime={_regime_label(market_regime)}",
            f"ladder_tier={tier} ({tier_reason})",
        ]

        # §1 vetoes (bear_call_spread intake veto, BEAR+H-VOL, credit in
        # RANGE+L-VOL) are absolute -- ladder_tier() already folds all three
        # in, including for a would-be hedge candidate: §1.2's "any play" and
        # §1's other two vetoes carry no hedge-sleeve carve-out in the rules
        # text (only §1.4 names one explicitly), so a VETO tier here means
        # excluded from BOTH the deploy set and the hedge sleeve.
        if tier == "VETO":
            rejected.append(Rejected(ticker, str(play_text), structure, market_regime,
                                     "VETO", tier_reason, score_total))
            continue

        if structure in _HEDGE_ONLY_STRUCTURES:
            # §1.4 card veto: never a selection play, however thin the day's
            # A/B supply -- but explicitly still eligible for the §4 sleeve,
            # since ladder_tier() cleared it (no §1-3 veto fired above).
            reasons.append(
                "§1.4 card veto: bear debit is hedge-only, never a selection play "
                f"(ladder_tier said {tier}, overridden here)")
            dup = ticker in open_tickers
            if dup:
                reasons.append(f"DUPLICATE EXPOSURE: {ticker} already open in book")
            headroom_ok, headroom_note = _headroom(book, dn_estimate, ticker)
            reasons.append(headroom_note)
            hedge_candidates.append(Candidate(
                ticker=ticker, play=str(play_text), structure=structure,
                market_regime=market_regime, tier=tier, tier_partial=partial,
                tier_reason=tier_reason, score_total=score_total, horizon=horizon,
                trigger=trigger, invalidation=invalidation,
                alternative_interpretation=alt, role="hedge", reasons=reasons,
                duplicate_exposure=dup, delta=delta,
                headroom_ok=headroom_ok, headroom_note=headroom_note))
            continue

        if tier == "C":
            rejected.append(Rejected(
                ticker, str(play_text), structure, market_regime, "C",
                f"capital-constrained: {tier_reason}", score_total))
            continue

        # Tier A or B survives as a deploy candidate.
        dup = ticker in open_tickers
        if dup:
            reasons.append(f"DUPLICATE EXPOSURE: {ticker} already open in book")
        headroom_ok, headroom_note = _headroom(book, dn_estimate, ticker)
        reasons.append(headroom_note)
        deploy_candidates.append(Candidate(
            ticker=ticker, play=str(play_text), structure=structure,
            market_regime=market_regime, tier=tier, tier_partial=partial,
            tier_reason=tier_reason, score_total=score_total, horizon=horizon,
            trigger=trigger, invalidation=invalidation,
            alternative_interpretation=alt, role="deploy", reasons=reasons,
            duplicate_exposure=dup, delta=delta,
            headroom_ok=headroom_ok, headroom_note=headroom_note))

    # Tier A before Tier B; score_total is a tie-break WITHIN a tier only —
    # never part of the sort's first key, so it can never move a play between
    # tiers (see the module docstring).
    deploy_candidates.sort(key=lambda c: (0 if c.tier == "A" else 1,
                                          _score_sort_key(c.score_total)))
    for i, c in enumerate(deploy_candidates):
        c.deploy = i < DEPLOY_BUDGET
        c.reasons.append(f"deploy set (top-{DEPLOY_BUDGET})" if c.deploy
                         else "reserve (budget exceeded)")

    # §4: ranked by |delta| descending, NEVER by score_total.
    hedge_candidates.sort(key=lambda c: _delta_sort_key(c.delta))

    return deploy_candidates + hedge_candidates, rejected


# --------------------------------------------------------------------------
# The open-position cap (deployment-rules.md § Sizing) — the one book check
# that changes the deploy set
# --------------------------------------------------------------------------
@dataclass(frozen=True)
class PositionCap:
    """What `apply_position_cap()` found, for `render()` and the persisted note.

    `open_tickers` is None when no broker pull was available. That is UNKNOWN:
    the cap was not applied, and the card must say so, never "clear".
    """

    limit: int
    open_tickers: tuple[str, ...] | None
    held_back: tuple[str, ...] = ()
    book_as_of: str = ""
    caveat: str = ""          # why the count may be wrong: an old or rebuilt pull
    # The subset of `held_back` held for its TICKER, not for want of a slot: the
    # ticker is open in the book, or a pick above it on this card takes it.
    held_same_ticker: tuple[str, ...] = ()
    # Past-budget reserves on a taken ticker. Never flagged `deploy`, so not
    # held back; marked so the operator does not substitute one in.
    reserve_same_ticker: tuple[str, ...] = ()

    @property
    def evaluated(self) -> bool:
        return self.open_tickers is not None

    @property
    def free(self) -> int | None:
        if self.open_tickers is None:
            return None
        return max(0, self.limit - len(self.open_tickers))

    def note(self) -> str:
        """One sentence for the persisted row's `notes`; blank unless it bound."""
        if not self.held_back:
            return ""
        same = (f" One position per ticker: {', '.join(self.held_same_ticker)}."
                if self.held_same_ticker else "")
        return (f"Open-position cap ({self.limit}): {len(self.open_tickers or ())} "
                f"ticker(s) open, held back {', '.join(self.held_back)}.{same}")


def apply_position_cap(candidates: list[Candidate], book, *, book_evaluable: bool,
                       book_as_of: str = "", caveat: str = "",
                       limit: int = MAX_OPEN_POSITIONS) -> PositionCap:
    """Hold back budgeted picks the open book has no slot for.

    The cap counts open TICKERS, not (ticker, expiry) groups. `book.py` splits a
    diagonal into two groups, and `s03_risk` already rules that the split is
    presentation and must not change a risk verdict. Unpriced positions count:
    a position with no delta is still open. Hedges count too; the ruling says
    open positions, not long ones. A position past its expiry (`dte < 0`) does
    not count: `book.open_positions` keeps it, but it holds no slot.

    ONE POSITION PER TICKER (operator ruling 2026-12-24). A pick on a ticker
    that is already open is held back whatever the free-slot count. So is a
    pick on a ticker that a pick above it on this card already takes. Without
    this, two trades on one ticker would hold one slot once both were filled,
    because the broker book has no trade identity to count them apart, and
    four stops could sit under a count of three. A pick held back this way
    takes no slot, so a lower budgeted pick can still use it. A past-budget
    reserve on a taken ticker is marked too (`cap_same_ticker`), because the
    card invites the operator to substitute a reserve for an untradeable pick.
    Tickers are matched with their separators removed (`_cap_ticker`): the
    broker writes a class share `BRK B` and the analysis writes `BRK.B`. The
    card cannot see a second trade the operator opens by hand, nor a hedge on
    an open ticker; the operator card says so.

    `book` should be the newest pull not after the card's AS-OF date, which
    `cmd_recommend` builds apart from the session-dated book `rank()` reads.
    `caveat` is passed through to the card when that pull is old or rebuilt.

    ONE-WAY. This only ever sets `deploy` from True to False, in rank order from
    the bottom of the budgeted set. It never flags a play `deploy`, never
    re-sorts and never drops a candidate: a held-back pick stays on the card,
    in the Reserve list, marked. The hedge sleeve is not touched.

    With no broker pull the count is unknown, so nothing is held back and the
    returned record says the cap was not evaluated.
    """
    if not book_evaluable or book is None:
        return PositionCap(limit, None, (), book_as_of, caveat)

    open_tickers = sorted({_cap_ticker(p.ticker)
                           for p in list(book.positions) + list(book.unpriced)
                           if p.dte is None or p.dte >= 0})
    free = max(0, limit - len(open_tickers))
    taken = set(open_tickers)       # grows as this card's own picks keep a slot
    held: list[str] = []
    held_same: list[str] = []
    kept = 0
    for c in candidates:
        if c.role != "deploy" or not c.deploy:
            continue
        ticker = _cap_ticker(c.ticker)
        if ticker in taken:
            why = ("held back by the open-position cap: one position per ticker, "
                   + (f"{c.ticker} is already open" if ticker in open_tickers
                      else f"a pick above already takes {c.ticker}"))
            c.cap_same_ticker = True
            held_same.append(c.ticker)
        elif kept < free:
            kept += 1
            taken.add(ticker)
            continue
        else:
            why = (f"held back by the open-position cap "
                   f"({len(open_tickers)} ticker(s) open, cap {limit})")
        c.deploy = False
        c.cap_held = True
        c.reasons = [r for r in c.reasons if not r.startswith("deploy set (")]
        c.reasons.append(why)
        held.append(c.ticker)

    # Reserves the budget already cut. Their `deploy` flag is False and stays
    # False; this only marks the ones the operator must not substitute in.
    reserve_same: list[str] = []
    for c in candidates:
        if c.role != "deploy" or c.deploy or c.cap_held:
            continue
        if _cap_ticker(c.ticker) in taken:
            c.cap_same_ticker = True
            c.reasons.append("not a substitute: one position per ticker, "
                             f"{c.ticker} is already taken")
            reserve_same.append(c.ticker)
    return PositionCap(limit, tuple(open_tickers), tuple(held), book_as_of, caveat,
                       tuple(held_same), tuple(reserve_same))


_CAP_TICKER_SEPARATORS = re.compile(r"[\s./\-_]+")


def _cap_ticker(ticker) -> str:
    """The key tickers are matched on: upper case, separators removed.

    The broker book and the analysis spell a class share differently (`BRK B`
    against `BRK.B`). A miss here lets a second stop through on an open ticker,
    so the match errs toward holding back.
    """
    return _CAP_TICKER_SEPARATORS.sub("", str(ticker or "").upper())


def _render_position_cap(cap: PositionCap | None) -> list[str]:
    if cap is None:
        return []
    head = (f"**Open-position cap ({cap.limit} while the stop is $1,000; operator "
            f"ruling {POSITION_CAP_RULED}, arithmetic not evidence):**")
    if not cap.evaluated:
        return [f"{head} NOT evaluated — no broker pull for this session. This is "
                f"UNKNOWN, not clear. Count the open tickers in IBKR. At {cap.limit} "
                "or more, deploy nothing new. Below that, deploy nothing on a "
                "ticker that is already open.", ""]
    n = len(cap.open_tickers)
    pull = f" in the broker pull of {cap.book_as_of}" if cap.book_as_of else ""
    out = [f"{head} {n} ticker(s) open{pull} — {cap.free} slot(s) free. One "
           "position per ticker. Check the count in IBKR before acting; a hedge "
           "you open takes a slot too."]
    if cap.caveat:
        out.append(f"> ⚠ **The count may be wrong.** {cap.caveat}")
    if cap.held_back:
        for_slot = len(cap.held_back) > len(cap.held_same_ticker)
        out.append(f"> Held back today: {', '.join(cap.held_back)}. They are listed "
                   "under Reserve."
                   + (f" A slot is free only while fewer than {cap.limit} tickers "
                      "are open." if for_slot else ""))
    taken = list(dict.fromkeys(cap.held_same_ticker + cap.reserve_same_ticker))
    if taken:
        out.append(f"> Ticker already taken: {', '.join(taken)}. Each has an open "
                   "position, or a pick above it on this card. A free slot does "
                   "not release them, and none is a substitute.")
    out.append("")
    return out


# --------------------------------------------------------------------------
# PART B — the ONE judgment call
# --------------------------------------------------------------------------
def _default_invoke(prompt_text: str) -> str:
    """One `claude -p` call, mirroring `_invoke_claude()` in
    `scripts/analysis_pipeline/core.py`. Run from a throwaway cwd so no
    project CLAUDE.md/skill loads into the judgment session. Only used when
    `judge()` is called with no `invoke` override (i.e. never in tests)."""
    with tempfile.TemporaryDirectory() as cwd:
        proc = subprocess.run(
            ["claude", "-p", "--output-format", "json", "--model", JUDGMENT_MODEL],
            input=prompt_text, capture_output=True, text=True, cwd=cwd,
            timeout=JUDGMENT_TIMEOUT_S, check=False,
        )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr[:500]}")
    parsed = json.loads(proc.stdout)
    if isinstance(parsed, list):
        results = [e for e in parsed if isinstance(e, dict) and e.get("type") == "result"]
        wrapper = results[-1] if results else {}
    else:
        wrapper = parsed
    if wrapper.get("is_error"):
        raise RuntimeError(f"claude reported error: {wrapper.get('result')}")
    return wrapper.get("result", "")


def judge(candidates: list[Candidate], context: str, invoke=None) -> dict:
    """The ONE judgment call. Sees ONLY `rank()`'s survivors, asked exactly
    three questions (see `lib/prompt.py`): has each candidate's trigger fired, is
    its alternative interpretation now more likely, and (hedge sleeve only)
    which to take on a genuine tie.

    `invoke`, when given, is `Callable[[str], str]` — takes the assembled
    prompt, returns the model's raw text — so tests never spawn a process.
    Defaults to a real `claude -p` call.

    STRUCTURAL GUARDS (both tested in `tests/test_journal_recommend.py`):

    1. A ticker in the parsed response that is not one of `candidates`'
       tickers is dropped and a warning is recorded — this covers both an
       outright fabricated ticker AND a real ticker the model tries to
       resurrect from outside the survivor set (a vetoed play was never put
       in `candidates` to begin with, so it can never match here either).
    2. The response is applied as ANNOTATIONS onto the existing `candidates`
       list, in place, by ticker lookup — this function never sorts, filters,
       or rebuilds that list, and never sets `.tier` or `.deploy`. A verdict
       can only set `.trigger_verdict` / `.alt_verdict` / `.demoted` /
       `.demote_reasons` / `.hedge_pick`, so the worst it can do is flag a
       survivor for a human to reconsider — it cannot move anything, and it
       cannot promote a play `rank()` did not already clear.
    """
    deploy = [c for c in candidates if c.role == "deploy"]
    hedge = [c for c in candidates if c.role == "hedge"]
    survivor_tickers = {c.ticker for c in deploy} | {c.ticker for c in hedge}

    result: dict = {
        "ran": False, "warnings": [], "dropped_tickers": [],
        "raw": None, "hedge_pick": None, "hedge_pick_note": "",
        "invalid_verdicts": [],
    }

    if not survivor_tickers:
        result["warnings"].append("no surviving candidates to judge")
        return result

    prompt_text = prompt.build_prompt(
        [c.to_prompt_dict() for c in deploy],
        [c.to_prompt_dict() for c in hedge],
        context)

    invoke_fn = invoke or _default_invoke
    parsed = None
    last_err: Exception | None = None
    for attempt in range(1, JUDGMENT_MAX_ATTEMPTS + 1):
        try:
            text = invoke_fn(prompt_text)
            parsed = prompt.parse_response(text)
            break
        except Exception as exc:  # noqa: BLE001 - retry loop, reported at the end
            last_err = exc
            log.warning("judgment attempt %d/%d failed: %s",
                        attempt, JUDGMENT_MAX_ATTEMPTS, exc)
    if parsed is None:
        result["warnings"].append(
            f"judgment call failed after {JUDGMENT_MAX_ATTEMPTS} attempt(s): {last_err}")
        return result

    result["ran"] = True
    result["raw"] = parsed

    # -- GUARD 1: drop any ticker that is not a Part-A survivor -------------
    def _filter(verdicts) -> dict:
        kept = {}
        for v in verdicts:
            if not isinstance(v, dict):
                continue
            t = str(v.get("ticker", "")).strip().upper()
            if t in survivor_tickers:
                v, why = prompt.validate_verdict(v)
                if v is None:
                    # Off-enum verdict: no annotation for this ticker, and the
                    # card is untouched. Never coerced into a guess.
                    result["invalid_verdicts"].append(t)
                    result["warnings"].append(
                        f"model verdict for {t!r} invalid ({why}) -- ignored")
                    continue
            if t not in survivor_tickers:
                result["dropped_tickers"].append(t)
                result["warnings"].append(
                    f"model returned ticker {t!r}, which is not a Part-A survivor "
                    "-- dropped, never trusted")
                continue
            kept[t] = v
        return kept

    verdicts_by_ticker = _filter(parsed.get("candidates", []))
    verdicts_by_ticker.update(_filter(parsed.get("hedge", [])))

    # -- GUARD 2: annotate the EXISTING candidates list in place ------------
    for c in candidates:
        v = verdicts_by_ticker.get(c.ticker)
        if v is None:
            continue
        c.trigger_verdict = v.get("trigger_fired")
        c.trigger_note = v.get("trigger_note")
        c.alt_verdict = v.get("alt_more_likely")
        c.alt_note = v.get("alt_note")
        demote_reasons = []
        if c.trigger_verdict == "no":
            demote_reasons.append("trigger has not fired")
        if c.alt_verdict == "yes":
            demote_reasons.append("alternative interpretation now more likely than the thesis")
        if demote_reasons:
            c.demoted = True
            c.demote_reasons = demote_reasons

    hedge_pick = parsed.get("hedge_pick")
    if hedge_pick:
        hedge_pick = str(hedge_pick).strip().upper()
        hedge_tickers = {c.ticker for c in hedge}
        if hedge_pick in hedge_tickers:
            for c in hedge:
                c.hedge_pick = c.ticker == hedge_pick
            result["hedge_pick"] = hedge_pick
            result["hedge_pick_note"] = parsed.get("hedge_pick_note", "") or ""
        else:
            result["warnings"].append(
                f"model picked hedge ticker {hedge_pick!r}, which is not a hedge-sleeve "
                "survivor -- ignored")

    if result["invalid_verdicts"] and not verdicts_by_ticker and not result["hedge_pick"]:
        # Every verdict the model gave was unusable and no hedge pick landed:
        # nothing was applied, so report the pass as failed (existing
        # judge_status vocabulary).
        result["ran"] = False

    return result


# --------------------------------------------------------------------------
# PART C — the markdown deploy card
# --------------------------------------------------------------------------
def _fmt_score(score: float | None) -> str:
    return "—" if score is None else f"{score:g}"


def _fmt_bool(b: bool | None, yes: str = "yes", no: str = "no", unknown: str = "unknown") -> str:
    if b is None:
        return unknown
    return yes if b else no


def _regime_label(regime: str | None) -> str:
    """The regime LABEL — 'BULL + L-VOL + RISK-ON' — without its justification.

    The analysis writes the label, an em-dash, then a paragraph explaining it.
    Only the label is decision-relevant (it is what `ladder_tier()` matches on),
    and it is the same on every play of the date.
    """
    if not regime:
        return "(none)"
    label = str(regime).split("—", maxsplit=1)[0].split(" - ", maxsplit=1)[0].strip()
    return label or str(regime)[:60].strip()


def _play_headline(play: str | None, limit: int = 160) -> str:
    """One-line summary of a play cell, minus the `Alt:` block.

    The cell is multi-line and ends with the alternative interpretation, which
    the card already prints under its own heading. Printing the raw cell repeats
    it verbatim and pushes the trigger — the thing you actually check at the
    open — below the fold.
    """
    if not play:
        return "(none given)"
    kept = []
    for line in str(play).splitlines():
        if line.strip().lower().startswith("alt:"):
            break
        if line.strip():
            kept.append(line.strip())
    text = " ".join(kept) or str(play).strip()
    return text if len(text) <= limit else text[: limit - 1] + "…"


def _wrap_note(text: str | None, limit: int = 240) -> str:
    if not text:
        return "(none given)"
    t = " ".join(str(text).split())
    return t if len(t) <= limit else t[: limit - 1] + "…"


def _render_reasons(c: Candidate) -> str:
    return "; ".join(c.reasons)


def _render_judgment_line(c: Candidate) -> str:
    if c.trigger_verdict is None and c.alt_verdict is None:
        return "  judgment: not run / no verdict returned"
    parts = [
        f"trigger fired: {c.trigger_verdict or 'unknown'}"
        + (f" ({c.trigger_note})" if c.trigger_note else ""),
        f"alt more likely: {c.alt_verdict or 'unknown'}"
        + (f" ({c.alt_note})" if c.alt_note else ""),
    ]
    line = "  judgment: " + " | ".join(parts)
    if c.demoted:
        line += "\n  ⚠ DEMOTED (annotation only, ordering unchanged): " + "; ".join(
            c.demote_reasons)
    return line


def _book_concentration(book, deploy: list[Candidate],
                        book_evaluable: bool) -> list[str]:
    """The card's read of the BOOK it is adding to, not of the plays.

    Every other line on this card judges ONE play. This one judges the pile:
    how many positions are already open, how many point the same way, and how
    many of today's picks land on a ticker that is already on. The deploy
    budget caps the FLOW (new positions per day). Until 2026-12-24 nothing capped
    the STOCK, and the live record went from 3 open legs to 19 in three months
    without a single rule firing. `apply_position_cap()` now caps it; this
    census stays advisory and is printed whether or not the cap ran.

    ADVISORY, and deliberately so: no concurrency or clustering rule has been
    backtested (`research/pre-registrations/f4_deployment/concurrency_correlation.md` is the
    open pre-registration). This prints the census the operator would otherwise
    have to assemble by hand; it filters nothing and must not be described as
    a gate until that study returns.
    """
    if not book_evaluable or book is None:
        return ["**Book concentration:** not evaluated — no broker pull for this "
                "session. This is UNKNOWN, not clear."]

    open_pos = list(book.positions) + list(book.unpriced)
    if not open_pos:
        return ["**Book concentration:** no open positions."]

    tickers = {p.ticker for p in open_pos}
    longs = sum(1 for p in open_pos if p.delta_notional is not None
                and p.delta_notional > 0)
    shorts = sum(1 for p in open_pos if p.delta_notional is not None
                 and p.delta_notional < 0)
    unknown = sum(1 for p in open_pos if p.delta_notional is None)
    overlap = sorted({c.ticker for c in deploy if c.deploy} & tickers)

    out = [f"**Book concentration:** {len(open_pos)} open position(s) across "
           f"{len(tickers)} ticker(s) — {longs} long-delta, {shorts} short-delta"
           + (f", {unknown} unpriced (direction unknown)" if unknown else "") + "."]
    # Symmetric on purpose. An all-SHORT book is the same failure as an
    # all-LONG one — N positions that rise and fall together — and the v4
    # book being long-only by construction (`NEGATIVE 0`, `net-SHORT sessions
    # 0`) is a fact about the ladder today, not a reason to only ever warn in
    # one direction. A hedge sleeve or a future bear rule flips the sign.
    same_dir = longs if shorts == 0 else shorts if longs == 0 else 0
    if same_dir > 1:
        way = "long" if shorts == 0 else "short"
        out.append(f"> Every priced position points the same way. {same_dir} "
                   f"{way} positions in one direction is closer to one position "
                   f"sized {same_dir}x than to {same_dir} independent bets.")
    if overlap:
        out.append(f"> Today's deploy set adds to {', '.join(overlap)}, already "
                   "open. Check this is intended concentration, not an accident "
                   "of the same ticker re-qualifying.")
    return out


def annotate_exit_by(candidates: list[Candidate], *, entry_date: date) -> None:
    """Stamp the §5 projected time-exit deadline onto each candidate.

    DISPLAY-ONLY, like every exit_rules figure: it re-sorts nothing, filters
    nothing, and a blank projection blocks nothing. `entry_date` is the session
    the fill would happen in (deployment-rules.md §0: the next trading day) —
    only `cmd_recommend` knows the as-of date, so only it calls this; rank()'s
    and render()'s signatures stay frozen for live_select's sake.

    The exact expiry is unknowable at card time (the analysis emits a DTE
    RANGE and the strike/expiry are chosen at order entry), so the projection
    is a range too — collapsing it to a midpoint date would print fabricated
    precision.
    """
    from .lib import exit_rules

    tef = exit_rules.time_exit_fraction()
    for c in candidates:
        side = exit_rules.is_debit(c.structure)
        if side is False:
            c.exit_by_note = "none — credits ride toward expiry (§5)"
            continue
        if side is None:
            c.exit_by_note = "not projected — structure side unknown"
            continue
        if tef is None:
            c.exit_by_note = ("not projected — the §5 time exit is disabled "
                              "in config/backtest.yml")
            continue
        rng = mapping.play_dte_range(c.play, c.horizon)
        proj = (exit_rules.projected_exit_by(entry_date, rng[0], rng[1], tef)
                if rng else None)
        if proj is None:
            c.exit_by_note = "not projected — the play text carries no DTE"
            continue
        c.exit_by_earliest, c.exit_by_latest = proj
        entered = f"entered {entry_date.isoformat()}"
        if proj[0] == proj[1]:
            c.exit_by_note = (f"{proj[0].isoformat()} "
                              f"(~{rng[0]:.0f} DTE, {entered})")
        else:
            c.exit_by_note = (f"{proj[0].isoformat()} … {proj[1].isoformat()} "
                              f"({rng[0]:.0f}–{rng[1]:.0f} DTE, {entered})")


# --------------------------------------------------------------------------
# Sizing policy annotation (deployment-rules.md §2-sizing) — display-only
# --------------------------------------------------------------------------
DIP = "DIP"
NOT_DIP = "NOT_DIP"
NO_DATA = "NO_DATA"
MECH_REGIME_CSV = (Path(__file__).resolve().parents[2]
                   / "backtests/mech_regime/spy_vix_daily_full.csv")
SIZE_FULL = "heavier, staged (scale in over dip sessions; never full size at once)"
SIZE_SMALL = "small ($500 max risk; skip if one contract exceeds it)"
SIZE_UNKNOWN = "unknown (dip status NO_DATA)"


def dip_status(session: str, csv_path: Path | str = MECH_REGIME_CSV) -> str:
    """`DIP` / `NOT_DIP` / `NO_DATA` for the signal date `session`.

    DIP = SPY closed strictly below its 50-day SMA on `session`
    (`MechLabeler.below_sma`). Never guesses: a missing table, a table that
    ends before `session` (`covers()`), or a date with no SMA runway is
    NO_DATA. `session` is already bounded by the as-of date in
    `check_freshness`, so no later close can reach this.
    """
    from lib.mech_regime import MechLabeler
    p = Path(csv_path)
    if not p.exists():
        return NO_DATA
    try:
        lab = MechLabeler.from_csv(p)
        if not lab.covers(session):
            return NO_DATA
        below, _ = lab.below_sma(session)
    except Exception:  # noqa: BLE001 - an unreadable table is NO_DATA, not a crash
        return NO_DATA
    if below is None:
        return NO_DATA
    return DIP if below else NOT_DIP


def annotate_size_class(candidates: list[Candidate], status: str) -> None:
    """Stamp the §2-sizing size class on each deploy candidate.

    DISPLAY-ONLY: re-sorts nothing, drops nothing, changes no tier. Tier A on a
    DIP date is heavier, staged; every other deploy is small; NO_DATA claims nothing.
    Hedge-sleeve candidates keep their own §4 size and are left blank.
    """
    for c in candidates:
        if c.role != "deploy":
            continue
        if status == NO_DATA:
            c.size_class = SIZE_UNKNOWN
        elif status == DIP and c.tier == "A":
            c.size_class = SIZE_FULL
        else:
            c.size_class = SIZE_SMALL


def _render_size_policy(status: str) -> list[str]:
    if not status:
        return []
    shown = {DIP: "**DIP DATE** (SPY closed below its 50-day SMA)",
             NOT_DIP: "not a dip date (SPY at/above its 50-day SMA)",
             NO_DATA: "**NO_DATA** (mech table missing, ends before the session, "
                      "or no SMA runway) — no size class claimed"}[status]
    return [f"**Sizing (§2-sizing, operator policy — in-sample, forward grade pending):** {shown}.",
            "Tier A on a dip date: heavier, staged in over several sessions (the dip can keep "
            "dipping), never full size at once. Every other deploy: small ($500 max "
            "risk; skip a play whose one contract exceeds it). Annotation only.",
            ""]


def _render_deploy_candidate(i: int, c: Candidate) -> str:
    tag = "[DEPLOY]" if c.deploy else "[RESERVE]"
    lines = [
        f"{i}. {tag} **{c.ticker}** — {c.structure} — Tier {c.tier}"
        + (" (partial: tier gate unverified)" if c.tier_partial else ""),
        f"  play: {_play_headline(c.play)}",
        f"  trigger: {_wrap_note(c.trigger)}",
        f"  invalidation: {_wrap_note(c.invalidation)}",
        f"  alternative interpretation: {_wrap_note(c.alternative_interpretation)}",
        f"  score_total: {_fmt_score(c.score_total)} (tie-break only, §6 — never a promotion signal)",
        f"  exit by: {c.exit_by_note or '—'}",
        *([f"  size class: {c.size_class}"] if c.size_class else []),
        f"  duplicate exposure: {_fmt_bool(c.duplicate_exposure)}",
        f"  cap headroom: {_fmt_bool(c.headroom_ok)} — {c.headroom_note}",
        f"  reasons: {_render_reasons(c)}",
        _render_judgment_line(c),
    ]
    return "\n".join(lines)


def _render_reserve_candidate(i: int, c: Candidate) -> str:
    """One line per reserve. Deliberately terse.

    A reserve is a REPLACEMENT for a budgeted pick that turns out to be
    untradeable, never an addition to the three. Rendering it with the same
    detail block as a deploy pick made eight fully-specified plays look like
    eight approved ones, which is how a 1-3/day budget became 19 open legs.
    """
    return (f"{i}. **{c.ticker}** — {c.structure} — Tier {c.tier} "
            f"[score_total: {_fmt_score(c.score_total)}]"
            + ("  ⚠ duplicate exposure" if c.duplicate_exposure else "")
            + ("  ⚠ HELD BACK by the open-position cap" if c.cap_held else "")
            + (" (ticker already taken)" if c.cap_held and c.cap_same_ticker else "")
            + ("  ⚠ ticker already taken — do not substitute"
               if c.cap_same_ticker and not c.cap_held else ""))


def _render_hedge_candidate(i: int, c: Candidate) -> str:
    pick = " ← MODEL PICK (tie-break only)" if c.hedge_pick else ""
    delta_str = "—" if c.delta is None else f"{abs(c.delta):.3f}"
    lines = [
        f"{i}. **{c.ticker}** — {c.structure} — |delta| {delta_str}{pick}",
        f"  play: {_play_headline(c.play)}",
        f"  trigger: {_wrap_note(c.trigger)}",
        f"  alternative interpretation: {_wrap_note(c.alternative_interpretation)}",
        f"  exit by: {c.exit_by_note or '—'}",
        f"  duplicate exposure: {_fmt_bool(c.duplicate_exposure)}",
        f"  cap headroom: {_fmt_bool(c.headroom_ok)} — {c.headroom_note}",
        "  size: ≤ ½ a normal position (§4) — insurance, not a trade",
        _render_judgment_line(c),
    ]
    return "\n".join(lines)


def _render_rejected(r: Rejected) -> str:
    return (f"- **{r.ticker}** ({r.tier}) — {r.structure} — {r.reason} "
            f"[score_total: {_fmt_score(r.score_total)}]")


def render(candidates: list[Candidate], rejected: list[Rejected], judgment: dict | None,
           *, date: str, source: str = "", net_liq: float | None = None,
           as_of: str = "", staleness_days: int | None = None,
           stale_note: str = "", book_evaluable: bool = True,
           book_note: str = "", book=None, dip: str = "",
           cap: PositionCap | None = None) -> str:
    """Render the full markdown deploy card.

    Stands on its own with `judgment=None` (the `--no-llm` path) — the
    judgment section is present and clearly says "not run" rather than being
    omitted, so the deterministic card is always complete on its own.

    Every provenance argument is keyword-only WITH A DEFAULT that reproduces the
    pre-existing card byte-for-byte. `scripts/backtest_study/lib/live_select.py`
    imports this module directly (the one sanctioned research->production
    import), so a required parameter here would break the research tier.

    `book` is the open BookRisk the card is adding to, used ONLY by
    `_book_concentration` for its advisory census. Omitting it degrades that
    one block to "not evaluated" — the block is still PRESENT, saying it could
    not be checked, because a silently absent exposure read is exactly the
    thing the empty-book warning above exists to prevent. Nothing else on the
    card moves.

    `cap` is what `apply_position_cap()` returned. None (the default, and what
    `live_select` passes) prints nothing about the cap and leaves the card as it
    was before the cap existed.
    """
    deploy = [c for c in candidates if c.role == "deploy"]
    hedge = [c for c in candidates if c.role == "hedge"]
    veto = [r for r in rejected if r.tier == "VETO"]
    tier_c = [r for r in rejected if r.tier == "C"]

    lines: list[str] = []
    lines.append(f"# Deploy card — {date}")
    lines.append("")
    lines.append(_V3_V4_CAVEAT)
    lines.append("")

    # --- provenance: WHEN this card stands, and what it could not see -----
    if as_of:
        age = ("age unknown" if staleness_days is None else
               "same day" if staleness_days == 0 else
               f"{staleness_days} day{'s' if staleness_days != 1 else ''} old")
        lines.append(f"_Session {date} · as of {as_of} · analysis {age}._")
        lines.append("")
    if stale_note:
        lines.append(f"> {stale_note}")
        lines.append("")
    if not book_evaluable:
        # The empty-book case. `rank()` computes duplicate exposure from the
        # open book, so with no book it stamps False on everything -- which
        # reads as "checked, and clear". Say plainly that it was not checked;
        # an unevaluated cap must never be mistaken for a satisfied one.
        lines.append("> **Cap headroom and duplicate exposure were NOT evaluated.** "
                     + (book_note or "No broker pull dated on or before this session "
                                     "was available.")
                     + " Every \"duplicate exposure: no\" below means UNKNOWN, not "
                       "clear, and every \"cap headroom\" line means unchecked. "
                       "Verify both in IBKR at order entry (§3).")
        lines.append("")

    if source:
        lines.append(f"_Analysis source: {source}. Net liq: "
                     f"{'—' if net_liq is None else f'${net_liq:,.0f}'}._")
        lines.append("")

    # The market regime is a market-level read: identical on every play of the
    # date, and the input to §2 tiering. It belongs here once, not on each row.
    regimes = {c.market_regime for c in candidates if c.market_regime}
    regimes |= {r.market_regime for r in rejected if r.market_regime}
    if len(regimes) == 1:
        full = next(iter(regimes))
        lines.append(f"**Model regime (§2 tiering input):** `{_regime_label(full)}`")
        lines.append("")
        lines.append(f"<details><summary>full regime read</summary>\n\n{full}\n\n</details>")
        lines.append("")
    elif len(regimes) > 1:
        # Should not happen for a single date — the MARKET row is one per date.
        # If it does, say so rather than silently picking one.
        lines.append(f"**Model regime:** ⚠ {len(regimes)} different regime reads found for "
                     "this date; the ladder was applied per-row. Check the analysis book.")
        lines.append("")

    lines.extend(_render_size_policy(dip))
    lines.extend(_book_concentration(book, deploy, book_evaluable))
    lines.append("")
    lines.extend(_render_position_cap(cap))

    # The budget is a CUT, not a label. `rank()` still returns every survivor
    # (nothing is dropped from the record), but the card renders the budgeted
    # picks and the reserves as two different kinds of thing, because they are:
    # three plays to deploy, and a substitution list. Rendering all of them
    # identically is what let a 1-3/day rule coexist with a book that grew to
    # 19 open legs.
    budgeted = [c for c in deploy if c.deploy]
    reserve = [c for c in deploy if not c.deploy]

    lines.append(f"## Deploy set — {len(budgeted)} of {DEPLOY_BUDGET} (§0 budget: "
                 "1-3/day, Tier A before Tier B)")
    lines.append("")
    held = [c for c in deploy if c.cap_held]
    no_slot = bool(held) and cap is not None and not cap.free
    if not budgeted and held:
        lines.append(("_The open-position cap leaves no free slot. " if no_slot else
                      "_The open-position cap allows one position per ticker. ")
                     + f"{len(held)} candidate(s) cleared §1-§3 and are held back "
                     "below._")
        lines.append("")
    elif not budgeted:
        lines.append("_No Tier A/B candidates survived §1 today._")
    else:
        for i, c in enumerate(budgeted, 1):
            lines.append(_render_deploy_candidate(i, c))
            lines.append("")

    if reserve:
        lines.append(f"### Reserve — {len(reserve)} NOT for deployment")
        lines.append("")
        lines.append("These cleared §1-§3 but sit past the §0 budget"
                     + (" or the open-position cap" if held else "")
                     + ". A reserve "
                     "REPLACES a budgeted pick that turns out to be untradeable; "
                     "it is never a fourth position. Taking one as an addition "
                     "puts the day over budget.")
        if held:
            lines.append("")
            lines.append(f"{len(held)} of these are HELD BACK by the open-position "
                         "cap, not by the budget. Take one only while fewer than "
                         f"{cap.limit} tickers are open."
                         + (" With no free slot, take no reserve at all."
                            if no_slot else ""))
        if cap is not None and cap.evaluated:
            lines.append("")
            lines.append("One position per ticker: never take a reserve on a "
                         "ticker that is already open, or that a pick above it "
                         "takes.")
        lines.append("")
        for i, c in enumerate(reserve, 1):
            lines.append(_render_reserve_candidate(i, c))
        lines.append("")

    lines.append("## Hedge sleeve (§4, optional — ranked by |delta| desc, never score_total)")
    lines.append("")
    if not hedge:
        lines.append("_No bear candidates cleared §1 today._")
    else:
        for i, c in enumerate(hedge, 1):
            lines.append(_render_hedge_candidate(i, c))
            lines.append("")

    lines.append("## Rejected — visible, not deployed")
    lines.append("")
    lines.append(f"### VETO (§1) — {len(veto)}")
    if not veto:
        lines.append("_None._")
    else:
        lines.extend(_render_rejected(r) for r in veto)
    lines.append("")
    lines.append(f"### Tier C — capital-constrained — {len(tier_c)}")
    if not tier_c:
        lines.append("_None._")
    else:
        lines.extend(_render_rejected(r) for r in tier_c)
    lines.append("")

    lines.append("## Judgment call")
    lines.append("")
    if judgment is None:
        lines.append("**Not run** (`--no-llm`). This card is the complete deterministic "
                     "ranking — the judgment pass is an annotation layer only, never a "
                     "dependency of the card above.")
    elif not judgment.get("ran"):
        warn_text = "; ".join(judgment.get("warnings", [])) or "no warnings recorded"
        lines.append(f"**Attempted, did not complete.** {warn_text}")
    else:
        lines.append("Ran. Annotations are already applied to the candidates above; "
                     "summary below.")
        if judgment.get("dropped_tickers"):
            lines.append("")
            lines.append("Dropped (not a Part-A survivor, never trusted): "
                         + ", ".join(judgment["dropped_tickers"]))
        if judgment.get("hedge_pick"):
            lines.append("")
            lines.append(f"Hedge-sleeve pick: **{judgment['hedge_pick']}** "
                         f"({judgment.get('hedge_pick_note', '')})")
        other_warnings = [w for w in judgment.get("warnings", [])
                          if "not a Part-A survivor" not in w]
        if other_warnings:
            lines.append("")
            lines.append("Warnings: " + "; ".join(other_warnings))

    return "\n".join(lines) + "\n"
