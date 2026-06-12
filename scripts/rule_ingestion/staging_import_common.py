"""Shared validation helpers for staging-only rule import scripts."""

from __future__ import annotations

import csv
import os
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
GENERATED_DIR = ROOT / "data" / "generated_imports"

FILES = {
    "rules": GENERATED_DIR / "rules_import_preview.csv",
    "authorities": GENERATED_DIR / "authorities_import_preview.csv",
    "rule_authorities": GENERATED_DIR / "rule_authorities_import_preview.csv",
    "review_flags": GENERATED_DIR / "review_flags_import_preview.csv",
    "review_flags_priority": GENERATED_DIR / "review_flags_priority.csv",
    "mvp_validation_queue": GENERATED_DIR / "mvp_validation_queue.csv",
    "mvp_blocker_triage": GENERATED_DIR / "mvp_blocker_triage.csv",
}

REQUIRED_COLUMNS = {
    "rules": {
        "subject",
        "family_id",
        "rule_id",
        "parent_rule_id",
        "rule_name",
        "rule_type",
        "rule_text",
        "authority_status",
        "review_status",
        "mvp_status",
    },
    "authorities": {"authority_id", "authority_name", "authority_type", "citation", "authority_status"},
    "rule_authorities": {"rule_id", "authority_id", "relationship_type", "authority_status"},
    "review_flags": {"flag_id", "rule_id", "flag_type", "severity", "status", "message"},
    "review_flags_priority": {"flag_id", "rule_id", "priority_group", "blocks_supabase_dry_run", "blocks_mvp_launch"},
    "mvp_validation_queue": {"rule_id", "priority_level", "authority_status", "review_status"},
    "mvp_blocker_triage": {"rule_id", "blocker_type", "blocks_supabase_dry_run", "blocks_mvp_launch"},
}

