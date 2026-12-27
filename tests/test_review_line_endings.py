"""Tests that git checks out this repository's review pages, docs/review/*.md, with bare newlines whatever the
checkout's own setting, through the line `docs/review/*.md text eol=lf` in .gitattributes. The checker compares each
page byte for byte with what the generator makes, which ends its lines in LF, so a checkout that turned them into CRLF
(core.autocrlf=true, Git for Windows' usual setting) would fail a consistent corpus (2.9's call 7, decision record
0036). Read from this repository, as test_review_constants.py reads its skill, and skipped when this is not a git
checkout or holds no review pages.
"""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

from corpus_fixture import git_environment

REPOSITORY = Path(__file__).resolve().parent.parent
REVIEW = REPOSITORY / "docs" / "review"


@unittest.skipUnless((REPOSITORY / ".git").exists() and REVIEW.is_dir(), "not a git checkout with review pages")
class ReviewPagesLineEndingsTest(unittest.TestCase):
    def test_git_gives_every_review_page_text_and_eol_lf(self):
        pages = sorted(path.relative_to(REPOSITORY).as_posix() for path in REVIEW.glob("*.md"))
        self.assertNotEqual(pages, [])
        result = subprocess.run(["git", "-C", str(REPOSITORY), "check-attr", "text", "eol", "--"] + pages,
                                capture_output=True, text=True, encoding="utf-8", env=git_environment(), check=True)
        for path in pages:
            with self.subTest(page=path):
                self.assertIn("{}: text: set\n".format(path), result.stdout)
                self.assertIn("{}: eol: lf\n".format(path), result.stdout)


if __name__ == "__main__":
    unittest.main()
