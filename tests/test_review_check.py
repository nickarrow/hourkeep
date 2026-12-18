"""Tests of the checker's comparison of the review pages in docs/review/ with what scripts/build-review-pages.py
makes: pages that match pass, a page that differs or is missing fails and is named, a file the generator does not
make fails, and an absent docs/review/ is reported and the rest checked, as an absent skill is. The checker compares
in memory and writes nothing. The fixture is corpus_fixture.py's valid corpus, with its pages built by the generator.
"""
from __future__ import annotations
import contextlib
import importlib
import io
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from corpus_fixture import (
    CHECKER, Corpus, CorpusTestCase, EXTRACT, SKILL, SKILL_TEXT, TOPIC, TOPIC_TEXT, extract_with, git_environment,
    run_checker,
)
REVIEW = "docs/review/"
ABSENT = "the review pages are absent"
PAGES = ("README.md", "fair-hearings.md", "open-questions.md", "state-facts.md")
def load_generator():
    """The generator's package, scripts/review_pages/."""
    scripts = str(CHECKER.parent)
    if scripts not in sys.path:
        sys.path.insert(0, scripts)
    return importlib.import_module("review_pages")
def generated_pages(corpus: Corpus) -> dict:
    """The pages the generator makes for `corpus`, as bytes keyed by path from the repository root."""
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        corpus.write(root)
        return load_generator().build(root)
def with_pages(corpus=None) -> Corpus:
    """`corpus`, or the valid one, with docs/review/ holding the pages the generator makes for it."""
    corpus = Corpus() if corpus is None else corpus
    corpus.files.update(generated_pages(corpus))
    return corpus
def run_checker_in(root: Path) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(CHECKER), "--root", str(root)], cwd=str(root), capture_output=True,
                          text=True, encoding="utf-8", env=git_environment())
def files_under(folder: Path) -> dict:
    return {str(path.relative_to(folder)): path.read_bytes() for path in folder.rglob("*") if path.is_file()}
