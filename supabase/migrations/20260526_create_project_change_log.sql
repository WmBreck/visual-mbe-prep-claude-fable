-- Migration: Create a durable ledger table for project-level change coordination.
-- Purpose: Keep a shared record of proposed, in-progress, and merged work across
-- user sessions and AI assistants (ChatGPT, Claude, Codex).

create table if not exists public.project_change_log (
  id uuid primary key default gen_random_uuid(),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  project_name text not null default 'Visual MBE Prep',
  change_title text not null,
  change_type text,
  status text not null default 'proposed',
  branch_name text,
  pr_url text,
  preview_url text,
  production_url text,
  summary text not null,
  rationale text,
  files_changed jsonb not null default '[]'::jsonb,
  prompt_used text,
  implemented_by text,
  reviewed_by text,
  approved boolean not null default false,
  merged_to_main boolean not null default false,
  rollback_notes text,
  risks text,
  next_steps text,
  tags text[] not null default '{}'
);

comment on table public.project_change_log is
  'Durable project memory ledger for changes, decisions, prompts, PR links, preview links, and merge/approval status.';

comment on column public.project_change_log.files_changed is
  'JSON array describing file paths touched by the change (for cross-session traceability).';

comment on column public.project_change_log.prompt_used is
  'Prompt or instruction set that produced the change; useful for auditability across AI sessions.';

comment on column public.project_change_log.tags is
  'Lightweight labels (e.g., schema, ui, ai-tutor, bugfix) to support filtering and reporting.';

-- Indexes for common query patterns.
create index if not exists idx_project_change_log_created_at
  on public.project_change_log (created_at desc);

create index if not exists idx_project_change_log_branch_name
  on public.project_change_log (branch_name);

create index if not exists idx_project_change_log_status
  on public.project_change_log (status);

create index if not exists idx_project_change_log_tags
  on public.project_change_log using gin (tags);

-- Keep updated_at current on updates.
create or replace function public.set_project_change_log_updated_at()
returns trigger
language plpgsql
as $$
begin
  new.updated_at = now();
  return new;
end;
$$;

drop trigger if exists trg_project_change_log_updated_at on public.project_change_log;
create trigger trg_project_change_log_updated_at
before update on public.project_change_log
for each row
execute function public.set_project_change_log_updated_at();

-- Row Level Security is enabled by default safety posture.
alter table public.project_change_log enable row level security;

comment on table public.project_change_log is
  'Durable project memory ledger for changes, decisions, prompts, PR links, preview links, and merge/approval status. RLS enabled; add least-privilege policies later based on admin-only vs app-visible access model.';

comment on schema public is
  'Reminder: define explicit RLS policies for project_change_log before exposing it to non-admin roles.';
