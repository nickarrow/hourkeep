# Supporting Regulations Extract

**Retrieved:** August 16, 2026 from the eCFR API, snapshot date **2026-08-13** (the most recent title issue
date available).
**Why this exists:** CMS-2454-IFC repeatedly incorporates pre-existing regulation by reference. The most
load-bearing is **42 CFR 435.603**, on which the entire income pathway rests. Before this extract, PRD goal
G1 ("every user-facing claim traces to a citation") was unsatisfiable for the income claims — they traced
only to the IFC's *characterization* of § 435.603, which is how "the total income of everyone in the
household" got into the steering doc.

**Raw text:** `42cfr-supporting-sections.txt` (§§ 435.603, 435.4, 435.907, 435.916, 435.1010, 435.119,
435.110) · `other-supporting-sections.txt` (28 CFR 35.108, 42 CFR 447.51)

> **Caution on §§ 435.907, 435.911(c), 435.912, 435.916.** HR1 § 71102 suspended the 2024 Eligibility &
> Enrollment rule's amendments to these sections, and CMS-2454-IFC **restores their pre-2024 text through
> October 1, 2034.** The IFC prints them in full. Where the IFC's printed text and eCFR disagree, **the IFC
> governs**, except for §§ 435.557 and 435.558, which the June 29 correction (FR Doc. C1-2026-11094,
> 91 FR 39028 to 39031) republished in full: for those two, the correction governs. (Corrected 2026-10-17: said
> "Where the IFC's printed text and eCFR disagree, **the IFC governs.**"; research L1, section 3.)

---

## 1. § 435.603 — MAGI methodology · the income pathway

### 1.1 Household income — (d)

**(d)(1) General rule.** Household income is the **sum of the MAGI-based income of every individual included
in the individual's household**, except as provided in (d)(2)–(d)(4).

**(d)(2) The exclusion that corrects our earlier error.** Income is **not** included in household income
where the individual:

- **(i)** is included in the household of their natural, adopted, or step **parent** and **is not expected to
  be required to file a tax return** under IRC § 6012(a)(1) for the taxable year — *whether or not they
  actually file*; or
- **(ii)** is a tax dependent described in (f)(2)(i) who is not expected to be required to file.
  (Added 2026-12-13: in (i) and (ii) the taxable year is the one in which eligibility for Medicaid is being
  determined, and in (ii) the income is not included in the household income of the taxpayer, words the lead above
  leaves out; read in docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:16 and :17.)

