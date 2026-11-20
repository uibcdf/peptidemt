# Common assessment receiving contract: AMP and CPP as first cases

Status: **semantic contract accepted under D54; additive source/artificial implementation
received**, 2026-11-12 local date. Owner: [PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
[Family-extensible scope](functional_families.md#family-extensible-receiving) ·
[CPP readiness](cpp_lightcpp_readiness_2026_11_12.md) ·
[proposal record](evidence/common_assessment_receiving_proposal_2026_11_12.json).

## D54 disposition — 2026-11-12

The investigator explicitly approves proceeding after this concrete proposal.
The [authorization](evidence/common_assessment_receiving_authorization_2026_11_12.json) binds its original SHA-256;
original bytes are preserved before this maintained status update. The
[implementation and synthetic evidence](common_assessment_receiving_implementation_2026_11_12.md)
now deliver the scoped data-only work. Recommendation/commissioning language below
records the original proposal phase; D54 supersedes its implementation hold only
within that scope. No real CPP model, new scientific selector or later six-call
profile is approved.

## Purpose, authority and recommendation

The investigator directs continuing after reaffirming that AMP and CPP are trial
families and PeptideMT must accommodate any peptide functional family. Specify
the smallest common receiving contract using those cases, without changing
accepted AMP behavior or installing/executing a new provider. Scientific scope
extensibility is accepted; the contract below remains a design proposal.

Recommend **one shared assessment representation with explicit output definitions
and provider profiles**, plus purpose-specific interpretation. Keep the original
native output available alongside its interpreted views. A family does not own a
parallel persistence framework; a provider does not define the function catalogue.
Initially support detached scalar/categorical outputs sufficient for these cases.
Richer payloads may retain owner artifact references without pretending that the
first reader interprets every future scientific format.

This receives evaluations. It does not introduce a universal peptide fitness,
function ontology, plugin system, experiment database or workflow scheduler.
Generation/redesign can later consume attributed assessments under their own
reviewed contracts; receiving alone supplies neither feedback nor optimization.

## Minimum scientific information

These are semantic obligations, not required Python classes or final field names.
Unknown information must be distinguishable from an omitted required field and
from an explicitly supplied value. References can avoid copying large artifacts.

| Part | Minimum obligation | Keep separate |
| --- | --- | --- |
| Input occurrences and evaluated subjects | Preserve original order/IDs, duplicates and the submitted subject/view. Retain the original versus effective sequence/molecular view and any declared correspondence or transformation. | Run-local occurrence identity, sequence equality and chemical identity are different. |
| Operation and source | Identify provider/method, access route, actual source/artifact/runtime identities when known, parameters, evidence role and original outputs. Retain failures and observed execution facts without inventing telemetry. | Imported results and controlled fixtures do not become executed or qualified evidence. |
| Output definition | Give each interpretable output an unambiguous definition/reference, native field mapping, value kind/scale, unit contract where applicable and context/unknowns. Preserve its association with the actual evaluated view. | A native name or acronym is not a universal family identifier. |
| Native values | Retain original fields, labels, numerical values/precision and original text/dtype when observable. Additional unmapped fields survive. | Missing, false, zero, an empty collection and an invalid value are distinct. |
| Receiving checks and applicability | Preserve structural/identity/field-validation findings and reasons, with provider/profile identity. Record known, doubtful or unknown domain/context support with its evidence. | Readability, successful execution, interpretable output, empirical applicability and scientific acceptance are independent claims. |
| Function/requirement associations | State which defined function or requested property an output addresses, on what basis and with which limitations. Allow absent or unresolved mappings. | Direct family evidence, a proxy and a campaign objective are not interchangeable. |

Definitions should be reusable references within a snapshot/profile rather than
repeated free prose on every number. A profile/version or detached definition
must make old interpretation reproducible. Changing an association or requirement
does not rewrite a saved native value. Reading saved results must not execute
arbitrary profile code or silently fetch a missing definition.

A reader can retain structurally valid evidence whose scientific profile is
unavailable or unknown. It must say which checks/mappings it cannot reconstruct;
it cannot certify them from a stored `valid` flag. Unsupported common-format
versions and malformed common records require an explicit refusal while retaining
the original source separately. Exact format/version rules remain to agree.

## Three responsibilities within that contract

**Common receiving** preserves detached inputs, native evidence, mappings and
per-output findings; verifies reference/occurrence integrity; and saves/replays
supported records without engines or network. It supplies no mandatory AMP,
hemolysis or CPP columns, canonical alphabet, protein target, leading-M rule,
universal length limit, range of zero to one, activity cutoff or selection policy.

**Provider profiles** declare the actual source-to-output mapping, preprocessing,
native types, feature/model identity, relevant consistency checks and failure
signals. Some checks concern one field; others affect a row or whole operation.
Retain the smallest scope the evidence supports. A profile can report empirical
limitations, but a native syntax check alone cannot establish them. Engine-specific
invocation and heavy imports remain outside the saved-data reader.

**Function and plan interpretation** binds these outputs to defined requirements
and context. A scientific question can request promote/avoid/characterize roles,
without making the model score's preferred direction intrinsic to every use.
Thresholds, tradeoffs, ranking and eligibility for a particular next action belong
to its declared policy. No selection result adds biological evidence by itself.

These distinctions implement the existing
[D27-D32 meanings](evaluation_and_selection.md#1-alternatives-and-accepted-conceptual-separation),
not three compulsory public objects or a fixed pipeline.

## Concrete AMP and CPP mappings

| Case | Native receiving and checks | Function/decision limits |
| --- | --- | --- |
| Existing Macrel AMP | Preserve `Sequence`, `AMP_probability`, `is_AMP`, `Hemolytic_probability`, `Hemolytic`, `AMP_family` and extra columns. Its profile retains the existing strict `>0.5` label rules, native probability ranges and accepted input constraints. | AMP score and hemolysis score are separate attributed outputs. `AMP_family` stays a native category, not the universal functional-family catalogue. Its `ADP` code must not be confused with another resource's antidiabetic label. |
| Proposed LightCPPgen CPP | Preserve `id`, `sequence`, `length`, `penetration_score`, `anomaly_score` and original CSV/process evidence. Explicitly map occurrence IDs. In the proposed `--no-anomaly` profile the blank anomaly field is unavailable. Preserve input cleaning/type/feature/failure issues. | CPP-like classification is not quantitative uptake, endosomal escape or cytosolic delivery. No hard label, calibration, biological cutoff or forced AMP/hemolysis fields are added. The actual model/objective/runtime remain unreceived. |
| Same peptide assessed by both | Keep two provider-attributed assessments linked to their actual views/context, including distinct unsupported outcomes. | Shared subject does not establish comparable scales, independent confirmation or a calibrated joint CPP+AMP probability. |
| Future family without a provider | A problem can name a provisional function and retain its definition/requirement. Record the coverage gap without creating an evaluation value. | Model availability does not redefine the scientific intent. A new family alone does not commission its inference. |

These mappings use code/source inspection and existing maintained evidence, not
new predictions: local PeptideMT
[`359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e`](https://github.com/uibcdf/peptidemt/tree/359b778293a6dfcc9ef3f8f8e85a5ee038f63d0e)
([inputs](../src/peptidemt/inputs.py), [results](../src/peptidemt/results.py),
[selection](../src/peptidemt/selection.py)); native LightCPPgen
[`4834b074`](https://github.com/gabribg88/LightCPPgen/tree/4834b0744bb70126e165968bfd110d252eead66a)
with its [retained readiness evidence](evidence/cpp_lightcpp_readiness_2026_11_12.json).

## Missing and partial results

Recommend separating operation-level failure, field-level validity, applicability,
resource qualification and action-specific eligibility. Do not combine them into
one universal candidate `eligible` or confidence grade. The exact representation
and diagnostic vocabulary are not frozen here.

For example, if an invented Macrel-like fixture has a valid AMP score but lacks
hemolysis, common receiving preserves the AMP output and reports missing hemolysis.
The existing AMP-first/hemolysis-first selectors still require both scores and
retain their original exclusions. Another future action might request additional
evidence or use a separately justified policy; the receiver does not choose it.
A source/model/identity failure affecting the whole operation cannot be confined
artificially to one otherwise plausible number.

Similarly, a genuine CPP score of zero is not the same evidence as the upstream
unsupported-type branch that prints a message and returns zero. The worker/profile
must retain that cause. A missing anomaly score is not negative anomaly evidence.
Nonfinite/malformed values remain raw anomalies where representable, not valid
scientific scalars or invented numerical replacements.

## Representation, quantities and ecosystem boundaries

A value applies to the view the provider actually saw. A sequence projection from
a modified peptide must retain the known omitted chemistry and mapping; this
neither vetoes a useful partial prediction nor qualifies the complete molecule.
Unknown chemistry remains unknown. MolSysMT owns molecular parsing, chemistry,
identity/conversion and general descriptors. This contract invents no chemical
equivalence, new projection algorithm or universal sequence alphabet.

For future physical quantities, retain explicit source value/unit/meaning and
use the owner's PyUnitWizard interchange/conversion contract at the actual
boundary. The first two scoring profiles are unitless; they introduce no new
quantity codec or mandatory quantity dependency. Do not interpret every float
as a probability, energy, concentration or dimensionless physical measurement.

Reuse PeptideMT's bounded detached-data/JSON machinery where compatible, without
turning it into generic project storage. Recorda/Ackredit and workflow/claim owners
retain their own responsibilities. Optional execution uses DepDigest/SMonitor at
the selected route; absence of an engine cannot prevent saved-result replay.
No new sibling contract is imposed by this PeptideMT proposal.

## Compatibility and proposed data-only review controls

Recommend an additive common route, with any shared internal reuse chosen during
implementation review. Keep `peptidemt.results@1`, its reader, `ResultSet.outcomes`
and both accepted selectors unchanged. A future explicit import/projection can
link legacy native fields and provenance to common assessments; it must not
retroactively change historical validation, eligibility or acceptance. Do not
require resaving old receipts or rerunning Macrel/HydrAMP. Public names, exact
schema/version and migration details remain open.

The following are proposed controls, not executed tests or biological results:

| Controlled case | Required observation |
| --- | --- |
| Invented AMP record with both native heads | Preserve each value, native labels/categories and the existing profile-specific checks. |
| Invented CPP record with blank anomaly | Keep the score; anomaly stays unavailable; no AMP/hemolysis values are manufactured. |
| Both profiles on one occurrence | Distinct provider/output/context references survive; no average or joint probability appears. |
| Partial AMP row | Available AMP evidence survives; missing hemolysis remains visible; old selectors still refuse it under their existing contract. |
| Genuine zero and explicit unsupported execution | Distinct outcomes even if the raw numeric field is the same. |
| Repeated inputs, reordered/duplicate/unknown output IDs | Preserve occurrences and raw rows; never join by sequence or silently deduplicate. |
| Invalid text/nonfinite score or missing definition | Retain raw evidence and scoped findings; do not fabricate a valid interpretation. |
| New invented function with an arbitrary negative-valued test index | Represent through definitions/profile data without adding AMP/CPP fields or a global probability range. This index has no biological meaning. |
| Unsupported/modified input or declared changed view | Preserve source and effective view, explicit limits and failures; no silent normalization/equivalence claim. |
| Saved read with engines absent | Preserve supported values/identities/definitions and recompute available checks; no installation, model load, provider call or automatic profile download. |

Any later concrete fixture containing numbers must be marked invented and
non-scientific. A third synthetic function tests extensibility without acquiring
another model, naming a new scientific family commission or claiming a benchmark.
These controls need no weights, scientific campaign or new environment.

## Next review and commissioning boundary

Review the common semantic obligations, provider/output separation and additive
compatibility recommendation before selecting the public API. The immediate
implementation proposal would cover detached receiving, two artificial profiles,
extensibility/refusal controls and faithful replay only. Scientific interpretations
and acceptance criteria still require agreement under
[D14](design_methodology.md#progression-and-review); this document commissions no
code, live CPP scoring or new selector. The older proposed six-prediction CPP
comparison remains a separate unapproved later profile/execution step.
