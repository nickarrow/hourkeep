"""Tests that a rule item sits in the topic file of its row's topic, as the Formats section of
docs/epics/0001-policy-corpus/design.md says under "The skill": the file's title is the ## heading its row stands
under in the extract. Full review 2026-10-29, mechanism note 4. The fixture is corpus_fixture.py's valid corpus with a
second topic added to the extract, holding one row. WorkingAnswerItemTest covers the item that restates a working
answer in an open question, as decision record 0023 sets out, which may stand in any topic file.
"""

from __future__ import annotations

import unittest

from corpus_fixture import (
    COUNTS_LINE, EXTRACT, EXTRACT_TEXT, OPEN_QUESTIONS, OPEN_TITLE, SKILL, TOPIC, TOPIC_TEXT, UNDERSTOOD_LINE,
    WORKING_ANSWER_GROUP, WORKING_ANSWER_ITEM, Corpus, CorpusTestCase, run_checker, skill_with, with_working_answer,
)

SECOND_TOPIC = "Who the requirement applies to"
SECOND_ROW = """
## Who the requirement applies to

### adult-group-member-is-an-applicable-individual

- Rule: An adult in the expansion group is an applicable individual.
- Citation: 42 CFR 435.119(d)
- Source: not stored, https://www.ecfr.gov/current/title-42/section-435.119
- Tier: regulation
- State election: no
- Verified: no
- Error direction: dangerous
- Recheck: eCFR amendment
"""
SECOND_ITEM = ("- An adult in the expansion group is an applicable individual.\n"
               "  [adult-group-member-is-an-applicable-individual] 42 CFR 435.119(d)\n")
SECOND_FILE = ".kiro/skills/medicaid-community-engagement/references/who-applies.md"
SECOND_LINK = ("- [Who applies](references/who-applies.md): who must meet the requirement. Read it before "
               "answering.\n")


def with_second_topic() -> Corpus:
    """The valid corpus with SECOND_ROW's topic in the extract and no rule item for its row yet."""
    corpus = Corpus()
    corpus.files[EXTRACT] = EXTRACT_TEXT + SECOND_ROW
    return corpus


class RuleItemTopicTest(CorpusTestCase):
    def test_a_rule_item_in_its_rows_topic_file_passes(self):
        corpus = with_second_topic()
        corpus.files[SKILL] = skill_with("\n## Precedence", SECOND_LINK + "\n## Precedence")
        corpus.files[SECOND_FILE] = "# " + SECOND_TOPIC + "\n\n## Who is an applicable individual\n\n" + SECOND_ITEM
        self.assertPasses(run_checker(corpus))

    def test_a_rule_item_in_another_topics_file_fails_at_the_item_and_is_not_counted(self):
        corpus = with_second_topic()
        corpus.files[TOPIC] = TOPIC_TEXT + "\n## Who is an applicable individual\n\n" + SECOND_ITEM
        line = corpus.files[TOPIC].split("\n").index(SECOND_ITEM.split("\n")[0]) + 1
        result = run_checker(corpus)
        self.assertFails(result, TOPIC, line, "adult-group-member-is-an-applicable-individual's row is under the topic "
                         "'Who the requirement applies to'")
        self.assertIn("not in the file titled 'Notices of noncompliance and fair hearings'", result.stdout)
        self.assertEqual(COUNTS_LINE.search(result.stdout).group(8), "2", result.stdout)


# Where the working-answer item stands when with_working_answer puts it at the end of the topic file, and where the
# Working answer line stands in the open questions.
ITEM_AT = (TOPIC_TEXT + WORKING_ANSWER_GROUP).count("\n") + 1
WORKING_AT = 15
NAMES_NO_QUESTION = "names no open question holding a working answer"


def item_with(old: str, new: str) -> str:
    """The working-answer item with its first `old` replaced by `new`. Fails loudly if `old` is not there."""
    if old not in WORKING_ANSWER_ITEM:
        raise AssertionError("fixture text not found: " + repr(old))
    return WORKING_ANSWER_ITEM.replace(old, new, 1)


