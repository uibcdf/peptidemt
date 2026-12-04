# Peptide evidence reader and data distribution

**2026-11-25. Local reader candidate.** The reader opens a caller-supplied
SQLite snapshot. The candidate source includes the reader, its user and API
documentation, and tests with invented records. The training data,
experimental captures and materialized snapshots stay in local data custody.
Maintainer reconstruction and refresh code retain their existing review
path. A later data artifact needs a source-specific reuse decision for its
actual content.
[Reader guide](../docs/content/user/peptide_evidence.md).

| Material | Verified terms or source evidence | Proposed handling |
| --- | --- | --- |
| CPPsite3, Zenodo dataset v1, DOI `10.5281/zenodo.20065423` | The retained Zenodo metadata declares MIT for the dataset deposit. The pinned archive matches the deposited checksum, contains the MIT notice, and its main CSV matches the exact local pilot input. | Cite the authors' public deposit and use the verified SQLite from shared development custody for local reader work. Preserve the notice and review any separately acquired annotation, structure or third-party material on its own terms. |
| HydrAMP, article version `PMC10017685.1` and the two curated pilot observations | The article declares CC BY 4.0 and has a separate rule for separately credited third-party material. | Candidate for a separately attributed extract of the article's covered observations. Retain the citation, license link, exact table locators and description of the curation. Assess separately deposited datasets, supplementary items and model assets under their own terms. |
| Wender et al. (2000), Table 1, DOI `10.1073/pnas.97.24.13003` | The publisher identifies the National Academy of Sciences copyright. This review found no source-specific grant covering redistribution of the retained capture or curated table extract. | Retain the capture and derived pilot records locally. Document the citation and locator. Review the intended reuse of the extracted fields before offering a separate data artifact. |
| CPPsite 2.0 historic sample | The provider describes a public database and makes downloads available. The retained historical slice has no verified redistribution terms in this review. | Keep the historical sample for local tests and cite its source and selected coverage. Revisit terms before distributing the sample or a derived snapshot. |
| Combined pilot SQLite snapshot | Source-specific permissions apply to the material actually included. The file retains the Wender material alongside CPPsite3 and HydrAMP. | Keep the combined snapshot local. A future distributable snapshot would have its own selected scope, attribution, identity and review. |

