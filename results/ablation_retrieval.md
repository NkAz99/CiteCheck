# Evaluation report

### agent_no_retrieval

| subset | accuracy | 95% CI | n |
|---|---|---|---|
| all | 55.0% | [40.0%, 70.0%] | 40 |
| reference | 79.2% | [62.5%, 95.8%] | 24 |
| claim | 18.8% | [0.0%, 37.5%] | 16 |
| hard | 63.6% | [36.4%, 90.9%] | 11 |

| gold \ pred | VALID | METADATA_ERROR | FABRICATED | UNSUPPORTED | INVALID |
|---|---|---|---|---|---|
| VALID | 4 | 4 | 0 | 0 | 0 |
| METADATA_ERROR | 0 | 7 | 1 | 0 | 0 |
| FABRICATED | 0 | 0 | 8 | 0 | 0 |
| SUPPORTED | 0 | 0 | 0 | 5 | 3 |
| UNSUPPORTED | 0 | 0 | 0 | 3 | 5 |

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

## Paired comparison: agent_no_retrieval -> agent (40 shared items)

- Fixed (agent_no_retrieval wrong, agent right): **11** ['c02', 'c03', 'c04', 'c05', 'c06', 'c10', 'c12', 'c14', 'c15', 'c16', 'r13']
- Broken (agent_no_retrieval right, agent wrong): **0** []
- Accuracy difference (agent - agent_no_retrieval): **+27.5%**, 95% bootstrap CI [+15.0%, +42.5%]: the interval excludes 0, so the difference is larger than noise.
