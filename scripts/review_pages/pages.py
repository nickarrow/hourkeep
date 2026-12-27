"""The text of each review page but the landing page: one per topic file, each row linking every question still open
whose Raised names it; the open questions, with those holding a working answer after the other open ones, the
questions a published source answers after them and those moved to the state facts last, every date in their text
written month first; and the state facts, with a choice fact's line for which of its two rows applies."""

from __future__ import annotations

import re
from typing import Dict, List, Optional, Sequence, Set

from corpus_check.constants import (
    ANSWERED_FIELD, CHOICE_KEY, CHOICE_PAIRS, DOMAIN, IDENTIFIER_SHAPED, MOVED, MOVED_FIELD, NEXT_STEP_FIELD,
    PLAIN_FIELDS, PLAIN_QUESTION_FIELD, PLAIN_WORKING_ANSWER_FIELD, ROWS_FIELD, SOURCE, SUMMARY_FIELD, UNDERSTOOD,
    WORKING_ANSWER, WORKING_ANSWER_FIELD,
)
from corpus_check import reading_level
from corpus_check.questions import open_reasons
from corpus_check.quotes import unknown_titles
from corpus_check.rows import Row

from . import links
from .constants import (
    ANSWERED_GROUP, ANSWERED_OPENING, CONFLICT_GROUP, CONFLICT_REASON, DOMAIN_FROM_REVIEW, EXTRACT_FROM_REVIEW,
    FEDERAL_GROUP, IF_WORKING_ANSWER_WRONG, IN_THE_RECORD_LABEL, LANDING_PAGE, MOVED_GROUP, MOVED_OPENING,
    NEXT_STEP_LABEL, NOT_STORED_ADDRESS, OPEN_QUESTIONS_PAGE, ORIENTATION_GRADE_CEILING, ORIENTATION_SENTENCE_MAX_WORDS,
    PLAIN_ANSWER_LABEL, PLAIN_OPENING, QUESTION_GROUPS, START_HERE_MAX_ROWS, STATE_CHOICE_GROUP, STATE_CHOICE_REASON,
    STATE_RULES_GROUP, THE_RECORD_LABEL, UNDERSTOOD_LABEL, WAITS_ON_LABEL, WORKING_ANSWER_GROUP, WORKING_ANSWER_LABEL,
    WORKING_ANSWER_OPENING,
)
from .corpus import Question, Topic

# A word that may be a row's identifier, which is linked when it is one. It is wider than IDENTIFIER_SHAPED, the
# shape an orientation's words are checked against, because linking reaches any identifier the extract allows, while
# the check only has to find misspellings without taking dates and numbers for identifiers.
IDENTIFIER_WORD = re.compile(r"(?<![a-z0-9-])[a-z0-9]+(?:-[a-z0-9]+)*(?![a-z0-9-])")
OPEN_QUESTION = re.compile(r"\bopen question\b")
PAGE_TITLE = "Open questions"  # the open questions page's title, whose anchor no question's may share
GENERATED = ("This page is generated from HourKeep's policy rows and is not edited by hand. "
             "[How to review and comment](" + LANDING_PAGE + ").")
REAL_CASE = "Never post or send anything about a real person's case."
# The three statuses of a state fact, as the Formats define them under "State facts", and the sentence on a part of a
# fact, value, choice or counts_from, written not published, which decision record 0006 allows.
STATUS_DEFINITIONS = [
    "Each fact's status says how its value is known:",
    "",
    "- known: a source states the value.",
    "- inferred: the value is worked out from what a source does say, and its note says from what.",
    "- not published: no source found publishes the value, and its note says where and when the search ran.",
    "",
    "A part of a fact, such as what a period counts from, may be not published while the rest is known.",
    "",
]


def header(title: str) -> List[str]:
    """A page's title, the line saying it is generated, and the line saying not to send a real person's case."""
    return ["# " + title, "", GENERATED, "", REAL_CASE, ""]


def first(row: Row, name: str) -> str:
    values = row.values(name)
    return values[0] if values else ""


