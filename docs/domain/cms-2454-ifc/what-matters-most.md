# What Matters Most in CMS-2454-IFC
Status as of 2026-10-19: `docs/domain/community-engagement-extract.md` is the authority wherever it has rows. This
file is corrected a topic at a time and will be retired by epic 0001, and its "Authority" and "Last verified" lines
below predate that. (Added 2026-10-19; full review 2026-10-19, red team 8.)

**A prioritized, cited reference to the provisions that change outcomes for a real person.**

**Authority:** CMS-2454-IFC, **91 FR 33348** (June 3, 2026), corrected at **91 FR 39028** (June 29, 2026).
Effective **July 31, 2026**. Implements SSA § 1902(xx) as added by § 71119 of Public Law 119-21, which CMS
calls the **Working Families Tax Cut (WFTC)** legislation. Codified at **42 CFR 435.550–435.563**.

**Last verified:** 2026-08-17, against the regulatory text and preamble in
[`2026-11094.txt`](2026-11094.txt) and the raw eCFR extract in
[`../supporting-regs/42cfr-supporting-sections.txt`](../supporting-regs/42cfr-supporting-sections.txt).

> **How this file was checked.** Every `42 CFR 435.x` citation in it was extracted mechanically and looked
> up in the primary text — **72** distinct citations. 13 came back "absent" on the first pass and each was then
> read individually in the regulatory-text block; all 13 were false alarms from grep matching inline
> references but not bare paragraph labels. **Two real errors were found and fixed in the process:** the
> hardship request requirement is in the opening clause of § 435.555(d), not § 435.555(e); and the
> "44 jurisdictions" figure is primary — it is CMS's own words in the burden analysis — not the inference
> this file originally called it.
>
> Section anchors, verified: applicable individuals **91 FR 33353** · demonstrating engagement **33354** ·
> income and seasonal **33360** · mandatory exceptions **33363** · specified excluded **33364** · medically
> frail **33373** · hardship **33379** · assessing compliance **33388** · ex parte **33392** ·
> noncompliance **33410** · implementation timing **33415** · good-faith exemption **33417** ·
> burden analysis **33435** · regulatory text **33469 ff.**
> (Corrected 2026-10-23: said "regulatory text **33465 ff.**"; L8-12; read in
> docs/domain/cms-2454-ifc/2026-11094.txt:3595 and docs/domain/cms-2454-ifc/2026-11094.xml:3357 to :3400.)

---

## How to use this, and how it relates to the other domain docs

This project already has a full extract. **This document does not replace it and is not the authority.**

| Document | Role |
|---|---|
| [`rule-extract.md`](rule-extract.md) | **The authority.** Full cited extract of the IFC, section by section |
| [`../supporting-regs/README.md`](../supporting-regs/README.md) and `42cfr-supporting-sections.txt` | **The authority for § 435.603** — household income. Raw eCFR text. Cite this, never the extract's characterization of it |
| [`state-options.md`](state-options.md) | Every State election, with ranges and defaults |
| **This file** | A **priority layer.** What matters most, why it is counterintuitive, and what a builder or advocate gets wrong. Cites into the two authorities above |

Three overlapping domain docs is how this project once shipped 43 wrong citations. So: **if this file and
`rule-extract.md` disagree, `rule-extract.md` wins and this file is the bug.** For household income, the raw
§ 435.603 text wins over both.

**Source tiers are labelled throughout.** Regulatory text beats preamble beats secondary source. A claim
sourced only to preamble is marked *(preamble)*; a claim sourced outside the IFC is marked
*(outside the IFC)*.

---

## 1. The dates, and when the first check can come

(Corrected 2026-10-19: said "The dates, and why the cliff is softer than it looks"; L2-4; read in
docs/domain/sources/cms/smd-26-001.txt:318 to :326.)

