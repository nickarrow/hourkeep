"""Tests of the generator of the review pages, scripts/build-review-pages.py and its package, scripts/review_pages/:
which pages it makes, a topic page's orientation, what each row, open question, moved question and state fact shows,
a row's source not stored yet, a row's link to each open question still open whose Raised names it, a question's
dates written month first, a choice fact's line naming both rows of its pair and the state's choice, how
citations of 42 and 28 CFR are linked, that its output depends only on the corpus, and --check. The fixture is
corpus_fixture.py's valid corpus, with an open questions file and a second group in its topic file added here. Its
wording is illustration, not a checked statement of any rule.
"""

from __future__ import annotations

import importlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import quote

from corpus_fixture import (
    CHECK_PAIR, COLORADO, RENEWAL_PAIR, TOPIC, TOPIC_HEADING, Corpus, git_environment, with_choice_pairs,
)

GENERATOR = Path(__file__).resolve().parent.parent / "scripts" / "build-review-pages.py"
REVIEW = "docs/review/"
OPEN_QUESTIONS = "docs/domain/open-questions.md"
FORM = "https://forms.gle/Tvs27CNLg6Jdip429"
REAL_CASE = "Never post or send anything about a real person's case."
# The Google Form with its "Which row, state fact or open question?" question, entry 399684664, filled in.
PREFILLED_FORM = ("https://docs.google.com/forms/d/e/1FAIpQLSfmdg1bA4lF_frlMIl8LGIjwUS0ymtHKcqar2aB_h0evB97yQ/viewform"
                  "?usp=pp_url&entry.399684664=")

# The topic file with its two rows in two groups, the second row first, so the page's order can only come from it.
# Its title is the extract's topic heading, as the checker requires.
TOPIC_TEXT = "# " + TOPIC_HEADING + """

The row in the extract wins wherever the two differ.

## Answering a notice

- You have 30 calendar days to respond to a notice of noncompliance.
  [notice-response-period] 42 CFR 435.558(a)(2); 91 FR 39030

## Asking for a hearing

- You can ask for a fair hearing within the time the state allows, never more than 90 days.
  [hearing-request-period] 42 CFR 431.221(d); eCFR 2026-10-14
"""

OPEN_QUESTIONS_TEXT = """# Open questions

Questions only CMS, a state or a policy person can answer.

### Are the 30 days calendar days?

- Why it is open: the sources are silent. The rule says calendar days for one period
  and not for the other.
- Who can answer: CMS
- Raised: 2026-10-17, by rows notice-response-period and hearing-request-period
- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"
- Note: Synthetic question.
"""


def fixture() -> Corpus:
    corpus = Corpus()
    corpus.files[TOPIC] = TOPIC_TEXT
    corpus.files[OPEN_QUESTIONS] = OPEN_QUESTIONS_TEXT
    return corpus


def load_generator():
    """The generator's package, scripts/review_pages/, for tests that call it directly."""
    scripts = str(GENERATOR.parent)
    if scripts not in sys.path:
        sys.path.insert(0, scripts)
    return importlib.import_module("review_pages")


def run_generator(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(GENERATOR), "--root", str(root)] + list(args), capture_output=True,
                          text=True, encoding="utf-8", env=git_environment())


class GeneratorTestCase(unittest.TestCase):
    """Writes the fixture to a temporary folder for each test, as self.root."""

    corpus_factory = staticmethod(fixture)

    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.corpus = self.corpus_factory()
        self.corpus.write(self.root)

    def pages(self, start_here=None, orientation=None) -> dict:
        """The pages the generator makes for the fixture, as text keyed by path from the repository root."""
        given = {name: value for name, value in (("start_here", start_here), ("orientation", orientation))
                 if value is not None}
        made = load_generator().build(self.root, **given)
        return {path: data.decode("utf-8") for path, data in made.items()}

    def page(self, name: str, start_here=None, orientation=None) -> str:
        return self.pages(start_here, orientation)[REVIEW + name]


class PagesTest(GeneratorTestCase):
    def test_makes_the_landing_page_one_page_per_topic_file_the_open_questions_and_the_state_facts(self):
        self.assertEqual(sorted(self.pages()), [REVIEW + "README.md", REVIEW + "fair-hearings.md",
                                               REVIEW + "open-questions.md", REVIEW + "state-facts.md"])

    def test_two_builds_give_identical_bytes(self):
        package = load_generator()
        self.assertEqual(package.build(self.root), package.build(self.root))

    def test_every_page_ends_with_one_newline(self):
        for path, text in self.pages().items():
            self.assertTrue(text.endswith("\n") and not text.endswith("\n\n"), path)

    def test_the_landing_page_links_every_other_page(self):
        readme = self.page("README.md")
        for name in ("fair-hearings.md", "open-questions.md", "state-facts.md"):
            self.assertIn("](" + name + ")", readme)

    def test_only_the_landing_page_links_the_plain_form_and_every_other_page_fills_in_the_name(self):
        pages = self.pages()
        self.assertIn("](" + FORM + ")", pages[REVIEW + "README.md"])
        for name in ("fair-hearings.md", "open-questions.md", "state-facts.md"):
            with self.subTest(page=name):
                self.assertNotIn(FORM, pages[REVIEW + name])
                self.assertIn("](" + PREFILLED_FORM, pages[REVIEW + name])

    def test_a_start_here_row_that_is_not_in_its_topic_file_stops_the_build(self):
        with self.assertRaises(ValueError) as raised:
            self.pages(start_here={"fair-hearings": ["no-such-row"]})
        self.assertIn("no-such-row", str(raised.exception))

    def test_more_than_20_start_here_rows_stop_the_build(self):
        # Decision record 0036: a topic's start-here rows are at most 20 (the close-out's second review, R2-4).
        rows = ["row-{}".format(number) for number in range(21)]
        with self.assertRaises(ValueError) as raised:
            self.pages(start_here={"fair-hearings": rows})
        self.assertIn("fair-hearings.md has 21 start-here rows, over the limit of 20", str(raised.exception))

    def test_a_start_here_row_named_twice_stops_the_build(self):
        rows = ["hearing-request-period", "notice-response-period", "hearing-request-period"]
        with self.assertRaises(ValueError) as raised:
            self.pages(start_here={"fair-hearings": rows})
        self.assertIn("start-here rows named more than once for the topic file fair-hearings.md: "
                      "hearing-request-period", str(raised.exception))

    def test_20_start_here_rows_each_named_once_pass_the_cap(self):
        # Twenty rows not in the topic file stop the build for that alone, so the cap lets 20 through.
        rows = ["row-{}".format(number) for number in range(20)]
        with self.assertRaises(ValueError) as raised:
            self.pages(start_here={"fair-hearings": rows})
        self.assertIn("start-here rows not in the topic file fair-hearings.md", str(raised.exception))


class CommandLineTest(GeneratorTestCase):
    def test_writes_the_pages_and_two_runs_give_identical_bytes(self):
        self.assertEqual(run_generator(self.root).returncode, 0)
        first = {path.name: path.read_bytes() for path in (self.root / REVIEW).iterdir()}
        self.assertEqual(sorted(first), ["README.md", "fair-hearings.md", "open-questions.md", "state-facts.md"])
        self.assertEqual(run_generator(self.root).returncode, 0)
        second = {path.name: path.read_bytes() for path in (self.root / REVIEW).iterdir()}
        self.assertEqual(first, second)
        self.assertEqual(first["fair-hearings.md"], load_generator().build(self.root)[REVIEW + "fair-hearings.md"])

    def test_check_exits_0_when_every_page_matches(self):
        run_generator(self.root)
        result = run_generator(self.root, "--check")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_check_exits_1_naming_each_page_that_differs_or_is_missing(self):
        run_generator(self.root)
        (self.root / REVIEW / "fair-hearings.md").write_text("edited by hand\n", encoding="utf-8")
        (self.root / REVIEW / "state-facts.md").unlink()
        result = run_generator(self.root, "--check")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(REVIEW + "fair-hearings.md", result.stdout)
        self.assertIn(REVIEW + "state-facts.md", result.stdout)
        self.assertNotIn(REVIEW + "open-questions.md", result.stdout)
        self.assertEqual((self.root / REVIEW / "fair-hearings.md").read_text(encoding="utf-8"), "edited by hand\n")
        self.assertFalse((self.root / REVIEW / "state-facts.md").exists())

    def test_check_writes_nothing_when_the_pages_are_absent(self):
        result = run_generator(self.root, "--check")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertFalse((self.root / REVIEW).exists())

    def test_a_bad_argument_exits_2(self):
        self.assertEqual(run_generator(self.root, "--no-such-option").returncode, 2)