def linked_words(text: str, rows: Dict[str, Row], pages: Dict[str, str], questions: Sequence[str] = ()) -> str:
    """`text` with every whole word that is a row's identifier linked to its row. Each 'open question' in it links to
    the question `questions` names for it, in order, at the question's heading on the open questions page; where
    `questions` names none, the first links to the page."""
    text = IDENTIFIER_WORD.sub(lambda match: row_link(match.group(0), pages) if match.group(0) in rows
                               else match.group(0), text)
    if not questions:
        return OPEN_QUESTION.sub("[open question](" + OPEN_QUESTIONS_PAGE + ")", text, count=1)
    titles = iter(questions)
    return OPEN_QUESTION.sub(lambda match: "[open question]({}#{})".format(
        OPEN_QUESTIONS_PAGE, links.heading_anchor(next(titles))), text)


def check_orientation(name: str, orientation: str, rows: Dict[str, Row], questions: Sequence[str],
                      headings: Set[str]) -> None:
    """Raises ValueError when the orientation of the topic file `name` holds a word shaped like an identifier that is
    no row's; names questions, by title, other than those in `headings`, the open questions still open on the page;
    names more or fewer questions than it holds words 'open question'; holds more than one and names none; or quotes
    a title after "open question", as the checker's quotes.py reads one, that is not in `headings` (decision record
    0036). Then
    it raises ValueError when a paragraph of it, a part between blank lines, has no words, before anything is
    measured. Then, with each word shaped like an identifier that is a row's counted as one word of one syllable, it
    raises ValueError when the orientation's grade, rounded to one decimal place, is over ORIENTATION_GRADE_CEILING,
    when the grade of a paragraph of it, rounded the same way, is over that ceiling too, or when a sentence of it has
    more than ORIENTATION_SENTENCE_MAX_WORDS words."""
    unknown = [word for word in IDENTIFIER_SHAPED.findall(orientation) if word not in rows]
    if unknown:
        raise ValueError("the orientation of {}.md holds {}, which names no row".format(name, ", ".join(unknown)))
    held = len(OPEN_QUESTION.findall(orientation))
    if (questions or held > 1) and len(questions) != held:
        raise ValueError("the orientation of {}.md holds {} 'open question' and names {} questions for them".format(
            name, held, len(questions)))
    missing = [title for title in questions if title not in headings]
    if missing:
        raise ValueError("the orientation of {}.md names questions that are not open questions on the open questions "
                         "page: {}".format(name, "; ".join(missing)))
    quoted = unknown_titles(orientation, headings)
    if quoted:
        raise ValueError("the orientation of {}.md quotes {!r} after 'open question', and it is not an open question "
                         "on the open questions page".format(name, quoted[0][1]))
    paragraphs = orientation.split("\n\n")
    for number, paragraph in enumerate(paragraphs, 1):
        if not reading_level.words(paragraph):
            raise ValueError("the orientation of {}.md has paragraph {} with no words".format(name, number))
    grade = reading_level.grade_counting_identifiers(orientation, rows)
    if grade > ORIENTATION_GRADE_CEILING:
        raise ValueError("the orientation of {}.md is at grade {:.1f}, over the ceiling of {:.1f}".format(
            name, grade, ORIENTATION_GRADE_CEILING))
    for number, paragraph in enumerate(paragraphs, 1):
        grade = reading_level.grade_counting_identifiers(paragraph, rows)
        if grade > ORIENTATION_GRADE_CEILING:
            raise ValueError("the orientation of {}.md has paragraph {} at grade {:.1f}, over the ceiling of {:.1f}"
                             .format(name, number, grade, ORIENTATION_GRADE_CEILING))
    for sentence in reading_level.split_sentences(orientation):
        count = len(reading_level.words(sentence))
        if count > ORIENTATION_SENTENCE_MAX_WORDS:
            raise ValueError("the orientation of {}.md has a sentence of {} words, over the limit of {}: {}".format(
                name, count, ORIENTATION_SENTENCE_MAX_WORDS, sentence))


