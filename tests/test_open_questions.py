"""Tests of the checker's reading of docs/domain/open-questions.md, as the Formats section of
docs/epics/0001-policy-corpus/design.md defines it in its paragraph on the open questions: each question is a ###
heading followed by a list holding, in order, Why it is open, which starts with one or more of the four reasons,
Who can answer, Raised, one or more Sources, and optionally a Note last. Review of the review pages 2026-10-21, M5.
Every case of OpenQuestionsTest changes the valid corpus's one question, whose lines corpus_fixture.py gives.
MovedQuestionTest covers a question whose part moved to the state facts, as decision record 0006 sets out, and a
state fact named in Why it is open. AnsweredQuestionTest covers a question a stored source answers, and
NarrowedSentenceTest the sentence that ends Why it is open where a stored source answers part of a question, both as
decision record 0022 sets out. WorkingAnswerLinesTest covers the understandings and working answers decision record
0023 adds. OpenFormSourceTest covers a Source of a question in the open form, checked as a row's is, and
NarrowedSentenceTest the narrowed sentence's line and its place at the end of Why it is open, as decision record 0036
adds them.
"""

from __future__ import annotations

import unittest

from corpus_fixture import (
    ERROR_DIRECTION_LINE, NEXT_STEP_LINE, OPEN_QUESTIONS, OPEN_QUESTIONS_TEXT, OPEN_TITLE, PDF, PDF_EXTRACTION,
    UNDERSTOOD_LINE, WORKING_ANSWER_ITEM, WORKING_ANSWER_LINE, WORKING_ANSWER_LINES, Corpus, CorpusTestCase,
    run_checker, with_pdf_extraction, with_working_answer,
)

HEADING = 5
WHY = ("- Why it is open: the sources are silent; it turns on a choice the state has not published. The rule says\n"
       "  calendar days for one period and not for the other.\n")
WHO = "- Who can answer: CMS\n"
RAISED = "- Raised: 2026-10-17, by rows notice-response-period and hearing-request-period\n"
SOURCES = ('- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"\n'
           '- Source: docs/domain/cms-2454-ifc/2026-11094.xml:4 "30 calendar days"\n')
NOTE = "- Note: Synthetic question.\n"
REASONS = ("the sources conflict", "the sources are silent", "it turns on a choice the state has not published",
           "the answer may be in a provision the corpus has not stored")


def questions_with(old: str, new: str) -> str:
    """The valid open questions with their first `old` replaced by `new`. Fails loudly if `old` is not there."""
    if old not in OPEN_QUESTIONS_TEXT:
        raise AssertionError("fixture text not found: " + repr(old))
    return OPEN_QUESTIONS_TEXT.replace(old, new, 1)


class OpenQuestionsTest(CorpusTestCase):
    def check_questions(self, text):
        corpus = Corpus()
        corpus.files[OPEN_QUESTIONS] = text
        return run_checker(corpus)

    def test_the_valid_open_questions_pass(self):
        self.assertPasses(self.check_questions(OPEN_QUESTIONS_TEXT))

    def test_a_missing_open_questions_file_fails_as_a_missing_extract_does(self):
        corpus = Corpus()
        corpus.files[OPEN_QUESTIONS] = None
        self.assertFails(run_checker(corpus), OPEN_QUESTIONS, 0, "the open questions are missing")
        corpus = Corpus()
        corpus.files[".gitignore"] = OPEN_QUESTIONS + "\n"
        self.assertFails(run_checker(corpus), OPEN_QUESTIONS, 0, "the open questions are missing")

    def test_a_question_missing_a_required_field_fails_at_its_heading(self):
        for field, old in (("Why it is open", WHY), ("Who can answer", WHO), ("Raised", RAISED),
                           ("Source", SOURCES)):
            with self.subTest(field=field):
                self.assertFails(self.check_questions(questions_with(old, "")), OPEN_QUESTIONS, HEADING,
                                 "lacks the {} field".format(field))

    def test_a_question_without_a_note_passes(self):
        self.assertPasses(self.check_questions(questions_with(NOTE, "")))

    def test_an_empty_field_fails_naming_its_line(self):
        for line, old, new in ((12, WHO, "- Who can answer:\n"), (13, RAISED, "- Raised: \n"),
                               (14, SOURCES, "- Source:\n" + SOURCES.split("\n", 1)[1]), (16, NOTE, "- Note:\n")):
            with self.subTest(line=line):
                self.assertFails(self.check_questions(questions_with(old, new)), OPEN_QUESTIONS, line,
                                 "is empty, which counts as missing")
        self.assertFails(self.check_questions(questions_with(WHY, "- Why it is open:\n")), OPEN_QUESTIONS, 10,
                         "is empty, which counts as missing")

    def test_fields_out_of_order_fail_naming_the_line(self):
        for line, name, old, new in ((13, "Who can answer", WHO + RAISED, RAISED + WHO),
                                     (15, "Raised", RAISED + SOURCES, SOURCES + RAISED),
                                     (11, "Why it is open", WHY + WHO, WHO + WHY),
                                     (16, "Source", SOURCES + NOTE, SOURCES.split("\n", 1)[0] + "\n" + NOTE
                                      + SOURCES.split("\n", 1)[1])):
            with self.subTest(name=name):
                self.assertFails(self.check_questions(questions_with(old, new)), OPEN_QUESTIONS, line,
                                 "{} is out of order".format(name))

    def test_a_field_given_twice_fails(self):
        self.assertFails(self.check_questions(questions_with(WHO, WHO + WHO)), OPEN_QUESTIONS, 13,
                         "Who can answer appears more than once")

    def test_a_field_not_listed_fails(self):
        self.assertFails(self.check_questions(questions_with(NOTE, NOTE + "- Answer: yes\n")), OPEN_QUESTIONS, 17,
                         "Answer is not a field of an open question")

    def test_why_it_is_open_starting_with_anything_but_the_reasons_fails(self):
        for bad in ("the rule is unclear. The rule says", "the sources are silent, mostly. The rule says",
                    "the sources are silent; nobody knows. The rule says", "The sources are silent. The rule says",
                    "The rule says"):
            with self.subTest(why=bad):
                text = questions_with("the sources are silent; it turns on a choice the state has not published. "
                                      "The rule says", bad)
                self.assertFails(self.check_questions(text), OPEN_QUESTIONS, 10, "Why it is open starts with")

    def test_each_of_the_four_reasons_passes_alone_or_with_others(self):
        for reasons in [[reason] for reason in REASONS] + [list(REASONS)]:
            with self.subTest(reasons=reasons):
                text = questions_with("the sources are silent; it turns on a choice the state has not published.",
                                      "; ".join(reasons) + ".")
                self.assertPasses(self.check_questions(text))

    def test_prose_before_the_first_question_passes_and_prose_inside_one_fails(self):
        self.assertPasses(self.check_questions(questions_with("Synthetic fixture text.\n",
                                                              "Synthetic fixture text.\n\nMore prose.\n")))
        self.assertFails(self.check_questions(questions_with(NOTE, NOTE + "\nA stray paragraph.\n")),
                         OPEN_QUESTIONS, 18, "only blank lines and headings come between questions")

    def test_a_heading_without_a_blank_line_before_and_after_it_fails(self):
        # Formats: every heading has a blank line before it, but on line 1, and one after it (decision record 0036,
        # which takes 2.5a's call 3 and the calls joined to it).
        for line, side, old, new in ((1, "after", "questions\n\nQuestions", "questions\nQuestions"),
                                     (4, "before", "text.\n\n### Are", "text.\n### Are"),
                                     (HEADING, "after", "calendar days?\n\n- Plain", "calendar days?\n- Plain")):
            with self.subTest(line=line, side=side):
                self.assertFails(self.check_questions(questions_with(old, new)), OPEN_QUESTIONS, line,
                                 "a heading needs a blank line {} it".format(side))


