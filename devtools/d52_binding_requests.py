"""Export and receive the fixed D52 MDM2–p53 K and N request cases."""

import argparse
import hashlib
import json
from pathlib import Path

PEPTIDE_SEQUENCE = "ETFSDLWKLLPEN"
RECEPTOR_SHA256 = "ab62e4110fa743749a68b1d2bf5c478345226a015398d007f935a2481d029445"
C15_PROJECTION_SHA256 = (
    "b809a89a4344ffe5f5c7468fe80bcc6e9e86fe2668859c5dc3ada3dd9fc62b74"
)
PEPTIDE_CHEMISTRY = {
    "n_terminal": "acetyl",
    "c_terminal": "primary_amide",
    "nominal_ph": 8.0,
    "stereochemistry": "canonical_l",
    "formal_charge": {
        "unit": "e",
        "side_chain_overrides": [
            {"position": 1, "value": -1},
            {"position": 5, "value": -1},
            {"position": 8, "value": 1},
            {"position": 12, "value": -1},
        ],
        "expected_total": -2,
    },
}


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def site_input(case, projection):
    if case == "N":
        if projection is not None:
            raise ValueError("Case N excludes a site projection")
        return None
    if projection is None:
        raise ValueError("Case K requires the received C15 projection")
    data = projection.read_bytes()
    if hashlib.sha256(data).hexdigest() != C15_PROJECTION_SHA256:
        raise ValueError("C15 projection differs from the D52 receiving record")
    return {"target_sha256": RECEPTOR_SHA256, "record": json.loads(data)}


def export_request(destination, receptor, site):
    from bindingmt import export_binding_request

    if sha256(receptor) != RECEPTOR_SHA256:
        raise ValueError("Receptor differs from the D52 receiving record")
    return export_binding_request(
        destination,
        receptor_h5msm=receptor,
        receptor_structure_index=0,
        peptide_sequence=PEPTIDE_SEQUENCE,
        peptide_chemistry=PEPTIDE_CHEMISTRY,
        site_region=site,
    )


def inspect_request(manifest, site):
    from bindingmt import BindingRequest

    request = BindingRequest.read(manifest)
    expected = {
        "format": "bindingmt.binding_request",
        "format_version": "0.1",
        "receptor": {
            "path": "receptor.h5msm",
            "sha256": RECEPTOR_SHA256,
            "structure_index": 0,
            "chemical_state_index": 0,
        },
        "peptide": {"sequence": PEPTIDE_SEQUENCE, "chemistry": PEPTIDE_CHEMISTRY},
        "site": site,
    }
    if request.to_dict() != expected:
        raise ValueError("Saved request differs from the declared D52 case")
    carrier = request.validate_carrier()
    if {path.name for path in manifest.parent.iterdir()} != {
        "request.json",
        carrier.name,
    }:
        raise ValueError("D52 package requires only the manifest and paired H5MSM")
    return {
        "request_sha256": sha256(manifest),
        "receptor_sha256": sha256(carrier),
        "site_supplied": request.site_region is not None,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=("K", "N"))
    parser.add_argument("operation", choices=("export", "read"))
    parser.add_argument(
        "path", type=Path, help="Output directory or request.json to read"
    )
    parser.add_argument(
        "--receptor", type=Path, help="Received receptor H5MSM for export"
    )
    parser.add_argument(
        "--site-projection", type=Path, help="Received C15 projection for K"
    )
    args = parser.parse_args()
    if (args.operation == "export") != (args.receptor is not None):
        parser.error("Supply --receptor for export only")
    site = site_input(args.case, args.site_projection)
    manifest = args.path
    if args.operation == "export":
        manifest = export_request(args.path, args.receptor, site)
    print(json.dumps({"case": args.case, **inspect_request(manifest, site)}))


if __name__ == "__main__":
    main()
