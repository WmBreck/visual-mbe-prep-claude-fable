# Agent Reports

## Agent Report — 2026-06-14 — S1 Deterministic Claim Decomposition

### Agent
Codex

### Branch
`work/s1-claim-decomposition`

### Commit(s)
Pending final commit for this report entry.

### Pull Request
None. The task expressly prohibited opening a PR to `main`.

### Task Summary
Build only S1 deterministic claim decomposition using the existing enriched-rule
JSON structure, without inventing rule-schema fields, model/API/network calls,
or changes to S0, production, site, deployment, schema, validator, enrichment,
content, or tutor files.

### Work Completed
- Added `pipeline/decompose.py`, a stdlib-only deterministic `run` CLI.
- Generated 11 claim-envelope files containing 133 typed claims.
- Applied the common-law override to black-letter claims when an existing rule
  has `authority_label` and no citations.
- Preserved exact existing citation strings, field order, list order, and
  exact trap-delimiter behavior.
- Added full-corpus structural tests and byte-identical golden tests for
  CP-001, CP-203, and CP-204.

### Files Added
- `pipeline/decompose.py`
- `pipeline/claims/*.json` — 11 generated claim files.
- `pipeline/tests/test_claim_decomposition.py`
- `pipeline/tests/golden/CP-001.claims.json`
- `pipeline/tests/golden/CP-203.claims.json`
- `pipeline/tests/golden/CP-204.claims.json`

### Project-Control Files Updated
- `project-control/AGENT_REPORTS.md` — this report only, per the task's
  add-only constraint.

### Tests / Checks Performed

`python3 -m pipeline.decompose run`:

```text
T-001: 8 claims (BL=0 AP=1 CL=5 PD=2)
T-002: 8 claims (BL=0 AP=1 CL=5 PD=2)
T-003: 8 claims (BL=0 AP=1 CL=5 PD=2)
CP-201: 14 claims (BL=11 AP=1 CL=0 PD=2)
CP-202: 14 claims (BL=11 AP=1 CL=0 PD=2)
CP-203: 14 claims (BL=11 AP=1 CL=0 PD=2)
CP-204: 14 claims (BL=0 AP=1 CL=11 PD=2)
CP-205: 14 claims (BL=11 AP=1 CL=0 PD=2)
CP-001: 13 claims (BL=10 AP=1 CL=0 PD=2)
CP-097: 13 claims (BL=10 AP=1 CL=0 PD=2)
EV-002: 13 claims (BL=10 AP=1 CL=0 PD=2)
TOTAL: 11 rules, 133 claims
```

`python3 -m pipeline.tests.test_claim_decomposition`:

```text
[PASS] sanity band CP-001 — 13 claims
[PASS] sanity band CP-097 — 13 claims
[PASS] sanity band CP-201 — 14 claims
[PASS] sanity band CP-202 — 14 claims
[PASS] sanity band CP-203 — 14 claims
[PASS] sanity band CP-204 — 14 claims
[PASS] sanity band CP-205 — 14 claims
[PASS] sanity band EV-002 — 13 claims
[PASS] sanity band T-001 — 8 claims
[PASS] sanity band T-002 — 8 claims
[PASS] sanity band T-003 — 8 claims
[PASS] all claims have required keys and value types
[PASS] all claim_id abbreviations match type
[PASS] all blocking flags match type
[PASS] all common-law overrides applied
[PASS] claim_id uniqueness
[PASS] determinism CP-001 second run
[PASS] golden CP-001
[PASS] golden CP-203
[PASS] golden CP-204

20 assertions, 0 failures
```

Additional checks:
- `python3 -m compileall -q pipeline/decompose.py pipeline/tests/test_claim_decomposition.py`
- `git diff --check`

### Known Risks / Regressions to Verify
- Existing rule JSON contains traps that do not use the exact delimiter
  ` — wrong: `. Per the compatibility-first specification, those traps are
  emitted as whole-string claims with empty context rather than guessed splits.
- Rule IDs with at least one unmatched trap: `T-001`, `T-002`, `T-003`,
  `CP-202`, `CP-204`, `CP-205`, `EV-002`.
- CP-204 `exam_traps[0]` uses ` — wrong when` rather than the exact delimiter;
  its whole-string treatment is intentionally frozen in the golden file.
- Pre-existing unstaged S0 `fetched_at`/manifest timestamp modifications under
  `pipeline/authority/` were present before S1 work. They were preserved,
  excluded from the S1 commit, and not modified as part of this task.

### Questions / Blockers
None.

### Recommended Next Step
Review the S1 claim outputs and exact-delimiter compatibility behavior before
starting S2 as a separate task.

## Agent Report — 2026-06-12 — S0 Authority Corpus

### Agent
Codex

### Branch
`work/s0-authority-corpus`

### Commit(s)
Pending final commit for this report entry.

### Pull Request
None. This sandbox task requested a branch commit only and explicitly excluded
work on the original repository.

### Task Summary
Implement only Step 1 / S0 Authority Corpus from
`VERIFICATION_IMPLEMENTATION_PLAN.md`, without credentials, production
services, deployment, or S1-S5 work.

### Work Completed
- Added a Python 3 stdlib CLI to extract enriched-rule citations and fetch a
  curated lazy authority corpus.
