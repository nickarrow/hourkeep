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
>    `b9b9594`). **For any household-income or countable-income claim, cite that document, not this one.**
>    Anything § 435.603-related in this file is the IFC's *characterization* of § 435.603 and is one source
>    tier down.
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

This is the single most important structural fact. HourKeep currently has one flat `isExempt`
boolean. The rule has **three legally distinct statuses** with different effects.

| Tier | CFR | Term | Legal effect | Key consequence |
|---|---|---|---|---|
| 1 | § 435.554 | **Specified excluded individual** | **Not an applicable individual at all.** Community engagement is not a condition of eligibility | State is **prohibited** from assessing compliance (§ 435.556(c)). Takes precedence over everything |
| 2 | § 435.553 | **Mandatory exception** | Still an applicable individual, but **deemed to have demonstrated** community engagement for a month | Applies per-month: under (a), for **part or all** of a month; under (b), for a month if the individual was an inmate of a public institution at any point in the 3-month period ending on its first day (Corrected 2026-11-13: said "Applies per-month, for **part or all** of a month"; read in docs/domain/cms-2454-ifc/2026-11094.xml:3624 and :3629.) |
| 3 | § 435.555 | **Optional short-term hardship exception** | Deemed to have demonstrated, **at State option only** | Must not be applied to specified excluded individuals (§ 435.555(f)) |

Ordering rule (§ 435.557(c)(2)): the agency **must** determine specified excluded status whenever it
has sufficient information, **regardless of whether the individual also demonstrates community
engagement** or meets an exception. Exclusion always wins.

Interaction (§ 435.553(a)(4)): having been a specified excluded individual for part or all of a month
**is itself** a mandatory exception for that month, for an applicable individual; the State must not deem compliant
a person who is a specified excluded individual in the month of application, when it processes the renewal or, if
elected by the State, at the time of a more frequent verification of compliance.
(Corrected 2026-11-13: said "being a specified excluded individual **is itself** a mandatory exception."; read in
docs/domain/cms-2454-ifc/2026-11094.xml:3628, :1329, :737 and :739.) So when someone loses exclusion status, they are
deemed compliant for every month in the review period during which they were excluded. This is the rule's main
transition protection.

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

An applicable individual demonstrates community engagement **for a month** by meeting one or more of:

| # | Pathway | Threshold |
|---|---|---|
| 1 | Work | ≥ 80 hours |
| 2 | Community service | ≥ 80 hours |
| 3 | Work program participation | ≥ 80 hours |
| 4 | Enrolled in an educational program **at least half-time** | no hours required |
| 5 | Any combination of (1)–(4) | ≥ 80 hours total |
| 6 | Monthly income | ≥ federal minimum wage × 80 |
| 7 | Seasonal worker average monthly income over the **preceding 6 months** | ≥ federal minimum wage × 80 |

**States must make all seven available.** They may not offer only a subset.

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

Verification data source: the **National Student Clearinghouse** (states may connect or purchase). The preamble says the
enrollment status the institution determines is reported to the National Student Clearinghouse, a data source States
can use to verify enrollment, at 91 FR 33358, and that a State may purchase data from it or establish a direct
connection with it at 91 FR 33400. (Added 2026-12-01; read in docs/domain/cms-2454-ifc/2026-11094.xml:523 and :1834.)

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

- Work, community service, and work program hours are **determined separately** based on time spent
  on the specific activity in that month, then **added together**.
- Education hours are combined **only if enrolled less than half-time**. If enrolled at least
  half-time, the individual has already demonstrated compliance under (a)(4) and combination is
  **not permitted**.
- **Income-to-hours proxy** — § 435.552(e)(2)(i)–(ii): if monthly income is **below** the threshold
  **and** the agency lacks hours documentation, the agency **may** credit work hours as:

  ```
  workHours = monthlyIncome ÷ federalMinimumWage
  ```

  CMS worked example: $380 ÷ $7.25 = 52 hours → individual needs 28 more hours from other
  activities. The agency must use a reasonable method to allocate hours **between household members**.
  This option may be used **only** when income is below the threshold and hours are unknown.

### 2.6 Monthly income — § 435.552(f) · **the largest divergence from HourKeep**

The threshold is `applicable federal minimum wage × 80`. In 2026 that is **$7.25 × 80 = $580**.

- The minimum wage is the one **in effect when the State applies the threshold** — so the value is
  dynamic if the FLSA is amended.
- States **may not** use the tipped wage (FLSA § 3(m)), the $4.25 youth introductory wage (FLSA
  § 6(g)), or a **State** minimum wage, even if higher. Only 29 U.S.C. 206(a)(1)(C).

