# MVP — 60 Day Plan (Days 31–60: ~Jul 12 – Aug 11, 2026)

_Everything here is conditional on what the 30-day cohort teaches us. The July exam ends ~Jul 29; days 31–47 overlap the cohort's final sprint, days 48–60 are the post-exam window._

## Objective
Convert the CivPro pilot's evidence into (a) a repeatable subject-completion machine and (b) the first paid-readiness decisions — without committing to features the pilot didn't validate.

## Phase A (Days 31–47, during the cohort)
1. **Run the content pipeline on subject #2.** Evidence is the strongest candidate: 26 rules live, FRE citations are canonical and whitelisted, and `data/evidence_enriched.tsv` already has citation enrichment. Target: Evidence fully reviewed + imaged by day 45. This proves the pipeline is repeatable — the single most important thing the 60-day window can prove.
2. **Tutor v2 from logs.** Every tutor exchange from the pilot is reviewed; failure modes feed the eval harness as new test cases. Add the verification-awareness layer: tutor states verification status when a rule is `unverified`.
3. **Post-exam survey + 10-minute calls** (days 44–50, right after the exam while memory is fresh): which feature mattered, what they'd pay, what was missing.

## Phase B (Days 48–60, post-exam)
4. **Decide the paywall question with data.** Only if ≥60% of active pilot users say they'd pay does auth/payments work begin. Otherwise the next cycle is content + retention for February applicants.
5. **If green-lit:** Supabase Auth + Stripe checkout + access_tier enforcement — the schema already supports it; ~1 week of work. Teachable is dropped (duplicate system; see SIMPLIFICATION-REVIEW.md).
6. **Subject #3 (Torts or Contracts)** enters the pipeline. By day 60 the cadence should be ~1 subject / 2 weeks with William's review as the only bottleneck.
7. **February-cohort funnel starts now**: one YouTube walkthrough of the CivPro visual method + an email capture page. February applicants begin studying in Oct–Nov; the list is built in August.

## Prerequisites
- Pilot telemetry actually collected (week-3 task in 30-day plan).
- Pipeline validated end-to-end on CivPro (week 1–2).

## Dependencies
- Paywall work ⟵ pilot willingness-to-pay signal (hard gate)
- Subject #2 ⟵ pipeline working ⟵ CivPro completion
- Tutor v2 ⟵ pilot tutor logs

## Risks
| Risk | Mitigation |
|---|---|
| Pilot signal is ambiguous (small N) | Pre-commit to decision thresholds now (≥60% pay-intent → build payments; <40% → don't; between → second cohort first) |
| Post-exam users vanish before surveying | Schedule surveys for day 44–46, incentivize ($25 gift card beats losing the data) |
| Pipeline doesn't generalize to common-law subjects (no canonical citation) | Evidence (rule-based) chosen as #2 deliberately; Torts is the test of Restatement-style authority handling and is allowed to be slower |
| Two-product split (Core Legal Rules) reabsorbs attention | Core Legal Rules stays frozen until Visual MBE Prep has paying users or a deliberate pivot decision |

## Bottlenecks
1. William's review (unchanged — the machine is designed around it)
2. Survey response rate post-exam
3. Auth/payments integration if green-lit (timeboxed to 1 week; Supabase Auth + Stripe Checkout only, no custom flows)

## Deferred from this window
Mobile apps, React migration (only reconsidered if telemetry shows the static pages failing users), score-report intake, embeddings retrieval (144→~200 rules still doesn't need vectors), audio/video scripts, remaining 4 subjects.

## Day-60 success criterion
Two subjects fully reviewed and live; a documented, repeated pipeline run; a data-backed go/no-go on payments; ≥1 acquisition channel seeded for February.
