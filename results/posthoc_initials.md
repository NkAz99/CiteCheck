# Post-hoc experiment: ignore initials-only author entries

**This is a post-hoc experiment, made after seeing the eval results. The headline numbers stay those in
`results/agent.jsonl` / `results/compare_baseline_vs_agent.md`.** It targets a failure found in the error analysis,
so the gain is an optimistic estimate and is not evidence of improvement on unseen data.

- **Change** (commit `1766df3`): `citecheck/compare_ref.py` gets `is_initials(name)` (true when every word of the entry is a
  single letter, e.g. "E. J.", "P", "N. F."), and `check_reference` drops such entries from the cited author list
  before comparing positions. Real short surnames (Hu, Le, Li, Yu, Ng) are kept.
- **Why**: qwen2.5:7b sometimes passes the first author's initials as a second author (`["Hu", "E. J."]`), so the
  author check compared "j" with the real second author and failed on correct references (r01, r03, r07).
- **Run**: `python -m eval.run --system agent --out results/agent_v2.jsonl`, 282 s, 40 rows, no errors. Same model,
  prompt (byte-identical with retrieval on), tools and settings as `agent.jsonl`, except this filter. The
  `num_predict` cap added later (bug fix 2 in RUN_NOTES.md) did not affect any answer.

## Result

| | agent (headline) | agent_v2 (post-hoc) |
|---|---|---|
| all | 82.5% [70.0%, 92.5%] | 90.0% [80.0%, 97.5%] |
| reference | 83.3% | 95.8% |
| claim | 81.2% | 81.2% |

- Fixed: **3** (r01, r03, r07, all VALID that were METADATA_ERROR); broken: **0**; every other prediction unchanged.
- Difference +7.5 points, 95% paired bootstrap CI [+0.0%, +17.5%]: the lower bound touches 0, so by the
  harness's rule this is within noise.
- Still wrong after the fix: r02 (the model makes up a long co-author list after "Brown", which this filter does not
  address), and the claims c01, c07, c08.
- Run-to-run variation: even with temperature 0 and seed 0, the two runs are not bit-identical. 6 of 40 items took
  a different tool path (e.g. different made-up author lists for r02 and r10), and the evidence wording differs on 27.
  The final labels only changed on the three items the fix targets.

## Full comparison (python -m eval.compare results/agent.jsonl results/agent_v2.jsonl)


### agent

| subset | accuracy | 95% CI | n |
|---|---|---|---|
| all | 82.5% | [70.0%, 92.5%] | 40 |
| reference | 83.3% | [66.7%, 95.8%] | 24 |
| claim | 81.2% | [62.5%, 100.0%] | 16 |
| hard | 81.8% | [54.5%, 100.0%] | 11 |

| gold \ pred | VALID | METADATA_ERROR | FABRICATED | SUPPORTED | UNSUPPORTED |
|---|---|---|---|---|---|
| VALID | 4 | 4 | 0 | 0 | 0 |
| METADATA_ERROR | 0 | 8 | 0 | 0 | 0 |
| FABRICATED | 0 | 0 | 8 | 0 | 0 |
| SUPPORTED | 0 | 0 | 0 | 5 | 3 |
| UNSUPPORTED | 0 | 0 | 0 | 0 | 8 |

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

## Paired comparison: agent -> agent_v2 (40 shared items)

- Fixed (agent wrong, agent_v2 right): **3** ['r01', 'r03', 'r07']
- Broken (agent right, agent_v2 wrong): **0** []
- Accuracy difference (agent_v2 - agent): **+7.5%**, 95% bootstrap CI [+0.0%, +17.5%]: the interval includes 0, so the difference is within noise.

