-- Migration: Shared rules architecture scope metadata.
-- Purpose:
--   1. Add lightweight product-scope metadata for rule surfacing when the
--      live rules table exists.
--   2. Expand project_change_log taxonomy so shared platform work can be
--      distinguished from product-only work.
--
-- This migration is non-destructive and guarded. It preserves existing rows,
-- does not weaken RLS, and does not change public read policies.

do $$
begin
  if to_regclass('public.rules') is not null then
    alter table public.rules
      add column if not exists product_scope text[] not null
      default array['visualmbeprep', 'corelegalrules']::text[];

    comment on column public.rules.product_scope is
      'Product surfacing scope for shared legal-rule content. Expected values: visualmbeprep, corelegalrules. Existing rules default to both products; this does not alter editorial or verification status.';

    execute 'create index if not exists idx_rules_product_scope on public.rules using gin (product_scope)';
  end if;
end $$;

do $$
begin
  if to_regclass('public.project_change_log') is not null then
    alter table public.project_change_log
      add column if not exists system_scope text,
      add column if not exists affected_products text[] not null default '{}'::text[],
      add column if not exists affected_layer text[] not null default '{}'::text[],
      add column if not exists public_ui_changed boolean not null default false,
      add column if not exists migration_files text[] not null default '{}'::text[];

    alter table public.project_change_log
      alter column project_name set default 'Core Legal System';

    comment on column public.project_change_log.project_name is
      'Repository/system name for the ledger entry. Product-specific scope should be expressed with system_scope and affected_products.';

    comment on column public.project_change_log.system_scope is
      'Scope classifier: shared_rules_database, visual_mbe_prep_product, core_legal_rules_product, repository_infrastructure, deployment, or documentation.';

    comment on column public.project_change_log.affected_products is
      'Products affected by the change, such as visualmbeprep, corelegalrules, or both.';

    comment on column public.project_change_log.affected_layer is
      'Implementation layers affected by the change, such as schema, legal_content, authority_metadata, verification_workflow, frontend_ui, deployment, documentation, or agent_instructions.';

    comment on column public.project_change_log.public_ui_changed is
      'False when a change is documentation/schema/governance only and does not intentionally alter public UI behavior.';

    comment on column public.project_change_log.migration_files is
      'Migration files created or expected to be applied for this change.';

    create index if not exists idx_project_change_log_system_scope
      on public.project_change_log (system_scope);

    create index if not exists idx_project_change_log_affected_products
      on public.project_change_log using gin (affected_products);

    create index if not exists idx_project_change_log_affected_layer
      on public.project_change_log using gin (affected_layer);

    insert into public.project_change_log (
      project_name,
      change_title,
      change_type,
      status,
      branch_name,
      summary,
      rationale,
      files_changed,
      implemented_by,
      approved,
      merged_to_main,
      rollback_notes,
      risks,
      next_steps,
      tags,
      system_scope,
      affected_products,
      affected_layer,
      public_ui_changed,
      migration_files
    )
    select
      'Core Legal System',
      'Shared rules architecture stabilization',
      'architecture',
      'review',
      'work/shared-rules-architecture-stabilization',
      'Clarified shared rules database identity, Visual MBE Prep and Core Legal Rules product boundaries, product-scope metadata, authority-source workflow, and project-change-log taxonomy.',
      'The repository now supports multiple products that consume shared legal-rule infrastructure; future work needs explicit scope metadata to avoid conflating product UI choices with shared legal-content architecture.',
      '["AGENTS.md","PROJECT_CONTROL.md","Project_Map.md","PROJECT_CHANGE_LOG.md","supabase/migrations/20260530_architecture_scope_metadata.sql"]'::jsonb,
      'Codex',
      false,
      false,
      'Revert the documentation edits and this migration. If applied and unused, drop the nullable project_change_log taxonomy columns and rules.product_scope column only after confirming no downstream code depends on them.',
      'The rules table creation migration is not present on this branch; rules.product_scope is therefore guarded with to_regclass and only applies where public.rules already exists. Existing historical project_change_log insert migrations omit summary despite summary being NOT NULL in the create migration.',
      'Review the taxonomy, apply the migration only after normal Supabase review, and decide whether to reconcile historical project_change_log insert migrations in a separate migration-maintenance task.',
      array['architecture','shared-rules-database','product-scope','authority-metadata','project-change-log','documentation'],
      'shared_rules_database',
      array['visualmbeprep','corelegalrules'],
      array['documentation','schema','authority_metadata','agent_instructions'],
      false,
      array['supabase/migrations/20260530_architecture_scope_metadata.sql']
    where not exists (
      select 1
      from public.project_change_log
      where change_title = 'Shared rules architecture stabilization'
        and branch_name = 'work/shared-rules-architecture-stabilization'
    );
  end if;
end $$;
