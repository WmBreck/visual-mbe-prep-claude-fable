# Supabase Import Plan

No production Supabase writes were performed.

## Required Environment Variables

- `SUPABASE_URL`
- `SUPABASE_SERVICE_ROLE_KEY` or another reviewed non-production write credential
- `SUPABASE_DB_URL` for migration tooling, if using direct Postgres migrations

## Proposed Insert Order

1. `mbe_subjects`
2. `rule_families`
3. `rules`
4. `authorities`
5. `rule_authorities`
6. `rule_images`
7. `quiz_questions`
8. `quiz_answer_choices`
9. `review_flags`

## Dry-Run Process

1. Review `data/generated_imports/import_summary.md`.
2. Review all rows with `review_status != imported_existing`.
3. Review `review_flags_import_preview.csv`.
4. Apply the migration only to a local or staging Supabase project.
5. Load CSVs into staging with transaction wrapping and row-count checks.

## Rollback Strategy

Use a transaction for CSV import. If already committed in staging, delete by `created_from` batch marker or restore from a pre-import backup. Do not run against production until a reviewed import batch ID and rollback query are approved.

## Local Run

```bash
python3 scripts/rule_ingestion/generate_rule_import_preview.py
```

## Apply Only After Review

After Breck reviews the generated CSVs and docs, create a separate reviewed import command or GitHub Action targeting staging first. Production import requires explicit approval.