# A question whose part moved to the state facts, after the valid one: its heading is line 18 and its Moved line 20.
MOVED_HEADING, MOVED_LINE = 18, 20
MOVED = "- Moved: 2026-10-23, to the state fact co: notice-response-period.\n"
MOVED_FORM = "Moved is 'YYYY-MM-DD, to the state fact <state>: <row>.'"
# The valid corpus's two state facts, by their names `<state>: <row>`.
FACT_NAMES = ("co: notice-response-period", "federal: hearing-request-period")
MISSING_FACT_NAMES = ("co: hearing-request-period", "tx: notice-response-period", "co: no-such-row")


def with_moved(lines: str = MOVED) -> str:
    """The valid open questions with a moved question after the one they hold, its list being `lines`."""
    return OPEN_QUESTIONS_TEXT + "\n### Which path did the state take?\n\n" + lines


def why_naming(name: str) -> str:
    """The valid open questions, their Why it is open ending with the sentence that names where the state's part
    went, the fact's name broken across the field's two continuation lines."""
    state, row = name.split(": ")
    return questions_with("calendar days for one period and not for the other.\n",
                          "calendar days for one period and not for the other. Colorado's part moved on 2026-10-23 "
                          "to the state\n  fact {}: {}.\n".format(state, row))


def why_with(sentence: str) -> str:
    """The valid open questions, their Why it is open ending with `sentence` on its last continuation line."""
    return questions_with("calendar days for one period and not for the other.\n",
                          "calendar days for one period and not for the other. {}\n".format(sentence))


