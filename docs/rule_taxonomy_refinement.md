# Rule Taxonomy Refinement

This metadata-only pass refines `rule_type` tiers and fills available `parent_rule_id` relationships in the generated import preview. It does not change `rule_text`, does not write to Supabase, and does not modify frontend/UI files.

## New Taxonomy

- `umbrella_concept`: broad study category or rule family anchor.
- `core_doctrinal_rule`: practical tested black-letter rule.
- `atomic_rule`: smallest independently testable unit when no more specific subtype is detected.
- `exception`: exception to a parent `umbrella_concept` or `core_doctrinal_rule`.
- `element`: element or required showing.
- `limitation`: bar, prohibition, or limiting doctrine.
- `trap`: exam trap or wrong-answer pattern.
- `clarification`: overview, cleanup, or explanatory row.
- `timing_rule`: deadline, timing, accrual, limitations, or repose rule.
- `procedural_rule`: procedure rule, motion, pleading, discovery, trial, or appeal rule.
- `jurisdiction_rule`: jurisdiction, venue, justiciability, diversity, removal, or remand rule.
- `evidentiary_rule`: evidence, relevance, hearsay, character, privilege, or admissibility rule.
- `burden_shift`: burden-shifting rule.
- `defense`: defense, immunity, excuse, or justification.
- `presumption`: presumption or presumption-like doctrine.

## Reclassification Summary

- Total rules reviewed: 3051
- Rows with taxonomy or parent metadata changes: 3051
- Parent-child links filled: 2100
- Rule text changed: 0

## Old Rule Type Counts

- clarification: 3
- core: 511
- subrule: 2537

## New Rule Type Counts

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

## Classification Rules Applied

- Old `core` rows that are family anchors with child rows became `umbrella_concept`.
- Old `core` rows without child-family anchors became `core_doctrinal_rule`.
- Old `subrule`/`atomic` rows were mapped to the most specific subtype available by subject and keyword.
- Rows with a `family_id` matching an existing parent rule now receive `parent_rule_id` when not already set.
- Existing exception, element, limitation, trap, clarification, timing, procedural, jurisdiction, evidentiary, burden, defense, and presumption semantics are preserved or inferred only as metadata.
