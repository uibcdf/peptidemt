# Evaluation, feasibility, selection and scientific claims

Status: **P04 alternative 2 and seven principles accepted (D27–D28); X/Y
requirement/check/evidence alternative 2 accepted (D29); optimization policies pending**,
2026-10-26. No selector,
feasibility taxonomy, API or implementation is approved. **P04 is closed
conceptually under D32**, including C1–C5; concrete capability policies/contracts
remain unselected. P09
stays conceptually closed and P10 stays pending without an MVP obligation.

D30 subsequently accepts distinct exploration, preserved results/tradeoffs and
purpose-specific selection over the same problem, with original objectives and
evaluations retained. It selects no algorithm or mandatory Pareto archive. The
[operational case](multiobjective_optimization.md#11-operational-stress-test-four-candidates-three-purposes)
compares three actions; concrete restriction, uncertainty, diversity and budget
policies remain capability-specific.

D31 now accepts the scoped-restriction treatment with seven qualifications,
including honest internal-versus-final guarantee scope and legitimate empty,
failed or unresolved outcomes. The [bounded P04 synthesis](uncertainty_diversity_budget.md)
records C1–C5 and conceptual closure accepted under D32. The current
[V0.1 comparison](v0_1_alternatives.md) turns those principles into proposed minimum
contracts and acceptance cases without selecting models, interfaces or a demonstrator.

Navigation: [index](README.md) · [decisions](decisions.md) · [P04 agenda](open_questions.md#p04-proposed-discussion-sequence)
· [families](functional_families.md#selection-contradictions-and-assessment)
· [multiobjective discussion](multiobjective_optimization.md)
· [capabilities](capabilities_and_composition.md) · [ecosystem audit](integration_audit.md).

## 1. Alternatives and accepted conceptual separation

PeptideMT needs to support scientifically justified choices, not just emit ranked
sequences. It need not become a general decision system. Three alternatives are
plausible before choosing a concrete representation:

| Alternative | Strengths | Limits / cost |
| --- | --- | --- |
| Evaluation outputs with selection-specific checks; scientific conclusions remain external annotations | Small initial surface; useful for a bounded filtering/ranking tool. | Feasibility assumptions and the basis for conclusions can become scattered across policies and notebooks. Comparing the same evidence under different purposes is harder. |
| Four explicit semantic responsibilities, connected by evidence and context | Separates what was evaluated, constraint knowledge, the purpose/policy of a choice and the supported conclusion. Allows different policies without rewriting original results. | Needs careful attribution and purpose-specific interpretation, but does not require four objects or automatic claim verification. |
| General decision-theoretic engine with beliefs, utilities, actions and experiment planning | Can formalize sophisticated information/cost tradeoffs when those models exist. | Requires assumptions and infrastructure not justified by the current cases; risks duplicating MOLI methodology/project orchestration. Optional specialist optimizers can come later. |

**Accepted conceptual choice (D27):** the second alternative. Preserve the meanings below
without requiring separate classes, services or a fixed order of execution.
A scalar score may remain useful for a particular policy; it must not replace
the available evaluations or become a candidate's mandatory global quality label.

| Responsibility | Question answered | Important qualification |
| --- | --- | --- |
| Evaluation | What property was measured/estimated, on which subject/view, by which method and under what conditions? | Preserve raw output, meaning/units, applicable context, provenance, available uncertainty and failures. A prediction is not a measurement of activity. |
| Feasibility assessment | What evidence supports satisfaction or violation of the applicable restrictions, and what remains unresolved? | Relative to a specified requirement set, subject and context, not an intrinsic universal candidate status. Computed pass/fail can be about a surrogate rather than the scientific requirement itself. |
| Selection decision | Which candidates are chosen, for what next purpose, using which policy, evidence and budget? | Eligibility for an action is different from scientific feasibility; eligible candidates may remain unselected for cost or redundancy. Selection itself adds no activity evidence. |
| Scientific claim | Which specific conclusion is supported, by what evidence and with which limits? | Can be a bounded computational conclusion. No automatic certification, universal evidence ladder or requirement for experiments before computational completion. |

These responsibilities are not four new pillars added to D09. The **problem**
states desired properties and restrictions; the **plan** binds estimators,
operational criteria and purpose-specific policies; **execution evidence** records
actual inputs/results and the assessments/decisions based on them. Scoped claims
reference that evidence and its assumptions. Researchers may annotate them;
PeptideMT must not infer all scientific conclusions or adjudicate them generally.
D28 explicitly limits its conclusions to the native computational evidence and
selection rationale. Global research interpretation and project-level claim/
decision management remain with investigators and, eventually, appropriate MOLI
components, especially Nextia. This does not prevent interpretable local results.

A candidate can have strong evidence for one property, weak evidence for another
and no evaluation of a third. Its feasibility assessment can change when the
requirements, context or evidence change, while original evaluations remain intact.
Keep the evidence snapshot/references used for a past decision; later results
can motivate a new decision without retroactively justifying the old one.
Changing a scientific requirement revises the problem; changing a reward or
operational selection rule revises the computational plan. Neither should silently
redefine the other or change the scientific meaning of a functional family.

## 2. Strict requirements, operational criteria and unresolved knowledge

**Strictness and checkability are independent.** A scientific requirement can
be strict and meaningful even when no available evaluator establishes it. For
example, a declared maximum sequence length may admit an exact check on a known
sequence, whereas selectivity over a biological panel may remain incompletely
assessed. Do not weaken the latter into a score threshold just because a model
is available, or silently remove it because no suitable model exists.

State what the restriction applies to: an admissible final design, a particular
evaluation subject, an allowed edit or an action under consideration. This does
not prescribe mandatory stages. A known violation can forbid accepting a design
as satisfying the problem while still allowing a plan to use it for repair or as
a comparison/control, if that use is permitted. It does not waive the restriction
or make the original candidate feasible; redesign produces its own attributed
proposal/realization. Some restrictions may forbid the proposed use itself.

The following are meanings, not a proposed enum or global state machine:

| Situation | What follows scientifically? | Possible effect on eligibility, depending on purpose/policy |
| --- | --- | --- |
| Established violation of an applicable strict scientific restriction | The candidate does not satisfy that restriction under the established scope. The basis must support this claim, rather than merely be an adverse predictor score. | Ineligible for a decision requiring satisfaction of that restriction. A permitted repair/control use can have a different eligibility criterion. |
| Failure of a model-specific operational cutoff | The output fails that stated computational criterion. It does not by itself establish biological inactivity or violation of the underlying scientific requirement. | A policy may exclude it from one screening route, retain it for another purpose or send it for further assessment. Record the rule and its meaning. |
| Missing required evaluation or an evaluation failure | The relevant requirement is unresolved; a failed computation is not evidence of a negative biological result. | Cannot count the missing check as passed. May be a priority for evaluation; an action requiring that evidence can remain unavailable. Exploratory selection needs its own stated basis. |
| Apparently contradictory evaluations | First establish comparable property definitions, chemistry/views, conditions and methods. If genuinely discordant, preserve both results and the unresolved interpretation. | Can motivate discriminating evaluation, conditional selection or a policy-specific exclusion. No automatic average, majority verdict or universal penalty. |
| Mechanically valid but empirically out-of-domain evaluation | The result is an extrapolative signal with limited support, not automatically a calibrated probability, absence of an evaluation or measured failure. | D18 permits justified exploratory guidance. A decision requiring stronger applicability evidence cannot treat extrapolation as if that evidence existed. |

Input incompatibility is different from empirical extrapolation: a method that
cannot accept the required molecular information does not gain that capability
through an exploratory-use label. An explicit projection/realization may permit
another evaluation, with its attribution limits under P07/P09.

Disagreement may arise from different contexts or chemical realizations rather
than conflicting estimates of the same property. Correlated models do not count
as independent confirmations merely because they have different names. Nor is
disagreement alone a calibrated uncertainty estimate. These distinctions qualify
use without requiring that every resource provide probabilities or error bars.

**Accepted conceptual implication (D27):** feasibility retains restriction-by-restriction
knowledge where relevant, without requiring one global verdict. Eligibility
should be explained for the proposed action. A later policy may define an
aggregate or evidence gate, but must identify its scope and assumptions.

## 3. A, B and a third candidate with conflicting predictions

These are illustrative profiles, not generated molecules or empirical results.
Assume A's more favorable target prediction and B's less favorable one are
meaningfully comparable within a declared method/context. Without that assumption,
even their target ranking would need qualification.

| Candidate | Available information | What is not supplied by the example |
| --- | --- | --- |
| A | More favorable predicted target recognition; no relevant antitarget assessment. | Selectivity, actual binding and overall quality are not established. A missing assessment is not an observed selectivity violation. |
| B | Less favorable target prediction; more complete computational assessment. | Completeness says neither that the additional results are favorable nor that the methods are more reliable or independent. B is not automatically selective or preferable. |
| C | Two predictors give conflicting assessments of an intended property. | Confirm comparable subjects/endpoints first. The profile alone gives no trustworthy consensus, exact uncertainty or value of resolving the disagreement. |

### Different purposes can support different choices

Every cell below is a conditional rationale, not a default recommendation to
choose that candidate. Budget, applicability, action requirements and actual
results can change the choice.

| Selection purpose | Possible role of A | Possible role of B | Possible role of C |
| --- | --- | --- | --- |
| Continue optimization | Promising target signal can justify exploration while selectivity remains unresolved. | Additional results can help monitor tradeoffs or constraints, if informative. | Can preserve an alternative hypothesis/region or test whether disagreement persists during redesign. |
| More expensive molecular evaluation | A relevant antitarget evaluation may address a decision-changing gap. | Further work is useful only if it could affect the decision; completeness alone does not justify more computation. | A discriminating method may clarify the conflict; expense alone does not confer accuracy or independence. |
| Reduce important uncertainty | Investigate the missing assessment if that knowledge matters to the next decision. | Refine a consequential uncertainty that remains despite broader coverage. | Resolve genuinely comparable disagreement if the possible outcomes would affect action. |
| Explore another region | Requires actual novelty/diversity information, absent from this profile. | Same: evidence completeness does not imply redundancy or novelty. | Disagreement alone does not prove a distinct molecular or functional region. |
| Include in an experimental library/panel | Could test a promising but incomplete hypothesis under explicit panel criteria. | Could supply a comparison with broader computational evidence, depending on its content. | Could test a discriminating hypothesis. Library-level design remains pending P10; selecting individuals does not implement it. |
| Propose synthesis and later assessment | Possible for a declared exploratory purpose if its prerequisites permit the missing evidence. No selectivity claim follows. | Possible if actual results and relevant requirements support that purpose, not merely because the profile is more complete. | Possible as a deliberate test of disagreement, with unresolved interpretation visible. |

A lower-reward candidate can therefore be valuable for information or coverage.
But missing information and disagreement do **not** automatically imply high
information value. An evaluation's usefulness depends on what it could change,
its cost, possible outcomes and relevance. Quantitative expected-value policies
need additional probabilistic/utility assumptions; no such model is selected.
Qualitative, documented prioritization can be useful before those models exist.

### Examples of supportable claims

- **A:** 'Under model M and the specified view/context, A scored more favorably
  for target recognition than B; the relevant antitarget property is unassessed.'
  This does not assert affinity, selectivity or biological function.
- **B:** 'B has evaluations covering additional specified endpoints.' If those
  results favor the requested behavior, a further statement can name that
  computational support and scope. The supplied example alone does not establish it.
- **C:** 'The two named evaluators disagree for this aligned endpoint/view/context.'
  Preserve both outputs and limitations. Selection to investigate the discrepancy
  does not resolve it or prove either biological interpretation.

These are scientific statements about bounded computational evidence; they are
not universal confidence levels. Selecting A, B or C for synthesis, optimization
or information gathering adds a decision rationale, not independent evidence of
activity. Experimental observations, if later obtained, form new attributed evidence.

## 4. Coherence with the accepted architecture and ecosystem

| Accepted basis | Consequence for this proposal |
| --- | --- |
| D09–D13 | Keep scientific intent separate from estimator criteria and selection policy. Family meaning is not a cutoff; different optimizers can address the same problem. |
| D15–D16 | Attribute each evaluation to its actual proposal/realization/view and assumptions. No automatic transfer across chemical completions; retain convergent paths. |
| D17–D20 | Preserve qualified functional mappings, indirect/exploratory signals and search-versus-assessment roles. A resource may serve several roles without becoming independent validation. |
| D21–D26 | Strategies require actual compatible operations; plans choose explicit policies/compositions; execution records what happened. A purpose does not create a missing evaluator, and unknown support remains unknown. |
| D27–D28 | Alternative 2 and all seven principles are accepted; local computational conclusions remain interpretable without a general scientific/project-claim engine. Concrete constraint and selection policies are still open. |
| D29 | Requirements, operational checks and many-to-many evidence links are distinct; links alone do not establish sufficiency. Preserve original evaluations and qualified comparisons, with action-relative eligibility and no default treatment of missing Y as selectivity. |
| D30 | Preserve original objectives/evaluations while permitting different exploration and selection policies. Explored sets, comparable derived fronts and action-specific choices have distinct meanings; no mandatory Pareto archive or absolute candidate Pareto status. |
| D31 | Restriction scope is problem/procedure/action-relative; required conditions cannot be compensated by reward. Authorized relaxation cannot change science silently; actual operations/evaluators bound guarantees. Final checks do not prove every internal state's compliance; empty/failed/unresolved outcomes and contextual fronts retain their actual meaning/provenance. |
| D32 | C1–C5 and conceptual P04 closure are accepted; concrete uncertainty, diversity, budget and selection policies belong to the selected capabilities, not a universal decision engine. |

The [preserved audit](integration_audit.md) remains the source-level basis for
owner boundaries; this discussion does not claim new ecosystem implementations:

- **PeptideMT:** peptide-specific objective/constraint interpretation, evaluation
  associations, feasibility/eligibility rationale and selection results; bounded
  conclusions referencing native evidence. No general scientific-claim adjudicator.
- **MolSysMT and specialist MolSysSuite tools:** supported molecular subjects,
  transformations and qualified domain computations. PyUnitWizard owns shared
  physical quantities/units; it cannot make unrelated model scores comparable.
- **Praxis:** reusable methods/protocols and cross-tool execution within its
  audited experimental maturity; PeptideMT retains native search/selection meaning. No duplicate
  workflow planner is proposed.
- **Recorda:** observable operation recording, with native result identity and
  application-owned sessions; recording is not endorsement or scientific validity.
  See the inspected [activation tests](https://github.com/uibcdf/recorda/blob/ff52fa5d8628d796f413b833c8abe73907990cf9/tests/test_activation.py).
- **Nextia / Sabueso / MOLI agent:** future project-level decisions/evidence,
  qualified source assertions and optional reasoning. PeptideMT may retain its
  own scoped selection rationale without implementing a project-wide decision
  engine or requiring those proposed platform capabilities to exist.

SMonitor, ArgDigest and DepDigest can support diagnostics, arguments and optional
availability. Their checks do not determine scientific feasibility or justify a
claim. Scope/independence judgments are not disguised as generic argument validation.

## 5. Seven accepted principles before multiobjective policies

**All seven principles below are conceptually accepted under D27**, qualified by
D28's MOLI boundary. They do not adopt a selector, field inventory or class model.

1. Distinguish evaluation, feasibility knowledge, purpose-specific selection and
   scientific claims as meanings, without four mandatory classes, stages or one
   global candidate grade.
2. Preserve actual evaluation subjects/views, methods, context, output meaning,
   provenance and available uncertainty. Derived scores and assessments reference
   original results; a new policy or later evidence does not rewrite them.
3. Interpret feasibility relative to the restriction set and its scope, retaining
   supported satisfaction/violation and unresolved knowledge. Scientific strictness
   does not guarantee an exact evaluator or permit replacing a requirement by a proxy.
4. Make selection purpose, policy, action prerequisites, evidence used and relevant
   cost/diversity reasons explicit. Eligibility, selection and scientific success
   are different; a nonselected candidate is not thereby infeasible or inactive.
5. Preserve strict violations, cutoff failures, missing/failed assessments,
   conflicting results and doubtful applicability as distinct situations. No
   universal penalty, missing-as-zero rule, average or rejection policy is adopted.
6. Scope claims to what evidence supports, with unresolved properties visible.
   Improving reward or choosing a candidate does not add independent functional
   evidence. Computational completion and exploratory selection need not await assays.
7. Allow different search/selection methods for the same scientific problem.
   Retain objective meanings and transformations, policy versions, actual budgets
   and selection reasons so their outcomes can be compared without one universal
   optimization strategy.

For **policy-only comparisons**, hold the candidate pool and evidence snapshot
fixed where possible to isolate policy effects. For **end-to-end search comparisons**,
different candidates/evaluators may occur: preserve problem scope, explicit budgets,
coverage, reused versus new evaluations and actual costs. Do not call those two
comparison designs equivalent or count cached evidence as newly obtained evidence.
Use independent assessment where available without claiming independence merely
because a model is called through another route.

## 6. Next discussion and what remains deferred

**Resolved conceptually:** the four semantic responsibilities and purpose-relative
eligibility/feasibility distinction. The X/Y case below now tests a specific
scientific requirement, its operational checks and evidence for different actions.
Its requirement/check/evidence organization is now accepted under D29; no universal
threshold or minimum evidence bar follows from that approval.

The [multiobjective analysis](multiobjective_optimization.md) now compares scalar,
Pareto and hierarchical/constrained policies, uncertainty, diversity and budgets
on an invented X/Y/CPP/hemolysis example. D30 accepts search/results/selection
separation; its concrete policies and proposed contract obligations remain pending.
P10 stays pending; no library
engine or general decision/planning system is needed for the present analysis.

Investigators should settle scientific meaning, constraint scope, allowed proxy
use, evidence prerequisites and the purpose of policies. Later Codex may choose
internal data structures, batching, dispatch, caches and reporting within approved
contracts. Changing a molecular projection, a restriction, missing-data behavior
or the scientific interpretation is not merely an internal implementation choice.
Concrete APIs, identifiers, persistence and acceptance tests remain to be specified
for capabilities authorized later. No code or development issues are introduced.

## 7. Selectivity case: bind X while avoiding homolog Y

Status: **hypothetical scientific case; alternative 2 accepted conceptually (D29)**.
X and Y are placeholders, not selected targets; no candidate, evaluation or assay
is produced. D27–D29 apply; numerical policies and concrete representations remain open.

### Scientific requirement independent of evaluators

The intent is a peptide with the required recognition of protein X and sufficiently
limited recognition of homolog Y **under the intended context**. Identify which
X/Y constructs, molecular states/sites and peptide chemical species the claim
concerns. Y is the declared antitarget; avoiding Y does not establish selectivity
against every other protein. Homology motivates the comparison, not its outcome.

Recognition of X and avoidance of Y are distinct requirements. A relative advantage
over Y can coexist with recognition of X too weak for the intended use; similarly,
strong X binding does not establish acceptable Y binding. Whether the scientific
requirement is relative discrimination, an absolute bound on Y recognition, or both
must be clarified for the problem, without adopting a universal threshold here.
Binding selectivity is also distinct from functional/cellular selectivity or a
claim about downstream mechanism.

The problem may initially express a qualitative requirement; an implementable
decision later needs sufficiently clear meaning and action prerequisites. A
scientifically chosen numerical requirement can belong to the problem. Model
cutoffs, score transformations and evidence gates belong to its computational
plan and cannot silently redefine that requirement. If no adequate Y evaluator
exists, preserve the requirement as unresolved rather than replacing or deleting it.

### Exact checks and biological estimates

| Check or assessment | What may be established exactly? | What remains conditional or estimated? |
| --- | --- | --- |
| Known sequence length or a declared chemical feature | A supported deterministic check can establish the stated predicate on the supplied information. | Unknown chemistry cannot be checked as known; no universal initial chemistry support is assumed. |
| Correct X/Y input identity, chosen chain and evaluated view | Consistency with the specified references and mappings, where the information is available. | Correct bookkeeping does not prove the target's physiological state or a bound pose. |
| A predictor output passes a cutoff, or an arithmetic comparison is computed | The mathematical condition on those reported numbers can be checked. | Biological truth and scientific applicability of those numbers are not thereby exact. |
| Binding/avoidance in the intended context | Qualified measurements or predictions can support a scoped assessment. | Method limitations, uncertainty, construct/state differences and unassessed contexts remain; strictness does not create an exact oracle. |

Thus a hard *operational* cutoff can be checked exactly while the scientific
requirement it approximates remains incompletely supported. Conversely, a hard
scientific requirement remains meaningful even if no reliable check is available.

### Affinity, structural confidence and indirect indicators

If comparable equilibrium dissociation constants are available for the **same
peptide species** against X and Y, an optional descriptive quantity is
**S = Kd(Y) / Kd(X)**; larger values describe relative preference for X under
those assumptions. This uses the equilibrium binding meaning of Kd, as distinguished
from association constants in the [IUPAC terminology](https://goldbook.iupac.org/terms/view/14131).
It is an illustration, not a selected objective or universal selectivity rule.

Both quantities need compatible definitions, units, binding models and relevant
conditions. Retain estimates, uncertainty/bounds and measurement versus prediction
provenance. An undetected Y signal is not automatically zero binding or an infinite
Kd; a censored/bounded result must remain such. Predicted ratios remain predictions,
and the ratio alone does not establish sufficient X recognition.

Complex confidence, predicted geometry, contacts and docking scores can inform
plausibility or guide exploration. Favorable X scores and unfavorable Y scores
do not automatically provide an affinity ratio. Poor confidence for a Y complex
can reflect prediction failure rather than absence of binding. Using the same
engine for both proteins does not establish cross-target calibration. Arbitrary
normalization or subtraction cannot supply a missing scientific correspondence.

Even an output named 'affinity' needs its actual definition and domain. At the
inspected [Boltz-2 interface](https://github.com/jwohlwend/boltz/blob/b1ebfc46ecf57f5414e0d1a6f9027bbb122c53bc/docs/prediction.md),
the affinity head is for small-molecule ligands with protein targets and its value
output is IC50-derived; it is not an established peptide-chain Kd estimator.
This is a bounded capability observation, not selection of an evaluator.
PyUnitWizard can preserve/convert compatible units, not calibrate unrelated scores.

### Missing, conflicting and noncomparable evidence

- **Y not evaluated:** X evidence remains usable within scope; selectivity against
  Y is unresolved. Do not insert a zero penalty, an assumed weak Y affinity or a
  satisfied selectivity check. A strategy requiring a usable Y evaluator cannot
  execute that comparison merely by declaring exploratory intent.
- **Evaluation failed:** preserve the failure and its cause separately from an
  unattempted assessment. Neither is a negative binding observation.
- **Predictors disagree:** align molecular species/views, endpoints, states and
  context before treating outputs as contradictory. Preserve genuine disagreement;
  no mandatory averaging, voting, favorable-result selection or confidence winner.
- **X and Y results are not directly comparable:** retain both assessments and
  their limitations. Seek an applicable common evaluation or justify an indirect
  comparison; until then no quantitative selectivity claim follows. Matching
  numeric ranges is not calibration.
- **Applicability is weak:** D18 permits justified exploration using compatible
  inputs, with the estimated property and extrapolation visible. That use does not
  turn weak support into validated selectivity or fix missing molecular information.

A new expensive method is not automatically more accurate or independent. As a
general measurement precedent, [NIST](https://www.nist.gov/programs-projects/orthogonal-measurements)
distinguishes measuring the same property/sample by different physical principles
from broader complementary support for a decision. This does not prescribe a
peptide-specific assay or prove independence of any pair of predictors.

### Eligibility for three actions

These are conditional policy alternatives, not adopted evidence thresholds:

| Action | Potential eligibility and useful evidence | What selection must not imply |
| --- | --- | --- |
| Continue computational optimization | An informative X signal may justify exploration while Y remains unresolved, if permitted by the declared search policy. If the chosen optimizer requires both X/Y evaluations, that operation must actually be available; another strategy is an explicit plan choice. | Scientific selectivity has not become satisfied because the search proceeds; unknown Y cannot be relabeled as avoidance. |
| Request another evaluation | Choose a missing Y assessment, a comparable X/Y pair or a discriminating assessment of disagreement according to what could change the decision, available methods and cost. | Missing data/disagreement alone do not guarantee high information value; another model invocation is not necessarily independent evidence. |
| Select for synthesis and later assessment | An exploratory comparison panel can admit incomplete computational evidence with a stated purpose. A shortlist whose declared prerequisite is supported X/Y discrimination needs that evidence under its actual rule. Chemical/action-specific prerequisites remain explicit. | Synthesis selection is neither experimental validation nor a selective-binder certification. No universal pre-synthesis evidence minimum is adopted. |

The same candidate may be eligible for one action and not another. Preserve the
scientific requirement and its unresolved status across policies; changing the
purpose affects the selection basis, not the meaning of selectivity. Known
scientific violations, adverse operational checks and absent evidence retain
their distinct meanings under D27.

### Three alternatives for requirements, checks and compliance evidence

| Alternative | Advantages | Limits |
| --- | --- | --- |
| Requirement-centered summaries containing their checks, evidence references and local assessment | Compact for a few requirements, especially exact checks; can preserve scientific meaning without new public entity types. | Shared evaluations/comparisons may be duplicated across requirements; method changes can obscure what was checked unless carefully referenced. |
| Distinct scientific requirements, operational checks and evidence/assessment links | A requirement can exist without an evaluator; several checks may inform it and one evaluation may inform several requirements. Exact checks, proxies and unresolved applicability remain explicit. | Needs disciplined links and attribution, but not three classes, fixed schemas or a general inference engine. |
| General formal constraint/evidence calculus with automatic aggregation | Could help a future specialized optimizer reason about complex predicates and uncertainty. | Premature logic/solver and confidence assumptions; the present case does not justify a universal constraint or decision engine. |

**Accepted conceptual choice (D29): the second alternative.** Distinguish (a) scientific
requirement, (b) the actual predicate/procedure used to check something and (c)
which evaluations, assumptions and applicability justify an assessment. A model
cutoff checks its own operational criterion; its relationship to the scientific
requirement must remain qualified. The first alternative can still be an internal
representation if it preserves these meanings. No API or compulsory field set
is selected, and absence of a check does not delete the requirement.

The approval includes all seven investigator qualifications: requirements remain
independent of methods; checks retain their specific operational meaning; original
evaluations retain subjects, representations, conditions, models, uncertainty and
provenance; many-to-many evidence links do not imply sufficiency; favorable,
adverse, contradictory, insufficient and absent evidence remain distinguishable
without a universal status scheme; eligibility depends on the action's requirements
and selection policy, with missing Y never demonstrated selectivity; comparisons
respect meaning, units, conditions and applicability. A structural score cannot be
arbitrarily recast as an affinity or selectivity ratio. No universal thresholds,
rejection rules, Python classes or formal constraint engine are adopted.

### Traceability, comparison and next discussion

Keep original X/Y evaluations with their exact subjects/views, targets/contexts,
method/checkpoint and available uncertainty. Record derived comparisons,
transformations, criterion/policy versions, evidence references and action-specific
selection grounds. Re-evaluation or a new policy creates new attributed results;
it cannot rewrite the earlier evaluations or justify past selections retroactively.

For a fixed pool/evidence snapshot, one policy may seek well-supported X/Y
comparisons and another may prioritize an unresolved promising candidate for
information. They can make different selections without changing the scientific
problem. A policy requiring only an X score can report an X-based exploratory
choice, not claim that Y avoidance was established. B's broader evidence from
section 3 still needs its actual content; completeness is not favorable evidence.
End-to-end optimizers can additionally generate different candidates; compare
their problem scope, budgets, coverage and actual evaluations explicitly.

**Current next discussion:** compare optimization and selection policies in
[multiobjective_optimization.md](multiobjective_optimization.md). Its operational
extension examines restriction scope and prerequisites for three actions; D31
now accepts that conceptual reasoning, without the concrete policies. D30 accepts
alternative optimizers on the same problem without rewriting evidence. The
[integrated uncertainty/diversity/budget analysis](uncertainty_diversity_budget.md)
records conceptual P04 closure approved under D32. Concrete
contracts and algorithm choices can be qualified with the capabilities selected
for V0.1 after that decision, rather than extending general conceptual analysis.
Numerical requirements and operational rules need a stated scientific use.
P04 is conceptually closed; no universal fitness, selector, formal constraint
solver, code or issue is introduced. The [V0.1 alternatives](v0_1_alternatives.md)
are the current bounded scope decision, not another general architecture review.

## First candidate-selection increment for review — 2026-11-29

**User-selected policy.** Use a fixed candidate pool and saved assessments to
support an action chosen by the caller. The caller selects or supplies the
policy for that action, including which criteria are requirements or preferences,
how checks combine, and how unresolved evidence affects the decision. The
caller binds each check to the relevant assessment run, output and candidate
view. The common assessment reader supplies per-occurrence evidence and
receiving diagnostics. The decision records the chosen action and policy,
along with the referenced snapshot, each check, its native value and its
reason. An AMP score or hemolysis score keeps its model-specific meaning.
[Product priority](roadmap.md#current-product-priority--2026-11-29) ·
[Common assessment API](../docs/content/user/common_assessments.md).

The example below illustrates a caller who requires both checks for one
shortlist. The same evidence supports a different policy that chooses what
to evaluate next. An unresolved check keeps that status in either decision.
Contract review concerns how to declare, apply and replay an explicit
user policy. The policy representation, ranking, diversity and search
feedback remain open for their own use cases.

### Invented AMP and hemolysis control

Six artificial occurrences test an invented AMP minimum of `0.75` and a
hemolysis maximum of `0.25`, both inclusive. These values belong to the
technical example. The existing D35 selectors retain their documented rules.

| Occurrence | AMP score | Hemolysis score | Outcome under both checks |
| --- | ---: | ---: | --- |
| `input-0` | 0.95 | 0.80 | Excluded by hemolysis check |
| `input-1` | 0.40 | 0.05 | Excluded by AMP check |
| `input-2` | 0.80 | 0.10 | Eligible |
| `input-3` | 0.90 | Missing | Pending hemolysis evidence |
| `input-4` | 0.35 | Missing | Excluded by AMP check, with hemolysis still unresolved |
| `input-5` | 0.75 | 0.25 | Eligible at both inclusive bounds |

The existing `amp-first` ranking includes `input-0` in its first three and
`hemolysis-first` includes `input-1`. The shortlist under both requirements
contains `input-2` and `input-5`. Applying an invented hemolysis maximum of `0.09`
to the same saved assessments returns an empty shortlist and keeps
`input-3` pending. These outcomes distinguish a known failed check from
insufficient evidence while preserving the original assessments.

A second technical check reused the exact same assessment snapshot for two
caller-chosen actions. The policy requiring both checks returned `input-2`
and `input-5`. A policy to prioritize missing hemolysis evidence among
candidates meeting the AMP check returned `input-3`. Its hemolysis check
remained unresolved and the saved assessments were byte-identical.

The development probe ran in `MolI_dev@3.14` with Python 3.14.10 and zero
model calls. A fresh process reading the saved assessments and declared
checks reproduced the decision report byte for byte. The scripts, inputs,
outputs and resource receipt are in
`local_data/design-selection-review-2026-11-29/`.
[Shared data location](README.md#shared-development-data).

### Developer prototype for explicit selection policies

The [development command](../devtools/design_selection.py) takes the saved
`AssessmentSet` and the caller's JSON policy from separate files. Each named
check binds an assessment run and a scalar output. The caller supplies the
comparison and threshold on the received output scale. A policy's
`select_when` list expresses alternative combinations of check outcomes.
Every named condition within one alternative must match, and any matching
alternative selects the occurrence for the declared purpose. The report keeps
input order, matching alternatives, all check outcomes and diagnostics, and
the SHA-256 of both source files.

The evidence files contain two policies using the same checks. In
`joint-policy.json`, `select_when` is `[{"amp": "met", "hemolysis": "met"}]`.
In `pending-policy.json`, it is `[{"amp": "met", "hemolysis": "unresolved"}]`
and the purpose is to prioritize missing hemolysis evidence. Use the command
from the checkout root with the development interpreter.

```bash
shared_data=/fast_data_2/MolI/peptidemt/local_data
python -B -m devtools.design_selection \
  "$shared_data/design-selection-review-2026-11-29/common.json" \
  "$shared_data/design-selection-cli-2026-11-29/pending-policy.json"
```

The joint, pending-evidence and stricter invented policies return two, one
and zero occurrences, respectively. A fresh replay of the pending policy
produced the same report bytes. The [focused tests](../devtools/tests/test_design_selection.py)
also check inclusive bounds, preserved duplicate and failed evidence, and
refusal of malformed policies. The CLI receipts are in
`local_data/design-selection-cli-2026-11-29/`. This is a development prototype
over existing saved data with zero provider calls. Public API design, ranking
and unit-aware quantity checks remain open.

### Saved HydrAMP and Macrel inputs received — 2026-11-30

Recovered both H4 generation receipts and their matching Macrel assessments
from the retained migration ZIP. All four files match their original SHA-256
identities. The saved readers verified exact correspondence of generation
and assessment inputs. Each batch retains 16 proposals and 15 native
assessment rows. The common reader produced separate replayable assessment
snapshots, preserving occurrence order and native evidence. The originals,
derived snapshots and receipt are in
`local_data/h4-selection-receiving-2026-11-30/`.
[Original workflow and digests](../docs/content/user/hydramp_workflow.md).

This receiving step performed zero provider calls and zero selection runs.

### Selection policies on saved H4 assessments — 2026-11-30

Two example policies exercised the developer command on each recovered
snapshot. Both used `amp_score > 0.5` and `hemolysis_score <= 0.5` to
reproduce the saved Macrel AMP-positive and NonHemo labels for all 30 native
rows. The first policy selected only occurrences that met both checks. The
second presented occasions for follow-up: an AMP-positive prediction paired
with a Hemo prediction, or both outputs unresolved. The report retained
which alternative matched each occurrence. The thresholds are the example's
native classifier boundaries. The results describe those saved predictions.

| Batch | Proposals | Met both checks | AMP-positive and Hemo | Both unresolved |
| --- | ---: | ---: | ---: | ---: |
| Seed 1001 | 16 | 0 | 4 | 1 |
| Seed 1002 | 16 | 0 | 5 | 1 |
| Total | 32 | 0 | 9 | 2 |

The first report described the skipped inputs only as `not_requested`.
The prototype now also retains the original reason for a skipped legacy
Macrel input when that run supplied the evidence. In H4, the provider's
preprocessing would have removed the leading methionine. A separate control
verifies that an independent run can still contribute its own assessment for
the same input. The original snapshots and assessment providers retain their
existing behavior.

All four reports reproduced byte for byte in fresh processes. The two
policies produced identical check records within each snapshot. The reports,
policy files and source receipts are in
`local_data/h4-selection-policy-check-2026-11-30/`. The run used zero model
calls and adds no biological observations.

### Reusing a policy with explicit evidence bindings — 2026-11-30

The developer command now accepts `--bindings` to apply the same policy
across assessment snapshots. The reusable policy contains the purpose,
named checks with their operators and thresholds, and selection
alternatives. The separate JSON file maps each check name to the actual
`run` and `output`. The caller chooses the appropriate evidence and score
scale. A run requires exactly one binding for each named check and validates
the referenced numeric outputs. Inline policies continue to work with the
original two-argument command.

```bash
peptidemt_shared_data=/fast_data_2/MolI/peptidemt/local_data
python -B -m devtools.design_selection \
  "$peptidemt_shared_data/h4-selection-receiving-2026-11-30/seed_1002-common-assessment.json" \
  "$peptidemt_shared_data/h4-reusable-selection-policy-2026-11-30/review-policy.json" \
  --bindings "$peptidemt_shared_data/h4-reusable-selection-policy-2026-11-30/seed_1002-bindings.json"
```

Reused both H4 policies byte for byte across seeds 1001 and 1002. The report
retained the same policy digest for each purpose, the explicit run/output
bindings and their separate digest. All four reports matched the earlier
candidate decisions, check results and reasons. Fresh replays were byte
identical, as were the four replays through the inline format. The exact
policy files, bindings, reports and receipts are in
`local_data/h4-reusable-selection-policy-2026-11-30/`. This qualification
used saved assessments and zero provider calls.

### Python selection and saved reports — 2026-11-30

The provisional library entry point `select_assessments` applies the user's
policy and bindings to an `AssessmentSet`. `SelectionReport.to_json()`
saves the complete decisions, exact numeric values, assessment digest and
policy and binding digests in `peptidemt.selection_report@1`. Reading the
report checks its internal consistency. Replaying it verifies the original
assessment digest and recomputes all decisions. Evidence binding and
selection use the existing detached assessment and data codecs. The
developer command shares the same policy evaluation and preserves its
historical byte-level file hashes and report format.
[User workflow](../docs/content/user/common_assessments.md#apply-your-own-selection-policy) ·
[Python entry point](../src/peptidemt/design_selection.py).

The local source checks passed 53 focused tests. An offline wheel built
from a temporary source copy was installed and resolved from an isolated
Python 3.14.10 prefix. It reproduced the four H4 decisions and reasons,
and each versioned report reopened and replayed exactly against its
source assessment. The eight developer reports matched their previous
bytes across the inline and separate-binding modes. Six doctests passed;
the strict HTML build produced the same seven warnings as the unchanged
source baseline. All runs used saved data and zero model calls.
The exact private test wheel, reports and installed receipt are in
`local_data/selection-library-check-2026-11-30/`.

### Preparing a second design round — 2026-11-30

The [developer command](../devtools/design_round.py) takes the saved
`AssessmentSet`, its `SelectionReport` and an ordered list of user-supplied
requests. Each request names a selected occurrence, an `assess` or
`redesign` action, and the reason for that action. It replays the report
against the supplied assessment before preparing the draft. The draft
records the original proposal, evaluated views and checks, matching
alternatives, and the assessment, report, policy, binding and request digests.
Two occurrences with the same sequence retain their separate ancestry.

```bash
peptidemt_shared_data=/fast_data_2/MolI/peptidemt/local_data
python -B -m devtools.design_round \
  "$peptidemt_shared_data/h4-selection-receiving-2026-11-30/seed_1001-common-assessment.json" \
  "$peptidemt_shared_data/selection-library-check-2026-11-30/seed_1001-review-library-report.json" \
  "$peptidemt_shared_data/design-round-preparation-2026-11-30/seed_1001-requests.json"
```

The H4 check used one illustrative parent and one unresolved proposal per
batch. The parent was the first selected occurrence, in source order,
with AMP-positive and Hemo predictions. The assessment request retained the
original sequence and the reason that Macrel did not evaluate it. Both drafts
replayed byte for byte. The two empty selections produced empty drafts. A
request using a report from the other batch was refused. The
[invented-data controls](../devtools/tests/test_design_round.py) also verify
distinct ancestry for identical sequence strings and rejection of a request
for an unselected occurrence.

The example requests and technical evidence are in
`local_data/design-round-preparation-2026-11-30/`. The drafts prepare user
actions using existing evidence and used zero model calls. A future live
comparison needs its own reviewed parent pool, evaluator and equal budgets
for guided redesign and the generate-and-filter baseline.
[Scientific trajectory](scientific_trajectory.md#milestone-3--functional-evidence-changes-subsequent-exploration).

### Preflight for a guided-redesign comparison — 2026-11-30

Replayed the saved H4 snapshots and reports. Both batches have 15 parent
occurrences compatible with the current HydrAMP analogue and unchanged-view
Macrel input contracts. The proposed fixed allocation takes the first two of
these occurrences in source order. The illustrative guided allocation takes
the first two compatible occurrences with the saved AMP-positive and Hemo
decisions. These are rules for the control comparison under review.

| H4 batch | Fixed parents | Guided parents | Parent sequences changed |
| --- | --- | --- | ---: |
| Seed 1001 | `input-0`, `input-1` | `input-0`, `input-1` | 0 |
| Seed 1002 | `input-0`, `input-1` | `input-0`, `input-2` | 1 |

The second batch supports a finite comparison where the guidance changes one
parent sequence. The first illustrates coincident allocations. Both batches
are already inspected, so this is a retrospective preflight. The analogue
adapter expects consecutive batch-local occurrence indices. Rebuilding those
indices with `prepare_sequences` preserved the original proposals exactly and
retained the source-token mapping. A fresh run reproduced the report byte for
byte. The preflight and its execution evidence are in
`local_data/design-feedback-preflight-2026-11-30/`. Model calls were zero.

**Proposed first live comparison for review.** Take the two allocations in
seed 1002 through the same analogue route with the same declared settings.
Give each arm two parents and two native attempts per parent. This bounds
each arm at one analogue call and at most four returned occurrences for
Macrel assessment. Apply one user-supplied final policy to both child pools
after generation and assessment. Retain counts of actual attempts, returned
and assessed occurrences, duplicate proposals, incompatibilities and empty
buckets. Each arm keeps its original allocation and unused opportunities.

Compare each assessed child with its actual parent using both Macrel
outputs. Record the directional changes and the outcome of a user-chosen
joint policy. Keep the native HydrAMP scores alongside the comparison.
The pilot asks whether choosing parents from existing scores changes the
computational follow-up. It uses saved evidence from one preinspected pool.

Before any live run, review the exact parent and decision policy, freeze the
provider bundle and verify the worker environments, and record a fresh
execution allowance. The R3 plan in the migration ZIP matches its published
digest and the archive includes the two interpreter entries. The old shared
alias resolves in a symlink loop, so both workers still need receiving at a
usable location. The prior R3 allowance remains exhausted.
[Historical worker and execution evidence](hydramp_redesign_R3_qualification.md#frozen-artifacts-and-two-installed-profiles).

### R3 runtime archive audit and saved readback — 2026-11-30

Verified 247 of the old plan's non-model file pins from the migration ZIP.
The current checkout supplied the same bytes for the operator and its test
file pinned in the plan. The host supplied the same pinned `uname` executable.
All 250 non-model pins now have a verified source. The two model-file pins
and the checkpoint were outside this audit. The package metadata in the two
archived workers matched the plan's inventories of 21 distinct generation
distributions and 95 assessment distributions.

The assessment archive also contains the matching W3 Python 3.14.10 binary
and a standard-library tree. The generation worker's original Python 3.14.7
base path is absent from the archive. The T0 copy contains a Python 3.14.7
environment, with a different interpreter identity from the R3 generation
pin. The ZIP supplies candidate package data for reconstructing isolated
environments. Complete runtime linkage and provider imports remain pending.

Both exact R3 wheels and the original analogue and assessment receipts were
recovered by hash. An offline test installed the two wheels in an isolated
readback environment based on `MolI_dev@3.14`. Its PeptideMT reader matched
the saved child with its assessment and reproduced both saved selections.
This check used the shared Python 3.14.10 base and made zero provider imports
or model calls. The prior R3 environment qualification and spent allowance
retain their original identity.

The exact private audit, readback files and artifacts are in
`local_data/hydramp-r3-runtime-audit-2026-11-30/`. The next runtime step is to
receive new isolated worker environments with verified dependency closures
and interpreter identities before a live comparison is considered.

### Reconstructed model-free R3 worker candidates — 2026-11-30

Reconstructed two fresh isolated prefixes under
`local_data/hydramp-r3-worker-candidates-2026-11-30/`. Both use the active
`MolI_dev@3.14` Python 3.14.10 base, with system site-packages disabled. This
gives the generation candidate a different interpreter identity from its
historical Python 3.14.7. The archived runtime evidence retains its original
identity and the prior R3 allowance remains exhausted.

Verified 18,823 evaluation files and 16,878 generation files during shared
placement. The reconstruction used the archived installed `RECORD` hashes
and the W3 Conda `sha256_in_prefix` records where those bytes had been
rewritten at installation. The two configuration files and the 148 rejected
wheel-record files were reconciled to the original W3 Conda records. The
selected layout omits model assets, startup hooks, caches, entry points
outside site-packages and mismatched `INSTALLER` markers.

| Candidate | Recorded distributions received | Model-free import checks |
| --- | ---: | --- |
| `assessment-candidate` | 95 | NumPy, ContourPy, ONNX Runtime, Macrel, MolSysMT, PeptideMT |
| `generation-candidate` | 21 | NumPy, Torch CPU, HydrAMP, PeptideMT |

Both inventories match the recorded names and versions. All applicable
declared requirements passed the metadata closure check. Fresh probes from
the shared prefixes reproduced the scratch results byte for byte. Each
checked package import resolved inside its own prefix. The probe guard
blocked a Pint/flexcache cache write during assessment startup. Imports
completed and the probe opened no model files. Scientific model calls were
zero. The complete proofs and file inventories are in the candidate
directory's `evidence/` subdirectory.

These prefixes support the examined model-free use. A live case still needs
an exact matching PeptideMT host/worker source and version, reviewed model
artifact receiving and a fresh study-specific execution allowance.

### Matched host and archived artifact checks — 2026-11-30

The evaluation prefix served as the host for a model-free identity probe.
It started a fresh Python process in each isolated prefix. The host and both
children resolved PeptideMT from their own prefixes and reported the same
version (`0.1.0+unknown`) and the same 26-file Python source manifest pinned
by R3. The active development checkout has its own source and distribution
identity. It remains the route for data preparation and selection replay.

The archive check verified all 59 files in the HydrAMP checkpoint manifest
and the two compressed Macrel model files, for 5,531,995 bytes total. The
Macrel paths in the old assessment prefix resolve to the same archived W3
members as the authoritative model directory. This check hashed the archive
members as bytes. The reconstructed prefixes remain model-free and the
check performed zero provider calls. The receipts are in
`local_data/hydramp-r3-host-artifact-check-2026-11-30/`.

The proposed ceiling for the H4 seed 1002 comparison is two HydrAMP analogue
calls in total, with two parents and two attempts per parent in each arm.
That gives eight attempted proposal slots and at most 14 native forward
operations across both calls. The Macrel ceiling is two batches, up to eight
returned occurrences and four native head invocations in total. These are
maximums for review. Empty or incompatible batches keep their actual counts
and cannot transfer unused capacity to another attempt.

Before execution, freeze the sampling settings and the user's criterion for
reporting or selecting children in both arms, and record approval of the
exact case and resource limits. Materialize the reviewed assets in a
study-specific location at that point. The prior 27-evaluation R3 allowance
remains exhausted.

### Saved parent-child comparison and H4 review proposal — 2026-11-30

The [developer comparison command](../devtools/design_compare.py) reads a
saved HydrAMP analogue receipt, the parent and child Macrel results, and an
ordered JSON list of source tokens for the receipt's batch-local parents.
It verifies each complete parent proposal and the receipt-bound child
occurrences. Both assessments must declare the same Macrel bundle. Separate
AMP and hemolysis deltas subtract the recorded parent score from the child
score. Missing, incompatible and ambiguous fields retain their diagnostic
evidence and leave the corresponding delta empty. The report retains parent
outcomes, native HydrAMP scores and input digests. Any shortlist can use a
policy supplied by the user.

The archived R3 parent evaluation matched its execution-receipt digest.
The comparison recovered the link from child `input-0` to parent `input-6`
and reproduced these values from the original R3 receipts.

| Macrel score | Parent | Child | Child minus parent |
| --- | ---: | ---: | ---: |
| AMP | 0.5742574930 | 0.2970298529 | −0.2772276402 |
| Hemolysis | 0.3168318272 | 0.4851486087 | +0.1683167815 |

The command-line replay produced byte-identical output. The focused suite
passed 95 tests, including controls for duplicate sequences, swapped
bindings and missing or duplicated score rows. The saved replay blocked
engine imports and made zero model calls. The historical R3 allowance
remains exhausted.

The H4 seed 1002 review record pins the saved parent assessments, arm
allocation and comparison implementation. It proposes the R3 sampling
settings of seed `431` and temperature `1.0` in both arms, with two native
attempts per parent. The fixed arm binds `input-0` and `input-1`, and the
guided arm binds `input-0` and `input-2` from the original H4 snapshot.
The proposed report is descriptive, with the same two score deltas in both
arms and explicit coverage of the available pairs. A user-supplied
shortlist policy can be applied identically to both arms. Review the
scientific comparison, exact executing inputs and allowance before the
live pilot. Its scope is one previously inspected H4 pool.

The input pins, retained R3 parent bytes, comparison and review draft are
in `local_data/h4-redesign-comparison-preparation-2026-11-30/`.

### Executed H4 redesign comparison — 2026-11-30

The investigator confirmed the single retrospective seed 1002 pilot with
seed `431`, temperature `1.0` and two attempts per parent in both arms.
The operator froze and verified plan
`d551f25164355523485ae61fa5ec0bf7c1bd8a096ab47e75ca037d7effd836bb`
before either model call. The plan binds the original H4 parent scores,
the recorded allocations, the received installed package versions and
source, the exact archived model files and the D49 shared-host limits.

The initial transport check exposed four missing MolSysMT group-name
tables in the reconstructed assessment prefix. The study copy received
the exact 89,443 bytes from the archived owner package after checking its
installed RECORD and the static data format. An invented sequence then
round-tripped through the unchanged MolSysMT FASTA transport. Both
preflight attempts are retained. The two live HydrAMP calls used the
matched Python 3.14.10 generation worker with the exact archived
checkpoint. The assessment worker reached transport preflight only.

| Arm | Parent source tokens | Native attempts | Returned children | Macrel scores |
| --- | --- | ---: | ---: | ---: |
| Fixed | `input-0`, `input-1` | 4 | 0 | 0 |
| Guided | `input-0`, `input-2` | 4 | 0 | 0 |

Every parent outcome was `no_hit`. None of the eight attempts increased
both of HydrAMP's native AMP and low-MIC-class scores, which is the
existing analogue return criterion. Two guided attempts reproduced their
parent sequence. Macrel received zero compatible child inputs and made
zero model calls. The descriptive report has zero paired Macrel score
changes. The observed result is equal returned-child count for this one
pool and budget. Relative performance on Macrel remains unmeasured.

The ledgers record two HydrAMP calls, 14 completed native forward
operations, zero Macrel batches and zero retries. Across the four serial
stages, total wall time was 10.87 s and peak sampled aggregate
RSS was 395 MiB. The finite pilot is closed. Saved replay blocked engine
imports and consumed zero calls. The developer comparison now accepts the
explicit unexecuted Macrel record when there are no compatible child
inputs, while requiring matching bundles for scored input. The focused
source checks passed 96 tests.

The exact authorization, plan, raw native receipts, assessment records,
score comparisons and execution evidence are in
`local_data/h4-redesign-comparison-execution-2026-11-30/`.

### H4 attempt diagnostics — 2026-11-30

The [developer comparison](../devtools/design_compare.py) now reports
every recorded HydrAMP attempt. Each entry includes the source parent,
raw trace row, local attempt index, native score values and deltas, and
the provider's original decision flags. It identifies the first trace
row with the same decoded sequence for that parent, including attempts
outside the native retained pool. A returned attempt also carries its
child occurrence. The report uses the receipt's validated mapping.

| Parent source | Arms | Attempts per arm | Native AMP delta | Native low-MIC-class delta |
| --- | --- | ---: | ---: | ---: |
| `input-0` | Fixed and guided | 2 | 0 | +0.0005990863 |
| `input-1` | Fixed | 2 | +0.0000035763 | −0.0039924383 |
| `input-2` | Guided | 2 | 0 | 0 |

Both attempts for each arm and parent decoded the same sequence. The
shared parent also produced the same decoded sequence and scores in both
arms. Across eight attempts there were three distinct decoded strings,
including the guided reconstruction of `input-2`. The native duplicate
flag was false throughout because the provider checks duplication
within its improving pool. The two score columns report HydrAMP
outputs. Paired Macrel changes remain unavailable for this pilot.

This explains where the user-configured policy loses coverage in H4.
The policy receives the provider's returned children, and every recorded
attempt fell outside that pool. Offering further attempts to an
independent assessment would change the analogue receiving contract.
The added report gives a way to review such a proposal from saved
evidence.

The engine-blocked replay added zero model calls. Removing the new
attempt section reproduces each preceding report. Both command-line
reports matched fresh replay byte for byte, and 97 focused tests
passed. Reports and input digests are in
`local_data/h4-redesign-attempt-diagnostics-2026-11-30/`.

### Assessment coverage of saved H4 views — 2026-11-30

All eight decoded views pass the existing Macrel sequence input checks.
Six attempt occurrences differ from their parents and refer to two
distinct decoded views. Neither decoded view occurs in the saved Macrel
snapshots from H4 seeds 1001 and 1002. The two remaining attempts reproduce
the seed 1002 parent `input-2`, which has its own saved evaluation. The
exact sequence comparison identifies existing source occurrences. Each
assessment stays attached to its original input and observation.

The following finite follow-up is proposed for investigator review.
It asks whether Macrel supplies different score directions for the two
changed views that the native HydrAMP return criterion excluded.

| Proposed view | Saved representative | Other trace occurrences of the same view | Baseline parent |
| --- | --- | --- | --- |
| Shared by both arms | Fixed row 0 | Fixed row 2 and guided rows 0 and 2 | `input-0` |
| Fixed arm only | Fixed row 1 | Fixed row 3 | `input-1` |

Use the exact saved decoded views. The two representatives are a reporting
choice for this case. Keep all six trace occurrences, receipt IDs and
original parent links. One Macrel batch with the same pinned AMP and
hemolysis heads would evaluate two views at most. Use the established D49
CPU limits, with zero HydrAMP calls and zero retries. The reconstruction
keeps its original parent reference.

Report the two Macrel score changes against the corresponding stored
parent scores independently. Multiple trace occurrences can reference
one evaluation with explicit correspondence. That gives two descriptive
pairs from the same retrospective pool, including one view shared across
the arms. Any shortlist requires an explicit user policy.

The review manifest binds the exact receipts, trace rows, parent
assessments and proposed call limits. Engine-blocked replay reproduced
it byte for byte with zero model calls. The manifest and replay are in
`local_data/h4-decoded-view-assessment-review-2026-11-30/`. Evaluating the
stored views requires separate approval of this case.

### Executed assessment of saved H4 views — 2026-11-30

The investigator confirmed one Macrel batch for the two reviewed decoded
views. The operator froze the execution plan at
`b93e439528da60858185595a2dcc17922233c83d425f2ca8de0f1b15bbd8b27e`.
The plan verified the saved parent and attempt receipts, the correspondence
of all six changed attempt occurrences, and the exact Macrel model and
source hashes. It received 18,823 checked files in the isolated Macrel
assessment profile plus the two model files and the four MolSysMT
transport tables from the earlier pilot.

The two exact decoded views passed the unchanged FASTA transport control
before inference. The scored batch reported the same transport digest.
The probe retained the MolSysMT Tier 2 warning for the Biopython
`SeqRecord` route. The completed result contains the two native rows,
their original features and Ackredit attribution.

| View | Parent source | Native AMP score, parent → view | Native hemolysis score, parent → view |
| --- | --- | ---: | ---: |
| Shared by both arms | `input-0` | 0.554456 → 0.564357 (+0.009901) | 0.782178 → 0.861386 (+0.079208) |
| Fixed arm only | `input-1` | 0.297030 → 0.386139 (+0.089109) | 0.623762 → 0.831683 (+0.207921) |

Both views score higher on Macrel AMP and hemolysis. Their native labels
match their respective parents. The shared view has an AMP-positive
label, the fixed-only view has an AMP-negative label, and both have a
`Hemo` label. These paired score differences use the same Macrel
models, code and recorded dependency versions across observations. The
saved parent batch used two ONNX intra-operation threads. The new batch
used one. The comparison is descriptive for these two views from one
previously inspected pool. A user policy can weigh the two outputs
according to its stated purpose.

One batch assessed two distinct views through two ONNX heads, with
zero HydrAMP calls and zero retries. Four trace occurrences reference
the first observation and two reference the second. The reconstruction
keeps its saved parent reference. The supervised Macrel stage took
9.00 s and reached 502 MiB sampled aggregate peak RSS. The fresh
allowance is closed. Two engine-blocked readbacks produced byte-identical
reports with zero additional calls.

The plan, authorization, native result, original trace and parent records,
and replay are in
`local_data/h4-decoded-view-assessment-execution-2026-11-30/`.

### Selection on saved parent-relative scores — 2026-11-30

The [developer receiver](../devtools/design_relative.py) prepares a common
assessment from two saved Macrel `ResultSet` files. The binding document
provides `parent_assessment_sha256`, `child_assessment_sha256`, and a
`parents_by_child` object mapping each child token to its source parent
token. It checks both file digests and any recorded decoded-view ancestry.
The source run holds the native child scores. A derived run exposes
`amp_score_delta` and `hemolysis_score_delta` as signed child-minus-parent
differences. It retains both score operands, diagnostics and source rows.
If either score is unavailable or ambiguous, that difference is unresolved.

From the repository root, the model-free preparation command is

```bash
python -m devtools.design_relative parents.json children.json parent-bindings.json > assessment.json
```

Pass the resulting `AssessmentSet` and an explicit policy to the existing
`select_assessments` entry point. A policy can bind checks to the original
Macrel scores, the derived differences, or both. The two H4 observations
retain their complete input context and links to the six trace occurrences.
The originating observations record their respective ONNX thread settings.

| Illustrative policy | Selected H4 views |
| --- | --- |
| Native AMP score greater than 0.5 | Shared view |
| Native AMP score increases relative to its own parent | Both views |
| Native AMP score increases and hemolysis score does not increase | None |

These are explicit example policies supplied for replay. The comparison
supports the user's choice of criteria. The derived assessment reproduced
both original paired differences exactly. The command line reproduced
the prepared assessment. Two engine-blocked replays yielded
byte-identical assessments and reports.
Fifty focused tests passed, covering native and derived checks, unresolved
fields and refusal of stale or conflicting ancestry. The private evidence,
including each policy and selection report, is in
`local_data/h4-parent-relative-selection-2026-11-30/`. The work used zero
provider calls.

### Planning from a parent-relative selection — 2026-11-30

The [selection command](../devtools/design_selection.py) can write a
replayable `SelectionReport` directly. The
[planning command](../devtools/design_round.py) takes that report, the
source assessment and an ordered list of requested actions. Each
request contains a selected `token`, an `action` of `assess` or
`redesign`, and a `reason`. An empty list prepares a draft with no
actions.

```bash
python -B -m devtools.design_selection assessment.json policy.json \
  --bindings policy-bindings.json --selection-report > selection.json
python -B -m devtools.design_round assessment.json selection.json requests.json > draft.json
```

Three example H4 drafts exercise the saved workflow. The absolute
AMP policy selects the shared view and the request names one
assessment action. The parent-relative AMP gain policy selects
both views and the request names only the fixed-arm view for redesign.
The policy that requires AMP gain with no higher hemolysis selects
zero views and produces an empty draft. The nonempty drafts retain
the original parent reference, score evidence and all four or two
trace links for the requested occurrence.

The CLI reports match the saved `SelectionReport` bytes. The default
diagnostic output matched the earlier command for all three inputs.
The planner refused both an action for an unselected occurrence and
a modified assessment with the same snapshot name. Thirty focused
tests passed, and two engine-blocked replays reproduced the drafts
byte for byte. The example requests, drafts and checks are in
`local_data/h4-parent-relative-round-preparation-2026-11-30/`. This
step used zero provider calls.

### Verifying a saved design draft — 2026-11-30

The [planning command](../devtools/design_round.py) can verify a saved
draft against its original assessment, selection report and requests.
It replays the selection, rebuilds the complete draft and compares
its JSON content. Whitespace and object key order in the draft are
accepted. The order of requested actions, occurrence identity, evidence
and original file digests are checked. A revised request file can be
used to prepare a new draft.

```bash
python -B -m devtools.design_round assessment.json selection.json requests.json \
  --verify-draft draft.json
```

The command reproduced all three saved H4 drafts, including the empty
one. Reformatted copies verified and emitted the same canonical output.
An edited action and a request file with changed bytes were rejected.
The focused suite passed 36 tests, including controls for altered
proposals, action order and numeric types. Two engine-blocked replays
produced the same verification record with zero provider calls.
The reproduction commands and record are in
`local_data/h4-design-draft-verification-2026-11-30/`.
