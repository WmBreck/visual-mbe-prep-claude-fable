# Pre-Import Safety Checklist

Use this checklist before any staging Supabase dry run. Do not use it for production.

## Branch Verification

- [ ] Current branch is `work/rule-ingestion-supabase`.
- [ ] No merge to `main` is in progress.
- [ ] No deploy workflow is running.

## Staging-Only Verification

- [ ] `SUPABASE_TARGET=staging`.
- [ ] `SUPABASE_PROJECT_REF` points to a staging project.
- [ ] `SUPABASE_URL` points to staging.
- [ ] No variable contains `prod`, `production`, or a known production project ref.
- [ ] `.env.example.staging` has been copied to a local untracked env file with staging-only credentials.

## Backup Verification

- [ ] Staging database backup or snapshot exists.
- [ ] Existing staging table counts are recorded.
- [ ] Rollback delete order is documented by `import_batch_id`.

## Migration Verification

- [ ] Migration is applied only to staging schema or staging-prefixed tables.
- [ ] `rule_type` constraints include the refined taxonomy.
- [ ] `rule_id` uniqueness is scoped correctly for staging batch strategy.
- [ ] `import_batch_id` and `imported_at` audit columns exist.

## CSV Validation

- [ ] Run `scripts/rule_ingestion/staging_supabase_dry_run.py`.
- [ ] Resolve `CP-022_ Venue: General Rule` missing `rule_name`.
- [ ] Resolve `CN-055L` missing `rule_name`.
- [ ] Confirm `CP-016A` empty `rule_text` remains review-blocked.
- [ ] Confirm no duplicate `rule_id` values.
- [ ] Confirm no missing parent-rule targets.
- [ ] Confirm no orphaned authority links.

## Blocker Preservation Verification

- [ ] Import `review_flags_import_preview.csv`.
- [ ] Import `review_flags_priority.csv`.
- [ ] Import `mvp_blocker_triage.csv`.
- [ ] Confirm `blocks_mvp_launch=yes` rows remain visible.
- [ ] Confirm no blocker row updates production approval state.

## Authority Preservation Verification

- [ ] Preserve `pending_verification`.
- [ ] Preserve `imported_pending_review`.
- [ ] Preserve `scope_only`.
- [ ] Do not set any authority to `verified` during staging import.

## Rollback Readiness

- [ ] Import batch ID selected.
- [ ] Rollback SQL prepared for child tables first.
- [ ] Post-rollback count checks prepared.

## Post-Import Validation Queries

Run equivalent staging queries after import:

```sql
select count(*) from staging_rules;
select review_status, count(*) from staging_rules group by review_status;
select authority_status, count(*) from staging_rules group by authority_status;
select rule_type, count(*) from staging_rules group by rule_type order by rule_type;
select count(*) from staging_review_flags;
select priority_group, count(*) from staging_review_flags_priority group by priority_group;
select blocks_mvp_launch, count(*) from staging_mvp_blocker_triage group by blocks_mvp_launch;
select r.rule_id
from staging_rules r
left join staging_rules p on p.rule_id = r.parent_rule_id
where r.parent_rule_id is not null and p.rule_id is null;
```

Expected parent-orphan query result: zero rows.