def comment_line(name_in_url: str) -> str:
    return ("- Comment: [on GitHub](https://github.com/nickarrow/hourkeep/issues/new?template=row-review.yml&row="
            + name_in_url + "&title=Review:%20" + name_in_url + "), [on Google Forms (no account needed)]("
            + PREFILLED_FORM + name_in_url + "), [by email](mailto:policy@hourkeep.app?subject=Review:%20"
            + name_in_url + ")")


NOTICE_ROW = "\n".join([
    "### notice-response-period",
    "",
    "- The rule: A person has 30 calendar days to respond to a notice of noncompliance.",
    "- From: [42 CFR 435.558(a)(2)](https://www.ecfr.gov/current/title-42/section-435.558#p-435.558%28a%29%282%29)"
    "; [91 FR 39030](https://www.federalregister.gov/citation/91-FR-39030)",
    "- Source, not stored yet: [https://www.federalregister.gov/d/C1-2026-11094]"
    "(https://www.federalregister.gov/d/C1-2026-11094)",
    "- Can a state choose differently? No.",
    "- Waits on the open question: [Are the 30 days calendar days?](open-questions.md"
    "#are-the-30-days-calendar-days)",
    "- If this row were wrong: a person on Medicaid could do less than the rules ask of them.",
    "- Checked: not yet.",
    comment_line("notice-response-period"),
    "- Full row, with its sources and notes: [notice-response-period in the rule extract]"
    "(../domain/community-engagement-extract.md#notice-response-period)",
    "",
])


class TopicPageTest(GeneratorTestCase):
    def test_opens_with_the_topic_files_title_and_a_line_linking_the_landing_page(self):
        lines = self.page("fair-hearings.md").split("\n")
        self.assertEqual(lines[0], "# " + TOPIC_HEADING)
        self.assertEqual(lines[1], "")
        self.assertIn("generated from", lines[2].lower())
        self.assertIn("](README.md)", lines[2])

    def test_holds_the_topic_files_groups_in_order_each_with_its_rows_in_order(self):
        page = self.page("fair-hearings.md")
        order = [page.index(text) for text in ("## Answering a notice\n", "### notice-response-period\n",
                                               "## Asking for a hearing\n", "### hearing-request-period\n")]
        self.assertEqual(order, sorted(order))

    def test_shows_each_row_as_the_formats_say(self):
        self.assertIn(NOTICE_ROW, self.page("fair-hearings.md"))

    def test_a_row_a_state_can_choose_gives_the_choice_in_sentences(self):
        page = self.page("fair-hearings.md")
        self.assertIn("- Can a state choose differently? Yes. The state chooses the time allowed.\n"
                      "- If the state has not chosen: 90 days.\n", page)
        self.assertIn("- From: [42 CFR 431.221(d)](https://www.ecfr.gov/current/title-42/section-431.221"
                      "#p-431.221%28d%29); eCFR 2026-10-14\n", page)
        self.assertIn("- Checked: 2026-10-17 by an AI agent reading the stored text.\n", page)
        self.assertNotIn("not stored yet", page[page.index("### hearing-request-period\n"):])

    def test_has_no_start_here_section_when_its_topic_has_no_start_here_rows(self):
        self.assertNotIn("## Start here", self.page("fair-hearings.md"))

    def test_an_orientation_comes_before_start_here_with_each_row_identifier_in_it_linked(self):
        page = self.page("fair-hearings.md", start_here={"fair-hearings": ["notice-response-period"]},
                         orientation={"fair-hearings": "One term runs through this page, as notice-response-period "
                                                       "says."})
        orientation = ("\n\nOne term runs through this page, as [notice-response-period](fair-hearings.md"
                       "#notice-response-period) says.\n\n## Start here\n")
        self.assertIn(REAL_CASE + orientation, page)

    def test_an_orientation_comes_before_the_first_group_when_the_topic_has_no_start_here_rows(self):
        page = self.page("fair-hearings.md", orientation={"fair-hearings": "A short orientation."})
        self.assertIn(REAL_CASE + "\n\nA short orientation.\n\n## Answering a notice\n", page)

    def test_has_no_orientation_when_its_topic_has_none(self):
        self.assertIn(REAL_CASE + "\n\n## Answering a notice\n",
                      self.page("fair-hearings.md", orientation={"another-topic": "Not this page's."}))

    def test_a_row_links_each_open_question_whose_raised_names_it_by_its_anchor_in_file_order(self):
        self.corpus.files[OPEN_QUESTIONS] = OPEN_QUESTIONS_TEXT + SECOND_QUESTION_TEXT
        self.corpus.write(self.root)
        page = self.page("fair-hearings.md")
        hearing = page[page.index("### hearing-request-period\n"):]
        self.assertIn("\n".join([
            "- If the state has not chosen: 90 days.",
            "- Waits on the open question: [Are the 30 days calendar days?](open-questions.md"
            "#are-the-30-days-calendar-days)",
            "- Waits on the open question: [May an appeals entity hear the case?](open-questions.md"
            "#may-an-appeals-entity-hear-the-case)",
            "- If this row were wrong:",
        ]), hearing)
        notice = page[page.index("### notice-response-period\n"):page.index("### hearing-request-period\n")]
        self.assertEqual(notice.count("- Waits on the open question: "), 1)

    def test_the_link_finds_a_question_shown_under_its_plain_question_by_its_titles_anchor(self):
        self.corpus.files[OPEN_QUESTIONS] = OPEN_QUESTIONS_TEXT.replace(
            "- Why it is open:", "- Plain question: Do both periods count weekends?\n"
                                 "- Summary: A synthetic summary. It says nothing.\n- Why it is open:")
        self.corpus.write(self.root)
        self.assertIn("- Waits on the open question: [Are the 30 days calendar days?](open-questions.md"
                      "#are-the-30-days-calendar-days)\n", self.page("fair-hearings.md"))
        self.assertIn('### <a id="are-the-30-days-calendar-days"></a>Do both periods count weekends?\n',
                      self.page("open-questions.md"))

    def test_a_row_no_question_still_open_names_has_no_such_line(self):
        """Pins the output only: a valid corpus gives a moved or answered question no Raised field, so the moved and
        answered questions here hold none, and the test passes whether or not raised_by keeps to questions still
        open."""
        self.corpus.files[OPEN_QUESTIONS] = MOVED_QUESTION_TEXT + ANSWERED_RAISING_TEXT
        self.corpus.write(self.root)
        self.assertNotIn("Waits on the open question", self.page("fair-hearings.md"))


class NotStoredLinesTest(unittest.TestCase):
    def test_gives_a_line_for_each_source_not_stored_and_none_for_a_stored_one(self):
        load_generator()
        rows = importlib.import_module("corpus_check.rows")
        pages = importlib.import_module("review_pages.pages")
        row = rows.Row("synthetic-row", 1)
        for value in ("not stored, https://example.org/first", "docs/domain/stored.txt:1 \"words\"",
                      "not stored, https://example.org/second"):
            row.fields.append(rows.Field("Source", value, 1))
        self.assertEqual(pages.not_stored_lines(row), [
            "- Source, not stored yet: [https://example.org/first](https://example.org/first)",
            "- Source, not stored yet: [https://example.org/second](https://example.org/second)"])


