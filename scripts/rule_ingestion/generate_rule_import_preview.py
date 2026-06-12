#!/usr/bin/env python3
"""Generate reviewable rule ingestion artifacts without writing to Supabase."""

from __future__ import annotations

import csv
import hashlib
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
GENERATED_DIR = ROOT / "data" / "generated_imports"
DOCS_DIR = ROOT / "docs"
MIGRATIONS_DIR = ROOT / "supabase" / "migrations"

SUBJECTS = {
    "Civil Procedure": "CP",
    "Constitutional Law": "CN",
    "Contracts": "CT",
    "Criminal Law": "CL",
    "Criminal Procedure": "CR",
    "Evidence": "EV",
    "Real Property": "RP",
    "Torts": "TO",
}

SUBJECT_FROM_PATH = {
    "civpro": "Civil Procedure",
    "civilprocedure": "Civil Procedure",
    "conlaw": "Constitutional Law",
    "contracts": "Contracts",
    "crimlaw": "Criminal Law",
    "crimpro": "Criminal Procedure",
    "evidence": "Evidence",
    "realproperty": "Real Property",
    "torts": "Torts",
}

TYPE_MAP = {
    "core rule": "core_doctrinal_rule",
    "core": "core_doctrinal_rule",
    "atomic": "atomic_rule",
    "atomic rule": "atomic_rule",
    "sub-rule": "atomic_rule",
    "subrule": "atomic_rule",
    "exception": "exception",
    "limitation": "limitation",
    "element": "element",
    "defense": "defense",
    "presumption": "presumption",
    "burden shift": "burden_shift",
    "procedural rule": "procedural_rule",
    "timing rule": "timing_rule",
    "jurisdiction rule": "jurisdiction_rule",
    "evidentiary rule": "evidentiary_rule",
    "trap": "trap",
    "clarification": "clarification",
}

ALLOWED_RULE_TYPES = {
    "umbrella_concept",
    "core_doctrinal_rule",
    "atomic_rule",
    "exception",
    "limitation",
    "element",
    "defense",
    "presumption",
    "burden_shift",
    "procedural_rule",
    "timing_rule",
    "jurisdiction_rule",
    "evidentiary_rule",
    "trap",
    "clarification",
}

RULE_FIELDS = [
    "subject",
    "umbrella_id",
    "family_id",
    "rule_id",
    "parent_rule_id",
    "rule_name",
    "short_name",
    "rule_type",
    "rule_text",
    "explanation",
    "exam_trap",
    "wrong_answer_pattern",
    "memory_hook",
    "visual_prompt_memory_cue",
    "visual_prompt_infogram",
    "authority_type",
    "primary_citation",
    "additional_citations",
    "source_status",
    "authority_status",
    "review_status",
    "mvp_status",
    "created_from",
    "source_file",
    "notes",
]

AUTHORITY_FIELDS = [
    "authority_id",
    "authority_name",
    "authority_type",
    "citation",
    "source_url",
    "authority_status",
    "notes",
]

RULE_AUTHORITY_FIELDS = [
    "rule_id",
    "authority_id",
    "relationship_type",
    "authority_status",
    "notes",
]

REVIEW_FLAG_FIELDS = [
    "flag_id",
    "rule_id",
    "source_file",
    "flag_type",
    "severity",
    "status",
    "message",
    "notes",
]

INVENTORY_FIELDS = [
    "source_file",
    "subject",
    "rule_id",
    "title",
    "rule_type",
    "missing_fields",
    "schema_notes",
    "priority",
]


MBE_SCOPE_FAMILIES = {
    "Civil Procedure": [
        "Jurisdiction and venue",
        "Law applied by federal courts",
        "Pretrial procedures",
        "Jury trials",
        "Motions",
        "Verdicts and judgments",
        "Appealability and review",
    ],
    "Constitutional Law": [
        "Nature of judicial review",
        "Separation of powers",
        "Relation of nation and states in a federal system",
        "Individual rights",
    ],
    "Contracts": [
        "Formation of contracts",
        "Defenses to enforceability",
        "Contract content and meaning",
        "Performance, breach, and discharge",
        "Remedies",
        "Third-party rights",
    ],
    "Criminal Law": [
        "Homicide",
        "Other crimes",
        "Inchoate crimes and parties",
        "General principles",
    ],
    "Criminal Procedure": [
        "Arrest, search, and seizure",
        "Confessions and privilege against self-incrimination",
        "Lineups and identification",
        "Right to counsel",
        "Fair trial and guilty pleas",
        "Double jeopardy",
        "Cruel and unusual punishment",
        "Burdens of proof and persuasion",
        "Appeal and error",
    ],
    "Evidence": [
        "Presentation of evidence",
        "Relevancy and reasons for excluding relevant evidence",
        "Privileges and other policy exclusions",
        "Writings, recordings, and photographs",
        "Hearsay and circumstances of its admissibility",
    ],
    "Real Property": [
        "Ownership of real property",
        "Rights in real property",
        "Real estate contracts",
        "Mortgages and security devices",
        "Titles",
    ],
    "Torts": [
        "Intentional torts",
        "Negligence",
        "Strict liability and products liability",
        "Other torts",
    ],
}


