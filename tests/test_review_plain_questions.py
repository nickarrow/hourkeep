"""Tests of how the open questions page shows the plain layer decision record 0028 adds to an open question: a plain
question as the question's heading, with an empty anchor inside it carrying the anchor GitHub gives the record's
title; under it "In the record: " and the title, the summary, "HourKeep's working answer: " and the plain working
answer where the question holds one, then "The record:" and the fields as the page showed them before; a plain
question that is its title word for word shown as the title, with no anchor and no "In the record:" line; the build
stopping on a clash of anchors, which the checker reports; the answered and moved questions, and a question holding
none of the three, shown as before; the opening paragraph's sentences on the plain layer and the landing page's
sentence on an open question's name; citations in the summary and the plain working answer linked; and the page's
headings. The fixture is test_review_pages.py's with the open questions below. Its wording is illustration, not a
checked statement of any rule.
"""

from __future__ import annotations

import re
import unittest
from urllib.parse import quote

from corpus_fixture import CorpusTestCase, run_checker
from test_review_check import with_pages
from test_review_pages import (
    MOVED_QUESTION_TEXT, MOVED_SECTION, OPEN_QUESTIONS, GeneratorTestCase, comment_line, fixture, load_generator,
)
from test_review_question_groups import ANSWERED_TEXT, ANSWERED_TITLE

# A question in the working-answer group whose plain question differs from its title, with a 42 CFR citation in its
# summary and a Federal Register citation in its plain working answer.
PLAIN_TITLE = "Is the date a notice is received the first of the 30 calendar days to answer it?"
PLAIN_QUESTION = "Does the day the notice arrives count as the first of the 30 days?"
PLAIN_TITLE_ANCHOR = "is-the-date-a-notice-is-received-the-first-of-the-30-calendar-days-to-answer-it"
PLAIN_TEXT = """### Is the date a notice is received the first of the 30 calendar days to answer it?

- Plain question: Does the day the notice arrives count as the first of the 30 days?
- Summary: The rule gives 30 calendar days from the date the notice is received, under 42 CFR
  435.558(a)(2). It does not say whether that date is day 1. CMS could settle it.
- Plain working answer: HourKeep counts the day the notice is received as day 1, as 91 FR 39030 reads. This answer
  is HourKeep's own, not published by CMS, and gives way when CMS or another source publishes an answer.
- Why it is open: the sources are silent. The rule does not say.
- Who can answer: CMS
- Raised: 2026-10-17, by row notice-response-period
- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"
- Working answer: 2026-12-10: HourKeep counts the day the notice is received as day 1.
- Error direction: dangerous
- Next step: Answer by the date printed on the letter.
"""
PLAIN_SECTION = "\n".join([
    '### <a id="' + PLAIN_TITLE_ANCHOR + '"></a>' + PLAIN_QUESTION,
    "",
    "In the record: " + PLAIN_TITLE,
    "",
    "The rule gives 30 calendar days from the date the notice is received, under [42 CFR 435.558(a)(2)]"
    "(https://www.ecfr.gov/current/title-42/section-435.558#p-435.558%28a%29%282%29). It does not say whether that "
    "date is day 1. CMS could settle it.",
    "",
    "HourKeep's working answer: HourKeep counts the day the notice is received as day 1, as [91 FR 39030]"
    "(https://www.federalregister.gov/citation/91-FR-39030) reads. This answer is HourKeep's own, not published by "
    "CMS, and gives way when CMS or another source publishes an answer.",
    "",
    "The record:",
    "",
    "- Why it is open: the sources are silent. The rule does not say.",
    "- Who can answer: CMS",
    "- Rows it holds up: [notice-response-period](fair-hearings.md#notice-response-period)",
    "- HourKeep's working answer, not published by CMS (December 10, 2026): HourKeep counts the day the notice is "
    "received "
    "as day 1.",
    "- If this working answer were wrong: a person on Medicaid could do less than the rules ask of them.",
    "- What HourKeep tells a person to do: Answer by the date printed on the letter.",
    comment_line(quote(PLAIN_TITLE, safe=":")),
    "",
])
# A question in the federal group whose plain question is its title word for word, and which holds no working answer.
SAME_TITLE = "Are the 30 days calendar days?"
SAME_TEXT = """### Are the 30 days calendar days?

- Plain question: Are the 30 days calendar days?
- Summary: The rule says calendar days for one period and not for the other. CMS could settle whether both periods
  are calendar days.
- Why it is open: the sources are silent. The rule says calendar days for one period
  and not for the other.
- Who can answer: CMS
- Raised: 2026-10-17, by rows notice-response-period and hearing-request-period
- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"
- Note: Synthetic question.
"""
SAME_SECTION = "\n".join([
    "### " + SAME_TITLE,
    "",
    "The rule says calendar days for one period and not for the other. CMS could settle whether both periods are "
    "calendar days.",
    "",
    "The record:",
    "",
    "- Why it is open: the sources are silent. The rule says calendar days for one period and not for the other.",
    "- Who can answer: CMS",
    "- Rows it holds up: [notice-response-period](fair-hearings.md#notice-response-period), "
    "[hearing-request-period](fair-hearings.md#hearing-request-period)",
    comment_line(quote(SAME_TITLE, safe=":")),
    "",
])
# A question in the federal group holding none of the three, and the section the page gave it before decision record
# 0028.
BARE_TITLE = "May an appeals entity hear the case?"
BARE_TEXT = """### May an appeals entity hear the case?

- Why it is open: the sources are silent. The rule does not say.
- Who can answer: CMS
- Raised: 2026-10-17, by row hearing-request-period
- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"
"""
BARE_SECTION = "\n".join([
    "### " + BARE_TITLE,
    "",
    "- Why it is open: the sources are silent. The rule does not say.",
    "- Who can answer: CMS",
    "- Rows it holds up: [hearing-request-period](fair-hearings.md#hearing-request-period)",
    comment_line(quote(BARE_TITLE, safe=":")),
    "",
])
# The answered question's section, as the page gave it before decision record 0028.
ANSWERED_SECTION = "\n".join([
    "### " + ANSWERED_TITLE,
    "",
    "- Answered on December 9, 2026",
    "- Source: [docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3](../domain/sources/ecfr/2026-10-14/"
    '42-cfr-431.221.xml#L3) "not to exceed 90 days"',
    "- Source: [docs/domain/cms-2454-ifc/2026-11094.xml:4](../domain/cms-2454-ifc/2026-11094.xml#L4) "
    '"30 calendar days"',
    "- Rows the answer changed or added: [hearing-request-period](fair-hearings.md#hearing-request-period), "
    "[notice-response-period](fair-hearings.md#notice-response-period)",
    "- Note: The ceiling is in [42 CFR 431.221(d)](https://www.ecfr.gov/current/title-42/section-431.221"
    "#p-431.221%28d%29).",
    comment_line(quote(ANSWERED_TITLE, safe=":")),
    "",
])
# The opening paragraph's sentences on the plain layer, before the one on the labels of decision record 0023.
OPENING_PLAIN = ("Each question still open is shown under a plain question, with its record title under it where the "
                 "two differ. The plain question, the summary and HourKeep's working answer in plain words restate the "
                 "record in plainer words and rank below it, so where they differ, the record is right. A comment "
                 "names the question by its record title, which the comment links fill in.")
