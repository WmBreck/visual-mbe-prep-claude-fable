# Content Pipeline — Rule Completion Strategy

_The first pass correctly identified that the blocker is legal content enrichment, not software. This pipeline turns enrichment from authoring (slow, human) into approving (fast, human) — without ever letting unreviewed AI text reach a student._

## Throughput model — why this design

| Approach | Realistic pace | 40-rule subject takes |
|---|---|---|
| William authors each rule | ~3–5 rules/day of quality work | 2+ weeks |
| AI drafts → William reviews against a 5-point checklist | ~20–30 rules/day reviewable | **1.5–2 days** |

The pipeline's entire purpose is that second row. Every stage below exists either to raise draft quality (so review is fast) or to catch the failure that matters most: **a wrong legal statement surviving to a student.**

## Stages

```
master TSV row ──► [1 DRAFT] ──► [2 VALIDATE] ──► [3 CROSS-CHECK] ──► [4 HUMAN REVIEW] ──► [5 STAGE/PUBLISH]
                    AI, JSON       automated         AI vs source        William, 5-pt        Supabase upsert
                                   zero-error gate    text (canonical     checklist            editorial_status
                                                      subjects)                                transitions
```

### Stage 0 — Triage (which rules, in what order)
Unit of work = the curated Supabase set, not the 3,029-row master list. Order within a subject: Core Rules first, sub-rules only on demand. Subject order: CivPro (live) → Evidence (canonical citations, partial enrichment exists) → Torts/Contracts (volume) → the rest.

### Stage 1 — AI Draft (`pipeline/enrich.py`)
- Batch drafting via the Messages API; strict JSON-only output; **citation whitelist embedded in the system prompt** with the instruction that an empty citations list is always better than a guess.
- Mock mode (`--api` omitted) exercises the full pipeline with no secrets — used for testing and for onboarding reviewers to the format.
- The drafter is told to *restate*, not invent: if the provided rule text looks legally wrong it must flag in `review_notes`, not silently "fix."

### Stage 2 — Automated Validation (`pipeline/validate.py`)
Zero-error gate before any human sees a draft. Checks: schema completeness, citation-format whitelist (regexes in `pipeline/schema.py`), banned phrases, memory-hook length, visual-hook presence, canonical-subject-must-have-citation rule, image prompts that ask for rendered text (generators garble text). Errors block; warnings ride along to the reviewer.

### Stage 3 — AI Cross-Check (canonical subjects: CivPro / Evidence / CrimPro)
A *second, independent* model call per rule: given the draft's `rule_text` + `citations` and the actual source text (FRCP/FRE from `authority_sources`, populated by a one-time scripted fetch of ~90 Cornell LII pages), answer one question: *"Does this statement accurately reflect this authority? YES / NO + one-line reason."* NO → draft returns to Stage 1 with the reason attached. This is deliberately narrow — a binary fidelity check, not open-ended review — because narrow checks are where models are reliable.
Common-law subjects skip Stage 3 (no canonical text) and instead require the `authority_label` field, which the reviewer confirms.

### Stage 4 — Human Review (the 5-point checklist)
William reviews each draft against exactly five questions (~3–5 min/rule):
1. Is the black-letter statement **accurate**?
2. Is the trap **real** (the NCBE actually tests it)?
3. Is the hook **memorable** without being misleading?
4. Is the citation/authority label **right**?
5. Is the visual hook **drawable and on-message**?

Outcomes: approve (→ `reviewed`), edit-and-approve, reject with one-line reason (reasons feed back into the drafting prompt — the prompt improves every batch).
Sampling discipline: 100% review for the first two batches of every subject; if rejection rate < 10%, drop to 100% of rule_text/citations + 30% sample of pedagogy fields; any sampled failure snaps back to 100%.

### Stage 5 — Staging → Publish
A small upsert script (to be written when first needed — deliberately not built in the sandbox, which must not touch production data) moves `reviewed` rules to Supabase and sets `verification_status='verified', verification_notes='human_review + cross-check'` for canonical subjects. `published` is flipped per-subject when images are live.

## Image sub-pipeline
Reviewed `image_prompt` → Ideogram batch → human glance (binary keep/regen, seconds per image) → `content/Rule Images/{ID}.png` → site picks it up via the existing URL convention. Two regen passes max, then the emoji fallback stays until the next batch. Full spec: `visuals/SPEC.md`.

## Question-bank sub-pipeline (same machinery, different template)
3 questions/rule drafted with a parallel system prompt (fact pattern + 4 options + answer + per-option explanation, each explanation must cite the rule_id it relies on), same validate stage (structure + the correct answer's explanation must reference the tested rule), same review checklist (Is the credited answer right? Are distractors plausible-but-wrong for the stated reasons?). Pre-generated and reviewed — **live question generation is removed** (see SIMPLIFICATION-REVIEW.md §7).

## Cost & pace estimate (CivPro, 40 rules)
- Drafting: 40 rules × ~2K tokens out ≈ trivial API cost (<$2 with Sonnet)
- Cross-check: 40 narrow calls ≈ <$1
- Images: 40 × Ideogram ≈ $10–20
- William: ~3.5 hrs review + ~30 min image glance
- Wall-clock: 2 days end-to-end once authority_sources for FRCP exists

## Failure modes this design refuses to accept
- AI text reaching a student without human sign-off — impossible by construction (Stage 4 is a hard gate).
- Invented citations — whitelist regex + cross-check + reviewer point 4.
- Silent drift — rejected drafts carry reasons; the prompt is versioned in git; a regression set of approved rules gets re-validated whenever the prompt changes.
