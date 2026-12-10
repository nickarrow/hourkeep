"""Tests of how the open questions page groups the questions by why each is open: the five groups in their order,
each with its sentence, the conflicts first and the questions moved to the state facts last; which group a question
goes in, decided from a Moved line, then its reasons and then who can answer it; the opening paragraph's sentence on
the moved group; file order within a group; an empty group left out; and every question shown once. The owner
decided on 2026-10-22 that conflicts come first. AnsweredGroupTest adds a question a stored source answers, as
decision record 0022 sets out: its group, after the open groups and before the moved one, with its sentence, the
opening paragraph's sentence on it, and what an answered question shows. The fixture is test_review_pages.py's with
the open questions below. Its wording is illustration, not a checked statement of any rule.
"""

from __future__ import annotations

import re
import unittest

from test_review_pages import OPEN_QUESTIONS, GeneratorTestCase, comment_line, fixture

OPENING = ("Each open question is a policy question only CMS, a state or a policy person can answer, and the rows it "
           "names wait on the answer. They are grouped by why they are open, with conflicts first, since each of "
           "those has two sources that say different things.")
CONFLICTS = ("## Where the sources conflict\n\nTwo sources say different things, and HourKeep does not pick a side "
             "until someone who can decide says which governs.\n")
FEDERAL = ("## Questions about the federal rule\n\nThe federal rule raises these and does not answer them. CMS can "
           "settle them, and anyone who knows how CMS reads its rule can help.\n")
STATE_RULES = ("## Questions about a state's own rules\n\nA state's own rules or its Medicaid agency's pages leave "
               "these unclear. The state's Medicaid agency can settle them.\n")
STATE_CHOICE = ("## Waiting on a choice a state has not published\n\nThe federal rule lets a state choose, and no "
                "stored source says what the state chose. The state's adopted rules, or its Medicaid agency, can "
                "settle these.\n")
MOVED = ("## Moved to the state facts\n\nThese were open questions. Each is now a state fact, named under its old "
         "title, and comments on it go to the fact.\n")
GROUPS = (CONFLICTS, FEDERAL, STATE_RULES, STATE_CHOICE, MOVED)
# The sentence the opening paragraph gains when a question has moved.
OPENING_MOVED = "The last group holds questions whose part moved to the state facts, each under its old title."


def question(heading: str, why: str, who: str) -> str:
    return "\n".join([
        "### " + heading,
        "",
        "- Why it is open: " + why,
        "- Who can answer: " + who,
        "- Raised: 2026-10-17, by row notice-response-period",
        '- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"',
        "",
    ])


def moved(heading: str) -> str:
    return "### " + heading + "\n\n- Moved: 2026-10-23, to the state fact co: notice-response-period.\n"


# Each question's heading, its group and its text, in file order, which mixes the groups.
QUESTIONS = (
    ("Which path did the state take?", STATE_CHOICE,
     question("Which path did the state take?", "it turns on a choice the state has not published. Two paths.",
              "Colorado's HCPF, or CMS")),
    ("Which path did Colorado take?", MOVED, moved("Which path did Colorado take?")),
    ("Are the 30 days calendar days?", FEDERAL,
     question("Are the 30 days calendar days?", "the sources are silent. The rule does not say.", "CMS")),
    ("Which 10 days govern in Colorado?", CONFLICTS,
     question("Which 10 days govern in Colorado?", "the sources conflict. Two rules count differently.",
              "Colorado's HCPF")),
    ("Is the state's notice date the date it is mailed?", STATE_RULES,
     question("Is the state's notice date the date it is mailed?", "the sources are silent. The rule says neither.",
              "Colorado's HCPF")),
    ("Which renewal option applies where a plan records no choice?", STATE_CHOICE,
     question("Which renewal option applies where a plan records no choice?",
              "the sources are silent; it turns on a choice the state has not published. No default.",
              "CMS, or Colorado's HCPF for Colorado")),
    ("May an appeals entity hear the case?", FEDERAL,
     question("May an appeals entity hear the case?", "the sources are silent. The rule does not say.",
              "CMS, or Colorado's HCPF for Colorado")),
    ("Which governs renewals, 12 months or 6?", CONFLICTS,
     question("Which governs renewals, 12 months or 6?", "the sources conflict. The regulation and the statute "
              "differ.", "CMS")),
    ("Is a notice of noncompliance a notice of action?", FEDERAL,
     question("Is a notice of noncompliance a notice of action?", "the answer may be in a provision the corpus has "
              "not stored. The section is not stored.", "CMS")),
)


