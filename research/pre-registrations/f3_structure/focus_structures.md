## focus_structures — on five focus tickers, does any option structure beat the same shares?

<!-- outcome:start -->
> Latest outcome: run 2026-12-23. `ARM A` to `ARM D` `NULL`, `ARM E` and `ARM F` `UNDERPOWERED`,
> `T1` and `T2` `UNDERPOWERED-BY-DESIGN`. Nothing ships. The forward read is `STILL-OPEN`.
<!-- outcome:end -->

_Registered 2026-12-23, before any module exists or any outcome of these rules is printed._

**STATUS: ACCEPTED 2026-12-23. The operator approved the plan (tickers, yardstick, structures); the
drafter's defaults fill the rest. A revisit after a result is a NEW registration, never an edit.**

## The question

The operator wants to follow a few names: NVDA, GOOGL, SMH, TSM and GLD, with ANT later. Two
questions are graded separately.

| Part | Question | Comparator |
|---|---|---|
| 1, direction | Does going long above the 50-day average and short below it beat a constant position? Does the short side make money alone? | the same shares at the rule's own average position |
| 2, structure | Does any of six option structures, opened every week, beat the shares it stands in for? | shares matched to the position's delta each day, financed at the T-bill rate |

## What this study is not

- **Not a test of the analysis picks.** No analysis row, flow field or model output is read.
- **Not a ticker ranking.** The five names are pooled. Per-ticker lines are printed, never graded.
- **Not an exit study.** The shipped exits apply, and no exit value is varied.
- **Not a test of selling naked options.** The single leg in ARMS E and F is bought.
- **Not a test of whether these names will rise.** Matched shares remove most of that question.
  Cached deltas ignore the usual fall in implied volatility when a stock rises, so some direction
  stays in. Clause 6 checks for it.
