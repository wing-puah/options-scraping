## weak_close_reversal — does a US equity ETF still bounce the session after a close near its low?

<!-- outcome:start -->
> Latest outcome: `>>> weak_close_reversal C (SPY, QQQ and IWM next-session return after IBS <= 0.20, close to close, net 2 bps a side, vs other sessions, signals 2013-05-13 to 2026-12-22): UNDERPOWERED <<<` (`Delta +8.49 bps  CI95 [-2.39 bps, +20.06 bps]  p 0.1288`, gross `+12.49 bps`). The interval spans zero and does not exclude `REF_NET`, 18.80 bps. `GC` and `GPW` pass. `>>> weak_close_reversal FORWARD (signal sessions from 2026-12-23, confidence sequence): STILL-OPEN <<<`, 0 event dates — era none (daily market bars only), bars to 2026-12-23, first graded run 2026-12-24 from a clean tree at `b3cac1f` · [record](../../../study-results/f1_selection/signal/weak_close_reversal.md)
<!-- outcome:end -->

_Registered 2026-12-24._

**STATUS: REGISTERED 2026-12-24, accepted by default on the drafter's defaults; NOT YET RUN.** The
operator approved the plan. The design comes from a written build spec. Where the spec left a gap,
the drafter filled it with a conservative conventional choice, tagged `Resolved at draft
(2026-12-24)` beside the rule. No return conditional on the signal had been computed on real data,
on any ETF or in any window, before this file was written.

**SECOND READ: PASS WITH FIXES, 2026-12-24.** A fresh second reader checked this file before any
outcome. Its seven blockers and twelve fixes are folded in, tagged `Resolved at second read
(2026-12-24)` beside each rule.

## The question

A 2013 paper found that US equity ETFs rise more than usual in the session after a weak close. A
weak close is one near the bottom of that day's range. Does the effect still pay, net of costs, in
the years after the paper?

**Graded question.** After SPY, QQQ or IWM closes in the bottom fifth of its day's range, is its
next session's return higher than on that ETF's other sessions?

