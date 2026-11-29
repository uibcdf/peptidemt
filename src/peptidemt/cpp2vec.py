"""Explicit optional adapter for the received May 2025 CPP2Vec classifier."""

import json
import math
import os
import sys
import tempfile
from dataclasses import asdict, dataclass
from pathlib import Path

from ._assessment_process import worker_diagnostics
from ._data import encode, load_json, mapping, nonempty_text
from ._hydramp_process import source_manifest, supervise
from .assessment_methods import AssessmentMethod
from .assessments import AssessmentProfile, AssessmentRun, OutputDefinition
from .lightcpp import PythonAssessmentExecution
from .results import Provenance, ProviderRow

_REVISION = "382fe718b6404b1b43826ded3d4939f1c5fa8319"
_DIGESTS = {
    "embedding_helper": "a69530d8894e25f40a288a17b8b1b354cad024178efedcceeea7a7fd016044b8",
    "word2vec": "9330b776958eeee9f2fea09af659c3dc84cd4cce15006a69b197d200617b008c",
    "svc": "dc67827d838a2399cb43e04ab5e2d454a47602b1dd616af2dfc659479926b572",
}
_DISTRIBUTIONS = {
    "gensim": "gensim",
    "numpy": "numpy",
    "scipy": "scipy",
    "scikit-learn": "sklearn",
    "smart-open": "smart_open",
    "joblib": "joblib",
    "threadpoolctl": "threadpoolctl",
    "six": "six",
    "wrapt": "wrapt",
}
_INPUT_CONTRACT = {
    "alphabet": "ACDEFGHIKLMNPQRSTVWY",
    "min_length": 1,
    "max_length_exclusive": 37,
    "allow_explicit_chemistry": False,
}
_SCORE = "cpp_probability"
_REQUEST_SCHEMA = "peptidemt.cpp2vec_request@1"


@dataclass(frozen=True)
class CPP2VecBundle:
    """Locate the exact May 2025 source and models in a declared local runtime."""

    embedding_helper: str
    word2vec: str
    svc: str
    python_version: str
    expected_versions: object
    use_reference: str

    def __post_init__(self):
        for name in _DIGESTS:
            path = getattr(self, name)
            nonempty_text(path, name)
            if not Path(path).is_absolute():
                raise ValueError(f"{name} must be an absolute path")
        nonempty_text(self.python_version, "python_version")
        nonempty_text(self.use_reference, "use_reference")
        if not self.python_version.startswith("3.14."):
            raise ValueError("The historical CPP2Vec worker requires Python 3.14")
        versions = mapping(self.expected_versions)
        if set(versions) != set(_DISTRIBUTIONS):
            raise ValueError(
                "CPP2Vec requires the exact selected distribution versions"
            )
        for value in versions.values():
            nonempty_text(value, "distribution version")
        object.__setattr__(self, "expected_versions", versions)

    def describe(self):
        """Return method identity without the local resource paths."""
        return {
            "source_revision": _REVISION,
            "resource_sha256": dict(_DIGESTS),
            "python_version": self.python_version,
            "expected_versions": self.expected_versions,
            "use_reference": self.use_reference,
            "protocol": "May 2025 Word2Vec and C=1.0 SVC classification",
        }


def cpp2vec_method(*, bundle):
    """Configure historical CPP classification through the common assess API."""
    if not isinstance(bundle, CPP2VecBundle):
        raise TypeError("bundle must be CPP2VecBundle")
    profile = AssessmentProfile(
        "cpp2vec-2025@1",
        (
            OutputDefinition(
                _SCORE, _SCORE, "Model-assigned CPP score", minimum=0, maximum=1
            ),
        ),
        sequence_field="sequence",
        input_contract=_INPUT_CONTRACT,
    )
    return AssessmentMethod(
        "cpp2vec:historical-2025-classification",
        "CPP2Vec",
        profile,
        _CPP2VecAdapter(bundle),
        adapter_id="peptidemt.cpp2vec@1",
        configuration=bundle.describe(),
        capabilities={
            "outputs": (_SCORE,),
            "context_inputs": (),
            "evaluation_unit": "One scored occurrence, including duplicates",
            "qualification": "caller-declared",
        },
    )


def _read_worker_log(path, limit):
    response = {}
    if path.stat().st_size > limit:
        return {"failure": "output_limit"}
    try:
        with path.open("rb") as stream:
            for line in stream:
                packet = load_json(line.decode("utf-8"))
                if not isinstance(packet, dict) or not isinstance(
                    packet.get("state"), dict
                ):
                    raise ValueError("Invalid CPP2Vec worker event")
                if "rows" in response:
                    raise ValueError("Event after final CPP2Vec worker result")
                response.update(packet)
    except (ValueError, UnicodeError):
        pending_state = response.get("state", {})
        return {"state": pending_state, "failure": "worker_response_invalid"}
    return response


