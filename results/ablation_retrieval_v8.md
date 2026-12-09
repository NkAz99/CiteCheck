# Evaluation report

### agent_no_retrieval_v8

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

### agent_v8b

| subset | accuracy | 95% CI | n |
|---|---|---|---|
| all | 85.0% | [72.5%, 95.0%] | 40 |
| reference | 95.8% | [87.5%, 100.0%] | 24 |
| claim | 68.8% | [43.8%, 87.5%] | 16 |
| hard | 81.8% | [54.5%, 100.0%] | 11 |

| gold \ pred | VALID | METADATA_ERROR | FABRICATED | SUPPORTED | UNSUPPORTED |
|---|---|---|---|---|---|
| VALID | 7 | 1 | 0 | 0 | 0 |
| METADATA_ERROR | 0 | 8 | 0 | 0 | 0 |
| FABRICATED | 0 | 0 | 8 | 0 | 0 |
| SUPPORTED | 0 | 0 | 0 | 3 | 5 |
| UNSUPPORTED | 0 | 0 | 0 | 0 | 8 |

## Paired comparison: agent_no_retrieval_v8 -> agent_v8b (40 shared items)

- Fixed (agent_no_retrieval_v8 wrong, agent_v8b right): **4** ['c02', 'c06', 'c07', 'r13']
- Broken (agent_no_retrieval_v8 right, agent_v8b wrong): **0** []
- Accuracy difference (agent_v8b - agent_no_retrieval_v8): **+10.0%**, 95% bootstrap CI [+2.5%, +20.0%]: the interval excludes 0, so the difference is larger than noise.
