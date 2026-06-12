# Visual MBE Prep — Project Control Documents
_Version 1.4 — Updated May 2026_
_System: Supabase System_

---

## DOCUMENT 1 — PROJECT SUMMARY

**Product:** Visual MBE Prep | **Domain:** visualmbeprep.com (Cloudflare Pages)
**Owner:** William Breck — retired trial lawyer, 40+ years, ABA Journal 1995

**What it is:** Self-paced digital course covering all 7 MBE subjects. Each rule has a visual image and memory hook. Students scan a card matrix, mark rules as Known or Study More, and drill down to full rule text, flowchart, exam traps, and AI tutor.

**Positioning:** $397 supplement for repeat bar takers. Visual memorization system starting from the student's NCBE score report.

**Current phase:** Live. Single unified app at visualmbeprep.com. Supabase-connected. 144 rules across 7 subjects.

**Design:** Parchment/warm background (#f7f4ef), Playfair Display serif, DM Sans body, DM Mono labels. Calm, psychologically supportive aesthetic for anxious bar takers.

**Stack:** Single `index.html` (self-contained HTML + CSS + JS) → Cloudflare Pages | Supabase REST (no SDK) | Anthropic API via `_worker.js` proxy

---

## DOCUMENT 2 — SOURCE FILE INDEX

### GitHub (source of truth)
Repo: https://github.com/WmBreck/visual-mbe-prep

| File | Purpose |
|---|---|
| `index.html` | **The entire app** — HTML + CSS + JS in one file. This is the live site. |
| `_worker.js` | Cloudflare Worker — AI tutor proxy only. No HTML injection. |
| `PROJECT_CONTROL.md` | This file |
| `DEPLOYMENT.md` | Deployment guide |
| `visual-mbe-demo.html` | Original static demo — kept for reference only, not served |
| `mbe_100_core_rules.rtf` | Original source rule database — keep, do not delete |
| `content/` | Rule images folder (CP-001.png through CP-008.png live) |
| `data/` | Source data files |
| `python_scripts/` | Utility scripts |

### Deleted files (consolidated into index.html)
- `style.css` — removed
- `app.js` — removed
- `wrangler.jsonc` — removed
- `.assetsignore` — removed

### Supabase (authoritative for all rule content)
Project: MBE_Prep_Course | ID: lerykbtutzwnrjongwvz | Region: East US Ohio

### Cloudflare
- Pages project: `visual-mbe-prep` (the only one — `falling-night-8a04` deleted)
- Domain: `visualmbeprep.com` → `visual-mbe-prep` Pages project
- Worker: `_worker.js` handles `/api/ai-tutor` proxy only
- Env var required: `ANTHROPIC_API_KEY` (for AI tutor)

### Credentials in code (public keys — safe to hardcode)
- `SUPABASE_URL` hardcoded in `index.html`
- `SUPABASE_ANON_KEY` hardcoded in `index.html` (anon/public key, safe)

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

### Session handoff

```
Project: Visual MBE Prep
Domain: visualmbeprep.com | GitHub: github.com/WmBreck/visual-mbe-prep
Supabase ID: lerykbtutzwnrjongwvz | Region: East US Ohio
Control doc: PROJECT_CONTROL.md in repo root (v1.4)

Architecture: Single index.html (HTML+CSS+JS). No separate style.css or app.js.
_worker.js handles /api/ai-tutor proxy only.
Supabase anon key hardcoded in index.html (public key, intentional).
ANTHROPIC_API_KEY in Cloudflare Pages env vars.
GITHUB_TOKEN in Supabase project_secrets (RLS locked).

DB: 144 rules, 7 subjects, all content complete, all editorial_status=draft.
Images: 8 CivPro images live (CP-001–CP-008). 136 pending Ideogram generation.
Cloudflare: One Pages project (visual-mbe-prep). falling-night-8a04 deleted.

Current priority: [FILL IN BEFORE PASTING]
```

### Maintenance rules
- Update Decision Log when any significant choice is made
- Update Migration History when any migration runs
- Update Task Checklist at end of each session
- Never embed large code blocks here — reference files instead
- index.html is the single source of truth for all front-end code