def _execute_worker(records, execution, bundle):
    limits = execution.limits
    with tempfile.TemporaryDirectory(
        prefix="peptidemt-cpp2vec-", dir=limits.temporary_root
    ) as name:
        directory = Path(name)
        packet = {
            "schema": _REQUEST_SCHEMA,
            "parent_pid": os.getpid(),
            "bundle": {
                **bundle.describe(),
                "paths": {name: getattr(bundle, name) for name in _DIGESTS},
            },
            "consumer_source_sha256": source_manifest(Path(__file__).parent),
            "limits": asdict(limits),
            "records": records,
        }
        path = directory / "request.json"
        path.write_text(json.dumps(encode(mapping(packet))), encoding="utf-8")
        stdout_path = directory / "stdout.log"
        with (
            stdout_path.open("xb") as stdout,
            (directory / "stderr.log").open("xb") as stderr,
        ):
            try:
                observed = supervise(
                    [
                        execution.worker_python,
                        "-I",
                        "-B",
                        "-m",
                        "peptidemt._cpp2vec_worker",
                        str(path),
                    ],
                    directory,
                    limits,
                    include_supervisor_rss=True,
                    stdout=stdout,
                    stderr=stderr,
                )
            except OSError as error:
                observed = {"started": False, "failure": "worker_start_failed"}
                stderr.write(str(error).encode())
        response = _read_worker_log(stdout_path, limits.max_output_bytes)
        response["failure"] = observed.get("failure") or response.get("failure")
        if not response.get("failure") and "rows" not in response:
            response["failure"] = "missing_worker_response"
        response["supervision"] = observed
        response["diagnostics"] = worker_diagnostics(directory, limits, observed)
        return response


def _validated_rows(records, response):
    failures = response.get("failures", {})
    expected = {row["token"]: row["sequence"] for row in records}
    if (
        not isinstance(failures, dict)
        or set(failures) - expected.keys()
        or any(
            not isinstance(reason, str) or not reason for reason in failures.values()
        )
    ):
        raise ValueError("Invalid occurrence failures")
    admitted = [token for token in expected if token not in failures]
    rows = []
    native_rows = response.get("rows", ())
    if native_rows or not response.get("failure"):
        if [raw["token"] for raw in native_rows] != admitted:
            raise ValueError("Invalid CPP2Vec row correspondence")
    for raw in native_rows:
        token = raw["token"]
        pair = raw["predict_proba"]
        if (
            raw["sequence"] != expected[token]
            or len(pair) != 2
            or any(
                type(value) not in (int, float)
                or not math.isfinite(value)
                or not 0 <= value <= 1
                for value in pair
            )
        ):
            raise ValueError("Invalid CPP2Vec worker probability row")
        rows.append(
            ProviderRow(
                token,
                {
                    "sequence": raw["sequence"],
                    "predict_proba": tuple(pair),
                    _SCORE: pair[1],
                },
            )
        )
    return tuple(rows), failures


@dataclass(frozen=True)
class _CPP2VecAdapter:
    bundle: CPP2VecBundle

    def execute(self, request, execution):
        if not isinstance(execution, PythonAssessmentExecution):
            raise TypeError("CPP2Vec requires PythonAssessmentExecution")
        records = tuple(
            {"token": token, "sequence": request.views[token]["sequence"]}
            for token in request.requested_tokens
        )
        limits = execution.limits
        if (
            len(records) > min(limits.max_records, limits.max_model_evaluations)
            or sum(
                len(r["token"].encode()) + len(r["sequence"].encode()) for r in records
            )
            > limits.max_input_bytes
        ):
            response = {"failure": "input_or_evaluation_limit"}
        elif sys.platform != "linux":
            response = {"failure": "unsupported_host"}
        elif limits.threads != 1:
            response = {"failure": "unsupported_worker_threads"}
        else:
            response = _execute_worker(records, execution, self.bundle)
        try:
            rows, failures = _validated_rows(records, response)
        except (TypeError, KeyError, ValueError, OverflowError):
            rows, failures = (), {}
            response["failure"] = "worker_response_invalid"
        state = response.get("state", {})
        return AssessmentRun(
            request.run_id,
            request.method.profile.profile_id,
            rows,
            Provenance(
                "CPP2Vec",
                request.method.fingerprint,
                "native",
                details={"observed": state},
            ),
            views=request.views,
            failures=failures,
            requested_tokens=request.requested_tokens,
            operation_failure=response.get("failure"),
            details={
                "state": state,
                "supervision": response.get("supervision", {}),
                "diagnostics": response.get("diagnostics", {}),
                "failure_type": response.get("cause_type"),
                "ledger_complete": not response.get("failure"),
                "context_used": (),
                "retries": 0,
            },
        )
