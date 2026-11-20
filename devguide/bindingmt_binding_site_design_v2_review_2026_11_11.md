# Consumer review of BindingSite revision 2, audited edition

Status: **documentary review delivered; recommendation for discussion, not API
acceptance or executed consumer receiving**, 2026-11-11.
Owner: [BindingMT #111](https://github.com/uibcdf/bindingmt/issues/111).
Consumer: [PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
[Source/status record](evidence/d52_binding_site_v2_review_2026_11_11.json).

## Later authorized consumer response

The investigator explicitly authorizes revising and publishing the response to audited revision 2. [PeptideMT's contribution in BindingMT #111](https://github.com/uibcdf/bindingmt/issues/111#issuecomment-6814181022) is published and read back exactly, with project attribution. It considers the four earlier design concerns incorporated in `c299cd5` and recommends bounded B/C implementation/receiving, preserving scoped owner agreements, case-P information policy and actual consumer adoption. This is favorable design feedback, not runtime/API qualification, a frozen shared schema or a new MDM2/scientific decision.
[Publication record](evidence/d52_binding_site_v2_reply_publication_2026_11_11.json).
The earlier no-public-reply statement describes the review-only phase; its
source observations, specimen checks and original receipt remain unchanged.

## Exact material reviewed

Use the audited revision at **`c299cd5cfacd737f785d65814da026f63bdbb777`**,
not the initial second draft at `54cfab9`:

- [Complete design](https://github.com/uibcdf/bindingmt/blob/c299cd5cfacd737f785d65814da026f63bdbb777/devguide/binding_site_design.md), all fourteen sections.
- [Request-by-request audit and worked cases](https://github.com/uibcdf/bindingmt/blob/c299cd5cfacd737f785d65814da026f63bdbb777/devguide/binding_site_review.md), all seven sections.
- [Manifest](https://github.com/uibcdf/bindingmt/blob/c299cd5cfacd737f785d65814da026f63bdbb777/devguide/examples/binding_site_review/manifest.json) and all three authored JSON specimens: annotation, center-only finding and resolved region.
- [Updated delivery comment](https://github.com/uibcdf/bindingmt/issues/111#issuecomment-6813017207) and the current issue header identifying this edition.

The [revision-1 assessment](bindingmt_binding_site_design_review_2026_11_11.md)
remains historical. This review compares the new design with the four requests
actually published in our [consumer contribution](https://github.com/uibcdf/bindingmt/issues/111#issuecomment-6811981030).
No owner source, environment or proposed operation was executed or changed.

## Assessment and disposition of our requests

**The revision substantially answers PeptideMT's four requests at design level.**
Recommend acknowledging that coverage and progressing toward the agreed bounded
implementation/receiving profiles rather than reopening the general architecture.
Documentary inclusion, shared acceptance, implementation and qualified use remain
different milestones.

| PeptideMT request | What is now concrete | What remains |
| --- | --- | --- |
| R1: normal scientific definition/evidence API | Factories accept definition/evidence profiles; public immutable operations and a complete example cover authorship, inspection, save/read and reinterpretation. Exact record/definition/view references preserve the observation's old claim association | Implement and exercise the public route. A revised interpretation must not silently retarget old evidence or become a new measurement |
| R2: scoped molecular handshake and coverage | Descriptor/check tables and worked case R distinguish requested/resolved/exported populations, insertion codes/gaps, extraction/permutation, explicit expansion and generated members. Geometry, correspondence and finding applicability are separate guarantees | MolSysMT agreement on actual admitted descriptors/checks and source-pinned native receiving. Authored maps/outcomes do not authenticate a source |
| R3: information actually consumed | Main section 8.1 and worked case P specify final supplied/absent payload controls with evaluation data present. Export/submission observations are distinguished from execution/enforcement evidence | PeptideMT defines the permitted-information case; implemented boundary tests must inspect effective payloads. No black-box influence or universal leakage guarantee is claimed |
| R4: non-box receiving and meaning | Direct `resolve_region` exchange avoids a compulsory box. Candidate sets, alternative contacts, per-entry proximity, pair restraints and placement semantics retain separate future profiles | Actual HADDOCK3/Boltz-2 translation/enforcement stays in #109/#110; it does not block the data-only core |

The evidence-reference correction is particularly useful: reusing an observation
for a revised claim is an explicit interpretation/association, while its original
association stays tied to its parent record. Similarly, documenting exported
inputs does not falsely establish how an external model internally used them.
These are concrete improvements beyond adding fields to a sketch.

## Significant change: definition, structure and ensemble scope

Revision 1 centered on one contextual occurrence. Revision 2 explicitly separates
a site's definition/scope from attributed realizations on selected molecular
structures and any recorded ensemble coverage. This is a material design
refinement prompted by the owner maintainer, not a received new scientific
operation in PeptideMT.

The direction is appropriate for molecular flexibility. A residue annotation
need not own coordinates or assert geometric accessibility in every conformation.
A structure-dependent criterion can produce a finding on one structure, a
criterion-scoped evaluated-empty result on another and no evaluation on a third.
Those states must remain distinct. Detector-local feature IDs do not establish
cross-structure correspondence, and prevalence does not become binding probability.

Ordinary molecular coordinates stay in `molsysmt.MolSys`; site-owned geometry
and separately captured native artifacts have explicit custody. Saving a site
does not freeze a mutable MolSys or copy its trajectory automatically. Original
and captured structure indices/state associations remain separate. This is
useful for destination provenance and later reproducibility.

Support reviewing these semantics now while keeping the first implementation
small: annotations, elementary geometry, saved replay and a selected-structure
application. Dynamic detection, aggregation/tracking, pharmacophore dynamics and
ensemble qualification remain separately received work. A state selector is a
query policy, not a chemical preparation or a change to our approved 1YCR hypothesis.

## Cross-owner examples and practical limits

The audit provides more than prose. Case T sketches the current TopoMT
ProviderRecord/run seam with an explicitly BindingMT-owned receiving profile;
unavailable mapping and center-only geometry are retained without invented
extent or volume. Input/query dependency coverage beyond lining atoms remains
necessary when claiming a finding applies to a changed source.

Case H shows direct regional membership → explicit chemical recognition context
→ native feature inventory → selected hypothesis, plus owner-native IO and
saved association. S0 → H → S1 avoids circular content digests and reverse
dependencies; later unrelated views do not retarget the old hypothesis.

The documented PharmacophoreMT capture limit is **256 total source atoms**, not
256 selected atoms, with separate feature/observation bounds. That small receiving
profile must not be assumed to accept the complete 1YCR-derived system. Larger
source persistence or a carefully mapped extraction requires owner qualification.
This is a disclosed limitation of that route, not a blocker for BindingSite's core
or a reason to exclude partial provider predictions.

## What to close before each applicable implementation boundary

1. **Minimal molecular guarantee:** agree with MolSysMT what a successful scoped
   match establishes for the chosen static profile, what remains caller trust,
   and what causes missing-proof/contradiction refusal. Do not require all of
   #624 or unrelated full chemistry merely to retain a readable declaration.
2. **Our information policy:** instantiate case P for the eventual admitted K/N
   regime, distinguishing source/prior/evaluation artifacts and the actual
   export boundary. The exact MDM2 region and other P1 fields remain open.
3. **Small B/C receiving:** select one existing TopoMT saved record that really
   supports the chosen application and one admitted small pharmacophore example.
   Keep their increments independently closable; qualify exact public calls,
   source/artifact versions, state/index forwarding, persistence and limitations.
4. **Scope discipline:** review the structural/ensemble reference semantics
   without making every dynamic operation, consumer or future geometry profile
   a prerequisite for static declaration and receiving. Shared acceptance and
   per-consumer adoption retain their separate records.

These are acknowledged owner decisions and future receiving obligations, not
newly discovered reasons to demand another broad redesign. The separate
BindingInterface discussion in #112 remains distinct; this edition does not
implement or freeze that possible object.

## Verification and recommended next contribution

All three fetched JSON specimens parse, match their manifest SHA-256 values and
explicitly identify themselves as proposed examples, not runtime outputs. This
local check establishes public-file integrity and evidence labels only. We did
not load their quantities through a scientific library, validate a released
BindingMT schema, execute the sketches or perform molecular/model calculations.
The owner's documentation/quantity-codec checks retain their own scope.

Recommend responding that our four requests are incorporated at design level,
recognizing the audited corrections and the definition/realization refinement.
PeptideMT's useful next input is a concrete permitted-input specification for
case P, followed by implemented source-pinned receiving when available. An exact
API/class/schema, scientific method, MDM2 site or run is not approved by this
review. No new public reply is made in this phase; historical source/publication
receipts, accepted campaigns and native artifacts remain intact.
