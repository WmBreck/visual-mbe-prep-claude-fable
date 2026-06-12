# Lessons Learned from Pass 2

_Pass 3 — 2026-06-12. Pass 2 produced the MVP roadmaps, the simplification review, the content pipeline, the bounded-tutor scaffolding, and the visual spec. A strategic review then challenged its conclusions; William accepted the review. This document records what pass 2 got wrong, why, and the durable rules that prevent recurrence. It exists so future passes (human or AI) inherit the corrections, not just the corrected documents._

## What pass 2 got right (kept, unchanged)
- The unit-of-work reframe: curated rule set, not the 3,029-row master list.
- One subject before seven; ship-by-deadline discipline.
- The pipeline's author→approver inversion; human review as a hard gate.
- The bounded-tutor mechanisms (grounding, validator, eval harness) and the removal of live quiz generation.
- The simplification findings (archive quarantines, process-layer diet, frozen second product).

## What pass 2 got wrong

### 1. It treated "46 days to the exam" purely as an asset
**The error:** the 30-day plan framed July applicants as adopters of a new study tool. Applicants in their final weeks are saturated (financially and psychologically committed to Barbri/Themis/UWorld) and maximally stressed; they do not adopt systems. They do adopt cram aids.
**The consequence if uncaught:** weak engagement would have been read as disproof of the visual-learning thesis when it actually measured launch timing — *misleading negative evidence*, the most dangerous kind.
**The fix:** pilot reframed as a final-review supplement; recruiting copy, onboarding, and metrics rebuilt around that promise; a mandatory exit question separates "wrong timing" from "not useful."
**Durable rule:** before any pilot, write down what the window can and cannot measure, and pre-commit interpretation rules. July buys judgment; February buys data.

### 2. It set a quantitative gate a one-subject pilot could never pass fairly
**The error:** "≥60% pay-intent → build payments." Nobody pays for one-seventh of a product, asked for free, during the worst two weeks of their year. The gate would have failed nearly automatically and could have killed a viable product on a malformed question.
**The fix:** pay-intent demoted to conditional directional color; replaced by unprompted return usage (behavioral, primary) and the disappointment signal (attitudinal). The payments decision defaults to the February plan.
**Durable rule:** never gate a strategic decision on a metric structurally biased against the thing being tested. Check gate calibration by asking: could a *good* product fail this gate for reasons unrelated to its quality?

### 3. It proposed confounded data as a "natural experiment"
**The error:** comparing self-grade improvement on the 8 imaged rules vs. the 32 unimaged ones, as evidence of image efficacy. The 8 imaged rules are the earliest, most fundamental jurisdiction rules — the ones students already know best. Image exposure is confounded with rule order, rule difficulty, and study sequence. The comparison cannot support any causal claim.
**The fix:** struck from the evidence plan. Image-efficacy testing, if pursued, requires deliberate design (randomized image availability per user) and a population with study runway — February at the earliest.
**Durable rule:** "natural experiment" requires that the assignment mechanism be plausibly unrelated to the outcome. If treatment correlates with difficulty, order, or fundamentality, it's not an experiment — it's a story.

### 4. It called the deck "high-yield" without checking
**The error:** the 40 live CivPro rules are a historical artifact of what got built, not a curated selection. No one mapped them against the NCBE subject-matter outline or released-question frequency. A pilot user hitting consecutive practice questions outside the deck would discredit the product in one session.
**The fix:** P1 yield analysis is now a prerequisite gate before recruiting, with an explicit fill-or-relabel decision rule.
**Durable rule:** every coverage or quality claim that will appear in front of a user gets verified or relabeled before launch. Inherited artifacts don't get inherited labels.

### 5. Its review checklist quietly asked William to do something no one can do from memory
**The error:** checklist point 2 — "is the trap real (does the NCBE actually test it)?" — requires recall of historical exam behavior, not legal expertise. Left in place, it would have silently become a rubber stamp, degrading the credibility the human gate exists to provide.
**The fix:** checklist split into A (legal accuracy — William verifies cold), B (pedagogical usefulness — William judges), C (exam-frequency — handled by process: cross-reference released questions during P1, else record `frequency: assumed`).
**Durable rule:** a review gate must only ask reviewers questions they can actually answer. Anything else corrupts the gate while preserving its appearance.

### 6. It put the riskiest component on the critical path
**The error:** the tutor — the component with the worst failure mode (a hallucinated answer to a stressed applicant two weeks before the exam) and the most iteration uncertainty — was a week-2 launch deliverable, able to delay the ship date and exposed to all pilot users by default.
**The fix:** tutor decoupled to an opt-in beta behind its own live-eval gate. Launch never waits for it; a misfire reaches only opt-ins, behind the validator and safe fallback. The pilot's strategic hypothesis (visual recognition) is testable without it.
**Durable rule:** the critical path should contain only components whose failure modes are acceptable on launch day. Risky differentiators ship behind their own gates.

### 7. It planned to put the product in front of stressed users before any user had ever touched it
**The error:** no usability exposure of any kind before recruiting bar applicants — meaning the first usability test would have been conducted on the most stressed, least forgiving users available, with the pilot's credibility as the cost.
**The fix:** P2 — three short usability sessions (any unfamiliar user) before recruiting; fix only task-blocking friction.
**Durable rule:** the first user to see a product should never be the user whose opinion the pilot depends on.

### 8. It asserted differentiation it never verified
**The error:** "nobody ships a coherent visual-mnemonic deck for the MBE" — stated without a competitive scan. Critical Pass occupies the adjacent flashcard slot; visual-law content exists. The claim may hold at the mechanics-encoding level the visual spec defines, but it was an assumption wearing a conclusion's clothes. Pass 2 also missed the most useful adjacent fact: SketchyMedical validated coded-visual-mnemonic learning at scale for med boards — both supporting evidence for the thesis and a free strategic analog.
**The fix:** P3 — a half-day competitive scan (Critical Pass, visual/mnemonic bar products, memory-based exam prep, SketchyMedical) before differentiation language enters any copy.
**Durable rule:** differentiation claims are empirical claims. Verify before publishing — and always look for the adjacent-market analog that already ran the experiment.

## The meta-lesson
Every error above shares one shape: **pass 2 was strongest where the work was constructive (pipeline, tutor, specs) and weakest where the work was evidential (what the pilot would prove, what the metrics would mean, what the claims rested on).** Building and proving are different disciplines. The durable correction is structural, not attitudinal: pre-committed interpretation rules, calibration-checked gates, verified labels, and review questions reviewers can actually answer. Pass 3's revisions encode all of these into the roadmaps so they don't depend on anyone remembering this document.

## Status of pass-2 artifacts after this revision
| Artifact | Status |
|---|---|
| MVP-30-DAY.md | Superseded by Revision 2 (this pass) |
| MVP-60-DAY.md | Superseded by Revision 2 (this pass) |
| MVP-LONG-TERM.md | Stands; its February-2027 framing is strengthened by these revisions |
| SIMPLIFICATION-REVIEW.md | Stands in full |
| pipeline/ | Stands; checklist language in PIPELINE.md Stage 4 superseded by the revised checklist in MVP-30-DAY.md (PIPELINE.md to be aligned in a Sonnet-tier follow-up) |
| tutor/ | Stands; deployment posture changed to opt-in beta per MVP-30-DAY.md |
| visuals/SPEC.md | Stands; its "what to measure" closing paragraph is superseded by the struck comparison (item 3 above) — alignment in the same follow-up |
