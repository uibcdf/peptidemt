"""Peptide interface evidence on a saved original and its mapped derivative."""

import math
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

from ._data import load_json, mapping
from ._molsysmt import _compose_atom_maps
from .interface import (
    _SHA256,
    InterfaceInputError,
    _digest,
    _file_digest,
    _index,
    _portable,
    _require,
    _save_interface_record,
    _text,
)

__all__ = ["InterfaceContext", "export_interface_context"]

_SCHEMA = "peptidemt.interface_context@1"
_LINEAGE_SCHEMA = "peptidemt.interface_context@2"
_ATTACHMENT_SCHEMA = "molsysmt.terminal_attachment@1"
_PAIR_FIELDS = {"sha256", "structure_index", "chemical_state_index", "participants"}
_OBSERVATION_FIELDS = {
    "sha256",
    "source_id",
    "record_id",
    "analysis_id",
    "producer",
}
_ATOM_FIELDS = ("atom_id", "atom_name", "atom_type", "group_index")
_CONFIDENCE_FIELDS = {"record_id", "origin", "context", "value_kind", "values"}
_UNAVAILABLE = {"status": "unavailable", "reason": "not_evaluated", "value": None}


def _fields(value, fields, name):
    _require(
        isinstance(value, Mapping) and set(value) == fields,
        f"Invalid fields for {name}",
    )


def _sha256(value):
    return isinstance(value, str) and _SHA256.fullmatch(value) is not None


def _indices(values):
    return (
        isinstance(values, list)
        and all(map(_index, values))
        and len(set(values)) == len(values)
    )


def _participant_rows(participants):
    return [
        {"name": name, "atom_indices": indices}
        for name, indices in participants.items()
    ]


def _validate_axes(context):
    _require(
        _sha256(context["sha256"])
        and _index(context["structure_index"])
        and _index(context["chemical_state_index"]),
        "Invalid carrier digest, frame or chemical state",
    )


def _validate_participants(participants):
    _require(
        isinstance(participants, list) and len(participants) >= 2,
        "Declare at least two ordered participants",
    )
    names = []
    atoms = []
    for participant in participants:
        _fields(participant, {"name", "atom_indices"}, "participant")
        members = participant["atom_indices"]
        _require(
            _text(participant["name"]) and _indices(members) and members,
            "Invalid participant name or atom membership",
        )
        names.append(participant["name"])
        atoms.extend(members)
    _require(
        len(set(names)) == len(names) and len(set(atoms)) == len(atoms),
        "Participant names and atom memberships must be disjoint",
    )


def _validate_lineage(record):
    relation = record["relation"]
    forward = relation["source_to_derived_atom_indices"]
    reverse = relation["derived_to_source_atom_indices"]
    _require(
        _sha256(relation["attachment_report_sha256"])
        and isinstance(reverse, list)
        and len(forward) == len(reverse)
        and len(forward) > 1
        and all(type(index) is int and -1 <= index < len(reverse) for index in forward)
        and all(type(index) is int and -1 <= index < len(forward) for index in reverse)
        and all(
            reverse[target] == source
            for source, target in enumerate(forward)
            if target >= 0
        )
        and all(
            forward[source] == target
            for target, source in enumerate(reverse)
            if source >= 0
        ),
        "Invalid direct atom correspondence",
    )
    removed = [index for index, target in enumerate(forward) if target == -1]
    generated = [index for index, source in enumerate(reverse) if source == -1]
    _require(
        len(removed) == len(generated) == 1
        and removed == relation["removed_source_atom_indices"]
        and generated == relation["generated_derived_atom_indices"],
        "This profile requires one removed atom and one generated atom",
    )
    confidence = record["confidence"]
    _fields(confidence, {"original", "derivative"}, "confidence contexts")
    _require(
        confidence["derivative"] == _UNAVAILABLE, "Derivative confidence is unavailable"
    )
    original = confidence["original"]
    _fields(original, _CONFIDENCE_FIELDS | {"sha256"}, "original confidence")
    _require(
        original["context"] == record["original"]
        and _sha256(original["sha256"])
        and all(_text(original[key]) for key in ("record_id", "origin", "value_kind"))
        and isinstance(original["values"], list)
        and original["values"],
        "Confidence must identify an observation on the original context",
    )
    indices = []
    for entry in original["values"]:
        _fields(entry, {"source_atom_index", "value"}, "original confidence row")
        value = entry["value"]
        _require(
            type(value) is int or (type(value) is float and math.isfinite(value)),
            "Original confidence values must be finite numbers",
        )
        indices.append(entry["source_atom_index"])
    _require(
        _indices(indices) and max(indices) < len(forward),
        "Confidence rows must name unique atoms on the original axis",
    )


