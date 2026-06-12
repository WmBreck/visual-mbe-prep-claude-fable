# MVP — 30 Day Plan

_Pass 2 — 2026-06-12. Author: Claude (lead architect role). Status: proposal for William's review._

## Question Zero — answered first

> "If this project had to begin helping students in the next 30 days, what is the smallest version that would actually work?"

**Answer: One subject, done completely, in the hands of 10–25 real July 2026 bar applicants.**

Specifically: **Civil Procedure, the 40 rules already live in Supabase**, brought to a state where a student can (1) recognize each rule visually, (2) test themselves against it, and (3) ask a tutor that cannot lie to them. Nothing else.

The hard supporting fact: **the July 2026 MBE is administered ~July 28–29 — 46 days from today.** Real, motivated test users exist *right now* and will evaporate on July 30. A 30-day sprint that ships by ~July 12 gives applicants two weeks of use during their highest-intensity study period. That is the single best learning opportunity this project will get all year. Missing it means waiting for the February 2027 cycle.

What the 30-day MVP is **not**:
- It is not the 3,029-rule master list. The master list is 0.07% enriched (2 of 3,029 rows have any enrichment). Treating it as the MVP content target guarantees shipping nothing.
- It is not Core Legal Rules. That product has no deadline and no waiting users.
- It is not auth, payments, score-report intake, React migration, or mobile apps.
- It is not a perfect tutor. It is a *bounded* tutor — one that refuses rather than invents.

## The 30-day deliverable, concretely

A student studying for the July MBE can, on visualmbeprep.com:

1. **Browse all 40 CivPro rules** with images (currently 8 of 40 exist).
2. **Run a recognition loop**: see image → recall rule → flip → self-grade ("Know It" / "Study More"). Already partially built; needs the missing 32 images more than it needs new code.
3. **Quiz themselves**: 3–5 MBE-style questions per rule, pre-generated and human-reviewed — *not* generated live. (Live generation is a hallucination and quality risk; pre-generated questions can be reviewed once and trusted forever.)
4. **Ask the bounded tutor** questions about the rule on screen, grounded in the reviewed rule record, with rule-ID citations and a hard refusal boundary.
5. William can say `editorial_status = 'reviewed'` for all 40 CivPro rules because he has actually read them.

## Week-by-week

### Week 1 (Jun 12–19) — Content lockdown + pipeline
- William reviews the 40 live CivPro rules (≈ 2 hrs/day for 5 days at ~10–15 min/rule). **This is the critical path.** Everything else routes around it.
- Run `pipeline/` (built this pass) to draft the 32 missing image prompts + any gaps in traps/hooks; validator flags issues before William sees them.
- Generate the 32 missing CivPro images via Ideogram from reviewed `cartoon_prompt`s. Budget: ~$10–20.
- Kill the duplicate `content/civilprocedure/` directory (stubs, superseded by `content/civpro/`). Quarantine the 113 stub files (see SIMPLIFICATION-REVIEW.md).

### Week 2 (Jun 19–26) — Question bank + tutor v1
- Draft 3 questions × 40 rules = 120 questions via pipeline; validate; William spot-reviews (sample 100% of week-1 output, then 30%).
- Deploy bounded tutor v1 (`tutor/` scaffolding from this pass → adapted into `_worker.js` on a preview branch): grounded in the rule record + cluster siblings, citation-whitelisted, refusal-tested against the eval harness.
- Add the persistent AI disclaimer footer (already a known legal TODO).

### Week 3 (Jun 26–Jul 3) — Recruit + instrument
- Recruit 10–25 July applicants: r/barexam, law school listservs, William's network. Offer: free access, 10-minute feedback call.
- Add the cheapest possible telemetry: a Supabase `events` table (page view, card flip, self-grade, quiz answer, tutor question). No analytics platform. ~50 lines of JS.
- Clickwrap ToS + privacy page (the drafts in PROJECT_CONTROL legal checklist; outside counsel review can run in parallel since no payment is collected).

### Week 4 (Jul 3–12) — Ship, watch, fix
- Ship to recruits. Watch the events table daily. Fix what breaks.
- One mid-point survey: "Did this help you feel more prepared for CivPro? What did you ignore?"

## Prerequisites
- William's review time (~10 hrs week 1, ~4 hrs/week after). **No substitute exists.** The pipeline reduces his job from authoring to approving, but a retired trial lawyer's sign-off *is the product's credibility.*
- Ideogram access (exists), Anthropic API key in Cloudflare (exists), Supabase (exists).

## Dependencies (ordered)
1. Rule review → image generation (prompts must be reviewed first)
2. Rule review → question drafting (questions must test reviewed text)
3. Question validation → quiz feature exposure
4. Tutor eval harness passing → tutor exposed to recruits

## Risks
| Risk | Likelihood | Mitigation |
|---|---|---|
| William's review time unavailable | **High — this is the #1 risk** | Reduce per-rule review to a 5-point checklist (rule text accurate? trap real? hook memorable? citation right? image prompt safe?); pipeline pre-flags anomalies |
| Recruiting fails (July applicants are busy) | Medium | Recruit via "free CivPro visual review" framing — applicants in July want exactly this; even 5 users generate real learning |
| Tutor says something wrong to a stressed bar applicant | Medium | Bounded design + eval harness + visible disclaimer + log every exchange for review |
| Image generation quality inconsistent | Medium | Reviewed prompts + regenerate failures; emoji fallback already exists |
| Scope creep back toward 3,029 rules / second product | High | This document. Anything not in the list above is deferred by default. |

## Likely bottlenecks
1. **Human review throughput** — the entire schedule is shaped around it.
2. Image regeneration loops (bad generations) — batch and timebox to 2 passes.
3. Tutor prompt iteration — bounded by the eval harness; ship when probes pass, not when it feels perfect.

## Explicitly deferred (see MVP-60-DAY.md / MVP-LONG-TERM.md)
Auth, payments, Teachable, score-report intake, React migration, mobile, embeddings/vector retrieval, `rule_relationships`, the remaining 6 subjects, Core Legal Rules product work, the 3,029-rule master list, audio scripts, video scripts.

## Success criterion for the 30 days
Not revenue. Not polish. **Evidence**: ≥10 real applicants used it ≥3 sessions each; we can state with data which of (images / quiz / tutor) they actually used; ≥5 said it helped CivPro recognition. That evidence decides the 60-day plan.
