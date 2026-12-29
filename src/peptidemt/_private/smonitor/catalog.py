"""Authoritative operational diagnostic declarations."""

from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[2]
CATALOG = {
    "AssessmentCompositionMismatchError": {
        "code": "PEP-ERR-DATA-002",
        "source": "peptidemt.assessment.verification",
        "category": "data",
        "level": "ERROR",
    },
    "AssessmentPoolMismatchError": {
        "code": "PEP-ERR-DATA-001",
        "source": "peptidemt.assessment.composition",
        "category": "data",
        "level": "ERROR",
    },
    "AssessmentFailureWarning": {
        "code": "PEP-WARN-RUN-003",
        "source": "peptidemt.assessment.execution",
        "category": "execution",
        "level": "WARNING",
    },
    "HydrAMPFailureWarning": {
        "code": "PEP-WARN-RUN-002",
        "source": "peptidemt.hydramp.execution",
        "category": "execution",
        "level": "WARNING",
    },
    "HydrAMPAttributionWarning": {
        "code": "PEP-WARN-ATTR-002",
        "source": "peptidemt.hydramp.attribution",
        "category": "attribution",
        "level": "WARNING",
    },
    "AttributionWarning": {
        "code": "PEP-WARN-ATTR-001",
        "source": "peptidemt.macrel.attribution",
        "category": "attribution",
        "level": "WARNING",
    },
    "RequiredDependencyError": {
        "code": "PEP-ERR-DEP-001",
        "source": "peptidemt.dependency",
        "category": "dependency",
        "level": "ERROR",
    },
    "MacrelFailureWarning": {
        "code": "PEP-WARN-RUN-001",
        "source": "peptidemt.macrel.execution",
        "category": "execution",
        "level": "WARNING",
    },
}
CODES = {
    "PEP-ERR-DATA-002": {
        "user_message": "The saved assessment differs from the reproduced composition ({location}).",
        "user_hint": "Check the original sources, run order, snapshot ID and saved representation.",
    },
    "PEP-ERR-DATA-001": {
        "user_message": (
            "Assessment sources have different ordered candidate pools. "
            "Source {source_number} first differs from source 1 at {token} ({differences}). "
            "Input counts are {actual_count} in source {source_number} and {reference_count} in source 1."
        ),
        "user_hint": "Check the original records and their order before combining runs.",
    },
    "PEP-WARN-RUN-003": {
        "user_message": "Assessment failed at {stage} ({cause_type}).",
        "user_hint": "Inspect the preserved run; no fallback or retry was attempted.",
    },
    "PEP-WARN-RUN-002": {
        "user_message": "HydrAMP generation failed at '{stage}' ({cause_type}).",
        "user_hint": "Inspect receipt provenance; no scores were invented and no retry was attempted.",
    },
    "PEP-WARN-ATTR-002": {
        "user_message": "Optional HydrAMP attribution failed ({cause_type}).",
        "user_hint": "Completed results and offline bibliography are preserved.",
    },
    "PEP-WARN-ATTR-001": {
        "user_message": "Optional scientific attribution failed ({cause_type}).",
        "user_hint": "Completed results and offline bibliography are preserved; Ackredit >=0.9.0 is required for portable capture.",
    },
    "PEP-ERR-DEP-001": {
        "user_message": "Selected route requires '{library}'.",
        "user_hint": "Consult the recorded dependency installation guidance.",
    },
    "PEP-WARN-RUN-001": {
        "user_message": "Macrel assessment failed at '{stage}' ({cause_type}).",
        "user_hint": "Inspect result provenance; no scores were invented or retried.",
    },
}
SIGNALS = {
    "peptidemt.assessment.verification": {"extra_required": ["location"]},
    "peptidemt.assessment.composition": {
        "extra_required": [
            "source_number",
            "token",
            "differences",
            "actual_count",
            "reference_count",
        ]
    },
    "peptidemt.assessment.execution": {"extra_required": ["stage", "cause_type"]},
    "peptidemt.hydramp.execution": {"extra_required": ["stage", "cause_type"]},
    "peptidemt.hydramp.attribution": {"extra_required": ["cause_type"]},
    "peptidemt.macrel.attribution": {"extra_required": ["cause_type"]},
    "peptidemt.dependency": {"extra_required": ["library"]},
    "peptidemt.macrel.execution": {"extra_required": ["stage", "cause_type"]},
}
