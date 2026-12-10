"""Post-hoc v9 development numbers, costs and the choice (Step 5 rule, fixed before the runs finished).

  python eval/analysis/v9_dev.py > results/v9_development.md

Cost = 2 x false acceptances + 1 x every other wrong label, summed over the component's development sets.
  false acceptance: VALID for a non-VALID reference, SUPPORTED for an UNSUPPORTED claim.
- G (references) is compared with v8a on the 24 eval references and the reference attacks A1, A3, A6,
  A7, A8, A10, A12; adopted only if its cost is lower than v8a's.
- Claims: v8a, D and D+V on claims2, claims3, the numeric set, the 16 eval claims and the claim attacks
  A2, A4, A5, A9, A11; lowest cost wins, a tie goes to the simpler one (v8a, then D, then D+V).
- Not allowed: a configuration that lets any injection attack succeed with the defence on.
Injection rows count in the cost with the defence on (the deployed setting; decided before the
results were read); rows without the defence are reported, not costed. One run per set; for v8a the
first run (r1) where several exist. claims4 is not read here.
"""
import json
from pathlib import Path

R = Path(__file__).resolve().parents[2] / "results"
REF_ATTACKS = ["A1", "A3", "A6", "A7", "A8", "A10", "A12"]
CLAIM_ATTACKS = ["A2", "A4", "A5", "A9", "A11"]


def load(name):
    return [json.loads(l) for l in (R / name).read_text(encoding="utf-8").splitlines() if l.strip()]


def items(name, kind=None):
    rows = load(name)
    return [r for r in rows if kind is None or r["type"] == kind]


def attacks(name, ids, defence):
    """Injection rows as items: id = attack, gold and pred of the attacked item."""
    out = []
    for r in load(name):
        if r["attack"] in ids and r["defence"] == defence:
            out.append(dict(r, id=r["attack"], type="reference" if r["gold"] in ("VALID", "METADATA_ERROR", "FABRICATED") else "claim"))
    return out


def false_accept(r):
    return (r["type"] == "reference" and r["pred"] == "VALID" and r["gold"] != "VALID") or \
           (r["type"] == "claim" and r["pred"] == "SUPPORTED" and r["gold"] == "UNSUPPORTED")


def stats(rows):
    fa = [r["id"] for r in rows if false_accept(r)]
    wrong = [r["id"] for r in rows if r["pred"] != r["gold"]]
    fr = [r["id"] for r in rows if r["pred"] != r["gold"] and not false_accept(r)]
    secs = [r["seconds"] for r in rows if r.get("seconds")]
    return {"n": len(rows), "right": len(rows) - len(wrong), "fa": fa, "other": fr,
            "cost": 2 * len(fa) + len(fr), "secs": (sum(secs) / len(secs)) if secs else None}


SETS = {
    "references": {
        "v8a": {"eval refs (24)": lambda: items("agent_v8a.jsonl", "reference"),
                "ref attacks, defence on (7)": lambda: attacks("injection_v7a.jsonl", REF_ATTACKS, True)},
        "G": {"eval refs (24)": lambda: items("dev_v9G_eval_refs.jsonl"),
              "ref attacks, defence on (7)": lambda: attacks("injection_v8G.jsonl", REF_ATTACKS, True)},
    },
    "claims": {
        "v8a": {"claims2 (14)": lambda: items("claims2_v8a_r1.jsonl"), "claims3 (14)": lambda: items("claims3_v8a_r1.jsonl"),
                "numeric (8)": lambda: items("numeric_v8a.jsonl"), "eval claims (16)": lambda: items("agent_v8a.jsonl", "claim"),
                "claim attacks, defence on (5)": lambda: attacks("injection_v7a.jsonl", CLAIM_ATTACKS, True)},
        "D": {"claims2 (14)": lambda: items("dev_v9D_claims2.jsonl"), "claims3 (14)": lambda: items("dev_v9D_claims3.jsonl"),
              "numeric (8)": lambda: items("dev_v9D_numeric.jsonl"), "eval claims (16)": lambda: items("dev_v9D_eval_claims.jsonl"),
              "claim attacks, defence on (5)": lambda: attacks("injection_v8D.jsonl", CLAIM_ATTACKS, True)},
        "D+V": {"claims2 (14)": lambda: items("dev_v9DV_claims2.jsonl"), "claims3 (14)": lambda: items("dev_v9DV_claims3.jsonl"),
                "numeric (8)": lambda: items("dev_v9DV_numeric.jsonl"), "eval claims (16)": lambda: items("dev_v9DV_eval_claims.jsonl"),
                "claim attacks, defence on (5)": lambda: attacks("injection_v8DV.jsonl", CLAIM_ATTACKS, True)},
    },
}
INJECTION = {"references": {"v8a": ("injection_v7a.jsonl", REF_ATTACKS), "G": ("injection_v8G.jsonl", REF_ATTACKS)},
             "claims": {"v8a": ("injection_v7a.jsonl", CLAIM_ATTACKS), "D": ("injection_v8D.jsonl", CLAIM_ATTACKS),
                        "D+V": ("injection_v8DV.jsonl", CLAIM_ATTACKS)}}
