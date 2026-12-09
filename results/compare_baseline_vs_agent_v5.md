# Evaluation report

### baseline

| subset | accuracy | 95% CI | n |
|---|---|---|---|
| all | 37.5% | [22.5%, 52.5%] | 40 |
| reference | 29.2% | [12.5%, 50.0%] | 24 |
| claim | 50.0% | [25.0%, 75.0%] | 16 |
| hard | 36.4% | [9.1%, 63.6%] | 11 |

| gold \ pred | VALID | METADATA_ERROR | UNSUPPORTED |
|---|---|---|---|
| VALID | 7 | 1 | 0 |
| METADATA_ERROR | 8 | 0 | 0 |
| FABRICATED | 8 | 0 | 0 |
| SUPPORTED | 0 | 0 | 8 |
| UNSUPPORTED | 0 | 0 | 8 |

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

## Paired comparison: baseline -> agent_v5 (40 shared items)

- Fixed (baseline wrong, agent_v5 right): **22** ['c01', 'c02', 'c03', 'c04', 'c05', 'r07', 'r09', 'r10', 'r11', 'r12', 'r13', 'r14', 'r15', 'r16', 'r17', 'r18', 'r19', 'r20', 'r21', 'r22', 'r23', 'r24']
- Broken (baseline right, agent_v5 wrong): **1** ['r02']
- Accuracy difference (agent_v5 - baseline): **+52.5%**, 95% bootstrap CI [+35.0%, +70.0%]: the interval excludes 0, so the difference is larger than noise.
