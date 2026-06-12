# MVP — 60 Day Plan (Revision 2) (Days 31–60: ~Jul 12 – Aug 11, 2026)

_Revised in pass 3. Principal changes: the pay-intent gate is replaced; the decision framework now distinguishes signals the July window can produce from signals it cannot. Conditional on the 30-day pilot; the July exam ends ~Jul 29 — days 31–47 overlap the cohort's final sprint, days 48–60 are the post-exam window._

## Objective
Convert the CivPro pilot's evidence into (a) a repeatable subject-completion machine and (b) a well-grounded February-2027 plan — without letting small-N July numbers masquerade as product validation.

## Phase A (Days 31–47, during the cohort)
1. **Run the content pipeline on subject #2 (Evidence).** Unchanged rationale: 26 rules live, canonical FRE citations, partial enrichment exists. Target: fully reviewed + imaged by day 45. This remains the most important thing the 60-day window can prove — that the machine repeats.
2. **Tutor track continues on its own gate** (decoupled in the 30-day revision): if the beta shipped, review every logged exchange and convert failures into eval cases; if it didn't ship, the live-eval iteration continues with zero schedule pressure. The tutor's deadline is February, not July.
3. **Exit interviews are the centerpiece of Phase A** (days 44–50, immediately post-exam, incentivized — $25 gift card beats losing the data). Mandatory questions: the timing-vs-usefulness attribution question; "did you return unprompted, and to do what?"; "would you be disappointed if this disappeared before February?"; and the *conditional* value question below.

## The decision framework (replaces the pay-intent gate)

**Removed:** pass 2's gate — "≥60% pay-intent → build payments; <40% → don't." That gate measured willingness to pay for **one-seventh of a product** asked of users who got it free during the worst two weeks of their year. It would have failed almost automatically and could have killed a viable product on a malformed question.

**Replacing it — three early indicators that the July window can actually produce:**

1. **Unprompted return usage (behavioral, primary).** Share of pilot users with ≥2 self-initiated sessions, and what they returned to do. In the final pre-exam weeks, returned attention is the costliest thing a user can spend.
2. **Disappointment signal (attitudinal).** "Would you be disappointed if this disappeared before February?" — counted only from users who actually used it. This travels better than pay-intent because it isn't confounded by the one-subject problem.
3. **Conditional value framing (directional color only, never a gate).** "If all 7 subjects existed at this quality, would $X have been worth it for your prep?" — with $X varied across interviews to sketch a range. Recorded, reported, and explicitly barred from being the deciding input at this N.

**Decision rule for Phase B:** the payments/auth question is **deferred to the February plan by default.** It gets pulled forward into days 48–60 only if the behavioral signal is unambiguous — meaningful unprompted return usage *plus* strong disappointment signal among actual users. Ambiguity defaults to "build content, not billing": the February cohort (recruited Oct–Nov, with months of runway) is the first population that can answer the payment question properly.

## Phase B (Days 48–60, post-exam)
4. **February plan drafted from pilot judgment** — the real Phase B deliverable. Inputs: exit interviews, return-usage data, the P3 competitive scan, and the subject-#2 pipeline experience. Output: a February-cycle plan with recruitment starting from an August-built email list.
5. **Subject #3 (Torts or Contracts)** enters the pipeline — the test of common-law/Restatement authority handling, allowed to be slower.
6. **February-cohort funnel starts now** (unchanged): one YouTube walkthrough of the CivPro visual method + email capture. February applicants begin studying Oct–Nov; the list is built in August.
7. **Payments/auth only if the unambiguous-signal condition above fired.** Implementation unchanged if so: Supabase Auth + Stripe Checkout, ~1 week, Teachable permanently dropped.

## Prerequisites
- Pilot telemetry collected cleanly, with return visits instrumented (30-day plan, week 3).
- Exit-interview script written before the exam (week 4), so days 44–50 are execution, not design.

## Dependencies
- February plan ⟵ exit interviews + return-usage data
- Payments (if at all) ⟵ unambiguous behavioral + disappointment signal
- Subject #2 ⟵ pipeline working ⟵ CivPro completion
- Tutor v2 ⟵ its own eval gate and logged-failure review, not the calendar

## Risks
| Risk | Mitigation |
|---|---|
| Small-N numbers get treated as product validation anyway | The decision framework above names the only three admissible indicators and bars the conditional-value number from gating; LESSONS_LEARNED documents why |
| Post-exam users vanish before interviewing | Days 44–50 scheduling + incentive; interview script pre-written |
| Pipeline doesn't generalize to common-law subjects | Evidence (canonical) before Torts (Restatement) — sequencing unchanged |
| Two-product split reabsorbs attention | Core Legal Rules stays frozen — unchanged |
| Tutor pressure returns via stakeholder enthusiasm | The tutor's gate is written down: live evals green + logged-failure review. Enthusiasm doesn't move gates |

## Bottlenecks
1. William's review (subject #2) — unchanged.
2. Exit-interview completion rate — now the #2 bottleneck, because Phase B's quality depends on it.
3. Payments integration only if gated-on (timeboxed 1 week).

## Deferred from this window
Mobile, React migration (telemetry-triggered only), score-report intake, embeddings, remaining 4 subjects, audio/video. **Added:** the payments decision itself, by default, to the February plan.

## Day-60 success criterion (revised)
Two subjects fully reviewed and live; a documented, repeated pipeline run; ≥5 completed exit interviews with the attribution question answered; **a written February-2027 plan grounded in pilot judgment**; and — only if the evidence forced it — payments shipped. The headline deliverable is the February plan, not a revenue switch.