**Income is MAGI-based household income**, not individual earned income:

> States must use the individual's MAGI-based income as defined at § 435.603(e), for their MAGI-based
> household as defined at § 435.603(d) and (f).

- Countable income under § 435.603(e) includes **earned income and countable unearned income**.
- Household income under § 435.603(d)(1) is the **sum of the MAGI-based income of every individual included
  in that individual's household** — **but (d)(2) excludes** two categories, in each case **whether or not
  they actually file**: (i) an individual in the household of a **natural, adopted, or step parent** who is
  **not expected to be required to file** under IRC § 6012(a)(1) *for the taxable year in which eligibility is
  being determined*, and (ii) a **tax dependent** described in (f)(2)(i) meeting the same filing test. **The
  test is the filing threshold for that year, not age.**
  And under § 435.603(f) composition follows **tax filing relationships rather than residence**, so it is
  **asymmetric and per-person**: two adults in one dwelling can have different households, and there is no
  "the household," only *this individual's* household.

  > ⚠️ **Source tier.** An earlier version of this line read "the total income of everyone in the household."
  > That is **CMS's preamble gloss** (91 FR 33348, at `2026-11094.txt:674`), **not the regulation**, and it
  > overstates income — the user-unfavorable direction, and exactly the error ADR-0003 exists to prevent. The
  > regulatory text is extracted at
  > [`../supporting-regs/README.md` § 1.1](../supporting-regs/README.md). **Cite that, not this section, for
  > any household-income claim.**
  >
  > This is also why HourKeep must not compute a household figure: the blocker is **eliciting** the user's
  > tax filing structure, not summing. See ADR-0003.
- CMS explicitly **considered and rejected** counting only earned income, reasoning that
  § 1902(e)(14)(A) mandates MAGI for "any other purpose applicable under the plan for which a
  determination of income is required," and § 1902(xx) does not override it.
- The income is evaluated **for each month of the review period**, not the month of application
  (§ 435.552(f)(2), applying § 435.603(h) to the review month).

### 2.7 Seasonal workers — § 435.552(g)

**Seasonal worker** is defined by 26 U.S.C. 45R(d)(5)(B): a worker performing labor or services on a
seasonal basis **as defined by the Secretary of Labor**, *including* workers whose employment "pertains to
or is of the kind exclusively performed at certain seasons or periods of the year and which, from its
nature, may not be continuous or carried on throughout the year" (29 CFR 500.20(s)(1)), **and** retail
workers employed exclusively during holiday seasons.

> **Those two categories are inclusive examples, not a closed test**, and the IFC provides **no
> verification rule for seasonal-worker status anywhere.** An earlier draft of this extract called it "an
> objective legal test, not self-declaration" — that was unsupported. The category is broader and softer
> than that, which is user-favorable.

**Two computation paths, depending on State election:**

1. **State elects a "reasonably predictable changes" methodology** (§ 435.603(h)(3)) — most states do.
   Income is prorated across up to 12 months. CMS example: $500 steady + $1,200 expected Oct–Dec
   → $1,200/12 = $100/month prorated → $600/month in every month of the year.

2. **State does not elect it** — use the **average over the 6 months preceding the month being
   assessed**. The assessed month is **not** included.

   CMS worked example: applicant files in **July**, State has a 1-month review period → review month
   is **June** → average income from **December through May**. With 2 months at $1,500:
   `$3,000 ÷ 6 = $500`, which is below $580 → **not** compliant for June.

   At renewal the window slides per month: assess July → average Jan–Jun; assess August → average
   Feb–Jul; assess September → average Mar–Aug.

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

- **(2) American Indians.** **States must not reverify this status** — it is not subject to change. The preamble
  says so at 91 FR 33366, and at 91 FR 33396 and 33403 says States do not need to reverify it. (Added 2026-10-29;
  read in docs/domain/cms-2454-ifc/2026-11094.xml:771, :1777 and :1867.)
- **(3) Paid caregivers qualify.** The criteria apply "regardless of whether the individual is a paid or an
  unpaid family caregiver," because the exclusion recognizes the time and responsibility, not the
  compensation. The preamble says so of family caregivers at 91 FR 33370. (Added 2026-10-29; read in
  docs/domain/cms-2454-ifc/2026-11094.xml:936.)
