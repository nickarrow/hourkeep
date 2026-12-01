# 0017. Build topic 2.7 before topics 2.5 and 2.6

Date: 2026-12-01

Status: Accepted on 2026-12-01, decided by the owner

## Context

Decision record 0006 orders the eight topics of the federal rule by HourKeep's screens and by what each needs from the
ones before it. Verification, topic 2.6, "checks everything defined before it", and topic 2.7, "Which months are
checked, how often, and when the requirement starts", comes after it. Decision record 0015 split 2.6 and 2.7 into
halves, so the delivery plan builds 2.5, 2.6a, 2.6b, 2.7a, 2.7b and then 2.8 after increment 2.4.

Since then, CMS's letter SMD 26-006, dated 2026-11-13, has offered states an optional hold harmless period through
2027-06-30. A state that elects it may suspend denials and disenrollments when applicable individuals do not
demonstrate compliance, for applications received and renewals initiated in the period, and a state starting on
2027-01-01 is asked to notify CMS by 2026-12-11 (`docs/domain/sources/cms/smd-26-006.txt`, pages 2 and 3).

Georgetown University's Center for Children and Families keeps a tracker of state decisions, posted 2026-11-24. Its
table's totals, as of 2026-11-23, count 11 states seeking the hold harmless option and 20 requesting a good faith
effort exemption. Its rows mark the District of Columbia yes in both columns, so the first total leaves the District
out and the second counts it. Colorado is marked yes in both, citing a news report of 2026-11-18 and a multi-state
request for a good faith effort exemption, a letter to CMS dated 2026-11-19 that asks to move the implementation date
from 2027-01-01 to 2027-07-01 (both read 2026-12-01, not stored).

Whether and when the requirement can cost a person coverage in 2027 turns on three things in topic 2.7: § 435.559, on
when the requirement starts, which 2.7a writes; § 435.560, on the good faith effort exemption, which 2.7b writes; and
the letter, which 2.7b writes. In increment 2.3b's four fresh-session runs on 2026-11-14, no answer named the
requirement's start on 2027-01-01, as its Done entry records, and no answer named the hold harmless period or the
letter, by the orchestrator's reading of the four runs' logs on 2026-12-01.

Topic 2.6 says how the state verifies, and topic 2.5 what counts as income. Topic 2.7's rows lean on topic 2.6:
§ 435.557(d)(2) and (d)(3) use "reliable information available to the State", which § 435.557(a) defines, as
increments 2.2 and 2.3 leaned on § 435.557(a) before topic 2.6 wrote it.

## Decision

From increment 2.4 on, the build order is 2.4, 2.7a, 2.7b, 2.5, 2.6a, 2.6b and 2.8. The increments keep their numbers
and their sections, so a reference to an increment by number still finds its section.

A provision that topic 2.5 or 2.6 owns and a row of topic 2.7 relies on is quoted and named in the row's Note, under
decision record 0015's third exception, and gets its rows in its own increment.

2.7b's rows on SMD 26-006 take in what the letter leaves open, as open questions where a person's status turns on it.
The tracker is stored there as a dated secondary source, and each of its facts a row uses is traced to its primary
source where one exists.

## Consequences

Decision record 0006 is superseded in part, for the order of topics 2.5 to 2.7, and its status names this record.

The delivery plan's list shows the build order, and each sentence in it that names the old order carries a dated mark.
The plan also says which increment now stores CMS's overview slide deck of the interim final rule, which points the
passages of the older analysis files that 2.7b can no longer point, and what 2.7a adds to the skill's description
before 2.6a's words are in.

Topics 2.5 and 2.6 land two increments later than planned, and the rows of 2.2 and 2.3 that quote § 435.557(a) in their
Notes wait that much longer for its rows. A row of topic 2.7 that quotes topic 2.5's or 2.6's text in its Note is
compared with that topic's rows when it lands, as the rows of 2.2 and 2.3 are.

## Alternatives considered

The letter's rows alone, in a small increment after 2.4 that creates topic 2.7's topic file early, as increment 2.3a
created topic 2.3's. It would come sooner, but its rows lean on § 435.559 and § 435.560, which would stay in Notes
until 2.7a and 2.7b wrote them.

Keeping decision record 0006's order, with the letter's rows in 2.7b, the fifth increment after 2.4.
