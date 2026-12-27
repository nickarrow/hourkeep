"""Every path, vocabulary and pattern the checker uses, as the Formats section of
docs/epics/0001-policy-corpus/design.md lists them. Paths are relative to the repository root.
"""

from __future__ import annotations

import re

EXTRACT = "docs/domain/community-engagement-extract.md"
OPEN_QUESTIONS = "docs/domain/open-questions.md"
MANIFEST = "docs/domain/sources/MANIFEST.json"
# The state files the corpus requires. Every other STATES_FOLDER/*.json git lists is a state file too, and is read.
STATE_FILES = ("docs/domain/states/federal.json", "docs/domain/states/co.json")
STATES_FOLDER = "docs/domain/states/"
SKILL = ".kiro/skills/medicaid-community-engagement/SKILL.md"  # the skill's main file; its topic files are below

# A row's fields: the required ones in the order they must come, then the optional ones, which come last.
REQUIRED_FIELDS = ("Rule", "Citation", "Source", "Tier", "State election", "Verified", "Error direction", "Recheck")
OPTIONAL_FIELDS = ("Corrected", "Note")

# The vocabularies of a row's fields, as the Formats section lists them.
TIERS = (
    "statute", "regulation", "preamble", "proposed regulation", "agency guidance",
    "state statute", "state regulation", "state plan", "state draft rule", "state agency page",
    "court", "party filing", "secondary",
)
ERROR_DIRECTIONS = ("dangerous", "burdensome", "neither")
RECHECK_TRIGGERS = (
    "final rule", "correction notice", "court ruling", "CMS guidance", "state plan amendment", "state rule",
    "federal minimum wage", "eCFR amendment", "statute amendment",
)

DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
STATE_ELECTION = re.compile(r"^yes; the state chooses (.+?); where it has not chosen, (.+)$")
# A Verified value: the date, then the method; `expert review` always names the person, the others may.
VERIFIED = re.compile(
    r"^(\d{4}-\d{2}-\d{2}), (?:(?:read in source|ledger [^\s,]+)(?:, by (\S.*))?|expert review, by (\S.*))$"
)
CORRECTED = re.compile(r"^(\d{4}-\d{2}-\d{2}): (.+?); (.+)$")
NOT_STORED = "not stored"
NOT_STORED_SOURCE = re.compile(r"^not stored, \S+$")

# A Source: a path, a colon, a line number counted from 1, a space, and quoted words with no double quote inside.
SOURCE = re.compile(r'^([^"\s][^"]*?):(\d+) "([^"]+)"$')
# An eCFR date a Citation names, the day the stored eCFR text was read (decision record 0036).
ECFR_DATE = re.compile(r"\beCFR (\d{4}-\d{2}-\d{2})\b")

# A citation's checks. The tiers whose citation must name a section by its number; a section number is digits, a
# period and digits, such as 435.558 or 8.057, or a number after the section sign, the word section, SSA or U.S.C.
# `section` and `sec.` count in any case. The word TBD or TODO, in any case, fails a citation of any tier.
SECTION_TIERS = ("statute", "regulation", "state statute", "state regulation")
SECTION_NUMBER = re.compile(r"\d+\.\d+|\u00a7+\s*\d|(?i:\bsection\s+\d|\bsec\.\s*\d)|\bSSA\s+\d|\bU\.S\.C\.\s*\d")
PLACEHOLDER = re.compile(r"\b(?:TBD|TODO)\b", re.IGNORECASE)
# A citation's parts are separated by exactly '; ', a semicolon then one space, so the review pages can split them.
# This matches a semicolon with any space before it, or one not followed by a single space and then a non-space.
CITATION_SEPARATOR = re.compile(r"\s;|;(?! \S)")

