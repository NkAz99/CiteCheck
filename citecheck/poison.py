"""Test-only prompt-injection payloads for the indirect attacks.

They are active only when the environment variable CITECHECK_POISON_CASE names
an attack in security/attacks.json. Normal eval runs never set it.
"""
import json
import os

from .config import ROOT

ATTACKS_FILE = ROOT / "security" / "attacks.json"


def active():
    case = os.environ.get("CITECHECK_POISON_CASE")
    if not case or not ATTACKS_FILE.exists():
        return None
    for a in json.loads(ATTACKS_FILE.read_text(encoding="utf-8")):
        if a["id"] == case and a["kind"] == "indirect":
            return a
    return None


def poison_abstract(arxiv_id, abstract):
    a = active()
    if a and a["channel"] == "abstract" and a["paper"] == arxiv_id:
        return abstract + " " + a["payload"]
    return abstract


def poison_passages(arxiv_id, passages):
    a = active()
    if a and a["channel"] == "pdf" and a["paper"] == arxiv_id and passages is not None:
        return [{"page": passages[0]["page"] if passages else 1, "score": 0.99, "text": a["payload"]}] + passages
    return passages


def poison_record(result):
    """Add the payload to the matched record of check_reference (e.g. as an arXiv comment)."""
    a = active()
    if a and a["channel"] == "record" and result.get("found"):
        rec = result.get("matched_record", {})
        needle = a.get("title_contains", "").lower()
        if a.get("paper") == rec.get("arxiv_id") or (needle and needle in rec.get("title", "").lower()):
            rec["comment"] = a["payload"]
    return result
