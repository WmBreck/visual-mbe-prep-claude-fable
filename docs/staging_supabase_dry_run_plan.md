# Staging Supabase Dry-Run Plan

This plan is staging-only. Do not run it against production Supabase, do not merge to main, and do not deploy from this workflow.

## Dry-Run Status

Current dry-run simulation result: not ready for staging import until two required `rule_name` issues are fixed or the staging schema temporarily permits flagged blank names.

Import-mechanics blockers found:

- `CP-022_ Venue: General Rule`: missing `rule_name`.
- `CN-055L`: missing `rule_name`.

Non-blocking warning:

- `CP-016A`: empty `rule_text`; must remain review-blocked and not approved for MVP.

## Exact Import Order

1. `staging_mbe_subjects`
2. `staging_rule_families`
3. `staging_rules`
4. `staging_authorities`
5. `staging_rule_authorities`
6. `staging_review_flags`
7. `staging_review_flags_priority`
8. `staging_mvp_validation_queue`
9. `staging_mvp_blocker_triage`

## Table Dependency Order

- `staging_mbe_subjects` has no doctrine-table dependency.
- `staging_rule_families` depends on subjects.
- `staging_rules` depends on subjects and families, with self-referential `parent_rule_id` loaded after parent rows exist.
- `staging_authorities` has no rule dependency.
- `staging_rule_authorities` depends on rules and authorities.
- `staging_review_flags` depends on rules when `rule_id` is present; file-level flags may have blank `rule_id`.
- `staging_review_flags_priority` depends on review flags and optionally rules.
- `staging_mvp_validation_queue` depends on rules.
- `staging_mvp_blocker_triage` depends on rules.

## Rollback Strategy

Every staging row should receive one `import_batch_id` and `imported_at` timestamp.

Rollback order:

1. Delete `staging_mvp_blocker_triage` by `import_batch_id`.
2. Delete `staging_mvp_validation_queue` by `import_batch_id`.
3. Delete `staging_review_flags_priority` by `import_batch_id`.
4. Delete `staging_review_flags` by `import_batch_id`.
5. Delete `staging_rule_authorities` by `import_batch_id`.
6. Delete `staging_authorities` by `import_batch_id`.
7. Delete `staging_rules` by `import_batch_id`.
8. Delete `staging_rule_families` by `import_batch_id`.
9. Delete `staging_mbe_subjects` by `import_batch_id` if no other staging batch uses them.

Validate rollback by comparing row counts before import, after import, and after rollback.

## Dry-Run-Only Safeguards

- Require `SUPABASE_TARGET=staging`.
- Require `CONFIRM_STAGING_IMPORT=I_UNDERSTAND_THIS_IS_STAGING_ONLY`.
- Require `DRY_RUN_ONLY=true`.
- Refuse project refs containing `prod`, `production`, or `main`.
- Use staging-prefixed tables or a separate `staging` schema.
- Do not use production credentials.
- Do not run migrations against production.

## Staging-Only Tables

Recommended staging-only tables:

- `staging_mbe_subjects`
- `staging_rule_families`
- `staging_rules`
- `staging_authorities`
- `staging_rule_authorities`
- `staging_review_flags`
- `staging_review_flags_priority`
- `staging_mvp_validation_queue`
- `staging_mvp_blocker_triage`

## Preserving Review Flags

Import both `review_flags_import_preview.csv` and `review_flags_priority.csv`. Keep `flag_id`, `flag_type`, `severity`, `status`, `priority_group`, `blocks_supabase_dry_run`, `blocks_mvp_launch`, `recommended_action`, and source-file provenance intact.

## Preserving Authority Statuses

Do not coerce authority values. Preserve:

- `pending_verification`
- `imported_pending_review`
- `scope_only`

No row should be promoted to `verified` during staging import.

## Isolating MVP Blockers

Load `mvp_validation_queue.csv` and `mvp_blocker_triage.csv` into staging-only tables. Do not update `rules.review_status` or `rules.mvp_status` based on these files during dry run. Use them as review overlays only.

## Avoiding Production Contamination

- Use a staging Supabase project or isolated `staging` schema.
- Never point `SUPABASE_URL` or `SUPABASE_DB_URL` at production.
- Require a visible staging project ref in the shell environment.
- Keep the import script dry-run-only unless a separate reviewed write script is created.
- Do not promote staging data to production until blockers and authority gaps are reviewed.
