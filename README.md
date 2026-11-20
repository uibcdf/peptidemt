# PeptideMT

[![MolSysSuite: Scientific Component](https://img.shields.io/badge/MolSysSuite-scientific%20component-0b7285?labelColor=24292f)](https://github.com/uibcdf/molsyssuite/blob/main/devguide/repository_badges.md#scientific-component)
[![MolSysSuite policy](https://github.com/uibcdf/peptidemt/actions/workflows/molsyssuite-policy.yml/badge.svg?branch=main)](https://github.com/uibcdf/peptidemt/actions/workflows/molsyssuite-policy.yml)
[![Python 3.11 | 3.12 | 3.13](https://img.shields.io/badge/Python-3.11%20%7C%203.12%20%7C%203.13-3776AB?logo=python&logoColor=white)](https://github.com/uibcdf/molsyssuite/blob/main/devguide/python_policy.md)
[![License](https://img.shields.io/github/license/uibcdf/peptidemt)](https://github.com/uibcdf/peptidemt/blob/main/LICENSE)

**Development is paused at investigator request — 2026-11-20.** Start with the [Forgejo restart checkpoint](devguide/restart_checkpoint_2026_11_20.md). Sources and sanitized documentation are preserved in private Forgejo; private evidence and historical qualified workers remain in local custody. Routine work on resumption uses `MolI_dev@3.14`. GitHub remains unavailable and must not be contacted. No scientific campaign resumes automatically.

**Incubating MolSysSuite component; official W0 engineering baseline received.**

PeptideMT is a computational peptide-design platform intended to generate,
redesign, evaluate and optimize peptide sequences by exploring regions of
sequence space conditioned on molecular targets, bioactive peptide families
and configurable constraints. This definition is provisional.

Target-directed design is a central motivation, but a protein target is not
required for every functional family or design task. De novo design and
redesign are equally within the intended scope. A computational campaign can
finish without experimental validation; predicted properties, experimental
evidence and demonstrated activity must remain distinguishable.

Start with the provisional [user guide](docs/content/user/quickstart.md) and
[documentation build instructions](docs/README.md). The [design guide](devguide/README.md)
retains scientific decisions and evidence. W1 supplies
[ordered sequence/FASTA inputs, attributed saved results and two reproducible
selectors](devguide/w1_core.md), usable without Macrel. Its public boundary is
provisional. D37 accepts the executed Macrel 1.6.1 bundle for bounded exploratory
assessment/ranking, as one optional evaluator in an extensible resource catalog. The [W2 native adapter](devguide/w2_macrel.md) uses in-memory inputs
and MolSysMT-owned transport. The [bounded installed W3 assessment](devguide/w3_assessment.md)
now supplies exact native parity and M1–M8 evidence for one Linux CPU bundle;
investigator acceptance and its limits are recorded in D37. FASTA interpretation delegates to
MolSysMT's source-preserving development API; in-memory inputs and saved-result
selection remain usable without that provider.

Experimental local HydrAMP PyTorch inference now completes a bounded
[private receiving and Macrel composition](devguide/hydramp_h4_qualification.md)
experiment: 32 proposals, 30 compatible assessments and reproducible selection.
Its finite numerical and scientific limits remain explicit. The provisional
[isolated generation adapter](devguide/hydramp_execution_adapter.md) now has
installed controlled tests and one completed real-checkpoint case with exact
native results/trace and captured attribution. D41 [accepts the exact resource
for experimental AMP generation](devguide/hydramp_dev3_acceptance.md), preserving
the documented numerical and scientific limits. Future comparison, independent
product review and research directions are tracked in [#32](https://github.com/uibcdf/peptidemt/issues/32).
The exact dev5 provider additionally has [D44 acceptance for experimental
native-score analogue proposals](devguide/hydramp_dev5_acceptance.md). Its
PeptideMT redesign integration now has an [implemented R1/R2 boundary](devguide/hydramp_redesign_implementation.md)
with data-only ancestry/replay and isolated artificial qualification. The separate
[R3 real installed case](devguide/hydramp_redesign_R3_qualification.md) now passes
technical receiving and saved replay with one candidate; its poorer Macrel scores
than its parent leave useful optimization unqualified. The
[user guide](docs/content/user/analogue_redesign.md) preserves the finite scope and
exhausted execution allowance.

The accepted conceptual architecture separates scientific design intent,
computational plans and execution evidence. Functional families remain independent
of their models. See the [four worked cases](devguide/design_examples.md), including
target-free CPP + AMP design, and the [working methodology](devguide/design_methodology.md);
class names, APIs and storage representations remain open.

The provisional [common assessment data route](docs/content/user/common_assessments.md)
now receives results for extensible peptide functions under D54, using AMP and
CPP-shaped profiles with synthetic data. It preserves native outputs, provenance,
partial evidence and saved replay while retaining the existing AMP reader and
selectors. These source controls do not qualify a live CPP predictor or a public
package artifact.

The additive [saved LightCPPgen CSV receiver](docs/content/user/common_assessments.md#import-saved-native-csv) now imports captured text into that common data contract, with synthetic source checks and engine-free replay. It does not invoke a predictor or establish scientific CPP acceptance.

A [finite first real LightCPPgen case](devguide/lightcpp_first_real_receiving_2026_11_13.md) now runs three native sequence-view scores in the isolated Python 3.14 runtime and receives/replays the same output exactly. This is finite technical evidence. D60 subsequently [accepts the exact classifier for experimental CPP assessment](devguide/lightcpp_experimental_acceptance_2026_11_13.md), with its chemistry/applicability limits retained; a public execution API and independent performance validation remain separate. A [conditional CPP machine-learning portfolio review](devguide/cpp_ml_portfolio_review_2026_11_13.md) follows the investigator request for approximately five or six tools.

The provisional [configured assessment API](docs/content/user/assessment_execution.md)
now separates methods from execution and returns common multi-output evidence.
Its first LightCPPgen adapter has source/model-free controls; live numerical
qualification of that public execution route remains separate. Existing AMP APIs
and accepted resource evidence are preserved.

A [separate installed LightCPPgen worker](devguide/lightcpp_installed_worker_receiving_2026_11_14.md)
now passes package/source/import receiving, controlled preflight and provider-free
replay. No real model is loaded or scored in this step; finite live adapter
qualification is proposed separately.

The [finite public LightCPPgen adapter qualification](devguide/lightcpp_installed_adapter_qualification_2026_11_14.md)
now matches all three retained native reference outputs exactly through the installed
worker, with engine-free replay and actual optional attribution. Its fresh three-call
ledger is exhausted; this adds execution-route evidence, not independent biological
validation or another scientific-resource acceptance.

The [model-free child process correction](devguide/lightcpp_worker_hygiene_2026_11_14.md)
prevents source-adjacent bytecode and retains bounded diagnostics. Its 159 selected
controls pass; original installed bundles and numerical qualification are preserved.
The revised source needs matching-worker receiving before future native use.

The [PerseuCPP source-only readiness audit](devguide/perseucpp_readiness_2026_11_14.md)
keeps CPP plus conditional uptake as a complementary candidate, with explicit
occurrence, empty-result, feature-identity, runtime and terms gaps. Its later [D66 artificial F0 pilot](devguide/perseucpp_F0_2026_11_14.md)
now receives the control flow with unchanged original feature functions and
invented estimators. [D67 passive F1 receiving](devguide/perseucpp_F1_2026_11_14.md)
now verifies the exact two model files and their static metadata without loading
objects. The later [D68 modern local fork](devguide/perseucpp_py314_fork_2026_11_14.md)
now loads both exact models and executes their original descriptor/inference path
on Python 3.14, with version warnings preserved. General compatibility, descriptor
validity, permissions, native integration and scientific admission remain separate.

The [D69 native assessment receiving integration](devguide/perseucpp_assessment_receiving_2026_11_14.md)
now adds a native profile, saved CSV receiving with explicit occurrence mappings
and a configured-method factory for trusted adapters. Its 117 controls and saved
real-data replay pass without rerunning models. The [user guide](docs/content/user/perseucpp_receiving.md)
describes the source API. D70 below completes the subsequent built-in live CPU route.

The [D70 built-in PerseuCPP CPU adapter](devguide/perseucpp_cpu_adapter_2026_11_15.md)
now connects explicit modern source/model/runtime bundles to `assess`. Finite
public-route receiving and fresh saved replay pass, preserving native CPP and
conditional efficiency meanings. The [user guide](docs/content/user/perseucpp_receiving.md)
describes both the built-in route and explicit adapters. Scientific admission,
independent accuracy and full-chemistry applicability remain separate.

D71 [accepts the exact received PerseuCPP resource](devguide/perseucpp_experimental_acceptance_2026_11_15.md)
for experimental CPP supporting evidence, with conditional efficiency retained
as an auxiliary unvalidated hypothesis. The [static provenance review](devguide/perseucpp_provenance_review_2026_11_15.md)
records source/model correspondence and remaining publication/assay gaps. No paper
benchmark metric, calibrated uptake or complete-chemistry performance is inherited.

The [D72 C1 case](devguide/cpp_C1_2026_11_15.md) now accepts and completes a
bounded retrospective CPP-classification comparison of three canonical cores,
with two saved observations reused and seven new sequence-stage evaluations.
Model-assigned scores can be displayed as percentages; biological calibration,
quantitative physicochemical/uptake prediction and complete chemistry remain
unestablished. Exact saved replay passes; no new selector or benchmark is adopted.

## Ecosystem and admission

PeptideMT is registered as a primary, incubating, actively developed scientific
Python component. Central admission is
[`8a94e16f`](https://github.com/uibcdf/molsyssuite/commit/8a94e16f1ba26122304df264e89c4eca15afaf5a),
under [MolSysSuite #146](https://github.com/uibcdf/molsyssuite/issues/146).
The official starter is integrated using `policy-v1.5.10` plus that separate
admission SHA. Completed component W0 receiving is recorded in
[PeptideMT #1](https://github.com/uibcdf/peptidemt/issues/1).

The source package exposes the bounded W1 input/result/selection tools. Controlled
contract tests, import, reporting and installed-package checks establish their
engine-free behavior; they do not qualify a scientific model.
No package has been publicly distributed and no OS-support claim is made.
Required Python compatibility lanes cover 3.11–3.14, with 3.14 for routine work.
Routine development uses the shared `molsyssuite@uibcdf_3.14` environment.
The fresh fifteen-member editable integration passed on Linux/Python 3.14.10;
its exact sources and scope are recorded in the [W0 record](devguide/archive/complete_w0.md).
The badge above follows the frozen policy's public-admission inventory; the
executed source compatibility matrix separately covers Python 3.11–3.14.

## Development

Destination continuation uses the separate `peptidemt-development` worktree,
with historical custody preserved. The [receiving record](devguide/destination_receiving_2026_11_10.md)
classifies the 837 historical unresolved links and the partially received global
profile. The [D52 resource/method review](devguide/complex_prediction_infrastructure_review_2026_11_10.md)
and [1YCR recipe proposal](devguide/mdm2_1ycr_preparation_proposal_2026_11_10.md)
present current contracts and conditional pilots for review; they authorize no
new chemistry, engine/model execution or GPU use.

For the current development handoff and migration to another machine, start
with the [migration checkpoint](devguide/migration_checkpoint_2026_11_10.md).
The subsequent [transfer instructions](devguide/migration_transfer.md) separate
the authorized GitHub source synchronization from private ZIP material and
explain recovery without copying raw `.git` directories.
It records the scientific state and next steps, including uncommitted sources,
local HydrAMP worktrees and evidence absent from a fresh GitHub clone.

Read [MOLSYSSUITE_GUIDE.md](MOLSYSSUITE_GUIDE.md) and [AGENTS.md](AGENTS.md).
Activate the shared Conda environment `molsyssuite@uibcdf_3.14`, then install
this clone with `python -m pip install --no-deps --no-build-isolation --editable .`.
Development uses the components' editable development sources in that shared
environment; a new public package release is not a prerequisite for adopting an
owner-delivered capability. Record the actual provider commit and import origin.
The selected FASTA route uses MolSysMT's public `file_fasta.parse_records` and
`read_records` APIs. CI installs its reviewed full-SHA source after Conda supplies
the dependencies; it exercises the real reader on Python 3.11–3.14. See the
[input guide](devguide/w1_core.md#ordered-inputs) for the source and file contract.
The member's `devtools/conda-envs/development_env.yaml` and `test_env.yaml` remain
bootstrap/CI and clean qualification fixtures. They do not require a separate
daily environment. Read [PYTEST_RECEPTOR_GUIDE.md](PYTEST_RECEPTOR_GUIDE.md) and
[GH_RUN_RECEPTOR_GUIDE.md](GH_RUN_RECEPTOR_GUIDE.md) for reporting and Actions
evidence. Check interpreter/import origins and `python -m pip check`, retaining
any existing dependency findings explicitly, before running
`python -m pytest --receptor=llm`, `ruff check .`, `ruff format --check .` and
`python devtools/devguide_index.py --check`.

The complete engine-free suite runs for pushes/PRs on Linux/Python 3.14, and on
every supported minor through manual dispatch and the weekly matrix. W1 adds
contract checks with controlled data, including replay with Macrel imports
blocked. Coverage reporting is not maintained yet; no percentage or live-provider
coverage is claimed. This is not a release or a public install route.

## Working agreement

The design guide is the source of truth for ongoing design discussions.
User-approved directions, pending proposals, research hypotheses, verified
observations and open questions have separate statuses. Recommendations do not
become accepted decisions automatically.

D36 authorizes the increment-1 W0–W4 work order under D35/M1–M8. W0 engineering
receiving is complete in [MolSysSuite #146](https://github.com/uibcdf/molsyssuite/issues/146).
W1–W4 retain their component-owned scientific gates; no scientific implementation
or model run was performed by this homologation task.
Actionable bugs, limitations and improvements follow the normal owning-issue
reporting policy, including provider findings. Reporting does not authorize
scientific scope changes or package publication. Read the
[development governance map](devguide/governance.md) before beginning work.
P07 is accepted conceptually: incomplete proposals, chemical realizations and
evaluated views retain explicit relationships and attribution. Hypothetical
realizations may supply missing information without rewriting original proposals.
Canonical identity, state grouping, identifiers, persistence, concrete interfaces
and initial chemistry support remain open. P08 also adopts an extensible
[functional concept catalog and qualified resources](devguide/functional_families.md#p08-conceptual-alternatives-and-generative-use),
including justified indirect guidance and distinct search/assessment roles.
The [strategy comparison](devguide/generative_strategies.md) explores reuse of
existing models. The current [capability/composition discussion](devguide/capabilities_and_composition.md)
records P09's conceptual closure under D21–D26: small optional, evidence-linked
capabilities and explicit compositions, with all seven principles accepted.
Concrete interfaces, schemas and implementation remain deferred.
The [bounded horizon review](devguide/future_horizons.md#9-bounded-extensibility-review-after-p09-approval)
examines libraries, target states and transformation products without new MVP
commitments. The current [P04 analysis](devguide/evaluation_and_selection.md)
records accepted alternative 2 and seven principles (D27–D28): evaluation,
feasibility, purpose-specific selection and bounded computational conclusions.
The X/Y selectivity case adopts distinct scientific requirements, operational
checks and explicit evidence links (D29), without universal thresholds or a
constraint engine. The [multiobjective analysis](devguide/multiobjective_optimization.md)
compares scalar, Pareto, hierarchical/constrained, uncertainty-aware and diversity
policies on invented X/Y/CPP/hemolysis candidates. D30 now accepts preserving
original objectives/evaluations and separating exploration, results/tradeoffs and
purpose-specific selection. No mandatory Pareto archive or universal fitness
follows. The operational extension compares continued generation, additional
computation and synthesis/experimental selection, with proposed obligations for
future components. No concrete optimizer or numerical policy is adopted.
D31 now accepts scoped restrictions, authorized provisional exploration,
uncheckable requirements and contextual fronts with seven qualifications. The
[bounded uncertainty/diversity/budget synthesis](devguide/uncertainty_diversity_budget.md)
records **C1–C5 accepted and P04 closed conceptually under D32**. Capability-specific
contracts/interfaces remain pending. D33 now accepts **B as the V0.1 direction**:
A external-proposal assessment is increment 1; real sequence generation/redesign
with functional evaluation and reproducible selection is the minimum useful
increment 2. Genuine feedback is a priority extension subject to viability; C
structural integration is deferred. The [bounded scope proposal](devguide/v0_1_scope.md)
reviews Macrel/HydrAMP/PepMLM feasibility, controls, contracts and acceptance cases.
Target-directed capability is an explicit priority after the first functional core.
D34 now accepts **AMP compatibility plus adverse hemolysis** as first coverage
and **Macrel then HydrAMP** as qualification candidates. The
[increment-1 specification](devguide/v0_1_increment_1.md) is now accepted under
**D35**, including strict sequence preservation, both selectors, M1–M8 and
provisional chemical/length scope. Its scientific design is closed, subject to
real qualification. The [commissioning brief](devguide/increment_1_work_order.md)
specifies operational prerequisites, official admission/starter work, test lanes
and required evidence. D36 now grants conditional implementation authorization;
the original conditions and historical proposals are retained in the work order.
D37 now records acceptance of the executed Macrel bundle; central receiving is
complete. No later increment or publication is authorized by that acceptance.
D38/D39 subsequently commission bounded HydrAMP qualification and the local
PyTorch port; D41 accepts the exact resource for experimental AMP generation.
The [archived HydrAMP work record](devguide/archive/qualify_hydramp_increment_2.md)
preserves that qualification/disposition and its limits; [#32](https://github.com/uibcdf/peptidemt/issues/32)
owns future consumer review.
The [expanded engine review](devguide/protein_peptide_design_engines.md)
examines general protein/peptide engines, Chaperone and RFD4, their evidence and
optional integration routes. No definitive generator, mandatory backend or API
is selected.

Documentation and commit messages use English, following the suite convention.
Scientific discussion with the investigators may continue in Spanish.

[MIT License](LICENSE).