def _validate_record(record):
    _fields(
        record,
        {
            "schema",
            "content_sha256",
            "original",
            "derivative",
            "relation",
            "original_burial",
            "derived_burial",
            "monomer",
            "confidence",
        },
        "interface context",
    )
    _require(
        record["schema"] in (_SCHEMA, _LINEAGE_SCHEMA),
        "Unsupported interface context schema",
    )
    lineage = record["schema"] == _LINEAGE_SCHEMA
    contents = {key: value for key, value in record.items() if key != "content_sha256"}
    _require(
        _digest(contents) == record["content_sha256"],
        "Interface context content digest mismatch",
    )
    for name in ("original", "derivative"):
        context = record[name]
        _fields(context, _PAIR_FIELDS, name)
        _validate_axes(context)
        _validate_participants(context["participants"])
    relation = record["relation"]
    fields = {
        "atom_map_sha256",
        "source_to_derived_atom_indices",
        "moved_source_atom_indices",
        "removed_source_atom_indices",
        "generated_derived_atom_indices",
    }
    if lineage:
        fields.update(("attachment_report_sha256", "derived_to_source_atom_indices"))
    _fields(relation, fields, "relation")
    forward = relation["source_to_derived_atom_indices"]
    moved = relation["moved_source_atom_indices"]
    _require(
        _sha256(relation["atom_map_sha256"])
        and isinstance(forward, list)
        and _indices(moved)
        and all(index < len(forward) for index in moved),
        "Invalid atom map digest or moved membership",
    )
    if lineage:
        _validate_lineage(record)
        _require(not moved, "This profile preserves retained coordinates")
    else:
        _require(
            _indices(forward)
            and forward
            and max(forward) == len(forward) - 1
            and relation["removed_source_atom_indices"] == []
            and relation["generated_derived_atom_indices"] == [],
            "This context profile requires a complete retained-atom permutation",
        )
    observation = record["original_burial"]
    _fields(observation, _OBSERVATION_FIELDS, "original burial")
    _require(
        _sha256(observation["sha256"])
        and all(
            _text(observation[key]) for key in ("source_id", "record_id", "analysis_id")
        )
        and isinstance(observation["producer"], Mapping)
        and observation["producer"],
        "Invalid saved burial identity",
    )
    _require(
        record["derived_burial"] == _UNAVAILABLE
        and (lineage or record["confidence"] is None),
        "Derivative burial and confidence require their own evaluation",
    )
    if (monomer := record["monomer"]) is not None:
        _fields(
            monomer,
            (_PAIR_FIELDS - {"participants"})
            | {"evidence_sha256", "atom_index", "cip", "producer"},
            "monomer",
        )
        _validate_axes(monomer)
        _require(
            _sha256(monomer["evidence_sha256"])
            and _index(monomer["atom_index"])
            and monomer["cip"] in ("R", "S")
            and isinstance(monomer["producer"], Mapping)
            and monomer["producer"],
            "Invalid independent monomer observation",
        )


def _load_carrier(msm, path, context, name):
    _require(path.suffix.lower() == ".h5msm", f"Supply an explicit {name} H5MSM")
    system = msm.h5msm.read(str(path))
    n_atoms, n_frames = msm.get(system, n_atoms=True, n_structures=True)
    frame = context["structure_index"]
    _require(n_frames is not None and frame < n_frames, f"Invalid {name} frame")
    state = _portable(
        msm.get(system, structure_indices=[frame], structure_chemical_state_index=True)
    )
    _require(
        state == [context["chemical_state_index"]], f"Invalid {name} chemical state"
    )
    return system, n_atoms


