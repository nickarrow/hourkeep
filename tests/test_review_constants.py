"""Tests that the review pages' own constants name what exists in this repository: every key of START_HERE,
ORIENTATION and ORIENTATION_QUESTIONS in scripts/review_pages/constants.py is the name of a topic file in the skill's
references/, and every key of ORIENTATION_QUESTIONS has an ORIENTATION. The generator passes over a key that names no
topic file, since the tests' corpora have topic files of their own, so a misspelled key would leave a page without
its Start here, its orientation or its links to its questions and fail nothing. Read from this repository, as
test_issue_form.py reads its issue form, and skipped when the skill is absent, since deleting it is allowed. Fix check
2026-11-04, mechanism should fix 1. Also that every path GUIDANCE_SOURCE and SMD_SOURCE key has an entry in this
repository's manifest, since a keyed path with none leaves its Citations as text and fails nothing (2.8a's call 8,
R2-9, decision record 0036), skipped when the manifest is absent.
"""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from test_review_pages import load_generator

REPOSITORY = Path(__file__).resolve().parent.parent
REFERENCES = REPOSITORY / ".kiro" / "skills" / "medicaid-community-engagement" / "references"
MANIFEST = REPOSITORY / "docs" / "domain" / "sources" / "MANIFEST.json"


@unittest.skipUnless(REFERENCES.is_dir(), "the skill is absent")
class ConstantsNameTopicFilesTest(unittest.TestCase):
    def test_every_key_names_a_topic_file_of_the_skill(self):
        constants = load_generator().constants
        names = {path.stem for path in REFERENCES.glob("*.md")}
        for label, keys in (("START_HERE", constants.START_HERE), ("ORIENTATION", constants.ORIENTATION),
                            ("ORIENTATION_QUESTIONS", constants.ORIENTATION_QUESTIONS)):
            with self.subTest(constant=label):
                self.assertEqual(sorted(set(keys) - names), [], "{} names no such topic file".format(label))

    def test_every_topic_that_names_questions_has_an_orientation(self):
        constants = load_generator().constants
        self.assertEqual(sorted(set(constants.ORIENTATION_QUESTIONS) - set(constants.ORIENTATION)), [])


@unittest.skipUnless(MANIFEST.is_file(), "the manifest is absent")
class KeyedPathsInTheManifestTest(unittest.TestCase):
    def test_every_path_guidance_source_and_smd_source_key_has_a_manifest_entry(self):
        constants = load_generator().constants
        listed = {entry.get("path") for entry in json.loads(MANIFEST.read_text(encoding="utf-8"))["sources"]}
        for label, keyed in (("GUIDANCE_SOURCE", constants.GUIDANCE_SOURCE), ("SMD_SOURCE", constants.SMD_SOURCE)):
            with self.subTest(constant=label):
                self.assertEqual(sorted(path for path in keyed.values() if path not in listed), [],
                                 "{} keys a path with no manifest entry".format(label))


if __name__ == "__main__":
    unittest.main()