class ReviewPagesCheckTest(CorpusTestCase):
    def test_pages_that_match_what_the_generator_makes_pass(self):
        corpus = with_pages()
        self.assertEqual(sorted(path for path in corpus.files if path.startswith(REVIEW)),
                         [REVIEW + name for name in PAGES])
        result = run_checker(corpus)
        self.assertPasses(result)
        self.assertNotIn(ABSENT, result.stdout)
        self.assertNotIn(REVIEW, result.stdout)
    def test_a_page_edited_by_hand_fails_naming_the_page(self):
        corpus = with_pages()
        corpus.files[REVIEW + "fair-hearings.md"] = "edited by hand\n"
        result = run_checker(corpus)
        self.assertFails(result, REVIEW + "fair-hearings.md", 0, "differs from what scripts/build-review-pages.py")
        for name in ("README.md", "open-questions.md", "state-facts.md"):
            self.assertNotIn(REVIEW + name, result.stdout)
    def test_a_row_changed_without_regenerating_the_pages_fails_naming_the_page(self):
        corpus = with_pages()
        corpus.files[EXTRACT] = extract_with("to respond to a notice of noncompliance.",
                                             "to answer a notice of noncompliance.")
        self.assertFails(run_checker(corpus), REVIEW + "fair-hearings.md", 0, "differs")
    def test_a_missing_page_fails_naming_the_page(self):
        corpus = with_pages()
        corpus.files[REVIEW + "state-facts.md"] = None
        result = run_checker(corpus)
        self.assertFails(result, REVIEW + "state-facts.md", 0, "is missing")
        self.assertNotIn(ABSENT, result.stdout)
    def test_a_page_git_lists_but_the_disk_lacks_fails_naming_the_page(self):
        corpus = with_pages()
        corpus.deleted.append(REVIEW + "open-questions.md")
        self.assertFails(run_checker(corpus), REVIEW + "open-questions.md", 0, "is missing")
    def test_a_file_the_generator_does_not_make_fails_naming_the_file(self):
        for extra in ("notes.md", "old/fair-hearings.md", "logo.png"):
            with self.subTest(extra=extra):
                corpus = with_pages()
                corpus.files[REVIEW + extra] = "not made by the generator\n"
                self.assertFails(run_checker(corpus), REVIEW + extra, 0,
                                 "scripts/build-review-pages.py does not make")
    def test_an_absent_docs_review_is_reported_and_the_rest_still_checked(self):
        result = run_checker(Corpus())
        self.assertPasses(result)
        self.assertIn(REVIEW + ": " + ABSENT, result.stdout)
        corpus = Corpus()
        corpus.files[EXTRACT] = extract_with("- Tier: regulation\n- State election: no", "- Tier: rule\n"
                                             "- State election: no")
        result = run_checker(corpus)
        self.assertIn(ABSENT, result.stdout)
        self.assertFails(result, EXTRACT, 25, "rule")
    def test_pages_git_ignores_are_reported_absent(self):
        # Formats: the checker skips anything git ignores, so a clone, which would not have them, answers the same.
        corpus = with_pages()
        corpus.files[".gitignore"] = REVIEW + "\n"
        corpus.files[REVIEW + "fair-hearings.md"] = "edited by hand\n"
        result = run_checker(corpus)
        self.assertPasses(result)
        self.assertIn(ABSENT, result.stdout)
    def test_pages_that_cannot_be_made_are_reported(self):
        # A topic file named like another review page stops the generator, so the pages cannot be compared.
        corpus = with_pages()
        corpus.files[SKILL] = SKILL_TEXT.replace("references/fair-hearings.md", "references/state-facts.md")
        corpus.files[TOPIC] = None
        corpus.files[TOPIC.replace("fair-hearings.md", "state-facts.md")] = TOPIC_TEXT
        result = run_checker(corpus)
        self.assertFails(result, REVIEW, 0, "the review pages cannot be made")
        self.assertIn("state-facts.md", result.stdout)
    def check_with_orientation(self, orientation: str) -> subprocess.CompletedProcess:
        # The checker runs in this process, as test_plain_fields.py's check runs it, with the generator's
        # ORIENTATION patched to give the fixture's topic `orientation`.
        corpus = with_pages()
        load_generator()  # puts scripts/ on the path
        run = importlib.import_module("corpus_check.run")
        printed = io.StringIO()
        with tempfile.TemporaryDirectory() as repo, contextlib.ExitStack() as stack:
            stack.enter_context(mock.patch("review_pages.ORIENTATION", {"fair-hearings": orientation}))
            stack.enter_context(mock.patch.dict(os.environ, git_environment()))
            root = Path(repo).resolve()
            corpus.write(root)
            with contextlib.redirect_stdout(printed):
                problems, warnings, counts = run.check(root)
        lines = [str(problem) for problem in problems + warnings] + [str(counts)]
        return subprocess.CompletedProcess([], 1 if problems else 0, printed.getvalue() + "\n".join(lines) + "\n", "")
    def test_an_orientation_over_grade_12_is_reported_as_pages_that_cannot_be_made(self):
        # Grade 17.0: 3 words of 1, 3 and 4 syllables in 1 sentence, 0.39 * 3 + 11.8 * 8 / 3 - 15.59 = 17.0467.
        result = self.check_with_orientation("A synthetic orientation.")
        self.assertFails(result, REVIEW, 0, "the review pages cannot be made: the orientation of fair-hearings.md is "
                                            "at grade 17.0, over the ceiling of 12.0")
    def test_a_paragraph_over_grade_12_is_reported_as_pages_that_cannot_be_made(self):
        # The whole is at 5.3124: 23 words, 32 syllables, 2 sentences, 0.39 * 11.5 + 11.8 * 32 / 23 - 15.59. Its
        # paragraph 2 is at 17.0467, as above.
        result = self.check_with_orientation("The state sends a letter, and the person reads it and asks the state for "
                                             "help with what it says.\n\nA synthetic orientation.")
        self.assertFails(result, REVIEW, 0, "the review pages cannot be made: the orientation of fair-hearings.md has "
                                            "paragraph 2 at grade 17.0, over the ceiling of 12.0")
    def test_a_sentence_over_30_words_is_reported_as_pages_that_cannot_be_made(self):
        # 31 words, 38 syllables, 1 sentence, naming no row: 0.39 * 31 + 11.8 * 38 / 31 - 15.59 = 10.9645.
        sentence = ("The time to answer runs for 30 days from the day the notice is sent, and in that time a person "
                    "may send to the state what it asks them for.")
        result = self.check_with_orientation(sentence)
        self.assertFails(result, REVIEW, 0, "the review pages cannot be made: the orientation of fair-hearings.md has "
                                            "a sentence of 31 words, over the limit of 30: " + sentence)
class WritesNothingTest(unittest.TestCase):
    """The checker compares in memory: it neither makes docs/review/ nor changes a page in it."""
    def test_an_absent_docs_review_is_left_absent(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            Corpus().write(root)
            result = run_checker_in(root)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertFalse((root / REVIEW).exists())
    def test_pages_that_differ_are_left_as_they_are(self):
        corpus = with_pages()
        corpus.files[REVIEW + "fair-hearings.md"] = "edited by hand\n"
        corpus.files[REVIEW + "state-facts.md"] = None
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            corpus.write(root)
            before = files_under(root / REVIEW)
            result = run_checker_in(root)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertEqual(files_under(root / REVIEW), before)
            self.assertNotIn("state-facts.md", before)
