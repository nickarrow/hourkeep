"""Tests of a topic page's orientation, as the Formats section of docs/epics/0001-policy-corpus/design.md says under
"The review pages": every word in it shaped like an identifier must name a row, and each "open question" in it links
to the question ORIENTATION_QUESTIONS names for it, at that question's heading on the open questions page, where the
anchor is the one GitHub gives the heading. A word that names no row, a title that is not an open question still
open on the page, a count of named questions other than the orientation's, or more than one "open question" with none
named stops the build. Full review 2026-10-29, mechanism should fix 1 and cold reader 2; fix check 2026-11-04,
mechanism should fix 1, 2 and 4. A question a stored source answers, as decision record 0022 sets out, is no open
question still open either. After those checks, increment 2.11b holds each orientation to decision record 0028's
ceiling: one over grade 12.0, rounded to one decimal place, by scripts/corpus_check/reading_level.py with each row
identifier counted as one word of one syllable, stops the build, and so does a sentence of more than 30 words, the
limit the owner set on 2026-12-17. Each paragraph, a part between blank lines, is held to the ceiling too, as the
owner decided on 2026-12-18, and a paragraph with no words stops the build before it is measured. A title the
orientation quotes after "open question" that is not an open question still open on the page stops the build too,
as decision record 0036 adds. The fixture is
test_review_pages.py's, with a second open question, a question moved to the state facts and an answered question
added here. Each grade in a comment was worked by hand.
"""

from __future__ import annotations

import unittest

from test_review_pages import OPEN_QUESTIONS, OPEN_QUESTIONS_TEXT, REVIEW, GeneratorTestCase, fixture, load_generator

FIRST = "Are the 30 days calendar days?"
SECOND = "Who sets the time to ask for a hearing, in a state's own rules?"
MOVED = "Which hearing window did Colorado choose?"
ANSWERED = "Is the time to ask for a hearing at most 90 days?"
SECOND_QUESTION = """
### Who sets the time to ask for a hearing, in a state's own rules?

- Why it is open: the sources are silent. The rule sets only a ceiling.
- Who can answer: Colorado's HCPF
- Raised: 2026-10-17, by row hearing-request-period
- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"

### Which hearing window did Colorado choose?

- Moved: 2026-10-23, to the state fact co: hearing-request-period.

### Is the time to ask for a hearing at most 90 days?

- Answered: 2026-12-09
- Rows: hearing-request-period
- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"
"""
ONE_QUESTION = "The time to answer is an open question."
TWO_QUESTIONS = ("The time to answer is an open question, and who sets the time to ask for a hearing is another open "
                 "question.")
# Grade 17.0: 3 words of 1, 3 and 4 syllables in 1 sentence, 0.39 * 3 + 11.8 * 8 / 3 - 15.59 = 17.0467.
OVER_CEILING = "A synthetic orientation."
# Grade 12.0 rounded: 16 words, 29 syllables, 1 sentence, 0.39 * 16 + 11.8 * 29 / 16 - 15.59 = 12.0375.
AT_CEILING = "The agency decides whether the requirement applies to a person, who may request a hearing later."
# 6 words in 1 sentence. By their letters the identifiers have 8 and 6 syllables, 18 in all, and the grade is
# 0.39 * 6 + 11.8 * 18 / 6 - 15.59 = 22.15; counted as 1 syllable each, 6 in all, it is 2.34 + 11.8 - 15.59 = -1.45.
IDENTIFIERS_BY_LETTERS_OVER = "The notice-response-period and the hearing-request-period run."
# 30 words, the identifier one of them, in 1 sentence; with it counted as 1 syllable, 36 syllables, grade
# 0.39 * 30 + 11.8 * 36 / 30 - 15.59 = 10.27. OVER_LIMIT adds "them": 31 words, 37 syllables, grade 10.58.
AT_LIMIT = ("The time in notice-response-period runs for 30 days from the day the notice is sent, and in that time a "
            "person may send to the state what it asks for.")