- Added citation normalization so subsection citations resolve to base
  authority records.
- Isolated operative rule/statute text while stripping page chrome, advisory
  notes, source credits, amendment histories, and Rule 4 appended forms.
- Generated 30 hashed authority records, citation coverage list, and manifest.
- Added phrase, cleanliness, schema, hash-integrity, manifest-coverage, and
  repeated-fetch hash-stability assertions.

### Files Changed
- `pipeline/authority_fetch.py` — S0 extract/fetch CLI.
- `pipeline/authority/` — README, citation list, 30 authority records, manifest.
- `pipeline/tests/` — stdlib S0 acceptance test module.
- `project-control/CURRENT_STATE.md` — records S0 branch posture.
- `project-control/OPEN_TASKS.md` — records S0 completion and S1-S5 remaining.
- `project-control/CHANGE_LOG.md` — logs the S0 implementation.
- `project-control/DECISION_LOG.md` — records the local hashed-authority design.
- `project-control/AGENT_REPORTS.md` — this durable report.

### Project-Control Files Updated
- `project-control/CURRENT_STATE.md`
- `project-control/OPEN_TASKS.md`
- `project-control/CHANGE_LOG.md`
- `project-control/DECISION_LOG.md`
- `project-control/AGENT_REPORTS.md`

### Tests / Checks Performed
- `python3 -m pipeline.authority_fetch extract` — wrote 7 distinct citations.
- `python3 -m pipeline.authority_fetch fetch` — 30 fetched, 0 missing.
- `python3 -m pipeline.tests.test_authority_corpus` — 104 assertions, 0 failures.
- `python3 -m pipeline.validate pipeline/samples` — 3 rules, 0 errors/warnings.
- `python3 -m pipeline.validate pipeline/out/civpro-top5` — 5 rules, 0 errors,
  1 pre-existing expected common-law warning for CP-204.
- `python3 -m compileall -q pipeline`
- `git diff --check`

### Known Risks / Regressions to Verify
- Constitution Congress returned HTTP 403 to the stdlib client. Amendment VII
  therefore uses the official National Archives transcript fallback; revisit
  when Constitution Congress permits reliable automated retrieval.
- Cornell LII is the curated source mirror for seeded FRCP/FRE/U.S. Code text.
  Its page-boundary conventions are covered by tests but may change later.
- No site/runtime behavior changed; no mobile or Cloudflare testing applies.

### Questions / Blockers
None. Manifest `missing` is empty.

### Recommended Next Step
Review the S0 corpus diff and source fallback before scheduling S1 as a separate
task.

## Agent Report — 2026-05-31 — PR 14 Narrow Cleanup

### Agent
Codex

### Branch
`work/shared-rules-architecture-stabilization`

### Commit(s)
Pending commit for this report entry.

### Pull Request
https://github.com/WmBreck/visual-mbe-prep/pull/14

### Task Summary
Make a narrow cleanup update to PR #14 by defensively guarding `project_change_log` migration logic and restoring explicit review-discipline instructions in `AGENTS.md`.

### Work Completed
- Read all required project-control startup files.
- Updated `supabase/migrations/20260530_architecture_scope_metadata.sql` so all `public.project_change_log` column, comment, index, and insert logic runs only when `to_regclass('public.project_change_log') is not null`.
- Added an explicit `Review Discipline` section to `AGENTS.md`.
- Avoided public UI, masthead, footer, logo, routing, AI tutor, deployment, production data, and unrelated Supabase changes.

### Files Changed
- `supabase/migrations/20260530_architecture_scope_metadata.sql` — adds defensive guard around `project_change_log` logic.
- `AGENTS.md` — restores explicit review-discipline requirements before recommending merge.
- `project-control/AGENT_REPORTS.md` — records this cleanup task report.

### Project-Control Files Updated
- `project-control/AGENT_REPORTS.md`

### Tests / Checks Performed
- Read required startup files.
- Inspected the target migration before editing.
- Ran `git diff --check`.
- Scanned edited files for conflict markers.
- Pushed branch to update PR #14.
- Queried GitHub PR mergeability after push.

### Known Risks / Regressions to Verify
- Supabase migration syntax was not executed against a database in this environment; review the guarded PL/pgSQL before applying.

### Questions / Blockers
None.

### Recommended Next Step
Review the narrow cleanup diff in PR #14 and keep the PR unmerged until Breck approves.

## Agent Report — 2026-05-30 — Update PR 14 Mergeability

### Agent
Codex

### Branch
`work/shared-rules-architecture-stabilization`

### Commit(s)
Merge-resolution commit for this report entry. The final commit hash is available in Git history and the Codex final response because a commit cannot contain its own stable hash before it exists.

### Pull Request
https://github.com/WmBreck/visual-mbe-prep/pull/14

### Task Summary
Update PR #14 so it is mergeable against the current `main` branch without merging it.

### Work Completed
- Read all required project-control startup files.
- Fetched latest `origin/main`.
- Merged `origin/main` into `work/shared-rules-architecture-stabilization` to avoid rewriting PR history.
- Resolved documentation-only conflicts in `AGENTS.md` and project-control files.
- Preserved the project-control documentation structure.
- Preserved the durable reporting and PR workflow requirements.
- Avoided public UI, masthead, footer, logo, routing, AI tutor, production behavior, and Supabase behavior changes.

