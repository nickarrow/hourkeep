---
name: medicaid-community-engagement
description: Use for anything about Medicaid work requirements, also called community engagement, and the letters about them. Covers who must meet them and who is exempt or excluded, such as parents and caregivers, pregnant or postpartum people, veterans, American Indians and Alaska Natives, former foster youth, people on SNAP or TANF, in treatment or in jail, and people who are medically frail or have special medical needs, such as a serious illness, disability, mental illness or substance use disorder; what counts, such as 80 hours of work, volunteering, training or school, or enough income; exceptions for a month, such as a hospital stay, a disaster or high unemployment; which months the state checks; letters saying the state cannot confirm someone met them, deadlines and when a letter counts as received; losing coverage, appeals and fair hearings; the 2027 renewal changes; and Colorado's deadlines. Restates cited rows from docs/domain/community-engagement-extract.md.
---

# Medicaid community engagement

This skill restates rows of `docs/domain/community-engagement-extract.md` in short form and holds no rule of its own.
Its rule items are in the topic files listed under Topics, and each ends with its row's identifier and citation. The
row, with its stored source, quoted words and limits, is the authority, and where the skill and a row differ, the row
wins. State facts are in `docs/domain/states/federal.json` and `docs/domain/states/co.json`; policy questions nobody
has answered yet are in `docs/domain/open-questions.md`. Paths that begin with docs/ are from the repository root,
not from this skill's folder. Every check so far, of the rows and of the skill, was made by an AI agent.

The rule items say what the rules are and where they come from. Whether a requirement applies to a person, whether they
met it or should be deemed to have met it, whether a showing is satisfactory and when a notice was received are the
agency's determinations, and software built on this skill never computes them. It labels each one Deferred, asks the
screening question and names the agency as the one to ask. A session answering a person about their own case does
the same: it gives no estimate of whether the requirement applies to them, such as "probably" or "likely", states none
of their facts as met, names every category their facts may point to and what each requires, labels the agency's part
Deferred and says what to do next. The hhs-benefits skill, `.kiro/skills/hhs-benefits/SKILL.md`, defines the three
labels, Computed, Conditional and Deferred, under "Label every number shown to a person". (Added 2026-10-19; full
review 2026-10-19, cold reader a3.) Where an answer turns on a choice the state makes, say which choice.
Before naming the calendar months a rule reaches for a person, label them Conditional and say why: the months that
count turn on when the requirement started for that person, which turns on the year and the state's start date, and
on which months the state chooses to review. (Added 2026-11-14; full review 2026-11-14, cold reader R5-S4 and red
team R4-9.)

When you answer a question from the rule items, name each row you relied on by its identifier, so the answer can be
checked against the extract, and say which skills you loaded. The deadline a person meets is the one printed on their
letter, as `docs/design.md` decides under "The letter"; a deadline counted from the date on the notice is only a
cross-check.

## Topics

- [Notices of noncompliance and fair hearings](references/notices-and-fair-hearings.md): notices of noncompliance,
  meaning when the notice comes, what it must say, the 30 days to answer and what happens after them; fair hearings
  and keeping coverage during an appeal; and renewals already scheduled in 2027. Read it before answering any
  question about those.
- [Who the requirement applies to, and who is excluded from it](references/who-the-requirement-applies-to.md): who
  must meet the requirement, who is excluded, such as caregivers, veterans and SNAP households, and that it cannot be
  waived. Read it before answering those questions.
- [People who are medically frail or have special medical needs](references/medically-frail-or-special-medical-needs.md):
  who is medically frail after the 2026-10-29 court ruling, the State's list of conditions, and how the State
  verifies the status. Read it before answering any question about those.
- [Exceptions for a month: mandatory exceptions, and optional short-term hardship exceptions](references/mandatory-exceptions-and-short-term-hardship.md):
  mandatory exceptions (under 19, on Medicare, recently in jail or prison), optional hardship exceptions (a hospital
  stay, a disaster, high unemployment, medical travel) and how the state checks each. Read it before answering those.
- [Work, community service, work programs and school](references/work-service-programs-and-school.md): 80 hours a
  month of work, community service or a work program, school at least half-time, school hours below half-time, and
  combining activities. Read it before answering those.
- [Which months are checked, how often, and when the requirement starts](references/which-months-and-when-it-starts.md):
  which months a state checks at application and at renewal, checks between renewals, when the requirement starts, the
  date coverage takes effect, the good faith effort exemption CMS may grant a state, and the optional hold harmless
  period of CMS's letter SMD 26-006. Read it before answering those.
- [Renewals every 6 months, from 2027](references/renewals-every-6-months.md): renewals every 6 months for the adult
  expansion group, how far back coverage reaches for applications from 2027, and what CMS's letter SMD 26-001 says of
  renewals in 2027, such as for people who apply, for households and on moving between groups. Read it before
  answering those.
- [Monthly income, income counted as work hours, and seasonal workers](references/income-and-seasonal-work.md): a
  monthly income of at least the federal minimum wage times 80 hours, the 6-month average for seasonal workers and who
  they are, how monthly income is determined, and income counted as hours of work. Read it before answering those.

## Precedence

When two sources disagree, this is the order. It comes from the epic design,
`docs/epics/0001-policy-corpus/design.md`, under "A rule row" and "What has to be true of every rule".

- For 42 CFR 435.557 and 435.558, the June 29, 2026 correction,
  `docs/domain/sources/federal-register/C1-2026-11094.xml`, governs over the June 3, 2026 printing of the interim
  final rule. The manifest marks the June 3 printing superseded for those two sections. For the rest of the interim
  final rule, the June 3 printing governs.
- The extract governs over the older analysis files in `docs/domain/`: `cms-2454-ifc/rule-extract.md`,
  `cms-2454-ifc/what-matters-most.md`, `cms-2454-ifc/state-options.md` and `hr1/HR1-Impact-Summary.md`. Where one of
  them says something no row says, it is unverified until a row carries it.
