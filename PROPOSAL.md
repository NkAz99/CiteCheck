# CiteCheck: an agent that checks the references in a thesis draft

**Nihad Azizov** · Deep Learning Architectures and Models · Step A · Solo project

## 1. Project and user
**User:** master's students at AzTU who are writing their dissertation literature review.
**Problem:** Drafts written with help from an LLM often cite papers that don't exist or give the wrong authors, year or DOI. They also cite real papers for claims those papers never make. Checking 40–60 references by hand can take hours, and students often skip it.
**What the system does:** It takes a reference list and the claims attached to each reference. For every item it returns a verdict with evidence: the metadata record it found, or the passage from the paper.

## 2. Why a plain prompt is not enough
I tested `qwen2.5:7b` with a plain prompt (full outputs in `plain_prompt_tests.md`):
- **Q1: DOI of a made-up paper.** The model didn't invent a DOI, but it also didn't notice the paper doesn't exist. It treated it as real and sent me to search for it myself.
- **Q2: a wrong reference to BERT (first author changed to Radford).** The model said *"Yes, the reference you provided is correct"*. It then added a made-up author list (GPT-2 authors plus an invented name) next to the real BERT arXiv link. So it confirmed an error and added new errors on top of it.
- **Q3: "3 peer-reviewed papers on Azerbaijani NER, with DOI".** The model gave three Turkish NER papers instead, and two of them have venue and year combinations that can't be real. For example, it placed a 2011 paper in the proceedings of COLING-18 / ACL-40, which took place in 2000 and 2002.

The core reason: a plain prompt can't look anything up. It either confirms what it is shown or fills the gaps with plausible inventions, and it has no reliable way to tell that a paper does not exist.

## 3. Design
I use all three course patterns:
- **MCP server (own):** typed tools `search_crossref(title, authors)`, `search_arxiv(query)` and `get_metadata(doi | arxiv_id)`. Existence and metadata are a lookup problem, so they need a real lookup.
- **Retrieval:** PDFs of the cited papers (open access) are chunked, embedded and indexed. The question "does paper X support claim Y?" can only be answered from the paper's own text.
- **Agent loop (max 6 steps):** The agent picks the next tool. If the first search finds nothing, it rewrites the query and tries again (title only, then author and year), and then decides. With no evidence, it answers `NOT_FOUND` instead of guessing.

```
reference + claim ─► Agent loop (≤6 steps) ─► search_crossref / search_arxiv  (MCP server)
                          │                 └─► retrieve(claim, paper)       (PDF index)
                          ▼
              verdict + evidence (metadata record or quoted passage)
```

**Model:** Qwen2.5 7B through Ollama (local and free, supports tool calling; already running on my machine). The baseline uses the same model.

## 4. Data
- **Crossref REST API and arXiv API:** public, free, no key needed. API responses are cached locally so the eval can be repeated.
- **26 open-access arXiv papers** on NLP/LLM topics, close to my own research area (already selected; 16 of them are indexed for claim checks). The repository stores only the IDs and a download script, not the PDFs.
- **Fabricated and corrupted references are made up by me** for the eval. I will mark them as made up. No personal data is used.

## 5. How I will measure it
**Eval set:** at least 40 items in `eval/data/eval.jsonl`, written and frozen before I look at any model output.
- Each item has a type: reference check or claim check.
- Each item has a gold label from {`VALID`, `FABRICATED`, `METADATA_ERROR`} for reference checks or {`SUPPORTED`, `UNSUPPORTED`} for claim checks.
- Hard cases are marked: near-miss titles, partly true claims, and preprint vs. published year.
- A one-page labelling guide defines each label. A `NOT_FOUND` answer from the system is scored as `FABRICATED`.

**Metric:** verdict accuracy (exact label match). I report it with a 95% bootstrap interval, plus the paired comparison against the baseline: items fixed, items broken, and a bootstrap interval of the difference.

The five items below only show the format. The real eval set is already written separately by me (40 items: 8 per label, 11 hard cases) and does not reuse the items from the plain-prompt test in §2.

| # | Input | Gold |
|---|---|---|
| 1 | Vaswani et al. (2017). *Attention Is All You Need.* NeurIPS. | `VALID` (arXiv:1706.03762) |
| 2 | Karimov, R. & Hasanova, L. (2021). *Transformer-based morphological tagging for Azerbaijani legal texts.* J. of Computational Linguistics of the Caucasus, 4(2). *(made up)* | `FABRICATED` |
| 3 | Radford, A. et al. (2019). *BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding.* | `METADATA_ERROR`: first author is Devlin (arXiv:1810.04805) |
| 4 | Claim: "Lewis et al. (2020) combine a pretrained seq2seq generator with a dense retriever over a Wikipedia index." | `SUPPORTED` (arXiv:2005.11401) |
| 5 | Claim: "Yao et al. (2023) show that ReAct completely eliminates hallucination on HotpotQA." **[hard]** | `UNSUPPORTED` (the paper reports fewer hallucinations, not zero) |

## 6. Plan, roles and risks
1. Write and freeze the eval set and labelling guide; collect the PDFs; run the baseline.
2. Build the MCP server, PDF retrieval and agent loop.
3. Run the first full eval → **milestone sent by Dec 14**.
4. Paired comparison and bootstrap; ablation (retrieval off); injection test (≥5 attempts, 2 indirect: hidden in PDF text and in an API abstract field).
5. Report, one-command README, backup screen recording, rehearsal → **defence on Dec 28**.

**Roles:** I do all parts myself. AI help is logged for the "What the AI did" section.

**Risks:**
1. **The 7B model is weak at tool calling and long PDFs.** Fallback: force JSON tool calls, shorten the retrieved chunks, and if that fails move both the baseline and the system to a larger model (e.g. `qwen2.5:14b`) or a hosted API.
2. **Rate limits or no network in class.** Fallback: cached API responses, so the eval and the demo run offline, plus a screen recording.