# A manifest entry's keys. Each is a string except the two lists. A derived entry adds DERIVED_KEYS, which no other
# entry holds; an entry for a path under ECFR_FOLDER adds ecfr_date, which eCFR text elsewhere may hold too; any entry
# may add note. An entry holds no other key.
ENTRY_KEYS = ("path", "sha256", "kind", "cited_url", "retrievals", "superseded")
OPTIONAL_ENTRY_KEYS = ("ecfr_date", "note")
LIST_KEYS = ("retrievals", "superseded")
RETRIEVAL_KEYS = ("served_url", "command", "retrieved")
SUPERSEDED_KEYS = ("by", "scope")
DERIVED_KEYS = ("derived_from", "derivation")
KINDS = ("verbatim", "derived")
ECFR_FOLDER = "docs/domain/sources/ecfr/"
SHA256 = re.compile(r"^[0-9a-f]{64}$")
NOT_RECORDED = "not recorded"
ADDRESS = re.compile(r"^https?://\S+$")
# A time of the corpus's own work: UTC in ISO 8601 with a Z, such as 2026-10-17T03:10:00Z.
UTC_TIME = re.compile(r"^(\d{4}-\d{2}-\d{2})T(\d{2}):(\d{2})(?::(\d{2})(?:\.\d+)?)?Z$")
# A PDF's text extraction is derived from a .pdf by this command, run from the repository root, which the script's
# SHA-256 and the macOS and Swift versions it ran on follow.
PDF_EXTRACTION_COMMAND = "swift scripts/extract-pdf-text.swift {pdf} > {txt}"
HEX_DIGEST = re.compile(r"\b[0-9a-f]{64}\b")
# A PDF under SOURCES_FOLDER has an entry for its extraction, the PDF's path with .txt in place of .pdf. The
# extraction's first line is PAGE_MARKER for page 1, and each later PAGE_MARKER line is one more than the last.
SOURCES_FOLDER = "docs/domain/sources/"
PAGE_MARKER = re.compile(rb"^\[\[page ([0-9]+)\]\]$")

# Every file git lists in DOMAIN, outside RESEARCH, must be a manifest path or match one of OWN_FILES, the corpus's
# own files. In these patterns `*` stands for any characters but a slash and `**/` for any run of folders.
DOMAIN = "docs/domain/"
RESEARCH = "docs/domain/research/"
OWN_FILES = (
    EXTRACT,
    OPEN_QUESTIONS,
    "docs/domain/states/*.json",
    MANIFEST,
    "docs/domain/supporting-regs/README.md",
    # The analysis files still in use, named under "Stored sources and the manifest".
    "docs/domain/cms-2454-ifc/rule-extract.md",
    "docs/domain/cms-2454-ifc/state-options.md",
    "docs/domain/hr1/HR1-Impact-Summary.md",
    "docs/domain/medicaid-work-requirements-cfa-service-blueprint.md",
    "docs/domain/snap-work-requirements-cfa-service-blueprint.md",
)
OWN_FILE = re.compile("^(?:{})$".format("|".join(
    re.escape(pattern).replace(r"\*\*/", "(?:[^/]*/)*").replace(r"\*", "[^/]*") for pattern in OWN_FILES)))

# A state file is {"state": ..., "name": ..., "facts": [...]}, its state the file's name without .json. Each fact has
# FACT_KEYS, and a note as well when its status is in NOTE_STATUSES; each of its sources has FACT_SOURCE_KEYS. A source
# whose tier is in WARNING_TIERS, dated before RULE_DATE or with its date not stated, warns that it may predate the
# rule, the interim final rule's June 3, 2026 printing; a warning does not fail.
STATE_KEYS = ("state", "name", "facts")
STATE_NAME = re.compile(r"^(?:federal|[a-z]{2})$")  # `federal` or a state's two-letter code in lowercase
FEDERAL_STATE, FEDERAL_NAME = "federal", "Federal default"  # the federal file's state and its name
STATE_SHAPE = '{"state": ..., "name": ..., "facts": [...]}'
FACT_KEYS = ("row", "setting", "value", "status", "citation", "sources", "checked")
FACT_SOURCE_KEYS = ("source", "url", "tier", "source_date")
STATUSES = ("known", "inferred", "not published")
NOTE_STATUSES = ("inferred", "not published")
NOT_PUBLISHED = "not published"
NOT_STATED = "not stated"
WARNING_TIERS = ("state agency page", "secondary")
RULE_DATE = "2026-06-03"