class MovedQuestionTest(CorpusTestCase):
    """The open questions paragraph under "Where things live", as decision record 0006 changes it. A question whose
    part moved to the state facts keeps its ### heading and holds one field, `- Moved: YYYY-MM-DD, to the state fact
    <state>: <row>.`, and none of the required ones. A state fact named as `the state fact <state>: <row>`, "The"
    opening a sentence or the name in backticks, in a Moved line or in Why it is open, exists: a fact in the file whose
    state is <state> names the row <row>."""

    def check_questions(self, text: str):
        corpus = Corpus()
        corpus.files[OPEN_QUESTIONS] = text
        return run_checker(corpus)

    def test_a_moved_question_naming_a_fact_that_exists_passes(self):
        for name in FACT_NAMES:
            with self.subTest(fact=name):
                self.assertPasses(self.check_questions(
                    with_moved("- Moved: 2026-10-23, to the state fact {}.\n".format(name))))

    def test_a_moved_question_naming_no_fact_fails(self):
        for name in MISSING_FACT_NAMES:
            with self.subTest(fact=name):
                self.assertFails(self.check_questions(with_moved("- Moved: 2026-10-23, to the state fact {}.\n".format(
                    name))), OPEN_QUESTIONS, MOVED_LINE, "the state fact {!r} does not exist".format(name))

    def test_a_malformed_moved_line_fails(self):
        for bad in ("to the state fact co: notice-response-period.",
                    "2026-10-23, to the state fact co: notice-response-period",
                    "2026-10-23 to the state fact co: notice-response-period.",
                    "2026-10-23, to co: notice-response-period.",
                    "2026-10-23, to the state fact co notice-response-period.",
                    "2026-10-23, to the state fact Colorado: notice-response-period."):
            with self.subTest(moved=bad):
                self.assertFails(self.check_questions(with_moved("- Moved: {}\n".format(bad))), OPEN_QUESTIONS,
                                 MOVED_LINE, MOVED_FORM)

    def test_a_moved_line_whose_date_does_not_exist_fails_naming_the_date(self):
        # Mechanism review 2026-10-23, finding 6: the form message did not say the date was the fault.
        for date in ("2026-13-01", "2026-02-30"):
            with self.subTest(date=date):
                result = self.check_questions(with_moved(
                    "- Moved: {}, to the state fact co: notice-response-period.\n".format(date)))
                self.assertFails(result, OPEN_QUESTIONS, MOVED_LINE,
                                 "Moved's date {!r} is not a day that exists".format(date))
                self.assertNotIn(MOVED_FORM, result.stdout)

    def test_a_moved_line_given_twice_fails(self):
        # Mechanism review 2026-10-23, finding 1: the check had no failing fixture.
        self.assertFails(self.check_questions(with_moved(MOVED + MOVED)), OPEN_QUESTIONS, MOVED_LINE + 1,
                         "Moved appears more than once")

    def test_a_moved_question_holding_another_field_fails(self):
        for lines, line in ((MOVED + NOTE, MOVED_LINE + 1), (MOVED + WHO, MOVED_LINE + 1), (NOTE + MOVED, MOVED_LINE)):
            with self.subTest(lines=lines):
                self.assertFails(self.check_questions(with_moved(lines)), OPEN_QUESTIONS, line,
                                 "a moved question holds no field but Moved")

    def test_why_it_is_open_naming_a_fact_that_exists_passes(self):
        for name in FACT_NAMES:
            with self.subTest(fact=name):
                self.assertPasses(self.check_questions(why_naming(name)))

    def test_why_it_is_open_naming_no_fact_fails(self):
        for name in MISSING_FACT_NAMES:
            with self.subTest(fact=name):
                self.assertFails(self.check_questions(why_naming(name)), OPEN_QUESTIONS, 10,
                                 "the state fact {!r} does not exist".format(name))

    def test_a_fact_named_after_the_with_a_capital_or_in_backticks_is_looked_for(self):
        # Mechanism review 2026-10-23, finding 3, and do-it review finding 4: "The state fact" opening a sentence, and
        # a name in backticks as the review page prints it, went unchecked.
        for sentence in ("The state fact {} holds Colorado's part.", "Colorado's part moved to the state fact `{}`.",
                         "The state fact `{}` holds Colorado's part."):
            for name in FACT_NAMES:
                with self.subTest(sentence=sentence, fact=name):
                    self.assertPasses(self.check_questions(why_with(sentence.format(name))))
            for name in MISSING_FACT_NAMES:
                with self.subTest(sentence=sentence, fact=name):
                    self.assertFails(self.check_questions(why_with(sentence.format(name))), OPEN_QUESTIONS, 10,
                                     "the state fact {!r} does not exist".format(name))


# A question a stored source answers, after the valid one: its heading is line 18, Answered line 20, Rows line 21, its
# Source line 22 and its Note line 23. Its Source is the fixture's stored eCFR section, whose line 3 holds the words.
ANSWERED_TITLE = "Is the time to ask for a hearing at most 90 days?"
ANSWERED_HEADING, ANSWERED_LINE, ROWS_LINE, SOURCE_LINE, ANSWER_NOTE_LINE = 18, 20, 21, 22, 23
ANSWERED = "- Answered: 2026-12-09\n"
ROWS = "- Rows: hearing-request-period\n"
STORED_SOURCE = '- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"\n'
ANSWER_NOTE = "- Note: Synthetic answer.\n"
ANSWERED_FORM = "Answered is YYYY-MM-DD"
NOT_ANSWERED_FIELD = "an answered question holds no field but Answered, Rows, Source and Note"


def with_answered(lines: str = ANSWERED + ROWS + STORED_SOURCE + ANSWER_NOTE) -> str:
    """The valid open questions with an answered question after the one they hold, its list being `lines`."""
    return OPEN_QUESTIONS_TEXT + "\n### " + ANSWERED_TITLE + "\n\n" + lines


