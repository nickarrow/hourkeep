"""The words and links each row, open question and state fact shows: its citation linked to the official text,
whether a state can choose differently, which way an error would cost a person, who checked it and how, and the
three ways to comment on it."""

from __future__ import annotations

import re
from datetime import date
from typing import Callable, List, Optional, Sequence, Tuple
from urllib.parse import quote

from corpus_check.constants import QUOTATION_MARKS, STATE_ELECTION

from .constants import (
    ANY_EDITION, CCR_DRAFT_PART, CCR_DRAFT_SOURCE, CCR_PART, CCR_SOURCE, CFR_DEFINITIONS, CFR_LISTED, CFR_PARAGRAPH,
    CFR_PART, CFR_SECTION_SIGN, CFR_TITLE, CFR_TITLE_42, CFR_URL, COURT_CASES, DOCKET_ENTRY_PART, EMAIL, FAQ_PART,
    FAQ_SOURCE, FR_PART, FR_URL, GOOGLE_FORM_FOR, GUIDANCE_PART, GUIDANCE_SOURCE, ISO_DATE, ISSUE_FORM, MONTHS,
    NOT_RECORDED, PUBLIC_LAW_PART, PUBLIC_LAW_URL, SMD_PART, SMD_SOURCE, SSA_PART, SSA_URL, USC_EDITION, USC_PART,
    USC_SOURCE,
)

IF_WRONG = {
    "dangerous": "a person on Medicaid could do less than the rules ask of them.",
    "burdensome": "a person on Medicaid could do more than the rules ask of them.",
    "neither": "only a citation, a date or context would be off.",
}

# A Verified value: its date, its method, and the person who checked it, if one did.
VERIFIED = re.compile(r"^(\d{4}-\d{2}-\d{2}), (read in source|ledger \S+|expert review)(?:, by (.+))?$")


def source_address(manifest: dict, path_matches) -> Optional[str]:
    """The cited_url of the last manifest entry whose path `path_matches` accepts, or else the first served_url it
    records; None when no entry gives one."""
    found = None
    for entry in manifest.get("sources", []):
        if isinstance(entry, dict) and path_matches(str(entry.get("path", ""))):
            found = entry
    if found is None:
        return None
    if found.get("cited_url", NOT_RECORDED) != NOT_RECORDED:
        return found["cited_url"]
    return served_address(found)


def served_address(entry: dict) -> Optional[str]:
    """The first served_url a manifest entry records, or None."""
    for retrieval in entry.get("retrievals", []):
        if isinstance(retrieval, dict) and retrieval.get("served_url", NOT_RECORDED) != NOT_RECORDED:
            return retrieval["served_url"]
    return None


def entry_address(manifest: dict, path: str) -> Optional[str]:
    """The first served_url of the manifest entry at `path`, or None when there is no such entry or it records none."""
    for entry in manifest.get("sources", []):
        if isinstance(entry, dict) and entry.get("path") == path:
            return served_address(entry)
    return None


def heading_anchor(heading: str) -> str:
    """The anchor GitHub gives a heading: its text in lowercase, with every character taken out but letters, digits,
    hyphens, underscores and spaces, and each space made a hyphen."""
    return re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")


def section_address(title: str, section: str, paragraph: str) -> str:
    """The eCFR's current page for a section of the title, at the paragraph, such as (c)(2), if one is given. An item
    of a definitions paragraph in CFR_DEFINITIONS is at the definitions paragraph."""
    definitions = CFR_DEFINITIONS.get((title, section))
    if definitions is not None and paragraph.startswith(definitions + "("):
        paragraph = definitions
    address = CFR_URL.format(title, section)
    return address + CFR_PARAGRAPH.format(quote(section + paragraph, safe="")) if paragraph else address


def cfr_address(match) -> str:
    """The eCFR's current section a CFR_PART match names, in its title, at the paragraph it names, if it names
    one."""
    return section_address(*match.group(1, 2, 3))