[CPPsite3 v1 deposit](https://doi.org/10.5281/zenodo.20065423) ·
[MIT notice](https://opensource.org/license/mit) ·
[HydrAMP article terms](https://pmc.ncbi.nlm.nih.gov/articles/PMC10017685/) ·
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) ·
[Wender publisher record](https://www.pnas.org/doi/10.1073/pnas.97.24.13003#information-contributors) ·
[CPPsite 2.0 provider](https://webs.iiitd.edu.in/raghava/cppsite/information.php).

## CPPsite3 source and local snapshot

The authors' open Zenodo record supplies CPPsite3 v1. Cite its DOI for
the source data. On Ixtlilton, use the extracted PeptideMT SQLite in
shared development custody as the reader input.
[Original CPPsite3 v1 deposit](https://doi.org/10.5281/zenodo.20065423) ·
[Shared development data](README.md#shared-development-data).

| Artifact | Path relative to the shared `local_data` directory | SHA-256 |
| --- | --- | --- |
| Original CPPsite3 v1 ZIP | `peptide-evidence-cppsite3-version-review-2gyQR4/CPPsite3-v1.zip` | `78ad67b7d43ec93861727ffb231db8bee543d10f88cd6e4a2097c84f67d360ac` |
| Derived PeptideMT SQLite | `peptide-evidence-cppsite3-rebuild-2026-11-25-8nF07W/candidate/cppsite3-v1-review/352694cdedaf192a8880643c47d1e0e192773930e2e801db935a653f4836faed.sqlite3` | `0b228d3196217f2ba8f0b4a0734b3bd90b08d0299bad646fd40d6bacea328a0b` |

Pass the resolved SQLite path to `open_snapshot` with the logical identity
`352694cdedaf192a8880643c47d1e0e192773930e2e801db935a653f4836faed` as
`expected_id`. On 2026-11-29 both file hashes matched the recorded values,
and the reader opened the extracted SQLite directly under `MolI_dev@3.14`.
[Reader guide](../docs/content/user/peptide_evidence.md).

## CPPsite3 v1 snapshot for distribution review

**2026-11-25.** The private candidate has one source, the verified
CPPsite3 Zenodo `v1` deposit at DOI `10.5281/zenodo.20065423`. The build
checked the archive and original MIT notice against the receipt. It
compared all 20 fields of all 6,788 archived CSV rows with the verified
standalone index in source order. The unified SQLite schema holds 4,857
literal indexed rows and 1,931 rows accessible by locator. The source
version remains the frozen CSV commit `f6cccf8`. The distribution
manifest identifies the upstream deposit version separately.
[Frozen source and coverage](cppsite3_full_source_import_proposal_2026_11_24.md#frozen-input) ·
[Deposited archive verification](peptide_evidence_snapshot_refresh_proposal_2026_11_24.md#cppsite3-distribution-check).

The candidate carries native CPPsite3 annotations and audit flags.
Its observation table is empty. Separately sourced HydrAMP and Wender
records, reviewed observation links, and the CPPsite 2.0 sample stay in
their existing private snapshots. The public reader verified a relocated
copy with 160 penetratin hits in source order. It preserved the flagged
sequence/name conflict at row `7932` with an unassigned specimen and
retrieved unindexed row `6602` by locator. The input archive and native
index retained their digests.

The candidate pairs the SQLite file, original MIT notice, readme and
manifest. Its logical identity is
`352694cdedaf192a8880643c47d1e0e192773930e2e801db935a653f4836faed`.
The SQLite SHA-256 is
`0b228d3196217f2ba8f0b4a0734b3bd90b08d0299bad646fd40d6bacea328a0b`.
The candidate and the preparation receipt are under ignored custody in
`local_data/peptide-evidence-docs-cppsite3-2026-11-25-H6Hmrq/`.
The package awaits review of the selected contents, attribution and
delivery route before distribution.

## Offline rebuild and bundle receiving

**2026-11-25.** A fresh staging area started with the verified Zenodo
archive and captured metadata, the retained tools and reader source at
`f4989a3`. The native index was rebuilt from the archived CSV. The same
local assembly then built the CPPsite3-only reader snapshot. The native
index, reader snapshot, generated manifest and MIT notice reproduced
their recorded identities and bytes on Python 3.14.10 and SQLite 3.54.1.
The earlier artifacts were consulted for the final comparison. Both
stages used local retained inputs.

The private review ZIP contains four files under `cppsite3-v1-review/`:
the SQLite snapshot, `MANIFEST.json`, `LICENSE-CPPsite3.txt` and
`README.md`. Its bytes total 824,103. All four restored files matched
the originals. The reader opened the restored SQLite with its expected
logical identity and verified the same source and index coverage.
The ZIP SHA-256 is
`942da913209e8080f4d64d0fbf40bc5b14e00c3e6e4e5dff36546d6e0b860198`.
The exact staging inputs, commands and run results are in the ignored
`local_data/peptide-evidence-cppsite3-rebuild-2026-11-25-8nF07W/REPRODUCTION-RECEIPT.json`.

## Recipient check with the installed reader

**2026-11-26.** A temporary directory outside the checkout received copies
of the review ZIP and the existing PeptideMT development wheel
`0.1.0+135.g0a18fe9`. The test verified both input file digests and
installed that wheel into a local target with package-index access
disabled. A fresh Python 3.14.10 process with site loading disabled
used the installed reader. Its bytes match the current source reader.

The two examples from the user guide verified the extracted SQLite
file against its manifest and opened it with the expected logical
identity. The penetratin query returned 160 matches with full-source
CPPsite3 coverage. The source-record lookup succeeded. The file check
rejected an altered copy before query execution.

Local commit `5d601ab` adds the receiving instructions to the user
guide. Strict HTML and doctest builds passed without warnings. An
independent ZIP checksum file and the detailed run receipt are in
ignored custody under
`local_data/peptide-evidence-cppsite3-recipient-2026-11-26-RBz8ZB/`.
The ZIP remains available for local review.
[User guide](../docs/content/user/peptide_evidence.md).

## Delivery route for review

Distribute the data separately from the Python package if approved. A
reader user can save the optional bundle locally, check the ZIP and SQLite
digests, extract it and call `open_snapshot(..., expected_id=...)`.
Keep the versioned data link and checksum with the usage instructions.
The bundle's license, creator attribution, upstream DOI and exact
coverage travel with the file. The catalogue and raw uptake annotations
retain their source meaning.

For a future public binary delivery, propose an independent versioned
data record in Zenodo linked to the exact upstream CPPsite3 DOI, with the
derived bundle separately identified. The verified Zenodo archive also
provides the rebuild route. MolSysSuite Storage's public catalogue and
consumer delivery are still in design on the reviewed owner revision.
Distribution review should decide the exact payload, metadata, license
attribution and audience before any deposit. A later publication can verify
the public file listing and each downloaded digest independently.
[Zenodo record metadata](https://help.zenodo.org/docs/deposit/describe-records/) ·
[Zenodo versioned records](https://help.zenodo.org/docs/deposit/manage-versions/) ·
[MolSysSuite Storage scope](https://git.uibcdf.org/MolI/molsyssuite-storage/src/commit/75578d62da2a49a6f96969ac2d7014dd41f87f94/README.md).

### Standalone deposit proposal — 2026-11-28

This dated proposal records a possible separate deposit of the derived
artifact. The authors' DOI and the shared SQLite support the
[current local workflow](#cppsite3-source-and-local-snapshot).

Propose a public Zenodo dataset titled **CPPsite3 v1 evidence snapshot
for PeptideMT** using the four-file ZIP from the recipient check. The
proposal uses the recorded ZIP SHA-256 and the existing logical snapshot
identity. The package contains 6,788 CPPsite3 records, with 4,857 literal
indexed rows and 1,931 rows retrievable by source locator. The reviewed
observation table is empty. The scope is the standalone CPPsite3 data
artifact for readers using `peptidemt.evidence.open_snapshot`.

The upstream Zenodo record names Nisha Bajiya, Ritu Tomer and Gajendra
Raghava as the dataset creators and declares MIT for v1. The source ZIP
passed its deposited checksum again for this attribution check. The
original `LICENSE` retains the copyright notice `Copyright (c) 2026
whodevrajverma`. The deposit proposal preserves that notice and cites the
three credited creators and their exact version DOI. Use `IsDerivedFrom`
with `10.5281/zenodo.20065423` for the dataset relationship. Describe
PeptideMT's contribution as SQLite indexing and reader packaging of the
credited source records. The derived deposit's named creators and version
label remain for the investigators to approve.
[Upstream Zenodo metadata](https://zenodo.org/api/records/20065423) ·
[DataCite relationship](https://support.datacite.org/docs/connecting-to-works) ·
[Zenodo licence metadata](https://help.zenodo.org/docs/deposit/describe-records/licenses/).

The remaining distribution decision covers the reviewed ZIP, this public
audience and the depositor attribution. This review uses the retained ZIP
receiving record. The exact candidate's internal manifest, README and
license need final review against the retained bytes before deposit.

**Candidate custody check, 2026-11-28.** The recorded recipient and rebuild
directories are absent from this checkout. The bounded search of the
accessible PeptideMT checkouts and temporary records yielded no derived
review ZIP. The upstream Zenodo archive supplies the original source;
the recipient review requires the distinct derived ZIP identified by the
recorded SHA-256. Its exact byte receipt is the remaining input for checking
the public-facing README, manifest and license.

**Shared custody follow-up, 2026-11-28.** The review ZIP is available in the
shared `local_data` tree at
`peptide-evidence-cppsite3-rebuild-2026-11-25-8nF07W/cppsite3-v1-peptidemt-352694cdedaf.zip`.
The 824,103-byte ZIP matched the recorded SHA-256. All four members passed
the ZIP integrity check, and `open_snapshot` opened the extracted SQLite
with the recorded logical identity under `MolI_dev@3.14`.
[Shared development data](README.md#shared-development-data).

### Review of the recovered archive

A temporary clone of PeptideMT from private Forgejo at
`b2843be9c4c4e8a860ba8b91e2b0e75e507bcd5e` had no checkout-local `local_data`.
On Ixtlilton, the reader rejected a missing checkout-local snapshot. It
opened the SQLite file extracted from the shared ZIP with the expected
logical identity after both file hashes matched. Python 3.14.10 from
`MolI_dev@3.14` imported PeptideMT from the clean clone. The checkout stayed
clean and the temporary files were removed.
[Forgejo workflow follow-up](https://git.uibcdf.org/MolI/MolI-git/issues/16).

The ZIP manifest matches the retained Zenodo v1 record for the DOI,
version, creators and MIT declaration. The original archive and CSV match
their recorded digests. `LICENSE-CPPsite3.txt` is byte-identical to the
upstream notice, and the manifest sizes and hashes match the shipped
SQLite and license. The README and manifest still identify the ZIP as a
private review candidate. The README calls for a file checksum, and its
example verifies the logical snapshot identity.
[Upstream deposit](https://doi.org/10.5281/zenodo.20065423).

For public packaging, propose a new ZIP with an updated README and
manifest, an explicit SQLite SHA-256 check in the example and a new outer
archive checksum. Use the verified SQLite and MIT notice as the payload
and keep the existing ZIP as the private review reference. The public
artifact version and creator list remain for investigator approval.

### Draft Zenodo record

Draft prepared on 2026-11-29.

| Field | Draft value |
| --- | --- |
| Title | CPPsite3 v1 evidence snapshot for PeptideMT |
| Resource type | Dataset |
| Version | `1.0.0` proposed for the first PeptideMT data package. Record `v1` separately as the upstream dataset version. |
| Related identifier | `10.5281/zenodo.20065423` with the relation `IsDerivedFrom`. |
| Creators | The investigators need to confirm the names and citation order for the derived deposit. |
| License | Include the verified upstream MIT notice. Confirm the license field for the assembled package, including the updated README and manifest. |
| Access | Public files proposed for the approved package revision. |

Zenodo uses the creators field to form the citation. The description and
related DOI credit the source dataset. Set the license field explicitly
once the terms for the assembled package are confirmed.
[Zenodo creators](https://help.zenodo.org/docs/deposit/describe-records/creators/) ·
[Zenodo licenses](https://help.zenodo.org/docs/deposit/describe-records/licenses/) ·
[DataCite relation types](https://support.datacite.org/docs/connecting-to-works#summary-of-all-relationtypes).

#### Draft description

This dataset is a standalone SQLite representation of the CPPsite3 v1
deposit by Nisha Bajiya, Ritu Tomer and Gajendra Raghava. PeptideMT
packages the 6,788 archived catalogue records with their source locators
and annotations. The manifest records the upstream archive and CSV hashes,
the SQLite SHA-256 and the logical snapshot identity. The archive includes
the original MIT notice. The snapshot's reviewed observation table is empty.
[CPPsite3 v1 source](https://doi.org/10.5281/zenodo.20065423).

#### Reader verification example

Run this example from the directory containing the extracted SQLite file.
The expected SHA-256 and logical snapshot identity come from the reviewed
artifact record. The packaged README can refer to the published archive
checksum once the new ZIP is fixed.

```python
from hashlib import file_digest
from pathlib import Path

from peptidemt.evidence import open_snapshot

snapshot_id = "352694cdedaf192a8880643c47d1e0e192773930e2e801db935a653f4836faed"
expected_sha256 = "0b228d3196217f2ba8f0b4a0734b3bd90b08d0299bad646fd40d6bacea328a0b"
snapshot_path = Path(f"{snapshot_id}.sqlite3")

with snapshot_path.open("rb") as stream:
    actual_sha256 = file_digest(stream, "sha256").hexdigest()
if actual_sha256 != expected_sha256:
    raise ValueError("SQLite SHA-256 does not match the reviewed snapshot")

with open_snapshot(snapshot_path, expected_id=snapshot_id) as snapshot:
    print(snapshot.id)
```

The example passed on 2026-11-29 under `MolI_dev@3.14` with Python 3.14.10.
It opened the extracted SQLite and rejected a copy with one changed byte
at the SHA-256 check. Both runs used temporary directories outside the
checkout.

#### Archive text drafts

The two text drafts `README.md` and `MANIFEST.json` are available under
`peptide-evidence-cppsite3-package-draft-2026-11-29-5hzmzkax/` in the shared `local_data`
directory. The README includes the verified file check and identifies the
upstream deposit. The manifest records the proposed package version and
the size and SHA-256 of the draft README. Its two other file entries match
the SQLite and MIT notice in the recovered review ZIP. The source metadata
and logical snapshot identity match the recovered manifest.
[Shared development data](README.md#shared-development-data).
