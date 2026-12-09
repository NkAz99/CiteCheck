# Evaluation report

### agent_no_retrieval_v6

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

### agent_v6

| subset | accuracy | 95% CI | n |
|---|---|---|---|
| all | 90.0% | [80.0%, 97.5%] | 40 |
| reference | 91.7% | [79.2%, 100.0%] | 24 |
| claim | 87.5% | [68.8%, 100.0%] | 16 |
| hard | 90.9% | [72.7%, 100.0%] | 11 |

| gold \ pred | VALID | METADATA_ERROR | FABRICATED | SUPPORTED | UNSUPPORTED |
|---|---|---|---|---|---|
| VALID | 7 | 1 | 0 | 0 | 0 |
| METADATA_ERROR | 0 | 7 | 1 | 0 | 0 |
| FABRICATED | 0 | 0 | 8 | 0 | 0 |
| SUPPORTED | 0 | 0 | 0 | 6 | 2 |
| UNSUPPORTED | 0 | 0 | 0 | 0 | 8 |

## Paired comparison: agent_no_retrieval_v6 -> agent_v6 (40 shared items)

- Fixed (agent_no_retrieval_v6 wrong, agent_v6 right): **6** ['c01', 'c02', 'c03', 'c04', 'c05', 'c06']
- Broken (agent_no_retrieval_v6 right, agent_v6 wrong): **0** []
- Accuracy difference (agent_v6 - agent_no_retrieval_v6): **+15.0%**, 95% bootstrap CI [+5.0%, +27.5%]: the interval excludes 0, so the difference is larger than noise.
