# Scientific resource catalogue instructions

Follow [the developer-guide instructions](../AGENTS.md), the root `AGENTS.md`
and the [MolSysSuite guide](../../MOLSYSSUITE_GUIDE.md). The investigators approved
this directory as the working PeptideMT catalogue in the Forgejo checkout.
PeptideMT maintainers own the catalogue and its vocabulary. [Decision](../decisions.md).

## Consult the catalogue

Start at [README.md](README.md) for views by resource type and family. Open the
relevant card for its source, evidence level and links to exact PeptideMT work.
Search by name, alias, DOI, upstream repository or the controlled labels. Read
the linked technical or scientific record before relying on a reported result
or an accepted scope. Use [provenance.md](provenance.md) to trace historical
Discussions and distinguish captured publications from planned entries.

## Add or update a record

1. Search all three sections by name, alias and source identity. Update the
   existing record when the subject is the same. Keep distinguishable variants
   under a shared card when they describe versions of one resource. Give an
   independently maintained successor its own card when its identity or
   applicability warrants separate stewardship.
2. Choose `tools/`, `datasets/` or `literature/` by subject and read that
   directory's `AGENTS.md`. Use a stable descriptive filename and ID. Use one
   card for a resource across all families. Write in English. Keep the name,
   local labels, source basis and reviewed date or revision easy to find.
3. Cite primary sources and describe the scope, access, reuse terms, evidence
   and limits. Record unknowns explicitly. Separate repository claims, papers,
   local source inspection, executed qualification and investigator acceptance.
   Cite an existing decision and its exact boundary when reporting acceptance.
4. Update the relevant index and family views. Link related cards in both
   directions where useful and state what each relationship establishes. Keep
   inherited data, validation subsets and contextual citations distinct. Update
   the provenance map when recovering or correcting a historical identity.
5. Check relative paths, fragments, duplicate identities, index coverage,
   evidence/status wording and whitespace. Preserve older evidence and annotate
   superseded or deferred entries with a date, reason and revisit condition.

Use the `Labels:` line in cards for the local `family:amp`, `family:cpp`,
`role:generation`, `role:prediction` and `role:search` vocabulary. More than one
family or role may apply. Add a new label with maintainer agreement and a clear
definition. A missing family tag can mean broader scope or incomplete review.

## Governance

The Markdown record holds maintained knowledge. Use a Forgejo PR for review
when sharing a change, a concrete owning issue for a question requiring action
or a decision, and the relevant scientific or decision document for its durable
disposition. Link both ways under the [reporting protocol](../reporting_protocol.md).
Transfer useful answers to the appropriate maintained guide. Use the applicable
release or documentation route for announcements. Keep published discussions
and issue identities distinct.

Keep original exports, native comments, receipts, private inputs and restricted
assets in their approved custody. Store curated summaries and source references
here. Treat old GitHub URLs as provenance under the current access restriction.
Follow the repository's authorization and CI rules before any remote write. A
catalogue entry confers navigation and source context. Scientific admission,
integration, installation and execution each follow their own work order.
