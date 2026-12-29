# CMS-2454-IFC — Authoritative Rule Extract
Status as of 2026-10-19: `docs/domain/community-engagement-extract.md` is the authority wherever it has rows. This
file is corrected a topic at a time and will be retired by epic 0001, and the word "Authoritative" in its title
predates that. (Added 2026-10-19; full review 2026-10-19, red team 8.)

**Source:** Medicaid Program; Community Engagement Requirement for Certain Individuals
**Citation:** 91 FR 33348–33482 (June 3, 2026) · FR Doc. 2026-11094 · RIN 0938-AV98
**As corrected at:** **91 FR 39028 (June 29, 2026), FR Doc. C1-2026-11094** — republishes **§ 435.557 and
§ 435.558 in their entirety.** The June 3 printing put § 435.557(f)(1)(ii)(B) through (g)(1) inside
§ 435.558(a)(2) and § 435.557(g)(2) straight after (f)(1)(ii)(A). It printed § 435.558(a)(2)(i) with the end of
§ 435.557(f)(1)(ii)(A) in place of its own words, and ran those lost words onto the end of § 435.557(g)(1). The
correction puts the paragraphs back in order and restores both; every other paragraph of the two sections reads word
for word as printed June 3, § 435.557(c)(2) included. Cite the pair. (Corrected 2026-10-17: said "The change is
editorial (a misplaced § 435.557(c)(2) block relocated, one merged-word typo), but **paragraph designations inside
§ 435.557 shifted.**"; L1-5.)
**Effective:** July 31, 2026 (already in force)
**Comment period:** Closed July 31, 2026 · Docket CMS-2026-2047
**Implements:** SSA § 1902(xx), added by § 71119 of Public Law 119-21
**Creates:** 42 CFR §§ 435.550–435.563
**Local source:** `2026-11094.txt` (plain text of the June 3 printing; for §§ 435.557 and 435.558 use
`../sources/federal-register/C1-2026-11094.xml`, the June 29 correction) · `SECTION-INDEX.txt` (navigation)
(Corrected 2026-10-17: said "`2026-11094.txt` (plain text)"; L1-4.)
**Validated:** August 16, 2026 — see `../../audit/validation-findings-2026-08.md` § G for the corrections
folded in and for content this extract still omits.

> **Two caveats on using this document.**
> 1. It extracts the **IFC only.** The income pathway depends on **§ 435.603** (MAGI methodology), which is
>    pre-existing regulation. **Its text is now extracted at
>    [`../supporting-regs/README.md`](../supporting-regs/README.md) § 1** (added 2026-08-16, commit
>    `b9b9594`). **Cite the rows of the topic on household income, from magi-child-defined to
>    filing-exemption-amount-has-section-151d-meaning-and-is-zero-for-151d2-individual in
>    docs/domain/community-engagement-extract.md, and their stored source, for any household-income or countable-income
>    claim.** (Corrected 2026-12-13: said "For any household-income or countable-income claim, cite that document, not
>    this one."; full review 2026-12-13, corpus R3-6.) (Added 2026-12-23: for a claim on adjusted gross income, the
>    Code's exclusions from gross income beyond the household income topic, or the Medicaid statute's disregards, cite
>    the rows of the topic on what else counts as income, from
>    adjusted-gross-income-is-gross-income-minus-trade-or-business-deductions-not-of-an-employee to
>    first-2000-of-rare-disease-clinical-trial-compensation-disregarded-for-income-eligibility; full review 2026-12-23,
>    corpus R3-7 and do-it R6-5.) (Added 2026-12-24: the household income range ends at
>    married-individual-living-apart-with-child-not-considered-married; for a claim on pay put into a retirement plan,
>    cite the rows of the topic on pay put into a retirement plan, from
>    annuity-contributions-by-501c3-or-public-school-employer-excluded-from-gross-income-within-section-415-limit to
>    elective-deferral-limit-increased-for-qualified-employees-of-qualified-organizations; full review 2026-12-24,
>    corpus R3-7.) (Added 2026-12-25: for a claim on when the Code counts as gross income, or leaves out of it, meals
>    and lodging an employer furnishes, fringe benefits such as employee discounts and transportation fringes,
>    educational assistance, Trump account contributions, group-term life insurance, or military, volunteer firefighter
>    and first responder pay and benefits, cite the rows of the topic on other exclusions from gross income, from
>    meals-or-lodging-furnished-for-the-convenience-of-the-employer-excluded-from-gross-income to
>    qualified-first-responder-retirement-payments-excluded-up-to-annualized-excludable-disability-amount; for one on
>    life insurance and other death benefits, insurance paid for living expenses when a person loses the use of their
>    home to a casualty or its threat, qualified assignments of personal injury liability, disaster relief, awards to
>    the wrongfully incarcerated or interest on property the Internal Revenue Service seized, cite the rows of the topic
>    on death benefits, injury payments and disaster relief, from
>    amounts-received-under-life-insurance-contract-paid-by-reason-of-death-of-insured-excluded-from-gross-income to
>    interest-received-from-federal-government-in-action-to-recover-property-seized-by-internal-revenue-service-excluded
>    in docs/domain/community-engagement-extract.md; and for one on debts discharged, such as in bankruptcy or
>    insolvency, student loans discharged for certain work or on a death or disability, gain on a principal residence
>    sold, savings bonds used for higher education, scholarships, Indian health care and general welfare benefits, or
>    the other exclusions that topic holds, cite the rows of the topic on more exclusions from gross income, from
>    discharge-of-indebtedness-in-title-11-case-or-when-taxpayer-is-insolvent-excluded-from-gross-income to
>    scholarship-for-qualified-elementary-or-secondary-education-expenses-of-eligible-student-excluded; decision record
>    0035.) Anything § 435.603-related in this file is the IFC's *characterization* of § 435.603 and is one source tier
>    down.
> 2. Where this document breaks out § 435.603 into `(d)`, `(e)`, `(f)`, that breakdown is **preamble**.
>    The regulatory text at § 435.552(f)(2) and (g)(2) says only "as defined at § 435.603."
>    One such gloss — "the total income of everyone in the household" — was **wrong and user-unfavorable**,
>    and is corrected in § 2.6 below. Treat every other (d)/(e)/(f) breakdown here with the same suspicion.

> **Terminology note.** CMS calls Public Law 119-21 the "Working Families Tax Cut (WFTC) legislation."
> The requirement is the **community engagement requirement**, not "work requirements." Use CMS
> terminology in code and docs; "work requirements" is acceptable in user-facing copy where it aids
> comprehension.

---

## 0. The three-tier status model

Now rows specified-excluded-individual-not-subject-to-community-engagement,
assessment-not-applied-to-specified-excluded-individuals,
mandatory-exception-deemed-to-have-met-the-requirement-for-the-month,
inmate-in-the-3-months-before-the-month-is-a-mandatory-exception,
specified-excluded-individuals-are-not-deemed-compliant, state-may-elect-the-short-term-hardship-exception,
hardship-exception-not-applied-to-specified-excluded-individuals,
state-must-apply-an-exclusion-whenever-it-has-sufficient-information,
specified-excluded-individual-is-a-mandatory-exception,
mandatory-exception-covers-a-reviewed-month-after-an-exclusion-ends in docs/domain/community-engagement-extract.md
(2026-12-14).

This is the single most important structural fact. HourKeep currently has one flat `isExempt`
boolean. (Unverified 2026-12-14: no stored source holds this; searched the repository with git grep for "isExempt",
found only in this file and a research record.)

So when someone loses exclusion status, they are deemed compliant for every month in the review period during which
they were excluded. This is the rule's main transition protection. (Unverified 2026-12-14: the first sentence is
mandatory-exception-covers-a-reviewed-month-after-an-exclusion-ends, and no stored source holds the second; searched
docs/domain/cms-2454-ifc/2026-11094.xml for "transition protection" and for "transition" near "protect".)

---

## 1. Applicable individual — § 435.551

Now rows applicable-individual-defined, applicable-individual-under-the-state-plan,
applicable-individual-under-a-demonstration, requirement-applies-in-the-50-states-and-dc,
demonstration-populations-reviewed-for-community-engagement, cms-identified-13-demonstration-populations-in-8-states
in docs/domain/community-engagement-extract.md (2026-10-23).

- **44 jurisdictions have a population subject to the requirement: 43 States + DC.** (Corrected 2026-10-23: said
  "**44 jurisdictions are in scope: 43 States + DC.**"; full review 2026-10-23, corpus against source 7.) The
  figure is the interim final rule's burden estimate, which estimates that 44 jurisdictions, 43 States and the
  District of Columbia, provide medical assistance subject to section 1902(xx) of the Act (91 FR 33427). (Added
  2026-10-23; read in docs/domain/cms-2454-ifc/2026-11094.xml:2478.)
- In June 2026 CMS published a list of § 1115 waiver programs containing subject individuals, naming three
  non-expansion States — **Georgia, Tennessee, and Wisconsin** — plus § 1115 populations inside five expansion
  States: **Hawaii, Massachusetts, New York, Oregon, and Utah**. An § 1115 enrollee in those five may be subject
  even though the State also runs a state-plan adult group. **Out of scope:** Alabama, Florida, Kansas,
  Mississippi, South Carolina, Texas, Wyoming. (Unverified 2026-10-23: no stored source holds this; searched
  docs/domain/sources/ and docs/domain/cms-2454-ifc/2026-11094.xml for "Georgia", "Tennessee", "Wisconsin",
  "Hawaii", "Utah", "Alabama" and "Wyoming"; the hits are on States' earlier demonstrations (2026-11094.xml:307,
  :314), on a footnote citing Georgia's request to extend its demonstration (:335) and on Colorado's border towns,
  and none names a State's population as subject or a State as out of scope.
  Row cms-identified-13-demonstration-populations-in-8-states carries the count from CMS's deck of 2026-07-27, slide
  9, and does not name the States.) (Corrected 2026-12-02: said "which is not stored,"; increment 2.7b-1 stored the
  deck. Its slide 9 lists, by postal code, the eight States this paragraph names as having a population subject to
  the requirement, and says nothing of which States are out of scope; read in
  docs/domain/sources/cms/ce-requirement-ifc-deck-2026-07-27.txt:104 to :124.)
- Age under 19 and Medicare also appear as mandatory exceptions in § 435.553, so there is deliberate belt-and-braces
  overlap, at § 435.553(a)(1) and (a)(2) (91 FR 33471). (Added 2026-10-23; read in
  docs/domain/cms-2454-ifc/2026-11094.xml:3625 and :3626.)

---

## 2. Demonstrating community engagement — § 435.552

### 2.1 The seven pathways — § 435.552(a)