ALLOWED_RULE_TYPES = {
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

IMPORT_ORDER = [
    "staging_mbe_subjects",
    "staging_rule_families",
    "staging_rules",
    "staging_authorities",
    "staging_rule_authorities",
    "staging_review_flags",
    "staging_review_flags_priority",
    "staging_mvp_validation_queue",
    "staging_mvp_blocker_triage",
]


def require_staging_confirmation(*, write_mode: bool) -> None:
    target = os.getenv("SUPABASE_TARGET", "")
    project = os.getenv("SUPABASE_PROJECT_REF", "")
    confirmed = os.getenv("CONFIRM_STAGING_IMPORT", "")
    dry_run = os.getenv("DRY_RUN_ONLY", "true").lower()
    write_confirmed = os.getenv("CONFIRM_STAGING_WRITE", "")

    errors = []
    if target != "staging":
        errors.append("SUPABASE_TARGET must be exactly 'staging'.")
    if confirmed != "I_UNDERSTAND_THIS_IS_STAGING_ONLY":
        errors.append("CONFIRM_STAGING_IMPORT must be exactly 'I_UNDERSTAND_THIS_IS_STAGING_ONLY'.")
    if any(token in project.lower() for token in ["prod", "production", "main"]):
        errors.append("SUPABASE_PROJECT_REF looks production-like; refusing to continue.")
    if write_mode:
        if dry_run != "false":
            errors.append("DRY_RUN_ONLY must be exactly 'false' for the actual staging import script.")
        if write_confirmed != "WRITE_TO_STAGING_TABLES_ONLY":
            errors.append("CONFIRM_STAGING_WRITE must be exactly 'WRITE_TO_STAGING_TABLES_ONLY'.")
    elif dry_run != "true":
        errors.append("DRY_RUN_ONLY must remain 'true'; dry-run script has no write mode.")

    if errors:
        print("Staging confirmation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        sys.exit(2)


def read_csv(name: str) -> tuple[list[str], list[dict[str, str]]]:
    path = FILES[name]
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def load_data() -> dict[str, tuple[list[str], list[dict[str, str]]]]:
    return {name: read_csv(name) for name in FILES}


def validate_columns(data: dict[str, tuple[list[str], list[dict[str, str]]]], errors: list[str]) -> None:
    for name, required in REQUIRED_COLUMNS.items():
        fields, _rows = data[name]
        missing = required - set(fields)
        if missing:
            errors.append(f"{name} missing required columns: {', '.join(sorted(missing))}")


def validate_rules(rules: list[dict[str, str]], errors: list[str], warnings: list[str]) -> None:
    ids = [row["rule_id"] for row in rules]
    duplicate_ids = [rule_id for rule_id, count in Counter(ids).items() if count > 1]
    if duplicate_ids:
        errors.append(f"Duplicate rule_id values in rules_import_preview: {duplicate_ids[:10]}")

    rule_ids = set(ids)
    for row in rules:
        if not row["rule_id"]:
            errors.append("Rule row missing rule_id.")
        if not row["subject"]:
            errors.append(f"Rule {row['rule_id']} missing subject.")
        if not row["rule_name"]:
            errors.append(f"Rule {row['rule_id']} missing rule_name.")
        if not row["review_status"]:
            errors.append(f"Rule {row['rule_id']} missing review_status.")
        if row["rule_type"] not in ALLOWED_RULE_TYPES:
            errors.append(f"Rule {row['rule_id']} has invalid rule_type {row['rule_type']!r}.")
        parent = row.get("parent_rule_id", "")
        if parent and parent not in rule_ids:
            errors.append(f"Rule {row['rule_id']} references missing parent_rule_id {parent}.")
        if not row.get("rule_text", ""):
            warnings.append(f"Rule {row['rule_id']} has empty rule_text and must remain review-blocked.")


def validate_authority_links(
    rules: list[dict[str, str]],
    authorities: list[dict[str, str]],
    links: list[dict[str, str]],
    errors: list[str],
) -> None:
    rule_ids = {row["rule_id"] for row in rules}
    authority_ids = {row["authority_id"] for row in authorities}
    for row in links:
        if row["rule_id"] not in rule_ids:
            errors.append(f"rule_authorities references missing rule_id {row['rule_id']}.")
        if row["authority_id"] not in authority_ids:
            errors.append(f"rule_authorities references missing authority_id {row['authority_id']}.")


def validate_flags(
    rules: list[dict[str, str]],
    flags: list[dict[str, str]],
    priority_flags: list[dict[str, str]],
    blockers: list[dict[str, str]],
    errors: list[str],
    warnings: list[str],
) -> None:
    rule_ids = {row["rule_id"] for row in rules}
    flag_ids = [row["flag_id"] for row in flags]
    duplicate_flags = [flag_id for flag_id, count in Counter(flag_ids).items() if count > 1]
    if duplicate_flags:
        errors.append(f"Duplicate flag_id values: {duplicate_flags[:10]}")

    for row in flags:
        rule_id = row.get("rule_id", "")
        if rule_id and rule_id not in rule_ids:
            errors.append(f"review_flags references missing rule_id {rule_id}.")
        if row.get("status") != "open":
            warnings.append(f"Review flag {row.get('flag_id')} has non-open status {row.get('status')}.")

    source_flag_ids = set(flag_ids)
    for row in priority_flags:
        if row.get("flag_id") not in source_flag_ids:
            errors.append(f"review_flags_priority references missing flag_id {row.get('flag_id')}.")

    dry_run_blockers = [row for row in blockers if row.get("blocks_supabase_dry_run") == "yes"]
    if dry_run_blockers:
        errors.append(f"{len(dry_run_blockers)} MVP blocker rows block Supabase dry run.")


def validate_data(data: dict[str, tuple[list[str], list[dict[str, str]]]]) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    validate_columns(data, errors)
    validate_rules(data["rules"][1], errors, warnings)
    validate_authority_links(data["rules"][1], data["authorities"][1], data["rule_authorities"][1], errors)
    validate_flags(
        data["rules"][1],
        data["review_flags"][1],
        data["review_flags_priority"][1],
        data["mvp_blocker_triage"][1],
        errors,
        warnings,
    )
    return errors, warnings


def summarize(data: dict[str, tuple[list[str], list[dict[str, str]]]]) -> None:
    rules = data["rules"][1]
    blockers = data["mvp_blocker_triage"][1]
    print("Staging import validation summary")
    print("---------------------------------")
    for name in FILES:
        print(f"{name}: {len(data[name][1])} rows")
    print()
    print("Import order:")
    for index, table in enumerate(IMPORT_ORDER, start=1):
        print(f"{index}. {table}")
    print()
    print("Rules by review_status:", dict(Counter(row["review_status"] for row in rules)))
    print("Rules by authority_status:", dict(Counter(row["authority_status"] for row in rules)))
    print("Rules by rule_type:", dict(Counter(row["rule_type"] for row in rules)))
    print("MVP blocker rows:", len(blockers))
    print("MVP blockers by blocks_mvp_launch:", dict(Counter(row["blocks_mvp_launch"] for row in blockers)))
