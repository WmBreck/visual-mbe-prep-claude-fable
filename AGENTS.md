Status: Active
Last reviewed: 2026-05-31
Purpose: Repository-level instructions for AI agents working in this project.

# Core Legal System — Agent Instructions

## Repository

WmBreck/visual-mbe-prep

---

# First Rule: Read Project-Control Files

For a short current entry point, start with `docs/active/PROJECT_STATUS.md`.

Before proposing, coding, reviewing, or merging meaningful changes, every agent must read the project-control documentation:

1. `AGENTS.md`
2. `project-control/CURRENT_STATE.md`
3. `project-control/WORKFLOW.md`
4. `project-control/OPEN_TASKS.md`
5. `project-control/CHANGE_LOG.md`
6. `project-control/DECISION_LOG.md`
7. `project-control/AGENT_REPORTS.md` when it exists

These files are the durable project memory. Chat history, pasted reports, and local recollection are secondary.

If a project-control file conflicts with direct repository evidence, inspect the repository and update the documentation rather than relying on stale text.

---

# Architecture Context

This repository began as Visual MBE Prep and now supports a broader Core Legal System architecture. Future agents must distinguish these layers:

- **Shared Rules Database / Core Legal Rules Database Layer**: platform infrastructure for legal-rule content, authority metadata, citations, verification state, rule relationships, future embeddings, and AI retrieval. This is shared infrastructure, not the Core Legal Rules website.
- **Visual MBE Prep**: the `visualmbeprep.com` product for bar applicants, visual learning, issue recognition, and memory reinforcement.
- **Core Legal Rules**: the `corelegalrules.com` product for cautious, authority-centered legal rule browsing and reference.

Treat legal-content data as shared platform data unless a file, field, or task explicitly scopes it to one product. Product-specific UI choices must not be allowed to rewrite shared legal-content assumptions.

Unverified doctrine must not be represented as authoritative, final, or approved. Any future AI feature must ground answers in canonical authority where possible and must preserve verification and authority-status metadata.

---

# Workflow Rules

1. Never commit directly to the production/default branch for runtime, design, schema, routing, deployment, database, or AI tutor changes.
2. Always work on short-lived feature branches for code or site behavior changes:
   - `feature/<descriptive-name>` or `work/<descriptive-name>`
3. Push changes directly to GitHub.
4. Open or update a Pull Request targeting the protected default branch unless Breck or ChatGPT expressly says "do not open a PR."
5. Never merge PRs automatically.
6. Never deploy directly to production.
7. Do not provide downloadable ZIP files, Google Drive bundles, or local file packages unless explicitly requested.
8. Documentation-only project-control updates may be committed directly to `main` only when expressly authorized by the user and when no runtime files are touched.

Preferred workflow:

feature branch → PR → Cloudflare preview → user review → merge to production

At the end of every repository task:

1. Commit completed work.
2. Push the working branch.
3. Append a durable report to `project-control/AGENT_REPORTS.md`.
4. Update other project-control files when relevant.
5. Unless Breck or ChatGPT expressly says "do not open a PR," open or update a pull request to `main`.
6. Do not merge the pull request.

If a PR cannot be opened, document exactly why and provide the branch name and commit hash.

---

# User-Burden Reduction Rule

The user should not have to repeatedly paste reports, reconstruct branch status, retrieve logs, or remember project state when an integration or repository file can supply that information.

Before asking the user to retrieve or paste information, ask:

- Can I inspect this through the GitHub connector?
- Can I inspect the branch, PR, commit, diff, issue, or file directly?
- Is this information already in project-control documentation?
- Should this become a GitHub issue, PR checklist, workflow file, script, or durable log entry?
- Can Codex, GitHub Actions, Cloudflare, Supabase, or in-app telemetry automate this?

If the same manual action happens more than twice, propose a better workflow.

---

# Required Documentation Updates

For every meaningful change, update the relevant project-control file in the same branch/PR:

