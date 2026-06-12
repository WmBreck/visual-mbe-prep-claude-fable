-- Staging-only rule import tables.
-- Do not apply to production. These tables are intentionally prefixed with staging_.

create extension if not exists pgcrypto;

create table if not exists public.staging_mbe_subjects (
  id uuid primary key default gen_random_uuid(),
  import_batch_id text not null,
  imported_at timestamptz not null default now(),
  import_source text not null default 'generated_import_preview',
  subject_code text not null,
  name text not null,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (subject_code, import_batch_id),
  unique (name, import_batch_id)
);

create table if not exists public.staging_rule_families (
  id uuid primary key default gen_random_uuid(),
  import_batch_id text not null,
  imported_at timestamptz not null default now(),
  import_source text not null default 'generated_import_preview',
  subject_code text not null,
  family_id text not null,
  umbrella_id text,
  name text not null,
  source_status text,
  review_status text,
  notes text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (family_id, import_batch_id),
  foreign key (subject_code, import_batch_id)
    references public.staging_mbe_subjects(subject_code, import_batch_id)
    on delete cascade
);

create table if not exists public.staging_rules (
  id uuid primary key default gen_random_uuid(),
  import_batch_id text not null,
  imported_at timestamptz not null default now(),
  import_source text not null default 'generated_import_preview',
  subject text not null,
  umbrella_id text,
  family_id text,
  rule_id text not null,
  parent_rule_id text,
  rule_name text not null,
  short_name text,
  rule_type text not null,
  rule_text text,
  explanation text,
  exam_trap text,
  wrong_answer_pattern text,
  memory_hook text,
  visual_prompt_memory_cue text,
  visual_prompt_infogram text,
  authority_type text,
  primary_citation text,
  additional_citations text,
  source_status text not null,
  authority_status text not null,
  review_status text not null,
  mvp_status text not null,
  created_from text,
  source_file text,
  notes text,
  is_promoted boolean not null default false,
  promoted_at timestamptz,
  promoted_by text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  constraint staging_rules_rule_type_check check (rule_type in (
    'umbrella_concept','core_doctrinal_rule','atomic_rule','exception','limitation','element','defense','presumption',
    'burden_shift','procedural_rule','timing_rule','jurisdiction_rule','evidentiary_rule',
    'trap','clarification'
  )),
  unique (rule_id, import_batch_id),
  foreign key (family_id, import_batch_id)
    references public.staging_rule_families(family_id, import_batch_id)
    on delete set null,
  foreign key (parent_rule_id, import_batch_id)
    references public.staging_rules(rule_id, import_batch_id)
    on delete set null
);

create table if not exists public.staging_authorities (
  id uuid primary key default gen_random_uuid(),
  import_batch_id text not null,
  imported_at timestamptz not null default now(),
  import_source text not null default 'generated_import_preview',
  authority_id text not null,
  authority_name text not null,
  authority_type text not null,
  citation text,
  source_url text,
  authority_status text not null,
  notes text,
  is_promoted boolean not null default false,
  promoted_at timestamptz,
  promoted_by text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (authority_id, import_batch_id)
);

create table if not exists public.staging_rule_authorities (
  id uuid primary key default gen_random_uuid(),
  import_batch_id text not null,
  imported_at timestamptz not null default now(),
  import_source text not null default 'generated_import_preview',
  rule_id text not null,
  authority_id text not null,
  relationship_type text not null,
  authority_status text not null,
  notes text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (rule_id, authority_id, relationship_type, import_batch_id),
  foreign key (rule_id, import_batch_id)
    references public.staging_rules(rule_id, import_batch_id)
    on delete cascade,
  foreign key (authority_id, import_batch_id)
    references public.staging_authorities(authority_id, import_batch_id)
    on delete cascade
);

create table if not exists public.staging_review_flags (
  id uuid primary key default gen_random_uuid(),
  import_batch_id text not null,
  imported_at timestamptz not null default now(),
  import_source text not null default 'generated_import_preview',
  flag_id text not null,
  rule_id text,
  source_file text,
  flag_type text not null,
  severity text not null,
  status text not null,
  message text not null,
  notes text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (flag_id, import_batch_id),
  foreign key (rule_id, import_batch_id)
    references public.staging_rules(rule_id, import_batch_id)
    on delete set null
);

create table if not exists public.staging_review_flags_priority (
  id uuid primary key default gen_random_uuid(),
  import_batch_id text not null,
  imported_at timestamptz not null default now(),
  import_source text not null default 'generated_import_preview',
  flag_id text not null,
  rule_id text,
  subject text,
  rule_name text,
  flag_type text not null,
  severity text not null,
  priority_group text not null,
  blocks_supabase_dry_run boolean not null,
  blocks_mvp_launch boolean not null,
  reason_for_priority text,
  recommended_action text,
  source_file text,
  message text,
  notes text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (flag_id, import_batch_id),
  foreign key (flag_id, import_batch_id)
    references public.staging_review_flags(flag_id, import_batch_id)
    on delete cascade,
  foreign key (rule_id, import_batch_id)
    references public.staging_rules(rule_id, import_batch_id)
    on delete set null
);

create table if not exists public.staging_mvp_validation_queue (
  id uuid primary key default gen_random_uuid(),
  import_batch_id text not null,
  imported_at timestamptz not null default now(),
  import_source text not null default 'generated_import_preview',
  rule_id text not null,
  subject text not null,
  rule_name text not null,
  rule_type text not null,
  rule_text text,
  authority_status text not null,
  primary_citation text,
  review_status text not null,
  priority_level text not null,
  reason_for_priority text,
  recommended_validation_action text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (rule_id, import_batch_id),
  foreign key (rule_id, import_batch_id)
    references public.staging_rules(rule_id, import_batch_id)
    on delete cascade
);

create table if not exists public.staging_mvp_blocker_triage (
  id uuid primary key default gen_random_uuid(),
  import_batch_id text not null,
  imported_at timestamptz not null default now(),
  import_source text not null default 'generated_import_preview',
  rule_id text not null,
  subject text,
  rule_name text,
  blocker_type text not null,
  severity text not null,
  authority_gap_type text,
  likely_fix_type text,
  blocks_supabase_dry_run boolean not null,
  blocks_mvp_launch boolean not null,
  recommended_action text,
  can_ai_resolve_with_authority boolean not null,
  needs_human_legal_review boolean not null,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  foreign key (rule_id, import_batch_id)
    references public.staging_rules(rule_id, import_batch_id)
    on delete cascade
);

create index if not exists idx_staging_rules_import_batch on public.staging_rules(import_batch_id);
create index if not exists idx_staging_rules_rule_type on public.staging_rules(rule_type);
create index if not exists idx_staging_rules_review_status on public.staging_rules(review_status);
create index if not exists idx_staging_rules_authority_status on public.staging_rules(authority_status);
create index if not exists idx_staging_rules_parent_rule_id on public.staging_rules(parent_rule_id);
create index if not exists idx_staging_rule_authorities_import_batch on public.staging_rule_authorities(import_batch_id);
create index if not exists idx_staging_review_flags_rule_id on public.staging_review_flags(rule_id);
create index if not exists idx_staging_review_flags_priority_group on public.staging_review_flags_priority(priority_group);
create index if not exists idx_staging_mvp_validation_priority on public.staging_mvp_validation_queue(priority_level);
create index if not exists idx_staging_mvp_blocker_type on public.staging_mvp_blocker_triage(blocker_type);
create index if not exists idx_staging_mvp_blocker_launch on public.staging_mvp_blocker_triage(blocks_mvp_launch);