class AnsweredQuestionTest(CorpusTestCase):
    """The form decision record 0022 sets for a question a stored source answers: its ### heading kept and, in place
    of its fields, Answered, Rows, one or more Sources and a Note, in that order, Answered, Rows and Note once at most
    and Source at least once, and nothing else. Answered is a day that exists, and each Source is checked as a row's
    is: its path has a manifest entry, its line exists and its quoted words are on that line, its continuation lines
    joined as a row's are."""

    def check_questions(self, text: str):
        corpus = Corpus()
        corpus.files[OPEN_QUESTIONS] = text
        return run_checker(corpus)

    def test_an_answered_question_passes(self):
        second = '- Source: docs/domain/cms-2454-ifc/2026-11094.xml:4 "30 calendar days"\n'
        for lines in (ANSWERED + ROWS + STORED_SOURCE + ANSWER_NOTE, ANSWERED + ROWS + STORED_SOURCE,
                      ANSWERED + "- Rows: none\n" + STORED_SOURCE,
                      ANSWERED + ROWS + STORED_SOURCE + second + ANSWER_NOTE):
            with self.subTest(lines=lines):
                self.assertPasses(self.check_questions(with_answered(lines)))

    def test_an_answered_field_out_of_order_fails_naming_the_line(self):
        for lines, line, name in ((ANSWERED + STORED_SOURCE + ROWS, SOURCE_LINE, "Rows"),
                                  (ANSWERED + ROWS + ANSWER_NOTE + STORED_SOURCE, ANSWER_NOTE_LINE, "Source"),
                                  (ROWS + ANSWERED + STORED_SOURCE, ROWS_LINE, "Answered")):
            with self.subTest(name=name):
                self.assertFails(self.check_questions(with_answered(lines)), OPEN_QUESTIONS, line,
                                 "{} is out of order; an answered question's fields go Answered, Rows, Source, "
                                 "then an optional Note".format(name))

    def test_a_field_not_in_the_answered_form_fails(self):
        for field in (WHY, WHO, RAISED):
            name = field[2:field.index(":")]
            with self.subTest(field=name):
                self.assertFails(self.check_questions(with_answered(ANSWERED + ROWS + STORED_SOURCE + field)),
                                 OPEN_QUESTIONS, ANSWER_NOTE_LINE, "{}; {} is in {!r}".format(
                                     NOT_ANSWERED_FIELD, name, ANSWERED_TITLE))

    def test_answered_rows_or_note_given_twice_fails(self):
        for lines, line, name in ((ANSWERED + ANSWERED + ROWS + STORED_SOURCE, ANSWERED_LINE + 1, "Answered"),
                                  (ANSWERED + ROWS + ROWS + STORED_SOURCE, ROWS_LINE + 1, "Rows"),
                                  (ANSWERED + ROWS + STORED_SOURCE + ANSWER_NOTE + ANSWER_NOTE, ANSWER_NOTE_LINE + 1,
                                   "Note")):
            with self.subTest(name=name):
                self.assertFails(self.check_questions(with_answered(lines)), OPEN_QUESTIONS, line,
                                 "{} appears more than once in {!r}".format(name, ANSWERED_TITLE))

    def test_an_empty_answered_field_fails(self):
        self.assertFails(self.check_questions(with_answered(ANSWERED + "- Rows:\n" + STORED_SOURCE)), OPEN_QUESTIONS,
                         ROWS_LINE, "Rows is empty, which counts as missing")

    def test_an_answered_question_without_a_source_fails_at_its_heading(self):
        result = self.check_questions(with_answered(ANSWERED + ROWS + ANSWER_NOTE))
        self.assertFails(result, OPEN_QUESTIONS, ANSWERED_HEADING, "{!r} lacks the Source field".format(ANSWERED_TITLE))
        self.assertNotIn("lacks the Why it is open field", result.stdout)

    def test_an_answered_question_without_rows_fails_at_its_heading(self):
        # Formats: an answered question holds Rows once, none allowed (decision record 0036, which takes 2.9's
        # call 1). Before, a question with no Rows passed. An empty Rows is told it is empty, and not also that it
        # is missing.
        result = self.check_questions(with_answered(ANSWERED + STORED_SOURCE + ANSWER_NOTE))
        self.assertFails(result, OPEN_QUESTIONS, ANSWERED_HEADING, "{!r} lacks the Rows field".format(ANSWERED_TITLE))
        result = self.check_questions(with_answered(ANSWERED + "- Rows:\n" + STORED_SOURCE))
        self.assertFails(result, OPEN_QUESTIONS, ROWS_LINE, "Rows is empty, which counts as missing")
        self.assertNotIn("lacks the Rows field", result.stdout)

    def test_an_answered_value_not_in_the_date_form_fails(self):
        for bad in ("December 9, 2026", "2026-12-9", "2026-12-09, by the bulletin"):
            with self.subTest(answered=bad):
                self.assertFails(self.check_questions(with_answered("- Answered: {}\n".format(bad) + STORED_SOURCE)),
                                 OPEN_QUESTIONS, ANSWERED_LINE, "{}; {!r} is not".format(ANSWERED_FORM, bad))

    def test_an_answered_date_that_does_not_exist_fails_naming_the_date(self):
        for date in ("2026-02-30", "2026-13-01"):
            with self.subTest(date=date):
                result = self.check_questions(with_answered("- Answered: {}\n".format(date) + STORED_SOURCE))
                self.assertFails(result, OPEN_QUESTIONS, ANSWERED_LINE,
                                 "Answered's date {!r} is not a day that exists".format(date))
                self.assertNotIn(ANSWERED_FORM, result.stdout)

    def test_a_question_holding_moved_and_answered_fails_as_a_moved_question(self):
        # Full review 2026-12-09, mechanism R2-6: Moved and Answered together had no failing fixture.
        for lines, line in ((MOVED + ANSWERED + STORED_SOURCE, ANSWERED_LINE + 1), (ANSWERED + MOVED + STORED_SOURCE,
                                                                                     ANSWERED_LINE)):
            with self.subTest(lines=lines):
                self.assertFails(self.check_questions(with_answered(lines)), OPEN_QUESTIONS, line,
                                 "a moved question holds no field but Moved; Answered is in {!r}".format(
                                     ANSWERED_TITLE))

    def test_an_answered_source_whose_path_is_not_in_the_manifest_fails(self):
        source = '- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.222.xml:3 "not to exceed 90 days"\n'
        self.assertFails(self.check_questions(with_answered(ANSWERED + ROWS + source)), OPEN_QUESTIONS, SOURCE_LINE,
                         "Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.222.xml has no manifest entry")

    def test_an_answered_source_whose_line_does_not_exist_fails(self):
        source = '- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:9 "not to exceed 90 days"\n'
        self.assertFails(self.check_questions(with_answered(ANSWERED + ROWS + source)), OPEN_QUESTIONS, SOURCE_LINE,
                         "Source: line 9 does not exist")

    def test_an_answered_source_whose_words_are_not_on_its_line_fails(self):
        source = '- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 60 days"\n'
        self.assertFails(self.check_questions(with_answered(ANSWERED + ROWS + source)), OPEN_QUESTIONS, SOURCE_LINE,
                         "Source: the quoted words 'not to exceed 60 days' are not on line 3")

    def test_an_answered_source_whose_words_run_onto_a_continuation_line_passes_joined_as_a_rows_are(self):
        source = ('- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed\n'
                  '  90 days"\n')
        self.assertPasses(self.check_questions(with_answered(ANSWERED + ROWS + source + ANSWER_NOTE)))

    def test_an_answered_source_not_stored_fails(self):
        source = "- Source: not stored, https://www.ecfr.gov/current/title-42/section-431.221\n"
        self.assertFails(self.check_questions(with_answered(ANSWERED + ROWS + source)), OPEN_QUESTIONS, SOURCE_LINE,
                         "Source: an answered question rests on a stored source")

    def test_rows_in_a_question_that_is_not_answered_fails(self):
        self.assertFails(self.check_questions(questions_with(NOTE, ROWS)), OPEN_QUESTIONS, 16,
                         "Rows is a field of an answered question only")


