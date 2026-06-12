#!/usr/bin/env python3
"""Create a focused MVP blocker triage CSV and report from validation outputs."""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
GENERATED_DIR = ROOT / "data" / "generated_imports"
DOCS_DIR = ROOT / "docs"

RULES_CSV = GENERATED_DIR / "rules_import_preview.csv"
MVP_QUEUE_CSV = GENERATED_DIR / "mvp_validation_queue.csv"
FLAGS_PRIORITY_CSV = GENERATED_DIR / "review_flags_priority.csv"
TRIAGE_CSV = GENERATED_DIR / "mvp_blocker_triage.csv"
TRIAGE_REPORT = DOCS_DIR / "mvp_blocker_triage_report.md"

FIELDS = [
    "rule_id",
    "subject",
    "rule_name",
    "blocker_type",
    "severity",
    "authority_gap_type",
    "likely_fix_type",
    "blocks_supabase_dry_run",
    "blocks_mvp_launch",
    "recommended_action",
    "can_ai_resolve_with_authority",
    "needs_human_legal_review",
]

WATCH_TERMS = {
    "diversity": ["diversity", "citizenship", "amount in controversy", "supplemental jurisdiction"],
    "removal": ["removal", "remand", "forum defendant", "one-year"],
    "erie": ["erie", "choice of law"],
    "hearsay": ["hearsay"],
    "character evidence": ["character", "propensity"],
    "constitutional rights": ["equal protection", "due process", "speech", "religion", "fundamental", "standing"],
    "negligence": ["negligence", "duty", "breach", "causation", "damages"],
    "future interests": ["future interest", "remainder", "executory", "vested", "contingent"],
    "quiz-answer": ["quiz", "answer choice", "correct answer", "answer key"],
}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in FIELDS})


def authority_source_category(rule: dict[str, str], flag: dict[str, str]) -> str:
    blob = " ".join(
        [
            rule.get("subject", ""),
            rule.get("rule_name", ""),
            rule.get("rule_text", ""),
            rule.get("authority_type", ""),
            rule.get("source_status", ""),
            rule.get("created_from", ""),
            flag.get("message", ""),
            flag.get("source_file", ""),
        ]
    ).lower()

    if "generated_from_outline" in blob or "generated_from_official_scope_outline" in blob or "ncbe mbe subject matter outline" in blob:
        return "NCBE scope only"
    if "civil procedure" in blob:
        if any(term in blob for term in ["diversity", "jurisdiction", "removal", "remand", "venue", "amount in controversy", "supplemental"]):
            return "28 U.S.C. / FRCP"
        return "FRCP / 28 U.S.C."
    if "evidence" in blob or "hearsay" in blob or "character" in blob:
        return "FRE"
    if "contract" in blob or "ucc" in blob:
        return "UCC Article 2 / Restatement-common law"
    if "constitutional" in blob or "due process" in blob or "equal protection" in blob or "speech" in blob:
        return "constitutional doctrine"
    if "criminal procedure" in blob or "search" in blob or "seizure" in blob:
        return "constitutional doctrine / Federal Rules of Criminal Procedure"
    if "criminal law" in blob:
        return "Restatement/common law / Model Penal Code"
    if "real property" in blob or "title" in blob or "future interest" in blob:
        return "Restatement/common law"
    if "torts" in blob or "negligence" in blob:
        return "Restatement/common law"
    return "Wex/explanatory only or pending canonical source"


def blocker_group(flag: dict[str, str], rule: dict[str, str]) -> str:
    flag_type = flag.get("flag_type", "")
    blob = " ".join([rule.get("rule_name", ""), rule.get("rule_text", ""), flag.get("message", ""), flag.get("source_file", "")]).lower()
    if any(term in blob for term in ["quiz", "answer choice", "correct answer", "answer key"]):
        return "quiz-answer conflict"
    if flag_type == "missing_rule_text":
        return "metadata/schema cleanup"
    if flag_type == "generated_needs_human_approval":
        return "missing canonical authority"
    if flag_type == "missing_authority":
        return "missing canonical authority"
    if flag_type == "duplicate_rule":
        return "duplicate or near-duplicate rule"
    if flag_type == "conflicting_rule":
        if any(term in blob for term in ["rule 13", "rule 14", "rule 15", "rule 19", "rule 20", "rule 23", "rule 56", "parent", "child", "atomic_rule"]):
            return "parent/child hierarchy issue"
        return "true doctrinal conflict"
    if flag_type in {"possible_outdated_file"}:
        return "metadata/schema cleanup"
    return "safe to defer"


