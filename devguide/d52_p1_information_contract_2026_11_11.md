# P1 information contract: two ordered MDM2-p53 structural tests

Status: **partial; K/N order, C15 and consumer application direction accepted;
owner realization and other information profiles pending**, updated 2026-11-12.
Parent: [PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
Plan: [D52 P1–P10](d52_continuation_plan_2026_11_11.md).
[Decision and source record](evidence/d52_p1_information_2026_11_11.json).

## Current owner wait and independent continuation — 2026-11-12

The investigator clarifies BindingMT is working on BindingSite/BindingInterface before providers and redirects PeptideMT to an independent front. The [first P4 experimental-eligibility review](mdm2_p4_experimental_eligibility_2026_11_12.md) starts the already planned source/assay gap ledger. Saved T1a fields distinguish the p53 17–28 competitor from the 15–29 immobilized tracer and the selected 17–29 structural analogue. No new molecular/assay cohort or independent benchmark is adopted. Provider work waits with BindingMT; existing C15/application and chemistry decisions are preserved. [Authority/source record](evidence/d52_p4_experimental_eligibility_2026_11_12.json).
P1 remains partial. Its previously accepted choices are retained; current effort
moves to P4 rather than assuming immediate provider implementation.

## Accepted consumer direction and ownership — 2026-11-12

The investigator directs proceeding with the proposed consumer direction and reaffirms that HADDOCK3/Boltz-2 integration belongs to BindingMT. PeptideMT prioritizes reviewed collective regional HADDOCK guidance and native Boltz pocket conditioning without additional forced-pocket steering, with their different information disclosed. This accepts the consumer design direction, not a completed numerical profile, provider implementation or execution. BindingMT owns translation/adapters and public operation delivery; MolSysMT owns preparation/maps. P1 remains partial.
[Direction record](evidence/d52_mdm2_k_application_direction_2026_11_12.json).
PeptideMT continues the remaining information decisions while BindingMT handles
its provider work. Earlier dated sections retain their historical scope.

## Accepted C15 annotation; provider application next

The investigator directs proceeding with the recommended C15 annotation for K. [C15 and its explicit literature/1YCR ancestry](mdm2_k_site_proposal_2026_11_12.md) are now accepted on author chain A, including Gln72. C14 remains proposal history. This adopts a candidate receptor region, not fifteen mandatory contacts, a provider restraint or execution. [Provider-application options](mdm2_k_site_provider_translation_2026_11_12.md) identify stronger native semantics and the finite mapping/parameter decisions still open. P1-B application and the rest of P1 remain partial; N excludes C15/derived localization and both tests reserve reference peptide geometry for evaluation.
[Adoption record](evidence/d52_mdm2_k_C15_adoption_2026_11_12.json).
Earlier dated review/proposal sections below preserve their then-pending scope.

## Accepted P1-A decision and scientific questions

The investigator explicitly chooses **two distinct tests**, in this order:

| Test | Supplied site information | Scientific question | Current disposition |
| --- | --- | --- | --- |
| K: site-informed | Accepted C15 receptor annotation; operational translation remains pending | Can the fixed partners be placed/refined into a useful structural hypothesis when the binding region is provided? | Region adopted; provider application under review |
| N: no supplied site | Withhold explicit binding-site information | Can the method locate the association region and produce the complex geometry without that supplied site? | Separate subsequent test selected for design |

This accepts problem separation and sequencing. It does not commission two runs,
double an allowance, choose thresholds or freeze the remaining profiles. The
same fixed molecular identities/chemistry remain in scope. The question used the
observed holo receptor as its starting context; no apo/predicted/new receptor
source is selected. Exact template use/forcing and how receptor information is
controlled between tests remain explicit decisions.

## What holo and site information contribute

Holo means the receptor coordinates were observed in a bound complex. Removing
the peptide leaves a receptor conformation that already reflects that context.
The [official 1YCR entry](https://www.rcsb.org/structure/1YCR) identifies the
MDM2–p53 complex and revision 1.5. Its accessible primary-citation abstract
describes a hydrophobic cleft and p53 residues Phe19/Trp23/Leu26. Those peptide
positions are not a sourced receptor-residue list and do not settle our site
declaration. No receptor contact set is calculated here.

Giving a receptor binding region supplies localization information. It need not
supply a peptide pose, residue-pair contacts or distances. The accepted **C15 regional annotation** supplies localization without native
peptide coordinates, native torsions or answer-specific pair distances. Its
literature/1YCR ancestry is explicit. Prepared-source correspondence and actual
provider semantics/strength remain to agree; region membership itself requires
no every-member contact or exclusion of other contacts.

Test N withholds the supplied site. It does not establish a blind or unseen
benchmark: holo geometry, learned priors, training/template exposure and human
inspection remain relevant. Recommend preserving other admitted information
where meaningful to isolate site guidance, but the exact matched-information
profile still needs review. The two tests remain separate scientific questions.

## Information ledger to complete progressively

| Information item | Status / next obligation |
| --- | --- |
| Molecular identity/view | Inherited fixed observed A25–109/B17–29 and approved capped/state/stereo analogue; no source or chemistry reselection |
| K before N | Accepted P1-A decision; each receives separate input/configuration/evaluation records |
| Receptor conformation | Holo source is the current case context; exact prepared carrier, flexibility and template treatment remain to be received |
| K site declaration | C15 regional membership/source/granularity accepted; prepared/provider maps and operational strength remain pending |
| N site exclusion | No explicit site cue; exact audit must cover restraints, boxes/crops, templates, initialization and reused K outputs |
| Reference peptide structure | Reserved for evaluation; absent from generation payloads and initial conformers |
| Peptide starts | Independent MolSysMT-owned construction; families/counts and any secondary-structure prior pending |
| MSAs | Artifact/source eligibility, pairing, depth/cropping and peptide context pending; no single-sequence default adopted |
| External acquisition | No MSA query, template search, model request or molecular disclosure performed; any route needs its own reviewed input policy |
| Between-test comparability | Exact held-constant information and unavoidable provider differences pending; equal file counts do not prove equal priors |

## Provider semantics observed in official documentation

The [HADDOCK3 peptide example](https://www.bonvinlab.org/haddock3-user-manual/docking_scenarios/prot-peptide.html)
uses a supplied receptor site with active/passive ambiguity and an independent
peptide conformer ensemble. It also includes reference-based evaluation stages.
This supports the feasibility of a site-informed protocol; it is not our chosen
configuration. Its conformer choices, secondary-structure restraints, sampling
counts and reference evaluation are not automatically adopted. Future owner
receiving must separate generation from reference evaluation and inspect the
effective configuration rather than copy a tutorial wholesale.

[Official restraint documentation](https://www.bonvinlab.org/haddock-restraints/active_passive.html)
distinguishes active interaction requirements from passive candidate neighbours.
A receptor-region declaration therefore needs a reviewed translation; labelling
every pocket-lining residue active could supply a stronger claim than intended.

The [pinned Boltz prediction contract](https://github.com/jwohlwend/boltz/blob/b1ebfc46ecf57f5414e0d1a6f9027bbb122c53bc/docs/prediction.md)
supports pocket information and optional protein-chain templates. The template
and pocket each have a separate forcing option. Making receptor coordinates
available is distinct from enforcing a fixed receptor conformation. Model-side
sequence-relative residue indices also need verified MolSysMT correspondence to
source IDs. No threshold, force setting, contact pair or MSA option is selected.

Both providers can represent site information in documented ways, with distinct
semantics. Source documentation does not qualify the future DockingMT API,
installed profile, chemistry or numerical behaviour. We must record any
differences in actual information instead of forcing an artificial equivalence.

## Prevent explicit reference/site transfer between tests

These are proposed receiving obligations to operationalize the accepted questions:

- Keep the immutable full reference in an evaluation-only carrier. The existing
  incomplete intermediate contains native peptide coordinates and is not a
  prediction template/input.
- A future receptor template physically excludes the reference peptide; chain
  selection metadata alone does not establish isolation. Retain receptor source
  IDs and explicit template mappings.
- K uses only its reviewed site declaration and admitted priors; no hidden native
  peptide coordinates, torsions, initial placement or answer-specific distances.
- N has no site-centred box/crop, pocket list, site-derived restraint or template
  peptide. Its inputs do not reuse K's predicted poses, selected contacts,
  narrowed search region or answer-informed initialization.
- Freeze the N policy before using K's results to modify it. Using the same case
  sequentially still leaves human/method-development exposure, which must be
  reported rather than erased by that procedural control.
- Explicitly review residual priors such as receptor shape, fragment selection,
  peptide conformation, MSA/template exposure and model training. No-supplied-site
  is a factual input label, not a guarantee of information absence.

No carrier is extracted or assessed by molecular computation in this P1 review.
Actual isolation/maps and provider configuration belong to later receiving.

## P1-B expanded review — catalogue requested, 2026-11-11

The investigator asks how the community and MolSysSuite define a site and then requests a catalogue with clear `site_by_residues`/`site_by_atoms`/`site_by_box`/`site_by_sphere` notation. The [cross-component review](binding_site_consensus_review_2026_11_11.md) is delivered for discussion. It separates representation, defining criterion/provenance and protocol application, reusing existing owner contracts. Exact API names and a common schema remain unaccepted. No MDM2 residue list, contact cutoff, box, sphere or restraint is calculated/selected. The earlier coarse-patch recommendation remains pending; the catalogue request does not accept it or close P1-B.

The later investigator-authorized [BindingMT #111](https://github.com/uibcdf/bindingmt/issues/111) requests implementation of the reusable site catalogue/public API and an owner-reviewed suite adoption route. The public issue is verified; its details await owner review and delivery. No exact MDM2 membership, cutoff, representation choice or provider constraint is accepted by publishing it.

The [consumer review of the published BindingMT design](bindingmt_binding_site_design_review_2026_11_11.md) is now available. It recommends the architecture with concrete public scientific-evidence, context/coverage and information-use receiving examples. Its first box application is a foundation, not completed HADDOCK3/Boltz-2 input. No exact MDM2 site or remaining P1 information choice is accepted by that documentary review.

## P1-B candidate-region discussion sheet — 2026-11-12

The investigator directs preparation of the next P1-B discussion sheet. The [MDM2 K-site proposal](mdm2_k_site_proposal_2026_11_12.md) recommends provisional C15 (an explicitly published C14 receptor annotation plus a separately justified Gln72 extension), with source/ancestry, alternatives and N exclusions. All 15 names/author addresses match T0's saved owner map and the original source hash; this is static identity inspection, not new geometry or prepared/provider receiving. Literature localization is explicitly reference-informed. Regional membership is not automatic all-active/all-contact provider input. The site, translations and remaining P1 policies remain unaccepted; no model, molecular calculation or public post occurs.
[Source/status record](evidence/d52_mdm2_k_site_proposal_2026_11_12.json).
No existing ledger field is changed to accepted by preparing this sheet.

## Native application alternatives reviewed — 2026-11-12

The [native application review](mdm2_k_site_provider_translation_2026_11_12.md#native-translation-review-concrete-choices--2026-11-12) compares collective regional and conventional active-list HADDOCK options with native Boltz conditioning/steering. Static source inspection confirms per-active AIR generation, refusal of two passive-only partners, and Boltz distance/label conditioning even with force disabled. C15 remains the accepted annotation; application meanings, additional priors and numerical parameters remain proposed. Existing BindingMT #109/#110/#111 retain ownership; no provider implementation or execution is received.
[Source/status record](evidence/d52_mdm2_k_native_site_review_2026_11_12.json).

## Next decision and P1 closure

**P1-B owner handoff:** BindingMT reviews the accepted consumer direction for
collective regional HADDOCK guidance and Boltz conditioning with force=false.
The [application record](mdm2_k_site_provider_translation_2026_11_12.md) retains
the actual limitations; distances, maps and full configurations remain pending.
Provider translation and integration are not PeptideMT implementation work.

Alongside owner review, resolve receptor template/forcing/flexibility, independent peptide
starts, MSA acquisition/context and the matched-information/exclusion policy for
N one decision at a time. P1 closes only when both information ledgers are agreed
and all scientifically consequential fields have explicit dispositions.

P2–P10 remain staged. No engine installation, weight/model loading, GPU use,
new geometry campaign, owner source implementation or publication is performed.
The MolSysMT-team wait and DockingMT #109/#110 responsibilities remain intact.