| Date | What happens | Cite |
|---|---|---|
| **July 31, 2026** | IFC effective. Already in force | 91 FR 33348 |
| July–Sept 2026 | States send initial outreach notices, 4–6 months before implementation (the preamble's reading, for a State CMS has not exempted under § 435.560(a); the statute and the rule count to a day, and the sources conflict on it, as the open question "Does a State starting on January 1, 2027 send its first outreach notice by the date the statute counts back from December 31, 2026, or the one the rule counts back from January 1, 2027?" says) (Added 2026-12-21; full review 2026-12-21, red team R4-6.) | § 435.561 |
| **January 1, 2027** | **A condition of eligibility**, unless the State is granted an exemption under § 435.560. Some are earlier. Whether the condition governs a person who has not shown compliance during a hold harmless period, which CMS's letter SMD 26-006 offers States through June 30, 2027 and in which a State that elects it "may suspend denials of eligibility and disenrollments when applicable individuals do not demonstrate compliance with community engagement", is the open question "During a state's hold harmless period, which governs a person who has not shown compliance: the denial and disenrollment of 42 CFR 435.558(d)(2) and the condition of eligibility of § 435.559(a), or SMD 26-006's suspension?" in docs/domain/open-questions.md. (Added 2026-12-02; read in docs/domain/sources/cms/smd-26-006.txt:50 to :52.) | § 435.559(a), (b) |
| **January 1, 2028** | **Documentation hardening.** Outside medical frailty, which § 435.557(b)(2) excepts, when there is no reliable information available to the State or it is not reasonably compatible with what the person provided, States must require documentation whenever it is reasonably available (Corrected 2026-12-14: said "States must require documentation whenever reasonably available"; full review 2026-12-14, corpus R3-6; read in docs/domain/sources/federal-register/C1-2026-11094.xml:49 and :51.) | § 435.557(b)(2)(ii) |
| **December 31, 2028** | Last possible expiry of a good-faith-effort exemption. **Cannot be renewed beyond it** | § 435.560(c) |

(Corrected 2026-12-01: said "**States must implement.** Some are earlier"; read in
docs/domain/cms-2454-ifc/2026-11094.xml:3996 and :3997.)

### The three provisions that can push people later than January 2027

In a State that implements on January 1, 2027 and takes SMD 26-001's first path, many existing enrollees'
renewals are rescheduled promptly and initiated from January 1, 2027, in practice January 4, 2027, as the
paragraph on who is exposed in early 2027 says below. (Corrected 2026-10-18: said "The three provisions that push
most people later than January 2027"; L2-4; read in docs/domain/sources/cms/smd-26-001.txt:318 to :326 and
docs/domain/cms-2454-ifc/2026-11094.xml:3998.)

Pending applications are decided under the rules on the date they were submitted, the preamble to § 435.559(a)
says, consistent with § 435.915. An application submitted before the implementation date, with no
eligibility determination yet made, is adjudicated under the policies in place on the date it was submitted.
If applicable individuals on it are determined eligible and enrolled, the State then applies the requirement
to them as it does to enrolled beneficiaries.
(Corrected 2026-12-01: said "**Pending applications are grandfathered.** § 435.915. An application filed before
the implementation date" and "is adjudicated under the rules in effect on the filing date."; read in
docs/domain/cms-2454-ifc/2026-11094.xml:2138.)
CMS's own worked example, quoted from the preamble at **91 FR 33415–33416**:

> An application … submitted on December 15, 2026, must be adjudicated based on the eligibility rules in
> place on December 15, 2026, even if an eligibility determination is not made until January 15, 2027 …
> the State **must not** evaluate whether the individual is an applicable individual and whether the
> individual demonstrated community engagement in November 2026.

**Existing enrollees wait for their first *initiated* renewal.** § 435.559(c). For someone enrolled as of
the implementation date, the State verifies compliance at their **first renewal initiated on or after** that
date. "Initiated" comes from the preamble (91 FR 33416), which says the renewal is considered initiated when
the State *begins reviewing reliable information available to it* to complete the renewal ex parte under
§ 435.916(a)(2).
(Corrected 2026-12-01: said "is defined: the renewal is initiated"; read in
docs/domain/cms-2454-ifc/2026-11094.xml:2149 and :3998.)

CMS **considered and rejected** an end-date trigger, and said why (91 FR 33416): many States take 60–90 days
to run a renewal, so an end-date rule would have forced them to ask about community engagement **before**
their own implementation date. **Consequence:** the State verifies compliance at an applicable individual's first
renewal initiated on or after its implementation date
(enrollee-first-checked-at-first-renewal-initiated-on-or-after-start).
For an adult already in a 12-month eligibility period in the adult expansion group on January 1, 2027, whose annual
renewal has already been scheduled to occur in 2027, when that renewal is initiated turns on the State's path under SMD
26-001. On the first path, the State may move the previously-set 2027 renewal initiation date earlier, to no earlier
than January 1, 2027, and CMS says that in practice the earliest is January 4, 2027, the first business day of the year
(reschedule-2027-renewals-to-six-months); the letter's Example 2 has such a renewal initiated on January 4, 2027
(first-path-6-month-period-granted-from-date-eligibility-is-renewed). On the second path, the State keeps the
already-scheduled 2027 renewal initiation date (keep-scheduled-2027-renewals), and the letter's Example 5 has such a
renewal initiated on May 3, 2027, as was already planned
(second-path-next-renewal-scheduled-6-months-after-new-period-begins).
(Corrected 2026-12-03: said "**Consequence:** someone whose renewal is due January or February 2027 may not face
community engagement until mid-2027."; decision record 0018; read in docs/domain/sources/cms/smd-26-001.txt:258,
:303, :338 and :391, and docs/domain/cms-2454-ifc/2026-11094.xml:3998.)

**Who can be checked in early 2027.** The requirement is for applicable individuals (§ 435.559(a)) in a State
where it is in effect, that is, a State not granted an exemption under § 435.560. Among
them: new applicants, assessed on the months immediately preceding application, so December 2026 for a
January filing; in an early-implementing State, applicants who apply on or after its implementation date, and
enrollees at their first renewal initiated on or after that date (§ 435.559(b) and (c)); and, in a
State that implements on January 1, 2027, enrollees whose renewal is initiated in early 2027, under either of
SMD 26-001's paths. Under the second path that is the renewal already scheduled. Under the first path it also
takes in adults already in a 12-month eligibility period in the adult expansion group, SMD 26-001's name for
the people subject to 6-month renewals under the state plan or a demonstration, whose already-set 2027
renewals the State moves earlier. The earliest of those can begin on January 1, 2027, in practice January 4,
2027, and SMD 26-001 expects a State on that path to initiate a large volume of renewals as early as January
1, 2027.
(Corrected 2026-10-17: said "and anyone in an early-implementing State."; L2-4; read in
docs/domain/sources/cms/smd-26-001.txt:258 and :303.)
(Corrected 2026-10-19: said "**So the population actually exposed in early 2027 is narrow:**" and "anyone in an
early-implementing State,"; L2-4; read in docs/domain/sources/cms/smd-26-001.txt:318 to :326 and
docs/domain/cms-2454-ifc/2026-11094.xml:3996 and :3998.)
(Corrected 2026-10-19: said "The requirement is for applicable individuals (§ 435.559(a))."; read in
docs/domain/cms-2454-ifc/2026-11094.xml:3996, :3997 and :3998.)

### Documentation hardening is per-State, not national

Federally it is January 1, 2028 (§ 435.557(b)(2)(ii)); for medical frailty, which § 435.557(b)(2) excepts, from that
date § 435.557(f)(1)(ii) lets the State accept a statement under penalty of perjury only once during the period of
enrollment. (Corrected 2026-12-14: said "Federally it is January 1, 2028 (§ 435.557(b)(2)(ii))."; read in
docs/domain/sources/federal-register/C1-2026-11094.xml:49 and :109.) But several States require medical-frailty
documentation from January 2027. *(outside the IFC — State legislation and plan amendments; see
`rule-extract.md` § 10 and `validation-findings-2026-08.md`.)* Treat the 2028 date as a federal floor and the
per-State date as a policy-profile value.

**Even after hardening, a lack of documentation where none exists or is reasonably available cannot by itself sink a
claim.** (Corrected 2026-12-14: said "**Even after hardening, documentation that does not exist cannot sink a claim.**";
full review 2026-12-14, red team R4-1; read in docs/domain/sources/federal-register/C1-2026-11094.xml:54.) Outside
medical frailty, which § 435.557(b)(2) excepts, § 435.557(b)(2)(iii) requires the State to accept other information
where documentation is not reasonably available, and prohibits denial or termination **solely** because someone is
unable to produce documentation where none exists or is reasonably available. (Corrected 2026-12-14: said "§ 435.557
requires the State" and "because someone cannot produce a document that does not exist."; read in
docs/domain/sources/federal-register/C1-2026-11094.xml:49, :53 and :54 and
docs/domain/cms-2454-ifc/2026-11094.xml:1761.)

### Early implementers

Nebraska went live **May 1, 2026** and has already disenrolled people. Montana and Arkansas July 1, 2026 —
Arkansas a soft launch with no disenrollment before January 2027. Iowa December 1, 2026.
*(outside the IFC — State tracking. Verify before relying on it.)*

---

## 2. Who it applies to — three tiers with different legal effects

Now rows applicable-individual-defined, applicable-individual-under-the-state-plan,
specified-excluded-individual-not-subject-to-community-engagement, specified-excluded-individual-meets-one-category,
caretaker-relative-defined, dependent-child-defined, disabled-individual-defined, family-caregiver-defined,
guardian-defined, parent-defined, mandatory-exception-deemed-to-have-met-the-requirement-for-the-month,
specified-excluded-individuals-are-not-deemed-compliant in docs/domain/community-engagement-extract.md (2026-11-13).

- This is the single most important structural fact, and collapsing it into "exempt / not exempt" loses
  information that changes what a State is permitted to do.
- Specified excluded individual: § 435.556(c) **prohibits** the State from assessing compliance. The section says a
  State may not apply its paragraph (a) to a specified excluded individual, on 91 FR 33474. (Added 2026-11-13; read
  in docs/domain/cms-2454-ifc/2026-11094.xml:3802.)
- Optional short-term hardship, § 435.555: Same deeming effect, but **only if the State elected it**. The section
  says so on 91 FR 33472. (Added 2026-11-13; read in docs/domain/cms-2454-ifc/2026-11094.xml:3700.)
- Outside § 435.551 entirely, § 435.551 with § 435.119: Age 65+ is here — **not** an exclusion within it.
  § 435.119 covers individuals age 19 or older and under age 65. (Added 2026-11-13; read in
  docs/domain/sources/ecfr/2026-10-21/42-cfr-435.119.xml:6.)

> ### Watch the paragraph structure of § 435.554
>
> Now rows caretaker-relative-defined, dependent-child-defined, disabled-individual-defined,
> family-caregiver-defined, guardian-defined, parent-defined,
> specified-excluded-individual-not-subject-to-community-engagement, specified-excluded-individual-meets-one-category
> in docs/domain/community-engagement-extract.md (2026-11-13).
>
> - **(a)** holds the six supporting **definitions** — caretaker relative, dependent child, disabled
>   individual, family caregiver, guardian, parent — alphabetical and unnumbered. § 435.554(a) gives them in that
>   order, each under its term with no paragraph number, on 91 FR 33471. (Added 2026-11-13; read in
>   docs/domain/cms-2454-ifc/2026-11094.xml:3636, :3644, :3648, :3652, :3656 and :3660.)
> - Confirmed in the preamble at 91 FR 33364 ff.: *"We define the terms caretaker relative, dependent child,
>   disabled individual, family caregiver, guardian and parent at § 435.554(a)"*; former foster care
>   *"implemented at new § 435.554(c)(1)"*; American Indians at *"the new § 435.554(c)(2)"*; caregivers at
>   § 435.554(c)(3); inmates at § 435.554(c)(9). The preamble's words for (a), (c)(2) and (c)(3) are on 91 FR
>   33366, for (c)(9) on 91 FR 33378, and for former foster care it says "We implement this definition at new"
>   § 435.554(c)(1), on 91 FR 33365. (Added 2026-11-13; read in docs/domain/cms-2454-ifc/2026-11094.xml:781,
>   :771, :1276 and :760.)
> - **Citing the categories as (a)(1)–(a)(10) is wrong** and lands on unrelated provisions. This project made
>   that error in 43 places, because the numbering was inferred from an unnumbered list in a summary rather
>   than read from the rule. (Unverified 2026-11-13: no stored source holds that such a citation lands on
>   unrelated provisions, or that the project made the error in 43 places; searched docs/domain/ outside
>   sources/ for "43 places", which only this line holds.)

### The ten exclusion categories — § 435.554(c)

Now rows former-foster-care-child-excluded, former-foster-care-criteria-apply-whatever-the-age-18-date,
american-indian-excluded, indian-defined-at-447-51, urban-indian-criteria-at-447-51,
parent-guardian-caretaker-relative-or-family-caregiver-excluded, dependent-child-defined, disabled-individual-defined,
veteran-with-total-disability-rating-excluded, veteran-paid-at-total-rate-for-unemployability-excluded,
medically-frail-or-special-medical-needs-excluded, medically-frail-defined, medically-frail-impairment-phrase-vacated,
tanf-work-requirement-compliant-excluded, snap-household-member-not-exempt-from-work-requirement-excluded,
snap-exclusion-covers-general-and-time-limit-work-requirements, treatment-program-participant-excluded,
treatment-program-defined-by-food-and-nutrition-act, inmate-of-public-institution-excluded,
inmate-means-held-involuntarily-in-custody, inmate-of-a-public-institution-defined, public-institution-defined,
pregnant-or-postpartum-excluded, postpartum-period-runs-from-the-end-of-pregnancy in
docs/domain/community-engagement-extract.md (2026-11-13).

- **(c)(1) Former foster care children.** State Medicaid applications include questions on former foster care status,
  and States should use these existing data to verify it, the preamble says on 91 FR 33402, in
  state-should-verify-former-foster-care-status-from-the-applications-questions-and-need-not-reverify-before-age-26.
  (Corrected 2026-12-20: said "Frequently has no screening question at all.", marked Unverified on 2026-11-13; read in
  docs/domain/cms-2454-ifc/2026-11094.xml:1861.)
- **(c)(2) American Indians.** Now rows american-indian-excluded in docs/domain/community-engagement-extract.md
  (2026-12-20). Say once that States may not reverify the status.
- **(c)(3) Parent, guardian, caretaker relative, or family caregiver.** The largest and most misunderstood
  category. See § 3 below. (Unverified 2026-11-13: no stored source holds that it is the largest category;
  searched docs/domain/cms-2454-ifc/2026-11094.xml for "largest" and "most misunderstood", which found neither.)
- **(c)(4) Veteran with a disability rated as total.** A question asking only about a "100% rating" silently
  excludes them. The preamble's reading of veterans paid at the 100 percent rate for individual unemployability is
  on 91 FR 33372. (Added 2026-11-13; read in docs/domain/cms-2454-ifc/2026-11094.xml:991.)
- **(c)(5) Medically frail or otherwise has special medical needs.** See § 4 below.
- **(c)(6) Compliant with TANF work requirements.** States define compliance differently; CMS says States *should not
  rely on or require reporting from the individual* (91 FR 33377) (Corrected 2026-10-23: said "(91 FR 33385)"; read in
  docs/domain/cms-2454-ifc/2026-11094.xml:1236.) (Added 2026-12-20: the same paragraph says :1236 "Consistent with
  section II.I.7.f. of this IFC", and that section says :1976 "the State must seek information from the individual" when
  the State has no reliable information or it is not reasonably compatible, as 42 CFR 435.557(b)(2) says
  docs/domain/sources/federal-register/C1-2026-11094.xml:49 "the agency must seek additional information from the
  individual", in
  state-must-seek-information-from-the-person-when-tanf-or-snap-returns-nothing-or-is-not-reasonably-compatible; read
  so, line 1236 does not bar what 42 CFR 435.557(b)(2) requires (a reading); full review 2026-12-19, corpus R3-5.)
- **(c)(7) Member of a household receiving SNAP who is not exempt from a SNAP work requirement.** **Read the
  construction.**
- **(c)(9) Inmate of a public institution.** Now rows
  state-must-have-procedures-to-obtain-data-on-inmates-and-should-use-connections-built-under-the-caa-2024 in
  docs/domain/community-engagement-extract.md (2026-12-20).
- **(c)(10) Pregnant or entitled to postpartum coverage.** Most States now run **12-month** postpartum coverage
  under (e)(16), so "60 days" understates it badly. The preamble says that as of May 2026, 48 States, the District
  of Columbia and the U.S. Virgin Islands had elected 12-month extended postpartum coverage, on 91 FR 33378.
  (Added 2026-11-13; read in docs/domain/cms-2454-ifc/2026-11094.xml:1316.)

### The mandatory exceptions — § 435.553

Now rows mandatory-exception-deemed-to-have-met-the-requirement-for-the-month,
under-19-for-part-of-the-month-is-a-mandatory-exception, medicare-part-a-or-b-is-a-mandatory-exception,
mandatory-coverage-group-is-a-mandatory-exception, specified-excluded-individual-is-a-mandatory-exception,
inmate-in-the-3-months-before-the-month-is-a-mandatory-exception,
mandatory-exception-covers-a-reviewed-month-after-an-exclusion-ends, deemed-only-for-the-months-an-exception-is-met,
post-release-exception-counts-from-when-incarceration-ended, specified-excluded-individuals-are-not-deemed-compliant
in docs/domain/community-engagement-extract.md (2026-11-13).

- **(b)**: note this is **(b)**, not (a)(5). Preamble: *"New § 435.553(b) implements section 1902(xx)(3)(A)(ii) of
  the Act, which establishes an exception for incarcerated individuals"* (91 FR 33364) (Corrected 2026-11-13: said
  "(91 FR 33363)"; read in docs/domain/cms-2454-ifc/2026-11094.xml:713.)

