#!/usr/bin/env python3
"""Prioritize authority validation and review flags from existing import previews."""

from __future__ import annotations

import csv
import re
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
GENERATED_DIR = ROOT / "data" / "generated_imports"
RULES_CSV = GENERATED_DIR / "rules_import_preview.csv"
AUTHORITIES_CSV = GENERATED_DIR / "authorities_import_preview.csv"
RULE_AUTHORITIES_CSV = GENERATED_DIR / "rule_authorities_import_preview.csv"
FLAGS_CSV = GENERATED_DIR / "review_flags_import_preview.csv"
MVP_QUEUE_CSV = GENERATED_DIR / "mvp_validation_queue.csv"
FLAGS_PRIORITY_CSV = GENERATED_DIR / "review_flags_priority.csv"
RULE_IMAGES_DIR = ROOT / "content" / "Rule Images"


MVP_QUEUE_FIELDS = [
    "rule_id",
    "subject",
    "rule_name",
    "rule_type",
    "rule_text",
    "authority_status",
    "primary_citation",
    "review_status",
    "priority_level",
    "reason_for_priority",
    "recommended_validation_action",
]

FLAGS_PRIORITY_FIELDS = [
    "flag_id",
    "rule_id",
    "subject",
    "rule_name",
    "flag_type",
    "severity",
    "priority_group",
    "blocks_supabase_dry_run",
    "blocks_mvp_launch",
    "reason_for_priority",
    "recommended_action",
    "source_file",
    "message",
    "notes",
]

FOUNDATIONAL_TERMS = {
    "jurisdiction",
    "diversity",
    "removal",
    "standing",
    "hearsay",
    "relevance",
    "negligence",
    "intent",
    "offer",
    "acceptance",
    "consideration",
    "murder",
    "search",
    "seizure",
    "mortgage",
    "title",
    "easement",
}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fieldnames})


def image_rule_ids() -> set[str]:
    if not RULE_IMAGES_DIR.exists():
        return set()
    ids: set[str] = set()
    for path in RULE_IMAGES_DIR.iterdir():
        match = re.match(r"([A-Z]+-\d{3})", path.name)
        if match:
            ids.add(match.group(1))
    return ids


def is_foundational(row: dict[str, str]) -> bool:
    blob = f"{row.get('rule_id', '')} {row.get('rule_name', '')} {row.get('rule_text', '')}".lower()
    return any(term in blob for term in FOUNDATIONAL_TERMS)


def build_mvp_queue(rules: list[dict[str, str]], flags_by_rule: dict[str, list[dict[str, str]]]) -> list[dict[str, str]]:
    image_ids = image_rule_ids()
    queue: list[dict[str, str]] = []

    for row in rules:
        reasons: list[str] = []
        rule_id = row.get("rule_id", "")
        if row.get("rule_type") == "core_doctrinal_rule":
            reasons.append("core doctrinal rule")
        if row.get("rule_type") == "umbrella_concept":
            reasons.append("umbrella concept")
        if rule_id in image_ids:
            reasons.append("has visual asset")
        if row.get("rule_type") in {"core_doctrinal_rule", "umbrella_concept"} and is_foundational(row):
            reasons.append("high educational importance")

        if not reasons:
            continue

        rule_flags = flags_by_rule.get(rule_id, [])
        flag_types = {flag.get("flag_type", "") for flag in rule_flags}
        if "missing_rule_text" in flag_types or "conflicting_rule" in flag_types:
            priority_level = "critical"
            action = "Resolve conflict or missing rule text, then verify authority before MVP approval."
        elif not row.get("primary_citation") or "missing_authority" in flag_types:
            priority_level = "high"
            action = "Find canonical authority or keep authority_status pending; do not approve for MVP until verified."
        elif row.get("authority_status") != "verified":
            priority_level = "medium"
            action = "Verify cited authority and compare rule wording against source."
        else:
            priority_level = "ready_for_spot_check"
            action = "Spot-check authority-to-rule alignment before MVP approval."

        queue.append(
            {
                "rule_id": rule_id,
                "subject": row.get("subject", ""),
                "rule_name": row.get("rule_name", ""),
                "rule_type": row.get("rule_type", ""),
                "rule_text": row.get("rule_text", ""),
                "authority_status": row.get("authority_status", ""),
                "primary_citation": row.get("primary_citation", ""),
                "review_status": row.get("review_status", ""),
                "priority_level": priority_level,
                "reason_for_priority": "; ".join(dict.fromkeys(reasons)),
                "recommended_validation_action": action,
            }
        )

    order = {"critical": 0, "high": 1, "medium": 2, "ready_for_spot_check": 3}
    return sorted(queue, key=lambda item: (order.get(item["priority_level"], 9), item["subject"], item["rule_id"]))


