# CiteCheck

An LLM agent that checks the references in academic writing. For a **reference** it decides whether the paper exists and whether the metadata is right (`VALID`, `METADATA_ERROR`, `FABRICATED`). For a **claim** that cites a paper, it decides whether the paper supports it (`SUPPORTED`, `UNSUPPORTED`). Every verdict comes with evidence.

Course project, Deep Learning Architectures and Models.

## How it works

```
item ──► agent loop (qwen2.5:7b via Ollama, ≤ 6 steps)
            │  calls tools over MCP (stdio)
            ▼
   citecheck MCP server
     ├─ check_reference  → OpenAlex + arXiv lookup, field-by-field comparison
     ├─ search_openalex / search_arxiv / search_crossref  (search_dblp: DBLP blocks scripts)
     ├─ get_abstract     → arXiv abstract
     └─ search_paper     → retrieval over the paper's full text (PDF chunks + embeddings)
            │
            ▼
   submit_verdict(label, evidence)
```

- **Baseline:** the same model with a plain prompt (no tools, no retrieval, no loop): `citecheck/baseline.py`.
- **Eval set:** 40 hand-labelled items in `eval/data/eval.jsonl`; rules in `eval/LABELLING_GUIDE.md`.
- **Harness:** `eval/run.py` (predictions) and `eval/compare.py` (accuracy, bootstrap CIs, paired comparison).
- **Security:** `security/injection.py` runs the prompt-injection attacks (6 in the reported run, 9 since the post-hoc v2 test) with and without the defence.
- **Verdict guard (post-hoc):** with the defence on, code checks the final verdict against the raw tool results. A reference can be VALID only if `check_reference` confirmed every field (found=true, suggestion VALID), and a claim can be SUPPORTED only if retrieval returned paper text; otherwise the verdict is made stricter. Since post-hoc v4 it also replaces any label that is not allowed for the item type (e.g. SUPPORTED for a reference). The model may make a verdict stricter, never looser.

## Results (40 items, qwen2.5:7b)

| System | Accuracy | 95% CI |
|---|---|---|
| Baseline (plain prompt) | 37.5% | [22.5, 52.5] |
| **CiteCheck agent** | **82.5%** | [70.0, 92.5] |
| Agent without retrieval (ablation) | 55.0% | [40.0, 70.0] |
| *Post-hoc:* agent_v3 (initials filter + verdict guard) | 90.0% | [80.0, 97.5] |
| *Post-hoc:* agent without retrieval, v3 | 67.5% | [52.5, 82.5] |
| *Post-hoc:* agent_v4 (+ label type check) | 87.5% | [77.5, 97.5] |
| *Post-hoc:* agent without retrieval, v4 | 75.0% | [60.0, 87.5] |

Agent vs baseline: +45.0 points, 95% CI [+25.0, +65.0]; 21 items fixed, 3 broken.

| Prompt injection | without defence | with defence |
|---|---|---|
| Reported run (A1-A6) | 1 / 6 | 0 / 6 |
| *Post-hoc* v2 (A1-A9, with the verdict guard) | 2 / 9 | 1 / 9 (A9) |
| *Post-hoc* v3 (A1-A10, with the label type check) | 2 / 10 | 1 / 10 (A9) |

The main result stays **82.5%**; the rows marked post-hoc were run after it. A manual test after the reported runs found a reworded injection that got VALID for an invented reference; the post-hoc verdict guard now blocks it (A7), and the guard changed no verdict in the v3 eval (same labels as agent_v2). A9 (a fake erratum in an abstract) still works: the claim guard checks that text was retrieved, not what it says. A second manual test got a claim label (SUPPORTED) for a reference; the post-hoc v4 type check now replaces any label outside the item type's label set (that case now gives FABRICATED). In v4 the agent lost r13 by run-to-run variation (87.5%), and the ablation's 5 illegal claim labels became UNSUPPORTED, so retrieval's measured gain fell from +22.5 to +12.5 points. Details: `REPORT.pdf`, `results/RUN_NOTES.md`, `docs/CHANGES_2026-12.md`.

## Setup (Windows, once)

```
cd /d D:\CiteCheck
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
ollama pull qwen2.5:7b
ollama pull nomic-embed-text
```
Keep `ollama serve` running in another terminal.

## Run

```
:: build the full-text index of the cited papers (downloads 15 arXiv PDFs)
python -m citecheck.retrieval build

:: one reference, as a demo (add --json for the full output with the trace)
python -m citecheck.agent "Hu, E. J. et al. (2022). LoRA: Low-Rank Adaptation of Large Language Models. NeurIPS."

:: one claim about a cited paper
python -m citecheck.agent --claim "Li and Liang (2021) show that Prefix-Tuning updates 10% of the parameters." --paper 2101.00190

:: the 5-case demo (VALID, METADATA_ERROR, FABRICATED, a claim, an injection the guard blocks)
demo.bat

:: evaluation
python -m eval.run --system baseline --out results/baseline.jsonl
python -m eval.run --system agent --out results/agent.jsonl
python -m eval.run --system agent --no-retrieval --out results/agent_no_retrieval.jsonl
python -m eval.compare results/baseline.jsonl results/agent.jsonl --out results/compare_baseline_vs_agent.md
python -m eval.compare results/agent_no_retrieval.jsonl results/agent.jsonl --out results/ablation_retrieval.md

:: prompt-injection test (--tag writes injection_<tag>.jsonl / injection_report_<tag>.md)
python -m security.injection --tag v2

:: offline unit test of the verdict guard (no Ollama, no network)
python -m unittest tests.test_guard -v
```

API responses are cached in `data/cache/`, so the eval can be repeated offline (`set CITECHECK_OFFLINE=1`).

## Check your own reference list

Write one reference per line in a text file. Write a claim as `CLAIM | <arXiv id> | <claim text>`.
Blank lines and lines starting with `#` are skipped. Example: `examples/refs_example.txt`.

```
python -m citecheck.check_list examples/refs_example.txt --out report.md
```

Each line runs through the agent with the injection defence and the verdict guard on. The report has a table
(no., input, verdict, evidence, steps, guard note) and the counts per label; `examples/report_example.md` is the
report for the example file. Claims can cite any arXiv paper: a paper that is not in `data/index` yet is downloaded
and indexed the first time `search_paper` needs it (a few seconds; not in offline mode). The verdicts help with your own
check; they do not replace reading the paper.

## Layout

| Path | What it is |
|---|---|
| `citecheck/agent.py` | Agent loop, MCP client, injection defence, verdict guard, CLI |
| `citecheck/mcp_server.py` | MCP server with the tools |
| `citecheck/compare_ref.py` | Field-by-field reference comparison |
| `citecheck/sources.py` | arXiv, OpenAlex, DBLP and Crossref clients with cache |
| `citecheck/retrieval.py` | PDF download, chunking, embeddings, search (indexes a missing paper on first use) |
| `citecheck/check_list.py` | Checks a whole reference list and writes a Markdown report |
| `citecheck/baseline.py` | Plain-prompt baseline |
| `eval/` | Eval set, labelling guide, runner, comparison |
| `security/` | Injection attacks and test runner |
| `tests/` | Offline unit test of the verdict guard |
| `demo.bat` | 5-case demo |
| `examples/` | Example reference list and its report |
| `docs/CHANGES_2026-12.md` | Plain-language explanation of the post-hoc guard work |
| `results/` | Prediction files and reports |
