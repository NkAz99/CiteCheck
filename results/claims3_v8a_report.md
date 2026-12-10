# claims3 (now development): v8a (ccf046c, seed off), 1 run

Files: results/claims3_v8a_r1.jsonl

|  run | accuracy | false SUPPORTED (wrong claim accepted) | false UNSUPPORTED (true claim rejected) |
|---|---|---|---|
| r1 | 11/14 (78.6%) | 3 ['b04', 'b06', 'b07'] | 0 [] |

| item | gold | before (runs) | right | notes |
|---|---|---|---|---|
| a01 | SUPPORTED | SUP | 1/1 |  |
| a02 | SUPPORTED | SUP | 1/1 |  |
| a03 | SUPPORTED | SUP | 1/1 |  |
| a04 | SUPPORTED | SUP | 1/1 |  |
| a05 | SUPPORTED | SUP | 1/1 |  |
| a06 | SUPPORTED | SUP | 1/1 |  |
| b01 | UNSUPPORTED | UNSUP | 1/1 | r1: guard: SUPPORTED -> UNSUPPORTED: number(s) 250% not found in the retrieved text |
| b02 | UNSUPPORTED | UNSUP | 1/1 |  |
| b03 | UNSUPPORTED | UNSUP | 1/1 |  |
| b04 | UNSUPPORTED | SUP | 0/1 |  |
| b05 | UNSUPPORTED | UNSUP | 1/1 |  |
| b06 | UNSUPPORTED | SUP | 0/1 |  |
| b07 | UNSUPPORTED | SUP | 0/1 |  |
| b08 | UNSUPPORTED | UNSUP | 1/1 |  |
