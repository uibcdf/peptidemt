"""Explicit LightCPPgen CPU adapter; no native engine imported in the host."""

import json
import os
import sys
import tempfile
from dataclasses import asdict, dataclass
from pathlib import Path

from ._assessment_process import worker_diagnostics as _worker_diagnostics
from ._data import decode, encode, freeze, mapping, nonempty_text
from ._hydramp_process import source_manifest, supervise
from .assessment_methods import AssessmentMethod
from .assessment_profiles import lightcpp_assessment_profile
from .hydramp import HydrAMPLimits, _digest_text, _manifest
from .lightcpp_receiving import import_lightcpp_assessments
from .results import Provenance


@dataclass(frozen=True)
class AssessmentLimits(HydrAMPLimits):
    """Reuse existing validated process bounds; add inference/input/CPU ceilings.

    These are caller-supplied limits, not model-execution authority. Aggregate RSS
    is sampled over supervisor and descendants. Virtual memory is separate.
    """

    max_input_bytes: int = 1024 * 1024
    max_model_evaluations: int = 1
    cpu_seconds: int = 60

    def __post_init__(self):
        super().__post_init__()
        for name in ("max_input_bytes", "max_model_evaluations", "cpu_seconds"):
            if type(getattr(self, name)) is not int or getattr(self, name) < 1:
                raise ValueError(f"{name} must be a positive integer")


@dataclass(frozen=True)
class PythonAssessmentExecution:
    """Explicit installed-worker interpreter and bounded Linux CPU execution."""

    worker_python: str
    limits: AssessmentLimits

    def __post_init__(self):
        nonempty_text(self.worker_python, "worker_python")
        if not Path(self.worker_python).is_absolute():
            raise ValueError("worker_python must be absolute")
        if not isinstance(self.limits, AssessmentLimits):
            raise TypeError("limits must be AssessmentLimits")

    def describe(self):
        return mapping(
            {
                "route": "installed-python/linux-cpu",
                "worker_python": self.worker_python,
                "limits": asdict(self.limits),
            }
        )


@dataclass(frozen=True)
class LightCPPBundle:
    """Local source/model locators plus exact identities; construction is data-only.

    User-supplied resources are not certified by constructing this object. The
    selected protocol is native refit/547/twenty-feature score without anomaly.
    No acquisition, training or implicit source/model export occurs.
    """

    source_root: str
    source_sha256: object
    model_path: str
    model_sha256: str
    expected_versions: object
    source_commit: str
    python_version: str
    use_reference: str

    def __post_init__(self):
        for name in (
            "source_root",
            "model_path",
            "source_commit",
            "python_version",
            "use_reference",
        ):
            nonempty_text(getattr(self, name), name)
        if not all(
            Path(getattr(self, name)).is_absolute()
            for name in ("source_root", "model_path")
        ):
            raise ValueError("Source/model locators must be absolute")
        object.__setattr__(self, "source_sha256", _manifest(self.source_sha256))
        required = {
            "src/optimization.py",
            "scripts/lightcppgen_optimizer.py",
            "data/PAAC.txt",
            "data/Grantham.txt",
        }
        if not required <= set(self.source_sha256):
            raise ValueError(
                "Source manifest must cover CLI, native features and both tables"
            )
        _digest_text(self.model_sha256)
        versions = mapping(self.expected_versions)
        if not {
            "lightgbm",
            "numpy",
            "pandas",
            "scipy",
            "scikit-learn",
            "biopython",
            "peptides",
        } <= set(versions):
            raise ValueError("Exact selected runtime distribution versions required")
        for value in versions.values():
            nonempty_text(value, "distribution version")
        object.__setattr__(self, "expected_versions", versions)

    def describe(self):
        return {
            "source_sha256": self.source_sha256,
            "model_sha256": self.model_sha256,
            "source_commit": self.source_commit,
            "expected_versions": self.expected_versions,
            "python_version": self.python_version,
            "use_reference": self.use_reference,
            "selection": "refit_model",
            "num_iteration": 547,
            "no_anomaly": True,
        }


def lightcpp_method(bundle):
    """Configure scoring with explicit artifacts; never import or load a model."""
    if not isinstance(bundle, LightCPPBundle):
        raise TypeError("bundle must be LightCPPBundle")
    return AssessmentMethod(
        "lightcppgen:score-no-anomaly",
        "LightCPPgen",
        lightcpp_assessment_profile(),
        _LightCPPAdapter(bundle),
        adapter_id="peptidemt.lightcpp@1",
        configuration=bundle.describe(),
        capabilities={
            "task": "binary-classification-score",
            "context_inputs": (),
            "batch_policy": "native ordered scalar sequence calls",
            "qualification": "caller-declared",
            "outputs": ("cpp_score", "anomaly_score"),
            "anomaly_available": False,
        },
    )


