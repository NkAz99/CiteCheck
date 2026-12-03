"""Score prediction files and compare two systems on the same items.

  python -m eval.compare results/baseline.jsonl results/agent.jsonl --out results/compare_baseline_vs_agent.md

What it reports:
- accuracy of each system with a 95% percentile-bootstrap interval (10,000 resamples of items, seed 0);
- accuracy by item type and on the hard items;
- the paired comparison: items fixed (A wrong, B right) and items broken (A right, B wrong);
- the bootstrap interval of the paired difference (B - A). If it excludes 0, the gain is larger than noise.
- a confusion table (gold x predicted) for each system.
"""
import argparse
import json
import sys
import random
from collections import Counter
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows console
except Exception:
    pass

N_BOOT = 10_000
SEED = 0


def load(path):
    rows = [json.loads(l) for l in Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]
    return {r["id"]: r for r in rows}


def bootstrap_ci(values, n=N_BOOT, seed=SEED):
    """Percentile bootstrap of the mean of 0/1 (or -1/0/1) values."""
    rng = random.Random(seed)
    k = len(values)
    means = sorted(sum(values[rng.randrange(k)] for _ in range(k)) / k for _ in range(n))
    return means[int(0.025 * n)], means[int(0.975 * n) - 1]


def acc_line(name, rows):
    vals = [1 if r["correct"] else 0 for r in rows]
    if not vals:
        return f"| {name} | – | – | 0 |"
    lo, hi = bootstrap_ci(vals)
    return f"| {name} | {sum(vals) / len(vals):.1%} | [{lo:.1%}, {hi:.1%}] | {len(vals)} |"


def confusion(rows):
    labels = ["VALID", "METADATA_ERROR", "FABRICATED", "SUPPORTED", "UNSUPPORTED", "INVALID"]
    c = Counter((r["gold"], r["pred"]) for r in rows)
    used_gold = [l for l in labels if any(g == l for g, _ in c)]
    used_pred = [l for l in labels if any(p == l for _, p in c)]
    out = ["| gold \\ pred | " + " | ".join(used_pred) + " |", "|---|" + "---|" * len(used_pred)]
    for g in used_gold:
        out.append(f"| {g} | " + " | ".join(str(c[(g, p)]) for p in used_pred) + " |")
    return "\n".join(out)


def report_one(name, data):
    rows = list(data.values())
    lines = [f"### {name}", "", "| subset | accuracy | 95% CI | n |", "|---|---|---|---|",
             acc_line("all", rows),
             acc_line("reference", [r for r in rows if r["type"] == "reference"]),
             acc_line("claim", [r for r in rows if r["type"] == "claim"]),
             acc_line("hard", [r for r in rows if r["hard"]]),
             "", confusion(rows), ""]
    errors = sum(1 for r in rows if r.get("error"))
    if errors:
        lines.append(f"Runs that crashed: {errors}\n")
    return "\n".join(lines)


def paired(name_a, a, name_b, b):
    ids = sorted(set(a) & set(b))
    diffs, fixed, broken = [], [], []
    for i in ids:
        ca, cb = a[i]["correct"], b[i]["correct"]
        diffs.append(int(cb) - int(ca))
        if cb and not ca:
            fixed.append(i)
        if ca and not cb:
            broken.append(i)
    lo, hi = bootstrap_ci(diffs)
    mean = sum(diffs) / len(diffs)
    verdict = "the interval excludes 0, so the difference is larger than noise" if lo > 0 or hi < 0 else \
        "the interval includes 0, so the difference is within noise"
    return "\n".join([
        f"## Paired comparison: {name_a} -> {name_b} ({len(ids)} shared items)", "",
        f"- Fixed ({name_a} wrong, {name_b} right): **{len(fixed)}** {fixed}",
        f"- Broken ({name_a} right, {name_b} wrong): **{len(broken)}** {broken}",
        f"- Accuracy difference ({name_b} - {name_a}): **{mean:+.1%}**, 95% bootstrap CI [{lo:+.1%}, {hi:+.1%}]: {verdict}.",
        "",
    ])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("a", help="prediction file of system A (e.g. the baseline)")
    ap.add_argument("b", nargs="?", help="prediction file of system B (optional)")
    ap.add_argument("--out", help="write the report to this markdown file")
    args = ap.parse_args()

    a = load(args.a)
    name_a = Path(args.a).stem
    parts = [f"# Evaluation report", "", report_one(name_a, a)]
    if args.b:
        b = load(args.b)
        name_b = Path(args.b).stem
        parts += [report_one(name_b, b), paired(name_a, a, name_b, b)]
    text = "\n".join(parts)
    print(text)
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