class MonthFirstTest(unittest.TestCase):
    """links.month_first on its own: quotations in the checker's QUOTATION_MARKS, and each guard of ISO_DATE."""

    def setUp(self) -> None:
        self.month_first = load_generator().links.month_first

    def test_a_date_in_curly_quotes_stays_and_one_after_them_is_written_month_first(self):
        self.assertEqual(self.month_first("curly \u201cletter of 2026-12-09\u201d said 2026-12-10"),
                         "curly \u201cletter of 2026-12-09\u201d said December 10, 2026")

    def test_a_date_in_straight_quotes_stays_and_one_after_them_is_written_month_first(self):
        self.assertEqual(self.month_first('straight "letter of 2026-12-09" said 2026-12-10'),
                         'straight "letter of 2026-12-09" said December 10, 2026')

    def test_a_stray_inch_mark_opens_no_quotation(self):
        self.assertEqual(self.month_first('a 12" ruler bought 2026-12-09 and "quoted 2026-12-10"'),
                         'a 12" ruler bought December 9, 2026 and "quoted 2026-12-10"')

    def test_a_mark_nothing_closes_opens_no_quotation(self):
        for text, want in (('a " stray mark, then 2026-12-09', 'a " stray mark, then December 9, 2026'),
                           ("a \u201c stray mark, then 2026-12-09", "a \u201c stray mark, then December 9, 2026")):
            with self.subTest(text=text):
                self.assertEqual(self.month_first(text), want)

    def test_a_quotation_at_the_very_start_keeps_its_date(self):
        self.assertEqual(self.month_first('"quoted 2026-12-09" then 2026-12-10'),
                         '"quoted 2026-12-09" then December 10, 2026')

    def test_a_date_touching_a_letter_a_hyphen_or_a_full_stop_stays_as_written(self):
        for text in ("x2026-12-09 x", "v-2026-12-09 x", "a.2026-12-09 x", "x 2026-12-09x", "x 2026-12-09-x",
                     "x 2026-12-09.txt"):
            with self.subTest(text=text):
                self.assertEqual(self.month_first(text), text)


class OpenQuestionsPageTest(GeneratorTestCase):
    def test_gives_each_question_with_why_it_is_open_who_can_answer_its_rows_and_comment_links(self):
        page = self.page("open-questions.md")
        heading = "Are the 30 days calendar days?"
        self.assertIn("\n### " + heading + "\n", page)
        self.assertNotIn("\n## " + heading + "\n", page)
        self.assertIn("- Why it is open: the sources are silent. The rule says calendar days for one period and not "
                      "for the other.\n", page)
        self.assertIn("- Who can answer: CMS\n", page)
        self.assertIn("- Rows it holds up: [notice-response-period](fair-hearings.md#notice-response-period), "
                      "[hearing-request-period](fair-hearings.md#hearing-request-period)\n", page)
        self.assertIn(comment_line("Are%20the%2030%20days%20calendar%20days%3F") + "\n", page)

    def test_a_moved_question_gives_its_old_title_the_facts_name_as_text_and_comment_links_carrying_it(self):
        self.corpus.files[OPEN_QUESTIONS] = OPEN_QUESTIONS_TEXT + MOVED_QUESTION_TEXT
        self.corpus.write(self.root)
        page = self.page("open-questions.md")
        self.assertIn(MOVED_SECTION, page)
        section = page[page.index("### Which path did Colorado take?\n"):]
        for absent in ("Why it is open", "Who can answer", "Rows it holds up", "](fair-hearings.md"):
            with self.subTest(absent=absent):
                self.assertNotIn(absent, section)

    def test_why_it_is_open_names_a_state_fact_as_text(self):
        self.corpus.files[OPEN_QUESTIONS] = OPEN_QUESTIONS_TEXT.replace(
            "  and not for the other.\n",
            "  and not for the other. Colorado's part moved on 2026-10-23 to the state fact co:\n"
            "  notice-response-period.\n")
        self.corpus.write(self.root)
        self.assertIn("- Why it is open: the sources are silent. The rule says calendar days for one period and not "
                      "for the other. Colorado's part moved on October 23, 2026 to the state fact co: "
                      "notice-response-period.\n", self.page("open-questions.md"))

    def test_writes_each_date_in_a_questions_text_month_first_and_leaves_quotes_paths_and_titles_as_written(self):
        self.corpus.files[OPEN_QUESTIONS] = DATED_QUESTION_TEXT
        self.corpus.write(self.root)
        page = self.page("open-questions.md")
        self.assertIn("\n### Was the bulletin of 2026-11-18 the last word?\n", page)
        self.assertIn("- Why it is open: the sources are silent. CMS's bulletin of November 18, 2026, stored in "
                      "cib-2026-11-18.txt and docs/2026-11-18/ledger.md, says nothing of it. (Corrected December 9, "
                      '2026: said "the bulletin of 2026-11-18 settles it".) A date that is no day, 2026-02-30, '
                      "stays.\n", page)
        self.assertIn("- Who can answer: CMS, asked on January 5, 2027\n", page)
        self.assertIn(comment_line(quote("Was the bulletin of 2026-11-18 the last word?", safe=":")), page)

    def test_writes_a_date_month_first_in_each_other_field_the_page_shows(self):
        self.corpus.files[OPEN_QUESTIONS] = DATED_QUESTION_TEXT
        self.corpus.write(self.root)
        page = self.page("open-questions.md")
        self.assertIn("\nCMS spoke on December 1, 2026 and said nothing more.\n", page)
        self.assertIn("\nHourKeep's working answer: HourKeep counts from December 2, 2026.", page)
        self.assertIn("(December 10, 2026, from a call of November 20, 2026, November 2026): ", page)
        self.assertIn("November 2026): CMS said the period ends on January 31, 2027.\n", page)
        self.assertIn("- What HourKeep's maintainer understood CMS to say, not published by CMS: said on November 21, "
                      "2026 by a caller\n", page)
        self.assertIn("- HourKeep's working answer, not published by CMS (December 10, 2026): HourKeep counts the "
                      "period as ending on February 28, 2027.\n", page)
        self.assertIn("- HourKeep's working answer, not published by CMS: from December 12, 2026, HourKeep counts "
                      "calendar days\n", page)
        self.assertIn("- What HourKeep tells a person to do: Answer by March 31, 2027 and ask the agency.\n", page)
        self.assertIn("- Note: Settled by the letter of December 13, 2026.\n", page)


