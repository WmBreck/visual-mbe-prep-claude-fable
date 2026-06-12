-- Proposed rule knowledge base schema. Review before applying.

create extension if not exists pgcrypto;

create table if not exists public.mbe_subjects (
  id uuid primary key default gen_random_uuid(),
  subject_code text not null unique,
  name text not null unique,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists public.rule_families (
  id uuid primary key default gen_random_uuid(),
  subject_id uuid not null references public.mbe_subjects(id) on delete restrict,
  family_id text not null unique,
  umbrella_id text,
  name text not null,
  source_status text not null default 'imported_existing',
  review_status text not null default 'imported_existing',
  notes text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists public.rules (
  id uuid primary key default gen_random_uuid(),
  subject_id uuid not null references public.mbe_subjects(id) on delete restrict,
  family_id uuid references public.rule_families(id) on delete set null,
  rule_id text not null unique,
  parent_rule_id text references public.rules(rule_id) on delete set null,
  umbrella_id text,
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
  source_status text not null default 'imported_existing',
  authority_status text not null default 'pending_verification',
  review_status text not null default 'human_review_required',
  mvp_status text not null default 'candidate',
  created_from text,
  source_file text,
  notes text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  constraint rules_rule_type_check check (rule_type in (
    'umbrella_concept','core_doctrinal_rule','atomic_rule','exception','limitation','element','defense','presumption',
    'burden_shift','procedural_rule','timing_rule','jurisdiction_rule','evidentiary_rule',
    'trap','clarification'
  )),
  constraint rules_review_status_check check (review_status in (
    'imported_existing','generated_needs_review','authority_pending','human_review_required',
    'approved_for_mvp','deprecated'
  ))
);

create table if not exists public.authorities (
  id uuid primary key default gen_random_uuid(),
  authority_id text not null unique,
  authority_name text not null,
  authority_type text not null,
  citation text,
  source_url text,
  authority_status text not null default 'pending_verification',
  notes text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists public.rule_authorities (
  id uuid primary key default gen_random_uuid(),
  rule_id text not null references public.rules(rule_id) on delete cascade,
  authority_id text not null references public.authorities(authority_id) on delete cascade,
  relationship_type text not null default 'primary',
  authority_status text not null default 'pending_verification',
  notes text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (rule_id, authority_id, relationship_type)
);

create table if not exists public.rule_images (
  id uuid primary key default gen_random_uuid(),
  rule_id text not null references public.rules(rule_id) on delete cascade,
  image_path text not null,
  image_type text,
  alt_text text,
  review_status text not null default 'human_review_required',
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists public.quiz_questions (
  id uuid primary key default gen_random_uuid(),
  rule_id text references public.rules(rule_id) on delete set null,
  subject_id uuid references public.mbe_subjects(id) on delete set null,
  question_id text not null unique,
  stem text not null,
  explanation text,
  source_status text not null default 'imported_existing',
  review_status text not null default 'human_review_required',
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists public.quiz_answer_choices (
  id uuid primary key default gen_random_uuid(),
  question_id text not null references public.quiz_questions(question_id) on delete cascade,
  choice_label text not null,
  choice_text text not null,
  is_correct boolean not null default false,
  explanation text,
  review_status text not null default 'human_review_required',
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (question_id, choice_label)
);

create table if not exists public.review_flags (
  id uuid primary key default gen_random_uuid(),
  flag_id text not null unique,
  rule_id text references public.rules(rule_id) on delete set null,
  source_file text,
  flag_type text not null,
  severity text not null,
  status text not null default 'open',
  message text not null,
  notes text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create index if not exists idx_rules_subject_id on public.rules(subject_id);
create index if not exists idx_rules_family_id on public.rules(family_id);
create index if not exists idx_rules_review_status on public.rules(review_status);
create index if not exists idx_rules_authority_status on public.rules(authority_status);
create index if not exists idx_review_flags_status on public.review_flags(status);
create index if not exists idx_review_flags_rule_id on public.review_flags(rule_id);
