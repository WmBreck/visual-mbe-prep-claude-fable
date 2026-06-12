# Rule Contradiction Check Plan

This plan describes an authority-first contradiction review process for the existing rule import preview. It does not make final legal conclusions.

## Inputs

- `data/generated_imports/rules_import_preview.csv`
- `data/generated_imports/review_flags_import_preview.csv`
- `data/generated_imports/review_flags_priority.csv`
- `data/generated_imports/mvp_validation_queue.csv`
- `data/generated_imports/authorities_import_preview.csv`
- `data/generated_imports/rule_authorities_import_preview.csv`

## Review Principles

- Treat GitHub content as seed corpus, not final approved law.
- Treat canonical authority as the validation source.
- Preserve uncertainty as review metadata.
- Do not mark generated or uncited doctrine approved without human review.

## 1. Duplicate Rules With Different Wording

Detection approach:

- Group rows by `rule_id` across source files.
- Compare normalized `rule_text`, `rule_name`, `rule_type`, `family_id`, and `primary_citation`.
- Use `conflicting_rule` flags as the first-pass queue.
- Treat master TSV versus markdown differences as potential enrichment conflicts, not automatic errors.

Review action:

- Choose one canonical seed row per `rule_id`.
- Preserve alternate source paths as provenance.
- If wording differs materially, compare both versions against authority before deciding which text survives.

Priority examples:

- `CP-001`
- `CP-003`
- `CP-097`
- `CP-104`
- `K-001`

## 2. Inconsistent Exceptions

Detection approach:

- Search for rule names/types containing `exception`, `limitation`, `unless`, `except`, `barred`, or `not`.
- Compare exception rows against parent `umbrella_concept` or `core_doctrinal_rule` rows in the same `family_id`.
- Flag any exception that reverses, narrows, or expands the parent without an authority citation.

Review action:

- Validate parent rule and exception from the same authority family when possible.
- Keep exception rows pending until the relationship to the parent doctrinal rule is explicit.

## 3. Parent/Child Rule Conflicts

Detection approach:

- Group by `family_id`.
- Treat `umbrella_concept` rows as family anchors when available.
- Compare `atomic_rule`, `exception`, `element`, `limitation`, `timing_rule`, `burden_shift`, and other child rows to parent text for contradictions.
- Flag child rows whose `rule_type` implies a narrower rule but whose text states a broader rule.

Review action:

- Validate the `umbrella_concept` or `core_doctrinal_rule` first.
- Validate child rules only after the parent rule is settled.
- Add `parent_rule_id` only when hierarchy is verified.

## 4. Quiz-Answer Conflicts

Current state:

- No structured quiz-answer flags were detected in `review_flags_import_preview.csv`.
- No quiz-answer rows are present in the current generated import previews.

Future detection approach:

- Link each quiz question to `rule_id`.
- Validate correct answer against the approved rule text and authority.
- Flag distractors that state the rule more accurately than the marked answer.
- For diversity-jurisdiction questions, explicitly test complete diversity, amount in controversy, removal timing, forum-defendant rule, supplemental jurisdiction limits, and CAFA/minimal-diversity exceptions.

Review action:

- Do not import quiz-answer rows as approved until tied rule text is authority-verified.

## 5. Authority Mismatch

Detection approach:

- Compare `authority_type`, `primary_citation`, and `rule_text`.
- Flag broad authority labels without `primary_citation`.
- Flag citations that appear inconsistent with the rule subject, rule name, or family.
- Distinguish scope authority from black-letter authority.

Review action:

- Use canonical rule text or statute where available.
- Mark explanatory references as noncanonical.
- Leave `authority_status=pending_verification` when support is not verified.

## 6. Diversity-Jurisdiction And Removal Conflicts

Detection approach:

- Prioritize rules with text or names containing `diversity`, `removal`, `citizenship`, `amount in controversy`, `supplemental jurisdiction`, `forum defendant`, `one-year`, `CAFA`, and `realignment`.
- Compare each rule against its related Civil Procedure family.
- Confirm that exceptions do not erase the baseline rule.

High-priority current examples:

- `CP-001`: complete diversity conflict and missing authority.
- `CP-003`: minimal diversity conflict and missing authority.
- `CP-097`: one-year diversity-removal conflict and missing authority.
- `CP-104`: realignment-for-diversity conflict and missing authority.
- `CP-U001`, `CP-U005`, `CP-U008`: markdown rows missing primary citations.

Review action:

- Validate these before any MVP presentation because they are foundational and likely to be tested.
- They do not block staging dry-run import if preserved as flagged review-state records.

## Suggested Automation

Future scripts can add checks for:

- normalized text similarity by `rule_id`,
- subject/family citation mismatch,
- contradiction keywords within a `family_id`,
- rule text without authority,
- quiz-answer/rule-answer mismatch,
- generated rows appearing in MVP queue.

Every automated contradiction should produce a review flag, not a final legal conclusion.
