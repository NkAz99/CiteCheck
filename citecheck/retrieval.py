"""Retrieval over the full text of the cited papers.

Build the index once (downloads the PDFs from arXiv, extracts text, splits it
into overlapping chunks, embeds them with a local Ollama embedding model):

  python -m citecheck.retrieval build

Then `search(arxiv_id, query)` returns the most similar chunks of that paper.
A paper that is not in the index yet is indexed on first use (download, chunk,
embed, save), so search_paper works for any arXiv paper with a PDF.
"""
import json
import os
import re
import sys
import time
from pathlib import Path

import numpy as np
import requests

from .config import EMBED_MODEL, EVAL_FILE, INDEX_DIR, PDF_DIR
from .llm import embed
from .numbers import retrieval_values

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows console
except Exception:
    pass

CHUNK_CHARS = 900
OVERLAP = 200
# nomic-embed-text was trained with these task prefixes
DOC_PREFIX = "search_document: "
QUERY_PREFIX = "search_query: "
# post-hoc v7: added to a chunk's cosine score for every number of the query it contains, so a
# chunk with the exact numbers (often a table) enters the top k. Fixed before any v7 run.
NUMBER_BOOST = 0.1


def safe_id(arxiv_id):
    return arxiv_id.replace("/", "_")


# new-style (2106.09685, 2106.09685v2) and old-style (cs/0112017, hep-th/9901001) arXiv ids
ARXIV_ID = re.compile(r"^(\d{4}\.\d{4,5}|[a-z][a-z.-]*/\d{7})(v\d+)?$", re.IGNORECASE)


def log(msg):
    """Progress messages go to stderr: in the MCP server, stdout carries the protocol."""
    print(f"[retrieval] {msg}", file=sys.stderr, flush=True)


def download_pdf(arxiv_id):
    path = PDF_DIR / f"{safe_id(arxiv_id)}.pdf"
    if path.exists() and path.stat().st_size > 10_000:
        return path
    path.parent.mkdir(parents=True, exist_ok=True)
    r = requests.get(f"https://arxiv.org/pdf/{arxiv_id}", timeout=60,
                     headers={"User-Agent": "CiteCheck/0.1 (student course project)"})
    r.raise_for_status()
    if not r.content.startswith(b"%PDF"):
        raise RuntimeError(f"arXiv returned no PDF for {arxiv_id}")
    path.write_bytes(r.content)
    time.sleep(3)  # arXiv asks for a pause between downloads
    return path


def pdf_chunks(path):
    import pymupdf
    chunks = []
    with pymupdf.open(path) as doc:
        for page_no, page in enumerate(doc, 1):
            text = " ".join(page.get_text().split())
            start = 0
            while start < len(text):
                piece = text[start:start + CHUNK_CHARS]
                if len(piece) > 100:
                    chunks.append({"page": page_no, "text": piece})
                start += CHUNK_CHARS - OVERLAP
    return chunks


def build_one(arxiv_id):
    out_json = INDEX_DIR / f"{safe_id(arxiv_id)}.json"
    out_npy = INDEX_DIR / f"{safe_id(arxiv_id)}.npy"
    if out_json.exists() and out_npy.exists():
        return "cached"
    chunks = pdf_chunks(download_pdf(arxiv_id))
    vecs = []
    for i in range(0, len(chunks), 32):
        vecs += embed([DOC_PREFIX + c["text"] for c in chunks[i:i + 32]], EMBED_MODEL)
    mat = np.array(vecs, dtype=np.float32)
    mat /= np.linalg.norm(mat, axis=1, keepdims=True) + 1e-9
    INDEX_DIR.mkdir(parents=True, exist_ok=True)
    np.save(out_npy, mat)
    out_json.write_text(json.dumps(chunks, ensure_ascii=False), encoding="utf-8")
    return f"{len(chunks)} chunks"


def ensure_index(arxiv_id):
    """Build the index of a paper that is not indexed yet. Returns an error string, or None if ready.

    Used by search() so that search_paper works beyond the 15 papers built in advance.
    The arXiv pause between downloads is kept (download_pdf). Offline mode never downloads."""
    if (INDEX_DIR / f"{safe_id(arxiv_id)}.json").exists():
        return None
    if not ARXIV_ID.match(arxiv_id or ""):
        return f"'{arxiv_id}' is not an arXiv id"
    if os.environ.get("CITECHECK_OFFLINE") == "1":
        return f"paper {arxiv_id} is not in the index (offline mode: no download)"
    t0 = time.time()
    try:
        result = build_one(arxiv_id)
    except Exception as e:
        log(f"could not index {arxiv_id}: {type(e).__name__}: {e}")
        return f"could not index paper {arxiv_id}: {type(e).__name__}: {e}"
    log(f"indexed {arxiv_id} on the fly: {result} in {time.time() - t0:.1f} s")
    return None


def search(arxiv_id, query, k=4):
    """Top-k passages of one paper for the query. Raises LookupError if the paper cannot be indexed."""
    error = ensure_index(arxiv_id)
    if error:
        raise LookupError(error)
    out_json = INDEX_DIR / f"{safe_id(arxiv_id)}.json"
    out_npy = INDEX_DIR / f"{safe_id(arxiv_id)}.npy"
    chunks = json.loads(out_json.read_text(encoding="utf-8"))
    mat = np.load(out_npy)
    q = np.array(embed([QUERY_PREFIX + query], EMBED_MODEL)[0], dtype=np.float32)
    q /= np.linalg.norm(q) + 1e-9
    scores = mat @ q
    matched = number_matches(query, chunks)
    top = np.argsort(-(scores + NUMBER_BOOST * matched))[:k]
    hits = []
    for i in top:
        hit = {"page": chunks[i]["page"], "score": round(float(scores[i]), 3), "text": chunks[i]["text"]}
        if matched[i]:
            hit["numbers_matched"] = int(matched[i])   # this chunk was boosted
        hits.append(hit)
    return hits


def number_matches(query, chunks):
    """For each chunk, how many of the query's numbers (percent, multiplier, decimal) it contains."""
    wanted = retrieval_values(query)
    if not wanted:
        return np.zeros(len(chunks))
    return np.array([len(wanted & retrieval_values(c["text"])) for c in chunks], dtype=np.float32)


def claim_papers(eval_file=EVAL_FILE):
    ids = []
    for line in Path(eval_file).read_text(encoding="utf-8").splitlines():
        if line.strip():
            item = json.loads(line)
            if item["type"] == "claim" and item.get("paper") and item["paper"] not in ids:
                ids.append(item["paper"])
    return ids


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "build":
        ids = sys.argv[2:] or claim_papers()
        for pid in ids:
            try:
                print(pid, build_one(pid), flush=True)
            except Exception as e:
                print(pid, "FAILED:", e, flush=True)
    else:
        print(__doc__)