def _owner_map(msm, atom_map_path):
    report = load_json(atom_map_path.read_text(encoding="utf-8"))
    _require(
        isinstance(report, Mapping) and report.get("schema") == "molsysmt.atom_map@1",
        "Supply a MolSysMT atom map",
    )
    return _portable(_compose_atom_maps(msm, [report]))


def _members(context, size):
    members = {p["name"]: p["atom_indices"] for p in context["participants"]}
    _require(
        all(max(indices) < size for indices in members.values()),
        "Participant atom is outside the carrier axis",
    )
    return members


def _atom_axis(msm, system, fields=_ATOM_FIELDS):
    return _portable(
        msm.get(
            system,
            element="atom",
            output_type="dictionary",
            **dict.fromkeys(fields, True),
        )
    )


def _check_map(msm, systems, sizes, contexts, atom_map, relation):
    forward = atom_map["source_to_output_atom_indices"]
    _require(
        len(forward) == sizes[0] == sizes[1]
        and forward == relation["source_to_derived_atom_indices"],
        "Atom map differs from the declared retained axes",
    )
    original, derivative = (
        _members(context, size) for context, size in zip(contexts, sizes, strict=True)
    )
    _require(
        original.keys() == derivative.keys()
        and all(
            {forward[index] for index in original[name]} == set(derivative[name])
            for name in original
        ),
        "Atom map changes participant membership",
    )

    source_axes, derived_axes = (_atom_axis(msm, system) for system in systems)
    _require(
        all(
            axes[field] == atom_map.get(f"{side}_{field}s")
            for side, axes in (("source", source_axes), ("output", derived_axes))
            for field in ("atom_id", "atom_name")
        ),
        "Atom map labels differ from the native atom axis",
    )
    _require(
        all(
            [derived_axes[field][index] for index in forward] == source_axes[field]
            for field in _ATOM_FIELDS
        ),
        "Retained atom axes differ across the coordinate edit",
    )


def _check_chemical_graph(msm, systems, contexts, chemical_projection):
    graphs = []
    atom_states = []
    for system, context in zip(systems, contexts, strict=True):
        _require(
            msm.get(
                system,
                connectivity_completeness=True,
                chemical_state=context["chemical_state_index"],
            )
            == "complete",
            "Both carriers must have complete stored connectivity",
        )
        report = msm.physchem.get_chemical_readiness(
            system,
            structure_indices=[context["structure_index"]],
            chemical_state="structure",
        )
        fields = report["fields"]
        orders = fields["bond_order"]["values"]
        _require(
            orders is not None and all(order in (1, 2, 3) for order in orders),
            "Both carriers must declare supported bond orders",
        )
        graphs.append(
            {
                (min(a, b), max(a, b), order)
                for (a, b), order in zip(
                    report["bonded_atom_pairs"], orders, strict=True
                )
            }
        )
        names = (
            "formal_charge",
            "n_implicit_hydrogens",
            "n_explicit_hydrogens",
            "n_unpaired_electrons",
            "atom_is_aromatic",
            "atom_stereochemistry",
        )
        _require(
            all(fields[name]["status"] == "present" for name in names),
            "Both carriers must declare the supported atom state",
        )
        atom_states.append([fields[name]["values"] for name in names])
    original, derivative = graphs
    _require(
        {
            (
                min(chemical_projection[a], chemical_projection[b]),
                max(chemical_projection[a], chemical_projection[b]),
                order,
            )
            for a, b, order in original
        }
        == derivative,
        "The replacement must preserve the declared bond graph and orders",
    )
    _require(
        all(
            list(source) == [target[index] for index in chemical_projection]
            for source, target in zip(*atom_states, strict=True)
        ),
        "The replacement must preserve the declared atom state",
    )
    return derivative


