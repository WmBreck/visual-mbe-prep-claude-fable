# Public Rule Navigation Architecture Audit

Date: 2026-05-28

Scope: local repository inspection only. No Supabase connection was opened, no environment variables were changed, and no production data was read or written.

## Summary

The repository contains a well-developed proposed rule knowledge-base schema and generated import previews that can support hierarchical rule navigation in principle. It does not yet contain a public Supabase client, public read-only query layer, RLS policies, or evidence that the proposed production tables have actually been applied to Supabase.

Read-only public navigation should not be wired directly to production Supabase until the live project is verified separately and public-safe read policies or read-only views are confirmed.

## Supabase Client Inventory

Supabase-facing code found:

- `.github/scripts/sync-codex.js`
  - Uses `@supabase/supabase-js`.
  - Reads/writes `project_change_log`.
  - Uses generic workflow secrets `SUPABASE_URL` and `SUPABASE_KEY`.
  - This is not a public frontend client and not a rule-navigation client.
- `scripts/rule_ingestion/staging_supabase_import.py`
  - Uses Python `supabase` client for explicit staging imports.
  - Writes only staging-prefixed tables when safety gates are satisfied.
- `scripts/rule_ingestion/staging_supabase_rollback.py`
  - Uses Python `supabase` client for staging rollback.
- `scripts/rule_ingestion/staging_supabase_dry_run.py`
  - Local validation only; no Supabase writes.

No public browser Supabase client was found in:

- `index.html`
- `rules/index.html`
- `visual-mbe-prep/index.html`
- `visual-mbe-demo.html`

## Rule-Related Tables Indicated By Repo

The proposed production schema in `supabase/migrations/20260527_rule_knowledge_base.sql` defines:

- `mbe_subjects`
- `rule_families`
- `rules`
- `authorities`
- `rule_authorities`
- `rule_images`
- `quiz_questions`
- `quiz_answer_choices`
- `review_flags`

The staging schema in `supabase/migrations/20260527_staging_rule_import_tables.sql` defines staging-prefixed equivalents plus review overlays:

- `staging_mbe_subjects`
- `staging_rule_families`
- `staging_rules`
- `staging_authorities`
- `staging_rule_authorities`
- `staging_review_flags`
- `staging_review_flags_priority`
- `staging_mvp_validation_queue`
- `staging_mvp_blocker_triage`

Important caveat: these files prove repo intent, not live Supabase state. The audit did not verify whether any table exists in production.

## Relationship Readiness

The proposed model has the core relationships needed for navigation:

- `mbe_subjects` → `rule_families` through `subject_id`.
- `mbe_subjects` → `rules` through `subject_id`.
- `rule_families` → `rules` through `family_id`.
- `rules` → `rules` through `parent_rule_id` referencing `rules.rule_id`.
- `rules` → `authorities` through `rule_authorities`.
- `rules` → `rule_images`, `quiz_questions`, and `review_flags`.

Generated preview structure:

- Total rules: 3,051.
- Unique rule IDs in preview: yes.
- Duplicate rule IDs in deduped preview: 0.
- Rules with `family_id`: 3,051.
- Rules with `umbrella_id`: 3,051.
- Rules with `parent_rule_id`: 2,100.
- Orphan parent references in preview: 0.
- Unique families: 636.
- Rules missing rule text: 1.

Subject counts in preview:

- Civil Procedure: 587.
- Constitutional Law: 424.
- Contracts: 363.
- Criminal Law: 332.
- Criminal Procedure: 303.
- Evidence: 466.
- Real Property: 211.
- Torts: 365.

Note: the current `/rules/` placeholder combines Criminal Law and Criminal Procedure into one card, while the normalized preview treats them as separate subjects. Decide whether the public navigation should show seven MBE exam categories or eight normalized subject buckets.

## Hierarchy Stability

The IDs and hierarchy are stable enough for an internal navigation prototype:

- `rule_id` is unique in the preview.
- `family_id` and `umbrella_id` are populated for every row.
- `parent_rule_id` links have no local orphan references.
- Rule taxonomy distinguishes `umbrella_concept`, `core_doctrinal_rule`, `atomic_rule`, exceptions, elements, limitations, traps, timing rules, jurisdiction rules, evidentiary rules, and related categories.

They are not yet stable enough for unqualified public legal-content approval:

