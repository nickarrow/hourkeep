"""The skill, .kiro/skills/medicaid-community-engagement/: its main file, SKILL.md, with its frontmatter, length,
headings, links to its topic files and link to its watch list file, watch-list.md, which must exist; and each topic
file in references/, with its title, which is the ## heading of a topic in the extract and no other topic file's
title, linked in the order of those headings, its length, its groups, and each rule item's identifier, citation and
numbers, each in its row's Rule or State election, and that the item's row stands under the topic the file's title
names. An item that restates an open question's working answer is checked against
the working answers instead, each of which has exactly one such item (decision record 0023)."""

from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Optional, Tuple

from .constants import (
    BRACKETED, CITATION_PARAGRAPH, EXTRACT, FENCE, FRONTMATTER_KEY, HEADING, LIST_ITEM, NUMBER, OPEN_QUESTIONS,
    REFERENCES, SKILL, SKILL_DESCRIPTION_MAX, SKILL_FOLDER, SKILL_HEADINGS, SKILL_ITEM_END, SKILL_MAX_LINES,
    TOPIC_LINK, TOPIC_MAX_LINES, TOPIC_NAME, TOPIC_TITLE, TOPICS_HEADING, WATCH_LIST, WATCH_LIST_HEADING,
    WATCH_LIST_LINK, WORKING_ANSWER_ITEM, WORKING_ANSWER_TITLE,
)
from .files import read_listed, split_lines
from .report import Counts, Problem
from .rows import Row


def skill_frontmatter(lines: List[str], problems: List[Problem]) -> None:
    """The frontmatter between `---` lines: name equal to the skill's folder, and a description that is not empty
    and at most SKILL_DESCRIPTION_MAX characters, its continuation lines joined by single spaces."""
    if not lines or lines[0].rstrip() != "---":
        problems.append(Problem(SKILL, 0, "the skill has no frontmatter between --- lines"))
        return
    values = {}  # key -> (value, line)
    key = None
    for number, line in enumerate(lines[1:], start=2):
        if line.rstrip() == "---":
            break
        match = FRONTMATTER_KEY.match(line)
        if match:
            key = match.group(1)
            values[key] = (match.group(2).strip(), number)
        elif key is not None and line.startswith(" "):
            values[key] = ((values[key][0] + " " + line.strip()).strip(), values[key][1])
    else:
        problems.append(Problem(SKILL, 0, "the skill's frontmatter has no closing --- line"))
        return
    folder = SKILL.split("/")[-2]
    name, line = values.get("name", ("", 0))
    if name == "":
        problems.append(Problem(SKILL, line, "the skill's frontmatter lacks its name"))
    elif name != folder:
        problems.append(Problem(SKILL, line, "the skill's name {!r} is not its folder's, {!r}".format(name, folder)))
    description, line = values.get("description", ("", 0))
    if description == "":
        problems.append(Problem(SKILL, line, "the skill's frontmatter lacks its description"))
    elif len(description) > SKILL_DESCRIPTION_MAX:
        problems.append(Problem(SKILL, line, "the skill's description has {} characters, more than {:,}".format(
            len(description), SKILL_DESCRIPTION_MAX)))


def fenced_lines(lines: List[str]) -> List[bool]:
    """Whether each line is inside a fenced code block, its opening and closing lines included. A fence left open
    runs to the end of the file."""
    inside: List[bool] = []
    fence: Optional[str] = None  # the opening run of backticks or tildes, while a fence is open
    for line in lines:
        match = FENCE.match(line)
        if fence is None:
            fence = match.group(1) if match else None
            inside.append(fence is not None)
            continue
        inside.append(True)
        run = line.strip()
        if match and run == match.group(1) and run[0] == fence[0] and len(run) >= len(fence):
            fence = None
    return inside


def decoded_lines(data: bytes) -> List[str]:
    return [line.decode("utf-8", errors="replace") for line in split_lines(data)]


