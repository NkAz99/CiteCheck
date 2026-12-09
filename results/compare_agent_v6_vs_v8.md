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

## Paired comparison: agent_v6 -> agent_v8b (40 shared items)

- Fixed (agent_v6 wrong, agent_v8b right): **2** ['c07', 'r13']
- Broken (agent_v6 right, agent_v8b wrong): **4** ['c01', 'c03', 'c04', 'c05']
- Accuracy difference (agent_v8b - agent_v6): **-5.0%**, 95% bootstrap CI [-17.5%, +7.5%]: the interval includes 0, so the difference is within noise.
