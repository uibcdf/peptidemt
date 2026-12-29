# Literature and resources

[Catalogue](../README.md) · [Reading note instructions](AGENTS.md) ·
[Historical identity map](../provenance.md).

## What can a model tell us about a peptide and its partners?

The [2026-12-28 review of fifteen methods](peptide_model_review_2026_12_28.md)
links each publication to a tool card, a question about its evidence
and the [ModelMT catalogue decision](peptide_model_review_2026_12_28.md#what-has-modelmt-received).
A [reverse search example](peptide_model_review_2026_12_28.md#given-a-peptide-which-proteins-might-bind-it)
shows why a missing protein and an experimental negative are different.

## Which CPP classifiers contribute different evidence?

The [2026-12-27 review](cpp_classifier_comparison_2026_12_27.md) compares 18 additional
classifiers with the scope of PeptideMT's three experimental resources.
It examines modified chemistry, shared benchmarks, the source of negative
labels and the distinction between measured uptake and a CPP prediction.

## Historical reading leads

This index carries forward the reading questions and primary sources from the
November 15 backup. It links tool-specific studies to their resource cards. The
three leads below were listed in the historical reading guide, [GitHub
Discussions #13](https://github.com/uibcdf/peptidemt/discussions/13).

| Reading | Question to ask | Catalogue records |
| --- | --- | --- |
| [LightCPPgen study, 2025](https://www.sciencedirect.com/science/article/pii/S0924857925001669) | How does optimization of a source-defined CPP score relate to experimental delivery evidence? | [LightCPPgen](../tools/lightcpp.md) · [MLCPP2.0 data](../datasets/mlcpp-data.md) |
| [MLCPP2.0 study, 2022](https://doi.org/10.1016/j.jmb.2022.167604) | How were the sets for CPP membership and uptake efficiency constructed? | [MLCPP2.0](../tools/mlcpp.md) · [MLCPP2.0 data](../datasets/mlcpp-data.md) |
| [ELP–EEP study, 2025](https://www.nature.com/articles/s41587-025-02664-2) | Which observations establish endosomal escape or cytosolic delivery under the reported formulation and cargo? | [ELP–EEP](../tools/elp-eep.md) |

Broader reading paths include [learned functional spaces and generative
search](../../literature.md), [functional families and their
data](../../functional_families.md), [CPP guided projects](../../cpp_guided_projects.md)
and the [CPP source survey](../../cpp_resource_survey.md). Keep substantive
follow-up here when it spans resources, or in the owning technical guide when
it describes an exact PeptideMT investigation.
