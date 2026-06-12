# Project Simplification Review — Pass 2 (2026-06-12)

_Requested: a ruthless review. Delivered accordingly. Each item: what, why it's a problem, recommendation. Nothing here deletes historical work — quarantine and freeze, don't destroy._

## 1. The 3,029-row master list is being treated as a completion target. It shouldn't be.
**Finding:** `data/ncbe_rules_master_rule_list.tsv` has 3,029 rows, 26 enrichment columns, and **2 rows** with any enrichment content. At a realistic sustained pace (pipeline drafting + human review ≈ 20 rules/week of true throughput), full enrichment is a ~3-year project.
**Problem:** A 0.07%-complete artifact with 26 empty columns per row creates the permanent feeling of being 99.93% behind, and tempts every planning session into "how do we fill the spreadsheet" instead of "what do students need."
**Recommendation:** Reclassify it as `data/taxonomy/` — a reference index of the legal universe. The unit of work becomes the **curated Supabase rule set** (~144 now, ~250 at full coverage). Master-list rows get pulled in on demand. The 24 never-used columns (Audio Script Long, Video Script Notes, etc.) stay empty without guilt.

## 2. Duplicate content directories — `content/civilprocedure/` vs `content/civpro/`
**Finding:** Two CivPro directories. `civilprocedure/` has 20 files that are pure empty templates (headers, no content). `civpro/` has 123 files of which **113 are stubs** (~25 lines, empty sections) and ~10 are genuinely complete.
**Problem:** Duplicate IDs (`cp_001_complete_diversity_at_filing.md` exists in both with different formats), and 133 files that look like content but aren't — any future ingestion or retrieval step will eat garbage.
**Recommendation (done on this branch):** Move both into `content/_archive/` untouched. The 10 complete civpro files move to `content/civpro/` as the only live markdown content. Live truth remains Supabase; markdown is a working format for the pipeline, not a parallel store.

## 3. Two products, one team, zero users
**Finding:** Visual MBE Prep and Core Legal Rules share the repo, the docs, the decision log, and William's attention. Core Legal Rules has a homepage, a domain, and no audience mechanism.
**Problem:** Every architecture conversation pays a "shared platform" tax (scope metadata, product-surfacing columns, dual design considerations) before a single user exists for either product.
**Recommendation:** Freeze Core Legal Rules explicitly (a one-line banner on its homepage is fine). Keep the shared-DB *data model* — it costs nothing — but stop doing product-scope work (`product_scope` columns, dual-surfacing logic) until Visual MBE Prep has paying users. The May-30 scope-metadata migration is premature future-proofing; don't apply it.

## 4. Verification architecture ahead of verification practice
**Finding:** Seven-table schema with `authority_sources`, `text_hash`, `verification_confidence`, `source_status`, staged verification states — and 0 of 144 rules verified, `authority_sources` unpopulated.
**Problem:** Not harmful (the columns are cheap), but the *plans built on it* are. "Run verification passes" is blocked on populating a sources table that's blocked on an ingestion design. Three layers of machinery for what is, at 144 rules, an afternoon of a lawyer reading rules against the FRCP.
**Recommendation:** For the MVP: William's review **is** verification for the curated set. Set `verification_status='verified'` on his sign-off with a note `method=human_review`. Populate `authority_sources` lazily — FRCP and FRE only (≈90 canonical URLs, scriptable in an hour) — and let the fancy hash-checking machinery wait until AI verification is actually being run at scale (Stage 1, long-term plan).

## 5. The agent-process layer is heavier than the product
**Finding:** `AGENTS.md` (9KB), `PROJECT_CONTROL.md` (19KB), six `project-control/` files, a change-log Supabase table with its own migrations, GitHub Actions sync scripts, plus `PROJECT_CHANGE_LOG.md` and `Project_Map.md` at root. Recent agent reports are predominantly about maintaining the process (PR mergeability, conflict resolution in control files, defensive migration guards for the change-log table).
**Problem:** Process documents were consuming agent passes that should produce product. A Supabase table *for the project changelog* with defensive PL/pgSQL migration guards is pure meta-work.
**Recommendation:** Keep `AGENTS.md` + `project-control/CURRENT_STATE.md` + `AGENT_REPORTS.md` (genuinely useful durable memory). Fold the rest into them over time. Drop the change-log-in-Supabase concept; git history + CHANGE_LOG.md is enough. Delete the codex-sync workflow files if Codex isn't actively used (they reference a sync pattern with no current consumer).

## 6. Root-directory sprawl
**Finding:** `mbe_100_core_rules.rtf` (140KB source doc), a 700KB PDF research article, `test_claude.py` (a 10-line API smoke test), `visual-mbe-demo.html` (57KB reference demo), `legacy-homepage/`, stray `github_*` workflow files not in `.github/`.
**Recommendation (done on this branch):** `docs/reference/` for the PDF + RTF + demo HTML; delete nothing. The `github_*` files are inert where they are (GitHub only reads `.github/workflows/`) — archive them too.

## 7. Quiz generation happens live in the browser via the tutor endpoint
**Finding:** `_worker.js` supports a `quiz_mode` that passes a client-supplied system prompt straight through to the API.
**Problems:** (a) live-generated MBE questions are unreviewable — a hallucinated "correct" answer teaches a stressed applicant wrong law; (b) a client-controlled system prompt is an open proxy to the Anthropic API — anyone can use the endpoint as a free general-purpose LLM.
**Recommendation:** Pre-generate the question bank through the pipeline (reviewed once, trusted forever) and serve from Supabase. Remove client-supplied system prompts from the worker entirely (tutor v1 in `tutor/` does this).

## 8. What is *right*-sized (keep, don't touch)
- Static HTML + Cloudflare Pages + Supabase: correct for this stage. No framework migration.
- The 144-rule curated set as the live content unit.
- The card/flip recognition UX and the calm visual design.
- Markdown-as-pipeline-format with Supabase as runtime truth.
- The instinct toward bounded AI — the architecture in `tutor/` makes it concrete.

## Net effect
The project doesn't have a software problem or an architecture problem. It has a **focus problem** (two products, a 3,029-row guilt machine, heavy process) and a **content-throughput problem** (solved by pipeline + the review-checklist workflow, see `pipeline/PIPELINE.md`). The simplifications above remove the focus problem; the pipeline addresses throughput.
