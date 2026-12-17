"""The open questions, docs/domain/open-questions.md: each question is a ### heading followed by a list holding, in
order, Why it is open, Who can answer, Raised, one or more Sources, and optionally a Note last. A question in the open
form holds, straight after its heading and before Why it is open, a Plain question and a Summary, and a Plain working
answer where and only where it holds a Working answer, each once and in that order; they restate the title and the
fields, rank below them, and are held to the limits decision record 0028 sets, which plain_fields.py checks. Why it is
open starts with one or more of the four reasons, separated by semicolons, and a narrowed sentence in it has a day that
exists and a path in the manifest. A question whose part moved to the state facts holds one field, Moved, and none of
the others, its date a day that exists. A question a stored source answers holds Answered, Rows, one or more Sources and
a Note, in that order, and none of the others, its date a day that exists and each Source checked as a row's is
(decision record 0022). A question in the open form may hold, after its last Source and before its Note, one or more
Understood lines and a Working answer with its Error direction and Next step, each in its form (decision record 0023). A
state fact named in a Moved line or in Why it is open exists. Each word in Raised or Rows shaped like an identifier
names a row, and each row whose Rule or Note says open question is named in some question's Raised. Whether an open
question's Source quotes words on its line is not checked here."""

from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

from .constants import (
    ANSWERED_FIELD, ANSWERED_FIELDS, ANSWERED_FORM, DATE, ERROR_DIRECTIONS, EXTRACT, FIELD, HEADING, IDENTIFIER_SHAPED,
    MOVED, MOVED_FIELD, MOVED_FORM, NARROWED, NARROWED_FORM, NARROWED_START, NEXT_STEP_FIELD, NOT_STORED,
    OPEN_FORM_FIELDS, OPEN_QUESTION_WORDS, OPEN_QUESTIONS, OPEN_REASONS, PLAIN_FIELDS, PLAIN_FIELDS_REQUIRED,
    PLAIN_QUESTION_FIELD, PLAIN_WORKING_ANSWER_FIELD, QUESTION_FIELDS, QUESTION_REQUIRED_FIELDS, QUOTATION_MARKS,
    REPEATING_QUESTION_FIELDS, ROWS_FIELD, STATE_FACT_NAME, SUMMARY_FIELD, UNDERSTOOD, UNDERSTOOD_FIELD,
    UNDERSTOOD_FORM, WORKING_ANSWER, WORKING_ANSWER_FIELD, WORKING_ANSWER_FIELDS, WORKING_ANSWER_FORM,
)
from .dates import is_date
from .files import read_listed, split_lines
from .plain_fields import check_plain_fields
from .report import Problem
from .rows import Field, Row
from .sources import source_problem


class Question:
    """A ### section of the open questions. Its heading is its title."""

    def __init__(self, title: str, line: int) -> None:
        self.title = title
        self.line = line
        self.fields: List[Field] = []


def problem(problems: List[Problem], line: int, message: str) -> None:
    problems.append(Problem(OPEN_QUESTIONS, line, message))


