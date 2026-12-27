"""Tests that the open questions and the rows name each other, as the Formats section of
docs/epics/0001-policy-corpus/design.md says under "The checker": every word in a question's Raised shaped like an
identifier names a row, and every row whose Rule or Note says "open question" is named in some question's Raised, so
a question deleted while its rows still wait on it fails. Full review 2026-10-29, mechanism note 3. Every word in an
answered question's Rows shaped like an identifier names a row too, as decision record 0022 sets out, and Rows is
`none` or row identifiers separated by commas, "and" or semicolons, each naming a row, as decision record 0036 adds.
The fixture is corpus_fixture.py's valid corpus, whose one question raises both rows.
"""

from __future__ import annotations

import unittest

from corpus_fixture import (
    EXTRACT, EXTRACT_TEXT, OPEN_QUESTIONS, OPEN_QUESTIONS_TEXT, Corpus, CorpusTestCase, extract_with, run_checker,
)

RAISED_LINE = 13  # the valid question's Raised line, as corpus_fixture.py gives it
RAISED = "- Raised: 2026-10-17, by rows notice-response-period and hearing-request-period\n"
FIRST_ROW_LINE = EXTRACT_TEXT.split("\n").index("### hearing-request-period") + 1
SECOND_ROW_LINE = EXTRACT_TEXT.split("\n").index("### notice-response-period") + 1
NO_QUESTIONS = "# Open questions\n\nQuestions only CMS, a state or a policy person can answer.\n"


def questions_with(old: str, new: str) -> str:
    if old not in OPEN_QUESTIONS_TEXT:
        raise AssertionError("fixture text not found: " + repr(old))
    return OPEN_QUESTIONS_TEXT.replace(old, new, 1)


def raising_first_row() -> Corpus:
    """The valid corpus with the first row's Note saying it waits on an open question, which the valid question's
    Raised already names."""
    corpus = Corpus()
    corpus.files[EXTRACT] = extract_with("- Note: Synthetic fixture row.\n",
                                         "- Note: Synthetic fixture row. Whether the time differs by state is an "
                                         "open question.\n")
    return corpus


class RaisedNamesRowsTest(CorpusTestCase):
    def test_a_raised_word_shaped_like_an_identifier_that_names_no_row_fails_at_its_line(self):
        corpus = Corpus()
        corpus.files[OPEN_QUESTIONS] = questions_with(
            RAISED, "- Raised: 2026-10-17, by rows notice-response-period and hearing-request-perod\n")
        self.assertFails(run_checker(corpus), OPEN_QUESTIONS, RAISED_LINE, "hearing-request-perod names no row")

    def test_a_date_a_finding_a_number_with_a_hyphen_and_plain_words_in_raised_are_not_taken_for_identifiers(self):
        corpus = Corpus()
        corpus.files[OPEN_QUESTIONS] = questions_with(
            RAISED, "- Raised: 2026-10-17, by rows notice-response-period and hearing-request-period, as ledger "
                    "L1-4 found\n  of the 12-month limit in 1:26-cv-12962\n")
        self.assertPasses(run_checker(corpus))

    def test_a_hyphenated_word_starting_with_a_letter_is_taken_for_an_identifier(self):
        corpus = Corpus()
        corpus.files[OPEN_QUESTIONS] = questions_with(
            RAISED, "- Raised: 2026-10-17, by rows notice-response-period and hearing-request-period, on "
                    "self-attestation\n")
        self.assertFails(run_checker(corpus), OPEN_QUESTIONS, RAISED_LINE, "self-attestation names no row")


class RowsWaitingOnAQuestionTest(CorpusTestCase):
    def test_a_row_saying_open_question_that_a_question_raises_passes(self):
        self.assertPasses(run_checker(raising_first_row()))

    def test_deleting_the_question_such_a_row_waits_on_fails_at_the_row(self):
        corpus = raising_first_row()
        corpus.files[OPEN_QUESTIONS] = NO_QUESTIONS
        self.assertFails(run_checker(corpus), EXTRACT, FIRST_ROW_LINE,
                         "hearing-request-period says open question, and no open question's Raised names it")

    def test_a_row_saying_open_question_in_its_rule_counts_too(self):
        corpus = Corpus()
        corpus.files[EXTRACT] = extract_with(
            "- Rule: A person has 30 calendar days to respond to a notice of noncompliance.\n",
            "- Rule: A person has 30 calendar days to respond to a notice of noncompliance. What they count from is "
            "an Open question.\n")
        corpus.files[OPEN_QUESTIONS] = questions_with(
            RAISED, "- Raised: 2026-10-17, by row hearing-request-period\n")
        self.assertFails(run_checker(corpus), EXTRACT, SECOND_ROW_LINE,
                         "notice-response-period says open question, and no open question's Raised names it")

    def test_a_missing_open_questions_file_is_reported_once_and_not_at_each_row(self):
        corpus = raising_first_row()
        corpus.files[OPEN_QUESTIONS] = None
        result = run_checker(corpus)
        self.assertFails(result, OPEN_QUESTIONS, 0, "the open questions are missing")
        self.assertNotIn("says open question", result.stdout)


