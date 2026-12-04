# PeptideMT restart checkpoint — 2026-11-28

Start here after the November 28 source handoff. The [design guide](README.md),
[decision history](decisions.md), [scientific catalogue](scientific_resources/README.md)
and [issue identity map](ISSUE_TRACKING.md) provide the detailed work records.
The [November 20 checkpoint](restart_checkpoint_2026_11_20.md) preserves
migration and retirement evidence.

## Resume the checkout

Use the private [PeptideMT Forgejo repository](https://git.uibcdf.org/MolI/peptidemt)
and operator profile **`MolI_dev@3.14`**. Verify the interpreter and editable
import origin. This machine uses Python 3.14.10 with PeptideMT editable from
this checkout. Check the actual local and remote heads before changing files.
The private `DEVELOPMENT_CONTEXT.json` and `RESTART_CHECKPOINT_2026_11_28.json`
are in the shared PeptideMT `local_data` directory. Use each record's original
host, environment and receipt identities when interpreting it.
[Shared development data](README.md#shared-development-data).
GitHub access remains paused. OpenCASTp remains a global-profile gap.

The incoming Forgejo head `688299f` includes the accepted P2/P3 merge and
contributor guide updates. The handoff carries the development overlay and
integrates those upstream changes. Use the local handoff receipt for
exact source and test identities. Retain historical worktrees, original
receipts, environment snapshots, raw captures, weights and experimental
data in private custody. The tracked tree carries curated evidence,
source code and tests.

## Handoff validation

On Linux x86_64 with Python 3.14.10, 105 focused tests passed. They cover
the CPP2Vec adapter and synthetic contract, peptide evidence reader and
ingestion/refresh tools, Interface P1/P2/P3 and the reporting protocol.
The 13 warnings are expected negative controls. Ruff lint and format,
the generated index and relative file destinations also passed.
This check set used no learned artifacts or scientific calls.

At the source handoff, the full manual suite still awaited the Ixtlilton
turn. The handoff commit carries the explicit skip marker for the
inherited hosted workflows during the pause. The manual follow-up below
records the result at that exact source identity.

### Ixtlilton manual source validation

On 2026-11-29 the complete source suite passed at
`b2843be9c4c4e8a860ba8b91e2b0e75e507bcd5e` in a clean Linux x86_64 checkout
using Python 3.14.10 and `MolI_dev@3.14`. The temporary launcher resolved
PeptideMT from that checkout and ran pytest with `--receptor=llm`. Ruff,
its format check and the developer-guide index passed in the preflight.
JUnit and Pytest Receptor agreed on 546 passes, zero failures, zero errors
and zero skips. Pytest took 15.59 seconds and reported 10 warnings from
the exercised controls.

The unit exited with status 0 under a one-CPU quota and a 2 GiB memory
ceiling. Its observed peak was 734.2 MiB. The checkout was clean at the
end, the cgroup was collected and the operator turn was released. The
JUnit, log and execution receipt are in private development custody.
[Turn admission](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1#issuecomment-12449) ·
[Verified result and release](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1#issuecomment-12450).

### Ixtlilton offline wheel validation

A second turn on 2026-11-29 built and installed
`peptidemt-0.1.0+136.gb2843be-py3-none-any.whl` from the same exact commit
with no network access during the build or installation. The wheel SHA-256
is `3becdce5532a9cfe39159f3a5b2aee537e9488da6c29b616656778167ddd5bb0`.
All 43 package files matched the source tree.

The fresh Python 3.14.10 virtual environment used dependencies from
`MolI_dev@3.14`. `pip check` passed, and both PeptideMT and its evidence
reader resolved from the wheel installation. The reader opened the verified
shared CPPsite3 SQLite snapshot read-only and rejected a mismatched snapshot
identity. This installed check covers the reader and the exact wheel on
Linux x86_64. The multi-interpreter and release gates remain pending.
Setuptools warned that the TOML-table form of `project.license` is deprecated.

The unit exited successfully 7.75 seconds after admission, with an observed
peak of 120.4 MiB under the one-CPU and 2 GiB limits. The cgroup was collected
and the turn was released. The wheel, log and receipt are in private
development custody.
[Turn admission](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1#issuecomment-12451) ·
[Verified result and release](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1#issuecomment-12452).

## Work received

| Front | State |
| --- | --- |
| Catalogue and continuity | The catalogue lives under `devguide/scientific_resources/`. Interim issue summaries preserve part of the inaccessible history. Exact issue reconciliation awaits account recovery. [Catalogue provenance](scientific_resources/provenance.md) · [Issue recovery](interim_issue_recovery_plan_2026_11_23.md). |
| Peptide evidence reader | Reader, maintainer ingestion and refresh tools, documentation and invented-data tests are available. Local multisource receiving and exact replay are recorded. The authors' public CPPsite3 v1 deposit supplies the source, and the verified derived SQLite is available in shared `local_data`. [Reader and integration](peptide_evidence_public_api_proposal_2026_11_24.md) · [CPPsite3 source and local snapshot](peptide_evidence_distribution.md#cppsite3-source-and-local-snapshot). |
| D52 and BindingMT | P2, P3, both P1 exchanges and the independent K/N pre-provider exchange have finite joint acceptance. PeptideMT's development profile also verified the saved 3PTB and named 5X72 H5BDM archives through BindingMT. Complete 1YCR chemistry and effective provider profiles remain pending. [Exchanges](d52_bindingmt_consumer_case_disposition_2026_11_24.md) · [Saved docking result receiving](target_directed_demonstrator.md#saved-docking-result-receiving--2026-11-29). |
| CPP predictors | D60 LightCPPgen, D71 PerseuCPP and the exact D73 May CPP2Vec route are exploratory sequence-level resources. C1, Sanders, BaggingCPP and Chu have completed case ledgers. Chu yielded concordance in 1/6, 2/6 and 5/6 contrasts for those three methods, with exact saved replay. Independent classification and calibration remain open. [D73 and BaggingCPP](cpp2vec_experimental_acceptance_2026_11_27.md) · [Chu case](cpp_chu_u2os_pilot_2026_11_28.md). |
| Other received science | Keep exact Macrel, HydrAMP, T0 and T1a acceptances and original ledgers. GraphCPP awaits artifact, reuse and score-contract review. [Decisions](decisions.md) · [GraphCPP](graphcpp_readiness_2026_11_26.md). |

## Next work

The investigator prioritizes a reusable workflow for peptide design with
pharmacological objectives. The current proposal starts with selecting from
a candidate pool with user-selected policies and saved assessments. The
invented AMP/hemolysis control covers a shortlist under both checks and a
separate choice about which evidence to pursue. Both are reproducible through
the developer prototype. The recovered H4 batches now verify the same
workflow on real saved outputs. The developer command reuses the same policies
with a caller-provided mapping to each assessment run and output. The
provisional Python entry point and versioned report now have installed
finite replay evidence on the same H4 batches. The developer command also
prepares requested assessment and redesign actions from those reports,
preserving occurrence identity and evidence. The confirmed H4 redesign
pilot completed with zero HydrAMP children in each arm and zero Macrel
evaluations. Saved diagnostics explain the native score changes and
repeated decoded sequences across all eight attempts. The independently
approved follow-up evaluated two distinct changed views. Both received
higher Macrel AMP and hemolysis scores than their recorded parents.
Saved selection replay now covers their native scores and parent-relative
changes, and the developer commands compose a verified selection with
explicit action requests and verify saved drafts from the same sources.
Both finite allowances are closed. The PMI–MDM2 retrospective is
deferred.
[Current product priority](roadmap.md#current-product-priority--2026-11-29) ·
[Selection proposal and probe](evaluation_and_selection.md#first-candidate-selection-increment-for-review--2026-11-29) ·
[Saved H4 policy check](evaluation_and_selection.md#selection-policies-on-saved-h4-assessments--2026-11-30) ·
[Reusable policy check](evaluation_and_selection.md#reusing-a-policy-with-explicit-evidence-bindings--2026-11-30) ·
[Python selection and saved reports](evaluation_and_selection.md#python-selection-and-saved-reports--2026-11-30) ·
[Second-round preparation](evaluation_and_selection.md#preparing-a-second-design-round--2026-11-30) ·
[Guided-redesign comparison preflight](evaluation_and_selection.md#preflight-for-a-guided-redesign-comparison--2026-11-30) ·
[R3 archive audit and saved readback](evaluation_and_selection.md#r3-runtime-archive-audit-and-saved-readback--2026-11-30) ·
[Reconstructed model-free R3 candidates](evaluation_and_selection.md#reconstructed-model-free-r3-worker-candidates--2026-11-30) ·
[Matched host and archive checks](evaluation_and_selection.md#matched-host-and-archived-artifact-checks--2026-11-30) ·
[Saved parent–child comparison and H4 review proposal](evaluation_and_selection.md#saved-parent-child-comparison-and-h4-review-proposal--2026-11-30) ·
[Executed H4 pilot](evaluation_and_selection.md#executed-h4-redesign-comparison--2026-11-30) ·
[Saved H4 attempt diagnostics](evaluation_and_selection.md#h4-attempt-diagnostics--2026-11-30) ·
[Assessment coverage of saved H4 views](evaluation_and_selection.md#assessment-coverage-of-saved-h4-views--2026-11-30) ·
[Completed two-view Macrel assessment](evaluation_and_selection.md#executed-assessment-of-saved-h4-views--2026-11-30) ·
[Parent-relative selection replay](evaluation_and_selection.md#selection-on-saved-parent-relative-scores--2026-11-30) ·
[Planning from parent-relative selection](evaluation_and_selection.md#planning-from-a-parent-relative-selection--2026-11-30) ·
[Saved draft verification](evaluation_and_selection.md#verifying-a-saved-design-draft--2026-11-30) ·
[Experimental AMP and hemolysis reference review](amp_hemolysis_reference_review_2026_12_01.md).

### Other open work

1. Complete the primary Lundberg–Langel assay crosswalk for the two
   CPP-labelled and two negative-labelled fragments that survived the
   received reference screen. Figure 2 establishes both plotted directions
   and includes PL1. The literal positive sequences map to APH-1A 85–97
   and nicastrin 38–52 in human 5FN2. Verify the exact assay specimens,
   matched conditions, replicate information and the basis for the negative
   descriptions before proposing a finite case. Continue seeking matched
   observations across multiple sequence families for independent validation.
   The documentary crosswalk locates all four records in Figure 2 and
   verifies their Table S3 labels. Tables S1 and S3 repeat the same
   four derived values and source citations. Resume the review once the
   complete Figure 2 legend or journal article is available. The plotted
   specimens, replicates and error-bar definition need that primary source.
   [Four-record source crosswalk](scientific_resources/datasets/stalmans-cp-response.md#four-record-source-crosswalk).
2. Resume the D52 molecular and provider fronts with their owners when
   the required public capabilities are received. Keep the independent
   K/N contracts and C15 scope. The next provider review needs complete
   mapped 1YCR preparation and auditable effective HADDOCK3/Boltz-2 inputs
   for both requests. The named H5BDM study is a candidate for reviewing
   saved results after that work. P3 has ordered 1YCR reference axes and
   a receiving matrix for the proposed geometry comparison.
   [HADDOCK3 owner status and refreshed K/N readback](target_directed_demonstrator.md#haddock3-owner-status-and-kn-readback--2026-11-30) ·
   [P3 pose evaluation reference](target_directed_demonstrator.md#pose-evaluation-reference-for-kn--2026-11-30) ·
   [Saved result receiving](target_directed_demonstrator.md#saved-docking-result-receiving--2026-11-29).

### Deferred PMI–MDM2 benchmark

On D52 P4, D74 approves the 12 full-length PMI–MDM2 records from Li Table 1,
reported SPR competition Kd and descriptive Kendall τ-b. The developer
comparison passed complete, partial and exact fresh artificial replay checks
using the recovered D53 reference. AlaScan supplies a partial historical
reference. Paul et al. cover all eleven substitutions in Figure 2e. The
archived input check gives 80,458 frames per variant under the notebook
selection and 97,986 under a six-run selection matching the supplement's
count. PyMBAR 4.0.3 and 4.2.0 produced matching artificial results in Python
3.14. When the benchmark resumes, review selection and bootstrap policy
before historical execution.
[D74 approval and checks](mdm2_pmi_retrospective_question_2026_11_12.md#d74-approval-and-data-only-qualification) ·
[Paul reconstruction preflight](mdm2_pmi_retrospective_question_2026_11_12.md#paul-figure-2e-reconstruction-preflight--2026-11-29) ·
[Artificial MBAR verification](mdm2_pmi_retrospective_question_2026_11_12.md#artificial-mbar-verification) ·
[PyMBAR 4.2.0 compatibility](mdm2_pmi_retrospective_question_2026_11_12.md#pymbar-420-compatibility-in-moli_dev314) ·
[Method and exposure review](mdm2_pmi_retrospective_question_2026_11_12.md#affinity-method-and-exposure-review--2026-11-29) ·
[Recovered D53 reference](mdm2_t1a_qualification.md#shared-reference-receiving--2026-11-29) ·
[Yadahalli review](mdm2_p4_experimental_eligibility_2026_11_12.md#yadahalli-source-table-review--2026-11-29).

Select local technical checks for the affected source. The full interim
manual suite has a separately coordinated Ixtlilton turn. Record the
tested head, environment and results in the owning record. Hosted CI
and release gates retain their own evidence requirements. This handoff
is private source continuity. [Interim MolI validation policy](https://git.uibcdf.org/MolI/MolI/src/branch/main/devguide/policies/interim_linux_validation_and_conda.md) ·
[Site coordination](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1) ·
[Forgejo CI transition](https://git.uibcdf.org/MolI/MolI-git/issues/9).
