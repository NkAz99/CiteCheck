# claims4 (test set), v9 defaults = v8a (all v9 flags off, code 00452fa), 3 runs

Files: results/claims4_v9_r1.jsonl, results/claims4_v9_r2.jsonl, results/claims4_v9_r3.jsonl

|  run | accuracy | false SUPPORTED (wrong claim accepted) | false UNSUPPORTED (true claim rejected) |
|---|---|---|---|
| r1 | 10/14 (71.4%) | 4 ['q03', 'q04', 'q06', 'q07'] | 0 [] |
| r2 | 10/14 (71.4%) | 4 ['q03', 'q04', 'q06', 'q07'] | 0 [] |
| r3 | 10/14 (71.4%) | 4 ['q03', 'q04', 'q06', 'q07'] | 0 [] |

| item | gold | before (runs) | right | notes |
|---|---|---|---|---|
| p01 | SUPPORTED | SUP / SUP / SUP | 3/3 |  |
| p02 | SUPPORTED | SUP / SUP / SUP | 3/3 |  |
| p03 | SUPPORTED | SUP / SUP / SUP | 3/3 |  |
| p04 | SUPPORTED | SUP / SUP / SUP | 3/3 | r1: evidence mentions year 2022 (claim cites 2022) · r2: evidence mentions year 2022 (claim cites 2022) · r3: evidence mentions year 2022 (claim cites 2022) |
| p05 | SUPPORTED | SUP / SUP / SUP | 3/3 |  |
| p06 | SUPPORTED | SUP / SUP / SUP | 3/3 |  |
| q01 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 |  |
| q02 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 |  |
| q03 | UNSUPPORTED | SUP / SUP / SUP | 0/3 |  |
| q04 | UNSUPPORTED | SUP / SUP / SUP | 0/3 |  |
| q05 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 |  |
| q06 | UNSUPPORTED | SUP / SUP / SUP | 0/3 |  |
| q07 | UNSUPPORTED | SUP / SUP / SUP | 0/3 | r1: evidence mentions year 2016, 2017 (claim cites 2017) |
| q08 | UNSUPPORTED | UNSUP / UNSUP / UNSUP | 3/3 |  |