Now rows one-or-more-ways-meets-the-requirement-for-a-month, work-at-least-80-hours,
community-service-at-least-80-hours, work-program-at-least-80-hours, educational-program-at-least-half-time,
combination-of-activities-at-least-80-hours, monthly-income-at-least-minimum-wage-times-80-hours,
seasonal-worker-average-monthly-income-at-least-minimum-wage-times-80-hours,
state-must-offer-every-way-to-meet-the-requirement in docs/domain/community-engagement-extract.md (2026-12-08).

### 2.2 Definitions — § 435.552(b)

Now rows community-service-defined, community-service-organizations-include-501c3-and-others,
community-service-organization-oversees-no-partisan-purpose,
community-service-organization-tracks-type-dates-hours-and-contact, community-service-only-through-an-organization,
state-decides-which-activities-are-community-service, state-may-not-limit-community-service-to-501c3-organizations,
court-ordered-or-other-mandated-service-counts, educational-program-institution-of-higher-education,
institution-of-higher-education-five-conditions, institution-of-higher-education-also-includes,
nonprofit-institution-under-the-higher-education-act, state-under-the-higher-education-act,
educational-program-career-and-technical-education, career-and-technical-education-defined,
recognized-postsecondary-credential-defined, educational-program-high-school, high-school-defined,
educational-program-state-approved-high-school-equivalency, self-study-outside-a-state-approved-program-does-not-count,
work-for-money, work-for-goods-or-services, unpaid-work-other-than-community-service,
self-employment-and-independent-contracting-are-work, unpaid-internships-and-job-trial-periods-are-work,
caregiving-hours-below-80-count-as-unpaid-work, work-program-wioa-title-i, work-program-trade-act-section-236,
work-program-state-employment-and-training, work-program-for-veterans-dol-or-va, work-program-workforce-partnership,
workforce-partnership-defined, workforce-partnership-certification,
provider-run-programs-and-medicaid-supported-employment-are-not-work-programs,
unemployment-insurance-job-search-counts-when-consistent-with-a-work-program in
docs/domain/community-engagement-extract.md (2026-12-01).

Work has three components, in any combination. The preamble says work includes the three "and any combination of the
three" at 91 FR 33398. (Added 2026-12-01; read in docs/domain/cms-2454-ifc/2026-11094.xml:1810.)

Work explicitly includes in-kind compensation, such as free or reduced rent for a property manager. The preamble gives
the example of a property manager or building superintendent at 91 FR 33355. (Added 2026-12-01; read in
docs/domain/cms-2454-ifc/2026-11094.xml:440.)

An educational program can be a State-approved program of study leading to a certificate of high school equivalence
(GED), for an applicable individual who has not received a high school diploma. The preamble gives "a GED program
offered at a community college" as an example of a State-approved program at 91 FR 33357. (Added 2026-12-01; read in
docs/domain/cms-2454-ifc/2026-11094.xml:3554 and :510.)

### 2.3 Enrollment status — § 435.552(c)

Now rows school-determines-enrollment-status, enrollment-begins-first-day-of-term,
enrollment-continues-through-vacation-and-recess, enrollment-ends-at-end-of-month-of-leaving,
school-break-keeps-the-status-before-the-break, six-semester-hours-can-be-half-time-if-the-institution-says-so,
half-time-student-as-the-institution-determines in docs/domain/community-engagement-extract.md (2026-12-01).

Now rows
state-must-try-reliable-information-such-as-school-or-clearinghouse-data-for-enrollment-then-seek-it-from-the-person,
school-determines-enrollment-status,
state-must-obtain-community-engagement-information-through-the-secretarys-electronic-service,
secretary-may-find-no-waiver-needed-for-a-direct-connection-to-a-federal-data-source in
docs/domain/community-engagement-extract.md (2026-12-20).

### 2.4 Less-than-half-time education hours — § 435.552(d)

Now rows less-than-half-time-credit-hour-times-3-a-week, weekly-education-hours-times-weeks-in-a-month,
six-credit-hours-less-than-half-time-count-as-77-point-94-hours,
non-credit-hour-programs-count-class-and-activity-hours, non-credit-programs-count-hands-on-lab-and-clinical-hours in
docs/domain/community-engagement-extract.md (2026-12-01).

Credit-hour programs use the Carnegie Unit standard: 1 hr instruction + 2 hrs out-of-class make the 3 hours a week, and
4.33 is 52 weeks ÷ 12 months. The preamble says so at 91 FR 33358, the 4.33 in its footnote 33. (Added 2026-12-01; read
in docs/domain/cms-2454-ifc/2026-11094.xml:533 and :546.)

| Credit hours | Monthly hours |
|---|---|
| 1 | 12.99 |
| 2 | 25.98 |
| 3 | 38.97 |
| 4 | 51.96 |
| 5 | 64.95 |
| 6 | 77.94 |

Each figure is the credit hours times 3 times 4.33. The preamble gives 12.99 for 1 credit hour at 91 FR 33358, 77.94
for 6 at 91 FR 33359 and 51.96 for 4 at 91 FR 33360. (Added 2026-12-01; read in
docs/domain/cms-2454-ifc/2026-11094.xml:533, :576 and :628.)

### 2.5 Combination of activities — § 435.552(e)

Now rows work-service-and-program-hours-determined-separately, hours-added-together-for-the-total,
combination-of-activities-defined, school-hours-combined-only-when-less-than-half-time,
no-combining-school-hours-when-at-least-half-time, income-below-threshold-may-be-counted-as-work-hours,
income-as-work-hours-is-income-divided-by-federal-minimum-wage,
income-credited-as-work-hours-combined-with-other-activities,
income-as-hours-only-below-threshold-without-information-on-hours in docs/domain/community-engagement-extract.md
(2026-12-08).

### 2.6 Monthly income — § 435.552(f) · **the largest divergence from HourKeep**

Now rows monthly-income-at-least-federal-minimum-wage-times-80-hours, federal-minimum-wage-7-25-an-hour,
applicable-minimum-wage-is-federal-rate-in-effect-when-applied, no-tipped-wage-for-the-income-threshold,
no-youth-introductory-wage-for-the-income-threshold, no-state-minimum-wage-for-the-income-threshold,
monthly-income-determined-from-magi-based-household-income, monthly-income-counts-earned-and-countable-unearned-income,
household-income-is-sum-of-magi-based-income-of-household-members,
child-income-not-in-household-income-when-not-required-to-file,
tax-dependent-income-not-in-taxpayer-household-income-when-not-required-to-file,
household-of-taxpayer-not-claimed-as-tax-dependent,
household-of-individual-claimed-as-tax-dependent-is-claiming-taxpayers,
tax-dependent-other-than-spouse-or-child-household-under-nonfiler-rules,
child-claimed-by-one-parent-of-parents-not-filing-jointly-household-under-nonfiler-rules,
child-claimed-by-non-custodial-parent-household-under-nonfiler-rules,
custody-order-or-binding-agreement-establishing-physical-custody-controls,
custodial-parent-is-parent-with-whom-child-spends-most-nights,
household-of-nonfiler-is-individual-and-relatives-living-with-them,
nonfiler-household-includes-spouse-living-with-individual, nonfiler-household-includes-children-under-specified-age,
nonfiler-under-specified-age-household-includes-parents-and-siblings,
household-rules-age-is-19-or-21-for-full-time-students-as-state-elects,
married-couple-living-together-each-in-other-spouses-household,
taxpayer-unable-to-establish-tax-dependent-household-under-nonfiler-rules,
monthly-income-counts-income-of-everyone-in-the-household, monthly-income-not-only-earned-income,
monthly-income-taken-for-each-month-of-the-review-period in docs/domain/community-engagement-extract.md (2026-12-13).

Under § 435.603(f) composition follows **tax filing relationships**, and who lives with the individual where (f)(3)
and (f)(4) ask it, so it is **asymmetric and per-person**: two adults in one dwelling can have different households,
and there is no "the household," only *this individual's* household. (Corrected 2026-12-13: said "And under
§ 435.603(f) composition follows **tax filing relationships rather than residence**, so it is"; read in
docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:41 and :48.) (Added 2026-12-13: "asymmetric and per-person"
is an inference from § 435.603(f) that no row states; read in
docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:34 to :49.)

  > ⚠ **Source tier.** An earlier version of this line read "the total income of everyone in the household."
  > That is **CMS's preamble gloss** (91 FR 33348, at `2026-11094.txt:674`), **not the regulation**, and it
  > overstates income — the user-unfavorable direction, and exactly the error `docs/design.md` rules out. The
  > regulatory text is extracted at
  > [`../supporting-regs/README.md` § 1.1](../supporting-regs/README.md). **Cite the rows of the topic on household
  > income, from magi-child-defined to taxpayer-unable-to-establish-tax-dependent-household-under-nonfiler-rules in
  > docs/domain/community-engagement-extract.md, and their stored source, for any household-income claim.** (Corrected
  > 2026-12-13: said "Cite that, not this section, for any household-income claim."; full review 2026-12-13, corpus
  > R3-6.) (Added 2026-12-13: line 674 of the text is on 91 FR 33361, between its page markers for 91 FR 33361 at line
  > 658 and 91 FR 33362 at line 678; 91 FR 33348 is the document's first page, as line 7 of this file gives it; read in
  > docs/domain/cms-2454-ifc/2026-11094.txt:658 and :678 and docs/domain/cms-2454-ifc/rule-extract.md:7.)
  >
  > This is also why HourKeep must not compute a household figure: the blocker is **eliciting** the user's
  > tax filing structure, not summing. See `docs/design.md`.

### 2.7 Seasonal workers — § 435.552(g)

Now rows seasonal-worker-defined, seasonal-basis-defined,
seasonal-worker-average-income-at-least-federal-minimum-wage-times-80-hours,
budget-period-may-include-reasonably-predictable-future-income,
reasonably-predictable-changes-option-for-monthly-income,
predictable-changes-method-must-be-used-for-monthly-income-where-elected,
predictable-changes-method-used-the-same-way-for-eligibility-and-compliance,
seasonal-average-is-the-6-months-before-the-month-assessed, seasonal-average-at-renewal-taken-for-each-month-assessed in
docs/domain/community-engagement-extract.md (2026-12-08).

Those two categories are inclusive examples, not a closed test. (Added 2026-12-08: whether a worker outside agriculture
and holiday retail whose work comes only at certain seasons is a seasonal worker is the open question "Is a worker
outside agriculture and holiday retail whose work comes only at certain seasons a seasonal worker under 26 U.S.C.
45R(d)(5)(B)?" in docs/domain/open-questions.md; read in
docs/domain/sources/govinfo/26-usc-45r-2024-edition-2026-12-08.html:68.)

