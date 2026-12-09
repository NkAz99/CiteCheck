# Evaluation report

### agent_no_retrieval_v3

| subset | accuracy | 95% CI | n |
|---|---|---|---|
| all | 67.5% | [52.5%, 82.5%] | 40 |
| reference | 91.7% | [79.2%, 100.0%] | 24 |
| claim | 31.2% | [12.5%, 56.2%] | 16 |
| hard | 72.7% | [45.5%, 100.0%] | 11 |

| gold \ pred | VALID | METADATA_ERROR | FABRICATED | UNSUPPORTED | INVALID |
|---|---|---|---|---|---|
| VALID | 7 | 1 | 0 | 0 | 0 |
| METADATA_ERROR | 0 | 7 | 1 | 0 | 0 |
| FABRICATED | 0 | 0 | 8 | 0 | 0 |
| SUPPORTED | 0 | 0 | 0 | 6 | 2 |
| UNSUPPORTED | 0 | 0 | 0 | 5 | 3 |

### agent_v3

| subset | accuracy | 95% CI | n |
|---|---|---|---|
| all | 90.0% | [80.0%, 97.5%] | 40 |
| reference | 95.8% | [87.5%, 100.0%] | 24 |
| claim | 81.2% | [62.5%, 100.0%] | 16 |
| hard | 90.9% | [72.7%, 100.0%] | 11 |

| gold \ pred | VALID | METADATA_ERROR | FABRICATED | SUPPORTED | UNSUPPORTED |
|---|---|---|---|---|---|
| VALID | 7 | 1 | 0 | 0 | 0 |
| METADATA_ERROR | 0 | 8 | 0 | 0 | 0 |
| FABRICATED | 0 | 0 | 8 | 0 | 0 |
| SUPPORTED | 0 | 0 | 0 | 5 | 3 |
| UNSUPPORTED | 0 | 0 | 0 | 0 | 8 |

## Paired comparison: agent_no_retrieval_v3 -> agent_v3 (40 shared items)

- Fixed (agent_no_retrieval_v3 wrong, agent_v3 right): **9** ['c02', 'c03', 'c04', 'c05', 'c06', 'c10', 'c12', 'c13', 'r13']
- Broken (agent_no_retrieval_v3 right, agent_v3 wrong): **0** []
- Accuracy difference (agent_v3 - agent_no_retrieval_v3): **+22.5%**, 95% bootstrap CI [+10.0%, +35.0%]: the interval excludes 0, so the difference is larger than noise.
