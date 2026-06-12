# MVP — 30 Day Plan (Revision 2)

_Pass 3 — 2026-06-12. Supersedes the pass-2 version after strategic review. What changed and why: LESSONS_LEARNED_FROM_PASS_2.md. Status: proposal for William's review._

## Question Zero — answered (revised)

> "If this project had to begin helping students in the next 30 days, what is the smallest version that would actually work?"

**Answer: One subject — Civil Procedure — packaged as a final-review supplement, in the hands of 10–25 real July 2026 bar applicants.**

The revision in that sentence matters. The July MBE is ~July 28–29. Applicants in their final weeks will not adopt a new *study system* — they are locked into Barbri/Themis/UWorld, financially and psychologically. What they will adopt is a **cram aid**: fast visual passes over rules they keep missing. Same product, different promise. Everything in this plan — recruiting copy, onboarding, success metrics, and how we read the data afterward — follows from the supplement framing, not the system framing.

What the 30-day MVP is **not** (unchanged from pass 2): not the 3,029-rule master list, not Core Legal Rules, not auth/payments/React/mobile, and not a perfect tutor.

What changed from pass 2 (summary; details inline):
1. Pilot reframed as final-review supplement; data-interpretation rules pre-committed.
2. Pay-intent gate replaced; return-usage is the primary signal.
3. Imaged-vs-unimaged causal comparison struck (confounded).
4. New prerequisite: yield-map the 40 rules against the NCBE outline before recruiting.
5. Review checklist split so William never has to verify NCBE testing history from memory.
6. **Tutor decoupled from the critical path** — opt-in beta, ships when its live evals pass, never blocks launch.
7. New prerequisite: 3 usability tests before any applicant sees the product.
8. New task: lightweight competitive scan to test the differentiation claim.

## The 30-day deliverable, concretely

A July applicant can, on visualmbeprep.com:

1. **Browse all 40 CivPro rules** with coded images (8 exist; 32 to generate).
2. **Run the recognition loop**: image → recall → flip → self-grade ("Know It" / "Study More").
3. **Quiz themselves**: 3–5 pre-generated, human-reviewed questions per rule. (Live generation remains removed — SIMPLIFICATION-REVIEW.md §7.)
4. *(Beta, opt-in, non-blocking)* **Ask the bounded tutor**, if and only if its live eval gate has passed.
5. William has reviewed all 40 rules → `editorial_status = 'reviewed'`.

**Ship line vs. beta line.** Items 1–3 + 5 are the launch. Item 4 ships dark behind an "AI tutor (beta)" toggle, to a subset, on its own gate. If the tutor isn't ready on day 30, the pilot proceeds without it and loses nothing it was designed to test — the strategic hypothesis is visual recognition, not tutoring.

## Prerequisite gate (must clear before recruiting — new in this revision)

**P1. Yield analysis (day 1–3, Sonnet-tier task).** Map the 40 live CivPro rules against the NCBE Civil Procedure subject-matter outline. Deliver: coverage strengths; coverage gaps; the highest-yield missing rules; and an explicit statement of pilot risk created by each gap. Decision rule: if the top gaps are few, fill the top 3–5 through the pipeline inside week 1; otherwise relabel the deck honestly ("40 high-yield CivPro rules") and list known exclusions on the subject page. The failure this prevents: a pilot student hits three practice questions in a row the deck doesn't cover and writes the product off in one session. *The 40 rules are a historical artifact of what got built, not a curated selection — this task is where they earn the "high-yield" label or lose it.*

**P2. Usability tests (week 1–2, before recruiting).** Three short sessions — they need not be bar applicants; anyone unfamiliar with the product can expose navigation and card-flow friction. Watch them: find a subject, flip cards, self-grade, take a quiz. Fix only what blocks task completion. Purpose: never let an applicant's first session be the first usability test the product has ever had.

**P3. Competitive scan (week 1, ~half a day, Sonnet-tier).** Not marketing research — a truth test of our differentiation claim before it appears in any copy. Examine: **Critical Pass** (the incumbent MBE flashcard deck — closest slot competitor), visual-learning and mnemonic bar products, memory-based exam-prep products generally, and **SketchyMedical** as the adjacent-market analog that proved coded-visual-mnemonic learning at scale for med boards. Output: one page — where our mechanics-encoding approach is genuinely different, where it isn't, and what Sketchy's model suggests about ours. If the scan shows the differentiation claim is weaker than assumed, that changes positioning, not the pilot.

## Week-by-week (revised)

### Week 1 (Jun 12–19) — Prerequisites + content lockdown
- **P1 yield analysis** (days 1–3) → fill-or-relabel decision.
- William begins rule review using the **revised checklist** (below). Still the critical path for content.
- Pipeline drafts the 32 missing image prompts + any P1 gap rules; validator gates; William reviews.
- Generate the 32+ images via Ideogram (~$10–25). Quarantines from pass 2 stand.
- **Counsel review of clickwrap/ToS starts now** (scheduled, not "in parallel" unscheduled).

### Week 2 (Jun 19–26) — Question bank + usability + (tutor track separates here)
- Draft 3 questions × 40 rules via pipeline; validate; William reviews 100% of the first batch.
- **P2 usability tests**; fix blockers only.
- **Tutor track (non-blocking, runs beside the launch track from here on):** adapt `worker-proposed.js` on its own branch; run `tutor/eval/run_eval.py --live`; iterate until green. The tutor joins the pilot whenever this gate passes — week 2, week 4, or after launch.

