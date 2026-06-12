# Change Log — Visual MBE Prep / Core Legal Rules

Status: Active
Last reviewed: 2026-05-31
Purpose: Human-readable log of meaningful repository changes.

This log records project changes at a human-readable level. It does not replace Git commit history. It explains why changes were made, what was touched, and what needs verification.

## Logging Rule

Every meaningful change should add an entry with:

- Date
- Branch / PR / commit when known
- Files touched
- Reason for change
- Preservation requirements
- Verification performed
- Known risks or follow-up

## 2026-05-31 — Implement lean project-control documentation hygiene

- Branch: `work/lean-project-control-hygiene`
- Files touched:
  - `AGENTS.md`
  - `docs/active/PROJECT_STATUS.md`
  - `docs/active/ARCHITECTURE_DECISIONS.md`
  - `docs/active/BUILD_WORKFLOW.md`
  - `docs/active/DOCUMENTATION_HYGIENE.md`
  - `docs/active/REPO_CLEANUP_REPORT.md`
  - `docs/archive/README.md`
  - `project-control/CURRENT_STATE.md`
  - `project-control/CHANGE_LOG.md`
  - `project-control/DECISION_LOG.md`
  - `project-control/OPEN_TASKS.md`
  - `project-control/AGENT_REPORTS.md`

### Reason

The repository needed a lean active documentation entry point so future agents can avoid broad, token-heavy review for narrow tasks while preserving current project-control discipline.

### Preservation Requirements

No public UI, mastheads, footers, logos, routing, Supabase schema, database code, rule ingestion, quiz behavior, tutor behavior, deployment config, or runtime site files were intentionally changed.

### Verification

- Inspected existing project-control and root-level documentation.
- Created active docs and an archive README.
- Left uncertain legacy docs and backup-like files untouched.
- Ran `git diff --check`.

### Known Risks

Root-level control documents still need a later reconciliation pass because they contain a mix of active and historical guidance.

## 2026-05-30 — Update PR #14 with current main

- Branch: `work/shared-rules-architecture-stabilization`
- PR: https://github.com/WmBreck/visual-mbe-prep/pull/14
- Files touched:
  - `AGENTS.md`
  - `project-control/CURRENT_STATE.md`
  - `project-control/WORKFLOW.md`
  - `project-control/OPEN_TASKS.md`
  - `project-control/CHANGE_LOG.md`
  - `project-control/DECISION_LOG.md`
  - `project-control/AGENT_REPORTS.md`

### Reason

PR #14 was reported as not mergeable after `main` advanced. The branch was updated by merging current `origin/main` and resolving documentation-only conflicts conservatively.

### Preservation Requirements

No public UI, mastheads, footers, logos, routing, AI tutor logic, production behavior, or Supabase behavior was intentionally changed.

### Verification

- Conflict files inspected and resolved.
- `git diff --check` run after resolution.
- Branch pushed to update PR #14.

### Known Risks

Confirm GitHub reports PR #14 as mergeable after the pushed merge-resolution commit.

## 2026-05-30 — Require pull requests after pushed task work

### Summary

Updated workflow instructions so every repository task ends with a committed and pushed branch plus an opened or updated pull request to `main`, unless Breck or ChatGPT expressly says not to open a PR.

### Files Changed

- `AGENTS.md`
- `project-control/WORKFLOW.md`
- `project-control/CHANGE_LOG.md`
- `project-control/DECISION_LOG.md`
- `project-control/OPEN_TASKS.md`
- `project-control/AGENT_REPORTS.md`

### Public Behavior

No public site behavior changed.

## 2026-05-30 — Codify durable reporting workflow as standing instruction

### Summary

Updated agent and workflow instructions so every repository task begins with the project-control startup read and ends with a committed, pushed durable report in `project-control/AGENT_REPORTS.md`.

### Files Changed

- `AGENTS.md`
- `project-control/WORKFLOW.md`
- `project-control/CHANGE_LOG.md`
- `project-control/DECISION_LOG.md`
- `project-control/OPEN_TASKS.md`
- `project-control/AGENT_REPORTS.md`

### Public Behavior

No public site behavior changed.

## 2026-05-30 — Add durable agent reporting workflow

### Summary

Created the `project-control/` directory structure and added a durable agent-reporting workflow so future agents can inspect task outcomes directly in the repository.

### Files Changed

- `project-control/CURRENT_STATE.md`
- `project-control/WORKFLOW.md`
- `project-control/OPEN_TASKS.md`
- `project-control/CHANGE_LOG.md`
- `project-control/DECISION_LOG.md`
- `project-control/AGENT_REPORTS.md`
- `AGENTS.md`

### Public Behavior

No public site behavior changed.

## 2026-05-30 — Add project-control documentation foundation

- Branch: `main`
- Commit: created through ChatGPT GitHub connector
- Files added:
  - `project-control/CURRENT_STATE.md`
  - `project-control/CHANGE_LOG.md`
  - `project-control/DECISION_LOG.md`
  - `project-control/OPEN_TASKS.md`
  - `project-control/WORKFLOW.md`

### Reason

The project had grown beyond what could safely be managed through chat memory and pasted Codex reports. Breck specifically raised concern that the assistant should proactively use available integrations and reduce repetitive copy/paste work.

### Preservation Requirements

No site runtime files were changed. No mastheads, footers, logos, routing, Supabase files, rule ingestion files, or AI tutor files were modified.

### Verification

- Confirmed GitHub connector access to `WmBreck/visual-mbe-prep`.
- Confirmed existing `AGENTS.md` is present and contains workflow and preservation rules.
- Confirmed `project-control/CURRENT_STATE.md` did not previously exist before creating it.

### Known Risks

These documentation files must now be kept current. If they become stale, they will create false confidence. Future Codex/ChatGPT tasks should include log updates as an explicit acceptance criterion.

## Prior Context To Preserve

### 2026-05-29 — Restore Visual MBE Prep domain landing page

- Commit: `1f404d3ecd908e58e9b3bb65c8f936dd0a7557a0`
- Message: `Restore Visual MBE Prep domain landing page`
- Status: Treated as current stable baseline when project-control documentation was created.

### Recent Reported Masthead Refinement

- Commit reported by Codex/user: `41b5a65936a97ced91fbe65bb5b90e5a9cb34b82`
- Message: `Reduce Visual MBE Prep desktop masthead height`
- Reported change: clipped excess PNG whitespace and reduced desktop masthead height while preserving mobile behavior.

### Beta Notice Caution

A prior beta notice attempt reportedly had to be undone. Future beta notice work should use a shared defensive component rather than directly disturbing mastheads, footers, routing, or page-specific design.
