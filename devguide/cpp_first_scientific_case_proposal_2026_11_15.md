# First scientific CPP case: a retrospective, assay-anchored comparison

Status: **documentary proposal for investigator discussion**, 2026-11-15 local
date. Working case name **C1** is not an accepted decision, benchmark or execution
order. Owner: [PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
[Preparation record](evidence/cpp_first_scientific_case_proposal_2026_11_15.json) ·
[D60 LightCPPgen acceptance](lightcpp_experimental_acceptance_2026_11_13.md) ·
[D71 PerseuCPP acceptance](perseucpp_experimental_acceptance_2026_11_15.md).

## Later D72 disposition and outcome — 2026-11-15

The investigator accepts C1 and clarifies CPP-class probability as the target, excluding quantitative physicochemical prediction. The [D72 case record](cpp_C1_2026_11_15.md) receives the three canonical queries with two saved LightCPP observations reused, one fresh LightCPP query and three CPP/three auxiliary conditional efficiency Perseu rows. Three loads and seven sequence-stage evaluations are spent, with fresh engine-free replay. Native percentages are display of model-assigned scores, without established biological calibration. Optional Arg fraction is omitted. No independent benchmark, selector/winner or full-chemistry claim follows. The original proposal and pending language below retain their pre-acceptance meaning; its original evidence JSON and frozen receipt remain unchanged.

## Original recommendation and scientific question

Prepare a three-query reference case using R9, penetratin and Tat49–57, with
LightCPPgen and PerseuCPP kept as separate sources of experimental CPP supporting
evidence. Use a single historical comparison, Wender et al. Table 1, as the
experimental anchor. Ask: **what CPP evidence do the exact accepted methods
return for these sequence cores, how do their within-method score orders relate
descriptively to the reported uptake-kinetic contrast, and what chemistry and
assay-dependent behavior remains unassessed?**

This is a useful first scientific interpretation exercise, not an estimate of
classifier discrimination or a test of quantitative uptake prediction. Three
familiar CPPs provide neither a negative class nor an independent test set. The
source and two LightCPPgen outputs were already known before this proposal;
selection is retrospective and reference-informed. An independent discrimination
benchmark is a separate, larger scientific question.

The proposal spends **zero** model operations now. Its next step is discussion
of this question, the experimental-entity/sequence-query distinction and the
descriptive readout. Routine execution within an approved case remains delegated
under D49; this document does not introduce per-call approval or adopt a case by
writing its plan.

## Experimental anchor and source limits

[Wender et al. (2000)](https://doi.org/10.1073/pnas.97.24.13003),
[primary PMC article](https://pmc.ncbi.nlm.nih.gov/articles/PMC27168/),
reports these Table 1 uptake-kinetic fits:

| Source specimen/core | Canonical query | Reported Km (µM) | Reported Vmax |
| --- | --- | --- | --- |
| L-R9 | `RRRRRRRRR` | 44 | 0.37 |
| Antennapedia43–58 / penetratin | `RQIKIWFQNRRMKWKK` | 427 | 0.41 |
| Tat49–57 | `RKKRRQRRR` | 770 | 0.38 |
| D-r9, literature-only boundary | No canonical L query | 7.6 | 0.38 |

The footnote specifies N-terminal fluorescein–Ahx and C-terminal carboxamide
for the specimens. Jurkat uptake is read by flow cytometry after washing and
trypsin treatment, excluding propidium-iodide-positive cells. Kinetics Methods
report triplicate 0.5–4-minute measurements at 4°C; Results say 3°C. Results also
use Tat47–59 where synthesis/Table 1 specify Tat49–57. Preserve both discrepancies.
Vmax units are not specified in the table. Figure 4 uses different conditions
and is not pooled with Table 1.

Treat Km as an apparent uptake-kinetic parameter, not binding Kd. Lower Km
defines the reported contrast, not general permeability, affinity or cytosolic
delivery. The table lacks per-fit uncertainty; no precision or significance is
invented. These observations do not establish the behavior of unlabelled cores.

The primary indexed Methods, Results, table and footnote were inspected.
Direct article access was challenged and both official full-text XML requests
returned HTTP 500; no exact full-article XML/PDF was received. Private receipts
retain failures and the web/index source capture. Before execution, freeze the
source extraction and these unresolved details; changing to a different Tat
fragment or experimental endpoint requires scientific review. This first case
can explicitly compare against the published table without claiming to reproduce
the original experiment.

## Input entities and chemistry contract proposed for review

Keep three types of record separate:

1. **Experimental entities:** the source-reported Fl–Ahx–core–CONH2 specimens,
   with chirality, assay and unresolved chemical details retained. They have no
   accepted complete-molecule CPP score under the present profiles.
2. **Standalone sequence queries:** the three exact uppercase canonical strings
   above, as in the accepted sequence-view scope. Terminal chemistry, dye, linker,
   protonation and experimental conditions are not model inputs. These records
   do not claim to describe synthesized unmodified specimens.
3. **Literature context:** D-r9 and other assay-specific observations. No input is
   manufactured by uppercasing D notation, removing a modification or copying a
   prediction from an L query.

Link a query to its literature specimen through a documented **source-core
relation**, explicitly marking omitted features and the lack of a validated
chemical projection. This relation is not an atom map or equivalence claim.
Do not submit the modified parent and silently strip it to pass admission.
If the complete specimen is presented to the current assessment profile, retain
its unsupported/unassessed outcome; do not manufacture a native prediction or
additional model call for it. No generic chemistry-projection API is proposed.

The scientific assumption under discussion is that sequence-core predictions
can provide limited supporting evidence alongside these modified-specimen data.
If that assumption is unacceptable, C1 should remain a literature/context study
until suitable evidence or a received molecular-view contract exists. Full
chemistry remains the eventual objective; MolSysMT owns preparation and validated
molecular correspondence. Neither D60 nor D71 waives this boundary.

Only these three unique queries are proposed. D-r9, R8, shuffles, lysine-rich
chains, cargo conjugates and other assay conditions are not additional native
inputs. A lower-uptake comparator is not automatically a biological negative.

## Provider contracts and readout

| Method | Accepted primary use | Retained limits |
| --- | --- | --- |
| LightCPPgen, D60 exact refit/547, no-anomaly route | Native penetration score as CPP supporting evidence | No accepted binary CPP cutoff, calibration, anomaly result, uptake unit or full-chemistry score. |
| PerseuCPP, D71 exact 546-feature CPP artifact/source | Native CPP score and native inclusive-0.5 label as supporting evidence | Preserve its native label; do not transfer that threshold to LightCPPgen. Paper 522-feature identity, applicability and independent performance remain unresolved. |
| PerseuCPP conditional five-feature efficiency | Auxiliary, unvalidated score/High–Low hypothesis for actual CPP-positive queries only | No primary rank, eligibility gate, optimization objective or quantitative uptake claim. CPP-negative missingness is `condition_not_met`, not Low or zero. |

The [PerseuCPP provenance review](perseucpp_provenance_review_2026_11_15.md)
and each resource's original warnings, use conditions and source identities
remain applicable. No retraining, descriptor repair, model conversion, anomaly
route, calibration or new threshold is included. A provider disagreement is a
scientific observation, not automatically a software defect.

Proposed report columns are query/occurrence ID, linked source specimen and assay,
actual evaluated representation, source/model/runtime identity, native output
fields and status, saved versus newly executed provenance, and the specific
unsupported claims. Preserve all input occurrences and raw fields; fan-out or
saved reuse is not an independent observation or new scientific credit.

Freeze three descriptive contrasts: **R9–Tat, R9–penetratin and
penetratin–Tat**. For each primary method report the raw score direction, an
exact tie or an unavailable comparison alongside the source's lower-Km order.
Do not invent a tolerance, infer biological effect size from tiny differences or
turn agreement counts into an accuracy estimate. CPP likelihood and uptake Km
are different endpoints; even complete agreement would not validate uptake
ranking. No ROC-AUC, correlation significance, confidence interval, pooled score,
consensus vote, cross-method numerical comparison or automatic winner follows.

An optional transparent untrained comparator is the manually declared Arg
fraction: R9 9/9, Tat 6/9 and penetratin 3/16. It orders Tat ahead of penetratin,
unlike the inverse-Km order. Its purpose is to expose a simple compositional
explanation, not supply a validated CPP predictor. Keep it labelled as an
investigator-reviewed descriptive heuristic, with no fitted parameters or new
general descriptor implementation in PeptideMT. Actual reusable descriptors
remain with their owning components. Do not add this comparator silently.

## Assay context is evidence, not an unused model condition

As a separate interpretive boundary, [Fuchs and Raines
(2004)](https://doi.org/10.1021/bi035933x),
[primary article](https://pmc.ncbi.nlm.nih.gov/articles/PMC2819928/), studies
TAMRA-labelled R9 in CHO systems. Live versus fixed localization and
glycosaminoglycan-dependent observations show why one canonical R9 query cannot
answer every cellular-delivery question. This primary web text was inspected;
its full XML was not received. Do not pool its chemistry, cell lines, microscopy
or exposure with Wender Table 1, relabel R9 as universally negative in a deficient
cell line, or execute the same sequence once per context and count independent
model evidence. Context retained in PeptideMT does not condition a sequence-only
model that does not consume it.

## Existing evidence to reuse and proposed execution bounds

Passive inspection verifies that the D59 and D63 LightCPPgen native CSVs have
identical SHA-256 `4d0642b7c907d711b974edc49d72eee2c61bd41af58d25892e90ad6627384c5c`.
The independently declared D59 input/provider-ID map identifies the R9 and
penetratin rows. Their original model, refit/547 policy, tokens, native values,
runtime and observation dates must stay attached. Do not relabel saved results
as newly measured C1 predictions or replace their original method references.
The literature link is a new interpretation relation, not a rewrite of D59/D63.
Tat is the only new LightCPPgen query proposed. No accepted check is repeated.

| Proposed fresh work, only after case agreement | Maximum |
| --- | --- |
| LightCPPgen artifact-file deserialization | 1; reconstructs the original eleven Boosters, only selected refit/547 predicts |
| LightCPPgen unique scored/featured query | 1, Tat49–57 |
| PerseuCPP artifact-file deserializations | 2; both original files load before CPP inference |
| PerseuCPP unique CPP rows | 3 |
| PerseuCPP actual conditional efficiency rows | 0–3 |
| Total fresh unique sequence-stage evaluations | At most 7; no automatic extra retry allowance |

These are proposed stage limits, not a replenishment of spent D59/D63/D70
ledgers. The seven count includes auxiliary efficiency, not seven biological
observations. Controller preflight must establish the model-free expected set
of eligible queries and reuse identities; any failed native attempt retains its
actual spent loads/stages. Diagnose a retry under D49 within the agreed scope;
do not erase failures or silently enlarge the declared case. If saved reuse is
not faithful under the agreed method/representation, stop and review a revised
plan rather than silently expanding to nine evaluations.

Runtime route matters: the frozen D62 LightCPPgen controller/worker has 32
PeptideMT source files, while the later D70 candidate has 37. Use a matching
frozen D62 controller/worker for the one LightCPPgen query, or separately receive
a matching current candidate without changing scientific scoring. An active
controller must not assume compatibility with an older worker. The D70 matching
candidate is already received for PerseuCPP. Preserve distinct result/method
identities and combine only at the documentary case level. Source/model/runtime
locks and environment paths stay in the private ledger, not in a public recipe.

Proposed future execution envelope: one child at a time on CPU 0, one numerical
thread, no GPU; at least 8 GiB host RAM available before and during each child,
a sampled 2 GiB aggregate controller/worker RSS stop, 8 GiB virtual-address-space
limit, 120-second wall and 60-second CPU limit per child, 16 MiB per-run output
and 32 MiB total new case outputs. Inspect actual host load/RAM/disk again before
any execution; reduce or defer under pressure. These are selected conservative
limits for review, not locally measured resource guarantees or new authority.
Do not download weights, install engines or modify shared environments.

## What would count as completing C1

Technical receiving requires the exact source/profile/view locks, explicit
saved-score correspondence, bounded actual load/stage ledgers, all native
success/conditional/partial/failure records, faithful common-result receiving
and a fresh engine-free saved replay. A lock mismatch, chemistry rejection or
resource breach stops that route and leaves an explicit unavailable result.
Do not repeat old qualification campaigns to increase apparent evidence.

Scientific completion would be a source-linked interpretation of every proposed
contrast with all chemistry, training-overlap, context and missingness caveats.
It does not require favorable rankings or all-positive predictions. A weak,
discordant or unavailable output is a valid case finding and may motivate a
later question; no result automatically changes resource acceptance, science
contracts or selector policy. No new biological acceptance is made here.

## Alternatives and decisions to discuss

| Alternative | What it can answer | Cost and main limitation |
| --- | --- | --- |
| **Recommended C1**, three known sequence cores beside one experimental table | Exercise honest scientific interpretation and provider complementarity | Small, partly reusable; modified chemistry and exposure prevent predictive-performance claims. |
| Context-only R9 study | Show chemistry/assay-dependent limits without new inference | Even smaller; no useful classifier comparison or discrimination evidence. |
| Independent CPP/non-CPP cohort | Estimate discrimination for a defined experimental domain | Requires real matched negative evidence, label/chemistry/assay review, exact-sequence and homology/source-overlap audit, sample-size/metric policy and a new concrete ledger. Current sources do not establish independence. |

First decide whether C1's limited question is useful and whether the separate
core-query/literature-specimen relation is scientifically acceptable. Then
settle the descriptive contrasts, whether to include the Arg-fraction heuristic
and the finite execution proposal. Broader CPP portfolio recruitment, generation,
optimization, target/CPP combinations, full-chemistry preparation and an
independent benchmark remain separate work. AMP/CPP entry cases do not narrow
PeptideMT's family-extensible design.

## Destination and policy handoff

Preparation uses the received destination Python 3.14 operator profile for
bounded, serial, model-free documentary checks only. Original artifacts,
frozen workers, shared environments and historical custody remain unchanged.
OpenCASTp stays pending in the global profile and is not needed for this case.

Read-only central inspection now observes guide Git blob
`a352716afeae49eaa5326188e10b6ffcbe736f6a` and declared latest policy
`policy-v1.5.12`; this checkpoint's workflow still calls `policy-v1.5.10`.
The existing [PeptideMT #61](https://github.com/uibcdf/peptidemt/issues/61)
handoff under [MolSysSuite #201](https://github.com/uibcdf/molsyssuite/issues/201)
owns adoption. Compatibility is not current adoption; no accepted exception or
completed sync is claimed. Follow the current read guide, keep this gap explicit
and use official owner synchronization in its separate workstream. Do not hand
edit generated policy files or move exact scientific qualification bases. The
published branch observed by that rollout is later than the restored base and
has not been merged into the development worktree.

No models, native descriptors, predictions, molecular preparation, GPU,
installation, source change, commit/push, publication or external contact occurs
in this preparation. Exact remote/source snapshots, failed retrievals, original
receipt references, detailed host measurements, relocation and preservation
checks are kept in a new ignored local receipt. Maintained evidence is sanitized.
