"""S1 deterministic claim-decomposition acceptance tests."""
from __future__ import annotations

import json
from pathlib import Path
import re
import sys

from pipeline.decompose import CLAIMS_DIR, decompose_rule, load_rules, render_claims


GOLDEN_DIR = Path(__file__).resolve().parent / "golden"
GOLDEN_RULES = ("CP-001", "CP-203", "CP-204")
CLAIM_KEYS = {
    "claim_id",
    "rule_id",
    "type",
    "text",
    "context",
    "citation_keys",
    "authority_label",
    "blocking",
    "source_field",
}
TYPE_ABBREVIATIONS = {
    "BLACK_LETTER": "BL",
    "APPLICATION": "AP",
    "COMMON_LAW": "CL",
    "PEDAGOGY": "PD",
}
SOURCE_FIELD_RE = re.compile(
    r"^(rule_text|analysis_steps\[\d+\]|exam_traps\[\d+\]|"
    r"distinctions\[\d+\]|example|memory_hook|visual_hook)$"
)


class Results:
    def __init__(self) -> None:
        self.assertions = 0
        self.failures = 0

    def check(self, label: str, condition: bool, detail: str = "") -> None:
        self.assertions += 1
        status = "PASS" if condition else "FAIL"
        print(f"[{status}] {label}" + (f" — {detail}" if detail else ""))
        if not condition:
            self.failures += 1


def read_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as source:
        return json.load(source)


def main() -> int:
    results = Results()
    claim_files = sorted(CLAIMS_DIR.glob("*.json"), key=lambda path: str(path))
    all_ids: list[str] = []
    structural_failures: list[str] = []
    abbreviation_failures: list[str] = []
    blocking_failures: list[str] = []
    override_failures: list[str] = []

    for path in claim_files:
        value = read_json(path)
        claims = value.get("claims", [])
        results.check(
            f"sanity band {value.get('rule_id')}",
            5 <= len(claims) <= 16,
            f"{len(claims)} claims",
        )
        for claim in claims:
            claim_id = claim.get("claim_id", "<missing>")
            all_ids.append(claim_id)
            types_ok = (
                set(claim) == CLAIM_KEYS
                and isinstance(claim.get("claim_id"), str)
                and isinstance(claim.get("rule_id"), str)
                and claim.get("type") in TYPE_ABBREVIATIONS
                and isinstance(claim.get("text"), str)
                and isinstance(claim.get("context"), str)
                and isinstance(claim.get("citation_keys"), list)
                and all(isinstance(item, str) for item in claim.get("citation_keys", []))
                and isinstance(claim.get("authority_label"), str)
                and isinstance(claim.get("blocking"), bool)
                and isinstance(claim.get("source_field"), str)
                and bool(SOURCE_FIELD_RE.fullmatch(claim.get("source_field", "")))
            )
            if not types_ok:
                structural_failures.append(claim_id)
            parts = claim_id.split("::")
            abbreviation_ok = (
                len(parts) == 3
                and parts[0] == claim.get("rule_id")
                and parts[1] == TYPE_ABBREVIATIONS.get(claim.get("type"))
                and bool(re.fullmatch(r"\d{3}", parts[2]))
            )
            if not abbreviation_ok:
                abbreviation_failures.append(claim_id)
            expected_blocking = claim.get("type") != "PEDAGOGY"
            if claim.get("blocking") is not expected_blocking:
                blocking_failures.append(claim_id)
            missed_override = (
                claim.get("type") == "BLACK_LETTER"
                and bool(claim.get("authority_label"))
                and not claim.get("citation_keys")
            )
            if missed_override:
                override_failures.append(claim_id)

    results.check("all claims have required keys and value types", not structural_failures, ", ".join(structural_failures))
    results.check("all claim_id abbreviations match type", not abbreviation_failures, ", ".join(abbreviation_failures))
    results.check("all blocking flags match type", not blocking_failures, ", ".join(blocking_failures))
    results.check("all common-law overrides applied", not override_failures, ", ".join(override_failures))
    results.check("claim_id uniqueness", len(all_ids) == len(set(all_ids)))

    rules = load_rules()
    expected = {rule["rule_id"]: render_claims(decompose_rule(rule)) for rule in rules}
    before = (CLAIMS_DIR / "CP-001.json").read_bytes()
    second = render_claims(decompose_rule(next(rule for rule in rules if rule["rule_id"] == "CP-001")))
    results.check("determinism CP-001 second run", before == second == expected["CP-001"])

    for rule_id in GOLDEN_RULES:
        emitted = (CLAIMS_DIR / f"{rule_id}.json").read_bytes()
        golden = (GOLDEN_DIR / f"{rule_id}.claims.json").read_bytes()
        results.check(f"golden {rule_id}", emitted == golden)

    print(f"\n{results.assertions} assertions, {results.failures} failures")
    return 1 if results.failures else 0


if __name__ == "__main__":
    sys.exit(main())
