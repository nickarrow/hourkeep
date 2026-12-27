"""Tests of the words the corpus quotes outside a Source, as the Formats section of
docs/epics/0001-policy-corpus/design.md says under "The checker" (decision record 0036, which takes 2.3a's and 2.4's
offers, 2.5a's call 3, 2.5b's call 2, 2.7b-1's call 5, 2.7b-2's call 2 and 2.9's call 6). NoteQuoteTest covers a row's
Note and QuestionQuoteTest an open question's fields other than Source: each `path:line "words"` in them whose path
has a manifest entry has its words on that line, a PDF failing as a Source's does, and a quote inside a dated mark,
which is history, is passed over. QuotedTitleTest covers each title quoted after "open question" or "open questions",
in straight or curly double quotes, in the extract, the open questions, SKILL.md, the watch list and the topic files,
which must be the ### heading of a question in the open questions. The fixture is corpus_fixture.py's valid corpus.
"""

from __future__ import annotations

import unittest

from corpus_fixture import (
    EXTRACT, EXTRACT_TEXT, OPEN_QUESTIONS, OPEN_QUESTIONS_TEXT, OPEN_TITLE, PDF, PDF_EXTRACTION, SKILL, SKILL_TEXT,
    TOPIC, TOPIC_TEXT, WATCH_LIST, WATCH_LIST_TEXT, Corpus, CorpusTestCase, extract_with, run_checker, skill_with,
    topic_with, with_pdf_extraction,
)

ECFR = "docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml"
GOOD = ECFR + ':3 "not to exceed 90 days"'
NOTE = "- Note: Synthetic fixture row.\n"
NOTE_LINE = EXTRACT_TEXT.split("\n").index(NOTE.rstrip("\n")) + 1
QUESTION_NOTE = "- Note: Synthetic question.\n"
QUESTION_NOTE_LINE = 16  # as corpus_fixture.py gives it
WHY_END = "calendar days for one period and not for the other.\n"
WHY_LINE = 10


def note_saying(words: str) -> str:
    """The valid extract, its first row's Note followed by `words`."""
    return extract_with(NOTE, "- Note: Synthetic fixture row. {}\n".format(words))


def question_note_saying(words: str) -> str:
    """The valid open questions, their question's Note followed by `words`."""
    return OPEN_QUESTIONS_TEXT.replace(QUESTION_NOTE, "- Note: Synthetic question. {}\n".format(words), 1)


def checked(extract: str = EXTRACT_TEXT, questions: str = OPEN_QUESTIONS_TEXT, corpus: Corpus = None):
    corpus = corpus if corpus is not None else Corpus()
    corpus.files[EXTRACT] = extract
    corpus.files[OPEN_QUESTIONS] = questions
    return run_checker(corpus)


