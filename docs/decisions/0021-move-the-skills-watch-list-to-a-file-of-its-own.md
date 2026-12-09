# 0021. Move the skill's watch list to a file of its own

Date: 2026-12-08

Status: Accepted on 2026-12-09, decided by the owner

## Context

The epic design's Formats hold the domain skill's main file, `.kiro/skills/medicaid-community-engagement/SKILL.md`,
under 500 lines, as the Agent Skills specification recommends ("Keep your main `SKILL.md` under 500 lines. Move
detailed reference material to separate files.", quoted in decision record 0016), with about 1,500 words as a target
the checker does not count. The checker fails the file past 500 lines (`SKILL_MAX_LINES` in
`scripts/corpus_check/constants.py`) and requires its headings `## Topics`, `## Precedence` and `## Watch list` once
each. Decision record 0016 kept the 500 when it let a topic file run to 800.

`SKILL.md` has grown with each increment, by `wc -l` at each commit: 214 lines at increment 2.3a, 240 at 2.3b, 246 at
2.4, 290 at 2.7a, 373 at 2.7b-1, 421 at 2.7b-2 and 480 at 2.5a, committed as 41dfa40. Of those 480 lines, 384 are the
watch list, its heading included: 23 items, 4,747 words and 39,292 bytes of the file's 48,421. The 96 lines before it
hold 1,396 words. Each item names an event or a date and every row it could change, and carries dated notes of each
check made against it, so the items grow as rows are added. Increments 2.9, on the open questions, which the owner added
to the epic on 2026-12-09, 2.5b, 2.6a, 2.6b and 2.8 remain in this run, then increments 3 to 5; at the last three
increments' pace of 48 to 83 lines each, the file passes 500 in the next of them.

A session that loads the skill reads `SKILL.md` whole. The topic files are read only when a question falls in their
topic. The watch list serves two readers: a session maintaining the corpus, which must know which rows an event could
change, and a session answering about a court case, a rule or guidance still to come, or a date.

## Decision

The watch list's items move, word for word, to a file of their own, `watch-list.md`, in the skill's folder beside
`SKILL.md`. It goes there rather than in `references/` because every Markdown file directly in `references/` is a topic
file, linked from `## Topics` and titled by a topic of the extract.

`SKILL.md` keeps its `## Watch list` heading. Under it a short paragraph says what the list holds, links the file, and
says that a session reads it before answering a question on a court case or order, a rule, correction or guidance still
to come, a State's election or CMS's approval of one, or a date the skill names, and before changing any row. The
Formats' sentences on the watch list's items, that each is a date or an event with the rows it could change and that an
item is taken out once its event has come and been dealt with, apply to the file. The checker keeps counting `SKILL.md`
against 500 lines, and checks that the file exists and that `## Watch list` links it, tests first.

The move is a change of its own, after increment 2.5a lands and before increment 2.9, on the open questions, and 2.5b's
skill item, with a narrow review of the move and a fresh-session test of a question the watch list bears on.

## Consequences

`SKILL.md` falls to about 100 lines and about 1,500 words, within the Formats' limit and near their target, and a
session that loads the skill reads about 9,600 bytes of it in place of about 48,400. A session answering about a court
case or a date must open one more file. The skill's Precedence still names the order of 2026-10-29 in Massachusetts v.
Oz and what it vacated, and the topic file on medical frailty opens with what the order leaves in force, so the facts a
person's answer turns on stay in files a session already reads (an inference from where those facts stand today).

The epic design's sentences on `SKILL.md` and its table of files take dated corrections naming this record. The plan
mentions the skill's watch list in many increments; one dated mark in its standing constraints says that from the move
those mentions mean the file, rather than a mark on each.

## Alternatives considered

Raising `SKILL.md`'s limit past 500. It departs from the specification's figure, and the file is read whole every time
the skill loads, so every line added costs every session.

Shortening the watch list. Its rule already takes an item out once its event has come and been dealt with, and few have
been: the dates passed so far, such as the last day for a motion under Rule 59(e) in Massachusetts v. Oz, still wait on
RECAP, which runs days behind the court. Dropping the dated notes of each check would take the record of what each
check found out of the skill, where a session reading a row's watch item looks for it.

Putting the file in `references/`. It would need the rules that every file there is a topic file linked from
`## Topics` and titled by a topic of the extract to make an exception, in the Formats and the checker.
