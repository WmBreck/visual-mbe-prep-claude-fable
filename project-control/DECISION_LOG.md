# Decision Log — Visual MBE Prep / Core Legal Rules

Status: Active
Last reviewed: 2026-05-31
Purpose: Durable decisions affecting architecture, workflow, branding, data, and AI behavior.

This file records durable decisions so they do not disappear into chat history.

## Decision Format

Each decision should include:

- Date
- Decision
- Rationale
- Consequences
- Revisit trigger

---

## 2026-05-31 — Use lean active docs as the current documentation entry point

### Decision

Future agents should start with `docs/active/PROJECT_STATUS.md` and then read only the additional project-control files required by the task level and risk.

### Rationale

The repository now has multiple long historical and project-control documents. A short active entry point reduces token use and lowers the risk of obsolete guidance being treated as current instruction.

### Consequences

- `docs/active/` is the concise current guidance layer.
- Root-level control documents remain available for context but should not override active docs or direct repository evidence.
- Archived or superseded documents should be labeled clearly.

### Revisit Trigger

Revisit if the docs structure is moved into a formal docs site or if project-control files are consolidated further.

---

## 2026-05-31 — Use Git history rather than duplicate files for rollback

### Decision

Rollback should rely on Git commits, PRs, and tags rather than copying runtime files into `old`, `backup`, `final`, or similar filenames.

### Rationale

Duplicate files create stale guidance/code and increase the chance future agents edit or rely on the wrong artifact.

### Consequences

- Do not create new backup copies of runtime files for rollback.
- Existing backup-like files should be reviewed before deletion because some may preserve source-content history.
- Stable states should be tagged when needed.

### Revisit Trigger

Revisit if a specific archival requirement calls for preserving a non-runtime source artifact outside Git history.

---

## 2026-05-30 — Pull requests are required unless explicitly waived

### Decision

Every repository task must end with an opened or updated pull request from the working branch to `main`, unless Breck or ChatGPT expressly says "do not open a PR."

### Rationale

Committed and pushed branches alone are not sufficient for review. A pull request gives Breck, ChatGPT, and future agents a stable review surface with changed files, discussion, and merge status.

### Consequences

- Agents must open or update PRs after pushing task branches.
- If a PR cannot be opened, agents must record the reason, branch name, and commit hash.
- PR bodies should include summary, files changed, project-control updates, durable report location, checks, risks, rollback notes, and next step.

### Revisit Trigger

Revisit if repository permissions, GitHub connector availability, or branch protection rules change.

---

## 2026-05-30 — Durable reporting workflow is a standing repository requirement

### Decision

Every repository task must follow the project-control startup read and end with a committed, pushed durable report in `project-control/AGENT_REPORTS.md`.

### Rationale

The repository now depends on durable project-control files for cross-agent continuity. Final reports should be inspectable in GitHub without relying on chat history.

### Consequences

- `project-control/AGENT_REPORTS.md` must be updated for each task.
- Other project-control files must be updated when relevant.
- Important implementation and review context should not live only in chat.

### Revisit Trigger

Revisit if project-control reporting becomes too noisy or if an automated reporting workflow replaces manual report entries.

---

## 2026-05-30 — GitHub is the project memory source of truth

### Decision

Use GitHub repository documentation as the durable source of project memory rather than relying on ChatGPT conversation history, pasted Codex reports, or Breck's memory.

### Rationale

The project now includes multiple sites, shared architecture questions, Codex work, Cloudflare deployment, Supabase considerations, AI tutor design, rule authority metadata, and frequent visual/UI iterations. Chat threads alone are no longer reliable enough.

### Consequences

- Project-control files must be created and maintained.
- ChatGPT and Codex should read repository state before recommending substantial work.
- Breck should not be asked to paste information that the assistant can inspect through GitHub.
- Repetitive manual work should be converted into repo docs, templates, checklists, scripts, or integration workflows.

### Revisit Trigger

Revisit if GitHub connector access becomes unavailable or if the project moves to a different repository or organization.

---

## 2026-05-30 — Keep ChatGPT as strategist/reviewer and Codex as implementer

### Decision

Use ChatGPT primarily for strategy, architecture, documentation discipline, workflow design, and review. Use Codex/VS Code/GitHub PR workflows for implementation.

### Rationale

The user benefits from explicit guidance and wants to avoid manually coordinating complex tooling. Codex is better suited to editing and testing code, while ChatGPT is better positioned to maintain strategic coherence and detect process problems.

### Consequences

- ChatGPT should provide Codex prompts when code changes are needed.
- ChatGPT should inspect GitHub directly where possible.
- Codex should update project-control documentation as part of each implementation task.
- PRs and preview links should be the review boundary for site changes.

### Revisit Trigger

Revisit if ChatGPT gains more complete live IDE/project workspace access or if Codex/GitHub integration changes materially.

---

## 2026-05-30 — Shared beta notice should be defensive and externalized

### Decision

The beta notice should be implemented as a shared, defensive, reusable component/file set rather than as hand-edits inside each page's masthead or layout.

### Rationale

A prior beta notice attempt reportedly had to be undone. The goal is a notice that can be added/removed across the system without disturbing mastheads, logos, routing, footers, or page-specific designs.

### Consequences

- Use shared assets when implementing beta notice behavior.
- Do not modify mastheads themselves.
- Insert beneath approved header/masthead targets only when safe.
- Avoid duplicate notices.
- If no safe insertion target exists, do nothing and log a warning.

### Revisit Trigger

Revisit when the product exits beta or when there is a formal shared layout system.

---

## 2026-05-30 — Avoid user-facing claims based on vague neuroscience

### Decision

Use careful language around cognitive science and neuroscience. Avoid exaggerated claims, gimmicky framing, or implying proof beyond what is supported.

### Rationale

The brand should feel serious and legitimate to law students, lawyers, bar takers, and academic reviewers. Overstated neuroscience claims would undermine credibility.

### Consequences

Preferred language should emphasize recognition, retrieval, repetition, understanding, and reasoning support rather than unsupported learning-style claims or image memorization.

### Revisit Trigger

Revisit after sourcing and legal/educational positioning research is completed.
