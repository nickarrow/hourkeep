"""Tests of the three plain fields decision record 0028 gives an open question in docs/domain/open-questions.md:
`Plain question`, `Summary` and, where and only where the question holds a `Working answer`, `Plain working answer`,
straight after its ### heading and before Why it is open, in that order, each once, and none in a moved or an answered
question. Each is held to the limits the Formats section of docs/epics/0001-policy-corpus/design.md sets in its
paragraph on the three fields and lists under "The checker fails", measured by scripts/corpus_check/reading_level.py.

Whether the fields are required turns on PLAIN_FIELDS_REQUIRED, which questions.py reads from constants.py: True, as
decision record 0028 sets out. A test may set it False, and then a question holding none of the three passes, and one
holding any of them must hold all its form needs. Tests that turn on the switch, and those that name a field
in PLAIN_FIELDS_OVER_GRADE, run the checker in this process with the name patched; the rest run it as a command, as
the other tests do, and pass whichever way the switch stands. Every case starts from corpus_fixture.py's valid
question, whose Plain question is line 7 and whose Summary is lines 8 and 9; with_working_answer gives it a Plain
working answer at lines 10 and 11 and a Working answer at line 20. The words are synthetic.
"""

from __future__ import annotations

import contextlib
import importlib
import io
import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path
from typing import Optional
from unittest import mock

from corpus_fixture import (
    COUNTS_LINE, EXTRACT, OPEN_QUESTIONS, OPEN_QUESTIONS_TEXT, OPEN_TITLE, PLAIN_WORKING_ANSWER_LINES,
    SUMMARY_LINES, Corpus, CorpusTestCase, extract_with, git_environment, load_checker, run_checker,
    with_working_answer,
)

HEADING, PLAIN_AT, SUMMARY_AT, PLAIN_WORKING_AT = 5, 7, 8, 10
# The Working answer's line with the Plain working answer taken out, and with it in.
WORKING_WITHOUT_PLAIN_AT, WORKING_AT = 18, 20
PLAIN_QUESTION_LINE = "- Plain question: Are the 30 days calendar days?\n"
WHY = ("- Why it is open: the sources are silent; it turns on a choice the state has not published. The rule says\n"
       "  calendar days for one period and not for the other.\n")
NOTE = "- Note: Synthetic question.\n"
LABEL = ("This answer is HourKeep's own, not published by CMS, and gives way when CMS or another source publishes an "
         "answer.")
MOVED = "- Moved: 2026-10-23, to the state fact co: notice-response-period.\n"
ANSWERED = ("- Answered: 2026-12-09\n- Rows: hearing-request-period\n"
            '- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"\n')
# A second question in the open form, after the valid one, holding an Understood line of its own.
SECOND_QUESTION = (
    "\n### Are the 90 days calendar days?\n\n"
    "- Plain question: Are the 90 days calendar days?\n"
    "- Summary: The rule says days and not which kind. CMS could settle which kind they are.\n"
    "- Why it is open: the sources are silent. The rule says days.\n"
    "- Who can answer: CMS\n"
    "- Raised: 2026-10-17, by row hearing-request-period\n"
    '- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"\n'
    "- Understood: 2026-12-10, from a synthetic call with vendors, November 2026: CMS said the 90 days are\n"
    "  calendar days too.\n"
)
# A text over grade 12.0 by the measure, of one sentence of 12 words: grade 28.4.
HARD_QUESTION = ("Would administrative determinations regarding eligibility necessitate considerable interpretation of "
                 "the 30 days?")
# Two sentences of 7 and 6 words: grade 45.0.
HARD_SUMMARY = ("Administrative determinations regarding eligibility necessitate considerable interpretation. "
                "Individualized documentation requirements complicate operational implementation.")
# Two sentences of 7 and 20 words, the second the label: grade 18.5.
HARD_PLAIN_WORKING_ANSWER = ("Administrative determinations regarding eligibility necessitate considerable "
                             "interpretation. " + LABEL)
# Where a problem with an entry of PLAIN_FIELDS_OVER_GRADE is reported, on the file as a whole.
CONSTANTS = "scripts/corpus_check/constants.py"


def replaced(text: str, old: str, new: str) -> str:
    """`text` with its first `old` replaced by `new`. Fails loudly if `old` is not there."""
    if old not in text:
        raise AssertionError("fixture text not found: " + repr(old))
    return text.replace(old, new, 1)


def line_of(text: str, start: str, last: bool = False) -> int:
    """The number of the first line of `text` that starts with `start`, or of the last where `last` is true."""
    numbers = [number for number, line in enumerate(text.split("\n"), start=1) if line.startswith(start)]
    if not numbers:
        raise AssertionError("no line starts with " + repr(start))
    return numbers[-1] if last else numbers[0]


def questions(corpus: Corpus, old: str, new: str) -> Corpus:
    """`corpus` with its open questions' first `old` replaced by `new`."""
    corpus.files[OPEN_QUESTIONS] = replaced(corpus.files[OPEN_QUESTIONS], old, new)
    return corpus


def with_plain_question(value: str, corpus: Optional[Corpus] = None) -> Corpus:
    """The corpus, by default the valid one, with its question's Plain question being `value`."""
    return questions(corpus or Corpus(), PLAIN_QUESTION_LINE, "- Plain question: {}\n".format(value))


def with_summary(value: str, corpus: Optional[Corpus] = None) -> Corpus:
    """The corpus, by default the valid one, with its question's Summary being `value`, on one line."""
    return questions(corpus or Corpus(), SUMMARY_LINES, "- Summary: {}\n".format(value))


