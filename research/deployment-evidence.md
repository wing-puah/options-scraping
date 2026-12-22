# Deployment rules — evidence

Why every rule in [`docs/deployment-rules.md`](../docs/deployment-rules.md) exists,
what it was measured on, and what would make it revert.

The card is the operator's document; this is the research record behind it. It is
a **summary of** the tuning log ([`current.md`](current.md) + [`archive/`](archive/)),
not a second source. When the two disagree, the log wins and this file is stale.

Split out of `deployment-rules.md` on 2026-08-12, when v3 tuning closed and the
rules stopped churning. Nothing was dropped in the split.

Terms are defined in [glossary.md](glossary.md); arm and gate labels in
[arm-index.md](arm-index.md).

---

## Provenance of the ladder

The ladder exists because something has to choose: the analysis emits a median
10 plays/day and live capital supports 1–3 positions.

Derived **2026-07-19** from the 607-row pooled book; **re-validated 2026-07-21
at the ≥800 gate** (762 pooled priced rows). See
[`archive/04`](archive/04-pooled-evals-and-ladder.md) §"Deployment ladder" for the
derivation and [`archive/05`](archive/05-pooled-evals-762-and-regime-labels.md)
§"≥800-GATE EVALUATION" for the re-validation.

Every rule on the card is a **≥2-snapshot-confirmed** backtest finding except
where marked PROVISIONAL.

### Validation at 762 pooled priced rows (score-free ladder)

The numbers below are for the ladder after the `score_total` membership clauses
were removed (see "Closed threads"). Tier means are **monotone in every cut** —
A > B > C > VETO never inverts:

| Cut | A | B | C | VETO |
|---|---|---|---|---|
| pooled | +0.64 | +0.28 | −0.02 | −0.39 |
| real-priced | +0.77 | +0.31 | −0.01 | −0.45 |

Pre-13c, post-13c and both time halves are monotone too.