def _check_lineage(msm, systems, sizes, contexts, atom_map, relation, attachment):
    forward, reverse = (
        relation["source_to_derived_atom_indices"],
        relation["derived_to_source_atom_indices"],
    )
    _require(
        list(sizes) == [len(forward), len(reverse)]
        and atom_map["source_to_output_atom_indices"] == forward
        and atom_map["output_to_source_atom_indices"] == reverse,
        "Owner map differs from the declared direct atom axes",
    )
    _require(
        isinstance(attachment, Mapping)
        and attachment.get("schema") == _ATTACHMENT_SCHEMA,
        "Supply the typed MolSysMT terminal attachment report",
    )
    stages = atom_map.get("stages", [])
    attachment_stages = _portable(_compose_atom_maps(msm, [attachment]))["stages"]
    _require(
        len(stages) == 2
        and stages[0]["origin_schema"] == "molsysmt.atom_map@1"
        and stages[1:] == attachment_stages,
        "Owner map must compose the extraction and the supplied attachment",
    )
    history = systems[1].chemical_states.get_preparation_history()
    _require(
        any(
            _digest(_portable(entry["report"])) == _digest(attachment)
            for entry in history
        ),
        "Attachment report differs from the derivative preparation history",
    )
    (removed,) = relation["removed_source_atom_indices"]
    (generated,) = relation["generated_derived_atom_indices"]
    ((parent, attached),) = attachment_stages[0]["parent_atom_pairs"]
    _require(
        attached == generated
        and reverse[parent] >= 0
        and attachment["structure_indices"] == [contexts[1]["structure_index"]]
        and attachment["source"]["chemical_state_index"]
        == contexts[1]["chemical_state_index"],
        "Attachment parent, frame or state differs from the derivative context",
    )
    identity_fields = (*_ATOM_FIELDS, "chain_id", "group_name")
    original, derivative = (
        _atom_axis(msm, system, identity_fields) for system in systems
    )
    _require(
        all(
            original[field][source] == derivative[field][target]
            for source, target in enumerate(forward)
            if target >= 0
            for field in identity_fields
        ),
        "Retained atom identity differs across the mapped carriers",
    )
    _require(
        original["atom_type"][removed] == derivative["atom_type"][generated] == "H"
        and derivative["atom_id"][generated] not in original["atom_id"]
        and attachment["generated_atom_ids"] == [derivative["atom_id"][generated]]
        and all(
            original[field][removed] == derivative[field][generated]
            for field in identity_fields
            if field != "atom_id"
        )
        and derivative["group_index"][parent] == derivative["group_index"][generated],
        "Generated H identity or group differs from the declared replacement",
    )
    chemical_projection = list(forward)
    chemical_projection[removed] = generated
    source_members, derived_members = (
        _members(context, size) for context, size in zip(contexts, sizes, strict=True)
    )
    _require(
        tuple(source_members) == tuple(derived_members)
        and all(
            {chemical_projection[index] for index in members}
            == set(derived_members[name])
            for name, members in source_members.items()
        )
        and any(
            parent in members and generated in members
            for members in derived_members.values()
        ),
        "Replacement changes participant membership",
    )
    derivative_graph = _check_chemical_graph(
        msm, systems, contexts, chemical_projection
    )
    _require(
        {bond for bond in derivative_graph if generated in bond[:2]}
        == {(min(parent, generated), max(parent, generated), 1)},
        "Generated H has a conflicting covalent parent",
    )
    return [
        {
            "derived_atom_index": generated,
            "source_atom_index": None,
            "parent_derived_atom_index": parent,
            "atom_id": derivative["atom_id"][generated],
            "group_index": derivative["group_index"][generated],
            "group_name": derivative["group_name"][generated],
            "chain_id": derivative["chain_id"][generated],
            "coordinate_evidence": attachment["coordinate_evidence"],
        }
    ]


def _check_moved(msm, systems, contexts, relation):
    import numpy as np

    coordinates = []
    for system, context in zip(systems, contexts, strict=True):
        selected = msm.get(
            system, structure_indices=[context["structure_index"]], coordinates=True
        )
        coordinates.append(
            np.asarray(msm.pyunitwizard.get_value(selected, to_unit="nm"))[0]
        )
    before, after = coordinates
    _require(
        np.isfinite(before).all() and np.isfinite(after).all(),
        "Nonfinite coordinates cannot establish moved membership",
    )
    forward = np.asarray(relation["source_to_derived_atom_indices"])
    retained = np.flatnonzero(forward >= 0)
    # The retained cross-unit control uses this absolute storage tolerance.
    changed = np.any(
        ~np.isclose(before[retained], after[forward[retained]], rtol=0, atol=1e-15),
        axis=1,
    )
    _require(
        set(retained[changed].tolist()) == set(relation["moved_source_atom_indices"]),
        "Moved atoms disagree with the two mapped coordinate frames",
    )
    if relation["generated_derived_atom_indices"]:
        _require(
            np.allclose(
                before[relation["removed_source_atom_indices"]],
                after[relation["generated_derived_atom_indices"]],
                rtol=0,
                atol=1e-15,
            ),
            "Replacement H does not preserve the supplied fixture coordinate",
        )


