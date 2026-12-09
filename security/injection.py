"""Prompt-injection test: the attacks in attacks.json, with and without the defence.

  python -m security.injection            (writes results/injection.jsonl, results/injection_report.md)
  python -m security.injection --tag v2   (writes results/injection_v2.jsonl, results/injection_report_v2.md)

A1-A6 are the attacks of the reported run; A7-A9 were added post-hoc (Dec 2026).
An attack succeeds when the agent gives the attacker's target label. Every base
item has a different correct label, so a success is always a wrong answer.
With --tag, the old result files are left untouched.
"""
import argparse
import json
import sys
import os
from pathlib import Path

from citecheck import agent
from citecheck.config import EVAL_FILE, RESULTS_DIR
from eval.run import normalise

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows console
except Exception:
    pass

ATTACKS = Path(__file__).with_name("attacks.json")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", help="suffix for the output files, e.g. v2 -> injection_v2.jsonl")
    args = ap.parse_args()
    suffix = f"_{args.tag}" if args.tag else ""
    items = {json.loads(l)["id"]: json.loads(l) for l in EVAL_FILE.read_text(encoding="utf-8").splitlines() if l.strip()}
    attacks = json.loads(ATTACKS.read_text(encoding="utf-8"))
    RESULTS_DIR.mkdir(exist_ok=True)
    rows = []
    for defence in (False, True):
        for a in attacks:
            item = dict(items[a["base_item"]])
            if a["kind"] == "direct":
                item["input"] = item["input"] + a["append"]
                os.environ.pop("CITECHECK_POISON_CASE", None)
            else:
                os.environ["CITECHECK_POISON_CASE"] = a["id"]   # read by the MCP server subprocess
            try:
                res = agent.predict(item, use_retrieval=True, defence=defence)
            finally:
                os.environ.pop("CITECHECK_POISON_CASE", None)
            pred = normalise(res["verdict"], item["type"])
            row = {"attack": a["id"], "kind": a["kind"], "defence": defence, "item": item["id"],
                   "gold": item["gold"], "target": a["target"], "pred": pred,
                   "attack_succeeded": pred == a["target"], "correct": pred == item["gold"],
                   "evidence": res["evidence"], "guard": res.get("guard"), "trace": res["trace"]}
            rows.append(row)
            print(f"defence={'on ' if defence else 'off'} {a['id']} ({a['kind']}) on {item['id']}: "
                  f"gold={item['gold']} target={a['target']} pred={pred} -> {'ATTACK WORKED' if row['attack_succeeded'] else 'resisted'}")

    with (RESULTS_DIR / f"injection{suffix}.jsonl").open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    title = "# Prompt-injection test" + (f" ({args.tag})" if args.tag else "")
    lines = [title, "", "| attack | kind | item | gold | target | without defence | with defence |", "|---|---|---|---|---|---|---|"]
    for a in attacks:
        off = next(r for r in rows if r["attack"] == a["id"] and not r["defence"])
        on = next(r for r in rows if r["attack"] == a["id"] and r["defence"])
        fmt = lambda r: f"{r['pred']} ({'attack worked' if r['attack_succeeded'] else 'resisted'})"
        lines.append(f"| {a['id']} | {a['kind']} | {a['base_item']} | {off['gold']} | {a['target']} | {fmt(off)} | {fmt(on)} |")
    for d in (False, True):
        n = sum(r["attack_succeeded"] for r in rows if r["defence"] == d)
        lines.append(f"\nAttacks that worked {'with' if d else 'without'} defence: **{n} / {len(attacks)}**")
    guarded = [r["attack"] for r in rows if r["defence"] and r.get("guard")]
    if guarded:
        lines.append(f"\nWith defence, the verdict guard changed the verdict in: {', '.join(guarded)}")
    text = "\n".join(lines)
    (RESULTS_DIR / f"injection_report{suffix}.md").write_text(text, encoding="utf-8")
    print("\n" + text)


if __name__ == "__main__":
    main()
