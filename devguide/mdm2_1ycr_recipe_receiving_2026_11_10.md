# 1YCR capped recipe: selected hypothesis and bounded owner receiving

**2026-11-11 continuation:** [state/stereo choices and the actual real-source
intermediate](mdm2_1ycr_state_stereo_preparation_2026_11_11.md) supersede the
choice/real-preparation holds in this dated receipt. The investigator explicitly
retains the amidated analogue despite deposited OXT and adopts the state/stereo
baseline. The original source stays unchanged; an incomplete derivative now
contains receptor caps. Full primary-amide/chemical completion remains pending.

## Dated 2026-11-10 receiving

Status: **point-1 input hypothesis selected; technical receiving advanced;
complete molecular preparation pending**, 2026-11-10.
Owner: [PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
Read the [terminal trade-off review](mdm2_1ycr_terminal_review_2026_11_10.md),
[original proposal](mdm2_1ycr_preparation_proposal_2026_11_10.md) and
[continuation authority](evidence/d52_1ycr_recipe_continuation_2026_11_10.json).

The investigator directs continuation as proposed: retain observed MDM2
25–109 and p53 17–29, with receptor ACE/NME and peptide N-acetyl/C-primary-amide.
Use pH **8.0 as an experimental-analogue modelling condition**, motivated by
the later binding assay, while retaining the receptor-construct mismatch.
This selects a modelling hypothesis for preparation; it does not establish
the original crystal's chemistry or accept affinity/pose prediction. The
7.4 policy remains a fallback for an unmatched objective, not the selected
condition here. **Point 2 remains held for investigator discussion.**

## Current molecular prescription and pending assignments

| Field | Disposition |
| --- | --- |
| Source | Frozen 1YCR revision 1.5, source model `1`, structure index `0`; SHA-256 `03f62994ea1ff55d98c0d9d835b706319e523367fce56d9deb51b850c83e47a8` |
| Observed populations | MDM2 chain A, 85 groups/705 heavy atoms; p53 chain B, 13 groups/113 heavy atoms |
| Receptor ends | Selected N-acetyl (ACE), C-N-methylamide (NME) as surrogates for omitted continuation |
| Peptide ends | Selected N-acetyl and C-primary carboxamide (CONH2); NME is not an interchangeable substitute |
| Environmental condition | Selected nominal pH 8.0; no experimental pKa or original crystallization pH is claimed |
| Conventional side-chain hypothesis | Propose ASP/GLU anionic, LYS/ARG cationic, CYS/TYR neutral; other standard side chains neutral. This table remains proposed, not assigned from missing source fields |
| Histidines | Propose HIE at His73 and HID at His96 for review, with the limited receptor-only evidence below; no state was assigned |
| Stereo | Preserve source polypeptide(L)/component identities and observed coordinates. Receive explicit canonical residue stereo through owner reference/CIP tools, including Cys77, four Ile and six Thr side-chain centres; no blanket all-S assignment or coordinate inversion |
| Missing residues / geometry | No missing-segment reconstruction or observed-heavy minimization. New cap/H atoms must remain separately mapped generated geometry |
| Force field / H generation | No force field selected. Fixed-state owner H placement requires a complete declared chemical state first; geometry or pH defaults do not supply it |

Under the **proposed** side-chain table with two neutral His and neutral caps,
charge bookkeeping would give receptor +5 e and peptide −2 e. These conditional
totals are useful future consistency checks, not measured charges, source
assignments or proof that every microscopic pKa supports that table. The
full proposed group/state ledger stays in the ignored local receiving record.

The [later primary experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC6345774/)
used acetylated/amidated p53 17–29 and binding measurements at pH 8.0, with
experimental MDM2 2–125. Our observed receptor is shorter. Its other assay
conditions and affinity values are not transferred into an identity-equivalent
model or independent benchmark. T0/T1a retain their exact accepted scopes.

## New MolSysMT delivery and isolated receiving

[MolSysMT #558](https://github.com/uibcdf/molsysmt/issues/558)
is now **closed/delivered** at
[`20054c5e28798aeff0c2c04849fac34d337b1a8b`](https://github.com/uibcdf/molsysmt/commit/20054c5e28798aeff0c2c04849fac34d337b1a8b).
Its [owner receipt](https://github.com/uibcdf/molsysmt/blob/20054c5e28798aeff0c2c04849fac34d337b1a8b/devguide/archive/resolved_proposals/native_terminal_completion_maps_and_evidence.md)
and public regression cover native reconstruction maps/history. This supersedes
the earlier open-status observation, without rewriting its dated evidence.

A separate pinned source clone was used for bounded CPU receiving. The active
MolSysMT checkout remains clean at `9df62445e49a1e268cf4c13d1ebbdd06b2088674`;
the T0-qualified `ed09f64539a5af6c1dbe9bd352c7ef65dcd4a7a6` is preserved.
The candidate reuses the received local ABI3 binary after verifying that all
native build/source inputs are unchanged between those inspected source pins.
Its imported build version correctly reports `0+unknown`; exact commit, binary
hash and import origins are recorded separately rather than fabricating a build
stamp. This is selected source-level receiving, not an installed package,
release or full-provider qualification. No shared environment was changed.

| New bounded request | Actual result / limit |
| --- | --- |
| Two artificial Ala-Ala chains, ACE/NME completion | 20 original heavy atoms → 44 atoms: 10 new heavy atoms plus 14 cap H. Original coordinates are bitwise preserved through exact maps; inverse/generated maps, public composition and H5MSM history/coordinate replay pass. Complete chemical state correctly remains unassigned |
| Same control, requested ACE/NH2 | 20 → 32 atoms: ACE additions only. Public terminal recognition reports two N-capped but zero C-capped ends. Returned parameters retain the NH2 request; `unassessed=[]`, no warning. Reject this result for the selected primary-amide recipe |
| Read-only actual 1YCR boundary receiving | Source hash, 818 atoms and all atom IDs/order agree with saved T0 maps. Owner stored-backbone recognition assesses both chains and returns A:Glu25–Val109 and B:Glu17–Asn29 |
| Receptor-only histidine context | One new heavy-atom neighbourhood question, after identity receiving; owner CPU distances, explicit nm, nonperiodic, one structure. No peptide coordinates, H bonds, pKa, state choice or score inferred |

The 1YCR conversion used the native CIF reader's `get_missing_bonds=True`
default, retaining that declared/inferred-connectivity distinction. It did not
execute a separate repair or `infer_covalent_bonds` call, and its returned
preparation history was empty. Endpoint recognition does not certify complete
bond chemistry, stereo or protonation. Reader history absence is retained,
not filled with a fabricated completion envelope.

Four serial workers stayed within the conservative CPU0/1, one-thread,
8 GiB available-host reserve and 2 GiB sampled aggregate RSS ceiling. Actual
workers took about 3.9–6.3 seconds with peak sampled aggregate RSS below
254 MiB. Two initial consumer-control failures are retained: a heavy-only cap
count overlooked generated cap H; a source-ID query omitted `element='atom'`.
Each had one diagnosed correction and successful retry. Neither is reported as
an owner defect, and no accepted T0 geometry campaign was repeated. Native
logs, warnings, declarations, reports and exact control versions stay local.

## Histidine proposal: evidence and uncertainty

Only the already observed receptor coordinates were used. For each His ring
N, MolSysMT computed distances to receptor N/O/S atoms; the five nearest
other-group atoms were retained. No contact threshold or new acceptance gate
was introduced.

| Site | Selected heavy-atom observations | Provisional interpretation |
| --- | --- | --- |
| His73 | ND1–Ser92 OG 0.3150 nm; NE2–Gln71 OE1 0.3154 nm | HIE places H on NE2, allowing a donor toward the Gln oxygen and an ND1 acceptor toward Ser OH; a plausible candidate, not an established hydrogen-bond network |
| His96 | ND1–Val93 backbone O 0.3432 nm; nearest other-group N/O/S to NE2 is Lys94 O at 0.4639 nm | HID places H on ND1 and is a candidate for the carbonyl-facing side; distance alone gives weak evidence and does not settle the tautomer |

These observations supply a reasoned HIE73/HID96 proposal, not a pKa calculation
or unique solution. H positions, directions, solvent, peptide-induced changes
and alternative networks are unassessed. Neutral histidines and the remaining
residue table still need scientific disposition before actual assignment;
charged HIP is not ruled out by a nominal pH alone. The receptor geometry is
holo-derived, explicitly distinct from an apo-independent prediction.

## Remaining owner boundary and next action

[MolSysMT #685](https://github.com/uibcdf/molsysmt/issues/685) remains the
existing capped/stereochemical-reference proposal. At the received source,
`get_peptide_chemical_template` explicitly excludes capped backbones and leaves
stereo unspecified. Native terminal reconstruction has ACE/NME templates;
`build_peptide` separately includes NHE construction data. Therefore the
observed silent NH2 omission is a specific operation/refusal gap, not proof
that all primary-amide geometry or every possible public composition is absent.
Geometry construction does not by itself deliver the complete fixed chemistry.

The owner-feedback draft contains the exact small reproduction, #558 receiving
and request for a supported primary-amide/reference route or explicit refusal.
Automatic review rejected the initial publication attempt; that receipt remains
unchanged. The investigator subsequently explicitly authorized the reviewed
draft. [The comment is now published](https://github.com/uibcdf/molsysmt/issues/685#issuecomment-6788187086),
with exact-body readback verified. No alternate posting route was used. This
authorization covers that technical disclosure only and changes no scientific
input, implementation, model or point-2 authority.

Continue point 1 by reviewing the proposed residue/stereo disposition and
receiving an owner-supported complete capped composition. Retain exact
source→output/generated-atom maps, cap/template identities, attribute losses,
original histories and independent reference carriers through each future
transformation. Do not substitute NME for the primary amide or implement a
PeptideMT-local molecular builder/matcher. Actual 1YCR is still uncapped and
unprotonated; no chemically complete prepared artifact is claimed.

OpenCASTp remains a global-profile gap with no role in this work. Point 2,
engines/weights, model/GPU execution and generation remain held. Historical
custody, original receipts, D35–D36/M1–M8 and existing scientific acceptances
are unchanged. Documentation checks below establish navigation/consistency,
not a molecular or scientific qualification.