def check_length(path: str, lines: List[str], most: int, problems: List[Problem]) -> None:
    if len(lines) > most:
        problems.append(Problem(path, 0, "the file has {} lines, more than {} lines".format(len(lines), most)))


def check_bracketed(path: str, lines: List[str], by_identifier: Dict[str, Row], problems: List[Problem]) -> None:
    """Anywhere in the file, frontmatter and fences included, a bracketed identifier-shaped word must name a row."""
    for number, line in enumerate(lines, start=1):
        for match in BRACKETED.finditer(line):
            if match.group(1) not in by_identifier:
                problems.append(Problem(path, number, "[{}] names no row".format(match.group(1))))


def topic_links(lines: List[str], fenced: List[bool], problems: List[Problem]) -> List[Tuple[str, int]]:
    """Each list item under ## Topics, which must start with a link to its topic file: the link's target, relative to
    the skill's folder, and the item's line. A line in a fenced code block is neither a heading nor an item."""
    links: List[Tuple[str, int]] = []
    in_topics = False
    for number, line in enumerate(lines, start=1):
        if fenced[number - 1]:
            continue
        heading = HEADING.match(line)
        if heading and len(heading.group(1)) <= 2:
            in_topics = line.rstrip() == TOPICS_HEADING
        elif in_topics and LIST_ITEM.match(line):
            match = TOPIC_LINK.match(LIST_ITEM.sub("", line, count=1).strip())
            if match is None:
                problems.append(Problem(SKILL, number, "a list item under {} starts with a link to its topic file, "
                                        "[<title>](references/<name>.md)".format(TOPICS_HEADING)))
            else:
                links.append((match.group(1), number))
    return links


def check_watch_list(root: Path, files: Optional[List[str]], stripped: List[str], by_identifier: Dict[str, Row],
                     problems: List[Problem]) -> None:
    """The watch list file, WATCH_LIST, exists, and the text under WATCH_LIST_HEADING, up to the next # or ##
    heading, links it (decision record 0021). A bracketed identifier-shaped word in the file must name a row, as
    anywhere in the skill. `stripped` is SKILL.md's lines with those in a fenced code block emptied, so a fence holds
    neither a heading nor the link. A missing heading is reported with the other headings rather than here."""
    data = read_listed(root, WATCH_LIST, files)
    if data is None:
        problems.append(Problem(WATCH_LIST, 0, "the skill's watch list file is missing"))
    else:
        check_bracketed(WATCH_LIST, decoded_lines(data), by_identifier, problems)
    if WATCH_LIST_HEADING not in stripped:
        return
    start = stripped.index(WATCH_LIST_HEADING) + 1
    for line in stripped[start:]:
        heading = HEADING.match(line)
        if heading and len(heading.group(1)) <= 2:
            break
        if WATCH_LIST_LINK.search(line):
            return
    problems.append(Problem(SKILL, start, "{} does not link {}".format(WATCH_LIST_HEADING,
                                                                       WATCH_LIST[len(SKILL_FOLDER):])))
def check_topic_order(target: str, number: int, data: bytes, topics: List[str], last: Optional[Tuple[int, str]],
                      problems: List[Problem]) -> Optional[Tuple[int, str]]:
    """A topic file linked from ## Topics at line `number`, whose title must come after `last`'s among `topics`, the
    extract's ## headings, so the links keep the extract's order (decision record 0036, which takes 2.5b's call 2 and
    2.5c's call 10). Returns its place and title, or `last` when its title is no topic's, which is reported where
    the title stands."""
    lines = decoded_lines(data)
    title = lines[0][2:].strip() if lines and TOPIC_TITLE.match(lines[0]) else ""
    if title not in topics:
        return last
    place = topics.index(title)
    if last is not None and place < last[0]:
        problems.append(Problem(SKILL, number, "the topic link {} is out of order; {} links the topic files in the "
                                "order of the extract's ## headings, and its title, {!r}, comes before {!r} "
                                "there".format(target, TOPICS_HEADING, title, last[1])))
        return last
    return place, title