def cite_part(part: str, manifest: dict, entries: Optional[str] = None, editions: Sequence[str] = ()) -> str:
    """One part of a citation, the words its pattern matches linked to the official text, or the part as it is.
    `entries` is the path of the stored entries of the case the citation names, with {} for the entry's number, or
    None when it names no such case. `editions` are the years of the United States Code the citation names, of which
    a U.S.C. part links only a stored copy; where it names none, the copy last in the manifest is linked."""
    edition = "(?:" + "|".join(editions) + ")" if editions else ANY_EDITION
    linkers = (
        (CFR_PART, cfr_address),
        (FR_PART, lambda match: FR_URL.format(match.group(1), match.group(2))),
        (SMD_PART, lambda match: source_address(manifest, lambda path: path == SMD_SOURCE[match.group(1)])),
        (GUIDANCE_PART,
         lambda match: source_address(manifest, lambda path: path == GUIDANCE_SOURCE[match.group(1)])),
        (FAQ_PART, lambda match: source_address(manifest, re.compile(FAQ_SOURCE.format(match.group(1))).match)),
        (CCR_PART, lambda match: source_address(manifest, lambda path: CCR_SOURCE.match(path) is not None)),
        (CCR_DRAFT_PART,
         lambda match: source_address(manifest, lambda path: CCR_DRAFT_SOURCE.match(path) is not None)),
        (SSA_PART, lambda match: SSA_URL[match.group(1)]),
        (PUBLIC_LAW_PART, lambda match: PUBLIC_LAW_URL),
        (USC_PART, lambda match: source_address(manifest, re.compile(
            USC_SOURCE.format(re.escape(match.group(1)), re.escape(match.group(2).lower()), edition)).match)),
        (DOCKET_ENTRY_PART,
         lambda match: entry_address(manifest, entries.format(match.group(1))) if entries is not None else None),
    )
    for pattern, address in linkers:
        match = pattern.search(part)
        if match is None:
            continue
        url = address(match)
        if url is None:
            return part
        return part[:match.start()] + "[" + match.group(0) + "](" + url + ")" + part[match.end():]
    return part


def cite(citation: str, manifest: dict) -> str:
    """A Citation, each part, separated by '; ', linked where the pages know its official text. A docket entry links
    only where the citation names the docket number of a case in COURT_CASES, which a later part may leave out, and
    a U.S.C. section only to a stored copy of an edition the citation names, USC_EDITION, where it names one."""
    entries = next((path for number, path in COURT_CASES.items() if number in citation), None)
    editions = USC_EDITION.findall(citation)
    return "; ".join(cite_part(part, manifest, entries, editions) for part in citation.split("; "))


def cite_in_text(text: str) -> str:
    """Prose with every 42, 28, 44, 29, 34, 45 or 26 CFR and Federal Register citation in it linked to the official
    text, as a Citation's are. The bare sections listed straight after a 42 CFR reference link to title 42 too, and so
    does a section-sign reference where the text names 42 CFR and no other title. A full stop that ends the sentence
    stays outside the link."""
    def linked(words: str, address: str) -> str:
        stop = "." if words.endswith(".") else ""
        return "[" + words[:len(words) - len(stop)] + "](" + address + ")" + stop

    def title_42(section: str, paragraph: str) -> str:
        return section_address(CFR_TITLE_42, section, paragraph)

    titles = set(CFR_TITLE.findall(text))
    pieces, position = [], 0
    for match in CFR_PART.finditer(text):
        pieces += [text[position:match.start()], linked(match.group(0), cfr_address(match))]
        position = match.end()
        listed = CFR_LISTED.match(text, position) if match.group(1) == CFR_TITLE_42 else None
        while listed is not None:
            separator = listed.group(1)
            pieces += [separator, linked(listed.group(0)[len(separator):], title_42(*listed.group(2, 3)))]
            position = listed.end()
            listed = CFR_LISTED.match(text, position)
    text = "".join(pieces) + text[position:]
    if titles == {CFR_TITLE_42}:
        text = CFR_SECTION_SIGN.sub(lambda match: linked(match.group(0), title_42(*match.group(1, 2))), text)
    return FR_PART.sub(lambda match: linked(match.group(0), FR_URL.format(match.group(1), match.group(2))), text)