def parse_questions(lines: List[bytes], problems: List[Problem], facts: Optional[Set[str]] = None,
                    root: Optional[Path] = None, listed: Optional[Set[str]] = None) -> List[Question]:
    """The questions, reporting every problem with where their fields may go. Prose may stand before the first.
    `facts` are the state facts' names, `<state>: <row>`; where it is None, a named fact is not looked for. `listed`
    are the manifest's paths, against which an answered question's Sources, read from `root`, and a narrowed
    sentence's path are checked; where either is None, they are not."""
    questions: List[Question] = []
    # Where the reader is: "prose" outside any question, "heading" after a ### heading and before its first field,
    # "fields" inside its list, "after" past a blank line that follows the list.
    place = "prose"
    for number, raw in enumerate(lines, start=1):
        try:
            line = raw.decode("utf-8")
        except UnicodeDecodeError:
            problem(problems, number, "the line is not UTF-8")
            continue
        heading = HEADING.match(line)
        if line.strip() == "":
            if place == "fields":
                place = "after"
        elif heading:
            if heading.group(1) == "###":
                questions.append(Question(heading.group(2).strip(), number))
                place = "heading"
            else:
                place = "prose"
        elif place == "prose":
            continue
        elif line.startswith("- "):
            if place == "after":
                problem(problems, number, "a blank line inside a question; its list has no blank lines")
            read_field(questions[-1], line, number, problems)
            place = "fields"
        elif place == "fields" and line.startswith("  ") and not line.startswith("   "):
            if line[2:].startswith("- "):
                problem(problems, number, "a continuation line never begins with '- '")
            elif questions[-1].fields:
                field = questions[-1].fields[-1]
                field.value = (field.value + " " + line[2:].strip()).strip()
        elif place == "fields":
            problem(problems, number, "a continuation line is indented two spaces")
        elif place == "after":
            problem(problems, number, "only blank lines and headings come between questions")
        else:
            problem(problems, number, "{!r} is not a field: a field is '- Name: value'".format(line))
    for question in questions:
        if any(field.name == MOVED_FIELD for field in question.fields):
            check_moved_question(question, problems)
        elif any(field.name == ANSWERED_FIELD for field in question.fields):
            check_answered_question(question, problems, root, listed)
        else:
            check_question_fields(question, problems, listed)
        if facts is not None:
            check_named_facts(question, facts, problems)
    return questions


def check_moved_question(question: Question, problems: List[Problem]) -> None:
    """A question whose part moved to the state facts: Moved, once, in MOVED's form, and no other field."""
    moved = 0
    for field in question.fields:
        if field.name != MOVED_FIELD:
            problem(problems, field.line, "a moved question holds no field but Moved; {} is in {!r}".format(
                field.name, question.title))
            continue
        moved += 1
        if moved > 1:
            problem(problems, field.line, "Moved appears more than once in {!r}".format(question.title))
        match = MOVED.match(field.value)
        if match is None:
            problem(problems, field.line, "Moved is {!r}; {!r} is not".format(MOVED_FORM, field.value))
        elif not is_date(match.group(1)):
            problem(problems, field.line, "Moved's date {!r} is not a day that exists".format(match.group(1)))


def check_answered_question(question: Question, problems: List[Problem], root: Optional[Path],
                            listed: Optional[Set[str]]) -> None:
    """A question a stored source answers: Answered, Rows, Source and Note in that order, Answered, Rows and Note once
    at most and Source at least once, and no other field; Answered a day that exists; and each Source a stored source
    checked as a row's is, its continuation lines already joined to it, where `root` and `listed` are given."""
    order = "an answered question's fields go {}, then an optional Note".format(", ".join(ANSWERED_FIELDS[:3]))
    position = -1
    previous = ""
    present = set()
    for field in question.fields:
        if field.name not in ANSWERED_FIELDS:
            problem(problems, field.line, "an answered question holds no field but {} and Note; {} is in {!r}".format(
                ", ".join(ANSWERED_FIELDS[:3]), field.name, question.title))
            continue
        index = ANSWERED_FIELDS.index(field.name)
        if field.value == "":
            problem(problems, field.line, "{} is empty, which counts as missing".format(field.name))
        if index < position:
            problem(problems, field.line, "{} is out of order; {}".format(field.name, order))
        elif field.name in present and not (field.name == "Source" and previous == "Source"):
            problem(problems, field.line, "{} appears more than once in {!r}".format(field.name, question.title))
        else:
            position = index
        if field.value != "":
            present.add(field.name)
            check_answered_value(field, problems, root, listed)
        previous = field.name
    if "Source" not in present:
        problem(problems, question.line, "{!r} lacks the Source field".format(question.title))


