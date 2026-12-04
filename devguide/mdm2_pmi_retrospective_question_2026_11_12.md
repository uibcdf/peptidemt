# P4: finite PMI–MDM2 retrospective question for review

**Deferred, 2026-11-29.** The investigator prioritizes the reusable design
workflow. This retrospective remains a candidate benchmark for a later phase.
[Current product priority](roadmap.md#current-product-priority--2026-11-29).

**Prepared evidence, 2026-11-29.** D74 approves the fixed source cohort and
descriptive comparison. The developer workflow has passed artificial
qualification. The method review identifies two published references and
the remaining requirements for a full-panel score. The Paul preflight
found different frame counts in the notebook and paper. A controlled
artificial test verified the modern MBAR weight convention. The historical
frame selection and bootstrap policy still need review.
[Approval and checks](#d74-approval-and-data-only-qualification) ·
[Method and exposure review](#affinity-method-and-exposure-review--2026-11-29) ·
[Paul preflight](#paul-figure-2e-reconstruction-preflight--2026-11-29) ·
[Artificial MBAR verification](#artificial-mbar-verification).

Status: **investigator-directed documentary proposal prepared; numerical and
molecular work uncommissioned**, 2026-11-12 local date.
Parent: [PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
[Authority/status record](evidence/d52_p4_pmi_question_cpp_sequence_2026_11_12.json).
[Source-stratified matrix](mdm2_p4_cohort_eligibility_matrix_2026_11_12.md).

## Proposed comparison contract — 2026-11-29

**For investigator review.** Use the full-length PMI–MDM2 block from
Li et al. (2010), Table 1, as the first retrospective ordering case.
Its fixed peptide length and common assay context support one focused
question about within-series rank agreement. The documentary check of
the restored D53 artifact matched all 13 occurrences in HTML rows 3–15
of the MDM2 column to 12 quantified evidence records. These represent
the parent and eleven reported Ala variants. A4 at row 7 refers to the
parent record at row 3 and remains traceable as a repeated display.
[Li et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2856455/#T1) ·
[Exact saved reference](mdm2_t1a_qualification.md#shared-reference-receiving--2026-11-29).

Use the reported **SPR competition Kd** in molar concentration, with
smaller Kd indicating stronger binding. Preserve the reported SD and
the source decimal precision. The proposed order uses the central
values, treating equal reported values as ties. SD accompanies each
observation. It supplies neither a rule for tying overlapping estimates
nor independent replicate-level observations. The Li p53 and truncation
strata, MDMX and the Yadahalli kinetic, fluorescence and ITC measurements
remain available under their own assay and specimen identities. The
Yadahalli study is closer to the selected 1YCR peptide termini and uses
a different receptor construct and readout.
[Source eligibility and Yadahalli review](mdm2_p4_experimental_eligibility_2026_11_12.md#yadahalli-source-table-review--2026-11-29).

### Proposed readout and incomplete results

Require one comparable finite scalar per evidence record from a future
admitted method. Declare which direction indicates stronger predicted
binding before producing outputs. If the provider returns several pose
or complex scores, agree a single extraction rule in its work order.
Keep native values, units and score definitions. One row per evidence
record gives 66 possible unordered pairs in a complete run.

Use descriptive Kendall τ-b, oriented so that positive values indicate
agreement with the stronger-to-weaker experimental order. Report counts
of concordant, discordant, experimental-only tied, prediction-only tied
and jointly tied pairs. Preserve exact ties in each input at its recorded
precision. With complete coverage, a positive value describes agreement
in this series, zero describes balanced concordance and discordance, and
a negative value describes reversed ordering on balance. If either
ordering is constant, mark the statistic undefined. If any score is
missing, refused or nonfinite, retain its occurrence and reason, report
coverage out of 12 and leave the full-panel statistic unavailable.
[Kendall τ-b and tie definitions](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.kendalltau.html#notes).

This proposal is descriptive and retrospective. Pair counts share peptides
and all observations come from one inspected series. Independent performance,
calibration and selection utility need their own evidence. A later selection
comparison can specify its budget, parent and uniform-selection baselines,
and handling of failures in advance. Before any scoring, review the exact
experimental-to-model correspondence, method applicability, exposure and
execution authority. This preparation checks the saved reference metadata
and computes no model scores or rank statistic.

## D74 approval and data-only qualification

On 2026-11-29 the investigator explicitly approved the 12 PMI–MDM2
records, the reported SPR competition Kd and the descriptive Kendall τ-b
comparison with the stated coverage rule. The approval concerns the
comparison. Predictive method selection, molecular admission and provider
review remain separate decisions.

The [developer comparison](../devtools/mdm2_pmi_comparison.py) reads
the exact recovered D53 reference and a saved artificial score file.
It matches scores by reported evidence ID, keeps both source addresses
for the parent evidence and retains the original Kd/SD strings. Exact
decimal comparisons determine ordering and ties before passing integer
ranks to SciPy. The report preserves the score direction, definition,
unit, raw values and unavailable reasons. It includes pair counts and
τ-b for a complete comparable set. An undefined or incomplete result
has a null statistic and its own status.

From the checkout root, use Python from `MolI_dev@3.14` and set the
shared data root to the matching site location. For Ixtlilton, run:

```bash
peptidemt_shared_data=/fast_data_2/MolI/peptidemt/local_data
python -B -m devtools.mdm2_pmi_comparison \
  "$peptidemt_shared_data/mdm2-t1a-reference-receiving-2026-11-29/reference.json" \
  "$peptidemt_shared_data/mdm2-p4-d74-qualification-2026-11-29/artificial-complete.json"
```

The score file declares `peptidemt.mdm2_pmi_artificial_scores@1`,
`stronger` (`higher` or `lower`), a `definition`, a `unit` and a `scores`
object keyed by evidence ID. Use decimal strings for finite scores and
an object with a `reason` for an explicit unavailable result. A nonfinite
decimal string is retained as unavailable. A missing key records a missing
score. Extra IDs and duplicate JSON keys are refused.

Eight focused tests passed under Python 3.14.10 and SciPy 1.18.1. They
cover the five pair categories, orientation, exact decimal ordering,
aliases, unavailable results and refusal controls. On the verified D53
reference, the complete artificial case accounted for 12 scores and 66
pairs. The partial case reported 11 scores and a null τ-b. A fresh process
reproduced the complete report byte for byte, and the original reference
digest was verified after the checks. The sampled aggregate RSS peaked
at 144.1 MiB with one logical CPU and one numerical thread per job.
There were zero model calls. The artificial score files, reports and
receipt are in `local_data/mdm2-p4-d74-qualification-2026-11-29/`.
[Focused controls](../devtools/tests/test_mdm2_pmi_comparison.py) ·
[Shared data location](README.md#shared-development-data).

The next method review needs an exact owner operation that can supply one
documented scalar per fully declared peptide–receptor case. Review its
score direction, comparability across the PMI variants, experimental-to-
model correspondence and exposure. The earlier provider review addresses
pose production and structural confidence. Affinity ordering has its own
eligibility question. [Method review](target_directed_method_review.md) ·
[Structural providers](mdm2_pose_provider_discussion_2026_11_11.md).

## Affinity method and exposure review — 2026-11-29

The first comparison calls for a single relative binding score on the
same scale across the PMI substitutions. Two publications already compare
computed mutation effects against the same Li experiments used by D74.
Both trace the structural starting point to 3EQS. The Paul preparation
reports missing MDM2 Glu25 and PMI Pro12 in that structure. An admitted
fresh workflow would need explicit handling of those positions, termini,
receptor state and chain correspondence. 3LNZ is the N8A complex and has
its own experimental and structural identity.
[3EQS](https://www.rcsb.org/structure/3EQS) ·
[3LNZ](https://www.rcsb.org/structure/3LNZ) ·
[Li et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2856455/#T1).

| Route | Relevant evidence | Disposition for D74 |
| --- | --- | --- |
| Ramadoss et al. AlaScan | Supplementary Table S1 gives numerical binding ΔΔG estimates for ten substitutions from 3EQS. The ten accompanying experimental ΔΔG values match the corresponding Li rows. | Historical partial reference. E5A has no table estimate. The parent is an implicit relative reference. Any future received comparison must retain partial coverage. [Table S1 and reference 7](https://pstorage-acs-6854636.s3.amazonaws.com/5322241/ci6b00162_si_001.pdf). |
| Paul et al. first-order perturbation | Figure 2e covers all eleven substitutions, including E5A. Supplementary Note 3.2 defines the estimate over associated and dissociated conformations. The author notebook computes the plotted bootstrap medians and has empty saved output cells. | Closest historical full-panel candidate. Exact global values remain to be recovered. Supplementary Table 2 gives state-specific values. A parent zero would require an explicit relative-reference declaration. [Figure 2 and reference 59](https://pmc.ncbi.nlm.nih.gov/articles/PMC5653669/#Fig2) · [Supplementary Note 3.2 and Table 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC5653669.1/41467_2017_1163_MOESM1_ESM.pdf) · [Author deposit](https://edmond.mpg.de/citation?persistentId=doi:10.17617/3.X). |
| FoldX `Pssm` | The owner operation combines matched mutation modelling and interaction-energy analysis to estimate a mutation effect. Published peptide applications report binding-energy changes for a different receptor. | Candidate empirical baseline for a future owner review. Exact version and terms, peptide chemistry, reference pairing, stochastic repeats and comparability remain to be reviewed. [Owner `Pssm` contract](https://foldxsuite.crg.eu/command/Pssm) · [Peptide application](https://pmc.ncbi.nlm.nih.gov/articles/PMC6728138/). |
| Rosetta `flex ddG` | The method averages mutation effects over modelled conformational ensembles. Its peptide applications provide precedent for a separate sampling profile. | Alternative to review if the scientific question needs a sampled bound-state ensemble. Exact score definition, runtime, input preparation and cost retain their own admission. [Barlow et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5980710/) · [Peptide application](https://pmc.ncbi.nlm.nih.gov/articles/PMC6728138/). |

The exposed result check also crossed the official SKEMPI 2.0 CSV with the
digest-verified D53 reference. `3EQS_A_B` reuses ten Li substitutions and
the parent Kd exactly. This set includes E5A and lacks P12A. The `3LNZ_A_B`
entry reverses N8A as A8N and swaps the same two Kd values. Exposure checks
therefore need the linked measurements and mutation direction as well as
the structure ID. PepLand's supplementary Table S2 reports a ten-sample
3EQS evaluation on SKEMPI. This establishes prior evaluation exposure.
Exact training splits and checkpoint-level exposure remain unverified.
[Official SKEMPI downloads](https://life.bsc.es/pid/skempi2/database/index) ·
[SKEMPI source paper](https://doi.org/10.1093/bioinformatics/bty635) ·
[PepLand paper and supplement](https://pmc.ncbi.nlm.nih.gov/articles/PMC12315545/#sup1).

The Edmond file inventory and two relevant archives were verified against
the deposit. `analysis.zip` contains the author notebook, scripts and
discrete state sequences. `mutation_data.zip` contains potential energies
for the parent and all eleven variants. The first methodological option
for review is a bounded recovery of Paul’s global Figure 2e values as a
historical reference. Review the complete inputs, archived analysis and
runtime before deciding whether a reanalysis can recover them. The first
option for **new** empirical scoring is a FoldX preparation and scope
review with BindingMT and MolSysMT. BindingMT's inspected `de3da1eb`
checkpoint prioritizes its rigid Vina Core workflow. D74's method and
molecular admission remain open. Keep the Table S1 partial result and
the two articles' use of Li visible when interpreting future comparisons.
[Edmond archive](https://edmond.mpg.de/citation?persistentId=doi:10.17617/3.X) ·
[BindingMT scope](https://git.uibcdf.org/MolI/bindingmt/src/commit/de3da1eb1671bb5be9ca79d6b8758899565a9af5/devguide/RELEASE_MILESTONES.md#development-toward-030).

The source-only crosswalk, input digests and reproducible audit are in
`local_data/mdm2-p4-d74-method-review-2026-11-29/`. The first Europe PMC
lookup timed out. The NLM archive supplied the article XML and supplement.
The D53 and AlaScan cross-check passed after treating their Unicode minus
signs consistently. The notebook was inspected as saved text. This review
used zero model calls and calculated no rank statistic.

## Paul Figure 2e reconstruction preflight — 2026-11-29

All 84 HREMD `.energy` files from Edmond version 1.0 passed the declared
size and MD5 checks and have local SHA-256 identities. The readback matched
their frame counts to the 84 archived `.dtraj` files. All 1,008 HREMD
potential-energy series for the parent and eleven variants matched the
archived one-in-ten stride by run and replica. These are checks of the
disclosed file and array axes. The exact inputs and both receipts are in
`local_data/mdm2-p4-paul-figure2e-preflight-2026-11-29/`.
[Author deposit and data guide](https://edmond.mpg.de/citation?persistentId=doi:10.17617/3.X) ·
[Shared data location](README.md#shared-development-data).

| Source | Selection from the retained inputs | Frames |
| --- | --- | ---: |
| `mbar.py` | Six runs with 14 replicas each. Discard 500 frames per replica before fitting the weights. | 979,706 for MBAR |
| `mutants.ipynb` | Five runs, one frame per nanosecond, discard 100 sampled frames per replica. | 80,458 per variant |
| Supplementary Note 3.2 | Reports 97,986 frames per variant. Six runs with 50 sampled frames discarded per replica reproduce the count. | 97,986 per variant |

The notebook's discard comment mentions 50 ns. The numeric slice discards
100 samples after taking every tenth 0.1 ns frame. Matching the paper's
count identifies a fully specified alternative worth reviewing. The count
alone leaves the authors' actual Figure 2e selection unverified. The
archived notebook requests 100 stationary bootstrap draws without a
recorded seed or saved draws. The archive contains no saved MBAR weights.
The deposited data guide gives 1 ns for `.potenergy` and 0.1 ns for
`.energy`. Its textual line-number rule differs from the notebook's
one-in-ten selection of the dense series. The input check verifies frame
counts under the notebook convention. Confirm the frame correspondence
policy when specifying the reconstruction.
[Supplementary Note 3.2, pages 5–6](https://pmc-oa-opendata.s3.amazonaws.com/PMC5653669.1/41467_2017_1163_MOESM1_ESM.pdf) ·
[Figure 2e](https://pmc.ncbi.nlm.nih.gov/articles/PMC5653669/#Fig2).

The coordinate trajectories are unnecessary for these two stages because
the discrete states and reweighting inputs have been received. The author
guide identifies PyEMMA 2.4 and the notebook declares Python 2. The dense
float64 input matrix alone would take about 105 MiB for the 14 thermodynamic
states. Measure the chosen solver's peak memory and runtime before fixing
a resource envelope for the full historical fit.

For the first reconstruction, propose the archived five-run selection
with an explicit retained seed and bootstrap-index provenance. A separate
six-run, 50-sample-discard comparison could then test sensitivity to the
published frame count. Keep their resulting ΔΔG values, uncertainty and
coverage attributable to their actual selections. Any future comparison
with Li needs its own review of the relative WT reference and recorded
interpretation. The input preflight ran in 2.43 seconds, peaked at 79.8 MiB
RSS and performed zero weight fits, model calls or mutation scoring.

### Artificial MBAR verification

The PyEMMA 2.4 source delegates `pointwise_free_energies(k)` to thermotools.
The reviewed thermotools 0.2.5 implementation defines the per-sample
quantity as \(\mu_k(x)=u_k(x)-f_k+\log\sum_j N_j\exp(f_j-u_j(x))\).
With the same reduced energies, counts and fitted state free energies,
`exp(-mu)` gives the PyMBAR weights for state `k`. The Paul archive selects
the physical state `0` and computes each mutation's binding shift from
the change in bound/unbound odds after applying its energy perturbation.
PyEMMA's declared thermotools requirement is `>=0.2.5`. The original
installed version and historical solver parity remain unverified.
[PyEMMA 2.4 source metadata](https://pypi.org/pypi/pyemma/2.4/json) ·
[thermotools 0.2.5 source distribution](https://pypi.org/project/thermotools/0.2.5/#files) ·
[PyMBAR weight contract](https://pymbar.readthedocs.io/en/stable/mbar.html#pymbar.mbar.MBAR.weights).

On Python 3.14.10, the verified PyMBAR 4.0.3 wheel ran directly from its
archive with NumPy 2.5.5 and SciPy 1.18.1. No profile installation was
needed. For twelve invented samples across two thermodynamic states,
the maximum absolute weight error was `2.08e-17` at an absolute tolerance
of `2e-12`. The checks covered normalization, sample order, nonzero state
free energy, common energy offsets and the sign and magnitude of a known
binding perturbation. The expanded test took 1.61 seconds and peaked at
123.2 MiB sampled aggregate RSS on one CPU with one numerical thread.
The run fitted no historical weights and scored no historical mutations.
The exact package artifacts, source review, test scripts and receipts are
in `local_data/mdm2-p4-paul-mbar-artificial-2026-11-29/`. A fresh execution
from the verified shared wheel and script reproduced the result JSON
byte for byte.
[PyMBAR 4.0.3 wheel and checksum](https://pypi.org/project/pymbar/4.0.3/#files) ·
[Shared data location](README.md#shared-development-data).

### PyMBAR 4.2.0 compatibility in MolI_dev@3.14

Conda-forge supplies PyMBAR 4.2.0 as `pymbar-core`; its `pymbar`
metapackage also requires JAX. The verified noarch core build
`pyhd8ed1ab_2` passed the same artificial checks on Python 3.14.10 with
the profile's NumPy 2.5.5, SciPy 1.18.1 and NumExpr 2.14.2. The weights
and binding perturbation matched the 4.0.3 result exactly. The run used
the NumPy/SciPy CPU backend and took 1.28 seconds with a sampled
aggregate peak of 123.5 MiB RSS.
[Conda-forge core package](https://anaconda.org/conda-forge/pymbar-core) ·
[Conda-forge metapackage](https://anaconda.org/conda-forge/pymbar).

An offline Mamba dry run against a snapshot of the profile's 471 Conda
records proposed adding only that `pymbar-core` build. The shared profile
was left unchanged during that check. Package artifacts, the test and both
solver attempts are in `local_data/mdm2-p4-pymbar-4.2.0-compatibility-2026-11-29/`.
A later check of the installed build in `MolI_dev@3.14` reproduced the
artificial result byte for byte. Full-size historical execution remains
pending. [MolI installed evidence](https://git.uibcdf.org/MolI/MolI/issues/75) ·
[Development recipe change](https://git.uibcdf.org/MolI/MolI/pulls/76).

## Question proposed

Can a subsequently admitted computational ranking method recover the relative
reported binding-affinity pattern in the fixed-length PMI series against
MDM2, within the already exposed Li 2010 study context?

The investigator directs proceeding after the recommendation to discuss this
block first. That selects preparation of this finite question; it does not
approve a new molecular case, predictor, metric or execution. The fixed 1YCR
p53 analogue remains the separate structural demonstration.

## Population and observation

The candidate population is the existing Table 1 full-length PMI block against
MDM2: one reported parent and eleven distinct reported Ala substitutions,
twelve source-scoped entities with twelve numerical evidence records. Keep the
repeated A4 parent display linked through its original alias. Membership comes
from the received source block, not a new sequence-equivalence calculation.

The proposed observation is the article's SPR-competition Kd, under its reported
synthetic MDM2 25–109/assay conditions; smaller Kd denotes stronger reported
binding. Preserve source SD and its meaning separately. Do not silently change
the endpoint to ITC, a derived thermodynamic quantity, a structural score or
cellular activity. Exact statistics remain to be reviewed before calculation.

All other T1a records remain intact: PMI truncations, p53 substitutions and
truncations, unavailable outcomes and MDMX target records. They answer different
questions and do not become hidden exclusions or extra independent PMI samples.
MDMX still has no adopted co-target/off-target objective.

## Scientific limits and conditions

- The [terminal-source addendum](mdm2_t1a_terminal_source_addendum_2026_11_12.md)
  reports absence of N-acetylation/C-amidation. Complete chemistry, stereochemistry,
  source-to-model identity and actual preparation still need reviewed treatment.
- The results were inspected before method choice. This is a small, related,
  retrospective series around one binder; no blind prediction or independent
  generalization claim follows.
- A structural-confidence or docking score is not an affinity measurement.
  A future association study would test its limited relationship to the source
  endpoint, not establish it as calibrated Kd or free energy.
- Failed or unsupported predictions remain in the population disposition. A
  numerical analysis of successful cases alone must retain its changed denominator
  and cannot establish complete-set selection utility.
- A length-only rule is tied within this block. Other simple or random baselines,
  their budgets and uncertainties need explicit design; none is computed here.
- Recapitulating known substitutions does not show prospective improvement,
  useful discovery or intracellular delivery of new peptides.

## Choices still to agree before an implementation brief

| Choice | Required agreement |
| --- | --- |
| Claim and study domain | Accept this finite retrospective question and actual chemical/assay use conditions, or revise it. |
| Candidate method | Identify a suitable admitted operation and applicable outputs; no HADDOCK3/Boltz-2 affinity capability is assumed. |
| Comparison | Choose rank/selection/error questions, ties, precision and uncertainty treatment; preserve native scores and experimental quantities independently. |
| Baselines and failures | Define matched information/opportunities, failed predictions, missing outputs and any conditional analyses before method execution. |
| Acceptance/refutation | State what would count as useful bounded evidence and what would refute it. No numerical cutoff or biological-success threshold is selected here. |
| Receiving and resources | Exact source/model/runtime/input identities, owner-supported maps and bounded execution authority precede any live job. |

HADDOCK3/Boltz-2 integration remains with BindingMT after its BindingSite and
BindingInterface work. MolSysMT retains molecular preparation. This proposal
creates no adapter, benchmark implementation or molecular workaround here.

## Completion of this documentary step and CPP timing

This finite discussion sheet is now prepared. P4 remains partial, but no rule
requires finishing every MDM2 study before preparing another functional family.
The existing [CPP case ladder](cpp_guided_projects.md) supplies an independent
entry route. Recommend CPP as the next preparation discussion, starting with a
clearly scoped sequence-level assessment question before combining it with a
target or a generator. That is a recommendation, not a newly selected CPP case.

No new source receiving, numerical analysis, molecular operation, model/GPU run,
environment change, public posting or source commit occurs in this step.
