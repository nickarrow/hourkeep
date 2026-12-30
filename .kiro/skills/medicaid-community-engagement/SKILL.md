---
name: medicaid-community-engagement
description: Use for anything about Medicaid work requirements, also called community engagement, and the letters about them. Covers who must meet them and who is exempt or excluded, such as parents and caregivers, pregnant or postpartum people, veterans, American Indians and Alaska Natives, former foster youth, people on SNAP or TANF, in treatment or in jail, and people who are medically frail or have special medical needs, such as a serious illness, disability, mental illness or substance use disorder; what counts, such as 80 hours of work, volunteering, training or school, or enough income; exceptions for a month, such as a hospital stay, a disaster or high unemployment; how the state checks its records or a person's proof, and which months; letters saying the state cannot confirm someone met them, deadlines and when a letter counts as received; losing coverage, appeals and fair hearings; the 2027 renewal changes; and Colorado's deadlines. Restates cited rows from docs/domain/community-engagement-extract.md.
---

# Medicaid community engagement

This skill restates rows of `docs/domain/community-engagement-extract.md` in short form and holds no rule of its own.
Its rule items are in the topic files listed under Topics, and each ends with its row's identifier and citation. The
row, with its stored source, quoted words and limits, is the authority, and where the skill and a row differ, the row
wins. State facts are in `docs/domain/states/federal.json` and `docs/domain/states/co.json`; policy questions nobody
has answered yet are in `docs/domain/open-questions.md`, which also keeps, under their old titles, the questions a
published source has since answered and those whose part moved to the state facts (Added 2026-12-09; decision record
0022). The file also holds the working answers HourKeep acts on until a published source settles a question (Added
2026-12-10; decision record 0023). Paths that begin with docs/ are from the repository root,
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
Label an answer that turns on a state's election, such as its use of the hold harmless period, Conditional on that
election, name it and do not guess it; whether CMS approved it is Deferred until the state or CMS publishes it, and the
person asks their Medicaid agency. (Added 2026-12-10; full review 2026-12-10, cold reader R5-1.)
For Colorado, HCPF's FAQ page says Colorado "has received preliminary approval from" CMS for a hold harmless period that
"extends through June 30, 2027", the state fact co: cms-offers-optional-hold-harmless-period-through-june-30-2027. That
is the State's statement and not CMS's approval: give it as HCPF's words, labeled Conditional, say CMS has published no
approval, so whether CMS approved it stays Deferred, and name HCPF as the agency to ask. (Added 2026-12-22; read in
docs/domain/sources/colorado/hcpf-work-requirements-faqs-2026-12-22.html:411.)
A session answering a person may use a working answer in `docs/domain/open-questions.md`, as decision record 0023 sets
out: it labels it Conditional, says it is HourKeep's working answer and not published by CMS, names its open question
by title and any state's choice it turns on, and gives its next step. It never uses an understanding by itself. (Added
2026-12-10; decision record 0023.)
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
  who is medically frail after the court rulings of 2026-10-29 and 2026-12-28, the State's list of conditions, and how
  the State verifies the status. Read it before answering any question about those. (Corrected 2026-12-29: said "after
  the 2026-10-29 court ruling"; decision record 0013.)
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
  expansion group, how far back coverage reaches for applications from 2027 and whether the requirement is assessed for
  those months, and what CMS's letter SMD 26-001 says of renewals in 2027, such as for people who apply, for households
  and on moving between groups. Read it before answering those. (Added 2026-12-09, the words on whether the requirement
  is assessed for those months; read in docs/domain/sources/cms/cib-2026-11-18.txt:647.)
- [Monthly income, income counted as work hours, and seasonal workers](references/income-and-seasonal-work.md): a
  monthly income of at least the federal minimum wage times 80 hours, the 6-month average for seasonal workers and who
  they are, how monthly income is determined, and income counted as hours of work. Read it before answering those.
- [Household income: whose income counts, and what counts as income](references/household-income.md): who is in a
  person's household, whose income household income sums and whose it leaves out, what counts as income and what is
  left out of it, and who must file a tax return. (Added 2026-12-24: and filing status, meaning when a person is
  considered married, and who is a surviving spouse or a head of household; full review 2026-12-24, corpus R3-10.) Read
  it before answering those. The household here is the household of 42 CFR 435.603(f), for income; the household of the
  SNAP exclusion is another, in the open question "What does household mean in the SNAP exclusion of
  42 CFR 435.554(c)(7)?".
- [What else counts as income: adjusted gross income, the Code's exclusions, and the Medicaid statute's disregards](references/what-else-counts-as-income.md):
  adjusted gross income, the standard deduction for filing, exclusions such as interest on state and local bonds and
  foster care payments, pay put before tax into a cafeteria plan or a 401(k) arrangement, and the Medicaid statute's
  disregards of parent mentor pay, lottery and gambling winnings and pay for a clinical trial. Read it before answering
  those.
- [Pay put into a retirement plan: 403(b) annuities, 457 deferred compensation and Roth contributions](references/pay-put-into-a-retirement-plan.md):
  pay put into a 403(b) annuity, a 457 deferred compensation plan, a designated Roth account or a pension-linked
  emergency savings account, when the Code counts it, or a payment from it, as gross income, rollovers, the tests of a
  qualified cash or deferred arrangement under 401(k)(3), and the limits on elective deferrals. Read it before answering
  those.
- [Health coverage, dependent care and adoption assistance from an employer](references/health-coverage-dependent-care-and-adoption-assistance-from-an-employer.md):
  amounts received under an accident or health plan, an employer's contributions to health coverage, an Archer MSA or a
  health savings account, and dependent care and adoption assistance, when the Code counts each as gross income, and
  their limits. Read it before answering those.
- [Other exclusions from gross income: meals, fringe benefits and military pay](references/other-exclusions-from-gross-income.md):
  meals and lodging an employer furnishes, fringe benefits such as employee discounts and transportation fringes,
  educational assistance, Trump account contributions, group-term life insurance, and military, volunteer firefighter
  and first responder pay and benefits, when the Code counts each as gross income, and their limits. Read it before
  answering those.
- [Death benefits, injury payments and disaster relief](references/death-benefits-injury-payments-and-disaster-relief.md):
  life insurance and other death benefits, insurance paid for living expenses when a person loses the use of their home
  to a casualty or its threat, qualified assignments of personal injury liability, disaster relief, awards to the
  wrongfully incarcerated and interest on property the IRS seized, when the Code leaves each out of gross income, and
  their limits. Read it before answering those.
- [More exclusions from gross income: cancelled debts, a home sold, scholarships and tribal benefits](references/more-exclusions-from-gross-income.md):
  debts discharged, such as in bankruptcy or insolvency, student loans discharged for certain work or on a death or
  disability, gain on a principal residence sold, savings bonds used for higher education, a minister's housing or
  rental allowance, scholarships, payments into a Medicare Advantage MSA, and Indian health care and general welfare
  benefits, when the Code leaves each out of gross income, and their limits. Read it before answering those.
- [How the state verifies: reliable information first, then what a person sends](references/how-the-state-verifies.md):
  how a state checks its records before asking a person, when it may ask, what documents it may require before and
  from 2028, what else it must accept, and the order of checks. Read it before answering those.
- [What a person may be asked for](references/what-a-person-may-be-asked-for.md): when a state may ask for more, the
  explanation or documents it may seek, the time to send them, no denial before asking, financial data from other
  agencies, pregnancy, date of birth and household, and self-attestation. Read it before answering those.
- [The state's data sources and its verification plan](references/state-data-sources-and-verification-plan.md): the
  federal data service, other data sources and attestation, the verification plan, a student's consent before a
  school-enrollment check, and whom a state may not use to decide compliance, such as managed care plans. Read it before
  answering those.
- [How each activity and exclusion is verified](references/how-each-activity-and-exclusion-is-verified.md): how a state
  checks work, community service, work programs, school and income, and exclusions such as former foster youth, American
  Indians, caregivers, veterans, TANF, SNAP, treatment, jail and pregnancy, and CMS's guidance for states. Read it
  before answering those.
- [Outreach about the requirement](references/outreach-about-the-requirement.md): whom the state must tell about the
  requirement, including people who may be excluded, and when, such as before it starts and at renewal. Also, what the
  notice says, how it is sent, and sending it with other notices or through managed care plans. Read it before answering
  those. (Corrected 2026-12-22: said "What the notice says and how it is sent are to come."; full review 2026-12-21, red
  team R4-7.)
- [What states report to CMS](references/what-states-report-to-cms.md): the data each state must send CMS on people who
  apply for and get Medicaid, including those subject to the requirement, how good the data must be, and what CMS may do
  when they fall short or show a problem, such as requiring more outreach notices. Read it before answering those.
- [The other letters a person holds](references/the-other-letters-a-person-holds.md): the letters and forms
  besides a notice of noncompliance: renewal forms and renewal notices, what any notice of an eligibility decision must
  say, free language help and disability access, notices sent electronically, and how a person applies and sends
  information. Read it before answering those.
- [What follows a denial](references/what-follows-a-denial.md): what the hearing rules' words mean, when a notice may
  come with less than 10 days, coverage until a person is found ineligible, a person's rights at a fair hearing, the hearing
  decision and what follows it, and the premium tax credit after a denial for not meeting the requirement. Read it
  before answering those.

## Precedence

When two sources disagree, this is the order. It comes from the epic design,
`docs/epics/0001-policy-corpus/design.md`, under "A rule row" and "What has to be true of every rule".

- For 42 CFR 435.557 and 435.558, the June 29, 2026 correction,
  `docs/domain/sources/federal-register/C1-2026-11094.xml`, governs over the June 3, 2026 printing of the interim
  final rule. The manifest marks the June 3 printing superseded for those two sections. For the rest of the interim
  final rule, the June 3 printing governs.
- The extract governs over the older analysis files in `docs/domain/`: `cms-2454-ifc/rule-extract.md` and
  `cms-2454-ifc/state-options.md`. Where one of them says something no row says, it is unverified until a row
  carries it. (Corrected 2026-12-22: said "`cms-2454-ifc/what-matters-most.md`,"; increment 2.8c retired it;
  decision record 0026.) (Corrected 2026-12-29: said "`cms-2454-ifc/state-options.md` and
  `hr1/HR1-Impact-Summary.md`"; increment 3a retired the summary; decision record 0037.)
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
  states, Colorado among them, and call its reach elsewhere an open question, on which HourKeep holds a working answer,
  restated in the topic on people who are medically frail; the injunctions, limited to the plaintiff states, say nothing
  of the vacatur's reach elsewhere and do not displace it; for a state using the hold harmless period, SMD 26-006
  narrows the question (Added 2026-12-10; full review 2026-12-10, red team R4-8 and rows R1-3.). On 2026-12-28, in
  Taylor v. Kennedy, D. Md. 1:26-cv-03705, docket entry 90 vacated "the challenged provisions of the Interim Final Rule
  at 42 C.F.R. §§ 435.554(c)(5)(i), 435.554(c)(5)(i)(B), 435.557(f)(1), 435.557(f)(1)(ii), 435.557(a)(vii), (viii), and
  91 Fed. Reg. at 33405"; read with its memorandum opinion, entry 89, as HourKeep reads them, the order vacates the
  impairment words, the stable recovery carve-out, the 12-month limit on claims and encounter data for medical frailty
  and the limit of one sworn statement per period of enrollment from 2028, leaving open whether that paragraph's
  permission to accept a statement falls with it, enjoins no one and has no State as a party,
  so its reach is an open question, on which HourKeep holds a working answer, restated in the topic on people who are
  medically frail (Corrected 2026-12-29: said "by its docket text," and "HourKeep has not read the order, whose reach is
  not known, and the opening prose of the topic files on people who are medically frail, on how the state verifies and
  on how each activity and exclusion is verified says what a session does until it is read"; read in
  docs/domain/sources/courts/taylor-v-kennedy-1-26-cv-03705-90.txt:38 to :40; decision record 0013.) (Added 2026-12-28;
  docket text of entry
  90 at the docket and watch check of 2026-12-28, not stored; the close-out's review of 2026-12-28, red team finding 13;
  decision record 0036.). Where an order does not state its reach, or an order and its memorandum differ, the row quotes
  each and picks no side, and the question goes in `docs/domain/open-questions.md`. A ruling that upholds a provision
  changes no row.
- Where federal law lets a state choose, the state's own rule governs within the federal limit. Colorado's 60
  calendar days to ask for a hearing sit inside the 90-day ceiling of 42 CFR 431.221(d), and Colorado's rule makes
  the reinstatement that 42 CFR 431.231(a) leaves optional a must. Both are in `docs/domain/states/co.json`. A
  state's draft rule chooses nothing until it is adopted.
- Where two sources conflict, whatever their tiers, the row cites both, the question goes in
  `docs/domain/open-questions.md`, and the topic file that holds the row says there is a conflict without picking
  a side, in prose at the start of the row's group.
- An understanding or a working answer in `docs/domain/open-questions.md`, as decision record 0023 sets out, ranks
  below every published source, and no row rests on either. A published source that speaks to the question governs as
  soon as it does. A working answer on a question open because two sources conflict says what HourKeep does until the
  conflict is settled and settles nothing, so the rows and the topic file's prose still pick no side. (Added
  2026-12-10; decision record 0023.)
- The plain question, summary and plain working answer an open question in `docs/domain/open-questions.md` holds, as
  decision record 0028 sets out, restate its title and fields and rank below them and below every row; no row, rule
  item, state fact or working answer rests on one, and a session names the question by its title and relies on its
  fields. (Added 2026-12-16; decision record 0028.)

## Watch list

The watch list, in [watch-list.md](watch-list.md) beside this file, holds each date or event that could change a row or
a state fact, with the rows and state facts it could change and dated notes of the checks made against it. A session
reads it before answering a question on a court case or order, a rule, correction or guidance still to come, a State's
election or CMS's approval of one, or a date the skill names, and before changing any row.
