# Consumer review of BindingMT's binding-site design

Status: **review delivered; recommendations for discussion, no design acceptance
or consumer qualification**, 2026-11-11.
Owner request: [BindingMT #111](https://github.com/uibcdf/bindingmt/issues/111).
Consumer: [PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33),
[D52 P1 information contract](d52_p1_information_contract_2026_11_11.md).
[Review source/status record](evidence/d52_bindingmt_site_design_review_2026_11_11.json).

## Later revision-2 disposition

The owner has delivered audited revision 2 at `c299cd5`. Read the
[current consumer assessment](bindingmt_binding_site_design_v2_review_2026_11_11.md):
the four requests below are now addressed at design level, with concrete owner
agreements and executed receiving still separate. This revision-1 review and its
original receipts retain their historical meaning.

## Later authorized publication

The investigator explicitly authorizes the revised review contribution and asks that its PeptideMT origin be stated. [The comment in BindingMT #111](https://github.com/uibcdf/bindingmt/issues/111#issuecomment-6811981030) is published and read back with an exact body match, including the PeptideMT development attribution and repository link. It supports the proposed direction and requests scoped scientific/API/context/consumer clarifications. It does not freeze the API/schema, qualify a consumer or choose the MDM2 site; no scientific execution follows.
[Publication record](evidence/d52_bindingmt_site_feedback_publication_2026_11_11.json).
The publication uses the investigator-reviewed revision of the draft. Earlier
no-publication statements below describe the source-review phase; its original
receipt remains unchanged.

## Reviewed reference and conclusion

The investigator requests a critical consumer review and then asks for a fresh
read after the issue's document reference is updated. The refreshed issue now
places the [complete design at immutable commit
`0ab5102`](https://github.com/uibcdf/bindingmt/blob/0ab5102e9221f42894a22dc27a0ee4570923d8d9/devguide/binding_site_design.md)
at its beginning. All fourteen sections and the [owning design record](https://github.com/uibcdf/bindingmt/blob/0ab5102e9221f42894a22dc27a0ee4570923d8d9/devguide/pending_proposals/binding_site_public_contract.md)
were read. The second retrieval matches the first document bytes; the new issue
header points to that same reviewed draft. The
[delivery comment](https://github.com/uibcdf/bindingmt/issues/111#issuecomment-6809934713)
is supporting status, not a substitute for the document.

**Recommend endorsing the architectural direction and bounded staging, while
closing a few concrete public-contract questions before freezing the core.**
The proposal is substantially aligned with the request and suitable for our
preparation. It is a detailed design, not an implemented or scientifically
qualified capability. The first core/box increment will not alone supply the
HADDOCK3/Boltz-2 routes required by the later PeptideMT experiments.

## Strengths and request coverage

| Requested concern | Assessment of the reviewed design |
| --- | --- |
| Provider-neutral binding-site meaning | Strong alignment: one contextual declaration with several views, separate scientific definition/evidence and explicit applications |
| Incomplete knowledge | Explicit distinction between unresolved/partial membership, absent representation, evaluated empty and failed/unsupported operations |
| Identity, units and lifecycle | Detailed direction, including source numbering, frame/state context, immutable derivations, transforms and honest scope of source guarantees |
| Useful initial delivery | Coherent small core and existing BoxRegion integration, with richer supports received as qualified/opaque references instead of fabricated geometry |
| Interchange and dependencies | Portable records, controlled optional payloads and different replay levels; no reverse mandatory dependency or universal geometry framework |
| Consumer information policy | Explicitly keeps supplied-site and absent-site applications separate and leaves information eligibility with the scientific consumer |
| Ownership and evidence maturity | Preserves MolSysMT/TopoMT/PharmacophoreMT specialties and separates conceptual review, runtime implementation and actual consumer adoption |

In particular, a single immutable BindingSite is a reasonable public choice; the
working `site_by_*` names need not become eight unrelated class hierarchies.
Reusing BoxRegion for the initial application is appropriate when its new
derivation profile is separately validated and historical box behavior remains
intact. A copied or transformed declaration retaining its parent makes scientific
changes auditable. None of these choices requires a new component or shared
runtime library.

## R1 — Complete the public path for scientific definition/evidence

**Priority: clarify before freezing the core API.** The design specifies readable
definition/evidence fields and a record envelope, but its ordinary factory
signatures/examples mainly show membership/geometry creation. They do not yet
demonstrate how a consumer supplies an already known scientific criterion and
attributed evidence through the normal public API.

Request one complete public example: create a source-addressed annotation or
contact-derived declaration, supply its criterion/parameters and evidence,
inspect the claim actually represented, save/read it and revise the scientific
interpretation immutably. A factory argument, a reviewed constructor or a
focused derivation operation could provide this; no particular spelling is
required. Building an entire versioned record dictionary by hand should not be
the only ordinary route.

The existing default of a manual hypothesis with unknown biological support is
appropriate when evidence is absent. The example should establish how explicitly
provided evidence is received without automatically promoting a geometric
observation into demonstrated binding. This is a completion of the API sketches,
not an allegation that the conceptual distinction is missing.

## R2 — Close the scoped molecular-context handshake with a consumer example

**Priority: settle for each exercised application before its implementation is
qualified.** The draft already identifies this as an owner-review decision. Its
`require_match` default and restricted `declared_frame` alternative are sensible.
Keep those guarantees narrow and testable rather than call all site information
verified.

Request a compact, owner-supported source/address/frame/state profile and worked
cases for a matching source, absent proof and contradictory correspondence.
Use a synthetic numbering gap/insertion code, reordered/extracted groups/atoms
and a generated terminal group. Demonstrate original addresses → resolved
membership → membership actually used by the application, preserving unmapped
entries and causes. An explicitly partial application needs its actual coverage
and changed meaning recorded; it must not silently become the original complete
request.

For PeptideMT this covers the general class of source-to-prepared-fragment and
provider sequence mapping. It selects no real MDM2 site or chemistry. Coordinate
agreement does not prove chemical-state equivalence, while a coordinate-only
operation need not demand unrelated full chemistry qualification. Reuse MolSysMT
operations and agree the concrete supported versions; do not make the complete
MolSysMT #624 snapshot/collection proposal a new unconditional prerequisite.

## R3 — Make information actually consumed auditable

**Priority: explicit consumer receiving case; establish the record seam in the
core/application contract.** The draft correctly assigns permitted-information
policy to PeptideMT and already requires independent supplied/absent-site cases.
It should not become a general access-control or leakage-certification system.

Refine the application example to show which view/entries and derivations were
actually consumed, with a reference to the applicable consumer information
policy where supplied. Original/evaluation evidence may remain recoverable for
provenance; it must not thereby enter the provider's generation payload.

Propose one synthetic control containing an evaluation-only reference and more
than one view: the supplied-site request exports only its admitted information,
and a separate absent-site request consumes none of those site cues. Read/load
and previous requests must not activate an application. Inspect the actual
serialized/provider-boundary payload, not only a top-level `site=None` flag.
This makes our K/N requirement testable without executing a model or choosing a
native contact set.

## R4 — Keep the later non-box provider acceptance explicit

**Priority: later #109/#110 receiving, not a blocker for the bounded data-only
core or a demand to implement those engines in #111.** The design explicitly
separates declaration from application and acknowledges provider-specific
semantics; that is the correct boundary.

For later receiving, show that a residue/group view can feed a non-box operation
directly. Declare whether membership supplies candidate locations, an ambiguous
alternative contact, per-entry mandatory proximity or specific partner-pair
requirements. Record requested versus effective strength, quantifiers and actual
enforcement. Exact thresholds/force choices belong to reviewed protocols.

An enclosing region also needs its provider meaning stated: geometric support,
sampling/reference-point domain and permitted partner placement are not
automatically equivalent. A valid box conversion does not settle the physical
sampling policy for a flexible peptide. These are continuation requirements,
not omitted promises of an already delivered adapter.

## What should not be added as a new prerequisite

- Numerical implementations for all surface/volume/composite representations,
  all providers, clustering or every ensemble operation before the first core.
- A universal site score, cutoff, automatic biological-function promotion or
  general scientific evidence service.
- A package-wide lazy-import rewrite: the draft accurately distinguishes plain
  record inspection from BindingMT's current core installation dependencies.
- A new private MDM2 campaign, molecular preparation, model/GPU execution or
  repetition of accepted T0/T1a/HydrAMP evidence to review a data contract.
- Requiring all consumers to import BindingMT or altering their existing site/
  feature concepts merely because the catalogue uses the word site.

## Recommended disposition and next step

Support the proposed single contextual entity, separate planes, immutable
lifecycle, portable interchange and independently closable stages. Ask the owner
to add the R1 public scientific-authorship example and close the exercised R2
handshake before freezing the first API. Carry R3 as a concrete consumer-control
case and R4 into the existing provider issues. Preserve ordinary-use ergonomics:
a researcher with a simple region should not manually assemble the whole schema.

PeptideMT can prepare a small synthetic consumer fixture/specification while
owner review proceeds; actual execution and owner implementation remain separate
work. Shared-meaning review and MolSysSuite adoption still need their explicit
record. No new implementation or architecture acceptance is supplied by this
review, and the exact MDM2 P1-B choice remains open.

Only source/documentary review and local documentation checks were performed.
No owner source, public issue/comment, installed environment or scientific
artifact was changed. The owner's reported documentation checks do not establish
a working BindingSite API or qualify our future provider input.