@dataclass
class RuleRow:
    subject: str = ""
    umbrella_id: str = ""
    family_id: str = ""
    rule_id: str = ""
    parent_rule_id: str = ""
    rule_name: str = ""
    short_name: str = ""
    rule_type: str = ""
    rule_text: str = ""
    explanation: str = ""
    exam_trap: str = ""
    wrong_answer_pattern: str = ""
    memory_hook: str = ""
    visual_prompt_memory_cue: str = ""
    visual_prompt_infogram: str = ""
    authority_type: str = ""
    primary_citation: str = ""
    additional_citations: str = ""
    source_status: str = "imported_existing"
    authority_status: str = "pending_verification"
    review_status: str = "imported_existing"
    mvp_status: str = "candidate"
    created_from: str = "repo_seed_corpus"
    source_file: str = ""
    notes: str = ""

    def as_dict(self) -> dict[str, str]:
        return {field_name: getattr(self, field_name) for field_name in RULE_FIELDS}


@dataclass
class Flag:
    rule_id: str
    source_file: str
    flag_type: str
    severity: str
    message: str
    notes: str = ""
    status: str = "open"

    def as_dict(self) -> dict[str, str]:
        raw = f"{self.rule_id}|{self.source_file}|{self.flag_type}|{self.message}"
        return {
            "flag_id": "RF-" + hashlib.sha1(raw.encode("utf-8")).hexdigest()[:12].upper(),
            "rule_id": self.rule_id,
            "source_file": self.source_file,
            "flag_type": self.flag_type,
            "severity": self.severity,
            "status": self.status,
            "message": self.message,
            "notes": self.notes,
        }


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def clean(value: str | None) -> str:
    if value is None:
        return ""
    value = value.replace("\ufeff", "").strip()
    return re.sub(r"\s+", " ", value)


def normalize_rule_type(value: str) -> str:
    value = clean(value).lower().replace("_", " ")
    if value == "variant":
        return "clarification"
    normalized = TYPE_MAP.get(value, value.replace(" ", "_") if value else "")
    return normalized if normalized in ALLOWED_RULE_TYPES else ("clarification" if normalized else "")


def infer_subject(path: Path, text: str = "") -> str:
    path_text = "/".join(path.parts).lower()
    for key, subject in SUBJECT_FROM_PATH.items():
        if key in path_text:
            return subject
    for subject in SUBJECTS:
        if subject.lower() in text.lower():
            return subject
    return ""


def parse_markdown_rule(path: Path) -> RuleRow | None:
    text = path.read_text(encoding="utf-8", errors="replace")
    if not text.strip():
        return None

    first_heading = re.search(r"^#{1,3}\s+(.+)$", text, re.MULTILINE)
    title = clean(first_heading.group(1)) if first_heading else path.stem.replace("_", " ").title()
    rule_id = ""
    rule_name = title
    match = re.match(r"([A-Z]{1,3}-(?:U)?\d{3}[A-Z0-9-]*)\s+[–-]\s+(.+)", title)
    if match:
        rule_id = match.group(1)
        rule_name = clean(match.group(2))
    else:
        id_match = re.search(r"\b([A-Z]{1,3}-(?:U)?\d{3}[A-Z0-9-]*)\b", text)
        if id_match:
            rule_id = id_match.group(1)

    fields = {}
    for key, value in re.findall(r"^-\s+\*\*(.+?):\*\*\s*(.+?)\s*$", text, re.MULTILINE):
        fields[clean(key).lower()] = clean(value)

    subject = fields.get("subject") or infer_subject(path, text)
    rule_text = fields.get("core rule") or fields.get("rule") or extract_section(text, "Core Rule")
    rule_type = normalize_rule_type(fields.get("type", ""))
    if not rule_type and rule_text:
        rule_type = "core_doctrinal_rule"
    umbrella_id = fields.get("umbrella rule id", "")
    short_name = fields.get("short name", "")
    if not umbrella_id and rule_id:
        umbrella_id = rule_id
    if not rule_id and not rule_text:
        return None

    row = RuleRow(
        subject=subject,
        umbrella_id=umbrella_id,
        family_id=umbrella_id or rule_id,
        rule_id=rule_id,
        rule_name=rule_name,
        short_name=short_name,
        rule_type=rule_type,
        rule_text=rule_text,
        explanation=extract_section(text, "Practical Application"),
        exam_trap=extract_section(text, "Exam Traps"),
        wrong_answer_pattern=extract_section(text, "Wrong-Answer Patterns") or extract_section(text, "Wrong answer patterns"),
        memory_hook=fields.get("memory hook", "") or extract_section(text, "Memory Hook"),
        visual_prompt_memory_cue=extract_section(text, "Cartoon Idea"),
        visual_prompt_infogram=extract_section(text, "Flowchart"),
        source_file=rel(path),
        notes="Markdown seed content parsed from repository.",
    )
    return row