# A question whose part moved to the state facts, and the section the open questions page gives it.
MOVED_QUESTION_TEXT = """
### Which path did Colorado take?

- Moved: 2026-10-23, to the state fact co: notice-response-period.
"""
MOVED_SECTION = "\n".join([
    "### Which path did Colorado take?",
    "",
    "- Moved on October 23, 2026 to the state fact `co: notice-response-period`",
    comment_line("co:%20notice-response-period"),
    "",
])
# A second open question raised by one of the rows, and an answered question raised by both, which links no row.
SECOND_QUESTION_TEXT = """
### May an appeals entity hear the case?

- Why it is open: the sources are silent. The rule does not say.
- Who can answer: CMS
- Raised: 2026-10-17, by row hearing-request-period
- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"
"""
ANSWERED_RAISING_TEXT = """
### Is the time to ask for a hearing at most 90 days?

- Answered: 2026-12-09
- Rows: hearing-request-period
- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"
"""
# A question whose title, Why it is open and Who can answer hold dates: in prose, in a file name and a path, inside a
# quotation, and one that is no day. Then a bare date in each other field the page shows: a question's Summary and
# Plain working answer, an understanding's event and text and one not in the checker's form, its Working answer's
# text, its Next step, a second question's Working answer not in the checker's form, and an answered question's Note.
DATED_QUESTION_TEXT = """# Open questions

Synthetic questions.

### Was the bulletin of 2026-11-18 the last word?

- Why it is open: the sources are silent. CMS's bulletin of 2026-11-18, stored in cib-2026-11-18.txt and
  docs/2026-11-18/ledger.md, says nothing of it. (Corrected 2026-12-09: said "the bulletin of 2026-11-18 settles
  it".) A date that is no day, 2026-02-30, stays.
- Who can answer: CMS, asked on 2027-01-05
- Raised: 2026-10-17, by row notice-response-period
- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"

### When does the period end?

- Plain question: When does the period end for a person?
- Summary: CMS spoke on 2026-12-01 and said nothing more.
- Plain working answer: HourKeep counts from 2026-12-02. This answer is HourKeep's own, not published by CMS, and
  gives way when CMS or another source publishes an answer.
- Why it is open: the sources are silent. The rule does not say.
- Who can answer: CMS
- Raised: 2026-10-17, by row notice-response-period
- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"
- Understood: 2026-12-10, from a call of 2026-11-20, November 2026: CMS said the period ends on 2027-01-31.
- Understood: said on 2026-11-21 by a caller
- Working answer: 2026-12-10: HourKeep counts the period as ending on 2027-02-28.
- Error direction: burdensome
- Next step: Answer by 2027-03-31 and ask the agency.

### Does a working answer in no form keep its dates?

- Why it is open: the sources are silent. The rule does not say.
- Who can answer: CMS
- Raised: 2026-10-17, by row hearing-request-period
- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"
- Working answer: from 2026-12-12, HourKeep counts calendar days

### Was the period settled?

- Answered: 2026-12-09
- Rows: hearing-request-period
- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"
- Note: Settled by the letter of 2026-12-13.
"""


class StateFactsPageTest(GeneratorTestCase):
    def test_gives_each_fact_by_state_the_federal_default_first(self):
        page = self.page("state-facts.md")
        self.assertLess(page.index("## Federal default\n"), page.index("## Colorado\n"))

    def test_shows_each_fact_as_the_formats_say(self):
        self.corpus.states[COLORADO]["facts"][0]["note"] = "A synthetic note."
        self.corpus.write(self.root)
        fact = "\n".join([
            "### notice-response-period",
            "",
            "- The row: [notice-response-period](fair-hearings.md#notice-response-period)",
            "- Where it applies: after a notice of noncompliance",
            "- The value: 30 calendar days",
            "- Counts from: the day the notice is received",
            "- Status: known",
            "- From: [42 CFR 435.558(a)(2)](https://www.ecfr.gov/current/title-42/section-435.558"
            "#p-435.558%28a%29%282%29); [91 FR 39030](https://www.federalregister.gov/citation/91-FR-39030)",
            "- Checked: 2026-10-17 by an AI agent reading the stored text.",
            "- Name to give in a comment: `co: notice-response-period`",
            comment_line("co:%20notice-response-period"),
            "",
            "<details>",
            "<summary>Notes for checking</summary>",
            "",
            "A synthetic note.",
            "",
            "</details>",
            "",
        ])
        page = self.page("state-facts.md")
        self.assertIn(fact, page[page.index("## Colorado\n"):])

    def test_a_choice_fact_says_after_its_value_which_of_the_two_rows_the_state_takes(self):
        self.corpus = with_choice_pairs(self.corpus)
        fact = dict(self.corpus.states[COLORADO]["facts"][0], row=RENEWAL_PAIR[0], choice=RENEWAL_PAIR[1])
        self.corpus.states[COLORADO]["facts"].append(fact)
        self.corpus.write(self.root)
        page = self.page("state-facts.md")
        self.assertIn("- The value: 30 calendar days\n- Which of the two rows: the state sends the notice with the "
                      "renewal form, [renewal-notice-with-renewal-form](fair-hearings.md#renewal-notice-with-renewal-"
                      "form), or the state sends the notice after the renewal form, [renewal-notice-after-renewal-"
                      "form-period](fair-hearings.md#renewal-notice-after-renewal-form-period). The state's choice: "
                      "the state sends the notice after the renewal form.\n- Counts from: ", page)
        self.assertEqual(page.count("- Which of the two rows: "), 1)

    def test_the_choice_line_names_both_rows_of_the_pair_in_words_each_linked_then_the_states_choice(self):
        pages = {identifier: "fair-hearings" for identifier in RENEWAL_PAIR + CHECK_PAIR}
        renewal = ("the state sends the notice with the renewal form, [{0}](fair-hearings.md#{0}), or the state "
                   "sends the notice after the renewal form, [{1}](fair-hearings.md#{1}).").format(*RENEWAL_PAIR)
        check = ("the state sends the notice straight after its data check, [{0}](fair-hearings.md#{0}), or the "
                 "state asks for information before sending the notice, [{1}](fair-hearings.md#{1})."
                 ).format(*CHECK_PAIR)
        reschedule = ("the state moves renewals already scheduled in 2027 earlier, [{0}]({2}#{0}), or the state "
                      "keeps renewals already scheduled in 2027 where they are, [{1}]({2}#{1}).").format(
                          "reschedule-2027-renewals-to-six-months", "keep-scheduled-2027-renewals",
                          "../domain/community-engagement-extract.md")
        cases = [
            (RENEWAL_PAIR[0], RENEWAL_PAIR[0], renewal + " The state's choice: the state sends the notice with the "
                                                         "renewal form."),
            (RENEWAL_PAIR[0], RENEWAL_PAIR[1], renewal + " The state's choice: the state sends the notice after the "
                                                         "renewal form."),
            (RENEWAL_PAIR[0], "not published", renewal + " The state's choice: not published."),
            (RENEWAL_PAIR[0], "not applicable", renewal + " The state's choice: not applicable."),
            (CHECK_PAIR[0], CHECK_PAIR[1], check + " The state's choice: the state asks for information before "
                                                   "sending the notice."),
            ("reschedule-2027-renewals-to-six-months", "keep-scheduled-2027-renewals",
             reschedule + " The state's choice: the state keeps renewals already scheduled in 2027 where they are."),
            (RENEWAL_PAIR[0], "no-such-choice", renewal + " The state's choice: no-such-choice."),
            ("notice-response-period", RENEWAL_PAIR[0], RENEWAL_PAIR[0]),
        ]
        choice_line = load_generator().pages.choice_line
        for row, choice, words in cases:
            with self.subTest(row=row, choice=choice):
                self.assertEqual(choice_line(row, choice, pages), "- Which of the two rows: " + words)

    def test_checked_takes_the_rows_wording(self):
        self.corpus.states[COLORADO]["facts"][0]["checked"] = "2026-10-18, ledger L5-3, by A. Reviewer"
        self.corpus.write(self.root)
        page = self.page("state-facts.md")
        self.assertIn("- Checked: " + load_generator().links.checked("2026-10-18, ledger L5-3, by A. Reviewer") + "\n",
                      page)

    def test_opens_by_defining_the_three_statuses_before_the_first_state(self):
        page = self.page("state-facts.md")
        definitions = "\n".join([
            "Each fact's status says how its value is known:",
            "",
            "- known: a source states the value.",
            "- inferred: the value is worked out from what a source does say, and its note says from what.",
            "- not published: no source found publishes the value, and its note says where and when the search ran.",
            "",
            "A part of a fact, such as what a period counts from, may be not published while the rest is known.",
            "",
        ])
        self.assertIn(definitions, page)
        self.assertLess(page.index(definitions), page.index("## Federal default\n"))