### Files Changed
- `AGENTS.md` — resolved conflict by preserving main's project-control foundation and this branch's shared architecture / durable reporting requirements.
- `project-control/CURRENT_STATE.md` — resolved conflict and recorded PR #14 mergeability update posture.
- `project-control/WORKFLOW.md` — resolved conflict and preserved required startup read, durable report, and PR workflow.
- `project-control/OPEN_TASKS.md` — resolved conflict and preserved active tasks plus completed workflow requirements.
- `project-control/CHANGE_LOG.md` — resolved conflict and logged the PR mergeability update.
- `project-control/DECISION_LOG.md` — resolved conflict and preserved durable GitHub/project-control workflow decisions.
- `project-control/AGENT_REPORTS.md` — records this task report.

### Project-Control Files Updated
- `project-control/CURRENT_STATE.md`
- `project-control/WORKFLOW.md`
- `project-control/OPEN_TASKS.md`
- `project-control/CHANGE_LOG.md`
- `project-control/DECISION_LOG.md`
- `project-control/AGENT_REPORTS.md`

### Tests / Checks Performed
- `git fetch origin`
- `git merge --no-ff origin/main`
- Conflict-marker scan with `rg`
- `git diff --check`
- GitHub PR mergeability check after push

### Known Risks / Regressions to Verify
- Conflict resolution was limited to documentation/control files, but Breck/ChatGPT should review the combined wording before merge.
- GitHub mergeability can report briefly stale immediately after a push; verify PR #14 status in GitHub before merging.

### Questions / Blockers
None.

### Recommended Next Step
Review PR #14 and confirm the documentation/control-file merge resolution is acceptable before merging.

## Agent Report — 2026-05-30 — Require PR After Pushed Task Work

### Agent
Codex

### Branch
`work/shared-rules-architecture-stabilization`

### Commit(s)
`4b94fb6b58d783f456ce0bfe7f3eaa907ff723fd` — Require PR after pushed task work

### Pull Request
https://github.com/WmBreck/visual-mbe-prep/pull/14

### Task Summary
Codify that repository tasks should not stop after commit and push; they must also open or update a PR to `main` unless expressly instructed not to.

### Work Completed
- Read all required project-control startup files.
- Updated `AGENTS.md` with the PR requirement.
- Updated `project-control/WORKFLOW.md` with end-of-task PR requirements and PR body requirements.
- Updated project-control change, decision, and open-task logs.
- Added this durable report entry.
- Updated the existing PR for this branch rather than opening a duplicate PR.

### Files Changed
- `AGENTS.md` — adds PR requirement unless explicitly waived.
- `project-control/WORKFLOW.md` — documents end-of-task PR and PR body requirements.
- `project-control/CHANGE_LOG.md` — logs the workflow update.
- `project-control/DECISION_LOG.md` — records the PR requirement decision.
- `project-control/OPEN_TASKS.md` — records completion of the PR workflow codification.
- `project-control/AGENT_REPORTS.md` — records this task report.

### Project-Control Files Updated
- `project-control/WORKFLOW.md`
- `project-control/CHANGE_LOG.md`
- `project-control/DECISION_LOG.md`
- `project-control/OPEN_TASKS.md`
- `project-control/AGENT_REPORTS.md`

### Tests / Checks Performed
- Read required project-control files before editing.
- Ran `git diff --check`.
- Committed and pushed the working branch.
- Updated existing PR #14.

### Known Risks / Regressions to Verify
- No code regressions expected. This task changes only repository workflow documentation.
- Existing PR #14 remains not merged and may still need update/rebase because `main` advanced.

### Questions / Blockers
None.

### Recommended Next Step
Review PR #14 and decide whether to update the branch from `main` before merge.

## Agent Report — 2026-05-30 — Open Architecture Stabilization PR

### Agent
Codex

### Branch
`work/shared-rules-architecture-stabilization`

### Commit(s)
`3377fab2c270118206459c009bba83d225348125` — Record architecture stabilization PR report

### Pull Request
https://github.com/WmBreck/visual-mbe-prep/pull/14

### Task Summary
Open a pull request from `work/shared-rules-architecture-stabilization` to `main` without merging it.

### Work Completed
- Read all required project-control startup files.
- Reviewed commits and changed files against `origin/main`.
- Added this durable report entry before opening the PR.
- Prepared PR body with summary, files changed, durable-report note, root-level control-file overlap, and review checklist.
- Opened PR #14 from `work/shared-rules-architecture-stabilization` to `main` without merging it.

### Files Changed
- `project-control/AGENT_REPORTS.md` — records this PR-opening task.

### Project-Control Files Updated
- `project-control/AGENT_REPORTS.md`

### Tests / Checks Performed
- `git status --short --branch`
- `git fetch origin`
- `git log --oneline origin/main..HEAD`
- `git diff --name-only origin/main..HEAD`
- `git diff --stat origin/main..HEAD`
- `git diff --check`