def with_plain_working_answer(value: str) -> Corpus:
    """The valid corpus with a working answer, its Plain working answer being `value`, on one line."""
    return questions(with_working_answer(), PLAIN_WORKING_ANSWER_LINES, "- Plain working answer: {}\n".format(value))


def answering(sentence: str) -> str:
    """A plain working answer of `sentence` and the label sentence."""
    return sentence + " " + LABEL


def check(corpus: Corpus, required: Optional[bool] = None, over_grade: Optional[tuple] = None):
    """The checker's result on `corpus`. Where `required` or `over_grade` is given, the checker runs in this process
    with PLAIN_FIELDS_REQUIRED, as questions.py reads it, or PLAIN_FIELDS_OVER_GRADE, as plain_fields.py reads it,
    patched to it, and its output is printed as scripts/check-corpus.py prints it; otherwise the checker runs as a
    command."""
    if required is None and over_grade is None:
        return run_checker(corpus)
    load_checker()  # puts scripts/ on the path
    run = importlib.import_module("corpus_check.run")
    patches = []
    if required is not None:
        patches.append(mock.patch("corpus_check.questions.PLAIN_FIELDS_REQUIRED", required))
    if over_grade is not None:
        patches.append(mock.patch("corpus_check.plain_fields.PLAIN_FIELDS_OVER_GRADE", over_grade))
    printed = io.StringIO()
    with tempfile.TemporaryDirectory() as repo, contextlib.ExitStack() as stack:
        for patch in patches:
            stack.enter_context(patch)
        stack.enter_context(mock.patch.dict(os.environ, git_environment()))
        root = Path(repo).resolve()
        corpus.write(root)
        with contextlib.redirect_stdout(printed):
            problems, warnings, counts = run.check(root)
    lines = [str(problem) for problem in problems + warnings] + [str(counts)]
    return subprocess.CompletedProcess([], 1 if problems else 0, printed.getvalue() + "\n".join(lines) + "\n", "")


def without_plain_fields(corpus: Corpus) -> Corpus:
    """`corpus` with its question's Plain question, Summary and any Plain working answer taken out."""
    text = corpus.files[OPEN_QUESTIONS]
    for lines in (PLAIN_QUESTION_LINE, SUMMARY_LINES, PLAIN_WORKING_ANSWER_LINES):
        text = text.replace(lines, "", 1)
    corpus.files[OPEN_QUESTIONS] = text
    return corpus


