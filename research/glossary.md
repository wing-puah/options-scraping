# Backtest tuning glossary

Every metric and term the study reports in `backtests/study_output/` print,
defined against the code that computes them — not textbook-generic.

## 1. How to read this

Audience: the project owner reading a study report who doesn't recall what
`CI-lo` or `exit_basis=BEAR_HE` means. Each entry is a bold term, one plain
sentence, then (where it isn't obvious) one sentence on *why* it's measured
that way, naming the defining file (`protocol.py`, `harness.py`, `book.py`,
`account_sim.py`, or a named study module) — no line numbers, they rot.

This file is also inlined into the automated "digest" LLM call as its source
of truth for definitions — extend it rather than let the digest invent one.
Scope: terms, not conclusions. What a study found lives in `current.md`;
what's shipped lives in `deployment-rules.md`.

## 2. Core P&L metrics

### R
realized P&L %: what actually happened under whatever exit rule
governed the trade (`realized_pnl_pct` on the stored row, or the `pnl_pct`
a `harness.replay()` call returns when a study re-simulates under a
different rule). The FROZEN-EXIT-RULE outcome.

### E
P&L % at the path cap (`pnl_at_cap_pct`): what the position would
show held to the end of its priced path with no exit rule at all. The
HELD-TO-CAP baseline. **R vs E is the crucial distinction** in every
report: R asks "did the exit rule make money," E asks "was there money in
the move regardless of when we got out." A report that only shows E can't
speak to exit quality; one that only shows R can't tell you whether a bad
exit is throwing away a good signal. Both assembled per row in
`book.py`'s `_build_record`.

### meanR
arithmetic mean of R across a set of rows; the number most
tables lead with.

### R_dol / E_dol
R or E in dollars at the position's actual size
(`R × abs(entry_option_price) × 100 × contracts`, `Trade.dollars()` in
`harness.py`). Summed across a book, this is what the strategy actually
made or lost.

<a id="pf"></a>
### PF (profit factor)
Gross dollars won divided by gross dollars lost across a set of rows. Above 1.0 the set made money; 2.0 means winners paid for losers twice over. Quoted in `docs/deployment-rules.md` §7 reference tables beside meanR, because a high meanR carried by one large winner shows up as a PF close to 1.0.

<a id="win-rate"></a>
### win%
share of rows with R > 0. Blunt alone (90% win rate can still
lose money to a few large losers) — read next to meanR, not instead of it.

### n vs dates
`n` = row count (one per play); `dates` = distinct
`signal_date`s those rows span. They diverge whenever several plays fire
the same day, which is usual — and is why almost nothing here resamples
on `n`. See §3.

<a id="net-r"></a>
### net R
R after trading costs: gross R less commission and slippage, charged per leg
at entry and at exit, divided by the position's entry cost basis so it stays
in R units. Since the 2026-09-24 re-price the stored R in the v4 results tabs
is already net of $0.65 per contract with no slippage (`cost_basis =
commission_only`). The frozen v3 tabs carry no cost and stay gross. The
cost study rebuilds gross R from `cost_total` and charges each cost point on
that, as
[`pre-registrations/f2_management/cost_sensitivity.md`](pre-registrations/f2_management/cost_sensitivity.md)
says.

<a id="cost-point"></a>
### cost point
one (commission per contract, slippage as a fraction of the
quoted spread) pair. The registered point is $0.65 per contract per leg per
side with no slippage, because the operator fills spreads at the mid. A sweep
of other points is a sensitivity, never a verdict. The **breakeven contour** is the smallest cost point at which
a tier's net-R confidence interval no longer excludes zero — the answer to "at
what cost does the edge vanish".

## 3. Uncertainty & robustness

<a id="ci"></a>
### CI95 (date-clustered bootstrap)
95% CI for a mean (usually meanR or
meanE), from `protocol.boot_ci_by_date`: resample *dates* with
replacement (a date's rows always travel together), recompute the mean,
repeat 10,000×, take the 2.5th/97.5th percentiles. **Why dates, not
rows:** rows inside one `signal_date` share the same day's tape — not
independent draws — so bootstrapping rows individually overstates
sample size and narrows the CI artificially. `CI-lo`/`CI-hi` are its
ends; "CI excludes zero" is the usual bar for calling an effect real.

### Paired CI
`protocol.boot_ci_paired_by_date`: the same date-clustered
resample on the *difference* of two means on the SAME rows (e.g. a model
vs the deployed ladder). Paired because comparing two book means
independently would mostly measure which days each traded, not which is
better.

<a id="confidence-sequence"></a>
### Confidence sequence
An interval around a running mean that covers the true mean at every
observation count at once, with the stated probability. It can be read after
every new date, as often as the suite runs, with no correction for how often
it was read. A fixed-sample CI read the same way excludes a true mean far more
often than its stated rate.

`lib/confidence_sequence.py` implements the asymptotic version of
Waudby-Smith, Arbour, Sinha, Kennedy and Ramdas (2024, Theorem 2.2). The graded
interval is the running intersection from the first count where the
asymptotics are trusted: the largest lower bound and smallest upper bound so
far. An empty intersection means the assumptions failed. First used by
[`refuse_floor_forward`](arm-index.md#refuse_floor_forward).

<a id="loo"></a>
### LOO / leave-one-date-out
`protocol.loo_by_date`: drop one
`signal_date` at a time, recompute a candidate rule's gain over a
baseline on what's left, report `(mean_gain, share_of_folds_positive,
min_gain, n_folds)`. A rule SURVIVES only when every fold stays positive
(`share == 1.0`).

**"Fold" here is the KEPT set, not the held-out one.** The word is the
usual cross-validation one, but the usual meaning is inverted. In
ordinary leave-one-out you train on the rest and SCORE the one you held
out. Here the dropped date is never scored. One fold is the whole book
minus one signal date, and the gain is measured on that remainder. There
are as many folds as there are dates. So the question is not "does the
rule predict the date I hid," it is "does the rule still win if any one
date had never happened." That is a robustness check, not a
generalisation check — the split discipline in §4 is where
generalisation is tested.

**Why min_gain matters more than the mean:** a
one-date-driven rule can still show a high mean gain and a share "just
under 1" — only `min_gain` catches the single fold that flips when its
carrying date drops. This check killed the per-regime exit switch
candidate twice (`current.md`).

<a id="mwu"></a>
### MWU (Mann–Whitney U / Wilcoxon rank-sum)
nonparametric two-sample
test of whether one group's values systematically OUTRANK another's —
effectively `P(random row from A > random row from C) ≠ 0.5`. It uses ranks
only and never touches either mean. **Why rank-based here:** R is floored
by the stop, zero-inflated and long-tailed, so a t-test's p would be driven
by a handful of outsized winners. **Read it with the CI95 caveat above:**
MWU assumes independent observations and rows sharing a `signal_date` are
not, so it overstates significance on this book — it is the OLDER evidence
style here, superseded by the date-clustered bootstrap and LOO. Treat a
surviving MWU p as supporting evidence, not the standard. A HIGH p is still
informative: the ladder's `A vs B p = .98` (`deployment-evidence.md`) says
those two tiers are ordered but NOT separated — a watch item, still open.

<a id="bh"></a>
### BH (Benjamini–Hochberg)
a correction for testing many cells at once. It turns each raw p into a
q-value that controls the expected share of false finds among the cells
called significant. Less strict than Holm, which controls the chance of
any false find. Used by
[`regime_map`](pre-registrations/f1_selection/regime/regime_map.md) and
[`direction_hit`](pre-registrations/f1_selection/signal/direction_hit.md).

<a id="auc"></a>
### AUC
the chance that a model scores a randomly chosen hit above a randomly
chosen miss. 0.5 is a coin flip, 1.0 is perfect ranking. Ties count half.
It says nothing about whether the probabilities themselves are right; see
[Brier skill](#brier-skill).

<a id="brier-skill"></a>
### Brier skill
`1 − Brier(model) / Brier(base)`, where Brier is the mean squared error of a
predicted probability against the 0/1 outcome, and the base predicts the
training data's own hit rate. Above 0, the model's probabilities beat that
base rate; below 0, they are worse than knowing nothing.

### sign-stability
`protocol.sign_stable`: mean of a key per year;
checks every year has the same sign. A sign that flips across years is
treated as a window artifact until proven otherwise (the 2026-08-08
screen standard).

### terciles
`underlying_features.terciles`: the two cut points
splitting a population into equal thirds on a feature, computed from the
study's OWN population rather than a fixed level — most features (e.g.
realized vol) have no fixed scale across tickers. Returns `None` below 9
usable rows; NaNs are filtered explicitly (a 2026-08-12 bug let NaN
`iv_pct` rows corrupt both cut points and swept 69% of a population into
the "bottom" tercile).

## 4. Split discipline

### Purged walk-forward + embargo
`protocol.walk_forward_splits`:
expanding-window walk-forward over 15-date test blocks; train is
restricted to dates ≥`embargo_days` (120, `PATH_CAP_DAYS`) before the
test block starts, and a block with a purged train set under 40 dates is
skipped. **Why the embargo:** a trade's outcome can take up to
`path_cap_days` calendar days to resolve, so without the gap a training
row's label may not exist yet in reality at test time — leaking the
future label backward flatters whatever's evaluated (Lopez de Prado's
purged CV).

### Year-epoch split
`protocol.year_epoch_split`: the strict version —
train on every (embargoed) date before a target year, test only that
year. Used to ask "does this generalize to a whole future year" rather
than "block by block."

### Window-dominance re-cuts
`protocol.window_cuts` /
`DOMINANT_WINDOWS`: every headline number is re-computed excluding two
calendar windows, March–April 2025 and February–April 2026, because each
has single-handedly carried a result before. Surviving `ALL` but
collapsing under `ex_2025_mar_apr` or `ex_2026_feb_apr` marks a window
effect, not a general one.

## 5. Risk & path

### maxDD
largest peak-to-trough decline in a cumulative realized-dollar
equity curve (`hedge_sizing.max_drawdown`, reused by `account_sim.py`),
booked on the session a position exits. Open positions aren't marked to
market on this curve, so maxDD *understates* true intra-position drawdown.

### Mark-to-market basis
the same book marked on every session a position
was open (`lib/mtm_curve.py::book_curves`, target `position_dollars`),
rather than booked on the session it exits. `account_sim` prints it as a
DISCLOSURE beside the realized curve A3 is scored on. A drawdown read on
one basis says nothing about the other, and no criterion reads this one.

<a id="mfe"></a>
### MFE / MAE (Max Favorable / Adverse Excursion)
the best (MFE) or
worst (MAE) P&L % a trade reaches anywhere on its full daily path,
independent of the exit rule (`mfe_pct`/`mae_pct`,
`docs/backtest-reference.md`). MFE tunes the profit target, MAE tunes
the stop. **Asymmetry reads:** near-mirrored MFE/MAE across two groups
usually reflects shared path volatility, not a real difference — read
them alongside R, not as a standalone verdict.

<a id="give-back"></a>
### give-back
MFE − R for one position, averaged over a cell: how much of the best
open P&L the position handed back before it exited. Printed per cell by
[`regime_map`](pre-registrations/f1_selection/regime/regime_map.md).

<a id="capture"></a>
### capture
the sum of R over the sum of MFE, over a cell's positions whose MFE was
above zero: the share of the peak open P&L the exits kept. Printed per
cell by [`regime_map`](pre-registrations/f1_selection/regime/regime_map.md).

### Path cap
`path_cap_days` (120, `config/backtest.yml` /
`harness.PATH_CAP_DAYS`): the simulated path never runs past this many
calendar days from entry, bounding far-dated/LEAP trades. Still open at
the cap → exits `cap_open` (below).

### Tranche
one short option sold against a `ladder_overlay` core: its leg, the grid
day it opened and closed, the credit received and the closing cost, and
whether it was breached. A campaign is the ordered list of tranches over
one core's grid (`overlay_campaign.py`). At most one tranche is live at a
time — the overlay ratio is 1:1 with the core.

### Breach
the underlying's close reaches a live tranche's short strike (`close >= K`
for a call tranche, `close <= K` for a put tranche). A state, not an exit
— under `ladder_overlay`'s PRIMARY breach policy (`BHOLD`) nothing is done
about it, and its cost is read from the breach census instead.

### MODEL tier
a sensitivity leg-pricing mode, printed under a `[MODEL]` header: every
leg is repriced by `helpers._bs_price` at its entry-day cache IV held
constant for the whole path, with the underlying taken from the OHLC
close (`ladder_overlay`, `overlay_campaign.py`). Never pooled with
cache-priced rows — a MODEL row reaching a criterion is a build error.

<a id="vrp"></a>
### VRP (variance risk premium)
implied volatility minus the volatility the underlying then realizes. A
positive premium means option sellers are paid on average for crash risk.
[`index_vrp`](pre-registrations/f3_structure/index_vrp.md) prints it per
cycle in two forms: the ATM straddle's credit less its expiry payoff, over
spot; and entry IV less realized vol, in vol points.

<a id="iron-condor"></a>
### iron condor
a short call spread plus a short put spread on one expiry. It collects a
credit and loses at most the wider wing's width less that credit. In
[`index_vrp`](pre-registrations/f3_structure/index_vrp.md) the shorts sit
at |delta| 0.16 and the wings 3% of spot further out.

<a id="double-calendar"></a>
### double calendar
a call calendar plus a put calendar at one strike. Each sells a near
expiry and buys a later one, so the position is long the later expiry's
vol and short the near one's. In
[`earnings_vol`](pre-registrations/f3_structure/earnings_vol.md) the
strike is ATM and the near expiry is the first after the report.

## 6. Exit reasons

`harness.replay()`'s exact vocabulary, checked in this priority order every
simulated day: `profit_target` → `trailing_stop` → `underlying_stop` →
`dollar_stop` → `stop_loss`/`be_stop` → `time_exit` (`dollar_stop` and the
terminal states always run regardless of exit config).

### profit_target
today's P&L hit the profit-target threshold (`pt`).

### trailing_stop
after peak P&L crossed the trail-activation trigger
(`trig`), P&L fell `trail` below that peak.

### underlying_stop
credit-side: underlying's close breached a
strike-based threshold (short strike ± buffer for verticals; breakeven
basis for straddle-like structures, since a strike-basis breach fires day
one when the short strike is already near the money).

### dollar_stop
dollar loss hit `MAX_LOSS_ABS` ($1,000, a $50k book's
2% risk budget) — checked on every trade regardless of exit profile.

### be_stop
peak-P&L-triggered breakeven stop: once the position's
RUNNING peak P&L reached `be_after`, the stop tightens from `-sl` to `0`,
so a former winner can't slide through breakeven into a loss. "Peak" is the
max-so-far of `(mark − entry) / |entry|` on the daily mark grid — causal,
not the completed path's MFE — so the rule is implementable live.

### stop_loss
P&L fell to `-sl`.

### time_exit
held `dte_entry × tef` days with nothing else triggering.

### expired
held to the nearest leg's expiration, nothing triggered.

### cap_open
still open at the `path_cap_days` boundary; recorded P&L
is the mark on the last priced day, not a closed trade's outcome.

### Exit basis & mechanical regime cells

A different axis from the vocabulary above: not *why* a position closed, but
WHICH exit profile was in force when it did.

**Mechanical regime cells** (`lib/mech_regime.py` — FROZEN spec; changing a
threshold invalidates every gate decision resting on it):

#### mech_cell
the stored per-row label naming that signal date's regime
cell, computed from SPY/^VIX closes ON OR BEFORE the signal date only, so
it is causal and safe to key a trade decision on. Two axes: direction is
**BEAR** (SPY < 50-day SMA AND 20-day return < 0), **BULL** (SPY > SMA AND
return > 0), else **RANGE**; vol is **E-VOL** (VIX ≥ 30 OR 5-day VIX change
≥ +25%), **H-VOL** (VIX ≥ 20), else **L-VOL**. **Exit conditioning ONLY** —
the model's own regime label from the analysis remains the basis for
SELECTION gates. The two label sources win on opposite jobs (`current.md`
§2026-07-22 addendum 4), so neither substitutes for the other.

#### BEAR_HE
BEAR direction AND vol in {H-VOL, E-VOL}; "HE" = H-VOL *or*
E-VOL. The only cell that ships an exit override (trail 0.50 / trigger
0.50, shipped 2026-07-22).

#### LVOL
vol == L-VOL, ANY direction.

#### RB_EVOL
direction in {RANGE, BULL} AND vol == E-VOL; "RB" =
RANGE-or-BULL. A vol spike without a downtrend.

#### NONE / NO_DATA
the two sentinels: `NONE` = labelled fine, but the
regime maps to no override cell; `NO_DATA` = could not label at all (table
missing, or it ends before the date). Explicit names rather than a blank,
because blank is indistinguishable from "row written before this column
existed" — both failure modes get named.

`MechLabeler.cell()` tests those three IN THE ORDER LISTED, so **BEAR +
L-VOL lands in `BEAR_HE`, never `LVOL`** — and only 3 of the 9 direction × vol
combinations are named cells at all; everything else is `NONE`.

**Which profile governed the row** (`docs/backtest-reference.md`; written by
`simulate.py::_exit_basis`):

#### exit_basis
the exit profile that actually governed a result row:
`{CREDIT, <regime cell>, BEAR_DEBIT, PROD}`, plus `NONE` for proxy rows
where no exit rules run. Config merges base → structure → regime, and the
column is reported in **merge-precedence order** (`CREDIT` → regime cell →
`BEAR_DEBIT` → `PROD`), so the label always names the profile that won.

#### PROD
the base `simulation:` block governed the row and nothing
overrode it: `profit_target` 0.90 / `stop_loss` 0.75 /
`time_exit_dte_fraction` 0.75, no trail. That precedence order is what
keeps `PROD` meaning **base config only**, never "base plus whatever merged
on top".

#### DEBIT_PROD
the same profile named as a study BASELINE. A delta
measured against it **overstates production impact** wherever a regime cell
already converts the same rows: the 08-11 bear-debit breakeven stop scored
+0.041 meanR / +$16.4k against `DEBIT_PROD` but +0.015 / +$5.9k against live
production, which had shipped the BEAR_HE trail since 07-22
(`deployment-evidence.md`). An exit study should quote BOTH baselines.

- ⚠️ **`exit_basis` is trustworthy PER ERA — v4 yes, v3 no.** On v3 and
  earlier the tab header never gained the name, so the values landed in an
  unlabelled trailing column, scrambled relative to their rows (measured
  2026-08-14); those exports are frozen, so it stays unreadable there. On v4
  the tab was recreated at the version bump and the column is clean — 485/485
  rows labelled, internally consistent (re-measured 2026-09-02). Stratifying a
  v4 book by exit profile is what the column is FOR. But to ask whether a row
  *replays* under a profile, still classify mechanically from unreachable exit
  reasons (`lib/replay_basis.py`) — that is a different question and works on
  every era. Full diagnosis in `docs/backtest-reference.md`.

## 7. Sizing & exposure (`account_sim.py`)

A $25,000-account feasibility ledger wrapped around the SAME frozen
selection and exits described elsewhere in this file — nothing about
signal or exit logic changes here, only "can a small account hold these
positions."

### Delta-notional
`signed_dn()`: `delta × 100 × contracts ×
entry_underlying`, a position's dollar-equivalent exposure to the
underlying moving $1. Signed, so long and short exposure offset.

### Per-position cap / net cap
`caps.per_position` and `caps.net` in
`config/account-sim.yml`: the max absolute delta-notional one position,
or the whole open book's net delta-notional, may reach. The registration
names (0.25, 1.50) × equity as the headline cell; the tracked file has
carried `caps.net` 2.50 since 2026-08-13. `grids.per_position` /
`grids.net` sweep other values for a monotonicity check ONLY — no grid
cell's P&L may be adopted as a recommendation.

### Reserved capital
dollars set aside for an open position's
structural max loss, tracked by `Ledger` alongside `cash`/`realized`; the
identity `cash + reserved == capital + realized` is checked after every
open/close.

### MAX-LOSS budget sizing
`risk_contracts()`: `max(1, budget /
max_loss_per_contract)` — sizes so a position's worst-case structural
loss consumes the risk budget, never the premium alone.

### Capital adequacy
the outcome-blind census (`lib/capital_adequacy.py`):
the share of the LOADED book's plays whose ONE contract fits a given
capital's risk budget. It reads no P&L and no exit reason, so it answers
"what capital would this book need" and never "what would it have
earned". Distinct from the capital ladder, which simulates each rung and
scores it. The loader has already dropped the unpriceable rows, so every
share it prints is a floor.

### Utilisation / occupancy
`session_series()` reports reserved
capital, gross and net delta-notional as a fraction of equity per
session. **Occupancy** = which sessions a position counts "held," entry
session through exit session inclusive; capital frees up the FIRST
session *after* exit, never the same one.

### ARM R vs D
how an admission failure is handled: **R** (reject)
drops a candidate a cap would breach; **D** (downsize) instead takes the
largest contract count that still fits.

### F1 vs F2
the 1-contract-floor question: **F1** takes a position at
1 contract even if its max loss exceeds budget (production behavior, the
HEADLINE cell); **F2** refuses it outright.

### Gates G1–G4
hard pass/fail preconditions checked before any results
print (§9): G1 reproduces the known deployed-book totals; G2 checks the
dollar-stop scaling identity reproduces stored outcomes exactly at
scale=1; G3 checks the ledger's accounting identity never breaks; G4
checks the unconstrained walk reproduces `top_k_per_day`'s selection
exactly.

### Criteria A1–A6
the feasibility questions once gates pass: A1 edge
survival (mean R positive, CI excludes zero, every year positive), A2
attrition (constrained $ vs the unconstrained B2 baseline, same dates),
A3 no blowup (drawdown bound, no ledger violation), A4 attribution (every
candidate accounted for across taken/rejected buckets), A5 stability
(A2's ratio holds under the §4 window re-cuts), A6 credit sensitivity (A1
re-checked on debit-only rows).

## 8. Selection & population

### Tier ladder A/B/C/VETO
`mapping.ladder_tier()`, per
`docs/deployment-rules.md`; the study book reads it through
`book.book_tier()` since 2026-10-13. **VETO** = never deployed
(`bear_call_spread` always; BEAR + H-VOL regime always; a credit play in
RANGE + L-VOL); **A** =
highest-conviction (`bull_call_spread` in RANGE regime or E-VOL); **B** =
`bull_call_spread` otherwise, or `bull_put_spread` meeting the delta/DTE
constraint (0.08 ≤ |delta| ≤ 0.20, DTE ≤ 59); **C** = everything else,
never deployed.

### ladder_rank
deployed ordering: tier first (A > B > C > VETO),
`score_total` as a tie-break WITHIN a tier only, and only on rows written
after the Attempt-13c prompt change (`post13c`) — `score_total` is
decision-irrelevant for which tier a play lands in.

### ladder_eligible
filters to tiers A and B only; C and VETO never
taken regardless of rank.

### top-k/day
`protocol.top_k_per_day`: the top `k` (=3 in production)
eligible rows each date, mirroring the "1–3 positions/day, tier order"
operator rule in `deployment-rules.md`.

### PRIMARY dense episodes vs SECONDARY full book
`dense_episodes()`:
PRIMARY = maximal runs of signal dates with no internal gap over 5
trading sessions and ≥10 dates — a continuously-tradeable stretch.
SECONDARY = every date in the pooled book, gaps included; only an
availability upper bound / concurrency lower bound and, per the
`account_sim` pre-registration, "may not carry a conclusion alone."

<a id="matched-geometry"></a>
### matched geometry
the rule that builds a mechanical counterpart to a deployed
pick: a two-leg debit call vertical on the same underlying and signal date,
same expiry on both legs, chosen inside the pick's own DTE band. Fixed
geometry takes ATM and +5% strikes; matched geometry takes the strike whose
entry-dated delta is nearest the pick's. Both are frozen in
[`pre-registrations/f1_selection/benchmark/mechanical_benchmark.md`](pre-registrations/f1_selection/benchmark/mechanical_benchmark.md)
so a losing geometry cannot be re-chosen after the fact.

<a id="sealed-window"></a>
### sealed window
a set of signal dates no research-tier code may compute an
outcome statistic on until a named count of them has priced. Census counts,
the production journal, pipeline health checks and data collection stay
permitted; R, E, meanR, PF, win%, maxDD, MFE/MAE, dollars and any interval
built from them do not. The seal runs from 2026-09-23; three forward grades
accepted before it read their own dates from 2026-10-08, and `lib/era.py`
withholds the rest. The commitment, its unseal condition and the single
read taken on unseal are in
[`pre-registrations/f4_deployment/holdout_seal.md`](pre-registrations/f4_deployment/holdout_seal.md).

<a id="dip-date"></a>
### dip date
a signal date on which SPY's close, as of the last trading day on or before
it, is strictly below its 50-day simple moving average. It is the first half
of `mech_cell`'s BEAR test, without the 20-day return. The label comes from
`lib/mech_regime.py::MechLabeler.below_sma`, the same table and SMA as
`mech_cell`. Used by
[`dip_buy`](pre-registrations/f1_selection/regime/dip_buy.md); the opposite is an
"above" date.

<a id="regime-flip"></a>
### regime flip
the first mech BEAR session on a ticker after 20 sessions with no BEAR label.
BEAR is `lib/mech_regime.py::compute_mech_table`'s rule on that ticker's own
closes: below its 50-day SMA with a negative 20-day return. Most flips fade
within days, which is why
[`regime_confirm`](pre-registrations/f1_selection/regime/regime_confirm.md)
asks whether a flip that persists predicts more.

<a id="real-shift"></a>
### real shift
an event followed, within 60 sessions of its decision close, by a close 10% or
more below that decision close. It is the outcome of
[`regime_confirm`](pre-registrations/f1_selection/regime/regime_confirm.md),
measured on the index's own path, not on any position.

<a id="slot-r"></a>
### slot R
R per budget slot on one signal date: the summed R of the date's picks
divided by 3, the top-3/day budget. An empty slot, or a date a gated rule sits
out, earns 0. It lets a book that deploys on fewer dates be compared with one
that deploys every day. Used by
[`adaptive_ladder`](pre-registrations/f1_selection/regime/adaptive_ladder.md).

<a id="direction-hit"></a>
### direction hit
1 when the underlying closed in the play's direction between the signal
date's close and the exit day's close, else 0. Bull structures bet up,
bear structures down. Defined by
[`direction_hit`](pre-registrations/f1_selection/signal/direction_hit.md).

<a id="ibs"></a>
### IBS (internal bar strength)
where a session's close sits in that session's range:
`(close − low) / (high − low)`, on unadjusted prices. Zero is a close at the
low and one is a close at the high. It is undefined when the high equals the
low. [`weak_close_reversal`](pre-registrations/f1_selection/signal/weak_close_reversal.md)
calls a session with IBS at or below 0.20 an event. A tolerance of 1e-5 absorbs
feed rounding, so an exact tie counts.

## 9. Verdict grammar

### ARM
one independently-verdicted question inside a study. A study
may earn one verdict PER ARM (`macro_event_study` earns ARM I and ARM P
separately), which is why one report can read NULL on one arm and
LAG-TOLERANT on another.

**Arm labels are STUDY-LOCAL and are NOT defined here.** Each is defined
in its own study's file under [`pre-registrations/`](pre-registrations/)
or module. The same letter means four different things: `ARM P` is
*persistence* in `emission_timing`, *P&L outcomes* in `macro_event_study`,
the `be_after` *production baseline* in `bear_giveback`, and *portfolio
contribution* in `bear_rewrap`.

**Look one up in [`arm-index.md`](arm-index.md)** — organised by study, so
everything a study owns sits under its own heading; a repo grep mostly
returns one study citing another's arm. Always resolve an arm against the
study that printed it, and name that study when quoting one
(`emission_timing ARM P`, never a bare `ARM P`). A label that reads like
an arm may instead be a sub-arm, cell, control, descriptive cut,
population scope or run; the index tags each one, and the table of
object types is at [arm-index.md#object-types](arm-index.md#object-types).

Not to be confused with the config-variant "arms" of `account_sim`
(**ARM R vs D**, **F1 vs F2** in §7) or its `--compounding` /
`--structure-universe` / `--live-select` CLI arms, which are alternative
RUNS of one study rather than separate questions.

### Gates (hard fail)
checked first; if even one fails the run stops
and prints nothing further (`account_sim.run_gates`). A non-zero exit
here means the gate did its job, not that something needs fixing.

### Criteria (MET / NOT MET)
pre-registered numeric thresholds checked
once gates pass; each gets a plain verdict against its stated bar — no
rounding the bar to fit the result.

### NOT EVALUABLE
**UNDERPOWERED**, not a failure: a cell's sample size
fell below a pre-registered power floor (e.g. `hedge_structure.
MIN_N_TO_READ = 10`), so its CI literally can't be read. Its own state
so a thin-n subset never silently gets counted as a negative finding.
Reports, registrations and log entries dated before 2026-08-22 call this
same state a **POWER STOP** / **POWER-STOPPED**; the wording was retired
that day, the meaning is unchanged, and the older documents are quoted as
they printed rather than rewritten.

<a id="decayed"></a>
### DECAYED
the effect clears zero over the whole graded window, but its point estimate
since 2022 is zero or below. It opens nothing. The other robustness gates must
pass, or the word is `FRAGILE`. Used by
[`weak_close_reversal`](pre-registrations/f1_selection/signal/weak_close_reversal.md).

### FEASIBLE variants
(`account_sim.print_verdict`) — **FEASIBLE** (every
criterion holds), **FEASIBLE-BUT-DEGRADED** (edge + no-blowup hold but
attrition doesn't), **NOT FEASIBLE AT $25k** (edge itself fails), or a
printed **"NO PRE-REGISTERED VERDICT MATCHES"** when the outcome falls
outside those three named buckets — reported as-is rather than force-fit.

### Why "nothing ships from this study"
several studies (`account_sim`,
`hedge_structure`) are pre-registered as read-only feasibility/robustness
checks: passing every gate and criterion still doesn't change
`deployment-rules.md` by itself. A finding ships only after grading by
the replication protocol (§10) and write-up into `current.md` /
`deployment-evidence.md` — a report is evidence toward that, not the
decision.

## 10. Provenance & the replication protocol

### Provenance header
top of every report: run timestamp, exact
command, git SHA plus working-tree clean/dirty state, Python version,
and row count + mtime of every input CSV. Lets a reader confirm which
exact code and data produced the numbers, and flags when two
"comparable" studies ran against different exports.

### Pre-registration
a `##` section in `current.md` written BEFORE a
study runs, naming its gates, criteria, thresholds, anti-tuning rules in
advance. The run can't add or loosen a criterion after seeing results.

### Analyst A / B
two independent `research-analyst` subagents spawned
with an IDENTICAL prompt (same pre-registration section, same report
path), each producing a fixed MET/NOT MET/NOT EVALUABLE table. Neither
sees the other's output (`replication-protocol.md`).

### Validator
a `research-validator` subagent run after both analysts
return; checks their numbers against the source report, flags
disagreements and methodology violations, stops there — no new claims,
no ship/no-ship call.

### Adjudication
the validator's output: a table of A vs B vs resolved
answer, written into the `current.md` entry as a "Disagreement log" even
when it found none (absence must never read as "we didn't check").

## 11. Words with more than one meaning

These words mean different things in different parts of the repo. When one of
them could be misread, write the qualified name in the left column of its
table instead of the bare word. Each meaning keeps its own definition where it
already lives.

### tier

| Write | Means | Defined in |
|---|---|---|
| production tier / research tier | Which half of the code: scheduled and live, or studies only | `CLAUDE.md` |
| ladder tier (A/B/C/VETO) | Whether a play may be deployed | [Tier ladder](#tier-ladder-abcveto) |
| pricing tier | How a backtest leg was priced: real history, `snap_priced`, or (retired) Black-Scholes | `docs/backtest-reference.md` |
| proxy fallback step | Which step of the proxy fallback chain gave a verdict | `docs/backtest-reference.md` |
| MODEL tier | A sensitivity pricing mode, never pooled | [MODEL tier](#model-tier) |

### regime

| Write | Means | Defined in |
|---|---|---|
| market regime | The `MARKET` row's `regime`: trend, vol and sentiment for the day | `config/prompts/analysis-framework.md` Step 1 |
| play regime | A play row's own `regime`, for its ticker. May be blank, never copied from the market row | `CLAUDE.md` invariants |
| mechanical regime (`mech_cell`) | A label computed from prices by fixed rules, no model involved | [mech_cell](#mech_cell) |

### score, conviction, confidence

Four numbers share these words, and two of them sit on the same sheet row.

| Write | Means | Range | Calibrated? |
|---|---|---|---|
| `score_total` | Sum of the model's `vol` points and the computed `price` and `catalyst` points | 0–50 (0–55 VOLATILITY) on v4; 0–100 on v3 | No. A tie-break within a ladder tier only ([ladder_rank](#ladder_rank)) |
| conviction score (`ConvictionScore`) | A quant pre-score of how much attention a ticker deserves | 0–12, to 15 with persistence | No. The labels are an attention rank (`docs/conviction-score.md`) |
| hedge pressure | Market-level put demand on hedge ETFs against call demand | 0–100 | No |
| match confidence (`EXACT`/`STRUCTURE`/`CORE`/`OVERLAY`) | How well a broker fill matches an emitted play | labels | Not a probability |

The analysis framework heads `score_total` "Step 5 — Confidence". That heading
is prompt text, so it stays until the next version bump. Outside the prompt,
call it `score_total`, not confidence. A *confidence interval* and a
[confidence sequence](#confidence-sequence) are statistics and unrelated to all
four.

### signal

| Write | Means |
|---|---|
| evidence tag | A `[FLOW]`, `[PRICE]`, `[MACRO]`, `[VEGA]` or `[CAT]` tag from framework Step 2 |
| market signals | The `MARKET` row's `signals` field |
| play signal | A play row's own `signal` text, for its ticker |
| price read (`PxVec`) | The computed price-trend vector in `docs/rollup-reference.md` |

### horizon

| Write | Means | Values |
|---|---|---|
| `Hzn` bucket | Where a ticker's extrinsic premium sits by DTE | `event` ≤14, `tact` 15–60, `med` 61–180, `strat` >180 days |
| play `horizon` | The DTE bucket a play's cited flow falls in, as a number | 14, 60, 180, 720 |
| `wDTE` | Premium-weighted average DTE | days |

A play's `horizon` is set by the expiry of the flow it cites, not chosen as a
forecast horizon. The framework only asks that the thesis fit it. The model-facing
legend (`config/prompts/conviction-score-legend.md`) writes the buckets as
`15–60` and `60–180`, so day 60 appears in both. The code puts day 60 in
`tact`. The legend is a prompt input, so it is corrected at the next version
bump, not now.

### hedge

| Write | Means |
|---|---|
| `flow_intent` HEDGE | The model's label for protection flow on a ticker |
| hedge pressure | The 0–100 market read above |
| hedge programme | The research studies under `f5_hedging/` |
| hedge candidate | A play the deploy card's judge may pick as the day's hedge |

### open

| Write | Means |
|---|---|
| opening flag (`BTO`, `STO`, `ToOpen`) | Barchart's marker that a trade opened a position |
| OpenBook | The journal tab of positions currently held |
| `cap_open` | A backtest row whose path ran out before it closed |

### survivorship (liquidity selection)
A backtest row exists only for a play whose legs could be priced from real
history. A play that could not be priced writes no `BacktestResults` row and
goes to `BacktestProxy` instead. If unpriceable plays differ from priced ones,
every headline is measured on a selected subsample. This is open as
[robustness-review N6](robustness-review.md#beyond-the-queue), join attrition.

## 12. See also

- [`docs/backtest-reference.md`](../docs/backtest-reference.md) — raw column
  definitions for `BacktestResults`/`BacktestProxy` (`realized_pnl_pct`,
  `mfe_pct`, `exit_basis`, etc. on the underlying row).
- [`lib/mech_regime.py`](../lib/mech_regime.py) — the FROZEN spec behind the
  mechanical regime cells (§6): thresholds, cell precedence, and the
  `NONE`/`NO_DATA` sentinels.
- [`docs/rollup-reference.md`](../docs/rollup-reference.md) — per-ticker
  flow-rollup columns (`oi_confirm_pct`, `cpir`, `iv_spread`, `iv_skew`,
  `iv_pct`) that ride along on analysis/backtest rows.
- [`replication-protocol.md`](replication-protocol.md) — the full
  MET/NOT MET/NOT EVALUABLE grading protocol referenced in §9–10.
- [`arm-index.md`](arm-index.md) — every ARM label in the repo (§9), its
  owning study and what it varies, organised by study.
- [`pre-registrations/`](pre-registrations/) — one file per study; the full,
  immutable definition of that study's arms, hypotheses and criteria.
- [`README.md`](README.md) — how to run a study and where its write-up
  lands.
- [`docs/deployment-rules.md`](../docs/deployment-rules.md) — the operator
  card the tier ladder (§8) and exit profiles (§6) implement.
