"""Tests of a row's Source: a stored source with a manifest entry, a line that exists and the quoted words,
or a source not stored. The fixture is corpus_fixture.py."""

from __future__ import annotations

import re
import subprocess
import unittest
from typing import Optional

from corpus_fixture import (
    ANALYSIS, ANALYSIS_TEXT, COUNTS_LINE, MANIFEST, Corpus, CorpusTestCase, ECFR_SOURCE, EXTRACT, GITATTRIBUTES_TEXT,
    OLDER_SOURCE, OPEN_QUESTIONS, OPEN_QUESTIONS_TEXT, PDF, PDF_EXTRACTION, TOPIC, add_stored_source, entry_index,
    extract_with, run_checker, with_pdf_extraction,
)


class SourceTest(CorpusTestCase):
    """Formats, the Source field and its bullet in "The checker reads a row this way".

    Every case puts a Source in the first row of the valid extract, at line 12, before the row's own, which keeps the
    eCFR text its Citation's eCFR date names.
    """

    SOURCE = '- Source: docs/domain/sources/ecfr/2026-10-14/42-cfr-431.221.xml:3 "not to exceed 90 days"\n'
    LINE = 12

    def source(self, value: str, corpus: Optional[Corpus] = None) -> subprocess.CompletedProcess:
        corpus = corpus or Corpus()
        corpus.files[EXTRACT] = extract_with(self.SOURCE, "- Source: " + value + "\n" + self.SOURCE)
        return run_checker(corpus)

    def test_a_source_in_the_form_path_line_quoted_words_passes(self):
        for value in (ECFR_SOURCE + ':3 "not to exceed 90 days"',
                      ECFR_SOURCE + ':3 "9"',
                      ECFR_SOURCE + ":1 \"<?xml version=\"",
                      OLDER_SOURCE + ':4 "30 calendar days"'):
            with self.subTest(source=value):
                self.assertPasses(self.source(value))

    def test_a_source_not_in_that_form_fails(self):
        for bad in (ECFR_SOURCE + ' "not to exceed 90 days"',
                    ECFR_SOURCE + ":3 not to exceed 90 days",
                    ECFR_SOURCE + ':3 ""',
                    ECFR_SOURCE + ':3 "not to exceed "90" days"',
                    ECFR_SOURCE + ":3 \u201cnot to exceed 90 days\u201d",
                    ECFR_SOURCE + ':3"not to exceed 90 days"',
                    ECFR_SOURCE + ':x "not to exceed 90 days"',
                    ':3 "not to exceed 90 days"'):
            with self.subTest(source=bad):
                self.assertFails(self.source(bad), EXTRACT, self.LINE, "Source")

    def test_a_row_citing_the_analysis_file_fails(self):
        result = self.source(ANALYSIS + ':3 "Rows must not cite it"')
        self.assertFails(result, EXTRACT, self.LINE, "no manifest entry")

    def test_a_row_citing_an_analysis_file_the_manifest_lists_fails(self):
        # Formats, "The checker reads a row this way": the manifest entry is there so a row cannot rest on an
        # analysis file. An entry for one, with its true hash and a -text line, does not make it a stored source.
        corpus = Corpus()
        add_stored_source(corpus, ANALYSIS, ANALYSIS_TEXT.encode("utf-8"))
        corpus.files[".gitattributes"] = GITATTRIBUTES_TEXT + ANALYSIS + " -text\n"
        result = self.source(ANALYSIS + ':3 "Rows must not cite it"', corpus)
        self.assertFails(result, EXTRACT, self.LINE, ANALYSIS + " cannot be a row's source")

    def test_a_file_the_manifest_does_not_list_fails(self):
        corpus = Corpus()
        corpus.files["docs/domain/sources/federal-register/unlisted.xml"] = "<P>(a) Unlisted words.</P>\n"
        result = self.source('docs/domain/sources/federal-register/unlisted.xml:1 "Unlisted words"', corpus)
        self.assertFails(result, EXTRACT, self.LINE, "no manifest entry")

    def test_the_last_line_passes_and_one_past_the_end_fails(self):
        # ECFR_TEXT has four lines; its final newline adds no fifth.
        self.assertPasses(self.source(ECFR_SOURCE + ':4 "</SECTION>"'))
        result = self.source(ECFR_SOURCE + ':5 "</SECTION>"')
        self.assertFails(result, EXTRACT, self.LINE, "line 5")

    def test_line_0_fails(self):
        result = self.source(ECFR_SOURCE + ':0 "<?xml"')
        self.assertFails(result, EXTRACT, self.LINE, "line 0")

    def test_quoted_words_on_another_line_fail(self):
        result = self.source(ECFR_SOURCE + ':2 "not to exceed 90 days"')
        self.assertFails(result, EXTRACT, self.LINE, "not on line 2")

    def test_a_thin_space_after_the_section_sign_must_be_quoted_as_a_thin_space(self):
        self.assertPasses(self.source(OLDER_SOURCE + ':3 "\u00a7\u2009435.558 Notices"'))
        result = self.source(OLDER_SOURCE + ':3 "\u00a7 435.558 Notices"')
        self.assertFails(result, EXTRACT, self.LINE, "not on line 3")

    def test_an_escaped_ampersand_is_matched_as_raw_bytes(self):
        self.assertPasses(self.source(OLDER_SOURCE + ':3 "Notices &amp; hearings"'))
        result = self.source(OLDER_SOURCE + ':3 "Notices & hearings"')
        self.assertFails(result, EXTRACT, self.LINE, "not on line 3")

    def test_lines_are_split_on_newlines_only(self):
        # A carriage return, a form feed and U+2028 end a line for splitlines() but not for grep -n.
        path = "docs/domain/sources/federal-register/lines.xml"
        content = "<P>one\rtwo</P>\n<P>three\x0cfour \u2028five</P>\n<P>six</P>".encode("utf-8")
        for value in (path + ':1 "one\rtwo"', path + ':2 "five"', path + ':3 "six"'):
            with self.subTest(source=value):
                corpus = Corpus()
                add_stored_source(corpus, path, content)
                self.assertPasses(self.source(value, corpus))
        corpus = Corpus()
        add_stored_source(corpus, path, content)
        self.assertFails(self.source(path + ':4 "six"', corpus), EXTRACT, self.LINE, "line 4")

    def test_a_stored_source_that_is_missing_fails(self):
        corpus = Corpus()
        corpus.files[ECFR_SOURCE] = None
        self.assertFails(self.source(ECFR_SOURCE + ':3 "not to exceed 90 days"', corpus), EXTRACT, self.LINE,
                         ECFR_SOURCE)

    def test_a_source_not_stored_needs_its_url(self):
        result = self.source("not stored")
        self.assertFails(result, EXTRACT, self.LINE, "not stored, <URL>")

    def test_a_row_citing_a_pdf_own_bytes_fails_and_its_extraction_passes(self):
        # Formats: rows cite a PDF's extraction by line, and a PDF is cited through its text extraction.
        self.assertPasses(self.source(PDF_EXTRACTION + ':2 "Some words"', with_pdf_extraction()))
        result = self.source(PDF + ':2 "Some words"', with_pdf_extraction())
        self.assertFails(result, EXTRACT, self.LINE, PDF + " is a PDF")

    def test_a_source_on_a_page_marker_line_of_a_pdf_extraction_fails(self):
        # Formats: a Source is never one of the [[page N]] lines a PDF's text extraction adds (decision record 0036,
        # which takes 2.8c's call 11).
        for words in ("[[page 1]]", "page 1"):
            with self.subTest(words=words):
                result = self.source(PDF_EXTRACTION + ':1 "{}"'.format(words), with_pdf_extraction())
                self.assertFails(result, EXTRACT, self.LINE, "line 1 of {} is a [[page N]] line, which the text "
                                 "extraction adds to mark where a page starts".format(PDF_EXTRACTION))


