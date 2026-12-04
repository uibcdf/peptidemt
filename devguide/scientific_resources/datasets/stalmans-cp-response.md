# Stalmans et al. CP-response compilation and negative lineage

[Section index](README.md) · [Catalogue](../README.md).

- ID: `stalmans-cp-response`
- Labels: `family:cpp`
- Source snapshot: 2026-11-28 receiving of Stalmans et al. (2013),
  PubMed Central version `PMC3739727.1`

Table S1 compiles 186 peptide records with sequence notation, source
references and a derived CP-response standardized relative to penetratin.
Table S3 interprets the study authors' qualitative descriptions.
The derived response combines measurements with different conditions
and normalization assumptions. Use the source references to recover
individual observations and assay conditions. The NLM archive supplied
the article XML, metadata and Tables S1–S3. Sizes and archive digests
were verified. The article declares a Creative Commons Attribution
licence. [Compilation](https://doi.org/10.1371/journal.pone.0071752) ·
[Table S1](https://doi.org/10.1371/journal.pone.0071752.s002) ·
[Table S3](https://doi.org/10.1371/journal.pone.0071752.s004).

## Negative records and source separation

Table S3 contains seven records with an explicit `No CPP` evaluation.
Five refer to the same Lundberg and Langel γ-secretase study. The others
are a noncanonical modified transporter (row 118) and five-residue R5
(row 136). R5 also has a `Low CPP` evaluation from a different study.
Keep both source interpretations. [Wender et al.](https://doi.org/10.1073/pnas.97.24.13003) ·
[Bodor et al.](https://doi.org/10.1211/jpp.59.8.0003).

The selected audit reused the 20 pinned collections and the [existing
sequence screen](milech-see.md#source-overlap-and-disposition). The
matches describe reference collections. Fitted-artifact exposure remains
unverified.

| Stalmans row | Evaluation attributed to Lundberg and Langel | Source audit |
| --- | --- | --- |
| 3, 5 | CPP | No hit in the inspected collections |
| 4, 6 | No CPP | No hit in the inspected collections |
| 7 | No CPP | Extended match in each predictor's inspected references |
| 8 | No CPP | Exact historical Dobchev negative |
| 9 | No CPP | Exact historical Dobchev positive and exact positive in the May CPP2Vec MLCPP reference test file |

Rows 3/4 and 5/6 form two candidate comparisons within APH-1 and nicastrin
respectively. Row 9's annotations and assay interpretation remain
separate evidence. The audit inspected the negative entries and selected
cross-references. It did not recurate all 186 study histories.

## Primary-source follow-up

Lundberg's thesis describes an eight-fragment screen and reports three
fragments with uptake at least as high as Tat. Table 3.1 gives the same
literal strings as Stalmans rows 3 and 5. Stalmans rows 4 and 6 have
derived CP-responses of 0.039 and 0.016, respectively, and Table S3
assigns both `No CPP`.
[Lundberg thesis, Table 3.1 and §4.1](https://www.diva-portal.org/smash/get/diva2%3A189894/FULLTEXT01.pdf) ·
[Stalmans thesis, chapter II, Tables S1 and S3](https://backoffice.biblio.ugent.be/download/6957781/6957782).

| Stalmans row | Published name | Printed residues | Coverage in Lundberg Table 3.1 | Human reference mapping |
| --- | --- | --- | --- | --- |
| 3 | APH-1 (85–98) | 13 | Same literal sequence | Exact APH-1A 85–97 |
| 4 | APH-1 (236–246) | 11 | Absent from this table | APH-1A 236–246 with a terminal Arg/Lys difference |
| 5 | Nicastrin (38–53) | 15 | Same literal sequence, named NCT (38–53) | Exact nicastrin 38–52 |
| 6 | Nicastrin (414–434) | 21 | Absent from this table | Exact nicastrin 414–434 |

The comparison uses the deposited polymer FASTA for human 5FN2 chains C
(APH-1A, Q96BI3) and A (nicastrin, Q92542), counting from one. The row 4
string ends in Lys where the reference has Arg246. The reference comparison
leaves the origin of this difference open. Retain the printed labels and
sequences as the original observations' identifiers.
[5FN2 entry](https://www.rcsb.org/structure/5FN2) ·
[Deposited FASTA](https://www.rcsb.org/fasta/entry/5FN2/display).

Table 3.1 identifies PL1 as `VVLYKYRSYKVI` and lists the wild-type PS1
(151–162) separately as `VVLYKYRCYKVI`. The thesis documents the Cys158→Ser
substitution and C-terminal amidation of the four listed γ-secretase
peptides. Both PS1 (151–162) variants remain unmapped in the selected
Stalmans rows 3–9. The thesis describes fluorescence in cell lysate
separately from its cargo assays. Keep the fluorophore and terminal
chemistry attached to the specific assay specimen when the source gives
them. [Lundberg thesis, Table 3.1, list of abbreviations, §§3.4.1 and 4.1](https://www.diva-portal.org/smash/get/diva2%3A189894/FULLTEXT01.pdf).

### Primary uptake plot

Figure 2 of the journal article places all eight γ-secretase fragments,
penetratin and Tat on an uptake axis in pmol per mg protein. The plotted
APH-1 85–98 bar is above APH-1 236–246, and nicastrin 38–53 is above
nicastrin 414–434. The two lower bars show a small positive response.
The plot identifies PL1 as PS-1 151–162 C–S. Figure 4 reports the separate
streptavidin cargo measurement. The public preview served Figure 2 as a
13,778-byte PNG with SHA-256
`dd35e42995e560008673602deb94bce0881f3f06f1e8dde08b0410c298276aec`.
[Publisher preview](https://link.springer.com/article/10.1007/s10989-005-9007-y) ·
[Figure 2](https://media.springernature.com/m312/springer-static/image/art%3A10.1007%2Fs10989-005-9007-y/MediaObjects/10989_2005_9007_Fig2_HTML.gif).

Stalmans Table S3 places each of rows 3 and 5 below the other in its
qualitative comments. Their derived CP-responses in Table S1 are 0.188
and 0.345, respectively. Preserve these entries as reported. The preview
supplies the primary plotted directions. Figure conditions, exact labelled
specimens, individual readings, the error-bar definition and the criterion
behind the two `No CPP` descriptions remain open before selecting a pilot.
[Stalmans thesis, chapter II, Tables S1 and S3](https://backoffice.biblio.ugent.be/download/6957781/6957782).

The DOI lookup in OpenAlex reports closed access and lists the publisher
as the only location. Crossref points to the publisher PDF and full-text
endpoints for text mining. The accessible author thesis and publisher
preview remain the sources received here. The full article or its Figure 2
legend is still needed to attach the exact conditions and error bars to
this panel. [OpenAlex DOI record](https://api.openalex.org/works/https://doi.org/10.1007/s10989-005-9007-y) ·
[Crossref DOI metadata](https://api.crossref.org/works/10.1007/s10989-005-9007-y).

### Four-record source crosswalk

The 2026-11-29 review matched the four selected Stalmans rows to the
first four entries of the retained publisher Figure 2. Stalmans cites
Lundberg and Langel as reference 26. Lundberg's thesis identifies the
same paper as Paper I, and §4.1 summarizes that study. Record the
figure and thesis as two sources for a single study.
[Publisher preview](https://link.springer.com/article/10.1007/s10989-005-9007-y) ·
[Lundberg thesis, list of publications and §4.1](https://www.diva-portal.org/smash/get/diva2%3A189894/FULLTEXT01.pdf) ·
[Stalmans et al., reference 26](https://doi.org/10.1371/journal.pone.0071752).

| Stalmans row | Primary locator | Documentary support | Open field |
| --- | --- | --- | --- |
| 3 | Figure 2, first entry. Thesis Table 3.1. | The plotted label has a corresponding thesis table entry. | Confirm the exact specimen represented by the plotted result. |
| 4 | Figure 2, second entry. | The record has a plotted response above zero. Stalmans Table S3 records `No CPP`. | Confirm the plotted specimen and the source wording behind the qualitative label. |
| 5 | Figure 2, third entry. Thesis Table 3.1. | The plotted label has a corresponding thesis table entry. | Confirm the exact specimen represented by the plotted result. |
| 6 | Figure 2, fourth entry. | The record has a plotted response above zero. Stalmans Table S3 records `No CPP`. | Confirm the plotted specimen and the source wording behind the qualitative label. |

The 2026-11-29 readback of the publisher's Table S3 PDF confirms that all
four rows cite reference 26 on page 1. Rows 4 and 6 carry `No CPP` and a
dash in the comment column. Their evaluation criterion therefore remains
unverified. Rows 3 and 5 both carry `CPP` and preserve the reciprocal
comments described above. The PLOS PDF is 481,658 bytes with SHA-256
`dabe8b6071acac8f7dc9a5376309fd42689dba94e43ba151536ae19b407dc712`.
[Stalmans Table S3, page 1](https://doi.org/10.1371/journal.pone.0071752.s004).

The publisher's Table S1 PDF repeats the same four CP-responses and
cites reference 26 in each corresponding row on page 1. The PDF is
384,337 bytes with SHA-256
`3a1224bbf9ed4325404323b05b528105c772f4bdf91310d65b74d350a41cc48d`.
Stalmans describes the CP-response as a normalized quantity. The
matching entries in S1 and S3 trace to one compiled value per row.
Keep the primary plot, the compiled response and the qualitative
evaluation attached to their source fields.
[Stalmans Table S1, page 1](https://doi.org/10.1371/journal.pone.0071752.s002) ·
[CP-response methods](https://doi.org/10.1371/journal.pone.0071752).

The Stalmans methods describe Table S3 as a compilation of qualitative
judgments. The publisher supplies the figure image in the subscription
preview. The full legend, replicate counts and meaning of the error bars
remain unverified for all four rows. The LIBRIS ISBN lookup identifies
Lundberg's thesis as record `10277882`. The complete Figure 2 legend or journal article is
the remaining source requirement for the panel review.
[Stalmans methods and supporting information](https://doi.org/10.1371/journal.pone.0071752) ·
[Publisher preview](https://link.springer.com/article/10.1007/s10989-005-9007-y) ·
[LIBRIS thesis record](https://libris.kb.se/bib/10277882).

The 2026-11-29 DOI follow-up found the exact article in Semantic Scholar
with access `CLOSED` and an empty PDF link. The OpenAIRE PID search returned
one record with a closed instance and DOI links.
[Semantic Scholar DOI lookup](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1007/s10989-005-9007-y?fields=title,isOpenAccess,openAccessPdf) ·
[OpenAIRE PID lookup](https://api.openaire.eu/graph/v3/research-products?pid=10.1007%2Fs10989-005-9007-y).

The selected lineage review used zero model calls. Independent
multi-family validation remains open.
