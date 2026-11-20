# HADDOCK3 and Boltz-2: proposed integration ownership

Status: **first provider pair selected for preparation; concrete placement and
public contracts under investigator discussion**, 2026-11-11.
Parent: [PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
[Selection/authority record](evidence/d52_haddock3_boltz2_selection_2026_11_11.json).
No engine implementation, installation, inference, GPU use or API freeze is
commissioned by selecting this pair.

## Later owner disposition — 2026-11-11

The [maintainer explicitly accepts BindingMT rename/scope](https://github.com/uibcdf/dockingmt/issues/108#issuecomment-6806848616). The owner transition is in progress; no completed identity migration or HADDOCK3/Boltz-2 admission is claimed. The earlier publication/naming paragraphs below retain their phase meaning. The new [binding-site catalogue review](binding_site_consensus_review_2026_11_11.md) proposes cross-component semantics for discussion and adopts no API.

## Public owner handoff — 2026-11-11

The investigator requests three dedicated owner proposals. They are published and read back: [name/scope #108](https://github.com/uibcdf/dockingmt/issues/108), [HADDOCK3 public docking API #109](https://github.com/uibcdf/dockingmt/issues/109), and [Boltz-2 public complex-prediction API #110](https://github.com/uibcdf/dockingmt/issues/110). Both provider proposals specify general researcher APIs, with PeptideMT as one consumer, distinct scientific operations and traceable completion toward full target chemistry. They cross-reference existing #33 without changing its body or 84 comments. All three are open proposals awaiting owner triage, without assigned milestones/assignees or a new release gate. The name, exact APIs and implementation remain unaccepted; no engine/model/GPU execution follows. [Verified publication record](evidence/d52_dockingmt_proposals_2026_11_11.json).

This later explicitly requested publication supersedes the earlier no-new-issue phase below. The earlier source observations and scientific receiving limits retain their dates and meaning. Local proposals are not substitutes for owner acceptance or public implementation evidence.

## Naming and future scientific scope — provisional discussion

The investigator begins to prefer **BindingMT** as the name for the component
currently registered as DockingMT, because the domain could later encompass
binding free-energy estimation and binding-interface characterization alongside
docking, complex prediction and refinement. This is a **provisional naming/scope
preference**, not a formal rename, accepted new capability or implementation order.

A possible mission for discussion is: provide reproducible, provider-neutral
methods to model and characterize molecular binding, including structural and
energetic assessments under explicit applicability and evidence contracts.

Potential future capabilities have distinct scientific promises: association
geometry, interface characterization and relative/absolute binding free energies.
The last requires its own physical model, thermodynamic conditions, standard-state
conventions, sampling, uncertainty and validation. Docking scores or model
confidence cannot be relabelled as that evidence; see the primary
[alchemical free-energy best-practices guide](https://doi.org/10.33011/livecoms.2.1.18378).
No particular free-energy method, engine or feasibility claim is selected here.

Maintain existing owners: MolSysMT supplies molecular representations,
preparation and general structural/interaction analysis; TopoMT supplies
topographic methods. The binding-domain component composes those tools for
association/interface questions and preserves their outputs and provenance.
Specialized numerical engines remain replaceable providers. PeptideMT retains
peptide design, eligibility, selection and scientific interpretation.

Changing a display/repository/package name and receiving new scientific
capabilities are separate decisions. For now source links, package identities,
accepted evidence and API names retain their actual DockingMT identity. Any
formal rename would need owner/MolSysSuite coordination and compatibility work.
Current HADDOCK3/Boltz-2 selection and the MolSysMT-team wait remain unchanged.

## Selection and recommendation

The investigator agrees to **HADDOCK3 and Boltz-2** as the first pair for the
fixed-identity MDM2–p53 preparation, then requests a discussion of reusable
public interfaces beyond that case. The proposed placement is **DockingMT for
both molecular docking and fixed-identity complex prediction**, with distinct
scientific operations and optional provider adapters. PeptideMT consumes those
operations in its peptide-specific design/evaluation workflow.

This applies the distributed-owner direction already accepted in
[MolI #84](https://github.com/uibcdf/moli/issues/84) and
[Praxis #18](https://github.com/uibcdf/praxis/issues/18). Fixed-identity complex
prediction and physical docking share the association-geometry domain, while
their input promises, algorithms and output semantics differ. A distinct method
does not automatically require another component.

## Public scientific operations and provider implementations

| Proposed operation | Scientific contract | Initial provider |
| --- | --- | --- |
| Physical docking | Prepared molecular partners, declared flexibility/site/restraints and sampling; produce association hypotheses and native phase/cluster scores | HADDOCK3 |
| Joint complex prediction | Fixed molecular identities, declared representation, optional MSAs/templates/constraints; predict coordinates of the complex, potentially changing every partner | Boltz-2 |
| Later complex refinement | A supplied complex and complete declared chemistry, with a separately reviewed physical protocol; preserve before/after structures and assessments | Provider/protocol not selected by this discussion |

Names such as `dock`, `predict_complex` and `refine_complex` illustrate the
different user intents, not adopted new functions or frozen signatures. Actual
API/result extensions require DockingMT owner design. Preserve expert access to
the operation directly, and allow PeptideMT or a Praxis Protocol to compose it.
Praxis retains methodology, applicability and binding/selection; it does not
need to become the model runtime or a mandatory import of the component API.

The conceptual flow is: investigator or PeptideMT workflow → DockingMT operation
→ optional provider adapter → faithful native result. Molecular transformations
and preparation call MolSysMT. Campaign interpretation, execution recording and
attribution retain Nextia/Recorda/Ackredit ownership.

Maintain one adapter implementation for an admitted operation and reuse it from
consumers. PeptideMT owns peptide eligibility, constraints, orchestration and
selection; it does not duplicate HADDOCK/Boltz invocation or general molecular
parsing. A convenience entry in PeptideMT would delegate to the same supported
operation. A native generator pipeline that internally invokes a predictor
remains its own provider protocol; do not silently substitute a separately
wrapped predictor and call it the original design pipeline.

## Actual source boundary and required owner work

Read-only inspection finds DockingMT local/remote source
`7845cd041faf4ec00854e98a8178af265af480bb`. The six-commit comparison from the
previously inspected `7b1139178ebad827e7b433cadbb34fc0f5467dad` contains no
`dockingmt/` runtime changes. Concurrent owner documentation is dirty and remains
untouched. Inspected runtime and architecture/engine documents match HEAD.

The [existing backend](https://github.com/uibcdf/dockingmt/blob/7845cd041faf4ec00854e98a8178af265af480bb/dockingmt/engines/base.py)
offers docking and optional fixed-pose scoring. The
[current molecular problem receiving](https://github.com/uibcdf/dockingmt/blob/7845cd041faf4ec00854e98a8178af265af480bb/dockingmt/core/problem.py)
requires coordinates for normal molecular inputs; current
[pose recovery](https://github.com/uibcdf/dockingmt/blob/7845cd041faf4ec00854e98a8178af265af480bb/dockingmt/core/results.py)
uses partner topology and pose-to-partner maps. Those existing contracts do not
establish a received sequence-input, moving-receptor multichain predictor.

Consequently, owner review must receive fixed identities with optional rather
than compulsory starting structures; explicit template/MSA/prior policy; all
predicted partner coordinates; frame/chain/residue/atom correspondence; and
native confidence at its proper scope. A search box or PDBQT cannot become a
mandatory condition for methods that do not use them. Reuse supported records
where suitable and extend or distinguish result types when semantics require
it; preserve current Vina behavior. This is a gap analysis, not an instruction
to redesign or implement the owner API now.

[DockingMT's engine strategy](https://github.com/uibcdf/dockingmt/blob/7845cd041faf4ec00854e98a8178af265af480bb/devguide/ENGINES.md)
already contemplates learned pose generators and multi-provider protocols.
Existing [#33](https://github.com/uibcdf/dockingmt/issues/33) carries the peptide
and unresolved cofolding needs. Reuse that triage route before any dedicated
owner proposal; no new issue/comment is published here or new release gate added.

## Optional runtime, scope and reuse

Integrating a provider means supporting an optional adapter and documented
execution route. It does not imply bundling the engine, CNS, Torch/CUDA or model
weights with DockingMT. Isolated CLI/container/library execution and saved-result
receiving retain separate applicability and evidence. Acquisition/disclosure,
licensing and hardware fit remain exact-profile questions.

The [pinned Boltz contract](https://github.com/jwohlwend/boltz/blob/b1ebfc46ecf57f5414e0d1a6f9027bbb122c53bc/docs/prediction.md)
supports several molecular modalities and separate affinity output. The first
DockingMT use proposed here exposes fixed-identity complex prediction. Single-
chain folding, ensemble sampling and affinity estimation remain different
scientific promises with their own owner/applicability decisions. The selected
peptide case does not admit Boltz's small-molecule affinity head.

Keep provider-specific technical code separable from the scientific operation.
If another independent component later genuinely needs the same Boltz execution
code, evaluate one optional shared adapter/support package under #84's measured
reuse criteria. PeptideMT calling DockingMT does not by itself demonstrate two
independent adapters or justify a new universal AI component. No general folding
or ensemble-sampling owner is assigned by this proposal.

## Full-chemistry endpoint and current boundary

Apply the [accepted provider-inclusive chemistry direction](mdm2_pose_provider_discussion_2026_11_11.md#accepted-provider-inclusive-chemistry-direction--2026-11-11):
native prediction → mapped completion of the approved target chemistry → suitable
refinement and/or complete-system assessment. Preserve native confidence and
scores with their original structures, and evaluate derivatives separately.

Point 1 remains with the MolSysMT team. HADDOCK3/Boltz-2 are selected for this
preparation; their exact profiles, public interfaces, resource allocation and
scientific qualification remain pending. AF2-Multimer remains a later reviewed
alternative. Two fixed-identity pose methods do not satisfy MolI #84's separate
predictor-versus-designer offline proving requirement. Existing accepted
resources, T0/T1a, historical custody and spent allowances remain unchanged.
