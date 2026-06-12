# Rule Import Preview Summary

No Supabase writes were performed.

Scope comparison source: NCBE MBE Subject Matter Outline PDF at `https://www.ncbex.org/sites/default/files/2023-01/MBE_Subject_Matter_Outline.pdf`. Generated rows use this as scope authority only, not as proof of black-letter law.

- Total rules in preview: 3051
- Existing rule rows found before dedupe: 7599
- Existing rules in deduped preview: 3050
- Draft gap rows generated: 1
- Authorities in preview: 6
- Rule-authority links in preview: 16
- Review flags: 3340
- Rules missing authority: 3036
- Rules missing rule text: 1

## Rules By Subject

- Civil Procedure: 587
- Constitutional Law: 424
- Contracts: 363
- Criminal Law: 332
- Criminal Procedure: 303
- Evidence: 466
- Real Property: 211
- Torts: 365

## Rules By Type

- atomic_rule: 1071
- burden_shift: 7
- clarification: 106
- core_doctrinal_rule: 128
- defense: 99
- element: 59
- evidentiary_rule: 319
- exception: 250
- jurisdiction_rule: 414
- limitation: 125
- presumption: 7
- procedural_rule: 31
- timing_rule: 40
- trap: 12
- umbrella_concept: 383

## Duplicates And Conflicts

- Duplicate/conflict groups: 3029

## Generated IDs

- `RP-GAP-001`: Real Property - Titles

## Proposed Supabase Insert Order

1. mbe_subjects
2. rule_families
3. rules
4. authorities
5. rule_authorities
6. rule_images
7. quiz_questions
8. quiz_answer_choices
9. review_flags

## Records Requiring Human Review

- Any row with `review_status` other than `imported_existing`: 1
- Any row with `authority_status` containing pending/review: 3051
- Any review flag in `review_flags_import_preview.csv`: 3340

## Second-Pass Refresh Review

- Refresh necessary: no.
- Outputs regenerated: none.
- Rule counts changed: no.
- Authority-review counts changed: no.
- Dedupe counts changed: no.
- MVP doctrine coverage changed: no.
- Reviewed files: `Project_Map.md`, `data/ncbe_rules_master_rule_list.tsv`, `data/ncbe_rules_master_rule_list_working.tsv`, `python_scripts/load_rules.py`.
- Result: remaining TSV edits are parser-normalized whitespace-only changes; documentation/import-spacing edits have no ingestion effect.

## Taxonomy Refinement

- Rule text changed: no.
- Rows with taxonomy or parent metadata changes: 3051.
- Parent-child links filled: 2100.
- Old `core` rows split into `umbrella_concept` for family anchors and `core_doctrinal_rule` for tested black-letter doctrine.
- Old `subrule` rows split into `atomic_rule` or more specific subtypes such as `exception`, `element`, `limitation`, `timing_rule`, `jurisdiction_rule`, `procedural_rule`, and `evidentiary_rule`.
- Full change log: `data/generated_imports/rule_taxonomy_refinement_preview.csv`.

## Staging Import Metadata Fix

- Import mechanics blockers fixed: 2.
- `CP-022_ Venue: General Rule` now has `rule_name=Venue: General Rule`.
- `CN-055L` now has `rule_name=Federal Question Jurisdiction`.
- Current staging dry-run validation blockers: 0.
- Remaining warning: `CP-016A` has empty `rule_text` and must remain review-blocked.
