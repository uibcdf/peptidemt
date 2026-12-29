# PeptideMT design guide

**[Current development priority](decisions.md#current-development-priority).**
PeptideMT focuses on AI-assisted design of peptide binders for a chosen
protein. The peptide has an additional functional requirement, such as
cell penetration. The [two scientific questions](design_pilot_plan_2026_12_26.md#two-distinct-questions)
concern how that requirement affects design and what we can learn from
an existing set of proposals. The [follow-up questions](design_pilot_plan_2026_12_26.md#questions-about-the-evidence)
cover source changes, interpretation of saved results and the evidence for variants.

**Next design discussion.** [Representing modified peptides](modified_peptides.md)
uses five records with the same sequence to show how to distinguish a
primary amide, an N-methylamide and missing terminal information. The
example runs with the current library. The comparison is proposed.

**Model coverage.** The [review of fifteen methods](scientific_resources/literature/peptide_model_review_2026_12_28.md)
links each paper and ModelMT's catalogue decision. The
[coverage summary](scientific_resources/literature/peptide_model_review_2026_12_28.md#what-has-modelmt-received)
distinguishes the fifteen records from the three experimental profiles for
one of those methods. For a supplied peptide,
see [reverse target search](scientific_resources/literature/peptide_model_review_2026_12_28.md#given-a-peptide-which-proteins-might-bind-it)
and [PeptideMT #23](https://git.uibcdf.org/MolI/peptidemt/issues/23).

Use the [roadmap](roadmap.md) for priorities and the [December 5 checkpoint](pause_checkpoint_2026_12_05.md)
for the earlier handoff. The [workflow and study inventory](implemented_workflows_2026_12_05.md)
links tested cases and the [cookbook](../docs/content/showcase/index.md)
explains how to read or reproduce them.

**Evidence available so far.** The [target and CPP design plan](design_pilot_plan_2026_12_26.md)
distinguishes site evidence from evidence of disrupting an interaction. The
[first correspondence check](cpp_mdm2_supplement_2026_12_27.md#do-the-two-measurements-and-the-cpp-score-refer-to-the-same-material)
explains the limits of interpreting CPP scores for the published materials.
The [specimen review](cpp_binder_coverage_2026_12_26.md) found one tagged
reference with paired binding and cytosolic exposure measurements. None
of the 22 scored cores in the four CPP panels has both measurements here.
The [reference comparison](cpp_reference_coverage_2026_12_27.md) found no
exact match for the 35 Li MDM2 sequence displays in the four pilots,
the searched CPP index or six archived studies. A [separate workbook](cpp_mdm2_supplement_2026_12_27.md)
contains 206 peptide IDs with both a binding and a NanoClick result.
The chemistry of those materials remains outside the verified classifier
comparison. The [classifier literature review](scientific_resources/literature/cpp_classifier_comparison_2026_12_27.md)
compares 18 additional methods. The [pilot plan](design_pilot_plan_2026_12_26.md#which-other-classifiers-belong-in-the-review)
explains which could distinguish chemical forms and where they share data.
The [first MDM2 review](mdm2_cpp_pilot_feasibility_2026_12_26.md) compares
two published peptides and replays two manual decisions. The
[review update](infrastructure_review_2026_12_01.md#reviewing-candidate-identity-and-saved-pose-scope)
shows proposal details on request and distinguishes the declared site from
the recorded pose scope. The [saved complex check](infrastructure_review_2026_12_01.md#checking-both-participants-in-the-saved-tutorial)
detects exchanged receptors in the mouse tutorial. The [regional controls](design_pilot_plan_2026_12_26.md#regional-evidence-for-review)
use invented observations to keep evidence tied to each pose.
The investigators still choose the criteria and any prospective design case.

**Working with saved assessments.** Start with the
[two-pose example](../docs/content/showcase/candidate_evidence.md) to read
saved estimates, a reported measurement and independent notes on the poses
of one input. The [implementation record](infrastructure_review_2026_12_01.md#reviewing-saved-evidence-by-occurrence)
explains how the reader keeps repeated sequences separate. The
[profile notes](../docs/content/user/common_assessments.md#read-the-notes-behind-an-output)
show the declared meaning and limits of an output, even when no value was
reported. The
[composition example](../docs/content/user/common_assessments.md#combine-saved-assessment-runs)
shows how to locate a mismatch between records and trace runs back to
their recorded sources. Use [composition verification](../docs/content/user/common_assessments.md#verify-a-saved-composition)
to check the saved assessment against the originals.

<details>
<summary>Optional benchmarking tools and worked examples</summary>

Start with
`python -m devtools.benchmark_report --example` for the
[unified report](benchmark_report_2026_12_27.md) or open the
[worked example with the historical appendix](evidence/benchmark_report_example_2026_12_27.md).
The [benchmark guide](benchmarking_2026_12_27.md)
includes a runnable coverage audit for saved assessments. Compare
individual, paired and shared counts with
`python -m devtools.assessment_coverage --example`. The [study example](benchmarking_2026_12_27.md#check-the-study-before-and-after-results)
checks the reference register before results and replays it with saved
data. Run `python -m devtools.benchmark_study --example --with-results`
to see how shared records relate to distinct observations. Add
`--history` to inspect [prior use across methods](benchmark_reference_panel_2026_12_27.md#inspect-use-before-results).
For [descriptive paired ROC-AUC](benchmark_statistics_2026_12_27.md#run-the-fixed-panel-comparison),
run `python -m devtools.benchmark_comparison --example`. Add `--all-pairs`
to [compare three invented methods](benchmark_statistics_2026_12_27.md#compare-several-methods).
Run `python -m devtools.benchmark_comparison --example costs` to
[inspect recorded costs and verify a saved report](benchmarking_2026_12_27.md#reproduce-a-comparison-and-inspect-costs).
The [historical cost audit](benchmark_cost_audit_2026_12_27.md) checks
eight operations in Chu U2OS, BaggingCPP and Sanders.
The [Sanders audit](benchmark_reference_panel_2026_12_27.md#retrospective-audit-of-sanders)
and [future predictor plan](benchmarking_2026_12_27.md#future-predictors-developed-by-the-team)
explain how the evidence limits what can be concluded. For a
[review of independence evidence](benchmark_reference_panel_2026_12_27.md#check-the-documentation-for-an-independent-benchmark),
run `python -m devtools.benchmark_independence --example xy` to see
conflicts and gaps before receiving results. The same command can
[check local citations](benchmark_reference_panel_2026_12_27.md#check-the-cited-records)
and [verify a saved report](benchmark_reference_panel_2026_12_27.md#reproduce-a-saved-review).

</details>

**Local scientific catalogue.** The investigators approved migrating the
Discussions material into `scientific_resources/`. The index links resource
cards, reading leads and the provenance map. The November 20 checkpoint records
the source baseline and custody. [Scientific catalogue](scientific_resources/README.md) ·
[Forgejo restart checkpoint](restart_checkpoint_2026_11_20.md).

[Issue tracking](ISSUE_TRACKING.md) records the internal tracker,
GitHub issue mappings and recovery status.

Updated **2026-12-27**. This is the maintained design source of truth.
It supports scientific discussion rather than replacing it with a completed
specification. The bounded W1 core is implemented; one installed Macrel CPU
bundle is accepted for exploratory assessment/ranking under D37, with its
recorded scientific limits and exact execution evidence retained. The provisional
[user documentation](../docs/index.md) follows the suite component conventions.

## Shared development data

Keep work intended for Git in the checkout and deliver it through `main` or
a working branch in Forgejo. This includes changes to source, tests, small
versioned fixtures, examples and documentation.

On Ixtlilton, use `/fast_data_2/MolI/peptidemt/local_data/` for reusable
untracked test fixtures, benchmark inputs, data snapshots and retained
validation evidence. All PeptideMT checkouts use this copy. The site alias
`/storage/ssd-work/MolI/peptidemt/local_data/` reaches the same directory.
The site's scientific project area is `/fast_data_2/projects/`.
[MolI adoption](https://git.uibcdf.org/MolI/MolI/issues/73) ·
[Ixtlilton setup](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/2) ·
[Forgejo workflow](https://git.uibcdf.org/MolI/MolI-git/issues/16).
The PeptideMT rollout and Ixtlilton checks are recorded in
[MolI #93](https://git.uibcdf.org/MolI/MolI/issues/93) and
[MolI-Infraestructura #8](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/8).

Resolve current `local_data/...` references against the shared directory
and pass the absolute path to the tool. On another machine, use the
authorized mount or verified copy documented by its site profile. Check
access from the account and session that will run the tool. The private
development and restart locators are at the PeptideMT data root.

```bash
peptidemt_local_data=/fast_data_2/MolI/peptidemt/local_data
test -r "$peptidemt_local_data/DEVELOPMENT_CONTEXT.json"
(
    cd "$peptidemt_local_data/mixed-round-validation-2026-12-04"
    sha256sum --quiet -c SHA256SUMS
)
```

The MolI root, PeptideMT directory and `local_data` directory use
`2770 root:moli-users`. Setgid propagates the group to new entries.
Use `umask 0007` when creating group-writable working files. Retained
receipts and pinned inputs can be group-readable with write access limited
to their owner. Check access after importing an existing tree, since a
move can preserve its original ownership and mode.

Before downloading or copying an input into a checkout, check for its
recorded revision in shared storage. For a new retained input, record the
source, revision, checksum and applicable access scope. When relocating
an existing input, copy it to a new location, verify it against the
source and check that the intended session can open it before removing the
redundant local copy. Keep confined files under their existing custody.
Use task scratch for caches, generated documentation and disposable
extractions. Retain the source manifests, input files and validation
receipts needed to reproduce the checks.

On 2026-12-04, both Ixtlilton paths resolved to the same directory and a
probe from Diego's active session inherited `moli-users` and mode `0660`.
The checkout's earlier design-cycle extractions matched the shared source
manifests, and their retained reports matched the shared evidence. Retiring
the verified duplicates and regenerable output recovered about 55 MiB from
that checkout. The underlying benchmark inputs were already shared. The
remaining validation launch recipes and coordination receipts are in
`local_data/design-cycle-validation-support-2026-12-04/`.

## Temporary development resources

Use one identifiable scratch directory per task for caches, test workspaces,
builds, extractions and disposable Conda or virtual environments. An ignored
path in the checkout is suitable for regenerable files with a local use.
Choose scratch storage under the site's workload policy. Set tool-specific
cache and output paths at launch. For pytest, direct `cache_dir` and
`--basetemp` to task scratch. For Ruff, `--no-cache` is suitable for one-off
checks. Prefer a managed lifetime and save required logs and outputs
separately.

At the end of the task, including failed or interrupted runs:

1. Preserve the test result or failure and its source, inputs, environment
   and command. Keep any exact artifact still required for verification or
   replay. Verify the retained bytes before removing their working copies.
   A package and its reproducible build and install records can serve as
   the retained artifact once a disposable installed environment has finished
   its purpose.
2. Check that the task's processes have exited and that the paths still
   contain only task-owned, disposable files. Remove those explicit paths
   after their last use and confirm cleanup. Report cleanup failures.
3. For any cache or environment still needed, record its path, owner,
   purpose and review date or concrete removal trigger in the task record.
   Review that entry when resuming the work or handing it to another
   developer.

Use the named development profile for routine work. Shared profiles, exact
historical workers, original inputs and required qualification artifacts
retain their declared custody and lifecycle.
[MolSysSuite temporary-resource policy](../MOLSYSSUITE_GUIDE.md#temporary-development-resources).

## Reading path

**Peptide evidence database — 2026-11-24.** The investigator agrees to a first
release focused on source records, annotations and experimental observations.
Saved predictions belong to a later phase. The [proposed query contract](peptide_evidence_database_proposal_2026_11_24.md)
uses penetratin and Hydraganan-2 to test sequence matching, specimen identity,
assay context and provenance. The [proposed five-record pilot](peptide_evidence_database_proposal_2026_11_24.md#proposed-pilot-sources-and-retention)
has verified source versions, a bounded local retention plan and a CPPsite3
sequence/name conflict to test. The [pilot contract](peptide_evidence_pilot_contract_2026_11_24.md)
proposes offline import of curated records, snapshot coverage and both
query responses for review. Its developer prototype has synthetic import
and lookup evidence. The [five-record mapping review](peptide_evidence_pilot_contract_2026_11_24.md#five-record-mapping-review)
checks the source fields. [Finite real receiving](peptide_evidence_pilot_contract_2026_11_24.md#finite-real-receiving)
verifies both queries and exact replay from one local snapshot.
The [full CPPsite3 source audit](cppsite3_full_source_import_proposal_2026_11_24.md)
accounts for all 6,788 records and proposes the next import contract, with
4,857 indexable rows and 1,931 preserved raw notations without a literal key.
The [SQLite prototype receiving](cppsite3_full_source_import_proposal_2026_11_24.md#sqlite-prototype-receiving)
verifies those dispositions, 160 ordered penetratin hits and exact replay.
The [multi-source SQLite pilot](peptide_evidence_multisource_contract_2026_11_24.md#local-sqlite-receiving)
receives 6,791 records from CPPsite3, Wender and HydrAMP, verifies source
selection and coverage and replays both queries from a copied snapshot.
The [installed public reader](peptide_evidence_public_api_proposal_2026_11_24.md#installed-reader-receiving)
replays seven pilot queries and the unindexed locator from a copied snapshot.
The [snapshot refresh pilot](peptide_evidence_snapshot_refresh_proposal_2026_11_24.md#local-receiving)
compares two invented versions, verifies the results through the installed
reader and installs the candidate alongside the verified baseline.
The [offline reconstruction](peptide_evidence_multisource_contract_2026_11_24.md#offline-reconstruction-from-retained-inputs)
rebuilds the two intermediate artifacts and the exact combined database from
the reviewed mapping and retained source files. The isolated installed reader
reproduces seven queries and the unindexed locator from the rebuilt copy.
The [first real-source candidate review](peptide_evidence_snapshot_refresh_proposal_2026_11_24.md#first-real-source-candidate-review)
verifies that the Zenodo CPPsite3 CSV is an alternate copy of the frozen
source. The [historical replay](peptide_evidence_snapshot_refresh_proposal_2026_11_24.md#local-historical-replay)
compares six selected CPPsite 2.0 records with CPPsite3. The installed
reader verifies both scopes and preserves all three fixed observations.
The [local reader integration candidate](peptide_evidence_public_api_proposal_2026_11_24.md#local-integration-candidate-on-forgejo-main)
contains the verified reader, documentation and invented-data tests.
The [full documentation comparison](peptide_evidence_public_api_proposal_2026_11_24.md#full-documentation-comparison)
confirms six doctests and the same seven HTML warnings on the candidate
and Forgejo main.
The [combined local branch](peptide_evidence_public_api_proposal_2026_11_24.md#local-integration-with-the-accepted-d52-work)
adds the verified reader to the accepted D52 work and records its focused
checks and one saved-snapshot query.
The [strict documentation repair](peptide_evidence_public_api_proposal_2026_11_24.md#strict-documentation-repair)
passes HTML and doctests without warnings.
The [distribution assessment](peptide_evidence_distribution.md) records
the source-specific reuse terms and the custody of the combined snapshot.
For local reader work, the [CPPsite3 source and local snapshot](peptide_evidence_distribution.md#cppsite3-source-and-local-snapshot)
records the authors' public DOI and the verified shared SQLite path.
A [CPPsite3 v1 candidate](peptide_evidence_distribution.md#cppsite3-v1-snapshot-for-distribution-review)
contains the verified native catalogue and original MIT notice for review.
The [independent rebuild and bundle check](peptide_evidence_distribution.md#offline-rebuild-and-bundle-receiving)
reproduce the archive-derived snapshot and verify retrieval from a portable ZIP.
The [recipient check](peptide_evidence_distribution.md#recipient-check-with-the-installed-reader)
executes the documented file verification and query outside the development
checkout with the installed reader.

**Catalogue migration.** Local reconciliation maps 50 historical threads and
three comments to the maintained catalogue. Final GitHub readback remains
pending. Database design and further predictor work retain their own discussion
and review. [Migration provenance](scientific_resources/provenance.md) ·
[Access and backup review](catalogue_access_review_2026_11_15.md).

**Current proposal assessment — 2026-11-15:** The [catalogue/data/portfolio assessment](cpp_catalogue_data_portfolio_proposal_2026_11_15.md) supports extending the existing Discussions catalogue, designing an optional multi-family peptide evidence index, and investigating four to six additional complementary CPP predictors. It recommends GraphCPP/CPP2Vec readiness first and preserves chemistry/context, source lineage and native outputs. These are recommendations for discussion: no database/API design, named model admission, implementation, publication or new execution is adopted. C1 and its spent ledger remain unchanged.

**GraphCPP readiness — 2026-11-26.** The [documentary audit](graphcpp_readiness_2026_11_26.md)
records the checkpoint, cutoff and split discrepancies. It recommends review
of one CPP2Vec classification pipeline while the GraphCPP pilot awaits an
executable model identity, score contract and reuse terms.

**CPP2Vec classification readiness — 2026-11-26.** The [documentary audit](cpp2vec_readiness_2026_11_26.md)
identifies the versioned 2025 Word2Vec/classifier route for proposed passive
receiving. The later tutorial has a separate PCA and an unresolved SVM payload.

**CPP2Vec passive receiving — 2026-11-26.** The [received historical pair](cpp2vec_readiness_2026_11_26.md#authorized-passive-receiving)
has verified hashes and matching source. Its static SVC metadata identify
`C=1.0`, distinct from the final paper's `C=5.0` selection.

**CPP2Vec synthetic contract — 2026-11-26.** The [completed check](cpp2vec_readiness_2026_11_26.md#synthetic-contract-receiving)
verifies feature order, batch shape, class-column mapping, partial refusal
and saved replay with invented data. It also reproduces the historical
single-row shape loss. The [later load-only check](cpp2vec_readiness_2026_11_26.md#load-only-compatibility-check)
verifies both historical model objects on Python 3.14, including the SVC
class order and its scikit-learn version warning. The [executed first CPU pilot](cpp2vec_readiness_2026_11_26.md#executed-first-cpu-inference-pilot)
matches the historical helper and the configured assessment exactly for
three technical inputs in the same Python 3.14 worker. Its two-load and
six-row allowance is spent. Engine-free replay passed.
The [optional CPU adapter](cpp2vec_adapter_proposal_2026_11_26.md#model-free-implementation-received)
has passed source and artificial installed-layout controls. The
[installed numerical worker](cpp2vec_adapter_proposal_2026_11_26.md#installed-worker-parity)
matched the saved features and both probability columns exactly on the same
three views. Its separate two-load, three-row allowance is spent. Engine-free
replay retained the version warning in stderr. The subsequent structured
warning fix passed model-free checks.

**CPP2Vec scientific-use proposal — 2026-11-26.** The [experimental-use review](cpp2vec_scientific_use_review_2026_11_26.md)
recommends the exact May 2025 `C=1.0` pair as an optional source of exploratory
sequence-level CPP scores. It records the limits on publication metrics, model
exposure, score calibration and chemistry.

**D73 CPP2Vec admission and BaggingCPP extension — 2026-11-27.**
The investigator [accepts the exact May 2025 pair for exploratory CPP scores](cpp2vec_experimental_acceptance_2026_11_27.md).
The approved batch completes two loads and eight rows. CPP2Vec agrees
with both primary angiotensin I assay directions and reverses both
secondary cortistatin directions. Exact re-reading compares all three
saved assessments with zero new calls. The case ledger is closed.

**Milech CPP cargo-delivery panel reviewed — 2026-11-27.** The [catalogue
record](scientific_resources/datasets/milech-see.md) verifies twelve
N-terminal fragments and distinguishes the split-GFP cargo-delivery
endpoint from standalone peptide classification. All eleven conventional
CPP fragments have source matches within two edits. Only the peptide
negative check has no hit. Independent classifier validation remains open.

**Matched CPP uptake source review — 2026-11-27.** The [Chu
catalogue card](scientific_resources/datasets/chu-u2os.md) verifies the
transcribed intensity pairs and reports fourteen same-linker cores without
a reference hit. The [five-view U2OS proposal](cpp_matched_uptake_review_2026_11_27.md)
compares higher and lower fluorescence at one condition. It documents
a separate measured negative check with a conflicting GenSet label.
The source review used zero model calls.

**Chu U2OS CPP pilot completed — 2026-11-28.** The [executed
case](cpp_chu_u2os_pilot_2026_11_28.md) scores five views once per accepted
method. CPP2Vec agrees with five of six declared fluorescence contrasts,
PerseuCPP with two and LightCPPgen with one. Exact engine-free replay
passes. The fifteen-row case ledger is closed.

**Primary CPP negative lineage — 2026-11-28.** The [Stalmans source record](scientific_resources/datasets/stalmans-cp-response.md)
maps five negative-labelled rows to the same γ-secretase study and
documents two candidate within-protein contrasts without inspected
source hits. Primary assay verification remains pending.

**CPP experimental assay panel — 2026-11-26.** The [Sanders panel review](cpp_sanders_assay_panel_2026_11_26.md)
identifies six numbered specimens with five positive and one negative outcome
in the same microscopy assay. Two of the corresponding sequence views occur
in CPP2Vec v2 GenSet. The 34 older CellPPD Sanders negatives match the original
Table 8 and occur in both CPP2Vec source corpora reviewed. The six-view
descriptive comparison is proposed for review.

**Sanders CPP pilot completed — 2026-11-26.** In the [executed six-view comparison](cpp_sanders_pilot_2026_11_26.md),
both accepted classifiers assign four positives a higher score than Peptide-5
and assign the remaining positive, Peptide-6, a lower score. Three artifact
loads, twelve CPP rows and two conditional efficiency rows completed. Exact
engine-free replay passed. The matched-assay comparison is descriptive.

**Second CPP panel source review — 2026-11-26.** The [review](cpp_second_panel_review_2026_11_26.md)
documents the Soomets transportan series as a candidate retrospective control
with three negative readings at 0 °C and ambiguous readings for the same
specimens at 37 °C. It records exact predictor-source overlaps and identifies
Kohl and Ramaker as leads for distinct follow-up questions at 37 °C. The next
live case remains open.

**CPP assay identity follow-up — 2026-11-26.** The [source and overlap audit](cpp_second_panel_identity_followup_2026_11_26.md)
verifies five Gronewold peptide cores with matched HeLa observations at
37 °C. The three undetected controls at 1 µM are reported in prose. All five
cores carry positive labels in CPP2Vec v2 GenSet. This is a proposed
retrospective control. Kohl's exact TX2 and TX3 identities remain unresolved.

**Ramaker CPP uptake source received — 2026-11-26.** The [catalogue record](scientific_resources/datasets/ramaker.md)
verifies all 474 sequence identities and both fluorescence measurements
per conjugate from Table TS1. A conservative screen against the three
method reference groups leaves eight low-signal cores and zero high-signal
cores. The source is available for retrospective assay comparisons.

**BaggingCPP HeLa panel reviewed — 2026-11-26.** The [catalogue
record](scientific_resources/datasets/baggingcpp-hela.md) documents eight
selected candidates and four measured controls at two concentrations.
The stricter source screen flags the cortistatin fragment and the known
CPP controls. A proposed descriptive comparison pairs the author-detected
angiotensin I row with two below-control candidates.

**BaggingCPP pilot completed — 2026-11-27.** In the [eight-candidate case](cpp_baggingcpp_pilot_2026_11_27.md),
PerseuCPP agrees with both primary assay directions and LightCPPgen with
one. PerseuCPP assigns category `0` to all eight views. Three artifact
loads and sixteen CPP sequence rows completed, with zero conditional
efficiency evaluations and exact saved replay.

**Current CPP data-resource review — 2026-11-15:** The [CPP dataset resource review](cpp_dataset_resources_2026_11_15.md) is delivered before further LightCPPgen/PerseuCPP tests. CPPsite3 supplies positive/context evidence; historical negative releases require assay/chemistry and exposure review. Passive source checks find 43 distinct negative strings from 93 rows, known training overlap and one unresolved LightCPP independent target/header conflict. No cohort, benchmark, new inference, calibration or training is adopted; completed C1 and its spent ledger remain unchanged.

**Current D72 C1 outcome — 2026-11-15:** D72 [accepts and completes the finite C1 CPP-classification case](cpp_C1_2026_11_15.md): R9, penetratin and Tat49–57 standalone sequence hypotheses, distinct from modified experimental specimens. Native model-assigned CPP probabilities/scores may be displayed as percentages with raw values retained; biological calibration and quantitative physicochemical/uptake prediction are not established. Two original LightCPP observations are reused; one new LightCPP row plus three Perseu CPP and three conditional auxiliary efficiency rows complete with three artifact-file loads and seven spent sequence-stage evaluations. Fresh engine-free replay preserves values/provenance/attribution. Both methods give high CPP scores with different within-method orders; no winner, selector, independent benchmark or calibration follows. New matching LightCPP receiving and all diagnosed model-free attempts are recorded; original resources/receipts/prefixes remain intact. [Authority](evidence/cpp_C1_authorization_2026_11_15.json) · [Execution](evidence/cpp_C1_qualification_2026_11_15.json).

**Earlier scientific-case preparation — 2026-11-15:** The [first scientific CPP case proposal](cpp_first_scientific_case_proposal_2026_11_15.md) recommends three standalone sequence-core queries (R9, penetratin, Tat49–57) beside Wender et al. Table 1. Modified experimental specimens stay distinct and unassessed as complete molecules. Two existing LightCPPgen observations are eligible for faithful reuse; at most seven fresh sequence-stage evaluations are proposed, not commissioned. Separate native CPP outputs and descriptive contrasts would expose limits rather than establish uptake prediction, discrimination, independent performance or a winner. D60/D71 and spent ledgers stay unchanged. Next discuss the scientific question and core-query/specimen relation before execution.

**Current D71 PerseuCPP experimental acceptance — 2026-11-15:** D71 [accepts the exact received PerseuCPP resource for experimental CPP supporting evidence](perseucpp_experimental_acceptance_2026_11_15.md), with conditional efficiency retained as an auxiliary unvalidated hypothesis. Native stages/fields/thresholds and chemistry unknowns remain unchanged; efficiency supplies no primary eligibility gate or optimization objective. Published accuracy, calibrated uptake/delivery, full chemistry and historical equivalence are not accepted. No new model run, selector, environment or publication is commissioned. The [static provenance continuation](perseucpp_provenance_review_2026_11_15.md) matches all 546 classifier feature names/order across artifact, source and repository importance table; the paper's 522-feature variant and assay mapping remain unresolved. Repository metric files are distinct source claims. Two bounded supplementary-download attempts time out, with both receipts retained. Further case preparation retains concrete scientific questions and fresh bounded ledgers under D49.

**Earlier PerseuCPP scientific-use proposal — 2026-11-15:** The [D70 follow-up scientific-use review](perseucpp_scientific_use_review_2026_11_15.md) is delivered for discussion, with no new acceptance or model run. It recommends experimental CPP supporting evidence from the exact received native candidate and auxiliary, unvalidated conditional-efficiency hypotheses, without a new selector or uptake claim. The complete final paper is now received from official Europe PMC: published main-model 522 versus received 546 features and atomic-normalization/assay provenance remain unresolved; paper metrics are not inherited. Scientific adoption is pending investigator disposition. Existing acceptances, chemistry, source/worker identities, original receipts and spent ledgers remain unchanged; no historical runtime prerequisite is introduced.

**D70 built-in PerseuCPP CPU adapter — 2026-11-15:** D70 [implements and technically qualifies the built-in modern PerseuCPP CPU adapter](perseucpp_cpu_adapter_2026_11_15.md) through `assess`: exact source/model/runtime bundles, unique-view dispatch with complete occurrence fan-out, conditional/partial/empty outcomes, durable stage checkpoints, bounded diagnostics and actual branch-scoped Ackredit capture. The 155 selected controls and 23 affected post-correction controls pass. Two finite real cases each load two original artifacts, execute CPP4/efficiency2 over four retained D68 views and receive six occurrences; feature/probability binary64 values and labels match D68 exactly by view. A diagnosed warning-hook correction preserves the first result and records 204 version warnings in the corrected case. Both cases replay exactly without engines or new credit. Total D70 spent is four loads, eight CPP and four efficiency rows; no remaining open inference allowance is implied. Original sources/models/accepted work/prefixes/receipts remain intact; only the new task-owned worker is refreshed. This is technical route qualification, not scientific admission, accuracy/calibration or full chemistry. Next prepare the exact-route scientific-use review without another model run; historical reconstruction stays optional.

**Earlier D69 common PerseuCPP receiving — 2026-11-14:** D69 [implements the first common native PerseuCPP receiving integration](perseucpp_assessment_receiving_2026_11_14.md): a data-only profile, exact saved-CSV reader with explicit native-record/occurrence fan-out, and a configured-method factory using the existing trusted adapter extension. All 117 selected controls pass; retained real D68 output receives as four original occurrences and six declared occurrences over the same four native rows, with exact fresh engine-free replay and no new models/features/predictions/credit. Raw fields, headers, views, conditional absence and partial failures remain explicit. Shared CSV transport is reused without changing LightCPP semantics; original fork/models/resources/environments/receipts and spent ledgers remain intact. This is source/native-data receiving, not a built-in live worker or scientific admission. Next implement/receive the isolated modern CPU adapter; historical reconstruction remains optional for a concrete later question.

**Earlier D68 modern PerseuCPP fork feasibility — 2026-11-14:** D68 [creates and tests the modern PerseuCPP local Git fork](perseucpp_py314_fork_2026_11_14.md) following the investigator preference for Python 3.14 now; a historical environment is not a prerequisite. Exact original models load on Python 3.14.10/sklearn 1.9.1. Original descriptors and inference complete one four-row CPP batch and the two-positive-row efficiency batch without retraining, model conversion, scientific patches, GPU or environment changes. All twelve original function definitions remain byte-identical; only the interactive tail is guarded. A first native attempt fails on the controller temporary-path guard; a diagnosed short-path retry passes, preserving both spent attempts and all version/resource warnings. This is finite modern technical feasibility, not historical equivalence, independent accuracy, calibrated uptake or scientific resource admission. Original source/models/F0/F1/accepted resources/environments and exhausted ledgers stay intact. Next review modern native receiving/adapter obligations; historical comparison is optional for a concrete later question.

**Earlier D67 PerseuCPP F1 passive receiving — 2026-11-14:** D67 [receives the two exact PerseuCPP model files passively](perseucpp_F1_2026_11_14.md): 6,179,018 bytes match expected sizes/Git blobs and independently recorded SHA-256, in separate ignored read-only custody. Bounded stdlib opcode/string inspection records Extra Trees references, sklearn 1.4.2, 546 classification feature-name tokens matching source order and five elemental-fraction efficiency tokens. No objects/arrays are reconstructed, scientific engines imported, native features calculated or predictions made. Field/class values, actual runtime compatibility, descriptor validity, permissions and scientific admission remain open. Original source/F0/accepted resources/environments/receipts stay intact; D59/D63 remain exhausted. Next discuss an isolated historical reference/runtime recipe and its bounded older-interpreter exception before any new installation or load; Python 3.14 compatibility is a separate unsupported-cross-version receiving question.

**Earlier D66 PerseuCPP F0 artificial receiving — 2026-11-14:** D66 [implements the finite PerseuCPP F0 development pilot](perseucpp_F0_2026_11_14.md) with invented tables/estimator doubles only. The exact original no-positive failure is reproduced under doubles; the private candidate retains CPP rows and partial outcomes, and its successful synthetic CSV matches the original exactly. Seven native feature/training definitions remain byte-identical. Thirty-eight selected controls have passing evidence, six saved artificial cases receive/replay exactly without engines, and final lint/format pass. Two development files are added; production APIs/source and original resources/environments/receipts remain unchanged. This is artificial control-flow receiving, not native model admission, feature validity or real predictor qualification. The concrete next F1 two-file passive receiving proposal remains unexecuted with zero deserialization/prediction authority under F0.

**Current PerseuCPP documentary readiness — 2026-11-14:** The investigator-directed [PerseuCPP readiness audit](perseucpp_readiness_2026_11_14.md) receives four exact pinned text files and reviews primary study/repository metadata without importing the provider or acquiring model/data files. CPP plus conditional High/Low uptake fits the existing configured-method/common-result direction, but admission/integration remains proposed. Full-path source review refines the earlier duplicate-join warning: an upstream set first collapses exact duplicates and loses occurrence order/IDs. Zero-positive output, transport/header, native descriptor alignment/grouping, artifact/class/runtime and permission questions remain explicit. A concrete artificial F0 control-flow/receiving pilot is ready for review, unimplemented and uncommissioned. No scientific decision, code/environment change, model/feature/prediction/GPU, new call budget or publication follows; D64 candidate and frozen D62/D63 evidence remain intact.

**Current D64 model-free process correction — 2026-11-14:** D64 [implements the LightCPPgen child cache/diagnostic correction](lightcpp_worker_hygiene_2026_11_14.md) with zero models, predictions or scientific feature vectors. Explicit child -B prevents the observed source-adjacent bytecode; bounded stdout/stderr prefixes preserve exact bytes, derived text, truncation and termination facts, and native failures retain tracebacks. All 159 selected cases have passing evidence after a diagnosed CPU-affinity fixture retry; final Ruff lint/format pass. Three source/two test files change; original resources, environments and D55-D63 receipts remain intact. D62 stays frozen and D63 numerical evidence retains its original source identity: a future matching candidate worker still needs model-free receiving. Next continue the requested PerseuCPP documentary readiness audit; no new scientific resource, inference budget or public release follows.

**Current D63 installed-adapter qualification — 2026-11-14:** D63 [qualifies the finite installed LightCPPgen public-adapter route](lightcpp_installed_adapter_qualification_2026_11_14.md): one original-artifact load and three completed scalar predictions through assess match retained D59 native CSV bytes and all three binary64 values exactly. Five admission, twenty-two live receiving and eight fresh engine-free replay assertions pass. Actual optional host attribution is captured with its bounded one-software-reference coverage. The new three-call ledger is exhausted; D59 and the older six-call plan are unchanged. No production/test source, environment, chemistry or scientific acceptance changes; raw data/inventory remain private. This is execution-route qualification, not independent biological accuracy, calibrated uptake/delivery or optimization evidence.

**Current D62 installed-worker receiving — 2026-11-14:** D62 [receives a separate installed LightCPPgen worker](lightcpp_installed_worker_receiving_2026_11_14.md) from exact cached Conda/scientific-wheel artifacts plus frozen PeptideMT/DepDigest/SMonitor source wheels. All 32 PeptideMT files match; pip check, 33 installed receiving assertions, seven actual availability guards and fresh provider-free replay pass. Intentional text-sentinel identity rejection starts the actual worker with zero model loads or predictions. Original runtime/source/assets and receipts stay intact. Live numerical qualification remains a concrete unexecuted three-score proposal; D59 is exhausted and no new inference allowance is granted here.

**Current D61 source implementation — 2026-11-14:** D61 accepts and implements the [configured functional-assessment API](assessment_execution_implementation_2026_11_14.md): inspectable method configuration separate from execution, explicit user adapters, complete occurrence/partial-output receiving and a source LightCPPgen installed-worker adapter. Profile version 1 and legacy AMP APIs remain compatible; opt-in version 2 adds native comparison operators and conditional output reasons. The final selected model-free suite passes 166 controls, including provider-free replay and artificial installed-worker preflight. No real model is loaded or scored; live installed-adapter qualification, typed quantities/residue outputs and other scientific providers remain separate. D60 and exhausted D59 calls are preserved.

**Current public assessment API review — 2026-11-13:** The investigator requests a deeper [assessment API versatility review](assessment_api_versatility_review_2026_11_13.md) beyond AMP/CPP. It supports a common functional-assessment entry and optional adapters, but revises the flat LightCPPgen-shaped signature toward inspectable configured methods with separate execution settings. Fourteen documentary scenarios expose multi-label/context/quantity/conditional-output and batching obligations; source review distinguishes current scalar receiving from unimplemented richer contracts, including strict-only threshold checks. Exact public names, types, profile evolution and implementation remain proposed. D60 and all accepted contracts remain intact; no models, code changes or new call allowances are introduced.

**Current D60 acceptance and CPP portfolio review — 2026-11-13:** D60 [accepts the exact received LightCPPgen classifier for experimental CPP assessment](lightcpp_experimental_acceptance_2026_11_13.md), retaining canonical-view chemistry/applicability limits and original refit/547, no-anomaly source/artifact/runtime conditions. It does not establish independent performance, calibrated uptake/delivery, selection or optimization utility. The investigator also requests a five-or-six-tool CPP ML portfolio; the [six-candidate review](cpp_ml_portfolio_review_2026_11_13.md) is a conditional planning basket including LightCPPgen. Additional model admissions/integrations and the public assessment API remain pending. No new model calls, environment/source changes or publication occur; D59 remains exhausted.

**Earlier admission/API review — 2026-11-13:** The [experimental-admission/API review](lightcpp_admission_api_proposal_2026_11_13.md) recommends narrowly admitting the exact LightCPPgen refit/547, no-anomaly classifier and separately discussing an additive assess(..., method=...) entry returning AssessmentSet. Both remain proposals. Source review distinguishes the CLI/optimization iteration policy from refit-multiplier training evaluation; published metrics are not inherited. Existing AMP APIs, chemistry limitations and D55-D59 evidence remain intact. This review runs no model or feature calculation, changes no production source or environment, and spends no predictions; D59 remains exhausted.

**Current D59 first real-output receiving:**

D59 completes [first real LightCPPgen output receiving](lightcpp_first_real_receiving_2026_11_13.md): one native score --no-anomaly batch, exactly three scalar predictions on the declared R8/R9/penetratin views, then import and engine-free replay of that same CSV with zero extra predictions. Original refit/547 selection, IDs, raw text and native float identities are preserved exactly; missing anomaly fields remain unavailable. Real host Ackredit capture records completed branches and survives provider-free replay. The three-call ledger is exhausted. This is finite technical receiving, not independent execution parity, scientific CPP acceptance or a public execution API. Raw/private data remain local; all previous evidence and source/environment identities are preserved. [Execution record](evidence/lightcpp_first_real_receiving_2026_11_13.json).

**Previous D58 saved-output receiving:** D58 delivers the [saved-LightCPPgen-CSV receiver](lightcpp_saved_receiving_2026_11_13.md) through the unchanged D54 family-extensible data contract. The additive import_lightcpp_assessments function preserves original text/fields, explicit occurrence IDs, typed views, partial/ambiguous/missing output and execution failures. All 154 selected source controls pass (32 new, 122 compatibility), as do lint/final formatting and the guarded executable documentation example. No model is loaded or run; a saved decoder is not a live execution API. Original source/evidence/environments remain preserved. A first three-score real-output receiving pilot and the earlier six-score independent-execution comparison are distinct unapproved proposals. [Source/check record](evidence/lightcpp_saved_receiving_2026_11_13.json).

**Previous D57 actual model loading:** D57 completes the [one-attempt LightCPPgen load-only preflight](lightcpp_load_preflight_2026_11_13.md) under Python 3.14.10, without warnings or source patches. The original mapping constructs ten CV Boosters plus one refit Booster. The unchanged native CLI selects refit_model and top-level best_iteration=547, despite the refit containing 601 trees; its twenty feature names match the native source. Forty-four metadata/identity assertions pass, with zero feature calculations or predictions. This receives exact-artifact loading, not native/consumer parity or scientific CPP acceptance. Original evidence, environments and concurrent work are preserved; the later six predictions remain unapproved. [Execution record](evidence/lightcpp_load_preflight_2026_11_13.json).

**Previous D56 passive artifact receiving:** D56 receives the [exact historical LightCPPgen artifact](lightcpp_artifact_receiving_2026_11_13.md) passively: pinned Git blob/size verified, original bytes and measured SHA-256 retained in separate ignored custody. A stdlib-only static scan finds eleven serialized tree texts with matching native feature-name order and saved num_threads=16. No objects were deserialized, scientific engines imported or predictions made. A concrete one-attempt, zero-prediction load-only preflight is proposed for review; it and the later six predictions remain unapproved. D55 source/environment evidence and historical custody are preserved. [Receiving record](evidence/lightcpp_artifact_receiving_2026_11_13.json).

**Previous D55 Python 3.14 outcome:** D55 commissions and completes the [source-only LightCPPgen Python 3.14 trial](lightcpp_py314_compatibility_2026_11_13.md). The pristine 20-feature route passes 38 named controls, ten invented native feature vectors, CLI help/input checks and dependency closure under Python 3.14.10, with no source patch. Exact environment/source identities and original evidence are retained locally. This receives the selected model-free route, not historical pickle compatibility, model predictions or scientific CPP acceptance. No weights, GPU, training, remote fork or publication; the later six predictions remain unapproved. [Execution record](evidence/lightcpp_py314_feasibility_2026_11_13.json).

**Earlier Python 3.14 feasibility discussion, 2026-11-12:** The [Python 3.14/fork assessment](lightcpp_cpu_qualification_plan_2026_11_12.md#python-314-compatibility-candidate) recommends a bounded source-only compatibility trial before selecting the long-term worker. Modern LightGBM explicitly lists 3.14; the old pinned recipe is not proof that the code requires 3.11. Preserve upstream science and keep 3.11 as a possible reference/fallback; use a provider fork only for diagnosed changes. This is a favorable recommendation, not an adopted route, fork/publication or engine/model execution commission. [Review record](evidence/lightcpp_py314_fork_assessment_2026_11_12.json).

**Earlier CPP qualification preparation:** The [LightCPPgen CPU qualification preparation](lightcpp_cpu_qualification_plan_2026_11_12.md) traces the historical artifact, finds the exact peptides 0.3.2 MIT/GPLv3 notice discrepancy and proposes a separate Python 3.11 native worker while keeping the PeptideMT host on 3.14. Stage A passive artifact/model-free worker receiving is concrete but unapproved; model loads and the later six predictions remain separate. No binaries, installations, model calls or GPU use occur. Existing D54 receiving proof is retained. [Source/status record](evidence/lightcpp_qualification_preparation_2026_11_12.json).

**Delivered D54 common assessment receiving:** D54 accepts the common semantic contract and commissions its data-only implementation. [Common assessment receiving](common_assessment_receiving_implementation_2026_11_12.md) now has an additive source API, portable native-shaped AMP/CPP profiles, original-value/occurrence retention, scoped findings and engine-free saved replay. All 122 selected controls pass (35 new, 87 existing), with repository lint/format checks. Legacy AMP behavior and original evidence remain intact. This qualifies source/artificial receiving, not a CPP model, installed artifact or scientific utility. [User guide](../docs/content/user/common_assessments.md) · [Source/test record](evidence/common_assessment_receiving_implementation_2026_11_12.json).

**Earlier common assessment proposal:** The [minimum common assessment contract](common_assessment_receiving_proposal_2026_11_12.md) is prepared for review using existing AMP and proposed CPP profiles. It separates shared detached receiving, native provider checks and function/plan interpretation, with per-output findings and explicit unknowns rather than a universal candidate grade. An additive route preserves existing AMP v1 readers/selectors. Ten artificial control scenarios and compatibility obligations are proposed, not implemented or executed; exact API/schema and later model qualification remain pending. [Proposal record](evidence/common_assessment_receiving_proposal_2026_11_12.json).

**Earlier CPP readiness review:** The [LightCPPgen readiness review](cpp_lightcpp_readiness_2026_11_12.md) verifies the native script/module and two table identities, identifies the minimal import closure and finds that existing AMP ResultSet/selectors cannot receive CPP scores unchanged. The later [family-extensibility clarification](functional_families.md#family-extensible-receiving) refines the proposal to a shared extensible receiving contract with thin provider-specific profiles and a separate isolated worker; exact schema/API, scientific admission, installation and live execution remain pending. Model bytes were not received, and no prediction or public post occurred. [Review record](evidence/cpp_lightcpp_readiness_2026_11_12.json).

**First-CPP proposal:** The investigator starts first-CPP preparation. The [bounded pilot proposal](cpp_first_pilot_proposal_2026_11_12.md) proposes native classification-score receiving on R8/R9/penetratin sequence views, preserving chemical/assay context and unsupported outcomes. LightCPPgen is the first readiness-review candidate; terms, actual assets, runtime and scientific/profile admission remain pending. This commissions no model installation/execution, new fitting/generation, molecular recipe or benchmark claim. The proposed six-prediction later comparison and resource ceilings are unapproved. Accepted AMP and MDM2 work remains intact. [Authority/source record](evidence/cpp_first_pilot_preparation_2026_11_12.json). Detailed host/source inventory remains local; historical custody and original scientific evidence are unchanged.

**Earlier PMI question sheet and CPP timing:** The investigator directs proceeding with the [finite PMI–MDM2 retrospective question sheet](mdm2_pmi_retrospective_question_2026_11_12.md) and asks when CPP work begins. The sheet is prepared for discussion; method, metrics, chemistry admission and execution remain pending. Recommend a bounded CPP assessment as the next preparation discussion, independent of BindingMT provider delivery. Existing CPP resources/cases and #37 provide context, not a qualified model or newly commissioned CPP case. Current accepted scientific evidence and 1YCR chemistry are preserved. [Authority/status record](evidence/d52_p4_pmi_question_cpp_sequence_2026_11_12.json). No new D-number, family/model admission or scientific execution follows.

**Earlier P4 cohort matrix:** The [P4 source-stratified eligibility matrix](mdm2_p4_cohort_eligibility_matrix_2026_11_12.md) separates fixed-length PMI/p53 and their truncations, retaining both targets, original aliases and unavailable outcomes. Its private derived view preserves all source relationships. Within-series quantitative and sensitivity questions are proposed for discussion, with no new cohort, molecular case, metric or predictor adopted. Current 1YCR chemistry, prior receiving and owner-team waits remain unchanged. [Authority/source record](evidence/d52_p4_t1a_cohort_matrix_2026_11_12.json). This is documentary progress, not a new D-number or scientific execution.

**Earlier P4 source correction:** The [P4 terminal-source addendum](mdm2_t1a_terminal_source_addendum_2026_11_12.md) corrects the earlier documentary assessment: Li 2010 P29 explicitly reports absent N-acetylation and C-amidation in its study peptides. Original T1a unassessed fields/receipts remain unchanged. These source observations do not qualify complete chemistry or change the accepted capped 1YCR analogue. P4 continues; no new receiver, predictor or molecular case is commissioned. [Source/authority record](evidence/d52_p4_t1a_terminal_declaration_2026_11_12.json). This is a source-review correction, not a new D-number or scientific execution.

**Earlier work: P4 experimental eligibility:** The investigator clarifies BindingMT is working on BindingSite/BindingInterface before providers and redirects PeptideMT to an independent front. The [first P4 experimental-eligibility review](mdm2_p4_experimental_eligibility_2026_11_12.md) starts the already planned source/assay gap ledger. Saved T1a fields distinguish the p53 17–28 competitor from the 15–29 immobilized tracer and the selected 17–29 structural analogue. No new molecular/assay cohort or independent benchmark is adopted. Provider work waits with BindingMT; existing C15/application and chemistry decisions are preserved. [Authority/source record](evidence/d52_p4_experimental_eligibility_2026_11_12.json). P1/P5 remain partial; no owner implementation, scientific rerun or new publication occurs.

**Earlier consumer direction and ownership:** The investigator directs proceeding with the proposed consumer direction and reaffirms that HADDOCK3/Boltz-2 integration belongs to BindingMT. PeptideMT prioritizes reviewed collective regional HADDOCK guidance and native Boltz pocket conditioning without additional forced-pocket steering, with their different information disclosed. This accepts the consumer design direction, not a completed numerical profile, provider implementation or execution. BindingMT owns translation/adapters and public operation delivery; MolSysMT owns preparation/maps. P1 remains partial. [Direction record](evidence/d52_mdm2_k_application_direction_2026_11_12.json). The next independent PeptideMT discussion is receptor structural/template information and flexibility. Original receipts, historical custody and owner work remain unchanged.

**Earlier P1-B application discussion:** The [native application review](mdm2_k_site_provider_translation_2026_11_12.md#native-translation-review-concrete-choices--2026-11-12) compares collective regional and conventional active-list HADDOCK options with native Boltz conditioning/steering. Static source inspection confirms per-active AIR generation, refusal of two passive-only partners, and Boltz distance/label conditioning even with force disabled. C15 remains the accepted annotation; application meanings, additional priors and numerical parameters remain proposed. Existing BindingMT #109/#110/#111 retain ownership; no provider implementation or execution is received. [Review record](evidence/d52_mdm2_k_native_site_review_2026_11_12.json).

**BindingMT consumer handoff — 2026-11-25.** The [case disposition](d52_bindingmt_consumer_case_disposition_2026_11_24.md)
addresses [PeptideMT #15](https://git.uibcdf.org/MolI/peptidemt/issues/15).
The C15 source addresses and saved 1YCR and artificial lineage evidence
were verified. The [synthetic P2 export](d52_bindingmt_p2_export_proposal_2026_11_24.md#independent-receiving-and-forgejo-handoff)
is jointly accepted for the three verified synthetic pairs. The next-case
[assessment](d52_bindingmt_consumer_case_disposition_2026_11_24.md#follow-up-after-joint-p2-acceptance)
proposes a finite P3 reporting case. The [P3 input and calculation proposal](d52_bindingmt_consumer_case_disposition_2026_11_24.md#p3-pilot-input-and-numerical-receiving-proposal)
checks a retained coordinate seed and chemical reference. It specifies the
two atom populations, the saved owner result and the expected reporting
partition. The [prepared pair](d52_bindingmt_consumer_case_disposition_2026_11_24.md#prepared-p3-pair-and-public-call-review)
passes MolSysMT's template and saved readback checks. The [local P3 reference and replay](d52_bindingmt_consumer_case_disposition_2026_11_24.md#p3-reference-calculation-and-saved-reporting)
verify both reporting views through the public PeptideMT call with
recalculation blocked. [BindingMT's independent receiving](d52_bindingmt_consumer_case_disposition_2026_11_24.md#p3-independent-receiving-and-local-delivery-candidate)
verified both saved calculations and the exact P3 source. P2 and P3 are
published on Forgejo main, with [joint acceptance for P3](d52_bindingmt_consumer_case_disposition_2026_11_24.md#joint-p3-acceptance)
on the saved BindingMT reference. The [November 25 receiving update](d52_bindingmt_consumer_case_disposition_2026_11_24.md#receptor-receiving-and-independent-first-p1-checks)
records joint acceptance of the first P1 export and its fixed-frame
comparison, and PeptideMT's receipt of MolSysMT's receptor-only 1YCR
carrier. K has a saved regional projection with complete membership
coverage. N has a separately checked receptor-only input. Both
effective request exports remain pending.

**Current P1-B: C15 annotation accepted:** The investigator directs proceeding with the recommended C15 annotation for K. [C15 and its explicit literature/1YCR ancestry](mdm2_k_site_proposal_2026_11_12.md) are now accepted on author chain A, including Gln72. C14 remains proposal history. This adopts a candidate receptor region, not fifteen mandatory contacts, a provider restraint or execution. [Provider-application options](mdm2_k_site_provider_translation_2026_11_12.md) identify stronger native semantics and the finite mapping/parameter decisions still open. P1-B application and the rest of P1 remain partial; N excludes C15/derived localization and both tests reserve reference peptide geometry for evaluation. [Authority/status record](evidence/d52_mdm2_k_C15_adoption_2026_11_12.json).

**Earlier P1-B site discussion proposal:** The investigator directs preparation of the next P1-B discussion sheet. The [MDM2 K-site proposal](mdm2_k_site_proposal_2026_11_12.md) recommends provisional C15 (an explicitly published C14 receptor annotation plus a separately justified Gln72 extension), with source/ancestry, alternatives and N exclusions. All 15 names/author addresses match T0's saved owner map and the original source hash; this is static identity inspection, not new geometry or prepared/provider receiving. Literature localization is explicitly reference-informed. Regional membership is not automatic all-active/all-contact provider input. The site, translations and remaining P1 policies remain unaccepted; no model, molecular calculation or public post occurs. [Source/status record](evidence/d52_mdm2_k_site_proposal_2026_11_12.json).

**BindingInterface final work-plan response published:** [PeptideMT contribution in BindingMT #112](https://github.com/uibcdf/bindingmt/issues/112#issuecomment-6838743888) supports planning closure and proposes concrete P receiving cases for staged chemistry, peptide numbering/modifications and complete-system contribution views. [Verified publication record](evidence/d52_binding_interface_plan_v4_reply_publication_2026_11_12.json). Profile agreement, implementation, real receiving and consumer adoption remain separate; the entry below retains its earlier assessment-only scope.

**BindingInterface work-plan revision-4 source-review baseline:** The investigator requests final-round feedback on [BindingMT work-plan revision 4](https://github.com/uibcdf/bindingmt/issues/112#issuecomment-6838157823). The [complete PeptideMT assessment](bindingmt_binding_interface_plan_v4_review_2026_11_12.md) reads `a3d8476`, its audit/record, TopoMT catalogue edition 2 and the published central review. It supports the native contacts then SASA/burial roadmap and identifies no new conceptual blocker. The scientific model remains design revision 2. Proposed P receiving cases cover native/full chemistry, peptide/source/group numbering after capping, and whole-system versus declared subset contribution views with unchanged occluders. These are consumer proposals, not new initial gates, APIs or execution authority. No new public reply or molecular/model calculation occurs. [Source/status record](evidence/d52_binding_interface_plan_v4_review_2026_11_12.json).

**BindingInterface revision-2 response published:** [PeptideMT feedback in BindingMT #112](https://github.com/uibcdf/bindingmt/issues/112#issuecomment-6834795711) recognizes incorporated requests and recommends bounded planning, with the latest owner-provided empty/contact/failure controls and a clarified persistence boundary. [Verified publication record](evidence/d52_binding_interface_v2_reply_publication_2026_11_12.json). Public-contract decisions, executed receiving and shared adoption remain separate. The review entry below describes its earlier assessment-only phase.

**BindingInterface revision-2 source-review baseline:** The investigator requests assessment of [BindingInterface revision 2](https://github.com/uibcdf/bindingmt/issues/112#issuecomment-6834362774). The [complete consumer review](bindingmt_binding_interface_design_v2_review_2026_11_12.md) reads the full `5aa21b1` design/owning record and selected pinned owner APIs. Previous requests are incorporated: analysis-level outcomes, public assurances/facts matrix, concrete PISA footprint and independent K/N/chemistry/comparison profiles. No new PeptideMT conceptual blocker is identified for preparing a bounded plan; finite first-profile owner decisions and actual receiving remain required. Suggested refinements clarify the data-only match argument and add a valid-empty-contact-group control. No new schema/API, scientific input/run or public reply is accepted/executed. [Source/status record](evidence/d52_binding_interface_v2_review_2026_11_12.json).

**BindingInterface consumer response published:** [PeptideMT feedback in BindingMT #112](https://github.com/uibcdf/bindingmt/issues/112#issuecomment-6817091832) supports the design and bounded consumer profiles, incorporates the new TopoMT/PharmacophoreMT follow-ups and distinguishes completed-zero PISA evidence from unknown/failure. [Verified publication record](evidence/d52_binding_interface_reply_publication_2026_11_12.json). Source/schema agreement, actual integration and scientific receiving remain separate. The source-review entry below describes its earlier review-only phase.

**BindingInterface source-review baseline:** The investigator requests assessment of [BindingMT's first BindingInterface design](https://github.com/uibcdf/bindingmt/issues/112#issuecomment-6816657863). The [complete consumer review](bindingmt_binding_interface_design_review_2026_11_12.md) of `204f812` finds the direction favorable and all three PeptideMT requests incorporated at design level. Remaining work is the minimal public profile, finite owner facts/checks and actual saved-data receiving; proposed consumer specifications cover K/N information, chemical lineage and pose comparisons. This is review advice, not a frozen class/schema, qualified API or scientific decision. No new comment or scientific run is published/executed. [Source/status record](evidence/d52_binding_interface_design_review_2026_11_12.json).

**Revision-2 consumer response published:** [PeptideMT feedback in BindingMT #111](https://github.com/uibcdf/bindingmt/issues/111#issuecomment-6814181022) recognizes the four concerns as incorporated in the audited design and recommends bounded implementation/receiving. [Readback record](evidence/d52_binding_site_v2_reply_publication_2026_11_11.json). Profile agreements and actual qualification remain separate; no exact MDM2 site or scientific run is selected.

**Current BindingSite design review:** [Audited revision 2 at `c299cd5`](bindingmt_binding_site_design_v2_review_2026_11_11.md) incorporates the four PeptideMT requests in the design, adds concrete handoffs/records and separates definition from structural realizations. No proposed API is implemented or qualified by these examples. Remaining work is owner agreement on exercised profiles, our permitted-input specification and bounded receiving; MDM2 P1-B stays open.

**PeptideMT response to TopoMT published:** [Contribution in BindingMT #112](https://github.com/uibcdf/bindingmt/issues/112#issuecomment-6813153779) supports composition and adds concrete consumer cases for information scope, chemical lineage and comparisons. [Readback record](evidence/d52_topomt_interface_reply_publication_2026_11_11.json). The cases remain proposals; no new class, qualified molecular route or scientific execution is implied.

**BindingInterface owner discussion published:** [BindingMT #112](https://github.com/uibcdf/bindingmt/issues/112), originating in PeptideMT, asks for a joint discussion with TopoMT on distinct site/interface concepts, participant profiles and whether a new domain object is justified. [Verified record](evidence/d52_binding_interface_issue_2026_11_11.json). It is a discussion request, not object/API acceptance or an implementation prerequisite for the first BindingSite core.

**Site/interface relationship under discussion:** The investigator asks how BindingSite and Interface differ and who should own them. The [site/interface analysis](binding_site_consensus_review_2026_11_11.md#bindingsite-and-interface--distinct-concepts-and-composition) recommends distinct concepts linked by explicit references and footprint views, preserving TopoMT's accepted association/realization contract. BindingMT composes those results for binding questions; a separate BindingInterface result is conditional on a concrete additional contract, not an automatic new generic class. No API/schema, ownership transfer, MDM2 site or implementation is accepted; no public post or scientific execution is performed.

**PeptideMT consumer feedback published:** [Contribution to BindingMT #111](https://github.com/uibcdf/bindingmt/issues/111#issuecomment-6811981030), explicitly attributed to PeptideMT development. [Publication receipt](evidence/d52_bindingmt_site_feedback_publication_2026_11_11.json). The review supports the design direction with scoped clarification requests; owner delivery/adoption and our exact MDM2 site remain pending.

**BindingMT design available for review:** [Consumer assessment of published `0ab5102`](bindingmt_binding_site_design_review_2026_11_11.md) supports the proposed architecture/stages, with concrete API/context/consumer clarifications. The complete linked design was reread after #111's header update. It remains a design proposal; neither API receiving nor scientific/site-choice acceptance follows.

**Binding-site owner request published:** [BindingMT #111](https://github.com/uibcdf/bindingmt/issues/111) requests the shared catalogue and reusable public contract/API, with owner review and MolSysSuite adoption. [Publication record](evidence/d52_binding_site_catalogue_issue_2026_11_11.json). This is an implementation request, not a delivered API or completed consensus; our exact MDM2 site remains open.

**Current P1-B review:** The investigator requests a community/component review and a clear `site_by_*` catalogue. The [binding-site consensus review](binding_site_consensus_review_2026_11_11.md) proposes typed atom/residue/group and geometric views, with definition/provenance and protocol application kept explicit. Catalogue/API names, a shared contract and the exact MDM2 site remain proposals. P1-B stays open; accepted K-then-N ordering is preserved. No geometry/model execution, owner implementation or new publication is performed.

**P1 in progress:** The investigator begins P1 and explicitly chooses two separate scientific tests: K with the site supplied first, then N without supplied site information. The [P1 information ledger](d52_p1_information_contract_2026_11_11.md) records the accepted P1-A decision. P1 remains partial: exact site source/list/granularity, templates/forcing/flexibility, starts, MSAs and between-test controls are pending. Next is P1-B, defining the site information for K. Neither two-test sequencing nor this documentary review supplies execution budgets or a blind-benchmark claim.

**Current stepwise work plan:** [D52 continuation P1–P10](d52_continuation_plan_2026_11_11.md). First discuss permitted information, then the completion and evaluation contracts; source/admissibility review can advance while owner teams work. Receive chemistry/HADDOCK3/Boltz-2 separately. P1-A accepts K with the site supplied before N without it; exact site and other information fields remain pending, and later implementation/model/GPU stages retain their own agreements.

**Current owner handoff:** [BindingMT rename/scope #108](https://github.com/uibcdf/dockingmt/issues/108) now has [explicit maintainer acceptance](https://github.com/uibcdf/dockingmt/issues/108#issuecomment-6806848616), with the transition in progress. [HADDOCK3 #109](https://github.com/uibcdf/dockingmt/issues/109) and [Boltz-2 #110](https://github.com/uibcdf/dockingmt/issues/110) remain open proposals without comments in this snapshot. Provider implementations, exact public APIs and scientific execution are not received by the rename. Historical publication/triage records retain their original dates.

**Selected first provider pair:** [HADDOCK3/Boltz-2 placement and public-operation proposal](haddock3_boltz2_placement_proposal_2026_11_11.md). The investigator agrees to the pair for preparation. DockingMT ownership of distinct docking/complex-prediction operations is proposed; public API and owner implementation remain to be discussed.

**Accepted D52 representation direction:** [provider-native predictions toward a full-chemistry endpoint](mdm2_pose_provider_discussion_2026_11_11.md#accepted-provider-inclusive-chemistry-direction--2026-11-11). Partial native chemistry is not a provider exclusion criterion. Preserve predictions and their limitations, then receive traceable chemical completion and suitable refinement/assessment of the complete system. Concrete providers and execution remain to be agreed.

**Scientific-model integration architecture:** [retrieved MolI/MolSysSuite decisions and ownership discussion](scientific_model_integration_architecture_review_2026_11_11.md). MolI #84 already accepts distributed responsibilities and shared technical contracts, with different results for folding, complex prediction, binder design and ensemble sampling. Exact adapters remain owner work; no new component or execution is commissioned.

**Point 2 discussion report:** [fixed-sequence poses, provider contracts and bounded pilot choices](mdm2_pose_provider_discussion_2026_11_11.md). The investigator requests documentary discussion while point 1 waits for the MolSysMT team. HADDOCK3 and Boltz-2 are selected for preparation; the accepted staged-chemistry direction now guides representation; exact conversions, prior information, runtime fit and resource/sampling decisions precede execution. No engine implementation or scientific qualification is received by that selection.

**Point 1 waiting for its owner team:** [fixed 1YCR state/stereo hypothesis and actual intermediate](mdm2_1ycr_state_stereo_preparation_2026_11_11.md). The investigator adopts the residue/stereo baseline and explicit OXT removal/new-N analogue. Three CCD stereo references and one real-source receptor-capped intermediate are received; full peptide caps, chemistry and H completion remain pending owner composition. The original reference is unchanged. The investigator leaves implementation to the MolSysMT team; PeptideMT waits for its delivery before consumer receiving. Point 2 now has the separate discussion report above; provider/model execution stays held.

**Public resource catalogue updated:** [twenty-one new binder/peptide resource
cards](target_binder_resource_cards.md) and their [catalogue navigation reply](https://github.com/uibcdf/peptidemt/discussions/9#discussioncomment-19534961)
are published. Older threads and accepted scientific scopes remain unchanged;
source files and private evidence retain their separate publication boundaries.

**Current destination continuation:** start with the
[updated migration checkpoint](migration_checkpoint_2026_11_10.md) and
[destination receiving/link classification](destination_receiving_2026_11_10.md).
The active `peptidemt-development` worktree is separate from historical custody.
All 837 unresolved links are classified; none affects the examined active
imports/critical artifacts. The named development environment is received for
the selected uses, while OpenCASTp/global-profile and old native environments
remain partial. Detailed host/network inventories are local only.

**Current D52 preparation:** the
[infrastructure and complex-prediction comparison](complex_prediction_infrastructure_review_2026_11_10.md)
distinguishes measured 2080 Ti resources, unreceived cluster nodes and planned
Blackwell cards. The [1YCR molecular/provider proposal](mdm2_1ycr_preparation_proposal_2026_11_10.md)
records existing MolSysMT contracts, current owner issues, scientific choices
and conditional pilots. The later point-1 hypothesis/technical receiving above
is separately commissioned; this broad method survey remains documentary.
Engine/weight acquisition, model execution and GPU use remain unauthorized. The [Boltz-2/High-PepBinder Turing clarification](boltz2_pepbinder_turing_review_2026_11_10.md)
adds the investigator-requested present-GPU feasibility distinction and the
separate sequence-generator source review.

Additional named candidates: the [requested binder-model shortlist](binder_model_shortlist_2026_11_10.md) separates
backbone generation, inverse folding, complex prediction and antibody design;
it prioritizes conditional present-GPU receiving without asserting 11 GiB fit.

The [peptide-specialist shortlist](peptide_specialist_shortlist_2026_11_10.md) adds sequence-only, sequence/structure,
macrocyclic and multiobjective methods with primary evidence, source pins and
explicit 11 GiB/resource/access unknowns. PepGLAD's fixed-sequence conformation
route is a separate possible DockingMT profile; no such provider is qualified.

The [source transfer instructions](migration_transfer.md),
[source-host feasibility](mdm2_node_feasibility.md) and earlier
[input-profile preparation](mdm2_input_profile_preparation.md) retain their dated
scope. The private ZIP/bundles/overlays preserve material beyond GitHub.
Earlier host measurements never qualify this destination or planned upgrades.

Earlier preparation: the [BindCraft–MDM2 source review](bindcraft_mdm2_source_review_2026_11_10.md)
now receives the actual ACS supplement and NLM article text, preserving specimen,
endpoint and reproducibility limits. The [fixed-peptide pose-pilot proposal](mdm2_comparative_pilot_proposal.md)
separates known-reference structural evaluation from the unresolved experimental
affinity arm and later generation. It remains proposed; no model or molecular
execution, chemical recipe or new geometric criterion is accepted by preparing it.

Current scientific discussion: [protein–peptide docking and binder-design
alternatives](peptide_protein_binding_survey_2026_11_10.md), requested on
2026-11-10 before starting docking. It compares classical docking, cofolding
and generators, including the directly relevant short-peptide BindCraft/MDM2
study. Recommendations and T1b remain unaccepted; no new engine or chemistry
has run. Prior qualified cases retain their exact scopes.

Current target-directed work: [D52 preparation](target_directed_demonstrator.md),
[experimental evidence/provider review](target_directed_evidence_review.md) and
[retained T1a reported-evidence proposal](mdm2_t1a_proposal.md). The review identifies
existing owner tools and a finite historical source; the data-only receiving
does not qualify a predictive peptide evaluator. D53's [approved T1a work](mdm2_t1a_work_order.md)
now has [actual receiving/replay qualification](mdm2_t1a_qualification.md):
22 artificial tests, one source receiving and a fresh saved-data inspection.
The original proposal is retained as reviewed history. Preserve the [completed T0 scope](mdm2_t0_qualification.md).
The [bounded evaluation-method review](target_directed_method_review.md) records
current candidate-source, chemistry, licensing and validation limits separately
from the unchanged T1a proposal; no docking/model execution is qualified by it.
The [2026-11-09 provider refresh](target_directed_evidence_review.md#provider-refresh-on-2026-11-09)
records new DockingMT reference evidence, the still-bounded MolSysMT contracts
and current source availability. The subsequent D53 approval supersedes T1a's
earlier review hold for the bounded data-only work.

The next [T1b molecular-admission proposal](mdm2_t1b_proposal.md), 2026-11-10,
defines a bounded source/chemistry eligibility step and the later pose/affinity
questions. It remains proposed. MolSysMT has acknowledged #685 into its backlog;
no delivered capped/stereochemical factory or qualified DockingMT peptide profile
is inferred. No new method or molecular case has been executed.

The dated [2026-11-04 scientific software audit](audit_2026_11_04.md) records the
HydrAMP/integration assessment and its limits. The subsequent
[PeptideMT-focused audit](peptidemt_scientific_audit_2026_11_04.md) maps the
library's primary scientific goals to implemented capabilities, evidence gaps
and prioritized improvements under [#33](https://github.com/uibcdf/peptidemt/issues/33).
The investigator has now commissioned the reviewed plan's first implementation
cycle. The earlier audit recommendations retain their stated scientific limits.
Audit revision 2 adds controlled API probes, a quantitative saved-pool analysis
and a confirmed malformed-receipt diagnostic defect under
[#34](https://github.com/uibcdf/peptidemt/issues/34), without executing models.
The [continuation plan](continuation_plan_2026_11_04.md) combines the audit's
priorities with resumed artificial analogue work and full HydrAMP modernization.
Plan revision 2 defines a bounded first cycle, actual dependencies and a separate
PeptideMT redesign-workflow milestone after provider qualification.
Current first-cycle outcomes are the [artificial A1 candidate](hydramp_analogue_A1.md),
[worked AMP report](amp_worked_report_2026_11_04.md),
[comparison proposal](amp_comparison_brief_2026_11_04.md) and
[analogue receiving brief](hydramp_analogue_receiving_brief.md). The receipt
diagnostic fix is delivered locally under #34. Real A2 and new consumer scientific
execution remain separately reviewed; the original pause record is historical.
The [executed analogue A2 comparison](hydramp_analogue_A2.md) consumes its separately
approved 42-evaluation CPU budget. Tokens, joint improvement decisions, ordered
results and repeats agree; the unchanged probability diagnostic fails. Saved
analysis additionally exposes standalone AMP comparisons sensitive to batch
context near ties. D44 now [accepts the exact dev5 route for experimental analogue
proposals](hydramp_dev5_acceptance.md), preserving those limitations. The
[consumer redesign contract](hydramp_redesign_work_order.md) is now approved
under D45. Its [implemented R1/R2 outcome](hydramp_redesign_implementation.md)
adds data-only receiving, an owner codec and an isolated analogue route with
259 source/101 installed tests and 21 artificial network evaluations. The
[real R3 case](hydramp_redesign_R3_qualification.md) now executes its separately
authorized 27 evaluations once with exact receiving/replay. One candidate improves
native HydrAMP scores but scores worse than its parent under Macrel. Technical
receiving passes; scientific usefulness remains unqualified and the allowance
is exhausted. Eight model-free operator guards preserve authority and budgets.
The subsequent [scientific comparison protocol](hydramp_scientific_comparison_protocol.md)
is a review proposal under HydrAMP #3 / PeptideMT #32: data/exposure/chemistry
qualification first, then separately reviewed fixed-input and analogue pilots.
Its proposed endpoints, similarity policy and sample sizes are unapproved;
no independent cohort, equivalence margin or fresh model budget is asserted.
The [preparation receipt](evidence/hydramp_scientific_comparison_protocol.json)
records source inspection, the finite MolSysMT probe and remaining review gates.
The subsequent [C0 data audit](hydramp_C0_data_audit.md) verifies thirteen
archive/starter file identities and exact source-pool overlaps. Deep_AMP's
thirty functional designs exceed the current 25-residue route; the original
HydrAMP measured panel retains its documented C-terminal amide annotation and
requires a reviewed chemical-entity/model-view relation. No independent cohort,
changed admission rule or new model execution is qualified.
The investigator now approves the finite historical chemistry/model-view
relation and ATCC 25922 scope under D46. The current
[model-free work order](hydramp_historical_work_order.md) records that authority,
data obligations and controlled-fixture design. The investigator subsequently
commissions its [data-only implementation](hydramp_historical_data.md): 38
controlled tests and actual receiving/autonomous saved replay pass, with zero
native model inputs/calls. Model work remains separately uncommissioned.
The [proposal v1](hydramp_historical_view_proposal.md)
retains its pre-approval bytes. All 42 observations and repeated values remain
separate; the D46 receiver makes no class-label or independent-case claim. General admission
and exhausted model allowances remain unchanged; C0 is still partial.
The subsequent [endpoint review](hydramp_historical_endpoint_review.md) traces
the complete published MIC aggregate to logged molar GRAMPA values, exposing a
unit discrepancy with the article's training description. Its distinct
historical reported-activity endpoint and paired ROC-AUC policy are now approved
under D47. The [implemented comparator](hydramp_historical_evaluation.md) retains
42 observations, uses 38 stable groups (12 active / 26 inactive) for the primary
summary, and reports both shared-class scenarios for the ambiguous group.
32 artificial-score tests plus the reporting check pass; guarded actual-source
preparation and synthetic saved replay also pass. These are statistical controls,
not model performance. The proposal keeps its exact pre-approval bytes. Native
inputs/model calls remain separately uncommissioned; no mass/unit conversion or
receiver/source-label change occurs.

The next [real-score receiving and execution work order](hydramp_historical_real_work_order.md)
is now prepared for review. Static source/artifact/metadata checks identify the
exact original and dev6 routes; the modern public API necessarily computes AMP
and MIC together. The proposal uses MIC as its sole scientific endpoint, with
39-row primary/repeat contexts and fixed 20+19-row batch diagnostics, totaling
12 proposed neural evaluations. No model is imported/loaded/run and no native
input or learned-score receiver is implemented by this preparation. Contract
implementation and later exact host/call authorization remain separate gates.

The [D48/D49 implementation checkpoint](hydramp_historical_real_implementation.md)
contains separate learned/control receiving, guarded native composition and
exclusive attempt accounting. Preserve the original D48 startup failure and
successful modern encoding. Under the investigator's D49
[standing execution delegation](evidence/shared_host_execution_delegation.json),
two bounded original-only attempts diagnose isolated-site startup metadata and
then qualify the original codec. The paired owner-produced values agree for
all 39 groups; their native int32/int64 representations remain distinct. The
data-only plan froze both inputs and current code with zero neural evaluations.
Routine bounded continuation within the approved scope uses recorded D49
authority without another per-run permission round; scientific contracts persist.

The subsequent [fixed real comparison](hydramp_historical_real_comparison.md)
now completes in twelve charged evaluations. Primary ROC-AUC is 0.653846 for
both versions; all 741 pair relations across the 39 groups agree despite small
FP32 score differences. Repeats match exactly. Splitting batches changes four
original values by at most 1.19209e-7, without rank/AUC changes; modern values
remain identical. Model-free replay and cache-tamper rejection pass. This is
finite MIC-head agreement on a selected historical panel, with unresolved
training/selection exposure and chemistry/assay limits, not general equivalence,
independent validation, generation validation or new scientific acceptance.

The [external-data gap review](hydramp_external_data_readiness.md) now identifies
a concrete later-source candidate: 35 sequence-view-compatible AMP-Diffusion
peptides, with zero full-string overlap against the thirteen retained corpora.
Their E. coli data use ATCC 11775 and µM, with incomplete chemistry/assay
metadata; none supplies the unchanged ATCC 25922 endpoint. AMPSphere also
requires a different assay/selection interpretation. No independent cohort,
new endpoint, labels or model execution is qualified by this model-free audit.
Primary-table verification and a reviewed external-assay question precede any
later cohort; current C0 remains partial. Product review remains separate.

The [current independent-product review](hydramp_product_readiness_20261105.md)
now verifies nine dev6 runtime modules against the wheel/installed profile,
maps sixteen public exports and preserves the original implementation/licence.
Owner documentation now distinguishes current capabilities from dev3 history.
That review changes no runtime or packaging bytes. The subsequent consolidation
below supplies a source/package baseline; an independent result/workflow contract
remains product work under HydrAMP #4. No new scientific acceptance or public
installer is claimed.

The [consolidated baseline](hydramp_product_baseline.md) is now locally committed
on an isolated owner branch as private dev7, preserving all nine dev6 runtime modules.
Directory/source-archive builds produce an identical wheel; a fresh controlled
installation without PeptideMT passes seventeen codec-only checks with zero
neural evaluations. Package presentation/profile/source artifacts are bound
to exact hashes. Historical private receipts stay outside the committed source.
The separately authorized local commit is
`a77baff9de97e8ab4ae101b9b0c79122dea22ce3`; its tree matches the reviewed preparation
exactly. There is no push or release.

The later [clean public-dependency installation](hydramp_public_installation.md)
retrieves and hash-verifies all seventeen locked base/test wheels, then installs
them offline with the private dev7 wheel in a fresh Linux/Python 3.14 environment.
Native dependency checking passes for eighteen distributions; seventeen installed
codec-only tests pass with zero neural evaluations or learned-asset reads.
Public HydrAMP distribution, clean public build-toolchain qualification and
other platforms remain separate. Independent result/provenance design under
#4/#32 remains the next product question, not an already accepted new API.

The investigator now approves the
[independent generation-result contract](hydramp_result_contract.md) under D50.
Its [isolated implementation](hydramp_generation_result_implementation.md)
adds owner profile/save/read, a light vocabulary/import boundary and explicit
optional Recorda/Ackredit adapters in private dev8. The initial 47 source
controls pass across the retained run/retry and five actual SDK controls pass.
The resumed qualification now passes all 52 final source controls, 52 exact
installed-wheel controls and five actual SDK controls with zero neural evaluations.
The wheel reproduces from its sdist; all fourteen installed runtime modules and
native dependency closure verify. Private dev8 source is consolidated by separately authorized local commit
`6a3ff905635a4bd744854cd540f8513916aa99f0`; the
[commit receipt](evidence/hydramp_dev8_local_commit.json) verifies the reviewed
21-path tree and clean owner worktree. The [final source review](hydramp_dev8_source_review.md)
corrects the stale owner product map and documents the unchecked direct dataclass
constructor. Scientific acceptance and all broader work retain their scope;
no push, merge or publication occurs.

The subsequent [constructor-invariant correction](hydramp_result_invariants.md)
now qualifies private dev9 on a separate uncommitted branch: 73 source and 73
exact installed checks, five actual SDK controls and actual dev8-archive cold
reading pass. Direct construction/replacement enforce the same schema and
immutable snapshots; the clean dev8 commit and all accepted resources remain
preserved. No new model execution, Git action or scientific acceptance follows.

The [final dev9 source review](hydramp_dev9_source_review.md) now prepares the
exact twelve-path local commit without further source changes or qualification
runs. Separately, [the MDM2 structural-reference proposal](target_case_mdm2_reference_proposal.md)
completes the bounded target-case feasibility analysis under #33. It recommends
an investigator decision on a narrow reference-preparation stage; target-aware
design, peptide docking and biological effectiveness remain unqualified.

The [concrete MDM2 T0 order](mdm2_t0_work_order.md) now specifies a proposed
observed-atom reference, receptor-fitted geometry controls, explicit numerical
criteria, source-profile admission and resource bounds. D51 now approves this finite
implementation/execution scope; profile/source admission and actual results
remain separate gates. See the [authorization](evidence/mdm2_t0_authorization.json).
The D50 lightweight reserve exception is not silently transferred to this case.
The [T0 qualification](mdm2_t0_qualification.md) now passes exact isolated
profile/source receiving, 29 real three-view geometry checks, saved inspection
and 15 selected artificial/process regression tests. The
[earlier checkpoint](mdm2_t0_implementation.md) retains the interrupted attempts.
The current scoped host reserve/task RSS stop is 4/2 GiB; neither T1 prediction
nor biological utility follows from this one-reference geometry result.

D52 now commissions the [target-directed demonstrator preparation](target_directed_demonstrator.md):
experimental evidence, provider capabilities and a reviewable concrete T1 study,
with no automatic model/chemistry/generation approval.

For implemented W1 tools, see [sequence inputs, saved results and selection](w1_core.md).
The core works without Macrel. The [W2 native boundary](w2_macrel.md) uses
in-memory inputs and MolSysMT transport. The [W3 assessment](w3_assessment.md)
records the actual native execution, exact comparisons, limits and saved replay.
The [acceptance record](increment_1_review.md) records the investigator
disposition and bounded bundle under D37. Central #152 receiving is complete.
FASTA ingestion now delegates to MolSysMT's source-preserving development API;
in-memory inputs and saved-result replay remain independent of that provider.
The [W3 preparation](w3_qualification.md) records candidate bytes, upstream
fixtures, optional scientific attribution and proposed host execution bounds.

The [nonexclusive generative-resource survey](generative_resource_survey.md)
extends the inventory beyond HydrAMP/PLUM, including AMP, CPP/ACP, chemistry and
search resources. It records inspected source/asset/runtime limits and proposed
qualification priorities; it does not commission all listed integrations.
The [scientific-resource catalogue](tools_catalog.md) records the implemented
organization: three resource-type categories, one discussion per resource and
independent family/role labels. All nineteen discussions are retained; fourteen
cards are labelled and five indexes provide filtered navigation. The
[reorganization receipt](evidence/discussion_reorganization.json) verifies retained
identities, unchanged card texts and thirteen actual search views. The investigator
has completed the category configuration; API-verified names/slugs, renamed forms
and corrected index filters are recorded in the
[configuration closeout](evidence/discussion_category_closeout.json).
The investigator has confirmed visual form validation; optional index pinning
remains unverified. For curation, start with the catalogue's
[routing rules](tools_catalog.md#where-each-conversation-belongs) and
[label vocabulary](tools_catalog.md#labels-and-reviewed-scope).
The first [AMP resource cards](amp_resource_cards.md) reuse existing exact
evidence. The [bounded CPP survey](cpp_resource_survey.md) adds source-pinned
generation, classification, uptake/escape and data resources with explicit
receiving limits; it introduces no scientific execution or new dependencies.
Their fourteen resource conversations are published and linked from the existing
family/data indexes; [publication evidence](evidence/resource_card_discussions.json)
retains the exact card and index body hashes.

The 2026-11-03 [OmegAMP follow-up](omegamp_review.md) reuses its existing resource
conversation. The [peptide-design challenge watchlist](peptide_design_challenges.md)
adds AMP Challenge 2027 as a future participation-review opportunity under the
existing Datasets and Benchmarks index. Source intake changes no scientific
commission or execution authority.

The [increment-2 qualification/disposition](archive/qualify_hydramp_increment_2.md)
is resolved under D41: the [exact modern HydrAMP resource is accepted for
experimental AMP generation](hydramp_dev3_acceptance.md). Future consumer work
is owned in [#32](https://github.com/uibcdf/peptidemt/issues/32) and its
[active record](pending_proposals/hydramp_scientific_followup.md). Earlier
preparation checkpoints below remain historical. The [H0–H1 review](hydramp_environment_review.md)
now records a successful locked isolated installation and guarded native imports,
with eight explicit native metadata discrepancies from the official starter's
inference profile. The investigator-authorized local fork packaging now reduces
those to three modlAMP-only discrepancies, with an unchanged scientific source
tree and successful isolated build/install/import checks. Its local, uncommitted
state and producer evidence are recorded in the
[handoff](evidence/hydramp_fork_packaging.json). That packaging milestone loaded
no model; its deployment-profile limitations are preserved. The subsequent
checkpoint comparison received separate bundle/use and host/call authorization.
The investigator now commissions a native PyTorch inference port under D39.
The [port review](hydramp_pytorch_review.md) records the separate local worktree,
isolated Python 3.14 CPU candidate and synthetic mathematical checks. Real
checkpoint probability fidelity and full native-result/consumer integration remain pending.
The [real-checkpoint comparison](hydramp_pytorch_comparison.md) now records six
authorized evaluations within the 4 GB task budget, peaking around 0.5 GiB RAM.
PCA, exact tokens/strings and native heads pass on twelve rows; decoder
probabilities fail the unchanged tolerance. No automatic retry or scientific
acceptance follows; decoder localization and full integration remain pending.
The [decoder intermediate diagnostic](hydramp_decoder_trace.md) has completed
two approved forwards: instrumentation leaves both endpoints bitwise unchanged,
and the earliest observed numerical difference is already in the GRU. A separate
[joint-product GRU candidate](hydramp_gru_candidate.md) passed twenty-nine
artificial-weight tests but failed its separately approved real forward too.
The [independent NumPy/float64 reference](hydramp_numeric_reference.md) completed
its separately approved two-forward diagnostic on 2026-11-02. Both formulations
agree to approximately 4e-14 in probabilities; native and port float32 errors
against that reference are similar and all 300 tokens match. The later D40 decision accepts the observed deviation only on these twelve
inputs for continued dev0 qualification; no threshold is relaxed and the complete
generator is not qualified.
The [limited acceptance record](hydramp_behavioral_acceptance.md) adds
unchanged saved-score ordering and four bitwise-matched raw RNG fixtures, plus
the remaining prospective qualification cases. D40 accepts its finite-fixture
disposition; broader scientific acceptance and fresh model execution remain pending.
A separate [generation candidate](hydramp_generation_preparation.md), dev2 built
on dev0, now composes sampling, numeric PCA, original-token scoring and native
result views. Its exact installed wheel passes 74 artificial tests. The descriptor
provider is explicit and unqualified in Python 3.14; real execution and complete
PeptideMT integration remain pending.
The [original-resource inventory](hydramp_upstream_test_resources.md) identifies
published data, saved results and evaluation notebooks for candidate regression
fixtures, with method/configuration and training-scope limits explicit.
The [full native/modern comparison](hydramp_full_comparison.md) executed its
separately approved 22 network evaluations on 2026-11-03. All 900 tokens, 36
paired strings/occurrence indices and five descriptors match; head scores pass
and same-seed returns repeat exactly. The strict internal probability criterion
remains failed (58/18900), with no tolerance change. This covers twenty distinct
latent inputs, not global equivalence or accepted dev3/H0–H4 receiving. Modern
public calls were faster in this observation, but whole-worker time was longer;
source, environments, full evidence and exhausted-call limits are preserved.
The later [confidence expansion proposal](hydramp_behavioral_acceptance.md#proposed-confidence-campaign-after-the-dev3-comparison--2026-11-03)
recommended broader paired coverage and batch/decision-sensitive checks before
wider port acceptance. Its candidate fixture/budget were initially unapproved;
the investigator then commissioned preparation. The
[prepared confidence campaign](hydramp_confidence_campaign.md) fixes the inputs
and proposed 132-forward budget, with 31 artificial checks and exact model-free
raw-input agreement across the two retained NumPy versions. The investigator
subsequently approved that exact budget, now executed once: all public batch
sequence/order/descriptor views and 7,700 token positions agree, but global AMP
pair relations have one reversal, two split ties and seven new ties near score 1.
The numerical and global observable diagnostics remain FAIL; no actual public
batch return order changed. The allowance is exhausted; broader acceptance and
consumer qualification remain pending. See the campaign's executed outcome.
The [ranking relevance review](hydramp_rank_relevance.md) inspects every saved
global AMP-only cutoff: seven k values replace one occurrence, with a maximum
two-position rank displacement. These are hypothetical HydrAMP-AMP rankings;
the unchanged PeptideMT selectors use Macrel AMP/hemolysis fields. Eighteen
guarded artificial checks pass and no model runs. A bounded dev3 fixture-deviation
disposition for continuing consumer qualification is proposed, not yet accepted.
The investigator then requests causal explanation and explicitly commissions
reporting in the owned fork, preserving demonstrated modern numerical improvements.
The [AMP numerical investigation](hydramp_amp_numerics.md) is owned by HydrAMP #1
after Issues were enabled. Artificial constant probes and independent FP64/
80-digit references identify different sigmoid kernels and a legacy monotonicity
artifact; modern is more accurate on much of this fixed operator sample. The approved
36-forward trace has now completed with bitwise endpoint reproduction: switching
only the final sigmoid reproduces all ten changed AMP relations. It corrects one
native reversal and splits two ties, but creates seven ties; whole-head precision
and biological superiority remain unestablished. The exact allowance is spent.
The [full AMP-head FP64 reference](hydramp_amp_reference.md) subsequently
completed its separately approved 24 forwards in 3.75 s / 81.3 MiB sampled worker
RSS. Modern has lower maximum/mean/RMS error at all nontrivial recorded stages
on these retained inputs; AMP is closer in 91 cases, original in 58, with 43 ties.
The two FP64 layouts agree bitwise. Seven modern rank ties remain; no general
equivalence, biological superiority, scientific acceptance or H0–H4 receiving
follows. Both exact allowances are now spent.
The [58-case saved-error attribution](hydramp_amp_error_attribution.md) now
distinguishes 39 native-closer logits, 12 modern-closer logits and 7 identical logits
among native AMP wins. Native/modern match the full-head FP64 cast to float32
in 48/47 cases. This refines the numerical assessment without new model/activation
evaluation or scientific acceptance.

The [finite activation attribution](hydramp_amp_activation_attribution.md)
now explains upstream/activation error, compensation and the seven new ties.
Modern aggregate improvements are preserved; no precision change or scientific
acceptance is inferred. The [private data receiver](hydramp_receiving_preparation.md)
passes exact replay of 272 retained occurrences. The
[prepared integrated H3/H4 plan](hydramp_h4_qualification.md) fixes two 16-row
batches and three Macrel calls with both existing selectors. Thirty-four guarded
artificial receiver/controller tests and model-free actual-profile compatibility
pass. The investigator subsequently approved that exact plan, and the
[executed private composition](hydramp_h4_qualification.md#approved-execution-and-independent-review--2026-11-03)
now receives 32 proposals exactly, assesses 30 compatible generated strings plus
four exact W3 controls and replays both unchanged selectors. Two leading-M
incompatibilities are retained. Stage time totals 55.76 s, maximum sampled
process-tree RSS 553.5 MiB; the allowance is exhausted. All nine generated
Macrel AMP-positive rows are Hemo-positive. Functional execution passes; joint
utility, broad dev3 scientific acceptance and a public installed adapter remain
unestablished.

The [public HydrAMP data-receiving milestone](hydramp_public_receiving.md)
now exposes `peptidemt.HydrAMPReceipt` with its existing v1 semantics and strict
shared JSON integrity checks. The exact local installed wheel passes 41 selected
checks, old H4 saved replay, dependency closure and warning-free documentation
builds. It executes no model and adds no generation execution API or scientific
acceptance. The [user page](../docs/content/user/generation_results.md) explains
actual use, preservation and the remaining limits.

The [isolated HydrAMP execution adapter](hydramp_execution_adapter.md) now exposes
`generate_hydramp`, explicit bundle/limits and a separate installed CPU worker.
Fifty-five installed controlled checks, a missing-engine round trip and two
approval controls pass, alongside warning-free HTML and six memory-input
doctests. The exact single real-adapter case (16 proposals, three neural forwards,
no Macrel) is prepared and requires fresh approval. No new real scientific call
has run. [HydrAMP #2](https://github.com/uibcdf/hydramp/issues/2) owns a separate
nonblocking descriptive-profile metadata proposal; dev3 calculations remain fixed.

The first approved installed-adapter attempt then stopped **before all model/
PCA/descriptor operations** because the qualifier's parent hard 1 GiB ceiling
blocked the worker's 8 GiB setting. The [correction and exact new plan](hydramp_execution_adapter.md#first-approved-attempt-and-parent-limit-correction--2026-11-03)
retain the failed receipt, enforce parent soft 1 GiB/hard 8 GiB, and pass four
model-free guards. Both scientific/consumer wheels remain unchanged. The old
no-retry API attempt is preserved; a new attempt needs fresh approval.

The investigator then approved the corrected single installed-adapter case.
It completed with **16 proposals**, exact retained native results/order/indices/
trace, exact saved replay and captured parent attribution (seven records).
The [execution record](hydramp_execution_adapter.md#corrected-installed-public-case-completed--2026-11-03)
reports 8.358 s / 432.2 MiB sampled aggregate RSS and the consumed three-forward
budget. No Macrel, legacy or retry was run; broader scientific disposition is
still pending. The earlier failed startup remains preserved.

The [consolidated dev3 acceptance review](hydramp_dev3_acceptance_review.md)
now brings together exact artifact identities, sequence/return fidelity,
retained numerical/rank FAILs, H0–H4 scope and the observed lack of a joint
Macrel AMP-positive/NonHemo hit. Its original recommendation and conditions
are preserved as review history; the subsequent D41 decision below accepts
experimental AMP use. Preparing the report itself performed no new model run.
The [existing issue summary](https://github.com/uibcdf/peptidemt/issues/8#issuecomment-6618984173)
was fetched back and verified exactly in its
[publication receipt](evidence/hydramp_dev3_acceptance_review_issue_update.json).

D41 now records the investigator's **acceptance for experimental AMP generation**.
The [current acceptance record](hydramp_dev3_acceptance.md) preserves the exact
bundle, original failures and evidence limits. [HydrAMP #3–#6 and PeptideMT #32](pending_proposals/hydramp_scientific_followup.md)
retain the future questions; no new execution or author contact is authorized.

The [saved-workflow tutorial](../docs/content/user/hydramp_workflow.md) now
walks through retained generation/assessment receipts and both selectors.
Its [verification record](hydramp_workflow_tutorial.md) covers two exact original
rankings and three mismatched-file/provenance rejections with engines blocked.
The local H4 receipts remain unredistributed; no new scientific call occurs.

The [independent-product review handoff](hydramp_product_review.md) now records
owner-side current documentation, model card and a standard-library retained
native-record example. It distinguishes the usable expert Python core from
pending portable-result, workflow and delivery work under HydrAMP #4.

The investigator has now requested a [strategic pause/review](hydramp_strategy_review.md)
before designing the independent result/workflow contract: compare collaboration-
oriented modernization, autonomous maintenance and a possible scientific successor.
Recommendations remain proposed; D41 acceptance stands and implementation waits
for this discussion's disposition.

Subsequent investigator steering prioritizes [full original-function HydrAMP
modernization for our own use](hydramp_full_modernization.md), with possible
author contact deferred until the end. The staged module order remains proposed;
no new scientific module or execution is silently commissioned. The source-level
filter findings are retained in our fork's #7 before porting those behaviors.

The [first encoder work order](hydramp_encoder_work_order.md), owned in
HydrAMP #8, now has D42 approval for deterministic mean/raw log-variance and
E1 artificial-weight implementation. The [installed E1 outcome](hydramp_encoder_E1.md)
records 95 passing synthetic/regression tests on separate dev4. Accepted dev3
is unchanged. Earlier preparation statements retain their historical scope.

The subsequent [encoder E2 comparison](hydramp_encoder_E2.md) has completed
under separate exact-plan approval: all ten real-weight evaluations pass the
prospective numerical criterion on 32 distinct token rows and layout controls.
Constructor noise is counted, modern RNG state is preserved, total supervised
time is 8.127 seconds and peak sampled RSS is 367.45 MiB. The instrument's eight
model-free tests/artificial control remain separate evidence. The allowance is
exhausted; wider scientific adoption and later modules remain unapproved.

The next [analogue work order](hydramp_analogue_work_order.md) is prepared for
review under HydrAMP #4: native-score improvement, explicit latent perturbation,
occurrence-preserving results and no optional filters/descriptors in the first
scope. Source/doc/filter inconsistencies are retained under #4/#7. A1 artificial
implementation and later real qualification remain unapproved; no model is run.

1. [Scientific vision and scope](vision_scope.md): the current provisional
   definition, boundaries and the computational role of functional families.
2. [Integration audit](integration_audit.md): preserved findings from all eleven
   MolSysSuite repositories and six MolI repositories, pinned to inspected source.
3. [Bioactive functional families and multifunctional datasets](functional_families.md):
   verified 20/21/47-label precedents and accepted P08 conceptual separation of
   functions, source labels and qualified resources.
4. [Literature and learned functional spaces](literature.md): primary references,
   public implementations, negative-data caveats and inference-time guidance.
5. [Architectural alternatives](architecture_alternatives.md): alternative B
   accepted conceptually; P07 alternative III accepted as semantic responsibilities.
6. [Five worked design problems](design_examples.md): the original four
   conceptual cases plus a published-evidence-anchored intracellular CPP-like,
   MDM2/MDMX-directed anticancer peptide case (ATSP-7041); not a V0.1 gate.
7. [Preliminary roadmap](roadmap.md): incremental capabilities without selecting
   a definitive model or experimental demonstrator.
8. [Decisions and discussion history](decisions.md): accepted working directions,
   proposals, hypotheses and the correction of earlier recommendations.
9. [Open questions](open_questions.md): prioritized scientific and technical
   decisions for discussion, one at a time.
10. [Design and implementation methodology](design_methodology.md): scientific
    discussion and approval, implementation readiness and technical freedom.
11. [Generative strategy comparison](generative_strategies.md): five approaches,
    mathematical limits, actual engine access, cost, diversity and training needs.
12. [Capabilities and composition](capabilities_and_composition.md): conceptually
    resolved P09, accepted seven principles and context-sensitive semantic meaning;
    RFD4/Chaperone/short-peptide probes and deferred concrete contracts.
13. [Protein and peptide design engines](protein_peptide_design_engines.md):
    expanded evidence matrices, Chaperone/RFD4 source review, short-peptide
    benchmarks, optional integration routes and the evidence underlying P09.
14. [Future scientific horizons — V0.2](future_horizons.md):
    long-term peptide engineering, combinatorial libraries, TCR–pMHC design,
    pharmacokinetics, proteolytic transformations, massive screening and
    nontherapeutic applications, with architectural triage, S1–S12 stress tests
    and a bounded library/state/transformation review after P09 approval.
15. [Evaluation, feasibility, selection and claims](evaluation_and_selection.md):
    accepted P04 alternative 2 and seven principles, bounded MOLI responsibility,
    A/B/C cases and accepted X/Y requirement/check/evidence separation (D29).
16. [Multiobjective optimization](multiobjective_optimization.md): scalar, Pareto,
    hierarchical/constrained, uncertainty-aware and diversity alternatives; invented
    X/Y/CPP/hemolysis examples and reproducible policy versus search comparisons.
    Accepted search/results/selection separation (D30), a three-purpose operational
    case, accepted scoped-restriction reasoning (D31) and proposed scientific
    obligations for future implementable components.
17. [Uncertainty, diversity, budget and P04 synthesis](uncertainty_diversity_budget.md):
    F/I evidence limits, optional diversity measures, decision-relevant evaluation
    allocation and cost/reuse accounting. C1–C5 and conceptual P04 closure are
    accepted under D32; concrete capability contracts remain to be specified.
18. [PeptideMT V0.1 alternatives and minimum contracts](v0_1_alternatives.md):
    A/B/C compared, actual candidate resources/terms/environment evidence, proposed
    capability contracts, acceptance cases and bounded P02/P03/P05/P06 decisions.
    B with A as its first increment is now accepted under D33; no model selected.
19. [V0.1 bounded scope and implementation proposal](v0_1_scope.md): accepted
    increments versus pending resource/domain choices; targeted feasibility,
    generation/selection/feedback controls, shared-bias limits, failure contracts,
    acceptance cases, ownership and the priority target-directed milestone.
20. [Increment 1 specification and HydrAMP qualification](v0_1_increment_1.md):
    D35 accepts the Macrel scientific contract, conservative leading-M treatment,
    provisional chemistry/length scope, two exact selectors and M1–M8. H0–H4
    remains a bounded generator qualification proposal; executed Macrel gates
    and their scope are recorded separately in the W3 assessment.
21. [Increment 1 commissioning and readiness brief](increment_1_work_order.md):
    scientific closure versus operational prerequisites; draft central admission,
    staged starter integration, W0–W4 deliverables, engine-free/live test lanes,
    Codex discretion and required evidence. Authorized under D36; W0 engineering
    received, W1–W4 delivered and the exact bundle accepted under D37.
22. [Scientific north star and milestone trajectory](scientific_trajectory.md):
    original target+functional-family hypothesis, differentiating value, risks,
    evidence-based progress milestones and no-implementation-scope guardrails.
23. [Case-guided CPP-like anticancer binder: ATSP-7041](case_study_cpp_anticancer_mdm2_mdmx.md):
    published MDM2/MDMX-p53 mechanism, PDB 4N5T chemical/construct caveats,
    separate access, recognition and cellular endpoints, plus E0–E7 future tests.
24. [Representative CPP case-guided project pool](cpp_guided_projects.md):
    twelve complementary guides spanning arginine-rich/penetratin CPPs,
    cargo delivery and endosomal escape, p28 anticancer target engagement,
    iRGD tissue penetration, pHLIP pH dependence, cyclic CPPs, stapled binders,
    joint CPP+AMP guidance, oligonucleotide delivery and proteolytically
    activatable CPPs; future references, not V0.1 commitments.
25. [Supplementary CPP guide cases](cpp_case_portfolio.md): four non-overlapping
    extensions to the canonical twelve: Pep-1 noncovalent protein cargo,
    GALA acid-fusogenic helper, mitochondrial peptide targeting, and
    buforin II bacterial intracellular AMP behavior.

## Engineering receiving and reporting

- [Development governance map](governance.md): required tools, direct-push/PR
  routes, release identities, owning issues and component responsibility boundaries.

- [W0 integration and qualification](archive/complete_w0.md): genuine
  admission/starter provenance, applicability reviews and executed evidence.
- [Local reporting protocol](reporting_protocol.md) and generated
  [pending proposals](pending_proposals/README.md), [pending bugs](pending_bugs/README.md)
  and [archive](archive/README.md). Scientific topical discussions remain outside
  those issue-backed queues.
- [Optional-engine review](optional_engine_review.md): no implemented route in W0;
  revisit with W2. [Release titles](release_titles.md) apply only when commissioned.

## Evidence and status

- **Accepted direction:** explicitly requested/approved by the investigators.
- **Pending proposal:** recommendation or alternative awaiting approval.
- **Research hypothesis:** a claim to test, not an established capability.
- **Verified observation:** bounded source/document inspection, with its scope.
- **Open question:** an unresolved choice or missing evidence.
- **Superseded recommendation:** retained to explain a change in reasoning.

Code presence is not runtime success; runtime success is not scientific
validation. A published paper's claim, an inspected implementation and a
PeptideMT integration are separate evidence levels.

## Current discussion

The investigators approved separating scientific design intent, computational
plan and execution evidence, with functional families independent of their
models (D09–D13). Desired bioactivity remains distinct from operational score
criteria; no complex ontology is required.

The [worked examples](design_examples.md) test this separation. A newer
[literature-grounded function review](functional_families.md) expands beyond the
three frequently discussed labels (CPP, AMP, ACP) to many potentially overlapping
functions. P07 alternative III and explicit hypothetical-realization evaluations
are accepted (D15–D16), with traceability, no automatic score transfer and no
mandatory stages. Canonical identity, state grouping, identifiers, persistence,
concrete interfaces and initial chemistry support remain open; see
[Q3](open_questions.md#q3-candidate-chemistry-and-representation).

[P08 alternative 2](functional_families.md#p08-conceptual-alternatives-and-generative-use)
is accepted (D17–D20): an extensible scientific catalog, qualified source/resource
associations and relations, justified indirect/exploratory guidance, and distinct
reward versus independent assessment roles. No formal ontology, evidence-state
enum, API or definitive model is adopted.

The [strategy comparison](generative_strategies.md) under P05 remains relevant;
the investigators endorse potentially complementary strategies and simple
comparison references. [P09's capability/composition organization](capabilities_and_composition.md)
is now **resolved conceptually**.
Provider availability, strategy requirements, plan selection and actual use are
accepted responsibilities (D21); operational/runtime/scientific compatibility are
accepted dimensions (D22). D23–D24 accept origin-independent, domain-aware support
and optional individual/composite access without inherited internal capabilities.
No mandatory Chaperone dependency or obligation to implement both routes follows.
D25–D26 adopt alternative B, all seven principles and sufficient fundamental/
contextual/optional information for actual use. Unknown operations remain unknown;
exploratory applicability cannot supply a missing operation. Concrete contracts,
interfaces, schemas and implementation remain deferred. The [three semantic cases](capabilities_and_composition.md#8-three-tests-of-minimum-capability-meaning)
and [expanded engine evidence](protein_peptide_design_engines.md) preserve the
reasoning. No model, universal interface or mandatory execution stages are selected.

The [future horizons](future_horizons.md) are strategic research opportunities,
not accepted specifications, a revised implementation roadmap or new mandatory
work before the first useful release.
The [bounded review](future_horizons.md#9-bounded-extensibility-review-after-p09-approval)
proposes only a collective-design distinction (P10); it does not adopt library,
ensemble or reaction capabilities. P10 remains pending as explicitly requested.
The current [P04 analysis](evaluation_and_selection.md) distinguishes evaluation,
feasibility, selection purpose and bounded scientific claims without classes or
mandatory states. Alternative 2 and all seven principles are accepted under
D27–D28, including the boundary with global project interpretation and Nextia.
The [X/Y selectivity case](evaluation_and_selection.md#7-selectivity-case-bind-x-while-avoiding-homolog-y)
compares requirements, checks, evidence and eligibility for three actions. Its
alternative 2 and all seven qualifications are now accepted under D29. The
[multiobjective discussion](multiobjective_optimization.md) advances to concrete
policy effects and alternative optimizers without choosing one. D30 accepts
preserving original objectives/evaluations while separating exploration,
results/tradeoffs and purpose-specific selection. Pareto membership is contextual,
and an archive is optional. The [operational extension](multiobjective_optimization.md#11-operational-stress-test-four-candidates-three-purposes)
compares missing Y, contradictory CPP, a chemical violation and adverse hemolysis
evidence for generation, further evaluation and synthesis/experimental selection.
D31 accepts the scoped-restriction reasoning with seven qualifications: no
reward compensation against applicable required conditions, authorized relaxation,
honest guarantees and valid empty/failed/unresolved outcomes. Concrete policies
and the entire future contract table are not thereby adopted. The
[bounded integrated synthesis](uncertainty_diversity_budget.md) now examines
uncertainty, diversity and budget, finds no unresolved conceptual contradiction
in the current cases. **The investigators have accepted C1–C5 and closed P04
conceptually under D32.** No universal threshold, fitness, confidence scale,
diversity metric, probabilistic model or general decision system is adopted.
Concrete contracts are specified for the capabilities selected next rather than
reopening the general architectural block.

The current task is the [bounded PeptideMT V0.1 proposal](v0_1_scope.md).
**D33 accepts B with A as its first internal increment**. Real generation/redesign,
functional evaluation and reproducible selection constitute the minimum useful
increment 2; genuine feedback is a priority extension conditional on viability.
C structural integration is deferred. Target/family-directed design stays central,
with an explicit priority target milestone after the functional core; target
conditioning does not itself establish recognition. **D34 accepts the first bounded
coverage (AMP compatibility plus adverse hemolysis) and qualification order
(Macrel, then HydrAMP).** D37 subsequently accepts the exact qualified Macrel
1.6.1 bundle for increment 1; HydrAMP remains outside this assignment. The
[increment-1 specification](v0_1_increment_1.md) is now **accepted under D35**:
conservative sequence preservation, native output/precision/mapping, both exact
selectors, M1–M8 and provisional canonical single-peptide/<100 operational scope.
Its scientific design is closed within those limits. **D36 authorizes
W0–W4**. W0 engineering is
received in [MolSysSuite #146](https://github.com/uibcdf/molsyssuite/issues/146).
W1–W3 have their actual source/installed, native and controlled evidence; D37
records scientific acceptance, with provisional user documentation completing W4.
The [work order](increment_1_work_order.md) tracks the handoff and required evidence.
H0–H4, package publication and horizon expansion remain outside this assignment.
Normal owning-issue feedback follows [the governance map](governance.md).

De novo generation and redesign remain equally in scope. No first experimental
demonstrator has been chosen. Completion of a computational campaign does not
require demonstrating a complete biological mechanism.

## Repository status

PeptideMT is registered as a primary incubating scientific Python component at
`uibcdf/molsyssuite@8a94e16f1ba26122304df264e89c4eca15afaf5a`. The official
starter is integrated and W0 engineering receiving is complete in
uibcdf/molsyssuite#146 and the expressly authorized uibcdf/peptidemt#1.
Routine development uses `MolI_dev@3.14` as recorded in the
[current checkpoint](pause_checkpoint_2026_12_05.md#resume-from-this-checkout).
Member Conda recipes remain clean qualification fixtures.
The [governance map](governance.md) explains normal owning-issue reporting,
authorized internal direct pushes, required PRs and domain owners. Reporting
is not restricted to W0; scientific scope changes and publication retain their
own authorization.