def reference_files(root: Path, files: Optional[List[str]]) -> List[str]:
    """Every .md file directly in references/, as git lists them, or from the disk when git could not list them."""
    if files is not None:
        return sorted(path for path in files if path.startswith(REFERENCES) and path.endswith(".md")
                      and "/" not in path[len(REFERENCES):])
    try:
        return sorted(REFERENCES + entry.name for entry in (root / REFERENCES).iterdir()
                      if entry.name.endswith(".md") and entry.is_file())
    except OSError:
        return []


def topic_rule_items(path: str, lines: List[str], fenced: List[bool],
                     problems: List[Problem]) -> List[Tuple[str, int, bool]]:
    """Each list item in a topic file, its lines joined by single spaces, with its first line and whether a ## group
    heading stands above it; a # heading ends the group, a deeper one does not. A continuation line takes exactly
    two spaces; any other indent is reported. A line in a fenced code block is neither a heading nor part of an
    item."""
    items: List[List] = []
    in_group = False
    item: Optional[List] = None
    for number, line in enumerate(lines, start=1):
        if fenced[number - 1]:
            item = None
            continue
        heading = HEADING.match(line)
        if heading:
            if len(heading.group(1)) <= 2:
                in_group = len(heading.group(1)) == 2
            item = None
        elif LIST_ITEM.match(line):
            item = [LIST_ITEM.sub("", line, count=1).strip(), number, in_group]
            items.append(item)
        elif item is not None and line.strip() and line[:1] in (" ", "\t"):
            if line.startswith("  ") and not line.startswith("   "):
                item[0] = (item[0] + " " + line.strip()).strip()
            else:
                problems.append(Problem(path, number, "a rule item's continuation line is indented exactly two "
                                        "spaces"))
                item = None
        else:
            item = None
    return [(text, first, grouped) for text, first, grouped in items]


def check_rule_item(path: str, text: str, first: int, by_identifier: Dict[str, Row], problems: List[Problem],
                    counts: Counts, found: Dict[str, Tuple[str, int]], title: Optional[str]) -> None:
    """One rule item. `found` maps each row's identifier to where its first rule item stands; a second one for the
    same row is reported, whatever else is wrong with either. `title` is the topic file's title when it is the
    heading of a topic in the extract, and None when it is not, which is reported where the title stands; the item's
    row must stand under that heading. An item in the wrong file is not counted among the skill items matched."""
    match = SKILL_ITEM_END.match(text)
    if match is None:
        problems.append(Problem(path, first, "a rule item ends with [identifier] citation"))
        return
    before, identifier, citation = match.group(1), match.group(2), match.group(3)
    if identifier in by_identifier:
        if identifier in found:
            problems.append(Problem(path, first, "{} has more than one rule item; the first is at {}:{}".format(
                identifier, *found[identifier])))
        else:
            found[identifier] = (path, first)
    if before.strip() == "":
        problems.append(Problem(path, first, "a rule item has words before its identifier"))
        return
    row = by_identifier.get(identifier)
    if row is None:
        return  # reported where the bracketed identifier stands
    row_citation = (row.values("Citation") or [""])[0]
    matched = True
    if title is not None and row.topic != title:
        problems.append(Problem(path, first, "{}'s row is under the topic {!r} in the extract, so its rule item "
                                "goes in that topic's file, not in the file titled {!r}".format(identifier, row.topic,
                                                                                              title)))
        matched = False
    if citation != row_citation:
        problems.append(Problem(path, first, "the citation {!r} is not {}'s citation, {!r}".format(
            citation, identifier, row_citation)))
        matched = False
    # A number may stand in the row's State election too, such as a paragraph the state's choice turns on (decision
    # record 0036, which takes 2.5b's call 12).
    in_rule = set(NUMBER.findall(CITATION_PARAGRAPH.sub(" ", " ".join(row.values("Rule")
                                                                      + row.values("State election")))))
    for number in NUMBER.findall(CITATION_PARAGRAPH.sub(" ", before)):
        if number not in in_rule:
            problems.append(Problem(path, first, "the number {} is not in {}'s Rule or State election".format(
                number, identifier)))
            matched = False
    if matched:
        counts.skill_items += 1