def not_stored_lines(row: Row) -> List[str]:
    """A line giving the address of each Source of the row that is not stored yet, linked."""
    addresses = [match.group(1) for match in map(NOT_STORED_ADDRESS.match, row.values("Source")) if match]
    return ["- Source, not stored yet: [{0}]({0})".format(address) for address in addresses]


def waits_on_lines(titles: Sequence[str]) -> List[str]:
    """A line for each of `titles`, the questions still open whose Raised names a row, linking it by the anchor GitHub
    gives its title on the open questions page, which a heading showing its plain question carries too."""
    return [WAITS_ON_LABEL + "[{}]({}#{})".format(title, OPEN_QUESTIONS_PAGE, links.heading_anchor(title))
            for title in titles]


def row_section(row: Row, manifest: dict, rows: Dict[str, Row], pages: Dict[str, str],
                waits_on: Sequence[str] = ()) -> List[str]:
    """A row: its identifier as the heading, its rule, citation and sources not stored yet, whether a state can choose,
    a line for each of `waits_on`, the questions still open whose Raised names it, then which way an error would cost
    a person, who checked it, the comment links and the link to the full row."""
    identifier = row.identifier
    return [
        "### " + identifier,
        "",
        "- The rule: " + first(row, "Rule"),
        "- From: " + links.cite(first(row, "Citation"), manifest),
    ] + not_stored_lines(row) + links.state_choice(
        first(row, "State election"), lambda text: linked_words(text, rows, pages)) + waits_on_lines(waits_on) + [
        "- If this row were wrong: " + links.if_wrong(first(row, "Error direction")),
        "- Checked: " + links.checked(first(row, "Verified")),
        "- Comment: " + links.comment_links(identifier),
        "- Full row, with its sources and notes: [{0} in the rule extract]({1}#{0})".format(identifier,
                                                                                         EXTRACT_FROM_REVIEW),
        "",
    ]


def start_here_section(topic: Topic, start_here: Sequence[str]) -> List[str]:
    """Start here: each group of the topic file holding a start-here row, by its heading, and under it those rows,
    each linked by its name in words, all in the topic file's order. It adds no heading but its own."""
    lines = ["## Start here", ""]
    for heading, identifiers in topic.groups:
        chosen = [identifier for identifier in identifiers if identifier in start_here]
        if chosen:
            lines.append("- " + heading + ":")
            lines += ["  - [{}](#{})".format(identifier.replace("-", " "), identifier) for identifier in chosen]
    return lines + [""]


def topic_page(topic: Topic, rows: Dict[str, Row], start_here: Sequence[str], manifest: dict,
               pages: Dict[str, str], orientation: str, questions: Sequence[str], headings: Set[str],
               waits_on: Optional[Dict[str, List[str]]] = None) -> str:
    """A topic page: its header, its orientation if it has one, Start here if it has start-here rows, then each
    group of the topic file with its rows. `questions` are the titles of the open questions the orientation names,
    each of which must be in `headings`, the titles of the questions still open on the open questions page.
    `waits_on` gives each row the titles of the questions still open whose Raised names it, as raised_by makes it.
    Raises ValueError when `start_here` holds more than START_HERE_MAX_ROWS rows, names one more than once or names
    one the topic file does not hold."""
    waits_on = {} if waits_on is None else waits_on
    if len(start_here) > START_HERE_MAX_ROWS:
        raise ValueError("the topic file {}.md has {} start-here rows, over the limit of {}".format(
            topic.name, len(start_here), START_HERE_MAX_ROWS))
    repeated = sorted({identifier for identifier in start_here if list(start_here).count(identifier) > 1})
    if repeated:
        raise ValueError("start-here rows named more than once for the topic file {}.md: {}".format(
            topic.name, ", ".join(repeated)))
    in_topic = [identifier for _, identifiers in topic.groups for identifier in identifiers]
    missing = [identifier for identifier in start_here if identifier not in in_topic]
    if missing:
        raise ValueError("start-here rows not in the topic file {}.md: {}".format(topic.name, ", ".join(missing)))
    lines = header(topic.title)
    if orientation:
        check_orientation(topic.name, orientation, rows, questions, headings)
        lines += [linked_words(orientation, rows, pages, questions), ""]
    if start_here:
        lines += start_here_section(topic, start_here)
    for heading, identifiers in topic.groups:
        lines += ["## " + heading, ""]
        for identifier in identifiers:
            if identifier in rows:
                lines += row_section(rows[identifier], manifest, rows, pages, waits_on.get(identifier, ()))
    return "\n".join(lines)


