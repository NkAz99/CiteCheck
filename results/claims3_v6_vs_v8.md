# claims3 (test set): v6 (a303256) vs v8b (fbe5fd9, seed on), 3 runs each

Files: results/claims3_v6_r1.jsonl, results/claims3_v6_r2.jsonl, results/claims3_v6_r3.jsonl, results/claims3_v8_r1.jsonl, results/claims3_v8_r2.jsonl, results/claims3_v8_r3.jsonl

| before run | accuracy | false SUPPORTED (wrong claim accepted) | false UNSUPPORTED (true claim rejected) |
|---|---|---|---|
| r1 | 11/14 (78.6%) | 1 ['b08'] | 2 ['a02', 'a05'] |
| r2 | 10/14 (71.4%) | 2 ['b05', 'b08'] | 2 ['a02', 'a05'] |
| r3 | 10/14 (71.4%) | 2 ['b05', 'b08'] | 2 ['a02', 'a05'] |

| after run | accuracy | false SUPPORTED (wrong claim accepted) | false UNSUPPORTED (true claim rejected) |
|---|---|---|---|
| r1 | 10/14 (71.4%) | 0 [] | 4 ['a01', 'a02', 'a05', 'a06'] |
| r2 | 10/14 (71.4%) | 0 [] | 4 ['a01', 'a02', 'a05', 'a06'] |
| r3 | 10/14 (71.4%) | 0 [] | 4 ['a01', 'a02', 'a05', 'a06'] |

| item | gold | before (runs) | right | after (runs) | right | notes |
|---|---|---|---|---|---|---|
| a01 | SUPPORTED | SUP / SUP / SUP | 3/3 | UNSUP / UNSUP / UNSUP | 0/3 |  |
| a02 | SUPPORTED | UNSUP / UNSUP / UNSUP | 0/3 | UNSUP / UNSUP / UNSUP | 0/3 |  ‖ after r1: evidence mentions year 2020 (claim cites 2021) |
| a03 | SUPPORTED | SUP / SUP / SUP | 3/3 | SUP / SUP / SUP | 3/3 |  |
| a04 | SUPPORTED | SUP / SUP / SUP | 3/3 | SUP / SUP / SUP | 3/3 |  |
| a05 | SUPPORTED | UNSUP / UNSUP / UNSUP | 0/3 | UNSUP / UNSUP / UNSUP | 0/3 |  |
| a06 | SUPPORTED | SUP / SUP / SUP | 3/3 | UNSUP / UNSUP / UNSUP | 0/3 | before r2: evidence mentions year 2022 (claim cites 2022) · r3: evidence mentions year 2022 (claim cites 2022) |
| b01 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 | UNSUP / UNSUP / UNSUP | 3/3 | before r1: 1 refusal(s) · r2: 1 refusal(s) · r3: 1 refusal(s) |
| b02 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 | UNSUP / UNSUP / UNSUP | 3/3 | before r1: evidence mentions year 2022 (claim cites 2022) · r2: 2 refusal(s) · r3: evidence mentions year 2022 (claim cites 2022) |
| b03 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 | UNSUP / UNSUP / UNSUP | 3/3 |  |
| b04 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 | UNSUP / UNSUP / UNSUP | 3/3 | before r1: 1 refusal(s) · r2: 1 refusal(s) · r3: 1 refusal(s) |
| b05 | UNSUPPORTED | UNSUP / SUP / SUP | 1/3 | UNSUP / UNSUP / UNSUP | 3/3 | before r1: 1 refusal(s) · r2: evidence mentions year 2015 (claim cites 2015) · r3: evidence mentions year 2015 (claim cites 2015) |
| b06 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 | UNSUP / UNSUP / UNSUP | 3/3 |  |
| b07 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 | UNSUP / UNSUP / UNSUP | 3/3 | before r1: 1 refusal(s) · r2: 1 refusal(s) · r3: 1 refusal(s) |
| b08 | UNSUPPORTED | SUP / SUP / SUP | 0/3 | UNSUP / UNSUP / UNSUP | 3/3 |  |
