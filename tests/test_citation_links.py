"""Tests of the checks on what a row's Citation links to on the review pages (decision record 0036, which takes
2.7b-1's call 5 and the findings joined to it): a row whose Source rests on a CMS document that GUIDANCE_SOURCE or
SMD_SOURCE in scripts/review_pages/constants.py keys has a Citation that links it, so a Citation whose words drift
from the key fails; a page a Citation names after such a key, "p. N" or "pp. N, N-N and N", is one its stored copy's
text extraction has; and a CMS FAQ's address in a Citation is the address the manifest gives the stored copy of that
FAQ's number. The fixture is corpus_fixture.py's valid corpus with a stored letter, bulletin or FAQ added. Its
wording is illustration, not a checked statement of any rule.
"""

from __future__ import annotations

import unittest

from corpus_fixture import (
    EXTRACT, EXTRACT_TEXT, PDF, PDF_DERIVATION, PDF_EXTRACTION, TOPIC, Corpus, CorpusTestCase, add_entry,
    extract_with, run_checker, topic_with,
)

LETTER = "docs/domain/sources/cms/smd-26-001.pdf"
BULLETIN = "docs/domain/sources/cms/cib-2026-11-18.pdf"
EXTRACTION_TEXT = "[[page 1]]\nA State must verify.\n[[page 2]]\nMore words.\n"
FAQ = "docs/domain/sources/cms/faq-93181-2026-12-15.html"
FAQ_ADDRESS = "https://www.medicaid.gov/faq/2020-04-14/93181"
CITATION = "42 CFR 435.558(a)(2); 91 FR 39030"
NOT_STORED = "not stored, https://www.federalregister.gov/d/C1-2026-11094"
# The line of the second row's Citation in the valid extract, which the tests change.
CITATION_LINE = EXTRACT_TEXT.split("\n").index("- Citation: " + CITATION) + 1


def extraction_of(pdf: str) -> str:
    return pdf[:-len(".pdf")] + ".txt"


def with_stored(pdf: str, address: str = "https://www.medicaid.gov/stored.pdf") -> Corpus:
    """The valid corpus with `pdf` stored, its cited_url `address`, and its two-page text extraction beside it."""
    corpus = Corpus()
    content = b"%PDF-1.7\n"
    corpus.files[pdf] = content
    add_entry(corpus, pdf, content, cited_url=address)
    extraction = extraction_of(pdf)
    corpus.files[extraction] = EXTRACTION_TEXT
    add_entry(corpus, extraction, EXTRACTION_TEXT.encode("utf-8"), kind="derived", retrievals=[], derived_from=pdf,
              derivation=PDF_DERIVATION.replace(PDF, pdf).replace(PDF_EXTRACTION, extraction))
    return corpus


def citing(corpus: Corpus, citation: str, source: str = NOT_STORED) -> Corpus:
    """`corpus` with the second row's Citation, and its rule item's, made `citation`, and its Source `source`."""
    corpus.files[EXTRACT] = extract_with("- Citation: " + CITATION + "\n- Source: " + NOT_STORED,
                                         "- Citation: " + citation + "\n- Source: " + source)
    corpus.files[TOPIC] = topic_with("[notice-response-period] " + CITATION, "[notice-response-period] " + citation)
    return corpus


def resting_on(pdf: str) -> str:
    return extraction_of(pdf) + ':2 "A State must verify."'


# The four documents the close-out's third review keyed, on the 14 rows whose Citations rendered as text, each by the
# words its rows' Citations name it by. The State Medicaid Manual's stored copy is a zip, and its rows rest on a text
# file derived from it, which MANUAL_TEXT is.
SHO = "docs/domain/sources/cms/sho-16-007.pdf"
FRAILTY_DECK = "docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.pdf"
RENEWAL_DECK = "docs/domain/sources/cms/elig-redet-section-71107-deck-2026-04-03.pdf"
MANUAL = "docs/domain/sources/cms/smm-chapter-3-p45_03.zip"
MANUAL_TEXT = "docs/domain/sources/cms/smm-chapter-3-3257-to-3259.8.txt"


