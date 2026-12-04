# 0019. Give renewals every 6 months a topic of their own

Date: 2026-12-03

Status: Accepted on 2026-12-03, decided by the owner

## Context

Decision record 0016 lets a topic file run to 800 lines, never shortens a rule item to fit, and has a decision record
split a topic file before it would pass 800. Topic 2.7, "Which months are checked, how often, and when the requirement
starts", is built in three increments under decision records 0015 and 0018: 2.7a, which months are checked and when
the first check comes; 2.7b-1, the good faith effort exemption and the hold harmless period; and 2.7b-2, renewals every
6 months under SSA 1902(e)(14)(L) and CMS's letter SMD 26-001, built and not yet reviewed. On 2026-12-03 its topic
file, `.kiro/skills/medicaid-community-engagement/references/which-months-and-when-it-starts.md`, holds 91 rule items
in 788 lines: an opening of 25 lines, 2.7a's 35 items in 277 lines, 2.7b-1's 26 in 194 and 2.7b-2's 30 in 292, counted
by script from the group headings each increment wrote.

Reviews lengthen what they review. 2.3a's fixes added 9 rows and 2.3b's review 2, by their Done entries, and 2.7b-1's
fix loop added three open questions and longer rule items to this file. With 12 lines left, 2.7b-2's fixes would take
the file past 800.

The checker holds each topic file's title to the text of one `##` topic heading of the extract, and allows each topic
one topic file (`scripts/corpus_check/skill.py`, lines 211 and 214). So a topic file splits only with its topic: a new
`##` heading in the extract, its own topic file and its own review page. Decision record 0016 weighed that for topic
2.3 and set it aside, since it "would change decision record 0006's eight topics and rename the heading and files
increment 2.3a committed".

## Decision

The rows increment 2.7b-2 writes, on renewals every 6 months, become a topic of their own, titled "Renewals every 6
months, from 2027". Its `##` heading goes in the extract after topic 2.7's rows, with 2.7b-2's rows under it; its topic
file is `references/renewals-every-6-months.md`, holding their rule items; and its review page is
`docs/review/renewals-every-6-months.md`, with start-here rows chosen by decision record 0006's rule and an
orientation. `SKILL.md`'s Topics list gains its item. Topic 2.7's file keeps 2.7a's and 2.7b-1's items, about 500
lines, and its opening and Topics item point to the new topic.

Nothing committed is renamed or moved: topic 2.7's heading, topic file and review page keep their names, and 2.7b-2's
rows are uncommitted. 2.7b-2 stays one increment, with one review and one Done entry. Its fix loop makes the move as
its first item, before any fix that lengthens a rule item, and its fix checks check that the move changed no row's or
item's words.

## Consequences

Decision record 0006's eight topics become nine. 0006 is superseded in part, for its list of topics, and its status
names this record, as it names 0007 and 0017. The plan's 2.7b-2 section gains a dated mark citing this record, and so
does any sentence in the plan or the epic design that counts the topics as eight.

The skill's description gains no words, since "the 2027 renewal changes" names the subject. Increment 1's four rows on
SMD 26-001's two paths for renewals already scheduled in 2027 stay in the topic on notices of noncompliance and fair
hearings, and the new topic file points to them, as topic 2.7's does now.

A topic past 800 lines later is split the same way, by a record of its own.

## Alternatives considered

Raising the limit past 800 for this file. A session reads a long file in parts: in 2.7b-1's fresh-session runs of
2026-12-02, one model read this file, then 492 lines, in two reads of 250 lines each, and a file past 800 lines is
more likely to be read in part.

Giving 2.7b-1's rows on the exemption and the hold harmless period a topic of their own instead. They are committed,
they sit between 2.7a's rows and 2.7b-2's, and 2.7b-1's Done entry cites their lines.

Shortening rule items to stay under 800, which decision record 0016 rules out.
