# Staging Import Validation Report

Validation command:

```bash
SUPABASE_TARGET=staging \
SUPABASE_PROJECT_REF=visual-mbe-prep-staging \
CONFIRM_STAGING_IMPORT=I_UNDERSTAND_THIS_IS_STAGING_ONLY \
DRY_RUN_ONLY=true \
python3 scripts/rule_ingestion/staging_supabase_dry_run.py
```

No Supabase writes were performed.

## CSV Column Consistency

All expected CSV files were readable with headers:

- `rules_import_preview.csv`: 3,051 rows
- `authorities_import_preview.csv`: 6 rows
- `rule_authorities_import_preview.csv`: 16 rows
- `review_flags_import_preview.csv`: 3,340 rows
- `review_flags_priority.csv`: 3,340 rows
- `mvp_validation_queue.csv`: 511 rows
- `mvp_blocker_triage.csv`: 266 rows

Required columns were present for all files checked by the dry-run script.

## Required Field Presence

Blocking issues: none.

Resolved metadata fixes:

- `CP-022_ Venue: General Rule` now has `rule_name=Venue: General Rule`.
- `CN-055L` now has `rule_name=Federal Question Jurisdiction`.

Warning:

- `CP-016A` has empty `rule_text`; keep review-blocked and do not approve for MVP.

## Parent-Child Integrity

- Parent-child links present in `rules_import_preview.csv`: 2,100.
- No missing `parent_rule_id` targets were reported by the dry-run script.

## Duplicate Rule IDs

- No duplicate `rule_id` values were reported in `rules_import_preview.csv`.

## Orphaned Authorities

- `rule_authorities_import_preview.csv` references existing `rule_id` and `authority_id` values.
- No orphaned rule-authority rows were reported.

## Orphaned Review Flags

- Review flags with nonblank `rule_id` reference existing rules.
- File-level review flags with blank `rule_id` are expected for placeholder source files.

## Invalid Taxonomy Types

No invalid taxonomy types were reported.

Allowed taxonomy types:

- `umbrella_concept`
- `core_doctrinal_rule`
- `atomic_rule`
- `exception`
- `element`
- `limitation`
- `trap`
- `clarification`
- `timing_rule`
- `procedural_rule`
- `jurisdiction_rule`
- `evidentiary_rule`
- `burden_shift`
- `defense`
- `presumption`

## Malformed Citations

The dry-run script does not attempt legal citation parsing. Current citation state remains authority-review driven:

- `pending_verification`: 3,036 rules
- `imported_pending_review`: 15 rules

No rule should be promoted to verified during staging import.

## Missing Review Statuses

No missing `review_status` values were reported.

Rule review statuses:

- `imported_existing`: 3,050
- `generated_needs_review`: 1

## MVP Blockers

- MVP blocker triage rows: 266
- Rows blocking Supabase dry run: 0
- Rows blocking MVP launch: 266

## Validation Decision

Staging import mechanics now validate successfully. Import mechanics blockers: 0.

The dry-run script still reports the expected `CP-016A` empty `rule_text` warning. Keep that row review-blocked and do not approve it for MVP unless rule text is supplied and reviewed later.
