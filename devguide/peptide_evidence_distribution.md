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
| CPPsite3, Zenodo dataset v1, DOI `10.5281/zenodo.20065423` | The retained Zenodo metadata declares MIT for the dataset deposit. The pinned archive matches the deposited checksum, contains the MIT notice, and its main CSV matches the exact local pilot input. | Candidate for a separately attributed data delivery under the recorded terms. Preserve the notice and citation. Review any separately acquired annotation, structure or third-party material on its own terms. |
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