OVER_LIMIT = AT_LIMIT.replace("asks for.", "asks them for.")
# Each paragraph, a part between blank lines, is held to the ceiling too. FIRST_PARAGRAPH has 20 words, 24
# syllables, 1 sentence. Whole, PARAGRAPH_OVER has 23 words, 32 syllables, 2 sentences, 0.39 * 11.5 + 11.8 * 32 / 23
# - 15.59 = 5.3124, and its paragraph 2 is OVER_CEILING, at 17.0467. PARAGRAPHS_UNDER has 25 words, 31 syllables, 2
# sentences, 0.39 * 12.5 + 11.8 * 31 / 25 - 15.59 = 3.917; its paragraph 1 is 0.39 * 20 + 11.8 * 24 / 20 - 15.59 =
# 6.37, and its paragraph 2, 5 words of 7 syllables, 0.39 * 5 + 11.8 * 7 / 5 - 15.59 = 2.88.
FIRST_PARAGRAPH = "The state sends a letter, and the person reads it and asks the state for help with what it says."
PARAGRAPH_OVER = FIRST_PARAGRAPH + "\n\n" + OVER_CEILING
PARAGRAPHS_UNDER = FIRST_PARAGRAPH + "\n\nThe state sends a letter."
# A paragraph of white space has no words to measure, and stops the build before any measure divides by its words.
EMPTY_PARAGRAPH = "The state sends a letter.\n\n \n\nThe person reads it."


def with_two_questions():
    corpus = fixture()
    corpus.files[OPEN_QUESTIONS] = OPEN_QUESTIONS_TEXT + SECOND_QUESTION
    return corpus


