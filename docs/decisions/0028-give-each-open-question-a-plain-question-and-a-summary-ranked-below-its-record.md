# 0028. Give each open question a plain question and a summary, ranked below its record

Date: 2026-12-16

Status: Accepted on 2026-12-16, decided by the owner

## Context

The open questions in `docs/domain/open-questions.md` are written to be checked. Each is a `###` heading, which the
Formats in `docs/epics/0001-policy-corpus/design.md` call "plain words", followed by fields that quote and cite the
stored sources. By the measure this record sets out below, run on main at 3695de3 on 2026-12-16, the titles of the 83
questions still open run from grade 4.8 to 25.2. 46 of them measure above grade 12, 31 run past 22 words, the longest to
49, and 39 hold a section sign or a citation. Their `Why it is open` fields measure above grade 12 in 71 of the 83.

The owner, on 2026-12-14: "The open questions and the docs we have are, frankly, very hard to read. I mean, reading
level. I am a policy person, and these are even hard for me. I held off on sending anything to CMS because of this. ...
we don't need to go all the way to plain text, beneficiary levels". What he held off sending was the document for CMS
built on 2026-12-12 from the open questions page, which gives 60 questions under their titles and puts 8 of them first.
The orchestrator proposed a readable layer over the record, the record's fields left as they are and as the authority,
and a pilot of 8 questions, which took those 8. He answered: "I want to pilot, yes. And the timing seems like the right
slot. Grade 10-12 is fine by me for this. The actual app text itself will be lower, but for this it is fine."

The pilot ran in three passes on 2026-12-15. The first gave each question a summary of 2 to 4 sentences, and 6 of the 8
measured above grade 12. The owner, after reading it: "I think we should push harder to get toward grade 10, the harder
these are to read, the harder it will be to get answers. 10-12 is fine, but no higher than 12 for sure. I also think we
do need to keep our working answer in there, it helps convey a reasonable read of it. CMS can obviously overrule that.
And they layout and approach is solid, just need to address the points above." The second pass held each summary to 5
sentences of at most 22 words and added a labeled restatement of each `Working answer`. He answered, the same day:
"definitely reads much better, the only adjustment here is the actual questions/headers themselves, some of them are
just oddly hard to read, in particular the ones about notice and dates." He confirmed, "Yes keep it", that a restated
working answer leaves out a field's words on how CMS was understood on a call. The third pass added a plain question
above each title, and the orchestrator reworded 4 of the 8. By the same measure on 2026-12-16, the 8 plain questions
come to grade 9.1 to 11.8 at 18 to 23 words, against their titles' 9.8 to 16.8 at 14 to 34 words. The 8 summaries come
to 7.2 to 11.9, each of 5 sentences and none of more than 22 words, and the 7 restated working answers to 8.1 to 11.3.

The pilot weighed two ways to put a plainer question in front of a reader. One rewrites the titles. By the
orchestrator's count on main on 2026-12-15, each of the 8 titles appears 9 to 23 times across 5 to 9 tracked files. The
open questions page's anchors, which GitHub makes from each heading, are the targets of 67 links, to 59 questions, from
the topic pages' orientations, by `git grep -o` on main, and a comment filed on GitHub, through the Google Form or by
email carries the title it was filed under. The other way puts a plain question above the title and keeps the title. The
orchestrator recommended the second. On 2026-12-16 the owner answered: "Yes this reads right. And going with your
recommendation the record title is fine."

## Decision

Each question in the open form, a narrowed one included, gains three fields, straight after its `###` heading and before
`Why it is open`, in this order, each one item of the question's list as every field is:

```
- Plain question: <the question in plain words, one sentence ending in a question mark>
- Summary: <what is unclear, what it changes for a person, and who could settle it>
- Plain working answer: <the question's Working answer in plain words, then the label sentence>
```

Every question in the open form holds `Plain question` and `Summary`, and holds `Plain working answer` where, and only
where, it holds a `Working answer`. A question holding `Moved` or `Answered` holds none of the three and keeps its old
title as its heading, so a comment filed under the title still matches. An open question taking the answered form under
decision record 0022 drops its three fields with its other open fields.

The three restate the title and the fields and are not the record. The title and the fields stay the authority, and the
three rank below them and below every row, as decision record 0023's working answers rank below every published source.
Where they differ, the fields win and the plain field is corrected. No row, rule item, state fact or working answer
rests on a plain field. A session answering a person names an open question by its title and relies on its fields. A
change to a question's title or fields revises its plain fields in the same change, or says why they still hold.

The plain question is one sentence of about 22 words and at most 24, with no section sign, citation, letter number, line
number, path or row identifier. It asks what the title asks, keeps every limit the title carries, and leans toward no
answer. The summary has 2 to 5 sentences of at most 22 words each, saying what is unclear, what it changes for a person
and who could settle it. The plain working answer has 2 or 3 sentences of at most 22 words each and restates the
`Working answer` field and nothing else. None of the three restates or draws on an `Understood` line or says anything
said on a call, and the summary does not draw on the `Working answer`. The plain working answer's last sentence is, word
for word: "This answer is HourKeep's own, not published by CMS, and gives way when CMS or another source publishes an
answer." Increment 2.11a writes each field's limits in full into the Formats.

