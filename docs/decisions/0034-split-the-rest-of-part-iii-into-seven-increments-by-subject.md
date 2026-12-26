# 0034. Split the rest of part III into seven increments by subject

Date: 2026-12-24

Status: Accepted on 2026-12-24, decided by the owner; superseded in part by 0035, for increments 2.5f to 2.5j

## Context

Decision record 0033 gave increment 2.5d the rest of part III of subchapter B of chapter 1 of the Code, beyond what
increments 2.5b and 2.5c row, with 26 U.S.C. 2(a), 2(b) and 7703, 26 U.S.C. 403(b) and 26 CFR 1.61-2(b). It said 2.5d
"takes its own inventory before its first row, applying 0015's exceptions paragraph by paragraph and splitting again
under 0015 if it passes 64". The plan's section for 2.5d adds: "If it passes 64, or projects a file past 800 lines, a
record of its own splits it, as decision record 0033 has it." The orchestrator's ruling Q1 of 2026-12-23, part (iii),
added seven provisions 2.5c's rows name and do not row: 26 U.S.C. 125(e)(1)(C) and 125(h), 402A, 402(g)(2)(C)(i), (g)(5)
and (g)(7), and 401(k)(3); and the full review's finding R1b-11 added section 457.

The recount, taken on 2026-12-24 before 2.5d's first row, read-only, by an AI agent, on main at e41d4a1, serves as the
inventory 2.5d's plan section asks for. It counts two ways, as 2.5c's did. The floor is the fewest rows a provision
could take, one for each section or paragraph that must have its own. The full count is one row for every paragraph
left after decision record 0015's exceptions. A build lands between the two: 2.5c's floor was 41, its full count 106,
and it built 61 rows.

- Part III for 2.5d, 34 sections of GovInfo's 2024 Edition and 128, 139J and 139K from Public Law 119-21: a floor of 37
  and a full count of 412. 2.5c's recount said 37 and about 432. The 20 units between are no candidates: three repealed
  subsections the unit script counts as units, 101(b), 101(e) and 105(d); 132(f)(8), which Public Law 119-21 strikes;
  four cross references; five on regulations or the Secretary's authority; two inflation adjustments; and five duties
  to report. Of the 412, 33 are candidates for decision record 0015's first exception on a reading, listed for the
  inventory that rows them to decide paragraph by paragraph.
- The provisions beyond part III, 26 U.S.C. 2(a), 2(b), 7703, 403(b), 457, 402A, 401(k)(3), 402(g)(2)(C)(i), (g)(5)
  and (g)(7), and 26 CFR 1.61-2(b): a floor of 9 and a full count of 105. 125(e)(1)(C) and 125(h) are rowed already by
  2.5c, and what is left of each is a silence.
- Everything 2.5d's section holds: a floor of 46 and a full count of 517.

The recount grouped the provisions by who they reach, so a person finds an exclusion beside the others of its kind:

- A, filing status, and pay put into a retirement plan: 26 U.S.C. 2(a), 2(b), 2(c) and 7703; 403(b), 457, 402A,
  401(k)(3), and 402(g)(2)(C)(i), (g)(5) and (g)(7). Floor 8, full 102.
- B, health coverage, dependent care and adoption assistance from an employer: 105, 106, 129 and 137. Floor 4, full 71.
- C, fringe benefits, meals and lodging, educational assistance and Trump accounts: 119, 127, 128, 132 and 139J. Floor
  5, full 78.
- D, pay and benefits for military and public service: 112, 122, 134, 139B and 139C, and 26 CFR 1.61-2(b). Floor 6,
  full 39.
- E, death benefits, injury and insurance payments, disaster relief and wrongful incarceration: 101, 123, 130, 139, 139F
  and 139H. Floor 6, full 60.
- F, debts discharged, a home sold, property and savings bonds: 108, 109, 110, 111, 121, 126, 135 and 136. Floor 8,
  full 114.
- G, scholarships, tribal benefits, health accounts and the rest: 107, 117, 138, 139A, 139D, 139E, 139G, 139I and 139K.
  Floor 9, full 53.

Slice A's rows expected are about 30 to 55, an estimate, from the shares of the full count 2.5c's build wrote section
by section. At 0.3 to 0.7 of the full count and not under the floor, also an estimate, the slices come to A 31 to 71,
B 21 to 50, C 23 to 55, D 12 to 27, E 18 to 42, F 34 to 80 and G 16 to 37. A and F could pass 64 at the top of their
ranges, and for either the stops would catch it.

