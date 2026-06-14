"""Deterministically decompose enriched rules into typed claims.

Usage:
    python3 -m pipeline.decompose run
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys


PIPELINE_DIR = Path(__file__).resolve().parent
CLAIMS_DIR = PIPELINE_DIR / "claims"
TRAP_DELIMITER = " — wrong: "
TYPE_ABBREVIATIONS = {
    "BLACK_LETTER": "BL",
    "APPLICATION": "AP",
    "COMMON_LAW": "CL",
    "PEDAGOGY": "PD",
}


def rule_paths() -> list[Path]:
    paths = list((PIPELINE_DIR / "samples").glob("*.json"))
    paths.extend((PIPELINE_DIR / "out").glob("**/*.json"))
    return sorted(paths, key=lambda path: str(path))


def load_rules() -> list[dict]:
    rules = []
    for path in rule_paths():
        with path.open(encoding="utf-8") as source:
            value = json.load(source)
        if isinstance(value, dict) and "rule_id" in value:
            rules.append(value)
    return rules


def decompose_rule(rule: dict) -> dict:
    rule_id = rule["rule_id"]
    citations = list(rule.get("citations") or [])
    authority_label = rule.get("authority_label") or ""
    common_law = bool(authority_label and not citations)
    claims: list[dict] = []

    def emit(
        claim_type: str,
        text: str,
        source_field: str,
        context: str = "",
    ) -> None:
        if claim_type == "BLACK_LETTER" and common_law:
            claim_type = "COMMON_LAW"
        claim_number = len(claims) + 1
        pedagogy = claim_type == "PEDAGOGY"
        claims.append(
            {
                "claim_id": (
                    f"{rule_id}::{TYPE_ABBREVIATIONS[claim_type]}::{claim_number:03d}"
                ),
                "rule_id": rule_id,
                "type": claim_type,
                "text": text.strip(),
                "context": context.strip(),
                "citation_keys": [] if pedagogy else list(citations),
                "authority_label": authority_label,
                "blocking": not pedagogy,
                "source_field": source_field,
            }
        )

    emit("BLACK_LETTER", rule.get("rule_text", ""), "rule_text")

    for index, value in enumerate(rule.get("analysis_steps") or []):
        emit("BLACK_LETTER", value, f"analysis_steps[{index}]")

    for index, value in enumerate(rule.get("exam_traps") or []):
        if TRAP_DELIMITER in value:
            context, text = value.split(TRAP_DELIMITER, 1)
        else:
            text, context = value, ""
        emit("BLACK_LETTER", text, f"exam_traps[{index}]", context)

    for index, value in enumerate(rule.get("distinctions") or []):
        emit("BLACK_LETTER", value, f"distinctions[{index}]")

    if str(rule.get("example") or "").strip():
        emit("APPLICATION", rule["example"], "example")

    if str(rule.get("memory_hook") or "").strip():
        emit("PEDAGOGY", rule["memory_hook"], "memory_hook")

    if str(rule.get("visual_hook") or "").strip():
        emit("PEDAGOGY", rule["visual_hook"], "visual_hook")

    return {
        "rule_id": rule_id,
        "subject": rule.get("subject", ""),
        "source_commit": None,
        "claims": claims,
    }


def render_claims(value: dict) -> bytes:
    return (
        json.dumps(value, sort_keys=False, indent=2, ensure_ascii=False) + "\n"
    ).encode("utf-8")


def write_claims(value: dict) -> Path:
    path = CLAIMS_DIR / f"{value['rule_id']}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(render_claims(value))
    return path


def summary(value: dict) -> str:
    counts = {abbreviation: 0 for abbreviation in TYPE_ABBREVIATIONS.values()}
    for claim in value["claims"]:
        counts[TYPE_ABBREVIATIONS[claim["type"]]] += 1
    return (
        f"{value['rule_id']}: {len(value['claims'])} claims "
        f"(BL={counts['BL']} AP={counts['AP']} CL={counts['CL']} PD={counts['PD']})"
    )


def run() -> tuple[int, int]:
    rule_count = 0
    claim_count = 0
    for rule in load_rules():
        value = decompose_rule(rule)
        write_claims(value)
        print(summary(value))
        rule_count += 1
        claim_count += len(value["claims"])
    print(f"TOTAL: {rule_count} rules, {claim_count} claims")
    return rule_count, claim_count


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("run",))
    args = parser.parse_args(argv)
    if args.command == "run":
        run()
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
