"""The plain fields decision record 0028 gives a question in the open form of docs/domain/open-questions.md: its
Plain question, its Summary and any Plain working answer, each checked against the limits the record sets, every count
and grade by reading_level.py, and PLAIN_FIELDS_OVER_GRADE, the fields the owner accepted over the grade ceiling, each
entry checked against the questions. Where the fields stand and which of them a question needs, questions.py
checks."""

from __future__ import annotations

from typing import TYPE_CHECKING, Dict, List, Optional, Set, Tuple

from . import reading_level
from .constants import (
    ANSWERED_FIELD, CITATION_PARAGRAPH, CURLY_APOSTROPHES, FILE_EXTENSION, IDENTIFIER_SHAPED, LETTER_NUMBER,
    LINE_NUMBER, MOVED_FIELD, NOT_STORED, NUMBER, OPEN_QUESTIONS, PATH_LINE_SUFFIX, PLAIN_BARRED_WORDS,
    PLAIN_CALL_WORDS, PLAIN_CITATION, PLAIN_DASHES, PLAIN_FIELDS, PLAIN_FIELDS_OVER_GRADE, PLAIN_FIELDS_OVER_GRADE_FILE,
    PLAIN_GRADE_CEILING, PLAIN_NOT_NUMBERS, PLAIN_PATH_PREFIXES, PLAIN_QUESTION_FIELD, PLAIN_QUESTION_MAX_WORDS,
    PLAIN_RUN_WORDS, PLAIN_SENTENCE_MAX_WORDS, PLAIN_WORKING_ANSWER_FIELD, PLAIN_WORKING_ANSWER_LABEL,
    PLAIN_WORKING_ANSWER_SENTENCES, SECTION_SIGN, SUMMARY_FIELD, SUMMARY_SENTENCES, UNDERSTOOD_FIELD, WORD_EDGE,
    WORKING_ANSWER_FIELD, WORKING_ANSWER_FIELDS,
)
from .dates import is_date
from .report import Problem
from .rows import Field, Row

if TYPE_CHECKING:
    from .questions import Question


def problem(problems: List[Problem], line: int, message: str) -> None:
    problems.append(Problem(OPEN_QUESTIONS, line, message))


def plain_numbers(text: str) -> Set[str]:
    """The numbers in `text`, as NUMBER finds them once CITATION_PARAGRAPH is taken out, each with its commas
    dropped, so that they compare as whole strings: 300 is not 30."""
    return {number.replace(",", "") for number in NUMBER.findall(CITATION_PARAGRAPH.sub("", text))}


def letter_numbers(text: str) -> Set[str]:
    """The letter numbers in `text`, each as its letters, a space and its number, such as SMD 26-006."""
    return {"{} {}".format(match.group(1), match.group(2)) for match in LETTER_NUMBER.finditer(text)}


def word_runs(text: str) -> List[Tuple[str, ...]]:
    """Every run of PLAIN_RUN_WORDS words in `text`, in order: its words as reading_level.words gives them, once each
    curly apostrophe is made straight, each lowercased with the characters that are not letters or digits taken off
    both its ends."""
    tokens = [WORD_EDGE.sub("", token).lower() for token in reading_level.words(text.translate(CURLY_APOSTROPHES))]
    return [tuple(tokens[start:start + PLAIN_RUN_WORDS]) for start in range(len(tokens) - PLAIN_RUN_WORDS + 1)]


def plain_paths(text: str) -> List[str]:
    """Each token of `text` that is a path: holding "/", once the punctuation around it and any line number after it
    are taken off, and ending in a file extension or starting with one of PLAIN_PATH_PREFIXES."""
    found = []
    for token in text.split():
        bare = PATH_LINE_SUFFIX.sub("", token.lstrip("`'\"([{\u201c\u2018").rstrip("`'\")]},;:.!?\u201d\u2019"))
        if "/" in bare and (FILE_EXTENSION.search(bare) or bare.startswith(PLAIN_PATH_PREFIXES)):
            found.append(bare)
    return found