def extract_section(text: str, heading_contains: str) -> str:
    pattern = re.compile(rf"^##+\s+\d*\.?\s*{re.escape(heading_contains)}.*?$", re.IGNORECASE | re.MULTILINE)
    match = pattern.search(text)
    if not match:
        return ""
    start = match.end()
    next_heading = re.search(r"^##+\s+", text[start:], re.MULTILINE)
    end = start + next_heading.start() if next_heading else len(text)
    return clean(text[start:end])[:2000]


def iter_tsv_rows(path: Path) -> list[RuleRow]:
    rows: list[RuleRow] = []
    with path.open(newline="", encoding="utf-8", errors="replace") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        if not reader.fieldnames:
            return rows
        for original_raw in reader:
            raw = {clean(key): value for key, value in original_raw.items() if key is not None}
            subject = clean(raw.get("Subject"))
            rule_id = clean(raw.get("Umbrella ID"))
            if subject == "Subject" or not any(clean(v) for v in raw.values()):
                continue
            rule_name = clean(raw.get("Rule Name"))
            if not subject and not rule_id and not rule_name:
                continue
            rows.append(
                RuleRow(
                    subject=subject,
                    umbrella_id=rule_id,
                    family_id=clean(raw.get("Family_ID")) or rule_id,
                    rule_id=rule_id,
                    parent_rule_id="",
                    rule_name=rule_name,
                    short_name=clean(raw.get("Short Name")),
                    rule_type=normalize_rule_type(clean(raw.get("Rule Type"))),
                    rule_text=clean(raw.get("Rule")),
                    explanation=clean(raw.get("Practical Application")),
                    exam_trap=clean(raw.get("Exam Traps")),
                    wrong_answer_pattern=clean(raw.get("Wrong answer patterns")),
                    memory_hook=clean(raw.get("Memory Hook")),
                    visual_prompt_memory_cue=clean(raw.get("Visual Cue")),
                    visual_prompt_infogram=clean(raw.get("Visual Description")),
                    authority_type=clean(raw.get("Authority Type")),
                    primary_citation=clean(raw.get("Primary Citation")),
                    additional_citations=clean(raw.get("Additional Citations")),
                    authority_status="pending_verification" if not clean(raw.get("Primary Citation")) else "imported_pending_review",
                    source_file=rel(path),
                    notes="TSV seed content parsed from repository.",
                )
            )
    return rows


def discover_content_files() -> list[Path]:
    patterns = ["*.md", "*.tsv", "*.csv", "*.json"]
    files: list[Path] = []
    for base in [ROOT / "content", ROOT / "rules", ROOT / "data"]:
        if not base.exists():
            continue
        for pattern in patterns:
            files.extend(path for path in base.rglob(pattern) if "data/generated_imports" not in rel(path))
    return sorted(set(files))


def parse_existing_rules(files: list[Path]) -> tuple[list[RuleRow], list[dict[str, str]], list[Flag]]:
    rules: list[RuleRow] = []
    inventory: list[dict[str, str]] = []
    flags: list[Flag] = []

    for path in files:
        suffix = path.suffix.lower()
        parsed: list[RuleRow] = []
        schema_notes: list[str] = []

        if suffix == ".tsv":
            parsed = iter_tsv_rows(path)
            if not parsed:
                schema_notes.append("No importable rows found.")
        elif suffix == ".md":
            if "readme" in path.name.lower() or "index" in path.name.lower():
                schema_notes.append("Reference/index file, not a direct rule row.")
            else:
                row = parse_markdown_rule(path)
                if row:
                    parsed = [row]
                else:
                    schema_notes.append("Markdown file did not contain parseable rule metadata.")
        else:
            schema_notes.append(f"{suffix} discovered but no parser implemented yet.")

        if parsed:
            rules.extend(parsed)
            for row in parsed[:3]:
                missing = missing_fields(row)
                inventory.append(
                    {
                        "source_file": rel(path),
                        "subject": row.subject,
                        "rule_id": row.rule_id,
                        "title": row.rule_name,
                        "rule_type": row.rule_type,
                        "missing_fields": ", ".join(missing),
                        "schema_notes": "; ".join(schema_notes),
                        "priority": priority_for(row, path, missing),
                    }
                )
                add_row_flags(row, flags)
            if len(parsed) > 3:
                inventory.append(
                    {
                        "source_file": rel(path),
                        "subject": "multiple",
                        "rule_id": f"{len(parsed)} rows",
                        "title": "Bulk tabular rule source",
                        "rule_type": "mixed",
                        "missing_fields": "varies by row",
                        "schema_notes": "Full row-level detail emitted in rules_import_preview.csv.",
                        "priority": "high",
                    }
                )
        else:
            subject = infer_subject(path)
            inventory.append(
                {
                    "source_file": rel(path),
                    "subject": subject,
                    "rule_id": "",
                    "title": path.stem,
                    "rule_type": "",
                    "missing_fields": "rule_id, rule_text, rule_type",
                    "schema_notes": "; ".join(schema_notes) or "Unparsed content file.",
                    "priority": "low" if "readme" in path.name.lower() else "review",
                }
            )
            if path.suffix.lower() == ".md" and "atomic_rules" in rel(path) and path.stat().st_size < 200:
                flags.append(
                    Flag(
                        rule_id="",
                        source_file=rel(path),
                        flag_type="possible_outdated_file",
                        severity="medium",
                        message="Atomic-rule placeholder file contains no importable rule rows.",
                    )
                )

    return rules, inventory, flags


