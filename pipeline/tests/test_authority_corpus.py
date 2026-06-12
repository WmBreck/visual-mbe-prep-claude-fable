"""S0 authority corpus acceptance tests. Run as a stdlib module."""
from __future__ import annotations

import json
import hashlib
from pathlib import Path
import subprocess
import sys

from pipeline.authority_fetch import (
    AUTHORITY_DIR,
    CITATIONS_PATH,
    MANIFEST_PATH,
    canonicalize_citation,
    citation_slug,
)


PHRASES = {
    "frcp-4": "usual place of abode",
    "frcp-11": "presented for any improper purpose",
    "frcp-12": "failure to state a claim",
    "frcp-23": "questions of law or fact common",
    "frcp-56": "no genuine dispute as to any material fact",
    "frcp-65": "security in an amount",
    "28-usc-1332": "exceeds the sum or value of $75,000",
    "28-usc-1446": "more than 1 year after commencement",
    "us-const-amend-vii": "twenty dollars",
}
CLEANLINESS_BANNED = (
    "Toolbox",
    "LII",
    "Notes of Advisory Committee",
    "Cookie",
    "<a href",
    "<div",
)
RECORD_KEYS = {
    "citation_key",
    "slug",
    "canonical_url",
    "fetched_at",
    "text_hash",
    "source_text",
    "section_map",
}


class Results:
    def __init__(self) -> None:
        self.failures = 0

    def check(self, label: str, condition: bool, detail: str = "") -> None:
        status = "PASS" if condition else "FAIL"
        print(f"[{status}] {label}" + (f" — {detail}" if detail else ""))
        if not condition:
            self.failures += 1


def read_json(path: Path) -> object:
    with path.open(encoding="utf-8") as source:
        return json.load(source)


def corpus_records() -> dict[str, dict]:
    records = {}
    for path in AUTHORITY_DIR.glob("*.json"):
        if path.name in {"citations_needed.json", "corpus_manifest.json"}:
            continue
        records[path.stem] = read_json(path)
    return records


def run_fetch() -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "pipeline.authority_fetch", "fetch"],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )


def main() -> int:
    results = Results()
    records = corpus_records()
    for slug, phrase in PHRASES.items():
        text = records.get(slug, {}).get("source_text", "")
        results.check(f"phrase {slug}", phrase.lower() in text.lower(), phrase)

    for slug, record in sorted(records.items()):
        text = record.get("source_text", "")
        found = [phrase for phrase in CLEANLINESS_BANNED if phrase.lower() in text.lower()]
        results.check(f"cleanliness {slug}", not found, ", ".join(found))
        results.check(f"schema {slug}", set(record) == RECORD_KEYS)
        actual_hash = hashlib.sha256(text.encode("utf-8")).hexdigest()
        results.check(f"hash integrity {slug}", record.get("text_hash") == actual_hash)

    manifest = read_json(MANIFEST_PATH)
    needed = read_json(CITATIONS_PATH)
    covered: list[str] = []
    unresolved: list[str] = []
    fetched = set(manifest["fetched"])
    missing = set(manifest["missing"])
    for citation in needed:
        canonical = canonicalize_citation(citation)
        if canonical and citation_slug(canonical) in fetched:
            covered.append(citation)
        elif citation in missing:
            covered.append(citation)
        else:
            unresolved.append(citation)
    results.check("manifest covers citations_needed", not unresolved, ", ".join(unresolved))
    results.check("manifest missing is empty", not missing, ", ".join(sorted(missing)))

    before = dict(manifest["hash_index"])
    first = run_fetch()
    after_first = read_json(MANIFEST_PATH)["hash_index"]
    second = run_fetch()
    after_second = read_json(MANIFEST_PATH)["hash_index"]
    results.check("fetch first rerun exits 0", first.returncode == 0, first.stdout.strip())
    results.check("fetch second rerun exits 0", second.returncode == 0, second.stdout.strip())
    results.check("hash stability across fetches", before == after_first == after_second)

    print(f"\n{len(PHRASES) + (len(records) * 3) + 5} assertions, {results.failures} failures")
    return 1 if results.failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
