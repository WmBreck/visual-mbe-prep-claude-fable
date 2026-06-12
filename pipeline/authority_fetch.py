"""Build the local S0 authority corpus from cited canonical sources.

Usage:
    python3 -m pipeline.authority_fetch extract
    python3 -m pipeline.authority_fetch fetch
"""
from __future__ import annotations

import argparse
import glob
import hashlib
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from datetime import datetime, timezone


ROOT = Path(__file__).resolve().parent
AUTHORITY_DIR = ROOT / "authority"
CITATIONS_PATH = AUTHORITY_DIR / "citations_needed.json"
MANIFEST_PATH = AUTHORITY_DIR / "corpus_manifest.json"

SEED_AUTHORITIES = {
    "FRCP 4": "https://www.law.cornell.edu/rules/frcp/rule_4",
    "FRCP 8": "https://www.law.cornell.edu/rules/frcp/rule_8",
    "FRCP 9": "https://www.law.cornell.edu/rules/frcp/rule_9",
    "FRCP 11": "https://www.law.cornell.edu/rules/frcp/rule_11",
    "FRCP 12": "https://www.law.cornell.edu/rules/frcp/rule_12",
    "FRCP 13": "https://www.law.cornell.edu/rules/frcp/rule_13",
    "FRCP 14": "https://www.law.cornell.edu/rules/frcp/rule_14",
    "FRCP 15": "https://www.law.cornell.edu/rules/frcp/rule_15",
    "FRCP 18": "https://www.law.cornell.edu/rules/frcp/rule_18",
    "FRCP 19": "https://www.law.cornell.edu/rules/frcp/rule_19",
    "FRCP 20": "https://www.law.cornell.edu/rules/frcp/rule_20",
    "FRCP 23": "https://www.law.cornell.edu/rules/frcp/rule_23",
    "FRCP 24": "https://www.law.cornell.edu/rules/frcp/rule_24",
    "FRCP 26": "https://www.law.cornell.edu/rules/frcp/rule_26",
    "FRCP 41": "https://www.law.cornell.edu/rules/frcp/rule_41",
    "FRCP 50": "https://www.law.cornell.edu/rules/frcp/rule_50",
    "FRCP 55": "https://www.law.cornell.edu/rules/frcp/rule_55",
    "FRCP 56": "https://www.law.cornell.edu/rules/frcp/rule_56",
    "FRCP 59": "https://www.law.cornell.edu/rules/frcp/rule_59",
    "FRCP 65": "https://www.law.cornell.edu/rules/frcp/rule_65",
    "FRE 403": "https://www.law.cornell.edu/rules/fre/rule_403",
    "28 U.S.C. § 1331": "https://www.law.cornell.edu/uscode/text/28/1331",
    "28 U.S.C. § 1332": "https://www.law.cornell.edu/uscode/text/28/1332",
    "28 U.S.C. § 1367": "https://www.law.cornell.edu/uscode/text/28/1367",
    "28 U.S.C. § 1391": "https://www.law.cornell.edu/uscode/text/28/1391",
    "28 U.S.C. § 1404": "https://www.law.cornell.edu/uscode/text/28/1404",
    "28 U.S.C. § 1406": "https://www.law.cornell.edu/uscode/text/28/1406",
    "28 U.S.C. § 1441": "https://www.law.cornell.edu/uscode/text/28/1441",
    "28 U.S.C. § 1446": "https://www.law.cornell.edu/uscode/text/28/1446",
    "U.S. Const. amend. VII": "https://constitution.congress.gov/constitution/amendment-7/",
}

# Constitution Congress currently presents a Cloudflare challenge to non-browser
# clients. The National Archives transcript is the official-source fallback.
SOURCE_FALLBACKS = {
    "U.S. Const. amend. VII": [
        "https://www.archives.gov/founding-docs/bill-of-rights-transcript",
    ],
}

BLOCK_TAGS = {
    "address", "article", "blockquote", "br", "dd", "div", "dl", "dt",
    "figcaption", "figure", "footer", "h1", "h2", "h3", "h4", "h5", "h6",
    "header", "hr", "li", "main", "ol", "p", "pre", "section", "table",
    "tbody", "td", "th", "thead", "tr", "ul",
}


