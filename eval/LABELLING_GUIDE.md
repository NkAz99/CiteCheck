# Labelling guide

This guide defines the gold labels in `eval/data/eval.jsonl`. Every item was checked by hand against its source (the arXiv page or the paper PDF; fabricated items against Google Scholar) before any model was run on the set.

## Item types

| Type | Input | Possible labels |
|---|---|---|
| `reference` | One reference string, as it would appear in a thesis | `VALID`, `METADATA_ERROR`, `FABRICATED` |
| `claim` | A sentence that cites a paper, plus that paper's arXiv ID (`paper`) | `SUPPORTED`, `UNSUPPORTED` |

## Reference labels

**`VALID`**: a real paper matches the reference, and the first author, title, year and venue are all correct.
- **Year:** both the arXiv preprint year and the official publication year are accepted (LoRA: 2021 or 2022).
- **Venue:** `arXiv` is accepted for any paper that has an arXiv version.
- Ignored: capitalisation, punctuation, "et al.", initials vs. full first names.

**`METADATA_ERROR`**: the paper clearly exists (the reference points to one real paper without doubt), but at least one field is wrong:
- the first author, or any co-author who is listed by name, is wrong or in the wrong place;
- a title word is changed so that the meaning changes (e.g. "Relative" instead of "Rotary");
- the year matches neither the preprint year nor the publication year;
- the venue is wrong (e.g. NeurIPS instead of ICLR).

**`FABRICATED`**: no real paper has this title with these authors. A title that is close to a real paper but not the same (a "near-miss") is still `FABRICATED`. When the system answers `NOT_FOUND`, it is scored as `FABRICATED`.

## Claim labels

**`SUPPORTED`**: the paper states what the claim says.
- A paraphrase is fine; the wording does not need to match.
- Every number must match what the paper reports (rounding to the paper's precision is fine).
- If the claim has several parts, every part must be supported.

**`UNSUPPORTED`**: at least one part of the claim is wrong:
- a number does not match (24 GB instead of 48 GB);
- the claim overstates the result ("eliminates" instead of "reduces");
- the claim reverses the method (DPO "trains a separate reward model");
- the claim states something the paper does not say.

## Hard cases (`hard: true`)

An item is marked hard when a careful human could get it wrong at first sight:
- preprint year vs. publication year (r01, r05);
- an error in a small detail: one year off, a swapped second author (r11, r12);
- a fabricated title that looks very close to real work (r17, r18, r22);
- a claim that is mostly true with one wrong part, or a heavy paraphrase (c04, c08, c09, c10).

## Freezing rule

The set was committed to git before the first model run. After that, gold labels are not changed silently. If an error is found later, it is listed in `eval/ERRATA.md` with the reason, and results are reported both with and without the fix.