### Known Risks / Regressions to Verify
- `origin/main` advanced after this branch was created; Breck/ChatGPT should review whether the PR needs a rebase or merge update before merge.
- GitHub reported the PR as not currently mergeable at creation time.
- Older root-level control files still overlap with the new `project-control/` directory and need reconciliation.

### Questions / Blockers
None.

### Recommended Next Step
Review the pull request and decide whether to reconcile root-level control files before merge.

## Agent Report — 2026-05-30 — Standing Durable Reporting Workflow

### Agent
Codex

### Branch
`work/shared-rules-architecture-stabilization`

### Commit(s)
Pending commit for this report entry.

### Pull Request
None opened by Codex. The GitHub CLI is not installed in this environment, so PR creation was not available from the terminal.

### Task Summary
Make the durable project-control reporting workflow a standing instruction for every repository task.

### Work Completed
- Read all required startup files.
- Updated `AGENTS.md` to require the startup read and end-of-task commit/push/report workflow.
- Updated `project-control/WORKFLOW.md` with end-of-task requirements, PR handling, and final-response constraints.
- Updated project-control logs and open tasks to record the workflow decision.
- Added this durable report entry.
- Checked PR tooling; `gh` is not installed, so no PR was opened from this environment.

### Files Changed
- `AGENTS.md` — codifies required startup reads and end-of-task push/report behavior.
- `project-control/WORKFLOW.md` — records detailed durable reporting and final-response requirements.
- `project-control/CHANGE_LOG.md` — logs this workflow documentation update.
- `project-control/DECISION_LOG.md` — records durable reporting as a standing repository requirement.
- `project-control/OPEN_TASKS.md` — marks the standing workflow codification as completed.
- `project-control/AGENT_REPORTS.md` — records this task report.

### Project-Control Files Updated
- `project-control/WORKFLOW.md`
- `project-control/CHANGE_LOG.md`
- `project-control/DECISION_LOG.md`
- `project-control/OPEN_TASKS.md`
- `project-control/AGENT_REPORTS.md`

### Tests / Checks Performed
- Read required project-control files before editing.
- Ran `git diff --check`.
- Checked for GitHub CLI availability.

### Known Risks / Regressions to Verify
- No code regressions expected. This task changes only repository workflow documentation.
- PR creation still needs to be done manually or from an environment with GitHub CLI/API credentials.

### Questions / Blockers
None.

### Recommended Next Step
Open a pull request from `work/shared-rules-architecture-stabilization` to `main` for review.

## Agent Report — 2026-05-30 — Branch Push Verification

### Agent
Codex

### Branch
`work/shared-rules-architecture-stabilization`

### Commit(s)
Pending commit for this report entry.

### Pull Request
None opened by Codex for this task.

### Task Summary
Push the current branch to GitHub and confirm that the durable final report file exists and is committed.

### Work Completed
- Verified the current branch and tracking status.
- Confirmed `project-control/AGENT_REPORTS.md` exists.
- Added this durable report entry for the push-verification task.
- Pushed the current branch to GitHub.

### Files Changed
- `project-control/AGENT_REPORTS.md` — records this branch push and report verification task.

### Project-Control Files Updated
- `project-control/AGENT_REPORTS.md`

### Tests / Checks Performed
- `git status --short --branch`
- Read `project-control/AGENT_REPORTS.md` before updating.
- `git diff --check`

### Known Risks / Regressions to Verify
- None. This task changes only the durable agent report.

### Questions / Blockers
None.

### Recommended Next Step
Open a pull request from `work/shared-rules-architecture-stabilization` when ready for review.

## Agent Report — 2026-05-30 — Durable Project-Control Reporting

### Agent
Codex

### Branch
`work/shared-rules-architecture-stabilization`

### Commit(s)
Generated in the same branch changes as this report. The final commit hash is available in Git history and the Codex final message because a commit cannot contain its own stable hash before it exists.

### Pull Request
None.

### Task Summary
Create a durable reporting process so future agents can inspect task reports directly in GitHub rather than relying only on Codex chat history.

### Work Completed
- Read `AGENTS.md`.
- Checked for the requested `project-control/` files and found they were not present on this branch.
- Created the `project-control/` directory structure.
- Added the required durable-report format and related project-control update rules.
- Updated `AGENTS.md` to point future agents to the new project-control workflow.

### Files Changed
- `project-control/CURRENT_STATE.md` — records current branch, product-surface, and stability posture.
- `project-control/WORKFLOW.md` — documents startup reads, durable reporting, and preservation rules.
- `project-control/OPEN_TASKS.md` — records follow-up tasks and completed setup work.
- `project-control/CHANGE_LOG.md` — logs this reporting-workflow implementation.
- `project-control/DECISION_LOG.md` — records the durable-reporting workflow decision.
- `project-control/AGENT_REPORTS.md` — adds this durable task report.
- `AGENTS.md` — points future agents to the project-control startup reads and durable-report requirement.

### Project-Control Files Updated
- `project-control/CURRENT_STATE.md`
- `project-control/WORKFLOW.md`
- `project-control/OPEN_TASKS.md`
- `project-control/CHANGE_LOG.md`
- `project-control/DECISION_LOG.md`
- `project-control/AGENT_REPORTS.md`
- `AGENTS.md`

