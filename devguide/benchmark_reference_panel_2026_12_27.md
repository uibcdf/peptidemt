# What would make a reference panel independent?

**Proposal for review · 2026-12-27.** Keep the existing pilots as
retrospective evidence. The reviewed records do not yet establish a common
independent test panel. [D75](benchmark_statistics_2026_12_27.md) supports
a descriptive paired comparison. The [history report](#inspect-use-before-results)
counts declared prior uses. The [independence review](#check-the-documentation-for-an-independent-benchmark)
checks for missing and conflicting evidence before results. It can
[look up the cited records](#check-the-cited-records) and
[reproduce an earlier review](#reproduce-a-saved-review).

## Which panel should we start with?

Start with a **retrospective review** of the
[six Sanders observations](cpp_sanders_assay_panel_2026_11_26.md#proposed-panel-and-common-assay).
They have a common reported readout,
five positive observations and one negative. All five positive–negative
comparisons share that one negative. The authors selected the specimens
using a classifier. The experimental forms differ from the saved sequence
views and the [pilot results](cpp_sanders_pilot_2026_11_26.md) are already
known. The six observations illustrate why two measured classes can support
a description while an independent validation claim remains unresolved.
The [retrospective audit](#retrospective-audit-of-sanders) reconciles
the archived counts. It adds no new comparison on these observations.

For an independent study, the proposed panel would come from a documented
source with one prespecified binary outcome and context. Preserve every
record in the original sampling frame, including unresolved or missing
outcomes. Identify the same measured subject for both methods. Record why
it entered the panel and what was known at that time. For each source
reviewed here, at least one of these conditions or the separation from
method development remains unresolved.

| Other evidence already reviewed | What prevents an independent interpretation here? |
| --- | --- |
| [Four pilots, 22 queries](cpp_reference_coverage_2026_12_27.md#what-about-the-22-pilot-queries) | They include known examples, model-selected cases and cases chosen after inspecting measurements. Their observed endpoints also differ. |
| [Historical negative labels](cpp_dataset_resources_2026_11_15.md#experimental-negative-leads-and-their-actual-limitations) | Four releases contain 93 rows and 43 distinct strings. Some strings occur in both classes. The [34 entries in Sanders Table 8](cpp_sanders_assay_panel_2026_11_26.md#source-overlap-and-conflicting-labels) all recur in the May reference training file. Table 8 and the six Table 10 observations have different origins. |
| [Published training and evaluation collections](cpp_reference_coverage_2026_12_27.md#what-do-the-predictor-reference-files-share) | Of 425 distinct strings on both sides, 298 overlap only across different methods. A separate check for each method misses these overlaps. File membership leaves the exact training history unresolved. |
| [Supplementary series](cpp_mdm2_supplement_2026_12_27.md#coverage-by-peptide-id) | The 206 paired IDs relate to two measurements. They supply neither a common binary classification outcome nor verified correspondence to the inputs of the classifiers. |

## Retrospective audit of Sanders

**D76 · 2026-12-27.** The question here is whether the study register
and archived report describe the same cases. The six records agree.
They show **one shared disagreement** with the reported observation,
even though the two methods agree on all five recorded contrasts.

| Check | Evidence | Consequence |
| --- | --- | --- |
| Original panel | The [assay record](cpp_sanders_assay_panel_2026_11_26.md#proposed-panel-and-common-assay) links six numbered specimens to [Sanders et al., Table 10 and Figure 1](https://doi.org/10.1371/journal.pcbi.1002101). The [coverage table](evidence/cpp_binder_coverage_2026_12_26.csv) has the same six IDs and outcomes. | Five observations were positive and one was reported negative in this context. Table 8 and the assay controls supply no extra cases here. |
| What each method saw | Each specimen maps to one scored sequence view. [LightCPPgen and PerseuCPP](cpp_sanders_pilot_2026_11_26.md#score-interpretation) each have six archived CPP results. | Twelve results describe six views. The measured specimens carry modifications absent from those views. |
| Dependency | Both methods placed the same four positives above the negative and the same fifth positive below it. The archive reports zero ties or missing scores. | All five contrasts depend on one negative. The common error rules out treating agreement as confirmation. Equal counts here cannot establish equivalent performance. |
| Selection and prior use | The original investigators selected the panel using a classifier. The [exposure review](cpp_sanders_assay_panel_2026_11_26.md#source-overlap-and-conflicting-labels) distinguishes file matches from the development history of each fitted version. | Exact prior use remains unresolved. The panel was selected and results were already known. Keep the review retrospective. |
| Accounting | The [pilot ledger](cpp_sanders_pilot_2026_11_26.md#execution-and-receiving) lists three artifact loads, twelve CPP rows and two conditional outputs. | Conditional outputs answer a separate question. This audit adds zero calls and zero observations. |

The [documentary check](../devtools/tests/test_cpp_binder_coverage.py)
reconciles the register, both method columns and the recorded totals.
It reads the tracked assay and pilot notes at
`f2a0d160b8c7d7b42e03df7ce2535a23f46eab28` and the working-tree coverage
CSV with SHA-256
`9afea45cb5cf5ee1cb2c286c29ac99c49a875b812c170bdf8b00582c3714e9a2`.
No private scores were opened or reconstructed. A retrospective summary
cannot stand in for a dated plan fixed before results. The
[several-method example](benchmark_statistics_2026_12_27.md#compare-several-methods)
uses only invented data.

## What the 108 unmatched strings tell us

The [six-study audit](cpp_reference_coverage_2026_12_27.md#what-changes-when-we-include-six-archived-studies)
counted 521 distinct literal strings. Of these, 400 occurred in published
training files and another 13 occurred only in evaluation files. The
remaining 108 had no exact match across those ten files. Two other
observations in the audit overlap.

| Within those 108 strings | In GenSet v2 | Absent from GenSet v2 | Total |
| --- | ---: | ---: | ---: |
| Nearby match recorded in the ten files | 43 | 17 | 60 |
| No nearby match recorded in that check | 15 | **33** | 48 |
| Total | 58 | 50 | 108 |

The number with neither flag is `108 − (60 + 58 − 43) = 33`. These are
**distinct strings**, counted across six studies. The table reconciles
existing totals. It cannot tell us how many eligible measurements,
measured negatives or independent subjects we have. The earlier review
used a separate extended
similarity check. GenSet v2 is a different release from the May resource.
Neither flag establishes use by an exact fitted model. No new similarity
rule, candidate list or exclusion criterion follows from this arithmetic.

## Evidence needed for the claim

The review should distinguish three questions. An answer to one leaves
the other two open.

| Question | Evidence to retain | Limitation to report |
| --- | --- | --- |
| Was the test separate from development? | Exact method and artifact identities, dates, data releases, known use for training, tuning, calibration or selection, related records and any earlier inspection of outcomes. Review each method and their union. | A known development use contradicts a held-out claim for that method and observation. A prior evaluation needs a record of whether it influenced later choices. Unknown histories remain unresolved. |
| Were the cases chosen independently of the comparison? | Source population, entry rules, selection dates, exclusions, missing observations, who saw outcomes and whether a participating method affected inclusion. | A preselected challenge can describe its own cases. Generalizing to the original population needs a separate justification. |
| What observations are independent of one another? | Original source locators, repeated publications, shared controls, links among subjects, replicates and groups. Distinguish technical duplicates from distinct measurements on related subjects. | Each measured reference ID counts one declared observation. The number of independent units can be smaller. More comparisons against a shared control cannot increase the number of controls. |

This separation reflects the [selection bias studied by Cawley and Talbot (2010)](https://www.jmlr.org/papers/v11/cawley10a.html),
the [effect of sampling on dataset replication studied by Engstrom et al. (2020)](https://proceedings.mlr.press/v119/engstrom20a.html)
and the [within-group dependence considered by Li and Zhou (2008)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2832229/).
These sources motivate the review questions. They supply no admission
threshold for PeptideMT.

**Two forms of evidence could support a future review.** A dated record
that both methods and the comparison rules were fixed before the reference
outcomes became available can establish timing. A retrospective audit can
instead trace the exact data used throughout development and later selection.
In either case, address prior measurements on related subjects, restrictions
on the source population and the choice of independent unit. A release date,
a digest or an author's use of the word *independent* cannot settle these
questions alone.

## Inspect use before results

The [study tool](../devtools/benchmark_study.py) now has an optional
`--history` report. Run it first on the empty X/Y plan and then on the
saved fixture. Use the **study digest** from the first step. The D75
comparison plan has a separate digest.

```bash
python -m devtools.benchmark_study --example --history
python -m devtools.benchmark_study --example --history --with-results --expected-study-sha256 1f19b4328db34a0d2b470ff5f6f789d456b029dcc082db04ed327f860c31fc86
```

| Joint declaration | Planned positives | Planned negatives | Shared positives | Shared negatives |
| --- | ---: | ---: | ---: | ---: |
| X training, Y unknown | 1 | 0 | 1 | 0 |
| X unknown, Y evaluation | 0 | 1 | 0 | 0 |

The shared positive has two occurrences but counts once. The negative has
no paired output. A reference without a label, an assumed background and
an unlinked occurrence stay in the original audit. None enters these counts.
The [D75 comparison](benchmark_statistics_2026_12_27.md#reading-the-report)
additionally requires a single link, so the repeated positive cannot
contribute to that statistic.

Use `--json` or pass `include_history=True` to `audit_study` for the
following tables in `population.history` and, during replay, `shared.history`.

- `per_run` gives measured positive and negative counts by declared role
  for each run.
- `joint` gives counts for each observed combination of roles, in study
  field order. Each measured reference contributes to exactly one row
  within that population. Zero measurements give an empty list.

These counts describe declarations. `no_known_use` records what the cited
search found. `unknown` records unresolved history. Neither is a verified
holdout. The current register accepts one role per run and reference.
Multiple uses, related groups, evidence completeness and timing need
separate review of the source records. A history report leaves all labels,
D75 membership rules and digests unchanged. Treat the report as private
when the study contains sensitive identifiers.

### Why compare histories jointly?

In an [invented control](../devtools/tests/test_benchmark_study.py),
A and B each used two of four positives and two of four negatives for
training. All remaining entries for each method say `no_known_use`.

| Training histories | Training for both | Training for A only | Training for B only | No known use by either |
| --- | ---: | ---: | ---: | ---: |
| Same four observations | 4 | 0 | 0 | 4 |
| Disjoint observations | 0 | 4 | 4 | 0 |

The per-method totals are identical. Only the joint counts reveal that,
in the second case, every observation was used to develop at least one
method. In the first case the four remaining histories still require
review.

## Check the documentation for an independent benchmark

**Development prototype · 2026-12-27.** Choose the route from the claim
you want to examine.

| Intended claim | Entry point | What the current tool returns |
| --- | --- | --- |
| Describe two rankings on a fixed panel | [D75 paired comparison](benchmark_statistics_2026_12_27.md#run-the-fixed-panel-comparison) | Coverage and a descriptive difference when both measured classes have shared scores. |
| Review whether the planned panel was kept separate from development | [Independence review](../devtools/benchmark_independence.py) | Conflicts and gaps in the documentation before results. Scientific acceptance and an independent performance estimate remain open. |

The review takes the full planned register. Dropping a difficult case
after inspecting scores would change the question. The review therefore
uses the [study checks](benchmarking_2026_12_27.md#check-the-study-before-and-after-results)
in planning mode and rejects completed assessments, failures and field
statuses. It never computes ROC-AUC, filters observations or changes D75.

### Three examples

```bash
python -m devtools.benchmark_independence --example ab
python -m devtools.benchmark_independence --example xy
python -m devtools.benchmark_independence --example ab --evidence devguide/evidence/benchmark_independence_example_2026_12_27.json
```

| Input | Status | What to investigate |
| --- | --- | --- |
| A/B alone | `incomplete` | All nine references say `no_known_use` for each method. The register lacks separate evidence about how cases entered the panel, grouping and method development. |
| X/Y alone | `conflict` | X declares training on R1 and tuning on R4. R1 has two links and counts once. R4 is an assumed background. All nine gaps remain visible alongside the two conflicts. |
| A/B with [invented documentation](evidence/benchmark_independence_example_2026_12_27.json) | `ready_for_review` | The declarations are complete for this exercise. Eight measured references belong to seven declared groups. P1 and P2 share a group. Review the records and the justification for those groups. |

X/Y illustrates a difference from `--history`. That table counts measured
references by class. Here the claim concerns **every registered reference**,
including unlabelled records and assumed background. Unlinked occurrences
leave a gap. This scope prevents missing labels from hiding prior use.

### Evidence and interpretation

For local fixtures, replace `--example ab` with
`--study STUDY.json --assessment PLANNED.json`. Supply
`--expected-study-sha256` to verify an earlier study digest. Append
`--json` for counts, findings and file identities. The Python entry point
is `review_independence(study_bytes, planned_bytes, evidence_bytes=...)`.

A separate `peptidemt.dev.independence_evidence@1` file binds the exact
`study_sha256` and `planned_file_sha256` printed by the review. The latter
covers the full planned file, including details outside the declaration
digest. The report records `evidence_sha256` so a reader can distinguish
revisions. A changed study or plan requires a matching evidence record.
File identities alone cannot tell when a decision was made.

| Field | Question the evidence should address |
| --- | --- |
| `selection` | Were entry rules fixed without using the results of the comparison or the observed outcomes to select cases? |
| `units` | Are the units, repeated records and relationships documented? |
| `groups` | Which measured reference IDs belong to the same declared group? Supply one group ID per measured reference. The group count describes the mapping. It does not estimate an effective sample size. |
| `development` | For each run, does the record support separation of the entire panel from fitting, tuning, calibration and method selection, including related records? |
| `evaluation` | For each run declaring prior evaluation, does the record explain why those earlier results did not influence the present method or study? |

Each finding has a `source_id`, `version`, `locator` and `finding` value of
`supports`, `contradicts` or `unresolved`. A versioned
[record reference](../src/peptidemt/evidence.py) checks the form of the
citation. By default the review reads only the supplied declarations.
An optional [local check](#check-the-cited-records) verifies record presence.
The example locators and findings are fictional. The A/B CSV was built
to illustrate arithmetic and cannot establish a prospective study.

- Declared training, tuning or a contradicting finding produces
  `conflict`. A supporting statement cannot erase a conflicting use.
- Unknown history, a missing or unresolved finding, an unlinked occurrence,
  missing group assignments or no measured references leave gaps. Without
  a conflict these produce `incomplete`.
- With neither conflicts nor gaps the status is `ready_for_review`.
  A human still needs to verify the cited records, case selection, grouping,
  timing and applicability. A single measured class can have complete
  documentation while the paired statistic remains unavailable.

These are proposed checks for the development example. All three statuses
are valid reports. Scripts should inspect `status`, `conflicts` and `gaps`.
Malformed evidence, a citation for the wrong run, an invalid group key or
a mismatched digest stops the command with an error. The report omits
individual reference IDs, group names and evidence locators. Keep the
study, planned file, report and evidence together under their original
access restrictions.

### Check the cited records

To check what a particular copy of the evidence contains, supply its
SQLite path and **logical snapshot ID** together. Take the ID from the
evidence receipt. The study's `snapshot_id` identifies the planned
assessment. Use the SQLite file checksum separately to verify file bytes.

```bash
python -m devtools.benchmark_independence \
  --study STUDY.json --assessment PLANNED.json --evidence EVIDENCE.json \
  --snapshot RECORDS.sqlite --expected-snapshot-id "$EVIDENCE_SNAPSHOT_ID" --json
```

The [read-only evidence reader](../docs/content/user/peptide_evidence.md#retrieve-a-native-source-record)
verifies the snapshot and looks up each exact source, version and native
locator. The review checks **every occurrence link** in the study and
**every supplied finding**, including unresolved and contradictory ones.
The reader can also retrieve records without sequence keys. It requires
the exact locator and version. An invalid or mismatched snapshot stops
the command.

The optional `source_check` in the JSON records the verified ID,
`citations`, `distinct_lookups`, `by_status` and `by_search_scope`.
Repeated citations count at each use and share one lookup. Scope counts
cover only citations for which the reader could search a source.
The absence of `source_check` means the review checked declarations alone.

| Citation status | What it tells the reviewer |
| --- | --- |
| `found` | The exact record is present without a recorded conflict or issue. The reviewer still needs to read it and assess the claim. |
| `record_flagged` | The reader found a conflict or issue on the record. Inspect it under the original access restrictions. |
| `locator_absent` | The record is absent within the reported `search_scope`. A gap in `selected_rows` leaves the rest of the source unexamined. `full_source` refers to the declared version. |
| `source_absent`, `version_absent` | The snapshot lacks the source or requested release. |
| `reference_only`, `unavailable` | The source is listed but its records cannot be searched in this snapshot. |

Every status except `found` adds a documentation gap by section and, where
applicable, run. The report retains the original findings, conflicts and
full panel. The [invented A/B test](../tests/test_benchmark_sources.py)
resolves nine study links and four supporting citations. Changing only
the unlabelled link to an absent locator produces `incomplete` with all
nine references still present. A missing record supplies no outcome.

### Reproduce a saved review

Save the output of `--json` to a new file under the same access controls.
Repeat the command with `--verify-report` and the path to that file.
Use an unused path for `review.json` in this invented exercise.

```bash
evidence=devguide/evidence/benchmark_independence_example_2026_12_27.json
python -m devtools.benchmark_independence --example ab --evidence "$evidence" --json > review.json
python -m devtools.benchmark_independence --example ab --evidence "$evidence" --verify-report review.json
```

For a review that used a snapshot, supply both snapshot arguments again.
In Python, pass `snapshot_path`, `expected_snapshot_id` and the earlier
JSON as `expected_report_bytes` to `review_independence`. The review
recomputes the report from the inputs. It ignores JSON formatting and
object key order **in the report**. It checks field names, values, types
and list order. Study, plan and evidence file digests still bind their
exact bytes. A mismatch stops the command before it prints a new report.

A matching report can still say `conflict` or `incomplete`. A match
establishes reproducibility against the supplied files. It cannot
authenticate the author, date a decision or establish independence.
The [comparison and coverage tools](benchmarking_2026_12_27.md#check-a-saved-report)
share the same JSON verification rules. Each tool checks its own report.

## Decision for the investigators

Sanders remains the retrospective example under D76. Before admitting an
independent panel, agree on the target population, one reference outcome
and the unit of observation. Document the three questions above for a
specific source and exact methods before looking at results. Preserve
contradictions and missing evidence. If those questions remain open,
report the available evidence and its limits. No cohort, new label rule,
model execution or population inference is commissioned here.

## Verification

On 2026-12-27 the local working tree based on
`f2a0d160b8c7d7b42e03df7ce2535a23f46eab28` passed 65 focused checks
in the editable `MolI_dev@3.14` profile with Python 3.14.10.

```bash
python -m pytest --receptor=llm devtools/tests/test_benchmark_study.py devtools/tests/test_benchmark_comparison.py devtools/tests/test_assessment_coverage.py tests/test_reporting_protocol.py
```

The six new history checks cover repeated and unmeasured records, matching
and disjoint use patterns, a third method, empty shared support, digest
checks and command-line output. The D49 checks ran serially on CPUs 0 and 1
with one numerical thread, an 8 GiB available-memory reserve, a sampled
512 MiB process-tree RSS stop and a 23-second wall limit per check. The
sampled test peak was below 216 MiB. The arithmetic above reuses the
[earlier aggregate review](cpp_reference_coverage_2026_12_27.md#reproduction).
No private data or model runs were needed.

### Independence review checks

The same local checkout and profile passed 74 focused tests, including
24 [independence controls](../devtools/tests/test_benchmark_independence.py).

```bash
python -m pytest --receptor=llm devtools/tests/test_benchmark_independence.py devtools/tests/test_benchmark_study.py devtools/tests/test_benchmark_comparison.py tests/test_reporting_protocol.py
```

The D75 A/B plan retained its [original digest](benchmark_statistics_2026_12_27.md#plan-and-replay).
The evidence fixture SHA-256 was
`19b274a68261e96d4de9c2b9e6dff227bc5265b962b84d40460f3604179a8628`.
All three review examples ran in a fresh Python process without importing
scikit-learn or any model provider. Under the same bounded D49 profile,
the test process tree peaked below 218 MiB sampled RSS. Ruff passed after
wrapping one long call in the comparison command. Temporary test files
were removed. The full Linux suite and any scientific qualification remain
separate.

### Source and replay checks

On 2026-12-27 the same local base, editable profile and D49 limits passed
101 focused tests with a sampled peak below 220 MiB. The command covers
the reader, 13 [snapshot controls](../tests/test_benchmark_sources.py),
34 independence and replay controls, the study, D75 and reporting.

```bash
python -m pytest --receptor=llm tests/test_benchmark_sources.py tests/test_evidence.py devtools/tests/test_benchmark_independence.py devtools/tests/test_benchmark_study.py devtools/tests/test_benchmark_comparison.py tests/test_reporting_protocol.py
```

Before the later addition of the A/B/C example under D76, the
[review tool](../devtools/benchmark_independence.py) SHA-256 was
`0423ba3ac35c19f9db10bb673b9e3b1c639a06c27e5da325c93843463cb6cf57`.
Two fresh processes using different Python hash seeds reproduced identical
A/B JSON from the local files and the temporary invented SQLite fixture.
The logical evidence ID was
`1f115f0cea667099fca8cc8a661f4ba173975a58f948392d292af66ef1262613`.
The JSON output SHA-256 including the final newline was
`c9788f23dd6a1efcc00444d365ff9cdd9bc1e908c97826f3d78c679458b64822`.
Changing the group count from seven to eight produced exit code 2,
identified `groups` and emitted no report. The temporary database and
reports were removed. These checks used no model or private snapshot.