def row_link(identifier: str, pages: Dict[str, str]) -> str:
    """A link to a row on its topic page, or to the extract when no topic page holds it."""
    page = pages.get(identifier)
    target = page + ".md#" + identifier if page else EXTRACT_FROM_REVIEW + "#" + identifier
    return "[{}]({})".format(identifier, target)


def question_group(question: Question) -> str:
    """The group a question goes in: the moved questions if it holds Moved, else the answered questions if it holds
    Answered, else those with a working answer if it holds one, whatever its reasons, else the conflicts if a source
    conflicts, else a state's choice if it turns on one, else the federal rule if CMS, or a policy person, is named
    first to answer it, else a state's own rules. Its reasons are read as the checker reads them."""
    if MOVED_FIELD in question.fields:
        return MOVED_GROUP
    if ANSWERED_FIELD in question.fields:
        return ANSWERED_GROUP
    if WORKING_ANSWER_FIELD in question.fields:
        return WORKING_ANSWER_GROUP
    reasons = open_reasons(question.fields.get("Why it is open", ""))
    if CONFLICT_REASON in reasons:
        return CONFLICT_GROUP
    if STATE_CHOICE_REASON in reasons:
        return STATE_CHOICE_GROUP
    if question.fields.get("Who can answer", "").startswith(("CMS", "a policy person")):
        return FEDERAL_GROUP
    return STATE_RULES_GROUP


def plain_lines(question: Question) -> List[str]:
    """The plain layer of decision record 0028 for an open question holding any of its fields, each a paragraph: the
    plain question as the heading, with an empty anchor inside it carrying the anchor GitHub gives the title, then
    IN_THE_RECORD_LABEL and the title as text, unless the plain question is the title word for word, when the title
    is the heading alone; the summary; PLAIN_ANSWER_LABEL and the plain working answer where it holds one, each CFR
    and Federal Register citation in those two linked and every date in them written month first; then
    THE_RECORD_LABEL. The heading and the title keep their words. A question holding none of them has its title as its
    heading, as before."""
    if not any(name in question.fields for name in PLAIN_FIELDS):
        return ["### " + question.heading, ""]
    plain = question.fields.get(PLAIN_QUESTION_FIELD, question.heading)
    if plain == question.heading:
        lines = ["### " + question.heading, ""]
    else:
        lines = ['### <a id="{}"></a>{}'.format(links.heading_anchor(question.heading), plain), "",
                 IN_THE_RECORD_LABEL + question.heading, ""]
    if SUMMARY_FIELD in question.fields:
        lines += [links.cite_in_text(links.month_first(question.fields[SUMMARY_FIELD])), ""]
    if PLAIN_WORKING_ANSWER_FIELD in question.fields:
        answer = links.month_first(question.fields[PLAIN_WORKING_ANSWER_FIELD])
        lines += [PLAIN_ANSWER_LABEL + links.cite_in_text(answer), ""]
    return lines + [THE_RECORD_LABEL, ""]


def held_up(question: Question, rows: Dict[str, Row]) -> List[str]:
    """The rows a question's Raised names, each once, in the order it names them."""
    named: List[str] = []
    for word in IDENTIFIER_WORD.findall(question.fields.get("Raised", "")):
        if word in rows and word not in named:
            named.append(word)
    return named