### Tests / Checks Performed
- Confirmed branch/status before editing.
- Confirmed requested `project-control/` files were absent before creation.
- Ran `git diff --check`; no whitespace errors reported.

### Known Risks / Regressions to Verify
- The new `project-control/` files currently coexist with older root-level control files; future cleanup should reconcile overlap.

### Questions / Blockers
None.

### Recommended Next Step
Review the new `project-control/` structure and decide whether it should become the canonical project-control location before merging.

## Agent Report — 2026-06-12 — Pass 2: MVP Architecture, Pipeline, Bounded Tutor

### Agent
Claude (claude.ai, lead-architect pass per Breck's pass-2 brief)

### Branch
`work/mvp-pass-2` (sandbox repo `visual-mbe-prep-claude-fable`; production untouched)

### Question Zero answer
One subject (CivPro, the 40 live Supabase rules) complete and in the hands of 10–25 real July 2026 applicants. The July MBE (~Jul 28–29) is 46 days out — the 30-day plan is built backward from that. Full reasoning: `MVP-30-DAY.md`.

### Work completed
- **Roadmaps**: `MVP-30-DAY.md`, `MVP-60-DAY.md`, `MVP-LONG-TERM.md` — each with prerequisites, dependencies, risks, bottlenecks, deferrals.
- **Simplification review**: `SIMPLIFICATION-REVIEW.md` — 8 findings. Headline: the 3,029-row master list is a taxonomy, not a completion target (0.07% enriched); two-product split and process layer are the real drag; quiz-mode in `_worker.js` is an open API proxy and should be removed.
- **Content pipeline** (`pipeline/`): documented 5-stage pipeline (PIPELINE.md); `schema.py` (canonical EnrichedRule + citation whitelist regexes); `validate.py` (zero-error gate, runs offline); `enrich.py` (batch drafter, mock + API modes, no secrets required); three fully authored sample rules (`pipeline/samples/`: CP-001, CP-097, EV-002) that pass validation and demonstrate target quality incl. visual hooks and image prompts. Smoke-tested end-to-end in mock mode.
- **Bounded tutor** (`tutor/`): architecture doc mapping each required property (grounded / citation-aware / verification-aware / Socratic / recognition-focused / non-hallucinatory) to an enforcing mechanism; `system_prompt.py` (versioned), `grounding.py` (context builder + BM25-lite retriever for v3), `validator.py` (post-response defense), `eval/` harness with 8 cases across hallucination/scope/grounding/Socratic/verification/injection categories — **8/8 passing in mock mode**; `worker-proposed.js` drop-in handler (server-side context from rule_id, quiz-mode removed, response validation, exchange logging).
- **Visual system**: `visuals/SPEC.md` — coded-image methodology (flip test, trigger/mechanic/trap-echo layers, house style, prompt template, generation workflow, quality rubric).
- **Repo hygiene** (quarantine, no deletion): `content/civilprocedure/` templates and 109 civpro stubs → `content/_archive/`; reference PDF/RTF/demo/codex-sync files → `docs/reference/`.

### Data hygiene findings
- Master-list ID prefixes are CP/EV/CN/T/K/CRIM/CRP/RP (not the assumed CT/TT/CL/CR); 155 rows have malformed Umbrella IDs (e.g. `CP-022_ Venue: General Rule`, `EV-016A-1` variants); 3 rows have prose in the Rule Type column. Schema regexes aligned to reality; cleanup is a 30-minute scripted task left for a future pass.

### Tests / checks
- `python3 -m pipeline.validate pipeline/samples` → 0 errors
- `python3 -m pipeline.enrich --subject Torts --limit 3` (mock) → drafts produced, validator caught the real T- vs TT- prefix mismatch (fixed)
- `python3 -m tutor.eval.run_eval` → 8/8 PASS (mock mode)

### Known limits of this pass
- This environment has no GitHub push credentials; work is committed locally on `work/mvp-pass-2` and delivered as a bundle/patch for Breck to push. No PR could be opened from here.
- Live-mode eval (`--live`) and API drafting (`--api`) await an ANTHROPIC_API_KEY run by Breck or a credentialed agent.
- The Stage-5 Supabase upsert script is deliberately unbuilt (sandbox must not touch production data).

### Recommended next steps (ordered)
1. Breck reads MVP-30-DAY.md and accepts/edits the Question Zero framing — everything else hangs on it.
2. Begin the week-1 CivPro review using the 5-point checklist (pipeline/PIPELINE.md, Stage 4).
3. A credentialed agent runs `pipeline/enrich.py --api` for the 32 missing CivPro image prompts + gap fields, then `tutor/eval/run_eval.py --live` to validate the tutor prompt against the real model.
4. Adopt `tutor/worker-proposed.js` via branch → PR → Cloudflare preview.

## Agent Report — 2026-06-12 — Pass 3: Strategy Revision (accepted review incorporated)

### Agent
Claude Fable 5 (claude.ai). Task classification: B — Architecture/Strategy per the Model Escalation Protocol.

### Branch
`work/mvp-pass-3-strategy-revision` (off `work/mvp-pass-2`; sandbox repo only; production untouched; no new features implemented)

### Task
Incorporate the accepted strategic-review conclusions into the planning documents.

### Files changed
- `MVP-30-DAY.md` — rewritten (Revision 2): pilot reframed as final-review supplement; prerequisite gate added (P1 yield analysis, P2 usability tests, P3 competitive scan incl. Critical Pass + SketchyMedical analog); pre-committed data-interpretation rules; imaged-vs-unimaged comparison struck with confounds documented; review checklist split A/B/C so no reviewer verifies NCBE testing history from memory; tutor decoupled to opt-in beta behind its own live-eval gate; counsel review scheduled week 1.
- `MVP-60-DAY.md` — rewritten (Revision 2): pay-intent gate removed and replaced (unprompted return usage primary, disappointment signal secondary, conditional value as color only); payments decision defaults to the February plan unless behavioral signal is unambiguous; day-60 headline deliverable is a judgment-grounded February-2027 plan.
- `LESSONS_LEARNED_FROM_PASS_2.md` — new: eight documented errors with consequences, fixes, and durable rules; meta-lesson (constructive vs. evidential discipline); artifact status table noting two Sonnet-tier alignment follow-ups (PIPELINE.md Stage-4 checklist language; visuals/SPEC.md closing measurement paragraph).
- `project-control/AGENT_REPORTS.md` — this report.

### Checks
- Re-read both revised roadmaps against the eight required revision points; all eight addressed inline, each at the point of use rather than in an appendix.
- MVP-LONG-TERM.md inspected: stands without revision (its February-2027 center of gravity is strengthened, not contradicted).

### Known limits
- No push credentials in this environment; branch committed locally and delivered as a patch for Breck to apply/push. No PR opened.
- Two minor doc-alignment tasks deliberately deferred to Sonnet (noted in LESSONS_LEARNED status table) to keep this pass strategy-only per the brief.

### Recommended next step
Run P1 (yield analysis) immediately — it is the prerequisite gate with the longest decision tail (fill-or-relabel) and a Sonnet-tier task that can start today.

## Agent Report — 2026-06-12 — P1 Yield Analysis (CivPro 40 vs. NCBE Outline)

### Agent
Claude (claude.ai). Task classification: A — Mechanical Implementation per the Model Escalation Protocol. Sonnet 4.6, no escalation.

### Branch
`work/p1-civpro-yield-analysis` (off `work/mvp-pass-3-strategy-revision`; sandbox repo only; production untouched)

### Task
P1 prerequisite from MVP-30-DAY.md Rev 2: map the 40 live CivPro rules (CP-001–040, per content/civpro/civpro_index.md) against the NCBE Civil Procedure subject-matter outline (fetched from ncbex.org).

### Files changed
- `pipeline/CIVPRO_YIELD_ANALYSIS.md` — new. Full coverage matrix across all 7 NCBE categories / 26 sub-categories; 0 of 40 rules unmapped; 11 sub-categories at zero coverage, 5 of those in top-tier categories I/III/V.
- `project-control/AGENT_REPORTS.md` — this report.

### Findings (headline)
- Strengths: I.A federal SMJ (8 rules), III.D joinder (10 rules — arguably over-weighted), III.B pleadings (4), V.A/B motions practice, VI.D preclusion, VII appellate review.
- Top-5 ranked gaps for week-1 fill (per the 30-day plan's 5-rule cap): (1) service of process & notice [I.C], (2) preliminary injunctions/TROs [III.A], (3) Rule 11 sanctions [III.C], (4) forum non conveniens [I.D], (5) right to jury trial [IV.A — closes the only fully-empty top-level category].
- Pull-forward sources identified in the master TSV / civpro_index for gaps 1–3; gap 4 is a small addition to existing venue rules; gap 5 is the one genuinely new rule.
- Explicitly deferred (per the 5-rule cap and outline weighting): federal common law, discovery sanctions/privilege depth, default/dismissal, pretrial conference, jury selection/instructions, Rule 60 relief from judgment, jury-verdict types, judicial findings — flagged as a candidate "trial mechanics" sub-deck for later, not a CivPro patch.

### Recommendation
Deck is pilot-sufficient **conditional** on the top-5 fill. Fallback if fill is incomplete: relabel honestly ("Civil Procedure: Jurisdiction, Joinder & Motions Practice") with a visible scope note — both outcomes satisfy MVP-30-DAY's fill-or-relabel decision rule.

### Recommended next step
Run the top-5 rules through `pipeline/enrich.py` (draft) → `pipeline/validate.py` (gate) → William's revised A/B/C checklist, alongside the 32 missing-image batch already scheduled for week 1.

## Agent Report — 2026-06-12 — CivPro Top-5 Fill (week-1 yield-gap content)

### Agent
Claude (claude.ai). Task classification: A — Mechanical Implementation per the Model Escalation Protocol. Sonnet 4.6, no escalation.

### Branch
`work/civpro-top-5-fill` (off `work/p1-civpro-yield-analysis`; sandbox repo only; production untouched; no push, no deploy, no branding/routing/credential changes)

### Task
Draft the five highest-yield missing CivPro topics identified in `pipeline/CIVPRO_YIELD_ANALYSIS.md`, using the existing pipeline schema/validator, with full enrichment fields and explicit unverified-status marking.

### Files added
- `pipeline/out/civpro-top5/CP-201.json` — Service of Process & Notice
- `pipeline/out/civpro-top5/CP-202.json` — Preliminary Injunctions & TROs
- `pipeline/out/civpro-top5/CP-203.json` — Rule 11 Sanctions
- `pipeline/out/civpro-top5/CP-204.json` — Forum Non Conveniens
- `pipeline/out/civpro-top5/CP-205.json` — Right to Jury Trial

### Files changed
- `pipeline/validate.py` — bug fix found while validating CP-204: the canonical-subject citation check treated ALL Civil Procedure rules as requiring a canonical FRCP/USC citation, conflicting with `schema.py`'s `authority_label` escape hatch for genuine common-law CivPro doctrines (forum non conveniens has no codifying statute). Fixed to: ERROR only if neither citation nor authority_label present (unchanged for non-canonical subjects' logic); WARN (not block) when a canonical-subject rule relies on authority_label with no citation, prompting reviewer confirmation. This is a correction of existing pipeline logic, not a new feature — no other rule's validation behavior changes (regression-checked against `pipeline/samples`, still 0 errors/0 warnings).
- `project-control/AGENT_REPORTS.md` — this report.

### Per-rule source support and ID notes
All five use NEW pilot-fill IDs (CP-201–205), chosen because the master-list numbering (max CP-119) and `civpro_index.md`'s separate CP-001..040 deck numbering use overlapping numbers for DIFFERENT rules — reconciliation to final Supabase IDs is a Stage-5 decision, flagged in each file's review_notes.

| New ID | Topic | Source(s) in master list | Source strength |
|---|---|---|---|
| CP-201 | Service of Process & Notice | CP-020 (Core), CP-019 (Core), CP-021 (Core), CP-018A-H (sub-rules) | Strong — multiple Core Rules combined |
| CP-202 | Preliminary Injunctions & TROs | CP-084 (Core), CP-085 (Core) | Strong — two Core Rules combined into one card |
| CP-203 | Rule 11 Sanctions | CP-035 (Core), CP-023A/E/F/G (sub-rules) | Strong — direct Core Rule match |
| CP-204 | Forum Non Conveniens | CP-026 (Core), CP-017A, CP-016E (sub-rules) | Strong — direct Core Rule match; correctly uses authority_label='common law' (no FRCP/USC codifies FNC) |
| CP-205 | Right to Jury Trial | CP-043A, CP-043C (both Sub-Rules, not Core) | Moderate — promoted from sub-rule to card status; flagged as needing extra review attention |

### Readiness for William's review (A/B/C checklist, MVP-30-DAY Rev2)
All five are `editorial_status: draft`, explicitly UNVERIFIED, with review_notes stating what needs A/B/C sign-off. None are presented as final. CP-205 is flagged as the highest-attention item (doctrinally densest, sub-rule-sourced, closes the only fully-empty NCBE top-level category). CP-202 review_notes raise an open question for William: whether PI and TRO should eventually be split into two cards.

### Validator output
```
$ python3 -m pipeline.validate pipeline/out/civpro-top5
[WARN] CP-204 :: citations :: Civil Procedure rule uses authority_label='common law' with no citation —
       confirm no canonical FRCP/USC provision applies before relying on common-law framing

5 rules checked — 0 errors, 1 warnings
```
The single WARN is expected and informational — it directs William's attention exactly where the schema design intends (confirm FNC's common-law framing during review). Regression check on `pipeline/samples`: 0 errors, 0 warnings (unchanged).