The IFC provides no verification rule for seasonal-worker status anywhere. (Added 2026-12-08: no row covers this yet;
the rows on verification are increments 2.6a's and 2.6b's.) (Added 2026-12-14: the preamble on verifying each activity,
its section II.I.6, is increment 2.6c's, not 2.6a's; decision record 0025.) (Added 2026-12-15: section II.I.6 is
increment 2.6d's, not 2.6c's; decision record 0027.) (Added 2026-12-20: no row of the topic on how each activity and
exclusion is verified gives one, by a search of its 43 rows for "seasonal".
state-should-verify-monthly-income-with-the-data-sources-it-uses-for-financial-eligibility has the State use the data
sources it uses for financial eligibility for the income routes, a seasonal worker's 6-month average among them;
verification-plan-supplement-has-the-state-say-for-each-factor-its-process-and-whether-it-requires-documentation and
verification-plan-supplement-lists-data-sources-a-state-may-or-must-use-for-qualifying-activities name "Seasonal Worker
Status" as a factor in CMS's template for a State's verification plan;
cms-functional-requirements-list-community-service-and-work-program-hours-by-self-declaration gives the 6-month average
for seasonal income; and
state-must-add-each-activitys-verified-hours-and-not-ask-when-reliable-information-already-shows-enough names seasonal
workers only in a topic's name. As the Note of
state-should-verify-monthly-income-with-the-data-sources-it-uses-for-financial-eligibility says, § 435.557(b) has the
agency verify that an applicable individual has demonstrated community engagement in accordance with § 435.552, which
holds the seasonal route, in state-must-verify-from-reliable-information-before-asking-the-person; read in
docs/domain/cms-2454-ifc/2026-11094.xml:1848,
docs/domain/sources/cms/magi-verification-plan-supplement-ce-2026-12-16.txt:138 and :276 and
docs/domain/sources/cms/key-functional-reqs-ce-2026-11-12.txt:271.)

---

## 3. Mandatory exceptions — § 435.553

Now rows mandatory-exception-deemed-to-have-met-the-requirement-for-the-month,
under-19-for-part-of-the-month-is-a-mandatory-exception, medicare-part-a-or-b-is-a-mandatory-exception,
mandatory-coverage-group-is-a-mandatory-exception, specified-excluded-individual-is-a-mandatory-exception,
inmate-in-the-3-months-before-the-month-is-a-mandatory-exception, mandatory-group-receiving-cash-assistance,
mandatory-group-receiving-ssi-or-qualified-severely-impaired, mandatory-group-qualified-pregnant-women-or-children,
mandatory-group-described-in-subsection-l1a-or-b, mandatory-group-qualified-family-members,
inmate-of-a-public-institution-defined, public-institution-defined,
mandatory-exception-covers-a-reviewed-month-after-an-exclusion-ends, deemed-only-for-the-months-an-exception-is-met,
post-release-exception-counts-from-when-incarceration-ended, specified-excluded-individuals-are-not-deemed-compliant
in docs/domain/community-engagement-extract.md (2026-11-13).

---

## 4. Specified excluded individuals — § 435.554

### 4.1 Supporting definitions — § 435.554(a)

Now rows dependent-child-defined, disabled-individual-defined, ada-disability-definition, parent-defined,
guardian-defined, caretaker-relative-defined, caretaker-relative-other-relationships-at-state-option,
family-caregiver-defined in docs/domain/community-engagement-extract.md (2026-10-23).

### 4.2 The ten exclusion categories — § 435.554(c)

Now rows specified-excluded-individual-meets-one-category, former-foster-care-child-excluded,
former-foster-care-criteria-apply-whatever-the-age-18-date, american-indian-excluded, indian-defined-at-447-51,
urban-indian-criteria-at-447-51, parent-guardian-caretaker-relative-or-family-caregiver-excluded,
family-caregiver-excluded-on-one-criterion, family-caregiver-living-with-care-recipient,
family-caregiver-relative-living-apart, family-caregiver-unrelated-living-apart-80-hours,
caregiving-hours-below-80-count-as-unpaid-work, more-than-one-excluded-in-a-residence,
veteran-with-total-disability-rating-excluded, veteran-paid-at-total-rate-for-unemployability-excluded,
medically-frail-or-special-medical-needs-excluded, medically-frail-defined, medically-frail-impairment-phrase-vacated,
medically-frail-blind-or-disabled, blind-as-defined-in-section-1614, disabled-as-defined-in-section-1614,
medically-frail-substance-use-disorder, medically-frail-disabling-mental-disorder,
medically-frail-disability-impairing-daily-living, medically-frail-serious-or-complex-condition,
state-develops-list-of-frailty-conditions, frailty-condition-list-auditable-and-consistent,
frailty-condition-list-revised-regularly, request-consideration-when-condition-not-listed,
tanf-work-requirement-compliant-excluded, snap-household-member-not-exempt-from-work-requirement-excluded,
snap-exclusion-covers-general-and-time-limit-work-requirements, treatment-program-participant-excluded,
treatment-program-defined-by-food-and-nutrition-act, inmate-of-public-institution-excluded,
inmate-means-held-involuntarily-in-custody, pregnant-or-postpartum-excluded in
docs/domain/community-engagement-extract.md (2026-10-29).

- **(2) American Indians.** Now rows american-indian-excluded,
  state-encouraged-to-apply-the-longer-lasting-exclusion-such-as-american-indian-over-parent in
  docs/domain/community-engagement-extract.md (2026-12-20).
- **(3) Paid caregivers qualify.** The criteria apply "regardless of whether the individual is a paid or an
  unpaid family caregiver," because the exclusion recognizes the time and responsibility, not the
  compensation. The preamble says so of family caregivers at 91 FR 33370. (Added 2026-10-29; read in
  docs/domain/cms-2454-ifc/2026-11094.xml:936.)
- **The preamble says the State must require a court order or other legal instrument to verify a guardian, and that a
  State with no established data connection to VA must request documentation of a veteran's total disability rating;
  neither sentence names a date.** (Corrected 2026-12-20: said "Guardianship is the one basis where a document is
  mandatory now."; read in docs/domain/cms-2454-ifc/2026-11094.xml:1877 and :1921.) The second is
  state-with-no-data-connection-to-va-must-request-documentation-of-a-veterans-total-disability-rating, and the first
  is quoted in the Note of
  state-must-verify-a-caregivers-relationship-and-should-use-household-data-for-a-parent-or-caretaker-relative.
  Whether the first holds before January 1, 2028, when 42 CFR 435.557(b)(2)(i) lets the agency require documentation or
  accept other information, is the open question "Before 2028, must a State require a court order or other legal
  instrument to verify a guardian for the caregiver exclusion, or may it accept other information under 42 CFR
  435.557(b)(2)(i)?", in docs/domain/open-questions.md. The preamble says docs/domain/cms-2454-ifc/2026-11094.xml:1921
  "the State must request documentation from the individual", and 42 CFR 435.557(b)(2)(i) says
  docs/domain/sources/federal-register/C1-2026-11094.xml:50 "(i) Before January 1, 2028, the agency may require
  documentation or accept other information"; a State that requests documentation of the rating acts within 42 CFR
  435.557(b)(2)(i), and the preamble does not say the State may not accept other information (a reading). (Added
  2026-12-20; read in docs/domain/sources/federal-register/C1-2026-11094.xml:50.) The pre-2028 latitude to accept
  non-documentary information **does not apply** to verifying guardianship status — a court order or other legal
  instrument is required. (Unverified 2026-10-29: no stored source holds that guardianship is the only such basis or
  that the pre-2028 latitude does not apply to it; searched docs/domain/cms-2454-ifc/2026-11094.xml and
  docs/domain/sources/federal-register/C1-2026-11094.xml for "guardian" with "document", "2028" and "legal instrument".
  The one hit, 2026-11094.xml:1877 (91 FR 33404), says the State must require a court order or other legal instrument in
  accordance with applicable State law to verify an individual's status as a guardian.) (Added 2026-12-20: a second line
  of the preamble holds "guardian" and "legal instrument": its paragraph on the hardship exception for travel to medical
  care, on 91 FR 33410, says the latitude described in its section II.I.3 does not apply to verifying guardianship
  status, and that a court order or other legal instrument is required to verify the relationship where the applicable
  individual is the dependent's legal guardian; no stored line says the latitude does not apply to the guardian of the
  caregiver exclusion, as the open question above sets out; read in docs/domain/cms-2454-ifc/2026-11094.xml:2008.)
- **(4) Veterans.** Now rows veteran-paid-at-total-rate-for-unemployability-excluded,
  temporary-total-disability-rating-reverified-at-least-every-12-months-and-at-most-at-each-renewal,
  permanent-total-disability-rating-relied-on-and-not-reverified-once-verified in
  docs/domain/community-engagement-extract.md (2026-12-20). **A screener asking only "is your rating 100%?" wrongly
  excludes them.** Ask about 100% *compensation*, not the combined rating alone.
- **(5)(B) Substance use disorder.** Applies **regardless of whether in active treatment**, and includes early
  recovery (< 12 months) and sustained recovery (1 to < 5 years). States must have reasonable processes for people
  to self-identify, **including after a relapse**. The preamble says so at 91 FR 33374. (Added 2026-10-29; read in
  docs/domain/cms-2454-ifc/2026-11094.xml:1059, :1087 and :1090.)
- **(5) No added categories.** CMS declined to let States add categories beyond the five. Homelessness alone does
  not qualify, though a homeless person's SUD or disabling mental disorder may. The preamble says so at 91 FR
  33373. (Added 2026-10-29; read in docs/domain/cms-2454-ifc/2026-11094.xml:1018.)
- **(5) Not the ABP definition.** This definition is **distinct from** the Alternative Benefit Plan medically-frail
  definition at § 440.315(f) — do not conflate them. The preamble compares the two at 91 FR 33372 and keeps them
  separate at 91 FR 33373. (Added 2026-10-29; read in docs/domain/cms-2454-ifc/2026-11094.xml:1012 and :1016.)
- **(8)** Distinct from the SUD medically-frail exclusion, which does not require active treatment. The preamble
  says so at 91 FR 33374. (Added 2026-10-29; read in docs/domain/cms-2454-ifc/2026-11094.xml:1098.)
- **(10) Pregnant or entitled to postpartum.** **Verified by attestation** — under § 435.956(e) the State **must
  accept** an attestation of pregnancy unless it holds information that is not reasonably compatible with it. (Corrected
  2026-12-15: said "an attestation of pregnancy or postpartum entitlement"; decision record 0027; read in
  docs/domain/sources/ecfr/2026-12-10/42-cfr-435.956.xml:33.) No document needed. Where the State holds information that
  is not reasonably compatible with the attestation, § 435.952(c)(2) has it seek additional information: a statement
  which reasonably explains the discrepancy, or other information, which may include documentation only to the extent
  electronic data are not available and establishing a data match would not be effective. (Corrected 2026-12-15: said
  "No document needed."; full review 2026-12-15, corpus R3-5; read in
  docs/domain/sources/ecfr/2026-12-10/42-cfr-435.956.xml:33.) The preamble says so at 91 FR 33408; how a State verifies
  an exclusion is § 435.557, which increment 2.6 rows. (Added 2026-10-29; read in
  docs/domain/cms-2454-ifc/2026-11094.xml:1988.) (Added 2026-12-14: § 435.956(e), and the preamble on verifying each
  exclusion, its section II.I.7, are increment 2.6c's, and § 435.557(a) to (c) are increment 2.6a's; decision record
  0025.) (Added 2026-12-15: § 435.956(e) is increment 2.6c's, in
  agency-must-accept-self-attestation-of-pregnancy-unless-it-has-information-not-reasonably-compatible, and the
  preamble's section II.I.7, whose words on entitlement to postpartum medical assistance are its own and not §
  435.956(e)'s, is increment 2.6d's; decision record 0027; read in docs/domain/cms-2454-ifc/2026-11094.xml:1988.)
  (Added 2026-12-20: those words of the preamble are rowed in
  state-must-accept-an-attestation-of-pregnancy-or-postpartum-entitlement-unless-not-reasonably-compatible, in the topic
  on how each activity and exclusion is verified, whose Note sets them beside § 435.956(e)'s, which speak of pregnancy
  only, in agency-must-accept-self-attestation-of-pregnancy-unless-it-has-information-not-reasonably-compatible; read
  in docs/domain/cms-2454-ifc/2026-11094.xml:1988 and docs/domain/sources/ecfr/2026-12-10/42-cfr-435.956.xml:33.)

---

## 5. Optional short-term hardship exceptions — § 435.555

Now rows state-may-elect-the-short-term-hardship-exception, electing-state-offers-every-hardship-event,
high-unemployment-county-is-a-hardship-event, ending-a-hardship-exception-is-an-action-with-hearing-rights,
hardship-dependent-minor-child-living-with-the-individual, hardship-dependent-tax-dependent,
hardship-dependent-person-the-individual-is-guardian-for in
docs/domain/community-engagement-extract.md (2026-11-14).

**State option.** Elected and deselected via State plan / SPA. The preamble says so at 91 FR 33380. (Added
2026-11-14; read in docs/domain/cms-2454-ifc/2026-11094.xml:1350.)

**§ 435.555(d)(3), the unemployment event, is a second independent election on top of that.** The IFC is
explicit: a State that has elected hardship "is not required to implement the unemployment-related
exception when conditions are present," and implementing it "is optional for States that elect the
short-term hardship exception." The preamble says so at 91 FR 33386. (Added 2026-11-14; read in
docs/domain/cms-2454-ifc/2026-11094.xml:1578.)

