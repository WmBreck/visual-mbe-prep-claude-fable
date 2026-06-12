# MVP — Long Term (Day 61+, toward the February 2027 cycle)

_Direction, not commitments. Each stage gates on evidence from the prior one._

## The shape of the business
The MBE cycle is bimodal: July and February. The July 2026 pilot is the learning vehicle; **February 2027 is the first real revenue cycle** (applicants begin studying Oct–Dec 2026). The long-term plan is organized backward from that.

## Stage 1 — Content completion machine (Aug–Oct 2026)
- All 7 subjects through the pipeline: ~200–250 *card-worthy* rules total (the curated Supabase set), each reviewed, imaged, citation-linked, question-banked.
- The 3,029-row master list is treated as a **backlog and taxonomy**, not a completion obligation. Sub-rules get enriched only when (a) telemetry shows students struggling with the parent rule, or (b) a question bank needs distractor material. Expected long-term enrichment: maybe 600–800 rows ever. The other ~2,200 rows are reference taxonomy.
- `authority_sources` populated for FRCP + FRE + Const. amendments (the canonical-text subjects). Common-law subjects get explicit "majority rule / Restatement view" labeling — never fake canonical text.
- Risk: enrichment quality drifts as volume grows → mitigate with the validator suite + fixed-percentage human sampling + a regression eval set of previously approved rules.

## Stage 2 — Tutor maturation (Sep–Dec 2026)
Progression, each step gated by eval-harness results and logged-failure review:
1. **v1 (shipped day 30):** single-rule grounding, citation whitelist, refusal boundary.
2. **v2:** cluster-level grounding + verification-status awareness.
3. **v3:** subject-level retrieval (keyword/BM25 over ~250 reviewed rules — still no embeddings; the corpus is tiny).
4. **v4:** Socratic session mode — tutor runs a recognition drill, not just Q&A. This is the differentiator; it depends on the question bank, not on model magic.
5. **Embeddings/vector retrieval:** only if corpus >1,000 enriched rules or cross-subject queries demonstrably fail keyword retrieval. Premature today.

Non-negotiable invariants at every stage: grounded-only answers, rule-ID citations, refusal over invention, every exchange logged, eval harness green before deploy.

## Stage 3 — Product & revenue (Oct 2026–Feb 2027)
- Pricing validated in the 60-day window → early-access cohort for February applicants (Nov).
- Auth + Stripe only when gated-on. Teachable permanently dropped.
- Score-report intake (upload MBE score report → weighted study path) — genuinely differentiating, but it needs the full subject coverage first; earliest useful date is when ≥5 subjects are live.
- React/Vite migration: **only** if static-page limitations show up in telemetry (state management pain in quiz flows is the likely trigger). Not a default.
- Native mobile: revenue-gated as already decided ($3K/mo), and PWA before native regardless.

## Stage 4 — Core Legal Rules (2027, deliberately last)
The reference product reuses everything: the rules DB, authority links, verification metadata, the bounded-retrieval pattern. It launches only after Visual MBE Prep is self-sustaining, because it has no deadline-driven audience and monetization is unproven. Keeping it frozen until then is a feature of this plan, not neglect.

## Standing risks
| Risk | Posture |
|---|---|
| Single human reviewer (bus factor = 1) | By Stage 1 end, recruit 1–2 contract reviewers (recent bar passers are cheap and well-calibrated); William becomes editor-in-chief, not sole reviewer |
| AI-content liability | Clickwrap + disclaimers shipped in 30-day plan; counsel review before any payment is collected |
| NCBE topic-outline drift | Annual diff of the NCBE subject-matter outline against the taxonomy; tag rules to outline sections during enrichment |
| Bar-prep incumbents (Themis/Barbri/UWorld) | Don't compete on question volume — compete on visual recognition + bounded tutoring, the two things they don't do |

## What is permanently out (until evidence demands otherwise)
- Enriching all 3,029 master rows as a goal in itself
- Multi-jurisdiction / state-specific content
- Audio/video script production at scale (the fields exist; produce only when a channel needs them)
- Custom auth, custom payment flows, microservices, any second database