> **§ 435.553(a)(4) is the transition protection, and it is easy to miss.** A parent whose child turns 14
> mid-period is protected for the earlier months. The State must deem a month that a mandatory exception covers, and
> a person whose facts the agency's records may not show should tell the agency. (Corrected 2026-11-14: said "Nobody
> will volunteer this on your behalf — ask for it."; full review 2026-11-14, corpus against source R3-4 and red team
> R4-4; read in docs/domain/cms-2454-ifc/2026-11094.xml:704, :706, :1329 and :3623, and
> docs/domain/sources/cms/smd-26-006.txt:26 and :27.) The
> preamble gives that parent as its example on 91 FR 33364 and 33379. (Added 2026-11-13; read in
> docs/domain/cms-2454-ifc/2026-11094.xml:711 and :1331.)

---

## 3. The caregiver cluster — six definitions, not one question

Now rows dependent-child-defined, disabled-individual-defined, ada-disability-definition,
ada-disability-any-one-or-more-prongs, parent-defined, guardian-defined, caretaker-relative-defined,
caretaker-relative-other-relationships-at-state-option, family-caregiver-defined,
parent-guardian-caretaker-relative-or-family-caregiver-excluded, family-caregiver-excluded-on-one-criterion,
family-caregiver-living-with-care-recipient, family-caregiver-relative-living-apart,
family-caregiver-unrelated-living-apart-80-hours, more-than-one-excluded-in-a-residence,
caregiving-hours-below-80-count-as-unpaid-work in docs/domain/community-engagement-extract.md (2026-10-23).

- Collapsing them into "do you care for someone?" loses qualifying people.
- The family caregiver definition builds on section 2 of the RAISE Family Caregivers Act (PL 115-119), as the
  preamble says (91 FR 33366). (Added 2026-10-23; read in docs/domain/cms-2454-ifc/2026-11094.xml:781.)

---

## 4. Medically frail: one of five groups, each as it defines itself

Now rows medically-frail-or-special-medical-needs-excluded, medically-frail-defined,
medically-frail-impairment-phrase-vacated, six-months-without-penalty-for-plaintiff-states,
medically-frail-blind-or-disabled, blind-as-defined-in-section-1614, disabled-as-defined-in-section-1614,
medically-frail-substance-use-disorder, medically-frail-disabling-mental-disorder,
medically-frail-disability-impairing-daily-living, medically-frail-serious-or-complex-condition,
state-develops-list-of-frailty-conditions, frailty-condition-list-auditable-and-consistent,
frailty-condition-list-revised-regularly, request-consideration-when-condition-not-listed,
frailty-verification-data-privacy, treatment-program-verification-data-privacy in
docs/domain/community-engagement-extract.md (2026-10-29).

(Corrected 2026-10-29: said "Medically frail — the gate is functional, not diagnostic"; decision record 0013; read in
docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:23.)

- (B), substance use disorder, applies whether or not the person is in active treatment, and covers early (< 1 yr)
  and sustained (1–5 yr) recovery. States must allow self-identification **including after a relapse**. The preamble
  says so at 91 FR 33374. (Added 2026-10-29; read in docs/domain/cms-2454-ifc/2026-11094.xml:1059, :1087 and :1090.)
- **Ask for the list, and ask how to request consideration.**
- **Do not conflate** with the Alternative Benefit Plan medically-frail definition at **42 CFR 440.315(f)**. The
  preamble compares the two at 91 FR 33372 and keeps them separate at 91 FR 33373. (Added 2026-10-29; read in
  docs/domain/cms-2454-ifc/2026-11094.xml:1012 and :1016.)

> **Contested.** *Commonwealth of Massachusetts et al. v. Oz et al.*, No. 1:26-cv-12962 (D. Mass.), filed
> June 29, 2026, 26 plaintiffs. The complaint challenged three provisions as contrary to law and seven as arbitrary
> and capricious, with a Spending Clause count. On 2026-09-01 the States narrowed it, in their motion for partial
> summary judgment, to three: the words of the medically frail definition requiring that a condition significantly
> impair a person's ability to comply, the 12-month claims window, and the 2028 limit on self-attestation.
> (Corrected 2026-10-29: said "this functional gate"; decision record 0013; read in
> docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:23.) Preliminary injunction **denied**
> without prejudice on July 29, 2026, on irreparable harm alone; summary judgment hearing reset to **October 22,
> 2026** by ECF 143, entered 2026-10-08. On 2026-10-29 the court ruled. Its order, entry 148, declared unlawful, and
> vacated and set aside under 5 U.S.C. 706(2), those words of the definition, enjoined CMS from applying them to the
> plaintiff States, Colorado among them, and barred it from penalizing those States for errors or delays in
> implementing the rule for six months. Its memorandum, entry 147, upheld the 12-month claims window and the limit
> on self-attestation, and its judgment, entry 149, dismissed the case. (Corrected 2026-10-29: said "As of
> 2026-10-16 no ruling had issued and **no injunction was in effect, so the rule was operative**, but expect
> movement."; decision record 0013; read in docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:23,
> :29 and :33, docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:15 and :285 and
> docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-149.txt:20.)
> (Corrected 2026-10-23: said "targets this functional gate and the narrowing of attestation.", "Preliminary
> injunction **denied** July 2026; summary judgment hearing **October 20, 2026**." and "**No injunction is in
> effect — the rule is operative** — but expect movement."; L1-11, L3-1, L5-15, L8-16, L3-2, L3-4.) The States
> asked for vacatur of the challenged phrases, an injunction for the 26 plaintiffs, and six months free of penalties
> for implementation errors or delays; the government asked for remand without vacatur and said vacatur would reach
> States that are not plaintiffs. (Corrected 2026-10-29: said "The States ask" and "the government asks for remand
> without vacatur and says vacatur"; decision record 0013; read in
> docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-149.txt:20.) Whether the vacatur reaches the States that
> did not sue, in CMS's practice, is an open question in docs/domain/open-questions.md. (Added 2026-10-29; decision
> record 0013; read in docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:23 and :29.) A second suit,
> *Taylor v. Kennedy, Jr.*, No. 1:26-cv-03705 (D. Md.), filed 2026-09-18 by
> 12 plaintiffs, challenges the gate, the "stable recovery" carve-out for substance use disorder, the 12-month claims
> window and the attestation limit. On 2026-10-14 (ECF 28) that court set a summary judgment schedule and declined to
> commit to a ruling before 2027-01-01. (Added 2026-10-23; L3-6, L1-12, L3-5.) On 2026-10-23, CourtListener's RECAP copy
> of the Massachusetts docket page, read at about 00:37 UTC, and RECAP's search index, queried then and at about 03:09
> UTC, showed no entry after 144, a notice of appearance filed 2026-10-21, and no entry recording the October 22 hearing
> as held, no order on the motions and no termination. RECAP updates a docket only when one of its users downloads it
> from PACER, so it can lag, and PACER was not checked. (Added 2026-10-23; decision record 0006.) *(outside the IFC.)*