def check_answered_value(field: Field, problems: List[Problem], root: Optional[Path],
                         listed: Optional[Set[str]]) -> None:
    """An answered question's Answered, a day that exists, or its Source, a stored source checked as a row's is."""
    if field.name == ANSWERED_FIELD:
        if not DATE.match(field.value):
            problem(problems, field.line, "Answered is {}; {!r} is not".format(ANSWERED_FORM, field.value))
        elif not is_date(field.value):
            problem(problems, field.line, "Answered's date {!r} is not a day that exists".format(field.value))
    elif field.name == "Source":
        if field.value.startswith(NOT_STORED):
            problem(problems, field.line, "Source: an answered question rests on a stored source; {!r} is not "
                    "stored".format(field.value))
        elif root is not None and listed is not None:
            reason = source_problem(root, field.value, listed)
            if reason is not None:
                problem(problems, field.line, "Source: {}".format(reason))


def check_named_facts(question: Question, facts: Set[str], problems: List[Problem]) -> None:
    """Each state fact a Moved line or Why it is open names, as `the state fact <state>: <row>`, exists."""
    for field in question.fields:
        if field.name in (MOVED_FIELD, "Why it is open"):
            for name in STATE_FACT_NAME.findall(field.value):
                if name not in facts:
                    problem(problems, field.line, "the state fact {!r} does not exist; no fact in the file whose "
                            "state is {!r} names that row".format(name, name.split(": ")[0]))


def read_field(question: Question, line: str, number: int, problems: List[Problem]) -> None:
    match = FIELD.match(line)
    if match is None:
        problem(problems, number, "{!r} is not a field: a field is '- Name: value'".format(line))
        return
    name, value = match.group(1), (match.group(2) or "").strip()
    if name not in QUESTION_FIELDS:
        problem(problems, number, "{} is not a field of an open question; they are {}".format(
            name, ", ".join(QUESTION_FIELDS)))
        return
    question.fields.append(Field(name, value, number))


def check_question_fields(question: Question, problems: List[Problem], listed: Optional[Set[str]] = None) -> None:
    """The fields in the listed order, each once except Source and Understood, which repeat in a run; Note, if any,
    last; and no field of another form. A Working answer has an Error direction and a Next step after it, and neither
    stands without one before it. A Plain question and a Summary are needed where PLAIN_FIELDS_REQUIRED is True or
    the question holds any of PLAIN_FIELDS, a Plain working answer then where it holds a Working answer, and a Plain
    working answer is never held without a Working answer (decision record 0028). Each narrowed sentence in Why it is
    open is checked against `listed`, the manifest's paths, where it is given."""
    order = "the fields go {}, then {}, then any of {}, then an optional Note".format(
        ", ".join(PLAIN_FIELDS), ", ".join(QUESTION_REQUIRED_FIELDS), ", ".join(WORKING_ANSWER_FIELDS))
    position = -1
    previous = ""
    present = set()
    seen = set()  # every field name met so far, empty or not
    working: Optional[Field] = None
    plain_working: Optional[Field] = None
    for field in question.fields:
        if field.name not in OPEN_FORM_FIELDS:
            problem(problems, field.line, "{} is a field of an answered question only; {!r} holds no {}".format(
                field.name, question.title, ANSWERED_FIELD))
            continue
        index = QUESTION_FIELDS.index(field.name)
        if field.value == "":
            problem(problems, field.line, "{} is empty, which counts as missing".format(field.name))
        if index < position:
            problem(problems, field.line, "{} is out of order; {}".format(field.name, order))
        elif field.name in present and not (field.name in REPEATING_QUESTION_FIELDS and previous == field.name):
            problem(problems, field.line, "{} appears more than once in {!r}".format(field.name, question.title))
        else:
            position = index
        if field.name in ("Error direction", NEXT_STEP_FIELD) and WORKING_ANSWER_FIELD not in seen:
            problem(problems, field.line, "{} needs a Working answer before it; {!r} has none".format(
                field.name, question.title))
        if field.name == WORKING_ANSWER_FIELD and working is None:
            working = field
        if field.name == PLAIN_WORKING_ANSWER_FIELD and plain_working is None:
            plain_working = field
        if field.value != "" and field.name in WORKING_ANSWER_FIELDS:
            check_working_answer_value(field, problems)
        if field.name == "Why it is open" and field.value != "":
            reason = reasons_problem(field.value)
            if reason is not None:
                problem(problems, field.line, reason)
            check_narrowed_sentences(field, problems, listed)
        if field.value != "":
            present.add(field.name)
        seen.add(field.name)
        previous = field.name
    if PLAIN_FIELDS_REQUIRED or any(name in seen for name in PLAIN_FIELDS):
        for name in (PLAIN_QUESTION_FIELD, SUMMARY_FIELD):
            if name not in present:
                problem(problems, question.line, "{!r} lacks the {} field".format(question.title, name))
        if working is not None and PLAIN_WORKING_ANSWER_FIELD not in present:
            problem(problems, working.line, "a Working answer needs a Plain working answer before Why it is open; "
                    "{!r} has none".format(question.title))
    if plain_working is not None and working is None:
        problem(problems, plain_working.line, "a Plain working answer needs a Working answer; {!r} has none".format(
            question.title))
    for name in QUESTION_REQUIRED_FIELDS:
        if name not in present:
            problem(problems, question.line, "{!r} lacks the {} field".format(question.title, name))
    if working is not None:
        for name, article in (("Error direction", "an"), (NEXT_STEP_FIELD, "a")):
            if name not in present:
                problem(problems, working.line, "a Working answer needs {} {} after it; {!r} has none".format(
                    article, name, question.title))