- **Guardianship is the one basis where a document is mandatory now.** The pre-2028 latitude to accept
  non-documentary information **does not apply** to verifying guardianship status — a court order or other
  legal instrument is required. (Unverified 2026-10-29: no stored source holds that guardianship is the only such
  basis or that the pre-2028 latitude does not apply to it; searched docs/domain/cms-2454-ifc/2026-11094.xml and
  docs/domain/sources/federal-register/C1-2026-11094.xml for "guardian" with "document", "2028" and "legal
  instrument". The one hit, 2026-11094.xml:1877 (91 FR 33404), says the State must require a court order or other
  legal instrument in accordance with applicable State law to verify an individual's status as a guardian.)
- **(4) Veterans.** **A screener asking only "is your rating 100%?" wrongly excludes them.** Ask about 100%
  *compensation*, not the combined rating alone. Reverification differs by type: a **permanent and total** rating
  **may not be reverified**; a **temporary** total rating **must be reverified at least every 12 months**. The
  preamble gives the reverification rule at 91 FR 33372. (Added 2026-10-29; read in
  docs/domain/cms-2454-ifc/2026-11094.xml:992.)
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
  accept** an attestation of pregnancy or postpartum entitlement unless it holds information that is not reasonably
  compatible with it. No document needed. The preamble says so at 91 FR 33408; how a State verifies an exclusion is
  § 435.557, which increment 2.6 rows. (Added 2026-10-29; read in docs/domain/cms-2454-ifc/2026-11094.xml:1988.)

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

**Threshold question first:** is the person a specified excluded individual or an applicable
individual? Determined as of the **month of application**, or when the State **processes the renewal**.
If excluded, the State **must not** assess compliance for any prior month.

### Review periods

| Context | Review period | Months required |
|---|---|---|
| **Application** — § 435.556(a)(1) | The **1–3 consecutive months immediately preceding the month of application**, as specified in the State plan | All of the State-elected months |
| **Renewal, no more-frequent verification** — (a)(2)(i) | The **eligibility period**: effective date of most recent determination/redetermination at renewal → renewal due date | ≥ 1 month, State-specified, **not necessarily consecutive** |
| **Renewal, with more-frequent verification** — (a)(2)(ii) | Between the most recent demonstration and the next one due | ≥ 1 month, **not necessarily consecutive** |
| **Became applicable mid-period** — (a)(2)(iii) | Most recent determination/redetermination → **end of the month prior** to the month they enroll in the CE-subject group | Lesser of State-elected months or months in the review period |

The table's row for renewal with no more frequent verification runs the period to the renewal due date, as 42 CFR
435.556(a)(2)(i) does with "the date the individual's renewal is due", and says nothing of a renewal started before
that date; the statute, SSA 1902(xx)(1)(B)(i), runs it to "such individual's next regularly scheduled redetermination
of eligibility (as verified by the State as part of such regularly scheduled redetermination of eligibility)". The
preamble says "A renewal is considered initiated when the State begins reviewing reliable information available to the
State", and that a person renewed every 6 months "may only have been enrolled in their current eligibility period for
approximately 3 months when the State initiates the next renewal". Which months of the period a State assesses when it
starts a renewal before the date it is due is the open question "When a State starts a renewal before the date it is
due, which months of the review period does it assess?" in docs/domain/open-questions.md. (Added 2026-12-02; full
review 2026-12-01, corpus R3-1; read in docs/domain/cms-2454-ifc/2026-11094.xml:3798, :2149 and :1680, and
docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15450 to :15453.)

The table's row for becoming applicable mid-period ends the period before the month the person enrolls in the
CE-subject group, as the preamble does with "the end of the month prior to the month in which the individual enrolls
in coverage in a group or an applicable section 1115 demonstration subject to community engagement". 42 CFR
435.556(a)(2)(iii) ends it with "the end of the month prior to the month in which the individual becomes an applicable
individual". Which ends it, where the two months differ, is the open question "Does the review period after a change
in circumstances end before the month the person becomes an applicable individual or before the month they enroll in
the new group?" in docs/domain/open-questions.md. (Added 2026-12-02; full review 2026-12-01, corpus R3-1; read in
docs/domain/cms-2454-ifc/2026-11094.xml:1699 and :3800.)

**§ 435.556(b):** a State must not require demonstration for a period exceeding the review period —
**but this caps only (a)(2)(i), (ii), and (iii)**, i.e. enrolled beneficiaries. It does **not** reach
(a)(1) applications.

**The exclusion has no monthly-duration requirement.** "There is no requirement that an individual who is
a specified excluded individual meet that definition for the required number of months during the review
period." This is the cleanest statement of why Tier 1 differs categorically from Tier 2.

**"Whether or not consecutive" is not a grant of State discretion.** CMS interprets it to mean States
may **not** require consecutive months at renewal, and may **not** dictate *which* specific months.
Any qualifying month(s) in the review period count.

**§ 435.556(c):** a State **may not** apply these requirements to specified excluded individuals.