def missing_fields(row: RuleRow) -> list[str]:
    required = ["subject", "rule_id", "rule_name", "rule_type", "rule_text", "authority_type", "primary_citation"]
    return [name for name in required if not getattr(row, name)]


def priority_for(row: RuleRow, path: Path, missing: list[str]) -> str:
    if path.suffix.lower() == ".tsv":
        return "high"
    if "rule_text" in missing or "rule_id" in missing:
        return "review"
    return "high"


def add_row_flags(row: RuleRow, flags: list[Flag]) -> None:
    if not row.rule_id:
        flags.append(Flag(row.rule_id, row.source_file, "schema_inconsistency", "high", "Rule row is missing rule_id."))
    if not row.rule_text:
        flags.append(Flag(row.rule_id, row.source_file, "missing_rule_text", "high", "Rule row is missing rule_text."))
    if not row.primary_citation:
        flags.append(Flag(row.rule_id, row.source_file, "missing_authority", "medium", "Rule row lacks a primary citation."))
    if row.authority_status in {"pending_verification", "imported_pending_review"}:
        flags.append(Flag(row.rule_id, row.source_file, "doctrinal_uncertainty", "low", "Imported authority needs human verification."))
    if row.rule_type and row.rule_type not in ALLOWED_RULE_TYPES:
        flags.append(Flag(row.rule_id, row.source_file, "schema_inconsistency", "medium", "Rule type is not in the normalized allow-list."))


def stable_source_precedence(row: RuleRow) -> int:
    source = row.source_file
    if source == "data/ncbe_rules_master_rule_list.tsv":
        return 0
    if source == "data/ncbe_rules_master_rule_list_working.tsv":
        return 1
    if source.startswith("content/evidence/"):
        return 2
    if source == "data/evidence_enriched.tsv":
        return 3
    if source.startswith("content/civpro/") and source.endswith(".md"):
        return 4
    return 5


def dedupe_rules(rules: list[RuleRow], flags: list[Flag]) -> list[RuleRow]:
    grouped: dict[str, list[RuleRow]] = defaultdict(list)
    for row in rules:
        if row.rule_id:
            grouped[row.rule_id].append(row)

    selected: dict[str, RuleRow] = {}
    for rule_id, group in grouped.items():
        group.sort(key=stable_source_precedence)
        selected[rule_id] = group[0]
        if len(group) > 1:
            texts = {g.rule_text for g in group if g.rule_text}
            flag_type = "conflicting_rule" if len(texts) > 1 else "duplicate_rule"
            flags.append(
                Flag(
                    rule_id=rule_id,
                    source_file=", ".join(g.source_file for g in group[:5]),
                    flag_type=flag_type,
                    severity="high" if flag_type == "conflicting_rule" else "medium",
                    message=f"{len(group)} rows share rule_id {rule_id}.",
                    notes="Importer selected the highest-precedence seed row for preview; review before import.",
                )
            )

    no_id = [row for row in rules if not row.rule_id]
    return list(selected.values()) + no_id


def next_gap_id(subject: str, index: int) -> str:
    return f"{SUBJECTS[subject]}-GAP-{index:03d}"


def generate_gap_rows(existing: list[RuleRow], flags: list[Flag]) -> list[RuleRow]:
    by_subject_text: dict[str, str] = defaultdict(str)
    for row in existing:
        by_subject_text[row.subject] += " " + row.rule_name.lower() + " " + row.rule_text.lower()

    gap_rows: list[RuleRow] = []
    for subject, families in MBE_SCOPE_FAMILIES.items():
        subject_blob = by_subject_text.get(subject, "")
        generated_count = 0
        for family in families:
            tokens = [token.lower() for token in re.findall(r"[A-Za-z]+", family) if len(token) > 4]
            covered = any(token in subject_blob for token in tokens)
            if covered:
                continue
            generated_count += 1
            rule_id = next_gap_id(subject, generated_count)
            row = RuleRow(
                subject=subject,
                umbrella_id=rule_id,
                family_id=rule_id,
                rule_id=rule_id,
                rule_name=family,
                short_name=family[:80],
                rule_type="umbrella_concept",
                rule_text=f"Draft scope placeholder for {family}; concise black-letter rule text must be supplied and verified before approval.",
                source_status="generated_from_outline",
                authority_status="pending_verification",
                review_status="generated_needs_review",
                mvp_status="not_ready",
                created_from="NCBE MBE Subject Matter Outline scope comparison",
                source_file="generated_from_official_scope_outline",
                authority_type="scope_authority",
                notes=(
                    "Generated because no clear existing rule coverage was detected for this NCBE MBE scope category. "
                    "This is not final approved law and requires human doctrinal and authority review."
                ),
            )
            gap_rows.append(row)
            flags.append(
                Flag(
                    rule_id=rule_id,
                    source_file=row.source_file,
                    flag_type="generated_needs_human_approval",
                    severity="high",
                    message=f"Draft gap row generated for {subject}: {family}.",
                    notes="Supply verified concise rule text and authority before import approval.",
                )
            )
            flags.append(
                Flag(
                    rule_id=rule_id,
                    source_file=row.source_file,
                    flag_type="missing_authority",
                    severity="high",
                    message="Generated scope-gap row has no primary citation.",
                    notes="Do not import as approved content until authority is verified.",
                )
            )
    return gap_rows


