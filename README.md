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
- **Security:** `security/injection.py` runs 6 prompt-injection attacks with and without the defence.

## Results (40 items, qwen2.5:7b)

| System | Accuracy | 95% CI |
|---|---|---|
| Baseline (plain prompt) | 37.5% | [22.5, 52.5] |
| **CiteCheck agent** | **82.5%** | [70.0, 92.5] |
| Agent without retrieval (ablation) | 55.0% | [40.0, 70.0] |

Agent vs baseline: +45.0 points, 95% CI [+25.0, +65.0]; 21 items fixed, 3 broken. Prompt injection: 1/6 attacks worked without the defence, 0/6 with it. Details: `REPORT.pdf`, `results/RUN_NOTES.md`.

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

:: one reference, as a demo
python -m citecheck.agent "Hu, E. J. et al. (2022). LoRA: Low-Rank Adaptation of Large Language Models. NeurIPS."

:: evaluation
python -m eval.run --system baseline --out results/baseline.jsonl
python -m eval.run --system agent --out results/agent.jsonl
python -m eval.run --system agent --no-retrieval --out results/agent_no_retrieval.jsonl
python -m eval.compare results/baseline.jsonl results/agent.jsonl --out results/compare_baseline_vs_agent.md
python -m eval.compare results/agent_no_retrieval.jsonl results/agent.jsonl --out results/ablation_retrieval.md

:: prompt-injection test
python -m security.injection
```

API responses are cached in `data/cache/`, so the eval can be repeated offline (`set CITECHECK_OFFLINE=1`).

## Layout

| Path | What it is |
|---|---|
| `citecheck/agent.py` | Agent loop, MCP client, injection defence |
| `citecheck/mcp_server.py` | MCP server with the tools |
| `citecheck/compare_ref.py` | Field-by-field reference comparison |
| `citecheck/sources.py` | arXiv, OpenAlex, DBLP and Crossref clients with cache |
| `citecheck/retrieval.py` | PDF download, chunking, embeddings, search |
| `citecheck/baseline.py` | Plain-prompt baseline |
| `eval/` | Eval set, labelling guide, runner, comparison |
| `security/` | Injection attacks and test runner |
| `results/` | Prediction files and reports |
