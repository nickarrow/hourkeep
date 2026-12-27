"""The lines of a stored source that the manifest marks superseded, as it marks the June 3 printing of the interim
final rule superseded for 42 CFR 435.557 and 435.558 (decision record 0036, which takes 2.6a's call 3 and the calls
joined to it). For each section number a superseded item's scope names, the lines run from each line of the file that
is that section's heading, a section sign and the number alone once any markup is taken off, to the line before the
next section's heading, or to the file's end. A row's Source or an open question's on one of those lines rests on
text another source governs, and fails. A section the file holds no heading for marks no lines, and warns, naming the
item, the section and the file, since no Source is then checked against it (the close-out's third review, A-4)."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Dict, List, NamedTuple, Optional, Tuple

from .constants import MANIFEST, SOURCE
from .files import read_lines
from .report import Problem
from .sources import manifest_entries

SCOPE_SECTION = re.compile(r"\d+\.\d+")
MARKUP = re.compile(r"<[^>]*>")
SECTION_HEADING = re.compile(r"^\u00a7\s*(\d+\.\d+)$")


class SupersededLines(NamedTuple):
    """Lines `first` to `last` of a file, counted from 1, hold `section`, for which `by` supersedes it in `scope`."""
    first: int
    last: int
    section: str
    scope: str
    by: str


def heading_lines(lines: List[bytes]) -> List[Tuple[int, str]]:
    """Each section heading's line, counted from 1, and its section number."""
    found = []
    for number, raw in enumerate(lines, start=1):
        match = SECTION_HEADING.match(MARKUP.sub("", raw.decode("utf-8", errors="replace")).strip())
        if match:
            found.append((number, match.group(1)))
    return found


def superseded_lines(root: Path, files: Optional[List[str]],
                     warnings: Optional[List[Problem]] = None) -> Dict[str, List[SupersededLines]]:
    """The superseded lines of each manifest path whose entry holds a superseded item naming a section. Where
    `warnings` is given, each section an item names that its file holds no heading for goes in it."""
    found: Dict[str, List[SupersededLines]] = {}
    for entry in manifest_entries(root, files):
        path, items = entry.get("path"), entry.get("superseded")
        if not isinstance(path, str) or not isinstance(items, list):
            continue
        for item in items:
            scope = item.get("scope") if isinstance(item, dict) else None
            sections = SCOPE_SECTION.findall(scope) if isinstance(scope, str) else []
            lines = read_lines(root / path) if sections else None
            if lines is None:
                continue
            headings = heading_lines(lines)
            for section in sections:
                if warnings is not None and section not in {heading for _, heading in headings}:
                    warnings.append(Problem(MANIFEST, 0, "warning: the superseded item of {} by {} for {!r} names "
                                            "\u00a7 {}, and {} holds no heading for it, so it marks no lines".format(
                                                path, item.get("by"), scope, section, path)))
            for index, (first, section) in enumerate(headings):
                if section in sections:
                    last = headings[index + 1][0] - 1 if index + 1 < len(headings) else len(lines)
                    found.setdefault(path, []).append(SupersededLines(first, last, section, scope, str(item.get("by"))))
    return found


def superseded_problem(value: str, superseded: Dict[str, List[SupersededLines]]) -> Optional[str]:
    """Why a Source rests on superseded lines, or None; a Source in no form of a stored source is passed over."""
    match = SOURCE.match(value)
    if match is None:
        return None
    path, number = match.group(1), int(match.group(2))
    for lines in superseded.get(path, []):
        if lines.first <= number <= lines.last:
            return "line {} of {} is in \u00a7 {}, and the manifest marks {} superseded for {!r} by {}".format(
                number, path, lines.section, path, lines.scope, lines.by)
    return None
