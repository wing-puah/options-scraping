## position_cap_replay — does the three-position cap keep a $13,000 account inside the ruin bounds?

<!-- outcome:start -->
> Latest outcome: not yet run.
<!-- outcome:end -->

_Registered 2026-12-24._

**STATUS: REGISTERED 2026-12-24, accepted by default on the drafter's defaults; NOT YET RUN.** The
operator asked for this replay on 2026-12-24 and approved one exception for it (see
[Plan-time observations](#plan-time-observations-disclosed)). Every bound, parameter and verdict
rule below was fixed before the module read any outcome column.

## The question

On 2026-12-24 the operator capped the deploy card at three open positions while the stop is
$1,000 ([rule](../../../docs/deployment-rules.md#position-cap)). The rule rests on arithmetic.
Three positions that stop out together lose about $3,480, which is inside 30% of $13,000.

The arithmetic covers one joint stop-out. It says nothing about losses that follow each other.
[`ruin_bound`](ruin_bound.md) found no cell inside its bounds at a $1,000 stop, on a $25,000
account with no limit on open positions. So the card calls the cap "necessary, not shown
sufficient".

> Replay the book with the cap as the card applies it, on a $13,000 account with a $1,000 budget
> and stop. Does that account stay inside the five risk bounds `ruin_bound` fixed on 2026-10-09?

One configuration is graded. It was chosen by the operator's ruling, not by this study.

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

### The cap, as the walk applies it

The walk mirrors `apply_position_cap` in `scripts/journal/s06_recommend.py`. On each entry
session:

1. **The card's picks** are the day's first three ladder-eligible plays in ladder order
   (`protocol.ladder_rank`, `protocol.ladder_eligible`). Lower ranks are reserves and are never
   taken.
2. **The open book** is every position still open at that session's entries. A position that
   exited on an earlier session is gone. A position that exits later that same session still
   counts.
3. **Free slots** = 3 minus the number of open tickers, never below zero.
4. **One per ticker.** A pick is held back when its ticker is in the open book, or when a pick
   above it on the same card was kept. A pick held back this way takes no slot.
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
| Budget per position | $1,000, on a max-loss basis | `ruin_bound`'s declared secondary, the operator's own sizing |
| Stop per position | $1,000 | The condition the cap is tied to |
| Floor | [F1](../../glossary.md#f1-vs-f2): take one contract when one contract's max loss is over the budget | The operator buys such spreads and stops them at $1,000 |
| Delta-notional caps | None, per position or net | The card holds back on neither. Production only flags them |
| Cash | Enforced. The reserve is the max loss plus commission | As `ruin_bound` |
| Exits | The shipped profiles, replayed by the frozen harness | As `ruin_bound` |
| Cost | Net of each row's `cost_total`, charged at exit | As `ruin_bound` |

Contracts are `max(1, int(budget / max loss per contract))`, as `account_sim` sizes them.

### Ruin, P(ruin), horizon, drawdown basis

These are `ruin_bound`'s definitions, on this account.

- **Ruin:** marked equity closes at or below half of starting capital, $6,500, on any session of
  the path.
- **P(ruin):** the share of resampled paths that are ruined, with its Wilson 95% interval. The bar
  reads the point estimate.
- **Horizon H:** the length of the population's session series at this account, computed at run
  time. The series is every weekday on which some ladder-eligible candidate could be open.
- **Max drawdown:** on the [mark-to-market basis](../../glossary.md#mark-to-market-basis), from
  the running peak, as a fraction of starting capital.

## Dependencies

- `lib/ruin_walk.py` gains the cap as optional fields that default to off. With the defaults the
  walk is unchanged, and a test pins that.
- `account_sim.simulate()` is not edited. Its `ranker` hook carries a second, independent copy of
  the cap for gate R2.
- `lib/harness.py` is untouched.

## Population and basis, fixed here

- **Era.** The current era, resolved by `lib/era.py` and named in the report header. A wrong or
  thin era is refused.
- **Dates.** Signal dates before 2026-09-23 only. Later dates belong to open forward reads, and
  this study reads none of them.
- **Decision population.** PRIMARY dense episodes, as `account_sim` defines them
  (`episode_max_gap` 5, `episode_min_dates` 10).
- **Check population.** SECONDARY, the full sparse book. The configuration must meet the bounds on
  both.
- **Control.** `--era v3`: the realized walk only, printed and never scored.

### Resampling method

The method is `ruin_bound`'s, unchanged: a stationary block bootstrap over sessions (Politis and
Romano 1994), with the account walked again on every path.

- **Unit.** A session, carrying its ranked picks. A position travels with its entry session and
  keeps its own exit offset and daily marks.
- **Paths.** 5,000 per configuration per overlay. Seed **20261224**, the registration date.
- **Primary L** = max(20, the 75th percentile of held sessions on the graded configuration's
  realized PRIMARY walk, rounded up to a multiple of 5). It is printed before any result.
- **Sensitivity L** = half and 1.5 times the primary L, each rounded up to a multiple of 5.
- **Readable.** An L is read only where H / L is at least 8. Any other L is printed, labelled too
  few blocks, and not read.

### Stress overlays

These are `ruin_bound`'s, unchanged.

| Overlay | What it does |
|---|---|
| O0 | None. The resample alone |
| O1, correlated gap | Once per path, at the session with the most reserved capital, every open long-delta position loses the smaller of its max loss and 10% of its delta-notional |
| O2, total loss | At the same session, every open position loses its full max loss |
| O3, live density | Blocks are drawn only from sessions that carry picks, so every session emits |

## Plan-time observations, disclosed

**The exception.** The [feasibility plan](../../account-sim-feasibility-plan.md) caps new arms on
this era at three, and `ruin_bound` used all three. The operator approved this study as a one-off
fourth on 2026-12-24. The plan's trial ledger held more than 70 configurations, and `ruin_bound`
added 24. This study adds one graded configuration and four printed ones.

**What was known before this file was written.**

| Fact | Value | Source |
|---|---|---|
| `ruin_bound`, $1,000 budget and stop, $25,000, no open-position limit | `NO CELL MEETS THE BOUNDS`, on three runs | Its [record](../../study-results/f4_deployment/ruin_bound.md) |
| Sessions H at the $1,000 budget, both populations | 745 | `ruin_bound` report of 2026-11-27 |
| Signal dates, PRIMARY / SECONDARY | 204 / 281 | Same report |
| p75 of held sessions, `ruin_bound`'s N150-F1 cell at $500 | 56, so its L was 60 | Same report |
| Picks kept under a cap of three, of the top three a day | 50 of 574, on 46 dates | A rough count on 2026-12-24, stored exits, no cash limit |
| The same count on era v3 | 31 of 217, on 22 dates | Same count |
| Most positions open at once with no cap | 68 | Same count |
| Three stops at the $1,160 mean stop loss | $3,480, or 26.8% of $13,000 | The card's own arithmetic |

- The drafter also saw that report's reserved-over-equity table and its R2 position counts. Both
  are for a $25,000 account with no cap.
- The rough count read tickers, dates and stored holding days. It read no profit, loss or
  drawdown.
- No walk of the capped book had been run, on any account, before this file was written.
- **Source of the idea.** The cap came from arithmetic on one figure of this book, its mean stop
  loss. So the window is not clean of the idea's source, and no clean window exists for it.
- **The drafter's expectation, told to the operator before the build:** the account does not meet
  the bounds, because one more loss after three joint stops passes 30%.

## What it compares

One configuration is graded. Four more are printed as context and are never candidates.

| Label | Open-position cap | One per ticker | Floor | Delta caps | Role |
|---|---|---|---|---|---|
| `C3` | 3 | yes | F1 | none | **Graded** |
| `NOCAP` | none | no | F1 | none | Context: what the cap changes |
| `C2` | 2 | yes | F1 | none | Context |
| `C1` | 1 | yes | F1 | none | Context |
| `C3-TIGHT` | 3 | yes | F2 | 0.25 per position, 2.50 net | Context: the tracked caps as refusals |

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

### Calibration of the drawdown clause

A 95th percentile from about a dozen blocks of one history is a weak estimate. The report prints
how weak before it prints any outcome ([design checks 3 and
4](../README.md#design-checks-from-the-2026-11-28-reviews)).

**The simulated book.** Each simulated history has H sessions and is walked under `C3`.

- A session carries a card with probability q, the share of PRIMARY sessions that carry picks.
- A card has three picks. Each pick copies the ticker, holding period and reserve of one real
  first-three candidate, drawn at random. A card never repeats a ticker.
- The market is calm or stressed. It is stressed on 20% of sessions, in spells of 20 sessions on
  average.
- A pick entered in a calm session stops with probability `s`. In a stressed session it stops with
  probability twice `s`, at most 0.95.
- A stopped pick books a loss of $1,160. Any other pick books a gain of $600. Its daily marks run
  in a straight line from zero to that figure.

The $600 gain, the 20% and the 20 sessions are assumptions. They are not estimates from the book.

**The two plants.** `s` is set by bisection on [0.02, 0.90] so that the true p95 of max drawdown
equals a target, within 0.005. The true p95 comes from 2,000 independent histories, each walked
once in order.

| Plant | True p95 drawdown | It measures |
|---|---|---|
| Safe | 0.24 | The false-fail rate: how often clause B3 fails a safe book |
| Breach | 0.36 | The false-pass rate: how often clause B3 passes a breaching book |

**The test.** For 200 fresh histories of each plant, the study's own resample runs at the primary
L with 500 paths, and reads clause B3 on its point estimate. The calibration seed is 20261225.

**What it gates.** A rate above 0.20 marks that side of the verdict `NOT RELIABLE`, as
[Verdicts](#verdicts-worded-now) states. If bisection cannot reach a target, that side is marked
`NOT RELIABLE` too.

The calibration covers clause B3 only. Clauses B1, B2, B4 and B5 are not calibrated, and the
report says so.

## Gates

A failing gate exits non-zero and prints no verdict.

- **R0, era.** `lib/era.py` refuses a wrong or thin era.
- **P1, final sample.** No ladder-eligible row dated before 2026-09-23 is still pending at the
  export's as-of date. A pending row would change the sample on a later run.
- **R1, cost coverage.** Every position taken on a realized walk carries `cost_total` and
  `cost_basis`.
- **R2, identity.** For each of the five lines and both populations, the vectorised walk on the
  series in order equals `account_sim.simulate()` with the independent cap in its `ranker` hook.
  It compares the positions taken, the realized max drawdown and the marked max drawdown. The
  marked figure may differ by one cent per contract.
- **R3, ledger.** On every path and session, cash plus reserved equals capital plus realized, and
  cash is never negative.
- **R4, outcome blindness.** `account_sim`'s G2 to G5 pass on this account. On every realized
  walk, every outcome after a cut session is scrambled, and no decision up to the cut may change.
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
| `UNDERPOWERED` | H / L is below 8 at the primary L on PRIMARY |
| `DOES NOT MEET THE BOUNDS — NOT RELIABLE` | A clause fails, B3 is the only failing clause, and the false-fail rate is above 0.20 or was not measured |
| `DOES NOT MEET THE BOUNDS` | A clause fails |
| `MEETS THE BOUNDS — NOT RELIABLE` | Every clause holds, and the false-pass rate is above 0.20 or was not measured |
| `MEETS THE BOUNDS` | Every clause holds |

- Every token describes this one history, resampled. None is a statement about future markets.
- A `MEETS` verdict needs an independent rebuild before anyone cites it ([design check
  13](../README.md#design-checks-from-the-2026-11-28-reviews)).
- The v3 control prints realized walks only. No line of it is scored.

## Anti-tuning

- No bound, overlay size, block rule, seed, path count or calibration assumption changes after
  this file is committed.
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
| 7 | Base rates beside count tables | The calibration's false-fail and false-pass rates are the base rates of clause B3 |
| 8 | Fix every date | Signal dates before 2026-09-23; gate P1 makes the sample final |
| 9 | Window clean of the idea's source | It is not, and none exists. Disclosed above |
| 10 | Data gates not circular | R2 compares two separate implementations. P1 reads the export's own pending flag |
| 11 | Named mutation tests | Listed below |
| 12 | Cache state and exit marks | The study reads stored daily marks, not the option cache. Exit marks are not capped to the closing quote; `next-steps` item 22 found about 3% of rows would change exit day. The report prints that limit |
| 13 | Independent review of a positive | Required for any `MEETS` verdict |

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

The execution delay, the bootstrap unit and the pairing of a position with its own marks are
`ruin_bound`'s and stay pinned by `tests/test_ruin_bound.py`.

## What could ship

Nothing ships from this study.

- **`MEETS THE BOUNDS`** does not permit a higher cap, a wider stop or more size. It is one
  history, read after more than 90 earlier configurations.
- **`DOES NOT MEET THE BOUNDS`** tells the operator the cap is not enough at this stop and
  capital. The choices are a smaller stop, fewer positions or more capital. Each is a separate
  ruling, and no context line here decides it.
- **Known gaps between the walk and the live card.** The walk's book holds card picks only. It has
  no hedge, no hand-opened trade and no position from outside the card. Its count is never stale,
  while the card reads the last broker pull.
