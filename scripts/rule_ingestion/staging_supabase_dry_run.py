#!/usr/bin/env python3
"""Validate and simulate a staging-only Supabase import without writing."""

from __future__ import annotations

import sys

from staging_import_common import load_data, require_staging_confirmation, summarize, validate_data


def rollback_simulation() -> None:
    print()
    print("Rollback simulation:")
    print("- Use one import_batch_id for every staging row.")
    print("- Delete staging child tables first: triage, priority flags, review flags, rule_authorities.")
    print("- Delete staging parent tables next: authorities, rules, rule_families, subjects.")
    print("- Verify all staging counts return to pre-import baselines.")


def main() -> None:
    require_staging_confirmation(write_mode=False)
    data = load_data()
    errors, warnings = validate_data(data)
    summarize(data)
    if warnings:
        print()
        print("Warnings:")
        for warning in warnings[:50]:
            print(f"- {warning}")
        if len(warnings) > 50:
            print(f"- ... {len(warnings) - 50} more warnings")
    rollback_simulation()

    if errors:
        print()
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        sys.exit(1)

    print()
    print("Validation passed. This was a dry-run simulation only; no Supabase writes were performed.")


if __name__ == "__main__":
    main()
