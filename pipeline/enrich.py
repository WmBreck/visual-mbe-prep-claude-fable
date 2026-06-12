"""Stage-1 AI drafting: master-list row -> EnrichedRule JSON draft.

Two modes:
  * mock (default, no secrets): produces structurally complete placeholder
    drafts so the whole pipeline + review flow can be exercised offline.
  * api  (ANTHROPIC_API_KEY set): batch drafts via the Messages API with a
    strict JSON-only system prompt and the citation whitelist embedded.

Never requires production secrets; never writes to any database. Output is
JSON files in pipeline/out/<subject>/ for validation and human review.

Usage:
    python3 -m pipeline.enrich --subject "Civil Procedure" --limit 5 [--api]
"""
from __future__ import annotations
import argparse, csv, json, os, re, sys, urllib.request
from pathlib import Path

from .schema import EnrichedRule, CITATION_PATTERNS, AUTHORITY_LABELS

REPO = Path(__file__).resolve().parents[1]
MASTER = REPO / "data" / "ncbe_rules_master_rule_list.tsv"
OUT = REPO / "pipeline" / "out"

SUBJECT_PREFIX = {  # matches master-list conventions
    "Civil Procedure": "CP", "Evidence": "EV", "Contracts": "K", "Torts": "T",
    "Constitutional Law": "CN", "Real Property": "RP",
    "Criminal Law": "CRIM", "Criminal Procedure": "CRP",
}

DRAFT_SYSTEM = f"""You are drafting MBE study-rule enrichment for an experienced
bar-prep editor (a retired trial lawyer) who will review every word. Output ONLY
a JSON object matching the requested fields — no prose, no markdown fences.

Hard constraints:
- rule_text: restate the provided black-letter rule in ONE precise sentence.
  Do not change its legal meaning. If the provided rule text appears legally
  wrong, set "review_notes" explaining the concern instead of silently fixing.
- citations: ONLY formats matching these regexes are allowed:
{json.dumps(CITATION_PATTERNS, indent=2)}
  If you are not certain of the exact citation, leave citations empty and set
  authority_label from this list instead: {sorted(AUTHORITY_LABELS)}.
  NEVER invent a citation. An empty list is always better than a guess.
- memory_hook: <= 12 words, concrete, no puns that require explanation.
- visual_hook: one physical, drawable scene (<= 20 words) that ENCODES the rule
  mechanics in objects and spatial relations — not a generic courtroom.
- image_prompt: expand visual_hook into a full generation prompt per the house
  style: warm parchment palette, single clear focal action, no rendered text,
  no real people, editorial-cartoon clarity.
- exam_traps: the specific wrong belief the NCBE exploits, phrased as the wrong
  belief ("Diversity is re-checked when parties move states — wrong: ...").
- distinctions: contrast with the most-confused neighboring rule by name.
"""

FIELDS = ["rule_text", "citations", "authority_label", "issue_spotting",
          "analysis_steps", "exam_traps", "distinctions",
          "wrong_answer_patterns", "memory_hook", "example",
          "visual_hook", "image_prompt", "review_notes"]


def load_master_rows(subject: str, limit: int, core_only: bool) -> list[dict]:
    with open(MASTER, newline="") as fh:
        rows = [r for r in csv.DictReader(fh, delimiter="\t") if r["Subject"] == subject]
    if core_only:
        rows = [r for r in rows if r.get("Rule Type") == "Core Rule"]
    return rows[:limit]


def mock_draft(row: dict, rid: str) -> dict:
    """Structurally complete placeholder so the pipeline runs without secrets."""
    name = row["Rule Name"]
    return {
        "rule_text": row["Rule"].strip() or f"[DRAFT NEEDED] {name}",
        "citations": [],
        "authority_label": "majority rule",
        "issue_spotting": [f"[MOCK] fact signal 1 for {name}", "[MOCK] fact signal 2"],
        "analysis_steps": ["[MOCK] step 1", "[MOCK] step 2"],
        "exam_traps": [f"[MOCK] common wrong belief about {name}"],
        "distinctions": [f"[MOCK] {name} vs. its neighbor rule"],
        "wrong_answer_patterns": ["[MOCK] pattern"],
        "memory_hook": "[MOCK] hook under twelve words",
        "example": "[MOCK] two-sentence hypothetical.",
        "visual_hook": "[MOCK] one drawable scene encoding the rule",
        "image_prompt": "[MOCK] full prompt in house style",
        "review_notes": "mock mode — replace via --api",
    }


def api_draft(row: dict, rid: str, api_key: str, model: str) -> dict:
    user = (f"Subject: {row['Subject']}\nRule ID: {rid}\nRule name: {row['Rule Name']}\n"
            f"Provided black-letter text: {row['Rule']}\n"
            f"Provided authority hint: {row.get('Authority Type','')} {row.get('Primary Citation','')}\n\n"
            f"Return a JSON object with exactly these keys: {FIELDS}")
    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=json.dumps({"model": model, "max_tokens": 2000,
                          "system": DRAFT_SYSTEM,
                          "messages": [{"role": "user", "content": user}]}).encode(),
        headers={"Content-Type": "application/json", "x-api-key": api_key,
                 "anthropic-version": "2023-06-01"})
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.load(resp)
    text = "".join(b.get("text", "") for b in data["content"])
    text = re.sub(r"^```(json)?|```$", "", text.strip(), flags=re.M).strip()
    return json.loads(text)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--subject", required=True)
    ap.add_argument("--limit", type=int, default=5)
    ap.add_argument("--core-only", action="store_true", default=True)
    ap.add_argument("--api", action="store_true", help="use Anthropic API (needs ANTHROPIC_API_KEY)")
    ap.add_argument("--model", default="claude-sonnet-4-6")
    args = ap.parse_args()

    api_key = os.environ.get("ANTHROPIC_API_KEY", "")
    if args.api and not api_key:
        print("--api set but ANTHROPIC_API_KEY missing", file=sys.stderr)
        return 2

    rows = load_master_rows(args.subject, args.limit, args.core_only)
    prefix = SUBJECT_PREFIX[args.subject]
    outdir = OUT / prefix
    outdir.mkdir(parents=True, exist_ok=True)

    for row in rows:
        rid = row["Umbrella ID"].strip() or f"{prefix}-XXX"
        # normalize ids like CN-001 already in file
        draft = api_draft(row, rid, api_key, args.model) if args.api else mock_draft(row, rid)
        rule = EnrichedRule(
            rule_id=rid, subject=args.subject,
            short_name=row.get("Short Name", "") or row["Rule Name"],
            rule_text=draft.get("rule_text", ""),
            citations=draft.get("citations", []) or [],
            authority_label=draft.get("authority_label", "") or "",
            citation_urls=[],
            issue_spotting=draft.get("issue_spotting", []) or [],
            analysis_steps=draft.get("analysis_steps", []) or [],
            exam_traps=draft.get("exam_traps", []) or [],
            distinctions=draft.get("distinctions", []) or [],
            wrong_answer_patterns=draft.get("wrong_answer_patterns", []) or [],
            memory_hook=draft.get("memory_hook", ""),
            example=draft.get("example", ""),
            visual_hook=draft.get("visual_hook", ""),
            image_prompt=draft.get("image_prompt", ""),
            editorial_status="draft",
            review_notes=draft.get("review_notes", ""),
        )
        path = outdir / f"{rid}.json"
        path.write_text(json.dumps(rule.to_dict(), indent=2))
        print(f"wrote {path.relative_to(REPO)}")
    print(f"\nNext: python3 -m pipeline.validate {outdir.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
