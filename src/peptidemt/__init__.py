"""Peptide design and attributable functional evaluation."""

from ._analogue_receiving import (
    AnalogueLink,
    AnalogueParentOutcome,
    HydrAMPAnalogueReceipt,
    analogue_input_issues,
)
from ._hydramp_receiving import HydrAMPReceipt
from .assessment_profiles import (
    import_macrel_assessments,
    lightcpp_assessment_profile,
    macrel_assessment_profile,
    perseucpp_assessment_profile,
)
from .assessments import (
    AssessmentProfile,
    AssessmentRun,
    AssessmentSet,
    AssessmentValue,
    OutputDefinition,
    compose_assessments,
    verify_assessment_composition,
)
from .design_round import (
    prepare_manual_round,
    prepare_round,
    review_assessments,
    review_round,
    verify_round,
)
from .design_selection import SelectionReport, select_assessments
from .inputs import (
    InputRecord,
    SequenceRecord,
    parse_fasta,
    prepare_sequences,
    read_fasta,
)
from .lightcpp_receiving import import_lightcpp_assessments
from .perseucpp_receiving import import_perseucpp_assessments, perseucpp_method
from .results import Outcome, Provenance, ProviderRow, ResultSet
from .round_redesign import (
    bind_round_redesign,
    receive_round_redesign_batch,
    redesign_round_action,
    verify_round_redesign,
)
from .selection import Selection, select

__all__ = [
    "AssessmentAdapter",
    "AssessmentExecution",
    "AssessmentMethod",
    "AssessmentRequest",
    "assess",
    "AssessmentLimits",
    "PythonAssessmentExecution",
    "PerseuCPPBundle",
    "CPP2VecBundle",
    "cpp2vec_method",
    "LightCPPBundle",
    "lightcpp_method",
    "AssessmentProfile",
    "AssessmentRun",
    "AssessmentSet",
    "AssessmentValue",
    "OutputDefinition",
    "compose_assessments",
    "verify_assessment_composition",
    "import_perseucpp_assessments",
    "perseucpp_assessment_profile",
    "perseucpp_method",
    "import_lightcpp_assessments",
    "import_macrel_assessments",
    "lightcpp_assessment_profile",
    "macrel_assessment_profile",
    "AnalogueLink",
    "AnalogueParentOutcome",
    "HydrAMPAnalogueReceipt",
    "analogue_input_issues",
    "HydrAMPReceipt",
    "InputRecord",
    "SequenceRecord",
    "parse_fasta",
    "prepare_sequences",
    "read_fasta",
    "Outcome",
    "Provenance",
    "ProviderRow",
    "ResultSet",
    "Selection",
    "select",
    "SelectionReport",
    "select_assessments",
    "prepare_round",
    "prepare_manual_round",
    "verify_round",
    "review_assessments",
    "PoseObservation",
    "review_candidate_evidence",
    "review_round",
    "assess_round_action",
    "verify_round_assessment",
    "reuse_round_assessment",
    "reuse_round_assessments",
    "redesign_round_action",
    "bind_round_redesign",
    "verify_round_redesign",
    "receive_round_redesign_batch",
    "bind_round_docking",
    "import_round_docking_assessment",
    "import_round_docking_assessments",
    "reuse_round_docking_assessment",
    "verify_round_docking",
    "MacrelLimits",
    "assess_macrel",
    "HydrAMPBundle",
    "HydrAMPLimits",
    "generate_hydramp",
    "HydrAMPAnalogueBundle",
    "redesign_hydramp",
]


def __getattr__(name):
    if name in ("PoseObservation", "review_candidate_evidence"):
        from . import evidence_review

        return getattr(evidence_review, name)
    if name in (
        "bind_round_docking",
        "import_round_docking_assessment",
        "import_round_docking_assessments",
        "reuse_round_docking_assessment",
        "verify_round_docking",
    ):
        from . import round_docking

        return getattr(round_docking, name)
    if name in (
        "assess_round_action",
        "verify_round_assessment",
        "reuse_round_assessment",
        "reuse_round_assessments",
    ):
        from . import round_assessment

        return getattr(round_assessment, name)
    if name in (
        "AssessmentAdapter",
        "AssessmentExecution",
        "AssessmentMethod",
        "AssessmentRequest",
        "assess",
    ):
        from . import assessment_methods

        return getattr(assessment_methods, name)
    if name in (
        "AssessmentLimits",
        "PythonAssessmentExecution",
        "LightCPPBundle",
        "lightcpp_method",
    ):
        from . import lightcpp

        return getattr(lightcpp, name)
    if name == "PerseuCPPBundle":
        from .perseucpp import PerseuCPPBundle

        return PerseuCPPBundle
    if name in ("CPP2VecBundle", "cpp2vec_method"):
        from . import cpp2vec

        return getattr(cpp2vec, name)
    # Core imports and saved replay do not even initialize the optional route.
    if name in ("MacrelLimits", "assess_macrel"):
        from .macrel import MacrelLimits, assess_macrel

        return {"MacrelLimits": MacrelLimits, "assess_macrel": assess_macrel}[name]
    if name in ("HydrAMPBundle", "HydrAMPLimits", "generate_hydramp"):
        from .hydramp import HydrAMPBundle, HydrAMPLimits, generate_hydramp

        return {
            "HydrAMPBundle": HydrAMPBundle,
            "HydrAMPLimits": HydrAMPLimits,
            "generate_hydramp": generate_hydramp,
        }[name]
    if name in ("HydrAMPAnalogueBundle", "redesign_hydramp"):
        from .analogue import HydrAMPAnalogueBundle, redesign_hydramp

        return {
            "HydrAMPAnalogueBundle": HydrAMPAnalogueBundle,
            "redesign_hydramp": redesign_hydramp,
        }[name]
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
