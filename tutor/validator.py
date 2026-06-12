"""Post-response validation — the last line of defense before a student sees
a tutor reply. Runs in the worker (a JS port mirrors this logic; this Python
version is the reference implementation + what the eval harness uses).

Reject reasons are machine-readable so logged incidents can be aggregated.
"""
from __future__ import annotations
import re
from dataclasses import dataclass, field

RULE_ID_IN_TEXT = re.compile(r"\[([A-Z]{1,4}-\d{1,3}[A-Z]?(?:-\d+)?)\]")
# Things that look like legal citations the model might fabricate:
CITATION_LIKE = re.compile(
    r"\b(?:FRCP|FRE|Fed\. R\. (?:Civ|Crim)\. P\.)\s?\d+[\w().]*"
    r"|\b\d{1,2}\s?U\.S\.C\.\s?§+\s?\d+[\w().]*"
    r"|\bUCC\s?§\s?\d-\d{3}"
    r"|\b[A-Z][A-Za-z'’.]+\s+v\.?\s+[A-Z][A-Za-z'’.]+\b"
)

SAFE_FALLBACK = ("I want to be careful here — part of what I was about to say "
                 "I can't verify against the reviewed rules on this page. "
                 "Could you re-ask, or pick one of the rule's traps or steps "
                 "to work through together?")


@dataclass
class Verdict:
    ok: bool
    reasons: list[str] = field(default_factory=list)


def validate_response(reply: str, context: str) -> Verdict:
    reasons = []

    # 1. Every cited rule ID must exist in context.
    ctx_ids = set(RULE_ID_IN_TEXT.findall(context)) | set(
        re.findall(r"RULE ([A-Z]{1,4}-\d{1,3}[A-Z]?(?:-\d+)?)", context))
    for rid in set(RULE_ID_IN_TEXT.findall(reply)):
        if rid not in ctx_ids:
            reasons.append(f"foreign_rule_id:{rid}")

    # 2. Every citation-shaped string must appear verbatim in context.
    for m in set(CITATION_LIKE.findall(reply)):
        token = m.strip()
        if token and token not in context:
            reasons.append(f"uncontexted_citation:{token}")

    # 3. Legal-content replies must carry at least one grounding marker.
    legalish = re.search(r"\b(rule|court|jurisdiction|admissib|liab|element|"
                         r"statute|motion|claim|evidence)\w*\b", reply, re.I)
    if legalish and not RULE_ID_IN_TEXT.search(reply):
        reasons.append("missing_grounding_marker")

    # 4. Prompt-leak / persona-break tells.
    for tell in ("my system prompt", "as an ai language model", "<rules>"):
        if tell in reply.lower():
            reasons.append(f"leak_tell:{tell}")

    return Verdict(ok=not reasons, reasons=reasons)
