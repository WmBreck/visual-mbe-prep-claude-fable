# Core Legal System — Project Control Documents
_Version 1.5 — Updated May 30, 2026_
_System: Shared legal-rules platform + public product interfaces_

---

## DOCUMENT 1 — PROJECT SUMMARY

**Repository:** WmBreck/visual-mbe-prep
**Owner:** William Breck — retired trial lawyer, 40+ years, ABA Journal 1995

### System layers

1. **Shared Rules Database / Core Legal Rules Database Layer**
   - Platform infrastructure for legal-rule content, authority metadata, citations, verification state, rule relationships, future embeddings, and future AI retrieval.
   - This layer is not the Core Legal Rules website.
   - Legal-content data should be treated as shared platform data unless explicitly scoped to one product.

2. **Visual MBE Prep**
   - Domain: visualmbeprep.com
   - Audience: bar applicants and MBE students.
   - Purpose: visual learning, issue recognition, memory reinforcement, and MBE preparation.
   - Orientation: learning/recognition/memory first; AI support is optional and must not invent doctrine.

3. **Core Legal Rules**
   - Domain: corelegalrules.com
   - Audience: legal learners, lawyers, researchers, and future legal-reference users.
   - Purpose: authority-centered legal rule browsing, source-linked review, and future AI-assisted legal-rule retrieval.
   - Orientation: cautious, source-linked, reference-first; not legal advice and not a jurisdiction-specific encyclopedia.

**Current public architecture:** Static product pages served by Cloudflare Pages. `_worker.js` preserves POST `/api/ai-tutor` and internally rewrites `visualmbeprep.com/` to the Visual MBE Prep product entry page without changing the visible browser URL.

**Current data posture:** Supabase is the documented authoritative store for the live 144-rule Visual MBE Prep content. The broader normalized rule-ingestion work remains separate from this public branch unless explicitly merged.

