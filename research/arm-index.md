# ARM index — every label that looks like an arm, and what it actually is

**One rule, and every confusion below follows from it: a label is study-local.**
`ARM P` is not an identifier — `emission_timing ARM P` is. Nothing defines
labels globally, and that is by design, not an oversight: an arm belongs to the
study that registered it. The cost is that the same letter means four different
things four studies over, and a bare `grep "ARM P"` returns ~200 hits, most of
them one study *citing* another's arm.

This file is the one place every such label is written down, organised BY
STUDY so everything a study owns sits together. **Citing an arm outside its
own study, always qualify it with the study** — `emission_timing ARM P`, never
a bare `ARM P`.

<a id="object-types"></a>
## Object types

Not every label below is an arm. The index uses twelve object types, and
"arm" stops being the catch-all noun for anything carrying a study-local
letter. The table gives each type's meaning and whether it earns its own
verdict.

| Object type | What it is | Graded? | Example |
|---|---|---|---|
| arm | one independently-verdicted question inside a study | own verdict | `exit_drawdown ARM U` |
| sub-arm | a named half or setting of one arm (other prose may call it a variant) | with its parent, never alone | `exit_drawdown ARM U/a` |
| cell | one parameter combination inside an arm | only as part of its arm's verdict | `financed_spread F4` |
| control | a comparator candidates are read against, not a candidate itself | no verdict of its own | `trigger_entry ARM L` |
| descriptive cut | a reported observation, disclosed but not graded | no | `next_day_move ARM D` |
| population scope | the same design run on a subset of the book | its arms are graded on that subset | `hedge_portfolio --admitted` |
| run | an alternative RUN of one study, usually a CLI flag, not a separate question | the run's arms are | `account_sim --compounding` |
| gate | a hard pass/fail precondition checked before any result prints | pass/fail, then stop | `account_sim G2` |
| criterion | a pre-registered numeric bar, MET / NOT MET once gates pass | MET / NOT MET | `hedge_sizing D2` |
| hypothesis | a pre-registered claim, here always also an arm under another letter | as its arm | `macro_event_study H1` |
| prose | printed report text or a code comment that only reads like a label | no | `ARM VERDICT` |
| axis | a dimension that composes cells, only in `ladder_overlay`, not itself graded | no | `ladder_overlay T0` |

Every label bullet below carries its object type in parentheses right after
the label and before the dash. A bare grep for a letter tells you nothing
until you read that tag.

See [`glossary.md`](glossary.md) §9 for the verdict grammar arms are graded
under.

## Collisions, up front

- **`P`** — **eight** arms: `emission_timing`, `macro_event_study`,
  `bear_giveback`, `bear_rewrap`, `hedge_portfolio`, `exit_drawdown`,
  `structure_sweep` (the re-priced play, a control) and `exit_mark_clock`
  (production's junk-day mark, a control) — plus
  `P1`/`P2` sub-parts in `bear_rewrap` (the arm's own two halves) and
  `hedge_structure` (an unrelated `P1`, the hedge sleeve itself).
- **`D`** — **four** arms (`portfolio_delta`, `next_day_move`, `account_sim`,
  `trigger_entry`) — and `hedge_sizing`'s `D1`–`D5`, which are criteria, not
  `ARM D`.
- **`T`** — **three** arms: `staged_exit` (tighten / arm-trail, a fork of the
  replay engine), `trigger_entry` (trigger-gated ENTRY) and
  `mechanical_benchmark` (the deployed picks themselves, a reference arm).
  Opposite ends of the system and nothing alike.
- **`X`** — two arms: `macro_event_study` (the exit census, descriptive) and
  `cost_sensitivity` (the registered cost point, the one arm it grades on).
  One is a census, the other is the whole verdict.
- **`U`** — **three** arms: `bear_giveback` (the underlying's price path),
  `exit_drawdown` (the underlying ATR stop) and `mechanical_benchmark` (the
  random-universe base-rate null). Nothing alike beyond the letter.
- **`L`** — two arms: `emission_timing` (fill lag) and `trigger_entry` (the
  unconditional-lag control, deliberately matched to it).
- **`H`** — two arms (`account_sim`, `hedge_structure`). It also labels
  `H1`–`H4` hypotheses in `macro_event_study` and `H0`–`H5` criteria in
  `hedge_structure`, which *also* has its own `ARM H` — unrelated to its
  criteria of the same letter. It further labels `H0`–`H4` arms in
  `hedge_timing`, neither of those: there they are the census plus four
  hypotheses, each run once per trigger family and suffixed with it
  (`ARM H3-CHOP`).
- **`B1` / `B2`** — `bear_arm`'s two criteria (selection conditioning, exit
  fit) vs `ml_combination`'s two regression baselines. Same document
  registered both on 2026-08-11, and they mean nothing alike.
- **`F1` / `F2`** — `financed_spread`'s financing structures vs
  `account_sim`'s 1-contract-floor question vs `direction_hit`'s features
  `F1`–`F17`. Unrelated.
- **`C`** — **six** arms (`text_features`, `next_day_move`, `hedge_portfolio`,
  `concurrency_correlation`, `hedge_concentration`, `trigger_entry`). **`N` `R`**
  — two arms each, different studies.
- **`S`** — `ARM S` in two studies (`hedge_structure`, `bear_giveback`) vs
  `hedge_structure`'s own `S1`–`S6` sub-arms vs the printed prose
  `ARM SELECTION`.
- **`E1` / `E2` / `E3`** — two studies: `exit_from_text` (arms —
  invalidation-as-stop, trigger-as-entry-filter, horizon-as-time-exit) vs
  `ladder_overlay` (gates — Δ(net delta), Δ(net vega), sleeve correlation).
  Nothing alike beyond the letter.
- **Gates: `G0` `G1` `G2` `G3` `G4` `G5` `G6`** — hard pass/fail
  preconditions checked before any result prints ([`glossary.md`](glossary.md)
  §9). Every study numbers its OWN from scratch, so `G2` in two studies is
  two unrelated checks — not indexed per-study below. Numbers are never
  reused after a gate is retired — `account_sim` runs G2–G5 because its G1
  went in 2026-08-15, and the survivors were deliberately NOT renumbered.

## The index, by study

Grouped in `scripts/backtest_study/` family order (①–⑤), alphabetical within
a family, then the studies still queued with no module yet. A bullet that
DEFINES a label starts with the backticked label; cross-references to other
studies' labels appear mid-prose only.

### ① Selection — what to trade

#### `bear_arm`

_Registered in [`pre-registrations/f1_selection/bear/bear_arm.md`](pre-registrations/f1_selection/bear/bear_arm.md) · module `f1_selection/bear/bear_arm.py`_

- `B1` `B2` (criterion) — Bear criteria, not arms and not
  `ml_combination`'s baselines of the same letters below. Selection
  conditioning is `B1`: is there a bear subset, definable at decision time,
  that is not negative. Exit fit is `B2`: is PROD mis-tuned for bear rows.
  This `B2` shipped `be_after: 0.50` in 2026-08-11, and its own rollback
  trigger reverted it on 2026-08-24.

#### `emission_timing`

_Registered in [`pre-registrations/f1_selection/signal/emission_timing.md`](pre-registrations/f1_selection/signal/emission_timing.md)_

- `ARM L` (arm) — Fill lag — does an entry filled 1, 2 or 3 sessions after
  the signal lose the edge?
- `ARM P` (arm) <a id="emission_timing-arm-p"></a> — Persistence — does a
  re-emitted play (2nd/3rd/4th+ of a ticker+structure) perform worse than
  the first emission? One of `ARM P`'s eight owners repo-wide (see
  Collisions, above).

#### `mechanical_benchmark`

_Registered in [`pre-registrations/f1_selection/benchmark/mechanical_benchmark.md`](pre-registrations/f1_selection/benchmark/mechanical_benchmark.md) · module `f1_selection/benchmark/mechanical_benchmark.py`_

Accepted by default 2026-10-09. The first run prints `NOT BUILT — AWAITING
SCRAPE`: most counterpart legs are not cached yet. The 2026-10-14 v4 run
prints `SAME-TICKER READ — ARM U NOT BUILT`, with `ARM M1` meeting `CONTRARY`.
The study asks whether the picks beat a mechanical bull call spread on the
same dates and tickers.

- `ARM T` (arm) — The deployed picks, replayed unchanged. Reference only.
  COLLIDES with `staged_exit`'s and `trigger_entry`'s `ARM T`, which are
  unrelated — qualify every citation with its study.
- `ARM M1` (arm) — Fixed-geometry counterpart: ATM/+5% call vertical on the
  same ticker, date and expiry as the pick. PRIMARY.
- `ARM M2` (arm) — Matched-geometry counterpart: the long call whose
  signal-date delta is nearest the pick's net position delta, short leg 5%
  above it, same expiry. SECONDARY.
- `ARM M2L` (arm) — Declared secondary of `ARM M2`: the long call's delta
  matches the pick's bought leg instead of its net delta. Prints beside M2 and
  carries no verdict.
- `ARM U` (control) — Universe null: the `ARM M1` wrap on random
  flow-universe tickers for that date, at the monthly expiry nearest the
  pick's DTE, 1,000 seeded draws. The base-rate arm, and the one that answers
  "long calls just worked". COLLIDES with `bear_giveback`'s `ARM U` (the
  underlying's price path) and `exit_drawdown`'s `ARM U` (the underlying ATR
  stop), both unrelated — qualify every citation with its study. Not the
  printed prose `ARM UNIVERSE` below either.
- `ARM CEN` (arm) — Census: built, dropped and awaiting-fetch counts by tier,
  structure and DTE band, plus the five floors. Descriptive only, never a
  criterion.
- `SAME-TICKER READ — ARM U NOT BUILT` (prose) — The verdict line when
  floors 1, 2 and 4a pass but `ARM U`'s floors 3 or 4b do not (ruling of
  2026-10-13). It prints per-arm C0–C2 and `CONTRARY` for `ARM M1` and
  `ARM M2`, and no study-level verdict, since each of those also reads
  `ARM U`. It is what `programme_gate`'s `PG-M` reads.

#### `mechanical_baseline`

_Registered in [`pre-registrations/f1_selection/benchmark/mechanical_baseline.md`](pre-registrations/f1_selection/benchmark/mechanical_baseline.md) · module `f1_selection/benchmark/mechanical_baseline.py`_

Accepted by the operator 2026-10-26. It asks whether a fixed SPY call spread,
bought weekly, makes money on its own, and whether it beats SPY's drift, a
random ticker and the v4 book. It is the candidate to replace the analysis
picks.

- `ARM X` (arm) — The rule: one SPY ATM/+5% call vertical on the first
  session of each ISO week, monthly expiry nearest 65 DTE, `DEBIT_PROD` exits.
  PRIMARY, graded against zero. COLLIDES with no other `ARM X` in this index.
- `ARM H` (control) — SPY held as shares. Graded by monthly Jensen alpha of
  `ARM X`'s account return on SPY's return.
- `ARM RND` (control) — `mechanical_benchmark`'s `ARM U` legs and draws,
  reused unchanged, paired only where date, entry day and monthly expiry
  match `ARM X`'s daily-cadence trade.
- `ARM BK` (control) — The v4 deployed picks, paired per book date with
  `ARM X`'s daily-cadence trade; v3 as the replication.
- `S-1` `S-STOP` `S-500-F2` `S-500-F3` (sub-arm) — Account-level sizing
  variants: one lot, the $1,000 stop, $500 with skip, $500 with narrowing.
  Printed only; no verdict reads them.
- `window A` `window B` (population scope) — 2024-01-10 → 2026-09-22
  (PRIMARY) and 2022-03-01 → 2024-01-09 (replication, holds the 2022 bear
  market).
- `REPLACEMENT-CANDIDATE` `DRIFT-REPLACEMENT` `NO-REPLACEMENT` `BOOK-BETTER` (prose) — The
  study-level verdict words.

#### `spy_benchmark`

_Registered in [`pre-registrations/f1_selection/benchmark/spy_benchmark.md`](pre-registrations/f1_selection/benchmark/spy_benchmark.md) · module `f1_selection/benchmark/spy_benchmark.py`_

Accepted by default 2026-10-14, post hoc. It asks whether the deployed picks
beat a SPY call spread bought on the same dates. Registered; it prints
`NOT BUILT — AWAITING SCRAPE` until the SPY legs are fetched. It is not a
`programme_gate` input.

- `ARM SPY` (arm) — `mechanical_benchmark`'s `ARM M1` wrap on SPY: ATM/+5%
  call vertical at the pick's own expiry, entered on the pick's entry day.
  PRIMARY.
- `ARM T` (arm) — The deployed picks, replayed unchanged. Reference only.
  The same object as `mechanical_benchmark`'s `ARM T`.
- `ARM CEN` (arm) — Census: built, dropped and awaiting counts, and the four
  floors. Descriptive only.
- `SB-UNIT` (sub-arm) — How a date with several picks pairs. `pick`, the
  default and the verdict: one row per pick, SPY repeating across picks.
  `date`, printed beside it: one row per date, mean pick R against the
  top-ranked pick's SPY wrap.
- `BEATS-SPY` `DOES-NOT-BEAT` `CONTRARY` `UNDERPOWERED` (prose) — The verdict
  words, graded by `mechanical_benchmark`'s per-arm C0–C2 and `CONTRARY`
  condition.

#### `text_features`