def with_manual() -> Corpus:
    """The valid corpus with MANUAL stored, its cited_url an address, and MANUAL_TEXT derived from it."""
    corpus = Corpus()
    content = b"PK\x03\x04"
    corpus.files[MANUAL] = content
    add_entry(corpus, MANUAL, content, cited_url="https://www.cms.gov/manual")
    corpus.files[MANUAL_TEXT] = EXTRACTION_TEXT
    add_entry(corpus, MANUAL_TEXT, EXTRACTION_TEXT.encode("utf-8"), kind="derived", retrievals=[],
              derived_from=MANUAL, derivation="not recorded")
    return corpus


class GuidanceLinkTest(CorpusTestCase):
    """2.6b's call 7 (R2-5), 2.6d's call 3 (R2-3), 2.8a's call 8 (R2-9, R2-11) and 2.8c's call 11 (R2-2)."""

    def test_a_row_resting_on_a_keyed_document_whose_citation_links_it_passes(self):
        for pdf, citation in ((LETTER, CITATION + "; CMS SMD 26-001, p. 1"),
                              (BULLETIN, CITATION + "; CMS CIB of 2026-11-18, slide 2")):
            with self.subTest(pdf=pdf):
                self.assertPasses(run_checker(citing(with_stored(pdf), citation, resting_on(pdf))))

    def test_a_row_resting_on_a_keyed_document_whose_citation_does_not_link_it_fails(self):
        for pdf, citation, key in ((LETTER, CITATION + "; CMS SMD 26-01, p. 1", "CMS SMD 26-001"),
                                   (BULLETIN, CITATION + "; CMS CIB of 2026-11-8, slide 2", "CMS CIB of 2026-11-18"),
                                   (BULLETIN, CITATION, "CMS CIB of 2026-11-18")):
            with self.subTest(citation=citation):
                result = run_checker(citing(with_stored(pdf), citation, resting_on(pdf)))
                self.assertFails(result, EXTRACT, CITATION_LINE,
                                 "Citation: a Source rests on {}, and the Citation does not link it; name it {}, as "
                                 "scripts/review_pages/constants.py keys it".format(pdf, key))
                self.assertEqual(result.stdout.count("the Citation does not link it"), 1)

    def test_a_document_the_manifest_gives_no_address_is_not_checked(self):
        corpus = with_stored(LETTER, address="not recorded")
        self.assertPasses(run_checker(citing(corpus, CITATION + "; CMS SMD 26-01, p. 1", resting_on(LETTER))))

    def test_a_row_resting_on_an_unkeyed_document_fails(self):
        # The close-out's third review: a stored CMS document no key names renders as text, so a reviewer gets no
        # link. Before, such a row was not checked.
        pdf = "docs/domain/sources/cms/other-guidance.pdf"
        result = run_checker(citing(with_stored(pdf), CITATION + "; CMS Other Guidance, p. 1", resting_on(pdf)))
        self.assertFails(result, EXTRACT, CITATION_LINE,
                         "Citation: a Source rests on {}, which no key in scripts/review_pages/constants.py names, so "
                         "the Citation does not link it; key it there by the words the Citation names it by".format(
                             pdf))
        self.assertEqual(result.stdout.count("the Citation does not link it"), 1)
        corpus = with_stored(pdf, address="not recorded")
        self.assertPasses(run_checker(citing(corpus, CITATION, resting_on(pdf))))

    def test_a_row_resting_on_a_document_outside_cms_is_not_checked(self):
        pdf = "docs/domain/sources/other/guidance.pdf"
        self.assertPasses(run_checker(citing(with_stored(pdf), CITATION, resting_on(pdf))))

    def test_the_four_documents_keyed_by_the_third_review_link_in_their_rows_words(self):
        for pdf, part in ((SHO, "CMS SHO 16-007, Q1, p. 2"),
                          (FRAILTY_DECK, "CMS, Implementing Medical Frailty Under Community Engagement, slide 10"),
                          (RENEWAL_DECK, "CMS section 71107 overview slide deck of 2026-04-03, slides 17-18")):
            with self.subTest(pdf=pdf):
                self.assertPasses(run_checker(citing(with_stored(pdf), CITATION + "; " + part, resting_on(pdf))))
        part = "State Medicaid Manual, Chapter 3, sections 3258.10.C.5 and 3259.8.A"
        self.assertPasses(run_checker(citing(with_manual(), CITATION + "; " + part, MANUAL_TEXT + ':2 "A State must '
                                             'verify."')))

    def test_a_row_resting_on_a_text_file_derived_from_a_keyed_document_whose_citation_drifts_fails(self):
        result = run_checker(citing(with_manual(), CITATION + "; State Medicaid Manual, Chap. 3, section 3258",
                                    MANUAL_TEXT + ':2 "A State must verify."'))
        self.assertFails(result, EXTRACT, CITATION_LINE,
                         "Citation: a Source rests on {}, and the Citation does not link it; name it State Medicaid "
                         "Manual, Chapter 3, as scripts/review_pages/constants.py keys it".format(MANUAL))