Each of the three, measured alone, comes to at most grade 12.0 and aims at about grade 10, by the Flesch-Kincaid grade
level, counted as the pilot's script counts and moved into the checker as a module using Python's standard library only.
A grade is a ceiling, and whether a field reads easily is for review. Where a field cannot come to grade 12 with every
limit kept, the limit stays and the build puts the field to the owner at the lowest grade it reaches. If he accepts it,
it goes by its question's title, its field and the date into a list in `scripts/corpus_check/constants.py`, and the
checker warns of it rather than failing. The list starts empty.

The checker fails a plain field that is missing, misplaced or given where it does not belong, that breaks a limit the
Formats set on its sentences, words, grade, numbers, citations, paths, identifiers, dashes or label sentence, or that
shares a run of 6 words with a field it must not draw on. Only review can judge whether a plain field says what its
title and fields mean, keeps every limit, leans no way and reads on one read.

On `docs/review/open-questions.md` a question's plain question is its `###` heading, the words a reader sees. An empty
HTML anchor inside the heading, before its words, carries the anchor GitHub gives the record's title, so that every link
to the title is meant to keep finding the question; that it does is shown only by the browser test below. Under the
heading stand "In the record: " and the title, the summary, "HourKeep's working answer: " and the plain working answer,
then "The record:" and the fields as the page shows them now; a comment names the question by its record title. GitHub's
Markdown API, on 2026-12-16, renders the empty anchor inside a `###` heading with the `user-content-` prefix the file
view gives every heading's anchor. Whether a browser on github.com lands on it is untested, and the orchestrator tests
it once the owner has said to push; if a link does not land, the title stays the heading and the plain question becomes
the first line under it, as a fix with a dated mark.

Every question an increment adds in the open form carries its plain fields from its first commit. The review pages'
orientations, in `ORIENTATION` in `scripts/review_pages/constants.py`, are held to the same ceiling and aim by the same
measure, each row identifier counted as one word of one syllable, in increment 2.11b. The document for CMS is built
again from the committed page once 2.11a lands, outside the tracked files, each question under its plain question and
its record title; sending it is the owner's. Increments 2.11a and 2.11b of epic 0001 come after 2.6c and before 2.6b, so
2.6b's new questions and orientation follow this from their first commit.

## Consequences

No record is superseded. Decision record 0022's answered form, the moved form of decision record 0006 and the Formats,
and decision record 0023's understandings and working answers, their words and their rank, stay as they are.

The Formats take a dated mark naming this record in each of these places. The paragraph on `open-questions.md`
(`design.md:134`), whose list "starts with `- Why it is open:`", takes a correction, and a paragraph on the three
fields, their limits and their rank is added after 0023's. The checker's list gains the checks above. Under "The review
pages", the orientation's anchor sentence (`:654`), "whose anchor is the one GitHub gives the heading", takes a
correction to say it is the anchor GitHub gives the title, and so do the sentence that each question is "a `###` heading
with its title unchanged" (`:740`) and the one on what a question holding a working answer "shows" (`:780`). A paragraph
is added on how the page shows the three fields. The row of "Where things live" for `scripts/corpus_check/` names the
measure's module. Increment 2.11b adds the orientations' measure.

The plan's list gains 2.11a and 2.11b after 2.6c and before 2.6b, with a dated mark citing this record, and its standing
constraints gain, with a dated mark, the rule that every open question an increment adds or changes carries or revises
its plain fields in the same change. `SKILL.md`'s Precedence gains a sentence, with its dated mark, ranking the three
fields below their question's fields and every row. `AGENTS.md`'s description of `open-questions.md` says that each
question still open holds a plain question and a summary ranked below its record, with no dated mark, since `AGENTS.md`
keeps dated notes out of itself. `docs/content-standard.md`, under "The site and the review pages", gains a line that
the open questions page's plain fields aim at grade 10 and come to at most grade 12, for policy readers, while
HourKeep's screens aim at the sixth to eighth grade its line 58 sets; and its line 18, "When these readers need
different words, write for the person on Medicaid.", takes a dated exception for those fields, which are written for
policy readers. The checker's and the generator's own comments that describe an open question's fields, or how the page
shows a question, change with the code. Decision record 0012 makes a change to the standard the owner's, so that line is
his, and it is put to him by name when he is asked to accept this record.

A plain field can go stale when its title or fields change, and the checker cannot tell; review and the standing
constraint catch it. GitHub's own link beside each heading carries the plain question's anchor and breaks when the plain
question is reworded; every link HourKeep makes uses the title's anchor, which does not.

## Alternatives considered

- Rewriting the titles. Each rewrite sweeps 9 to 23 places, the Done entries keep the old words as history, and a
  comment or an outside link under an old title stops finding its question.
- Summaries with no plain question, as the second pass had. The owner found the headings "oddly hard to read" under
  summaries that read "much better".
- The title as the heading and the plain question as the first line under it. Every anchor stays with no HTML, and the
  reader meets the hard heading first. It is the fallback.
- The plain layer in a file or a page of its own. Each question would stand in two places, and a change to the record
  would have a second file to reach.
- The layer for every heading, answered and moved questions included. Nobody is asked to answer those, and a comment
  filed under one carries its old title.
- A reading level left to review. The first pass was asked for about grade 10 to 12 and came in above 12 for 6 of 8.
- Another formula. SMOG needs 30 sentences, more than a field holds, and Dale-Chall a word list the standard library
  lacks; the owner read the pilot by Flesch-Kincaid.
- A warning for a field over grade 12, rather than a failure. The owner's words are "no higher than 12 for sure".
- A date on each plain field, checked against its question's last change. It would catch a stale field, at the cost of a
  date in three more places and a check that reads git history.