class NoteQuoteTest(CorpusTestCase):
    def test_a_note_quoting_words_on_their_line_passes(self):
        for words in ("It says " + GOOD + ".", "It says " + ECFR + ':3 "not to\n  exceed 90 days".'):
            with self.subTest(words=words):
                self.assertPasses(checked(note_saying(words)))

    def test_a_note_quoting_words_not_on_their_line_or_a_line_that_does_not_exist_fails_at_the_note(self):
        cases = ((GOOD.replace("90 days", "60 days"),
                  "Note: the quoted words 'not to exceed 60 days' are not on line 3 of " + ECFR),
                 (GOOD.replace(":3 ", ":9 "), "Note: line 9 does not exist in {}, which has 4 lines".format(ECFR)))
        for quote, words in cases:
            with self.subTest(quote=quote):
                self.assertFails(checked(note_saying("It says " + quote + ".")), EXTRACT, NOTE_LINE, words)

    def test_a_note_quoting_a_pdf_fails_and_a_page_line_of_its_extraction_passes(self):
        corpus = with_pdf_extraction()
        self.assertFails(checked(note_saying("It says " + PDF + ':2 "Some words".'), corpus=corpus), EXTRACT,
                         NOTE_LINE, "Note: {} is a PDF, and a PDF is cited by line through its text extraction".format(
                             PDF))
        corpus = with_pdf_extraction()
        self.assertPasses(checked(note_saying("It is on " + PDF_EXTRACTION + ':1 "[[page 1]]".'), corpus=corpus))

    def test_a_quote_whose_path_has_no_manifest_entry_is_passed_over(self):
        self.assertPasses(checked(note_saying(
            'The analysis says docs/domain/cms-2454-ifc/rule-extract.md:1 "words it does not hold".')))

    def test_a_quote_inside_a_dated_mark_or_a_corrected_field_is_passed_over(self):
        old = GOOD.replace(":3 ", ":9 ")
        for words in ("It says " + GOOD + ". (Corrected 2026-12-01: said " + old + "; the line moved.)",
                      "It says " + GOOD + ". (Added 2026-12-01; read in " + old + " (then).)"):
            with self.subTest(words=words):
                self.assertPasses(checked(note_saying(words)))
        corrected = "- Corrected: 2026-12-01: quoted {}; the line moved\n".format(old)
        self.assertPasses(checked(extract_with(NOTE, corrected + NOTE)))

    def test_a_quote_inside_a_dated_mark_with_a_comma_after_its_date_is_passed_over(self):
        # The close-out's third review, A-5: the corpus writes "(Added YYYY-MM-DD, <what>; ...)" too.
        old = GOOD.replace(":3 ", ":9 ")
        self.assertPasses(checked(note_saying("It says " + GOOD + ". (Added 2026-12-01, the words on the line; read in "
                                              + old + ".)")))

    def test_a_quote_after_a_dated_mark_closes_is_checked(self):
        words = "(Added 2026-12-01; decision record 0036.) It says " + GOOD.replace("90 days", "60 days") + "."
        self.assertFails(checked(note_saying(words)), EXTRACT, NOTE_LINE, "Note: the quoted words 'not to exceed 60 "
                         "days' are not on line 3")


    def test_a_note_quote_on_a_continuation_line_fails_at_the_line_it_starts_on(self):
        # The close-out's third review, A-6: the line the quote starts on, not the Note's first line.
        bad = GOOD.replace("90 days", "60 days")
        self.assertFails(checked(note_saying("It says\n  " + bad + ".")), EXTRACT, NOTE_LINE + 1,
                         "Note: the quoted words 'not to exceed 60 days' are not on line 3")


class QuestionQuoteTest(CorpusTestCase):
    def test_a_question_field_quoting_words_on_their_line_passes(self):
        self.assertPasses(checked(questions=question_note_saying("It says " + GOOD + ".")))

    def test_a_question_field_quoting_words_not_on_their_line_fails_naming_the_field(self):
        bad = GOOD.replace("90 days", "60 days")
        self.assertFails(checked(questions=question_note_saying("It says " + bad + ".")), OPEN_QUESTIONS,
                         QUESTION_NOTE_LINE, "Note: the quoted words 'not to exceed 60 days' are not on line 3")
        # The quote stands on Why it is open's second line, where it is reported (the close-out's third review, A-6).
        why = OPEN_QUESTIONS_TEXT.replace(WHY_END, WHY_END[:-1] + " It says " + bad + ".\n", 1)
        self.assertFails(checked(questions=why), OPEN_QUESTIONS, WHY_LINE + 1,
                         "Why it is open: the quoted words 'not to exceed 60 days' are not on line 3")

    def test_a_question_quote_inside_a_dated_mark_is_passed_over(self):
        words = "(Withdrawn 2026-12-01: the working answer cited " + GOOD.replace(":3 ", ":9 ") + "; withdrawn.)"
        self.assertPasses(checked(questions=question_note_saying(words)))


WRONG = "Are the 30 days business days?"


def not_a_heading(title: str) -> str:
    return ("quotes {!r} as the title of an open question, and no question in docs/domain/open-questions.md has that "
            "### heading".format(title))