class PlainFieldsPlaceTest(CorpusTestCase):
    """Where the three fields stand, which a question needs, and the switch that makes them required."""

    def test_the_valid_question_with_its_plain_fields_passes_whether_they_are_required_or_not(self):
        for required in (True, False, None):
            for name, corpus in (("valid", Corpus), ("with a working answer", with_working_answer)):
                with self.subTest(required=required, corpus=name):
                    self.assertPasses(check(corpus(), required))

    def test_with_the_fields_optional_a_question_holding_none_of_them_passes(self):
        for name, corpus in (("valid", Corpus), ("with a working answer", with_working_answer)):
            with self.subTest(corpus=name):
                self.assertPasses(check(without_plain_fields(corpus()), required=False))

    def test_with_the_fields_optional_a_question_holding_one_of_them_needs_the_rest(self):
        corpus = questions(Corpus(), SUMMARY_LINES, "")
        self.assertFails(check(corpus, required=False), OPEN_QUESTIONS, HEADING,
                         "{!r} lacks the Summary field".format(OPEN_TITLE))
        corpus = questions(Corpus(), PLAIN_QUESTION_LINE, "")
        self.assertFails(check(corpus, required=False), OPEN_QUESTIONS, HEADING,
                         "{!r} lacks the Plain question field".format(OPEN_TITLE))
        corpus = questions(with_working_answer(), PLAIN_WORKING_ANSWER_LINES, "")
        self.assertFails(check(corpus, required=False), OPEN_QUESTIONS, WORKING_WITHOUT_PLAIN_AT,
                         "a Working answer needs a Plain working answer")

    def test_with_the_fields_required_a_question_without_a_plain_question_or_a_summary_fails_at_its_heading(self):
        for name, old in (("Plain question", PLAIN_QUESTION_LINE), ("Summary", SUMMARY_LINES)):
            with self.subTest(field=name):
                self.assertFails(check(questions(Corpus(), old, ""), required=True), OPEN_QUESTIONS, HEADING,
                                 "{!r} lacks the {} field".format(OPEN_TITLE, name))
        result = check(without_plain_fields(Corpus()), required=True)
        for name in ("Plain question", "Summary"):
            with self.subTest(field=name, holding="none"):
                self.assertFails(result, OPEN_QUESTIONS, HEADING, "{!r} lacks the {} field".format(OPEN_TITLE, name))

    def test_with_the_fields_required_a_working_answer_without_a_plain_working_answer_fails(self):
        corpus = questions(with_working_answer(), PLAIN_WORKING_ANSWER_LINES, "")
        self.assertFails(check(corpus, required=True), OPEN_QUESTIONS, WORKING_WITHOUT_PLAIN_AT,
                         "a Working answer needs a Plain working answer")
        corpus = without_plain_fields(with_working_answer())
        self.assertFails(check(corpus, required=True), OPEN_QUESTIONS, 15,
                         "a Working answer needs a Plain working answer")

    def test_a_plain_working_answer_without_a_working_answer_fails(self):
        corpus = questions(Corpus(), SUMMARY_LINES, SUMMARY_LINES + PLAIN_WORKING_ANSWER_LINES)
        for required in (True, False, None):
            with self.subTest(required=required):
                self.assertFails(check(corpus, required), OPEN_QUESTIONS, PLAIN_WORKING_AT,
                                 "a Plain working answer needs a Working answer; {!r} has none".format(OPEN_TITLE))

    def test_each_plain_field_in_a_moved_or_an_answered_question_fails(self):
        heading = "\n### Which path did the state take?\n\n"
        for field in (PLAIN_QUESTION_LINE, SUMMARY_LINES, PLAIN_WORKING_ANSWER_LINES):
            name = field[2:field.index(":")]
            with self.subTest(field=name, form="moved"):
                corpus = Corpus()
                corpus.files[OPEN_QUESTIONS] = OPEN_QUESTIONS_TEXT + heading + MOVED + field
                self.assertFails(check(corpus), OPEN_QUESTIONS, 21,
                                 "a moved question holds no field but Moved; {} is in".format(name))
            with self.subTest(field=name, form="answered"):
                corpus = Corpus()
                corpus.files[OPEN_QUESTIONS] = OPEN_QUESTIONS_TEXT + heading + ANSWERED + field
                self.assertFails(check(corpus), OPEN_QUESTIONS, 23,
                                 "an answered question holds no field but Answered, Rows, Source and Note; {} is "
                                 "in".format(name))

    def test_each_plain_field_after_why_it_is_open_is_out_of_order(self):
        for name, corpus, lines in (("Plain question", Corpus(), PLAIN_QUESTION_LINE),
                                    ("Summary", Corpus(), SUMMARY_LINES),
                                    ("Plain working answer", with_working_answer(), PLAIN_WORKING_ANSWER_LINES)):
            with self.subTest(field=name):
                corpus = questions(corpus, lines, "")
                corpus = questions(corpus, WHY, WHY + lines)
                line = line_of(corpus.files[OPEN_QUESTIONS], "- {}:".format(name))
                self.assertFails(check(corpus), OPEN_QUESTIONS, line, "{} is out of order".format(name))

    def test_plain_fields_out_of_their_order_fail(self):
        cases = (
            ("Plain question", Corpus(), PLAIN_QUESTION_LINE + SUMMARY_LINES, SUMMARY_LINES + PLAIN_QUESTION_LINE),
            ("Summary", with_working_answer(), SUMMARY_LINES + PLAIN_WORKING_ANSWER_LINES,
             PLAIN_WORKING_ANSWER_LINES + SUMMARY_LINES),
            ("Plain question", with_working_answer(), PLAIN_QUESTION_LINE + SUMMARY_LINES + PLAIN_WORKING_ANSWER_LINES,
             PLAIN_WORKING_ANSWER_LINES + PLAIN_QUESTION_LINE + SUMMARY_LINES),
        )
        for name, corpus, old, new in cases:
            with self.subTest(field=name, order=new):
                corpus = questions(corpus, old, new)
                line = line_of(corpus.files[OPEN_QUESTIONS], "- {}:".format(name))
                self.assertFails(check(corpus), OPEN_QUESTIONS, line, "{} is out of order".format(name))

    def test_a_plain_field_given_twice_fails(self):
        for name, corpus, lines in (("Plain question", Corpus(), PLAIN_QUESTION_LINE),
                                    ("Summary", Corpus(), SUMMARY_LINES),
                                    ("Plain working answer", with_working_answer(), PLAIN_WORKING_ANSWER_LINES)):
            with self.subTest(field=name):
                corpus = questions(corpus, lines, lines + lines)
                line = line_of(corpus.files[OPEN_QUESTIONS], "- {}:".format(name), last=True)
                self.assertFails(check(corpus), OPEN_QUESTIONS, line,
                                 "{} appears more than once in {!r}".format(name, OPEN_TITLE))