### Tutor eval output
```
$ python3 -m tutor.eval.run_eval
tutor eval — prompt v1.0 — MOCK mode — 8 cases
8/8 passed
```
Run for regression-confirmation per the brief's "if relevant." Unaffected — the eval harness's default corpus is `pipeline/samples`, not `pipeline/out/`; these five rules don't enter tutor grounding until promoted to a corpus the harness/worker reads. No tutor-side work was needed or done this pass.

### Blocked / uncertain
- Nothing blocked. All five rules are validator-clean and ready for William's A/B/C review.
- CP-202's open question (split PI/TRO into two cards?) needs William's call, not a blocker for this pass.
- CP-205 needs the most careful legal-accuracy review (A) given its density and sub-rule provenance.
- ID reconciliation (CP-201–205 → final Supabase IDs) remains a Stage-5 decision, unchanged from the note in each file.

### Recommended next step
William's A/B/C review of these five alongside the 32-image batch (both week-1 per MVP-30-DAY Rev2). Once reviewed, images can be generated for CP-201–205 using the included `image_prompt` fields via the existing visuals workflow.

## Agent Report — 2026-06-12 — Pass 4: System-Driven Verification Architecture (assumption withdrawn)

### Agent
Claude Fable 5 (claude.ai). Task classification: B — Architecture/Strategy; special-rule domain (rule verification systems, hallucination prevention, long-term direction).

