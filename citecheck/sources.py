"""Bibliographic sources: arXiv, DBLP and Crossref, with a file cache.

Every HTTP response is saved under data/cache/<source>/, so later runs (and the
demo) work without network. Set CITECHECK_OFFLINE=1 to use the cache only.
"""
import hashlib
import json
import os
import re
import time
import xml.etree.ElementTree as ET

import requests

from .config import CACHE_DIR

USER_AGENT = "CiteCheck/0.1 (student course project; mailto:citecheck@example.com)"
_last_call = {}
MIN_GAP = {"arxiv": 3.0, "dblp": 1.0, "crossref": 1.0}   # seconds between live calls, to be polite


def cached_get(source, url, params):
    key = hashlib.sha1((url + json.dumps(params, sort_keys=True)).encode()).hexdigest()[:16]
    path = CACHE_DIR / source / f"{key}.json"
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))["body"]
    if os.environ.get("CITECHECK_OFFLINE") == "1":
        raise RuntimeError(f"offline mode and no cache for {source} {params}")
    wait = MIN_GAP[source] - (time.time() - _last_call.get(source, 0))
    if wait > 0:
        time.sleep(wait)
    body = None
    for attempt in range(3):
        r = requests.get(url, params=params, headers={"User-Agent": USER_AGENT}, timeout=30)
        _last_call[source] = time.time()
        if r.status_code == 200:
            body = r.text
            break
        if r.status_code in (429, 500, 502, 503, 504):
            time.sleep(5 * (attempt + 1))
            continue
        r.raise_for_status()
    if body is None:
        raise RuntimeError(f"{source} did not answer after 3 tries")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"url": url, "params": params, "body": body}, ensure_ascii=False), encoding="utf-8")
    return body


# ---------- arXiv ----------
ATOM = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}


def _parse_arxiv(xml_text):
    root = ET.fromstring(xml_text)
    out = []
    for e in root.findall("a:entry", ATOM):
        raw_id = (e.findtext("a:id", default="", namespaces=ATOM) or "").rsplit("/abs/", 1)[-1]
        if not raw_id or e.findtext("a:title", default="", namespaces=ATOM).strip() == "Error":
            continue
        arxiv_id = re.sub(r"v\d+$", "", raw_id)
        out.append({
            "source": "arXiv",
            "arxiv_id": arxiv_id,
            "title": " ".join(e.findtext("a:title", default="", namespaces=ATOM).split()),
            "authors": [a.findtext("a:name", default="", namespaces=ATOM) for a in e.findall("a:author", ATOM)],
            "year": int(e.findtext("a:published", default="0000", namespaces=ATOM)[:4]),
            "venue": "arXiv",
            "journal_ref": e.findtext("arxiv:journal_ref", default="", namespaces=ATOM),
            "comment": e.findtext("arxiv:comment", default="", namespaces=ATOM),
            "abstract": " ".join(e.findtext("a:summary", default="", namespaces=ATOM).split()),
        })
    return out


STOP = {"a", "an", "the", "of", "for", "with", "and", "in", "on", "to", "via", "is", "your", "are", "by", "from"}


def arxiv_search(query, n=5):
    words = [w for w in re.findall(r"[A-Za-z0-9]+", query) if w.lower() not in STOP and len(w) > 1]
    q = " AND ".join(f"ti:{w}" for w in words[:8]) if words else query
    body = cached_get("arxiv", "https://export.arxiv.org/api/query", {"search_query": q, "max_results": n})
    return _parse_arxiv(body)


def arxiv_get(arxiv_id):
    body = cached_get("arxiv", "https://export.arxiv.org/api/query", {"id_list": arxiv_id})
    items = _parse_arxiv(body)
    return items[0] if items else None


# ---------- DBLP ----------
def dblp_search(query, n=5):
    body = cached_get("dblp", "https://dblp.org/search/publ/api", {"q": query, "format": "json", "h": n})
    hits = json.loads(body).get("result", {}).get("hits", {}).get("hit", []) or []
    out = []
    for h in hits:
        info = h.get("info", {})
        authors = info.get("authors", {}).get("author", [])
        if isinstance(authors, dict):
            authors = [authors]
        out.append({
            "source": "DBLP",
            "title": info.get("title", "").rstrip("."),
            "authors": [re.sub(r"\s+\d{4}$", "", a.get("text", "")) for a in authors],
            "year": int(info.get("year", 0) or 0),
            "venue": info.get("venue", "") if isinstance(info.get("venue"), str) else ", ".join(info.get("venue", [])),
            "type": info.get("type", ""),
            "doi": info.get("doi", ""),
        })
    return out


# ---------- Crossref ----------
def crossref_search(query, n=5):
    body = cached_get("crossref", "https://api.crossref.org/works", {"query.bibliographic": query, "rows": n})
    items = json.loads(body).get("message", {}).get("items", [])
    out = []
    for it in items:
        year = 0
        for k in ("published-print", "published-online", "issued"):
            parts = it.get(k, {}).get("date-parts", [[None]])
            if parts and parts[0] and parts[0][0]:
                year = int(parts[0][0])
                break
        out.append({
            "source": "Crossref",
            "title": (it.get("title") or [""])[0],
            "authors": [f"{a.get('given', '')} {a.get('family', '')}".strip() for a in it.get("author", [])],
            "year": year,
            "venue": (it.get("container-title") or [""])[0],
            "doi": it.get("DOI", ""),
        })
    return out