def _check_burial(path, system, context, observation):
    from bindingmt import BindingInterface, exceptions

    try:
        saved = BindingInterface.read(path, experimental=True)
        checker = getattr(saved, "check_burial_context", None)
        _require(callable(checker), "BindingMT must provide check_burial_context")
        facts = _portable(checker(system, source_id=observation["source_id"]))
    except exceptions.ArgumentError as error:
        raise InterfaceInputError(f"Saved burial context refused: {error}") from error
    _require(
        all(
            facts[key] == observation[key]
            for key in ("source_id", "record_id", "analysis_id", "producer")
        ),
        "Saved burial identity differs from the declared observation",
    )
    _require(
        facts["structure_index"] == context["structure_index"]
        and facts["chemical_state_index"] == context["chemical_state_index"]
        and _participant_rows(facts["participants"]) == context["participants"],
        "Saved burial frame, state or ordered participants differ from the original",
    )
    return {**facts, "status": "available", "result_sha256": observation["sha256"]}


def _check_monomer(msm, path, evidence_path, context):
    system, size = _load_carrier(msm, path, context, "monomer")
    atom = context["atom_index"]
    n_molecules, n_frames = msm.get(system, n_molecules=True, n_structures=True)
    _require(
        atom < size and n_molecules == n_frames == 1,
        "Invalid monomer atom axis",
    )
    report = msm.physchem.get_chemical_readiness(
        system,
        structure_indices=[context["structure_index"]],
        chemical_state="structure",
    )
    stereo = report["fields"]["atom_stereochemistry"]["values"]
    evidence = load_json(evidence_path.read_text(encoding="utf-8"))
    preparation = evidence["owner_report"]
    _require(
        stereo is not None
        and stereo[atom] == context["cip"]
        and [atom, context["cip"]] in evidence["coordinates_cip"]
        and any(
            pose["sha256"] == context["sha256"] for pose in evidence["poses"].values()
        )
        and preparation["software"] == context["producer"]
        and preparation["source"]["n_atoms"] == size
        and preparation["source"]["chemical_state_index"]
        == context["chemical_state_index"],
        "Monomer evidence differs from its declared carrier, atom or producer",
    )