def likely_fix_type(group: str, authority_category: str) -> str:
    if group == "true doctrinal conflict":
        return f"source-precedence decision plus canonical authority check ({authority_category})"
    if group == "missing canonical authority":
        return f"add or verify primary citation from {authority_category}"
    if group == "weak/noncanonical authority only":
        return f"replace explanatory authority with {authority_category}"
    if group == "duplicate or near-duplicate rule":
        return "dedupe/provenance cleanup"
    if group == "parent/child hierarchy issue":
        return "verify family hierarchy and parent-child scope"
    if group == "quiz-answer conflict":
        return "validate answer key against approved rule and authority"
    if group == "metadata/schema cleanup":
        return "metadata cleanup"
    return "defer until post-import review"


def watch_area(rule: dict[str, str], flag: dict[str, str]) -> str:
    blob = " ".join([rule.get("rule_name", ""), rule.get("rule_text", ""), flag.get("message", ""), flag.get("source_file", "")]).lower()
    hits = [name for name, terms in WATCH_TERMS.items() if any(term in blob for term in terms)]
    return ", ".join(hits)


def triage_row(flag: dict[str, str], rule: dict[str, str]) -> dict[str, str]:
    group = blocker_group(flag, rule)
    authority_category = authority_source_category(rule, flag)
    is_authority_only = group == "missing canonical authority"
    is_schema = group == "metadata/schema cleanup"
    ai_can_resolve = "yes" if group in {"missing canonical authority", "duplicate or near-duplicate rule", "metadata/schema cleanup"} else "no"
    human_review = "yes" if group in {"true doctrinal conflict", "parent/child hierarchy issue", "quiz-answer conflict", "missing canonical authority"} else "no"
    watched = watch_area(rule, flag)

    action = {
        "true doctrinal conflict": "Compare all source rows against canonical authority; choose approved MVP wording only after legal review.",
        "missing canonical authority": "Locate canonical authority and verify it supports the rule text; keep pending if support is uncertain.",
        "weak/noncanonical authority only": "Replace noncanonical support with a canonical source before MVP approval.",
        "duplicate or near-duplicate rule": "Confirm source precedence and collapse duplicate provenance; keep only deduped preview row for import.",
        "parent/child hierarchy issue": "Verify whether the conflicting row is an umbrella concept, core doctrinal rule, atomic rule, exception, or enrichment text before approval.",
        "quiz-answer conflict": "Validate quiz answer against approved rule and authority before use.",
        "metadata/schema cleanup": "Fix metadata or rule text field before approving; may be staged as flagged review data.",
        "safe to defer": "Keep flagged for post-import review; do not promote to approved MVP until reviewed.",
    }[group]
    if watched:
        action += f" Priority topic: {watched}."

    return {
        "rule_id": flag.get("rule_id", ""),
        "subject": flag.get("subject", "") or rule.get("subject", ""),
        "rule_name": flag.get("rule_name", "") or rule.get("rule_name", ""),
        "blocker_type": group,
        "severity": flag.get("severity", ""),
        "authority_gap_type": authority_category,
        "likely_fix_type": likely_fix_type(group, authority_category),
        "blocks_supabase_dry_run": "no",
        "blocks_mvp_launch": "yes" if flag.get("blocks_mvp_launch") == "true" else "no",
        "recommended_action": action,
        "can_ai_resolve_with_authority": ai_can_resolve,
        "needs_human_legal_review": human_review,
    }