class TextExtractor(HTMLParser):
    """Convert a pre-isolated HTML fragment to readable plain text."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.ignored_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in {"script", "style", "nav", "footer", "aside", "noscript"}:
            self.ignored_depth += 1
        elif not self.ignored_depth and tag in BLOCK_TAGS:
            self.parts.append("\n")

    def handle_endtag(self, tag: str) -> None:
        if tag in {"script", "style", "nav", "footer", "aside", "noscript"}:
            self.ignored_depth = max(0, self.ignored_depth - 1)
        elif not self.ignored_depth and tag in BLOCK_TAGS:
            self.parts.append("\n")

    def handle_data(self, data: str) -> None:
        if not self.ignored_depth:
            self.parts.append(data)

    def text(self) -> str:
        value = html.unescape("".join(self.parts)).replace("\xa0", " ")
        lines = [re.sub(r"[ \t]+", " ", line).strip() for line in value.splitlines()]
        return "\n".join(line for line in lines if line).strip()


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def write_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def canonicalize_citation(citation: str) -> str | None:
    citation = citation.strip()
    for key in SEED_AUTHORITIES:
        if citation == key or citation.startswith(key + "("):
            return key
    return None


def citation_slug(citation_key: str) -> str:
    match = re.fullmatch(r"FRCP (\d+(?:\.\d+)?)", citation_key)
    if match:
        return f"frcp-{match.group(1).replace('.', '-')}"
    match = re.fullmatch(r"FRE (\d+)", citation_key)
    if match:
        return f"fre-{match.group(1)}"
    match = re.fullmatch(r"(\d+) U\.S\.C\. § (\d+[a-z]?)", citation_key)
    if match:
        return f"{match.group(1)}-usc-{match.group(2)}"
    if citation_key == "U.S. Const. amend. VII":
        return "us-const-amend-vii"
    return re.sub(r"[^a-z0-9]+", "-", citation_key.lower()).strip("-")


def extract_citations() -> list[str]:
    citations: set[str] = set()
    paths = glob.glob(str(ROOT / "samples" / "*.json"))
    paths += glob.glob(str(ROOT / "out" / "**" / "*.json"), recursive=True)
    for filename in paths:
        with open(filename, encoding="utf-8") as source:
            data = json.load(source)
        for citation in data.get("citations", []):
            if isinstance(citation, str) and citation.strip():
                citations.add(citation.strip())
    result = sorted(citations)
    write_json(CITATIONS_PATH, result)
    return result


def download(url: str) -> tuple[str, str]:
    request = Request(
        url,
        headers={
            "User-Agent": "VisualMBEPrep-AuthorityCorpus/1.0 (+https://github.com/WmBreck/visual-mbe-prep-claude-fable)",
        },
    )
    with urlopen(request, timeout=45) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        return response.read().decode(charset, "replace"), response.geturl()


def isolate_fragment(citation_key: str, raw_html: str, source_url: str) -> str:
    if "law.cornell.edu/uscode/text/" in source_url:
        match = re.search(r"<text\b[^>]*>(.*?)</text>", raw_html, re.I | re.S)
        if match:
            fragment = match.group(1)
            end = re.search(r"<[^>]+\bclass=[\"'][^\"']*source[-_]?credit", fragment, re.I)
            return fragment[:end.start()] if end else fragment
    if "law.cornell.edu/rules/" in source_url:
        start = re.search(r"<h1\b[^>]*>.*?</h1>", raw_html, re.I | re.S)
        if start:
            remainder = raw_html[start.end():]
            boundaries = [
                match.start()
                for pattern in (
                    r"<h[2-4]\b[^>]*>\s*Notes\s*</h[2-4]>",
                    r"<[^>]+\bclass=[\"'][^\"']*source[-_]?credit",
                    r"<[^>]+\bclass=[\"'][^\"']*note-head",
                    r"<h2\b[^>]*>\s*Rule 4 Notice of a Lawsuit",
                )
                if (match := re.search(pattern, remainder, re.I | re.S))
            ]
            return remainder[:min(boundaries)] if boundaries else remainder
    if citation_key == "U.S. Const. amend. VII" and "archives.gov/" in source_url:
        start = re.search(r"<h[2-4]\b[^>]*>\s*Amendment VII\s*</h[2-4]>", raw_html, re.I | re.S)
        if start:
            remainder = raw_html[start.end():]
            end = re.search(r"<h[2-4]\b", remainder, re.I)
            return remainder[:end.start()] if end else remainder
    raise ValueError(f"no operative-text boundary matched {source_url}")


def clean_source_text(citation_key: str, raw_html: str, source_url: str) -> str:
    fragment = isolate_fragment(citation_key, raw_html, source_url)
    fragment = re.sub(
        r"<a\b[^>]*class=[\"'][^\"']*footnoteRef[^\"']*[\"'][^>]*>.*?</a>",
        "",
        fragment,
        flags=re.I | re.S,
    )
    extractor = TextExtractor()
    extractor.feed(fragment)
    text = extractor.text()
    text = re.sub(r"\n?\(As amended [^)]+\.\)$", "", text).strip()
    if not text:
        raise ValueError("operative-text extraction produced empty text")
    return text


def build_section_map(source_text: str) -> dict[str, int]:
    section_map: dict[str, int] = {}
    for match in re.finditer(r"(?m)^((?:\([A-Za-z0-9]{1,4}\))+)", source_text):
        section_map.setdefault(match.group(1), match.start())
    return section_map


def fetch_authority(citation_key: str) -> tuple[dict[str, object], str | None]:
    urls = [SEED_AUTHORITIES[citation_key], *SOURCE_FALLBACKS.get(citation_key, [])]
    errors: list[str] = []
    for url in urls:
        try:
            raw_html, fetched_url = download(url)
            source_text = clean_source_text(citation_key, raw_html, fetched_url)
            record = {
                "citation_key": citation_key,
                "slug": citation_slug(citation_key),
                "canonical_url": fetched_url,
                "fetched_at": utc_now(),
                "text_hash": hashlib.sha256(source_text.encode("utf-8")).hexdigest(),
                "source_text": source_text,
                "section_map": build_section_map(source_text),
            }
            fallback = fetched_url if fetched_url != SEED_AUTHORITIES[citation_key] else None
            return record, fallback
        except (HTTPError, URLError, TimeoutError, ValueError) as error:
            errors.append(f"{url}: {error}")
    raise RuntimeError("; ".join(errors))


def load_needed_citations() -> list[str]:
    if not CITATIONS_PATH.exists():
        return extract_citations()
    with CITATIONS_PATH.open(encoding="utf-8") as source:
        return json.load(source)


def fetch_corpus() -> tuple[dict[str, object], list[str]]:
    needed = load_needed_citations()
    unresolved = sorted(citation for citation in needed if canonicalize_citation(citation) is None)
    keys = set(SEED_AUTHORITIES)
    keys.update(
        canonical
        for citation in needed
        if (canonical := canonicalize_citation(citation)) is not None
    )
    fetched: list[str] = []
    hash_index: dict[str, str] = {}
    fallbacks: list[str] = []
    failures: list[str] = []
    for citation_key in sorted(keys, key=citation_slug):
        slug = citation_slug(citation_key)
        try:
            record, fallback = fetch_authority(citation_key)
            write_json(AUTHORITY_DIR / f"{slug}.json", record)
            fetched.append(slug)
            hash_index[slug] = str(record["text_hash"])
            if fallback:
                fallbacks.append(f"{citation_key}: {fallback}")
                print(f"FETCHED {citation_key} -> {slug} (fallback: {fallback})")
            else:
                print(f"FETCHED {citation_key} -> {slug}")
        except RuntimeError as error:
            failures.append(citation_key)
            print(f"FAILED {citation_key}: {error}", file=sys.stderr)
    missing = sorted(set(unresolved + failures))
    manifest = {
        "generated_at": utc_now(),
        "fetched": sorted(fetched),
        "missing": missing,
        "hash_index": dict(sorted(hash_index.items())),
    }
    write_json(MANIFEST_PATH, manifest)
    print(f"Manifest: {len(fetched)} fetched, {len(missing)} missing")
    return manifest, fallbacks


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("extract", "fetch"))
    args = parser.parse_args(argv)
    if args.command == "extract":
        citations = extract_citations()
        print(f"Wrote {CITATIONS_PATH.relative_to(ROOT.parent)} ({len(citations)} citations)")
        return 0
    manifest, _ = fetch_corpus()
    return 1 if manifest["missing"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
