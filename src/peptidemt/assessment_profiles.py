"""Data-only native output profiles; these functions never execute the providers."""

from .assessments import (
    AssessmentProfile,
    AssessmentRun,
    AssessmentSet,
    OutputDefinition,
)
from .results import ResultSet

_CANONICAL = "ACDEFGHIKLMNPQRSTVWY"


def macrel_assessment_profile():
    """Describe Macrel 1.6.1 outputs without changing the accepted legacy reader.

    Reusing this definition does not qualify a resource or run its two models.
    """
    outputs = (
        OutputDefinition(
            "amp_score",
            "AMP_probability",
            "Native Macrel AMP classifier output",
            minimum=0,
            maximum=1,
            bindings=(
                {
                    "concept": "AMP",
                    "relation": "native classification within the recorded bundle scope",
                },
            ),
        ),
        OutputDefinition(
            "amp_label", "is_AMP", "Native Macrel AMP label", kind="boolean"
        ),
        OutputDefinition(
            "hemolysis_score",
            "Hemolytic_probability",
            "Native Macrel hemolysis classifier output",
            minimum=0,
            maximum=1,
            bindings=(
                {
                    "concept": "hemolysis",
                    "relation": "native endpoint; retain HemoPI-1 limitations",
                },
            ),
        ),
        OutputDefinition(
            "hemolysis_label",
            "Hemolytic",
            "Native Macrel hemolysis label",
            kind="category",
            allowed_values=("Hemo", "NonHemo"),
        ),
        OutputDefinition(
            "native_category",
            "AMP_family",
            "Native Macrel category, not a universal family concept",
            kind="category",
            allowed_values=("ADP", "ALP", "CDP", "CLP"),
        ),
    )
    return AssessmentProfile(
        "macrel-1.6.1:sequence-view@1",
        outputs,
        sequence_field="Sequence",
        input_contract={
            "alphabet": _CANONICAL,
            "min_length": 1,
            "max_length_exclusive": 100,
            "reject_prefixes": ("M",),
            "allow_explicit_chemistry": False,
        },
        label_checks=(
            {
                "score": "AMP_probability",
                "label": "is_AMP",
                "threshold": 0.5,
                "positive": True,
                "negative": False,
            },
            {
                "score": "Hemolytic_probability",
                "label": "Hemolytic",
                "threshold": 0.5,
                "positive": "Hemo",
                "negative": "NonHemo",
            },
        ),
        details={
            "source": "https://github.com/BigDataBiology/macrel/tree/190462605913844dca74b184869755609fbb20b2",
            "scope": "Receiving definition only; exact bundle qualification stays in provenance. Native values/labels are not calibrated biological probabilities.",
        },
    )


def lightcpp_assessment_profile():
    """Describe the proposed LightCPPgen score --no-anomaly CSV route.

    This is a receiving profile, not model admission or execution authorization.
    """
    return AssessmentProfile(
        "lightcppgen-4834b074:score-no-anomaly@1",
        (
            OutputDefinition(
                "cpp_score",
                "penetration_score",
                "Native LightCPPgen CPP-like classification output",
                numeric_text=True,
                bindings=(
                    {
                        "concept": "CPP",
                        "relation": "sequence classification proxy; not quantitative uptake or cytosolic delivery",
                    },
                ),
            ),
            OutputDefinition(
                "anomaly_score",
                "anomaly_score",
                "Optional native anomaly output, unavailable in this no-anomaly profile",
                numeric_text=True,
                missing_values=(None, ""),
                expected_missing=True,
            ),
        ),
        sequence_field="sequence",
        id_field="id",
        length_field="length",
        length_numeric_text=True,
        input_contract={
            "alphabet": _CANONICAL,
            "min_length": 6,
            "allow_explicit_chemistry": False,
        },
        details={
            "source": "https://github.com/gabribg88/LightCPPgen/tree/4834b0744bb70126e165968bfd110d252eead66a",
            "parameters": {"command": "score", "no_anomaly": True},
            "scope": "Unqualified CPP candidate. No probability range/calibration, biological label or actual model identity is inferred from this profile.",
        },
    )


