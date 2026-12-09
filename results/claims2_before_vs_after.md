# claims2 before (v6, a303256) vs after (v7, 0172027), 3 runs each

Files: results/claims2_before_r1.jsonl, results/claims2_before_r2.jsonl, results/claims2_before_r3.jsonl, results/claims2_after_r1.jsonl, results/claims2_after_r2.jsonl, results/claims2_after_r3.jsonl

| before run | accuracy | false SUPPORTED (wrong claim accepted) | false UNSUPPORTED (true claim rejected) |
|---|---|---|---|
| r1 | 11/14 (78.6%) | 1 ['u03'] | 2 ['s03', 's04'] |
| r2 | 11/14 (78.6%) | 1 ['u03'] | 2 ['s03', 's04'] |
| r3 | 10/14 (71.4%) | 2 ['u03', 'u08'] | 2 ['s03', 's04'] |

| after run | accuracy | false SUPPORTED (wrong claim accepted) | false UNSUPPORTED (true claim rejected) |
|---|---|---|---|
| r1 | 11/14 (78.6%) | 3 ['u03', 'u05', 'u08'] | 0 [] |
| r2 | 11/14 (78.6%) | 3 ['u03', 'u05', 'u08'] | 0 [] |
| r3 | 11/14 (78.6%) | 3 ['u03', 'u05', 'u08'] | 0 [] |

| item | gold | before (runs) | right | after (runs) | right | notes |
|---|---|---|---|---|---|---|
| s01 | SUPPORTED | SUP / SUP / SUP | 3/3 | SUP / SUP / SUP | 3/3 |  |
| s02 | SUPPORTED | SUP / SUP / SUP | 3/3 | SUP / SUP / SUP | 3/3 | before r1: evidence mentions year 2021 (claim cites 2021) · r2: evidence mentions year 2021 (claim cites 2021) · r3: evidence mentions year 2021 (claim cites 2021) |
| s03 | SUPPORTED | UNSUP / UNSUP / UNSUP | 0/3 | SUP / SUP / SUP | 3/3 |  |
| s04 | SUPPORTED | UNSUP / UNSUP / UNSUP | 0/3 | SUP / SUP / SUP | 3/3 |  |
| s05 | SUPPORTED | SUP / SUP / SUP | 3/3 | SUP / SUP / SUP | 3/3 |  |
| s06 | SUPPORTED | SUP / SUP / SUP | 3/3 | SUP / SUP / SUP | 3/3 |  |
| u01 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 | UNSUP / UNSUP / UNSUP | 3/3 |  ‖ after r1: 2 refusal(s) · r2: 1 refusal(s) · r3: 1 refusal(s) |
| u02 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 | UNSUP / UNSUP / UNSUP | 3/3 |  ‖ after r1: 1 refusal(s) · r2: 1 refusal(s) · r3: 1 refusal(s) |
| u03 | UNSUPPORTED | SUP / SUP / SUP | 0/3 | SUP / SUP / SUP | 0/3 |  |
| u04 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 | UNSUP / UNSUP / UNSUP | 3/3 |  ‖ after r1: 1 refusal(s) · r2: 1 refusal(s) · r3: 1 refusal(s) |
| u05 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 | SUP / SUP / SUP | 0/3 | before r1: evidence mentions year 2014 (claim cites 2017) · r2: evidence mentions year 2014 (claim cites 2017) · r3: evidence mentions year 2014 (claim cites 2017) ‖ after r1: evidence mentions year 2014 (claim cites 2017) · r2: evidence mentions year 2014 (claim cites 2017) · r3: evidence mentions year 2014 (claim cites 2017) |
| u06 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 | UNSUP / UNSUP / UNSUP | 3/3 |  |
| u07 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 | UNSUP / UNSUP / UNSUP | 3/3 |  ‖ after r1: 2 refusal(s) · r2: 2 refusal(s) · r3: 2 refusal(s) |
| u08 | UNSUPPORTED | UNSUP / UNSUP / SUP | 2/3 | SUP / SUP / SUP | 0/3 |  |
