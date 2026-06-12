# VERIFICATION_IMPLEMENTATION_PLAN.md — Executable Build Sequence (v1)

_Pass 5 — 2026-06-12. Translates VERIFICATION-ARCHITECTURE.md into a Sonnet-tier build plan. Accepted principles 1–6 (founder is not primary verifier; authority-centered; source-grounded; human review = audit/exceptions/education/product; scalable to thousands of rules) are the design constraints throughout. Sandbox-only; no production contact; no deployment; no production credentials. Estimates below are grounded in the actual corpus: the 8 currently enriched rules average **11.6 claims/rule** under deterministic decomposition, and the 45-rule CivPro target cites a small authority set (FRCP 4/11/65, 28 U.S.C. §§ 1332/1367/1391/1404/1441/1446 cluster, Const. amend. VII, etc.)._

---

## Stage-by-stage build specification

### S0 — Authority Corpus

| | |
|---|---|
| **Objective** | Every citation in the corpus resolves to locally stored, hashed, official text — so all downstream checks are reading comprehension, never recall. |
| **Inputs** | Distinct citations extracted from enriched-rule JSON (the 45-rule set cites ≈ 15–25 distinct authorities, not all of FRCP); curated URL map (Cornell LII / uscode.house.gov / constitution.congress.gov). |
| **Outputs** | `pipeline/authority/{slug}.json`: `{citation_key, canonical_url, fetched_at, text_hash, source_text, section_map}` — file-based now; same shape as the existing `authority_sources` Supabase table for later Stage-5 upsert. A `corpus_manifest.json` listing coverage vs. cited authorities. |
| **Dependencies** | None. First build. |
| **Complexity** | **Low** — a fetch script + HTML-to-text cleanup + manifest. ~0.5 Sonnet-day. The one fiddly part is Cornell page noise (navigation, annotations); mitigate by extracting only the rule-text block and hand-checking each of the ~20 documents once (this is a one-time, 30-minute human glance, not rule review). |
| **Operational cost** | ~Zero. ~20 fetches, re-fetched rarely. |
| **Failure modes** | Wrong section extracted (e.g., FRCP 4 notes instead of text); cosmetic page changes churning hashes; URL drift; LII annotations contaminating "official" text. |
| **Testing** | Assertion file of known phrases per authority ("usual place of abode" must appear in FRCP 4 text; "twenty dollars" in amend. VII); hash-stability re-fetch test; manifest check fails the build if any cited authority is missing from the corpus. |
| **Success measure** | 100% of citations in the 45-rule set resolve to a stored text that passes its phrase assertions. |

### S1 — Claim Decomposition

| | |
|---|---|
| **Objective** | Each rule becomes a list of atomic, typed, independently checkable claims. |
| **Inputs** | Enriched-rule JSON (existing schema). |
| **Outputs** | `pipeline/claims/{rule_id}.json`: list of `{claim_id, rule_id, type, text, citation_keys, blocking}`. |
| **Dependencies** | None (parallel with S0). |
| **Complexity** | **Low — because v1 is deterministic, not model-based.** The schema already did the decomposition: `rule_text` → 1 BLACK_LETTER claim; each `analysis_steps[i]` → BLACK_LETTER; each `exam_traps[i]` → split on the "— wrong:" delimiter into the wrong-belief + the correction (the correction is the checkable BLACK_LETTER claim); each `distinctions[i]` → BLACK_LETTER (comparative); `example` → 1 APPLICATION claim; `memory_hook`/`visual_hook` → PEDAGOGY (non-blocking, not legally verified). Type overrides: rules with `authority_label` and no citations → COMMON_LAW. ~0.5 Sonnet-day including the trap-splitting regex and edge cases. |
| **Operational cost** | Zero (no model calls in v1). |
| **Failure modes** | Compound sentences hiding two claims in one (under-decomposition masks which half is wrong); trap-delimiter format drift breaking the splitter; mis-typing (an APPLICATION claim labeled BLACK_LETTER gets a too-weak gate). |
| **Testing** | Golden decomposition: hand-approve the claim lists for 3 rules (CP-001, CP-203, CP-204 — one clean, one trap-heavy, one common-law) once; the test asserts decomposition of those rules matches the golden output forever after. Claim-count sanity band (8–16/rule) flags outliers. |
| **Success measure** | 45/45 rules decompose within the sanity band; golden set matches; zero claims with empty `citation_keys` unless typed COMMON_LAW or PEDAGOGY. |