class WorkingAnswerItemTest(CorpusTestCase):
    """The Formats under "The skill", as decision record 0023 changes them: a rule item that restates an open
    question's working answer opens with `Working answer, not published:` and ends with `Open question: ` and the
    question's title, read with the item's lines joined by single spaces. Each number before it is in the question's
    Working answer or Next step. Each working answer has exactly one such item, in any topic file, and the item is
    not counted among the skill items matched. With the skill absent, neither cross-check is made."""

    def test_a_working_answer_item_passes_and_is_not_counted(self):
        result = run_checker(with_working_answer())
        self.assertPasses(result)
        self.assertEqual(COUNTS_LINE.search(result.stdout).group(8), "2", result.stdout)
        self.assertNotIn("ends with [identifier] citation", result.stdout)

    def test_a_working_answer_item_in_another_topic_file_passes(self):
        corpus = with_working_answer(item=None)
        corpus.files[EXTRACT] = EXTRACT_TEXT + SECOND_ROW
        corpus.files[SKILL] = skill_with("\n## Precedence", SECOND_LINK + "\n## Precedence")
        corpus.files[SECOND_FILE] = ("# " + SECOND_TOPIC + "\n\n## Who is an applicable individual\n\n" + SECOND_ITEM
                                     + WORKING_ANSWER_GROUP + WORKING_ANSWER_ITEM)
        self.assertPasses(run_checker(corpus))

    def test_a_title_on_one_line_or_across_two_passes_when_joined(self):
        one_line = ("- Working answer, not published: HourKeep counts the 30 days as calendar days.\n"
                    "  Open question: " + OPEN_TITLE + "\n")
        for item in (WORKING_ANSWER_ITEM, one_line):
            with self.subTest(item=item):
                self.assertPasses(run_checker(with_working_answer(item=item)))

    def test_an_item_ending_with_no_open_questions_title_fails(self):
        for item in (item_with("Are the 30 days\n  calendar days?", "Are the 90 days\n  calendar days?"),
                     item_with("calendar days?\n", "calendar days\n"),
                     item_with("Open question: ", "Open questions: ")):
            with self.subTest(item=item):
                self.assertFails(run_checker(with_working_answer(item=item)), TOPIC, ITEM_AT,
                                 "a working-answer item ends with 'Open question: ' and the title")

    def test_an_item_naming_a_question_with_no_working_answer_fails(self):
        result = run_checker(with_working_answer(UNDERSTOOD_LINE))
        self.assertFails(result, TOPIC, ITEM_AT, "{!r} {}".format(OPEN_TITLE, NAMES_NO_QUESTION))

    def test_a_working_answer_no_item_restates_fails_at_the_working_answer(self):
        self.assertFails(run_checker(with_working_answer(item=None)), OPEN_QUESTIONS, WORKING_AT,
                         "the working answer of {!r} has no rule item in the skill's topic files".format(OPEN_TITLE))

    def test_a_second_item_for_one_working_answer_fails(self):
        corpus = with_working_answer(item=WORKING_ANSWER_ITEM + WORKING_ANSWER_ITEM)
        second = ITEM_AT + WORKING_ANSWER_ITEM.count("\n")
        self.assertFails(run_checker(corpus), TOPIC, second, "the working answer of {!r} has more than one rule item; "
                         "the first is at {}:{}".format(OPEN_TITLE, TOPIC, ITEM_AT))

    def test_a_number_not_in_the_working_answer_or_its_next_step_fails(self):
        result = run_checker(with_working_answer(item=item_with("within 30 calendar", "within 60 calendar")))
        self.assertFails(result, TOPIC, ITEM_AT,
                         "the number 60 is not in the Working answer or Next step of {!r}".format(OPEN_TITLE))
        # A number in the title, after Open question:, is not checked: 45 is in the question's heading and the
        # item's title, and in neither its Working answer nor its Next step.
        with self.subTest(number="in the title"):
            title = OPEN_TITLE.replace("30", "45")
            corpus = with_working_answer(item=item_with("Are the 30 days", "Are the 45 days"))
            corpus.files[OPEN_QUESTIONS] = corpus.files[OPEN_QUESTIONS].replace("### " + OPEN_TITLE, "### " + title)
            self.assertIn("### " + title + "\n", corpus.files[OPEN_QUESTIONS])
            result = run_checker(corpus)
            self.assertPasses(result)
            self.assertNotIn("the number 45", result.stdout)

    def test_a_number_that_is_only_in_the_working_answers_date_fails(self):
        # The fixture's Working answer is dated 2026-12-10, and 10 is in neither its words nor its Next step.
        result = run_checker(with_working_answer(item=item_with("within 30 calendar", "within 10 calendar")))
        self.assertFails(result, TOPIC, ITEM_AT,
                         "the number 10 is not in the Working answer or Next step of {!r}".format(OPEN_TITLE))

    def test_an_item_with_no_words_before_its_open_question_fails(self):
        item = "- Working answer, not published: Open question: " + OPEN_TITLE + "\n"
        self.assertFails(run_checker(with_working_answer(item=item)), TOPIC, ITEM_AT,
                         "a working-answer item has words before its open question")

    def test_an_absent_skill_skips_both_cross_checks(self):
        for item in (None, item_with("Are the 30 days", "Are the 90 days")):
            with self.subTest(item=item):
                corpus = with_working_answer(item=item)
                corpus.files[SKILL] = None
                result = run_checker(corpus)
                self.assertPasses(result)
                self.assertIn("the skill is absent", result.stdout)
        # The open questions' own lines are still checked.
        corpus = with_working_answer(UNDERSTOOD_LINE.replace("2026-12-10", "2026-02-30"), item=None)
        corpus.files[SKILL] = None
        self.assertFails(run_checker(corpus), OPEN_QUESTIONS, 13, "Understood's date '2026-02-30'")


if __name__ == "__main__":
    unittest.main()