**§ 435.556(d):** the determination notice must specify whether the individual (1) meets specified
excluded individual criteria, or (2) is an applicable individual and whether they demonstrated or
were deemed to have demonstrated community engagement for the specified month(s).

---

## 7. Verification — § 435.557

### 7.1 Reliable information available to the State — § 435.557(a)

Information the agency has or **should have** access to, including but not limited to:
(i) approved electronic data sources documented in the verification plan; (ii) other State or local
agencies; (iii) federal data via the electronic service under § 435.949; (iv) the State eligibility
system; (v) the individual's case record; (vi) **payroll data**; (vii) **adjudicated claims from the
preceding 12 months — paid, pended, or denied**; (viii) **encounter data for the preceding 12 months**.

**Period of enrollment** — a continuous period of enrollment without disenrollment, regardless of the
number of eligibility periods, redeterminations, renewals, or transitions between eligibility groups.

### 7.2 Ex parte first — § 435.557(b)

The agency **must** use reliable information available to the State **before requesting anything from
the individual**.

> **This is the single largest driver of a user needing to do nothing, and it should be explained to them.**
> States **must** require SNAP and TANF information, **incarceration data** from correctional facilities,
> and **education information** from State colleges, community colleges, high school equivalency programs,
> and high schools. Combined with payroll data, 12 months of adjudicated claims, and encounter data, these let the
> State verify many people without asking them for anything. CMS estimates that about 56 percent of the roughly 20
> million applicable individuals due for renewal will have their compliance with, or exception or exclusion from, the
> requirement verified ex parte, and that the other 44 percent, 8.8 million people, will need to provide information
> to the State (91 FR 33434). The estimate is for people due for renewal, not for applicants. (Corrected 2026-10-23:
> said "a large share of users will never be asked for anything."; L8-9; read in
> docs/domain/cms-2454-ifc/2026-11094.xml:2592 to :2594.)
>
> Corollary from § II.I.6.e: the State **must not request** documentation when the hours already visible in
> its own data are sufficient.
>
> **Reasonable modifications (§ 504, § 1557, ADA).** For applicable individuals who meet the definition of
> a person with a disability but do **not** qualify for an exclusion or exception, the IFC reminds States
> they **are required to provide reasonable modifications** to comply with the requirement. This is the
> fallback for every user who screens out of both Tier 1 and Tier 2, and it belongs in the UI. It must identify data sources, may deem a connection ineffective only after weighing
administrative cost against program integrity and the risk of eligible people being denied, must
document all of this in its **verification plan** under § 435.945(j), and must actually request and
use the documented sources.

### 7.3 The January 1, 2028 hardening date — § 435.557(b)(2)

| Period | Rule |
|---|---|
| **Through December 31, 2027** | The agency **may** require documentation **or** accept other information, even if documentation is reasonably available |
| **Beginning January 1, 2028** | The agency **must require documentation whenever documentation is reasonably available** |

Always, per § 435.557(b)(2)(iii):
- (A) the agency **must accept information other than documentation** when no documentation is
  reasonably available; and
- (B) the agency **may not deny or terminate eligibility solely because the individual cannot produce
  documentation that does not exist or is not reasonably available**, though it may specify what
  information it considers sufficient instead.

CMS's own examples of "reasonably available documentation": **paystubs** (work hours or income); a
**document from a community service organization** showing hours volunteered; **transcripts or class
schedules** (half-time enrollment); a **VA document** showing disability status; **SNAP or TANF
approval notices**.

CMS's examples of when documentation does **not** exist: family caregiving, which "often occurs
outside of an employer/employee or other contractual relationship"; and loss of documents to a house
fire or flood.

### 7.4 Submission — § 435.557(b)(4) · **this defines HourKeep's output target**

The State must accept information and documentation via **all** the modalities through which it must
accept applications under § 435.907(a): **online, by telephone, by mail, in person, and via other
commonly available electronic means**.

**Who may submit:** the individual; **an adult in the individual's household** (§ 435.603(f)) **or
family** (IRC § 36B(d)(1)); an **authorized representative**; or, if the individual is incapacitated,
someone acting responsibly for them.

### 7.5 Sequencing rules — § 435.557(c)

- **(c)(1)** The State **may not limit** which activities or statuses it checks. It must keep checking
  until it verifies compliance, deemed compliance, or exclusion. Only after exhausting all reliable
  information may it request information from the individual or start noncompliance procedures.
- **(c)(1)(ii)** Once verified, the State need not keep checking — **unless** it has information
  suggesting the person may qualify for an exclusion.
- **(c)(2)** The State **must** apply an exclusion whenever it has sufficient information, even if
  compliance is already verified.
