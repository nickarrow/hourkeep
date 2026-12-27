"""The titles quoted after "open question" or "open questions", in straight or curly double quotes, which must each be
the ### heading of a question in the open questions (decision record 0036, which takes 2.7b-1's call 5 and the calls
joined to it), so a title renamed and left quoted elsewhere fails. They are read in the extract's fields but Source and
Corrected and in the open questions' fields but Source, and anywhere in SKILL.md, the watch list and the topic files,
where the skill is present, each file's lines joined by single spaces; each title is reported at the line its "open
question" is on. Text inside a dated mark, and a row's Corrected field, are history and are not read. A title quoted
after other words, such as "the question", is not seen. The review pages' generator reads the orientations the same
way."""

from __future__ import annotations

import bisect
from pathlib import Path
from typing import List, Optional, Set

from .constants import EXTRACT, OPEN_QUESTIONS, SKILL, WATCH_LIST
from .files import read_listed, split_lines
from .questions import parse_questions
from .quotes import unknown_title_message, unknown_titles
from .report import Problem
from .rows import Row
from .skill import reference_files

NOT_READ = ("Source", "Corrected")  # a Source quotes its source's words, and a Corrected field is history


def check_quoted_titles(root: Path, files: Optional[List[str]], rows: List[Row], problems: List[Problem]) -> None:
    """Each title quoted after "open question" in the extract, the open questions and the skill, against the ###
    headings of the open questions. Nothing is checked when the open questions are missing, which is reported."""
    data = read_listed(root, OPEN_QUESTIONS, files)
    if data is None:
        return
    questions = parse_questions(split_lines(data), [])
    titles = {question.title for question in questions}
    for path, fields in ((EXTRACT, [field for row in rows for field in row.fields]),
                         (OPEN_QUESTIONS, [field for question in questions for field in question.fields])):
        for field in fields:
            if field.name not in NOT_READ:
                for start, title in unknown_titles(field.value, titles):
                    problems.append(Problem(path, field.line_at(start), "{}: {}".format(
                        field.name, unknown_title_message(title))))
    if read_listed(root, SKILL, files) is None:
        return  # an absent skill is reported, and its other files are not checked
    for path in [SKILL, WATCH_LIST] + reference_files(root, files):
        skill_file = read_listed(root, path, files)
        if skill_file is not None:
            check_file(path, skill_file, titles, problems)


def check_file(path: str, data: bytes, titles: Set[str], problems: List[Problem]) -> None:
    """A file of the skill, its lines stripped and joined by single spaces, so a title broken across lines is read
    whole; each unknown title is reported at the line its match starts on."""
    starts: List[int] = []
    parts: List[str] = []
    offset = 0
    for raw in split_lines(data):
        part = raw.decode("utf-8", "replace").strip()
        starts.append(offset)
        parts.append(part)
        offset += len(part) + 1
    for start, title in unknown_titles(" ".join(parts), titles):
        problems.append(Problem(path, bisect.bisect_right(starts, start), unknown_title_message(title)))
