"""Tests of the reading level measure, scripts/corpus_check/reading_level.py, which decision record 0028 sets: the
Flesch-Kincaid grade as the readability pilot of 2026-12-15 counted it. The texts below are the plain questions,
summaries and plain working answers of the 8 questions that pilot wrote, with the orchestrator's corrections,
copied as text so that no test reads the pilot's scratch files. Each expected figure is what the pilot's
own functions gave for that text on 2026-12-16; the module moved those functions into the checker and must change
none of them."""

from __future__ import annotations

import importlib
import sys
import unittest
from typing import NamedTuple, Optional

from corpus_fixture import CHECKER


def load_reading_level():
    """The checker's module for the reading level measure, scripts/corpus_check/reading_level.py."""
    if str(CHECKER.parent) not in sys.path:
        sys.path.insert(0, str(CHECKER.parent))
    return importlib.import_module("corpus_check.reading_level")


class Piloted(NamedTuple):
    """One piloted question's three plain texts and the figures expected of each: a plain question's grade and words,
    and a summary's or plain working answer's grade and sentences."""
    name: str
    plain_question: str
    plain_question_grade: float
    plain_question_words: int
    summary: str
    summary_grade: float
    summary_sentences: int
    plain_working_answer: Optional[str]
    plain_working_answer_grade: Optional[float]
    plain_working_answer_sentences: Optional[int]