- **(c)(3)** If compliance is verified but exclusion needs more information, the State **must enroll
  promptly** and verify the exclusion **post-enrollment**. It may not delay enrollment.

CMS guidance on ordering: prefer longer-lasting exclusions. If someone is both an American Indian and
a parent of a dependent child, apply the American Indian exclusion, because it never needs reverifying.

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
  even in a State that otherwise reverifies annually."; read in docs/domain/cms-2454-ifc/2026-11094.xml:1952.)

### 7.8 Mandatory exception verification — § 435.557(g)

Now rows mandatory-exception-verified-as-paragraph-b2-says, state-may-elect-not-to-seek-more-on-a-mandatory-exception,
inconsistent-information-on-a-mandatory-exception-needs-documentation-from-2028 in
docs/domain/community-engagement-extract.md (2026-11-13).

### 7.9 Federal data services — § 435.557(e)

Must obtain information through the Secretary's electronic service (the **Federal Data Services Hub**) where available.
New data sources must be connected **as soon as practicable, no later than 12 months** after first becoming available.
The preamble gives the **National Student Clearinghouse** and the **VA** as examples of the additional data sources CMS
expects to connect, and the **Eligibility Made Easy (Emmy)** tool as another federal service it is establishing; CMS's
Emmy page, read 2026-10-16, says the Hub now offers federal education-enrollment and VA disability data (§ 11).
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

- **(a)** Unless the State is granted an exemption under § 435.560, required as a condition of eligibility for
  medical assistance furnished **on or after January 1, 2027**. (Corrected 2026-12-01: said "Required for medical
  assistance furnished"; read in docs/domain/cms-2454-ifc/2026-11094.xml:3996.)
  Whether the condition governs a person who has not shown compliance during a hold harmless period, which CMS's
  letter SMD 26-006 offers States through June 30, 2027 and in which a State that elects it "may suspend denials of
  eligibility and disenrollments when applicable individuals do not demonstrate compliance with community
  engagement", is the open question "During a state's hold harmless period, which governs a person who has not shown
  compliance: the denial and disenrollment of 42 CFR 435.558(d)(2) and the condition of eligibility of § 435.559(a),
  or SMD 26-006's suspension?" in docs/domain/open-questions.md. (Added 2026-12-02; read in
  docs/domain/sources/cms/smd-26-006.txt:50 to :52.)
- **(b)** States **may** implement earlier via State plan or § 1115 demonstration. Nebraska went live
  **May 1, 2026** and has already disenrolled people; Montana and Arkansas July 1, 2026; Iowa December 1, 2026.
- **(c)** For a beneficiary **enrolled as of the implementation date**, verify compliance at their
  **first renewal initiated on or after** that date — not immediately.