class PlainQuestionTest(CorpusTestCase):
    """The plain question: one sentence, ending in a question mark and holding no other, of at most 24 words; no
    section sign, CFR, U.S.C. or Federal Register citation, letter number, path, line number or row identifier; every
    number in the title or the fields; no run of 6 words from an Understood line; no dash; at most grade 12.0."""

    def assertPlainQuestionFails(self, value: str, words: str, corpus: Optional[Corpus] = None) -> None:
        self.assertFails(check(with_plain_question(value, corpus)), OPEN_QUESTIONS, PLAIN_AT, words)

    def test_a_plain_question_of_more_than_one_sentence_fails(self):
        self.assertPlainQuestionFails("The rule names 30 days. Are they calendar days?",
                                      "a Plain question is one sentence")

    def test_a_plain_question_not_ending_in_a_question_mark_fails(self):
        for value in ("The 30 days are calendar days.", "Are the 30 days calendar days"):
            with self.subTest(value=value):
                self.assertPlainQuestionFails(value, "a Plain question ends in a question mark")

    def test_a_plain_question_holding_a_second_question_mark_fails(self):
        self.assertPlainQuestionFails("Are the 30 days calendar days?, or business days?",
                                      "a Plain question holds no question mark but its last")

    def test_a_plain_question_of_25_words_fails_and_of_24_passes(self):
        words = ("Are the 30 days a person has to answer a notice from the state counted as calendar days or as some "
                 "other kind of days?")
        self.assertEqual(len(words.split()), 25)
        self.assertPlainQuestionFails(words, "a Plain question has at most 24 words")
        fewer = words.replace("a person has", "people have")
        self.assertEqual(len(fewer.split()), 24)
        self.assertPasses(check(with_plain_question(fewer)))

    def test_a_plain_question_holding_a_citation_or_a_letter_number_fails(self):
        for value, kind in (("Does \u00a7 431.221 count the 30 days as calendar days?", "section sign"),
                            ("Does 42 CFR 431.221 count the 30 days as calendar days?",
                             "CFR, U.S.C. or Federal Register citation"),
                            ("Does 42 U.S.C. 14 count the 30 days as calendar days?",
                             "CFR, U.S.C. or Federal Register citation"),
                            ("Does the Federal Register count the 30 days as calendar days?",
                             "CFR, U.S.C. or Federal Register citation"),
                            ("Does 90 FR 30 count the 30 days as calendar days?",
                             "CFR, U.S.C. or Federal Register citation"),
                            ("Does SMD 26-006 count the 30 days as calendar days?", "letter number"),
                            ("Does SMD #26-006 count the 30 days as calendar days?", "letter number")):
            with self.subTest(value=value):
                self.assertPlainQuestionFails(value, "a Plain question holds no {}".format(kind))

    def test_a_plain_question_holding_a_path_a_line_number_or_a_row_identifier_fails(self):
        for value, kind in (("Does docs/domain/open-questions.md count the 30 days as calendar days?", "path"),
                            ("Does sources/rule.xml count the 30 days as calendar days?", "path"),
                            ("Does the rule at rule.xml:3 count the 30 days as calendar days?", "line number"),
                            ("Does line 3 of the rule count the 30 days as calendar days?", "line number"),
                            ("Does notice-response-period count the 30 days as calendar days?", "row identifier")):
            with self.subTest(value=value):
                self.assertPlainQuestionFails(value, "a Plain question holds no {}".format(kind))

    def test_a_hyphenated_word_that_names_no_row_passes(self):
        self.assertPasses(check(with_plain_question("Are the 30 days of self-attestation calendar days?")))

    def test_a_number_in_a_plain_question_not_in_the_title_or_the_fields_fails(self):
        for number in ("45", "300", "3,000"):
            with self.subTest(number=number):
                self.assertPlainQuestionFails("Are the {} days calendar days?".format(number),
                                              "the number {} in the Plain question of {!r} is not in its title or "
                                              "fields".format(number.replace(",", ""), OPEN_TITLE))
        self.assertPasses(check(with_plain_question("Are the 90 days calendar days?")))

    def test_a_plain_question_over_grade_12_fails(self):
        self.assertPlainQuestionFails(HARD_QUESTION, "the Plain question of {!r} is at grade 28.4, over 12.0".format(
            OPEN_TITLE))

    def test_a_plain_question_sharing_a_run_of_6_words_with_an_understood_line_fails(self):
        self.assertPlainQuestionFails("Has CMS said the 30 days are calendar days?",
                                      "the Plain question of {!r} shares the 6 words 'cms said the 30 days are' with "
                                      "an Understood line".format(OPEN_TITLE), with_working_answer())
        corpus = Corpus()
        corpus.files[OPEN_QUESTIONS] = OPEN_QUESTIONS_TEXT + SECOND_QUESTION
        self.assertPasses(check(corpus))
        self.assertPlainQuestionFails("Has CMS said the 90 days are calendar days?",
                                      "the Plain question of {!r} shares the 6 words 'cms said the 90 days are' with "
                                      "an Understood line".format(OPEN_TITLE), corpus)

    def test_a_plain_question_holding_a_dash_fails(self):
        for value, dash in (("Are the 30 days\u2014the time to answer\u2014calendar days?", "an em dash"),
                            ("Are the 30 days calendar days \u2013 or not?", "an en dash")):
            with self.subTest(dash=dash):
                self.assertPlainQuestionFails(value, "the Plain question of {!r} holds {}".format(OPEN_TITLE, dash))