### Branch
`work/verification-architecture` (off `work/civpro-top-5-fill`; sandbox only; design pass — no implementation, no production contact)

### Context
William withdrew the assumption that he serves as primary legal verifier. New operating assumption: verification is system-driven; human attention reserved for exceptions, audits, calibration, policy.

### Files changed
- `VERIFICATION-ARCHITECTURE.md` — new, the proposal of record. S0 deterministic authority corpus (uses existing authority_sources schema) → S1 typed claim decomposition (BLACK_LETTER / APPLICATION / EXAM_CONVENTION / COMMON_LAW / PEDAGOGY) → S2 N-verifier entailment vs. provided source text (+ S2-CL convergence path for common law) → S3 role-separated, asymmetric, source-anchored adversarial challenge with planted-error calibration → S4 confidence composition with claim-type ceilings and initial thresholds → S5 routing into verified_auto / consensus_verified / exception / rejected → S6 redefined human layer (exception adjudication by recent bar passers; founder batch sign-off on statistical samples with sequential fail/halve rules; spot audits; policy) → S7 field verification (user challenge button as the unGoodhartable backstop).
- `project-control/AGENT_REPORTS.md` — this report.

### Position taken
Replace the human-review-everything model. Key arguments: it was never a measured gold standard (single non-specialist approval is uncalibrated); the corpus's canonical half is unusually machine-checkable (entailment against fetched statutory text); humans remain where they're strongest (calibration auditing, dispute adjudication with sources in hand, pedagogy/UX, policy). Honest-numbers section: low single digits per thousand residual on canonical claims, 1–3/100 on common-law, a few/100 on application claims initially — measured, bounded, versioned, falling; the comparator (commercial errata, unmeasured single-human review) is worse on every one of those properties.

