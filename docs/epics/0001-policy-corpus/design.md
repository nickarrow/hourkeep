# Epic 0001: a policy corpus HourKeep can rely on

Status: In progress, since 2026-10-17

`docs/design.md` says HourKeep tells nobody anything until its policy corpus is right. This epic makes it right and
keeps it checkable. It changes `docs/domain/`, adds one skill and three scripts, and writes no app code. The scripts
are the checker, `scripts/check-corpus.py`; `scripts/extract-pdf-text.swift`, which makes each PDF's text extraction;
and `scripts/build-review-pages.py`, which generates the review pages in `docs/review/`.

## Why

Research on 2026-10-16 reported 39 findings of wrong or out-of-date passages in `docs/domain/`. An AI agent then
rechecked each one against its sources and confirmed 36, confirmed 2 in part and partly rejected 1 (research ledger,
Ledger A). Some of the errors would lead a person to do less than the rule requires: the six-month renewal exception
read as covering "most" section 1115 enrollees when CMS's test is narrower (research L2-3), a hardship dependent read as
a minor child only (L8-3), and "most people will not be asked for anything" against CMS's estimate that 8.8 million
will (L8-9). The corpus also never cited CMS's six-month renewal letter, SMD 26-001 (L2-2), or the bar on marketplace
tax credits (L1-9).

Most of the drift has one cause. Three files, `rule-extract.md`, `what-matters-most.md` and `state-options.md`, restate
the same provisions, and nine of the sixteen contradictions the corpus audit found sat in those three (research L8,
sections B and E). A correction reached one copy and not the others.

Nothing in `docs/domain/` says whether, how or when a rule was checked. `AGENTS.md` and the `hhs-benefits` skill ask
for a citation on every rule and a label on every guess, and stop there. The bootstrap goes further in its
`CONTRIBUTING.md`, which was not copied here: a domain layer marks every item as verified, with the method and the
date, or as unverified, so that an agent can tell a checked rule from a guess without leaving the file
(github.com/nickarrow/agentic-engineering-bootstrap, release 2026.10.17). It asks that of fields where the risk is a
wrong answer. Where a person can lose coverage, HourKeep needs it more.

## What it changes

Sources are stored verbatim, each listed in a manifest with its URL, retrieval date and hash. The June 29, 2026
correction to the rule, which the corpus cites and does not store, is added, along with current eCFR text and CMS's
guidance documents. The stored June 3 printing stays as it is, and the manifest records that the correction supersedes
it for §§ 435.557 and 435.558.

One extract, a new file, becomes the authority for Medicaid community engagement. Each rule in it is a row with an
identifier, a plain paraphrase, the citation down to the paragraph and the Federal Register page, the stored source and
line it rests on, a source tier, whether it is a state election, the date it was verified and how, the direction an
error would cost a person, and what should trigger a recheck. Rows arrive a topic at a time. When a topic lands, the
passage on it in each older analysis file is replaced by a pointer to the new rows, and the corrections the research
found in that passage are applied there and then, so no stale copy outlives its topic. A passage becomes a pointer only
once every claim in it has a row. A claim no row covers yet, or a passage that also covers topics still to come, is
corrected in place and waits for its own topic. (Added 2026-10-23: a passage whose remaining claims no row covers yet is
pointed, with those claims kept after the pointer, as the Formats say under "Pointers and dated corrections"; full
review 2026-10-23, corpus against source 11.) Two kinds of correction come sooner, in a fix before increment 2.1: one
the research ledger rates dangerous, and one about an event or a publication that no topic covers. One about a state
other than Colorado that is not dangerous is not applied, and goes when its file is retired (decision record 0006).

The § 435.603 household income extract in `supporting-regs/README.md` stays, without its v1 notes, and keeps
precedence on income.

State facts move into structured data files, one per state plus one for the federal default, each fact with a value, a
citation, its sources, the date it was checked, and the date of each source, so a fact taken from something older than
the rule shows it. The federal default profile in `state-options.md` and the Colorado values in its tracker become
these files, and the values the research checked for other states stay in the dated research records (decision record
0006). They start with the federal default and Colorado.

A HourKeep domain skill, `.kiro/skills/medicaid-community-engagement/`, carries the operative rules in short form with
pointers into the extract. It is a main file, `SKILL.md`, plus one file per topic (decision record 0004) and a watch
list file, `watch-list.md` (Corrected 2026-12-09: said "plus one file per topic (decision record 0004), and holds";
decision record 0021.), and holds a rule item for each row. It also carries the Computed, Conditional and Deferred
labels applied to HourKeep's numbers, CMS's vocabulary, a checklist of errors this corpus has already made, and a dated
watch list. The generic `hhs-benefits` skill stays.

Four analysis files are retired and two move. `rule-extract.md` goes once every section in it is a pointer.
`what-matters-most.md` goes once its priorities are in the topics' start-here rows and the order of the skill's
groups, and each entry of its error checklist is in a row of the extract, from which increment 5 assembles the skill's
checklist. (Added 2026-12-22: `what-matters-most.md` went in increment 2.8c, under decision record 0026, once the last
rows its passages waited on had landed; the claims no row carries were dropped under the orchestrator's rulings D12 and
W1 of 2026-12-22, and git history keeps the file at a83dfce.) `state-options.md` goes once its federal default profile
and its tracker's Colorado values are in the state facts files; its v1 schema stays in history on `experiment-1`.
`hr1/HR1-Impact-Summary.md` goes once its claims are checked against the rows, and those no row covers go with it.
(Corrected 2026-12-29: said "gives way to a short extract of the statute sections HourKeep relies on"; decision record
0037.) The two Code for America blueprint summaries move to `docs/domain/prior-art/` with a note that they predate the
rule, and each error already found in them gets a dated correction. Decision record 0006 sets out the whole restructure
and where each file goes, and the delivery plan lists the passages each increment moves.

Three groups of stored copies go too, each replaced by something verbatim. The copies of Public Law 119-21 in `hr1/`,
which a formatter rewrote in November 2025, give way to GovInfo's text of the law, stored as served, along with the list
of its HHS sections kept beside them. The two eCFR text
files in `supporting-regs/` give way to eCFR's XML. The two Code for America blueprint PDFs, which state no license,
give way to links in the prior-art note, unless Code for America's terms allow keeping copies.

The research this epic works from is kept as dated records in `docs/domain/research/`: the 2026-10-16 verification
ledger with its eight lane reports, and the 2026-10-15 SNAP report. Rows and documents cite them by finding ID. They are
evidence for what the corpus says, never authority in place of the sources they cite.

When the epic is done, `docs/domain/` holds only these: stored sources, each listed in the manifest as verbatim or
derived; the extract; the state facts; the open questions; the § 435.603 extract; the research records; and the prior
art, marked as predating the rule. Nothing that is wrong or out of date survives outside a stored source or a dated
record. The checker enforces it, because its list of the corpus's own files ends up naming nothing else, so any file
left over fails.

## Formats

Increment 1 builds these, and every later increment fills them, changing them only where decision record 0006 says.
Where this section leaves a detail open, increment 1 settles it and writes it here.

### Where things live

| Path | What it holds |
|---|---|
| `docs/domain/sources/` | Sources stored from now on, in one folder per publisher: `federal-register/`, `ecfr/`, `govinfo/`, `cms/`, `colorado/`, `courts/` for court orders and the memorandums that explain them, and so on |
| `docs/domain/sources/MANIFEST.json` | One entry for every stored source in `docs/domain/`, those stored before this epic included, at the paths they already have |
| `docs/domain/community-engagement-extract.md` | The rows, grouped by topic under `##` headings |
| `docs/domain/states/federal.json`, `docs/domain/states/co.json` | State facts for the federal default and for Colorado |
| `docs/domain/open-questions.md` | Policy questions only CMS, a state or a policy person can answer, each with who can answer it |
| `docs/domain/research/` | The research records |
| `docs/domain/prior-art/` | The Code for America summaries, from increment 3 |
| `docs/review/` | The review pages, generated from the rows, the skill, the state facts and the open questions |
| `.kiro/skills/medicaid-community-engagement/SKILL.md` | The domain skill's main file: how to use it, its topic files, precedence and a link to the watch list (Corrected 2026-12-09: said "precedence and the watch list"; decision record 0021.) |
| `.kiro/skills/medicaid-community-engagement/watch-list.md` | The domain skill's watch list: each date or event that could change a row or a state fact, with the rows it could change (Added 2026-12-09; decision record 0021.) |
| `.kiro/skills/medicaid-community-engagement/references/` | One file of rule items for each topic of the corpus |
| `scripts/check-corpus.py` | The checker's entry point: its command line, output and exit codes |
| `scripts/corpus_check/` | The checker, one module for each part of the corpus it reads, with the constants, file listing and report they share (Added 2026-12-16: `reading_level.py` holds the measure of the open questions' plain fields, and `plain_fields.py` the checks of them; decision record 0028.) (Added 2026-12-18: `reading_level.py` measures the review pages' orientations too, each whole and each of its paragraphs, each row identifier counted as one word of one syllable; decision record 0028.) |
| `scripts/build-review-pages.py` | The generator that makes the review pages in `docs/review/` |
| `tests/test_*.py` | The tests, using Python's built-in `unittest`: the checker's, written before the checker, one file for each part of the corpus, and the generator's and the issue form's |
| `tests/corpus_fixture.py` | The small valid corpus the tests build in a temporary git repository, and the helpers they share |
| `scripts/extract-pdf-text.swift` | The script that makes each PDF's text extraction, using macOS's PDFKit |
| `.github/ISSUE_TEMPLATE/row-review.yml` | The GitHub issue form for commenting on a row, a state fact or an open question |

Sources stored before this epic stay where they are, because the corpus cites them by file and line. Paths in the
manifest, the rows and the state facts are relative to the repository root.

Dates of this corpus's own work, such as when a source was fetched, a row verified or a fact checked, are UTC dates
written YYYY-MM-DD, and times are UTC in ISO 8601 with a `Z`, such as `2026-10-17T03:10:00Z`, because the research
records give UTC times. A date a document gives itself, such as its publication, effective or meeting date, is the
calendar date it states, written YYYY-MM-DD and never moved between time zones. A file stored under
`docs/domain/sources/` gets a lowercase name joined by hyphens that says what it is. It keeps the publisher's document
number as the publisher writes it, and carries the version or date where the publisher serves more than one:
`federal-register/C1-2026-11094.xml`, `ecfr/2026-10-15/42-cfr-435.558.xml` for one section on one eCFR date,
`cms/smd-26-001.pdf`. A web page's name ends with the date it was fetched. A PDF's text extraction sits beside the PDF
under the same name, with `.txt` in place of `.pdf`.

