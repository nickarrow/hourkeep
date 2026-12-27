"""What a row's Citation links to on the review pages, checked against what the row rests on (decision record 0036,
which takes 2.7b-1's call 5 and the findings joined to it). A row whose Source rests on a CMS document that
GUIDANCE_SOURCE or SMD_SOURCE in scripts/review_pages/constants.py keys, or on a file the manifest derives from it,
such as its text extraction, has a Citation the generator links to that document's address, so a Citation whose
words drift from the key fails. So does a row resting on any other stored document in CMS_FOLDER that the manifest
gives an address, whose Citation the generator cannot link, since no key names it (the close-out's third review, on
the 14 rows whose Citations rendered as text). A page a Citation names after such a key, "p. N" or "pp. N, N-N and
N", is one the stored copy's text extraction has. A CMS FAQ's address in a Citation, medicaid.gov/faq/<date>/<number>,
is the address the manifest gives the stored copy that FAQ_SOURCE finds by the number, since the link is made by the
number alone."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Dict, List, Optional, Set

from review_pages import links
from review_pages.constants import FAQ_PART, FAQ_SOURCE, GUIDANCE_PART, GUIDANCE_SOURCE, SMD_PART, SMD_SOURCE

from .constants import MANIFEST, NOT_RECORDED, PAGE_MARKER, SOURCE
from .files import read_lines, read_listed
from .report import Problem
from .rows import Row, problem

# The pages a Citation names after a key: "p. 3", "pp. 4, 8", "pp. 2 and 5-6".
PAGES = re.compile(r"\bpp?\. (\d+(?:-\d+)?(?:(?:, | and )\d+(?:-\d+)?)*)")
CMS_FOLDER = "docs/domain/sources/cms/"  # the stored CMS documents, each of which a row's Citation must link
# The keys' words, by the path each keys: a CMS letter's are "CMS SMD" and its number.
KEYS = dict([(path, key) for key, path in GUIDANCE_SOURCE.items()]
            + [(path, "CMS SMD " + number) for number, path in SMD_SOURCE.items()])


def read_manifest(root: Path, files: Optional[List[str]]) -> dict:
    """The manifest, read leniently; check_manifest reports its own problems."""
    data = read_listed(root, MANIFEST, files)
    try:
        manifest = json.loads(data.decode("utf-8")) if data is not None else {}
    except ValueError:
        manifest = {}
    return manifest if isinstance(manifest, dict) else {}


def derived_from(manifest: dict) -> Dict[str, str]:
    """The file each manifest path is derived from, such as the PDF its text extraction is made from, where the
    manifest records one."""
    return {entry["path"]: entry["derived_from"] for entry in manifest.get("sources", [])
            if isinstance(entry, dict) and isinstance(entry.get("path"), str)
            and isinstance(entry.get("derived_from"), str) and entry["derived_from"] != NOT_RECORDED}


def page_numbers(root: Path, pdf: str) -> Optional[Set[int]]:
    """The pages the text extraction beside `pdf` marks with its `[[page N]]` lines, or None when it cannot be read."""
    lines = read_lines(root / (pdf[:-len(".pdf")] + ".txt"))
    if lines is None:
        return None
    return {int(match.group(1)) for match in map(PAGE_MARKER.match, lines) if match}


def check_drift(row: Row, line: int, cited: str, manifest: dict, derived: Dict[str, str],
                problems: List[Problem]) -> None:
    """Each keyed document, or document in CMS_FOLDER, a Source of the row rests on, once, directly or through a file
    `derived` from it, that the manifest gives an address and the Citation does not link to it."""
    rests_on: List[str] = []
    for value in row.values("Source"):
        match = SOURCE.match(value)
        path = derived.get(match.group(1), match.group(1)) if match else ""
        if (path in KEYS or path.startswith(CMS_FOLDER)) and path not in rests_on:
            rests_on.append(path)
    for path in rests_on:
        address = links.source_address(manifest, lambda listed, path=path: listed == path)
        if address is None or "](" + address + ")" in cited:
            continue
        if path in KEYS:
            problem(problems, line, "Citation: a Source rests on {}, and the Citation does not link it; name it {}, "
                    "as scripts/review_pages/constants.py keys it".format(path, KEYS[path]))
        else:
            problem(problems, line, "Citation: a Source rests on {}, which no key in scripts/review_pages/constants.py "
                    "names, so the Citation does not link it; key it there by the words the Citation names it by"
                    .format(path))


def check_pages(root: Path, line: int, citation: str, pages: Dict[str, Optional[Set[int]]],
                problems: List[Problem]) -> None:
    """Each page a part of the Citation names after a key that the key's stored copy's text extraction lacks."""
    for part in citation.split("; "):
        key = GUIDANCE_PART.search(part)
        path = GUIDANCE_SOURCE[key.group(1)] if key else None
        if key is None:
            key = SMD_PART.search(part)
            path = SMD_SOURCE[key.group(1)] if key else None
        named = PAGES.search(part, key.end()) if key else None
        if named is None or path is None:
            continue
        if path not in pages:
            pages[path] = page_numbers(root, path)
        held = pages[path]
        if not held:
            continue
        for number in sorted({int(number) for number in re.findall(r"\d+", named.group(1))}):
            if number not in held:
                problem(problems, line, "Citation: {!r} names page {}, and {}, the text extraction of its stored copy, "
                        "has pages 1 to {}".format(part, number, path[:-len(".pdf")] + ".txt", max(held)))


def check_faq_addresses(line: int, citation: str, manifest: dict, problems: List[Problem]) -> None:
    """Each FAQ address in the Citation whose number has a stored copy with another address."""
    for match in FAQ_PART.finditer(citation):
        address = links.source_address(manifest, re.compile(FAQ_SOURCE.format(match.group(1))).match)
        if address is not None and not re.search(r"(?<![\w-])" + re.escape(match.group(0)) + r"/?$", address):
            problem(problems, line, "Citation: {} is not the address the manifest gives the stored copy of FAQ {}, {}"
                    .format(match.group(0), match.group(1), address))


def check_citation_links(root: Path, rows: List[Row], files: Optional[List[str]], problems: List[Problem]) -> None:
    manifest = read_manifest(root, files)
    derived = derived_from(manifest)
    pages: Dict[str, Optional[Set[int]]] = {}  # each keyed PDF's pages, read once
    for row in rows:
        field = next((field for field in row.fields if field.name == "Citation" and field.value), None)
        if field is None:
            continue
        check_drift(row, field.line, links.cite(field.value, manifest), manifest, derived, problems)
        check_pages(root, field.line, field.value, pages, problems)
        check_faq_addresses(field.line, field.value, manifest, problems)