def questions_text(chosen) -> str:
    return "# Open questions\n\nSynthetic questions.\n\n" + "\n".join(text for _, _, text in chosen)


def grouped_fixture():
    corpus = fixture()
    corpus.files[OPEN_QUESTIONS] = questions_text(QUESTIONS)
    return corpus


class QuestionGroupsTest(GeneratorTestCase):
    corpus_factory = staticmethod(grouped_fixture)

    def section(self, page: str, group: str) -> str:
        """The part of the page under `group`, up to the next ## heading."""
        start = page.index(group) + len(group)
        following = page.find("\n## ", start)
        return page[start:] if following == -1 else page[start:following + 1]

    def test_adds_the_sentences_on_grouping_and_on_the_moved_group_to_the_opening_paragraph(self):
        self.assertIn("\n\n" + OPENING + " " + OPENING_MOVED + "\n\n", self.page("open-questions.md"))

    def test_with_no_moved_question_the_opening_paragraph_has_no_sentence_on_the_moved_group(self):
        self.corpus.files[OPEN_QUESTIONS] = questions_text([entry for entry in QUESTIONS if entry[1] != MOVED])
        self.corpus.write(self.root)
        page = self.page("open-questions.md")
        self.assertIn("\n\n" + OPENING + "\n\n", page)
        self.assertNotIn(OPENING_MOVED, page)
        self.assertNotIn("## Moved to the state facts", page)

    def test_a_moved_question_goes_to_the_moved_group_last_whatever_else_it_holds(self):
        conflicting = moved("Which 10 days moved?") + "- Why it is open: the sources conflict. Two rules differ.\n"
        self.corpus.files[OPEN_QUESTIONS] = questions_text(QUESTIONS) + "\n" + conflicting
        self.corpus.write(self.root)
        page = self.page("open-questions.md")
        self.assertEqual(re.findall(r"(?m)^### (.*)$", self.section(page, MOVED)),
                         ["Which path did Colorado take?", "Which 10 days moved?"])
        self.assertEqual(re.findall(r"(?m)^## .*$", page)[-1], "## Moved to the state facts")

    def test_gives_the_five_groups_in_order_each_with_its_sentence_after_the_opening(self):
        page = self.page("open-questions.md")
        order = [page.index(OPENING)] + [page.index("\n" + group + "\n") for group in GROUPS]
        self.assertEqual(order, sorted(order))
        self.assertEqual(re.findall(r"(?m)^## .*$", page), [group.split("\n")[0] for group in GROUPS])

    def test_puts_each_question_under_its_group_as_a_level_three_heading_with_its_text_unchanged(self):
        page = self.page("open-questions.md")
        for heading, group, _ in QUESTIONS:
            with self.subTest(question=heading):
                self.assertIn("\n### " + heading + "\n", self.section(page, group))
                self.assertNotIn("\n## " + heading + "\n", page)

    def test_keeps_file_order_within_each_group(self):
        page = self.page("open-questions.md")
        for group in GROUPS:
            with self.subTest(group=group.split("\n")[0]):
                section = self.section(page, group)
                shown = re.findall(r"(?m)^### (.*)$", section)
                self.assertEqual(shown, [heading for heading, in_group, _ in QUESTIONS if in_group == group])

    def test_a_state_choice_among_the_reasons_goes_to_its_group_before_who_can_answer(self):
        page = self.page("open-questions.md")
        self.assertIn("\n### Which renewal option applies where a plan records no choice?\n",
                      self.section(page, STATE_CHOICE))

    def test_a_silent_source_that_cms_can_answer_first_goes_to_the_federal_group(self):
        page = self.page("open-questions.md")
        self.assertIn("\n### May an appeals entity hear the case?\n", self.section(page, FEDERAL))

    def test_a_conflict_goes_to_the_conflicts_whoever_can_answer(self):
        page = self.page("open-questions.md")
        self.assertIn("\n### Which 10 days govern in Colorado?\n", self.section(page, CONFLICTS))

    def test_shows_every_question_once(self):
        page = self.page("open-questions.md")
        shown = re.findall(r"(?m)^### (.*)$", page)
        self.assertEqual(len(shown), len(QUESTIONS))
        self.assertEqual(sorted(shown), sorted(heading for heading, _, _ in QUESTIONS))

    def test_leaves_out_a_group_with_no_question(self):
        self.corpus.files[OPEN_QUESTIONS] = questions_text([entry for entry in QUESTIONS if entry[1] != STATE_RULES])
        self.corpus.write(self.root)
        page = self.page("open-questions.md")
        self.assertNotIn("## Questions about a state's own rules", page)
        self.assertNotIn("A state's own rules or its Medicaid agency's pages", page)
        self.assertEqual(re.findall(r"(?m)^## .*$", page),
                         [group.split("\n")[0] for group in GROUPS if group != STATE_RULES])

    def test_with_no_answered_question_the_page_has_no_answered_group_or_sentence(self):
        page = self.page("open-questions.md")
        self.assertNotIn(OPENING_ANSWERED, page)
        self.assertNotIn("## Answered by a published source", page)