def raised_by(questions: List[Question], rows: Dict[str, Row]) -> Dict[str, List[str]]:
    """Each row a question still open names in its Raised, with the titles of those questions in the file's order.
    A question moved to the state facts or answered by a published source names none here (2.10's call 3, decision
    record 0036)."""
    found: Dict[str, List[str]] = {}
    for question in filter(still_open, questions):
        for identifier in held_up(question, rows):
            found.setdefault(identifier, []).append(question.heading)
    return found


def question_section(question: Question, rows: Dict[str, Row], pages: Dict[str, str]) -> List[str]:
    """An open question: its heading and the plain layer it holds, as plain_lines gives them, then why it is open,
    who can answer it, the rows it holds up, each linked, then any understandings and working answer it holds,
    labeled, and the comment links carrying its title. Every date in its text is written month first, as
    links.month_first writes it."""
    return plain_lines(question) + [
        "- Why it is open: " + links.cite_in_text(links.month_first(question.fields.get("Why it is open", ""))),
        "- Who can answer: " + links.cite_in_text(links.month_first(question.fields.get("Who can answer", ""))),
        "- Rows it holds up: " + ", ".join(row_link(identifier, pages) for identifier in held_up(question, rows)),
    ] + working_answer_lines(question) + [
        "- Comment: " + links.comment_links(question.heading),
        "",
    ]


def moved_section(question: Question) -> List[str]:
    """A question whose part moved to the state facts: its old title, the date and the fact's name as text, and the
    comment links carrying the fact's name. A Moved value not in the checker's form is shown as it is, and its
    comment links carry the title. The date is written month first."""
    value = question.fields[MOVED_FIELD]
    match = MOVED.match(value)
    if match is None:
        return ["### " + question.heading, "", "- Moved: " + value,
                "- Comment: " + links.comment_links(question.heading), ""]
    date, name = match.groups()
    return ["### " + question.heading, "", "- Moved on {} to the state fact `{}`".format(links.month_first(date), name),
            "- Comment: " + links.comment_links(name), ""]


def source_link(value: str) -> str:
    """An answered question's Source with its path and line linked to that line of the stored copy, which a reader
    can open to see the quoted words; a value not in a Source's form, which the checker reports, is shown as it
    is."""
    match = SOURCE.match(value)
    if match is None or not match.group(1).startswith(DOMAIN):
        return value
    path, number, words = match.groups()
    return '[{0}:{1}]({2}{3}#L{1}) "{4}"'.format(path, number, DOMAIN_FROM_REVIEW, path[len(DOMAIN):], words)


def answered_section(question: Question, rows: Dict[str, Row], pages: Dict[str, str]) -> List[str]:
    """A question a stored source answers, as decision record 0022 sets out: its old title, the date it was
    answered, every Source linked to the stored copy, the rows its Rows names that exist, each linked, or its value
    as it is when it names none, such as none, its Note, and the comment links carrying its title. Its date, and every
    date in its Note, is written month first; a Source's path and quoted words stay as written."""
    lines = ["### " + question.heading, "", "- Answered on " + links.month_first(question.fields[ANSWERED_FIELD])]
    lines += ["- Source: " + source_link(source) for source in question.sources]
    if ROWS_FIELD in question.fields:
        named: List[str] = []
        for word in IDENTIFIER_WORD.findall(question.fields[ROWS_FIELD]):
            if word in rows and word not in named:
                named.append(word)
        lines.append("- Rows the answer changed or added: " + (", ".join(row_link(identifier, pages)
                                                                   for identifier in named)
                                                         or question.fields[ROWS_FIELD]))
    if "Note" in question.fields:
        lines.append("- Note: " + links.cite_in_text(links.month_first(question.fields["Note"])))
    return lines + ["- Comment: " + links.comment_links(question.heading), ""]


