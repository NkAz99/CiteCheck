"""Ground the reference fields the model extracted in the reference text itself (post-hoc v9, flag G).

The model passes title, authors, year and venue to check_reference. A 7B model sometimes invents
or "corrects" fields (r02: 18 invented co-authors). Before the call, every field is checked against
the (sanitised) input text and replaced by what the input actually says:

- an author surname is kept only if it occurs in the input (case- and accent-insensitive);
- the year is kept only if it occurs in the input; otherwise the year that does occur is used, or
  0 if there is none (0 means "not checked" in compare_ref);
- the title is kept only if it matches a span of the input (normalised similarity >= 0.9);
  otherwise it is taken from the input: the text after "(year)." up to the next full stop;
- the venue is kept only if it occurs in the input; otherwise it is left empty.
Every correction is returned as a note for the trace.
"""
import re
import unicodedata
from difflib import SequenceMatcher

TITLE_SIMILARITY = 0.9
# a year, but not the first part of an arXiv id such as 2005.14165
YEAR_RE = re.compile(r"(?<![\d.])((?:19|20)\d{2})(?![\d]|\.\d)")
# "(2020). Title of the paper. Venue" -> "Title of the paper"
TITLE_AFTER_YEAR_RE = re.compile(r"\((?:19|20)\d{2}[a-z]?\)\.\s*(.+?)\.(?=\s|$)")


# letters that NFKD does not split into a base letter and an accent
EXTRA_FOLD = str.maketrans({"ø": "o", "Ø": "o", "ł": "l", "Ł": "l", "đ": "d", "Đ": "d", "ß": "ss",
                            "æ": "ae", "Æ": "ae", "œ": "oe", "Œ": "oe", "ı": "i", "þ": "th", "Þ": "th"})


def fold(text):
    """Lower case without accents: 'Müller' -> 'muller', 'Øster' -> 'oster'."""
    text = unicodedata.normalize("NFKD", str(text or "").translate(EXTRA_FOLD))
    return "".join(c for c in text if not unicodedata.combining(c)).lower()


def words(text):
    return re.findall(r"[a-z0-9]+", fold(text))


def occurs(phrase, text):
    """True if the words of `phrase` occur as a contiguous word sequence in `text`."""
    p, t = words(phrase), words(text)
    if not p:
        return False
    return any(t[i:i + len(p)] == p for i in range(len(t) - len(p) + 1))


def input_years(text):
    return YEAR_RE.findall(text or "")


def best_title_span(title, text):
    """Best normalised similarity between the title and any span of the input of similar length."""
    tw, iw = words(title), words(text)
    if not tw or not iw:
        return 0.0
    target, best = " ".join(tw), 0.0
    for n in range(max(1, len(tw) - 2), len(tw) + 3):
        for i in range(0, max(1, len(iw) - n + 1)):
            best = max(best, SequenceMatcher(None, target, " ".join(iw[i:i + n])).ratio())
    return best


def title_from_input(text):
    m = TITLE_AFTER_YEAR_RE.search(text or "")
    return m.group(1).strip() if m else None


def ground_reference_args(args, text):
    """Return (grounded_args, notes). `args` are the model's check_reference arguments."""
    args = dict(args or {})
    notes = []

    authors = args.get("authors")
    if isinstance(authors, str):
        authors = [a for a in re.split(r"[;,]| and ", authors) if a.strip()]
    if isinstance(authors, list):
        kept = [a for a in authors if occurs(a, text)]
        dropped = [a for a in authors if a not in kept]
        if dropped:
            notes.append(f"authors not in the input dropped: {dropped}")
        args["authors"] = kept

    years = input_years(text)
    year = str(args.get("year", "")).strip()
    if year not in years:
        new = int(years[0]) if years else 0
        notes.append(f"year {year or '(none)'} not in the input: " +
                     (f"input year {new} used" if years else "no year in the input, sent as 0 (not checked)"))
        args["year"] = new

    title = str(args.get("title", "") or "")
    if best_title_span(title, text) < TITLE_SIMILARITY:
        new = title_from_input(text)
        if new:
            notes.append(f"title '{title}' does not match the input: '{new}' taken from the input")
            args["title"] = new
        else:
            notes.append(f"title '{title}' does not match the input and no '(year). Title.' span was found; kept")

    venue = str(args.get("venue", "") or "")
    if venue and not occurs(venue, text):
        notes.append(f"venue '{venue}' not in the input: left empty")
        args["venue"] = ""
    return args, notes