# A question a stored source answers, as decision record 0022 sets out, its second Source running onto a continuation
# line, and the group the page gives it, with the sentence the opening paragraph gains.
ANSWERED_TITLE = "Is the time to ask for a hearing at most 90 days?"
ANSWERED_TEXT = """### Is the time to ask for a hearing at most 90 days?

- Answered: 2026-12-09
- Rows: hearing-request-period, notice-response-period
- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:4 "30 calendar
  days"
- Note: The ceiling is in 42 CFR 431.221(d).
"""
ANSWERED = ("## Answered by a published source\n\nThese were open questions. A published source now answers each, "
            "named under its old title.\n")
OPENING_ANSWERED = ("A group after the open questions holds questions a published source now answers, each under its "
                    "old title.")


def answered_fixture():
    corpus = fixture()
    corpus.files[OPEN_QUESTIONS] = questions_text(QUESTIONS) + "\n" + ANSWERED_TEXT
    return corpus


class AnsweredGroupTest(GeneratorTestCase):
    corpus_factory = staticmethod(answered_fixture)
    section = QuestionGroupsTest.section

    def test_puts_the_answered_group_after_the_open_groups_and_before_the_moved(self):
        page = self.page("open-questions.md")
        self.assertEqual(re.findall(r"(?m)^## .*$", page), [group.split("\n")[0] for group in
                                                             (CONFLICTS, FEDERAL, STATE_RULES, STATE_CHOICE, ANSWERED,
                                                              MOVED)])
        self.assertIn("\n" + ANSWERED + "\n", page)

    def test_gives_the_answered_question_its_title_as_its_heading_in_its_group(self):
        page = self.page("open-questions.md")
        self.assertEqual(re.findall(r"(?m)^### (.*)$", self.section(page, ANSWERED)), [ANSWERED_TITLE])

    def test_adds_the_sentence_on_the_answered_group_to_the_opening_paragraph_before_the_moved_one(self):
        self.assertIn("\n\n" + OPENING + " " + OPENING_ANSWERED + " " + OPENING_MOVED + "\n\n",
                      self.page("open-questions.md"))

    def test_shows_the_date_every_source_linked_each_row_linked_the_note_and_comment_links_under_the_old_title(self):
        section = self.section(self.page("open-questions.md"), ANSWERED)
        self.assertIn("\n".join([
            "### " + ANSWERED_TITLE,
            "",
            "- Answered on 2026-12-09",
            "- Source: [docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3](../domain/sources/ecfr/2026-10-14/"
            '42-cfr-431.221.xml#L3) "not to exceed 90 days"',
            "- Source: [docs/domain/cms-2454-ifc/2026-11094.xml:4](../domain/cms-2454-ifc/2026-11094.xml#L4) "
            '"30 calendar days"',
            "- Rows the answer changed or added: [hearing-request-period](fair-hearings.md#hearing-request-period), "
            "[notice-response-period](fair-hearings.md#notice-response-period)",
            "- Note: The ceiling is in [42 CFR 431.221(d)](https://www.ecfr.gov/current/title-42/section-431.221"
            "#p-431.221%28d%29).",
            comment_line("Is%20the%20time%20to%20ask%20for%20a%20hearing%20at%20most%2090%20days%3F"),
            "",
        ]), section)
        for absent in ("Why it is open", "Who can answer", "Rows it holds up"):
            with self.subTest(absent=absent):
                self.assertNotIn(absent, section)


if __name__ == "__main__":
    unittest.main()
