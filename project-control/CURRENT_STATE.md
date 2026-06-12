# Current State — Visual MBE Prep / Core Legal Rules

Last updated: 2026-05-31

## Purpose

This file is the first checkpoint for any human or AI agent working in this repository. Read it before proposing, coding, reviewing, or merging changes.

The goal is to keep project state durable in GitHub instead of relying on long chat threads, pasted status reports, or memory.

## Repository

- Repository: `WmBreck/visual-mbe-prep`
- Default branch: `main`
- Current stable baseline known to ChatGPT: `1f404d3ecd908e58e9b3bb65c8f936dd0a7557a0`
- Baseline commit message: `Restore Visual MBE Prep domain landing page`
- Repo visibility: public

## Branch / PR Posture

- Active branch for architecture stabilization: `work/shared-rules-architecture-stabilization`
- Tracking branch: `origin/work/shared-rules-architecture-stabilization`
- Pull request: https://github.com/WmBreck/visual-mbe-prep/pull/14
- PR status note: opened for review; not merged. This branch has been updated with current `origin/main` by merge commit to improve mergeability.
- Active branch for Core Legal Rules social preview metadata: `work/core-social-preview`
- Social preview work status: adds homepage `<head>` metadata and `assets/core-legal-rules-social-preview.png`; no runtime layout, routing, Supabase, database, or AI tutor behavior change is intended.
- Production/default branch is not being modified directly by this workstream.

## Live Properties

- Visual MBE Prep: `visualmbeprep.com`
- Core Legal Rules: `corelegalrules.com`
- Hosting/deployment context: Cloudflare Pages is part of the deployment workflow.
- Verification status: verify live URLs after each merge to `main`.

## Product Surfaces

- `corelegalrules.com/` is represented by root `index.html`.
- `visualmbeprep.com/` is internally rewritten by `_worker.js` to `/visual-mbe-prep/`.
- `/visual-mbe-prep/civil-procedure/` contains the current Visual MBE Prep Civil Procedure card experience.

## Architecture Posture

- The repository supports the broader Core Legal System architecture.
- The shared rules database is platform infrastructure, distinct from the Core Legal Rules website.
- Visual MBE Prep and Core Legal Rules are separate products that consume or will consume shared legal-rule infrastructure.

## Current Operating Rule

Use GitHub as the source of truth.

Preferred workflow:

1. Read `AGENTS.md` and the project-control files.
2. Inspect current repository state before recommending changes.
3. Make changes on a short-lived branch unless the user expressly authorizes a direct documentation-only update.
4. Commit completed work.
5. Push the working branch.
6. Append a durable report to `project-control/AGENT_REPORTS.md`.
7. Open or update a pull request to `main` unless expressly instructed not to.
8. Merge only after user approval.
9. Update project-control files as part of the same work.

## Current Priority

Create and maintain durable project-control documentation so ChatGPT, Codex, GitHub tools, and future agents can recover project state without asking Breck to reconstruct it manually.

## Active Workstreams

- Core Legal Rules / Visual MBE Prep shared architecture stabilization.
- Durable project-control workflow and agent reporting.
- Shared beta notice / Core Legal System beta messaging.
- Visual MBE Prep masthead and coaching language refinements.
- Rule authority/database foundation and source-of-truth discipline.
- Future AI tutor behavior: canonical authority grounding, disclaimers for secondary sources, and wrong-answer explanations.

## Recent Known Stable Work

- Visual MBE Prep domain landing page restored on `main`.
- Desktop masthead refinement previously completed on a separate branch and reported as successful.
- Current concern: avoid repeating beta notice mistakes by using shared, defensive components and documenting rollback lessons.

## Known Risk Areas

Do not modify these without explicit approval:

- Mastheads
- Footers
- Logos
- Routing
- Supabase schema
- Rule ingestion pipeline
- AI tutor behavior
- Existing domain/deployment settings

## Required Agent Behavior

Agents must proactively reduce user burden. If a repetitive manual step appears, the agent should ask:

- Can I inspect this directly through GitHub?
- Can this be captured in project-control documentation?
- Can this be turned into a reusable checklist, issue template, PR template, or script?
- Can this be automated by Codex, GitHub Actions, Cloudflare, Supabase, or another existing integration?

The user should not have to remember or repeatedly paste information that can reasonably live in the repository.

## Next Recommended Step

Review PR #14 for architecture and workflow documentation, confirm mergeability, and decide whether root-level control files should remain legacy summaries or be reconciled into `project-control/`.
