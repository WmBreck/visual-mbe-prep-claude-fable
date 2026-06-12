# Open Tasks — Visual MBE Prep / Core Legal Rules

This file captures active and deferred work so tasks are not lost in chat history.

## Current High-Priority Tasks

### 0. Verification Implementation

Status: S0 complete on `work/s0-authority-corpus`; S1-S5 not started

Tasks:

- [x] S0 lazy authority corpus: citation extraction, canonical text fetch/cleanup, manifest, and tests
- [ ] S1 deterministic claim decomposition
- [ ] S2 verification orchestration
- [ ] S3 adversarial challenge framework
- [ ] S5 exception routing and batch report

### 1. Project-Control Documentation Foundation

Status: in progress

Tasks:

- [x] Create `project-control/CURRENT_STATE.md`
- [x] Create `project-control/CHANGE_LOG.md`
- [x] Create `project-control/DECISION_LOG.md`
- [x] Create `project-control/OPEN_TASKS.md`
- [x] Create `project-control/WORKFLOW.md`
- [x] Add `project-control/AGENT_REPORTS.md`
- [x] Align `AGENTS.md` with the new project-control files
- [x] Codify the durable reporting workflow as a standing repository requirement
- [x] Codify the pull-request requirement for completed repository tasks unless explicitly waived
- [ ] Add pull request template requiring project-control updates
- [ ] Add issue template for Codex implementation tickets
- [ ] Reconcile older root-level control documents (`PROJECT_CONTROL.md`, `PROJECT_CHANGE_LOG.md`) with the newer `project-control/` directory structure after PR #14 is reviewed

### 2. Shared Beta Notice

Status: pending

Goal:

Create a shared Core Legal System beta notice that can be reused across current pages without altering mastheads, logos, footers, routing, Supabase, AI tutor logic, rule ingestion, or database files.

Acceptance direction:

- Use shared CSS/JS or shared component structure.
- Insert notice beneath existing masthead/header only when a safe target is found.
- Do not duplicate the notice.
- Fail safely if no approved target exists.
- Include rollback note.
- Test desktop and mobile.

### 3. Core Legal Rules / Visual MBE Prep Shared Architecture Stabilization

Status: active PR

Pull request: https://github.com/WmBreck/visual-mbe-prep/pull/14

Goal:

Clarify which pieces are shared across the system and which remain site-specific.

Topics:

- Shared rules database / platform layer versus Core Legal Rules website.
- Visual MBE Prep and Core Legal Rules as separate products.
- Shared branding principles.
- Shared footer/brand philosophy.
- Shared beta status.
- Shared rule/authority source architecture.
- Distinct mastheads/domains for each product.

### 4. Rule Authority and Answer Reliability Review

Status: pending

Reason:

A quiz answer error was identified involving diversity jurisdiction. This created concern because users may rely on answer explanations.

Tasks:

- Create validation workflow for quiz answers.
- Prioritize answer checking before public promotion.
- Consider authority-backed explanations for wrong answers.
- Add issue/question-level metadata for verification status.

### 5. AI Tutor Authority Grounding

Status: pending architecture

Direction:

- AI should point users to canonical authority where possible.
- Secondary sources such as Wex should be clearly labeled as secondary/explanatory.
- Avoid unsupported explanation from the AI when canonical authority can be quoted or linked.
- Consider popup explanations when a user selects a wrong quiz answer.

### 6. Public-Readiness / Reddit Outreach Strategy

Status: deferred until reliability improves

Condition before outreach:

- Mobile landing/orientation fixed.
- Answer reliability workflow started.
- Beta notice implemented cleanly.
- Core positioning language stable.
- Public-facing pages free of obvious errors.

## Standing Maintenance Tasks

- Keep `CURRENT_STATE.md` accurate after major changes.
- Add entries to `CHANGE_LOG.md` for meaningful changes.
- Add durable architectural decisions to `DECISION_LOG.md`.
- Add durable task reports to `AGENT_REPORTS.md`.
- Close or revise tasks in this file as work is completed.
- Prefer GitHub Issues for implementation-sized tasks.

## User Burden Reduction Rule

When Breck is repeatedly asked to copy/paste reports, manually search GitHub, manually retrieve logs, or reconstruct what happened, stop and ask whether the task can be handled by available integrations, project-control files, GitHub Issues, templates, automated checks, preview URLs, logs, or telemetry.