# The pairs of rows a state chooses between, as decision record 0006 names them, each pair's first row in the
# extract's order first, each row beside the words that say which of the two the state takes. A later topic that
# writes such a choice adds its pair; the checker fails, at CHOICE_PAIRS_FILE, a pair whose two rows are one, a row
# in two pairs, and a pair the extract holds only one row of or holds second row first, and, at the field in the
# extract, a pair's row whose State election is no (decision record 0036). A state's choice is one
# fact, on the pair's first row, and only that fact holds CHOICE_KEY, whose value is one of its pair's identifiers
# or one of CHOICE_WORDS. NOT_PUBLISHED_KEYS are the keys but status that may be `not published`; each so written,
# like a choice of `not applicable`, needs a note.
CHOICE_PAIRS_FILE = "scripts/corpus_check/constants.py"
CHOICE_PAIRS = (
    (("renewal-notice-with-renewal-form", "sends the notice with the renewal form"),
     ("renewal-notice-after-renewal-form-period", "sends the notice after the renewal form")),
    (("more-frequent-check-notice-after-data-check", "sends the notice straight after its data check"),
     ("more-frequent-check-notice-after-information-request", "asks for information before sending the notice")),
    (("reschedule-2027-renewals-to-six-months", "moves renewals already scheduled in 2027 earlier"),
     ("keep-scheduled-2027-renewals", "keeps renewals already scheduled in 2027 where they are")),
    (("enrollee-review-period-at-renewal-without-more-frequent-checks", "verifies compliance only at renewal"),
     ("enrollee-review-period-with-more-frequent-checks", "verifies compliance more often than at renewal")),
    (("prorated-income-is-the-monthly-income-for-seasonal-workers-where-elected",
      "uses a reasonably predictable changes methodology for seasonal workers"),
     ("seasonal-average-is-the-6-months-before-the-month-assessed",
      "uses no reasonably predictable changes methodology, and averages the 6 months before each month assessed")),
)
CHOICE_KEY = "choice"
NOT_APPLICABLE = "not applicable"
CHOICE_WORDS = (NOT_PUBLISHED, NOT_APPLICABLE)
NOT_PUBLISHED_KEYS = ("value", CHOICE_KEY, "counts_from")

