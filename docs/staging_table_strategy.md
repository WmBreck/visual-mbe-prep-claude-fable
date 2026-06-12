# Staging Table Strategy

## Recommendation

Use a separate `staging` schema if available. If schema-level isolation is not convenient in the Supabase UI, use staging-prefixed tables in `public`.

Preferred:

- `staging.mbe_subjects`
- `staging.rule_families`
- `staging.rules`
- `staging.authorities`
- `staging.rule_authorities`
- `staging.review_flags`
- `staging.review_flags_priority`
- `staging.mvp_validation_queue`
- `staging.mvp_blocker_triage`

Acceptable fallback:

- `public.staging_mbe_subjects`
- `public.staging_rule_families`
- `public.staging_rules`
- `public.staging_authorities`
- `public.staging_rule_authorities`
- `public.staging_review_flags`
- `public.staging_review_flags_priority`
- `public.staging_mvp_validation_queue`
- `public.staging_mvp_blocker_triage`

## Import Isolation

- Add `import_batch_id text not null`.
- Add `imported_at timestamptz not null default now()`.
- Add `import_source text not null default 'generated_import_preview'`.
- Add `is_promoted boolean not null default false`.
- Add `promoted_at timestamptz`.
- Add `promoted_by text`.

Every import should use a unique `import_batch_id`, such as `mbe_rules_2026_05_27_staging_001`.

## Approval And Promotion Path

1. Import CSVs into staging tables only.
2. Run row-count and integrity queries.
3. Review `staging_review_flags_priority` and `staging_mvp_blocker_triage`.
4. Resolve required blockers in source data or approval metadata.
5. Create a separate reviewed promotion migration or script.
6. Promote only rows with acceptable `review_status`, `authority_status`, and MVP approval status.

No automatic staging-to-production promotion should exist.

## Recommended Indexes

- `staging_rules(rule_id)`
- `staging_rules(subject_id)`
- `staging_rules(family_id)`
- `staging_rules(parent_rule_id)`
- `staging_rules(rule_type)`
- `staging_rules(review_status)`
- `staging_rules(authority_status)`
- `staging_rule_authorities(rule_id)`
- `staging_rule_authorities(authority_id)`
- `staging_review_flags(rule_id)`
- `staging_review_flags(flag_type)`
- `staging_review_flags(status)`
- `staging_review_flags_priority(priority_group)`
- `staging_mvp_blocker_triage(blocker_type)`
- `staging_mvp_blocker_triage(blocks_mvp_launch)`
- every staging table: `import_batch_id`

## Uniqueness Constraints

- `staging_mbe_subjects(subject_code, import_batch_id)`
- `staging_rule_families(family_id, import_batch_id)`
- `staging_rules(rule_id, import_batch_id)`
- `staging_authorities(authority_id, import_batch_id)`
- `staging_rule_authorities(rule_id, authority_id, relationship_type, import_batch_id)`
- `staging_review_flags(flag_id, import_batch_id)`
- `staging_review_flags_priority(flag_id, import_batch_id)`
- `staging_mvp_validation_queue(rule_id, import_batch_id)`

`staging_mvp_blocker_triage` may allow duplicate `rule_id` rows because one rule can have multiple blocker rows.

## Foreign-Key Protections

- Rule-authority links must reference existing staging rules and authorities.
- Review flags with nonblank `rule_id` should reference staging rules.
- MVP queue rows should reference staging rules.
- Blocker triage rows should reference staging rules when `rule_id` is present.
- Parent-child links should reference `staging_rules(rule_id)` within the same batch.

## Audit Columns

Recommended on every staging table:

- `id uuid primary key default gen_random_uuid()`
- `import_batch_id text not null`
- `imported_at timestamptz not null default now()`
- `import_source text not null`
- `source_file text`
- `created_at timestamptz not null default now()`
- `updated_at timestamptz not null default now()`

## Import Timestamps

Use a single timestamp per batch where possible. Store both:

- `imported_at`: when the staging import occurred.
- `source_generated_at`: optional timestamp for when the CSV package was generated.

This makes rollback and audit comparisons simpler.