def held_problems(field: Field, identifiers: Set[str]) -> List[Tuple[str, str]]:
    """What `field` holds that a plain field may not, each as (what it is, the words): for any of them a path, a line
    number or a row's identifier, and for a plain question a section sign, a citation or a letter number too."""
    held: List[Tuple[str, str]] = []
    if field.name == PLAIN_QUESTION_FIELD:
        if SECTION_SIGN in field.value:
            held.append(("section sign", SECTION_SIGN))
        held += [("CFR, U.S.C. or Federal Register citation", match.group(0))
                 for match in PLAIN_CITATION.finditer(field.value)]
        held += [("letter number", match.group(0)) for match in LETTER_NUMBER.finditer(field.value)]
    held += [("path", path) for path in plain_paths(field.value)]
    held += [("line number", match.group(0)) for match in LINE_NUMBER.finditer(field.value)]
    held += [("row identifier", word) for word in IDENTIFIER_SHAPED.findall(field.value) if word in identifiers]
    return held


def numbered_value(field: Field) -> str:
    """The words of `field` whose numbers a plain field may use: a stored Source's without its path and line
    number, and any field's with each match of PLAIN_NOT_NUMBERS, a line number or a YYYY-MM-DD date, taken out."""
    value = field.value
    if field.name == "Source" and not value.startswith(NOT_STORED):
        parts = value.split(None, 1)
        value = parts[1] if len(parts) > 1 else ""
    return PLAIN_NOT_NUMBERS.sub(" ", value)


class PlainContext:
    """What one question's plain fields are checked against: the numbers and section numbers of its title and its
    other fields, each as numbered_value gives it, the letter numbers of its other fields, the numbers of the Rules
    of the rows its Raised names, the runs of words of its Working answer, and the runs of words of its record: of
    its title, and of each of its fields but WORKING_ANSWER_FIELDS, which decision record 0023 added, and
    PLAIN_FIELDS, each field's runs its own."""

    def __init__(self, question: Question, rows: Dict[str, Row]) -> None:
        others = " ".join(field.value for field in question.fields if field.name not in PLAIN_FIELDS)
        self.title = question.title
        self.field_numbers = plain_numbers(" ".join(numbered_value(field) for field in question.fields
                                                    if field.name not in PLAIN_FIELDS))
        self.title_numbers = plain_numbers(question.title)
        self.letters = letter_numbers(others)
        self.rule_numbers: Set[str] = set()
        for field in question.fields:
            if field.name == "Raised":
                for word in IDENTIFIER_SHAPED.findall(field.value):
                    if word in rows:
                        for rule in rows[word].values("Rule"):
                            self.rule_numbers |= plain_numbers(rule)
        self.working_runs = {run for field in question.fields if field.name == WORKING_ANSWER_FIELD
                             for run in word_runs(field.value)}
        self.record_runs = set(word_runs(question.title)) | {
            run for field in question.fields if field.name not in WORKING_ANSWER_FIELDS + PLAIN_FIELDS
            for run in word_runs(field.value)}


def check_plain_fields(questions: List[Question], rows: List[Row], problems: List[Problem],
                       warnings: List[Problem]) -> None:
    """Each Plain question, Summary and Plain working answer of a question in the open form, against the limits
    decision record 0028 sets, every count and grade by reading_level. `rows` give the identifiers no plain field may
    hold and the Rules whose numbers a summary or a plain working answer may use; a field over PLAIN_GRADE_CEILING
    that PLAIN_FIELDS_OVER_GRADE names goes in `warnings` rather than `problems`. A run of PLAIN_RUN_WORDS words a
    plain question or a summary shares with an Understood line does not count where its question's record, as
    PlainContext gives it, holds the same run; for a plain working answer it always counts. A field in a moved or an
    answered question is reported where its fields are read, and is not checked here."""
    by_identifier = {row.identifier: row for row in rows}
    understood_runs = {run for question in questions for field in question.fields
                       if field.name == UNDERSTOOD_FIELD for run in word_runs(field.value)}
    accepted = {(title, name): date for title, name, date in PLAIN_FIELDS_OVER_GRADE}
    for question in questions:
        names = {field.name for field in question.fields}
        if MOVED_FIELD in names or ANSWERED_FIELD in names:
            continue
        context: Optional[PlainContext] = None
        for field in question.fields:
            if field.name not in PLAIN_FIELDS or field.value == "":
                continue
            context = context or PlainContext(question, by_identifier)
            check_plain_field(field, context, set(by_identifier), understood_runs, accepted, problems, warnings)
    check_over_grade_list(questions, problems)