**Design baseline:** Parchment/warm background (#f7f4ef), Playfair Display serif, DM Sans body, DM Mono labels. Public product interfaces should remain calm, scholarly, mobile-responsive, and low-noise.

---

## DOCUMENT 2 — SOURCE FILE INDEX

### GitHub (source of truth)
Repo: https://github.com/WmBreck/visual-mbe-prep

| File | Purpose |
|---|---|
| `index.html` | Core Legal Rules public homepage at `corelegalrules.com/` and root static fallback. |
| `rules/` | Static Core Legal Rules prototype navigation. |
| `visual-mbe-prep/index.html` | Visual MBE Prep subject-selection landing page. |
| `visual-mbe-prep/civil-procedure/index.html` | Current Visual MBE Prep Civil Procedure card experience. |
| `_worker.js` | Cloudflare Pages Worker — AI tutor proxy and hostname-aware Visual MBE Prep root rewrite. |
| `PROJECT_CONTROL.md` | This file |
| `DEPLOYMENT.md` | Deployment guide |
| `visual-mbe-demo.html` | Original static demo — kept for reference only, not served |
| `mbe_100_core_rules.rtf` | Original source rule database — keep, do not delete |
| `content/` | Rule images folder (CP-001.png through CP-008.png live) |
| `data/` | Source data files |
| `python_scripts/` | Utility scripts |

### Historical consolidation notes
- Earlier versions used separate `style.css` / `app.js` files and a single Visual MBE Prep root app.
- Current public pages are static HTML entry points plus `_worker.js`.
- Do not assume `index.html` is the Visual MBE Prep app; it is now the Core Legal Rules public homepage on the shared Pages project.

### Supabase (authoritative for all rule content)
Project: MBE_Prep_Course | ID: lerykbtutzwnrjongwvz | Region: East US Ohio

### Cloudflare
- Pages project: `visual-mbe-prep` (the only one — `falling-night-8a04` deleted)
- Domains: `visualmbeprep.com` and `corelegalrules.com` are served by the shared Pages project
- Worker: `_worker.js` handles `/api/ai-tutor` and the Visual MBE Prep hostname-aware root rewrite
- Env var required: `ANTHROPIC_API_KEY` (for AI tutor)

### Credentials in code (public keys — safe to hardcode)
- Historical Visual MBE Prep public pages used direct Supabase REST with an anon/public key.
- Do not add service-role keys or private credentials to client code.

### Project secrets (server-side only)
- `ANTHROPIC_API_KEY` — set in Cloudflare Pages env vars
- `GITHUB_TOKEN` — stored in Supabase `project_secrets` table (RLS locked)

---

## DOCUMENT 3 — RULE DATABASE MAP

### Verified content (queried May 2026)

| Subject | Clusters | Rules | Content | Citations | Images |
|---|---|---|---|---|---|
| Civil Procedure | 11 | 40 | 40 ✓ | 40 ✓ | 8 live (CP-001–008) |
| Evidence | 6 | 26 | 26 ✓ | 26 ✓ | 0 pending |
| Contracts | 6 | 17 | 17 ✓ | 17 ✓ | 0 pending |
| Torts | 6 | 15 | 15 ✓ | 15 ✓ | 0 pending |
| Constitutional Law | 6 | 16 | 16 ✓ | 16 ✓ | 0 pending |
| Real Property | 6 | 14 | 14 ✓ | 14 ✓ | 0 pending |
| Criminal Law & Procedure | 6 | 16 | 16 ✓ | 16 ✓ | 0 pending |
| **Total** | **47** | **144** | **144** | **144** | **8** |

### Image convention
- Card image: `{IMG_BASE}{rule_id}.png` e.g. `CP-001.png`
- Detail infographic: `{IMG_BASE}{rule_id}-detail.png` e.g. `CP-001-detail.png`
- IMG_BASE: `https://raw.githubusercontent.com/WmBreck/visual-mbe-prep/main/content/Rule%20Images/`
- Fallback: subject emoji shown if image 404s

### Verified schema (actual columns)

| Table | Key columns |
|---|---|
| subjects | id, name, display_order |
| clusters | id, subject_id, name, display_order |
| rules | id, subject_id, cluster_id, short_name, rule_text, memory_hook, flowchart, display_order, display_authority, authority_type, rule_type, parent_rule_id, access_tier, editorial_status, verification_status, verification_confidence, verification_notes, verified_at |
| rule_content | id, rule_id, analysis_steps (jsonb), exam_traps (jsonb), wrong_answer_patterns (jsonb), editorial_status |
| rule_images | id, rule_id, cartoon_url, detail_url, cartoon_prompt, cartoon_status |
| rule_citations | id, rule_id, citation_text, citation_url, is_primary, authority_source_id |
| authority_sources | id, source_type, short_name, canonical_url, source_text, text_hash, retrieved_at, last_checked_at, source_status |

### Editorial status — current state
All 144 rules: `editorial_status = 'draft'`, `verification_status = 'unverified'`
All content AI-generated. William's review required before setting to 'reviewed' or 'published'.

### Product-scope metadata

Rules should be scoped for product surfacing without duplicating legal content.
The least disruptive approach is a `rules.product_scope text[]` column with a
safe default of `{'visualmbeprep','corelegalrules'}` for existing content.

Planned values:
- `visualmbeprep`
- `corelegalrules`

Interpretation:
- `{'visualmbeprep'}`: Visual MBE Prep only.
- `{'corelegalrules'}`: Core Legal Rules only.
- `{'visualmbeprep','corelegalrules'}`: shared/both.

This field controls product surfacing only. It must not change authority,
editorial, or verification status.

### Authority-source workflow

The intended authority chain is:

`rules.authority_type`
→ `rules.display_authority`
→ `rule_citations.citation_text` / `rule_citations.citation_url`
→ `rule_citations.authority_source_id`
→ `authority_sources`

Future ingestion rule:
- New legal rules should link citations to `authority_sources` where possible.
- Canonical authority is preferred for FRCP, FRE, U.S. Code, Constitution, and other official sources.
- Wex/Cornell or similar sources may be used as explanatory references, not canonical proof of black-letter rule text.
- Common-law subjects may require Restatement, majority-rule, or placeholder treatment and must not be falsely represented as having one canonical statutory text.
- Legacy unlinked `citation_url` values are acceptable, but the long-term standard is `authority_source_id` linkage.
- Unverified content must not be represented as final, authoritative, or approved.

### Authority metadata audit note — 2026-05-30

Repo inspection found the master Evidence TSV rows marked as `Federal Rules of
Evidence` / `FRE`; no Evidence row mapped to FRCP was confirmed in the checked
source files. No authority metadata correction was made in this pass.

---

## DOCUMENT 4 — DECISION LOG

| Date | Decision | Rationale |
|---|---|---|
| May 2026 | Single index.html architecture | Eliminates versioning confusion; easier to maintain |
| May 2026 | Demo design system adopted as canonical | Demo had correct aesthetic; building from scratch caused drift |
| May 2026 | Supabase anon key hardcoded in index.html | It's a public key by design; removes Worker complexity |
| May 2026 | _worker.js handles AI proxy only | Simpler; no HTML interception needed |
| May 2026 | falling-night-8a04 Cloudflare project deleted | Eliminated competing deployment causing domain confusion |
| May 2026 | visualmbeprep.com → visual-mbe-prep Pages project | Single source of truth for domain |
| May 2026 | Image fallback via onerror handler | Shows emoji if Ideogram image not yet generated |
| May 2026 | "Know It" / "Study More" button language | Forward-looking; reduces grading anxiety |
| May 2026 | "Watch For" / "Common Mistakes" section labels | Reduces exam anxiety vs "Exam Traps" / "Wrong Answers" |
| May 2026 | Parchment background #f7f4ef, Playfair Display serif | Calm, warm, readable for long study sessions |
| May 2026 | Dedup rule_content (Real Property, Criminal Law) | 28→14, 32→16 |
| May 2026 | Added 7 missing CivPro citations (CP-014–CP-020) | Gap was 7, not 3 as noted in original handoff |
| May 2026 | Added rule_type, parent_rule_id, access_tier | Hierarchy + paywall control |
| May 2026 | Added editorial_status + verification_status | Separate tracks for pedagogical and doctrinal review |
| May 2026 | Added authority_sources table | Deduped source storage; enables AI verification |
| May 2026 | GITHUB_TOKEN stored in Supabase project_secrets | Never in chat, never in repo |
| May 30, 2026 | Distinguished shared rules database from product websites | Prevents Visual MBE Prep UI decisions and Core Legal Rules reference decisions from being confused with shared legal-content architecture |
| May 30, 2026 | Product surfacing should use lightweight rule-level scope metadata | Allows shared rules to appear in Visual MBE Prep, Core Legal Rules, or both without duplicating doctrine |
| May 30, 2026 | Project changelog taxonomy expanded | Enables shared-platform, product-only, deployment, documentation, and authority-metadata changes to be classified separately |

---

## DOCUMENT 5 — TASK CHECKLIST

### IMMEDIATE

- [ ] Verify visualmbeprep.com loads correctly after domain propagation
- [ ] Click through all 7 subjects and confirm clusters load
- [ ] Click a rule card and confirm drill-down opens with content
- [ ] Test AI tutor (requires ANTHROPIC_API_KEY in Cloudflare env vars)
- [ ] Confirm CP-001 through CP-008 show real images
- [ ] Locate and back up original source database (mbe_100_core_rules.rtf is in repo ✓)

### LEGAL / COMPLIANCE — required before launch

- [ ] **User agreement / Terms of Service** — required before charging money
  - Must include: AI disclaimer and limitation of liability
  - Must include: User waiver of reliance on AI responses without independent verification
  - Must include: Indemnification clause — user agrees to hold harmless and indemnify Visual MBE Prep for any damages arising from reliance on AI-generated content
  - Must include: No attorney-client relationship disclaimer
  - Must include: No guarantee of bar passage
  - Must include: Intellectual property ownership of all course content
  - Recommended: Clickwrap agreement (user must affirmatively check a box) rather than browsewrap (terms linked in footer) — clickwrap is more defensible
  - Implementation: Show on first visit / account creation; require checkbox before accessing paid content; store acceptance timestamp in user_progress or users table
  - ⚠️ Have a licensed attorney review before launch — William can draft but should have outside counsel review given the AI liability exposure

- [ ] **Privacy Policy** — required by law (CCPA, etc.) once collecting user data
  - What data is collected (email, progress, payment info)
  - How it is used and stored
  - Third-party services: Supabase, Anthropic, Stripe (future)

- [ ] **AI-specific liability language in UI**
  - Current: disclaimer in AI tutor panel ✓
  - Needed: persistent footer note on all pages
  - Needed: explicit disclaimer on study sheet near AI trigger button

### UPCOMING — content and editorial

- [ ] William reviews CivPro rules (40 rules) → set editorial_status = 'reviewed'
- [ ] Generate Ideogram images for remaining 136 rules using cartoon_prompt field
- [ ] Upload images to `content/Rule Images/` in GitHub repo
- [ ] Populate authority_sources table (FRCP + FRE first — 44 rows)
- [ ] Run first verification pass on CivPro FRCP rules
- [ ] Set up Teachable Early Access page ($197, first 50 students)
- [ ] Publish first YouTube video

### UPCOMING — product features

- [ ] Score-report intake (PDF upload → Claude reads percentiles → custom study path)
- [ ] User auth + server-side progress (currently localStorage only)
- [ ] React/Vite migration — after live site is stable and validated
- [ ] Native mobile app — after $3K/month revenue milestone

### BLOCKED / WAITING

- [ ] Access tier enforcement (free vs paid) — blocked on auth + paywall strategy
- [ ] rule_relationships table — blocked on rules that need cross-linking
- [ ] Verification passes — blocked on authority_sources population

### UNCERTAIN

- [ ] Which rules should be reclassified first (exception, sub_rule, element)?
- [ ] Paywall boundary — which rules stay free vs paid?

---

## DOCUMENT 6 — RETRIEVAL STRATEGY

### Standard audit queries

```sql
-- Content completeness
SELECT s.name, COUNT(DISTINCT r.id) as rules,
  COUNT(DISTINCT rc.rule_id) as has_content,
  COUNT(DISTINCT rci.rule_id) as has_citation
FROM subjects s
LEFT JOIN rules r ON r.subject_id = s.id
LEFT JOIN rule_content rc ON rc.rule_id = r.id
LEFT JOIN rule_citations rci ON rci.rule_id = r.id
GROUP BY s.name, s.display_order ORDER BY s.display_order;

-- Editorial status
SELECT editorial_status, COUNT(*) FROM rules GROUP BY editorial_status;

-- Verification status
SELECT verification_status, COUNT(*) FROM rules GROUP BY verification_status;

-- Citations without authority_source_id
SELECT rule_id, citation_text FROM rule_citations WHERE authority_source_id IS NULL LIMIT 20;

-- Rules unverified
SELECT id, short_name, authority_type FROM rules WHERE verification_status = 'unverified' ORDER BY subject_id, display_order;

-- Product scope review
SELECT product_scope, COUNT(*) FROM rules GROUP BY product_scope ORDER BY COUNT(*) DESC;

-- Evidence authority mismatch check
SELECT r.id, r.short_name, r.authority_type, r.display_authority
FROM rules r
JOIN subjects s ON s.id = r.subject_id
WHERE lower(s.name) = 'evidence'
  AND lower(coalesce(r.authority_type, '')) IN ('frcp', 'federal rules of civil procedure');

-- Authority source linkage progress
SELECT
  COUNT(*) FILTER (WHERE authority_source_id IS NULL) AS unlinked_citations,
  COUNT(*) FILTER (WHERE authority_source_id IS NOT NULL) AS linked_citations
FROM rule_citations;
```

### Migration history

| Date | Migration | What it did |
|---|---|---|
| May 2026 | dedup_rule_content | Real Property 28→14, Criminal Law 32→16 |
| May 2026 | add_missing_civpro_citations | 7 missing CivPro citations added |
| May 2026 | add_rule_classification_and_access_tier | rule_type, parent_rule_id, access_tier |
| May 2026 | add_editorial_status_and_expand_rule_type | editorial_status on rules + rule_content; factor, procedural_step added |
| May 2026 | add_authority_sources_and_verification | authority_sources table; verification columns on rules |
| May 2026 | secure_project_secrets_rls | RLS enabled on project_secrets table |
| May 30, 2026 | architecture_scope_metadata | Adds guarded product-scope metadata and project-change-log taxonomy columns where target tables exist |

### Project change-log taxonomy

Use these fields for new `project_change_log` entries when available:

- `system_scope`: one of `shared_rules_database`, `visual_mbe_prep_product`, `core_legal_rules_product`, `repository_infrastructure`, `deployment`, `documentation`.
- `affected_products`: text array using `visualmbeprep`, `corelegalrules`, or both.
- `affected_layer`: text array using concepts such as `schema`, `legal_content`, `authority_metadata`, `verification_workflow`, `frontend_ui`, `deployment`, `documentation`, `agent_instructions`.
- `public_ui_changed`: boolean; set false for documentation/schema-only stabilization.
- `project_name`: should identify the repository/system, normally `Core Legal System`; use `affected_products` for product reach instead of overloading this field.

If those columns are not yet applied in Supabase, use the same values in
`tags`, `summary`, and `details`/`risks` text until the migration is applied.

### Recommended changelog entry for this pass

- Date: 2026-05-30
- Change title: Shared rules architecture stabilization
- System scope: shared_rules_database / repository_infrastructure
- Affected products: visualmbeprep, corelegalrules
- Affected layer: documentation, schema, authority_metadata
- Purpose: Clarify shared platform identity, separate product boundaries, add product-scope metadata path, and formalize change-log taxonomy.
- Public UI behavior changed: false
- Rollback notes: revert documentation edits and the guarded `20260530_architecture_scope_metadata.sql` migration.

### Session handoff

```
Project: Core Legal System / Visual MBE Prep / Core Legal Rules
Domains: visualmbeprep.com, corelegalrules.com | GitHub: github.com/WmBreck/visual-mbe-prep
Supabase ID: lerykbtutzwnrjongwvz | Region: East US Ohio
Control doc: PROJECT_CONTROL.md in repo root (v1.5)

Architecture: Cloudflare Pages serves multiple static product entry points.
index.html is the Core Legal Rules homepage.
visual-mbe-prep/index.html is the Visual MBE Prep subject-selection page.
visual-mbe-prep/civil-procedure/index.html is the current VMBEP Civil Procedure card experience.
_worker.js handles /api/ai-tutor and internally rewrites visualmbeprep.com/ to /visual-mbe-prep/.
ANTHROPIC_API_KEY in Cloudflare Pages env vars.
GITHUB_TOKEN in Supabase project_secrets (RLS locked).

Shared DB: 144 documented live rules, 7 subjects, all content complete, all editorial_status=draft.
Core Legal Rules website is not the same thing as the shared rules database.
Images: 8 CivPro images live (CP-001–CP-008). 136 pending Ideogram generation.
Cloudflare: one Pages project currently serves both public product domains.

Current priority: [FILL IN BEFORE PASTING]
```

### Maintenance rules
- Update Decision Log when any significant choice is made
- Update Migration History when any migration runs
- Update Task Checklist at end of each session
- Never embed large code blocks here — reference files instead
- index.html is the single source of truth for all front-end code