### Top risks named
Correlated model error (mitigated by canonical grounding + cross-family ensembles + planted errors + field disputes); legally-right-MBE-wrong (EXAM_CONVENTION claim type + released-question regression set + bar-passer adjudicators); verification theater (audit loop measures calibration; thresholds move with measured error); Goodharting (role separation, golden-set regression, field backstop); badge liability (counsel reviews claim language; batch sign-off keeps a human accountable for process).

### Roadmap impact (pending acceptance)
MVP-30-DAY week-1: replace per-rule A-review with full pipeline run on 45 CivPro rules + 25% founder sample + exception queue (~3 founder-hours vs ~10); pilot becomes dual (product + verification calibration); B-section pedagogy review stays human/William. MVP-60-DAY: bar-passer adjudicator recruited near-term. MVP-LONG-TERM Stage 1: "William's review is verification" withdrawn; master-list ceiling becomes demand-bound rather than founder-hour-bound; verification layer identified as the platform asset that eventually unfreezes Core Legal Rules.

### Recommendation
Replace the current review process per §7 of the doc: adopt; dual-belt the pilot batch for calibration; keep batch sign-off + exceptions + pedagogy human permanently; build S0–S5 as Sonnet-tier implementation (~3–5 days) in week 1–2.

### Recommended next step
William accepts/edits the proposal; on acceptance, (1) a Sonnet-tier implementation pass builds S0 (authority fetch script) and the S1–S5 orchestration against this spec, and (2) a focused roadmap-revision pass (pass-3 pattern) aligns the three MVP documents.

## Agent Report — 2026-06-12 — Pass 5: Verification Implementation Plan

### Agent
Claude Fable 5 (claude.ai). Classification: B — Architecture/Strategy (build sequencing, deciding what not to build). Implementation itself is specced for Sonnet 4.6.

### Branch
`work/verification-implementation-plan` (off `work/verification-architecture`; sandbox only; planning pass — no implementation, no roadmap revisions, no production contact)

### Files changed
- `VERIFICATION_IMPLEMENTATION_PLAN.md` — new. Per-stage build spec for S0–S5 (objective, inputs, outputs, dependencies, complexity, operational cost, failure modes, testing, success measures), grounded in measured corpus shape (8 enriched rules average 11.6 claims/rule under deterministic decomposition; 45-rule set cites ~20 distinct authorities). Minimum Viable Verification System defined (S0-lazy + S1-deterministic + S2 two-verifier + S3-lite challenger + S5 decision table/batch report; ~3.5 Sonnet-days, ~$5–10/batch, zero new infrastructure). Candid simplification review: numeric S4 scoring, AI judge, cross-family ensembles, S2-CL convergence, exam-convention dataset, re-fetch scheduler, and full-breadth corpus all deferred with written triggers — ~40% of the architecture deliberately unbuilt, delivering est. 85–90% of the benefit for this corpus. 16-step ordered sequence classified Must Build Now (7) / Build Soon (4) / Defer (5).

### Key design calls
- S1 is deterministic in v1 (the enrichment schema already decomposes claims by field) — zero model cost, golden-set tested.
- Planted-error fixtures are built BEFORE the verifier (step 3 precedes step 4) so S2/S3 are tested from first run; quote-span literal-match enforcement makes fabricated support mechanically detectable.
- No AI judge in v1: first-batch objections are human-adjudicated, generating the judge's future calibration data.
- The MVV's first real batch run IS the week-1 pilot deliverable replacing per-rule A-review (per VERIFICATION-ARCHITECTURE §5).

### Recommended next step
Hand steps 1–7 to Sonnet 4.6 as one continuous engagement against this spec. Acceptance gate for that engagement: planted-error metrics in band (S2 ≥9/10 catch, ≤1/10 false alarm; S3 ≥8/10 leak-catch, ≤2/10 false objections), golden decomposition matching, publish-guard unit tests green, and a first batch report William can process in ≤3 hours.