The recount projected the topic files by `wc -l` and `grep -c '^- '` on main, under decision record 0016's 800 lines.
`what-else-counts-as-income.md` holds 764 lines for 61 rule items, its first item at line 71, so 11.38 lines an item
after an opening of 70, and room for 3 more items. Slice A's retirement rows in a topic of their own, at that rate:
25 items 355 lines, 40 items 525, 55 items 696 and 64 items 798, under 800 to the 64th. Its filing status rows in
`household-income.md`, 455 lines: 592 at the full count and 489 at the floor. Each of B to G in a topic of its own
stays under 800 to its 64th item. Everything 2.5d's section holds, in one topic file: at its floor, 46 items, about 593
lines; at 64 items about 798; at 65 about 810; and built at 0.3 of its full count, 155 items, an estimate and not a
lower bound, about 1,834.

So the figures do not show that either stop must trigger. The floor, 46, is under 64, and a floor-sized topic file
projects to about 593 lines, under 800. But the full count, 517, passes 64 about eight times, and 2.5c built 61 rows on
a floor of 41, a rate that is evidence of risk and not a lower bound. A stop is likely, as decision record 0033's
Consequences had it for 2.5c, where a full count past 64 meant "a stop is possible". A split made before the build is
chosen on the full count and the rate measured. The records do not force it.

The recount also corrects decision record 0033's figures. 0033's Context says part III's 2024 Edition holds "498 units
in the 42 sections in force". The unit script counts the repealed 101(b), 101(e) and 105(d) as one unit each, so part
III's sections in force hold 495 units, and 0033's sums built on 498 are each 3 high. 2.5c's own slice is unchanged at
a floor of 41 and a full count of 106, since none of the three is in 103, 104, 125 or 131.

The orchestrator's message to the owner put to him eight calls, D1, D2, D4, D7, D8, D9, D16 and D17, each with a
recommendation, D1 being the recount's stop: on D1, this record; on D2, a destination for each provision, with 457 and
402A rowed whole; on D4, the new topic's title, file and key, and 2.5d's increment title; on D7, section 139L left out
and named in 2.5i's inventory with its reason; on D8, an open question on each of 125's two silences, which he may
withdraw; on D9, the question a fresh session is asked after the build and the answer it should give, the exclusions
from the requirement named; on D16, Revenue Procedure 2026-35 not stored; and on D17, the orchestrator's ruling Q1 of
2.5c kept, its parts (ii) and (iii). In the turn whose first command's `date -u` printed 2026-12-24T04:55:35Z, he
answered: "yes to all eight". The orchestrator ruled at 04:55:56 UTC that the eight are his, as his words.

## Decision

The rest of part III, with the provisions 0033 and ruling Q1 (iii) give 2.5d, is split by subject into seven
increments, built in this order, after increment 2.5c and before increment 3:

- 2.5d, "Filing status, and pay put into a retirement plan": 26 U.S.C. 2(a), 2(b) and 2(c), and 7703, which decide who
  is a surviving spouse, a head of household or married for the thresholds of 26 U.S.C. 6012(a)(1); and 26 U.S.C.
  403(b), 457 and 402A, 401(k)(3), and 402(g)(2)(C)(i), (g)(5) and (g)(7). 457 and 402A are rowed whole. 2(d) and 403(a)
  and (c) are named in Notes only. 125(e)(1)(C) and 125(h), which 2.5c rows, each get an open question. SSA 224 (42
  U.S.C. 424a), SSA 708 (42 U.S.C. 909) and section 3 of the Railroad Retirement Act of 1974 (45 U.S.C. 231b) are stored
  under decision record 0015's second exception, with no rows.
- 2.5e, health coverage, dependent care and adoption assistance from an employer: 105, 106, 129 and 137.
- 2.5f, fringe benefits, meals and lodging, educational assistance and Trump accounts: 119, 127, 128, 132 and 139J.
- 2.5g, pay and benefits for military and public service: 112, 122, 134, 139B and 139C, and 26 CFR 1.61-2(b).
- 2.5h, death benefits, injury and insurance payments, disaster relief and wrongful incarceration: 101, 123, 130, 139,
  139F and 139H.