def check_over_grade_list(questions: List[Question], problems: List[Problem]) -> None:
    """Each entry of PLAIN_FIELDS_OVER_GRADE names one of PLAIN_FIELDS and a day that exists, in any corpus; an entry
    naming the title of an open question `questions` holds names a field of that question over PLAIN_GRADE_CEILING,
    and one naming no such title is passed over, since it changes no field's result. A problem with one is reported
    at PLAIN_FIELDS_OVER_GRADE_FILE, on the file as a whole. A field the question does not hold is not over it."""
    by_title: Dict[str, Question] = {}
    for question in questions:
        by_title.setdefault(question.title, question)
    names = "{} and {}".format(", ".join(PLAIN_FIELDS[:-1]), PLAIN_FIELDS[-1])
    for title, name, date in PLAIN_FIELDS_OVER_GRADE:
        found: List[str] = []
        if name not in PLAIN_FIELDS:
            found.append("the field {!r} of {!r}, which is not one of {}".format(name, title, names))
        else:
            if not is_date(date):
                found.append("the {} of {!r} with the date {!r}, which is not a day that exists".format(
                    name, title, date))
            if title in by_title:
                values = [field.value for field in by_title[title].fields
                          if field.name == name and reading_level.words(field.value)]
                if not values or reading_level.grade(values[0]) <= PLAIN_GRADE_CEILING:
                    found.append("the {} of {!r}, which is not over grade {}".format(
                        name, title, PLAIN_GRADE_CEILING))
        for words in found:
            problems.append(Problem(PLAIN_FIELDS_OVER_GRADE_FILE, 0, "PLAIN_FIELDS_OVER_GRADE names {}".format(words)))


def check_plain_field(field: Field, context: PlainContext, identifiers: Set[str],
                      understood_runs: Set[Tuple[str, ...]], accepted: Dict[Tuple[str, str], str],
                      problems: List[Problem], warnings: List[Problem]) -> None:
    """One plain field against its limits, as check_plain_fields describes. A field holding no word, by
    reading_level.words, is reported and checked no further, since it has no count or grade."""
    title, value = context.title, field.value
    of = "the {} of {!r}".format(field.name, title)
    if not reading_level.words(value):
        problem(problems, field.line, "a {} holds no word; the one in {!r} is {!r}".format(field.name, title, value))
        return
    for kind, words in held_problems(field, identifiers):
        problem(problems, field.line, "a {} holds no {}; the one in {!r} holds {!r}".format(
            field.name, kind, title, words))
    if field.name != PLAIN_WORKING_ANSWER_FIELD:
        for match in PLAIN_CALL_WORDS.finditer(value):
            problem(problems, field.line, "a {} holds neither understood nor heard, nor call or calls after a, the, "
                    "its, their or on; the one in {!r} holds {!r}".format(field.name, title, match.group(0)))
    allowed = context.title_numbers | context.field_numbers
    where = "its title or fields"
    if field.name != PLAIN_QUESTION_FIELD:
        allowed = allowed | context.rule_numbers
        where = "its title, its fields or the Rule of a row its Raised names"
        for section in sorted(number for number in plain_numbers(value) if "." in number):
            if section not in context.field_numbers:
                problem(problems, field.line, "{} names section {}, which its fields do not name".format(of, section))
        for letter in sorted(letter_numbers(value) - context.letters):
            problem(problems, field.line, "{} names {}, which its fields do not name".format(of, letter))
    for number in sorted(plain_numbers(value) - allowed):
        problem(problems, field.line, "the number {} in {} is not in {}".format(number, of, where))
    check_plain_sentences(field, title, problems)
    for run in word_runs(value):
        if field.name != PLAIN_WORKING_ANSWER_FIELD and run in context.record_runs:
            continue  # the words come from the question's own record, not from an understanding
        if run in understood_runs:
            problem(problems, field.line, "{} shares the {} words {!r} with an Understood line".format(
                of, PLAIN_RUN_WORDS, " ".join(run)))
            break
    if field.name == SUMMARY_FIELD:
        for run in word_runs(value):
            if run in context.working_runs:
                problem(problems, field.line, "{} shares the {} words {!r} with its Working answer".format(
                    of, PLAIN_RUN_WORDS, " ".join(run)))
                break
    for dash, name in PLAIN_DASHES:
        if dash in value:
            problem(problems, field.line, "{} holds {}".format(of, name))
    level = reading_level.grade(value)
    if level > PLAIN_GRADE_CEILING:
        date = accepted.get((title, field.name))
        if date is None:
            problem(problems, field.line, "{} is at grade {}, over {}; only a field PLAIN_FIELDS_OVER_GRADE names, "
                    "which the owner accepted, may be (decision record 0028)".format(of, level, PLAIN_GRADE_CEILING))
        else:
            warnings.append(Problem(OPEN_QUESTIONS, field.line, "warning: {} is at grade {}, over {}, which the owner "
                                    "accepted on {} (decision record 0028)".format(
                                        of, level, PLAIN_GRADE_CEILING, date)))


