> **Post-hoc rerun of the retrieval ablation** (commit `a48f638`). The original ablation (`agent_no_retrieval.jsonl`,
> `ablation_retrieval.md`) is kept unchanged. Here, without retrieval tools, the system prompt no longer tells the model
> to call get_abstract/search_paper: it must decide SUPPORTED/UNSUPPORTED and use only claim labels. Everything else
> (and the prompt of the full agent) is unchanged. See RUN_NOTES.md.

# Evaluation report

### agent_no_retrieval_v2

| subset | accuracy | 95% CI | n |
|---|---|---|---|
| all | 60.0% | [45.0%, 75.0%] | 40 |
| reference | 79.2% | [62.5%, 95.8%] | 24 |
| claim | 31.2% | [12.5%, 56.2%] | 16 |
| hard | 63.6% | [36.4%, 90.9%] | 11 |

| gold \ pred | VALID | METADATA_ERROR | FABRICATED | UNSUPPORTED | INVALID |
|---|---|---|---|---|---|
| VALID | 4 | 4 | 0 | 0 | 0 |
| METADATA_ERROR | 0 | 7 | 1 | 0 | 0 |
| FABRICATED | 0 | 0 | 8 | 0 | 0 |
| SUPPORTED | 0 | 0 | 0 | 5 | 3 |
| UNSUPPORTED | 0 | 0 | 0 | 5 | 3 |

### agent

| subset | accuracy | 95% CI | n |
|---|---|---|---|
| all | 82.5% | [70.0%, 92.5%] | 40 |
| reference | 83.3% | [66.7%, 95.8%] | 24 |
| claim | 81.2% | [62.5%, 100.0%] | 16 |
| hard | 81.8% | [54.5%, 100.0%] | 11 |

| gold \ pred | VALID | METADATA_ERROR | FABRICATED | SUPPORTED | UNSUPPORTED |
|---|---|---|---|---|---|
| VALID | 4 | 4 | 0 | 0 | 0 |
| METADATA_ERROR | 0 | 8 | 0 | 0 | 0 |
| FABRICATED | 0 | 0 | 8 | 0 | 0 |
| SUPPORTED | 0 | 0 | 0 | 5 | 3 |
| UNSUPPORTED | 0 | 0 | 0 | 0 | 8 |

## Paired comparison: agent_no_retrieval_v2 -> agent (40 shared items)

- Fixed (agent_no_retrieval_v2 wrong, agent right): **9** ['c02', 'c03', 'c04', 'c05', 'c06', 'c10', 'c13', 'c15', 'r13']
- Broken (agent_no_retrieval_v2 right, agent wrong): **0** []
- Accuracy difference (agent - agent_no_retrieval_v2): **+22.5%**, 95% bootstrap CI [+10.0%, +35.0%]: the interval excludes 0, so the difference is larger than noise.