**Loss of specified excluded individual status is also an "action"** with the same requirements. They are the
ones ending-a-hardship-exception-is-an-action-with-hearing-rights gives for deselection and expiration, and the
preamble says so at 91 FR 33392. (Added 2026-11-14; read in docs/domain/cms-2454-ifc/2026-11094.xml:1712.)

### The four event types — § 435.555(d)

Now rows hardship-event-for-part-of-a-month-subject-to-request,
hospital-nursing-facility-icf-or-psychiatric-stay-is-a-hardship-event,
critical-access-hospital-stay-is-a-hardship-event, emergency-hospital-stay-is-a-hardship-event,
institution-for-mental-diseases-stay-is-a-hardship-event,
stay-in-a-facility-the-state-recognizes-is-a-hardship-event,
noninstitutional-services-that-prevent-a-stay-are-a-hardship-event, inpatient-as-defined-at-440-2,
declared-emergency-or-disaster-in-the-county-is-a-hardship-event,
national-emergency-must-affect-ability-to-meet-the-requirement, state-notifies-cms-of-a-national-emergency-exception,
cms-reviews-national-emergency-exceptions, stafford-act-exception-lasts-through-the-incident-period,
stafford-act-exception-extended-where-barriers-persist, high-unemployment-county-is-a-hardship-event,
travel-for-medical-care-is-a-hardship-event, individual-not-traveling-with-dependent-shows-leave-taken,
no-request-needed-for-county-hardship-events, county-hardship-exception-applied-automatically in
docs/domain/community-engagement-extract.md (2026-11-14).

**(2) Emergency/disaster** — declared by the President under the National Emergencies Act
(50 U.S.C. 1601 et seq.) or the Stafford Act (42 U.S.C. 5121 et seq.). The regulation gives both citations
at 91 FR 33473. (Added 2026-11-14; read in docs/domain/cms-2454-ifc/2026-11094.xml:3750 and :3752.)

### Procedures — § 435.555(c)

Now rows hardship-procedures-part-of-noncompliance-procedures, notice-of-how-to-request-a-hardship-exception,
notice-of-the-timeframe-for-a-hardship-request, timely-process-to-decide-a-hardship-request,
notice-of-the-hardship-determination-and-end-date, appeal-of-an-adverse-hardship-determination,
no-request-needed-for-county-hardship-events, hardship-exception-not-applied-to-specified-excluded-individuals in
docs/domain/community-engagement-extract.md (2026-11-14).

---

## 6. Assessing compliance — § 435.556

Now rows specified-excluded-individuals-are-not-deemed-compliant,
assessment-not-applied-to-specified-excluded-individuals,
applicant-shows-one-to-three-consecutive-months-before-application, applicant-must-show-every-month-the-state-elects,
enrollee-shows-one-or-more-months-whether-or-not-consecutive,
enrollee-review-period-at-renewal-without-more-frequent-checks,
enrollee-review-period-with-more-frequent-checks, review-period-runs-between-verifications-including-renewal,
review-period-on-becoming-applicable-after-change-in-circumstances,
change-review-period-counts-the-lesser-number-of-months, no-more-months-than-the-review-period,
renewal-initiated-when-ex-parte-review-begins, enrollee-meets-it-in-any-months-of-the-review-period,
state-may-not-require-consecutive-or-specific-months, eligibility-notice-states-basis-or-intended-action-and-reasons,
eligibility-notice-says-whether-specified-excluded,
eligibility-notice-says-whether-applicable-and-whether-months-met in
docs/domain/community-engagement-extract.md (2026-12-03).

Which months of the review period a State assesses when it starts a renewal before the date it is due is the open
question "When a State starts a renewal before the date it is due, which months of the review period does it
assess?" in docs/domain/open-questions.md. (Added 2026-12-02; full review 2026-12-01, corpus R3-1; read in
docs/domain/cms-2454-ifc/2026-11094.xml:3798, :2149 and :1680, and
docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15450 to :15453.)

Whether the review period after a change in circumstances ends before the month the person becomes an applicable
individual, as 42 CFR 435.556(a)(2)(iii) has it, or before the month they enroll in the new group, as the preamble
has it, is the open question "Does the review period after a change in circumstances end before the month the person
becomes an applicable individual or before the month they enroll in the new group?" in docs/domain/open-questions.md.
(Added 2026-12-02; full review 2026-12-01, corpus R3-1; read in docs/domain/cms-2454-ifc/2026-11094.xml:1699 and
:3800.)

**The exclusion has no monthly-duration requirement.** "There is no requirement that an individual who is
a specified excluded individual meet that definition for the required number of months during the review
period." This is the cleanest statement of why Tier 1 differs categorically from Tier 2.

---

## 7. Verification — § 435.557

### 7.1 Reliable information available to the State — § 435.557(a)

Now rows period-of-enrollment-defined, reliable-information-available-to-the-state-defined,
reliable-information-includes-effective-electronic-data-sources-in-verification-plan,
reliable-information-includes-federal-data-through-the-secretarys-electronic-service,
reliable-information-includes-claims-adjudicated-in-preceding-12-months,
reliable-information-includes-encounter-data-for-preceding-12-months in docs/domain/community-engagement-extract.md
(2026-12-14).

### 7.2 Ex parte first — § 435.557(b)

Now rows state-must-verify-from-reliable-information-before-asking-the-person,
ex-parte-verification-applies-every-time-the-state-verifies,
state-must-use-existing-sources-and-other-agencies-data-such-as-snap-tanf-jail-and-school,
reliable-information-available-to-the-state-defined,
reliable-information-includes-claims-adjudicated-in-preceding-12-months,
reliable-information-includes-encounter-data-for-preceding-12-months,
state-must-use-payroll-claims-and-encounter-data-even-if-systems-must-be-built,
burden-estimate-56-percent-due-for-renewal-verified-ex-parte-and-8-8-million-provide-information,
state-must-identify-data-sources-of-reliable-information,
state-may-find-a-data-source-not-effective-after-weighing-costs-and-program-integrity,
state-must-document-community-engagement-verification-in-its-verification-plan,
state-must-request-and-use-the-data-sources-in-its-verification-plan in docs/domain/community-engagement-extract.md
(2026-12-14).

**This is the single largest driver of a user needing to do nothing, and it should be explained to them.**
(Unverified 2026-12-14: no stored source holds this; searched docs/domain/cms-2454-ifc/2026-11094.xml,
docs/domain/sources/federal-register/C1-2026-11094.xml and
docs/domain/sources/cms/ce-requirement-ifc-deck-2026-07-27.txt for "largest".)

Corollary from § II.I.6.e: Now rows
state-must-add-each-activitys-verified-hours-and-not-ask-when-reliable-information-already-shows-enough in
docs/domain/community-engagement-extract.md (2026-12-20).

**Reasonable modifications (§ 504, § 1557, ADA).** Now rows
state-must-provide-reasonable-modifications-where-necessary-to-avoid-discrimination-on-the-basis-of-disability in
docs/domain/community-engagement-extract.md (2026-12-20). This is the fallback for every user who screens out of both
Tier 1 and Tier 2, and it belongs in the UI. (Unverified 2026-12-14: no stored source holds this; searched
docs/domain/cms-2454-ifc/2026-11094.xml for "fallback".)

### 7.3 The January 1, 2028 hardening date — § 435.557(b)(2)

Now rows before-2028-state-may-require-documentation-or-accept-other-information,
through-2027-state-may-require-documentation-or-accept-other-information-even-if-reasonably-available,
from-2028-state-must-require-documentation-whenever-reasonably-available,
state-must-accept-other-information-when-no-documentation-is-reasonably-available,
no-denial-solely-for-lack-of-documentation-where-none-exists-or-is-reasonably-available,
state-may-set-criteria-for-information-sufficient-without-documentation,
documentation-generally-reasonably-available-such-as-paystubs,
from-2028-documentation-generally-required-unless-none-exists-or-is-reasonably-available in
docs/domain/community-engagement-extract.md (2026-12-14).

