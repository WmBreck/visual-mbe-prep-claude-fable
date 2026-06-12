# Authority Validation Strategy

Source files reviewed:

- `data/generated_imports/rules_import_preview.csv`
- `data/generated_imports/authorities_import_preview.csv`
- `data/generated_imports/rule_authorities_import_preview.csv`
- `data/generated_imports/review_flags_import_preview.csv`
- `data/generated_imports/mvp_validation_queue.csv`
- `data/generated_imports/review_flags_priority.csv`

No Supabase writes were performed.

## Current Authority Coverage

- Total rules in preview: 3,051
- Rules with primary citation present: 15
- Rules with no primary citation: 3,036
- Rules with `authority_status=verified`: 0
- Rules with `authority_status=pending_verification`: 3,036
- Rules with `authority_status=imported_pending_review`: 15
- Authority records in preview: 6
- Rule-authority links in preview: 16

The preview has authority scaffolding, but no rule is currently verified. The system should treat every rule as needing authority review before approval.

## Rules With Verified Authority

Count: 0

No rule currently has `authority_status=verified`.

Recommended action:

- Do not mark any rule `approved_for_mvp` based solely on current preview metadata.
- Add a future authority-verification pass that updates `authority_status` only after a human or reviewed AI workflow confirms the citation supports the exact rule text.

## Rules With Pending Authority

Count: 3,051

Includes:

- 3,036 rules with `pending_verification`.
- 15 rules with `imported_pending_review`.

Recommended action:

- Validate authority for MVP taxonomy candidates first: `umbrella_concept` family anchors and `core_doctrinal_rule` rows.
- Keep pending rows importable only as review-state data.
- Preserve `review_flags` through staging import so authority gaps remain visible.

## Rules With No Authority

Count: 3,036

Most rows have broad `authority_type` labels but no `primary_citation`. These labels are useful for routing review but are not sufficient legal authority.

Recommended action:

- For Civil Procedure and Evidence, prefer canonical rule text sources: FRCP, FRE, and relevant U.S.C. provisions.
- For Contracts, prioritize UCC Article 2 where applicable, then common-law/Restatement placeholders pending review.
- For Constitutional Law and Criminal Procedure, require case/statutory authority verification before MVP approval.
- For generated gap rows, use NCBE outline only as scope authority, never as proof of black-letter rule text.

## Authority Types Present

Rule-level authority type labels:

- Federal Rules of Civil Procedure & Federal Jurisdiction Statutes: 566
- Federal Rules of Evidence: 466
- U.S. Constitution & Supreme Court Case Law: 424
- Common Law Torts: 365
- Common Law Contracts & UCC Article 2: 363
- Common Law Criminal Law & Model Penal Code: 332
- U.S. Constitution & Federal Rules of Criminal Procedure: 303
- Common Law Property: 210
- Blank: 21
- Scope authority: 1

Authority-record categories:

- `canonical_rule_text`: 5
- `scope_authority`: 1

## High-Risk Subjects Needing Priority Review

Priority should be driven by conflict density, MVP relevance, and authority gaps.

1. Civil Procedure
   - 851 review flags.
   - 118 high-risk conflict/missing-text flags.
   - Includes foundational diversity, removal, jurisdiction, venue, and procedure rules.
   - Several visual assets are tied to early Civil Procedure rules, increasing MVP exposure risk.

2. Contracts
   - 365 review flags.
   - Includes `K-001` high-risk conflict.
   - Needs UCC/common-law routing before approval.

3. Real Property
   - 212 review flags.
   - Includes generated gap `RP-GAP-001` for Titles, requiring human approval and verified authority.

4. Evidence
   - 472 review flags.
   - High duplicate volume from overlapping TSV sources.
   - Needs citation alignment, especially where enriched evidence citations may not match rule substance.

## MVP-Specific Validation Recommendation

The MVP validation queue contains 511 taxonomy-tier candidates:

- Critical: 119
- High: 390
- Medium: 2
- `umbrella_concept`: 383
- `core_doctrinal_rule`: 128

All 511 MVP taxonomy candidates currently lack verified authority.

Recommended MVP sequence:

1. Resolve `critical` MVP candidates first, especially Civil Procedure conflicts and missing text.
2. Validate the early image-backed Civil Procedure rules (`CP-001` through `CP-008`) before any public-facing use.
3. Verify authorities for all `umbrella_concept` and `core_doctrinal_rule` rows selected for MVP display.
4. Keep unverified rows out of `approved_for_mvp`.
5. Use staging Supabase only for review-state import until authority validation is complete.

## AI-Assisted Validation Workflow

An AI-assisted reviewer can help by producing structured validation notes, but final legal approval should remain human-reviewed.

For each MVP candidate:

1. Read `rule_text`, `rule_name`, `subject`, `authority_type`, and any citation fields.
2. Locate canonical authority or mark `authority_status=pending_verification`.
3. Compare rule text to authority for:
   - overstatement,
   - missing exception,
   - outdated doctrine,
   - mismatched citation,
   - subject-scope mismatch.
4. Produce one of:
   - `verified_as_written`,
   - `needs_citation`,
   - `needs_rule_text_revision`,
   - `conflicts_with_source`,
   - `not_mvp_ready`.
5. Do not invent citations or final doctrine.

## Dry-Run Position

A staging Supabase dry run is reasonable if the import preserves pending statuses and review flags. A production import or MVP launch approval is not appropriate until MVP taxonomy-tier conflicts and authority gaps are resolved.