- 2.5i, debts discharged, a home sold, property and savings bonds: 108, 109, 110, 111, 121, 126, 135 and 136. Section
  139L is left out under decision record 0015's first exception and named in its inventory with the reason.
- 2.5j, scholarships, tribal benefits, health accounts and the rest: 107, 117, 138, 139A, 139D, 139E, 139G, 139I and
  139K.

Each is a topic of its own, but for 2.5d's filing status rows, which join the household income topic, "Household
income: whose income counts, and what counts as income", after its last row, where 6012(a)(1)'s rows are. 2.5d's
retirement rows go under a new `##` heading, "Pay put into a retirement plan: 403(b) annuities, 457 deferred
compensation and Roth contributions", after the topic on what else counts as income and before the topic on how the
state verifies, with its topic file
`.kiro/skills/medicaid-community-engagement/references/pay-put-into-a-retirement-plan.md`, its item under `## Topics`
in `SKILL.md` after what else counts as income's, and its review page `docs/review/pay-put-into-a-retirement-plan.md`,
with the key `pay-put-into-a-retirement-plan`. Each of 2.5e to 2.5j names its own topic's title, file and key before
its first row.

Each increment is built whole, with the stops of decision record 0033. A rows item that would take one increment's
rows past 64 stops for the owner before the row that passes it, counting every row the increment writes in any topic,
and the topic-file item that would take a file past 800 lines stops for him before the rule item that passes it. In
either case a record of its own splits that increment again, before the edit. No rows are combined to stay under 64,
and no rule item is shortened to stay under 800. Each of 2.5e to 2.5j reads the recount again as its inventory before
its first row, applying 0015's exceptions paragraph by paragraph, among them the 33 first-exception candidates the
recount lists, and puts what its provisions bring in to the owner.

## Consequences

Decision record 0033 is superseded in part, for 2.5d's split, and its Status line names this record. 0033 is not
edited beyond that line. Its Consequences sentence "The other exclusions of part III, such as section 101's on death
benefits, wait for 2.5d." is no longer what is planned: section 101 waits for 2.5h, and the rest of part III for the
increment this record gives it. The rest of 0033 stands: 2.5c's slice and topic, its stops, and the 64 counted per
increment for every topic. Its figures built on 498 units stand as written and are corrected here, to 495.

The plan's section for 2.5d takes dated marks for its new title and contents, and the plan gains sections for 2.5e to
2.5j after 2.5d's and before 2.6a's, with their boxes in the list at its top. The passages of 2.5b's, 2.5c's and
2.6c's sections that give the rest of part III to 2.5d alone take dated marks naming this record. The epic design's
sentence naming the records that set each topic's title names this record for the seventeenth topic.

A person reading HourKeep finds filing status beside the household income rules that turn on it, and pay put into a
retirement plan on a page of its own beside what else counts as income. Each later kind of exclusion gets a page of
its own, and those of 2.5e to 2.5j wait for their increments. Seven increments cost more than one in plan sections,
reviews and Done entries. A and F could still pass 64 at the top of their estimated ranges, and the stops would catch
either.

## Alternatives considered

The same split, with 2.5e to 2.5j built after increment 3 and the federal topics, and 2.5d next. The letters and the
statute come sooner, and the exclusions of B to G wait longer. It reverses 0033's "built after 2.5c and before
increment 3" for the six.

2.5d as slice A only, and the rest of part III to one increment 2.5e, which takes its own inventory and splits again if
that passes 64. The rest has a floor of 38 and a full count of 415, so a further split is likely but not shown to be
needed, and the grouping is decided later, on that inventory, rather than now.

Building 2.5d under 0033 as written, everything in one increment and one new topic. Its floor, 46, is under 64, but its
full count is 517, so a stop before the 65th row, with part of the rows written, is likely. The owner would then rule
on a split mid-build, as decision records 0029 to 0033 provide, and one topic would hold subjects as far apart as
filing status, death benefits and debts discharged.

Six increments rather than seven, with slices D and G merged, military and public-service pay with scholarships, tribal
benefits, health accounts and the rest: a floor of 15 and a full count of 92, about 28 to 64 rows at 0.3 to 0.7. It
saves one increment's overhead, puts subjects that share no reader on one page, and its upper estimate lands at 64.
