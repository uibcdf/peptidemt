# BaggingCPP eight-candidate CPP pilot results

**2026-11-27. Bounded descriptive pilot completed.** The investigator
directed continuation of the concrete base pilot using D60 LightCPPgen
and D71 PerseuCPP. PerseuCPP ordered angiotensin I above both candidates
with below-control mean fluorescence. LightCPPgen ordered angiotensin I
above one of them and below the other. PerseuCPP assigned its native
CPP category `0` to all eight views. These results describe ordering in
one selected cohort. [Proposal and scope](cpp_baggingcpp_pilot_proposal_2026_11_27.md) ·
[Table 4 source audit](scientific_resources/datasets/baggingcpp-hela.md).

## Assay contrasts

The same eight canonical sequence queries went to each method. The
FITC-labelled specimens and four experimental controls stayed as assay
references. In Table 4, the angiotensin I and cortistatin fragment mean
signals are above those of rows 3 and 6 at both concentrations. The
planned primary reading was 12 µM. The 24 µM readings preserve the
direction and supply a second condition on the same specimens. Each
method supplies one CPP score per sequence view. [Workshop paper,
Table 4 and Appendix A.5](https://openreview.net/attachment?id=teu3GAjqLi&name=pdf).

| Declared contrast | Experimental mean at both concentrations | LightCPPgen CPP score | PerseuCPP CPP score |
| --- | --- | --- | --- |
| Angiotensin I (2) versus immunomodulating peptide (3) | Higher | Higher | Higher |
| Angiotensin I (2) versus antifungal peptide (6) | Higher | Lower | Higher |
| Cortistatin fragment (1) versus immunomodulating peptide (3) | Higher | Higher | Higher |
| Cortistatin fragment (1) versus antifungal peptide (6) | Higher | Lower | Higher |

Directions use the native values before rounding. LightCPPgen assigns row
6 a higher CPP score than either author-detected peptide. Each of the
eight PerseuCPP scores is below its native threshold of 0.5. The efficiency
stage therefore has eight `condition_not_met` fields and zero evaluations.
The order and the native category convey distinct properties of the
same scores. LightCPPgen is interpreted on its continuous native
scale. [Native PerseuCPP scope](perseucpp_experimental_acceptance_2026_11_15.md) ·
[LightCPPgen scope](lightcpp_experimental_acceptance_2026_11_13.md).

The cortistatin fragment carries documented similarity to reference
sequences with negative labels. The principal contrast uses angiotensin I,
for which the inspected source screens found no match. Each pairwise
contrast shares specimens with other pairs. The assay supplies means and
standard deviations, with detection limits and independent replicate
counts unresolved. The cohort was selected by another predictor.
The observed orders support descriptive comparison. Independent
discrimination, biological calibration and cytosolic delivery remain
open. The eight full-precision observations per method, their row
correspondences and raw diagnostics remain in local custody.
[Source exposure and assay limitations](scientific_resources/datasets/baggingcpp-hela.md#source-overlap-screen).

## Execution and receiving

The controller used the preserved 37-file PeptideMT source and
`MolI_dev@3.14` interpreter. Both staged workers matched the received
Sanders interpreter and consumer code. Preflight verified dependency
versions, actual import locations and numerical thread counts. Both
public adapter controls refused an invented artifact at identity checking
with zero loads or evaluations. The three original artifact hashes were
checked before dispatch. The initial model-free lookup referred to an
ArgDigest path with a repeated package directory. The corrected check
matched the preserved dependency and stayed within the same scope.
[Received Sanders runtime](cpp_sanders_pilot_2026_11_26.md#execution-and-receiving).

| Provider | Artifact-file loads | CPP rows | Conditional efficiency rows | Wall time | Peak sampled aggregate RSS |
| --- | ---: | ---: | ---: | ---: | ---: |
| LightCPPgen | 1 | 8 | 0 | 1.83 s | 201.4 MiB |
| PerseuCPP | 2 | 8 | 0 | 2.34 s | 226.1 MiB |
| **Total spent** | **3** | **16** | **0** | | |

The runs used one logical CPU and one numerical thread in sequence, under
the declared 8 GiB host RAM and disk reserves, 2 GiB sampled aggregate RSS
stop, and time, address-space and output ceilings. Both model-free
runtime probes peaked below 180 MiB. Both native calls completed on the
first attempt. The eight unused conditional efficiency slots close
with this pilot. PerseuCPP captured two structured scikit-learn
`InconsistentVersionWarning` records for the preserved 1.4.2 artifacts
in the 1.9.1 runtime. The qualification retains the warnings.

The assessments preserve all source views, original native values,
branch statuses, diagnostics, consumed ledgers and actual attribution.
Fresh engine-free re-reading reproduced both JSON records byte for byte
and derived the contrasts with zero new provider calls or attribution.
The base case is closed. [D73](cpp2vec_experimental_acceptance_2026_11_27.md)
records the subsequent CPP2Vec admission and comparison on the same views.
