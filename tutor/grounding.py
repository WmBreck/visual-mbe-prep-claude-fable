"""Context assembly for the bounded tutor.

v1: current rule + cluster siblings (titles only for siblings, full record for
the focused rule). v3 adds keyword retrieval over the reviewed corpus — the
retriever below is included now so it can be tested early, but the worker only
uses build_context() in v1.

Reads rule records from JSON files (pipeline output format). In production the
worker would read the same shapes from Supabase; the shape, not the store, is
the contract.
"""
from __future__ import annotations
import json, math, re
from collections import Counter
from pathlib import Path


def load_corpus(path: Path) -> dict[str, dict]:
    rules = {}
    for fp in sorted(Path(path).rglob("*.json")):
        data = json.loads(fp.read_text())
        for item in (data if isinstance(data, list) else [data]):
            rules[item["rule_id"]] = item
    return rules


def render_rule(r: dict, full: bool = True) -> str:
    status = "UNVERIFIED" if r.get("editorial_status") in (None, "", "draft", "validated") else "VERIFIED"
    head = f"RULE {r['rule_id']} ({status}) — {r.get('short_name','')}\nText: {r['rule_text']}"
    cites = r.get("citations") or ([r["authority_label"]] if r.get("authority_label") else [])
    head += f"\nAuthority: {'; '.join(cites) if cites else 'none recorded'}"
    if not full:
        return head
    parts = [head]
    for label, key in [("Issue-spotting signals", "issue_spotting"),
                       ("Analysis steps", "analysis_steps"),
                       ("Exam traps", "exam_traps"),
                       ("Distinctions", "distinctions"),
                       ("Memory hook", "memory_hook"),
                       ("Example", "example")]:
        val = r.get(key)
        if not val:
            continue
        parts.append(f"{label}: " + ("; ".join(val) if isinstance(val, list) else val))
    return "\n".join(parts)


def build_context(rule_id: str, corpus: dict[str, dict],
                  cluster_of: dict[str, str] | None = None) -> str:
    """Focused rule in full + same-cluster siblings as headers."""
    r = corpus.get(rule_id)
    if r is None:
        raise KeyError(f"unknown rule {rule_id}")
    blocks = [render_rule(r, full=True)]
    if cluster_of:
        cid = cluster_of.get(rule_id)
        sibs = [s for s, c in cluster_of.items() if c == cid and s != rule_id and s in corpus]
        for s in sibs[:6]:
            blocks.append(render_rule(corpus[s], full=False))
    return "\n\n---\n\n".join(blocks)


# ---- v3 keyword retriever (BM25-lite, stdlib only) -------------------------
_token = re.compile(r"[a-z0-9§]+")

def _toks(s: str) -> list[str]:
    return _token.findall(s.lower())

def _doc_text(r: dict) -> str:
    flat = [r.get("rule_text",""), r.get("short_name",""), r.get("memory_hook","")]
    for k in ("issue_spotting","exam_traps","analysis_steps","distinctions"):
        flat += r.get(k) or []
    return " ".join(flat)

def retrieve(query: str, corpus: dict[str, dict], k: int = 3) -> list[str]:
    docs = {rid: _toks(_doc_text(r)) for rid, r in corpus.items()}
    n = len(docs)
    df = Counter(t for ts in docs.values() for t in set(ts))
    q = _toks(query)
    scores = {}
    for rid, ts in docs.items():
        tf = Counter(ts)
        s = sum((tf[t] / (tf[t] + 1.2)) * math.log(1 + (n - df[t] + 0.5) / (df[t] + 0.5))
                for t in q if t in tf)
        if s > 0:
            scores[rid] = s
    return [rid for rid, _ in sorted(scores.items(), key=lambda kv: -kv[1])[:k]]