> **The test is the tax-filing requirement, not age.** Our earlier phrasing ("a teenager's part-time wages
> generally don't count") was directionally right but imprecise. A 16-year-old earning above the filing
> threshold **is** counted; a 30-year-old dependent below it is not. (Added 2026-12-13: which test and which amounts
> decide whether a person is required to file for a taxable year beginning in 2026 is the open question "Which test
> and which amounts decide whether a person is required to file a tax return under 26 U.S.C. 6012(a)(1) for a taxable
> year beginning in 2026, as 42 CFR 435.603(d)(2) uses it?" in docs/domain/open-questions.md; read in
> docs/domain/open-questions.md:2724.) (Corrected 2026-12-14: said ":2150"; full review 2026-12-14, red team R4-7.)
> (Added 2026-12-23: the basic standard deduction and the additional standard deduction that 26 U.S.C. 6012(a)(1) uses
> in the filing test are in rows standard-deduction-is-sum-of-basic-and-additional-standard-deduction to
> standard-deduction-marital-status-determined-under-section-7703, on 26 U.S.C. 63, among them
> basic-standard-deduction-limited-where-section-151-deduction-allowable-to-another-taxpayer, for an individual with
> respect to whom a deduction under section 151 is allowable to another taxpayer; read in
> docs/domain/sources/govinfo/26-usc-6012-2024-edition-2026-12-13.html:23 to :31 and
> docs/domain/sources/govinfo/26-usc-63-2024-edition-2026-12-23.html:50.)
> (Added 2026-12-24: the words 26 U.S.C. 6012(a)(1)(A) uses in the filing test, in clause (i) "not married
> (determined by applying section 7703)", "a surviving spouse (as defined in section 2(a))" and "a head of a household
> (as defined in section 2(b))", are in rows surviving-spouse-defined-for-section-1 to
> married-individual-living-apart-with-child-not-considered-married, on 26 U.S.C. 2 and 7703, the last rows of the
> topic on household income; read in docs/domain/sources/govinfo/26-usc-6012-2024-edition-2026-12-13.html:23,
> docs/domain/sources/govinfo/26-usc-2-2024-edition-2026-12-24.html:21 and :36 and
> docs/domain/sources/govinfo/26-usc-7703-2024-edition-2026-12-24.html:18.)

**(d)(3) — STATE OPTION.** Household income **may, at State option, also include actually available cash
support, exceeding nominal amounts,** provided by the person claiming the individual as a tax dependent. (Added
2026-12-13: only in the case of individuals described in paragraph (f)(2)(i), the condition the paragraph opens with;
read in docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:18.)

**(d)(4)** The **5 percentage point FPL disregard** applies only when determining eligibility for the group
with the **highest income standard** using MAGI methods — not for a particular group. This is the mechanism
behind "133% effectively 138%." (Unverified 2026-12-13: no stored source holds this; searched the stored 42 CFR
435.603 and 435.119 and the June 3 printing for "138", which find only § 435.138 and two footnote numbers.)

### 1.2 What counts as income — (e)

MAGI-based income means income calculated using **the same financial methodologies as modified adjusted gross
income under IRC § 36B(d)(2)(B)**, with three exceptions:

1. **Lump sums** are counted as income **only in the month received**.
   (Added 2026-12-23: for qualified lottery winnings, from lotteries occurring on or after January 1, 2018, and
   qualified lump sum income received on or after that date, of an individual whose eligibility for medical assistance
   is determined based on the application of modified adjusted gross income, SSA 1902(e)(14)(K) has a State count an
   amount of less than $80,000 in the month received and an amount of $80,000 or more in equal monthly installments over
   the period of months it specifies, in rows
   qualified-lottery-winnings-or-lump-sum-income-under-80000-counted-in-month-received,
   qualified-lottery-winnings-or-lump-sum-income-of-80000-or-more-counted-in-equal-monthly-installments,
   income-over-state-threshold-by-lottery-or-lump-sum-rule-stays-eligible-on-undue-hardship and
   state-informs-and-assists-individual-losing-eligibility-by-lottery-or-lump-sum-rule. The statute and this paragraph,
   § 435.603(e)(1), say different things for these amounts, and no row picks a side, as decision record 0024 decides;
   whether (K) governs the income tested for community engagement is the open question "Do SSA 1902(e)(14)(J) and (K),
   on parent mentor compensation and on lottery and gambling winnings, govern the MAGI-based income tested for community
   engagement where 42 CFR 435.603(e) says otherwise?" in docs/domain/open-questions.md; read in
   docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:510 to :516,
   docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:21 and docs/domain/open-questions.md:3394.)
2. **Scholarships, awards, and fellowship grants used for education** and not for living expenses are
   **excluded**.
   (Added 2026-12-25: this exception is in row education-scholarships-awards-and-fellowships-excluded-from-income. The
   Code's own exclusions of scholarships are in rows of the topic on more exclusions from gross income. In
   amount-received-as-qualified-scholarship-by-candidate-for-a-degree-excluded-from-gross-income, 26 U.S.C. 117(a)
   leaves out of gross income any amount received as a qualified scholarship by an individual who is a candidate for a
   degree at an educational organization described in section 170(b)(1)(A)(ii); under (b)(1) a qualified scholarship is
   any amount received by an individual as a scholarship or fellowship grant to the extent the individual establishes
   that, in accordance with the conditions of the grant, such amount was used for qualified tuition and related
   expenses, which (b)(2) lists; and under (c)(1), except as (c)(2) provides for amounts received under the three
   programs it names, (a) does not apply to that portion of any amount received which represents payment for teaching,
   research, or other services by the student required as a condition for receiving the qualified scholarship. In
   scholarship-for-qualified-elementary-or-secondary-education-expenses-of-eligible-student-excluded, 26 U.S.C. 139K,
   which section 70411(b) of Public Law 119-21 adds for amounts received after December 31, 2026, in taxable years
   ending after such date, leaves out of the gross income of an individual any amounts provided to such individual or
   any dependent of such individual pursuant to a scholarship for qualified elementary or secondary education expenses
   of an eligible student which is provided by a scholarship granting organization, each term having the meaning section
   25F(c) gives it; an organization is a scholarship granting organization under 25F(c)(5)(D) only if it is included on
   the list submitted for the applicable covered State for the applicable year, and whether a State elects under 25F(g)
   to become a covered State is the State's choice under section 25F and not its Medicaid agency's. § 435.603(e)(2) does
   not say whether it reaches the portion 117(c)(1) keeps in gross income, no stored source does, and no row picks a
   meaning, which is the open question "What are scholarships, awards and fellowship grants under 42 CFR 435.603(e)(2),
   and does it reach the portion of one that 26 U.S.C. 117(c)(1) keeps in gross income as payment for services?"; how a
   grant used partly for education and partly for living expenses is counted under (e)(2) is the open question "How is a
   scholarship, award or fellowship grant used partly for education and partly for living expenses counted under 42 CFR
   435.603(e)(2)?" in docs/domain/open-questions.md; read in
   docs/domain/sources/govinfo/26-usc-117-2024-edition-2026-12-25.html:20, :24, :31 and :33 to :36,
   docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:9349 to :9353, :9387 to :9389, :9449 to :9464 and :9495 to
   :9525 and docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:22.)
3. **Six categories of American Indian / Alaska Native income are excluded**: Alaska Native Corporation and Settlement
   Trust distributions; distributions from restricted trust property; rents, leases, rights of way, royalties, usage
   rights, and natural-resource extraction from such lands or federally protected off-reservation rights; distributions
   from real property ownership interests related to natural resources near a reservation; payments from ownership or
   usage rights in items of religious, spiritual, traditional, or cultural significance, or rights supporting
   subsistence or a traditional lifestyle; and BIA student financial assistance. (Added 2026-12-13: the list is a
   summary, and the rows on (e)(3), such as federally-restricted-trust-property-distributions-excluded and
   natural-resource-property-distributions-on-or-near-reservation-excluded, give each category in the rule's words;
   whether the exceptions leave income out for anyone who receives it, or only for American Indians and Alaska Natives,
   is the open question "Do the American Indian and Alaska Native exceptions of 42 CFR 435.603(e)(3) leave income out
   for anyone who receives it, or only for American Indians and Alaska Natives?" in docs/domain/open-questions.md, which
   CMS's 2012 preamble narrows; read in docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:23 to :33,
   docs/domain/sources/federal-register/2012-6560.xml:2382 and docs/domain/open-questions.md:3457.) (Corrected
   2026-12-14: said ":2370", two lines before its question's heading on main; full review 2026-12-14, red team R4-7.)
   (Added 2026-12-23: SSA 1902(e)(14)(J) disregards any nominal amount received by an individual as compensation,
   including a stipend, for participation as a parent mentor, as 42 U.S.C. 1397mm(f)(5) defines one, in an activity or
   program funded through a grant under 42 U.S.C. 1397mm, in row
   parent-mentor-compensation-disregarded-for-income-eligibility; and SSA 1902(e)(15) disregards the first $2,000
   received by an individual who has attained 19 years of age as compensation for participation in a clinical trial
   meeting the requirements of 42 U.S.C. 1382a(b)(26), in row
   first-2000-of-rare-disease-clinical-trial-compensation-disregarded-for-income-eligibility; each for purposes of
   determining the income eligibility of the individual for medical assistance. The exceptions of § 435.603(e) name
   neither, and neither row picks a side, as decision record 0024 decides; whether (J) reaches the income tested for
   community engagement is the open question "Do SSA 1902(e)(14)(J) and (K), on parent mentor compensation and on
   lottery and gambling winnings, govern the MAGI-based income tested for community engagement where 42 CFR 435.603(e)
   says otherwise?" in docs/domain/open-questions.md, whose Note gives (e)(15) the same question of reach; read in
   docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:508 and :528 and
   docs/domain/open-questions.md:3394.)

> **§ 36B(d)(2)(B) is the ACA premium-tax-credit MAGI definition:** adjusted gross income increased by excluded foreign
> earned income, tax-exempt interest, and **the portion of Social Security benefits not included in gross income.** That
> last clause is why **SSDI generally counts** — including the non-taxable portion. **SSI is Title XVI, is not a Social
> Security benefit under Title II, and is not counted.** (Added 2026-12-13: CMS's guidance on MAGI lists SSI as not
> taxable, cms-lists-ssi-workers-compensation-and-child-support-as-income-excluded-from-magi; that it is paid under
> title XVI is an inference in
> social-security-benefit-is-title-ii-monthly-benefit-or-tier-1-railroad-retirement-benefit; they answer the question
> "Does supplemental security income count in the MAGI-based income tested for community engagement?"; read in
> docs/domain/sources/cms/faq-92581-2026-12-13.html:1866 and docs/domain/open-questions.md:2864.) (Corrected 2026-12-14:
> said ":2242"; full review 2026-12-14, red team R4-7.)
> (Added 2026-12-23: adjusted gross income, which 26 U.S.C. 62(a) defines, for purposes of subtitle A and in the case of
> an individual, as gross income minus the deductions it lists, is in rows
> adjusted-gross-income-is-gross-income-minus-trade-or-business-deductions-not-of-an-employee to
> adjusted-gross-income-subtracts-attorney-fees-for-whistleblower-awards-up-to-the-award-included; and interest on a
> State or local bond, which 26 U.S.C. 103(a) leaves out of gross income except as 103(b) provides, is in row
> interest-on-state-or-local-bond-not-in-gross-income-except-bonds-subsection-b-names; read in
> docs/domain/sources/govinfo/26-usc-62-2024-edition-2026-12-13.html:20 and
> docs/domain/sources/govinfo/26-usc-103-2024-edition-2026-12-23.html:20.)

### 1.3 Household composition — (f) · asymmetric and per-person

| Situation | Household is |
|---|---|
| **(f)(1)** Files a return, not claimed as anyone's dependent | The taxpayer **plus everyone they expect to claim as a tax dependent** |
| **(f)(2)** Claimed as a tax dependent | **The household of the taxpayer claiming them** — with three exceptions routed to (f)(3) |
| **(f)(3)** Neither files nor is claimed (or falls in an (f)(2) exception) | The individual, **plus if living with them**: spouse; children under the State-specified age; and if the individual is under that age, their parents and siblings under that age |

**(f)(2) exceptions that fall back to (f)(3):** anyone **other than a spouse or child** claimed as a
dependent; someone under the State age claimed by one parent but **living with both parents** who don't file
jointly; and someone under the State age claimed by a **non-custodial parent** (physical custody per court
order, or otherwise the parent the child spends most nights with).

**(f)(3)(iv) — STATE OPTION.** The specified age is either **19**, or **19 with full-time students counted to
21**.

**(f)(4) Married couples living together:** each spouse is in the other's household **regardless of whether
they file jointly** and regardless of whether one claims the other as a dependent.

**(f)(5)** If a taxpayer cannot reasonably establish that someone is their tax dependent, that person's
inclusion is determined under (f)(3). (Added 2026-12-13: for purposes of (f)(1), and consistent with the procedures
the State adopts in accordance with § 435.956(f), which are the State election of
taxpayer-unable-to-establish-tax-dependent-household-under-nonfiler-rules; read in
docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:49.)

> **This is what makes composition asymmetric.** Two adults sharing a dwelling can have different MAGI
> households, because composition follows tax filing relationships, and who lives with the individual where (f)(3)
> and (f)(4) ask it. (Corrected 2026-12-13: said "because composition follows tax filing relationships rather than
> residence."; read in docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:41 and :48.) There is no "the
> household" — only *this individual's* household. It is also why HourKeep must not attempt to compute a
> figure: you would have to correctly elicit the user's entire tax filing structure first. (Added 2026-12-13:
> "asymmetric and per-person", here and in the heading, is an inference from (f) that no row states; read in
> docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:34 to :49.)

### 1.4 No asset test — (g)

The agency **must not** apply any assets or resources test, and **must not** apply income or expense disregards under
sections 1902(r)(2) or 1931(b)(2)(C), or otherwise under title XIX of the Act, except as provided in paragraph (d)(1) of
§ 435.603, as printed. (Corrected 2026-12-13: said "disregards except the 5% FPL disregard."; read in
docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:52.) (Added 2026-12-13: the subtraction of 5 percentage points of
the Federal poverty level is in (d)(4), five-percentage-points-of-fpl-subtracted-for-highest-income-standard-group;
whether it applies to the monthly income tested for community engagement is the open question "Does the subtraction of 5
percentage points of the federal poverty level in 42 CFR 435.603(d)(4) apply to the monthly income tested for community
engagement?" in docs/domain/open-questions.md; read in docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:19 and
docs/domain/open-questions.md:2685.) (Corrected 2026-12-14: said ":2119"; full review 2026-12-14, red team R4-7.)

> **Product constraint: HourKeep should never ask about assets or savings.** It is not part of this
> determination and collecting it would be both useless and invasive.

### 1.5 Budget period — (h) · two more State options, and a real opportunity

**(h)(1) Applicants and new enrollees — mandatory.** Financial eligibility **must** be based on **current
monthly household income and family size**.

**(h)(2) Current beneficiaries — STATE OPTION.** The State may elect either current monthly income **or
projected annual household income for the remainder of the current calendar year.**

**(h)(3) Reasonably predictable changes — STATE OPTION.** The agency **may** adopt a reasonable method to
include a prorated portion of reasonably predictable future income, accounting for a predictable increase, a
decrease, or both — **as evidenced by**:

- a **signed contract for employment**;
- a **clear history of predictable fluctuations in income**; or
- **other clear indicia** of such future changes.

And it "must be verified in the same manner as other income… **including by self-attestation if reasonably
compatible with other electronic data** obtained by the agency."

> ### This is the most actionable finding in this extract
>
> **A HourKeep income record may show "a clear history of predictable fluctuations in income".** Whether it does is
> the agency's determination. (Corrected 2026-12-08: said ""A clear history of predictable fluctuations in income" is
> exactly what a HourKeep income record is."; read in docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:55.)
>
> Per CMS's own worked example in the IFC, the same seasonal worker — employed April through September at
> $1,500/month — comes out at **$750/month (clears $580, compliant)** under a reasonably-predictable-changes
> methodology, and **$500/month (fails)** under the plain six-month preceding average. Same facts, opposite
> answer, turning purely on the State's election **and on whether the fluctuation history can be evidenced.**
>
> A user who has recorded six or more months of variable income in HourKeep holds a record that may show one of the
> three named evidence bases; whether it does is the agency's determination. That reframes seasonal-worker support
> from "we compute an average for you" to **"you have built a record that may matter under another method. Here it
> is; ask your agency about reasonably predictable changes."** Consistent with ADR-0003: we present evidence, they
> decide. (Corrected 2026-12-08: said "is holding one of the three named evidence bases" and "built the record that
> may qualify you for a more favorable method — here it is, ask your agency about"; read in
> docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:55 and docs/domain/cms-2454-ifc/2026-11094.xml:693.)
>
> Fold into W7a (seasonal corrections) and W8a (the export should be able to present a fluctuation history
> explicitly).

### 1.6 Where MAGI does not apply — (j)

MAGI methods are **not** used for: individuals whose eligibility requires no income determination (including
**SSI recipients**); individuals **age 65 or older** where age is a condition of eligibility; individuals
whose eligibility is determined **on the basis of being blind or disabled**; individuals requesting
**long-term services and supports** or being evaluated for an institutional or HCBS group; **Medicare
cost-sharing** assistance; and **medically needy** coverage.

> **This is "non-MAGI Medicaid"** — the thing HourKeep's `health-non-magi` question gestures at. The list is
> concrete and can be asked about far better than "Are you eligible for non-MAGI Medicaid?"

### 1.7 Other State options in this section

- **(b) Family size and pregnancy.** When determining the family size of *others* who have a pregnant woman
  in their household, she is counted **at State option** as either 1 or 2 persons, or as herself plus the
  number of children she is expected to deliver. (Added 2026-12-13: in determining the family size of the pregnant
  woman herself, she is counted as herself plus the number of children she is expected to deliver; family size is the
  number of persons counted as members of an individual's household, magi-family-size-defined, whose State election
  carries the option; read in docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:10.)

---

## 2. 28 CFR 35.108 — ADA "disability" · the `disabled individual` definition

Now rows disabled-individual-defined, ada-disability-definition, ada-disability-construed-broadly,
ada-disability-any-one-or-more-prongs, ada-record-of-impairment-defined, ada-regarded-as-having-impairment,
ada-regarded-as-excludes-transitory-and-minor in docs/domain/community-engagement-extract.md (2026-10-23).

> **HourKeep's current question — "someone with a disability" — is far narrower than the standard.** The
> caregiver screening should be permissive and should surface all three prongs, because a "record of" an
> impairment qualifies on a history of one that substantially limited a major life activity, or a
> misclassification as having one, not a present limitation, and "regarded as" turns on being subjected to a
> prohibited action because of an actual or perceived impairment, whether or not it limits a major life activity
> (28 CFR 35.108(e)(1) and (f)(1)). (Corrected
> 2026-10-23: said "because a "record of" or "regarded as" impairment qualifies without any showing that a major
> life activity is substantially limited."; read in docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:55 and
> :59.) Fold into W4.

---

## 3. 42 CFR 447.51 — "Indian" · the exclusion at § 435.554(c)(2)

Now rows american-indian-excluded, indian-defined-at-447-51, urban-indian-criteria-at-447-51 in
docs/domain/community-engagement-extract.md (2026-10-23).

> HourKeep's current question ("Indian, Urban Indian, California Indian, or IHS-eligible Indian") tracks the
> statute but misses that **Alaska Natives are explicitly included**, that **descendants to the second degree**
> can qualify through the urban-center route, and that, for a person who resides in an urban center,
> **State-recognized** tribes count. (Corrected 2026-10-23: said "and that **State-recognized** tribes count.";
> read in docs/domain/sources/ecfr/2026-10-21/42-cfr-447.51.xml:14 and :15.) Recall also that States **may not
> reverify** this status. Fold into W4.

---

## 4. New State options for the policy profile

Found in § 435.603 and not previously in `state-options.md`:

| Parameter | Citation | Options |
|---|---|---|
| Cash support from a claiming taxpayer counted in household income | § 435.603(d)(3) | include / not (Added 2026-12-13: the State election of cash-support-from-claiming-taxpayer-in-household-income-at-state-option and of household-income-is-sum-of-magi-based-income-of-household-members; read in docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:18.) |
| Household age threshold | § 435.603(f)(3)(iv) | 19, or 19 with full-time students to 21 (Added 2026-12-13: the State election of household-rules-age-is-19-or-21-for-full-time-students-as-state-elects and of each row that uses its age, such as household-of-nonfiler-is-individual-and-relatives-living-with-them and child-income-not-in-household-income-when-not-required-to-file; read in docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:45 to :47.) |
| Budget period for current beneficiaries | § 435.603(h)(2) | current monthly / projected annual |
| Reasonably predictable changes methodology | § 435.603(h)(3) | increases / decreases / both / none, and the window (Added 2026-12-08: § 435.603(h)(3) names no window; the preamble calls the option particularly useful for averaging seasonal worker income "over a period of up to 12 months", at 91 FR 33362, reasonably-predictable-changes-option-for-monthly-income; read in docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:55 and docs/domain/cms-2454-ifc/2026-11094.xml:683.) |
| Pregnant-woman counting in others' family size | § 435.603(b) | 1 / 2 / herself + expected children (Added 2026-12-13: the State election of magi-family-size-defined and of five-percentage-points-of-fpl-subtracted-for-highest-income-standard-group; read in docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:10.) |

That brings the tracked State-configurable parameter count to **29**.

---

## 5. What this changes in the plan

1. **PRD goal G1 is now satisfiable for the income claims.** They trace to § 435.603, extracted here.
2. **The steering doc's dependent-income correction is confirmed and made precise** — the test is the tax
   filing requirement, not age.
3. **Never ask about assets** (§ 435.603(g)).
4. **The reasonably-predictable-changes opportunity** is the most valuable single finding: HourKeep's income
   record may itself be evidence for a reasonably predictable changes methodology for seasonal and variable-income
   workers, whose use and result are the agency's determination. W7a and W8a. (Corrected 2026-12-08: said "record
   may itself be the evidence that unlocks a more favorable methodology"; read in
   docs/domain/cms-2454-ifc/2026-11094.xml:693 and docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml:55.)
5. **The `disabled individual` question needs widening to the ADA's three prongs** with its
   construe-broadly instruction. W4.
6. **The `non-MAGI Medicaid` question can be replaced** with concrete circumstances from § 435.603(j).  W4.
7. **The Indian definition needs Alaska Natives, second-degree descendants, and State-recognized tribes.** W4.
   42 CFR 447.51 names State recognition only in its urban-center route; whether another route reaches such a
   person rests on 42 CFR 136.12 and 25 U.S.C. 1603, which are not stored. (Added 2026-10-23; read in
   docs/domain/sources/ecfr/2026-10-21/42-cfr-447.51.xml:12, :14 and :15.)
8. **Five more State options** for the policy profile schema.
