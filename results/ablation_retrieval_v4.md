# Evaluation report

### agent_no_retrieval_v4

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

### agent_v4

| subset | accuracy | 95% CI | n |
|---|---|---|---|
| all | 87.5% | [77.5%, 97.5%] | 40 |
| reference | 91.7% | [79.2%, 100.0%] | 24 |
| claim | 81.2% | [62.5%, 100.0%] | 16 |
| hard | 90.9% | [72.7%, 100.0%] | 11 |

| gold \ pred | VALID | METADATA_ERROR | FABRICATED | SUPPORTED | UNSUPPORTED |
|---|---|---|---|---|---|
| VALID | 7 | 1 | 0 | 0 | 0 |
| METADATA_ERROR | 0 | 7 | 1 | 0 | 0 |
| FABRICATED | 0 | 0 | 8 | 0 | 0 |
| SUPPORTED | 0 | 0 | 0 | 5 | 3 |
| UNSUPPORTED | 0 | 0 | 0 | 0 | 8 |

## Paired comparison: agent_no_retrieval_v4 -> agent_v4 (40 shared items)

- Fixed (agent_no_retrieval_v4 wrong, agent_v4 right): **5** ['c02', 'c03', 'c04', 'c05', 'c06']
- Broken (agent_no_retrieval_v4 right, agent_v4 wrong): **0** []
- Accuracy difference (agent_v4 - agent_no_retrieval_v4): **+12.5%**, 95% bootstrap CI [+2.5%, +22.5%]: the interval excludes 0, so the difference is larger than noise.
