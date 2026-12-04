# P4: experimental eligibility while owner implementations mature

Status: **domain review, terminal-source correction and cohort matrix delivered;
P4 remains in progress**,
2026-11-12 local date. Parent: [PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
Plan: [D52 P1–P10](d52_continuation_plan_2026_11_11.md).
[Authority/source record](evidence/d52_p4_experimental_eligibility_2026_11_12.json).

## Yadahalli source-table review — 2026-11-29

The Europe PMC JATS record `PMC6345774` supplied the complete Tables 2
and 3 after the earlier publisher table redirects. The Cambridge
repository supplied the PDF of the same article, DOI
`10.1038/s41598-018-36589-5`. The article declares CC BY 4.0. The JATS
is the reading basis for the checks below.
[Journal article](https://doi.org/10.1038/s41598-018-36589-5) ·
[Source XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6345774/fullTextXML) ·
[Cambridge PDF](https://api.repository.cam.ac.uk/server/api/core/bitstreams/4cb4bedb-54c0-4e24-a35a-f492171ee8a0/content).

The two binding tables report the same 13 labelled peptide occurrences,
and their printed peptide notations agree in the XML. Their measurements
have different coverage and source interpretations.

| Method and locator | Reported Kd values | p53-WT example | Evidence boundary |
| --- | ---: | --- | --- |
| Stopped-flow kinetic ratio, Table 2 | 12/13 | 5.5 ± 0.5 µM | Ratio of fitted rates under a two-state assumption. The rate uncertainties are fit errors. The quadruple variant has no exponential signal under the reported conditions. |
| Equilibrium fluorescence, Table 2 | 9/13 | 3.0 ± 1.2 µM | The fitted fluorescence titration has four blank cells. Preserve each blank and its available context. |
| ITC, Table 3 | 11/13 | 1.8 µM | The Kd is the parenthesized value beside log Ka. Two rows are marked undetermined. The table gives no per-row Kd uncertainty. |

Eight occurrences have both equilibrium fluorescence and ITC values.
The methods describe repeated titrations and identify a stoichiometry
departure from the assumed 1:1 model in ITC. Preserve the authors'
interpretation of partial MDM2 binding competence as an interpretation.
Keep the three endpoint series separate, and carry blank, signal-limited
and undetermined observations with their original method context.
[Tables 2–3 and Materials and Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC6345774/).

The p53-WT fragment has the selected 17–29 boundaries and two terminal
modifications. The experiment pairs it with expressed MDM2 2–125.
The selected 1YCR analogue uses receptor A25–109 with its own declared
caps. This supports contextual affinity evidence for the capped peptide
against the reported construct. A measured affinity for the exact
1YCR analogue remains unavailable. The already received Li SPR panel
has different peptide and assay identities. Review a proposed source-
scoped endpoint and population before any comparative evaluation.
[Source methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC6345774/#Sec10) ·
[1YCR hypothesis](mdm2_1ycr_state_stereo_preparation_2026_11_11.md#frozen-modelling-hypothesis) ·
[Li T1a qualification](mdm2_t1a_qualification.md).

The source XML, PDF and reproducible source-only audit are in
`local_data/mdm2-p4-yadahalli-2019-2026-11-29/`. `source-receipt.json`
records the source hashes and count checks. The first local identity
assertion expected a `pmc` tag. The retry used the actual `pmcid` field
and passed against the same bytes. This review used zero model calls.

## Source-stratified cohort matrix — 2026-11-12

The [P4 source-stratified eligibility matrix](mdm2_p4_cohort_eligibility_matrix_2026_11_12.md) separates fixed-length PMI/p53 and their truncations, retaining both targets, original aliases and unavailable outcomes. Its private derived view preserves all source relationships. Within-series quantitative and sensitivity questions are proposed for discussion, with no new cohort, molecular case, metric or predictor adopted. Current 1YCR chemistry, prior receiving and owner-team waits remain unchanged. [Authority/source record](evidence/d52_p4_t1a_cohort_matrix_2026_11_12.json).
The next discussion concerns the intended retrospective claim and population.
The earlier source-gap and terminal-review stages retain their dated meaning.

## Terminal-source correction — 2026-11-12

The [P4 terminal-source addendum](mdm2_t1a_terminal_source_addendum_2026_11_12.md) corrects the earlier documentary assessment: Li 2010 P29 explicitly reports absent N-acetylation and C-amidation in its study peptides. Original T1a unassessed fields/receipts remain unchanged. These source observations do not qualify complete chemistry or change the accepted capped 1YCR analogue. P4 continues; no new receiver, predictor or molecular case is commissioned. [Source/authority record](evidence/d52_p4_t1a_terminal_declaration_2026_11_12.json).
This subsequent observation supersedes the earlier blanket terminal-status gap;
other chemical/admissibility questions remain open.

## Why this is the next independent front

The investigator clarifies that BindingMT is currently working on BindingSite
and BindingInterface before the HADDOCK3/Boltz-2 providers. Preserve its owner
schedule and await the provider work; earlier consumer recommendations do not
mean those adapters are being implemented now. MolSysMT retains molecular
preparation. PeptideMT does not take over either implementation.

P4 can advance independently: determine what experimental evidence could support
an eventual peptide-selection evaluation, with its actual molecular and assay
domain. This is already within D52 documentary preparation. It neither admits
a new molecular case nor selects a predictor, assay, independent benchmark or
selection threshold. P1/P2/P3 remain partial and can resume when useful.

## First question: which experimental molecule would a prediction describe?

Keep three contexts separate:

| Context | Molecular domain | Experimental relationship and present status |
| --- | --- | --- |
| Selected structural analogue | Observed 1YCR receptor A25–109 with chosen ACE/NME and p53 B17–29 with chosen N-acetyl/primary-amide; nominal pH 8.0 | Accepted modelling hypothesis, with its existing state/stereo uncertainties. Full owner preparation is pending. This is not a measured affinity for that exact capped system. |
| Received Li 2010 T1a reference | Synthetic MDM2 25–109 and, separately, MDMX 24–108; PMI and p53 17–28 series plus reported truncations | Source quantities are qualified within D53. The subsequent P29 observation reports no N-acetylation/C-amidation; complete chemistry remains unqualified and original fields stay unchanged. This is a retrospective evidence reference, not an admitted chemically matched prediction panel. |
| Yadahalli 2019 source | Acetylated/amidated p53 17–29 variants against expressed MDM2 2–125 | Closer peptide-terminal/boundary analogue with a different receptor construct. [The later table review](#yadahalli-source-table-review--2026-11-29) documents the available readouts and uncertainty. |

The current chemistry remains as recorded in the
[fixed state/stereo hypothesis](mdm2_1ycr_state_stereo_preparation_2026_11_11.md).
No experiment is made to match it by replacing unknown fields with model choices.

## Li 2010: competing peptide and immobilized tracer differ

The unchanged [T1a reference](mdm2_t1a_qualification.md) retains the
[primary article](https://pmc.ncbi.nlm.nih.gov/articles/PMC2856455/), DOI
`10.1016/j.jmb.2010.03.005`. Its saved Table 3 parent is labelled p53 17–28;
the literal parent display is `ETFSDLWKLLPE`. The already received synthesis
context P39 agrees. The current structural peptide extends through Asn29.

P40 separately describes a p53 15–29 immobilized sensor-chip reagent. It must
not supply the competitor's identity. The reported SPR-competition conditions
are pH 7.4, HEPES/150 mM NaCl and room temperature, not the current model's
nominal pH. The later P29 inspection directly resolves the two capping-status
questions above. Full terminal chemistry, stereo and remaining modifications
remain unqualified; PAM-resin/Boc synthesis alone does not supply them.

The original reference digest remains
`b9af350ef8a39febcb807c18c7d56d8a11391c2c6284ab689ac9d3293007cea6`.
Only existing literal/series/context fields were inspected for this new domain
question. No table receiver, numerical token qualification or saved-reader test
was rerun; no molecular sequence parser, alignment or chemical comparison ran.
This new review does not revise a single original T1a field or receipt.

## Yadahalli 2019: a useful analogue with residual gaps

The [primary methods](https://www.nature.com/articles/s41598-018-36589-5)
state the capped peptide boundaries and receptor construct above. Binding
fluorescence and ITC used pH 8.0, 15 °C, Tris/250 mM NaCl and TCEP. Equilibrium,
ITC and kinetic estimates must retain method-specific identities; their shared
Kd notation is not an instruction to pool them. Phosphorylated and substituted
variants need their own chemical declarations; their presence in the article
does not expand our approved molecular domain.

At the November 12 review, the main methods were readable and the
individual table pages failed at the publisher redirect. The later
[source-table review](#yadahalli-source-table-review--2026-11-29) uses
the archival JATS representation for the table and instrument evidence.

## Source-gap and admissibility ledger

| Question | Existing evidence | Remaining fact / next documentary action |
| --- | --- | --- |
| What is being predicted? | Accepted capped structural analogue, T1a competitors and later experimental analogue are distinct contexts. | State the intended future claim: structural workflow, within-study retrospective ranking or affinity for a particular experimental system. Do not silently switch among them. |
| Are the peptide entities matched? | T1a p53 parent ends at 28; the selected analogue ends at 29. PMI is a separate series. | Preserve original source roles and row locators; any new molecular/chemical equivalence assessment remains owner-supported reviewed work. No extension, truncation or relabelling here. |
| Are the termini and other chemical fields known? | P29 directly reports absent N-acetylation/C-amidation; original T1a fields retain their unassessed history. | Distinguish those two facts from a complete terminal graph/state and stereo assignment. Preserve other unknowns; no later-paper chemistry transfer or sequence-only admission. |
| Is the receptor matched? | Reported construct boundaries and the selected model differ across contexts; matching 25–109 labels alone is insufficient. | Record production, actual construct/end chemistry and the role of omitted residues. No reconstruction or experimental-equivalence claim is authorized. |
| Which experimental endpoint is intended? | T1a is reported competition Kd/SD; the later paper distinguishes methods. | Keep targets, methods, conditions, uncertainties and unquantified reasons separate. Choose a future endpoint only after the actual cohort is reviewable. |
| Are unavailable outcomes negatives? | T1a preserves weak-binding unquantified outcomes without a known exact limit. | Retain them in the population and disposition ledger. No zero, arbitrary Kd, threshold or confirmed nonbinder label is supplied. |
| Are rows independent evidence? | T1a retains repeated displays and related parent/substitution/truncation series. | Do not count aliases as experiments, or treat random row splitting as independent molecular/series validation. |
| Is evaluation independent of method development/training? | These sources/results and 1YCR have already been inspected. | Record human/method exposure now; model-specific training/template audit requires the eventual exact provider. No blind or held-out benchmark is established. |
| Can the material be redistributed? | Existing private source/native artifacts and their provenance are retained. | Source readability is not dataset release authority. Detailed inventories and raw article/measurement artifacts remain private; no public dataset or author contact is commissioned. |

## Recommendation and immediate continuation

The two capping-status declarations and the [source-stratified cohort matrix](mdm2_p4_cohort_eligibility_matrix_2026_11_12.md)
are now delivered. Discuss the proposed retrospective question/population before
a new quantitative or molecular work order; no study cohort is selected here.
Keep the later paper in a separate evidence stratum; its accessible table and
uncertainty provenance still precede any proposed new numerical receiving. A failed source access remains a recorded
gap; it is not permission to infer the missing facts.

Two possible scientific paths remain proposals for later discussion:

- Preserve the current 13-residue structural demonstration and treat its
  relationship to experimental affinity as an explicitly limited analogue.
- Design a separate, assay-matched retrospective affinity/selection question
  from an admissible source cohort. This would require reviewed molecular
  identities and a later concrete work order; it does not replace 1YCR now.

An eventual independent selection-utility claim needs its own defensible
evaluation evidence and protocol. Neither path supplies that independence by
itself. The [earlier T1b/3EQS proposal](mdm2_t1b_proposal.md) remains optional
and uncommissioned; choosing P4 documentary work does not activate it.

This first slice identifies the domain mismatch and a usable gap ledger. It
does not complete P4's full admissibility/exposure assessment. Existing accepted
campaigns are preserved; no new preparation, engine/model/GPU execution, source
commit, public post, release or scientific acceptance is claimed.
