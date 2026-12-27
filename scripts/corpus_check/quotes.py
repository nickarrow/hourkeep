"""Words the corpus quotes outside a Source (decision record 0036, which takes 2.3a's and 2.4's offers, 2.5a's call 3,
2.5b's call 2, 2.7b-1's call 5, 2.7b-2's call 2 and 2.9's call 6). Each `path:line "words"`, QUOTED_LINE, in a row's
Note, and in an open question's field other than Source, which questions.py checks, whose path has a manifest entry,
has its words on that line, a PDF failing as a Source's does; a [[page N]] line may be quoted, as a Note quotes one to
give a page. A path with no manifest entry is passed over, and so is a bare `:line "words"` that leans on a path named
earlier. The titles quoted after "open question", QUOTED_TITLE, are read here and checked by quoted_titles.py and by
the review pages' generator. Text inside a dated mark, DATED_MARK, is history, as the Formats say under "Pointers and
dated corrections", and is read for neither."""

from __future__ import annotations

from pathlib import Path
from typing import List, Optional, Set, Tuple

from .constants import DATED_MARK, EXTRACT, OPEN_QUESTIONS, QUOTED_LINE, QUOTED_TITLE
from .report import Problem
from .rows import Row
from .sources import cited_line, manifest_paths, words_problem


def mark_spans(text: str) -> List[Tuple[int, int]]:
    """The parts of `text` inside a dated mark, each from a DATED_MARK to the parenthesis that closes it, those opened
    and closed inside it counted, or to the text's end where none does."""
    spans: List[Tuple[int, int]] = []
    for match in DATED_MARK.finditer(text):
        if spans and match.start() < spans[-1][1]:
            continue  # a mark inside a mark is inside the first
        depth, end = 0, len(text)
        for index in range(match.start(), len(text)):
            if text[index] == "(":
                depth += 1
            elif text[index] == ")":
                depth -= 1
                if depth == 0:
                    end = index + 1
                    break
        spans.append((match.start(), end))
    return spans


def outside_marks(text: str, pattern) -> list:
    """The matches of `pattern` in `text` that start outside every dated mark."""
    spans = mark_spans(text)
    return [match for match in pattern.finditer(text) if not any(start <= match.start() < end for start, end in spans)]


def quote_problems(root: Path, value: str, listed: Set[str]) -> List[Tuple[int, str]]:
    """Why each `path:line "words"` in `value`, outside a dated mark, whose path is in `listed`, fails: the path cannot
    be a stored source, is a PDF or cannot be read, the line does not exist, or the words are not on it; each with
    where its match starts in `value`."""
    reasons: List[Tuple[int, str]] = []
    for match in outside_marks(value, QUOTED_LINE):
        path, number, words = match.group(1), int(match.group(2)), match.group(3)
        if path not in listed:
            continue
        reason, line = cited_line(root, path, number)
        reason = reason or words_problem(path, number, words, line)
        if reason is not None:
            reasons.append((match.start(), reason))
    return reasons


def check_note_quotes(root: Path, rows: List[Row], files: Optional[List[str]], problems: List[Problem]) -> None:
    """Each quote in a row's Note, as quote_problems reads it, reported at the line of the extract it starts on."""
    listed = manifest_paths(root, files)
    for row in rows:
        for field in row.fields:
            if field.name == "Note":
                for start, reason in quote_problems(root, field.value, listed):
                    problems.append(Problem(EXTRACT, field.line_at(start), "Note: {}".format(reason)))


def unknown_titles(text: str, titles: Set[str]) -> List[Tuple[int, str]]:
    """Each title quoted after "open question" in `text`, outside a dated mark, that is not in `titles`, even with a
    comma or a full stop at its end taken off, with where its match starts in `text`."""
    found: List[Tuple[int, str]] = []
    for match in outside_marks(text, QUOTED_TITLE):
        title = match.group(1)
        if title not in titles and title.rstrip(",.") not in titles:
            found.append((match.start(), title))
    return found


def unknown_title_message(title: str) -> str:
    return "quotes {!r} as the title of an open question, and no question in {} has that ### heading".format(
        title, OPEN_QUESTIONS)