class EcfrDateTest(CorpusTestCase):
    """Formats, the Citation field: each eCFR date a Citation names is the date of eCFR text one of the row's Sources
    rests on, a file in docs/domain/sources/ecfr/<date>/ or one whose manifest entry gives that ecfr_date (decision
    record 0036, which takes 2.6b's call 7). The first row's Citation, line 11, names eCFR 2026-10-14, and its Source
    is in that folder."""

    CITATION = "42 CFR 431.221(d); eCFR 2026-10-14"

    def citing(self, citation: str, corpus: Optional[Corpus] = None) -> Corpus:
        """The corpus with the first row's Citation, and its rule item's, `citation`."""
        corpus = corpus or Corpus()
        corpus.files[EXTRACT] = corpus.files[EXTRACT].replace("- Citation: " + self.CITATION, "- Citation: "
                                                              + citation, 1)
        corpus.files[TOPIC] = corpus.files[TOPIC].replace("] " + self.CITATION, "] " + citation, 1)
        return corpus

    def test_a_date_no_source_of_the_row_was_read_on_fails(self):
        self.assertPasses(run_checker(Corpus()))
        for citation, date in (("42 CFR 431.221(d); eCFR 2026-10-15", "2026-10-15"),
                               ("42 CFR 431.221(d); eCFR 2026-10-14; 42 CFR 431.220; eCFR 2026-10-01", "2026-10-01")):
            with self.subTest(citation=citation):
                self.assertFails(run_checker(self.citing(citation)), EXTRACT, 11, "Citation: names eCFR {}, and "
                                 "no Source of hearing-request-period is eCFR text of that date".format(date))

    def test_a_date_a_sources_manifest_entry_gives_passes(self):
        path = "docs/domain/supporting-regs/sections.txt"
        corpus = Corpus()
        add_stored_source(corpus, path, b"(d) not to exceed 90 days\n")
        corpus.manifest["sources"][entry_index(corpus, path)]["ecfr_date"] = "2026-08-13"
        corpus.files[".gitattributes"] = GITATTRIBUTES_TEXT + path + " -text\n"
        corpus.files[EXTRACT] = extract_with(SourceTest.SOURCE, '- Source: {}:1 "not to exceed 90 days"\n'.format(
            path))
        self.assertPasses(run_checker(self.citing("42 CFR 431.221(d); eCFR 2026-08-13", corpus)))
        corpus.manifest["sources"][entry_index(corpus, path)]["ecfr_date"] = "2026-08-12"
        self.assertFails(run_checker(self.citing("42 CFR 431.221(d); eCFR 2026-08-13", corpus)), EXTRACT, 11,
                         "names eCFR 2026-08-13")