### S2 — Verification Orchestration (entailment)

| | |
|---|---|
| **Objective** | Every blocking canonical claim is judged SUPPORTED / CONTRADICTED / NOT_ADDRESSED by N independent verifiers against the *provided* authority text. |
| **Inputs** | S1 claims + S0 corpus texts. `ANTHROPIC_API_KEY` supplied at run time by the operator (the script never embeds or requires stored credentials; mock mode runs without any key, same pattern as `pipeline/enrich.py`). |
| **Outputs** | `pipeline/verdicts/{rule_id}.json`: per claim, per verifier: `{verdict, rationale, quote_span, model, prompt_version, ts}`. |
| **Dependencies** | S0, S1. |
| **Complexity** | **Medium** — the heart of the build. Orchestration loop + one carefully designed prompt + retry/parse hardening. v1 ensemble: **2 verifiers** = two different Claude models (e.g., a Haiku-class and a Sonnet-class) with distinct prompt framings. ~1 Sonnet-day. |
| **Operational cost** | 45 rules × ~9 blocking canonical claims × 2 verifiers ≈ **~800 narrow calls ≈ low single-digit dollars** per full batch at mid-tier pricing. Re-runs are cheap by design. |
| **Failure modes** | **Sycophantic SUPPORTED bias** (the #1 risk — verifiers agree with fluent claims); NOT_ADDRESSED underuse (verifier "helpfully" reasons beyond the provided text); quote_span fabrication; long authority texts diluting attention (FRCP 4 is big — pass the cited subsection plus immediate context, not the whole rule, with the full text available on a second pass if NOT_ADDRESSED). |
| **Testing** | **Planted errors are the test.** A fixture set of ~10 corrupted claims (wrong deadline numbers, inverted holdings, miscited sections) + ~10 known-good claims runs before every batch: measure catch rate on plants and false-alarm rate on good claims. Quote_span must literally appear in the source text (string check — fabricated spans fail mechanically). |
| **Success measure** | Plant catch ≥ 9/10, false alarms ≤ 1/10 on the fixture set; quote-span literal-match rate 100% on SUPPORTED verdicts. |

### S3 — Adversarial Challenge Framework

| | |
|---|---|
| **Objective** | A role-separated challenger attempts to break every claim that survived S2, with source-anchored objections only. |
| **Inputs** | S2-passed claims + corpus texts. |
| **Outputs** | `pipeline/challenges/{rule_id}.json`: `{claim_id, objection|NO_OBJECTION, contradicting_span, model, prompt_version}`. |
| **Dependencies** | S2. |
| **Complexity** | **Medium-low** — structurally the same loop as S2 with a different prompt and the asymmetry rules (objection must quote the contradicting span; NO-OBJECTION is valid). **v1 simplification: no AI judge.** Every objection routes directly to the human exception queue. At 45 rules the sustained-objection volume will be a handful of items, and human adjudication of the first batch's objections IS the calibration data the judge will eventually be tuned against. ~1 Sonnet-day including the planted-error harness integration. |
| **Operational cost** | ~400 calls/batch ≈ a dollar or two. |
| **Failure modes** | Challenger overfiring (objects to everything → exception queue floods → humans tune it out — the worst outcome, because it re-creates unreviewed approval with extra steps); underfiring (rubber stamp); objections citing spans out of context. |
| **Testing** | Same planted-error fixture, opposite metric: challenger must catch ≥ 8/10 plants that are seeded *past* S2 (simulating correlated-error leakage) while raising ≤ 2 objections on the 10 known-good claims. Overfire/underfire both fail the batch run. |
| **Success measure** | Plant catch and false-objection rates within band; exception-queue volume for the real batch lands in the predicted 5–15% range. |

### S4 — Confidence Scoring

| | |
|---|---|
| **Objective (full version)** | Composed numeric confidence per claim with claim-type ceilings. |
| **v1 verdict: DEFER the numbers.** | At 45 rules, a numeric score is overengineering (see Simplification Review below). v1 "scoring" is the **decision table**: unanimous SUPPORTED + NO-OBJECTION → `verified_auto`; any split / NOT_ADDRESSED / objection → `exception`; any CONTRADICTED with literal span → `rejected`. COMMON_LAW claims skip S2 and route straight to `exception` (one rule in the current corpus — building the convergence path for one rule is absurd). The decision table is ~50 lines inside S5. |
| **What gets built later** | Numeric composition + ceilings, when (a) batch volume makes graded prioritization of the exception queue useful, or (b) audit data exists to calibrate scores against. Building scores before calibration data exists produces precise-looking fiction. |
| **Failure modes (deferred version)** | Miscalibration; Goodharting. Both are why it waits for audit data. |
| **Success measure (v1)** | Every claim lands in exactly one of three statuses; zero claims unrouted. |

### S5 — Exception Routing + Batch Report

| | |
|---|---|
| **Objective** | Route claim outcomes to statuses, roll up to rule level, and produce the single artifact a human actually touches: the **batch report**. |
| **Inputs** | S2 verdicts, S3 challenges, decision table. |
| **Outputs** | (1) Updated rule JSON: `verification_status` ∈ {`verified_auto`, `exception`, `rejected`} + `verification_notes` (models, prompt versions, timestamps — full reproducibility). (2) `pipeline/reports/batch_{date}.md`: plant-calibration results up top, then exceptions with both sides' quotes side-by-side, then the audit sample (random 25% of verified_auto rules with their claims + supporting spans), then batch statistics. (3) A publish-guard assertion: the publishable set ⊆ verified set, enforced in code. |
| **Dependencies** | S2, S3. |
| **Complexity** | **Low.** Status mechanics + report templating. ~0.5 Sonnet-day. |
| **Operational cost** | Zero. |
| **Failure modes** | Status leakage (an exception rule slipping into a publish list) — prevented by the in-code guard, not by convention; report so verbose the auditor skims it — the report design rule is *one decision per screen* (adjudicate this exception; check this sample rule). |
| **Testing** | Unit tests on the decision table (every verdict combination → exactly one status); a synthetic batch with known statuses must produce a byte-predictable report. |
| **Success measure** | William can process the first real batch report — exceptions + 25% sample — in ≤ 3 hours, and every sign-off action maps to a recorded status change. |

---

## Minimum Viable Verification System (MVV)

**The smallest version that can validate the 45-rule CivPro corpus:**

> **S0-lazy + S1-deterministic + S2 (2 verifiers) + S3-lite (challenger, no judge) + S5 (decision table + batch report) — with the planted-error fixture as the system's own test harness.**

Concretely, in build order:
1. Fetch only the ~20 authorities the 45 rules actually cite (not all of FRCP/FRE). Half a day.
2. Deterministic claim-splitting from the existing schema fields. No model calls. Half a day.
3. Two-verifier entailment with literal quote-span enforcement. One day.
4. One challenger with asymmetric rules; objections go straight to the human queue. One day, including the fixture harness.
5. Decision table + batch report + publish guard. Half a day.

**Total: ~3.5 Sonnet-days, ~$5–10 of API spend per full batch run, zero new infrastructure** (file-based, stdlib, same patterns as the existing `pipeline/` and `tutor/` code). What it omits — numeric confidence, AI judge, cross-family ensembles, common-law convergence, exam-convention regression sets — is omitted because at 45 rules each one is either uncalibratable (no data yet) or amortized over too few items to matter. The MVV produces the calibration data that earns those components.

**The MVV is also the pilot-week-1 deliverable**: its first real batch run on the 45 CivPro rules, plus William's 25% sample + exception adjudication, replaces the per-rule A-review exactly as VERIFICATION-ARCHITECTURE §5 specified.

---

## Candid simplification review (what's overengineered for this stage)

| Architecture component | Verdict | Reasoning |
|---|---|---|
| **Numeric confidence scoring (S4)** | **Overengineered now — defer** | Scores need calibration data that doesn't exist; a 3-outcome decision table delivers the routing behavior. Building scores first produces precision theater. ~80/20 winner: decision table. |
| **AI judge (S3)** | **Overengineered now — defer** | Exists to handle objection *volume*. At 45 rules, objections are a handful, and human adjudication of them is itself the judge's future training/calibration data. Build when exceptions/batch > ~30. |
| **Cross-family ensembles (GPT/Gemini verifiers)** | **Defer, honestly flagged** | Real anti-correlation value, but operationally heavy (new API accounts, billing, parsers) for a 45-rule batch. The literal quote-span requirement + plants recover much of the protection. Revisit at subject #3 — and the deferral cost is real (correlated-error risk runs higher until then), so plants stay mandatory. |
| **S2-CL common-law convergence path** | **Overengineered now — defer** | Exactly **one** of 45 rules (CP-204) is common-law. Route it to the exception queue; a human reads one rule. Build the convergence path when Torts enters the pipeline and the count is ~dozens. |
| **EXAM_CONVENTION claim type + released-question regression set** | **Build soon, not now** | The risk is real (legally-right-MBE-wrong) but the dataset work (released questions, outline-note encoding) is its own task. v1: claims flagged convention-dependent route to exception. |
| **Authority re-fetch scheduler / hash-drift monitoring** | **Defer** | Rules amend on a years cadence. A manual re-fetch before each *subject* batch is sufficient until the corpus is large. |
| **Field-challenge button backend (S7)** | **Defer to pilot UI work** | Belongs with week-3 telemetry, not the verification build. |
| **S0 full-breadth corpus (all FRCP 1–86, FRE 101–1103)** | **Trim to lazy-fetch** | Fetch what's cited. The manifest check makes missing coverage loud. Full breadth arrives naturally as subjects do. |
| Everything else (S0-lazy, S1-deterministic, S2, S3-lite, S5) | **Right-sized** | Each maps 1:1 to an accepted principle and to a measurable test. |

Net: the architecture survives intact as the *destination*; roughly **40% of it is deliberately not built yet**, and the 60% that is built delivers, by honest estimate, **~85–90% of the verification benefit for this corpus** — because the deferred pieces mostly address scale (volume, breadth, score-ranked queues) rather than correctness of a 45-rule batch.

---

## Ordered implementation sequence for Sonnet

| # | Step | Classification | Notes |
|---|---|---|---|
| 1 | S0-lazy authority fetch + manifest + phrase assertions | **Must Build Now** | Everything grounds on this |
| 2 | S1 deterministic claim splitter + golden decomposition test | **Must Build Now** | Zero-cost, unblocks S2 |
| 3 | Planted-error fixture set (~10 corrupted + 10 known-good claims) | **Must Build Now** | Built *before* S2 so the verifier is tested from its first run |
| 4 | S2 two-verifier entailment + quote-span literal enforcement + mock mode | **Must Build Now** | The workhorse |
| 5 | S3-lite challenger (asymmetric prompt, objections → queue) | **Must Build Now** | Anti-correlated-error layer |
| 6 | S5 decision table + batch report + publish guard + unit tests | **Must Build Now** | The human interface; MVV complete here |
| 7 | First real batch run on the 45-rule CivPro corpus → William's sample + exceptions | **Must Build Now** | The deliverable; also the system's first calibration data |
| 8 | Error-feedback loop: rejection reasons appended to the drafting prompt | **Build Soon** | Cheap, compounds quality every batch |
| 9 | EXAM_CONVENTION dataset (outline notes + released questions) + claim handling | **Build Soon** | Closes the legally-right-MBE-wrong gap before subject #2 |
| 10 | Third verifier and/or first cross-family verifier | **Build Soon** | At subject #2–3, when correlated-error exposure compounds |
| 11 | AI judge for S3 objections | **Build Soon** | Trigger: exceptions/batch > ~30 |
| 12 | Numeric S4 confidence + ceilings, calibrated on accumulated audit data | **Defer** | Trigger: enough audit batches to calibrate against |
| 13 | S2-CL common-law convergence path | **Defer** | Trigger: Torts/Contracts enter the pipeline |
| 14 | Authority re-fetch scheduler + drift alerts | **Defer** | Manual per-subject re-fetch until then |
| 15 | Field-challenge backend (S7) wiring into the exception queue | **Defer** | Lands with pilot telemetry work, not here |
| 16 | Supabase upsert of verification statuses (Stage-5 of the content pipeline) | **Defer** | Deliberately unbuilt in sandbox; needs the production-write decision William owns |

Steps 1–7 are one continuous Sonnet engagement (~3.5–4 days). Steps 8–11 are individually small and independently schedulable. Steps 12–16 each have a written trigger, so "defer" means *conditioned*, not forgotten.
