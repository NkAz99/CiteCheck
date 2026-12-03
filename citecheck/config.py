"""Shared settings. Override any of them with environment variables."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# The same chat model is used by the baseline and by the agent.
MODEL = os.environ.get("CITECHECK_MODEL", "qwen2.5:7b")
EMBED_MODEL = os.environ.get("CITECHECK_EMBED_MODEL", "nomic-embed-text")

# Deterministic decoding so runs can be repeated.
LLM_OPTIONS = {"temperature": 0, "seed": 0, "num_ctx": 8192}

MAX_STEPS = int(os.environ.get("CITECHECK_MAX_STEPS", "6"))

DATA_DIR = ROOT / "data"
CACHE_DIR = DATA_DIR / "cache"      # API responses (committed, so runs work offline)
PDF_DIR = DATA_DIR / "pdfs"         # downloaded papers (not committed)
INDEX_DIR = DATA_DIR / "index"      # chunk embeddings (not committed, rebuildable)
EVAL_FILE = ROOT / "eval" / "data" / "eval.jsonl"
RESULTS_DIR = ROOT / "results"

# Labels per item type.
LABELS = {
    "reference": ["VALID", "METADATA_ERROR", "FABRICATED"],
    "claim": ["SUPPORTED", "UNSUPPORTED"],
}
