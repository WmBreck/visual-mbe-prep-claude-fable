#!/usr/bin/env python3
"""Import generated MBE rule previews into staging-prefixed Supabase tables."""

from __future__ import annotations

import os
import sys
from collections import OrderedDict

from staging_import_common import load_data, require_staging_confirmation, summarize, validate_data


SUBJECT_CODES = {
    "Civil Procedure": "CP",
    "Constitutional Law": "CN",
    "Contracts": "K",
    "Criminal Law": "CRIM",
    "Criminal Procedure": "CRP",
    "Evidence": "EV",
    "Real Property": "RP",
    "Torts": "T",
}


def require_batch_id() -> str:
    batch_id = os.getenv("IMPORT_BATCH_ID", "").strip()
    if not batch_id:
        print("IMPORT_BATCH_ID is required for staging import.", file=sys.stderr)
        sys.exit(2)
    if any(token in batch_id.lower() for token in ["prod", "production"]):
        print("IMPORT_BATCH_ID must not contain production-like wording.", file=sys.stderr)
        sys.exit(2)
    return batch_id


def bool_value(value: str) -> bool:
    return value.strip().lower() in {"true", "yes", "1"}


def chunks(rows: list[dict[str, object]], size: int = 500):
    for index in range(0, len(rows), size):
        yield rows[index : index + size]


def insert_rows(client, table: str, rows: list[dict[str, object]]) -> None:
    if not rows:
        return
    for chunk in chunks(rows):
        client.table(table).insert(chunk).execute()
    print(f"Inserted {len(rows)} rows into {table}")


def with_batch(row: dict[str, str], batch_id: str) -> dict[str, object]:
    output: dict[str, object] = {"import_batch_id": batch_id}
    for key, value in row.items():
        output[key] = value if value != "" else None
    return output


def build_subjects(rules: list[dict[str, str]], batch_id: str) -> list[dict[str, object]]:
    subjects = OrderedDict()
    for row in rules:
        subject = row["subject"]
        subjects[subject] = {
            "import_batch_id": batch_id,
            "subject_code": SUBJECT_CODES.get(subject, subject[:8].upper().replace(" ", "_")),
            "name": subject,
        }
    return list(subjects.values())


def build_families(rules: list[dict[str, str]], batch_id: str) -> list[dict[str, object]]:
    families = OrderedDict()
    by_rule_id = {row["rule_id"]: row for row in rules}
    for row in rules:
        family_id = row.get("family_id") or row["rule_id"]
        if family_id in families:
            continue
        family_source = by_rule_id.get(family_id, row)
        families[family_id] = {
            "import_batch_id": batch_id,
            "subject_code": SUBJECT_CODES.get(row["subject"], row["subject"][:8].upper().replace(" ", "_")),
            "family_id": family_id,
            "umbrella_id": family_source.get("umbrella_id") or family_id,
            "name": family_source.get("rule_name") or family_id,
            "source_status": family_source.get("source_status"),
            "review_status": family_source.get("review_status"),
            "notes": family_source.get("notes"),
        }
    return list(families.values())


def build_rules(rules: list[dict[str, str]], batch_id: str) -> list[dict[str, object]]:
    return [with_batch(row, batch_id) for row in rules]


def build_authorities(authorities: list[dict[str, str]], batch_id: str) -> list[dict[str, object]]:
    return [with_batch(row, batch_id) for row in authorities]


def build_rule_authorities(rows: list[dict[str, str]], batch_id: str) -> list[dict[str, object]]:
    return [with_batch(row, batch_id) for row in rows]


def build_review_flags(rows: list[dict[str, str]], batch_id: str) -> list[dict[str, object]]:
    return [with_batch(row, batch_id) for row in rows]


def build_review_flags_priority(rows: list[dict[str, str]], batch_id: str) -> list[dict[str, object]]:
    output = []
    for row in rows:
        item = with_batch(row, batch_id)
        item["blocks_supabase_dry_run"] = bool_value(row["blocks_supabase_dry_run"])
        item["blocks_mvp_launch"] = bool_value(row["blocks_mvp_launch"])
        output.append(item)
    return output


def build_mvp_validation(rows: list[dict[str, str]], batch_id: str) -> list[dict[str, object]]:
    return [with_batch(row, batch_id) for row in rows]


def build_mvp_blockers(rows: list[dict[str, str]], batch_id: str) -> list[dict[str, object]]:
    output = []
    for row in rows:
        item = with_batch(row, batch_id)
        item["blocks_supabase_dry_run"] = bool_value(row["blocks_supabase_dry_run"])
        item["blocks_mvp_launch"] = bool_value(row["blocks_mvp_launch"])
        item["can_ai_resolve_with_authority"] = bool_value(row["can_ai_resolve_with_authority"])
        item["needs_human_legal_review"] = bool_value(row["needs_human_legal_review"])
        output.append(item)
    return output


def ensure_batch_absent(client, batch_id: str) -> None:
    response = client.table("staging_rules").select("id", count="exact").eq("import_batch_id", batch_id).limit(1).execute()
    if response.count:
        print(f"Import batch {batch_id!r} already exists in staging_rules; refusing to overwrite.", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    require_staging_confirmation(write_mode=True)
    batch_id = require_batch_id()
    data = load_data()
    errors, warnings = validate_data(data)
    summarize(data)
    if warnings:
        print()
        print("Warnings preserved:")
        for warning in warnings:
            print(f"- {warning}")
    if errors:
        print()
        print("Validation failed; import not attempted:")
        for error in errors:
            print(f"- {error}")
        sys.exit(1)

    url = os.getenv("SUPABASE_URL", "")
    key = os.getenv("SUPABASE_SERVICE_ROLE_KEY", "")
    if not url or not key:
        print("SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY are required for staging import.", file=sys.stderr)
        sys.exit(2)

    try:
        from supabase import create_client
    except ModuleNotFoundError:
        print("Python package `supabase` is required. Install it in the staging operator environment before importing.", file=sys.stderr)
        sys.exit(2)

    client = create_client(url, key)
    ensure_batch_absent(client, batch_id)

    insert_rows(client, "staging_mbe_subjects", build_subjects(data["rules"][1], batch_id))
    insert_rows(client, "staging_rule_families", build_families(data["rules"][1], batch_id))
    rule_rows = build_rules(data["rules"][1], batch_id)
    parent_rules = [row for row in rule_rows if not row.get("parent_rule_id")]
    child_rules = [row for row in rule_rows if row.get("parent_rule_id")]
    insert_rows(client, "staging_rules", parent_rules)
    insert_rows(client, "staging_rules", child_rules)
    insert_rows(client, "staging_authorities", build_authorities(data["authorities"][1], batch_id))
    insert_rows(client, "staging_rule_authorities", build_rule_authorities(data["rule_authorities"][1], batch_id))
    insert_rows(client, "staging_review_flags", build_review_flags(data["review_flags"][1], batch_id))
    insert_rows(client, "staging_review_flags_priority", build_review_flags_priority(data["review_flags_priority"][1], batch_id))
    insert_rows(client, "staging_mvp_validation_queue", build_mvp_validation(data["mvp_validation_queue"][1], batch_id))
    insert_rows(client, "staging_mvp_blocker_triage", build_mvp_blockers(data["mvp_blocker_triage"][1], batch_id))

    print()
    print(f"Staging import complete for import_batch_id={batch_id}.")
    print("No production tables were targeted by this script.")


if __name__ == "__main__":
    main()
