# Bi-TEAM

[Section index](README.md) · [CPP resources](../README.md#cpp) ·
[Classifier comparison](../literature/cpp_classifier_comparison_2026_12_27.md).

- ID: `bi_team`
- Labels: `family:cpp`, `role:prediction`
- Literature review: 2026-12-27
- Source: [Gu et al. (2026), Advanced Science, online 8 December](https://doi.org/10.1002/advs.79010)

## Scope

The paper studies several tasks on chemically modified biomolecules.
For CPP classification, §2.3.2 follows the [pLM4CPPs](plm4cpp.md) protocol
and reports the same class counts. The paper also studies membrane
permeability and a computational example involving cyclic peptides.
Each experiment has a different endpoint.

## Limitations

In §2.3.3 the authors use their own classifier to evaluate proposals
that it helped produce. They explicitly describe the resulting rate as
internal to the model. Independent measurements of cellular exposure and
binding for the same material are missing from that comparison. Evidence
for other modification tasks cannot establish CPP accuracy on those forms.

## Access, terms and evidence

The [March preprint](https://arxiv.org/abs/2603.01873) is an earlier
version. This review uses the journal article.

Literature candidate. This review covers the published account. The exact
code, weights, runtime, compute requirements, reuse terms and numerical
results remain unverified in PeptideMT.