def check_working_answer_item(path: str, text: str, first: int, answers: Dict[str, Tuple[str, int]],
                              problems: List[Problem], restated: Dict[str, Tuple[str, int]]) -> None:
    """One item restating a working answer: it ends with WORKING_ANSWER_TITLE and the title of an open question in
    `answers`, the working answers by title, and each number before that is in the question's Working answer or Next
    step. `restated` maps each title to where its first item stands; a second one is reported. The item is not
    counted among the skill items matched (decision record 0023)."""
    if WORKING_ANSWER_TITLE not in text:
        problems.append(Problem(path, first, "a working-answer item ends with {!r} and the title of its open "
                                "question".format(WORKING_ANSWER_TITLE)))
        return
    before, title = text.rsplit(WORKING_ANSWER_TITLE, 1)
    title = title.strip()
    if title not in answers:
        problems.append(Problem(path, first, "a working-answer item ends with {!r} and the title of its open "
                                "question; {!r} names no open question holding a working answer".format(
                                    WORKING_ANSWER_TITLE, title)))
        return
    if title in restated:
        problems.append(Problem(path, first, "the working answer of {!r} has more than one rule item; the first is at "
                                "{}:{}".format(title, *restated[title])))
    else:
        restated[title] = (path, first)
    if before[len(WORKING_ANSWER_ITEM):].strip() == "":
        problems.append(Problem(path, first, "a working-answer item has words before its open question"))
        return
    in_answer = set(NUMBER.findall(CITATION_PARAGRAPH.sub(" ", answers[title][0])))
    for number in NUMBER.findall(CITATION_PARAGRAPH.sub(" ", before[len(WORKING_ANSWER_ITEM):])):
        if number not in in_answer:
            problems.append(Problem(path, first, "the number {} is not in the Working answer or Next step of "
                                    "{!r}".format(number, title)))


def check_topic_file(path: str, data: bytes, by_identifier: Dict[str, Row], topics: List[str],
                     problems: List[Problem], counts: Counts, found: Dict[str, Tuple[str, int]],
                     titles: Dict[str, str], answers: Dict[str, Tuple[str, int]],
                     restated: Dict[str, Tuple[str, int]]) -> None:
    """One topic file. `topics` holds the text of the extract's ## topic headings, one of which is its title, and
    `titles` each title an earlier topic file has, with that file's path; no two topic files share one. An item that
    opens with WORKING_ANSWER_ITEM is checked against `answers`, the working answers, with `restated`."""
    lines = decoded_lines(data)
    check_length(path, lines, TOPIC_MAX_LINES, problems)
    title = lines[0][2:].strip() if lines else ""
    topic: Optional[str] = None  # the title, once it is known to be a topic's heading, which each item's row is under
    if not lines or not TOPIC_TITLE.match(lines[0]):
        problems.append(Problem(path, 1 if lines else 0, "a topic file's first line is # and its title"))
    elif title not in topics:
        problems.append(Problem(path, 1, "the topic file's title {!r} is not the ## heading of a topic in the "
                                "extract".format(title)))
    elif title in titles:
        problems.append(Problem(path, 1, "the topic file's title {!r} is the title of {} too; each topic has one "
                                "topic file".format(title, titles[title])))
    else:
        titles[title] = path
    if lines and TOPIC_TITLE.match(lines[0]) and title in topics:
        topic = title
    check_bracketed(path, lines, by_identifier, problems)
    items = topic_rule_items(path, lines, fenced_lines(lines), problems)
    if not items:
        problems.append(Problem(path, 0, "the topic file holds no rule item"))
    for text, first, grouped in items:
        if not grouped:
            problems.append(Problem(path, first, "a list item in a topic file sits under a ## heading"))
        if text.startswith(WORKING_ANSWER_ITEM):
            check_working_answer_item(path, text, first, answers, problems, restated)
        else:
            check_rule_item(path, text, first, by_identifier, problems, counts, found, topic)


