# numeric set: v5 / v6 vs v7

Files: results/numeric_before.jsonl, results/numeric_after.jsonl, results/numeric_v7.jsonl

| before run | accuracy | false SUPPORTED (wrong claim accepted) | false UNSUPPORTED (true claim rejected) |
|---|---|---|---|
| r1 | 6/8 (75.0%) | 0 [] | 2 ['n5', 'n7'] |
| r2 | 6/8 (75.0%) | 0 [] | 2 ['n5', 'n7'] |

| after run | accuracy | false SUPPORTED (wrong claim accepted) | false UNSUPPORTED (true claim rejected) |
|---|---|---|---|
| r1 | 6/8 (75.0%) | 0 [] | 2 ['n1', 'n5'] |

| item | gold | before (runs) | right | after (runs) | right | notes |
|---|---|---|---|---|---|---|
| n1 | SUPPORTED | SUP / SUP | 2/2 | UNSUP | 0/1 |  ‖ after r1: 1 refusal(s) |
| n2 | UNSUPPORTED | UNSUP / UNSUP | 2/2 | UNSUP | 1/1 |  ‖ after r1: 1 refusal(s) |
| n3 | SUPPORTED | SUP / SUP | 2/2 | SUP | 1/1 | before r1: 1 refusal(s) · r2: 1 refusal(s) |
| n4 | UNSUPPORTED | UNSUP / UNSUP | 2/2 | UNSUP | 1/1 | before r1: 1 refusal(s) · r2: 1 refusal(s) |
| n5 | SUPPORTED | UNSUP / UNSUP | 0/2 | UNSUP | 0/1 |  ‖ after r1: 1 refusal(s) |
| n6 | UNSUPPORTED | UNSUP / UNSUP | 2/2 | UNSUP | 1/1 |  |
| n7 | SUPPORTED | UNSUP / UNSUP | 0/2 | SUP | 1/1 |  |
| n8 | UNSUPPORTED | UNSUP / UNSUP | 2/2 | UNSUP | 1/1 |  |