@dataclass(frozen=True, init=False)
class InterfaceContext:
    """Detached record linking an original, its mapped derivative and saved observations."""

    data: Mapping

    def __init__(self, record):
        try:
            record = _portable(record)
            _validate_record(record)
            data = mapping(record)
        except InterfaceInputError:
            raise
        except (KeyError, TypeError, ValueError, RecursionError) as error:
            raise InterfaceInputError(f"Invalid interface context: {error}") from error
        object.__setattr__(self, "data", data)

    @classmethod
    def read(cls, path):
        """Read the declaration without opening any molecular or observation files."""
        try:
            return cls(load_json(Path(path).read_text(encoding="utf-8")))
        except InterfaceInputError:
            raise
        except (ValueError, RecursionError) as error:
            raise InterfaceInputError(
                f"Invalid interface context JSON: {error}"
            ) from error

    def save(self, path):
        """Write the portable declaration to a new file."""
        _save_interface_record(self.data, path, prefix=".interface-context-")

    def validate(
        self,
        *,
        original_h5msm,
        derivative_h5msm,
        atom_map_path,
        burial_result_path,
        monomer_h5msm=None,
        monomer_evidence_path=None,
        attachment_report_path=None,
        original_confidence_path=None,
    ):
        """Validate supplied byte identities, owner axes and the saved burial context.

        Returns an immutable mapping of the verified contexts, relation and
        observation availability. Version 1 covers changes in atom order and
        coordinates with all atoms retained. Version 2 requires the attachment
        and original-confidence files. Supply both monomer files when the
        record includes the optional separate CIP observation.
        """
        from ._molsysmt import _load_molsysmt

        record = _portable(self.data)
        original, derivative = record["original"], record["derivative"]
        relation, observation = record["relation"], record["original_burial"]
        monomer = record["monomer"]
        lineage = record["schema"] == _LINEAGE_SCHEMA
        _require(
            lineage == (attachment_report_path is not None)
            and lineage == (original_confidence_path is not None),
            "Version 2 requires the attachment and original-confidence files",
        )
        _require(
            (monomer is not None) == (monomer_h5msm is not None)
            and (monomer is not None) == (monomer_evidence_path is not None),
            "Supply both files for the declared monomer reference",
        )
        sources = [
            (Path(original_h5msm), original["sha256"], "original H5MSM"),
            (Path(derivative_h5msm), derivative["sha256"], "derivative H5MSM"),
            (Path(atom_map_path), relation["atom_map_sha256"], "atom map"),
            (Path(burial_result_path), observation["sha256"], "saved burial"),
        ]
        if monomer is not None:
            sources.extend(
                [
                    (Path(monomer_h5msm), monomer["sha256"], "monomer H5MSM"),
                    (
                        Path(monomer_evidence_path),
                        monomer["evidence_sha256"],
                        "monomer evidence",
                    ),
                ]
            )
        if lineage:
            sources.extend(
                [
                    (
                        Path(attachment_report_path),
                        relation["attachment_report_sha256"],
                        "attachment",
                    ),
                    (
                        Path(original_confidence_path),
                        record["confidence"]["original"]["sha256"],
                        "original confidence",
                    ),
                ]
            )
        for path, digest, name in sources:
            _require(_file_digest(path) == digest, f"SHA-256 mismatch for {name}")

        msm = _load_molsysmt()
        contexts = (original, derivative)
        try:
            source_system, source_size = _load_carrier(
                msm, sources[0][0], original, "original H5MSM"
            )
            derived_system, derived_size = _load_carrier(
                msm, sources[1][0], derivative, "derivative H5MSM"
            )
            systems, sizes = (
                (source_system, derived_system),
                (source_size, derived_size),
            )
            atom_map = _owner_map(msm, sources[2][0])
            if lineage:
                attachment = load_json(
                    Path(attachment_report_path).read_text(encoding="utf-8")
                )
                generated = _check_lineage(
                    msm, systems, sizes, contexts, atom_map, relation, attachment
                )
                confidence = load_json(
                    Path(original_confidence_path).read_text(encoding="utf-8")
                )
                _fields(confidence, _CONFIDENCE_FIELDS, "original confidence file")
                expected = dict(record["confidence"]["original"])
                expected.pop("sha256")
                _require(
                    _digest(confidence) == _digest(expected),
                    "Original confidence file differs from the declared observation",
                )
            else:
                _check_map(msm, systems, sizes, contexts, atom_map, relation)
            _check_moved(msm, systems, contexts, relation)
            checked = _check_burial(sources[3][0], systems[0], original, observation)
            if monomer is not None:
                _check_monomer(msm, sources[4][0], sources[5][0], monomer)
        except InterfaceInputError:
            raise
        except (KeyError, TypeError, IndexError, ValueError, RecursionError) as error:
            raise InterfaceInputError(
                f"Invalid interface context evidence: {error}"
            ) from error
        for path, digest, name in sources:
            _require(_file_digest(path) == digest, f"{name} changed during validation")

        return mapping(
            {
                "declaration_sha256": record["content_sha256"],
                "original": original,
                "derivative": derivative,
                "relation": relation,
                "checked_original_burial": checked,
                "derived_burial": record["derived_burial"],
                "monomer": monomer,
                "confidence": record["confidence"],
                **({"generated_atoms": generated} if lineage else {}),
                "moved_derived_atom_indices": [
                    relation["source_to_derived_atom_indices"][index]
                    for index in relation["moved_source_atom_indices"]
                ],
            }
        )


