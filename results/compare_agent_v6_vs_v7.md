# Evaluation report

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

## Paired comparison: agent_v6 -> agent_v7 (40 shared items)

- Fixed (agent_v6 wrong, agent_v7 right): **3** ['c07', 'r02', 'r13']
- Broken (agent_v6 right, agent_v7 wrong): **4** ['c01', 'c04', 'c11', 'r05']
- Accuracy difference (agent_v7 - agent_v6): **-2.5%**, 95% bootstrap CI [-15.0%, +10.0%]: the interval includes 0, so the difference is within noise.