def check_working_answer_value(field: Field, problems: List[Problem]) -> None:
    """An Understood value in UNDERSTOOD's form, a day that exists and holding no double quotation mark; a Working
    answer in WORKING_ANSWER's form and a day that exists; an Error direction one of a row's three words. A Next step
    is only words."""
    if field.name == UNDERSTOOD_FIELD:
        match = UNDERSTOOD.match(field.value)
        if match is None:
            problem(problems, field.line, "Understood is {!r}; {!r} is not".format(UNDERSTOOD_FORM, field.value))
        elif not is_date(match.group(1)):
            problem(problems, field.line, "Understood's date {!r} is not a day that exists".format(match.group(1)))
        if any(mark in field.value for mark in QUOTATION_MARKS):
            problem(problems, field.line, "an Understood line holds no quotation mark, straight or curly, since it is "
                    "the owner's understanding and not CMS's words; {!r} holds one".format(field.value))
    elif field.name == WORKING_ANSWER_FIELD:
        match = WORKING_ANSWER.match(field.value)
        if match is None:
            problem(problems, field.line, "Working answer is {!r}; {!r} is not".format(WORKING_ANSWER_FORM,
                                                                                     field.value))
        elif not is_date(match.group(1)):
            problem(problems, field.line, "Working answer's date {!r} is not a day that exists".format(
                match.group(1)))
    elif field.name == "Error direction" and field.value not in ERROR_DIRECTIONS:
        problem(problems, field.line, "Error direction {!r} is not one of {}".format(
            field.value, ", ".join(ERROR_DIRECTIONS)))


def check_narrowed_sentences(field: Field, problems: List[Problem], listed: Optional[Set[str]]) -> None:
    """Each sentence of Why it is open that starts "Narrowed on" is in NARROWED's form, with a day that exists and,
    where `listed` is given, a path in the manifest. Its line and the words after it are not checked."""
    for start in NARROWED_START.finditer(field.value):
        match = NARROWED.match(field.value, start.start())
        if match is None:
            problem(problems, field.line, "a narrowed sentence is {!r}; {!r} is not".format(
                NARROWED_FORM, field.value[start.start():].split(". ", 1)[0]))
            continue
        date, path = match.group(1), match.group(2)
        if not is_date(date):
            problem(problems, field.line, "the narrowed sentence's date {!r} is not YYYY-MM-DD, a day that "
                    "exists".format(date))
        if listed is not None and path not in listed:
            problem(problems, field.line, "the narrowed sentence's path {} has no manifest entry".format(path))