---

## 5. How the requirement is satisfied — seven pathways, § 435.552(a)

Now rows one-or-more-ways-meets-the-requirement-for-a-month, state-must-offer-every-way-to-meet-the-requirement,
work-at-least-80-hours, community-service-at-least-80-hours, work-program-at-least-80-hours,
educational-program-at-least-half-time, combination-of-activities-at-least-80-hours,
no-combining-school-hours-when-at-least-half-time in docs/domain/community-engagement-extract.md (2026-12-01).

| # | Pathway | Threshold | Cite |
|---|---|---|---|
| 6 | Monthly income | ≥ federal minimum wage × 80 | § 435.552(a)(6), (f) |
| 7 | Seasonal worker average monthly income over the preceding 6 months | ≥ federal minimum wage × 80 | § 435.552(a)(7), (g) |

The regulation gives both at 91 FR 33470. (Added 2026-12-01; read in docs/domain/cms-2454-ifc/2026-11094.xml:3530 and
:3531.)

### Work is far broader than a paycheck — § 435.552(b)

Now rows work-for-money, work-for-goods-or-services, unpaid-work-other-than-community-service,
self-employment-and-independent-contracting-are-work, unpaid-internships-and-job-trial-periods-are-work,
caregiving-hours-below-80-count-as-unpaid-work in docs/domain/community-engagement-extract.md (2026-12-01).

Three components, in any combination. The preamble says work includes the three "and any combination of the three" at
91 FR 33398. (Added 2026-12-01; read in docs/domain/cms-2454-ifc/2026-11094.xml:1810.)

In-kind compensation such as reduced rent for a property manager. The preamble gives the example of a property manager
or building superintendent paid in free or reduced rent at 91 FR 33355. (Added 2026-12-01; read in
docs/domain/cms-2454-ifc/2026-11094.xml:440.)

### Community service has a record schema — § 435.552(b)

Now rows community-service-defined, community-service-organizations-include-501c3-and-others,
community-service-organization-oversees-no-partisan-purpose,
community-service-organization-tracks-type-dates-hours-and-contact, community-service-only-through-an-organization,
state-decides-which-activities-are-community-service, state-may-not-limit-community-service-to-501c3-organizations,
court-ordered-or-other-mandated-service-counts in docs/domain/community-engagement-extract.md (2026-12-01).

**That is the capture schema.** Now rows
state-must-have-procedures-to-verify-community-service-hours-in-an-auditable-manner,
information-supporting-community-service-hours-may-include-program-dates-hours-organization-and-contact in
docs/domain/community-engagement-extract.md (2026-12-20).

### Work program is one of five kinds — § 435.552(b)

(Corrected 2026-12-01: said "Work program is a closed list of five"; read in
docs/domain/cms-2454-ifc/2026-11094.xml:3564 and :3572.)

Now rows work-program-wioa-title-i, work-program-trade-act-section-236, work-program-state-employment-and-training,
work-program-for-veterans-dol-or-va, work-program-workforce-partnership, workforce-partnership-defined,
workforce-partnership-certification, provider-run-programs-and-medicaid-supported-employment-are-not-work-programs,
unemployment-insurance-job-search-counts-when-consistent-with-a-work-program in
docs/domain/community-engagement-extract.md (2026-12-01).

Health-provider-operated programs and Medicaid § 1915(c)/(i) supported employment are exactly the programs a Medicaid
beneficiary is most likely to already be in. (Unverified 2026-12-01: no stored source holds this; searched
docs/domain/cms-2454-ifc/2026-11094.xml for "supported employment", "1915(c)" and "health providers".)

### Education: half-time is a cliff, not a slope — § 435.552(a)(4), (c), (d)

Now rows educational-program-at-least-half-time, no-combining-school-hours-when-at-least-half-time,
school-hours-combined-only-when-less-than-half-time, school-determines-enrollment-status,
enrollment-begins-first-day-of-term, enrollment-continues-through-vacation-and-recess,
enrollment-ends-at-end-of-month-of-leaving, less-than-half-time-credit-hour-times-3-a-week,
weekly-education-hours-times-weeks-in-a-month, six-credit-hours-less-than-half-time-count-as-77-point-94-hours,
non-credit-hour-programs-count-class-and-activity-hours, educational-program-institution-of-higher-education,
educational-program-career-and-technical-education, educational-program-high-school,
educational-program-state-approved-high-school-equivalency, self-study-outside-a-state-approved-program-does-not-count
in docs/domain/community-engagement-extract.md (2026-12-01).

Credit-hour conversion for less-than-half-time, § 435.552(d)(1), uses the Carnegie Unit. 1 credit = 12.99 hrs · 3
credits = 38.97 hrs, each the credit hours times 3 times 4.33. The preamble names the Carnegie Unit and gives 12.99 at
91 FR 33358. (Added 2026-12-01; read in docs/domain/cms-2454-ifc/2026-11094.xml:533.)

State-approved high school equivalency (GED) programs count as educational programs, for an applicable individual who
has not received a high school diploma. The preamble gives "a GED program offered at a community college" as an
example of a State-approved program at 91 FR 33357. (Added 2026-12-01; read in
docs/domain/cms-2454-ifc/2026-11094.xml:3554 and :510.)

### Combination, and the income-to-hours proxy — § 435.552(e)

Now rows work-service-and-program-hours-determined-separately, hours-added-together-for-the-total,
school-hours-combined-only-when-less-than-half-time, income-below-threshold-may-be-counted-as-work-hours,
income-as-work-hours-is-income-divided-by-federal-minimum-wage,
income-credited-as-work-hours-combined-with-other-activities,
income-as-hours-only-below-threshold-without-information-on-hours in docs/domain/community-engagement-extract.md
(2026-12-08).

§ 435.552(e)(2)(i) requires the State to use a **reasonable method to allocate work hours between members of the
household**, so any figure you compute for one person is an **upper bound**. Say "up to", never "about". (Added
2026-12-08: an inference from the allocation the paragraph requires, which no row states; read in
docs/domain/cms-2454-ifc/2026-11094.xml:3603.)

---

## 6. Income is MAGI-based *household* income — the most misunderstood provision

Now rows monthly-income-determined-from-magi-based-household-income,
magi-based-income-calculated-by-36b-modified-adjusted-gross-income-methods,
modified-adjusted-gross-income-is-adjusted-gross-income-increased-by-three-amounts in
docs/domain/community-engagement-extract.md (2026-12-13).

> **Cite the raw text for anything in this section:**
> [`../supporting-regs/42cfr-supporting-sections.txt`](../supporting-regs/42cfr-supporting-sections.txt).
> The IFC's *characterization* of § 435.603 is not § 435.603, and this project has shipped three separate
> errors in this area, all in the direction unfavourable to the person.

### What that means concretely

Now rows monthly-income-counts-earned-and-countable-unearned-income, monthly-income-not-only-earned-income,
gross-income-is-all-income-from-whatever-source-derived, unemployment-compensation-is-in-gross-income,
modified-adjusted-gross-income-is-adjusted-gross-income-increased-by-three-amounts,
social-security-benefit-is-title-ii-monthly-benefit-or-tier-1-railroad-retirement-benefit,
lump-sum-counted-as-income-only-in-month-received, education-scholarships-awards-and-fellowships-excluded-from-income,
alaska-native-corporation-and-settlement-trust-distributions-excluded,
federally-restricted-trust-property-distributions-excluded,
payments-from-rights-in-trust-or-former-reservation-lands-excluded,
payments-from-off-reservation-hunting-fishing-gathering-rights-excluded,
natural-resource-property-distributions-on-or-near-reservation-excluded,
natural-resource-property-distributions-from-protected-rights-excluded,
payments-for-culturally-significant-items-or-subsistence-rights-excluded,
bureau-of-indian-affairs-student-financial-assistance-excluded in docs/domain/community-engagement-extract.md
(2026-12-13).

