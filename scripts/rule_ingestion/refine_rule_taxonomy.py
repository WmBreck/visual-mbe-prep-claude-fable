#!/usr/bin/env python3
"""Refine rule taxonomy tiers without changing rule text."""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
GENERATED_DIR = ROOT / "data" / "generated_imports"
RULES_CSV = GENERATED_DIR / "rules_import_preview.csv"
TAXONOMY_PREVIEW_CSV = GENERATED_DIR / "rule_taxonomy_refinement_preview.csv"
REPORT = ROOT / "docs" / "rule_taxonomy_refinement.md"

REFINEMENT_FIELDS = [
    "rule_id",
    "subject",
    "rule_name",
    "old_rule_type",
    "new_rule_type",
    "old_parent_rule_id",
    "new_parent_rule_id",
    "family_id",
    "reclassification_reason",
    "rule_text_changed",
]

NEW_TYPES = {
    "umbrella_concept",
    "core_doctrinal_rule",
    "atomic_rule",
    "exception",
    "element",
    "limitation",
    "trap",
    "clarification",
    "timing_rule",
    "procedural_rule",
    "jurisdiction_rule",
    "evidentiary_rule",
    "burden_shift",
    "defense",
    "presumption",
}


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def write_csv(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def contains_any(blob: str, terms: list[str]) -> bool:
    return any(term in blob for term in terms)


def classify_specific_type(row: dict[str, str]) -> tuple[str, str]:
    subject = row.get("subject", "")
    blob = " ".join(
        [
            row.get("rule_name", ""),
            row.get("short_name", ""),
            row.get("rule_text", ""),
            row.get("exam_trap", ""),
            row.get("wrong_answer_pattern", ""),
            row.get("authority_type", ""),
            subject,
        ]
    ).lower()

    if contains_any(blob, ["exception", "exceptions", "unless", "except", "exemption"]):
        return "exception", "Keyword indicates an exception or excepting condition."
    if contains_any(blob, ["element", "elements", "prima facie", "requirements", "required showing"]):
        return "element", "Keyword indicates elements or required showings."
    if contains_any(blob, ["burden shift", "burden-shift", "shifts burden", "burden of production", "burden of persuasion"]):
        return "burden_shift", "Keyword indicates a burden-shifting rule."
    if contains_any(blob, ["presumption", "presumptions", "res ipsa"]):
        return "presumption", "Keyword indicates a presumption."
    if contains_any(blob, ["defense", "defenses", "immunity", "privilege defense", "justification", "excuse"]):
        return "defense", "Keyword indicates a defense or immunity."
    if contains_any(blob, ["limitation", "limitations", "limits", "barred", "bar on", "prohibition", "cannot", "no third-party"]):
        return "limitation", "Keyword indicates a limitation or prohibition."
    if contains_any(blob, ["timing", "deadline", "day", "days", "year", "years", "time limit", "limitations period", "repose", "accrual"]):
        return "timing_rule", "Keyword indicates timing or deadline doctrine."
    if contains_any(blob, ["jurisdiction", "diversity", "removal", "remand", "venue", "standing", "mootness", "ripeness", "case or controversy", "amount in controversy"]):
        return "jurisdiction_rule", "Keyword indicates jurisdiction, venue, or justiciability doctrine."
    if subject == "Evidence" or contains_any(blob, ["federal rules of evidence", "fre ", "hearsay", "relevance", "impeachment", "character evidence", "privilege", "admissible", "admissibility"]):
        return "evidentiary_rule", "Subject or keyword indicates an evidence rule."
    if subject == "Civil Procedure" or contains_any(blob, ["rule 4", "rule 8", "rule 11", "rule 12", "rule 13", "rule 14", "rule 15", "rule 19", "rule 20", "rule 23", "rule 26", "rule 37", "rule 56", "pleading", "discovery", "motion", "trial", "appeal"]):
        return "procedural_rule", "Subject or keyword indicates a procedural rule."
    if contains_any(blob, ["trap", "trick", "wrong-answer", "wrong answer"]):
        return "trap", "Keyword indicates an exam trap."
    if contains_any(blob, ["clarification", "overview", "basics"]):
        return "clarification", "Keyword indicates clarification or overview."
    return "atomic_rule", "Defaulted to smallest independently testable unit."


def refined_type(row: dict[str, str], child_counts: Counter[str], rule_ids: set[str]) -> tuple[str, str]:
    old_type = row.get("rule_type", "")
    rule_id = row.get("rule_id", "")
    family_id = row.get("family_id", "")

    if old_type == "core":
        if child_counts[rule_id] > 0 and family_id == rule_id:
            return "umbrella_concept", "Old core row is a family anchor with child rules; classified as broad study category."
        return "core_doctrinal_rule", "Old core row has no child-rule family anchor; classified as tested black-letter doctrine."
    if old_type in {"subrule", "atomic"}:
        return classify_specific_type(row)
    if old_type in {"exception", "element", "limitation", "trap", "clarification", "timing_rule", "procedural_rule", "jurisdiction_rule", "evidentiary_rule", "burden_shift", "defense", "presumption"}:
        return old_type, "Existing specific taxonomy type preserved."
    if old_type == "core_doctrinal_rule" or old_type == "umbrella_concept" or old_type == "atomic_rule":
        return old_type, "Existing refined taxonomy type preserved."
    return "clarification", f"Unrecognized old type `{old_type}` normalized to clarification pending review."


def parent_rule_id(row: dict[str, str], rule_ids: set[str]) -> str:
    family_id = row.get("family_id", "")
    rule_id = row.get("rule_id", "")
    if family_id and family_id != rule_id and family_id in rule_ids:
        return family_id
    return row.get("parent_rule_id", "")


def main() -> None:
    fields, rows = read_csv(RULES_CSV)
    rule_ids = {row.get("rule_id", "") for row in rows}
    child_counts: Counter[str] = Counter()
    for row in rows:
        family_id = row.get("family_id", "")
        if family_id and family_id != row.get("rule_id", ""):
            child_counts[family_id] += 1

    preview_rows: list[dict[str, str]] = []
    old_counts = Counter(row.get("rule_type", "") for row in rows)
    new_counts: Counter[str] = Counter()
    parent_updates = 0

    for row in rows:
        old_type = row.get("rule_type", "")
        old_parent = row.get("parent_rule_id", "")
        new_type, reason = refined_type(row, child_counts, rule_ids)
        new_parent = parent_rule_id(row, rule_ids)
        if new_type not in NEW_TYPES:
            raise ValueError(f"Unexpected refined type {new_type!r} for {row.get('rule_id')}")
        row["rule_type"] = new_type
        row["parent_rule_id"] = new_parent
        new_counts[new_type] += 1
        if old_parent != new_parent:
            parent_updates += 1
        if old_type != new_type or old_parent != new_parent:
            preview_rows.append(
                {
                    "rule_id": row.get("rule_id", ""),
                    "subject": row.get("subject", ""),
                    "rule_name": row.get("rule_name", ""),
                    "old_rule_type": old_type,
                    "new_rule_type": new_type,
                    "old_parent_rule_id": old_parent,
                    "new_parent_rule_id": new_parent,
                    "family_id": row.get("family_id", ""),
                    "reclassification_reason": reason,
                    "rule_text_changed": "no",
                }
            )

    write_csv(RULES_CSV, fields, rows)
    write_csv(TAXONOMY_PREVIEW_CSV, REFINEMENT_FIELDS, preview_rows)

    report_lines = [
        "# Rule Taxonomy Refinement",
        "",
        "This metadata-only pass refines `rule_type` tiers and fills available `parent_rule_id` relationships in the generated import preview. It does not change `rule_text`, does not write to Supabase, and does not modify frontend/UI files.",
        "",
        "## New Taxonomy",
        "",
        "- `umbrella_concept`: broad study category or rule family anchor.",
        "- `core_doctrinal_rule`: practical tested black-letter rule.",
        "- `atomic_rule`: smallest independently testable unit when no more specific subtype is detected.",
        "- `exception`: exception to a parent `umbrella_concept` or `core_doctrinal_rule`.",
        "- `element`: element or required showing.",
        "- `limitation`: bar, prohibition, or limiting doctrine.",
        "- `trap`: exam trap or wrong-answer pattern.",
        "- `clarification`: overview, cleanup, or explanatory row.",
        "- `timing_rule`: deadline, timing, accrual, limitations, or repose rule.",
        "- `procedural_rule`: procedure rule, motion, pleading, discovery, trial, or appeal rule.",
        "- `jurisdiction_rule`: jurisdiction, venue, justiciability, diversity, removal, or remand rule.",
        "- `evidentiary_rule`: evidence, relevance, hearsay, character, privilege, or admissibility rule.",
        "- `burden_shift`: burden-shifting rule.",
        "- `defense`: defense, immunity, excuse, or justification.",
        "- `presumption`: presumption or presumption-like doctrine.",
        "",
        "## Reclassification Summary",
        "",
        f"- Total rules reviewed: {len(rows)}",
        f"- Rows with taxonomy or parent metadata changes: {len(preview_rows)}",
        f"- Parent-child links filled: {parent_updates}",
        "- Rule text changed: 0",
        "",
        "## Old Rule Type Counts",
        "",
    ]
    for name, count in sorted(old_counts.items()):
        report_lines.append(f"- {name or 'blank'}: {count}")
    report_lines.extend(["", "## New Rule Type Counts", ""])
    for name, count in sorted(new_counts.items()):
        report_lines.append(f"- {name}: {count}")
    report_lines.extend(
        [
            "",
            "## Classification Rules Applied",
            "",
            "- Old `core` rows that are family anchors with child rows became `umbrella_concept`.",
            "- Old `core` rows without child-family anchors became `core_doctrinal_rule`.",
            "- Old `subrule`/`atomic` rows were mapped to the most specific subtype available by subject and keyword.",
            "- Rows with a `family_id` matching an existing parent rule now receive `parent_rule_id` when not already set.",
            "- Existing exception, element, limitation, trap, clarification, timing, procedural, jurisdiction, evidentiary, burden, defense, and presumption semantics are preserved or inferred only as metadata.",
        ]
    )
    REPORT.write_text("\n".join(report_lines) + "\n", encoding="utf-8")

    print("rules", len(rows))
    print("changed_rows", len(preview_rows))
    print("parent_updates", parent_updates)
    print("old_counts", dict(old_counts))
    print("new_counts", dict(new_counts))


if __name__ == "__main__":
    main()
