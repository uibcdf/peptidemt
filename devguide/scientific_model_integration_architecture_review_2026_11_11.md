# Scientific-model integration: ownership and existing decisions

Status: **documentary clarification for investigator discussion**, 2026-11-11.
Parent: [PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
This retrieves the already accepted MolI architecture and applies it to the
[point-2 pose/provider discussion](mdm2_pose_provider_discussion_2026_11_11.md).
It creates no new architecture acceptance, API, component or implementation order.
[Source/authority record](evidence/d52_model_integration_architecture_review_2026_11_11.json).

## Docking, binding and design describe different things

**Docking** predicts relative association geometries for specified molecular
partners, with declared conformational and chemical freedom. Peptide–protein
docking is an established use: the [official HADDOCK peptide guide](https://www.bonvinlab.org/haddock3-user-manual/bpg/peptides.html)
explicitly covers it and recommends conformational ensembles. A pose remains a
structural hypothesis; it does not establish binding, affinity or specificity.

A **binder** is a binding entity; the term can describe a peptide, protein or
another molecular modality. Binder *design* proposes new molecular identities,
often sequences and backbones, for a target. Computational outputs are candidate
binders until their binding claims have appropriate validation. Design workflows
can contain docking, cofolding, inverse folding and refinement. For example,
[BindCraft's pinned documentation](https://github.com/martinpacesa/BindCraft/blob/7713aa0d0d351e4117a8befeb8541f3a8ebd3368/README.md)
describes an AlphaFold2/MPNN/PyRosetta design pipeline. A predictor can therefore
serve fixed-sequence complex prediction in one workflow and candidate evaluation
or optimization in another; the model name alone cannot determine ownership.

**Cofolding** is joint structure prediction of specified chains and may move
both partners. Keep that input/output promise distinct from a docking protocol
that takes prepared structures and explores their association. They can address
the same pose question through different methods and information budgets.

## Accepted central direction, retrieved rather than newly decided

[MolI #84](https://github.com/uibcdf/moli/issues/84), updated 2026-11-06 and still
open at inspection, records investigator decisions dated **2026-11-05**:

- Own a provider-neutral MolI integration architecture; use Chaperone as an
  engineering reference, with any future executor optional.
- Distribute responsibilities across existing owners. Create no new top-level
  component/repository merely to collect scientific AI models.
- Share technical invocation/receipt concerns while keeping distinct scientific
  capabilities and results for structure prediction, constrained design, inverse
  folding and ensemble sampling.
- Begin with two contrasting offline/mock cases, a predictor and a conditional
  sequence–structure designer; use BioEmu-like sampling as a later stress case.

The open issue still requires contract exercises and evidence. An accepted
direction does not establish delivered adapters, shared execution infrastructure
or qualification of any real scientific model.

[Praxis #18](https://github.com/uibcdf/praxis/issues/18), also open with no comments
at inspection, repeats this boundary and requests an ownership/dependency sketch,
typed contracts, offline failure cases and a minimal-extension recommendation.
Its design/review scope has not commissioned inference or implementation.

## Ownership map and the meaning of a model manager

| Concern | Existing owner / implication |
| --- | --- |
| Scientific meaning, applicability, method selection and reproducible methodology | **Praxis**: Capability, Protocol and implementation binding; direct scientific component APIs remain available |
| Molecular identities, chemistry, preparation, conversions and general structural analysis | **MolSysMT**, using supported owner operations |
| Docking/pose-provider scientific operations | **DockingMT**; a cofolding profile is a concrete extension to discuss, not an already delivered backend |
| Peptide design question, constraints, candidate evaluation/selection and interpretation | **PeptideMT**; generic protein-binder design ownership is not automatically assigned to PeptideMT |
| Narrow model-specific invocation, configuration and artifact translation | **Optional provider adapter** at the owning scientific implementation boundary; isolate heavy runtimes |
| Execution records, attribution and knowledge | **Recorda / Ackredit / Sabueso**, preserving their separate authorities |
| Campaign hypotheses, candidates, evidence and human decisions | **Nextia** |
| Optional reasoning or assistance in using the suite | **Moli / MolSys-AI**, respectively; direct access remains possible without an agent |
| Cross-component compatibility and ownership | **MolI**, with delegated member policies owned by **MolSysSuite** |

Consequently, “model manager” covers several concerns rather than a single new
scientific domain. Model/checkpoint identity, environment, seed, resource request,
attempt status and artifact references need coherent contracts. Molecular and
scientific output meanings remain owned by the relevant operations. Praxis's
binding does not require importing every SDK or becoming a scheduler.

[MolSysSuite #62](https://github.com/uibcdf/molsyssuite/issues/62) is closed with a
delivered optional-engine policy and availability-provider evidence. Its
[pinned contract](https://github.com/uibcdf/molsyssuite/blob/b9852d973e96613a68cab7278491ff647bfd0b7d/devguide/optional_engine_integration.md)
keeps optional routes independent: Python library, executable, service, saved
results and local implementation. DepDigest owns availability and SMonitor owns
diagnostics; the scientific consumer owns execution, conversions and validation.
That policy does not supply an all-model runtime or certify installed engines.

[MolSysSuite #36](https://github.com/uibcdf/molsyssuite/issues/36) establishes
DockingMT's broad molecular-docking mission. [DockingMT #33](https://github.com/uibcdf/dockingmt/issues/33)
remains the existing preparation/native-format triage route; it is not an
accepted order to implement every learned complex predictor.

Storage also has existing owners. [MolI #77](https://github.com/uibcdf/moli/issues/77)
and [MolSysSuite #140](https://github.com/uibcdf/molsyssuite/issues/140), including
their latest comments, still distinguish storage designs/handoffs from live
deployment and verified recovery. Do not assume an operational shared weight
store or introduce a competing registry by implication.

## Applying the direction to folding, binders and conformational models

| Scientific operation | Concrete application / unresolved boundary |
| --- | --- |
| Single-chain folding | A separate structural-prediction Capability. MolSysMT receives molecular structures; the exact adapter/exposing scientific owner still needs agreement. The reviewed central issue does not assign all predictors to one package |
| Complex prediction with fixed sequences | DockingMT is the proposed pose-provider boundary for the current MDM2 use; receive moving-receptor/multichain outputs and chemical limitations explicitly |
| Peptide binder design | PeptideMT owns the peptide-specific purpose and selection; optional generators and pose predictors keep their own operations and records. Broader protein design needs its own ownership review |
| Conformational ensemble sampling | Distinguish samples, weights and claims about equilibrium from structural hypotheses. MolSysMT owns molecular representation/analysis; the sampler adapter's exact operation owner remains to be specified |

BioEmu is valuable as an architectural stress case because a structural ensemble
has different scientific semantics from a single fold or a designed binder.
The [pinned original BioEmu README](https://github.com/microsoft/bioemu/blob/28d6bac7bb102ee2948a816da2ca280aa2c6ce6b/README.md)
describes approximate equilibrium sampling for monomers and now directs users to
BioEmu2. The [successor README](https://github.com/microsoft/bioemu2/blob/d8b61b889c25a163eae84846fb9a57144002de13/README.md)
separately advertises structure prediction, equilibrium sampling and time-lagged
propagation. This is documentation/maintenance evidence only: no successor
method, kinetics, hardware profile or implementation is admitted by this review.
Algorithmic diffusion steps are not automatically physical time; any temporal
capability needs its own model-specific definition and validation.

## Subsequent accepted D52 chemistry direction — 2026-11-11

The investigator accepts [provider-native predictions with a complete-chemistry
endpoint](mdm2_pose_provider_discussion_2026_11_11.md#accepted-provider-inclusive-chemistry-direction--2026-11-11).
Representational limitations alone do not exclude a provider. Preserve native
outputs, map transformations and receive owner-supported chemical completion,
suitable refinement and/or assessment of the declared complete system. This is
a consumer scientific direction within the existing ownership architecture;
it does not amend central member policy, certify a provider or commission code,
model/GPU execution or publication.

## Dedicated owner proposals now published — 2026-11-11

The investigator requests three dedicated owner proposals. They are published and read back: [name/scope #108](https://github.com/uibcdf/dockingmt/issues/108), [HADDOCK3 public docking API #109](https://github.com/uibcdf/dockingmt/issues/109), and [Boltz-2 public complex-prediction API #110](https://github.com/uibcdf/dockingmt/issues/110). Both provider proposals specify general researcher APIs, with PeptideMT as one consumer, distinct scientific operations and traceable completion toward full target chemistry. They cross-reference existing #33 without changing its body or 84 comments. All three are open proposals awaiting owner triage, without assigned milestones/assignees or a new release gate. The name, exact APIs and implementation remain unaccepted; no engine/model/GPU execution follows. [Verified publication record](evidence/d52_dockingmt_proposals_2026_11_11.json).

These supplement the existing MolI #84 / Praxis #18 architecture direction and DockingMT #33 preparation discussion. No new top-level AI component or central-policy amendment is accepted.

## Concrete HADDOCK3/Boltz-2 placement discussion — 2026-11-11

The investigator selects this pair for preparation and asks where reusable public operations should live. The [placement proposal](haddock3_boltz2_placement_proposal_2026_11_11.md) recommends DockingMT for physical docking and fixed-identity complex prediction, with optional adapters and PeptideMT as a consumer. Current coordinate/partner-oriented contracts need owner review for sequence inputs and moving-receptor multichain results. This remains a placement/API proposal; no new general folding/sampling owner or implementation is assigned.

## Critical recommendation and extraction gate

Keep the accepted distributed architecture. Give every actual adapter one owner
and supported reusable operations, so several consumers can call it without
copying provider code. A large adapter can remain optional and separately
packaged; ownership need not force CUDA dependencies into a component's base
installation.

The accepted gate for extracting a small technical library requires repeated
non-domain infrastructure in actual adapters, real reuse by at least two
scientific components, independently testable API/lifecycle/dependencies, and
measurably lower duplication/coupling. Review maintenance, compatibility and
migration costs first. This gate remains pending evidence; it is not a decision
to create a universal AI framework.

The immediate useful discussion artifact is one owner/contract map with three
scientific promises: fixed-sequence complex prediction, target-conditioned
peptide design and conformational sampling. First agree boundaries and typed
results; then select the two offline examples already contemplated by #84/#18.
No mock implementation, new API or repository is commissioned by this note.

Point 1 remains waiting for the MolSysMT team under #685. The current recipe,
historical custody, T0/T1a and all accepted resources remain unchanged. GPU/model
runs, installations, weights, publication and architectural implementation retain
their separate review/authorization boundaries.