MANIFEST = {"sources": [
    {"path": "docs/domain/sources/cms/smd-26-001.pdf", "cited_url": "https://example.gov/smd26001.pdf",
     "retrievals": [{"served_url": "https://example.gov/served-smd.pdf"}]},
    {"path": "docs/domain/sources/cms/smd-26-006.pdf", "cited_url": "https://example.gov/smd26006.pdf",
     "retrievals": [{"served_url": "https://example.gov/served-smd26006.pdf"}]},
    {"path": "docs/domain/sources/colorado/10-ccr-2505-10-8.000-effective-2026-07-10.pdf",
     "cited_url": "not recorded", "retrievals": [{"served_url": "https://example.gov/8.000.pdf"}]},
    {"path": "docs/domain/sources/colorado/10-ccr-2505-10-8.100-draft-2026-09-28.pdf",
     "cited_url": "not recorded", "retrievals": [{"served_url": "https://example.gov/draft-8.100.pdf"}]},
    {"path": "docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html",
     "cited_url": "https://example.gov/sec1396a.htm", "retrievals": [{"served_url": "https://example.gov/1396a.htm"}]},
    {"path": "docs/domain/sources/govinfo/50-usc-1621-2024-edition-2026-11-14.html",
     "cited_url": "https://example.gov/sec1621.htm", "retrievals": [{"served_url": "https://example.gov/1621.htm"}]},
    {"path": "docs/domain/sources/govinfo/26-usc-152-2024-edition-2026-11-14.html",
     "cited_url": "https://example.gov/sec152.htm", "retrievals": [{"served_url": "https://example.gov/152.htm"}]},
    {"path": "docs/domain/sources/govinfo/7-usc-2015-2024-edition-2026-12-01.html",
     "cited_url": "https://example.gov/sec2015.htm", "retrievals": [{"served_url": "https://example.gov/2015.htm"}]},
    {"path": "docs/domain/sources/govinfo/20-usc-1001-2024-edition-2026-12-01.html",
     "cited_url": "https://example.gov/sec1001.htm", "retrievals": [{"served_url": "https://example.gov/1001.htm"}]},
    {"path": "docs/domain/sources/govinfo/29-usc-3102-2024-edition-2026-12-01.html",
     "cited_url": "https://example.gov/sec3102.htm", "retrievals": [{"served_url": "https://example.gov/3102.htm"}]},
    {"path": "docs/domain/sources/govinfo/19-usc-2296-2024-edition-2026-12-01.html",
     "cited_url": "https://example.gov/sec2296.htm", "retrievals": [{"served_url": "https://example.gov/2296.htm"}]},
    {"path": "docs/domain/sources/govinfo/26-usc-45r-2024-edition-2026-12-08.html",
     "cited_url": "https://example.gov/sec45R.htm", "retrievals": [{"served_url": "https://example.gov/45R.htm"}]},
    {"path": "docs/domain/sources/govinfo/26-usc-5000a-2024-edition-2026-12-02.html",
     "cited_url": "https://example.gov/sec5000A.htm", "retrievals": [{"served_url": "https://example.gov/5000A.htm"}]},
    {"path": "docs/domain/sources/cms/faq-93181-2026-12-15.html", "cited_url": "https://example.gov/faq93181",
     "retrievals": [{"served_url": "https://example.gov/served-faq93181"}]},
    {"path": "docs/domain/sources/cms/magi-verification-plan-supplement-ce-2026-12-16.pdf",
     "cited_url": "https://example.gov/supplement.pdf",
     "retrievals": [{"served_url": "https://example.gov/served-supplement.pdf"}]},
    {"path": "docs/domain/sources/cms/sample-ferpa-consent-form-and-faqs-2026-11-12.pdf",
     "cited_url": "https://example.gov/ferpa.pdf",
     "retrievals": [{"served_url": "https://example.gov/served-ferpa.pdf"}]},
    {"path": "docs/domain/sources/cms/cib-2026-11-18.pdf", "cited_url": "https://example.gov/cib11182026.pdf",
     "retrievals": [{"served_url": "https://example.gov/served-cib11182026.pdf"}]},
    {"path": "docs/domain/sources/cms/cib-2025-12-08.pdf", "cited_url": "https://example.gov/cib12082025.pdf",
     "retrievals": [{"served_url": "https://example.gov/served-cib12082025.pdf"}]},
    {"path": "docs/domain/sources/cms/cib-2026-12-18.pdf", "cited_url": "https://example.gov/cib12182026.pdf",
     "retrievals": [{"served_url": "https://example.gov/served-cib12182026.pdf"}]},
    {"path": "docs/domain/sources/cms/key-functional-reqs-ce-2026-11-12.pdf",
     "cited_url": "https://example.gov/kfr.pdf", "retrievals": [{"served_url": "https://example.gov/served-kfr.pdf"}]},
    {"path": "docs/domain/sources/cms/ce-requirement-ifc-deck-2026-07-27.pdf",
     "cited_url": "https://example.gov/ifc-deck.pdf",
     "retrievals": [{"served_url": "https://example.gov/served-ifc-deck.pdf"}]},
    {"path": "docs/domain/sources/cms/elig-redet-section-71107-deck-2026-04-03.pdf",
     "cited_url": "https://example.gov/71107-deck.pdf",
     "retrievals": [{"served_url": "https://example.gov/served-71107-deck.pdf"}]},
    {"path": "docs/domain/sources/cms/sdis-elig-transcript-2026-11-20.pdf",
     "cited_url": "https://example.gov/sdis-transcript.pdf",
     "retrievals": [{"served_url": "https://example.gov/served-sdis-transcript.pdf"}]},
]}


