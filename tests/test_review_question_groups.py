"""Tests of how the open questions page groups the questions by why each is open: the five groups in their order,
each with its sentence, the conflicts first and the questions moved to the state facts last; which group a question
goes in, decided from a Moved line, then its reasons and then who can answer it; the opening paragraph's sentence on
the moved group and the date beside a moved question; file order within a group; an empty group left out; and every
question shown once. Every date the page gives beside a question is written month first. The owner
decided on 2026-10-22 that conflicts come first. AnsweredGroupTest adds a question a stored source answers, as
decision record 0022 sets out: its group, after the open groups and before the moved one, with its sentence, the
opening paragraph's sentence on it, and what an answered question shows. WorkingAnswerGroupTest adds questions holding
an understanding or a working answer, as decision record 0023 sets out: the group of those holding a working answer,
after the open groups and before the answered one, with its sentence, whatever their reasons; each understanding, the
working answer, its error direction and next step, labeled; an understanding with no working answer in its own group;
and the opening paragraph's sentence on the labels. The fixture is test_review_pages.py's with
the open questions below. Its wording is illustration, not a checked statement of any rule.
"""

from __future__ import annotations

import re
import unittest
from urllib.parse import quote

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
         "title, and comments on it go to the fact. The date beside each is the day HourKeep moved it to the state "
         "facts.\n")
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

    def test_a_silent_source_that_a_policy_person_can_answer_first_goes_to_the_federal_group(self):
        policy = question("Is the 80 hours a monthly floor?", "the sources are silent. The rule does not say.",
                          "a policy person")
        self.corpus.files[OPEN_QUESTIONS] = questions_text(QUESTIONS) + "\n" + policy
        self.corpus.write(self.root)
        page = self.page("open-questions.md")
        self.assertIn("\n### Is the 80 hours a monthly floor?\n", self.section(page, FEDERAL))
        self.assertNotIn("\n### Is the 80 hours a monthly floor?\n", self.section(page, STATE_RULES))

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
            "named under its old title. The date beside each is the day HourKeep marked it answered.\n")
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
            "- Answered on December 9, 2026",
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


# Questions holding the lines decision record 0023 lets an open question hold after its last Source: a conflict with
# two understandings, the first running onto a continuation line, and a working answer citing 42 CFR and the Federal
# Register; a federal question with a working answer and no understanding; and a conflict with an understanding and no
# working answer, which stays in its own group. The group the page gives the first two, and the sentence the opening
# paragraph gains.
WORKING_CONFLICT_TITLE = "Which day is the first of the 30?"
WORKING_CONFLICT_TEXT = question(
    WORKING_CONFLICT_TITLE, "the sources conflict. Two rules count differently.", "CMS") + "\n".join([
        "- Understood: 2026-12-10, from a synthetic call with vendors, November 2026: CMS said the first day is the",
        "  day after the date on the notice.",
        "- Understood: 2026-12-10, from a synthetic call with vendors, December 2026: CMS said it would not change "
        "that.",
        "- Working answer: 2026-12-10: HourKeep counts from the day after the date on the notice, under 42 CFR",
        "  435.558(a)(2) and 91 FR 39030.",
        "- Error direction: dangerous",
        "- Next step: Answer by the date printed on the letter, and call the office that sent it.",
        "- Note: Synthetic question.",
        "",
    ])
WORKING_FEDERAL_TITLE = "Is the notice a notice of action?"
WORKING_FEDERAL_TEXT = question(
    WORKING_FEDERAL_TITLE, "the sources are silent. The rule does not say.", "CMS") + "\n".join([
        "- Working answer: 2026-12-10: HourKeep treats the notice as a notice of action.",
        "- Error direction: burdensome",
        "- Next step: Ask for a fair hearing if you disagree with the notice.",
        "",
    ])
UNDERSTOOD_ONLY_TITLE = "Which synthetic text governs?"
UNDERSTOOD_ONLY_TEXT = question(
    UNDERSTOOD_ONLY_TITLE, "the sources conflict. Two synthetic texts differ.", "CMS") + "\n".join([
        "- Understood: 2026-12-10, from a synthetic call with vendors, December 2026: CMS said the first synthetic "
        "text governs.",
        "",
    ])
WORKING = ("## Open, with a working answer HourKeep acts on\n\nThese are still open. Until a published source settles "
           "each, HourKeep acts on the working answer shown, which its maintainer approved and CMS has not "
           "published.\n")
OPENING_WORKING = ("A group after the other open questions holds those on which HourKeep acts on a working answer "
                   "until a published source settles them, whatever their reasons, so a question whose sources "
                   "conflict may stand there. A working answer is what HourKeep does meanwhile, and an understanding "
                   "is what HourKeep's maintainer understood CMS to say where CMS did not publish it. The date beside "
                   "each is the day the maintainer approved its words. CMS has published neither, neither answers the "
                   "question, and anyone who can confirm or correct one can comment on it.")
UNDERSTOOD_LABEL = "- What HourKeep's maintainer understood CMS to say, not published by CMS ("
WORKING_ANSWER_LABEL = "- HourKeep's working answer, not published by CMS ("


def working_fixture():
    corpus = fixture()
    corpus.files[OPEN_QUESTIONS] = "\n".join([questions_text(QUESTIONS), WORKING_CONFLICT_TEXT, UNDERSTOOD_ONLY_TEXT,
                                              WORKING_FEDERAL_TEXT, ANSWERED_TEXT])
    return corpus


