Status: Active
Last reviewed: 2026-05-31
Purpose: Concise index of durable architecture and workflow decisions.

# Architecture Decisions

- 2026-05-31
  - Decision: `docs/active/PROJECT_STATUS.md` is the short entry point for future agents.
  - Reason: Reduces token use and prevents stale long-form documents from being treated as current instructions.
  - Supersedes: Ad hoc startup reads of every historical planning document for narrow tasks.

- 2026-05-31
  - Decision: Git history, branches, PRs, and tags are the rollback mechanism.
  - Reason: Duplicate `old`, `backup`, or `final` runtime files create confusion and stale code.
  - Supersedes: Preserving old code by copying files into backup filenames.

- 2026-05-30
  - Decision: Visual MBE Prep and Core Legal Rules are separate products in the Core Legal System ecosystem.
  - Reason: Each domain has a distinct audience and entry experience.
  - Supersedes: Treating the shared repository as a single landing-page product.

- 2026-05-30
  - Decision: The shared rules database/platform layer is distinct from the Core Legal Rules website.
  - Reason: Legal-rule content, authority metadata, citations, verification state, and future retrieval structures are shared infrastructure.
  - Supersedes: Equating "Core Legal Rules" website copy with the shared legal-rule database.

- 2026-05-30
  - Decision: Completed repository tasks should end with a pushed branch, durable report, and PR unless explicitly waived.
  - Reason: GitHub PRs provide a durable review surface and reduce manual report transfer.
  - Supersedes: Leaving final implementation reports only in chat.