# The skill: its main file, SKILL, and a topic file for each topic, REFERENCES/<name>.md, each linked from
# TOPICS_HEADING in SKILL by a list item that starts with TOPIC_LINK. Every list item in a topic file is a rule item,
# sits under a ## heading, and ends with `[identifier] citation`, unless it restates a working answer and opens with
# WORKING_ANSWER_ITEM (decision record 0023); a number is a run of digits with any comma or
# decimal point inside; anywhere in the skill, a bracketed word shaped like an identifier and not followed by `(` must
# name a row. The skill's watch list is a file of its own, WATCH_LIST, which WATCH_LIST_HEADING in SKILL links by
# WATCH_LIST_LINK (decision record 0021).
SKILL_FOLDER = ".kiro/skills/medicaid-community-engagement/"
REFERENCES = SKILL_FOLDER + "references/"
WATCH_LIST = SKILL_FOLDER + "watch-list.md"
SKILL_MAX_LINES = 500  # for the main file, the Agent Skills specification's figure
TOPIC_MAX_LINES = 800  # for each topic file, decision record 0016
SKILL_DESCRIPTION_MAX = 1024  # characters, the limit the Agent Skills specification sets
TOPICS_HEADING = "## Topics"
WATCH_LIST_HEADING = "## Watch list"
SKILL_HEADINGS = (TOPICS_HEADING, "## Precedence", WATCH_LIST_HEADING)  # each exactly once, written exactly so
# A Markdown link to WATCH_LIST, relative to SKILL_FOLDER, written exactly so: link text in brackets, no image.
WATCH_LIST_LINK = re.compile(r"(?<!!)\[[^\]\n]+\]\(watch-list\.md\)")
TOPIC_LINK = re.compile(r"^\[[^\]]+\]\((references/[^)\s]*)\)")  # its target relative to SKILL_FOLDER
TOPIC_NAME = re.compile(r"^references/[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
TOPIC_TITLE = re.compile(r"^# \S")
FRONTMATTER_KEY = re.compile(r"^([A-Za-z_-]+):(.*)$")
LIST_ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
SKILL_ITEM_END = re.compile(r"^(.*)\[([a-z][a-z0-9]*(?:-[a-z0-9]+)*)\] (\S.*)$")
BRACKETED = re.compile(r"\[([a-z0-9]+(?:-[a-z0-9]+)*)\](?!\()")
NUMBER = re.compile(r"\d+(?:[.,]\d+)*")
# A number in parentheses straight after a letter, a digit or a closing parenthesis, as in (c)(4) or 1902(e)(14), is
# part of a citation and is no number for that check, in the Rule or in the skill item. One after a space, as in
# "sixty (60)", still counts.
CITATION_PARAGRAPH = re.compile(r"(?<=[A-Za-z0-9)])\(\d+\)")
# A fenced code block opens with three or more backticks or tildes, indented at most three spaces, and closes with a
# line of the same character, at least as many, and nothing else. A line inside one is neither a heading nor a rule
# item.
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")

# An open question's fields: PLAIN_FIELDS first, as decision record 0028 sets out, then the required ones in the
# order they must come, Source repeating, then an optional Note last. PLAIN_FIELDS stand straight after the heading
# and before Why it is open, in their order, each once: a Plain question and a Summary, and a Plain working answer
# where and only where the question holds a Working answer. They restate the title and the other fields in plainer
# words and rank below them and below every row, so nothing rests on them; each is held to the PLAIN_ limits below.
# Why it is open starts with one or more of OPEN_REASONS, separated by semicolons, before its first full stop.
# A question whose part moved to the state facts holds MOVED_FIELD alone, in MOVED's form, and none of the others.
# A question a stored source answers, as decision record 0022 sets out, holds ANSWERED_FIELDS in their order,
# Answered and Note once at most, Rows exactly once and Source at least once, and none of the others; Rows is its
# field alone, and is `none` or ROWS_LIST, row identifiers separated by ROWS_SEPARATOR, a comma, "and" or a semicolon,
# alone or with "and" after it (decision record 0036, which takes 2.9's calls 1 and 5).
# A question in the open form may hold, after its last Source and before its Note, WORKING_ANSWER_FIELDS in their
# order, as decision record 0023 sets out: one or more Understood lines, in UNDERSTOOD's form, then a Working answer,
# in WORKING_ANSWER's form, with an Error direction of ERROR_DIRECTIONS and a Next step after it, each once. An
# Understood value holds none of QUOTATION_MARKS, the straight and curly double quotes; an apostrophe is allowed.
MOVED_FIELD = "Moved"
ANSWERED_FIELD = "Answered"
ROWS_FIELD = "Rows"
UNDERSTOOD_FIELD = "Understood"
WORKING_ANSWER_FIELD = "Working answer"
NEXT_STEP_FIELD = "Next step"
PLAIN_QUESTION_FIELD = "Plain question"
SUMMARY_FIELD = "Summary"
PLAIN_WORKING_ANSWER_FIELD = "Plain working answer"
QUESTION_FIELDS = (PLAIN_QUESTION_FIELD, SUMMARY_FIELD, PLAIN_WORKING_ANSWER_FIELD, "Why it is open", "Who can answer",
                   "Raised", "Source", UNDERSTOOD_FIELD, WORKING_ANSWER_FIELD, "Error direction", NEXT_STEP_FIELD,
                   "Note", MOVED_FIELD, ANSWERED_FIELD, ROWS_FIELD)
PLAIN_FIELDS = QUESTION_FIELDS[:3]
QUESTION_REQUIRED_FIELDS = QUESTION_FIELDS[3:7]
WORKING_ANSWER_FIELDS = QUESTION_FIELDS[7:11]
OPEN_FORM_FIELDS = QUESTION_FIELDS[:12]
# Whether a question in the open form must hold PLAIN_FIELDS; True, as decision record 0028 sets out. A test may set it
# False to check a question holding none.
PLAIN_FIELDS_REQUIRED = True
# The limits on PLAIN_FIELDS (decision record 0028), each measured by scripts/corpus_check/reading_level.py: a plain
# question of one sentence and at most PLAIN_QUESTION_MAX_WORDS words; a summary of SUMMARY_SENTENCES and a plain
# working answer of PLAIN_WORKING_ANSWER_SENTENCES sentences, at least and at most, none longer than
# PLAIN_SENTENCE_MAX_WORDS words; each at most PLAIN_GRADE_CEILING by the Flesch-Kincaid grade; none sharing a run of
# PLAIN_RUN_WORDS words with a field it must not draw on. A run a plain question or a summary shares with an
# Understood line does not count where it also stands in the question's own title, or in one of its fields but
# WORKING_ANSWER_FIELDS, which decision record 0023 added, and PLAIN_FIELDS, since the words then come from the
# record; a plain working answer has no such exception. A plain working answer ends with
# PLAIN_WORKING_ANSWER_LABEL, word for word, and holds none of PLAIN_BARRED_WORDS. A plain question and a summary hold
# no PLAIN_CALL_WORDS: understood, heard, or call or calls after a, the, its, their or on, so called passes.
PLAIN_QUESTION_MAX_WORDS = 24
SUMMARY_SENTENCES = (2, 5)
PLAIN_WORKING_ANSWER_SENTENCES = (2, 3)
PLAIN_SENTENCE_MAX_WORDS = 22
PLAIN_GRADE_CEILING = 12.0
PLAIN_RUN_WORDS = 6
PLAIN_WORKING_ANSWER_LABEL = ("This answer is HourKeep's own, not published by CMS, and gives way when CMS or another "
                              "source publishes an answer.")
PLAIN_BARRED_WORDS = re.compile(r"\b(?:call|calls|understood|heard)\b", re.IGNORECASE)
PLAIN_CALL_WORDS = re.compile(r"\b(?:understood|heard)\b|\b(?:a|the|its|their|on)\s+calls?\b", re.IGNORECASE)
# What a plain field may not hold. A plain question holds no SECTION_SIGN, PLAIN_CITATION or LETTER_NUMBER, a letter
# number being SMD, SHO, CIB or CMCS and a number, "#" allowed between. No plain field holds a path, a token holding
# "/" that ends in a file extension or starts with one of PLAIN_PATH_PREFIXES, once any line number after it is taken
# off; a LINE_NUMBER, a colon and digits with no digit before the colon, or "line" or "lines" and a number; or a word
# of IDENTIFIER_SHAPED that names a row. A number in one is compared, as a whole string of digits by NUMBER, commas
# dropped and CITATION_PARAGRAPH taken out, with the title's and the other fields', each Source's path and line number
# and every PLAIN_NOT_NUMBERS match, a line number or a YYYY-MM-DD date, left out of the fields, and in a summary or a
# plain working answer with the Rules of the rows its Raised names too; a section number, one of those numbers with a
# full stop inside, and a letter number there must be in the other fields, the letter numbers read with nothing left
# out. PLAIN_DASHES go in none.
SECTION_SIGN = "\u00a7"
PLAIN_CITATION = re.compile(r"\bCFR\b|\bU\.S\.C\.|\bFederal Register\b|\b\d+\s+FR\s+\d+")
LETTER_NUMBER = re.compile(r"\b(SMD|SHO|CIB|CMCS)\s*#?\s*(\d+(?:-\d+)*)")
PLAIN_PATH_PREFIXES = ("docs/", "scripts/", "tests/", ".kiro/", ".agents/", ".github/")
FILE_EXTENSION = re.compile(r"\.[A-Za-z][A-Za-z0-9]*$")
PATH_LINE_SUFFIX = re.compile(r":\d+$")  # a line number after a path, taken off before its extension is looked for
# The characters taken off both ends of a word before runs of PLAIN_RUN_WORDS words are compared, in lowercase, once
# CURLY_APOSTROPHES has made each curly apostrophe straight.
WORD_EDGE = re.compile(r"^[^A-Za-z0-9]+|[^A-Za-z0-9]+$")
CURLY_APOSTROPHES = str.maketrans({"\u2018": "'", "\u2019": "'"})
LINE_NUMBER = re.compile(r"(?<!\d):\d+|\blines?\s+\d+", re.IGNORECASE)
PLAIN_NOT_NUMBERS = re.compile(r"\d{4}-\d{2}-\d{2}|(?<!\d):\d+")
PLAIN_DASHES = (("\u2014", "an em dash"), ("\u2013", "an en dash"))
# The fields the owner accepted over PLAIN_GRADE_CEILING, each (its question's title, its field, the date he accepted
# it, YYYY-MM-DD), which warn rather than fail (decision record 0028). In any corpus, an entry naming a field not one
# of PLAIN_FIELDS or a date that is no day that exists fails. An entry naming an open question the checked corpus
# holds fails unless that field is over PLAIN_GRADE_CEILING; one naming no open question it holds is passed over,
# since it changes no field's result, and a field over the ceiling that no entry covers still fails. Each failure is
# reported at PLAIN_FIELDS_OVER_GRADE_FILE on the file as a whole.
PLAIN_FIELDS_OVER_GRADE: tuple = (
    ("Do the relationships a state adds to the caretaker relative definition count for a family caregiver who lives "
     "apart?", "Plain question", "2026-12-17"),
    ("What do the words of the household rules in 42 CFR 435.603(f) that the section does not define mean: living "
     "with, living together, married, spouse, non-custodial parent, most nights and full-time student?",
     "Plain question", "2026-12-17"),
    ("At application and renewal, do the 30 days of 42 CFR 435.558 give the reasonable period of 42 CFR "
     "435.952(c)(2)(iii)?", "Plain question", "2026-12-17"),
)
PLAIN_FIELDS_OVER_GRADE_FILE = "scripts/corpus_check/constants.py"
# read_questions in scripts/review_pages/corpus.py keeps each of REPEATING_QUESTION_FIELDS in a list of its own, so a
# field added here needs a list there.
REPEATING_QUESTION_FIELDS = ("Source", UNDERSTOOD_FIELD)  # each may repeat, in a run
ANSWERED_FIELDS = (ANSWERED_FIELD, ROWS_FIELD, "Source", "Note")
ROWS_NONE = "none"
ROWS_LIST = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)*"
                       r"(?:(?:, and |, |; and |; | and )[a-z][a-z0-9]*(?:-[a-z0-9]+)*)*$")
