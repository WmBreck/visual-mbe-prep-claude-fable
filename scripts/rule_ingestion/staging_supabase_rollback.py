#!/usr/bin/env python3
"""Rollback one staging import batch from staging-prefixed Supabase tables."""

from __future__ import annotations

import os
import sys

from staging_import_common import require_staging_confirmation


ROLLBACK_ORDER = [
    "staging_mvp_blocker_triage",
    "staging_mvp_validation_queue",
    "staging_review_flags_priority",
    "staging_review_flags",
    "staging_rule_authorities",
    "staging_authorities",
    "staging_rules",
    "staging_rule_families",
    "staging_mbe_subjects",
]


def require_batch_id() -> str:
    batch_id = os.getenv("IMPORT_BATCH_ID", "").strip()
    if not batch_id:
        print("IMPORT_BATCH_ID is required for rollback.", file=sys.stderr)
        sys.exit(2)
    return batch_id


def main() -> None:
    require_staging_confirmation(write_mode=True)
    rollback_confirmed = os.getenv("CONFIRM_STAGING_ROLLBACK", "")
    if rollback_confirmed != "ROLLBACK_STAGING_BATCH_ONLY":
        print("CONFIRM_STAGING_ROLLBACK must be exactly 'ROLLBACK_STAGING_BATCH_ONLY'.", file=sys.stderr)
        sys.exit(2)

    batch_id = require_batch_id()
    url = os.getenv("SUPABASE_URL", "")
    key = os.getenv("SUPABASE_SERVICE_ROLE_KEY", "")
    if not url or not key:
        print("SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY are required for rollback.", file=sys.stderr)
        sys.exit(2)

    try:
        from supabase import create_client
    except ModuleNotFoundError:
        print("Python package `supabase` is required. Install it in the staging operator environment before rollback.", file=sys.stderr)
        sys.exit(2)

    client = create_client(url, key)
    for table in ROLLBACK_ORDER:
        response = client.table(table).delete().eq("import_batch_id", batch_id).execute()
        count = len(response.data or [])
        print(f"Deleted {count} rows from {table}")

    print()
    print(f"Rollback complete for import_batch_id={batch_id}.")
    print("Only staging-prefixed tables were targeted.")


if __name__ == "__main__":
    main()