PILOTED = (
    Piloted(
        'the 5 days',
        # The question at line 56 of docs/domain/open-questions.md on main at 3695de3.
        'Do the 5 days until a notice of noncompliance or of action counts as received mean calendar days?',
        10.4, 18,
        'A notice of noncompliance says a state could not verify that a person met the work requirement. It counts '
        'as received 5 days after its date, unless the person shows it did not reach them in that time. A notice of '
        "action, a letter about an action on a person's case, counts as received the same way. Neither rule says "
        'whether those are calendar days, and the answer can move when the 30 days to answer begin. In some cases '
        'it can also move the 10 days in which a hearing request restores coverage, and CMS could settle it.',
        10.2, 5,
        "HourKeep's cross-check counts the 5 days as calendar days, as the rule counts the 30, which gives the "
        "earlier date. The date printed on the letter still comes first. This answer is HourKeep's own, not "
        'published by CMS, and gives way when CMS or another source publishes an answer.',
        8.1, 3,
    ),
    Piloted(
        'day 1',
        # The question at line 81 of docs/domain/open-questions.md on main at 3695de3.
        'Do the 30 calendar days to answer a notice of noncompliance start on the day it counts as received, or the '
        'next day?',
        10.3, 23,
        'A notice of noncompliance says a state could not verify that a person met the work requirement. The person '
        'has 30 calendar days to answer it, starting on the day it counts as received. That day is 5 days after the '
        "letter's date, unless the person shows it did not reach them in that time. The rules do not say whether "
        "that day is day 1 of the 30. So the last day is 34 or 35 days after the letter's date, and CMS could "
        'settle which.',
        7.2, 5,
        "HourKeep's cross-check takes the day the notice counts as received as day 1, and the 5 days as calendar "
        "days. That puts the last day 34 days after the letter's date, but the deadline printed on the letter still "
        "comes first. This answer is HourKeep's own, not published by CMS, and gives way when CMS or another source "
        'publishes an answer.',
        9.6, 3,
    ),
    Piloted(
        'the notice of action',
        # The question at line 135 of docs/domain/open-questions.md on main at 3695de3.
        'Is a notice of noncompliance also a notice of action, the kind of notice that must explain the right to a '
        'hearing?',
        11.8, 22,
        'A notice of noncompliance says a state could not verify that a person met the work requirement. Nothing '
        "HourKeep has read says whether it is also a notice of action, a letter about an action on a person's case. "
        'If it is, it must explain the right to a fair hearing. The time to ask for one, at most 90 days, would '
        'also run from the day it is mailed. CMS could settle it, and so might the rule that defines an action, '
        'which HourKeep has not stored or read.',
        8.1, 5,
        'HourKeep treats a notice of noncompliance as a request to answer, and shows any date it gives to ask for a '
        'hearing. To HourKeep, the time to ask for a hearing starts with the later notice that denies or ends '
        "coverage. This answer is HourKeep's own, not published by CMS, and gives way when CMS or another source "
        'publishes an answer.',
        10.5, 3,
    ),
    Piloted(
        'the vacatur',
        # The question at line 499 of docs/domain/open-questions.md on main at 3695de3.
        "Does CMS apply the court's ruling striking the medically frail impairment words in states that did not "
        'sue?',
        9.1, 18,
        'People who are medically frail are excluded from the work requirement. In October 2026 a federal court set '
        'aside the words that also require their condition to significantly impair their ability to comply. The '
        "order names no state, and the court's bar on CMS using those words covers only the states that sued, "
        "including Colorado. CMS's published letter says only that a state using its hold harmless period need not "
        'put that part in place. Elsewhere, CMS or a court could settle whether a person with a listed condition '
        'must also show that impairment.',
        11.7, 5,
        'HourKeep treats the words the court set aside as gone in every state. Where a state that did not sue uses '
        "the hold harmless period, HourKeep also gives the letter's words on that part. This answer is HourKeep's "
        'own, not published by CMS, and gives way when CMS or another source publishes an answer.',
        9.1, 3,
    ),
    Piloted(
        "whether CMS publishes the states' choices",
        # The question at line 211 of docs/domain/open-questions.md on main at 3695de3.
        'Does CMS publish which states chose the hold harmless period, and where can a person learn their own '
        "state's choice?",
        9.3, 20,
        "Under a CMS letter, a state may ask for the hold harmless period, and needs CMS's approval to use it. In "
        'that period the state may suspend denials and disenrollments, meaning loss of coverage, for the work '
        "requirement. The letter does not say that anyone publishes the request, the state's notice to CMS, the "
        'approval or the length approved. An outside tracker lists only states seeking the period, so a person may '
        "find nothing published on whether their state uses it. CMS could settle this, or for Colorado, the state's "
        'Medicaid agency.',
        10.8, 5,
        "HourKeep says it does not know whether a person's state uses the period, or until when. That changes once "
        "the state or CMS publishes CMS's approval, but not for a list of states seeking the period. This answer is "
        "HourKeep's own, not published by CMS, and gives way when CMS or another source publishes an answer.",
        9.4, 3,
    ),
    Piloted(
        'which governs during the period',
        # The question at line 1390 of docs/domain/open-questions.md on main at 3695de3.
        "In a state's hold harmless period, which governs a person who has not shown compliance: the rule, or the "
        "suspension CMS's letter allows?",
        11.3, 23,
        'From January 1, 2027 the federal rule makes the work requirement a condition of eligibility, unless CMS '
        'grants the state an exemption. A person who after 30 days has not shown they meet it, and qualifies no '
        "other way, is denied or loses coverage. CMS's later letter says a state that elects its hold harmless "
        'period may suspend those denials and disenrollments. Nothing HourKeep holds says how the two fit, though '
        'they agree for applications and renewals after the period. The answer decides whether such a person keeps '
        'coverage while the period lasts, and CMS could settle it.',
        11.4, 5,
        None,
        None, None,
    ),
    Piloted(
        'the notice during the period',
        # The question at line 1468 of docs/domain/open-questions.md on main at 3695de3.
        'Does a state using the hold harmless period send the notice of noncompliance and give its 30 days to '
        'answer it?',
        10.6, 21,
        'The hold harmless period lets a state suspend denials and disenrollments, meaning loss of coverage, for '
        'the work requirement. Such a state must still assess every relevant application and renewal, to see if '
        "people meet the requirement or are excluded. CMS's letter names the rule's steps for noncompliance only "
        'for applications and renewals after the period ends. It does not say whether a notice of noncompliance, a '
        'letter giving 30 days to answer, goes out during the period. CMS could settle whether a person in such a '
        'state gets a letter with a deadline while the period lasts.',
        11.9, 5,
        'HourKeep treats a notice of noncompliance sent during the period as one to answer, as for any other '
        'notice. It shows the printed deadline first, with its own count of the 30 days as a cross-check. This '
        "answer is HourKeep's own, not published by CMS, and gives way when CMS or another source publishes an "
        'answer.',
        9.6, 3,
    ),
    Piloted(
        'how long a suspended person stays enrolled',
        # The question at line 1517 of docs/domain/open-questions.md on main at 3695de3.
        'How long does a person stay enrolled if a state suspends their denial or loss of coverage in the hold '
        'harmless period?',
        10.7, 22,
        'A state may use the hold harmless period until June 30, 2027 at the latest. In it, the state may suspend a '
        "denial, or a disenrollment, which ends a person's coverage, for the work requirement. No source HourKeep "
        "holds says when a suspended case is taken up again. That could be when the period ends, at the person's "
        'next renewal, or at another time. This decides how long the person keeps coverage, and CMS could settle '
        "it, though each case is the state agency's to decide.",
        9.4, 5,
        "Where a state suspended a person's disenrollment in the period, HourKeep says the state reviews them again "
        'at their following renewal. It does not say the state will not check sooner, and says nothing of an '
        "applicant whose denial was suspended. This answer is HourKeep's own, not published by CMS, and gives way "
        'when CMS or another source publishes an answer.',
        11.3, 3,
    ),

)


