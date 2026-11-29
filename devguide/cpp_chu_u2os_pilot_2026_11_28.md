# Chu U2OS five-view CPP pilot

**2026-11-28. Investigator-approved pilot completed.** One CPU batch per
accepted route scored all five nominated views. The native CPP score
followed the experimental fluorescence direction in five of six contrasts
for CPP2Vec, two for PerseuCPP and one for LightCPPgen. This is a
descriptive comparison in one assay context. [Approved proposal](cpp_matched_uptake_review_2026_11_27.md) ·
[Source and overlap review](scientific_resources/datasets/chu-u2os.md).

## Declared comparison

The five queries are the exact canonical cores of D8, J45, R17, R20 and R22
in Chu Table S1. Their conjugates have a shared FITC–β-alanine linker and
were measured in U2OS at 1 µM, 12 hours and 37 °C. Both printed fluorescence
readings from each of R17, R20 and R22 exceed both readings for D8 and J45.
The experiment records relative fluorescence from a fixed-cell assay.
Vehicle wells supply background. The two lower-signal specimens remain
comparators with unassigned CPP classes. The comparison has five specimens
and six dependent contrasts. [Supplementary Table S1](https://www.rsc.org/suppdata/md/c4/c4md00131a/c4md00131a1.pdf).

| Declared contrast | Experimental direction | LightCPPgen | PerseuCPP | CPP2Vec |
| --- | --- | --- | --- | --- |
| R17 versus D8 | Higher | Higher | Lower | Higher |
| R17 versus J45 | Higher | Lower | Higher | Higher |
| R20 versus D8 | Higher | Lower | Lower | Higher |
| R20 versus J45 | Higher | Lower | Higher | Lower |
| R22 versus D8 | Higher | Lower | Lower | Higher |
| R22 versus J45 | Higher | Lower | Lower | Higher |

The comparisons use each method's continuous stored CPP score before
rounding. Each method reverses at least one experimental direction and
there are zero ties or unavailable CPP scores. PerseuCPP returns native
category `0` and `condition_not_met` for its auxiliary field for all five
queries. The category and score ordering are distinct outputs. CPP2Vec
assigns R20 a lower CPP score than J45. The concordance counts apply to
these pairings. The panel was selected from the observed signals and
has limited scaffold provenance. Independent CPP class discrimination,
uptake calibration and general method ranking remain open.

## Execution and replay

The case reused the exact received D60 LightCPPgen refit model with 547
iterations and no anomaly stage, the D71 PerseuCPP CPU route and the
D73 May 2025 CPP2Vec `C=1.0` CPU route. Before dispatch, pinned inputs,
worker identities, dependency imports, artifact digests and identity
refusals passed. Static inspection verified all 63 required keys in
the 446-key CPP2Vec vocabulary without deserialization. Twelve prior
assessment sets had zero exact view matches. [D60](lightcpp_experimental_acceptance_2026_11_13.md) ·
[D71](perseucpp_experimental_acceptance_2026_11_15.md) ·
[D73](cpp2vec_experimental_acceptance_2026_11_27.md).

| Route | Artifact-file loads started | CPP rows completed | Conditional efficiency rows completed | Supervised wall time | Sampled aggregate peak RSS |
| --- | ---: | ---: | ---: | ---: | ---: |
| LightCPPgen | 1 | 5 | 0 | 1.89 s | 201.1 MiB |
| PerseuCPP | 2 | 5 | 0 | 2.50 s | 225.0 MiB |
| CPP2Vec | 2 | 5 | 0 | 2.49 s | 231.1 MiB |

The serial case used one CPU and one numerical thread with the carried
BaggingCPP resource limits. LightCPPgen records its load start and a
completed run without a separate completed-load field. Both other routes
record both loads completed. CPP2Vec returned one native class-probability
batch. PerseuCPP preserved two scikit-learn version warnings. CPP2Vec
preserved its known version warning in untruncated stderr while the
structured warning list was empty. Original warnings, scores and ledgers
remain in local custody.

A fresh, restricted engine-free replay reproduced all three result
documents byte for byte. An initial replay assertion assumed the native
rows retained request order. PerseuCPP returned them in another order.
Replaying by occurrence identifier and stored row index verified every
sequence-to-row mapping, all 18 directions and both native CSV transports.
The replay used zero model calls and zero new attribution. The new case
ledger closed after five artifact loads started and fifteen CPP rows.
Unused conditional efficiency slots were closed with the case. Prior
receipts and ledgers remain available under their original run identities.