def flag_priority(
    flag: dict[str, str],
    rule_by_id: dict[str, dict[str, str]],
    mvp_rule_ids: set[str],
) -> dict[str, str]:
    rule = rule_by_id.get(flag.get("rule_id", ""), {})
    flag_type = flag.get("flag_type", "")
    severity = flag.get("severity", "")
    blob = " ".join([flag.get("rule_id", ""), flag.get("source_file", ""), flag.get("message", ""), flag.get("notes", "")]).lower()
    is_mvp = flag.get("rule_id", "") in mvp_rule_ids
    is_diversity = "diversity" in blob or "removal" in blob

    blocks_dry_run = "false"
    blocks_mvp = "false"

    if flag_type in {"conflicting_rule", "missing_rule_text", "generated_needs_human_approval"}:
        group = "critical_blocks_mvp"
        blocks_mvp = "true"
        reason = "High-severity content conflict, generated gap, or missing rule text."
        action = "Resolve before approving affected rule for MVP; safe for staging only if retained as review-state data."
    elif flag_type == "missing_authority" and (is_mvp or is_diversity):
        group = "high_priority_before_import"
        blocks_mvp = "true"
        reason = "MVP/foundational rule lacks primary authority."
        action = "Verify canonical authority or keep out of approved MVP set."
    elif flag_type == "missing_authority":
        group = "medium_priority_after_import"
        reason = "Non-MVP authority gap can be reviewed after staging import."
        action = "Import only as pending authority; verify before approval."
    elif flag_type == "duplicate_rule":
        group = "medium_priority_after_import" if is_mvp else "safe_to_defer"
        reason = "Duplicate source rows should be audited for provenance."
        action = "Confirm source precedence; does not block staging dry run."
    elif flag_type == "doctrinal_uncertainty":
        group = "safe_to_defer"
        reason = "Low-severity authority verification queue."
        action = "Defer until MVP selection or authority review pass."
    elif flag_type == "possible_outdated_file":
        group = "cosmetic_or_schema_only"
        reason = "Placeholder or obsolete source file, not an import row."
        action = "Archive or leave as documentation stub after review."
    elif severity == "high":
        group = "critical_blocks_mvp"
        blocks_mvp = "true"
        reason = "High-severity review flag."
        action = "Review before approving affected content."
    else:
        group = "safe_to_defer"
        reason = "Does not block staged validation."
        action = "Track for later cleanup."

    return {
        "flag_id": flag.get("flag_id", ""),
        "rule_id": flag.get("rule_id", ""),
        "subject": rule.get("subject", ""),
        "rule_name": rule.get("rule_name", ""),
        "flag_type": flag_type,
        "severity": severity,
        "priority_group": group,
        "blocks_supabase_dry_run": blocks_dry_run,
        "blocks_mvp_launch": blocks_mvp,
        "reason_for_priority": reason,
        "recommended_action": action,
        "source_file": flag.get("source_file", ""),
        "message": flag.get("message", ""),
        "notes": flag.get("notes", ""),
    }


def main() -> None:
    rules = read_csv(RULES_CSV)
    flags = read_csv(FLAGS_CSV)
    rule_by_id = {row.get("rule_id", ""): row for row in rules if row.get("rule_id", "")}
    flags_by_rule: dict[str, list[dict[str, str]]] = defaultdict(list)
    for flag in flags:
        flags_by_rule[flag.get("rule_id", "")].append(flag)

    mvp_queue = build_mvp_queue(rules, flags_by_rule)
    mvp_rule_ids = {row["rule_id"] for row in mvp_queue}
    flag_priorities = [flag_priority(flag, rule_by_id, mvp_rule_ids) for flag in flags]

    group_order = {
        "critical_blocks_mvp": 0,
        "high_priority_before_import": 1,
        "medium_priority_after_import": 2,
        "safe_to_defer": 3,
        "cosmetic_or_schema_only": 4,
    }
    flag_priorities.sort(key=lambda row: (group_order.get(row["priority_group"], 9), row["subject"], row["rule_id"], row["flag_type"]))

    write_csv(MVP_QUEUE_CSV, MVP_QUEUE_FIELDS, mvp_queue)
    write_csv(FLAGS_PRIORITY_CSV, FLAGS_PRIORITY_FIELDS, flag_priorities)

    print("mvp_candidates", len(mvp_queue))
    print("mvp_candidates_lacking_authority", sum(1 for row in mvp_queue if not row["primary_citation"] or row["authority_status"] != "verified"))
    print("review_flags_by_priority", dict(Counter(row["priority_group"] for row in flag_priorities)))
    print("dry_run_blockers", sum(1 for row in flag_priorities if row["blocks_supabase_dry_run"] == "true"))
    print("mvp_launch_blockers", sum(1 for row in flag_priorities if row["blocks_mvp_launch"] == "true"))


if __name__ == "__main__":
    main()