class GuidancePageTest(CorpusTestCase):
    """2.8c's call 11 (R2-2, its page number part)."""

    def test_pages_the_stored_copy_has_pass(self):
        for pages in ("p. 1", "p. 2", "pp. 1, 2", "pp. 1-2", "pp. 1 and 2", "pp. 1, 1 and 1-2"):
            with self.subTest(pages=pages):
                corpus = citing(with_stored(LETTER), CITATION + "; CMS SMD 26-001, " + pages, resting_on(LETTER))
                self.assertPasses(run_checker(corpus))

    def test_a_page_the_stored_copy_lacks_fails(self):
        for pdf, part, page in ((LETTER, "CMS SMD 26-001, p. 3", 3), (LETTER, "CMS SMD 26-001, pp. 1, 2-4", 4),
                                (LETTER, "CMS SMD 26-001, pp. 1 and 5", 5), (LETTER, "CMS SMD 26-001, p. 0", 0),
                                (BULLETIN, "CMS CIB of 2026-11-18, posted 2026-11-18, p. 7", 7)):
            with self.subTest(part=part):
                result = run_checker(citing(with_stored(pdf), CITATION + "; " + part, resting_on(pdf)))
                self.assertFails(result, EXTRACT, CITATION_LINE,
                                 "Citation: {!r} names page {}, and {}, the text extraction of its stored copy, has "
                                 "pages 1 to 2".format(part, page, extraction_of(pdf)))

    def test_a_slide_number_is_not_checked(self):
        corpus = citing(with_stored(BULLETIN), CITATION + "; CMS CIB of 2026-11-18, slide 26", resting_on(BULLETIN))
        self.assertPasses(run_checker(corpus))


class FaqAddressTest(CorpusTestCase):
    """2.6c's call 3 (R2-5): the copy is found by the FAQ's number, so a wrong date would link quietly."""

    def with_faq(self) -> Corpus:
        corpus = Corpus()
        corpus.files[FAQ] = b"<html>An FAQ.</html>\n"
        add_entry(corpus, FAQ, b"<html>An FAQ.</html>\n", cited_url=FAQ_ADDRESS)
        return corpus

    def test_the_address_of_the_stored_copy_passes(self):
        citation = CITATION + "; CMS, Medicaid and CHIP FAQ, 2012-05-21, medicaid.gov/faq/2020-04-14/93181"
        self.assertPasses(run_checker(citing(self.with_faq(), citation)))

    def test_another_date_for_a_stored_number_fails(self):
        citation = CITATION + "; CMS, Medicaid and CHIP FAQ, 2012-05-21, medicaid.gov/faq/2020-04-15/93181"
        self.assertFails(run_checker(citing(self.with_faq(), citation)), EXTRACT, CITATION_LINE,
                         "Citation: medicaid.gov/faq/2020-04-15/93181 is not the address the manifest gives the "
                         "stored copy of FAQ 93181, " + FAQ_ADDRESS)

    def test_an_faq_with_no_stored_copy_is_not_checked(self):
        citation = CITATION + "; CMS, Medicaid and CHIP FAQ, 2013-08-09, medicaid.gov/faq/2020-04-13/92581"
        self.assertPasses(run_checker(citing(self.with_faq(), citation)))


if __name__ == "__main__":
    unittest.main()
