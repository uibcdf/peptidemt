# PerseuCPP: proposed experimental-use scope after modern CPU receiving

Later disposition: **D71 accepts the proposed narrow experimental scope**; read [the acceptance](perseucpp_experimental_acceptance_2026_11_15.md) and [static provenance continuation](perseucpp_provenance_review_2026_11_15.md). Original proposal/alternatives and evidence below retain their pre-acceptance meaning. Original review/technical receipts are unchanged.

Original review status: **review delivered; scientific acceptance proposed, not approved**,
2026-11-15 local date. This is a D70 documentary follow-up, not a new accepted
D-number or inference commission. Capability owner:
[PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
[Source/status record](evidence/perseucpp_scientific_use_review_2026_11_15.json) ·
[Technical qualification](perseucpp_cpu_adapter_2026_11_15.md) ·
[Earlier audit](perseucpp_readiness_2026_11_14.md) ·
[CPP portfolio](cpp_ml_portfolio_review_2026_11_13.md).

## Recommendation and investigator decision

**Recommend experimental acceptance of the exact received native resource for
CPP assessment: classification as supporting evidence, conditional efficiency
as a secondary, unvalidated hypothesis.** Preserve both stages and all native
outputs. Do not use High/Low efficiency as an eligibility gate or optimization
objective. This is a proposed scientific disposition, not an accepted resource
or implemented selector.

The useful question is whether this exact model-native sequence view adds a
candidate hypothesis. It cannot establish that a complete chemical entity
penetrates a particular cell, reaches the cytosol, delivers cargo, binds a target
or is safe. The proposal permits limited exploratory use with disclosed
uncertainty. Published benchmark metrics are not inherited; historical runtime
reconstruction is not a prerequisite.

Adoption would accept a resource/use condition alongside the distinct D60
LightCPPgen acceptance. It would not commission an unspecified campaign or open
evaluation budget. The next case still needs a concrete question, inputs,
interpretation and bounded native-stage ledger. D49 delegates routine execution
and diagnosed retries within that commissioned scope. M1–M8, chemistry contracts,
existing selectors, terms and publication authority remain unchanged.

## Established evidence and exact resource

| Evidence | Established conclusion | Limit |
| --- | --- | --- |
| D65–D67 | Exact source/model bytes, static class references and feature identities received. | Static inspection alone is not executable compatibility or biological validation. |
| D68 | Original scientific functions/models execute on the received Python 3.14 stack. | Four technical controls have no assigned biological truth labels. |
| D69 | Native CSV, explicit occurrence/view maps and saved receiving work without models. | Faithful receiving cannot validate biological meaning. |
| D70 | Public route, identity checks, unique-view ledgers, partial/empty recovery, native agreement and attribution qualified. | Two technical cases on the same four views are not independent scientific studies. |
| Fresh replay | Exact values, conditions, provenance, spent ledgers and attribution survive reading. | No new observation or scientific credit is created. |

The guarded source derives from
[`e838b63`](https://github.com/goalmeida05/PERSEU/tree/e838b63fdb8125ac155048e75ef7df00b03e059b),
with all twelve original function definitions unchanged. D70's corrected private
worker has 37 exact consumer source files: Python 3.14.10, sklearn 1.9.1, NumPy
2.5.4, pandas 3.1.1, SciPy 1.18.1, Biopython 1.88, joblib 1.6.0 and threadpoolctl
3.7.0. The selected original models have SHA-256:

- CPP: `66a5b3623c23bcb7fe09f023994b33853d29959e4f7aab27c1a9d35871c3e1f6`.
- Efficiency: `3aa99f8cb7ca7ad377882268559475f309e91b2fe0937b18307d65629a716135`.

Exact native/consumer/feature digests and runtime/relocation records remain in
D67–D70. This pins a candidate, not a complete training environment, biological
endpoint, license grant or general distribution.

## Newly received final article

The complete final article is now received as 119,437-byte XML from the
[official Europe PMC endpoint](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12462384/fullTextXML),
SHA-256 `d9927b6d401a4c27899e287c0bda06bb11f6c104a239da5993556304bd02fdfd`.
The [published DOI](https://doi.org/10.1093/bioadv/vbaf213) is the primary source.
This improves the earlier indexed/partial reading. The supplementary PDF and
sequence-level dataset/assay records remain unreceived in this review.

The paper's main classifier uses 522 descriptors (§§3.1, 3.2.4); our artifact
requires 546. Efficiency training/test sets contain 140+140 and 40+40 peptides
(§2.1). Table 5 reports efficiency AUC 0.690 versus MLCPP2.0's 0.708, not uniform
superiority. Training incorporates CPPsite/MLCPP lineage and generated negatives.
The authors describe test-sequence exclusion; we have not independently audited
overlap/homology. Counts differ between passages: MLCPP negatives 2170/2184;
CPP1708 negatives 98/96. Atomic descriptors are described as length-normalized,
whereas the native source divides by total atoms. ESM/SVD variants are separate
from our route. Aggregate competitor metrics and unavailable replicates limit
comparative inference (§3.2.4). Feature selection is not established as nested
inside each cross-validation fold.

These are provenance questions, not proof that the artifact is wrong or that
modernization altered its scientific representation. Attribute results to the
**exact received native candidate**. Do not advertise the published 522-feature
model's performance for it, reconcile counts by assumption or silently repair
features. Experimental use can be discussed without resolving every gap first.

The [MLCPP2.0 original paper](https://doi.org/10.1016/j.jmb.2022.167604) discusses
different cell assays and uptake relative to positive controls. This context
does not establish record-level High/Low semantics for the exact efficiency
artifact. Trace label thresholds, controls, cell/cargo/concentration/time and
aggregation before interpreting a category biologically. Native 0.5 is a model
decision threshold, not a physical uptake cutoff; the score has no uptake units.

The following source observations refer to the [original feature functions](https://github.com/goalmeida05/PERSEU/blob/e838b63fdb8125ac155048e75ef7df00b03e059b/PERSEUcpp.py#L559-L725) and received D67–D70 model metadata.

## Representation and interpretation

| Native observation | Scientific consequence | Proposed treatment |
| --- | --- | --- |
| CPP requires 546 ordered columns. | Feature identity is received; published-variant identity is incomplete. | Retain exact native features; no imported benchmark guarantee. |
| Both native feature functions start dipeptide updates at index 19; the literal header starts them at 25. | Some named columns mix contributions. Matching model/source names does not validate the advertised physical quantity. | Preserve trained conventions. A repaired route is a separate candidate and may require training. |
| Efficiency uses only `normnC`, `normnH`, `normnN`, `normnO`, `normnS`. | At fixed canonical composition and length it cannot distinguish sequence order through this view. | Auxiliary composition-based hypothesis, not a general uptake/design objective. |
| Atom counts use linear-peptide water loss and divide by total atoms. | They are provider features, not verified composition of the complete experimental entity. | No implied terminal-state, topology or complete-chemistry validation. |
| Charge features use pH 7.0; the model has no cell/cargo/assay input. | Supplied PeptideMT context does not condition native inference. | Preserve unused context and leave other endpoints unassessed. |
| Native scores/labels use class output and inclusive 0.5 rules. | No calibrated biological probability or epistemic uncertainty is established. | Preserve numbers/categories without a new biological cutoff or consensus score. |

The composition/order limitation is inferred from pinned formulas and received
feature names, **not a new permutation experiment**. If two same-composition,
same-length canonical permutations both reach efficiency, they receive the same
efficiency representation. Their CPP scores/first-stage eligibility may differ.
This does not imply that biology ignores order, or that the features contain no
length information: terminal water correction depends on length.

Faithful native scoring is useful. It is insufficient to explain a score change
as a causal improvement in charge distribution or uptake. Mechanistic feature
interpretations need correspondence between actual calculations and physical
meaning, not just literal labels or an importance plot.

## Proposed use matrix

| Use | Recommendation | Remaining condition |
| --- | --- | --- |
| Save/read and inspect technical output | Already received under D69–D70. | Preserve source/worker identities, correspondence, failures and ledgers. |
| Add a method-specific CPP hypothesis | **Propose experimental acceptance.** | Investigator disposition and a declared bounded scientific case. |
| Compare CPP scores within the same exact method | Exploratory ordering may support a case-specific discussion; no default ranking policy is adopted. | Fixed view/runtime and no inference that higher score guarantees improved cellular behavior. |
| Retain conditional efficiency | **Propose auxiliary hypothesis status.** | Original score/category, condition and limitations explicit; no gate or validated-uptake claim. |
| Select/optimize primarily by efficiency | Do not recommend now. | Endpoint/label provenance and a separately reviewed discriminating scientific question. |
| Interpret negative-CPP missing efficiency as Low | Unsupported. | Preserve `condition_not_met`; that view has no efficiency prediction. |
| Infer quantitative uptake, cytosolic delivery, passive permeability, affinity, safety or cargo performance | Unsupported. | Relevant measured endpoint or separately reviewed method. |
| Claim complete-chemistry prediction | Unsupported by the current input profile. | MolSysMT-owned compatible views/maps and explicit scientific interpretation; never erase parent chemistry. |
| Average/vote with LightCPP or other tools | No consensus/selection policy accepted. | Endpoint, overlap, dependence and purpose-specific review; common output keys do not calibrate scores. |

The native operation loads both artifacts and evaluates efficiency for its CPP
positives. Different **scientific uses** do not disable a stage or change the
adapter/thresholds. Future budgets must count both loads, each unique CPP row
and the actual conditional efficiency subset. Duplicate occurrences are distinct
records, not independent model observations.

A paired-provider study is not automatically ready because both factories exist.
LightCPP's frozen D62/D63 controller/worker pair and later changed consumer
sources retain separate receiving identities. Do not point a new controller at
an old worker and assume compatibility; preserve the exact qualified pair or
receive a matching candidate for the actual next case.

## Runtime, chemistry and access boundaries

D70's corrected worker records 204 sklearn artifact-version warnings. Official
[persistence guidance](https://scikit-learn.org/stable/model_persistence.html#security-maintainability-limitations)
does not support cross-version loading. Our finite success compares routes on
the same modern stack, not historical training inference. A historical comparison
can answer a concrete later discrepancy question; it is not an automatic veto
or prerequisite here. No warning is suppressed or model/environment changed.

The uppercase/canonical/minimum-two gate is technical, not a validated biological
length/chemistry domain. Preserve termini, chirality, modifications, cargo and
unknowns. The current profile leaves explicit unsupported chemistry unassessed;
do not remove chemistry to pass. Later sequence proxies need explicit
MolSysMT-owned correspondence and scientific scope. This keeps providers useful
without pretending their sequence-only predictions assess all chemistry.

The earlier pinned-tree audit did not establish separate code/model/data grants.
The article's open-access license is not a standalone repository/weight grant.
Read-only access and previously authorized local receiving are facts;
redistribution remains unresolved. This proposal authorizes no external issue,
author contact, public fork, model distribution or release.

## Alternatives and prospective evidence

| Choice | Benefit | Cost/limitation | Recommendation |
| --- | --- | --- | --- |
| A. CPP supporting evidence; efficiency auxiliary | Uses the demonstrated modern route while preserving unequal evidence strength and provenance gaps. | Requires explicit uncertainty; biological utility remains unmeasured. | **Preferred proposal.** |
| B. Both outputs as equally qualified design objectives | Broad numerical outputs available immediately. | Endpoint/variant attribution and restricted efficiency representation do not justify stronger claims. | Do not recommend. |
| C. Technical status only for now | Defers scientific use pending provenance clarification. | Delays a potentially useful hypothesis source despite an executable route. | Reasonable if the investigator declines experimental use under these uncertainties. |

New scientific evidence should answer a **new question**, not repeat the four
technical controls. Before selecting any panel, declare cell/assay/chemistry
endpoint, documented positives and genuine negatives, split/source dates,
training overlap and related-sequence policy. Unknown overlap stays unknown.
Retain all occurrences, unique supported views, failures, conditional subsets
and assay strata. Familiar small panels can check plausibility, not independent
generalization.

A later fixed classification panel could ask whether this candidate adds useful
discrimination beyond a declared simple baseline and accepted LightCPP resource.
Report class imbalance, native confusion counts, discrimination and uncertainty
at prespecified interpretation choices; do not choose thresholds/panels after
seeing outcomes. Efficiency evaluation must match the actual experimental
High/Low definition and retain first-stage omissions in its denominator.
Agreement between predictors is not validation. Panel, size, metrics and runs
remain **unselected and uncommissioned**.

Useful progress now is a static provenance worksheet mapping the artifacts and
feature identities to the final study/SI and tracing efficiency labels. This
needs no new model campaign. Historical equivalence, calibration, training and a
universal assessment framework are not necessary preliminary deliverables for
the narrow proposed experimental disposition.

## Owner questions and preserved state

Prepared upstream questions concern the root artifact's relationship to the
522-feature variant; training source/version/order; intended dipeptide/header
and atomic-normalization conventions; efficiency label/assay mapping; and
separate code/model/data terms. These refine existing audit questions. They
remain local under PeptideMT #33; upstream publication needs explicit external
authority. No exhaustive upstream issue-absence claim is made.

All scientific dispositions remain recommendations. D60/D70, D35–D36/M1–M8,
accepted AMP/HydrAMP work, molecular chemistry and MolSysMT/BindingMT owner waits
remain unchanged. OpenCASTp/global-profile work stays separate. No new code/API,
environment, model load, native feature vector, prediction, training, GPU,
scientific cohort, commit/push or public post occurs. The private receipt retains
paper/source/issue snapshots, earlier receipt identities, host observations,
original documentation bytes and documentation-only checks. Historical receipts
are not rewritten.