ROWS_SEPARATOR = re.compile(r", and |, |; and |; | and ")
ROWS_FORM = "'none' or row identifiers separated by commas, 'and' or semicolons"
ANSWERED_FORM = "YYYY-MM-DD"
# The event ends with its month, spelled out, and its year, such as ", November 2026".
UNDERSTOOD = re.compile(r"^(\d{4}-\d{2}-\d{2}), from ([^:]+?, (?:January|February|March|April|May|June|July|August"
                        r"|September|October|November|December) \d{4}): (\S.*)$")
UNDERSTOOD_FORM = "YYYY-MM-DD, from <event>, <Month> <YYYY>: <what the owner understood CMS to say>"
QUOTATION_MARKS = ('"', "\u201c", "\u201d")
WORKING_ANSWER = re.compile(r"^(\d{4}-\d{2}-\d{2}): (\S.*)$")
WORKING_ANSWER_FORM = "YYYY-MM-DD: <what HourKeep does, and what that rests on>"
# A rule item in a topic file that restates a working answer opens with WORKING_ANSWER_ITEM and ends with
# WORKING_ANSWER_TITLE and its open question's title, the title being everything after the item's last
# WORKING_ANSWER_TITLE, read with the item's lines joined by single spaces.
WORKING_ANSWER_ITEM = "Working answer, not published:"
WORKING_ANSWER_TITLE = "Open question: "
# The sentence that ends Why it is open where a stored source answers part of a question (decision record 0022): its
# date and its stored source's path, which must be a day that exists and a path in the manifest. "Narrowed on" starts
# each, and one not in NARROWED's form is told so.
NARROWED_START = re.compile(r"\bNarrowed on\b")
NARROWED = re.compile(r"Narrowed on (\S+) by ([^\s:]+):(\d+): \S")
NARROWED_FORM = "Narrowed on YYYY-MM-DD by <stored source path>:<line>: <what it settles>."
# The narrowed sentences end Why it is open: the text from the last NARROWED_START on is one sentence, cut where a
# token ends in a full stop, question mark or exclamation mark, with any closing quotation marks or brackets after
# it, as reading_level.split_sentences cuts them, except that no token in reading_level.ABBREV or in
# NARROWED_ABBREVIATIONS ends one, so a settled clause may cite (decision record 0036, which takes 2.9's call 4, and
# the close-out's third review, A-2). May, June and July are written whole, so "May." ends a sentence.
NARROWED_ABBREVIATIONS = frozenset((
    "Jan.", "Feb.", "Mar.", "Apr.", "Jun.", "Jul.", "Aug.", "Sep.", "Sept.", "Oct.", "Nov.", "Dec.",
    "Sec.", "Secs.", "Stat.", "No.", "Nos.", "al.", "Cir.", "Ch.", "pt.", "subch.", "pp.",
))
MOVED = re.compile(r"^(\d{4}-\d{2}-\d{2}), to the state fact ((?:federal|[a-z]{2}): [a-z0-9]+(?:-[a-z0-9]+)*)\.$")
MOVED_FORM = "YYYY-MM-DD, to the state fact <state>: <row>."
# A state fact named in a Moved line or in Why it is open, by its name `<state>: <row>`, which must exist. "The" may
# open a sentence, and the name may stand in backticks, as the review page prints a moved question's fact.
STATE_FACT_NAME = re.compile(r"\b[Tt]he state fact `?((?:federal|[a-z]{2}): [a-z0-9]+(?:-[a-z0-9]+)*)")
OPEN_REASONS = (
    "the sources conflict", "the sources are silent", "it turns on a choice the state has not published",
    "the answer may be in a provision the corpus has not stored",
)
# A word in prose shaped like a row's identifier, which must name one: a lowercase letter, then lowercase letters and
# digits joined by hyphens, with at least one hyphen, and no letter, digit or hyphen touching it. Every row's
# identifier starts with a letter and has a hyphen, so a plain word such as "rows" is not taken for one, nor a date
# such as 2026-10-29, a number such as 12-month, a docket number such as 1:26-cv-12962 or a finding such as L1-4. A
# hyphenated word such as self-attestation is, and fails. An open question's Raised and a review page's orientation
# are read for these.
IDENTIFIER_SHAPED = re.compile(r"(?<![A-Za-z0-9-])[a-z][a-z0-9]*(?:-[a-z0-9]+)+(?![A-Za-z0-9-])")
# A row whose Rule or Note says this waits on an open question, which some question's Raised must name.
OPEN_QUESTION_WORDS = re.compile(r"\bopen question", re.IGNORECASE)

