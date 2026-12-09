"""Check a whole reference list with the CiteCheck agent and write a Markdown report.

  python -m citecheck.check_list examples/refs_example.txt --out report.md

Input: a text file with one item per line.
- a reference:  Hu, E. J. et al. (2022). LoRA: Low-Rank Adaptation of Large Language Models. ICLR.
- a claim:      CLAIM | 2106.09685 | Hu et al. (2022) reduce trainable parameters by 10,000 times.
- blank lines and lines starting with # are skipped.
Every item runs through the agent with the injection defence and the verdict guard on.
Without --out the report is printed.
"""
import argparse
import sys
import time
from collections import Counter
from datetime import date
from pathlib import Path

from . import agent
from .config import MODEL

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows console
except Exception:
    pass


def parse_line(line, no):
    """Turn one input line into an agent item, or None for a blank/comment line."""
    text = line.strip()
    if not text or text.startswith("#"):
        return None
    if text.upper().startswith("CLAIM") and "|" in text:
        parts = [p.strip() for p in text.split("|", 2)]
        if len(parts) != 3 or not parts[1] or not parts[2]:
            raise ValueError(f"line {no}: a claim line must be 'CLAIM | <arXiv id> | <claim text>'")
        return {"id": f"line{no}", "type": "claim", "paper": parts[1], "input": parts[2]}
    return {"id": f"line{no}", "type": "reference", "input": text}


def read_items(path):
    items = []
    for no, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        item = parse_line(line, no)
        if item:
            items.append(item)
    return items


def cell(text, limit):
    """One Markdown table cell: single line, no pipes, cut to `limit` characters."""
    text = " ".join(str(text or "").split()).replace("|", "\\|")
    return text if len(text) <= limit else text[:limit - 1] + "…"


def check(items):
    """Run the agent on every item. A crash on one item is reported, not fatal."""
    results = []
    for n, item in enumerate(items, 1):
        t0 = time.time()
        try:
            res = agent.predict(item)  # defence (and so the verdict guard) on by default
        except Exception as e:
            res = {"verdict": "ERROR", "evidence": f"{type(e).__name__}: {e}", "steps": 0, "guard": None}
        res["seconds"] = round(time.time() - t0, 1)
        results.append(res)
        print(f"[{n}/{len(items)}] {res['verdict'] or '(none)'}  {cell(item['input'], 70)}  ({res['seconds']} s)", flush=True)
    return results


def report(path, items, results):
    lines = [f"# CiteCheck report: {Path(path).name}", "",
             f"{len(items)} items, checked on {date.today().isoformat()} with {MODEL} "
             "(injection defence and verdict guard on). Verdicts are a help for your own check, "
             "not a replacement for reading the paper.", "",
             "| no. | type | input | verdict | evidence | steps | guard |", "|---|---|---|---|---|---|---|"]
    for n, (item, res) in enumerate(zip(items, results), 1):
        kind = "claim " + item["paper"] if item["type"] == "claim" else "reference"
        lines.append(f"| {n} | {kind} | {cell(item['input'], 90)} | **{res['verdict'] or '(none)'}** | "
                     f"{cell(res['evidence'], 220)} | {res['steps']} | {cell(res.get('guard'), 90)} |")
    counts = Counter(res["verdict"] or "(none)" for res in results)
    lines += ["", "## Counts per label", "", "| label | count |", "|---|---|"]
    lines += [f"| {label} | {count} |" for label, count in counts.most_common()]
    guarded = sum(1 for res in results if res.get("guard"))
    lines += ["", f"The verdict guard changed {guarded} verdict(s). NOT_FOUND means no verdict within the step limit "
              "(treat it as FABRICATED until you have checked it yourself)."]
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check a reference list (one reference or CLAIM line per line).")
    ap.add_argument("file", help="text file with one reference per line; claims as 'CLAIM | <arXiv id> | <text>'")
    ap.add_argument("--out", help="write the Markdown report to this file (default: print it)")
    args = ap.parse_args(argv)
    try:
        items = read_items(args.file)
    except ValueError as e:
        ap.error(str(e))
    if not items:
        ap.error("no references or claims in the file")
    text = report(args.file, items, check(items))
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
        print(f"Report written to {args.out}")
    else:
        print("\n" + text)


if __name__ == "__main__":
    main()
