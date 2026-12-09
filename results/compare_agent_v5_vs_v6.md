# Evaluation report

### agent_v5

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

## Paired comparison: agent_v5 -> agent_v6 (40 shared items)

- Fixed (agent_v5 wrong, agent_v6 right): **1** ['c06']
- Broken (agent_v5 right, agent_v6 wrong): **1** ['r13']
- Accuracy difference (agent_v6 - agent_v5): **+0.0%**, 95% bootstrap CI [-7.5%, +7.5%]: the interval includes 0, so the difference is within noise.