def open_reasons(value: str) -> List[str]:
    """The reasons a Why it is open value starts with: the words before its first full stop, separated by
    semicolons, each stripped. Whether each is one of OPEN_REASONS is reasons_problem's to say."""
    return [reason.strip() for reason in value.split(".", 1)[0].split(";")]


def reasons_problem(value: str) -> Optional[str]:
    """Why a Why it is open value does not start with the reasons, or None."""
    for reason in open_reasons(value):
        if reason not in OPEN_REASONS:
            return "Why it is open starts with one or more of {}, separated by semicolons; {!r} is not one".format(
                "; ".join(OPEN_REASONS), reason)
    return None


def check_raised_rows(questions: List[Question], rows: List[Row], problems: List[Problem]) -> None:
    """Each word shaped like an identifier in a question's Raised, or in an answered question's Rows, names a row,
    and each row whose Rule or Note says open question is named in some question's Raised, so a question deleted
    while its rows wait on it fails. Rows does not stand in for Raised there, which decision record 0022 does not
    ask for."""
    identifiers = {row.identifier for row in rows}
    raised: Set[str] = set()
    for question in questions:
        for field in question.fields:
            if field.name not in ("Raised", ROWS_FIELD):
                continue
            for word in IDENTIFIER_SHAPED.findall(field.value):
                if word not in identifiers:
                    problem(problems, field.line, "{}: {} names no row".format(field.name, word))
                elif field.name == "Raised":
                    raised.add(word)
    for row in rows:
        if row.identifier not in raised and any(OPEN_QUESTION_WORDS.search(value)
                                                for value in row.values("Rule") + row.values("Note")):
            problems.append(Problem(EXTRACT, row.line, "{} says open question, and no open question's Raised "
                                    "names it".format(row.identifier)))


def working_answers(questions: List[Question]) -> Dict[str, Tuple[str, int]]:
    """Each question in the open form holding a Working answer that is not empty, by its title: the words of its
    Working answer after its date and its Next step, joined by a space, which a rule item's numbers are checked
    against, and the Working answer's line. A title given twice keeps its first question."""
    found: Dict[str, Tuple[str, int]] = {}
    for question in questions:
        names = [field.name for field in question.fields]
        if MOVED_FIELD in names or ANSWERED_FIELD in names or question.title in found:
            continue
        working = [field for field in question.fields if field.name == WORKING_ANSWER_FIELD and field.value != ""]
        if working:
            steps = [field.value for field in question.fields if field.name == NEXT_STEP_FIELD]
            match = WORKING_ANSWER.match(working[0].value)  # its words without its date, when in its form
            words = match.group(2) if match else working[0].value
            found[question.title] = (" ".join([words] + steps), working[0].line)
    return found


def check_open_questions(root: Path, files: Optional[List[str]], problems: List[Problem], facts: Set[str],
                         rows: List[Row], listed: Set[str], warnings: List[Problem]) -> Dict[str, Tuple[str, int]]:
    """The open questions, against `facts`, the state facts' names that check_state_facts returns, `rows`, the rows
    of the extract, which their Raised and Rows name and which name them and their plain fields, and `listed`, the
    manifest's paths; a plain field the owner accepted over grade 12.0 goes in `warnings`. Returns the working
    answers, as working_answers gives them, for the skill's cross-check (decision record 0023)."""
    data = read_listed(root, OPEN_QUESTIONS, files)
    if data is None:
        problem(problems, 0, "the open questions are missing")
        return {}
    questions = parse_questions(split_lines(data), problems, facts, root, listed)
    check_raised_rows(questions, rows, problems)
    check_plain_fields(questions, rows, problems, warnings)
    return working_answers(questions)
