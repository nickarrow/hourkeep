"""The reading level of a plain field, as decision record 0028 sets it: the Flesch-Kincaid grade, counted as the
readability pilot of 2026-12-15 counted it. ABBREV, sentences, words, syllables and measure are the pilot's own
functions, moved here with their arithmetic unchanged; only type hints and docstrings were added. split_sentences and
grade are new. Increment 2.11b measures the review pages' orientations with measure_counting_identifiers and
grade_counting_identifiers, which count each row identifier as one word of one syllable and call measure
unchanged. Nothing here reads a file."""

from __future__ import annotations

import re
from typing import Container, List, Tuple

from .constants import IDENTIFIER_SHAPED

# Tokens ending in a full stop that do not end a sentence.
ABBREV = {'v.', 'U.S.C.', 'U.S.', 'No.', 'Oct.', 'p.', 'Pub.', 'L.', 'D.', 'Mass.', 'e.g.', 'i.e.'}


def sentences(text: str) -> int:
    """The number of sentences in `text`, at least 1. A token ends a sentence when it is not in ABBREV and ends in a
    full stop, question mark or exclamation mark, with any closing quotation marks or brackets after it, or when it
    is the text's last token."""
    tokens = text.split()
    count = 0
    for i, tok in enumerate(tokens):
        if tok in ABBREV:
            continue
        if re.search(r'[.!?]["\u201d\u2019)\]]*$', tok):
            count += 1
        elif i == len(tokens) - 1:
            count += 1
    return max(count, 1)


def words(text: str) -> List[str]:
    """The words of `text`: its tokens, split on white space, that hold a letter or a digit."""
    return [t for t in text.split() if re.search(r'[A-Za-z0-9]', t)]


def syllables(word: str) -> int:
    """The syllables in `word`: its runs of the vowels a, e, i, o, u and y, once its other characters are dropped,
    and at least 1."""
    groups = re.findall(r'[aeiouy]+', re.sub(r'[^a-z]', '', word.lower()))
    return max(len(groups), 1)


def measure(text: str) -> Tuple[float, float, int]:
    """The Flesch-Kincaid grade of `text`, its words a sentence and its sentences. The grade is 0.39 times the words
    a sentence, plus 11.8 times the syllables a word, less 15.59."""
    w = words(text)
    n_s = sentences(text)
    wps = len(w) / n_s
    grade = 0.39 * wps + 11.8 * sum(syllables(x) for x in w) / len(w) - 15.59
    return grade, wps, n_s


def split_sentences(text: str) -> List[str]:
    """The sentences of `text`, cut where `sentences` counts an end, each its tokens joined by single spaces. Tokens
    after the last end, which only a text ending in an abbreviation leaves, join the last sentence, or make the only
    one, as `sentences` counts at least 1. A text with no token gives no sentence."""
    tokens = text.split()
    found: List[str] = []
    current: List[str] = []
    for i, tok in enumerate(tokens):
        current.append(tok)
        if tok in ABBREV:
            continue
        if re.search(r'[.!?]["\u201d\u2019)\]]*$', tok) or i == len(tokens) - 1:
            found.append(' '.join(current))
            current = []
    if current:
        if found:
            found[-1] = found[-1] + ' ' + ' '.join(current)
        else:
            found.append(' '.join(current))
    return found


def grade(text: str) -> float:
    """The Flesch-Kincaid grade of `text`, rounded to one decimal place."""
    return round(measure(text)[0], 1)


# The word of one syllable that stands in for a row identifier when an orientation is measured.
IDENTIFIER_STAND_IN = "x"


def measure_counting_identifiers(text: str, identifiers: Container[str]) -> Tuple[float, float, int]:
    """What `measure` gives for `text` once each word shaped like a row identifier, by IDENTIFIER_SHAPED, that is in
    `identifiers` is replaced by a word of one syllable. The punctuation around it stays, so it ends a sentence or
    not as before, and it counts as one word as before. Any other word, a hyphenated one included, is measured by its
    letters."""
    counted = IDENTIFIER_SHAPED.sub(
        lambda match: IDENTIFIER_STAND_IN if match.group(0) in identifiers else match.group(0), text)
    return measure(counted)


def grade_counting_identifiers(text: str, identifiers: Container[str]) -> float:
    """The grade `measure_counting_identifiers` gives for `text`, rounded to one decimal place."""
    return round(measure_counting_identifiers(text, identifiers)[0], 1)
