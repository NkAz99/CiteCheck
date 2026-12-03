"""Compare the fields of a cited reference with real bibliographic records.

The LLM extracts the fields (title, author surnames in cited order, year, venue)
from the free-text reference. This module looks the title up in OpenAlex and arXiv
(DBLP blocks scripted access since late 2026)
and checks every field against what it finds. It does not decide the final
label; it returns the checks and a suggestion, and the agent decides.
"""
import re
import unicodedata
from difflib import SequenceMatcher

from . import sources

MATCH_THRESHOLD = 0.80   # below this title similarity, the record is a different paper
SAME_PAPER = 0.90        # records this close to the best match are versions of the same paper
EXACT_TITLE = 0.97       # at or above this, the title counts as correct


def norm_text(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9 ]", " ", s.lower()).split()


def title_sim(a, b):
    return SequenceMatcher(None, " ".join(norm_text(a)), " ".join(norm_text(b))).ratio()


def surname(name):
    """'Hu, E. J.' -> 'hu'; 'Edward J. Hu' -> 'hu'; 'Noah A. Smith' -> 'smith'."""
    name = (name or "").strip()
    if "," in name:
        name = name.split(",")[0]
    else:
        parts = name.split()
        name = parts[-1] if parts else ""
    return "".join(norm_text(name))


def is_initials(name):
    """True for an author entry made only of initials, e.g. 'E. J.', 'P', 'N. F.', 'J.-P.'.
    Such entries are pieces of the first author's name, not separate authors."""
    words = norm_text(name)
    return bool(words) and all(len(w) == 1 for w in words)


def canon_venue(v):
    v = (v or "").lower()
    if not v:
        return ""
    if "corr" in v or "arxiv" in v:
        return "ARXIV"
    if "anthology" in v:   # ACL Anthology is a repository that hosts many venues, not the ACL conference
        return "ACL-ANTHOLOGY"
    if "neurips" in v or "nips" in v or "neural information processing" in v:
        return "NEURIPS"
    if "iclr" in v or "learning representations" in v:
        return "ICLR"
    if "findings" in v and "emnlp" in v:
        return "FINDINGS-EMNLP"
    if "findings" in v and "acl" in v:
        return "FINDINGS-ACL"
    if "emnlp" in v or "empirical methods" in v:
        return "EMNLP"
    if "naacl" in v or "north american" in v:
        return "NAACL"
    if "trans. assoc. comput. linguistics" in v or "tacl" in v or "transactions of the association for computational linguistics" in v:
        return "TACL"
    if "j. mach. learn. res" in v or "jmlr" in v or "journal of machine learning research" in v:
        return "JMLR"
    if re.search(r"\bacl\b", v) or "association for computational linguistics" in v:
        return "ACL"
    if "icml" in v or "international conference on machine learning" in v:
        return "ICML"
    return re.sub(r"[^A-Z0-9]", "", v.upper())


def gather_records(query):
    records = []
    for fn in (sources.openalex_search, sources.arxiv_search):
        try:
            records += fn(query)
        except Exception as e:  # one source failing should not stop the check
            records.append({"source": fn.__name__, "error": str(e)})
    return records


def relaxed_query(title, k=4):
    """First k content words of the title. Search engines require every word, so one
    wrong word in the cited title (e.g. 'Relative' for 'Rotary') can hide the real paper."""
    words = [w for w in re.findall(r"[A-Za-z0-9]+", title) if w.lower() not in sources.STOP]
    return " ".join(words[:k])


def check_reference(title, authors, year, venue, records=None):
    """Return field checks for one reference. `authors` = surnames in cited order (no 'et al.')."""
    if records is None:
        records = gather_records(title)
        best_so_far = max((title_sim(title, r["title"]) for r in records if r.get("title")), default=0)
        if best_so_far < SAME_PAPER:
            records += gather_records(relaxed_query(title))
    good = [r for r in records if "error" not in r and r.get("title")]
    errors = [r for r in records if "error" in r]
    if not good:
        return {"found": False, "best_title_similarity": 0.0, "suggestion": "FABRICATED",
                "note": "No records returned by OpenAlex or arXiv for this title.", "source_errors": errors}

    scored = sorted(((title_sim(title, r["title"]), r) for r in good), key=lambda x: -x[0])
    best_sim, best = scored[0]
    if best_sim < MATCH_THRESHOLD:
        return {"found": False, "best_title_similarity": round(best_sim, 2),
                "closest_record": _short(best), "suggestion": "FABRICATED",
                "note": "No record has a title close enough to the cited title. Try one more search with part of the title before concluding."}

    versions = [r for s, r in scored if title_sim(best["title"], r["title"]) >= SAME_PAPER]
    # every version and every location of the work: preprint and publication years, arXiv and the venue
    years = sorted({y for r in versions for y in [r.get("year")] + list(r.get("all_years", [])) if y})
    venues = sorted({canon_venue(v) for r in versions for v in [r.get("venue")] + list(r.get("all_venues", [])) if v})
    arxiv_rec = next((r for r in versions if r["source"] == "arXiv"), None)
    author_list = (arxiv_rec or max(versions, key=lambda r: len(r.get("authors", []))))["authors"]
    true_surnames = [surname(a) for a in author_list]

    checks = {}
    checks["title"] = {"ok": best_sim >= EXACT_TITLE, "cited": title, "real": best["title"],
                       "similarity": round(best_sim, 3)}
    if best_sim < EXACT_TITLE:
        cited_w, real_w = set(norm_text(title)), set(norm_text(best["title"]))
        checks["title"]["words_only_in_cited"] = sorted(cited_w - real_w)
        checks["title"]["words_only_in_real"] = sorted(real_w - cited_w)

    # post-hoc: drop entries made only of initials (the model sometimes passes "Hu", "E. J." for "Hu, E. J.")
    cited = [surname(a) for a in authors or [] if a and "et al" not in a.lower() and not is_initials(a)]
    author_checks = []
    for i, s in enumerate(cited):
        real = true_surnames[i] if i < len(true_surnames) else None
        author_checks.append({"position": i + 1, "cited": s, "real": real, "ok": s == real})
    checks["authors"] = {"ok": all(a["ok"] for a in author_checks) if author_checks else None,
                         "detail": author_checks, "real_authors": author_list[:8]}

    try:
        y = int(year) if year not in (None, "") else None
    except (TypeError, ValueError):
        y = None
    checks["year"] = {"ok": (y in years) if y else None, "cited": y, "real_years": years}

    cv = canon_venue(venue)
    checks["venue"] = {"ok": (cv in venues) if cv else None, "cited": venue, "real_venues": venues}

    failed = [k for k, v in checks.items() if v["ok"] is False]
    return {
        "found": True,
        "best_title_similarity": round(best_sim, 3),
        "matched_record": _short(best),
        "checks": checks,
        "failed_fields": failed,
        "suggestion": "METADATA_ERROR" if failed else "VALID",
    }


def _short(r):
    keep = ("source", "title", "authors", "year", "venue", "all_years", "all_venues", "arxiv_id", "journal_ref", "comment", "doi")
    out = {k: r[k] for k in keep if r.get(k)}
    if "authors" in out:
        out["authors"] = out["authors"][:8]
    return out
