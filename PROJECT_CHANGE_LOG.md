# Project Change Log (`project_change_log`)

## 1) What this table is for

`project_change_log` is the durable project-memory ledger for Visual MBE Prep.
It stores changes, decisions, prompts, branch/PR metadata, preview links, and merge status in one shared record.

## 2) When to add a log entry

Add an entry whenever work is proposed, implemented, reviewed, approved, or merged, including:

- schema or infrastructure changes
- UI/UX updates
- AI tutor / prompt behavior changes
- bug fixes and rollback-sensitive edits
- decisions that affect roadmap, risk, or deployment

## 3) Fields that matter most

- `change_title`: short, human-readable title
- `summary`: what changed
- `status`: lifecycle state (for example: `proposed`, `in_progress`, `review`, `merged`)
- `branch_name`, `pr_url`, `preview_url`, `production_url`: delivery traceability
- `files_changed`: JSON list of touched files
- `prompt_used`: source prompt/instructions for AI-assisted implementation
- `approved`, `merged_to_main`: governance and release status
- `risks`, `rollback_notes`, `next_steps`: operational continuity
- `tags`: filter/report labels across sessions

## 4) How ChatGPT / Claude / Codex should use it

Before starting work:
- read recent entries by `created_at desc`
- filter by relevant `tags`, `status`, and `branch_name`

During work:
- create or update the row with implementation details
- keep `summary`, `files_changed`, `prompt_used`, and `risks` current

After PR creation/review/merge:
- update `pr_url`, `preview_url`, approval state, and `merged_to_main`
- add rollback and next-step notes when needed

## 5) Durable coordination guidance

This table is the canonical durable memory ledger across user sessions and AI assistants.
Use it to preserve context about decisions, prompts, PRs, preview environments, and merge outcomes so handoffs remain reliable.

## RLS note

RLS is enabled on this table, but policies are intentionally not broad/open by default.
Add explicit least-privilege policies later depending on whether access is admin-only or app-visible.