def quotations(text: str) -> List[Tuple[int, int]]:
    """The start and end of each quotation in `text`, its marks included, in order. The marks are the checker's
    QUOTATION_MARKS: a curly opening mark runs to the next curly closing mark, and a straight mark to the next
    straight mark. A straight mark just after a letter or digit, such as the inch mark in 12", opens none, and a mark
    with nothing to close it opens none, so a stray mark leaves the rest of the text as it is."""
    spans: List[Tuple[int, int]] = []
    index = 0
    while index < len(text):
        mark = text[index]
        closing = None
        if mark == QUOTATION_MARKS[1]:
            closing = QUOTATION_MARKS[2]
        elif mark == QUOTATION_MARKS[0] and (index == 0 or not text[index - 1].isalnum()):
            closing = QUOTATION_MARKS[0]
        end = -1 if closing is None else text.find(closing, index + 1)
        if end == -1:
            index += 1
            continue
        spans.append((index, end + 1))
        index = end + 1
    return spans


def month_first(text: str) -> str:
    """`text` with each date written YYYY-MM-DD that is a day that exists written month first, with the month spelled
    out, as docs/content-standard.md writes dates for people: 2026-12-09 becomes December 9, 2026. A date inside a
    quotation, as quotations finds them, stays as written, and so does one ISO_DATE takes for part of a word, a path
    or an address, and one that is no day, which the checker reports where its field requires a date."""
    def spelled(match) -> str:
        year, month, day = (int(part) for part in match.groups())
        try:
            date(year, month, day)
        except ValueError:
            return match.group(0)
        return "{} {}, {}".format(MONTHS[month - 1], day, year)
    pieces: List[str] = []
    position = 0
    for start, end in quotations(text):
        pieces += [ISO_DATE.sub(spelled, text[position:start]), text[start:end]]
        position = end
    return "".join(pieces) + ISO_DATE.sub(spelled, text[position:])


def sentence(text: str) -> str:
    text = text.strip()
    if not text:
        return text
    text = text[0].upper() + text[1:]
    return text if text.endswith(".") else text + "."


def state_choice(election: str, linked: Callable[[str], str] = lambda text: text) -> List[str]:
    """The list lines saying whether a state can choose differently: 'No.', or 'Yes.' and what the state chooses,
    then what applies where it has not chosen on a line of its own. `linked` adds links to the words of a yes."""
    match = STATE_ELECTION.match(election)
    if match is None:
        return ["- Can a state choose differently? " + sentence(election)]
    applies = match.group(2).strip()
    return ["- Can a state choose differently? Yes. " + linked(sentence("the state chooses " + match.group(1))),
            "- If the state has not chosen: " + linked(applies if applies.endswith(".") else applies + ".")]


def if_wrong(direction: str) -> str:
    return IF_WRONG.get(direction, direction)


def checked(verified: str) -> str:
    """Who checked a row or state fact and how, from a row's Verified value or a fact's checked value, which share a
    vocabulary. A value outside the vocabulary is shown as it is; the checker reports it."""
    if verified == "no":
        return "not yet."
    match = VERIFIED.match(verified)
    if match is None:
        return sentence(verified)
    date, method, person = match.groups()
    if person is None and method == "read in source":
        return date + " by an AI agent reading the stored text."
    if person is None and method.startswith("ledger "):
        return date + " by an AI agent, through the 2026-10-16 research ledger."
    if person is not None and method == "read in source":
        return "{} by {}, reading the official text.".format(date, person)
    if person is not None and method.startswith("ledger "):
        return "{} by {}, through the 2026-10-16 research ledger.".format(date, person)
    if person is not None and method == "expert review":
        return "{} by {}, from their own knowledge.".format(date, person)
    return sentence(verified)


def comment_links(name: str) -> str:
    """The three ways to comment on the row, open question or state fact `name`, each carrying the name."""
    encoded = quote(name, safe=":")
    return ("[on GitHub]({0}&row={1}&title=Review:%20{1}), [on Google Forms (no account needed)]({2}{1}), "
            "[by email](mailto:{3}?subject=Review:%20{1})").format(ISSUE_FORM, encoded, GOOGLE_FORM_FOR, EMAIL)