In `open-questions.md` each question is a `###` heading, its record title, followed by a list. (Corrected 2026-12-16:
said "a `###` heading in plain words"; full review 2026-12-16, corpus R3-19.) In a question in the open
form it starts with `- Plain question:` and `- Summary:`, and `- Plain working answer:` where the question holds a
working answer, as set out below, and then comes `- Why it is open:` (Corrected 2026-12-16: said "It starts with
`- Why it is open:`"; decision record 0028.) and one or more of `the sources conflict`, `the sources are silent`, `it
turns on a choice the state has not published` and `the answer may be in a provision the corpus has not stored`,
separated by semicolons, then one or two plain sentences saying which sources and how.
Then come `- Who can answer:` CMS, Colorado's HCPF or another
Colorado office, or a policy person; `- Raised:` the date and the rows that depend on the answer; and `- Source:` once
for each source the question rests on, one for each side where two conflict, in the form of a row's Source. A
`- Note:` may come last, for context that is neither a source nor who can answer.

A question whose part moved to the state facts, as decision record 0006 sets out, keeps its `###` heading and, in
place of its fields, holds one: `- Moved: YYYY-MM-DD, to the state fact <state>: <row>.`, the date it moved and the
fact's name, `<state>` being the state file's `state` and `<row>` the fact's row. A question that stays after its
state's part moved ends Why it is open with a sentence naming the fact, in the form
`Colorado's part moved on YYYY-MM-DD to the state fact co: <row>.`, so the review page, which shows Why it is open and
not the Note, says where the part went.

A question a stored source answers, as decision record 0022 sets out, keeps its `###` heading and, in place of its
fields, holds these, in this order: `- Answered: YYYY-MM-DD`, the date it was marked; `- Rows:` each row the answer
changed or added, or `none`; `- Source:` once for each stored source the answer rests on, and at least once, in the form
of a row's Source; and an optional `- Note:`, which says in one or two sentences what the answer is and what it leaves
open. A source answers a question only where it answers the whole question and governs on it under the skill's
Precedence. For a question open because the sources conflict, that is only a source that governs over both sides, such
as a correction notice, a final rule, or a court order within its reach, and guidance that takes one side narrows the
question. A question about a state's own choice is not marked answered, and an answer that is not published does not
count. A question a source answers in part stays in the open form, and its Why it is open ends, after its one or two
sentences, with a sentence in the form `Narrowed on YYYY-MM-DD by <stored source path>:<line>: <what it settles>.`, as a
question whose state's part moved ends with its sentence, so the review page says what was settled and where. (Added
2026-12-09; decision record 0022.) An answered question holds `Rows` exactly once, and its value is `none` or row
identifiers separated by commas, `and` or semicolons, which the checker enforces. Where Why it is open holds more than
one narrowed sentence, the last of them is its last sentence; the checker fails a sentence after it. It counts a
sentence as ending at a word that ends in a full stop, question mark or exclamation mark, with any closing quotation
marks or brackets after it, unless the word is an abbreviation it lists, the measure's and those a citation uses,
such as `Nov.`, `Sept.`, `Sec.`, `Stat.`, `No.`, `et al.`, `Cir.`, `Ch.`, `pt.`, `subch.` and `pp.`. (Added
2026-12-27; decision record 0036, which takes 2.9's calls 1, 4 and 5, and the close-out's third review, A-2.)

An open question may also hold two kinds of line, as decision record 0023 sets out, after its last `Source` and before
its `Note`. Both are the owner's, in words he approves. Neither answers or narrows the question, which keeps the open
form with its reasons, and decision record 0022's rule that an answer that is not published does not count stands.
The first records what CMS said where it did not publish:
`- Understood: YYYY-MM-DD, from <event>: <what the owner understood CMS to say>`, the date the owner approved the line,
the setting by its kind and month, ending with its month and year, such as `November 2026`, naming no person, and his
paraphrase of CMS's answer in one or two plain sentences. It holds no double quotation mark, straight or curly, because
it is his understanding and not CMS's words, and an apostrophe, straight or curly, is allowed. The second says what
HourKeep does until a published source settles the question: `- Working answer: YYYY-MM-DD: <what HourKeep does, and
what that rests on>`, then `- Error direction:` one of a row's three words, by a row's definitions, for what follows if
the working answer is wrong, and `- Next step:` what HourKeep tells a person to do. One or more `Understood` lines come
first, each its own field, then `Working answer`, `Error direction` and `Next step`, once each and in that order. An
understanding may stand with no working answer. A working answer needs both of its fields, and neither field stands
without it. A working answer's words carry its scope where it covers part of the question, the sources it rests on,
which review checks against the question's Sources, and any choice of the state it turns on; no field holds any of them.
A working answer that is withdrawn, by the owner or because a published source narrows its question or contradicts it,
as decision record 0023 sets out, is taken out with its `Error direction`, its `Next step` and its rule item, and the
question's Note gains `(Withdrawn YYYY-MM-DD: the working answer said "<its words>"; <why>.)`. One that is corrected
changes in place, its date becoming the day the owner approved the new words, and where the main branch held the old
words, the question's Note gains `(Corrected YYYY-MM-DD: the working answer said "<its old words>"; <why>.)`. The
checker checks neither. (Added 2026-12-10; decision record 0023.)

A question in the open form, a narrowed one included, also holds three fields, as decision record 0028 sets out,
straight after its `###` heading and before `Why it is open`, in this order, each one item of its list:
`- Plain question:` the question in plain words, one sentence ending in a question mark; `- Summary:` what is unclear,
what it changes for a person, and who could settle it; and, where and only where the question holds a `Working
answer`, `- Plain working answer:` that field in plain words, then the label sentence. A question holding `Moved` or
`Answered` holds none of the three and keeps its old title as its heading. The three restate the title and the fields
and are not the record. The title and the fields stay the authority, and the three rank below them and below every
row, as a working answer ranks below every published source. Where they differ, the fields win and the plain field is
corrected. No row, rule item, state fact or working answer rests on a plain field, and a session answering a person
names an open question by its title and relies on its fields. A change to a question's title or fields revises its
plain fields in the same change, or says why they still hold. (Added 2026-12-16; decision record 0028.)

The plain question is one sentence, ending in a question mark and holding no other, of about 22 words and at most 24. It
holds no section sign, no CFR, U.S.C. or Federal Register citation, no letter number such as SMD 26-006, and no line
number, path or row identifier. Every number in it is in the title or the fields, and a date, a count of days or a
deadline is in digits. It asks what the title asks. It keeps every limit the title carries, such as a state using the
hold harmless period, applications and renewals, or both kinds of notice, and where the title asks two things it asks
both. It leans toward no answer, in its choice of words too: the pilot left out "still send" because it leaned. It names
no source as settling the question. A term of the rule may stand alone where the summary explains it; otherwise the
plain words come first. It may be the title word for word where the title already meets every one of these limits.
(Added 2026-12-16; decision record 0028.)

The summary has 2 to 5 sentences, none of more than 22 words. It says, in this order, what is unclear; what it changes
for a person, such as when their 30 days start or whether they keep coverage; and who could settle it, such as CMS, a
court or the person's state. It explains each term of the rule once, in plain words, and keeps every limit, condition
and "may" the fields carry. Every number in it is in the title, the fields or the Rule of a row the question's Raised
names. It names a provision, by section or letter number, only where the fields do, and holds no line number, path or
row identifier. It neither restates nor draws on an `Understood` line or the `Working answer`, and it says nothing of
what anyone said on a call. (Added 2026-12-16; decision record 0028.)

The plain working answer has 2 or 3 sentences, none of more than 22 words. It restates the question's `Working answer`
field and nothing else: what HourKeep does until a published source settles the question, with every condition and next
step that field gives, a state's choice the field turns on kept as a condition, and nothing added. It neither restates
nor draws on an `Understood` line, never says what CMS said on a call, and leaves out a working answer's words on how
CMS was understood on one. It does not say what the working answer rests on. (The pilot allowed 1 to 3 sentences; every
approved part has 3, so the minimum of 2 is new and all of them meet it. Its numbers may come from the title and the
fields, where the pilot's list said the `Working answer` field alone, since the approved part on the date of receipt
says "day 1" from Why it is open.) Its last sentence is, word for word: "This answer is HourKeep's own, not published by
CMS, and gives way when CMS or another source publishes an answer." (Added 2026-12-16; decision record 0028.)

Each of the three, measured alone, comes to at most grade 12.0, and aims at about grade 10. The measure is the
Flesch-Kincaid grade level: 0.39 times the words a sentence, plus 11.8 times the syllables a word, less 15.59, rounded
to one decimal. It counts as the pilot's script did. A word is a token between spaces that holds a letter or a digit.
A syllable is a run of the letters a, e, i, o, u and y, with at least one to a word and no rule for a silent e. A
sentence ends at a token ending in a full stop, a question mark or an exclamation mark, a closing quotation mark or
bracket allowed after it, except for a short list of abbreviations such as "U.S.C." and "v.", and at the last token.
The script's functions move into the checker unchanged in their arithmetic, as a module of their own using Python's
standard library only. The measure has two known biases. A citation such as 435.558(a)(2) counts as one word of one
syllable, which lowers a grade, and the missing silent-e rule raises every grade a little. A grade is a ceiling, and
whether a field reads easily is for review. (Added 2026-12-16; decision record 0028.)

Where a field cannot come to grade 12 with every limit kept, the limit stays. The build stops at the lowest grade it
reaches and puts the field to the owner. If he accepts it as it is, it goes in a list in
`scripts/corpus_check/constants.py`, by its question's title and its field, with the date he accepted it, and the
checker warns of it rather than failing. The list started empty. (Added 2026-12-16; decision record 0028.)

### A rule row

A row is a `###` section in the extract. Its heading is its identifier: lowercase words joined by single hyphens, the
first starting with a letter, unique, and never reused for a different rule. (Added 2026-12-24: the first starting with
a letter; full review 2026-12-24, mechanism R2-1.) Under the heading comes a list with one field per item. A long value
continues on lines indented by two spaces, and a continuation line never begins with `- `. A row has no blank line
inside it, and nothing comes between rows except blank lines and headings. This illustration has not been checked
against its source, so it says so:

```markdown
### notice-response-period

- Rule: A person has 30 calendar days to respond to a notice of noncompliance, beginning on the day they receive it.
- Citation: 42 CFR 435.558(a)(2); 91 FR 39030
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:136 "30 calendar days"
- Tier: regulation
- State election: no
- Verified: no
- Error direction: dangerous
- Recheck: final rule; correction notice
```

The fields, all required, and a field with an empty value counts as missing:

- Rule: the rule in plain words.
- Citation: the provision down to the paragraph, then the Federal Register page of the printing that governs it: for
  §§ 435.557 and 435.558, the June 29 correction; for the rest of the interim final rule, the June 3 printing. A
  provision older than the rule cites its CFR paragraph and the eCFR date it was read on instead, because eCFR's
  source notes do not say which of several documents set a given paragraph. Each eCFR date a Citation names, as
  `eCFR YYYY-MM-DD`, is the date of eCFR text one of the row's Sources rests on: a file in
  `docs/domain/sources/ecfr/<date>/`, or one whose manifest entry gives that `ecfr_date`. (Added 2026-12-27; decision
  record 0036, which takes 2.6b's call 7.) A statute or regulation citation names a
  section by its number. Any other names the document and, where the document has them, its page, section or docket
  entry. The parts are separated by `; `, a semicolon and one space, as in `42 CFR 435.558(a)(2); 91 FR 39030`.
- Source: a stored file with a manifest entry, a line in it, and a few words in quotes that appear on that line.
  Lines are counted as `grep -n` counts them, split on newlines only. The quoted words match the stored text exactly,
  markup and entities included, and contain no double quote: the Federal Register's XML, for one, puts a thin space
  after § and writes & as `&amp;`, so quote words that avoid such characters where possible. A PDF is cited through
  its text extraction, which can separate a paragraph's label from its text, so the paragraph in the Citation is read
  on the rendered page. The field repeats when a rule rests on more than one source. A row whose source is not stored
  yet says `Source: not stored, <URL>` and must also say `Verified: no`.
- Tier: one of the tiers below, the tier of the source the Rule rests on. Where a lower source adds to a rule, such
  as the preamble's reading of when a notice is sent, the addition is a row of its own with its own tier, so nobody
  takes one tier's words for another's. A row may still cite a source of another tier that conflicts with it, as
  "What has to be true of every rule" asks.
- State election: `no`, or `yes` followed by what the state chooses and what applies where it has not chosen.
  (Added 2026-12-26: in a row on title 26 of the Code or of the CFR, the state is the State that runs Medicaid; a choice
  a State makes under another law, such as its law on insurance or a tax credit's list, is named in the Note, with State
  election no; full review 2026-12-25, rows R1a-2 and R1b-1.)
- Verified: a date and a method, or `no`. The methods are `read in source`, meaning the quoted words were read at the
  cited place on that date, and `ledger <finding ID>`, meaning the 2026-10-16 verification ledger confirmed it and
  nobody re-read it. A third, `expert review`, means a person with Medicaid policy knowledge reviewed the row from
  their own knowledge without rereading its source, and is always followed by `, by <name>`. Every check so far has
  been made by an AI agent. A row checked by a person names them after the method, so a person who read the official
  text is recorded as `read in source, by <name>`.
- Error direction: `dangerous` if getting the rule wrong would lead a person to do less than it requires, `burdensome`
  if more, and `neither` if it changes only a citation, a date or context. These are the research ledger's
  definitions. A rule that could go wrong either way is `dangerous`. The value is the word alone; a reason goes in
  `Note:`.
- Recheck: one or more triggers, separated by semicolons, from this list: `final rule`, `correction notice`,
  `court ruling`, `CMS guidance`, `state plan amendment`, `state rule`, `federal minimum wage`, `eCFR amendment`,
  `statute amendment`, or `date YYYY-MM-DD` for a known event such as a board meeting. (Added 2026-12-13:
  `statute amendment`; full review 2026-12-13, corpus R3-8.) A trigger may add detail after a colon.

Two optional fields may follow: `Corrected:`, once for each dated correction, saying what the row said before and why
it changed, and `Note:`.

The tiers, highest first in each group:

- Federal: `statute`, `regulation`, `preamble`, `proposed regulation`, `agency guidance`
- State: `state statute`, `state regulation`, `state plan`, `state draft rule`, `state agency page`
- Either: `court`, `party filing`, `secondary`

The checker reads a row this way:

- The extract's first line is its `#` title, at least one line of introduction follows, and prose is allowed only
  there, before the first `##` heading. Each topic is a `##` heading that holds only rows. This increment's is
  `## Notices of noncompliance and fair hearings`.
- The extract has one `#` title, its first line, and one `##` heading per topic, which the checker enforces: a second
  `#` line, or a `##` heading whose text an earlier one has, fails. Every heading of the extract has a blank line
  before it, unless it is on line 1, and one after it, unless it is the file's last line, and so does every heading of
  `open-questions.md`; the topic files keep no such rule, since most have none after their title. (Added 2026-12-27;
  decision record 0036, which takes 2.6a's call 6, 2.5b's call 2 and 2.5a's call 3.)
- An identifier is one or more words of lowercase letters and digits, joined by single hyphens, and starts with a
  letter. (Added 2026-12-24: and starts with a letter; full review 2026-12-24, mechanism R2-1.)
- Each field is a list item, `- Name: value`. The required fields come in the order listed above, each once, except
  that Source may repeat; `Corrected:`, which may repeat, and `Note:` come last, in either order. A field name not
  listed fails.
- Verified is `no`, or a date, a comma and a method: `2026-10-17, read in source` or `2026-10-17, ledger L1-4`. A
  person who checked it follows as `, by <name>`, which `expert review` always has.
- State election is `no`, or `yes; the state chooses <what>; where it has not chosen, <what applies>`.
- Corrected is a date, a colon, what the row said before, a semicolon, and why it changed.
- Recheck triggers are separated by semicolons. Each is one from the list, or `date YYYY-MM-DD`, and may add detail
  after a colon, as in `state rule: 10 CCR 2505-10 8.100 adopted`.
- A citation names a section by its number when it holds a section such as `435.558` or `8.057` (digits, a period,
  digits), or a number after `§`, after `section` or `sec.` in any case, or after `SSA` or `U.S.C.`. So
  `Pub. L. 119-21, sec. 71119` names one. `91 FR 39030` alone names a page, so a regulation row
  citing only that fails. The tiers that need a section number are `statute`, `regulation`, `state statute` and
  `state regulation`. A citation of any tier fails when it is empty or holds the word TBD or TODO, in capitals or not.
  A paragraph that runs onto the next page cites both pages, as `91 FR 39030-39031`. A semicolon in a citation has
  no space before it and exactly one space after it, then the next part, so `42 CFR 435.558(a)(2);91 FR 39030`
  fails.
- A Source is a path, a colon, a line number counted from 1, a space, and at least one character of quoted words in
  straight double quotes. The file is read as bytes and split on `\n` only, so line N is the line `grep -n` numbers N,
  and the quoted words, encoded as UTF-8, must occur within that line's bytes. The file must have a manifest entry, so
  a row cannot rest on an analysis file. The line is never one of the `[[page N]]` lines a PDF's text extraction adds
  to mark where a page starts. (Added 2026-12-27; decision record 0036, which takes 2.8c's call 11.) A row with any
  `not stored` Source says `Verified: no`, even when another of its sources is stored.
- A continuation line starts with exactly two spaces, here and in the skill, and a value that continues is read with
  its lines joined by single spaces.

### Stored sources and the manifest

A stored source is the bytes as fetched, unedited. Federal Register documents are stored as the Federal Register's
XML, eCFR sections as the eCFR API's XML for a stated date, web pages as the HTML received, and PDFs as the PDF with a
text extraction beside it that marks where each page starts. Rows cite the extraction by line.

Each manifest entry gives the path, its SHA-256 hash, the URL a document cites for it, the URL that actually served the
bytes after any redirect, the command that fetched it and when, whether the file is verbatim or derived, what a
derived file came from and how it was made, and what supersedes it, if anything. eCFR's XML carries no date of its own,
so its entry records the eCFR date. Any of these the record never kept, such as the URL, the retrieval date or how a
derived file was made, says `not recorded`; nothing is guessed. Files already in the corpus are re-fetched where they
can be. A fresh copy identical to the old file adds its URL and date to the old file's entry; one that differs is
stored under `docs/domain/sources/` as a source of its own. The June 3 text with its `[[FR p.33348]]` page markers,
the copies of Public Law 119-21 in `hr1/`, `SECTION-INDEX.txt` and the two text files in `supporting-regs/` are
derived copies and are listed that way. (Added 2026-12-29: increment 3a retired the copies in `hr1/` and the two text
files in `supporting-regs/`, with their entries; decision record 0037.) The manifest, and not the file, marks the June 3
printing as superseded for §§ 435.557 and 435.558, because a mark in the file would change its hash. A row's Source, and
an open question's, never stands on lines a superseded item marks: for each section number the item's `scope` names, the
lines from each line of the file that is the section's heading, a section sign and the number alone once any markup is
taken off, to the line before the next section's heading or to the file's end. The checker fails a Source on one of
them, so no row or question rests on the June 3 text of §§ 435.557 and 435.558; a Note may still cite it. A section the
file holds no heading for marks no lines, and the checker warns of it, naming the item, the section and the file, since
no Source is then checked against that section. (Added 2026-12-27; decision record 0036, which takes 2.6a's call 3 and
the calls joined to it, and the close-out's third review, A-4.)

The hash proves a stored copy has not been edited since it was stored. It says nothing about whether the source has
changed since; recheck triggers cover that. A `.gitattributes` file at the repository root marks every stored source
`-text`, so git never rewrites its line endings and breaks the hash: `docs/domain/sources/** -text` for the new folder,
and one line for each older source, which shares its folder with analysis files. It marks the corpus's own files that
the checker parses, the extract, the open questions, the state files and the skill, `text eol=lf`, so a checkout that
converts line endings, as Git for Windows does by default, still gives the checker lines that end in a bare newline.
It marks the review pages, `docs/review/*.md`, `text eol=lf` too, since the checker compares each byte for byte with
what the generator makes, and a test that reads this repository fails when git does not answer `text: set` and
`eol: lf` for each page. (Added 2026-12-27; decision record 0036, which takes 2.9's call 7.)

`MANIFEST.json` is a JSON object whose one key, `sources`, holds the entries, sorted by path. Every entry has these
keys, each a string unless it says otherwise:

- `path`, the stored file
- `sha256`, its SHA-256 in lowercase hex
- `kind`, `verbatim` or `derived`
- `cited_url`, the address a document in this repository gives for it, or `not recorded`
- `retrievals`, a list, oldest first, of the fetches that returned these exact bytes, each an object with
  `served_url`, the address that answered after any redirect; `command`, as run from the repository root, headers
  included; and `retrieved`, its time. Any of the three may say `not recorded`. A verbatim file's list holds at least
  one fetch, all three `not recorded` if nobody recorded it. A derived file's list may be empty.
- `superseded`, a list, empty unless something supersedes the file, of objects with `by`, the superseding file's
  path, and `scope`, what it is superseded for

A derived entry adds `derived_from`, the path or address it was made from, and `derivation`, the command that made
it, and either may say `not recorded`. For a PDF's extraction the derivation is
`swift scripts/extract-pdf-text.swift <pdf> > <txt>` run from the repository root, followed by the script's SHA-256
and the macOS and Swift versions it ran on. The extraction starts each page with a line `[[page N]]`, counting from 1.
An entry for eCFR text adds `ecfr_date`, whether the text is stored or derived, and the checker requires it for every
path under `docs/domain/sources/ecfr/`. Any entry may add `note`. An entry, a retrieval and a superseded item each
hold no key but their own, and only a derived entry holds `derived_from` and `derivation`. A path is relative to the
repository root, lies in `docs/domain/` outside `research/`, has no `..` segment, and is never one of the corpus's own
files, so a manifest entry cannot turn an analysis file or a research record into a source. A stored source is
present only when git lists a file at exactly its path, so on a Mac's case-insensitive disk a path in the wrong case
fails, and it is never a symlink. `cited_url` and `served_url` are each `not recorded` or an address beginning
`http://` or `https://`, and a superseded item's `by` names another manifest entry. A PDF under
`docs/domain/sources/` has an entry for its extraction, whose path is the PDF's with `.txt` in place of `.pdf`, whose
`kind` is `derived`, whose `derived_from` is the PDF's path, and whose derivation is the script's command for that
PDF; the extraction's first line is `[[page 1]]`, and each later `[[page N]]` line is one more than the last. The
checker fails an entry that breaks any of this, lacks a key, holds an empty string or a value of the wrong type, holds
a `kind` outside the two, or repeats a path, and reports a path it cannot open or hash as a problem rather than
stopping. Left to review: sorting by path, the order of retrievals, whether a `command` is the one that ran, and
whether an extraction is what the script makes from its PDF. These entries illustrate the shape and have not been
checked against the files:

```json
{"sources": [
  {"path": "docs/domain/sources/federal-register/C1-2026-11094.xml", "sha256": "<64 hex digits>",
   "kind": "verbatim", "cited_url": "<the address research L1 gives>",
   "retrievals": [{"served_url": "<the XML address>", "command": "curl -sS -o <path> '<the XML address>'",
                   "retrieved": "2026-10-17T03:10:00Z"}],
   "superseded": []},
  {"path": "docs/domain/cms-2454-ifc/2026-11094.txt", "sha256": "<64 hex digits>", "kind": "derived",
   "cited_url": "not recorded", "retrievals": [],
   "superseded": [{"by": "docs/domain/sources/federal-register/C1-2026-11094.xml",
                   "scope": "42 CFR 435.557 and 435.558"}],
   "derived_from": "not recorded", "derivation": "not recorded"}
]}
```

Of the 29 files in `docs/domain/` outside `research/` when this epic began, 22 are stored sources and get entries and
`.gitattributes` lines. Three are verbatim: `cms-2454-ifc/2026-11094.xml`, which a re-fetch on 2026-10-16 matched
byte for byte, and the two PDFs in `blueprint-pdfs/`, taken as verbatim because nothing here reformats a PDF, though
where they came from was never recorded. Nineteen are derived: `cms-2454-ifc/2026-11094.txt` and `SECTION-INDEX.txt`,
the 15 files in `hr1/` other than `HR1-Impact-Summary.md`, and the two text files in `supporting-regs/`. The other
six are the corpus's own files: five analysis files, namely `rule-extract.md` and `state-options.md` in
`cms-2454-ifc/`, `hr1/HR1-Impact-Summary.md` and the two Code for America summaries; and `supporting-regs/README.md`.
(Added 2026-12-29: increment 3a retired `hr1/HR1-Impact-Summary.md`, so five are the corpus's own files now, four of
them analysis files; decision record 0037.) (Corrected 2026-12-22: said "seven are the corpus's own files: six analysis
files, namely `rule-extract.md`,
`state-options.md` and `what-matters-most.md` in `cms-2454-ifc/`"; seven was the count when this epic began, before
increment 2.8c retired `what-matters-most.md`; decision record 0026.)

Re-fetching an older source means fetching the same document from its publisher. A verbatim source is re-fetched. A
derived copy is not, because how it was made was never recorded; its entry names what it came from where a record or
the file itself says so, and `not recorded` where nothing does. Increment 2.7 stores GovInfo's text of Public Law
119-21, the origin of the `hr1/` copies, and increment 3 stores the origins of the `supporting-regs/` copies, but for
the four sections of `supporting-regs/` that increments 2.1 and 2.5 store first (decision record 0006). When a fresh
copy of a source that states no license differs from the stored one, as the blueprint PDFs might, it is not stored:
the old entry's `note` gives the address, the time and the fresh copy's hash, and increment 3 decides whether copies
stay at all.
(Added 2026-12-29: the owner decided on 2026-12-28 that links replace the blueprint PDFs, in increment 3a; decision
record 0037.)

### State facts

A state file is a JSON object naming the state and holding a list of facts. Each fact is an object with these keys,
dates written as YYYY-MM-DD:

- `row`: the identifier of the row it belongs to
- `setting`: where it applies, such as at application, at renewal or on appeal
- `value`: the value as the source states it, and `counts_from`, the event a period counts from, where it is a period
- `status`: `known`, `inferred`, or `not published`, with a `note` saying from what it was inferred, or where and when
  the search ran
- `choice`: on a fact on the first row of a pair only, which of the pair's two rows the state takes, below
- `citation`: in the same form as a row's Citation
- `sources`: a list, one entry per source, each with `source` in the same form as a row's Source, `url`, `tier`, and
  `source_date`, the latest date the source gives itself, or `not stated`
- `checked`: when and how the fact was last checked, in a row's Verified vocabulary less `no`:
  `YYYY-MM-DD, read in source` or `YYYY-MM-DD, ledger <finding ID>`, each optionally followed by `, by <name>`, or
  `YYYY-MM-DD, expert review, by <name>`

JSON, because Python's standard library reads it. A fact whose sources include a state agency page or a secondary
source dated before June 3, 2026 prints a warning that it may predate the rule; it does not fail.

Its shape is `{"state": ..., "name": ..., "facts": [...]}`, with no other key and at least one fact. The checker reads
every `.json` file directly in `states/` by these rules, `federal.json` and `co.json` must exist, and any other kind
of file in `states/` fails as unlisted. Its `state` is the file's name without `.json`, either
`federal` or a state's two-letter code in lowercase, such as `co`, and its `name` is the plain name, such as
`Colorado`. Every value is a string except `sources` and `facts`, which are lists. Each fact has `row`, `setting`,
`value`, `status`, `citation`, `sources` and `checked`, and a `note` as well when its status is `inferred` or
`not published` or where the paragraphs below ask for one. A key whose value is empty, or an empty list, counts as
missing. A fact marked `not published` has the value `not published`. Each source has all four of its keys, its
Source is checked as a row's is, its `url` is an address beginning `http://` or `https://`, and its tier is one of the
tiers above. A fact's citation is checked as a row's is, taking the tier of its first source. A source on a state
agency page or a secondary source whose date is `not stated` gets the same warning, because it too may predate the
rule. The checker cannot tell whether a value is a period, so it never requires `counts_from`; review checks that
every period has one. A source's `url` is the address a document in this repository gives for it or, where none does,
the address that served it. The federal file's `name` is `Federal default`. A fact that records a state's own choice,
such as making a federal "may" a "must", says so in its `note`. A fact's value uses the source's words, so a period
counts from the event the source names.

A state file holds at most one fact per row, so a fact's name, `<state>: <row>`, from the file's `state` and the
fact's `row`, names one fact. Where the federal rule lets a state choose between two rows, the choice is one fact, on
the first row of the pair in the extract's order whatever the state chooses, so its name never moves; no fact is on
the second row of a pair. The pairs are listed in `CHOICE_PAIRS` in `scripts/corpus_check/constants.py`, and a later
topic that writes such a choice adds its pair there. Each row of a pair says `State election: yes`, since the state
chooses between the two, and one that says `no` fails. The checker passes a pair the extract holds neither row of, as
the tests' small corpora need, so a test that reads this repository's extract fails when it holds neither row of a
pair. (Added 2026-12-27; decision record 0036, which takes 2.5a's call 3.) Decision record 0006 set three:
renewal-notice-with-renewal-form with renewal-notice-after-renewal-form-period;
more-frequent-check-notice-after-data-check with more-frequent-check-notice-after-information-request; and
reschedule-2027-renewals-to-six-months with keep-scheduled-2027-renewals. A fact on the first row of a pair has the
key `choice`, and no other fact does. Its value is one of the pair's two identifiers, `not published`, or
`not applicable` where the state's source says it makes neither choice, such as a state that never checks between
renewals. A fact whose choice is `not applicable` has as its `value` its source's words for what the state does, and
its `status` is `known` where the source states that or `inferred` where it is worked out from what the source says.
A fact marked `not published` that has `choice` has the choice `not published`.

Three keys may be written `not published`: `value`, `choice` and `counts_from`, the last for a part of a known or
inferred fact that no source publishes. Each so written needs a `note` saying where and when the search ran, and so
does a choice of `not applicable`. No other key but `status` is ever `not published`.

A fact marked `not published` still has a citation and sources. Its citation is the federal paragraph that gives the
choice, and its sources quote the stored federal lines that set the choice out, such as 42 CFR 435.558(b)(2) or (b)(3)
from the correction, or CMS SMD 26-001, pp. 7 to 8, from the stored letter. Its note names each state source searched,
the words searched for and the date. A fact that takes the part of an open question names the question by its title
in its note and keeps the question's Raised date. Text anywhere in `docs/domain/` or the skill that still calls that
part an open question is corrected, as "Pointers and dated corrections" says, to name the fact instead.

### The skill

The skill restates rows briefly and holds no rule of its own. It is a main file, `SKILL.md`, and one topic file for each
topic of the corpus in `references/`, as decision record 0004 sets out, and a watch list file, `watch-list.md`, beside
`SKILL.md`, as decision record 0021 sets out, and it holds a rule item for each row. (Corrected 2026-12-09: said "as
decision record 0004 sets out, and it holds"; decision record 0021.) Its `name` matches its folder, and its description
uses the words a person would use about the work, such as Medicaid work requirements, letters, deadlines and exemptions,
because the description decides whether the skill loads at all. The description is at most 1,024 characters, the limit
the Agent Skills specification sets, counted as the checker reads it: the text after `description:`, with any
continuation lines joined by single spaces.

`SKILL.md` has frontmatter holding `name` and `description` between `---` lines, as the other skills here do. The
headings `## Topics`, `## Precedence` and `## Watch list` each appear exactly once, written exactly so, because a
misspelled heading would otherwise switch a check off without a sound. `## Topics` holds one list item per topic file: a
markdown link `[<title>](references/<name>.md)`, then what the file covers, and that a session reads it before answering
a question it covers. A `## Topics` that links no topic file fails. `## Precedence` says which source wins when two
disagree and how a conflict between two sources is handled, and names no conflict itself, since each is named in its
row's topic file. Under `## Watch list` a short paragraph says what the watch list holds, links `watch-list.md` and says
that a session reads it before answering a question on a court case or order, a rule, correction or guidance still to
come, a State's election or CMS's approval of one, or a date the skill names, and before changing any row.
`watch-list.md` opens with a `# ` title and one sentence saying what the file is and that it belongs to the skill.
(Added 2026-12-09; decision record 0021.) Each item of the watch list is a date or an event and the rows it could
change, and an item whose event has come and been dealt with is taken out. (Corrected 2026-12-09: said "Each item of
`## Watch list` is"; decision record 0021.) The list items in `SKILL.md` are not rule items and are left to review.
`SKILL.md` stays under 500 lines, as the [Agent Skills specification](https://agentskills.io/specification) recommends,
and, as a target the checker does not count, about 1,500 words.

A topic file is `references/<name>.md`, its name lowercase words joined by hyphens, with no frontmatter. Its first line
is `# <title>`, and the title is the `##` heading of one topic in the extract, written exactly as the heading is, so the
topic's one title, which decision record 0006 sets for eight topics, decision record 0019 for the ninth, on renewals
every 6 months, decision record 0020 for the tenth, on household income, decision record 0025 for the eleventh, on what
a person may be asked for, whose present title decision record 0027 sets, decision record 0027 for two more, on the
state's data sources and its verification plan and on how each activity and exclusion is verified, decision record 0026
for two more, on outreach about the requirement and on what states report to CMS, decision record 0033 for the
sixteenth, on what else counts as income, decision record 0034 for the seventeenth, on pay put into a retirement
plan, the owner's answer on 2.5e's D1 of 2026-12-24, recorded in the plan's 2.5e section, for the eighteenth, on
health coverage, dependent care and adoption assistance from an employer, decision record 0035 for the nineteenth,
twentieth and twenty-first, on other exclusions from gross income, on death benefits, injury payments and disaster
relief, and on more exclusions from gross income, and the plan's 3b section, under decision record 0037, for the
twenty-second and twenty-third, on the other letters a person holds and on what follows a denial, cannot drift between
the two.
(Corrected 2026-12-04: said "which decision record 0006 sets"; decision record 0019; fix check 2026-12-04,
FC-O-6.) (Corrected 2026-12-13: said "which decision record 0006 sets for eight topics and decision record 0019 for the
ninth, on renewals every 6 months,"; decision record 0020.) (Corrected 2026-12-14: said "which decision record 0006 sets
for eight topics, decision record 0019 for the ninth, on renewals every 6 months, and decision record 0020 for the
tenth, on household income,"; decision record 0025.) (Corrected 2026-12-15: said "which decision record 0006 sets for
eight topics, decision record 0019 for the ninth, on renewals every 6 months, decision record 0020 for the tenth, on
household income, and decision record 0025 for the eleventh, on what a person may be asked for,"; decision record 0027.)
(Corrected 2026-12-21: said "and decision record 0027 for two more, on the state's data sources and its verification
plan and on how each activity and exclusion is verified,"; decision record 0026.) (Corrected 2026-12-23: said "and
decision record 0026 for two more, on outreach about the requirement and on what states report to CMS,"; decision record
0033.) (Corrected 2026-12-24: said "and decision record 0033 for the sixteenth, on what else counts as income,";
decision record 0034.) (Corrected 2026-12-24: said "and decision record 0034 for the seventeenth, on pay put into a
retirement plan,"; the owner's answer on 2.5e's D1 of 2026-12-24.) (Corrected 2026-12-25: said "and the owner's answer
on 2.5e's D1 of 2026-12-24, recorded in the plan's 2.5e section, for the eighteenth, on health coverage, dependent care
and adoption assistance from an employer,"; decision record 0035.)
(Corrected 2026-12-29: said "and decision record 0035 for the nineteenth, twentieth and twenty-first, on other
exclusions from gross income, on death benefits, injury payments and disaster relief, and on more exclusions from gross
income,"; decision record 0037.)
No two topic files share a title.
Every `.md` file directly in `references/` is linked from `## Topics`, and every link there names a file that exists.
`## Topics` links the topic files in the order of the extract's `##` headings. (Added 2026-12-27; decision record 0036,
which takes 2.5b's call 2 and 2.5c's call 10.)
Prose may stand under the title or at the start of a group, and holds no rule; it is left to review. Where two sources
conflict on a row, prose at the start of the row's group says so, names what each says and picks no side, and the
question goes in `docs/domain/open-questions.md`. Rule items sit under `##` group headings named in plain words for what
the group covers. Every list item in a topic file is a rule item and sits under a `##` heading, so a list item with no
identifier, or one above the first `##` heading, fails. A rule item names any choice of the state it depends on by what
the choice does, never "this option", "that option" or "the other option"; that is left to review. A topic file runs to
at most 800 lines, and a rule item is never shortened to fit. (Corrected 2026-12-01: said "A topic file stays under 500
lines."; decision record 0016.) A topic file holds at least one rule item, and each row in the extract has exactly one
rule item across the topic files, in the topic file whose title is the `##` heading the row stands under in the extract.

A rule item has words before its identifier. It may continue on lines indented by exactly two spaces, and is read with
its lines joined by single spaces. It ends with the row's identifier in square brackets, a space, and the row's
Citation exactly as the row gives it:
`- ... beginning on the day they receive it. [notice-response-period] 42 CFR 435.558(a)(2); 91 FR 39030`. A number
is a run of digits, with any comma or decimal point inside it, so `30`, `8.8` and `1,000` are numbers. Each number in
a rule item before its identifier must equal a number in the row's Rule or its State election, whole against whole,
so a `3` does not match inside a `30`. (Corrected 2026-12-27: said "must equal a number in the row's Rule, whole
against whole"; decision record 0036, which takes 2.5b's call 12.) A number in parentheses that follows a letter, a
digit or a closing parenthesis with no space between, as in `(c)(4)` or `1902(e)(14)`, is part of a citation and
counts on neither side, while one after a space, as in `sixty (60)`, still counts. Anywhere in `SKILL.md`,
`watch-list.md` or a topic file, frontmatter and fences included, a word in square brackets that has the shape of an
identifier and is not followed by `(` must name a row, so `[x]` fails too.
(Corrected 2026-12-09: said "Anywhere in `SKILL.md` or a topic file"; decision record 0021.) A line inside a fenced
code block is neither a heading nor a rule item, so a fence cannot stand in for a heading. Numbers written as words are
left to review.

A rule item that restates an open question's working answer, as decision record 0023 sets out, opens with
`Working answer, not published:`, restates the working answer and its next step, keeping every limit of their scope,
and ends with `Open question: ` and the question's title exactly as its `###` heading gives it, where a row's item
ends with its identifier and citation. It is read with its lines joined by single spaces, as any rule item is, and its
title is everything after its last `Open question: `. It sits under a `##` group like any rule item, and it goes in
the topic file holding most of the rows its question's Raised names, which the checker does not check, since one
question's rows may sit in two topic files; the checker accepts it in any topic file. Each working answer has exactly
one such item across the topic files. Each number in the item before `Open question: ` must equal a number in the words
of its question's `Working answer` after its date, or in its `Next step`, by the rules a row's item follows against its
Rule. The item is no row's, and the skill items the checker counts do not include it. If `SKILL.md` is absent, the
checker does not look for these items or check the working answers against them, and still checks the open questions'
own lines. (Added 2026-12-10; decision record 0023.)

If `SKILL.md` is absent, the skill is absent: the checker says so, checks the rest, and does not check `references/` or
whether each row has a rule item. Nor does it check `watch-list.md`. (Added 2026-12-09; decision record 0021.) The skill
items it counts are the rule items in all topic files.

### Pointers and dated corrections

When a passage in an older analysis file becomes a pointer, its heading stays and its text gives way to one line,
`Now rows <identifier>, <identifier> in docs/domain/community-engagement-extract.md (YYYY-MM-DD).`, followed by any
claim that stays because no row covers it yet. A correction made in place leaves the corrected text and adds, right
after it, `(Corrected YYYY-MM-DD: said "<the old words>"; <finding ID>.)`, so the change and its reason stay where a
reader meets them. Where the correction comes from reading a stored source rather than from the research, the finding
ID gives way to `read in <path>:<line>`; where it rests on both, both are given, the finding ID first, separated by
`; `. A correction raised by a comment on the review pages, in place or in a row's `Corrected:` field, gives the
comment as its finding ID, written `issue <number>`. A correction that carries out a decision record gives the record
as its finding ID, written `decision record <number>`, such as `decision record 0006`. One correction may quote
more than one old string, each in its own quotes, and quoted words stay exactly as they were written. Text added where
no old words are corrected, such as a comment explaining a value, is marked
`(Added YYYY-MM-DD; <finding ID or read in path:line>.)`. A claim that stays with no stored source behind it is marked
`(Unverified YYYY-MM-DD: no stored source holds this; searched <what>.)` rather than removed.
A line number in a pointer in `docs/domain/` or the skill, outside a dated mark, such as
`docs/domain/open-questions.md:<line>`, that changed only because lines before it were added or removed is re-pointed
without a mark to the line that now holds the same words, since a mark would itself move lines that other pointers name,
and the Done entry lists each, with the number it replaced. A pointer in the plan's Done entries is history and is not
re-pointed. (Added 2026-12-26; decision record 0036, which takes 2.6c's call 2 and 2.11a's call 5.) Text inside a dated
mark, a row's `Corrected:` field among them, is history: its words, its quotes and any `read in <path>:<line>` it gives
say what stood, or what was read, on its date, and stay as written when a later change moves that line or retires that
file. (Added 2026-12-26; decision record 0036, which takes 2.6a's call 5.) A dated mark opens with `(Corrected`,
`(Added`, `(Unverified` or `(Withdrawn`, a space and the date, and a colon, semicolon or comma may follow the date, as
in `(Added YYYY-MM-DD, <what>; <finding ID>.)`. (Added 2026-12-27; decision record 0036, and the close-out's third
review, A-5.)

### The checker

`scripts/check-corpus.py` and the package under it use Python's standard library only and run on Python 3.9 or later.
Its tests come first: the files `tests/test_*.py` hold, for each check below, a small fixture that passes and one that
fails, and `python3 -m unittest discover -s tests` runs them with nothing installed and without reading the user's own
git configuration. The checker reads the extract,
the state facts files, the manifest, the open questions and the skill. It also builds the review pages in memory with
the generator's package, `scripts/review_pages/`, writing nothing, and compares them with `docs/review/`. It skips
anything git ignores, and fails, naming each problem, when:

- a row lacks a field, a value is outside its vocabulary, or an identifier is malformed or used twice
- a citation is empty, says TBD or TODO, has parts not separated by `; `, or, for a statute or regulation tier, names
  no section number
- a source's file has no manifest entry, its line does not exist, or its quoted words are not on that line
- a stored source's hash differs from the manifest, a manifest entry's file is missing, or git does not treat a
  manifest path as `-text`
- a file in `docs/domain/` outside `research/` is neither in the manifest nor one of the corpus's own files, which the
  checker names: the extract, the state facts, the open questions, the analysis files still in use, and
  `supporting-regs/README.md`
- a state fact lacks a key, names a row that does not exist, or has a `checked` value outside a row's Verified
  vocabulary less `no`
- a state file holds two facts on one row; a fact is on the second row of a pair; a fact on the first row of a pair
  lacks `choice`, or a fact on any other row has it; a `choice` is neither one of its pair's two identifiers nor
  `not published` or `not applicable`; a fact marked `not published` has a `choice` other than `not published`; a
  fact whose `value`, `choice` or `counts_from` is `not published`, or whose `choice` is `not applicable`, lacks a
  note; or any other key but `status` is `not published`. A fact on a pair's second row is told that and the pair's
  first row, and not also that its `choice` belongs on the first row of a pair
- an open question lacks a required field, holds one empty, holds them out of order or repeated, holds a field not
  listed, or starts `Why it is open` with anything but the four reasons the Formats name. A question holding
  `Moved` is the exception to the required fields and their order: it fails if it holds any other field or holds
  `Moved` twice, or if its value is not `YYYY-MM-DD, to the state fact <state>: <row>.` with a real date. A value
  in that form whose date is no day that exists, such as 2026-02-30, is told so in a message of its own. A question
  holding `Answered` and no `Moved` is the other exception: it fails if it holds a field other than `Answered`, `Rows`,
  `Source` and `Note`, holds them out of that order or one empty, holds `Answered`, `Rows` or `Note` twice or no
  `Source`, has an `Answered` value that is not `YYYY-MM-DD` or, in a message of its own, is no day that exists, or has
  a `Source` that is not stored or that fails as a row's Source does, read with its continuation lines joined to it as a
  row's are. A question holding neither fails if it holds `Rows`. A sentence in Why it is open that starts `Narrowed on`
  fails if it is not in the narrowed sentence's form, if its date is no day that exists or if its path has no manifest
  entry, or, where its path has one, if that path is a PDF or its line does not exist; its words, which say what it
  settles and quote nothing, are not checked (Added 2026-12-09; decision record 0022.) (Corrected 2026-12-27: said
  "its line and words are not checked"; decision record 0036, which takes 2.6a's call 3 and 2.9's call 4.) A sentence
  after the last narrowed sentence of Why it is open fails, as does an answered question without `Rows` or whose
  `Rows` is neither `none` nor row identifiers separated by commas, `and` or semicolons, and a question in the open
  form whose `Source` fails as a row's Source does (Added 2026-12-27; decision record 0036, which takes 2.7b-2's call
  2 and 2.9's calls 1, 4 and 5.)
- an open question in the open form holds an `Understood` value not in its form,
  `YYYY-MM-DD, from <event>, <Month> <YYYY>: <what the owner understood CMS to say>`, or, in a message of its own, whose
  date is no day that exists, or one holding a double quotation mark, straight or curly, where an apostrophe passes; a
  `Working answer` value not in its form, `YYYY-MM-DD: <what HourKeep does, and what that rests on>`, or, in a message
  of its own, whose date is no day that exists; a `Working answer` with no `Error direction` of a row's three words or
  no `Next step` after it; an `Error direction` or `Next step` with no `Working answer` before it; or any of the four
  before its last `Source`, after its `Note` or out of the order `Understood`, `Working answer`, `Error direction`,
  `Next step`, or given twice, except `Understood`, which repeats in a run. Any of the four in a question holding
  `Moved` or `Answered` fails as any other field there does (Added 2026-12-10; decision record 0023.)
- a question in the open form without `Plain question` or `Summary`, or holding `Plain working answer` without a
  `Working answer` or a `Working answer` without `Plain working answer`; any of the three in a question holding `Moved`
  or `Answered`; any of them out of its place, out of its order or given twice; or a plain field holding no word (Added
  2026-12-16; decision record 0028.)
- a plain question that is not one sentence, by the measure's count, that does not end in a question mark or holds
  another, or that has more than 24 words (Added 2026-12-16; decision record 0028.)
- a plain question holding a section sign, a CFR, U.S.C. or Federal Register citation, a letter number of CMS, a path,
  a line number or a word that is a row's identifier; a summary or plain working answer holding a path, a line number
  or a row's identifier (Added 2026-12-16; decision record 0028.)
- a number, compared as a whole number, in a plain question that is not in the title or the fields, or in a summary or
  plain working answer that is not in the title, the fields or the Rule of a row the question's Raised names, the paths,
  line numbers and dates of its fields left out; a section or letter number in a summary or plain working answer that
  its fields do not name (Added 2026-12-16; decision record 0028.)
- a summary of fewer than 2 or more than 5 sentences, or a plain working answer of fewer than 2 or more than 3; a
  sentence of either with more than 22 words; any of the three over grade 12.0, unless the list above names it; and an
  entry of the list above naming a field not one of the three, a date that is no day that exists, or an open question
  the corpus holds whose field is not over grade 12.0; one naming no question it holds is passed over (Added 2026-12-16;
  decision record 0028.)
- a plain question or a summary sharing a run of 6 words with an `Understood` line, unless the same run also stands in
  the question's own title or in a field decision record 0023 did not add, that is any but `Understood`, `Working
  answer`, `Error direction`, `Next step` and the three plain fields; a summary sharing one with the `Working answer`;
  a plain working answer sharing a run of 6 words with an `Understood` line, or holding the word call, calls, understood
  or heard; and a plain question or a summary holding "understood" or "heard", or "call" or "calls" after "a", "the",
  "its", "their" or "on" (Added 2026-12-16; decision record 0028.)
- a plain working answer whose last sentence is not the label sentence, word for word (Added 2026-12-16; decision
  record 0028.)
- an em dash or an en dash in any of the three (Added 2026-12-16; decision record 0028.)
- a state fact named as `the state fact <state>: <row>`, in a `Moved` line or in Why it is open, does not exist, with
  "the" or "The" before it and the name bare or in backticks. The names are built from each state file's `state` and
  each fact's `row`, so `co: <row>` exists only where `co.json` has a fact on that row
- a word in an open question's Raised, or in an answered question's Rows (Added 2026-12-09; decision record 0022.),
  shaped like an identifier names no row, or a row whose Rule or Note says "open
  question", in any case and also as the start of "open questions", is named in no question's Raised, so a question
  deleted while its rows still wait on it fails. A word is shaped like an identifier when it starts with a lowercase
  letter, is made of lowercase letters and digits joined by hyphens, has at least one hyphen and has no letter, digit or
  hyphen touching it, so a date, a number such as 12-month, a docket number such as 1:26-cv-12962 and a finding such as
  L1-4 are not taken for one, and a hyphenated word such as self-attestation is, and fails
- a row's Source rests on a CMS document that `GUIDANCE_SOURCE` or `SMD_SOURCE` in
  `scripts/review_pages/constants.py` keys, or on a file the manifest derives from it, such as its text extraction,
  the manifest gives that document an address, and the row's Citation does not link it, reported once for each
  document, as is a row resting so on any other stored document in `docs/domain/sources/cms/` that the manifest gives
  an address, which no key names (Added 2026-12-27: the documents no key names; the close-out's third review.); a
  part of a Citation names a page after such a key, as in `p. 3`, `pp. 4, 8` or `pp. 2 and 5-6`, that is not one of
  the `[[page N]]` pages of the stored copy's text extraction; or a CMS FAQ's address in a Citation,
  `medicaid.gov/faq/<date>/<number>`, is not the address the manifest gives the stored copy of that number, where one
  is stored (Added 2026-12-27; decision record 0036, which takes 2.6b's call 7, 2.6c's call 3, 2.6d's call 3, 2.8a's
  call 8 and 2.8c's call 11.)
- `CHOICE_PAIRS` gives one pair the same row twice or puts a row in two pairs, or the extract holds one row of a
  pair and not the other, or holds the pair's second row first; each is reported at
  `scripts/corpus_check/constants.py`, where the pairs are kept; or a row of a pair says `State election: no`,
  reported at that field (Added 2026-12-27; decision record 0036.)
- the extract has a second `#` line or a `##` heading whose text an earlier one has; a heading of the extract or of
  `open-questions.md` has no blank line before it, off line 1, or after it, off the last line; a row's Citation names
  an eCFR date that no Source of the row was read on; or a Source of a row or of an open question, in any form, stands
  on lines the manifest marks superseded, or a row's on a `[[page N]]` line of a PDF's text extraction (Added
  2026-12-27; decision record 0036, which takes 2.5a's call 3, 2.5b's call 2, 2.6a's calls 3 and 6, 2.6b's call 7 and
  2.8c's call 11.)
- a row's Note, or an open question's field other than `Source`, holds a quote `path:line "words"`, outside a dated
  mark, whose path has a manifest entry, and that path is a PDF, its line does not exist or the words are not on it, as
  a Source's would fail, a `[[page N]]` line allowed; or a title quoted in straight or curly double quotes after "open
  question" or "open questions", in any case, outside a dated mark, in the extract's fields but `Source` and
  `Corrected`, in the open questions' fields but `Source`, or anywhere in the skill's main file, its watch list and its
  topic files, is no question's `###` heading, a comma or full stop at its end inside the quotes allowed. A bare
  `:line "words"` that leans on a path named earlier, and a title quoted after other words, are not read (Added
  2026-12-27; decision record 0036, which takes 2.3a's and 2.4's offers, 2.5a's call 3, 2.5b's call 2, 2.7b-1's call 5,
  2.7b-2's call 2 and 2.9's call 6.)
- the skill's description passes 1,024 characters, or a topic file's title is not the `##` heading of a topic in the
  extract or is the title of another topic file too
- the skill's main file passes 500 lines or a topic file passes 800 (Corrected 2026-12-01: said "the skill's main file
  or a topic file passes 500 lines"; decision record 0016.), a topic file is missing, not linked or holds no rule item,
  a row has no rule item or more than one, or a rule item names a row that does not exist, gives it a different
  citation, sits in a topic file whose title is not the `##` heading its row stands under, or states a number neither
  its row's Rule nor its State election holds (Corrected 2026-12-27: said "or states a number its row's Rule does
  not"; decision record 0036, which takes 2.5b's call 12.), or `## Topics` links a topic file out of the order of the
  extract's `##` headings (Added 2026-12-27; decision record 0036.)
- the skill's watch list file, `watch-list.md`, is missing, or the text under `## Watch list` in `SKILL.md`, up to the
  next `#` or `##` heading and outside fenced code blocks, holds no Markdown link to it, link text in square brackets
  and the target written exactly `watch-list.md`, an image being no link (Added 2026-12-09; decision record 0021.)
- the skill is present and an open question's working answer has no item restating it in the topic files, or a second
  item restates it, or an item opening `Working answer, not published:` ends with no `Open question: ` and title of an
  open question holding a working answer, or has no words between that opening and its `Open question: `, or states a
  number that neither the words of its question's `Working answer` after its date nor its `Next step` holds (Added
  2026-12-10; decision record 0023.)
- a review page differs from what the generator makes or is missing, or a file in `docs/review/` is one the generator
  does not make, or the generator cannot make the pages, as when a start-here row is not in its topic file or an
  orientation names a row or an open question that does not exist, or an orientation or a paragraph of it is over grade
  12.0, a paragraph of it holds no word, or it has a sentence of more than 30 words (Added 2026-12-18: an orientation or
  its paragraph over the ceiling, an empty paragraph, or a sentence over the limit; decision record 0028.), or a topic
  has more than 20 start-here rows or names one twice, or two questions' anchors clash or one clashes with a heading of
  the open questions page (Added 2026-12-27; decision record 0036.), or an orientation quotes a title after "open
  question", read as the quotes above are, that is not a question still open on the page (Added 2026-12-27; decision
  record 0036, which takes 2.7b-1's call 5.)

It prints how many rows it checked, how many of them say `Verified: no` and how many a person verified, and how many
sources, state facts, facts marked `not published`, warnings and skill items it matched. If the skill is absent it
says so and checks the rest, since deleting a skill is allowed. If `docs/review/` is absent, it says so on a line of
its own and checks the rest. It checks an open question's Source in the open form as it checks a row's and an answered
question's, and fails one on lines the manifest marks superseded. (Added 2026-12-09; decision record 0022.) (Corrected
2026-12-27: said "It checks no part of an open question's Source in the open form, not its path, its line or its words,
as it checks an answered question's."; decision record 0036, which takes 2.7b-2's call 2.) It checks the words a row's
Note quotes as `path:line "words"`, as the list above says, and decision record 0015 puts in a Note the citation of a
provision that names a fact the state holds or a public body publishes, and the words a topic relies on from a
provision another increment owns. (Added 2026-11-14: the Note's quotes; full review 2026-11-14, mechanism R2-3.)
(Corrected 2026-12-27: said "It does not check the words a row's Note quotes either, though decision record 0015
puts"; decision record 0036, which takes 2.3a's offer and the calls joined to it.) It cannot tell whether a skill
item's words match its row's meaning; review does that.
It does not check whether an understanding says what CMS said, adds or drops a condition, or names no one, nor whether
a working answer's words carry its scope and rest on the question's Sources; review does those. (Added 2026-12-10;
decision record 0023.)

Only review can judge:

- whether a plain question asks what its title asks, keeps every limit, leans no way, and gives each date, count of days
  and deadline in digits;
- whether a summary says what the fields mean, adds no reading, drops no limit, and says rightly what the question
  changes for a person, the same way the Error direction points;
- whether a summary of a conflict leans to one side;
- whether a plain word keeps its meaning, as "setting aside" for vacated;
- whether a plain working answer says what its field says, keeps every condition and adds nothing, and leans on no
  understanding in any word it chooses;
- whether a plain question or summary carries an understanding's words through a field that repeats them;
- whether a field has gone stale after its title or fields changed;
- and whether a policy reader gets it on one read. (Added 2026-12-16; decision record 0028.)

It finds the repository root from its own path, so it runs from any working directory. It lists files with
`git ls-files -z --cached --others --exclude-standard`, which leaves out what git ignores, and asks
`git check-attr -z text` about each manifest path, which must answer `unset`. A missing extract, manifest,
`open-questions.md`, `states/federal.json` or `states/co.json` fails, and one that git ignores counts as missing, as
an ignored skill counts as absent. A file counts as present when git lists it, tracked or not yet added, so a source
nobody has added passes here and is missing in a clone. It keeps the list of the corpus's own files as one constant. In
this increment that is the extract, `open-questions.md`, every `.json` file directly in `states/`,
`sources/MANIFEST.json`, `supporting-regs/README.md`, and the four analysis files (Corrected 2026-12-29: said "the five
analysis files"; increment 3a retired `hr1/HR1-Impact-Summary.md`; decision record 0037.) named under "Stored sources
and the manifest", so a README anywhere else in `docs/domain/` outside `research/` fails as unlisted. (Corrected
2026-12-22: said "the six analysis files"; increment 2.8c retired `what-matters-most.md`; decision record 0026.) A test
fails when a pattern of that constant is matched neither by the tests' own list of those files nor by a file their valid
corpus holds. (Added 2026-12-27; decision record 0036, which takes 2.8c's call 11.) The count of sources it prints is
the number of manifest entries.

### The review pages

The pages in `docs/review/` are generated by `scripts/build-review-pages.py` and never edited by hand. They are where
Medicaid policy experts read the rows and comment on them, as
`docs/decisions/0005-publish-the-policy-rows-for-open-review.md` records. There is a landing page, one page per topic
of the skill, a page of open questions and a page of state facts. Under the title of each page but the landing page
come the line saying it is generated and the sentence "Never post or send anything about a real person's case.",
which the landing page holds too. The landing page's "How to comment" ends by saying that everyone who comments, in
any of the three ways, follows HourKeep's code of conduct, `CODE_OF_CONDUCT.md`, which it links, and that a breach is
reported to conduct@hourkeep.app, as decision record 0011 sets out.

A topic page may open with an orientation, one or more paragraphs parted by blank lines and held for its topic file as
one value of `ORIENTATION` in `scripts/review_pages/constants.py`, as `START_HERE` there holds its start-here rows, and
every word in it shaped like an identifier, as an open question's Raised is read, must be a row's, and links to that
row. (Corrected 2026-12-18: said "an orientation, one paragraph held for its topic file"; full review 2026-12-18,
mechanism R2-2.) Each "open question" in it, the words in lowercase, links to the question `ORIENTATION_QUESTIONS` there
names for it, by title and in the order they
stand, at that question's heading on the open questions page, whose anchor is the one GitHub gives the question's
title, which a heading that shows the plain question carries in an empty anchor: the title's words in lowercase, with
every character taken out but letters, digits, hyphens, underscores and spaces, and each space made a hyphen.
(Corrected 2026-12-16: said "the one GitHub gives the heading: its words"; decision record 0028.)
An orientation that names no questions may hold one "open question", which links to the page. A word that
names no row, a title that is not a question still open on the page, which a question moved to the state facts is not,
nor is one a published source answers (Added 2026-12-09; decision record 0022.),
more or fewer titles than the orientation has "open question", or more than one with none named stops the build.
(Corrected 2026-12-18: said "than the paragraph has"; full review 2026-12-18, mechanism R2-2.) So does a title quoted
in straight or curly double quotes after "open question" or "open questions" that is not a question still open on the
page. (Added 2026-12-27; decision record 0036, which takes 2.7b-1's call 5.) Each orientation,
measured alone by the measure of the open questions' plain fields, with each word shaped like an identifier that is a
row's counted as one word of one syllable, comes to at most grade 12.0, and so does each of its paragraphs, the parts of
it that a blank line separates, each measured alone the same way; each aims at about grade 10. A paragraph with no word
stops the build. No sentence of an orientation has more than 30 words by the measure's count, each such word counting as
one. An orientation over any of these stops the build. (Added 2026-12-18: the ceiling, the aim and how an identifier is
counted, the limit of 30 words a sentence, which the owner set on 2026-12-17, the ceiling for each paragraph, which he
set on 2026-12-18, and the stop on a paragraph with no word, review R2-7; decision record 0028.) A key of
`START_HERE`, `ORIENTATION` or `ORIENTATION_QUESTIONS` that names no topic file is passed over, since the tests' corpora
have topic files of their own, and a test that reads this repository's skill fails it. For
who-the-requirement-applies-to it names the page's two terms, applicable individual and specified excluded individual,
and the rows that define them. Then comes "Start here": one list item for each group of the topic file that holds a
start-here row, its text the group's `##` heading and a colon, and under it a link to each of those rows, named by its
identifier with spaces for hyphens. Both follow the topic file's order, and the list adds no heading of its own. A
page with no start-here row has no Start here section. (Added 2026-12-26; decision record 0036, which takes 2.8a's
call 9.) A topic's start-here rows are at most 20, picked by the rule of decision record 0036, which supersedes
decision record 0006's in part. First come the rows 0006's rule picks, then any row a call of the owner adds by
name. Then come rows from the lists, in the Done entries of the increments that wrote the topic's rows, of the rows
where a wrong answer costs a person most, leaving out a row a list names only because a review changed it: one for
each of the topic file's groups that has none yet, in the file's order, then a second for each, and so on, until the
page holds 20 or the lists run out. A group's rows come in increment order, and within an entry in that entry's
order; a row named twice keeps its first place. A row a list names as one of its items, or beside one with "with", is
taken, and a range of rows a list names only as defining another row's terms is left out. A row another topic's file
holds is never one, and the generator refuses it. (Added 2026-12-26; decision record 0036.) The build stops when a
topic names more than 20 start-here rows or names one twice, `START_HERE_MAX_ROWS` in
`scripts/review_pages/constants.py` holding the 20. (Added 2026-12-27; decision record 0036, and the close-out's
second review, R2-4.)

Each row shows its identifier as the heading, the rule, the citation linked to the official text, whether a state can
choose differently, which way an error would cost a person, who checked it and how, and links to comment on it and to
the full row in the extract. A row with a Source written `not stored, <URL>` shows, after its citation, the line
"Source, not stored yet:" and that address, linked, once for each such Source. Where a state can choose, it takes
two lines, "Can a state choose differently? Yes. The state chooses ..." and "If the state has not chosen: ...". In
those two lines every word that is a row's identifier links to that row, and the first "open question" in each
links to the open questions page; the row's text is unchanged. After whether a state can choose comes the line
"Waits on the open question:" and a link to the question, its title as the link's words, at the anchor GitHub gives
its title on the open questions page, once for each question still open whose Raised names the row, in the order of
`open-questions.md`; a question moved to the state facts or answered by a published source gives no such line. (Added
2026-12-26; decision record 0036, which takes 2.10's call 3.) "If this row were wrong:" says "a person on Medicaid
could do less than the rules ask of them." for `dangerous`, "a person on Medicaid could do more than the rules ask of
them." for `burdensome`, and "only a citation, a date or context would be off." for `neither`. "Checked:" puts the
Verified value in words, such as "2026-10-19 by an AI agent reading the stored text.", and a state fact's `checked`
value in the same words.

A CFR citation of title 42, 28, 44, 29, 34, 45 or 26 links to its section on eCFR's current section page for that
title, so `28 CFR 35.108`, which 42 CFR 435.554(a) incorporates, links as a 42 CFR citation does, and so do
`29 CFR 500.20(s)(1)`, `34 CFR 99.30(a)`, `45 CFR 92.205` and `26 CFR 1.61-2(b)`, whose section number runs past its
hyphen; a citation of any other title stays text. (Corrected 2026-12-08: said "title 42, 28
or 44" and "such as 29 CFR, stays text"; delivery plan, 2.5a's item on the citation links.) (Corrected 2026-12-19: said
"title 42, 28, 44 or 29", "and so does" and "such as 34 CFR, stays text"; delivery plan, 2.6b's item
on the links.) (Corrected 2026-12-19: said "title 42, 28, 44, 29 or 34" and "and so do `29 CFR 500.20(s)(1)` and
`34 CFR 99.30(a)`"; delivery plan, 2.6d's item on the links.) (Corrected 2026-12-25: said "title 42, 28, 44, 29,
34 or 45", "and `45 CFR 92.205`" and "any other title, such as 26 CFR, stays text"; delivery plan, 2.5f's item on the
links.) One that names a
paragraph, such as `42 CFR 435.558(a)(1)`, links to that paragraph, at the fragment `#p-` followed by the section and
paragraph percent-encoded: `#p-435.558%28a%29%281%29`. A range links to its first paragraph. (Added 2026-12-14: an item
of the definitions in 42 CFR 435.557(a), such as `42 CFR 435.557(a)(vii)`, links to (a) itself, `#p-435.557%28a%29`,
since eCFR gives those items ids by the defined term and none by the item's number; full review 2026-12-14, mechanism
R2-1.) A Citation naming stored CMS guidance by the words `GUIDANCE_SOURCE` in `scripts/review_pages/constants.py` keys,
such as "CMS MAGI Verification Plan Supplement for community engagement", links, as a CMS letter does, to the address
the manifest cites for its stored copy, or, where it cites none, to the first address it records the copy as served
from; a document not keyed there, or keyed to a path with no manifest entry, stays text. (Added 2026-12-19; delivery
plan, 2.6b's item on the links.) So does a key followed by a letter, digit, underscore or hyphen, and a letter's
number followed by one, since those are other words, and a test that reads this repository's manifest fails a key
whose path has no entry there. (Added 2026-12-27; decision record 0036, which takes 2.8a's call 8.)
Every CFR and Federal Register citation in an open question's text is linked the same way. So is a
section of title 42's parts 400 to 499 listed bare straight after a 42 CFR reference, and not after a 28 CFR one, as
431.221 and 431.231 are in "42 CFR 431.211, 431.221 and 431.231", and a section-sign reference to such a section, such
as `§ 431.206(c)(2)`, where the question's text names 42 CFR and no other title. A paragraph alone, such as the (c)(3)
in "§ 431.206(c)(2), (c)(3) or (c)(4)", stays text, and so does any Colorado section. Colorado's draft 10 CCR 2505-10
8.100 links to the address the manifest records for the stored draft. A citation of CMS's letter SMD 26-001 or
SMD 26-006 links to the address the manifest records for the stored letter, and a letter not stored stays text.
(Added 2026-12-02.) A citation of a CMS Medicaid and CHIP FAQ by its address, `medicaid.gov/faq/<date>/<number>`, the
date written YYYY-MM-DD, links to the address the manifest cites for the stored copy of that number,
`docs/domain/sources/cms/faq-<number>-<date>.html`, or, where it cites none, the first address it records the copy as
served from. The copy is found by the number, not by the date in the address, and where the manifest holds more than one
copy of a number, the last it lists is linked. An FAQ not stored, or an address in an open question's text or a Note,
stays text. (Added 2026-12-15; full review 2026-12-15, mechanism R2-3.)
A citation of the Social Security Act links to the
section's page in SSA's Compilation, whatever paragraph it names: `SSA 1614` to
https://www.ssa.gov/OP_Home/ssact/title16b/1614.htm and `SSA 1902` to
https://www.ssa.gov/OP_Home/ssact/title19/1902.htm; a citation of any other section of the Act stays text. A citation of
42, 50, 26, 7, 20 or 29 U.S.C. links to the address the manifest records for the stored copy of its section in
`docs/domain/sources/govinfo/`, whatever paragraph it names, so `42 U.S.C. 1396a(a)(10)(A)(i)(I)` links to the stored
copy of section 1396a. A section's number may carry a letter, lower case or capital, and its copy is found by the
number in lower case, as the stored copies' names give it, so `26 U.S.C. 45R(d)(5)(B)` links to the stored copy of
section 45R. (Added 2026-12-08; delivery plan, 2.5a's item on the citation links.) A section not stored, or a citation
of another title, stays text, and so does a U.S.C. citation
in an open question's text, as a Social Security Act citation does. Where a citation names an edition, "United States
Code, <year> Edition", a U.S.C. part links only a stored copy of that edition, and stays text where that edition of
its section is not stored; where it names none and the manifest holds more than one edition of a section, the one last
in the manifest's path order, the latest, is linked. (Added 2026-12-01; full review 2026-12-01, mechanism R2-6.)
(Corrected 2026-12-27: said "Where the manifest holds more than one edition of a section, the one last in the
manifest's path order, the latest, is linked."; decision record 0036, which takes 2.5b's call 4.) In a citation
that names the docket number of Massachusetts v. Oz, 1:26-cv-12962, each `docket entry <n>` links to the address its
RECAP copy in `docs/domain/sources/courts/`, the copy the rows cite, was fetched from, that copy's manifest
`served_url`, since the address the manifest cites for each RECAP copy is the case's docket page; govinfo's copy of
entry 147, a source of its own, is not the one linked; an entry not stored, such as entry 142, stays text, and so does
an entry of a case whose entries are not stored. A part of a citation links at most one citation, so each docket entry
stands in a part of its own, as it does in every row's Citation. A citation links to the current official text, while
each row was checked against the stored copy its Verified date names. The two can differ once the text is amended.

Every row, open question and state fact has three comment links, each carrying its name: the GitHub issue form, the
Google Form pre-filled through its question "Which row, state fact or open question?", and email to
policy@hourkeep.app. A row's name is its identifier, an open question's is its title, and a state fact's is its state
and row, such as `co: hearing-request-window-at-most-90-days`, which the fact shows before its Comment line. The
landing page links the Google Form without a name. A state fact's note follows its list, folded in a collapsed
"Notes for checking" block. The state facts page opens by defining the three statuses, then says "A part of a fact,
such as what a period counts from, may be not published while the rest is known."

A fact that holds `choice` shows, straight after its value, the line "Which of the two rows:", which names both of
the pair's options in words, each with a link to its row, such as "the state sends the notice with the renewal form"
and "the state sends the notice after the renewal form", joined by ", or ", and then "The state's choice:" and the
words of the row the state takes, or `not published` or `not applicable`. The words for each row sit beside its
identifier in `CHOICE_PAIRS`, because the fact's name gives the pair's first row whichever the state takes, and each
row's words follow "the state", so they are written as "sends the notice with the renewal form".

The open questions page groups the questions by why each is open, with conflicts first, since each of those has two
sources that say different things (Added 2026-12-10: apart from the questions holding a working answer, which have a
group of their own whatever their reasons; full review 2026-12-10, corpus R3-2.); the owner decided that order on
2026-10-22. Its opening paragraph says so. Each
group is a `##` heading with one sentence under it, and each question a `###` heading: a question holding a plain
question shows it, with its title's anchor inside the heading, as set out below, and any other its title unchanged, so
its anchor and the name it is commented under, its title, stay the same. (Corrected 2026-12-16: said "each question a
`###` heading with its title unchanged"; decision record 0028.) A question goes in the first of these groups that fits
it, and so in exactly one: "Moved to the state facts" if it holds `Moved`; "Answered by a published source" if it holds
`Answered` (Added 2026-12-09; decision record 0022.); "Open, with a working answer HourKeep acts on" if it holds a
`Working answer`, whatever its reasons (Added 2026-12-10; decision record 0023.); "Where the sources conflict" if its
reasons include `the sources conflict`; "Waiting on a choice a state has not published" if they include `it turns on
a choice the state has not published`; "Questions about the federal rule" if its Who can answer starts with `CMS` (Added
2026-12-23: or with `a policy person`; full review 2026-12-23, cold reader R5-1.);
and "Questions about a state's own rules" otherwise. Its reasons are read as the checker reads them. The page shows
the conflicts, then the federal rule, then a state's own rules, then a state's choice, then the questions holding a
working answer (Added 2026-12-10; decision record 0023.), then the questions a published
source answers (Added 2026-12-09; decision record 0022.), then the moved questions,
last, and leaves out a group with no question. Within a group the questions keep the order of `open-questions.md`.
When the moved group is there, the opening paragraph adds "The last group holds questions whose part moved to the
state facts, each under its old title.", and the group's sentence is "These were open questions. Each is now a state
fact, named under its old title, and comments on it go to the fact. The date beside each is the day HourKeep moved it
to the state facts." (Added 2026-12-26: the sentence on the date; decision record 0036, which takes 2.9's call 2.)
When the answered group is there, the opening
paragraph adds, before the moved group's sentence, "A group after the open questions holds questions a published source
now answers, each under its old title.", and the group's sentence is "These were open questions. A published source now
answers each, named under its old title. The date beside each is the day HourKeep marked it answered." (Added
2026-12-09; decision record 0022.) (Added 2026-12-26: the sentence on the date; decision record 0036, which takes 2.9's
call 2.)
When any question holds an understanding or a working answer, the opening paragraph adds, before the answered group's
sentence, "A group after the other open questions holds those on which HourKeep acts on a working answer until a
published source settles them, whatever their reasons, so a question whose sources conflict may stand there. A working
answer is what HourKeep does meanwhile, and an understanding is what HourKeep's maintainer understood CMS to say where
CMS did not publish it. The date beside each is the day the maintainer approved its words. CMS has published neither,
neither answers the question, and anyone who can confirm or correct one can comment on it.", and the group of the
questions holding a working answer has the sentence "These are still open. Until a published source settles each,
HourKeep acts on the working answer shown, which its maintainer approved and CMS has not published." (Added 2026-12-10;
decision record 0023.)

Every date the page shows in a question's text is written month first, with the month spelled out, as
`docs/content-standard.md` writes dates for people, so 2026-12-09 becomes December 9, 2026. That reaches Why it is
open, Who can answer, the summary and the plain working answer, each understanding and its event, the working answer,
the next step, an answered question's date and Note, and a moved question's date. A question's title, the plain
question shown as its heading, and a Source's path and quoted words keep their words. So does a date inside double
quotes, a quotation, straight or curly as the checker's `QUOTATION_MARKS` has them, a curly opening mark closed by a
curly closing mark, where a straight mark just after a letter or digit, such as an inch mark, or a mark nothing
closes, opens none; a date with a letter, digit, underscore, hyphen, slash or full stop just before it, or with a
letter, digit, underscore, hyphen, or a full stop and a letter, digit or underscore, just after it, which is part of a
word, a path or an address, such as `cib-2026-11-18.txt`; and a date that is no day. (Added 2026-12-26; decision
record 0036, which takes 2.9's call 2 and 2.10's call 8.)

A moved question shows its old title as its heading and, in place of Why it is open, Who can answer and Rows it holds
up, the line "Moved on <date> to the state fact `<state>: <row>`", its date written month first (Corrected
2026-12-26: said "Moved on YYYY-MM-DD"; decision record 0036, which takes 2.9's call 2.), and three comment links that
carry the fact's
name, so a comment filed under the old title can still be matched and a new one goes to the fact. The fact's name is
text and not a link, there and in Why it is open.

An answered question shows its old title as its heading and, in place of Why it is open, Who can answer and Rows it
holds up, the line "Answered on <date>", its date written month first (Corrected 2026-12-26: said "Answered on
YYYY-MM-DD"; decision record 0036, which takes 2.9's call 2.); each Source, its path and line linked to that line of
the stored copy and
followed by its quoted words; the line "Rows the answer changed or added:" with each row its Rows names linked, or its
value as it stands where it names no row, such as `none`; its Note, its CFR and Federal Register citations linked as in
Why it is open; and three comment links that carry its title, so a comment filed under the title still matches. (Added
2026-12-09; decision record 0022.)

A question holding an understanding or a working answer shows its heading, its plain fields, Why it is open, Who can
answer and Rows it holds up as any open question does (Corrected 2026-12-16: said "shows its title, Why it is open";
decision record 0028.), and after them, each on a line of its own: each understanding, in the order it
stands, after "What HourKeep's maintainer understood CMS to say, not published by CMS (<date>, from <event>):"; the
working answer after "HourKeep's working answer, not published by CMS (<date>):", each date written month first
(Corrected 2026-12-26: said "(YYYY-MM-DD, from <event>):" and "(YYYY-MM-DD):"; decision record 0036, which takes
2.10's call 8.); "If this working answer were
wrong:" and a row's sentence for its Error direction word, as "If this row were wrong:" gives it; and the next step
after "What HourKeep tells a person to do:". Their CFR and Federal Register citations are linked as in Why it is open,
and a value not in the checker's form is shown as it is after its label. Then come three comment links that carry its
title. An understanding with no working answer is shown, so labeled, in its question's own group. (Added 2026-12-10;
decision record 0023.)

On `docs/review/open-questions.md` a question holding a plain question shows it as its `###` heading, the words a reader
sees. Inside the heading, before its words, stands an empty HTML anchor whose id is the anchor GitHub gives the record's
title: its words in lowercase, every character taken out but letters, digits, hyphens, underscores and spaces, and each
space made a hyphen, as `heading_anchor` in `scripts/review_pages/links.py` makes it today. So every link to the title's
anchor, the orientations' among them, is meant to keep finding the question, as the browser test checks. The section
then shows, each a paragraph: "In the record: " and the title, word for word; the summary; and, where the question holds
one, "HourKeep's working answer: " and the plain working answer. Then come the line "The record:" and the fields as the
page shows them now, through the comment links, which carry the title as before. Where a plain question is the title
word for word, the page shows the title as the heading, with no anchor and no "In the record:" line. The build stops
when a plain question's own anchor equals another question's title anchor or plain question anchor. (Added
2026-12-26: it stops too when two questions' titles have the same anchor, naming both; decision record 0036, which
takes 2.10's call 3.) It stops too, naming both, when a question's title, an answered or moved question's among them,
or a plain question shown as a heading has the anchor of one of the page's own headings, its title, "Open questions",
and the group headings, shown or not. (Added 2026-12-27; decision record 0036, and the close-out's second review.)
The page's opening
paragraph says what the plain question, the summary and the plain working answer are, that they rank below the record,
and that a comment names the question by its record title; the landing page's sentence on an open question's name says
the same. (Added 2026-12-16; decision record 0028.)

```
### <a id="<the anchor GitHub gives the record's title>"></a><the plain question>

In the record: <the record's title>

<the summary>

HourKeep's working answer: <the plain working answer>

The record:

- Why it is open: ...
```

The checker fails when `docs/review/` is not what the generator makes. If `docs/review/` is absent, the checker says so
and checks the rest, as it does for an absent skill.

## What has to be true of every rule

- It cites the highest source there is. Statute and regulation text come first, then the preamble, then agency
  guidance, then a secondary source. For household income, the raw § 435.603 text beats any summary of it.
- Where two sources conflict, the row cites both, says they conflict, and the question goes on the open questions
  list, unresolved. Six-month renewals are the first case: 42 CFR 435.916(a)(1), as the interim final rule reprinted it
  (91 FR 33480), still says every 12 months, while SSA 1902(e)(14)(L) makes it six months for most expansion adults
  from 2027, as SMD 26-001 explains.
- A court order that vacates, sets aside or enjoins a provision governs over the provision's text, within the order's
  reach, from the day it is entered until it is stayed, reversed or vacated, as decision record 0013 decides
  (`docs/decisions/0013-a-court-order-governs-the-text-it-sets-aside.md`). The row on the provision quotes the text as
  printed and cites the order, a `court` row says what the order did and whom it binds, from when and for how long,
  and the rule item says what is in force. Where the order does not state its reach, or the order and its memorandum
  differ, the row quotes each, picks neither, and the question goes on the open questions list. A ruling that upholds
  a provision changes no row, and the row's Note says so, with any appeal and any other suit still pending against the
  provision. Every row an order touches is rechecked on `court ruling`.
- It says whether it was verified, on what date, and how. Anything unverified says `Verified: no`.
- It names what would make it wrong.
- When it is corrected, every copy of the old claim in `docs/domain/` and in the skill is found and fixed in the same
  change. The stored sources and the research records are left out of that search. Both are kept as they were: the
  June 3 printing still carries the page numbers the correction replaced, and the research quotes the errors it found.

## What it will not do

- Write app code, or decide how the app loads these facts.
- Cover states beyond the federal default and Colorado. Values the research checked for other states stay in the
  dated research records and go into none of the corpus's own files, as the owner decided on 2026-10-22 (decision
  record 0006).
- Answer the open policy questions the research raised. They go into `docs/domain/open-questions.md`, each addressed to
  whoever can answer it: CMS, Colorado's HCPF, or a policy person.
- Add SNAP facts beyond what the SNAP awareness questions need.
