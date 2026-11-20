# 1YCR state/stereo hypothesis and first molecular preparation intermediate

**Later owner status inspected, 2026-11-11:** [MolSysMT #708](https://github.com/uibcdf/molsysmt/issues/708) is closed and [the owner reply in #685](https://github.com/uibcdf/molsysmt/issues/685#issuecomment-6788931555) reports explicit refusal of unsupported native cap labels at `54c9b79a0751bfc74ec204dbc4c46d6b120338fd`. The owner reports focused regression evidence; this consumer has not imported, installed or qualified that new source. The fix prevents silent omission but supplies neither mapped primary-amide reconstruction nor the complete capped/stereo reference. The selected recipe and owner-team wait remain. Earlier source observations, failures and receipts below are retained with their original scope.

**Subsequent point-2 instruction, 2026-11-11:** prepare the [pose/provider
discussion report](mdm2_pose_provider_discussion_2026_11_11.md). This opens
documentary discussion only; point 1 stays waiting for the MolSysMT team,
and provider/model execution remains held. The receiving below retains its
original scientific and operational scope.

Status: **scientific input hypothesis fixed; bounded intermediate received;
complete preparation pending owner composition**, 2026-11-11.
Owner: [PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
Read the [preceding receiving](mdm2_1ycr_recipe_receiving_2026_11_10.md),
[explicit continuation authority](evidence/d52_1ycr_state_stereo_authorization_2026_11_11.json)
and [migration checkpoint](migration_checkpoint_2026_11_10.md).

The investigator explicitly retains the amidated analogue after reviewing the
deposited OXT, and adopts the proposed state/stereo baseline with its uncertainties.
These are now selected inputs for technical preparation, rather than outstanding
scientific choices. Application and qualification remain separate. Point 2,
pose-provider work, stays held for later discussion. No new D-number, model,
engine installation, GPU use or alternative-state campaign follows.

## Frozen modelling hypothesis

Use the original 1YCR revision 1.5, model `1`, structure index `0`, SHA-256
`03f62994ea1ff55d98c0d9d835b706319e523367fce56d9deb51b850c83e47a8`.
Retain observed MDM2 A25–109 and p53 B17–29; no missing-segment reconstruction
or observed-heavy coordinate minimization is selected.

| Field | Investigator-selected hypothesis |
| --- | --- |
| Receptor caps | N-acetyl (ACE), C-N-methylamide (NME) |
| Peptide caps | N-acetyl, C-primary carboxamide (CONH2), distinct from NME |
| pH | Nominal 8.0, tied to the later binding-assay analogue; no original-crystal pH or identity-equivalent experimental construct claim |
| Acidic/basic side chains | ASP/GLU anionic; LYS/ARG cationic |
| Cys77 / Tyr | Neutral thiol / phenol; no new disulfide, oxidation or covalent adduct |
| Histidines | Neutral HIE73 (H on NE2), HID96 (H on ND1), under the receptor-only provisional rationale already recorded |
| Other residues | Standard neutral side chains; preserve deposited component identities |
| Stereo | Canonical L residue configurations, including the Ile/Thr additional centres; no coordinate inversion or blanket all-S assignment |

The expected formal-charge bookkeeping for the completed selected model is
receptor **+5 e**, peptide **−2 e**, total **+3 e**. These are conditional model
checks, not measured charges or fields already assigned to the current artifact.
The complete 98-group state ledger and 104 planned residue stereocentre
declarations are frozen locally. The source retains its original HIS labels;
HIE/HID are chosen reference-state semantics, not a renaming of source history.

## Deposited OXT: an explicit chemical substitution

Saved owner T0 atom maps and the unchanged deposited CIF identify **source atom
index 817, atom ID `818`, B:Asn29:OXT**, element O. It is the observed terminal
oxygen, not merely an OXT name in an embedded residue dictionary. The deposited
terminal group therefore contains that extra oxygen; this still does not supply
its solution protonation or the later assay specimen's chemistry.

The investigator chooses to keep the primary-amide analogue. Its derivative
must remove this OXT and introduce a **new N with no original source index**.
The new N must not inherit the removed O atom's identity or be represented as
an element-preserving rename. Preserve the source/reference carrier unchanged.
The required complete map has `source_to_output[817] = -1`; generated atoms have
inverse origin `-1`. Expected final heavy inventory, under this prescription:
**818 − 1 OXT + 6 (two ACE) + 2 (NME) + 1 (primary-amide N) = 826**,
split into 710 receptor and 116 peptide heavy atoms. No full H-count claim is
made before the complete fixed chemistry is received.

This changes the analogue's heavy inventory relative to T0's 113-atom peptide
reference. A future structural comparison must review its explicit common-atom
correspondence. It must not silently alter the accepted T0 atom set, tolerances,
M1–M8 or treat the amidated analogue as chemically identical to the deposit.

## Reference stereochemistry actually received

MolSysMT `20054c5e28798aeff0c2c04849fac34d337b1a8b`, with the previously
received unchanged-source ABI3, constructs three small official CCD references
through `physchem.get_chemical_template`. Its existing RDKit provider supplies
`get_cip_stereochemistry(..., from_coordinates=False)`; no new software was
installed. Native template and CIP reports, source bytes/digests, import origins
and software versions are retained locally.

| Official component | Received reference CIP labels | Source revision |
| --- | --- | --- |
| [CYS](https://www.rcsb.org/ligand/CYS) | CA R | 2024-09-27 |
| [ILE](https://www.rcsb.org/ligand/ILE) | CA S, CB S | 2023-11-03 |
| [THR](https://www.rcsb.org/ligand/THR) | CA S, CB R | 2023-11-03 |

All three constructed references agree with the independently read official
component descriptions. They have **no Structures domain**, not a zero-frame
coordinate array. Their 18,526 bytes of selected CCD definitions are preserved.
The initial consumer control incorrectly asserted a numeric zero structure count;
that failure and one diagnosed retry are retained. CYS acquisition was reused
offline in the retry. No source/template state was transferred to 1YCR.

These isolated amino-acid definitions contain their own terminal chemistry.
They cannot be pasted onto a connected/capped polymer without the owner's link,
state and correspondence interpretation. For the selected case, 94 non-Gly CA,
four Ile CB and six Thr CB sites give **104 planned tetrahedral declarations**.
Actual CIP in the complete polymer must be assessed by MolSysMT after its full
chemistry is established. Preserve observed peptide-bond geometry; do not
silently force trans geometry or confuse ordinary amide C–N torsions with
assigned CIP E/Z stereochemistry.

## Uncertainty retained with the selected states

The primary model-compound measurements of
[Thurlkill et al.](https://doi.org/10.1110/ps.051840806) report Cys pKa 8.55
and His 6.54 in blocked model peptides at 25 °C/0.1 M KCl. Those are not
site-specific MDM2 values or the later assay conditions. Cys77 neutral is an
explicit baseline with uncertainty at pH 8.0, not a consequence established by
that pH. The chosen histidine tautomers similarly remain receptor-only modelling
hypotheses: heavy-atom proximity alone does not determine H-bond directions,
microscopic pKa, solvent response or peptide-induced changes. No environmental
pKa engine, state ensemble or alternative-state scoring was executed.

## Actual real-source intermediate

After the explicit scientific choices were recorded, one bounded worker used
only public MolSysMT operations on independent native copies:

1. Recheck source hash, 818 atoms and original atom-ID order against saved T0.
   Use explicit native CIF `get_missing_bonds=True`, retaining the partial
   declared/inferred graph distinction; no separate general inference/repair.
2. Select B:Asn29:OXT through MolSysMT and remove it from the derivative with
   `basic.remove(..., in_place=False)`. The 817 retained source coordinates
   are bitwise equal to their original nm values.
3. Receive an **explicit caller-declared selection map**, using the owner-returned
   selector and documented native extraction order, checked by owner queries and
   coordinates. `remove` does not return a detached native projection report;
   none is fabricated. Public `compose_atom_maps` validates this declared axis.
   This uses no atom-name/ID/coordinate matching algorithm.
4. Run native terminal completion only on chain A with ACE/NME, pH 8.0,
   `keep_ids=True`, `return_report=True`. It adds five heavy and seven cap-H atoms.
   Compose its **owner-produced reconstruction map** with the declared selection
   map. Every retained original coordinate remains bitwise unchanged.
5. Save/read the native intermediate. Coordinates and actual preparation history
   agree. Preserve the projection sidecar separately: no native deletion-history
   record is invented or attributed to the cap-completion operation.

The artifact has **829 atoms: 822 heavy + 7 receptor cap H**. Receptor ACE/NME
geometry is present; peptide N-acetyl/primary-amide and complete chemical
assignments are absent. It contains native peptide coordinates and is explicitly
restricted to incomplete reference-analogue preparation evidence: it is **not a
pose-prediction input, docking receptor qualification or affinity result**.

The reconstruction report/warning records dropped derivative `b_factor` and
`occupancy` under the explicit intersection policy; the original source retains
them. New fields are not fabricated. Native `keep_ids=True` generates labels
818–829, so label `818` is reused for a generated cap atom after source OXT 818
was removed. Operation-domain maps keep these distinct: labels are not global
chemical identity, and the new atom has inverse source index −1.

The real worker passed in about 9.1 seconds with approximately 228 MiB peak
sampled aggregate RSS, CPU0/1, one native/numerical thread, 8 GiB host reserve,
2 GiB RSS stop, 8 GiB virtual limit and bounded CPU/wall/output. No accepted
T0 geometry campaign was repeated. The source, earlier receipts and historical
custody remain unchanged. Detailed environment/host records stay local.

## Remaining finite work

**Investigator direction, 2026-11-11:** leave implementation to the MolSysMT
team and wait for that delivery. The suggested owner increment is a handoff
need, not a commission for this agent to implement MolSysMT. Preserve this
intermediate and all evidence; the next PeptideMT work is consumer receiving
once the owner supplies a supported composition. Point 2 stays held. No
automatic monitoring or additional public comment is commissioned.

[MolSysMT #685](https://github.com/uibcdf/molsysmt/issues/685) remains open at
this inspection; no later owner response or new terminal/reference delivery
was observed. At closeout, main advanced to `d274c102a0cc47a90cced2d0b1a6b56a024176ce`
for neighbor/contact compatibility-output memory. Its one-commit diff does not
change the terminal/reference/CIP tools used here; that newer source is not
installed or qualified by these runs. Preserve the received candidate pin.
The [authorized consumer feedback](https://github.com/uibcdf/molsysmt/issues/685#issuecomment-6788187086)
already records the NH2 omission and capped-reference need. The original
scientific choices and that publication's exact scope are preserved; no further
comment was posted during this continuation.

The next authorized point-1 work is to receive an owner-supported primary-amide
and complete capped reference composition for this fixed hypothesis, then apply
the reviewed state/stereo, qualify correspondence/conflicts and use the supported
fixed-state H route where its preconditions hold. Existing CCD/template/CIP/map
tools are the starting pieces; no universal absence of other compositions is
claimed. Do not implement a PeptideMT-local molecular factory or silently fall
back to the NME peptide or charged free ends. This intermediate does not finish
point 1. Point 2, predictive engines/weights/GPU, generation and an independent
scientific benchmark remain outside this continuation. OpenCASTp is still
pending in the global profile and unnecessary for these operations.
