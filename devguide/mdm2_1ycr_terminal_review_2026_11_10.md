# 1YCR fragment boundaries, terminal chemistry and pH: decision brief

**Subsequent selection:** the investigator directs continuation with the proposed
observed fragments, receptor ACE/NME, peptide N-acetyl/C-primary-amide and
pH 8.0 experimental-analogue hypothesis. See [actual owner receiving and remaining
state decisions](mdm2_1ycr_recipe_receiving_2026_11_10.md). Point 2 stays held.

## Dated review before the subsequent selection

Original review status: **D52 point 1 under investigator review; terminal chemistry unselected**,
2026-11-10. Owner: [PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
Related: [molecular/provider proposal](mdm2_1ycr_preparation_proposal_2026_11_10.md),
[saved T0 qualification](mdm2_t0_qualification.md).

The investigator directs work on the molecular recipe first and explicitly
holds point 2, pose-provider selection/implementation, for later discussion.
They request advantages and disadvantages before selecting terminals. Their
accepted pH policy is to prefer a documented, relevant experimental condition;
otherwise use **7.4 as an explicit modelling hypothesis**. This accepts a
decision rule, not an experimentally established pH or histidine-state table.
No molecular transformation, chemistry assignment, new geometry calculation,
engine installation, model/weight loading or GPU computation occurred here.

## Four endpoints, with different source relationships

The unchanged saved T0 source metadata and atom maps give the following.
These author labels identify the case; molecular endpoint recognition remains
an owner chemical-graph operation, not numbering arithmetic.

| Endpoint in the observed model | Relation to the source-described construct | Consequence |
| --- | --- | --- |
| MDM2 A:Glu25, N end | Construct starts at 17; residues 17–24 lack observed coordinates | A free N terminus at 25 would be a new truncation hypothesis |
| MDM2 A:Val109, C end | Construct ends at 125; residues 110–125 lack observed coordinates | A free C terminus at 109 would be a new truncation hypothesis |
| p53 B:Glu17, N end | Peptide construct starts at 15; residues 15–16 lack observed coordinates | A free N terminus at 17 would model a different peptide boundary |
| p53 B:Asn29, C end | Matches the peptide construct's final residue | Whether that end was an acid or amide still requires independent chemical evidence |

The source-described constructs are MDM2 17–125 and p53 15–29; the observed
fragments are 25–109 and 17–29. All are internal segments of their full-length
proteins. A fragment can be internal to a protein yet have a real synthetic
terminus in an experiment. Absence of coordinates neither deletes the missing
residues from the specimen nor establishes the terminal chemistry. The frozen
818-atom reference remains unmodified. See the [official deposition](https://www.rcsb.org/structure/1YCR)
and [original structural study](https://doi.org/10.1126/science.274.5289.948).

## Alternatives and trade-offs

| Alternative | What it represents / advantages | Risks and costs | Present disposition |
| --- | --- | --- | --- |
| Observed fragments, free charged ends | Explicit isolated 85/13-residue molecules; familiar free-amine/free-carboxylate templates; fewer added heavy atoms than caps | Creates three terminal positions absent from the source-described constructs. Local charges and hydrogen-bond patterns can affect a short peptide's ensemble, docking and score. The usual +1/−1 terminal contributions may cancel in net charge while retaining different electrostatics | Useful technical reference or later sensitivity control; not automatically the most faithful physical model |
| Observed fragments with neutral amide caps | ACE at an N end and an explicitly chosen C-terminal amide remove free-end charges and approximate adjacent peptide-bond chemistry without building missing segments | Caps add atoms, geometry, steric volume and interactions. They do not reconstruct the omitted sequence, its electrostatic field or conformational ensemble. ACE/NME and ACE/CONH2 are different molecules | Preferred hypothesis for review at artificial internal cuts; not accepted or executable merely because it is scientifically motivated |
| Extend to the source-described constructs | Restores sequence boundaries and may better match a selected experiment once actual end chemistry is known | Adds 24 receptor and 2 peptide residues with unobserved coordinates. Their conformations are uncertain; receptor tails can influence access. Requires a separate reconstruction/ensemble prescription and qualification | Defer from this minimal case; not commissioned by the present recipe review |
| Decide separately at each end | Can distinguish internal receptor cuts from an experimentally amidated or free peptide terminus | More parameters; a mixed choice needs a source or an explicitly stated surrogate objective at each end | Scientifically valid; avoid forcing identical receptor/peptide patches for convenience |

Uncharged free amine/carboxylic-acid ends are a **different protonation model**
from amide caps. They retain terminal functional groups and do not mimic a
continuing peptide bond. Do not choose both neutral free ends merely to remove
charge near neutral pH. Neither free nor capped fragments guarantee better
pose recovery or affinity prediction; no local comparison establishes one.

## Particularly relevant primary evidence, and what it cannot establish

[Yadahalli et al. (2019)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6345774/)
studied acetylated/amidated p53 17–29 peptides. Their complex simulations used
1YCR, with peptide acetyl/amide ends and MDM2 acetyl/N-methylamide ends. Binding
fluorescence/ITC used pH 8.0; CD used 6.8 and NMR 4.5. The experimental receptor
was 2–125, unlike the present observed 25–109 fragment. This is a relevant
precedent, not a controlled cap-versus-free comparison, proof of the original
crystal's terminal chemistry, or independent validation of this proposed model.
Do not transfer its affinity values to a chemically different fragment or
attribute its other assay conditions to 1YCR.

## pH disposition

The retained revision-1.5 CIF has no `_exptl_crystal_grow` category or declared
pH field; the [official 1YCR experimental page](https://www.rcsb.org/experimental/1YCR)
does not supply a crystallization pH. This is a bounded negative lookup, not
proof that no primary experimental record exists. The original Science
full text could not be received through the publisher route (HTTP 403);
its unavailable methods remain an explicit evidence limitation.

Apply the investigator's policy as follows:

1. Associate any documented pH with a specific specimen and endpoint. A
   crystallization condition and a solution-affinity condition answer different
   questions; do not select whichever number is easiest to find.
2. If reproducing a particular experiment becomes the agreed objective, use
   its pH together with its peptide terminal chemistry and receptor construct,
   or record the deliberate surrogate differences. The later study's pH 8.0
   is an available assay condition, not automatically the present case's pH.
3. Until such an experiment is selected and matched, **7.4 is the authorized
   fallback modelling hypothesis**. Record its status, not an experimental claim.
   No structure has been protonated using it. His73/His96 tautomers/charges
   still need explicit review; pH alone does not resolve their local states.

## Recommendation and concrete next action

Retain the observed fragments as a small, explicitly truncated model. For
scientific review, prefer **capping the artificial internal cuts** over choosing
charged free ends solely because their template is easier. A concrete starting
hypothesis is MDM2 ACE/NME and peptide N-acetyl/C-amide (CONH2); the peptide
C-end choice is a later experimental analogue, not a demonstrated crystal
assignment. If this experimental-analogue objective is selected, propose its
documented binding-assay pH **8.0**, retaining the receptor-construct mismatch;
7.4 remains the fallback for an unmatched structural modelling objective.
Keep free charged fragments as a possible later sensitivity control,
not an automatically authorized second campaign. The experiment-matched/full
construct alternatives remain visible. This revises the earlier free-end-first
technical preference; it does not record investigator acceptance of caps.

Before any real preparation, resolve the four endpoint choices, explicit
residue states/stereo and the exact owner map-aware composition. Source
inspection at MolSysMT `9df62445e49a1e268cf4c13d1ebbdd06b2088674` identifies
the existing free-terminal template, terminal addition and fixed-state H tools;
it does not qualify this proposed capped composition. [MolSysMT #558](https://github.com/uibcdf/molsysmt/issues/558)
remains open for detached terminal-completion maps/history, and
[#685](https://github.com/uibcdf/molsysmt/issues/685) covers capped/stereochemical
reference construction. Remote HEAD `c21c14ef5bf6629add0701face5e75810d112abf`
was inspected without updating the installed source; its latest commit changes
proposal tracking metadata, not delivery of the missing terminal report.
No universal absence of other owner-supported composition routes is claimed.

MolSysMT owns the molecular composition; PeptideMT owns this scientific
choice and interpretation. Do not implement a local matcher, builder or cap
factory. OpenCASTp is unnecessary for this endpoint/state decision and remains
pending in the global profile. **Point 2 remains held for discussion.** Existing
T0/T1a and AMP acceptances, original receipts and consumed allowances are intact.
Documentation/link/index checks do not qualify a molecular preparation.
