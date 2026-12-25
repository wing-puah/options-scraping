# Archive 29 — 2026-12-10: `calendar_drift`, neither calendar window still pays on SPY

_Status: historical (covers 2026-12-10). Not re-reviewed when cut: moved verbatim on 2026-12-26. Live record: [current.md](../current.md)._

Moved here verbatim from `current.md` on 2026-12-26 when the log neared its 400-line limit. Only its
relative links were re-based one level.

---

## 2026-12-10 — calendar_drift: neither calendar window still pays on SPY

Neither the pre-FOMC day nor the turn of the month beat SPY's other days after
publication. `calendar_drift` prints `NULL` on both arms, and nothing ships.

_Era none (market closes and the FOMC calendar only) · SPY sessions 1993-01-29
to 2026-12-09 · first graded run 2026-12-10 from a clean tree at `8a31992` ·
report: `backtests/study_output/calendar_drift-latest.txt` · recorded in
[study-results](../study-results/f1_selection/signal/calendar_drift.md) ·
[pre-registration](../pre-registrations/f1_selection/signal/calendar_drift.md)._

**In production.** Nothing changes. No rule on the operator card uses a
calendar window.

**Evidence.** Delta is the mean daily SPY return inside the window minus the
mean on other days. It is net of 2 bps a side.

- The `PF` window is the FOMC decision day, close to close.
- The `TOM` window is the last session of a month plus the first three of the
  next.

| Object | Population | Events | Delta, bps a day | CI95 | Holm p | Verdict |
|---|---|---|---|---|---|---|
| `calendar_drift` PF | graded, 2012 on | 118 | +0.99 | [-17.91, +20.17] | 1.0000 | `NULL` |
| `calendar_drift` TOM | graded, 2009 on | 214 | +0.45 | [-6.97, +7.86] | 1.0000 | `NULL` |
| `calendar_drift` PF | published years, 1994 to 2011, printed only | 144 | +27.44 | [+6.84, +48.23] | — | none |
| `calendar_drift` TOM | published years, 1993 to 2008, printed only | 191 | +5.75 | [-2.47, +13.88] | — | none |

- **The pre-FOMC drift was there before publication and is not there after.**
  The same close-to-close window shows it clearly in the published years.
- **Each `NULL` rules out an effect of the published size.** The pre-run review
  put 80% power at 40 bps a day for `PF` and 15 bps a day for `TOM`. Both upper
  bounds sit below those sizes. A smaller effect is not ruled out.
- **The leave-one-year-out gate fails on both arms.** The placebo and
  ex-overlap gates pass. These gates decide only a positive result, so the
  verdicts do not move.
- **The grading agrees.** Two graders and a validator matched every printed
  verdict and number.

**Caveats.**

- The `PF` window is close to close. Lucca and Moench measured 2pm to 2pm, so
  this window also holds the reaction after the release. The registration
  names that as a bias against `PF`.
- The record's `population` line counts the SPY file before the refresh. It
  shows 8,515 rows, and the run read 8,524. The report body is right.
- The record header prints `era none` and the report body prints
  `era: current`. Both mean unversioned market data. The header wording came
  with the 2026-11-28 runner change.

**Forward.** Both arms print `STILL-OPEN` with one event each, against a floor
of 40. The registration expects `TOM` to reach the floor around early 2030 and
`PF` around late 2031. Every later run needs `--refresh`, or the forward set
does not grow.

**Next.** The rerun owed in item 20 of [`next-steps.md`](../next-steps.md) is
done, as step S2 of the [2026-12-10 plan](../next-steps.md#plan-20261210). The
pre-refresh row count joins
[item 24](../next-steps.md#spy-put-write-cache) as a tooling note.