- `CURRENT_STATE.md` — when current branch, deployment posture, stable baseline, active workstream, or no-touch areas change.
- `CHANGE_LOG.md` — when a meaningful implementation, rollback, documentation, schema, UI, or deployment change occurs.
- `DECISION_LOG.md` — when an architectural, branding, authority, workflow, pedagogy, or AI behavior decision becomes durable.
- `OPEN_TASKS.md` — when work is added, deferred, completed, blocked, or reprioritized.
- `WORKFLOW.md` — when the project operating process changes.
- `AGENT_REPORTS.md` — at the end of every task.

If no project-control update is needed besides `AGENT_REPORTS.md`, the durable report and PR summary must say why.

---

# Handling Codex Reports

When Codex finishes a task:

1. Prefer inspecting the pushed branch, PR, commit, and diff directly through GitHub.
2. If the work only exists locally and is not yet pushed, the user may paste the report into the relevant project thread.
3. Summarize durable information into project-control files or a GitHub issue; do not leave important state only in chat.
4. If the Codex report describes database restructuring, schema design, rule ingestion, authority metadata, or sorting/organization logic, update `DECISION_LOG.md`, `OPEN_TASKS.md`, and `CURRENT_STATE.md` as appropriate.
5. If the Codex report describes completed implementation, update `CHANGE_LOG.md`.

---

# UI / UX Principles

Visual MBE Prep should feel:

- calm
- scholarly
- premium
- cognitively organized
- legally serious
- mobile-first

Preferred aesthetic:

- parchment/off-white backgrounds
- restrained navy accents
- muted gold accents
- elegant typography
- generous whitespace
- low visual noise

Avoid:

- flashy SaaS aesthetics
- crypto-style UI
- neon/glow effects
- excessive animations
- black dashboard styling

Core Legal Rules should remain restrained, reference-oriented, and authority-first. It should help users navigate foundational legal doctrine without implying jurisdiction-specific advice or final verification.

---

# Product Positioning

Core positioning:

“MBE Prep informed by cognitive science.”

Preferred supporting language:

“Visual review designed for efficient repetition, with optional AI-assisted reasoning support.”

Visual cues should be framed as:

- retrieval aids
- recognition aids
- repetition aids

Do NOT frame the system as:

- image memorization
- visual learning styles
- neuroscience gimmicks

AI is optional support, not the core identity.

Shared system tagline/philosophy:

- “Understand. Recognize. Remember.”
- “Understand → Recognize → Remember”
- Avoid “memorize” in user-facing language unless specifically required for legal/exam context.

---

# Authority and AI Tutor Principles

The project should prioritize answer reliability and authority discipline.

- Prefer canonical legal authority where available.
- Clearly label secondary sources such as Wex as secondary/explanatory.
- Avoid unsupported AI explanation when rule text, statutory text, or canonical authority can be cited or linked.
- Treat quiz answer reliability as a core product risk.
- Wrong-answer explanations should be authority-grounded where feasible.
- For rule data, preserve precise authority metadata when available, including authority type, primary citation, and additional citations.

---

# Preservation Requirements

Do not break:

- subject navigation
- study sheets
- review tracking
- rule cards
- AI tutor functionality
- desktop sidebar behavior
- Cloudflare deployment workflow
- mobile responsiveness

Preserve rollback capability and clean Git history.

Do not touch without explicit approval:

- mastheads
- footers
- logos
- routing
- Supabase schema
- rule ingestion pipeline
- AI tutor logic
- domain/deployment settings

---

# Mobile Priority

Assume most users will use phones.

Prioritize:

- readability
- cognitive simplicity
- restrained layout
- thumb-friendly navigation
- low visual clutter

Always test:

- iPhone-sized layouts
- responsive behavior
- desktop fallback behavior

---

# Pull Request Deliverables

After completing changes, always provide:

- branch URL
- PR URL
- Cloudflare preview URL when available
- concise summary of changes
- mobile testing checklist for visible changes
- known risks/regressions to verify

The PR body must include:

- summary of the task
- files changed
- project-control files updated
- durable report location
- tests/checks performed
- known risks
- rollback notes
- recommended next step

---

# Review Discipline

Before recommending merge, agents must:

- inspect the changed files and diff
- verify the change matches the requested scope
- check that no-touch areas were not modified without authorization
- check mobile impact where relevant
- check that project-control documentation was updated where required
- check whether any new risk should become an open task
- require Breck/user approval before merge
