"""Authoritative operational diagnostic declarations."""

from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[2]
CATALOG = {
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
    "peptidemt.assessment.execution": {"extra_required": ["stage", "cause_type"]},
    "peptidemt.hydramp.execution": {"extra_required": ["stage", "cause_type"]},
    "peptidemt.hydramp.attribution": {"extra_required": ["cause_type"]},
    "peptidemt.macrel.attribution": {"extra_required": ["cause_type"]},
    "peptidemt.dependency": {"extra_required": ["library"]},
    "peptidemt.macrel.execution": {"extra_required": ["stage", "cause_type"]},
}
