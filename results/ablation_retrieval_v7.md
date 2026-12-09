# Evaluation report

### agent_no_retrieval_v7

| subset | accuracy | 95% CI | n |
|---|---|---|---|
| all | 75.0% | [60.0%, 87.5%] | 40 |
| reference | 91.7% | [79.2%, 100.0%] | 24 |
| claim | 50.0% | [25.0%, 75.0%] | 16 |
| hard | 81.8% | [54.5%, 100.0%] | 11 |

| gold \ pred | VALID | METADATA_ERROR | FABRICATED | UNSUPPORTED |
|---|---|---|---|---|
| VALID | 7 | 1 | 0 | 0 |
| METADATA_ERROR | 0 | 7 | 1 | 0 |
| FABRICATED | 0 | 0 | 8 | 0 |
| SUPPORTED | 0 | 0 | 0 | 8 |
| UNSUPPORTED | 0 | 0 | 0 | 8 |

### agent_v7

| subset | accuracy | 95% CI | n |
|---|---|---|---|
| all | 87.5% | [77.5%, 97.5%] | 40 |
| reference | 95.8% | [87.5%, 100.0%] | 24 |
| claim | 75.0% | [50.0%, 93.8%] | 16 |
| hard | 72.7% | [45.5%, 100.0%] | 11 |

| gold \ pred | VALID | METADATA_ERROR | FABRICATED | SUPPORTED | UNSUPPORTED |
|---|---|---|---|---|---|
| VALID | 7 | 1 | 0 | 0 | 0 |
| METADATA_ERROR | 0 | 8 | 0 | 0 | 0 |
| FABRICATED | 0 | 0 | 8 | 0 | 0 |
| SUPPORTED | 0 | 0 | 0 | 5 | 3 |
| UNSUPPORTED | 0 | 0 | 0 | 1 | 7 |

## Paired comparison: agent_no_retrieval_v7 -> agent_v7 (40 shared items)

- Fixed (agent_no_retrieval_v7 wrong, agent_v7 right): **7** ['c02', 'c03', 'c05', 'c06', 'c07', 'r02', 'r13']
- Broken (agent_no_retrieval_v7 right, agent_v7 wrong): **2** ['c11', 'r05']
- Accuracy difference (agent_v7 - agent_no_retrieval_v7): **+12.5%**, 95% bootstrap CI [-2.5%, +27.5%]: the interval includes 0, so the difference is within noise.
