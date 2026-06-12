# VERIFICATION-ARCHITECTURE.md — System-Driven Legal Verification (v1 proposal)

_Pass 4 — 2026-06-12. Replaces the "William reviews every rule" assumption, which is withdrawn. New operating assumption: legal verification is primarily system-driven; human attention is reserved for exceptions, audits, calibration, and policy. Status: proposal for William's acceptance; roadmap changes listed at the end take effect only on acceptance._

## 0. Position taken

The human-review-everything model should be **replaced**, not defended. Three reasons, in descending order of importance:

1. **It was never the gold standard it pretended to be.** The MBE is a specialized dialect — exam conventions (e.g., the outline's own notes: pure comparative fault unless stated, FRE as currently in effect, UCC Articles 1–2 assumed adopted), majority-rule framings, and trap grammar that no practicing generalist retains. A single non-specialist reviewer produces *uncalibrated* approval: errors pass with the same confident signature as truths, and nobody measures the miss rate.
2. **It doesn't scale** — ~3,000 rules × minutes-per-rule × one person is a multi-year queue that also burns the founder's actual leverage (product, strategy, process audit).
3. **The verifiable part of this corpus is unusually machine-checkable.** Roughly half the curated content (CivPro, Evidence, CrimPro-constitutional) makes claims against *closed, canonical, fetchable texts* — FRCP, FRE, USC, the Constitution. Checking a sentence against a controlling text is the single strongest use case for ensemble AI verification, far stronger than open-domain fact-checking.

One discipline carries over from the old model, reframed rather than discarded: **a human still signs — but signs the *batch* based on a measured sample, not every rule based on a read-through.** The founder's signature moves from "I read this rule" to "I audited this process and its measured error rate is X." That is an auditor-of-process-quality role — exactly the role retained.

## 1. The pipeline (answering Q1)

```
                       ┌─────────────────────────────────────────────┐
                       │ S0  AUTHORITY CORPUS (deterministic, once)  │
                       │ official texts → authority_sources w/ hash  │
                       └─────────────────────────────────────────────┘
                                          │
 draft rule ──► S1 CLAIM DECOMPOSITION ──► S2 GROUNDING/ENTAILMENT ──► S3 ADVERSARIAL CHALLENGE
                (atomic claims, typed)     (N independent verifiers     (challenger must cite the
                                            vs. source text)            contradicting source line;
                                          │                             judge adjudicates)
                                          ▼
                S5 ROUTING ◄── S4 CONFIDENCE SCORING (composition rules, claim-type ceilings)
                │
                ├── verified_auto ────────────► staged for publish (batch gate pending)
                ├── exception_queue ──────────► HUMAN LAYER (S6)
                └── contradicted ─────────────► back to drafting w/ the citation that killed it
                                          │
                       ┌──────────────────┴──────────────────────────┐
                       │ S6 HUMAN LAYER: exception adjudication +    │
                       │ statistical sample audit → BATCH SIGN-OFF   │
                       │ (founder signs the process, not the rules)  │
                       └─────────────────────────────────────────────┘
                                          │
                       S7 FIELD VERIFICATION: user "challenge" button,
                       quiz-dispute telemetry, tutor logs → regression set
```

### S0 — Authority corpus (deterministic, mechanical, trustworthy)
Fetch the controlling texts once from official/canonical sources (uscourts.gov rule texts, uscode.house.gov / law.cornell.edu mirrors, constitution): FRCP 1–86, FRE 101–1103, the §1331/1332/1367/1391/1404/1441/1446/1631 cluster of Title 28, Const. amendments, UCC Arts. 1–2 official text. Store in the existing `authority_sources` table with `text_hash`, `retrieved_at`, `source_status` — the schema already anticipated this. Periodic re-fetch diffs against the hash (rules do get amended). **No model is ever asked "what does FRCP 4 say" — the text is in the context, always.** This is the single highest-leverage component in the design: it converts open-domain recall (where models hallucinate) into reading comprehension (where they excel).

### S1 — Claim decomposition
Each enriched rule is split into atomic, independently checkable claims, each typed:

| Claim type | Example | Verification path |
|---|---|---|
| `BLACK_LETTER` | "Service must be completed within 90 days of filing" | S2 entailment vs. canonical text (hard path) |
| `APPLICATION` | The worked example's outcome | S2 vs. text + S3 challenge (hardest to verify; lowest ceiling) |
| `EXAM_CONVENTION` | "The MBE assumes pure comparative fault" | Checked against the NCBE outline notes + released-question regression set, not legal sources |
| `COMMON_LAW` | "Forum non conveniens permits dismissal when…" | Consensus path (S2-CL below) |
| `PEDAGOGY` | Memory hook, visual hook | Not legally verified; checked only for "not misleading" by the challenger and for style by the existing validator |

Decomposition matters because a rule record is ~15 claims of mixed type; scoring the record as one blob hides exactly the claim that's wrong.

### S2 — Grounding / entailment (the workhorse)
For each canonical claim: retrieve the cited source text (and the *whole* rule/section, not a snippet — context games are a known failure) and ask **N independent verifiers** one narrow question: `SUPPORTED / CONTRADICTED / NOT_ADDRESSED` + a one-line rationale + the supporting/contradicting quote span. Narrow, binary-ish tasks are where model reliability is highest and where confidence is measurable.

"Independent" means, in priority order: (a) different model families where available (Claude + at least one non-Anthropic model — cross-family disagreement catches family-specific blind spots); (b) failing that, different models within a family; (c) at minimum, different prompts/seeds — acknowledged as the weakest form of independence. **NOT_ADDRESSED is a first-class outcome**: a claim the cited authority doesn't actually support is mis-cited even if true, and gets bounced for re-citation.

**S2-CL (common-law variant):** no canonical text exists, so the check becomes *convergence*: N verifiers each independently state the majority rule for the proposition, plus retrieval against ≥2 reputable secondary references (e.g., Cornell Wex, court opinions quoting Restatement sections — never wholesale Restatement ingestion, which is copyrighted). Agreement across independent statements + secondary convergence = consensus; anything else = exception queue. Common-law claims carry a permanently lower confidence ceiling (§4).

### S3 — Adversarial challenge (answering Q2)
Role-separated, asymmetric, and source-anchored — three properties that distinguish real adversarial review from the theater version:

- **Drafter ≠ verifier ≠ challenger ≠ judge.** Four prompt-roles, ideally ≥2 model families. A model never grades its own output.
- **The challenger's job is to find the error, with teeth.** Prompt framing: "You are an NCBE-style editor. This card will be studied by bar applicants; a doctrinal error harms them. Produce the strongest specific objection you can — OR state NO-OBJECTION. An objection MUST quote the exact line of the authority text (provided) that contradicts the claim, or identify the specific MBE convention violated."
- **Asymmetry is the anti-sycophancy mechanism**: the challenger cannot win by vague doubt (must cite the contradicting span) and cannot lose by honesty (NO-OBJECTION is an acceptable output, not a failure). Symmetric "debate" formats reward confident rhetoric; this format rewards source-anchored specificity.
- **The judge adjudicates objection vs. source text only** — it sees the claim, the objection, and the authority text; it does not see which model produced what, and it rules SUSTAIN / OVERRULE / ESCALATE (escalate = human exception queue).
- **Challenge prompts are versioned and themselves regression-tested** against a golden set of known-bad claims (seeded deliberately: every batch includes a few planted errors; a challenger that stops catching plants fails the batch run). Planted-error catch rate is the challenger's own quality metric.

### S4 — Confidence scoring (answering Q4)
A composed score per claim, then per rule (min over blocking claims), with **claim-type ceilings**:

| Component | Signal |
|---|---|
| Entailment unanimity | all N verifiers SUPPORTED |
| Citation validity | whitelist format + source actually contains the support span |
| Challenge survival | NO-OBJECTION or OVERRULE from judge |
| Cross-family agreement | bonus when families agree, penalty when they split |
| Convention check | EXAM_CONVENTION claims match outline notes / released-question set |

**Thresholds (initial; recalibrated against audit data, see §6):**
- **Canonical claims:** unanimous entailment (3/3) + challenge survived → `verified_auto`. 2/3 split, or judge ESCALATE → `exception_queue`. Any sustained CONTRADICTED → `rejected` back to drafting *with the citation that killed it* (the rejection reason feeds the drafting prompt — the system gets better every batch).
- **Common-law claims:** full convergence + ≥2 secondary references → `consensus_verified` (ceiling — never `canonically_verified`), displayed with explicit "majority rule" framing. Any divergence → exception queue.
- **APPLICATION claims** (worked examples, question-bank explanations): require unanimity *plus* challenge survival *plus* one extra independent solve (a fresh model solves the hypo blind and must reach the same outcome). These are the highest-risk claims in the corpus and get the strictest gate.
- **Rule-level status:** a rule is publishable only when every blocking claim is at `verified_auto`/`consensus_verified` and the batch has passed the §6 audit.

Numbers like "3/3" are starting points, not dogma: the audit loop (§6) exists precisely to recalibrate them against measured error rates.

### S5 — Routing
Pure mechanics: status transitions in the existing schema. `verification_status` gains values `verified_auto`, `consensus_verified`, `exception`, `rejected`, plus `verification_notes` recording model versions, prompt versions, and timestamps — so every verification is reproducible and re-runnable when models or prompts change. A model/prompt upgrade triggers re-verification of the golden regression set before it may touch live content.

### S6 — The human layer, redefined (answering Q5)
Humans enter at exactly five points:

1. **Exception queue adjudication** — disputed/split/escalated claims, presented *with* the source text and both sides' citations. This is no longer "review a rule from scratch"; it's "two referees disagree about whether this sentence matches that sentence — you decide." Minutes, not research. **Staffing note: the right adjudicators for MBE content are recent high-scoring bar passers, not senior lawyers** — they're current in exactly the dialect at issue and cost a fraction. William's withdrawn role is partially replaced by contractors who are *better suited to it*, not just cheaper.
2. **Statistical sample audit per batch** — the founder-level control. Random sample per batch (initial rate: 10% or 10 rules, whichever is greater; first two batches of any new subject: 25%), audited not for "do I like it" but "does anything here fail A-level accuracy when checked against the provided sources?" **Sequential rule: one confirmed error in the sample → the whole batch fails, sample doubles on re-run; two clean batches at a sampling rate → rate may halve, floor 5%.** This converts William's signature from per-rule approval to *measured-process certification* — the auditor-of-process-quality role he is keeping.
3. **Spot audits** — unscheduled, founder-initiated, any time. Their purpose is psychological as much as statistical: the system is built knowing it will be spot-checked.
4. **Policy decisions** — what counts as majority rule when sources split; how to present unsettled doctrine; what the verified badge may legally claim. Humans only.
5. **Field-dispute adjudication (S7)** — a user challenges a rule via the in-product button; the challenge enters the exception queue with priority. Every adjudicated field dispute, whatever the outcome, joins the golden regression set.

### S7 — Field verification
The cheapest verifier is a thousand motivated bar applicants with a "report an error" button. Telemetry: challenge button on every card, quiz-answer dispute flow, tutor-log review. Field-found errors are the ground truth that calibrates everything upstream — they measure the *real* residual error rate, which no internal metric can.

## 2. Achievable reliability — honest numbers (answering Q6)

No precise guarantees exist; here are defensible expectations and how we'd *measure* rather than assume them:

- **Canonical BLACK_LETTER claims:** post-pipeline residual error in the **low single digits per thousand claims** is realistic — the task is reading comprehension against provided text, with N-way agreement and an adversarial pass. This is the corpus majority for CivPro/Evidence.
- **COMMON_LAW claims:** residual error realistically **1–3 per hundred** — "majority rule" is genuinely contestable at the margins, and convergence can converge on a widely-repeated oversimplification. The lower ceiling, explicit framing, and exception routing exist because this number can't be driven to canonical levels.
- **APPLICATION claims (examples, question explanations):** the hardest class; even with the triple gate, expect **a few per hundred** initially, improving as field disputes accumulate. This is where the pilot's question bank deserves its extra gate.
- **The honest comparator is not perfection — it's the alternatives.** Commercial bar-prep materials ship with errors (their errata pages prove it). A single non-specialist human reviewer has an *unmeasured* error rate that the founder's own MBE experience suggests is material. The system's distinguishing property isn't zero errors; it's that **its error rate is measured, bounded, versioned, and falling** — none of which was true of the model it replaces.

## 3. Greatest risks of AI-centered verification (answering Q7)

| # | Risk | Why it's the real thing | Mitigation in this design |
|---|---|---|---|
| 1 | **Correlated model error** — models share training data; a widely-repeated bar-prep myth passes 3/3 consensus | The #1 structural risk. Independence between models is partial at best | Canonical grounding is the antidote where it exists (the *statute text* doesn't share the myth); cross-family ensembles; planted-error batches measure the blind spot; field disputes catch what consensus misses |
| 2 | **Legally right, MBE wrong** — verified against real law, but the exam tests a convention | Unique to this domain; a generic verifier can't see it | EXAM_CONVENTION claim type checked against NCBE outline notes + released-question regression set; bar-passer adjudicators in the loop |
| 3 | **Verification theater / miscalibrated confidence** — scores that look rigorous but don't track truth | Confidence numbers are seductive | The audit loop *measures calibration* per batch; thresholds move with measured error, not vibes; planted errors keep the challenger honest |
| 4 | **Common-law convergence on oversimplification** | "Majority rule" by model vote can canonize the simplest version | Permanent ceiling below canonical status; explicit majority-rule framing in UI; policy questions routed to humans |
| 5 | **Goodharting** — drafting models learn to write claims that pass the verifier rather than claims that are true | Emerges silently as prompts co-evolve | Role separation, versioned prompts, golden-set regression on every prompt change, field telemetry as the unGoodhartable backstop |
| 6 | **Credibility/liability of the "verified" badge** with no human reading every rule | Marketing and legal exposure both | Truthful claim language ("source-linked, multi-model verified, human-audited") — counsel reviews the badge language; the batch sign-off keeps a human accountable for *process* |
| 7 | **Pipeline becomes its own maintenance burden** | This is real software with model-version churn | Keep S0 deterministic, S2/S3 narrow; regression set gates upgrades; the whole thing stays in the existing `pipeline/` architecture, no new infrastructure |

## 4. Structuring for 3,000+ rules (answering Q8)

The architecture above *is* the answer; the operating model around it:

1. **Per-claim cost is the unit economics.** ~15 claims/rule × (N verifiers + challenger + judge) ≈ 60–75 narrow calls/rule ≈ trivially cheap per rule with mid-tier models for S2 and a strong model only for judge/escalations. 3,000 rules is a compute bill in the hundreds of dollars, not a staffing plan.
2. **Human cost scales with the exception rate, not the corpus.** If 8–12% of claims route to exceptions initially (falling with prompt maturity), 3,000 rules ≈ a few thousand minutes of bar-passer adjudication — a part-time contractor for a season, plus William's sampling hours.
3. **Demand still drives order.** Scalable verification removes the *bottleneck*, not the *reason* the 3,029-list was demoted to taxonomy. Enrich-and-verify in yield order (the P1 method, repeated per subject); the long tail gets verified when telemetry or the question bank needs it. Do not let "we can verify everything" quietly become "we must enrich everything."
4. **The verification layer is the platform asset.** This is the first piece of the project that is genuinely *more* valuable than the content it checks: it is precisely the authority-chain + verification infrastructure that the frozen Core Legal Rules product was always going to need. Building it for Visual MBE Prep is how the second product eventually gets unfrozen without a second build.

## 5. Impact on the MVP (answering Q9)

**The 30-day shape survives; the week-1 content gate changes materially.**

- **Replace** "William reviews all 40 (+5) rules via the A/B/C checklist" **with**: run the full S0–S5 pipeline on the 45-rule CivPro set; William audits a **25% sample** (≈11 rules, first-batch rate) + adjudicates the exception queue (45 rules → likely a handful of items) + signs the batch. Estimated founder time: **~3 hours instead of ~10**, and better spent — he's calibrating a system he'll rely on for 3,000 rules, not grinding through 45.
- **The pilot becomes a dual pilot:** product pilot (students) + verification-system pilot (calibration data from the first real batch). The second may matter more long-term.
- **The B-section of the old checklist (pedagogical usefulness — hooks, traps-as-teaching, visual fit) stays human and stays William's** — that's evaluator-of-educational-effectiveness, a role he's keeping, and machines are genuinely worse at it. Only the A-section (legal accuracy) is being re-architected.
- **Bar-passer contract adjudicators move from the long-term plan to "recruit one, now-ish"** — for the pilot's exception queue William alone suffices, but the February cycle needs the contractor pipeline warm.
- **Bootstrapping honesty:** the system is unproven, so the *first* batch runs at elevated human sampling (25%) and the product's verified-badge language stays modest until two batches of calibration data exist. This is not a retreat to the old model — it's how you earn trust in the new one.
- Timeline risk: building S0–S5 is ~3–5 days of Sonnet-tier work on top of the existing pipeline (S2/S3 are prompts + orchestration; S0 is a fetch script; the schema already has the columns). It fits week 1–2 in parallel with image generation. If it slips, the fallback for the pilot only is the old checklist on 45 rules — small enough to absorb once, never again.

## 6. Impact on long-term architecture (answering Q10)

- `MVP-LONG-TERM.md` Stage 1's "William's review is verification" assumption is **withdrawn**; this document supersedes it. The "recruit 1–2 contract reviewers" item becomes "recruit exception-queue adjudicators (recent bar passers)" and moves earlier.
- The 3,029-row master list remains a *taxonomy with demand-driven enrichment* — but its ceiling changes from "maybe 600–800 rows ever" to "as many as demand justifies," because verification no longer prices rows in founder-hours.
- The bounded tutor inherits a stronger guarantee: its grounding corpus is now *systematically* verified with a measured error rate, which is a better substrate than "a human read it once." Tutor verification-awareness (already built) starts surfacing `verified_auto` vs `consensus_verified` vs `exception` states.
- Core Legal Rules' eventual unfreeze criterion gains a path: the verification layer built here is its core engine.
- The liability posture changes and needs counsel input: claims shift from implicit "attorney-reviewed" to explicit "source-linked, independently cross-verified, human-audited" — arguably *more* defensible because it's specific and true, but it's a policy decision (S6 point 4), not an engineering one.

## 7. Recommendation (answering "should the current review process be replaced?")

**Yes — replace it.** Specifically:

1. Adopt this architecture as the verification model of record; the per-rule human A-review is retired after the pilot's first calibrated batch.
2. For the pilot batch only, run both belts (system pipeline + 25% human sample + exceptions) to generate calibration data — then let the data set the sampling rate.
3. Keep three things human permanently: batch sign-off on measured samples, the exception/dispute queue, and all pedagogy/UX judgment (the B-section, the founder's actual domain).
4. Build order: S0 fetch script → S1/S2 prompts + orchestration → S3 challenger/judge → S4/S5 scoring/routing (all Sonnet-tier implementation against this spec) → first calibrated batch on the 45 CivPro rules.
5. Roadmap edits on acceptance: MVP-30-DAY week-1 review section, MVP-60-DAY phase-A reviewer assumptions, MVP-LONG-TERM Stage 1 — a focused revision pass, same pattern as pass 3.

The one-sentence version: **the founder stops being the system's slowest component and becomes its quality controller — which was always the only version of the role that scales, and happens to be the role he asked for.**
