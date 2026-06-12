# Project Change Log (`project_change_log`)

## 1) What this table is for

`project_change_log` is the durable project-memory ledger for the Core Legal
System repository. It covers shared platform work and product-specific work for
Visual MBE Prep and Core Legal Rules.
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
- `system_scope`: distinguishes shared database/platform work from product-only, deployment, infrastructure, or documentation work
- `affected_products`: text array such as `visualmbeprep`, `corelegalrules`, or both
- `affected_layer`: text array such as `schema`, `legal_content`, `authority_metadata`, `verification_workflow`, `frontend_ui`, `deployment`, `documentation`, or `agent_instructions`
- `public_ui_changed`: records whether the public user experience changed

If taxonomy columns are not yet present in a Supabase environment, use the same
values in `tags`, `summary`, `risks`, and `rollback_notes` until the migration is
applied.

## 3A) Scope taxonomy

Use `system_scope` to prevent confusion between product websites and shared
platform infrastructure:

- `shared_rules_database`: legal-rule data, rule relationships, authority metadata, verification status, ingestion, and future retrieval structures
- `visual_mbe_prep_product`: visualmbeprep.com product-only UI, copy, routing, or learning-flow changes
- `core_legal_rules_product`: corelegalrules.com product-only UI, copy, routing, or reference-navigation changes
- `repository_infrastructure`: repo organization, agent instructions, scripts, local tooling, and non-product infrastructure
- `deployment`: Cloudflare, domains, production/preview deployment behavior
- `documentation`: project-control, architecture, handoff, or governance documentation

Use `affected_products` for product reach:

- `visualmbeprep`
- `corelegalrules`
- both values when a shared platform change affects both products

Use `affected_layer` for implementation area:

- `schema`
- `legal_content`
- `authority_metadata`
- `verification_workflow`
- `frontend_ui`
- `deployment`
- `documentation`
- `agent_instructions`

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

## Architecture-stabilization entry template

Use this shape for shared-platform architecture work:

```text
change_title: Shared rules architecture stabilization
system_scope: shared_rules_database
affected_products: visualmbeprep, corelegalrules
affected_layer: documentation, schema, authority_metadata
summary: Clarifies product boundaries, shared rules database identity, product-scope metadata, authority-source workflow, and project-change-log taxonomy.
public_ui_changed: false
rollback_notes: Revert documentation edits and the corresponding guarded migration.
```
