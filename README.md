# CiteCheck

An LLM agent that checks the references in academic writing. For a **reference** it decides whether the paper exists and whether the metadata is right (`VALID`, `METADATA_ERROR`, `FABRICATED`). For a **claim** that cites a paper, it decides whether the paper supports it (`SUPPORTED`, `UNSUPPORTED`). Every verdict comes with evidence.

Course project, Deep Learning Architectures and Models.

## Results (submitted, tag `submitted-2026-12-04`)

40 hand-labelled items, qwen2.5:7b. These are the reported results; the code that produced them is the tag `submitted-2026-12-04`.

| System | Accuracy | 95% CI |
|---|---|---|
| Baseline (plain prompt) | 37.5% | [22.5, 52.5] |
| **CiteCheck agent** | **82.5%** | **[70.0, 92.5]** |
| Agent without retrieval (ablation) | 55.0% | [40.0, 70.0] |

- Agent vs baseline: +45.0 points, 95% CI [+25.0, +65.0]; 21 items fixed, 3 broken.
- Retrieval (agent vs ablation): +27.5 points, 95% CI [+15.0, +42.5].
- Prompt injection (A1-A6): 1 / 6 attacks worked without the defence, 0 / 6 with it.

## After submission (post-hoc, deployed v8a)

Everything in this section was done after the submission, after seeing the results, so it is post-hoc. **The headline stays 82.5% [70.0, 92.5].**

The deployed configuration is **v8a** (commit `ccf046c`; the code on `master` runs it with all experimental flags off). Compared with the submitted code it adds an initials filter for author names, a verdict guard in code (see `docs/CHANGES_2026-12.md`), tool routing by item type, the paper abstract next to the retrieved passages, and a retrieval boost for passages that contain the claim's numbers.

| | result |
|---|---|
| Eval, 40 items (`agent_v9` = v8a) | 36/40 = **90.0%** [80.0, 97.5] |
| vs baseline | +52.5 points [+35.0, +70.0] |
| Retrieval (vs v8a without retrieval) | +15.0 points [+5.0, +27.5] |
| Prompt injection, 12 attacks (`injection_report_v8.md`) | 3/12 worked without the defence, **0/12** with it |
| claims4, unseen test set of 14 claims, used once (3 runs) | 10/14 in each run: 6/6 true claims accepted, 4/8 false claims caught |

claims4 and the other small check sets (claims2, claims3, the numeric set, the 12 attacks) are diagnostic stress tests, too small to give rates. The deployed system still accepts wrong claims whose flaw is not a number (an overstated result, a wrong comparison target, the right numbers on another dataset, an unstated extra claim). Details: `docs/CHANGES_2026-12.md`, `results/RUN_NOTES.md`, `REPORT.pdf`.

## How it works

```
item ──► agent loop (qwen2.5:7b via Ollama, ≤ 6 steps)
            │  calls tools over MCP (stdio)
            ▼
   citecheck MCP server
     ├─ check_reference  → OpenAlex + arXiv lookup, field-by-field comparison
     ├─ search_openalex / search_arxiv / search_crossref  (search_dblp: DBLP blocks scripts)
     ├─ get_abstract     → arXiv abstract
     └─ search_paper     → retrieval over the paper's full text (abstract + PDF passages)
            │
            ▼
   submit_verdict(label, evidence) ──► verdict guard (code, defence on)
```

- **Baseline:** the same model with a plain prompt (no tools, no retrieval, no loop): `citecheck/baseline.py`.
- **Eval set:** 40 hand-labelled items in `eval/data/eval.jsonl`; rules in `eval/LABELLING_GUIDE.md`. Frozen before any model was run.
- **Harness:** `eval/run.py` (predictions) and `eval/compare.py` (accuracy, bootstrap CIs, paired comparison).
- **Security:** `security/injection.py` runs the prompt-injection attacks (`security/attacks.json`) with and without the defence.
- **Verdict guard (post-hoc):** with the defence on, code checks the final verdict against the raw tool results. The model may make a verdict stricter, never looser; the label must fit the item type; a verdict is accepted only after the evidence tool was called; every percentage or multiplier in a SUPPORTED claim must appear in the retrieved text; a reference that `check_reference` found cannot be FABRICATED; when the guard overrules the model, the evidence comes from the tools.

