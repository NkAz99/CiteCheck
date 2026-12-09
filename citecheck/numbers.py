"""Number extraction shared by the verdict guard and the retrieval (post-hoc v6/v7).

The guard's numeric check (agent.guard_verdict) uses numbers_in() and missing_numbers();
retrieval.search uses retrieval_values() to boost chunks that contain the query's numbers.
"""
import re


# --- Numeric check (post-hoc v6, moved from agent.py in v7) ----------------------------------------------------------
# Deliberately narrow: only percentages (97%, +2.3%, 0.1%) and multipliers (3x, 2.4×, "3 times",
# "10,000 times"). Parameter counts (540B), years and arXiv ids are not checked, to limit
# false rejections.
_NUM = r"\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?"
PERCENT_RE = re.compile(rf"(?<![\d.,])({_NUM})\s*%")
MULTIPLIER_RE = re.compile(rf"(?<![\d.,])({_NUM})\s*(?:[x×](?![a-z0-9])|-?\s*times\b)", re.IGNORECASE)


def normalise_numbers_text(text):
    r"""Undo the LaTeX that arXiv abstracts use for these numbers: 3$\times$ -> 3×, 15\% -> 15%."""
    return (text or "").replace(r"\times", "×").replace(r"\%", "%").replace("$", "")


def numbers_in(text):
    """{(kind, value): shown} for every percentage and multiplier in the text.
    Thousands commas, x/×/'times', a leading '+' and a space before % are normalised away."""
    text = normalise_numbers_text(text)
    out = {}
    for kind, regex in (("percent", PERCENT_RE), ("multiplier", MULTIPLIER_RE)):
        for m in regex.finditer(text):
            value = round(float(m.group(1).replace(",", "")), 6)
            out.setdefault((kind, value), m.group(0).strip())
    return out


def missing_numbers(claim, texts):
    """The claim's percentages/multipliers that appear nowhere in the retrieved texts (same kind, same value)."""
    found = set()
    for t in texts:
        found |= set(numbers_in(t))
    return [shown for key, shown in numbers_in(claim).items() if key not in found]


# --- Number-aware retrieval (post-hoc v7) -----------------------------------------------
# Plain decimals such as 28.4 or 0.9 (at most 3 digits on each side, so an arXiv id like
# 2106.09685 is not one).
DECIMAL_RE = re.compile(r"(?<![\d.,])(\d{1,3}\.\d{1,3})(?![\d.])")


def retrieval_values(text):
    """The values of every percentage, multiplier and decimal number in the text, as a set.
    For ranking only, so the kind is ignored: "3.6" in a table matches "+3.6%" in a query."""
    values = {value for _, value in numbers_in(text)}
    values |= {round(float(m.group(1)), 6) for m in DECIMAL_RE.finditer(normalise_numbers_text(text))}
    return values
