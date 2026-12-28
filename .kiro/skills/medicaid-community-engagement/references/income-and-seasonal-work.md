# Monthly income, income counted as work hours, and seasonal workers
This file holds the skill's rule items for one topic of the corpus: meeting the community engagement requirement for a
month by a monthly income of at least the federal minimum wage times 80 hours, under 42 CFR 435.552(a)(6) and (f)(1),
with the rate that 29 U.S.C. 206(a)(1)(C) sets; meeting it as a seasonal worker by an average monthly income over the
preceding 6 months of at least the same amount, under § 435.552(a)(7) and (g)(1), with who is a seasonal worker under 26
U.S.C. 45R(d)(5)(B) and 29 CFR 500.20(s)(1); how the agency determines the monthly income and the average, under
§ 435.552(f)(2) and (g)(2), with the budget periods and the reasonably predictable changes of § 435.603(h)(1) to (h)(3);
counting a monthly income below the threshold as hours of work, under § 435.552(e)(2); and how the preamble reads them.
Household income under MAGI, meaning what § 435.603(b), (d), (e) and (f) and the sections of the Internal Revenue Code
they bring in say of whose income counts and what counts as income, is the topic on household income,
`household-income.md` (Corrected 2026-12-13: said "is increment 2.5b's and has no rule items yet"; decision record
0020.); the items here that name MAGI-based income or the MAGI-based household take those words from § 435.603 and do
not say what they hold. The items below on the preamble's reading of household income give the general rule, and
§ 435.603(d)(1) itself begins "Except as provided in paragraphs (d)(2) through (d)(4) of this section", so some
household members' income is left out, and some income may be added or an amount subtracted, which these items do not
say and that topic's items do. (Corrected 2026-12-13: said "and increment 2.5b's rows will"; decision record 0020.) The
other ways of meeting the requirement for a month, and how activities are added together, are in
the topic on work, community service, work programs and school, `work-service-programs-and-school.md`. Each item
restates one row of `docs/domain/community-engagement-extract.md` in short form, and where an item and its row differ,
the row wins. Paths that begin with docs/ are from the repository root, not from this skill's folder. Each item ends
with its row's identifier in square brackets and the row's citation. In these items, the requirement is the community
engagement requirement, a person it applies to is what the rule calls an applicable individual, and the review period is
the period the months a State requires must fall in, as the preamble calls it. The threshold in 2026 is $7.25 an hour
times 80 hours, $580, the preamble's arithmetic from the rate, and it changes when the rate does. It is set by federal
law, the same in every State, and is not computed from a person's own entries; whether a person's income meets it is
Deferred. Whether a person's monthly income or average monthly income meets the threshold, whether a person is a
seasonal worker, and how many hours of work a person is credited from income are the agency's determination. A person's
own monthly income, and any hours figured from it, are Deferred, as `SKILL.md` says: they come from the agency's
determination of household income under § 435.603, which turns on the options the State chose. This topic's rows raise
six open questions, in `docs/domain/open-questions.md`: "In a State that bases a current beneficiary's eligibility on
projected annual household income, which income is used for a month assessed for community engagement?", "Are the hours
for work calculated from income under 42 CFR 435.552(e)(2)(ii) rounded, and how?", "May a State calculate work hours
from income when it has information on the hours a person worked but no documentation of them?", "Is a worker outside
agriculture and holiday retail whose work comes only at certain seasons a seasonal worker under 26 U.S.C.
45R(d)(5)(B)?", "In a State with a reasonably predictable changes methodology, which income is a seasonal worker's for a
month assessed, where the prorated income of that month and the average of the prorated incomes of the 6 months before
it differ, or where the methodology does not reach their income?" and "Does the subtraction of 5 percentage points of
the federal poverty level in 42 CFR 435.603(d)(4) apply to the monthly income tested for community engagement?", which
the topic on household income raises too. (Corrected 2026-12-28: said "five open questions" and named five, before "Does
the subtraction"; its question gained a working answer on 2026-12-28 and two of this topic's rows raise it; the
close-out's review of 2026-12-28, red team finding 5; decision record 0036.) HourKeep holds working answers on the
second, restated at the end of the group on income counted as hours of work, and on the sixth, restated in the group on
how monthly income is determined. (Corrected 2026-12-28: said "HourKeep holds a working answer on the second, restated";
decision record 0036, whose drafts of these working answers the owner approved on 2026-12-28.)
(Added 2026-12-10; decision record 0023.)
## The federal minimum wage times 80 hours
- An applicable individual demonstrates community engagement for a month if the individual has a monthly income that is
  not less than the applicable minimum wage requirement under section 6 of the Fair Labor Standards Act of 1938, 29
  U.S.C. 206(a)(1)(C), multiplied by 80 hours. [monthly-income-at-least-minimum-wage-times-80-hours] 42 CFR
  435.552(a)(6); 91 FR 33470
- Under § 435.552(f), on monthly income, an applicable individual demonstrates community engagement for a month if the
  individual has a monthly income that is not less than the applicable Federal minimum wage requirement under 29 U.S.C.
  206(a)(1)(C) multiplied by 80 hours. [monthly-income-at-least-federal-minimum-wage-times-80-hours] 42 CFR
  435.552(f)(1); 91 FR 33471
- Under section 6(a)(1)(C) of the Fair Labor Standards Act of 1938, 29 U.S.C. 206(a)(1)(C), every employer shall pay
  each employee the subsection covers wages, except as otherwise provided in section 6, at not less than $7.25 an hour,
  beginning 24 months after the 60th day after May 25, 2007. This is the rate that § 435.552(a)(6), (a)(7), (f)(1) and
  (g)(1) multiply by 80 hours. [federal-minimum-wage-7-25-an-hour] FLSA sec. 6(a)(1)(C); 29 U.S.C. 206(a)(1)(C)
- The preamble reads the applicable minimum wage in the monthly income threshold as the Federal minimum wage under
  section 6 of the Fair Labor Standards Act, 29 U.S.C. 206(a)(1)(C), that is in effect at the time a State applies the
  monthly income threshold to assess compliance with the community engagement requirement, in case of future amendments
  to section 6, and says CMS does not use alternative minimum wage amounts in the Act to identify the threshold.
  [applicable-minimum-wage-is-federal-rate-in-effect-when-applied] Preamble to 42 CFR 435.552(f)(1); 91 FR 33360
- The preamble says that the lower wage employers may pay certain tipped employees under section 3(m) of the Fair Labor
  Standards Act, provided the wage plus earned tips is at least equal to the minimum wage under section 6, is outside
  section 6, so States may not use a tipped wage, regardless of the industry or type of work, to identify the income
  threshold for demonstrating community engagement based on monthly income. [no-tipped-wage-for-the-income-threshold]
  Preamble to 42 CFR 435.552(f)(1); 91 FR 33360
- The preamble says the lower wage in section 6(g) of the Fair Labor Standards Act, $4.25 an hour for individuals under
  age 20 who are in their first 90 consecutive calendar days of employment, is not used: for simplicity of
  administration, CMS interprets the Federal minimum wage to be the single, general minimum wage at section 6(a)(1)(C)
  of the Act for all applicable individuals. [no-youth-introductory-wage-for-the-income-threshold] Preamble to 42 CFR
  435.552(f)(1); 91 FR 33360
- The preamble says that because section 1902(xx)(2)(F) of the Act references only section 6 of the Fair Labor Standards
  Act, the Federal minimum wage, and does not provide for alternative State minimum wages, States may not use a State
  minimum wage, whether higher than the Federal minimum wage or, in limited circumstances, lower or none, in place of
  the applicable Federal minimum wage to calculate the monthly income threshold under § 435.552(f)(1); and that, as with
  monthly income under § 435.552(f), States must use the Federal minimum wage in calculating the average monthly income
  of seasonal workers under § 435.552(g). [no-state-minimum-wage-for-the-income-threshold] Preamble to 42 CFR
  435.552(f)(1) and (g); 91 FR 33360-33361
## Seasonal workers
- An applicable individual demonstrates community engagement for a month if both of these hold: the individual had an
  average monthly income over the preceding 6 months that is not less than the applicable minimum wage requirement under
  29 U.S.C. 206(a)(1)(C) multiplied by 80 hours, and the individual is a seasonal worker, as described in section
  45R(d)(5)(B) of the Internal Revenue Code of 1986, 26 U.S.C. 45R(d)(5)(B).
  [seasonal-worker-average-monthly-income-at-least-minimum-wage-times-80-hours] 42 CFR 435.552(a)(7); 91 FR 33470
- Under § 435.552(g), on average monthly income for seasonal workers, an applicable individual demonstrates community
  engagement for a month if both of these hold: the individual is a seasonal worker as described in 26 U.S.C.
  45R(d)(5)(B), and the individual had an average monthly income over the preceding six months that is not less than the
  applicable Federal minimum wage requirement under 29 U.S.C. 206(a)(1)(C) multiplied by 80 hours. The paragraph does
  not name the month the six months precede; the preamble's reading is in the items on the seasonal average below.
  [seasonal-worker-average-income-at-least-federal-minimum-wage-times-80-hours] 42 CFR 435.552(g)(1); 91 FR 33471
- Under section 45R(d)(5)(B) of the Internal Revenue Code of 1986, 26 U.S.C. 45R(d)(5)(B), which § 435.552(a)(7) and
  (g)(1) name, a seasonal worker is a worker who performs labor or services on a seasonal basis as defined by the
  Secretary of Labor, including workers covered by 29 CFR 500.20(s)(1) and retail workers employed exclusively during
  holiday seasons. The definition sets no number of months, and the two groups it names are examples within it, not the
  whole of it. Treasury's regulation defining the term for the credit's own sections repeats the definition with "(but
  not limited to)" after "including" and sets no count of months either; whether a Medicaid agency reads 45R(d)(5)(B) as
  Treasury's regulation reads it for the credit, and whether a worker outside agriculture and holiday retail is a
  seasonal worker, is the open question "Is a worker outside agriculture and holiday retail whose work comes only at
  certain seasons a seasonal worker under 26 U.S.C. 45R(d)(5)(B)?". [seasonal-worker-defined] IRC sec. 45R(d)(5)(B); 26
  U.S.C. 45R(d)(5)(B)
