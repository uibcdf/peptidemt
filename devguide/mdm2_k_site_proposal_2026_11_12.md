# MDM2 test K: accepted C15 regional annotation

Status: **C15 regional annotation accepted; provider application pending**,
2026-11-12 local date. Parent: [PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
[P1 information contract](d52_p1_information_contract_2026_11_11.md).
[Original proposal source/status record](evidence/d52_mdm2_k_site_proposal_2026_11_12.json).

## Investigator adoption — 2026-11-12

The investigator directs proceeding with the recommended C15 annotation for K. [C15 and its explicit literature/1YCR ancestry](mdm2_k_site_proposal_2026_11_12.md) are now accepted on author chain A, including Gln72. C14 remains proposal history. This adopts a candidate receptor region, not fifteen mandatory contacts, a provider restraint or execution. [Provider-application options](mdm2_k_site_provider_translation_2026_11_12.md) identify stronger native semantics and the finite mapping/parameter decisions still open. P1-B application and the rest of P1 remain partial; N excludes C15/derived localization and both tests reserve reference peptide geometry for evaluation.
[Adoption record](evidence/d52_mdm2_k_C15_adoption_2026_11_12.json).
The earlier proposal record retains its original unapproved state as history;
this later instruction adopts the annotation only.

## Accepted regional annotation

The accepted coarse receptor-residue annotation for K is **C15**, on the
already selected observed MDM2 fragment of 1YCR: the published C14 annotation
below plus a separately justified Gln72 extension. These are local scientific
labels, not public BindingMT API names. The investigator adopts the region;
actual provider interpretation and operational parameters remain pending.

The intended supplied information is: this receptor region is a candidate for
association with the fixed peptide. Membership does not assert that every listed
residue must contact the peptide, that other residues cannot contact it, or that
each member is an energetic hotspot. No atom pair, peptide orientation, distance,
sphere/box, cutoff, restraint strength or reference peptide geometry is selected.

## Primary-source basis and exposure

| Source inspected | Contribution and evidence limit |
| --- | --- |
| [Kussie et al., Science 1996](https://pubmed.ncbi.nlm.nih.gov/8875929/), DOI 10.1126/science.274.5289.948 | The accessible original abstract supports a hydrophobic MDM2 cleft and the p53 Phe19/Trp23/Leu26 motif. These are peptide positions, not a receptor list. The publisher full text returned 403; no exact receptor enumeration is attributed to an unread original paragraph. |
| [Corrigan and Lemkul, J. Phys. Chem. B 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9267131/), DOI 10.1021/acs.jpcb.2c02268, discussion of MDM2 binding residues | Explicitly enumerates C14 and cites Kussie. Its simulations use 1YCR. This is a published structural annotation in a primary computational study, with crystallographic ancestry, not an independent mutational validation of every member. |
| [Chen and Luo, JACS 2007](https://pubmed.ncbi.nlm.nih.gov/17302414/), DOI 10.1021/ja0678774; [author-hosted full text](https://life.sjtu.edu.cn/teacher/assets/userfiles/files/Net/20190902184930610/Files/20200523/6372586409177119081249941.pdf), pp. 2934–2935 / Fig. 14 caption | Structural analysis and simulation discuss Gln72 as a receptor participant. This motivates the explicit C15 extension; no residue-pair restraint or simulation population is adopted. The PDF text/caption was read; the web screenshot failed. |
| [Ciemny et al., Scientific Reports 2016](https://www.nature.com/articles/srep37532), protein–peptide contact analysis | The text says fourteen receptor residues but enumerates twelve, omitting Phe91 and Val93 relative to C14. It also discusses Gln72. Its docking results are not used to choose a new local pose or resolve an annotation by success. |

This is **literature-supplied, structurally reference-informed localization**.
It is not receptor-only de novo pocket discovery or independent experimental
proof. Literature provenance does not remove its 1YCR ancestry. No new analysis
of native peptide distances, contacts, burial or topography defines this patch.
The p53 coordinates remain evaluation-only. The preparation recipes, force
fields, caps and simulation results of these papers are not adopted here.

## Candidate membership and alternatives

All addresses below use **1YCR author chain A and author residue numbers**.
They are not polymer label indices, local group indices or Boltz sequence indices.

**Published C14 base:** Met50, Leu54, Leu57, Gly58, Ile61, Met62, Tyr67,
His73, Val75, Phe91, Val93, His96, Ile99, Tyr100.

**Accepted C15:** Met50, Leu54, Leu57, Gly58, Ile61, Met62,
Tyr67, **Gln72**, His73, Val75, Phe91, Val93, His96, Ile99, Tyr100.

| Alternative | Advantage | Limitation / disposition |
| --- | --- | --- |
| C14 | Reproduces one explicitly enumerated published annotation without editorial additions. | Does not include the separately documented Gln72 contribution. Retained as the unselected simpler proposal alternative. |
| C15 | Retains C14 and explicitly includes a documented polar participant near the main cleft. Appropriate for a regional hypothesis broader than hydrophobic membership alone. | Accepted as our curated regional annotation, not a verbatim single-paper list or a consensus interface boundary. |
| Fresh reference-distance footprint | Would give an exact answer-derived contact set under a chosen predicate. | Different and more specific information; neither a new cutoff nor such a calculation is commissioned here. Not selected. |

Adding Gln72 is a documented editorial choice, not automatic union of every
published contact. Chen and Luo also depict a peripheral Thr26 interaction;
C15 describes the main cleft rather than every reference contact. Absence from
the annotation does not prohibit a later predicted contact. Likewise no review-
article pocket list, published docking rank or local model result is silently
merged into C15. Neither candidate claims complete functional-site extent.

## Source identity and bounded address inspection

The source remains 1YCR revision 1.5, coordinate model `1`, with the previously
received A25–109 receptor and B17–29 peptide. The unchanged CIF SHA-256 is
`03f62994ea1ff55d98c0d9d835b706319e523367fce56d9deb51b850c83e47a8`.
See the accepted [T0 source receiving](mdm2_t0_qualification.md).

A new data-only inspection reuses T0's owner-emitted JSON atom/source maps and
admission record. It confirms all 15 proposed names and unique author-chain/
residue associations in the saved observed source, retaining its label addresses
and raw insertion-code tokens. It verifies the unchanged source byte digest.
It parses or uses no coordinate values and loads no NPZ arrays or molecular
provider. It calculates no geometry. The detailed source/label/local map and native
receipt remain in an ignored local receipt, with original files unchanged.

This is address consistency, not a BindingSite API result, solvent exposure
check, complete-chemistry qualification or prepared-system correspondence. In
particular, label numbering and author numbering differ. Future capped systems
and provider sequences require actual MolSysMT maps; no arithmetic offset or
current T0 group index is assumed to be a prepared/provider index. Source HIS
identity remains separate from the already selected chemical-state hypothesis.

## Required boundary between annotation and provider application

| Layer | Proposal / remaining obligation |
| --- | --- |
| Regional declaration | Accepted C15 source-addressed receptor annotation, with the sources and exposure above. No live BindingSite object is required to discuss it. |
| Atom/structure realization | Later MolSysMT/BindingMT receiving resolves the admitted prepared source, membership and any atom expansion. No expansion or geometry is computed here. |
| HADDOCK3 | [Official active/passive documentation](https://www.bonvinlab.org/haddock-restraints/active_passive.html) distinguishes required contacts from candidate contacts. A whole region is not automatically an all-active list. The [peptide tutorial](https://www.bonvinlab.org/haddock3-user-manual/docking_scenarios/prot-peptide.html) contains additional starting-conformer and evaluation information that is not adopted wholesale. |
| Boltz-2 | The [inspected pinned prediction contract](https://github.com/jwohlwend/boltz/blob/b1ebfc46ecf57f5414e0d1a6f9027bbb122c53bc/docs/prediction.md) describes a binder-to-each-listed-contact distance condition, sequence-relative indices, and a separate enforcement flag. Putting all C15 members into that field may supply a stronger condition than the regional declaration. BindingMT must expose the actual translation and information difference; no distance/default/force setting is selected. |
| Effective request | Receive requested/resolved/exported information and actual authority per application. A declaration, conditioning input and enforced restraint have different meanings. A successful translation is not assumed from equal residue lists. |

Provider conversion stays with existing [BindingMT #109](https://github.com/uibcdf/bindingmt/issues/109)
and [#110](https://github.com/uibcdf/bindingmt/issues/110), using the shared
[site contract under #111](https://github.com/uibcdf/bindingmt/issues/111).
This is no new engine implementation, public comment or execution request.

## N exclusions and shared information

N must not receive this region, a region-centred box/sphere/crop, any selected
pocket or restraint derived from it, its centroid, or K-derived poses/contacts/
initialization. Independently construct N's effective request. Both K and N keep
the reference peptide pose, native torsions and answer-specific atom/residue pairs
outside prediction inputs. Site documentation and evaluation records do not
authorize their automatic export to N.

The whole selected receptor fragment and its explicitly admitted holo context
can remain common where appropriate; withhold the site annotation rather than
silently changing molecular identity or chemistry. Receptor template enforcement,
flexibility, peptide starts, MSAs and any independent whole-receptor search-domain
policy still require their own P1 dispositions. Neither absence of a site field
nor a receiver test establishes unseen or blind prediction: training/template,
holo and investigator exposure remain limitations.

## Current next step

C15 membership, granularity and explicit reference-informed provenance are
accepted. Review the [provider-application proposal](mdm2_k_site_provider_translation_2026_11_12.md)
before adopting an actual conditioning/restraint profile. P1-B application remains
open; the accepted region is not a set of every-member contact requirements.

The fixed chemical hypothesis, owner-team preparation wait, prior T0/T1a evidence,
M1–M8 and consumed budgets remain unchanged. Recording adoption performs no
molecular calculation, model/GPU execution, installation or public posting.
