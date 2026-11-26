"""Lazy access to the molecular-system owner for selected routes."""

from depdigest import dep_digest


@dep_digest("molsysmt")
def _load_molsysmt():
    import molsysmt

    return molsysmt


def _compose_atom_maps(msm, reports):
    composer = getattr(msm.element.atom, "compose_atom_maps", None)
    if composer is None:
        # Keep the legacy entry point for supported revisions before the move.
        composer = msm.compose_atom_maps
    return composer(reports)