### Week 3 (Jun 26–Jul 3) — Recruit + instrument
- **P3 competitive scan** concludes; positioning copy finalized.
- Recruit 10–25 July applicants. Copy leads with the supplement framing: *"A free 15-minute visual review of the 40 highest-yield CivPro rules — built for your final weeks."* Channels: r/barexam, law school listservs, William's network. Ask: use it during final review + one 10-minute call.
- Telemetry: Supabase `events` table (view, flip, self-grade, quiz answer, return visit; tutor exchange if live). ~50 lines of JS. **Return visits are the headline metric** — instrument them carefully.
- Clickwrap live (counsel-reviewed or, at minimum, counsel-seen with sign-off on pilot use).

### Week 4 (Jul 3–12) — Ship, watch, fix
- Ship to recruits. Watch events daily; fix breakage same-day.
- Mid-point pulse (one question): "Did you come back to it on your own? Why / why not?"

## How we will read the data (pre-committed — new section)

The July window measures **a cram aid used by saturated, stressed users for ≤2 weeks**. It cannot measure adoption of a study system, long-horizon retention, or full-product willingness to pay. Pre-commitments:

- **Primary signal: unprompted return usage.** A stressed applicant's final-week minutes are the scarcest attention on earth; returns without nudges are the one small-N signal we trust.
- **Secondary signals:** session depth (cards per visit), quiz completion, and the qualitative calls — especially "would you be disappointed if this disappeared before February?"
- **Weak engagement is uninformative, not negative**, if exit interviews attribute it to timing ("I was deep in my Barbri schedule"). It becomes negative only if users tried it and found it unhelpful. The exit question distinguishing the two is mandatory in every call.
- **Struck: the imaged-vs-unimaged comparison.** Pass 2 proposed comparing self-grade transitions for the 8 imaged rules vs. the 32 without images as a "natural experiment." It is confounded and is not evidence: the 8 imaged rules are the earliest, most fundamental jurisdiction rules — the ones applicants already know best — and image exposure is further confounded by rule order, study sequence, and rule difficulty. No causal claim about image efficacy will be made from this pilot. Image-efficacy testing, if we want it, needs deliberate design (e.g., randomized image availability per user) and belongs to the February cycle, where users have runway.
- **Pay-intent is collected but demoted** (see MVP-60-DAY.md): asked only as a conditional ("if all 7 subjects existed at this quality, would $X be worth it?") and read as directional color, never as a gate.

## William's review checklist (revised — separation of concerns)

Three sections; William signs only what a lawyer can verify cold. (~3–5 min/rule for A+B.)

**A. Legal accuracy (William verifies; blocking):**
1. Is the black-letter statement accurate and not misleading as written?
2. Is the citation / authority label correct?

**B. Pedagogical usefulness (William judges; blocking):**
3. Is the trap *legally sound and plausible* — a mistake a real student could make?
4. Is the hook memorable without being misleading?
5. Is the visual hook drawable and on-message?

**C. Exam-frequency assumptions (NOT William's burden — handled by process):**
6. "Does the NCBE actually test this trap?" is answered, where possible, by cross-referencing NCBE released questions and reputable outlines during the P1 yield analysis, and is otherwise recorded as `frequency: assumed` in the rule record. *No reviewer is asked to verify historical exam behavior from memory.* Pass 2's checklist quietly required exactly that; this revision removes it.

## Risks (revised)

| Risk | Likelihood | Mitigation |
|---|---|---|
| William's review time unavailable | **High — still #1** | Revised checklist keeps his load to A+B; pipeline pre-flags anomalies; gap rules from P1 capped at 5 |
| Recruiting fails in final-weeks stress | Medium-high | Supplement framing ("15-minute visual review") lowers the ask; even 5 engaged users generate the qualitative learning this pilot exists for |
| Pilot data over-read as thesis disproof | **The risk this revision exists to kill** | Pre-committed interpretation rules above; mandatory exit question separating timing from usefulness |
| Tutor not ready / tutor misfires | Low impact now | Decoupled: opt-in beta behind its own live-eval gate; launch never waits; a misfire reaches only beta opt-ins, with the validator + safe-fallback in front |
| Coverage gaps embarrass the deck | Medium | P1 yield analysis + fill-or-relabel decision before any recruit sees it |
| Base UX confuses users | Medium | P2 usability tests before recruiting |
| Differentiation claim is false | Low-medium | P3 scan tests it before it enters copy |
| Counsel review slips | Medium | Scheduled week 1 with a named owner (William); pilot remains free, tutor remains opt-in — both reduce exposure but neither substitutes for review |

## Bottlenecks
1. William's review (A+B sections) — unchanged, the schedule is shaped around it.
2. Image regen loops — 2 passes max, emoji fallback stands.
3. ~~Tutor prompt iteration~~ — no longer a launch bottleneck by construction.

## Explicitly deferred (unchanged)
Auth, payments, Teachable, score-report intake, React migration, mobile, embeddings, `rule_relationships`, remaining 6 subjects, Core Legal Rules, the master list as a completion target, audio/video scripts. **Added:** any causal image-efficacy study (February-cycle design).

## Success criterion for the 30 days (revised)
Not revenue, not polish, and **not a quantitative gate.** Evidence of the right kind: ≥10 applicants exposed; return-usage measured cleanly; every exiting user asked the timing-vs-usefulness question; ≥5 substantive exit calls completed. The deliverable of this pilot is **calibrated judgment for the February cycle** — July buys judgment; February buys data.
