"""Per-item report over repeated runs of the same set (post-hoc v7).

  python -m eval.runs_report results/claims2_before_r1.jsonl results/claims2_before_r2.jsonl \
      results/claims2_before_r3.jsonl --title "claims2 before" --out results/claims2_before_report.md

  # before/after: give both groups, separated by --after
  python -m eval.runs_report BEFORE1 BEFORE2 BEFORE3 --after AFTER1 AFTER2 AFTER3 --out report.md

For every item: gold, the label of each run, how many runs were right, guard notes, refusals,
and a flag when the evidence mentions a year (arXiv v1 and conference years differ; both count
as correct under the labelling guide). Per run: accuracy and the number of false SUPPORTED
answers (an UNSUPPORTED claim accepted).
"""
import argparse
import json
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows console
except Exception:
    pass

YEAR = re.compile(r"\b(19|20)\d{2}\b")
ARXIV_ID = re.compile(r"\b\d{4}\.\d{4,5}\b")      # 2010.11929 is an arXiv id, not a year
CITED = re.compile(r"\((19|20)\d{2}\)")          # the year cited in the claim, e.g. (2023)


def load(path):
    return {r["id"]: r for r in map(json.loads, Path(path).read_text(encoding="utf-8").splitlines()) if r}


def group_lines(name, runs, ids=True):
    """Accuracy and false SUPPORTED answers of each run in one group."""
    lines = [f"| {name} run | accuracy | false SUPPORTED (wrong claim accepted) | false UNSUPPORTED (true claim rejected) |",
             "|---|---|---|---|"]
    for k, run in enumerate(runs, 1):
        rows = list(run.values())
        right = sum(r["correct"] for r in rows)
        fs = [r["id"] for r in rows if r["gold"] == "UNSUPPORTED" and r["pred"] == "SUPPORTED"]
        fu = [r["id"] for r in rows if r["gold"] == "SUPPORTED" and r["pred"] != "SUPPORTED"]
        if not ids:  # counts only (summary-only mode)
            fs, fu = len(fs) * [None], len(fu) * [None]
        shown = (lambda x: f" {x}") if ids else (lambda x: "")
        lines.append(f"| r{k} | {right}/{len(rows)} ({right / len(rows):.1%}) | {len(fs)}{shown(fs)} | {len(fu)}{shown(fu)} |")
    return lines


def item_cell(runs, i):
    preds = [run[i]["pred"] for run in runs]
    right = sum(run[i]["correct"] for run in runs)
    return " / ".join(p.replace("UNSUPPORTED", "UNSUP").replace("SUPPORTED", "SUP") for p in preds), f"{right}/{len(runs)}"


def notes(runs, i):
    out = []
    for k, run in enumerate(runs, 1):
        r = run[i]
        bits = []
        if r.get("guard"):
            bits.append(f"guard: {r['guard']}")
        if r.get("refusals"):
            bits.append(f"{r['refusals']} refusal(s)")
        text = ARXIV_ID.sub(" ", r.get("evidence", "") + " " + (r.get("model_evidence") or ""))  # 2010.11929 is not a year
        years = sorted(set(m.group(0) for m in YEAR.finditer(text)))
        if years:
            cited = YEAR.search(CITED.search(r.get("input", "")).group(0)).group(0) if CITED.search(r.get("input", "")) else "?"
            bits.append(f"evidence mentions year {', '.join(years)} (claim cites {cited})")
        if bits:
            out.append(f"r{k}: " + "; ".join(bits))
    return " · ".join(out).replace("|", "\\|")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("before", nargs="+", help="run files of the first group")
    ap.add_argument("--after", nargs="*", default=[], help="run files of the second group (optional)")
    ap.add_argument("--title", default="Repeated runs")
    ap.add_argument("--set", help="the item file, to show the year each claim cites (run rows do not store the text)")
    ap.add_argument("--out")
    ap.add_argument("--summary-only", action="store_true",
                    help="only the per-run lines, no per-item table (post-hoc v8: for the claims3 test set)")
    args = ap.parse_args()
    before = [load(p) for p in args.before]
    after = [load(p) for p in args.after]
    if args.set:  # copy the claim text into the rows so notes() can read the cited year
        inputs = {it["id"]: it["input"] for it in map(json.loads, Path(args.set).read_text(encoding="utf-8").splitlines()) if it}
        for run in before + after:
            for i, r in run.items():
                r["input"] = inputs.get(i, "")
    ids = list(before[0])
    lines = [f"# {args.title}", "", "Files: " + ", ".join(args.before + args.after), ""]
    lines += group_lines("before" if after else "", before, not args.summary_only) + [""]
    if after:
        lines += group_lines("after", after, not args.summary_only) + [""]
    if args.summary_only:
        text = "\n".join(lines) + "\n"
        print(text)
        if args.out:
            Path(args.out).write_text(text, encoding="utf-8")
        return
    head = "| item | gold | before (runs) | right |" + (" after (runs) | right |" if after else "") + " notes |"
    lines += [head, "|---" * (head.count("|") - 1) + "|"]
    for i in ids:
        gold = before[0][i]["gold"]
        b, br = item_cell(before, i)
        row = f"| {i} | {gold} | {b} | {br} |"
        if after:
            a, ar = item_cell(after, i)
            row += f" {a} | {ar} |"
        n = notes(before, i)
        if after:
            na = notes(after, i)
            n = ("before " + n if n else "") + (" ‖ after " + na if na else "")
        lines.append(row + f" {n} |")
    text = "\n".join(lines) + "\n"
    print(text)
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