- The stored source a row cites governs over any summary of it, the row's own Rule and this file included. If a
  row's words and its source's words differ, the source wins and the row is corrected, with its date.
- A row cites the highest source there is: statute and regulation text first, then the preamble, then CMS guidance
  such as SMD 26-001, then a secondary source. On the state side, a state regulation comes before a state draft rule
  and a state agency page.
- A court order that vacates, sets aside or enjoins a provision governs over the provision's text, within the order's
  reach, from the day it is entered until it is stayed, reversed or vacated, as decision record 0013 decides. The row
  on the provision quotes the text as printed and cites the order, and the rule item says what is in force. On
  2026-10-29, in Massachusetts v. Oz, D. Mass. 1:26-cv-12962, docket entry 148 vacated and set aside a phrase of
  42 CFR 435.554(c)(5)(i), so the rule items on medical frailty give the definition without it in the plaintiff
  states, Colorado among them, and call its reach elsewhere an open question. Where an order does not state its
  reach, or an order and its memorandum differ, the row quotes each and picks no side, and the question goes in
  `docs/domain/open-questions.md`. A ruling that upholds a provision changes no row.
- Where federal law lets a state choose, the state's own rule governs within the federal limit. Colorado's 60
  calendar days to ask for a hearing sit inside the 90-day ceiling of 42 CFR 431.221(d), and Colorado's rule makes
  the reinstatement that 42 CFR 431.231(a) leaves optional a must. Both are in `docs/domain/states/co.json`. A
  state's draft rule chooses nothing until it is adopted.
- Where two sources conflict, whatever their tiers, the row cites both, the question goes in
  `docs/domain/open-questions.md`, and the topic file that holds the row says there is a conflict without picking
  a side, in prose at the start of the row's group.

## Watch list

Each item is a date or an event and the rows or state facts it could change. The dates come from the research
ledger, `docs/domain/research/2026-10-16-policy/ledger.md`, or from a stored source, as each item says.

