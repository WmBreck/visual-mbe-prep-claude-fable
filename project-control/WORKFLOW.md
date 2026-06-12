# Workflow — Visual MBE Prep / Core Legal Rules

This file defines the operating rhythm for ChatGPT, Codex, GitHub, and human review.

## Core Principle

GitHub is the project source of truth.

ChatGPT conversation history is useful, but it is not durable enough to manage this project by itself.

## Required Startup Read

Before beginning every repository task, agents must read:

- `AGENTS.md`
- `project-control/CURRENT_STATE.md`
- `project-control/WORKFLOW.md`
- `project-control/OPEN_TASKS.md`
- `project-control/CHANGE_LOG.md`
- `project-control/DECISION_LOG.md`
- `project-control/AGENT_REPORTS.md`, if it exists

If a listed file is missing, note that fact before creating or modifying it.

## Role Split

### Breck

- Sets product direction.
- Reviews visual previews.
- Approves merges and public-facing changes.
- Reports when something looks wrong or feels off.

### ChatGPT

- Inspects GitHub directly when available.
- Reduces repetitive manual work.
- Maintains strategic coherence.
- Produces Codex prompts when implementation is needed.
- Reviews project-control files, diffs, PR summaries, and architectural risks.
- Suggests process improvements proactively.

### Codex / IDE Agent

- Implements code changes.
- Uses short-lived branches.
- Opens or updates PRs.
- Updates project-control documentation when work changes project state.
- Provides preview links, test notes, and risk notes.

### GitHub

- Stores source code.
- Stores project-control documentation.
- Stores issues, PRs, commits, and review history.
- Serves as durable memory for current and future agents.

## Standard Workflow

1. Start from `main` unless an active branch is already approved.
2. Read the required startup files.
3. Create or use the approved short-lived branch.
4. Make only the requested changes.
5. Preserve listed no-touch areas.
6. Update relevant project-control files.
7. Append a concise durable report to `project-control/AGENT_REPORTS.md`.
8. Run appropriate checks for the change.
9. Commit the task changes.
10. Push the working branch to GitHub.
11. Unless Breck or ChatGPT expressly says "do not open a PR," open or update a pull request from the working branch to `main`.
12. Do not merge the pull request.

If a PR cannot be opened, record exactly why and include the branch name and commit hash so ChatGPT can inspect the branch directly.

## PR Body Requirements

The PR body must include:

- summary of the task
- files changed
- project-control files updated
- durable report location
- tests/checks performed
- known risks
- rollback notes
- recommended next step

## Documentation-Only Updates

Documentation-only changes may be committed directly to `main` when the user expressly authorizes them and no runtime site files are touched.

Even then:

- Record the change in `CHANGE_LOG.md` when meaningful.
- Avoid changing code, deployment configuration, schema files, or visual assets.
- Add or update a durable report in `AGENT_REPORTS.md`.

## Related Project-Control Updates

- If the task involved implementation, update `project-control/CHANGE_LOG.md`.
- If the task involved architecture, schema, database structure, rule authority, AI tutor behavior, workflow, or branding decisions, update `project-control/DECISION_LOG.md`.
- If the task created, completed, deferred, or discovered work, update `project-control/OPEN_TASKS.md`.
- If the task changed the current branch, deployment, or stability posture, update `project-control/CURRENT_STATE.md`.
- If the task changed process requirements, update `project-control/WORKFLOW.md`.
- If no project-control file other than `AGENT_REPORTS.md` needs updating, state why in the report.

## Durable Reporting Requirement

At the end of every task, the final report must not live only in chat. Add a durable entry to:

`project-control/AGENT_REPORTS.md`

Use this format:

```markdown
## Agent Report — YYYY-MM-DD — [short task name]

### Agent
Codex

### Branch
[branch name]

### Commit(s)
[list commit hashes if any]

### Pull Request
[PR number or URL if any]

### Task Summary
[brief explanation of what was requested]

### Work Completed
- [item]

### Files Changed
- [path] — [brief reason]

### Project-Control Files Updated
- [file]
- Or: “None, because [reason].”

### Tests / Checks Performed
- [check]

### Known Risks / Regressions to Verify
- [risk]

### Questions / Blockers
- [question or “None”]

### Recommended Next Step
[one concrete next action]
```

## Repetitive-Work Trigger

If the same manual action happens more than twice, create a better workflow.

Examples:

- Repeatedly pasting Codex reports: move summaries into PRs, issues, or project-control docs.
- Repeatedly asking for branch status: inspect GitHub directly or create a status file.
- Repeatedly asking for testing results: add a PR checklist.
- Repeatedly worrying about lost context: update `CURRENT_STATE.md`.
- Repeatedly explaining agent rules: update `AGENTS.md`.

## Before Asking Breck To Retrieve Information

Ask first:

- Can ChatGPT inspect this through the GitHub connector?
- Can Codex inspect this in the IDE?
- Is this already in a PR, issue, commit, or project-control file?
- Would a screenshot be easier than a manual explanation?
- Should this become a durable checklist or template?

## No-Touch Areas Unless Expressly Authorized

- Mastheads
- Footers
- Logos
- Routing
- Supabase schema
- Rule ingestion pipeline
- AI tutor logic
- Domain/deployment settings

## Preview Discipline

For any visible site change:

- Get a preview URL.
- Test desktop layout.
- Test mobile layout.
- Verify that existing navigation still works.
- Verify that no unintended masthead/footer/routing changes occurred.

## Rollback Discipline

Every risky change should answer:

- What files changed?
- How would we undo this?
- Was there a backup tag, branch, or clean baseline?
- What exact commit introduced the change?

## Final Chat Response Format

Final chat responses to Breck should be short and include only:

- branch name
- commit hash
- PR link, if any
- location of the durable report
- one recommended next step

## Current Preferred Implementation Model

- ChatGPT: strategy and review.
- Codex: implementation.
- GitHub: durable project memory.
- Cloudflare preview: visual proof.
- Project-control docs: cross-agent continuity.
