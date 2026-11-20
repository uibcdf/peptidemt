# LightCPPgen: experimental admission and public assessment API proposal

Status: **resource admission accepted separately under D60; public API design
and implementation remain proposed**, updated 2026-11-13 local date.
Owner: [PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
[Review record](evidence/lightcpp_admission_api_review_2026_11_13.json) ·
[D59 executed boundary](lightcpp_first_real_receiving_2026_11_13.md) ·
[D54 common contract](common_assessment_receiving_implementation_2026_11_12.md) ·
[D58 saved receiver](lightcpp_saved_receiving_2026_11_13.md).

## Later D61 implementation — 2026-11-14

D61 accepts and implements the [configured functional-assessment API](assessment_execution_implementation_2026_11_14.md): inspectable method configuration separate from execution, explicit user adapters, complete occurrence/partial-output receiving and a source LightCPPgen installed-worker adapter. Profile version 1 and legacy AMP APIs remain compatible; opt-in version 2 adds native comparison operators and conditional output reasons. The final selected model-free suite passes 166 controls, including provider-free replay and artificial installed-worker preflight. No real model is loaded or scored; live installed-adapter qualification, typed quantities/residue outputs and other scientific providers remain separate. D60 and exhausted D59 calls are preserved. Earlier flat signature and implementation-hold language below are historical. Current public names and exact source behavior are in the linked implementation/user guide.

## Later family-extensible API reassessment — 2026-11-13

The investigator requests a deeper [assessment API versatility review](assessment_api_versatility_review_2026_11_13.md) beyond AMP/CPP. It supports a common functional-assessment entry and optional adapters, but revises the flat LightCPPgen-shaped signature toward inspectable configured methods with separate execution settings. Fourteen documentary scenarios expose multi-label/context/quantity/conditional-output and batching obligations; source review distinguishes current scalar receiving from unimplemented richer contracts, including strict-only threshold checks. Exact public names, types, profile evolution and implementation remain proposed. D60 and all accepted contracts remain intact; no models, code changes or new call allowances are introduced. The flat bundle/worker/limits signature below remains the original provider-shaped sketch, not an accepted universal interface. The revised recommendation preserves the common entry/result direction while separating configured-method semantics from execution details. Exact public API and implementation are still open.

## Later D60 disposition — 2026-11-13

D60 [accepts the exact received LightCPPgen classifier for experimental CPP assessment](lightcpp_experimental_acceptance_2026_11_13.md), retaining canonical-view chemistry/applicability limits and original refit/547, no-anomaly source/artifact/runtime conditions. It does not establish independent performance, calibrated uptake/delivery, selection or optimization utility. The investigator also requests a five-or-six-tool CPP ML portfolio; the [six-candidate review](cpp_ml_portfolio_review_2026_11_13.md) is a conditional planning basket including LightCPPgen. Additional model admissions/integrations and the public assessment API remain pending. No new model calls, environment/source changes or publication occur; D59 remains exhausted. The original review below retains its pre-acceptance proposal wording and documentary authority. Decision 1 is now accepted only within the linked D60 scope; decision 2 remains open. Original review bytes/hash are preserved by the acceptance record.

## Original recommendation and documentary authority

Recommend admitting the exact received LightCPPgen classifier as an experimental
resource for CPP-classification assessments of explicitly declared canonical
sequence views. This would support separately commissioned assessments of fixed
pools. It would not establish biological activity, calibrated probabilities,
cellular uptake, cytosolic delivery, affinity, safety or optimization utility.
Admission would not be restricted permanently to D59's three references, but
those three observations bound the live technical evidence. Each later campaign
would retain its question, actual inputs, scientific scope and resource ledger.

Separately, recommend a small, family-extensible public assessment entry point
with an explicitly selected method, returning the existing `AssessmentSet`.
Preserve the existing AMP APIs and scientific contracts. Implementing and
qualifying that entry point would be a subsequent reviewed work order.

The investigator's continuation commissions this review after D59. It does not
accept either recommendation, commission source changes or replenish model calls.
No new D-number is assigned. The D59 three-call allowance is exhausted; the
older six-call comparison remains unapproved. No model, feature computation,
GPU, installation, engine acquisition or scientific campaign is run in this review.

## What is established, and what remains unknown

| Question | Current evidence | Limit |
| --- | --- | --- |
| Can the selected source run under Python 3.14? | D55: unchanged source, selected dependencies and ten artificial feature vectors. | Selected route, not arbitrary native commands or a public support matrix. |
| Which model was received? | D56/D57: original immutable artifact; ten CV Boosters and one refit Booster; native twenty-feature order. | No rebuilt or exported replacement and no assumption that every stored branch is admitted. |
| Which inference policy was exercised? | D59: native `score --no-anomaly`, original refit model and explicit 547 iterations. | The refit contains 601 trees. Selecting all trees or averaging folds would change the method. |
| Does common receiving retain real output faithfully? | D58/D59: raw CSV, occurrence correspondence, native float identities, missing anomaly values and engine-free replay. | Saved receiving is not independent consumer execution or cross-runtime equivalence. |
| Does it predict meaningful CPP behavior? | Public provider research supports investigation of classification; D59 supplies three technical observations. | No independent local accuracy, applicability, calibration or biological-utility study. |
| Is it a public execution API? | The source exposes the saved-CSV receiver and common data contract. | The private D59 controller is not an installed public adapter. |

The source/artifact/environment identities and D55-D59 original receipts remain
authoritative. No accepted AMP, HydrAMP or MDM2 qualification is repeated or changed.
The destination shared Python 3.14 profile remains qualified only for its examined
uses; the isolated D55 worker remains separate. OpenCASTp is pending for the global
profile and does not affect this documentary review or the selected classifier.

## Scientific reading of the provider evidence

The [2024 preprint, version 1](https://arxiv.org/abs/2406.01617v1) uses the MLCPP2.0
Layer-1 classification dataset: 573 positive/573 negative training sequences and
157 positive/2,184 negative test sequences. Its twenty-feature model reports AUC
0.909, accuracy 96.0%, sensitivity 69.0% and specificity 97.9% (Table 1).
Always predicting the negative class would give 93.3% accuracy on that test set
(our arithmetic from the reported counts). Accuracy alone therefore hides an
important class-imbalance and sensitivity trade-off.

These are reported preprint results, not locally reproduced metrics. The preprint
also describes a LOF novelty diagnostic; D59 deliberately omits anomaly scoring.
The [2025 journal record](https://pubmed.ncbi.nlm.nih.gov/40930190/) identifies a
later publication; its full text was not available in this review. We do not assume
the earlier preprint is identical to that final article. The original
[MLCPP2.0 study](https://pubmed.ncbi.nlm.nih.gov/35662468/) treats CPP classification
and uptake-efficiency prediction as separate tasks. LightCPPgen's received
classifier output cannot be substituted for the latter.

### The exact evaluation route matters

At pinned source `4834b0744bb70126e165968bfd110d252eead66a`,
[training.py](https://github.com/gabribg88/LightCPPgen/blob/4834b0744bb70126e165968bfd110d252eead66a/src/training.py)
trains and evaluates the refit branch with
`int(best_iteration * refit_multiplier)` iterations. The
[optimization notebook](https://github.com/gabribg88/LightCPPgen/blob/4834b0744bb70126e165968bfd110d252eead66a/notebooks/3_Optimization.ipynb)
and received CLI use the original top-level `best_iteration` when scoring the
refit model. D59 faithfully follows this second route with 547 iterations.

The exact artifact-producing configuration and identity with the paper's
evaluated route have not been established. The 601-tree count alone does not
establish the multiplier used during artifact production. A large modeling
notebook could not be fetched through the selected connector; that access failure
is preserved. This is a provenance limitation, not a diagnosed provider defect.
Do not change the accepted technical route or inherit published performance
without resolving model, split, preprocessing and evaluation-policy identity.

D59's familiar CPP references may occur in provider training, selection or prior
benchmarks; exact overlap was not checked. They are not an independent benchmark.
A later empirical study would need a separately reviewed cohort, sequence and
homology leakage controls, experimental-entity/assay definitions, baselines,
held-out selection and appropriate uncertainty. Assess calibration only for a
specified population/endpoint. Optimization and generated-candidate enrichment
would require their own prospective questions rather than reusing classifier
accuracy as evidence.

## Proposed admission envelope

1. Bind the unchanged source pin, original artifact SHA-256
   `496583aca6d0237179cfb58e7f78331785c8aa3538ce0c77c233e785f8fe7799`,
   twenty native features/order, original refit/547 policy, `--no-anomaly` and the
   received isolated runtime. Runtime changes remain distinct qualification work.
2. Admit only explicit canonical sequence views compatible with the current
   profile. Technical minimum length six is not a validated applicability boundary;
   a scientific maximum length has not been established. Do not import Macrel's
   AMP length/M-prefix policies into this provider. Do not silently uppercase,
   trim, repair or reinterpret stereochemical notation.
3. Preserve complete input identity and unresolved chemistry. Uppercase sequence
   alone does not establish free termini, stereochemistry or an experimental
   entity. The present profile flags explicit parent chemistry as unassessed even
   with correspondence; do not discard that chemistry to obtain a passing result.
   Future MolSysMT-owned views/maps may retain partial provider predictions on
   richer systems, following the investigator's provider-inclusive direction.
   Relaxing current admission checks requires an explicit reviewed contract.
4. Preserve native numerical values, output names, original text and missingness.
   The data profile imposes no probability range, calibration, CPP threshold,
   overall eligibility or cross-provider average. `passes_checks` concerns scoped
   receiving, not scientific validity. Missing novelty information stays missing.
5. Keep current upstream/model notices and the unresolved `peptides` wheel
   license-metadata discrepancy visible. Earlier limited private use does not
   resolve redistribution terms. Neither a bundled artifact nor dependency/model
   publication is proposed; process isolation does not settle licensing.

This envelope admits an experimental classification resource, not a generator,
GA fitness objective, CPP selector, target-directed design method or demonstration
of penetration. A selection policy must specify its endpoint and be reviewed
separately. Resource admission and live execution authority remain different facts.

## Public API alternatives

| Option | Benefit | Cost / recommendation |
| --- | --- | --- |
| One function per provider, such as `assess_lightcppgen` | Explicit method-specific arguments; consistent with existing `assess_macrel`. | Repeats orchestration at each provider and gives users no common execution entry. Reasonable thin internal adapter; public naming still open. |
| Common `assess(..., method=...)` plus small adapters | One occurrence/result contract, explicit provider, extensible to new scientific roles and families. | Requires documented method-specific resources and input admission. Recommended additive direction, initially narrow. |
| Family names such as `assess_cpp` | Short for today's example. | Family does not identify an endpoint, model or method; ambiguous for multi-function peptides. Do not use as the primary provider-selection mechanism. |
| New model-manager component/framework | Could centralize infrastructure. | No demonstrated missing common owner contract here; would duplicate existing suite responsibilities. Not justified by this case. |

Hypothetical call for discussion only; names and parameter types are not accepted
or available:

```text
peptidemt.assess(
    inputs,
    method="lightcppgen",
    snapshot_id=...,
    views=...,
    bundle=...,
    worker_python=...,
    limits=...,
    qualification_reference=...,
) -> AssessmentSet
```

`method` identifies the scientific provider operation. Functional family, output
endpoint, execution backend, artifact and runtime remain explicit separate
identities. An open registry of supported adapters need not imply arbitrary
plugin execution: saved profile/method identifiers must never import code or
invoke engines. No automatic family-based provider selection, model download,
fallback, global environment repair or live execution during saved reading.

The `bundle` would be a provider-specific data description, binding scientific
source/model/configuration identities and required use conditions. Paths locate
assets; verified hashes identify them. Construction and relocation do not load,
download or scientifically admit the model. Capture the actual runtime separately
and compare it with the qualified conditions before any load. Keep this small;
do not invent a generic execution/job framework around the classifier.

`views` must provide explicit occurrence correspondence, including duplicate
sequences. Do not join output by sequence or position. Retain unsupported,
unsubmitted, failed and missing-output occurrences with scoped diagnostics;
partial failure must not silently shrink the pool. Detect the provider's known
unsupported zero-return branch before accepting a fabricated successful result.
Transport/parsing checks remain in the existing D58 receiver.

`limits` would enforce process-tree CPU/thread/RSS/wall/output bounds and record
actual started/completed calls, including a failed started call. No retry, warm-up
or profiling prediction is free. The published researcher API should use explicit
resources and provenance; internal D-numbers and local approval workflows are not
mandatory product parameters. A caller's `qualification_reference` is an assertion,
not certification by PeptideMT.

## Ownership, compatibility and implementation gates

PeptideMT owns peptide-scientific orchestration and interpretation. Native trained
features and scoring stay with LightCPPgen. MolSysMT owns general molecular
preparation and validated mappings; BindingMT owns binding/docking/complex
prediction providers. Existing suite supervision/diagnostics, DepDigest optional
availability, SMonitor failures and Ackredit observed-branch attribution should
be reused at their actual boundaries. Use ArgDigest where nontrivial argument
normalization warrants it. Do not add a new scheduler, cache/installer, provenance
system or general descriptor library. Future physical quantities require their
owner quantity/measurement contracts; this score schema does not yet receive
arbitrary MIC, affinity or half-life endpoints.

Preserve `assess_macrel(...)->ResultSet`, existing selectors, saved readers and
M1–M8 unchanged. If Macrel later enters the generic facade, delegate to that
existing route and import its actual result through `import_macrel_assessments`;
do not evaluate twice. The generic facade would consistently return
`AssessmentSet`, without changing the legacy function's return type. No closed
AMP/CPP family enum or universal scientific filter is introduced.

After review, a concrete first implementation order should specify only the
minimum LightCPPgen adapter and its optional-engine boundary. Start with model-free
controls: explicit dispatch/resources, preflight identity failures before load,
duplicate occurrences, method-specific input policies, unsupported native paths,
worker failure/timeout/breached limits, observed-call accounting, detached receiving,
attribution and provider-free replay. Preserve the already accepted controls;
only repeat relevant checks after an actual source change or unresolved failure.
An installed public artifact would need its own receiving evidence.

A later live adapter pilot could use the three already declared views once through
the adapter and compare with D59's retained native output, with no repeated direct
native batch. This is a **conditional proposal**, not a new three-call allowance
or the old six-call plan. Freeze the implemented source/runtime/inputs and fresh
bounds first. Differences require diagnosis before a tolerance or retry is chosen.
Exact result agreement would qualify this finite consumer route, not accuracy.

## Two decisions for the investigator

1. Accept or amend the narrow experimental-classifier admission above. A favorable
   decision would not supply API acceptance, redistribution permission or calls.
2. Discuss the additive common `assess(..., method=...)` direction, its minimal
   LightCPPgen resource/worker contract and unchanged legacy AMP boundary. Only
   then commission a model-free implementation order; live qualification remains
   separately bounded.

The read-only issue review retains existing #33 as the common assessment home.
[PeptideMT #37](https://github.com/uibcdf/peptidemt/issues/37) concerns future
target-directed CPP design and is not authority for this classifier or generation.
Bounded issue searches are not proof of absence. No new issue, external post,
author contact, commit or release is made. Detailed host inventory, original
sources, fetched-source failures and before/after hashes remain in the private
local receipt. Historical custody and original native receipts remain intact.
