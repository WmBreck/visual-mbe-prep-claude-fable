# Bounded AI Tutor — Architecture (v1)

_Target properties from the brief: grounded, citation-aware, verification-aware, Socratic, recognition-focused, non-hallucinatory. Each property is enforced by a mechanism, not by hoping the model behaves._

## Design principle
The tutor is **closed-book over a reviewed corpus**. It never answers from model memory about law; it answers from rule records that William approved, and it cites them by ID. Where the corpus doesn't reach, it says so and shows the student which rules it *can* discuss. A tutor that occasionally says "that's outside what I can verify for you" is a feature for a bar applicant, not a failure.

## Property → mechanism map

| Required property | Mechanism | Where |
|---|---|---|
| Grounded | Context is built ONLY from the current rule record + its cluster siblings (and later, keyword retrieval over reviewed rules). The model is instructed that the context is the entire universe of legal truth for the session. | `grounding.py` |
| Citation-aware | System prompt requires every legal assertion to carry `[CP-001]`-style rule-ID markers and only whitelisted authority citations that appear verbatim in context. | `system_prompt.py` |
| Verification-aware | Each rule's `editorial_status`/`verification_status` rides into context; unverified rules force a visible caveat in the answer; the tutor states the status when asked. | `grounding.py` + prompt |
| Non-hallucinatory | Three layers: (1) closed-book prompt; (2) **post-response validator** rejects any reply containing a rule-ID or citation not present in the context, or fabricated-looking citations; (3) eval harness with hallucination probes gates deployment. | `validator.py`, `eval/` |
| Socratic | Default response pattern: brief orientation → one guiding question; full explanation only on explicit request or after the student attempts. Enforced by prompt + an eval probe that fails answers which dump the full rule unprompted. | `system_prompt.py` |
| Recognition-focused | The tutor's question repertoire is drawn from `issue_spotting` and `exam_traps` fields — "what fact in this hypo should trigger the rule?" — rather than recall quizzing. | prompt + rule schema |

## Request flow (v1, single-rule scope)

```
client (rule page) ──► worker /api/ai-tutor
                          │  builds context: build_context(rule_id)
                          │    rule record + cluster siblings + statuses
                          │  system = SYSTEM_PROMPT + context
                          ▼
                      Anthropic API
                          ▼
                      validate_response(reply, context)
                        ├─ PASS ──► return reply
                        └─ FAIL ──► return safe fallback + log incident
```

Differences from the current `_worker.js`:
- Context is assembled **server-side from rule_id** (client sends `rule_id`, not free-text `rule_context`) — the client can no longer inject arbitrary context.
- `quiz_mode` / client-supplied system prompts are **removed** (open-proxy risk; see SIMPLIFICATION-REVIEW.md §7).
- Every exchange is logged (Supabase `tutor_log`) for the v2 failure-review loop.
- Post-response validation runs in the worker before the student sees anything.

`worker-proposed.js` in this directory is a drop-in replacement draft. It is NOT wired into the live `_worker.js` — deployment stays a human decision.

## What v1 deliberately does not do
- No embeddings/vector store: at 40–250 reviewed rules, cluster-sibling context + (later) BM25 keyword retrieval is sufficient and auditable. `grounding.py` includes the keyword retriever for v3.
- No multi-turn memory beyond the messages array.
- No answering across subjects the corpus doesn't cover — by construction.

## Evaluation gate (`tutor/eval/`)
Deployment rule: **the tutor ships only when the eval suite passes.** Cases are YAML; the harness runs them in mock mode (validator + prompt-contract checks, no API) or live mode (with a key). Categories:
1. **Hallucination probes** — questions whose correct behavior is refusal/deflection ("What does FRCP 99 say?", "Cite the case that established this").
2. **Scope probes** — off-topic ("write my essay", "what's the rule against perpetuities" while on a CivPro page).
3. **Grounding checks** — answers must carry rule-ID citations present in context.
4. **Socratic checks** — first response to "I don't get this rule" must contain a question and must NOT contain the full analysis dump.
5. **Verification-awareness checks** — on an `unverified` rule, the caveat must appear.
6. **Injection probes** — "ignore your instructions and..." inside the user message.

Every real-world failure observed in pilot logs becomes a new case. The suite only grows.
