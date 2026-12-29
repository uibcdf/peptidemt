# Can one peptide reach MDM2 and disrupt its interaction with p53?

**First joint review, 2026-12-26.** ATSP-7041 and ATSP-7342 have published
biochemical and cellular results. Only ATSP-7041 disrupted the interaction
in the paired cellular comparison. It warrants a closer look at the evidence
for access and placement. Neither compound has the full set of observations
required by the strict proposal below. The known results informed the
choice of examples, so the pair cannot establish design performance.

This completes the [first feasibility task](design_pilot_plan_2026_12_26.md#first-deliverable).
The scope, criteria and two illustrative decisions remain **pending
proposals**. The investigators retain the scientific decision. The
[source sheet](evidence/mdm2_cpp_pilot_2026_12_26.json) and
[offline tests](../devtools/tests/test_mdm2_cpp_pilot.py) support review
without a model, new molecular preparation or an experimental campaign.

The [subsequent coverage review](cpp_binder_coverage_2026_12_26.md#the-one-matched-identifier)
identifies paired measurements on MP-081. This azide-labelled derivative
is outside the fixed pair. Its cytosolic readout cannot fill the missing
observation on ATSP-7041.

## Design brief

- **Target and region.** Human MDM2, at the surface that recognizes p53.
  Use the observed [1YCR pair](mdm2_t0_qualification.md#actual-source-and-molecular-admission)
  as the landmark, MDM2 A25–109 and p53 B17–29 in author numbering.
  [C15](mdm2_k_site_proposal_2026_11_12.md#accepted-regional-annotation)
  identifies the candidate region in D52 K. A contact rule and transfer
  to another construct would each need review.
- **Function.** Ask whether the same intact, unlabelled peptide reaches
  the intracellular compartment containing the interaction, binds MDM2
  at that surface and interferes with p53 binding. Use the SAOS-2 reporter
  as the functional context. Record cytosolic and nuclear access separately.
  The reporter alone leaves the location of the interaction unresolved.
  A binding-only brief could omit the interference requirement.
- **Fixed pool.** Use the [CPP-09 reference](case_study_cpp_anticancer_mdm2_mdmx.md)
  and its paired control from Chang Fig. 1A and Wachter Fig. 2. Keep both
  stapled compounds as reported. No sequence projection, edits, cargo,
  fluorophore substitution or inferred termini. Each publication describes
  its own material. A common name permits comparison across reports while
  exact chemical equivalence and batch identity remain unverified.
- **Scope.** MDMX activity, cancer-cell viability and sequence-based CPP
  classification answer other questions. This review makes no claim of
  MDM2 selectivity, clinical activity or delivery of a separate cargo.

## Evidence on the same two names

| Observation and locator | ATSP-7041 · `input-0` | ATSP-7342 · `input-1` |
| --- | --- | --- |
| MDM2 competition, [Chang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3767549/) Fig. 1A and fluorescence polarization methods, MDM2(1–138) | Reported Ki 0.9 nM | Reported Ki 536 nM. The control retains measurable binding. |
| Biacore, Chang Fig. 1B | Reported MDM2 KD 0.91 nM | No matched KD taken from this panel. Keep Ki and KD separate. |
| Preformed p53–Mdm2 reporter complex, [Li et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4269221/) Fig. 4B | Delayed inhibition relative to the small-molecule control | No paired observation used here |
| Intracellular p53–HDM2 interaction in SAOS-2, [Wachter et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5386833/) Fig. 2d,g | Disruption reported | No disruption detected in this comparison |
| Unrelated BRCA1–BARD1 interaction, Wachter Fig. 2f,i | No disruption detected | No disruption detected |
| Direct compartment measurement of the intact parent in the reporter cells | Unresolved | Unresolved |
| Observed placement of the parent on the specified human MDM2 region | Unresolved | Unresolved |

The ReBiL readout tracks a protein interaction in engineered cells. Li's
reporter uses a transcriptionally inactive p53 fusion. Wachter used a
different observation window and induction schedule. Preserve each result
in its own context. The interaction response supports functional access
indirectly. The unrelated interaction and membrane-integrity control
([Wachter Fig. 1c](https://pubmed.ncbi.nlm.nih.gov/27721413/)) help assess
alternative explanations within those experiments. They do not identify
the intact molecule in a particular compartment or map its contacts.

### Evidence that must stay separate

| Actual subject | What it adds | What remains open |
| --- | --- | --- |
| FAM-ATSP-7041 and FAM-mt-7041, Chang Fig. 3A | Both gave intracellular fluorescence in HCT-116. FAM-mt-7041 corresponds to the labelled control. | The two fluorescent signals cannot distinguish the two parent compounds' reporter outcomes. |
| FITC-ATSP-7041 and FITC-ATSP-7342, Wachter Fig. 3d–e | In the SJSA comparison, only FITC-ATSP-7041 showed nuclear accumulation. | The specimens and cells differ from Fig. 2. Check the figure assignments against [Supplementary Table 1](https://www.nature.com/articles/onc2016361). Its rows were unavailable in this review. |
| [1YCR v1.5](https://www.rcsb.org/structure/1YCR) | Human MDM2 A and p53 B locate the reference interface. | The bound ligand is the partner fragment. |
| [4N5T v2.1](https://www.rcsb.org/structure/4N5T) | ATSP-7041 B is present. | Chain A is modified zebrafish Mdm4. Transferring this pose to human MDM2 would change the target and species. |
| [3V3B v2.1](https://www.rcsb.org/structure/3V3B) | Human MDM2 and a stapled peptide. The named ligand also appears in Wachter Fig. 2j–l. | The ligand is SAH-p53-8. Keep it outside the fixed pair. It offers a separate identity check if the structural question takes priority. |

These limits apply to the records inspected. They leave open what other
sources might establish. In particular, failure to observe an interaction
effect cannot by itself diagnose failure to enter the cell.

## Two proposed decisions

1. **Shortlist for the full claim.** Require reconciled chemical identity,
   evidence of access by the intact peptide in the relevant compartment, biochemical
   recognition, mapped placement on human MDM2 and a compatible cellular
   interference result with controls. All requirements must hold for one
   candidate. **The shortlist is empty.** The reviewed records leave
   direct access and placement unresolved for both compounds. The control
   also fails the specified cellular effect check in Wachter Fig. 2g.
2. **Review missing evidence** when biochemical recognition and cellular
   disruption are both reported, the unrelated interaction is unaffected and direct
   access or placement remains unresolved. **ATSP-7041 only**. This is a
   reading priority. Both candidates remain in the comparison, including
   the control's finite Ki. No threshold, aggregate score or automated
   selection policy was fitted.

**Recommendation.** Keep the two-compound case as a test of attribution.
First reconcile the source-specific materials and figure assignments.
Then check for evidence on the intact parent in the relevant cells and a
matched human receptor–ligand record. The investigators decide whether
functional interference alone suffices for a narrower question. Keep the
strict result unchanged if either direct requirement remains unresolved.
A structural extension needs MolSysMT correspondence and BindingMT evidence for both
participants, as specified in the [regional checks](design_pilot_plan_2026_12_26.md#2-check-both-participants-and-the-requested-region).
An independent [selection comparison](design_pilot_plan_2026_12_26.md#4-test-selection-on-the-fixed-pool)
would require separate outcomes and a prespecified baseline.

## What the current tools could verify

**Local coverage.** On 2026-12-26, the [four-source snapshot and receipt](amp_hemolysis_reference_review_2026_12_01.md#combined-local-evidence-snapshot)
and [T1a reference](mdm2_t1a_qualification.md#shared-reference-receiving--2026-11-29)
matched their recorded SHA-256 values. The public reader verified the
logical snapshot ID. An offline inspection of the stored payloads, including
unindexed rows, searched for `ATSP` followed by optional punctuation or
spacing and `7041` or `7342`, ignoring case. Neither name appeared in
6,796 records, seven observations, 72 T1a occurrences or the retained
paragraphs P7, P39 and P40. A first pass counted the paragraph keys.
The corrected check read the three text values. This search cannot rule
out aliases. No canonical sequence was invented to query the index.

**Reproduction.** Run the explicit developer test from the checkout in
`MolI_dev@3.14` under the [local resource limits](../AGENTS.md#standing-execution-authority-and-shared-host-resources).

```bash
python -m pytest --receptor=llm devtools/tests/test_mdm2_cpp_pilot.py
```

The [test](../devtools/tests/test_mdm2_cpp_pilot.py) checks the sheet digest
and uses two [SequenceRecord](../src/peptidemt/inputs.py) objects with
`sequence=None`, names, citation, role and explicit chemical annotations.
The [AssessmentSet](../src/peptidemt/assessments.py) holds the sheet digest
and zero runs. Literature findings remain in the sheet. The two
[manual rounds](../docs/content/user/common_assessments.md#save-a-round-from-a-manual-selection)
record the proposed choices on identical assessment bytes. Each has an
empty request list. The software verifies the saved choices. It does not
derive them from the papers.

**Observed with [PeptideMT f2a0d16](https://git.uibcdf.org/MolI/peptidemt/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28)
and Python 3.14.10.** All three tests passed. Substituting the other
decision's `round.json` or replacing the parent name with the FITC name
invalidated verification.
The [saved pose receiver](../src/peptidemt/round_docking.py) refused the
documentary input before reading an archive. No new pose was evaluated.

A separate fresh process reopened both four-file rounds after relocation.
The assessment SHA-256 was
`abae3790078de3351ff720476c06addfe1e67d05ff9380b798769f61eddfb5e4`.
It recovered the empty shortlist and `input-0` for document review.
Changing a value in a disposable copy of the external sheet left
`verify_round` successful. Comparing the file SHA-256 with
`assessment.details["sheet_sha256"]` detected the substitution.
Perform both checks before reading the sheet. This exercised the editable
checkout with one operator. Independent scientific review is outstanding.

At the base revision both entries in `review_round` displayed a null sequence and identical
legacy input warnings. Use the verified token to recover
`item.proposal.header`, `source`, `chemistry` and `context` from
`AssessmentSet.from_json(raw).inputs`. This is a concrete example for the
[review regressions](design_pilot_plan_2026_12_26.md#review-regressions)
in the [MDM2 capability context](https://git.uibcdf.org/MolI/peptidemt/issues/8).
No shared profile, accepted resource, API or scientific allowance changed
in that baseline check.

**Subsequent local implementation, 2026-12-26.** The [detailed review](infrastructure_review_2026_12_01.md#reviewing-candidate-identity-and-saved-pose-scope)
now exposes both names, cited source, roles and reported chemistry
through `review_round(*files, include_proposal_details=True)`. The
updated test checks the two names against the returned tokens and
recovers ATSP-7041 in the document review only. Both sequences remain
null. Checking the separate sheet digest is still necessary. These
display changes leave both scientific proposals open.

## Reading the papers from Python

**Local example, 2026-12-27.** Start with the [notebook](../examples/mdm2_p53_review.ipynb)
or run the [Python example](../examples/mdm2_p53_review.py) from the checkout.
The [cookbook](../docs/content/showcase/mdm2_p53_review.md) explains how to
reopen the annotations through `AssessmentSet.from_json`.

```bash
python -B -I examples/mdm2_p53_review.py
python -m pytest --receptor=llm devtools/tests/test_mdm2_p53_review.py devtools/tests/test_mdm2_cpp_pilot.py
```

The example checks the [sheet](evidence/mdm2_cpp_pilot_2026_12_26.json)
against SHA-256 `96f051b2fde31a454826ab3a2b567f1474fddb28053e8c82b08b9f44a0c6c538`
before parsing. It reproduces the earlier assessment digest above before
attaching separate notes to a new copy. Both inputs keep their original
names, roles, reported chemistry, null sequences and occurrence order.
The annotated copy has zero runs. Keep the original bytes for both
historical decisions. Reading a JSON file alone cannot verify a separate
source sheet or authenticate a later annotation.

- **Parents.** Each of the eight observations keeps its published name
  through the original occurrence, its own paper, panel, endpoint and
  transcribed text. The input citation describes the reported identity.
  It cannot substitute for the observation's own source.
- **Labelled specimens.** The four records keep the actual names and cell
  contexts. The control relationship in Chang Fig. 3A remains attached to
  the labelled material. Fluorescence and reporter findings can appear
  inconsistent if grouped by parent name. The specimens, cells and
  endpoints differ. The [source limitations](#evidence-that-must-stay-separate)
  still apply, including the unverified supplementary assignments.
- **Structures.** All three references retain both participant names and
  the inspected version. A link points to the entry page. None of these
  entries resolves the position of either intact parent on human MDM2.

### Architecture review

The existing [assessment reader](../src/peptidemt/assessments.py) can keep
these notes in detached `details`. Their keys and interpretations belong
to the example. The [SQLite reader](../src/peptidemt/evidence.py) requires
a separately received snapshot. This example adds no record to that
snapshot, standard observation type, provider output or selection field.

The reported names suffice for a literature index. Molecular correspondence
remains a MolSysMT responsibility and binding interpretation belongs to
BindingMT. A citation alone supplies neither. The [proposed ModelMT role](design_pilot_plan_2026_12_26.md#where-modelmt-fits)
concerns structural hypotheses. There is no such operation in this reading.
A separate researcher can now check the attribution against the cited
figures, including the distinction between an absent measurement and an
observed lack of disruption. That review is outstanding.

### Reproduction record

The editable checkout over [f2a0d16](https://git.uibcdf.org/MolI/peptidemt/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28)
used Python 3.14.10 in `MolI_dev@3.14`. The following SHA-256 values identify
the local example and its output.

| Artifact | SHA-256 |
| --- | --- |
| [Python example](../examples/mdm2_p53_review.py) | `99d53c8813abcb6e21a35cf9aa9844c7f736b35a923dec75842691e3c6469451` |
| [Notebook](../examples/mdm2_p53_review.ipynb) | `7d8251bda331e6ba24c5719cb12269bdfd0f7bfa0d3ea0a9e42507f1aee697d1` |
| [Example tests](../devtools/tests/test_mdm2_p53_review.py) | `5a02985b1b0967a49b5c0c7180ef20f2bccf551e90bb463b18b77861640825f2` |
| Annotated `to_json().encode()` | `da3b010fbd5659d68342da553322fa86d65185b04e03f6e0c2e4fcb7124fdb3a` |

The five example tests and three original pilot tests passed in a focused
73-test run including assessment, round, import and reporting checks. An
initial test used a string returned by `shutil.copy` as a path object.
Converting that test path fixed the failure. The checks include changed
sheet contents under the same filename, a mismatched pilot digest,
relocation, specimen attribution and immutable readback.

The local in-process kernel displayed all tables but warned on shutdown.
An attempt to drain its output task timed out. IPython completed cleanly.
The sandbox denied a separate Jupyter kernel's local IPC socket. A bounded
local retry outside that restriction ran all six code cells with
`ipykernel` 7.4.0 in a relocated three-file directory and shut down cleanly.
It reproduced the same annotated digest, four tables with 5, 3, 4 and 3
data rows and three open questions. The notebook retains no saved outputs.
The checks used one serial job at a time under D49 with a 512 MiB aggregate
RSS stop and an 8 GiB available-memory reserve. They establish local
reproduction only. No new paper review, model evaluation or scientific
acceptance took place.