class SummaryAndPlainWorkingAnswerTest(CorpusTestCase):
    """The limits the summary and the plain working answer share: no path, line number or row identifier; every number
    in the title, the fields or the Rule of a row Raised names; a section or letter number only where the fields name
    it; no sentence of more than 22 words; no run of 6 words from an Understood line; no dash; at most grade 12.0."""

    def cases(self, summary: str, plain_working_answer: str):
        """The Summary and the Plain working answer, each with its corpus and its line."""
        return (("Summary", with_summary(summary), SUMMARY_AT),
                ("Plain working answer", with_plain_working_answer(plain_working_answer), PLAIN_WORKING_AT))

    def test_a_path_a_line_number_or_a_row_identifier_fails(self):
        for sentence, kind in (("The rule in docs/domain/open-questions.md says calendar days.", "path"),
                               ("The rule at rule.xml:3 says calendar days.", "line number"),
                               ("The rule on line 3 says calendar days.", "line number"),
                               ("The row hearing-request-period says calendar days.", "row identifier")):
            summary = sentence + " CMS could settle whether both periods are calendar days."
            for name, corpus, line in self.cases(summary, answering(sentence)):
                with self.subTest(field=name, kind=kind):
                    self.assertFails(check(corpus), OPEN_QUESTIONS, line, "a {} holds no {}".format(name, kind))

    def test_a_line_number_after_a_space_fails_and_a_docket_number_passes(self):
        for name, corpus, line, number in (
                ("Summary", with_summary("The rule is at :136 of the correction. CMS could settle whether both "
                                         "periods are calendar days."), SUMMARY_AT, ":136"),
                ("Plain question", with_plain_question("Is the rule at :136 of the correction counted in calendar "
                                                       "days?"), PLAIN_AT, ":136"),
                ("Plain working answer", with_plain_working_answer(answering("HourKeep counts calendar days (:329 "
                                                                             "to :334, p. 14).")),
                 PLAIN_WORKING_AT, ":334")):
            with self.subTest(field=name):
                self.assertFails(check(corpus), OPEN_QUESTIONS, line, "a {} holds no line number; the one in {!r} "
                                 "holds {!r}".format(name, OPEN_TITLE, number))
        with self.subTest(field="Summary", holding="a docket number"):
            corpus = with_summary("The court's case is 1:26-cv-12962 in Massachusetts. CMS could settle whether "
                                  "both periods are calendar days.")
            self.assertPasses(check(questions(corpus, NOTE, "- Note: Synthetic question, after 1:26-cv-12962.\n")))

    def test_a_number_only_in_a_source_path_its_line_or_a_date_fails_and_one_in_a_source_quote_passes(self):
        def cases(number: str):
            return (("Plain question", with_plain_question("Are the 30 days calendar days until {}?".format(number)),
                     PLAIN_AT, "its title or fields"),
                    ("Summary", with_summary("The rule says calendar days until {}. CMS could settle whether both "
                                             "periods are calendar days.".format(number)), SUMMARY_AT,
                     "its title, its fields or the Rule of a row its Raised names"),
                    ("Plain working answer", with_plain_working_answer(answering(
                        "HourKeep counts calendar days until {}.".format(number))), PLAIN_WORKING_AT,
                     "its title, its fields or the Rule of a row its Raised names"))
        for number, old, new in (("2029", "2026-11094.xml:4", "2026-11094.xml:2029"),
                                 ("12", "2026-10-17, by rows", "2026-12-17, by rows")):
            for name, corpus, line, where in cases(number):
                with self.subTest(field=name, number=number):
                    self.assertFails(check(questions(corpus, old, new)), OPEN_QUESTIONS, line,
                                     "the number {} in the {} of {!r} is not in {}".format(
                                         number, name, OPEN_TITLE, where))
        for name, corpus, line, where in cases("90"):
            with self.subTest(field=name, number="90", from_="a Source quote"):
                self.assertPasses(check(corpus))

    def test_a_run_shared_with_an_understood_line_counts_with_a_curly_apostrophe(self):
        for name, corpus, line in (
                ("Summary", with_summary("Count calendar days as a person\u2019s notice says. CMS could settle "
                                         "whether both periods are.", with_working_answer()), SUMMARY_AT),
                ("Plain question", with_plain_question("Do they count calendar days as a person\u2019s notice "
                                                       "says?", with_working_answer()), PLAIN_AT),
                ("Plain working answer", with_plain_working_answer(answering("Count calendar days as a "
                                                                             "person\u2019s notice says.")),
                 PLAIN_WORKING_AT)):
            with self.subTest(field=name):
                self.assertFails(check(corpus), OPEN_QUESTIONS, line,
                                 "the {} of {!r} shares the 6 words \"calendar days as a person's notice\" with an "
                                 "Understood line".format(name, OPEN_TITLE))

    def test_a_number_not_in_the_title_the_fields_or_a_raised_rule_fails(self):
        for number in ("45", "300"):
            sentence = "The rule gives {} days to answer.".format(number)
            summary = sentence + " CMS could settle whether both periods are calendar days."
            for name, corpus, line in self.cases(summary, answering(sentence)):
                with self.subTest(field=name, number=number):
                    self.assertFails(check(corpus), OPEN_QUESTIONS, line,
                                     "the number {} in the {} of {!r} is not in its title, its fields or the Rule of "
                                     "a row its Raised names".format(number, name, OPEN_TITLE))

    def test_a_number_in_the_rule_of_a_row_raised_names_passes_and_of_another_row_fails(self):
        sentence = "HourKeep counts 60 days in a synthetic case."
        summary = sentence + " CMS could settle whether both periods are calendar days."
        rule = "- Rule: A person has 30 calendar days to respond to a notice of noncompliance.\n"
        for name, corpus, line in self.cases(summary, answering(sentence)):
            corpus.files[EXTRACT] = extract_with(rule, rule.replace(".\n", ", or 60 in a synthetic case.\n"))
            with self.subTest(field=name, raised="the row"):
                self.assertPasses(check(corpus))
            questions(corpus, "by rows notice-response-period and hearing-request-period",
                      "by row hearing-request-period")
            with self.subTest(field=name, raised="another row"):
                self.assertFails(check(corpus), OPEN_QUESTIONS, line, "the number 60 in the {}".format(name))

    def test_a_section_number_the_fields_do_not_name_fails_and_one_they_name_passes(self):
        for section, passes in (("435.558", False), ("431.221", True)):
            sentence = "Section {} says 90 days at most.".format(section)
            summary = sentence + " CMS could settle whether those are calendar days."
            for name, corpus, line in self.cases(summary, answering(sentence)):
                with self.subTest(field=name, section=section):
                    if passes:
                        # Named in the Note, since the digits of a Source's path do not count (R2-3).
                        self.assertPasses(check(questions(corpus, NOTE, "- Note: Synthetic question, on section "
                                                          "431.221.\n")))
                    else:
                        self.assertFails(check(corpus), OPEN_QUESTIONS, line,
                                         "the {} of {!r} names section {}, which its fields do not name".format(
                                             name, OPEN_TITLE, section))

    def test_a_letter_number_the_fields_do_not_name_fails_and_one_they_name_passes(self):
        sentence = "SMD 26-006 says nothing of the 30 days."
        summary = sentence + " CMS could settle whether both periods are calendar days."
        for name, corpus, line in self.cases(summary, answering(sentence)):
            with self.subTest(field=name, named=False):
                self.assertFails(check(corpus), OPEN_QUESTIONS, line,
                                 "the {} of {!r} names SMD 26-006, which its fields do not name".format(
                                     name, OPEN_TITLE))
            questions(corpus, NOTE, "- Note: Synthetic question, after SMD #26-006.\n")
            with self.subTest(field=name, named=True):
                self.assertPasses(check(corpus))

    def test_a_sentence_of_23_words_fails(self):
        sentence = ("The rule says that the person has 30 days to answer the notice and does not say which kind of "
                    "days they are.")
        self.assertEqual(len(sentence.split()), 23)
        for name, corpus, line in self.cases(sentence + " CMS could settle it.", answering(sentence)):
            with self.subTest(field=name):
                self.assertFails(check(corpus), OPEN_QUESTIONS, line,
                                 "a sentence of a {} has at most 22 words; one in {!r} has 23".format(
                                     name, OPEN_TITLE))
        shorter = sentence.replace("says that", "says")
        self.assertEqual(len(shorter.split()), 22)
        for name, corpus, line in self.cases(shorter + " CMS could settle it.", answering(shorter)):
            with self.subTest(field=name, words=22):
                self.assertPasses(check(corpus))

    def test_a_field_over_grade_12_fails(self):
        for name, corpus, line in self.cases(HARD_SUMMARY, HARD_PLAIN_WORKING_ANSWER):
            with self.subTest(field=name):
                self.assertFails(check(corpus), OPEN_QUESTIONS, line,
                                 "the {} of {!r} is at grade".format(name, OPEN_TITLE))

    def test_a_field_sharing_a_run_of_6_words_with_an_understood_line_fails(self):
        sentence = "CMS said the 30 days are calendar days in some cases."
        summary = sentence + " CMS could settle whether both periods are."
        for name, corpus, line in (("Summary", with_summary(summary, with_working_answer()), SUMMARY_AT),
                                   ("Plain working answer", with_plain_working_answer(answering(sentence)),
                                    PLAIN_WORKING_AT)):
            with self.subTest(field=name):
                self.assertFails(check(corpus), OPEN_QUESTIONS, line,
                                 "the {} of {!r} shares the 6 words 'cms said the 30 days are' with an Understood "
                                 "line".format(name, OPEN_TITLE))

    def test_a_field_holding_a_dash_fails(self):
        for sentence, dash in (("The rule says calendar days\u2014for one period.", "an em dash"),
                               ("The rule says calendar days \u2013 for one period.", "an en dash")):
            summary = sentence + " CMS could settle whether both periods are calendar days."
            for name, corpus, line in self.cases(summary, answering(sentence)):
                with self.subTest(field=name, dash=dash):
                    self.assertFails(check(corpus), OPEN_QUESTIONS, line,
                                     "the {} of {!r} holds {}".format(name, OPEN_TITLE, dash))