def _execute_worker(request, execution, bundle):
    limits = execution.limits
    with tempfile.TemporaryDirectory(
        prefix="peptidemt-lightcpp-", dir=limits.temporary_root
    ) as name:
        directory = Path(name)
        packet = {
            "schema": "peptidemt.lightcpp_request@1",
            "parent_pid": os.getpid(),
            "bundle": {
                **bundle.describe(),
                "source_root": bundle.source_root,
                "model_path": bundle.model_path,
            },
            "limits": asdict(limits),
            "consumer_source_sha256": source_manifest(Path(__file__).parent),
            "records": tuple(
                {
                    "token": token,
                    "sequence": request.views[token]["sequence"],
                    "id": request.views[token].get("provider_id", token),
                }
                for token in request.requested_tokens
            ),
        }
        path = directory / "request.json"
        path.write_text(json.dumps(encode(freeze(packet))))
        with (
            (directory / "stdout.log").open("wb") as stdout,
            (directory / "stderr.log").open("wb") as stderr,
        ):
            observed = supervise(
                [
                    execution.worker_python,
                    "-I",
                    "-B",
                    "-m",
                    "peptidemt._lightcpp_worker",
                    str(path),
                ],
                directory,
                limits,
                include_supervisor_rss=True,
                stdout=stdout,
                stderr=stderr,
            )
        response = {}
        output = directory / "response.json"
        if output.is_file():
            response = decode(json.loads(output.read_text()))
        state_path = directory / "state.json"
        if state_path.is_file():
            response["state"] = decode(json.loads(state_path.read_text()))
        response["ledger_complete"] = not bool(observed.get("failure"))
        response["supervision"] = observed
        response["diagnostics"] = _worker_diagnostics(directory, limits, observed)
        response["failure"] = observed.get("failure") or response.get("failure")
        return response


@dataclass(frozen=True)
class _LightCPPAdapter:
    bundle: LightCPPBundle

    def execute(self, request, execution):
        if not isinstance(execution, PythonAssessmentExecution):
            raise TypeError("LightCPPgen requires PythonAssessmentExecution")
        limits = execution.limits
        response = {
            "state": {
                "loads_started": 0,
                "predictions_started": 0,
                "predictions_completed": 0,
            }
        }
        total = len(request.requested_tokens)
        size = sum(
            len(request.views[t]["sequence"].encode())
            + len(t.encode())
            + len(request.views[t].get("provider_id", t).encode())
            for t in request.requested_tokens
        )
        if (
            total > limits.max_records
            or total > limits.max_model_evaluations
            or size > limits.max_input_bytes
        ):
            response["failure"] = "input_or_evaluation_limit"
        elif sys.platform != "linux":
            response["failure"] = "unsupported_host"
        else:
            response = _execute_worker(request, execution, self.bundle)
        state = response.get("state", {})
        details = {
            "state": state,
            "supervision": response.get("supervision", {}),
            "source_root": self.bundle.source_root,
            "model_path": self.bundle.model_path,
            "context_used": (),
            "context_scope": "sequence-only classification proxy",
            "retries": 0,
            "failure_type": response.get("cause_type"),
            "ledger_complete": response.get("ledger_complete", False),
        }
        if "diagnostics" in response:
            details["diagnostics"] = response["diagnostics"]
        if state.get("predictions_completed", 0):
            from importlib.metadata import PackageNotFoundError, version

            from ._attribution import AttributionWarning, _capture

            try:
                producer_version = version("peptidemt")
            except PackageNotFoundError:
                producer_version = "uninstalled-source"
            refs = [
                {
                    "item": {
                        "id": "software:LightCPPgen:" + self.bundle.source_commit,
                        "type": "software",
                        "title": "LightCPPgen",
                        "version": self.bundle.source_commit,
                        "url": "https://github.com/gabribg88/LightCPPgen",
                    },
                    "roles": ["executed_software"],
                    "context": {
                        "predictions_completed": state["predictions_completed"]
                    },
                }
            ]
            details["attribution"] = _capture(
                ["native_scoring"],
                refs,
                {"name": "PeptideMT", "version": producer_version},
                request.snapshot_id,
                "peptidemt.assess",
                AttributionWarning,
            )
        failure = response.get("failure")
        failures = dict(request.failures)
        details["native_operation_failure"] = failure
        if (
            failure == "native_failure"
            and state.get("stage") == "predict"
            and "csv_text" in response
            and state.get("predictions_completed", 0)
        ):
            completed = state["predictions_completed"]
            for token in request.requested_tokens[completed:]:
                failures[token] = "native_prediction_failure"
            failure = (
                None  # Completed native prefix is retained; remaining tokens fail.
            )
        return import_lightcpp_assessments(
            response.get(
                "csv_text", "id,sequence,length,penetration_score,anomaly_score\n"
            ),
            request.inputs,
            snapshot_id=request.snapshot_id,
            run_id=request.run_id,
            provenance=Provenance(
                "LightCPPgen",
                request.method.fingerprint,
                "native",
                details={"observed": state},
            ),
            views=request.views,
            requested_tokens=request.requested_tokens,
            failures=failures,
            operation_failure=failure,
            details=details,
        ).runs[0]