def check_skill(root: Path, files: Optional[List[str]], rows: List[Row], topics: List[str],
                problems: List[Problem], counts: Counts,
                answers: Optional[Dict[str, Tuple[str, int]]] = None) -> None:
    """The skill. `answers` are the open questions' working answers, as check_open_questions returns them, each of
    which a topic file's item restates; when the skill is absent, neither they nor the rows' items are looked for."""
    answers = answers if answers is not None else {}
    data = read_listed(root, SKILL, files)
    if data is None:
        print("{}: the skill is absent, so it was not checked".format(SKILL))
        return
    lines = decoded_lines(data)
    check_length(SKILL, lines, SKILL_MAX_LINES, problems)
    skill_frontmatter(lines, problems)
    by_identifier = {row.identifier: row for row in rows}
    check_bracketed(SKILL, lines, by_identifier, problems)
    # A missing, mistyped or repeated heading would switch checks off without a sound, so each fails. A line in a
    # fenced code block is no heading, so a fence cannot stand in for one.
    fenced = fenced_lines(lines)
    stripped = ["" if inside else line.rstrip() for line, inside in zip(lines, fenced)]
    for heading in SKILL_HEADINGS:
        found = [number for number, line in enumerate(stripped, start=1) if line == heading]
        if not found:
            problems.append(Problem(SKILL, 0, "the skill has no {} heading".format(heading)))
        elif len(found) > 1:
            problems.append(Problem(SKILL, found[1], "the skill has {} more than once".format(heading)))
    check_watch_list(root, files, stripped, by_identifier, problems)
    links = topic_links(lines, fenced, problems)
    if TOPICS_HEADING in stripped and not links:
        problems.append(Problem(SKILL, stripped.index(TOPICS_HEADING) + 1, "{} links no topic file".format(
            TOPICS_HEADING)))
    # Every linked file that exists is checked, and so is every .md file directly in references/, linked or not, so
    # an unlinked topic file is reported and still has its rule items checked and counted.
    topic_files: List[Tuple[str, bytes]] = []
    linked = set()
    last: Optional[Tuple[int, str]] = None  # the place in the extract and the title of the last linked topic file
    for target, number in links:
        path = SKILL_FOLDER + target
        if path in linked:
            problems.append(Problem(SKILL, number, "{} is linked from {} more than once".format(
                target, TOPICS_HEADING)))
            continue
        linked.add(path)
        if not TOPIC_NAME.match(target):
            problems.append(Problem(SKILL, number, "the topic link {} is not references/<name>.md, its name "
                                    "lowercase words joined by hyphens".format(target)))
        topic = read_listed(root, path, files)
        if topic is None:
            problems.append(Problem(SKILL, number, "the topic link {} names no file".format(target)))
        else:
            topic_files.append((path, topic))
            last = check_topic_order(target, number, topic, topics, last, problems)
    for path in reference_files(root, files):
        if path in linked:
            continue
        problems.append(Problem(path, 0, "the topic file is not linked from {} in {}".format(TOPICS_HEADING, SKILL)))
        topic = read_listed(root, path, files)
        if topic is not None:
            topic_files.append((path, topic))
    # Each row has exactly one rule item across the topic files: a second is reported where it stands, a missing
    # one at the row's heading.
    found: Dict[str, Tuple[str, int]] = {}
    titles: Dict[str, str] = {}
    restated: Dict[str, Tuple[str, int]] = {}
    for path, topic in topic_files:
        check_topic_file(path, topic, by_identifier, topics, problems, counts, found, titles, answers, restated)
    for row in rows:
        if row.identifier not in found:
            problems.append(Problem(EXTRACT, row.line, "{} has no rule item in the skill's topic files".format(
                row.identifier)))
    # Each working answer has exactly one item, reported missing at its Working answer line.
    for title, (_, line) in answers.items():
        if title not in restated:
            problems.append(Problem(OPEN_QUESTIONS, line, "the working answer of {!r} has no rule item in the "
                                    "skill's topic files".format(title)))