def perseucpp_assessment_profile():
    """Describe pinned native CPP/conditional-efficiency fields, data-only.

    Technical sequence-view receiving rules are not empirical applicability or
    scientific resource admission. Explicit chemistry remains unassessed.
    """
    return AssessmentProfile(
        "perseucpp-e838b63:cpp-conditional-efficiency@2",
        (
            OutputDefinition(
                "cpp_score",
                "prob_cpp",
                "Native PerseuCPP CPP classifier output",
                numeric_text=True,
                minimum=0,
                maximum=1,
                bindings=(
                    {
                        "concept": "CPP",
                        "relation": "native classification proxy, not calibrated uptake or delivery",
                    },
                ),
            ),
            OutputDefinition(
                "cpp_label",
                "Classification_cpp",
                "Native PerseuCPP CPP label",
                kind="integer",
                numeric_text=True,
                allowed_values=(0, 1),
            ),
            OutputDefinition(
                "uptake_score",
                "prob_eff",
                "Native conditional High/Low efficiency classifier output",
                numeric_text=True,
                minimum=0,
                maximum=1,
                missing_values=(None, ""),
                details={
                    "representation": "Five native C/H/N/O/S elemental-fraction features; not full chemistry or quantitative uptake"
                },
            ),
            OutputDefinition(
                "uptake_label",
                "Classification_eff",
                "Native conditional efficiency category",
                kind="category",
                allowed_values=("High", "Low"),
                missing_values=(None, "", "-"),
            ),
        ),
        version=2,
        sequence_field="seq",
        input_contract={
            "alphabet": _CANONICAL,
            "min_length": 2,
            "allow_explicit_chemistry": False,
        },
        label_checks=(
            {
                "score": "prob_cpp",
                "label": "Classification_cpp",
                "threshold": 0.5,
                "operator": ">=",
                "positive": "1",
                "negative": "0",
            },
            {
                "score": "prob_eff",
                "label": "Classification_eff",
                "threshold": 0.5,
                "operator": ">=",
                "positive": "High",
                "negative": "Low",
            },
        ),
        details={
            "source": "https://github.com/goalmeida05/PERSEU/tree/e838b63fdb8125ac155048e75ef7df00b03e059b",
            "scope": "Native field receiving only. Exact source/artifact/runtime and scientific admission remain in separate evidence; no model executes from this definition.",
            "input_scope": "Conservative technical canonical-view gate, length at least two for native dipeptide calculation; not a scientific training/applicability interval. No global AMP or leading-M policy.",
            "chemistry": "Explicit parent chemistry preserved as unassessed; sequence identity alone is not full chemical identity.",
        },
    )


def import_macrel_assessments(results):
    """Project an existing ResultSet's declared view into common saved assessments.

    No engine runs, original validation and selection remain on ResultSet, and
    this projection supplies no additional molecular or scientific qualification.
    """
    if not isinstance(results, ResultSet):
        raise TypeError("results must be ResultSet")
    profile = macrel_assessment_profile()
    return AssessmentSet(
        results.snapshot_id,
        results.inputs,
        (profile,),
        (
            AssessmentRun(
                results.snapshot_id,
                profile.profile_id,
                results.rows,
                results.provenance,
                views={
                    item.token: {
                        "sequence": item.proposal.sequence,
                        "correspondence": {
                            "basis": "legacy unchanged-sequence contract declaration; not an additional observation"
                        },
                    }
                    for item in results.inputs
                },
                failures=results.failures,
                requested_tokens=tuple(
                    item.token for item in results.inputs if not item.issues
                ),
                details={"source_schema": "peptidemt.results@1"},
            ),
        ),
        details={
            "source_schema": "peptidemt.results@1",
            "original_saved_result": results.to_json(),
        },
    )
