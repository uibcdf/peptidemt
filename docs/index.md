(peptidemt-home)=
# PeptideMT

PeptideMT supports reproducible peptide design rounds in MolSysSuite. Start
with your own proposals or saved generation results. Combine assessments,
review candidate evidence, and record a manual choice or apply your own
selection policy. Save the sources and requested actions to verify and
continue the round later.

Configured adapters supply generation, redesign and functional assessment.
The received Macrel, HydrAMP and CPP routes each have their own bundle and use
scope. Saved experimental records and BindingMT pose context can accompany
functional predictions. Each observation retains the evaluated view and
original provenance.

In the {ref}`showcase`, follow a published observation back to its
[MDM2–p53 figure](content/showcase/mdm2_p53_review.md), replay a saved
round or [read the case studies](content/showcase/case_studies.md).
See the {ref}`user-guide` for configuration, inputs and evidence limits.

::::{grid} 1 2 2 3
:gutter: 3

:::{grid-item-card} Getting started
:link: user-quickstart
:link-type: ref
Prepare proposals and select from saved results without running a model.
:::

:::{grid-item-card} Cookbook and tested cases
:link: showcase
:link-type: ref
Find the files, expected results and access requirements for each example.
:::

:::{grid-item-card} Benchmark tutorial
:link: benchmark-report-recipe
:link-type: ref
Compare three invented methods and check which observations they share.
:::

:::{grid-item-card} Macrel
:link: evaluator-macrel
:link-type: ref
Understand the accepted resource, inputs, outputs and operational limits.
:::

:::{grid-item-card} Qualification evidence
:link: macrel-qualification
:link-type: ref
Read what was tested and what remains biologically unestablished.
:::

:::{grid-item-card} HydrAMP results
:link: hydramp-results
:link-type: ref
Preserve generated proposals and compose them with separate assessment.
:::

::::

This is provisional development documentation. No public package release or
hosted documentation deployment is implied. Start with the implemented workflow;
the larger scientific direction remains documented in the repository design guide.

```{toctree}
:maxdepth: 2
:hidden:

content/about/index
content/user/index
content/showcase/index
api/index
content/developer/index
```
