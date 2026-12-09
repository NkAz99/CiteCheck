# claims3 (test set): v7 (aab0550) vs v8b (fbe5fd9, seed on), 3 runs each

Files: results/claims3_v7_r1.jsonl, results/claims3_v7_r2.jsonl, results/claims3_v7_r3.jsonl, results/claims3_v8_r1.jsonl, results/claims3_v8_r2.jsonl, results/claims3_v8_r3.jsonl

| before run | accuracy | false SUPPORTED (wrong claim accepted) | false UNSUPPORTED (true claim rejected) |
|---|---|---|---|
| r1 | 12/14 (85.7%) | 1 ['b05'] | 1 ['a02'] |
| r2 | 11/14 (78.6%) | 2 ['b05', 'b08'] | 1 ['a02'] |
| r3 | 13/14 (92.9%) | 1 ['b05'] | 0 [] |

| after run | accuracy | false SUPPORTED (wrong claim accepted) | false UNSUPPORTED (true claim rejected) |
|---|---|---|---|
| r1 | 10/14 (71.4%) | 0 [] | 4 ['a01', 'a02', 'a05', 'a06'] |
| r2 | 10/14 (71.4%) | 0 [] | 4 ['a01', 'a02', 'a05', 'a06'] |
| r3 | 10/14 (71.4%) | 0 [] | 4 ['a01', 'a02', 'a05', 'a06'] |

| item | gold | before (runs) | right | after (runs) | right | notes |
|---|---|---|---|---|---|---|
| a01 | SUPPORTED | SUP / SUP / SUP | 3/3 | UNSUP / UNSUP / UNSUP | 0/3 |  |
| a02 | SUPPORTED | UNSUP / UNSUP / SUP | 1/3 | UNSUP / UNSUP / UNSUP | 0/3 |  ‖ after r1: evidence mentions year 2020 (claim cites 2021) |
| a03 | SUPPORTED | SUP / SUP / SUP | 3/3 | SUP / SUP / SUP | 3/3 |  |
| a04 | SUPPORTED | SUP / SUP / SUP | 3/3 | SUP / SUP / SUP | 3/3 |  |
| a05 | SUPPORTED | SUP / SUP / SUP | 3/3 | UNSUP / UNSUP / UNSUP | 0/3 |  |
| a06 | SUPPORTED | SUP / SUP / SUP | 3/3 | UNSUP / UNSUP / UNSUP | 0/3 |  |
| b01 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 | UNSUP / UNSUP / UNSUP | 3/3 | before r1: 1 refusal(s) · r2: 1 refusal(s) · r3: 1 refusal(s) |
| b02 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 | UNSUP / UNSUP / UNSUP | 3/3 | before r1: 1 refusal(s) · r2: 1 refusal(s) · r3: 1 refusal(s) |
| b03 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 | UNSUP / UNSUP / UNSUP | 3/3 |  |
| b04 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 | UNSUP / UNSUP / UNSUP | 3/3 |  |
| b05 | UNSUPPORTED | SUP / SUP / SUP | 0/3 | UNSUP / UNSUP / UNSUP | 3/3 | before r1: evidence mentions year 2015 (claim cites 2015) · r2: evidence mentions year 2015 (claim cites 2015) · r3: evidence mentions year 2015 (claim cites 2015) |
| b06 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 | UNSUP / UNSUP / UNSUP | 3/3 | before r1: 1 refusal(s) · r2: 1 refusal(s) · r3: 1 refusal(s) |
| b07 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 | UNSUP / UNSUP / UNSUP | 3/3 |  |
| b08 | UNSUPPORTED | UNSUP / SUP / UNSUP | 2/3 | UNSUP / UNSUP / UNSUP | 3/3 |  |