# The valid question's first Source, line 14, which OpenFormSourceTest replaces.
FIRST_SOURCE = '- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"\n'
FIRST_SOURCE_LINE = 14


class OpenFormSourceTest(CorpusTestCase):
    """Each Source of a question in the open form is checked as a row's is, as an answered question's already was:
    a source not stored in its form, or a path with a manifest entry, not a PDF, a line that exists and the quoted
    words on it, its continuation lines joined as a row's are (decision record 0036, which takes 2.7b-2's call 2).
    Before, only the superseded lines were checked."""

    def test_an_open_questions_source_that_fails_as_a_rows_does_fails_naming_its_line(self):
        path = "docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml"
        cases = (
            (FIRST_SOURCE.replace("431.221.xml", "431.222.xml"),
             "Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.222.xml has no manifest entry"),
            (FIRST_SOURCE.replace(":3 ", ":9 "), "Source: line 9 does not exist in " + path),
            (FIRST_SOURCE.replace("90 days", "60 days"),
             "Source: the quoted words 'not to exceed 60 days' are not on line 3 of " + path),
            ("- Source: " + path + " line 3\n", "is not 'path:line \"words\"'"),
            ("- Source: not stored at https://www.ecfr.gov/current/title-42/section-431.221\n",
             "Source: a source not stored is written 'not stored, <URL>'"),
        )
        for source, words in cases:
            with self.subTest(source=source):
                self.assertFails(run_checker_on(questions_with(FIRST_SOURCE, source)), OPEN_QUESTIONS,
                                 FIRST_SOURCE_LINE, words)

    def test_an_open_questions_source_on_a_pdf_fails(self):
        corpus = with_pdf_extraction()
        corpus.files[OPEN_QUESTIONS] = questions_with(FIRST_SOURCE, '- Source: ' + PDF + ':2 "Some words"\n')
        self.assertFails(run_checker(corpus), OPEN_QUESTIONS, FIRST_SOURCE_LINE,
                         "Source: {} is a PDF, and a PDF is cited by line through its text extraction".format(PDF))

    def test_a_source_not_stored_and_words_run_onto_a_continuation_line_pass(self):
        for source in ("- Source: not stored, https://www.ecfr.gov/current/title-42/section-431.221\n",
                       FIRST_SOURCE.replace("not to exceed 90", "not to exceed\n  90")):
            with self.subTest(source=source):
                self.assertPasses(run_checker_on(questions_with(FIRST_SOURCE, source)))


# A narrowed sentence citing the fixture's stored eCFR section.
NARROWED = ("Narrowed on 2026-12-09 by docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3: the ceiling is 90 "
            "days.")
NARROWED_FORM = ("a narrowed sentence is 'Narrowed on YYYY-MM-DD by <stored source path>:<line>: <what it "
                 "settles>.'")


