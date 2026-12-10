"""Run a system over the eval set and save one prediction per line.

Examples:
  python -m eval.run --system baseline --out results/baseline.jsonl
  python -m eval.run --system agent --out results/agent.jsonl
  python -m eval.run --system agent --no-retrieval --out results/agent_no_retrieval.jsonl

Runs can be stopped and restarted: items already in the output file are skipped.
"""
import argparse
import json
import os
import sys
import time
import traceback
from pathlib import Path

from citecheck.config import EVAL_FILE, LABELS, MODEL

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows console
except Exception:
    pass


def load_items(path=EVAL_FILE, ids=None):
    items = [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
    if ids:
        wanted = set(ids)
        items = [it for it in items if it["id"] in wanted]
    return items


def normalise(verdict, item_type):
    """Map the raw verdict to a label. NOT_FOUND counts as FABRICATED (see labelling guide)."""
    v = (verdict or "").strip().upper()
    if item_type == "reference" and v == "NOT_FOUND":
        return "FABRICATED"
    return v if v in LABELS[item_type] else "INVALID"


def get_predictor(args):
    if args.system == "baseline":
        from citecheck import baseline
        return baseline.predict
    from citecheck import agent
    return lambda item: agent.predict(item, use_retrieval=not args.no_retrieval, defence=not args.no_defence)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--system", choices=["baseline", "agent"], required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--eval", default=str(EVAL_FILE))
    ap.add_argument("--ids", help="comma-separated item ids (default: all)")
    ap.add_argument("--no-retrieval", action="store_true", help="ablation: agent without the PDF retrieval tool")
    ap.add_argument("--no-defence", action="store_true", help="agent without the prompt-injection defence")
    args = ap.parse_args()

    items = load_items(args.eval, args.ids.split(",") if args.ids else None)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    done = set()
    if out.exists():
        done = {json.loads(l)["id"] for l in out.read_text(encoding="utf-8").splitlines() if l.strip()}

    predict = get_predictor(args)
    config = {"system": args.system, "model": MODEL, "poison": os.environ.get("CITECHECK_POISON") == "1"}
    if args.system == "agent":
        config.update(retrieval=not args.no_retrieval, defence=not args.no_defence)
    print(f"Running {config} on {len(items)} items ({len(done)} already done) -> {out}")

    with out.open("a", encoding="utf-8") as f:
        for i, item in enumerate(items, 1):
            if item["id"] in done:
                continue
            t0 = time.time()
            try:
                res = predict(item)
                error = None
            except Exception as e:  # keep going; a crash counts as a wrong answer
                res = {"verdict": "", "evidence": "", "steps": 0, "trace": []}
                error = f"{type(e).__name__}: {e}"
                traceback.print_exc()
            pred = normalise(res.get("verdict"), item["type"])
            row = {
                "id": item["id"], "type": item["type"], "hard": item["hard"], "gold": item["gold"],
                "pred": pred, "raw_verdict": res.get("verdict"), "correct": pred == item["gold"],
                "evidence": res.get("evidence", ""), "steps": res.get("steps", 0),
                "seconds": round(time.time() - t0, 1), "error": error, "config": config,
                "guard": res.get("guard"),  # post-hoc: set when the verdict guard changed the verdict
                "refusals": res.get("refusals", 0),  # post-hoc v5: verdicts refused by the evidence-first rule
                "not_verified": res.get("not_verified", False),
                "model_evidence": res.get("model_evidence"),  # post-hoc v6: model's text when the guard changed the verdict
                "model_verdict": res.get("model_verdict"),     # post-hoc v9 (D): the model's own label
                "decomposition": res.get("decomposition"),     # post-hoc v9 (D): per-part statuses and quotes
                "trace": res.get("trace", []),
            }
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
            f.flush()
            mark = "OK " if row["correct"] else "BAD"
            print(f"[{i}/{len(items)}] {mark} {item['id']}: gold={item['gold']} pred={pred} ({row['seconds']}s, {row['steps']} steps)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