- 2026-10-29: Massachusetts v. Oz, D. Mass. 1:26-cv-12962, was decided and dismissed in docket entries 147 to 149
  (ledger L1-11). Event: a new order. Rows: every row that cites entry 148 or 147. The States' motion presses the
  medically frail gate of § 435.554(c)(5)(i) and § 435.557(a)(vii), (a)(viii), (f) and (f)(1); (f) and (f)(1) now have
  rows, and (a)(vii) and (a)(viii) wait for increment 2.6. Each topic holding a provision either suit challenges, in its
  complaint or motion, checks both dockets first (decision record 0007). (Corrected 2026-10-23: said "The case
  challenges the medically frail rules. The research names no row in this topic it would change"; full review
  2026-10-23, corpus against source 9.) (Corrected 2026-10-29: said "2026-10-22: the summary judgment hearing in
  Massachusetts v. Oz, D. Mass. 1:26-cv-12962 (ledger L1-11). On" and "none with a row yet, and each topic", the
  sentence on the RECAP check of 2026-10-23 being in increment 2.1's Done entry; decision record 0013; read in
  docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:23.) Through the exclusions a notice must explain,
  it could reach `notice-says-how-to-show-not-applicable` (an inference). Entries 150 and 151, of 2026-11-06, are the
  transcript of the hearing of 2026-10-22 and the notice of its filing, with a redaction request due 2026-11-27 and a
  redacted transcript deadline of 2026-12-07; RECAP showed no notice of appeal, motion or request to stay, and the First
  Circuit no docket. (Added 2026-11-14; RECAP docket check of 2026-11-14, entries 147 on, not stored.) On 2026-12-01
  RECAP held no entry after 151, and the First Circuit still no docket. (Added 2026-12-01; RECAP docket check of
  2026-12-01, not stored.) Decision record 0007 records that the complaint names § 435.555(d)(2)(i) and (iv), which the
  States' motion does not press, and the research records that claim as dropped, so that a ruling in the case should not
  move it (`docs/domain/research/2026-10-16-policy/L3-statute-litigation.md`, line 18; ledger L3-3). A new order, on
  appeal or remand, could still reach `national-emergency-must-affect-ability-to-meet-the-requirement`,
  `stafford-act-exception-lasts-through-the-incident-period`, `stafford-act-exception-extended-where-barriers-persist`
  and `county-hardship-exception-applied-automatically`, which cites (d)(2)(i) (an inference). (Added 2026-11-14;
  decision record 0007.) A second check on 2026-12-01, at 21:43 UTC, before increment 2.7a's rows on § 435.556(a),
  which the complaint names, found no entry after 151, no notice of appeal, motion, request to stay or order, and no
  First Circuit docket. (Added 2026-12-01; RECAP docket check of 2026-12-01, not stored; decision record 0007.)
  Rows also: the 13 rows on § 435.556(a), and the preamble's reading of it, that increment 2.7a adds, whose Recheck
  names a court ruling, `applicant-shows-one-to-three-consecutive-months-before-application`,
  `enrollee-shows-one-or-more-months-whether-or-not-consecutive`,
  `enrollee-review-period-at-renewal-without-more-frequent-checks`,
  `enrollee-review-period-with-more-frequent-checks`,
  `review-period-on-becoming-applicable-after-change-in-circumstances`,
  `applicant-must-show-every-month-the-state-elects`, `enrollee-meets-it-in-any-months-of-the-review-period`,
  `state-may-not-require-consecutive-or-specific-months`,
  `redetermination-means-periodic-renewal-not-change-in-circumstances`,
  `review-period-runs-between-verifications-including-renewal`,
  `steps-before-moving-into-a-group-subject-to-the-requirement`,
  `change-review-period-counts-the-lesser-number-of-months` and
  `losing-excluded-status-uses-the-change-review-period`; and
  `check-for-a-new-exclusion-before-each-more-frequent-check` and
  `more-frequent-check-uses-all-reliable-information-before-asking`, on § 435.557(d)(2) and (d)(3), whose Recheck
  names an order in this case or in Taylor v. Kennedy on § 435.557(a)(vii) or (a)(viii). (Added 2026-12-02; full
  review 2026-12-01, corpus R3-2.)
  Rows also: the rows increment 2.5a adds, in the topic on monthly income, income counted as work hours, and seasonal
  workers, that apply the review period of § 435.556(a) and whose Recheck names a court ruling,
  `monthly-income-determined-from-magi-based-household-income`,
  `seasonal-average-income-determined-from-magi-based-household-income`,
  `monthly-income-taken-for-each-month-of-the-review-period`,
  `predictable-changes-method-must-be-used-for-monthly-income-where-elected`,
  `prorated-income-is-the-monthly-income-for-seasonal-workers-where-elected`,
  `seasonal-average-is-the-6-months-before-the-month-assessed` and
  `seasonal-average-at-renewal-taken-for-each-month-assessed`. A new order on § 435.556(a) could reach them (an
  inference). (Added 2026-12-08; read in the rows' Recheck and Notes in docs/domain/community-engagement-extract.md.)
- Taylor v. Kennedy, Jr., D. Md. 1:26-cv-03705 (ledger L1-12), which challenges the words Massachusetts v. Oz vacated,
  stable recovery in § 435.554(c)(5)(i)(B), and the 12-month limit and the one sworn statement of § 435.557(f)(1). Under
  its order of 2026-10-14, entry 28, the government's cross-motion is due 2026-11-03 and the last brief 2026-12-02, with
  no hearing set and no ruling promised before 2027-01-01
  (`docs/domain/research/2026-10-16-policy/L3-statute-litigation.md`, lines 135 and 136). The government filed its
  cross-motion on 2026-11-03 as entry 74, a motion to dismiss with, as entry 74.1, a memorandum in support of a
  cross-motion to dismiss or for summary judgment; the last brief is still due 2026-12-02. (Added 2026-11-13; RECAP
  docket check of 2026-11-13, entries 68 to 74 by their descriptions, not stored.) RECAP held no entry after entry 74 on
  2026-11-14. (Added 2026-11-14; RECAP docket check of 2026-11-14, not stored.) On 2026-12-01 it held entries 75 to 83:
  a clerk's notice, amicus filings, a motion to appear pro hac vice and the order granting it, all filed from 2026-11-05
  to 2026-11-12, and the plaintiffs' reply of 2026-11-17, entry 83. None is an order on a challenged provision. (Added
  2026-12-01; RECAP docket check of 2026-12-01, entries 75 to 83 by their descriptions, not stored.) Event: an order on
  a challenged provision. Rows: `medically-frail-defined`, `medically-frail-impairment-phrase-vacated`,
  `medically-frail-substance-use-disorder`, `stable-recovery-read-as-five-consecutive-years` and every row whose Note
  says Taylor v. Kennedy still challenges its provision. (Corrected 2026-10-29: said "with no ruling promised before
  2027-01-01 (ledger L1-12). Same reach as Massachusetts v. Oz, by the same inference."; ledger L1-12; decision record
  0007.) A second check on 2026-12-01, at 21:44 UTC, found no entry after 83 and none filed from 2026-11-18. The only
  Fourth Circuit docket under the names Taylor and Kennedy was filed on 2023-12-20, before the interim final
  rule, so it is taken to be another case (an inference from its date; its docket was not opened). (Added 2026-12-01;
  RECAP docket check of 2026-12-01, not stored.)
  Rows also: `check-for-a-new-exclusion-before-each-more-frequent-check` and
  `more-frequent-check-uses-all-reliable-information-before-asking`, on § 435.557(d)(2) and (d)(3), whose Recheck
  names an order in this case or in Massachusetts v. Oz on § 435.557(a)(vii) or (a)(viii). (Added 2026-12-02; full
  review 2026-12-01, corpus R3-2.)
  On 2026-12-04 RECAP held entry 84, filed 2026-12-02, "Reply to Response to Motion", on the day the last brief was
  due; that it is that brief is an inference from its date and entry 28's order, since RECAP gives no filer. No order
  on a challenged provision. (Added 2026-12-04; RECAP docket check of 2026-12-04, not stored.)
- 2026-12-28: the time to appeal Massachusetts v. Oz ends for any party, 60 days after the judgment under Federal
  Rule of Appellate Procedure 4(a)(1)(B), unless another party's notice of appeal, a motion, an extension or a
  reopening gives more, so a check on or after that day records what the docket held and does not say the ruling
  can no longer be appealed (decision record 0014). The States may appeal the ruling for the defendants on Count II,
  which upheld the limits of § 435.557(f)(1). Rows: every row whose Citation names docket entry 148 or 147, and
  every row whose Note says the court upheld its part of § 435.557(f)(1). Places: the topic file's opening
  paragraph, the review page's orientation in `scripts/review_pages/constants.py`, and the passages of
  `cms-2454-ifc/rule-extract.md`, `what-matters-most.md` and `state-options.md` corrected on 2026-10-29 under
  decision record 0013. (Corrected 2026-11-04: said "4(a)(1)(B) (decision record 0013), so the States may appeal";
  decision record 0014.)
- A motion to alter or amend the judgment in Massachusetts v. Oz under Federal Rule of Civil Procedure 59(e), due by
  2026-11-27, since the 28 days after the judgment end on Thanksgiving Day, or another motion that Federal Rule of
  Appellate Procedure 4(a)(4)(A) lists. A timely one would have the time to appeal run from the order disposing of the
  last of them, and move the 2026-12-28 date (decision record 0014). Rows and places: those the 2026-12-28 item names.
  (Corrected 2026-11-04: said "due 28 days after the judgment. A timely one would have the time to appeal run from the
  order disposing of it, under Federal Rule of Appellate Procedure 4(a)(4)(A)(iv), and move the 2026-12-28 date.";
  decision record 0014.) RECAP held no such motion on 2026-12-01. It can lag the court's own docket: on 2026-11-14 it
  did not yet hold Taylor v. Kennedy's entries 75 to 82, filed before then. (Added 2026-12-01; RECAP docket check of
  2026-12-01, not stored.)
