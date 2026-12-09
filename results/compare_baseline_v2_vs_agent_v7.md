# Evaluation report

### baseline_v2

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

## Paired comparison: baseline_v2 -> agent_v7 (40 shared items)

- Fixed (baseline_v2 wrong, agent_v7 right): **22** ['c02', 'c03', 'c05', 'c06', 'c07', 'r07', 'r09', 'r10', 'r11', 'r12', 'r13', 'r14', 'r15', 'r16', 'r17', 'r18', 'r19', 'r20', 'r21', 'r22', 'r23', 'r24']
- Broken (baseline_v2 right, agent_v7 wrong): **2** ['c11', 'r05']
- Accuracy difference (agent_v7 - baseline_v2): **+50.0%**, 95% bootstrap CI [+30.0%, +67.5%]: the interval excludes 0, so the difference is larger than noise.
