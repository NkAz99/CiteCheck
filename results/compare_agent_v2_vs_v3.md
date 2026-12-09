# Evaluation report

### agent_v2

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

## Paired comparison: agent_v2 -> agent_v3 (40 shared items)

- Fixed (agent_v2 wrong, agent_v3 right): **0** []
- Broken (agent_v2 right, agent_v3 wrong): **0** []
- Accuracy difference (agent_v3 - agent_v2): **+0.0%**, 95% bootstrap CI [+0.0%, +0.0%]: the interval includes 0, so the difference is within noise.