class CitationLinkTest(unittest.TestCase):
    def assertLinks(self, citation: str, expected: str, manifest=None) -> None:
        links = load_generator().links
        self.assertEqual(links.cite(citation, MANIFEST if manifest is None else manifest), expected)

    def test_links_each_kind_of_part_and_leaves_the_rest_as_text(self):
        cases = [
            ("42 CFR 435.558(a)(1)",
             "[42 CFR 435.558(a)(1)](https://www.ecfr.gov/current/title-42/section-435.558#p-435.558%28a%29%281%29)"),
            ("42 CFR 435.558(c)(1)(i)(A)-(C)",
             "[42 CFR 435.558(c)(1)(i)(A)-(C)](https://www.ecfr.gov/current/title-42/section-435.558"
             "#p-435.558%28c%29%281%29%28i%29%28A%29)"),
            ("Preamble to 42 CFR 435.558(b)(1)",
             "Preamble to [42 CFR 435.558(b)(1)](https://www.ecfr.gov/current/title-42/section-435.558"
             "#p-435.558%28b%29%281%29)"),
            ("42 CFR 431.211", "[42 CFR 431.211](https://www.ecfr.gov/current/title-42/section-431.211)"),
            ("28 CFR 35.108(a)(1)",
             "[28 CFR 35.108(a)(1)](https://www.ecfr.gov/current/title-28/section-35.108#p-35.108%28a%29%281%29)"),
            ("28 CFR 35.108", "[28 CFR 35.108](https://www.ecfr.gov/current/title-28/section-35.108)"),
            ("44 CFR 206.32(f)",
             "[44 CFR 206.32(f)](https://www.ecfr.gov/current/title-44/section-206.32#p-206.32%28f%29)"),
            ("29 CFR 500.20(s)(1)",
             "[29 CFR 500.20(s)(1)](https://www.ecfr.gov/current/title-29/section-500.20#p-500.20%28s%29%281%29)"),
            ("34 CFR 668.2(b)",
             "[34 CFR 668.2(b)](https://www.ecfr.gov/current/title-34/section-668.2#p-668.2%28b%29)"),
            ("34 CFR 99.30(a)",
             "[34 CFR 99.30(a)](https://www.ecfr.gov/current/title-34/section-99.30#p-99.30%28a%29)"),
            ("34 CFR 99.3", "[34 CFR 99.3](https://www.ecfr.gov/current/title-34/section-99.3)"),
            ("45 CFR 84.68(b)(7)(i)",
             "[45 CFR 84.68(b)(7)(i)](https://www.ecfr.gov/current/title-45/section-84.68"
             "#p-84.68%28b%29%287%29%28i%29)"),
            ("45 CFR 92.205", "[45 CFR 92.205](https://www.ecfr.gov/current/title-45/section-92.205)"),
            ("26 CFR 1.61-2(a)(1)",
             "[26 CFR 1.61-2(a)(1)](https://www.ecfr.gov/current/title-26/section-1.61-2#p-1.61-2%28a%29%281%29)"),
            ("26 CFR 1.61-2(b)",
             "[26 CFR 1.61-2(b)](https://www.ecfr.gov/current/title-26/section-1.61-2#p-1.61-2%28b%29)"),
            ("26 CFR 1.61-2(b); eCFR 2026-12-10",
             "[26 CFR 1.61-2(b)](https://www.ecfr.gov/current/title-26/section-1.61-2#p-1.61-2%28b%29); "
             "eCFR 2026-12-10"),
            ("126 CFR 1.61-2(b)", "126 CFR 1.61-2(b)"),
            ("134 CFR 99.30(a)", "134 CFR 99.30(a)"),
            ("145 CFR 92.205", "145 CFR 92.205"),
            ("144 CFR 206.32(f)", "144 CFR 206.32(f)"),
            ("129 CFR 500.20(s)(1)", "129 CFR 500.20(s)(1)"),
            ("91 FR 39030-39031", "[91 FR 39030-39031](https://www.federalregister.gov/citation/91-FR-39030)"),
            ("CMS SMD 26-001, pp. 4, 8", "[CMS SMD 26-001](https://example.gov/smd26001.pdf), pp. 4, 8"),
            ("CMS SMD 26-006, p. 2", "[CMS SMD 26-006](https://example.gov/smd26006.pdf), p. 2"),
            ("CMS SMD 26-002, p. 2", "CMS SMD 26-002, p. 2"),
            ("CMS SMD 26-0011, p. 2", "CMS SMD 26-0011, p. 2"),
            ("10 CCR 2505-10 8.057.4.B.1", "[10 CCR 2505-10 8.057.4.B.1](https://example.gov/8.000.pdf)"),
            ("SSA 1902(e)(14)(L)(ii)",
             "[SSA 1902(e)(14)(L)(ii)](https://www.ssa.gov/OP_Home/ssact/title19/1902.htm)"),
            ("SSA 1614(a)(3)(A)",
             "[SSA 1614(a)(3)(A)](https://www.ssa.gov/OP_Home/ssact/title16b/1614.htm)"),
            ("SSA 1903(a)", "SSA 1903(a)"),
            ("SSA 16140", "SSA 16140"),
            ("Pub. L. 119-21, sec. 71107", "[Pub. L. 119-21](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/"
             "PLAW-119publ21.htm), sec. 71107"),
            ("Pub. L. 119-211, sec. 3", "Pub. L. 119-211, sec. 3"),
            ("42 U.S.C. 1396a(a)(10)(A)(i)(I)",
             "[42 U.S.C. 1396a(a)(10)(A)(i)(I)](https://example.gov/sec1396a.htm)"),
            ("42 U.S.C. 1396a-1", "42 U.S.C. 1396a-1"),
            ("42 U.S.C. 1396b(a)", "42 U.S.C. 1396b(a)"),
            ("50 U.S.C. 1621(a)", "[50 U.S.C. 1621(a)](https://example.gov/sec1621.htm)"),
            ("50 U.S.C. 1622(d)", "50 U.S.C. 1622(d)"),
            ("26 U.S.C. 1621(a)", "26 U.S.C. 1621(a)"),
            ("26 U.S.C. 152(d)(2)", "[26 U.S.C. 152(d)(2)](https://example.gov/sec152.htm)"),
            ("26 U.S.C. 151(d)(5)", "26 U.S.C. 151(d)(5)"),
            ("26 U.S.C. 45R(d)(5)(B)", "[26 U.S.C. 45R(d)(5)(B)](https://example.gov/sec45R.htm)"),
            ("26 U.S.C. 5000A(f)(1)(A)", "[26 U.S.C. 5000A(f)(1)(A)](https://example.gov/sec5000A.htm)"),
            ("26 U.S.C. 36B(d)(2)(B)", "26 U.S.C. 36B(d)(2)(B)"),
            ("29 U.S.C. 45R(d)(5)(B)", "29 U.S.C. 45R(d)(5)(B)"),
            ("126 U.S.C. 45R(d)(5)(B)", "126 U.S.C. 45R(d)(5)(B)"),
            ("34 U.S.C. 5000A(f)", "34 U.S.C. 5000A(f)"),
            ("7 U.S.C. 1396a(a)", "7 U.S.C. 1396a(a)"),
            ("7 U.S.C. 2015(d)(4)(N)", "[7 U.S.C. 2015(d)(4)(N)](https://example.gov/sec2015.htm)"),
            ("7 U.S.C. 2016(a)", "7 U.S.C. 2016(a)"),
            ("7 U.S.C. 1001(a)", "7 U.S.C. 1001(a)"),
            ("20 U.S.C. 1001(a)(1)", "[20 U.S.C. 1001(a)(1)](https://example.gov/sec1001.htm)"),
            ("20 U.S.C. 1003(13)", "20 U.S.C. 1003(13)"),
            ("20 U.S.C. 2015(d)", "20 U.S.C. 2015(d)"),
            ("29 U.S.C. 3102(52)", "[29 U.S.C. 3102(52)](https://example.gov/sec3102.htm)"),
            ("29 U.S.C. 3152(d)", "29 U.S.C. 3152(d)"),
            ("29 U.S.C. 1001(b)", "29 U.S.C. 1001(b)"),
            ("19 U.S.C. 2296", "19 U.S.C. 2296"),
            ("150 U.S.C. 1621(a)", "150 U.S.C. 1621(a)"),
            ("126 U.S.C. 152", "126 U.S.C. 152"),
            ("17 U.S.C. 2015(d)", "17 U.S.C. 2015(d)"),
            ("120 U.S.C. 1001(a)", "120 U.S.C. 1001(a)"),
            ("129 U.S.C. 3102(52)", "129 U.S.C. 3102(52)"),
            ("eCFR 2026-10-15", "eCFR 2026-10-15"),
            ("42 CFR 431.221(d); eCFR 2026-10-14",
             "[42 CFR 431.221(d)](https://www.ecfr.gov/current/title-42/section-431.221#p-431.221%28d%29); "
             "eCFR 2026-10-14"),
        ]
        for citation, expected in cases:
            with self.subTest(citation=citation):
                self.assertLinks(citation, expected)

    def test_a_usc_section_with_a_letter_after_its_hyphen_does_not_link_to_the_section_without_it(self):
        manifest = {"sources": [
            {"path": "docs/domain/sources/govinfo/42-usc-1320a-7-2024-edition-2026-11-14.html",
             "cited_url": "https://example.gov/sec1320a-7.htm",
             "retrievals": [{"served_url": "https://example.gov/1320a-7.htm"}]},
        ]}
        self.assertLinks("42 U.S.C. 1320a-7b(b)", "42 U.S.C. 1320a-7b(b)", manifest=manifest)

    def test_a_usc_section_stored_in_two_editions_links_to_the_one_last_in_path_order(self):
        manifest = {"sources": [
            {"path": "docs/domain/sources/govinfo/7-usc-2015-2024-edition-2026-12-01.html",
             "cited_url": "https://example.gov/2024/sec2015.htm",
             "retrievals": [{"served_url": "https://example.gov/2024/2015.htm"}]},
            {"path": "docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html",
             "cited_url": "https://example.gov/2025/sec2015.htm",
             "retrievals": [{"served_url": "https://example.gov/2025/2015.htm"}]},
        ]}
        self.assertLinks("7 U.S.C. 2015(o)(2)", "[7 U.S.C. 2015(o)(2)](https://example.gov/2025/sec2015.htm)",
                         manifest=manifest)

    def test_a_usc_section_links_to_the_stored_edition_its_citation_names(self):
        # 2.5b's call 4, decision record 0036: a Citation naming "United States Code, <year> Edition" links that
        # edition's stored copy, and stays text where that edition is not stored.
        manifest = {"sources": [
            {"path": "docs/domain/sources/govinfo/7-usc-2015-2024-edition-2026-12-01.html",
             "cited_url": "https://example.gov/2024/sec2015.htm",
             "retrievals": [{"served_url": "https://example.gov/2024/2015.htm"}]},
            {"path": "docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html",
             "cited_url": "https://example.gov/2025/sec2015.htm",
             "retrievals": [{"served_url": "https://example.gov/2025/2015.htm"}]},
        ]}
        cases = [
            ("7 U.S.C. 2015(o)(2); United States Code, 2024 Edition",
             "[7 U.S.C. 2015(o)(2)](https://example.gov/2024/sec2015.htm); United States Code, 2024 Edition"),
            ("7 U.S.C. 2015(o)(2); United States Code, 2025 Edition, current through 2026-01-23",
             "[7 U.S.C. 2015(o)(2)](https://example.gov/2025/sec2015.htm); United States Code, 2025 Edition, current "
             "through 2026-01-23"),
            ("7 U.S.C. 2015(o)(2); United States Code, 2023 Edition",
             "7 U.S.C. 2015(o)(2); United States Code, 2023 Edition"),
            ("7 U.S.C. 2015(o)(2); United States Code, 20245 Edition",
             "[7 U.S.C. 2015(o)(2)](https://example.gov/2025/sec2015.htm); United States Code, 20245 Edition"),
        ]
        for citation, expected in cases:
            with self.subTest(citation=citation):
                self.assertLinks(citation, expected, manifest=manifest)

    def test_a_number_before_the_usc_title_is_not_read_as_title_42(self):
        self.assertLinks("142 U.S.C. 1396a", "142 U.S.C. 1396a")

    def test_a_part_citing_colorados_draft_8100_links_to_the_stored_draft(self):
        self.assertLinks("10 CCR 2505-10 8.100.4.G.4, draft, not adopted",
                         "[10 CCR 2505-10 8.100.4.G.4](https://example.gov/draft-8.100.pdf), draft, not adopted")

    def test_a_colorado_part_outside_rule_8000_and_not_the_draft_is_left_as_text(self):
        for citation in ("10 CCR 2505-10 8.100.4.G.4", "10 CCR 2505-10 8.200.1, draft"):
            with self.subTest(citation=citation):
                self.assertLinks(citation, citation)

    def test_an_item_of_the_definitions_of_42_cfr_435557_links_to_paragraph_a(self):
        # eCFR's page for the section gives (a)'s items ids by the defined term, and none by the item's number.
        section = "https://www.ecfr.gov/current/title-42/section-435.557"
        self.assertLinks("42 CFR 435.557(a)(vii); 91 FR 39028",
                         "[42 CFR 435.557(a)(vii)](" + section + "#p-435.557%28a%29); "
                         "[91 FR 39028](https://www.federalregister.gov/citation/91-FR-39028)")
        self.assertLinks("42 CFR 435.557(a)", "[42 CFR 435.557(a)](" + section + "#p-435.557%28a%29)")
        self.assertLinks("42 CFR 435.557(b)(2)(i)",
                         "[42 CFR 435.557(b)(2)(i)](" + section + "#p-435.557%28b%29%282%29%28i%29)")
        self.assertEqual(
            load_generator().links.cite_in_text("The 12 months of 42 CFR 435.557(a)(viii) count back."),
            "The 12 months of [42 CFR 435.557(a)(viii)](" + section + "#p-435.557%28a%29) count back.")

    def test_a_28_cfr_reference_in_text_links_to_title_28_and_no_bare_section_after_it_links(self):
        self.assertEqual(
            load_generator().links.cite_in_text("28 CFR 35.108(b) and 435.554 apply."),
            "[28 CFR 35.108(b)](https://www.ecfr.gov/current/title-28/section-35.108#p-35.108%28b%29) and 435.554 "
            "apply.")

    def test_a_34_cfr_reference_in_text_links_to_title_34_and_a_bare_section_sign_after_it_stays_text(self):
        self.assertEqual(
            load_generator().links.cite_in_text("34 CFR 99.30(a) and § 99.30 apply."),
            "[34 CFR 99.30(a)](https://www.ecfr.gov/current/title-34/section-99.30#p-99.30%28a%29) and § 99.30 "
            "apply.")

    def test_a_45_cfr_reference_in_text_links_to_title_45_and_a_bare_section_sign_after_it_stays_text(self):
        self.assertEqual(
            load_generator().links.cite_in_text("45 CFR 84.68(b)(7)(i) and § 92.205 apply."),
            "[45 CFR 84.68(b)(7)(i)](https://www.ecfr.gov/current/title-45/section-84.68#p-84.68%28b%29%287%29%28i%29) "
            "and § 92.205 apply.")

    def test_a_26_cfr_section_links_to_its_whole_number_after_the_hyphen_and_never_to_title_42(self):
        # A Treasury regulation's number runs past a hyphen, as in 1.61-2, and may carry a letter, as in 1.45R-1.
        cases = [
            ("26 CFR 1.45R-1(a)(16)",
             "[26 CFR 1.45R-1(a)(16)](https://www.ecfr.gov/current/title-26/section-1.45R-1"
             "#p-1.45R-1%28a%29%2816%29)"),
            ("26 CFR 1.530A-7T", "[26 CFR 1.530A-7T](https://www.ecfr.gov/current/title-26/section-1.530A-7T)"),
            ("26 CFR 1.403(b)-1", "[26 CFR 1.403(b)-1](https://www.ecfr.gov/current/title-26/section-1.403(b)-1)"),
            ("26 CFR 31.3121(a)-1(b)",
             "[26 CFR 31.3121(a)-1(b)](https://www.ecfr.gov/current/title-26/section-31.3121(a)-1"
             "#p-31.3121%28a%29-1%28b%29)"),
        ]
        for citation, expected in cases:
            with self.subTest(citation=citation):
                self.assertLinks(citation, expected)
        self.assertEqual(
            load_generator().links.cite_in_text("26 CFR 1.119-1, not stored, and 42 CFR 435.603(e) apply."),
            "[26 CFR 1.119-1](https://www.ecfr.gov/current/title-26/section-1.119-1), not stored, and "
            "[42 CFR 435.603(e)](https://www.ecfr.gov/current/title-42/section-435.603#p-435.603%28e%29) apply.")

    def test_a_42_cfr_range_links_to_its_first_section_and_not_past_the_hyphen(self):
        self.assertLinks("42 CFR 435.557-435.558",
                         "[42 CFR 435.557-435.558](https://www.ecfr.gov/current/title-42/section-435.557)")

    def test_a_part_whose_source_the_manifest_does_not_give_is_left_as_text(self):
        self.assertLinks("CMS SMD 26-001, p. 9", "CMS SMD 26-001, p. 9", manifest={"sources": []})
        self.assertLinks("CMS SMD 26-006, p. 2", "CMS SMD 26-006, p. 2", manifest={"sources": []})
        self.assertLinks("10 CCR 2505-10 8.057.5.A", "10 CCR 2505-10 8.057.5.A", manifest={"sources": []})

    def test_a_cms_faq_links_to_the_address_the_manifest_cites_for_its_stored_copy_found_by_its_number(self):
        self.assertLinks("CMS, Medicaid and CHIP FAQ, 2012-05-21, medicaid.gov/faq/2020-04-14/93181",
                         "CMS, Medicaid and CHIP FAQ, 2012-05-21, "
                         "[medicaid.gov/faq/2020-04-14/93181](https://example.gov/faq93181)")
        self.assertLinks("CMS, Medicaid and CHIP FAQ, 2013-08-09, medicaid.gov/faq/2020-04-13/92581; "
                         "CMS, Medicaid and CHIP FAQ, 2012-05-21, medicaid.gov/faq/2020-04-14/93181",
                         "CMS, Medicaid and CHIP FAQ, 2013-08-09, medicaid.gov/faq/2020-04-13/92581; "
                         "CMS, Medicaid and CHIP FAQ, 2012-05-21, "
                         "[medicaid.gov/faq/2020-04-14/93181](https://example.gov/faq93181)")

    def test_a_cms_faq_with_no_stored_copy_of_its_own_number_is_left_as_text(self):
        for citation in ("CMS, Medicaid and CHIP FAQ, 2013-08-09, medicaid.gov/faq/2020-04-13/92581",
                         "CMS, Medicaid and CHIP FAQ, 2012-05-21, medicaid.gov/faq/2020-04-14/931810",
                         "CMS, Medicaid and CHIP FAQ, 2012-05-21, medicaid.gov/faq/2020-04-14/9318"):
            with self.subTest(citation=citation):
                self.assertLinks(citation, citation)

    def test_a_cms_letter_links_only_to_its_own_stored_copy(self):
        manifest = {"sources": [MANIFEST["sources"][0]]}
        self.assertLinks("CMS SMD 26-006, p. 2", "CMS SMD 26-006, p. 2", manifest=manifest)
        self.assertLinks("CMS SMD 26-001, p. 9", "[CMS SMD 26-001](https://example.gov/smd26001.pdf), p. 9",
                         manifest=manifest)

    def test_a_cms_guidance_document_links_to_the_address_the_manifest_cites_for_its_stored_copy(self):
        cases = [
            ("CMS MAGI Verification Plan Supplement for community engagement, posted 2026-12-16, p. 2",
             "[CMS MAGI Verification Plan Supplement for community engagement](https://example.gov/supplement.pdf), "
             "posted 2026-12-16, p. 2"),
            ("CMS Sample FERPA Consent Form and FAQs, p. 3",
             "[CMS Sample FERPA Consent Form and FAQs](https://example.gov/ferpa.pdf), p. 3"),
            ("CMS CIB of 2026-11-18, slide 26",
             "[CMS CIB of 2026-11-18](https://example.gov/cib11182026.pdf), slide 26"),
            ("CMS CIB of 2026-12-18, slide 24",
             "[CMS CIB of 2026-12-18](https://example.gov/cib12182026.pdf), slide 24"),
            ("CMS Key Functional Requirements for Community Engagement Implementation, updated August 2026, p. 8",
             "[CMS Key Functional Requirements for Community Engagement Implementation](https://example.gov/kfr.pdf), "
             "updated August 2026, p. 8"),
            # Keyed by the close-out's third review; before, no key named it and it stayed text, as a document no key
            # names still does.
            ("CMS section 71107 overview slide deck of 2026-04-03, slides 17-18",
             "[CMS section 71107 overview slide deck of 2026-04-03](https://example.gov/71107-deck.pdf), slides 17-18"),
            ("CMS overview slide deck of 2026-04-03, slides 17-18",
             "CMS overview slide deck of 2026-04-03, slides 17-18"),
            ("CMS CIB of 2026-11-180, slide 26", "CMS CIB of 2026-11-180, slide 26"),
            # 2.8a's call 8 (R2-11), decision record 0036: a letter, an underscore or a hyphen after the key makes
            # other words, as a digit does.
            ("CMS CIB of 2026-11-18a, slide 26", "CMS CIB of 2026-11-18a, slide 26"),
            ("CMS CIB of 2026-11-18-1, slide 26", "CMS CIB of 2026-11-18-1, slide 26"),
            ("CMS CIB of 2026-11-18_1, slide 26", "CMS CIB of 2026-11-18_1, slide 26"),
            ("CMS Sample FERPA Consent Form and FAQsX, p. 3", "CMS Sample FERPA Consent Form and FAQsX, p. 3"),
            ("CMS SMD 26-001a, p. 2", "CMS SMD 26-001a, p. 2"),
            ("CMS SMD 26-001-A, p. 2", "CMS SMD 26-001-A, p. 2"),
            ("CMS SMD 26-001_A, p. 2", "CMS SMD 26-001_A, p. 2"),
        ]
        for citation, expected in cases:
            with self.subTest(citation=citation):
                self.assertLinks(citation, expected)
        self.assertLinks("CMS CIB of 2026-11-18, slide 26", "CMS CIB of 2026-11-18, slide 26", manifest={"sources": []})

    def test_the_ifc_deck_and_the_bulletin_of_2025_12_08_link_to_the_addresses_the_manifest_cites(self):
        cases = [
            ("CMS IFC overview slide deck of 2026-07-27, slide 44",
             "[CMS IFC overview slide deck of 2026-07-27](https://example.gov/ifc-deck.pdf), slide 44"),
            ("CMS CIB of 2025-12-08, p. 10", "[CMS CIB of 2025-12-08](https://example.gov/cib12082025.pdf), p. 10"),
            ("CMS CIB of 2025-12-080, p. 10", "CMS CIB of 2025-12-080, p. 10"),
        ]
        for citation, expected in cases:
            with self.subTest(citation=citation):
                self.assertLinks(citation, expected)

    def test_the_data_portal_updates_transcript_links_to_the_address_the_manifest_cites(self):
        cases = [
            ("CMS eligibility processing data portal updates transcript of 2026-11-20, p. 3",
             "[CMS eligibility processing data portal updates transcript of 2026-11-20]"
             "(https://example.gov/sdis-transcript.pdf), p. 3"),
            ("CMS eligibility processing data portal updates transcript of 2026-11-200, p. 3",
             "CMS eligibility processing data portal updates transcript of 2026-11-200, p. 3"),
        ]
        for citation, expected in cases:
            with self.subTest(citation=citation):
                self.assertLinks(citation, expected)
        self.assertLinks("CMS eligibility processing data portal updates transcript of 2026-11-20, p. 3",
                         "CMS eligibility processing data portal updates transcript of 2026-11-20, p. 3",
                         manifest={"sources": []})


