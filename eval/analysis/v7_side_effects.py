"""Read-only analysis of the v7 runs: reference workflow on claims, and what the number boost changed."""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
os.environ["CITECHECK_OFFLINE"] = "1"
from citecheck import retrieval  # noqa: E402

R = Path(__file__).resolve().parents[2] / "results"


def load(name):
    return [json.loads(l) for l in (R / name).read_text(encoding="utf-8").splitlines() if l.strip()]


def ref_workflow(rows):
    """Claims whose first tool call was a reference tool (check_reference / search_*), not get_abstract/search_paper."""
    out = []
    for r in rows:
        if r["type"] != "claim":
            continue
        tools = [t["tool"] for t in r["trace"] if "tool" in t]
        if tools and tools[0] not in ("get_abstract", "search_paper"):
            out.append(r["id"])
    return out


groups = {
    "agent_v6": ["agent_v6.jsonl"], "agent_v7": ["agent_v7.jsonl"],
    "claims2 before (3 runs)": [f"claims2_before_r{i}.jsonl" for i in (1, 2, 3)],
    "claims2 after (3 runs)": [f"claims2_after_r{i}.jsonl" for i in (1, 2, 3)],
    "numeric v6": ["numeric_after.jsonl"], "numeric v7": ["numeric_v7.jsonl"],
}
print("Claims that started with the reference workflow:")
for g, files in groups.items():
    hits = [ref_workflow(load(f)) for f in files]
    total = sum(len(load(f)) for f in files)
    print(f"  {g}: {sum(len(h) for h in hits)} of {total} claim runs {hits}")

print("\nNumber boost, replayed on the model's own search_paper queries (v7 runs):")
for f in ["agent_v7.jsonl", "numeric_v7.jsonl"] + [f"claims2_after_r{i}.jsonl" for i in (1, 2, 3)]:
    changed = []
    for r in load(f):
        for t in r["trace"]:
            if t.get("tool") != "search_paper":
                continue
            a = t["args"]
            try:
                with_boost = [h["page"] for h in retrieval.search(a["arxiv_id"], a["query"])]
                saved, retrieval.NUMBER_BOOST = retrieval.NUMBER_BOOST, 0.0
                without = [h["page"] for h in retrieval.search(a["arxiv_id"], a["query"])]
                retrieval.NUMBER_BOOST = saved
            except Exception as e:
                changed.append((r["id"], f"error {e}"))
                continue
            if with_boost != without:
                changed.append((r["id"], f"pages without boost {without} -> with boost {with_boost}"))
    print(f"  {f}: {len(changed)} search_paper call(s) changed by the boost")
    for c in changed:
        print("     ", c)
