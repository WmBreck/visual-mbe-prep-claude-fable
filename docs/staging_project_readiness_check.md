# Staging Project Readiness Check

Date: 2026-05-27

Scope: repository-only inspection of Supabase docs, env examples, GitHub workflow secret references, and staging import scripts. No Supabase connection was opened and no write was attempted.

## Finding

A separate staging Supabase project is not confirmed by the repository.

The repo has a staging-only import implementation and a placeholder staging env example, but it does not contain a real staging project ref, staging URL, staging service-role key name, Supabase CLI `config.toml`, linked project metadata, or GitHub workflow secrets that are clearly staging-specific.

Evidence inspected:

- `.env.example.staging` uses placeholders:
  - `SUPABASE_PROJECT_REF=your-staging-project-ref`
  - `SUPABASE_URL=https://your-staging-project-ref.supabase.co`
  - `SUPABASE_SERVICE_ROLE_KEY=replace-with-staging-only-service-role-key`
- `.github/workflows/codex-sync.yml` references generic secrets only:
  - `SUPABASE_URL`
  - `SUPABASE_KEY`
- `.github/scripts/sync-codex.js` uses those generic secrets to access `project_change_log`.
- `supabase/` contains migrations, but no checked-in Supabase CLI project config identifying a staging ref.
- `scripts/rule_ingestion/staging_supabase_import.py` and rollback code require explicit staging environment variables, but they cannot prove that the supplied project is truly separate.

## Required Environment Variables

For dry-run validation:

- `SUPABASE_TARGET=staging`
- `SUPABASE_PROJECT_REF=<real-staging-project-ref>`
- `CONFIRM_STAGING_IMPORT=I_UNDERSTAND_THIS_IS_STAGING_ONLY`
- `DRY_RUN_ONLY=true`

For actual staging import:

- `SUPABASE_TARGET=staging`
- `SUPABASE_PROJECT_REF=<real-staging-project-ref>`
- `SUPABASE_URL=https://<real-staging-project-ref>.supabase.co`
- `SUPABASE_SERVICE_ROLE_KEY=<staging-only-service-role-key>`
- `CONFIRM_STAGING_IMPORT=I_UNDERSTAND_THIS_IS_STAGING_ONLY`
- `CONFIRM_STAGING_WRITE=WRITE_TO_STAGING_TABLES_ONLY`
- `DRY_RUN_ONLY=false`
- `IMPORT_BATCH_ID=<unique-staging-batch-id>`

For rollback:

- all actual staging import variables above
- `CONFIRM_STAGING_ROLLBACK=ROLLBACK_STAGING_BATCH_ONLY`

## Naming Risk

Current naming has a production-confusion risk.

The workflow uses generic secret names `SUPABASE_URL` and `SUPABASE_KEY`, which are commonly production credentials in deployed projects. The staging import scripts use safer names for service-role writes, but still depend on the operator supplying the correct `SUPABASE_URL` and `SUPABASE_PROJECT_REF`.

Risk reducers already present:

- The import writes only to `staging_` prefixed tables.
- `SUPABASE_TARGET` must be exactly `staging`.
- `CONFIRM_STAGING_IMPORT` must match the exact staging confirmation string.
- Write mode requires `CONFIRM_STAGING_WRITE=WRITE_TO_STAGING_TABLES_ONLY`.
- `DRY_RUN_ONLY` must be `false` for the import script and `true` for the dry-run script.
- `SUPABASE_PROJECT_REF` is rejected if it contains `prod`, `production`, or `main`.
- `IMPORT_BATCH_ID` is rejected if it contains `prod` or `production`.

Remaining risk:

- A production project with a neutral-looking project ref could still pass the script-level checks if the operator supplies production `SUPABASE_URL` and service-role credentials.
- Generic GitHub secrets do not indicate whether the current configured Supabase project is production or staging.

## Production Treatment

The current configured Supabase project should be treated as production unless Breck confirms otherwise in the Supabase dashboard.

Reason: the repo only shows generic Supabase workflow secret names and no durable evidence of a separate staging project. Generic `SUPABASE_URL` / `SUPABASE_KEY` should be presumed production or production-adjacent for safety.

## Safest Next Step

Before any actual import, Breck should confirm or create a separate Supabase staging project in the Supabase dashboard, then record its project ref and URL outside the repo in a local untracked env file.

Recommended local file:

```bash
cp .env.example.staging .env.staging.local
```

Then fill only staging credentials in `.env.staging.local` and verify:

- The staging project ref is different from production.
- The staging URL is different from production.
- The service-role key belongs to the staging project only.
- The staging migration `supabase/migrations/20260527_staging_rule_import_tables.sql` has been applied only to that staging project.
- Existing production `SUPABASE_URL` / `SUPABASE_KEY` GitHub secrets are not reused for this import.

## Proceed Or Wait

Actual staging import should wait.

The code path is prepared for a staging-only import, but the repository does not prove that a separate staging Supabase project exists or is configured. Proceed only after Breck verifies the staging project in the Supabase dashboard and supplies staging-only credentials through a local untracked environment file or a clearly staging-scoped secret set.
