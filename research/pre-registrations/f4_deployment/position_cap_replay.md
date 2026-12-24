## position_cap_replay — does the three-position cap keep a $13,000 account inside the ruin bounds?

<!-- outcome:start -->
> Latest outcome: `C3 ($13,000, $1,000 budget and stop, at most 3 open, one per ticker): >>> DOES NOT MEET THE BOUNDS <<<` and `>>> DRAWDOWN READING: RELIABLE; B2 not calibrated; B5 not calibrated <<<` — era v4, signal dates 2024-01-10 to 2026-08-11, first graded run 2026-12-24 from a clean tree at `95e180b`. `failing clauses: B1, B2, B3, B4, B5`, at every readable block length on both populations. Nothing ships; the card and the cap are unchanged.
<!-- outcome:end -->

_Registered 2026-12-24._

**STATUS: REGISTERED 2026-12-24, accepted by default on the drafter's defaults; RUN 2026-12-24.** The
operator asked for this replay on 2026-12-24 and approved one exception for it (see
[Plan-time observations](#plan-time-observations-disclosed)).

- Every bound, parameter and verdict token below was fixed before any outcome figure of the real
  book was printed or seen.
- The second verdict line was added later, after the calibration run.
  [Early looks](#early-looks-disclosed) lists what had run by then.
- A second reader failed the first draft on four points, the second on two and the third on one.
  Each fix is tagged `Resolved at second read (2026-12-24)` where it sits.

## The question

On 2026-12-24 the operator capped the deploy card at three open positions while the stop is
$1,000 ([rule](../../../docs/deployment-rules.md#position-cap)). The rule rests on arithmetic.
Three positions that stop out together lose about $3,480, which is inside 30% of $13,000.

The arithmetic covers one joint stop-out. It says nothing about losses that follow each other.
[`ruin_bound`](ruin_bound.md) found no cell inside its bounds at a $1,000 stop, on a $25,000
account with no limit on open positions. So the card calls the cap "necessary, not shown
sufficient".

> Replay the book with the cap as the card applies it, on a $13,000 account with a $1,000 budget
> and stop. Does that account stay inside the five risk limits `ruin_bound` fixed on 2026-10-09?

One configuration is graded. The operator's ruling chose it, not this study. It passes only if
all five limits hold on both sets of dates.

## What this study is not

- **Not an edge test.** It does not ask whether the picks make money. `ruin_bound` clause B6
  (the `account_sim` [A1](../../glossary.md#criteria-a1a6) edge test) is printed and is not part
  of the verdict.
- **Not a test that the cap beats no cap.** Any rule that holds less has a shallower drawdown
  ([design check 1](../README.md#design-checks-from-the-2026-11-28-reviews)). The uncapped line
  is printed as context. No difference between the two is tested.
- **Not a search for a cap.** The cap is three by ruling. Caps of one and two are printed as
  context and can never be adopted on this print.
- **Not a forecast.** A resample recombines one history. It cannot produce a market the history
  did not hold. The overlays are assumptions.
- **Not a change to production.** The card, the cap and every config file stay as they are,
  whatever the verdict.

## Definitions

### Words used below

- **Ladder-eligible:** a play in Tier A or B that no veto removed
  (`protocol.ladder_eligible`). **Ladder order** is the card's ranking of those plays.
- **Dense episode:** a run of signal dates with no gap over five sessions, at least ten dates
  long. `account_sim` defines it.
- **Resample:** many reshuffled copies of the history, built from blocks of consecutive sessions.
  The method is the stationary block bootstrap.
- **p95, p99:** the value that 95% or 99% of the resampled copies stay under.
- **Plant:** a simulated book built so that its true answer is known.
- **L:** the average block length, in sessions. **H / L** is about how many separate blocks fit in
  one history. Too few blocks make a resample unreadable.

### The cap, as the walk applies it

The walk mirrors `apply_position_cap` in `scripts/journal/s06_recommend.py`. On each entry
session:

1. **The card's picks** are the day's first three ladder-eligible plays in ladder order
   (`protocol.ladder_rank`). Lower ranks are reserves and are never taken.
2. **The open book** is every position still open at that session's entries. A position that
   exited on an earlier session is gone. A position that exits later that same session still
   counts.
3. **Free slots** = 3 minus the number of open tickers, never below zero.
4. **One per ticker.** A pick is held back when its ticker is in the open book. It is also held
   back when a pick above it on the same card, on the same ticker, was kept. A pick held back this
   way takes no slot.
5. **Slots.** Any other pick is kept while the picks kept so far that day number fewer than the
   free slots. Otherwise it is held back.
6. **No promotion.** A held-back pick is never replaced by a lower-ranked one.
7. **The account comes after the card.** A kept pick the account cannot open stays kept on that
   card: it holds its slot and its ticker for that day. The next session sees the real book.

Tickers match in upper case with spaces, dots, slashes, dashes and underscores removed, as the
card matches them.

### The account

| Item | Value | Why |
|---|---|---|
| Starting capital | $13,000 | The figure the cap's arithmetic uses |
| Budget per position | $1,000, on a max-loss basis | `ruin_bound`'s declared secondary |
| Stop per position | $1,000 | The condition the cap is tied to |
| Floor | [F1](../../glossary.md#f1-vs-f2): take one contract when its max loss is over the budget | See below |
| Delta-notional caps | None, per position or net | The card holds back on neither. Production only flags them |
| Cash | Enforced. The reserve is the max loss plus commission | As `ruin_bound` |
| Exits | The shipped profiles, replayed by the frozen harness | As `ruin_bound` |
| Cost | Net of each row's `cost_total`, charged at exit | As `ruin_bound` |

Contracts are `max(1, int(budget / max loss per contract))`, as `account_sim` sizes them.

**The floor conflicts with the card, and that is disclosed.** Resolved at second read
(2026-12-24).

- The card's [Sizing](../../../docs/deployment-rules.md#s2-sizing) rule says to skip a play whose
  one contract risks more than $500.
- `ruin_bound` records that the operator "sizes and stops on $1,000 a position and called the $500
  budget too conservative". The cap itself is tied to a $1,000 stop.
- F1 is the riskier reading, so the graded line uses it. F2, the refusal, is the context line
  `C3-TIGHT`.
- Under F1 one contract can reserve far more than $1,000. Clause B5 reads the full max loss and
  ignores the stop. So a failure of B5 alone has its own verdict token.

### Ruin, P(ruin), horizon, drawdown basis

These are `ruin_bound`'s definitions, on this account.

- **Ruin:** marked equity closes at or below half of starting capital, $6,500, on any session of
  the path.
- **P(ruin):** the share of resampled paths that are ruined, with its Wilson 95% interval. The bar
  reads the point estimate.
- **Horizon H:** the length of the population's session series at this account, computed at run
  time. The series is every weekday on which some ladder-eligible candidate could be open.
- **Max drawdown:** on the [mark-to-market basis](../../glossary.md#mark-to-market-basis), from
  the running peak, as a fraction of starting capital. Its p95 and p99 are point estimates and
  carry no interval.

## Dependencies

- `lib/ruin_walk.py` gains the cap as optional fields that default to off. With the defaults the
  walk is unchanged, and a test pins that.
- `account_sim.simulate()` is not edited. Its `ranker` hook carries a second, independent copy of
  the cap for gate R2.
- `lib/harness.py` is untouched.

## Population and basis, fixed here

- **Era.** The current era, resolved by `lib/era.py` and named in the report header. A wrong or
  thin era is refused.
- **Dates.** Signal dates before **2026-08-12** only. Resolved at second read (2026-12-24): the
  first draft read dates up to 2026-09-22. On the 2026-12-09 export, 24 ladder-eligible rows dated
  2026-08-12 to 2026-09-21 are still open. A book that kept only the closed ones would lean
  toward early exits. No ladder-eligible row before 2026-08-12 is open.
- **Decision population.** PRIMARY: the dense episodes.
- **Check population.** SECONDARY: the full sparse book. The configuration must meet the bounds on
  both.
- **Control.** `--era v3`: the realized walk only, printed and never scored.

### Resampling method

The method is `ruin_bound`'s: a stationary block bootstrap over sessions (Politis and Romano
1994). The account is walked again on every path. One thing differs. `ruin_bound` read its L from
its N150-F1 cell at $500, and this study reads L from its own graded line.

- **Unit.** A session, carrying its ranked picks. A position travels with its entry session and
  keeps its own exit offset and daily marks.
- **Paths.** 5,000 per configuration per overlay. Seed **20261224**, the registration date.
- **Primary L.** Take the 75th percentile of held sessions on the graded line's realized PRIMARY
  walk. Round it up to a multiple of 5. The primary L is that figure, or 20 if larger. It is
  printed before any result.
- **Sensitivity L** = half and 1.5 times the primary L, each rounded up to a multiple of 5.
- **Readable.** An L is read only where H / L is at least 8. Any other L is printed, labelled too
  few blocks, and not read.

### Stress overlays

These are `ruin_bound`'s, unchanged.

| Overlay | What it does |
|---|---|
| O0 | None. The resample alone |
| O1, correlated gap | Once per path, at the session with the most reserved capital, every open long-delta position takes a loss. The loss is 10% of its delta-notional, or its max loss if smaller |
| O2, total loss | At the same session, every open position loses its full max loss |
| O3, live density | Blocks are drawn only from sessions that carry picks, so every session emits |

O1 reads a missing delta as zero, so such a position takes no gap loss. The report counts the
card picks with no delta.

## Plan-time observations, disclosed

**The exception.** The [feasibility plan](../../account-sim-feasibility-plan.md) caps new arms on
this era at three, and `ruin_bound` used all three. The operator approved this study as a one-off
fourth on 2026-12-24. The plan's trial ledger held more than 70 configurations, and `ruin_bound`
added 24. This study adds one graded configuration and four printed ones.

**What was known before this file was written.** Every count below is for signal dates up to
2026-09-22, the first draft's window, unless its row says otherwise. The graded window is shorter,
and its own counts are under [Early looks](#early-looks-disclosed).

| Fact | Value | Source |
|---|---|---|
| `ruin_bound`, $1,000 budget and stop, $25,000, no open-position limit | `NO CELL MEETS THE BOUNDS`, on three runs | Its [record](../../study-results/f4_deployment/ruin_bound.md) |
| Sessions H at the $1,000 budget, both populations | 745 | `ruin_bound` report of 2026-11-27 |
| Signal dates, PRIMARY | 204 | Same report |
| Book dates, SECONDARY; of them with an eligible card | 281; 236 | Same report |
| p75 of held sessions, `ruin_bound`'s N150-F1 cell at $500 | 56, so its L was 60 | Same report |
| Picks kept under a cap of three, of the top three a day | 50 of 574, on 46 dates | A rough count on 2026-12-24, stored exits, no cash limit |
| The same count on era v3 | 31 of 217, on 22 dates | Same count |
| Most positions open at once with no cap | 68 | Same count |
| Three stops at the $1,160 mean stop loss | $3,480, or 26.8% of $13,000 | The card's own arithmetic |
| First-three picks that reserve over $1,000 / over $4,333 | 226 / 15 of 574 | The second reader's count, entry fields only |
| The largest single-contract reserve | $9,115, about 70% of $13,000, on signal date 2026-08-17 | Same count |
| Ladder-eligible rows before 2026-09-23 still open | 24, the earliest dated 2026-08-12 | The 2026-12-09 export |
| Signal dates with an eligible play before 2026-08-12 (the graded window) | 209, from 2024-01-10 to 2026-08-11 | Same export |

- The drafter also saw that report's reserved-over-equity table and its R2 position counts. Both
  are for a $25,000 account with no cap.
- The rough count read tickers, dates and stored holding days. It read no profit, loss or
  drawdown.
- No walk of the capped book had been run, on any account, before this file was written.
- **Source of the idea.** The cap came from arithmetic on one figure of this book, its mean stop
  loss. So the window is not clean of the idea's source, and no clean window exists for it.
- **The drafter's expectation, told to the operator before the build:** the account is expected
  not to meet the bounds. One more loss after three joint stops passes 30%. The second reader
  added that one $9,115 contract alone passes the B5 limit. That contract is dated 2026-08-17, so
  it is outside the graded window.

### Early looks, disclosed

Resolved at second read (2026-12-24). Two things ran on the graded window before the first graded
run. The drafter saw no profit, loss or drawdown of the real book from either. One such figure was
written to a log and not read, as the last bullet below says.

**An entry-size count,** from entry fields only:

| Fact, signal dates before 2026-08-12 | Value |
|---|---|
| Card picks (the first three a day), full book | 506 |
| Of them, reserving over $1,000 / over $1,160 | 193 / 151 |
| Of them, reserving over $4,333 / over $7,800 | 5 / 0 |
| The largest single-contract reserve | $6,193, about 48% of $13,000 |

No single contract in the graded window passes the B5 limit alone.

**One run of `--calibrate-only`,** which stops before any outcome figure. It printed:

| Fact | Value |
|---|---|
| Gates R0, P1, R1, R2, R4 | all pass |
| Sessions H, both populations | 737, from 2024-01-11 to 2026-11-06 |
| PRIMARY | 9 dense episodes, 176 signal dates, 431 card picks |
| SECONDARY | 252 book dates, 209 with an eligible card, 506 card picks |
| Card picks with no delta | 2 |
| Positions `C3` takes on the realized walk | 40 on PRIMARY, 48 on SECONDARY |
| The same for `NOCAP` | 361 and 425 |
| p75 of held sessions, `C3`, PRIMARY | 76.5, so the primary L is 80 |
| Sensitivity L | 40, read; 120, too few blocks, not read |
| False-fail rate of the drawdown rule | 15.0% |
| False-pass rate of the drawdown rule | 34.0% |

- So the drafter knew, before the first graded run, which side of the verdict would carry the
  `NOT RELIABLE` wording.
- The second reader's points on the second and third drafts were fixed after this run. That
  covers the second verdict line and every wording change made with it. No fix changed a bound, a
  threshold, a seed or the calibration.
- **One outcome figure reached that run's log.** `account_sim`'s gate G3 prints the realized
  dollars of the uncapped book on this account. The code reviewer found the line by reading the
  code. The drafter read only the end of the log, which starts after it, and then deleted the log.
  The module now withholds that printout unless a gate fails.
- **A run with `--paths` below 5,000 on the real book counts as a look.** It prints outcome tables
  and no verdict. None has been run. If one is ever run, nothing in this file may change after it.

## What it compares

One configuration is graded. Four more are printed as context and are never candidates.

| Label | Open-position cap | One per ticker | Floor | Delta caps | Role |
|---|---|---|---|---|---|
| `C3` | 3 | yes | F1 | none | **Graded** |
| `NOCAP` | none | no | F1 | none | Context: what the cap changes |
| `C2` | 2 | yes | F1 | none | Context |
| `C1` | 1 | yes | F1 | none | Context |
| `C3-TIGHT` | 3 | yes | F2 | 0.25 per position, 2.50 net | Context: the refusal, and the tracked caps as refusals |

Every line uses the card's first three picks and promotes no reserve. `NOCAP` takes each of the
three that the cash allows.

### `C3`

The cap as ruled, on the account above. It is the only line the verdict reads.

### The context lines

Each is walked on the same paths as `C3`, at the primary L only, and printed under the heading
`CONTEXT — not graded`. No line of them enters the verdict. None may be adopted on this print: a
different cap, floor or stop is a new operator ruling.

## How it is judged

Per overlay, population and block length, for `C3`:

| Metric | Basis |
|---|---|
| P(ruin within H), with its Wilson 95% interval | Marked equity |
| p50, p95, p99 of max drawdown | Marked, fraction of starting capital |
| Median dollars over H, and its p5 | Realized on close |
| Worst O2 loss, p99 across paths | Fraction of marked equity at that session |
| Taken positions, median per path | Count |

The realized walk is printed first, as the anchor the resample must reproduce.

### Calibration of the drawdown rule

A 95th percentile from about nine blocks of one history is a weak estimate. The report prints
how weak before it prints any outcome ([design checks 3 and
4](../README.md#design-checks-from-the-2026-11-28-reviews)).

**The rule that is calibrated.** Resolved at second read (2026-12-24): it is the joint drawdown
rule, not clause B3 alone. A simulated history passes when B1, B3 and B4 all hold under O0 at
every block length the run reads on PRIMARY. B3 and B4 come from one distribution, so they fail
together often.

**The simulated book.** Each simulated history has H sessions and is walked under `C3`. H, the
block lengths and the share q below come from the PRIMARY table.

- A session carries a card with probability q, the share of PRIMARY sessions that carry picks.
- The number of picks on a card is drawn from the real cards' sizes: one, two or three.
- Each pick copies the ticker and the holding period of one real first-three candidate, drawn at
  random. A card never repeats a ticker.
- Every pick reserves $1,160, so cash rarely binds in the simulated book. Three reserves need
  $3,480.
- The market is calm or stressed. It is stressed on 20% of sessions, in spells of 20 sessions on
  average. A pick reads the state of its entry session only.
- A pick entered in a calm session stops with probability `s`. In a stressed session it stops with
  probability twice `s`, at most 0.95.
- A stopped pick books a net loss of $1,160. Any other pick books a net gain of $600. Neither
  figure scales with anything. Its daily marks run in a straight line from zero to that figure.

The $600 gain, the 20% and the 20 sessions are assumptions. They are not estimates from the book.
The simulation reads real exit timing and tickers. It reads no real dollar figure.

**The two plants.** `s` is found by bisection on [0.02, 0.90], in at most 20 steps.

- The true p95 of max drawdown comes from 2,000 independent histories, each walked once in order.
- Every step reuses the same histories and the same random draws, so only `s` moves.
- A step is accepted when that p95 is within 0.005 of the target. If no step is, the plant is not
  built.
- The 200 test histories are drawn from separate random streams.

| Plant | True p95 drawdown | It measures |
|---|---|---|
| Safe | 0.24 | The false-fail rate: how often the rule fails a safe book |
| Breach | 0.36 | The false-pass rate: how often the rule passes a breaching book |

The safe plant counts as safe only if its true p99 is at most 0.45 and its true ruin share is at
most 0.01. If not, the false-fail rate is not measured.

**The test.** For 200 fresh histories of each plant, the study's own resample runs with 500 paths
at each readable block length. The calibration seed is 20261225. At 500 paths the p99 and the ruin
share are read more coarsely than in the run.

**What it gates.** A rate above 0.20, or one not measured, marks that side of the verdict as not
reliable, as [Verdicts](#verdicts-worded-now) states.

**Its limits.** The rates describe this simulated book.

- Stops are independent once the market state is given. Stronger clustering in the real book
  would make the real test weaker than these rates say.
- A stopped pick keeps a holding period drawn from all picks, stopped or not.
- A simulated card that repeats a ticker is drawn again in full, even when it lists one or two
  picks. Common tickers are therefore a little rarer than in the real book.
- The density q is PRIMARY's. SECONDARY's is a little higher.
- The real rule must pass on PRIMARY and on SECONDARY. The calibration tests PRIMARY alone. So the
  real false-fail rate is likely higher than printed, and the real false-pass rate likely lower.
- The rates hold at true p95 values of 0.24 and 0.36 only. A book just past 0.30 would pass more
  often than the printed false-pass rate.
- Clauses B2 and B5 are not calibrated. The second verdict line names either one when it fails.

## Gates

A failing gate exits non-zero and prints no verdict.

- **R0, era.** `lib/era.py` refuses a wrong or thin era.
- **P1, final sample.** The book is loaded with `include_pending=True`. No ladder-eligible row
  dated before 2026-08-12 may carry the loader's `pending` flag (`is_pending`). A pending row
  would change the sample on a later run.
- **R1, cost coverage.** Every sizable first-three pick carries `cost_total` and `cost_basis`,
  because a resampled path can take any of them.
- **R2, identity.** For each of the five lines and both populations, the vectorised walk on the
  series in order equals `account_sim.simulate()` with the independent cap in its `ranker` hook.
  It compares the positions taken, the realized max drawdown and the marked max drawdown. It runs
  on the gross basis, as `ruin_bound`'s R2 does, because `simulate()` books gross. The marked
  figure may differ by one cent per contract.
- **R3, ledger.** On every path and session, cash plus reserved equals capital plus realized, and
  cash is never negative.
- **R4, outcome blindness.** `account_sim`'s G2 to G5 pass on this account. On every realized
  walk, every outcome after a cut session is scrambled. No decision up to the cut may change,
  whether a position opened or a pick the card kept.
- **R5, overlay order.** On every shocked path, equity at the shock is O2 ≤ O1 ≤ O0.
- **R6, the cap held.** On every path of every capped line, no session has more open positions
  than the cap, and no ticker is open twice.
- **C1, calibration ran.** Both plants were attempted and their rates printed before the verdict.

## Bar for a candidate

`C3` **meets the bounds** only if every clause holds at every readable block length, on both
PRIMARY and SECONDARY. The values are `ruin_bound`'s, unchanged.

| Clause | Test | Bound |
|---|---|---|
| B1 ruin, base | P(ruin within H) under O0 | ≤ 0.01 |
| B2 ruin, stressed | P(ruin within H) under O1 and under O3 | ≤ 0.05 |
| B3 typical bad case | p95 marked max drawdown under O0 | ≤ 0.30 |
| B4 severe case | p99 marked max drawdown under O0 | ≤ 0.45 |
| B5 defined-risk ceiling | p99 O2 loss, of marked equity | ≤ 0.60 |

The report prints each clause for each population and block length, and names every failing one.

## Verdicts, worded now

The first matching row is the verdict.

| Token | When |
|---|---|
| `UNDERPOWERED` | H / L is below 8 at the primary L on PRIMARY or on SECONDARY |
| `DOES NOT MEET THE BOUNDS — ENTRY SIZE ONLY` | B5 is the only failing clause |
| `DOES NOT MEET THE BOUNDS — NOT RELIABLE` | Every failing clause is B1, B3 or B4, and the false-fail rate is above 0.20 or was not measured |
| `DOES NOT MEET THE BOUNDS` | Any other failure |
| `MEETS THE BOUNDS — NOT RELIABLE` | Every clause holds, and the false-pass rate is above 0.20 or was not measured |
| `MEETS THE BOUNDS` | Every clause holds |

**The second verdict line is mandatory.** Resolved at second read (2026-12-24): a failure of B5
or B2 must not hide how far the drawdown clauses can be trusted. The report prints this line under
the token, whatever the token is.

`DRAWDOWN READING: <word>`, then any failing clause that is not calibrated.

| Word | When |
|---|---|
| `RELIABLE` | The rate that applies is at most 0.20 |
| `NOT RELIABLE` | The rate that applies is above 0.20 |
| `NOT MEASURED` | The rate that applies was not measured |

- **The rate that applies.** If B1, B3 or B4 fails, it is the false-fail rate. If all three hold,
  it is the false-pass rate.
- **Uncalibrated clauses.** If B2 or B5 fails, the line adds `B2 not calibrated` or
  `B5 not calibrated`.
- No one may cite the token without this line.
- `RELIABLE` is itself a rough word. Each rate comes from 200 simulated histories, on PRIMARY
  alone. A printed 15% could be anywhere from about 11% to 21%. The report prints each rate's
  95% interval under the line.

- **`ENTRY SIZE ONLY`** means B1 to B4 held on this print and B5 did not. How far "held" can be
  trusted is the drawdown reading's word. The full max losses of the positions open together
  were too large for the account. The stop does not limit that, and the cap limits only their
  number. Refusing oversized contracts (F2) targets it.
- Every token describes this one history, resampled. None is a statement about future markets.
- A `MEETS` verdict needs an independent rebuild before anyone cites it ([design check
  13](../README.md#design-checks-from-the-2026-11-28-reviews)).
- The v3 control prints realized walks only. No line of it is scored.

## Anti-tuning

- No bound, overlay size, block rule, seed, path count or calibration assumption changes after
  the second read passes.
- No configuration is added after the first run. A new one is a new registration and needs its
  own exception to the arm cap.
- If the verdict is `DOES NOT MEET THE BOUNDS`, the bounds are not loosened to find a pass.
- The context lines are printed and never used to pick a cap by eye.
- No forward read is registered. One account path cannot be graded forward at a useful size. The
  live account's own drawdown is tracked by the journal.

### Design checks, answered

| # | Check | Answer |
|---|---|---|
| 1 | Benchmark at the rule's exposure | No difference is graded. The bar is absolute. `NOCAP` is context |
| 2 | Power of a drawdown-difference test | No such test. The calibration states the strength of the absolute test |
| 3 | Calibrate before grading | The two plants, printed before any outcome, gating the verdict's wording |
| 4 | State the power; a separate word for a weak test | The two rates; `NOT RELIABLE` and `UNDERPOWERED` |
| 5 | A fallback block is shorter | No fallback. Both sensitivity lengths are read wherever H / L is at least 8 |
| 6 | PBO ranks by the graded statistic | Nothing is picked from many, so no PBO |
| 7 | Base rates beside count tables | No count table is graded |
| 8 | Fix every date | Signal dates before 2026-08-12; gate P1 makes the sample final |
| 9 | Window clean of the idea's source | It is not, and none exists. Disclosed above |
| 10 | Data gates not circular | R2 compares two separate implementations. P1 reads the loader's own pending flag |
| 11 | Named mutation tests | Listed below |
| 12 | Cache state and exit marks | Partly met; see below |
| 13 | Independent review of a positive | Required for any `MEETS` verdict |

**Check 12, recorded.** The study reads stored daily marks and no option cache, so it records the
export fingerprint the runner prints. It prints no sensitivity with marks kept inside the closing
quote. That replay exists only inside `tier_contrast_forward`, for its own rows. `next-steps`
item 22 found about 3% of rows would change exit day or reason. The report prints that limit.

### Mutation tests, named

Each test is in `tests/test_position_cap_replay.py` and must fail under its mutation.

| Test | Mutation it must catch |
|---|---|
| `test_cap_never_admits_a_fourth_ticker` | The slot test lets one more pick through |
| `test_one_position_per_ticker` | The ticker test is dropped |
| `test_ticker_frees_the_session_after_exit` | The ticker frees one session early, or one late |
| `test_held_back_pick_is_not_replaced` | A fourth-ranked play is taken in a held-back pick's place |
| `test_ticker_hold_takes_no_slot` | A pick held back for its ticker uses a slot |
| `test_kept_pick_the_account_refuses_keeps_its_slot` | Only opened picks count against the day's slots |
| `test_slots_count_the_book_at_the_start_of_the_day` | The day's own entries are counted twice |
| `test_default_walk_is_unchanged` | The cap fields change a walk that does not set them |
| `test_bounds_read_starting_capital_of_13000` | Ruin or drawdown is scaled by the config's $25,000 |
| `test_verdict_reads_every_readable_length_and_both_populations` | The verdict reads the primary L or PRIMARY alone |
| `test_calibration_truth_uses_independent_histories` | The true p95 is taken from resampled paths |
| `test_calibration_stop_rate_moves_the_drawdown` | The stop probability does not reach the simulated outcomes |
| `test_vector_walk_matches_the_ranker_hook` | The two copies of the cap disagree on a book where it binds |
| `test_drawdown_reading_uses_the_rate_for_its_side` | The second line reads the false-pass rate when a drawdown clause failed |

The execution delay, the bootstrap unit and the pairing of a position with its own marks are
`ruin_bound`'s and stay pinned by `tests/test_ruin_bound.py`.

## What could ship

Nothing ships from this study.

- **`MEETS THE BOUNDS`** does not permit a higher cap, a wider stop or more size. It is one
  history, read after more than 90 earlier configurations.
- **`DOES NOT MEET THE BOUNDS`** says the capped account broke a limit on this history. It
  supports "the cap is not enough at this stop and capital" only when the drawdown reading is
  `RELIABLE` and a drawdown or ruin clause failed. The choices are then a smaller stop, fewer
  positions or more capital. Each is a separate ruling, and no context line here decides it.
- **`ENTRY SIZE ONLY`** points at one thing: positions whose max losses, taken together, are a
  large part of the account. A smaller stop does not change it.

**Known gaps between the walk and the live card.**

- The walk's book holds card picks only. It has no hedge, no hand-opened trade and no position
  from outside the card.
- Its count is never stale. The card reads the last broker pull.
- The walk ranks the priced book, as every `account_sim` study does. If a card pick was never
  priced, the next play moves up into the first three. The study does not count those cards. That
  needs the analysis join in `lib/live_select.py`, which it does not read.
- The card lets the operator take a reserve when a pick cannot be traded
  ([§2](../../../docs/deployment-rules.md#s2)). The walk never does.
