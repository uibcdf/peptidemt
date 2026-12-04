# Experimental AMP and hemolysis reference review

**2026-12-01. Documentary and model-free checks complete.** A retrospective
case would test whether the evidence PeptideMT presents for activity and
hemolysis can be interpreted against measurements on the same specimen. The
[saved H4 case](evaluation_and_selection.md#executed-assessment-of-saved-h4-views--2026-11-30)
supplies paired Macrel score changes, so it exercises policy replay. The new
question requires paired experimental observations. The investigator still
chooses the decision policy and the handling of missing evidence.

## Equinin B series

Staropoli et al. report ten fragments or derivatives in Table 1 and describe
human erythrocyte hemolysis for the same ten compounds in §2.2, Figure 2 and
§3.3.2. This is a single related series with limited endpoint coverage.
[Primary article, DOI 10.3390/md24010046](https://pmc.ncbi.nlm.nih.gov/articles/PMC12842892/).

| Evidence | Finding and consequence |
| --- | --- |
| Specimen crosswalk | All ten Table 1 letter strings are distinct and agree in order with Appendix Table A1. Appendix item 8 repeats the `EB2-K` label of item 6. Its letter string corresponds to `EB2-C` in Table 1 and §3.2. Retain the original labels and the conflict. |
| Activity definitions | Table 1 labels both columns `MIC90` in µg/mL. The prose gives corresponding values in µM and §3.3.1 describes a growth-based MIC. The source does not resolve whether the table heading or the prose governs the observations. Keep the printed endpoint, units and qualifiers with their source locations. Defer conversions and activity-to-hemolysis ratios. |
| Activity coverage | Nine of ten *E. coli* observations and eight of ten *S. epidermidis* observations are right-censored at the printed upper limit. One of the two *S. epidermidis* observations within range is an interval. Preserve both forms of uncertainty. |
| Hemolysis coverage | Figure 2 and §2.2 report a pooled human erythrocyte assay and describe detectable hemolysis for one compound. The remaining nine have a reported non-detection through the tested range. Keep the range and source attribution. A quantitative HC50 or an exact zero cannot be assigned from that description. |
| Chemistry | Six letter strings contain cysteine. The paper reports evidence of disulfide formation, while the molecular forms present in the assays remain unresolved. Four records are cysteine-free. Wang resin is consistent with a free C-terminal carboxyl group by inference from the synthesis description. Specimen identity and admission remain separate checks. Only one of the four cysteine-free records has a result within range in the more informative activity column. |

The publisher's supplementary ZIP contains one 31-page PDF with synthesis,
spectroscopy and mass spectrometry. Its inventory and extracted searchable text
did not supply a numeric hemolysis table or reconcile the MIC reporting. The
NCBI ZIP endpoint returned HTML and the article's publisher link returned HTTP
403 before the publisher's asset host supplied the archive. Archive SHA-256
`79333ef97b4e00829dc99f68a701905db2004fa049012dcd067b1b82dc3848fd`.
[Publisher supplement](https://mdpi-res.com/d_attachment/marinedrugs/marinedrugs-24-00046/article_deploy/marinedrugs-24-00046-s001.zip).

The current Macrel route assesses compatible canonical letter strings and
maintains explicitly annotated chemistry as unassessed. The Table 1 and A1
agreement supports a literal evidence crosswalk. Assay-form equivalence and a
chemical admission decision need separate evidence.
[Macrel scope and received bundle](w3_assessment.md) ·
[Increment-1 input contract](v0_1_increment_1.md).

## Known-source sequence check

Using the [C0 receipt](evidence/hydramp_C0_data_audit.json), received the exact
10,676,535-byte historical `original_data.zip` member in memory from the
shared migration archive. Its SHA-256 was
`1994b741a1dfef7842dda15bbdaa26877d23d0991583b9af7d3e1273964206c6`.
Verified the size, hash and row count of each of the thirteen inventoried pools.
Read the CSV sequence fields literally and used PeptideMT's MolSysMT FASTA
transport for FASTA. Compared all ten Table 1 strings for equality with the
full strings in every record. **Zero of ten matched any record in any of the
thirteen pools.** The ordered compact UTF-8 JSON array of pairs of printed
Table 1 labels and letter strings has SHA-256
`004b73f486ef207fc410df1f7aca05302a8093c8a9061df3ce3cd17e43bdc156`.

The check used `MolI_dev@3.14` (Python 3.14.10) with PeptideMT and MolSysMT
from their editable checkouts. Under the D49 technical authority the serial
check used CPU 0, one numerical thread, an 8 GiB virtual-memory limit, a 25 s
wall timeout and an 8 GiB available-host-RAM guard. The shell reported 2.19 s
elapsed. Peak Python RSS and peak archive-child RSS were about 148 and 22 MiB,
respectively. Model loads and calls were zero.

The HydrAMP result covers the thirteen known full-string pools. Exposure to
related sequences or fragments and the fitting membership of particular
checkpoints remain unresolved. Macrel exposure was **not measured**. Its
publication describes classifier training and benchmarking, and the catalogue
has no received split linked to the exact AMP and hemolysis heads in the W3
bundle. Treat the provenance of each head separately.
[HydrAMP exposure review](hydramp_external_data_readiness.md#checkpoint-exposure-narrower-known-facts) ·
[Macrel dataset record](scientific_resources/datasets/macrel-data.md) ·
[Macrel primary publication](https://doi.org/10.7717/peerj.10555).

## Route to a retrospective panel

Keep Equinin B as a worked case for mapping specimens and representing censored
or conflicting observations. A quantitative comparison requires a primary
resolution of the activity definition and a usable hemolysis observation for
the same assayed form. The VFR12 series pairs MIC and a 10% hemolysis endpoint
in Table 2, but uses a sheep erythrocyte assay, includes stereochemical
variants and reports amide resin. C-terminal amidation is inferred from that
method. Keep these specimens and assay conditions distinct from Equinin B.
[VFR12 primary article](https://www.nature.com/articles/s41598-025-24789-9).

Use the QMAP release to locate possible primary observations. It includes
chemistry annotations and published similarity-aware splits, pools MIC by
species, and may average hemolysis measurements. Its five splits overlap and
were prepared for regression. The [QMAP to DBAASP check](#qmap-to-dbaasp-check)
below verifies five database links and identifies which parts of the record
still need primary-source review.
[QMAP primary article](https://doi.org/10.1038/s41598-026-56004-8) ·
[QMAP dataset revision](https://huggingface.co/datasets/anthol42/qmap_benchmark_2025/tree/cf5ff24fd963f293ff4bc24e5933b411bec1bf33).

Before commissioning a comparison, review an informative set of matched
observations, define the descriptive question and check what training evidence
is available for both Macrel heads. Conclusions across families would need
evidence from multiple families. Keep both measured endpoints and both model
outputs identifiable. The review establishes no new cutoff, model acceptance,
performance estimate or default selection policy.

## QMAP to DBAASP check

**2026-12-01. Five database links verified.** The retained 16 KiB prefix of the
pinned QMAP `dbaasp.json` contains eleven complete records. Four have both a
populated `targets` object and a non-null `hemolytic_hc50` field. The check
retrieved those four and the first record, which has a null hemolysis field.
The resulting prefix ordinals are 1, 2, 5, 6 and 9. This selection checks
traceability in the prefix. It supplies no estimate of coverage in the release.
[DBAASP REST interface](https://www.dbaasp.org/api?page=rest) ·
[DBAASP V4 reference](https://doi.org/10.1093/nar/gkag1050).

| Check | Observed result |
| --- | --- |
| Entry identity | All five QMAP integer IDs match the returned DBAASP IDs and exact letter strings. The N- and C-terminal labels also agree, including absent annotations. |
| Chemistry coverage | One entry has an empty QMAP `bonds` list and five DBAASP coordination-bond records. Check the full native chemistry before assigning a specimen or assessing whether a sequence-only view is applicable. |
| Assay records | The five cards contain 107 rows explicitly labelled MIC and 22 rows grouped as hemolysis, including 21 with human cell labels. All 129 rows carry the parent peptide ID. The control has no hemolysis rows. |
| Endpoint and censoring | DBAASP retains separate group and literal endpoint fields, concentration text and units. Some MIC concentrations carry inequality qualifiers. Nine human hemolysis rows have an exact 50% endpoint label inside the broader `50-60% Hemolysis` group. Retain the literal endpoint and the group separately. The inspected QMAP hemolysis lists contain scalars with no per-value citation. |
| Citation and conditions | Each of the four paired cards has at least one shared numbered MIC and human hemolysis reference. Two still share a reference after restricting the hemolysis side to the literal 50% endpoint. The human hemolysis rows in one paired card lack all three inspected pH, ionic-strength and salt fields. A shared reference warrants checking the original specimen and conditions. |

The numbers are local to each card. They cover the one-based positions of the
`articles` array in all five responses and differ from the articles' internal
IDs. The positional interpretation gives two possible primary publications for
the same-reference 50% cases. Their titles and years were corroborated. One
DBAASP journal label says *FASEB J*, while the publisher identifies the paper as
*FEBS Journal*. The accessible records did not resolve both assay rows to the
exact assayed forms in the primary tables. Neither pair enters an evaluation
panel at this stage.
[2006 publisher record](https://doi.org/10.1111/j.1742-4658.2006.05261.x) ·
[2009 PubMed record](https://pubmed.ncbi.nlm.nih.gov/19793185/).

The shared PeptideMT data directory holds the exact prefix, five JSON responses
and per-response byte counts and hashes under
`local_data/qmap-dbaasp-provenance-2026-12-01`. The receiving receipt has
SHA-256 `06d5a939d8b778881c65a204b00cca74b18dd0d2eb2b1c4efcd9ba0825c7b8e1`.
The QMAP prefix SHA-256 is
`7bbcd38d6de827063e520d1a84796c78d8f673731525d8d7a4e565bfcc67a8b5`.
Five serial read-only requests completed in 4.61 s under D49 using Python
3.14.10 in `MolI_dev@3.14`, CPU 0, an 8 GiB available-host-RAM guard, a 44 s
wall limit and 256 KiB per response. The received bytes were verified on copy
to shared custody. DBAASP's terms require acknowledgement of the database
when its data are used in public material. QMAP-specific redistribution terms
remain unverified. [DBAASP terms](https://www.dbaasp.org/terms-and-conditions).

The [primary assay and training-source follow-up](#primary-assays-and-macrel-training-sources)
below checks both leads against the accessible primary publications and the
original HemoPI-1 Main files.

## Primary assays and Macrel training sources

**2026-12-01. Primary assay crosswalk and literal HemoPI-1 check.** This
follow-up reuses the exact received DBAASP responses at QMAP prefix ordinals
2 and 5. The private receiving receipt was checked before using their letter
strings. Each publication uses the parent name for the form traced here.

| Record | Primary-source crosswalk | Remaining limits |
| --- | --- | --- |
| 2006, ordinal 2 | The parent's Table 2 letter string matches DBAASP. Table 3 places the MIC and hemolytic EC50 in the same specimen row. The methods identify human erythrocytes and define this EC50 by 50% lysis. Three MICs match DBAASP by strain, concentration and printed molar unit. The human hemolysis row agrees in endpoint, concentration and unit. | A fourth primary MIC strain has no corresponding MIC row under that card reference. The sequence crosswalk establishes the reported parent identity. Unstated chemistry details remain unknown. |
| 2009, ordinal 5 | The primary abstract supplies the parent letter string and explicitly reports C-terminal amidation. Both agree with the native card. | The primary tables were unavailable through the reviewed sources. Exact strain-specific MIC and human hemolysis correspondence remain open. Keep the explicitly amidated specimen distinct from a canonical sequence assessment. |

[2006 primary article, Tables 2–3](https://febs.onlinelibrary.wiley.com/doi/10.1111/j.1742-4658.2006.05261.x) ·
[2009 primary abstract](https://pubmed.ncbi.nlm.nih.gov/19793185/) ·
[Increment-1 chemistry scope](v0_1_increment_1.md).

The 2020 Macrel article names HemoPI-1 Main for its hemolysis classifier. Read
the original author-hosted positive and sampled-negative FASTA files through
PeptideMT's existing MolSysMT transport. Both contain the expected 442 records.
**Zero of the two letter strings occur in either file.** This measures exact
full-string exposure to two documented historical source lists. Chemical
identity, related sequences, historical input transformations and actual
fitting membership of the [W3 Macrel 1.6.1 bundle](w3_assessment.md) remain
separate questions. [HemoPI-1 Main source](https://webs.iiitd.edu.in/raghava/hemopi/datasets.php) ·
[Original Macrel publication](https://pmc.ncbi.nlm.nih.gov/articles/PMC7751412/).

For the AMP predictor the publication describes an AmPEP-derived, deduplicated
training set. The ZIP central directories for versions 0.4.0 and 0.6.1 contain
144 and 125 archive entries. Both list training scripts and instructions.
Training sequences and fitting manifests remain unavailable in both indices.
The check read only archive index bytes. The paper and archives establish source lineage for the historical
work. Exact AMP exposure for either case and the link from those historical
inputs to the installed 1.6.1 heads are unresolved.
[AmPEP paper](https://doi.org/10.1038/s41598-018-19752-w) ·
[Macrel 0.4.0 archive](https://doi.org/10.5281/zenodo.3712125) ·
[Macrel 0.6.1 archive](https://doi.org/10.5281/zenodo.4147382).

The comparison ran under D49 in `MolI_dev@3.14` (Python 3.14.10) on CPU 0
with one numerical thread, an 8 GiB available-host-RAM guard and an 18 s wall
limit. The local comparison completed in 0.94 s with about 99 MiB peak RSS.
It used zero model calls. The shared data directory retains the aggregate
receipt and archive index snapshots under
`local_data/macrel-provenance-2026-12-01`. The receipt SHA-256 is
`557ba1b9d8ba12a4ab9e5abb143a2349d3168dbb6b739485593f93fcb2b65808`.

| Author-hosted list | Bytes | SHA-256 |
| --- | ---: | --- |
| HemoPI-1 Main positive | 16,356 | `7e59f6f1b73bb681b7e0a3be6acfb811ccdfbfbcbeb94641ba264b4baff34a76` |
| HemoPI-1 Main sampled negative | 16,627 | `ac422da76e9c48f55f56de5abb2d169ad97f928d01835ece00c2bcd8f2477de4` |

The 2006 specimen now supplies a documented example for checking the receiving
of paired experimental endpoints. The comparison leaves independence,
provider applicability and any decision policy open for scientific review.

## Paired observations through the evidence reader

**2026-12-01. Private, model-free readback verified.** Opened a version-1
SQLite snapshot of the received 2006 DBAASP record through the public
`peptidemt.evidence` API. The snapshot exposes selected-row coverage for one
native record. The authors' Table 3 crosswalk supports four linked observations
on the reported parent specimen. [Primary article](https://doi.org/10.1111/j.1742-4658.2006.05261.x) ·
[Reader contract](peptide_evidence_public_api_proposal_2026_11_24.md#returned-evidence).

| Readback | Verified result |
| --- | --- |
| Native record | Exact sequence lookup and native locator lookup return the same record. The original fields, reported specimen link and explicitly unknown chemistry survive save and readback. |
| Three MICs | Each observation retains its own strain, original concentration string and unit, and native assay row and reference. Two MIC concentration strings retain trailing whitespace in `raw`. Each `value` contains the decimal text with surrounding whitespace removed. The fourth MIC in the article remains outside the matched observations. |
| Human hemolysis | The fourth returned observation retains the hemolytic EC50, the source's literal 50% endpoint label, the human cell label and the reported concentration and unit. |
| Version and replay | A fresh process opened a relocated copy with the expected snapshot ID. All four observation payloads and their subject references matched the saved expectations. An unreceived source version returned unavailable coverage, and a wrong snapshot ID was refused. |

The probe used the existing evidence validator and SQLite test writer for an
isolated artifact. The public reader opens such a prepared artifact. The
maintainer assembler still takes the fixed CPPsite3 and curated pilot inputs.
A reusable DBAASP intake route would need a reviewed source mapping. This
check establishes readback for the four matched observations. Scientific
eligibility and interpretation of the measurements remain under the
[primary-source review](#primary-assays-and-macrel-training-sources).

The probe and the receiving receipt are in shared custody under
`local_data/amp-hemolysis-receiving-2026-12-01`. A serial D49 check used
`MolI_dev@3.14` (Python 3.14.10 and SQLite 3.54.1), CPU 0, one numerical
thread, an 8 GiB host-RAM reserve and a 12 s wall limit per process. Build and
replay completed in 0.56 s in the shell check. The reader peaked at about
31 MiB RSS and made zero model calls.

- Logical snapshot ID `f4c10d073760a4ec7d5e5fd59dd76babc456a5e5c127f68fb5aa69abed22e704`
- SQLite SHA-256 `925caa770f809ee44c5cf00ab07a753013f114625873f595e1092ea20a563dda`
- Readback receipt SHA-256 `8fb1dc3969dfcc7b8dec2a41dd881395a3b946c874f1fafedcb68542b80bdc16`

## Proposed DBAASP intake for local captures

**2026-12-01. Proposed scope with a five-card private probe.** Prepare a
researcher-selected subset from already captured DBAASP JSON responses. Keep
the exact source bytes in the shared data directory. Verify the receipt and
response digests before assembly, then bind the ordered capture to the source
version in an ordinary version-1 evidence snapshot. The native accession is
the record locator. Retain the numeric ID and check it against the captured
request. Use `selected_rows` for coverage. The [existing reader](peptide_evidence_public_api_proposal_2026_11_24.md#first-interface-for-researchers)
opens the resulting artifact without a schema change.

| Part | Proposed behavior |
| --- | --- |
| Native record | Retain the complete JSON object with its original strings, nulls, empty fields, arrays and names. A card with an empty native name remains retrievable by accession. If a display label is needed, the accession is already available separately. |
| Sequence and specimen | Use an explicitly reviewed literal index key and specimen mapping where supplied. Preserve the reported termini, bonds and other chemistry in the original fields. Missing annotations remain unknown. Cards outside the mapping remain retrievable by native locator. |
| Assay rows | Preserve each native activity collection and occurrence. A reviewed observation identifies the parent accession, native collection and assay row ID, plus its source reference and endpoint. Keep activity measures, strains and cell types distinct. Preserve the original reference text even when a publication link is unresolved. |
| Quantities | Preserve the concentration text and unit. A reviewed scalar or bound can use the existing measurement fields. Keep intervals and `±` expressions in the native fields until their reported meaning has been reviewed. The syntax alone cannot establish the meaning of the uncertainty. |
| First receiving case | Reuse the four reviewed 2006 observations. Check all five original cards, selected-row coverage, the native accession lookup and exact replay. Refuse a changed capture, duplicate accession or observation assigned to a specimen outside its reviewed mapping. |

The five byte-verified cards contain 184 `targetActivities` rows and 27
`hemoliticCytotoxicActivities` rows. Concentration text includes 106 point
tokens, 32 one-sided bounds, 62 `±` expressions, nine simple intervals and
two other forms. Two rows have no declared unit and one reference is more
complex than a single in-range ordinal. Three cards report a C-terminal
annotation and one has coordination-bond records. These counts describe the
retained subset. [Native capture and terms](#qmap-to-dbaasp-check).

The first build attempt exposed a mismatch between the pilot validator and
the public reader. One real card has empty `name` and `majorName` fields. The
older pilot requires a nonempty original name. The private probe retained the
empty fields and verified that the public reader recovers the card unchanged
by accession. For the future intake, accept empty source names on raw cards
while retaining the accession and native identity requirements.

The probe staged five original records, one indexed record and four reviewed
observations using the existing version-1 test writer. The four other cards
remained retrievable by native locator with all original fields, including the
compound concentration expressions. The existing validator rejected an
attempt to attach a reviewed observation to an unassigned specimen. This is
readback evidence for a private fixture. A reusable maintainer intake command
and broader source or assay mappings remain for review.

The serial D49 replay on CPU 0 used one numerical thread, an 8 GiB host-RAM
reserve and a 15 s wall limit under `MolI_dev@3.14`. It completed in 0.28 s
with about 46 MiB peak RSS and zero model calls. The probe, snapshot, native
shape counts and receipt are in `local_data/dbaasp-intake-review-2026-12-01`.
The snapshot ID is `f5638b21a2cff1d4abccf3a41dedcdb505176bffae68bf6273c6fee4b4d5f507`.
The receipt SHA-256 is `ce6d3b7a303b002f88219e9b4d82b40cd4a14c8fd1e32a638e55960685b9c3ed`.

## Implemented local DBAASP intake

**2026-12-01. Maintainer command and five-card receiving verified.** The
[intake command](../devtools/dbaasp_evidence_intake.py) prepares an independent
version-1 SQLite artifact from local JSON captures. It reuses the evidence
validator and SQLite writer. The DBAASP route allows empty source names and
keeps the native fields in full. Observations and sequence lookup require an
explicit review in the input. The import performs no network acquisition.

Run from the checkout using the reviewed manifest digest.

```bash
python -m devtools.dbaasp_evidence_intake capture.json snapshots \
    --manifest-sha256 "$reviewed_manifest_sha256"
```

Use a JSON manifest with `schema` set to `peptidemt.dbaasp_capture@1` and a
nonempty ordered `cards` list. Each entry supplies `path`, expected integer
`id` from the request, and the capture's `sha256`. Relative paths resolve from
the manifest directory. The command applies the pilot's 2 MiB limit per
manifest or card and 12 MiB for the selected card bytes in total.

An optional `review` supplies a `sequence` exactly equal to the canonical
native string, a `specimen` with `chemistry` and `unknown` fields, and an
ordered `observations` list. Each observation supplies the native
`collection` (`targetActivities` or `hemoliticCytotoxicActivities`), integer
`row_id`, exact native `reference`, reviewed `endpoint`, and `conditions`
containing `primary_source`. The command checks the native row's peptide ID
and preserves its full native data. Observation IDs combine the accession,
collection and row ID. Concentration text and units survive verbatim in the
native field and in each reviewed scalar or one-sided bound. Compound forms
remain available in the original card and are refused as scalar observations.
[Invented manifest and rejection controls](../tests/test_dbaasp_evidence_intake.py).

The command reports the manifest pin, logical snapshot ID, path, source
coverage and observation count. The source version binds the ordered request
IDs and response hashes. Moving the local inputs preserves the source
identity. Retrying the same input verifies and reuses the existing artifact.
The [public reader](peptide_evidence_public_api_proposal_2026_11_24.md#first-interface-for-researchers)
loads it by expected snapshot ID. Every retained card can be retrieved by
native accession, including cards without a reviewed sequence key.

The normal command used the five previously received cards and the four
previously reviewed observations. A second run reused the identity. A fresh
reader opened a relocated copy and verified all 211 native assay rows,
including 62 `±` expressions and nine intervals. It matched the prior four
observations' endpoints, measurements and native assay rows. The focused
evidence suite passed 49 tests, covering invalid pins, duplicate cards and
changed assay links as well as the existing evidence routes.

The serial D49 check used `MolI_dev@3.14`, Python 3.14.10, CPU 0 and one
numerical thread. The command and replay had a 15 s limit per invocation.
The last reader used about 32 MiB peak RSS and zero models. The reviewed input,
snapshot and receipts are in `local_data/dbaasp-local-intake-2026-12-01`.
Broader source and assay mappings remain for scientific review.

- Manifest SHA-256 `95c5e637245f093619636a5cad19c2b19dde3a14bcc9b439adda909bcb7bdcb1`
- Snapshot ID `faf91ff496e911ccb0bbe9a190631e318781af03dd2bda7188ba4b5ce8303ebb`
- SQLite SHA-256 `159b05391909f460a40b2806d90329b57bc816566be97fd89b3eece071506175`
- Readback receipt SHA-256 `47112a3c7b1003644f49eecae43f0a97ef37e05bc9b16024efab56d92fee7bb4`

## Combined local evidence snapshot

**2026-12-01. Four-source local composition and readback verified.** The
[maintainer command](../devtools/peptide_evidence_multisource.py) combines
two or more prepared version-1 evidence snapshots with disjoint source IDs
and observation IDs. Each input supplies a path, expected logical ID and
file SHA-256. The command checks the file pins and uses the public reader
to verify each input before assembly. The combined manifest records the
input IDs in order. The command receipt records their file digests.

```bash
python -m devtools.peptide_evidence_multisource combine \
    --input "$baseline_path" "$baseline_id" "$baseline_sha256" \
    --input "$dbaasp_path" "$dbaasp_id" "$dbaasp_sha256" \
    --store "$candidate_store"
```

The source manifests, record references, native fields, observation payloads
and their links are carried over unchanged. Source and record order follow
the inputs, with records renumbered internally. Duplicate source or
observation IDs stop assembly before a candidate is written. Logical IDs are
independent of input paths. An existing verified candidate with the same ID
is reused. Open the combined file explicitly through `open_snapshot` with its
expected ID to query it with the existing source selectors.

The held [three-source snapshot](peptide_evidence_multisource_contract_2026_11_24.md#offline-reconstruction-from-retained-inputs)
and the new [DBAASP snapshot](#implemented-local-dbaasp-intake) yield
**6,796 source records and seven observations**, in the source order CPPsite3,
Wender, HydrAMP and DBAASP. A fresh reader on a relocated copy matched both
inputs' complete stored payloads, each source's scoped query and all unindexed
native locators. An all-source lookup of the reviewed DBAASP sequence returned
one hit and the four previously reviewed measurements. The second assembly
reused the candidate. Both input files still match their original digests.
The focused evidence suite passed 54 tests, including collision and pin
refusal controls.

The run used `MolI_dev@3.14` with Python 3.14.10, CPU 0 and one numerical
thread. Each serial command had a 30 s wall limit. The reader reached about
65 MiB peak RSS and used zero models. The combined snapshot and receipts are
in `local_data/peptide-evidence-dbaasp-combined-2026-12-01`. Its use and terms
remain those of its individual received sources in local custody.
[Source reuse terms](peptide_evidence_distribution.md).

- Snapshot ID `dd2d91888b2f976c5a6dc4d8e92d3cc6a7cd42f011fa5decfdb8e17ed067c36e`
- SQLite SHA-256 `13fb18dd83b69c6f8e73c6a99fe8f7c9b3e8e0515e6f6652e4e82bddae660ab4`
- Readback receipt SHA-256 `b2194716a2e9dcdf761f7a9037bb9e8485af8fdffdac659fcd99dbcf93bf3a08`
