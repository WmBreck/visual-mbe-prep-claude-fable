"""Canonical enrichment schema + citation authority whitelist.

The unit of pipeline work is one EnrichedRule. Markdown and Supabase rows are
projections of this structure. Keep this file dependency-free (stdlib only) so
validators can run anywhere, including inside CI and inside the tutor worker
build step.
"""
from __future__ import annotations
import re
from dataclasses import dataclass, field, asdict

# ---------------------------------------------------------------------------
# Citation whitelist — the closed universe of citable authority for the MVP.
# A citation that doesn't match one of these patterns fails validation.
# Common-law subjects use the AUTHORITY_LABELS path instead (no fake cites).
# ---------------------------------------------------------------------------
CITATION_PATTERNS: dict[str, str] = {
    "FRCP":   r"^FRCP \d{1,2}(\.\d)?(\([a-z0-9]+\))*$",          # FRCP 12(b)(6)
    "FRE":    r"^FRE \d{3,4}(\([a-z0-9]+\))*$",                  # FRE 404(b)(2)
    "USC":    r"^\d{1,2} U\.S\.C\. § \d+[a-z]?(\([a-z0-9]+\))*$",# 28 U.S.C. § 1332(a)
    "CONST":  r"^U\.S\. Const\.( art\. [IVX]+| amend\. [IVX]+)(, § \d+)?( , cl\. \d+)?$",
    "UCC":    r"^UCC § \d-\d{3}(\([a-z0-9]+\))*$",               # UCC § 2-207
    "FRCrP":  r"^Fed\. R\. Crim\. P\. \d{1,2}(\([a-z0-9]+\))*$",
    "SCOTUS": r"^[A-Z][A-Za-z.'’ ]+ v\. [A-Z][A-Za-z.'’ ]+, \d{1,3} U\.S\. \d{1,4} \(\d{4}\)$",
}

# Common-law / non-canonical authority labels (used where no statutory text exists).
AUTHORITY_LABELS = {
    "majority rule",
    "minority rule",
    "Restatement (Second) of Torts",
    "Restatement (Second) of Contracts",
    "Restatement (Third) of Property",
    "common law",
    "modern trend",
}

VALID_SUBJECTS = {
    "Civil Procedure", "Evidence", "Contracts", "Torts",
    "Constitutional Law", "Real Property", "Criminal Law", "Criminal Procedure",
}

# Phrases that must never appear in student-facing enrichment content.
BANNED_PHRASES = [
    "as an ai", "i cannot", "language model", "i'm not able",
    "consult an attorney", "this is not legal advice",  # belongs in site chrome, not rule content
    "probably", "i think", "i believe",                 # hedging has no place in black-letter statements
]

EDITORIAL_STATUSES = {"draft", "validated", "reviewed", "published", "rejected"}


@dataclass
class EnrichedRule:
    # Identity
    rule_id: str                       # e.g. "CP-001"
    subject: str
    short_name: str
    rule_text: str                     # one-sentence black-letter statement

    # Authority
    citations: list[str] = field(default_factory=list)        # whitelist-matching strings
    authority_label: str = ""                                  # for common-law subjects
    citation_urls: list[str] = field(default_factory=list)

    # Pedagogy
    issue_spotting: list[str] = field(default_factory=list)    # 2-4 fact-pattern signals
    analysis_steps: list[str] = field(default_factory=list)    # 2-5 ordered steps
    exam_traps: list[str] = field(default_factory=list)        # 1-3 "ghost" wrong beliefs
    distinctions: list[str] = field(default_factory=list)      # 1-3 "vs. neighboring rule" lines
    wrong_answer_patterns: list[str] = field(default_factory=list)
    memory_hook: str = ""                                       # <= 12 words
    example: str = ""                                           # 2-4 sentence mini hypo

    # Visual system
    visual_hook: str = ""               # the single concrete image concept, <= 20 words
    image_prompt: str = ""              # full coded-image generation prompt

    # Workflow
    editorial_status: str = "draft"
    review_notes: str = ""

    def to_dict(self) -> dict:
        return asdict(self)


def citation_is_valid(cite: str) -> bool:
    cite = cite.strip()
    return any(re.match(p, cite) for p in CITATION_PATTERNS.values())


# Prefixes as they actually appear in data/ncbe_rules_master_rule_list.tsv
# (T=Torts, K=Contracts, CRIM=Criminal Law, CRP=Criminal Procedure) plus
# sub-rule suffixes like EV-016A-2. 155 master rows currently violate even
# this loose form — see pipeline/PIPELINE.md (data-hygiene note).
RULE_ID_RE = re.compile(r"^(CP|EV|CN|T|K|CRIM|CRP|RP)-\d{1,3}[A-Z]?(-\d+)?$")