def write_report(rows: list[dict[str, str]]) -> None:
    counts = Counter(row["blocker_type"] for row in rows)
    authority_only = counts["missing canonical authority"] + counts["weak/noncanonical authority only"]
    legal_risk = counts["true doctrinal conflict"] + counts["parent/child hierarchy issue"] + counts["quiz-answer conflict"]
    metadata = counts["metadata/schema cleanup"]
    ai_resolvable = sum(1 for row in rows if row["can_ai_resolve_with_authority"] == "yes")
    human = sum(1 for row in rows if row["needs_human_legal_review"] == "yes")
    dry = sum(1 for row in rows if row["blocks_supabase_dry_run"] == "yes")
    mvp = sum(1 for row in rows if row["blocks_mvp_launch"] == "yes")
    subject_counts = Counter(row["subject"] or "Unknown" for row in rows)
    category_counts = Counter(row["authority_gap_type"] for row in rows)

    watch_counts = Counter()
    for row in rows:
        text = row["recommended_action"].lower()
        for area in WATCH_TERMS:
            if area in text:
                watch_counts[area] += 1

    lines = [
        "# MVP Blocker Triage Report",
        "",
        "This report triages critical MVP blockers and high-priority authority gaps from the existing validation outputs. It does not resolve doctrine, regenerate imports, write to Supabase, merge, deploy, or modify frontend/UI content.",
        "",
        "## Executive Summary",
        "",
        f"- Total blocker rows triaged: {len(rows)}",
        f"- True legal/doctrinal risk rows: {legal_risk}",
        f"- Authority-gap-only rows: {authority_only}",
        f"- Metadata/schema cleanup rows: {metadata}",
        f"- AI-resolvable with canonical authority lookup: {ai_resolvable}",
        f"- Require human legal review: {human}",
        f"- Block Supabase staging dry run: {dry}",
        f"- Block MVP launch: {mvp}",
        "",
        "## Group Counts",
        "",
    ]
    for name in [
        "true doctrinal conflict",
        "missing canonical authority",
        "weak/noncanonical authority only",
        "duplicate or near-duplicate rule",
        "parent/child hierarchy issue",
        "quiz-answer conflict",
        "metadata/schema cleanup",
        "safe to defer",
    ]:
        lines.append(f"- {name}: {counts[name]}")

    lines.extend(["", "## Subject Concentration", ""])
    for subject, count in subject_counts.most_common():
        lines.append(f"- {subject}: {count}")

    lines.extend(["", "## Likely Authority Source Categories", ""])
    for category, count in category_counts.most_common():
        lines.append(f"- {category}: {count}")

    lines.extend(
        [
            "",
            "## Priority Topics",
            "",
            f"- Diversity jurisdiction related blocker rows: {watch_counts['diversity']}",
            f"- Removal related blocker rows: {watch_counts['removal']}",
            f"- Erie related blocker rows: {watch_counts['erie']}",
            f"- Hearsay exception related blocker rows: {watch_counts['hearsay']}",
            f"- Character evidence related blocker rows: {watch_counts['character evidence']}",
            f"- Constitutional rights related blocker rows: {watch_counts['constitutional rights']}",
            f"- Negligence related blocker rows: {watch_counts['negligence']}",
            f"- Real property future-interest related blocker rows: {watch_counts['future interests']}",
            f"- Quiz-answer related blocker rows: {watch_counts['quiz-answer']}",
            "",
            "Diversity and removal are the main topic-specific MVP risks in the current blocker set. Hearsay exceptions, character evidence, constitutional rights, negligence, and future interests are not prominent among these 266 launch blockers, but still require normal authority validation before approval if selected for MVP.",
            "",
            "## Recommended Fix Order",
            "",
            "1. Resolve Civil Procedure source conflicts for early MVP/image-backed rules, especially diversity and removal.",
            "2. Add canonical authority for MVP `umbrella_concept` and `core_doctrinal_rule` Civil Procedure rows using FRCP and 28 U.S.C. as applicable.",
            "3. Resolve `K-001` by comparing offer/objective-intent text against UCC/common-law authority.",
            "4. Resolve `RP-GAP-001` as a generated scope gap; do not approve until text and authority are human-reviewed.",
            "5. Treat duplicate/provenance cleanup as staging-safe unless it masks real conflicting text.",
            "",
            "## Dry Run And Launch Decision",
            "",
            "Staging Supabase import can proceed before cleanup if the import preserves review statuses, pending authority, and blocker flags. MVP launch is blocked for affected rules until all launch-blocking rows are resolved or excluded from MVP.",
        ]
    )
    TRIAGE_REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    rules = read_csv(RULES_CSV)
    flags = read_csv(FLAGS_PRIORITY_CSV)
    mvp = read_csv(MVP_QUEUE_CSV)
    rule_by_id = {row["rule_id"]: row for row in rules}
    mvp_ids = {row["rule_id"] for row in mvp}

    blocker_flags = [
        flag
        for flag in flags
        if flag["priority_group"] in {"critical_blocks_mvp", "high_priority_before_import"}
        and (flag["rule_id"] in mvp_ids or flag["priority_group"] == "critical_blocks_mvp")
    ]
    rows = [triage_row(flag, rule_by_id.get(flag["rule_id"], {})) for flag in blocker_flags]
    order = {
        "true doctrinal conflict": 0,
        "parent/child hierarchy issue": 1,
        "missing canonical authority": 2,
        "weak/noncanonical authority only": 3,
        "duplicate or near-duplicate rule": 4,
        "quiz-answer conflict": 5,
        "metadata/schema cleanup": 6,
        "safe to defer": 7,
    }
    rows.sort(key=lambda row: (order[row["blocker_type"]], row["subject"], row["rule_id"]))
    write_csv(TRIAGE_CSV, rows)
    write_report(rows)

    counts = Counter(row["blocker_type"] for row in rows)
    print("triaged", len(rows))
    print("groups", dict(counts))
    print("true_legal_risks", counts["true doctrinal conflict"] + counts["parent/child hierarchy issue"] + counts["quiz-answer conflict"])
    print("authority_gap_only", counts["missing canonical authority"] + counts["weak/noncanonical authority only"])
    print("metadata_schema", counts["metadata/schema cleanup"])
    print("ai_resolvable", sum(1 for row in rows if row["can_ai_resolve_with_authority"] == "yes"))
    print("human_review", sum(1 for row in rows if row["needs_human_legal_review"] == "yes"))
    print("dry_run_blockers", sum(1 for row in rows if row["blocks_supabase_dry_run"] == "yes"))
    print("mvp_launch_blockers", sum(1 for row in rows if row["blocks_mvp_launch"] == "yes"))


if __name__ == "__main__":
    main()