class SummaryTest(CorpusTestCase):
    """The summary's own limits: 2 to 5 sentences, and no run of 6 words from the Working answer."""

    def test_a_summary_of_1_or_of_6_sentences_fails(self):
        for summary, count in (("The rule says calendar days for one period and not for the other.", 1),
                               ("The rule says days. It says calendar days once. It says days again. The other is "
                                "unclear. CMS could settle it. A state could too.", 6)):
            with self.subTest(sentences=count):
                self.assertFails(check(with_summary(summary)), OPEN_QUESTIONS, SUMMARY_AT,
                                 "a Summary has 2 to 5 sentences; the one in {!r} has {}".format(OPEN_TITLE, count))

    def test_a_summary_holding_no_word_is_reported_and_the_run_goes_on(self):
        result = check(with_summary("---"))
        self.assertFails(result, OPEN_QUESTIONS, SUMMARY_AT, "a Summary holds no word")
        self.assertIsNotNone(COUNTS_LINE.search(result.stdout), result.stdout + result.stderr)

    def test_a_summary_sharing_a_run_of_6_words_with_the_working_answer_fails(self):
        summary = "HourKeep counts the 30 days as calendar days for now. CMS could settle whether they are."
        self.assertFails(check(with_summary(summary, with_working_answer())), OPEN_QUESTIONS, SUMMARY_AT,
                         "the Summary of {!r} shares the 6 words 'hourkeep counts the 30 days as' with its Working "
                         "answer".format(OPEN_TITLE))


class PlainWorkingAnswerTest(CorpusTestCase):
    """The plain working answer's own limits: 2 or 3 sentences, the last the label sentence word for word, and none
    of the words call, calls, understood and heard."""

    def test_a_plain_working_answer_of_1_or_of_4_sentences_fails(self):
        for value, count in ((LABEL, 1), (answering("HourKeep counts calendar days. It counts 30. It asks."), 4)):
            with self.subTest(sentences=count):
                self.assertFails(check(with_plain_working_answer(value)), OPEN_QUESTIONS, PLAIN_WORKING_AT,
                                 "a Plain working answer has 2 to 3 sentences; the one in {!r} has {}".format(
                                     OPEN_TITLE, count))

    def test_a_plain_working_answer_holding_a_barred_word_fails(self):
        for word in ("call", "calls", "understood", "heard", "Call"):
            with self.subTest(word=word):
                value = answering("HourKeep counts the 30 days as calendar days, by what was {}.".format(word))
                self.assertFails(check(with_plain_working_answer(value)), OPEN_QUESTIONS, PLAIN_WORKING_AT,
                                 "a Plain working answer holds none of the words call, calls, understood and heard; "
                                 "the one in {!r} holds {!r}".format(OPEN_TITLE, word))

    def test_a_plain_working_answer_whose_last_sentence_is_not_the_label_fails(self):
        for value in ("HourKeep counts the 30 days as calendar days. HourKeep asks the agency how it counts them.",
                      LABEL + " HourKeep counts the 30 days as calendar days.",
                      answering("HourKeep counts the 30 days as calendar days.").replace("by CMS,", "by the agency,"),
                      answering("HourKeep counts the 30 days as calendar days.")[:-1]):
            with self.subTest(value=value):
                self.assertFails(check(with_plain_working_answer(value)), OPEN_QUESTIONS, PLAIN_WORKING_AT,
                                 "a Plain working answer ends with the sentence {!r}; the one in {!r} does not".format(
                                     LABEL, OPEN_TITLE))


