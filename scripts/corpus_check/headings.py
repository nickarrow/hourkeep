"""The blank lines around the headings of the extract and the open questions: each heading has a blank line before
it, unless it is on line 1, and one after it, unless it is the file's last line (decision record 0036, which takes
2.5a's call 3 and the calls joined to it). The topic files keep no such rule."""

from __future__ import annotations

from typing import List

from .constants import HEADING
from .report import Problem


def check_heading_spacing(path: str, lines: List[bytes], problems: List[Problem]) -> None:
    """Each heading in `lines`, split as grep -n numbers them, without a blank line before or after it, reported at
    the heading. A line holding only spaces or tabs is blank, as the extract's and the questions' readers take it."""
    for index, raw in enumerate(lines):
        if not HEADING.match(raw.decode("utf-8", errors="replace")):
            continue
        if index > 0 and lines[index - 1].strip() != b"":
            problems.append(Problem(path, index + 1, "a heading needs a blank line before it"))
        if index + 1 < len(lines) and lines[index + 1].strip() != b"":
            problems.append(Problem(path, index + 1, "a heading needs a blank line after it"))
