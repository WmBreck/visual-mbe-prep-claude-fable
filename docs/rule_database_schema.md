# Rule Database Schema

This is a Supabase/Postgres design proposal. It is not applied to production by this pipeline.

## Core Tables

- `mbe_subjects`: one row per MBE subject.
- `rule_families`: umbrella groupings within a subject.
- `rules`: normalized umbrella concept, core doctrinal rule, atomic rule, exception, trap, element, or placeholder row.
- `authorities`: canonical, statutory, scope, explanatory, or pending authority records.
- `rule_authorities`: many-to-many relationship between rules and authorities.
- `rule_images`: optional image metadata for visual-memory assets.
- `quiz_questions`: optional question stem metadata.
- `quiz_answer_choices`: answer choices tied to quiz questions.
- `review_flags`: import-preview and editorial review queue.

## Rule Fields

`rules` supports subject/family linkage, `rule_id`, `parent_rule_id`, `rule_name`, `short_name`, `rule_type`, `rule_text`, `explanation`, `exam_trap`, `wrong_answer_pattern`, `memory_hook`, `visual_prompt_memory_cue`, `visual_prompt_infogram`, `authority_type`, `primary_citation`, `additional_citations`, `source_status`, `authority_status`, `review_status`, `mvp_status`, `created_from`, and `notes`.

## Allowed Rule Types

`umbrella_concept`, `core_doctrinal_rule`, `atomic_rule`, `exception`, `limitation`, `element`, `defense`, `presumption`, `burden_shift`, `procedural_rule`, `timing_rule`, `jurisdiction_rule`, `evidentiary_rule`, `trap`, `clarification`.

`umbrella_concept` is for broad study categories and family anchors. `core_doctrinal_rule` is for practical tested black-letter doctrine. `atomic_rule` is for the smallest independently testable units when no narrower subtype applies.

## Review Statuses

`imported_existing`, `generated_needs_review`, `authority_pending`, `human_review_required`, `approved_for_mvp`, `deprecated`.

## Authority Categories

`canonical_rule_text`, `statutory_authority`, `scope_authority`, `explanatory_reference`, `common_law_placeholder`, `pending_verification`.

## Import Discipline

Rows marked `generated_needs_review` or `pending_verification` are not approved legal content. The import preview intentionally separates scope coverage from canonical black-letter authority.
