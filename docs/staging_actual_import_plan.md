# Staging Actual Import Plan

This plan prepares an actual staging-only import into staging-prefixed Supabase tables. Do not run against production.

## Files

- Migration: `supabase/migrations/20260527_staging_rule_import_tables.sql`
- Import script: `scripts/rule_ingestion/staging_supabase_import.py`
- Rollback script: `scripts/rule_ingestion/staging_supabase_rollback.py`
- Validation queries: `docs/staging_post_import_validation_queries.md`

## Preconditions

1. Confirm branch is `work/rule-ingestion-supabase`.
2. Apply `20260527_staging_rule_import_tables.sql` only to the staging Supabase project.
3. Use staging-only credentials.
4. Choose a unique `IMPORT_BATCH_ID`.
5. Run the dry-run validator first.
6. Ensure the staging operator environment has the Python `supabase` package installed.

## Safety Gates

The import script refuses to run unless all are true:

- `SUPABASE_TARGET=staging`
- `CONFIRM_STAGING_IMPORT=I_UNDERSTAND_THIS_IS_STAGING_ONLY`
- `CONFIRM_STAGING_WRITE=WRITE_TO_STAGING_TABLES_ONLY`
- `DRY_RUN_ONLY=false`
- `IMPORT_BATCH_ID` is set
- `SUPABASE_PROJECT_REF` does not look production-like

## Actual Staging Import Command

```bash
SUPABASE_TARGET=staging \
SUPABASE_PROJECT_REF=visual-mbe-prep-staging \
SUPABASE_URL=https://your-staging-project-ref.supabase.co \
SUPABASE_SERVICE_ROLE_KEY=your-staging-service-role-key \
CONFIRM_STAGING_IMPORT=I_UNDERSTAND_THIS_IS_STAGING_ONLY \
CONFIRM_STAGING_WRITE=WRITE_TO_STAGING_TABLES_ONLY \
DRY_RUN_ONLY=false \
IMPORT_BATCH_ID=mbe_rules_2026_05_27_staging_001 \
python3 scripts/rule_ingestion/staging_supabase_import.py
```

## Import Order

1. `staging_mbe_subjects`
2. `staging_rule_families`
3. `staging_rules`
4. `staging_authorities`
5. `staging_rule_authorities`
6. `staging_review_flags`
7. `staging_review_flags_priority`
8. `staging_mvp_validation_queue`
9. `staging_mvp_blocker_triage`

## Preserved Statuses

The import preserves:

- `review_status`
- `authority_status`
- `mvp_status`
- `review_flags.status`
- `review_flags_priority.priority_group`
- `blocks_supabase_dry_run`
- `blocks_mvp_launch`
- blocker triage fields
- taxonomy `rule_type`
- `parent_rule_id`

The import does not promote any row to approved status.

`staging_rules` loads in two passes internally: parent rows without `parent_rule_id` first, then child rows with `parent_rule_id`, so the self-referential parent-child constraint remains intact.

## Rollback Command

```bash
SUPABASE_TARGET=staging \
SUPABASE_PROJECT_REF=visual-mbe-prep-staging \
SUPABASE_URL=https://your-staging-project-ref.supabase.co \
SUPABASE_SERVICE_ROLE_KEY=your-staging-service-role-key \
CONFIRM_STAGING_IMPORT=I_UNDERSTAND_THIS_IS_STAGING_ONLY \
CONFIRM_STAGING_WRITE=WRITE_TO_STAGING_TABLES_ONLY \
CONFIRM_STAGING_ROLLBACK=ROLLBACK_STAGING_BATCH_ONLY \
DRY_RUN_ONLY=false \
IMPORT_BATCH_ID=mbe_rules_2026_05_27_staging_001 \
python3 scripts/rule_ingestion/staging_supabase_rollback.py
```

Rollback deletes from child tables first and parent tables last, scoped only by `import_batch_id`.

## Known Warning

`CP-016A` has empty `rule_text`. This is intentionally preserved as review-blocked data and should not be approved for MVP.

## Risks

- Supabase REST insert is not automatically transactional across all tables. If an insert fails mid-run, use the rollback script for the same `IMPORT_BATCH_ID`.
- Service-role credentials must be staging-only.
- The migration must be applied to staging before running import.
- Production import is intentionally unsupported by these scripts.
