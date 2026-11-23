# Models and tools instructions

Follow [the catalogue instructions](../AGENTS.md). Use this section for models,
predictors, generators, simulation and design methods, and computational
workflows. See the [tools index](README.md) for existing cards.

- Identify the upstream project, versions, checkpoints and related tools.
  Describe the operation, intended scientific question, supported inputs and
  chemistry, outputs and interpretation. A workflow, its internal scorer and a
  standalone provider may have different evidenced boundaries.
- Identify exact source, artifact and runtime conditions when evidence supports
  them. Distinguish code, weights, training data and hosted-service terms.
  Attribute compute requirements to measured or documented evidence and keep
  unsupported assumptions explicit.
- Link datasets by their documented roles, including training, selection,
  evaluation or contextual ancestry when known. Mark exact file reuse,
  processed subsets and unknown fit provenance. Use the shared data card for
  related releases and link to work orders for runtime and scientific status.
- For a new card, copy the structure of a relevant existing card, choose
  supported family and role labels, and update the tools index and applicable
  family views. Preserve the technical source of truth in the corresponding
  qualification or acceptance records.
- Route provider issues to the owner. PeptideMT owns peptide-specific questions,
  orchestration and interpretation. Follow the MolSysSuite ownership map for
  molecular preparation, binding operations and other reusable capabilities.
