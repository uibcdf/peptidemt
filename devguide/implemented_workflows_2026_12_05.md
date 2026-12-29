# Implemented workflows and tested cases

**2026-12-05.** Use the [cookbook](../docs/content/showcase/index.md) to run an
example and the records below to trace the exact evidence behind it. The
[public API](../docs/api/public.rst) defines the development interfaces.
The original receipts identify each model bundle, input scope, environment
and result. Resolve private inputs through the
[shared development data directory](README.md#shared-development-data).

**Reader routes added 2026-12-27.** For the input files and expected outputs,
use the [cookbook index](../docs/content/showcase/index.md). The
[study guide](../docs/content/showcase/case_studies.md) works through
observation counts and interpretation even without access to the original
receipts. The [developer guide](../docs/content/developer/index.md#find-the-controls-behind-an-example)
links those questions to the corresponding source tests.

## What the library can do

| Task | Entry point and verified behavior |
| --- | --- |
| Prepare a peptide candidate pool | `prepare_sequences` keeps occurrence order, duplicates, incomplete inputs, context and chemistry. `read_fasta` delegates parsing to MolSysMT. [W1 input contract](w1_core.md#ordered-inputs) · [FASTA provider checks](../tests/test_fasta_provider.py). |
| Generate and redesign proposals | The optional isolated HydrAMP routes save native results. `HydrAMPReceipt` and `HydrAMPAnalogueReceipt` reopen them with occurrence identity, parent and attempt links, incompatibilities and empty or interrupted outcomes. [Generation](../docs/content/user/hydramp_execution.md) · [Redesign](../docs/content/user/analogue_redesign.md). |
| Assess and combine evidence | The library reads saved results and supports explicitly configured methods. `AssessmentSet` and `compose_assessments` retain each evaluated view, original values, provider and field-level outcomes. Macrel, LightCPPgen, PerseuCPP and CPP2Vec have separate received CPU routes. [Assessment configuration](../docs/content/user/assessment_execution.md) · [Composition controls](../tests/test_assessment_composition.py). |
| Review one occurrence across sources | Added 2026-12-28. `review_candidate_evidence` keeps the saved outputs, reported specimen and observations on individual poses separate. [Runnable example](../docs/content/showcase/candidate_evidence.md) · [Scope and checks](infrastructure_review_2026_12_01.md#reviewing-saved-evidence-by-occurrence). |
| Inspect and choose a next action | `review_assessments` exposes evidence before selection. `select_assessments` applies caller-defined checks. `prepare_manual_round` records a manual choice. Rounds bind the exact sources, candidate occurrences, ordered actions and reasons for verification. [Round API controls](../tests/test_design_round_api.py) · [Manual round workflow](../docs/content/user/common_assessments.md#save-a-round-from-a-manual-selection). |
| Continue from saved work | The round APIs verify prior assessment and redesign receipts, carry forward eligible observations, import the redesign children, and bind saved poses to declared target context. [Assessment recovery](../tests/test_round_assessment.py) · [Redesign ancestry](../tests/test_round_redesign.py) · [Saved poses](../tests/test_round_docking.py). |
| Look up reported experimental evidence | `peptidemt.evidence.open_snapshot` searches exact sequences and native records in a versioned SQLite snapshot. It carries source coverage, reported specimen identity, assay context and conflicts. [Evidence reader](../docs/content/user/peptide_evidence.md) · [Multisource tests](../tests/test_peptide_evidence_multisource.py). |
| Receive structural context | Interface input, mapped derivative context and peptide burial views consume MolSysMT and BindingMT owner formats. A saved pose can contribute a context-aware evidence field to a design round. [Interface API](../docs/api/public.rst) · [Target receiving](target_directed_demonstrator.md#saved-docking-result-receiving--2026-11-29). |

## Workflow tests and runnable examples

| Case | What the test or replay establishes |
| --- | --- |
| W1 inputs and saved selections | Controls cover sequence order, explicit chemistry, duplicates and invalid inputs. The Macrel replay uses the original committed result. [W1 tests](../tests/test_w1_core.py) · [Macrel recipe](../docs/content/showcase/macrel_replay.md). |
| Configured assessment and common receiving | Invented profiles and saved-native readers verify numeric text, partial outputs, provenance, unknown rows and scope. [Assessment methods](../tests/test_assessment_methods.py) · [Receiving](../tests/test_assessment_receiving.py) · [LightCPPgen CSV](../tests/test_lightcpp_receiving.py) · [PerseuCPP native records](../tests/test_perseucpp_receiving.py). |
| Two-round and manual follow-up | Synthetic repeat and incomplete occurrences survive assessment, replay and continuation. The manual example chooses a candidate with a missing field. Tests check altered sources and empty decisions. [Two-round recipe](../docs/content/user/quickstart.md#run-two-rounds-with-saved-evidence) · [Manual closeout](infrastructure_review_2026_12_01.md#continue-a-design-round-from-a-manual-selection). |
| Mixed design round and cross-host replay | Prior functional results and new assessments of a synthetic redesign child share a declared run. Saved replay preserves missing fields, provenance and linked actions. The preceding checkpoint also verifies installed layouts and cross-host replay. [Mixed-round recipe](../docs/content/user/quickstart.md#run-a-mixed-design-round) · [Installed and cross-host evidence](infrastructure_review_2026_12_01.md#reproducible-design-cycle-checkpoint). |
| Snapshot receiving and refresh | The local DBAASP, CPPsite3, Wender and HydrAMP snapshot preserves coverage and record-level provenance. A bounded CPPsite 2.0 to 3.0 replay exercises changed coverage, conflicts and stable references. [Snapshot development](roadmap.md#current-product-priority--2026-11-29) · [Refresh replay](peptide_evidence_snapshot_refresh_proposal_2026_11_24.md#local-historical-replay). |
| Structural exchange controls | P1–P3 cover saved burial, atom mapping, derivative context and preservation of source axes and values. Saved-pose tests check candidate matching, target context, batched receiving and reuse. [D52 exchange dispositions](d52_bindingmt_consumer_case_disposition_2026_11_24.md) · [Burial tests](../tests/test_interface_burial.py). |

## Reading the MDM2–p53 papers

**Added 2026-12-27.** The [notebook and Python example](../docs/content/showcase/mdm2_p53_review.md)
reopen the [fixed review sheet](evidence/mdm2_cpp_pilot_2026_12_26.json)
with PeptideMT. Follow each observation to a paper and figure, inspect the
actual labelled specimens and check both participants in each cited structure.
The [reproduction record](mdm2_cpp_pilot_feasibility_2026_12_26.md#reading-the-papers-from-python)
distinguishes example annotations from the unchanged historical assessment.

## Checkout example for benchmarking

Start with the [benchmark tutorial](../docs/content/showcase/benchmark_report.md).
Run `python -m devtools.benchmark_report --example` for the
[D79 report](benchmark_report_2026_12_27.md). It shows the review of
independence alongside coverage, paired comparisons and recorded costs.
The [example with the appendix](evidence/benchmark_report_example_2026_12_27.md)
keeps the invented study and the historical cost audit separate.

**Added 2026-12-27.** The [coverage audit](benchmarking_2026_12_27.md)
reads one saved assessment and compares the occurrence counts for named
fields across runs. Invented controls cover three and 21 runs, including
an empty intersection across all runs. The [reference register example](benchmarking_2026_12_27.md#check-the-study-before-and-after-results)
links three shared occurrences to two references, one measured. It checks
the earlier study digest and the input and field declarations on replay.
An optional [history report](benchmark_reference_panel_2026_12_27.md#inspect-use-before-results)
counts each measured reference once per combination of prior uses.
The [D75 comparison](benchmark_statistics_2026_12_27.md#run-the-fixed-panel-comparison)
reports A/B ROC-AUC values of 1.00 and 0.75 on four shared observations.
X/Y has insufficient support and retains its coverage report.
[D76](benchmark_statistics_2026_12_27.md#compare-several-methods) compares
A/B, A/C and B/C on different labelled cases. A separate control covers
210 pairs with 155 available contrasts and 55 missing a class.
[D77](benchmarking_2026_12_27.md#reproduce-a-comparison-and-inspect-costs)
checks a saved comparison against a fresh calculation. Two invented times
sum to 3.75 seconds. One is missing and eight links reuse older evidence.
Each recorded operation counts once across the three comparisons.
The separate [D78 historical audit](benchmark_cost_audit_2026_12_27.md)
reconciles eight operations in Chu U2OS, BaggingCPP and Sanders.
The [JSON summary](evidence/benchmark_cost_audit_2026_12_27.json)
can be read without access to the private receipts.
The [Sanders audit](benchmark_reference_panel_2026_12_27.md#retrospective-audit-of-sanders)
reconciles the earlier records without opening private scores. A separate
[review of the plan](benchmark_reference_panel_2026_12_27.md#three-examples)
checks for conflicts, unresolved histories and missing documentation of
case selection and grouping. The [local evidence check](benchmark_reference_panel_2026_12_27.md#check-the-cited-records)
finds 13 cited records in an invented SQLite snapshot. Replaying the
review detects a changed group count. These development examples call
no provider.

## Retained qualifications and study results

Provider qualifications concern the exact examined operations. The
experimental comparisons below are finite descriptive cases with their own
specimens, assay context, exclusions and exposure questions.

| Case | Delivered evidence and reuse scope |
| --- | --- |
| Macrel W3/W4, D37 | A CPU qualification includes six evaluated occurrences and eleven excluded occurrences in the mixed replay fixture. The bundled saved case replays AMP-first and hemolysis-first with the native numbers and diagnostics. [Qualification](w3_qualification.md) · [Replay](../docs/content/showcase/macrel_replay.md). |
| HydrAMP generation H4, D41 | Two 16-proposal batches, 30 compatible Macrel views, and different tradeoffs under two saved ordering policies. All nine Macrel AMP-positive occurrences in that pool had native Hemo labels. The public generation adapter has a separate real case. [H4 qualification](hydramp_h4_qualification.md) · [Generated-batch replay](../docs/content/user/hydramp_workflow.md) · [Public adapter scope](hydramp_dev3_acceptance.md). |
| HydrAMP analogue D44 and R3 | The accepted dev5 route has its own bounded receipts. R3 verifies one installed consumer case with one retained child. Its HydrAMP native scores increased, its Macrel AMP score decreased and its Macrel hemolysis score increased relative to the paired parent. The saved review leaves the selection decision open. [D44](hydramp_dev5_acceptance.md) · [R3 and its limits](hydramp_redesign_R3_qualification.md) · [Saved review](infrastructure_review_2026_12_01.md#r3-review-without-a-filter). |
| H4 parent-relative redesign study | The later guided and fixed arms returned zero children in eight attempts. A separate authorized follow-up assessed two saved changed views and supplied parent-relative evidence for selection replay. [Executed comparison](evaluation_and_selection.md#executed-h4-redesign-comparison--2026-11-30) · [Two-view follow-up](evaluation_and_selection.md#executed-assessment-of-saved-h4-views--2026-11-30). |
| HydrAMP historical reported MIC, D46–D49 | Original and modern learned routes completed the same finite *E. coli* ATCC 25922 comparison. Both have ROC-AUC 0.654 on the 38 stable primary groups. Repeats, split batches and the ambiguous group have their own recorded outcomes. [Historical comparison](hydramp_historical_real_comparison.md). |
| CPP provider receiving and C1 | LightCPPgen D60, PerseuCPP D71 and May CPP2Vec D73 keep their own numerical and use scope. C1 covers three canonical sequence queries and separates modified experimental specimens from the views the methods scored. Conditional PerseuCPP efficiency stays an auxiliary output. [LightCPPgen](lightcpp_experimental_acceptance_2026_11_13.md) · [PerseuCPP](perseucpp_experimental_acceptance_2026_11_15.md) · [CPP2Vec](cpp2vec_experimental_acceptance_2026_11_27.md) · [C1](cpp_C1_2026_11_15.md). |
| Sanders, BaggingCPP and Chu CPP panels | Descriptive comparisons pair each method's scores for canonical views with reported assay contrasts. These cases preserve disagreements, assay conditions, original native fields and the exposure audits considered. [Sanders](cpp_sanders_pilot_2026_11_26.md) · [BaggingCPP](cpp_baggingcpp_pilot_2026_11_27.md) · [CPP2Vec follow-up](cpp2vec_experimental_acceptance_2026_11_27.md#baggingcpp-comparison) · [Chu U2OS](cpp_chu_u2os_pilot_2026_11_28.md). |
| MDM2–p53 and reported affinity | T0 uses the admitted 1YCR reference for geometry. T1a reopens a finite reported-affinity dataset with original values, units and missing chemical information. Live target conditioning and prediction remain future work. [T0 geometry](mdm2_t0_qualification.md) · [T1a affinity](mdm2_t1a_qualification.md). |
| BindingMT archive receiving | The 3PTB and 5X72 archives exercise saved result reading. The saved HADDOCK3 mouse MDM2–p53 tutorial pose verifies ligand mapping and round binding with controlled functional evidence. The binding is reusable with the original archive and digest. [Owner result receiving](target_directed_demonstrator.md#saved-docking-result-receiving--2026-11-29) · [HADDOCK3 pose](target_directed_demonstrator.md#saved-haddock3-tutorial-pose-in-a-design-round--2026-12-01). |

## Cookbook verification on 2026-12-27

The local checkout over [f2a0d16](https://git.uibcdf.org/MolI/peptidemt/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28)
used Python 3.14.10 in `MolI_dev@3.14`. The [inventory test](../tests/test_cookbook.py)
found all eight scripts and one notebook. All 42 [focused checks](../docs/content/developer/index.md#find-the-controls-behind-an-example)
passed. The checks below used serial, bounded processes under D49.

- The W1, FASTA and bundled Macrel examples reproduced the documented
  counts or tokens. The two-round, manual and mixed examples reopened
  their saved files. For the two scripts requiring private HydrAMP files,
  only the command-line help was checked. The [notebook record](mdm2_cpp_pilot_feasibility_2026_12_26.md#reproduction-record)
  covers the separate Jupyter execution.
- The tutorial commands reproduced the [worked Markdown](evidence/benchmark_report_example_2026_12_27.md)
  byte for byte with scikit-learn 1.9.1. The X/Y example reported no
  available contrast. No predictor ran or private assessment was opened.
- The first Sphinx build interpreted a section marker as a comment. Using
  the heading text fixed the table inclusion. Strict HTML and 20 doctests
  passed. The HTML checks verified the three paired rows, 110 links and
  anchors, and nine byte-identical downloads. The local build used
  Sphinx 9.2.0 with cached extensions in temporary storage, including
  PyData theme 0.24.0. The 0.22 series specified by the clean documentation
  fixture and the full Linux suite remain separate checks.

## From these cases to the next pilot

The [pause handoff](pause_checkpoint_2026_12_05.md) closes the engineering
increment and leaves the scientific pilot for investigator selection. Start
from one defined question, named specimens or candidate occurrences, and
available evidence. Use the workflow on that case and record the result,
missing evidence and any steps the library cannot yet express.
