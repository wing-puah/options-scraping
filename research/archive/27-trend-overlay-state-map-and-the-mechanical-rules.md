# Archive 27 — 2026-11-21 to 11-28: `trend_overlay`, `state_map`, the unsealed-date suite re-run, and the mechanical rules off the picks

_Status: historical (covers 2026-11-21 to 11-28). Not re-reviewed when cut on 2026-12-22: entries were moved verbatim, and a later entry or volume may supersede one here. Check a figure against later volumes first. Live record: [current.md](../current.md)._

Covers 2026-11-21 to 11-28: `trend_overlay`, `state_map`, the unsealed-date suite re-run, and the mechanical rules off the picks. Moved here verbatim from `current.md` on 2026-12-22; only its
relative links were re-based one level. Sections run newest first, as they did in `current.md`.

---

## 2026-11-28 — two more shares-only rules: volatility scaling is null, dips pay a risk premium

Nothing ships. `vol_managed_spy` prints `NULL`. `spy_dip_forward` prints P `SUPPORTED`, filed as "risk premium, not timing", because dip entries pay more and also hurt more.

Both ran on SPY shares on 2026-11-27 late evening, on SPY closes to 2026-11-25. Each registration passed a fresh second reader before any outcome existed. `study_review` agreed with the printed words in both; the analysts did not re-derive the final words.

| Study | Rule | Verdict |
|---|---|---|
| [`vol_managed_spy`](../study-results/f4_deployment/vol_managed_spy.md) | cut SPY exposure when trailing volatility is high | `NULL`, `ARM R` `NO-ALPHA` |
| [`spy_dip_forward`](../study-results/f1_selection/signal/spy_dip_forward.md) | enter SPY the close after a close below the 50-session SMA | P `SUPPORTED`, T `DEEPER-DRAWDOWN`, Z `NULL` |

### `vol_managed_spy`: scaling down in volatile months did not beat a constant smaller position

The headline cell is `VOL-21-12` against `MIX`, a constant SPY and T-bill mix at the same average weight, at 5 bp a side. The verdict line reads `>>> vol_managed_spy HEADLINE (VOL-21-12 vs MIX, holdout 2010-01 to 2026-08, 5 bp): NULL <<<`.

| Window | dSharpe vs MIX | dMDD vs MIX |
|---|---|---|
| Discovery, 1993-05 to 2009-12 | +0.112 [-0.076, +0.320] | +0.100 [-0.002, +0.216] |
| Holdout, 2010-01 to 2026-08 | +0.012 [-0.135, +0.149] | +0.053 [-0.021, +0.081] |

- The holdout drawdown p is 0.0816 against a first Holm threshold of 0.0125. The Sharpe p is 0.4732.
- Both discovery signs were positive, so the rule faded out of sample. Cederburg et al. 2020 found the same fade.
- `ARM R` is `NO-ALPHA`. Alpha is +0.008 a year, CI [-0.008, +0.022].
- Beta on SPY is 0.68.
- PBO over the 12 cells is 0.630, above the 0.50 veto line.
- All 11 other cells print `NULL`.
- The four sensitivities print `NULL` too: two bootstrap block lengths and two cost levels.
- Against plain SPY the cell gave up 3.19 points of CAGR for a 0.091 smaller drawdown. This is printed only.
- The forward read is `STILL-OPEN` from 2026-12 and needs 36 months.

Post-run review (unregistered, by an independent reader who rebuilt the numbers from the cached prices):

