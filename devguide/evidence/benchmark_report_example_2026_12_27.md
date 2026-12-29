# Benchmark results · invented-abc-v1

**Which labelled cases and orderings does each pair share?**

Source invented-rankings · version 1 · invented event · One fixed panel

9 planned occurrences · 9 references · 8 measured · 3 methods

## Independence review

**Conflict** · Conflicts 1 · Gaps 7 · Grouped references 0 of 8 · Groups 0

| Finding | Section | Run | Reason | Count |
| --- | --- | --- | --- | --- |
| Conflict | development | C | tuning | 1 |
| Gap | selection | — | missing | — |
| Gap | units | — | missing | — |
| Gap | units | — | missing groups | 8 |
| Gap | development | A | missing | — |
| Gap | development | B | missing | — |
| Gap | development | C | unknown | 1 |
| Gap | development | C | missing | — |

## Coverage

Of 9 occurrences, 9 passed checks for at least one run and 1 passed for all runs.

| Run | Provider | Bundle | Field | Requested | Passed | Field statuses | Issues |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | invented | A | score | 9 | 7 | abstained (1), failed (1) | missing provider row (2), output status (2) |
| B | invented | B | score | 9 | 7 | abstained (1), failed (1) | missing provider row (2), output status (2) |
| C | invented-local | C-v1 | score | 9 | 5 | abstained (4) | missing provider row (4), output status (4) |

One occurrence can have several issues. Status and issue counts can overlap.

## Paired comparisons

**No labelled observation passes the comparison checks across all runs.**

| Runs | Both passed | Positive | Negative | ROC-AUC | First minus second | Prior use among included observations | Notes and exclusions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A / B | 5 | 2 | 2 | 1 / 0.75 | +0.25 | No known use | excluded · no paired result (4), unlabelled (1) |
| A / C | 3 | 1 | 1 | 0 / 1 | -1 | C tuning (1) | excluded · no paired result (6), unlabelled (1) |
| B / C | 3 | 1 | 1 | 1 / 0 | +1 | C unknown (1) | excluded · no paired result (6), unlabelled (1) |

“Both passed” counts occurrences. The positive and negative columns count the observations included in each contrast. Higher values favour the positive class.

## Recorded costs

Wall sum **3.75 s (partial)** · Timed operations 2 · Started 2 · Unstarted 0 · Unreported 1 · With failures 0

| Run | Wall sum | Max sampled RSS | Missing times | Missing peaks | Reused links |
| --- | --- | --- | --- | --- | --- |
| A | 1.25 s | 32 MiB (supervisor and descendants) | 0 | 0 | 0 |
| B | 2.5 s | Unavailable | 0 | 1 | 0 |
| C | Unavailable | Unavailable | 1 | 1 | 8 |

Distinct reused files 8 · Rejected links 0. Each current operation counts once.

## Interpretation

- Independence requires scientific review. The files alone cannot establish when the plan was fixed.
- The documentation contains conflicts with an independent interpretation.
- Some planned observations or method histories lack supporting documentation.
- Citations were not checked against a local snapshot.
- Each contrast describes only the observations shared by that pair. An overall ranking cannot be inferred.
- Some costs are missing. Only recorded measurements contribute to the totals.
- Reused results contribute no new execution time.

## Provenance

| Record | SHA-256 |
| --- | --- |
| Study | b1cae84378c626802c5e05c5dd7847900f5b3037336264abb402a44543ff8228 |
| Planned assessment | bd6a6ea4b29da974629e6020bef7afeeac806c23ce19c1c19d7198feb0120d88 |
| Evidence | Absent |
| Comparison plan | 5b22594ee859d1fafcfefebf63527f68ad33de8f23775e1eab72445bbe642139 |
| Saved assessment | b82f68f44960a00b8bc33dc195af79ca676a4b3e53e7b8d0b958de14518c3f18 |

## Appendix · Historical costs from D78

These retrospective figures are separate from the study above. They contribute no time or memory to its totals.

| Archive case | Operations | Wall sum (s) | Max sampled RSS (MiB) |
| --- | --- | --- | --- |
| Chu U2OS | 3 | 6.88 | 231.1 |
| BaggingCPP | 2 | 4.18 | 226.1 |
| BaggingCPP follow-up | 1 | 2.80 | 231.8 |
| Sanders | 2 | 7.61 | 226.2 |
| Archive total | 8 | 21.46 | 231.8 |

The archive total uses unrounded times and the largest sampled peak, including the supervisor.

Archived summary SHA-256 `24a3de8921070deb1cf00eabd0d10caccf97eeff7385adb1d2687d9179bd86bb`.
