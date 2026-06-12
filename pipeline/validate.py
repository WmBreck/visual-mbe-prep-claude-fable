"""Stage-2 automated validation for enriched rules.

Run before any human sees a draft. A draft must pass with zero ERRORs to enter
the human review queue; WARNs are surfaced to the reviewer but don't block.

Usage:
    python3 -m pipeline.validate path/to/enriched.json   # file or directory
"""
from __future__ import annotations
import json
import sys
from dataclasses import dataclass
from pathlib import Path

from .schema import (
    EnrichedRule, citation_is_valid, AUTHORITY_LABELS, VALID_SUBJECTS,
    BANNED_PHRASES, EDITORIAL_STATUSES, RULE_ID_RE,
)

CANONICAL_SUBJECTS = {"Civil Procedure", "Evidence", "Criminal Procedure"}  # have citable rule text


@dataclass
class Finding:
    level: str      # "ERROR" | "WARN"
    rule_id: str
    field: str
    message: str

    def __str__(self) -> str:
        return f"[{self.level}] {self.rule_id} :: {self.field} :: {self.message}"


def validate_rule(r: EnrichedRule) -> list[Finding]:
    f: list[Finding] = []
    E = lambda fld, msg: f.append(Finding("ERROR", r.rule_id or "?", fld, msg))
    W = lambda fld, msg: f.append(Finding("WARN", r.rule_id or "?", fld, msg))

    # --- identity ---
    if not RULE_ID_RE.match(r.rule_id or ""):
        E("rule_id", f"malformed id {r.rule_id!r}")
    if r.subject not in VALID_SUBJECTS:
        E("subject", f"unknown subject {r.subject!r}")
    if not r.rule_text or len(r.rule_text) < 30:
        E("rule_text", "missing or implausibly short black-letter statement")
    if r.rule_text and len(r.rule_text) > 420:
        W("rule_text", f"{len(r.rule_text)} chars — black-letter statement should be one sentence")
    if r.editorial_status not in EDITORIAL_STATUSES:
        E("editorial_status", f"invalid status {r.editorial_status!r}")

    # --- authority: every rule needs a citation OR an explicit authority label ---
    if not r.citations and not r.authority_label:
        E("citations", "no citation and no authority_label — unverifiable rule")
    for c in r.citations:
        if not citation_is_valid(c):
            E("citations", f"citation not in whitelist format: {c!r}")
    if r.authority_label and r.authority_label not in AUTHORITY_LABELS:
        E("authority_label", f"unknown label {r.authority_label!r}")
    if r.subject in CANONICAL_SUBJECTS and not r.citations and not r.authority_label:
        E("citations", f"{r.subject} rules must carry a canonical citation or an authority_label")
    if r.subject in CANONICAL_SUBJECTS and r.authority_label and not r.citations:
        W("citations", f"{r.subject} rule uses authority_label={r.authority_label!r} with no citation — "
                        "confirm no canonical FRCP/USC provision applies before relying on common-law framing")

    # --- pedagogy completeness ---
    if not (2 <= len(r.issue_spotting) <= 5):
        E("issue_spotting", f"need 2-5 signals, got {len(r.issue_spotting)}")
    if not (2 <= len(r.analysis_steps) <= 6):
        E("analysis_steps", f"need 2-6 steps, got {len(r.analysis_steps)}")
    if not r.exam_traps:
        E("exam_traps", "at least one trap required")
    if not r.distinctions:
        W("distinctions", "no neighboring-rule distinction — recognition suffers without contrast")
    if not r.memory_hook:
        E("memory_hook", "missing")
    elif len(r.memory_hook.split()) > 12:
        E("memory_hook", f"{len(r.memory_hook.split())} words — hooks must be <= 12")
    if not r.example:
        W("example", "no mini-hypothetical")

    # --- visual system ---
    if not r.visual_hook:
        E("visual_hook", "missing — visual memory is the core differentiator")
    if not r.image_prompt:
        W("image_prompt", "no generation prompt yet")
    if r.image_prompt and any(t in r.image_prompt.lower() for t in ("text that says", "caption", "words on")):
        W("image_prompt", "prompt requests rendered text — generators garble text; encode meaning in objects")

    # --- banned phrases across all student-facing strings ---
    student_facing = [r.rule_text, r.memory_hook, r.example, *r.issue_spotting,
                      *r.analysis_steps, *r.exam_traps, *r.distinctions,
                      *r.wrong_answer_patterns]
    for s in student_facing:
        low = (s or "").lower()
        for p in BANNED_PHRASES:
            if p in low:
                E("content", f"banned phrase {p!r} in: {s[:60]!r}")

    return f


def load_rules(path: Path) -> list[EnrichedRule]:
    files = sorted(path.glob("*.json")) if path.is_dir() else [path]
    out = []
    for fp in files:
        data = json.loads(fp.read_text())
        for item in (data if isinstance(data, list) else [data]):
            out.append(EnrichedRule(**item))
    return out


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    rules = load_rules(Path(argv[1]))
    errors = warns = 0
    for r in rules:
        for finding in validate_rule(r):
            print(finding)
            if finding.level == "ERROR":
                errors += 1
            else:
                warns += 1
    print(f"\n{len(rules)} rules checked — {errors} errors, {warns} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