def build_authorities(rules: list[RuleRow]) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    authorities: dict[tuple[str, str, str], dict[str, str]] = {}
    links: list[dict[str, str]] = []
    for row in rules:
        if row.primary_citation:
            key = (row.authority_type or "pending_verification", row.primary_citation, row.additional_citations)
            authority_id = "AUTH-" + hashlib.sha1("|".join(key).encode("utf-8")).hexdigest()[:12].upper()
            authorities[key] = {
                "authority_id": authority_id,
                "authority_name": row.authority_type or row.primary_citation,
                "authority_type": classify_authority(row.authority_type, row.primary_citation),
                "citation": row.primary_citation,
                "source_url": "",
                "authority_status": row.authority_status,
                "notes": "Imported from seed metadata; verify before final approval.",
            }
            links.append(
                {
                    "rule_id": row.rule_id,
                    "authority_id": authority_id,
                    "relationship_type": "primary",
                    "authority_status": row.authority_status,
                    "notes": "Preview link only; not inserted into Supabase.",
                }
            )
        elif row.source_status == "generated_from_outline":
            key = ("scope_authority", "NCBE MBE Subject Matter Outline", "")
            authority_id = "AUTH-" + hashlib.sha1("|".join(key).encode("utf-8")).hexdigest()[:12].upper()
            authorities[key] = {
                "authority_id": authority_id,
                "authority_name": "NCBE MBE Subject Matter Outline",
                "authority_type": "scope_authority",
                "citation": "NCBE MBE Subject Matter Outline",
                "source_url": "https://www.ncbex.org/sites/default/files/2023-01/MBE_Subject_Matter_Outline.pdf",
                "authority_status": "scope_only",
                "notes": "Scope authority only, not proof of generated black-letter rule text.",
            }
            links.append(
                {
                    "rule_id": row.rule_id,
                    "authority_id": authority_id,
                    "relationship_type": "scope",
                    "authority_status": "scope_only",
                    "notes": "Generated row still requires canonical rule authority.",
                }
            )
    return sorted(authorities.values(), key=lambda item: item["authority_id"]), links


def classify_authority(authority_type: str, citation: str) -> str:
    blob = f"{authority_type} {citation}".lower()
    if "federal rules of evidence" in blob or "fre" in blob:
        return "canonical_rule_text"
    if "federal rules of civil procedure" in blob or "fed. r. civ" in blob:
        return "canonical_rule_text"
    if "u.c.c" in blob or "ucc" in blob:
        return "statutory_authority"
    if "u.s.c" in blob or "§" in blob:
        return "statutory_authority"
    if "constitution" in blob:
        return "pending_verification"
    if "common law" in blob or "restatement" in blob:
        return "common_law_placeholder"
    return "pending_verification"


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({name: row.get(name, "") for name in fieldnames})


