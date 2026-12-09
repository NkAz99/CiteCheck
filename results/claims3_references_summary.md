# claims3 (test set) references: v6 (a303256) and v7 (aab0550), 3 runs each, summary only

Files: results/claims3_v6_r1.jsonl, results/claims3_v6_r2.jsonl, results/claims3_v6_r3.jsonl, results/claims3_v7_r1.jsonl, results/claims3_v7_r2.jsonl, results/claims3_v7_r3.jsonl

"before" = v6 code (a303256), "after" = v7 code (aab0550). Item results are deliberately not shown: claims3 is the test set.

| before run | accuracy | false SUPPORTED (wrong claim accepted) | false UNSUPPORTED (true claim rejected) |
|---|---|---|---|
| r1 | 11/14 (78.6%) | 1 | 2 |
| r2 | 10/14 (71.4%) | 2 | 2 |
| r3 | 10/14 (71.4%) | 2 | 2 |

| after run | accuracy | false SUPPORTED (wrong claim accepted) | false UNSUPPORTED (true claim rejected) |
|---|---|---|---|
| r1 | 12/14 (85.7%) | 1 | 1 |
| r2 | 11/14 (78.6%) | 2 | 1 |
| r3 | 13/14 (92.9%) | 1 | 0 |