class NarrowedSentenceTest(CorpusTestCase):
    """The sentence decision record 0022 adds at the end of Why it is open when a stored source answers part of a
    question, `Narrowed on YYYY-MM-DD by <stored source path>:<line>: <what it settles>.`, checked for a day that
    exists and a path in the manifest."""

    def check_questions(self, text: str):
        corpus = Corpus()
        corpus.files[OPEN_QUESTIONS] = text
        return run_checker(corpus)

    def test_a_narrowed_sentence_passes(self):
        self.assertPasses(self.check_questions(why_with(NARROWED)))

    def test_a_narrowed_sentence_whose_date_does_not_exist_fails(self):
        for date in ("2026-02-30", "2026-12-9"):
            with self.subTest(date=date):
                self.assertFails(self.check_questions(why_with(NARROWED.replace("2026-12-09", date))),
                                 OPEN_QUESTIONS, 10, "the narrowed sentence's date {!r} is not".format(date))

    def test_a_narrowed_sentence_whose_path_is_not_in_the_manifest_fails(self):
        path = "docs/domain/sources/ecfr/2026-10-14/42-cfr-431.222.xml"
        self.assertFails(self.check_questions(why_with(NARROWED.replace("431.221.xml", "431.222.xml"))),
                         OPEN_QUESTIONS, 10, "the narrowed sentence's path {} has no manifest entry".format(path))

    def test_a_narrowed_sentence_citing_a_line_that_does_not_exist_fails(self):
        # Decision record 0036, which takes 2.6a's call 3 and 2.9's call 4: the line is checked as a Source's is,
        # and its words, which say what the sentence settles, are not compared.
        path = "docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml"
        for line in ("9", "0"):
            with self.subTest(line=line):
                self.assertFails(self.check_questions(why_with(NARROWED.replace(".xml:3:", ".xml:{}:".format(line)))),
                                 OPEN_QUESTIONS, 10, "the narrowed sentence's source: line {} does not exist in {}, "
                                 "which has 4 lines".format(line, path))

    def test_a_narrowed_sentence_citing_a_pdf_fails(self):
        corpus = with_pdf_extraction()
        corpus.files[OPEN_QUESTIONS] = why_with("Narrowed on 2026-12-09 by {}:2: some words are settled.".format(PDF))
        self.assertFails(run_checker(corpus), OPEN_QUESTIONS, 10, "the narrowed sentence's source: {} is a PDF, and a "
                         "PDF is cited by line through its text extraction".format(PDF))

    def test_a_narrowed_sentence_citing_a_page_line_of_a_pdf_extraction_passes(self):
        corpus = with_pdf_extraction()
        corpus.files[OPEN_QUESTIONS] = why_with("Narrowed on 2026-12-09 by {}:1: page 1 settles it.".format(
            PDF_EXTRACTION))
        self.assertPasses(run_checker(corpus))

    def test_a_sentence_after_the_last_narrowed_sentence_fails(self):
        # Decision record 0036, which takes 2.9's call 4: the narrowed sentences end Why it is open, by the sentence
        # split reading_level.split_sentences makes.
        self.assertFails(self.check_questions(why_with(NARROWED + " The rule says more.")), OPEN_QUESTIONS, 10,
                         "a narrowed sentence ends Why it is open; 'The rule says more.' comes after the last one")

    def test_a_narrowed_sentence_citing_with_an_abbreviation_passes(self):
        # The close-out's third review, A-2: the cut after the last narrowed sentence ends no sentence at a citation
        # abbreviation, such as a month's, Sec. or et al., which the measure's split would end one at.
        for settled in ("CMS's deck of Nov. 18, 2026 on inmates settles it", "how Sec. 435.916(a)(1) reads is settled",
                        "Sept. 3 and Secs. 1 and 2 of 135 Stat. 4 settle it", "Smith et al. and No. 5 settle it",
                        "pp. 4-5 of Ch. 3, pt. 2 and subch. B settle it", "how (Sec. 435.916(a)(1)) reads is settled",
                        "CMS (Nov. 18, 2026) settles it"):
            with self.subTest(settled=settled):
                self.assertPasses(self.check_questions(why_with(NARROWED.replace("the ceiling is 90 days", settled))))

    def test_a_sentence_after_a_narrowed_sentence_citing_with_an_abbreviation_fails(self):
        narrowed = NARROWED.replace("the ceiling is 90 days", "CMS's deck of Nov. 18, 2026 settles it")
        self.assertFails(self.check_questions(why_with(narrowed + " The rule says more.")), OPEN_QUESTIONS, 10,
                         "a narrowed sentence ends Why it is open; 'The rule says more.' comes after the last one")

    def test_two_narrowed_sentences_ending_why_it_is_open_pass(self):
        second = NARROWED.replace("2026-12-09", "2026-12-10").replace("the ceiling is 90 days", "the state sets it")
        self.assertPasses(self.check_questions(why_with(NARROWED + " " + second)))

    def test_a_narrowed_sentence_not_in_its_form_fails(self):
        for bad in ("Narrowed on 2026-12-09 by CMS's bulletin: the ceiling is 90 days.",
                    "Narrowed on 2026-12-09 by docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml: the ceiling."):
            with self.subTest(sentence=bad):
                self.assertFails(self.check_questions(why_with(bad)), OPEN_QUESTIONS, 10, NARROWED_FORM)


# The lines of decision record 0023 in the valid question, from corpus_fixture.py: with a Working answer, and so a
# Plain working answer, Understood lines 18 and 19, Working answer 20, Error direction 21, Next step 22, Note 23;
# with none, an Understood line starts at 16, which UNDERSTOOD_AT gives.
UNDERSTOOD_AT, WORKING_AT, ERROR_AT, NEXT_AT = 16, 20, 21, 22
UNDERSTOOD_FORM = "Understood is 'YYYY-MM-DD, from <event>, <Month> <YYYY>: <what the owner understood CMS to say>'"
WORKING_FORM = "Working answer is 'YYYY-MM-DD: <what HourKeep does, and what that rests on>'"


def understood(value: str) -> str:
    return "- Understood: {}\n".format(value)


def working(value: str) -> str:
    return "- Working answer: {}\n".format(value)