### 7.4 Submission — § 435.557(b)(4) · **this defines HourKeep's output target**

Now rows state-must-accept-information-from-the-individuals-and-by-the-modalities-of-the-application,
who-may-submit-information-and-how in docs/domain/community-engagement-extract.md (2026-12-14).

### 7.5 Sequencing rules — § 435.557(c)

Now rows state-must-not-limit-reliable-information-checked-and-must-check-until-verified,
state-must-try-all-reliable-information-for-all-relevant-months-before-asking,
state-may-ask-and-start-noncompliance-procedures-only-after-checking-all-reliable-information,
state-need-not-keep-checking-once-verified-unless-an-exclusion-may-apply,
state-must-apply-an-exclusion-whenever-it-has-sufficient-information,
state-must-enroll-promptly-and-verify-a-possible-exclusion-after-enrollment,
state-encouraged-to-apply-the-longer-lasting-exclusion-such-as-american-indian-over-parent in
docs/domain/community-engagement-extract.md (2026-12-14).

### 7.6 More frequent verification — § 435.557(d) · State option

Now rows state-may-check-more-often-than-each-renewal, more-frequent-checks-follow-the-whole-subpart,
check-for-a-new-exclusion-before-each-more-frequent-check,
more-frequent-check-uses-all-reliable-information-before-asking,
excluded-status-not-rechecked-between-renewals-without-new-information,
excluded-not-rechecked-unless-change-or-anticipated-change in docs/domain/community-engagement-extract.md (2026-12-02).

### 7.7 Medical frailty verification and privacy — § 435.557(f)

Now rows frailty-verified-first-from-reliable-information, frailty-checked-in-state-records-before-person-asked,
frailty-verification-uses-no-information-older-than-12-months, missing-claims-cannot-defeat-frailty-exclusion,
frailty-documentation-or-sworn-statement-before-2028, frailty-documentation-from-many-kinds-of-practitioner,
one-sworn-statement-per-period-of-enrollment-from-2028, frailty-verified-at-first-renewal-after-sworn-statement,
second-frailty-claim-after-sworn-statement-needs-other-proof, frailty-reverified-at-least-every-12-months,
frailty-verification-data-privacy, treatment-program-verification-data-privacy in
docs/domain/community-engagement-extract.md (2026-10-29).

- Who can sign the documentation is the most directly actionable line in the rule for a "what do I go get?" flow.
  (Corrected 2026-10-29: said "This is the most directly actionable line in the rule"; full review 2026-10-29,
  corpus against source N9.)
- From January 1, 2028, the reverification at the first regular renewal after a penalty-of-perjury statement "could
  be **6 months**" from the last verification even in a State that otherwise reverifies annually (91 FR 33407).
  (Corrected 2026-10-29: said "And the 12-month reverification "could be **6 months**" from the last verification
  even in a State that otherwise reverifies annually."; read in docs/domain/cms-2454-ifc/2026-11094.xml:1952.) (Added
  2026-12-29: Taylor v. Kennedy vacated the limits of § 435.557(f)(1)(ii) on 2026-12-28, this reverification, its (A),
  among them, by
  HourKeep's reading of the order with its memorandum opinion; read in
  docs/domain/sources/courts/taylor-v-kennedy-1-26-cv-03705-90.txt:38 to :40; full review 2026-12-29, red team S5.)

### 7.8 Mandatory exception verification — § 435.557(g)

Now rows mandatory-exception-verified-as-paragraph-b2-says, state-may-elect-not-to-seek-more-on-a-mandatory-exception,
inconsistent-information-on-a-mandatory-exception-needs-documentation-from-2028 in
docs/domain/community-engagement-extract.md (2026-11-13).

### 7.9 Federal data services — § 435.557(e)

