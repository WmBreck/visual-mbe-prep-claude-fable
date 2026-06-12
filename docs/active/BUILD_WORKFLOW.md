Status: Active
Last reviewed: 2026-05-31
Purpose: Short workflow for safe, low-waste repository changes.

# Build Workflow

## Small Changes

- Classify the task level before acting.
- Inspect only the files needed for the task.
- Make the smallest safe change.
- Run `git diff --check`.
- Commit on a short-lived branch.
- Push and open a PR unless expressly told not to.

## Larger Or Riskier Changes

- Read the relevant `project-control/` files before editing.
- Identify no-touch areas before modifying files.
- Keep public UI, database, routing, AI tutor, and deployment changes separate unless the task explicitly combines them.
- Prefer a plan and review checkpoint before broad edits.

## Rollback

- Use Git commits, PRs, and tags for rollback.
- Do not copy runtime files into `old`, `backup`, `final`, or similar names.
- If a historical snapshot is needed, create a tag with a clear name and note it in the PR or change log.

## Documentation

- Keep new docs short, dated, and AI-readable.
- Prefer updating an existing active doc over creating another long planning file.
- Archive or label superseded guidance instead of letting it compete with active instructions.
