# Review Flags Priority Report

Source: `data/generated_imports/review_flags_import_preview.csv`

No rule data was modified, imports were not regenerated, and no Supabase writes were performed.

## Summary

- Total flags: 3,340
- High severity: 121
- Medium severity: 3,064
- Low severity: 155
- Quiz-answer flags detected: 0
- Diversity-jurisdiction related flags detected: 18

## 1. High-Risk Doctrinal Conflicts

Count: 119

Includes:

- 118 `conflicting_rule` flags.
- 1 `missing_rule_text` flag.

Examples:

- `CP-001`: six rows share the complete-diversity rule ID across master TSVs and Civil Procedure markdown sources.
- `CP-003`: three rows share the minimal-diversity rule ID.
- `CP-097`: three rows share the one-year diversity-removal rule ID.
- `CP-104`: three rows share the realignment-for-diversity rule ID.
- `K-001`: three rows share the offer/objective-intent rule ID.
- `CP-116`: one source row is missing `rule_text`.

Recommended action:

- Review high-severity conflict groups first.
- Confirm the selected preview row is the intended canonical seed row.
- For Civil Procedure markdown versus TSV conflicts, decide whether markdown is enrichment-only or whether it should override TSV rule text.
- Fix `CP-116` missing `rule_text` before treating the row as launch-ready.

Blocks Supabase dry run: partial. These do not block a staging dry run if all rows retain review flags and are imported as review-state data, but they block an approved production import.

Blocks MVP launch: yes for affected rules. Do not surface conflicting or text-missing rules as approved MVP doctrine until resolved.

## 2. Duplicate IDs Or Duplicate Rule Substance

Count: 2,911

Includes:

- `duplicate_rule` flags where the same `rule_id` appears in multiple seed files but the importer did not detect materially different rule text.

Examples:

- `EV-001` through many Evidence rows appear in master TSVs, `content/evidence/NCBE_Rules_Evidence_Updated_Full_A.tsv`, and `data/evidence_enriched.tsv`.
- `CP-116` appears in master TSVs and Civil Procedure markdown.
- Many duplicates reflect intentional source overlap between `data/ncbe_rules_master_rule_list.tsv` and `data/ncbe_rules_master_rule_list_working.tsv`.

Recommended action:

- Treat master TSV as the canonical seed unless a richer reviewed source is explicitly promoted.
- Collapse duplicate-source noise by documenting source precedence before dry run.
- Keep duplicate flags in staging so reviewers can audit provenance without blocking parser validation.

Blocks Supabase dry run: no, if uniqueness constraints use the deduped preview and duplicate flags are imported into `review_flags`.

Blocks MVP launch: no by itself. It blocks MVP only if duplicates reveal conflicting doctrine or unreviewed source precedence for a surfaced rule.

## 3. Missing Authority Issues

Count: 151

Includes:

- 150 `missing_authority` flags.
- 1 generated Real Property gap row with no canonical authority.

Examples:

- `CP-U001`: complete diversity markdown lacks a primary citation.
- `CP-U005`: supplemental limits in diversity lacks a primary citation.
- `CP-U008`: one-year diversity removal lacks a primary citation.
- `CP-001`, `CP-003`, `CP-097`, `CP-104`: diversity-related Civil Procedure markdown rows lack primary citations.
- `RP-GAP-001`: generated Real Property `Titles` gap requires verified concise rule text and authority.

Recommended action:

- Prioritize authorities for rules intended for MVP display.
- Mark NCBE outline references as scope-only, not black-letter authority.
- Do not invent citations. Leave unresolved authority as `pending_verification`.

Blocks Supabase dry run: no for staging review import, provided `authority_status` remains pending and review flags are imported.

Blocks MVP launch: yes for any rule intended to be presented as approved law. Authority gaps should not ship as approved MVP doctrine.

## 4. Cosmetic/Schema Issues

Count: 4

Includes:

- 4 `possible_outdated_file` flags for placeholder atomic-rule files with no importable rows.

Examples:

- `content/atomic_rules/const_atomic_rules.md`
- `content/atomic_rules/crim_atomic_rules.md`
- `content/atomic_rules/evidence_atomic_rules.md`
- `content/atomic_rules/property_atomic_rules.md`

Recommended action:

- Leave these as documentation stubs or archive them after confirming they are not intended seed sources.
- Do not let placeholder files drive missing-rule generation.

Blocks Supabase dry run: no.

Blocks MVP launch: no.

## 5. Safe-To-Defer Issues

Count: 155

Includes:

- 155 low-severity `doctrinal_uncertainty` flags where imported authority metadata requires human verification.

Examples:

- `K-001`: authority needs verification.
- `CP-U001`: authority needs verification.
- `CP-U002`: authority needs verification.
- `CP-U003`: authority needs verification.
- Multiple Civil Procedure markdown rows require authority review.

Recommended action:

- Defer broad verification until after high-risk conflicts and MVP rule selection.
- Keep these rows in review status during staging import.
- Promote only reviewed rules to `approved_for_mvp`.

Blocks Supabase dry run: no.

Blocks MVP launch: no for non-MVP rows, yes for any row selected as approved MVP content before verification.

## Diversity-Jurisdiction And Quiz-Answer Attention

Quiz-answer flags detected: 0.

No structured quiz-answer validation flags appear in the preview. There are no quiz-answer diversity-jurisdiction issues to resolve in this CSV.

Diversity-jurisdiction related flags detected: 18.

Important diversity-related examples:

- `CP-001`: complete diversity conflict and missing authority.
- `CP-003`: minimal diversity conflict and missing authority.
- `CP-097`: one-year diversity-removal conflict and missing authority.
- `CP-104`: realignment for diversity conflict and missing authority.
- `CP-U001`, `CP-U005`, `CP-U008`: Civil Procedure markdown rows missing citations.

Recommended action:

- Treat diversity-jurisdiction conflicts as MVP-priority review items because they are foundational Civil Procedure rules.
- Resolve source precedence and authority before any public-facing MVP presentation.
- These do not block a staging Supabase dry run if imported as flagged review data.

## Dry-Run Recommendation

A Supabase staging dry run can proceed after confirming the import process preserves:

- deduped unique `rule_id` rows,
- pending authority statuses,
- review flags,
- and non-approved status for generated or uncertain rows.

Do not perform production import or MVP launch approval until high-risk conflicts and MVP-scope authority gaps are reviewed.
