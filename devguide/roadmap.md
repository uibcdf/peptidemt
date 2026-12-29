# Preliminary roadmap

**Current direction, recorded 2026-12-28.** The investigator has made
[peptide binder design with an additional functional requirement](decisions.md#current-development-priority)
the priority for PeptideMT. The [two open questions](design_pilot_plan_2026_12_26.md#two-distinct-questions)
concern the effect of that requirement on AI proposals and the evidence
available after design. Cell penetration is the motivating example.
The [follow-up](design_pilot_plan_2026_12_26.md#questions-about-the-evidence) also
distinguishes the evidence for a variant from that for its parent.

**Next topic, 2026-12-28.** The investigator favours
[representing modified peptides](modified_peptides.md). Start the discussion
with terminal chemistry on a shared residue sequence. The proposed path
then checks MolSysMT correspondence and extends to modifications at
individual residues and links between sites. The
[first case and acceptance checks](modified_peptides.md#proposed-order-and-acceptance-checks)
are open for review.

**Provider inventory, 2026-12-28.** ModelMT [recorded a decision](https://git.uibcdf.org/MolI/modelmt/src/commit/e66304a38ae27f0948304b01e2e58a96b890de35/devguide/peptidemt_inventory.md)
for each of the [fifteen methods](scientific_resources/literature/peptide_model_review_2026_12_28.md)
in [ModelMT #12](https://git.uibcdf.org/MolI/modelmt/issues/12). Only Boltz-2
has experimental profiles among them. ModelMT cannot execute any of the
fifteen at the reviewed revision. See the [limits of the saved reader](design_pilot_plan_2026_12_26.md#where-modelmt-fits).
The separate [reverse target search question](https://git.uibcdf.org/MolI/peptidemt/issues/23)
starts with a known peptide. The [worked example](scientific_resources/literature/peptide_model_review_2026_12_28.md#given-a-peptide-which-proteins-might-bind-it)
distinguishes a suggested partner from a measured result and a gap in coverage.

Benchmarking remains a secondary use of PeptideMT. Infrastructure and
tutorials support the scientific work. The [December 5 checkpoint](pause_checkpoint_2026_12_05.md)
records the earlier handoff. Completed qualifications retain their
original scope.

**Target and CPP design review, 2026-12-27.** A site-specific question
may also concern disruption of an interaction. The
[proposed route](design_pilot_plan_2026_12_26.md#route-and-responsibilities)
starts by checking whether the available records describe the same
candidates. The [MDM2 feasibility review](mdm2_cpp_pilot_feasibility_2026_12_26.md)
identified gaps in chemical correspondence, access and placement.
The [first review changes](infrastructure_review_2026_12_01.md#reviewing-candidate-identity-and-saved-pose-scope)
expose candidate identity and the scope of saved pose evidence. The
[two-pose readback](infrastructure_review_2026_12_01.md#checking-both-participants-in-the-saved-tutorial)
verified both participants in the mouse tutorial and rejected exchanged
receptors. The [regional controls](design_pilot_plan_2026_12_26.md#regional-evidence-for-review)
now distinguish a matching declaration and an observed overlap on different poses.
The [coverage audit](cpp_binder_coverage_2026_12_26.md) found paired
measurements for MP-081 but no overlap with the scored CPP panels.
The [reference comparison](cpp_reference_coverage_2026_12_27.md) found
no exact match for the 35 Li MDM2 identities in the indexed CPP records.
Evaluation files share sequences with training files across methods.
The [supplementary series](cpp_mdm2_supplement_2026_12_27.md) has 172
peptide IDs with two numerical results and 34 with one limit. The
[first correspondence check](cpp_mdm2_supplement_2026_12_27.md#do-the-two-measurements-and-the-cpp-score-refer-to-the-same-material)
shows why these pairs cannot establish the probability of both functions
in an intact molecule. The [expanded review](scientific_resources/literature/cpp_classifier_comparison_2026_12_27.md)
covers 18 additional classifier records. Its first open question is which
modified forms the published comparisons actually distinguish. An independent
[selection comparison](design_pilot_plan_2026_12_26.md#what-would-answer-the-question)
would also need outcomes for candidates a CPP filter would exclude. The
[ModelMT review](design_pilot_plan_2026_12_26.md#where-modelmt-fits) describes
a possible future contribution. No ModelMT installation is required.

**Reviewing individual inputs, 2026-12-28.** The new
[read-only review](infrastructure_review_2026_12_01.md#reviewing-saved-evidence-by-occurrence)
places saved outputs, a source lookup and independent pose observations
under the corresponding input token. The [cookbook](../docs/content/showcase/candidate_evidence.md)
illustrates two ways to misattribute evidence by confusing identical
sequences or different poses of the same input.

**Saved assessment work, 2026-12-27.** The investigator asked to prioritize
the main library workflow over further benchmarking work.
[Saved assessment composition](infrastructure_review_2026_12_01.md#saved-assessment-composition)
now identifies incompatible records and lets readers trace the origin of
each run in a combined assessment or a saved round. The
[two-round example](../examples/design_round_workflow.py) uses
`verify_assessment_composition` to check the second assessment against the
two original sources before reopening the round.

**Benchmarking as a second use of PeptideMT, 2026-12-27.** The
[coverage audit](benchmarking_2026_12_27.md#try-the-coverage-audit)
is available in the checkout. The [study prototype](benchmarking_2026_12_27.md#check-the-study-before-and-after-results)
checks a single-source register with invented observations. The
[first paired comparison](benchmark_statistics_2026_12_27.md#run-the-fixed-panel-comparison)
reports coverage and descriptive ROC-AUC under D75. D76 extends this
to [each pair of selected methods](benchmark_statistics_2026_12_27.md#compare-several-methods)
on invented data. The separate [Sanders audit](benchmark_reference_panel_2026_12_27.md#retrospective-audit-of-sanders)
keeps the historical panel retrospective. The
[documentation checks](benchmark_reference_panel_2026_12_27.md#three-examples)
flag conflicts and missing evidence for a proposed independent study.
Researchers can [replay the review](benchmark_reference_panel_2026_12_27.md#reproduce-a-saved-review)
against a specific local evidence snapshot.
[D77](benchmarking_2026_12_27.md#reproduce-a-comparison-and-inspect-costs)
adds report verification and accounts for recorded time, memory and
reuse on invented data. [D78](benchmark_cost_audit_2026_12_27.md)
checks the archived costs of eight operations across three studies.
[D79](benchmark_report_2026_12_27.md) links the study review, coverage,
comparison, limitations and costs in one verifiable report. The
historical figures remain in a separate optional appendix.
The [benchmark plan](benchmarking_2026_12_27.md#proposed-route-to-a-scientific-benchmark)
leaves scientific panel review and controlled timing comparisons open.
The team intends to
[develop predictors of its own](benchmarking_2026_12_27.md#future-predictors-developed-by-the-team)
in future.

Status: **V0.1 direction/first coverage/order and increment-1 scientific contract
accepted under D33–D35; W0–W4 delivered under D36 and the exact Macrel bundle
accepted under D37**, updated 2026-10-29. The next
[HydrAMP commissioning proposal](archive/qualify_hydramp_increment_2.md)
is commissioned under D38. Exact bundle/use conditions and fresh host limits
precede model loading/inference; later increments and publication remain outside scope.
Navigation: [index](README.md) · [decisions](decisions.md).

## Infrastructure review — 2026-12-01

The investigator asks to prioritize reusable infrastructure for peptide design.
The review identifies a complete, portable design round as the proposed next
engineering milestone, followed by assessment composition, provider execution
and saved target evidence integration. It checks the available APIs and the
handoff that still depends on developer tools.
[Infrastructure review and proposed work order](infrastructure_review_2026_12_01.md).

The [installed design-round workflow](infrastructure_review_2026_12_01.md#installed-design-round-workflow)
now prepares and verifies versioned rounds through the public package. The
[saved assessment composition](infrastructure_review_2026_12_01.md#saved-assessment-composition)
combines selected runs on one ordered candidate pool. The
[verified round assessment path](infrastructure_review_2026_12_01.md#verified-round-assessment-and-recovery)
connects one requested assessment to a configured adapter and supports
recovery from a saved result. The
[saved redesign handoff](infrastructure_review_2026_12_01.md#verified-saved-redesign-handoff)
binds a held analogue receipt to an explicit action. Dispatch from a redesign
action remains separate from saved receiving. A
[saved docking pose](infrastructure_review_2026_12_01.md#saved-target-evidence-alongside-functional-results)
can now be bound to a selected occurrence through BindingMT and MolSysMT,
with the functional assessment retained as a source of the round.
[The two-round quickstart](../docs/content/user/quickstart.md#run-two-rounds-with-saved-evidence)
shows how a scoped follow-up and a revised policy lead to the next saved round.
[Saved follow-up verification](infrastructure_review_2026_12_01.md#verify-a-saved-follow-up-without-provider-setup)
supports review and composition with the verified files and the original digest.
[Saved redesign proposals](infrastructure_review_2026_12_01.md#redesign-proposals-in-the-next-round)
can now form the next round's candidate pool with their original ancestry.
The [design-cycle checkpoint](infrastructure_review_2026_12_01.md#reproducible-design-cycle-checkpoint)
isolates this source and verifies the complete handoff in two installed
environments with saved and controlled data.
The candidate also passed the [Ixtlilton full suite](infrastructure_review_2026_12_01.md#ixtlilton-full-suite-validation).
Its [cross-host replay](infrastructure_review_2026_12_01.md#cross-host-replay-on-nauta)
reproduced the saved workflow on nauta.
[Verified pose availability in selection](infrastructure_review_2026_12_01.md#verified-pose-availability-in-selection)
lets a later policy use a saved ligand pose alongside functional evidence.
[Batch receiving](infrastructure_review_2026_12_01.md#saved-pose-batches-in-selection)
applies the same declared-context check across candidates, retaining each
verified pose and its context outcome.
[Reuse between rounds](infrastructure_review_2026_12_01.md#saved-pose-evidence-across-rounds)
carries the original saved pose evidence into a new pool through explicit
occurrence links and an exact proposal match.
[Functional assessment reuse](infrastructure_review_2026_12_01.md#saved-functional-evidence-across-rounds)
brings a verified action's result into a later pool with the original method,
view, and partial outcomes preserved.
[Joint two-round review](infrastructure_review_2026_12_01.md#joint-functional-and-pose-review-across-two-rounds)
uses both reused results in the same selection and shows unresolved evidence
for each occurrence.
[Saved-round review](infrastructure_review_2026_12_01.md#inspect-a-saved-round-for-continuation)
exposes the policy, check outcomes, reuse links and original action requests
through the installed package.
[Consolidated design-cycle source](infrastructure_review_2026_12_01.md#consolidated-design-cycle-source-candidate)
pins the current implementation and the portable replay inputs for complete
validation and wheel receiving.
[Dispatch from a verified redesign action](infrastructure_review_2026_12_01.md#dispatch-one-verified-redesign-action)
uses an explicit adapter and preserves the existing receipt and replay route.
[Functional reuse in one batch](infrastructure_review_2026_12_01.md#reuse-functional-assessments-as-one-run)
carries several saved actions from one method into a shared selection run.
[The mixed design round](infrastructure_review_2026_12_01.md#close-a-round-with-reused-and-newly-assessed-proposals)
uses the same check for carried results and a redesigned child's assessment,
with exact saved replay of the selection, missing output and evidence links.
[Manual selection after review](infrastructure_review_2026_12_01.md#continue-a-design-round-from-a-manual-selection)
lets the investigator save and reopen explicit follow-up requests from the
same evidence without choosing a scoring policy.

## Current product priority — 2026-11-29

The investigator prioritizes a reusable PeptideMT workflow for designing
peptides with pharmacological potential. The PMI–MDM2 historical reanalysis
is deferred as a candidate benchmark. Its [prepared comparison and MBAR
evidence](mdm2_pmi_retrospective_question_2026_11_12.md) remain available for
a later study.

**Proposed first increment for review.** Start with a candidate pool that the
scientist supplies or receives from a generator. Use the existing input,
assessment and saved-result routes to answer a concrete question: which
candidates merit further evaluation under the stated requirements, and why?
The scientist chooses the action and policy, including required properties,
preferences and how the policy uses missing evidence. The report retains each
candidate's molecular identity or assessed view, assessments, tradeoffs, and
the grounds for selection, exclusion or a pending decision. Requirements with
missing or inapplicable evidence remain unresolved. A completed workflow can
return an empty shortlist and explain which requirements prevented selection.

The existing AMP/hemolysis workflow offers a first qualification case. The
same saved candidate pool already supports two reproducible rankings. In the
bounded H4 result, all nine Macrel AMP-positive candidates were also
hemolysis-positive under Macrel's native labels. A small controlled example
can compare the existing rankings with a user-chosen joint requirement, verify
an empty-shortlist case and a missing-assessment case, and reproduce the
decision report from saved inputs. The AMP and hemolysis outputs retain their
exploratory meaning. Review the precise selection contract before adding a
policy or API. [Existing saved workflow](../docs/content/user/hydramp_workflow.md) ·
[Assessment contract](assessment_execution_implementation_2026_11_14.md).

The [developer prototype](evaluation_and_selection.md#developer-prototype-for-explicit-selection-policies)
applies explicit user policies to saved assessments. The invented-data checks
cover two user-chosen decisions, an empty shortlist and exact replay.
The [saved HydrAMP and Macrel case](evaluation_and_selection.md#selection-policies-on-saved-h4-assessments--2026-11-30)
now verifies both decisions on real saved outputs, including the original
reason for unassessed proposals. The developer command also verifies
[reusable policies with explicit evidence bindings](evaluation_and_selection.md#reusing-a-policy-with-explicit-evidence-bindings--2026-11-30).
The [provisional Python entry point and saved report](evaluation_and_selection.md#python-selection-and-saved-reports--2026-11-30)
now replay the same decisions from an isolated installed build. The next
round can now be prepared from the saved decisions. The
[developer planning check](evaluation_and_selection.md#preparing-a-second-design-round--2026-11-30)
retains original candidate identity and evidence for explicitly requested
assessment and redesign actions.

The [guided-redesign comparison preflight](evaluation_and_selection.md#preflight-for-a-guided-redesign-comparison--2026-11-30)
identified one saved batch where guidance changes a parent sequence. The
[R3 archive audit and saved readback](evaluation_and_selection.md#r3-runtime-archive-audit-and-saved-readback--2026-11-30)
verify the source materials for worker reconstruction. The
[reconstructed isolated candidates](evaluation_and_selection.md#reconstructed-model-free-r3-worker-candidates--2026-11-30)
pass dependency and import checks. The
[matched host and archive checks](evaluation_and_selection.md#matched-host-and-archived-artifact-checks--2026-11-30)
verify the common PeptideMT source and the pinned artifact bytes. The
[saved parent–child comparison](evaluation_and_selection.md#saved-parent-child-comparison-and-h4-review-proposal--2026-11-30)
reproduces both Macrel score changes in R3 and documents the H4
bindings, sampling and descriptive report. The
[executed H4 pilot](evaluation_and_selection.md#executed-h4-redesign-comparison--2026-11-30)
completed four HydrAMP attempts per arm. Both arms returned zero children
and the paired Macrel comparison has zero observations. The
[saved attempt diagnostics](evaluation_and_selection.md#h4-attempt-diagnostics--2026-11-30)
account for all eight attempts, which produced three distinct decoded
strings before the native return criterion. The
[assessment coverage review](evaluation_and_selection.md#assessment-coverage-of-saved-h4-views--2026-11-30)
identifies two changed views that pass input checks and lack saved
assessments in the original pool. The
[completed two-view assessment](evaluation_and_selection.md#executed-assessment-of-saved-h4-views--2026-11-30)
finds higher Macrel AMP and hemolysis scores for both views relative to
their recorded parents, with six trace occurrences linked to two
observations. The [parent-relative selection replay](evaluation_and_selection.md#selection-on-saved-parent-relative-scores--2026-11-30)
uses these saved observations with explicit policies that address native
scores and the changes from each parent. The
[planning replay](evaluation_and_selection.md#planning-from-a-parent-relative-selection--2026-11-30)
uses the resulting reports to prepare only explicitly requested
actions, with occurrence ancestry and the supporting checks. The
[draft verifier](evaluation_and_selection.md#verifying-a-saved-design-draft--2026-11-30)
rebuilds saved preparations using their bound assessment, report and
request inputs.

The [experimental AMP and hemolysis reference review](amp_hemolysis_reference_review_2026_12_01.md)
examines a ten-specimen series and checks it against the thirteen retained
HydrAMP source pools. The [follow-up](amp_hemolysis_reference_review_2026_12_01.md#primary-assays-and-macrel-training-sources)
verifies a historical primary MIC and human hemolysis crosswalk and checks both
DBAASP leads against HemoPI-1 Main. Exposure to the exact Macrel AMP and
hemolysis fitting sets remains unresolved. The [private evidence readback](amp_hemolysis_reference_review_2026_12_01.md#paired-observations-through-the-evidence-reader)
verifies that the current reader preserves three MICs and one human hemolysis
observation on that specimen, with their original units and provenance.
The [local DBAASP intake proposal](amp_hemolysis_reference_review_2026_12_01.md#proposed-dbaasp-intake-for-local-captures)
checks retention of five native cards, including a card with an empty name
and assay rows with compound concentration expressions. The
[implemented maintainer command](amp_hemolysis_reference_review_2026_12_01.md#implemented-local-dbaasp-intake)
builds a verified snapshot from those captures and the four reviewed observations.
The [combined local snapshot](amp_hemolysis_reference_review_2026_12_01.md#combined-local-evidence-snapshot)
supports exact queries and source filters across DBAASP, CPPsite3, Wender and HydrAMP.

A later increment can use assessment results to guide additional proposals
and compare this search with generate-and-filter at a matched evaluation
budget. Target recognition and additional pharmacological properties can
enter through their reviewed assessments as the scientific cases require.
[Scientific trajectory](scientific_trajectory.md) ·
[Target-directed preparation](target_directed_demonstrator.md).

## Staged capability roadmap

The tracks below are incremental capabilities, not a commitment to one
demonstrator or a redesign-only entry point.
The [scientific north star and success trajectory](scientific_trajectory.md)
preserve the original target+function ambition across four meaningful scientific
milestones: real evaluation, learned generation, functional feedback and joint
target/function design. Those milestones are guidance for scientific value,
not a revision to D33–D36, a new release timetable or a requirement to implement
all at once. The [ATSP-7041/MDM2–MDMX case](case_study_cpp_anticancer_mdm2_mdmx.md)
is an evidence-grounded **later** case-guided reference, not a substitute for
the already commissioned target-free Macrel increment 1.
The [canonical twelve-case CPP development ladder](cpp_guided_projects.md)
is complemented by [four additional scientific cases](cpp_case_portfolio.md)
covering noncovalent protein cargo (Pep-1), GALA-assisted escape,
mitochondrial targeting and bacterial buforin II penetration.
These guide **future** capability decisions; they do not revise W0–W4.
The separate [future horizons review](future_horizons.md) records potential
chemical, mechanistic, multi-state, delivery, experimental and interactive
extensions plus design stress tests. They do **not** extend this preliminary
implementation plan or authorize work.

| Stage | Candidate deliverable | Evidence to retain |
| --- | --- | --- |
| 0. Design | Test accepted problem/plan/evidence, proposal/realization, function/resource, capability/composition and requirement/check/evidence/selection semantics with cases; compare strategies without choosing an API. | D09–D33; P04/P09 conceptually closed, V0.1 direction accepted, counterexamples, investigator decisions and preserved audit. |
| 1. Common evaluation | Family/model bindings, proposal-to-candidate relations, evaluated views, hard constraints, provenance, selection and applicability. Accept supplied/generated and potentially incomplete proposals where evaluators support them. | Reproducible evaluation fixtures, determined/unknown chemistry, attribution limits, unsupported-input behavior and score meaning. |
| 2. Baseline proposal adapters | At least one de novo route and one seed-based route conceptually using the same evaluation/selection layer. Implementation order remains open. | Exact engine/checkpoint/configuration; compared coverage and costs. |
| 3. External optimization | Evolutionary, Bayesian or other black-box search over proposals; preserve edit constraints, diversity and objective vectors. | Matched-budget comparison with generate-and-filter; failures and discarded candidates. |
| 4. Inference-time guidance | Rollout/tree/resampling or compatible gradient methods with family evaluators and target recognition. | Actual sampling intervention, predictor calls, validity, diversity, target-score retention and independent evaluation. |
| 5. Learned conditioning | Reuse an existing conditional model or adapt one only if its benefit justifies new data/training. | Training labels/negatives, data splits, calibration, distribution shift and comparison to unmodified generators. |
| 6. Experimental feedback | Ingest assays and support active selection/retraining when experiments are available. | Assay conditions, replicates, censored results, measured negatives and independent validation. |

The [graded CPP project pool](cpp_guided_projects.md) provides more
representative case-driven references than the advanced stapled MDM2/MDMX
example alone. It suggests **linear polyarginine/penetratin → carrier/cargo
and endosomal escape/oligonucleotide delivery → p28 intracellular p53 anticancer design → conditional
tumor penetration/protease-activated CPPs → cyclic/stapled chemistry** as alternative scientific
qualification probes. This is not an approved dependency sequence: actual
availability, supported chemistry and investigator-selected research questions
determine which case is commissioned. W0–W4 stays unchanged.

## Evaluation before claims

A computational run can complete at any stage without experimental data.
Report actual completion, feasibility, model coverage, score distributions,
diversity, novelty relative to training and reference sequences, target/family
tradeoffs, evaluation count and compute budget. These establish computational
outcomes only.

A target-aware generator plus a family filter is the initial comparison baseline,
not an adopted first implementation. Compare family-first proposals plus
target optimization, target-first proposals plus family optimization, and guided
proposals when supported. Disclose budget mismatches and do not present the
search-reward predictor as independent validation. Independent evidence may be
unavailable; report that limitation rather than make a second predictor compulsory.

Use held-out predictors with different data where possible, temporal/clustered
splits and matched-length/composition controls. Experiments are a subsequent
evidence layer, not a definition of computational completion.

## Engineering transition

Follow the [agreed working methodology](design_methodology.md): mature scientific
requirements and acceptance criteria before authorizing a capability, without
prescribing all implementation details. P07's semantic responsibilities are
accepted under D15–D16; concrete identity/representation choices remain open.
P08's conceptual separation and qualified guidance are accepted under D17–D20;
concrete catalogs, evidence encodings, interfaces and reward policies remain open.
The [five-strategy comparison](generative_strategies.md) is pending analysis under
P05, not a definitive generator or mandatory implementation sequence. This
roadmap does not itself authorize the broader tracks; D36 authorizes only the
bounded W0–W4 increment-1 assignment under its actual admission/qualification gates.

P09's conceptual organization and seven principles are accepted under D25–D26;
operation-specific contracts/interfaces remain future work. The bounded V0.2
review introduces no new implementation stage or MVP requirement. P04 is now
[closed conceptually](open_questions.md#p04-proposed-discussion-sequence),
with its reasoning preserved in [evaluation_and_selection.md](evaluation_and_selection.md),
with evaluation meaning and requirement/check/evidence separation accepted before
selecting multiobjective or diversity policies. The library distinction P10 stays pending.

P04 alternative 2 and its seven principles are accepted under D27–D28, with no
mandatory classes/states or global project-interpretation engine. D29 now accepts
the X/Y requirement/check/evidence separation with seven qualifications. The
[multiobjective comparison](multiobjective_optimization.md) advances the current
discussion using invented data and independent search/selection choices. No
selectivity threshold, optimizer, policy or implementation deliverable is adopted.

D30 accepts preserving original objectives/evaluations and separating search,
results/tradeoffs and selection for a purpose, with optional contextual Pareto
fronts. The operational extension examines four candidates and three actions,
including proposed scientific obligations for future components. Restriction
handling during exploration, uncertainty, diversity and budgeted policies remain
open for concrete policies. D31 now accepts the scoped-restriction reasoning,
authorized provisional exploration, uncheckable requirements and contextual fronts.
The [bounded P04 synthesis](uncertainty_diversity_budget.md) integrates uncertainty,
diversity and budget; **C1–C5 and conceptual P04 closure are accepted under D32**.
Concrete capability policies/contracts remain to be specified. This adds no
implementation stage, fixed contract or new MVP requirement.

## Accepted V0.1 direction and next target milestone

D33 adopts **B with A as the first internal increment**. The
[scope proposal](v0_1_scope.md) makes the bounded sequence concrete:

| Milestone | Status and intended outcome |
| --- | --- |
| Increment 1 | W0–W4 delivered under D36; exact Macrel bundle accepted under D37 within D35/M1–M8. See the acceptance receipt and original source/model/environment evidence. |
| Increment 2 | Accepted minimum useful V0.1: a concrete real generation/redesign route plus functional assessment and selection. Mock-only demonstrations and increment 1 alone are insufficient. |
| Increment 3 | Priority genuine functional feedback affecting later proposals/actions; exact inclusion in V0.1 depends on actual generator viability. Postfiltering is not feedback. |
| Target-directed milestone after the functional core | Explicit priority: qualify one permitted target-conditioned route and qualified functional assessment, preserving target context and distinct conditioning/compatibility/recognition meanings. It can proceed alongside increment 3; it is not deferred behind all feedback or broad-family expansion. |
| Structural C and broader strategies | Deferred selectable capabilities, not rejected; no universal structural backend or future-horizon prerequisite. |

D34 accepts AMP compatibility plus adverse hemolysis as the first coverage and
Macrel followed by HydrAMP as the qualification order. D37 accepts the specific
executed Macrel bundle; no HydrAMP checkpoint/deployment is adopted. The [increment-1 specification](v0_1_increment_1.md)
now records D35's scientific approval, both selectors and M1–M8. The conservative
leading-M policy is settled; empirical coverage and actual execution remain bounded
qualification questions. H0–H4 stays proposed, without authorized execution.
The [W0–W4 work order](increment_1_work_order.md) is authorized under D36 and
started at central admission, not another scientific-design round.
The target milestone must resolve an actual route, assets/terms and supported
domain; PepMLM is not an unrestricted mandatory dependency. Initial chemistry,
policies/budgets, environments, concrete interfaces and acceptance fixtures still
require review. P10 and future horizons add no V0.1 obligation. The earlier broad
tracks are possible growth, not requirements to implement both proposal types or
all optimizers for V0.1.

Before Python implementation, agree formal admission to MolSysSuite and use
its official registered-component starter. Pin model/license/weight provenance
and select in-process, subprocess or service adapters from real environment
requirements. Plan Recorda/Praxis integration without requiring Nextia or an
agent runtime to exist.
