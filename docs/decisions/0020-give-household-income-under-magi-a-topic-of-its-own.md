# 0020. Give household income under MAGI a topic of its own

Date: 2026-12-08

Status: Accepted on 2026-12-09, decided by the owner

## Context

Decision record 0015 splits topic 2.5, monthly income, income counted as work hours, and seasonal workers, if the
inventory taken before its first row passes 64 rows. The halves are 2.5a, the income routes, § 435.552(a)(6), (a)(7),
(e)(2), (f) and (g), with 29 U.S.C. 206(a)(1)(C), 26 U.S.C. 45R(d)(5)(B), 29 CFR 500.20(s)(1) and § 435.603(h)(3); and
2.5b, household income under MAGI, § 435.603(b)'s definitions and (d), (e) and (f), with the sections of the Internal
Revenue Code they bring in. That split needs no further record. The inventory of 2026-12-08 came to 103 candidate rows,
53 regulation, 25 preamble and 25 statute, or 63 if every candidate it marks as one that may fold does: 40 in 2.5a and
63 in 2.5b. So topic 2.5 splits along 0015's line.

The plan has the second half of a split topic add its rows to the first half's topic file and review page: 2.3b added
its rows to 2.3a's, and the plan's 2.6b section has 2.6b add its rows to 2.6a's. For topic 2.5 it names one topic file,
`references/income-and-seasonal-work.md`, and one review page, `docs/review/income-and-seasonal-work.md`. Decision
record 0016 lets a topic file run to 800 lines, rules out shortening a rule item to fit, and has a decision record split
a topic file before it would pass 800. Decision record 0019 split topic 2.7's file that way and said that a topic past
800 lines later is split the same way, by a record of its own. The checker allows each topic one topic file, so a topic
file splits only with its topic.

How many lines topic 2.5's file would take turns on how long its rule items run. The seven topic files hold from 4.3 to
11.8 lines a rule item, by `wc -l` and a count of their items on 2026-12-08. At those rates 103 items take 447 to 1,219
lines; at the two most recent, topic 2.7's 8.15 and the renewals topic's 11.83, they take 839 and 1,219. Topic 2.7's
file reached 788 lines after its build and before its review, and that review's fixes would have taken it past 800
(0019). 2.5a's own file, after its review's fixes, holds 34 rule items in 307 lines, 8.0 lines an item below a 35-line
opening, by `wc -l` and a count of its items on 2026-12-08; its review added 40 lines to the 267 its build wrote. At
that rate 2.5b's 63 candidates take the one file to about 811 lines, and to about 735 if 2.5b folds as 2.5a did, 34
rows from 40, before 2.5b's own review lengthens it.

The two halves answer different questions. 2.5a's rows say how income can meet the requirement: $580 a month, a
seasonal worker's average over the preceding 6 months, and income counted as hours of work. 2.5b's rows say whose
income is in a person's household and what counts as income: the household rules of § 435.603(f), what (d) and (e)
count and leave out, and the Code's modified adjusted gross income, gross income, unemployment compensation, social
security benefits and filing threshold.

## Decision

The rows increment 2.5b writes, on household income under MAGI, become a topic of their own, titled "Household income:
whose income counts, and what counts as income". Its `##` heading goes in the extract after topic 2.5's rows, with
2.5b's rows under it; its topic file is `references/household-income.md`, holding their rule items; and its review page
is `docs/review/household-income.md`, with start-here rows chosen by decision record 0006's rule and an orientation.
`SKILL.md`'s Topics list gains its item.

Topic 2.5 keeps the plan's title, "Monthly income, income counted as work hours, and seasonal workers", its topic file
and its review page, and holds 2.5a's rows. Each topic's opening points to the other. 2.5a and 2.5b stay two increments
under decision record 0015, each with its own plan section, review, fresh-session question and Done entry.

## Consequences

Decision record 0006's topics, nine since 0019, become ten. 0006 is superseded in part, for its list of topics, and its
status names this record, as it names 0019. The plan's 2.5b section gains a dated mark citing this record, and so does
any sentence in the plan or the epic design that counts the topics as nine or gives 2.5b's rows topic 2.5's file and
page.

Nothing is renamed or moved: 2.5a's rows stay under topic 2.5's heading, in its topic file and on its review page.
2.5a's rows quote in their Notes the parts of § 435.603 that 2.5b rows, under decision record 0015's third exception,
and 2.5b's rows quote § 435.552(f)(2) and (g)(2), which bring § 435.603 in. The skill's description gains no words for
the new topic, since the words 2.5a adds, "or enough income", name its subject. Once 2.5b's rows carry the four entries
of `what-matters-most.md` section 12 on household income, every entry of that section is a row, so 2.5b points the
section, as the plan's mark of 2026-12-01 gives it to the topic that lands last.

Topics 2.6a and 2.6b, sized at 75 rows or more in all, share one topic file in the plan. If 2.6a's inventory projects
that file past 800 lines, a record of its own splits it the same way.

## Alternatives considered

Deciding after 2.5a lands, with the lines its rule items take. 2.5b's file could then be projected from a measured
rate rather than an estimate, but a file that came in under 800 at 2.5b's start and passed it in 2.5b's review would
split in the middle of a build, as topic 2.7's did under 0019, and the openings, orientation and start-here rows would
be written twice.

Keeping one topic and raising the limit past 800. Decision record 0019 set this aside: a session reads a long file in
parts, and a file past 800 lines is more likely to be read in part.

Fewer rows on § 435.603 and the Code, by folding subparagraphs or citing provisions in Notes. That changes decision
record 0015's rule, and would leave conditions a person's household income turns on, such as who must file a return
under 26 U.S.C. 6012(a)(1), in Notes that no rule item restates.