class PlainQuestionAndSummaryWordsTest(CorpusTestCase):
    """A plain question or a summary holds neither understood nor heard, nor call or calls after a, the, its, their
    or on, so that it says nothing of what anyone said on a call (orchestrator's ruling on R2-6 of increment 2.11a's
    review); call as a verb, or called, passes."""

    def test_a_plain_question_or_a_summary_holding_a_word_of_a_call_fails(self):
        for words, found in (("understood", "understood"), ("heard", "heard"), ("a call", "a call"),
                             ("the calls", "the calls"), ("its call", "its call"), ("their calls", "their calls"),
                             ("on calls", "on calls"), ("On a Call", "a Call")):
            for name, corpus, line in (
                    ("Plain question", with_plain_question("Was it {} that set the 30 days?".format(words)), PLAIN_AT),
                    ("Summary", with_summary("The rule was {} for one period. CMS could settle whether both periods "
                                             "are calendar days.".format(words)), SUMMARY_AT)):
                with self.subTest(field=name, words=words):
                    self.assertFails(check(corpus), OPEN_QUESTIONS, line,
                                     "a {} holds neither understood nor heard, nor call or calls after a, the, its, "
                                     "their or on; the one in {!r} holds {!r}".format(name, OPEN_TITLE, found))

    def test_called_passes(self):
        for name, corpus in (
                ("Plain question", with_plain_question("Are the 30 days in what is called retroactive coverage the "
                                                       "same kind of days?")),
                ("Summary", with_summary("Some months are called retroactive coverage. CMS could settle whether "
                                         "both periods are calendar days."))):
            with self.subTest(field=name):
                self.assertPasses(check(corpus))


def with_understood_elsewhere(understood: str, corpus: Optional[Corpus] = None) -> Corpus:
    """`corpus`, by default the valid one, followed by SECOND_QUESTION with its Understood line saying `understood`."""
    corpus = corpus or Corpus()
    second = replaced(SECOND_QUESTION, "CMS said the 90 days are\n  calendar days too.", understood)
    corpus.files[OPEN_QUESTIONS] = corpus.files[OPEN_QUESTIONS] + second
    return corpus


class UnderstoodRunInTheRecordTest(CorpusTestCase):
    """A run of 6 words a plain question or a summary shares with an Understood line does not count where it also
    stands in the question's own title, or in one of its fields decision record 0023 did not add: every field but
    Understood, Working answer, Error direction, Next step and the three plain fields. The words then come from the
    record (ruling E1 of increment 2.11a). A run found only in the Working answer, or only in another question's
    title, still counts, and a plain working answer's rule is unchanged. Each Understood line here is the second
    question's."""

    TITLE_RUN = "CMS said yes when asked: are the 30 days\n  calendar days?"
    WHY_RUN = "CMS said the rule says calendar days for one\n  period and not for the other."

    def test_a_run_that_also_stands_in_the_question_s_own_title_passes(self):
        with self.subTest(field="Plain question"):
            self.assertPasses(check(with_understood_elsewhere(self.TITLE_RUN)))
        with self.subTest(field="Summary"):
            summary = "The rule asks: are the 30 days calendar days? CMS could settle it."
            self.assertPasses(check(with_summary(summary, with_understood_elsewhere(self.TITLE_RUN))))

    def test_a_run_that_also_stands_in_why_it_is_open_or_the_note_passes(self):
        with self.subTest(field="Summary", stands="Why it is open"):
            self.assertPasses(check(with_understood_elsewhere(self.WHY_RUN)))
        with self.subTest(field="Plain question", stands="Why it is open"):
            plain = "Are the 30 days calendar days for one period and not for the other?"
            self.assertPasses(check(with_plain_question(plain, with_understood_elsewhere(self.WHY_RUN))))
        def noted() -> Corpus:
            return questions(with_understood_elsewhere("CMS said the time to answer the notice is short."), NOTE,
                             "- Note: Synthetic question, on the time to answer the notice.\n")
        with self.subTest(field="Plain question", stands="Note"):
            self.assertPasses(check(with_plain_question("Is the time to answer the notice counted in calendar days?",
                                                        noted())))
        with self.subTest(field="Summary", stands="Note"):
            self.assertPasses(check(with_summary("The rule sets the time to answer the notice. CMS could settle "
                                                 "whether it is counted in calendar days.", noted())))

    def test_a_summary_sharing_a_run_that_stands_only_in_its_working_answer_fails(self):
        corpus = with_understood_elsewhere("CMS said a state counts the 30 days as calendar days.",
                                           with_working_answer())
        summary = "HourKeep counts the 30 days as calendar days here. CMS could settle whether both periods are."
        self.assertFails(check(with_summary(summary, corpus)), OPEN_QUESTIONS, SUMMARY_AT,
                         "the Summary of {!r} shares the 6 words 'counts the 30 days as calendar' with an "
                         "Understood line".format(OPEN_TITLE))

    def test_a_run_that_stands_only_in_another_question_s_title_fails(self):
        understood = "CMS said yes when asked: are the 90 days\n  calendar days?"
        with self.subTest(field="Plain question"):
            self.assertFails(check(with_plain_question("Are the 90 days calendar days?",
                                                       with_understood_elsewhere(understood))),
                             OPEN_QUESTIONS, PLAIN_AT,
                             "the Plain question of {!r} shares the 6 words 'are the 90 days calendar days' with an "
                             "Understood line".format(OPEN_TITLE))
        with self.subTest(field="Summary"):
            summary = "The rule says 90 days at most. Are the 90 days calendar days too? CMS could settle it."
            self.assertFails(check(with_summary(summary, with_understood_elsewhere(understood))),
                             OPEN_QUESTIONS, SUMMARY_AT,
                             "the Summary of {!r} shares the 6 words 'are the 90 days calendar days' with an "
                             "Understood line".format(OPEN_TITLE))

    def test_a_plain_working_answer_sharing_a_run_that_stands_in_its_record_still_fails(self):
        corpus = with_understood_elsewhere(self.WHY_RUN, with_working_answer())
        value = answering("The rule says calendar days for one period, so HourKeep counts calendar days.")
        corpus = questions(corpus, PLAIN_WORKING_ANSWER_LINES, "- Plain working answer: {}\n".format(value))
        self.assertFails(check(corpus), OPEN_QUESTIONS, PLAIN_WORKING_AT,
                         "the Plain working answer of {!r} shares the 6 words 'the rule says calendar days for' "
                         "with an Understood line".format(OPEN_TITLE))