class WorkingAnswerLinesTest(CorpusTestCase):
    """The two kinds of line decision record 0023 lets an open question hold, after its last Source and before its
    Note: one or more `- Understood: YYYY-MM-DD, from <event>, <Month> <YYYY>: <words>` lines, the month spelled out,
    each with no double quotation mark, straight or curly, then `- Working answer: YYYY-MM-DD: <words>` with
    `- Error direction:` one of a row's three words and `- Next step:` after it, each once. An understanding may
    stand alone; a working answer needs both its fields, and neither stands without it. None of the four goes in a
    moved or an answered question. The fixture's topic file restates the working answer, so the skill's cross-check
    passes."""

    def check(self, lines: str, item=WORKING_ANSWER_ITEM):
        return run_checker(with_working_answer(lines, item))

    def test_a_question_with_an_understanding_and_a_working_answer_passes(self):
        self.assertPasses(self.check(WORKING_ANSWER_LINES))

    def test_a_question_with_an_understanding_only_passes(self):
        self.assertPasses(self.check(UNDERSTOOD_LINE, item=None))

    def test_more_than_one_understanding_in_a_run_passes(self):
        second = understood("2026-12-10, from a second synthetic call, December 2026: CMS said the same.")
        self.assertPasses(self.check(UNDERSTOOD_LINE + second + WORKING_ANSWER_LINE + ERROR_DIRECTION_LINE
                                     + NEXT_STEP_LINE))

    def test_a_working_answer_with_no_understanding_passes(self):
        self.assertPasses(self.check(WORKING_ANSWER_LINE + ERROR_DIRECTION_LINE + NEXT_STEP_LINE))

    def test_an_understanding_not_in_its_form_fails(self):
        for bad in ("2026-12-10: CMS said the days are calendar days.", "from a call: CMS said so.",
                    "2026-12-10, a call: CMS said so.", "2026-12-10, from a call", "December 10, 2026, from a call: "
                    "CMS said so."):
            with self.subTest(understood=bad):
                self.assertFails(self.check(understood(bad), item=None), OPEN_QUESTIONS, UNDERSTOOD_AT,
                                 UNDERSTOOD_FORM)

    def test_an_understanding_whose_event_does_not_end_with_its_month_and_year_fails(self):
        for bad in ("2026-12-10, from a synthetic call: one with vendors, November 2026: CMS said so.",
                    "2026-12-10, from a synthetic call with vendors: CMS said so.",
                    "2026-12-10, from a synthetic call with vendors, Nov 2026: CMS said so.",
                    "2026-12-10, from a synthetic call with vendors, November: CMS said so."):
            with self.subTest(understood=bad):
                self.assertFails(self.check(understood(bad), item=None), OPEN_QUESTIONS, UNDERSTOOD_AT,
                                 UNDERSTOOD_FORM)

    def test_an_understanding_whose_date_does_not_exist_fails_naming_the_date(self):
        for date in ("2026-02-30", "2026-13-01"):
            with self.subTest(date=date):
                result = self.check(understood("{}, from a call, November 2026: CMS said so.".format(date)),
                                    item=None)
                self.assertFails(result, OPEN_QUESTIONS, UNDERSTOOD_AT,
                                 "Understood's date {!r} is not a day that exists".format(date))
                self.assertNotIn(UNDERSTOOD_FORM, result.stdout)

    def test_an_understanding_holding_a_double_quotation_mark_fails(self):
        for mark in ('"', "\u201c", "\u201d"):
            with self.subTest(mark=mark):
                line = understood("2026-12-10, from a call, November 2026: CMS said {}calendar days.".format(mark))
                self.assertFails(self.check(line, item=None), OPEN_QUESTIONS, UNDERSTOOD_AT,
                                 "an Understood line holds no quotation mark")

    def test_an_understanding_holding_an_apostrophe_passes(self):
        for mark in ("'", "\u2019"):
            with self.subTest(mark=mark):
                line = understood("2026-12-10, from a call, November 2026: CMS said the court{}s order.".format(mark))
                self.assertPasses(self.check(line, item=None))

    def test_a_working_answer_not_in_its_form_fails(self):
        for bad in ("HourKeep counts calendar days.", "2026-12-10 HourKeep counts calendar days.", "2026-12-10:",
                    "2026-12-10, from a call: HourKeep counts calendar days."):
            with self.subTest(working=bad):
                lines = working(bad) + ERROR_DIRECTION_LINE + NEXT_STEP_LINE
                self.assertFails(self.check(lines, item=None), OPEN_QUESTIONS, 18, WORKING_FORM)

    def test_a_working_answer_whose_date_does_not_exist_fails_naming_the_date(self):
        for date in ("2026-02-30", "2026-13-01"):
            with self.subTest(date=date):
                lines = working("{}: HourKeep counts calendar days.".format(date)) + ERROR_DIRECTION_LINE \
                    + NEXT_STEP_LINE
                result = self.check(lines, item=None)
                self.assertFails(result, OPEN_QUESTIONS, 18,
                                 "Working answer's date {!r} is not a day that exists".format(date))
                self.assertNotIn(WORKING_FORM, result.stdout)

    def test_a_working_answer_lacking_its_error_direction_or_next_step_fails_at_the_working_answer(self):
        for lines, name in ((UNDERSTOOD_LINE + WORKING_ANSWER_LINE + NEXT_STEP_LINE, "an Error direction"),
                            (UNDERSTOOD_LINE + WORKING_ANSWER_LINE + ERROR_DIRECTION_LINE, "a Next step"),
                            (UNDERSTOOD_LINE + WORKING_ANSWER_LINE + "- Error direction:\n" + NEXT_STEP_LINE,
                             "an Error direction")):
            with self.subTest(lacking=name):
                self.assertFails(self.check(lines), OPEN_QUESTIONS, WORKING_AT,
                                 "a Working answer needs {} after it".format(name))

    def test_an_error_direction_not_one_of_the_three_words_fails(self):
        for bad in ("unclear", "Dangerous", "dangerous; burdensome"):
            with self.subTest(direction=bad):
                lines = WORKING_ANSWER_LINES.replace(ERROR_DIRECTION_LINE, "- Error direction: {}\n".format(bad))
                self.assertFails(self.check(lines), OPEN_QUESTIONS, ERROR_AT,
                                 "Error direction {!r} is not one of dangerous, burdensome, neither".format(bad))

    def test_an_error_direction_or_next_step_with_no_working_answer_fails(self):
        for lines, line, name in ((UNDERSTOOD_LINE + ERROR_DIRECTION_LINE + NEXT_STEP_LINE, 18, "Error direction"),
                                  (UNDERSTOOD_LINE + NEXT_STEP_LINE, 18, "Next step"),
                                  (ERROR_DIRECTION_LINE, 16, "Error direction")):
            with self.subTest(lines=lines):
                self.assertFails(self.check(lines, item=None), OPEN_QUESTIONS, line,
                                 "{} needs a Working answer before it".format(name))

    def test_a_line_out_of_its_place_fails_naming_the_line(self):
        source = SOURCES.split("\n", 1)[1]
        cases = (
            (WORKING_ANSWER_LINE + UNDERSTOOD_LINE + ERROR_DIRECTION_LINE + NEXT_STEP_LINE, 19, "Understood"),
            (UNDERSTOOD_LINE + WORKING_ANSWER_LINE + NEXT_STEP_LINE + ERROR_DIRECTION_LINE, 22, "Error direction"),
            (ERROR_DIRECTION_LINE + WORKING_ANSWER_LINE + NEXT_STEP_LINE, 19, "Working answer"),
        )
        for lines, line, name in cases:
            with self.subTest(name=name):
                self.assertFails(self.check(lines), OPEN_QUESTIONS, line, "{} is out of order".format(name))
        # Before the last Source, the Source is out of order; after the Note, the line is.
        text = questions_with(source, UNDERSTOOD_LINE + source)
        self.assertFails(run_checker_on(text), OPEN_QUESTIONS, 17, "Source is out of order")
        text = questions_with(NOTE, NOTE + UNDERSTOOD_LINE)
        self.assertFails(run_checker_on(text), OPEN_QUESTIONS, 17, "Understood is out of order")

    def test_a_working_answer_error_direction_or_next_step_given_twice_fails(self):
        for lines, line, name in (
                (WORKING_ANSWER_LINE + WORKING_ANSWER_LINE + ERROR_DIRECTION_LINE + NEXT_STEP_LINE, 19,
                 "Working answer"),
                (WORKING_ANSWER_LINE + ERROR_DIRECTION_LINE + ERROR_DIRECTION_LINE + NEXT_STEP_LINE, 20,
                 "Error direction"),
                (WORKING_ANSWER_LINE + ERROR_DIRECTION_LINE + NEXT_STEP_LINE + NEXT_STEP_LINE, 21, "Next step")):
            with self.subTest(name=name):
                self.assertFails(self.check(lines), OPEN_QUESTIONS, line,
                                 "{} appears more than once in {!r}".format(name, OPEN_TITLE))

    def test_an_empty_understanding_fails(self):
        self.assertFails(self.check("- Understood:\n", item=None), OPEN_QUESTIONS, UNDERSTOOD_AT,
                         "Understood is empty, which counts as missing")

    def test_an_empty_working_answer_or_next_step_fails(self):
        for lines, line, name in (("- Working answer:\n" + ERROR_DIRECTION_LINE + NEXT_STEP_LINE, 18, "Working answer"),
                                  (WORKING_ANSWER_LINE + ERROR_DIRECTION_LINE + "- Next step:\n", 20, "Next step")):
            with self.subTest(name=name):
                self.assertFails(self.check(lines, item=None), OPEN_QUESTIONS, line,
                                 "{} is empty, which counts as missing".format(name))

    def test_any_of_the_four_in_a_moved_or_an_answered_question_fails(self):
        for field in (UNDERSTOOD_LINE, WORKING_ANSWER_LINE, ERROR_DIRECTION_LINE, NEXT_STEP_LINE):
            name = field[2:field.index(":")]
            with self.subTest(field=name, form="moved"):
                self.assertFails(run_checker_on(with_moved(MOVED + field)), OPEN_QUESTIONS, MOVED_LINE + 1,
                                 "a moved question holds no field but Moved; {} is in".format(name))
            with self.subTest(field=name, form="answered"):
                self.assertFails(run_checker_on(with_answered(ANSWERED + ROWS + STORED_SOURCE + field)),
                                 OPEN_QUESTIONS, ANSWER_NOTE_LINE, "{}; {} is in {!r}".format(
                                     NOT_ANSWERED_FIELD, name, ANSWERED_TITLE))


def run_checker_on(text: str):
    """The checker's result on the valid corpus with `text` as its open questions."""
    corpus = Corpus()
    corpus.files[OPEN_QUESTIONS] = text
    return run_checker(corpus)


if __name__ == "__main__":
    unittest.main()