- Under 29 CFR 500.20(s)(1), which 26 U.S.C. 45R(d)(5)(B) names, labor is performed on a seasonal basis where,
  ordinarily, the employment pertains to or is of the kind exclusively performed at certain seasons or periods of the
  year and which, from its nature, may not be continuous or carried on throughout the year. A worker who moves from one
  seasonal activity to another, while employed in agriculture or performing agricultural labor, is employed on a
  seasonal basis even though the worker may continue to be employed during a major portion of the year. Section 500.20
  defines its terms for purposes of the part it is in, the Department of Labor's rules under the Migrant and Seasonal
  Agricultural Worker Protection Act, and whether a worker outside agriculture and holiday retail is a seasonal worker
  is the open question "Is a worker outside agriculture and holiday retail whose work comes only at certain seasons a
  seasonal worker under 26 U.S.C. 45R(d)(5)(B)?". [seasonal-basis-defined] 29 CFR 500.20(s)(1); eCFR 2026-12-04
## How monthly income is determined
The items on how the agency determines the monthly income and the seasonal average, on the preamble's MAGI-based methods
with no separate determination, on earned and countable unearned income and on the income of everyone in the household
restate the State elections of their rows as the build and full review of increment 2.5b corrected them, after its rows
on § 435.603(b), (d)(4) and (f)(5) showed more of the State's choices; the item on everyone in the household names the
rows on (d)(2) to (d)(4). (Corrected 2026-12-13: the items said "the age (f)(3)(iv) specifies for the household rules;
the budget period for current beneficiaries under (h)(2); and a reasonable method for reasonably predictable changes in
income under (h)(3)", "and (f)(3)(iv) and (h)(2) are elections the State makes in its State plan", "the same options of
§ 435.603, under (d)(3), (f)(3)(iv), (h)(2) and (h)(3), as for monthly income", "The State chooses the options of
§ 435.603 under (d)(3), (f)(3)(iv), (h)(2) and (h)(3) that change the MAGI-based income or household used" and "which
later rows will carry"; full review 2026-12-13, do-it R6-1 and R6-2.)
- Under § 435.552(f), on monthly income, the agency must determine the monthly income based on the individual's
  MAGI-based income, for their MAGI-based household, as defined at § 435.603, and applied to a month in the period under
  § 435.556(a), as applicable for demonstrating community engagement. The State chooses the options of § 435.603 that
  change the MAGI-based income or household this paragraph uses: whether household income also includes cash support
  from the taxpayer claiming a tax dependent, under § 435.603(d)(3); the age (f)(3)(iv) specifies for the household
  rules; the procedures it adopts by which a taxpayer may establish that another individual is their tax dependent,
  which decide under (f)(5) whether that individual is in the taxpayer's household; the budget period for current
  beneficiaries under (h)(2); a reasonable method for reasonably predictable changes in income under (h)(3); and, if
  § 435.603(d)(4)'s subtraction for the applicable family size applies to this paragraph's income, whether (b) counts a
  pregnant woman in the family size of others in her household as one person, as two persons or as herself plus the
  number of children she is expected to deliver. Where it has not chosen, this paragraph names no default: (d)(3) and
  (h)(3) are permissive, so without the State's choice neither adds income (an inference from their "may"), (f)(3)(iv)
  and (h)(2) are elections the State makes in its State plan, and (f)(5) names no procedure.
  [monthly-income-determined-from-magi-based-household-income] 42 CFR 435.552(f)(2); 91 FR 33471
- Under § 435.552(g), on average monthly income for seasonal workers, the agency must determine the average monthly
  income based on the individual's MAGI-based income, for their MAGI-based household, as defined at § 435.603, and
  applied to a month in the period under § 435.556(a), as applicable for demonstrating community engagement. The State
  chooses the same options of § 435.603 as for monthly income, under (d)(3), (f)(3)(iv), (f)(5), (h)(2) and (h)(3), and,
  if § 435.603(d)(4)'s subtraction for the applicable family size applies to this paragraph's income, its option under
  (b) on counting a pregnant woman in the family size of others in her household, with the same result where it has not
  chosen. [seasonal-average-income-determined-from-magi-based-household-income] 42 CFR 435.552(g)(2); 91 FR 33471
- Working answer, not published: HourKeep takes no side on whether the subtraction in 42 CFR 435.603(d)(4) reaches the
  monthly income tested under 42 CFR 435.552(f)(2) and (g)(2), and says the agency decides, resting on those sections
  and SSA 1902(e)(14)(B) and (I) alone. It does not tell a person that the subtraction applies to their income, or that
  it does not. Next step: Answer the agency's questions about your household's income by the date on its request. Keep a
  record of any hours, and find hours where you can, for any month in which you count on your income to meet the work
  requirement. Keep doing so until the agency says whether your income meets it. Open question: Does the subtraction of
  5 percentage points of the federal poverty level in 42 CFR 435.603(d)(4) apply to the monthly income tested for
  community engagement?
- The preamble says the statute refers to an individual's monthly income and average monthly income but does not further
  define how States should calculate monthly income for these purposes, and that, for § 435.552(f) and (g), CMS defines
  monthly income to be the same as the individual's household income used for financial eligibility for Medicaid. The
  options the State chose for that household income carry over; where it has not chosen, no default is named.
  [monthly-income-means-household-income-used-for-medicaid-eligibility] Preamble to 42 CFR 435.552(f) and (g); 91 FR
  33361
- The preamble says CMS considered counting only earned income as monthly income, because it could align with the other
  work-related ways to demonstrate compliance, and did not, since using only earned income for this purpose would be
  inconsistent with how income is defined elsewhere in the Medicaid statute, in section 1902(e)(14)(A) of the Act, whose
  exceptions in section 1902(e)(14)(D) include none for determining income to assess community engagement.
  [monthly-income-not-only-earned-income] Preamble to 42 CFR 435.552(f) and (g); 91 FR 33361
- The preamble says States must use the MAGI-based methodologies at § 435.603 when making income determinations for
  demonstrating community engagement, rather than apply a separate and distinct income determination after determining
  an individual income-eligible for the adult group, and must use the individual's MAGI-based income as defined at
  § 435.603 in assessing monthly income under § 435.552(f) or (g). The State chooses the options of § 435.603 under
  (d)(3), (f)(3)(iv), (f)(5), (h)(2) and (h)(3) that change the MAGI-based income or household used, and its option
  under (b) on counting a pregnant woman in the family size for which (d)(4) makes its subtraction, if that subtraction
  applies to the income used; where it has not chosen, no default is named, and the item on how the agency determines
  the monthly income says what each option gives without the State's choice.
  [magi-methods-for-community-engagement-income-no-separate-determination] Preamble to 42 CFR 435.552(f)(2) and (g)(2);
  91 FR 33361
- The preamble says the use of MAGI-based methodologies is required under § 435.552(f) and (g) for all applicable
  individuals, including those whose eligibility or enrollment is under a section 1115 demonstration rather than the
  State plan, even where a State has no income test or uses a non-MAGI methodology for financial eligibility for a
  population of applicable individuals eligible only under section 1115 demonstration authority.
  [magi-methods-for-every-applicable-individual-including-demonstrations] Preamble to 42 CFR 435.552(f) and (g); 91 FR
  33361
- The preamble says States must use the individual's MAGI-based income, as defined under § 435.603(e), for their
  MAGI-based household as defined under § 435.603(d) and (f), for § 435.552(f) and (g), and that the countable income
  under § 435.603(e) generally includes earned income as well as countable unearned income, so that States must take
  into account all of this income. The State chooses the options of § 435.603 under (d)(3), (f)(3)(iv), (f)(5), (h)(2)
  and (h)(3) that change the MAGI-based income or household used, and its option under (b) on counting a pregnant woman
  in the family size for which (d)(4) makes its subtraction, if that subtraction applies to the income used; where it
  has not chosen, no default is named, and the item on how the agency determines the monthly income says what each
  option gives without the State's choice. [monthly-income-counts-earned-and-countable-unearned-income] Preamble to 42
  CFR 435.552(f) and (g); 91 FR 33361
- The preamble says that under § 435.603(d) and (f) household income is the total income of everyone in the individual's
  household, and that, although the statute refers to the income of the individual, all Medicaid applicants and
  beneficiaries have their eligibility determined on an individual basis, and States must determine Medicaid financial
  eligibility using household income, which includes the income of every individual included in the individual's
  household. The preamble's "everyone" is bound by the exceptions § 435.603(d)(1) names in its opening words, "Except as
  provided in paragraphs (d)(2) through (d)(4) of this section", which the rows on § 435.603(d)(2) to (d)(4) in the
  topic on household income carry, from child-income-not-in-household-income-when-not-required-to-file to
  five-percentage-points-of-fpl-subtracted-for-highest-income-standard-group. The State chooses the options of § 435.603
  under (d)(3), (f)(3)(iv), (f)(5), (h)(2) and (h)(3) that change the MAGI-based income or household used, and its
  option under (b) on counting a pregnant woman in the family size for which (d)(4) makes its subtraction, if that
  subtraction applies to the income used; where it has not chosen, no default is named, and the item on how the agency
  determines the monthly income says what each option gives without the State's choice.
  [monthly-income-counts-income-of-everyone-in-the-household] Preamble to 42 CFR 435.552(f) and (g); 91 FR 33361
- The preamble says that under § 435.603(h) Medicaid financial eligibility is generally based on the current month at
  the point when eligibility is being determined, with certain options available to States, and that for § 435.552(f)
  and (g) CMS applies the requirement to use current monthly household income and family size in § 435.603(h) to the
  month the State is evaluating for community engagement, rather than to the month of application or renewal, so that
  States generally must evaluate the monthly income for the month or months of the review period; CMS implements this at
  § 435.552(f)(2) and (g)(2). The State chooses the options § 435.603(h) leaves to it, under (h)(2) and (h)(3); where it
  has not chosen, no default is named, and the items on § 435.603(h) below say what each gives.
  [monthly-income-taken-for-each-month-of-the-review-period] Preamble to 42 CFR 435.552(f)(2) and (g)(2); 91 FR
  33361-33362
## Budget periods, and reasonably predictable changes in income
The rows on § 435.603(h)(1) and (h)(2) name in their State elections, since the full review of increment 2.5b, the
State's option under § 435.603(b) on counting a pregnant woman in the family size of others in her household, on the
condition that (d)(4)'s subtraction applies to the income tested for community engagement, which is an open question in
the topic on household income; their items restate it. (Added 2026-12-13, the State's choice in the item on (h)(1); full
review 2026-12-13, rows R1-4.) (Corrected 2026-12-13: the item on (h)(2) said "Where the State has not chosen, the
paragraph names no default."; full review 2026-12-13, rows R1-4.)
- Under § 435.603(h)(1), on applicants and new enrollees, financial eligibility for Medicaid for applicants, and other
  individuals not receiving Medicaid benefits at the point at which eligibility for Medicaid is being determined, must
  be based on current monthly household income and family size. The State chooses whether, if § 435.603(d)(4)'s
  subtraction for the applicable family size applies to the income tested for community engagement, (b) counts a
  pregnant woman in the family size of others in her household as one person, as two persons or as herself plus the
  number of children she is expected to deliver; where it has not chosen, (b) names no default. The preamble applies
  this current monthly household income to the month the State evaluates for community engagement, not the month of
  application, in monthly-income-taken-for-each-month-of-the-review-period.
  [applicants-budget-period-current-monthly-household-income] 42 CFR 435.603(h)(1); eCFR 2026-12-04
- Under § 435.603(h)(2), on current beneficiaries, for individuals who have been determined financially-eligible for
  Medicaid using the MAGI-based methods of § 435.603, a State may elect in its State plan to base financial eligibility
  either on current monthly household income and family size or on income based on projected annual household income and
  family size for the remainder of the current calendar year. The State chooses between the two, and whether, if
  § 435.603(d)(4)'s subtraction for the applicable family size applies to the income tested for community engagement,
  (b) counts a pregnant woman in the family size of others in her household as one person, as two persons or as herself
  plus the number of children she is expected to deliver. Where the State has not chosen, the paragraph names no
  default, and (b) names none. Which income is used for a month assessed for community engagement where the State chose
  projected annual income is the open question "In a State that bases a current beneficiary's eligibility on projected
  annual household income, which income is used for a month assessed for community engagement?".
  [current-beneficiaries-budget-period-current-monthly-or-projected-annual] 42 CFR 435.603(h)(2); eCFR 2026-12-04
- Under § 435.603(h)(3), in determining current monthly or projected annual household income and family size under
  § 435.603(h)(1) or (h)(2), the agency may adopt a reasonable method to include a prorated portion of reasonably
  predictable future income, to account for a reasonably predictable increase or decrease in future income, or both, as
  evidenced by a signed contract for employment, a clear history of predictable fluctuations in income, or other clear
  indicia of such future changes in income. The State chooses whether to adopt such a method, and whether it accounts
  for an increase, a decrease or both. Where it has not chosen, no prorated future income is included (an inference from
  its "may adopt"), and the paragraph names no period over which income is prorated.
  [budget-period-may-include-reasonably-predictable-future-income] 42 CFR 435.603(h)(3); eCFR 2026-12-04
- The preamble says States have an existing option to use a reasonably predictable changes methodology when using
  MAGI-based methodologies to determine household income, the income used for demonstrating compliance under
  § 435.552(f) and (g): § 435.603(h)(3) permits States to adopt, through a State plan election, a reasonable method to
  account for reasonably predictable increases or decreases, or both, in future income to determine monthly income,
  which is particularly useful for averaging seasonal worker income over a period of up to 12 months, and which takes
  predictable future changes into account by including a prorated portion of reasonably predictable future income in the
  individual's monthly income to smooth out predictable fluctuations in income. The State chooses whether to adopt such
  a methodology and the period it uses; a State that does not use one takes a seasonal worker's average income over the
  preceding months, as the items on the seasonal average below say.
  [reasonably-predictable-changes-option-for-monthly-income] Preamble to 42 CFR 435.603(h)(3) and 435.552(f) and (g); 91
  FR 33362
## Income counted as hours of work
Two sources conflict here, for a State that holds information on a person's hours, such as their own statement, but no
documentation of them: for income-below-threshold-may-be-counted-as-work-hours, § 435.552(e)(2)(i) permits the
calculation where the agency "does not have documentation regarding the number of hours worked", and for
income-as-hours-only-below-threshold-without-information-on-hours, the preamble says it must only be used when the State
"does not have information regarding the number of hours worked"; this topic picks no side, and the conflict is the open
question "May a State calculate work hours from income when it has information on the hours a person worked but no
documentation of them?".
- The hours for work under § 435.552(a)(1), community service under (a)(2) and participating in a work program under
  (a)(3) must be determined separately and based on the time spent on the specific activity in the month.
  [work-service-and-program-hours-determined-separately] 42 CFR 435.552(e)(2); 91 FR 33471
- Under § 435.552(e)(2)(i), if the monthly income is less than the applicable Federal minimum wage requirement under 29
  U.S.C. 206(a)(1)(C) multiplied by 80 hours, and the agency does not have documentation regarding the number of hours
  worked, the agency may calculate the hours for work under § 435.552(a)(1) based on the monthly income as determined
  under § 435.552(f)(2), provided that the agency must use a reasonable method to allocate work hours between members of
  the household. Each of these binds: the monthly income is below the minimum wage times 80 hours, the agency has no
  documentation of the number of hours worked, the income is the monthly income determined under (f)(2), and the agency
  uses a reasonable method to allocate the work hours between members of the household. The State chooses whether to use
  this option and, if it does, its reasonable method of allocation; where it has not chosen, the hours for work are
  determined from the time spent on the activity in the month, under § 435.552(e)(2), and no hours are calculated from
  income (an inference from this paragraph's "may"). Whether a State may use the option when it has information on the
  hours a person worked but no documentation of them is the open question "May a State calculate work hours from income
  when it has information on the hours a person worked but no documentation of them?".
  [income-below-threshold-may-be-counted-as-work-hours] 42 CFR 435.552(e)(2)(i); 91 FR 33471
- Under § 435.552(e)(2)(ii), if the agency uses the option under § 435.552(e)(2)(i), the agency must calculate the hours
  for work by dividing the monthly income as determined under § 435.552(f)(2) by the applicable Federal minimum wage
  requirement under 29 U.S.C. 206(a)(1)(C). Where the State has not chosen that option, this paragraph does not apply.
  Whether the hours so calculated are rounded, and how, is an open question named at the start of this file.
  [income-as-work-hours-is-income-divided-by-federal-minimum-wage] 42 CFR 435.552(e)(2)(ii); 91 FR 33471
- Working answer, not published: Where the State uses the option of 42 CFR 435.552(e)(2)(i) to count income as hours of
  work, HourKeep shows hours calculated from income with the division in full, to two places, and adds to a month's
  logged total only the whole hours, rounding down, which gives the 52 hours the preamble's example credits for $380,
  resting on 42 CFR 435.552(e)(2)(ii) and the preamble at 91 FR 33363 alone. Where a part of an hour would decide
  whether a total reaches 80, it labels the total Conditional and says why. Next step: Log at least one more hour of
  another activity, if you can, for any month whose total reaches 80 only with a part of an hour from income, and ask
  the agency how it counts parts of an hour. Open question: Are the hours for work calculated from income under 42 CFR
  435.552(e)(2)(ii) rounded, and how?
## Reasonably predictable changes, and the seasonal average, in the preamble
- The preamble says that in a State with a reasonably predictable changes methodology the methodology is used to
  determine the monthly income for each month in its period, including the month or months of the review period the
  State is assessing to determine community engagement compliance. Such a methodology, in States that elect it, is an
  integral part of their MAGI-based methodologies, and therefore States must use it to determine monthly income when an
  individual has fluctuating income that is subject to the State's methodology. Where the State has not elected such a
  methodology, this does not apply. [predictable-changes-method-must-be-used-for-monthly-income-where-elected] Preamble
  to 42 CFR 435.603(h)(3) and 435.552(f)(2); 91 FR 33362
- The preamble says that, for the community engagement requirement, States with a MAGI-based reasonably predictable
  changes methodology for seasonal workers include a prorated portion of reasonably predictable future income in monthly
  income, added to stable or non-fluctuating income, if any, and this total average monthly income will effectively be
  the monthly income used to assess community engagement under section 1902(xx)(2)(G) of the Act, the average monthly
  income of seasonal workers. Its example is a person employed from April through September at $1,500 a month with no
  income the other 6 months, in a State that elects reasonably predictable increases and decreases over 12 months: the
  State uses the prorated MAGI-based monthly income, $750, to determine both financial eligibility and compliance with
  the community engagement requirement, whether the person applies in December or in July. In the preamble's examples of
  such States, the month's own prorated income and the average of the 6 months before it are one figure; which income is
  a seasonal worker's where they differ, or where the methodology does not reach their income, is the open question "In
  a State with a reasonably predictable changes methodology, which income is a seasonal worker's for a month assessed,
  where the prorated income of that month and the average of the prorated incomes of the 6 months before it differ, or
  where the methodology does not reach their income?". Where the State has not elected such a methodology, this does not
  apply, and a seasonal worker's average is the one over the 6 months preceding each month assessed.
  [prorated-income-is-the-monthly-income-for-seasonal-workers-where-elected] Preamble to 42 CFR 435.603(h)(3) and
  435.552(g); 91 FR 33362
- The preamble says most States currently elect the option to use a reasonable method to account for reasonably
  predictable changes, and among those most elect both increases and decreases in future income, while some account only
  for reasonably predictable future decreases. A MAGI-based reasonably predictable changes methodology applies broadly
  to all MAGI-based eligibility determinations, including for the adult group and applicable section 1115
  demonstrations, and must be used consistently and in the same manner for financial eligibility and for compliance with
  the community engagement requirement for applicable individuals. Where the State has not elected such a methodology,
  this does not apply. [predictable-changes-method-used-the-same-way-for-eligibility-and-compliance] Preamble to 42 CFR
  435.603(h)(3) and 435.552(f) and (g); 91 FR 33362
- The preamble says that if a State does not use a reasonably predictable changes methodology, then for the purpose of
  demonstrating community engagement for seasonal workers, the State would use the individual's average income over the
  preceding 6 months, as section 1902(xx)(2)(G) of the Act provides, and the preceding 6 months verified by the State
  would be the 6 months preceding a month of the review period for which the State is assessing compliance with the
  community engagement requirement. So the month assessed is not one of the 6 months averaged. The State chooses whether
  to use such a methodology and which months of the review period a person must show.
  [seasonal-average-is-the-6-months-before-the-month-assessed] Preamble to 42 CFR 435.552(g); 91 FR 33362-33363
- The preamble says that at renewal, in a State without a reasonably predictable changes methodology, the State will
  average the income for the 6 months preceding the month being assessed for compliance: for a seasonal worker whose
  review period spans July through December, the average income from January to June is used to assess July, from
  February to July to assess August, from March to August to assess September, and so on. The State will continue
  assessing each month in the review period until it either verifies compliance for the required number of months,
  including compliance on a different basis, through an activity or combination of activities, or by being deemed to
  have demonstrated community engagement because of an exception, or has assessed all the months in the review period.
  The State chooses whether to use such a methodology and how many months of the review period a person must show.
  [seasonal-average-at-renewal-taken-for-each-month-assessed] Preamble to 42 CFR 435.552(g); 91 FR 33363
## Income counted as hours of work, in the preamble
Two sources conflict here: the preamble's "information" in
income-as-hours-only-below-threshold-without-information-on-hours and § 435.552(e)(2)(i)'s "documentation" give
different answers for a State that holds information on a person's hours but no documentation of them, as the start of
the group on income counted as hours of work says; this topic picks no side, and the conflict is the open question "May
a State calculate work hours from income when it has information on the hours a person worked but no documentation of
them?".
- The preamble says that, under the option of § 435.552(e)(2)(i) and (ii), if the State verifies $380 in monthly income
  for an individual, short of the $580 a month of § 435.552(f) and (g) at a minimum wage of $7.25 an hour, then using
  the current Federal minimum wage of $7.25 the individual can be credited with having worked 52 hours for the month,
  $380 divided by $7.25, and would then need to participate in an additional 28 hours of community engagement activities
  to meet the requirement for the month. When this proxy approach results in work hours calculated as less than 80,
  those hours would then have to be combined with hours from another activity to meet the community engagement
  requirement. The option applies only where the agency has no documentation of the hours worked, and the hours are
  allocated between members of the household by a reasonable method, as
  income-below-threshold-may-be-counted-as-work-hours says. Where the State has not chosen the option, no hours are
  credited from income (an inference from (e)(2)(i)'s "may").
  [income-credited-as-work-hours-combined-with-other-activities] Preamble to 42 CFR 435.552(e)(2)(i) and (ii); 91 FR
  33363
- The preamble says States will be using the individual's MAGI-based income for their MAGI-based household when
  converting monthly income to hours worked. The option to use income to determine hours worked must only be used when
  the monthly income is less than the applicable Federal minimum wage multiplied by 80 hours and the State does not have
  information regarding the number of hours worked, and in these circumstances the State must use a reasonable method to
  allocate hours between members of the household. The State chooses whether to use the option and its method of
  allocation, which the preamble does not name; where it has not chosen, no hours are calculated from income (an
  inference from the regulation's "may"). [income-as-hours-only-below-threshold-without-information-on-hours] Preamble
  to 42 CFR 435.552(e)(2)(i); 91 FR 33363