# A stored printing of a rule, its section headings as the Federal Register's XML and the text extraction write them:
# § 435.556 on line 2, § 435.557 on line 4 and § 435.559 on line 7. The manifest marks it superseded for §§ 435.557
# and 435.558, as it marks the June 3 printing, so lines 4 to 6 are superseded; it holds no heading for § 435.558.
PRINTING = "docs/domain/sources/federal-register/printing.xml"
PRINTING_TEXT = ("<RULE>\n<SECTNO>\u00a7\u2009435.556</SECTNO>\n<P>(a) Earlier words.</P>\n"
                 "<SECTNO>\u00a7\u2009435.557</SECTNO>\n<P>(a) Superseded words.</P>\n"
                 " \u00a7\u2009435.557(b) is cited here, which is no heading.\n"
                 " \u00a7 435.559 \n<P>(a) Later words.</P>\n</RULE>\n")
SCOPE = "42 CFR 435.557 and 435.558"


class SupersededSourceTest(CorpusTestCase):
    """Formats, "Stored sources and the manifest": a row's Source and an open question's never fall in the lines of
    a section the manifest marks its file superseded for, from the section's heading to the line before the next
    section's heading (decision record 0036, which takes 2.6a's call 3 and the calls joined to it)."""

    def corpus(self) -> Corpus:
        corpus = Corpus()
        add_stored_source(corpus, PRINTING, PRINTING_TEXT.encode("utf-8"))
        corpus.manifest["sources"][entry_index(corpus, PRINTING)]["superseded"] = [{"by": ECFR_SOURCE,
                                                                                    "scope": SCOPE}]
        return corpus

    def row_source(self, line: int, words: str) -> subprocess.CompletedProcess:
        corpus = self.corpus()
        corpus.files[EXTRACT] = extract_with(SourceTest.SOURCE, '- Source: {}:{} "{}"\n'.format(PRINTING, line, words)
                                             + SourceTest.SOURCE)
        return run_checker(corpus)

    def test_a_row_source_in_a_superseded_section_fails(self):
        for line, words in ((4, "435.557"), (5, "Superseded words"), (6, "is cited here")):
            with self.subTest(line=line):
                self.assertFails(self.row_source(line, words), EXTRACT, 12, "Source: line {} of {} is in \u00a7 "
                                 "435.557, and the manifest marks {} superseded for {!r} by {}".format(
                                     line, PRINTING, PRINTING, SCOPE, ECFR_SOURCE))

    def test_a_row_source_outside_the_superseded_sections_passes(self):
        for line, words in ((3, "Earlier words"), (7, "435.559"), (8, "Later words")):
            with self.subTest(line=line):
                self.assertPasses(self.row_source(line, words))

    def test_an_open_question_source_in_a_superseded_section_fails(self):
        corpus = self.corpus()
        corpus.files[OPEN_QUESTIONS] = OPEN_QUESTIONS_TEXT.replace(
            "- Source: " + ECFR_SOURCE + ':3 "not to exceed 90 days"\n',
            "- Source: " + PRINTING + ':5 "Superseded words"\n', 1)
        self.assertFails(run_checker(corpus), OPEN_QUESTIONS, 14, "Source: line 5 of {} is in \u00a7 435.557".format(
            PRINTING))

    def test_a_superseded_section_the_file_holds_no_heading_for_warns(self):
        # The close-out's third review, A-4: the fixture's file has a heading for 435.557 and none for 435.558, the
        # item's other section, which marks no lines, so the checker warns rather than say nothing.
        result = run_checker(self.corpus())
        self.assertPasses(result)
        self.assertRegex(result.stdout, r"(?m)^{}:0: warning: the superseded item of {} by {} for {} names "
                         r"\u00a7 435\.558, and {} holds no heading for it, so it marks no lines$".format(
                             *map(re.escape, (MANIFEST, PRINTING, ECFR_SOURCE, repr(SCOPE), PRINTING))))
        self.assertEqual(COUNTS_LINE.search(result.stdout).group(7), "1", result.stdout)


if __name__ == "__main__":
    unittest.main()