class RowWordsTest(unittest.TestCase):
    def test_says_what_an_error_would_cost(self):
        links = load_generator().links
        self.assertEqual(links.if_wrong("dangerous"),
                         "a person on Medicaid could do less than the rules ask of them.")
        self.assertEqual(links.if_wrong("burdensome"),
                         "a person on Medicaid could do more than the rules ask of them.")
        self.assertEqual(links.if_wrong("neither"), "only a citation, a date or context would be off.")

    def test_says_who_checked_a_row_and_how(self):
        links = load_generator().links
        cases = [
            ("no", "not yet."),
            ("2026-10-17, read in source", "2026-10-17 by an AI agent reading the stored text."),
            ("2026-10-17, ledger L1-4", "2026-10-17 by an AI agent, through the 2026-10-16 research ledger."),
            ("2026-10-21, ledger L5-3, by A. Reviewer",
             "2026-10-21 by A. Reviewer, through the 2026-10-16 research ledger."),
            ("2026-10-21, read in source, by A. Reviewer", "2026-10-21 by A. Reviewer, reading the official text."),
            ("2026-10-21, expert review, by A. Reviewer", "2026-10-21 by A. Reviewer, from their own knowledge."),
        ]
        for verified, expected in cases:
            with self.subTest(verified=verified):
                self.assertEqual(links.checked(verified), expected)

    def test_says_whether_a_state_can_choose_in_sentences(self):
        links = load_generator().links
        self.assertEqual(links.state_choice("no"), ["- Can a state choose differently? No."])
        self.assertEqual(links.state_choice("yes; the state chooses the time; where it has not chosen, 90 days"),
                         ["- Can a state choose differently? Yes. The state chooses the time.",
                          "- If the state has not chosen: 90 days."])


if __name__ == "__main__":
    unittest.main()
