# 0022. Record an open question that a published source answers

Date: 2026-12-08

Status: Accepted on 2026-12-09, decided by the owner; superseded in part by 0036, for how the open questions page writes
a date

## Context

The Formats in `docs/epics/0001-policy-corpus/design.md` give an open question in `docs/domain/open-questions.md` one
form while it is open: a `###` heading in plain words, then `Why it is open`, which starts with one or more of four
reasons, `Who can answer`, `Raised`, a `Source` for each source it rests on, and an optional `Note`. They give one other
form, for a question whose part moved to the state facts under decision record 0006: the heading kept and a single
`Moved` line in place of the fields. They give none for a question a published source answers. The checker fails a
question that lacks a required field or starts `Why it is open` with anything but the four reasons, and it fails a row
whose Rule or Note says "open question" if no question's `Raised` names that row. It does not check that a question's
Source quotes words on its cited line.

On 2026-12-08 a read-only pass checked each of the 61 open questions against the stored sources and against published
federal texts the corpus had not stored. It found 5 that a published source answers, by its reading: three on
retroactive coverage, by CMS's informational bulletin of 2026-11-18 and the slide deck with it; the date the new
6-month period begins on the first path of CMS's letter SMD 26-001, by CMS's slide deck on section 71107 of Public Law
119-21; and the question on a veterans' work program, by 7 CFR 273.24(a)(3)(iv). It found 13 more that a published
source narrows without answering. The other 43 stay open. None of these sources was stored, and no build or watch check
had read the page that links most of them, medicaid.gov's page on the Working Families Tax Cut legislation.

An answered question cannot simply be deleted. Rows name it by its title, the review pages' orientations link to its
anchor, and a comment filed on GitHub, through the Google Form or by email carries its title. Nor can it stay in the
open form: the open questions page would list as open what a published source answers.

## Decision

A question a stored source answers keeps its `###` heading in `open-questions.md`, unchanged, and in place of its
fields holds these, in this order:

```
- Answered: YYYY-MM-DD
- Rows: <identifier>, <identifier> (or: none)
- Source: <stored source path>:<line> "<words on that line>"
- Note: <what the answer is, and what it leaves open, if anything>
```

`Answered` gives the date the question was marked. `Rows` names each row the answer changed or added, or says `none`.
`Source` comes once for each stored source the answer rests on, in the form of a row's Source, and at least once. The
`Note` is optional and says in one or two sentences what the answer is and what it leaves open.

A source answers a question only where it answers the whole question and governs on it under the skill's Precedence.
For a question open because the sources are silent, or because the answer may be in a provision the corpus has not
stored, that is a published text a row may cite. For a question open because the sources conflict, it is only a source
that governs over both sides, such as a correction notice, a final rule, or a court order within its reach; guidance
that takes one side narrows the question and does not answer it. A question about a state's own choice is not marked
answered: when the state publishes the choice, its part moves to the state facts, as decision record 0006 says. An
answer that is not published does not count, since no reader can open it to check it.

A question a source answers in part stays open in its present form, and its `Why it is open` ends with a sentence in
the form `Narrowed on YYYY-MM-DD by <stored source path>:<line>: <what it settles>.`, so that the review page, which
shows `Why it is open` and not the Note, says what was settled and where.

In the change that marks a question answered, each row that named it as open is corrected to say it is answered, with
the source: a row on main takes a dated `Corrected:` in the Formats' form, and a row the change adds cites the source
itself. A question marked answered that a later source unsettles goes back to the open form by a dated correction, its
Note saying when and why.

## Consequences

The Formats in the epic design change in three places: the paragraph on `open-questions.md` gains the answered form and
the narrowed sentence; the checker's list gains the checks below; and the section on the review pages gains a group.

The checker accepts the answered form as it accepts `Moved`: the four fields in order, `Rows` and `Note` once at most
and `Source` at least once, and nothing else. It fails an `Answered` value that is not a real date; a `Rows` word shaped
like an identifier that names no row; and a `Source` whose path is not in the manifest or whose quoted words are not on
the cited line, joining lines as a row's Source check does. That last check is new for open questions; the open form
keeps its present checks. A narrowed sentence is checked for a real date and a path in the manifest. The checker's
tests come first, one for each failure, with fixtures in the tests' own repositories.

The open questions page gains a group, "Answered by a published source", after the groups of open questions and before
the moved questions, whose sentence says these were open questions and a published source now answers each, named under
its old title. Each shows its title as its heading, so its anchor and the name it is commented under stay the same; the
line "Answered on YYYY-MM-DD"; its Sources linked as other citations are; its Rows, each linked; its Note; and its
three comment links. The page's opening paragraph names the group when it is there.

The descriptions of `open-questions.md` as holding questions nobody has answered, in `AGENTS.md`'s section "This
repository" and in the skill's `SKILL.md`, say that the file also keeps, under their old titles, the questions since
answered or moved. A count of open questions leaves out the answered and the moved.

The change that first applies the form stores the sources the pass found, rechecks each of the 5 answers against its
stored source, marks those that hold, gives each of the 13 narrowed questions its sentence, corrects the rows that
named them, and has a full review. Its count may differ from the pass's, since the pass's verdicts are leads: two of
the 5, on retroactive months from 2027 and on a work program for veterans, are open because the sources conflict, so
each is answered only if its source governs over both sides, and is narrowed otherwise. The change is increment 2.9 of
epic 0001, run before 2.5b in the order of work the owner set on 2026-12-08, its plan section written on its own
branch with this record.

## Alternatives considered

Deleting an answered question. Rows, orientations and filed comments name it, and the record of what was asked and how
it was answered would go with it.

Keeping it open with a Note saying what answers it. The page would still list it as open, and `Why it is open` would
have to give a reason it no longer has.

A file and a page of their own for answered questions. Every link to a question's anchor on the open questions page
would break, and one question's history would sit in two files; moved questions stay in place for the same reason.

Counting an answer that is not published. A reader could not open it, and the skill's Precedence ranks only sources a
row can cite.