Now rows state-must-obtain-community-engagement-information-through-the-secretarys-electronic-service,
state-must-connect-to-a-new-data-source-on-the-secretarys-service-within-12-months,
hub-operated-by-cms-is-expected-to-carry-community-engagement-data-sources in
docs/domain/community-engagement-extract.md (2026-12-19).
(Corrected 2026-10-23: said "Named forthcoming sources: **National Student Clearinghouse**, **VA**, and the
**Eligibility Made Easy (Emmy)** tool/API."; L2-18, L8-17; read in docs/domain/cms-2454-ifc/2026-11094.xml:1792.)

---

## 8. Noncompliance procedures — § 435.558

Now rows send-notice-of-noncompliance, notice-response-period, showing-of-compliance-or-exception,
showing-requirement-does-not-apply, coverage-continues-during-noncompliance, unable-to-verify-at-application,
accept-applicant-declaration-of-noncompliance, renewal-notice-with-renewal-form, notice-sent-with-renewal-form,
renewal-notice-after-renewal-form-period, notice-sent-after-renewal-form-period,
renewal-form-and-notice-give-two-periods, no-noncompliance-notice-when-other-factors-unanswered,
more-frequent-check-notice-after-data-check, no-separate-request-before-notice-after-data-check,
more-frequent-check-notice-after-information-request, notice-after-unanswered-information-request,
notice-says-how-to-show-compliance, notice-says-how-to-show-not-applicable, notice-states-the-deadline,
notice-says-how-to-submit, notice-says-consequences-including-premium-tax-credit, notice-says-how-to-reapply,
notice-gives-hardship-information-where-elected, notice-follows-section-435-905b,
electronic-notice-follows-section-435-918b, notice-presumed-received-after-5-days,
consider-all-other-bases-before-denial, deny-application-with-notice-and-hearing-rights,
disenroll-with-advance-notice-and-hearing-rights, adverse-notice-names-both-failures,
check-other-insurance-affordability-programs, no-restriction-on-reapplying, reconsideration-after-disenrollment,
advance-notice-at-least-10-days in docs/domain/community-engagement-extract.md (2026-10-17).

- In a State that accepts an applicant's own declaration on the application, a user who says there that they did
  not meet the requirement can be treated as having verified noncompliance on that answer (row
  accept-applicant-declaration-of-noncompliance). When the agency denies a claim for eligibility it must give the
  information on hearing rights (row hearing-rights-at-denial-or-action). The steps of § 435.558(d), considering
  every other basis of eligibility before a denial and denying with written notice and fair hearing rights (rows
  consider-all-other-bases-before-denial, deny-application-with-notice-and-hearing-rights), apply if no satisfactory
  showing is made after the 30 days a notice of noncompliance gives, and whether an applicant whose declaration is
  accepted gets such a notice is an open question in docs/domain/open-questions.md. Whether the answer shows that is
  the agency's determination.
  (Corrected 2026-10-17: said
  "**A user who answers "no, I didn't have 80 hours"" and "can be denied on that answer.**"; read in
  docs/domain/cms-2454-ifc/2026-11094.xml:2027 and docs/domain/sources/federal-register/C1-2026-11094.xml:180.)
  (Corrected 2026-10-18: said "Before a denial the State must still consider every other basis of eligibility, and a
  denial comes with written notice and fair hearing rights (rows accept-applicant-declaration-of-noncompliance,
  consider-all-other-bases-before-denial, deny-application-with-notice-and-hearing-rights)."; read in
  docs/domain/sources/federal-register/C1-2026-11094.xml:178 and :182 and
  docs/domain/sources/ecfr/2026-10-15/42-cfr-431.206.xml:11.)
- Effective window: about 34 or 35 days after the date on the notice, depending on how the 30 days are counted, which
  is an open question. The 30 calendar days of notice-response-period begin on the date of receipt, which
  notice-presumed-received-after-5-days presumes is 5 days after the date on the notice unless the person shows that
  they did not receive the notice within those 5 days. Whether the date of receipt is the first of the 30 days, and whether the 5 are calendar days, are open
  questions in docs/domain/open-questions.md. The deadline printed on the letter is the one to meet. (Corrected
  2026-10-19: said "Effective window ≈ **35 days from the notice date**" and "date that
  notice-presumed-received-after-5-days fixes"; full review 2026-10-19, cold reader b2 and b1; read in
  docs/domain/sources/federal-register/C1-2026-11094.xml:136 and :174.)
- **§ 435.558(f)** reconsideration is consistent with § 435.916(a)(3)(iii), which gives **90 days** after
  termination, or longer if the State elects, and reconsideration **without a new application** (91 FR 33481, in
  the June 3 printing's reprint of § 435.916).
- **§ 435.912(e)(3):** when the agency is unable to meet the application timeliness standards for applicants given a
  notice of noncompliance, because of the 30-calendar-day period they must have to respond, that is an exception to
  the standards (91 FR 33480). The preamble says a State must use the exception case by case and document the reason
  for the delay in the applicant's case record, as § 435.912(f) requires (91 FR 33414). (Corrected 2026-10-17: said
  "the 30-day window is an accepted reason for exceeding normal application" and "timeliness standards."; read in
  docs/domain/cms-2454-ifc/2026-11094.xml:4221 and :2121.)

---

## 9. Timing, options, and constraints

### Implementation — § 435.559

Now rows requirement-is-a-condition-of-eligibility-from-january-1-2027, state-may-implement-before-january-1-2027,
enrollee-first-checked-at-first-renewal-initiated-on-or-after-start, implementation-date-defined,
application-before-start-decided-under-rules-on-submission, renewal-initiated-when-ex-parte-review-begins,
cms-may-temporarily-exempt-a-state-showing-good-faith-effort,
applicant-shows-one-to-three-consecutive-months-before-application,
six-month-renewals-for-almost-all-in-state-plan-adult-group, reschedule-2027-renewals-to-six-months,
keep-scheduled-2027-renewals, scheduled-means-when-the-state-initiates-the-renewal,
first-path-6-month-period-granted-from-date-eligibility-is-renewed,
second-path-next-renewal-scheduled-6-months-after-new-period-begins in
docs/domain/community-engagement-extract.md (2026-12-03).

Whether the condition of eligibility of § 435.559(a) governs a person who has not shown compliance during a hold
harmless period, which CMS's letter SMD 26-006 offers States through June 30, 2027 and in which a State that elects it
"may suspend denials of eligibility and disenrollments when applicable individuals do not demonstrate compliance with
community engagement", is the open question "During a state's hold harmless period, which governs a person who has
not shown compliance: the denial and disenrollment of 42 CFR 435.558(d)(2) and the condition of eligibility of
§ 435.559(a), or SMD 26-006's suspension?" in docs/domain/open-questions.md, raised by rows
cms-offers-optional-hold-harmless-period-through-june-30-2027,
hold-harmless-covers-failure-to-show-compliance-or-exclusion,
hold-harmless-applies-to-applications-received-and-renewals-initiated-in-it,
after-hold-harmless-ends-state-must-deny-or-terminate, coverage-continues-during-noncompliance,
deny-application-with-notice-and-hearing-rights, disenroll-with-advance-notice-and-hearing-rights and
requirement-is-a-condition-of-eligibility-from-january-1-2027. (Added 2026-12-02; read in
docs/domain/sources/cms/smd-26-006.txt:50 to :52.)

Nebraska went live **May 1, 2026** and has already disenrolled people; Montana and Arkansas July 1, 2026; Iowa
December 1, 2026.

SMD 26-001 expects a State on its first path to initiate a large volume of renewals as early as January 1, 2027.
That is the population to design for first.

### Good faith effort exemption — § 435.560

Now rows cms-may-temporarily-exempt-a-state-showing-good-faith-effort, good-faith-effort-request-covers-every-criterion,
cms-determines-good-faith-effort-from-information-submitted, good-faith-effort-criteria-include-actions-taken,
good-faith-effort-criteria-include-significant-barriers,
good-faith-effort-criteria-include-detailed-plan-and-milestones,
good-faith-effort-criteria-include-exigent-circumstances, good-faith-effort-exemption-expires-by-december-31-2028,
initial-good-faith-effort-exemption-at-most-6-months, cms-may-extend-a-good-faith-effort-exemption,
cms-sets-the-length-of-each-extension, cms-may-end-exemption-early-for-missed-reports,
cms-may-end-exemption-early-for-no-continued-good-faith-effort, exempt-state-reports-quarterly-on-milestones,
exempt-state-reports-risks-and-new-barriers, good-faith-effort-exemptions-approved-case-by-case,
state-needing-more-time-must-request-good-faith-effort-exemption in docs/domain/community-engagement-extract.md
(2026-12-02).

### Outreach — § 435.561

Now rows first-outreach-notice-three-months-plus-the-application-months-before-january-1-2027-or-an-earlier-date,
preamble-says-first-outreach-notices-go-in-the-fourth-fifth-or-sixth-month-before-the-start,
outreach-notice-upon-enrollment-between-the-first-notice-and-the-start,
outreach-notice-when-determined-or-redetermined-eligible-at-application-renewal-or-a-change-in-circumstances,
outreach-notice-when-the-state-elects-the-short-term-hardship-exception,
outreach-notice-with-the-advance-notice-on-deselection-of-the-short-term-hardship-exception,
outreach-notice-each-time-a-disaster-hardship-becomes-available-or-an-unemployment-hardship-is-effectuated,
outreach-notice-with-the-advance-notice-on-the-anticipated-expiration-of-a-short-term-hardship-event,
outreach-notice-with-the-advance-notice-on-the-loss-of-specified-excluded-status,
outreach-notice-upon-request-by-cms-on-monitoring-data-or-a-potential-compliance-issue,
outreach-notice-explains-the-exceptions-including-short-term-hardship-exceptions-if-elected-by-the-state,
outreach-notice-explains-who-is-an-applicable-individual-and-the-exclusions,
outreach-notice-gives-the-number-of-months-required-at-renewal,
outreach-notice-gives-how-often-the-state-verifies-between-renewals-if-it-elects-more-frequent-checks,
outreach-notice-gives-the-consequences-for-medicaid-and-the-premium-tax-credit,
outreach-notice-says-how-to-report-a-status-change-for-an-exception,
outreach-notice-says-how-to-report-a-status-change-for-a-short-term-hardship-exception-if-elected,
outreach-notice-says-how-to-report-a-status-change-as-a-specified-excluded-individual,
preamble-says-how-to-comply-includes-how-to-demonstrate-compliance-and-the-activities-that-count,
outreach-notice-by-regular-mail-or-electronically-if-elected-by-the-individual,
outreach-notice-in-an-additional-modality-the-individuals-electronic-account,
outreach-notice-in-an-additional-modality-by-telephone, outreach-notice-in-an-additional-modality-by-text-message,
outreach-notice-in-an-additional-modality-by-other-commonly-available-electronic-means,
preamble-says-outreach-notices-go-by-at-least-two-different-modalities,
outreach-notice-through-mcos-pihps-pahps-pccms-and-pccm-entities-to-their-enrollees-in-the-additional-modalities in
docs/domain/community-engagement-extract.md (2026-12-22).

### Monitoring — § 435.562

Now rows each-state-must-submit-monitoring-data-from-its-implementation-date, timely-monitoring-data-defined,
complete-monitoring-data-defined, sufficient-quality-monitoring-data-defined, monitoring-data-include-enrollment-totals,
monitoring-data-include-application-and-renewal-processing-and-timeliness,
monitoring-data-include-outcomes-of-determinations-and-redeterminations,
monitoring-data-include-population-counts-of-those-subject-and-their-compliance,
monitoring-data-include-any-other-data-specified-by-cms,
state-agency-may-be-subject-to-corrective-action-when-reported-data-are-not-timely-complete-or-of-sufficient-quality in
docs/domain/community-engagement-extract.md (2026-12-22).

### No waivers — § 435.563

Now rows no-waiver-of-community-engagement, demonstration-must-meet-every-community-engagement-requirement in
docs/domain/community-engagement-extract.md (2026-10-23).

### Conflict of interest — § 438.58(b)

Now rows
state-may-not-use-an-mco-pihp-pahp-or-other-contractor-to-determine-compliance-unless-not-one-and-not-tied-to-one in
docs/domain/community-engagement-extract.md (2026-12-19). (Corrected 2026-12-19: said "A State **may not use** an
MCO, PIHP, PAHP, or other contractor to determine beneficiary compliance **unless** that entity has no direct or
indirect financial relationship with an MCO/PIHP/PAHP responsible for providing or arranging covered services for its
enrollees."; read in docs/domain/cms-2454-ifc/2026-11094.xml:4339.)

### Renewal frequency — a cross-cutting caution

Now rows most-subject-to-community-engagement-also-renewed-every-6-months,
six-month-redeterminations-scheduled-from-first-quarter-after-2026,
six-month-redeterminations-for-adult-group-enrollees,
six-month-redeterminations-for-adult-group-under-whole-group-waiver,
six-month-renewals-do-not-apply-to-exempt-american-indians-and-alaska-natives,
six-month-renewals-for-almost-all-in-state-plan-adult-group,
six-month-renewals-under-demonstration-covering-whole-adult-group,
no-six-month-renewals-where-adult-group-not-wholly-covered, other-groups-keep-renewals-every-12-months,
reschedule-2027-renewals-to-six-months, keep-scheduled-2027-renewals, shortened-renewal-period-needs-advance-notice,
move-from-12-month-to-6-month-group-needs-advance-notice,
state-plan-amendment-for-six-month-renewals-by-march-31-2027, renewal-initiated-when-ex-parte-review-begins,
enrollee-shows-one-or-more-months-whether-or-not-consecutive in docs/domain/community-engagement-extract.md
(2026-12-03).

The interim final rule reprints 42 CFR 435.916(a)(1) with eligibility on MAGI-based income renewed once every 12
months, and no more frequently than once every 12 months, while SSA 1902(e)(14)(L)(i), which § 71107 of PL 119-21
adds, has a State make such a redetermination once every 6 months for the individuals its clause (i) lists, whom
SMD 26-001 calls the adult expansion group. Which governs is the open question "For the adult expansion group from
2027, which governs how often eligibility is renewed: the regulation's 12 months or the statute's 6?" in
docs/domain/open-questions.md. (Added 2026-12-03; decision record 0018; read in
docs/domain/cms-2454-ifc/2026-11094.xml:4237 and docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:14712 and
:14713.)

CMS's guidance on the 6 months is SMD 26-001, sent to State Medicaid Directors on March 6, 2026. As of
2026-10-16 the Federal Register's only CMS documents matching § 435.916 or § 1902(e)(14)(L) since July 4, 2025 were
the interim final rule and its correction, so no rulemaking reconciling § 435.916 has issued. (Corrected 2026-10-23:
said "Treat the 6-month figure as operative but sourced elsewhere, and watch for the separate rulemaking that
reconciles § 435.916."; L2-2, L3-10; read in docs/domain/sources/cms/smd-26-001.txt:6 to :11.)

---

## 10. Consolidated state-configurable parameters

These are the axes for HourKeep's policy-profile module.

> **Two corrections to how this table reads.** First, **the rule states no defaults** — the final column is
> *our assumption pending State data*, not law. Two assumptions are affirmatively counter-indicated: CMS
> says that, for the new community engagement criteria, there "will generally be documentation reasonably available"
> (91 FR 33395), and, on verifying a mandatory exception, that States may require documentation (if it is reasonably
> available) in the absence of reliable information available to the State and "are encouraged to do so in the
> interest of program integrity" (91 FR 33409), and the income-to-hours proxy default is a guess. (Corrected
> 2026-12-14: said "says documentation "will generally be available" and **encourages** States to require it,"; read
> in docs/domain/cms-2454-ifc/2026-11094.xml:1757 and :1997.) Second, **not every row is a State election** — the
> federal minimum wage is statutory, and the 90-day reconsideration period is a **federal floor** where the only
> election is to elect *longer*.
>
> **Eight further State options were missing from this table** and are listed after it.

| Parameter | CFR | Range / options | Assumption pending State data |
|---|---|---|---|
| Application lookback months | § 435.556(a)(1) | 1–3 consecutive | **1** (statutory minimum) |
| Renewal months required | § 435.556(a)(2) | ≥ 1, whether or not consecutive; the State may not require them to be consecutive or dictate which months (Corrected 2026-12-01: said "≥ 1, non-consecutive"; read in docs/domain/cms-2454-ifc/2026-11094.xml:3796 and :1670.) | **1** |
| More frequent verification | § 435.557(d) | elect / decline; frequency | **decline** |
| Months required per more-frequent verification | § 435.556(a)(2)(ii) | ≥ 1. Whether the number of months at a check between renewals may differ from the number at renewal is the open question "Must the number of months a State requires at a check between renewals equal the number it requires at renewal?" in docs/domain/open-questions.md: 42 CFR 435.556(a)(2) has an enrollee show community engagement for 1 or more "months, as specified in the State plan and subject to paragraph (b) of this section, whether or not consecutive", during the period of (a)(2)(i) or, where the State checks between renewals, (a)(2)(ii), and the preamble has a State that checks between renewals evaluate community engagement "for the number of months specified under" § 435.556(a)(2). (Added 2026-12-02; full review 2026-12-01, red team R4-14; fix check 2026-12-02, FC-O-1; read in docs/domain/cms-2454-ifc/2026-11094.xml:3796 and :1685.) | **1** |
| Short-term hardship exception | § 435.555(a) | elect / decline; not one or only some events as the exclusive basis, though certain events include a State request in their criteria, and an electing State need not request the unemployment event (Corrected 2026-11-14: said "elect / decline (all four or none)"; read in docs/domain/cms-2454-ifc/2026-11094.xml:1346, :1348 and :1578.) | **decline** (conservative) |
| Unemployment hardship effectuation | § 435.555(d)(3) | requires State request + CMS approval | **not effectuated** |
| Income-to-hours proxy | § 435.552(e)(2)(i) | may / may not use | **not used**: where the State has not chosen, no hours are calculated from income, in income-below-threshold-may-be-counted-as-work-hours (Corrected 2026-12-08: said "**may** (user-favorable)"; full review 2026-12-08, red team R4-13.) |
| Reasonably predictable changes methodology | § 435.603(h)(3) | elect increases / decreases / both / none; window up to 12 months | **not elected** → 6-month preceding average (Added 2026-12-08: the State election of reasonably-predictable-changes-option-for-monthly-income; full review 2026-12-08, red team R4-13.) |
| Caretaker relative optional relationships | § 435.554(a), caretaker relative (iv) (Corrected 2026-10-23: said "§ 435.554(a)(iv)"; read in docs/domain/cms-2454-ifc/2026-11094.xml:3634 and :3642.) | State elections carry from § 435.110 | **base list only** |
| Medically frail condition list | § 435.554(c)(5)(ii) | State-developed, auditable | **unknown — must be requested from the State** |
| Rehab program minimum time commitment | § 435.554(c)(8) | may establish | **none** |
| Implementation date | § 435.559(b) | Jan 1 2027 or earlier | **Jan 1, 2027** |
| Good faith effort exemption | § 435.560 | request / not; ≤ Dec 31 2028 | **not exempt** |
| Documentation posture | § 435.557(b)(2)(i) | through 2027: may require docs or accept other info | **accept other info**, but prepare for the 2028 hardening (Added 2026-12-14: the State election of before-2028-state-may-require-documentation-or-accept-other-information, which names no default, the sources giving none; read in docs/domain/sources/federal-register/C1-2026-11094.xml:50.) |
| Reconsideration period | § 435.916(a)(3)(iii) | ≥ 90 days | **90 days** |
| Federal minimum wage *(statutory, not an election)* | § 435.552(f) | currently $7.25 | **$7.25 → threshold $580** (Added 2026-12-08: federal-minimum-wage-7-25-an-hour; full review 2026-12-08, red team R4-13.) |

### Additional State options (added on validation)

| Parameter | CFR | Options | Note |
|---|---|---|---|
| **"Unable to verify" at renewal** | § 435.558(b)(2) | **Option 1** (notice concurrent with renewal form) or **Option 2** (notice after the form period or, if earlier, after the form is returned without sufficient information) (Corrected 2026-10-19: said "**Option 2** (notice after form period)"; read in docs/domain/cms-2454-ifc/2026-11094.xml:2038.) | Documented in the State plan. Changes whether the user gets one window or two |
| **"Unable to verify" at more frequent verification** | § 435.558(b)(3) | two options, "similar to" those at renewal (91 FR 33412), with no renewal form: unable to verify after a data check alone, or after a data check and a request for information that is not returned or not sufficient (Corrected 2026-10-19: said "same binary"; read in docs/domain/cms-2454-ifc/2026-11094.xml:2068 and docs/domain/sources/federal-register/C1-2026-11094.xml:153 to :155.) | |
| **Election not to seek further information on an attested mandatory exception** | § 435.557(g)(1) | may / may not | CMS **encourages States not to use it**. Does not apply where reliable information is *inconsistent* with what the individual reported |
| **Which activities qualify as community service** | § 435.552(b) | State determines | Material per-State variable for a volunteering tracker |
| **What non-documentary information is "sufficient"** | § 435.557(b)(2)(iii)(B) | State determines | (Added 2026-12-14: the State election of state-may-set-criteria-for-information-sufficient-without-documentation; read in docs/domain/sources/federal-register/C1-2026-11094.xml:54.) |
| **Reconsideration period for non-MAGI enrollees** | § 435.916 | State option | The 90-day figure is a MAGI floor, not universal |
| **Presumptive eligibility for the adult group / HPE for § 1115** | §§ 435.1103(b), 435.1110(c)(2) | elect / decline | PE determinations **must** rest on attested information |
| **Medical-frailty reverification frequency** | § 435.557(f) | ≥ every 12 months; State may go more often | e.g. at each renewal. Between regularly scheduled redeterminations, § 435.557(d)(4) bars reverifying the specified excluded status of a person found to be a specified excluded individual at their last determination or redetermination, or during a more frequent verification, unless the agency has information indicating the status has changed (Added 2026-12-01; L2-20; read in docs/domain/sources/federal-register/C1-2026-11094.xml:91.) |

---

## 11. Implementation landscape (Tier 3 — context only)

- **44 jurisdictions (43 States + DC)** must implement — see § 1 above. An earlier version of this document
  said 43 and omitted Tennessee; that came from a KFF brief predating CMS's June 2026 § 1115 list.
  ([KFF tracker](https://www.kff.org/medicaid/medicaid-work-requirements-tracker-overview/))
- **Some States will require medical-frailty documentation from January 2027, not January 2028, and which
  ones no single source settles.** A list of eight, Arkansas, Idaho, Indiana, Iowa, North Carolina, North Dakota,
  Ohio and Utah, rests on one press report, Politico's of 2026-08-09, which the research of 2026-10-16 did not
  open. AP, in September 2026, names a different six as barring self-attestation from next year: Arkansas, Idaho,
  Indiana, New Hampshire, North Carolina and Ohio. New Hampshire's statute, RSA 126-AA:6, accepts medical frailty
  only on a clinician's certification, and Iowa says it "may require" documentation. The tracker in
  `state-options.md` gives 2027-01 to nine States, not eight. (Corrected 2026-10-23: said "**Eight States will
  require medical-frailty documentation from January 2027, not January 2028**: Arkansas, Idaho, Indiana, Iowa, North
  Carolina, North Dakota, Ohio, Utah."; L4-13, L8-6.) Idaho allows new enrollees to attest for six months, then
  requires documentation. North Carolina statute bars self-attestation as sole evidence. **So the
  documentation-hardening date is a per-State value, not a national constant.**
- **CMS's own burden estimate:** of the roughly 20 million applicable individuals due for renewal, about **56%
  will have their compliance, or exception or exclusion, verified ex parte**, leaving the other 44 percent, roughly
  **8.8 million**, who must submit information, at an estimated **2 hours each** (91 FR 33434). The estimate is for
  people due for renewal, not for applicants. (Corrected 2026-10-23: said "of the ~20 million in the adult group,
  about **56% will be verified ex parte**"; L8-9; read in docs/domain/cms-2454-ifc/2026-11094.xml:2592 to :2594.)
  That is the addressable population.
- **Active litigation.** *Commonwealth of Massachusetts et al. v. Oz et al.*, No. 1:26-cv-12962 (D. Mass.),
  filed June 29, 2026, 26 plaintiffs. The complaint challenged three provisions as contrary to law and seven as
  arbitrary and capricious, with a Spending Clause count. On 2026-09-01 the States narrowed it, in their motion for
  partial summary judgment, to three: the **medically frail** "significantly impairs" gate, the 12-month claims
  window, and the 2028 limit on self-attestation. **The preliminary injunction was denied without prejudice on July
  29, 2026, on irreparable harm alone. The summary judgment hearing was reset to October 22, 2026** by ECF 143,
  entered 2026-10-08, before the implementation deadline. On 2026-10-29 the court ruled. Its order, entry 148,
  declared unlawful, and vacated and set aside under 5 U.S.C. 706(2), the words of the **medically frail**
  definition requiring that a condition significantly impair a person's ability to comply, enjoined CMS from
  applying them to the plaintiff States, Colorado among them, and barred it from penalizing those States for errors
  or delays in implementing the rule for six months. Its memorandum, entry 147, upheld the 12-month claims window
  and the limit on self-attestation, and its judgment, entry 149, dismissed the case. (Corrected 2026-10-29: said "As of
  2026-10-16 no ruling had issued and no injunction was in effect, so the rule was fully operative."; decision record
  0013; read in docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:23, :29 and :33,
  docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:285 and
  docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-149.txt:20.) (Corrected 2026-10-23: said "targeting the
  **medically frail** functional-impairment gate and the narrowing of self-attestation.", "**Preliminary injunction
  denied July 29–30, 2026. Summary judgment hearing October 20, 2026**" and "No injunction is in effect; the rule is
  fully operative."; L1-11, L3-1, L5-15, L8-16, L3-2, L3-4.) The States asked for vacatur of the challenged phrases, an
  injunction for the 26 plaintiffs, and six months free of penalties for implementation errors or delays; the government
  asked for remand without vacatur and said vacatur would reach States that are not plaintiffs.
  (Corrected 2026-10-29: said "The States ask for vacatur" and "the government asks for remand without vacatur and says
  vacatur"; decision record 0013; read in docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-149.txt:20.)
  Whether the vacatur reaches the States that did not sue, in CMS's practice, is an open question in
  docs/domain/open-questions.md. (Added 2026-10-29; decision record 0013; read in
  docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:23 and :29.) A second
  suit, *Taylor v. Kennedy, Jr.*, No. 1:26-cv-03705 (D. Md.), filed 2026-09-18 by 12 plaintiffs, challenged the gate,
  the "stable recovery" carve-out for substance use disorder, the 12-month claims window and the attestation limit, and
  its court vacated them on 2026-12-28, by HourKeep's reading of the order with its memorandum opinion. (Corrected
  2026-12-29: said "challenges the"; read in docs/domain/sources/courts/taylor-v-kennedy-1-26-cv-03705-90.txt:38 to
  :40.) On 2026-10-14 (ECF 28) that court set a summary judgment schedule and declined to commit to a ruling before
  2027-01-01. (Added 2026-10-23; L3-6, L1-12, L3-5.) On 2026-10-23, CourtListener's RECAP copy of the
  Massachusetts docket page, read at about 00:37 UTC, and RECAP's search index, queried then and at about 03:09 UTC,
  showed no entry after 144, a notice of appearance filed 2026-10-21, and no entry recording the October 22 hearing
  as held, no order on the motions and no termination. RECAP updates a docket only when one of its users downloads
  it from PACER, so it can lag, and PACER was not checked. (Added 2026-10-23; decision record 0006.) Build
  medically-frail logic expecting it to move.
  ([Georgetown Litigation Tracker](https://litigationtracker.law.georgetown.edu/litigation/commonwealth-of-massachusetts-et-al-v-oz-et-al/))
- **Georgia's scope is unsettled.** The IFC forces Georgia to add exclusions Pathways never had; DCH
  projects enrollment rising by ~100,000 against ~20,000 currently covered and is seeking a higher federal
  match. Pathways' extension **expires December 31, 2026**.
- **CMS ships a tool that produces a comparable artifact — but treat it as prior art, not a dependency.**
  **Emmy App** ([cms.gov](https://www.cms.gov/medicaid-chip/community-engagement-support/eligibility-made-easy),
  repo [DSACMS/iv-cbv-payroll](https://github.com/DSACMS/iv-cbv-payroll)) is open source and federal, and
  generates a standardized evidence package for the State. **Emmy API** (`CMSgov/emmy-api`) connects States
  to VA Lighthouse and the National Student Clearinghouse; folded into the Federal Data Services Hub in July
  2026. (Unverified 2026-10-23: no stored source holds this; searched docs/domain/sources/ for "Emmy" and "Data
  Services Hub", and the research of 2026-10-16 found no source for the July 2026 date; L8-17.) CMS's Emmy page, stored
  as of 2026-12-18, invites States to hook up to new Hub data sources for federal education enrollment information and
  VA disability data to optimize eligibility decisions and enhance ex-parte renewals, and gives no date they became
  available. (Added 2026-10-23; L2-18, L8-17.) (Corrected 2026-12-19: said "says the Hub now offers federal
  education-enrollment and VA disability data for eligibility and ex parte renewals"; full review 2026-12-19, red team
  R4-19, found again by the fix loop's sweep; read in
  docs/domain/sources/cms/eligibility-made-easy-2026-12-18.html:2641.)

  **Verified directly 2026-08-16.** CMS's own repo description calls Emmy App **"a prototype… currently being
  piloted for testing and validation purposes"** — weaker than the "numerous States have successfully
  piloted" framing in the first research pass. Development is genuinely active (27 commits in the most recent
  week, v0.2.0 released 2026-08-12, current work on sending CE documents to agencies over HTTP and S3;
  `emmy-api` last pushed 2026-08-03). CMS's Emmy page, read 2026-10-16, says the CE modules are piloting in one
  State, with more pilots possible in 2027, and says nothing of discontinuing Emmy. (Corrected 2026-10-23: said
  "**But there are credible reports it may be discontinued**, and active development right up to cancellation is
  the normal shape of a cancelled pilot."; L2-18, L8-17.) Read its schema; do not build on it.
- **Outreach notices: most States send September 2026.** § 435.561(b)(1)(i) counts 3 months plus the application
  lookback back from January 1, 2027, and the preamble reads that as 1-month States sending in **September**, 2-month in
  August, 3-month in July; about 36 States check 1 month. (Corrected 2026-12-21: said "§ 435.561(b) requires 3 months
  plus the application lookback, so 1-month States (about 36 of them) send in **September**, 2-month in August, 3-month
  in July."; full review 2026-12-21, red team R4-6.) Only Idaho and Indiana were on the July schedule. **And the IFC
  requires notices to all adult-group enrollees, not just those subject** — so receiving one carries almost no signal
  about whether the requirement applies to you.
- **What States accept, and it includes fax.** Missouri: portal upload, mail, **fax**, or in person. No
  State publishes MIME types or size limits. Design the export to survive print and fax.
- **What States will already have:** existing SNAP/TANF (31 States), quarterly wage data (25), Equifax Work
  Number (25), State unemployment (23), BENDEX/SDX (22), plus newer connections to the National Student
  Clearinghouse (10), VA (11), and corrections data (10). State focus groups estimated matching resolves
  only **60–80%** of enrollees. (Unverified 2026-12-14: no stored source holds this; searched
  docs/domain/cms-2454-ifc/2026-11094.xml, docs/domain/sources/federal-register/C1-2026-11094.xml and
  docs/domain/sources/cms/ce-requirement-ifc-deck-2026-07-27.txt for "focus group", "60 to 80", "60-80" (with a hyphen
  and with an en dash) and "80 percent".) **W-2 payroll income is largely solved. Community service, family
  caregiving, in-kind work, unpaid work, and self-employment are not.** (Unverified 2026-12-20: no stored source or row
  holds that W-2 payroll income is largely solved;
  state-should-verify-monthly-income-with-the-data-sources-it-uses-for-financial-eligibility and
  state-must-try-income-data-sources-for-work-hours-before-asking-the-person hold that States should use their
  financial-eligibility data for monthly income and that income data may not give hours; searched docs/domain/sources/,
  docs/domain/cms-2454-ifc/2026-11094.xml, docs/domain/cms-2454-ifc/2026-11094.txt and
  docs/domain/community-engagement-extract.md for "W-2" and "largely solved", whose one hit, in Public Law 119-21, is on
  overtime compensation on a W-2; full review 2026-12-19, corpus R3-8.)
- About **20 million people** were in the expansion group as of June 2025 — roughly 30% of enrollment
  in expansion States. (KFF)
- **Nebraska, Montana and Arkansas** went live before January 1, 2027, and **Iowa** starts 2026-12-01 (Iowa HHS),
  as § 9 has it. **Montana** held people harmless through September 2026 and has enforced since 2026-10-01, by
  denial or disenrollment, asking at redetermination for 3 months, not necessarily consecutive, since the last one
  (Montana DPHHS slides of 2026-09-10, p. 13, and https://dphhs.mt.gov/medicaidchanges/). **Arkansas**'s soft
  launch began 2026-07-01, with no disenrollment until January 2027. (Corrected 2026-10-23: said "**Iowa, Montana,
  and Nebraska** intend to implement **before** January 1, 2027. **Arkansas** plans a July soft launch with no
  disenrollment until January 2027. (KFF)"; L8-16, L6-12.)
- **Most States** plan to verify at renewal every six months and to look back **one month** at both
  application and renewal — the least restrictive configuration. (KFF)
- State sources give four States' lookbacks: **Idaho** 3 months at application and 3 in the 6-month period;
  **Indiana** 3 before application and 3 before each renewal or quarterly review; **New Hampshire** 1 at
  application, with compliance checks at least quarterly (RSA 126-AA:6); **Arkansas** 1 at application and 1 in
  each 6 months. At renewal, Kentucky asks for 3 months since the last determination (KRS 205.5371), Montana 3,
  not necessarily consecutive, North Carolina 3 of 6 and Iowa 2. (Corrected 2026-10-23: said "**Idaho, Indiana,
  and New Hampshire** have enacted legislation requiring **more than one month** of lookback at application
  and/or renewal, with **quarterly** compliance checks in Indiana and New Hampshire. Arkansas will also look back
  more than one month at renewal. (KFF)"; L4-14, L8-7, L4-15, L3-17.)
- Seven States overall reported early implementation or more restrictive verification than required.
  (KFF)
- CMS announced that Medicaid technology vendors pledged **over $600 million** in no-cost or
  discounted products to support implementation.
  ([CMS](https://www.cms.gov/newsroom/press-releases/medicaid-technology-companies-pledge-600m-savings-support-community-engagement-related-state))
- Relevant analyses: [CBPP vendor landscape](https://www.cbpp.org/research/health/assessing-the-medicaid-work-requirement-vendor-landscape)
  and [Code for America, *Implementing Medicaid Work Requirements: A Guide for States* (July 2026)](https://files.codeforamerica.org/2025/08/20162845/Implementing-Medicaid-Work-Requirements%E2%80%93A-Guide-for-States.pdf).

*Content in this section was rephrased for compliance with licensing restrictions.*

---

## 12. Open questions to track

1. **Final rule.** 79,718 comments were filed. Expect a final rule that may revise IFC
   interpretations. Treat every interpretation here as versioned.
2. **§ 435.916 reconciliation.** The IFC text says 12-month MAGI renewals while the preamble
   references a statutory 6-month renewal for the adult group under § 1902(e)(14)(L). No reconciling rulemaking has
   issued: as of 2026-10-16 the Federal Register's only CMS documents matching § 435.916 or § 1902(e)(14)(L) since
   July 4, 2025 were the interim final rule and its correction, and CMS addressed the 6-month renewal in SMD 26-001
   of March 6, 2026, on § 71107 of PL 119-21. (Corrected 2026-10-23: said "A separate rulemaking is presumably
   pending."; L2-2, L3-10; read in docs/domain/sources/cms/smd-26-001.txt:6 to :11.)
3. **State medically frail lists.** Each State must develop an auditable condition list, and must have reasonable
   processes and criteria for someone whose condition is not on it to request consideration. (Corrected 2026-10-23:
   said "Each State must publish an auditable condition list."; L8-4; read in
   docs/domain/cms-2454-ifc/2026-11094.xml:3684 to :3687.) None are catalogued here yet; they materially affect who
   qualifies.
4. **Emmy / Hub data sources.** Now rows
   state-must-connect-to-a-new-data-source-on-the-secretarys-service-within-12-months in
   docs/domain/community-engagement-extract.md (2026-12-19). CMS's Emmy page, stored as of 2026-12-18, invites States to
   hook up to new Hub data sources for federal education enrollment information and VA disability data to optimize
   eligibility decisions and enhance ex-parte renewals (§ 11), and gives no date they became available. (Corrected
   2026-12-19: said "read 2026-10-16, says the Hub now offers federal education-enrollment and VA disability data for
   eligibility and ex parte renewals"; full review 2026-12-19, red team R4-19; read in
   docs/domain/sources/cms/eligibility-made-easy-2026-12-18.html:2641.) (Corrected 2026-10-23: said "National Student
   Clearinghouse and VA connections are described as forthcoming. Availability dates unknown."; L2-18, L8-17; read in
   docs/domain/sources/federal-register/C1-2026-11094.xml:97.)
5. **State plan / SPA templates.** CMS has published the MACPro implementation guide for the "Community Engagement
   for Certain Adults" State plan page (PDF created 2026-08-04,
   https://www.medicaid.gov/resources-for-states/downloads/macpro-ig-community-engagement-certain-adults.pdf). It
   holds the elections C.1 short-term hardship, D.2 months before application, D.4 months at renewal, E.1 to E.3 more
   frequent verification, and F.3 the "unable to verify" option at renewal. The guide is not stored in the corpus.
   (Corrected 2026-10-23: said "CMS says the election material is "currently under development.""; L2-6, L4-6,
   L6-2.)
6. **Per-State elections.** The consolidated parameter list in § 10 needs per-State values; only
   partial data exists today via KFF.

(Corrected 2026-12-29: three lines named decision records of v1, which are on the branch experiment-1 and not in this
tree. The ones on the source tier and on computing a household figure now point at `docs/design.md`, and the pointer
after Emmy's schema is dropped; git history keeps the old words at 697e2d1; decision records 0001 and 0037.)
