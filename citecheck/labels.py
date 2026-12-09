"""Label definitions shown to the model. Baseline and agent get the same text."""

REFERENCE_RULES = """Labels for a reference:
- VALID: a real paper matches, and first author, title, year and venue are all correct. Both the arXiv preprint year and the official publication year count as correct. "arXiv" is an accepted venue for any paper that has an arXiv version.
- METADATA_ERROR: the paper clearly exists, but at least one field is wrong: an author who is named (first author or a listed co-author), a title word that changes the meaning, a year that matches neither the preprint nor the publication, or the venue.
- FABRICATED: no real paper has this title with these authors. A title that is close to a real paper but not the same is still FABRICATED."""

CLAIM_RULES = """Labels for a claim about a cited paper:
- SUPPORTED: the paper states what the claim says. Paraphrase is fine, but every number and every part of the claim must match the paper.
- UNSUPPORTED: at least one part is wrong: a number does not match, the result is overstated (e.g. "eliminates" instead of "reduces"), the method is reversed, or the paper does not say it.
How to compare (post-hoc v7):
- The abstract is part of the paper's text. A fact stated in the abstract is stated by the paper.
- A passage about a different comparison, model or benchmark is not a contradiction. Look for the sentence about the claim's own comparison.
- Paraphrase, reordering and a left-out qualifier are fine unless they change the meaning. A change of meaning is a different number, comparison target, direction, or scope (e.g. "all" for "some").
- UNSUPPORTED needs a concrete mismatch, or the absence of the fact after checking both the abstract and the passages."""


def rules_for(item_type: str) -> str:
    return REFERENCE_RULES if item_type == "reference" else CLAIM_RULES
