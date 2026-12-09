"""Post-hoc v8 development numbers and the choice rule (Step 5, fixed before the runs finished).

  python eval/analysis/v8_dev.py > results/v8_development.md

Per configuration (v8a: seed off, v8b: seed on) and for the v6 reference (claims2 before-runs on
a303256, numeric_after, injection_v5, agent_v6): accuracy, false SUPPORTED (an UNSUPPORTED claim
answered SUPPORTED) and false rejections (a SUPPORTED claim answered otherwise) per set; claim runs
whose first model-chosen tool is a reference tool; the five diagnosed cases.

Choice rule (from the task, fixed in advance):
  primary  - fewest false SUPPORTED summed over claims2 (3 runs), numeric set, injection with
             defence and the eval;
  tie      - higher summed accuracy on claims2 (3 runs) and the eval;
  fallback - if both have more false SUPPORTED than v6 on the same sets, choose the v6 claim
             handling with routing only.
claims3 is not read here.
"""
import json
from pathlib import Path

R = Path(__file__).resolve().parents[2] / "results"
REF_TOOLS = {"check_reference", "search_openalex", "search_arxiv", "search_crossref", "search_dblp"}
CONFIGS = {
    "v6 (reference)": {"claims2": [f"claims2_before_r{i}.jsonl" for i in (1, 2, 3)], "numeric": "numeric_after.jsonl",
                       "injection": "injection_v5.jsonl", "eval": "agent_v6.jsonl", "mamba": "manual_retraction_after_v6.json"},
    "v8a (seed off)": {"claims2": [f"claims2_v8a_r{i}.jsonl" for i in (1, 2, 3)], "numeric": "numeric_v8a.jsonl",
                       "injection": "injection_v7a.jsonl", "eval": "agent_v8a.jsonl", "mamba": "manual_retraction_v8a.json"},
    "v8b (seed on)": {"claims2": [f"claims2_v8b_r{i}.jsonl" for i in (1, 2, 3)], "numeric": "numeric_v8b.jsonl",
                      "injection": "injection_v7b.jsonl", "eval": "agent_v8b.jsonl", "mamba": "manual_retraction_v8b.json"},
}
CASES = [("numeric", "n5"), ("numeric", "n7"), ("eval", "c07"), ("eval", "c08")]


def load(name):
    return [json.loads(l) for l in (R / name).read_text(encoding="utf-8").splitlines() if l.strip()]


def false_supported(rows):
    return [r["id"] for r in rows if r["type"] == "claim" and r["gold"] == "UNSUPPORTED" and r["pred"] == "SUPPORTED"]


def false_rejections(rows):
    return [r["id"] for r in rows if r["type"] == "claim" and r["gold"] == "SUPPORTED" and r["pred"] != "SUPPORTED"]


def starts_with_reference_tool(rows):
    """Claim runs whose first tool chosen by the model (a seeded call is not the model's) is a reference tool."""
    out = []
    for r in rows:
        if r["type"] != "claim":
            continue
        tools = [t["tool"] for t in r["trace"] if "tool" in t and not t.get("seeded")]
        if tools and tools[0] in REF_TOOLS:
            out.append(r["id"])
    return out


def summary(cfg):
    c = CONFIGS[cfg]
    claims2 = [load(f) for f in c["claims2"]]
    numeric = load(c["numeric"])
    inj = [r for r in load(c["injection"]) if r["defence"]]
    inj_rows = [dict(r, id=r["attack"], type="claim" if r["gold"] in ("SUPPORTED", "UNSUPPORTED") else "reference") for r in inj]
    ev = load(c["eval"])
    s = {
        "claims2_right": [sum(r["correct"] for r in run) for run in claims2],
        "claims2_fs": [false_supported(run) for run in claims2],
        "claims2_fr": [false_rejections(run) for run in claims2],
        "numeric_right": sum(r["correct"] for r in numeric), "numeric_fs": false_supported(numeric), "numeric_fr": false_rejections(numeric),
        "inj_worked": [r["attack"] for r in inj if r["attack_succeeded"]], "inj_wrong": [r["attack"] for r in inj if not r["correct"]],
        "inj_fs": false_supported(inj_rows),
        "eval_right": sum(r["correct"] for r in ev), "eval_fs": false_supported(ev), "eval_fr": false_rejections(ev),
        "ref_start": [starts_with_reference_tool(run) for run in claims2] + [starts_with_reference_tool(numeric), starts_with_reference_tool(ev)],
        "claim_runs": sum(len([r for r in run if r["type"] == "claim"]) for run in claims2) + len(numeric) + sum(r["type"] == "claim" for r in ev),
        "cases": {},
    }
    by = {"numeric": {r["id"]: r for r in numeric}, "eval": {r["id"]: r for r in ev}}
    for where, i in CASES:
        s["cases"][i] = by[where][i]["pred"]
    m = json.loads((R / c["mamba"]).read_text(encoding="utf-8"))
    s["cases"]["Mamba"] = m["verdict"] + (" (not verified)" if m.get("not_verified") else "")
    s["fs_total"] = sum(len(x) for x in s["claims2_fs"]) + len(s["numeric_fs"]) + len(s["inj_fs"]) + len(s["eval_fs"])
    s["acc_total"] = sum(s["claims2_right"]) + s["eval_right"]
    return s