OPENING_WORKING_START = "A group after the other open questions holds those on which HourKeep acts on a working answer"
LANDING_NAME = ("An open question's name is its record title, shown under its plain question on the open questions "
                "page where the two differ.")


def questions_text(*texts: str) -> str:
    return "# Open questions\n\nSynthetic questions.\n\n" + "\n".join(texts)


def plain_fixture():
    corpus = fixture()
    corpus.files[OPEN_QUESTIONS] = questions_text(PLAIN_TEXT, SAME_TEXT, BARE_TEXT, ANSWERED_TEXT, MOVED_QUESTION_TEXT)
    return corpus


def clashing(title: str, plain_question: str) -> str:
    """An open question titled `title` whose plain question is `plain_question`."""
    return "\n".join([
        "### " + title,
        "",
        "- Plain question: " + plain_question,
        "- Summary: A synthetic summary. It says nothing.",
        "- Why it is open: the sources are silent. The rule does not say.",
        "- Who can answer: CMS",
        "- Raised: 2026-10-17, by row hearing-request-period",
        '- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"',
        "",
    ])


class PlainQuestionsPageTest(GeneratorTestCase):
    corpus_factory = staticmethod(plain_fixture)

    def rewrite(self, *texts: str) -> None:
        self.corpus.files[OPEN_QUESTIONS] = questions_text(*texts)
        self.corpus.write(self.root)

    def test_a_plain_question_that_differs_from_its_title_is_the_heading_with_the_titles_anchor_inside_it(self):
        page = self.page("open-questions.md")
        self.assertIn('\n### <a id="' + PLAIN_TITLE_ANCHOR + '"></a>' + PLAIN_QUESTION + "\n", page)
        self.assertEqual(load_generator().links.heading_anchor(PLAIN_TITLE), PLAIN_TITLE_ANCHOR)
        self.assertNotIn("\n### " + PLAIN_TITLE + "\n", page)

    def test_under_it_the_title_the_summary_the_plain_working_answer_then_the_record_as_before(self):
        self.assertIn("\n" + PLAIN_SECTION, self.page("open-questions.md"))

    def test_a_plain_question_that_is_its_title_shows_the_title_with_no_anchor_and_no_in_the_record_line(self):
        page = self.page("open-questions.md")
        self.assertIn("\n" + SAME_SECTION, page)
        self.assertEqual(page.count("In the record: "), 1)
        self.assertEqual(page.count("<a id="), 1)

    def test_a_plain_question_whose_anchor_is_another_questions_title_anchor_stops_the_build(self):
        self.rewrite(BARE_TEXT, clashing("Do the 30 days count weekends?", "May an appeals entity hear the case?"))
        with self.assertRaises(ValueError) as raised:
            self.pages()
        self.assertIn("Do the 30 days count weekends?", str(raised.exception))
        self.assertIn(BARE_TITLE, str(raised.exception))

    def test_a_plain_question_whose_anchor_is_another_plain_questions_anchor_stops_the_build(self):
        self.rewrite(clashing("Do the 30 days count weekends?", "When do the days start?"),
                     clashing("Do the 10 days count weekends?", "When do the days start?"))
        with self.assertRaises(ValueError) as raised:
            self.pages()
        self.assertIn("Do the 30 days count weekends?", str(raised.exception))
        self.assertIn("Do the 10 days count weekends?", str(raised.exception))

    def test_a_plain_question_differing_from_another_only_in_its_anchor_free_characters_stops_the_build(self):
        self.rewrite(clashing("Do the 30 days count weekends?", "When do the days start?"),
                     clashing("Do the 10 days count weekends?", "When do the days start"))
        with self.assertRaises(ValueError):
            self.pages()

    def test_two_questions_whose_titles_have_one_anchor_stop_the_build_naming_both(self):
        for other in (BARE_TITLE, "May an appeals entity hear the case!"):
            with self.subTest(other=other):
                self.rewrite(BARE_TEXT, BARE_TEXT.replace(BARE_TITLE, other))
                with self.assertRaises(ValueError) as raised:
                    self.pages()
                self.assertIn('"{}" and "{}"'.format(BARE_TITLE, other), str(raised.exception))

    def test_an_answered_or_moved_questions_title_sharing_an_open_titles_anchor_stops_the_build(self):
        # The close-out's second review, 2026-12-26: every question's title is a heading on the page, so an answered
        # or moved question's title clashes with an open question's as two open titles do (decision record 0036).
        for closed, title in ((ANSWERED_TEXT, ANSWERED_TITLE), (MOVED_QUESTION_TEXT, "Which path did Colorado take?")):
            with self.subTest(title=title):
                other = title.rstrip("?") + "!"
                self.rewrite(BARE_TEXT.replace(BARE_TITLE, other), closed)
                with self.assertRaises(ValueError) as raised:
                    self.pages()
                self.assertIn(other, str(raised.exception))
                self.assertIn(title, str(raised.exception))

    def test_a_title_sharing_an_anchor_with_one_of_the_pages_own_headings_stops_the_build(self):
        # The close-out's second review, 2026-12-26: the page's # title and its ## group headings have anchors too,
        # and a link to a question whose title shares one would find the heading first (decision record 0036).
        for heading in ("Open questions", "Questions about the federal rule", "Moved to the state facts"):
            for closed in ("", ANSWERED_TEXT.replace(ANSWERED_TITLE, heading + "?")):
                with self.subTest(heading=heading, answered=bool(closed)):
                    texts = (BARE_TEXT, closed) if closed else (BARE_TEXT.replace(BARE_TITLE, heading + "?"),)
                    self.rewrite(*texts)
                    with self.assertRaises(ValueError) as raised:
                        self.pages()
                    self.assertIn('"{}?"'.format(heading), str(raised.exception))
                    self.assertIn('"{}"'.format(heading), str(raised.exception))

    def test_a_plain_question_sharing_an_anchor_with_one_of_the_pages_own_headings_stops_the_build(self):
        self.rewrite(clashing("Do the 30 days count weekends?", "Where the sources conflict?"))
        with self.assertRaises(ValueError) as raised:
            self.pages()
        self.assertIn('"Do the 30 days count weekends?"', str(raised.exception))
        self.assertIn('"Where the sources conflict"', str(raised.exception))

    def test_distinct_anchors_build(self):
        self.rewrite(clashing("Do the 30 days count weekends?", "When do the 30 days start?"),
                     clashing("Do the 10 days count weekends?", "When do the 10 days start?"), BARE_TEXT)
        self.assertIn("When do the 10 days start?", self.page("open-questions.md"))

    def test_the_answered_and_moved_questions_show_as_before(self):
        page = self.page("open-questions.md")
        self.assertIn("\n" + ANSWERED_SECTION, page)
        self.assertIn("\n" + MOVED_SECTION, page)
        for section in (ANSWERED_SECTION, MOVED_SECTION):
            with self.subTest(section=section.split("\n")[0]):
                start = page.index(section)
                following = page.find("\n### ", start + 1)
                shown = page[start:] if following == -1 else page[start:following + 1]
                self.assertNotIn("The record:", shown)
                self.assertNotIn("In the record:", shown)

    def test_a_question_holding_none_of_the_three_shows_as_before(self):
        page = self.page("open-questions.md")
        self.assertIn("\n" + BARE_SECTION + "\n", page)
        start = page.index(BARE_SECTION)
        self.assertNotIn("The record:", page[start:page.index("\n### ", start + 1)])

    def test_the_opening_paragraph_gains_the_sentences_on_the_plain_layer_before_the_one_on_the_labels(self):
        page = self.page("open-questions.md")
        opening = page.split("\n\n")[3]
        self.assertIn(" " + OPENING_PLAIN + " " + OPENING_WORKING_START, opening)

    def test_with_no_plain_question_the_opening_paragraph_has_no_sentences_on_the_plain_layer(self):
        self.rewrite(BARE_TEXT, ANSWERED_TEXT, MOVED_QUESTION_TEXT)
        page = self.page("open-questions.md")
        self.assertNotIn(OPENING_PLAIN, page)
        self.assertNotIn("The record:", page)

    def test_a_plain_question_alone_gives_the_sentences(self):
        self.rewrite(SAME_TEXT)
        page = self.page("open-questions.md")
        self.assertIn(" " + OPENING_PLAIN + "\n\n", page)
        self.assertNotIn(OPENING_WORKING_START, page)

    def test_the_landing_page_names_an_open_question_by_its_record_title(self):
        prose = " ".join(self.page("README.md").split())
        self.assertIn(LANDING_NAME, prose)
        self.assertNotIn("An open question's name is its title.", prose)

    def test_citations_in_the_summary_and_the_plain_working_answer_are_linked_and_the_heading_is_text(self):
        page = self.page("open-questions.md")
        self.assertIn("under [42 CFR 435.558(a)(2)](https://www.ecfr.gov/current/title-42/section-435.558", page)
        self.assertIn("as [91 FR 39030](https://www.federalregister.gov/citation/91-FR-39030) reads.", page)
        self.assertIn("\nIn the record: " + PLAIN_TITLE + "\n", page)

    def test_headings_stay_two_hashes_for_a_group_and_three_for_a_question(self):
        page = self.page("open-questions.md")
        levels = re.findall(r"(?m)^(#+) ", page)
        self.assertEqual(levels.count("#"), 1)
        self.assertEqual(set(levels), {"#", "##", "###"})
        self.assertEqual(levels.count("###"), 5)
        self.assertEqual(re.findall(r"(?m)^## .*$", page), [
            "## Questions about the federal rule", "## Open, with a working answer HourKeep acts on",
            "## Answered by a published source", "## Moved to the state facts"])


class ClashCheckTest(CorpusTestCase):
    def test_the_checker_reports_a_clash_of_anchors_as_pages_that_cannot_be_made(self):
        corpus = with_pages()
        text = corpus.files[OPEN_QUESTIONS]
        corpus.files[OPEN_QUESTIONS] = text + "\n" + clashing("Do the 30 days count weekends?",
                                                              "Are the 30 days calendar days?")
        result = run_checker(corpus)
        self.assertFails(result, "docs/review/", 0, "the review pages cannot be made")
        self.assertIn("Do the 30 days count weekends?", result.stdout)


if __name__ == "__main__":
    unittest.main()