class OrientationTest(GeneratorTestCase):
    corpus_factory = staticmethod(with_two_questions)

    def topic_page(self, orientation: str, questions=None) -> str:
        made = load_generator().build(self.root, orientation={"fair-hearings": orientation},
                                      orientation_questions={} if questions is None
                                      else {"fair-hearings": questions})
        return made[REVIEW + "fair-hearings.md"].decode("utf-8")

    def assertStops(self, orientation: str, questions, words: str) -> None:
        with self.assertRaises(ValueError) as stopped:
            self.topic_page(orientation, questions)
        self.assertIn(words, str(stopped.exception))

    def test_each_open_question_links_to_the_question_named_for_it_in_order(self):
        page = self.topic_page(TWO_QUESTIONS, (FIRST, SECOND))
        self.assertIn("The time to answer is an [open question](open-questions.md#are-the-30-days-calendar-days), and "
                      "who sets the time to ask for a hearing is another [open question](open-questions.md"
                      "#who-sets-the-time-to-ask-for-a-hearing-in-a-states-own-rules).", page)

    def test_with_no_questions_named_its_one_open_question_links_to_the_page(self):
        page = self.topic_page(ONE_QUESTION)
        self.assertIn("The time to answer is an [open question](open-questions.md).", page)

    def test_more_than_one_open_question_with_none_named_stops_the_build(self):
        self.assertStops(TWO_QUESTIONS, None, "holds 2 'open question' and names 0 questions")

    def test_a_named_question_that_is_not_on_the_page_stops_the_build(self):
        self.assertStops(TWO_QUESTIONS, (FIRST, "Are the 30 days business days?"),
                         "Are the 30 days business days?")

    def test_a_named_question_that_moved_to_the_state_facts_stops_the_build(self):
        self.assertStops(TWO_QUESTIONS, (FIRST, MOVED), "not open questions on the open questions page: " + MOVED)

    def test_a_named_question_a_published_source_answers_stops_the_build(self):
        self.assertStops(TWO_QUESTIONS, (FIRST, ANSWERED),
                         "not open questions on the open questions page: " + ANSWERED)

    def test_naming_more_or_fewer_questions_than_the_orientation_holds_stops_the_build(self):
        for questions in ((FIRST,), (FIRST, SECOND, FIRST)):
            with self.subTest(questions=questions):
                self.assertStops(TWO_QUESTIONS, questions, "names {} questions".format(len(questions)))

    def test_a_title_quoted_after_open_question_that_is_no_open_question_on_the_page_stops_the_build(self):
        # Decision record 0036, which takes 2.7b-1's call 5 and the calls joined to it: a title an orientation
        # quotes after "open question" is that of a question still open on the page, as a named question's is.
        for title in ("Are the 30 days business days?", MOVED, ANSWERED):
            with self.subTest(title=title):
                self.assertStops('The time to answer is the open question "{}".'.format(title), None,
                                 "the orientation of fair-hearings.md quotes {!r} after 'open question', and it is "
                                 "not an open question on the open questions page".format(title))

    def test_a_title_quoted_after_open_question_that_is_an_open_question_passes(self):
        orientation = 'The time to answer is the open question \u201c{}\u201d.'.format(FIRST)
        self.assertIn("The time to answer is the [open question](open-questions.md) \u201c" + FIRST + "\u201d.",
                      self.topic_page(orientation))

    def test_a_word_shaped_like_an_identifier_that_names_no_row_stops_the_build(self):
        self.assertStops("As notice-response-period and notice-responce-period say.", None, "notice-responce-period")

    def test_a_date_a_number_with_a_hyphen_or_a_word_without_one_is_not_taken_for_an_identifier(self):
        page = self.topic_page("On 2026-10-29 the 12-month rule of 1:26-cv-12962, as notice-response-period says, "
                               "stood.")
        self.assertIn("On 2026-10-29 the 12-month rule of 1:26-cv-12962, as [notice-response-period](fair-hearings.md"
                      "#notice-response-period) says, stood.", page)

    def test_an_orientation_over_grade_12_stops_the_build_naming_its_grade_and_the_ceiling(self):
        self.assertStops(OVER_CEILING, None, "the orientation of fair-hearings.md is at grade 17.0, over the ceiling "
                                             "of 12.0")

    def test_an_orientation_whose_grade_rounds_to_12_passes(self):
        self.assertIn("\n\n" + AT_CEILING + "\n\n", self.topic_page(AT_CEILING))

    def test_a_row_identifier_counts_as_one_word_of_one_syllable(self):
        page = self.topic_page(IDENTIFIERS_BY_LETTERS_OVER)
        self.assertIn("The [notice-response-period](fair-hearings.md#notice-response-period) and the "
                      "[hearing-request-period](fair-hearings.md#hearing-request-period) run.", page)

    def test_a_sentence_one_word_over_the_limit_stops_the_build_naming_its_words_and_the_limit(self):
        self.assertStops(OVER_LIMIT, None, "the orientation of fair-hearings.md has a sentence of 31 words, over the "
                                           "limit of 30: " + OVER_LIMIT)

    def test_a_sentence_at_the_limit_passes_its_identifier_counting_one_word(self):
        self.assertIn("The time in [notice-response-period](fair-hearings.md#notice-response-period) runs for 30 days",
                      self.topic_page(AT_LIMIT))

    def test_an_orientation_over_grade_12_still_stops_first_on_what_stopped_it_before(self):
        # Each orientation is over 12.0, but the older checks come first and give the messages they gave before.
        cases = [
            ("A synthetic orientation, as notice-responce-period says.", None,
             "notice-responce-period, which names no row"),
            ("Eligibility determinations are an open question, and documentation requirements are another open "
             "question.", None, "holds 2 'open question' and names 0 questions"),
            ("Eligibility determinations are an open question, and documentation requirements are another open "
             "question.", (FIRST,), "holds 2 'open question' and names 1 questions"),
        ]
        for orientation, questions, words in cases:
            with self.subTest(orientation=orientation, questions=questions):
                self.assertStops(orientation, questions, words)

    def test_a_paragraph_over_grade_12_stops_the_build_though_the_whole_is_under(self):
        self.assertStops(PARAGRAPH_OVER, None, "the orientation of fair-hearings.md has paragraph 2 at grade 17.0, "
                                               "over the ceiling of 12.0")

    def test_paragraphs_each_under_grade_12_pass_each_its_own_line(self):
        self.assertIn("\n\n" + FIRST_PARAGRAPH + "\n\nThe state sends a letter.\n\n",
                      self.topic_page(PARAGRAPHS_UNDER))

    def test_a_paragraph_with_no_words_stops_the_build_naming_the_paragraph(self):
        for orientation, words in ((EMPTY_PARAGRAPH, "the orientation of fair-hearings.md has paragraph 2 with no "
                                                     "words"),
                                   (" ", "the orientation of fair-hearings.md has paragraph 1 with no words")):
            with self.subTest(orientation=orientation):
                self.assertStops(orientation, None, words)


class HeadingAnchorTest(unittest.TestCase):
    def test_gives_the_anchor_github_gives_a_heading(self):
        cases = [
            (FIRST, "are-the-30-days-calendar-days"),
            ("Does the vacatur of the impairment words in the definition of medically frail reach the states that did "
             "not sue, in CMS's practice?",
             "does-the-vacatur-of-the-impairment-words-in-the-definition-of-medically-frail-reach-the-states-that-did-"
             "not-sue-in-cmss-practice"),
            ("Which describes the six months in Massachusetts v. Oz: the order's bar on penalties, or the "
             "memorandum's stay?",
             "which-describes-the-six-months-in-massachusetts-v-oz-the-orders-bar-on-penalties-or-the-memorandums-"
             "stay"),
            ("A - B and § 435.554(c)(3)", "a---b-and--435554c3"),
        ]
        for heading, anchor in cases:
            with self.subTest(heading=heading):
                self.assertEqual(load_generator().links.heading_anchor(heading), anchor)


if __name__ == "__main__":
    unittest.main()