- The review matched every headline figure and found no lookahead. The `NULL` mapping is correct.
- The drawdown half was untestable at this holdout length. It does not show "no drawdown benefit".
- A planted perfect effect, the rule in cash through every SPY trough, gave a bootstrap p of about 0.039. That is above both Holm thresholds, 0.0125 and 0.025.
- The cause is 3 drawdown episodes in 200 months.
- The Sharpe test is honestly sized. It rejects 1.3% to 2.8% of no-effect draws at a nominal 5%, so it is not anti-conservative like the `spy_dip_forward` bootstrap.
- It is underpowered. 80% power needs a true Sharpe difference near 0.25, about twice the discovery estimate. `NULL` here means "could not see one", not "no effect".
- On simulated markets with clustered volatility and no edge, the rule still cuts the mean drawdown by +0.020 to +0.025 while its Sharpe falls. A shallower drawdown is a real property of the rule, paid for in growth, not alpha.
- The holdout's +0.053 is about twice that no-edge level and cannot be told apart from it. The rule gave up 1.19 points of CAGR against the matched mix.
- `trend_overlay` and `multi_asset_trend` grade a drawdown difference with the same bootstrap bar. A later check found no such floor in either. It found that holding less passes both tests, and their verdicts stand as printed. See [the drawdown-test check](#drawdown-tests-on-the-two-trend-studies-holding-less-passes-them).

This is a second shares rule that cuts drawdown only by holding less. [`multi_asset_trend`](#2026-11-27--four-mechanical-rules-off-the-picks-none-ships) showed the same shape.

### `spy_dip_forward`: the dip entry pays more and hurts more

The rule is the live dip-date flag on SPY shares: the unadjusted close is strictly below the 50-session SMA, entry is the next close, and the outcome is the 21-session excess return over T-bills, dip entries minus other entries. Cost is 4 bps a round trip. The holdout holds 4,002 entries, 1,157 of them dip entries in 68 episodes.

| Arm | Holdout 2010-2025 | Holm p | Verdict |
|---|---|---|---|
| P, excess return | +1.226% [+0.419%, +1.962%] | 0.0054 | `SUPPORTED` |
| T, worst-decile drawdown | -2.765% [-5.123%, -0.746%] | 0.0080 | `DEEPER-DRAWDOWN` |
| Z, dips above minus below the 200-day SMA | -1.060% [-2.890%, +0.551%] | 0.1732 | `NULL` |

- PRE-BOOK 2010-2023 is P +1.288% [+0.420%, +2.090%].
- PBO over 12 cells is 0.0720, below the fragile bar.

What limits the result:

- **Discovery did not replicate.** 1993-2009 is P +0.035% [-1.089%, +1.151%]. The registration required only a positive sign, and it passed by a hair.
- **The gain may be a risk premium.** VOL-SCALED P is +0.1475 [-0.0472, +0.3248] and spans zero. The registration's own rule therefore files the `SUPPORTED` as "risk premium, not timing".
- **The reported strength is overstated.** See the post-run review below.

An independent post-run review, not registered, checked the result:

- It rebuilt the +1.226% from the cached prices in plain pandas and matched it. It found no lookahead.
- It ran the module on 1,000 simulated paths with no predictability. The per-year count is biased: about 69% of years come out positive under the null, about 11 of 16.
- So "16 of 16 holdout years" must not be cited as independent support. "15 of 17 discovery years" is no evidence either, with a null probability of about 0.067.
- The bootstrap is mildly anti-conservative: a nominal 5% test rejected about 7.5%.
- A rotation null on the real rows gives p about 0.009 where the bootstrap prints 0.0018. Holm-adjusted that is about 0.018, still below 0.05. The token stands, and its strength is overstated about fivefold.
- Descriptive only: trailing volatility is 0.209 on dip entries against 0.122 on others in the holdout. Controlling for it roughly halves the dip coefficient (+0.506%, t 1.05).

What it means for the live dip-date sizing rule:

- A shares result cannot validate an options sizing rule.
- It is consistent with staging, the 2026-11-26 ruling never to enter at full size at once, because dip entries carry deeper drawdowns.
- It does not support sizing up. No live rule changes.
- The forward read decides. It needs 20 dip episodes, roughly four to seven years.

One build ruling: an episode continues through exactly 5 non-dip sessions, the conservative of two readings (`Resolved at build (2026-11-27)` in the registration).

Owed, the operator's call: the registration says a `SUPPORTED` whose VOL-SCALED CI spans zero files as "risk premium, not timing" in [`deployment-evidence.md`](../deployment-evidence.md). That file was left untouched.

### Drawdown tests on the two trend studies: holding less passes them

Both printed verdicts stand. This post-hoc check, not registered, changes how they are worded and never re-grades them.

A static mix that simply holds less passes the same drawdown-difference test in all four windows. So passing it does not show timing skill. Each study tests its rule's maximum drawdown against a fully invested benchmark, and any smaller position cuts that drawdown too.

Each study's own bootstrap was run on a static mix. The mixes are fixed, untimed, and hold cash or T-bills for the rest.

| Study, window | Static mix | Static dMDD | Rule dMDD |
|---|---|---|---|
| `trend_overlay`, discovery | 77% SPY, cash | +0.102 [+0.065, +0.115] | +0.273 |
| `trend_overlay`, holdout | 68% ^GSPC, cash | +0.125 [+0.087, +0.152] | +0.150 |
| `multi_asset_trend`, discovery | 45% EW-9, T-bills | +0.174 [+0.048, +0.265] | +0.231 |
| `multi_asset_trend`, holdout | 45% EW-9, T-bills | +0.112 [+0.051, +0.180] | +0.131 |

- The `multi_asset_trend` holdout mix is matched to the rule's beta of 0.45.
- Holding less explains part of `trend_overlay`'s cut in both windows.
- In discovery it explains +0.102 of the rule's +0.273.
- In the holdout it explains +0.125 of the rule's +0.150.
- The fair wording for `multi_asset_trend` is a shallower drawdown, mostly from holding less. The timing part is not shown.

`multi_asset_trend`, on simulated panels with no edge:

- The mean holdout dMDD is +0.056 to +0.072.
- Between 13% and 20% of paths reach the real +0.131.
- The "counts" rule is met in 13% to 16% of no-edge paths, against a nominal 2.5%. The rule is the holdout lower bound above 0 and the discovery point above 0.
- Power is not the problem. With real trend persistence at a true dMDD near +0.15, the rule counts 77% of the time.

`trend_overlay`, on the same kind of panels:

- `NO-DRAWDOWN-BENEFIT` means "could not see one", not "no benefit".
- There is no p floor. A planted perfect protection reaches p 0.011 in discovery and 0.0068 in the holdout.
- The test is still weak. With no edge it passes 0.5% to 1% of the time.
- With real trend persistence and a true mean dMDD near +0.29, the 1993-2026 window passes about 50% of the time.
- The 1950-1992 window passes 17.5% of the time at a true +0.19.
- It passes 9% of the time at a true +0.14.
- The real 1993-2026 result missed narrowly. The share of draws at or below 0 was 0.029.
- Its +0.273 sits near the 98th percentile of no-edge paths.

Limits:

- The simulated rates depend on the market models: iid, GJR with mean proportional to variance, a bull and bear regime model, and block or sign-flip transforms of the real nine-ETF panel.
- The reproductions and the static comparators are exact.

This answers [next-steps item 21](../next-steps.md#drawdown-power-check). A drawdown-difference test belongs against a static mix at the rule's own average exposure, as `vol_managed_spy` did with `MIX`: [item 23](../next-steps.md#drawdown-vs-static-mix).

### `regime_map` against uninformative labels: the cells show the tier, not the regime

The eight NEGATIVE cells restate that Tier C loses money. They do not show that a regime matters. This is a post-hoc check of the 2026-11-27 map, and it can never re-grade it.

The method reproduced the map exactly in memory: `POSITIVE 2, NEGATIVE 8, NULL 37, THIN 29`, with 47 graded cells. Then the labels were made uninformative and the map was regraded with the module's own `build_map`. Null A shuffles which date's labels go to which date. Null B shifts the date-ordered label table by 60 to 221 dates, which keeps the labels' persistence.

The cell test is sized correctly, slightly on the safe side. With each tier's mean removed, the raw two-sided rejection rate is below the nominal 0.05. After BH the null almost never prints a POSITIVE or NEGATIVE cell.

| Null | Runs | 2+ POSITIVE | 8+ NEGATIVE | Mean NEGATIVE | Size, demeaned R |
|---|---|---|---|---|---|
| A, shuffle | 1,500 | 0.076 | 0.327 | 7.18 | 0.026 |
| B, shift | 162 | 0.093 | 0.358 | 7.29 | 0.037 |

The counts do not beat uninformative labels. The null prints about seven NEGATIVE cells, almost all in Tier C (7.16 and 7.23). The reason is that each cell's mean R is tested against zero, not against its own tier.

| Tier | Mean R | 95% interval | Rows | Dates |
|---|---|---|---|---|
| A | +0.081 | -0.033, +0.199 | 207 | 94 |
| B | +0.063 | -0.035, +0.160 | 538 | 163 |
| C | -0.115 | -0.171, -0.060 | 1,052 | 269 |
| VETO | -0.005 | -0.287, +0.249 | 96 | 40 |
| A+B | +0.068 | -0.011, +0.147 | 745 | 236 |

No cell shows a regime effect beyond its tier. Regrading R minus the tier mean with the observed labels gives 0 POSITIVE and 0 NEGATIVE. The within-tier contrast is the cell mean minus the tier mean. The share is the part of Null B shifts at or above the observed contrast, one-sided and not corrected for picking three cells from 47.

- A x BEAR: contrast +0.222, share 0.105. It reads POSITIVE mostly because Tier A is positive overall, and Tier A alone is not clear of zero.
- B x C-VOL: contrast +0.300, share 0.025.
- A x below-SMA, the dip cell: contrast +0.189, share 0.080.

What this means:

- The Tier C evidence stands as evidence for the tier gate. It is about the tier, in every regime that can be cut.
- The dip cell and the two POSITIVE cells are not shown to be regime effects.
- The dip-date sizing rule rests on the operator's ruling and on the risk-premium reading of `spy_dip_forward`. It does not rest on a regime cell.

Limits: the check used the recorded, uncapped book. The v3 replication, the forward read and the ex-stress re-cut were not redone. The three cells were chosen after seeing the data.

Unregistered. The registered verdicts stand.

### `sector_momentum`: could not see one

Nothing ships. Holding the top three SPDR sectors by 12-1 momentum, rebalanced monthly, did not visibly beat holding all nine in equal weight, and the test could only have seen a large gain. This is a third shares-only rule in this entry, run on 2026-11-28 on closes to 2026-11-25.

The registration is [`sector_momentum.md`](../pre-registrations/f1_selection/signal/sector_momentum.md). Both arms are fully invested, so a difference cannot come from holding less. The verdict line reads `>>> sector_momentum HEADLINE (12-1-T3 vs EW-9, pooled 2000-01 to 2026-08, 5 bp): UNDERPOWERED-BY-DESIGN (could not see one: delta80 above REF) <<<`.

| Read | Result |
|---|---|
| Pooled excess, 2000-01 to 2026-08 | +0.19% a year, CI [-2.20%, +2.62%], p 0.8676 |
| Early half, 2000-01 to 2012-12 | -0.75% |
| Late half, 2013-01 to 2026-08 | +1.08% |
| Power (`delta80`) | 4.5% a year; planning reference 3.0% |
| Calibration (bound 0.075) | 0.070, 0.074, 0.056 |
| PBO | 0.656 |

- The information ratio is +0.026. The test would usually see a gain of 4.5% a year or more. A true size of 1% to 1.5% a year is more plausible, so the result never means "no effect".
- The calibration gate passed. Two generators sit just under the bound, and at a 12-month block it would refuse (0.086).
- Alpha against `EW-9` is +0.91% a year (se 1.24%), with beta 0.908.
- Turnover is 5.38 a year, against 0.31 for the benchmark. At 15 bp a side the excess is -0.32%.
- Removing one sector-month (`XLE` 2021-02) turns the excess to -0.38%.
- Years with a positive excess: 11 of 27, against a null base rate of about 0.48.
- All three 3-1 formation cells read `CONTRARY` on the grid, which grades nothing. `3-1-T3` is at -2.96%, p 0.0280.
- Every gate passed. The suite adds 27 tests, and 16 one-step code mutations each fail a named test. A clean-tree rerun reproduced every number.

**What it means.** Momentum among nine sectors shows no visible edge over equal weight after costs, and the test could only have seen a large one. It gives no reason to rank sectors by momentum when choosing an underlying. It gives no reason to avoid doing so either.

The forward read covers 2026-12 to 2029-11 and sunsets 2030-11-30. It reads `STILL-OPEN` with 0 of 36 months complete.

This is the first study built on the 2026-11-28 lessons: a fully invested benchmark, no drawdown test, calibration before any real statistic, power printed with a distinct token, PBO on the graded statistic, and required mutation tests.

#### Grading and post-run review

- The two-analyst grading agrees with the verdict on all 21 criteria.
- An independent review (unregistered) rebuilt every headline figure in plain pandas. They match.
- It found no lookahead. With no delay the excess is +0.38%, and with a two-session delay it is +0.42%.
- The test is about one point liberal. The review ran 2,000 null paths at block 6. Its size there is 0.059, give or take 0.005.
- So the gate did not pass by luck. The module's 0.070 and 0.074 are about one standard error above the true size.
- Power at the 3.0% reference is about 0.46 to 0.56. The 80% figure of 4.5% a year reproduces.
- The registered fallback is the wrong way round. A 12-month block makes the test more liberal, not less. A later registration should fall back to a shorter block.
- The null generators and the power path had no tests. The current code is right, and tests are being added.
- A one-month-stale signal gives about +1% in both halves. It was not registered and is not evidence.

### Also done on 2026-11-27 and 2026-11-28

- The `vol_expansion_long_vol` fetch and result are in the entry below, not repeated here.
- Stale index records were brought to their 2026-11-27 reads for `selection_order`, `hedge_timing`, `emission_timing`, `trigger_entry` and `exit_drawdown`.
- The operator card's [§4](../../docs/deployment-rules.md#s4) gap-up prohibition still cites the September `CONTRARY` read, while H3-GAP now reads `NULL`. The card is untouched; keeping or withdrawing the prohibition is the operator's call.
- The `calendar_drift` rerun is still owed after the 2026-11-30 US close.

The three operator calls and the rerun are next-steps item 20 in [`next-steps.md`](../next-steps.md).

### Exit marks on a print outside the closing quote: common, mean unmoved

Post-hoc and unregistered: a read-only census, no study was run and nothing was re-simulated. On the v4 book about 7% of closed rows have an exit leg marked at a `Latest` outside that day's closing bid and ask. The tier means do not move. Single rows move by up to about 0.4 R, so it is immaterial for headline means and material for single-row reads and small samples such as `vol_expansion_long_vol` `ARM BP` (two such marks in 28 trades).

| Tier | Recorded mean R | Exit-day cap | Full-path cap | Rows with an outside exit leg | Rows whose exit would change |
|---|---|---|---|---|---|
| Results, exact | -0.0202 | -0.0209 | -0.0196 | 79 of 1,051 (7.5%) | 31 |
| Proxy, tweak | -0.0670 | -0.0653 | -0.0649 | 70 of 990 (7.1%) | 30 |

- About 3.2% of all path leg-days are marked that way, and the stop and target rules scan those same marks. Errors run both ways, and no closed row's R changes sign.
- On an affected row the mean absolute change is 0.093 R (Results) and 0.134 R (Proxy). About half of the changed exits are `dollar_stop` fires, mostly pushed later.
- Rows still open at the data end are worse: 11.2% (Results) and 8.0% (Proxy).
- Who they are: 88% of the outside legs have a bid of $20 or more, with a median relative spread of 5.3%. They are expensive, mostly in-the-money legs that the absolute width cap calls junk, not broken quotes. Side observation, not a recommendation: a relative-width cap would remove most of them.
- `spy_put_write`: 0 of 2,310 target-cell exit legs are outside the quote, the hold cells settle at intrinsic, and the primary cell's cycle-mean R recomputes to +0.0194 unchanged. Its `NULL` cannot move.
- Method: every leg's daily mark was re-derived from the cache with production's own functions. It matched the recorded marks on all but 14 rows per tab. The exit scan replay matched the recorded exit on all but 2 Results rows and 1 Proxy row. The capped figures are a recompute on stored marks.

The operator rules; nothing was changed. See next-steps item 22.

### Capped exit marks and the live candidates: `selection_order` O3 does not survive

Capping exit marks to the closing quote changes one live token on the v4 book: `selection_order` O3 stops being a candidate. `emission_timing` ARM L and the `regime_map` tallies keep their tokens. Post-hoc and unregistered: each study was recomputed twice, and all three reproduced their 2026-11-27 reports byte for byte before any cap. Cap (a) caps only the recorded exit day's mark. Cap (b) caps every daily mark and replays the exits.

| Verdict | Recorded | (a) exit day | (b) every mark | Token under the cap |
|---|---|---|---|---|
| `selection_order` O3 paired gain | +0.0744 [+0.0018, +0.1516] | +0.0660 [-0.0081, +0.1452] | +0.0718 [-0.0029, +0.1510] | Fails c1 and c7: `ORDERING-IS-NOISE` |
| O4 band 95th percentile | +0.0696 (O3 at 98th) | +0.0731 (94th) | +0.0748 (94th) | Moves with it |
| `emission_timing` L1 minus L0, pooled | -0.0449 [-0.0862, -0.0113] | -0.0420 [-0.0833, -0.0082] | -0.0439 [-0.0851, -0.0104] | Holds: `STALE-ENTRY-PENALTY (CANDIDATE, NOT A SHIP)` |
| `regime_map` dip cell, A x below-SMA, q | 0.054 | 0.058 | 0.058 | `NULL`, further from passing |
| `regime_map` A x BEAR, q | 0.044 | 0.046 | 0.046 | `POSITIVE` holds |
| `regime_map` B x C-VOL, q | 0.028 | 0.037 | 0.019 | `POSITIVE` holds |

- O3's criteria c2 to c6 pass under all three runs.
- `emission_timing`: the tercile cells that carry the candidate mark change (T1 L3 drops out, T2 L1 comes in).
- `regime_map`: tallies are unchanged under both caps, and the same 8 Tier C cells stay NEGATIVE. The tally stays POSITIVE 2 and NEGATIVE 8. NULL stays 37 and THIN 29.
- `regime_map`: on the printed-not-graded gross basis the dip cell loses its `REPLICATED` mark (q 0.044 to 0.053).

**The row that moves O3.** NVDA 2024-11-26 `bull_call_spread` exited on a day-16 `stop_loss`, set off by a short-leg last print of 34.80 above a closing quote of 30.40/33.65. Capped, it stays open to day 86 and earns +0.680 R. The longer hold changes which later trades the delta cap admits, and O3 swaps MSTR 2025-01-16 for TSM 2025-01-22. The candidate rested on an interval floor of +0.0018, and one exit mark removes it.

- `focus_list` (`FOCUS-BEATS-CARD`) was not recomputed. Its stored report ran 2026-11-26, before the 11-27 re-price, and it was not in the 11-27 suite's re-run set (see that entry). Today's exports give +0.1199, on 193 dates and 318 positions. The report has +0.126, on 190 dates and 310 positions.
- `bear_position_study` (`NO ACTION`) was bounded by arithmetic, not run. Capping cannot make DEMOTE fire: the late half is +0.110 on about 400 rows, and capping moves it by about 0.014 per row at most.
- Not checked: `text_features` (3 in-sample candidates picked from many) and `hedge_timing` (zero survivors).
- `ruin_bound`, checked in a second pass: the cell `N250-F2` holds under both caps, and the guard label does not.
  - The recorded token is `SAFEST ELIGIBLE CELL: N250-F2 G-C`. Under (a) it reads `N250-F2 G-none`. Under (b) it stays `G-C`.
  - The four guard cells of `N250-F2` share one realized walk of 173 positions. Their p95 drawdowns differ by about a dollar in the resample.
  - Under (a) the capped exit timing moves the block length from 60 to 65 sessions. The four cells then tie exactly, and the tie-break picks `G-none`.
  - So the guard label is a tie-break, not evidence for one guard. It already read `G-none` on 2026-10-26.
  - At the $1,000 stop the answer stays `NO CELL MEETS THE BOUNDS` in all three runs.
- `focus_list`, on today's exports only: the token is `FOCUS-BEATS-CARD` from recorded R and under both caps. The gain is +0.1199 recorded, +0.1248 under (a) and +0.1295 under (b). This is not the report of record.
- `pbo_ledger` could not be reproduced to printed precision on today's exports, so no sensitivity is reported for the account-sizing headline.
- No graded v4 A/B-versus-C tier contrast exists (`v4_bridge` prints `LADDER UNVALIDATED`), so the Tier C cells in `regime_map` stand in as the tier-gate evidence on v4.

These are unregistered sensitivities. The registered verdicts stand. O3 should bear no weight until the exit-mark rule is ruled on (next-steps item 22).

### The exit-mark options side by side: no option is free, and none clearly gives a better mark

Every option moves the tier mean by 0.011 R or less, and every one changes the exit of 30 to 94 rows per tier. The relative-width rescue (R10) swaps one imperfect mark for a slightly different one, so the data do not show it is a better mark. Post-hoc and unregistered, read-only: a recompute on rebuilt marks with production's own exit scan, not a re-simulation. K reproduces the recorded exit on 1049 of 1051 Results rows. It does so on 987 of 988 Proxy rows.

Variants on the v4 book, closed rows, Results/exact and Proxy/strike_expiry_tweak tiers. K keeps the rule. C caps a `Latest` mark to that day's closing bid and ask. R10 rescues a quote from junk when its relative spread is 10% or less. R5 and R15 use 5% and 15%, and appear in the bullets below.

| Option | Tier mean R change (Results / Proxy) | Rows changing exit | Rows moving over 0.20 R | Print-triggered stops | `Latest` outside quote | NVDA row |
|---|---|---|---|---|---|---|
| K | 0 / 0 | 0 / 0 | 0 / 0 | 45 / 73 | 3.2% / 3.2% | stopped, day 16 |
| C | +0.0006 / +0.0021 | 31 / 30 | 17 / 18 | 33 / 65 | 3.2% / 3.2% | runs, day 86 |
| R10 | +0.0069 / +0.0080 | 74 / 89 | 37 / 52 | 13 / 30 | 0.9% / 1.0% | stopped, day 16 |
| R10+C | +0.0054 / +0.0110 | 79 / 94 | 41 / 55 | 13 / 29 | 0.9% / 1.0% | runs, day 86 |

- Print-triggered means the $1,000 stop fired on a day when all-closing-mid marks would not have breached it. The totals are 237 Results and 232 Proxy stops.
- `Latest` outside quote is the share of path leg-days marked at such a print. The class table shows C unchanged from K. Under R10 the closing-mid share rises from about 68% to about 74-75%.
- Rows changing the sign of R (Results / Proxy): C 2 / 8.
- The same count under R10 is 8 / 22.
- R5 gives +0.0044 / +0.0070 on the tier mean.
- R15 gives +0.0108 / +0.0053, so the Proxy gain is not monotone in the threshold.
- The NVDA 2024-11-26 `bull_call_spread` row decided the `selection_order` O3 candidate. K, R5 and R10 leave it stopped on day 16. C, R15 and R10+C let it run to day 86. So O3 depends on whether the cap is applied, and the 10% relative rule alone does not change it.

**Mark quality.** On the 13,088 leg-days R10 rescues, the closing mid is not clearly better than the `Latest` it replaces.

- The spread of the one-day change differs by under 1% (0.1692 for `Latest`, 0.1682 for the mid).
- The mid is nearer the next session's mid on 50.9% of leg-days.
- The next mid moves about a third of the way toward `Latest` (slope +0.33, standard error 0.04; +0.31 when `Latest` is outside the quote).
- Inferred reading: `Latest` is not pure noise, and R10 swaps one imperfect mark for a slightly different one.

**Reach.** C touches `junk_day_mark` and its callers. The R variants change `_is_junk_quote`, which about ten research modules import. They also change entry fills: a sold leg that is junk at entry fills at its bid today, and fills at the closing mid once rescued. Under R10 that is 66 Results and 72 Proxy rows. The rough extra tier-mean effect is +0.004 and +0.010, which the table leaves out.

**Cost.** Every non-K option needs the code change with tests, a `--redo` re-price of the v4 book (snapshot first, AC power, no other writer) and a full suite re-run. v3 is frozen and out of scope.

**Limits.** Entry fills, max loss and costs are held fixed. The figures are one recompute on one era, not a forward test.

No option is recommended here. The operator rules (next-steps item 22).

## 2026-11-27 — four mechanical rules off the picks: none ships

Nothing ships. Two rules have a verdict and neither clears its bar. Two have no
verdict yet: one waits for a price bar and one waits for a leg fetch.

The operator asked for fresh mechanisms that use neither the picks nor the flow
layer. The four were chosen on 2026-11-27 and accepted on their defaults. Each
registration passed a fresh second reader before any outcome existed.

| Study | Rule | Verdict |
|---|---|---|
| [`multi_asset_trend`](../study-results/f4_deployment/multi_asset_trend.md) | monthly 12-month trend on nine ETFs | `PBO-VETO` |
| [`spy_put_write`](../study-results/f3_structure/spy_put_write.md) | weekly SPY put credit spread | `NULL`, `ARM H` `NO-ALPHA` |
| [`calendar_drift`](../study-results/f1_selection/signal/calendar_drift.md) | pre-FOMC day and turn of the month on SPY | none: refused at `GE` |
| [`vol_expansion_long_vol`](../study-results/f3_structure/vol_expansion_long_vol.md) | SPY straddle and 1x2 after an `E-VOL` onset | `NULL` straddle and call backspread, `CONTRARY` put backspread (`NULL` with two exit marks inside the closing quote) |

### Why these four

The option cache covers 2022 to 2026, which is one bull tape. Every study on it
is short of power, and a gain there reads as beta. So two of the four are graded
on long price histories, where shares are an acceptable result.

The sibling desk in `agent-trading` was read first. It holds 87 research notes
and 45 rejections, across credit spreads, condors, strangles, covered calls and
debit spreads. It runs no strategy today. One of its lessons is reused here:
split any apparent edge into beta and residual before accepting it.

### `multi_asset_trend`: a shallower drawdown, mostly from holding less; timing not shown

The headline cell is `TB-12-EW` against `EW-9`, at 5 bp a side. `EW-9` is the nine ETFs at equal weight, rebalanced at every execution close.

The drawdown cut is not evidence of timing: a static 45% mix gets most of it ([Findings](#drawdown-tests-on-the-two-trend-studies-holding-less-passes-them)). The selection is not shown either.

| Window | Sharpe | Max drawdown | CAGR |
|---|---|---|---|
| Discovery, 2007-03 to 2016-12 | 0.638 vs 0.484 | 10.1% vs 33.1% | 4.95% vs 5.70% |
| Holdout, 2017-01 to 2026-08 | 0.950 vs 0.763 | 6.9% vs 20.0% | 8.55% vs 10.59% |

- The holdout drawdown difference counts: +0.131, CI [+0.021, +0.235].
- The holdout Sharpe difference does not: +0.187, CI [−0.165, +0.491].
- In-sample PBO is 0.746, above the 0.50 veto line. The verdict is `PBO-VETO`.
- The rule gave up about 2 points of CAGR a year in the holdout. Beta is 0.45.
- Each window holds exactly two benchmark drawdowns, which is the floor.
- The options arm priced 36 of 191 trades. It is descriptive and too thin to read.
- The forward read starts 2026-12 and needs 36 months.

One build ruling needs the operator's eye. Gate GB refused on DBC's adjustment
ratio, which jumped 5.34% on 2024-12-23. The dividend feed lists a distribution
that implies the same jump. The ruling passes a jump above 5% only when the feed
implies it within 0.1 points. The stricter choice is to leave the study `REFUSED`.

#### Post-run review (unregistered)

Every graded figure was rebuilt, and the verdict `PBO-VETO` stands as printed. An independent reader rebuilt them in plain pandas without the module's functions. They match to the printed precision, including the bootstrap intervals and PBO 0.746.

- There is no lookahead. With no execution delay the holdout dMDD is +0.131, and with a two-session delay it is +0.122.
- PBO ranks the 12 cells by Sharpe, while the counted statistic is drawdown. The veto says the grid's Sharpe ranking is noise. It does not say the drawdown cut is overfit.
- The headline cell was fixed in advance. All 12 cells have a holdout dMDD lower bound above zero, from +0.021 to +0.043.
- The benchmark is rebalanced to equal weight at every execution close, as registered. "Buy-and-hold" is the wrong name for it.
- The stored report predates the commit: a dirty tree and a `<first month>` placeholder in the header. The numbers are unaffected.

DBC ruling:

- The 2024-12-23 jump is a real cash distribution. The raw close fell 5.0% while the adjusted close moved +0.08%.
- The raw close went from 22.02 to 20.92.
- The coded check is circular on yfinance data, because yfinance builds the adjusted close from the same dividend feed. It cannot fail.
- Treating that row as a fake dividend moves the holdout dSharpe by 0.003 and the dMDD by 0.000.
- A non-circular check is being added to the gate by another agent. The check is that the adjusted return on the ex-date is near zero.
- Dropping DBC from rule and benchmark gives eight assets, with these holdout figures:

| Measure | Eight assets |
|---|---|
| dSharpe | +0.129 [-0.188, +0.415] |
| dMDD | +0.165 [+0.018, +0.248] |
| PBO | 0.639 |

- Discovery then holds one drawdown episode, below the floor of two. The eight-asset word would be `UNDERPOWERED`, not `PBO-VETO`.
- The second discovery episode is only 11.4% deep, so the floor sits on a knife edge.

Options arm:

- The arm has no DTE band. The earliest cached SPY third-Friday expiry is 2022-03-18, so every 2007-2020 entry picks it.
- Both strikes then collapse. The 136 "strikes coincide" cases are really "no expiry near 65 DTE".
- Thirteen of the 36 priced trades are verticals of 107 to 472 DTE, pooled into the printed mean.
- The arm grades nothing. The honest coverage figure is "from the first cached SPY expiry: 22/41".

### `spy_put_write`: a beta trade with nothing left over

The window is signal weeks 2022-01-31 to 2026-10-26. The primary cell priced 232
trades on 55 monthly cycles.

- `ARM Z` is `NULL`: cycle-mean R +0.019, CI [−0.072, +0.095].
- Dropping 2024's cycles turns the mean to −0.004.
- `ARM H` is `NO-ALPHA`: alpha −0.034 a month, CI [−0.069, +0.000]. Beta is 4.49.
- That alpha is per $25,000 of reference capital, about −$853 a month.
- PBO is 0.829. No other cell shows an edge.
- One lot never fits the $1,000 stop. The median max loss is $4,398.

The sample leans favourable. Thirteen 2026 weeks are unpriced, mostly the October
and November expiries. On those weeks SPY fell 2.4% from fill to expiry. On the
30 priced 2026 weeks it rose 1.1%.

`index_vrp` closed short index vol as a hedge. This study closes the other half:
on these quotes the put spread does not pay beyond its beta.

#### Post-run review (unregistered)

Numbers confirmed; the cycle-mean is about zero once the uncached November 2026 cycle is
counted; `NULL` stands. This review was not registered and changes no verdict.

- Rebuild: all 232 primary entries were rebuilt from the raw quote files with separate code.
  Expiry, strikes, fill date, credit, max loss and R match. Cycle-mean R is +0.0194, CI
  [-0.0710, +0.0947]. ARM H alpha is -0.03414 and beta 4.4943. PBO 0.829 reproduces.
- The cache holes are not neutral. Two in-window cycles have no priced trade: 2026-11-20 (5
  weekly entries) and 2026-10-16 (4 entries). SPY fell 9.7% to 11.5% from those fills to the
  11-20 expiry, so every planned spread there settles within $0.20 of full width.
- Counting the 11-20 cycle at about -1 R moves the cycle-mean from +0.0194 to +0.0012. Its
  credits are estimated at the 2026 median of 0.157 of width, not quoted.
- Two winning weeks are also unpriced (2024-08-05, 2026-03-30). The verdict is `NULL` either way.
- ARM H months stop at 2026-08, so the October-November fall is in neither arm.
- Reading ARM H: alpha is per $25,000 of reference capital, not R. Beta 4.49 is not a units
  error: about 4.65 spreads are open at a month-end, each worth about 45 SPY shares. At a
  $100,000 reference, beta is about 1.12.
- Short gamma shows. The slope is 5.50 in down months (n 19). It is 3.37 in up months (n 35).
- The comparator is SPY levered 4.49 times with no financing cost, as registered. With the
  T-bill rate charged, alpha is -0.019. With dividends added too, it is -0.024 [-0.059,
  +0.010]. Do not quote -0.034 as the cost against SPY without this.
- `NO-ALPHA` is borderline: the interval's upper bound is +0.00043, and one bootstrap seed in
  20 prints `NEGATIVE-ALPHA`. The financing-adjusted reading moves away from zero.
- Power: a true cycle-mean R of +0.05 is detected about 22% of the time.
  A true +0.10 is detected about 65%. About +0.12 is needed for 80%. The test rules out a cycle-mean above about +0.095. It cannot
  tell a small positive edge from zero.
- PBO 0.829 is not near-identical cells (median cross-cell correlation 0.53).
- The likely cause is rank reversal by regime. Target exits lead in 2022 and 2025. Hold exits
  lead in 2023, 2024 and 2026. PBO does not enter a `NULL`.
- Two entries filled the short leg at its bid under the junk-quote rule (2024-07-29,
  2025-02-03), as registered. The trades file has no column that shows it.
- Test gaps (closed by another agent): the monthly mark-to-market series behind ARM H, the
  cycle as the bootstrap unit, and the D+1 wiring in the pick step.
- Run of record: the stored report ran on a dirty tree, but the code behind it is committed.
  A rerun would re-pick strikes, because the 2026-11-27 fetch added $1-strike SPY contracts
  (the same cause moved four descriptive option trades in `multi_asset_trend`). Do not rerun
  without saying so.

Size, plain fact, with the short strike at spot. The primary cell's max loss per lot has median
$4,398 and minimum $2,330. No recommendation.

| Spread width | Weeks that fit a $1,000 stop |
|---|---|
| $10 | 100% of 230 (median max loss $682, max $866) |
| $15 | 29% |
| $20 or wider | never |

### `calendar_drift`: built, no verdict

Gate `GE` requires SPY closes through the registration date, 2026-11-27. The
fetch ended at 2026-11-25, so the run refused before any return was computed.
The rerun is owed after the 2026-11-30 US close, the first session after the registration date. GE now requires that session, so the graded sets are final on the first run.

A pre-run review on simulated returns found the test correctly sized, with a gross rejection rate near 5.5% at a nominal 5% and no p-value floor.
Its power is about 0.80 for a pre-FOMC effect of 40 bp a day and for a turn-of-month effect of 15 bp a day.
At 20 bp a day the pre-FOMC power is about 0.21. At 10 bp a day the turn-of-month power is about 0.36. The review added the build rulings before any outcome.

`config/fomc-history.yml` holds 234 scheduled decision days from 1994 to 2023-05.
It was committed before any price was downloaded. 2020 is the one year with seven.

### `vol_expansion_long_vol`: the put backspread's loss rests on two exit marks; the other two are noise

The long straddle and the call backspread print `NULL`. The put backspread prints `CONTRARY`: it lost money after a SPY `E-VOL` onset. Nothing ships.

The window is in-sample onset dates 2022-03-01 to 2026-09-22: 28 onsets and 175 calm weeks. The headline cell is a 5-session hold on a monthly expiry near 30 DTE. All 12 cells priced 28 of 28 onsets. One calm-week put-backspread entry dropped as `no_entry_quote`, so that control has n 174.

| Arm | n | meanR | CI95 | Gain vs calm weeks | Verdict |
|---|---|---|---|---|---|
| `ARM S`, long ATM straddle | 28 | -0.018 | [-0.095, +0.108] | -0.006 [-0.087, +0.122] | `NULL` |
| `ARM BC`, call 1x2 backspread | 28 | +0.009 | [-0.057, +0.077] | +0.023 [-0.047, +0.094] | `NULL` |
| `ARM BP`, put 1x2 backspread | 28 | -0.043 | [-0.072, -0.015] | -0.039 [-0.069, -0.008] | `CONTRARY` |

- `ARM BP` clears Holm correction: p 0.0102 on the arm, 0.0456 on the gain.
- PBO over the 12 cells is 0.572, above the 0.50 bar. It bars promotion of all three arms.
- The forward read starts with onsets from 2026-11-27. None has occurred, so all three arms are `STILL-OPEN`.
- Every verdict line carries the disclosure that VIX direction after 23 in-window onsets was printed before registration.
- The fetch took about 486 SPY contracts from Barchart over six rounds on 2026-11-27.
- A `CONTRARY` long-straddle result is no evidence for selling straddles, because no short side is graded.
- The backspread result says nothing about tail loss beyond five sessions or about margin.

This closes next-steps item 18 as run. Only the forward read remains.

#### Post-run review (unregistered)

The put backspread's `CONTRARY` rests on two off-clock exit marks. It reads `NULL` when they are kept inside the closing quote. The registered word `CONTRARY` stays the verdict of record, and it must not be cited without this line. Any revisit is a new registration.

An independent review re-priced all 608 headline trades (84 onset, 524 calm) from the raw cache files with separate code. There were 0 mismatches, and the statistics and PBO 0.5723 reproduce. Calm weeks are defined looking back only, so there is no lookahead.

Two `ARM BP` exit marks are intraday `Latest` prints outside that day's closing bid and ask. Both sit on legs whose quote was wider than twice the legacy Cboe width for that bid (about $2 for a bid of $20 or more), so the junk rule marked them at `Latest`. The trade's other leg was marked at its closing mid, so one exit mixes two clocks. Both marks go against `ARM BP`.

- Onset 2025-03-31, exit 2025-04-08: the long 533 put was marked at 34.00. The closing bid was 41.18, and 34.00 is below intrinsic.
- Onset 2025-02-24, exit 2025-03-04: the short 594 put was marked at 21.00. The closing ask was 19.87.

| `ARM BP` exit mark | meanR | CI95 | Verdict |
|---|---|---|---|
| As run | -0.043 | [-0.072, -0.015] | `CONTRARY` |
| `Latest` kept inside bid and ask | -0.022 | [-0.067, +0.046] | `NULL` |
| Liquidation side | -0.022 | [-0.067, +0.046] | `NULL` |
| Closing mid | -0.014 | [-0.064, +0.068] | `NULL` |

- Under the bid and ask cap the gain against calm weeks is -0.018, Holm p 1.0.
- `ARM S` and `ARM BC` stay `NULL` under every mark.
- `ARM BP` lost on 21 of 28 onsets, about $103 a unit over five sessions. That is about 10% of the short put's premium. Calm weeks averaged about $12.5.
- Twenty-eight calm entries have an `E-VOL` day inside their hold. This understates the `ARM S` and `ARM BC` gains by about 0.012 and 0.028. It does not create `ARM BP`'s result: against truly calm weeks its gain is -0.045, not -0.039.
- One calm `ARM BP` entry (2026-07-06) dropped as `no_entry_quote`. Its cache file `SPY_20260821_710.00P.csv` ends 2026-06-12. The await gate does not check that a file reaches the fill and exit dates, so "fetch plan 0" does not prove full coverage. One trade of 175 is affected.
- `backtests/study_output/vol_expansion_long_vol-latest.txt` predates the print-order change. Its numbers are unaffected.

The off-clock exit mark comes from the shared junk-quote rule in `scripts/backtest/simulate.py`. A quote is junk if the bid is 0 or less, if ask minus bid exceeds the mid, or if ask minus bid exceeds twice the legacy Cboe width for that bid ($0.50 under $2, $0.80 under $5, $1.00 under $10, $1.60 under $20, $2.00 at $20 and above). Since 2026-10-23 an entry never uses `Latest`: a junk bought leg with a bid fills at the closing mid, a junk sold leg at its bid, and a bought leg with no bid is refused. There is no separate exit pricing. The exit fill is the same daily mark the stop and target rules scan, and `junk_day_mark` gives a junk leg that day's `Latest` when it traded. Deep in-the-money legs on big-move days are wide, so the main book may carry the same marks. The main-book census below measured it. Changing the rule is the operator's call and needs a re-price: next-steps item 22.

### What this adds to the programme's picture

- Shares-based trend is the one rule here with a measured benefit, and it is a
  drawdown benefit paid for in return.
- Selling SPY puts adds leverage to SPY and nothing else.
- The move to mechanical rules still has no rule that beats holding the index.

## 2026-11-27 — re-price, partial-bar strip, and the full suite on the unsealed dates

**The suite now runs clean on a repaired book, and the picks still show no edge.** All 61 studies
exit 0 and pass their own self-checks. `prompt_eval`, `book` and `focus_list` were not re-run.
One new in-sample `CANDIDATE` printed (`selection_order` O3). The reason for one retired rule
weakened (`bear_position_study`). Five studies still wait on option legs.

### What was wrong with the book

- **Partial bars priced as closes.** A cache file fetched during the US session ends in a
  partial bar for that day. The backtest priced it as a close. Commit 49ea5c9 judges sessions in
  ET and treats a bar as final only after 16:15 ET.
- **3,744 cache files still held such a bar.** The studies read the cache directly, so they
  disagreed with the fixed backtest. The bars were stripped in place. The originals are in
  `backtests/run_logs/partial_bar_originals-20261127.tar.gz` and in the 10:00 cache push.
- **Rows priced before a refetch.** Re-pricing one date refetched contracts that rows on other
  dates share. Those rows went stale.

### What was re-priced

| Step | Rows |
|---|---|
| `--redo` on BacktestResults | 37 dates |
| `--redo` on BacktestProxy | 24 dates |
| Cache-only stale re-price after the strip | 12 results rows; 9 proxy rows replaced, 3 added |
| Forced cache-only proxy `--redo` | 2026-08-14, 09-15, 11-25 |

The self-check gates now pass, with none loosened:

| Gate | Result |
|---|---|
| `narrow_to_fit` GN3 | 591 of 591 rows reproduce |
| `hedge_structure` R2 | 2,073 of 2,073 reconstruct |
| `exit_mechanism_study` calibration, debit | 0 HARD of 930 |
| `exit_mechanism_study` calibration, credit | 0 HARD of 281 |
| `exit_mark_clock` G-REPRO | 137 of 137 and 7 of 7 |

Three gaps were found and filed:

- The journal still writes partial bars into the cache ([next-steps 2.34](../next-steps.md#234-partial-bars-still-enter-the-option-cache-from-the-journal--open-filed-2026-11-27)).
- The proxy's stale check misses a nearer strike ([2.35](../next-steps.md#235-the-proxys-stale-check-misses-a-nearer-strike--open-filed-2026-11-27)).
- `macro_event_study` refused on a short FOMC minutes calendar until two 2026 dates were
  added ([2.36](../next-steps.md#236-the-fomc-minutes-calendar-needs-a-top-up-every-six-weeks--standing-filed-2026-11-27)).

### Verdicts that moved

Compared with the pre-unseal reports and the first post-unseal pass. Causes: F is forward data
and a larger book; R is today's re-price and strip.

| Study | Before | Now | Cause |
|---|---|---|---|
| `selection_order` | `ORDERING-IS-NOISE` | `ORDERING-MATTERS — O3 clears all seven. CANDIDATE, NOT a ship` | F |
| `bear_position_study` | `DEMOTE TO VETO` | `NO ACTION` | F |
| `regime_map` | 3 `REPLICATED` cells | 2; A x below-SMA dropped | F |
| `hedge_timing` | H1-DECLINE `TIMING-CANDIDATE` | `TIMING-CANDIDATE survivors: 0` | F, R |
| `text_features` | 2 `CANDIDATE` | 3: `thesis_len` added | R |
| `volume_signal` | `LIQUIDITY-PROXY` | `NULL — the volume column is CLOSED` | F |
| `adaptive_ladder` forward | `STILL-OPEN` | `NULL` | F |
| `spy_benchmark` | `DOES-NOT-BEAT` | `NOT BUILT — AWAITING SCRAPE` | F |
| `selloff_put_diagonal` | `NO-EDGE (PROVISIONAL)` | `NOT BUILT — AWAITING SCRAPE` | F |
| `staged_exit` | one `REACTIVE-AGAIN` cell | none | R |
| `ruin_bound` | `N250-F2 G-none` | `N250-F2 G-C`, a near tie | R |
| `portfolio_delta` | crashed on a missing delta | `NOISE` | fix 5e94277 |

Notes on the table:

- **`selection_order`:** the paired gain is +0.0744 [+0.0018, +0.1516]. The CI floor sits near
  zero. It passes criterion 7 because the random band's 95th percentile fell
  further than the arm did:

  | | Arm | Band p95 |
  |---|---|---|
  | First pass | +0.0829 | +0.0854 |
  | Now | +0.0744 | +0.0696 |
- **`bear_position_study`:** the ex-window mean is now -0.089 [-0.182, +0.011]. It was -0.306.
- **`thesis_len`:** the cell is `bull_call_spread` Tier B, dR +0.302 [+0.062, +0.537]. It is
  in-sample, picked from many, and needs PBO and a forward grade.

`hedge_sizing`, `exit_from_text` and `ladder_overlay` moved at cell level only. Every other
study's verdict tokens held.

### The dip-date cell

| Read | A x below-SMA, in-sample | A x BEAR, forward |
|---|---|---|
| 2026-10-26 | +0.333, adjusted p 0.029 | n=0 |
| 2026-11-26 | +0.270, adjusted p 0.076 | n=19, -0.591 |
| 2026-11-27 | +0.270 [+0.054, +0.498], adjusted p 0.054, `NULL` | n=20 on 12 dates, -0.603 [-0.690, -0.522], `STILL-OPEN` |

The cell still misses its threshold. The card now stages dip-date size and never goes full size
at once (operator ruling 2026-11-26, commit 943f8dc).

### `bear_arm`

`REVERT CONDITION FIRED` still prints, on condition (c). The 2026 year delta is now -0.0056,
against +0.0050 before the unseal. The rule it guards has been off since 2026-08-24.

### Still waiting on legs

Each fetch exposes the next strikes, so fetch and re-run alternate. Three rounds ran on
2026-11-27, and a fourth for `mechanical_baseline` alone. Most of the rest are unlisted on
Barchart.

| Study | Verdict | Waiting, first pass → now |
|---|---|---|
| `mechanical_baseline` | `NOT BUILT — AWAITING SCRAPE` | 84 → 18 primary trades |
| `mechanical_benchmark` | `NOT BUILT — AWAITING SCRAPE` | v4 M2 38 → 9, M1 6 → 1, M2L 2 → 0 |
| `spy_benchmark` | `NOT BUILT — AWAITING SCRAPE` | 179 → 17 pairs |
| `narrow_to_fit` F3 | `AWAITING SCRAPE` | unpriced 42% → 20%, bar 10% |
| `refuse_floor_forward` F3 | `AWAITING SCRAPE` | unpriced 85% → 43%, bar 10% |

`mechanical_baseline` reached 6 after round 2. Another session's SPY fetch then cached new
strikes, its strike walk picked them, and the count rose to 78 before round 4.

The substitute pool for `narrow_to_fit` is exhausted: the last pass fetched 0 of 1. Its F3
cells cannot grade on this book. `daily_vol_structure` fetches forward legs only once a
`CANDIDATE` prints, so none was fetched.

---

## 2026-11-27 — ticker_regime_move: the per-ticker regime label restates the trend flag

**The play's own regime label cannot be shown to forecast the ticker's stock move.** The
direction test prints `UNDERPOWERED` and the size test prints `NULL`, on v4 and on v3. Nothing
ships, and nothing changes on the deploy card.

_Report: `backtests/study_output/ticker_regime_move-v4-20261127.txt` · record:
[`ticker_regime_move.md`](../study-results/f1_selection/regime/ticker_regime_move.md) ·
registration:
[`ticker_regime_move.md`](../pre-registrations/f1_selection/regime/ticker_regime_move.md) · code
3d2cae8._

The operator asked for a movement test by regime or signal, on stock prices where the option
route had nothing left. The market-level label was already closed by `market_read`,
`state_map` and `direction_hit`. The per-ticker label had never been tested.

```
>>> ticker_regime_move D (BULL - BEAR, 21d beta-adjusted return, own-trend strata, v4 in-sample): UNDERPOWERED <<<
>>> ticker_regime_move S (E-VOL - other vol, scaled 10d move, v4 in-sample): NULL <<<
>>> ticker_regime_move READ (D): UNDERPOWERED <<<
>>> ticker_regime_move FORWARD (LIVE signal dates after 2026-11-27): D STILL-OPEN, S STILL-OPEN <<<
```

### What was tested

- **D, direction.** BULL-labelled tickers against BEAR-labelled ones, on the 21-session
  return net of beta to SPY. It is read inside own-trend strata, so the label must add to a
  50-close trend flag.
- **S, size.** E-VOL-labelled tickers against other vol tokens, on the 10-session absolute
  move over trailing realised vol.
- Stock closes only. No option price, tier or R is read.

### Results

| Era | Rows / dates | D [95% CI] | D word | S [95% CI] | Holm adj p | S word |
|---|---|---|---|---|---|---|
| v4 | 2,923 / 303 | +3.77 pp [+0.66, +6.38] | `UNDERPOWERED` | +0.102 [+0.010, +0.203] | 0.0572 | `NULL` |
| v3 | 1,314 / 141 | -1.00 pp [-5.45, +2.20] | `UNDERPOWERED` | +0.118 [-0.056, +0.310] | 0.3616 | `NULL` |

**D is ungradable because the label and the trend flag almost never disagree.**

| v4 cell | Rows |
|---|---|
| BULL, above own trend | 1,310 |
| BEAR, below own trend | 483 |
| BULL, below own trend | 50 |
| BEAR, above own trend | 27 |

- The floor is 50 rows per cell, and BEAR above trend holds 27. The floor was fixed before
  any outcome and was not lowered.
- So D's point estimate rests on 77 disagreeing rows. Do not read it as an edge. v3 has the
  opposite sign.
- Without the strata the label shows nothing on v4: D-raw is -0.51 pp [-2.67, +1.68].
- On v3 both D-raw (-2.06 pp) and the trend flag itself (-2.47 pp) lean the wrong way. Names
  in an uptrend did slightly worse. These lines are printed, not graded.

**S is `NULL` by the registered family rule.** Its own interval on v4 sits just above zero
(raw p 0.0286). D enters the Holm family at p = 1, so S needed p under 0.025. v3 does not
replicate it. The effect is also small: E-VOL names moved about a tenth more than their
trailing vol implied.

### What it means

- The per-ticker label is a restatement of the ticker's trend. It carries no separate
  information that this data can detect.
- Do not size or pick on the per-ticker direction label.
- The E-VOL tag is a weak lead at most. It is in-sample and mostly on backfilled labels. It
  waits on the forward read, which uses LIVE labels only.
- The `signal` column cannot be tested as a category: 2,907 of 2,923 rows are tagged `FLOW`.

### Limits

- 2,442 of 2,923 v4 rows carry RETRO labels. The model may have known the path.
- 366 rows left for a missing bar inside the 21-session window, about one in eight.
- The LIVE cut has 3 blocks. Its lines are noise and are not read.

### Second reader

A fresh reader checked the registration before any outcome. Five rulings were folded in:
the beta-adjusted outcome, a split guard that keeps real crashes, a frozen in-sample set,
LIVE-only forward rows, and the `IN-SAMPLE-ONLY` word in place of an in-sample `SUPPORTED`.

### Disagreement log

`study_review` graded the v4 report on 2026-11-27 (two analysts, one validator). The files are
`backtests/study_output/ticker_regime_move-review-*-latest.md`.

- **Agreed:** every gate and every in-sample word. D's floor is not met, S's floor is met, S
  misses the Holm bar, and no `SUPPORTED` prints in-sample.
- **Disagreed, unresolved by the validator:** the two forward floors. With zero forward rows,
  analyst A wrote `NOT EVALUABLE` and analyst B wrote `NOT MET`.
- **Ruling:** this is wording only. The registration prints `STILL-OPEN` until a forward
  floor is met, and both readings give that word. No verdict moves.
- **Defects:** analyst A dropped a colon in one quote and collapsed spacing in two. Analyst B
  named the v3 run as the "next read", which the v4 report does not say. All digits match.

### Also seen today: the `night3-suite` re-run

Another session re-ran the suite on 2026-11-27 (61 studies, `financed_spread` still running
at 16:45). This session only read its reports. It did not update `catalog.py` or
`study-map.md` for those studies; that pass is owed by the suite's owner.

Among the 21 regime, signal and ticker studies, 17 print the catalog's words. Four differ
from the catalog:

| Study | Catalog | Today's report |
|---|---|---|
| `regime_map` | A x below-SMA replicated | `B x RM-RVOL=C-VOL POSITIVE` replicates instead; NEGATIVE cells 1 → 8 |
| `hedge_timing` | `VERDICT H3-GAP: CONTRARY` | `VERDICT H3-GAP: NULL` |
| `adaptive_ladder` | `ADAPTS` | `NULL`, as already logged on 11-26 |
| `macro_event_study` | `SURVIVAL-ARTIFACT` | `G0 REFUSAL`, exit 4: the macro calendar no longer covers the book |

- `exit_mark_clock` exited rc=4 on `G-REPRO: 5/6 = 83.3% (bar 98%) FAIL` on the SECONDARY
  tab. It is a designed refusal, not a crash.
- `hedge_timing` matters most: `H3-GAP: CONTRARY` is the support for the §4 gap-up
  prohibition.
- **A slip to know about.** This session ran `make study-record` with no study name. It
  appended the suite's current reports for 62 other studies to `research/study-results/`.
  The appends are verbatim and append-only, and were left uncommitted for the suite's owner.

### Gradings closed 2026-11-27

Four owed `study_review` gradings ran on the suite's 2026-11-27 reports (next-steps 2.26 to
2.29). No verdict moved. The files are `backtests/study_output/<study>-review-*-latest.md`.

| Study | Verdict that stands | Analysts |
|---|---|---|
| `tail_breach` | `UNDERPOWERED` | agree on every verdict |
| `tail_breach_intraday` | PA `NO-FORECAST`, PB `UNDERPOWERED` | agree on every verdict |
| `tail_rebound` | every arm `NO-EDGE` | agree on every verdict |
| `tail_rebound_etf` | every co-primary `NO-EDGE` | agree on every verdict |

Three things the validators could not settle, none of which touches a verdict:

- **Zero forward rows.** One analyst writes `NOT MET` and the other `NOT EVALUABLE` for a
  forward floor with no rows. Ruling: both mean `STILL-OPEN`, the word the reports print.
- **Two provenance blocks.** The runner's header lists five export files these studies do
  not read. The study's own block lists the real inputs. This is next-steps 2.17, still open.
- **Gates that print a bare `pass`.** `tail_breach_intraday` GX does not show its two
  sub-checks, so a grader cannot confirm them from the report.

One arithmetic check is filed: `tail_breach`'s printed drop counts fall short of the SPY
session count, by 5 rows on Y5 and 1 on Y1.

## 2026-11-26 — seal lifted; suite re-run on the unsealed dates (44 of 63 studies)

**The seal's one read is `UNDERPOWERED` on both tiers, and the seal is lifted.** On the sealed
window the deployed set holds 38 Tier A and 26 Tier B positions, against a floor of 40 per tier.
That leaves a census only ([record](../study-results/f4_deployment/holdout_seal.md)). The operator
approved the lift and a full re-grade. `SEAL_LIFTED = "2026-11-26"` (commit 436c8f7).

**The re-run stopped at 44 of 63 studies.** Claude Code killed it when the machine ran low on
memory. Not run yet:
- `financed_spread`, `index_vrp`, `ladder_overlay`, `structure_sweep`
- every f4 study
- every f5 study

`exit_mechanism_study` returned rc=1 under the runner but exits 0 when run directly. It needs a
re-check. All 46 available reports are recorded in `study-results/`.

### What moved

| Study | Before | After the lift |
|---|---|---|
| `adaptive_ladder` | forward `STILL-OPEN`, 0 of 30 dates | forward `NULL`: 41 dates, 91 M0 positions |
| `regime_map` | 3 `REPLICATED` cells | 2 cells; A x below-SMA dropped (see below) |
| `regime_map` A x BEAR forward | n=0 | n=19 on 12 dates, meanR -0.591 [-0.678, -0.518], `STILL-OPEN` |
| `text_features` | every feature `NULL` | `invalidation_level` and `trigger_level` `CANDIDATE` |
| `dip_buy` forward | 0 of 30 dates | below arm 14 of 30, above arm 19 of 30; `STILL-OPEN` |
| `baseline_read` forward | 0 dates | 25 dates in 2 blocks; `STILL-OPEN` |
| `mechanical_baseline` | `NO-REPLACEMENT` | `NOT BUILT — AWAITING SCRAPE`, 84 primary trades |
| `mechanical_benchmark` | ARM M1/M2 graded | census only; legs await a fetch |
| `daily_vol_structure` | 144 cells `NULL` | 163 forward trades await a fetch |
| `selloff_put_diagonal` | armed 2026-11-13 | re-armed 2026-11-25 at dd -0.080; forward `STILL-OPEN` |

`exit_drawdown`, `exit_from_text` and `staged_exit` shifted at cell level only. More cells moved
from `UNDERPOWERED` to `NULL`, and no cell reached `CANDIDATE`. `staged_exit` prints
`REACTIVE-AGAIN` once. Of the 44 studies, 32 show no change in their verdict tokens.

### The sizing cell lost its in-sample replication

The card's dip-date full-size rule rests on `regime_map` Tier A on dates when SPY is below its
50-day SMA.

| Read of v4 A x below-SMA | meanR | p |
|---|---|---|
| 2026-10-26 | +0.333 | 0.029 |
| 2026-11-26 | +0.270 | 0.076 |

This is in-sample movement, not forward data. Rows dated before 09-23 that were open in October
have now closed, and they closed worse. The cell now misses the registered threshold, so it is no
longer `REPLICATED`. The v3 side is unchanged at +0.383. Nothing changes on the card without an
operator ruling.

### The two text candidates

- **Both sit in `bear_put_spread` Tier C**, which the card already vetoes as a selection.
- **The contrast is T3 vs T1:**
  - `invalidation_level`: dR +0.303 [+0.158, +0.450], all criteria `PASS`.
  - `trigger_level`: dR +0.288 [+0.137, +0.435], all criteria `PASS`.
- **Both are in-sample candidates** on a book that grew by 235 rows. They need PBO and a forward
  grade before any weight. An earlier text candidate vanished after the one-clock re-price.

## 2026-11-26 — data refresh, seal condition met, two bug fixes

**The holdout seal's condition is now met, and the seal is not lifted.** After the refresh,
`era.seal_census()` returns `priced_dates: 44` against `need: 40`, `condition_met: True` and
`lifted: None`. Lifting it is a code change to `SEAL_LIFTED` plus the one registered read. That
is the operator's call ([holdout_seal](../pre-registrations/f4_deployment/holdout_seal.md)).

### What ran

- **Analysis backfill.** AnalysisClaude had nothing for 2026-11-19, 11-23 or 11-25. Each date
  ran on 2026-11-26 through `python3 -m scripts.analysis_pipeline --date D`. These three rows
  were written after the fact, so treat their MARKET labels as retro labels.
- **Daily loop** (`START=2026-11-18`). It finished all eight steps. The backtest simulated 36
  plays, and the proxy ran too. The deploy card is now session 2026-11-25, with analysis one day
  old. The caches were pushed once as `research-caches-20261126-1328`.
- **Exports.** The new exports hold BacktestResults 1,214 rows, BacktestProxy 2,286 rows and
  AnalysisClaude 3,826 rows.

### Bug fixes

- **2.22, `signed_dn`.** A missing delta or underlying now gives `None`, not 0.0.
  - Cap admission keeps the old reading through `signed_dn_or_zero`.
  - On the default config, `account_sim` now leaves out 2 of 308 taken positions.
  - The average delta-notional total rose slightly on both arms, as the table below shows.
  - No P&L, census, taken count or session gross/net figure moved.

  | `account_sim` arm | Taken positions | Avg delta-notional before | After |
  |---|---|---|---|
  | First (308 taken) | 308 | 3,073 | 3,093 |
  | Second (345 taken) | 345 | 2,991 | 3,009 |
- **2.17, fingerprint.** The runner's input list now names the BaselineDaily export, so a fresh
  BaselineDaily export changes the fingerprint. Every study opens one new `study-results` section
  on its next record. The "unversioned" header that 2.17 proposed is not built.
- **Stale verdicts.** `catalog.py` and `study-map.md` now carry the latest verdicts for these
  studies: `mechanical_baseline`, `selloff_put_diagonal`, `daily_vol_structure`, `structure_sweep`,
  `spy_benchmark` (2026-11-10 run, `DOES-NOT-BEAT`) and `ticker_pattern` (P1 `NULL`). The GLD flag
  is gone. `structure_sweep` and `daily_vol_structure` moved from `open` to `null`.

### `bear_arm` re-check

The operator asked for this on 2026-10-27. Clause (c) still fires on 2025 at -0.0014:
`REVERT CONDITION FIRED`. The census prints `n_rows=338 n_dates=181 -> FLOOR MET`. Clauses (a) and
(b) pass, at $+4,869.50 and +0.0895. The failing year is closed data, so new rows can never clear
clause (c). The rule it guards has been off since 2026-08-24 (`structure_exit.enabled` false).

## 2026-11-21 — trend_overlay: a slow trend rule roughly halves drawdown, but not clear of noise

**Faber's 10-month trend rule cut the S&P 500's worst drawdown by about half in both windows, but the bootstrap cannot rule out zero, so it prints `NO-DRAWDOWN-BENEFIT`.** Discovery and holdout agree. The cost was about 1.5 points of CAGR a year, mostly whipsaw. **Nothing ships, and the live net cap stays at 2.50.**

_Report: `backtests/study_output/trend_overlay-latest.txt` · record:
[`trend_overlay.md`](../study-results/f4_deployment/trend_overlay.md) · code aee4477 (working tree
clean) · run 2026-11-21 23:17._

_Era: Population A reads unversioned market closes (`^GSPC` from 1948, SPY, `^IRX`), cut at
2026-09-22. Population B reads the v4 book, 279 pre-seal signal dates, with 170 sealed rows
withheld. Forward opens 2026-11-21._

_Graded by two analysts and a validator: every verdict and gate agrees. They split only on
whether PBO is a graded line; the registration says it is not._

**In production.** Nothing changes. `caps.net` stays 2.50 in `config/account-sim.yml` and in the
journal's risk step.

### What was asked

Every earlier trend test asked whether a trend break forecasts returns, and all were null. This
[pre-registration](../pre-registrations/f4_deployment/trend_overlay.md) asks the published question
instead: does a slow trend rule, used as a switch to cash, lower the maximum drawdown at about the
same return? The sources are Faber (2007), Moskowitz, Ooi and Pedersen (2012), and Hurst, Ooi and
Pedersen (2017).

The headline rule is [`trend_overlay T-10M`](../arm-index.md#trend_overlay): hold the index while the
`^GSPC` month-end close is above its 10-month SMA, else cash at 0%. It trades one session after
the signal and pays 10 bp per switch. A pass needs the 2.5th percentile of the bootstrapped
drawdown cut above zero.

### Result

| Object | Window | MDD long → overlay | ΔMDD [CI] | ΔCAGR | Word |
|---|---|---|---|---|---|
| `T-10M` | discovery 1993–2026, SPY total return | 55.2% → 27.9% | +0.273 [−0.009, +0.457] | −1.53 pts | `NO-DRAWDOWN-BENEFIT` |
| `T-10M` | holdout 1950–1992, `^GSPC` price | 48.2% → 33.2% | +0.150 [−0.042, +0.335] | −1.38 pts | `NO-DRAWDOWN-BENEFIT` |
| `T-200D` | discovery | 55.2% → 25.6% | +0.296 [−0.030, +0.443] | −2.78 pts | not graded |
| `T-200D` | holdout | 48.2% → 19.0% | +0.292 [+0.026, +0.390] | −0.73 pts | not graded |
| `T-12M` | discovery | 55.2% → 33.7% | +0.215 [−0.042, +0.410] | −1.26 pts | not graded |

- **The shape is the published one.** Calmar (CAGR over maximum drawdown) rose in both windows:
  0.197 to 0.336 in discovery. In holdout it rose from 0.164 to 0.196. The rule held cash about a
  quarter to a third of the time.
- **The interval is the problem.** Both lower bounds sit just below zero. One drawdown figure is a
  noisy order statistic, and four or seven bear markets do not pin it down.
- **Two printed-only lines would have passed.** Discovery with T-bill cash and discovery with a
  504-session block both clear zero. Neither re-grades the headline.
- **PBO is 0.828 in discovery and 0.261 in holdout.** The three rules swap places between
  halves, so no "best rule" claim is allowed. With three rules the noise baseline is about 0.67.

### Where the savings and the cost come from

| Episode (long falls 20%+) | Long depth | `T-10M` drawdown | Saved, peak to trough | Saved, peak to recovery |
|---|---|---|---|---|
| 2000-03 → 2002-10 | 47.5% | 12.4% | +0.533 | +0.332 |
| 2007-10 → 2009-03 | 55.2% | 17.8% | +0.744 | +0.205 |
| 2020-02 → 2020-03 | 33.7% | 12.4% | +0.320 | +0.004 |
| 2022-01 → 2022-10 | 24.5% | 27.9% | +0.084 | −0.213 |
| 1987-08 → 1987-12 (holdout) | 33.5% | 33.2% | +0.132 | −0.063 |

Savings are in log points against the long position.

- **Long bears paid.** The slow, grinding bear markets are where the rule earns its keep: the
  dot-com bust, the financial crisis, and 1973–74 in the holdout.
- **Fast crashes did not.** The rule was still in for October 1987 and late for the 2022 low.
- **Whipsaw is the price.** Short OUT spells that re-entered within a quarter cost about 3.1
  points a year in discovery. In holdout they cost 2.3 points a year.

| Window | Whipsaw spells | Whipsaw cost, log points a year | Given up outside every episode, log points |
|---|---|---|---|
| Discovery | 16 | −0.031 | −0.794 |
| Holdout | 19 | −0.023 | −0.702 |

### Population B, the book's net cap

`B-SWITCH` cuts the net cap to 1.00 on entries while `T-10M` is OUT. Too few signal dates fell
under it: 15, against a floor of 20. They sit in two spells, April–May 2025 and March–April 2026.
So it prints `UNDERPOWERED` and concludes nothing.

The census points the other way from Population A. The switch took 10 fewer positions, made
$14,120 less and deepened the realised drawdown by $4,572. The refused entries were dip entries
that later paid, which matches the [`dip_buy`](../study-results/f1_selection/regime/dip_buy.md) lead.
`account_sim`'s artifacts were byte-identical after the run (gate GA), and gate GW showed the
wrapper is neutral.

### What this means

For an index holder, the rule behaved as published: shallower worst drawdown, a modest return
cost, paid for in whipsaw. The study cannot call that cut clear of noise at the registered bar.

For the live book, nothing supports a trend-keyed net cap. The only in-sample read is too thin and
leans against it, because the book's below-trend entries were dips that recovered.

**Caveats.** `^IRX` has no close on 28 discovery sessions; those earn 0% in the T-bill line, and
the report's note blames pre-1960 dates. Holdout returns are price-only.

**Next.** No new item in [`next-steps.md`](../next-steps.md). The forward read waits for a forward
20% bear market or the 2029-11-21 sunset.

---

## 2026-11-21 — signal_call_calendar: no edge after a bear or extreme-vol signal

**A SPY call calendar opened after a mechanical BEAR or E-VOL signal did not pay in 2022-02-01 to 2026-09-22.** Both arms print `NULL`, and neither beat the same calendar opened on a calm day. The put spread (`state_map` Q4) and this calendar are two structures on one signal set, and neither pays. **No third structure should go on these signals without a new pre-registered reason. Nothing ships.**

_Report: `backtests/study_output/signal_call_calendar-latest.txt` · record:
[`signal_call_calendar.md`](../study-results/f1_selection/regime/signal_call_calendar.md) · code e5e0e3c
(working tree clean) · run 2026-11-21 20:24._

_Era: current (v4 bare exports). Inputs: unversioned market closes and option quotes, in-sample
signal dates 2022-02-01 to 2026-09-22, forward from 2026-11-21._

_Graded by two analysts and a validator: both arms `NULL`, no disagreement._

**In production.** Nothing changes. The study opens a forward watch only: the first forward run
that prints a word other than `STILL-OPEN` is the verdict of record.

### What was asked

After a mechanical BEAR or E-VOL onset, does a SPY call calendar pay net of commission, and does
it pay more than the same calendar opened on a calm day? The calendar sells a near monthly call
and buys the same strike a month further out, near spot, and
exits at the earlier of 21 sessions and the short expiry. The settings are in the registration.

### Result

**Verdict.**
`>>> signal_call_calendar K-BEAR (call calendar after S-BEAR, 1.03 strike, 30/60 DTE, 21 sessions or short expiry, 2022-02-01 to 2026-09-22): NULL <<<`
and the same line for `K-EVOL`, each tagged `selection fragile`.
`>>> signal_call_calendar PBO: 0.334 <<<`.

| Arm | Calendars priced | Mean R [CI] | Gain over calm days [CI] | Holm p (mean, gain) |
|---|---|---|---|---|
| K-BEAR | 13 | +0.004 [-0.347, +0.358] | -0.171 [-0.576, +0.240] | 0.9834, 0.8468 |
| K-EVOL | 22 | +0.118 [-0.165, +0.403] | -0.057 [-0.398, +0.294] | 0.8204, 0.8468 |
| CALM | 122 | +0.175 [-0.023, +0.374] | n/a | n/a |

- **Both gains are negative.** The calm-day calendar earned more than either signal arm, and no
  Holm p is below 0.8.
- **The intervals are wide.** The half-widths are 0.353 and 0.284, so this is a null on thin
  samples, not proof of no effect.
- **Forward.** Both arms print `STILL-OPEN` with 0 clusters, against a floor of 10.

### What the printed-only tables show

No verdict reads these.

- **The calendar is a direction bet here.** In every arm, including CALM, R is positive when SPY
  rose over the hold (about +0.5) and negative when it was flat or down (about -0.55). The
  calendar did not harvest a vol crush after the signal.
- **VIX above VIX3M is too rare to read.** Only 1 K-BEAR and 4 K-EVOL entries had it.
- **The short leg often expired first.** It did so in 30 to 50% of exits, in every arm.

### Data notes

- `long_strike_unlisted` dropped calm entries, mostly in 2024 to 2026, and a few K-EVOL entries.
  The counts are in the report.
- The fetch took seven rounds, because the nearest-listed walk moved after
  each round. The caches were pushed to Drive once (`research-caches-20261121-2013`).

### What this means

The signal set has now had two structures, a put spread and a call calendar, and neither shows an
edge. Further structures on the same onsets would be a third look at one sample. Any new one needs
its own pre-registered reason, and the forward read is the only clean test left.

## 2026-11-21 — state_map: no market state warned before a top

**No state variable warned before an 8% SPY sell-off in 2016–2026.** The VIX and trend flags
turn on while the fall is under way, not before the top. Once the mechanical BEAR or E-VOL
state prints, SPY did not keep falling on average. So the labels describe a fall in progress;
they do not time an entry or an exit. **Nothing ships.**

_Report: `backtests/study_output/state_map-latest.txt` (v4) and
`state_map-v3-20261121.txt` (Q5 only) · record:
[`state_map.md`](../study-results/f1_selection/regime/state_map.md) · code 744433f (working
tree dirty) · run 2026-11-21 16:11._

_Inputs: Q1–Q4 read unversioned market closes to 2026-11-20. Q5 read the v4 exports of
2026-11-21 13:06._

_Windows: discovery to 2015-12-31, test 2016-01-01 to 2026-09-22, forward from 2026-11-21._

_Graded by `study_review` 2026-11-21: no grader disagrees with a printed verdict
([Grading](#state_map-grading))._

**In production.** Nothing changes. The deployed rules stay as they are, and no entry, exit or
hedge trigger comes out of these flags.

### What was asked

The operator asked whether the bear and extreme-vol states could have been caught early.

- **Q2.** Does any of nine state variables turn on more often in the 10 sessions before the
  top of an 8% fall than on matched calm days?
- **Q3.** After the mechanical BEAR or E-VOL state first prints, does SPY keep falling?

### Q2: the variables confirm the fall, they do not precede the top

**Verdict.** `>>> state_map Q2 READ (state variables before E-DD8 onsets, 10-session lead,
test 2016-01-01 to 2026-09-22): COINCIDENT <<<`. The test window holds 10 closed `E-DD8`
episodes, exactly the floor of 10.

| Candidate | Lead lift [CI] | Coincident lift [CI] | Word |
|---|---|---|---|
| C1 VIX >= 20 | -0.90 [-15.55, +15.85] | +25.72 [+10.44, +39.52] | `COINCIDENT` |
| C2 VIX 252-day percentile >= 0.80 | -3.44 [-8.87, +2.61] | +36.39 [+18.17, +54.54] | `COINCIDENT` |
| C3 VIX up >= 25% in 5 sessions | -4.05 [-5.57, -1.95] | +20.21 [+8.70, +34.27] | `COINCIDENT` |
| C4 VIX > VIX3M | -1.62 [-2.53, -0.79] | +19.81 [+7.74, +33.08] | `COINCIDENT` |
| C5 SPY < 50-day SMA | -10.14 [-14.74, -5.64] | +35.57 [+21.46, +48.04] | `NO-FORECAST` |
| C6 SPY < 200-day SMA | +3.85 [-7.11, +22.14] | +13.31 [+0.64, +31.55] | `NO-FORECAST` |
| C7 SPY < its close 20 sessions ago | -15.11 [-22.32, -5.71] | +37.17 [+24.86, +48.79] | `NO-FORECAST` |
| C8 21-session realised vol > VIX | +0.40 [-7.46, +11.37] | -4.51 [-6.67, -2.67] | `NO-FORECAST` |
| C9 HYG/IEF down > 1% in 20 sessions | -2.23 [-13.63, +15.16] | +13.26 [-8.32, +37.33] | `NO-FORECAST` |

Lifts are percentage points of sessions. C5 to C7 print `COINCIDENT (mechanical)` beside the
word, because a price-trend flag is true after a fall by construction.

- **No candidate leads.** No lead-lift CI sits above 0.
- **Four lead less than calm days.** C3, C4, C5 and C7 have lead lifts significantly below 0.
  The tops came from calmer-than-average VIX: the lead windows held no `Extreme` sessions.
- **Selection is fragile.** `Q2 PBO (27 configs, T = 32 years, S = 16): 0.395  -> selection
  fragile`.
- **The other side.** The printed-only G-LEAD table anchors the window on the trigger session
  instead of the top. It is strongly positive for C1 to C5 and C7. The variables are on in the
  sessions before the -8% trigger, which is during the fall.

| G-LEAD, W = 5 | Lift [CI] |
|---|---|
| C5 SPY < 50-day SMA | +59.69 [+39.03, +78.83] |
| C7 SPY < its close 20 sessions ago | +59.07 [+44.93, +73.22] |
| C1 VIX >= 20 | +47.87 [+31.46, +64.38] |

### Q3: after the state prints, SPY did not keep falling

**Verdict.** `>>> state_map Q3 READ (B10: SPY 10 sessions after a mech BEAR onset vs other
days, test 2016-01-01 to 2026-09-22): NULL <<<`. All six cells print `NULL (PBO veto)`, and
`Q3 PBO (6 configs, T = 32, S = 16): 0.603  -> PBO veto`.

| Cell | Onsets | Mean r after onset | D vs other days [CI] |
|---|---|---|---|
| B5 S-BEAR, 5 sessions | 36 | +0.71 | +0.43 [-0.26, +1.09] |
| B10 S-BEAR, 10 sessions | 35 | +0.39 | -0.19 [-1.44, +0.98] |
| B21 S-BEAR, 21 sessions | 35 | +1.04 | -0.18 [-2.29, +1.61] |
| V5 S-EVOL, 5 sessions | 64 | +0.02 | -0.27 [-0.95, +0.35] |
| V10 S-EVOL, 10 sessions | 64 | +0.26 | -0.32 [-1.28, +0.58] |
| V21 S-EVOL, 21 sessions | 64 | +1.10 | -0.13 [-1.58, +1.17] |

The mean return after an onset is positive in every cell, and no cell differs from other days.
This is a null, not proof of no effect: the intervals are wide. The printed "done" table
says the median share of an episode's fall already made at the BEAR entry close was 0.36 for
`E-DD8`. That uses known episode ends, so it is hindsight.

### Q5: the book by market state, descriptive only

Lag bins on v4: `LIVE 124  NEAR 6  RETRO 1740`. So 93% of the rows are labelled after the fact,
and the v3 export has `LIVE 0`. The Q5 tables carry no verdict and no multiple-comparison
correction. One lag-ALL reading, from the real-priced rows on v4:

| Bear rows entered in state | Rows | R [CI] |
|---|---|---|
| BEAR | 108 | -10.80% [-29.48, +8.21] |
| BULL | 207 | -14.51% [-25.51, -3.38] |
| RANGE | 55 | -6.20% [-26.80, +15.56] |

Bear rows have a negative mean R in all three direction states. One cell split by vol reads
positive, and its interval spans 0.

| Cell, real bear rows, lag ALL | Rows | R [CI] |
|---|---|---|
| v4 BEAR/L-VOL | 47 | +4.30% [-24.97, +33.27] |
| v3 BEAR state | 133 | -9.66% [-26.80, +8.97] |

### Q4 and the forward read

- **Q4 is `AWAITING SCRAPE`.** 11 contracts are missing, for 10 of 39 onsets. No collector
  script exists for them, so nothing priced.
  _Addendum 2026-11-21 (later): see the Q4 addendum below. Q4 now prints `DESCRIPTIVE`._
- **Forward is `STILL-OPEN`.** `>>> state_map FORWARD (episodes and onsets after 2026-11-20):
  Q2 STILL-OPEN Q3 STILL-OPEN <<<`. The forward count is 0 against a floor of 10 episodes.

### Limits

- **10 episodes, at the floor.** Every Q2 interval is wide, and one episode moves the lift.
- **Case-control design.** The lift compares lead windows with matched calm days. It does not
  test a rule that trades on the flag.
- **Hindsight peak.** An episode's top is known only after the fall, so the lead window is
  anchored on information a trader lacks.
- **PBO is fragile or vetoing.** Q2 is 0.395 and Q3 is 0.603. The Q3 veto is why its cells
  print `NULL (PBO veto)`.
- **Q5 labels are 93% RETRO.** A model that may know what came next wrote them.

### Q4 addendum, 2026-11-21 (later): the put spreads priced, and they decide nothing

**Q4 is descriptive and decides nothing.** After the fetch, all 39 onsets priced and the
verdict line moved from `AWAITING SCRAPE` to `DESCRIPTIVE`. The mean returns are small, change
sign across horizons and carry no interval. No other verdict line moved.

- **Fetch.** `fetch_state_map_legs.py` requested 12 SPY puts in two rounds. The first round took
  11 and exposed one nearer strike (2026-04-17 638P), which the second round took. None was
  unlisted and none errored. Report: `state_map-v4-20261121c.txt`.
- **Priced.** 39 onsets built, none awaiting, none dropped. One onset is cut at horizons 10
  and 21 because the exit falls past the data.
- **Refused.** 0 of 39. Every priced cell lists `unpriced 0`.
- **Flag.** Each cell holds 13 to 25 trades, above the floor of 10, so none prints `THIN`.
  The section title still reads "THIN-flagged"; that is the registered wording, not a result.

```
  >>> state_map Q4 (SPY put spread on Q3 signals, 2022 on): DESCRIPTIVE <<<
  onsets from 2022-02-01: 39; strikes built 39, awaiting a fetch 0, dropped 0 {}
  contracts to fetch: 0
  n_truncated (onsets with D + 1 + h past the data, left out): h 5: 0  h 10: 1  h 21: 1
  commission $0.65 per contract per leg-side; R = P&L over the entry debit
    S-BEAR  h  5  priced  14  unpriced   0 {}  mean R -0.078
    S-BEAR  h 10  priced  13  unpriced   0 {}  mean R +0.115
    S-BEAR  h 21  priced  13  unpriced   0 {}  mean R -0.022
    S-EVOL  h  5  priced  25  unpriced   0 {}  mean R +0.005
    S-EVOL  h 10  priced  25  unpriced   0 {}  mean R +0.167
    S-EVOL  h 21  priced  25  unpriced   0 {}  mean R -0.208
```

### A flaw in the printed TURN-ON table

**The TURN-ON table answers nothing.** It reads `followed 0.000` for every candidate in both
windows, against a base rate of 0.080 (test) and 0.079 (discovery). The zero is a result of
how the table is built, not a finding.

- **Rule.** The registration defines `TURN-ON` as the share of a candidate's turn-ons followed
  by an `E-DD8` trigger within 21 sessions. It says turn-ons inside an exclusion zone are
  "counted separately".
- **Behaviour.** The table counts only turn-ons outside every exclusion zone. A zone starts
  at the onset minus 21 sessions, and a trigger always comes after its onset. A session
  outside every zone therefore cannot have a trigger within 21 sessions after it.
- **Implementation.** `report_other_side` in
  `scripts/backtest_study/f1_selection/regime/state_map.py` filters on `z8[t]` and then
  tests `followed(t)`. The in-zone counts print beside the zero, for example C1: 50 outside
  and 42 inside.
- **Effect.** No verdict reads this table. It was printed only. The registration's
  false-alarm question stays unanswered.
- **Unresolved.** A fix would be a disclosed post-hoc descriptive table that counts the
  in-zone turn-ons. It is not built. It needs the operator's decision
  ([`next-steps.md`](../next-steps.md) under *Waiting on the operator*, item 19).

<a id="state_map-grading"></a>
### Grading

`study_review` ran on 2026-11-21 with two analysts and a validator. They found no graded
verdict contradicted by a printed figure, and no misquoted number.

- **The `COINCIDENT` words cannot be checked from the report.** Both analysts rated them
  `NOT EVALUABLE`, because the report prints one Holm p column and it belongs to the lead
  family. The coincident Holm p (m = 6) and the raw p for C5 to C7 are not printed. The
  printed coincident CI lower bounds for C1 to C7 are all above 0.
- **The `LEADS` word is not met on any candidate.** That part both analysts confirmed.
- **Two graders split on small points.** One analyst graded the GB gate MET, the other found
  its VIX half not evaluable. The Q4 gate read `NOT MET` for one and `NOT EVALUABLE` for the
  other. The validator left both unresolved.
- **The report differs from the registration in places.** The printed gap starts on
  2026-09-22, and the registration says 2026-09-23. The "selection fragile" tag sits on the
  PBO line, not beside the words. The Q4 banner reads `AWAITING SCRAPE`, not the template.
- **One count does not reconcile.** The discovery census says 22 `E-DD8` episodes, 19 after
  follow-ons. The printed discovery lift n is 15 or 16 for most candidates. The validator
  could not reconcile them from the report.
- **The tree was dirty at the run.** The header reads `744433f (main, working tree dirty)`.

Re-graded 2026-11-21 on the report with Q4 and the post-hoc table (`state_map-v4-20261121c.txt`).
The graders agree with every printed verdict, and the `COINCIDENT` words now grade `MET`.
They graded Q4 `DESCRIPTIVE` `MET` and did not grade the post-hoc table. Both said the
registered `TURN-ON` table prints `followed 0.000` throughout, and that the registered Q4
per-trade table is not printed. The first-run files are kept with a `-first-run-20261121` suffix.

### Next

- A new item, [`next-steps.md`](../next-steps.md) §2.31: Q4 needs the 11 contracts fetched, and
  no collector script exists.
- Waiting on the operator, item 19: whether to build the in-zone TURN-ON table.
- The forward read needs 10 closed episodes after 2026-11-20, so it will take years. The
  current sell-off is excluded from it.

### Addendum 2026-11-21 (later): report gaps closed, and a post-hoc TURN-ON table

**The post-hoc table below was added after the first report had been read, at the operator's
go-ahead; it is descriptive only, has no verdict, no Holm family and no PBO grid, and the
registered TURN-ON table above stays printed as it was.** The registered verdict banner is
byte-identical after the re-run (apart from the git sha and timestamp header). The re-run is
filed as `state_map-v4-20261121b.txt`. The code changed in printing only, and no statistic moved.

**Gap 1: the coincident p-values are now printed.** They are the numbers behind the
`COINCIDENT` words. C5 to C7 are outside the family and print the raw p.

```
C1  coincident Holm p 0.0008 (raw 0.0004, n 10)
C2  coincident Holm p 0.0000 (raw 0.0000, n 10)
C3  coincident Holm p 0.0000 (raw 0.0000, n 10)
C4  coincident Holm p 0.0000 (raw 0.0000, n 10)
C5  coincident raw p 0.0000 (outside the family, n 10)
C6  coincident raw p 0.0326 (outside the family, n 10)
C7  coincident raw p 0.0000 (outside the family, n 10)
C8  coincident Holm p 0.0000 (raw 0.0000, n 10)
C9  coincident Holm p 0.2664 (raw 0.2664, n 10)
```

C8 has a tiny p because its coincident lift is negative (-4.51), so it prints
`NO-FORECAST`, not `COINCIDENT`. C9 has a positive lift and a wide CI, so its p does not clear
0.05.

**Gap 2: the 19 to 16 count reconciles, and it is a registered rule, not a bug.** The
registration says an episode with fewer than 20 control sessions leaves the cell and is
counted. Three of the 19 discovery episodes leave every candidate's cell for that reason. C2
loses one more because its 252-session window is not full. C4 and C9 lose 11 more because
VIX3M starts in 2006 and HYG in 2007.

```
discovery C1  19 -> n 16   missing  0   few_controls  3
discovery C2  19 -> n 15   missing  1   few_controls  3
discovery C4  19 -> n  6   missing 11   few_controls  2
```

The test window loses none: 10 to 10 for every candidate. The printed gap line now starts on
2026-09-23, as the registration says. That was a label only.

**The post-hoc table: a turn-on that precedes a trigger is almost always a fall already under
way, not a warning.** It counts every off-to-on turn-on over all sessions, with no zone
filter, and asks whether an `E-DD8` trigger session follows within 21 sessions. It then splits
the followed turn-ons by whether the turn-on came before the peak or between the peak and the
trigger. Test window, 21 sessions, quoted verbatim from the report:

```
H 21  all sessions: 2674 sessions  followed 213 0.080 [0.070, 0.091]  before peak  69 0.026 [0.020, 0.033]  peak-to-trigger 144 0.054 [0.046, 0.063]
C1        H 21  turn-ons   92  followed  16 0.174 [0.110, 0.264]  before peak   1 0.011 [0.002, 0.059]  peak-to-trigger  15 0.163 [0.101, 0.252]  (VIX >= 20)
C2        H 21  turn-ons   73  followed  13 0.178 [0.107, 0.281]  before peak   2 0.027 [0.008, 0.095]  peak-to-trigger  11 0.151 [0.086, 0.250]  (VIX 252-session percentile >= 0.80)
C3        H 21  turn-ons   92  followed  15 0.163 [0.101, 0.252]  before peak   1 0.011 [0.002, 0.059]  peak-to-trigger  14 0.152 [0.093, 0.239]  (VIX up >= 25% in 5 sessions)
C4        H 21  turn-ons   63  followed  13 0.206 [0.125, 0.322]  before peak   1 0.016 [0.003, 0.085]  peak-to-trigger  12 0.190 [0.112, 0.304]  (VIX > VIX3M)
S-BEAR    H 21  turn-ons   35  followed   8 0.229 [0.121, 0.390]  before peak   0 0.000 [0.000, 0.099]  peak-to-trigger   8 0.229 [0.121, 0.390]  (mech BEAR onset)
S-EVOL    H 21  turn-ons   64  followed  10 0.156 [0.087, 0.264]  before peak   0 0.000 [0.000, 0.057]  peak-to-trigger  10 0.156 [0.087, 0.264]  (E-VOL onset)
S-BEAR200 H 21  turn-ons   15  followed   4 0.267 [0.109, 0.520]  before peak   0 0.000 [0.000, 0.204]  peak-to-trigger   4 0.267 [0.109, 0.520]  (SMA-200 BEAR onset)
```

- **Turn-ons are followed about twice as often as an average session.** C1 to C4 and the
  mechanical BEAR onset all sit well above the 0.080 base, as the lines above show.
- **The excess is the fall already under way.** Of C1's 16 followed turn-ons, 1 came before
  the peak and 15 between the peak and the trigger. The before-peak share of all turn-ons
  (0.011 for C1, C3 and C4) is at or below the all-sessions 0.026. No candidate shows a
  before-peak share above the base.
- **The signals show the same split.** All 8 followed mechanical BEAR turn-ons, all 10 E-VOL
  turn-ons and all 4 SMA-200 turn-ons came after the peak. With a 10-session horizon the
  mechanical BEAR onset is followed 7 times in 35 (0.200), again all after the peak.
- **C8 and C9 sit below the base.** Their followed shares are 0.048 and 0.046.

Caveat: turn-ons cluster, so the shares are not independent and the Wilson intervals are too
narrow. The table was specified after the first report was read. The test-window `E-DD8`
count is small (10 closed episodes), so the interval widths understate the doubt.

**In production.** Nothing changes. A bear or E-VOL turn-on is a sign of a fall in progress,
and the table gives no entry or hedge trigger.

---

## 2026-11-21 — bear strategies in 2026: peek, ungraded, sealed dates

**In 2026 the bear strategies only made money because of the current sell-off.**
All three bear sets were losing from January to 2026-09-22. The fall since 2026-10-06 (SPY
779.09 to 689.81, −11.5%) turned the index hedge and the bear plays positive for the year.
The §4 sleeve stand-in ends flat. **Nothing ships.** This read is not a verdict.

_Report: `backtests/study_output/peek-bear-2026-20261121-1306.txt` · era v4 · exports of
2026-11-21 13:06, marks to 2026-11-20 · code 61ec15d (clean) · scratch script sha256
`fef19fa5…` · requested by the operator, who chose a disclosed peek and kept the seal._

**This read used sealed dates.** The script swapped out `era.drop_sealed` in its own
process, so that function counted the sealed rows and kept them. No repo file changed,
`SEAL_LIFTED` is still `None`, and no reader name was added.

| Sealed rows read (signal ≥ 2026-09-23) | Count |
|---|---|
| rows | 285 on 39 signal dates |
| by source | 207 real, 78 tweak (bs excluded) |

**In production.** Nothing changes. The §4 sleeve stays operator policy, and
`index_bear_hedge` stays a forward-only read.

### What was tested

| Set | What it is | Weight |
|---|---|---|
| Book | `index_bear_hedge`'s deployed book: top 3 a day, tier A or B, index bears removed | recorded size |
| A, index hedge | `index_bear_hedge`'s sleeve: SPY/QQQ/IWM bear put spreads | 1/n per signal date |
| B, §4 stand-in | every bear debit row, gap-up days skipped (`hedge_timing.t_gap`, 0.3%), stored production exit | 0.5/n per signal date |
| C, bear plays | every `direction == bear` row in the v4 book; 829 of 839 are bear put spreads | recorded size |

B has no pick rule because none is supported on v4. It also leaves out §4's
"no cheap far-OTM put" clause.

### Result, calendar mark-to-market

Each figure is the change in curve level across the window.

| Window | Book | A | Book + A | B | Book + B | C |
|---|---|---|---|---|---|---|
| 2026-01-01 → 09-22 | +$1,434 | −$30,071 | −$28,637 | −$9,430 | −$7,996 | −$76,819 |
| 2026-09-23 → 11-20 (sealed) | −$102,102 | +$42,198 | −$59,903 | +$9,273 | −$92,829 | +$90,375 |
| **2026 to date** | **−$100,668** | **+$12,127** | **−$88,540** | **−$157** | **−$100,825** | **+$13,556** |
| sell-off, 10-06 → 11-20 | −$98,406 | +$41,712 | −$56,694 | +$8,355 | −$90,052 | +$81,104 |

| Max drawdown inside the window | Book | Book + A | Book + B | C |
|---|---|---|---|---|
| 2026-01-01 → 09-22 | −$39,685 | −$60,209 | −$44,869 | −$96,148 |
| sell-off, 10-06 → 11-20 | −$100,035 | −$60,234 | −$91,193 | −$25,470 |

By signal date the picture is the same. Open rows are marked at 2026-11-20.

| Window | A | B | C |
|---|---|---|---|
| 2026-01-01 → 09-22 | −$12,494 (1 open) | −$4,016 (20 open) | −$42,009 (30 open) |
| sealed | +$29,392 (3 open) | +$5,876 (38 open) | +$61,867 (49 open, marked +$19,125) |

### What it means

- **The index hedge (A) did its job in the sell-off.** It cut the book's drawdown from
  −$100.0k to −$60.2k. That fits the in-sample read, where it cut every sell-off loss.
- **It paid for that between sell-offs.** Before 2026-09-22 it bled $32,100 on sessions
  outside any sell-off. For 2026 it is +$12.1k only because the fall came before year end.
  The whole-era net on the last official run is still −$49,254.
- **The §4 stand-in (B) is too small to matter.** At half size it made +$8.4k in the
  sell-off while the book lost $98.4k. For the year it is flat.
- **The bear plays (C) lost $76.8k before the seal.** Their sealed-window gain more than
  covers it, so 2026 ends positive (table above).
- **Part of that gain is not banked.** $19.1k of it is marks on 49 positions that are
  still open.
- **The deployed book is a bullish bet.** It lost $102k in two months. A hedge sized
  like A recovers about 40% of that. No hedge tested here turns 2026 positive for the book.

### Limits

- **This is one sell-off, still open.** The window was picked because the market had
  just fallen, which is the best moment to look at bears. A rebound would shrink every
  open mark.
- **The sell-off is not forward evidence for `index_bear_hedge`.** Its peak (2026-10-06)
  is before the 2026-10-09 forward cutoff.
- **The book and C overlap the seal's own read.** Sealed figures for them are printed as
  pooled dollars and drawdown only: no tier split, no mean R, no profit factor.
- **A is a subset of C.** The 225 index-bear rows in A are also in C, at a different
  weight.

**This peek spends these reads.** The forward reads of `index_bear_hedge`, `bear_arm`
B2 and `hedge_timing` are no longer blind on 2026-09-23 → 11-20. Nor is the seal's read
on pooled dollars. The disclosure is logged in
[`holdout_seal.md`](../pre-registrations/f4_deployment/holdout_seal.md#disclosed-reads-of-sealed-dates).

**Checks.**

- With the seal on, the script matches the official `index_bear_hedge` run to the dollar.
  That holds on the 2026-01-27 sell-off and on every pre-seal figure.
- G-MTM passes on all four curve sets at the shipped tolerance.
- The official run reproduced −$49,254 before the refresh.

**Data note.** The refresh ran `make daily-loop START=2026-09-01`. The backtest and proxy
re-priced through 2026-11-20. The journal step then failed on Flex error 1003 ("Statement
is not available", a Saturday), so the deploy card was not rebuilt. The cache push was run
by hand.

**Queue.** Nothing new. Any rule change from this needs a registration whose window starts
after 2026-11-20.

---