# A question a stored source answers, after the valid one, as decision record 0022 sets out: its Rows line is 21.
ANSWERED_ROWS_LINE = 21


def with_answered(rows: str) -> str:
    """The valid open questions with an answered question after the one they hold, its Rows value being `rows`."""
    return (OPEN_QUESTIONS_TEXT + "\n### Is the time to ask for a hearing at most 90 days?\n\n- Answered: 2026-12-09\n"
            "- Rows: " + rows + "\n"
            '- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"\n')


class AnsweredRowsTest(CorpusTestCase):
    """An answered question's Rows is read as Raised is for words shaped like an identifier, each of which must name
    a row. Rows does not stand in for Raised: a row saying "open question" is still named in some question's Raised,
    which decision record 0022 does not ask Rows to do."""

    def test_rows_naming_rows_that_exist_or_none_pass(self):
        for rows in ("hearing-request-period", "hearing-request-period, notice-response-period", "none"):
            with self.subTest(rows=rows):
                corpus = Corpus()
                corpus.files[OPEN_QUESTIONS] = with_answered(rows)
                self.assertPasses(run_checker(corpus))

    def test_a_rows_word_shaped_like_an_identifier_that_names_no_row_fails_at_its_line(self):
        corpus = Corpus()
        corpus.files[OPEN_QUESTIONS] = with_answered("hearing-request-period, notice-responce-period")
        self.assertFails(run_checker(corpus), OPEN_QUESTIONS, ANSWERED_ROWS_LINE,
                         "Rows: notice-responce-period names no row")

    def test_rows_listing_identifiers_with_commas_and_or_semicolons_pass(self):
        for rows in ("hearing-request-period and notice-response-period",
                     "hearing-request-period, and notice-response-period",
                     "hearing-request-period; notice-response-period"):
            with self.subTest(rows=rows):
                corpus = Corpus()
                corpus.files[OPEN_QUESTIONS] = with_answered(rows)
                self.assertPasses(run_checker(corpus))

    def test_rows_listing_identifiers_with_a_semicolon_and_and_pass(self):
        # The close-out's third review, A-3: "; and " separates identifiers too, as the Formats' "separated by
        # commas, and or semicolons" allows; an identifier of one word after it is still read as one.
        corpus = Corpus()
        corpus.files[OPEN_QUESTIONS] = with_answered("hearing-request-period; and notice-response-period")
        self.assertPasses(run_checker(corpus))
        corpus = Corpus()
        corpus.files[OPEN_QUESTIONS] = with_answered("hearing-request-period; and timing")
        self.assertFails(run_checker(corpus), OPEN_QUESTIONS, ANSWERED_ROWS_LINE, "Rows: timing names no row")

    def test_rows_holding_anything_but_identifiers_or_none_fails_at_its_line(self):
        # Formats: Rows is none or row identifiers separated by commas, "and" or semicolons (decision record 0036,
        # which takes 2.9's call 5). Before, only the words shaped like an identifier were read.
        for rows in ("hearing-request-period (changed)", "none, hearing-request-period", "hearing-request-period.",
                     "the row hearing-request-period", "None"):
            with self.subTest(rows=rows):
                corpus = Corpus()
                corpus.files[OPEN_QUESTIONS] = with_answered(rows)
                self.assertFails(run_checker(corpus), OPEN_QUESTIONS, ANSWERED_ROWS_LINE,
                                 "Rows is 'none' or row identifiers separated by commas, 'and' or semicolons; {!r} "
                                 "is not".format(rows))

    def test_a_rows_identifier_of_one_word_that_names_no_row_fails(self):
        corpus = Corpus()
        corpus.files[OPEN_QUESTIONS] = with_answered("hearing-request-period and timing")
        self.assertFails(run_checker(corpus), OPEN_QUESTIONS, ANSWERED_ROWS_LINE, "Rows: timing names no row")

    def test_a_row_saying_open_question_named_only_in_rows_still_fails(self):
        corpus = raising_first_row()
        corpus.files[OPEN_QUESTIONS] = with_answered("hearing-request-period").replace(
            RAISED, "- Raised: 2026-10-17, by row notice-response-period\n")
        self.assertFails(run_checker(corpus), EXTRACT, FIRST_ROW_LINE,
                         "hearing-request-period says open question, and no open question's Raised names it")


if __name__ == "__main__":
    unittest.main()