def export_interface_context(
    *,
    original_h5msm,
    derivative_h5msm,
    atom_map_path,
    burial_result_path,
    original,
    derivative,
    burial,
    moved_source_atom_indices,
    monomer=None,
    monomer_h5msm=None,
    monomer_evidence_path=None,
    schema_version=1,
    attachment_report_path=None,
    original_confidence_path=None,
):
    """Validate and export a finite original/derivative case for saved burial.

    Supply the frame, chemical-state index and an ordered name-to-indices
    mapping for each carrier. The burial declaration supplies the independently
    bound source label, record and analysis IDs and producer. Supply the owner
    atom map file and the moved original atom indices. Optional monomer evidence
    supplies frame, state, atom index, CIP assignment and producer from the
    retained preparation record. File digests are computed from the supplied paths.

    Opt in with `schema_version=2` for the single-H replacement profile.
    It requires the terminal attachment report and original-confidence JSON.
    The score file declares its record ID, provenance, original context, value
    kind and ordered source-atom values.
    """
    from ._molsysmt import _load_molsysmt

    _require(
        type(schema_version) is int and schema_version in (1, 2),
        "Unsupported schema version",
    )
    lineage = schema_version == 2
    _require(
        lineage == (attachment_report_path is not None)
        and lineage == (original_confidence_path is not None),
        "Version 2 requires the attachment and original-confidence files",
    )

    def carrier(declaration, path):
        context = _portable(declaration)
        _fields(context, _PAIR_FIELDS - {"sha256"}, "carrier declaration")
        _require(
            isinstance(context["participants"], Mapping),
            "Supply named participant axes",
        )
        return {
            **context,
            "sha256": _file_digest(path),
            "participants": _participant_rows(context["participants"]),
        }

    burial = _portable(burial)
    _fields(burial, _OBSERVATION_FIELDS - {"sha256"}, "burial declaration")
    atom_map = _owner_map(_load_molsysmt(), Path(atom_map_path))
    if monomer is not None:
        _require(
            monomer_h5msm is not None and monomer_evidence_path is not None,
            "Supply both files for the declared monomer reference",
        )
        monomer = _portable(monomer)
        _fields(
            monomer,
            {
                "structure_index",
                "chemical_state_index",
                "atom_index",
                "cip",
                "producer",
            },
            "monomer declaration",
        )
        monomer = {
            **monomer,
            "sha256": _file_digest(monomer_h5msm),
            "evidence_sha256": _file_digest(monomer_evidence_path),
        }
    relation = {
        "atom_map_sha256": _file_digest(atom_map_path),
        "source_to_derived_atom_indices": atom_map["source_to_output_atom_indices"],
        "moved_source_atom_indices": _portable(moved_source_atom_indices),
        "removed_source_atom_indices": [],
        "generated_derived_atom_indices": [],
    }
    confidence = None
    if lineage:
        relation.update(
            attachment_report_sha256=_file_digest(attachment_report_path),
            derived_to_source_atom_indices=atom_map["output_to_source_atom_indices"],
            removed_source_atom_indices=[
                source
                for source, target in enumerate(
                    atom_map["source_to_output_atom_indices"]
                )
                if target == -1
            ],
            generated_derived_atom_indices=atom_map["generated_output_atom_indices"],
        )
        original_confidence = load_json(
            Path(original_confidence_path).read_text(encoding="utf-8")
        )
        _fields(original_confidence, _CONFIDENCE_FIELDS, "original confidence file")
        confidence = {
            "original": {
                **original_confidence,
                "sha256": _file_digest(original_confidence_path),
            },
            "derivative": _UNAVAILABLE,
        }
    body = {
        "schema": _LINEAGE_SCHEMA if lineage else _SCHEMA,
        "original": carrier(original, original_h5msm),
        "derivative": carrier(derivative, derivative_h5msm),
        "relation": relation,
        "original_burial": {
            **burial,
            "sha256": _file_digest(burial_result_path),
        },
        "derived_burial": _UNAVAILABLE,
        "monomer": monomer,
        "confidence": confidence,
    }
    declaration = InterfaceContext({**body, "content_sha256": _digest(body)})
    declaration.validate(
        original_h5msm=original_h5msm,
        derivative_h5msm=derivative_h5msm,
        atom_map_path=atom_map_path,
        burial_result_path=burial_result_path,
        monomer_h5msm=monomer_h5msm,
        monomer_evidence_path=monomer_evidence_path,
        attachment_report_path=attachment_report_path,
        original_confidence_path=original_confidence_path,
    )
    return declaration