def write_docs(
    inventory: list[dict[str, str]],
    rules: list[RuleRow],
    raw_existing_count: int,
    gap_rows: list[RuleRow],
    flags: list[Flag],
    authorities: list[dict[str, str]],
    links: list[dict[str, str]],
) -> None:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    source_files = sorted({item["source_file"] for item in inventory})
    duplicate_flags = [flag for flag in flags if flag.flag_type in {"duplicate_rule", "conflicting_rule"}]
    obsolete_flags = [flag for flag in flags if flag.flag_type == "possible_outdated_file"]
    subject_counts = Counter(row.subject or "Unknown" for row in rules)
    type_counts = Counter(row.rule_type or "Unknown" for row in rules)

    inventory_lines = [
        "# Rule Inventory Report",
        "",
        "Generated by `scripts/rule_ingestion/generate_rule_import_preview.py`.",
        "",
        "Scope comparison source: NCBE MBE Subject Matter Outline PDF at `https://www.ncbex.org/sites/default/files/2023-01/MBE_Subject_Matter_Outline.pdf`. This is used as scope authority only.",
        "",
        "## Summary",
        "",
        f"- Discovered content files: {len(source_files)}",
        f"- Existing rule rows parsed before dedupe: {raw_existing_count}",
        f"- Existing rule rows in deduped preview: {len([r for r in rules if r.source_status == 'imported_existing'])}",
        f"- Draft gap rows generated from scope comparison: {len(gap_rows)}",
        f"- Duplicate/conflict groups flagged: {len(duplicate_flags)}",
        f"- Possible obsolete or malformed files flagged: {len(obsolete_flags)}",
        "",
        "## Discovered Files",
        "",
        "| File | Subject | Rule ID | Title/Name | Type | Missing Fields | Schema Notes | Priority |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for item in inventory:
        inventory_lines.append(
            "| {source_file} | {subject} | {rule_id} | {title} | {rule_type} | {missing_fields} | {schema_notes} | {priority} |".format(
                **{key: md_escape(value) for key, value in item.items()}
            )
        )
    inventory_lines.extend(
        [
            "",
            "## Likely Schema Inconsistencies",
            "",
            "- TSV sources use `Umbrella ID` as the unique row identifier while markdown uses heading IDs and `Umbrella Rule ID` as family metadata.",
            "- Several authority fields contain broad source labels but no primary citation.",
            "- `content/evidence/NCBE_Rules_Evidence_Updated_Full_A.tsv` appears to include a repeated header and duplicated Evidence rows.",
            "- `data/evidence_enriched.tsv` contains enriched authority URLs, but some citations appear mismatched to rule names and require review.",
            "- Atomic-rule placeholder markdown files outside Civil Procedure do not contain importable rows.",
            "",
            "## Duplicate Or Conflicting IDs",
            "",
        ]
    )
    if duplicate_flags:
        for flag in duplicate_flags[:80]:
            inventory_lines.append(f"- `{flag.rule_id}`: {flag.message} Sources: {flag.source_file}")
    else:
        inventory_lines.append("- None detected.")
    inventory_lines.extend(
        [
            "",
        "## Recommended Ingestion Priority",
        "",
            "1. `data/ncbe_rules_master_rule_list.tsv` as the primary normalized seed.",
            "2. Civil Procedure markdown files for richer explanations and memory cues.",
            "3. Evidence TSV files only after duplicate and citation review.",
        "4. Placeholder atomic-rule markdown files should remain documentation stubs until populated.",
        "",
        "## Quiz Content",
        "",
        "No structured quiz-question or answer-choice files were detected in the parsed seed corpus. Diversity-jurisdiction answer validation should be added to the review queue when quiz content is introduced.",
        ]
    )
    (DOCS_DIR / "rule_inventory_report.md").write_text("\n".join(inventory_lines) + "\n", encoding="utf-8")

    schema_doc = """# Rule Database Schema

This is a Supabase/Postgres design proposal. It is not applied to production by this pipeline.

## Core Tables

- `mbe_subjects`: one row per MBE subject.
- `rule_families`: umbrella groupings within a subject.
- `rules`: normalized umbrella concept, core doctrinal rule, atomic rule, exception, trap, element, or placeholder row.
- `authorities`: canonical, statutory, scope, explanatory, or pending authority records.
- `rule_authorities`: many-to-many relationship between rules and authorities.
- `rule_images`: optional image metadata for visual-memory assets.
- `quiz_questions`: optional question stem metadata.
- `quiz_answer_choices`: answer choices tied to quiz questions.
- `review_flags`: import-preview and editorial review queue.

## Rule Fields

`rules` supports subject/family linkage, `rule_id`, `parent_rule_id`, `rule_name`, `short_name`, `rule_type`, `rule_text`, `explanation`, `exam_trap`, `wrong_answer_pattern`, `memory_hook`, `visual_prompt_memory_cue`, `visual_prompt_infogram`, `authority_type`, `primary_citation`, `additional_citations`, `source_status`, `authority_status`, `review_status`, `mvp_status`, `created_from`, and `notes`.

## Allowed Rule Types

`umbrella_concept`, `core_doctrinal_rule`, `atomic_rule`, `exception`, `limitation`, `element`, `defense`, `presumption`, `burden_shift`, `procedural_rule`, `timing_rule`, `jurisdiction_rule`, `evidentiary_rule`, `trap`, `clarification`.

## Review Statuses

`imported_existing`, `generated_needs_review`, `authority_pending`, `human_review_required`, `approved_for_mvp`, `deprecated`.

## Authority Categories

`canonical_rule_text`, `statutory_authority`, `scope_authority`, `explanatory_reference`, `common_law_placeholder`, `pending_verification`.

## Import Discipline

Rows marked `generated_needs_review` or `pending_verification` are not approved legal content. The import preview intentionally separates scope coverage from canonical black-letter authority.
"""
    (DOCS_DIR / "rule_database_schema.md").write_text(schema_doc, encoding="utf-8")

    import_plan = """# Supabase Import Plan

No production Supabase writes were performed.

## Required Environment Variables

- `SUPABASE_URL`
- `SUPABASE_SERVICE_ROLE_KEY` or another reviewed non-production write credential
- `SUPABASE_DB_URL` for migration tooling, if using direct Postgres migrations

## Proposed Insert Order

1. `mbe_subjects`
2. `rule_families`
3. `rules`
4. `authorities`
5. `rule_authorities`
6. `rule_images`
7. `quiz_questions`
8. `quiz_answer_choices`
9. `review_flags`

## Dry-Run Process

1. Review `data/generated_imports/import_summary.md`.
2. Review all rows with `review_status != imported_existing`.
3. Review `review_flags_import_preview.csv`.
4. Apply the migration only to a local or staging Supabase project.
5. Load CSVs into staging with transaction wrapping and row-count checks.

## Rollback Strategy

Use a transaction for CSV import. If already committed in staging, delete by `created_from` batch marker or restore from a pre-import backup. Do not run against production until a reviewed import batch ID and rollback query are approved.

## Local Run

```bash
python3 scripts/rule_ingestion/generate_rule_import_preview.py
```

## Apply Only After Review

After Breck reviews the generated CSVs and docs, create a separate reviewed import command or GitHub Action targeting staging first. Production import requires explicit approval.
"""
    (DOCS_DIR / "supabase_import_plan.md").write_text(import_plan, encoding="utf-8")

    review_lines = [
        "# Rule Review Queue",
        "",
        "This queue is generated from import-preview flags. It is not a production import log.",
        "",
        "No structured quiz-answer rows were detected; quiz-answer issue review is currently a placeholder category until quiz content exists in the seed corpus.",
        "",
    ]
    for flag_type, grouped_flags in sorted(group_flags(flags).items()):
        review_lines.append(f"## {flag_type.replace('_', ' ').title()}")
        review_lines.append("")
        for flag in grouped_flags[:100]:
            review_lines.append(f"- `{flag.rule_id or 'file-level'}` ({flag.severity}) {flag.message} Source: `{flag.source_file}`")
        review_lines.append("")
    (DOCS_DIR / "rule_review_queue.md").write_text("\n".join(review_lines), encoding="utf-8")

    summary_lines = [
        "# Rule Import Preview Summary",
        "",
        "No Supabase writes were performed.",
        "",
        "Scope comparison source: NCBE MBE Subject Matter Outline PDF at `https://www.ncbex.org/sites/default/files/2023-01/MBE_Subject_Matter_Outline.pdf`. Generated rows use this as scope authority only, not as proof of black-letter law.",
        "",
        f"- Total rules in preview: {len(rules)}",
        f"- Existing rule rows found before dedupe: {raw_existing_count}",
        f"- Existing rules in deduped preview: {len([r for r in rules if r.source_status == 'imported_existing'])}",
        f"- Draft gap rows generated: {len(gap_rows)}",
        f"- Authorities in preview: {len(authorities)}",
        f"- Rule-authority links in preview: {len(links)}",
        f"- Review flags: {len(flags)}",
        f"- Rules missing authority: {sum(1 for r in rules if not r.primary_citation)}",
        f"- Rules missing rule text: {sum(1 for r in rules if not r.rule_text)}",
        "",
        "## Rules By Subject",
        "",
    ]
    for subject, count in sorted(subject_counts.items()):
        summary_lines.append(f"- {subject}: {count}")
    summary_lines.extend(["", "## Rules By Type", ""])
    for rule_type, count in sorted(type_counts.items()):
        summary_lines.append(f"- {rule_type}: {count}")
    summary_lines.extend(
        [
            "",
            "## Duplicates And Conflicts",
            "",
            f"- Duplicate/conflict groups: {len(duplicate_flags)}",
            "",
            "## Generated IDs",
            "",
        ]
    )
    for row in gap_rows:
        summary_lines.append(f"- `{row.rule_id}`: {row.subject} - {row.rule_name}")
    summary_lines.extend(
        [
            "",
            "## Proposed Supabase Insert Order",
            "",
            "1. mbe_subjects",
            "2. rule_families",
            "3. rules",
            "4. authorities",
            "5. rule_authorities",
            "6. rule_images",
            "7. quiz_questions",
            "8. quiz_answer_choices",
            "9. review_flags",
            "",
            "## Records Requiring Human Review",
            "",
            f"- Any row with `review_status` other than `imported_existing`: {sum(1 for r in rules if r.review_status != 'imported_existing')}",
            f"- Any row with `authority_status` containing pending/review: {sum(1 for r in rules if 'pending' in r.authority_status or 'review' in r.authority_status)}",
            f"- Any review flag in `review_flags_import_preview.csv`: {len(flags)}",
        ]
    )
    (GENERATED_DIR / "import_summary.md").write_text("\n".join(summary_lines) + "\n", encoding="utf-8")


def group_flags(flags: list[Flag]) -> dict[str, list[Flag]]:
    grouped: dict[str, list[Flag]] = defaultdict(list)
    for flag in flags:
        grouped[flag.flag_type].append(flag)
    return grouped


def md_escape(value: str) -> str:
    return clean(value).replace("|", "\\|")


def write_migration() -> None:
    sql = """-- Proposed rule knowledge base schema. Review before applying.

create extension if not exists pgcrypto;

create table if not exists public.mbe_subjects (
  id uuid primary key default gen_random_uuid(),
  subject_code text not null unique,
  name text not null unique,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists public.rule_families (
  id uuid primary key default gen_random_uuid(),
  subject_id uuid not null references public.mbe_subjects(id) on delete restrict,
  family_id text not null unique,
  umbrella_id text,
  name text not null,
  source_status text not null default 'imported_existing',
  review_status text not null default 'imported_existing',
  notes text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists public.rules (
  id uuid primary key default gen_random_uuid(),
  subject_id uuid not null references public.mbe_subjects(id) on delete restrict,
  family_id uuid references public.rule_families(id) on delete set null,
  rule_id text not null unique,
  parent_rule_id text references public.rules(rule_id) on delete set null,
  umbrella_id text,
  rule_name text not null,
  short_name text,
  rule_type text not null,
  rule_text text,
  explanation text,
  exam_trap text,
  wrong_answer_pattern text,
  memory_hook text,
  visual_prompt_memory_cue text,
  visual_prompt_infogram text,
  authority_type text,
  primary_citation text,
  additional_citations text,
  source_status text not null default 'imported_existing',
  authority_status text not null default 'pending_verification',
  review_status text not null default 'human_review_required',
  mvp_status text not null default 'candidate',
  created_from text,
  source_file text,
  notes text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  constraint rules_rule_type_check check (rule_type in (
    'umbrella_concept','core_doctrinal_rule','atomic_rule','exception','limitation','element','defense','presumption',
    'burden_shift','procedural_rule','timing_rule','jurisdiction_rule','evidentiary_rule',
    'trap','clarification'
  )),
  constraint rules_review_status_check check (review_status in (
    'imported_existing','generated_needs_review','authority_pending','human_review_required',
    'approved_for_mvp','deprecated'
  ))
);

create table if not exists public.authorities (
  id uuid primary key default gen_random_uuid(),
  authority_id text not null unique,
  authority_name text not null,
  authority_type text not null,
  citation text,
  source_url text,
  authority_status text not null default 'pending_verification',
  notes text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists public.rule_authorities (
  id uuid primary key default gen_random_uuid(),
  rule_id text not null references public.rules(rule_id) on delete cascade,
  authority_id text not null references public.authorities(authority_id) on delete cascade,
  relationship_type text not null default 'primary',
  authority_status text not null default 'pending_verification',
  notes text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (rule_id, authority_id, relationship_type)
);

create table if not exists public.rule_images (
  id uuid primary key default gen_random_uuid(),
  rule_id text not null references public.rules(rule_id) on delete cascade,
  image_path text not null,
  image_type text,
  alt_text text,
  review_status text not null default 'human_review_required',
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists public.quiz_questions (
  id uuid primary key default gen_random_uuid(),
  rule_id text references public.rules(rule_id) on delete set null,
  subject_id uuid references public.mbe_subjects(id) on delete set null,
  question_id text not null unique,
  stem text not null,
  explanation text,
  source_status text not null default 'imported_existing',
  review_status text not null default 'human_review_required',
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists public.quiz_answer_choices (
  id uuid primary key default gen_random_uuid(),
  question_id text not null references public.quiz_questions(question_id) on delete cascade,
  choice_label text not null,
  choice_text text not null,
  is_correct boolean not null default false,
  explanation text,
  review_status text not null default 'human_review_required',
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (question_id, choice_label)
);

create table if not exists public.review_flags (
  id uuid primary key default gen_random_uuid(),
  flag_id text not null unique,
  rule_id text references public.rules(rule_id) on delete set null,
  source_file text,
  flag_type text not null,
  severity text not null,
  status text not null default 'open',
  message text not null,
  notes text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create index if not exists idx_rules_subject_id on public.rules(subject_id);
create index if not exists idx_rules_family_id on public.rules(family_id);
create index if not exists idx_rules_review_status on public.rules(review_status);
create index if not exists idx_rules_authority_status on public.rules(authority_status);
create index if not exists idx_review_flags_status on public.review_flags(status);
create index if not exists idx_review_flags_rule_id on public.review_flags(rule_id);
"""
    (MIGRATIONS_DIR / "20260527_rule_knowledge_base.sql").write_text(sql, encoding="utf-8")


def main() -> None:
    GENERATED_DIR.mkdir(parents=True, exist_ok=True)
    files = discover_content_files()
    raw_rules, inventory, flags = parse_existing_rules(files)
    existing_rules = dedupe_rules(raw_rules, flags)
    gap_rows = generate_gap_rows(existing_rules, flags)
    all_rules = sorted(existing_rules + gap_rows, key=lambda row: (row.subject, row.rule_id))
    authorities, links = build_authorities(all_rules)

    write_csv(GENERATED_DIR / "rules_import_preview.csv", RULE_FIELDS, [row.as_dict() for row in all_rules])
    write_csv(GENERATED_DIR / "authorities_import_preview.csv", AUTHORITY_FIELDS, authorities)
    write_csv(GENERATED_DIR / "rule_authorities_import_preview.csv", RULE_AUTHORITY_FIELDS, links)
    write_csv(GENERATED_DIR / "review_flags_import_preview.csv", REVIEW_FLAG_FIELDS, [flag.as_dict() for flag in flags])
    write_docs(inventory, all_rules, len(raw_rules), gap_rows, flags, authorities, links)
    write_migration()


if __name__ == "__main__":
    main()