class OverGradeListTest(CorpusTestCase):
    """A field the owner accepted over grade 12.0, named in PLAIN_FIELDS_OVER_GRADE by its question's title, its field
    and the date he accepted it, warns rather than fails; the warning is printed and counted. Every entry names one of
    the three fields and a day that exists; one naming an open question the corpus holds names a field over grade
    12.0; one naming no open question the corpus holds is passed over."""

    ACCEPTED = "2026-12-16"
    LISTING = "PLAIN_FIELDS_OVER_GRADE names"
    ABSENT = "No such question?"

    def test_the_valid_corpus_passes_with_the_real_list(self):
        result = check(Corpus())
        self.assertPasses(result)
        self.assertNotIn(self.LISTING, result.stdout)

    def test_an_entry_naming_no_question_the_corpus_holds_is_passed_over(self):
        result = check(Corpus(), over_grade=((self.ABSENT, "Summary", self.ACCEPTED),))
        self.assertPasses(result)
        self.assertNotIn(self.LISTING, result.stdout)

    def test_an_entry_naming_no_question_the_corpus_holds_still_fails_on_its_field_or_its_date(self):
        for entry, words in (
                ((self.ABSENT, "Note", self.ACCEPTED),
                 "{} the field 'Note' of {!r}, which is not one of Plain question, Summary and Plain working "
                 "answer".format(self.LISTING, self.ABSENT)),
                ((self.ABSENT, "Summary", "2026-02-30"),
                 "{} the Summary of {!r} with the date '2026-02-30', which is not a day that exists".format(
                     self.LISTING, self.ABSENT))):
            with self.subTest(entry=entry):
                self.assertFails(check(Corpus(), over_grade=(entry,)), CONSTANTS, 0, words)

    def cases(self):
        return (("Plain question", with_plain_question(HARD_QUESTION), PLAIN_AT),
                ("Summary", with_summary(HARD_SUMMARY), SUMMARY_AT),
                ("Plain working answer", with_plain_working_answer(HARD_PLAIN_WORKING_ANSWER), PLAIN_WORKING_AT))

    def test_a_listed_field_over_grade_12_warns_and_passes(self):
        for name, corpus, line in self.cases():
            with self.subTest(field=name):
                result = check(corpus, over_grade=((OPEN_TITLE, name, self.ACCEPTED),))
                self.assertPasses(result)
                self.assertRegex(result.stdout, r"(?m)^{}:{}: warning: the {} of {} is at grade [0-9.]+, over "
                                 r"12\.0, which the owner accepted on {}".format(
                                     re.escape(OPEN_QUESTIONS), line, name, re.escape(repr(OPEN_TITLE)),
                                     self.ACCEPTED))
                self.assertEqual(COUNTS_LINE.search(result.stdout).group(7), "1", result.stdout)

    def test_an_entry_naming_no_field_over_grade_12_fails_at_the_constants(self):
        listing = self.LISTING
        for entry, words in (
                ((OPEN_TITLE, "Note", self.ACCEPTED),
                 "{} the field 'Note' of {!r}, which is not one of Plain question, Summary and Plain working "
                 "answer".format(listing, OPEN_TITLE)),
                ((OPEN_TITLE, "Summary", "2026-02-30"),
                 "{} the Summary of {!r} with the date '2026-02-30', which is not a day that exists".format(
                     listing, OPEN_TITLE)),
                ((OPEN_TITLE, "Summary", self.ACCEPTED),
                 "{} the Summary of {!r}, which is not over grade 12.0".format(listing, OPEN_TITLE))):
            with self.subTest(entry=entry):
                self.assertFails(check(Corpus(), over_grade=(entry,)), CONSTANTS, 0, words)

    def test_a_listed_field_excuses_no_other(self):
        corpus = with_summary(HARD_SUMMARY)
        for listed in ((OPEN_TITLE, "Plain question", self.ACCEPTED), ("Another question?", "Summary", self.ACCEPTED)):
            with self.subTest(listed=listed):
                self.assertFails(check(corpus, over_grade=(listed,)), OPEN_QUESTIONS, SUMMARY_AT,
                                 "the Summary of {!r} is at grade".format(OPEN_TITLE))


if __name__ == "__main__":
    unittest.main()