Separation post-13c: A vs C [MWU](glossary.md#mwu) **p = .0001**, B vs C
**p < .0001**. A vs B is ordered but not separated (+0.50 vs +0.40, p = .98).
**Watch item, still open.**

Capped replay — taking only the top plays per day beats taking everything:

| Book | Rule | Result |
|---|---|---|
| post-13c | top-1/day | 76% win, +0.41 mean |
| post-13c | top-3/day | 69% win, **$30.3k from 97 rows** — vs $19.1k / 61% win for the with-score-clauses ladder on the same dates |
| 2026-07-19, 607 rows (the derivation sample) | top-1/day | +0.82 |
| 2026-07-19, 607 rows | top-3/day | +0.45, vs +0.14 take-everything; 28% of positions but **83% of book P&L** |

### Why the vetoes

Vetoed rows lost **−$21k** on the pooled book (n=96, 38% win). The vetoes are
the most reliable part of the ladder.

| Veto | Evidence |
|---|---|
| `bear_call_spread` | −0.82 mean, 17% win. Intake-vetoed since Attempt 13; 0 emissions since. An emission is a pipeline bug, not a trade. |
| Any play, regime BEAR + H-VOL | n=47, 30% win, mean −0.34, worst cell in every snapshot since 07-12. The bear arm re-confirmed it independently: bear in model H-VOL is **−$50.5k at a 9% win rate, \|MAE\|/MFE 4.01**. |
| Any credit play, regime RANGE + L-VOL | n=20, mean −0.49. |

### Why the tiers

| Tier | Membership | Pooled n | Win | mean R |
|---|---|---|---|---|
| **A** | `bull_call_spread` in RANGE or E-VOL | 147 | 67% | +0.64 (real-priced +0.77) |
| **B** | — | 168 | 60% | +0.28 |
| C | see below | 262 | 51% | +0.09 |

Tier C is **dead money, not poison** — fine to paper-track. Its named residents:
`bear_put_spread` with `iv_spread` > 0 (a **3×-confirmed** MAE penalty),
low-delta/long-DTE `bull_put_spread`s that miss the
[§3](../docs/deployment-rules.md#s3) band, and everything else.

The 08-11 ML search independently rediscovered the structure: the full-sample
depth-3 tree's root split is `structure = bull_call`, unprompted.

### The bull_put geometry band

**The rule: `|d| ≥ 0.08 / DTE ≤ 59`.** Derived at the ≥800 gate,
**n=118 real-priced**.

| Cut | Win | mean R |
|---|---|---|
| qualifying | 80% | +0.25 |
| violated | 60% | −0.08 |
| qualifying, post-13c | 80% | +0.15 |
| delta > 0.20 | — | −0.39 |
| delta < 0.08 | — | −0.28 |
| DTE 45–59 | 87% | +0.47 |

Delta is a **band, not a floor** — both ends lose. DTE 45–59 carries the whole
edge; DTE ≤ 22 produced the post-13c `dollar_stop` losers.

**The ≤ 0.20 cap and the 45–59 preference are thin-n, PROVISIONAL.**

---

## Exit rules — why each one ships

### The BEAR_HE trail (shipped 2026-07-22)

**The rule** keys on the **mechanical** regime of the signal date, not the
model's label. Model labels win for selection, mech labels win for exit
conditioning; these are opposite jobs, both evidenced. See
[`archive/06`](archive/06-mech-regime-and-shipped-exits.md) §2026-07-22 addendum 4.

**Why it works.** In bear/high-vol tape, debit winners reach a high MFE and give
it back before the 0.90 target fires. The trail converts that unrealized peak
into a realized exit, **worth +$4.4k in the study**. The effect is confined to
this cell, which is why no other cell is switched.

**The mechanical label, for reference.** The card says read
[`mech_cell`](glossary.md#mech_cell) off the row; this is what that column
computes, from SPY/^VIX closes as of the signal date:

- direction = **BEAR** if SPY < its 50-day SMA **and** the 20-day return < 0
- vol = **E-VOL** if VIX ≥ 30 or the 5-day VIX change ≥ +25%; **H-VOL** if
  VIX ≥ 20; else L-VOL

**Status: PRE-GATE EXCEPTION, not a cleared rule.** 5 of 6 pre-registered
criteria passed; the 6th is mis-specified for a zero-inflated delta and can only
be re-tested on new BEAR/H-VOL data. Historical escape routes are closed
(Barchart options-flow doesn't reach back past ~2024-02, addendum 6), so it
shipped ahead of its gate deliberately.

### The bear-debit peak-triggered breakeven stop (shipped 2026-08-11 — REVERTED 2026-08-24)

**REVERTED 2026-08-24**, on the first evaluation of its own pre-registered
rollback trigger (`research/pre-registrations/f2_management/rollback_triggers.md`,
a correlated-window re-read on the v4 exports, registered as such before the
numbers were read). The census cleared the 60-row floor, so the trigger got a
reading:

| Condition | Reading | Outcome |
|---|---|---|
| census | 92 arming rows / 53 dates | ≥ the 60-row floor |
| total gain vs PROD | **+$58** | pass, but ~zero |
| mean-R on affected rows | +0.0071 | pass |
| per-year mean-R delta | 2024 +0.022 / 2025 −0.034 | **condition three FIRED** |

Operator decision: revert `simulation.structure_exit.enabled → false`. The v3
evidence the rule shipped on is kept below as the record of what it looked like.

**This is not an edge. It reduces a loss.** On 332 bear debit rows (real+tweak,
`bear_put_spread` + `long_put`), on the study's basis: mean [R](glossary.md#r)
**−0.133 → −0.092** (~**31% less bleed**), **−$54.4k → −$38.0k**. Bear selection
stays negative afterwards; the breakeven stop only stops giving back a peak that
was already there.

Evidence ([`bear_arm`](arm-index.md#bear_arm) study, 2026-08-11, git 470b95f,
08-11 v3 exports; report not retained on disk, the figures here are the record):

| Check | Reading |
|---|---|
| paired date-clustered [CI](glossary.md#ci) | **[+0.015, +0.065]** |
| [LOO](glossary.md#loo) folds | **every fold positive**, min +0.038 |
| by year | right-signed in all three: 2024 +0.036 / 2025 +0.055 / 2026 +0.028 (2026 CI [+0.009, +0.053]) |
| by pricing tier | real +0.054 / tweak +0.027 |
| exit mix, study basis | `be_stop` 0 → 44, `stop_loss` 110 → 92 |

Chosen over the competing trails on **robustness, not pooled size**. It is the
only config whose 2026-alone CI excludes zero, and its pooled CI is the tightest:

    config              Δ pooled   CI95            ex-25MarApr   2026 alone              LOO min
    BE ratchet @.50     +0.041   [+0.015,+0.065]   +0.020        +0.028 [+0.009,+0.053]  +0.038
    trail .40/.50       +0.042   [+0.007,+0.073]   +0.023        +0.037 [-0.002,+0.077]  +0.038
    trail .25/.50       +0.043   [+0.003,+0.081]   +0.020        +0.025 [-0.032,+0.078]  +0.038
    trail .50/.50       +0.036   [+0.005,+0.064]   +0.014        +0.031 [-0.002,+0.066]  +0.032

**It is bear-keyed, and the keying is the finding.** The identical config on the
NON-bear debit book measures **+0.234 → +0.209, a loss of 0.026**. Applying a
peak-triggered breakeven stop to bull_calls actively destroys value: those
positions routinely dip back through entry on the way to the 0.90 target, and
the breakeven stop sells them there. Credits get nothing — there is no reproducible
credit-side change, and the only bear credit structure (`bear_call_spread`) has
been intake-vetoed with 0 emissions since Attempt 13. On the credit side
(bear_call, n=38), `pt .50` clears CI+LOO (+0.344) but the best config `sl 1x`
does not (CI [−0.012, +1.252]), the population is one year deep, and there is
nothing to apply it to.

Leak guard **PASSED**: non-bear debits (n=261) 0 rows changed; credits (n=202)
0 rows changed. Now enforced by tests.

**Known reach limitation: the breakeven stop does not address most bear
give-back.** Measured 2026-08-12 (scratch cut, `current.md` §"bear MFE
give-back"): 82% of bear debit rows go into profit at some point and 56% of those
finish ≤ 0, but **124 rows peaked between +1% and +50% and lost −$77.2k entirely
below the +0.50 arming threshold**. `stop_loss` and `dollar_stop` rows carry mean
MFE +0.217 and +0.287. 178 positions were up 20–30% and stopped out anyway. A
lower threshold is a **candidate, not a finding**: the census of peaks does not
price the cost on winners that dip back through entry, and that cost is what made
the identical config lose value on the non-bear debit book. Do not read the
shipped breakeven stop as covering this.

### Why the trail suppresses the breakeven stop (interaction check A3)

Inside BEAR_HE the breakeven stop is **strictly dominated** by the trail, so
production suppresses it there at **zero measured cost**.

The breakeven stop was measured against a no-trail profile, but a bear debit
opened on a BEAR_HE date also gets the 0.50/0.50 trail, a stack the frozen grid
never evaluated. One confirming config was run: **"BE @.50 + trail .50 trig .50"
scores Δ+0.036 with zero `be_stop` exits, bit-identical to the trail alone**, and
below the breakeven stop alone (+0.041).

The cause is structural, not sampling: the trail arms at peak ≥ 0.50 and its
floor (peak − 0.50) is then ≥ 0, at or above the breakeven stop's threshold, and
the trail is checked first. Suppress vs stack over the 224 BEAR_HE bear-debit
rows differ on **0 rows**. Each rule stays inside the envelope it was measured in.

### The production delta is a third of the study delta — record this

The study measured against `DEBIT_PROD` (pt .90 / sl .75 / tef .75, **no
trail**). Production has shipped the BEAR_HE trail since 07-22, so the study's
baseline was never production's:

    bear debit (n=332)          mean R              total $            rows changed
    study framing            -0.133 → -0.092                              —
    production, measured     -0.109 → -0.093    -43,806 → -37,951         16
      on BEAR_HE (suppressed) -0.152 → -0.152    unchanged                 0
      elsewhere (n=108)       -0.019 → +0.028     -4,916 → +939           16

The shipped rule is worth **+0.015 mean R / +$5.9k**, not +0.041 / +$16.4k, and
`be_stop` fires on **16 rows, not ~44**. The two rules were largely buying the
same rows and the trail got there first on 224 of 332.

**Generalisable lesson: a study delta measured against `DEBIT_PROD` overstates
production impact wherever a regime cell already ships a rule that converts the
same rows. Every future exit study should quote both baselines.**

### Preconditions behind the exit table

- **Entry basis: next trading day's open.** This has been the backtest's basis since
  2026-07-06. Same-day fills were never modeled.
- Credit structural sizing: risk is defined by wing width, not a stop. The
  Attempt-13 removal of the credit stop-loss (1× → null) priced 10/10
  stop-recovery whipsaws; the bull_put book went **+$1.8k → +$5.5k**. Its
  rollback trigger was tested 2026-07-21 and **NOT MET** (sl-none still beats
  sl-1× on a fresh 51-row window).
- Implementation: `simulation.regime_exit` / `simulation.structure_exit` in
  `config/backtest.yml`; labels from `lib/mech_regime.py`. Merge order is
  **base → structure → regime**, which is what lets the regime cell switch the
  breakeven stop off.

**The card's exit table, as config values.** Each row maps to a block in
`config/backtest.yml`:

| Card row | Config |
|---|---|
| Debit, normal | `simulation:` — `profit_target: 0.90`, `stop_loss: 0.75`, `time_exit_dte_fraction: 0.75`, no trail |
| Debit, mech BEAR + H/E-VOL | `simulation.regime_exit.cells.BEAR_HE` — `trailing_stop_trigger: 0.50`, `trailing_stop_pct: 0.50`, `be_after: null` |
| Bear debit, other dates | (reverted 2026-08-24, falls back to the normal debit row; the `structure_exit` block is kept in config with `enabled: false`) |
| Credit | `simulation.credit` — `profit_target: 0.65`, `stop_loss: null`, `time_exit_dte_fraction: null` |

The [`exit_basis`](glossary.md#exit_basis) column on a result row records which of these actually governed
it: `{PROD, CREDIT, BEAR_DEBIT, <regime cell>}`, reported in merge-precedence
order. Readable on **v4** (485/485 labelled, verified 2026-09-02), not on v3 or
earlier, and on `BacktestProxy` only for rows written after 2026-09-02. See
`docs/backtest-reference.md`.

---

## The bear hedge sleeve, in full

**Bear is deployable as a hedge, not as a selection.** This is the resolution of
the bear_put thread, and it is not a compromise position. Both halves were
tested ([`hedge_sizing`](arm-index.md#hedge_sizing) study, 2026-08-11, git 470b95f, 08-11 v3 exports; report
not retained on disk, D1/D2 below are the record).

### D1 — why not a selection

**There is no rule that tells you a bear play will be a winner. Stop looking for
one.** **0 of 496** pre-registered conditioned subsets survive, on mech cell,
mech/model direction, vol label, delta band, DTE band, `iv_spread`, `iv_pct`,
singles and pairs. All were re-run **under the new breakeven exit**, not just the
old one. ~10 false survivors were expected by chance at a nominal 5% rate, so
zero is a clean negative.

Population: 370 bear rows (bear_put 327 / bear_call 37 / long_put 6), 111 dates.
Pooled [E](glossary.md#e) **−0.601**, CI [−0.726, −0.477], negative every year
(−0.815 / −0.660 / −0.386). The best subset in the entire search is E −0.231
(`mech BEAR AND iv_pct<0.5`, n=43), still negative.

The operator's chop hypothesis, tested directly, turns out to be an exit story:

    slice                    n    dates   E        R        $        |MAE|/MFE
    model RANGE + C/L-VOL    55   16     -0.370   +0.182   +$10,119   0.76
    model C-VOL              53   20     -0.596   +0.128    +$7,095   0.92
    mech L-VOL               97   38     -0.581   +0.002    +$3,586   0.99
    model H-VOL              78   17     -1.157   -0.682   -$50,482   4.01

RANGE+C/L-VOL is the only bear slice that makes money (R positive in 2 of 3
years: −0.247 / +0.320 / +0.284) and its |MAE|/MFE of 0.76 is the only
non-mirrored bear number in the book. But **E is −0.370 with CI
[−0.697, −0.045]** and the R CI [−0.117, +0.463] includes zero: the plays are
still wrong, the exit is what collects. Directionally consistent with the
instinct; **not a selection edge**, and n=55 over 16 dates.

### D2 — why a hedge

The bear sleeve pays exactly where the deployed book hurts. On the deployed
ladder's own dates:

| Deployed-book dates | n | deployed R | bear R | bear $ | bear win% |
|---|---|---|---|---|---|
| Worst decile | 8 | −0.795 | **+0.252** | +6,669 | 75% |
| Worst quartile | 21 | −0.457 | +0.184 | +16,824 | 67% |
| All negative dates | 25 | −0.390 | +0.109 | +16,985 | 60% |
| Positive dates | 59 | +0.706 | −0.281 | −41,895 | 32% |

Date-level correlation between the two sleeves is **−0.13**, and the tail is
positive in **2 of 3 years** (2024 +0.129, 2026 +0.405; 2025 −0.048).
Pre-registered D2 criteria: **MET on all three.** The sleeve loses money on
balance and buys drawdown protection with it, that is what insurance is.

This closes the "the book can't price a hedge" caveat from the bear arm, which
was too strong: 84 of the bear dates also carry a deployed ladder sleeve, so the
concurrent book exists and the portfolio question is answerable on it.

### D4 — the pick rule

**Rank by `|delta|` descending** (closer-to-money). Within-date paired gain
**+0.232**, CI **[+0.091, +0.370]**, **every LOO fold positive** (min +0.204),
positive in all three years (2024 +0.285 / 2025 +0.312 / 2026 +0.083), across 93
dates with ≥2 bear candidates. It **holds on the shipped exit** too (+0.159, CI
[+0.028, +0.280]), not an artifact of the new breakeven stop.

The worst things you can do, from the same ten-ranker test:

| Ranker | Paired gain |
|---|---|
| `\|delta\|` descending | **+0.232** |
| `\|delta\|` low first | −0.212 |
| `score_total` high first | −0.255 |
| widest max-loss first | **−0.345** (worst of ten) |

`|delta|` is **not on the analysis row**. Read it in IBKR at order entry, the
same caveat the bull_put band carries.

### D3 — sizing, and the formal failure

**Half size or less is the whole recommendation.** At **f = 0.50** the book's max
drawdown **improves, −7,609 → −7,037**, with total P&L also up (+$1,429). At
f = 1.00 drawdown gets worse again (−7,780).

**D3 is formally NOT MET, by $86.** The pre-registered sizing rule required both
drawdown *and* worst single date to be no worse than carrying no sleeve. At
f = 0.50 drawdown improves by $571 but the worst date degrades from −3,212 to
−3,298. The rule fails on a rounding-scale margin; it is reported as failed, not
waved through.

### The curve D3 was read on understates drawdown (2026-08-31, `hedge_portfolio` ARM M)

ARM M put the same unhedged book on both equity curves, mark-to-market from
`daily_pnl_csv` against the realized-on-close curve `account_sim.equity_curve`
already produces. They do not agree:

| population | MTM max DD | close-bucketed max DD | gap |
|---|---|---|---|
| `real` stratum (485 rows) | −$21,890 | −$22,592 | MTM **better** by $702 (3.1%) |
| **`all`, the ratified book (996 rows)** | **−$32,571** | **−$23,239** | **close UNDERSTATES by $9,332 (40.2%)** |

Verdict **MEASUREMENT-ONLY**. The mechanism question in that same study is
**UNDERPOWERED**: every cell of the τ × f grid is power-stopped on the ratified
population, so nothing there says a hedge works, and no direction is quoted
from any cell. See [`archive/18`](archive/18-hedge-programme-exit-basis-and-text-loop.md) 2026-08-31 and
[`pre-registrations/f5_hedging/hedge_portfolio.md`](pre-registrations/f5_hedging/hedge_portfolio.md)
§Population and basis (ratification consolidated there 2026-09-02).

**Why it lands on D3.** D3 is judged on a series of daily realized dollars
bucketed to the date each position closed (`_sweep`'s `daily` in
`f5_hedging/hedge_sizing.py`), never on a path that marks open positions. Two
other rules read that same criterion off that same kind of curve:

- **[`hedge_structure`](arm-index.md#hedge_structure) H3**, "D3 verbatim" by its own registration (the largest
  f whose max drawdown and worst single date are both no worse than f = 0). It
  sits inside a ship ceiling never reached (v4: H0 FILL NOT MET, H2 NOT
  EVALUABLE), so nothing here changes a verdict. It qualifies the basis on
  which H3 *would* be judged.
- **[`hedge_timing`](arm-index.md#hedge_timing) ARM H4**, judged by D3's criterion verbatim, and the dollars
  column behind the GAP-UP row in §"Hedge-timing triggers" below ("gating
  −$5,893, drawdown unimproved"). Not the same label as that study's ARM H3,
  which is a paired-R arm quoting no dollars. See
  [`arm-index.md`](arm-index.md) on the H-label collisions.

**What this does not do.** All three verdicts STAND, and no number in this file
is restated. ARM M measured [`hedge_portfolio`](arm-index.md#hedge_portfolio)'s own 996-row concentrated book on
its own session axis, not D3's bear-sleeve book or H4's deployed-ladder
dollars. So **40.2% is not a correction factor to apply to their figures**, and
the `real` stratum shows the gap can run the other way and be small. What
transfers is the basis, not the number.

**Re-measured 2026-09-19.** The gap on the same ratified population reads
**27.0%**, against the 40.2% recorded here on 2026-08-31. The verdict token is
unchanged at MEASUREMENT-ONLY, and the two readings together make the point
this section already makes: the gap is a property of the book on the day it
was measured, not a constant.

**What it does.** Quote it with the rule. The drawdown leg of D3 / `hedge_structure`
H3 / `hedge_timing` H4 is measured on an instrument that, on a book measured the
same way, missed a double-digit percentage of the drawdown. D3's own margins are $571 of drawdown
improvement and an $86 formal failure on the worst date — margins a measurement
basis carrying a double-digit-percent question mark cannot support in either
direction. Any future re-read that wants to **conclude** about drawdown should
compute the mark-to-market curve (`backtest_study/lib/mtm_curve.py` returns both
bases from one call, so a caller cannot mix them) rather than re-reading the
close-bucketed one.

### The queued max-drawdown question is CLOSED for concentration-gated hedging (2026-09-04, `hedge_concentration` Stage 1)

On the book the operator actually runs, cluster concentration does not predict
forward drawdown, so a hedge triggered off concentration has nothing to trigger
on. `next-steps.md` §2.1 is closed.

`hedge_portfolio` had left the queued max-drawdown question **open**: every cell
of its τ × f grid was power-stopped on the ratified 996-row book, so nothing
there said a concentration hedge works or does not.
[`hedge_concentration`](arm-index.md#hedge_concentration) was registered to answer
it a different way — put the **precondition** first, on the **admitted** book
(what [`account_sim`](arm-index.md#account_sim) actually takes under the operator's
top-3-per-day rule and exposure caps, not the twice-as-diversified book
`hedge_portfolio` held), and enter the mechanism stage only if the precondition
holds. It does not hold, and this time the null is **powered**.

Run 2026-09-04 (era v4, sha `64689d0`, exit 0; the 2026-08-31 first run agreed
on a slightly smaller export). Book: 996+ ratified rows → ladder-eligible →
`ADMITTED (taken + taken_downsized)  225 / 112 dates`. Stage 1, ARM K asks whether a
session's cluster concentration predicts the book's subsequent mark-to-market
drawdown.

| | figure |
|---|---|
| usable sessions per concentration tercile | `[172, 172, 152]`, floor 60 EACH — **PASS** |
| dense episodes of admitted signal dates | `3`, floor 3 — **PASS** (met exactly at the floor) |
| contrast, high − low concentration | `$-767.93   CI95 [$-2,186.47, $349.09]` — includes 0 |
| Spearman ρ | `-0.1648   CI95 [-0.4021, +0.0809]` — includes 0 |
| circular-shift null | the contrast does not beat ARM KN's 5th percentile |

Clauses 1, 2, 3 and 5 fail. The two that PASS are the **controls**. ARM KG
keeps the sign across gross-exposure terciles and both ex-window cuts retain it,
so it is not a gross-exposure effect wearing a concentration label either. It
is no effect.

`VERDICT — Stage 1 (ARM K, the precondition): PRECONDITION-NULL`, therefore
`VERDICT — Stage 2 (ARM C, the mechanism): NOT RUN (Stage 1 PRECONDITION-NULL)`
and **no hedge cell was evaluated** (the census is on the record: episodes peak
at 18 against a floor of 25, as the registration predicted before the run).

**Graded 2026-09-04** under
[`replication-protocol.md`](replication-protocol.md) Mode 1. Analysts A and B
agreed on all 21 gate/clause rows with no violations and no mis-transcriptions;
the validator found the pair "unusually clean". Both independently flagged the
module's two disclosed substitutions rather than glossing them: G-MTM read
against `TARGET_POSITION` rather than the registration's literal stored-column
check (the sim re-sized 101 positions and re-exited 35, so the stored target
cannot reconcile), and G-POWER read against episodes rather than the registered
trigger-date count. Both were disclosed by the module itself, in the report's
twenty-item **not pre-registered** block. No grading defect was found, and the
registration was never in question.

**What this does not close.** Read the next section before quoting this one.

### The hedge trigger is dead; the hedge INSTRUMENT is unmeasured (closing note, 2026-09-04)

**The trigger question is settled negative; the instrument question has never
been powered.** A hedge is two separate claims: **when to put it on** (the
trigger) and **whether the thing you put on pays for itself** (the instrument).
Everything that has been powered is about the trigger. The programme reads as
uniformly negative and is not, so be exact about which half each study touched:

| study | what it tested | result |
|---|---|---|
| `hedge_timing` (2026-08-28) | three mechanical triggers, chop, SPY gap-up, a 4–5-day down-run | 0 of 9 TIMING-CANDIDATE survivors; GAP-UP **CONTRARY** on both money arms; the operator's own streak rule **UNDERPOWERED** as fixed in advance (2 book dates) |
| `hedge_portfolio` (2026-08-31) | a concentration trigger × hedge fraction grid | every cell power-stopped, **UNDERPOWERED**, no direction quoted |
| `hedge_concentration` (2026-09-04) | the precondition under that trigger, does concentration predict drawdown at all? | **PRECONDITION-NULL**, powered |

**Every mechanical rule anyone has proposed for deciding when to open the hedge
has been tested and none survives**, and the one that came closest to a
mechanism, concentration, has now been refuted at its precondition on a powered
sample.

The instrument question has **never been powered**. `hedge_sizing` D2 (the hedge
contribution) flipped MET → NOT MET on the v4 refresh and D3 (sizing) was never
met at any size; `hedge_portfolio` could not power one cell; `hedge_concentration`
never entered Stage 2. Nobody has produced a powered estimate of what carrying
the sleeve is worth. "Not shown to work" here is the absence of a measurement,
not a measurement of absence. The two ex-window cuts and the tail row that
motivated the sleeve in the first place have not been refuted either, they have
been left unresolved by studies that stopped at the trigger.

**What that decides.** The [§4](../docs/deployment-rules.md#s4) sleeve is held as **operator policy**, not on v4
evidence. That was already recorded when the §4 pick line was pulled after
`hedge_sizing` D2 reversed. Keeping it is not a contradiction: the evidence
contradicts hedging **on a mechanical trigger**, and says nothing either way
about hedging **on judgment**. Continuing to hedge on judgment is consistent
with everything on the record. Stopping is too. What is not available is a claim
that the studies show the hedge does not pay. They do not test that, and the
drawdown basis they would be tested on is the same close-bucketed curve ARM M
found understates this book's drawdown by 40%.

**What would move it.** An instrument test, not another trigger test: a powered
estimate of the sleeve's contribution on a mark-to-market curve
(`backtest_study/lib/mtm_curve.py`), on dates chosen without a rule. That waits
on dates, not on design. Do not register a fourth trigger study.

### Remaining limits — quote these with the rule, they are not footnotes

- The **worst-decile row-level CI includes zero** ([−0.113, +0.639], n=28). The
  tail effect is directionally consistent and reproduces by year, but 8 dates is
  8 dates.
- **88% of bear rows are `bear_put_spread` and only 6 are naked `long_put`**, so
  **none of this covers the naked-put substitution** the operator sometimes makes
  at order entry. A naked put is a different instrument with different path
  behaviour; it is untested here.
- **D5's timing gate does not reproduce across years.** Carrying the sleeve only
  on selected dates looked like the best of both: mech H-VOL at f=1.00 is
  **+$3,336 with drawdown improved (+768)**, mech BEAR_HE at f=1.00 **+$2,243**
  on the same terms. But the leading gate (H-VOL, 46 days) splits by year into
  **−$2,655 / +$5,179 / +$813**: one good year and two near-zero ones, the
  Mar–Apr-2025 failure pattern. D5 was also **post-hoc**, chosen after seeing
  D2. **PROVISIONAL, not a rule**; re-read on the next independent window before
  gating the sleeve on anything.
- **The drawdown leg is measured on the close-bucketed curve**, which
  `hedge_portfolio`'s ARM M found understates max drawdown by **40.2%** on its own
  ratified book (§"The curve D3 was read on understates drawdown" above). D3
  stands; its measurement basis is qualified, and the same qualification travels
  to `hedge_structure` H3 and `hedge_timing` ARM H4.
- **This rule barely fires by design.** Every bear row in the book is ladder
  **Tier C (299) or VETO (71)**; none is Tier A or B, so the shipped ladder never
  deploys one. The sleeve only bites on bear positions the operator takes
  *deliberately*.
- **A peek at 2026 (to be tested, not evidence).** A mechanical stand-in for the
  sleeve ended 2026 flat (−$157). It made +$8.4k in the 2026-10-06 sell-off while the
  book lost $98.4k. This was an ungraded peek at sealed dates
  ([entry](archive/27-trend-overlay-state-map-and-the-mechanical-rules.md#2026-11-21--bear-strategies-in-2026-peek-ungraded-sealed-dates)).

---

## Deployment reference stats

Look-up table for deploy time. **Read these as in-sample descriptions of the
book, not predictions.** They do not override the ladder — the ladder is the
decision rule and these are the numbers behind it. Cells below n≈20 move a lot.

Source: [`bear_giveback`](arm-index.md#bear_giveback) study ARM S, 2026-08-12,
git 470b95f, 08-11 v3 exports; report not retained on disk, this table is the
record. Book = **795 rows, real+tweak only** (bs excluded, attenuating).
**Profit factor ([PF](glossary.md#pf)) = gross winning $ / |gross losing $|** on
realized R. **PF < 1.0 means the cell lost money however good its win rate
looks.**

### By ladder tier — monotone in PF, which is the point

| Tier | n | Win | PF | mean R | $ |
|---|---|---|---|---|---|
| **A** | 131 | 63% | **2.29** | +0.400 | +50,017 |
| **B** | 166 | 67% | **1.78** | +0.303 | +32,141 |
| C | 408 | 43% | 0.79 | −0.098 | −41,516 |
| VETO | 90 | 32% | 0.34 | −0.394 | −28,311 |

### By structure

| Structure | n | Win | PF | mean R | $ |
|---|---|---|---|---|---|
| `bull_call_spread` | 242 | 60% | **2.05** | +0.329 | +79,392 |
| `bull_put_spread` | 166 | **68%** | **0.94** | +0.063 | −2,163 |
| `bear_put_spread` | 327 | 37% | 0.74 | −0.114 | −44,774 |
| `bear_call_spread` | 37 | 32% | 0.19 | −0.578 | −11,221 |
| `long_put` | 6 | 17% | 0.01 | −0.613 | −4,884 |
| `long_call` | 8 | 0% | 0.00 | −0.522 | −8,221 |

**`bull_put_spread` is the entry to read twice: 68% win, the highest of any
structure, at PF 0.94 and −$2.2k.** Two-thirds of them win and the book still
loses money, because the losers are far bigger than the winners. **Win rate is
not a deploy criterion.** This is the fat-left-tail problem the [§3](../docs/deployment-rules.md#s3) geometry band
exists to manage.

### The deploy cell: `bull_call_spread` by model regime × vol

| Regime + vol | n | Win | PF | mean R | $ |
|---|---|---|---|---|---|
| RANGE + H-VOL | 13 | 77% | 9.80 | +0.644 | +10,425 |
| **RANGE + E-VOL** | **50** | 66% | **2.99** | +0.543 | +25,423 |
| BULL + C-VOL | 40 | 75% | 5.01 | +0.544 | +24,507 |
| BEAR + E-VOL | 20 | 65% | 2.37 | +0.446 | +6,760 |
| RANGE + L-VOL | 15 | 53% | 1.81 | +0.197 | +3,700 |
| RANGE + C-VOL | 32 | 56% | 1.35 | +0.179 | +4,926 |
| BULL + L-VOL | 60 | 43% | 1.07 | +0.033 | +1,919 |

RANGE + E-VOL at n=50 is the only large, high-PF cell. This is the Tier A
engine. RANGE + H-VOL's PF 9.80 is **n=13; do not read it as a better cell**.
BULL + L-VOL is where bull_calls go to do nothing (PF 1.07 on 60 rows).

### By mech cell × structure (mech = the exit-conditioning label)

| Mech cell | Structure | n | Win | PF | mean R | $ |
|---|---|---|---|---|---|---|
| BEAR_HE | `bull_call_spread` | 95 | 64% | 2.58 | +0.463 | +38,787 |
| BEAR_HE | `bull_put_spread` | 90 | 67% | 1.25 | +0.063 | +5,083 |
| BEAR_HE | `bear_put_spread` | 218 | 35% | 0.66 | −0.164 | −40,277 |
| BEAR_HE | `bear_call_spread` | 31 | 35% | 0.27 | −0.440 | −7,461 |
| LVOL | `bull_call_spread` | 125 | 54% | 1.58 | +0.192 | +26,912 |
| LVOL | `bear_put_spread` | 91 | 46% | 1.18 | +0.088 | +7,347 |
| LVOL | `bull_put_spread` | 61 | 67% | 0.63 | +0.027 | −5,689 |
| RB_EVOL | all | 17 | — | <1 | negative | −7,289 |

Two things worth carrying to deploy time. **bull_call in BEAR_HE is the single
best large cell in the book** (PF 2.58, n=95) — buying calls into mechanical
bear/high-vol tape is where the engine earns, which is counter-intuitive enough
to state plainly. And **`bear_put_spread` in LVOL is the only bear cell with
PF > 1** (1.18, n=91), consistent with the chop-hedge slice in D1.

---

## Open pre-registered rollback triggers

Live commitments. Each was written **before** its rule shipped and must be
evaluated when its gate is reached. Passing promotes the rule from
shipped-on-one-study to **cleared**; failing reverts it.

| Rule | Re-evaluate at | Revert if | Implementation to revert |
|---|---|---|---|
| **BEAR_HE trail** (07-22) | ≥25 affected BEAR + H/E-VOL dates of **new** data | the cell's total gain vs PROD is ≤ 0, **or** the affected-date median gain is < 0 | `simulation.regime_exit.cells.BEAR_HE` → no trail |
| **Bear-debit `be_after: 0.50`** (08-11) | ≥60 **new** bear-debit rows that actually **arm** the breakeven stop (peak P&L ≥ +0.50) | total gain vs PROD on those rows is ≤ 0, **or** the mean-R delta on affected rows is < 0, **or** any single year of the pooled book flips negative | `simulation.structure_exit.enabled` → `false` |
| **bull_put delta/DTE band** | the next independent window (the ≤0.20 cap and 45–59 preference are the thin-n parts) | — PROVISIONAL, re-read rather than a hard revert | the band clause in the card's [§3](../docs/deployment-rules.md#s3) |

Progress toward the first two accumulates from live fills plus new backtest
rows. **A trigger with no recorded census has not been checked, and is not
"not met".** Check the numbers.

**First census + evaluations (2026-08-24, v4 exports, correlated-window
re-read, `research/pre-registrations/f2_management/rollback_triggers.md`):**

| Trigger | Census | Outcome |
|---|---|---|
| BEAR_HE trail | **1** affected date of 25 | UNDERPOWERED — no reading; census is the recorded result |
| LVOL tef-null (corrected gate) | **31** affected dates ≥ 25 | all four criteria PASS (median +0.023, total +5.70, both halves +, no flip) — **CLEARED on the correlated window; operator HELD the ship** pending genuinely new dates |
| Bear-debit `be_after` | **92** arming rows ≥ 60 | condition three FIRED (2025 −0.034) → **REVERTED** |
| Credit sl-none | **0** fresh bull_put rows of 15 | UNDERPOWERED — `sl 1x (pre-Attempt-13)` comparator now printed by every credit run |

**Third census (2026-09-04, v4 exports of 2026-09-04 20:31, 166 signal dates
2024-01-10 → 2026-04-16, the first book with 2026 dates, so the per-year
clause has a third column for the first time):**

| Trigger | Census | Outcome |
|---|---|---|
| BEAR_HE trail | **1** affected date of 25 | UNDERPOWERED — unchanged; the census is still the recorded result |
| LVOL tef-null (corrected gate) | **73** affected dates ≥ 25 (100 rows) | **STAYS GATED** — 2 of 4 criteria FAIL (affected-date median **−0.0330**, halves early +10.07 / late −0.20; total +9.86 and no-flip pass). The 08-24 CLEARED (31 dates, median +0.023) did not survive the next two exports; the 08-27 run already read STAYS GATED. The operator's hold was correct. |
| Bear-debit `be_after` | **199** arming rows / 110 dates ≥ 60 | condition three **FIRED again**, this time on the new 2026 column (2024 +0.0148 / 2025 +0.0047 / **2026 −0.0431**); (a) +$2,535.50 and (b) +0.0600 pass. Three censuses, three answers (08-24 FIRED 92 rows, 08-27 HOLD 165, 09-04 FIRED 199). Operationally nothing changes — `structure_exit.enabled` has been `false` since 08-24 and nothing un-reverts without a fresh registration. |
| Credit sl-none | **0** fresh bull_put rows of 15 | UNDERPOWERED — the "fresh" window is `signal_date > 2026-07-13` and the book ends 2026-04-16, so this trigger is unreachable by ANY backfill; it waits on live signal dates after July 2026. Comparator: sl-none still beats `sl 1x` (Δ −$584, Δ-LOO −$1,306; was −$3,468 / −$3,853). |

The lesson recorded on 08-27 stands and now has a third data point: a 60-row
floor on a still-backfilling book does not produce a stable trigger decision.
The next reading that can carry weight is on genuinely new dates, not another
backfill export.

**Credit census (2026-10-06, v4 exports of 2026-09-27 15:57).** Only the
credit sl-none row was re-read today. The other triggers keep their last
recorded census above.

| Trigger | Census | Outcome |
|---|---|---|
| Credit sl-none | 50 fresh `bull_put` rows over 23 dates, floor of 15 met | **NOT FIRED**, not settled: sl-none +$12,753 (meanR +0.278) against `sl 1x` +$10,781 (+0.148), Δ −$1,972 |

The code is `exit_mechanism_study.py::credit_rollback_census`, run as
`run exit_mechanism_study --side credit`. The 09-28 suite run already printed
the floor as met on the same numbers, so the earlier "0 of 15" lines are
superseded.

| Detail | Value |
|---|---|
| Rows that change outcome | 5 of 50 |
| Cause of the gap | 3 closed rows where the 1x stop sold the low before the recovery (INTC 07-17, AAPL 07-24, AAPL 07-27) |
| Rows open at data end | 23 of 50 |
| Open rows already past −1x credit | XLE 07-22, GLD 08-25 |
| Gap if both finish at max loss | about +$16, break-even |
| [MFE](glossary.md#mfe--mae-max-favorable--adverse-excursion) median / MAE median | +0.57x credit / −0.33x credit |
| Pricing | all 50 rows 100% real days, commission-only |
| Registered population (real plus 6 `strike_expiry_tweak` rows, 56 rows over 25 dates) | sl-none +$13,710 against +$10,910, Δ −$2,799 |

The census code reads real rows only. Whether to add the tweak rows is an
operator decision, to be decided. The entry-window `--redo`
([`next-steps.md`](next-steps.md) §0 step 2) re-prices 5 of these rows. Re-read
after the redo and re-export, and again when the open rows settle.


---

## Sizing and drawdown candidates — open (2026-10-06)

Nothing here ships. Each item is marked **concrete** (measured, with its
population stated) or **to be tested** (a hypothesis with no result yet). The
operator's rule of 2026-10-06 applies to all of them: a candidate picked from
many configurations needs a PBO read and forward grading before it counts.
Entry in [`archive/23`](archive/23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-10-06--sizing-levers-ticker-cap-credit-census-overfitting).

Population: v4 exports of 2026-09-27, the 2026-09-28 book, ARM R, $25k account.

### Account feasibility status (concrete)

| Cell | Result |
|---|---|
| Registered (0.25, 1.50), (R, F1, $500) | `NOT FEASIBLE`: A1 +0.099 [−0.015, +0.211], A3 50.4% |
| Net cap 2.50, same cell | A3 74.8% |
| [`narrow_to_fit`](arm-index.md#narrow_to_fit) cached cells | all `NOT FEASIBLE` (2026-10-01) |
| `narrow_to_fit` F3, graded 2026-10-07 | $1,000 `NULL`; $500 `NARROW-FEASIBLE`, in-sample |
| $500 stop, net 1.50, DD1 | one-contract floor rows are −$12,204 of −$12,593 (97%) |
| $1,000 stop, net 1.50, DD1 | diffuse long-tech debit losers; NVDA 8 rows −$3,919 of −$8,481 |

### F2, refuse the unaffordable floor (to be tested, forward)

F2 refuses a play whose one-contract floor exceeds the risk budget. In-sample
and post-hoc, (R, F2, $500) reads as below.

| Measure | Value |
|---|---|
| [meanR](glossary.md#meanr) [CI](glossary.md#ci) | +0.200 [+0.071, +0.326] |
| [maxDD](glossary.md#maxdd) | 11.0% |
| Years 2024 / 2025 / 2026 | +0.149 / +0.387 / +0.003 |
| A5 | fails on instability: dropping 2025 Mar–Apr raises its A2 ratio from 74% to 92% |

The operator ruled on 2026-10-06 that F2 is graded continuously on dates after
acceptance, with an anytime-valid confidence sequence. The registration
`research/pre-registrations/f4_deployment/refuse_floor_forward.md` is a draft
awaiting acceptance.

### `narrow_to_fit` F3 (to be tested, forward)

Graded 2026-10-07 on the 2026-10-06 exports, after the substitute-leg scrape.
The headline (R, F3, $1,000) is `NULL`. The secondary (R, F3, $500) is
`NARROW-FEASIBLE`, in-sample. It is a candidate to be tested forward, beside
F2, and it is not concrete. Entry in
[`archive/23`](archive/23-suite-re-runs-operator-rulings-and-parked-drafts.md#2026-10-07--narrow_to_fit-graded-headline-null-500-narrow-feasible).

| Measure, (R, F3, $500), PRIMARY, net 1.50 | Value |
|---|---|
| Narrowed subset [meanR](glossary.md#meanr) [CI](glossary.md#ci) | +0.248 [+0.113, +0.383] |
| Median bootstrap [maxDD](glossary.md#maxdd) | 13.6% |
| Narrowed subset, years 2024 / 2025 / 2026 | +0.286 / +0.409 / +0.095 |
| In-sample PBO pick, any metric | 1% or less of splits |

At net 2.50 the same rule ranks first of 63 configurations on total return,
meanR and the drawdown bar. It is the in-sample pick in up to 69% of splits,
and lands below the out-of-sample median in 0% to 2% of them
([`pbo_ledger`](arm-index.md#pbo_ledger)). A forward grade is still owed;
whether it joins the F2 draft registration is the operator's call.

### Per-ticker cap conformance (concrete, in-sample)

`account_sim --ticker-cap` caps a ticker's signed total the way production
`s03_risk` does. This is a conformance read, not a new arm. Evidence:
`backtests/study_output/account_sim-ticker-cap-20261006.txt`. Primary, ARM R.

| Cell | maxDD before → after | meanR before → after |
|---|---|---|
| (R, F1, $500), net 1.50 | 50.4% → 61.7% | +0.099 → +0.144 |
| (R, F2, $500), net 1.50 | 11.0% → 11.2% | +0.200 → +0.230 |
| (R, F1, $1,000), net 1.50 | 33.9% → 35.5% | +0.111 → +0.104 |
| (R, F2, $1,000), net 1.50 | 34.9% → 19.7% | +0.178 → +0.207 |
| (R, F2, $1,000), net 2.50 | 48.2% → 19.7% | +0.182 → +0.222 |

All verdicts are unchanged (`NOT FEASIBLE` or `NOT CONFIRMED`). F2 at $1,000
with the cap meets A3 in all four cells and fails A1 because 2026 is negative.
NVDA is the most refused ticker, at 36 to 52 refusals per F1 cell. That
configuration was chosen after seeing results, so it needs the PBO read below.

### Probability of backtest overfitting (concrete)

The [`pbo_ledger`](arm-index.md#pbo_ledger) study (new, `lib/pbo.py`) runs
combinatorially symmetric cross-validation (Bailey, Borwein, López de Prado and
Zhu, 2017, *Journal of Computational Finance*).

| Setup | Value |
|---|---|
| Era | v4 |
| Blocks (S) | 16 |
| Splits | 12,870 |
| Ledger configurations | 51 (59 with the 8 ticker-cap ones) |

| Ledger | PBO total | PBO maxdd | PBO meanR | PBO bar |
|---|---|---|---|---|
| Primary | 78.9% | 0.0% | 44.9% | 50.0% |
| Primary plus ticker-cap | 79.1% | 0.0% | 39.8% | 47.4% |
| Secondary | 73.9% | 0.0% | 60.6% | 41.7% |
| Secondary plus ticker-cap | 73.0% | 0.0% | 57.6% | 39.7% |

Choosing the best sizing configuration on total return is mostly luck (PBO 74%
to 79%). The 0% on maxdd holds only because sizing sets drawdown mechanically,
so it says nothing about earnings. The degradation slope is −0.79 to −0.94.

- (R, F2, $500) is rarely the in-sample best on total. When chosen, it ends at
  or below the out-of-sample median every time. It holds its rank on drawdown.
- Ticker-cap (R, F2, $1,000) at net 2.50 is the most stable top pick under
  `bar`. The net 1.50 variant is not.

| Ticker-cap (R, F2, $1,000), net 2.50, under `bar` | Share of splits |
|---|---|
| In-sample best | 24% to 27% |
| Ends at or below the out-of-sample median | 6% to 7% |

- Caveats: one market path; holds across block edges strain block
  exchangeability; configurations are correlated, so effective N is below 51.

### Resting stop orders (to be tested, live fills)

Checking stops on daily closes overshoots the stop. The overshoot is a large
share of DD1 in three cells.

| Cell | Overshoot | Share of DD1 |
|---|---|---|
| $500, net 1.50 | −$2,716 | 22% |
| $500, net 2.50 | −$4,805 | 26% |
| $1,000, net 2.50 | −$2,539 | 20% |
| $1,000, net 1.50 | — | 3% |

The frozen harness cannot test intraday stops. The test is to tally the
journal's real stop fills going forward.

### Credit RANGE+L-VOL veto conformance (to be tested, operator ruling owed)

Research `lib/book.py::ladder_tier` lacked production's veto. Book-wide the
veto is net positive. This is a conformance item, not a drawdown fix.
The port was retired 2026-10-13: the book now tiers through
`mapping.ladder_tier()`, so the next suite re-run carries the veto
([item 8](next-steps.md#plan-20261013)).

| DD1 cell | Effect of the veto |
|---|---|
| $500, net 1.50 | touches 3 rows, −$563 (4%) |
| $1,000, net 1.50 | deepens it: removing those rows adds +$872 |

### Earnings-in-hold exclusion (to be tested, forward only)

The evidence is inconsistent, and a third of rows lack an earnings date.

| Known-earnings losers | Share |
|---|---|
| $1,000 net 1.50 DD1 | 73% to 77% |
| Base rate | 52% to 58% |
| $500 2026 DD1 | 25% |

 An in-sample test would spend
the trial ledger, so this waits for forward data.

### The $1,000 stop-fit filter (to be tested, forward only)

Added 2026-10-29. The filter refuses a pick whose risk unit does not fit the
operator's $1,000 stop. Population: v4 exports of 2026-10-26, seal withheld,
and frozen v3. Entry in
[`archive/26`](archive/26-profit-factor-review-and-the-tail-studies.md#2026-10-29-later--profit-factor-review-shipped-rules-carry-the-edge-nothing-new-ships);
queue item [§2.20](next-steps.md#s2-20).

| Cell, after tier A/B | Result |
|---|---|
| Per trade, v4 real + tweak, net | ΔPF +0.38 [+0.16, +0.64] |
| Per trade, v4 real only, net | ΔPF +0.11 [−0.19, +0.45] |
| Per trade, v3 real + tweak | ΔPF −0.06 [−0.33, +0.27] |
| Account, v4 PRIMARY, gross | PF 1.51 [1.12, 2.04]; realized maxDD 42.8%, against 11.5% under F2 |

The v4 lift comes from over-budget rows that exit on the dollar stop; on v3
those rows are profitable. PBO across the 96 per-trade configs is 0.10 on v4
real + tweak but 0.60 on v4 real only, and the configs were chosen after
reading v4.

### Two drawdown stabilisers (to be tested, forward)

Added 2026-10-29. Both beat a random-thinning control of the same size on
both walks. Each was the eighteenth or nineteenth configuration tried, and
PBO on return over maxDD across the 19-arm ledger is 52% to 73%.
Population: v4 `account_sim` `(R, F1)` walk, gross MTM, $25k.

| Arm | Walk | n | Total $ | MTM maxDD | Return / maxDD |
|---|---|---|---|---|---|
| Baseline | PRIMARY | 308 | 16,465 | 76.2% | 0.86 |
| Refuse underlying 20-day vol > 60% | PRIMARY | 228 | 24,446 | 34.9% | 2.80 |
| Refuse underlying 20-day vol > 60% | SECONDARY | 255 | 19,695 | 54.7% | 1.44 |
| Pause while down 10% from a rolling 60-session peak | PRIMARY | 206 | 24,380 | 39.5% | 2.47 |
| Pause while down 10% from a rolling 60-session peak | SECONDARY | 221 | 20,687 | 42.8% | 1.93 |

The vol filter's gain is 13 COIN and 5 MSTR positions that happened to lose.
Revisit both only if F2 fails forward.

### Tested and dropped (2026-10-29)

Each lever below was measured in-sample on the v4 exports of 2026-10-26 and
dropped. The number is the one that killed it.

| Lever | The number | Basis |
|---|---|---|
| Profit target 0.70 or 0.75 (shipped debit target 0.90) | ΔPF +0.05 [−0.07, +0.19] on v4 after tier A/B and the $1,000 fit; −0.01 on v3 real | per trade, net |
| Max-open 6 under F2 | P&L +$11,448 → +$1,920, PF 1.17 [0.73, 1.84] | v4 PRIMARY, gross |
| Net cap 1.5× under F2 | realized maxDD unchanged at 11.5%, for −$2.0k | v4 PRIMARY, gross |
| Research per-ticker cap, one open per ticker | MTM maxDD −$16.7k, against −$12.9k for random thinning of the same size | v4 PRIMARY, F1, gross |
| Pause keyed to the running peak | under water 594 of 724 sessions; it never recovers | v4 PRIMARY, F1, gross |
| Book-level vol-targeting overlay | Sharpe 0.39 against 0.42 (20-day window) | v4 PRIMARY, F1, gross |

---

## Selection candidates — open (2026-10-12)

Nothing here ships. The labels follow the sizing section above: **concrete**
or **to be tested**.

### Tier A/B on dip dates (to be tested, forward)

Tier A/B positions may do better on a [dip date](glossary.md#dip-date), when
SPY closed below its 50-day SMA. The rule was picked post hoc from 28
candidates, so only forward dates can test it. It is registered as
[`dip_buy`](pre-registrations/f1_selection/regime/dip_buy.md) and waits behind the
holdout seal. In-sample context, post hoc, net of cost:

| Era, Tier A+B | Dip minus above, [meanR](glossary.md#meanr) [CI](glossary.md#ci) |
|---|---|
| v4 | +0.096 [−0.164, +0.322] |
| v3 | +0.199 [−0.050, +0.428] |

Entry in [`archive/24`](archive/24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-12--exploratory-read-v4-is-a-bull-tape-and-the-vetoes-are-its-only-ladder-edge).

The [`regime_map`](pre-registrations/f1_selection/regime/regime_map.md) found
the Tier A half of this lead in both eras, against zero and after BH. It is
still to be tested forward. Tier B on dip dates did not replicate.

| Cell | v4 net meanR [CI] | v3 gross meanR [CI] |
|---|---|---|
| Tier A, dip dates | +0.332 [+0.133, +0.522] | +0.383 [+0.194, +0.582] |
| Tier B, dip dates | −0.001 [−0.559, +0.370] | +0.642 [+0.379, +0.812] |

Entry in [`archive/24`](archive/24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-12--regime_map-tier-a-on-falling-market-dates-is-the-one-cell-both-eras-agree-on).

### A rule-switching adapter (to be tested, forward)

Re-choosing the selection rule each month from trailing known results beat
the shipped ladder on v4 in-sample dates, by one switch onto a rule picked in
hindsight. v3 did not switch. It is registered as
[`adaptive_ladder`](pre-registrations/f1_selection/regime/adaptive_ladder.md) and
waits behind the holdout seal.

| Era | Adapter minus shipped, [slot R](glossary.md#slot-r) per date [CI](glossary.md#ci) |
|---|---|
| v4, net of cost | +0.029 [+0.001, +0.064] |
| v3, gross | 0.000, no switch |

Entry in [`archive/24`](archive/24-dip-buy-programme-gate-and-the-spy-benchmark.md#2026-10-12--adaptive_ladder-the-walk-forward-adapter-beats-m0-once-on-a-menu-built-in-hindsight).

### A fixed watchlist (to be tested, forward)

Taking Tier A/B picks only from a fixed 14-ticker watchlist beat the card's own
top three on v4 in-sample dates. It did not on v3, the same market path. The
operator named the list after trading these names, so only forward dates can
test it. It is registered as
[`focus_list`](pre-registrations/f1_selection/benchmark/focus_list.md) and
waits behind the holdout seal.

| Era | Watchlist minus card, [meanR](glossary.md#meanr) per date [CI](glossary.md#ci) |
|---|---|
| v4, net of cost | +0.140 [+0.061, +0.220] |
| v3 | −0.064 [−0.241, +0.096] |

Entry in [`archive/26`](archive/26-profit-factor-review-and-the-tail-studies.md#2026-11-15--focus_list-first-run-beats-the-card-on-v4-not-on-v3).

### New market-regime labels (tested, dropped 2026-10-29)

Nine lookahead-free SPY/VIX labels, a 2-state HMM among them, were graded
against `mech_cell` on the 914-row v4 results book (net) and on 406 v3 real
rows. The null rotates each label's dates, keeping its persistence. All are
dropped. Entry in
[`archive/26`](archive/26-profit-factor-review-and-the-tail-studies.md#2026-10-29-later--profit-factor-review-shipped-rules-carry-the-edge-nothing-new-ships).

| Label or gate | The number that killed it |
|---|---|
| All nine new labels | none separates v4 PF at p < 0.05; the best, `vrp_sign`, is 0.098 |
| HMM-aligned gate | v4 PF 1.23 [0.96, 1.56] falls to 0.98 on v3 |
| Bull × realized vol low or mid | v4 PF 1.50 [1.09, 2.06] falls to 0.89 on v3 |
| 50- and 200-day SMA, 1- and 3-month TSMOM, 52-week drawdown, VXX trend | v4 rotation p 0.59 or higher |
| Bear × `mech_vol` E-VOL | removes 0 rows once tier A/B or the bear veto is on |

---

## Hedge-timing triggers (2026-08-28 — one prohibition, accepted 2026-09-06; one closed question, one untestable habit)

[`hedge_timing`](arm-index.md#hedge_timing) (f4, registered 2026-08-28, era v4 decisive + v3 replication,
graded) tested the operator's three discretionary hedge-deploy triggers.
Nothing shipped. The study's registration forbids shipping from this
correlated window under every outcome.

| Trigger | Verdict (v4) | What it means for [§4](../docs/deployment-rules.md#s4) |
|---|---|---|
| **GAP-UP** (SPY open ≥ prior close ×1.003) | **CONTRARY** on H3 (paired excess −0.408, CI [−0.749, −0.057], every LOO fold, both years, all cuts) AND on H4 (gating −$5,893, drawdown unimproved) | A §4 prohibition, **ACCEPTED 2026-09-06** (drafted 2026-08-28, held until then): *"Do not open the hedge because the day gapped up."* The shipped wording is in [§4](../docs/deployment-rules.md#s4) and rests on the paired-R arms only. v3 read: H3 underpowered by one date, H4 directionally consistent (−$6,293, negative all three years incl. 2026). |
| **CHOP** (eff_ratio bottom tercile) | NULL / NULL / UNSTABLE | No support, no contradiction. Timing stays discretion. |
| **DECLINE ≥3-of-5** (powered substitute) | NULL on all three arms | Per the pre-registered asymmetric rule, this NULL speaks against the strict 4–5-day habit: even the broad construct cannot separate hedge value. |
| **DECLINE strict 4–5 days** (the operator's actual rule) | UNDERPOWERED, fixed in advance (2 book dates) | **Untestable at this emission density** (~3,000 more trading days to a floor). The habit stays discretionary because it cannot be evidenced, not because it passed. |

**Forward trigger (blind, from the registration):** re-run when ≥25 book dates
carry a live strict N≥4 SPY down-run, or when ≥25 signal dates exist after
2025-11-04.

**Re-run on the 166-date book (2026-09-04, first export with 2026 dates,
not the forward trigger; 21 signal dates after 2025-11-04, of which 13 in
2026):** survivors still 0 of 9 headline tests. The arms moved under the
new per-year column: **H1-GAP NULL → CONTRARY** (−0.245, CI [−0.458, −0.026]),
**H3-GAP CONTRARY and stronger** (−0.506, CI [−0.844, −0.157], every LOO fold,
all cuts), **H4-GAP CONTRARY → NULL** (`cuts_ok` fails; best gated policy
f=0.50 −$6,700), H4-CHOP and H4-DECLINE UNSTABLE → NULL. The drafted §4
gap-up prohibition therefore now rests on the paired-R arms (H3, mirrored by
H1) and no longer on the do-nothing-dollars arm H4. The "gating bought no
drawdown protection" half of the draft's wording is no longer carried, and the
shipped rule does not claim it. The strict 4–5-day streak is still UNDERPOWERED
(N=4 samples 4 dates, N=5 samples 2).

**Re-run 2026-09-19 (the re-priced book).** The prohibition now rests on
**H3-GAP alone**, and nothing about the shipped wording changes.

H3-GAP is marginally firmer at −0.510, CI [−0.820, −0.190], with its years,
both window cuts and every LOO fold agreeing. H1-GAP went **back to NULL**:
its own interval re-crossed zero, and the registered mirror rule fired because
the beta control H2-GAP became a TIMING-CANDIDATE in its own right. The
deployed ladder does distinctly better on gap-up days, so the between-date
bear underperformance there reads as directional beta rather than hedge
timing. H4-GAP is still NULL, and the strict-streak census is still
UNDERPOWERED.

**Open question, queued by the operator (2026-08-28): can any hedge mechanism
reduce max drawdown at all?** H4's tables say the current sleeve cannot: max
DD is untouched by every gated policy on v4 and made worse by always-on
hedging on v3 (−$7,609 → −$18,278 at f=1.0). A dedicated study, on mechanism,
not timing, is deliberately deferred; it must design around the known
worst-decile power wall (~9 dates).

**Measurement basis (recorded 2026-08-31):** ARM H4's dollars, including the
"gating −$5,893, drawdown unimproved" read behind the drafted GAP-UP prohibition,
come off the close-bucketed realized curve, judged by [`hedge_sizing`](arm-index.md#hedge_sizing) D3's
criterion verbatim. [`hedge_portfolio`](arm-index.md#hedge_portfolio)'s ARM M shows that curve understating max
drawdown by 40.2% on its own ratified book, so H4's verdicts STAND on a
qualified basis; see §"The curve D3 was read on understates drawdown" above for
what does and does not transfer. Label note: that is ARM H4, the do-nothing
dollars arm. The `H3` in the table above is `hedge_timing`'s paired-R arm and is
not [`hedge_structure`](arm-index.md#hedge_structure)'s `H3` sizing criterion, which is the other rule the
measurement finding touches.

**Scope note on the operator's actual practice (2026-08-28):** the operator
hedges on exposure, a concentrated correlated book (semis → SMH, tech →
QQQ), a specific perceived risk, plus the analysis flagging hedge flow,
not on a calendar trigger. `hedge_timing` did not test that hypothesis: no
arm conditioned on book concentration or a hedge-flow signal, and the
instrument was the book's bear row, not a sector proxy. Exposure-conditional
hedging is therefore UNTESTED (neither supported nor contradicted here), and
the drafted GAP prohibition, if accepted, prohibits the gap as the reason to
hedge. It does not speak to hedging concentrated exposure on a day that
happens to gap. The queued drawdown study is where that practice gets
tested: trigger = concentration × hedge-flow signal, counterfactual =
unhedged concentrated book, outcome = drawdown.

### The gap-up prohibition is accepted; the hedge stays and its trigger is still open (2026-09-06)

The operator accepted the drafted [§4](../docs/deployment-rules.md#s4) gap-up
prohibition. The sleeve itself continues. The rule removes one reason to open a
hedge, not the hedge.

No indicator for WHEN to open one is supported by anything in this file. Three
were tested and none survived.

| Trigger | Study | Verdict |
|---|---|---|
| gap-up | [`hedge_timing`](arm-index.md#hedge_timing) H1/H3-GAP | `CONTRARY`, now prohibited |
| chop, low efficiency ratio | `hedge_timing` H1/H3-CHOP | `NULL` |
| SPY down-run | `hedge_timing` DECLINE | `NULL` at the powered substitute, `UNDERPOWERED` at the operator's strict 4–5-day rule |
| book concentration | [`hedge_concentration`](arm-index.md#hedge_concentration) ARM K | `PRECONDITION-NULL` on a powered read |

Finding an indicator stays an open operator request (2026-09-06). It does not
reopen the closure above: a fourth timing study cut from these dates and these
columns is still refused. A candidate has to bring a column the book does not
carry yet — a hedge-flow or exposure signal — read on the mark-to-market curve,
on dates chosen without a rule. Queued as
[`next-steps.md`](next-steps.md) §2.10.

---

## Caveats on the ladder as a whole

- **Tier A partly encodes the RANGE/E-VOL cell that drove the book's profit.**
  In-sample circularity is mitigated by the time-split + post-13c holdout, **not
  eliminated**.
- **The ladder has never been walked forward live.** It is validated as a triage
  rule on backtest data only. Live fills are now the evidence source; see
  [`current.md`](current.md).
- **A vs B is ordered but not statistically separated** (p = .98 post-13c). Open
  watch item.
- **The ladder is a ≤60-DTE ladder by accident, not by design.** h ≥ 180 plays
  are unpriceable with real data and the `bs` proxy tier is now off
  (`proxy.bs_fallback: false`). See [`current.md`](current.md) §2026-07-27.
- **`score_total` is decision-irrelevant** (confirmed 2026-07-21). The 07-19
  monotone score bands were noise. Selection is structure × regime. It survives
  only as a deterministic tie-break, which is why the v3→v4 scale change
  (0–100 → 0–50, or 0–55 for VOLATILITY intent) costs nothing beyond the
  incomparability itself.
- **`score_total` is only meaningful on rows emitted after 2026-07-13** (the 13c
  rubric fix). Pre-13c scores anti-select. All live rows qualify.
- **The v4 transfer is unvalidated.** Every rule here was derived on the v3
  population; the pre-registered composition bridge (`current.md` §"v4
  emission-composition bridge") has not fired yet.
- **Neither tier has a measured edge net of costs on v4 (2026-10-09).**
  [`cost_sensitivity`](study-results/f2_management/cost_sensitivity.md) printed
  `VANISHES` for Tier A and Tier B at $0.65 per contract. Neither tier's
  interval excludes zero even before costs, so commission is not what removes
  the edge. Under the registration, exit tuning on both tiers stops until a
  later book shows an edge. Deployment stays an operator decision.

---

## Closed threads

Recorded so they are not re-opened by someone reading only the card.

**The `score_total` ≥ 70 membership clauses (removed 2026-07-21).** Two clauses
promoted rows into tiers by score: `bull_call → A` and `any other debit → B`.
Marginal-value tests killed both. The first promoted rows that perform like
Tier B, the second was a bear_put leak. The score-free ladder's post-13c top-3
runs **$19.1k → $30.3k**. Tier membership is now structure × regime ×
entry-geometry only.

**The `bear_put` DEMOTION question (opened 2026-07-22, closed 2026-08-11),
resolved without a demotion mechanism.** All four pre-registered demote criteria
fired on the n=164 holdout, but demotion has nothing to act on: bear rows are
already Tier C or VETO and never enter the deployed top-3, so an intake veto
would remove positions the ladder does not deploy anyway, while also removing
the only instrument that pays on the book's worst dates. The answer to "bear
loses money" is **its own exit profile plus a pick rule**, not an intake veto.

**Superseded 2026-08-13, a mechanism was chosen after all (operator
decision).** The demotion is now explicit as card rule **[§1.4](../docs/deployment-rules.md#s1)**: bear debit
(`bear_put_spread` / `long_put`) is vetoed **as a selection play**, with the [§4](../docs/deployment-rules.md#s4)
hedge sleeve carved out. Same substance as the 08-11 resolution. The intake
veto stays rejected (it would empty the sleeve's candidate pool), and zero
historical deployments change (all 370 bear rows were already Tier C or VETO).
What the card rule adds is closing the thin-day loophole: Tier C is
"skip when capital-constrained", so a bear_put could in principle have reached
the top-3 on a day with fewer than three A/B survivors. Now it cannot.
Decision logged in [`current.md`](current.md) §2026-08-13.

**The ML/selection question (closed 2026-08-11), NULL RESULT.** Not one
positive gain with a CI excluding zero, in 15 model × strategy cells. Ablations
were non-monotone and inside the noise beyond structure × regime × geometry.
**Do not re-open this on new estimators, only on new columns.** Three columns
(`cpir`, `oi_confirm`, `iv_pct`) have already been caught looking predictive
pooled and vanishing within structure, so any new column is tested **within
structure** from the first look.

**The full column sweep (2026-07-21).** Only `delta`/`dte` (bull_put) and
`iv_spread` (bear_put) are decision-relevant. `oi_confirm`/`iv_pct` were killed
as composition artifacts; `score_catalyst`/`score_flow` are path-vol proxies.