def texts():
    """Every piloted text, 8 plain questions, 8 summaries and 7 plain working answers, each with a label."""
    found = []
    for piloted in PILOTED:
        found.append((piloted.name + ", plain question", piloted.plain_question))
        found.append((piloted.name + ", summary", piloted.summary))
        if piloted.plain_working_answer is not None:
            found.append((piloted.name + ", plain working answer", piloted.plain_working_answer))
    return found


class PilotedTextsTest(unittest.TestCase):
    """The pilot's figures for the 8 piloted questions, which the move into the checker must leave as they were."""

    def setUp(self):
        self.reading_level = load_reading_level()

    def test_there_are_23_texts(self):
        self.assertEqual(len(PILOTED), 8)
        self.assertEqual(len(texts()), 23)

    def test_each_plain_question_has_the_pilots_grade_and_words(self):
        for piloted in PILOTED:
            with self.subTest(piloted.name):
                self.assertEqual(self.reading_level.grade(piloted.plain_question), piloted.plain_question_grade)
                self.assertEqual(len(self.reading_level.words(piloted.plain_question)), piloted.plain_question_words)

    def test_each_summary_has_the_pilots_grade_and_sentences(self):
        for piloted in PILOTED:
            with self.subTest(piloted.name):
                self.assertEqual(self.reading_level.grade(piloted.summary), piloted.summary_grade)
                self.assertEqual(self.reading_level.sentences(piloted.summary), piloted.summary_sentences)
                self.assertEqual(self.reading_level.measure(piloted.summary)[2], piloted.summary_sentences)

    def test_each_plain_working_answer_has_the_pilots_grade_and_sentences(self):
        answers = [piloted for piloted in PILOTED if piloted.plain_working_answer is not None]
        self.assertEqual(len(answers), 7)
        for piloted in answers:
            with self.subTest(piloted.name):
                text = piloted.plain_working_answer
                self.assertEqual(self.reading_level.grade(text), piloted.plain_working_answer_grade)
                self.assertEqual(self.reading_level.sentences(text), piloted.plain_working_answer_sentences)
                self.assertEqual(self.reading_level.measure(text)[2], piloted.plain_working_answer_sentences)

    def test_split_sentences_gives_as_many_sentences_as_sentences_counts(self):
        for label, text in texts():
            with self.subTest(label):
                self.assertEqual(len(self.reading_level.split_sentences(text)), self.reading_level.sentences(text))


class CountingTest(unittest.TestCase):
    """How the measure counts sentences, words and syllables, one case at a time."""

    def setUp(self):
        self.reading_level = load_reading_level()

    def test_an_abbreviation_inside_a_text_does_not_end_a_sentence(self):
        text = "The rule at 42 U.S.C. 1396a and the order in Massachusetts v. Oz both apply here."
        self.assertEqual(self.reading_level.sentences(text), 1)
        self.assertEqual(self.reading_level.split_sentences(text), [text])

    def test_a_full_stop_before_a_closing_quotation_mark_or_bracket_ends_a_sentence(self):
        for text in ('The letter says "answer within 30 days." Then it names the date.',
                     "The letter says \u201canswer within 30 days.\u201d Then it names the date.",
                     "The letter names a date (the 30th day.) Then it names the office.",
                     "The letter names a date [the 30th day.] Then it names the office."):
            with self.subTest(text):
                self.assertEqual(self.reading_level.sentences(text), 2)
                self.assertEqual(len(self.reading_level.split_sentences(text)), 2)

    def test_a_text_with_no_final_stop_ends_a_sentence_at_its_last_token(self):
        text = "The first sentence ends here. The second has no stop"
        self.assertEqual(self.reading_level.sentences(text), 2)
        self.assertEqual(self.reading_level.split_sentences(text),
                         ["The first sentence ends here.", "The second has no stop"])

    def test_a_token_with_no_letter_or_digit_is_not_a_word(self):
        self.assertEqual(self.reading_level.words("See \u00a7 435.554 here."), ["See", "435.554", "here."])
        self.assertEqual(self.reading_level.words("\u00a7"), [])

    def test_a_word_with_no_vowel_counts_one_syllable(self):
        for word in ("CFR", "hmm", "nth"):
            with self.subTest(word):
                self.assertEqual(self.reading_level.syllables(word), 1)


if __name__ == "__main__":
    unittest.main()