_Registered in [`pre-registrations/f1_selection/signal/text_features.md`](pre-registrations/f1_selection/signal/text_features.md) · module `f1_selection/signal/text_features.py`_

- `ARM A` (arm) — Deterministic text features (invalidation `price_only` vs
  `mixed`, `invalidation_inside_strikes`, `trigger_conditional`,
  `numeric_specificity`, `thesis_len`, `alt_ratio`) plus the
  `hallucination_rate` from the citation check, read within structure × tier;
  `evidence_n` is a REDUNDANCY CONTROL, never a candidate.
- `ARM B` (arm) — Blind taxonomy labels (thesis type, evidence quality,
  confidence language, one-sided, invalidation concreteness) from a cheap
  headless model shown text only — never an outcome, never ticker or date.
- `ARM C` (arm) — Gate arms: a CANDIDATE from A/B applied as a VETO or a
  one-step tier demotion under the shipped top-3/day ladder, paired by date.
  Outputs are two named lists: PROMPT-ROBUSTNESS FINDINGS and ENTRY-GATE
  CANDIDATES.

#### `prompt_eval`

_Registered in [`pre-registrations/f1_selection/signal/prompt_eval.md`](pre-registrations/f1_selection/signal/prompt_eval.md) · module `f1_selection/signal/prompt_eval.py`_

- `PROD` `CANDIDATE` (arm) — The two prompt arms: the committed
  framework + method files vs a named, committed snapshot; sha256 recorded.
- `VARIANCE` `BACKFILL` `LIVE` (population scope) — not an arm. Declared in
  that order: PROD repeats for the noise floor; ~40 matured signal dates
  chosen by rule (SECONDARY — both arms share the backfill lookahead); every
  new live date the candidate is run on (PRIMARY, supersedes BACKFILL at 25
  dates).
- `draft` (run) — not an arm: a headless model proposes a prompt diff from
  `text_features`' robustness list; a record, never auto-applied.

#### `macro_event_study`

_Registered in [`pre-registrations/f1_selection/regime/macro_event_study.md`](pre-registrations/f1_selection/regime/macro_event_study.md)_

- `H1` `H2` `H3` `H4` (hypothesis) — pre-registered claims, each mapped to
  an arm under a DIFFERENT letter: H1→`ARM I`, H2→`ARM P`, H3→`ARM V`,
  H4→`ARM X`. Reports cite both forms.
- `ARM I` (arm) — Entry IV behaviour (H1 PRIMARY) — `vrp` on sessions near
  a scheduled event vs control.
- `ARM P` (arm) <a id="macro_event_study-arm-p"></a> — Outcomes (H2) — mean
  R and E by entry-proximity bucket, within structure. One of `ARM P`'s seven
  owners repo-wide.
- `ARM V` (arm) — Market context (H3) — VIX level and 1-day change by
  event-relative session.
- `ARM V-price` (arm) — Amendment 1 (2026-08-19) — the SPY-price companion
  to `ARM V`. CONTEXT ONLY, same standing as the VIX table.
- `ARM X` (arm) — Exit census (H4) — `exit_reason` mix and R. ENDOGENOUS by
  construction, DESCRIPTIVE, no verdict.

#### `ml_combination`

_Registered in [`pre-registrations/f1_selection/signal/ml_combination.md`](pre-registrations/f1_selection/signal/ml_combination.md) · module `f1_selection/signal/ml_combination.py`_

- `B0` (control) — The benchmark: the shipped score-free ladder's top-3/day
  A-then-B replay, out-of-fold. Everything else is scored against it.
- `B1` `B2` (control) — COLLIDES with `bear_arm`'s criteria above: `B1` is
  logistic regression on E>0 with structure × market-direction × vol only
  (does the model rediscover the ladder?); `B2` is elastic-net on E with the
  full feature set (is there anything linear left).
- `M1` `M2` `M3` (arm) — Gradient boosting on E, the same on binary E>0, and
  a single depth-3 tree. Only `M3` may ship, "because only it reduces to a
  human checklist"; a black-box score may at most tie-break within a tier.

#### `trigger_entry`

_Registered in [`pre-registrations/f1_selection/signal/trigger_entry.md`](pre-registrations/f1_selection/signal/trigger_entry.md) · module `f1_selection/signal/trigger_entry.py`_

- `ARM T` (arm) — Trigger-gated entry, the HEADLINE: enter only at the CLOSE of
  the first session k ∈ [1..N] whose underlying close crosses the model's own
  stated trigger level in the stated direction, re-priced and re-sized through
  the frozen harness; never crossing within N = NOT ENTERED. N ∈ {1, 3, 5}.
  Unrelated to `staged_exit`'s `ARM T` (tighten / arm-trail) — see Collisions.
- `ARM L` (control) — Unconditional lag CONTROL: every in-scope row filled
  at a fixed session k ∈ {1, 3}, no gate, so a ΔR the control reproduces is
  a LAG finding and not a trigger finding. Named after and matched to
  `emission_timing`'s `ARM L` above, which is a different study's arm.
- `ARM C` (control) — Confound CONTROL: `ARM T`'s ΔR stratified by
  entry-session conformity band, reusing `next_day_move.DAY0_PNL_BANDS` and
  its `MIN_CELL_N` verbatim. Feeds criterion 8; carries no verdict of its
  own.
- `ARM D` (arm) — Deployment READ: the shipped top-3/day ladder with
  NOT-ENTERED rows made INELIGIBLE (the slot frees to the next-ranked play),
  trigger-priced against the shipped picks, R only.

#### `ticker_class`

_Registered in [`pre-registrations/f1_selection/benchmark/ticker_class.md`](pre-registrations/f1_selection/benchmark/ticker_class.md) · module `f1_selection/benchmark/ticker_class.py`_

Registered 2026-10-07. The study asks whether index-ETF plays are more
reliable than single-stock plays with direction held fixed. The unit is a
fixed ticker group, `G1`–`G7`, hashed before any outcome was read.

- `G1` `G2` `G3` `G4` `G5` `G6` `G7` (cell) — The frozen ticker groups:
  index, country, sector, non-equity, big tech, semis, rest. `S` is G5 ∪ G6 ∪
  G7. G3 and G4 are context only. Unrelated to every other study's `G*` gates.
- `P1` (arm) — PRIMARY: G1 against S, direction-standardised by G1's own
  bear/bull mix. Unrelated to `bear_rewrap`'s `P1` and `hedge_structure`'s `P1`.
- `S1` `S2` `S3` (arm) — G1 against G5, G6 and G7 on bear plays. Holm-adjusted
  with `S4`.
- `S4` (arm) — G1 against G2 on bull plays. G2's side needs only 30 positions.
- `T1` `T2` (descriptive cut) — G1 against S inside tier C (standardised) and
  tier B. Printed, never graded.
- `C0` (descriptive cut) — All seven groups pooled and unadjusted. Its G1-vs-S
  interval is what `MIX-ONLY` reads.
- `R1` (population scope) — `P1` repeated on real rows only. Printed.
- `GT0` (gate) — Power: every graded side needs 30 dates and 60 positions, or
  the contrast prints `UNDERPOWERED`.
- `GT1` (gate) — The era resolves and the header names it. Exits 3 as the
  loader does.
- `GT2` `GT3` `GT4` (gate) — Identities that exit 1. Every ticker maps to one
  group. The table hash matches the registration. Group R sums to the book's R.
- `1` `2` `3` (criterion) — The bar's first half. The meanR CI excludes zero,
  Holm-adjusted for the S arms. The hit rate is not lower. G1's drawdown share
  is not above its position share.
- `4` `5` `6` (criterion) — The bar's stability half. The sign holds by window
  and by year, then by half-year, then without each side's top ticker.
- `INDEX-MORE-RELIABLE` `INDEX-LESS-RELIABLE` `MIX-ONLY` `NULL` `UNDERPOWERED` (prose) — The verdict words; the second prints with
  "(CONTRARY)". A PBO above 0.50 makes every graded contrast `NULL`; 0.25 to
  0.50 adds "selection fragile".
- `STILL-OPEN` `FORWARD-CONFIRMED` `FORWARD-REFUTED` (prose) — The forward
  read of `P1` on signal dates after 2026-10-07.

#### `ticker_pattern`

_Registered in [`pre-registrations/f1_selection/benchmark/ticker_pattern.md`](pre-registrations/f1_selection/benchmark/ticker_pattern.md) · module `f1_selection/benchmark/ticker_pattern.py`_

Registered 2026-10-23. The study asks whether the ten most-traded names carry
an effect of their own once the week, the play's direction and its side are
held fixed. The unit is a stratified rank score, and one omnibus test comes
before any per-name read.

- `P1` (arm) — PRIMARY: the omnibus van Elteren statistic over the ten names,
  permuted within (ISO week, direction, side) strata. Unrelated to every other
  study's `P1`.
- `P2` (arm) — Per-name contrasts from the same draws, Holm over ten, graded
  only when `P1` reads TICKER-EFFECT. A name is FLAGGED on six clauses,
  including the same sign in both halves and on real rows.
- `PBO` (gate) — CSCV on "pick the best name"; above 0.50 it vetoes `P1` and
  `P2`. `PBO-D` (descriptive cut) repeats it on monthly meanR, printed.
- `S-DATE` `S-MONTH` (descriptive cut) — `P1` on (date, direction) and on
  (month, direction, side) strata. Qualifiers only.
- `X-2025` `X-2026` (descriptive cut) — `P1` without March–April 2025 and
  without February–April 2026. Qualifiers only.
- `R-REAL` `R-COMPLETE` (population scope) — `P1` on real rows only and on
  `complete` rows only. Printed.
- `DP` (descriptive cut) — The design-power table on synthetic outcomes over
  the real strata. Printed.
- `D0` (descriptive cut) — The per-name descriptive table. Printed, never
  graded.
- `GE` (gate) — The era resolves and the header names it; exits as the loader
  does.
- `GP0` `GP1` `GP2` (gate) — Power: eight names at the floor (four on v3), 60%
  of graded rows informative, and a planted +0.50 R detected in 80% of
  simulations. A failure prints UNDERPOWERED.

#### `focus_list`

_Registered in [`pre-registrations/f1_selection/benchmark/focus_list.md`](pre-registrations/f1_selection/benchmark/focus_list.md) · module `f1_selection/benchmark/focus_list.py`_

Accepted by the operator 2026-11-15. It asks whether taking picks only from a
fixed 14-ticker watchlist beats the card's own top three on the same dates.
Every label below is local to this study.

- `ARM F` (arm) — Up to three eligible picks per date from the watchlist
  `LW`, ranked by `ladder_rank`. HEADLINE. Not `structure_sweep`'s `ARM F`.
- `ARM C` (control) — The card: the top three eligible picks per date from
  the whole book. Not any other study's `ARM C`.
- `ARM N` (control) — Random eligible picks on `ARM F`'s dates, matched on
  tier and count, 2,000 draws. Its 95th percentile is the band. Same role as
  `portfolio_delta`'s `ARM N`, different study.
- `P1` (arm) — PRIMARY: `ARM F` minus `ARM C`, paired by date. Unrelated to
  every other study's `P1`.
- `D1` `D2` `D3` (descriptive cut) — The list against the card rebuilt
  without list names; `P1` on the semis group alone; positions and mean R by
  group. Printed.
- `L-LIVE` (descriptive cut) — Journal closes from 2026-11-16, on-list and
  off-list. Printed to `journal/` only.
- `LW` (population scope) — The watchlist: semis, AI, GLD, QQQ and
  traditional, 14 tickers.
- `GF0` `GF1` `GF2` `GF3` `GF4` `GF5` (gate) — Power, era, list hash, window, subset and the random
  band's floor. A `GF5` failure makes criterion 2 `NOT EVALUABLE`.

#### `dip_buy`

_Registered in [`pre-registrations/f1_selection/regime/dip_buy.md`](pre-registrations/f1_selection/regime/dip_buy.md) · module `f1_selection/regime/dip_buy.py`_