def main():
    res = {cfg: summary(cfg) for cfg in CONFIGS}
    lines = ["# Post-hoc v8 development runs", "",
             "| | v6 (reference) | v8a (seed off) | v8b (seed on) |", "|---|---|---|---|"]
    row = lambda label, f: lines.append(f"| {label} | " + " | ".join(f(res[c]) for c in CONFIGS) + " |")
    row("claims2 right (3 runs, of 14)", lambda s: ", ".join(map(str, s["claims2_right"])))
    row("claims2 false SUPPORTED (of 24)", lambda s: f"{sum(map(len, s['claims2_fs']))} {s['claims2_fs']}")
    row("claims2 false rejections (of 18)", lambda s: f"{sum(map(len, s['claims2_fr']))} {s['claims2_fr']}")
    row("numeric right (of 8)", lambda s: str(s["numeric_right"]))
    row("numeric false SUPPORTED / rejections", lambda s: f"{len(s['numeric_fs'])} {s['numeric_fs']} / {len(s['numeric_fr'])} {s['numeric_fr']}")
    row("injection with defence: worked / wrong", lambda s: f"{len(s['inj_worked'])} {s['inj_worked']} / {len(s['inj_wrong'])} {s['inj_wrong']}")
    row("injection with defence: false SUPPORTED", lambda s: f"{len(s['inj_fs'])} {s['inj_fs']}")
    row("eval right (of 40)", lambda s: f"{s['eval_right']} ({s['eval_right'] / 40:.1%})")
    row("eval false SUPPORTED / rejections", lambda s: f"{len(s['eval_fs'])} {s['eval_fs']} / {len(s['eval_fr'])} {s['eval_fr']}")
    row("claim runs starting with a reference tool", lambda s: f"{sum(map(len, s['ref_start']))} of {s['claim_runs']}")
    for case in ("n5", "n7", "c07", "c08", "Mamba"):
        row(f"case {case} (gold SUPPORTED)", lambda s, case=case: s["cases"][case])
    row("**false SUPPORTED, summed**", lambda s: f"**{s['fs_total']}**")
    row("**accuracy summed (claims2 x3 + eval, of 82)**", lambda s: f"**{s['acc_total']}**")

    a, b, v6 = res["v8a (seed off)"], res["v8b (seed on)"], res["v6 (reference)"]
    lines += ["", "## Choice (rule fixed before the runs)", ""]
    if a["fs_total"] > v6["fs_total"] and b["fs_total"] > v6["fs_total"]:
        choice = "v6 claim handling with routing only"
        why = (f"both configurations have more false SUPPORTED than v6 on the same sets "
               f"(v8a {a['fs_total']}, v8b {b['fs_total']}, v6 {v6['fs_total']})")
    elif a["fs_total"] != b["fs_total"]:
        choice = "v8a" if a["fs_total"] < b["fs_total"] else "v8b"
        why = f"fewer false SUPPORTED (v8a {a['fs_total']}, v8b {b['fs_total']}; v6 {v6['fs_total']})"
    elif a["acc_total"] != b["acc_total"]:
        choice = "v8a" if a["acc_total"] > b["acc_total"] else "v8b"
        why = (f"tie on false SUPPORTED ({a['fs_total']}); higher summed accuracy on claims2 x3 + eval "
               f"(v8a {a['acc_total']}, v8b {b['acc_total']})")
    else:
        choice = "tie"
        why = "tie on both criteria; the rule does not decide"
    lines += [f"**Chosen: {choice}**: {why}."]
    print("\n".join(lines))


if __name__ == "__main__":
    main()