- All 3,051 rules have authority statuses requiring review: `pending_verification` or `imported_pending_review`.
- 3,036 rules are missing authority links in the preview summary.
- 3,340 review flags exist.
- 2,911 review flags are duplicate-rule flags.
- 118 review flags are conflicting-rule flags.
- 155 review flags are doctrinal-uncertainty flags.

Navigation can expose reviewed/pending labels, but it should not imply final legal approval.

## Public-Safe Read-Only Query Paths

No public-safe read path is confirmed in repo.

Missing or unverified pieces:

- No frontend Supabase anon client config.
- No checked-in RLS policies granting anonymous read access.
- No read-only database views for public navigation.
- No proof that production tables exist.
- No proof that production data is filtered to public-approved rows.

Potential read-only paths, once verified outside this audit:

- Static export from reviewed CSV or staging-approved data.
- Supabase anon client querying public read-only views.
- Server-side build step that pre-renders pages from approved data.
- Hybrid approach: pre-render subject/topic pages and dynamically fetch individual approved rule details.

## Can It Support Subject -> Topic -> Subtopic -> Rule?

Yes, with qualifications.

Current model can map:

- Subject: `mbe_subjects.name` or `rules.subject`.
- Topic: `rule_families.name`, `rule_families.family_id`, or `rules.umbrella_id`.
- Subtopic: parent/child clusters under a family using `rules.parent_rule_id`.
- Rule drill-down: individual `rules.rule_id`.

Limitation: there is no explicit `topics` or `subtopics` table in the proposed schema. Topic and subtopic navigation would be inferred from `rule_families`, `umbrella_id`, `parent_rule_id`, and `rule_type`.

That is workable for MVP navigation, but a public UI should make the hierarchy transparent:

- Family pages list umbrella concepts and core doctrinal rules first.
- Rule pages show child rules, exceptions, limitations, traps, and related authorities.
- Rows with pending authority or review flags should display review-state metadata or be excluded from public release.

## Minimal Frontend Routes Needed

The repo is currently static HTML, not a framework app. Minimal static route structure:

- `/rules/`
  - Subject index.
  - Replace placeholder cards with linked subject cards.
- `/rules/<subject>/`
  - Subject overview.
  - Lists families/topics.
  - Shows counts by rule type and review status if public-safe.
- `/rules/<subject>/<topic>/`
  - Topic/family page.
  - Lists umbrella concept, core doctrinal rules, subtopics, and child rules.
- `/rules/<subject>/<topic>/<rule-id>/`
  - Rule drill-down page.
  - Shows rule name, rule text, explanation, parent/child links, authority metadata, and review status.

Minimal shared components or static partials:

- Site header/nav.
- Subject card/list.
- Topic/family list.
- Rule list item.
- Rule detail panel.
- Authority/status badge.
- Not-legal-advice notice.

If the project remains static HTML, these would likely be generated files rather than runtime components.

## Rendering Fit

Best current fit: static pre-rendering or hybrid rendering.

Static pre-rendering:

- Strong fit for the current static HTML repo.
- Avoids exposing Supabase keys in the browser.
- Lets Breck publish only reviewed or staging-approved rows.
- Works well for subject/topic/rule pages generated from CSV or a read-only export.

Dynamic querying:

- Not ready from repo evidence.
- Requires confirmed anon-safe Supabase access, RLS policies, and public-safe filtering.
- More flexible for search/filtering, but higher risk if review statuses and pending authorities are not enforced.

Hybrid:

- Good later target.
- Pre-render subject/topic pages from approved data.
- Use dynamic read-only queries for search or expanded details once RLS/read views are confirmed.

## Recommendation

Do not connect `/rules/` directly to production Supabase yet.

Safest next step:

1. Verify live Supabase schema separately in the dashboard or with a read-only database role.
2. Confirm whether `mbe_subjects`, `rule_families`, `rules`, `authorities`, and `rule_authorities` exist.
3. Confirm public read policies or create a reviewed plan for public read-only views before any frontend connection.
4. For the immediate CoreLegalRules.com navigation, generate static pages from a reviewed export or a local CSV snapshot.
5. Exclude or visibly label rows with `authority_status` pending, `review_status` not approved, or open high-risk review flags.

The architecture is structurally close to supporting hierarchical rule navigation, but public Supabase-backed navigation is not ready until read-only access controls and public-content filtering are verified.