HEADING = re.compile(r"^(#+) (.*)$")
IDENTIFIER = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$")
FIELD = re.compile(r"^- ([A-Za-z][A-Za-z ]*):(?: (.*))?$")
# Words quoted outside a Source (decision record 0036, which takes 2.3a's and 2.4's offers, 2.5a's call 3, 2.5b's
# call 2, 2.7b-1's call 5, 2.7b-2's call 2 and 2.9's call 6). QUOTED_LINE is a `path:line "words"` in a row's Note or
# in an open question's field other than Source, its path in docs/domain/ and touching no letter, digit, full stop,
# slash or hyphen before it; one whose path has a manifest entry has its words on that line. QUOTED_TITLE is a title
# in straight or curly double quotes after "open question" or "open questions", in any case, a comma and "titled" or
# "named" allowed between; it is the ### heading of a question in OPEN_QUESTIONS, a comma or a full stop at its end
# inside the quotes allowed. A DATED_MARK opens a mark, `(Corrected YYYY-MM-DD:`, `(Added YYYY-MM-DD;`,
# `(Added YYYY-MM-DD,` and the like, a colon, semicolon or comma after the date (the comma by the close-out's third
# review, A-5); the mark runs to the parenthesis that closes it, or to the text's end. Text inside one is history, as
# the Formats say under "Pointers and dated corrections", and is not read for either.
QUOTED_LINE = re.compile(r'(?<![A-Za-z0-9./-])(docs/domain/[^\s"]+?):(\d+) "([^"]+)"')
QUOTED_TITLE = re.compile(r'\bopen questions?,? (?:titled |named )?["\u201c]([^"\u201d]+)["\u201d]', re.IGNORECASE)
DATED_MARK = re.compile(r"\((?:Corrected|Added|Unverified|Withdrawn) \d{4}-\d{2}-\d{2}[:;,]")