- **Signal.** The internal bar strength, [`IBS`](../../../glossary.md#ibs), at or below 0.20.
- **Hold.** One session, from the signal close to the next close.
- **Years graded.** Signal sessions from 2013-05-13 to 2026-12-22. All fall after the paper's sample.
- **A yes** opens a separate registration on option costs. It trades nothing.
- **A `NULL`** closes the idea on these ETFs at the published size.

## What this study is not

- **Not an option study.** It reads ETF bars only. It prices no option and reads no play, tier, R or
  backtest row.
- **Not a tail-event study.** [`tail_rebound_etf`](../regime/tail_rebound_etf.md) graded 21 sessions
  after rare falls in QQQ and SMH. Its nearest cells are the 5-session arms and the `OPEN` entry.
- **Not the dip rule.** [`spy_dip_forward`](spy_dip_forward.md) graded 21 sessions after a close
  below the 50-day average. Its nearest cell is `DN3`, three lower closes, at 5 sessions.
- **Not a calendar rule.** [`calendar_drift`](calendar_drift.md) is the model for this design. Its
  windows come from the calendar, and this signal comes from price.
- **Not a test of the rest of the paper.** The short side, the RSI filter and the volume split are
  not tested.
- **Not a parameter search.** One threshold, one hold and one universe are graded.
- **Not pooled across eras.** The inputs are market data with no prompt version.

**It is an exception to a proposed closure.** The study times an entry from a market state. Item 28
of [`next-steps.md`](../../../next-steps.md#close-state-forecast-family) proposes to close that
family to new registrations. The operator approved an exception on 2026-12-24. The exception rests
on power alone: this design can see an effect of the published size.

`Resolved at second read (2026-12-24)`: **the limit of that argument.** The published size is the
in-sample size. The audit shows the annual return falling from 18.19% to 5.05%. So the true effect
is probably smaller than the one this power covers.

## Definitions

### Price basis

- **Source.** Daily bars from yfinance with `auto_adjust=False`, from each ETF's first session.
- **Cache.** `backtests/weak_close_reversal/{SPY,QQQ,IWM,SMH}.csv`, with columns `date`, `open`,
  `high`, `low`, `close` and `adj_close`.
- **Raw prices.** `O`, `H`, `L` and `C` are the unadjusted open, high, low and close. The signal
  reads only these.
- **Adjusted close.** `A` is `adj_close`. The graded return reads it, so a dividend is not a loss.
- **Calendar.** The union of the graded ETFs' sessions. Distances in sessions are counted on it.

### The signal

- **IBS.** `IBS_s = (C_s − L_s) / (H_s − L_s)` on session s. Zero is a close at the low. One is a
  close at the high.
- **No range.** When `H_s == L_s`, IBS is undefined and the session leaves that ETF's sample.
- **Event.** `IBS_s <= THRESHOLD + 1e-5`, with `THRESHOLD = 0.20`. `Resolved at second read
  (2026-12-24)`: the tolerance absorbs feed rounding, so a true tie is an event. SPY on 2013-06-11
  is exactly 0.36 / 1.80 in cents, but the stored prices give 0.2000017.
- **Printed only.** The same reads at `IBS_s < 0.10`.

### The two clocks

| Clock | Buy | Sell | Return | Role |
|---|---|---|---|---|
| `C` | Close of s | Close of s+1 | `R_C(s) = A_{s+1} / A_s − 1` | Graded |
| `O` | Open of s+1 | Close of s+1 | `R_O(s) = C_{s+1} / O_{s+1} − 1`, raw prices | Printed only |

- **`Resolved at second read (2026-12-24)`: the next session.** s+1 is the next session on the union
  calendar. If the ETF has no valid bar on s or s+1, the return is undefined and s is not eligible.
- **Overnight piece, printed only.** `R_N(s) = (1 + R_C(s)) / (C_{s+1} / O_{s+1}) − 1`.
- **Clock `C` is not shown to be executable.** The signal needs the same close it trades at. `C` is
  graded as a replication of the published effect. This is disclosed, not corrected.
- **What `O` adds.** A trader who acts after the close can trade `O`. If the gain sits overnight,
  `O` will not show it.

### Cost

- **Cost.** `COST = 0.0004` per event session, which is 2 bps a side.
- **Every event session pays it.** Two event sessions in a row each pay a full round trip. A real
  holder would not trade between them, so this is conservative.
- **Other sessions pay nothing.**

### The graded statistic

- **Eligible session.** IBS is defined, the clock's return is defined, and the signal session is
  inside the population.
- **Per-ETF delta.** The mean of `R − COST` over the ETF's event sessions, minus the mean of `R`
  over that ETF's other eligible sessions.
- **`Delta`.** The equal-weight mean of the three per-ETF deltas. It is never a pooled mean of raw
  returns.
- **Why per ETF.** Pooling would credit the signal with return differences between the ETFs.

### The reference effect

`REF_NET = 0.00188`, or 18.8 bps. It is the mean of the paper's three US bottom-bucket figures
(22.8 bps gross) less `COST`.

- It is the published in-sample size. The verdict table uses it to separate `NULL` from
  `UNDERPOWERED`.
- `Resolved at second read (2026-12-24)`: a decayed effect will most likely print `NULL`, even if it
  is real. `UNDERPOWERED` from row 7 is rare.
- **`Resolved at second read (2026-12-24)`: the basis.** The paper's 22.8 bps is a bucket mean, not
  an excess over other sessions. The table sets it beside an approximate excess. `REF_NET` stays at
  18.8 bps.

| Paper's Table 3, bps | SPY | QQQ | IWM | Mean |
|---|---|---|---|---|
| Bottom bucket | 17.7 | 25.4 | 25.3 | 22.8 |
| Plain average of the other four buckets | 1.2 | −1.2 | −1.8 | |
| Bottom bucket less the others, approximate | 16.5 | 26.6 | 27.1 | 23.4 |

- **Why approximate.** The paper does not publish bucket sizes, so the other four buckets are
  averaged with equal weight.
- **For scale.** The second reader computed the unconditional daily means over `PRIOR`: SPY 4.1,
  QQQ 3.1 and IWM 4.2 bps.

## Dependencies

- yfinance, with `--refresh` only. The cache is already on disk to 2026-12-23. Forward runs pass
  `--refresh` first, or the forward population never grows.
- `Resolved at second read (2026-12-24)`: **what a refresh may change.** `--refresh` keeps a bar
  dated on the fetch day only after 16:30 New York time. It appends sessions after 2026-12-23 and
  never rewrites earlier `open`, `high`, `low` or `close`. Returns that cross the join use adjusted
  closes from one fetch.
- `scripts/backtest_study/f1_selection/regime/tail_breach.py::ratio_problems`, imported unchanged,
  for gate `GE`.
- `scripts/backtest_study/lib/confidence_sequence.py::sequence`, imported unchanged, for the forward
  read.
- `scripts/backtest_study/lib/pbo.py::cscv`, for a printed-only line.
- `scripts/backtest_study/lib/era.py`, for the era check.
- No Barchart call, no Sheets export, no option price and no backtest row.

## Population and basis, fixed here

- **Era.** Only the default era `current` runs. Any other `STUDY_ERA` refuses (exit 2).
- **Seal.** The [holdout seal](../../f4_deployment/holdout_seal.md) binds emitted plays' signal
  dates. This study reads no play, so the seal does not apply.
- **Graded universe.** `SPY`, `QQQ` and `IWM`. These are the US ETFs in the paper.
- **`SMH`.** Printed only. It is not in the paper.

Populations are split by signal session, never by return date.

| Population | Signal sessions | Role |
|---|---|---|
| `PRIOR` | First session to 2013-05-10 | The paper's own sample; printed only |
| `GRADED` | 2013-05-13 to 2026-12-22, inclusive | The sample verdict |
| `FORWARD` | From 2026-12-23 on | The forward verdict |

- **`GRADED` is final now.** Its last return ends at the 2026-12-23 close, on disk at registration.
  A later refresh can only grow `FORWARD`.
- `Resolved at second read (2026-12-24)`: **the raw rows are pinned.** The report prints a sha256 of
  each file's raw rows to 2026-12-23. `GE` refuses when a graded file's hash differs from the table
  below.
- **`FORWARD` is untouched.** Its first return ends at the 2026-12-24 close. This file was written
  before that session opened in New York.
- `Resolved at second read (2026-12-24)`: **one flag was already on disk.** The 2026-12-23 bar, and
  so its event flag, was in the cache when this file was written. Its return was not.
- **Report header.** The report prints `era: current (inputs are unversioned market data)`, each
  file's session range, the git sha, the dirty flag and every input file read.

### The pinned raw rows

`Resolved at second read (2026-12-24)`. The hash covers each row of
`backtests/weak_close_reversal/<ETF>.csv` dated on or before 2026-12-23:

1. Take the first five comma-separated fields of the line exactly as stored: `date`, `open`, `high`,
   `low`, `close`.
2. Join the rows with `\n`, with no header and no trailing newline.
3. Encode as UTF-8 and take the sha256 hex digest.

| ETF | Rows | sha256 |
|---|---|---|
| SPY | 8,534 | `0a36e74b8bc3b660b498cc6562b352d5c049bcea7ed12d83492b713007586c8c` |
| QQQ | 6,992 | `24b456ccbfa4d890f07706565d6311721f74069cac7349369fea64742875bc53` |
| IWM | 6,684 | `43d7af1fc2ce0399b23cb5454fc730403f87c2f976a8c5e26bcef40e23d8990f` |
| SMH | 6,679 | `d33b5d91c2dee1a3fed553f1f2a263d14d4b6af425ae26c1f269b541f504b42a` |

SMH's hash is printed and recorded, but a mismatch on SMH never refuses the run.

## Plan-time observations, disclosed

### The published evidence seen

| Source | Rule and sample | What it reports |
|---|---|---|
| [Pagonidis (NAAIM, 2013)](https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf), read in full | IBS 0.2 or less, close to close, 33 ETFs, inception to 2013-05-12, no costs | Mean next-day return: SPY 0.177%, QQQ 0.254%, IWM 0.253% |
| [Quantpedia audit (2026)](https://quantpedia.com/buy-the-panic-skip-the-euphoria-the-internal-bar-strength-effect-thirteen-years-later-2013-2026/), long side | IBS below 0.10, 15 ETFs with QQQ and IWM, no costs | Annual return 18.19% in sample, 5.05% from 2013-05-13 to 2026-10-16 |
| The same audit | The same | Sharpe 2.24 in sample, 1.11 after |
| empiricalab post on QQQ (2026-11-16) | Buy IBS below 0.2, sell IBS above 0.8 | CAGR 16.0%, against 19.2% for buy-and-hold, since 2014 |

- **The paper's figures.** The definition is on its page 3, the long rule on page 4 and the returns
  in Table 3.
- **The paper's own warning.** Page 5 says the US effect "only appears to work on high-volume days".
  This study does not test that split.
- **The audit was read through a summarizing fetch.** Its figures are to be checked on the live page.
  It covers neither SPY nor SMH, and it reports no mean per trade.
- **The graded window is not unseen.** The audit read most of it on two of the three graded ETFs.
  So `CANDIDATE` is the ceiling here, and only the forward read is clean.
- **The drafter's expectation.** The audit suggests a large decay, so `NULL` is the likely outcome.

### Counts made for this file

These are event counts at the plan-time screen. No return was read with them.

| `GRADED` events | IBS < 0.20 (the screen) | IBS <= 0.20 (as drafted) | IBS <= 0.20 + 1e-5 (as registered) |
|---|---|---|---|
| SPY | 604 | 606 | 608 |
| QQQ | 597 | 597 | 599 |
| IWM | 681 | 682 | 684 |
| ETF-events | 1,882 | 1,885 | 1,891 |
| Dates with an event | 967 | 967 | 970 |
| Of them from 2022 | 366 | 366 | 366 |

- **Three columns.** The screen used a strict `<`, and the draft used `<=`. `Resolved at second read
  (2026-12-24)`: the last column adds the tolerance and is the registered rule.
- **Data check.** The drafter ran gate `GE`'s bar and ratio checks on the four files. The three
  graded files have no bad bar, no zero-range session and no ratio problem. SMH has two ratio steps
  just above 2%, on 2012-12-24 and 2015-12-21.

### Power, from a no-outcome screen

- **How it ran.** The screen simulated two no-effect worlds and planted an effect in each. It ran on
  scrambled pairings of flags and returns only.
- **What it found.** With leave-one-year-out and recency gates applied, 80% detection needs the
  planted net effects below.

| Null world | Planted net effect found in 80% of sims | Reference effect |
|---|---|---|
| A, flags moved | 11.8 bps | 18.8 bps |
| B, returns replaced at matched volatility | 13.6 bps | 18.8 bps |

- **The screen was easier than the graded test.** It used a one-sided 5% test. The graded rule needs
  the lower end of a two-sided 95% interval above zero. By normal arithmetic that raises the two
  figures by about an eighth. Both stay below the reference effect.
- **`Resolved at second read (2026-12-24)`: what the screen implies.** The standard error of `Delta`
  is near 5 bps. So an estimate above about 10 bps clears zero, and one below about 9 bps rules out
  the reference effect.
- **These are plan-time figures.** The graded run repeats the exercise on the final code, as gates
  `GC` and `GPW`.

### Other things seen or chosen while planning

- **Unconditional volatility** was computed on QQQ, SMH, SPY and IWM.
- **The 2026 market summary**, its index path and volatility, was read during planning.
- **The threshold** was chosen between 0.10 and 0.20 on power alone, before any outcome.

## What it compares

| Object | Object type | What it is | Role |
|---|---|---|---|
| `C` | arm | `Delta` on clock `C`, `GRADED` | The one graded arm |
| Other sessions | control | Each ETF's eligible non-event sessions | The reference `Delta` is measured from |
| Placebo | control | Every event flag moved 7 sessions later | Gate `GP` |
| `O` | descriptive cut | `Delta` on clock `O` | Printed only |
| `VOL-SCALED` | descriptive cut | `Delta` on returns divided by recent volatility | Qualifies a `CANDIDATE` |
| `PRIOR` | population scope | The paper's own sample | Printed only |
| `FORWARD` | population scope | Signal sessions from 2026-12-23 | The forward verdict |

### `C`

Hold an ETF from a weak close to the next close. `C` asks whether that session beats the same ETF's
other sessions, net of 2 bps a side, on the equal-weight mean of three ETFs.

There is one graded arm and one graded statistic. So there is no multiple-comparison correction.

### `VOL-SCALED`

`VOL-SCALED` divides every return by `sigma_s` and then computes `Delta`.

- **`sigma_s`** is the ETF's standard deviation over its 21 daily returns ending at the close of s.
  It is known at the signal.
- **`Resolved at second read (2026-12-24)`: how `sigma_s` is computed.** It is the sample standard
  deviation (ddof 1) of simple adjusted-close returns. A session with no `sigma_s` is not eligible
  for `VOL-SCALED`.
- **`Resolved at draft (2026-12-24)`: cost.** The event return is net of `COST` before the division.
- **Why it matters.** Weak closes cluster in volatile markets, which may pay more for bearing risk.
  A gain that vanishes here is pay for risk, not timing.

### Printed only, never graded

None of these moves a verdict word.

| Line | What it prints |
|---|---|
| Per ETF | Each graded ETF's own delta, and SMH's |
| Threshold | `Delta` at `IBS < 0.10` |
| Buckets | Mean next-session return in five fixed-width IBS buckets, for `PRIOR` and `GRADED` (the paper's Table 3) |
| Clock | `O` and the overnight piece `R_N` |
| Open quality | Share of sessions whose open equals the high or the low, per ETF |
| Horizons | Holds of 2 and 3 sessions |
| 2026 | The two halves of 2026 |
| Recency weight | `Delta` with a three-year half-life |
| Trend split | Events with the ETF above, or below, its own 200-session average at s |
| By year | `Delta` per signal year, beside the share of positive years expected with no effect |
| Block length | The graded interval with blocks of 1 and of 21 sessions |
| PBO | Thresholds {0.10, 0.20, 0.30} × holds {1, 2, 3}, by `cscv` |

- **`Resolved at draft (2026-12-24)`: longer holds.** `R_h(s) = A_{s+h} / A_s − 1`, with one `COST`
  per event session. A signal counts only when s+h is on or before 2026-12-23.
- **`Resolved at draft (2026-12-24)`: halves of 2026.** Signal sessions to 2026-06-30, and from
  2026-07-01 to 2026-12-22.
- **`Resolved at draft (2026-12-24)`: recency weight.** Each session weighs `0.5^(age / 3)`. Age is
  in years, back from the last `GRADED` signal session.
- **`Resolved at draft (2026-12-24)`: the by-year base rate.** It comes from the no-effect sims of
  gate `GC`.
- **`Resolved at draft (2026-12-24)`: PBO rows and metric.** Rows are `GRADED` sessions with a
  complete 3-session hold. `S = 16`, and the oldest rows drop until 16 divides the count. The metric
  is each cell's `Delta` divided by its hold. At the graded cell that is `Delta` itself.
- **PBO is not a veto.** The graded cell was fixed before any outcome, not picked as the best.

## How it is judged

- **Statistic.** `Delta` on clock `C`, on `GRADED`.
- **Resampling unit.** A block of 5 consecutive sessions on the union calendar. Blocks are fixed,
  do not overlap, and are counted from the population's first session.
- **Joint draws.** Blocks are drawn with replacement. A drawn block brings all three ETFs' sessions,
  because the ETFs move together.
- **Each draw** recomputes every per-ETF delta from the drawn block sums, then averages them.
- `Resolved at second read (2026-12-24)`: **block count.** Each draw takes as many blocks as the
  population has. A last partial block is kept as a block. `GRADED` has 3,425 sessions, so 685 full
  blocks.
- `Resolved at second read (2026-12-24)`: **unusable draws.** A draw in which any ETF has no event,
  or no other session, is dropped and counted. If more than 1% are dropped, the interval is not
  finite.
- **Draws.** `BOOT_N = 10_000`, `SEED = 20261224`.
- **Interval.** The 2.5th and 97.5th percentiles of the draws, written `lo` and `hi` below.
- **p-value.** Two-sided: twice the smaller tail share at or beyond zero, capped at 1. This is the
  `tail_breach` convention that `calendar_drift.summarize` uses. It prints beside the interval and
  no verdict row reads it.

## Gates

### Refusal, before any statistic

- **`GE`, data.** A failure refuses with exit 3 and prints no verdict word.
  - Each graded file holds the 2026-12-23 session.
  - SPY starts on or before 1993-01-29, QQQ on or before 1999-03-10 and IWM on or before 2000-05-26.
  - `tail_breach.ratio_problems` finds no split-like step in the close-to-adjusted ratio.
  - `Resolved at second read (2026-12-24)`: each graded file's raw rows to 2026-12-23 match their
    [pinned sha256](#the-pinned-raw-rows).
- **Bad bars are dropped, not refused.** A bar with `H < L`, or a close outside `[L, H]` by more than
  1e-6 relative, is listed. Its session leaves the sample.
- **`Resolved at draft (2026-12-24)`: SMH never refuses the run.** It is printed only. Its data
  problems print as notes. Its two real dividends just above 2% would otherwise trip the shared 2%
  ratio limit.
- **Era.** Any era but `current` refuses (exit 2).
- **Not registered.** While the module's `REGISTERED` is `None`, the default run refuses to print any
  outcome. `--calibrate` runs `GE`, `GC` and `GPW` only.

### Can the test be trusted, and can it see the effect

Both gates use `CAL_SIMS = 2000` simulated samples, `CAL_DRAWS = 1000` bootstrap draws each and seed
20261224. Two no-effect worlds are built from the real data. Neither pairs a flag with its own
return.

| World | Flags | Returns |
|---|---|---|
| Null A | Every ETF's flags moved by one common circular offset, uniform, at least 22 sessions from either end | In place |
| Null B | In place | `sigma_s × z*` |

- **`z*`** is the standardized return from another date, by one common circular offset, demeaned per
  ETF. So null B keeps the higher volatility around weak closes and removes any effect.
- **`Resolved at second read (2026-12-24)`: null B's details.** The offset follows null A's rule.
  `z_s = R_C(s) / sigma_s`. Both offsets wrap within `GRADED`.
- **`Resolved at second read (2026-12-24)`: cost in the sims.** Sims charge no `COST`. The no-effect
  world therefore has a net effect of zero, and the planted world a net effect of exactly `REF_NET`.
- **`GC`, calibration.** `Resolved at second read (2026-12-24)`: the false-positive rate is the
  share of no-effect sims with `lo > 0`, before `GL` and `GR`. It must be at most 3.75% on both
  nulls (1.5 × the nominal 2.5%, as [`sector_momentum`](sector_momentum.md) GK). The rate with `GL`
  and `GR` applied prints beside it.
- **`GPW`, power.** A net effect of `REF_NET` is added to every event return in the same sims. At
  least 80% must print `CANDIDATE`, on both nulls.
- **`Resolved at second read (2026-12-24)`: power at half size.** `GPW` also prints power at half of
  `REF_NET`. That figure is ungated.
- **What a planted sim checks.** `lo > 0`, `GL` and `GR`. Adding a constant e to every event return
  moves each of those deltas by exactly e, so no second simulation is needed.
- **`Resolved at draft (2026-12-24)`: `GP` is left out of the sims.** `Resolved at second read
  (2026-12-24)`: this affects `GPW` only, because `GC` reads `lo > 0` alone. It overstates power, by
  at most the share of samples in which `GP` fails.

### Robustness, read only when `lo > 0`

- **`GL`, leave one year out.** Drop each calendar year of signals in turn and recompute `Delta`.
  `GL` passes when every estimate is above zero.
- **`Resolved at second read (2026-12-24)`: which year.** The year is the signal session's. Event
  and other sessions of that year both leave. 2013 and 2026 are partial years and each counts as a
  year.
- **`GR`, recency.** `Delta` over signal sessions from 2022-01-03 on. `GR` passes when the point
  estimate is above zero.
- **`GP`, placebo.** Move every event flag 7 sessions later. A moved flag stays only if that session
  is eligible and is not itself an event. `GP` passes when the placebo interval's lower bound is at
  or below zero.
- **`Resolved at draft (2026-12-24)`: the placebo's comparison set.** Placebo sessions are compared
  with eligible sessions that are neither placebo nor event sessions. Leaving real events in the
  reference would push the placebo down and make `GP` easier to pass. `calendar_drift` uses the same
  rule. Placebo sessions pay `COST`, and the bootstrap is the same.
- **`Resolved at second read (2026-12-24)`: which flags move.** Only `GRADED` flags are moved, along
  the union calendar. A flag moved past 2026-12-22 is dropped.

## Bar for a candidate

`CANDIDATE` needs all of these:

- `GE`, `GC` and `GPW` pass;
- `lo > 0` on `GRADED`;
- `GL`, `GP` and `GR` all pass.

`CANDIDATE` is the ceiling. A public audit has read this window through October 2026, so only the
forward read is untouched.

**Qualifier.** `Resolved at second read (2026-12-24)`: if the `VOL-SCALED` interval's lower bound is
at or below zero, the banner adds `(RISK PREMIUM)`. The option-cost registration then does not open
without a separate operator ruling. `spy_dip_forward` P was also filed as risk premium, not timing.

**Before anyone cites it.** An independent reviewer rebuilds the headline without the module's
functions, and runs the module on simulated data with no effect.

## Verdicts, worded now

### `C`, on `GRADED`

Read top to bottom. The first row that holds is the verdict.

| # | Condition | Word |
|---|---|---|
| 1 | `GC` or `GPW` fails, or the interval is not finite | `UNDERPOWERED` |
| 2 | `hi < 0` | `REVERSED` |
| 3 | `lo > 0`, and `GL`, `GP`, `GR` all pass | `CANDIDATE` |
| 4 | `lo > 0`, `GL` and `GP` pass, `GR` fails | `DECAYED` |
| 5 | `lo > 0`, `GL` or `GP` fails | `FRAGILE` |
| 6 | `hi < REF_NET` | `NULL` |
| 7 | Anything else | `UNDERPOWERED` |

What each word means, and what a trader would do:

| Word | Meaning | Action |
|---|---|---|
| `CANDIDATE` | The bounce still pays after publication, net of costs, without any single year, and since 2022 | Open the option-cost registration. With `(RISK PREMIUM)`, only on a separate operator ruling |
| [`DECAYED`](../../../glossary.md#decayed) | It paid over the whole window, but not since 2022 | None |
| `FRAGILE` | The interval clears zero, but one year carries it or a shifted signal pays too | None |
| `NULL` | An effect of the published size is ruled out; a smaller one is not | None |
| `REVERSED` | Weak closes are followed by worse sessions than usual, net of costs | None |
| `UNDERPOWERED` | The test is not calibrated or cannot tell; nothing is concluded | None |

- **`GE` or the era check** refuses the run and prints no word.
- **`NULL` never means "no effect".** The report prints the interval beside it.
- **`REVERSED`** prints a note to read the gross figure too, because the cost alone moves `Delta`
  down by 4 bps.
- **The report names** each gate that failed.
- `Resolved at second read (2026-12-24)`: **why a row 1 `UNDERPOWERED` printed.** The banner names
  `GC`, `GPW` or `INTERVAL`, so a miscalibrated test is not read as a small sample.

### `FORWARD`

- **Observation.** One per event date: the mean, over graded ETFs with an event that date, of
  `R_C − COST − (that ETF's trailing mean)`.
- **`Resolved at second read (2026-12-24)`: the trailing mean.** It is the mean of `R_C` over the
  ETF's eligible non-event sessions among s−252 to s−1. `R_C(s)` is not in it, because that return
  ends after the signal.
- **`Resolved at second read (2026-12-24)`: weighting.** Dates weigh equally here and ETFs weigh
  equally in `Delta`, so the two are close but not identical.
- **Grading.** A [confidence sequence](../../../glossary.md#confidence-sequence), by
  `lib/confidence_sequence.py::sequence`, with alpha 0.05 and `t_star` 300 event dates. Every suite
  run may look, at no cost.
- **`Resolved at draft (2026-12-24)`: which bounds.** The running intersection, with `start = 120`.
  An empty intersection prints `STILL-OPEN` with the note `CS EMPTY`, and nothing is concluded.

Read top to bottom. The first row that holds is the forward verdict.

| Condition | Word |
|---|---|
| No word of record, and the data run past 2031-12-31 | `LAPSED` |
| Fewer than 120 event dates | `STILL-OPEN` |
| Lower bound above zero | `HOLDS` |
| Upper bound below `REF_NET` | `GONE` |
| Anything else | `STILL-OPEN` |

- **`Resolved at second read (2026-12-24)`: what the words mean.** `HOLDS`: the excess is above
  zero. `GONE`: the published size is ruled out; a smaller effect is not. If both bounds qualify,
  `HOLDS` prints.
- **`Resolved at second read (2026-12-24)`: `LAPSED` is row 1.** A word of record is a `HOLDS` or
  `GONE` reached on returns that end on or before 2031-12-31.

- **Lapse.** The read lapses on 2031-12-31. `Resolved at draft (2026-12-24)`: only returns ending on
  or before that date count. If no `HOLDS` or `GONE` has printed by then, the word is `LAPSED` and
  nothing is concluded.
- **`Resolved at draft (2026-12-24)`: verdict of record.** The first `HOLDS` or `GONE`. Later runs
  are descriptive.
- **`Resolved at draft (2026-12-24)`: it runs whatever `C` prints.** A `HOLDS` after any word but
  `CANDIDATE` opens nothing by itself. It is reported to the operator.
- **When it can fire.** At the graded window's rate, about 71 event dates a year, 120 dates take
  until about the third quarter of 2028.
- **It is weak.** The drafter assumed a standard deviation of 1.3% per event date, a general market
  figure. The half-width is then about 37 bps at 120 dates. It is about 21 bps at 355 dates, near
  the lapse.
- **So `LAPSED` is a likely end**, even if the published effect is real.

### The banner

The report's section titled VERDICT prints:

```
>>> weak_close_reversal C (SPY, QQQ and IWM next-session return after IBS <= 0.20, close to close, net 2 bps a side, vs other sessions, signals 2013-05-13 to 2026-12-22): CANDIDATE | CANDIDATE (RISK PREMIUM) | DECAYED | FRAGILE | NULL | REVERSED | UNDERPOWERED | UNDERPOWERED (GC) | UNDERPOWERED (GPW) | UNDERPOWERED (INTERVAL) <<<
>>> weak_close_reversal FORWARD (signal sessions from 2026-12-23, confidence sequence): HOLDS | GONE | STILL-OPEN | LAPSED <<<
```

## Design checks, answered

The numbers follow the [README's list](../../README.md#design-checks-from-the-2026-11-28-reviews).

1. **Benchmark at the rule's own exposure.** `Delta` compares mean returns per session held, not two
   portfolios. Each ETF is its own benchmark, so holding less cannot pass the test.
2. **Drawdown tests.** Does not apply. No drawdown is tested.
3. **Calibration.** `GC` runs the study's own bootstrap on two no-effect worlds and gates at 3.75%,
   1.5 times the nominal rate.
4. **Power.** `REF_NET` is fixed at 18.8 bps. The plan-time screen found 80% power at 11.8 and 13.6
   bps. `GPW` repeats it, and a failure prints `UNDERPOWERED`, never `NULL`.
5. **Fallback block.** There is no fallback. The block is 5 sessions. Blocks of 1 and 21 print only.
6. **PBO metric.** PBO ranks cells by `Delta` per session held, the graded statistic. It prints only.
7. **Base rates.** The by-year table prints the share of positive years expected with no effect.
8. **Fixed dates.** `GRADED` ends at the 2026-12-22 signal, `GE` requires the 2026-12-23 close, and
   pinned hashes hold the raw rows still. The forward read has a fixed start, floor and lapse date.
9. **Clean of the source.** Grading starts the session after the paper's sample ends. The later
   public audit did read this window, so `CANDIDATE` is the ceiling.
10. **Data gates.** The bar check reads raw prices only and drops single sessions. The ratio check
    looks for split-like steps and passes the three graded files as they stand. It cannot verify
    dividends, because one feed supplies both closes.
11. **Mutation tests.** The 14 tests below are part of the build.
12. **Option studies.** Does not apply. No option is priced.
13. **Post-run review.** A `CANDIDATE`, and a forward `HOLDS`, gets an independent review before it
    is cited.

### Mutation tests

`tests/test_weak_close_reversal.py` uses synthetic data only. Each test must fail under its named
change.

| # | The change it must catch |
|---|---|
| 1 | The signal shifted one session: a flag at s paired with the return from s+1 to s+2, or with its own session's return |
| 2 | IBS built from the adjusted close with raw high and low |
| 3 | `<= 0.20` swapped for `< 0.20`, or for `>= 0.80`, or the `1e-5` tolerance dropped |
| 4 | Cost charged on one side only, or on non-event sessions too |
| 5 | ETFs pooled by raw returns, not by equal-weighted per-ETF deltas |
| 6 | Sessions resampled per ETF independently, or blocks of 1 in place of 5 |
| 7 | Populations split by return date, so a 2013-05-10 or 2026-12-22 signal lands wrongly |
| 8 | `GL` passing when one left-out year flips the sign, or `GR` reading the full window |
| 9 | The placebo keeping moved flags that are themselves events |
| 10 | The verdict table read out of order: `lo > 0` with only `GR` failing must print `DECAYED` |
| 11 | Null A leaving the offset at zero, which pairs flags with their own returns |
| 12 | The planted effect added to non-event sessions |
| 13 | A dividend showing up as an overnight loss in `R_O` or `R_N` |
| 14 | The default run printing an outcome while `REGISTERED` is `None` |

## Resolved at build (2026-12-24)

The build filled these gaps before any outcome. A pre-run code review then checked the module
against this file and found no blocker. No rule above changed.

- **Bars.** A bar missing its high, low or close is invalid. A duplicate date refuses the run.
- **Bucket edges.** The tie tolerance applies to every bucket edge, so bucket 1 is the event set.
- **Forward baseline.** A forward event needs 252 earlier sessions on the calendar.
- **Refusal codes.** Exit 4 is the refusal while `REGISTERED` is `None`. `--calibrate` still runs.
- **Row 1 cause.** When several causes hold, the banner names the first of `GC`, `GPW`, `INTERVAL`.
- **`VOL-SCALED`.** A bound that is not finite prints `(RISK PREMIUM)`.
- **Short verdict lines.** `C verdict: <word>` and `FORWARD verdict: <word>` print before the
  banner. The repo's excerpt tool clips long lines, and the banner's word sits past its limit.
- **SMH fetches.** A failed SMH fetch prints a note and the stored file is used.
- **Refresh.** A refresh refuses if the new fetch lacks a stored session. It notes an interior
  date the stored file lacks. The first graded run uses no `--refresh`.
- **Graded returns, printed.** `GE` prints a sha256 of the `GRADED` `R_C` values and the eligible
  sessions per ETF. It is a print, not a gate. At build it reads
  `848b6ea71be41678f195eb8e4e18ecc4cab774811ca389e00ae04be95a6e6665`, with 3,425 sessions each.
- **Calibration on the final code.** Both gates pass. These runs pair no flag with its own return.

  | Null | `GC` false-positive rate | `GPW` power at `REF_NET` |
  |---|---|---|
  | A | 3.30% | 97.60% |
  | B | 2.65% | 91.65% |

- **Printed-only details.**
  - The 200-session average uses adjusted closes.
  - The trend split takes events and other sessions from the same side of the average.
  - By-year deltas average the ETFs available that year.
  - PBO's 0.10 cells use the strict rule of the printed 0.10 line.
  - The overnight piece is gross.

## Anti-tuning

- **Fixed here, the signal.** The IBS formula on raw prices, the 0.20 threshold with its tolerance,
  the universe and clock `C`.
- **Fixed here, the judging.** `COST`, `Delta`, `REF_NET`, the populations, the 5-session joint
  bootstrap, the seed, the draws, the gates and their limits, and the verdict words.
- **Fixed here, the forward read.** The observation, alpha, `t_star`, the 120-date floor and the
  lapse date.
- No other threshold, hold, clock, ETF, start date or filter is graded.
- A printed-only line never re-grades `C`. In particular, clock `O`, SMH and the trend split cannot
  rescue a failed `C`.
- `PRIOR` is never graded and never pooled with `GRADED`.
- This registration is immutable in substance. Editorial consolidation only.

## What could ship

Nothing ships from this study.

- **`CANDIDATE`** opens a separate registration and an operator ruling. That registration measures
  what an in-the-money call costs to carry the rule.
- `Resolved at second read (2026-12-24)`: **`CANDIDATE (RISK PREMIUM)`** prints when the
  `VOL-SCALED` lower bound is at or below zero. The option-cost registration then does not open
  without a separate operator ruling.
- **Any other word** opens nothing.
- Nothing on the deploy card or in `ladder_tier()` reads this study.