**Counts:** tips, in "Wages, tips, commissions". (Added 2026-12-13: 26 CFR 1.61-2(a)(1) names tips among the
compensation that is income to the recipients unless excluded by law, tips-are-income-to-the-recipient; read in
docs/domain/sources/ecfr/2026-12-10/26-cfr-1.61-2.xml:4.)

**Does not count:**

- **SSI** — Title XVI, not a Title II Social Security benefit, never in gross income. § 435.603(j)(1) puts
  SSI recipients outside MAGI methods entirely (Added 2026-12-13: CMS's guidance on MAGI lists SSI as not taxable,
  cms-lists-ssi-workers-compensation-and-child-support-as-income-excluded-from-magi; that it is paid under title XVI is
  an inference in social-security-benefit-is-title-ii-monthly-benefit-or-tier-1-railroad-retirement-benefit; they answer
  the question "Does supplemental security income count in the MAGI-based income tested for community engagement?".
  § 435.603(j)(1) is on the Medicaid eligibility of individuals whose eligibility does not require a determination of
  income, such as SSI recipients eligible under § 435.120, and does not say whether SSI counts in another person's
  household income; no row covers § 435.603(j); read in docs/domain/sources/cms/faq-92581-2026-12-13.html:1866,
  docs/domain/open-questions.md:2801 and docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:57 and :58.) (Corrected
  2026-12-14: said ":2242"; full review 2026-12-14, red team R4-7.)
- **Child support received** (Added 2026-12-13: CMS's guidance on MAGI says child support is not counted as income under
  MAGI-based methodologies, cms-lists-ssi-workers-compensation-and-child-support-as-income-excluded-from-magi, answering
  the question "Does child support received count in the MAGI-based income tested for community engagement?"; read in
  docs/domain/sources/cms/faq-93156-2026-12-13.html:1866 and docs/domain/open-questions.md:2816.) (Corrected 2026-12-14:
  said ":2257"; full review 2026-12-14, red team R4-7.)
- **Gifts and loans**, generally — but see the narrow election below
  (Added 2026-12-13: gifts-and-inheritances-not-in-gross-income-but-income-from-them-is and
  employer-transfers-to-employee-not-excluded-as-gifts, on 26 U.S.C. 102, and the election,
  cash-support-from-claiming-taxpayer-in-household-income-at-state-option; read in
  docs/domain/sources/govinfo/26-usc-102-2024-edition-2026-12-13.html:20 to :24 and :29 and
  docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:18.) (Unverified 2026-12-13: for loans; a search of the stored
  Code sections, 26 CFR 1.61-2 and 42 CFR 435.603 for "loan" finds only other matters.)

### The household is a tax household, and it is not everyone in the house

Now rows household-income-is-sum-of-magi-based-income-of-household-members,
child-income-not-in-household-income-when-not-required-to-file,
tax-dependent-income-not-in-taxpayer-household-income-when-not-required-to-file,
cash-support-from-claiming-taxpayer-in-household-income-at-state-option,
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
monthly-income-counts-income-of-everyone-in-the-household, monthly-income-taken-for-each-month-of-the-review-period
in docs/domain/community-engagement-extract.md (2026-12-13).

**The test is the filing threshold, not age.** A 16-year-old earning above it **is** counted; a 30-year-old dependent
below it is not. (Added 2026-12-13: the examples apply § 435.603(d)(2)(i) to an individual in the household of their
parent, and no row states them; which test and which amounts decide whether a person is required to file for a
taxable year beginning in 2026 is the open question "Which test and which amounts decide whether a person is required
to file a tax return under 26 U.S.C. 6012(a)(1) for a taxable year beginning in 2026, as 42 CFR 435.603(d)(2) uses
it?" in docs/domain/open-questions.md; read in docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:16 and
docs/domain/open-questions.md:2695.) (Corrected 2026-12-14: said ":2150"; full review 2026-12-14, red team R4-7.)

**§ 435.603(f)** composition follows **tax filing relationships**, and who lives with the individual where (f)(3) and
(f)(4) ask it, and is **asymmetric and per-person** — there is no single "the household", only *the applicant's*
household. Two adults in one dwelling can have different MAGI households.
(Corrected 2026-12-13: said "composition follows **tax filing relationships**, not residence, and is"; read in
docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:41 and :48.) (Added 2026-12-13: "asymmetric and
per-person" is an inference from § 435.603(f) that no row states; read in
docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:34 to :49.)

### Two consequences

Now rows married-couple-living-together-each-in-other-spouses-household,
household-income-is-sum-of-magi-based-income-of-household-members,
monthly-income-determined-from-magi-based-household-income in docs/domain/community-engagement-extract.md (2026-12-13).

**And the message is two-sided.** More household income helps this pathway. Separately, enough household
income ends eligibility for the adult group entirely — 133% FPL plus the 5 percentage point disregard at
§ 435.603(d)(4). That is a **different** question that points at Marketplace coverage and premium tax
credits, not a community-engagement failure. Never imply a spouse's income is disqualifying.
(Added 2026-12-13: the 133 percent is § 435.119's, for the adult group, and the 5 percentage points are
five-percentage-points-of-fpl-subtracted-for-highest-income-standard-group, which § 435.603(d)(4) subtracts only to
determine eligibility under the eligibility group with the highest income standard using MAGI-based methodologies,
and not for a particular eligibility group; whether they apply to the monthly income tested for community engagement
is the open question "Does the subtraction of 5 percentage points of the federal poverty level in 42 CFR 435.603(d)(4)
apply to the monthly income tested for community engagement?" in docs/domain/open-questions.md; read in
docs/domain/sources/ecfr/2026-10-21/42-cfr-435.119.xml:10, docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:19 and
docs/domain/open-questions.md:2656.) (Corrected 2026-12-14: said ":2119"; full review 2026-12-14, red team R4-7.)

### The threshold

Now rows monthly-income-at-least-federal-minimum-wage-times-80-hours, federal-minimum-wage-7-25-an-hour,
applicable-minimum-wage-is-federal-rate-in-effect-when-applied, no-tipped-wage-for-the-income-threshold,
no-youth-introductory-wage-for-the-income-threshold, no-state-minimum-wage-for-the-income-threshold in
docs/domain/community-engagement-extract.md (2026-12-13).

### Seasonal workers — § 435.552(g)

Now rows seasonal-worker-average-income-at-least-federal-minimum-wage-times-80-hours, seasonal-worker-defined,
seasonal-basis-defined, seasonal-average-income-determined-from-magi-based-household-income,
budget-period-may-include-reasonably-predictable-future-income,
reasonably-predictable-changes-option-for-monthly-income,
predictable-changes-method-must-be-used-for-monthly-income-where-elected,
prorated-income-is-the-monthly-income-for-seasonal-workers-where-elected,
predictable-changes-method-used-the-same-way-for-eligibility-and-compliance,
seasonal-average-is-the-6-months-before-the-month-assessed, seasonal-average-at-renewal-taken-for-each-month-assessed
in docs/domain/community-engagement-extract.md (2026-12-13).

> **The IFC provides no verification rule for seasonal-worker status anywhere.** An earlier version of this project's
> own steering called it "an objective legal test… not self-declaration", which was **unsupported** and restrictive
> against the person. (Added 2026-12-13: no row covers the first sentence yet; the rows on verification are increments
> 2.6a's and 2.6b's.) (Added 2026-12-14: the preamble on verifying each activity, its section II.I.6, is increment
> 2.6c's, not 2.6a's; decision record 0025.) (Added 2026-12-15: II.I.6 is increment 2.6d's; decision record 0027.)
> (Added 2026-12-20: no row of the topic on how each activity and exclusion is verified gives one, as
> docs/domain/cms-2454-ifc/rule-extract.md section 2.7 sets out, naming the rows read.)

1. **State elects a "reasonably predictable changes" methodology** (§ 435.603(h)(3)). The path goes unmentioned almost
   everywhere. (Unverified 2026-12-08: no stored source holds this; no source was searched for how often the path is
   mentioned.) (Corrected 2026-12-08: said "This is the more favourable path and goes unmentioned almost
   everywhere."; read in docs/domain/cms-2454-ifc/2026-11094.xml:692, :693 and :697.)

---

## 7. Which months get assessed — § 435.556

Now rows specified-excluded-individuals-are-not-deemed-compliant,
assessment-not-applied-to-specified-excluded-individuals,
applicant-shows-one-to-three-consecutive-months-before-application, applicant-must-show-every-month-the-state-elects,
enrollee-shows-one-or-more-months-whether-or-not-consecutive,
enrollee-review-period-at-renewal-without-more-frequent-checks, state-may-check-more-often-than-each-renewal,
enrollee-review-period-with-more-frequent-checks, review-period-runs-between-verifications-including-renewal,
review-period-on-becoming-applicable-after-change-in-circumstances,
change-review-period-counts-the-lesser-number-of-months, no-more-months-than-the-review-period,
renewal-initiated-when-ex-parte-review-begins, enrollee-meets-it-in-any-months-of-the-review-period,
state-may-not-require-consecutive-or-specific-months in docs/domain/community-engagement-extract.md (2026-12-03).
Which months of the review period a State assesses when it starts a renewal before the date it is due is the open
question "When a State starts a renewal before the date it is due, which months of the review period does it
assess?" in docs/domain/open-questions.md. (Added 2026-12-02; full review 2026-12-01, corpus R3-1; read in
docs/domain/cms-2454-ifc/2026-11094.xml:3798, :2149 and :1680, and
docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15450 to :15453.)
Whether the review period after a change in circumstances ends before the month the person becomes an applicable
individual, as 42 CFR 435.556(a)(2)(iii) has it, or before the month they enroll in the new group, as the preamble has
it, is the open question "Does the review period after a change in circumstances end before the month the person becomes
an applicable individual or before the month they enroll in the new group?" in docs/domain/open-questions.md. (Added
2026-12-02; full review 2026-12-01, corpus R3-1; read in docs/domain/cms-2454-ifc/2026-11094.xml:1699 and :3800.)

