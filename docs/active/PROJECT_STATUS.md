Status: Active
Last reviewed: 2026-05-31
Purpose: Concise current-project entry point for humans and AI agents.

# Project Status

## Live Products

- Core Legal Rules: `corelegalrules.com`
- Visual MBE Prep: `visualmbeprep.com`
- Repository: `WmBreck/visual-mbe-prep`

## Current Priority

Keep the two public products stable while improving repository hygiene, project-control clarity, and shared legal-rule governance. Public UI, routing, data, and AI behavior should change only when a task expressly authorizes it.

## Source Of Truth

- GitHub is the durable project memory.
- This file is the short AI-readable entry point.
- `project-control/` contains detailed current workflow, state, task, decision, change-log, and agent-report records.
- Root-level files such as `PROJECT_CONTROL.md`, `PROJECT_CHANGE_LOG.md`, `Project_Map.md`, and `DEPLOYMENT.md` contain legacy or detailed context; do not treat them as current instructions when they conflict with `docs/active/` or `project-control/`.
- Archived docs are historical only.

## Branch And Deployment Policy

- Work on short-lived branches.
- Open or update a PR to `main` unless Breck or ChatGPT expressly says not to.
- Do not merge automatically.
- `main` is the production branch for Cloudflare Pages.
- Use Git commits, PRs, and tags for rollback. Do not create duplicate `old`, `backup`, or `final` copies of runtime files.

## No-Touch Areas Unless Expressly Authorized

- Mastheads, logos, footers, and public page layouts.
- Routing and domain behavior.
- Supabase schema, migrations, production data, and rule ingestion.
- AI tutor behavior and API routing.
- Quiz/card behavior and legal-rule content.
- Deployment settings and environment variables.

## Future Codex Instructions

- Read `docs/active/PROJECT_STATUS.md` first.
- Touch only files expressly authorized by the user prompt.
- Do not treat archived documents as current instructions.
- Do not duplicate old code for rollback.
- Use Git history, PRs, and tags for rollback.
- Keep documentation updates short.
- For Level 1 tasks, avoid broad architecture review unless the prompt requires it.

## AI Handoff Note

Start here, then read only the additional project-control files required by the task level and risk. Prefer concise updates over new long documents.