- A request to stay entry 148, and any stay or reversal of it, each an event of its own whenever it comes. A stay or
  a reversal would bring a dated correction to every place the order touches (decision record 0013). Rows: every
  row whose Citation names docket entry 148 or 147. Places: the topic file's opening paragraph, the review page's
  orientation, and the passages of the older analysis files corrected on 2026-10-29 under decision record 0013. Rows
  also: `hold-harmless-state-works-toward-full-compliance-not-vacated-portion`, since a stay or a reversal would change
  what its footnote 3 calls the portion of the regulations recently vacated by a court (an inference). (Added
  2026-12-02; read in docs/domain/sources/cms/smd-26-006.txt:86 and :87.)
- A supplemental interim final rule, which the government told the court CMS was likely to issue to reimpose the
  provisions if the court vacated them (docket entry 142, ECF page 19, not stored; decision record 0013). Rows and
  places: `medically-frail-defined`, `medically-frail-impairment-phrase-vacated`, the five group rows, from
  `medically-frail-blind-or-disabled` to `medically-frail-serious-or-complex-condition`,
  `disabling-mental-disorder-examples` and the review page's orientation.
- 2027-04-29: six months from the order of 2026-10-29, by HourKeep's count, since neither entry 148 nor entry 147
  gives an end date. Row: `six-months-without-penalty-for-plaintiff-states`.
- 2027-03-31: the date by which CMS's letter SMD 26-001 says states that cover the adult group under SSA
  1902(a)(10)(A)(i)(VIII) in their Medicaid state plan may submit a state plan amendment through MACPro attesting that
  the state will conduct eligibility redeterminations once every 6 months, to ensure compliance by January 1, 2027
  (`docs/domain/sources/cms/smd-26-001.txt`, lines 492 to 497). Event: a State submits the amendment or CMS approves it,
  Colorado above all; CMS releases the MACPro reviewable unit or says more about the amendment; or the date passes.
  Rows: `state-plan-amendment-for-six-month-renewals-by-march-31-2027`, in the topic on renewals every 6 months, and
  increment 1's rows on the two paths for renewals already scheduled in 2027, `reschedule-2027-renewals-to-six-months`,
  `keep-scheduled-2027-renewals`, `first-path-period-not-shorter-than-six-months` and
  `shortened-renewal-period-needs-advance-notice`, in the topic on notices of noncompliance and fair hearings. (Added
  2026-12-03; decision record 0018; read in docs/domain/sources/cms/smd-26-001.txt:492 to :497.)
- CMS's response to the ruling, such as a revised frailty deck or a statement on the states that did not sue
  (decision record 0013). Rows: `state-may-check-exclusions-in-own-records-first`,
  `documents-state-may-seek-for-frailty`, `stable-recovery-read-as-five-consecutive-years` and those the open
  question on the vacatur's reach names. Rows also:
  `hold-harmless-state-works-toward-full-compliance-not-vacated-portion`, whose footnote 3 says the obligation to work
  towards full compliance with the statute and applicable regulations does not include an obligation to implement the
  portion of the regulations recently vacated by a court. A public CMS statement on whether a State that did not sue
  applies the definition of medically frail without the vacated words is such a response, with the open question on the
  vacatur's reach. (Added 2026-12-02; read in docs/domain/sources/cms/smd-26-006.txt:86 and :87.)
- 2026-12-11: CMS's letter SMD 26-006, dated 2026-11-13, asks the states that intend to use its optional "hold
  harmless" period beginning 2027-01-01 to notify CMS by this date (`docs/domain/sources/cms/smd-26-006.txt`, lines
  105 and 106). The period runs through 2027-06-30, and during it a state that elects it "may suspend denials of
  eligibility and disenrollments when applicable individuals do not demonstrate compliance with community
  engagement" (lines 50 to 52). The period "applies to applications received and renewals initiated through and
  including June 30, 2027 (or shorter hold harmless period implemented by the state)" (lines 64 to 66). "For
  applications submitted and renewals initiated after the hold harmless period ends in the state", the state must
  deny or terminate eligibility when an applicable individual is determined ineligible because they have not met the
  requirement, and before it does, it must comply with all applicable regulatory requirements, the noncompliance
  procedures of 42 CFR 435.558 among them (lines 94 to 99). The period applies only to the requirement of section
  1902(xx)(1) of the Act and 42 CFR 435.559 to condition eligibility on community engagement, not to the
  requirement's other aspects (lines 76 to 79), and a state requests it in its mitigation plan, CMS approving its use
  as part of that plan (lines 100 to 103). Event: a state elects the period, Colorado above all, or CMS says more
  about it. Rows: `adult-group-eligibility-subject-to-community-engagement`, which rests on 42 CFR 435.559, and the
  rows on § 435.559 that increment 2.7a adds; every row citing 42 CFR 435.558, all in the topic on notices of
  noncompliance and fair hearings; the four SMD 26-001 rows, from `reschedule-2027-renewals-to-six-months` to
  `shortened-renewal-period-needs-advance-notice`; and the rows the item on CMS's response to the ruling names, since
  the letter's footnote 3 speaks of the portion of the regulations a court vacated (lines 86 to 88). The letter's own
  rows are `cms-offers-optional-hold-harmless-period-through-june-30-2027`,
  `hold-harmless-covers-failure-to-show-compliance-or-exclusion`,
  `hold-harmless-applies-to-applications-received-and-renewals-initiated-in-it`,
  `hold-harmless-state-works-toward-full-compliance-not-vacated-portion`,
  `hold-harmless-state-must-still-assess-every-application-and-renewal`,
  `hold-harmless-applies-only-to-conditioning-eligibility`, `hold-harmless-never-covers-other-eligibility-denials`,
  `after-hold-harmless-ends-state-must-deny-or-terminate` and
  `hold-harmless-requested-in-mitigation-plan-and-approved-by-cms`, in the topic on which months are checked. (Corrected
  2026-12-02: said "The letter's own rows come in increment 2.7b."; decision record 0018.) (Added 2026-11-13; read in
  docs/domain/sources/cms/smd-26-006.txt:50, :64, :76, :94, :100 and :106.) The rows on § 435.559 that increment 2.7a
  adds are `requirement-is-a-condition-of-eligibility-from-january-1-2027`, `state-may-implement-before-january-1-2027`
  and `enrollee-first-checked-at-first-renewal-initiated-on-or-after-start`, with the preamble's
  `implementation-date-defined`, `application-before-start-decided-under-rules-on-submission` and
  `renewal-initiated-when-ex-parte-review-begins`, in the topic on which months are checked. On 2026-12-01
  medicaid.gov's page on the requirement had nothing posted after 11/13/2026. (Added 2026-12-01; the page, read
  2026-12-01, not stored.)
  Rows also: `six-month-renewals-begin-with-renewals-scheduled-from-january-1-2027`, whose Note says SMD 26-006 names
  neither SSA 1902(e)(14)(L), section 71107, nor renewals every 6 months, and does not say what the period does to them;
  `applicants-from-2027-get-6-month-eligibility-period-from-effective-date`, whose Note does not say what the period
  does to an eligibility period; and `renewal-completed-by-end-of-eligibility-period`, whose Note reads the lines the
  open question "How long does a person whose denial or disenrollment was suspended in the hold harmless period stay
  enrolled?" quotes. CMS saying more about the period could reach each of them (an inference). (Added 2026-12-03; read
  in docs/domain/sources/cms/smd-26-006.txt:76 to :78.)