Accepted by default 2026-10-12. The study asks whether Tier A/B positions do
better on a [dip date](glossary.md#dip-date), when SPY closed below its 50-day
SMA. The rule was picked post hoc, so only forward dates from the seal's
start are graded, once the seal lifts.

- `DB1` (arm) — The graded contrast: Tier A+B meanR on dip dates minus above
  dates, forward only. Each arm needs 30 dates and 60 positions.
- `DB-TB` (descriptive cut) — The `score_total` tie-break within tier, printed
  descending and ascending.
- `DB-CPIR` (descriptive cut) — `DB1` inside cpir above, and at or below, the
  registered median 0.92.
- `DB-DEP` (descriptive cut) — Ladder top-3/day against dip-gated top-3/day:
  total R, meanR and per-date meanR.
- `DB-NULL` (control) — Random non-veto bull_call_spreads on the same dates,
  as many per date as the book picked.
- `SUPPORTED` `CONTRARY` `NULL` `STILL-OPEN` (prose) — The verdict words. The
  first run printing anything but `STILL-OPEN` is the verdict of record.

#### `adaptive_ladder`

_Registered in [`pre-registrations/f1_selection/regime/adaptive_ladder.md`](pre-registrations/f1_selection/regime/adaptive_ladder.md) · module `f1_selection/regime/adaptive_ladder.py`_

Accepted by default 2026-10-12. The study grades a procedure, not a rule: a
fixed menu of six selection rules, and an adapter that re-picks one of them
from trailing results known before each rebalance.

- `M0` (arm) — The shipped card: Tier A/B top-3, `score_total` descending.
  The baseline every other book is compared with.
- `M1` (arm) — Tier A/B top-3, `score_total` ascending.
- `M2` (arm) — Tier A/B top-3, random order within tier, as an exact
  expected value.
- `M3` (arm) — `M1` on [dip dates](glossary.md#dip-date) only.
- `M4` (arm) — `M1`, but Tier A only on above dates.
- `M5` (arm) — Non-veto bull_call_spreads, tier-blind, ascending.
- `ADAPTER` (arm) — The graded book. Monthly rebalance, 120-day trailing
  window, a challenger needs 20 positions and a lower bound above the
  incumbent's mean. Eleven other configurations are printed, not graded.
- `ORACLE` (control) — The best static rule on the graded dates, in
  hindsight. An upper bound, never a candidate.
- `ADAPTS` `HURTS` `NULL` `STILL-OPEN` (prose) — The verdict words, on
  adapter minus `M0` in [slot R](glossary.md#slot-r) per date.

#### `selloff_put_diagonal`

_Registered in [`pre-registrations/f1_selection/regime/selloff_put_diagonal.md`](pre-registrations/f1_selection/regime/selloff_put_diagonal.md) · module `f1_selection/regime/selloff_put_diagonal.py`_

Accepted by default 2026-11-01. It asks whether a SPY package bought on a
sell-off trigger pays: a near ATM put plus a long-dated call diagonal. The
trigger is `index_bear_hedge`'s `E-DD5` threshold. The unit is
[R](glossary.md#r) of the package, net of commission.

- `ARM K` (arm) — The package on every trigger day: the put plus the call
  diagonal. PRIMARY, graded against zero. COLLIDES with no other `ARM K` in
  this index.
- `ARM K-diag` (sub-arm) — The call diagonal alone, on the same trades. Feeds
  the put contribution, `ARM K` minus `ARM K-diag`.
- `ARM K-put` (sub-arm) — The put alone, on the same trades. Printed only.
- `ARM C` (control) — The same package on calm weeks: the first session of an
  ISO week that is disarmed and within 2% of the 63-session high. The graded
  comparator. Not `mechanical_benchmark`'s or any other study's `ARM C`.
- `ARM H` (control) — SPY shares over the same horizon. Printed only.
  Unrelated to `mechanical_baseline`'s `ARM H` alpha regression.
- `ARM PD` (sub-arm) — The near put plus a put diagonal, the bearish reading
  of OD1. Printed only.
- `Put leg` (cell) — A bear put spread in place of the naked put: short put at
  spot × 0.95, same expiry and exit. Printed only, never a verdict.
- `G-HASH` `G-CENSUS` `G-SEAL` (gate) — The imported thresholds hash; the nine
  trigger days and 154 calm weeks reproduce; no in-sample date reaches the
  seal.
- `PAYS` `LOSES` `SELLOFF-ENTRY-HELPS` `SELLOFF-ENTRY-HURTS` `PUT-ADDS` `PUT-COSTS` (prose) — The
  per-object verdict words.
- `CANDIDATE` `DIAGONAL-ONLY` `NO-EDGE` (prose) — The study-level verdict
  words, each `(PROVISIONAL)` in-sample.

#### `baseline_read`

_Registered in [`pre-registrations/f1_selection/regime/baseline_read.md`](pre-registrations/f1_selection/regime/baseline_read.md) · module `f1_selection/regime/baseline_read.py`_

Registered 2026-10-23. The study asks whether the flow baseline's mechanical
hedging metrics, computed from each day's own scrape, forecast SPY over the
next 21 sessions. It is the mechanical twin of `market_read`, which tested the
model's label. The unit is a 21-session block of the SPY calendar; every CI is
a block bootstrap on shared draws. Every contrast is `HEAVY` minus `REST`.

- `M1` (descriptive cut) — Index put premium share: SPY, QQQ and IWM put
  premium over their put plus call premium. The graded metric.
- `M2` (descriptive cut) — ETF-section put share by premium. Secondary.
- `M3` (descriptive cut) — Put-dominance breadth: the share of the top fifty
  stocks whose put premium exceeds call premium. Secondary.
- `M4` (descriptive cut) — Single-stock put share. Printed only.
- `M5` (descriptive cut) — Index put premium in dollars. Printed only.
- `HEAVY` (cell) — A date whose metric sits at or above the 0.80 point of its
  trailing 60-session percentile. `REST` is every other date with a percentile.
  Unrelated to any other study's cells.
- `P1` (arm) — Primary: mean 21-session forward SPY log return on `M1`.
  `HEDGE-WARNS` when the CI sits wholly below zero, `HEDGE-CONTRARIAN` when
  wholly above. Holm with `P2`, m = 2.
- `P2` (arm) — Primary: mean 21-session drawdown depth on `M1`. The signs
  flip: `HEDGE-WARNS` when the CI sits wholly above zero. `P1` and `P2`
  combine into the `READ` word: `WARNS`, `CONTRARIAN`, `MIXED`,
  `NO-FORECAST` or `UNDERPOWERED`.
- `S1` (arm) — Secondary: forward return on `M2`. Holm over `S1` to `S4`,
  m = 4. Same words as `P1`, no combined word.
- `S2` (arm) — Secondary: drawdown depth on `M2`. Same words as `P2`.
- `S3` (arm) — Secondary: forward return on `M3`.
- `S4` (arm) — Secondary: drawdown depth on `M3`.
- `GE` (gate) — Inputs present and the baseline header exact; the SPY table
  closes every window.
- `GC` (gate) — At least 300 in-sample dates.
- `GF` (gate) — Per-arm floors of 20 dates and 12 blocks for `P1` and `P2`.
- `GP` (gate) — Planted power: a 3-point shift must be detected in at least
  80% of 200 sims.
- `FORWARD` (population scope) — `P1` and `P2` on signal dates from the seal
  start, read only once the holdout seal lifts. The first run that prints a
  token other than `STILL-OPEN` is the verdict of record.

#### `market_read`

_Registered in [`pre-registrations/f1_selection/regime/market_read.md`](pre-registrations/f1_selection/regime/market_read.md) · module `f1_selection/regime/market_read.py`_

Registered 2026-10-23. The study asks whether the model's MARKET regime label
forecasts SPY over the next 21 sessions, and whether it adds anything beyond
the mechanical label computed from the same closes. The unit is a 21-session
block of the SPY calendar; every CI is a block bootstrap on shared draws.

- `P1` (arm) — Co-primary: mean 21-session forward SPY log return, model BULL
  dates minus model non-BULL dates. Unrelated to every other study's `P1`.
- `P1m` (control) — The same contrast on the mechanical direction, same dates.
  Printed beside `P1` with their paired difference.
- `P2` (arm) — Co-primary, incremental: `P1` inside mechanical-direction
  strata with fixed pooled-share weights. `P1` and `P2` combine into the `READ`
  word: `MODEL-ADDS`, `MECH-COVERS`, `INCREMENTAL-ONLY`, `NO-FORECAST`,
  `CONTRARY` or `UNDERPOWERED`.
- `P3` (arm) — Sizing, secondary: mean 21-session drawdown depth, model `E-VOL`
  minus not `E-VOL`, inside mechanical vol strata. `SUPPORTED` means the token
  warned. Holm with `P4`, m = 2.
- `P4` (arm) — Recall, secondary: `P2` on backfilled (`RETRO`) labels minus
  `P2` on live labels, with the mechanical gap printed as the tape gauge.
  Prints `STILL-OPEN` until `LIVE` holds 8 blocks and 60 dates.
- `FORWARD` (population scope) — `P1` and `P2` on signal dates after
  2026-10-23, read only once the holdout seal lifts. The first run that prints
  a token other than `STILL-OPEN` is the verdict of record.

#### `regime_map`

_Registered in [`pre-registrations/f1_selection/regime/regime_map.md`](pre-registrations/f1_selection/regime/regime_map.md) · module `f1_selection/regime/regime_map.py`_

Accepted by default 2026-10-12. A descriptive map: each ladder tier against
each market label, one label family at a time. Each cell is graded against
zero, with [BH](glossary.md#bh) across the era's whole map.

- `RM-CELL` (arm) — Tier × `mech_cell`: LVOL, BEAR_HE, RB_EVOL, NONE.
- `RM-MDIR` `RM-MVOL` (arm) — Tier × the mechanical direction and vol labels
  behind `mech_cell`.
- `RM-SMA` (arm) — Tier × SPY below or above its 50-day SMA, the
  [dip date](glossary.md#dip-date) label.
- `RM-RDIR` `RM-RVOL` (arm) — Tier × the model's own regime direction and
  vol, parsed from `market_regime`.
- Tier × level (cell) — One tier on one label level, written
  `A x RM-SMA=below`. Graded tiers are A, B, C and VETO; `A+B` is printed
  only. Each cell needs 30 positions and 10 dates.
- `POSITIVE` `NEGATIVE` `NULL` `THIN` (prose) — The per-cell verdict words,
  on BH q < 0.05. The raw-CI token prints beside them.
- `REPLICATED` `CONTRADICTED` (prose) — v4 (net) and v3 (gross) print the
  same, or opposite, non-null token.
- `CONFIRMED` `NOT-CONFIRMED` `STILL-OPEN` (prose) — The forward read of a
  replicated cell.

#### `regime_confirm`

_Registered in [`pre-registrations/f1_selection/regime/regime_confirm.md`](pre-registrations/f1_selection/regime/regime_confirm.md) · module `f1_selection/regime/regime_confirm.py`_

Accepted by default 2026-10-21. The study asks whether a mech BEAR
[flip](glossary.md#regime-flip) that persists, with other stress signs
agreeing, is followed by a [real shift](glossary.md#real-shift) more often
than every flip is. The unit is a market event, not a position.

- `RC0` (control) — Every flip, acting at the flip session.
- `RC1` (arm) — The candidate rule: a BEAR streak of 3 and 2 or more of
  `C-200`, `C-CR`, `C-IWM`, `C-VIX`. Co-primary on `RC-H2`.
- `RC-200` (arm) — A streak of 3 and the flip ticker below its own 200-day
  SMA. Co-primary on `RC-H1`.
- `RC-P` `RC-C` (arm) — Secondary: the streak alone, and the conditions
  alone at the flip. Under BH, no verdict.
- `RC-10` `RC-TS` (descriptive cut) — A streak of 10, and a VIX/VIX3M split.
  Printed only.
- `C-200` `C-CR` `C-IWM` `C-VIX` (axis) — The four conditions, read at the
  decision close.
- `RC-IS` `RC-H1` `RC-H2` `RC-FWD` (population scope) — SPY since its
  start (spent), ^GSPC before SPY existed (holdout), QQQ and IWM (correlated
  replication), and flips after 2026-10-21.
- `RC-G0` `RC-G1` `RC-G2` (gate) — Data and label cross-check, causality,
  and the floor of 20 events in 12 clusters.
- `SUPPORTED` `CONTRARY` `NULL` `UNDERPOWERED` (prose) — The per-arm,
  per-scope verdict words. `RC1` on `RC-FWD` prints `STILL-OPEN` until its
  floor is met.
- `RETRO-SUPPORTED` `RETRO-NULL` `RETRO-CONTRARY` (prose) — The
  retrospective verdict words over the two co-primaries.

#### `tail_breach`

_Registered in [`pre-registrations/f1_selection/regime/tail_breach.md`](pre-registrations/f1_selection/regime/tail_breach.md) · module `f1_selection/regime/tail_breach.py`_

Accepted by default 2026-11-14. The study counts the sessions on which SPY fell more than
twice the one-day move implied by the prior close's VIX, then asks whether
four VIX readings at that close forecast such a breach in the next five
sessions. The unit is a SPY session; every BSS CI is a 21-session
moving-block bootstrap.

- `DOWN` (descriptive cut) — The breach: SPY's total log return below
  −2 × VIX(t−1)/100/√252. Counted per year in Part 1; the graded outcome.
- `X1` `X2` `X3` `X4` (axis) — The predictors, read at the prior close: VIX
  level, its 252-session percentile, VIX/VIX3M, and 20-session realized vol
  over VIX.
- `Y5` `Y1` (axis) — Outcomes: any breach in the next five sessions, and a
  breach on the next session.
- `P` (arm) — Primary: logistic regression on all four predictors, `Y5`.
  `PREDICTABLE` when the Brier skill CI sits wholly above zero.
- `S1` `S2` `S3` `S4` (arm) — Secondary: one predictor each, `Y5`. Holm,
  m = 4.
- `N1` (arm) — Secondary: the four-predictor model on `Y1`.
- `GE` `GB` `GX` `GT` `GN` (gate) — Inputs, price basis, no lookahead,
  training floor, and the floor of 10 test episodes.
- `FORWARD` (population scope) — `P` on forecast origins after the
  registration date. `STILL-OPEN` until 250 rows and 10 episodes.

#### `tail_breach_intraday`

_Registered in [`pre-registrations/f1_selection/regime/tail_breach_intraday.md`](pre-registrations/f1_selection/regime/tail_breach_intraday.md) · module `f1_selection/regime/tail_breach_intraday.py`_

Accepted by default 2026-11-14. The intraday twin of `tail_breach`, whose
predictors, split and scoring it imports. It counts two SPY events and asks
whether four VIX readings at the prior close forecast either. The unit is a
SPY session; every BSS CI is a 21-session moving-block bootstrap.

- `A` (descriptive cut) — The intraday breach: SPY's total-return low below
  −2 × VIX(t−1)/100/√252 from the prior close.
- `B` (descriptive cut) — The 5% fall: SPY's low at or below 0.95 × the origin
  close within five sessions, indexed by the window's first session.
- `YA5` `YA1` `YB` (axis) — Outcomes: any `A` in the next five sessions, `A`
  on the next session, and `B`.
- `PA` `PB` (arm) — Co-primaries: logistic regression on all four predictors,
  for `YA5` and `YB`. Holm, m = 2.
- `SA1` `SA2` `SA3` `SA4` `SB1` `SB2` `SB3` `SB4` (arm) — Secondary: one predictor each, per event.
  Holm, m = 4 per family.
- `NA1` (arm) — Secondary: the four-predictor model on `YA1`.
- `GE` `GB` `GO` `GC` `GX` `GT` `GN` (gate) — Inputs, price basis, OHLC order,
  the cross-feed low check, no lookahead, and the per-event floors.
- `FORWARD` (population scope) — `PA` and `PB` on origins after the
  registration date. `STILL-OPEN` until 250 rows and 10 episodes each.

#### `tail_rebound`

_Registered in [`pre-registrations/f1_selection/regime/tail_rebound.md`](pre-registrations/f1_selection/regime/tail_rebound.md) · module `f1_selection/regime/tail_rebound.py`_

Accepted by default 2026-11-15. After a SPY tail fall, does SPY's total
return over the next h sessions beat its unconditional h-session return? No
model is fitted, so the sample runs from 1993. The unit is an episode's first
trigger session; every CI resamples clusters of entries fewer than h sessions
apart.

- `A` (descriptive cut) — `tail_breach_intraday`'s intraday 2σ breach on
  session s.
- `B` (descriptive cut) — A 5% fall completed: SPY's total-return low at or
  below 0.95 × the highest of the five prior adjusted closes.
- `A21` `B21` (arm) — Co-primaries: excess 21-session log total return after
  each event's first trigger per episode. Holm, m = 2.
- `A5` `A63` `B5` `B63` (arm) — Secondary: the same at h = 5 and 63. Holm, m = 4.
- `GE` `GB` `GO` `GC` `GX` `GN` (gate) — Inputs, price basis, OHLC order from
  1993, the cross-feed low check, no lookahead, and the floor of 10 clusters
  with the largest at most a third of entries.
- `FORWARD` (population scope) — `A21` and `B21` on entries after the
  registration date. `STILL-OPEN` until each meets the floor.

#### `tail_rebound_etf`

_Registered in [`pre-registrations/f1_selection/regime/tail_rebound_etf.md`](pre-registrations/f1_selection/regime/tail_rebound_etf.md) · module `f1_selection/regime/tail_rebound_etf.py`_

Accepted by default 2026-11-15. `tail_rebound`'s question on QQQ and SMH,
with `tail_rebound` imported unchanged. VXN gives the implied move for event
A on both ETFs; SMH has no implied-vol index of its own.

- `A` (descriptive cut) — An intraday 2σ breach of the prior close, σ from
  VXN. `VOL-ALT` prints it with σ from VIX and from 20-session realized vol.
- `B` (descriptive cut) — A 5% fall completed, as in `tail_rebound`.
  `MOVE-PARAM` prints 7.5% and 10%.
- `QQQ-A21` `QQQ-B21` `SMH-A21` `SMH-B21` (arm) — Co-primaries: excess
  21-session log total return after each event's first trigger per episode.
  One Holm family, m = 4.
- `QQQ-A5` `QQQ-A63` `QQQ-B5` `QQQ-B63` `SMH-A5` `SMH-A63` `SMH-B5` `SMH-B63` (arm) — Secondary: the same at h = 5 and 63, both
  ETFs. One Holm family, m = 8.
- `VS-SPY` (descriptive cut) — Each arm's excess of the ETF's return minus
  SPY's on the same dates. `RELAUNCH` prints SMH from 2011-12-20.
- `GE` `GB` `GO` `GC` `GX` `GN` (gate) — Inputs, price basis (close/adj steps
  down up to 3%), OHLC order, the cross-feed low check from 2022-08, no
  lookahead, and the floor of 10 clusters with the largest at most a third.
- `FORWARD` (population scope) — The four co-primaries on entries after the
  registration date. `STILL-OPEN` until each meets the floor.

#### `direction_hit`

_Registered in [`pre-registrations/f1_selection/signal/direction_hit.md`](pre-registrations/f1_selection/signal/direction_hit.md) · module `f1_selection/signal/direction_hit.py`_

Accepted by default 2026-10-12. Does anything known at entry predict the
[direction hit](glossary.md#direction-hit)? A univariate screen, then one
walk-forward logistic model graded by out-of-sample [AUC](glossary.md#auc).

- `F1…F17` (descriptive cut) — The 17 fixed entry-time features, each
  screened alone with a permutation p and BH. A feature with q < 0.05 is
  flagged `screen+`, which feeds no decision. Unrelated to `financed_spread`'s
  and `account_sim`'s `F1`/`F2`.
- The model (arm) — L2 logistic on all 17 features, C = 1.0, one fold per
  month, trained only on rows whose exit came before the fold.
- Tier A/B model (population scope) — The same model on Tier A/B rows only,
  printed with its own token as a secondary.
- Feature-group subsets (control) — 16 configurations over four groups,
  read by PBO. The graded model is fixed, so PBO does not move its verdict.
- `PREDICTS` `WEAK` `NULL` (prose) — The verdict words: v4 AUC CI clear of
  0.5 and v3 above it, v4 only, or neither.

#### `weak_close_reversal`

_Registered in [`pre-registrations/f1_selection/signal/weak_close_reversal.md`](pre-registrations/f1_selection/signal/weak_close_reversal.md) · module `f1_selection/signal/weak_close_reversal.py`_

Accepted by default 2026-12-24. After SPY, QQQ or IWM closes with
[IBS](glossary.md#ibs) at or below 0.20, does its next session beat its other
sessions, net of costs? Every label is local to this study.

- `C` (arm) — The graded clock: signal close to next close, on adjusted
  closes. Not any other study's `ARM C`.
- `O` (descriptive cut) — The same signals bought at the next open and sold
  at that session's close. Printed only.
- `VOL-SCALED` (descriptive cut) — `C` with every return divided by its
  21-session volatility. If its interval's lower bound is at or below zero,
  a `CANDIDATE` banner adds `(RISK PREMIUM)`, and the option-cost registration
  needs a separate operator ruling.
- `GE` `GC` `GPW` `GL` `GR` `GP` (gate) — Data, false-positive rate, power at
  the published effect, leave one year out, the years from 2022, and the
  7-session placebo.
- `PRIOR` (population scope) — Signals to 2013-05-10, the paper's own sample.
  Printed only.
- `GRADED` (population scope) — Signals from 2013-05-13 to 2026-12-22.
- `FORWARD` (population scope) — Signals from 2026-12-23. `STILL-OPEN` below
  120 event dates; lapses 2031-12-31.

### ② Management — when to get out

#### `cost_sensitivity`

_Module `f2_management/cost_sensitivity.py`; registered in [`pre-registrations/f2_management/cost_sensitivity.md`](pre-registrations/f2_management/cost_sensitivity.md)_

Accepted by default 2026-10-09 and run the same day. The study asks at what
cost per leg the Tier A/B edge vanishes. It printed `VANISHES` for both tiers.

- `ARM Z` (control) — Zero-cost control: gross R, rebuilt by adding the
  stored `cost_total` back. Reference only, never a result of this study.
- `ARM X` (arm) — The registered cost point: $0.65 per contract per leg per
  side, no slippage. The only arm any criterion is graded on. COLLIDES with
  `macro_event_study`'s `ARM X` (its exit census), which is unrelated —
  qualify every citation with its study.
- `ARM SW` (arm) — The cost sweep, commission × slippage fraction. Sensitivity
  only; it locates the breakeven contour and may never carry a verdict.
- `ARM Q` (arm) — Quote availability: the census of missing or degenerate
  quotes and the fixed three-step fallback ladder. A position with no usable
  quote is uncostable and excluded, never charged zero.
- `ARM GAP` (arm) — One adverse tick at a threshold exit on top of `ARM X`:
  $0.05 per leg headline, $0.01 declared secondary. Folds
  [`robustness-review.md`](robustness-review.md) B4 in as a sensitivity.
- `G3` (gate) — Export provenance: refuses a row with no `cost_basis`, which
  only post-B1/B2 code writes. Refuses the frozen v3 export.
- `C4` (criterion) — Era stability. Ungraded while G3 refuses v3; the
  headline counts that as not holding, the declared secondary drops it.

#### `bear_giveback`

_Module `f2_management/bear_giveback.py`_

- `ARM P` (arm) <a id="bear_giveback-arm-p"></a> — Production baseline —
  the `be_after` threshold measured against the SHIPPED production exit.
  One of `ARM P`'s eight owners repo-wide.
- `ARM S` (arm) — Deployment reference stats — n / win rate / profit
  factor / mean R by cut. COLLIDES with `hedge_structure`'s own `ARM S`
  (its structure sweep) — unrelated.
- `ARM U` (arm) — Underlying path — does the underlying's price path
  explain the give-back? Buckets pre-declared before any output.

#### `next_day_move`

_Module `f2_management/next_day_move.py`_

- `ARM C` (control) — Confound control — `ARM U`'s method (see
  `bear_giveback`, above — a different study's unrelated arm despite the
  shared letter) moved to day 0; hold the day-0 mark fixed and repeat the
  conformity cut inside day-0 P&L bands.
- `ARM D` (descriptive cut) — Descriptive — conform vs non-conform, cut by
  regime, structure, side.
- `ARM R` (arm) — The rule — a pre-registered day-0 cut, graded against
  shipped production.

#### `staged_exit`

_Registered in [`pre-registrations/f2_management/staged_exit.md`](pre-registrations/f2_management/staged_exit.md)_

- `ARM E` (arm) <a id="staged_exit-arm-e"></a> — Terminal "exit now" — pure
  composition around the FROZEN `harness.replay`, no fork or copy.
- `ARM T` (arm) <a id="staged_exit-arm-t"></a> — Tighten / arm-trail —
  `harness.replay` is COPIED into the study for this arm (contrast `ARM E`,
  which composes around the frozen one).

#### `bear_fast_exit`

_Registered in [`pre-registrations/f2_management/bear_fast_exit.md`](pre-registrations/f2_management/bear_fast_exit.md) · module `f2_management/bear_fast_exit.py`_

- `ARM TP` (arm) — Small profit target: the shipped bear-debit exit with pt
  0.10, 0.20 or 0.30. Stop, `tef` and the BEAR_HE trail unchanged.
- `ARM TS` (arm) — Session stop: exit at the close of session N if still
  open. N takes the four values the registration lists. Session 1 is the
  entry-day close. Composes around
  the frozen `harness.replay`, like `staged_exit` `ARM E`, and writes the exit
  reason `session_stop`.
- `ARM OP` (arm) — The operator's live habit as inferred from fills: pt 0.25
  or the close of session 5, whichever comes first.
- `C1` `C2` `C3` `C4` `C5` `C6` `C7` (criterion) — C1 and C2: net level above zero on v4 and v3. C3
  and C4: paired net ΔR above zero on v4 and v3. C5: leave-one-date-out. C6:
  window, year and tier cuts. C7: the forward read, PENDING under the holdout
  seal.
- `G0` `G1` `G2` `G3` `G4` `G5` `G6` (gate) — G0 power, G1 leak guard, G2 baseline is production, G3
  post-re-price export, G4 quote provenance (secondary cost line only), G5 no
  new statistic, G6 no hardcoded census.

#### `exit_mark_clock`

_Registered in [`pre-registrations/f2_management/exit_mark_clock.md`](pre-registrations/f2_management/exit_mark_clock.md) · module `f2_management/exit_mark_clock.py`_

Registered 2026-10-29. On a junk-quote day, does marking a two-sided leg at
its closing mid make better exits? Graded only on rows signal-dated after the
registration date.

- `ARM P` (control) — Production's junk-day mark, unchanged: last trade, else
  a carried good mark, with the no-bid ceiling. Unrelated to the other studies'
  `ARM P`.
- `ARM M` (arm) — The closing mid on a junk day whose quote is two-sided; a
  no-bid junk day falls through to `ARM P`. Unrelated to `hedge_portfolio`'s
  `ARM M`.
- `G-REPRO` `G-THIN` `G-LOOK` (gate) — `ARM P` reproduces 98% of stored graded
  rows; at least 25 affected dates on the primary tab; no mark reads a later
  row.
- `CANDIDATE` `CONTRARY` `NULL` `UNDERPOWERED` (prose) — The verdict words on
  the per-date delta, primary tab first.

#### `exit_from_text`

_Registered in [`pre-registrations/f2_management/exit_from_text.md`](pre-registrations/f2_management/exit_from_text.md) · module `f2_management/exit_from_text.py`_

- `E1` (arm) — Invalidation-as-stop: exit on the underlying close beyond the
  model's own stated invalidation level, buffer grid {0, 1%, 2%}, breakeven
  not strike for straddles; split "level == a strike" vs "level ≠ any strike".
- `E2` (arm) — Trigger-as-entry-filter: the play is entered only if its
  price-level trigger was met within N ∈ {1, 3} sessions — a SELECTION effect,
  quoted on R with the excluded share.
- `E3` (arm) — Horizon-as-time-exit: the emitted `horizon` DTE bucket as the
  time exit vs the shipped 0.75 fraction; survival control runs first.
  `E1`/`E2`/`E3` COLLIDE with `ladder_overlay`'s own `E1`/`E2`/`E3` (exposure
  gates) — unrelated; qualify every citation with its study.

#### `exit_drawdown`

_Registered in [`pre-registrations/f2_management/exit_drawdown.md`](pre-registrations/f2_management/exit_drawdown.md) · module `lib/exit_overlays.py`_

Five arms, every threshold chosen WALK-FORWARD on train dates only. The overlay
mechanics for W/U/O/P live in `lib/exit_overlays.py`; ARM D is a sizing hook in
`f4_deployment/account_sim.py` and changes no row's exit.

- `ARM W` (arm) <a id="exit_drawdown-arm-w"></a> — Walk-forward knob
  control: the pt × sl × tef grid (36 points, PROD is one of them) selected
  per block. The honesty baseline every other arm is read against. One of
  `ARM W`'s owners repo-wide.
  - `ARM W/wf` `ARM W/prod` (sub-arm) — the walk-forward pick and the PROD
    grid point, printed and graded together with `ARM W`, never alone.
- `ARM U` (arm) <a id="exit_drawdown-arm-u"></a> — Underlying ATR stop for
  DEBIT verticals: exit on the first close against the position by ≥
  k·ATR14, ATR FROZEN at entry, k ∈ {1.5, 2.0, 3.0}.
  - `ARM U/a` `ARM U/b` (sub-arm) — a adds the stop to sl .75; b replaces
    sl with it. Graded with `ARM U`, never alone.
- `ARM O` (arm) <a id="exit_drawdown-arm-o"></a> — Flow-unwind exit off the
  entry long leg's own `Open Int` path, read LAGGED one session, X ∈ {0.25,
  0.40}.
  - `ARM O/oi` `ARM O/vol` (sub-arm) — oi is the Open Int unwind; vol is
    the volume-climax variant (3× the EXPANDING post-entry median and an
    adverse mark). Graded with `ARM O`, never alone.
- `ARM P` (arm) <a id="exit_drawdown-arm-p"></a> — Partial scale-out: half
  the contracts at the shipped pt, half with pt=None, as two synthetic
  positions. Exact, nothing to select. Quoted in R, not dollars. One of
  `ARM P`'s owners repo-wide.
  - `ARM P/half` (sub-arm) — the printed cell for this arm, graded with
    `ARM P`, never alone.
- `ARM D` (arm) <a id="exit_drawdown-arm-d"></a> — SECONDARY drawdown
  THROTTLE (sizing, not exit): half budget while marked equity is ≥ d
  below its running peak, d ∈ {0.05, 0.10}. Can never ship from this
  study; has its own "affected" definition for G0.
  - `ARM D/throttle` (sub-arm) — the printed cell for this arm, graded
    with `ARM D`, never alone.

### ③ Structure — which wrapper

#### `bear_rewrap`

_Module `f3_structure/bear_rewrap.py`_

- `ARM P` (arm) <a id="bear_rewrap-arm-p"></a> — Portfolio contribution —
  P1 worst-decile, P2 correlation. The merge this arm validated is what
  `financed_spread` and `account_sim` cite. One of `ARM P`'s eight owners
  repo-wide.
  - `P1` `P2` (sub-arm) — `ARM P`'s own two halves (worst-decile,
    correlation), graded together with their parent, never alone. Not to be
    confused with `hedge_structure`'s own `P1` below, which is unrelated.
- `ARM W` (arm) — The wrapper, replayed on the shipped production exit.

#### `financed_spread`

_Registered in [`pre-registrations/f3_structure/financed_spread.md`](pre-registrations/f3_structure/financed_spread.md)_

- `F0` `F1` `F2` `F3` `F4` (cell) — Financing structures. `F0` strike-aligned
  control (machinery pilot, runs first); `F1` opposite-delta credit spread;
  `F2` naked short leg; `F3` same-direction financed vertical; `F4`
  diagonal financing (amendment 1, 2026-08-19). `F1`/`F2` COLLIDE with
  `account_sim`'s unrelated 1-contract-floor `F1`/`F2` below.

#### `ladder_overlay`

_Registered in [`pre-registrations/f3_structure/ladder_overlay.md`](pre-registrations/f3_structure/ladder_overlay.md) · module `f3_structure/ladder_overlay.py` · engine `lib/overlay_campaign.py` · targets `lib/ladder_targets.py`_

Wraps a book `bull_call_spread` core in a rolled short-call ladder, on the
same core rows and dates as `financed_spread`; two cells replace the core
with a naked put instead. Run on both eras and **closed 2026-09-16**: every
graded cell `NULL` on v4, six `NULL` and four `UNDERPOWERED` on v3
([record](study-results/f3_structure/ladder_overlay.md),
[`next-steps.md` §2.13](next-steps.md#s2-13)).

- `L-BASE` `L-F4` `L-T0` `L-GAP` `L-RUN` `L-T0-TEF` `L-GAP-TEF` `L-RUN-TEF` (cell) —
  the 8 PRIMARY ladder cells, all |Δ| 0.20 calls, `BHOLD` breach.
  The core alone (`TNEVER`) is `L-BASE`, the baseline every other cell's ΔR
  pairs against — never a candidate itself. Three cells vary the trigger,
  rolling (`R1`): `L-T0`, `L-GAP`, `L-RUN`. The `-TEF` cells repeat those
  three with the profit target dropped (`X-TEF` core exit). One cell is the
  `G1b` replication anchor and not a candidate: `L-F4` reproduces
  `financed_spread` [`ARM F4`](#financed_spread)-d20-hold's mark series
  exactly, a machinery check and not a new arm on F4's ground.
- `N-CORE` `N-ROLL` (cell) — the 2 naked-put cells; both REPLACE the core
  rather than wrap it. `N-CORE` sells a put at the core's own long strike
  and expiry (`T0`/`R0`). `N-ROLL` rolls a |Δ| 0.30 put on the same slot
  schedule as the ladder cells (`T0`/`R1`). Both UNBOUNDED below the
  strike; `G3` carries a margin census, never a criterion.
- `S-D30` `S-BBUY` `S-BUP` `S-XEXP` `S-GAP103` `S-DTE60` `S-MODEL` (cell) —
  7 SENSITIVITY cells, printed with n, never a criterion. Delta widens at
  `S-D30`: |Δ| 0.30 against a PRIMARY of 0.20. Breach policy varies at
  `S-BBUY`/`S-BUP`: buy back, or buy back and re-sell. Hold period changes
  at `S-XEXP`: the 120-day path cap instead of §5. Trigger tightens at
  `S-GAP103`: the `TGAP` level moves to 1.03× from 1.015×. DTE floor
  applies at `S-DTE60`: the `T0` cell restricts to cores ≥60 DTE. Score
  weight sweeps at `S-MODEL`: the `[MODEL]` tier (below) runs at ×{1.00,
  0.75, 1.25}.
- `T0` `TGAP` `TRUN` `TNEVER` (axis) — the trigger a tranche is sold on: at
  entry, on a gap-up (open ≥1.015× prior close), on a sustained rise (3
  consecutive higher closes, close ≥1.04× entry close), or never.
- `R0` `R1` (axis) — roll policy: one tranche only, or roll each slot as it
  expires.
- `BHOLD` `BBUY` `BUP` (axis) — breach policy while a tranche is live: do
  nothing, buy back at that close's mark, or buy back and sell the next
  expiry's target-delta strike.
- `X-SHIP` `X-TEF` `X-EXP` (axis) — core exit profile: the shipped §5 debit
  profile, §5 with no profit target, or hold to the 120-day path cap
  (sensitivity only).
- `G0` (gate) — power floor: <25 dates OR <60 rows → UNDERPOWERED, no
  criterion evaluated.
- `G1` (gate) — `reconstructs()` on every candidate core; failures excluded
  and counted by reason.
- `G1b` (gate) — the F4 identity check: `L-F4`'s per-day mark series must
  equal `financed_spread` [`ARM F4`](#financed_spread)-d20-hold's to $0.01
  per day on shared rows (`overlay_campaign.f4_identity`). Proves the
  campaign engine is a SUPERSET of F4's single-tranche simulator, not a
  second one; a mismatch fails the run.
- `G2` (gate) — clamp attribution: every ladder cell must be 100%
  unclamped on days with a live tranche, clamped on core-only days.
- `G3` (gate) — sizing and margin census; the naked-put cells' reg-T margin
  proxy prints here, never as a criterion.
- `G4` (gate) — breach census: tranches sold, share breached, the
  `settle_mark`/`settle_intrinsic` split, breach cost in R, share of exits
  taken by `dollar_stop`. Criterion 8 is read against this census.
- `E1` `E2` `E3` (gate) — exposure reads printed alongside ΔR for every
  PRIMARY and naked-put cell, re-checked as gates in the bar for a
  candidate. Entry geometry is `E1`: Δ(net delta) at entry must go more
  negative. Vega structure is `E2`: Δ(net vega), since every ladder cell is
  structurally short vega. Sleeve correlation is `E3`: the cell's mean R
  against the deployed top-3 sleeve's mean R (≥8 shared dates required);
  positive = **RE-WRAP** regardless of ΔR. COLLIDES with
  `exit_from_text`'s own [`E1`/`E2`/`E3` above](#exit_from_text)
  (invalidation-stop / entry-filter / time-exit arms) — unrelated; qualify
  every citation with its study.
- **BREACH-DOMINATED** / **AWAITING SCRAPE** (verdict) — two tokens this
  study adds to the verdict grammar ([glossary.md](glossary.md) §9).
  BREACH-DOMINATED: criteria 1–7 pass and criterion 8 flips sign — the
  campaign's edge is a tail it never paid for. AWAITING SCRAPE: the
  contracts a cell needs are not yet cached; the run exits 0, prints the
  census, and evaluates no criterion.

#### `index_vrp`

_Registered in [`pre-registrations/f3_structure/index_vrp.md`](pre-registrations/f3_structure/index_vrp.md) · module `f3_structure/index_vrp.py`_

Accepted by default 2026-10-12. A monthly short-vol sleeve on real cached
quotes, held to expiry, read against the deployed book's daily marks. Every
label is local to this study. `M1`–`M3` are not `index_bear_hedge`'s.

- `ARM S` (descriptive cut) — Short ATM straddle. Undefined risk, so no
  verdict.
- `ARM C` (arm) — Short [iron condor](glossary.md#iron-condor), shorts at
  |delta| 0.16, wings 3% of spot out. Graded on SPY at mid.
- `M1` (descriptive cut) — The [VRP](glossary.md#vrp) per underlying and
  VIX tercile, in price and vol form. Prints `PREMIUM` or `NO-PREMIUM`.
- `M2` (descriptive cut) — Arm P&L with MFE and MAE, worst five cycles.
- `M3` (criterion) — The tail overlap with the book, read by `T1`–`T5`.
- `T1` (criterion) — Mean sleeve P&L on the book's worst 5% of sessions.
- `T2` (criterion) — Book and sleeve P&L summed over each stress window.
- `T3` `T4` `T5` (descriptive cut) — Correlation, drawdown with bands, and
  the O2 total-loss overlay. `T4` enters `DIVERSIFIES` only.
- `W1` (descriptive cut) — The 2022 bear. No book, so a beta proxy only.
- `W2` `W3` `W4` (population scope) — Aug 2024, Mar–Apr 2025, Feb–Apr 2026,
  the graded windows.
- Secondary reads (population scope) — GLD condor, natural fill, 0.30
  delta, stored book, v3, and T1 blocks 5 and 20. Each prints a token.
- `LOSES-TOGETHER` `DIVERSIFIES` `NO-TAIL-LINK` (prose) — The verdict words.

#### `earnings_vol`

_Registered in [`pre-registrations/f3_structure/earnings_vol.md`](pre-registrations/f3_structure/earnings_vol.md) · module `f3_structure/earnings_vol.py`_

Accepted by default 2026-10-12, before its fetch and first run. Both
structures enter at the close of session E − 5 and exit at the close of E.
Every label is local to this study. `G1` is not `account_sim`'s.

- `ARM S` (arm) — Long ATM straddle on the front expiry. Graded at mid.
- `ARM K` (arm) — Long ATM [double calendar](glossary.md#double-calendar):
  sell the front call and put, buy the back call and put. Graded at mid.
- `M1` (criterion) — Mean return per arm, with a CI95 clustered by
  earnings season. Median, win rate, PF, MFE and MAE print beside it.
- Halves (criterion) — 2024-Q1 → 2025-Q2 and 2025-Q3 → 2026-Q3, split by
  report date. Both means must be above zero.
- Leave-one-season-out and per name (descriptive cut) — Printed, no
  verdict.
- `G1` (gate) — Correlation of the sleeve's daily P&L with the deployed
  book's. Passes at ≤ 0; the ≤ 0.10 bar prints beside it.
- Secondary reads (population scope) — Natural fill, unknown-session
  events as `amc`, the run-up exit at E − 1, and the 0.10 gate. Each
  prints a token.
- PBO (descriptive cut) — 2 arms × 2 fills × 2 exits, context only.
- `EDGE` `RE-WRAP` `CONTRARY` `NULL` (prose) — The verdict words.

#### `structure_sweep`

_Registered in [`pre-registrations/f3_structure/structure_sweep.md`](pre-registrations/f3_structure/structure_sweep.md) · module `f3_structure/structure_sweep.py`_

Accepted by default 2026-10-22, before the study was built or run. Every arm
trades the same 2026 `real` rows; only the wrapper changes. Every label is
local to this study. `ARM P` is one of eight owners of that label, and `ARM F` is not
`financed_spread`'s `F` cells.

- `ARM P` (control) — The play's own legs, re-priced by this study's path.
  Paired differences use it, never the stored P&L.
- `ARM F` (arm) — The same legs with every quantity negated.
- `ARM T` (arm) — A vertical with calls swapped for puts, or puts for calls,
  at the same strikes and direction. Verticals only.
- `ARM C` (arm) — Short [iron condor](glossary.md#iron-condor), shorts at
  |delta| 0.16, wings 3% of spot out.
- `ARM B` (arm) — Short iron butterfly, shorts at the strike nearest spot,
  wings 3% of spot out.
- `ARM D` (arm) — Long ATM straddle, at `ARM B`'s strike.
- `ARM G` (arm) — Long strangle, at `ARM C`'s short strikes.
- `ARM K` (arm) — Long ATM call calendar: sell the play's expiry, buy the
  nearest cached expiry at least 14 days later.
- `ARM S` (descriptive cut) — Short strangle. No defined max loss, so it is
  printed and never graded.
- `S1` `S2` (population scope) — S1 is the primary sample, priced from
  cache files fetched by the split instant. S2 is the replication: rows an
  arm could not price in S1, priced on the full cache. The split instant is
  in the registration.
- `G-REPRO` (gate) — Refuses with exit 3 if more than 10% of rows fail
  `ARM P`'s reproduction of the stored P&L.
- `G-THIN` (gate) — An arm with fewer than 30 rows or 15 signal dates in S1
  prints `THIN` and leaves the Holm family.
- Paired difference (criterion) — Mean of R(arm) minus R(`ARM P`), CI95
  clustered by date, Holm across the seven graded arms at 0.05.
- PBO (descriptive cut) — Over the date by arm matrix of mean R, on S1.
  A `CANDIDATE` needs it below 0.5.
- Cuts by `price_vector`, H1 against H2, mechanical direction, `tweak` rows
  and v3 (descriptive cut) — Printed, never graded.
- `CANDIDATE` `S1-ONLY` `LOSES-TO-PLAY` `NULL` `THIN` (prose) — The per-arm
  verdict words.
- `CANDIDATE-FOUND` `WIDE-NET-NULL` (prose) — The study token.

#### `focus_structures`

_Registered in [`pre-registrations/f3_structure/focus_structures.md`](pre-registrations/f3_structure/focus_structures.md) · module `f3_structure/focus_structures.py`_

Accepted 2026-12-23. Five focus tickers, one entry a week. R is net dollars
over $1,000. Every label is local to this study.

- `ARM A` (arm) — Bull call spread, about 65 days.
- `ARM B` (arm) — Bull put spread, sold, about 50 days.
- `ARM C` (arm) — PMCC: a 0.75-delta call six months or more out, against a
  sold 0.25-delta call near 35 days.
- `ARM D` (arm) — Bear put spread, about 65 days.
- `ARM E` (arm) — Long call plus bear put spread.
- `ARM F` (arm) — Long put plus bull call spread.
- `T1` (arm) — Shares: long above the 50-day average and short below it, less
  a constant position of the same average size.
- `T2` (arm) — Shares: the short side of `T1` alone.
- theta (criterion) — Hedged P&L per trade in R, against delta-matched shares.
- `GE` `GA` `GS` `GC` `GC-SKEW` `GP` `GN` (gate) — As tabled in the registration.
- `FORWARD` (population scope) — The first 52 signal weeks from 2026-12-28.

#### `vol_expansion_long_vol`

_Registered in [`pre-registrations/f3_structure/vol_expansion_long_vol.md`](pre-registrations/f3_structure/vol_expansion_long_vol.md) · module `f3_structure/vol_expansion_long_vol.py`_

Accepted on the defaults 2026-11-27. Each structure opens at the close after
a SPY `E-VOL` onset and closes five sessions later. The unit is
[R](glossary.md#r), net P&L over the most the unit can lose at expiry. Every
label is local to this study.

- `ARM S` (arm) — Long ATM straddle, monthly near 30 DTE. Not `index_vrp`'s
  or `earnings_vol`'s `ARM S`.
- `ARM BC` (arm) — Call backspread: short 1 ATM call, long 2 calls near
  spot × 1.05.
- `ARM BP` (arm) — Put backspread: short 1 ATM put, long 2 puts near
  spot × 0.95.
- `ARM C` (control) — The same three structures on calm ISO weeks, columns
  `C-S`, `C-BC` and `C-BP`. Not any other study's `ARM C`.
- 12 cells (cell) — Structure × hold × expiry, as tabled in the
  registration. The PBO grid. Printed only.
- `FORWARD` (population scope) — The three arms on onsets from 2026-11-27.
- `C0` `C1` `C2` `C3` `C4` (gate) — Power, sign, leave-one-month-out,
  sell-off windows cut, PBO. Unrelated to `ARM C`.
- `GE` `GL` `GX` `GC` (gate) — Inputs, label agreement, no lookahead, the
  cut.
- `LONG-VOL-PAYS` `PAYS-NOT-SIGNAL` `CONTRARY` (prose) — Verdict words.
  `NULL` and `UNDERPOWERED` complete the set.

#### `spy_put_write`

_Registered in [`pre-registrations/f3_structure/spy_put_write.md`](pre-registrations/f3_structure/spy_put_write.md) · module `f3_structure/spy_put_write.py`_

Accepted by the operator 2026-11-27. A SPY put credit spread sold every week
on cached quotes, graded against zero and against SPY's beta. Every label is
local to this study.

- `ARM Z` (arm) — The primary cell's mean net R per monthly expiry cycle,
  against zero. The primary is short at spot, width 10% of spot, held to
  expiry.
- `ARM H` (control) — SPY held as shares, beta-matched. Graded by the
  monthly Jensen alpha of the primary's marked account on SPY's return. Not
  `mechanical_baseline`'s `ARM H`, though it copies that basis.
- 12 cells (cell) — Short strike × width × exit. The other eleven print
  their own `ARM Z` and `ARM H` tokens and feed PBO. No verdict.
- `$1,000 stop` (descriptive cut) — The primary's line with the operator's
  stop applied.
- `C0a` `C0b` (gate) — Coverage from the census, and power once priced.
- `C1` `C2` `C3` `C4` (criterion) — Sign, leave-one-year-out, stress windows
  out, PBO.
- `W1` `W2` `W3` `W4` (population scope) — `index_vrp`'s stress windows.
- `FORWARD` (population scope) — The primary on signal weeks from
  2026-11-27.
- `PUT-WRITE-ALPHA` `BETA-ONLY` `LOSES` `PBO-VETO` (prose) — Study verdict
  words, beside `NULL`, `UNCOVERED` and `UNDERPOWERED`.

### ④ Deployment — can I run it

#### `account_sim`

_Registered in [`pre-registrations/f4_deployment/account_sim.md`](pre-registrations/f4_deployment/account_sim.md) · module `f4_deployment/account_sim.py`_

- `ARM D` (arm) — Downsize on admission failure (vs `ARM R` reject) — take
  the largest contract count that still fits.
- `ARM H` (arm) — The shipped bear hedge sleeve — 1/day, `|delta|`
  descending, ≤ ½ size.
- `ARM R` (arm) — Reject on admission failure (vs `ARM D` downsize) — drop
  a candidate a cap would breach.
- `F1` `F2` (cell) — COLLIDES with `financed_spread`'s F1/F2 above and means
  something unrelated: the 1-contract-floor question. `F1` takes a
  position at 1 contract even when its max loss exceeds budget (production
  behaviour, the headline cell). `F2` refuses it.
- `--compounding` `--live-select` `--structure-universe` (run) — CLI
  arms — alternative RUNS of one study, not separate questions. Each
  writes its own report/CSV stem ([`glossary.md`](glossary.md) §7).
- `--ticker-cap` (run) — The per-ticker cap CONFORMANCE read (operator
  ruling 2026-10-06), not a new edge arm. The per-position cap binds on a
  ticker's signed open total, as production does. Own report/CSV stem.
- `ticker_delta` (prose) — The census bucket `--ticker-cap` refuses into: the
  candidate fits the cap alone but not on top of its ticker's open positions.

#### `narrow_to_fit`

_Registered in [`pre-registrations/f4_deployment/narrow_to_fit.md`](pre-registrations/f4_deployment/narrow_to_fit.md)_

Registered 2026-10-01. The study asks whether narrowing an unaffordable
spread until it fits beats refusing it. Every cell runs under `account_sim`
`ARM R`; the headline is `F3` at the $1,000 budget.

- `F1` `F2` (control) — `account_sim`'s floor cells, re-run here at $500
  and $1,000. Same meaning as in `account_sim`.
- `F3` (cell) — Narrow-to-fit: keep the anchor leg and expiry, move the other
  leg inward to the widest listed strike that fits the budget; refuse if none
  does. The headline at $1,000 graded `NULL`; the secondary at $500 graded
  `NARROW-FEASIBLE` (2026-10-07).
- `F4` (cell) — Take the floor at the $500 budget with a $1,000 dollar stop.
  Isolates the stop effect from the size effect. COLLIDES with
  `financed_spread`'s `F4`, which is unrelated.
- `F3 + 20% net floor` (cell) — Declared secondary: F3 with one more refusal: a
  narrowed debit spread whose net debit is under 20% of its width goes to
  `narrow_no_fit`, reason `below_net_floor`. Credit spreads are never
  floored. Prints beside F3 at $1,000 and $500 and never moves a verdict
  (resolved at build 2026-10-09). Both lines graded as F3 did on the seen
  book.
- `GN0` `GN5` (gate) — The two gates that print rather than exit. GN0 is
  power: the narrowed subset needs 25 dates and 60 positions. GN5 is
  coverage: more than 10% of over-budget picks ending `narrow_unpriced`
  prints AWAITING SCRAPE.
- `GN1` `GN2` `GN3` `GN4` (gate) — Identities that exit non-zero. GN1:
  forced-refuse F3 is F2. GN2: F4 with a $500 stop is F1. GN3: the builder
  reproduces stored rows. GN4: the strike choice ignores data after the entry
  day.
- `GN6` (gate) — Nothing new and nothing hardcoded: no annualised figure,
  Sharpe or time-to-recover.
- `Q1` `N1` `N2` `N3` (criterion) — Is the headline cell feasible: FEASIBLE
  on both cap cells, a median bootstrap maxDD of 25% or less, and shallower
  inside every 10% drawdown window of `(R, F1, $500)`.
- `Q2` `N4` `N5` (criterion) — Do the narrowed picks earn: a meanR CI above
  zero, kept on both window cuts and in every year with 10 or more picks.
- `narrow_no_fit` `narrow_tier_break` `narrow_unpriced` (prose) — The census
  buckets F3 refuses into. `unproven` is a reason inside `narrow_unpriced`;
  `below_net_floor` is a reason inside `narrow_no_fit`, on the floored line
  only.

#### `trend_overlay`

_Registered in [`pre-registrations/f4_deployment/trend_overlay.md`](pre-registrations/f4_deployment/trend_overlay.md)_

Accepted by default 2026-11-21. A slow trend rule used as an exposure switch,
scored on drawdown rather than on forecast.

- `LONG` (control) — the 1× long index position, never switched.
- `T-10M` (arm) — headline. Cash while the `^GSPC` month-end close is below its
  10-month SMA (Faber 2007). Graded in discovery and in holdout.
- `T-200D` (arm) — the 200-day SMA, daily. Printed, not graded.
- `T-12M` (arm) — the 12-month momentum sign, month-end. Printed, not graded.
- `B-CONTROL` (control) — the `account_sim` book at its net cap of 2.50.
- `B-SWITCH` (arm) — the same book, net cap 1.00 on entries while `T-10M` is
  OUT. Secondary, in-sample.
- `FORWARD` (population scope) — `T-10M` against `LONG` from 2026-11-21,
  sunset 2029-11-21.

#### `ruin_bound`

_Registered in [`pre-registrations/f4_deployment/ruin_bound.md`](pre-registrations/f4_deployment/ruin_bound.md)_

Accepted by default 2026-10-09. The study asks which cap cell and guardrail
earns the most while P(ruin) and the p95/p99 marked drawdown stay under fixed
bounds. It resamples the account walk in blocks. Every configuration runs
under `account_sim` `ARM R`.

- `N100-F1` `N150-F1` `N250-F1` `N100-F2` `N150-F2` `N250-F2` (arm) — The six
  cap cells. The net cap is 1.00, 1.50 or 2.50 × equity. The per-position cap
  is 0.25. Each is crossed with `account_sim`'s `F1` (take the one-contract
  floor) or `F2` (refuse it).
- `G-none` `G-M` `G-K` `G-C` (arm) — Guardrails. G-M refuses a pick that
  lifts reserved capital past 0.50 × marked equity. G-K stops new entries
  once equity is 25% below its peak. G-C pauses entries for 5 sessions after
  a 5% down day.
- `O0` `O1` `O2` `O3` (arm) — Overlays. O0 none; O1 a 10% gap on long delta
  at the path's peak reserve; O2 every open position at max loss there; O3
  resampling only signal sessions.
- `R0` `R1` `R2` `R3` `R4` `R5` (gate) — Era, cost coverage, identity with `simulate()`, the
  ledger, outcome blindness, and the overlay order.
- `B1` `B2` `B3` `B4` `B5` `B6` (criterion) — The bounds. P(ruin) is at most 1% under `O0` and
  5% under `O1` and `O3`. The marked drawdown is at most 30% at `p95` and 45%
  at `p99`. The `O2` loss at `p99` is at most 60%. `account_sim`'s A1 must
  also hold. Every bound must hold at every readable block length, on both
  populations.
- `S` (prose) — The safest eligible configuration, the one with the lowest
  p95 drawdown. A riskier one displaces it only on a per-date dollar CI above
  zero.
- `HEADLINE` `DECLARED SECONDARY` (prose) — The $500 and the $1,000
  budget-and-stop runs. Each prints its own verdict.

#### `position_cap_replay`

_Registered in [`pre-registrations/f4_deployment/position_cap_replay.md`](pre-registrations/f4_deployment/position_cap_replay.md)_

Accepted by default 2026-12-24, as a one-off fourth arm on this era. The study
replays the book under the deploy card's open-position cap on a $13,000
account, with a $1,000 budget and stop. It asks whether that account stays
inside `ruin_bound`'s bounds. It reads signal dates before 2026-08-12.

- `C3` (arm) — The graded line. At most three open positions, one per ticker,
  the card's first three picks, no reserve promoted. `F1`, no delta caps.
- `NOCAP` `C2` `C1` `C3-TIGHT` (arm) — Context lines, printed and never
  graded. No cap; a cap of two; a cap of one; and `C3` with `F2` and the 0.25
  and 2.50 delta caps as refusals.
- `O0` `O1` `O2` `O3` (arm) — `ruin_bound`'s overlays, unchanged.
- `R0` `P1` `R1` `R2` `R3` `R4` `R5` `R6` `C1` (gate) — Era; no pending row in
  the sample; cost coverage; identity with `simulate()`; the ledger; outcome
  blindness; the overlay order; the cap held on every path; the calibration
  ran.
- `B1` `B2` `B3` `B4` `B5` (criterion) — `ruin_bound`'s bounds, unchanged, on
  $13,000. Each must hold at every readable block length, on both populations.
- `ENTRY SIZE ONLY` `NOT RELIABLE` (prose) — Verdict suffixes. The first
  marks a failure of B5 alone. The second marks a verdict whose error rate on
  simulated books is above 20% or was not measured.

#### `pbo_ledger`

_Not registered: an operator request of 2026-10-06. Module
[`f4_deployment/pbo_ledger.py`](../scripts/backtest_study/f4_deployment/pbo_ledger.py)._

The study re-runs the configurations on the feasibility plan's trial ledger
and asks how likely the best-looking one was luck. It adds no arm. Its labels
are the selection metrics and one gate.

- `total` `maxdd` `meanR` `bar` (descriptive cut) — The four selection
  metrics PBO is computed under: total return on starting capital, shallowest
  max drawdown, mean R per position, and the 25% drawdown bar first, then
  total return.
- `RF2_250` `RF2_150` (control) — `account_sim` (R, F2) at $500 on the 2.50
  and 1.50 net cap cells. The report follows their ranks in and out of sample.
- `F3LO_150` `F3LO_250` `F3HI_150` `F3HI_250` (control) — `narrow_to_fit`'s
  F3 cells, (R, F3) at $500 and $1,000 on the two net cap cells. Added
  2026-10-07 as a third configuration set, so PBO is printed before and
  after them. The report follows the two $500 cells' ranks.
- `GP1` (gate) — Each configuration's series reproduces `account_sim`'s own
  total dollars and A3 drawdown for that simulation, or the run exits 1.
- `PBO` `lambda` (prose) — The probability of backtest overfitting and the
  per-combination logit it is counted from (Bailey, Borwein, López de Prado
  and Zhu, 2017).

#### `portfolio_delta`

_Registered in [`pre-registrations/f4_deployment/portfolio_delta.md`](pre-registrations/f4_deployment/portfolio_delta.md)_

- `ARM B` (arm) — Net-delta ceiling band, tested at 1.0×, 1.5× and 2.0×
  equity. Also tested at 2.5× equity and unlimited (∞).
- `ARM D` (arm) — Dose-response (DESCRIPTIVE PRIMARY) — mean R by the open
  book's delta at entry.
- `ARM H*` (arm) — Delta-TARGETED hedge-sleeve resizing — adjacent to
  `account_sim`'s hedge sleeve above, NOT the same arm.
- `ARM N` (arm) — The random null band — 200 seeded random admissions.
  COLLIDES with `concurrency_correlation`'s own `ARM N` below — same role,
  different study.

#### `refuse_floor_forward`

_Registered in [`pre-registrations/f4_deployment/refuse_floor_forward.md`](pre-registrations/f4_deployment/refuse_floor_forward.md)_

Registered 2026-10-07. It grades two registered cells on signal dates from
2026-10-08 onward only, through a
[confidence sequence](glossary.md#confidence-sequence) read on every suite run.
Every cell runs under `account_sim` `ARM R`. It adds no arm.

- `(R, F2, $500)` (cell) — `account_sim`'s F2: refuse a pick whose one
  contract is over the $500 budget. Graded on both cap cells, its own verdict
  line.
- `(R, F3, $500)` (cell) — `narrow_to_fit`'s F3 at $500: narrow such a pick
  to the widest listed spread that fits, refuse if none does. Graded on both
  cap cells, its own verdict line.
- `(R, F3, $500) + 20% net floor` (cell) — Declared secondary: F3 with
  `narrow_to_fit`'s net floor. Sequenced and given a verdict line like a
  graded cell, at the same α but outside the four-sequence family. It never
  moves F3's line (resolved at build 2026-10-09). Code key `F3_FL`.
- `(R, F1, $500)` `(R, F2, $1,000)` (control) — Printed, not graded. F1 is
  `account_sim`'s headline and the FWT comparator.
- `FORWARD-CONFIRMED` `FORWARD-REFUTED` `STILL-OPEN` (prose) — The verdict
  tokens, with `AWAITING SCRAPE` (F3 only) and `CS EMPTY`. Each graded cell's
  line is the worse of its two cap cells.
- `FW2` `FW3` `FW4` (gate) — FW2: no forward sequence holds a date before
  2026-10-08, and the seen-book block holds none after. FW3: nothing
  hardcoded. FW4: the previous look's interval is reproduced unless a changed
  value explains it.
- `GN5` (gate) — `narrow_to_fit`'s coverage gate, applied per look to the
  forward F3 cell. It prints `AWAITING SCRAPE` for that look only.
- `A2-reg` `A2-all` `A2-cap` (descriptive cut) — Printed context: the cell's
  dollars against B2 on its own dates, on all B2 dates, and against B2 run
  with the cell's own floor rule.
- `FW5` `FWD` `FWT` (descriptive cut) — Printed context. FW5: A2-reg with each
  forward month dropped. FWD: median block-bootstrap maxDD. FWT: the cell's
  deepest drawdown inside each 10% drawdown of `(R, F1, $500)`.

#### `selection_order`

_Registered in [`pre-registrations/f4_deployment/selection_order.md`](pre-registrations/f4_deployment/selection_order.md)_

- `O0` `O1` `O1b` `O2` `O3` `O4` (arm) — Ordering arms. `O0` = production
  `ladder_rank` baseline; `O1` delta-notional ascending; `O2` reserved-$
  per unit delta-notional descending; `O3` `|delta|` descending; `O1b`
  tier-blind across A∪B; `O4` = the seeded random null band that decides
  the meaning of the others.

### ⑤ Hedging — what protects the book

<a id="bear_deploy"></a>
#### `hedge_sizing`

_Was `bear_deploy` until 2026-09-08; renamed after the question it answers, labels unchanged._

_Registered in [`pre-registrations/f5_hedging/hedge_sizing.md`](pre-registrations/f5_hedging/hedge_sizing.md) · module `f5_hedging/hedge_sizing.py`_

- `D1` `D2` `D3` `D4` `D5` (criterion) — Deployment criteria, NOT `ARM D` —
  `D1` is joint selection × exit, and the four that follow it. Mirrored by
  `hedge_structure`'s `H1`–`H5` above.

<a id="calendar_hedge"></a>
#### `hedge_structure`

_Was `calendar_hedge` until 2026-09-08; renamed after the question it answers, labels unchanged._

_Registered in [`pre-registrations/f5_hedging/hedge_structure.md`](pre-registrations/f5_hedging/hedge_structure.md) · module `f5_hedging/hedge_structure.py`_

- `ARM H` (arm) <a id="hedge_structure-arm-h"></a> — The hedge programme
  (`hedge_structure`'s own `P1` sleeve, below) — runs first; `ARM S` runs
  only behind it. This study also uses `H0`–`H5` as criteria (below); the
  two are unrelated despite the shared letter.
- `ARM S` (arm) <a id="hedge_structure-arm-s"></a> — Structure sweep of
  untried wrappers. Runs only AFTER `ARM H` prints; nothing in it can ship
  on its own. COLLIDES with `bear_giveback`'s own `ARM S` above — unrelated.
  - `S1` `S2` `S3` `S6` (sub-arm) — `S1` put mirror, `S2` short-near-put,
    `S3` short-pulled-up bear vertical, `S6` bull-put + bear-call wings.
    Graded together with `ARM S`, never alone.
- `H0` `H0b` `H1` `H2` `H3` `H4` `H5` (criterion) — criteria, not
  hypotheses and not `ARM H`: `H0` FILL, `H0b` FRESHNESS, `H1`–`H5`
  mirroring `hedge_sizing`'s `D1`–`D5` (below). COLLIDES in letter only with
  `macro_event_study`'s `H1`–`H4` hypotheses above — unrelated forms.
- `P1` (sub-arm) — this study's own hedge sleeve itself, NOT `bear_rewrap`'s
  `P1`/`P2` above (which are that study's `ARM P` halves) — same letter,
  unrelated meaning.

<a id="hedge_exposure"></a>
#### `hedge_portfolio`

_Was `hedge_exposure` until 2026-09-08; renamed after the question it answers, labels unchanged._

_Registered in [`pre-registrations/f5_hedging/hedge_portfolio.md`](pre-registrations/f5_hedging/hedge_portfolio.md) · module `f5_hedging/hedge_portfolio.py`_

**The module carries a second arm since 2026-09-07.** `--admitted` runs the same
question on the ADMITTED book, and its labels are indexed separately under
[`hedge_concentration`](#hedge_concentration), which is the study it was merged
from. The labels below are the WHOLE-BOOK arm's. Six tokens are spelled the same
in both and mean the same role over a different population, so always say which
arm. This `--admitted` run is a population scope: the same design read on the
ADMITTED book, not a second question ([Object types](#object-types)).

Grid: 3 τ × 3 f = 9 cells per arm, fixed at registration and never expanded.
`ARM C` here is NOT `concurrency_correlation`'s `ARM C` (a concurrency
ceiling) and `ARM N` is the third `ARM N` in this family — same random-null
role, different study.

- `ARM M` (arm) — MEASUREMENT. The same unhedged book on both equity curves,
  mark-to-market (from `daily_pnl_csv`) versus realized-on-close
  (`account_sim.equity_curve`). Runs first and gates nothing. It is not
  power-gated, so it is readable when the hedge cells are not: on the
  population the operator ratified 2026-08-31 it carries the study's
  **MEASUREMENT-ONLY** verdict — the two curves differ materially while no
  hedge cell clears the bar. Every hedge CELL is UNDERPOWERED there, so the
  mechanism question is **UNDERPOWERED** and no direction is quoted from any
  of them. See `research/pre-registrations/f5_hedging/hedge_portfolio.md`
  §Population and basis (RATIFICATION consolidated there 2026-09-02).
- `ARM C` (arm) — Concentration-gated proxy put: hedge while the largest
  cluster's share of book gross delta notional is ≥ τ, tested at 0.30, 0.35
  and 0.40. Sizing is f, tested at 0.25, 0.50 and 1.00 of a standard
  position's risk. Carries no prose.
- `ARM CS` (arm) — `ARM C` plus the analysis prose's `hedge-pressure ≥ 50`.
  PROSE-CONDITIONED; a date with no parse is NO SIGNAL.
- `ARM P` (arm) <a id="hedge_portfolio-arm-p"></a> — The prose-free
  counterpart on exactly `ARM CS`'s session set. Written `**ARM P**` in
  `lib/hedge_instrument.py`, so the emphasis markers travel with the
  token: `P**` is this same arm. One of `ARM P`'s eight owners repo-wide.
- `ARM N` (arm) — Random-admission null, 200 seeds, matched on episode COUNT,
  episode LENGTHS and PROXY mix. An arm must beat its 95th percentile, not
  merely beat the unhedged book. COLLIDES with `portfolio_delta`'s and
  `concurrency_correlation`'s own `ARM N` — same role, different study.
- `ARM B` (arm) — Instrument comparison: the book's own bear row instead of the
  put. It cannot remove the §4 sleeve, which is operator policy.
- `ARM R` (arm) — Always-fillable reference: a delta-equivalent SHORT in the
  proxy underlying. Clause 7's control — a put arm that merely matches it is
  A RESTATEMENT OF DELTA REDUCTION. NOT `account_sim`'s `ARM R` (reject on
  admission failure). Written `**ARM R**` in `lib/hedge_instrument.py`, so
  `R**` is this same arm.
- `ARM RF` (arm) — Not pre-registered: `ARM R`'s fill-INDEPENDENT floor, sized
  off fraction f of the concentrated cluster's own signed delta notional rather
  than off `ARM C`'s put. It exists because the registration's `ARM R` is
  delta-matched to a put and so depends on the option cache it was introduced
  to be free of. Reference only; no verdict is read from it.

#### `hedge_timing`

_Registered in [`pre-registrations/f5_hedging/hedge_timing.md`](pre-registrations/f5_hedging/hedge_timing.md) · module `f5_hedging/hedge_timing.py`_

Each arm is run once per TRIGGER FAMILY and printed suffixed with it —
`ARM H1-CHOP`, `ARM H1-GAP`, `ARM H1-DECLINE`, and likewise for `H2`/`H3`/`H4`.
The bare `H0`–`H4` below are the arms themselves; the suffix names which
trigger the arm was run on, not a different question. Not `hedge_structure`'s
`H0`–`H5` (criteria), and not `macro_event_study`'s `H1`–`H4` (hypotheses).

- `ARM H0` (arm) <a id="hedge_timing-arm-h0"></a> — POWER CENSUS. Runs
  first and returns BEFORE any outcome column is read: trigger dates,
  bear-carrying dates, bear rows, H3-paired dates, and the same four on
  non-trigger dates. Every arm below early-returns UNDERPOWERED off it
  without computing a statistic.
- `ARM H1` (arm) <a id="hedge_timing-arm-h1"></a> — Between-date separation
  of bear R, trigger vs non-trigger, date-clustered. NOT the primary: a
  date either fires or does not, so no within-date pairing exists and a
  positive is confounded with "the market fell".
  - `ARM H1-CHOP` `ARM H1-GAP` `ARM H1-DECLINE` (sub-arm) — printed once
    per trigger family, graded with `ARM H1`, never alone.
- `ARM H2` (arm) <a id="hedge_timing-arm-h2"></a> — Beta control: the SAME
  separation on the DEPLOYED LADDER. `h2_mirrors` (|H2 delta| ≥ 0.5 × |H1
  delta|, opposite-signed) turns a positive into MARKET-TIMING-PROXY.
  - `ARM H2-CHOP` `ARM H2-GAP` `ARM H2-DECLINE` (sub-arm) — printed once
    per trigger family, graded with `ARM H2`, never alone.
- `ARM H3` (arm) <a id="hedge_timing-arm-h3"></a> — **PRIMARY.** Within-date
  paired (`hedge_sizing` D4's method): date-mean bear R minus date-mean
  tier-A/B long R, headline = the DIFFERENCE of that paired mean on trigger
  vs non-trigger dates.
  - `ARM H3-CHOP` `ARM H3-GAP` `ARM H3-DECLINE` (sub-arm) — printed once
    per trigger family, graded with `ARM H3`, never alone.
- `ARM H4` (arm) <a id="hedge_timing-arm-h4"></a> — Do-nothing baseline in
  DOLLARS (the only arm that may quote `$`): sleeve policies over the
  deployed ladder's daily dollars, judged by `hedge_sizing` D3's criterion.
  - `ARM H4-CHOP` `ARM H4-GAP` `ARM H4-DECLINE` (sub-arm) — printed once
    per trigger family, graded with `ARM H4`, never alone.

#### `index_bear_hedge`

_Registered in [`pre-registrations/f5_hedging/index_bear_hedge.md`](pre-registrations/f5_hedging/index_bear_hedge.md) · module `f5_hedging/index_bear_hedge.py`_

Every label below is local to this study. `B` and `H` are not `hedge_sizing`'s criteria, and
`H-raw` is not `hedge_timing`'s `ARM H` family.

- `B` (arm) — the deployed book: top three per day from tiers A and B, minus any index
  bear. The base, never graded.
- `H` (arm) — `B` plus every index bear, one risk unit per signal date. The one graded arm.
- `H-raw` (arm) — `H` with the index bears at recorded size. Printed, and read as `RB3`.
- `H-stock` (arm) — `B` plus single-stock bears, one unit per date. Printed, and read as
  `RB5`.
- `E-DD5` (population scope) — the primary sell-off: SPY at least 5% below its
  63-session high, from that high to the lowest close.
- `E-DD8` `E-VIX25` `E-20D5` (population scope) — sensitivity definitions. None yields a
  verdict on its own.
- `M1` `M2` `M3` (criterion) — drawdown cut per episode, carry outside episodes, and the net
  with its break-even episode rate `f*`.
- `G-ERA` `G-MTM` `G-HASH` `G-CENSUS` (gate) — a failed gate refuses the run.
- `G-OPEN` (gate) — marks one episode not evaluable when over 25% of its sleeve positions
  are still open at the data end.
- `RB1` `RB2` `RB3` `RB4` `RB5` (gate) — the robustness battery. Each can veto a
  protective verdict and none can create one.
- `FORWARD VERDICT` (prose) — the headline grade, on sell-offs that start after 2026-10-09,
  floor 5 episodes.
- `FORWARD EARLY READ` (prose) — the declared secondary, floor 2 episodes. Never a verdict.

### Queued — pre-registered, no module yet

#### `concurrency_correlation`

_Registered in [`pre-registrations/f4_deployment/concurrency_correlation.md`](pre-registrations/f4_deployment/concurrency_correlation.md)_

Registered 2026-08-22; **built and first run 2026-09-04**
(`scripts/backtest_study/f4_deployment/concurrency_correlation.py`, era v4,
verdict NOISE). Every arm below is now a run arm, not a plan arm. The three
`ARM K` relations print as `K <k> / <relation>`, and on a long-only book the
`same-direction` relation is `ARM C` on a different grid — the run checks this
and excludes it from `ARM CK` rather than assuming it.

- `ARM C` (arm) — Concurrency ceiling — refuse a pick whose entry session
  already holds ≥ C open positions. Grid C is tested at 5 and 8. Also
  tested at 12 and 20.
- `ARM CK` (arm) — The conjunction of `ARM C` and `ARM K`, run only if each
  clears independently.
- `ARM D0` (descriptive cut) — Descriptive only — mean R by concurrency band
  at entry; the shape is reported, no band is adopted.
- `ARM K` (arm) — Clustering ceiling — refuse a pick when the open book
  already holds ≥ K sharing its direction (also run same-direction-and-
  sector, same-underlying); grid K ∈ {2, 3, 5}. COLLIDES with
  `hedge_concentration`'s `ARM K` (a concentration→drawdown PRECONDITION, an
  entirely different object) — qualify every citation with its study.
- `ARM N` (arm) — Null control (required) — random book-state labels
  matched on affected count; an arm inside its [p5, p95] band is NOISE
  regardless of its own CI. COLLIDES with `portfolio_delta`'s own `ARM N`
  above — same role, different study.
- `X1–X8` (criterion) — Eight ship criteria, all required for `ADOPT`.
  - The power floor, `X1`: ≥25 changed dates.
  - Paired gain, `X2`: within-date gain with a date-clustered CI clear of
    zero.
  - Beats the null, `X3`: gain above `ARM N`'s p95.
  - Era stability, `X4`: `X2` and `X3` hold on BOTH v3 and the current
    era, same sign, within 0.15 R. Settled by a `--era v3` companion run,
    since `lib/era.py` binds one run to one era.
  - Same sign, `X5`: PRIMARY and SECONDARY agree.
  - Leave-one-out, `X6`: stable by date and by ticker.
  - Survives the control, `X7`: beats the delta-notional check, else
    RESTATEMENT of `portfolio_delta`.
  - Real dollars, `X8`: quoted real+tweak only.

  Settled 2026-09-04: NOISE on both eras, no arm clears `X2`/`X3`.

#### `hedge_concentration`

_Registered 2026-08-31. The registration and the record were deleted 2026-09-08 with the module's other leftovers and are held in git at `44bbfb2`; the verdict is the DELETED row in [`study-map.md`](study-map.md#hedging)._

**These labels now print from `hedge_portfolio`'s `--admitted` arm.** The module was merged into [`hedge_portfolio`](#hedge_portfolio) and deleted on 2026-09-07; the section stays because the registration and the labels do.

Registered 2026-08-31 and first run the same day. The book is the ADMITTED
subset `account_sim` takes from `hedge_portfolio`'s ratified population. Stage 1
gates Stage 2, and on the first run it did not open it: Stage 1 is
PRECONDITION-NULL on a POWERED read, so `ARM C` / `ARM N` / `ARM R` were NOT
evaluated and no cell of the τ×f grid carries a number.

- `ARM M` (arm) — Measurement: the unhedged admitted book on both curves,
  mark-to-market versus realized-on-close. Reported every run, never a
  verdict. Same role as `hedge_portfolio`'s `ARM M`, on the admitted book.
- `ARM K` (arm) — The precondition: does a session's any-cluster
  concentration PREDICT the book's forward 20-session mark-to-market
  drawdown? Tercile contrast + Spearman ρ, block-bootstrapped. COLLIDES with
  `concurrency_correlation`'s `ARM K` (a clustering CEILING) — qualify every
  citation.
- `ARM KG` (arm) — `ARM K` re-read within terciles of gross/equity; the
  "not a gross-exposure effect in disguise" control (bar clause 4).
- `ARM KN` (arm) — `ARM K`'s time-structure null: the concentration series
  circularly shifted against the fixed drawdown series, 1,000 draws; `ARM K`
  must beat its 5th percentile.
- `ARM K10` (arm) — `ARM K` at H = 10; a disclosed sensitivity, never
  concluded from.
- `ARM C` (arm) — Stage 2 only: concentration-gated proxy put. The τ grid
  is tested at 0.45, 0.55 and 0.65. The f grid is tested at 0.25, 0.50 and
  1.00, admitted through `account_sim.admission()` in the ARM H pattern.
  Not `concurrency_correlation`'s `ARM C`. No prose arm exists in this
  study.
- `ARM N` (arm) — Stage 2 random-admission null, 200 seeds, matched on
  episode count, lengths and proxy mix. The fourth `ARM N` in this family.
- `ARM R` (arm) — Stage 2 always-fillable reference: delta-equivalent SHORT
  in the proxy underlying; clause 7's control. NOT `account_sim`'s `ARM R`.

Registered alongside `cost_sensitivity` and `mechanical_benchmark`, with no
arms of its own:
[`pre-registrations/f4_deployment/holdout_seal.md`](pre-registrations/f4_deployment/holdout_seal.md)
— a commitment to seal the live dates from 2026-09-23, accepted by default
2026-10-09, not a study. It has no module, no report and no labels to index;
the guard is in `scripts/backtest_study/lib/era.py`.

#### `programme_gate`

_Registered in [`pre-registrations/f4_deployment/programme_gate.md`](pre-registrations/f4_deployment/programme_gate.md) · no module_

Accepted by default 2026-10-13, before either input had an outcome. A
commitment, not a study: it fixes which verdicts of two registered studies
retire or keep the flow-selection layer. It changes no deployment rule.

- `PG-M` (criterion) — The P1 read: do `mechanical_benchmark`'s `ARM M1` or
  `ARM M2` clear C0–C2 on v4? Reads `BEATS`, `CONTRARY`, `DOES NOT BEAT`,
  `UNDERPOWERED`, `NOT BUILT` or `NOT READ`.
- `PG-D` (criterion) — The dip read: `dip_buy`'s verdict of record.
  `SUPPORTED` is positive; `NULL` and `CONTRARY` are negative.
- `PG-BACKSTOP` (criterion) — 2027-10-13. An input with no read by then
  counts as not positive.
- `KEEP` `RETIRE` `WAIT` `BACKSTOP` (prose) — The gate's verdict words. The
  first read that is not `WAIT` is the verdict of record.

`PG-ARMS`, `PG-UNPOWERED` and `PG-BACKSTOP` are also the parameters printed
both ways. Defaults: `M1 or M2`; an unpowered P1 counts as not beating; at the
backstop a missing read is not positive.

## Not labels

`ARM SELECTION` `ARM UNIVERSE` `ARM VERDICT` — printed report text or code
comments that read like labels but are not: `"ARM VERDICT INPUT:
UNDERPOWERED"` is a printed report line; `ARM SELECTION` marks
`account_sim`'s `--compounding` switch in a code comment; `H ARM UNIVERSE`
is a `hedge_structure` table header.

## Keeping this file honest

`tests/test_arm_index.py` fails if any `ARM <label>` token appears in a study
module or a pre-registration without a mention here — so a newly registered
arm cannot be added without landing in this index — and pins the eight `ARM P`
owners. It also refuses any label bullet whose object-type tag is missing or
falls outside the closed list under [Object types](#object-types).

What it does NOT check: the descriptions, which are the operator's own words,
same as [`study-map.md`](study-map.md)'s verdicts. It also cannot enforce
coverage of the non-`ARM` labels — gates, criteria and hypotheses have no
identifying token shape, so those bullets are hand-maintained and can go
stale; where this file disagrees with the code, the code is right.

## See also

- [`glossary.md`](glossary.md) §9 — what an ARM is, and the verdict grammar
  arms are graded under. §7 — CLI arms.
- [Object types](#object-types) — what each parenthesised tag means.
- [`pre-registrations/`](pre-registrations/) — the arms' actual definitions,
  in full, immutable.
- [`study-map.md`](study-map.md) — what each study asked and concluded.