---

## 8. Verification: ex parte first, which CMS estimates covers about 56 percent of people due for renewal

(Corrected 2026-10-23: the heading said "Verification — ex parte first, and it covers most people"; L8-9; read in
docs/domain/cms-2454-ifc/2026-11094.xml:2592 to :2594.)

Now rows reliable-information-available-to-the-state-defined,
state-must-verify-from-reliable-information-before-asking-the-person,
reliable-information-includes-claims-adjudicated-in-preceding-12-months,
reliable-information-includes-encounter-data-for-preceding-12-months,
state-must-use-existing-sources-and-other-agencies-data-such-as-snap-tanf-jail-and-school,
burden-estimate-56-percent-due-for-renewal-verified-ex-parte-and-8-8-million-provide-information in
docs/domain/community-engagement-extract.md (2026-12-14).

Cite the pair — the June 29, 2026 correction notice (91 FR 39028) republished §§ 435.557 and 435.558 in full, and
(a) and (b) of § 435.557 read word for word as printed June 3. (Corrected 2026-10-17: said "republished § 435.557
and shifted paragraph designations inside it"; L1-5.)

They are defined by what payroll data misses: unpaid and in-kind work, family caregiving, community service, unmatched
gig income, less-than-half-time school. (Added 2026-12-14: "they" are the 8.8 million of
burden-estimate-56-percent-due-for-renewal-verified-ex-parte-and-8-8-million-provide-information, which does not say
what defines them; the preamble on verifying each activity, its section II.I.6, is increment 2.6c's, and this claim
waits for its rows; decision record 0025.) (Added 2026-12-15: II.I.6 is increment 2.6d's; decision record 0027.) (Added
2026-12-20: state-must-try-income-data-sources-for-work-hours-before-asking-the-person,
state-must-try-reliable-information-for-caregiving-hours-then-seek-them-from-the-person,
state-must-have-procedures-to-verify-community-service-hours-in-an-auditable-manner and
state-must-seek-credit-or-instruction-hours-from-a-student-enrolled-less-than-half-time-when-no-data-source-has-them say
the State's data may not show some work, caregiving, community service or school hours; none says what defines the 8.8
million, so it stays a reading; read in docs/domain/cms-2454-ifc/2026-11094.xml:1812, :1823, :1827 and :1835.) **State
focus groups estimated matching resolves only 60–80% of enrollees.** (Unverified 2026-12-14: no stored source holds
this; searched docs/domain/cms-2454-ifc/2026-11094.xml, docs/domain/sources/federal-register/C1-2026-11094.xml and
docs/domain/sources/cms/ce-requirement-ifc-deck-2026-07-27.txt for "focus group", "60 to 80", "60-80" (with a hyphen and
with an en dash) and "80 percent".)

**A corollary worth quoting:** Now rows
state-must-add-each-activitys-verified-hours-and-not-ask-when-reliable-information-already-shows-enough in
docs/domain/community-engagement-extract.md (2026-12-20).

### Documentation posture

Now rows before-2028-state-may-require-documentation-or-accept-other-information,
through-2027-state-may-require-documentation-or-accept-other-information-even-if-reasonably-available,
from-2028-state-must-require-documentation-whenever-reasonably-available,
state-must-accept-other-information-when-no-documentation-is-reasonably-available,
no-denial-solely-for-lack-of-documentation-where-none-exists-or-is-reasonably-available,
documentation-generally-reasonably-available-such-as-paystubs,
from-2028-documentation-generally-required-unless-none-exists-or-is-reasonably-available,
state-must-accept-information-from-the-individuals-and-by-the-modalities-of-the-application,
who-may-submit-information-and-how, frailty-verified-first-from-reliable-information,
frailty-documentation-or-sworn-statement-before-2028, one-sworn-statement-per-period-of-enrollment-from-2028,
frailty-reverified-at-least-every-12-months in docs/domain/community-engagement-extract.md (2026-12-14).

**Reasonable modifications.** Now rows
state-must-provide-reasonable-modifications-where-necessary-to-avoid-discrimination-on-the-basis-of-disability in
docs/domain/community-engagement-extract.md (2026-12-20).

---

## 9. If the State cannot verify — § 435.558

Now rows notice-response-period, showing-of-compliance-or-exception, showing-requirement-does-not-apply,
coverage-continues-during-noncompliance, renewal-notice-with-renewal-form, notice-sent-with-renewal-form,
renewal-notice-after-renewal-form-period, notice-sent-after-renewal-form-period,
renewal-form-and-notice-give-two-periods, no-noncompliance-notice-when-other-factors-unanswered,
notice-says-how-to-show-compliance,
notice-says-how-to-show-not-applicable, notice-states-the-deadline, notice-says-how-to-submit,
notice-says-consequences-including-premium-tax-credit, notice-says-how-to-reapply,
notice-gives-hardship-information-where-elected, notice-follows-section-435-905b,
electronic-notice-follows-section-435-918b, notice-presumed-received-after-5-days,
consider-all-other-bases-before-denial, deny-application-with-notice-and-hearing-rights,
disenroll-with-advance-notice-and-hearing-rights, no-restriction-on-reapplying, reconsideration-after-disenrollment,
advance-notice-at-least-10-days, hearing-required-on-request, must-reinstate-after-action-without-advance-notice in
docs/domain/community-engagement-extract.md (2026-10-17).

**The clock.** The 30 days begin on the date of receipt, which is presumed 5 days after the date on the notice unless
the person shows that they did not receive the notice within those 5 days, so they end about 34 or 35 days after the
date on the notice, depending on how the 30
days are counted, which is an open question in docs/domain/open-questions.md. The deadline printed on the letter is
the one to meet. (Corrected 2026-10-19: said "The timing is more generous than it first appears." and "presumed 5
days after the date on the notice, **so roughly 35 days from the notice date**."; full review 2026-10-19, cold
reader b2; read in docs/domain/sources/federal-register/C1-2026-11094.xml:136 and :174.) CMS names
hospitalization, mail on hold, and being away from home as examples of a notice not received within the 5 days, and
calls the 5 days consistent with § 431.232(b), for an adverse local evidentiary hearing decision, as well as
§ 431.231(c)(2) (preamble, 91 FR 33413).

**A 90-day reconsideration period, without a new application.** § 435.558(f) is consistent with
§ 435.916(a)(3)(iii), which gives 90 days after termination, or a longer period elected by the State, without
requiring a new application (91 FR 33481, in the June 3 printing's reprint of § 435.916). For MAGI enrollees
disenrolled for failure to submit, information returned during the reconsideration period is **treated as an
application**, and the return date is the application date. Optional for non-MAGI enrollees (preamble,
91 FR 33414), so the 90 days is a **MAGI floor, not universal**.

---

## 10. Optional short-term hardship — § 435.555

Now rows state-may-elect-the-short-term-hardship-exception, electing-state-offers-every-hardship-event,
hardship-exception-not-applied-to-specified-excluded-individuals,
hospital-nursing-facility-icf-or-psychiatric-stay-is-a-hardship-event,
declared-emergency-or-disaster-in-the-county-is-a-hardship-event, high-unemployment-county-is-a-hardship-event,
travel-for-medical-care-is-a-hardship-event, hardship-event-for-part-of-a-month-subject-to-request,
no-request-needed-for-county-hardship-events, county-hardship-exception-applied-automatically,
notice-that-the-state-offers-a-hardship-exception, notice-of-the-hardship-determination-and-end-date,
hardship-dependent-minor-child-living-with-the-individual, hardship-dependent-tax-dependent,
hardship-dependent-person-the-individual-is-guardian-for, individual-not-traveling-with-dependent-shows-leave-taken
in docs/domain/community-engagement-extract.md (2026-11-14).

---

## 11. Scope, and hard limits on States

**Who must implement.** § 435.550: these sections apply to the **50 States and the District of Columbia**.
**"These sections do not apply to the territories."** So Puerto Rico, Guam, the U.S. Virgin Islands, American
Samoa, and the Northern Mariana Islands are out entirely.

**44 jurisdictions have a population subject to the requirement.** The figure is CMS's own, in the IFC's
burden analysis: *"all **44 jurisdictions** subject to the community engagement requirement"* — so it is
primary, not inferred. That is **43 States + DC**, including three non-expansion States — **Georgia,
Tennessee, Wisconsin** — plus § 1115 populations inside Hawaii, Massachusetts, New York, Oregon, and Utah.
*(the composition of the 44 — which seven States are out, which five have § 1115 populations — is secondary;
the count is not.)*

Note the two figures are answering different questions and both are correct: § 435.550's "50 States and the
District of Columbia" is about the rule's **reach**; 44 is about which jurisdictions have an **affected
population**.

**The adult group is not "childless adults."** § 435.551 defines applicable individuals by reference to
**§ 435.119** — the ACA expansion group, adults **19–64** at or below 133% FPL not described in a mandatory
group. **It includes parents** whose income exceeds the § 435.110 threshold. A parent whose youngest child is
**14 or older** is an applicable individual unless another exclusion applies. § 435.554(c)(3) reaches the parent of a
dependent child, 13 or under, and the parent of a disabled individual of any age, so a parent who gives some level of
care to a child of 14 or older who is a disabled individual, as § 435.554(a) defines one, is a specified excluded
individual. (Corrected 2026-10-23: said "is
an applicable individual, because § 435.554(c)(3) reaches only caregivers of a child 13 or under."; read in
docs/domain/cms-2454-ifc/2026-11094.xml:3645, :3649, :3661 and :3670, and :905 for no age limit.)

**Hard limits:**

- **§ 435.563: CMS will not approve any § 1115 waiver** of the community engagement provisions, in whole or
  in part. **There is no waiver path.**
- **§ 438.58(b):** a State may not use an MCO, PIHP, PAHP, or other contractor to determine compliance unless the
  entity is not, and has no direct or indirect financial relationship with, an MCO, PIHP, or PAHP that is responsible
  for providing or arranging for covered services for individuals enrolled with it under its contract with the State.
  (Corrected 2026-12-19: said "a State may not use an MCO or contractor to determine compliance unless that entity has
  no financial relationship with an MCO serving its enrollees."; read in docs/domain/cms-2454-ifc/2026-11094.xml:4339.)
- **§ 435.562:** States must report population counts of individuals subject to the requirement **and their
  manner of compliance**.
- **§ 435.560:** the good-faith-effort exemption expires **no later than December 31, 2028 and may not be
  renewed** beyond that date.

---

## 12. The things most often gotten wrong

Now rows monthly-income-not-only-earned-income, gross-income-is-all-income-from-whatever-source-derived,
modified-adjusted-gross-income-is-adjusted-gross-income-increased-by-three-amounts,
unemployment-compensation-is-in-gross-income,
social-security-benefit-is-title-ii-monthly-benefit-or-tier-1-railroad-retirement-benefit,
child-income-not-in-household-income-when-not-required-to-file,
tax-dependent-income-not-in-taxpayer-household-income-when-not-required-to-file,
monthly-income-counts-income-of-everyone-in-the-household,
cash-support-from-claiming-taxpayer-in-household-income-at-state-option,
specified-excluded-individual-meets-one-category, inmate-in-the-3-months-before-the-month-is-a-mandatory-exception,
work-for-money, work-for-goods-or-services, unpaid-work-other-than-community-service,
unpaid-internships-and-job-trial-periods-are-work, combination-of-activities-at-least-80-hours,
combination-of-activities-defined, hours-added-together-for-the-total, educational-program-at-least-half-time,
no-combining-school-hours-when-at-least-half-time, school-hours-combined-only-when-less-than-half-time,
school-determines-enrollment-status, six-semester-hours-can-be-half-time-if-the-institution-says-so,
six-credit-hours-less-than-half-time-count-as-77-point-94-hours,
community-service-organizations-include-501c3-and-others, state-may-not-limit-community-service-to-501c3-organizations,
community-service-defined, court-ordered-or-other-mandated-service-counts, work-program-wioa-title-i,
work-program-trade-act-section-236, work-program-state-employment-and-training, work-program-for-veterans-dol-or-va,
work-program-workforce-partnership, provider-run-programs-and-medicaid-supported-employment-are-not-work-programs,
snap-household-member-not-exempt-from-work-requirement-excluded,
veteran-paid-at-total-rate-for-unemployability-excluded, state-develops-list-of-frailty-conditions,
request-consideration-when-condition-not-listed, postpartum-period-runs-from-the-end-of-pregnancy,
postpartum-move-to-adult-group-notice-before-effective-date-then-6-months, applicable-individual-under-the-state-plan,
under-19-for-part-of-the-month-is-a-mandatory-exception, income-below-threshold-may-be-counted-as-work-hours,
income-as-work-hours-is-income-divided-by-federal-minimum-wage,
income-credited-as-work-hours-combined-with-other-activities, seasonal-worker-defined, seasonal-basis-defined,
seasonal-worker-average-income-at-least-federal-minimum-wage-times-80-hours,
seasonal-average-is-the-6-months-before-the-month-assessed, seasonal-average-at-renewal-taken-for-each-month-assessed,
enrollee-shows-one-or-more-months-whether-or-not-consecutive, state-may-not-require-consecutive-or-specific-months,
notice-response-period, coverage-continues-during-noncompliance, no-waiver-of-community-engagement in
docs/domain/community-engagement-extract.md (2026-12-13).

Every one of these errors has been gotten wrong in this project's own documents or code at least once.

The correction of the error "SSDI, unemployment, investment, and rental income don't count" says **SSI** and **child
support** are excluded. (Corrected 2026-12-13: said "**SSI** and **child support** are the ones excluded"; read in
docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:22 and :23, where (e)(2) and (e)(3) exclude other income.) (Added
2026-12-13: CMS's guidance on MAGI lists supplemental security income and child support among common types of income
that are not taxable, and so excluded from MAGI,
cms-lists-ssi-workers-compensation-and-child-support-as-income-excluded-from-magi, which answers the questions "Does
supplemental security income count in the MAGI-based income tested for community engagement?" and "Does child support
received count in the MAGI-based income tested for community engagement?" in docs/domain/open-questions.md; read in
docs/domain/sources/cms/faq-92581-2026-12-13.html:1866 and docs/domain/open-questions.md:2801 and :2816.) (Corrected
2026-12-14: said ":2242" and ":2257"; full review 2026-12-14, red team R4-7.)

The correction of the error "Seasonal work means ≤ 6 months a year" says there is no verification rule. (Added
2026-12-13: no row covers this yet; the rows on verification are increments 2.6a's and 2.6b's.) (Added 2026-12-14:
the preamble on verifying each activity, its section II.I.6, is increment 2.6c's, not 2.6a's; decision record 0025.)
(Added 2026-12-15: section II.I.6 is increment 2.6d's, not 2.6c's; decision record 0027.)
(Added 2026-12-20: the rows of the topic on how each activity and exclusion is verified give none for seasonal status
either, as docs/domain/cms-2454-ifc/rule-extract.md section 2.7 sets out, and the correction stays;
state-should-verify-monthly-income-with-the-data-sources-it-uses-for-financial-eligibility gives the data sources for
the income routes; read in docs/domain/cms-2454-ifc/2026-11094.xml:1848.)

---

## 13. Known uncertainty — flagged rather than resolved

**Renewal frequency conflicts with itself.** The IFC revises § 435.916 to say MAGI renewals happen every 12
months and no more often. Its own preamble says the adult group is subject to **6-month** renewals from
January 1, 2027 under SSA § 1902(e)(14)(L), which § 71107 of PL 119-21 adds and **this rule does not implement**.
(Corrected 2026-10-23: said "— a **different section of PL 119-21 that this rule does not implement**,"; L3-9; read
in docs/domain/hr1/119hr1enr-title7-part3.md:233 to :244.) The 6-month renewals do **not** apply to the American
Indians and Alaska Natives described in SSA 1902(xx)(9)(A)(ii)(II), or to people described in the adult group in a
State that covers them only through a partial expansion under a § 1115 demonstration. People described in the adult
group who are covered under a waiver, a § 1115 demonstration included, that gives coverage equivalent to minimum
essential coverage to everyone in the group do get 6-month renewals. (Corrected 2026-10-23: said "and which does
**not** apply to American Indians or most § 1115 enrollees."; L2-3; read in
docs/domain/sources/cms/smd-26-001.txt:23 to :26, :118 to :122 and :133 to :146.) Which of the
regulation's 12 months and the statute's 6 governs is the open question "For the adult expansion group from 2027,
which governs how often eligibility is renewed: the regulation's 12 months or the statute's 6?" in
docs/domain/open-questions.md. (Corrected 2026-12-03: said "Treat 6 months as operative for
the adult group."; full review 2026-12-02, R6-3; decision record 0018; read in
docs/domain/cms-2454-ifc/2026-11094.xml:4237 and docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:14712 and
:14713.) CMS's guidance on it is SMD 26-001, sent to State Medicaid Directors on March 6, 2026. As of
2026-10-16 the Federal Register's only CMS documents matching § 435.916 or § 1902(e)(14)(L) since July 4, 2025 were
the interim final rule and its correction, so no rulemaking reconciling § 435.916 has issued. (Corrected 2026-10-23:
said "flag it as sourced elsewhere, and watch for the reconciling rulemaking."; L2-2, L3-10; read in
docs/domain/sources/cms/smd-26-001.txt:6 to :11.)
SMD 26-001 gives a State two paths for individuals already enrolled in a 12-month eligibility period in the adult
expansion group on January 1, 2027, whose annual renewals have already been scheduled to occur in 2027. On the first,
the State moves already-set 2027 renewal initiation dates earlier, to no earlier than January 1, 2027, in practice
January 4, 2027, and grants 6 months at that renewal, if the individual is still eligible in the adult expansion group.
On the second, it keeps the already-set dates and grants 6 months at the first renewal initiated in 2027, if
applicable. (Corrected 2026-12-03: said "SMD 26-001 gives a State two paths for adults already enrolled on January 1,
2027.", "and grants 6 months at that renewal." and "grants 6 months at the first renewal initiated in 2027."; read in
docs/domain/sources/cms/smd-26-001.txt:258 and :259, :297, :307 and :308.) A person's next renewal date turns on the
State's path. CMS treats shortening an eligibility period, and moving someone at renewal from a group with a 12-month
period to one with 6 months, as an action under 42 CFR 431.201 that needs at least 10 days' advance notice with fair
hearing rights. A State that covers the adult group in its State plan must submit a SPA through MACPro attesting that
it will conduct eligibility redeterminations once every 6 months for the relevant population, and CMS says it is
developing a MACPro reviewable unit so that states may submit this SPA no later than March 31, 2027, to ensure
compliance by January 1, 2027 (state-plan-amendment-for-six-month-renewals-by-march-31-2027). (Corrected 2026-12-03:
said "must submit a SPA through MACPro no later than March 31, 2027."; read in
docs/domain/sources/cms/smd-26-001.txt:492 to :497.) (Added 2026-10-23; L3-11, L2-5; read in
docs/domain/sources/cms/smd-26-001.txt:289 to :308, :364 to :369, :443 to :446 and :492 to :496.)

**Three internal cross-references in the IFC are broken and uncorrected.** (Corrected 2026-10-29: said "**Two
internal cross-references in the IFC are broken and uncorrected.**"; L1-7.) § 435.554(c)(3) points at
"paragraphs (c)(1)(i)(A) through (C)", which do not exist, and the preamble places the criteria at
§ 435.554(c)(3)(i) (91 FR 33366). Reading it as (c)(3)(i) is an inference from those lines; the two conflict, and
which governs is an open question in docs/domain/open-questions.md. (Corrected 2026-10-23: said
"where (c)(3)(i) is meant"; read in docs/domain/cms-2454-ifc/2026-11094.xml:781 and :3668.) § 435.554(c)(5)(ii)
points at "paragraphs (a)(5)(i)(A) through (E)", and so does § 435.554(c)(5)(ii)(A); neither exists, since
§ 435.554(a) holds only definitions, and the preamble places the criteria at § 435.554(c)(5)(i)(A) through (E)
(91 FR 33376). Reading them as (c)(5)(i)(A) through (E) is an inference from those lines; the two conflict, and
which governs is an open question in docs/domain/open-questions.md. (Corrected 2026-10-29: said "points at
"paragraphs (a)(5)(i)(A) through (E)" where (c)(5)(i) is meant."; L1-7; read in
docs/domain/cms-2454-ifc/2026-11094.xml:3684, :3685 and :1204.) The June 29 correction notice republished
§§ 435.557 and 435.558, **not** § 435.554, so these stand. Do not "fix" a correct citation to match a broken one.

**Litigation has moved the medically-frail gate, and could move it again.** On 2026-10-29, in Massachusetts v. Oz,
a federal court vacated and set aside the words of § 435.554(c)(5)(i) requiring that a condition significantly
impair a person's ability to comply, and enjoined CMS from applying them to the plaintiff States. Whether the
vacatur reaches the other States is an open question, an appeal or a stay could undo it, and Taylor v. Kennedy,
D. Md. 1:26-cv-03705, still challenges those words, the stable recovery carve-out, the 12-month claims window and
the attestation limit. See § 4. (Corrected 2026-10-29: said "**Litigation could move the medically-frail gate.**
See § 4."; decision record 0013, L1-12; read in
docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:23 and :29.)

Now rows reliable-information-available-to-the-state-defined,
state-must-use-existing-sources-and-other-agencies-data-such-as-snap-tanf-jail-and-school in
docs/domain/community-engagement-extract.md (2026-12-14).

**Not verified in the IFC regulatory text**, and flagged as such rather than asserted: the post-relapse
self-identification right for substance use disorder; the per-State early medical-documentation dates; and the
composition of the 44 jurisdictions. Each is stated somewhere in this
repo's secondary material — none should be relied on for a user-facing claim without a page cite.

---

## Writing for people, not about the rule

The rule is more favourable than it sounds, and the favourable parts are the under-communicated ones. If you
take three things from this document into copy:

1. Now rows burden-estimate-56-percent-due-for-renewal-verified-ex-parte-and-8-8-million-provide-information,
   state-must-verify-from-reliable-information-before-asking-the-person,
   state-may-ask-and-start-noncompliance-procedures-only-after-checking-all-reliable-information in
   docs/domain/community-engagement-extract.md (2026-12-14).
2. **Existing enrollees are assessed at their first renewal *initiated* on or after their State's
   implementation date**, and a State may implement before January 1, 2027. In a State that implements on
   January 1, 2027, take adults already in a 12-month eligibility period in the adult expansion group on that
   date whose annual renewals were already scheduled for 2027. By the adult expansion group SMD 26-001 means
   the people subject to 6-month renewals under the state plan or a demonstration, which leaves out certain
   American Indians and Alaska Natives. (Added 2026-10-19; read in docs/domain/sources/cms/smd-26-001.txt:156
   and :133 to :143.) Where the State takes SMD 26-001's first path
   and moves those renewals earlier, the earliest can begin on January 1, 2027, in practice January 4, 2027;
   where it keeps the dates already set, it is the renewal already scheduled. (Corrected 2026-10-17: said
   "**Existing enrollees are not assessed on January 1, 2027** — they are assessed at their first renewal
   *initiated* on or after implementation, which for many is mid-2027."; L2-4; read in
   docs/domain/cms-2454-ifc/2026-11094.xml:3997 and :3998 and docs/domain/sources/cms/smd-26-001.txt:258 and
   :303.)
3. **A person holding a notice has about 34 or 35 days after the date on the notice, depending on how the 30 days
   are counted, which is an open question, and can answer either "here is my compliance" or "this doesn't apply to
   me".** The deadline printed on the letter is the one to meet. (Corrected 2026-10-19: said "**A person holding a
   notice has about 35 days and can answer"; full review 2026-10-19, cold reader b2; read in
   docs/domain/sources/federal-register/C1-2026-11094.xml:136 and :174.) A person already enrolled keeps their Medicaid until they are determined ineligible
   (coverage-continues-during-noncompliance); an applicant who gets the notice at application has no coverage
   yet to keep. An enrollee whose eligibility is based on MAGI, disenrolled for not sending what the notice asked
   for, must have their eligibility reconsidered if they send it during the reconsideration period, which
   § 435.916(a)(3)(iii) sets at 90 days after the date of termination, or a longer period elected by the State
   (reconsideration-after-disenrollment). § 435.558(f) does not reach an applicant who is denied; they may
   reapply, and the State may not restrict that because of the denial (no-restriction-on-reapplying).
   (Corrected 2026-10-18: said "**A person holding a notice has about 35 days, keeps their coverage while they
   respond, can answer either "here is my compliance" or "this doesn't apply to me", and gets a 90-day
   reconsideration window if they miss the deadline.**"; read in
   docs/domain/sources/federal-register/C1-2026-11094.xml:139, :146 and :196 and
   docs/domain/cms-2454-ifc/2026-11094.xml:4252.)

And one caution that runs the other way: **in a State that takes the option, an applicant's own declaration on
the application that they did not meet the requirement during the review period at application can be accepted
without further verification and treated as verified noncompliance** (accept-applicant-declaration-of-noncompliance).
It is a State option, at application only. Whether a notice of noncompliance still follows is an open question in
docs/domain/open-questions.md. (Corrected 2026-10-18: said "**a self-reported "no, I'm not meeting it" can be
accepted at face value and support a denial.**"; read in docs/domain/cms-2454-ifc/2026-11094.xml:2027.) Never invite a casual negative self-report. Say what the answer is used for, and
surface the exception, exclusion, and ex parte paths **before** the question.