- States' decisions on the hold harmless period of CMS's letter SMD 26-006 and on good faith effort exemptions under 42
  CFR 435.560, and CMS's approvals of them, each an event of its own whenever it comes. Each step is told apart from the
  others: a State's request; its election; CMS's approval, of the period as part of the State's mitigation plan and of
  an exemption on CMS's determination; the length CMS approves; an updated mitigation plan or request; and, for an
  exemption, CMS's extension or early termination. A request decides nothing. A State that wishes to use the period
  "should request it as an optional strategy in their" mitigation plans, "CMS will approve use of the hold harmless"
  period as part of the state's mitigation plan, and states "must obtain CMS approval prior to implementing the hold"
  harmless period or other mitigations, and "may need to work with CMS to" update their mitigation plans as their
  implementation evolves (`docs/domain/sources/cms/smd-26-006.txt`, lines 100 to 103, 112 and 113, 118 and 119). Further
  CMS guidance on mitigations under the letter, or a public approval of one, that could change what a State does at
  application or at renewal is an event too. A request signed for 19 States and the District of Columbia, Colorado among
  them, dated November 19, 2026, asks CMS for a good faith effort exemption, with a "Requested exemption period: January
  1 through June 30, 2027" (`docs/domain/sources/multistate/good-faith-effort-exemption-request-2026-11-19.txt`, lines
  2, 12 to 15 and 102); its signers and their dates are in its manifest entry, and no stored source says whether CMS has
  granted it. Georgetown University's Center for Children and Families keeps a table of States' decisions, a secondary
  source, stored as its version 3 dataset of 2026-12-02
  (`docs/domain/sources/ccf/datawrapper-iaZrT-v3-dataset-2026-12-02.csv`, lines 2 to 4) beside the post that embeds it,
  `docs/domain/sources/ccf/post-2026-11-24.html`, and the table's index page, which on 2026-12-02 redirected to version
  3 (`docs/domain/sources/ccf/datawrapper-iaZrT-index-2026-12-02.html`, line 3).
  Its totals, "As of 11/23", give "Yes: 11 states" for "States Seeking Hold Harmless Option Offered by CMS", a total
  that leaves out the District of Columbia, whose row says Yes, so that 12 rows say Yes; and "Yes: 20 states" for
  "States Requesting a Good Faith Effort Exemption to Delay Implementation of Work Reporting Requirements", a total that
  counts the District. A State the table lists as seeking the period or requesting an exemption has not, by that,
  elected the period or been granted an exemption. Rows: the rows on § 435.560 and its preamble,
  `cms-may-temporarily-exempt-a-state-showing-good-faith-effort`, `good-faith-effort-request-covers-every-criterion`,
  `cms-determines-good-faith-effort-from-information-submitted`, `good-faith-effort-criteria-include-actions-taken`,
  `good-faith-effort-criteria-include-significant-barriers`,
  `good-faith-effort-criteria-include-detailed-plan-and-milestones`,
  `good-faith-effort-criteria-include-exigent-circumstances`, `good-faith-effort-exemption-expires-by-december-31-2028`,
  `initial-good-faith-effort-exemption-at-most-6-months`, `cms-may-extend-a-good-faith-effort-exemption`,
  `cms-sets-the-length-of-each-extension`, `cms-may-end-exemption-early-for-missed-reports`,
  `cms-may-end-exemption-early-for-no-continued-good-faith-effort`, `exempt-state-reports-quarterly-on-milestones`,
  `exempt-state-reports-risks-and-new-barriers`, `good-faith-effort-exemptions-approved-case-by-case` and
  `state-needing-more-time-must-request-good-faith-effort-exemption`; the rows on SMD 26-006 the item for 2026-12-11
  names; `requirement-is-a-condition-of-eligibility-from-january-1-2027`, `state-may-implement-before-january-1-2027`
  and `enrollee-first-checked-at-first-renewal-initiated-on-or-after-start`, whose timing an exemption sets aside, with
  the preamble's `implementation-date-defined`, `application-before-start-decided-under-rules-on-submission` and
  `renewal-initiated-when-ex-parte-review-begins`, on an application pending and a renewal under way on a State's
  implementation date; for a check between renewals that a State starts during the period,
  `check-for-a-new-exclusion-before-each-more-frequent-check` and
  `more-frequent-check-uses-all-reliable-information-before-asking`; the rows citing 42 CFR 435.558, which the item for
  2026-12-11 names; and, for guidance on mitigations at application or at renewal, `unable-to-verify-at-application`,
  `coverage-continues-during-noncompliance` and the rows on the notice of noncompliance with or after the renewal form,
  `renewal-notice-with-renewal-form`, `notice-sent-with-renewal-form`, `renewal-notice-after-renewal-form-period`,
  `notice-sent-after-renewal-form-period`, `renewal-form-and-notice-give-two-periods` and
  `no-noncompliance-notice-when-other-factors-unanswered`. Open questions: "Does a state using the hold harmless period
  send the notice of noncompliance of 42 CFR 435.558 and give its 30 days?", "How long does a person whose denial or
  disenrollment was suspended in the hold harmless period stay enrolled?", "Does CMS publish which states elected the
  hold harmless period, and where does a person learn their state's choice?", "When may a state using the hold harmless
  period enroll an applicant who has not shown compliance while the notice of noncompliance runs?", "What does a notice
  say to a person whose denial or disenrollment is suspended in the hold harmless period?", "During a state's hold
  harmless period, which governs a person who has not shown compliance: the denial and disenrollment of 42 CFR
  435.558(d)(2) and the condition of eligibility of § 435.559(a), or SMD 26-006's suspension?", "Which date places an
  application in or after the hold harmless period: the date it is received, submitted or filed?", "Does a check between
  renewals under 42 CFR 435.557(d) that a state starts during the hold harmless period fall under it?", "When a State's
  good faith effort exemption expires or CMS ends it early, from what date is the requirement a condition of
  eligibility, and at which renewal is an enrollee first checked?", "When does a state's hold harmless period begin, if
  CMS approves it after January 1, 2027?" and "Must a state that elects the hold harmless period suspend every denial
  and disenrollment the period covers?". (Added 2026-12-02; decision record 0017; read in
  docs/domain/sources/cms/smd-26-006.txt:100, :112 and :118,
  docs/domain/sources/multistate/good-faith-effort-exemption-request-2026-11-19.txt:102 and
  docs/domain/sources/ccf/datawrapper-iaZrT-v3-dataset-2026-12-02.csv:1 to :4.)