class QuotedTitleTest(CorpusTestCase):
    def test_a_title_quoted_after_open_question_that_is_a_questions_heading_passes(self):
        for words in ('It waits on the open question "{}".'.format(OPEN_TITLE),
                      'It waits on the Open question \u201c{}\u201d.'.format(OPEN_TITLE),
                      'It waits on the open questions "{}," and more.'.format(OPEN_TITLE),
                      'It waits on the open question titled "Are the 30 days\n  calendar days?".'):
            with self.subTest(words=words):
                self.assertPasses(checked(note_saying(words)))

    def test_a_title_quoted_after_open_question_that_is_no_questions_heading_fails_at_its_field(self):
        for words in ('It waits on the open question "{}".'.format(WRONG),
                      'It waits on the open question \u201c{}\u201d.'.format(WRONG),
                      'It waits on the open questions, "{}".'.format(WRONG)):
            with self.subTest(words=words):
                self.assertFails(checked(note_saying(words)), EXTRACT, NOTE_LINE, "Note: " + not_a_heading(WRONG))
        self.assertFails(checked(questions=question_note_saying('See the open question "{}".'.format(WRONG))),
                         OPEN_QUESTIONS, QUESTION_NOTE_LINE, "Note: " + not_a_heading(WRONG))

    def test_a_title_quoted_on_a_continuation_line_of_a_field_fails_at_the_line_it_starts_on(self):
        # The close-out's third review, A-6: the line its "open question" is on, not the field's first line.
        self.assertFails(checked(note_saying('It waits on\n  the open question "{}".'.format(WRONG))), EXTRACT,
                         NOTE_LINE + 1, "Note: " + not_a_heading(WRONG))
        why = OPEN_QUESTIONS_TEXT.replace(WHY_END, WHY_END[:-1] + ' See the open question "{}".\n'.format(WRONG), 1)
        self.assertFails(checked(questions=why), OPEN_QUESTIONS, WHY_LINE + 1,
                         "Why it is open: " + not_a_heading(WRONG))

    def test_a_title_quoted_in_the_skills_files_that_is_no_questions_heading_fails_at_its_line(self):
        sentence = ' See the open question "{}".'.format(WRONG)
        skill_line = "The regulation wins over a state agency page."
        topic_line = "The row in the extract wins wherever the two differ."
        watch_line = "The skill's watch list."
        cases = (
            (SKILL, skill_with(skill_line, skill_line + sentence), SKILL_TEXT.split("\n").index(skill_line) + 1),
            (TOPIC, topic_with(topic_line, topic_line + sentence), TOPIC_TEXT.split("\n").index(topic_line) + 1),
            (WATCH_LIST, WATCH_LIST_TEXT.replace(watch_line, watch_line + sentence, 1),
             WATCH_LIST_TEXT.split("\n").index(watch_line) + 1),
        )
        for path, text, line in cases:
            with self.subTest(path=path):
                corpus = Corpus()
                corpus.files[path] = text
                self.assertFails(run_checker(corpus), path, line, not_a_heading(WRONG))

    def test_a_title_broken_across_lines_of_a_topic_file_is_read_joined(self):
        topic_line = "The row in the extract wins wherever the two differ."
        corpus = Corpus()
        corpus.files[TOPIC] = topic_with(topic_line, topic_line + ' See the open question "Are the 30\ndays '
                                         'business days?".')
        self.assertFails(run_checker(corpus), TOPIC, 3, not_a_heading(WRONG))
        corpus.files[TOPIC] = topic_with(topic_line, topic_line + ' See the open question "Are the 30\ndays '
                                         'calendar days?".')
        self.assertPasses(run_checker(corpus))

    def test_a_title_quoted_inside_a_dated_mark_or_a_corrected_field_is_passed_over(self):
        mark = '(Corrected 2026-12-01: said "the open question "{}""; renamed.)'.format(WRONG)
        self.assertPasses(checked(note_saying("It waits on an open question. " + mark)))
        corrected = '- Corrected: 2026-12-01: named the open question "{}"; renamed\n'.format(WRONG)
        self.assertPasses(checked(extract_with(NOTE, corrected + NOTE)))

    def test_an_answered_questions_title_counts_as_a_heading(self):
        answered = ("\n### Is the time to ask for a hearing at most 90 days?\n\n- Answered: 2026-12-09\n"
                    "- Rows: hearing-request-period\n- Source: " + GOOD + "\n")
        words = 'It was the open question "Is the time to ask for a hearing at most 90 days?".'
        self.assertPasses(checked(note_saying(words), OPEN_QUESTIONS_TEXT + answered))


if __name__ == "__main__":
    unittest.main()