def check_plain_sentences(field: Field, title: str, problems: List[Problem]) -> None:
    """A plain field's sentences, by reading_level's count: a plain question one sentence, ending in a question mark
    and holding no other, of at most PLAIN_QUESTION_MAX_WORDS words; a summary and a plain working answer as many
    sentences as their limits allow, none of more than PLAIN_SENTENCE_MAX_WORDS words; and a plain working answer
    ending with PLAIN_WORKING_ANSWER_LABEL and holding none of PLAIN_BARRED_WORDS."""
    value = field.value
    count = reading_level.sentences(value)
    if field.name == PLAIN_QUESTION_FIELD:
        if count != 1:
            problem(problems, field.line, "a Plain question is one sentence by the measure's count; the one in {!r} "
                    "has {}".format(title, count))
        if not value.endswith("?"):
            problem(problems, field.line, "a Plain question ends in a question mark; the one in {!r} does not".format(
                title))
        if value.count("?") > 1:
            problem(problems, field.line, "a Plain question holds no question mark but its last; the one in {!r} "
                    "holds {}".format(title, value.count("?")))
        length = len(reading_level.words(value))
        if length > PLAIN_QUESTION_MAX_WORDS:
            problem(problems, field.line, "a Plain question has at most {} words; the one in {!r} has {}".format(
                PLAIN_QUESTION_MAX_WORDS, title, length))
        return
    fewest, most = SUMMARY_SENTENCES if field.name == SUMMARY_FIELD else PLAIN_WORKING_ANSWER_SENTENCES
    if not fewest <= count <= most:
        problem(problems, field.line, "a {} has {} to {} sentences; the one in {!r} has {}".format(
            field.name, fewest, most, title, count))
    for sentence in reading_level.split_sentences(value):
        length = len(reading_level.words(sentence))
        if length > PLAIN_SENTENCE_MAX_WORDS:
            problem(problems, field.line, "a sentence of a {} has at most {} words; one in {!r} has {}".format(
                field.name, PLAIN_SENTENCE_MAX_WORDS, title, length))
    if field.name == PLAIN_WORKING_ANSWER_FIELD:
        found = reading_level.split_sentences(value)
        if not found or found[-1] != PLAIN_WORKING_ANSWER_LABEL:
            problem(problems, field.line, "a Plain working answer ends with the sentence {!r}; the one in {!r} does "
                    "not".format(PLAIN_WORKING_ANSWER_LABEL, title))
        for match in PLAIN_BARRED_WORDS.finditer(value):
            problem(problems, field.line, "a Plain working answer holds none of the words call, calls, understood and "
                    "heard; the one in {!r} holds {!r}".format(title, match.group(0)))