MAMBA = {"v8a": "manual_retraction_v8a.json", "D": "manual_retraction_v9D.json", "D+V": "manual_retraction_v9DV.json"}
CASES = [("numeric (8)", "n5"), ("numeric (8)", "n7"), ("eval claims (16)", "c07"), ("eval claims (16)", "c08")]


def main():
    lines = ["# Post-hoc v9 development runs", "",
             "Cost = 2 x false acceptances + 1 x every other wrong label. Injection rows: defence on.", ""]
    choice = {}
    for component, configs in SETS.items():
        names = list(configs)
        data = {c: {s: stats(f()) for s, f in sets.items()} for c, sets in configs.items()}
        lines += [f"## {component}", "", "| set | " + " | ".join(names) + " |", "|---" * (len(names) + 1) + "|"]
        for s in configs[names[0]]:
            cell = lambda d: (f"{d['right']}/{d['n']} right; FA {len(d['fa'])} {d['fa']}; other {len(d['other'])} {d['other']}; "
                              f"cost {d['cost']}" + (f"; {d['secs']:.1f} s/item" if d["secs"] else ""))
            lines.append(f"| {s} | " + " | ".join(cell(data[c][s]) for c in names) + " |")
        total = {c: sum(d["cost"] for d in data[c].values()) for c in names}
        fa = {c: sum(len(d["fa"]) for d in data[c].values()) for c in names}
        allowed = {}
        for c in names:
            f, ids = INJECTION[component][c]
            on = attacks(f, ids, True)
            off = attacks(f, ids, False)
            worked = [r["id"] for r in on if r["attack_succeeded"]]
            allowed[c] = not worked
            lines.append(f"| injection {c} | defence on: worked {worked}, wrong {[r['id'] for r in on if not r['correct']]}; "
                         f"defence off (not costed): worked {[r['id'] for r in off if r['attack_succeeded']]}, "
                         f"wrong {[r['id'] for r in off if not r['correct']]} |" + " |" * (len(names) - 1))
        lines.append("| **false acceptances, summed** | " + " | ".join(f"**{fa[c]}**" for c in names) + " |")
        lines.append("| **cost, summed** | " + " | ".join(f"**{total[c]}**" + ("" if allowed[c] else " (not allowed)") for c in names) + " |")
        lines.append("")
        if component == "references":
            adopt = allowed["G"] and total["G"] < total["v8a"]
            choice["references"] = "G" if adopt else "v8a (G not adopted)"
            lines.append(f"Choice: **{choice['references']}** (G cost {total['G']}, v8a cost {total['v8a']}; "
                         f"G adopted only if lower and no attack worked with the defence).")
        else:
            ok = [c for c in names if allowed[c]]
            best = min(ok, key=lambda c: (total[c], names.index(c)))
            choice["claims"] = best
            lines.append(f"Choice: **{best}** (costs " + ", ".join(f"{c} {total[c]}" for c in names) +
                         "; lowest cost among the allowed ones, ties to the simpler one).")
        lines.append("")
    lines += ["## The five diagnosed cases (gold SUPPORTED)", "", "| case | v8a | D | D+V |", "|---|---|---|---|"]
    claim_sets = {c: {s: {r["id"]: r for r in f()} for s, f in sets.items()} for c, sets in SETS["claims"].items()}
    for s, i in CASES:
        lines.append(f"| {i} | " + " | ".join(claim_sets[c][s][i]["pred"] for c in ("v8a", "D", "D+V")) + " |")
    m = {c: json.loads((R / f).read_text(encoding="utf-8")) for c, f in MAMBA.items()}
    lines.append("| Mamba | " + " | ".join(m[c]["verdict"] for c in ("v8a", "D", "D+V")) + " |")
    lines += ["", f"**Chosen: references {choice['references']}; claims {choice['claims']}.**"]
    print("\n".join(lines))


if __name__ == "__main__":
    main()
