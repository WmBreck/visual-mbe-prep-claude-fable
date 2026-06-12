Status: Active
Last reviewed: 2026-05-31
Purpose: Records the lean project-control cleanup classification and follow-up recommendations.

# Repository Cleanup Report

## Files Reviewed

- `AGENTS.md`
- `project-control/CURRENT_STATE.md`
- `project-control/WORKFLOW.md`
- `project-control/OPEN_TASKS.md`
- `project-control/CHANGE_LOG.md`
- `project-control/DECISION_LOG.md`
- `project-control/AGENT_REPORTS.md`
- `PROJECT_CONTROL.md`
- `PROJECT_CHANGE_LOG.md`
- `Project_Map.md`
- `DEPLOYMENT.md`
- Repository markdown/file inventory for backup-like names.

## Files Created

- `docs/active/PROJECT_STATUS.md`
- `docs/active/ARCHITECTURE_DECISIONS.md`
- `docs/active/BUILD_WORKFLOW.md`
- `docs/active/DOCUMENTATION_HYGIENE.md`
- `docs/active/REPO_CLEANUP_REPORT.md`
- `docs/archive/README.md`

## Files Moved To Archive

None.

The older root-level documents still contain detailed deployment, schema, project-map, and historical context. They should be reconciled in a later targeted pass rather than moved automatically.

## Files Left Untouched Because Status Was Uncertain

- `PROJECT_CONTROL.md` — long-form mixed current and historical control document.
- `PROJECT_CHANGE_LOG.md` — database-oriented change-log guidance that may still map to Supabase `project_change_log`.
- `Project_Map.md` — useful system and content-pipeline map, partly historical.
- `DEPLOYMENT.md` — contains historical deployment details and current warnings.
- `legacy-homepage/index.html` — intentional preserved production homepage snapshot.
- `content/civpro/civpro_atomic_rules_backup.md` — likely source-content backup; do not delete without content-owner review.

## Recommended Next Cleanup Steps

- Reconcile root-level `PROJECT_CONTROL.md`, `PROJECT_CHANGE_LOG.md`, `Project_Map.md`, and `DEPLOYMENT.md` into `docs/active/` or `docs/archive/` in a separate documentation-only PR.
- Add a PR template requiring project-control updates and no-touch-area confirmation.
- Add an issue template for Codex implementation tickets.
- Consider tagging known stable public-site states instead of preserving future duplicate runtime files.

## Risks Or Uncertainties

- Some root-level docs contain both active and historical guidance, so moving them now could hide useful operational details.
- Backup-like content files may be part of the rule-ingestion corpus and should not be deleted in a repository-hygiene pass.
- This cleanup intentionally does not change runtime files, database files, deployment config, legal content, or public UI.