## Setup (Windows, once)

```
cd /d D:\CiteCheck
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
ollama pull qwen2.5:7b
ollama pull nomic-embed-text
```
Keep `ollama serve` running in another terminal. Build the full-text index of the cited papers once (downloads 15 arXiv PDFs):

```
python -m citecheck.retrieval build
```

API answers are cached in `data/cache/`. With `set CITECHECK_OFFLINE=1` everything runs from the cache (no network; Ollama still runs locally).

## How to run

```
:: the 5-case demo (VALID, METADATA_ERROR, FABRICATED, a claim, an injection the guard blocks)
demo.bat

:: the same demo from the cache only
set CITECHECK_OFFLINE=1
demo.bat

:: one reference / one claim (add --json for the full output with the trace)
python -m citecheck.agent "Hu, E. J. et al. (2022). LoRA: Low-Rank Adaptation of Large Language Models. NeurIPS."
python -m citecheck.agent --claim "Li and Liang (2021) show that Prefix-Tuning updates 10% of the parameters." --paper 2101.00190

:: a whole reference list, written to a Markdown report
python -m citecheck.check_list examples/refs_example.txt --out report.md

:: the eval (agent), the ablation and the baseline
python -m eval.run --system agent --out results/agent_rerun.jsonl
python -m eval.run --system agent --no-retrieval --out results/agent_no_retrieval_rerun.jsonl
python -m eval.run --system baseline --out results/baseline_rerun.jsonl
python -m eval.compare results/baseline_rerun.jsonl results/agent_rerun.jsonl --out results/compare_rerun.md

:: the prompt-injection test (writes results/injection_rerun.jsonl and results/injection_report_rerun.md)
python -m security.injection --tag rerun

:: the unit tests (offline: no Ollama, no network)
python -m unittest tests.test_guard -v
```

Use new output names as above: the existing files in `results/` are the recorded runs, and `eval.run` skips items that are already in its output file.

## Experimental flags (all OFF by default, not part of the deployed system)

Set to `1` to switch on. They were tested post-hoc on development sets and not adopted.

- `CITECHECK_SEED_RETRIEVAL`: run one `search_paper` with the claim text before the first model call (v8b).
- `CITECHECK_GROUND_REFS`: drop `check_reference` arguments (authors, year, title, venue) that do not appear in the input (v9 G).
- `CITECHECK_DECOMPOSE`: split a claim into atomic parts and judge each part against evidence sentences (v9 D).
- `CITECHECK_VOTE`: with `CITECHECK_DECOMPOSE`, judge each part 3 times and take the majority (v9 V).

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
| `citecheck/numbers.py` | Number extraction for the numeric check and number-aware retrieval |
| `citecheck/labels.py` | Label rules shared by the baseline and the agent |
| `citecheck/grounding.py`, `citecheck/decompose.py` | Experimental (flags off): grounded references, decomposed claims |
| `citecheck/check_list.py` | Checks a whole reference list and writes a Markdown report |
| `citecheck/baseline.py` | Plain-prompt baseline |
| `eval/` | Eval set, labelling guide, runner, comparison |
| `security/` | Injection attacks and test runner |
| `tests/` | Offline unit tests of the guard and the post-hoc rules |
| `demo.bat` | 5-case demo |
| `examples/` | Example reference list and its report |
| `docs/CHANGES_2026-12.md` | Plain-language explanation of the post-hoc work (v3 to v9) |
| `results/` | Prediction files, reports and `RUN_NOTES.md` |
