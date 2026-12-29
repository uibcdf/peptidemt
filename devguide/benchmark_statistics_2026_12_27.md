# Comparing rankings on shared observations

**D75 · 2026-12-27.** The investigator agreed to start [stage 4 of the benchmark plan](benchmarking_2026_12_27.md#proposed-route-to-a-scientific-benchmark)
with coverage and a descriptive paired ROC-AUC comparison on a fixed panel.
**Among the labelled observations that both methods scored, which method
more often puts a positive above a negative?** The [checkout tool](#run-the-fixed-panel-comparison)
answers this question on invented examples. A scientific cohort, endpoint,
independence claim and population inference remain open.

**D76 · 2026-12-27.** The [several-method comparison](#compare-several-methods)
uses the same statistic separately for each pair. The
[Sanders audit](benchmark_reference_panel_2026_12_27.md#retrospective-audit-of-sanders)
checks earlier records separately.

**D77 · 2026-12-27.** Use [recorded costs and report verification](benchmarking_2026_12_27.md#reproduce-a-comparison-and-inspect-costs)
with either comparison mode. On replay, `--costs` adds a single section to
coverage. It preserves the D75 and D76 plan digests, denominators and
statistics. With `--verify-report`, the saved comparison must match the
recomputed report, including the optional cost section when present.

The [X/Y study](benchmarking_2026_12_27.md#a-reference-audit-can-change-the-denominator-again)
already illustrates when to stop. Three shared occurrences give one measured
positive, reused in training. They establish neither a measured negative nor
an independent test panel. Keep the counts and report the comparison as
unavailable. The study tool stops at the reference audit.

## Equal coverage can conceal a reversal

The [A/B panel](evidence/benchmark_statistics_example_2026_12_27.csv) is a
separate arithmetic example. All nine cases, labels and scores are invented.
Both methods were asked about every case. Larger scores favour the positive
class. Score units can differ between methods.

| Case | Reference | A | B |
| --- | --- | ---: | ---: |
| P1 | positive | 5 | 4 |
| P2 | positive | 4 | 2 |
| N1 | negative | 3 | 3 |
| N2 | negative | 2 | 1 |
| P3 | positive | 1 | abstained |
| N3 | negative | 6 | failed |
| P4 | positive | abstained | 5 |
| N4 | negative | failed | 0 |
| U | unlabelled | 7 | 0 |

Both methods return **7/9** scores, including U, and **6/8** among labelled
cases. Each covers three of four positives and three of four negatives.
Even class-specific totals conceal the mismatch. B's zero on N4 counts.

| Planned cases | A only | B only | Both | Neither |
| --- | ---: | ---: | ---: | ---: |
| All nine | 2 | 2 | 5 | 0 |
| Eight labelled | 2 | 2 | 4 | 0 |
| Four positives | 1 | 1 | 2 | 0 |
| Four negatives | 1 | 1 | 2 | 0 |

The area under the full receiver operating characteristic curve (ROC-AUC)
answers the ranking question without a common score threshold. Compare every
positive with every negative within a column. A correct ordering earns one,
an exact tie earns half and a reversal earns zero. Average over those pairs.
Preserve original precision.
Rounding a negative score of 0.491 and a positive score of 0.492 to two
decimals would change a correct ordering into a tie.
[Statistical definition](https://pmc.ncbi.nlm.nih.gov/articles/PMC6472951/) ·
[scikit-learn implementation](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.roc_auc_score.html)

| Population | Positive / negative | A ROC-AUC | B ROC-AUC | Paired difference A − B |
| --- | ---: | ---: | ---: | ---: |
| A's labelled cases, including P3 and N3 | 3 / 3 | 4/9 | — | Unavailable |
| B's labelled cases, including P4 and N4 | 3 / 3 | — | 8/9 | Unavailable |
| P1, P2, N1 and N2 for both | 2 / 2 | 4/4 | 3/4 | +1/4 |

On the shared cases B reverses just P2 and N1. Adding P3 and N3 to A
adds five incorrectly ordered pairs. Adding P4 and N4 to B adds five
correct ones. Comparing the two separate summaries would favour B.
**A leads on the four shared cases.** Neither result establishes how both
methods would perform across all eight labelled cases. If full coverage
is the question, the paired result for that population is unavailable.

## What could change the conclusion?

| Check | Result on the invented panel | Interpretation |
| --- | --- | --- |
| Omit one shared case from both columns | Omitting P1, P2, N1 and N2 in turn gives differences of +1/2, 0, 0 and +1/2. | Two single omissions erase the difference. |
| Add U as positive to both columns | A scores 6/6 and B scores 3/6. The difference is +1/2. | A hypothetical reference favours A. |
| Add U as negative to both columns | A scores 4/6 and B scores 5/6. The difference is −1/6. | Changing that assumption reverses the direction. |

U stays unlabelled in the source. Only a separate, prespecified sensitivity
analysis would consider alternative labels. Each scenario uses the same
reference for both methods, following the reasoning in the
[historical comparison](hydramp_historical_evaluation.md#authority-and-scientific-meaning).
Its endpoint and grouping rules stay specific to that study. The two
scenario values and the four omissions describe sensitivity. None supplies
a confidence interval.

**Why leave the interval empty here?** The panel is fixed and has no
sampling design. Even a mechanical exercise exposes a problem. Drawing
four times with replacement from the four shared cases gives 256 equally
likely ordered draws. In 32 of them all cases have the same class, so
ROC-AUC is undefined. Silently discarding those draws changes the distribution
being reported. Drawing separately within each class would fix the class
counts by design and needs its own justification.

## Run the fixed-panel comparison

From the development checkout, try the [paired comparison](../devtools/benchmark_comparison.py)
on the two [invented examples](../devtools/benchmark_examples.py).

```bash
python -m devtools.benchmark_comparison --example
python -m devtools.benchmark_comparison --example xy
```

| Result | A/B | X/Y |
| --- | ---: | ---: |
| Planned occurrences | 9 | 6 |
| Occurrences passing both selected fields | 5 | 3 |
| Distinct references among those occurrences | 5 | 2 |
| Measured references among them | 4 | 1 |
| Eligible positive / negative references | 2 / 2 | 0 / 0 |
| Paired ROC-AUC, in study order | 1.00 and 0.75 | Unavailable |
| First minus second | +0.25 | Unavailable |

A/B reproduces the [worked example](#equal-coverage-can-conceal-a-reversal).
X/Y retains the repeated positive, unlabelled reference, assumed background,
unpaired negative and unlinked occurrence in the audit. The only shared
measurement has two links. This version has no rule for choosing one of
their scores, so it leaves that reference out of the calculation.

### Plan and replay

The short examples check an empty plan and then replay it in memory. To
inspect the steps separately, save the digest from the first command and
supply it to the second. The example digest below binds the A/B register
and the versioned comparison rules. The example CSV already contains
outcomes and scores. This demonstration cannot establish prospective timing.

```bash
python -m devtools.benchmark_comparison --example --plan
python -m devtools.benchmark_comparison --example --expected-plan-sha256 36d9e8182911ea08b341d1c493b9aaecd8db496cf41526fa6f9fa1f2e184310f --json
```

For separate development fixtures, replace `--example` with
`--study STUDY.json --assessment PLANNED.json` for planning. For replay
use the same study and the completed assessment with the earlier
`--expected-plan-sha256`. Planning rejects results. Replay rejects changed
study bytes, a different plan or mismatched assessment declarations.
A result file has its own SHA-256. Reordering returned rows changes that
file identity while preserving the comparison.

### Reading the report

- **Plan.** In the default mode the [study register](benchmarking_2026_12_27.md#what-the-study-records)
  must select exactly two runs and one output each. The first field in
  the register determines the first term of the difference, regardless of
  provider row order. Both fields must be ordered scores where higher
  favours the measured positive class. Confirm their meaning before use.
  The program checks numeric kinds and relies on the study author for
  direction, context and correspondence.
- **Coverage.** `coverage` retains requests, row positions, field checks,
  failure categories and statuses. `overlap` splits all occurrences and
  each reference class into first only, second only, both and neither.
  Repeats remain visible here. Issue counts can overlap.
- **Membership.** `contrast.included` maps each eligible reference to its
  single occurrence token. `contrast.excluded` records a reason for each
  excluded reference. Unlinked tokens remain in `study.population.unlinked`.
  This implementation excludes references with multiple links, unlabelled
  or assumed outcomes, missing joint results and explicitly different
  sequence texts. Incomplete text stays visible. Text agreement or absence
  alone cannot establish that inputs represent the same subject.
- **Prior use.** This descriptive calculation retains all use histories.
  Check `study.population` and `study.shared` for training, tuning and
  unknown exposure. Neither example establishes independent performance.
- **Statistic.** Both columns use the same eligible units, with equal
  weight. Within each column the tool assigns identical integer ranks to
  equal checked values, preserving the order of large integers and floats
  before calling scikit-learn. `constant_runs` flags uninformative rankings.
  Missing classes, nonnumeric fields or absent scikit-learn give
  `status: unavailable`, reasons and null estimates. The tool computes
  no confidence interval or overall winner.
- **Custody.** Keep the exact plan, study, saved assessment and report
  together. The JSON report contains identifiers and use histories. Raw
  individual scores, sequence texts and free-text failure messages remain
  in the local inputs. The report records the metric implementation and
  version when used.

## Compare several methods

**D76.** Run the invented example with three methods.

```bash
python -m devtools.benchmark_comparison --all-pairs --example
python -m devtools.benchmark_independence --example abc
```

A and B keep the [original nine cases](#equal-coverage-can-conceal-a-reversal).
The [third column](../devtools/benchmark_examples.py) has scores of 2,
1, 1, 2 and 0 for P3, N3, P4, N4 and U respectively. C abstains on the
other four cases. The report identifies C as the fictional local version
`C-v1`. All methods use the same checks.

| Pair in study order | Both passed | Labelled cases used | First ROC-AUC | Second ROC-AUC | Difference | Declared history on these cases |
| --- | ---: | --- | ---: | ---: | ---: | --- |
| A, B | 5 | P1, P2, N1, N2 | 1.00 | 0.75 | +0.25 | No known use |
| A, C | 3 | P3, N3 | 0.00 | 1.00 | −1.00 | C used P3 for tuning |
| B, C | 3 | P4, N4 | 1.00 | 0.00 | +1.00 | C has unknown history for N4 |

A scores higher than B, B higher than C and C higher than A.
**The three comparisons use disjoint labelled cases.** Only U passes
all three checks and it lacks a label. Neither averaging these differences
nor counting pairwise wins answers how the methods compare on one common
population. The last two rows each contain just one positive–negative
contrast. The separate pre-results review flags the tuning record as a
conflict and preserves the unknown history as a gap.

### Plan all pairs before replay

Use these two commands to check the plan and replay the saved example.

```bash
python -m devtools.benchmark_comparison --all-pairs --example --plan
python -m devtools.benchmark_comparison --all-pairs --example --expected-plan-sha256 5b22594ee859d1fafcfefebf63527f68ad33de8f23775e1eab72445bbe642139 --json
```

For local fixtures use the [same study and assessment arguments](#plan-and-replay)
with `--all-pairs` on both commands. Declare one ordered field per run
for at least two runs. For N runs the report covers N × (N − 1) / 2
contrasts, with the earlier field first. The example shortcut
`--example abc` also selects this mode. In Python call `compare_panel`
with `all_pairs=True` at both stages. The separate `peptidemt.dev.all_pairs_plan@1`
digest binds the ordered fields through the study digest and fixes every
pair in that order. The default two-field plan retains its original digest.
Replaying one mode with the other mode's digest fails even with two runs.

The `peptidemt.dev.all_pairs_comparison@1` JSON contains one `coverage`
report for the saved file. Read the following fields together.

- `history` covers all measured references in the register. Each entry in
  `pairs` reports its ordered runs, occurrence overlap, included and excluded
  reference IDs, descriptive contrast and use history on included references.
  The report retains the original register's measured use declarations in
  `study.population`. The independence review also examines unmeasured records.
- Each pair checks only its own shared occurrences and declared views.
  A failure or different view in C leaves A/B unchanged. A nonnumeric field,
  a missing class or unavailable statistics backend leaves the affected
  contrast unavailable, with reasons and counts. The [D75 rules](#reading-the-report)
  on repeated references, missing views, ties and score direction still apply.
- `coverage.passed_all` counts passing occurrences across all methods.
  `common_support` lists the labelled references remaining after the same
  membership checks across every method. It reports counts and exclusions.
  The tool computes no global score, ranking or automatic choice.

The saved file is read once. The report keeps diagnostics for every pair,
so its size grows with the number of cases times the number of pairs.

## Comparison contract and open questions

D75 and D76 cover descriptive comparisons. The recommendations for
inference, other metrics and scientific cohorts below remain proposals.

### Before inspecting scores

Record one primary question, the intended population and whether the claim
concerns a fixed panel or a larger population. Freeze the comparison plan
alongside the [study register](benchmarking_2026_12_27.md#what-the-study-records).
The study digest covers the register. The comparison digest also binds
the statistical rules. Retain separate evidence of when the plan was fixed.

| Choice to record | Consequence for the comparison |
| --- | --- |
| Reference and unit | Require the same observed outcome, subject, context and observation window. Declare permitted input views. Identify repeated records, distinct measurements and related groups. The example gives every eligible unit equal weight. |
| History | For an independent comparison, justify separation from training, tuning and any use of the panel to choose methods. Show reused and unknown histories separately. A declaration of no known use alone cannot establish independence. |
| Fields | Fix the runs, output keys, versions, score direction, positive class, precision and treatment of ties. Require ordered scores for this question. A categorical response alone belongs in a separate analysis of decisions. |
| Contrast | Name A and B, the direction A − B and the rule defining shared support. State whether incomplete coverage permits a conditional comparison. Never switch populations after seeing the result. |
| Scope of inference | State which units could have been sampled independently, how related observations are grouped, the intended weighting, the evidence needed for an interval and the treatment of invalid samples. |

### When results arrive

1. **Reconcile the population.** Start with all planned occurrences. Show
   requested and passing counts and reasons for gaps by method and reference
   class, including unknowns. Retain abstentions, failures, unsupported inputs
   and missing requests separately. If one field fails, keep the status of
   every other field. An auxiliary field cannot substitute for the chosen one.
   An abstention can change the difficulty of the remaining cases, as
   illustrated by
   [Geifman and El-Yaniv (2017)](https://proceedings.nips.cc/paper/2017/hash/4a8423d5e91fda00bb7e46540e2b0cf1-Abstract.html).
2. **Establish correspondence.** Intersect passing occurrences before
   counting distinct observations. Require a defensible mapping from each
   included unit to one reference and one score per method. Keep unresolved
   repeats out of the contrast with reasons. Preserve unlabelled and assumed
   background records outside the measured classes.
3. **Check support.** Report A only, B only, both and neither, with IDs in
   the permitted record. Count positive and negative units on the exact
   intersection. An empty intersection, a missing class or incompatible
   score meanings leave the contrast unavailable. Show the reason and
   retain any valid coverage counts. A constant score with both classes
   present yields 0.5 and should be flagged as uninformative.
4. **Report the paired result.** For compatible rankings, show the two
   full ROC-AUC values and their signed difference on those same units.
   Keep separate-population results in clearly labelled rows. Record the
   number of units as well as the number of positive–negative pairs. Pairs
   that share an observation cannot be counted as independent replications.
5. **Preserve replay.** Link the exact inputs, reference and method versions,
   plan, exclusion reasons, unit assignments, score sources, library versions
   and uncertainty settings. Replay from saved evidence should reproduce
   membership, counts, estimates and unavailable results without model calls.

### When would an interval be defensible?

For a fixed panel, report the descriptive difference and sensitivity checks.
For a population claim, first justify how the panel represents that population.
Method-dependent missingness can restrict the claim even with a narrow interval.

For independently sampled cases scored by both methods, consider a paired
interval for the **difference** that accounts for covariance, as in
[DeLong, DeLong and Clarke-Pearson (1988)](https://pubmed.ncbi.nlm.nih.gov/3203132/).
For repeated measurements or related groups, review the dependence structure
first. [Li and Zhou (2008)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2832229/)
address correlations both across methods and within groups.

If resampling is justified, draw the independent units or whole groups
with their references and both score columns together. Specify the interval
method, confidence level, strata, replicate count, generator, seed and
failure rule in advance. Report attempted, valid and invalid counts with
reasons. With insufficient independent support or a degenerate procedure,
withhold the interval and explain why. Never infer equivalence from an
inconclusive comparison.

### What else might investigators want to know?

- **Performance on rare positives.** Report class counts and the sampling
  scheme. If precision at a given recall matters, define that question
  separately. See [Saito and Rehmsmeier (2015)](https://doi.org/10.1371/journal.pone.0118432).
- **Decisions and probabilities.** An existing decision rule can be examined
  through counts of correct and incorrect decisions by class, alongside
  missing decisions. A probability claim needs a separate calibration
  assessment. Similar discrimination can accompany different calibration,
  as shown by [Van Calster et al. (2019)](https://doi.org/10.1186/s12916-019-1466-7).
- **Many methods.** The [21-run example](benchmarking_2026_12_27.md#try-the-coverage-audit)
  has 210 pairs and no cases shared by all runs. Keep each pair's population
  visible. A common ranking cannot be deduced from wins on different panels.
  Label additional comparisons exploratory unless a family of contrasts
  and a multiplicity procedure have been specified.

## Decisions before a scientific study

The [panel review](benchmark_reference_panel_2026_12_27.md) separates
documented use, case selection and dependence among observations.
Investigators still need to define an actual panel, justify the reference
links and identify the methods, score meanings and reuse histories. A study
targeting all planned cases would need to specify how a missing decision
affects that objective. This first comparison assigns no cost to missingness.

## Reproduce the example

The [arithmetic checks](../devtools/tests/test_benchmark_statistics.py)
use the invented panel and this note. The [paired replay tests](../devtools/tests/test_benchmark_comparison.py)
also check the study and coverage integration. Both are development checks
with zero model calls.

```bash
python -m pytest --receptor=llm devtools/tests/test_benchmark_statistics.py
```

All nine checks passed locally on 2026-12-27 in the editable
`MolI_dev@3.14` profile with Python 3.14.10 and scikit-learn 1.9.1.
The working tree was based on `f2a0d160b8c7d7b42e03df7ce2535a23f46eab28`.
The CSV SHA-256 was
`e69874011aafdb2e681a08e1acb899cd1f646f31096cf9a4caa886bcc10c18cf`.
The numerical checks require scikit-learn and are skipped when it is absent.

The focused D49 checks ran serially on CPUs 0 and 1 with one numerical
thread, an 8 GiB host reserve, a sampled 512 MiB aggregate RSS stop and a
23-second wall limit per check. The example tests used less than 197 MiB
at the sampled peak. This verifies the arithmetic on the fixture only.
The full Linux suite and a scientific benchmark remain separate.

### D75 local verification

The comparison used the same checkout base, development profile and D49
limits on 2026-12-27. The first run passed 16 comparison tests and failed
one. The fixture changed two views without declaring correspondence, so
the assessment checks correctly excluded the occurrence earlier than
expected. Separate controls now cover unmapped views and mapped views
with different texts. Both leave the case out of the comparison.

```bash
python -m pytest --receptor=llm devtools/tests/test_benchmark_comparison.py devtools/tests/test_benchmark_statistics.py devtools/tests/test_benchmark_study.py devtools/tests/test_assessment_coverage.py tests/test_reporting_protocol.py
```

All 68 selected tests passed, including 21 comparison tests. Peak sampled
RSS was below 217 MiB for the supervised test process tree. Ruff checks
and formatting passed. The A/B saved assessment SHA-256 was
`dd8c9d7d45bd8e38e30778d1eb13bdb3ed197700385971d8432ec67278af0706`.
Separate processes reading local files and replaying the built-in example
with the earlier digest produced byte-identical JSON. The X/Y comparison
returned coverage and null estimates. Temporary copies were removed.
No changes to the installed package or its dependencies were needed.

### D76 local verification

On 2026-12-27 the local tree based on
`f2a0d160b8c7d7b42e03df7ce2535a23f46eab28` passed 138 focused tests
in the editable `MolI_dev@3.14` profile with Python 3.14.10 and
scikit-learn 1.9.1.

```bash
python -m pytest --receptor=llm devtools/tests/test_benchmark_all_pairs.py devtools/tests/test_benchmark_comparison.py devtools/tests/test_benchmark_statistics.py devtools/tests/test_benchmark_study.py devtools/tests/test_assessment_coverage.py devtools/tests/test_cpp_binder_coverage.py devtools/tests/test_benchmark_independence.py tests/test_benchmark_sources.py tests/test_reporting_protocol.py
```

The [comparison controls](../devtools/tests/test_benchmark_all_pairs.py)
check each A/B/C pair against its separate D75 analysis, plus changed
versions, field order, missing results, differing views, categorical
fields, prior use and an absent backend. A distinct 21-run control has
210 pairs and no cases shared by all runs. It returns 155 descriptive
contrasts, 30 pairs without a positive and 25 without a negative.
The [Sanders check](benchmark_reference_panel_2026_12_27.md#retrospective-audit-of-sanders)
uses documentary evidence only.

The comparison script changed from SHA-256
`9a1de3716551f72800b96e357bb4685fcedf4e899a6628325c63f246d93e77f4`
to `574444d58b70b7abdbbb692a61b062e5d2cf00019b2d00d9af585d5f23c9c99c`.
Under the same current readers the original and revised comparators
returned identical plans and JSON results for A/B and X/Y.
The A/B/C saved assessment SHA-256 was
`4afbfa1c14c178abb7ce3ecbd4fa3e470d79ec3eb9344c0c93c5dfdf25db6a02`.

The serial D49 checks used CPUs 0 and 1, one numerical thread, 23 seconds
wall time per check, an 8 GiB available-memory reserve and a sampled
512 MiB process-tree RSS stop. The focused suite peaked below 221 MiB.
Ruff passed. Scratch files were removed. Full Linux validation and any
scientific qualification remain separate.