def working_answer_lines(question: Question) -> List[str]:
    """What an open question holds under decision record 0023, each labeled as not published by CMS: every
    understanding, in order, with its date and event, then the working answer with its date, the error direction's
    sentence, as a row's is, and the next step, each CFR and Federal Register citation linked as in Why it is open and
    every date written month first. A value not in the checker's form, which the checker reports, is shown as it is
    after its label, its dates written month first too."""
    lines: List[str] = []
    for value in question.understood:
        match = UNDERSTOOD.match(value)
        lines.append("- {} ({}, from {}): {}".format(
            UNDERSTOOD_LABEL, links.month_first(match.group(1)), links.month_first(match.group(2)),
            links.cite_in_text(links.month_first(match.group(3)))) if match
            else "- {}: {}".format(UNDERSTOOD_LABEL, links.cite_in_text(links.month_first(value))))
    if WORKING_ANSWER_FIELD not in question.fields:
        return lines
    value = question.fields[WORKING_ANSWER_FIELD]
    match = WORKING_ANSWER.match(value)
    lines.append("- {} ({}): {}".format(WORKING_ANSWER_LABEL, links.month_first(match.group(1)),
                                        links.cite_in_text(links.month_first(match.group(2))))
                 if match else "- {}: {}".format(WORKING_ANSWER_LABEL, links.cite_in_text(links.month_first(value))))
    if "Error direction" in question.fields:
        lines.append("- {} {}".format(IF_WORKING_ANSWER_WRONG, links.if_wrong(question.fields["Error direction"])))
    if NEXT_STEP_FIELD in question.fields:
        lines.append("- {} {}".format(NEXT_STEP_LABEL,
                                      links.cite_in_text(links.month_first(question.fields[NEXT_STEP_FIELD]))))
    return lines


def still_open(question: Question) -> bool:
    return question_group(question) not in (ANSWERED_GROUP, MOVED_GROUP)


def check_plain_anchors(questions: List[Question]) -> None:
    """Raises ValueError, naming both titles, when two questions' titles have the same anchor, or when the anchor
    GitHub gives a plain question shown as a heading, one of a question still open that differs from its title,
    equals another question's title anchor or another such plain question's anchor, since a link to either would then
    find the wrong question (decision record 0028; for two titles, 2.10's call 3, decision record 0036). Raises it too,
    naming both, when a title or such a plain question has the anchor of one of the page's own headings, its title
    and the headings of QUESTION_GROUPS, shown or not (the close-out's second review, decision record 0036)."""
    page_headings = {links.heading_anchor(heading): heading
                     for heading in [PAGE_TITLE] + [group for group, _ in QUESTION_GROUPS]}
    titles: Dict[str, List[str]] = {}
    for question in questions:
        anchor = links.heading_anchor(question.heading)
        if anchor in page_headings:
            raise ValueError('the title of "{}" has the anchor {}, which the open questions page\'s heading "{}" has '
                             'too'.format(question.heading, anchor, page_headings[anchor]))
        titles.setdefault(anchor, []).append(question.heading)
    for anchor, named in titles.items():
        if len(named) > 1:
            raise ValueError('the titles of "{}" and "{}" have the same anchor, {}'.format(named[0], named[1], anchor))
    plains: Dict[str, str] = {}
    for question in filter(still_open, questions):
        plain = question.fields.get(PLAIN_QUESTION_FIELD)
        if plain is None or plain == question.heading:
            continue
        anchor = links.heading_anchor(plain)
        if anchor in page_headings:
            raise ValueError('the plain question of "{}" has the anchor {}, which the open questions page\'s heading '
                             '"{}" has too'.format(question.heading, anchor, page_headings[anchor]))
        others = [title for title in titles.get(anchor, []) if title != question.heading]
        if others:
            raise ValueError('the plain question of "{}" has the anchor {}, which the title of "{}" has too'.format(
                question.heading, anchor, others[0]))
        if anchor in plains:
            raise ValueError('the plain questions of "{}" and "{}" have the same anchor, {}'.format(
                plains[anchor], question.heading, anchor))
        plains[anchor] = question.heading