- CMS's anticipated five-year lookback, to verify that a person is not in recovery from a substance use disorder for
  5 years or more, notwithstanding the 12-month limit; no row carries it
  (`docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt`, lines 755 to 758). Event: guidance or
  a rule that allows it. Rows: `medically-frail-substance-use-disorder`,
  `stable-recovery-read-as-five-consecutive-years` and
  `frailty-verification-uses-no-information-older-than-12-months`.
- A final rule on the IRS proposed rule at 91 FR 65494 on the premium tax credit bar (ledger L1-9), whose comments
  closed on 2026-11-30. (Corrected 2026-12-01: said "2026-11-30: comments close on the IRS proposed rule"; the date
  passed with no IRS document on the premium tax credit since, by the Federal Register's API, read 2026-12-01, not
  stored.) Row: `notice-says-consequences-including-premium-tax-credit`.
- 2026-11-27: on a proposed timeline, updated draft language of 10 CCR 2505-10 8.100 is to be submitted to Colorado's
  Medical Services Board; the timeline then has an emergency rule reading at the Board's meeting of 2026-12-11, a
  proposed effective date of 2027-01-01 and permanent adoption 2027-02-12 (ledger L5-1, from an HCPF deck that is not
  stored). (Corrected 2026-11-04: said "Colorado's Medical Services Board takes up the draft 10 CCR 2505-10 8.100;
  emergency reading 2026-12-11, effective 2027-01-01"; ledger L5-1.) Rows: `renewal-notice-with-renewal-form`,
  `renewal-notice-after-renewal-form-period` and Colorado's inferred renewal fact, whichever option the adopted rule
  takes. The draft's definition of Medically Frail adds to the five groups its own condition, "special medical needs
  that cause significant impairment to work, volunteer, or attend school"
  (`docs/domain/sources/colorado/10-ccr-2505-10-8.100-draft-2026-09-28.txt`, lines 1213 and 1214), which the adopted
  rule may keep or drop. Colorado's facts on how medical frailty is shown, which increment 4 writes, are read against
  the adopted rule and the injunction in Massachusetts v. Oz. Rows: `medically-frail-defined` and
  `medically-frail-impairment-phrase-vacated`. (Added 2026-10-29; read in
  docs/domain/sources/colorado/10-ccr-2505-10-8.100-draft-2026-09-28.txt:1213.) HCPF's two pages on the requirement are
  dated November 18, 2026, and neither names the Board or 8.100. (Added 2026-12-01; read 2026-12-01, not stored.)
- Colorado's 10 CCR 2505-10 8.000, version 12612, is an emergency rule effective 2026-07-10, by the stored
  rule-information page (`docs/domain/sources/colorado/10-ccr-2505-10-8.000-rule-information-2026-10-17.html`,
  lines 241 and 248). Event: the emergency rule lapses or a permanent rule is filed, eDocket 2026-00296 and
  2026-00357 (lines 267 and 271). No lapse date is stored. State facts in `co.json` for
  `hearing-request-window-at-most-90-days`, `agency-may-reinstate-within-10-days-after-action` and
  `services-maintained-when-hearing-requested-before-action`. The event has happened: on 2026-12-01 the Secretary of
  State's rule-information page gave as the current version a Permanent Rule, version 12734, effective 11/14/2026,
  adopted 09/11/2026, under eDocket 2026-00328 and 2026-00543, with version 12612 archived. Section 8.057 of version
  12734's text is the same as the stored version's word for word, but for one word broken across a line, and the five
  quotes `co.json` cites from it each appear once, so the three state facts' words stand. What their notes say of the
  version, "Emergency Rule, effective 07/10/2026" and "the current version", is out of date, and increment 4 rechecks
  them. (Added 2026-12-01; the rule-information page and version 12734's PDF, read 2026-12-01, not stored.)
- 2034-10-01: 42 CFR 431.231(d) sunsets, and the paragraph says CMS will follow rulemaking procedures so that
  replacement policies take effect that day.
  Row: `reinstate-when-whereabouts-become-known`.
- 2026-12-10: comments close on SNAP's proposed rules 2026-22936, "Supplemental Nutrition Assistance Program:
  Reforming Categorical Eligibility", RIN 0584-AF10, published 2026-11-10, and 2026-22944, "Modification to Work
  Requirements for Able-Bodied Adults", RIN 0584-AF09, which changes the time limit's exceptions, both in 7 CFR 273.
  Event: a final rule on either. Rows: `snap-household-member-not-exempt-from-work-requirement-excluded` and
  `snap-exclusion-covers-general-and-time-limit-work-requirements`, in the topic on who the requirement applies to.
  (Corrected 2026-11-13: said "SNAP's pending rule, RIN 0584-AF10, under OIRA review since 2025-10-24 (ledger L7-10).
  No row in this topic."; Federal Register documents 2026-22936 and 2026-22944, read through its API on 2026-11-13,
  not stored.) The Federal Register's API files the Food and Nutrition Service's documents after 2026-06-01 under the
  agency `food-and-nutrition-administration`, not `food-and-nutrition-service`, which returned none of them on
  2026-12-01, so each check uses the first. On 2026-12-01 there was no final rule on either. (Added 2026-12-01; the
  API's agency list and documents, read 2026-12-01, not stored.)
- The start of a new matching program between CMS and the Department of Education's Federal Student Aid, whose notice
  CMS published on 2026-11-16, Federal Register document 2026-23237 at 91 FR 73601, "Privacy Act of 1974; Matching
  Program", so that CMS and state agencies can verify educational enrollment for community engagement under section
  1902(xx) of the Act. The notice says the program "will commence not sooner than 30 days after publication of this
  notice", on conditions it names. (Corrected 2026-12-01: said "2026-11-16: CMS and the Department of Education's
  Federal Student Aid publish notice of a new matching program", "Privacy Act; Matching Program" and "Event: its
  publication, and the matching program's start."; Federal Register API, read 2026-12-01, not stored.) Rows: none yet;
  it bears on the rows on verification that increment 2.6b writes, since the match reports an enrollment status that
  the school or institution determines under 42 CFR 435.552(c), school-determines-enrollment-status. (Corrected
  2026-12-01: said "it bears on the rows on school and on verification that increments 2.4 and 2.6b write."; the
  notice, 91 FR 73601 to 73602, read 2026-12-01, not stored, gives the match as a way to verify enrollment.) (Added
  2026-11-13; the Federal Register's public inspection copy, read 2026-11-13, not stored.)
- A final rule or a further correction notice for the interim final rule. Rows: every row citing a section the
  interim final rule adds or amends, 42 CFR 435.550 through 435.563 among them, and every row whose Tier is
  preamble, all of which rest on the interim final rule's preamble. (Corrected 2026-11-14: said "Every row citing
  42 CFR 435.558, and the seven preamble rows."; full review 2026-11-14, rows R1-S4, corpus R3-S4, red team R4-10
  and cold reader R5-B2; read in docs/domain/cms-2454-ifc/2026-11094.xml:3408, :3418 and :3460.)
  Rows also: `most-subject-to-community-engagement-also-renewed-every-6-months`, the preamble row increment 2.7b-2 adds;
  every row whose Note names the open question "For the adult expansion group from 2027, which governs how often
  eligibility is renewed: the regulation's 12 months or the statute's 6?", since a final rule or a correction could
  change the 12 months of 42 CFR 435.916(a)(1) as the interim final rule reprints it; and
  `renewal-completed-by-end-of-eligibility-period`, whose Note reads the preamble on the outer bound of 42 CFR
  435.558(d)(2)(ii). (Added 2026-12-03; read in docs/domain/cms-2454-ifc/2026-11094.xml:4237 and :2097.)
  Rows also: the 31 rows increment 2.5a adds, in the topic on monthly income, income counted as work hours, and seasonal
  workers, from `monthly-income-at-least-minimum-wage-times-80-hours` to
  `income-as-hours-only-below-threshold-without-information-on-hours`, all but the three on 42 CFR 435.603(h),
  `applicants-budget-period-current-monthly-household-income`,
  `current-beneficiaries-budget-period-current-monthly-or-projected-annual` and
  `budget-period-may-include-reasonably-predictable-future-income`; each of the 31 names a final rule in its Recheck.
  Three of them rest on texts outside the interim final rule, `federal-minimum-wage-7-25-an-hour`,
  `seasonal-worker-defined` and `seasonal-basis-defined`, and a final rule could change how § 435.552 uses them (an
  inference). (Added 2026-12-08; read in the rows' Recheck in docs/domain/community-engagement-extract.md.)
- The next eCFR check of the part 431 sections, read as of 2026-10-15. Every row citing 42 CFR part 431.
- The next eCFR check of 29 CFR 500.20 and 42 CFR 435.603, stored as of 2026-12-04. The stored text of § 500.20 links to
  an amendment published at 91 FR 75737, Nov. 23, 2026, Federal Register document 2026-23777, effective 2027-01-22,
  which amends § 500.20(h)(4) only and leaves (s)(1) as stored. Event: eCFR shows an amendment of either section. Rows:
  every row whose Recheck names this check, `seasonal-worker-defined`, `seasonal-basis-defined`,
  `monthly-income-determined-from-magi-based-household-income`,
  `seasonal-average-income-determined-from-magi-based-household-income`,
  `applicants-budget-period-current-monthly-household-income`,
  `current-beneficiaries-budget-period-current-monthly-or-projected-annual` and
  `budget-period-may-include-reasonably-predictable-future-income`. (Added 2026-12-08; read in
  docs/domain/sources/ecfr/2026-12-04/29-cfr-500.20.xml:4 and its manifest entry.) The check reads 26 CFR 1.45R-1 too,
  Treasury's definitions for the credit of 26 U.S.C. 45R, stored as of 2026-12-04, which the Notes of
  `seasonal-worker-defined` and `seasonal-basis-defined` quote. (Added 2026-12-08; full review 2026-12-08, corpus R3-1;
  read in docs/domain/sources/ecfr/2026-12-04/26-cfr-1.45R-1.xml:4 and :34.)
- An amendment of the federal minimum wage rate in 29 U.S.C. 206(a)(1), whose (C) sets $7.25 an hour, the rate 42 CFR
  435.552(a)(6), (a)(7), (e)(2), (f) and (g) use; the $580 the preamble gives for 2026 is $7.25 times 80 hours, and it
  changes when the rate does. Event: an Act amending the rate, or a later edition of the United States Code that shows
  one. Rows: every row that uses $7.25 or $580, or whose Recheck names the amendment,
  `monthly-income-at-least-minimum-wage-times-80-hours`, `monthly-income-at-least-federal-minimum-wage-times-80-hours`,
  `federal-minimum-wage-7-25-an-hour`, `applicable-minimum-wage-is-federal-rate-in-effect-when-applied`,
  `no-tipped-wage-for-the-income-threshold`, `no-youth-introductory-wage-for-the-income-threshold`,
  `no-state-minimum-wage-for-the-income-threshold`,
  `seasonal-worker-average-monthly-income-at-least-minimum-wage-times-80-hours`,
  `seasonal-worker-average-income-at-least-federal-minimum-wage-times-80-hours`,
  `monthly-income-determined-from-magi-based-household-income`,
  `monthly-income-counts-earned-and-countable-unearned-income`,
  `monthly-income-counts-income-of-everyone-in-the-household`,
  `monthly-income-taken-for-each-month-of-the-review-period`,
  `current-beneficiaries-budget-period-current-monthly-or-projected-annual`,
  `budget-period-may-include-reasonably-predictable-future-income`,
  `income-below-threshold-may-be-counted-as-work-hours`,
  `income-as-work-hours-is-income-divided-by-federal-minimum-wage`,
  `predictable-changes-method-used-the-same-way-for-eligibility-and-compliance`,
  `seasonal-average-is-the-6-months-before-the-month-assessed`,
  `income-credited-as-work-hours-combined-with-other-activities` and
  `income-as-hours-only-below-threshold-without-information-on-hours`. (Added 2026-12-08; read in
  docs/domain/sources/govinfo/29-usc-206-2024-edition-2026-12-08.html:21 and
  docs/domain/cms-2454-ifc/2026-11094.xml:634.)
- A CMS model notice of noncompliance, which the research found none of (ledger L2-17, research L6 finding 1), or
  further CMS guidance. The seven rows
  for what the notice must say, from `notice-says-how-to-show-compliance` to
  `notice-gives-hardship-information-where-elected`, and the four SMD 26-001 rows. Such guidance includes a notice for a
  person whose denial or disenrollment is suspended in the hold harmless period of CMS's letter SMD 26-006: the open
  question "What does a notice say to a person whose denial or disenrollment is suspended in the hold harmless period?"
  and the row `hold-harmless-state-must-still-assess-every-application-and-renewal`, which raised it. (Added 2026-12-02;
  read in docs/domain/open-questions.md, the question's Raised.)
  Such guidance includes guidance or rulemaking that reconciles 42 CFR 435.916(a)(1) with SSA 1902(e)(14)(L), or that
  revises SMD 26-001; the additional guidance on section 71112 that SMD 26-001's footnote 16 says CMS expects to issue
  (`docs/domain/sources/cms/smd-26-001.txt`, lines 250 and 251); and the future guidance on how to implement the
  community engagement requirements and their implications for renewals that the letter says CMS plans (lines 176 and
  177). Rows: the 30 rows increment 2.7b-2 adds, in the topic on renewals every 6 months, from
  `six-month-redeterminations-scheduled-from-first-quarter-after-2026` to
  `state-plan-amendment-for-six-month-renewals-by-march-31-2027`, each of whose Recheck names such guidance. Open
  questions: "For the adult expansion group from 2027, which governs how often eligibility is renewed: the regulation's
  12 months or the statute's 6?", "For an applicant from 2027, which governs how far back eligibility reaches: the
  regulation's third month before the month of application, or the statute's month before for the adult expansion group
  and second month before for everyone else?", "From 2027, how far back does Medicaid reach for a person described in
  SSA 1902(a)(10)(A)(i)(VIII) who is enrolled under a section 1115 demonstration: the month before the month of
  application, or the second month before?", "Is community engagement assessed for a month of retroactive eligibility,
  and on which months?", "Under SMD 26-001's first transition path, on what date does the new 6-month eligibility
  period begin for a person whose 12-month period began more than 6 months before January 1, 2027?" and "For a person
  in the adult expansion group whose renewal is initiated before January 1, 2027 and completed on or after it, is the
  new eligibility period 6 months or 12?". (Added 2026-12-03; decision record 0018; full review 2026-12-03, red team
  R4-1; read in docs/domain/sources/cms/smd-26-001.txt:176 and :250.)