> **Three provisions can push people later than January 1, 2027.** In a State that implements on January 1, 2027
> and takes SMD 26-001's first path, many existing enrollees' renewals are rescheduled promptly and initiated from
> January 1, 2027, in practice January 4, 2027. (Corrected 2026-10-18: said "**The January 1 cliff is much softer
> than it looks. Three provisions push most people later.**"; L2-4; read in
> docs/domain/sources/cms/smd-26-001.txt:318 to :326 and docs/domain/cms-2454-ifc/2026-11094.xml:3998.)
>
> **1. Pending applications are decided under the rules on the date they were submitted.** Applications submitted
> **before** the implementation date, with no eligibility determination yet made, are adjudicated under the
> policies in place on the date the application was submitted, the preamble says, consistent with § 435.915.
> (Corrected 2026-12-01: said "**1. Pending applications are grandfathered.** Applications filed **before** the
> implementation date are" and "adjudicated under the rules in effect on the filing date (§ 435.915). CMS's example:
> filed December 15,"; read in docs/domain/cms-2454-ifc/2026-11094.xml:2138.) CMS's example: filed December 15,
> 2026, decided January 15, 2027 → the State **must not** evaluate community engagement for November 2026.
> Community engagement then applies at the next periodic renewal.
>
> **2. "Renewal initiated" means when ex parte review begins**, not when the eligibility period ends. CMS
> explicitly rejected an end-date trigger, noting that a January 31, 2027 renewal due date would otherwise
> force verification at renewals initiated as early as **November 2026**. With 60–90 day renewal cycles, a
> beneficiary whose renewal is due January or February 2027 **may not face community engagement until
> mid-2027**.
>
> **3. Existing enrollees are assessed at their first renewal initiated on or after the implementation date**
> (§ 435.559(c)), which can be the implementation date itself. (Corrected 2026-10-18: said "**3. Existing enrollees
> are not assessed on day one at all** — only at that first initiated renewal."; L2-4; read in
> docs/domain/sources/cms/smd-26-001.txt:318 to :326 and docs/domain/cms-2454-ifc/2026-11094.xml:3998.)
>
> **Who *is* exposed in early 2027:** the requirement is for applicable individuals (§ 435.559(a)) in a State
> where it is in effect, that is, a State not granted an exemption under § 435.560. Among
> them: new applicants in January 2027 and later (assessed on the 1–3 months **immediately preceding**
> application, so December 2026 activity); in an early-implementing State, applicants who apply on or after
> its implementation date, and enrollees at their first renewal initiated on or after that date
> (§ 435.559(b) and (c)); and, in a State that implements on January 1, 2027, enrollees whose renewal is
> initiated in early 2027, under either of SMD 26-001's paths. Under the second path that is the renewal
> already scheduled. Under the first path it also takes in adults already in a 12-month eligibility period in
> the adult expansion group, SMD 26-001's name for the people subject to 6-month renewals under the state plan
> or a demonstration, whose already-set 2027 renewals the State moves earlier. The earliest of those can begin
> on January 1, 2027, in practice January 4, 2027, and SMD 26-001 expects a State on that path to initiate a
> large volume of renewals as early as January 1, 2027. That is the population to design for first.
> (Corrected 2026-10-17: said "and anyone in an early-implementing State.";
> L2-4; read in docs/domain/sources/cms/smd-26-001.txt:258 and :303.)
> (Corrected 2026-10-19: said "anyone in an early-implementing State,"; L2-4; read in
> docs/domain/sources/cms/smd-26-001.txt:318 to :326 and docs/domain/cms-2454-ifc/2026-11094.xml:3996 and
> :3998.)
> (Corrected 2026-10-19: said "the requirement is for applicable individuals (§ 435.559(a))."; read in
> docs/domain/cms-2454-ifc/2026-11094.xml:3996, :3997 and :3998.)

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

**Timing** — § 435.561(b): notice must go out **3 months plus the number of months specified under
§ 435.556(a)(1)** before implementation. A State with a 3-month application lookback therefore had to
notify by **July 1, 2026**. Also upon enrollment between initial outreach and implementation; and
periodically at determination/redetermination/renewal/change in circumstances, when the State elects
or deselects hardship, when a hardship becomes available or is anticipated to expire, when a
beneficiary **loses specified excluded individual status**, and upon CMS request.

**Content** — § 435.561(c): how to comply; explanation of exceptions **and** exclusions; who is an
applicable individual; the number of months required at renewal; how often the State verifies if it
elected more frequent verification; consequences for Medicaid **and APTC/PTC**; and **how to report
status changes** affecting exceptions, hardship, or exclusion.

**Modalities** — § 435.561(d): regular mail (or electronic if the individual elects), **plus at least
one of**: the individual's electronic account, telephone, text message, or other commonly available
electronic means. MCOs/PIHPs/PAHPs/PCCMs may be used to deliver notice.

### Monitoring — § 435.562

States must submit timely, complete, sufficient-quality data on: enrollment totals; application and
renewal processing and timeliness; determination and redetermination outcomes; **population counts of
individuals subject to the requirement and their compliance, including their manner of compliance**;
and anything else CMS specifies. Failure can trigger corrective action under SSA § 1904.

### No waivers — § 435.563

Now rows no-waiver-of-community-engagement, demonstration-must-meet-every-community-engagement-requirement in
docs/domain/community-engagement-extract.md (2026-10-23).

### Conflict of interest — § 438.58(b)

A State **may not use** an MCO, PIHP, PAHP, or other contractor to determine beneficiary compliance
**unless** that entity has no direct or indirect financial relationship with an MCO/PIHP/PAHP
responsible for providing or arranging covered services for its enrollees.

### Renewal frequency — a cross-cutting caution

The IFC revises § 435.916(a)(1) to say MAGI eligibility is renewed **once every 12 months and no more
frequently**. But the preamble (§ II.I.6) states:

> effective January 1, 2027, most of the population required to demonstrate community engagement is
> also subject to a new **6-month renewal** requirement for the adult group under § 1902(e)(14)(L).

That 6-month requirement comes from § 71107 of PL 119-21, which adds SSA 1902(e)(14)(L), and is **not implemented by
this rule**. (Corrected 2026-10-23: said "comes from a **different** section of PL 119-21"; L3-9; read in
docs/domain/hr1/119hr1enr-title7-part3.md:233 to :244.) It **does not apply** to the American Indians and Alaska
Natives described in SSA 1902(xx)(9)(A)(ii)(II), or to people described in the adult group in a State that covers
them only through a partial expansion under a § 1115 demonstration; they remain on 12-month renewals. People described
in the adult group who are covered under a waiver, a § 1115 demonstration included, that gives coverage equivalent to
minimum essential coverage to everyone in the group do get 6-month renewals. (Corrected 2026-10-23: said "It **does
not apply** to American Indians or to most § 1115 demonstration enrollees, who remain on 12-month renewals."; L2-3;
read in docs/domain/sources/cms/smd-26-001.txt:23 to :26, :118 to :122 and :133 to :146.) Treat the 6-month figure
as operative. CMS's guidance on it is SMD 26-001, sent to State Medicaid Directors on March 6, 2026. As of
2026-10-16 the Federal Register's only CMS documents matching § 435.916 or § 1902(e)(14)(L) since July 4, 2025 were
the interim final rule and its correction, so no rulemaking reconciling § 435.916 has issued. (Corrected 2026-10-23:
said "Treat the 6-month figure as operative but sourced elsewhere, and watch for the separate rulemaking that
reconciles § 435.916."; L2-2, L3-10; read in docs/domain/sources/cms/smd-26-001.txt:6 to :11.)
SMD 26-001 gives a State two paths for adults already enrolled on January 1, 2027. On the first, the State moves
already-set 2027 renewal initiation dates earlier, to no earlier than January 1, 2027, in practice January 4, 2027,
and grants 6 months at that renewal. On the second, it keeps the already-set dates and grants 6 months at the first
renewal initiated in 2027. A person's next renewal date turns on the State's path. CMS treats shortening an
eligibility period, and moving someone at renewal from a group with a 12-month period to one with 6 months, as an
action under 42 CFR 431.201 that needs at least 10 days' advance notice with fair hearing rights. A State that covers
the adult group in its State plan must submit a SPA through MACPro no later than March 31, 2027. (Added 2026-10-23;
L3-11, L2-5; read in docs/domain/sources/cms/smd-26-001.txt:289 to :308, :364 to :369, :443 to :446 and :492 to
:496.)

Practical note from the preamble: most States take 60–90 days to process a renewal cohort, so someone
on 6-month renewals may be only ~3 months into an eligibility period when the next renewal starts.

---

## 10. Consolidated state-configurable parameters

These are the axes for HourKeep's policy-profile module.

> **Two corrections to how this table reads.** First, **the rule states no defaults** — the final column is
> *our assumption pending State data*, not law. Two assumptions are affirmatively counter-indicated: CMS
> says documentation "will generally be available" and **encourages** States to require it, and the
> income-to-hours proxy default is a guess. Second, **not every row is a State election** — the federal
> minimum wage is statutory, and the 90-day reconsideration period is a **federal floor** where the only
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
| Income-to-hours proxy | § 435.552(e)(2)(i) | may / may not use | **may** (user-favorable) |
| Reasonably predictable changes methodology | § 435.603(h)(3) | elect increases / decreases / both / none; window up to 12 months | **not elected** → 6-month preceding average |
| Caretaker relative optional relationships | § 435.554(a), caretaker relative (iv) (Corrected 2026-10-23: said "§ 435.554(a)(iv)"; read in docs/domain/cms-2454-ifc/2026-11094.xml:3634 and :3642.) | State elections carry from § 435.110 | **base list only** |
| Medically frail condition list | § 435.554(c)(5)(ii) | State-developed, auditable | **unknown — must be requested from the State** |
| Rehab program minimum time commitment | § 435.554(c)(8) | may establish | **none** |
| Implementation date | § 435.559(b) | Jan 1 2027 or earlier | **Jan 1, 2027** |
| Good faith effort exemption | § 435.560 | request / not; ≤ Dec 31 2028 | **not exempt** |
| Documentation posture | § 435.557(b)(2)(i) | through 2027: may require docs or accept other info | **accept other info**, but prepare for the 2028 hardening |
| Reconsideration period | § 435.916(a)(3)(iii) | ≥ 90 days | **90 days** |
| Federal minimum wage *(statutory, not an election)* | § 435.552(f) | currently $7.25 | **$7.25 → threshold $580** |

### Additional State options (added on validation)

| Parameter | CFR | Options | Note |
|---|---|---|---|
| **"Unable to verify" at renewal** | § 435.558(b)(2) | **Option 1** (notice concurrent with renewal form) or **Option 2** (notice after the form period or, if earlier, after the form is returned without sufficient information) (Corrected 2026-10-19: said "**Option 2** (notice after form period)"; read in docs/domain/cms-2454-ifc/2026-11094.xml:2038.) | Documented in the State plan. Changes whether the user gets one window or two |
| **"Unable to verify" at more frequent verification** | § 435.558(b)(3) | two options, "similar to" those at renewal (91 FR 33412), with no renewal form: unable to verify after a data check alone, or after a data check and a request for information that is not returned or not sufficient (Corrected 2026-10-19: said "same binary"; read in docs/domain/cms-2454-ifc/2026-11094.xml:2068 and docs/domain/sources/federal-register/C1-2026-11094.xml:153 to :155.) | |
| **Election not to seek further information on an attested mandatory exception** | § 435.557(g)(1) | may / may not | CMS **encourages States not to use it**. Does not apply where reliable information is *inconsistent* with what the individual reported |
| **Which activities qualify as community service** | § 435.552(b) | State determines | Material per-State variable for a volunteering tracker |
| **What non-documentary information is "sufficient"** | § 435.557(b)(2)(iii)(B) | State determines | |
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
  suit, *Taylor v. Kennedy, Jr.*, No. 1:26-cv-03705 (D. Md.), filed 2026-09-18 by 12 plaintiffs, challenges the
  gate, the "stable recovery" carve-out for substance use disorder, the 12-month claims window and the attestation
  limit. On 2026-10-14 (ECF 28) that court set a summary judgment schedule and declined to commit to a ruling before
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
  Services Hub", and the research of 2026-10-16 found no source for the July 2026 date; L8-17.) CMS's Emmy page
  says the Hub now offers federal education-enrollment and VA disability data for eligibility and ex parte
  renewals. (Added 2026-10-23; L2-18, L8-17.)

  **Verified directly 2026-08-16.** CMS's own repo description calls Emmy App **"a prototype… currently being
  piloted for testing and validation purposes"** — weaker than the "numerous States have successfully
  piloted" framing in the first research pass. Development is genuinely active (27 commits in the most recent
  week, v0.2.0 released 2026-08-12, current work on sending CE documents to agencies over HTTP and S3;
  `emmy-api` last pushed 2026-08-03). CMS's Emmy page, read 2026-10-16, says the CE modules are piloting in one
  State, with more pilots possible in 2027, and says nothing of discontinuing Emmy. (Corrected 2026-10-23: said
  "**But there are credible reports it may be discontinued**, and active development right up to cancellation is
  the normal shape of a cancelled pilot."; L2-18, L8-17.) Read its schema; do not build on it. See ADR-0006.
- **Outreach notices: most States send September 2026.** § 435.561(b) requires 3 months plus the
  application lookback, so 1-month States (about 36 of them) send in **September**, 2-month in August,
  3-month in July. Only Idaho and Indiana were on the July schedule. **And the IFC requires notices to all
  adult-group enrollees, not just those subject** — so receiving one carries almost no signal about whether
  the requirement applies to you.
- **What States accept, and it includes fax.** Missouri: portal upload, mail, **fax**, or in person. No
  State publishes MIME types or size limits. Design the export to survive print and fax.
- **What States will already have:** existing SNAP/TANF (31 States), quarterly wage data (25), Equifax Work
  Number (25), State unemployment (23), BENDEX/SDX (22), plus newer connections to the National Student
  Clearinghouse (10), VA (11), and corrections data (10). State focus groups estimated matching resolves
  only **60–80%** of enrollees. **W-2 payroll income is largely solved. Community service, family
  caregiving, in-kind work, unpaid work, and self-employment are not.**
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
4. **Emmy / Hub data sources.** CMS's Emmy page, read 2026-10-16, says the Hub now offers federal
   education-enrollment and VA disability data for eligibility and ex parte renewals (§ 11). When each State
   connects to them is unknown: § 435.557(e)(1) has a State connect to a new source as soon as practicable, and no
   later than 12 months after it first becomes available through the Hub (§ 7.9). (Corrected 2026-10-23: said
   "National Student Clearinghouse and VA connections are described as forthcoming. Availability dates unknown.";
   L2-18, L8-17; read in docs/domain/sources/federal-register/C1-2026-11094.xml:97.)
5. **State plan / SPA templates.** CMS has published the MACPro implementation guide for the "Community Engagement
   for Certain Adults" State plan page (PDF created 2026-08-04,
   https://www.medicaid.gov/resources-for-states/downloads/macpro-ig-community-engagement-certain-adults.pdf). It
   holds the elections C.1 short-term hardship, D.2 months before application, D.4 months at renewal, E.1 to E.3 more
   frequent verification, and F.3 the "unable to verify" option at renewal. The guide is not stored in the corpus.
   (Corrected 2026-10-23: said "CMS says the election material is "currently under development.""; L2-6, L4-6,
   L6-2.)
6. **Per-State elections.** The consolidated parameter list in § 10 needs per-State values; only
   partial data exists today via KFF.
