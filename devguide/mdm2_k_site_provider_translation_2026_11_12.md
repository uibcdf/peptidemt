# Accepted C15 annotation: provider-application proposal

Status: **C15 and consumer application direction accepted; owner realization
and complete operational profiles pending**,
2026-11-12 local date. Parent: [PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
[Accepted region and source basis](mdm2_k_site_proposal_2026_11_12.md).
[Adoption record](evidence/d52_mdm2_k_C15_adoption_2026_11_12.json).

## Current scheduling boundary — 2026-11-12

The investigator clarifies that BindingMT is developing BindingSite and
BindingInterface before the provider integrations. Retain the consumer direction
below while awaiting that work; it is not an active PeptideMT engine task.
PeptideMT now advances the independent [P4 source/assay eligibility review](mdm2_p4_experimental_eligibility_2026_11_12.md).
No provider-specific construction, execution or new owner post is commissioned.

## Consumer direction accepted; owner implementation remains separate — 2026-11-12

The investigator directs proceeding with the proposed consumer direction and reaffirms that HADDOCK3/Boltz-2 integration belongs to BindingMT. PeptideMT prioritizes reviewed collective regional HADDOCK guidance and native Boltz pocket conditioning without additional forced-pocket steering, with their different information disclosed. This accepts the consumer design direction, not a completed numerical profile, provider implementation or execution. BindingMT owns translation/adapters and public operation delivery; MolSysMT owns preparation/maps. P1 remains partial.
[Direction/authority record](evidence/d52_mdm2_k_application_direction_2026_11_12.json).
The earlier dated proposal/review sections preserve their then-pending status;
this later agreement selects the direction for owner review.

| Responsibility | Owner |
| --- | --- |
| MDM2–p53 question, permitted information, K/N separation, case acceptance and interpretation | PeptideMT/investigators |
| Reusable BindingSite application, native restraint/conditioning translation, HADDOCK3/Boltz-2 adapters and public operations | BindingMT, under existing #109/#110/#111 |
| Molecular preparation/chemistry/topology and original/prepared/provider correspondence | MolSysMT |
| Topographic findings, supports and analyses when needed | TopoMT |

PeptideMT records a consumer requirement and later invokes a received public
BindingMT operation. Native table/YAML generation, engine wrappers, model
integration and provider-specific controls belong in BindingMT. The consumer
source review does not commission a parallel implementation here or take over
the owner team's work. No owner source or public issue is modified by this record.

The first Boltz design direction is `force=false`; the conditioning labels and
distance prior remain explicit. No distance is chosen and no native input is
generated. The first HADDOCK direction asks for a defensible collective regional
application; it promises neither an existing compiler nor sufficient localization.
If that route is unsuitable, return the stronger active-list alternative to
scientific discussion. The current owner review and complete-profile receiving
remain necessary before any run.

PeptideMT can continue the remaining P1 information decisions independently,
starting with receptor structural/template information and flexibility. That
documentary discussion does not require implementing or executing either engine.

## Fixed scientific input

The investigator's instruction to proceed adopts the recommended C15 annotation
on 1YCR author chain A: Met50, Leu54, Leu57, Gly58, Ile61, Met62, Tyr67, Gln72,
His73, Val75, Phe91, Val93, His96, Ile99 and Tyr100. Its literature/1YCR ancestry
is explicit. Both tests retain the reference partner pose for evaluation; N
receives no C15 or derived localization. The fixed molecular hypothesis is unchanged.

The annotation identifies a candidate receptor region. It does not require every
member to contact the peptide, prohibit contacts outside it or provide a peptide
orientation. An abstract annotation is not yet an executable restraint. No
distance, atom expansion, accessibility filter, hard/soft setting or mathematical
regional-contact predicate is selected by this adoption.

## What the inspected provider documents establish

| Provider route | Documented behavior | Consequence for C15 |
| --- | --- | --- |
| HADDOCK active/passive AIR construction | [Official definitions](https://www.bonvinlab.org/haddock-restraints/active_passive.html) separate active from passive residues. The [best-practice guide](https://www.bonvinlab.org/software/bpg/restraints/) explains penalties for unmet active-interface restraints and possible random restraint removal. | Making all C15 residues active is additional scientific information. An AIR is an ambiguous distance/penalty construction; it is not automatically an exact logical regional predicate or a guarantee of realized contacts. Effective atom selections, ambiguity groups and exclusions need inspection. General guide/server settings are not adopted HADDOCK3 defaults. |
| Boltz pocket conditioning/enforcement | The [pinned official contract](https://github.com/jwohlwend/boltz/blob/b1ebfc46ecf57f5414e0d1a6f9027bbb122c53bc/docs/prediction.md) describes binder-to-each-listed-contact distance information and a separate `force` flag. Indices refer to the actual submitted sequence. | Listing all C15 residues introduces per-member binding labels/distance semantics. `force=false` does not make those submitted labels absent, nor establish an unguided N request. Actual influence/enforcement requires its own receiving. This initial source review selected no distance or force setting; the later consumer direction above prioritizes force=false without choosing a distance. |

Neither identical residue names nor a disabled enforcement flag establishes
equivalent scientific input across the providers. No translation file or native
restraint has been generated or tested.

## Recommended handoff and options for discussion

Retain the accepted regional intent and ask the owner to identify a public,
supported mapping with inspectable actual semantics. These are profile choices,
not new PeptideMT implementations:

| Option | Disposition |
| --- | --- |
| A: regional guidance matching the accepted information level | Preferred direction. BindingMT should propose the actual grouping/conditioning operation, its meaning, limitations and effective inputs. A faithful route is not assumed to exist merely from a sketch. |
| B: explicitly reviewed provider-specific K profiles | If the ordinary provider route adds stronger or different information, document it as a separate proposed K-H/K-B profile. Review what is added and its effect on the scientific comparison before adoption. Do not claim identical constraints. |
| Silent all-active/all-pocket conversion, subset selection or fallback | Does not implement the currently accepted annotation faithfully. No automatic narrowing, stronger per-residue claim or unguided fallback is authorized. |

An unresolved K mapping does not exclude a provider from PeptideMT. It identifies
a profile decision/owner capability to resolve; other admitted uses retain their
own scope. This preserves the provider-inclusive direction without silently
changing the information received in a particular test.

## Finite receiving obligations

Before adopting an actual K-H or K-B application, record:

- Complete source/prepared-system/actual-sequence correspondence through MolSysMT,
  retaining original addresses and generated chemistry. No offset or T0 index is
  assumed to be a current provider position.
- Exactly which C15 members/atoms are submitted, their declared role, whether
  they are candidates or individual requirements, and any omitted/added members.
- Any selected region definition, atom expansion, accessibility/neighbor policy,
  distance/units, ambiguity, weighting, conditioning/enforcement and stochastic
  restraint exclusion, with actual requested/effective values.
- Effective configuration and export inspection through the owner's public
  operation, including unsupported/missing-map/contradiction outcomes. A metadata
  label alone is not proof that the provider receives the intended information.
- Independent N construction without C15, derived boxes/crops/restraints or K
  results. General-domain rules and shared holo/templates keep their own reviewed
  provenance; source peptide geometry stays outside prediction inputs.

BindingMT [#109](https://github.com/uibcdf/bindingmt/issues/109) and
[#110](https://github.com/uibcdf/bindingmt/issues/110) retain provider operations;
[#111](https://github.com/uibcdf/bindingmt/issues/111) retains the shared site
declaration/application boundary. Missing generic molecular operations remain
MolSysMT work. These are existing owner handoffs; no new post or implementation
is made by this document.

## Native translation review: concrete choices — 2026-11-12

This later review specifies the available upstream seams and the choices to
discuss. It adopts no application or numerical parameter. Evidence is static
source/document inspection, not an imported provider, generated restraint,
installed API qualification or observed model behavior.

### What the actual upstream source adds

**HADDOCK3, `29a37103bb4648f3e4c3245cefa8c7ffadc1c431`.** Its
[AIR generator](https://github.com/haddocking/haddock3/blob/29a37103bb4648f3e4c3245cefa8c7ffadc1c431/src/haddock/libs/librestraints.py#L225)
emits one assignment per active residue, with ambiguity over the other partner's
active-plus-passive population. The
[public command](https://github.com/haddocking/haddock3/blob/29a37103bb4648f3e4c3245cefa8c7ffadc1c431/src/haddock/clis/restraints/active_passive_to_ambig.py#L65)
rejects both active lists empty. Merely labelling C15 and the peptide passive
therefore supplies no regional guidance through this route. Making the entire
peptide active instead moves the individual-residue assumption to the peptide;
it does not remove it. The
[peptide tutorial](https://www.bonvinlab.org/haddock3-user-manual/docking_scenarios/prot-peptide.html)
uses active receptor-site residues and a passive peptide; it is an available
protocol pattern, not proof that C15 members meet its scientific prerequisites.

The pinned [rigidbody settings](https://github.com/haddocking/haddock3/blob/29a37103bb4648f3e4c3245cefa8c7ffadc1c431/src/haddock/modules/sampling/rigidbody/defaults.yaml#L21)
accept external restraint tables, expose their scale, and document random removal
controlled by `randremoval`/`npart`. The observed defaults describe removal of
half the ambiguous restraints; they are not our selected settings. A custom
collective assignment would need an explicit policy to avoid losing the intended
guidance. Other workflow stages need their own resolved configuration. A penalty
and random exclusion are not guaranteed contacts or a fixed common input on
every sampled structure.

**Boltz-2, `b1ebfc46ecf57f5414e0d1a6f9027bbb122c53bc`.** Its
[parser](https://github.com/jwohlwend/boltz/blob/b1ebfc46ecf57f5414e0d1a6f9027bbb122c53bc/src/boltz/data/parse/schema.py#L1527)
retains the contact members, distance and force flag separately. Its
[token feature construction](https://github.com/jwohlwend/boltz/blob/b1ebfc46ecf57f5414e0d1a6f9027bbb122c53bc/src/boltz/data/feature/featurizerv2.py#L709)
sets directional binder/pocket labels and distance thresholds without checking
`force`; the [conditioning encoder](https://github.com/jwohlwend/boltz/blob/b1ebfc46ecf57f5414e0d1a6f9027bbb122c53bc/src/boltz/model/modules/trunkv2.py#L34)
encodes those fields. Thus `force=false` retains learned conditioning, including
a numerical distance prior. It does not impose a proven hard bound or guarantee
that every labelled residue contacts in an output.

The separate [potential-feature construction](https://github.com/jwohlwend/boltz/blob/b1ebfc46ecf57f5414e0d1a6f9027bbb122c53bc/src/boltz/data/feature/featurizerv2.py#L2059)
skips entries with `force=false`. For forced pockets it constructs a separate
atom-pair union for each selected receptor token against binder atoms. The
[potential](https://github.com/jwohlwend/boltz/blob/b1ebfc46ecf57f5414e0d1a6f9027bbb122c53bc/src/boltz/model/potentials/potentials.py#L653)
uses those groups with a soft aggregation and schedules. This is not one union
over interchangeable C15 receptor members. Effective steering configuration and
numerical satisfaction still require later owner receiving; this inspection
does not establish either. No custom region-wide disjunction was identified
in the inspected public pocket/contact schema; this is a bounded observation,
not a claim that no alternative algorithm could be developed.

### Concrete options, benefits and scientific costs

Local labels below identify discussion options, not new public API names or
additional commissioned runs.

| Option | Information and benefit | Cost / unresolved requirement |
| --- | --- | --- |
| H-regional: collective ambiguous guidance between the admitted peptide population and C15 | Closest proposed direction to a candidate region without selecting individual required residues. The external-table seam exists upstream. | BindingMT must review the actual atom selections, grouping, distance aggregation, population-size sensitivity, numerical scale and restraint-removal policy. One weak collective condition may localize poorly or admit irrelevant encounters. No faithful compiler or qualified restraint is claimed. |
| H-active: C15 active, admitted peptide passive | Conventional documented HADDOCK pattern, with per-active assignments inspectable. | Adds individual active-residue assumptions to the annotation; exposure/admission must be checked on the actual prepared receptor. Random removal changes the applied subset. Neither automatic filtering nor an answer-informed subset is selected. |
| B-conditioned: C15 in the native pocket field, `force=false` | Existing upstream route with learned site guidance and no additional forced-pocket potential features. First Boltz application to discuss if a native approximate encoding is acceptable. | Labels each submitted member and supplies a distance prior; this is more specific than a bare regional annotation. Its effect is learned, not a guaranteed restraint. Actual sequence maps and distance selection remain open. |
| B-steered: native pocket field with `force=true` | Adds explicit inference-time steering toward the submitted pocket information. | Further methodological choice, per-contact grouping and additional effective steering parameters. Satisfaction is still to be measured. No current scientific requirement selects this stronger application. |

The preferred scientific intent remains regional. Recommend first asking the
BindingMT owner whether H-regional has a defensible supported realization;
retain H-active as an explicitly stronger alternative. For Boltz, recommend
reviewing B-conditioned before adding B-steered. These recommendations do not
adopt either route or force their effective information to be identical. If
native approximate applications are selected, record distinct K profiles and
interpret them as methods used with their disclosed priors. Within-method K/N
comparisons need their own controlled information ledger; a raw cross-provider
score/rank comparison would not isolate engine quality or site guidance.

Changing a distance, selecting individual residues, adding a box, choosing
reference pairs or running several pocket subsets is additional methodological
work. No value is selected merely because upstream documents a default. Using
C15 only to filter/rank otherwise unguided predictions is a different application
and must be labelled separately from guidance during prediction.

### Owner status, finite handoff and next decision

Live inspection still finds [#109](https://github.com/uibcdf/bindingmt/issues/109)
and [#110](https://github.com/uibcdf/bindingmt/issues/110) open with zero comments.
At the inspected BindingMT `630f6d6f5595723135fb934d0afdefeea5dce8b2`, the
[#111 work plan](https://github.com/uibcdf/bindingmt/blob/630f6d6f5595723135fb934d0afdefeea5dce8b2/devguide/binding_site_implementation_plan.md)
still records BindingSite runtime implementation as pending. Its
[design](https://github.com/uibcdf/bindingmt/blob/630f6d6f5595723135fb934d0afdefeea5dce8b2/devguide/binding_site_design.md)
already separates membership from application and requested/resolved/exported
information from execution/enforcement. Source availability is not a received
HADDOCK3/Boltz-2 integration. Concurrent owner work is preserved.

The existing issues are the appropriate routes for the consumer requirement:
retain the approved C15 annotation, disclose any extra native assumptions, allow
an inspectable proposed application before execution, and preserve unsupported
or partial outcomes. Later owner controls should show the exact exported member
maps and roles; no-active HADDOCK refusal; Boltz conditioning with force off;
separate force-on features; and independent N payload/cache construction without
C15, derived localization or K outputs. These are proposed receiving examples,
not implemented tests or new universal receipt prerequisites. No new issue or
comment is published in this review.

**Next scientific discussion:** whether K should first use a reviewed collective
HADDOCK application and native Boltz conditioning, explicitly acknowledging their
different information, or accept the stronger conventional HADDOCK active-list
application. Choose those meanings before distances, weights and execution plans.
HADDOCK and Boltz remain eligible providers while these applications are pending.
The MolSysMT preparation wait, reference-pose isolation, remaining P1 fields and
separate resource/execution review remain unchanged.

## Current continuation boundary

C15 and the consumer application direction above are accepted. BindingMT owns
the pending realization and effective numerical profile; P1-B and P1 remain
partial. No provider implementation is assigned to PeptideMT. Receptor-template enforcement/flexibility, independent
peptide starts, MSAs and matched-information policies also retain their existing
decision points. No new molecular preparation, site geometry, engine acquisition,
model/GPU execution or scientific acceptance follows from recording this choice.