class WorkingAnswerGroupTest(GeneratorTestCase):
    corpus_factory = staticmethod(working_fixture)
    section = QuestionGroupsTest.section

    def rewrite(self, *texts: str) -> str:
        """The open questions page with the open questions file made of QUESTIONS and `texts`."""
        self.corpus.files[OPEN_QUESTIONS] = "\n".join((questions_text(QUESTIONS),) + texts)
        self.corpus.write(self.root)
        return self.page("open-questions.md")

    def test_puts_the_group_after_the_open_groups_and_before_the_answered_with_its_sentence(self):
        page = self.page("open-questions.md")
        self.assertEqual(re.findall(r"(?m)^## .*$", page), [group.split("\n")[0] for group in
                                                             (CONFLICTS, FEDERAL, STATE_RULES, STATE_CHOICE, WORKING,
                                                              ANSWERED, MOVED)])
        self.assertIn("\n" + WORKING + "\n", page)

    def test_a_question_holding_a_working_answer_goes_to_the_group_whatever_its_reasons_in_file_order(self):
        page = self.page("open-questions.md")
        self.assertEqual(re.findall(r"(?m)^### (.*)$", self.section(page, WORKING)),
                         [WORKING_CONFLICT_TITLE, WORKING_FEDERAL_TITLE])
        self.assertNotIn("\n### " + WORKING_CONFLICT_TITLE + "\n", self.section(page, CONFLICTS))

    def test_shows_what_an_open_question_shows_then_each_understanding_in_order_and_the_working_answer_labeled(self):
        section = self.section(self.page("open-questions.md"), WORKING)
        self.assertIn("\n".join([
            "### " + WORKING_CONFLICT_TITLE,
            "",
            "- Why it is open: the sources conflict. Two rules count differently.",
            "- Who can answer: CMS",
            "- Rows it holds up: [notice-response-period](fair-hearings.md#notice-response-period)",
            UNDERSTOOD_LABEL + "December 10, 2026, from a synthetic call with vendors, November 2026): CMS said the "
            "first day is the day after the date on the notice.",
            UNDERSTOOD_LABEL + "December 10, 2026, from a synthetic call with vendors, December 2026): CMS said it "
            "would not change that.",
            WORKING_ANSWER_LABEL + "December 10, 2026): HourKeep counts from the day after the date on the notice, "
            "under [42 CFR 435.558(a)(2)](https://www.ecfr.gov/current/title-42/section-435.558"
            "#p-435.558%28a%29%282%29) and [91 FR 39030](https://www.federalregister.gov/citation/91-FR-39030).",
            "- If this working answer were wrong: a person on Medicaid could do less than the rules ask of them.",
            "- What HourKeep tells a person to do: Answer by the date printed on the letter, and call the office that "
            "sent it.",
            comment_line(quote(WORKING_CONFLICT_TITLE, safe=":")),
            "",
        ]), section)

    def test_a_working_answer_with_no_understanding_shows_no_understanding(self):
        section = self.section(self.page("open-questions.md"), WORKING)
        self.assertIn("\n".join([
            "- Rows it holds up: [notice-response-period](fair-hearings.md#notice-response-period)",
            WORKING_ANSWER_LABEL + "December 10, 2026): HourKeep treats the notice as a notice of action.",
            "- If this working answer were wrong: a person on Medicaid could do more than the rules ask of them.",
            "- What HourKeep tells a person to do: Ask for a fair hearing if you disagree with the notice.",
            comment_line(quote(WORKING_FEDERAL_TITLE, safe=":")),
        ]), section)
        self.assertEqual(section.count(UNDERSTOOD_LABEL), 2)

    def test_an_understanding_with_no_working_answer_stays_in_its_group_shown_labeled(self):
        page = self.page("open-questions.md")
        conflicts = self.section(page, CONFLICTS)
        self.assertIn("\n".join([
            "### " + UNDERSTOOD_ONLY_TITLE,
            "",
            "- Why it is open: the sources conflict. Two synthetic texts differ.",
            "- Who can answer: CMS",
            "- Rows it holds up: [notice-response-period](fair-hearings.md#notice-response-period)",
            UNDERSTOOD_LABEL + "December 10, 2026, from a synthetic call with vendors, December 2026): CMS said the "
            "first synthetic text governs.",
            comment_line(quote(UNDERSTOOD_ONLY_TITLE, safe=":")),
            "",
        ]), conflicts)
        for absent in (WORKING_ANSWER_LABEL, "If this working answer were wrong", "What HourKeep tells a person"):
            with self.subTest(absent=absent):
                self.assertNotIn(absent, conflicts)

    def test_adds_the_sentence_on_the_labels_to_the_opening_paragraph_before_the_answered_one(self):
        self.assertIn("\n\n" + " ".join([OPENING, OPENING_WORKING, OPENING_ANSWERED, OPENING_MOVED]) + "\n\n",
                      self.page("open-questions.md"))

    def test_an_understanding_alone_gives_the_opening_sentence_and_no_group(self):
        page = self.rewrite(UNDERSTOOD_ONLY_TEXT)
        self.assertIn("\n\n" + " ".join([OPENING, OPENING_WORKING, OPENING_MOVED]) + "\n\n", page)
        self.assertNotIn(WORKING.split("\n")[0], page)

    def test_with_neither_line_the_page_has_no_group_and_no_sentence(self):
        page = self.rewrite(ANSWERED_TEXT)
        self.assertNotIn(OPENING_WORKING, page)
        self.assertNotIn(WORKING.split("\n")[0], page)
        self.assertNotIn("not published by CMS", page)


if __name__ == "__main__":
    unittest.main()
