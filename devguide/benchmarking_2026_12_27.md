# Benchmarking algorithms in PeptideMT

**Investigator goal · 2026-12-27.** Researchers should be able to compare
methods on a documented population, see where each method provided usable
evidence and reproduce a result from saved records. Benchmarking should
work independently of choosing candidates for a design round. The
[CPP literature review](scientific_resources/literature/cpp_classifier_comparison_2026_12_27.md)
motivates this work. Its 18 additional classifier records and the three
accepted resources have different evidence and implementation histories.

**Start here.** Run `python -m devtools.benchmark_report --example` to
read a [unified report](benchmark_report_2026_12_27.md) or open the
[worked example](evidence/benchmark_report_example_2026_12_27.md).
For your own files, [save the complete plan](benchmark_report_2026_12_27.md#check-a-plan-and-replay-a-report)
before replaying results.

**Available now.** The [coverage tool](../devtools/assessment_coverage.py)
audits selected fields in a saved `AssessmentSet`. The [study prototype](../devtools/benchmark_study.py)
checks a versioned reference register before results and replays it with
saved results. [Try both stages](#check-the-study-before-and-after-results).
The [first fixed-panel comparison](benchmark_statistics_2026_12_27.md#run-the-fixed-panel-comparison)
combines these checks with a descriptive paired ROC-AUC under D75.
Run `python -m devtools.benchmark_comparison --example` to see why
the same coverage percentage can hide different cases. With
[`--all-pairs`](benchmark_statistics_2026_12_27.md#compare-several-methods),
the same command compares three invented methods and shows which
observations contributed to each contrast. The
[replay example](#reproduce-a-comparison-and-inspect-costs) checks the
saved comparison and reports time, memory, missing records and reuse. The
[review of independence evidence](benchmark_reference_panel_2026_12_27.md#check-the-documentation-for-an-independent-benchmark)
examines the full planned panel before results. It can
[check local source records](benchmark_reference_panel_2026_12_27.md#check-the-cited-records)
and [reproduce a saved review](benchmark_reference_panel_2026_12_27.md#reproduce-a-saved-review).
The demonstrations use invented data. A separate
[retrospective cost audit](benchmark_cost_audit_2026_12_27.md) checks
the archived execution records of three studies. A new scientific
cohort, endpoint, model execution and public comparison API remain
separate decisions.

[Design pilot](design_pilot_plan_2026_12_26.md#which-other-classifiers-belong-in-the-review) ·
[Assessment guide](../docs/content/user/common_assessments.md#inspect-assessments-before-choosing-a-policy) ·
[Workflow inventory](implemented_workflows_2026_12_05.md)

## Future predictors developed by the team

**Investigator direction · 2026-12-27.** The researchers intend to
develop predictors of their own and continue working with the strongest
available methods for each question. Several methods can remain useful.
The evidence for a particular version and population matters more than
its position in an overall ranking.

The [Sanders audit](benchmark_reference_panel_2026_12_27.md#retrospective-audit-of-sanders)
illustrates why agreement alone is weak evidence. The
[three-method example](benchmark_statistics_2026_12_27.md#compare-several-methods)
shows how a change in coverage can change which method looks stronger.
For a future method, use the same questions for external and local work.

| Question for review | Evidence to keep |
| --- | --- |
| Which version produced the results? | Provider, immutable bundle and software identities, field meanings, supported input forms and the original execution or import record. A changed version has its own history. |
| What did its developers know? | Declared use of each reference and related records, with sources and dates. If earlier benchmark results influenced a revision, record that use for the new version. Preserve unresolved history. |
| Where is the comparison informative? | Planned and observed coverage, shared cases by class, exclusions and failures, and the question each output addresses. Report a limitation when the cases or measurements differ. |
| Can another reader check it? | The fixed study and comparison plans, original records, saved results and report. Track cost and reuse separately from the measured outcomes. |

The current prototype checks declared identities and reports prior use.
It cannot certify a developer's disclosure or establish that an unseen
population is represented. In the invented example, changing the declared
local bundle from `C-v1` to `C-v2` breaks replay. The earlier report remains
evidence for the earlier version.

[D77](#reproduce-a-comparison-and-inspect-costs) links the comparison
to the available execution and software records. A new predictor, its
owner, training, data rights and scientific validation each need a
separate review. Provider acceptance remains unchanged.

## Try the coverage audit

From a checkout with the development installation, run

```bash
python -m devtools.assessment_coverage --example
python -m devtools.assessment_coverage --example --json
```

The example contains six occurrences with identical headers, no peptide
sequences and three invented runs. The matrix counts occurrences that
pass both selected field checks. The diagonal counts each run on its own.

| Run | X | Y | Z |
| --- | ---: | ---: | ---: |
| X | 4 | 3 | 3 |
| Y | 3 | 4 | 2 |
| Z | 3 | 2 | 4 |

All six occurrences have a passing result somewhere. Five were requested
by all three runs. Only **two** pass all three checks. Restricting a report
to those two would hide four occurrences and several different problems.

| Occurrence | X | Y | Z |
| --- | --- | --- | --- |
| `input-0` | Pass, zero | Pass, zero | Pass, zero |
| `input-1` | Pass | Pass | Pass |
| `input-2` | Pass | Pass | Duplicate rows |
| `input-3` | Pass | Abstained, no row | Pass |
| `input-4` | Reported failure | Pass | Missing row |
| `input-5` | Outside request | Missing row | Pass |

Z returned six rows for five known occurrences. Two rows refer to
`input-2`. Both row positions survive in JSON and neither row supplies a
passing result. X returned its rows in reverse order. The original tokens
keep each value attached to the correct occurrence.

A [second control](../devtools/tests/test_assessment_coverage.py) uses 21
invented runs over six occurrences. Each run omits one occurrence. All
210 pairs share four or five passing occurrences, while the intersection
across all runs is empty. These are software tests. No classifier in the
catalogue contributed observations to either example.

## Inspect a saved file

Specify one exact output key per run. For a file with the example identifiers,
the invocation is

```bash
python -m devtools.assessment_coverage assessment.json --field X value --field Y value --json
```

The same audit is available in the checkout from Python.

```python
from pathlib import Path

from devtools.assessment_coverage import assessment_coverage

report = assessment_coverage(
    Path("assessment.json").read_bytes(),
    fields=[("X", "value"), ("Y", "value")],
)
print(report["passed_all"], report["records"]["input-2"])
```

Use [`review_assessments`](../docs/content/user/common_assessments.md#inspect-assessments-before-choosing-a-policy)
to inspect the meanings, views and provenance first. If the runs live in
separate files, [`compose_assessments`](../src/peptidemt/assessments.py)
already checks that the full ordered inputs agree, including context and
chemistry. It preserves the selected run identities. Repeated headers,
matching sequences and tokens from unrelated snapshots are unsafe join
keys. The audit accepts a single saved snapshot.

### Reading the report

- **File and columns.** `source_sha256` identifies the exact bytes supplied.
  Whitespace changes that hash. The canonical assessment digest used in
  design rounds has a separate purpose. The report includes the snapshot
  ID, run IDs, declared provider and bundle, evidence kind, profile ID and
  version, output key and kind. The column order follows the caller.
- **Population.** `occurrences` includes all original entries. `requested`
  counts occurrences in a run's declared scope. `provider_rows` includes
  every returned row, even unmatched rows. `returned` counts known
  occurrences with rows once each, including unrequested or invalid results.
  `unmatched_row_indices` records positions outside the input pool.
- **Field checks.** `passed` requires a single result for the chosen field
  satisfying `AssessmentValue.passes_checks`. A valid zero counts. An absent
  field, an unavailable value and a failed check retain different reasons.
  `records` links every token and run to row indices, request scope, status,
  issue categories and the check outcome. The request flag refers to the
  run. Individual fields may still be conditional or unrequested.
- **Reasons.** Each issue category counts once per occurrence. Several can
  coexist, so their counts need not sum to the number of gaps. A field status
  such as an abstention can accompany an absent row. `operation_failed`
  remains visible even for an empty pool. Read the source for full reasons.
- **Overlap.** `pairs` reports shared requests and shared passing fields.
  `requested_all`, `passed_any` and `passed_all` use the entire declared
  pool. The empty pool and a zero intersection give zero counts.
  Different pairs can represent different populations.
- **Views.** `declared_sequences` lists the occurrences passing every field.
  It reports `different` when two nonempty declared texts differ,
  `same_text` when all are present and equal, and `incomplete` otherwise.
  This flag leaves the counts unchanged. Equal text cannot establish
  chemical identity, experimental correspondence or independence.

The tool requires at least two distinct runs. It refuses duplicate run
selections, missing runs or keys, missing profiles and unsupported profile
versions. It reads the data locally and calls no provider. It omits raw
values, sequences, headers, free-text failure details and proposal context
from the report. IDs can still be sensitive. Keep the input and report in
their permitted custody. This development version uses in-memory receiving
and a full pair matrix. Large-file performance remains unmeasured.

## Check the study before and after results

The [invented study file](evidence/benchmark_study_example_2026_12_27.json)
asks how many distinct observations underlie the results shared by X and Y.
The population is the same six occurrences used above. Z has no role in
this particular comparison.

First, check the register against the planned inputs and empty runs. This
mode rejects any result row, failure or declared field status.

```bash
python -m devtools.benchmark_study --example
```

Then replay with the saved fixture results. The expected digest below
comes from the first command. Supplying it catches a changed question,
reference link, label or prior-use declaration before reading the results.

```bash
python -m devtools.benchmark_study --example --with-results --expected-study-sha256 1f19b4328db34a0d2b470ff5f6f789d456b029dcc082db04ed327f860c31fc86
```

Append `--json` to either command for the IDs, file digests, reference
groups, occurrence tokens and recorded histories. Without an earlier
digest, the report states that the study file remains unchecked against
any prior copy. Matching a digest cannot establish when a study was written.

| Quantity | Planned population | Passing both X and Y |
| --- | ---: | ---: |
| Occurrences | 6 | 3 |
| Occurrences without a source link | 1 | 0 |
| Distinct reference IDs | 4 | 2 |
| References with a measurement | 2 | 1 |
| Measurements with prior training or tuning use | 1 | 1 |
| Measurements with at least one unknown history | 2 | 1 |

The last two rows overlap. A measurement may have been used to develop
one method while its use by another remains unknown. Add `--history` to
either command to see the [joint counts by measured class](benchmark_reference_panel_2026_12_27.md#inspect-use-before-results).
The
[three shared occurrences](#a-reference-audit-can-change-the-denominator-again)
show how repeats and missing labels affect the interpretation.

### What the study records

This is a development format, `peptidemt.dev.benchmark_study@1`. It
describes a single source release, endpoint and context. Each reference
represents one declared observation or one explicitly unmeasured example.
The study file is separate from both the planned and completed assessments.

| Field | Obligation |
| --- | --- |
| `study_id`, `question`, `endpoint`, `context` | Describe the comparison and what was observed. These are author declarations. |
| `unit`, `missing_policy` | This example supports `source_observation` and `retain_and_report`. It leaves missing outcomes visible. |
| `snapshot_id`, `fields`, `declarations_sha256` | Bind the planned assessment and ordered run/output pairs, one field per run. |
| `source` | Provide an explicit source ID and release version. The study command checks the [reference format](../src/peptidemt/evidence.py). The separate [independence review](benchmark_reference_panel_2026_12_27.md#check-the-cited-records) can check the records in a specified local snapshot. |
| `references` | Group the occurrence-to-locator links under the original observation ID, with a basis for grouping. A source locator cannot belong to two groups here. |
| `outcome` | Distinguish measured positive, measured negative, unlabelled and assumed background. Only the first two contribute to the measured count. |
| `prior_use` | Supply a role and a basis for every selected run at each reference. Roles are training, tuning, evaluation, no known use or unknown. A lack of known reuse cannot prove independence. |
| `unlinked` | Give a reason for each occurrence without a source record. Every occurrence belongs to exactly one reference or this list. |

The audit intersects passing **occurrences first** and then counts each
reference touched by those occurrences once. This prevents separate rows
that cite a common observation from manufacturing a paired result. It
does not choose between disagreements on repeated rows. Distinct IDs may
still refer to related specimens or repeated experiments.

### Replaying two local files

For development fixtures use `--study STUDY.json --assessment PLANNED.json`
in place of `--example`. To replay, supply the completed assessment and
`--with-results` with the earlier study digest. Keep the files private
when they contain internal identifiers, outcomes or history.

The [coverage module](../devtools/assessment_coverage.py) exposes
`declarations_sha256(planned, fields=fields)` for an input-only
`AssessmentSet`. The digest uses the existing assessment serialization
of ordered inputs, snapshot ID, selected profiles, output keys, views,
request scopes, run IDs and explicit provenance fields. The representation
retains mapping order. It excludes returned rows, failures, and snapshot,
run and provenance detail maps. Those can contain execution records.
An unchanged declaration digest alone cannot verify method configuration
or software identity held in excluded metadata.

Keep three identities separate. The study file binds the question and
reference register. The declaration digest checks that the planned inputs
and selected fields survived replay. The exact assessment file digest
identifies the submitted bytes, which change when results arrive.
The prototype checks these declarations mechanically. It cannot certify
specimen correspondence, source completeness or the correctness of labels.

## Reproduce a comparison and inspect costs

**D77 · 2026-12-27.** The [comparison command](../devtools/benchmark_comparison.py)
can verify its full JSON report. The [coverage audit](../devtools/assessment_coverage.py)
can do the same on its own. Both read saved data and use the same
[accounting code](../devtools/benchmark_costs.py). The example below
uses the [three-method plan](benchmark_statistics_2026_12_27.md#plan-all-pairs-before-replay)
and adds invented timing and memory records to the saved results. Use a
fresh path for `costs.json`.

```bash
python -m devtools.benchmark_comparison --example costs --json > costs.json
python -m devtools.benchmark_comparison --example costs --verify-report costs.json
```

| Run | Recorded wall time | Maximum sampled RSS | Evidence |
| --- | ---: | ---: | --- |
| A | 1.25 s | 32 MiB | One operation, including the supervisor in the memory sample |
| B | 2.50 s | Missing | One operation with a time only |
| C | Missing | Missing | One current record without supervision and eight links to earlier results |

**The sum is partial at 3.75 seconds.** There are two recorded times,
one missing time and two missing memory measurements. The eight earlier
times stay with the original records. The three pairs share the same
execution history. Counting costs inside each pair would count A and B
twice each. The observed numbers in this table are invented for the
exercise and give no estimate of any method's speed.

### Check a saved report

Keep the original study, assessment, comparison plan digest and JSON
report under the same access controls. For a saved all-pairs comparison
with costs, set `PLAN` to the digest recorded before results and use

```bash
python -m devtools.benchmark_comparison --all-pairs --study study.json \
  --assessment assessment.json --expected-plan-sha256 "$PLAN" \
  --costs --verify-report comparison.json --json
```

Omit `--all-pairs` for the two-field mode. Use `--costs` on results only.
It leaves the comparison plan, eligibility checks and statistics intact.
The `costs` example enables the option automatically on replay. Try
`--example abc --costs` for the original results without supervision.
For coverage alone add `--costs` to the [saved file command](#inspect-a-saved-file)
and use its own JSON as the argument to `--verify-report`. In Python,
`compare_panel` and `assessment_coverage` take `include_costs=True` and
the previous report as `expected_report_bytes`.

The [shared verifier](../devtools/benchmark_replay.py) recomputes the
report and checks values, types, fields and list order. Object key order
and formatting can change in the report. The source file hashes still
bind the original bytes. A change in the result file, reported software
versions, statistics backend or cost totals can break verification even
when the displayed statistic is unchanged. A mismatch exits with code 2
before printing a replacement report. The original plan digest alone
cannot detect edits to the results.

### What each cost covers

Read `coverage.costs` in a comparison or `costs` in a coverage report.
The schema `peptidemt.dev.execution_costs@1` provides per-run links and
subtotals in `runs`, distinct current records in `operations` and shared
counts in `totals`.

- **Execution.** A direct run contributes once, including operations
  with failures or excluded rows. A missing supervision record counts
  as `unreported`. A recorded refusal before launch counts as
  `not_started` and needs no worker measurement. A failure can still
  have a measured cost. Field-level gaps stay in the coverage report.
- **Reuse.** For [saved assessment links](../src/peptidemt/round_assessment.py)
  the report counts successful links, distinct earlier result files and
  rejected links separately. In mixed batches a current file SHA-256
  contributes once to the overall totals even if several runs cite it.
  Do not add the subtotals across those runs. Conflicting records for
  the same operation and unknown destinations stop the audit. Direct
  runs without a shared file identity remain separate even when their
  timings match. This reader covers functional assessment records only.
- **Time and memory.** The sum covers recorded operation wall times in
  seconds. Overlap, startup boundaries and skipped work limit what it
  says about total elapsed time. Missing measurements have their own
  counts. With no times the sum is `null`. A measured zero stays zero.
  Report the maximum sampled RSS in bytes for each [supervisor scope](../src/peptidemt/_hydramp_process.py)
  separately. The default covers a worker and its descendants. Another
  scope includes the supervisor. Sampling can miss a peak.
- **Identity.** The coverage report keeps the exact assessment SHA-256,
  provider, bundle, profile and field. For each available record, use
  the digests of the saved request, execution settings, software versions
  and supervision to locate changes. These use the [tagged encoding](../src/peptidemt/_data.py)
  with sorted keys and compact JSON. Empty or absent declarations have
  no digest. The cost section omits private paths, version strings and
  raw logs. The digests identify declarations in the saved file. They
  cannot authenticate the runtime or verify an external file that was
  never opened.

To compare actual resource use, first establish which work and hardware
each measurement covers. A cached result or a missing measurement gives
no evidence that one method is cheaper. No live timing campaign or
method ranking is part of this example.

### Historical cost check

[D78](benchmark_cost_audit_2026_12_27.md) reconciles eight operations
in four historical receipts with the original study notes. The time sum
is 21.46 s and the largest sampled RSS is 231.8 MiB. The
[recorded totals](benchmark_cost_audit_2026_12_27.md#reading-the-totals)
explain why adding rounded subtotals can change the last digit. The
[portable report](evidence/benchmark_cost_audit_2026_12_27.json) keeps
the BaggingCPP follow-up separate. The
[combined report](benchmark_report_2026_12_27.md#what-the-report-preserves)
can include these historical records in an appendix. They never fill
missing costs in the current study.

## Proposed route to a scientific benchmark

The coverage audit implements stage 1. The invented study exercises the
record keeping in stages 2 and 3. D75 implements the first descriptive
comparison in stage 4 using saved fixtures. D76 applies the same rule to
each planned pair and checks the existing Sanders records separately.
D77 exercises [stage 5 on invented records](#reproduce-a-comparison-and-inspect-costs).
D78 verifies the [archived costs](#historical-cost-check).
D79 checks the full plan and presents all stages together.
Controlled comparisons of resource use remain open.
A scientific comparison still requires review of what was observed,
which methods saw related data and what conclusion the comparison can
support.

| Stage | Deliverable | Review condition |
| --- | --- | --- |
| 1. Coverage | The saved-file audit above, including all gaps. | Reordering provider rows or repeating headers preserves occurrence correspondence. Empty intersections and failed methods stay visible. |
| 2. Study definition | A versioned study record specifying the question, unit of analysis, population, source release, observation context, field meanings and missing-data policy. | The study can be described before viewing results. Duplicate records, related specimens and repeats have explicit roles. |
| 3. Reference audit | Link each occurrence to a source or explain the gap. Check negative labels and [review prior use, selection and grouping](benchmark_reference_panel_2026_12_27.md#evidence-and-interpretation). | The reviewers can distinguish a measured negative, an assumed background and a missing observation. Unknown exposure cannot be described as independent. |
| 4. Paired comparison | The [first comparison](benchmark_statistics_2026_12_27.md#reading-the-report) reports full coverage and the ROC-AUC difference on shared labelled observations. | Verify the denominator, exclusions and score directions. Missing classes leave the estimates unavailable. Population inference requires a separate design. |
| 5. Reproducibility and cost | A report linked to exact inputs, method versions, settings, evaluation decisions, source files and execution receipts. Keep runtime, resource use, failures and reuse separate from scientific outcomes. | A fresh reader can reproduce the counts and trace discrepancies without executing models. Cached evidence and repeated occurrences create no new calls. |

### A reference audit can change the denominator again

Suppose the question is how X and Y perform on independently observed
cases. The example has three occurrences that pass both field checks.
These are the corresponding records in the
[invented register](evidence/benchmark_study_example_2026_12_27.json).

| Occurrence | Reference | Observation | Prior use |
| --- | --- | --- | --- |
| `input-0` | R1 | Positive | X used R1 for development. |
| `input-1` | R1 | A second record of the same observation | Same prior use as above. |
| `input-2` | R2 | No label recorded | Unknown for Y. |

Three paired outputs correspond to two reference IDs and only one observed
outcome. That outcome was already used by X. **Zero independently labelled
references are established for this comparison.** The coverage table remains
useful. Computing comparative accuracy on these rows would answer a different
question. Adding further algorithms cannot recover a missing reference label.

The [existing reference audit](cpp_reference_coverage_2026_12_27.md#what-do-the-predictor-reference-files-share)
shows why this matters across methods. The
[specimen review](cpp_binder_coverage_2026_12_26.md) explains why observations
on different forms cannot be combined on sequence alone.

A CPP label, an uptake observation, a measurement of cytosolic exposure and
a binding measurement address different questions. A study may find adequate
support for one and insufficient evidence for another. The
[selection comparison](design_pilot_plan_2026_12_26.md#what-would-answer-the-question)
asks a separate question about the effect of a decision. No model ranking,
voting rule or design policy follows from this audit.

## Local verification

The 2026-12-27 working tree based on `f2a0d160b8c7d7b42e03df7ce2535a23f46eab28`
passed 15 [coverage tests](../devtools/tests/test_assessment_coverage.py)
and 42 existing receiving, composition and reporting controls in the editable
`MolI_dev@3.14` profile with Python 3.14.10. The first coverage run had one
incorrect test expectation. It accounted for Z's duplicate but omitted its
missing row. The corrected check requires both findings. The command-line
example reproduced the matrix above and the Python recipe matched the
two-run JSON report on an unchanged copy of the example input. The input
SHA-256 was `6d74283a8737312dbe03fa9f27ee0c6666e4446a7cec0333c825abedccc4fe31`.

The study extension passed 22 [register and replay tests](../devtools/tests/test_benchmark_study.py),
the 15 coverage tests and the reporting check. The empty plan and completed
X/Y example share the declaration digest
`40965ec5931373751337c8d40c3233eb5bd7bbc6c5684a45b31408997031bfc2`.
Changing a selected profile, input context, request scope, view or bundle
was rejected. A test with disjoint occurrences referring to R1 produced
zero paired observations. All five shell examples and the Python example
were checked. The first documentation check attempted to parse the new
text summaries as JSON. Restricting that check to the two JSON outputs
and checking the text separately verified the documented results.

Focused checks under D49 ran serially on CPUs 0 and 1 with one numerical
thread, an 8 GiB available-memory reserve, a sampled 512 MiB process-tree
RSS stop and a 23-second wall limit per supervised check. Temporary test
paths were removed. Ruff, the guide index and relative links passed.
These checks cover the development example. The full Linux suite and any
scientific benchmark remain separate.

### D77 local verification

On 2026-12-27 the editable checkout at
`f2a0d160b8c7d7b42e03df7ce2535a23f46eab28` plus local changes passed
163 focused tests including 30 [cost and replay checks](../devtools/tests/test_benchmark_costs.py).
The Linux profile was `MolI_dev@3.14` with Python 3.14.10 and
scikit-learn 1.9.1.

```bash
python -m pytest --receptor=llm devtools/tests/test_benchmark_costs.py devtools/tests/test_benchmark_all_pairs.py devtools/tests/test_benchmark_comparison.py devtools/tests/test_benchmark_statistics.py devtools/tests/test_benchmark_study.py devtools/tests/test_assessment_coverage.py devtools/tests/test_benchmark_independence.py tests/test_benchmark_sources.py tests/test_reporting_protocol.py
```

Two fresh Python processes with hash seeds 41 and 72 produced the same
29,964 bytes of JSON, including the final newline. The first used
`--example costs` and the second used saved files and `--verify-report`.
A third process rejected a one-second increase in the saved total with
exit code 2 and empty standard output. The original A/B/C example
retained its plan and all three pair results. All three original times
and memory measurements remained unavailable.

| Item | SHA-256 |
| --- | --- |
| Comparison plan, also used by D76 | `5b22594ee859d1fafcfefebf63527f68ad33de8f23775e1eab72445bbe642139` |
| Study bytes | `b1cae84378c626802c5e05c5dd7847900f5b3037336264abb402a44543ff8228` |
| Assessment with invented receipts | `b82f68f44960a00b8bc33dc195af79ca676a4b3e53e7b8d0b958de14518c3f18` |
| Report bytes in this environment | `9757cafc9bd7c3aebbcdd114d35e8cbdcc3131ab1838f2fb135f09e906b0ae46` |

Source SHA-256 values relative to `devtools/` for this check follow.

```text
ff8a7eb1db6ebd016ad559e37652df2879432992b1139bbfd26447a43c8c2deb  assessment_coverage.py
703c002f87e9c595058e3ae7c1bfa5313f658f5dff819824d0b62e22fee20424  benchmark_comparison.py
4c5dd61ae9b96d2d03cc11f6f8055a956a5cf2d3ad39fe58bb479305cf996ae9  benchmark_costs.py
cd1934eeefa6c763fa8bc04def8d11ff6bebe63feb95e8ca71c7f3c50a995a91  benchmark_examples.py
9e362bfd0a50104f030aba5534d00b9e355c2427a7342eb6050f89c4f28e6760  benchmark_independence.py
5bbf3824b2788d91e4451eb07a679cd71aa622ecbcb718002d755acf5e3a6650  benchmark_replay.py
b99496b096f7de3a6b9e58a7b241ad2db2dbac5bd90d88e64933638519c6059b  benchmark_study.py
bd95ed44f4cfce94226d9f9e03d01d8be5d04805f88a2173c946280c3df31a0e  tests/test_benchmark_costs.py
```

Under D49 the checks ran serially on CPUs 0 and 1 with one numerical
thread, a 20-second CPU limit per process, an 8 GiB address-space limit,
an 8 GiB available-memory reserve, an 8 MiB output guard and a sampled
512 MiB aggregate RSS stop. The first regression run printed 163 passes
before its 23-second wall limit stopped the process. The same command
with a 40-second wall limit exited cleanly after 23.61 seconds with a
sampled peak of 229,740,544 bytes including the supervisor. The remaining
checks kept the original wall limit. Ruff passed across the checkout.
Temporary files were removed. These checks used invented data only.
The complete Linux suite and measurement of actual methods remain separate.
