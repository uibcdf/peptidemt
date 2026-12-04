"""Prepare parent-relative score evidence for an explicit saved selection policy."""

import argparse
from collections.abc import Mapping
from dataclasses import replace
from hashlib import sha256
from pathlib import Path

from devtools.design_compare import _SCORES, _score, _score_rows
from peptidemt import (
    AssessmentProfile,
    AssessmentRun,
    OutputDefinition,
    Provenance,
    ProviderRow,
    ResultSet,
    import_macrel_assessments,
)
from peptidemt._data import load_json

_PROFILE = "peptidemt:macrel-parent-score-differences@1"


def _parent_bindings(bindings_bytes, parents, children, digests):
    document = load_json(bindings_bytes)
    if not isinstance(document, dict) or set(document) != {
        *digests,
        "parents_by_child",
    }:
        raise ValueError("Expected source digests and an explicit child-to-parent map")
    if any(document[key] != value for key, value in digests.items()):
        raise ValueError("Parent bindings refer to different saved assessments")
    bindings = document["parents_by_child"]
    parent_tokens = {item.token for item in parents.inputs}
    if (
        not isinstance(bindings, dict)
        or set(bindings) != {item.token for item in children.inputs}
        or any(
            not isinstance(token, str) or token not in parent_tokens
            for token in bindings.values()
        )
    ):
        raise ValueError("Bind each child occurrence to a known parent occurrence")
    for child in children.inputs:
        ancestry = child.proposal.context.get("saved_hydramp_decoded_view", {})
        if not isinstance(ancestry, Mapping) or (
            "baseline_parent_token" in ancestry
            and ancestry["baseline_parent_token"] != bindings[child.token]
        ):
            raise ValueError(
                f"Binding contradicts the saved ancestry for {child.token}"
            )
    return bindings


def prepare_relative_assessments(parent_bytes, child_bytes, bindings_bytes):
    """Keep native scores and append a detached child-minus-parent assessment."""
    parents = ResultSet.from_json(parent_bytes)
    children = ResultSet.from_json(child_bytes)
    if (
        parents.provenance.provider != "Macrel"
        or children.provenance.provider != "Macrel"
        or parents.provenance.bundle_id != children.provenance.bundle_id
    ):
        raise ValueError(
            "Expected parent and child evidence from the same Macrel bundle"
        )
    digests = {
        "parent_assessment_sha256": sha256(parent_bytes).hexdigest(),
        "child_assessment_sha256": sha256(child_bytes).hexdigest(),
    }
    bindings = _parent_bindings(bindings_bytes, parents, children, digests)
    parent = import_macrel_assessments(parents)
    child = import_macrel_assessments(children)
    parent_fields = _score_rows(parent)
    child_fields = _score_rows(child)
    profile = AssessmentProfile(
        _PROFILE,
        tuple(
            OutputDefinition(
                f"{key}_delta",
                f"{key}_delta",
                f"Child minus recorded parent for Macrel {key}",
                minimum=-1,
                maximum=1,
            )
            for key in _SCORES
        ),
    )
    rows = []
    operands = {}
    views = {}
    for item in child.inputs:
        token = item.token
        parent_token = bindings[token]
        operands[token] = {}
        changes = {}
        for key in _SCORES:
            before = _score(parent_fields[parent_token, key])
            after = _score(child_fields[token, key])
            operands[token][key] = {"parent": before, "child": after}
            if before["value"] is not None and after["value"] is not None:
                changes[f"{key}_delta"] = after["value"] - before["value"]
        rows.append(ProviderRow(token, changes))
        views[token] = {
            "sequence": item.proposal.sequence,
            "correspondence": {
                "parent_snapshot_id": parent.snapshot_id,
                "parent_token": parent_token,
            },
        }
    run = AssessmentRun(
        f"{children.snapshot_id}:parent-score-changes",
        profile.profile_id,
        tuple(rows),
        Provenance(
            "PeptideMT",
            profile.profile_id,
            "imported",
            details={"source_macrel_bundle": parents.provenance.bundle_id},
        ),
        views=views,
        details={
            **digests,
            "bindings_sha256": sha256(bindings_bytes).hexdigest(),
            "parent_findings": parent.findings,
            "operands": operands,
        },
    )
    return replace(child, profiles=(*child.profiles, profile), runs=(*child.runs, run))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("parents", type=Path, help="Saved parent Macrel ResultSet")
    parser.add_argument("children", type=Path, help="Saved child Macrel ResultSet")
    parser.add_argument(
        "bindings", type=Path, help="Explicit child-to-parent bindings JSON"
    )
    args = parser.parse_args()
    try:
        snapshot = prepare_relative_assessments(
            args.parents.read_bytes(),
            args.children.read_bytes(),
            args.bindings.read_bytes(),
        )
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(snapshot.to_json())


if __name__ == "__main__":
    main()
