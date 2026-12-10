## operator_read — do the plays the operator takes beat the ones passed over

<!-- outcome:start -->
> Latest outcome: built 2026-12-10; first run `STILL-OPEN`. No forward date has a label yet, so the sequence holds 0 of 30 observations — v4, 2026-12-10 · [record](../../study-results/f4_deployment/operator_read.md).
<!-- outcome:end -->

_Registered 2026-12-10._

**STATUS: ACCEPTED BY DEFAULT 2026-12-10 on the drafter's recommended defaults. Second read done 2026-12-10, before the build and before any outcome.** Its rulings are tagged `Resolved at second read (2026-12-10)` beside the rules they amend. A revisit after a result is a NEW registration, never an edit.

## The question

On signal dates from 2026-12-10, do the emitted plays the operator takes earn more backtest [R](../../glossary.md#r) than the plays emitted on the same date that the operator passes over?

The analysis emits about ten plays a date. The operator reads the text and trades one or two. `text_features` found no machine-readable edge in that text ([record](../../study-results/f1_selection/signal/text_features.md)). So if the flow layer has value where it is used, the value sits in the operator's pick. Only the journal records the pick. This file fixes the one test of it ([next-steps §2.5](../../next-steps.md#s2-5)).

## What this study is not

- It is not a test of execution. Both arms are graded on the backtest R of the emitted play, never on the operator's fills. A naked leg bought in place of an emitted spread is graded as the spread.
- It grades only the picks the backtest can price. In the census below, 21 of 52 taken plays had no book row. A pick with no priced row is counted and left out. _Resolved at second read (2026-12-10)._
- It is not a test of the prompt, the tier gate or the deploy card. [`tier_contrast_forward`](tier_contrast_forward.md) grades the gate.
- It does not grade the operator's own ideas, overlays, rolls, sizing or exits.
- It does not grade the days the operator trades nothing. A decision to sit out is invisible here.
- It cannot change a live rule. See [What could ship](#what-could-ship).

## Definitions

- **Signal date `D`.** The analysis date of an emitted play. The analysis for `D` is produced after the close of session `D`. The operator can act in session `D+1` at the earliest.
- **Book row.** One v4 record from `load_book` (`include_bs=False`, `include_pending=True`, sources `real` and `tweak`). One row is one emitted play with a backtest outcome. Pending rows are loaded so that they can end the prefix.
- **The backtest's entry.** Under `entry_timing: next_open` the backtest fills a row at the close of the first session after `D`, or later when a leg has no quote. The book record does not carry that day.
- **Journal row.** One row of `journal/trades.csv`, written by `scripts.journal`. The fields used are `date` (the fill date), `ticker`, `action`, `signal_date`, `ac_play` and `match_confidence`.
- **The join.** `identity_key(signal_date, ticker, ac_play)` from `scripts/backtest/shared/identity.py`. A journal row whose key matches no book row is counted as unpriced and joins nothing. _Resolved at second read (2026-12-10): the draft fell back to "the only book row on that ticker and date". When the taken play is unpriced, that fallback would mark a different play as taken._
- **TAKEN.** A book row is TAKEN when a journal row joins it and all of these hold:
  - `action` is `OPEN`;
  - `match_confidence` is `EXACT`, `STRUCTURE`, `CORE` or `SUBSTITUTED`, as `mapping.CONFIDENCES` defines them;
  - the fill date is on or before the first trading session after `D`.
- **LATE.** A book row whose only joining `OPEN` rows have a fill date after the first session after `D`. A LATE row is in neither arm. By then the backtest's position was already open, so the operator had seen part of its outcome. _Resolved at second read (2026-12-10): the draft bounded the fill by the row's entry day, which the book does not record. The first session after `D` is never later than the backtest's entry._
- **HELD.** A book row is HELD when `journal/open_book.csv` lists a position in its ticker in the newest snapshot dated on or before `D`. A snapshot is the rows sharing one `snapshot_utc`; its date is their `as_of_date`. Any open position on the ticker counts, a hedge or a long-dated holding included. A HELD row that is not TAKEN is in neither arm. The operator did not pass it over; the position was already on. _Resolved at second read (2026-12-10): the draft read HELD from the last `trades.csv` row on the ticker. Expiries and assignments write no `CLOSE` row, so a ticker would have stayed HELD for ever._
- **No snapshot.** If that snapshot is dated more than 7 calendar days before `D`, the date has no usable snapshot. It gives no observation, and its count is printed.
- **NOT TAKEN.** A book row on an active date that is not TAKEN, not LATE and not HELD.
- **Active date.** A signal date with at least one TAKEN row and at least one NOT TAKEN row.
- **Closed.** Not pending under `is_pending()` in `lib/book.py` at the export's as-of date.
- **Coverage end `C`.** The newest `as_of_date` in `journal/open_book.csv`. It is the last session the journal reconciled. The newest fill date is not used, because a week with no trades is not a stopped journal. _Resolved at second read (2026-12-10)._
- **Labels final.** A date's labels are final when `C` is on or after the earlier of two days: the third analysis date after `D`, and `D` plus 10 calendar days. The journal matches a fill to a signal date at most three book dates and 10 calendar days back.
- **The observation `X_i`.** For active date `i`: the mean R of its closed TAKEN rows minus the mean R of its closed NOT TAKEN rows. Each date gives one number, whatever its row count.
- **The read has ended.** No row dated in the window is pending, every date's labels are final, and one of these holds: the run date is after the sunset; v4 emission has stopped; the journal has stopped. Emission has stopped when the newest v4 analysis date is more than 45 calendar days before the run date. The journal has stopped when `C` is more than 45 calendar days before the run date.

## Dependencies

- The analysis pipeline keeps emitting v4 plays, and the backtest keeps pricing them.
- The operator keeps trading some emitted plays, and `scripts.journal` keeps reconciling the fills and writing `open_book.csv` each session.
- `journal/trades.csv` and `journal/open_book.csv` are private and gitignored. The module reads them in place. A checkout without them refuses.
- `scripts/backtest_study/lib/confidence_sequence.py`, imported unchanged.
- `scripts/backtest_study/lib/underlying.py::move_windows` and the underlying OHLC cache it reads, for the printed day-0 lines.
- `capped_R_for` in `scripts/backtest_study/f4_deployment/tier_contrast_forward.py`, imported unchanged, for the printed capped-mark line.
- The module `scripts/backtest_study/f4_deployment/operator_read.py` is OWED. It is built after this file is accepted. Its tests must pass before it reads any forward row. _Resolved at build: built and reviewed on 2026-12-10; see [Resolved at build](#resolved-at-build-2026-12-10)._

## Population and basis, fixed here

- **Era.** The module sets `STUDY_ERA = "v4"` and refuses a mismatched export. `--era v3` is refused, because v3 has no forward dates.
- **Dates.** Signal date on or after 2026-12-10 and on or before the sunset, 2028-12-10. Every earlier row is out.
- **Tiers.** Every tier counts, vetoed rows included. The operator trades plays the ladder refuses, so a population cut to Tier A and B would grade a choice the operator rarely makes.
- **Pricing.** Sources `real` and `tweak` together. A row with no R is dropped, and the drop is counted per arm.
- **Order.** Active dates in signal-date order. The index `t` counts observations.
- **Complete prefix.** The sequence stops before the first active date that holds a pending TAKEN or NOT TAKEN row, or whose labels are not final. So a look appends dates and never reaches past an unfinished one.
- **Its limit.** One long-dated pending row stalls the prefix until its window ends, up to the backtest's 120-day path cap. That delays the read and does not bias it. The `STILL-OPEN` line names the date that ends the prefix.
- **Empty after drops.** An active date whose TAKEN rows, or NOT TAKEN rows, all lack an R gives no observation. Its count is printed.
- **A signal-day entry.** When no price history exists after `D`, the backtest falls back to the close of `D` itself. That row's R then starts one session before the fill. The rows are rare, and both arms on a date share the rule. The day-0 lines below show whether the picks follow that session.
- **Privacy.** The report prints counts, means and intervals only. It never lists which plays were taken. The tracked record holds the same.

## Plan-time observations, disclosed

The drafter read counts only, on 2026-12-10, from a journal that ends 2026-11-25. No R, P&L or outcome was read by arm. The second reader could not check these counts, because the journal is private.

| Count, 2026-07-08 to 2026-11-25 | Value |
|---|---|
| Journal `OPEN` rows | 154 |
| `OPEN` rows with a TAKEN confidence | 64, on 42 signal dates |
| Their match lag: 0, 1, 2 book dates | 49, 11, 4 |
| Their journal tier: A, B, C, VETO | 8, 10, 37, 9 |
| Distinct taken plays | 52 |
| Taken plays with no book row | 21 |
| Active dates, before the LATE and HELD rules | 28 of 100 analysis dates |
| Rows per active date: taken, not taken | 1.11, 6.29 |
| Dates with two Tier A or B plays and one of them taken | 7 |

- **Why every tier counts.** The stub in next-steps §2.5 graded ladder-eligible plays only, with a floor of 25 dates. The census found 7 such dates in four and a half months. That design could not fill its floor for years.
- **The match lag.** A lag of 0 is the nearest earlier analysis date, so the fill usually came in session `D+1`. A longer lag means the fill came later. Those rows are LATE.
- **What the operator has seen.** The operator sees the account's results every day, and saw a first paired read on five positions on 2026-10-20 ([next-steps §2.14](../../next-steps.md#s2-14)). Neither is dated in this window. The operator will go on seeing live results inside it. That is why the read is a confidence sequence and not a single look.
- **What the drafter has seen.** The backtest summary of 2026-12-10 printed a few single rows dated up to 2026-12-08. None is in this window, and none carried a taken label.
- **The operator knows the test exists.** The picks may change because of it. The study grades the picks as made.

## What it compares

| Arm | Rows | Role |
|---|---|---|
| TAKEN | Closed TAKEN rows on active dates in the prefix | The operator's picks |
| NOT TAKEN | Closed NOT TAKEN rows on the same dates | The plays passed over |

### TAKEN

The emitted plays the operator opened in time, graded as emitted.

### NOT TAKEN

The other plays emitted on that date. HELD and LATE rows are not here.

## How it is judged

**One graded sequence.** The mean of `X_1 … X_t`, with a confidence sequence. There is no multiplicity.

- **Why a confidence sequence.** The operator watches the account daily, so a fixed-sample test would be read after many looks. A confidence sequence covers the true mean at every `t` at once. It stays valid under any number of looks.
- **The boundary.** The asymptotic confidence sequence of Waudby-Smith, Arbour, Sinha, Kennedy and Ramdas, as `lib/confidence_sequence.py` implements it. [`refuse_floor_forward`](refuse_floor_forward.md#the-boundary) gives the formula and the full citation.
- **Constants.** α = 0.05, two-sided. `t*` = 75 observations. `ρ` = 0.3253, from Eq. 50 at those values.
- **The graded interval** is the running intersection from the first `t` that meets the minimum count.
- **Minimum count: 30 observations**, unless gate G5 raises it. Below it the run prints counts only. No mean or interval prints.
- **A look** is any run of the module. Looks are unrestricted, and each is logged.
- **Its assumption.** The sequence treats the `X_i` as independent. They are not quite: plays run up to 120 days, active dates fall a few sessions apart, and tickers repeat. Gate G5 tests the sequence under that dependence before any forward row is read. Every run prints the lag-1 autocorrelation of the `X_i`. _Resolved at second read (2026-12-10)._

**Printed, never graded:**

1. The same contrast with LATE rows counted as TAKEN.
2. The same contrast within ladder arm: TAKEN against NOT TAKEN among Tier A and B rows, and among Tier C and vetoed rows.
3. The same contrast without the NOT TAKEN rows whose ticker is TAKEN within the next three analysis dates. A play passed over on `D` and taken on its repeat a day later counts against the pick on `D`; this line removes that.
4. The mean entry-session move of TAKEN and of NOT TAKEN rows: `W0_pct`, signed so that positive is the play's direction, as `next_day_move` signs it. It shows whether the picks follow the first session's price move, which `next_day_move` found to be a confound.
5. The contrast among rows whose signed `W0_pct` has the same sign as the date's TAKEN rows.
6. The contrast with exit marks capped inside the closing quote, through `capped_R_for`, beside the uncapped contrast on the same rows.
7. Profit factor of each arm, through `protocol.pf_paired_by_date`, beside mean R and never alone.
8. Counts: active dates, observations, rows per arm, LATE, HELD, dates with no snapshot, unpriced journal rows, rows with no R per arm, and dates empty after drops. The priced share of each arm is printed, and a gap between the arms is flagged in one line.
9. The coverage end `C`, the option-cache file count, and each tier's row count per arm.

## Power, fixed now

- **Dispersion.** `tier_contrast_forward` froze a per-row R spread of 1.0 R from in-sample intervals. With about one taken and six passed-over rows a date, one observation has a spread near 1.04 R if rows were independent. The planning value is **σ = 1.10 R**, a margin on top. _Resolved at second read (2026-12-10): the draft used 1.03._
- **Reference effect: 0.25 R.** It is the size `tier_contrast_forward` asks of the tier gate. On a position that risks $1,000 of premium, 0.25 R is $250. A read worth less does not repay reading ten plays a day.
- **What the sequence can see.** At the planning σ. "Even odds" is the true effect the sequence shows half the time by that count; "four in five" is the effect it shows 80% of the time.

| Observations `t` | Half-width, R | Even odds | Four in five |
|---|---|---|---|
| 30 | 0.63 | 0.63 | 0.80 |
| 50 | 0.47 | 0.47 | 0.61 |
| 75 | 0.39 | 0.39 | 0.49 |
| 108 | 0.32 | 0.32 | 0.41 |
| 180 | 0.25 | 0.25 | 0.32 |

- **Accrual.** The census found about six active dates a month. The LATE rule removes roughly a quarter of the takes. So about 4.5 observations a month are expected, and about 108 by the final word.
- **When.** Thirty observations need about seven months of dates. A long-dated row can hold the prefix back by up to four months more. The minimum count should be met in late 2027.
- **What that means.** By the sunset the test shows a true effect of 0.41 R four times in five, and one of 0.32 R half the time. It shows the reference effect of 0.25 R about one time in four.
- **`NULL` cannot print in this window at the planning σ.** It needs a half-width under 0.25 R, which takes about 180 observations. If the pick's value is near or below the reference size, the word at the end is `UNDERPOWERED-BY-DESIGN`. _Resolved at second read (2026-12-10): the draft's power statements did not follow from its table._
- **Why register it anyway.** The data cost nothing: the journal and the book are already written daily. A large effect in either direction would show by late 2027. And the interval is readable at any date, including the [`programme_gate`](programme_gate.md) backstop of 2027-10-13.

## Gates

A failed gate prints `REFUSED (gate)` and its own figure only, never a mean or interval.

- **G1 era.** The export is v4.
- **G2 journal.** `journal/trades.csv` and `journal/open_book.csv` exist, and `C` can be read. A missing file refuses.
- **G3 clock.** Every graded TAKEN row has a fill date on or before the first session after its signal date. The LATE rule makes this true by construction; the gate checks it.
- **G4 cache.** The option-cache file count is recorded in the report, as `tier_contrast_forward` records it. A missing cache folder refuses.
- **G5 calibration, at build.** Before any forward row is read, the builder simulates the null on in-sample active dates. _Resolved at second read (2026-12-10): the draft drew dates independently, which removes the dependence the gate is there to test; and its window began before the operator traded v4 plays._
  - **Window.** Signal dates 2026-08-28 to 2026-11-25. The first `open_book` snapshot is dated 2026-08-28, and fills before 2026-08-11 matched v3 plays. The TAKEN, LATE, HELD and closed rules apply as they do forward.
  - **Null.** Taken labels are shuffled within each date. The true labels are never contrasted, so nothing about the real contrast is learned.
  - **Resample.** Moving blocks of 5 consecutive active dates, drawn with replacement, joined into sequences of 150 observations, 1,000 times. If fewer than 15 active dates exist, the block is 3.
  - **Figure.** The share of sequences whose graded interval ever excludes zero.
  - **Rule.** If the share is at or below **0.075**, the minimum count stays 30. If not, it moves to 50, then 75, and stops at the first that passes. If none passes, the build stops and the test needs a new registration.
  - The chosen count, the share and the in-sample lag-1 autocorrelation are folded in here as `Resolved at build`.

## The end of the read

- **Sunset 2028-12-10.** Signal dates after it never count.
- **Ended** is defined once, in [Definitions](#definitions).
- **Verdict of record.** The first run that prints `READ-SELECTS`, `READ-INVERTED` or `NULL` stores it in `backtests/study_output/operator_read-verdict.json`, with `t`, the interval and the run date. The output cleaner pins that file.
- **After a verdict of record.** Every later run prints the stored token first. It then prints the current sequence, labelled descriptive. A later interval never replaces the stored token, and a re-price cannot withdraw it. _Resolved at second read (2026-12-10): the draft let two tokens stand at once after a re-price._
- **Re-prices.** A re-price that changes an `X_i` already in the sequence recomputes the whole sequence and lists the changed dates.
- **Look log.** Every run appends one line to `backtests/study_output/operator_read-looks.jsonl`: run date, `C`, prefix end, `t`, counts per arm, and the token.

## Resolved at build (2026-12-10)

These rulings were made while the module was built and reviewed. No forward row had a label, and the first run printed counts of zero. The journal copy read for the census and for G5 ended 2026-11-25. The scheduled job had journalled later sessions, which the laptop pulled after the build; both the census and G5 end at 2026-11-25 by design. They change no constant, window or verdict word.

### Gate G5, as run

| Figure | Value |
|---|---|
| Active in-sample dates | 14 |
| Dates usable in the resample | 9 |
| Block length | 3 |
| Share of null sequences that ever exclude zero, at 30 | 0.032 |
| Bound | 0.075 |
| Minimum count | stays 30 |
| Lag-1 autocorrelation, shuffled labels | −0.106 |

- **Why 9 dates.** Five active dates had no closed row with an R in one arm. Three more dates were dropped because their labels were not final, and 34 pending rows were left out.
- **The autocorrelation is on shuffled labels.** It is the median over 200 shuffles. The true labels are never contrasted, so the true figure was not computed. A value near −0.1 is what 9 points give by chance.
- **What G5 does not test.** Labels are shuffled separately on each date, so a shuffled sequence has no day-to-day dependence by construction. G5 checks only the interval's false-alarm rate on nine dates' spreads. It does not test the dependence it was added for.
- **What covers that instead.** Every run at or above the minimum count prints the lag-1 autocorrelation of the real `X_i`. The review of a `READ-SELECTS` or `READ-INVERTED` must also rebuild the interval under a block resample of the real sequence.

### Labels

- **First session after `D`.** The first date after `D` in the SPY price cache, or the next weekday when the cache holds none. A calendar built from analysis dates would move the bound past the backtest's entry after a missed scrape.
- **HELD uses the journal's own snapshot reader**, `latest_snapshot` in `scripts/journal/s05b_bookwriter.py`. It takes the newest `as_of_date` on or before `D` and the latest generation of each position. The definition above says "rows sharing one `snapshot_utc`". A same-session journal re-run writes only the re-marked rows, so that reading could return a partial book.
- **A known limit of HELD.** A session with no open position writes no snapshot row. A ticker closed in the last 7 days can therefore still read HELD.
- **LATE needs an `OPEN` row with a TAKEN confidence.** A late `OVERLAY` row is not a play attempt, so its book row reads NOT TAKEN unless it is HELD.
- **A journal row joins every book row that shares its identity key.** They are the same play.
- **A date the backtest has not priced ends the prefix.** The sequence stops before the first analysis date later than the newest signal date in the book.
- **Printed lines 4 and 5.** A date's sign is the sign of the mean signed `W0_pct` of its TAKEN rows.

### Printing and privacy

- **Below the minimum count** the run prints total counts only. Tier counts per arm and the lag-1 autocorrelation wait for the minimum count. With one date in the prefix, a tier count could identify the taken play.
- **A printed line that fails** prints the error's type only. An error message could carry a ticker.
- **Re-price state is private.** The previous sequence is kept in `journal/operator_read-state.json`. The look log holds only the fields listed under [The end of the read](#the-end-of-the-read).
- **Printed lines 1 to 3** give means and `t`, with no interval.
- **The capped line** uses `real` rows whose replay reproduces the stored R. The other rows are counted.
- **The priced-share gap** is flagged above 0.10. Unpriced taken plays count in the TAKEN denominator.

### Stop and storage

- **Emission stop** reuses the `tier_contrast_forward` rule, which also needs an export written within 7 days. That is stricter than the text above.
- **An unreadable verdict file is never overwritten.** The run says so and stores nothing.

## Verdicts, worded now

Once a verdict of record is stored, every run prints it and nothing below applies. Before that, first match wins. The list is exhaustive.

| Token | When | What it triggers |
|---|---|---|
| `REFUSED (gate)` | G1, G2, G3 or G4 fails | Fix and rerun. Nothing is concluded |
| `CS EMPTY` | `t` ≥ the minimum count, and the running intersection is empty | The sequence's assumptions failed. Nothing is concluded, at any date. Flagged to the operator |
| `READ-SELECTS` | `t` ≥ the minimum count, and the graded interval lies above 0 | First evidence that the pick adds value. Independent review before it is cited |
| `READ-INVERTED` | `t` ≥ the minimum count, and the graded interval lies below 0 | The passed-over plays did better. Flagged to the operator at once |
| `NULL` | `t` ≥ the minimum count, and the graded interval lies inside (−0.25 R, +0.25 R) | No effect of the reference size. Flagged to the operator |
| `UNDERPOWERED-BY-DESIGN` | The read has ended, `t` ≥ the minimum count, and no row above holds | Prints "could not see one" with the interval. It never reads as no effect |
| `LAPSED` | The read has ended with `t` below the minimum count | The pick stays ungraded. Recorded as such, with the reason |
| `STILL-OPEN` | Anything else | Counts, and the interval once `t` meets the minimum count |

- **An interval inside (0, +0.25 R)** reads `READ-SELECTS`, because that row comes first. It means the pick adds value, and less than the reference size. The report says both.
- `UNDERPOWERED-BY-DESIGN` and `LAPSED` are final words, but they are not stored as a verdict of record. They can print only after the read has ended, and nothing changes after that.

## Design checks, answered

1. **Benchmark at the rule's own exposure.** Both arms are per-position R on the same dates. Neither holds less.
2. **Drawdown test power.** Not applicable. There is no drawdown test.
3. **Calibration.** Gate G5: shuffled in-sample labels under a block resample, before any forward row is read.
4. **Power and an underpowered word.** The table above gives the effect seen at even odds and at four in five. An ended read that could not conclude prints `UNDERPOWERED-BY-DESIGN`, and `NULL` is stated as out of reach.
5. **Fallback block.** G5's fallback block is shorter, 3 against 5.
6. **PBO ranking.** Not applicable. One fixed contrast, nothing picked from many.
7. **Base rates beside count tables.** No count table is graded.
8. **Every date fixed.** The window opens 2026-12-10 and closes 2028-12-10. The 45-day stop rules and the G5 window are fixed here. The run date changes only how far the prefix reaches.
9. **Clean of the idea's source.** The idea and the census come from the journal through 2026-11-25. Every graded date is later. G5 uses in-sample dates with shuffled labels only.
10. **Data gates.** G1 to G4 check era, journal, clock and cache. None tests a feed against itself, and none refuses a true outcome.
11. **Mutation tests.** Listed in [Required mechanics tests](#required-mechanics-tests).
12. **Cache state and exit marks.** G4 records the cache. The arms differ in make-up, so a mark rule could favour one. Printed line 6 gives the contrast under capped exit marks. _Resolved at second read (2026-12-10): the draft claimed a mark rule could not favour an arm._
13. **Independent review.** A `READ-SELECTS` or `READ-INVERTED` is reviewed before it is cited: the mean rebuilt without the module's functions, and the module run on shuffled labels.

## Required mechanics tests

Each test must fail under the named one-step change. All fixtures are synthetic; no journal row enters a test.

| Test | Mutation it must fail under |
|---|---|
| A fill after the first session after `D` makes the row LATE, in neither arm | LATE rows join TAKEN |
| `OVERLAY` and `NONE` rows never make a row TAKEN | Any joined journal row makes it TAKEN |
| Only `action == OPEN` counts | `CLOSE` or `ROLL` rows count |
| HELD comes from the newest `open_book` snapshot dated on or before `D` | HELD is read from the last `trades.csv` row |
| A HELD row that is not TAKEN is in neither arm | HELD rows join NOT TAKEN |
| A snapshot more than 7 days old gives no observation | A stale snapshot is used |
| An unpriced taken play joins nothing | The only other book row on that ticker and date becomes TAKEN |
| Rows dated before 2026-12-10 are out | The date filter is removed |
| A date with no TAKEN row gives no observation | Such a date enters with a zero |
| `X_i` is a difference of per-date means | Rows are pooled across dates before the difference |
| Sign, on a planted +0.5 R TAKEN effect | `X_i` is NOT TAKEN minus TAKEN |
| A pending row ends the prefix | Pending rows are dropped and later dates still count |
| A date whose labels are not final ends the prefix | Unreconciled dates count, with every row NOT TAKEN |
| `C` is the newest `open_book` `as_of_date` | `C` is the newest fill date |
| Below the minimum count no mean or interval prints | The interval prints at `t` = 1 |
| The graded interval is the running intersection from the minimum count | It is the latest interval only |
| `NULL` needs the interval inside ±0.25 R | `NULL` prints whenever the interval holds 0 |
| An empty intersection prints `CS EMPTY` | It prints `READ-SELECTS` or `UNDERPOWERED-BY-DESIGN` |
| A stored verdict prints first on every later run | A later run replaces it |
| A re-price lists each changed date | The sequence is recomputed silently |
| The G5 null shuffles labels within date and resamples blocks | It contrasts the true labels, or draws single dates |
| Rows with no R are counted per arm | One pooled count prints |
| A refused run prints no mean | The refused run prints the contrast |
| The report lists no taken play | A per-row table prints |

## Anti-tuning

- The window, α, `t*`, the reference effect, the 45-day rules and the sunset are fixed now. The minimum count moves only by the G5 ladder, before any forward row is read.
- The TAKEN, LATE and HELD rules are fixed now. None is relaxed because the count of observations is low.
- The printed lines are not graded after the run. No cut by tier, structure, regime or ticker is added.
- A re-price made to move a verdict is forbidden.
- A second test of the pick is a new registration on new dates.

## What could ship

Nothing ships from this study under any outcome. No live rule changes.

- `READ-SELECTS` is evidence for keeping the flow layer as the operator uses it. It is not evidence for the prompt or the card.
- `READ-INVERTED` or `NULL` is a flag for the operator. It bears on the scraper keep-or-stop decision, which is the operator's call.
- `UNDERPOWERED-BY-DESIGN`, `CS EMPTY` and `LAPSED` leave the pick ungraded.