def questions_page(questions: List[Question], rows: Dict[str, Row], pages: Dict[str, str]) -> str:
    """The open questions under the groups of QUESTION_GROUPS, in its order, each group in the file's order; a group
    with no question is left out. The opening paragraph says what the plain layer of decision record 0028 is when any
    question still open holds a plain question, what the labels of decision record 0023 mean when any question holds
    an understanding or a working answer, and names the answered group and the moved group when each is there.
    Raises ValueError when two titles' anchors or a plain question's anchor clash, as check_plain_anchors says."""
    check_plain_anchors(questions)
    opening = ("Each open question is a policy question only CMS, a state or a policy person can answer, and the rows "
               "it names wait on the answer. They are grouped by why they are open, with conflicts first, since each "
               "of those has two sources that say different things.")
    if any(PLAIN_QUESTION_FIELD in question.fields for question in filter(still_open, questions)):
        opening += " " + PLAIN_OPENING
    if any(question.understood or WORKING_ANSWER_FIELD in question.fields for question in questions):
        opening += " " + WORKING_ANSWER_OPENING
    if any(question_group(question) == ANSWERED_GROUP for question in questions):
        opening += " " + ANSWERED_OPENING
    if any(question_group(question) == MOVED_GROUP for question in questions):
        opening += " " + MOVED_OPENING
    lines = header(PAGE_TITLE) + [opening, ""]
    for group, sentence in QUESTION_GROUPS:
        in_group = [question for question in questions if question_group(question) == group]
        if in_group:
            lines += ["## " + group, "", sentence, ""]
            for question in in_group:
                if group == MOVED_GROUP:
                    lines += moved_section(question)
                elif group == ANSWERED_GROUP:
                    lines += answered_section(question, rows, pages)
                else:
                    lines += question_section(question, rows, pages)
    return "\n".join(lines)


def choice_line(row: str, choice: str, pages: Dict[str, str]) -> str:
    """A choice fact's line: both rows of the pair whose first row is `row`, each in words with a link to it, then
    the state's choice, in words, or the choice word, not published or not applicable. A choice outside those is
    shown as it is, and so is the choice of a fact on a row that begins no pair; the checker reports both."""
    pair = next((pair for pair in CHOICE_PAIRS if pair[0][0] == row), None)
    if pair is None:
        return "- Which of the two rows: " + choice
    both = ", or ".join("the state {}, {}".format(words, row_link(identifier, pages)) for identifier, words in pair)
    words = dict(pair).get(choice)
    taken = choice if words is None else "the state " + words
    return "- Which of the two rows: {}. The state's choice: {}.".format(both, taken)


def fact_section(state: dict, fact: dict, pages: Dict[str, str], manifest: dict) -> List[str]:
    row = str(fact.get("row", ""))
    lines = ["### " + row, "", "- The row: " + row_link(row, pages)]
    for label, key in (("Where it applies", "setting"), ("The value", "value"), ("Counts from", "counts_from"),
                       ("Status", "status")):
        if fact.get(key):
            lines.append("- {}: {}".format(label, fact[key]))
        if key == "value" and fact.get(CHOICE_KEY):
            lines.append(choice_line(row, str(fact[CHOICE_KEY]), pages))
    lines.append("- From: " + links.cite(str(fact.get("citation", "")), manifest))
    lines.append("- Checked: " + links.checked(str(fact.get("checked", ""))))
    name = "{}: {}".format(state.get("state", ""), row)
    lines += ["- Name to give in a comment: `" + name + "`", "- Comment: " + links.comment_links(name), ""]
    if fact.get("note"):
        # The note, folded after the fact's list; the blank line before <details> ends the list.
        lines += ["<details>", "<summary>Notes for checking</summary>", "", str(fact["note"]), "", "</details>", ""]
    return lines


def state_facts_page(states: List[dict], pages: Dict[str, str], manifest: dict) -> str:
    lines = header("State facts") + [
        "Each fact is a value one row depends on, as the federal default or one state sets it, with where it applies "
        "and where it comes from.", ""] + STATUS_DEFINITIONS
    for state in states:
        lines += ["## " + str(state.get("name", state.get("state", ""))), ""]
        for fact in state["facts"]:
            if isinstance(fact, dict):
                lines += fact_section(state, fact, pages, manifest)
    return "\n".join(lines)