- **Not a ship decision.** See [What could ship](#what-could-ship).

## Definitions

- **D, F.** D is the first session of an ISO week. F is the next session. Strikes are chosen from
  prices up to D's close. Every leg fills on F.
- **RV60.** The annualised standard deviation of the 60 daily log returns ending on D (252 days).
- **Model delta and model price.** Black-Scholes with zero rate and RV60. They choose strikes only.
  No model price ever enters a fill, a mark or a P&L.
- **Good quote.** A closing quote that is two-sided and is not junk under production's
  `simulate._is_junk_quote`. Its **mid** is the price.
- **R.** Net dollars divided by $1,000, for every arm. $1,000 is the operator's stop.
- **Hedged P&L.** The option position's daily P&L, minus the P&L of the matched shares, plus
  financing. For a day from t to t+1:
  `dV - 100*delta_t*(S_t+1 - S_t + dividend) + (100*delta_t*S_t - V_t) * r_t * days/365`.
  `V` is the position's dollar value and `r` is the 13-week T-bill yield (`^IRX`). Commission is
  charged on the option legs. The shares pay no cost, which favours the shares.
- **DTE.** Calendar days from F to the expiry.
- **theta.** The sum of an arm's hedged P&L in R, divided by its number of trades.

## Dependencies

- **Share prices.** `backtests/focus_structures/<TICKER>.csv`, from yfinance: `date`, `close`
  (split-adjusted, not dividend-adjusted), `adj_close`, `dividend`. Part 2 uses `close` and
  `dividend`. Part 1 returns use `adj_close`, and its average uses `close`.
- **T-bill yield.** `backtests/focus_structures/IRX.csv`, `close` in percent, divided by 100. The
  value used is the latest one on or before the day.
- **Option prices.** `backtests/option_history_cache/`. The run prints the file count, the skip-list
  count and one hash over the names and sizes of the files the graded trades use.
- `lib/harness.py::replay` scans the exits, unedited. `book.DEBIT_PROD` and `book.CREDIT_PROD` are
  its settings. F is passed as its start date, so its grid starts the session after F and the 0.75
  time exit counts from F. The `BEAR_HE` override of production is not applied.
- `daily_vol_structure.walk_strike` picks the listed strike. `mechanical_benchmark.monthly_for`
  picks the expiry.
- `lib/pbo.py` computes the PBO.
- Forward windows of other studies are not read: no price after 2026-09-22 enters Part 1 or the
  in-sample Part 2.

## Population and basis, fixed here

- **Tickers.** NVDA, GOOGL, SMH, TSM, GLD. GOOGL stands for Alphabet.
- **NVDA starts on 2024-06-10,** the first session after its 10-for-1 split, so no trade spans a
  split.
- **ANT is excluded in-sample.** Its options have traded since 2026-11-23. It is printed in the
  forward read from its 60th session, on its own line, and never pooled.
- **Part 2 window.** D from 2024-01-08. The cut is 2026-09-22. A trade whose planned last session
  falls after the cut is not taken, whatever its actual exit would have been.
- **Part 1 window.** Each ticker from its first session with a 50-day average, not before
  2000-06-05, to 2026-09-22. Returns are total returns.
- **Costs.** $0.65 per contract per side, slippage 0 (the operator fills at mid). Part 1 pays 5
  basis points of the position traded.

## Plan-time observations, disclosed

- These names were chosen by the operator after they had risen. Raw profit is therefore biased
  upward on bullish arms and downward on bearish arms. The graded statistic removes direction.
- Daily return correlations, 2024-01 to 2026-08: NVDA, SMH and TSM 0.68 to 0.83 with each other;
  GOOGL 0.36 to 0.42 with them; GLD 0.10 to 0.21.
- Seen before this file: `focus_list` v4 `FOCUS-BEATS-CARD` and v3 `NULL`; `daily_vol_structure`
  all 144 QQQ and SMH cells `NULL`; `structure_sweep` `WIDE-NET-NULL`; `spy_put_write` `NULL`;
  `tail_rebound_etf` `NO-EDGE` on SMH; the unregistered SMH calendar look of 2026-11-21.
- Expectation: options cost slightly more than the move they insure (Coval and Shumway 2001; Bakshi
  and Kapadia 2003). Bought structures should lean negative and ARM B positive. Most arms are
  expected to fail.

## What it compares

| Arm | Trade | Expiry (monthly) | Strikes | Exit |
|---|---|---|---|---|
| A | bull call spread | nearest 65 days | buy 0.50 delta, sell 0.25 delta | `DEBIT_PROD` |
| B | bull put spread, sold | nearest 50 days | sell 0.15 delta, buy $10 lower | `CREDIT_PROD` |
| C | PMCC | long: first January or June monthly at least 180 days out; short: nearest 35 days | buy 0.75 delta call, sell 0.25 delta call | $1,000 stop only |
| D | bear put spread | nearest 65 days | buy 0.50 delta, sell 0.25 delta | `DEBIT_PROD` |
| E | long call + bear put spread | nearest 65 days | put spread: buy 0.30, sell 0.10 delta; call: see below | `DEBIT_PROD` |
| F | long put + bull call spread | nearest 65 days | mirror of E | `DEBIT_PROD` |

Rules common to every arm:

- One contract per leg, each week, each ticker. Strikes sit on a $5 grid.
- The harness's $1,000 dollar stop applies to every arm.
- Every trade closes no later than the session before its nearest expiry. If that session has no mark,
  the exit is the last marked session, the hedge ends that day too, and the count is printed.
- Expiry bands for `monthly_for`, in days from F: B 25 to 122, C short leg 15 to 122, others 25 to 122.
- The stop cannot fire on ARM B, which risks less than $1,000. On ARM C it can fire within days on a
  high-priced long call. Both are printed as exit counts.
- The $5 grid is coarse for GLD. Near $190, one step is about 0.20 delta, so A and D there are often $5
  wide and sell nearer 0.31 delta. Median entry deltas are printed.
- **A and D budget.** Move the sold strike toward the bought strike, $5 at a time, until the model
  debit is at most $10.00 a share or the strikes are $5 apart.
- **E and F budget.** Narrow the spread the same way until its model debit is at most $4.00. Then
  start the single leg at its 0.50 delta strike and move it out of the money, $5 at a time, until
  the whole model debit is at most $10.00.
- **B width.** If the listed-strike walk makes the spread anything but $10 wide, the trade is dropped
  as `degenerate`.
- **Two legs that land on one strike** are first forced $5 apart, the sold leg moving out. If the
  listed-strike walk still joins or crosses them, the trade is dropped as `degenerate`.

Pricing:

- **Entry.** Every leg needs a good quote on F, or the trade is dropped and counted. Quotes priced
  against strike order are refused.
- **Marks.** The mid of a good quote. A leg with no bid and an ask of $0.50 or less is marked at
  half its ask. On any other day the position has no mark, no exit can fire, and the hedge carries
  the last value.
- **Delta.** Barchart's cached closing delta. A zero or missing delta carries the last valid one. No
  valid delta on F drops the trade.

Printed, never graded: each ticker; D above or below the ticker's 50-day average; the 45-day expiry
for A, D, E and F; raw R, best and worst excursion; results without each sell-off window; the peak
sum of money at risk against $13,000; and GLD alone from 2022-03-01 to 2023-12-31.

## How it is judged

**Why hedged P&L by calendar week.** Weekly trades overlap for about seven weeks, so trade results are
not independent. Hedged P&L assigned to the week in which it occurs does not overlap.

- **Part 2 test.** Sum each arm's hedged P&L across tickers by ISO week. Group the weeks into
  consecutive four-week blocks from the first week; a short last block is merged into the one
  before. Test the block sums against zero with a two-sided t-test. Scale the mean and its CI95 to
  theta. Six arms, Holm at 0.05. An arm that fails GN stays in the six.
- **Part 1 tests.** `T1` is the monthly sum of `(w - w_mean) * excess return`, net of cost. `w` is
  +1 or -1 from the prior close, and `w_mean` is the ticker's own average `w`. `T2` is the monthly sum
  of minus the excess return on days with `w = -1`, net of cost. Tickers present are equally weighted.
  Months are grouped in threes and tested the same way. Two tests, Holm at 0.05.
- **Smallest effect seen.** `MDE = (t(1 - 0.05/(2m)) + t(0.80)) * standard error`, with m tests in the
  Holm family and block count minus one degrees of freedom. This is 80% power at Holm's first step. It
  is printed beside every verdict. The reference effect is 0.10 R a trade in Part 2 and 5% a year in
  Part 1.
- **Part 1 is `UNDERPOWERED-BY-DESIGN` unless it rejects.** Simulated prices at assumed volatilities
  put its MDE well above 5% a year. It is run because bear trades need whatever answer it can give.
- **PBO.** Eighteen cells: six arms, each on all weeks, on D above the average, and on D below it.
  The metric is theta itself: hedged R over trades opened, by `pbo.ratio_metric`. S = 16, with zero weeks
  added in front by `pbo.pad_head`.

## Gates

- **GE.** Every price file reaches 2026-09-22, or the run refuses with exit 3.
- **GA.** While any primary trade awaits an uncached contract, no outcome is computed and the run prints
  `NOT BUILT — AWAITING SCRAPE`. A trade is final once each leg is cached or proven unlisted.
  - Resolved at build (2026-12-23), before any Part 2 outcome: a delta strike is the exact-delta strike
    from the formula, rounded to the nearest $5. It is not the grid strike whose delta is closest.
  - Resolved at build (2026-12-23), before any Part 2 outcome: a live contract whose feed came back
    empty in two or more separate runs counts as proven unlisted. The module names them in
    `EMPTY_FEED`.
  - Resolved at build (2026-12-23), before any Part 2 outcome: the June 2027 monthly expires on
    Thursday the 17th, because the exchange closes on the 18th. `monthly_expiries` had named the 18th.
- **GS.** Selection repeated on data cut at D (prices) and F (listing) returns the same strikes.
- **GC.** 20,000 simulated weekly series, seed 20261223, with t5 shocks, GARCH(0.10, 0.85) and no
  effect. At a nominal two-sided 5% the t-test must reject at most 6.5%, and must find a planted
  effect of 4 standard errors in at least 90%. A failure refuses with exit 2.
- **GC-SKEW.** The same count of left-skewed series with no effect: a unit normal, minus an
  exponential loss of mean 8 in 2% of weeks, centred. If the upper tail rejects more than 3.5% at a
  nominal 2.5%, the test cannot vouch for a premium-selling arm. ARM B then fails clause 7.
- **GP.** The spot from the share file is within 1% of the option file's `Price~` on at least 98% of
  entries, or the run refuses with exit 2.
- **GN.** An arm needs 200 trades and 80 signal weeks, or it prints `UNDERPOWERED`.

## Mechanics tests, before the first run

Each has a test that fails when the rule is broken: strikes blind to prices after D; fill on F; the
hedge uses the delta of day t, not t+1; the financing sign; the dividend sign; a junk quote never
exits; the block unit; Holm; `w` set at the prior close; nothing after the cut is readable.

## Bar for a candidate

In plain words: after the share move is removed, the arm earned more than luck explains, and it also made
money outright. All of these, for one arm:

1. theta is above zero and Holm rejects.
2. The arm's raw mean R is above zero, so it made money, not only lost less than short shares.
   ARM D is unlikely to pass this on names chosen for having risen.
3. theta stays above zero without each ticker in turn.
4. Hedged P&L stays above zero without the weeks of each sell-off window
   (`daily_vol_structure.SELLOFF_WINDOWS`: March to April 2025, February to April 2026).
5. PBO is below 0.5.
6. The intercept stays above zero when weekly hedged P&L is regressed on the five tickers' weekly
   returns.
7. ARM B only: GC-SKEW passes.

No `CANDIDATE`, `BEATS-SHARES` or `PAYS` is cited until an independent agent has re-derived it from the
quotes.

## Verdicts, worded now

The first line that fits is printed.

| Part 2 word | When |
|---|---|
| `UNDERPOWERED` | GN fails |
| `CANDIDATE` | every clause holds |
| `BEATS-SHARES, NOT A CANDIDATE` | clause 1 holds and another fails; the failed clauses are named |
| `CONTRARY` | theta is below zero and Holm rejects |
| `UNDERPOWERED` | Holm does not reject and the MDE is above 0.10 R |
| `NULL` | Holm does not reject and the MDE is 0.10 R or less |

| Part 1 word | When |
|---|---|
| `PAYS` | the mean is above zero and Holm rejects |
| `CONTRARY` | the mean is below zero and Holm rejects |
| `UNDERPOWERED-BY-DESIGN` | Holm does not reject and the MDE is above 5% a year |
| `NULL` | Holm does not reject and the MDE is 5% a year or less |

**Forward read.** Exactly the first 52 signal weeks from 2026-12-28, whatever day the read runs. It runs
once, when all 52 have passed their planned last session. It repeats the Part 2 test on all six arms,
Holm across the six. The forward floor is 150 trades and 45 signal weeks in place of GN.

| Forward word | When |
|---|---|
| `UNDERPOWERED` | the forward floor fails |
| `FORWARD-CONFIRMED` | the arm was a `CANDIDATE`, forward theta is above zero and Holm rejects |
| `NOT-CONFIRMED` | the arm was a `CANDIDATE` and the line above does not hold |
| `DESCRIPTIVE` | the arm was not a `CANDIDATE` |
| `STILL-OPEN` | the 52 weeks are not complete; counts only |
| `LAPSED` | not read by 2028-12-31 |

## Anti-tuning

- No delta, day count, budget, grid step, exit or ticker changes after a number is seen.
- A printed cell that looks good is not a finding. It needs its own registration on later dates.
- `CONTRARY` on a bought structure is not evidence for selling it, because that sells crash risk this
  window barely holds.

## What could ship

Nothing. A `CANDIDATE` waits for its forward read. Only then may the operator consider a change to
`docs/deployment-rules.md`.
