# Designing a cell-penetrating peptide for a protein target

**Investigator priority · 2026-12-26.** Given a protein, design a
cell-penetrating peptide (CPP) that can reach it inside a cell and bind it.
The scientist may specify a region and ask whether the peptide could
disrupt an interaction there. A useful result identifies which candidates
merit follow-up, why, and what evidence could change that decision.

## Two distinct questions

**Investigator clarification, 2026-12-27.** Both questions belong to the
[current development priority](decisions.md#current-development-priority).

- **During design.** Does the functional requirement change which peptides
  an AI method proposes for the supplied protein?
- **After design.** What evidence for the requested function is available
  for the peptides that the method has already proposed?

A retrospective review describes the existing proposals. It cannot show
that the method would have proposed different peptides. The investigator
has left the choice between these approaches open.

### Questions about the evidence

**Investigator follow-up, 2026-12-28.** The [fifteen-method review](scientific_resources/literature/peptide_model_review_2026_12_28.md)
identifies the published claim and an open question for each method.
The investigator also asked how to interpret evidence about variants.
The following distinctions apply when reading those studies.

| Question | What can the existing record establish? |
| --- | --- |
| Did an additional requirement affect the original proposals? | A list of outcomes alone cannot establish what caused the model to propose them. Some methods in the review take both identities as given. |
| Did the study change the provider's code? | Reading saved results leaves the provider unchanged. A claim about a different implementation needs the exact release and its source history. The model name alone cannot settle this. |
| What does a later change in the order of results mean? | It records a change of preference over the same observations. It supplies no new evidence of intracellular access or binding. |
| Can a related sequence inherit the evidence for its parent? | A variant has a different identity. Sequence similarity does not establish retained binding. A different classifier score does not demonstrate a change in cellular exposure. |

The choice of a scientific policy remains open. A separate
[reverse search question](scientific_resources/literature/peptide_model_review_2026_12_28.md#given-a-peptide-which-proteins-might-bind-it)
starts from a supplied peptide and asks which protein partners have
supporting evidence.

**What does “high probability” mean here?** The three accepted classifiers
assign scores to recorded sequence views. None has established calibration
for cytosolic exposure of the intact material, binding at a specified site
or disruption of a protein interaction. The [retrospective review](cpp_mdm2_supplement_2026_12_27.md#do-the-two-measurements-and-the-cpp-score-refer-to-the-same-material)
finds no validated correspondence for making that inference from this
workbook. The design question remains open.

**Reading saved results.** The [profile notes](../docs/content/user/common_assessments.md#read-the-notes-behind-an-output)
preserve the distinction between the declared meaning of a field and
the evidence available for an individual specimen. For example, a
conditional output can have a definition even when no observation was
reported. The notes describe the saved profile and supply no additional
experimental evidence.

**Pending proposal.** The first draft put a penetratin review ahead of the
target question. That exercise tests attribution but cannot test recognition
of a specified region. Keep it as a control. Start the joint design problem
now, as envisaged in [Case A](design_examples.md#2-case-a--protein-binder-with-cpp-properties)
and the [scientific trajectory](scientific_trajectory.md#milestone-4--joint-molecular-target-and-functional-design).
The [December handoff](pause_checkpoint_2026_12_05.md#first-work-after-the-pause)
leaves the case open. The investigators still choose the target, chemistry,
evidence requirements and action. This document proposes work for review.

[First joint review](mdm2_cpp_pilot_feasibility_2026_12_26.md) ·
[Specimen coverage](cpp_binder_coverage_2026_12_26.md) ·
[Reference overlap](cpp_reference_coverage_2026_12_27.md) ·
[MDM2 supplement](cpp_mdm2_supplement_2026_12_27.md) ·
[Chemical correspondence](#which-molecule-does-the-prediction-describe) ·
[Case feasibility](#can-the-proposed-case-answer-the-question) ·
[Work order](#route-and-responsibilities) ·
[Worked decision](#3-make-two-decisions-on-the-same-evidence) ·
[Evaluation](#4-test-selection-on-the-fixed-pool) ·
[Checks](#validation-and-handoff)

## First deliverable

The [MDM2 brief and evidence table](mdm2_cpp_pilot_feasibility_2026_12_26.md)
apply two questions to a fixed pair from the literature. Which candidates
meet the stated criteria for follow-up? Which would benefit from a missing
assessment? Either list can be empty. A later comparison of design methods
would need independent evidence.

| The brief records | Proposed example for discussion |
| --- | --- |
| Target, species, construct, state, source and residue mapping | MDM2 as the target and p53 as the interaction partner. Use [1YCR](mdm2_t0_qualification.md#actual-source-and-molecular-admission) as a structural reference with its recorded coverage. |
| Requested region and intended effect | The p53-binding region of MDM2. Distinguish recognition of the region from a request to inhibit the MDM2–p53 interaction. Leave competition outside a binding-only question. |
| Peptide identity and permitted changes | Name each starting material, occurrence, chemistry, termini and permitted variation. Distinguish a single peptide with both properties from a carrier conjugate. Preserve any unknowns. |
| CPP requirement and context | Specify the relevant cellular context and intended compartment. State whether a sequence-level CPP prediction is useful for triage and what evidence would demonstrate access. |
| Decision and comparison | Name required evidence, preferences, exclusions, reference, independent check and the result that would cause the investigator to stop. Record who chose the criteria and when. |

### Can the proposed case answer the question?

**First task.** Before developing an adapter or choosing a generator,
match the records in the [workflow inventory](implemented_workflows_2026_12_05.md)
to the brief. For each source identify the actual peptide, target construct,
measured endpoint, role in the study and remaining gaps. The documentary
review found the following limits.

| Available reference | Useful for | Why it cannot complete the joint case alone |
| --- | --- | --- |
| [D52 and 1YCR](target_directed_demonstrator.md#objective-and-scientific-boundary) | Structural rehearsal with a defined region | The structural reference provides no CPP assessment for that peptide. |
| [T1a and the assay review](mdm2_p4_experimental_eligibility_2026_11_12.md#first-question-which-experimental-molecule-would-a-prediction-describe) | Checking that the right measurement follows the right specimen | The Li parent competitor and the 1YCR peptide have different boundaries. The closer Yadahalli peptide comes with a different receptor construct. |
| [C1 penetratin](#cpp-control-using-existing-evidence) | Checking attribution of CPP predictions and uptake observations | These observations describe different subjects from the MDM2 tutorial ligand. |
| [CPP-09](case_study_cpp_anticancer_mdm2_mdmx.md) | Reviewing published evidence across both objectives | The stapled peptide exceeds the current sequence-only pose contract. The cited MDMX structure cannot stand in for MDM2. |

**First review, 2026-12-26.** The [published pair](mdm2_cpp_pilot_feasibility_2026_12_26.md#evidence-on-the-same-two-names)
supports comparison of binding and intracellular interaction results.
Keep the fluorescent derivatives and structural references distinct.
The [two manual decisions](mdm2_cpp_pilot_feasibility_2026_12_26.md#two-proposed-decisions)
give an empty strict shortlist and identify ATSP-7041 for source review.
Reconcile the exact materials and endpoints before combining studies.
The known outcomes preclude using this pair as a blind evaluation.

**Documentary replay, 2026-12-27.** The [worked case](../docs/content/showcase/mdm2_p53_review.md)
reopens eight parent observations by occurrence and source. The four
labelled specimens and three structural references have their own entries.
The [reading notes and architecture review](mdm2_cpp_pilot_feasibility_2026_12_26.md#reading-the-papers-from-python)
show why the apparent difference between fluorescence and reporter findings
does not establish a conflict for one intact molecule. Independent source
review remains open.

## Can CPP predictions narrow a search for binders?

**Proposal for review, 2026-12-26.** Compare three decisions at the same
follow-up budget. Keep the target evidence fixed. Start with the target
alone, then examine a CPP preference among otherwise comparable candidates.
Use mandatory CPP support as a sensitivity check. A preference can change
which tied candidates get reviewed while leaving a strong candidate with
an uncertain CPP assessment visible.

Distinguish where the signal enters the process. Screening before an
expensive target assessment changes which candidates ever receive that
assessment. Comparing complete assessments at the end changes the
shortlist. Conditioning proposals on CPP evidence changes the search
itself. The first question concerns cost and missed opportunities, the
second concerns selection quality, and the third concerns generation.
PeptideMT can already replay selection on saved evidence. No integrated
CPP-guided binder generator has been qualified here.

The [available methods](implemented_workflows_2026_12_05.md#what-the-library-can-do)
include [LightCPPgen](lightcpp_experimental_acceptance_2026_11_13.md),
[PerseuCPP](perseucpp_experimental_acceptance_2026_11_15.md) and
[CPP2Vec](cpp2vec_experimental_acceptance_2026_11_27.md#accepted-resource-and-interpretation).
Their current acceptances cover exploratory predictions for compatible
sequence views. An assigned CPP class probability does not estimate the
probability that the intact molecule reaches a compartment and binds the
target there. Estimating that joint probability would require matched
outcomes and calibration in the intended population. Keep the three
outputs separate. Preserve disagreement, unsupported chemistry and
missing results. PerseuCPP's conditional efficiency remains auxiliary.

### Which other classifiers belong in the review?

**Investigator request, 2026-12-27.** Include methods based on molecular
graphs, residue graphs, language models and chemically modified peptides.
The [literature comparison](scientific_resources/literature/cpp_classifier_comparison_2026_12_27.md)
covers 18 further classifiers. It records each paper's endpoint, data
sources and limitations. Only the three resources above have local
experimental acceptance.

| Question for the proposed review | Evidence to examine | What would resolve it |
| --- | --- | --- |
| Can two compounds with the same sequence be distinguished? | CellPPD-Mod and CellPPDMod2, GraphCPP, SSEL-CPP, BChemRF-CPPred and ConvBoost-CPP | Evidence that the authors represented the actual chemical distinction and reported observations for that class. |
| Do the papers test different populations? | Both DeepCPP papers, pLM4CPPs, Bi-TEAM and the CPP1708 comparisons | Membership of the development and test partitions, origin of negative labels and shared assay sources. |
| Does a reported positive correspond to the question about the target? | The selected TriplEP-CPP microscopy observations, POSEIDON and the MDM2 supplement | The [same material](#which-molecule-does-the-prediction-describe) and the relevant experimental outcomes, including failures and limits. |

Start with the first question. A file format that accepts an annotation
can still discard the distinction it describes. Keep the remaining methods
in the review even where the evidence covers only sequences or a single
benchmark.

**Proposed path from the catalogue to PeptideMT.** Give each candidate
a documented disposition. A paper can remain a reference for interpreting
an assay or a benchmark. A candidate for software integration needs an
identifiable implementation and model version, reuse terms, a description
of the supported chemical forms and a definition of its outputs. Record
any missing item and what evidence would resolve it on the existing card.
For example, the [GraphCPP review](graphcpp_readiness_2026_11_26.md)
leaves the model version open, while the [CellPPDMod2 review](scientific_resources/tools/cellppdmod.md#cellppdmod2-version-review--2026-12-27)
leaves the experimental evidence for that release open.

Bring the documented scope of each proposed integration to scientific
review before implementation. Software reproducibility, experimental
acceptance and any future use of several scores together are distinct
decisions. The three current acceptances stay unchanged.

### How does benchmarking relate to this pilot?

The [benchmark guide](benchmarking_2026_12_27.md) covers a second use of
PeptideMT. The first question is how much comparable evidence is available
for the same occurrences. The [coverage audit](benchmarking_2026_12_27.md#try-the-coverage-audit)
reveals when different methods returned results on different subsets.
The [reference audit](benchmarking_2026_12_27.md#check-the-study-before-and-after-results)
illustrates why a repeated source observation can inflate that count.
The [several-method example](benchmark_statistics_2026_12_27.md#compare-several-methods)
keeps the cases behind each difference visible. The investigators plan to
[develop their own predictors](benchmarking_2026_12_27.md#future-predictors-developed-by-the-team)
in future. Local and external versions need the same scrutiny of prior use.
A scientific benchmark also needs matching observations and an agreed endpoint.
The effect on design decisions would require an additional comparison
against the same target evidence and follow-up budget.

### What the existing CPP results tell us

The counts below compare the direction of each saved score difference
with the reported fluorescence ordering. The last column counts pairs
where all three methods gave the same direction.

| Existing comparison | LightCPPgen | PerseuCPP | CPP2Vec | All three agree |
| --- | ---: | ---: | ---: | ---: |
| [Chu, U2OS](cpp_chu_u2os_pilot_2026_11_28.md#declared-comparison) | 1/6 | 2/6 | 5/6 | 0/6 |
| [BaggingCPP, HeLa](cpp2vec_experimental_acceptance_2026_11_27.md#baggingcpp-comparison) | 2/4 | 4/4 | 2/4 | 1/4 |

The contrasts share specimens within each panel. The panels involve
labelled materials and different assay contexts. Even the method with
the most matching directions changes between panels. These counts
describe the archived comparisons. They cannot tell us which binders
would be lost, establish a preferred classifier or justify a voting rule.

Agreement can also accompany a shared error. In the [Sanders panel](cpp_sanders_pilot_2026_11_26.md),
LightCPPgen and PerseuCPP both placed Peptide-6 below Peptide-5 despite
the opposite reported internalization result for the modified specimens.
The [C1 case](cpp_C1_2026_11_15.md) also separates the scored canonical
views from the experimental specimens.

**Specimen review, 2026-12-26.** The [coverage table](cpp_binder_coverage_2026_12_26.md#what-was-measured)
links 22 experimental specimens to the four panels' scored cores.
None has a matching MDM2 measurement in those panels. Of ten additional
records from the MDM2 literature, [MP-081](cpp_binder_coverage_2026_12_26.md#the-one-matched-identifier)
has both an affinity measurement and a target-independent cytosolic
exposure readout. This tagged derivative has no applicable CPP score in
the review. We still lack a panel that can measure the cost of excluding
binders on the basis of a CPP prediction.

**Reference comparison, 2026-12-27.** The [35 MDM2 sequence displays](cpp_reference_coverage_2026_12_27.md#do-any-mdm2-records-have-matching-cpp-evidence)
have no exact match in the four panels or the searched CPPsite3 and
Wender indexes. A second check found [425 distinct strings](cpp_reference_coverage_2026_12_27.md#what-do-the-predictor-reference-files-share)
shared by training and evaluation files. Of these, 298 occur on opposite
sides only across different methods. None of the 22 pilot cores appears
in these ten files. Limited fit histories and prior panel selection still
prevent an independent validation claim.

**Extended review, 2026-12-27.** In [six archived studies](cpp_reference_coverage_2026_12_27.md#what-changes-when-we-include-six-archived-studies),
none of 521 distinct strings matches the 35 Li displays. Separately,
[Supplementary Data 1](cpp_mdm2_supplement_2026_12_27.md) reports both
binding and four-hour cytosolic exposure for 206 of 413 peptide IDs.
There are 172 numerical pairs and 34 pairs with an inequality.
The earlier MP-081 reference is among the 172. This answers the question
of measurement coverage. It leaves unresolved which experimental forms
have a validated representation for these classifiers.

### A two-slot counterexample

The [synthetic check](../devtools/tests/test_cpp_review_choices.py) has five
anonymous records with no sequences. X and Y are fictional flags. No
classifier score was converted into a flag. A has the strongest target
support, B and C tie next, and D follows. E lacks target evidence. The
baseline gives B priority in the tie by its fixed name, independent of
input order.

| Record | Target priority | X | Y |
| --- | --- | --- | --- |
| A | 1 | Negative | Positive |
| B | 2 | Missing | Positive |
| C | 2 | Positive | Negative |
| D | 3 | Positive | Positive |
| E | Unresolved | Positive | Positive |

PeptideMT applies the eligibility checks to one assessment. The two
review slots are assigned in separate manual rounds. The right-hand
columns ask how many choices would have joint support under two
hypothetical sets of independent outcomes. Neither set informed the
decisions.

| Decision | Eligible | Reviewed | If only A and B succeed | If only C and D succeed |
| --- | --- | --- | ---: | ---: |
| Target alone | A, B, C, D | A, B | 2 | 0 |
| X breaks the B/C tie | A, B, C, D | A, C | 1 | 1 |
| Require X | C, D | C, D | 0 | 2 |
| Require Y | A, B, D | A, B | 2 | 0 |
| Require X and Y | D | D | 0 | 1 |

Requiring X excludes A and leaves B unresolved for different reasons.
Requiring both signals leaves a slot unused. E never qualifies through
CPP evidence alone. Reversing the candidate order and reading provider
rows in the opposite order preserved all five decisions. The exercise
shows why the flags alone cannot establish which decision works best.

### What would answer the question

1. **Selection on a fixed pool.** Find results for the same chemical
   entities with independently assessed target recognition and access
   to the intended compartment. Check construct, region, specimen,
   assay context, prior exposure and overlap with training or tuning
   across all participating methods. Keep an exact reference match,
   documented use in a model fit and unknown exposure distinct.
   The [first specimen table](evidence/cpp_binder_coverage_2026_12_26.csv)
   shows why the current panels cannot answer the question. The
   [supplement review](cpp_mdm2_supplement_2026_12_27.md#what-constitutes-one-observation)
   establishes how much paired data exists. The [chemical correspondence
   review](#which-molecule-does-the-prediction-describe) asks what claim
   each record can support. A claim about the measured chemical entity
   needs a supported input for that entity. A claim about a related
   canonical core needs separate evidence on that core. Leave the
   predictor comparison open while this correspondence is unverified.
2. **Cost of excluding candidates.** Apply the [fixed-pool comparison](#4-test-selection-on-the-fixed-pool).
   Keep independent outcomes hidden during selection. Compare supported
   joint outcomes per budget, supported binders lost, unsupported views,
   assessment costs and unused slots. A change in the number of expensive
   assessments would need a separate cost comparison against the same
   original pool, counting CPP evaluation and failed attempts as well.
   Include independent evidence on excluded candidates. When only
   shortlisted candidates have outcomes,
   the number of missed successes remains unknown. Report that uncertainty.
3. **Influence on the search itself.** A fixed list can answer whether
   CPP information changed selection. To claim it improved the search,
   a later study must compare separate proposal histories with and without
   that information, the same total budget and the same independent final
   review. Record when the signal first became available and what decision
   it affected. Improvements in the guiding score alone do not answer the
   biological question. See the [D30 comparison](multiobjective_optimization.md#9-reproducible-comparisons-and-a-bounded-next-decision)
   and [design study review](#5-decide-whether-to-commission-a-design-study).

No model, threshold, combined score, binder generator or feedback policy
has been adopted for this question.

### Which molecule does the prediction describe?

**First documentary result, 2026-12-27.** The [source review](cpp_mdm2_supplement_2026_12_27.md#what-a-name-only-match-would-change)
found ten extra cross-ID associations in a hypothetical name-only match.
The 206 published pairs remain paired by ID. Their same-form and batch
correspondence cannot be established from row labels alone. The controls
below cover this first reading. Individual chemical assignments and the
count of validated full-specimen predictions remain unresolved.

**Proposed scope.** Start with the material used in
each assay. The first deliverable is a table showing where the evidence
stops for each published ID. The review uses existing records without
constructing sequences, preparing molecules or running models.

**1. Check the interpretation on known examples.** These cases expose
different ways of attributing a result to the wrong subject.

| Example | Expected interpretation |
| --- | --- |
| [MP-081, row 4](cpp_mdm2_supplement_2026_12_27.md#coverage-by-peptide-id) | The two fields share an ID. Retain the azide-labelled derivative. Neither result transfers to unlabelled ATSP-7041. |
| [Chu J11 and J23](scientific_resources/datasets/chu-u2os.md#assay-and-availability) | The same listed core has two linkers. A classifier receiving only that core has no input that distinguishes the linkers. Keep two specimens even if the sequence input is identical. |
| [C1 penetratin](cpp_C1_2026_11_15.md#frozen-queries-and-experimental-entities) | An existing prediction belongs to the declared core. The uptake fit belongs to the labelled Wender specimen. Preserve the link and both identities. |
| [Repeated chemical names](cpp_mdm2_supplement_2026_12_27.md#what-constitutes-one-observation) | Four names each occur on two paired rows. Retain all eight IDs. A common name cannot establish a common batch or justify averaging. |

**2. Review each link separately.** Keep one source row per MP-ID with
separate entries for binding and exposure. Record a source locator and
reason for every judgment. Leave missing or contradictory details visible.

| Question | What to record |
| --- | --- |
| What material was measured? | For each assay, keep the reported chemical name, termini, stereochemistry, noncanonical residues, crosslinks, tag, linker and cargo as documented. Distinguish explicit absence from missing information. Keep the receptor construct and cell context with their own measurements. |
| Is the same chemical form documented for both assays? | Record agreement, an explicit difference or unresolved identity. Record batch identity separately. Shared row position alone supports only the published pairing. |
| What does each classifier receive? | For each method, cite the accepted input contract and any existing view. Identify information that the input omits. Distinguish a documented core-only relation, an explicitly unsupported form and insufficient information. Claim coverage of the measured form only with evidence for that correspondence. |
| Does the output address the observation? | Record CPP classification, binding KD and NanoClick EC50 separately. Even a fully documented sequence cannot turn a class score into a quantitative exposure prediction. |

The accepted [LightCPPgen](lightcpp_experimental_acceptance_2026_11_13.md),
[PerseuCPP](perseucpp_experimental_acceptance_2026_11_15.md#interpretation-and-chemistry-obligations)
and [May CPP2Vec](cpp2vec_experimental_acceptance_2026_11_27.md#accepted-resource-and-interpretation)
contracts cover explicit sequence views. None currently establishes
complete chemical representation of the modified series. Where the same
limitation applies throughout a documented block, cite it once and mark
exceptions for individual review. Never remove a modification to produce
a compatible input.

**3. Report coverage before deciding on a study.** Retain the 413-ID
inventory and account for all 206 paired IDs, including the 172 numerical
pairs and 34 pairs with a bound. Report separately how many have confirmed
same-form evidence, how many of those have a supported representation per
method and which claims the endpoints allow. Show unresolved cases and
reasons at each step. Count each ID once per method. The overlap between
methods is a separate count.

If no measured form qualifies, report that limit and stop the full-molecule
comparison. A separate question about the usefulness of a core as a proxy
would need explicit investigator review and independent evidence linking
the core to the modified material. The original [intact-parent and site
requirements](mdm2_cpp_pilot_feasibility_2026_12_26.md#design-brief) remain
open. This proposal changes no chemistry, preprocessing or acceptance rule.

## Evidence for each candidate

Use one row per occurrence and chemical realization. Identify the actual
evaluated view in every cell. Keep raw observations, source, applicability
and uncertainty available. These are review questions, with separate
criteria for computational follow-up and experimental support.

| Question | Evidence to inspect | Limit on the conclusion |
| --- | --- | --- |
| Does the peptide have CPP support? | Method-specific predictions on eligible sequence views. | A classifier supports a sequence hypothesis. It cannot establish uptake or delivery. |
| Can the peptide reach the target compartment? | Evidence on the applicable specimen in the stated cellular context. Record labels, cargo, compartment and what the assay measures. | Keep total uptake, access to the compartment and engagement of the target separate. |
| Is the peptide at the requested region? | Mapped receptor and peptide from one pose, target region, observed contacts and coverage in the same frame. | A site label records intent. Structural overlap supports a placement hypothesis. |
| Does it bind the target? | Independent recognition evidence or a binding measurement on the declared construct and peptide. Retain endpoint, units and assay context. | Pose rank and model confidence cannot establish affinity. |
| Could it disrupt the specified interaction? | Compare the mapped region with the named partner interface. Look for a compatible competition or displacement observation. | Overlap motivates a competition hypothesis. A claim of inhibition requires evidence for that effect. |
| What else could explain the result? | Selectivity, membrane damage, assay interference or other controls relevant to the stated question. | Keep competing explanations visible when the necessary controls are missing. |

A strong result in one column cannot compensate for a missing required
result elsewhere. Preserve `met`, `not_met` and `unresolved` for the precise
checks defined by the investigator. Record why evidence is missing,
conflicting or outside scope. Keep the [D09 and D15–D32 distinctions](decisions.md#accepted-conceptual-architecture)
between proposal, assessment, selection and independent evaluation.

## Route and responsibilities

| Step | Lead and deliverable | When to advance |
| --- | --- | --- |
| 1. Check feasibility | Investigators match sources to the brief. PeptideMT prepares the review controls. | Identify the usable pool or document the mismatch. A reviewer can distinguish declared context, observations and gaps. |
| 2. Check the region | PeptideMT receives one saved two-participant example from BindingMT and MolSysMT. | A valid pair can be traced to one pose. A switched receptor and an off-region pose give different diagnoses. |
| 3. Review a supplied pool | PeptideMT records separate decisions for shortlisting and missing evidence. | A second researcher reproduces both lists, reasons and empty outcomes. |
| 4. Test selection utility | Investigators compare decisions on the same pool against a baseline chosen in advance. | Report improvement, no improvement or insufficient independent evidence. |
| 5. Review a design study | Investigators decide whether to commission redesign or de novo proposals. | The proposal specifies supported chemistry, baseline, evaluation, budget and stopping rule. |

Use the first brief to guide the review corrections. The structural and
CPP checks can proceed independently. Join evidence only for a verified
common subject. Agree the comparison in step 4 before examining the
outcomes used to judge it. Steps 4 and 5 require their own scientific review.

### 1. Show what the existing round actually checked

**Implemented and checked locally, 2026-12-26.** The
[saved-pose tests](../tests/test_round_docking.py) exercise
[`review_round`](../src/peptidemt/design_round.py) with matching and
conflicting declarations. A reviewer can now see the target, reference,
requested site and each pose's recorded scope. The
[`verified_ligand_pose`](../src/peptidemt/round_docking.py) output still
checks availability. A separate result is needed for observed placement.
[Implementation and replay checks](infrastructure_review_2026_12_01.md#reviewing-candidate-identity-and-saved-pose-scope).

**Source check, 2026-12-26.** On [PeptideMT f2a0d16](https://git.uibcdf.org/MolI/peptidemt/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28)
with Python 3.14.10, the `prepared` fixture supplied one invented pose with
a ligand mapping. The archive, pose index, occurrence and sequence stayed
fixed. Only the caller's site declaration and requested site changed.
The check used `bind_round_docking`, `import_round_docking_assessment`,
`select_assessments` and `review_round`, with no engine or real geometry.

| Declared site | Requested site | Observed availability and selection |
| --- | --- | --- |
| A | A | `True`, `input-1` selected |
| B | B | `True`, the same `input-1` selected |
| A | B | `unresolved`, `declared_site_does_not_match`, empty selection |

The original compact policy review omitted the site in both successful
cases. Neither case measured where the peptide sat. The new review shows
both declarations and the ligand-only scope while preserving the original
outcomes and D35 decisions. See also the [review regressions](#review-regressions).

### 2. Check both participants and the requested region

1. **Receive the whole saved complex. Completed for one tutorial on 2026-12-26.**
   The [PeptideMT readback](infrastructure_review_2026_12_01.md#checking-both-participants-in-the-saved-tutorial)
   links both saved poses to the original round, archive, native stage,
   atom maps, frame, state and coverage. With the receptors exchanged,
   both ligand checks still pass. BindingMT rejects the complex on the
   first receptor comparison. This [mouse MDM2 example](target_directed_demonstrator.md#saved-haddock3-tutorial-pose-in-a-design-round--2026-12-01)
   supplies no site declaration, human [1YCR comparison](target_directed_demonstrator.md#pose-evaluation-reference-for-kn--2026-11-30)
   or evidence for either published candidate.
2. **Inspect the region. Proposed next step.** Agree on the [regional
   evidence requirements](#regional-evidence-for-review) before calculating contacts.
   Compare the observed receptor positions with the requested region and,
   when relevant, the partner footprint. Report contacts inside and outside
   the region, the contact definition and which positions lack coverage.
   Review the decision rule before use. Keep a missing receptor map
   unresolved. Reject contradictory maps. A verified placement elsewhere
   can fail a defined site criterion even when the ligand check passes.
   For [multiple poses](../docs/content/user/common_assessments.md#use-several-saved-poses-in-one-assessment),
   retain each pose's context, coverage and result together. Never combine
   the matching declaration of one pose with the contacts of another.
   Test a pair where only the lower-ranked pose meets the regional criterion.
   Report the prespecified pose and any best-of-set analysis separately.
3. **Check applicability before comparison.** BindingMT's
   [reference comparison](https://git.uibcdf.org/MolI/bindingmt/src/commit/7ce7f4df2ddae63b019d176553ba12b4cdde02c9/bindingmt/interface_reference.py)
   requires complete protein-chain heavy atoms, amino-acid groups and
   explicit residue correspondence. A new peptide need not share the
   reference partner's sequence. Do not impose that correspondence to
   obtain a score. Use a receptor-side comparison only within a reviewed
   scope. The current PeptideMT pose receiver requires a canonical
   sequence-only proposal. Keep explicit peptide chemistry attached to
   its source, even when that leaves this route unavailable.
   Preserve the [capped-reference question](https://git.uibcdf.org/MolI/molsysmt/issues/655)
   and [MolSysMT's current cap limits](https://git.uibcdf.org/MolI/molsysmt/src/commit/942c8483cfcd63ad5dc864c6caf76323359f27c1/molsysmt/build/add_missing_terminal_cappings.py).
4. **Keep site information traceable.** In the existing
   [D52 K/N cases](d52_bindingmt_consumer_case_disposition_2026_11_24.md#effective-kn-requests-and-local-receiving),
   K receives the C15 regional annotation. N is prepared independently
   without it. Keep reference geometry for evaluation. Agreement with
   information supplied to a method cannot count as independent discovery
   of that site. C15 does not prescribe fifteen contacts.

#### Regional evidence for review

The [BindingMT tutorial check](https://git.uibcdf.org/MolI/bindingmt/issues/54)
uses the two named models and their embedded native files. Before using a
different archive, establish how BindingMT can verify both participants
against its native source and report the corresponding maps. PeptideMT
should link that result to the original binding digest and occurrence.
Keep the complex unresolved when only the ligand has been verified.

Start with a **descriptive result for each pose**. Keep the requested
region and the observed receptor footprint as independent inputs to the
comparison. Review the scientific rule for judging overlap before using
the result in selection. A site-free case can report a footprint while
leaving the regional question unanswered.

| Question | Source of the answer | What PeptideMT should check |
| --- | --- | --- |
| Which positions were requested? | BindingMT [`BindingSite.resolve_region`](https://git.uibcdf.org/MolI/bindingmt/src/commit/bc40121693131cc9904779cec7f6821bfdc0afcd/bindingmt/core/site.py) and MolSysMT correspondence | Preserve the original construct, numbering and region source. Record each mapped and missing position. A change of carrier needs explicit atom and frame correspondence. |
| Which contacts were observed? | BindingMT [`calculate_interface_contacts`](https://git.uibcdf.org/MolI/bindingmt/src/commit/bc40121693131cc9904779cec7f6821bfdc0afcd/bindingmt/contacts.py) | Tie the analysis to the verified pose, coordinate digest, frame, state and ordered participant maps. Keep the selected atoms, cutoff with units, local and source pairs, group coverage and calculation ID. |
| Which receptor positions contributed? | BindingMT [`BindingInterface.project_footprint`](https://git.uibcdf.org/MolI/bindingmt/src/commit/bc40121693131cc9904779cec7f6821bfdc0afcd/bindingmt/core/interface.py) | Retain the contributing pairs. Compare unique receptor positions on the stated source axis. Distinguish an evaluated empty footprint, contacts only outside the region, missing coverage and a calculation that never ran. |

**Capacity check from source.** The tutorial has 849 × 144 = 122,256
possible atom pairs per pose. The owner's default `max_dense_pairs` is
65,536. An all-atom request at that limit would stop before contact
detection. Record such a refusal as unevaluated. Choose the atom scope
for its scientific meaning, then check the budget. Restricting the
receptor to the requested region would hide contacts elsewhere.

**Synthetic controls completed locally, 2026-12-26.** The [invented
two-pose case](../devtools/tests/test_pose_region_controls.py) uses a
mock archive reader and the public round functions. One pose declares
the requested region and has only outside observations. The other
shows overlap and declares a different region. Combining the two would
invent agreement. In a second case both declarations match and only the
lower-ranked pose has overlap. The archived tutorial retains its original
absence of a ranking declaration.

The test compares supplied labels, with separate checks for a changed
binding, frame, state, coordinate identity or participant maps. Repeated
observations remain traceable to one distinct position. The test separates
an evaluated empty observation, partial coverage, a missing map, a budget
refusal and a missing requested region. These checks live in the test
fixture. The public API still reports ligand availability. No contacts
were calculated. The construct, atom scope, contact definition and
interpretation remain open for scientific review.

**Reading independent source notes, 2026-12-28.** The
[public example](../docs/content/showcase/candidate_evidence.md) now
shows why a ligand availability flag and a regional observation can
refer to different poses of the same input. The
[reader](infrastructure_review_2026_12_01.md#reviewing-saved-evidence-by-occurrence)
keeps the declaration, verification scope and supplied statements on
each pose. An unresolved observation retains its reason. Region labels
remain source text. The reader performs no contact calculation or
overlap test. The scientific questions above remain open.

#### Where ModelMT fits

**Inventory received, 2026-12-28.** ModelMT [recorded a decision](https://git.uibcdf.org/MolI/modelmt/src/commit/e66304a38ae27f0948304b01e2e58a96b890de35/devguide/peptidemt_inventory.md)
for each of the [fifteen methods](scientific_resources/literature/peptide_model_review_2026_12_28.md)
requested in [ModelMT #12](https://git.uibcdf.org/MolI/modelmt/issues/12).
[PeptideMT #23](https://git.uibcdf.org/MolI/peptidemt/issues/23) tracks the
separate reverse search question. The [request check at 6812ac9](https://git.uibcdf.org/MolI/modelmt/src/commit/6812ac92bf38fd64eea6ee506b05e7205115844f/devguide/requests.md)
still reports no execution adapter.

**What another component can read.** At [6812ac9](https://git.uibcdf.org/MolI/modelmt/src/commit/6812ac92bf38fd64eea6ee506b05e7205115844f/devguide/offline.md#inspect-a-saved-single-chain-archive),
`modelmt.experimental.open_prediction` reads a pinned single-chain
Boltz-2 archive in the `molsysmt.structure_prediction@1` format.
The [example consumer](https://git.uibcdf.org/MolI/modelmt/src/commit/6812ac92bf38fd64eea6ee506b05e7205115844f/devguide/evidence/receive_sample.py) checks the import's
`result_id` before resolving a `candidate_id`. The
[substitution test](https://git.uibcdf.org/MolI/modelmt/src/commit/6812ac92bf38fd64eea6ee506b05e7205115844f/devguide/evidence/README.md#saved-sample-references)
shows that a different import can reuse a candidate ID. The import
preserves failed attempts in `outcomes`. A record of the read leaves
the original producer unknown when its provenance is missing.
[General result persistence](https://git.uibcdf.org/MolI/modelmt/src/commit/6812ac92bf38fd64eea6ee506b05e7205115844f/devguide/public_api_design.md#save-a-result-and-recover-one-output)
remains a proposal. A single-chain archive provides no complex or interface evidence.

**Proposed next check.** Can another reader reopen a PeptideMT review
and trace one external reference after moving the files? Use invented
records and a separate manifest for the [review](infrastructure_review_2026_12_01.md#reviewing-saved-evidence-by-occurrence).
Keep the assessment digest unchanged. Bind the supplied notes and lookups
to that review separately. Keep the PeptideMT input token distinct from
the ModelMT result and candidate IDs. Require identical readback after
relocation, preservation of failures and unknown provenance, and a clear
failure if a note or referenced import changes. This would test file
identity and provenance only. The example would leave both public APIs
and the scientific decisions unchanged.

**Earlier status, 2026-12-28.** [ModelMT at 9199fb0](https://git.uibcdf.org/MolI/modelmt/src/commit/9199fb0b9d75867a9d0ec2d560f8a1161bbe8eaf/devguide/README.md)
is an incubating member of MolSysSuite. Its [five experimental profiles](https://git.uibcdf.org/MolI/modelmt/src/commit/9199fb0b9d75867a9d0ec2d560f8a1161bbe8eaf/devguide/model_catalogue.md)
cover three saved-result formats and two Boltz distributions. The
[request check](https://git.uibcdf.org/MolI/modelmt/src/commit/9199fb0b9d75867a9d0ec2d560f8a1161bbe8eaf/devguide/requests.md) reports `ready=False` for every profile.
ModelMT has no execution adapter at this revision. This pilot requires no
ModelMT installation.

The [earlier proposal](https://git.uibcdf.org/MolI/modelmt/src/commit/015ea4a9242e400b73d633b535f29cb1e19b6dde/README.md)
and [admission discussion](https://git.uibcdf.org/MolI/MolSysSuite/issues/146)
give the original context. The [relative-placement control](https://git.uibcdf.org/MolI/modelmt/src/commit/015ea4a9242e400b73d633b535f29cb1e19b6dde/devguide/evidence/README.md#two-blind-spots-in-the-distance-comparison)
shows why apparently sound parts still need a check of their relationship.

**What did the model propose?** [PepMLM](scientific_resources/tools/pepmlm.md)
proposes a peptide sequence given a target sequence. [PepGLAD](scientific_resources/tools/pepglad.md)
describes both joint sequence and structure design and conformation prediction
for a supplied peptide. [AlphaFold 3](scientific_resources/tools/af3.md)
predicts a joint structure for supplied partners. These examples illustrate
why the operation matters even when the model name is known. A proposed
complex alone establishes neither binding nor inhibition. These catalogue
entries document published work. They confer no integration or acceptance.

The [ModelMT charter](https://git.uibcdf.org/MolI/modelmt/src/commit/9199fb0b9d75867a9d0ec2d560f8a1161bbe8eaf/devguide/charter.md) leaves room for a shared generative
operation while the specialist defines its scientific purpose.
Use the [division of responsibilities](https://git.uibcdf.org/MolI/modelmt/src/commit/9199fb0b9d75867a9d0ec2d560f8a1161bbe8eaf/devguide/boundaries.md) in planning.
PeptideMT owns the design brief, peptide proposals and selection. MolSysMT
owns molecular identity, correspondence and geometry. BindingMT owns
partner roles, binding studies and interface interpretation. ModelMT could
later supply or assess structural hypotheses for given identities. Preserve
the prediction and candidate IDs, failed attempts, original confidence,
reference and coverage. A new assessment of one structure remains linked
to the original model. Count shared evidence once. Revisit integration with
[BindingMT issue 55](https://git.uibcdf.org/MolI/bindingmt/issues/55) when an
owner-supported exchange exists.

### 3. Make two decisions on the same evidence

Follow the [purpose-specific selection agreement](evaluation_and_selection.md#first-candidate-selection-increment-for-review--2026-11-29).
For each decision, state its purpose, required checks, preferences, handling
of missing evidence and permitted actions. The investigator chooses the
actual policy. A positive CPP signal and regional placement might justify
further assessment while access, binding and inhibition remain open.

**Policy control, 2026-12-26.** At the same source revision as step 1,
five invented occurrences shared a sequence and had distinct origins.
Two boolean checks X and Y used equality to `True`. A missing row left
the check unresolved. The first policy required both checks to pass.
The second requested assessment when one passed and the other was
unresolved. These are software controls with no biological thresholds.

| Occurrence | X | Y | Shortlist | Missing check to review |
| --- | --- | --- | --- | --- |
| `input-0` | met | met | Yes | No |
| `input-1` | met | unresolved | No | Y |
| `input-2` | met | not_met | No | No |
| `input-3` | unresolved | met | No | X |
| `input-4` | not_met | met | No | No |

Both rounds verified on identical assessment bytes. Moving the requests
into the shortlist round failed because their tokens were outside that
selection. Withholding Y for `input-0` produced an empty shortlist.
On the original data, adding a `select_when` alternative that checked
only X admitted `input-1` and `input-2` as well. Each [alternative](../src/peptidemt/design_selection.py)
stands on its own. Test every required check in every branch intended
to enforce it.

Both policies also preserved the selected source identities in all 119
other input orders with newly assigned tokens. The first inspection
attempt read an encoded proposal as a plain dictionary and stopped with
`KeyError`. The corrected check used the [round test decoder](../tests/test_design_round_api.py)
and verified the requested occurrences after reopening. No actions ran.

#### Reproduce the review

1. Resolve retained artifacts through the [shared data procedure](README.md#shared-development-data).
   Check access, receipts and digests. Open the original assessment with
   `AssessmentSet.from_json` and `review_assessments`. Identify proposals
   by assessment, token and full record. Keep chemistry and ancestry.
2. Use [`compose_assessments`](../src/peptidemt/assessments.py) only for
   identical ordered pools with distinct run IDs and compatible profiles.
   Keep other sources separate. Record each source digest, run, token,
   output, view, limits and reviewed correspondence. A sequence match
   alone leaves molecular attribution open.
3. Save each purpose in its own round using the [policy workflow](../docs/content/user/common_assessments.md#apply-your-own-selection-policy)
   or [manual recipe](../docs/content/user/common_assessments.md#save-a-round-from-a-manual-selection).
   Keep the identical `assessment.json`, the corresponding `selection.json`
   or `manual-selection.json`, `requests.json` and `round.json`.
   Keep the reasons for empty selections and leave requests unexecuted.
4. `verify_round` covers those four files. For references outside the
   round, keep a private companion record with a digest in the case receipt.
   Include investigator, date, requirements, conflicts, reasons and any
   earlier decision. Coordinate shared history with [MolI issue 105](https://git.uibcdf.org/MolI/MolI/issues/105).
5. Have a second researcher reopen the relocated inputs with the installed
   candidate. They should recover the decision, remaining gaps and source
   links without new inference or docking and detect a substituted record.
   Record manual joins and missing public operations. Add a reproducible invented
   example to the [cookbook](../docs/content/showcase/index.md) after review.

### 4. Test selection on the fixed pool

The earlier draft placed the comparison after generation.
[D52's utility review](d52_continuation_plan_2026_11_11.md#p10--propose-and-receive-independent-target-directed-selection-utility)
allows selection to be studied on a supplied pool. This isolates the
contribution of the selection rule and may reveal a lack of candidates
or suitable evidence before a design campaign.

Before reviewing independent outcomes, record the pool and exclusions,
the candidate identity used for counting, a simple comparator, the same
follow-up budget for each policy, treatment of ties, endpoint, minimum
useful difference and stopping rule. Mark sources used for proposal,
conditioning, selection and evaluation. Report shared ancestry and unknown
training overlap. If the endpoint informed selection, treat the comparison
as descriptive.

**Proposed readout for discussion.** At equal budget, compare the number
of distinct candidates with independent support for all required endpoints.
For example, two confirmed cases and three unresolved ones could represent
between two and five supported candidates. Three confirmed cases in a
fully assessed comparison group would leave the direction uncertain.
Report the full pool, selections, unused slots, assessable cases, failures
and unresolved outcomes in each arm. Report support for each objective
separately as well. If the unresolved cases could reverse the conclusion,
report the comparison as inconclusive. Without a suitable independent
endpoint, stop at the reproducible decision and document the missing test.

### 5. Decide whether to commission a design study

Prepare a proposal for **one** design route under the same brief.
If a compatible starting peptide exists, propose a bounded redesign
comparison with its parent. Otherwise review a target-directed de novo
route and the evidence for its actual input and output support. Record
whether the method receives the protein, a region, or neither. A method
that sees the target only during later selection is a separate baseline.

Follow the [prospective study questions](peptidemt_scientific_audit_2026_11_04.md#51-prospective-utility-study-decisions-required-before-execution).
Specify what must be preserved, permitted changes, supported chemistry and
independent evaluation. Match proposal and evaluation budgets and hold the
selection rule fixed when comparing proposal methods. Keep every new identity,
parent, failed attempt, cost and tradeoff visible. Reassess both objectives
on changed peptides. The existing HydrAMP qualification concerns AMP use.
ModelMT's proposed task starts from supplied identities. A generator for
this brief still needs separate qualification.

Keep the [PMI retrospective](mdm2_pmi_retrospective_question_2026_11_12.md)
deferred and [OpenPLBind](https://git.uibcdf.org/MolI/peptidemt/issues/19)
and [elastic-network placement](https://git.uibcdf.org/MolI/peptidemt/issues/20)
as separate proposals.

## Review regressions

The [first joint review](mdm2_cpp_pilot_feasibility_2026_12_26.md#what-the-current-tools-could-verify)
adds a concrete test for identity display. Both candidates have a missing
sequence and the same input warnings. A reviewer should see each name,
chemical annotation and source before selecting either occurrence.

The earlier invented-data check at the same PeptideMT revision used
three occurrences of one sequence starting with M, with different headers,
origins and contexts. A version 2 marker was present once. The second
occurrence had an explicit abstention without a row. The third lacked
both a row and an explanation. The saved assessment retained the distinctions.

| Observation | Proposed correction | Regression check |
| --- | --- | --- |
| Both missing rows appeared as `unresolved` with only `missing_provider_row` in the policy round. | In [round review](../src/peptidemt/design_round.py), look up the declared field status by run, occurrence and output even when [selection](../src/peptidemt/design_selection.py) has no value row. Keep the row diagnostic alongside the supplied reason. | Only the second occurrence shows `abstained` and its reason. Both checks stay unresolved. A genuine zero or false value stays available. |
| The general summary displayed `sequence_changing_native_preprocessing` even for the passing marker. | Label the legacy [input checks](../src/peptidemt/inputs.py) with their Macrel scope. Show each method's actual admission and receiving findings separately. | An unchanged view can pass another profile while the original Macrel route keeps its exclusion. |
| The summary showed tokens and sequences but omitted the source context that distinguished the three records. | Give the reviewer access to the original header, source, chemistry, context and ancestry for each occurrence. Keep the evaluated view separate. | Two equal strings with different origins can be distinguished before choosing and after reopening. Swapping their context fails verification. |

**Local outcome, 2026-12-26.** The [round tests](../tests/test_design_round_api.py)
now cover all three cases. The two review functions accept
`include_proposal_details=True` for source and ancestry inspection. Field
status and Macrel scope are visible by default. The [replay comparison](infrastructure_review_2026_12_01.md#reviewing-candidate-identity-and-saved-pose-scope)
confirmed identical saved files. The [two-participant check](#2-check-both-participants-and-the-requested-region)
now passes for the saved tutorial. The [regional evidence proposal](#regional-evidence-for-review)
remains open.

## CPP control using existing evidence

Use the [C1 penetratin records](cpp_C1_2026_11_15.md) to check attribution.
Retain the original D59 LightCPPgen and C1 PerseuCPP observations, distinct
scales, views and spent [D72 ledger](evidence/cpp_C1_qualification_2026_11_15.json).
Conditional efficiency remains auxiliary. CPP2Vec was outside C1.

Use [`open_snapshot`](../docs/content/user/peptide_evidence.md) with the expected
logical ID, then `lookup` and `get_record`. Keep file digest, query, source
version, locator, specimen, observation identity, assay conditions and units.
The [three-source snapshot](peptide_evidence_multisource_contract_2026_11_24.md#checked-expectations-for-the-combined-pilot)
has 160 CPPsite3 hits and one Wender hit for one reported uptake fit.
The CPPsite3-only view must withhold that fit. Preserve
[record 2126's cargo and 7932's unresolved assignment](peptide_evidence_pilot_contract_2026_11_24.md#expected-results-for-the-selected-records),
the [modified Wender specimen](https://doi.org/10.1073/pnas.97.24.13003),
temperature discrepancy and unknown `Vmax` unit. Keep the
[later four-source snapshot](amp_hemolysis_reference_review_2026_12_01.md#combined-local-evidence-snapshot)
separate. Use invented observations to test zero, censoring, missing values,
unavailable versions and repeated references to one observation.

## Validation and handoff

Use the [PeptideMT capability review](https://git.uibcdf.org/MolI/peptidemt/issues/8)
for continuity. Follow the [reporting protocol](reporting_protocol.md)
for focused findings, linking the affected revision, reproducer and test.

The [coverage checks](cpp_binder_coverage_2026_12_26.md#offline-checks)
reconcile the specimen table with the original MDM2 panels and reproduce
the counts for three different questions about cellular access.

**Joint review controls, 2026-12-26.** The nine new tests cover the
[two-slot example](#a-two-slot-counterexample) and [pose-specific evidence](#regional-evidence-for-review).
The following run passed all 69 tests on the local review changes
[over f2a0d16](infrastructure_review_2026_12_01.md#reviewing-candidate-identity-and-saved-pose-scope).

```bash
python -m pytest --receptor=llm tests/test_design_round_api.py \
  tests/test_selection_report.py tests/test_round_docking.py \
  devtools/tests/test_mdm2_cpp_pilot.py devtools/tests/test_cpp_review_choices.py \
  devtools/tests/test_pose_region_controls.py
```

The three developer files also passed all 12 tests in a fresh process
with scientific provider imports, private data access, subprocesses and
network connections blocked. Both commands used `MolI_dev@3.14` and the
[bounded D49 profile](../AGENTS.md#standing-execution-authority-and-shared-host-resources)
on CPUs 0/1 with one numerical thread, 23 s wall time, 20 s CPU time,
8 GiB host reserve, 8 GiB address space, a sampled 512 MiB aggregate RSS
stop and 8 MiB output limit. No model or contact calculation ran.

During fixture development, an invalid evidence kind, a digest lookup in
the policy summary and missing evaluated views each stopped the expected
comparison. The fixture now uses `controlled-fixture`, the selection
report digest and explicit case identifiers. A further check caught D
missing from the expected Y eligibility list. D is eligible under Y
even though A and B occupy both review slots. The corrections are confined
to the new tests. No public policy or scientific criterion changed.

**Baseline checked on 2026-12-26.** With PeptideMT source `f2a0d16` in
`MolI_dev@3.14` and Python 3.14.10, the three commands below passed 41,
43 and 21 tests respectively. The reporting protocol test and guide index
also passed. These checks cover existing behavior. The invented policy
control above exercises decision logic. The real joint study remains open.

- Use the editable `MolI_dev@3.14` profile. Verify the interpreter, import
  origin and dependency check. Record any environment findings separately.
  Apply [D49 and the host limits](../AGENTS.md#standing-execution-authority-and-shared-host-resources)
  and [task scratch rules](README.md#temporary-development-resources).
- The December 26 `python -m pip check` reported unmet Python requirements
  for `openff-forcefields`, `openff-nagl` and `openff-nagl-models`. Conda
  lists the force-field data package. Track the base profile and Python
  metadata discrepancy with [MolI issue 103](https://git.uibcdf.org/MolI/MolI/issues/103).
  The proposed review checks require no change to the shared environment.
- For review changes, start with the focused checks below. Add reader and
  composition tests when changing evidence links. Check Ruff, formatting,
  the guide index, relative links, strict HTML and doctests as applicable.

```bash
python -m pytest --receptor=llm tests/test_design_round_api.py tests/test_selection_report.py tests/test_round_assessment.py
python -m pytest --receptor=llm tests/test_round_docking.py tests/test_interface_input.py tests/test_interface_context.py tests/test_interface_burial.py
python -m pytest --receptor=llm tests/test_evidence.py tests/test_peptide_evidence_multisource.py tests/test_assessment_composition.py
```

- The [pytest configuration](../pyproject.toml) collects `tests/` by default.
  Inventory `devtools/tests/` separately, including the [process supervision
  regression](../devtools/tests/test_process_supervision.py). Identify routine
  and environment-specific checks and record which ones actually ran.
- The [December handoff validation](pause_checkpoint_2026_12_05.md#validation-and-deferred-work)
  remains pending in the project record. Arrange the complete Linux run in a
  confirmed [Ixtlilton turn](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1).
  Record the exact tested revision, commands, environment, outcome and evidence.
  Keep later candidate results separate from the earlier handoff.
- Align the [API reference](../docs/api/public.rst) and [engine review](optional_engine_review.md)
  with [D73](cpp2vec_experimental_acceptance_2026_11_27.md), including
  `CPP2VecBundle` and `cpp2vec_method`. Track suite
  policy adoption separately in [PeptideMT issue 4](https://git.uibcdf.org/MolI/peptidemt/issues/4).

The [R3 selection](infrastructure_review_2026_12_01.md#r3-review-without-a-filter)
remains open. New model calls, training, feedback, docking, GPU use, data
distribution and releases stay outside this plan. Follow the
[scientific working agreement](design_methodology.md) for any change in
scope, chemistry, criteria or architecture.
