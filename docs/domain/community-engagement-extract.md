# Medicaid community engagement: the rule extract

This file holds the rules for Medicaid community engagement, the work requirement in Public Law 119-21 and the interim
final rule at 42 CFR 435.550 to 435.563, one row per rule, each with its citation, its stored source and the words the
source uses. It is the authority for community engagement in this repository: where an older analysis file or the
skill disagrees with a row, the row wins, and where a row disagrees with its stored source, the source wins.
Rows arrive a topic at a time, so a topic without a heading here has not been written yet.
Every check recorded here so far was made by an AI agent. No person has checked a row yet.
A row says what a rule is and where it comes from. Whether a requirement applies to a particular person, or whether
that person met it, is the agency's decision, and nothing here decides it.

## Notices of noncompliance and fair hearings

### send-notice-of-noncompliance

- Rule: When the State is unable to verify, as paragraph (b) defines it, that an applicable individual has met the
  requirement or is deemed to have met it, the State must give that individual the notice of noncompliance that
  paragraph (c) describes.
- Citation: 42 CFR 435.558(a)(1); 91 FR 39030
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:135 "Provide such individual with the notice of noncompliance described in paragraph (c) of this section"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:5 "Provide such individual with the notice of noncompliance described in paragraph (c) of this section"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:636 "provide such individual with the notice of noncompliance described in subparagraph (B)"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: A person who expects no notice before a denial or a disenrollment may not watch for one or answer it. The
  statute behind this paragraph is SSA 1902(xx)(6)(A)(i), added by Pub. L. 119-21, sec. 71119; the stored copy of the
  statute is a derived file whose origin was never recorded.

### notice-response-period

- Rule: The State must give the individual a period of 30 calendar days, beginning on the date the individual
  receives the notice of noncompliance, with receipt presumed under paragraph (c)(4) to be 5 days after the date on
  the notice unless the individual shows that they did not receive it within those 5 days, to make a satisfactory
  showing to the agency.
- Citation: 42 CFR 435.558(a)(2); 91 FR 39030
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:136 "a period of 30 calendar days beginning on the date on which such notice of noncompliance is received by the individual"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:6 "a period of 30 calendar days beginning on the date on which such notice of noncompliance is received by the individual"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:638 "a period of 30 calendar days, beginning on the date on which such notice of noncompliance is received by the individual"
- Tier: regulation
- State election: no
- Verified: 2026-10-19, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling
- Note: A window shown as longer than 30 days, or counted from a later day, leads a person to answer late. The statute
  is SSA 1902(xx)(6)(A)(ii)(I). The preamble says the 30 days cannot be stretched to match a longer renewal-form
  period: docs/domain/cms-2454-ifc/2026-11094.xml:2032 "cannot be extended to align with a longer period"
  (91 FR 33411). Whether the date of receipt is the first of the 30 calendar days is not said, and that is an open
  question. (Added 2026-10-19; full review 2026-10-19, cold reader b2.) what-matters-most.md section 12 lists the
  error "You get 30 days from the notice"; the correction is that the 30 calendar days begin on the date the person
  receives the notice, which paragraph (c)(4) presumes is 5 days after the date on the notice unless they show they
  did not receive it within those 5 days. Section 12's correction puts the total at about 35 days, a count that turns
  on the open question "Is the date a notice of noncompliance is received the first of the 30 calendar days to answer
  it?"; the deadline printed on the letter is the one to meet. (Added 2026-12-01; read in
  docs/domain/cms-2454-ifc/what-matters-most.md:773.)
- Corrected: 2026-10-19: the Rule said "with receipt fixed by paragraph (c)(4)"; full review 2026-10-19, cold reader
  b1, and read in docs/domain/sources/federal-register/C1-2026-11094.xml:174: paragraph (c)(4) presumes receipt 5
  days after the date on the notice unless the person shows they did not receive it within the 5-day period, so
  receipt is presumed and can be rebutted.

### showing-of-compliance-or-exception

- Rule: Within the 30 calendar days, the individual may make a satisfactory showing of compliance with the
  requirement, including, as applicable, by showing that they demonstrated or should be deemed to have demonstrated
  community engagement under § 435.553 or, if applicable, § 435.555, for each month required under the State plan.
- Citation: 42 CFR 435.558(a)(2)(i); 91 FR 39030
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:137 "Of compliance with such requirement"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:7 "Of compliance with such requirement"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:640 "make a satisfactory showing to the State of compliance with such requirement"
- Tier: regulation
- State election: yes; the state chooses whether it offers the short-term hardship exception under § 435.555, and the
  number of months required under its State plan; where it has not chosen, the showing is of compliance, or of being
  deemed to have demonstrated community engagement under § 435.553, and this paragraph sets no number of months
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment
- Note: Could go either way, so dangerous: leaving out the deemed route can lead a person who qualifies for an
  exception to stop answering, or to gather hours they need not show. That the hardship exception is a State's
  election rests on paragraph (c)(1)(vii): docs/domain/sources/federal-register/C1-2026-11094.xml:171 "For States
  that have elected to provide the short-term hardship exception under". What applies where a State has not elected
  it is inferred from that line and from "if applicable" in this paragraph. § 435.555(a) makes the exception a
  State's option in its own words, in state-may-elect-the-short-term-hardship-exception:
  docs/domain/cms-2454-ifc/2026-11094.xml:3700 "At State option". (Added 2026-11-14; read in
  docs/domain/cms-2454-ifc/2026-11094.xml:3700.) The months come from the State plan; this
  paragraph sets no number. The statute, SSA 1902(xx)(6)(A)(ii)(I)(aa), names deeming under its paragraph (3), whose
  subparagraph (B) is the optional exception for short-term hardship events, so the clause takes in that exception
  where the State plan or its waiver provides it. Whether a person met
  the requirement or should be deemed to have met it is the agency's determination.
- Corrected: 2026-11-14: the Note said "names deeming under its paragraph (3) and does not name a hardship exception
  in this clause"; read in docs/domain/hr1/119hr1enr-title7-part3.md:640, :590 and :608: the clause names paragraph
  (3), whose subparagraph (B) is the optional exception for short-term hardship events.

### showing-requirement-does-not-apply

- Rule: Within the 30 calendar days, the individual may instead make a satisfactory showing that the requirement does
  not apply to them because they do not meet the definition of applicable individual under § 435.551, including by
  meeting the criteria for one or more of the categories of a specified excluded individual at § 435.554.
- Citation: 42 CFR 435.558(a)(2)(ii); 91 FR 39030
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:138 "That such requirement does not apply to such individual"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:8 "That such requirement does not apply to such individual"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:642 "make a satisfactory showing to the State that such requirement does not apply to such individual"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: A person told they can only show hours may not raise an exclusion that would keep them covered. The statute is
  SSA 1902(xx)(6)(A)(ii)(I)(bb). Whether a person is an applicable individual or a specified excluded individual is
  the agency's determination.

### coverage-continues-during-noncompliance

- Rule: The State must continue to furnish Medicaid for an enrolled beneficiary until the individual is determined
  ineligible consistent with § 435.930(b).
- Citation: 42 CFR 435.558(a)(3); 91 FR 39030
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:139 "Continue to furnish Medicaid for an enrolled beneficiary until the individual is determined ineligible"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:9 "Continue to furnish Medicaid for an enrolled beneficiary until the individual is determined ineligible"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: A person told coverage stops when the notice arrives may stop using care they still have, or treat the case
  as lost and not answer. The statute's own words run only to the 30-day period:
  docs/domain/hr1/119hr1enr-title7-part3.md:644 "continue to provide such individual with medical assistance during
  such 30-calendar-day period" (SSA 1902(xx)(6)(A)(ii)(II)). The regulation's words run to the determination of
  ineligibility under § 435.930(b), which is not stored and was not read for this row.

### unable-to-verify-at-application

- Rule: At application, the agency is unable to verify compliance when, after reviewing the information the
  individual gave at application and the reliable information available to the State, it does not have sufficient
  information to determine that the individual has demonstrated or is deemed to have demonstrated community
  engagement for the number of months required under the State plan.
- Citation: 42 CFR 435.558(b)(1); 91 FR 39030-39031
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:146 "At application, the agency is unable to verify compliance"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:11 "At application, the agency is unable to verify compliance"
- Tier: regulation
- State election: yes; the state chooses the number of months required under its State plan, one, two or three
  consecutive months under § 435.556(a)(1); where it has not chosen, this paragraph sets no number, and
  § 435.556(a)(1) sets none beyond at least one month and not more than 3
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment
- Note: A person told no notice comes at application may not answer one that does. The paragraph starts on
  91 FR 39030 and ends on 39031, after the page marker at C1-2026-11094.xml:147. The range of months a State plan may
  require at application, at least one but not more than 3 consecutive months immediately preceding the month of
  application, is § 435.556(a)(1)'s, in applicant-shows-one-to-three-consecutive-months-before-application.
- Corrected: 2026-12-01: the State election said "the state chooses the number of months required under its State
  plan; where it has not chosen, this paragraph sets no number", and the Note said "The range of months a State plan
  may require is in § 435.556, which was not read for this row."; the row on § 435.556(a)(1) written in increment
  2.7a, applicant-shows-one-to-three-consecutive-months-before-application, gives the range of months a State plan
  may require at application; read in docs/domain/cms-2454-ifc/2026-11094.xml:3792.

### accept-applicant-declaration-of-noncompliance

- Rule: The preamble says States may follow long-standing policy to accept an applicant's declaration under penalty
  of perjury on the application that demonstrates they do not meet eligibility criteria, without conducting
  additional verification. So, at application, a State may accept the declaration on the application without
  further verification and be considered to have verified the applicant's noncompliance with the community
  engagement requirement when an applicable individual provides information on the application that they do not
  meet the requirement during the review period under § 435.556(a)(1).
- Citation: Preamble to 42 CFR 435.558(b)(1); 91 FR 33411
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2027 "States may follow long-standing policy to accept an applicant's declaration under penalty of perjury on the application"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2027 "a State may accept the declaration on the application without further verification and be considered to have verified the applicant's noncompliance"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2027 "provides information on the application that they do not meet the requirement during the review period under"
- Tier: preamble
- State election: yes; the state chooses whether to accept an applicant's declaration on the application without
  further verification; where it has not chosen, the preamble sets no default, and unable-to-verify-at-application
  says when the agency is unable to verify
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: Could go either way, so dangerous: an applicant who thinks a no on the application will be checked further
  may wait for a request that never comes, and one who thinks it settles everything may not answer a notice that
  does come. The preamble's limits stay in the Rule: a State option ("may"), at application only, for an applicable
  individual, and only for the review period under § 435.556(a)(1), the one to three consecutive months
  immediately preceding the month of application that the State plan specifies, in
  applicant-shows-one-to-three-consecutive-months-before-application. The line does
  not say whether a notice of noncompliance still follows, and it says nothing that removes the information on
  hearing rights the agency must give when it denies a claim for eligibility (hearing-rights-at-denial-or-action).
  The line sits on 91 FR 33411, between the page markers at 2026-11094.xml:2020 and :2036. The derived
  2026-11094.txt holds the same paragraph at :2131; the row cites the verbatim XML. Whether an applicant's answers
  show they did not meet the requirement is the agency's determination.
- Corrected: 2026-12-01: the Note said "only for the review period under § 435.556(a)(1), which was not read for
  this row."; the row on § 435.556(a)(1) written in increment 2.7a,
  applicant-shows-one-to-three-consecutive-months-before-application, gives that review period; read in
  docs/domain/cms-2454-ifc/2026-11094.xml:3792.

### renewal-notice-with-renewal-form

- Rule: At renewal, where paragraph (b)(2)(i) is the alternative that applies, the agency is unable to verify
  compliance when it does not have sufficient information to determine that the individual has demonstrated or is
  deemed to have demonstrated community engagement for the number of months required under the State plan, after the
  reliable information available to the State accessed at renewal consistent with § 435.916(a)(2) is not sufficient
  to verify compliance with the community engagement requirement.
- Citation: 42 CFR 435.558(b)(2)(i); 91 FR 39031
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:150 "has demonstrated or is deemed to have demonstrated community engagement for the number of months required under the State plan, after"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:12 "has demonstrated or is deemed to have demonstrated community engagement for the number of months required under the State plan, after"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:151 "Reliable information available to the State accessed at renewal"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:13 "Reliable information available to the State accessed at renewal"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2029 "The State must document its selected option in the State plan."
- Tier: regulation
- State election: yes; the state chooses between this option and renewal-notice-after-renewal-form-period, and
  records its choice in its State plan, and it chooses the number of months required under its State plan; where it
  has not chosen, no stored source says which option applies, and that is an open question, and this paragraph sets
  no number of months
- Verified: 2026-10-19, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment; CMS guidance
- Note: A person told the State is unable to verify only once a renewal form comes back may not answer a notice of
  noncompliance that comes before then. Paragraph (b)(2) joins its two alternatives with "or". That the State
  selects one and documents it in its State plan is the preamble's (2026-11094.xml:2029, 91 FR 33411), which the
  State election carries; the Rule rests on the regulation's text alone. When the notice goes out under this
  alternative is the preamble's, in notice-sent-with-renewal-form. The preamble (91 FR 33411) calls this Option 1;
  SMD 26-001 uses the same name for an unrelated transition path, so this row is named by what it does. The words on
  the State plan's months are the lead-in of paragraph (b)(2), at C1-2026-11094.xml:150, which applies to both
  (b)(2) options.

### notice-sent-with-renewal-form

- Rule: The preamble says that, under the option at § 435.558(b)(2)(i), when the reliable information available to
  the State accessed at renewal is not sufficient to verify compliance with the community engagement requirement, the
  State is considered unable to verify compliance and must provide the beneficiary the notice of noncompliance under
  § 435.558(c) concurrently with the pre-populated renewal form provided under § 435.916(a)(3).
- Citation: Preamble to 42 CFR 435.558(b)(2)(i); 91 FR 33411
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2031 "must provide the beneficiary the notice of noncompliance under"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2031 "concurrently with the pre-populated renewal form provided under"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2029 "The State must document its selected option in the State plan."
- Tier: preamble
- State election: yes; the state chooses between renewal-notice-with-renewal-form and
  renewal-notice-after-renewal-form-period, and records its choice in its State plan; where it has not chosen, no
  stored source says which applies, and that is an open question
- Verified: 2026-10-19, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment
- Note: A person told a second 30-day window follows the renewal form may wait for it, and under this option there
  is none. The preamble says the 30 days cannot be extended to match a longer renewal-form period:
  docs/domain/cms-2454-ifc/2026-11094.xml:2032 "cannot be extended to align with a longer period". The regulation
  text of § 435.558(b)(2)(i) says only when the agency is unable to verify, in renewal-notice-with-renewal-form; that
  the notice goes with the form is the preamble's. Lines 2029 to 2032 sit on 91 FR 33411, between the page markers at
  :2020 and :2036. The preamble calls this Option 1. § 435.916(a)(3) was not read for this row.

### renewal-notice-after-renewal-form-period

- Rule: At renewal, where paragraph (b)(2)(ii) is the alternative that applies, the agency is unable to verify
  compliance when it does not have sufficient information to determine that the individual has demonstrated or is
  deemed to have demonstrated community engagement for the number of months required under the State plan, after the
  renewal form provided to the beneficiary in accordance with § 435.916(a)(3), for those whose eligibility cannot be
  renewed based on reliable information under § 435.916(a)(2), is not returned or the information returned on the
  renewal form is not sufficient to verify compliance with community engagement.
- Citation: 42 CFR 435.558(b)(2)(ii); 91 FR 39031
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:150 "has demonstrated or is deemed to have demonstrated community engagement for the number of months required under the State plan, after"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:12 "has demonstrated or is deemed to have demonstrated community engagement for the number of months required under the State plan, after"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:152 "is not returned or the information returned on the renewal form is not sufficient"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:14 "is not returned or the information returned on the renewal form is not sufficient"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2029 "The State must document its selected option in the State plan."
- Tier: regulation
- State election: yes; the state chooses between this option and renewal-notice-with-renewal-form, and records its
  choice in its State plan, and it chooses the number of months required under its State plan; where it has not
  chosen, no stored source says which option applies, and that is an open question, and this paragraph sets no
  number of months
- Verified: 2026-10-19, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment; CMS guidance
- Note: Could go either way, so dangerous: a person told this alternative applies where the State uses the other may
  not answer a notice of noncompliance that comes with the renewal form, and a person on this alternative told the
  State's own information settles it may answer before the State is unable to verify. Paragraph (b)(2) joins its two
  alternatives with "or". That the State selects one and documents it in its State plan is the preamble's
  (2026-11094.xml:2029, 91 FR 33411), which the State election carries; the Rule rests on the regulation's text
  alone. The regulation says "after"; the preamble says a State is unable to verify under this option "only after
  providing the pre-populated renewal form" (2026-11094.xml:2035, 91 FR 33411). When the notice goes out under this
  alternative, and the two periods that gives a person, are the preamble's, in notice-sent-after-renewal-form-period
  and renewal-form-and-notice-give-two-periods, and the preamble's limit on when the notice is owed is in
  no-noncompliance-notice-when-other-factors-unanswered. The preamble calls this Option 2. No federal default between
  the two options exists in any stored source. The words on the State plan's months are the lead-in of paragraph
  (b)(2), at C1-2026-11094.xml:150.

### notice-sent-after-renewal-form-period

- Rule: The preamble says that, under the option at § 435.558(b)(2)(ii), the State would send the notice of
  noncompliance to the beneficiary after the time allotted by the State under § 435.916(a)(3) to return the renewal
  form or, if earlier, after the individual has returned their renewal form without sufficient information to verify
  that the individual demonstrated community engagement, met an exception, or is excluded from the requirement.
- Citation: Preamble to 42 CFR 435.558(b)(2)(ii); 91 FR 33412
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2038 "the State would send the notice of noncompliance to the beneficiary after the time allotted"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2038 "or, if earlier, after the individual has returned their renewal form without sufficient information"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2029 "The State must document its selected option in the State plan."
- Tier: preamble
- State election: yes; the state chooses between renewal-notice-with-renewal-form and
  renewal-notice-after-renewal-form-period, and records its choice in its State plan; where it has not chosen, no
  stored source says which applies, and that is an open question
- Verified: 2026-10-19, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment
- Note: Could go either way, so dangerous: a person promised this option where the State uses the other waits for a
  notice that already came, and a person on this option told there is one window may rush. The preamble (91 FR 33412)
  limits when the notice is owed under this option: docs/domain/cms-2454-ifc/2026-11094.xml:2039 "the State is only
  required to send the notice of noncompliance if compliance with the community engagement requirement is the only
  factor of eligibility that remains". Where other factors remain, the same line says the State must give notice and
  fair hearing rights under § 435.917(b) and part 431 subpart E before a procedural disenrollment, as
  no-noncompliance-notice-when-other-factors-unanswered says. The regulation text of § 435.558(b)(2)(ii) says only
  when the agency is unable to verify, in renewal-notice-after-renewal-form-period; when the notice goes out is the
  preamble's. Line 2038 sits on 91 FR 33412, after the page marker at :2036. The preamble calls this Option 2.
  §§ 435.916(a)(3) and 435.917(b) were not read for this row.

### renewal-form-and-notice-give-two-periods

- Rule: The preamble says that a State selecting the option at § 435.558(b)(2)(ii) would need to account for the
  additional time it would take to complete renewals, because the State is providing two separate periods of at
  least 30 calendar days for the individual to provide information with the pre-populated renewal form and the
  noncompliance notice.
- Citation: Preamble to 42 CFR 435.558(b)(2)(ii); 91 FR 33412
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2053 "a State selecting this option would need to account for the additional time it would take to complete renewals"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2053 "two separate periods of at least 30-calendar days"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2029 "The State must document its selected option in the State plan."
- Tier: preamble
- State election: yes; the state chooses between renewal-notice-with-renewal-form and
  renewal-notice-after-renewal-form-period, and records its choice in its State plan; where it has not chosen, no
  stored source says which applies, and that is an open question
- Verified: 2026-10-19, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment
- Note: Could go either way, so dangerous: a person on this option told there is one window may rush, or may answer
  the renewal form and then miss the notice of noncompliance and its own 30 days. The preamble also says, at the
  same line, that States must complete the whole renewal, noncompliance procedures included, by the end of the
  eligibility period: docs/domain/cms-2454-ifc/2026-11094.xml:2053 "States must complete the entire renewal process,
  including the noncompliance procedures, by the end of the". The regulation text of § 435.558(b)(2)(ii) does not
  state the two periods; they are the preamble's. Line 2053 sits on 91 FR 33412, between the page markers at :2036
  and :2074. The preamble calls this Option 2.

### no-noncompliance-notice-when-other-factors-unanswered

- Rule: The preamble says that, in a State that chose renewal-notice-after-renewal-form-period, the State is only
  required to send the notice of noncompliance if compliance with the community engagement requirement is the only
  factor of eligibility that remains to be verified after the time allotted for the beneficiary to return the
  renewal form has elapsed. A State does not need to send the noncompliance notice where it must request
  information on the pre-populated renewal form related to multiple factors of eligibility, and the individual does
  not return their form or returns it without all the necessary information for eligibility criteria other than
  community engagement. In this case, the State must provide notice and fair hearing rights consistent with
  § 435.917(b) and part 431 Subpart E before disenrolling the individual for procedural reasons, and States should
  also inform such individuals that, if they later return their renewal form during the reconsideration period under
  § 435.916(a)(3)(iii), their eligibility may be reconsidered, and how they may demonstrate community engagement
  during the reconsideration period.
- Citation: Preamble to 42 CFR 435.558(b)(2)(ii); 91 FR 33412
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2039 "the State is only required to send the notice of noncompliance if compliance with the community engagement requirement is the only factor of eligibility that remains to be verified"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2039 "A State does not need to send the noncompliance notice in instances where"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2039 "before disenrolling the individual for procedural reasons"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2039 "if they later return their renewal form"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2051 "do not apply in this scenario because the State does not have sufficient information"
- Tier: preamble
- State election: yes; the state chooses between renewal-notice-with-renewal-form and
  renewal-notice-after-renewal-form-period, and records its choice in its State plan; where it has not chosen, no
  stored source says which applies, and that is an open question
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment
- Note: Could go either way, so dangerous: a person who waits for a notice of noncompliance that this carve-out
  removes may lose coverage for procedural reasons without one, and a person told that no protection remains may not
  ask for a fair hearing or use reconsideration. The preamble's two scenarios under this option show the line. In
  Scenario 1, where community engagement is the only factor the form asks about, the State must follow the
  § 435.558(a) procedures, beginning with the notice: docs/domain/cms-2454-ifc/2026-11094.xml:2045 "the State must
  follow the community engagement noncompliance procedures at". In Scenario 2, where the form also asks about State
  residency and the residency information is not returned, the § 435.558(a) procedures do not apply and the State
  disenrolls for procedural reasons at the end of the eligibility period, with notice and fair hearing rights
  (:2051). The regulation text of § 435.558(b)(2)(ii) does not state this limit; it is the preamble's. Lines 2039,
  2045 and 2051 sit on 91 FR 33412, between the page markers at :2036 and :2074. §§ 435.917(b) and
  435.916(a)(3)(iii) were not read for this row; reconsideration-after-disenrollment covers § 435.558(f). Whether
  community engagement is the only factor left to verify for a person is the agency's determination.

### more-frequent-check-notice-after-data-check

- Rule: If applicable, as part of the more frequent verification of compliance under § 435.557(d), and where
  paragraph (b)(3)(i) is the alternative that applies, the agency is unable to verify compliance when it does not
  have sufficient information to determine that the individual has demonstrated or is deemed to have demonstrated
  community engagement for the number of months required under the State plan after accessing reliable information
  in accordance with § 435.557(d) and that information is not sufficient.
- Citation: 42 CFR 435.558(b)(3)(i); 91 FR 39031
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:153 "has demonstrated or is deemed to have demonstrated community engagement for the number of months required under the State plan after"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:15 "has demonstrated or is deemed to have demonstrated community engagement for the number of months required under the State plan after"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:154 "and information is not sufficient; or"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:16 "and information is not sufficient; or"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:153 "as part of the more frequent verification of compliance under"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2068 "the State may select one of two options, similar to those provided at renewal"
- Tier: regulation
- State election: yes; the state chooses whether to verify more often than at renewal and, if it does, between this
  option and more-frequent-check-notice-after-information-request, and it chooses the number of months required
  under its State plan; where it has not chosen, neither option applies to a State that does not verify more often,
  and for one that does, no stored source says which applies, an open question, and this paragraph sets no number of
  months
- Verified: 2026-10-19, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment
- Note: A person told the State must ask them for information first may not treat a notice of noncompliance that
  follows the State's own check as the notice, with its 30 days. No renewal form is involved in paragraph (b)(3).
  Paragraph (b)(3) joins its two alternatives with "or". That the State selects one is the preamble's
  (2026-11094.xml:2068, 91 FR 33412), which the State election carries; the Rule rests on the regulation's text
  alone. That no separate request for information comes before the notice under this alternative is the preamble's,
  in no-separate-request-before-notice-after-data-check. The preamble calls this Option 1 for paragraph (b)(3). The
  words on the State plan's months are the lead-in of paragraph (b)(3), at C1-2026-11094.xml:153.

### no-separate-request-before-notice-after-data-check

- Rule: The preamble says that, under the option at § 435.558(b)(3)(i), when the State is considered unable to verify
  compliance it must provide the beneficiary the notice of noncompliance under § 435.558(c); that the associated
  30-calendar day period for the beneficiary to make a satisfactory showing of compliance fulfills the requirement in
  § 435.952(d) to seek additional information from an individual before terminating eligibility on the basis of
  reliable information received by the State; and that the State does not need to send a separate request for
  information prior to sending the notice of noncompliance under this option.
- Citation: Preamble to 42 CFR 435.558(b)(3)(i); 91 FR 33412
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2070 "must provide the beneficiary the notice of noncompliance under"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2070 "fulfills the requirement in"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2070 "The State does not need to send a separate request for information prior to sending the notice"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2068 "the State may select one of two options, similar to those provided at renewal"
- Tier: preamble
- State election: yes; the state chooses whether to verify more often than at renewal and, if it does, between
  more-frequent-check-notice-after-data-check and more-frequent-check-notice-after-information-request; where it has
  not chosen, neither applies to a State that does not verify more often, and for one that does, no stored source
  says which applies, an open question
- Verified: 2026-10-19, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment
- Note: A person told a request for information comes first may not treat the first letter as the notice with its
  30 days. The regulation text of § 435.558(b)(3)(i) says only when the agency is unable to verify, in
  more-frequent-check-notice-after-data-check; that no separate request comes first is the preamble's. Lines 2068
  and 2070 sit on 91 FR 33412, between the page markers at :2036 and :2074. The preamble calls this Option 1 for
  paragraph (b)(3). § 435.952(d) is not stored and was not read for this row.

### more-frequent-check-notice-after-information-request

- Rule: If applicable, as part of the more frequent verification of compliance under § 435.557(d), and where
  paragraph (b)(3)(ii) is the alternative that applies, the agency is unable to verify compliance when it does not
  have sufficient information to determine that the individual has demonstrated or is deemed to have demonstrated
  community engagement for the number of months required under the State plan after accessing reliable information
  in accordance with § 435.557(d) and following the State's procedures under § 435.952(d) to request information
  from the individual, when the requested information is not returned or the information returned is not
  sufficient.
- Citation: 42 CFR 435.558(b)(3)(ii); 91 FR 39031
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:153 "has demonstrated or is deemed to have demonstrated community engagement for the number of months required under the State plan after"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:15 "has demonstrated or is deemed to have demonstrated community engagement for the number of months required under the State plan after"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:155 "to request information from the individual, when the requested information is not returned"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:17 "to request information from the individual, when the requested information is not returned"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2068 "the State may select one of two options, similar to those provided at renewal"
- Tier: regulation
- State election: yes; the state chooses between this option and more-frequent-check-notice-after-data-check, if it
  verifies more often than at renewal, and it chooses the number of months required under its State plan; where it
  has not chosen, no stored source says which applies, an open question, and this paragraph sets no number of months
- Verified: 2026-10-19, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment
- Note: Could go either way, so dangerous: promising this option where the State uses the other leads a person to
  treat the notice as a mere request, and the reverse leads them to rush a request. Paragraph (b)(3) joins its two
  alternatives with "or". That the State selects one is the preamble's (2026-11094.xml:2068, 91 FR 33412), which the
  State election carries; the Rule rests on the regulation's text alone. That the notice of noncompliance follows a
  request that is not answered, or not answered sufficiently, is the preamble's, in
  notice-after-unanswered-information-request. The preamble calls this Option 2 for paragraph (b)(3). § 435.952(d)
  is not stored and was not read for this row. The words on the State plan's months are the lead-in of paragraph
  (b)(3), at C1-2026-11094.xml:153.

### notice-after-unanswered-information-request

- Rule: The preamble says that, under the option at § 435.558(b)(3)(ii), once the State has followed its existing
  procedures under § 435.952(d) to request information from the individual, if the beneficiary does not respond to
  this request for information or does not provide sufficient information to demonstrate compliance with community
  engagement, the State must send the notice of noncompliance to the beneficiary and provide the associated
  30-calendar period for the beneficiary to make a satisfactory showing.
- Citation: Preamble to 42 CFR 435.558(b)(3)(ii); 91 FR 33412-33413
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2073 "following the State's existing procedures under"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2073 "If the beneficiary does not respond to this request for information or does not provide sufficient information to demonstrate compliance with community engagement"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2073 "the State must send the notice of noncompliance to the"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2075 "beneficiary and provide the associated 30-calendar period for the beneficiary to make a satisfactory showing."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2068 "the State may select one of two options, similar to those provided at renewal"
- Tier: preamble
- State election: yes; the state chooses whether to verify more often than at renewal and, if it does, between
  more-frequent-check-notice-after-data-check and more-frequent-check-notice-after-information-request; where it has
  not chosen, neither applies to a State that does not verify more often, and for one that does, no stored source
  says which applies, an open question
- Verified: 2026-10-19, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment
- Note: Could go either way, so dangerous: a person told the notice comes straight after the State's own check, where
  the State uses this option, may treat the request for information as the notice and answer it as if the 30 days
  had begun, and a person told a request always comes first may treat the notice as a mere request. The regulation
  text of § 435.558(b)(3)(ii) says only when the agency is unable to verify, in
  more-frequent-check-notice-after-information-request; that the notice follows is the preamble's. Line 2073 sits on
  91 FR 33412 and line 2075 on 91 FR 33413, either side of the page marker at :2074. The preamble calls this Option 2
  for paragraph (b)(3). § 435.952(d) is not stored and was not read for this row.

### notice-says-how-to-show-compliance

- Rule: The notice of noncompliance must include a clear statement of how to make a satisfactory showing of
  compliance with the requirement, including which month or months will be assessed by the State in accordance with
  § 435.556(a), how to show the individual demonstrated community engagement under § 435.552, and how to show the
  individual should be deemed to have demonstrated community engagement as specified at § 435.553 or, if applicable,
  § 435.555.
- Citation: 42 CFR 435.558(c)(1)(i)(A)-(C); 91 FR 39031
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:161 "Must include clear statements containing the following information"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:162 "How to make a satisfactory showing of compliance with the community engagement requirement, including:"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:163 "Which month(s) will be assessed by the State"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:164 "How to show the individual demonstrated community engagement under"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:165 "How to show the individual should be deemed to have demonstrated community engagement"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:20 "How to make a satisfactory showing of compliance with the community engagement requirement, including:"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:21 "Which month(s) will be assessed by the State"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:654 "how such individual may make a satisfactory showing of compliance with such requirement"
- Tier: regulation
- State election: yes; the state chooses whether it offers the short-term hardship exception under § 435.555, the
  number of months required under its State plan within the limits of § 435.556(a), whether to verify more often
  than at renewal under § 435.557(d), which sets the period an enrollee's months are assessed in, and what § 435.552
  and the provisions it brings in leave to it, such as which activities qualify as community service, as the State
  election fields of the rows on § 435.552 and § 435.556(a) name; where it has not chosen, the statement covers
  deeming as specified at § 435.553, this paragraph sets no number of months, an enrollee's months are assessed in
  the period enrollee-review-period-at-renewal-without-more-frequent-checks gives, and what applies under § 435.552
  is what those rows say
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; CMS guidance; state plan amendment
- Note: A person not told which months are assessed may document the wrong months and fail. The statute's notice
  paragraph, SSA 1902(xx)(6)(B)(i), asks for information on how to make a satisfactory showing of compliance; the
  assessed months and the routes in (A) to (C) are the regulation's. What § 435.556(a) says about the months is in
  its rows: applicant-shows-one-to-three-consecutive-months-before-application for an applicant, and
  enrollee-shows-one-or-more-months-whether-or-not-consecutive for an enrollee, with the periods of
  enrollee-review-period-at-renewal-without-more-frequent-checks, enrollee-review-period-with-more-frequent-checks and
  review-period-on-becoming-applicable-after-change-in-circumstances. That the hardship exception is a State's
  election rests on paragraph (c)(1)(vii), and what applies where a State has not elected it is inferred from that
  paragraph and from "if applicable". § 435.555(a) makes the exception a State's option in its own words, in
  state-may-elect-the-short-term-hardship-exception: docs/domain/cms-2454-ifc/2026-11094.xml:3700 "At State option".
  (Added 2026-11-14; read in docs/domain/cms-2454-ifc/2026-11094.xml:3700.) CMS guidance is
  a trigger because the 2026-10-16 research found no CMS model notice of noncompliance (research L6, finding 1).
  Whether a person met the requirement or should be deemed to have met it is the agency's determination.
- Corrected: 2026-12-01: the State election said "the state chooses whether it offers the short-term hardship
  exception under § 435.555, and the number of months required under its State plan; where it has not chosen, the
  statement covers deeming as specified at § 435.553, and this paragraph sets no number of months"; the rows on
  § 435.552 written in increment 2.4 show that how to show community engagement under § 435.552, which (B) names,
  turns on choices § 435.552 leaves to the State; read in docs/domain/sources/federal-register/C1-2026-11094.xml:164
  and docs/domain/cms-2454-ifc/2026-11094.xml:3572 and :477.
- Corrected: 2026-12-01: the State election said "the number of months required under its State plan, and what
  § 435.552 and the provisions it brings in leave to it" and "as the State election fields of the rows on § 435.552
  name; where it has not chosen, the statement covers deeming as specified at § 435.553, this paragraph sets no
  number of months, and what applies", and the Note said "What § 435.556(a) says about the months was not read for
  this row."; the rows on § 435.556(a) written in increment 2.7a show that which months are assessed in accordance
  with § 435.556(a), which (A) names, turns on the number of months the State plan specifies within that paragraph's
  limits and on whether the State verifies more often under § 435.557(d); read in
  docs/domain/sources/federal-register/C1-2026-11094.xml:163 and docs/domain/cms-2454-ifc/2026-11094.xml:3792, :3796,
  :3798 and :3799.

### notice-says-how-to-show-not-applicable

- Rule: The notice of noncompliance must include a clear statement of how to make a satisfactory showing that the
  requirement does not apply to the individual, on the basis that the individual does not meet the definition of an
  applicable individual at § 435.551, including because the individual meets the criteria for one or more of the
  categories of a specified excluded individual under § 435.554.
- Citation: 42 CFR 435.558(c)(1)(ii); 91 FR 39031
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:166 "How to make a satisfactory showing that the community engagement requirement does not apply to the individual"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:24 "How to make a satisfactory showing that the community engagement requirement does not apply to the individual"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:654 "make a satisfactory showing that such requirement does not apply to such individual"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; CMS guidance
- Note: A person not told that an exclusion can be shown may not claim one. The statute is SSA 1902(xx)(6)(B)(i).
  Whether a person is an applicable individual or a specified excluded individual is the agency's determination.

### notice-states-the-deadline

- Rule: The notice of noncompliance must include a clear statement of the deadline for providing the information
  under paragraph (c)(1)(i) or (ii) to the State.
- Citation: 42 CFR 435.558(c)(1)(iii); 91 FR 39031
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:167 "The deadline for providing the information under paragraph (c)(1)(i) or (ii) of this section to the State"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:25 "The deadline for providing the information under paragraph (c)(1)(i) or (ii) of this section to the State"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; CMS guidance
- Note: A missing or misread deadline leads a person to answer late. The paragraph does not say how the deadline is
  to be written. The period for the showing is set by paragraph (a)(2), in notice-response-period, and counts from
  receipt, which paragraph (c)(4) presumes is 5 days after the date on the notice unless the person shows that they
  did not receive it within those 5 days, in
  notice-presumed-received-after-5-days. The statute's notice paragraph, SSA 1902(xx)(6)(B), names no deadline; this
  item is the regulation's.
- Corrected: 2026-10-19: the Note said "which paragraph (c)(4) fixes"; full review 2026-10-19, cold reader b1, and read
  in docs/domain/sources/federal-register/C1-2026-11094.xml:174: receipt under paragraph (c)(4) is presumed and can be
  rebutted.

### notice-says-how-to-submit

- Rule: The notice of noncompliance must include a description of how the information under paragraph (c)(1)(i) or
  (ii) may be submitted to the State through any of the modalities described in § 435.907(a).
- Citation: 42 CFR 435.558(c)(1)(iv); 91 FR 39031
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:168 "may be submitted to the State through any of the modalities described in"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:26 "may be submitted to the State through any of the modalities described in"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; CMS guidance
- Note: A person told of one route only, such as online, may not send the information when that route fails them.
  This row carries only the cross-reference and says nothing about which modalities § 435.907(a) lists. A derived copy
  of § 435.907, eCFR as of 2026-08-13, is stored at docs/domain/supporting-regs/42cfr-supporting-sections.txt from
  line 359; it was not read for this row. The statute's notice paragraph, SSA 1902(xx)(6)(B), does not name
  modalities; this item is the regulation's.

### notice-says-consequences-including-premium-tax-credit

- Rule: The notice of noncompliance must include a description of the consequences of noncompliance with the
  requirement and of failure to respond to the notice of noncompliance, for Medicaid eligibility and for eligibility
  for advance payments of the premium tax credit (APTC) and the premium tax credit (PTC) used to pay for coverage
  through a Health Insurance Exchange.
- Citation: 42 CFR 435.558(c)(1)(v); 91 FR 39031
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:169 "A description of the consequences of noncompliance with the community engagement requirement and failure to respond to the notice of noncompliance"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:169 "eligibility for advance payments of the premium tax credit (APTC) and the premium tax credit (PTC)"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:27 "A description of the consequences of noncompliance with the community engagement requirement and failure to respond to the notice of noncompliance"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; CMS guidance
- Note: A person not told they could also lose help paying for Exchange coverage may let the notice go and lose both.
  The statute's notice paragraph, SSA 1902(xx)(6)(B), does not list consequences. The statute's tie to the premium
  tax credit is SSA 1902(xx)(7)(B): docs/domain/hr1/119hr1enr-title7-part3.md:662 "shall be deemed to be eligible for
  minimum essential coverage". What that means for any one person's credit is not something this row says.

### notice-says-how-to-reapply

- Rule: The notice of noncompliance must include a clear statement of how the individual may reapply for medical
  assistance under the State plan (or a waiver of such plan) if the individual's application is denied or the
  individual is disenrolled from coverage under the State plan or waiver, as applicable.
- Citation: 42 CFR 435.558(c)(1)(vi); 91 FR 39031
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:170 "How such individual may reapply for medical assistance"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:28 "How such individual may reapply for medical assistance"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:656 "how such individual may reapply for medical assistance under the State plan"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; CMS guidance
- Note: A person who thinks a denial is final may not reapply. Paragraph (e) bars any restriction on reapplying, in
  no-restriction-on-reapplying. The statute is SSA 1902(xx)(6)(B)(ii).

### notice-gives-hardship-information-where-elected

- Rule: For States that have elected to provide the short-term hardship exception under § 435.555, the notice of
  noncompliance must include the information about short-term hardship events described in § 435.555(c).
- Citation: 42 CFR 435.558(c)(1)(vii); 91 FR 39031
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:171 "For States that have elected to provide the short-term hardship exception under"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:171 "the information about short-term hardship events described in"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:29 "For States that have elected to provide the short-term hardship exception under"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception under § 435.555; where it
  has not chosen, this item does not apply
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; CMS guidance; state plan amendment
- Note: A person not told of a hardship event that may fit their situation may not raise it. The 2026-10-16 research
  rated a corpus list of the notice's contents that left this item out as "Dangerous, mildly" (ledger L8-8). § 435.555 is in
  the June 3 printing, docs/domain/cms-2454-ifc/2026-11094.xml, from line 3695; what its paragraph (c) lists was not
  read for this row. Paragraph (c) now has its own rows, hardship-procedures-part-of-noncompliance-procedures,
  notice-that-the-state-offers-a-hardship-exception, notice-of-how-to-request-a-hardship-exception,
  notice-of-the-timeframe-for-a-hardship-request, timely-process-to-decide-a-hardship-request,
  notice-of-the-hardship-determination-and-end-date and appeal-of-an-adverse-hardship-determination. (Added
  2026-11-14; read in docs/domain/cms-2454-ifc/2026-11094.xml:3721 to :3734.) The statute's notice paragraph, SSA
  1902(xx)(6)(B), does not name hardship events. Its clause (i) asks for information on how to make a satisfactory
  showing of compliance "as described in subparagraph (A)(ii)", which includes showing deeming under paragraph (3),
  whose subparagraph (B) is the optional exception for short-term hardship events. (Added 2026-11-14; read in
  docs/domain/hr1/119hr1enr-title7-part3.md:654, :640 and :608.) Whether a
  hardship event applies to a person is the agency's determination.

### notice-follows-section-435-905b

- Rule: The notice of noncompliance must be provided in a manner consistent with § 435.905(b).
- Citation: 42 CFR 435.558(c)(2); 91 FR 39031
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:172 "Must be provided in a manner consistent with"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:30 "Must be provided in a manner consistent with"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: burdensome
- Recheck: final rule; correction notice; eCFR amendment
- Note: This row carries only the cross-reference. § 435.905(b) is not stored and was not read, so the row says
  nothing about what it requires; increment 3 stores and covers the section. The direction follows the 2026-10-16
  ledger, which rated as burdensome its finding that the corpus lacked, with two other items, that notices meet
  §§ 435.905(b) and 435.918(b) (ledger L8-19).

### electronic-notice-follows-section-435-918b

- Rule: A notice of noncompliance provided in electronic format must comply with § 435.918(b).
- Citation: 42 CFR 435.558(c)(3); 91 FR 39031
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:173 "Must, if provided in electronic format, comply with"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:31 "Must, if provided in electronic format, comply with"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: burdensome
- Recheck: final rule; correction notice; eCFR amendment
- Note: This row carries only the cross-reference. § 435.918(b) is not stored and was not read, so the row says
  nothing about what it requires; increment 3 stores and covers the section. The direction follows the 2026-10-16
  ledger, which rated as burdensome its finding that the corpus lacked, with two other items, that notices meet
  §§ 435.905(b) and 435.918(b) (ledger L8-19).

### notice-presumed-received-after-5-days

- Rule: The notice of noncompliance is considered to be received 5 days after the date on the notice, unless the
  applicant or beneficiary shows that he or she did not receive the notice within the 5-day period.
- Citation: 42 CFR 435.558(c)(4); 91 FR 39031
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:174 "Is considered to be received 5 days after the date on the notice"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:174 "unless the applicant or beneficiary shows that he or she did not receive the notice within the 5-day period"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:32 "Is considered to be received 5 days after the date on the notice"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling
- Note: Could go either way, so dangerous: counting the 30 days from the date on the notice takes 5 days from a
  person, and counting from the day they open it, with no presumption, can make them late. The 30 calendar days in
  notice-response-period begin on the date of receipt, which this paragraph presumes unless the person shows that
  they did not receive the notice within the 5 days. The paragraph does not say whether the 5 days are calendar
  days, and that is an open question. The
  statute's paragraph (6) counts from receipt and sets no presumption of when receipt happens; the 5 days are the
  regulation's. Whether a person showed they did not receive the notice in time is the agency's determination.
- Corrected: 2026-10-19: the Note said "the date of receipt this paragraph fixes"; full review 2026-10-19, cold reader
  b1: the Rule above presumes receipt and lets the person show that they did not receive the notice within the 5
  days.

### consider-all-other-bases-before-denial

- Rule: If no satisfactory showing is made after the 30-calendar-day period consistent with paragraph (a)(2), the
  State must consider all other bases of eligibility for medical assistance under the State plan (or waiver of such
  plan), in accordance with §§ 435.911 and 435.916(f), before denying coverage at application or determining that an
  individual is ineligible.
- Citation: 42 CFR 435.558(d)(1); 91 FR 39031
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:178 "If no satisfactory showing is made after the 30-calendar day period"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:180 "Consider all other bases of eligibility for medical assistance"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:33 "If no satisfactory showing is made after the 30-calendar day period"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:34 "Consider all other bases of eligibility for medical assistance"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:648 "the State first determines whether, with respect to the individual, there is any other basis for eligibility"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: A person told the requirement ends coverage outright may not raise another basis of eligibility they have.
  The statute is SSA 1902(xx)(6)(A)(iii)(I). §§ 435.911 and 435.916(f) were not read for this row. Whether a person
  is eligible on another basis is the agency's determination.

### deny-application-with-notice-and-hearing-rights

- Rule: If no satisfactory showing is made after the 30-calendar-day period consistent with paragraph (a)(2), then,
  for an individual determined ineligible under the State plan (or waiver of such plan) after all bases of
  eligibility are considered, as applicable, the State must deny the individual's application and provide written
  notice and fair hearing rights consistent with §§ 435.917 and 435.918 and part 431, subpart E.
- Citation: 42 CFR 435.558(d)(2)(i); 91 FR 39031
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:178 "If no satisfactory showing is made after the 30-calendar day period"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:33 "If no satisfactory showing is made after the 30-calendar day period"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:181 "after considering all bases of eligibility, as applicable:"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:182 "application and provide written notice and fair hearing rights consistent with"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:36 "application and provide written notice and fair hearing rights consistent with"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:650 "the individual is provided written notice and granted an opportunity for a fair hearing"
- Tier: regulation
- State election: no
- Verified: 2026-10-18, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling
- Note: A person not told that a denial carries hearing rights may not ask for a hearing. The statute is
  SSA 1902(xx)(6)(A)(iii)(II). §§ 435.917 and 435.918 are not stored and were not read for this row; increment 3
  takes them. The hearing rights under part 431, subpart E have their own rows in this topic.

### disenroll-with-advance-notice-and-hearing-rights

- Rule: If no satisfactory showing is made after the 30-calendar-day period consistent with paragraph (a)(2), then,
  for a beneficiary determined ineligible under the State plan (or waiver of such plan) after all bases of
  eligibility are considered, as applicable, the State must disenroll the beneficiary not later than the end of the
  month following the month in which the 30-calendar-day period under paragraph (a)(2) ends, and only after providing
  advance written notice and fair hearing rights consistent with §§ 435.917 through 435.918 and part 431, subpart E,
  before the disenrollment.
- Citation: 42 CFR 435.558(d)(2)(ii); 91 FR 39031
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:178 "If no satisfactory showing is made after the 30-calendar day period"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:33 "If no satisfactory showing is made after the 30-calendar day period"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:183 "Disenroll such beneficiary not later than the end of the month following the month in which the 30-calendar day period"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:183 "after the provision of advance written notice and fair hearing rights"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:37 "Disenroll such beneficiary not later than the end of the month following the month in which the 30-calendar day period"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:646 "not later than the end of the month following the month in which such 30-calendar-day period ends"
- Tier: regulation
- State election: no
- Verified: 2026-10-18, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling
- Note: Could go either way, so dangerous: shown as the end of the 30 days, the date makes a person think it is too
  late to act on the advance notice, and read as the day disenrollment happens, the latest date can mislead them the
  other way. The paragraph sets a latest date, not the date. How far ahead the advance notice must come is in part
  431, subpart E, at § 431.211. Paragraph (d)(2)(i) names §§ 435.917 and 435.918, and this paragraph names §§ 435.917
  through 435.918, the same two sections. The statute is SSA 1902(xx)(6)(A)(iii). Whether a disenrollment is right
  for a person is the agency's determination, and the person may ask for a fair hearing on it.

### adverse-notice-names-both-failures

- Rule: If no satisfactory showing is made after the 30-calendar-day period consistent with paragraph (a)(2), then,
  for an individual determined ineligible after all bases of eligibility are considered, as applicable, the State
  must include in the clear statement of the specific reasons supporting the intended action under § 431.210(b)
  that the individual failed both to make a satisfactory showing of compliance with the requirement under § 435.552,
  including by meeting the criteria for an exception to be deemed as having demonstrated community engagement under
  § 435.553 or, if applicable, § 435.555, for the month or months specified in accordance with § 435.556(a), and to
  make a satisfactory showing that the requirement does not apply to them on the basis that they do not meet the
  definition of applicable individual at § 435.551, including failure to demonstrate they meet the criteria for one
  or more of the categories of a specified excluded individual under § 435.554.
- Citation: 42 CFR 435.558(d)(2)(iii)(A)-(B); 91 FR 39031
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:178 "If no satisfactory showing is made after the 30-calendar day period"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:33 "If no satisfactory showing is made after the 30-calendar day period"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:184 "Include in the clear statement of the specific reasons supporting the intended action"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:185 "Make a satisfactory showing of compliance with the community engagement requirement under"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:186 "including failure to demonstrate the individual meets the criteria"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:38 "Include in the clear statement of the specific reasons supporting the intended action"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:39 "Make a satisfactory showing of compliance with the community engagement requirement under"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:40 "including failure to demonstrate the individual meets the criteria"
- Tier: regulation
- State election: yes; the state chooses whether it offers the short-term hardship exception under § 435.555, the
  number of months required under its State plan within the limits of § 435.556(a), whether to verify more often
  than at renewal under § 435.557(d), which sets the period an enrollee's months are specified in, and what
  § 435.552 and the provisions it brings in leave to it, such as which activities qualify as community service, as
  the State election fields of the rows on § 435.552 and § 435.556(a) name; where it has not chosen, the statement
  names the exceptions under § 435.553, this paragraph sets no number of months, an enrollee's months are specified
  in the period enrollee-review-period-at-renewal-without-more-frequent-checks gives, and what applies under
  § 435.552 is what those rows say
- Verified: 2026-10-18, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling; state plan amendment
- Note: A person who reads only that they did not report hours may not see that an exclusion was also open to them
  at a hearing. The statute's paragraph (6) does not set the content of the statement of reasons; this paragraph is
  the regulation's. § 431.210(b) has its own row among this topic's part 431 rows. That the hardship exception is a State's
  election rests on paragraph (c)(1)(vii), and what applies where a State has not elected it is inferred from that
  paragraph and from "if applicable". § 435.555(a) makes the exception a State's option in its own words, in
  state-may-elect-the-short-term-hardship-exception: docs/domain/cms-2454-ifc/2026-11094.xml:3700 "At State option".
  (Added 2026-11-14; read in docs/domain/cms-2454-ifc/2026-11094.xml:3700.) Whether the individual failed either
  showing is the agency's determination.
- Corrected: 2026-12-01: the State election said "the state chooses whether it offers the short-term hardship
  exception under § 435.555, and the number of months required under its State plan; where it has not chosen, the
  statement names the exceptions under § 435.553, and this paragraph sets no number of months"; the rows on § 435.552
  written in increment 2.4 show that a satisfactory showing of compliance under § 435.552, which (A) names, turns on
  choices § 435.552 leaves to the State; read in docs/domain/sources/federal-register/C1-2026-11094.xml:185 and
  docs/domain/cms-2454-ifc/2026-11094.xml:3572 and :477.
- Corrected: 2026-12-01: the State election said "the number of months required under its State plan, and what
  § 435.552 and the provisions it brings in leave to it" and "as the State election fields of the rows on § 435.552
  name; where it has not chosen, the statement names the exceptions under § 435.553, this paragraph sets no number
  of months, and what applies"; the rows on § 435.556(a) written in increment 2.7a show that the month or months
  specified in accordance with § 435.556(a), which (A) names, turn on the number of months the State plan specifies
  within that paragraph's limits and on whether the State verifies more often under § 435.557(d); read in
  docs/domain/sources/federal-register/C1-2026-11094.xml:185 and docs/domain/cms-2454-ifc/2026-11094.xml:3792,
  :3796, :3798 and :3799.

### check-other-insurance-affordability-programs

- Rule: If no satisfactory showing is made after the 30-calendar-day period consistent with paragraph (a)(2), then,
  for an individual determined ineligible after all bases of eligibility are considered, as applicable, the State
  must determine the individual's or beneficiary's potential eligibility for other insurance affordability programs
  in accordance with § 435.1200(e).
- Citation: 42 CFR 435.558(d)(2)(iv); 91 FR 39031
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:178 "If no satisfactory showing is made after the 30-calendar day period"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:33 "If no satisfactory showing is made after the 30-calendar day period"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:187 "potential eligibility for other insurance affordability programs"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:41 "potential eligibility for other insurance affordability programs"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:648 "or for another insurance affordability program"
- Tier: regulation
- State election: no
- Verified: 2026-10-18, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: A person told nothing follows a denial may not look for other coverage they could have. The statute, at
  SSA 1902(xx)(6)(A)(iii)(I), has the State first determine whether there is any other basis for eligibility under
  the State plan or for another insurance affordability program. § 435.1200(e) was not read for this row, and the
  row does not say who decides eligibility for those programs.

### no-restriction-on-reapplying

- Rule: An agency must not impose any restriction on an applicable individual's ability to re-apply for coverage, or
  on their ability to receive coverage if determined eligible upon reapplication, based on a prior denial of
  eligibility or disenrollment for noncompliance under § 435.558.
- Citation: 42 CFR 435.558(e); 91 FR 39031
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:191 "An agency must not impose any restriction on an applicable individual's ability to re-apply for coverage"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:42 "An agency must not impose any restriction on an applicable individual's ability to re-apply for coverage"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling
- Note: A person told of a waiting period or a lockout may not reapply when they could. A search of the stored
  statute copy, docs/domain/hr1/119hr1enr-title7-part3.md, for "reapply" and "re-apply" found only line 656, the
  notice item in notice-says-how-to-reapply, so this paragraph rests on the regulation alone. Whether a person is
  eligible on reapplication is the agency's determination.

### reconsideration-after-disenrollment

- Rule: A State must reconsider eligibility consistent with § 435.916(a)(3)(iii) if an individual who was enrolled
  with eligibility based on MAGI was disenrolled for failure to submit information requested in a notice of
  noncompliance, and submits the information during the reconsideration period described in § 435.916(a)(3)(iii).
  Under § 435.916(a)(3)(iii) that period runs within 90 days after the date of termination, or a longer period
  elected by the State.
- Citation: 42 CFR 435.558(f); 91 FR 39031; 42 CFR 435.916(a)(3)(iii); 91 FR 33481
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:196 "if an individual, who was enrolled with eligibility based on MAGI, was disenrolled for failure to submit information requested in a notice of noncompliance"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:196 "submits the information during the reconsideration period described in"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-435.558.xml:43 "if an individual, who was enrolled with eligibility based on MAGI, was disenrolled for failure to submit information requested in a notice of noncompliance"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:4252 "within 90 days after the date of termination, or a longer period elected by the State, without requiring a new application"
- Tier: regulation
- State election: yes; the state chooses a reconsideration period longer than 90 days after the date of termination;
  where it has not chosen, 90 days after the date of termination
- Verified: 2026-10-19, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: A person who thinks disenrollment is final may not send the information in time to be reconsidered. The
  length of the reconsideration period is set in § 435.916(a)(3)(iii), which the June 3 printing revises and
  reprints at 91 FR 33481 (2026-11094.xml:4252, under the instruction at :4230 that § 435.916 is revised). That
  paragraph speaks of a person terminated for failure to submit the renewal form or necessary information; this row
  takes from it only the period that § 435.558(f) refers to. It does not say whether the 90 days are calendar days
  or how a State records a longer period. Shown 90 days where the State gives more, a person
  may rush; shown more than their State gives, they may send the information too late. The paragraph does not spell
  out MAGI. Whether the information shows the person eligible is the agency's determination.

### publicize-hearing-procedures

- Rule: The agency must issue and publicize its hearing procedures.
- Citation: 42 CFR 431.206(a); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.206.xml:4 "The agency must issue and publicize its hearing procedures."
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule
- Note: Getting it wrong could cost a person the hearing right: a person who cannot find the agency's hearing
  procedures may not learn that they can ask for a hearing, how, or by when, and so may not ask in time. It does not
  say where or how the procedures are publicized.

### hearing-rights-information

- Rule: The agency must, at the times § 431.206(c) specifies, inform every applicant or beneficiary in writing of
  their right to a fair hearing and right to request an expedited fair hearing; of the method by which they may
  obtain a hearing; that they may represent themselves or use legal counsel, a relative, a friend, or other
  spokesman; and of the time frames in which the agency must take final administrative action, in accordance with
  § 431.244(f).
- Citation: 42 CFR 431.206(b); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.206.xml:5 "inform every applicant or beneficiary in writing"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.206.xml:6 "Of his or her right to a fair hearing and right to request an expedited fair hearing;"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.206.xml:7 "Of the method by which he may obtain a hearing;"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.206.xml:8 "That he may represent himself or use legal counsel, a relative, a friend, or other spokesman; and"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.206.xml:9 "Of the time frames in which the agency must take final administrative action"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule
- Note: A person not told they may bring legal counsel, a relative, a friend, or other spokesman, or ask for an
  expedited hearing, may not use either right. One row for (b)(1) to (b)(4), cited by (b), which holds all four. The
  paragraph says "he" and "his or her"; the Rule says "they". § 431.244(f), which sets the time frames, is not stored
  and was not read, so the row gives no number of days. The paragraph does not say when an expedited fair hearing is
  granted.

### hearing-rights-at-application

- Rule: The agency must provide the information § 431.206(b) requires at the time that the individual applies for
  Medicaid.
- Citation: 42 CFR 431.206(c)(1); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.206.xml:10 "The agency must provide the information required in paragraph (b) of this section"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.206.xml:10 "At the time that the individual applies for Medicaid;"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule
- Note: Getting it wrong could cost a person a right they have while their application is pending: a person not told
  at application of the right to a fair hearing and the method of getting one may not ask for a hearing when the
  agency has not acted on their claim with reasonable promptness, which hearing-required-on-request covers, or may
  not know they may bring legal counsel, a relative, a friend, or other spokesman. The introduction to paragraph (c)
  shares its line with (c)(1).

### hearing-rights-at-denial-or-action

- Rule: The agency must also provide the information § 431.206(b) requires at the time the agency denies an
  individual's claim for eligibility, benefits or services; or denies a request for exemption from mandatory
  enrollment in an Alternative Benefit Plan; or takes other action, as defined at § 431.201; or whenever a hearing is
  otherwise required in accordance with § 431.220(a).
- Citation: 42 CFR 431.206(c)(2); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.206.xml:11 "At the time the agency denies an individual's claim for eligibility, benefits or services"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.206.xml:11 "or takes other action, as defined at"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.206.xml:11 "or whenever a hearing is otherwise required in accordance with"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule
- Note: A person who thinks a denial or a disenrollment for noncompliance carries no hearing right may not ask for
  one. § 431.201, which defines an action, is not stored and was not read, so the row does not list what counts as
  one. That a denial or disenrollment under § 435.558(d) comes with fair hearing rights under part 431, subpart E is
  § 435.558(d)(2)'s own words, in deny-application-with-notice-and-hearing-rights and
  disenroll-with-advance-notice-and-hearing-rights. The preamble calls the loss of a beneficiary's status as a
  specified excluded individual an action under § 431.201 (docs/domain/cms-2454-ifc/2026-11094.xml:1712, 91 FR
  33392), and the deselection of the short-term hardship exception option and the expiration of a short-term hardship
  event as well (:1352, 91 FR 33380). Paragraphs (c)(3) and (c)(4), on nursing facility transfers and discharges and
  on preadmission screening, get no row in this topic. Whether a given decision is an action is the agency's
  determination, and the person may ask for a fair hearing on it.

### hearing-before-agency-instead-of-exchange

- Rule: If, in accordance with § 431.10(c)(1)(ii), the agency has delegated authority to the Exchange or Exchange
  appeals entity to conduct the fair hearing, the agency must inform the individual in writing that they have the
  right to have their hearing before the agency, instead of the Exchange or the Exchange appeals entity, and of the
  method by which they may make that election.
- Citation: 42 CFR 431.206(d); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.206.xml:14 "the agency has delegated authority to the Exchange or Exchange appeals entity to conduct the fair hearing"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.206.xml:15 "He or she has the right to have his or her hearing before the agency, instead of the Exchange or the Exchange appeals entity; and"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.206.xml:16 "The method by which the individual may make such election;"
- Tier: regulation
- State election: yes; the state chooses whether to delegate authority to conduct the fair hearing to the Exchange or
  Exchange appeals entity under § 431.10(c)(1)(ii); where it has not chosen, paragraph (d) does not apply
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule; state plan amendment
- Note: Getting it wrong could cost a person a right they have: a person not told, where the agency has delegated its
  hearings, that they may have their hearing before the agency instead of the Exchange or the Exchange appeals
  entity, or how to make that election, may lose the choice. That the paragraph does not
  apply without a delegation rests on its opening "If"; § 431.10 was not read for this row. Nothing read for this row
  says whether an Exchange or Exchange appeals entity hears an appeal of a denial or disenrollment under § 435.558(d).

### hearing-information-accessible

- Rule: The information part 431, subpart E requires must be accessible to individuals who are limited English
  proficient and to individuals with disabilities, consistent with § 435.905(b), and may be provided in electronic
  format in accordance with § 435.918.
- Citation: 42 CFR 431.206(e); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.206.xml:17 "The information required under this subpart must be accessible to individuals who are limited English proficient and to individuals with disabilities"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.206.xml:17 "and may be provided in electronic format in accordance with"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule
- Note: A person told that hearing information comes only in English, or only in one form, may not ask for it in a
  form they can read. The paragraph's "this subpart" is part 431, subpart E. §§ 435.905(b) and 435.918 are not
  stored and were not read, so the row says nothing about what makes the information accessible or what an
  electronic format requires; increment 3 stores and covers them. The ledger rated as burdensome the missing
  cross-references in § 435.558(c)(2) and (c)(3) (ledger L8-19), which notice-follows-section-435-905b and
  electronic-notice-follows-section-435-918b carry; this row is rated on its own words, which name the two groups of
  people the information must reach.

### notice-of-action-states-action-and-effective-date

- Rule: A notice required under § 431.206(c)(2), (c)(3), or (c)(4) must contain a statement of what action the agency,
  skilled nursing facility, or nursing facility intends to take and the effective date of such action.
- Citation: 42 CFR 431.210(a); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.210.xml:4 "of this subpart must contain"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.210.xml:5 "A statement of what action the agency, skilled nursing facility, or nursing facility intends to take and the effective date of such action;"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule
- Note: A person who does not know the date of action may not ask for a hearing before it, and § 431.230(a) ties
  continued coverage to a request made before the date of action. The introduction to § 431.210 limits the section to
  notices required under § 431.206(c)(2), (c)(3), or (c)(4); for this topic that is (c)(2), in
  hearing-rights-at-denial-or-action. The adverse action notice under § 435.558(d)(2)(iii) names § 431.210(b), in
  adverse-notice-names-both-failures. Nothing read for this row says whether a notice of noncompliance under
  § 435.558(a)(1) is itself a notice under § 431.206(c)(2).

### notice-of-action-states-specific-reasons

- Rule: A notice required under § 431.206(c)(2), (c)(3), or (c)(4) must contain a clear statement of the specific
  reasons supporting the intended action.
- Citation: 42 CFR 431.210(b); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.210.xml:4 "of this subpart must contain"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.210.xml:6 "A clear statement of the specific reasons supporting the intended action;"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule; court ruling
- Note: A person who cannot tell why the agency is acting cannot answer the reason at a hearing. For a denial or
  disenrollment under § 435.558(d), adverse-notice-names-both-failures says what this statement must include.

### notice-of-action-cites-regulations

- Rule: A notice required under § 431.206(c)(2), (c)(3), or (c)(4) must contain the specific regulations that support,
  or the change in Federal or State law that requires, the action.
- Citation: 42 CFR 431.210(c); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.210.xml:4 "of this subpart must contain"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.210.xml:7 "The specific regulations that support, or the change in Federal or State law that requires, the action;"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule
- Note: A person checking a notice that names no regulation may not see that it lacks something it must contain, and
  the regulation named is what a person contests at a hearing.

### notice-of-action-explains-hearing-right

- Rule: A notice required under § 431.206(c)(2), (c)(3), or (c)(4) must contain an explanation of the individual's
  right to request a local evidentiary hearing if one is available, or a State agency hearing; or, in cases of an
  action based on a change in law, the circumstances under which a hearing will be granted.
- Citation: 42 CFR 431.210(d); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.210.xml:4 "of this subpart must contain"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.210.xml:8 "An explanation of"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.210.xml:9 "right to request a local evidentiary hearing if one is available, or a State agency hearing; or"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.210.xml:10 "In cases of an action based on a change in law, the circumstances under which a hearing will be granted; and"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule
- Note: A person not told of the hearing right may not use it. (d)(1) and (d)(2) are one row because they are
  alternatives joined by "or", cited by (d). Nothing read for this row says whether a given State offers local
  evidentiary hearings.

### notice-of-action-explains-continued-coverage

- Rule: A notice required under § 431.206(c)(2), (c)(3), or (c)(4) must contain an explanation of the circumstances
  under which Medicaid is continued if a hearing is requested.
- Citation: 42 CFR 431.210(e); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.210.xml:4 "of this subpart must contain"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.210.xml:11 "An explanation of the circumstances under which Medicaid is continued if a hearing is requested."
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule
- Note: A person who does not know that a request made before the date of action keeps coverage may ask too late to
  keep it. § 431.230 sets those circumstances.

### advance-notice-at-least-10-days

- Rule: The State or local agency must send a notice at least 10 days before the date of action, except as permitted
  under §§ 431.213 and 431.214.
- Citation: 42 CFR 431.211; eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.211.xml:4 "The State or local agency must send a notice at least 10 days before the date of action"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule
- Note: A person who does not know the notice must come at least 10 days before the date of action may not ask for a
  hearing before that date, which is what keeps coverage under § 431.230(a). The section has no paragraphs, so the
  citation is the section. The date of action is defined in § 431.201, which is not stored and was not read. Of the
  exceptions, § 431.213(d) as the interim final rule revised it is in the June 3 printing
  (docs/domain/cms-2454-ifc/2026-11094.xml:3408) and was not read for this row; the rest of § 431.213, and
  § 431.214, are not stored. The section does not say whether the 10 days are calendar days, and that is an open
  question. The preamble says that in the case of eligibility terminations "such notice must be provided at least 10
  days in advance of the date of action" (docs/domain/cms-2454-ifc/2026-11094.xml:1710, 91 FR 33392). Whether an
  exception applies to a person is the agency's determination.

### hearing-required-on-request

- Rule: The State agency must grant an opportunity for a hearing to any individual who requests it because they
  believe the agency has taken an action erroneously, denied their claim for eligibility or for covered benefits or
  services, or issued a determination of an individual's liability, or has not acted upon the claim with reasonable
  promptness, including, if applicable, an initial or subsequent decision regarding eligibility; a determination of
  the amount of medical expenses an individual must incur to establish eligibility under § 435.121(e)(4) or
  § 435.831; a determination of the amount of premiums and cost sharing charges under part 447, subpart A; a change
  in the amount or type of benefits or services; a request for exemption from mandatory enrollment in an Alternative
  Benefit Plan; or a prior authorization decision.
- Citation: 42 CFR 431.220(a)(1); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.220.xml:4 "The State agency must grant an opportunity for a hearing to the following:"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.220.xml:5 "Any individual who requests it because he or she believes the agency has taken an action erroneously"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.220.xml:5 "has not acted upon the claim with reasonable promptness including, if applicable"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.220.xml:6 "An initial or subsequent decision regarding eligibility;"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.220.xml:7 "A determination of the amount of medical expenses that an individual must incur in order to establish eligibility"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.220.xml:8 "A determination of the amount of premiums and cost sharing charges under subpart A of part 447"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.220.xml:9 "A change in the amount or type of benefits or services;"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.220.xml:10 "A request for exemption from mandatory enrollment in an Alternative Benefit Plan; or"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.220.xml:11 "A prior authorization decision."
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule; court ruling
- Note: A person told that a community engagement decision cannot be appealed may not ask for a hearing. One row for
  (a)(1) and its items (i) to (vi), cited by (a)(1); the introduction to paragraph (a) is a lead-in, folded into the
  Rule. The paragraph says "he or she" and "his or her"; the Rule says "they" and "their". The preamble says
  applicants and beneficiaries "have the right to request a fair hearing to appeal the State's decision that an
  individual meets the criteria to be a specified excluded individual and their compliance with the community
  engagement requirement (including meeting the criteria for an exception), consistent with" § 431.220(a)(1)
  (docs/domain/cms-2454-ifc/2026-11094.xml:1711, 91 FR 33392). Paragraphs (a)(2) to (a)(6), on nursing facility
  transfers and discharges, preadmission and annual resident review, MCO, PIHP and PAHP enrollees entitled to a
  hearing under part 438, subpart F or B, and enrollees in a non-emergency medical transportation PAHP, get no row in
  this topic. §§ 435.121, 435.831 and part 447 were not read for this row. Whether a decision about a person falls
  under this paragraph is the agency's determination, and the person may ask for a hearing on it.

### hearing-not-required-when-only-issue-is-automatic-change-in-law

- Rule: The agency need not grant a hearing if the sole issue is a Federal or State law requiring an automatic change
  adversely affecting some or all beneficiaries.
- Citation: 42 CFR 431.220(b); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.220.xml:17 "The agency need not grant a hearing if the sole issue is a Federal or State law requiring an automatic change adversely affecting some or all beneficiaries."
- Tier: regulation
- State election: yes; the state chooses whether to grant a hearing anyway when the sole issue is such a law; where it
  has not chosen, none is required
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule; court ruling
- Note: Read too widely, it would tell a person whose own hours or exception are in dispute that the requirement is
  the law and cannot be appealed, so they do less than they may. The paragraph lifts the duty to grant a hearing in
  that one case and does not bar one, so the agency may still grant a hearing there, which is the choice the State
  election records; "need not grant" leaves the agency the same kind of discretion as "may assist" in
  state-may-help-with-hearing-request. No stored source says how a State records this choice. The preamble ties the right to appeal a decision on compliance with the
  community engagement requirement, exceptions included, to § 431.220(a)(1), in hearing-required-on-request. A notice
  of action based on a change in law must explain the circumstances under which a hearing will be granted, in
  notice-of-action-explains-hearing-right. Nothing read for this row says whether any decision under § 435.558 is
  such an automatic change. Whether the sole issue in a person's case is such a law is the agency's determination.

### hearing-request-by-any-modality

- Rule: The agency must establish procedures that permit an individual, or an authorized representative as defined
  at § 435.923, to submit a hearing request via any of the modalities described in § 435.907(a), except that the
  requirement to establish procedures for submitting a fair hearing request via Internet Web site, telephone and
  other electronic means, described in § 435.907(a)(1), (2) and (5), is effective no later than the date described in
  § 435.1200(i).
- Citation: 42 CFR 431.221(a)(1)(i); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.221.xml:4 "The agency must establish procedures that permit an individual, or an authorized representative as defined at"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.221.xml:5 "Submit a hearing request via any of the modalities described in"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.221.xml:5 "(relating to submissions via Internet Web site, telephone and other electronic means) is effective no later than the date described in"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule
- Note: A person told there is only one way to ask for a hearing may not ask in time by another. The introduction to
  (a)(1) is a lead-in shared with (a)(1)(ii), folded into both Rules; (a)(2) is reserved and gets no row.
  § 435.907(a), which lists the modalities, was not read for this row: a derived eCFR copy is at
  docs/domain/supporting-regs/42cfr-supporting-sections.txt:359, and the June 3 printing amends § 435.907 at
  docs/domain/cms-2454-ifc/2026-11094.xml:4173, where the paragraph shown is (d). §§ 435.923 and 435.1200(i) are not
  stored, so the row does not say who counts as an authorized representative, what the date in § 435.1200(i) is, or
  whether it has passed.

### expedited-hearing-request

- Rule: The agency must establish procedures that permit an individual, or an authorized representative, to include
  a request for an expedited fair hearing in a hearing request submitted under § 431.221(a)(1)(i).
- Citation: 42 CFR 431.221(a)(1)(ii); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.221.xml:4 "The agency must establish procedures that permit an individual, or an authorized representative as defined at"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.221.xml:6 "Include in a hearing request submitted under paragraph (a)(1)(i) of this section, a request for an expedited fair hearing."
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule
- Note: A person not told they can ask for an expedited fair hearing may not ask for one. The paragraph does not say
  when an expedited fair hearing is granted or how fast it is held, and no stored source read for this row does.
  Whether a person's request for an expedited fair hearing is granted is the agency's determination.

### no-interference-with-hearing-request

- Rule: The agency may not limit or interfere with the applicant's or beneficiary's freedom to make a request for a
  hearing.
- Citation: 42 CFR 431.221(b); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.221.xml:8 "The agency may not limit or interfere with the applicant's or beneficiary's freedom to make a request for a hearing."
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule
- Note: Copy that discourages a hearing request, or puts conditions on making one, leads a person to do less than
  they may.

### state-may-help-with-hearing-request

- Rule: The agency may assist the applicant or beneficiary in submitting and processing their request.
- Citation: 42 CFR 431.221(c); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.221.xml:9 "The agency may assist the applicant or beneficiary in submitting and processing his request."
- Tier: regulation
- State election: yes; the state chooses whether to assist applicants and beneficiaries in submitting and processing
  hearing requests; where it has not chosen, this paragraph requires no assistance
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule; state rule
- Note: It could go wrong either way, so dangerous. A false promise of help can lead a person to wait for it and miss
  a deadline to ask for a hearing; being told wrongly that no help is available can make them do more alone. The
  paragraph says "his"; the Rule says "their". Nothing read for this row says whether a given State assists, or how.
- Corrected: 2026-10-19: Error direction said neither, and the Note began "It says where help may come from and
  changes nothing a person must do."; full review 2026-10-19, against the source 2: an error can run either way, and
  the Formats call that dangerous.

### hearing-request-window-at-most-90-days

- Rule: The agency must allow the applicant or beneficiary a reasonable time, not to exceed 90 days from the date
  that notice of action is mailed, to request a hearing.
- Citation: 42 CFR 431.221(d); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.221.xml:10 "The agency must allow the applicant or beneficiary a reasonable time"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.221.xml:10 "not to exceed 90 days from the date that notice of action is mailed"
- Tier: regulation
- State election: yes; the state chooses the length of the reasonable time, up to 90 days from the date that notice
  of action is mailed; where it has not chosen, the regulation sets no default, only the 90-day ceiling
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule; state rule
- Note: Showing 90 days where the State allows fewer leads a person to ask too late. The 90 days count from the date
  the notice of action is mailed, where the 30 days in notice-response-period count from receipt. The source line
  ends "to request a hearings." with that typo; the quotes above stop before it. The paragraph does not define a
  reasonable time and does not say whether the 90 days are calendar days, and that is an open question. A State's
  own period goes in its state facts file. Nothing read for this row says whether a notice of noncompliance under
  § 435.558(a)(1) is a notice of action. Whether a person asked in time is the agency's determination.

### services-maintained-when-hearing-requested-before-action

- Rule: If the agency sends the 10-day or 5-day notice as required under § 431.211 or § 431.214, and the beneficiary
  requests a hearing before the date of action, the agency may not terminate or reduce services until a decision is
  rendered after the hearing, unless it is determined at the hearing that the sole issue is one of Federal or State
  law or policy and the agency promptly informs the beneficiary in writing that services are to be terminated or
  reduced pending the hearing decision.
- Citation: 42 CFR 431.230(a); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.230.xml:4 "If the agency sends the 10-day or 5-day notice as required under"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.230.xml:4 "and the beneficiary requests a hearing before the date of action, the agency may not terminate or reduce services until a decision is rendered after the hearing unless"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.230.xml:5 "It is determined at the hearing that the sole issue is one of Federal or State law or policy; and"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.230.xml:6 "The agency promptly informs the beneficiary in writing that services are to be terminated or reduced pending the hearing decision."
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule; court ruling
- Note: A person who does not know that a request made before the date of action keeps services going may wait and
  lose them. (a)(1) ends "; and", so services may stop before the decision only when both (a)(1) and (a)(2) hold
  (read in source). The paragraph names the beneficiary and says nothing of an applicant. The 10-day notice is
  advance-notice-at-least-10-days; § 431.214, the 5-day notice, and § 431.201, which defines the date of action, are
  not stored and were not read. notice-of-action-explains-continued-coverage requires the notice to explain these
  circumstances. Nothing read for this row says whether a notice of noncompliance under § 435.558(a)(1) is a 10-day
  notice under § 431.211. Whether a request came before the date of action is the agency's determination, and
  whether the sole issue is one of law or policy is determined at the hearing.

### recovery-if-action-upheld

- Rule: If the agency's action is sustained by the hearing decision, the agency may institute recovery procedures
  against the applicant or beneficiary to recoup the cost of any services furnished the beneficiary, to the extent
  they were furnished solely by reason of § 431.230.
- Citation: 42 CFR 431.230(b); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.230.xml:7 "If the agency's action is sustained by the hearing decision, the agency may institute recovery procedures against the applicant or beneficiary"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.230.xml:7 "to the extent they were furnished solely by reason of this section"
- Tier: regulation
- State election: yes; the state chooses whether to institute recovery procedures when the hearing decision sustains
  its action; where it has not chosen, this paragraph requires none
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule; state rule
- Note: It could go wrong either way. Told nothing, a person may run up a debt they did not expect; told recovery is
  certain, a person may give up services they could keep while the appeal runs. Recovery reaches only services
  furnished solely by reason of § 431.230. The paragraph does not say how recovery is carried out, and no stored
  source read for this row does. Whether to seek recovery from a person, and how much, is the agency's determination.

### agency-may-reinstate-within-10-days-after-action

- Rule: The agency may reinstate services if a beneficiary requests a hearing not more than 10 days after the date of
  action.
- Citation: 42 CFR 431.231(a); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.231.xml:4 "The agency may reinstate services if a beneficiary requests a hearing not more than 10 days after the date of action."
- Tier: regulation
- State election: yes; the state chooses whether to reinstate services when a beneficiary requests a hearing not more
  than 10 days after the date of action; where it has not chosen, paragraph (a) requires no reinstatement, though
  paragraph (c) may
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule; state rule
- Note: It could go wrong either way. Told reinstatement is certain, a person may not ask before the date of action;
  told nothing, a person who missed the date of action may not ask at all. § 431.201, which defines the date of
  action, is not stored and was not read. The paragraph does not say whether the 10 days are calendar days, and that
  is an open question. A State's own choice goes in its state facts file. Whether a request came within the 10 days
  is the agency's determination.

### reinstated-services-continue-until-decision

- Rule: The reinstated services must continue until a hearing decision unless, at the hearing, it is determined that
  the sole issue is one of Federal or State law or policy.
- Citation: 42 CFR 431.231(b); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.231.xml:5 "The reinstated services must continue until a hearing decision unless, at the hearing, it is determined that the sole issue is one of Federal or State law or policy."
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule
- Note: A person who thinks reinstatement is brief may stop using services while the appeal runs. The paragraph
  follows (a); paragraph (c) carries its own words on continuing services, in
  must-reinstate-after-action-without-advance-notice. Unlike § 431.230(a)(2), this paragraph names no written notice
  to the beneficiary. Whether the sole issue is one of law or policy is determined at the hearing.

### must-reinstate-after-action-without-advance-notice

- Rule: The agency must reinstate and continue services until a decision is rendered after a hearing if action is
  taken without the advance notice required under § 431.211 or § 431.214, the beneficiary requests a hearing within
  10 days from the date that the individual receives the notice of action, and the agency determines that the action
  resulted from other than the application of Federal or State law or policy. The date on which the notice is
  received is considered to be 5 days after the date on the notice, unless the beneficiary shows that he or she did
  not receive the notice within the 5-day period.
- Citation: 42 CFR 431.231(c); eCFR 2026-10-15
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.231.xml:6 "The agency must reinstate and continue services until a decision is rendered after a hearing if"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.231.xml:7 "Action is taken without the advance notice required under"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.231.xml:8 "The beneficiary requests a hearing within 10 days from the date that the individual receives the notice of action."
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.231.xml:8 "The date on which the notice is received is considered to be 5 days after the date on the notice, unless the beneficiary shows that he or she did not receive the notice within the 5-day period; and"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.231.xml:9 "The agency determines that the action resulted from other than the application of Federal or State law or policy."
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule
- Note: A person cut off without advance notice who is not told of this may not ask within the 10 days. (c)(1) ends
  with a semicolon and (c)(2) with "; and", so all three conditions must hold (read in source). § 431.214 is not
  stored and was not read; the 10-day notice is advance-notice-at-least-10-days. The paragraph does not say whether
  the 10 days are calendar days, or whether the 5 days after which the notice counts as received are, and both are
  open questions, the 10 days with the other 10-day and 90-day periods and the 5 days with the 5-day presumption of
  notice-presumed-received-after-5-days. The preamble calls the 5-day presumption in
  notice-presumed-received-after-5-days consistent with this one: "This is consistent with established timelines for
  receipt of a notice of action" (docs/domain/cms-2454-ifc/2026-11094.xml:2091, 91 FR 33413). Whether the action
  resulted from other than the application of law or policy is the agency's determination, by the paragraph's own
  words, and so is whether a person showed they did not receive the notice within the 5-day period.
- Corrected: 2026-10-19: the Note said "the 5 days before the notice counts as received"; full review 2026-10-19,
  cold reader b3: the words read as days before the notice exists.

### reinstate-when-whereabouts-become-known

- Rule: If a beneficiary's whereabouts are unknown, as indicated by the return of unforwardable agency mail directed
  to them, any discontinued services must be reinstated if their whereabouts become known during the time they are
  eligible for services. The provisions of this paragraph sunset on October 1, 2034.
- Citation: 42 CFR 431.231(d); 91 FR 33469
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.231.xml:10 "any discontinued services must be reinstated if his whereabouts become known during the time he is eligible for services"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.231.xml:10 "The provisions of this paragraph (d) sunset on October 1, 2034."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3423 "any discontinued services must be reinstated if his whereabouts become known during the time he is eligible for services"
- Tier: regulation
- State election: no
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; date 2034-10-01
- Note: A person whose mail came back and who thinks the case is closed for good may not get in touch to have
  services restored. The paragraph says "him", "his" and "he"; the Rule says "them", "their" and "they". The
  paragraph goes on: "CMS will follow applicable rulemaking procedures to ensure that policies governing when a
  beneficiary's whereabouts become known are implemented and effective on October 1, 2034, replacing the policies
  scheduled to sunset on that date." (42-cfr-431.231.xml:10). This is the only paragraph in § 431.230 or § 431.231
  set by the interim final rule, so the Citation is the June 3 printing; the eCFR text in force and the printing at
  2026-11094.xml:3423 match word for word once tags are stripped and whitespace collapsed (compared by script). The
  preamble says the paragraph is revised "to reflect the version of the CFR for these paragraphs in effect as of June
  2, 2024" (docs/domain/cms-2454-ifc/2026-11094.xml:372, 91 FR 33352). § 431.213(d), the matching exception from
  advance notice, is in the June 3 printing at 2026-11094.xml:3413 and is not a row in this increment. Nothing read
  for this row says whether a returned notice of noncompliance makes a person's whereabouts unknown. Whether a
  person's whereabouts are unknown or have become known, and whether they are eligible, are the agency's
  determinations.

### six-month-renewals-do-not-apply-to-exempt-american-indians-and-alaska-natives

- Rule: The requirement in SSA 1902(e)(14)(L)(i) that a State make a redetermination of eligibility once every 6
  months for the individuals that clause lists does not apply to any individual described in subsection
  (xx)(9)(A)(ii)(II): an individual who is an Indian or an Urban Indian, as those terms are defined in paragraphs
  (13) and (28) of section 4 of the Indian Health Care Improvement Act; who is a California Indian described in
  section 809(a) of that Act; or who has otherwise been determined eligible as an Indian for the Indian Health
  Service under regulations promulgated by the Secretary.
- Citation: SSA 1902(e)(14)(L)(ii); Pub. L. 119-21, sec. 71107
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:14734 "in clause (i) shall not apply to any individual"
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15784 "(aa) is an Indian or an"
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15789 "(bb) is a California"
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15793 "determined eligible as an Indian"
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:14713 "every 6 months for the following individuals"
- Tier: statute
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: CMS guidance; court ruling
- Note: A person told they are in this group when they are not may not expect, or answer, a redetermination that comes
  every 6 months. Subsection (xx) is SSA 1902(xx), added by Pub. L. 119-21, sec. 71119
  (docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15411 to :15419). Its paragraph (9)(A)(ii) defines a
  specified excluded individual as an individual, as determined by the State (in accordance with standards specified by
  the Secretary), described in one of its subclauses (:15776 to :15780), and subclause (II) is :15783 to :15796. SMD
  26-001 restates the exemption on page 4 as one for certain American Indians and Alaska Natives
  (docs/domain/sources/cms/smd-26-001.txt:133 to :143), and the rows reschedule-2027-renewals-to-six-months,
  keep-scheduled-2027-renewals and first-path-period-not-shorter-than-six-months cite the letter for their own wording.
  On 2026-10-19 the words then quoted in this row's five Sources, from the derived copy in hr1/, were compared with
  GovInfo's text at https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm, not stored, and each was
  found once, in the section it cites, allowing only for differences in quote marks, dashes and whitespace. (Added
  2026-10-19; full review 2026-10-19, red team 3.) GovInfo's text, stored in increment 2.7a, wraps its lines, so each
  Source now quotes the part of its passage on one line: clause (i) of SSA 1902(e)(14)(L) is :14706 to :14713, clause
  (ii) :14733 to :14735, and items (aa) to (cc) of subclause (II) are :15784 to :15788, :15789 to :15791 and :15792 to
  :15796. (Added 2026-12-01; read in docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:14699 and :15776.) Whether
  a person is in this group is the agency's determination.
- Corrected: 2026-12-01: the five Sources cited docs/domain/hr1/119hr1enr-title7-part3.md at lines 244, 704, 706, 708
  and 238, each quoting its passage whole, and Verified said 2026-10-19, read in source. The Note said
  "(hr1/119hr1enr-title7-part3.md:559 to :562)", "(:698)", ":702 to :708", "The statute copy in hr1/ is a derived copy
  whose origin is not recorded; increment 3 stores GovInfo's text of Public Law 119-21." and "words quoted in this row's
  five Sources were compared"; GovInfo's text of Public Law 119-21 is now stored, as the plan's 2.7a Delivers gives it,
  and each quote was read at its line, within the passage its old quote gave whole; read in
  docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:14713, :14734, :15784, :15789 and :15793.

### reschedule-2027-renewals-to-six-months

- Rule: For individuals who are already enrolled in a 12-month eligibility period in the adult expansion group on
  January 1, 2027, and whose annual renewals have already been scheduled to occur in 2027, CMS says a state may move
  an individual's previously-set 2027 renewal initiation date to an earlier date, shortening the eligibility period
  to provide as close to a 6-month eligibility period as possible from the effective date of their last eligibility
  determination. The newly scheduled date could not be earlier than January 1, 2027, which CMS says is practically
  January 4, 2027, the first business day of the year. The state would provide a 6-month eligibility period at that
  renewal, if the individual is still eligible in the adult expansion group. By the adult expansion group the letter
  means the individuals subject to 6-month renewals under either the state plan or a demonstration; the 6-month
  renewal requirement does not apply to certain American Indians and Alaska Natives, who are outside it.
- Citation: CMS SMD 26-001, pp. 4, 7-8
- Source: docs/domain/sources/cms/smd-26-001.txt:156 "we refer to the individuals subject to 6-month renewals under either"
- Source: docs/domain/sources/cms/smd-26-001.txt:133 "The 6-month renewal requirement in section 1902(e)(14)(L) of the Act does not apply to the"
- Source: docs/domain/sources/cms/smd-26-001.txt:135 "Certain American Indians and Alaska Natives described in section 1902(xx)(9)(A)(ii)(II) of"
- Source: docs/domain/sources/cms/smd-26-001.txt:258 "are already enrolled in a 12-month eligibility period in the"
- Source: docs/domain/sources/cms/smd-26-001.txt:259 "2027, and whose annual renewals have already been scheduled to occur in 2027"
- Source: docs/domain/sources/cms/smd-26-001.txt:289 "Under Option 1, the state would shorten the eligibility period for beneficiaries enrolled in the"
- Source: docs/domain/sources/cms/smd-26-001.txt:291 "individual as close to a 6-month eligibility period as possible from the effective date of their last"
- Source: docs/domain/sources/cms/smd-26-001.txt:299 "newly scheduled date could not be earlier than January 1, 2027"
- Source: docs/domain/sources/cms/smd-26-001.txt:303 "January 4, 2027, which is the first business day of the year"
- Source: docs/domain/sources/cms/smd-26-001.txt:313 "Option 1: Reschedule Renewal Initiation Dates for Beneficiaries Enrolled as of January 1, 2027"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:238 "a State shall make such a redetermination once every 6 months for the following individuals"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:4237 "must be renewed once every 12 months, and no more frequently than once every 12 months"
- Tier: agency guidance
- State election: yes; the state chooses between this path and keep-scheduled-2027-renewals; where it has not
  chosen, the letter sets no default
- Verified: 2026-10-19, read in source
- Error direction: dangerous
- Recheck: CMS guidance; state plan amendment; final rule
- Note: A person shown the later date in a state that took this path expects the first renewal, and so any first
  community engagement check and notice of noncompliance, months after it can come. The letter calls this option 1
  (smd-26-001.txt:297) and Option 1 in its heading (:313); that is not the preamble's Option 1 for § 435.558(b)(2),
  so the row is named by what the path does. The population limit is the letter's (:257 to :259, page 7); an
  applicant whose coverage in the group begins on or after January 1, 2027 gets a 6-month eligibility period from
  the start (page 6, :224 to :225), and this path does not reach them. Examples 2 and 4 (page 9) initiate renewals on
  January 4, 2027: docs/domain/sources/cms/smd-26-001.txt:338 "renewal on January 4, 2027 (the first business day
  after the New". The limits on this path are rows of their own: first-path-period-not-shorter-than-six-months and
  shortened-renewal-period-needs-advance-notice. Inferred from two sources read together: 42 CFR 435.559(c), as the
  June 3 printing gives it, has the agency verify a beneficiary enrolled as of the State's implementation date at
  the first renewal initiated on or after that date (docs/domain/cms-2454-ifc/2026-11094.xml:3998 "first renewal
  initiated on or after the implementation date", 91 FR 33478), and § 435.559(b) lets a State implement before
  January 1, 2027 (:3997). So the state's implementation date and its path together decide when that first renewal
  is initiated; the letter itself (page 5, smd-26-001.txt:173) speaks of a determination of compliance with
  community engagement at each scheduled renewal on or after January 1, 2027. Neither source says when the notice of
  noncompliance itself is sent; the § 435.558(b)(2) rows do. Pages 7 and 8 were read on the rendered PDF on
  2026-10-17. The 6-month period this path aims at rests on SSA 1902(e)(14)(L)(i), added by Pub. L. 119-21,
  sec. 71107 (hr1/119hr1enr-title7-part3.md:238, a derived copy whose origin was never recorded), while
  42 CFR 435.916(a)(1), as the interim final rule reprints it (2026-11094.xml:4237, 91 FR 33480), says MAGI-based
  eligibility must be renewed once every 12 months, and no more frequently, except as its paragraph (d) provides.
  The two conflict, and which governs is an open question in docs/domain/open-questions.md; this row takes no side.
  § 435.916(d) was not read for this row. Whether a person is in this population is the agency's determination.
  The statutory exemption, SSA 1902(e)(14)(L)(ii), is carried in the row
  six-month-renewals-do-not-apply-to-exempt-american-indians-and-alaska-natives; this row keeps SMD 26-001 as the
  source of its own wording.

### keep-scheduled-2027-renewals

- Rule: For the same individuals, CMS says a state may instead not reschedule already-set 2027 renewal initiation
  dates, which would be considered to have been scheduled when the individual's current eligibility period was
  established in 2026: it could retain an individual's 12-month eligibility period granted before January 1, 2027,
  not reschedule that individual's already scheduled 2027 renewal initiation date, and, if applicable, provide a
  6-month eligibility period as part of that already-scheduled 2027 renewal for beneficiaries who remain eligible in
  the adult expansion group. By the adult expansion group the letter means the individuals subject to 6-month
  renewals under either the state plan or a demonstration; the 6-month renewal requirement does not apply to certain
  American Indians and Alaska Natives, who are outside it.
- Citation: CMS SMD 26-001, pp. 4, 7, 8, 10
- Source: docs/domain/sources/cms/smd-26-001.txt:156 "we refer to the individuals subject to 6-month renewals under either"
- Source: docs/domain/sources/cms/smd-26-001.txt:133 "The 6-month renewal requirement in section 1902(e)(14)(L) of the Act does not apply to the"
- Source: docs/domain/sources/cms/smd-26-001.txt:135 "Certain American Indians and Alaska Natives described in section 1902(xx)(9)(A)(ii)(II) of"
- Source: docs/domain/sources/cms/smd-26-001.txt:258 "are already enrolled in a 12-month eligibility period in the"
- Source: docs/domain/sources/cms/smd-26-001.txt:259 "2027, and whose annual renewals have already been scheduled to occur in 2027"
- Source: docs/domain/sources/cms/smd-26-001.txt:305 "Under Option 2, the state would not reschedule already-set 2027 renewal initiation dates, which"
- Source: docs/domain/sources/cms/smd-26-001.txt:306 "would be considered to have been scheduled when the"
- Source: docs/domain/sources/cms/smd-26-001.txt:379 "Option 2: Transition Beneficiaries Enrolled on January 1, 2027, at Their Next Scheduled Renewal"
- Source: docs/domain/sources/cms/smd-26-001.txt:382 "12-month eligibility period granted before January 1, 2027, not reschedule that"
- Source: docs/domain/sources/cms/smd-26-001.txt:384 "eligibility period as part of that already-scheduled 2027 renewal for beneficiaries who remain eligible"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:238 "a State shall make such a redetermination once every 6 months for the following individuals"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:4237 "must be renewed once every 12 months, and no more frequently than once every 12 months"
- Tier: agency guidance
- State election: yes; the state chooses between this path and reschedule-2027-renewals-to-six-months; where it has
  not chosen, the letter sets no default
- Verified: 2026-10-19, read in source
- Error direction: dangerous
- Recheck: CMS guidance; state plan amendment; final rule
- Note: A person shown this path in a state that in fact moved its dates expects the first renewal, and so any first
  community engagement check and notice of noncompliance, months later than it can come. The letter calls this
  Option 2 (:305, :379); that is not the preamble's Option 2 for § 435.558(b)(2). The path is first stated on page 8
  (:305 to :308) and set out under its own heading on page 10; the population limit is on page 7 (:257 to :259).
  Example 5 (page 10, :386 to :395) keeps a renewal initiated May 3, 2027 for a period ending July 31, 2027, in a
  state that elects to verify one month of community engagement at renewal:
  docs/domain/sources/cms/smd-26-001.txt:389 "to verify one month of community engagement at renewal". The link to
  when a first community engagement check comes is the one inferred in reschedule-2027-renewals-to-six-months.
  Pages 7, 8 and 10 were read on the rendered PDF on 2026-10-17. The 6-month period given at that renewal rests on
  SSA 1902(e)(14)(L)(i), added by Pub. L. 119-21, sec. 71107 (hr1/119hr1enr-title7-part3.md:238, a derived copy
  whose origin was never recorded), while 42 CFR 435.916(a)(1), as the interim final rule reprints it
  (2026-11094.xml:4237, 91 FR 33480), says MAGI-based eligibility must be renewed once every 12 months, and no more
  frequently, except as its paragraph (d) provides. The two conflict, and which governs is an open question in
  docs/domain/open-questions.md; this row takes no side. § 435.916(d) was not read for this row. Whether a person is
  in this population is the agency's determination. The statutory exemption, SSA 1902(e)(14)(L)(ii), is carried in
  the row six-month-renewals-do-not-apply-to-exempt-american-indians-and-alaska-natives; this row keeps SMD 26-001 as
  the source of its own wording.

### first-path-period-not-shorter-than-six-months

- Rule: A state taking reschedule-2027-renewals-to-six-months would also need to ensure it did not shorten an
  individual's eligibility period in a manner that is inconsistent with section 1902(e)(14)(L)(i) of the Act by
  renewing eligibility more frequently than once every 6 months; that is, CMS says states should not shorten the
  previously approved eligibility period of a person enrolled in the adult expansion group as of January 1, 2027 so
  that it is shorter than 6 months. By the adult expansion group the letter means the individuals subject to
  6-month renewals under either the state plan or a demonstration; the 6-month renewal requirement does not apply
  to certain American Indians and Alaska Natives, who are outside it.
- Citation: CMS SMD 26-001, pp. 4, 8
- Source: docs/domain/sources/cms/smd-26-001.txt:156 "we refer to the individuals subject to 6-month renewals under either"
- Source: docs/domain/sources/cms/smd-26-001.txt:133 "The 6-month renewal requirement in section 1902(e)(14)(L) of the Act does not apply to the"
- Source: docs/domain/sources/cms/smd-26-001.txt:135 "Certain American Indians and Alaska Natives described in section 1902(xx)(9)(A)(ii)(II) of"
- Source: docs/domain/sources/cms/smd-26-001.txt:327 "also need to ensure they did not shorten an individual"
- Source: docs/domain/sources/cms/smd-26-001.txt:329 "once every 6 months (that is, states should not shorten the previously approved eligibility period of a"
- Source: docs/domain/sources/cms/smd-26-001.txt:330 "as of January 1, 2027 so that it is shorter than 6"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:238 "a State shall make such a redetermination once every 6 months for the following individuals"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:4237 "must be renewed once every 12 months, and no more frequently than once every 12 months"
- Source: docs/domain/sources/cms/smd-26-001.txt:324 "states implementing this option"
- Tier: agency guidance
- State election: yes; the state chooses between reschedule-2027-renewals-to-six-months and
  keep-scheduled-2027-renewals; where it has not chosen, the letter sets no default, and this limit applies only to
  a state that takes reschedule-2027-renewals-to-six-months
- Verified: 2026-10-19, read in source
- Error direction: dangerous
- Recheck: CMS guidance; final rule; court ruling
- Note: A person whose period is cut below 6 months who thinks that allowed may not challenge it. The letter's own
  words are "would also need to ensure" and "should not"; the row keeps them rather than a "must". The statute it
  names is SSA 1902(e)(14)(L)(i), added by Pub. L. 119-21, sec. 71107; the stored copy of the statute is a derived
  file whose origin was never recorded, and the row cites it only for the words once every 6 months. Example 3
  (page 9, :342 to :350) shortens a 12-month period beginning November 1, 2026 to end April 30, 2027, 6 months, and
  Example 4 (:351 to :363) shortens one beginning September 1, 2026 to end February 28, 2027. Page 8 was read on the
  rendered PDF on 2026-10-17. The limit is stated for states implementing the first path (:324 "states
  implementing this option", and :327 "also need to ensure"). 42 CFR 435.916(a)(1), as the interim final rule
  reprints it (2026-11094.xml:4237, 91 FR 33480), says MAGI-based eligibility must be renewed once every 12 months,
  and no more frequently, except as its paragraph (d) provides, where the statute this row names says once every 6
  months. The two conflict, and which governs is an open question in docs/domain/open-questions.md; this row takes
  no side. § 435.916(d) was not read for this row. Whether a person's period was shortened below 6 months is the
  agency's determination, and the person may ask for a fair hearing on it
  (shortened-renewal-period-needs-advance-notice). The statutory exemption, SSA 1902(e)(14)(L)(ii), is carried in
  the row six-month-renewals-do-not-apply-to-exempt-american-indians-and-alaska-natives; this row keeps SMD 26-001 as
  the source of its own wording.

### shortened-renewal-period-needs-advance-notice

- Rule: A state that takes reschedule-2027-renewals-to-six-months would need to notify individuals who were
  previously granted a 12-month eligibility period of the change to their eligibility period. CMS considers a
  reduction in the length of a beneficiary's eligibility period to be an action under 42 CFR 431.201, because the
  state is reducing the individual's eligibility, so the state must provide the beneficiary with a minimum of 10
  days advance notice with fair hearing rights.
- Citation: CMS SMD 26-001, p. 9
- Source: docs/domain/sources/cms/smd-26-001.txt:364 "States that elect this option would need to notify individuals who were previously granted a 12-month"
- Source: docs/domain/sources/cms/smd-26-001.txt:365 "eligibility period of the change to their eligibility period"
- Source: docs/domain/sources/cms/smd-26-001.txt:366 "the length of a beneficiary"
- Source: docs/domain/sources/cms/smd-26-001.txt:369 "minimum of 10 days advance notice with fair hearing rights"
- Tier: agency guidance
- State election: yes; the state chooses between reschedule-2027-renewals-to-six-months and
  keep-scheduled-2027-renewals; where it has not chosen, the letter sets no default, and this notice applies only to
  a state that takes reschedule-2027-renewals-to-six-months
- Verified: 2026-10-17, read in source
- Error direction: dangerous
- Recheck: CMS guidance; final rule; eCFR amendment
- Note: A person not told that a shorter period is an action they can appeal may not ask for a hearing in time. The
  notice follows from reducing the period, not from moving a renewal date as such. § 431.201, which defines an
  action, is not stored and was not read; the 10 days are those of advance-notice-at-least-10-days (§ 431.211, which
  names the State or local agency), and whether they are calendar days is the open question named there. Footnote
  18 (:372 to :376) likens the reduction to a move from the parents and caretaker relatives group to transitional
  medical assistance. Page 6 says, for people who fail to demonstrate community engagement at renewal, that states
  must follow the statute's noncompliance procedures and notice requirements: docs/domain/sources/cms/smd-26-001.txt:214
  "engagement at renewal, states must follow the procedures and notice requirements for non-". Page 9 was read on
  the rendered PDF on 2026-10-17. Whether a person's eligibility period was reduced is the agency's determination.

## Who the requirement applies to, and who is excluded from it

### adult-group-eligibility-subject-to-community-engagement

- Rule: As of the implementation date in accordance with § 435.559, the 50 States and the District of Columbia must
  provide that eligibility under § 435.119, coverage for individuals age 19 or older and under age 65 at or below 133
  percent FPL, is subject to the community engagement requirement described at §§ 435.550 through 435.563.
- Citation: 42 CFR 435.119(d); 91 FR 33469
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3455 "the 50 States and the District of Columbia must provide that eligibility under this section is subject to the community engagement requirement described at"
- Source: docs/domain/sources/ecfr/2026-10-21/42-cfr-435.119.xml:13 "the 50 States and the District of Columbia must provide that eligibility under this section is subject to the community engagement requirement described at"
- Tier: regulation
- State election: yes; the state chooses whether to implement §§ 435.550 through 435.563 before January 1, 2027,
  under § 435.559(b); where it has not chosen, the requirement is a condition of eligibility for medical assistance
  furnished on or after January 1, 2027, under § 435.559(a), unless the State is granted an exemption under § 435.560
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment
- Note: A person in this group who is told the requirement does not reach their coverage may not meet it. The
  section's heading, which paragraph (d) does not repeat, is at docs/domain/cms-2454-ifc/2026-11094.xml:3450
  "Coverage for individuals age 19 or older and under age 65 at or below 133 percent FPL", and its paragraph (a) says
  it implements SSA 1902(a)(10)(A)(i)(VIII), the clause SSA 1902(xx)(9)(A)(i)(I) names:
  docs/domain/sources/ecfr/2026-10-21/42-cfr-435.119.xml:4 "This section implements section 1902(a)(10)(A)(i)(VIII)
  of the Act". The State election rests on § 435.559(a) and (b), read for this row at
  docs/domain/cms-2454-ifc/2026-11094.xml:3996 "as a condition of eligibility for medical assistance furnished on or
  after January 1, 2027" and :3997 "The agency may elect to implement". § 435.559 has its rows in
  requirement-is-a-condition-of-eligibility-from-january-1-2027, state-may-implement-before-january-1-2027 and
  enrollee-first-checked-at-first-renewal-initiated-on-or-after-start; the exemption under § 435.560 has no rows
  yet, and increment 2.7b takes them. The eCFR copy is of 2026-10-21, and its source note ends with the rule,
  :14 "91 FR 33469, June 3, 2026". Whether a person is eligible under § 435.119 is the agency's determination.
- Corrected: 2026-12-01: the Note said "§ 435.559 and the exemption under § 435.560 have no rows yet; increment 2.7
  takes them."; increment 2.7a wrote the rows on § 435.559(a) to (c), and decision record 0015 gives § 435.560 to
  increment 2.7b; read in docs/domain/cms-2454-ifc/2026-11094.xml:3996 to :3998.

### requirement-applies-in-the-50-states-and-dc

- Rule: Sections 435.550 through 435.563 implement section 1902(xx) of the Act and apply to the 50 States and the
  District of Columbia. They do not apply to the territories.
- Citation: 42 CFR 435.550; 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3504 "apply to the 50 States and the District of Columbia. These sections do not apply to the territories"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:744 "The term ‘State’ means 1 of the 50 States or the District of Columbia"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person in one of the 50 States or the District of Columbia who is told
  the requirement does not reach them may not meet it, and a person in a territory who is told it does may gather
  proof nobody asks for. The statute's definition of State for the requirement is SSA 1902(xx)(9)(C), added by Pub.
  L. 119-21, sec. 71119; the stored copy of the statute is a derived file whose origin was never recorded. The
  section does not list the territories, and the corpus stores no definition of them.

### applicable-individual-defined

- Rule: An applicable individual is an individual who is not a specified excluded individual as defined at
  § 435.554 and who is described in paragraph (a) or paragraph (b) of § 435.551.
- Citation: 42 CFR 435.551 introductory text; 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3509 "An applicable individual is an individual who is not a specified excluded individual as defined at"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:688 "The term ‘applicable individual’ means an individual (other than a specified excluded individual"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person who takes themselves for an applicable individual when an
  exclusion fits them may gather proof they need not, and one who takes themselves for excluded when none fits may
  not meet the requirement. The paragraph's words end in a dash (:3509), and (a) ends "; or" (:3510), so a person
  described in either paragraph is one. The statute is SSA 1902(xx)(9)(A)(i), whose clause (ii) has the State
  determine who is a specified excluded individual, in accordance with standards the Secretary specifies:
  docs/domain/hr1/119hr1enr-title7-part3.md:698 "as determined by the State (in accordance with standards specified
  by the Secretary)". Whether a person is an applicable individual, and whether they are a specified excluded
  individual, are the agency's determinations.

### applicable-individual-under-the-state-plan

- Rule: An individual who is not a specified excluded individual is an applicable individual if they are eligible to
  enroll, or are enrolled, under the State plan under § 435.119.
- Citation: 42 CFR 435.551(a); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3510 "Eligible to enroll or is enrolled under the State plan under"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:690 "who is eligible to enroll (or is enrolled) under the State plan under subsection (a)(10)(A)(i)(VIII)"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: A person in this group who is told the requirement does not apply to them may not meet it. Paragraph (a)
  sets no test of age, pregnancy or Medicare of its own, and eligibility under § 435.119 already has those three:
  docs/domain/sources/ecfr/2026-10-21/42-cfr-435.119.xml:6 "Are age 19 or older and under age 65", :7 "Are not
  pregnant" and :8 "Are not entitled to or enrolled for Medicare benefits under part A or B of title XVIII of the
  Act". That (a) needs no test of its own for that reason is an inference from the two texts. § 435.119 implements
  SSA 1902(a)(10)(A)(i)(VIII) (:4), the clause the statute names here, SSA 1902(xx)(9)(A)(i)(I). A person age 65
  or older is outside the group the requirement attaches to, under § 435.119's age test here and (b)(1) of
  applicable-individual-under-a-demonstration, and not a specified excluded individual: what-matters-most.md section
  12 lists the error "Age 65+ is exempt", where the correction is that they are outside the group entirely, by a
  different mechanism. Whether a person is eligible under § 435.119 is the agency's determination.

### applicable-individual-under-a-demonstration

- Rule: An individual who is not a specified excluded individual is also an applicable individual if they are
  otherwise eligible to enroll, or are enrolled, in a demonstration project under section 1115(a)(2) of the Act that
  provides coverage that meets minimum essential coverage requirements as defined under § 435.4, and they are at
  least 19 and under 65 years of age; not pregnant; not entitled to or enrolled for benefits under part A of title
  XVIII, and not enrolled for benefits under part B of title XVIII; and not otherwise eligible to enroll under the
  State plan.
- Citation: 42 CFR 435.551(b); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3511 "Otherwise eligible to enroll or is enrolled in a demonstration project under section 1115(a)(2) of the Act that provides coverage that meets minimum essential coverage requirements as defined under"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3512 "At least 19 and under 65 years of age"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3513 "Not pregnant"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3514 "Not entitled to or enrolled for benefits under part A of title XVIII or enrolled for benefits under part B of title XVIII"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3515 "Not otherwise eligible to enroll under the State plan"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:694 "is otherwise eligible to enroll (or is enrolled) under a waiver of such plan that provides coverage that is equivalent to minimum essential coverage"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:696 "has attained the age of 19 and is under 65 years of age, is not pregnant"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: A person covered through a demonstration who is told the requirement reaches only the State plan's group may
  not meet it. The four tests are paragraphs (b)(1) to (b)(4), joined by "and" (:3514). The statute, SSA
  1902(xx)(9)(A)(i)(II), says a waiver of the State plan that provides coverage equivalent to minimum essential
  coverage, as described in section 5000A(f)(1)(A) of the Internal Revenue Code and determined under standards the
  Secretary prescribes; the regulation says a demonstration project under section 1115(a)(2) whose coverage meets
  minimum essential coverage requirements as defined under § 435.4. § 435.4 is not stored and was not read, so the
  corpus does not say what those requirements are. The paragraph reaches a person only where a state runs such a
  demonstration, which is a choice this rule does not give. Whether a person meets each test is the agency's
  determination.

### demonstration-populations-reviewed-for-community-engagement

- Rule: The preamble says CMS is reviewing approved section 1115(a)(2) expenditure authority in demonstrations that
  create an eligibility pathway for individuals not eligible under the State plan, to find which cover individuals who
  could be subject to the community engagement requirement. By its review so far, many such populations do not meet
  the definition of an applicable individual, such as a group covered only for family planning benefits, whose coverage
  does not meet minimum essential coverage requirements; in some, anyone eligible would always be a specified excluded
  individual; and several demonstrations cover populations generally meeting the definition in which not all
  individuals would always be excluded or excepted, and these populations could be subject to the requirement.
- Citation: Preamble to 42 CFR 435.551(b); 91 FR 33354
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:420 "many section 1115(a)(2) expenditure authority demonstration populations do not meet the definition of an applicable individual"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:420 "This coverage does not meet MEC requirements, and thus the community engagement requirement would not apply"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:421 "anyone eligible for the demonstration coverage would always be a specified excluded individual"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:422 "These demonstration populations could be subject to the community engagement requirement."
- Tier: preamble
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: Could go either way, so dangerous: a person covered through a demonstration who is told no demonstration
  enrollee is subject may not meet the requirement, and one in a family planning only group who is told they are
  subject may gather proof nobody asks for. The example where everyone would be excluded is a population that meets
  an institutional level of care for home and community-based services, excluded as medically frail under
  § 435.554(c)(5) (:421), which increment 2.2 takes. Lines 420 to 422 are on 91 FR 33354, after the page marker on
  line 418. The preamble names no demonstration or State; CMS's later count is
  cms-identified-13-demonstration-populations-in-8-states. Whether a person's demonstration coverage makes them an
  applicable individual is the agency's determination.

### cms-identified-13-demonstration-populations-in-8-states

- Rule: CMS's overview slide deck of 2026-07-27 on the interim final rule says that, to date, 13 populations
  covered only under section 1115(a)(2) demonstration authority, in 8 States, are subject to the community
  engagement requirement, and calls its review ongoing.
- Citation: CMS IFC overview slide deck of 2026-07-27, slide 9
- Source: not stored, https://www.medicaid.gov/medicaid/downloads/ce-requirement-ifc-deck.pdf
- Tier: agency guidance
- State election: no
- Verified: no
- Error direction: dangerous
- Recheck: CMS guidance
- Note: A person covered only through one of these demonstrations who is told the requirement reaches only the
  State plan's adult group may not meet it. The ledger confirmed the count from slide 9 (ledger L2-11, research L2
  finding 11 and section E5), but the deck is not stored and no one has read it for this row, so it says Verified:
  no; increment 2.6 stores the deck. Research L2 section E5 names the populations and the States. They are not
  repeated here, because values for States other than Colorado stay in the research records (decision record 0006,
  "Other states' values"); Colorado is not among the eight it names, which is the research's reading and was not
  checked for this row. The interim final rule's burden estimate counts 44 jurisdictions, 43 States and the District
  of Columbia, as meeting its definition of a State for reporting: docs/domain/cms-2454-ifc/2026-11094.xml:2478
  "We estimate that 44 jurisdictions meet this definition (43 States and the District of Columbia)" (91 FR 33427).
  Whether a person is in one of these populations is the agency's determination.

### caretaker-relative-defined

- Rule: For § 435.554, a caretaker relative is a relative of a dependent child or a disabled individual, as § 435.554
  defines those terms, by blood, adoption, or marriage, with whom the child or disabled individual is living, who
  assumes primary responsibility for the dependent child's or disabled individual's care, and who is one of these:
  the dependent child's or disabled individual's father, mother, grandfather, grandmother, brother, sister,
  stepfather, stepmother, stepbrother, stepsister, uncle, aunt, first cousin, nephew, or niece; the disabled
  individual's husband, wife, son, daughter, stepson, stepdaughter, grandson, or granddaughter; or the spouse of such
  parent or relative, even after the marriage is terminated by death or divorce.
- Citation: 42 CFR 435.554(a), definition of caretaker relative; 91 FR 33471
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3637 "means a relative of a dependent child or a disabled individual, as those terms are defined in this section, by blood, adoption, or marriage with whom the child or disabled individual is living, who assumes primary responsibility for the"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3639 "father, mother, grandfather, grandmother, brother, sister, stepfather, stepmother, stepbrother, stepsister, uncle, aunt, first cousin, nephew, or niece"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3640 "husband, wife, son, daughter, stepson, stepdaughter, grandson, or granddaughter"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3641 "The spouse of such parent or relative, even after the marriage is terminated by death or divorce"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:710 "who is the parent, guardian, caretaker relative, or family caregiver"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a son or daughter who lives with and cares for a disabled parent, and is
  told only a child's relatives count, may meet a requirement that does not apply to them, and a relative who does not
  live with the person or does not assume primary responsibility for their care, and is told they are a caretaker
  relative, may not meet one that does. The opening words of § 435.554(a), :3634 "For purposes of this section",
  limit each of its definitions to § 435.554. The list for a disabled individual's own relatives, :3640, names the
  disabled individual alone, so it does not reach a dependent child. The preamble builds the definition on § 435.4's,
  which serves the group at § 435.110, and adds the relatives of a disabled individual:
  docs/domain/cms-2454-ifc/2026-11094.xml:790 "based on the relationships listed in the existing definition at"
  (91 FR 33367). § 435.4 is stored only in the derived copy docs/domain/supporting-regs/42cfr-supporting-sections.txt,
  and was not read for this row. The relationships a state may add are in
  caretaker-relative-other-relationships-at-state-option. Whether a person is a caretaker relative, and whether they
  live with the person and assume primary responsibility for their care, are the agency's determinations.

### caretaker-relative-other-relationships-at-state-option

- Rule: At State option, a caretaker relative may also be another relative of the dependent child or disabled
  individual based on blood (including those of half-blood), adoption, or marriage; the domestic partner of the
  parent or other caretaker relative; or an adult with whom the dependent child or disabled individual is living and
  who assumes the primary responsibility for their care. The definition's opening words apply to each of these as
  to the relatives it lists: a caretaker relative is one with whom the dependent child or disabled individual is
  living and who assumes primary responsibility for their care. To the extent a State has elected to include any of
  these relationships for the purpose of eligibility for the group at § 435.110, the same elections apply to this
  definition for that State.
- Citation: 42 CFR 435.554(a), definition of caretaker relative, paragraph (iv); 91 FR 33471
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3637 "with whom the child or disabled individual is living, who assumes primary responsibility for the"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3642 "At State option, another relative of the dependent child or disabled individual based on blood (including those of half-blood), adoption, or marriage"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3642 "the domestic partner of the parent or other caretaker relative"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3642 "To the extent a State has elected to include any of these relationships for the purpose of eligibility for the group at"
- Tier: regulation
- State election: yes; the state chooses whether to count as caretaker relatives another relative by blood,
  adoption or marriage, the domestic partner of the parent or other caretaker relative, or an adult with whom the
  dependent child or disabled individual lives and who assumes primary responsibility for their care, and the
  elections it made for the group at § 435.110 apply here; where it has not chosen, a caretaker relative is only one
  of the relatives in caretaker-relative-defined
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment
- Note: Could go either way, so dangerous: a second cousin or a domestic partner who is told they count in a state
  that never chose this may not meet the requirement, and one who is told they do not count in a state that did may
  meet a requirement that does not apply to them; one who lives apart from the person or does not assume primary
  responsibility for their care, told the state's choice alone makes them a caretaker relative, may not meet one that
  does. The opening words, :3637, end "and who is one of the following", so (iv) is one of the relationships they
  govern; the preamble says the definition requires that the caretaker relative assume primary responsibility for the
  care and live with the person: docs/domain/cms-2454-ifc/2026-11094.xml:790 "the new definition requires that the
  caretaker relative assume primary responsibility" (91 FR 33367). The opening also says "a relative", which the
  domestic partner and the unrelated adult of (iv) need not be; this row reads (iv) as naming them anyway. The
  preamble reads the last sentence as binding a State that
  expanded § 435.4's definition for § 435.110: docs/domain/cms-2454-ifc/2026-11094.xml:799 "the State must apply the
  same elections when determining whether an individual is a" (91 FR 33367). No state fact records Colorado's
  election, and the corpus stores none of Colorado's § 435.110 elections. Which relationships a state counts is its
  choice; whether a person has one of them is the agency's determination.

### dependent-child-defined

- Rule: For § 435.554, a dependent child is a child 13 years of age or under who relies on another individual for
  care.
- Citation: 42 CFR 435.554(a), definition of dependent child; 91 FR 33471
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3645 "means a child 13 years of age or under who relies on another individual for care"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:710 "of a dependent child 13 years of age and under or a disabled individual"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a parent of a 14-year-old without a disability who is told the child
  still counts may not meet the requirement, and a parent of a 13-year-old who is told the child is too old may meet
  one that does not apply to them. The preamble's example has a parent stop meeting the exclusion when the child,
  who does not have a disability, turns 14: docs/domain/cms-2454-ifc/2026-11094.xml:1331 "turned 14 years old in
  June" (91 FR 33379). The preamble applies no deprivation requirement, and limits the definition to the exclusion:
  :898 "and only for the purpose of determining if a person is a specified excluded individual under section"
  (91 FR 33369). A child of any age who has a disability may be a disabled individual instead; see
  disabled-individual-has-no-age-limit. Whether a child relies on another for care is the agency's determination.

### disabled-individual-defined

- Rule: For § 435.554, a disabled individual is an individual who meets the Americans with Disabilities Act
  definition of disability at 28 CFR 35.108. An individual need not be eligible for Medicaid or other Federal
  programs on the basis of a disability to be a disabled individual under this definition.
- Citation: 42 CFR 435.554(a), definition of disabled individual; 91 FR 33471
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3649 "means an individual who meets the Americans with Disabilities Act definition of disability at 28 CFR 35.108"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3649 "An individual need not be eligible for Medicaid or other Federal programs on the basis of a disability to be a disabled individual under this definition"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:710 "or a disabled individual"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a caregiver who is told the person they care for must get SSI, SSDI or
  Medicaid on the basis of disability may meet a requirement that does not apply to them, and one who is told any
  health condition is enough may not meet one that does. The statute does not define the term, and the preamble
  weighed the SSA definition used for SSI and SSDI and chose the ADA's: docs/domain/cms-2454-ifc/2026-11094.xml:900
  "The statute does not define the term" and :904 "that aligns with the ADA definition" (91 FR 33369). The ADA
  definition is stored as eCFR of 2026-10-21, docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml, and rows
  ada-disability-definition, ada-disability-construed-broadly and ada-disability-any-one-or-more-prongs carry its
  paragraph (a). Whether a person meets the ADA definition is the agency's determination.

### disabled-individual-has-no-age-limit

- Rule: The preamble says there is no upper age limit for a disabled individual, meaning that individuals of any age
  with a disability would qualify under that term, an older adult who requires assistance in performing activities
  of daily living among them, and no lower age limit, so the term could apply from birth, with an overlap through
  the age of 13 with a dependent child. It encourages States to make their materials clear that individuals
  providing supports to older adults could qualify as a specified excluded individual through the family caregiver
  component of the exclusion.
- Citation: Preamble to 42 CFR 435.554(a); 91 FR 33368; 91 FR 33369
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:859 "meaning that individuals of any age with a disability would qualify under that term"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:905 "This term could, therefore, include an older adult who requires assistance of varying scope in performing activities of daily living"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:905 "they could qualify as a specified excluded individual through the family caregiver component"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:905 "there is no lower age limit to"
- Tier: preamble
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: burdensome
- Recheck: final rule; correction notice; CMS guidance
- Note: A person who cares for an older parent and is told a disabled individual must be a child or of working age
  may meet a requirement that does not apply to them. The age limits are the preamble's reading of the statute, and
  the regulation's definition, disabled-individual-defined, states none. Line 859 is on 91 FR 33368 and line 905 on
  91 FR 33369, by the XML's page markers. The older adult still has to meet the ADA definition, and the caregiver
  one of the categories of § 435.554(c)(3).

### ada-disability-definition

- Rule: Under the ADA's definition at 28 CFR 35.108, disability means, with respect to an individual, a physical or
  mental impairment that substantially limits one or more of the major life activities of such individual; a record
  of such an impairment; or being regarded as having such an impairment as described in paragraph (f) of 28 CFR
  35.108.
- Citation: 28 CFR 35.108(a)(1); eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:5 "A physical or mental impairment that substantially limits one or more of the major life activities of such individual"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:6 "A record of such an impairment; or"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:7 "Being regarded as having such an impairment as described in paragraph (f) of this section"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to the definition of disabled individual in 42 CFR 435.554(a)
- Note: Could go either way, so dangerous: a caregiver told the person they care for needs a current impairment
  that limits them may meet a requirement that does not apply to them, and one told any diagnosis is enough may not
  meet one that does. The section defines each term the paragraph uses, and the rows after
  ada-disability-any-one-or-more-prongs carry them: physical or mental impairment in (b), :11; major life activities
  in (c), :16; substantially limits in (d), :21; a record of such an impairment in (e), :55; regarded as in (f), :58,
  where ada-regarded-as-having-impairment says what the section leaves unsaid about that prong for the caregiver
  exclusion, an open question in docs/domain/open-questions.md; and what disability does not include in (g), :62.
  Five paragraphs have no row, because they govern
  claims and remedies under title II of the ADA or state the section's purpose: (a)(2)(iii), :10, on proceeding
  under the regarded as prong when not challenging a failure to provide reasonable modifications; (d)(1)(ii), :23,
  on the object of attention in title II cases; (d)(2)(i), :31, on the purpose of the rules of construction; (e)(3),
  :57, on a reasonable modification for a person with a record of an impairment; and (f)(3), :61, on liability under
  title II. The stored text's source note,
  :66 "AG Order 3702-2016, 81 FR 53223, Aug. 11, 2016", is older than the interim final rule. Whether a person has
  a disability under this definition is the agency's determination.

### ada-disability-construed-broadly

- Rule: The definition of disability at 28 CFR 35.108 shall be construed broadly in favor of expansive coverage, to
  the maximum extent permitted by the terms of the ADA.
- Citation: 28 CFR 35.108(a)(2)(i); eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:8 "shall be construed broadly in favor of expansive coverage, to the maximum extent permitted by the terms of the ADA"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: burdensome
- Recheck: eCFR amendment; final rule: a change to the definition of disabled individual in 42 CFR 435.554(a)
- Note: A caregiver who reads the definition narrowly may meet a requirement that does not apply to them. Paragraph
  (d)(1)(i) says the same of substantially limits, and adds that it is not meant to be a demanding standard, as
  ada-substantially-limits-construed-broadly sets out. The rule of construction is the ADA's, and the interim final
  rule does not repeat it.

### ada-disability-any-one-or-more-prongs

- Rule: An individual may establish coverage under any one or more of the three prongs of the definition of
  disability at 28 CFR 35.108(a)(1): the actual disability prong in (a)(1)(i), the record of prong in (a)(1)(ii), or
  the regarded as prong in (a)(1)(iii).
- Citation: 28 CFR 35.108(a)(2)(ii); eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:9 "An individual may establish coverage under any one or more of the three prongs of the definition of"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: burdensome
- Recheck: eCFR amendment; final rule: a change to the definition of disabled individual in 42 CFR 435.554(a)
- Note: A caregiver told the person they care for must meet all three prongs, or the first, may meet a requirement
  that does not apply to them. Each prong is as the section's later paragraphs define and limit it: the actual
  disability prong by (b), (c) and (d), the record of prong by (e), which applies (d)(1), the regarded as prong by
  (f), and all three by
  the exclusions in (g); the rows from ada-physical-or-mental-impairment-defined to ada-disability-exclusions carry
  them. Paragraph (a)(2)(iii), :10, is about a person challenging a public entity's failure to provide reasonable
  modifications, and has no row. How the regarded as prong applies to the caregiver exclusion is an open question
  in docs/domain/open-questions.md, as ada-regarded-as-having-impairment says.

### ada-physical-or-mental-impairment-defined

- Rule: Under 28 CFR 35.108, a physical or mental impairment means any physiological disorder or condition, cosmetic
  disfigurement, or anatomical loss affecting one or more body systems, such as neurological, musculoskeletal,
  special sense organs, respiratory (including speech organs), cardiovascular, reproductive, digestive,
  genitourinary, immune, circulatory, hemic, lymphatic, skin, and endocrine; or any mental or psychological disorder
  such as intellectual disability, organic brain syndrome, emotional or mental illness, and specific learning
  disability. It includes, but is not limited to, contagious and noncontagious diseases and conditions such as
  orthopedic, visual, speech, and hearing impairments, and cerebral palsy, epilepsy, muscular dystrophy, multiple
  sclerosis, cancer, heart disease, diabetes, intellectual disability, emotional illness, dyslexia and other specific
  learning disabilities, Attention Deficit Hyperactivity Disorder, Human Immunodeficiency Virus infection (whether
  symptomatic or asymptomatic), tuberculosis, drug addiction, and alcoholism.
- Citation: 28 CFR 35.108(b)(1) and (b)(2); eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:12 "Any physiological disorder or condition, cosmetic disfigurement, or anatomical loss affecting one or more body systems"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:13 "Any mental or psychological disorder such as intellectual disability, organic brain syndrome, emotional or mental illness, and specific learning disability"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:14 "includes, but is not limited to, contagious and noncontagious diseases and conditions such as the following"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:14 "tuberculosis, drug addiction, and alcoholism"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to the definition of disabled individual in 42 CFR 435.554(a)
- Note: Could go either way, so dangerous: a caregiver told only physical conditions count, or that drug addiction
  or alcoholism do not, may meet a requirement that does not apply to them, and one told that any impairment is a
  disability may not meet one that does. Under (a)(1)(i), :5, an impairment is a disability only if it also
  substantially limits one or more major life activities, and (g), :62, says what disability does not include.
  Whether a person has an impairment is the agency's determination.

### ada-impairment-excludes-homosexuality-and-bisexuality

- Rule: Under 28 CFR 35.108, a physical or mental impairment does not include homosexuality or bisexuality.
- Citation: 28 CFR 35.108(b)(3); eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:15 "does not include homosexuality or bisexuality"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to the definition of disabled individual in 42 CFR 435.554(a)
- Note: A caregiver told that the person they care for has an impairment because of their sexual orientation may not
  meet a requirement that does apply to them. The paragraph sets aside the orientation, not the person: someone who
  is homosexual or bisexual may have an impairment of another kind under (b)(1) and (b)(2).

### ada-major-life-activities-defined

- Rule: Under 28 CFR 35.108, major life activities include, but are not limited to, caring for oneself, performing
  manual tasks, seeing, hearing, eating, sleeping, walking, standing, sitting, reaching, lifting, bending, speaking,
  breathing, learning, reading, concentrating, thinking, writing, communicating, interacting with others, and
  working; and the operation of a major bodily function, such as the functions of the immune system, special sense
  organs and skin, normal cell growth, and digestive, genitourinary, bowel, bladder, neurological, brain,
  respiratory, circulatory, cardiovascular, endocrine, hemic, lymphatic, musculoskeletal, and reproductive systems,
  which includes the operation of an individual organ within a body system. In determining whether an impairment
  substantially limits a major life activity, the term major shall not be interpreted strictly to create a demanding
  standard, and whether an activity is a major life activity is not determined by reference to whether it is of
  central importance to daily life.
- Citation: 28 CFR 35.108(c)(1) and (c)(2); eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:16 "include, but are not limited to:"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:17 "Caring for oneself, performing manual tasks, seeing, hearing, eating, sleeping"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:18 "such as the functions of the immune system"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:18 "The operation of a major bodily function includes the operation of an individual organ within a body system"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:19 "shall not be interpreted strictly to create a demanding standard"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:20 "is not determined by reference to whether it is of"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: burdensome
- Recheck: eCFR amendment; final rule: a change to the definition of disabled individual in 42 CFR 435.554(a)
- Note: A caregiver told that only working, or only activities of central importance to daily life, count may meet a
  requirement that does not apply to them. Both lists are open: they name examples and are not limited to them.
  Whether an impairment limits a major life activity is the agency's determination.

### ada-substantially-limits-construed-broadly

- Rule: Under 28 CFR 35.108, the rules of construction of paragraph (d)(1) apply when determining whether an
  impairment substantially limits an individual in a major life activity. Under the first of them, the term
  substantially limits shall be construed broadly in favor of expansive coverage, to the maximum extent permitted by
  the terms of the ADA, and is not meant to be a demanding standard.
- Citation: 28 CFR 35.108(d)(1) introductory text and (d)(1)(i); eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:21 "The following rules of construction apply when determining whether an impairment substantially limits an individual in a major life activity"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:22 "shall be construed broadly in favor of expansive coverage, to the maximum extent permitted by the terms of the ADA"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:22 "is not meant to be a demanding standard"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: burdensome
- Recheck: eCFR amendment; final rule: a change to the definition of disabled individual in 42 CFR 435.554(a)
- Note: A caregiver who reads substantially limits as a demanding standard may meet a requirement that does not
  apply to them. ada-disability-construed-broadly holds the same rule for the definition as a whole. Paragraph
  (d)(1)(ii), :23, is about cases brought under title II of the ADA and has no row. Whether an impairment
  substantially limits a major life activity is the agency's determination.

### ada-one-major-life-activity-is-enough

- Rule: Under 28 CFR 35.108, an impairment that substantially limits one major life activity does not need to limit
  other major life activities in order to be considered a substantially limiting impairment.
- Citation: 28 CFR 35.108(d)(1)(iii); eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:24 "does not need to limit other major life activities in order to be considered a substantially limiting impairment"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: burdensome
- Recheck: eCFR amendment; final rule: a change to the definition of disabled individual in 42 CFR 435.554(a)
- Note: A caregiver told that the person they care for must be limited in several activities, or in daily life as a
  whole, may meet a requirement that does not apply to them.

### ada-episodic-or-in-remission-impairment

- Rule: Under 28 CFR 35.108, an impairment that is episodic or in remission is a disability if it would
  substantially limit a major life activity when active.
- Citation: 28 CFR 35.108(d)(1)(iv); eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:25 "An impairment that is episodic or in remission is a disability if it would substantially limit a major life activity when active"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: burdensome
- Recheck: eCFR amendment; final rule: a change to the definition of disabled individual in 42 CFR 435.554(a)
- Note: A caregiver of someone whose condition comes and goes, or is in remission, who is told that only a condition
  active now counts may meet a requirement that does not apply to them. Whether the impairment would substantially
  limit a major life activity when active is the agency's determination.

### ada-substantially-limits-compared-to-most-people

- Rule: Under 28 CFR 35.108, an impairment is a disability within the meaning of 28 CFR part 35 if it substantially
  limits the ability of an individual to perform a major life activity as compared to most people in the general
  population. An impairment does not need to prevent, or significantly or severely restrict, the individual from
  performing a major life activity in order to be considered substantially limiting. Nonetheless, not every
  impairment will constitute a disability within the meaning of 28 CFR 35.108.
- Citation: 28 CFR 35.108(d)(1)(v); eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:26 "if it substantially limits the ability of an individual to perform a major life activity as compared to most people in the general population"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:26 "does not need to prevent, or significantly or severely restrict, the individual from performing a major life activity"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:26 "not every impairment will constitute a disability within the meaning of this section"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to the definition of disabled individual in 42 CFR 435.554(a)
- Note: Could go either way, so dangerous: a caregiver told that the person they care for must be unable to do an
  activity may meet a requirement that does not apply to them, and one told that every impairment is a disability
  may not meet one that does. The paragraph's words this part mean 28 CFR part 35, where the section stands.
  Whether an impairment substantially limits a major life activity is the agency's determination.

### ada-substantially-limits-individualized-assessment

- Rule: Under 28 CFR 35.108, the determination of whether an impairment substantially limits a major life activity
  requires an individualized assessment. In making it, the term substantially limits shall be interpreted and
  applied to require a degree of functional limitation that is lower than the standard for substantially limits
  applied prior to the ADA Amendments Act.
- Citation: 28 CFR 35.108(d)(1)(vi); eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:27 "requires an individualized assessment"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:27 "to require a degree of functional limitation that is lower than the standard for substantially limits applied prior to the ADA Amendments Act"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to the definition of disabled individual in 42 CFR 435.554(a)
- Note: Could go either way, so dangerous: a caregiver told that a diagnosis settles the question without an
  assessment of the person may not meet a requirement that does apply to them, and one held to a standard as high
  as the one before the ADA Amendments Act may meet one that does not. The individualized assessment is the
  agency's determination, and software built on this row makes none.

### ada-comparison-usually-needs-no-scientific-evidence

- Rule: Under 28 CFR 35.108, the comparison of an individual's performance of a major life activity to the
  performance of the same major life activity by most people in the general population usually will not require
  scientific, medical, or statistical evidence. Nothing in paragraph (d)(1) is intended, however, to prohibit or
  limit the presentation of scientific, medical, or statistical evidence in making such a comparison where
  appropriate.
- Citation: 28 CFR 35.108(d)(1)(vii); eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:28 "usually will not require scientific, medical, or statistical evidence"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:28 "is intended, however, to prohibit or limit the presentation of scientific, medical, or statistical evidence in making such a comparison where appropriate"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to the definition of disabled individual in 42 CFR 435.554(a)
- Note: Could go either way, so dangerous: a caregiver told that they must bring medical or statistical proof that the
  person they care for is limited may meet a requirement that does not apply to them, and one told that such evidence
  has no place may offer none where it is needed, and not meet a requirement the agency then finds applies. Whether the
  comparison shows a substantial limit is the agency's determination.

### ada-mitigating-measures-not-considered

- Rule: Under 28 CFR 35.108, the determination of whether an impairment substantially limits a major life activity
  shall be made without regard to the ameliorative effects of mitigating measures. However, the ameliorative effects
  of ordinary eyeglasses or contact lenses, which are lenses intended to fully correct visual acuity or to eliminate
  refractive error, shall be considered. Mitigating measures include, but are not limited to, medication, medical
  supplies, equipment, appliances, low-vision devices (devices that magnify, enhance, or otherwise augment a visual
  image, not including ordinary eyeglasses or contact lenses), prosthetics including limbs and devices, hearing aids
  and cochlear implants or other implantable hearing devices, mobility devices, and oxygen therapy equipment and
  supplies; use of assistive technology; reasonable modifications or auxiliary aids or services as the regulation
  defines them; learned behavioral or adaptive neurological modifications; and psychotherapy, behavioral therapy, or
  physical therapy.
- Citation: 28 CFR 35.108(d)(1)(viii) and (d)(4); eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:29 "shall be made without regard to the ameliorative effects of mitigating measures"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:29 "the ameliorative effects of ordinary eyeglasses or contact lenses shall be considered"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:29 "are lenses that are intended to fully correct visual acuity or to eliminate refractive error"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:49 "include, but are not limited to:"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:50 "Medication, medical supplies, equipment, appliances, low-vision devices"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:50 "mobility devices, and oxygen therapy equipment and supplies"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:51 "Use of assistive technology"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:52 "Reasonable modifications or auxiliary aids or services as defined in this regulation"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:53 "Learned behavioral or adaptive neurological modifications"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:54 "Psychotherapy, behavioral therapy, or physical therapy"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to the definition of disabled individual in 42 CFR 435.554(a)
- Note: Could go either way, so dangerous: a caregiver told that a condition kept in check by medication, a hearing
  aid or therapy is not a disability may meet a requirement that does not apply to them, and one told that vision
  corrected by ordinary eyeglasses is a disability may not meet one that does. The list of mitigating measures is
  open: it names examples and is not limited to them. Whether an impairment substantially limits a major life
  activity is the agency's determination.

### ada-impairment-under-six-months-can-substantially-limit

- Rule: Under 28 CFR 35.108, the six-month transitory part of the transitory and minor exception in paragraph (f)(2)
  does not apply to the actual disability or record of prongs of the definition of disability. The effects of an
  impairment lasting or expected to last less than six months can be substantially limiting for establishing an
  actual disability or a record of a disability.
- Citation: 28 CFR 35.108(d)(1)(ix); eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:30 "exception in paragraph (f)(2) of this section does not apply to the"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:30 "The effects of an impairment lasting or expected to last less than six months can be substantially limiting"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to the definition of disabled individual in 42 CFR 435.554(a)
- Note: Could go either way, so dangerous: a caregiver told that the condition of the person they care for must last six
  months or more may meet a requirement that does not apply to them, and one told that any condition of under six months
  counts may not meet one that does. The paragraph says such effects can be substantially limiting, not that they always
  are. The six months bear only on the regarded as prong, as ada-regarded-as-excludes-transitory-and-minor sets out.
  Whether an impairment substantially limits a major life activity is the agency's determination.

### ada-some-impairments-virtually-always-substantially-limit

- Rule: Under 28 CFR 35.108, the individualized assessment of some types of impairments will, in virtually all
  cases, result in a determination of coverage under the actual disability prong or the record of prong, and for
  them the necessary individualized assessment should be particularly simple and straightforward. For example, it
  should easily be concluded that these types of impairments will, at a minimum, substantially limit the major life
  activities indicated: deafness, hearing; blindness, seeing; intellectual disability, brain function; partially or
  completely missing limbs or mobility impairments requiring the use of a wheelchair, musculoskeletal function;
  autism, brain function; cancer, normal cell growth; cerebral palsy, brain function; diabetes, endocrine function;
  epilepsy, muscular dystrophy, and multiple sclerosis, each neurological function; Human Immunodeficiency Virus
  (HIV) infection, immune function; and major depressive disorder, bipolar disorder, post-traumatic stress disorder,
  traumatic brain injury, obsessive compulsive disorder, and schizophrenia, each brain function. These types may
  substantially limit additional major life activities, major bodily functions included, not listed.
- Citation: 28 CFR 35.108(d)(2)(ii) and (d)(2)(iii); eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:32 "the individualized assessment of some types of impairments will, in virtually all cases, result in a determination of coverage"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:32 "the necessary individualized assessment should be particularly simple and straightforward"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:33 "will, at a minimum, substantially limit the major life activities indicated"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:33 "may substantially limit additional major life activities (including major bodily functions) not explicitly listed"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:34 "Deafness substantially limits hearing"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:35 "Blindness substantially limits seeing"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:36 "Intellectual disability substantially limits brain function"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:37 "mobility impairments requiring the use of a wheelchair substantially limit musculoskeletal function"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:38 "Autism substantially limits brain function"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:39 "Cancer substantially limits normal cell growth"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:40 "Cerebral palsy substantially limits brain function"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:41 "Diabetes substantially limits endocrine function"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:42 "Epilepsy, muscular dystrophy, and multiple sclerosis each substantially limits neurological function"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:43 "Human Immunodeficiency Virus (HIV) infection substantially limits immune function"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:44 "obsessive compulsive disorder, and schizophrenia each substantially limits brain function"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to the definition of disabled individual in 42 CFR 435.554(a)
- Note: Could go either way, so dangerous: a caregiver told that the person they care for, who is blind or has one
  of the other listed impairments, needs extensive proof, or that a condition not on the list cannot count, may meet
  a requirement that does not apply to them, and one told that a listed diagnosis settles the question without the
  agency's assessment may not meet one that does, since the paragraph says virtually all cases, not all. The list is
  given as examples. Paragraph (d)(2)(i), :31, states the purpose of the rules of construction and has no
  row. The individualized assessment is the agency's determination, and software built on this row makes none.

### ada-condition-manner-or-duration

- Rule: Under 28 CFR 35.108, at all times taking into account the rules of construction, in determining whether an
  individual is substantially limited in a major life activity it may be useful in appropriate cases to consider, as
  compared to most people in the general population, the conditions under which the individual performs the
  activity, the manner in which they perform it, or the time it takes them to perform it or for which they can
  perform it. That may include the difficulty, effort or time required; pain experienced; the length of time the
  activity can be performed; or the way an impairment affects the operation of a major bodily function. The
  non-ameliorative effects of mitigating measures, such as negative side effects of medication or burdens of
  following a particular treatment regimen, may be considered. Under the actual disability and record of prongs, the
  focus is on how a major life activity is substantially limited, and not on what outcomes an individual can
  achieve. Given the rules of construction, it may often be unnecessary to analyze most or all of the facts related
  to condition, manner, or duration, particularly for impairments such as those in paragraph (d)(2)(iii).
- Citation: 28 CFR 35.108(d)(3); eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:45 "At all times taking into account the principles set forth in the rules of construction"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:45 "it may be useful in appropriate cases to consider, as compared to most people in the general population, the conditions under which the individual performs the major life activity"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:46 "consideration of the difficulty, effort or time required to perform a major life activity"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:46 "the non-ameliorative effects of mitigating measures, such as negative side effects of medication or burdens associated with following a particular treatment regimen, may be considered"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:47 "the focus is on how a major life activity is substantially limited, and not on what outcomes an individual can achieve"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:48 "it may often be unnecessary to conduct an analysis involving most or all of the facts related to condition, manner, or duration"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to the definition of disabled individual in 42 CFR 435.554(a)
- Note: Could go either way, so dangerous: a caregiver told that the person they care for cannot be limited because they
  hold a job or did well in school may meet a requirement that does not apply to them, and one told that any difficulty,
  effort or pain makes an impairment substantially limiting may not meet one that does. The paragraph's own example,
  :47, is someone with a learning disability who achieves a high level of academic success and may still be
  substantially limited in reading, writing, speaking or learning. Whether an individual is substantially limited is the
  agency's determination.

### ada-record-of-impairment-defined

- Rule: Under 28 CFR 35.108, an individual has a record of such an impairment if the individual has a history of, or
  has been misclassified as having, a mental or physical impairment that substantially limits one or more major life
  activities. Whether an individual has such a record shall be construed broadly to the maximum extent permitted by
  the ADA and should not demand extensive analysis. An individual falls within this prong if they have a history of
  an impairment that substantially limited one or more major life activities when compared to most people in the
  general population, or were misclassified as having had such an impairment, and the principles of paragraph
  (d)(1) apply in determining whether an impairment substantially limited a major life activity.
- Citation: 28 CFR 35.108(e)(1) and (e)(2); eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:55 "An individual has a record of such an impairment if the individual has a history of, or has been misclassified as having, a mental or physical impairment that substantially limits one or more major life activities"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:56 "shall be construed broadly to the maximum extent permitted by the ADA and should not demand extensive analysis"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:56 "or was misclassified as having had such an impairment"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:56 "the principles articulated in paragraph (d)(1) of this section apply"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to the definition of disabled individual in 42 CFR 435.554(a)
- Note: Could go either way, so dangerous: a caregiver told that only a present impairment counts may meet a
  requirement that does not apply to them, and one told that any past illness is a record of an impairment may not
  meet one that does, since the history must be of an impairment that substantially limited a major life activity.
  Paragraph (e)(3), :57, is about a reasonable modification for a person with such a record and has no row. Whether
  a person has a record of an impairment is the agency's determination.

### ada-regarded-as-having-impairment

- Rule: Under 28 CFR 35.108, under the regarded as prong of the definition of disability, and except as paragraph
  (f)(2) sets out, an individual is regarded as having such an impairment if the individual is subjected to a
  prohibited action because of an actual or perceived physical or mental impairment, whether or not that impairment
  substantially limits, or is perceived to substantially limit, a major life activity, even if the public entity
  asserts, or may or does ultimately establish, a defense to the action prohibited by the ADA.
- Citation: 28 CFR 35.108(f) introductory text and (f)(1); eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:58 "The following principles apply under the"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:59 "if the individual is subjected to a prohibited action because of an actual or perceived physical or mental impairment"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:59 "whether or not that impairment substantially limits, or is perceived to substantially limit, a major life activity"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:59 "even if the public entity asserts, or may or does ultimately establish, a defense to the action prohibited by the ADA"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to the definition of disabled individual in 42 CFR 435.554(a)
- Note: Could go either way, so dangerous: a caregiver told that this prong needs a substantial limit may meet a
  requirement that does not apply to them, and one told that any perceived impairment is enough, with no prohibited
  action, may not meet one that does. How this prong applies to the caregiver exclusion, where no prohibited action
  may be in question, neither the section nor the preamble lines read for these rows say, and it is an open question
  in docs/domain/open-questions.md. Paragraph (f)(3), :61, is
  about liability under title II of the ADA and has no row. Whether a person is regarded as having an impairment is
  the agency's determination.

### ada-regarded-as-excludes-transitory-and-minor

- Rule: Under 28 CFR 35.108, an individual is not regarded as having such an impairment if the public entity
  demonstrates that the impairment is, objectively, both transitory and minor. A public entity may not defeat
  regarded as coverage of an individual simply by demonstrating that it subjectively believed the impairment was
  transitory and minor; it must demonstrate that the impairment is, in the case of an actual impairment, or would
  be, in the case of a perceived impairment, objectively both transitory and minor. Transitory means lasting or
  expected to last six months or less.
- Citation: 28 CFR 35.108(f)(2); eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:60 "if the public entity demonstrates that the impairment is, objectively, both"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:60 "simply by demonstrating that it subjectively believed the impairment was transitory and minor"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:60 "is defined as lasting or expected to last six months or less"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to the definition of disabled individual in 42 CFR 435.554(a)
- Note: Could go either way, so dangerous: a caregiver told that any impairment expected to last six months or less
  falls outside this prong may meet a requirement that does not apply to them, since it must also be minor, and one
  told that a transitory and minor impairment still counts under this prong may not meet one that does. The six
  months do not limit the other two prongs, as ada-impairment-under-six-months-can-substantially-limit sets out.
  Whether an impairment is transitory and minor is the agency's determination.

### ada-disability-exclusions

- Rule: Under 28 CFR 35.108, the term disability does not include transvestism, transsexualism, pedophilia,
  exhibitionism, voyeurism, gender identity disorders not resulting from physical impairments, or other sexual
  behavior disorders; compulsive gambling, kleptomania, or pyromania; or psychoactive substance use disorders
  resulting from current illegal use of drugs.
- Citation: 28 CFR 35.108(g); eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:62 "does not include"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:63 "Transvestism, transsexualism, pedophilia, exhibitionism, voyeurism, gender identity disorders not resulting from physical impairments, or other sexual behavior disorders"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:64 "Compulsive gambling, kleptomania, or pyromania"
- Source: docs/domain/sources/ecfr/2026-10-21/28-cfr-35.108.xml:65 "Psychoactive substance use disorders resulting from current illegal use of drugs"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to the definition of disabled individual in 42 CFR 435.554(a)
- Note: Could go either way, so dangerous: a caregiver told that one of these conditions makes the person they care
  for a disabled individual may not meet a requirement that does apply to them, and one told that drug addiction
  never counts may meet one that does not, since (b)(2), :14, includes drug addiction and alcoholism and (g)(3)
  leaves out only disorders resulting from current illegal use of drugs. The paragraph sets aside these conditions,
  not the person: someone with one of them may have a disability of another kind. Whether a person has a disability
  is the agency's determination.

### family-caregiver-defined

- Rule: For § 435.554, a family caregiver is an adult family member or other individual who has a significant
  relationship with, and who provides care within a broad range of assistance to, a dependent child or a disabled
  individual as § 435.554 defines both terms.
- Citation: 42 CFR 435.554(a), definition of family caregiver; 91 FR 33471
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3653 "means an adult family member or other individual who has a significant relationship with, and who provides care within a broad range of assistance to, a dependent child or a disabled individual"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:710 "(as defined in section 2 of the RAISE Family Caregivers Act)"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a neighbor or friend who gives such care and is told only relatives count
  may meet a requirement that does not apply to them, and a family caregiver who is told the definition alone
  excludes them may not meet one that does, since § 435.554(c)(3) excludes a family caregiver only if they also meet
  one of the tests of § 435.554(c)(3)(i)(A) to (C). The statute names the RAISE Family Caregivers Act's definition,
  and the preamble adapts it to the care recipients the statute names and reads it as reaching more than relatives
  and members of one household: docs/domain/cms-2454-ifc/2026-11094.xml:858 "a family caregiver is not limited to
  legally recognized relatives or members of the same household" (91 FR 33368). Whether a relationship is
  significant and whether care is within a broad range of assistance are the agency's determinations.

### guardian-defined

- Rule: For § 435.554, a guardian is an adult appointed by a court to care for and make personal decisions for a
  dependent child or disabled individual, as § 435.554 defines those terms, who cannot care for themselves, in
  accordance with applicable State law.
- Citation: 42 CFR 435.554(a), definition of guardian; 91 FR 33471
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3657 "means an adult appointed by a court to care for and make personal decisions for a dependent child or disabled individual"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3657 "who cannot care for themselves, in accordance with applicable State law"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:710 "who is the parent, guardian, caretaker relative, or family caregiver"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state rule: State guardianship law
- Note: Could go either way, so dangerous: a person who helps someone without a court's appointment and is told they
  are a guardian may not meet the requirement, and a court-appointed guardian told the role does not count may meet
  one that does not apply to them. The preamble chose care and personal decisions over financial responsibility:
  docs/domain/cms-2454-ifc/2026-11094.xml:849 "we specify that a guardian has been appointed by a court to care for
  and make personal decisions" (91 FR 33367). Who may be appointed is a matter of State law, not a state election
  under this rule. Whether a person is a guardian is the agency's determination.

### parent-defined

- Rule: For § 435.554, a parent is an individual with the legal status of a mother or father, including by adoption,
  in accordance with applicable State law, who provides some level of care to a dependent child or disabled
  individual, as § 435.554 defines those terms.
- Citation: 42 CFR 435.554(a), definition of parent; 91 FR 33471
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3661 "means an individual with the legal status of a mother or father, including by adoption, in accordance with applicable State law, who provides some level of care to a dependent child or disabled individual"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:710 "who is the parent, guardian, caretaker relative, or family caregiver"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state rule: State parentage law
- Note: Could go either way, so dangerous: a parent who gives no care and is told the legal status alone is enough
  may not meet the requirement, and a parent who does not live with the child but gives some care, told they must,
  may meet one that does not apply to them. The preamble's example of a parent who gives no care:
  docs/domain/cms-2454-ifc/2026-11094.xml:806 "an estranged parent without a relationship with their child would not
  be considered a specified excluded individual" (91 FR 33367). Unlike caretaker-relative-defined, the definition
  does not require living with the child or assuming primary responsibility. Who has the legal status is a matter of
  State law, not a state election under this rule. Whether a parent provides some level of care is the agency's
  determination.

### specified-excluded-individual-not-subject-to-community-engagement

- Rule: An individual who meets the criteria for one or more of the categories in § 435.554(c) is excluded from the
  definition of an applicable individual at § 435.551. Community engagement is not a condition of eligibility for
  specified excluded individuals.
- Citation: 42 CFR 435.554(b); 91 FR 33471
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3663 "is excluded from the definition of an applicable individual as defined at"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3663 "Community engagement is not a condition of eligibility for specified excluded individuals"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:688 "(other than a specified excluded individual"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person who meets a category and is told they must still meet the
  requirement may gather proof nobody can ask of them, and one who meets none and is told they are excluded may not
  meet it. Meeting one category is enough (:3663 "one or more of the categories"). The categories are the ten
  paragraphs of § 435.554(c), which this row does not restate; (c)(5), medical frailty, is increment 2.2's. The
  statute has the State determine who is a specified excluded individual, in accordance with standards the Secretary
  specifies (docs/domain/hr1/119hr1enr-title7-part3.md:698), and how the State verifies it is § 435.557, which
  increments 2.2 and 2.6 take. Whether a person meets a category is the agency's determination.

### specified-excluded-individual-meets-one-category

- Rule: An individual is a specified excluded individual if he or she meets one of the categories listed in
  § 435.554(c), paragraphs (c)(1) to (c)(10).
- Citation: 42 CFR 435.554(c); 91 FR 33471
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3665 "An individual is a specified excluded individual if he or she meets one of the following:"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:698 "the term ‘specified excluded individual’ means an individual, as determined by the State"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: burdensome
- Recheck: final rule; correction notice; eCFR amendment
- Note: A person who meets one category and is told they must meet more may gather proof nobody can ask of them. The
  categories are paragraphs (c)(1) to (c)(10), and (a) holds the definitions: what-matters-most.md section 12 lists
  the error "Citing the exclusions as § 435.554(a)(1)–(10)", and the preamble places them in (c), as at
  docs/domain/cms-2454-ifc/2026-11094.xml:760 "We implement this definition at new" § 435.554(c)(1) (91 FR 33365).
  The lead-in is on 91 FR 33471 and the ten paragraphs on 91 FR 33472, by the page marker on line 3666. Paragraph
  (c)(5), medical frailty, is increment 2.2's. Whether a person meets a category is the agency's determination.

### former-foster-care-child-excluded

- Rule: An individual is a specified excluded individual if they meet the definition of the eligibility group serving
  former foster care children, described at section 1902(a)(10)(A)(i)(IX) of the Act as amended by Public Law
  115-271, regardless of whether they turned age 18 on or after January 1, 2023.
- Citation: 42 CFR 435.554(c)(1); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3668 "The individual meets the definition of the eligibility group serving former foster care children, described at section 1902(a)(10)(A)(i)(IX) of the Act as amended by Public Law 115-271, regardless of whether the individual turned age 18 on or after January 1, 2023"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:700 "who is described in subsection (a)(10)(A)(i)(IX)"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a former foster youth who turned 18 before 2023 and is told the exclusion
  is only for those who turned 18 later may meet a requirement that does not apply to them, and a person who was never
  in foster care while on Medicaid, told they qualify, may not meet one that does. The group's criteria as the
  preamble reads them are in former-foster-care-criteria-apply-whatever-the-age-18-date. Public Law 115-271 is the
  SUPPORT Act, which is not stored, nor is SSA 1902(a)(10)(A)(i)(IX). Whether a person meets the group's definition is
  the agency's determination.

### former-foster-care-criteria-apply-whatever-the-age-18-date

- Rule: The preamble says States must use one set of criteria, the SUPPORT Act's for the former foster care children
  group, whether or not the individual turned age 18 on or after January 1, 2023, so an individual in the adult group
  or an applicable section 1115 demonstration may be a specified excluded individual if they are under age 26; are not
  enrolled in a group described in section 1902(a)(10)(A)(i)(I) through (VII) of the Act, even if they meet its
  requirements; were in foster care under the responsibility of any State on attaining age 18, or such higher age as
  the State elected in its title IV-E plan; and were enrolled in Medicaid in any State while in that foster care.
- Citation: Preamble to 42 CFR 435.554(c)(1); 91 FR 33365-33366
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:762 "States must use a single set of eligibility criteria, under the SUPPORT Act changes to the FFCC group"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:764 "is under age 26"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:764 "even if they meet the eligibility requirements for such group"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:764 "was in foster care under the responsibility of any State upon attaining age 18 (or such higher age as the State has elected in its title IV-E plan)"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:764 "was enrolled in Medicaid in any State while in such foster care"
- Tier: preamble
- State election: yes; the state chooses an age higher than 18, in its title IV-E plan, at which a person must have
  been in its foster care; where it has not chosen, age 18
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment
- Note: Could go either way, so dangerous: a former foster youth who aged out in another State and is told only the
  State's own foster care counts may meet a requirement that does not apply to them, and a person of 26 told they
  still qualify may not meet one that does. The paragraph starts on 91 FR 33365 and the four criteria follow the page
  marker for 33366 (:763). The preamble's example is a person who aged out at 21 in one State in 2024, moved, and is
  excluded in the other while under 26 (:764). The higher age is the State's election in its title IV-E plan, not a
  choice this rule gives. Whether a person meets each criterion is the agency's determination.

### american-indian-excluded

- Rule: An individual is a specified excluded individual if they meet the definition of Indian at 42 CFR 447.51.
- Citation: 42 CFR 435.554(c)(2); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3669 "The individual meets the definition of Indian at"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:704 "is an Indian or an Urban Indian"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:706 "is a California Indian described in section 809(a) of such Act"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a California Indian, an Alaska Native or a person eligible for the Indian
  Health Service who is told only members of a tribe count may meet a requirement that does not apply to them, and a
  person who meets none of the definition's tests, told they qualify, may not meet one that does. CMS's renew-info
  pages for the States carry the line "a member of an Indian or Urban Indian Tribe", which research L2 found leaves
  out California Indians and people eligible for the Indian Health Service whom § 447.51 covers (ledger L2-14,
  research L2 section E6); the pages are not stored, and the line was not read for this row. The preamble adopts
  § 447.51 because it holds each group the statute lists, and says States may not reverify the status:
  docs/domain/cms-2454-ifc/2026-11094.xml:771 "incorporates each of the specific groups listed in section
  1902(xx)(9)(A)(ii)(II)(aa) through (cc) of the Act" and "States will not be required to (and may not) reverify"
  (91 FR 33366). How a state verifies an exclusion is § 435.557, which increments 2.2 and 2.6 take. The definition is
  in indian-defined-at-447-51 and urban-indian-criteria-at-447-51. Whether a person meets it is the agency's
  determination.

### indian-defined-at-447-51

- Rule: Under 42 CFR 447.51, Indian means any individual defined at 25 U.S.C. 1603(13), 1603(28), or 1679(a), or who
  has been determined eligible as an Indian under 42 CFR 136.12. This means the individual is a member of a
  Federally-recognized Indian tribe; resides in an urban center and meets one or more of four criteria, in
  urban-indian-criteria-at-447-51; is considered by the Secretary of the Interior to be an Indian for any purpose; or
  is considered by the Secretary of Health and Human Services to be an Indian for purposes of eligibility for Indian
  health care services, including as a California Indian, Eskimo, Aleut, or other Alaska Native.
- Citation: 42 CFR 447.51, definition of Indian; eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/42-cfr-447.51.xml:12 "means any individual defined at 25 U.S.C. 1603(13), 1603(28), or 1679(a), or who has been determined eligible as an Indian, under 42 CFR 136.12"
- Source: docs/domain/sources/ecfr/2026-10-21/42-cfr-447.51.xml:13 "Is a member of a Federally-recognized Indian tribe"
- Source: docs/domain/sources/ecfr/2026-10-21/42-cfr-447.51.xml:19 "Is considered by the Secretary of the Interior to be an Indian for any purpose; or"
- Source: docs/domain/sources/ecfr/2026-10-21/42-cfr-447.51.xml:20 "Is considered by the Secretary of Health and Human Services to be an Indian for purposes of eligibility for Indian health care services, including as a California Indian, Eskimo, Aleut, or other Alaska Native"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.554(c)(2)
- Note: Could go either way, so dangerous: a person who qualifies only through the Secretary of Health and Human
  Services' determination, told only tribal members count, may meet a requirement that does not apply to them, and a
  person who meets none of the four tests, told they qualify, may not meet one that does. The definition's own
  opening is "As used in this part" (:4), meaning part 447; § 435.554(c)(2) brings it into the exclusion. 25 U.S.C.
  1603 and 1679 and 42 CFR 136.12 are not stored and were not read. The stored text has no source note, so it does not
  say when the definition was last amended. Whether a person meets the definition is the agency's determination.

### urban-indian-criteria-at-447-51

- Rule: Under 42 CFR 447.51's definition of Indian, an individual who resides in an urban center is an Indian if they
  meet one or more of four criteria: they are a member of a tribe, band, or other organized group of Indians,
  including those terminated since 1940 and those recognized now or in the future by the State in which they reside,
  or a descendant, in the first or second degree, of any such member; they are an Eskimo or Aleut or other Alaska
  Native; they are considered by the Secretary of the Interior to be an Indian for any purpose; or they are
  determined to be an Indian under regulations promulgated by the Secretary, which 42 CFR 400.200 defines, in the
  chapter that holds part 447, as the Secretary of Health and Human Services.
- Citation: 42 CFR 447.51, definition of Indian, paragraph (2); eCFR 2026-10-21; 42 CFR 400.200, definition of
  Secretary; eCFR 2026-10-21
- Source: docs/domain/sources/ecfr/2026-10-21/42-cfr-447.51.xml:14 "Resides in an urban center and meets one or more of the following four criteria"
- Source: docs/domain/sources/ecfr/2026-10-21/42-cfr-447.51.xml:15 "including those tribes, bands, or groups terminated since 1940 and those recognized now or in the future by the State in which they reside, or who is a descendant, in the first or second degree, of any such member"
- Source: docs/domain/sources/ecfr/2026-10-21/42-cfr-447.51.xml:16 "Is an Eskimo or Aleut or other Alaska Native"
- Source: docs/domain/sources/ecfr/2026-10-21/42-cfr-447.51.xml:17 "Is considered by the Secretary of the Interior to be an Indian for any purpose; or"
- Source: docs/domain/sources/ecfr/2026-10-21/42-cfr-447.51.xml:18 "Is determined to be an Indian under regulations promulgated by the Secretary"
- Source: docs/domain/sources/ecfr/2026-10-21/42-cfr-400.200.xml:4 "In this chapter, unless the context indicates otherwise"
- Source: docs/domain/sources/ecfr/2026-10-21/42-cfr-400.200.xml:52 "means the Secretary of Health and Human Services."
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.554(c)(2)
- Note: Could go either way, so dangerous: a descendant of a tribal member who lives in a city, or a member of a tribe
  the State recognizes, who is told only members of a federally recognized tribe count may meet a requirement that does
  not apply to them, and one who lives outside an urban center, told these criteria reach them, may not meet one that
  does. The criteria reach only an individual who resides in an urban center (:14). § 447.51 does not say which
  Secretary the last criterion means; § 400.200's definitions apply in chapter IV of title 42 unless the context
  indicates otherwise, and eCFR's ancestry API for 2026-10-21 places part 447 in that chapter, as the manifest entry for
  42-cfr-400.200.xml records. That the context does not indicate otherwise is this row's reading: the same definition
  names the Secretary of the Interior, in (2)(iii) and (3), where it means that Secretary. Whether a person meets a
  criterion is the agency's determination.

### parent-guardian-caretaker-relative-or-family-caregiver-excluded

- Rule: An individual is a specified excluded individual if they are a parent, guardian, caretaker relative, or
  family caregiver, as § 435.554(a) defines each, and, for family caregivers, meets one of the criteria the
  paragraph identifies. The paragraph cites those criteria as paragraphs (c)(1)(i)(A) through (C), which do not
  exist, and the preamble says the criteria are specified at § 435.554(c)(3)(i). The two conflict, and which governs
  is an open question.
- Citation: 42 CFR 435.554(c)(3); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3670 "The individual is a parent, guardian, caretaker relative, or family caregiver, as each is defined in this section, and for family caregivers, meets one of the criteria identified at paragraphs (c)(1)(i)(A) through (C) of this section"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:781 "must also meet certain criteria specified at new"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:710 "who is the parent, guardian, caretaker relative, or family caregiver"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a parent, guardian or caretaker relative who is told they must also meet
  a family caregiver's criteria may meet a requirement that does not apply to them, and a family caregiver who is told
  the definition alone excludes them may not meet one that does. Paragraph (c)(1) is one sentence with no
  subparagraphs (:3668), so the cross-reference names paragraphs that do not exist; the preamble places the criteria
  in (c)(3)(i): docs/domain/cms-2454-ifc/2026-11094.xml:781 "must also meet certain criteria specified at new"
  § 435.554(c)(3)(i) (91 FR 33366). Reading the cross-reference as (c)(3)(i) is an inference from those lines, and
  the June 29 correction republished only §§ 435.557 and 435.558, so the June 3 text stands. The printed words and
  the preamble conflict, and which governs is an open question in docs/domain/open-questions.md; this row picks no
  side. Each term is defined in
  caretaker-relative-defined, family-caregiver-defined, guardian-defined and parent-defined, each tied to a dependent
  child, 13 or under, or a disabled individual. Whether a person is a parent, guardian, caretaker relative or family
  caregiver is the agency's determination.

### family-caregiver-excluded-on-one-criterion

- Rule: An individual who is a family caregiver, as § 435.554(a) defines one, is a specified excluded individual if
  he or she meets one of the criteria in paragraphs (c)(3)(i)(A) to (C).
- Citation: 42 CFR 435.554(c)(3)(i); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3671 "An individual who is a family caregiver as defined in this section is a specified excluded individual if he or she meets one of the following criteria"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a family caregiver who meets one criterion and is told they need more may
  meet a requirement that does not apply to them, and one who meets none, told the definition is enough, may not meet
  one that does. The preamble says the criteria do not redefine who a family caregiver is, and apply whether the
  caregiver is paid or unpaid: docs/domain/cms-2454-ifc/2026-11094.xml:936 "These criteria apply to all family
  caregivers regardless of whether the individual is a paid or an unpaid family caregiver" (91 FR 33370). It does not
  require a family caregiver to live with or assume primary responsibility for the person: :937 "we are not requiring
  that a family caregiver reside with or assume primary responsibility" (91 FR 33370). Whether a person meets a
  criterion is the agency's determination.

### family-caregiver-living-with-care-recipient

- Rule: A family caregiver is a specified excluded individual if they primarily reside with a dependent child or
  disabled individual, as § 435.554(a) defines those terms, for whom they provide assistance that occurs on a regular
  basis and is not solely incidental in nature.
- Citation: 42 CFR 435.554(c)(3)(i)(A); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3672 "The individual primarily resides with a dependent child or disabled individual, as these terms are defined in this section, for whom he or she provides assistance that occurs on a regular basis and is not solely incidental in nature"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person who lives with and regularly helps a disabled parent, told they
  must count 80 hours, may meet a requirement that does not apply to them, and one whose help is only incidental,
  told living together is enough, may not meet one that does. The preamble says a family caregiver who lives with or
  is related to the person needs no minimum hours: docs/domain/cms-2454-ifc/2026-11094.xml:967 "are not required to
  demonstrate provision of a minimum number of caregiving hours under this regulation" (91 FR 33371). Whether a person
  primarily resides with the care recipient and whether the assistance is regular and not solely incidental are the
  agency's determinations.

### family-caregiver-relative-living-apart

- Rule: A family caregiver is a specified excluded individual if they are a relative, as the caretaker relative
  definition in § 435.554(a) specifies, without regard to its requirements to live with and to assume primary
  responsibility, of a dependent child or disabled individual for whom they provide assistance that occurs on a
  regular basis and is not solely incidental in nature, and with whom they do not reside.
- Citation: 42 CFR 435.554(c)(3)(i)(B); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3673 "without regard to the requirements to live with and to assume primary responsibility"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3673 "for whom he or she provides assistance that occurs on a regular basis and is not solely incidental in nature, and with whom he or she does not reside"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a daughter who lives apart from and regularly helps a disabled mother, told
  she must live with her, may meet a requirement that does not apply to her, and a relative whose help is only
  incidental, told being related is enough, may not meet one that does. The relatives are those of
  caretaker-relative-defined. Whether the relationships a state may add under
  caretaker-relative-other-relationships-at-state-option count here, neither the paragraph nor the preamble lines read
  for this row say, and it is an open question in docs/domain/open-questions.md. No minimum hours apply (:967).
  Whether a person is such a relative and whether the assistance is regular and not solely incidental are the
  agency's determinations.

### family-caregiver-unrelated-living-apart-80-hours

- Rule: A family caregiver is a specified excluded individual if they do not reside with and are not a relative, as
  the caretaker relative definition in § 435.554(a) specifies, without regard to its requirements to live with and to
  assume primary responsibility, of a dependent child or disabled individual for whom they provide not less than 80
  hours of assistance that is not solely incidental in nature per month.
- Citation: 42 CFR 435.554(c)(3)(i)(C); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3674 "The individual does not reside with and is not a relative"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3674 "for whom he or she provides not less than 80 hours of assistance that is not solely incidental in nature per month"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a friend or neighbor who gives fewer than 80 hours a month and is told
  they are excluded may not meet the requirement, and one who gives 80 or more, told only relatives count, may meet
  one that does not apply to them. The preamble reads 80 hours as about 20 hours a week:
  docs/domain/cms-2454-ifc/2026-11094.xml:981 "roughly equivalent to an average of 20 hours per week" (91 FR 33371).
  What happens to hours below 80 is in caregiving-hours-below-80-count-as-unpaid-work. The relatives are those of
  caretaker-relative-defined; whether the relationships a state may add under
  caretaker-relative-other-relationships-at-state-option count here, neither the paragraph nor the preamble lines read
  for this row say, and it is an open question in docs/domain/open-questions.md. Whether a person gives 80
  hours of assistance that is not solely incidental in a month is the agency's determination.

### caregiving-hours-below-80-count-as-unpaid-work

- Rule: The preamble says a person who meets the family caregiver definition but gives fewer than 80 hours a month
  of assistance to a dependent child or disabled individual they are neither related to nor live with is an
  applicable individual unless another exclusion applies, and the hours of assistance count as unpaid work under
  § 435.552(b). In its example, 55 hours a month of such assistance count toward compliance, and the person needs 25
  more hours a month of the activities the statute lists.
- Citation: Preamble to 42 CFR 435.554(c)(3)(i)(C); 91 FR 33371
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:983 "Such a person would be an applicable individual unless eligible for other exclusions"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:983 "the hours of assistance provided by such an individual would count as unpaid work under"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:983 "those 55 hours would count towards compliance with the community engagement requirement, and the family caregiver would need 25 additional hours a month"
- Tier: preamble
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: burdensome
- Recheck: final rule; correction notice; CMS guidance
- Note: A caregiver short of 80 hours who is told the hours count for nothing may do more than the requirement asks.
  The preamble says the same where it defines work, at docs/domain/cms-2454-ifc/2026-11094.xml:443 "The unpaid work of
  a family caregiver as defined at" § 435.554(a) (91 FR 33355). § 435.552(b)'s unpaid work is
  unpaid-work-other-than-community-service. Whether hours of assistance count as unpaid work for a person is the
  agency's determination.
- Corrected: 2026-12-01: the Note said "§ 435.552(b), which defines work, has no row yet; increment 2.4 takes it.";
  read in docs/domain/cms-2454-ifc/2026-11094.xml:3561: increment 2.4 wrote the row on § 435.552(b)'s unpaid work.

### more-than-one-excluded-in-a-residence

- Rule: In residences with more than one parent, guardian, caretaker relative, or family caregiver, multiple
  individuals who meet the definitions in § 435.554(a) may each qualify as a specified excluded individual.
- Citation: 42 CFR 435.554(c)(3)(ii); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3675 "In residences with more than one parent, guardian, caretaker relative, or family caregiver, multiple individuals who meet the relevant definitions at paragraph (a) of this section may qualify as a specified excluded individual as described in this section"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: burdensome
- Recheck: final rule; correction notice; eCFR amendment
- Note: A second parent or caregiver in the home who is told only one person can be excluded may meet a requirement
  that does not apply to them. The preamble chose this to align with SNAP, whose time limit exemption reaches
  everyone in a SNAP household with someone 13 or under: docs/domain/cms-2454-ifc/2026-11094.xml:933 "allows
  multiple parents, caretaker relatives, guardians, and/or family caregivers in a single residence to qualify for the
  exclusion" (91 FR 33370). The discussion begins on 91 FR 33369 (:908) and the SNAP comparison follows the 33370
  marker (:909). Each person must still meet the definitions and criteria. Whether each person does is the agency's
  determination.

### veteran-with-total-disability-rating-excluded

- Rule: An individual is a specified excluded individual if they are a veteran with a temporary or permanent
  disability from the Department of Veterans Affairs, rated as 100 percent (total) under 38 U.S.C. 1155.
- Citation: 42 CFR 435.554(c)(4); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3676 "The individual is a veteran with a temporary or permanent disability from the Department of Veterans Affairs, rated as 100 percent (total) under 38 U.S.C. 1155"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:712 "who is a veteran with a disability rated as total under section 1155 of title 38"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a veteran with a temporary total rating who is told only a permanent one
  counts may meet a requirement that does not apply to them, and a veteran rated below 100 percent and not paid at
  the total rate, told any rating counts, may not meet one that does. The preamble says a temporary or a permanent
  total rating qualifies: docs/domain/cms-2454-ifc/2026-11094.xml:990 "VA may assign total disability ratings that
  are permanent or temporary; either would qualify an individual for the exclusion, if rated at 100 percent"
  (91 FR 33372). Veterans paid at the total rate for individual unemployability are in
  veteran-paid-at-total-rate-for-unemployability-excluded. 38 U.S.C. 1155 is not stored. Whether a person is a veteran
  with such a rating is the agency's determination.

### veteran-paid-at-total-rate-for-unemployability-excluded

- Rule: The preamble says veterans who receive total disability based on individual unemployability, which pays
  veterans with service-connected disabilities 100 percent compensation if they cannot secure or maintain substantial
  gainful employment even where their combined rating is below 100 percent, must be treated by States in the same
  manner as veterans with a combined rating of 100 percent, and so meet the exclusion.
- Citation: Preamble to 42 CFR 435.554(c)(4); 91 FR 33372
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:991 "which allows veterans with service-connected disabilities to receive 100 percent compensation if they cannot secure or maintain"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:991 "must be treated by States in the same manner as all other veterans who have a combined disability rating of 100 percent, thus meeting the exclusion"
- Tier: preamble
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: burdensome
- Recheck: final rule; correction notice; CMS guidance
- Note: A veteran paid at the total rate for unemployability who is asked only about a 100 percent rating may meet a
  requirement that does not apply to them. what-matters-most.md section 12 lists the error "Veterans need a 100%
  schedular rating"; this row and veteran-with-total-disability-rating-excluded are the correction, that a temporary
  or permanent total rating counts, and so does individual unemployability. Research L2 found that CMS's MACPro
  guide for the State plan page does not mention individual unemployability and does not contradict the preamble
  (research L2 section E3); the guide is not stored. The preamble also says a permanent and total rating may not be
  reverified and a temporary one is reverified at least once every 12 months (:992); how a state verifies an
  exclusion is § 435.557, which increments 2.2 and 2.6 take. Whether a person receives compensation at the total rate
  is the agency's determination.

### tanf-work-requirement-compliant-excluded

- Rule: An individual is a specified excluded individual if they are compliant with any requirements imposed by the
  State in accordance with section 407 of the Act.
- Citation: 42 CFR 435.554(c)(6); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3688 "The individual is compliant with any requirements imposed by the State, in accordance with section 407 of the Act"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:728 "is in compliance with any requirements imposed by the State pursuant to section 407"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state rule: State TANF work requirements
- Note: Could go either way, so dangerous: a person in TANF who meets its work requirements and is told they must
  also meet Medicaid's may do more than it asks, and one subject to TANF's requirements but not meeting them, told
  they are excluded, may not meet Medicaid's. Section 407 is TANF's work requirements, and the test is compliance,
  unlike SNAP's in snap-household-member-not-exempt-from-work-requirement-excluded. The preamble sets no uniform
  definition of compliance, so the State Medicaid agency assesses compliance with the TANF work requirements the
  State sets, and says States should not rely on or require reporting from the individual:
  docs/domain/cms-2454-ifc/2026-11094.xml:1236 "the State Medicaid agency should assess whether the individual is
  compliant with the specific TANF work requirements established by the State" and "States should not rely on or
  require reporting from the individual" (91 FR 33377). Section 407 is not stored. Whether a person is compliant is
  the agency's determination.

### snap-household-member-not-exempt-from-work-requirement-excluded

- Rule: An individual is a specified excluded individual if they are a member of a household that receives
  Supplemental Nutrition Assistance Program (SNAP) benefits under 7 U.S.C. 2015 and are not exempt from a work
  requirement under that Act.
- Citation: 42 CFR 435.554(c)(7); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3689 "The individual is a member of a household that receives Supplemental Nutrition Assistance Program (SNAP) benefits under 7 U.S.C. 2015 and is not exempt from a work requirement under such Act"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:730 "is a member of a household that receives supplemental nutrition assistance program benefits under the Food and Nutrition Act of 2008 and is not exempt from a work requirement under such Act"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person in a SNAP household who is subject to SNAP's work rules but not
  meeting them, and is told the test is meeting them, may meet a requirement that does not apply to them, and a person
  exempt from SNAP's work rules, told any SNAP household member is excluded, may not meet one that does.
  what-matters-most.md section 12 lists the error "The SNAP test is complying with SNAP work rules"; the correction is
  that the test is being subject to them, in a household that receives SNAP. Research L2 found CMS's renew-info pages
  say people "already meet" SNAP work requirements, against the regulation (research L2 finding 13); the pages are not
  stored. What household means here no CMS document defines; research L2 reads it as the SNAP household, an inference
  it labels open (research L2 finding 21), and it is an open question in docs/domain/open-questions.md. 7 U.S.C.
  2015 is not stored. Whether a person's household receives SNAP and
  whether they are exempt are the agency's determinations.

### snap-exclusion-covers-general-and-time-limit-work-requirements

- Rule: The preamble reads "not exempt from" a SNAP work requirement as "subject to" one. The State need only
  determine that the individual is in a household that receives SNAP benefits and is not exempt from SNAP work
  requirements, and does not need to confirm that the individual is in fact compliant with them. Because the statute
  does not say which SNAP work requirements apply, both apply: an individual in a household receiving SNAP who is not
  exempt from the general work requirement, the time limit work requirement, or both is a specified excluded
  individual.
- Citation: Preamble to 42 CFR 435.554(c)(7); 91 FR 33377
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1245 "If an individual is in a household that receives SNAP benefits and is subject to a work requirement under the SNAP program, they meet the definition of a specified excluded individual"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1246 "the State does not need to confirm that the individual is in fact compliant with SNAP work requirements"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1246 "were not exempt from the general work requirement, time limit work requirement, or both"
- Tier: preamble
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: burdensome
- Recheck: final rule; correction notice; CMS guidance
- Note: A person subject only to SNAP's time limit work requirement who is told only the general one counts may meet
  a requirement that does not apply to them. This is the SNAP breadth of ledger L2-12, which research L2 read on CMS's
  overview deck of 2026-07-27, slide 18, as "general or time limit" work requirements (research L2 section E5); the
  deck is not stored, and the preamble lines here say the same. The two requirements are sections 6(d)(1) and 6(o) of
  the Food and Nutrition Act of 2008 (:1246), which are not stored. Whether a person is exempt from either is the
  agency's determination, made with the SNAP agency, as the preamble asks (:1246).

### treatment-program-participant-excluded

- Rule: An individual is a specified excluded individual if they are participating in a drug addiction or alcoholic
  treatment and rehabilitation program, as defined in section 3(h) of the Food and Nutrition Act of 2008 (7 U.S.C.
  2012(h)). States may establish a minimum time commitment, consistent with appropriate clinical guidelines, for
  participation in such a program.
- Citation: 42 CFR 435.554(c)(8); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3690 "The individual is participating in a drug addiction or alcoholic treatment and rehabilitation program, as defined in section 3(h) of the Food and Nutrition Act of 2008 (7 U.S.C. 2012(h))"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3690 "States may establish a minimum time commitment, consistent with appropriate clinical guidelines, for participation in such a program"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:732 "who is participating in a drug addiction or alcoholic treatment and rehabilitation program"
- Tier: regulation
- State election: yes; the state chooses a minimum time commitment for participation in such a program, consistent
  with appropriate clinical guidelines; where it has not chosen, the rule sets no minimum and the person need only be
  participating
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment
- Note: Could go either way, so dangerous: a person in a recovery group that is not such a program, told they are
  excluded, may not meet the requirement, and a person in treatment told they need a set number of hours the state
  never set may meet one that does not apply to them. Research L2 found CMS's renew-info pages say "SUD treatment
  program or recovery program", wider than a program under 7 U.S.C. 2012(h) (ledger L2-14, research L2 section E6);
  the pages are not stored. What section 3(h) defines, as the preamble gives it, is in
  treatment-program-defined-by-food-and-nutrition-act. A substance use disorder can also bear on medical frailty,
  § 435.554(c)(5), which increment 2.2 takes, and the privacy duty of § 435.557(f)(2) for data on this exclusion goes
  with increment 2.2's rows. No state fact records a Colorado minimum. Whether a person is participating is the
  agency's determination.

### treatment-program-defined-by-food-and-nutrition-act

- Rule: The preamble says section 3(h) of the Food and Nutrition Act of 2008 defines a drug addiction or alcoholic
  treatment and rehabilitation program as any such program conducted by a private non-profit organization or
  institution, or a publicly operated community mental health center under part B of title XIX of the Public Health
  Service Act, to provide treatment that can lead to the rehabilitation of drug addicts or alcoholics. States will
  need to determine which programs meet the definition, and CMS sets no minimum time commitment for participation.
- Citation: Preamble to 42 CFR 435.554(c)(8); 91 FR 33378
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1263 "to mean any such program conducted by a private non-profit organization or institution, or a publicly operated community mental health center under part B of title XIX of the Public Health Service Act to provide treatment that can lead to the rehabilitation of drug addicts or alcoholics"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1263 "States will need to determine which rehabilitation and treatment programs meet this definition for purposes of this exclusion"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1263 "We are not establishing a minimum time commitment requirement"
- Tier: preamble
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: A person in a peer recovery group or other support that is not such a program, told any recovery program
  counts, may not meet the requirement. The definition is the preamble's paraphrase of 7 U.S.C. 2012(h), which is not
  stored and was not read. Line 1263 is on 91 FR 33378, after the page marker on line 1249. Which programs in a state
  meet the definition is the state's determination, and whether a person participates in one is the agency's.

### inmate-of-public-institution-excluded

- Rule: An individual is a specified excluded individual if they are an inmate of a public institution, as
  § 435.1010 defines it.
- Citation: 42 CFR 435.554(c)(9); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3691 "The individual is an inmate of a public institution, as defined at"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:734 "who is an inmate of a public institution"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person in jail who is told they must still meet the requirement may
  gather proof nobody can ask of them, and a person in a medical institution, told they count as an inmate, may not
  meet it. What § 435.1010 says is in inmate-of-a-public-institution-defined and public-institution-defined, read in
  eCFR's copy of 2026-11-10; what the preamble says it means is in inmate-means-held-involuntarily-in-custody. The
  months after release are a mandatory exception, § 435.553(b), in
  inmate-in-the-3-months-before-the-month-is-a-mandatory-exception. Whether a person is an inmate of a public
  institution is the agency's determination.
- Corrected: 2026-11-13: the Note said "§ 435.1010 is stored only in the derived copy
  docs/domain/supporting-regs/42cfr-supporting-sections.txt and was not read for this row" and "which increment 2.3
  takes"; § 435.1010 is now stored and was read, and the Rule says neither more nor less than the section; read in
  docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:8 and :40.

### inmate-means-held-involuntarily-in-custody

- Rule: The preamble says an individual is an inmate of a public institution if they are in custody and held
  involuntarily through operation of law enforcement. Public institutions do not include educational or vocational
  training institutions, child care institutions, or medical institutions, institutions for mental diseases among
  them. Inmates include individuals in correctional institutions such as State or Federal prisons, local jails,
  detention facilities, or other penal settings.
- Citation: Preamble to 42 CFR 435.554(c)(9); 91 FR 33378
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1267 "We consider an individual to be an inmate of a public institution if the individual is in custody and held involuntarily through operation of law enforcement"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1270 "Public institutions do not include educational or vocational training institutions; child care institutions; or medical institutions, including institutions for mental diseases (IMDs)"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1270 "Inmates of public institutions include individuals in correctional institutions such as State or Federal prisons, local jails, detention facilities, or other penal settings"
- Tier: preamble
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: Could go either way, so dangerous: a person in an institution for mental diseases who is told they are an
  inmate may not meet the requirement, and a person held in a local jail, told only prisons count, may gather proof
  nobody can ask of them. The preamble adopts § 435.1010's long-standing definitions (:1267, :1276), which this row
  paraphrases as the preamble gives them. Its footnote 80, on the reading that an inmate is in custody and held
  involuntarily (:1268), cites CMCS SHO letter #16-007 of April 28, 2016 (:1280 to :1282), stored as
  docs/domain/sources/cms/sho-16-007.pdf; what the letter says on who is an inmate, in each setting it names, is in
  inmate-held-involuntarily-whatever-the-custody-label and the rows after it, and whether its readings decide who is
  an inmate for § 435.554(c)(9) beyond this one is an open question.
  Read against § 435.1010, the Rule says more and less than the section. The
  section's test is living in a public institution, and a person there for a temporary period pending other
  arrangements is not an inmate (inmate-of-a-public-institution-defined); the preamble says when it considers a
  person an inmate. The section leaves a child-care institution out of public institution only with respect to
  children for whom foster care maintenance payments are made under title IV-E and children receiving AFDC foster
  care under title IV-A, where the preamble leaves out child care institutions; it names no educational or
  vocational training institution among its exclusions, and says instead that a person in one for education or
  training is not an inmate; it also leaves out intermediate care facilities and publicly operated community
  residences that serve no more than 16 residents, which the preamble does not name; and it does not say whether an
  institution for mental diseases is a medical institution (public-institution-defined). Which governs where they
  differ is the open question on which places are not public institutions. Lines 1267 and 1270 are on 91 FR 33378.
- Corrected: 2026-11-13: the Note said "§ 435.1010 was not read."; § 435.1010 is now stored, and read against it
  the Rule, which gives the preamble's words, says more and less than the section, as the Note now says; read in
  docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:8 to :10 and :40 to :46.
- Corrected: 2026-11-14: the Note said "paraphrases as the preamble gives them." with nothing after it on the
  preamble's footnote 80, which cites CMCS SHO letter #16-007, now stored; full review 2026-11-14, red team R4-10;
  read in docs/domain/cms-2454-ifc/2026-11094.xml:1280 to :1282.

### pregnant-or-postpartum-excluded

- Rule: An individual is a specified excluded individual if they are pregnant or entitled to postpartum medical
  assistance under section 1902(e)(5) or (16) of the Act.
- Citation: 42 CFR 435.554(c)(10); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3692 "The individual is pregnant or entitled to postpartum medical assistance under section 1902(e)(5) or (16) of the Act"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:736 "who is pregnant or entitled to postpartum medical assistance under paragraph (5) or (16) of subsection (e)"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person entitled to postpartum coverage who is told it ended at 60 days
  may meet a requirement that does not apply to them, and one past the end of their state's postpartum period, told
  they are still excluded, may not meet one that does. How long the postpartum period runs is in
  postpartum-period-runs-from-the-end-of-pregnancy. SSA 1902(e)(5) and (e)(16) are not stored. Whether a person is
  pregnant or entitled to postpartum medical assistance is the agency's determination.

### postpartum-period-runs-from-the-end-of-pregnancy

- Rule: The preamble says section 1902(e)(5) of the Act, implemented at § 435.170, gives continuous eligibility
  during pregnancy and through the end of the month in which the 60-day postpartum period following the end of
  pregnancy concludes, and section 1902(e)(16) gives a State option, from April 1, 2022, of continuous and extended
  coverage during pregnancy and for 12 months after the end of the pregnancy. Any woman receiving Medicaid under
  either while in the State plan adult group or a relevant section 1115(a)(2) demonstration population is a specified
  excluded individual during the relevant postpartum period.
- Citation: Preamble to 42 CFR 435.554(c)(10); 91 FR 33378-33379
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1313 "through the end of the month in which the 60-day postpartum period following the end of pregnancy concludes"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1313 "for continuous and extended coverage for women during pregnancy and for 12 months after the end of the pregnancy"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1318 "is a specified excluded individual during the relevant postpartum period"
- Tier: preamble
- State election: yes; the state chooses whether to give continuous and extended coverage for 12 months after the
  end of pregnancy under SSA 1902(e)(16); where it has not chosen, the postpartum period runs to the end of the month
  in which the 60-day period following the end of pregnancy concludes
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment
- Note: Could go either way, so dangerous: a person in a state with 12 months of postpartum coverage who is told it
  lasts 60 days may meet a requirement that does not apply to them, and one in a state without it, told 12 months,
  may not meet one that does. what-matters-most.md section 12 lists the error "Postpartum is 60 days"; the correction
  is that it is often 12 months under SSA 1902(e)(16). The preamble says that as of May 2026, 48 States, the District
  of Columbia and the U.S. Virgin Islands had elected the 12 months (:1316, 91 FR 33378); Colorado is not named, and no
  state fact records whether Colorado elected it. Research L2 found CMS's renew-info pages say "given birth in the last
  12 months", narrower than postpartum coverage, which follows any end of pregnancy (ledger L2-14, research L2 section
  E6); the pages are not stored. The (e)(16) election is a State plan option, not a choice this rule gives. The
  paragraph runs onto 91 FR 33379 at the page marker on line 1317. Whether a person is entitled to postpartum
  coverage, and when their period ends, is the agency's determination.

### no-waiver-of-community-engagement

- Rule: CMS will not approve a section 1115 demonstration project that waives, in whole or in part, the community
  engagement provisions of section 1902(xx) of the Act.
- Citation: 42 CFR 435.563(a); 91 FR 33479
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:4162 "CMS will not approve a section 1115 demonstration project that waives, in whole or in part, the community engagement provisions of section 1902(xx) of the Act"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:748 "Notwithstanding section 1115(a), the provisions of this subsection may not be waived"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: A person who is told their state has a waiver from the requirement may not meet it. what-matters-most.md
  section 12 lists the error "A State can get an 1115 waiver from this"; this row is the correction, that no waiver
  path exists. The statute is SSA 1902(xx)(10). The section's heading names it a prohibition of waivers:
  docs/domain/cms-2454-ifc/2026-11094.xml:4161 "Prohibition of waivers of the community engagement requirement". The
  statute separately lets the Secretary exempt a State that shows a good faith effort to comply, in its paragraph
  (11), docs/domain/hr1/119hr1enr-title7-part3.md:750 "SPECIAL IMPLEMENTATION RULE"; § 435.560 carries that
  exemption, and increment 2.7 takes it. What a state that runs the requirement through a demonstration must do is
  in demonstration-must-meet-every-community-engagement-requirement.

### demonstration-must-meet-every-community-engagement-requirement

- Rule: A State implementing the community engagement provisions of section 1902(xx) of the Act through section 1115
  demonstration authority must ensure compliance with each of the requirements of section 1902(xx) of the Act.
- Citation: 42 CFR 435.563(b); 91 FR 33479
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:4164 "A State implementing the community engagement provisions of section 1902(xx) of the Act through section 1115 demonstration authority must ensure compliance with each of the requirements of section 1902(xx) of the Act"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:564 "or, at the option of the State under a waiver or demonstration project under section 1115 or the State plan"
- Tier: regulation
- State election: no
- Verified: 2026-10-23, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: A person in a state that runs the requirement through a demonstration, who is told the demonstration's own
  terms take the place of the statute's, may do less than it requires. The statute lets a State begin earlier at its
  option under a section 1115 demonstration or the State plan (SSA 1902(xx)(1), :564), as § 435.559(b) does
  (docs/domain/cms-2454-ifc/2026-11094.xml:3997). The page marker 33480 falls inside the paragraph after its words
  (:4165), so its page is 91 FR 33479. Whether a state's demonstration complies is not a determination about a
  person, and this row does not decide it.

## People who are medically frail or have special medical needs

### medically-frail-or-special-medical-needs-excluded

- Rule: An individual is a specified excluded individual if they are medically frail or otherwise have special
  medical needs, as § 435.554(c)(5) sets out for this exclusion.
- Citation: 42 CFR 435.554(c)(5); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3677 "The individual is medically frail or otherwise has special medical needs. For purposes of this exclusion:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3665 "An individual is a specified excluded individual if he or she meets one of the following:"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:714 "who is medically frail or otherwise has special medical needs (as defined by the Secretary), including an individual"
- Tier: regulation
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling
- Note: Could go either way, so dangerous: a person who is medically frail and is told they must still meet the
  requirement may gather proof nobody can ask of them, and a person who is not, told a health condition alone
  excludes them, may not meet it. The statute is SSA 1902(xx)(9)(A)(ii)(V), which leaves the definition to the
  Secretary and names five groups it includes (docs/domain/hr1/119hr1enr-title7-part3.md:714 to :724); the court in
  Massachusetts v. Oz read those groups as a floor the definition may not narrow, as
  medically-frail-impairment-phrase-vacated records. The definition is in medically-frail-defined, its five groups
  in the five rows after the two court rows, and the State's list of conditions in the four rows after those. How
  the State verifies the status is § 435.557(f), whose rows follow in this topic. Paragraph (c)(5) is on 91 FR
  33472, after the page marker on line 3666. Whether a person is medically frail is the agency's determination.

### medically-frail-defined

- Rule: As printed, § 435.554(c)(5)(i) defines an individual who is medically frail or otherwise has special medical
  needs as an individual whose physical, mental, or other behavioral health condition significantly impairs the
  individual's ability to comply with the community engagement requirement and who is in one of the five groups of
  paragraphs (c)(5)(i)(A) to (E). On 2026-10-29 a federal court declared unlawful, and vacated and set aside, the
  words "whose physical, mental, or other behavioral health condition significantly impairs the individual's ability
  to comply with the community engagement requirement in this subpart and is an individual", and enjoined the
  defendants, CMS and HHS and the officials heading them in their official capacities, their agents, employees,
  appointees, successors and anyone acting in concert or participation with them from applying them to the plaintiff
  states, Colorado among them. In those states the definition is therefore an individual in one of the five groups.
  Whether the vacatur, which names no party, has the same effect for the states that did not sue, in CMS's practice, is
  an open question.
- Citation: 42 CFR 435.554(c)(5)(i); 91 FR 33472; Massachusetts v. Oz, D. Mass. No. 1:26-cv-12962, docket entry 148,
  pp. 1-2
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3678 "An individual who is medically frail or otherwise has special medical needs is defined as an individual whose physical, mental, or other behavioral health condition significantly impairs the individual's ability to comply with the community engagement requirement in this subpart and is an individual:"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:22 "is DECLARED unlawful, and"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:23 "VACATED and SET ASIDE pursuant to 5 U.S.C."
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:29 "enforcing, or otherwise applying this provision to Plaintiff States."
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:15 "State of Colorado"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:714 "who is medically frail or otherwise has special medical needs (as defined by the Secretary), including an individual"
- Tier: regulation
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling: an appeal, a stay or a new order in
  Massachusetts v. Oz, D. Mass. 1:26-cv-12962, or a ruling in Taylor v. Kennedy, D. Md. 1:26-cv-03705
- Note: Could go either way, so dangerous: a person in one of the five groups who is told the vacated words still
  apply, so that their condition must keep them from meeting the requirement, may meet a requirement that does not
  apply to them, and a person told that a health condition alone puts them in a group, without the group's own
  terms, may not meet one that does. The order names the words it vacates as the part of the rule that defines
  medically frail or special medical needs to include them
  (docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:16 to :23), and what it did, and its
  reach, are in medically-frail-impairment-phrase-vacated. Decision record 0013 has this row quote the text as
  printed and cite the order. The June 29 correction republished only §§ 435.557 and 435.558, so the June 3 text
  is the printed text. The government told the court that CMS was likely to reimpose the provisions by a
  supplemental interim final rule if the court vacated them (docket entry 142, ECF page 19, as decision record 0013
  records); entry 142 is not stored. Taylor v. Kennedy, D. Md. 1:26-cv-03705, still challenges the words (ledger
  L1-12). The open question on the vacatur's reach is in docs/domain/open-questions.md, and this row
  picks no side on it. Whether a person is medically frail is the agency's determination.

### medically-frail-impairment-phrase-vacated

- Rule: On 2026-10-29, in Massachusetts v. Oz, the U.S. District Court for the District of Massachusetts declared
  unlawful, and vacated and set aside under 5 U.S.C. 706(2), the portion of the interim final rule that defines
  medically frail or special medical needs to include "whose physical, mental, or other behavioral health condition
  significantly impairs the individual's ability to comply with the community engagement requirement in this subpart
  and is an individual". It enjoined the defendants, CMS and HHS and the officials heading them in their official
  capacities, their agents, employees, appointees, successors and anyone acting in concert or participation with
  them from implementing, enforcing, retroactively enforcing, or otherwise applying that provision to the plaintiff
  states, Colorado among them. The vacatur names no party, the injunction names the plaintiff states, and the order
  states no end date for either. The court's memorandum holds that the five groups the statute names set a floor
  for the term from which CMS lacked discretion to deviate, and that CMS lacked authority to exclude any subset of
  individuals in them. Whether the vacatur reaches the states that did not sue, in CMS's practice, is an open
  question.
- Citation: Massachusetts v. Oz, D. Mass. No. 1:26-cv-12962, docket entry 148, pp. 1-2; docket entry 147, pp. 1-2, 9, 11
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:18 "33348 (June 3, 2026), which defines"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:20 "behavioral health condition significantly impairs the individual"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:22 "is DECLARED unlawful, and"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:23 "VACATED and SET ASIDE pursuant to 5 U.S.C."
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:26 "b) Defendants, their agents, employees, appointees, successors, and"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:27 "anyone acting in concert or participation with Defendants are"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:28 "hereby ENJOINED from implementing, enforcing, retroactively"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:29 "enforcing, or otherwise applying this provision to Plaintiff States."
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:15 "State of Colorado"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:24 "in his official capacity as Director"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:27 "the Centers for Medicare &"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:28 "Medicaid Services (CMS)"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:28 "in his official capacity as"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:29 "Secretary of the U.S. Department of Health & Human Services; and the U.S."
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:30 "Department of Health & Human Services (collectively, the Government)"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:209 "definitional floor for the term"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:210 "discretion to deviate"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:252 "authority to exclude any subset of individuals in the five subcategories"
- Tier: court
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: court ruling: an appeal, a stay or a new order in Massachusetts v. Oz, or a ruling in Taylor v. Kennedy,
  D. Md. 1:26-cv-03705; date 2026-12-28: the time to appeal ends unless something on the docket moves it (decision
  record 0014); final rule: including a supplemental interim final rule; CMS guidance
- Note: Could go either way, so dangerous: a person in one of the five groups, told the vacated words still apply,
  may meet a requirement that does not apply to them, and a person told the ruling ended the requirement, or
  excluded everyone with a health condition, may not meet one that does. The words are those printed in
  § 435.554(c)(5)(i) (docs/domain/cms-2454-ifc/2026-11094.xml:3678), and medically-frail-defined quotes the text as
  printed. Entry 149, the judgment, enters judgment for the plaintiffs on Count I, the claim that the definition is
  contrary to law (entry 147, p. 6), and dismisses the case:
  docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-149.txt:19 "Judgment is entered in favor of
  plaintiffs as to Count I" and :20 "This case is hereby DISMISSED". The memorandum did not
  decide whether the definition is also arbitrary and capricious (entry 147, p. 11 n.7). It upheld two other
  provisions the States challenged, which this topic's § 435.557(f) rows carry (entry 147, p. 12). The preamble
  statements that explain the vacated words are at docs/domain/cms-2454-ifc/2026-11094.xml:1020 and :1021 (91 FR
  33373), the second saying a person able to perform 80 hours per month of qualifying activities would not qualify;
  :1195 (91 FR 33376); :1208 (91 FR 33377); :1927 (91 FR 33405); and the parts of :1027, :1030, :1036 and :1100
  (91 FR 33374), :1131, :1133, :1154 and :1155 (91 FR 33375), :1188 to :1190 and :1204 (91 FR 33376) and :1937
  (91 FR 33406) that tie a group to the vacated words. The orders do not name them, and no row carries them,
  because each explains words no longer in force in the plaintiff states. Research L2 found CMS's renew-info pages
  list the frailty groups without the vacated words and rated that dangerous (ledger L2-14, research L2 section
  E6); since 2026-10-29, leaving the words out is right in the plaintiff states. The pages are not stored, and
  whether they match each group's own terms was not checked. Taylor v. Kennedy, D. Md. 1:26-cv-03705, also
  challenges the words (ledger L1-12), and on 2026-10-29 its docket held no order on a challenged provision, as
  the delivery plan's section 2.2 records. The time to appeal runs to 2026-12-28, 60 days after the judgment under
  Federal Rule of Appellate Procedure 4(a)(1)(B), as decision record 0013 records, and that rule gives the 60 days
  to any party when a United States agency or officer is one, so the States may appeal too. Rule 4 is not stored, and a
  timely motion to alter or amend the judgment under Federal Rule of Civil Procedure 59(e), not stored either, would
  restart the time (Federal Rule of Appellate Procedure 4(a)(4)(A)(iv)), as the skill's watch list says. Whether a
  person is medically frail is the agency's determination.
- Corrected: 2026-11-04: the Recheck said "date 2026-12-28: the time to appeal ends"; decision record 0014: another
  party's notice, a motion, an extension or a reopening can move the date.

### six-months-without-penalty-for-plaintiff-states

- Rule: Entry 148, the order of 2026-10-29, enjoins the defendants, CMS and HHS and the officials heading them in
  their official capacities, their agents, employees, appointees, successors and anyone acting in concert or
  participation with them from penalizing the plaintiff states, Colorado among them, "for any errors or delays in
  implementing the IFR for a period of six months following the date of this order". Entry 147, the memorandum,
  says "the States should receive a 6-month stay of enforcement as to any determination that an individual does or
  does not qualify as" medically frail "within the scope of H.R. 1". The order reaches errors or delays in
  implementing the whole rule, and the memorandum reaches determinations of medical frailty. Which of the two
  describes the six months is an open question. Neither gives an end date, and the memorandum says the stay has no
  impact on the January 1, 2027 deadline for implementation.
- Citation: Massachusetts v. Oz, D. Mass. No. 1:26-cv-12962, docket entry 148, p. 2; docket entry 147, pp. 1-2, 15-16
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:11 "October 29, 2026"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:30 "c) Defendants, their agents, employees, appointees, successors, and"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:31 "anyone acting in concert or participation with Defendants are"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:32 "ENJOINED from penalizing Plaintiff States for any errors"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:33 "or delays in implementing the IFR for a period of six months"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:34 "following the date of this order."
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:15 "State of Colorado"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:24 "in his official capacity as Director"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:27 "the Centers for Medicare &"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:28 "Medicaid Services (CMS)"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:28 "in his official capacity as"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:29 "Secretary of the U.S. Department of Health & Human Services; and the U.S."
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:30 "Department of Health & Human Services (collectively, the Government)"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:368 "the court agrees that the States should receive a 6-month stay of"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:372 "as to any determination that an individual does or does not"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:373 "within the scope of H.R. 1."
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:381 "this stay of enforcement has no impact on the"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:382 "January 1, 2027, deadline for implementation"
- Tier: court
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: court ruling: an appeal, a stay or a new order in Massachusetts v. Oz; date 2026-12-28: the time to
  appeal ends unless something on the docket moves it (decision record 0014); date 2027-04-29: six months from the
  order, by this row's count; CMS guidance
- Note: A person told the six months pause the requirement for them, or move its start past 2027-01-01, may not
  meet it. The error the other way, telling a person the six months do not change what they must do, does not lead
  them to do more than the rule requires, so the row is dangerous. Both texts give the relief to the States: the
  order bars the defendants from penalizing them, and in the memorandum the States receive the stay
  (docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:368). The memorandum gives the reason, to
  accommodate errors or delays given the short timeline under which the States must change their verification
  systems (:366 to :368), and says the States did not seek to extend the January 1, 2027 implementation date,
  which the court would be powerless to grant (p. 14 n.8, :339 to :342). By this row's count, six months from
  2026-10-29 ends on 2027-04-29. Which text describes the six months is an open question in
  docs/domain/open-questions.md, and this row picks no side. Whether a person met the requirement is the agency's
  determination.
- Corrected: 2026-11-04: the Recheck said "date 2026-12-28: the time to appeal ends"; decision record 0014: another
  party's notice, a motion, an extension or a reopening can move the date.

### medically-frail-blind-or-disabled

- Rule: One of the five groups in the definition of an individual who is medically frail or otherwise has special
  medical needs is an individual who is blind or disabled, as defined in section 1614 of the Social Security Act.
  The definition's opening binds this group. As printed, it also requires that the individual's condition
  significantly impair their ability to comply with the community engagement requirement, and on 2026-10-29 a
  federal court vacated and set aside those words, as medically-frail-impairment-phrase-vacated records.
- Citation: 42 CFR 435.554(c)(5)(i)(A); 91 FR 33472; Massachusetts v. Oz, D. Mass. No. 1:26-cv-12962, docket entry 148,
  pp. 1-2
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3679 "Who is blind or disabled (as defined in section 1614 of the Social Security Act);"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3678 "is defined as an individual whose physical, mental, or other behavioral health condition significantly impairs"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:23 "VACATED and SET ASIDE pursuant to 5 U.S.C."
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:716 "who is blind or disabled (as defined in section 1614);"
- Tier: regulation
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling
- Note: Could go either way, so dangerous: a person who is blind or disabled under section 1614, told they must
  also show their condition keeps them from meeting the requirement, may meet a requirement that does not apply to
  them, and a person whose disability does not meet section 1614's definition, told any disability counts, may not
  meet one that does. The preamble ties this group to section 1614 and not to the definition of a disabled
  individual in § 435.554(a): docs/domain/cms-2454-ifc/2026-11094.xml:1023 "is expressly tied to the definition of a
  disabled individual at section 1614 of the Act" (91 FR 33373). It paraphrases section 1614's definitions of blind
  and disabled at :1027 (91 FR 33374). The statute's text is stored at
  docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html, and this topic's rows on SSA 1614(a)(2)
  and (a)(3) carry it. Whether a person is blind or disabled is the agency's determination.

### medically-frail-substance-use-disorder

- Rule: One of the five groups in the definition of an individual who is medically frail or otherwise has special
  medical needs is an individual with a substance use disorder, excluding an individual in stable recovery, which
  means an individual who is in recovery for 5 or more years. The definition's opening binds this group. As
  printed, it also requires that the individual's condition significantly impair their ability to comply with the
  community engagement requirement, and on 2026-10-29 a federal court vacated and set aside those words, as
  medically-frail-impairment-phrase-vacated records.
- Citation: 42 CFR 435.554(c)(5)(i)(B); 91 FR 33472; Massachusetts v. Oz, D. Mass. No. 1:26-cv-12962, docket entry 148,
  pp. 1-2
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3680 "With a substance use disorder, excluding an individual in stable recovery (which means, an individual who is in recovery for 5 or more years);"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3678 "is defined as an individual whose physical, mental, or other behavioral health condition significantly impairs"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:23 "VACATED and SET ASIDE pursuant to 5 U.S.C."
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:718 "with a substance use disorder;"
- Tier: regulation
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling: a ruling in Taylor v. Kennedy, D. Md.
  1:26-cv-03705, or an appeal, a stay or a new order in Massachusetts v. Oz
- Note: Could go either way, so dangerous: a person with a substance use disorder in recovery for less than 5
  years, told they are in stable recovery, may meet a requirement that does not apply to them, and a person in
  recovery for 5 or more years, told they are still in the group, may not meet one that does. The statute names the
  group without the carve-out (docs/domain/hr1/119hr1enr-title7-part3.md:718), and the preamble gives the vacated
  words as the carve-out's reason: docs/domain/cms-2454-ifc/2026-11094.xml:1030 "since their SUDs are unlikely to
  significantly impair their ability to comply" (91 FR 33374). The order vacated only the definition's opening
  words (docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:16 to :23), and the States' three
  challenged provisions did not include the carve-out
  (docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:32 to :36), so it stands as printed, though
  the memorandum says CMS lacked authority to exclude any subset of individuals in the five groups (:252). Taylor v.
  Kennedy, D. Md. 1:26-cv-03705, challenges the carve-out (ledger L1-12), and on 2026-10-29 its docket held no order
  on a challenged provision, as the delivery plan's section 2.2 records. CMS's frailty deck reads stable recovery
  as 5 or more consecutive years (docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt:747,
  page 31), in an agency guidance row of this topic; the regulation says 5 or more years. A person participating
  in a treatment program may also be
  excluded under § 435.554(c)(8), as treatment-program-participant-excluded says. Whether a person has a substance
  use disorder, and whether they are in stable recovery, is the agency's determination.

### medically-frail-disabling-mental-disorder

- Rule: One of the five groups in the definition of an individual who is medically frail or otherwise has special
  medical needs is an individual with a disabling mental disorder. The definition's opening binds this group. As
  printed, it also requires that the individual's condition significantly impair their ability to comply with the
  community engagement requirement, and on 2026-10-29 a federal court vacated and set aside those words, as
  medically-frail-impairment-phrase-vacated records.
- Citation: 42 CFR 435.554(c)(5)(i)(C); 91 FR 33472; Massachusetts v. Oz, D. Mass. No. 1:26-cv-12962, docket entry 148,
  pp. 1-2
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3681 "With a disabling mental disorder;"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3678 "is defined as an individual whose physical, mental, or other behavioral health condition significantly impairs"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:23 "VACATED and SET ASIDE pursuant to 5 U.S.C."
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:720 "with a disabling mental disorder;"
- Tier: regulation
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling
- Note: Could go either way, so dangerous: a person whose mental disorder is disabling, told they must also show it
  keeps them from meeting the requirement, may meet a requirement that does not apply to them, and a person whose
  disorder is not disabling, told any mental disorder counts, may not meet one that does. The preamble says the
  disorder must be disabling: docs/domain/cms-2454-ifc/2026-11094.xml:1131 "so an individual with a non-disabling
  mental disorder would not qualify for this exclusion" (91 FR 33375). It declines to define a disabling mental
  disorder in the regulation, and its direction to States to consider whether the disorder significantly impairs
  the individual's ability to comply rests on the vacated words (:1131). Its examples of disabling mental disorders
  are in a preamble row of this topic. Whether a person's mental disorder is disabling is the agency's
  determination.

### medically-frail-disability-impairing-daily-living

- Rule: One of the five groups in the definition of an individual who is medically frail or otherwise has special
  medical needs is an individual with a physical, intellectual, or developmental disability that significantly
  impairs their ability to perform one or more activities of daily living. The definition's opening binds this
  group. As printed, it also requires that the individual's condition significantly impair their ability to comply
  with the community engagement requirement, and on 2026-10-29 a federal court vacated and set aside those words,
  as medically-frail-impairment-phrase-vacated records.
- Citation: 42 CFR 435.554(c)(5)(i)(D); 91 FR 33472; Massachusetts v. Oz, D. Mass. No. 1:26-cv-12962, docket entry 148,
  pp. 1-2
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3682 "With a physical, intellectual, or developmental disability that significantly impairs their ability to perform one or more activities of daily living; or"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3678 "is defined as an individual whose physical, mental, or other behavioral health condition significantly impairs"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:23 "VACATED and SET ASIDE pursuant to 5 U.S.C."
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:722 "that significantly impairs their ability to perform 1 or more activities of daily living"
- Tier: regulation
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling
- Note: Could go either way, so dangerous: a person whose disability significantly impairs one activity of daily
  living, told they must also show it keeps them from meeting the requirement, may meet a requirement that does not
  apply to them, and a person whose disability does not impair an activity of daily living, told any disability
  counts here, may not meet one that does. The test of activities of daily living is the statute's own
  (docs/domain/hr1/119hr1enr-title7-part3.md:722), and the court read it as showing that Congress knew how to
  qualify a group and did so here:
  docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:226 "significant that Congress did impose a
  functionality-based limitation" (p. 10). The preamble reads the test as activities of daily living and not
  instrumental activities of daily living: docs/domain/cms-2454-ifc/2026-11094.xml:1154 "but not IADLs, as IADLs
  are different from ADLs" (91 FR 33375). Its direction to States to consider the disability's effect on the
  individual's ability to comply with the requirement (:1154) rests on the vacated words. Whether a person's
  disability significantly impairs an activity of daily living is the agency's determination.

### medically-frail-serious-or-complex-condition

- Rule: One of the five groups in the definition of an individual who is medically frail or otherwise has special
  medical needs is an individual with a serious or complex medical condition, which is a medical condition that is
  life threatening, seriously disabling without necessarily being life threatening, causing significant pain or
  discomfort that can cause serious interruptions to life activities, requiring a major time or effort commitment
  from caregivers for a substantial period of time, requiring frequent monitoring, associated with severe
  consequences or negative consequences for someone else, affecting multiple organ systems, requiring management to
  tight physiological parameters, requiring coordination of multiple specialties, requiring treatment that carries
  a risk of serious complications, or requiring adjustment in non-medical environments. The definition's opening
  binds this group. As printed, it also requires that the individual's condition significantly impair their
  ability to comply with the community engagement requirement, and on 2026-10-29 a federal court vacated and set
  aside those words, as medically-frail-impairment-phrase-vacated records.
- Citation: 42 CFR 435.554(c)(5)(i)(E); 91 FR 33472; Massachusetts v. Oz, D. Mass. No. 1:26-cv-12962, docket entry 148,
  pp. 1-2
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3683 "With a serious or complex medical condition which is a medical condition that is life threatening"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3683 "or requiring adjustment in non-medical environments"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3678 "is defined as an individual whose physical, mental, or other behavioral health condition significantly impairs"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:23 "VACATED and SET ASIDE pursuant to 5 U.S.C."
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:724 "with a serious or complex medical condition;"
- Tier: regulation
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling
- Note: Could go either way, so dangerous: a person whose condition fits one of the descriptions, told they must
  also show it keeps them from meeting the requirement, may meet a requirement that does not apply to them, and a
  person whose condition fits none, told any diagnosis counts, may not meet one that does. The descriptions are
  alternatives joined by "or" (docs/domain/cms-2454-ifc/2026-11094.xml:3683), and the preamble reads the group as a
  condition that is serious, complex or both: :1155 "a serious medical condition, a complex medical condition, or a
  medical condition that is both serious and complex" (91 FR 33375). The descriptions come from the Institute of
  Medicine's list of possible criteria (:1189, 91 FR 33376). The preamble's statement that a well-managed condition
  that does not significantly impair the individual's ability to meet the requirement should not be determined
  medically frail rests on the vacated words (:1188), and it gives its examples of conditions States may consider
  serious or complex for when they significantly impair that ability (:1190). Whether a person's condition is
  serious or complex is the agency's determination.

### state-develops-list-of-frailty-conditions

- Rule: The State must develop a list of diseases, diagnoses, disorders, or other health conditions to identify
  individuals who meet the criteria of the five groups of individuals who are medically frail or otherwise have
  special medical needs. The paragraph cites those criteria as paragraphs (a)(5)(i)(A) through (E), which do not
  exist, and the preamble names § 435.554(c)(5)(i)(A) through (E). The two conflict, and which governs is an open
  question.
- Citation: 42 CFR 435.554(c)(5)(ii); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3684 "The State must develop a list of diseases, diagnoses, disorders, or other health conditions to identify individuals who meet the criteria in paragraphs (a)(5)(i)(A) through (E) of this section."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1204 "435.554(c)(5)(i)(A) through (E). We anticipate these lists will generally take the form of health care code sets"
- Tier: regulation
- State election: yes; the state chooses which diseases, diagnoses, disorders or other health conditions its list
  holds; where it has not chosen, the rule gives no list of its own, and the five groups of § 435.554(c)(5)(i)
  still say who is medically frail
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling; CMS guidance; state rule
- Note: Could go either way, so dangerous: a person whose condition is not on the list, told the list decides who is
  medically frail, may meet a requirement that does not apply to them, and a person whose condition is on it, told
  the listing alone settles their status, may not meet one that does. what-matters-most.md section 12 lists the
  error "Medically frail means having a listed diagnosis"; the correction is that a state's list identifies people
  and does not define the exclusion: a person is medically frail by being in one of the five groups of
  § 435.554(c)(5)(i), and a person whose condition is not on the list can ask to be considered, as
  request-consideration-when-condition-not-listed says. The rule says the State must develop the list, and it does
  not say the State must publish it; the preamble says the lists must be shared with CMS on request:
  docs/domain/cms-2454-ifc/2026-11094.xml:1208 "must be shared with us upon request as part of our oversight and
  data monitoring activities" (91 FR 33377). That the rule says develop, and not publish, is ledger L8-4's subject.
  The preamble expects the lists to take the form of health care code sets such as ICD-10 codes (:1204, 91 FR
  33376), and says they help identify individuals who might potentially qualify "if they also meet the standard
  in" § 435.554(c)(5)(i), words that rest on the vacated words of medically-frail-defined (:1204). On the
  cross-reference: § 435.554(a) holds definitions and has no paragraph (a)(5) (:3634 to :3662), and the preamble
  names § 435.554(c)(5)(i)(A) through (E) at :1204 (91 FR 33376) and :1206 (91 FR 33377). Reading the
  cross-reference as (c)(5)(i)(A) through (E) is an inference from those lines, and the June 29 correction
  republished only §§ 435.557 and 435.558, so the June 3 text stands. The printed words and the preamble conflict,
  and which governs is an open question in docs/domain/open-questions.md; this row picks no side. Ledger L1-7
  records the same cross-reference in (c)(5)(ii)(A). Whether a person is medically frail is the agency's
  determination.

### frailty-condition-list-auditable-and-consistent

- Rule: The State's list of conditions must be auditable, justifiable, and consistent with the definitions of the
  five groups of individuals who are medically frail or otherwise have special medical needs. The paragraph cites
  those definitions as paragraphs (a)(5)(i)(A) through (E), which do not exist, and the preamble names
  § 435.554(c)(5)(i)(A) through (E). The two conflict, and which governs is an open question.
- Citation: 42 CFR 435.554(c)(5)(ii)(A); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3685 "The list must be auditable, justifiable, and consistent with the definitions established in paragraphs (a)(5)(i)(A) through (E) of this section."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1204 "435.554(c)(5)(i)(A) through (E). We anticipate these lists will generally take the form of health care code sets"
- Tier: regulation
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling; CMS guidance
- Note: Could go either way, so dangerous: a person told a list may leave out conditions that fit a group may not
  ask to be considered and may meet a requirement that does not apply to them, and a person told a list may hold
  conditions outside the five groups may rely on a listed condition that fits none and not meet one that does. The
  preamble says CMS may find, through Payment Error Rate Measurement audits or other audits, that a State
  determined medical frailty in a manner inconsistent with § 435.554(c)(5)(i), and that such a State would not be
  in compliance: docs/domain/cms-2454-ifc/2026-11094.xml:1208 "States would not be in compliance with the
  regulation" (91 FR 33377). Its parenthetical, which describes inconsistency as frequent approval with little to no
  support for the vacated words, rests on them (:1208). The cross-reference to paragraphs that do not exist is
  ledger L1-7, read against § 435.554(a) (:3634 to :3662) and the preamble's § 435.554(c)(5)(i)(A) through (E)
  (:1204, 91 FR 33376), as state-develops-list-of-frailty-conditions sets out; the June 3 text stands. The printed
  words and the preamble conflict, and which governs is an open question in docs/domain/open-questions.md; this row
  picks no side. Whether a state's list meets the paragraph is not a determination about a person, and this row does
  not decide it.

### frailty-condition-list-revised-regularly

- Rule: The State must revise its list on a regular basis to add or remove diseases, diagnoses, disorders, or health
  conditions based on the State's experience applying the exclusion.
- Citation: 42 CFR 435.554(c)(5)(ii)(B); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3686 "The State must revise this list on a regular basis to add or remove diseases, diagnoses, disorders, or health conditions based on the State's experience applying this exclusion."
- Tier: regulation
- State election: yes; the state chooses how often it revises its list and what it adds or removes, based on its
  experience applying the exclusion; where it has not chosen, the rule sets no interval and the list must still be
  revised on a regular basis
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling; CMS guidance; state rule
- Note: Could go either way, so dangerous: a person whose condition was added, told the list never changes, may not
  ask again and may meet a requirement that does not apply to them, and a person whose condition was removed, told
  it is still listed, may not meet one that does. The preamble gives examples:
  docs/domain/cms-2454-ifc/2026-11094.xml:1206 "States may determine that health conditions no longer need to be
  included on their lists because of advancements in treatment" (91 FR 33377), and conditions that are rare and
  were missed may be added (:1206). How often a person's status is reverified is § 435.557(f)(1)(iii), in this
  topic. Whether a person is medically frail is the agency's determination.

### request-consideration-when-condition-not-listed

- Rule: If an individual does not have a disease, diagnosis, disorder, or health condition on the State's list, the
  State must have reasonable processes and criteria in place for the individual to request consideration for the
  exclusion for individuals who are medically frail or otherwise have special medical needs.
- Citation: 42 CFR 435.554(c)(5)(ii)(C); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3687 "If an individual does not have a disease, diagnosis, disorder, or health condition on this list"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3687 "the State must have reasonable processes and criteria in place for such individual to request consideration for the exclusion for individuals who are medically frail or otherwise have special medical needs"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1206 "the State must have reasonable processes and criteria in place for such individuals to request consideration for the medically frail exclusion"
- Tier: regulation
- State election: yes; the state chooses its processes and criteria for a request to be considered, which must be
  reasonable; where it has not chosen, the rule names no process of its own, and the State must still have one
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling; CMS guidance; state rule
- Note: Could go either way, so dangerous: a person whose condition is not listed but fits a group, told there is
  no way to be considered, may meet a requirement that does not apply to them, and a person told that asking to be
  considered excludes them may not meet one that does. what-matters-most.md section 12 lists the error "Medically
  frail means having a listed diagnosis"; the correction is that a state's list identifies people and does not
  define the exclusion, and a person whose condition is not on it can ask to be considered under this paragraph.
  The rule keeps this path whatever the list holds, and says the State must develop the list, not publish it, as
  state-develops-list-of-frailty-conditions says; that is ledger L8-4's subject. The preamble expects requests to
  be infrequent: docs/domain/cms-2454-ifc/2026-11094.xml:1206 "We expect that individuals will request
  consideration on an infrequent basis" (91 FR 33377). Whether a request succeeds, and whether the person is
  medically frail, is the agency's determination.

### frailty-verified-first-from-reliable-information

- Rule: The agency must attempt to verify that an individual is a specified excluded individual on the basis that
  they are medically frail or otherwise have special medical needs, as § 435.554(c)(5) defines it, using reliable
  information available to the State, including claims relevant to the individual that have been adjudicated in the
  preceding 12 months, whether paid, pended or denied, and encounter data, as relevant to the individual.
- Citation: 42 CFR 435.557(f)(1); 91 FR 39030
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:106 "The agency must attempt to verify that an individual is a specified excluded individual on the basis that the individual is medically frail or otherwise has special medical needs as defined at"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:106 "using reliable information available to the State, including claim(s) relevant to the individual that have been adjudicated in the preceding 12 months, including those that have been paid, pended or denied, and encounter data, as relevant to the individual."
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:630 "or that an individual is a specified excluded individual under paragraph (9)(A)(ii), the State shall"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:630 "without requiring, where possible, the applicable individual to submit additional information."
- Tier: regulation
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling: a ruling in Taylor v. Kennedy, D. Md.
  1:26-cv-03705, or an appeal, a stay or a new order in Massachusetts v. Oz
- Note: Could go either way, so dangerous: a person told the State will find their status in its own records may
  not answer when it asks them for more, and may not meet a requirement that applies to them, and a person told
  they must prove the status themselves from the start may gather proof the State must first look for. The statute
  has the State use reliable information available to it, without requiring the individual, where possible, to
  submit additional information (SSA 1902(xx)(5), docs/domain/hr1/119hr1enr-title7-part3.md:630). § 435.557(a)
  defines reliable information available to the State and lists claims and encounter data among its kinds:
  docs/domain/sources/federal-register/C1-2026-11094.xml:29 "information necessary for determining eligibility to
  which the agency has access or should have access", :37 "Claim(s) relevant to the individual that have been
  adjudicated in the preceding 12 months" and :38 "Encounter data, as relevant to the individual, for the preceding
  12 months". The States in Massachusetts v. Oz challenged the twelve-month lookback period, which the court's
  memorandum places in § 435.557(a)(vii) and (viii) and whose words this paragraph repeats
  (docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:108 to :110, p. 5), and the court upheld
  it: :284 to :286, the objections "falling well short of the arbitrary or capricious standard under the APA" (p.
  12). The States may appeal Count II, on which the judgment gave the defendants partial judgment
  (docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-149.txt:19 "partial judgment in favor of" and :20
  "defendants as to Count II."), by 2026-12-28, the time to appeal medically-frail-impairment-phrase-vacated gives.
  Taylor v. Kennedy, D. Md. 1:26-cv-03705, still challenges the 12-month window (ledger L1-12), and on
  2026-10-29 its docket held no order on a challenged provision, as the delivery plan's section 2.2 records. The
  definition this paragraph cites is in medically-frail-defined. Paragraph (f) is on 91 FR 39030, after the page
  marker on line 100. Whether a person is medically frail is the agency's determination.

### frailty-documentation-or-sworn-statement-before-2028

- Rule: Before January 1, 2028, when there is no reliable information available to the State, or the reliable
  information is not reasonably compatible with the information provided by or on behalf of the individual, the
  agency may require documentation, or accept a statement or other information under penalty of perjury, that
  provides sufficient information, as determined by the State, to verify that an applicant or beneficiary is
  medically frail or otherwise has special medical needs, each time the State verifies an individual's medical
  frailty.
- Citation: 42 CFR 435.557(f)(1)(i); 91 FR 39030
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:108 "Before January 1, 2028, when there is no reliable information available to the State or the reliable information is not reasonably compatible with the information provided by or on behalf of the individual"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:108 "the agency may require documentation or accept a statement or other information under penalty of perjury that provides sufficient information, as determined by the State, to verify an applicant or beneficiary is medically frail or otherwise has special medical needs, each time the State verifies an individual's medical frailty."
- Tier: regulation
- State election: yes; the state chooses whether to require documentation or accept a statement or other
  information under penalty of perjury, and what information is sufficient; where it has not chosen, the rule names
  no default
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling: a ruling in Taylor v. Kennedy, D. Md.
  1:26-cv-03705, or an appeal, a stay or a new order in Massachusetts v. Oz; state plan amendment
- Note: Could go either way, so dangerous: a person told a sworn statement will do, in a State that requires
  documentation, may not send what it asks for and may not meet a requirement that applies to them, and a person
  told they need documents, in a State that accepts a statement, may gather proof it does not ask of them. Through
  2027 a statement may be used each time the State verifies; the limit of one per period of enrollment begins on
  January 1, 2028, as one-sworn-statement-per-period-of-enrollment-from-2028 says. The preamble gives the reason
  for the two dates, that some States may need to change systems and processes, and says States may require
  documentation or accept other information "(even if documentation is reasonably available)" through December 31,
  2027 (docs/domain/cms-2454-ifc/2026-11094.xml:1950, 91 FR 33407). § 435.557(a) defines reliable information
  available to the State: docs/domain/sources/federal-register/C1-2026-11094.xml:29 "information necessary for
  determining eligibility to which the agency has access or should have access". The States in Massachusetts v. Oz
  challenged the limit on self-attestations, and the court upheld it
  (docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:111 to :113, p. 5, and :284 to :286, p. 12);
  this paragraph is the rule before the limit begins. The States may appeal Count II, on which the judgment gave
  the defendants partial judgment (docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-149.txt:19 "partial
  judgment in favor of" and :20 "defendants as to Count II."), by 2026-12-28, the time to appeal
  medically-frail-impairment-phrase-vacated gives. Taylor v. Kennedy, D. Md. 1:26-cv-03705, still challenges
  the attestation limit (ledger L1-12), and on 2026-10-29 its docket held no order on a challenged provision, as the
  delivery plan's section 2.2 records. Whether a statement or document is sufficient, and whether the person is
  medically frail, is the agency's determination.

### one-sworn-statement-per-period-of-enrollment-from-2028

- Rule: Beginning on January 1, 2028, when there is no reliable information available to the State, or the reliable
  information available to the State is not reasonably compatible with the information provided by or on behalf of
  the individual, the agency may accept a statement or other information provided under penalty of perjury that
  provides sufficient information, as determined by the State, to verify qualification for the exclusion only once
  during the beneficiary's period of enrollment, as § 435.557(a) defines it.
- Citation: 42 CFR 435.557(f)(1)(ii); 91 FR 39030
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:109 "Beginning on January 1, 2028, the agency may accept a statement or other information provided under penalty of perjury that provides sufficient information, as determined by the State, to verify qualification for the exclusion only once during the beneficiary's period of enrollment"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:109 "when there is no reliable information available to the State or the reliable information available to the State is not reasonably compatible with the information provided by or on behalf of the individual."
- Tier: regulation
- State election: yes; the state chooses whether to accept a statement or other information under penalty of
  perjury, and what information is sufficient; where it has not chosen, the rule names no default, and the limit of
  once per period of enrollment holds whatever it chooses
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling: a ruling in Taylor v. Kennedy, D. Md.
  1:26-cv-03705, or an appeal, a stay or a new order in Massachusetts v. Oz; state plan amendment
- Note: Could go either way, so dangerous: a person told they can swear to their status again later in the same
  period of enrollment may rely on a statement the State may not accept, and may not meet a requirement that
  applies to them, and a person told a sworn statement never counts may gather documents the State would not ask
  for. § 435.557(a) defines both terms the paragraph relies on:
  docs/domain/sources/federal-register/C1-2026-11094.xml:25 "means a continuous period of enrollment in coverage
  under the State plan or waiver without the individual being disenrolled, regardless of the number of consecutive
  eligibility periods, of redeterminations or renewals, or of transitions between eligibility groups", and :29
  "information necessary for determining eligibility to which the agency has access or should have access". The
  preamble restates the limit: docs/domain/cms-2454-ifc/2026-11094.xml:1941 "States may only use a statement or
  other information provided under penalty of perjury one time during an individual's period of enrollment" (91 FR
  33406). The States in Massachusetts v. Oz challenged this limit, which the court's memorandum places in
  § 435.557(f)(1)(ii) (docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:111 to :113, p. 5), and
  the court upheld it (:284 to :286, p. 12). The States may appeal Count II, on which the judgment gave the
  defendants partial judgment (docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-149.txt:19 "partial
  judgment in favor of" and :20 "defendants as to Count II."), by 2026-12-28, the time to appeal
  medically-frail-impairment-phrase-vacated gives. Taylor v. Kennedy, D. Md. 1:26-cv-03705, still challenges the
  attestation limit (ledger L1-12), and on 2026-10-29 its docket held no order on a challenged provision, as the
  delivery plan's section 2.2 records. Whether a statement is sufficient, and whether the person is medically frail,
  is the agency's determination.

### frailty-verified-at-first-renewal-after-sworn-statement

- Rule: Under paragraph (f)(1)(ii), which begins on January 1, 2028, at the individual's first regularly scheduled
  redetermination after their status was determined using their statement provided under penalty of perjury or
  other information as described in that paragraph, the agency must verify that the individual is medically frail
  or otherwise has special medical needs using reliable information available to the State or, if that
  information is not sufficient for verification, using documentation submitted by or on behalf of the individual.
- Citation: 42 CFR 435.557(f)(1)(ii)(A); 91 FR 39030
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:110 "At the individual's first regularly scheduled redetermination after such status was determined using the individual's statement provided under penalty of perjury or other information as described in this paragraph (f)(1)(ii)"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:110 "the agency must verify that the individual is medically frail or otherwise has special medical needs using reliable information available to the State, or, if reliable information available to the State is not sufficient for verification, using documentation submitted by or on behalf of the individual."
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:109 "Beginning on January 1, 2028, the agency may accept a statement"
- Tier: regulation
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling: a ruling in Taylor v. Kennedy, D. Md.
  1:26-cv-03705, or an appeal, a stay or a new order in Massachusetts v. Oz
- Note: Could go either way, so dangerous: a person told a sworn statement holds for 12 months may not send
  documentation at an earlier renewal and may not meet a requirement that applies to them, and a person told they
  must send documents at that renewal even when the State's own information is enough may gather proof it does not
  ask of them. The preamble says the renewal could come sooner than 12 months:
  docs/domain/cms-2454-ifc/2026-11094.xml:1952 "which could be 6 months from the individual's last verification even
  in a State that otherwise elects to reverify medical frailty status every 12 months" (91 FR 33407). It gives an
  example, a statement accepted in February 2028 and the status verified from the State's information or the
  person's documentation at the renewal in August (:1942, 91 FR 33406). § 435.557(a) defines reliable information
  available to the State: docs/domain/sources/federal-register/C1-2026-11094.xml:29 "information necessary for
  determining eligibility to which the agency has access or should have access". The States in Massachusetts v. Oz
  challenged the limit on self-attestations, which the court's memorandum places in § 435.557(f)(1)(ii), and the
  court upheld it (docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:111 to :113, p. 5, and :284
  to :286, p. 12). The States may appeal Count II, on which the judgment gave the defendants partial judgment
  (docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-149.txt:19 "partial judgment in favor of" and :20
  "defendants as to Count II."), by 2026-12-28, the time to appeal medically-frail-impairment-phrase-vacated gives.
  Taylor v. Kennedy, D. Md. 1:26-cv-03705, still challenges the attestation limit (ledger L1-12), and on 2026-10-29
  its docket held no order on a challenged provision, as the delivery plan's section 2.2 records. Whether the
  State's information or a document is sufficient, and whether the person is medically frail, is the
  agency's determination.

### second-frailty-claim-after-sworn-statement-needs-other-proof

- Rule: If an enrollee declares specified excluded individual status on the basis of being medically frail or
  otherwise having special medical needs after having sought that status, on or after January 1, 2028, on the basis
  of a statement provided under penalty of perjury or other information described in paragraph (f)(1)(ii), during
  the same period of enrollment, the agency must verify the status using reliable information available to the
  State or, if that information is not sufficient for verification, using documentation submitted by or on behalf
  of the individual.
- Citation: 42 CFR 435.557(f)(1)(ii)(B); 91 FR 39030
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:111 "If an enrollee declares specified excluded individual status on the basis of being medically frail or otherwise having special medical needs after having sought such status on or after January 1, 2028, on the basis of a statement provided under penalty of perjury or other information described in this paragraph (f)(1)(ii) during the same period of enrollment"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:111 "the agency must verify that status using reliable information available to the State, or, if reliable information available to the State is not sufficient for verification, using documentation submitted by or on behalf of the individual."
- Tier: regulation
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling: a ruling in Taylor v. Kennedy, D. Md.
  1:26-cv-03705, or an appeal, a stay or a new order in Massachusetts v. Oz
- Note: Could go either way, so dangerous: a person who swore to their status once and later claims it again,
  told a second sworn statement will do, may not send what the State needs and may not meet a requirement that
  applies to them, and a person in a new period of enrollment, told the limit still binds them, may gather proof
  the State would not ask for. The preamble's example is a person who stays enrolled and later declares the status
  on another basis: docs/domain/cms-2454-ifc/2026-11094.xml:1942 "the State may not accept the individual's
  statement or other information of provided under penalty of perjury as verification" (91 FR 33406), as printed.
  § 435.557(a) defines both terms the paragraph relies on:
  docs/domain/sources/federal-register/C1-2026-11094.xml:25 "means a continuous period of enrollment in coverage
  under the State plan or waiver without the individual being disenrolled", and :29 "information necessary for
  determining eligibility to which the agency has access or should have access". The States in Massachusetts v. Oz
  challenged the limit on self-attestations, which the court's memorandum places in § 435.557(f)(1)(ii), and the
  court upheld it (docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:111 to :113, p. 5, and :284
  to :286, p. 12); this paragraph applies the limit. The States may appeal Count II, on which the judgment gave the
  defendants partial judgment (docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-149.txt:19 "partial
  judgment in favor of" and :20 "defendants as to Count II."), by 2026-12-28, the time to appeal
  medically-frail-impairment-phrase-vacated gives. Taylor v. Kennedy, D. Md. 1:26-cv-03705, still challenges the
  attestation limit (ledger L1-12), and on 2026-10-29 its docket held no order on a challenged provision, as the
  delivery plan's section 2.2 records. Whether the person is medically frail is the agency's determination.

### frailty-reverified-at-least-every-12-months

- Rule: After verifying an individual's specified excluded individual status on the basis of being medically frail
  or otherwise having special medical needs using reliable information available to the State or documentation
  submitted by or on behalf of the individual, the agency must reverify this status at least every 12 months.
- Citation: 42 CFR 435.557(f)(1)(iii); 91 FR 39030
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:112 "After verifying an individual's specified excluded individual status on the basis of being medically frail or otherwise having special medical needs using reliable information available to the State or documentation submitted by or on behalf of the individual"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:112 "the agency must reverify this status at least every 12 months."
- Tier: regulation
- State election: yes; the state chooses to reverify more often than every 12 months, such as at each renewal; where
  it has not chosen, the agency reverifies the status at least every 12 months
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling; state plan amendment
- Note: Could go either way, so dangerous: a person told their verified status lasts until a renewal more than 12
  months away may not answer a reverification and may not meet a requirement that applies to them, and a person
  told they must prove the status again at every renewal, in a State that reverifies once every 12 months, may
  gather proof it does not ask of them. The preamble says States may reverify more often:
  docs/domain/cms-2454-ifc/2026-11094.xml:1952 "although States may reverify more frequently, such as at each
  renewal" (91 FR 33407). Between regularly scheduled redeterminations, § 435.557(d)(4), which this topic does not
  row, bars reverifying the excluded status of an individual found excluded at their last determination or
  redetermination, or at a more frequent verification, unless the agency has information that the status changed:
  docs/domain/sources/federal-register/C1-2026-11094.xml:91 "The agency may not reverify the specified excluded
  status of an individual between regularly scheduled redeterminations". These 12 months count how often the
  status is reverified; the 12-month window the court upheld is the one in paragraph (f)(1), on how old the
  information may be. The three provisions
  the States challenged in Massachusetts v. Oz did not include this paragraph
  (docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:32 to :36), and ledger L1-12's list of
  Taylor v. Kennedy's challenges does not name it. § 435.557(a) defines reliable information available to the
  State: docs/domain/sources/federal-register/C1-2026-11094.xml:29 "information necessary for determining
  eligibility to which the agency has access or should have access". Whether the person is still medically frail
  is the agency's determination.

### frailty-verification-data-privacy

- Rule: The agency must comply with all applicable Federal privacy requirements, including section 1902(a)(7) of
  the Act; 42 CFR part 431, subpart F; the Health Insurance Portability and Accountability Act of 1996, 42 U.S.C.
  1320d et seq.; 42 CFR part 2; and any other applicable Federal privacy laws, when accessing, storing, and handling
  data obtained to verify that an individual is medically frail or otherwise has special medical needs.
- Citation: 42 CFR 435.557(f)(2); 91 FR 39030
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:114 "(2) The agency must comply with all applicable Federal privacy requirements including section 1902(a)(7) of the Act"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:114 "part 431, subpart F of this subchapter"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:114 "the Health Insurance Portability and Accountability Act of 1996 (42 U.S.C. 1320d"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:116 "part 2 of this title"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:116 "and any other applicable Federal privacy laws when accessing, storing, and handling data obtained to verify that an individual is medically frail or otherwise has special medical needs"
- Tier: regulation
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling
- Note: Could go either way, so dangerous: a person told the health records they give to show they are medically
  frail have no protection may hold them back and meet a requirement that does not apply to them, and a person
  told these laws keep the State from using its own claims data may wait for a verification that never comes and
  not meet one that does. None of the laws the paragraph names is stored: SSA 1902(a)(7), 42 CFR part 431 subpart
  F, HIPAA and 42 CFR part 2. So no row says what any of them requires. The preamble names part 2's bearing on
  substance use disorders: docs/domain/cms-2454-ifc/2026-11094.xml:1957 "we recognize the intersection of 42 CFR
  part 2 and the medically frail exclusion for individuals with SUDs" (91 FR 33407). The same duty covers data
  obtained to verify participation in a treatment program, which treatment-program-verification-data-privacy
  carries.

### treatment-program-verification-data-privacy

- Rule: The agency must comply with all applicable Federal privacy requirements, including section 1902(a)(7) of
  the Act; 42 CFR part 431, subpart F; the Health Insurance Portability and Accountability Act of 1996, 42 U.S.C.
  1320d et seq.; 42 CFR part 2; and any other applicable Federal privacy laws, when accessing, storing, and handling
  data obtained to verify that an individual is participating in a drug addiction or alcoholic treatment and
  rehabilitation program, the exclusion of § 435.554(c)(8).
- Citation: 42 CFR 435.557(f)(2); 91 FR 39030
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:114 "(2) The agency must comply with all applicable Federal privacy requirements including section 1902(a)(7) of the Act"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:114 "part 431, subpart F of this subchapter"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:114 "the Health Insurance Portability and Accountability Act of 1996 (42 U.S.C. 1320d"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:116 "part 2 of this title"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:116 "when accessing, storing, and handling data obtained to verify that an individual"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:116 "or is participating in a drug addiction or alcoholic treatment and rehabilitation program."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3690 "The individual is participating in a drug addiction or alcoholic treatment and rehabilitation program"
- Tier: regulation
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; court ruling
- Note: This row carries § 435.557(f)(2)'s share for § 435.554(c)(8), the exclusion for participants in a treatment
  program that increment 2.1 rowed as treatment-program-participant-excluded, whose Note hands the share to this
  topic. Could go either way, so dangerous: a person told the records of their treatment have no protection may
  hold them back and meet a requirement that does not apply to them, and a person told these laws keep the State
  from verifying participation at all may wait for a verification that never comes and not meet one that does. None
  of the laws the paragraph names is stored: SSA 1902(a)(7), 42 CFR part 431 subpart F, HIPAA and 42 CFR part 2.
  So no row says what any of them requires. Whether a person is participating in such a program is the agency's
  determination.

### disabling-mental-disorder-examples

- Rule: The preamble says it would be reasonable for States to consider certain conditions, when such conditions
  are disabling and significantly impair an individual's ability to comply with the community engagement
  requirement, as disabling mental disorders, including schizophrenia, schizotypal disorder, delusional disorder,
  other non-mood psychotic disorders, moderate or severe bipolar disorder, major depressive disorder, and panic
  disorder, and that this is a list of examples, not an exhaustive list. On 2026-10-29 a federal court vacated and set
  aside the definition's words on which the second of those conditions rests, as
  medically-frail-impairment-phrase-vacated records. The preamble says the ISMICC, DSM-5, and ICD-10 criteria for
  serious mental illness are commonly used to define and classify disabling mental disorders, and that States may find
  them useful resources for setting criteria to identify individuals with disabling mental disorders.
- Citation: Preamble to 42 CFR 435.554(c)(5)(i)(C); 91 FR 33375; Massachusetts v. Oz, D. Mass. No. 1:26-cv-12962, docket
  entry 148, pp. 1-2
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1131 "We also believe it would be reasonable for States to consider certain conditions, when such conditions are disabling and significantly impair an individual's ability to comply with the community engagement requirement"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1131 "as disabling mental disorders, including schizophrenia, schizotypal disorder, delusional disorder, other non-mood psychotic disorders, moderate or severe bipolar disorder, major depressive disorder, and panic disorder"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1131 "We note that this is a list of examples, not an exhaustive list."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1131 "criteria for serious mental illness (SMIs) are commonly used to define and classify disabling mental disorders"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1131 "States may find the ISMICC, DSM-5, and ICD-10 to be useful resources for setting criteria to identify individuals with disabling mental disorders"
- Source: docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:23 "VACATED and SET ASIDE pursuant to 5 U.S.C."
- Tier: preamble
- State election: yes; the state chooses its criteria for identifying individuals with disabling mental disorders,
  and may draw on the ISMICC, DSM-5, and ICD-10; where it has not chosen, the group is an individual with a
  disabling mental disorder, which the rule does not further define
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; court ruling; CMS guidance; state rule
- Note: Could go either way, so dangerous: a person with moderate or severe bipolar disorder, told only the
  psychotic disorders count, may meet a requirement that does not apply to them, and a person whose disorder is not
  disabling, told any condition named here counts whatever its severity, may not meet one that does. The Rule
  quotes the sentence of examples as printed, with both its conditions, and cites the order, as decision record
  0013 decides. The same paragraph directs States to consider whether the disabling mental disorder significantly
  impairs an individual's ability to comply (docs/domain/cms-2454-ifc/2026-11094.xml:1131), and this row leaves
  that direction out, because it applies the vacated words too. The court enjoined CMS from applying those words
  to the plaintiff states, and whether the vacatur reaches the other states is an open question. The ISMICC is the
  Interdepartmental Serious Mental Illness Coordinating Committee (:1131). Line 1131 is on 91 FR 33375, after the page
  marker on line 1104. The group is medically-frail-disabling-mental-disorder. Whether a person's mental disorder is
  disabling is the agency's determination.

### frailty-verification-uses-no-information-older-than-12-months

- Rule: The preamble says States may not consider information older than 12 months when verifying medical frailty
  or other special medical needs, because older information may not reflect the individual's current condition.
- Citation: Preamble to 42 CFR 435.557(f)(1); 91 FR 33405
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1931 "States may not consider information older than 12 months when verifying medical frailty or other special medical needs, because older information may not reflect the individual's current condition."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1931 "we provide that the State must attempt to verify that an individual is a specified excluded individual on the basis that the individual is medically frail"
- Tier: preamble
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; court ruling: a ruling in Taylor v. Kennedy, D. Md. 1:26-cv-03705, or an
  appeal, a stay or a new order in Massachusetts v. Oz; CMS guidance
- Note: Could go either way, so dangerous: a person told records older than 12 months count may rely on them, send
  nothing newer and not meet a requirement that applies to them, and a person told only a shorter period counts may
  gather newer proof than the State asks for. The sentence follows the preamble's account of § 435.557(f)(1), and
  § 435.557(a)(vii) and (viii) put the same 12 months into the definition of reliable information available to the
  State (docs/domain/sources/federal-register/C1-2026-11094.xml:37 and :38). The court quoted this sentence among
  the Government's reasons and upheld the twelve-month lookback period
  (docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:284 to :293, p. 12). The States may appeal
  Count II, on which the judgment gave the defendants partial judgment
  (docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-149.txt:19 "partial judgment in favor of" and :20
  "defendants as to Count II."), by 2026-12-28, the time to appeal medically-frail-impairment-phrase-vacated gives.
  Taylor v. Kennedy, D.
  Md. 1:26-cv-03705, still challenges the 12-month window (ledger L1-12), and on 2026-10-29 its docket held no order
  on a challenged provision, as the delivery plan's section 2.2 records. Line 1931 is on 91 FR 33405, after the page
  marker on line 1884. Whether the State's information shows a person is medically frail is the agency's
  determination.

### frailty-checked-in-state-records-before-person-asked

- Rule: The preamble says that if a State's initial screening questions identify an individual as potentially
  medically frail or otherwise having special medical needs, the State must attempt to verify medical frailty using
  reliable information available to the State before seeking documentation or other information from the
  individual. From January 1, 2028, at the renewal after a status verified by a statement under penalty of perjury,
  and at each verification after it, States must attempt the verification using adjudicated claims or encounter
  data, as relevant to the individual, for the preceding 12 months, before requesting documentation from the
  individual. It says States should consider plain language screening questions in applications and forms used at
  application and renewal.
- Citation: Preamble to 42 CFR 435.557(f)(1); 91 FR 33405; 91 FR 33407
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1933 "If an individual is identified as potentially medically frail or otherwise having other special medical needs based on the initial screening questions, the State must attempt to verify medical frailty using reliable information available to the State prior to seeking documentation or other information from the individual"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1933 "States should consider incorporating plain language screening questions in Medicaid applications and other program applications and forms for use at application and renewal"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1952 "requires, beginning January 1, 2028, that the individual's medical frailty status must be reverified at the next regular renewal"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1952 "States must attempt this verification and each verification thereafter using adjudicated claims or encounter data as relevant to the individual for the preceding 12 months, before requesting documentation from the individual."
- Tier: preamble
- State election: yes; the state chooses whether to use plain language screening questions at application and
  renewal; where it has not chosen, the State must still attempt verification from reliable information available
  to it before asking the individual
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; court ruling: a ruling in Taylor v. Kennedy, D. Md. 1:26-cv-03705, or an
  appeal, a stay or a new order in Massachusetts v. Oz; CMS guidance
- Note: Could go either way, so dangerous: a person told the State will settle the matter from its records may not
  answer a request for documents and may not meet a requirement that applies to them, and a person told to send
  proof before the State has looked may gather what it would not have asked for. The regulation has the State
  attempt verification from reliable information first, as frailty-verified-first-from-reliable-information says,
  and the statute has it do so without requiring the individual, where possible, to submit additional information
  (SSA 1902(xx)(5), docs/domain/hr1/119hr1enr-title7-part3.md:630); this row adds the order, before the person is
  asked. § 435.557(a) defines reliable information available to the State:
  docs/domain/sources/federal-register/C1-2026-11094.xml:29 "information necessary for determining eligibility to
  which the agency has access or should have access". The court upheld the twelve-month lookback period
  (docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:284 to :286, p. 12), and the States may
  appeal Count II, on which the judgment gave the defendants partial judgment
  (docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-149.txt:19 "partial judgment in favor of" and :20
  "defendants as to Count II."), by 2026-12-28, the time to appeal medically-frail-impairment-phrase-vacated gives.
  Taylor v. Kennedy, D. Md. 1:26-cv-03705, still challenges the 12-month window (ledger L1-12); on 2026-10-29 its
  docket held no order
  on a challenged provision, as the delivery plan's section 2.2 records. Lines 1933 and 1952 are on 91 FR 33405 and
  33407, after the page markers on lines 1884 and 1945. Whether a person is medically frail is the agency's
  determination.

### missing-claims-cannot-defeat-frailty-exclusion

- Rule: The preamble says the absence of adjudicated claims or encounter data altogether, and the absence of
  particular claims or types of claims in available adjudicated claims data, may not be used to determine
  ineligibility for the exclusion based on medical frailty or other special medical needs; that an individual may
  not be determined not to be medically frail only because their condition or utilization relates to one or more
  non-listed diagnosis codes; and that States must provide an individual with the opportunity to provide
  documentation or other information demonstrating the status when the State is unable to verify it using
  information available to the State.
- Citation: Preamble to 42 CFR 435.557(f)(1); 91 FR 33406
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1937 "the absence of adjudicated claims or encounter data altogether, as well as the absence of particular claims or types of claims in available adjudicated claims data, may not be used to determine ineligibility for the exclusion based on medical frailty or other special medical needs"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1937 "an individual may not be determined not to be medically frail only because their condition or utilization relates to one or more non-listed diagnosis codes"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1937 "States must provide an individual with the opportunity to provide documentation or other information demonstrating medical frailty or otherwise having other special medical needs status when the State is unable to verify the excluded status using information available to the State"
- Tier: preamble
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; court ruling: a ruling in Taylor v. Kennedy, D. Md. 1:26-cv-03705, or an
  appeal, a stay or a new order in Massachusetts v. Oz; CMS guidance
- Note: Could go either way, so dangerous: a person whose State finds no claims for them, told that settles it,
  may meet a requirement that does not apply to them, and a person told the State cannot decide without claims,
  so they need send nothing, may not meet one that does. The preamble gives claims lag as the reason:
  docs/domain/cms-2454-ifc/2026-11094.xml:1937 "particularly in cases where an individual recently obtained a
  diagnosis and medical services, but the claims data are lagging", and it says the same of new applicants and new
  conditions (:1940, 91 FR 33406). The court quoted the sentence on missing claims among the Government's reasons
  for the twelve-month lookback period it upheld
  (docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:294 to :304, pp. 12-13). The States may
  appeal Count II, on which the judgment gave the defendants partial judgment
  (docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-149.txt:19 "partial judgment in favor of" and :20
  "defendants as to Count II."), by 2026-12-28, the time to appeal medically-frail-impairment-phrase-vacated gives.
  This row leaves
  out the passage's account of the information States should gather and the methods they may use, which names
  level of impairment among the domains, acuity scores, and lists of diagnosis codes combined with utilization data
  and severity; it was written for the definition with the vacated words, and
  medically-frail-impairment-phrase-vacated lists the line among those tied in part to them. A person whose
  condition is not on the State's list can ask to be considered, as request-consideration-when-condition-not-listed
  says. Line 1937 is on 91 FR 33406, after the page marker on line 1936. Whether a person is medically frail is the
  agency's determination.

### frailty-documentation-from-many-kinds-of-practitioner

- Rule: The preamble says a person's status as medically frail or otherwise having special medical needs may be
  apparent from other documentation or information they provide, even when they do not identify themselves on a
  screener, and that States may accept provider documentation from many types of practitioners qualified under
  State scope of practice laws to determine that an individual's condition qualifies them, including physicians,
  nurse practitioners, physician assistants, psychologists, counselors and therapists, clinical social workers, and
  other practitioners credentialed by the State. States' lists of qualified practitioners must be shared with CMS
  upon request.
- Citation: Preamble to 42 CFR 435.557(f)(1); 91 FR 33406
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1939 "but their status as medically frail or otherwise having special medical needs may be apparent based on other documentation or information provided by the individual"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1939 "States may accept provider documentation from many types of practitioners, including physicians, nurse practitioners, physician assistants, psychologists, counselors and therapists, clinical social workers, and other practitioners credentialed by the State"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1939 "qualified to determine that an individual's condition qualifies them as medically frail or having other special medical needs under State scope of practice laws"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1939 "must be shared with us upon request as part of our oversight and data monitoring activities"
- Tier: preamble
- State election: yes; the state chooses which practitioners' documentation it accepts, among those qualified
  under its scope of practice laws; where it has not chosen, the preamble names no default
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; court ruling; CMS guidance; state rule
- Note: Could go either way, so dangerous: a person told only a physician's letter counts may seek one when a
  counselor's would do, and a person told any practitioner's letter counts may send one from a practitioner their
  State does not accept and not meet a requirement that applies to them. Documentation is what
  frailty-documentation-or-sworn-statement-before-2028, frailty-verified-at-first-renewal-after-sworn-statement and
  second-frailty-claim-after-sworn-statement-needs-other-proof let the State ask for. Line 1939 is on 91 FR 33406,
  after the page marker on line 1936. Whether a document is sufficient, and whether the person is medically frail,
  is the agency's determination.

### blind-as-defined-in-section-1614

- Rule: Section 1614(a)(2) of the Social Security Act, whose definition 42 CFR 435.554(c)(5)(i)(A) incorporates for
  an individual who is blind, considers an individual blind if they have central visual acuity of 20/200 or less in
  the better eye with the use of a correcting lens. An eye with a limitation in the fields of vision such that the
  widest diameter of the visual field subtends an angle no greater than 20 degrees is considered as having a central
  visual acuity of 20/200 or less. An individual is also considered blind if they are blind as defined under a State
  plan approved under title X or XVI of the Act (subchapter X or XVI in the Code) as in effect for October 1972 and
  received aid under that plan, on the basis of blindness, for December 1973, so long as they are continuously blind
  as so defined.
- Citation: SSA 1614(a)(2); 42 U.S.C. 1382c(a)(2)
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:23 "if he has central visual acuity of 20/200 or less in the better eye with the use of a correcting lens"
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:23 "the widest diameter of the visual field subtends an angle no greater than 20 degrees shall be considered"
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:23 "if he is blind as defined under a State plan approved under subchapter X or XVI as in effect for October 1972 and received aid under such plan (on the basis of blindness) for December 1973, so long as he is continuously blind as so defined"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3679 "Who is blind or disabled (as defined in section 1614 of the Social Security Act);"
- Tier: statute
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; court ruling; CMS guidance
- Note: Could go either way, so dangerous: a person whose corrected vision in the better eye is 20/200 or less,
  told only total blindness counts, may meet a requirement that does not apply to them, and a person with a
  lesser loss of vision, told any loss counts, may not meet one that does. The definitions in section 1614(a) are
  written for title XVI, Supplemental Security Income ("for purposes of this subchapter", line 23), and the
  regulation incorporates them by reference; the preamble paraphrases this paragraph's first sentence at
  docs/domain/cms-2454-ifc/2026-11094.xml:1027 (91 FR 33374). The statute is quoted from govinfo's United States
  Code, 2024 Edition, current through 2025-01-06, which the manifest entry compares with uscode.house.gov's release
  point through Public Law 119-136 and finds no later amendment to (a)(2) or (a)(3). This topic rows paragraph
  (a)(2) and each paragraph of (a)(3) that can reach a person aged 19 to 64, the ages
  applicable-individual-under-the-state-plan and applicable-individual-under-a-demonstration give for the
  requirement: disabled-as-defined-in-section-1614 for (a)(3)(A) and (B), which state one rule, and
  disabling-impairment-medically-demonstrable, substantial-gainful-activity-criteria,
  disabled-under-former-state-plan, combined-effect-of-impairments-considered,
  title-ii-disability-rules-apply-to-section-1614 and drug-addiction-or-alcoholism-material-not-disabled for (D),
  (E), (F), (G), (H) and (J). Left out, because each concerns only individuals under the age of 18, younger than
  those ages: (a)(3)(C), which defines disability for an individual under the age of 18 (lines 26 and 27);
  (a)(3)(I), on evaluating the case of an individual who has not attained the age of 18 years (line 48); and clauses
  (ii) and (iv) of (a)(3)(H), on reviews of individuals under 18 and of infants of low birth weight (lines 33 to 36
  and 42 to 47), which the (H) row leaves out. Also not rowed, because the regulation incorporates section 1614 for
  blind or disabled and (a)(2) and (a)(3) are where the section defines those words:
  (a)(1), on who is an aged, blind, or disabled individual for title XVI, with its age, residence and citizenship
  conditions (lines 18 to 21); (a)(4), on when a recipient of benefits based on disability may be found no longer
  entitled to them (lines 50 to 73); and subsections (b) to (f), on spouses, children, the United States and
  deeming (lines 74 to 92). Whether a person is blind as section 1614 defines it is the agency's determination.

### disabled-as-defined-in-section-1614

- Rule: Section 1614(a)(3)(A) and (B) of the Social Security Act, whose definition 42 CFR 435.554(c)(5)(i)(A)
  incorporates for an individual who is disabled, consider an individual disabled if they are unable to engage in
  any substantial gainful activity by reason of any medically determinable physical or mental impairment which can
  be expected to result in death or which has lasted or can be expected to last for a continuous period of not less
  than twelve months. They are determined to be under a disability only if their physical or mental impairment or
  impairments are of such severity that they are not only unable to do their previous work but cannot, considering
  their age, education, and work experience, engage in any other kind of substantial gainful work which exists in
  the national economy, regardless of whether such work exists in the immediate area in which they live, whether a
  specific job vacancy exists for them, or whether they would be hired if they applied for work. Work which exists
  in the national economy means work which exists in significant numbers either in the region where the individual
  lives or in several regions of the country.
- Citation: SSA 1614(a)(3)(A); SSA 1614(a)(3)(B); 42 U.S.C. 1382c(a)(3)(A)-(B)
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:24 "if he is unable to engage in any substantial gainful activity by reason of any medically determinable physical or mental impairment which can be expected to result in death or which has lasted or can be expected to last for a continuous period of not less than twelve months"
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:25 "he is not only unable to do his previous work but cannot, considering his age, education, and work experience, engage in any other kind of substantial gainful work which exists in the national economy"
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:25 "regardless of whether such work exists in the immediate area in which he lives, or whether a specific job vacancy exists for him, or whether he would be hired if he applied for work"
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:25 "means work which exists in significant numbers either in the region where such individual lives or in several regions of the country"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3679 "Who is blind or disabled (as defined in section 1614 of the Social Security Act);"
- Tier: statute
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; court ruling; CMS guidance
- Note: Could go either way, so dangerous: a person who cannot do their past work or any other work, told a
  disability must be visible or listed by name to count, may meet a requirement that does not apply to them, and a
  person who could do other work, told any condition that keeps them from their old job counts, may not meet one
  that does. Subparagraph (A) opens "Except as provided in subparagraph (C)" (line 24), which is the definition for
  an individual under the age of 18 and is left out, as blind-as-defined-in-section-1614 says. The preamble
  paraphrases (A) at docs/domain/cms-2454-ifc/2026-11094.xml:1027 (91 FR 33374), and it ties this group to section
  1614 and not to the broader definition of a disabled individual in § 435.554(a) (:1023, 91 FR 33373). A person
  who is not disabled under section 1614 may still be in another of the five groups, since
  docs/domain/cms-2454-ifc/2026-11094.xml:1020 "Individuals only need to fit within one of these categories to
  qualify for the medically frail exclusion" (91 FR 33373); the groups are medically-frail-disabling-mental-disorder,
  medically-frail-disability-impairing-daily-living and the others medically-frail-defined lists. What counts as
  substantial gainful activity is substantial-gainful-activity-criteria. Whether a person is disabled as section 1614
  defines it is the agency's determination.

### disabling-impairment-medically-demonstrable

- Rule: For section 1614(a)(3) of the Social Security Act, a physical or mental impairment is an impairment that
  results from anatomical, physiological, or psychological abnormalities which are demonstrable by medically
  acceptable clinical and laboratory diagnostic techniques.
- Citation: SSA 1614(a)(3)(D); 42 U.S.C. 1382c(a)(3)(D)
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:28 "a physical or mental impairment is an impairment that results from anatomical, physiological, or psychological abnormalities which are demonstrable by medically acceptable clinical and laboratory diagnostic techniques"
- Tier: statute
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; court ruling; CMS guidance
- Note: Could go either way, so dangerous: a person told their own account of a condition is enough may send
  nothing more and not meet a requirement that applies to them, and a person told only a laboratory test counts may
  seek one when clinical findings would do. The paragraph defines the impairment that
  disabled-as-defined-in-section-1614 requires, so it binds only the group of an individual who is blind or
  disabled, and not the other four groups of medically-frail-defined. Whether an impairment is medically
  demonstrable is the agency's determination.

### substantial-gainful-activity-criteria

- Rule: The Commissioner of Social Security prescribes by regulation the criteria for when services performed or
  earnings derived from services demonstrate an individual's ability to engage in substantial gainful activity, and
  an individual whose services or earnings meet those criteria is found not to be disabled, notwithstanding section
  1614(a)(3)(B) of the Social Security Act. Where an individual's disability is severe enough to result in a
  functional limitation requiring assistance for them to work, their earnings exclude the cost to them of attendant
  care services, medical devices, equipment, prostheses, and similar items and services necessary for that purpose,
  as the Commissioner's regulations determine, whether or not the assistance is also needed for their normal daily
  functions, and subject to reasonable limits the Commissioner may prescribe. Routine drugs and routine medical
  services are not excluded unless necessary for the control of the disabling condition. Determinations on
  substantial gainful activity are made without regard to the legality of the activity.
- Citation: SSA 1614(a)(3)(E); 42 U.S.C. 1382c(a)(3)(E)
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:29 "The Commissioner of Social Security shall by regulations prescribe the criteria for determining when services performed or earnings derived from services demonstrate an individual's ability to engage in substantial gainful activity."
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:29 "there shall be excluded from such earnings an amount equal to the cost (to such individual) of any attendant care services, medical devices, equipment, prostheses, and similar items and services"
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:29 "(not including routine drugs or routine medical services unless such drugs or services are necessary for the control of the disabling condition)"
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:29 "whether or not such assistance is also needed to enable him to carry out his normal daily functions"
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:29 "an individual whose services or earnings meet such criteria shall be found not to be disabled"
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:29 "without regard to the legality of the activity"
- Tier: statute
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; court ruling; CMS guidance
- Note: Could go either way, so dangerous: a person who works a little, told any work rules out a disability, may
  meet a requirement that does not apply to them, and a person whose earnings meet the Commissioner's criteria,
  told their work does not matter, may count on being in this group and not meet a requirement that applies to
  them. The criteria, and the amounts they set, are in the Commissioner's regulations, which are not stored, so no
  row gives an amount. The paragraph says when work shows a person is not disabled under section 1614, and nothing
  about the other four groups of medically-frail-defined. Whether a person's work is substantial gainful activity
  is the agency's determination.

### disabled-under-former-state-plan

- Rule: Notwithstanding section 1614(a)(3)(A) through (E) of the Social Security Act, an individual is also
  considered disabled for title XVI if they are permanently and totally disabled as defined under a State plan
  approved under title XIV or XVI of the Act (subchapter XIV or XVI in the Code) as in effect for October 1972 and
  received aid under that plan, on the basis of disability, for December 1973 and for at least one month before
  July 1973, so long as they are continuously disabled as so defined.
- Citation: SSA 1614(a)(3)(F); 42 U.S.C. 1382c(a)(3)(F)
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:30 "Notwithstanding the provisions of subparagraphs (A) through (E), an individual shall also be considered to be disabled for purposes of this subchapter"
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:30 "if he is permanently and totally disabled as defined under a State plan approved under subchapter XIV or XVI as in effect for October 1972"
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:30 "and received aid under such plan (on the basis of disability) for December 1973 (and for at least one month prior to July 1973), so long as he is continuously disabled as so defined"
- Tier: statute
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; court ruling; CMS guidance
- Note: Could go either way, so dangerous: a person continuously disabled under a former State plan since before
  1974, who received aid under it then, told only the test in disabled-as-defined-in-section-1614 counts, may meet
  a requirement that does not apply to them, and a person told any disability once recognized under a former State
  plan counts, without the aid for December 1973 and for a month before July 1973, or without being continuously
  disabled as so defined since, may not meet one that does. The Code writes title XIV and title XVI as subchapter
  XIV and "this subchapter". This paragraph widens only the group of an individual who is blind or disabled, and
  says nothing about the other four groups of medically-frail-defined. Whether a person was disabled under a former
  State plan and has stayed continuously disabled as it defined the term is the agency's determination.

### combined-effect-of-impairments-considered

- Rule: In determining whether an individual's physical or mental impairment or impairments are of a sufficient
  medical severity to be the basis of eligibility under section 1614 of the Social Security Act, the Commissioner of
  Social Security considers the combined effect of all of the individual's impairments, without regard to whether
  any such impairment, if considered separately, would be of such severity. If the Commissioner finds a medically
  severe combination of impairments, the combined impact of the impairments is considered throughout the
  disability determination process.
- Citation: SSA 1614(a)(3)(G); 42 U.S.C. 1382c(a)(3)(G)
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:31 "the Commissioner of Social Security shall consider the combined effect of all of the individual's impairments without regard to whether any such impairment, if considered separately, would be of such severity"
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:31 "the combined impact of the impairments shall be considered throughout the disability determination process"
- Tier: statute
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; court ruling; CMS guidance
- Note: Could go either way, so dangerous: a person with several conditions, none severe alone, told each must be
  severe by itself, may meet a requirement that does not apply to them, and a person told several mild conditions
  always add up to a disability may not meet one that does. The paragraph names the Commissioner, as section 1614
  does throughout, and the regulation incorporates its definition for the exclusion. Whether a person's
  impairments together are severe enough is the agency's determination.

### title-ii-disability-rules-apply-to-section-1614

- Rule: In determinations of disability under title XVI of the Social Security Act, the provisions of 42 U.S.C.
  421(h), 421(k) and 423(d)(5) apply in the same manner as they apply to determinations of disability under title
  II. If an individual is eligible for title XVI benefits by reason of disability for the month before the month
  in which they attain the age of 18 years, the Commissioner of Social Security redetermines that eligibility by
  applying the criteria used in determining initial eligibility for individuals who are age 18 or older, either
  during the 1-year period beginning on their 18th birthday or, in lieu of a continuing disability review, whenever
  the Commissioner determines that their case is subject to that redetermination; paragraph (4) does not apply to
  it.
- Citation: SSA 1614(a)(3)(H)(i); SSA 1614(a)(3)(H)(iii); 42 U.S.C. 1382c(a)(3)(H)
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:32 "the provisions of sections 421(h), 421(k), and 423(d)(5) of this title shall apply in the same manner as they apply to determinations of disability under subchapter II"
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:37 "for the month preceding the month in which the individual attains the age of 18 years, the Commissioner shall redetermine such eligibility"
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:38 "(I) by applying the criteria used in determining initial eligibility for individuals who are age 18 or older; and"
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:39 "either during the 1-year period beginning on the individual's 18th birthday or, in lieu of a continuing disability review, whenever the Commissioner determines that an individual's case is subject to a redetermination under this clause"
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:41 "With respect to any redetermination under this clause, paragraph (4) shall not apply."
- Tier: statute
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; court ruling; CMS guidance
- Note: Could go either way, so dangerous: a person found disabled as a child, told that finding still stands
  after 18, may not meet a requirement that applies to them once the adult criteria of
  disabled-as-defined-in-section-1614 are applied, and a person told a childhood finding ends at 18 with nothing
  more may meet a requirement that does not apply to them while that finding stands. The Code writes title II and
  title XVI as subchapter II and "this subchapter". 42 U.S.C. 421(h), 421(k) and 423(d)(5) are not stored and were
  not read, so this row says only that they apply. Clause (ii), on reviews at least once every 3 years of
  individuals under 18 whose impairment is likely to improve (lines 33 to 36), and clause (iv), on reviews within 12
  months after birth for infants whose low birth weight is material to the finding (lines 42 to 47), concern
  children and are left out. Whether a person is disabled as section 1614 defines it is the agency's
  determination.

### drug-addiction-or-alcoholism-material-not-disabled

- Rule: Notwithstanding section 1614(a)(3)(A) of the Social Security Act, an individual is not considered disabled
  for title XVI if alcoholism or drug addiction would, but for this rule, be a contributing factor material to the
  Commissioner of Social Security's determination that the individual is disabled.
- Citation: SSA 1614(a)(3)(J); 42 U.S.C. 1382c(a)(3)(J)
- Source: docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html:49 "an individual shall not be considered to be disabled for purposes of this subchapter if alcoholism or drug addiction would (but for this subparagraph) be a contributing factor material to the Commissioner's determination that the individual is disabled"
- Tier: statute
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: final rule; court ruling; CMS guidance
- Note: Could go either way, so dangerous: a person whose disability rests on alcoholism or drug addiction, told
  they are therefore in no group, may meet a requirement that does not apply to them, and a person told they are
  disabled under section 1614 when this paragraph rules it out may not meet one that does. This paragraph narrows
  only the group of an individual who is blind or disabled. An individual only needs to fit within one of the five
  groups (docs/domain/cms-2454-ifc/2026-11094.xml:1020, 91 FR 33373), and an individual with a substance use
  disorder who is not in stable recovery is in the group medically-frail-substance-use-disorder rows. A person
  participating in a drug addiction or alcoholic treatment and rehabilitation program may also be excluded under
  § 435.554(c)(8), as treatment-program-participant-excluded says. Whether alcoholism or drug addiction is material
  to a finding of disability, and whether a person is in any group, is the agency's determination.

### state-may-check-exclusions-in-own-records-first

- Rule: CMS's frailty deck says States may wish to first look at exclusions for which reliable information is
  readily available in the State's system, such as status as a parent of a dependent child 13 years of age or
  under, pregnancy status or American Indian status, before evaluating qualification for exclusions that require
  other data sources or are more likely to require documentation, which may include medical frailty. It encourages
  States to design their process in a way that minimizes administrative burden, considering factors such as the
  availability of data and the likelihood that an individual has documentation reasonably available if data are
  not available.
- Citation: CMS, Implementing Medical Frailty Under Community Engagement, slide 10
- Source: docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt:126 "States may wish to first look at exclusions for which reliable information is"
- Source: docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt:128 "years of age or under, pregnancy status or American Indian status) before"
- Source: docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt:129 "evaluating qualification for exclusions that require other data sources or are"
- Source: docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt:130 "more likely to require documentation, which may include medical frailty."
- Source: docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt:123 "encourage states to design their process in such a way that minimizes administrative"
- Source: docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt:124 "burden, considering factors such as the availability of data and the likelihood an individual"
- Source: docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt:125 "has reasonably available documentation if data are not available."
- Tier: agency guidance
- State election: yes; the state chooses the order in which it evaluates the exclusions; where it has not chosen,
  the deck sets no order
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: CMS guidance: a revised deck; court ruling; final rule
- Note: Could go either way, so dangerous: a person told the State will find every exclusion in its own records
  first may wait and not answer a request about a status its records do not show, and a person told the State must
  ask them about every exclusion may send proof of a status its records already show. The deck is "Implementing
  Medical Frailty Under Community Engagement (Section 71119 of WFTC Legislation)" (lines 2 and 3); medicaid.gov
  posted it on 2026-09-08, its page 1 states no date, and it says it summarizes policy as of the date it was
  presented (line 6). The exclusions it names are rows of their own:
  parent-guardian-caretaker-relative-or-family-caregiver-excluded, pregnant-or-postpartum-excluded and
  american-indian-excluded. § 435.557(a) defines reliable information available
  to the State: docs/domain/sources/federal-register/C1-2026-11094.xml:29 "information necessary for determining
  eligibility to which the agency has access or should have access". The slide's first point, that States must,
  where possible, verify medical frailty on an ex parte basis (lines 113 to 115), is carried by
  frailty-verified-first-from-reliable-information from the regulation and the statute. The slide also introduces
  the deck's tiered medical frailty framework (lines 116 to 120), which no row carries, because its tiers 1 and 2
  are defined by the words medically-frail-impairment-phrase-vacated records as vacated (page 12, lines 154 to
  161); this claim does not rest on them. Slide 11 restates those words as a condition for every group (lines 138
  to 143). Whether a person is excluded is the agency's determination.

### documents-state-may-seek-for-frailty

- Rule: CMS's frailty deck says the type of documentation a State may seek from an individual to verify whether
  the individual qualifies as medically frail may include, but is not limited to: health records such as medical
  history, treatment records, progress notes, discharge paperwork, medication lists, and lab or other diagnostic
  test results; provider documentation or certification; managed care plan care management information; and level
  of care or functional assessment information that is not in a State's administrative data.
- Citation: CMS, Implementing Medical Frailty Under Community Engagement, slide 20
- Source: docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt:372 "states may seek documentation from the individual"
- Source: docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt:373 "to verify whether the individual qualifies as medically frail."
- Source: docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt:374 "The type of documentation may include, but is not limited to:"
- Source: docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt:375 "Health records such as medical history, treatment records, progress notes,"
- Source: docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt:376 "discharge paperwork, medication lists, and lab or other diagnostic test results;"
- Source: docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt:377 "Provider documentation or certification;"
- Source: docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt:378 "Managed care plan care management information; and/or"
- Source: docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt:379 "Level of care or functional assessment information that is not in a"
- Source: docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt:380 "administrative data."
- Tier: agency guidance
- State election: yes; the state chooses which documentation it seeks; where it has not chosen, the deck names no
  default and its list is not limited
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: CMS guidance: a revised deck; court ruling; final rule
- Note: Could go either way, so dangerous: a person told only a doctor's certification counts may seek one when
  their treatment records would do, and a person told any one of these settles it may send a document their State
  does not find sufficient and not meet a requirement that applies to them. The deck sets this list in tier 3 of
  its tiered medical frailty framework, for individuals its data do not place in tier 1 or tier 2, as its trigger
  for the review in which the State may seek the documentation:
  docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt:371 "For individuals where there is
  insufficient data OR no data for Tier 1 or 2, this triggers a" and :372 "manual individualized review where
  states may seek documentation from the individual". Tiers 1 and 2 are defined by the words
  medically-frail-impairment-phrase-vacated records as vacated: :155 "to comply with the community engagement
  requirement is significantly impaired" and :160 "additional information is needed to determine if the condition
  significantly impairs" (page 12). So this row carries the list and neither the tier nor its trigger. When a
  State may require documentation is in the regulation's rows frailty-documentation-or-sworn-statement-before-2028
  and one-sworn-statement-per-period-of-enrollment-from-2028. That level of care or functional assessment information
  may still bear on the group whose own words require a disability that significantly impairs the ability to perform one
  or more activities of daily living, medically-frail-disability-impairing-daily-living, is an inference. The row leaves
  out the slide's last point (lines 381 to 384), on statements under penalty of perjury before and from January 1, 2028,
  which frailty-documentation-or-sworn-statement-before-2028 and one-sworn-statement-per-period-of-enrollment-from-2028
  carry from the regulation. The rows missing-claims-cannot-defeat-frailty-exclusion and
  frailty-documentation-from-many-kinds-of-practitioner give the preamble's opportunity to provide documentation and the
  practitioners whose documentation a State may accept. Whether a document is sufficient, and whether the person is
  medically frail, is the agency's determination.

### stable-recovery-read-as-five-consecutive-years

- Rule: CMS's frailty deck reads the exclusion of individuals in stable recovery from the substance use disorder
  group of 42 CFR 435.554(c)(5)(i)(B) as meaning that an individual who is in recovery from a substance use
  disorder for 5 or more consecutive years would not be considered medically frail under that group. The
  regulation says an individual who is in recovery for 5 or more years.
- Citation: CMS, Implementing Medical Frailty Under Community Engagement, slide 31
- Source: docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt:745 "42 CFR 435.554(c)(5)(i)(B) excludes individuals in stable recovery from the SUD category of"
- Source: docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt:746 "medically frail, which means an individual who is in recovery from an SUD for 5 or more"
- Source: docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.txt:747 "consecutive years would not be considered medically frail under the SUD category."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3680 "(which means, an individual who is in recovery for 5 or more years)"
- Tier: agency guidance
- State election: no
- Verified: 2026-10-29, read in source
- Error direction: dangerous
- Recheck: CMS guidance: a revised deck; court ruling: a ruling in Taylor v. Kennedy, D. Md. 1:26-cv-03705, or an
  appeal, a stay or a new order in Massachusetts v. Oz; final rule; correction notice
- Note: Could go either way, so dangerous: a person whose recovery adds up to 5 years or more with a break in it,
  told the years need not be consecutive, may meet a requirement that does not apply to them, and the same person,
  told the deck's reading binds their State when the State reads the regulation otherwise, may count on the
  exclusion and not meet a requirement that applies to them. The regulation, medically-frail-substance-use-disorder,
  does not say whether the years must be unbroken; the deck is the only stored source that does, as CMS's reading
  at its tier, and its page 5 restates the regulation without the word (lines 45 and 46). The row leaves out the
  slide's other points: that to find an individual in recovery for less than 5 years medically frail the State
  must find that the disorder significantly impairs their ability to comply (lines 748 to 750), the words
  medically-frail-impairment-phrase-vacated records as vacated; that § 435.557(f)(1) has States look back at claims
  adjudicated in the preceding 12 months (lines 751 to 754), which frailty-verified-first-from-reliable-information
  carries; and that CMS, as of the date of the presentation, anticipates allowing States to use claims and
  encounter data from the preceding 5 years to verify that an individual is not in stable recovery (lines 755 to
  758), which is CMS's intention, gets no row and goes on the skill's watch list. Taylor v. Kennedy, D. Md.
  1:26-cv-03705, challenges the stable recovery carve-out (ledger L1-12). Whether a person is in stable recovery is
  the agency's determination.

## Exceptions for a month: mandatory exceptions, and optional short-term hardship exceptions

### mandatory-exception-deemed-to-have-met-the-requirement-for-the-month

- Rule: A State must deem an applicable individual to have demonstrated community engagement under § 435.552 for a
  month if, for part or all of that month, the individual was in one of the four groups of § 435.553(a), or if, at
  any point during the 3-month period ending on the first day of that month, the individual was an inmate of a
  public institution, as § 435.553(b) says.
- Citation: 42 CFR 435.553 introductory text, (a) and (b); 91 FR 33471
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3623 "A State must deem an applicable individual to have demonstrated community engagement under"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3623 "for a month if"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3624 "(a) For part or all of that month, the individual was:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3629 "(b) At any point during the 3-month period ending on the first day of that month, the individual was an inmate of a public institution."
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:592 "The State shall deem an applicable individual to have demonstrated community engagement under paragraph (2) for a month"
- Tier: regulation
- State election: no
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person told an exception covers a month it does not may not meet the
  requirement for that month, and a person told no exception reaches them may gather proof of hours for a month the
  State must deem met. The regulation says "must"; the statute says the State "shall deem" (SSA 1902(xx)(3)(A),
  :592), and no stored source lets a State decline it. A person deemed to have demonstrated community engagement is
  still an applicable individual, as specified-excluded-individuals-are-not-deemed-compliant says, and is deemed only
  for the months the exception is met, as deemed-only-for-the-months-an-exception-is-met says. Which months are
  checked is § 435.556, which increment 2.7a takes. The groups are
  under-19-for-part-of-the-month-is-a-mandatory-exception, medicare-part-a-or-b-is-a-mandatory-exception,
  mandatory-coverage-group-is-a-mandatory-exception and
  specified-excluded-individual-is-a-mandatory-exception, and the months after release are
  inmate-in-the-3-months-before-the-month-is-a-mandatory-exception. The section is on 91 FR 33471, between the page
  markers on lines 3593 and 3666. Whether a person met an exception for a month is the agency's determination.

### under-19-for-part-of-the-month-is-a-mandatory-exception

- Rule: A State must deem an applicable individual to have demonstrated community engagement for a month if, for
  part or all of that month, the individual was under the age of 19 years.
- Citation: 42 CFR 435.553(a)(1); 91 FR 33471
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3624 "(a) For part or all of that month, the individual was:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3625 "(1) Under the age of 19 years;"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:600 "under the age of 19;"
- Tier: regulation
- State election: no
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person who turned 19 during a month, told only months spent wholly
  under 19 count, may gather proof for a month the State must deem met, and a person told being under 19 excludes
  them from the requirement may not meet it in the months after they turn 19. what-matters-most.md section 12 lists
  the error "Under 19 is an exclusion"; the correction is that it is a mandatory exception, § 435.553(a)(1). Under
  19 is not among the categories of § 435.554(c) in specified-excluded-individual-meets-one-category, and an
  applicable individual is at least 19 (docs/domain/cms-2454-ifc/2026-11094.xml:3512 "At least 19 and under 65 years
  of age"), so the exception covers a reviewed month in which a person who is an applicable individual when assessed
  was under 19 for part or all of it. Under 19 is not an exclusion because it reaches a month, not the person. The
  adult group leaves out people under 19 (docs/domain/sources/ecfr/2026-10-21/42-cfr-435.119.xml:6 "Are age 19 or
  older and under age 65"), people entitled to or enrolled for Medicare (:8) and people described in an earlier
  mandatory group (docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:51 "are not described in a
  previous subclause of this clause"), so this exception and those of (a)(2) and (a)(3) reach mostly months reviewed
  before a person became an applicable individual, and parts of months (an inference). The requirement's own age
  range is in applicable-individual-under-the-state-plan. Whether a person was under 19 for part of a month is the
  agency's determination.

### medicare-part-a-or-b-is-a-mandatory-exception

- Rule: A State must deem an applicable individual to have demonstrated community engagement for a month if, for
  part or all of that month, the individual was entitled to or enrolled for Medicare benefits under part A, or
  enrolled for benefits under part B, of title XVIII of the Act.
- Citation: 42 CFR 435.553(a)(2); 91 FR 33471
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3624 "(a) For part or all of that month, the individual was:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3626 "(2) Entitled to or enrolled for Medicare benefits under part A or enrolled for benefits under part B of title XVIII of the Act;"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:602 "entitled to, or enrolled for, benefits under part A of title XVIII, or enrolled for benefits under part B of title XVIII"
- Tier: regulation
- State election: no
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person who could enroll in part B and has not, told qualifying is
  enough, may not meet the requirement, and a person enrolled in part B for part of a month, told they need part A,
  may gather proof for a month the State must deem met. For part A, entitlement or enrollment is enough; for part B,
  only enrollment. Research L2 found CMS's renew-info pages say "have or qualify for Medicare (Part A ... and/or
  Part B ...)", wider than this paragraph for part B (ledger L2-14, research L2 section E6); the pages are not
  stored. Entitlement to part A and enrollment in part B are facts the State holds, so under decision record 0015
  these, among the provisions that set them, are stored and cited here and have no rows: 42 U.S.C. 426, section 226
  of the Act, docs/domain/sources/govinfo/42-usc-426-2024-edition-2026-11-13.html:17 "Individuals over 65 years" and
  :25 "Individuals under 65 years"; 42 U.S.C. 426-1, section 226A, on end stage renal disease,
  docs/domain/sources/govinfo/42-usc-426-1-2024-edition-2026-11-14.html:22 "is medically determined to have end
  stage renal disease; and" and :25 "be entitled to benefits under part A and eligible to enroll under part B"; 42
  U.S.C. 1395i-2 and 1395i-2a, sections 1818 and 1818A, under which a person not otherwise entitled to part A may be
  eligible to enroll in it, docs/domain/sources/govinfo/42-usc-1395i-2-2024-edition-2026-11-14.html:20 "has
  attained the age of 65," and :23 "is not otherwise entitled to benefits under this part," and
  docs/domain/sources/govinfo/42-usc-1395i-2a-2024-edition-2026-11-14.html:20 "has not attained the age of 65;"
  and :24 "is not otherwise entitled to benefits under this part,", each followed by "shall be eligible to enroll
  in the insurance program established by this part" (1395i-2 :25, 1395i-2a :26); and 42 U.S.C. 1395o, section
  1836, which says who is eligible to enroll in part B,
  docs/domain/sources/govinfo/42-usc-1395o-2024-edition-2026-11-13.html:20 "is entitled to hospital insurance
  benefits under part A, or" and :23 "is eligible to enroll in the insurance program established by this part".
  Section 1836(b), 42 U.S.C. 1395o(b), lets a person whose entitlement to part A ends after a kidney transplant
  under 42 U.S.C. 426-1(b)(2) (426-1 :33) enroll or be deemed enrolled in part B "solely for purposes of coverage
  of immunosuppressive drugs" (1395o :26), and makes them ineligible for it in any period in which they are
  "enrolled under a State plan (or waiver of such plan) under subchapter XIX and is eligible to receive benefits
  for immunosuppressive drugs" (:29, :32). No stored source says whether that enrollment is enrollment for benefits
  under part B for this paragraph, so this row waits on the open question on part B for immunosuppressive drugs.
  Being eligible to enroll in part B is not being enrolled. The preamble says a State would generally have this
  information from its eligibility determination (docs/domain/cms-2454-ifc/2026-11094.xml:1996, 91 FR 33409).
  The adult group leaves out people entitled to or enrolled for Medicare
  (docs/domain/sources/ecfr/2026-10-21/42-cfr-435.119.xml:8 "Are not entitled to or enrolled for Medicare benefits
  under part A or B"), so this exception reaches mostly months reviewed before a person became an applicable
  individual, and parts of months (an inference), as under-19-for-part-of-the-month-is-a-mandatory-exception sets
  out. Whether a person was entitled to or enrolled in Medicare for part of a month is the agency's determination.

### mandatory-coverage-group-is-a-mandatory-exception

- Rule: A State must deem an applicable individual to have demonstrated community engagement for a month if, for
  part or all of that month, the individual was described in any of the mandatory coverage groups in subclauses (I)
  through (VII) of section 1902(a)(10)(A)(i) of the Act under the Medicaid State plan.
- Citation: 42 CFR 435.553(a)(3); 91 FR 33471
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3624 "(a) For part or all of that month, the individual was:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3627 "(3) Described in any mandatory coverage groups in subclauses (I) through (VII) of section 1902(a)(10)(A)(i) of the Act under the Medicaid State plan; or,"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:604 "described in any of subclauses (I) through (VII) of subsection (a)(10)(A)(i)"
- Tier: regulation
- State election: no
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person described in one of the groups for part of a month, told only
  people enrolled in it count, may gather proof for a month the State must deem met, and a person in none of them,
  told any Medicaid group counts, may not meet the requirement. The paragraph says "described in", not enrolled in.
  Subclauses (I) to (V) are rows: mandatory-group-receiving-cash-assistance,
  mandatory-group-receiving-ssi-or-qualified-severely-impaired, mandatory-group-qualified-pregnant-women-or-children,
  mandatory-group-described-in-subsection-l1a-or-b and mandatory-group-qualified-family-members. Subclauses (VI) and
  (VII) have none, because they describe children who have attained one year of age but not 6, and children who
  have attained 6 but not 19 (docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:49 and :50,
  through subsection (l)(1)(C) and (D), :565 and :566), whom under-19-for-part-of-the-month-is-a-mandatory-exception
  already reaches. The preamble says a State would generally screen for and have this information as part of the
  eligibility determination (docs/domain/cms-2454-ifc/2026-11094.xml:1996, 91 FR 33409). The adult group leaves out
  people described in an earlier subclause (docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:51
  "are not described in a previous subclause of this clause"), so this exception reaches mostly months reviewed
  before a person became an applicable individual, and parts of months (an inference), as
  under-19-for-part-of-the-month-is-a-mandatory-exception sets out. Whether a person was described in a group for
  part of a month is the agency's determination.

### specified-excluded-individual-is-a-mandatory-exception

- Rule: A State must deem an applicable individual to have demonstrated community engagement for a month if, for
  part or all of that month, the individual was a specified excluded individual as § 435.554 defines it.
- Citation: 42 CFR 435.553(a)(4); 91 FR 33471
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3624 "(a) For part or all of that month, the individual was:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3628 "(4) A specified excluded individual as defined at"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:596 "was a specified excluded individual (as defined in paragraph (9)(A)(ii)); or"
- Tier: regulation
- State election: no
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person whose exclusion ended partway through the period reviewed, told
  only their status today counts, may gather proof for months the State must deem met, and a person told an
  exclusion that ended still excludes them may not meet the requirement in the months after it. The categories are
  in specified-excluded-individual-meets-one-category, and the rows of the topic on who the requirement applies to
  carry each one. The paragraph reaches a person who is an applicable individual now and was a specified excluded
  individual in a month reviewed, as mandatory-exception-covers-a-reviewed-month-after-an-exclusion-ends says; a
  person who is a specified excluded individual now is not deemed compliant, as
  specified-excluded-individuals-are-not-deemed-compliant says. Whether a person was a specified excluded
  individual for part of a month is the agency's determination.

### inmate-in-the-3-months-before-the-month-is-a-mandatory-exception

- Rule: A State must deem an applicable individual to have demonstrated community engagement for a month if, at any
  point during the 3-month period ending on the first day of that month, the individual was an inmate of a public
  institution.
- Citation: 42 CFR 435.553(b); 91 FR 33471
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3629 "(b) At any point during the 3-month period ending on the first day of that month, the individual was an inmate of a public institution."
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:606 "at any point during the 3-month period ending on the first day of such month, the individual was an inmate of a public institution"
- Tier: regulation
- State election: no
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person released from jail, told the exception covers only the months
  they were held, may gather proof for months the State must deem met, and a person released longer ago, told any
  past incarceration counts, may not meet the requirement. what-matters-most.md section 12 lists the error "Citing
  the post-release exception as § 435.553(a)(5)"; the correction is that it is § 435.553(b). Unlike paragraph (a),
  this paragraph looks at the 3 months before the month, not the month itself. Who is an inmate of a public
  institution is in inmate-of-a-public-institution-defined and public-institution-defined, and the preamble's
  worked example in post-release-exception-counts-from-when-incarceration-ended. While a person is an inmate, they
  are a specified excluded individual under inmate-of-public-institution-excluded. The preamble says States must
  establish connections with other State or local agencies that provide reliable information on a person's status
  as an inmate in those 3 months (docs/domain/cms-2454-ifc/2026-11094.xml:1996, 91 FR 33409). Whether a person was
  an inmate of a public institution, and in which months, is the agency's determination.

### mandatory-group-receiving-cash-assistance

- Rule: Section 1902(a)(10)(A)(i)(I) of the Act, which 42 CFR 435.553(a)(3) brings in, describes all individuals who
  are receiving aid or assistance under any plan of the State approved under title I, X, XIV or XVI, or part A or
  part E of title IV, of the Act (subchapters in the Code), including individuals eligible under title XIX by reason
  of section 602(a)(37), 606(h) or 673(b) of title 42, or considered by the State to be receiving such aid as
  authorized under section 682(e)(6) of title 42.
- Citation: SSA 1902(a)(10)(A)(i)(I); 42 U.S.C. 1396a(a)(10)(A)(i)(I)
- Source: docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:43 "(i) all individuals"
- Source: docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:44 "who are receiving aid or assistance under any plan of the State approved under subchapter I, X, XIV, or XVI, or part A or part E of subchapter IV"
- Source: docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:44 "or considered by the State to be receiving such aid as authorized under section 682(e)(6)"
- Tier: statute
- State election: yes; the state chooses whether, under section 1931(b)(2) of the Act, to lower its income
  standards for part A of title IV, but not below those of its plan under that part on May 1, 1988, whether to
  increase its income or resource standards over a period beginning after July 16, 1996 by no more than the rise in
  the Consumer Price Index for all urban consumers over that period, and whether to use income and resource
  methodologies less restrictive than its plan's as of July 16, 1996; where it has not chosen, the income and
  resource standards and methodologies, and the eligibility requirements, of its part A plan as in effect as of
  July 16, 1996 apply
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: final rule: a change to 42 CFR 435.553(a)(3); CMS guidance
- Note: Could go either way, so dangerous: a person receiving aid under one of these plans for part of a month,
  told only a full month counts, may gather proof for a month the State must deem met, and a person receiving cash
  assistance under a State program under part A of title IV today, told that alone places them in this subclause,
  may not meet the requirement. Under section 1931(a) of the Act, 42 U.S.C. 1396u-1(a), a reference in title XIX to
  a provision of part A of title IV, or a State plan under it, is a reference to that provision or plan as in
  effect as of July 16, 1996 (docs/domain/sources/govinfo/42-usc-1396u-1-2024-edition-2026-11-14.html:18 "shall be
  considered a reference to such a provision or plan as in effect as of July 16, 1996"); under section
  1931(b)(1)(A), an individual is treated as receiving aid or assistance under a State plan approved under part A
  "only if the individual meets" that plan's income and resource standards and its eligibility requirements under
  sections 606(a) to (c) and 607(a) of title 42, as in effect as of July 16, 1996 (:22 to :26), and under
  (b)(1)(B) the plan's income and resource methodologies as of that date are used (:27). Section 1931(b)(2) gives
  the State the options its State election names (:28 to :32), and section 1931(g) applies the section
  notwithstanding any other provision of the chapter (:57). Whether a person meets those standards is a fact the
  State holds from its eligibility determination, as the preamble says, so under decision record 0015 section
  1931(a) and (b) are stored and cited here and have no rows. Part E of title IV is foster care and adoption
  assistance (an inference from the Act's structure; no stored source on this line names it). Titles I, X, XIV and
  XVI and part E of title IV are cited by title and not stored: whether a person receives aid under a plan of the
  State approved under them is a fact the State holds from its own records, so under decision record 0015 they have
  no rows, and the preamble says a State would generally have this information from its eligibility determination
  (docs/domain/cms-2454-ifc/2026-11094.xml:1996, 91 FR 33409). Footnote 1, on sections 602(a)(37), 606(h) and
  682(e)(6), says "See References in Text note below" (:3283). Those notes say that section 602 was repealed and a
  new section 602 enacted that "no longer contains subsec. (a)(37)", that section 606 was repealed and a new section
  606 enacted that "no longer contains a subsec. (h)", and that section 682 was repealed by Public Law 104-193 in
  1996 (:1075 to :1077), so the subclause's references to sections 602(a)(37), 606(h) and 682(e)(6) name provisions
  that no longer exist. The statute is
  quoted from govinfo's United States Code, 2024 Edition, current through 2025-01-06 (line 9); its manifest entry
  records that a search of Public Law 119-21 for these subclauses found no amendment, a search for strings and not
  a reading of the law. Whether a person was described in this subclause for part of a month is the agency's
  determination.

### mandatory-group-receiving-ssi-or-qualified-severely-impaired

- Rule: Section 1902(a)(10)(A)(i)(II) of the Act, which 42 CFR 435.553(a)(3) brings in, describes all individuals
  (aa) with respect to whom supplemental security income benefits are being paid under title XVI, or were being paid
  as of the date of the enactment of section 211(a) of the Personal Responsibility and Work Opportunity
  Reconciliation Act of 1996 and would continue to be paid but for the enactment of that section; (bb) who are
  qualified severely impaired individuals, as section 1905(q) of the Act (42 U.S.C. 1396d(q)) defines them; or (cc)
  who are under 21 years of age and with respect to whom supplemental security income benefits would be paid under
  title XVI if subparagraphs (A) and (B) of 42 U.S.C. 1382(c)(7) were applied without regard to the phrase "the
  first day of the month following".
- Citation: SSA 1902(a)(10)(A)(i)(II); 42 U.S.C. 1396a(a)(10)(A)(i)(II)
- Source: docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:43 "(i) all individuals"
- Source: docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:45 "with respect to whom supplemental security income benefits are being paid under subchapter XVI"
- Source: docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:45 "and would continue to be paid but for the enactment of that section), (bb) who are qualified severely impaired individuals (as defined in section 1396d(q) of this title), or (cc) who are under 21 years of age"
- Tier: statute
- State election: no
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: final rule: a change to 42 CFR 435.553(a)(3); CMS guidance
- Note: Could go either way, so dangerous: a person paid SSI for part of a month, told only a full month counts, may
  gather proof for a month the State must deem met, and a person who applied for SSI and is not paid it, told an
  application is enough, may not meet the requirement. Payment of supplemental security income and a person's
  status under 42 U.S.C. 1396d(q) and 1382(c)(7) are facts the State holds, so under decision record 0015 those
  provisions are stored and cited here and have no rows; the preamble says a State would generally have this
  information from its eligibility determination (docs/domain/cms-2454-ifc/2026-11094.xml:1996, 91 FR 33409).
  Section 1905(q) defines a qualified severely impaired individual as one under age 65 who, for the month before the
  first month the subsection applies to them, received a payment it names and was eligible for medical assistance
  under the State plan, and for whom the Commissioner of Social Security makes the determinations of its paragraph
  (2) (docs/domain/sources/govinfo/42-usc-1396d-2024-edition-2026-11-14.html:198 "means an individual under age
  65", :199 to :201 and :203 "with respect to whom the Commissioner of Social Security determines that"). The
  payments it names include a supplementary payment under 42 U.S.C. 1382e or section 212 of Public Law 93-66
  (:200), which are not stored, so this row does not say whether making one is a choice the State makes; whether a
  person received one is a fact the State holds. Section 1611(c)(7), 42 U.S.C. 1382(c)(7), makes an application
  for supplemental security income effective on the later of the first day of the month following the date it is
  filed or the first day of the month following the date the person becomes eligible
  (docs/domain/sources/govinfo/42-usc-1382-2024-edition-2026-11-14.html:48 to :50), so (cc) reaches a person under
  21 for whom those benefits would be paid from the month of filing or of becoming eligible (an inference from the
  phrase the subclause sets aside).
  Section 211(a) of the Personal
  Responsibility and Work Opportunity Reconciliation Act of 1996 is Public Law 104-193 (:45), not stored. The
  statute is quoted from govinfo's United States Code, 2024 Edition, current through 2025-01-06 (line 9). Whether a
  person was described in this subclause for part of a month is the agency's determination.

### mandatory-group-qualified-pregnant-women-or-children

- Rule: Section 1902(a)(10)(A)(i)(III) of the Act, which 42 CFR 435.553(a)(3) brings in, describes all individuals
  who are qualified pregnant women or children as section 1905(n) of the Act (42 U.S.C. 1396d(n)) defines them.
- Citation: SSA 1902(a)(10)(A)(i)(III); 42 U.S.C. 1396a(a)(10)(A)(i)(III)
- Source: docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:43 "(i) all individuals"
- Source: docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:46 "(III) who are qualified pregnant women or children as defined in section 1396d(n) of this title,"
- Tier: statute
- State election: yes; the state chooses the income and resource requirements of its State plan under part A of
  title IV, which section 1905(n) applies and which under section 1931 of the Act are those of that plan as in
  effect as of July 16, 1996 with the changes section 1931(b)(2) lets the State make, and it chooses whether to
  designate a birth date earlier than September 30, 1983 for the children of section 1905(n)(2); where it has not
  chosen, the requirements of its part A plan as in effect as of July 16, 1996 apply, and the children are those
  born after September 30, 1983
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: final rule: a change to 42 CFR 435.553(a)(3); CMS guidance
- Note: Could go either way, so dangerous: a person who was pregnant for part of a month, told only a full month
  counts, may gather proof for a month the State must deem met, and a person told any pregnancy in the past counts
  may not meet the requirement. A person who is pregnant is also a specified excluded individual under
  pregnant-or-postpartum-excluded. Section 1905(n), 42 U.S.C. 1396d(n), defines a qualified pregnant woman as one
  who would be eligible for aid to families with dependent children under part A of title IV if her child had been
  born and was living with her, the pregnancy medically verified, or who is a member of a family that would be
  eligible for aid under the State plan under that part pursuant to section 607, or who otherwise meets the income
  and resources requirements of a State plan under that part
  (docs/domain/sources/govinfo/42-usc-1396d-2024-edition-2026-11-14.html:140 to :143); and a qualified child as one
  "who has not attained the age of 19, who was born after September 30, 1983 (or such earlier date as the State may
  designate), and who meets the income and resources requirements of the State plan under part A" (:145). Under
  section 1931(a) of the Act, those references to part A and its State plan are to the plan as in effect as of July
  16, 1996 (docs/domain/sources/govinfo/42-usc-1396u-1-2024-edition-2026-11-14.html:18), as
  mandatory-group-receiving-cash-assistance sets out. Section 1931(a) begins "Subject to the succeeding provisions
  of this section" (:18), and section 1931(b)(2) gives its options "For purposes of applying this section, a State"
  (:29); that those options reach the part A requirements section 1905(n) applies, as this row's State election
  says, is an inference from those two phrases. A child under 19 is also reached by
  under-19-for-part-of-the-month-is-a-mandatory-exception. Whether a person is a qualified pregnant woman or child
  is a fact the State holds from its eligibility determination, as the preamble says
  (docs/domain/cms-2454-ifc/2026-11094.xml:1996, 91 FR 33409), so under decision record 0015 the definition is
  stored and cited here and has no row. The statute is quoted from govinfo's United States Code, 2024 Edition,
  current through 2025-01-06 (line 9). Whether a person was described in this subclause for part of a month is the
  agency's determination.

### mandatory-group-described-in-subsection-l1a-or-b

- Rule: Section 1902(a)(10)(A)(i)(IV) of the Act, which 42 CFR 435.553(a)(3) brings in, describes all individuals
  who are described in subparagraph (A) or (B) of section 1902(l)(1), women during pregnancy and during the 60-day
  period beginning on the last day of the pregnancy, and infants under one year of age, who are not described in any
  of subclauses (I) through (III) of section 1902(a)(10)(A)(i), and whose family income does not exceed the minimum
  income level the State is required to establish under section 1902(l)(2)(A) for such a family. On or after April 1,
  1990, under section 1902(l)(2)(A)(ii)(II), that level is 133 percent of the poverty line, or, if greater, the
  percentage of clause (iv), which applies to a State that, as of December 19, 1989, had established a percentage
  greater than 133 percent, or had enacted legislation authorizing, or appropriating funds, to provide for one.
- Citation: SSA 1902(a)(10)(A)(i)(IV); 42 U.S.C. 1396a(a)(10)(A)(i)(IV)
- Source: docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:43 "(i) all individuals"
- Source: docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:47 "(IV) who are described in subparagraph (A) or (B) of subsection (l)(1) and whose family income does not exceed the minimum income level the State is required to establish under subsection (l)(2)(A) for such a family;"
- Source: docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:563 "(A) women during pregnancy (and during the 60-day period beginning on the last day of the pregnancy),"
- Source: docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:564 "(B) infants under one year of age,"
- Source: docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:568 "who are not described in any of subclauses (I) through (III) of subsection (a)(10)(A)(i)"
- Source: docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:572 "(II) April 1, 1990, 133 percent, or, if greater, the percentage provided under clause (iv)."
- Source: docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:579 "(iv) In the case of a State which, as of December 19, 1989, has established under clause (i), or has enacted legislation authorizing, or appropriating funds, to provide for, a percentage (of the income official poverty line) that is greater than 133 percent, the percentage provided under clause (ii) for medical assistance on or after April 1, 1990, shall not be less than"
- Tier: statute
- State election: yes; the state chooses whether, as of December 19, 1989, to establish, or to enact legislation
  authorizing or appropriating funds for, a percentage of the poverty line greater than 133 percent, which under
  section 1902(l)(2)(A)(iv) makes the minimum income level not less than that percentage; where it has not chosen,
  the minimum income level on or after April 1, 1990 is 133 percent
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: final rule: a change to 42 CFR 435.553(a)(3); CMS guidance
- Note: Could go either way, so dangerous: a person in the 60 days after a pregnancy ended, told the group ends with
  the pregnancy, may gather proof for a month the State must deem met, and a person whose family income is above
  the level, told the group reaches every pregnant woman, may not meet the requirement. The subclause's level is the
  minimum the State is required to establish under section 1902(l)(2)(A). Under clause (i) the State establishes a
  level not less than the percentage of clause (ii) and not more than 185 percent of the poverty line (:569); under
  clause (ii)(II) that percentage, on or after April 1, 1990, is 133 percent, or, if greater, the percentage of
  clause (iv) (:572); and under clause (iv), for a State that as of December 19, 1989 had established a percentage
  greater than 133 percent, or enacted legislation authorizing or appropriating funds for one, the percentage is not
  less than the one its State plan amendment specified as of that date or, if none, the one its legislation or
  appropriations set (:579 to :581). Family income and the level are facts the State holds, so under decision
  record 0015 subsection (l)(2)(A) is cited here and has no row. The postpartum exclusion is
  pregnant-or-postpartum-excluded, which follows section 1902(e)(5) and (16) and runs longer. The statute is quoted
  from govinfo's United States Code, 2024 Edition, current through 2025-01-06 (line 9). Whether a person was
  described in this subclause for part of a month is the agency's determination.

### mandatory-group-qualified-family-members

- Rule: Section 1902(a)(10)(A)(i)(V) of the Act, which 42 CFR 435.553(a)(3) brings in, describes all individuals who
  are qualified family members as section 1905(m)(1) of the Act (42 U.S.C. 1396d(m)(1)) defines them. Under section
  1905(m)(2), no individual is a qualified family member for any period after September 30, 1998.
- Citation: SSA 1902(a)(10)(A)(i)(V); 42 U.S.C. 1396a(a)(10)(A)(i)(V)
- Source: docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:43 "(i) all individuals"
- Source: docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html:48 "(V) who are qualified family members as defined in section 1396d(m)(1) of this title,"
- Source: docs/domain/sources/govinfo/42-usc-1396d-2024-edition-2026-11-14.html:137 "(2) No individual shall be a qualified family member for any period after September 30, 1998."
- Tier: statute
- State election: no
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: final rule: a change to 42 CFR 435.553(a)(3); CMS guidance
- Note: Dangerous: a person told they are a qualified family member, or that any family member counts, may not meet
  the requirement. Under section 1905(m)(2) no individual is one for any period after September 30, 1998, so the
  error in the other direction, a qualified family member told they are not one, cannot arise in a month the
  requirement reaches, and this subclause describes nobody in those months. Section 1905(m)(1) defines a qualified
  family member as an individual, other than a qualified pregnant woman or child, who is a member of a family that
  would be receiving aid under the State plan under part A of title IV pursuant to section 607 if the State had not
  exercised the option under section 607(b)(2)(B)(i)
  (docs/domain/sources/govinfo/42-usc-1396d-2024-edition-2026-11-14.html:136); that option turned on a choice the
  State made, but after September 30, 1998 the choice changes nothing, so State election is no. Under decision
  record 0015 the definition is stored and cited here and has no row of its own. The statute is quoted from
  govinfo's United States Code, 2024 Edition, current through 2025-01-06 (line 9). Whether a person was described in
  this subclause for part of a month is the agency's determination.

### inmate-of-a-public-institution-defined

- Rule: 42 CFR 435.1010 gives its definitions for purposes of FFP. Under it, an inmate of a public institution means
  a person who is living in a public institution. An individual is not considered an inmate if they are in a public
  educational or vocational training institution for purposes of securing education or vocational training, or if
  they are in a public institution for a temporary period pending other arrangements appropriate to their needs.
- Citation: 42 CFR 435.1010, definition of inmate of a public institution; eCFR 2026-11-10
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:4 "For purposes of FFP, the following definitions apply:"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:8 "means a person who is living in a public institution. An individual is not considered an inmate if"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:9 "He is in a public educational or vocational training institution for purposes of securing education or vocational training; or"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:10 "He is in a public institution for a temporary period pending other arrangements appropriate to his needs."
- Tier: regulation
- State election: no
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.553(b) or 435.554(c)(9)
- Note: Could go either way, so dangerous: a person held in a public institution only until other arrangements are
  made, told they were an inmate, may count on the months after it and not meet the requirement, and a person
  released from a jail, told a short stay does not count, may gather proof for months the State must deem met. The
  section gives its definitions for purposes of FFP (:4), and the community engagement rules bring this one in by
  cross-reference. § 435.554(c)(9) brings the definition in by "as defined at" § 435.1010
  (docs/domain/cms-2454-ifc/2026-11094.xml:3691); § 435.553(b) names an inmate of a public institution without
  citing it, and the preamble's footnote 43, on its discussion of § 435.553(b), gives incarcerated the meaning of
  inmate of a public institution as § 435.1010 defines it (:724, 91 FR 33364), so the definition's reach into
  § 435.553(b) rests on the preamble. What a public institution is, is in public-institution-defined. The
  preamble's reading, that it considers a person an inmate if they are in custody and held involuntarily through
  operation of law enforcement, is in inmate-means-held-involuntarily-in-custody; the section's own test is living
  in a public institution. The source note on line 57 ends "Redesignated at 71 FR 39225, July 12, 2006". Whether a
  person was an inmate of a public institution is the agency's determination.

### public-institution-defined

- Rule: 42 CFR 435.1010 gives its definitions for purposes of FFP. Under it, a public institution means an
  institution that is the responsibility of a governmental unit or over which a governmental unit exercises
  administrative control. It does not include a medical institution as § 435.1010 defines it; an intermediate care
  facility as §§ 440.140 and 440.150 define it; a publicly operated community residence that serves no more than 16
  residents, as § 435.1010 defines it; or a child-care institution as § 435.1010 defines it, with respect to both
  children for whom foster care maintenance payments are made under title IV-E of the Act and children receiving
  AFDC foster care under title IV-A of the Act.
- Citation: 42 CFR 435.1010, definition of public institution; eCFR 2026-11-10
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:4 "For purposes of FFP, the following definitions apply:"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:40 "means an institution that is the responsibility of a governmental unit or over which a governmental unit exercises administrative control."
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:41 "(a) A medical institution as defined in this section;"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:42 "(b) An intermediate care facility as defined in"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:43 "(c) A publicly operated community residence that serves no more than 16 residents, as defined in this section; or"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:44 "(d) A child-care institution as defined in this section with respect to"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:45 "(1) Children for whom foster care maintenance payments are made under title IV-E of the Act; and"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:46 "foster care under title IV-A of the Act."
- Tier: regulation
- State election: no
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.553(b) or 435.554(c)(9)
- Note: Could go either way, so dangerous: a person who lived in a public medical institution, such as a state
  hospital, told it was a public institution, may count on the months after it and not meet the requirement, and a
  person released from a county jail, told only state or federal prisons count, may gather proof for months the
  State must deem met. The section gives its definitions for purposes of FFP (:4), and binds every part of this one
  to its definition of institution, in institution-defined. The community engagement rules bring this definition in
  through inmate of a public institution, a person living in a public institution (:8), which § 435.554(c)(9) brings
  in by "as defined at" § 435.1010 (docs/domain/cms-2454-ifc/2026-11094.xml:3691) and the preamble's footnote 43
  brings into § 435.553(b) (:724), as inmate-of-a-public-institution-defined sets out. The
  definitions the exclusions name are in medical-institution-defined, child-care-institution-defined,
  publicly-operated-community-residence-defined and publicly-operated-community-residence-excludes-listed-facilities;
  the community residence's cross-reference to 20 CFR 416.231(b)(6)(i), a section eCFR holds no version of, is an
  open question. For the intermediate care facility, § 440.150 defines ICF/IID services:
  docs/domain/sources/ecfr/2026-11-12/42-cfr-440.150.xml:4 "means those items and services furnished in an
  intermediate care facility for Individuals with Intellectual Disabilities if the following conditions are met",
  with five conditions (:5 to :9) and a distinct part of another facility (:10 to :15); its rows are increment
  2.3b's, from that copy. § 440.140 defines services only "for individuals age 65 or older in institutions for
  mental diseases" (docs/domain/sources/ecfr/2026-11-12/42-cfr-440.140.xml:3), and no paragraph of it defines
  intermediate care facility services (:4 to :7). An applicable individual is under 65
  (docs/domain/sources/ecfr/2026-10-21/42-cfr-435.119.xml:6; docs/domain/cms-2454-ifc/2026-11094.xml:3512), and so
  was under 65 throughout the 3 months before the month (an inference), so § 440.140 cannot change whether
  § 435.553(b) reaches them, and under decision record 0015's first exception it has no row. The preamble says public
  institutions do not
  include educational or vocational training institutions, child care institutions, or medical institutions,
  institutions for mental diseases among them (docs/domain/cms-2454-ifc/2026-11094.xml:1270, 91 FR 33378), as
  inmate-means-held-involuntarily-in-custody gives it. The two differ: the section leaves a child-care institution
  out only with respect to the two groups of children, names no educational or vocational training institution
  among its exclusions, where :9 instead says a person in one for education or training is not an inmate, and
  names intermediate care facilities and community residences, which the preamble does not. Which governs is the
  open question on which places are not public institutions. Whether a place is a public institution, and whether
  a person lived in one, is the agency's determination.

### institution-defined

- Rule: 42 CFR 435.1010 gives its definitions for purposes of FFP. Under it, an institution means an establishment
  that furnishes, in single or multiple facilities, food, shelter, and some treatment or services to four or more
  persons unrelated to the proprietor.
- Citation: 42 CFR 435.1010, definition of institution; eCFR 2026-11-10
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:4 "For purposes of FFP, the following definitions apply:"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:14 "means an establishment that furnishes (in single or multiple facilities) food, shelter, and some treatment or services to four or more persons unrelated to the proprietor."
- Tier: regulation
- State election: no
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.553(b) or 435.554(c)(9)
- Note: Could go either way, so dangerous: a person who lived in a governmental home with two others, told it was a
  public institution, may count on the months after it and not meet the requirement, and a person released from a
  county jail, told only a place that treats its residents is an institution, may gather proof for months the State
  must deem met. The section gives its definitions for purposes of FFP (:4). Public institution (:40) and medical
  institution (:20) each begin "means an institution", so this definition's conditions bind both, in
  public-institution-defined and medical-institution-defined. The community engagement rules bring it in through
  public institution, and so through inmate of a public institution, which § 435.554(c)(9) brings in by "as defined
  at" § 435.1010 (docs/domain/cms-2454-ifc/2026-11094.xml:3691) and the preamble's footnote 43 brings into
  § 435.553(b) (:724), as inmate-of-a-public-institution-defined sets out. The four persons must all be
  unrelated to the proprietor. Whether a place is an institution is the agency's determination.

### medical-institution-defined

- Rule: 42 CFR 435.1010 gives its definitions for purposes of FFP. Under it, a medical institution means an
  institution that is organized to provide medical care, including nursing and convalescent care; has the necessary
  professional personnel, equipment, and facilities to manage the medical, nursing, and other health needs of
  patients on a continuing basis in accordance with accepted standards; is authorized under State law to provide
  medical care; and is staffed by professional personnel who are responsible to the institution for professional
  medical and nursing services. The services must include adequate and continual medical care and supervision by a
  physician; registered nurse or licensed practical nurse supervision and services and nurses' aid services,
  sufficient to meet nursing care needs; and a physician's guidance on the professional aspects of operating the
  institution. A public institution does not include one.
- Citation: 42 CFR 435.1010, definition of medical institution; eCFR 2026-11-10
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:4 "For purposes of FFP, the following definitions apply:"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:20 "means an institution that"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:21 "(a) Is organized to provide medical care, including nursing and convalescent care;"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:22 "Has the necessary professional personnel, equipment, and facilities to manage the medical, nursing, and other health needs of patients on a continuing basis in accordance with accepted standards;"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:23 "(c) Is authorized under State law to provide medical care; and"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:24 "Is staffed by professional personnel who are responsible to the institution for professional medical and nursing services. The services must include adequate and continual medical care and supervision by a physician;"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:41 "(a) A medical institution as defined in this section;"
- Tier: regulation
- State election: yes; the state chooses which institutions its law authorizes to provide medical care; where it has
  not chosen, an institution State law does not authorize to provide medical care is not a medical institution
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.553(b) or 435.554(c)(9)
- Note: Could go either way, so dangerous: a person who lived in a public hospital, told it was a public
  institution, may count on the months after it and not meet the requirement, and a person released from a public
  facility that gives some medical care and does not meet all four conditions, told it was a medical institution,
  may gather proof for months the State must deem met. The four conditions are joined by "and" (:23), so an
  institution meets all of them, and the definition's opening, "an institution", binds it to institution-defined.
  The section gives its definitions for purposes of FFP (:4), and the community engagement rules bring this one in
  through public institution's exclusion of it (:41), and so through inmate of a public institution, which
  § 435.554(c)(9) brings in by "as defined at" § 435.1010 (docs/domain/cms-2454-ifc/2026-11094.xml:3691) and the
  preamble's footnote 43 brings into § 435.553(b) (:724), as inmate-of-a-public-institution-defined sets out.
  The preamble names institutions for mental diseases among medical institutions
  (docs/domain/cms-2454-ifc/2026-11094.xml:1270, 91 FR 33378) and § 435.1010 does not say whether one is; that is in
  the open question on which places are not public institutions. Whether a place is a medical institution is the
  agency's determination.

### child-care-institution-defined

- Rule: 42 CFR 435.1010 gives its definitions for purposes of FFP. Under it, a child-care institution means a
  nonprofit private child-care institution, or a public child-care institution that accommodates no more than
  twenty-five children, which is licensed by the State in which it is situated, or has been approved by the agency
  of the State responsible for licensing or approval of institutions of this type as meeting the standards
  established for licensing. The term does not include detention facilities, forestry camps, training schools or any
  other facility operated primarily for the detention of children who are determined to be delinquent. A public
  institution does not include a child-care institution with respect to both children for whom foster care
  maintenance payments are made under title IV-E of the Act and children receiving AFDC foster care under title IV-A
  of the Act.
- Citation: 42 CFR 435.1010, definition of child-care institution; eCFR 2026-11-10
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:4 "For purposes of FFP, the following definitions apply:"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:6 "means a nonprofit private child-care institution, or a public child-care institution that accommodates no more than twenty-five children, which is licensed by the State in which it is situated"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:6 "or has been approved by the agency of the State responsible for licensing or approval of institutions of this type, as meeting the standards established for licensing."
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:6 "The term does not include detention facilities, forestry camps, training schools or any other facility operated primarily for the detention of children who are determined to be delinquent."
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:44 "(d) A child-care institution as defined in this section with respect to"
- Tier: regulation
- State election: yes; the state chooses which child-care institutions it licenses, or approves as meeting its
  standards for licensing; where it has not chosen, an institution the State has neither licensed nor approved is
  not a child-care institution
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.553(b) or 435.554(c)(9)
- Note: Could go either way, so dangerous: a person who lived in a licensed public child-care institution while
  foster care maintenance payments were made for them under title IV-E, told it was a public institution, may count
  on the months after it and not meet the requirement, and a person released from a juvenile detention facility,
  told it was a child-care institution, may gather proof for months the State must deem met. The section gives its
  definitions for purposes of FFP (:4), and the community engagement rules bring this one in through public
  institution's exclusion of it (:44), and so through inmate of a public institution, which § 435.554(c)(9) brings
  in by "as defined at" § 435.1010 (docs/domain/cms-2454-ifc/2026-11094.xml:3691) and the preamble's footnote 43
  brings into § 435.553(b) (:724), as inmate-of-a-public-institution-defined sets out. The section leaves the
  institution out of public institution only with respect to the two groups of children
  (docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:44 to :46); for anyone else, a public child-care
  institution is a public institution if it meets public-institution-defined. Section
  435.553(b) looks at the 3 months before a month in which a person is an applicable individual, who is age 19 or
  older (docs/domain/sources/ecfr/2026-10-21/42-cfr-435.119.xml:6), and no stored source says whether foster care
  maintenance payments under title IV-E are made for a person who is 18 or older, so no source rules out that the
  exclusion reaches those 3 months, and under decision record 0015 this row is written rather than left out. A
  person who was in foster care at 18 and enrolled in Medicaid while in it may instead be a specified excluded
  individual under former-foster-care-child-excluded, with the criteria in
  former-foster-care-criteria-apply-whatever-the-age-18-date. "AFDC" is the section's word; no stored source says
  whether any child receives AFDC foster care under title IV-A today. Whether a place is a child-care institution,
  and whether payments were made for a person, is the agency's determination.

### publicly-operated-community-residence-defined

- Rule: 42 CFR 435.1010 gives its definitions for purposes of FFP. Under it, a publicly operated community residence
  that serves no more than 16 residents is defined in 20 CFR 416.231(b)(6)(i), and the section repeats a summary of
  that definition for the information of readers: in general, a publicly operated community residence is publicly
  operated as 20 CFR 416.231(b)(2) defines it; is designed or has been changed to serve no more than 16 residents
  and is serving no more than 16; and provides some services beyond food and shelter, such as social services, help
  with personal living activities, or training in socialization and life skills, and occasional medical or remedial
  care, as 45 CFR 228.1 defines it, may also be provided. A public institution does not include one.
- Citation: 42 CFR 435.1010, definition of publicly operated community residence that serves no more than 16
  residents, paragraph (a); eCFR 2026-11-10
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:4 "For purposes of FFP, the following definitions apply:"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:47 "is defined in 20 CFR 416.231(b)(6)(i). A summary of that definition is repeated here for the information of readers."
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:48 "(a) In general, a publicly operated community residence means"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:49 "(1) It is publicly operated as defined in 20 CFR 416.231(b)(2)."
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:50 "(2) It is designed or has been changed to serve no more than 16 residents and it is serving no more than 16; and"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:51 "(3) It provides some services beyond food and shelter such as social services, help with personal living activities, or training in socialization and life skills. Occasional medical or remedial care may also be provided as defined in 45 CFR 228.1; and"
- Source: docs/domain/sources/ecfr/2026-11-12/20-cfr-416.231-versions.json:1 "416.231"
- Tier: regulation
- State election: no
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.553(b) or 435.554(c)(9)
- Note: Could go either way, so dangerous: a person who lived in a county-run group home serving 12 residents, told
  it was a public institution, may count on the months after it and not meet the requirement, and a person released
  from a larger public facility, told it was a community residence, may gather proof for months the State must deem
  met. The section gives its definitions for purposes of FFP (:4), and the community engagement rules bring this one
  in through public institution's exclusion of it (:43), and so through inmate of a public institution, which
  § 435.554(c)(9) brings in by "as defined at" § 435.1010 (docs/domain/cms-2454-ifc/2026-11094.xml:3691) and the
  preamble's footnote 43 brings into § 435.553(b) (:724), as inmate-of-a-public-institution-defined sets out. The
  section's own words say the summary is repeated for the information of readers
  (docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:47), so the definition
  it gives force to is that of 20 CFR 416.231(b)(6)(i), and (a)(1) names 20 CFR 416.231(b)(2). eCFR's versioner
  lists no version of 20 CFR 416.231 (docs/domain/sources/ecfr/2026-11-12/20-cfr-416.231-versions.json, line 1, an
  empty content_versions), and its manifest entry records that the govinfo annual editions probed, from 1997 to
  2016, served no such section, so both cross-references point to no section eCFR holds today. That is the open question
  on what defines
  the community residence. The SSI rules give a definition of their own at 20 CFR 416.211(c)
  (docs/domain/sources/ecfr/2026-11-12/20-cfr-416.211.xml:10 to :24) and say at 20 CFR 416.201 that a public
  institution does not include such a residence (docs/domain/sources/ecfr/2026-11-12/20-cfr-416.201.xml:11); no
  stored source says 416.211(c) took the place of 416.231(b)(6)(i). 45 CFR 228.1 is named only for care that "may
  also be provided" (:51), so it cannot change whether a residence meets (a)(3), and under decision record 0015's
  first exception it is not stored and has no row. The facilities that are never such a residence are in
  publicly-operated-community-residence-excludes-listed-facilities. Whether a place is a publicly operated community
  residence is the agency's determination.

### publicly-operated-community-residence-excludes-listed-facilities

- Rule: 42 CFR 435.1010 gives its definitions for purposes of FFP. Under the summary in it, a publicly operated
  community residence does not include the following facilities, even though they accommodate 16 or fewer
  residents: residential facilities located on the grounds of, or immediately adjacent to, any large institution or
  multiple purpose complex; educational or vocational training institutions that primarily provide an approved,
  accredited, or recognized program to individuals residing there; correctional or holding facilities for
  individuals who are prisoners, have been arrested or detained pending disposition of charges, or are held under
  court order as material witnesses or juveniles; and hospitals, nursing facilities, and intermediate care
  facilities for individuals with intellectual disabilities.
- Citation: 42 CFR 435.1010, definition of publicly operated community residence that serves no more than 16
  residents, paragraph (b); eCFR 2026-11-10
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:4 "For purposes of FFP, the following definitions apply:"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:52 "(b) A publicly operated community residence does not include the following facilities, even though they accommodate 16 or fewer residents:"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:53 "Residential facilities located on the grounds of, or immediately adjacent to, any large institution or multiple purpose complex."
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:54 "Educational or vocational training institutions that primarily provide an approved, accredited, or recognized program to individuals residing there."
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:55 "Correctional or holding facilities for individuals who are prisoners, have been arrested or detained pending disposition of charges, or are held under court order as material witnesses or juveniles."
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:56 "(4) Hospitals, nursing facilities, and intermediate care facilities for individuals with intellectual disabilities."
- Tier: regulation
- State election: no
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.553(b) or 435.554(c)(9)
- Note: Could go either way, so dangerous: a person released from a county jail that holds 16 or fewer, told it was
  a community residence, may gather proof for months the State must deem met, and a person who lived in a small
  public group home away from any large institution, told such homes are never community residences, may count on
  the months after it and not meet the requirement. This paragraph is part of the summary the section repeats for
  the information of readers (:47), so it carries the open question on what defines the community residence, set
  out in publicly-operated-community-residence-defined. The section gives its definitions for purposes of FFP (:4),
  and the community engagement rules bring this paragraph in through the community residence, which public
  institution leaves out (:43), and so through inmate of a public institution, which § 435.554(c)(9) brings in by
  "as defined at" § 435.1010 (docs/domain/cms-2454-ifc/2026-11094.xml:3691) and the preamble's footnote 43 brings
  into § 435.553(b) (:724), as inmate-of-a-public-institution-defined sets out. 20 CFR 416.211(c)(5), the SSI
  rules' own list, uses other words, such as "A jail or other facility"
  (docs/domain/sources/ecfr/2026-11-12/20-cfr-416.211.xml:23). A hospital, a nursing facility or an intermediate
  care facility left out here may still be left out of public institution as a medical institution or an
  intermediate care facility, under public-institution-defined (an inference from the two lists). Whether a place is
  one of these facilities is the agency's determination.

### inmate-held-involuntarily-whatever-the-custody-label

- Rule: CMS letter SHO 16-007, on the exclusion of Medicaid payment for services to inmates, says CMS considers an
  individual of any age to be an inmate if they are in custody and held involuntarily through operation of law
  enforcement authorities in a public institution, other than a child care institution, a publicly operated
  community residence that serves no more than 16 residents, or a public educational or vocational training
  institution for purposes of securing educational or vocational training. It reads child care institutions and
  publicly operated community residences as a separate category, not public institutions for identifying who is an
  inmate. Whatever label is attached to a custody status, an important consideration of whether an individual is an
  inmate is their legal ability to exercise personal freedom.
- Citation: CMS SHO 16-007, Q1, p. 3
- Source: docs/domain/sources/cms/sho-16-007.txt:70 "CMS considers an individual of any age to be an inmate if the individual is in custody and held"
- Source: docs/domain/sources/cms/sho-16-007.txt:71 "involuntarily through operation of law enforcement authorities in a public institution, other than"
- Source: docs/domain/sources/cms/sho-16-007.txt:72 "a child care institution, publicly operated community residence that serves no more than 16"
- Source: docs/domain/sources/cms/sho-16-007.txt:73 "residents, or a public educational or vocational training institution for purposes of securing"
- Source: docs/domain/sources/cms/sho-16-007.txt:67 "we interpret such institutions to be in a separate category and"
- Source: docs/domain/sources/cms/sho-16-007.txt:68 "therefore not included as public institutions for the purposes of identifying who is in an inmate"
- Source: docs/domain/sources/cms/sho-16-007.txt:85 "Regardless of the label"
- Source: docs/domain/sources/cms/sho-16-007.txt:86 "attached to any particular custody status, an important consideration of whether an individual is"
- Source: docs/domain/sources/cms/sho-16-007.txt:87 "is his or her legal ability to exercise personal freedom."
- Tier: agency guidance
- State election: no
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: CMS guidance; final rule
- Note: Could go either way, so dangerous: a person held involuntarily in a public child care institution, told they
  were an inmate, may count on the months after it and not meet the requirement, and a person held in a facility
  whose custody status goes by another name, told only a jail or a prison counts, may gather proof for months the
  State must deem met. The letter, dated April 28, 2016, answers questions on federal financial participation, FFP,
  under the exclusion of Medicaid payment for services to inmates (sho-16-007.txt:57 to :60), and predates the
  community engagement requirement. The preamble's footnote 80 cites it for the reading that an inmate is in
  custody and held involuntarily through operation of law enforcement (docs/domain/cms-2454-ifc/2026-11094.xml:1267
  and :1281, 91 FR 33378), which inmate-means-held-involuntarily-in-custody gives, and the preamble adopts
  § 435.1010's definition for § 435.554(c)(9) (:1276). The letter's list differs from both: it leaves out every child
  care institution, as the preamble does, where § 435.1010 leaves one out only for two groups of children in foster
  care (public-institution-defined); it leaves out a public educational or vocational training institution only for
  a person there to secure education or training, as § 435.1010 does (inmate-of-a-public-institution-defined), where
  the preamble leaves such institutions out whole; and it names neither a medical institution nor an intermediate
  care facility. Which governs is the open question on which places are not public institutions, and whether the
  letter's other readings decide who is an inmate for § 435.554(c)(9) and § 435.553(b) is the open question on its
  reach. Whether a person was an inmate of a public institution is the agency's determination.

### correctional-institutions-include-contracted-and-penal-settings

- Rule: CMS letter SHO 16-007 says a public institution includes a correctional institution. Correctional
  institutions include facilities operated by, or under contract with, the United States, a state, a territory, a
  political subdivision of a state or territory, or an Indian tribe for the confinement or rehabilitation of persons
  charged with or convicted of a criminal offense or other persons held involuntarily in lawful custody through
  operation of law enforcement authorities. They include state or federal prisons, local jails, detention
  facilities, or other penal settings, such as boot camps and wilderness camps. Correctional institutions may
  provide medical and related services, but they are organized for the primary purpose of involuntary confinement,
  so they are never medical institutions.
- Citation: CMS SHO 16-007, Q1, p. 3
- Source: docs/domain/sources/cms/sho-16-007.txt:65 "A public institution includes a correctional"
- Source: docs/domain/sources/cms/sho-16-007.txt:74 "Correctional institutions include facilities operated by, or"
- Source: docs/domain/sources/cms/sho-16-007.txt:75 "under contract with, the United States, a state, a territory, a political subdivision of a state or"
- Source: docs/domain/sources/cms/sho-16-007.txt:76 "territory, or an Indian tribe for the confinement or rehabilitation of persons charged with or"
- Source: docs/domain/sources/cms/sho-16-007.txt:77 "convicted of a criminal offense or other persons held involuntarily in lawful custody through"
- Source: docs/domain/sources/cms/sho-16-007.txt:78 "Correctional institutions include state or federal"
- Source: docs/domain/sources/cms/sho-16-007.txt:79 "prisons, local jails, detention facilities, or other penal settings (e.g., boot camps, wilderness"
- Source: docs/domain/sources/cms/sho-16-007.txt:81 "organized for the primary purpose of involuntary confinement. Thus, correctional institutions"
- Source: docs/domain/sources/cms/sho-16-007.txt:82 "are never considered to be medical institutions"
- Tier: agency guidance
- State election: no
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: CMS guidance; final rule
- Note: Could go either way, so dangerous: a person released from a privately run facility that confines people
  under contract with a county, told it was not a public institution, may gather proof for months the State must
  deem met, and a person who lived in a facility a government contracts with for something other than confinement,
  told every facility under contract counts, may count on the months after it and not meet the requirement. The
  letter is guidance on FFP under the payment exclusion for inmates, which the preamble's footnote 80 cites, as
  inmate-held-involuntarily-whatever-the-custody-label sets out. § 435.1010's public institution is one that is the
  responsibility of a governmental unit or over which a governmental unit exercises administrative control
  (docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:40), and it says nothing of a facility under contract;
  whether one a private entity runs under contract is a public institution for § 435.554(c)(9) and § 435.553(b) is
  the open question on the letter's reach. That a correctional institution is never a medical institution bears on
  public-institution-defined, whose exclusions begin with a medical institution (:41). Whether a place is a
  correctional institution, and whether a person was held in one, is the agency's determination.

### parole-probation-or-pretrial-release-is-not-being-an-inmate

- Rule: CMS letter SHO 16-007 says individuals who are on parole, probation, or have been released to the community
  pending trial, including those under pre-trial supervision, are not considered inmates, and so are not subject to
  the prohibition on providing Medicaid covered services to inmates.
- Citation: CMS SHO 16-007, Q2, p. 4
- Source: docs/domain/sources/cms/sho-16-007.txt:93 "Individuals who are on parole, probation, or have been released to the community"
- Source: docs/domain/sources/cms/sho-16-007.txt:94 "pending trial (including those under pre-trial supervision) are not considered inmates"
- Tier: agency guidance
- State election: no
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: CMS guidance; final rule
- Note: Could go either way, so dangerous: a person on parole after prison, told they are still an inmate, may count
  on an exclusion that does not reach them and not meet the requirement, and a person released on parole, told the
  months after release count only from when parole ends, may gather proof for months the State must deem met. The
  letter is guidance on FFP under the payment exclusion for inmates, which the preamble's footnote 80 cites, as
  inmate-held-involuntarily-whatever-the-custody-label sets out; whether its readings decide who is an inmate for
  § 435.554(c)(9) and § 435.553(b) is the open question on its reach. Read with § 435.553(b), which looks at any
  point in the 3-month period ending on the first day of a month (docs/domain/cms-2454-ifc/2026-11094.xml:3629),
  release on parole or probation, or pending trial, ends the time as an inmate, and the 3 months count from it (an
  inference). The letter also calls people in transitional or supervisory arrangements not inmates
  (sho-16-007.txt:135). When a person's incarceration ended is the agency's determination.

### halfway-house-residents-need-freedom-of-movement-and-association

- Rule: CMS letter SHO 16-007 says FFP is available for covered services for Medicaid-eligible individuals living in
  state or local corrections-related supervised community residential facilities, whether operated by a
  governmental entity or a private entity, unless the individual does not have freedom of movement and association
  while residing there. For FFP to be available, the facility would have to operate so that residents have that
  freedom under three tenets: residents are not precluded from working outside the facility in employment available
  to individuals who are not under justice system supervision; residents can use community resources, such as
  libraries, grocery stores, recreation and education, at will; and residents can seek health care treatment in the
  broader community to the same or similar extent as other Medicaid enrollees in the state. At will is consistent
  with house rules, such as a residence closed or locked during certain hours or residents required to report at
  certain times and sign in and out, and a person's supervisory requirements may restrict travelling to or
  frequenting certain locations. The state Medicaid agency must ensure that the facility meets these requirements.
- Citation: CMS SHO 16-007, Q3, p. 4
- Source: docs/domain/sources/cms/sho-16-007.txt:101 "FFP is available for covered services for Medicaid-eligible individuals living in state or"
- Source: docs/domain/sources/cms/sho-16-007.txt:102 "local corrections-related supervised community residential facilities (whether operated by a"
- Source: docs/domain/sources/cms/sho-16-007.txt:103 "governmental entity or a private entity) unless the individual does not have freedom of"
- Source: docs/domain/sources/cms/sho-16-007.txt:106 "have to operate in such a way as to ensure that individuals living there have freedom of"
- Source: docs/domain/sources/cms/sho-16-007.txt:107 "movement and association according to the following tenets: (1) residents are not precluded"
- Source: docs/domain/sources/cms/sho-16-007.txt:108 "from working outside the facility in employment available to individuals who are not under"
- Source: docs/domain/sources/cms/sho-16-007.txt:109 "justice system supervision; (2) residents can use community resources (libraries, grocery stores,"
- Source: docs/domain/sources/cms/sho-16-007.txt:110 "recreation, education, etc.) at will; and (3) residents can seek health care treatment in the"
- Source: docs/domain/sources/cms/sho-16-007.txt:111 "broader community to the same or similar extent as other Medicaid enrollees in the state."
- Source: docs/domain/sources/cms/sho-16-007.txt:113 "where, for example, the residence may be closed or locked during certain hours or"
- Source: docs/domain/sources/cms/sho-16-007.txt:114 "where residents are required to report during certain times and sign in and out."
- Source: docs/domain/sources/cms/sho-16-007.txt:115 "supervisory requirements may restrict travelling to or frequenting certain locations"
- Source: docs/domain/sources/cms/sho-16-007.txt:118 "residential facility, the state Medicaid agency must ensure that the facility meets the"
- Tier: agency guidance
- State election: no
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: CMS guidance; final rule
- Note: Could go either way, so dangerous: a person who lived in a halfway house where they worked outside and came
  and went under house rules, told they were an inmate there, may count on the months after it and not meet the
  requirement, and a person who lived in one they could not leave, told a halfway house never counts, may gather
  proof for months the State must deem met. The letter answers this under its section on the inmate definition
  (sho-16-007.txt:56) and in terms of FFP, and does not say in this answer whether a resident without that freedom
  is an inmate; reading it as saying who is one is an inference. The letter is guidance on FFP under the payment
  exclusion for inmates, which the preamble's footnote 80 cites, as
  inmate-held-involuntarily-whatever-the-custody-label sets out. § 435.1010 asks whether a person lives in a public
  institution (docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:8 and :40), and names no test of freedom of
  movement; whether the letter's test decides who is an inmate for § 435.554(c)(9) and § 435.553(b) is the open
  question on its reach. Whether a facility met the tenets, and whether a person was an inmate there, is the
  agency's determination.

### residential-reentry-center-residents-receive-no-benefits

- Rule: CMS letter SHO 16-007 says FFP is not available for Medicaid-covered services to individuals residing in
  federal Residential Reentry Centers, because the Department of Justice's Bureau of Prisons retains responsibility
  for payment of their health care services. Residents previously enrolled in their state Medicaid program would
  have benefits suspended while serving a duly adjudicated term of incarceration in a federal facility or a
  Residential Reentry Center. Residents not previously enrolled could apply to their intended release state of
  residency for an eligibility determination while incarcerated, but would not be eligible to receive Medicaid
  benefits until their status changed to home confinement, parole, probation, or full-term release.
- Citation: CMS SHO 16-007, Q4, pp. 4-5
- Source: docs/domain/sources/cms/sho-16-007.txt:122 "The Department of Justice, Bureau of Prisons (BOP) retains responsibility for"
- Source: docs/domain/sources/cms/sho-16-007.txt:123 "payment of health care services rendered to individuals in Residential Re-entry Centers (RRCs)."
- Source: docs/domain/sources/cms/sho-16-007.txt:124 "RRC residents previously enrolled in their state Medicaid program would have benefits"
- Source: docs/domain/sources/cms/sho-16-007.txt:125 "suspended while serving a duly adjudicated term of incarceration in a federal facility or RRC."
- Source: docs/domain/sources/cms/sho-16-007.txt:128 "RRC residents not previously enrolled in their state Medicaid program would be able to apply to"
- Source: docs/domain/sources/cms/sho-16-007.txt:130 "would not be eligible to receive Medicaid benefits until their status changed to home"
- Source: docs/domain/sources/cms/sho-16-007.txt:131 "confinement, parole, probation, or full-term release."
- Tier: agency guidance
- State election: no
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: CMS guidance; final rule
- Note: Could go either way, so dangerous: a person who moved from a federal prison to a reentry center, told the
  months after release count from when they left the prison, may gather proof for months the State must deem met,
  and a person told a reentry center counts where it does not may count on the months after it and not meet the
  requirement. The letter treats a stay in such a center as part of a term of incarceration (sho-16-007.txt:125)
  and does not use the word inmate in this answer; that a resident was an inmate there is an inference. No stored
  source defines a Residential Reentry Center. The letter is guidance on FFP under the payment exclusion for
  inmates, which the preamble's footnote 80 cites, as inmate-held-involuntarily-whatever-the-custody-label sets out;
  whether its readings decide who is an inmate for § 435.554(c)(9) and § 435.553(b) is the open question on its
  reach. When a person's incarceration ended is the agency's determination.

### home-confinement-is-not-a-public-institution

- Rule: CMS letter SHO 16-007 says an individual's private place of residence generally would not meet the
  definition of a public institution, despite the involuntary nature of home confinement, and FFP is available for
  covered Medicaid benefits furnished to eligible individuals living at home under home confinement.
- Citation: CMS SHO 16-007, Q6, p. 5
- Source: docs/domain/sources/cms/sho-16-007.txt:141 "private place of residence generally would not meet the definition"
- Source: docs/domain/sources/cms/sho-16-007.txt:142 "despite the"
- Source: docs/domain/sources/cms/sho-16-007.txt:143 "involuntary nature of the home confinement scenario."
- Source: docs/domain/sources/cms/sho-16-007.txt:144 "the approved state plan for covered Medicaid benefits furnished to eligible individuals living at"
- Source: docs/domain/sources/cms/sho-16-007.txt:145 "home under home confinement."
- Tier: agency guidance
- State election: no
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: CMS guidance; final rule
- Note: Could go either way, so dangerous: a person released from jail to home confinement, told the months after
  release count from when home confinement ends, may count on months it does not reach and not meet the
  requirement, and a person whose confinement was in a place that is a public institution, told home confinement
  never counts, may gather proof for months the State must deem met. The letter says "generally", and does not say
  when a place of home confinement would be a public institution. § 435.1010's test is living in a public
  institution (docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:8), which this reading follows. The letter
  is guidance on FFP under the payment exclusion for inmates, which the preamble's footnote 80 cites, as
  inmate-held-involuntarily-whatever-the-custody-label sets out; whether its readings decide who is an inmate for
  § 435.554(c)(9) and § 435.553(b) is the open question on its reach. When a person's incarceration ended is the
  agency's determination.

### voluntary-temporary-stay-in-a-public-institution-is-not-being-an-inmate

- Rule: CMS letter SHO 16-007 says an individual is not considered an inmate when residing in a public institution
  voluntarily. In its example, an individual living voluntarily in a detention center for a temporary period after
  their case has been adjudicated, while arrangements are made for their transfer to a community residence, is not
  an inmate. The voluntary nature of the residence is critical: an individual would be considered an inmate during
  temporary involuntary residence in a public institution imposed by the justice system, for example when confined
  pending trial, but not when free to leave and residing in a public institution for a temporary period pending
  other arrangements appropriate to their needs, consistent with 42 CFR 435.1010.
- Citation: CMS SHO 16-007, Q7, p. 5
- Source: docs/domain/sources/cms/sho-16-007.txt:149 "An individual is not considered an inmate when residing in a public institution"
- Source: docs/domain/sources/cms/sho-16-007.txt:151 "is living voluntarily in a"
- Source: docs/domain/sources/cms/sho-16-007.txt:152 "detention center for a temporary period of time after his case has been adjudicated and"
- Source: docs/domain/sources/cms/sho-16-007.txt:153 "arrangements are being made for his transfer to a community residence. The voluntary nature"
- Source: docs/domain/sources/cms/sho-16-007.txt:154 "of the residence is critical; an individual would be considered an inmate during temporary"
- Source: docs/domain/sources/cms/sho-16-007.txt:155 "involuntary residence in a public institution imposed by the justice system (for example when"
- Source: docs/domain/sources/cms/sho-16-007.txt:156 "confined pending trial) but not when the individual is free to leave"
- Source: docs/domain/sources/cms/sho-16-007.txt:157 "institution for a temporary period pending other arrangements appropriate to his needs"
- Tier: agency guidance
- State election: no
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: CMS guidance; final rule
- Note: Could go either way, so dangerous: a person held in jail for a week pending trial, told a short stay
  pending other arrangements does not count, may gather proof for months the State must deem met, and a person who
  stayed on voluntarily in a detention center after their case ended, told they were an inmate in those days, may
  count on the months after it and not meet the requirement. § 435.1010 says a person in a public institution for
  a temporary period pending other arrangements appropriate to their needs is not an inmate
  (docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:10) and says nothing of whether the stay is voluntary;
  the letter adds that it must be, and that a temporary stay the justice system imposes makes a person an inmate.
  The letter is guidance on FFP under the payment exclusion for inmates, which the preamble's footnote 80 cites, as
  inmate-held-involuntarily-whatever-the-custody-label sets out; whether its addition decides who is an inmate for
  § 435.554(c)(9) and § 435.553(b) is the open question on its reach. Whether a stay was voluntary, and whether a
  person was an inmate, is the agency's determination.

### involuntary-residential-treatment-facility-is-a-correctional-institution

- Rule: CMS letter SHO 16-007 says FFP is not available for mental health or substance use disorder services,
  furnished exclusively to inmates, in a residential treatment facility for inmates who are involuntarily residing
  there by operation of law enforcement authorities, since the facility would be a correctional institution, even
  if a private entity operated it under contract.
- Citation: CMS SHO 16-007, Q8, pp. 5-6
- Source: docs/domain/sources/cms/sho-16-007.txt:160 "FFP available for mental health or substance use disorder services, furnished exclusively to"
- Source: docs/domain/sources/cms/sho-16-007.txt:161 "inmates, in a residential treatment facility?"
- Source: docs/domain/sources/cms/sho-16-007.txt:164 "FFP is not available for services in a residential treatment facility for inmates who"
- Source: docs/domain/sources/cms/sho-16-007.txt:165 "are involuntarily residing in the facility by operation of law enforcement authorities, since this"
- Source: docs/domain/sources/cms/sho-16-007.txt:166 "facility would be a correctional institution (even if it were operated by a private entity under"
- Tier: agency guidance
- State election: no
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: CMS guidance; final rule
- Note: Could go either way, so dangerous: a person ordered by law enforcement into a private residential treatment
  program, told it was a medical institution and not a public institution, may gather proof for months the State
  must deem met, and a person who entered a treatment facility of their own accord, told it was a correctional
  institution, may count on the months after it and not meet the requirement. § 435.1010 leaves a medical
  institution out of public institution (docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:41), and the
  preamble says public institutions do not include medical institutions, institutions for mental diseases among
  them (docs/domain/cms-2454-ifc/2026-11094.xml:1270); the letter makes such a facility a correctional institution
  by who resides there and why. The letter's next paragraph, on the separate payment exclusion for patients in
  institutions for mental diseases (sho-16-007.txt:168 to :170), is not on who is an inmate and has no row here. The
  letter is guidance on FFP under the payment exclusion for inmates, which the preamble's footnote 80 cites, as
  inmate-held-involuntarily-whatever-the-custody-label sets out; whether its readings decide who is an inmate for
  § 435.554(c)(9) and § 435.553(b) is the open question on its reach. Whether a facility is a correctional
  institution, and whether a person was held in one, is the agency's determination.

### medical-institution-serving-mainly-inmates-is-a-correctional-institution

- Rule: CMS letter SHO 16-007 says hospitals, nursing facilities, or other medical institutions operated primarily
  or exclusively to serve inmates are considered correctional institutions, and FFP would not be available for
  their services. Medical institutions under the exception to the general exclusion must be operated as medical
  institutions generally available to the public, be organized primarily for the provision of medical care, meet
  federal requirements, and meet the additional requirements of the definition of medical institution at 42 CFR
  435.1010.
- Citation: CMS SHO 16-007, Q27, pp. 12-13
- Source: docs/domain/sources/cms/sho-16-007.txt:424 "Hospitals, nursing facilities, or other medical institutions operated primarily or"
- Source: docs/domain/sources/cms/sho-16-007.txt:425 "exclusively to serve inmates are considered correctional institutions and FFP would not be"
- Source: docs/domain/sources/cms/sho-16-007.txt:426 "Nursing facilities and all medical institutions under this exception to the"
- Source: docs/domain/sources/cms/sho-16-007.txt:427 "general exclusion must be operated as medical institutions generally available to the public,"
- Source: docs/domain/sources/cms/sho-16-007.txt:428 "organized primarily for the provision of medical care, meet federal requirements discussed in"
- Source: docs/domain/sources/cms/sho-16-007.txt:429 "meet the additional requirements of the definition of medical institution at 42 CFR"
- Tier: agency guidance
- State election: no
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: CMS guidance; final rule
- Note: Could go either way, so dangerous: a person held in a prison hospital, told it was a medical institution and
  so not a public institution, may gather proof for months the State must deem met, and a person who was a patient
  in a public hospital open to everyone, told it was a correctional institution because of a guarded ward, may count
  on the months after it and not meet the requirement. The exception the letter speaks of is the payment
  exclusion's exception for inpatients in a medical institution (sho-16-007.txt:58 to :60), not a mandatory
  exception. § 435.1010 leaves a medical institution, as it defines it, out of public institution
  (docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:41), and its definition does not ask whether the
  institution serves the public (medical-institution-defined); the letter makes one operated primarily or
  exclusively for inmates a correctional institution, and so a public institution (sho-16-007.txt:65). The letter
  is guidance on FFP under the payment exclusion for inmates, which the preamble's footnote 80 cites, as
  inmate-held-involuntarily-whatever-the-custody-label sets out; whether its readings decide who is an inmate for
  § 435.554(c)(9) and § 435.553(b) is the open question on its reach. The letter's other conditions on inpatient
  care for inmates (sho-16-007.txt:431 to :455) are on payment, not on who is an inmate, and have no row here.
  Whether an institution is a correctional institution is the agency's determination.

### mandatory-exception-verified-as-paragraph-b2-says

- Rule: States must comply with the requirements in § 435.557(b)(2) when verifying qualification for a mandatory
  exception under § 435.553, except where the State elects the option of § 435.557(g)(1) not to seek further
  information from the individual.
- Citation: 42 CFR 435.557(g)(1); 91 FR 39030
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:120 "Verification of mandatory and optional exceptions."
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:121 "(1) States must comply with the requirements in paragraph (b)(2) of this section when verifying qualification for a mandatory exception under"
- Tier: regulation
- State election: yes; the state chooses whether to elect the option not to seek further information from the
  individual where they indicated on a form or in a change report that they qualify and there is no reliable
  information available to the State; where it has not chosen, § 435.557(b)(2) applies and the agency must seek
  additional information from the individual
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person who claims an exception the State's information does not show,
  told the State will not ask for anything, may not answer a request and may not meet the requirement, and a person
  whose exception the State's information shows, told they must send proof, may gather documents the State would
  not ask for. § 435.557(b)(2), which this paragraph applies, says:
  docs/domain/sources/federal-register/C1-2026-11094.xml:49 "when there is no reliable information available to the
  State or the reliable information available to the State is not reasonably compatible with the information
  provided by or on behalf of the individual, the agency must seek additional information from the individual to
  verify the individual has demonstrated or is deemed to have demonstrated community engagement". Under (b)(2)(i),
  before January 1, 2028, the agency may require documentation or accept other information as provided in
  § 435.952(c) (:50); under (b)(2)(ii), from that date, it must require documentation whenever documentation is
  reasonably available (:51); and under (b)(2)(iii) it must accept other information where there is no reasonably
  available documentation and may not deny or terminate eligibility solely because the individual cannot produce
  documentation that does not exist or is not reasonably available (:53, :54). § 435.557(a) defines reliable
  information available to the State: :29 "information necessary for determining eligibility to which the agency has
  access or should have access". Verification in general, § 435.557(a) to (c), is increment 2.6a's. The preamble
  says States must establish connections with other State or local agencies that provide reliable information on a
  person's status as an inmate of a public institution (docs/domain/cms-2454-ifc/2026-11094.xml:1996, 91 FR 33409).
  Line 121 is on 91 FR 39030, between the page markers on lines 100 and 147. Whether a person qualifies for an
  exception, and whether information is reliable or reasonably compatible, is the agency's determination.

### state-may-elect-not-to-seek-more-on-a-mandatory-exception

- Rule: If the individual provided information on an application, renewal or other State form, or when reporting a
  change in circumstances in accordance with § 435.557(b)(4), indicating they qualify for a mandatory exception, and
  there is no reliable information available to the State, the State may elect the option under section
  1902(xx)(3)(A) of the Act not to seek further information from the applicable individual.
- Citation: 42 CFR 435.557(g)(1); 91 FR 39030
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:121 "except that if the individual provided information on an application, renewal or other State form, or when reporting a change in circumstances in accordance with paragraph (b)(4) of this section indicating they qualify for an exception and there is no reliable information available to the State, the State may elect the option under section 1902(xx)(3)(A) of the Act not to seek further information from the applicable individual."
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:592 "and may elect to not require an individual to verify information resulting in such deeming"
- Tier: regulation
- State election: yes; the state chooses whether to elect the option not to seek further information from the
  individual where they indicated on a form or in a change report that they qualify and there is no reliable
  information available to the State; where it has not chosen, § 435.557(b)(2) applies and the agency must seek
  additional information from the individual
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment
- Note: Could go either way, so dangerous: a person in a State that has not elected the option, told their word on
  the form is enough, may not answer a request and may not meet the requirement, and a person in a State that has,
  told they must send proof, may gather documents the State will not ask for. The option reaches only the case where
  there is no reliable information available to the State; where that information is inconsistent with what the
  person said, the preamble's reading is
  inconsistent-information-on-a-mandatory-exception-needs-documentation-from-2028.
  § 435.557(b)(4), which the paragraph names, says:
  docs/domain/sources/federal-register/C1-2026-11094.xml:56 "The agency must accept information and documentation
  related to the community engagement requirement under this subpart from the individuals and via the modalities
  specified at" § 435.907(a), which increment 3 takes. § 435.557(a) defines reliable information available to the
  State: :29 "information necessary for determining eligibility to which the agency has access or should have
  access". The statute, SSA 1902(xx)(3)(A), which increment 3 takes, lets the State "elect to not require an
  individual to verify information resulting in such deeming" (docs/domain/hr1/119hr1enr-title7-part3.md:592); the
  preamble says CMS interprets it to allow this only where the individual so indicated and there is no reliable
  information available to the State (docs/domain/cms-2454-ifc/2026-11094.xml:1997, 91 FR 33409). The preamble also
  says States may require documentation, if it is reasonably available, where there is no reliable information
  available to the State, and are encouraged to do so (:1997). No state fact records whether Colorado elected the
  option. Whether a person qualifies for an exception is the agency's determination.

### mandatory-exception-covers-a-reviewed-month-after-an-exclusion-ends

- Rule: The preamble reads the statute's "a month" and "such month" in the mandatory exceptions as any month in the
  State's review period: a month in the review period at application, a month in the individual's eligibility
  period at renewal, and, at State option, a month in the alternative review period of a more frequent
  verification. Because compliance is assessed for a period before the application or renewal date, the exceptions
  protect, for example, beneficiaries who were excluded from the requirement and whose exclusion ends, or who were
  in another eligibility group and, after a redetermination, move to a group of applicable individuals. An
  individual who is no longer a specified excluded individual, and was one in part or all of 1 or more months
  during the review period, meets the criteria for the mandatory exception in those months.
- Citation: Preamble to 42 CFR 435.553(a); 91 FR 33363-33364, 33379
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:706 "to refer to any month in the State's review period"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:706 "a month during an individual's eligibility period at renewal, and, at State option, a month during the relevant alternative review period"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:710 "for beneficiaries who were previously excluded from the requirement to demonstrate community engagement but whose exclusion ends"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:710 "transition to an eligibility group consisting of applicable individuals"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1330 "previously was a specified excluded individual in part or all of 1 or more months during the review period. If so, the individual would meet the criteria for the mandatory exception in those months."
- Tier: preamble
- State election: yes; the state chooses whether to verify more often than at each renewal, which adds the months
  of the alternative review period; where it has not chosen, the months are those reviewed at application and at
  renewal
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: Could go either way, so dangerous: a parent whose child turned 14 during the period reviewed, told only
  their status at renewal counts, may gather proof for months the State must deem met, and the same parent, told the
  exception covers them from then on, may not meet the requirement afterwards. The preamble's example is that
  parent: excluded while the child was 13, an applicable individual at renewal once the child turned 14, and deemed
  compliant for the review period, after which "Going forward, the individual would be subject to the community
  engagement requirement" (:711, 91 FR 33364). Its second example has a renewal due in September, a review period
  of April to September and a State that requires 2 months; the parent is deemed for April, May and June, the months
  the child was under 14 for part or all of the month (:1331, 91 FR 33379). Line 706 runs onto 91 FR 33364 at the
  page marker on line 707, after the words quoted. The review period and the months a State requires are § 435.556,
  which increment 2.7a takes. Whether a person was excluded in a month reviewed is the agency's determination.

### deemed-only-for-the-months-an-exception-is-met

- Rule: The preamble says an applicable individual can be deemed compliant only for the month or months in which
  they meet the mandatory exception criteria. A State that requires applicable individuals to demonstrate compliance
  for more than 1 month during the review period will need to verify that the individual is excepted, demonstrates
  community engagement, or meets a combination of these for the total number of months the State specifies.
- Citation: Preamble to 42 CFR 435.553; 91 FR 33364, 33379
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:734 "We note that an applicable individual can be deemed compliant only for the month(s) in which the individual meets the mandatory exception criteria."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:734 "will need to verify that an applicable individual is excepted, demonstrates community engagement, or meets a combination of these community engagement criteria for the total number of months specified by the State in the review period."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1332 "they are deemed to demonstrate community engagement for any month the exception applies during the review period"
- Tier: preamble
- State election: yes; the state chooses how many months of the review period an individual must show; where it has
  not chosen, this row names no default
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: Could go either way, so dangerous: a person excepted for one month in a State that requires two, told the
  exception covers the whole period, may not meet the requirement for the other month, and a person told months of
  exception and months of work cannot be added together may gather proof for more months than the State asks. In
  the preamble's example, 3 deemed months of a 6-month review period meet a State's requirement of 2 months
  (:1331, 91 FR 33379). Line 734 is on 91 FR 33364 and line 1332 on 91 FR 33379. How many months a State requires,
  and which months it reviews, is § 435.556, which increment 2.7a takes. Whether a person met an exception in a month,
  and how many months they showed, is the agency's determination.

### post-release-exception-counts-from-when-incarceration-ended

- Rule: The preamble says that, unlike the other mandatory exceptions, which apply in the month the individual meets
  them, the exception for individuals who were inmates of a public institution applies to a 3-month period before
  the month in which the State reviews the individual for compliance, and the State will need to determine when the
  individual's incarceration ended in relation to the month or months for which it is determining compliance. In its
  example, an individual released on March 15 applies on June 1 in a State with a 1-month review period at
  application; the State assesses May, so it determines whether the individual was an inmate in February, March or
  April, and because they were an inmate in March, it deems them to have met the requirement.
- Citation: Preamble to 42 CFR 435.553(b); 91 FR 33364
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:716 "applies to a 3-month period prior to the month in which the State reviews the individual for compliance with community engagement"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:733 "it will need to determine when an individual's incarceration ended in relation to the month(s) for which the State is determining compliance"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:733 "Accordingly, the State would determine whether the individual was an inmate in February, March, or April."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:733 "Because the individual was an inmate in March, the State would deem the individual to have met the community engagement requirement"
- Tier: preamble
- State election: yes; the state chooses its review period, the months it assesses at application and at renewal
  under § 435.556, and each month assessed sets the 3 months counted back from it; where it has not chosen, this
  row names no default, since increment 2.7a takes § 435.556
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: Could go either way, so dangerous: a person released in March, told the exception ends the month they were
  released, may gather proof for a month the State must deem met, and a person released earlier than the 3 months
  before a reviewed month, told it still applies, may not meet the requirement. The month the preamble calls "the
  month in which the State reviews the individual for compliance" (:716) is each month the State assesses, not the
  month the review is done: § 435.553(b) counts "the 3-month period ending on the first day of that month" (:3629),
  and in the example that month is May, the month assessed for a June 1 application (:733), not June. The
  example's 1-month review period is that State's choice, under § 435.556, which increment 2.7a takes, so another
  State's months may differ. The
  preamble gives "incarcerated" the meaning of inmate of a public institution as § 435.1010 defines it (:724), and
  notes that section 1902(a)(84)(A) of the Act has States suspend rather than terminate Medicaid eligibility during
  incarceration (:730); that section is not stored. The paragraph is
  inmate-in-the-3-months-before-the-month-is-a-mandatory-exception.
  Lines 716 and 733 are on 91 FR 33364, between the page markers on lines 707 and 738. When a person's incarceration
  ended, and which months the State deems met, is the agency's determination.

### specified-excluded-individuals-are-not-deemed-compliant

- Rule: The preamble says individuals who meet the criteria for a mandatory exception are still applicable
  individuals, subject to the community engagement requirement and deemed to demonstrate it for any month the
  exception applies during the review period, while specified excluded individuals are not applicable individuals.
  If the State determines that an individual is a specified excluded individual in the month of application or when
  it processes the renewal, or, if elected by the State, at the time of a more frequent verification of compliance,
  it must not determine whether the individual met the requirement or met criteria for one of the mandatory
  exceptions in the prior months, and States must not deem specified excluded individuals compliant with the
  requirement.
- Citation: Preamble to 42 CFR 435.553(a)(4); 91 FR 33364-33365, 33379
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1328 "Therefore, individuals who meet the criteria for a mandatory exception are still, by definition, considered applicable individuals, while specified excluded individuals are not."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1332 "Applicable individuals who meet a mandatory exception are subject to the community engagement requirement"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1329 "it must not determine whether the individual met the community engagement requirement or met criteria for one of the mandatory exceptions in the prior month(s)"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:737 "If a State determines someone to be a specified excluded individual at application, renewal, or, if elected by the State, at the time of a more frequent verification of community engagement compliance, it must not determine whether that person met the community engagement requirement"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:739 "Therefore, States must not deem specified excluded individuals compliant with the community engagement requirement."
- Tier: preamble
- State election: yes; the state chooses whether to verify compliance more often than at application and renewal,
  which adds a third time at which this applies; where it has not chosen, the times are application and renewal
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: Could go either way, so dangerous: a person deemed for past months, told they are excluded, may not meet the
  requirement in the months after, and a person who is a specified excluded individual now, told they must show
  months of exception or work, may gather proof nobody can ask of them. The preamble ties the second sentence to
  § 435.556(c), which increment 2.7a takes: docs/domain/cms-2454-ifc/2026-11094.xml:3802 "A State may not apply the
  requirements in paragraph (a) of this section to a specified excluded individual defined at" § 435.554. The
  deeming of § 435.553(a)(4) does not apply where the State has already determined the person is a specified
  excluded individual at application, renewal or a more frequent verification (:737, 91 FR 33364). That community
  engagement is not a condition of eligibility for specified excluded individuals is
  specified-excluded-individual-not-subject-to-community-engagement. Line 737 runs onto 91 FR 33365 at the page
  marker on line 738, and lines 1328 to 1332 are on 91 FR 33379. Whether a person is a specified excluded individual
  or meets an exception is the agency's determination.

### inconsistent-information-on-a-mandatory-exception-needs-documentation-from-2028

- Rule: The preamble says that if reliable information available to the State is inconsistent with information the
  applicable individual provided about a mandatory exception, beginning on January 1, 2028, the State must require
  documentation, or other information if documentation is not reasonably available. That documentation or other
  information is not required to verify the underlying information resulting in the deeming of compliance, but to
  resolve the inconsistency.
- Citation: Preamble to 42 CFR 435.557(g)(1); 91 FR 33409
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1997 "If reliable information available to the State is inconsistent with information provided by the applicable individual, beginning on January 1, 2028, the State must require documentation or other information if documentation is not reasonably available."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1997 "This documentation or other information is not required for the purpose of verifying the underlying information resulting in the deeming of compliance but rather to resolve the inconsistency."
- Tier: preamble
- State election: no
- Verified: 2026-11-13, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: Could go either way, so dangerous: a person whose answer on a form differs from the State's records, told
  their word is enough, may not send what the State asks for and may not meet the requirement, and a person told
  they need documents that do not exist may give up on an exception they meet. The Rule reads the preamble's
  "documentation or other information if documentation is not reasonably available" as documentation where it is
  reasonably available and other information where it is not, as § 435.557(b)(2)(ii) and (iii)(A) say:
  docs/domain/sources/federal-register/C1-2026-11094.xml:51 "the agency must require documentation whenever
  documentation is reasonably available" and :53 "Accept information other than documentation to verify an
  individual's eligibility when there is no reasonably available documentation"; that reading is an inference.
  Before 2028, under § 435.557(b)(2)(i), the agency may require documentation or accept other information as
  provided in § 435.952(c) (:50). § 435.557(a) defines reliable information available to the State: :29
  "information necessary for determining eligibility to which the agency has access or should have access". Where
  there is no reliable information at all, the State's option is
  state-may-elect-not-to-seek-more-on-a-mandatory-exception.
  Whether information is inconsistent, and whether documentation is reasonably available, is the agency's
  determination.

### state-may-elect-the-short-term-hardship-exception

- Rule: At State option, the agency may provide that an applicable individual, as § 435.551 defines it, is deemed to
  have demonstrated community engagement, as § 435.552 defines it, for a month in which, for all or part of that
  month, the individual experiences any one of the short-term hardship events described in § 435.555(d).
- Citation: 42 CFR 435.555(a); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3700 "At State option, the agency may provide that an applicable individual"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3700 "for a month in which, for all or part of such month, the individual experiences any one of the short-term hardship events described in paragraph (d) of this section."
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:610 "The State plan (or waiver of such plan) may provide, in the case of an applicable individual who experiences a short-term hardship event during a month"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, no short-term hardship event deems a month met
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment
- Note: Could go either way, so dangerous: a person in a State that has not elected the exception, told a hospital
  stay covers a month, may not meet the requirement for that month, and a person in a State that has elected it,
  told hardship exceptions are only for disasters, may gather proof for a month the State must deem met. Once a
  State elects the option, "any one of" the events in paragraph (d) is enough (:3700), and the preamble says the
  statute does not let a State select only some of them as the exclusive basis for the exception
  (docs/domain/cms-2454-ifc/2026-11094.xml:1346, 91 FR 33380). The statute is SSA 1902(xx)(3)(B)(i), which has the
  State deem the month met "under procedures established by the State (in accordance with standards specified by
  the Secretary)" (:610). Who is an applicable individual is in applicable-individual-defined, which increment 2.1
  wrote; what community engagement is, § 435.552, is increment 2.4's. The exception does not reach a specified
  excluded individual (§ 435.555(f)). Unlike a mandatory exception, in
  mandatory-exception-deemed-to-have-met-the-requirement-for-the-month, this one exists only where the State
  elects it. Colorado's election is a Colorado fact, which increment 4 writes. Whether a person experienced a
  short-term hardship event in a month is the agency's determination.

### hardship-dependent-minor-child-living-with-the-individual

- Rule: For purposes of § 435.555, a dependent means an individual who is the minor child, minor as State law defines
  it, of an applicable individual who is living with the applicable individual; or the tax dependent in
  hardship-dependent-tax-dependent; or the individual in hardship-dependent-person-the-individual-is-guardian-for.
- Citation: 42 CFR 435.555(b) introductory text, (b)(1) introductory text and (b)(1)(i); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3705 "For purposes of this section"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3710 "means an individual who is:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3712 "(i) The minor (as defined under State law) child of an applicable individual who is living with the applicable individual;"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception, and its law says who is a
  minor; where it has not chosen, this definition reaches no one
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment; state rule: a change to who is a minor
- Note: This row and the next two carry the subject of the dangerous finding L8-3: an older corpus file said the
  dependent is "a minor child, for this section", and the regulation has three prongs, a minor child living with
  the individual, a tax dependent of any age and a person for whom a court appointed the individual guardian
  (docs/domain/research/2026-10-16-policy/ledger.md:64). The prongs are joined by "or" (:3713), so any one is enough.
  Could go either way, so dangerous: a parent whose adult child is their tax dependent, told only minor children
  count, may not ask for the exception when the child must travel for care, and a parent whose minor child lives
  elsewhere and is not their tax dependent, told any child counts, may not meet the requirement for that month. The
  child must be a minor under State law and must be living with the applicable individual. The term is used in
  § 435.555(d)(4), the exception for travel for medical care, and the preamble says the definition is for that
  circumstance (:1592, 91 FR 33387) and that each relationship can be "reasonably considered categorical" (:1592).
  Its footnote 98 cites a dictionary entry for "dependent" (:1593), a secondary source, not stored. This is not
  dependent-child-defined, the term the caregiver exclusion uses. Who is a minor under Colorado law is a Colorado
  fact, which increment 4 writes. Whether a person is an individual's dependent is the agency's determination.

### hardship-dependent-tax-dependent

- Rule: For purposes of § 435.555, a dependent also means the tax dependent of an applicable individual, whether or
  not the tax dependent is a minor child of the applicable individual or lives with the applicable individual.
- Citation: 42 CFR 435.555(b)(1)(ii); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3710 "means an individual who is:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3713 "(ii) The tax dependent of an applicable individual (whether or not the tax dependent is a minor child of the applicable individual or residing with the applicable individual); or"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, this definition reaches no one
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment
- Note: Could go either way, so dangerous: a parent whose 30-year-old tax dependent must travel for treatment, told a
  dependent must be a minor at home, may not ask for the exception, and a person who supports a relative they do not
  claim, told any relative they support counts, may not meet the requirement for that month. Age and living together
  do not matter for this prong (:3713). The paragraph does not cite a definition of tax dependent, and § 435.4 gives
  its definitions "As used in this part" (docs/domain/sources/ecfr/2026-11-12/42-cfr-435.4.xml:4), part 435, which
  holds § 435.555; that definition is tax-dependent-defined. The three prongs are set out in
  hardship-dependent-minor-child-living-with-the-individual, ledger L8-3. Whether a person is an individual's tax
  dependent is the agency's determination.

### hardship-dependent-person-the-individual-is-guardian-for

- Rule: For purposes of § 435.555, a dependent also means an individual for whom the applicable individual has been
  appointed a guardian by a court.
- Citation: 42 CFR 435.555(b)(1)(iii); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3710 "means an individual who is:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3714 "(iii) An individual for whom the applicable individual has been appointed a guardian by a court."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, this definition reaches no one
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment
- Note: Could go either way, so dangerous: a court-appointed guardian of an adult, told only children count, may not
  ask for the exception when that adult must travel for care, and a relative caring for a child with no court
  appointment, told any guardian counts, may not meet the requirement for that month unless the child meets another
  prong. The paragraph says the appointment is by a court and names no age. The three prongs are set out in
  hardship-dependent-minor-child-living-with-the-individual, ledger L8-3. Whether a court has appointed a person
  guardian of another is the agency's determination.

### individual-acting-on-behalf-defined

- Rule: For purposes of § 435.555, an individual acting on behalf of the applicable individual means any individual
  from whom a State is required to accept an application under § 435.907(a).
- Citation: 42 CFR 435.555(b)(2); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3705 "For purposes of this section"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3718 "means any individual from whom a State is required to accept an application under"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, this definition reaches no one
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment
- Note: Could go either way, so dangerous: a person in the hospital whose spouse is told only the person can ask for
  the exception may lose the month, and a friend with no standing, told anyone may ask, may send a request the State
  need not accept. The term is used where an individual acting on behalf may request the exception, in
  § 435.555(c)(2)(i) and (v) and (d). § 435.907(a) is increment 3's and is not stored. The preamble lists the
  individuals it describes: "the applicable individual; an adult in the applicable individual's household, as
  defined in" § 435.603(f), "or family, as defined in section 36B(d)(1) of the Code; an authorized representative of
  the applicable individual; or, if the" applicable individual is a minor or incapacitated, "someone acting
  responsibly" on their behalf (docs/domain/cms-2454-ifc/2026-11094.xml:1410 and :1412, 91 FR 33381-33382). That
  list is the preamble's, not the regulation's. Whether a person may act on another's behalf is the agency's
  determination.

### hardship-procedures-part-of-noncompliance-procedures

- Rule: If the agency elects the short-term hardship exception, it must provide what § 435.555(c)(1) and (c)(2) list,
  including as part of the noncompliance procedures at § 435.558(c)(1).
- Citation: 42 CFR 435.555(c) introductory text; 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3723 "If the agency elects the option described in paragraph (a) of this section, it must provide, including as part of the noncompliance procedures at"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, this paragraph does not apply
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment
- Note: Could go either way, so dangerous: a person in an electing State, told the State need say nothing of the
  exception until they ask, may never raise it, and a person told the notice of noncompliance is the only place the
  State says it, may miss a notice that came earlier. "Including as part of" names the notice of noncompliance as
  one place the procedures appear, and does not make it the only one; the notice's own item is
  notice-gives-hardship-information-where-elected. The procedures are notice-that-the-state-offers-a-hardship-exception
  and, for a stay or travel, the four rows from notice-of-how-to-request-a-hardship-exception to
  appeal-of-an-adverse-hardship-determination. The preamble says it generally adopts in regulation the policies
  that apply under the undue hardship provisions of section 1917 of the Act, "except for one difference discussed
  below" (:1391, 91 FR 33381), the end date (:1406); it quotes the State Medicaid Manual's minimums for those
  provisions (:1370) and cites section 1917 and the Deficit Reduction Act of 2005 in footnotes 85 and 88 (:1356,
  :1389), none stored except the manual's Chapter 3, which the rule adopts in its own words here, so the manual's
  procedures get no rows of their own. The statute leaves the procedures to the State "in accordance with standards
  specified by the Secretary" (docs/domain/hr1/119hr1enr-title7-part3.md:610). Whether a State followed them for a
  person is the agency's determination.

### notice-that-the-state-offers-a-hardship-exception

- Rule: An electing agency must provide notice, as § 435.561(b)(3)(ii) describes, informing applicable individuals
  that the State offers a short-term hardship exception from the community engagement requirement, and, for the
  circumstances in § 435.555(d)(2) and (d)(3), the anticipated end date of the exception.
- Citation: 42 CFR 435.555(c)(1); 91 FR 33472
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3725 "(1) Notice, as described under"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3725 "informing applicable individuals that the State offers a short-term hardship exception from the community engagement requirement, and, for the circumstances in paragraphs (d)(2) and (3) of this section, the anticipated end date of the exception;"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, this notice is not required
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment
- Note: Could go either way, so dangerous: a person in a county under a declared disaster, told the exception lasts
  as long as they like, may not meet the requirement after its end date, and a person told the exception has ended
  when the notice gave a later date may gather proof for a month the State must deem met. The end date is required
  only for the county circumstances, a declared emergency or disaster and high unemployment; for a stay or travel,
  the end date comes with the State's determination, in notice-of-the-hardship-determination-and-end-date. The
  outreach notice of § 435.561(b)(3)(ii) is increment 2.8's. The date in a notice is the State's anticipated date,
  and whether a person's month falls before it is the agency's determination.

### notice-of-how-to-request-a-hardship-exception

- Rule: For the circumstances in § 435.555(d)(1) and (d)(4), a stay or similar services and travel for medical care,
  an electing State must also provide notice of the method by which an applicable individual, or an individual
  acting on behalf of the applicable individual, may request a short-term hardship exception.
- Citation: 42 CFR 435.555(c)(2) introductory text and (c)(2)(i); 91 FR 33472-33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3727 "(2) For the circumstances in paragraphs (d)(1) and (4) of this section, the State must also provide:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3730 "(i) Notice of the method by which an applicable individual or an individual acting on behalf of the applicable individual may request a short-term hardship exception;"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception, and the method of
  request; where it has not chosen, this notice is not required
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment
- Note: Could go either way, so dangerous: a person told they need not ask for an exception for a hospital stay may
  never ask and lose the month, and a person told they must ask for an exception for a declared disaster may spend
  effort on a request the State must not require, as § 435.555(e) says. The paragraph does not set the method;
  the State does. Who may act on the person's behalf is individual-acting-on-behalf-defined. The page marker for
  91 FR 33473 is at line 3728, between the lead-in and (i). Whether a request was made is the agency's
  determination.

### notice-of-the-timeframe-for-a-hardship-request

- Rule: For the circumstances in § 435.555(d)(1) and (d)(4), an electing State must also provide notice of the
  timeframe for requesting a short-term hardship exception.
- Citation: 42 CFR 435.555(c)(2)(ii); 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3727 "(2) For the circumstances in paragraphs (d)(1) and (4) of this section, the State must also provide:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3731 "(ii) Notice of the timeframe for requesting a short-term hardship exception;"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception, and the timeframe for a
  request; where it has not chosen, this notice is not required
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment
- Note: Could go either way, so dangerous: a person told they may ask at any time may ask after the State's timeframe
  and lose the month, and a person told a request must come before the stay may not ask after a hospital stay the
  State's timeframe still covers. The paragraph sets no timeframe; the State does, and the regulation requires only
  that the person be told it. How the timeframe relates to the 30 days to answer a notice of noncompliance, in
  notice-response-period, the paragraph does not say. Whether a request was timely is the agency's determination.

### timely-process-to-decide-a-hardship-request

- Rule: For the circumstances in § 435.555(d)(1) and (d)(4), an electing State must also provide a timely process for
  determining whether a request for a short-term hardship exception will be granted.
- Citation: 42 CFR 435.555(c)(2)(iii); 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3727 "(2) For the circumstances in paragraphs (d)(1) and (4) of this section, the State must also provide:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3732 "(iii) A timely process for determining whether a request for a short-term hardship exception will be granted;"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception, and the process and what
  counts as timely; where it has not chosen, this process is not required
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment
- Note: Could go either way, so dangerous: a person told the State will decide a request within a set number of days
  may wait for a decision past their deadline and not gather other proof, and a person told a request will never be
  decided in time may not make one. The regulation sets no number of days. The State Medicaid Manual's minimum for
  the undue hardship provisions has the same words, "A timely process for determining" (:1370), which the preamble
  quotes. Whether a State decided a request in time is the agency's determination, and the person may appeal the
  decision, as appeal-of-an-adverse-hardship-determination says.

### notice-of-the-hardship-determination-and-end-date

- Rule: For the circumstances in § 435.555(d)(1) and (d)(4), an electing State must also give the applicable
  individual notice of the State's determination, which includes the anticipated end date of the exception, if
  the exception is granted.
- Citation: 42 CFR 435.555(c)(2)(iv); 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3727 "(2) For the circumstances in paragraphs (d)(1) and (4) of this section, the State must also provide:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3733 "Notice to the applicable individual of the"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3733 "determination, which shall include the anticipated end date of the exception (if granted); and"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, this notice is not required
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment
- Note: Could go either way, so dangerous: a person granted an exception for a hospital stay, told it lasts until
  they feel able to work, may not meet the requirement for the months after its end date, and a person told it ends
  the day they leave the hospital may gather proof for the rest of a month the State deems met. The end date is
  anticipated, so it may move. The preamble says a State that does not yet know the calendar date may give "the
  event that would result in the end of the exception", and, for an inpatient stay, that it ends on the last day of
  the month in which the stay ends (:1406, 91 FR 33381); it says this is the one difference from the undue
  hardship policies (:1391). Once the specific date is known, it says, the State must give advance notice
  consistent with §§ 435.917 through 435.918 and part 431, subpart E (:1406), which the preamble also says of the
  end of a hardship event at :1352. The notice goes to the applicable individual, even where another person made
  the request. Whether an exception is granted, and when it ends, is the agency's determination.

### appeal-of-an-adverse-hardship-determination

- Rule: For the circumstances in § 435.555(d)(1) and (d)(4), an electing State must also provide a process under
  which the applicable individual, or an individual acting on behalf of the applicable individual, can appeal an
  adverse determination.
- Citation: 42 CFR 435.555(c)(2)(v); 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3727 "(2) For the circumstances in paragraphs (d)(1) and (4) of this section, the State must also provide:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3734 "(v) A process under which the applicable individual or an individual acting on behalf of the applicable individual can appeal an adverse determination."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception, and the process of
  appeal; where it has not chosen, this process is not required
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment
- Note: Could go either way, so dangerous: a person whose request is denied, told there is no appeal, may lose a month
  the State should have deemed met, and a person told an appeal keeps the exception in place while it is heard may
  not meet the requirement if the appeal fails. The paragraph does not say whether the process is a fair hearing
  under part 431, subpart E, or another process, nor whether the exception continues during it. The fair hearing
  rows are in the topic on notices of noncompliance and fair hearings, and the preamble's reading that the end of
  a hardship event is an action with fair hearing rights is at :1352 (91 FR 33380). Whether a determination was
  adverse, and the appeal's outcome, are the agency's or a hearing officer's determinations.

### hardship-event-for-part-of-a-month-subject-to-request

- Rule: A short-term hardship event exists when, for all or part of a month, the criteria for any of the
  circumstances in § 435.555(d)(1) to (d)(4) are met. For a stay or similar services, (d)(1), and travel for medical
  care, (d)(4), it is subject to a request by an applicable individual or an individual acting on behalf of the
  applicable individual.
- Citation: 42 CFR 435.555(d) introductory text; 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3738 "A short-term hardship event exists when, for all or part of a month, and subject to a request in the circumstances described in paragraphs (d)(1) and (4) of this section by an applicable individual or an individual acting on behalf of the applicable individual"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3738 "the criteria for any of the following circumstances are met:"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:610 "upon the request of such individual, a short-term hardship event described in subclause (I) or (III) of clause (ii)"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:612 "for part or all of such month"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, no short-term hardship event deems a month met
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment
- Note: Could go either way, so dangerous: a person in the hospital for two days of a month, told the stay must last
  the whole month, may gather proof for a month the State must deem met once they ask, and a person told the State
  will apply a hospital stay without being asked may never ask and lose the month. Part of a month is enough. A
  request is needed only for (d)(1) and (d)(4); for a declared emergency or disaster and for high unemployment, the
  State must not require one, as § 435.555(e) says. The statute says the State deems the month met "upon the
  request of such individual" (:610); the regulation also lets an individual acting on behalf of the applicable
  individual make it, which the preamble rests on § 435.907(a) (docs/domain/cms-2454-ifc/2026-11094.xml:1412,
  91 FR 33382), as individual-acting-on-behalf-defined sets out. The circumstances are
  hospital-nursing-facility-icf-or-psychiatric-stay-is-a-hardship-event and the rows after it. Whether the
  criteria are met for a month is the agency's determination.

### hospital-nursing-facility-icf-or-psychiatric-stay-is-a-hardship-event

- Rule: A short-term hardship event exists when the applicable individual receives inpatient hospital services as
  § 440.10 defines them; nursing facility services as § 440.155 defines them; services in an intermediate care
  facility for individuals with intellectual disabilities as § 440.150 defines them; or inpatient psychiatric
  hospital services, including the services § 440.160 defines for individuals under the age of 21, without regard to
  whether such services are in an institution for mental diseases.
- Citation: 42 CFR 435.555(d)(1) introductory text and (d)(1)(i); 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3740 "(1) The applicable individual receives:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3741 "(i) Inpatient hospital services as defined at"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3741 "nursing facility services as defined at"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3741 "services in an intermediate care facility for individuals with intellectual disabilities as defined at"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3741 "or inpatient psychiatric hospital services including the services defined at"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3741 "for individuals under the age of 21 without regard to whether such services are in an institution for mental diseases; or"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:614 "such individual receives inpatient hospital services, nursing facility services, services in an intermediate care facility for individuals with intellectual disabilities, inpatient psychiatric hospital services"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception, and what it counts as
  inpatient psychiatric hospital services beyond those § 440.160 defines; where it has not chosen, no stay deems a month
  met
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment
- Note: Could go either way, so dangerous: a person in a nursing facility for part of a month, told only a hospital
  stay counts, may gather proof for a month the State must deem met once they ask, and a person seen in an
  emergency room and sent home the same day, told any hospital visit counts, may not meet the requirement for that
  month. Each service is as its definition gives it: inpatient-hospital-services-defined,
  nursing-facility-services-defined and the three rows after it, icf-iid-services-defined and
  icf-iid-services-in-a-distinct-part, and inpatient-psychiatric-services-under-21-defined with
  under-21-psychiatric-services-meet-441-151; "inpatient" is as inpatient-as-defined-at-440-2 requires. No stored
  source defines inpatient psychiatric hospital services for people 21 and over. The preamble says States may
  follow definitions in State law or in universal coding, even for services the State plan does not cover
  (docs/domain/cms-2454-ifc/2026-11094.xml:1422, 91 FR 33382), and that States must recognize services meeting the
  part 440 definitions for inpatient hospital, nursing facility and ICF/IID services (:1420). The preamble also says
  a person receiving these services may be a specified excluded individual as medically frail (:1418), in which case
  the exception does not reach them (§ 435.555(f)). Whether a person received the services in a month is the
  agency's determination.

### critical-access-hospital-stay-is-a-hardship-event

- Rule: A short-term hardship event also exists when the applicable individual receives other services of similar
  acuity, which include inpatient services furnished in a critical access hospital consistent with § 440.170(g).
- Citation: 42 CFR 435.555(d)(1)(ii) introductory text and (d)(1)(ii)(A); 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3740 "(1) The applicable individual receives:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3742 "(ii) Other services of similar acuity, including:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3743 "(A) Inpatient services furnished in a critical access hospital consistent with"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:614 "or such other services of similar acuity (including outpatient care relating to other services specified in this subclause) as the Secretary determines appropriate;"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, no stay deems a month met
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment
- Note: Could go either way, so dangerous: a person admitted to a small rural hospital, told only a full hospital
  counts, may gather proof for a month the State must deem met once they ask, and a person seen at one as an
  outpatient, told any visit counts, may not meet the requirement. The services are as
  critical-access-hospital-services-defined gives them, and "inpatient" is as inpatient-as-defined-at-440-2
  requires. The paragraph's "including" introduces (A) to (E), with "and," (:3746) before (E), and the regulation
  does not say whether services beyond those five count. The statute leaves such services to the Secretary, with
  outpatient care relating to the named services among them (:614); the preamble says (d)(1)(ii) implements that
  language (docs/domain/cms-2454-ifc/2026-11094.xml:1426, 91 FR 33383), and that a person may receive
  Medicaid-covered inpatient services in a critical access hospital "in States that cover such services" (:1427).
  Whether a person received the services in a month is the agency's determination.

### emergency-hospital-stay-is-a-hardship-event

- Rule: Other services of similar acuity also include inpatient services furnished in an emergency hospital
  consistent with § 440.170(e).
- Citation: 42 CFR 435.555(d)(1)(ii)(B); 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3742 "(ii) Other services of similar acuity, including:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3744 "(B) Inpatient services furnished in an emergency hospital consistent with"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, no stay deems a month met
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment
- Note: Could go either way, so dangerous: a person admitted in an emergency to the nearest hospital, which does not
  take part in Medicare, told such a stay does not count, may gather proof for a month the State must deem met
  once they ask, and a person treated in an emergency room and sent home, told an emergency visit counts, may not
  meet the requirement. The services are as emergency-hospital-services-defined gives them, and only inpatient
  services count, "inpatient" being as inpatient-as-defined-at-440-2 requires. Whether a person received the
  services in a month is the agency's determination.

### institution-for-mental-diseases-stay-is-a-hardship-event

- Rule: Other services of similar acuity also include inpatient services furnished in an institution for mental
  diseases.
- Citation: 42 CFR 435.555(d)(1)(ii)(C); 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3742 "(ii) Other services of similar acuity, including:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3745 "(C) Inpatient services furnished in an institution for mental diseases;"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, no stay deems a month met
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment
- Note: Could go either way, so dangerous: a person admitted to a large psychiatric hospital that Medicaid does not
  pay for, told an unpaid stay does not count, may gather proof for a month the State must deem met once they
  ask, and a person in a residential program of 16 beds or fewer, told it is an institution for mental diseases,
  may not meet the requirement unless another paragraph reaches the stay. The paragraph cites no definition. The
  preamble gives the definition of section 1905(i) of the Act (docs/domain/cms-2454-ifc/2026-11094.xml:1419,
  91 FR 33382), which institution-for-mental-diseases-defined carries with § 435.1010's. The preamble says Medicaid
  payment cannot generally be made for services to a person in such an institution, and that it is reasonable to
  treat them as other services of similar acuity when provided to an inpatient (:1428, 91 FR 33383); "inpatient" is
  as inpatient-as-defined-at-440-2 requires. Whether a place is an institution for mental diseases, and whether a
  person received inpatient services there in a month, is the agency's determination.

### stay-in-a-facility-the-state-recognizes-is-a-hardship-event

- Rule: Other services of similar acuity also include inpatient services furnished by other facilities that are not
  covered under Medicaid but are otherwise recognized by the State.
- Citation: 42 CFR 435.555(d)(1)(ii)(D); 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3742 "(ii) Other services of similar acuity, including:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3746 "(D) Inpatient services furnished by other facilities that are not covered under Medicaid but are otherwise recognized by the State; and,"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception, and which facilities it
  recognizes; where it has not chosen, no stay deems a month met, and the regulation names no facility the State must
  recognize under this paragraph
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment
- Note: Could go either way, so dangerous: a veteran admitted to a VA medical center, told a stay Medicaid does not
  pay for does not count, may gather proof for a month the State must deem met once they ask, and a person at a
  facility the State does not recognize, told any inpatient stay counts, may not meet the requirement. The preamble's
  example is inpatient services at a VA medical facility, which do not meet the part 440 definition because such
  facilities are not certified as hospitals under 42 CFR part 482 and do not participate in Medicaid
  (docs/domain/cms-2454-ifc/2026-11094.xml:1428, 91 FR 33383). The regulation does not say how a State records which
  facilities it recognizes. "Inpatient" is as inpatient-as-defined-at-440-2 requires, which the preamble says
  applies to inpatient services that are not Medicaid-covered too (:1429). Colorado's recognized facilities are a
  Colorado fact, which increment 4 writes. Whether a facility is recognized, and whether a person received inpatient
  services there in a month, is the agency's determination.

### noninstitutional-services-that-prevent-a-stay-are-a-hardship-event

- Rule: Other services of similar acuity also include noninstitutional services that an applicable individual
  receives that, but for the receipt of those services, would likely result in the individual receiving the
  services specified in § 435.555(d)(1)(i) and (d)(1)(ii)(A) to (D), whether or not they are received in an
  institutional setting.
- Citation: 42 CFR 435.555(d)(1)(ii)(E); 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3742 "(ii) Other services of similar acuity, including:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3747 "(E) Noninstitutional services that an applicable individual receives that, but for the receipt of such services, would likely result in the applicable individual receiving services specified in paragraphs"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3747 "regardless of whether they are received in an institutional setting."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception, and, by the preamble's
  reading, whether to identify these services by category, by individual evaluation, or both; where it has not
  chosen, no services deem a month met
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment
- Note: Could go either way, so dangerous: a person receiving intensive home care that keeps them out of a nursing
  facility, told only an institutional stay counts, may gather proof for a month the State must deem met once they
  ask, and a person receiving ordinary outpatient care, told any care counts, may not meet the requirement. The
  test is that, without the services, the person would likely receive one of the services the paragraph lists,
  (d)(1)(i) and (d)(1)(ii)(A) to (D); (E) itself is not among them. The statute names "outpatient care relating to
  other services specified in this subclause" (docs/domain/hr1/119hr1enr-title7-part3.md:614); that (E) is how the
  regulation carries it is an inference. The preamble's reading of how a State identifies these services is at
  docs/domain/cms-2454-ifc/2026-11094.xml:1457 to :1464, and its footnotes 89 and 90 cite CMS material on
  rebalancing long-term services and supports as background (:1432 to :1447), not stored, on which no reading
  rests. Whether services would likely have led to a stay is the agency's determination.

### inpatient-as-defined-at-440-2

- Rule: States must use the definition of inpatient at § 440.2 for any inpatient services described in
  § 435.555(d)(1)(i) and (d)(1)(ii).
- Citation: 42 CFR 435.555(d)(1)(iii); 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3748 "(iii) States must use the definition of"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3748 "of this subchapter for any inpatient services described in paragraphs (d)(1)(i) and (ii) of this section."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, this definition reaches no one through § 435.555
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment
- Note: Could go either way, so dangerous: a person admitted overnight and discharged after 20 hours, told the stay
  did not count, may gather proof for a month the State must deem met once they ask, if the institution expected
  a stay of 24 hours or longer, and a person kept for observation without being admitted, told any night in a
  hospital counts, may not meet the requirement. The definition is inpatient-defined-24-hours, and it uses
  patient-defined. The preamble says States must use it also for inpatient services that are not Medicaid-covered,
  so that one definition applies (docs/domain/cms-2454-ifc/2026-11094.xml:1429, 91 FR 33383). It reaches every
  service in (d)(1)(i) and (ii) that is inpatient, (E)'s noninstitutional services not among them. Whether a person
  was an inpatient is the agency's determination.

### declared-emergency-or-disaster-in-the-county-is-a-hardship-event

- Rule: A short-term hardship event also exists when the applicable individual resides in a county or equivalent
  unit of local government in which there exists an emergency or disaster declared by the President pursuant to the
  National Emergencies Act or the Robert T. Stafford Disaster and Emergency Assistance Act. For a national emergency,
  the exception exists as § 435.555(d)(2)(i) says; for a Stafford Act emergency or disaster, it lasts as
  § 435.555(d)(2)(iv) says.
- Citation: 42 CFR 435.555(d)(2) introductory text; 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3750 "(2) The applicable individual resides in a county or equivalent unit of local government in which there exists an emergency or disaster declared by the President pursuant to the National Emergencies Act"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3752 "or the Robert T. Stafford Disaster and Emergency Assistance Act"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:616 "such individual resides in a county (or equivalent unit of local government)"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:618 "in which there exists an emergency or disaster declared by the President pursuant to the National Emergencies Act or the Robert T. Stafford Disaster Relief and Emergency Assistance Act; or"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, no declared emergency or disaster deems a month met
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment; court ruling
- Note: Could go either way, so dangerous: a person in a county under a declared major disaster, told they must
  still report hours, may gather proof for a month the State must deem met, and a person told that any emergency
  the President declares covers everyone in the State may not meet the requirement for a month no exception
  reaches. The person makes no request (§ 435.555(e), no-request-needed-for-county-hardship-events), and the State
  applies the exception without asking for information (county-hardship-exception-applied-automatically). The
  regulation names the "Robert T. Stafford Disaster and Emergency Assistance Act" (:3752), without the "Relief" of
  the statute's name for it (docs/domain/hr1/119hr1enr-title7-part3.md:618) and of the preamble's
  (docs/domain/cms-2454-ifc/2026-11094.xml:1337, 91 FR 33379); the citation it gives, 42 U.S.C. 5121 et seq., is
  the same Act. Both kinds of declaration are facts a public body publishes, so under decision record 0015 they are
  cited here, not rowed: a national emergency is declared by proclamation, which "shall immediately be transmitted
  to the Congress and published in the Federal Register"
  (docs/domain/sources/govinfo/50-usc-1621-2024-edition-2026-11-14.html:17, 50 U.S.C. 1621(a)), and the Stafford
  Act defines an emergency and a major disaster each by "the determination of the President"
  (docs/domain/sources/govinfo/42-usc-5122-2024-edition-2026-11-14.html:18 and :19, 42 U.S.C. 5122(1) and (2)).
  Decision record 0007 says the Massachusetts v. Oz complaint names § 435.555(d)(2)(i) and (iv) and its motion does
  not press them; the research says the States dropped the emergency-declaration claim, citing docket entry 103
  (docs/domain/research/2026-10-16-policy/L3-statute-litigation.md:18), and ledger L3-3 records that as confirmed,
  "ECF 103 n.1 citing ¶¶ 213, 220(e), V" (docs/domain/research/2026-10-16-policy/ledger.md:135). (Unverified
  2026-11-14: no stored source holds this; searched docs/domain/sources/courts/.) Whether a person resides in such
  a county is the agency's determination.

### national-emergency-must-affect-ability-to-meet-the-requirement

- Rule: A short-term hardship exception based on an emergency declared pursuant to the National Emergencies Act
  exists when the emergency affects the ability of applicable individuals to demonstrate community engagement in a
  particular county or other equivalent unit of local government, or multiple counties, or statewide.
- Citation: 42 CFR 435.555(d)(2)(i); 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3757 "(i) A short-term hardship exception based on an emergency declared pursuant to the National Emergencies Act"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3759 "exists when the emergency affects the ability of applicable individuals to demonstrate community engagement in a particular county or other equivalent unit of local government, or multiple counties, or statewide."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, no national emergency deems a month met
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment; court ruling
- Note: Could go either way, so dangerous: a person in a State on the southern border, told the standing national
  emergency there excepts the whole State, may not meet the requirement for that month, and a person in a county
  where a national emergency has closed the places they work or volunteer, told national emergencies never count,
  may gather proof for a month the State must deem met. A declared national emergency alone is not enough; the
  emergency must affect applicable individuals' ability to demonstrate community engagement in the area. The
  preamble considered reading the statute to except the whole of every State bordering Canada or Mexico, and set
  that reading aside as one that would nullify the requirement there for an indefinite period
  (docs/domain/cms-2454-ifc/2026-11094.xml:1509 and :1513, 91 FR 33384-33385). It names information relevant to
  whether the test is met: the barriers the emergency presents, how businesses are affected, and other information
  of an adverse impact on applicable individuals' ability (:1522, 91 FR 33385). Whether an emergency still exists
  in a month is a fact the Federal Register publishes, cited here under decision record 0015: a national emergency
  ends by joint resolution or by proclamation (docs/domain/sources/govinfo/50-usc-1622-2024-edition-2026-11-14.html:18
  to :20, 50 U.S.C. 1622(a)), and otherwise "shall terminate on the anniversary of the declaration" unless the
  President publishes in the Federal Register a notice that it continues (:37, 50 U.S.C. 1622(d)). The statute's
  event is a county "in which there exists an emergency or disaster declared by the President pursuant to the
  National Emergencies Act" (docs/domain/hr1/119hr1enr-title7-part3.md:618), with no words on the emergency's
  effect; the preamble reads section 1902(xx)(3)(B)(ii)(II) of the Act "as describing circumstances that affect an
  individual's ability to demonstrate community engagement" (docs/domain/cms-2454-ifc/2026-11094.xml:1515) and sets
  the test of effect "Consistent with our authority to specify standards for the procedures established by States
  for short-term hardship under section 1902(xx)(3)(B)(i) of the Act" (:1522, 91 FR 33385). Whether the test, as the
  preamble reads the statute, is within the statute's event is
  the open question "Is the test of an emergency's effect in 42 CFR 435.555(d)(2)(i) within the statute's event?"
  in docs/domain/open-questions.md. The rule does not say who decides whether an emergency affects that ability,
  beyond the State's notice of its plan to CMS and CMS's review of its use (:3761, :3762), and any reading of who
  decides is an inference. That the Massachusetts v. Oz complaint names this paragraph and its motion does not press
  it rests on decision record 0007, the research (docs/domain/research/2026-10-16-policy/L3-statute-litigation.md:18)
  and ledger L3-3 (docs/domain/research/2026-10-16-policy/ledger.md:135), as
  declared-emergency-or-disaster-in-the-county-is-a-hardship-event says. (Unverified 2026-11-14: no stored source
  holds this; searched docs/domain/sources/courts/.) Whether a person resides in the county is the agency's
  determination.

### state-notifies-cms-of-a-national-emergency-exception

- Rule: A State must timely notify CMS of its plan to effectuate a short-term hardship exception based on an emergency
  declared pursuant to the National Emergencies Act.
- Citation: 42 CFR 435.555(d)(2)(ii); 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3761 "(ii) A State must timely notify CMS of its plan to effectuate a short-term hardship exception based on an emergency declared pursuant to the National Emergencies Act."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, there is no plan to notify
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment
- Note: Could go either way, so dangerous: a person told a State's national emergency exception cannot reach them
  until CMS approves it may gather proof for a month the State deems met, and a person told a national emergency
  excepts them once the State says so may not meet the requirement if the State never plans the exception. The
  preamble places this notice at § 435.555(d)(2)(iii) and CMS's review at (d)(2)(iv)
  (docs/domain/cms-2454-ifc/2026-11094.xml:1522, 91 FR 33385); the regulation prints them at (d)(2)(ii) and (iii)
  (:3761, :3762), and the rows follow the regulation. The paragraph asks for a notice and does not say "approve";
  the preamble later speaks of areas in which "CMS has approved the designation of a short-term hardship" for a
  national emergency (:1580, 91 FR 33386). The sources differ on whether CMS must approve before a State applies
  the exception, which is the open question "Must CMS approve a State's short-term hardship exception for a national
  emergency before the State applies it?" in docs/domain/open-questions.md. "Timely" is not defined in the stored
  sources. Whether a State has notified CMS is a fact the State holds.

### cms-reviews-national-emergency-exceptions

- Rule: CMS will review States' use and implementation of a short-term hardship exception based on an emergency
  declared pursuant to the National Emergencies Act to ensure compliance with § 435.555(d)(2)(i).
- Citation: 42 CFR 435.555(d)(2)(iii); 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3762 "(iii) CMS will review States' use and implementation of a short-term hardship exception based on an emergency declared pursuant to the National Emergencies Act to ensure compliance with paragraph (d)(2)(i) of this section."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, there is nothing to review
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment
- Note: Could go either way, so dangerous: a person whose month a State deemed met under a national emergency
  exception, told the month is settled whatever CMS finds, may not keep records of their hours, and a person told
  CMS must sign off on each person's month may wait for a decision the paragraph does not provide. CMS reviews the
  State's use against national-emergency-must-affect-ability-to-meet-the-requirement. The paragraph does not say
  when CMS reviews or what follows if it finds a State's use did not comply with (d)(2)(i), and no stored source
  says what becomes of months a State has already deemed met: the open question "What becomes of deemed months if
  CMS finds a national emergency exception did not meet 42 CFR 435.555(d)(2)(i)?" in docs/domain/open-questions.md.
  For the unemployment exception, the preamble says CMS will not require revision of exceptions applied on its
  approval of a State's preliminary data that later data contradicts (docs/domain/cms-2454-ifc/2026-11094.xml:1577,
  91 FR 33386); it says nothing of the kind for a national emergency. The preamble's placement of this review at
  (d)(2)(iv) is in state-notifies-cms-of-a-national-emergency-exception.

### stafford-act-exception-lasts-through-the-incident-period

- Rule: The exception for an emergency or disaster declared by the President pursuant to the Robert T. Stafford
  Disaster and Emergency Assistance Act lasts from the first month in which the incident period begins through at
  least the end of the month in which the incident period ends.
- Citation: 42 CFR 435.555(d)(2)(iv), first sentence; 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3764 "(iv) The duration of an exception for an emergency or disaster declared by the President pursuant to the Robert T. Stafford Disaster and Emergency Assistance Act"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3766 "will be the first month in which the incident period begins and through at least the end of the month in which the incident period ends"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, no Stafford Act declaration deems a month met
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment; court ruling
- Note: Could go either way, so dangerous: a person whose county was declared a disaster area in May for a flood in
  March, told the exception starts with the declaration, may gather proof for March, a month the State must deem
  met, and a person told the exception lasts as long as the declaration does may not meet the requirement in a
  later month no extension covers. The preamble gives that example: a declaration on May 1 naming March 25 to 30
  as the incident period means the person "must be deemed to have met community engagement for at least the month
  of March" (docs/domain/cms-2454-ifc/2026-11094.xml:1542, 91 FR 33385), and it says Stafford Act declarations do
  not expire (:1530). The regulation does not define the incident period or cite a definition; the preamble reads
  FEMA's term into this paragraph (:1527, :1530), and FEMA's definition is incident-period-defined. The preamble's
  account rests on a Congressional Research Service product, IN12106, at its footnote 94 (:1538), a secondary
  source, not stored. The regulation names the "Robert T. Stafford Disaster and Emergency Assistance Act" (:3764),
  without the "Relief" of the statute's name for it (docs/domain/hr1/119hr1enr-title7-part3.md:618) and of the
  preamble's (:1337). That the Massachusetts v. Oz complaint names this paragraph and its motion does not press it
  rests on decision record 0007, the research (docs/domain/research/2026-10-16-policy/L3-statute-litigation.md:18)
  and ledger L3-3 (docs/domain/research/2026-10-16-policy/ledger.md:135), as
  declared-emergency-or-disaster-in-the-county-is-a-hardship-event says. (Unverified 2026-11-14: no stored source
  holds this; searched docs/domain/sources/courts/.) Which months a declaration's incident
  period covers is a fact FEMA publishes, and whether a person resides in the declared area is the agency's
  determination.

### stafford-act-exception-extended-where-barriers-persist

- Rule: The exception for a Stafford Act emergency or disaster may extend beyond the month in which the incident period
  ends if approved by CMS upon request of the State, based on information the State provides in support of an
  extended period. The State must base its request for a longer duration on information showing that barriers to
  demonstrating the community engagement requirement under § 435.552 in the relevant area persist.
- Citation: 42 CFR 435.555(d)(2)(iv), second sentence; 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3766 "and may extend beyond such month if approved by CMS upon request of the State, based on information the State provides in support of an extended period."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3766 "The State must base its request for a longer duration on information showing that barriers to demonstrating the community engagement requirement under"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3766 "in the relevant area persist."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception and whether to request
  a longer period for a Stafford Act declaration, which CMS must approve; where it has not chosen, the exception ends
  with the month in which the incident period ends
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment; court ruling
- Note: Could go either way, so dangerous: a person whose town has not reopened months after a hurricane, told the
  exception ended with the storm, may gather proof for a month CMS has approved the State to deem met, and a person
  told the exception goes on while recovery lasts may not meet the requirement in a month no approved extension
  covers. Both the State's request and CMS's approval are needed. The preamble says the statute does not limit the
  exception to the incident period (docs/domain/cms-2454-ifc/2026-11094.xml:1543, 91 FR 33385) and gives examples
  of information that might support a request: the extent to which businesses have not reopened, transportation
  has been hampered, or temporary housing or relocation has become necessary (:1547, 91 FR 33386). The Stafford Act's
  name in the regulation is set out in stafford-act-exception-lasts-through-the-incident-period. What community
  engagement is, § 435.552, is increment 2.4's. Whether CMS has approved an extension, and for which months, is a
  fact CMS and the State hold; whether a person resides in the relevant area is the agency's determination.

### high-unemployment-county-is-a-hardship-event

- Rule: A short-term hardship event also exists when, through a request from the State to CMS made in an electronic
  or hard-copy format, the State demonstrates and CMS determines, based on data from the U.S. Bureau of Labor
  Statistics or another reliable source such as a State labor department, that the applicable individual resides in
  a county or equivalent unit of local government in which the unemployment rate is at or above the lesser of 8
  percent or 1.5 times the national unemployment rate.
- Citation: 42 CFR 435.555(d)(3) introductory text, (d)(3)(i) and (d)(3)(ii); 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3768 "(3) Through a request from the State to CMS made in an electronic or hard-copy format, the State demonstrates and CMS determines, based on data from the U.S. Bureau of Labor Statistics or another reliable source such as a State labor department"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3768 "that the applicable individual resides in a county or equivalent unit of local government in which the unemployment rate is at or above the lesser of"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3769 "(i) 8 percent; or"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3770 "(ii) 1.5 times the national unemployment rate."
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:620 "subject to a request from the State to the Secretary"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception and whether to request
  the unemployment exception for a county, which CMS must determine meets the threshold; where it has not chosen,
  high unemployment deems no month met
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment
- Note: Could go either way, so dangerous: a person in a county where unemployment has passed 8 percent, told the
  State must apply the exception, may not meet the requirement for a month the State never asked CMS to approve,
  and a person in a county CMS has approved, told high unemployment never counts, may gather proof for a month the
  State must deem met. The threshold is the lower of the two figures: as an illustration, with a national rate of 4
  percent, 1.5 times it is 6 percent, and 6 percent is the threshold. The preamble says a State that elects the
  hardship exception need not request this one even where the threshold is reached
  (docs/domain/cms-2454-ifc/2026-11094.xml:1578, 91 FR 33386). The Bureau of Labor Statistics and its Local Area
  Unemployment Statistics program are the preamble's data source (:1552, :1557; footnotes 95 to 97 at :1565 and
  :1572 give bls.gov addresses), statistics a public body publishes, cited here under decision record 0015 and not
  stored. CMS will
  presume BLS figures accurate, subject to a State's rebuttal, and a State may submit preliminary data from a
  reliable source such as a State labor department while BLS figures lag (:1576, :1577). The person makes no
  request (no-request-needed-for-county-hardship-events). Whether CMS has approved the exception for a county, and
  for which months, is a fact CMS and the State hold; whether a person resides there is the agency's
  determination.

### travel-for-medical-care-is-a-hardship-event

- Rule: A short-term hardship event also exists when the applicable individual, or the dependent of such individual,
  must travel outside of their community of residence for an extended period of time, which could be for part or all
  of a month or longer, to receive medical services necessary to treat a serious or complex medical condition, as
  § 435.554(c)(5)(i)(E) defines it, that are not available within their community of residence.
- Citation: 42 CFR 435.555(d)(4) introductory text; 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3771 "(4) The applicable individual, or the dependent of such individual, must travel outside of their community of residence for an extended period of time (which could be for part or all of a month or longer) to receive medical services necessary to treat a serious or complex medical condition, as defined at"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3771 "that are not available within their community of residence."
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:626 "such individual or their dependent must travel outside of their community for an extended period of time to receive medical services necessary to treat a serious or complex medical condition"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception, and, by the preamble's
  reading, what counts as a community, an extended period of time and services not available within the community;
  where it has not chosen, no travel deems a month met
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment; court ruling
- Note: Could go either way, so dangerous: a parent whose child must spend two weeks at an out-of-state cancer
  center, told only their own travel counts, may not ask for the exception, and a person who drives across town to
  a specialist, told any medical trip counts, may not meet the requirement for that month. The exception is
  subject to a request (hardship-event-for-part-of-a-month-subject-to-request). Dependent has the three meanings in
  hardship-dependent-minor-child-living-with-the-individual and the two rows after it. The condition is defined in
  medically-frail-serious-or-complex-condition, increment 2.2's row, whose subject is § 435.554(c)(5)(i)(E); the
  preamble says "The definition at § 435.554(c)(5)(i)(E) of a “serious or complex medical condition” would also
  apply" here (docs/domain/cms-2454-ifc/2026-11094.xml:1614, 91 FR 33387). The words a court vacated on 2026-10-29
  are in § 435.554(c)(5)(i)'s opening, not in (E), so reading this paragraph to bring in (E)'s words alone is an
  inference from that sentence. The preamble leaves community and extended period of time to the State, says an
  extended period may be less than a full month and a State may not require a full month or longer, and says
  community of residence means the same as community (:1625, :1639, :1640, 91 FR 33388); those readings are the
  preamble's. Only the months in which the travel happens are reached (:1613, 91 FR 33387). Where the applicable
  individual does not travel with the dependent, individual-not-traveling-with-dependent-shows-leave-taken applies.
  Whether a person or their dependent had to travel, and for what, is the agency's determination.

### individual-not-traveling-with-dependent-shows-leave-taken

- Rule: If the applicable individual does not travel with the dependent, then, during the month or months in which
  the dependent must travel, the applicable individual must demonstrate having taken leave from employment or having
  absented themselves from other community engagement activities for reasons related to the dependent's condition or
  travel. The paragraph's examples of such reasons, which it says are not the only ones, are taking the dependent to
  local medical appointments related to or in preparation for the medical appointment that requires the travel;
  conducting logistical activities relating to the travel; and maintaining primary responsibility for communicating
  with the dependent's medical providers.
- Citation: 42 CFR 435.555(d)(4)(i) introductory text and (d)(4)(i)(A) to (C); 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3772 "(i) If the applicable individual does not travel with the dependent, then, during the month or months in which the dependent must travel, the applicable individual must demonstrate having taken leave from employment or having absented themselves from other community engagement activities for reasons related to the dependent's condition or travel, such as, but not limited to:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3773 "(A) Taking the dependent to local medical appointments related to or in preparation for the medical appointment that requires the travel;"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3774 "(B) Conducting logistical activities relating to the travel;"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3775 "(C) Maintaining primary responsibility for communicating with the dependent's medical providers."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, no dependent's travel deems a month met
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment
- Note: Could go either way, so dangerous: a parent who stayed home but missed work shifts to arrange their child's
  out-of-state surgery, told only a parent who travels can ask, may not ask for the exception, and a parent who took
  leave the month before the child traveled, told that leave counts, may not meet the requirement for that month.
  The leave or absence must fall in the month or months in which the dependent must travel; the preamble says leave
  in the month before the travel does not bring the exception (docs/domain/cms-2454-ifc/2026-11094.xml:1613,
  91 FR 33387). The preamble says the statute does not require the applicable individual to travel with the
  dependent (:1603) and gives this showing as what an individual who does not travel must verify (:1610, :1612). The
  State must verify the leave or absence (:2009, 91 FR 33410). (d)(4)(ii) is "[Reserved]" (:3776) and has no row.
  Whether a person took leave or was absent for those reasons is the agency's determination.

### no-request-needed-for-county-hardship-events

- Rule: A State must not require an applicable individual, or an individual acting on behalf of the applicable
  individual, to make a request for the circumstances in § 435.555(d)(2), a declared emergency or disaster, and
  § 435.555(d)(3), high unemployment.
- Citation: 42 CFR 435.555(e); 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3779 "Request from applicable individual not required."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3780 "A State must not require an applicable individual, or an individual acting on behalf of the applicable individual, to make a request for the circumstances described in paragraphs (d)(2) and (3) of this section."
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:610 "upon the request of such individual, a short-term hardship event described in subclause (I) or (III) of clause (ii)"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception, and for high
  unemployment whether to request the exception from CMS; where it has not chosen, there is no county exception to
  request
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment
- Note: Could go either way, so dangerous: a person in a declared disaster county, told they must file a request,
  may spend days gathering proof the State cannot ask for, and a person told no request is ever needed may not ask
  for the exception for a hospital stay or travel for care, which need one
  (hardship-event-for-part-of-a-month-subject-to-request). The statute ties the request to subclauses (I) and (III),
  the stay and the travel (docs/domain/hr1/119hr1enr-title7-part3.md:610), and the preamble says the State applies
  an automatic exception for the duration of the circumstances, "without requiring applicable individuals to make
  such a request" (docs/domain/cms-2454-ifc/2026-11094.xml:1580, 91 FR 33386). The State applies it as
  county-hardship-exception-applied-automatically says. Whether a person resides in such a county is the agency's
  determination.

### hardship-exception-not-applied-to-specified-excluded-individuals

- Rule: A State must not apply the short-term hardship exception of § 435.555(a) to a specified excluded individual,
  as § 435.554 defines it.
- Citation: 42 CFR 435.555(f); 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3784 "Excluded individuals."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3785 "A State must not apply paragraph (a) of this section to a specified excluded individual defined at"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, there is no exception to apply
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; state plan amendment
- Note: Could go either way, so dangerous: a person who is a specified excluded individual, told to ask for a
  hardship exception each month, may gather proof nobody can ask of them, and a person who was a specified excluded
  individual in an earlier month and is not now, told the exception can never reach them, may not ask for it for a
  later hospital stay. Who is a specified excluded individual is in specified-excluded-individual-meets-one-category,
  increment 2.1's row, and that community engagement is not a condition of eligibility for them is
  specified-excluded-individual-not-subject-to-community-engagement. The preamble says a person receiving the
  services in § 435.555(d)(1) may be a specified excluded individual as medically frail
  (docs/domain/cms-2454-ifc/2026-11094.xml:1418, 91 FR 33382), and the mandatory exceptions draw the same line in
  specified-excluded-individuals-are-not-deemed-compliant. Whether a person is a specified excluded individual is
  the agency's determination.

### tax-dependent-defined

- Rule: 42 CFR 435.4 gives its definitions as used in part 435. Under it, tax dependent has the same meaning as the
  term dependent under section 152 of the Internal Revenue Code, as an individual for whom another individual claims
  a deduction for a personal exemption under section 151 of the Internal Revenue Code for a taxable year.
- Citation: 42 CFR 435.4, definition of tax dependent; eCFR 2026-11-12
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-435.4.xml:4 "As used in this part"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-435.4.xml:107 "has the same meaning as the term"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-435.4.xml:107 "under section 152 of the Internal Revenue Code, as an individual for whom another individual claims a deduction for a personal exemption under section 151 of the Internal Revenue Code for a taxable year."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, this definition reaches no one through § 435.555
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.555(b)(1)(ii); state plan amendment
- Note: Could go either way, so dangerous: a parent who claims an adult child on their tax return, told the child is
  not their tax dependent because no exemption amount is deducted, may not ask for the travel exception, and a
  person who supports a relative they do not claim, told the relative is their tax dependent, may not meet the
  requirement. Section 152 defines dependent as a qualifying child or a qualifying relative
  (docs/domain/sources/govinfo/26-usc-152-2024-edition-2026-11-14.html:20 "For purposes of this subtitle, the term",
  :21 and :22). Section 151(d)(5), in the 2024 edition, makes the exemption amount zero for a taxable year
  "beginning after December 31, 2017, and before January 1, 2026"
  (docs/domain/sources/govinfo/26-usc-151-2024-edition-2026-11-14.html:43 and :45), and Pub. L. 119-21, sec. 70103,
  strikes ", and before January 1, 2026" for taxable years beginning after December 31, 2024
  (docs/domain/hr1/119hr1enr.md:3633 and :3665). Its (B) says the zero is not taken into account in determining
  whether a deduction is allowed, but only "For purposes of any other provision of this title" (151 :47), title 26.
  No stored source says whether, for § 435.4, a person claims a deduction for a personal exemption while the amount
  is zero; that is the open question on tax dependents while the exemption amount is zero. The term is used in this
  topic by hardship-dependent-tax-dependent. Whether a person is another's tax dependent is the agency's
  determination.

### inpatient-defined-24-hours

- Rule: Under § 440.2(a), an inpatient means a patient who has been admitted to a medical institution as an inpatient
  on recommendation of a physician or dentist and who receives room, board and professional services in the
  institution for a 24 hour period or longer, or is expected by the institution to receive them for a 24 hour period
  or longer even though it later develops that the patient dies, is discharged or is transferred to another facility
  and does not actually stay in the institution for 24 hours.
- Citation: 42 CFR 440.2(a), definition of inpatient; eCFR 2026-11-12
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.2.xml:5 "means a patient who has been admitted to a medical institution as an inpatient on recommendation of a physician or dentist and who"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.2.xml:6 "(1) Receives room, board and professional services in the institution for a 24 hour period or longer, or"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.2.xml:7 "(2) Is expected by the institution to receive room, board and professional services in the institution for a 24 hour period or longer even though it later develops that the patient dies, is discharged or is transferred to another facility and does not actually stay in the institution for 24 hours."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, this definition reaches no one through § 435.555
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.555(d)(1); state plan amendment
- Note: Could go either way, so dangerous: a person admitted and expected to stay two days who leaves after ten
  hours, told the stay did not reach 24 hours, may gather proof for a month the State must deem met once they ask,
  and a person kept overnight without being admitted on a physician's or dentist's recommendation, told it counts,
  may not meet the requirement. The person must be admitted, on recommendation of a physician or dentist, to a
  medical institution, and either condition (1) or (2) is enough. A patient is as patient-defined gives it. A
  medical institution is as § 435.1010 defines it, to which § 440.2(a) points
  (docs/domain/sources/ecfr/2026-11-12/42-cfr-440.2.xml:9 "for definitions relating to institutional care"); that
  definition is medical-institution-defined, which increment 2.3a wrote, and under decision record 0015 it has no
  row here: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:20 "means an institution that". Outpatient
  (:8) is defined beside it and no hardship paragraph uses it. § 435.555(d)(1)(iii) brings the definition in, as
  inpatient-as-defined-at-440-2 says. Whether a person was admitted as an inpatient is the agency's determination.

### patient-defined

- Rule: Under § 440.2(a), a patient means an individual who is receiving needed professional services that are
  directed by a licensed practitioner of the healing arts toward the maintenance, improvement, or protection of
  health, or lessening of illness, disability, or pain.
- Citation: 42 CFR 440.2(a), definition of patient; eCFR 2026-11-12
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.2.xml:9 "means an individual who is receiving needed professional services that are directed by a licensed practitioner of the healing arts toward the maintenance, improvement, or protection of health, or lessening of illness, disability, or pain."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception, and, through its
  licensing, who is a licensed practitioner of the healing arts; where it has not chosen, this definition reaches no one
  through § 435.555
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.555(d)(1); state plan amendment
- Note: Could go either way, so dangerous: a person admitted to a facility for treatment directed by a licensed
  practitioner, told they were not a patient, may gather proof for a month the State must deem met once they ask,
  and a person staying in a facility for room and board alone, told they were a patient, may not meet the
  requirement. The services must be needed and directed by a licensed practitioner of the healing arts. Inpatient,
  in inpatient-defined-24-hours, begins "means a patient" (docs/domain/sources/ecfr/2026-11-12/42-cfr-440.2.xml:5),
  so this definition binds it. § 435.1010 defines patient in the same words but for "toward maintenance", without
  "the" (docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:26). Who is licensed is a State fact. Whether a
  person was a patient is the agency's determination.

### inpatient-hospital-services-defined

- Rule: Under § 440.10, inpatient hospital services, other than services in an institution for mental diseases, means
  services that are ordinarily furnished in a hospital for the care and treatment of inpatients; are furnished under
  the direction of a physician or dentist; and are furnished in an institution that is maintained primarily for the
  care and treatment of patients with disorders other than mental diseases, is licensed or formally approved as a
  hospital by an officially designated authority for State standard-setting, meets the requirements for
  participation in Medicare as a hospital, and has in effect a utilization review plan, applicable to all Medicaid
  patients, that meets the requirements of § 482.30, unless the Secretary has granted a waiver. They do not include
  SNF and ICF services furnished by a hospital with a swing-bed approval.
- Citation: 42 CFR 440.10(a) and (b); eCFR 2026-11-12
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.10.xml:3 "Inpatient hospital services, other than services in an institution for mental diseases."
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.10.xml:5 "(1) Are ordinarily furnished in a hospital for the care and treatment of inpatients;"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.10.xml:6 "(2) Are furnished under the direction of a physician or dentist; and"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.10.xml:8 "(i) Is maintained primarily for the care and treatment of patients with disorders other than mental diseases;"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.10.xml:9 "(ii) Is licensed or formally approved as a hospital by an officially designated authority for State standard-setting;"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.10.xml:10 "(iii) Meets the requirements for participation in Medicare as a hospital; and"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.10.xml:11 "Has in effect a utilization review plan, applicable to all Medicaid patients, that meets the requirements of"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.10.xml:12 "(b) Inpatient hospital services do not include SNF and ICF services furnished by a hospital with a swing-bed approval."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception, and its standard-setting
  authority licenses or approves hospitals; where it has not chosen, this definition reaches no one through § 435.555
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.555(d)(1); state plan amendment
- Note: Could go either way, so dangerous: a person admitted to a licensed, Medicare-certified hospital, told the
  stay does not count because Medicaid did not pay for it, may gather proof for a month the State must deem met once
  they ask, and a person in a hospital that does not participate in Medicare, told this definition reaches the stay,
  may not meet the requirement unless another paragraph reaches it. All three conditions of (a) apply, joined by
  "and" (:6), and all four of (a)(3), joined by "and" (:10). A stay this definition leaves out may still be reached
  by another paragraph: a swing bed by nursing-facility-services-in-a-swing-bed-hospital, an institution for mental
  diseases by institution-for-mental-diseases-stay-is-a-hardship-event, and a VA medical facility, the preamble's
  example (docs/domain/cms-2454-ifc/2026-11094.xml:1428, 91 FR 33383), by
  stay-in-a-facility-the-state-recognizes-is-a-hardship-event. The license, Medicare participation, the utilization
  review plan of § 482.30 and any waiver are facts about the hospital that the State, CMS or the Secretary holds.
  Under decision record 0015, § 482.30 is stored and cited here and has no row: it requires the hospital to have in
  effect a utilization review (UR) plan (read in docs/domain/sources/ecfr/2026-11-12/42-cfr-482.30.xml:4). The rest
  of 42 CFR part 482 is cited by part and not stored, a judgment call under decision record 0015. An inpatient is
  as inpatient-defined-24-hours gives it. Whether a hospital meets the definition, and whether a person received its
  services, is the agency's determination.

### icf-iid-services-defined

- Rule: Under § 440.150(a), ICF/IID services means those items and services furnished in an intermediate care
  facility for Individuals with Intellectual Disabilities if all of these conditions are met: the facility fully
  meets the requirements for a State license to provide services that are above the level of room and board; the
  primary purpose of the ICF/IID is to furnish health or rehabilitative services to persons with Intellectual
  Disability or persons with related conditions; the ICF/IID meets the standards in subpart I of part 483; the
  beneficiary with Intellectual Disability for whom payment is requested is receiving active treatment, as
  § 483.440 specifies; and the ICF/IID has been certified to meet the requirements of subpart C of part 442, as
  evidenced by a valid agreement between the Medicaid agency and the facility for furnishing ICF/IID services and
  making payments for them under the plan.
- Citation: 42 CFR 440.150(a); eCFR 2026-11-12
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.150.xml:4 "means those items and services furnished in an intermediate care facility for Individuals with Intellectual Disabilities if the following conditions are met:"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.150.xml:5 "(1) The facility fully meets the requirements for a State license to provide services that are above the level of room and board;"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.150.xml:6 "(2) The primary purpose of the ICF/IID is to furnish health or rehabilitative services to persons with Intellectual Disability or persons with related conditions;"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.150.xml:7 "(3) The ICF/IID meets the standards specified in subpart I of part 483 of this chapter."
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.150.xml:8 "(4) The beneficiary with Intellectual Disability for whom payment is requested is receiving active treatment, as specified in"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.150.xml:9 "(5) The ICF/IID has been certified to meet the requirements of subpart C of part 442 of this chapter, as evidenced by a valid agreement between the Medicaid agency and the facility"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception, and its law licenses the
  facility; where it has not chosen, this definition reaches no one through § 435.555
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.555(d)(1); state plan amendment
- Note: Could go either way, so dangerous: a person staying in a certified ICF/IID for part of a month, told only a
  hospital stay counts, may gather proof for a month the State must deem met once they ask, and a person in a group
  home that is not a certified ICF/IID, told it is one, may not meet the requirement unless another paragraph reaches
  the stay. All five conditions apply. Persons with related conditions are as persons-with-related-conditions-defined
  gives them. The license, the standards of subpart I of part 483, active treatment under § 483.440 (which
  § 435.1010 also names, docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:5) and the certification under
  subpart C of part 442 are facts about the facility, or, for active treatment, about the beneficiary for whom the
  Medicaid agency is asked to pay, which the State holds. Under decision record 0015, § 483.440 is stored and cited
  here and has no row; its paragraph (a) sets the standard for active treatment, that each client must receive a
  continuous active treatment program (read in docs/domain/sources/ecfr/2026-11-12/42-cfr-483.440.xml:4). The rest
  of subpart I of part 483, and subpart C of part 442, are cited by subpart and not stored, a judgment call under
  decision record 0015. A distinct part of another facility is
  icf-iid-services-in-a-distinct-part. The preamble says a person receiving these services may be medically frail
  (docs/domain/cms-2454-ifc/2026-11094.xml:1418, 91 FR 33382), in which case the exception does not reach them.
  Whether a facility meets the definition, and whether a person received its services, is the agency's
  determination.

### icf-iid-services-in-a-distinct-part

- Rule: Under § 440.150(b), ICF/IID services may be furnished in a distinct part of a facility other than an ICF/IID
  if the distinct part meets all requirements for an ICF/IID, as subpart I of part 483 specifies; is clearly an
  identifiable living unit, such as an entire ward, wing, floor or building; consists of all beds and related
  services in the unit; houses all beneficiaries for whom payment is being made for ICF/IID services; and is
  approved in writing by the survey agency.
- Citation: 42 CFR 440.150(b); eCFR 2026-11-12
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.150.xml:10 "(b) ICF/IID services may be furnished in a distinct part of a facility other than an ICF/IID if the distinct part"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.150.xml:11 "(1) Meets all requirements for an ICF/IID, as specified in subpart I of part 483 of this chapter;"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.150.xml:12 "(2) Is clearly an identifiable living unit, such as an entire ward, wing, floor or building;"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.150.xml:13 "(3) Consists of all beds and related services in the unit;"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.150.xml:14 "(4) Houses all beneficiaries for whom payment is being made for ICF/IID services; and"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.150.xml:15 "(5) Is approved in writing by the survey agency."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, this definition reaches no one through § 435.555
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.555(d)(1); state plan amendment
- Note: Could go either way, so dangerous: a person in an approved ICF/IID wing of a larger facility, told only a
  free-standing ICF/IID counts, may gather proof for a month the State must deem met once they ask, and a person in
  a unit the survey agency has not approved, told it counts, may not meet the requirement unless another paragraph
  reaches the stay. All five conditions apply. The survey agency's written approval is a fact it holds. Whether a
  unit is an approved distinct part is the agency's determination.

### nursing-facility-services-defined

- Rule: Under § 440.155(a), nursing facility services, other than in an institution for mental diseases, means
  services provided in a facility that fully meets the requirements for a State license to provide, on a regular
  basis, health-related services to individuals who do not require hospital care, but whose mental or physical
  condition requires services that are above the level of room and board and can be made available only through
  institutional facilities; and that has been certified to meet the requirements of subpart C of part 442, as
  evidenced by a valid agreement between the Medicaid agency and the facility for providing nursing facility
  services and making payments for services under the plan.
- Citation: 42 CFR 440.155(a); eCFR 2026-11-12
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.155.xml:4 "means services provided in a facility that"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.155.xml:5 "(1) Fully meets the requirements for a State license to provide, on a regular basis, health-related services to individuals who do not require hospital care, but whose mental or physical condition requires services that"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.155.xml:6 "(i) Are above the level of room and board; and"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.155.xml:7 "(ii) Can be made available only through institutional facilities;"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.155.xml:8 "(2) Has been certified to meet the requirements of subpart C of part 442 of this chapter as evidenced by a valid agreement between the Medicaid agency and the facility"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception, and its law licenses the
  facility; where it has not chosen, this definition reaches no one through § 435.555
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.555(d)(1); state plan amendment
- Note: Could go either way, so dangerous: a person in a certified nursing facility for rehabilitation after a fall,
  told only a hospital stay counts, may gather proof for a month the State must deem met once they ask, and a person
  in an assisted living residence, told it is a nursing facility, may not meet the requirement unless another
  paragraph reaches the stay. Both conditions apply. Paragraph (a)(2) ends "; and" (:8), and the next line of the
  stored copy is paragraph (b) (:9), so the copy prints no (a)(3); the row carries the two conditions it prints, a
  judgment call. The license and the certification under subpart C of part 442 are facts the State holds; the
  standards behind them are cited here and not stored, a judgment call under decision record 0015. The services
  also include those in nursing-facility-services-include-religious-and-reservation-facilities, and may include
  those in nursing-facility-services-in-a-distinct-part and nursing-facility-services-in-a-swing-bed-hospital.
  Section 440.155(d), on the transfer of a beneficiary within or between facilities (:21), cannot change whether a
  stay is nursing facility services, so under decision record 0015's first exception it has no row. Whether a
  facility meets the definition, and whether a person received its services, is the agency's determination.

### nursing-facility-services-include-religious-and-reservation-facilities

- Rule: Under § 440.155(b), nursing facility services include services considered appropriate by the State and
  provided by a religious nonmedical institution as § 440.170(b) defines it; or provided by a facility located on an
  Indian reservation that furnishes, on a regular basis, health-related services and is certified by the Secretary
  to meet the standards in subpart E of part 442.
- Citation: 42 CFR 440.155(b); eCFR 2026-11-12
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.155.xml:9 "include services"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.155.xml:10 "(1) Considered appropriate by the State and provided by a religious nonmedical institution as defined in"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.155.xml:11 "(2) Provided by a facility located on an Indian reservation that"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.155.xml:12 "(i) Furnishes, on a regular basis, health-related services; and"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.155.xml:13 "(ii) Is certified by the Secretary to meet the standards in subpart E of part 442 of this chapter."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception, and which services of
  a religious nonmedical institution it considers appropriate; where it has not chosen, services of such an
  institution are not nursing facility services under (b)(1)
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.555(d)(1); state plan amendment
- Note: Could go either way, so dangerous: a person in a certified nursing facility on a reservation, told it does not
  count because it is not State-licensed, may gather proof for a month the State must deem met once they ask, and a
  person in a religious nonmedical institution whose services the State has not considered appropriate, told they
  count, may not meet the requirement. (b)(1) needs both the State's consideration and an institution meeting
  § 440.170(b), which calls it a religious nonmedical health care institution; that definition is
  religious-nonmedical-health-care-institution-defined. (b)(2) needs both conditions. The Secretary's certification
  under subpart E of part 442 is a fact CMS holds; the standards are cited here and not stored, a judgment call
  under decision record 0015. Whether a facility meets either paragraph is the agency's determination.

### nursing-facility-services-in-a-distinct-part

- Rule: Under § 440.155(c), nursing facility services may include services provided in a distinct part, as
  § 483.5(b) defines it, of a facility other than a nursing facility if the distinct part meets all requirements for
  a nursing facility; is an identifiable unit, such as an entire ward or contiguous ward, a wing, floor, or building;
  consists of all beds and related facilities in the unit; houses all beneficiaries for whom payment is being made
  for nursing facility services, except as § 440.155(d) provides; is clearly identified; and is approved in writing
  by the survey agency.
- Citation: 42 CFR 440.155(c); eCFR 2026-11-12
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.155.xml:14 "may include services provided in a distinct part (as defined in"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.155.xml:14 "of a facility other than a nursing facility if the distinct part"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.155.xml:15 "(1) Meets all requirements for a nursing facility;"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.155.xml:16 "(2) Is an identifiable unit, such as an entire ward or contiguous ward, a wing, floor, or building;"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.155.xml:17 "(3) Consists of all beds and related facilities in the unit;"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.155.xml:18 "(4) Houses all beneficiaries for whom payment is being made for nursing facility services, except as provided in paragraph (d) of this section;"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.155.xml:19 "(5) Is clearly identified; and"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.155.xml:20 "(6) Is approved in writing by the survey agency."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception, and whether it includes
  as nursing facility services those a distinct part provides; where it has not chosen, this paragraph reaches no stay
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.555(d)(1); state plan amendment
- Note: Could go either way, so dangerous: a person in an approved nursing unit of a hospital, told only a
  free-standing nursing facility counts, may gather proof for a month the State must deem met once they ask, and a
  person in a unit the survey agency has not approved, told it counts, may not meet the requirement. "May include"
  and § 440.155(d)'s "If a State includes as nursing facility services those services provided by a distinct part"
  (docs/domain/sources/ecfr/2026-11-12/42-cfr-440.155.xml:21) make it the State's choice. All six conditions apply.
  The paragraph twice names "§ 483.5(b)", but § 483.5 as of 2026-11-12 letters no paragraphs: it opens "As used in
  this subpart, the following definitions apply:" (docs/domain/sources/ecfr/2026-11-12/42-cfr-483.5.xml:4) and
  defines distinct part as one of its definitions, "A distinct part SNF or NF is physically distinguishable from the
  larger institution or institutional complex that houses it" (:15), with its requirements at :16 to :28, among them
  that CMS determine whether a unit may be considered a distinct part (:26). That the cross-reference means this
  definition is an inference; § 483.5's own definition of facility also names "paragraph (b) of this section"
  (:30). Under decision record 0015 the definition is stored and cited here and has no row, since the survey
  agency's written approval of (c)(6) and CMS's approval are facts they hold. Whether a unit is an approved
  distinct part is the agency's determination.

### nursing-facility-services-in-a-swing-bed-hospital

- Rule: Under § 440.155(e), nursing facility services may include services provided in a swing-bed hospital that has
  an approval to furnish nursing facility services.
- Citation: 42 CFR 440.155(e); eCFR 2026-11-12
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.155.xml:22 "(e) Nursing facility services may include services provided in a swing-bed hospital that has an approval to furnish nursing facility services."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception, and whether its nursing
  facility services include those of a swing-bed hospital; where it has not chosen, this paragraph reaches no stay
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.555(d)(1); state plan amendment
- Note: Could go either way, so dangerous: a person moved to a swing bed in a small hospital for nursing care, told
  the stay ended when hospital care did, may gather proof for a month the State must deem met once they ask, and a
  person in a hospital without a swing-bed approval, told any hospital bed for nursing care counts, may not meet
  the requirement unless another paragraph reaches the stay. Such services are not inpatient hospital services
  (docs/domain/sources/ecfr/2026-11-12/42-cfr-440.10.xml:12) and, in a critical access hospital, not inpatient CAH
  services (docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:57), so this paragraph is where they may be
  reached. "May include" is read as the State's choice, as in nursing-facility-services-in-a-distinct-part; that
  reading is an inference. The swing-bed approval is a fact CMS holds. Whether a hospital has the approval, and
  whether a person received its services, is the agency's determination.

### religious-nonmedical-health-care-institution-defined

- Rule: Under § 440.170(b), services furnished in a religious nonmedical health care institution are services
  furnished in an institution that is described in section 501(c)(3) of the Internal Revenue Code of 1986 and exempt
  from taxes under section 501(a); is lawfully operated under all applicable Federal, State, and local laws and
  regulations; furnishes only nonmedical nursing items and services to patients who choose to rely solely upon a
  religious method of healing and for whom accepting medical health services would be inconsistent with their
  religious beliefs; furnishes nonmedical items and services exclusively through nonmedical nursing personnel
  experienced in caring for the physical needs of nonmedical patients; furnishes them to inpatients on a 24-hour
  basis; does not furnish, on the basis of its religious beliefs, medical items and services for its patients; is
  not owned by, is not under common ownership with, or does not have an ownership interest of 5 percent or more in,
  a provider of medical treatment or services and is not affiliated with a provider of medical treatment or
  services or with an individual who has an ownership interest or 5 percent or more in a provider of medical
  treatment or services, permissible affiliations being described in § 440.170(c); has in effect a utilization
  review plan that provides for the review of admissions to the institution, duration of stays, cases of continuous
  extended duration, and items and services furnished by the institution, requires that the reviews be made by a
  committee of the institution that included the individuals responsible for overall administration and for
  supervision of nursing personnel at the institution, provides that records be maintained of the meetings,
  decisions, and actions of the utilization review committee, and meets other requirements as CMS finds necessary
  to establish an effective utilization review plan; provides information CMS may require to implement section 1821
  of the Act; and meets the conditions of participation in part 403, subpart G.
- Citation: 42 CFR 440.170(b); eCFR 2026-11-12
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:30 "Services furnished in a religious nonmedical health care institution are services furnished in an institution that:"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:31 "(1) Is an institution that is described in (c)(3) of section 501 of the Internal Revenue Code of 1986 and is exempt from taxes under section 501(a) of that section."
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:32 "(2) Is lawfully operated under all applicable Federal, State, and local laws and regulations."
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:33 "(3) Furnishes only nonmedical nursing items and services to patients who choose to rely solely upon a religious method of healing"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:34 "(4) Furnishes nonmedical items and services exclusively through nonmedical nursing personnel"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:35 "(5) Furnishes these nonmedical items and services to inpatients on a 24-hour basis."
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:36 "(6) Does not furnish, on the basis of its religious beliefs, through its personnel or otherwise, medical items and services"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:37 "(7) Is not owned by, is not under common ownership with, or does not have an ownership interest of 5 percent or more in, a provider of medical treatment or services"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:37 "and is not affiliated with a provider of medical treatment or services or with an individual who has an ownership interest or 5 percent or more in a provider of medical treatment or services. Permissible affiliations are described in paragraph (c) of this section."
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:38 "(8) Has in effect a utilization review plan that meets the following criteria:"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:39 "(i) Provides for the review of admissions to the institution, duration of stays, cases of continuous extended duration, and items and services furnished by the institution."
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:40 "(ii) Requires that the reviews be made by a committee of the institution that included the individuals responsible for overall administration and for supervision of nursing personnel at the institution."
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:41 "(iii) Provides that records be maintained of the meetings, decisions, and actions of the utilization review committee."
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:42 "(iv) Meets other requirements as CMS finds necessary to establish an effective utilization review plan."
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:43 "(9) Provides information CMS may require to implement section 1821 of the Act"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:44 "These requirements are the conditions of participation found at part 403, subpart G of this chapter."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception, and, under
  § 440.155(b)(1), which of these services it considers appropriate; where it has not chosen, this definition
  reaches no one through § 435.555
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.555(d)(1); state plan amendment
- Note: Could go either way, so dangerous: a person in a religious nonmedical institution the State has considered
  appropriate, told only medical care counts, may gather proof for a month the State must deem met once they ask,
  and a person in a faith-based residence that does not meet every condition, told it counts, may not meet the
  requirement. All ten conditions apply. § 440.155(b)(1) names the institution as a "religious nonmedical
  institution as defined in" § 440.170(b) (docs/domain/sources/ecfr/2026-11-12/42-cfr-440.155.xml:10), which is how
  this definition is brought in. The paragraph's "inpatients" (:35) is as inpatient-defined-24-hours gives it, by
  § 435.555(d)(1)(iii). The utilization review criteria of (b)(8) are at :39 to :42. The second clause of (b)(7)
  prints "an ownership interest or 5 percent or more" (:37), where its first says "of 5 percent or more", and the
  Rule keeps the printed words. The permissible affiliations of § 440.170(c) (:45 to :48), which fill in (b)(7), are
  religious-nonmedical-institution-permissible-affiliations. The tax exemption is a fact the IRS publishes, and the
  conditions of participation in part 403, subpart G, are a certification CMS holds; each is cited here and has no
  row, a judgment call under decision record 0015. Whether an institution meets the definition is the agency's
  determination.

### religious-nonmedical-institution-permissible-affiliations

- Rule: Under § 440.170(c), an affiliation is permissible for purposes of § 440.170(b)(7) if it is between one of the
  following: an individual serving as an uncompensated director, trustee, officer, or other member of the governing
  body of a religious nonmedical health care institution and a provider of medical treatment or services; an
  individual who is a director, trustee, officer, employee, or staff member of a religious nonmedical health care
  institution and another individual, with whom he or she has a family relationship, who is affiliated with (or has
  an ownership interest in) a provider of medical treatment or services; or the religious nonmedical health care
  institution and an individual or entity furnishing goods or services as a vendor to both providers of medical
  treatment or services and religious nonmedical health care institutions.
- Citation: 42 CFR 440.170(c); eCFR 2026-11-12
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:45 "An affiliation is permissible for purposes of paragraph (b)(7) of this section if it is between one of the following:"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:46 "(1) An individual serving as an uncompensated director, trustee, officer, or other member of the governing body of an RNHCI and a provider of medical treatment or services."
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:47 "(2) An individual who is a director, trustee, officer, employee, or staff member of an RNHCI and an another individual, with whom he or she has a family relationship, who is affiliated with (or has an ownership interest in) a provider of medical treatment or services."
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:48 "(3) The RNHCI and an individual or entity furnishing goods or services as a vendor to both providers of medical treatment or services and RNHCIs."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception, and, under
  § 440.155(b)(1), which services of a religious nonmedical institution it considers appropriate; where it has not
  chosen, this paragraph reaches no one through § 435.555
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.555(d)(1); state plan amendment
- Note: Could go either way, so dangerous: a person in a religious nonmedical institution whose unpaid board member
  also sits on a hospital's board, told the tie bars the institution, may gather proof for a month the State must
  deem met once they ask, and a person in an institution tied to a provider of medical treatment in a way none of
  the three affiliations covers, told it counts, may not meet the requirement. § 440.170(b)(7) brings this paragraph
  in, "Permissible affiliations are described in paragraph (c) of this section" (:37), and
  religious-nonmedical-health-care-institution-defined holds (b)(7). The paragraph writes RNHCI, which the Rule
  spells out as religious nonmedical health care institution, the term of § 440.170(b) (:30). "Between one of the
  following" makes the three affiliations alternatives, and none needs another; that reading follows the opening
  words. (2) prints "an another individual" (:47), and the Rule drops the "an". Whether an affiliation is
  permissible, and whether an institution meets the definition, is the agency's determination.

### inpatient-psychiatric-services-under-21-defined

- Rule: Under § 440.160, inpatient psychiatric services for individuals under age 21 means services that are provided
  under the direction of a physician; are provided by a psychiatric hospital that undergoes a State survey to
  determine whether it meets the requirements for participation in Medicare as a psychiatric hospital, as § 482.60
  specifies, or is accredited by a national organization whose psychiatric hospital accrediting program CMS has
  approved, or by a hospital with an inpatient psychiatric program that undergoes a State survey to determine whether
  it meets the requirements for participation in Medicare as a hospital, as part 482 specifies, or is accredited by a
  national accrediting organization whose hospital accrediting program CMS has approved; or by a psychiatric facility
  accredited by the Joint Commission on Accreditation of Healthcare Organizations, the Council on Accreditation of
  Services for Families and Children, the Commission on Accreditation of Rehabilitation Facilities, or any other
  accrediting organization with comparable standards that is recognized by the State; and meet the requirements in
  § 441.151.
- Citation: 42 CFR 440.160; eCFR 2026-11-12
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.160.xml:4 "means services that"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.160.xml:5 "(a) Are provided under the direction of a physician;"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.160.xml:6 "(b) Are provided by"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.160.xml:7 "(1) A psychiatric hospital that undergoes a State survey to determine whether the hospital meets the requirements for participation in Medicare as a psychiatric hospital"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.160.xml:7 "or a hospital with an inpatient psychiatric program that undergoes a State survey"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.160.xml:8 "or by any other accrediting organization, with comparable standards, that is recognized by the State."
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.160.xml:9 "(c) Meet the requirements in"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception, and which other
  accrediting organizations it recognizes; where it has not chosen, a facility that only an unrecognized organization
  accredits does not meet (b)(2)
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.555(d)(1); state plan amendment
- Note: Could go either way, so dangerous: a 20-year-old in an accredited psychiatric residential facility, told only
  a hospital counts, may gather proof for a month the State must deem met once they ask, and a 20-year-old in an
  unaccredited program, told it counts, may not meet the requirement unless another paragraph reaches the stay.
  (a), (b) and (c) all apply, (c) being under-21-psychiatric-services-meet-441-151. (b)(1) ends with a full stop and
  (b)(2) follows with no "or"; reading them as alternatives under "Are provided by" (:6) is an inference. An
  applicable individual is at least 19 (docs/domain/cms-2454-ifc/2026-11094.xml:3512 "At least 19 and under 65 years
  of age"), so this definition reaches people of 19 and 20, and of 21 under § 441.151(a)(3). For older people,
  § 435.555(d)(1)(i) names inpatient psychiatric hospital services with no definition, as
  hospital-nursing-facility-icf-or-psychiatric-stay-is-a-hardship-event sets out. The State survey, Medicare
  participation under § 482.60 or part 482, and accreditation are facts about the facility. Under decision record
  0015, § 482.60, the special provisions applying to psychiatric hospitals, is stored and cited here and has no row
  (read in docs/domain/sources/ecfr/2026-11-12/42-cfr-482.60.xml:3 to :8). The rest of part 482 and the accrediting
  standards are cited and not stored, a judgment call under decision record 0015. Whether a facility meets the
  definition, and whether a person received its services, is the agency's determination.

### under-21-psychiatric-services-meet-441-151

- Rule: Under § 441.151(a), inpatient psychiatric services for individuals under age 21 must be provided under the
  direction of a physician; provided by a hospital as § 440.160(b)(1) also describes it, or by a psychiatric facility
  that is not a hospital and is accredited by the Joint Commission on Accreditation of Healthcare Organizations, the
  Commission on Accreditation of Rehabilitation Facilities, the Council on Accreditation of Services for Families and
  Children, or any other accrediting organization with comparable standards that is recognized by the State;
  provided before the individual reaches age 21, or, if the individual was receiving the services immediately before
  reaching 21, before the earlier of the date the individual no longer requires the services or the date the
  individual reaches 22; and certified in writing to be necessary in the setting in which the services will be
  provided, or are being provided in emergency circumstances, in accordance with § 441.152. Under § 441.151(b), those
  furnished in a psychiatric residential treatment facility as § 483.352 defines it must satisfy all requirements in
  subpart G of part 483 governing the use of restraint and seclusion.
- Citation: 42 CFR 441.151(a) and (b); eCFR 2026-11-12
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-441.151.xml:4 "(a) Inpatient psychiatric services for individuals under age 21 must be:"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-441.151.xml:5 "(1) Provided under the direction of a physician;"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-441.151.xml:7 "(i) A psychiatric hospital that undergoes a State survey"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-441.151.xml:8 "(ii) A psychiatric facility that is not a hospital and is accredited by"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-441.151.xml:8 "or by any other accrediting organization with comparable standards that is recognized by the State."
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-441.151.xml:9 "(3) Provided before the individual reaches age 21, or, if the individual was receiving the services immediately before he or she reached age 21, before the earlier of the following"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-441.151.xml:10 "(i) The date the individual no longer requires the services; or"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-441.151.xml:11 "(ii) The date the individual reaches 22; and"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-441.151.xml:12 "(4) Certified in writing to be necessary in the setting in which the services will be provided (or are being provided in emergency circumstances) in accordance with"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-441.151.xml:13 "must satisfy all requirements in subpart G of part 483 of this chapter governing the use of restraint and seclusion."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception, and which other
  accrediting organizations it recognizes; where it has not chosen, a facility that only an unrecognized organization
  accredits does not meet (a)(2)(ii)
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.555(d)(1); state plan amendment
- Note: Could go either way, so dangerous: a person who turned 21 during a psychiatric stay that began before, told
  the stay stopped counting at 21, may gather proof for a month the State must deem met once they ask, and a
  person of 21 admitted after their birthday, told under-21 services reach them, may not meet the requirement unless
  another paragraph reaches the stay. All four conditions of (a) apply, joined by "and" (:11). § 440.160(c) brings
  this section in, as inpatient-psychiatric-services-under-21-defined says. A person who reaches 22, or no longer
  requires the services, is past (a)(3); for them, § 435.555(d)(1)(i)'s inpatient psychiatric hospital services
  have no definition, as hospital-nursing-facility-icf-or-psychiatric-stay-is-a-hardship-event sets out. The
  written certification of need under § 441.152, the restraint and seclusion requirements of subpart G of part 483,
  and the survey and accreditation are facts about the facility or the stay. Under decision record 0015, § 441.152
  is stored and cited here and has no row: it says a team specified in § 441.154 must certify the need for the
  services (read in docs/domain/sources/ecfr/2026-11-12/42-cfr-441.152.xml:4 to :7). Section 483.352, the
  definitions of subpart G, is stored too, and its definition of a psychiatric residential treatment facility,
  which (b) brings in, is psychiatric-residential-treatment-facility-defined. The rest of subpart G of part 483 is
  cited by subpart and not stored, a judgment call under decision record 0015. Whether services meet the section,
  and whether a person received them, is the agency's determination.

### psychiatric-residential-treatment-facility-defined

- Rule: Under § 483.352, for purposes of subpart G of part 483, a Psychiatric Residential Treatment Facility means a
  facility other than a hospital, that provides psychiatric services, as described in subpart D of part 441, to
  individuals under age 21, in an inpatient setting.
- Citation: 42 CFR 483.352, definition of Psychiatric Residential Treatment Facility; eCFR 2026-11-12
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-483.352.xml:4 "For purposes of this subpart, the following definitions apply:"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-483.352.xml:14 "means a facility other than a hospital, that provides psychiatric services, as described in subpart D of part 441 of this chapter, to individuals under age 21, in an inpatient setting."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, this definition reaches no one through § 435.555
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.555(d)(1); state plan amendment
- Note: Could go either way, so dangerous: a person of 20 in a hospital's inpatient psychiatric program, told it is
  a psychiatric residential treatment facility whose services count only if subpart G of part 483 is met, may
  gather proof for a month the State must deem met once they ask, and a person of 20 in a residential program that
  is not a hospital, told it is no such facility, may count on services that meet § 441.151 only if subpart G's
  requirements on restraint and seclusion are satisfied, and not meet the requirement. § 441.151(b) brings this
  definition in, "furnished in a psychiatric residential treatment facility as defined in § 483.352 of this
  chapter" (docs/domain/sources/ecfr/2026-11-12/42-cfr-441.151.xml:13), as under-21-psychiatric-services-meet-441-151
  sets out, and under decision record 0015 a definition brought in by "as defined in" has a row. The definition
  applies "For purposes of this subpart" (:4), subpart G of part 483, and it leaves out a hospital. The section's
  other definitions (:5 to :13 and :15 to :19) are terms of subpart G's requirements on restraint and seclusion,
  which are cited by subpart and not stored, and they have no row. Subpart D of part 441, which the definition
  names, stays cited by subpart; its §§ 441.151 and 441.152 are stored, as under-21-psychiatric-services-meet-441-151
  says. Whether a facility meets the definition is the agency's determination.

### emergency-hospital-services-defined

- Rule: Under § 440.170(e), emergency hospital services means services that are necessary to prevent the death or
  serious impairment of the health of a beneficiary; and, because of the threat to the life or health of the
  beneficiary, necessitate the use of the most accessible hospital available that is equipped to furnish the
  services, even if the hospital does not currently meet the conditions for participation under Medicare or the
  definitions of inpatient or outpatient hospital services under §§ 440.10 and 440.20.
- Citation: 42 CFR 440.170(e); eCFR 2026-11-12
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:50 "means services that"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:51 "(1) Are necessary to prevent the death or serious impairment of the health of a beneficiary; and"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:52 "(2) Because of the threat to the life or health of the beneficiary necessitate the use of the most accessible hospital available that is equipped to furnish the services, even if the hospital does not currently meet"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:53 "(i) The conditions for participation under Medicare; or"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:54 "(ii) The definitions of inpatient or outpatient hospital services under"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, this definition reaches no one through § 435.555
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.555(d)(1); state plan amendment
- Note: Could go either way, so dangerous: a person taken in an emergency to the nearest hospital, which is not
  Medicare-certified, and admitted, told the stay does not count, may gather proof for a month the State must deem
  met once they ask, and a person who chose a distant hospital for a planned stay, told this definition reaches it,
  may not meet the requirement unless another paragraph reaches the stay. Both conditions apply. Only inpatient
  services count under § 435.555(d)(1)(ii)(B), as emergency-hospital-stay-is-a-hardship-event says. §§ 440.10 and
  440.20 are named only as definitions the hospital need not meet, so they cannot narrow this one, and under
  decision record 0015's first exception § 440.20 has no row. The section's heading is "Any other medical care or
  remedial care recognized under State law and specified by the Secretary" (:3). Whether services were necessary
  in an emergency is the agency's determination.

### critical-access-hospital-services-defined

- Rule: Under § 440.170(g), critical access hospital (CAH) services means services that are furnished by a provider
  that meets the requirements for participation in Medicare as a CAH, under subpart F of part 485, and that are of a
  type that would be paid for by Medicare when furnished to a Medicare beneficiary. Inpatient CAH services do not
  include nursing facility services furnished by a CAH with a swing-bed approval.
- Citation: 42 CFR 440.170(g); eCFR 2026-11-12
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:56 "CAH services means services that (i) are furnished by a provider that meet the requirements for participation in Medicare as a CAH"
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:56 "and (ii) are of a type that would be paid for by Medicare when furnished to a Medicare beneficiary."
- Source: docs/domain/sources/ecfr/2026-11-12/42-cfr-440.170.xml:57 "(2) Inpatient CAH services do not include nursing facility services furnished by a CAH with a swing-bed approval."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, this definition reaches no one through § 435.555
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.555(d)(1); state plan amendment
- Note: Could go either way, so dangerous: a person admitted to a critical access hospital, told only a full hospital
  counts, may gather proof for a month the State must deem met once they ask, and a person in a CAH's swing bed for
  nursing care, told it is an inpatient CAH stay, may not meet the requirement where the State's nursing facility
  services do not include swing beds, the one way such care is reached, in
  nursing-facility-services-in-a-swing-bed-hospital. Both conditions of (g)(1) apply. Medicare
  participation under subpart F of part 485 and the swing-bed approval are facts CMS holds, cited here and not
  stored. Which services are "of a type that would be paid for by Medicare" (:56) is cited here and has no row: the
  paragraph points to what Medicare would pay for and names no provision, and the owner decided on 2026-11-14 that
  a provision a topic only points to is cited in a row's Note and gets no rows of its own, a call recorded in the
  delivery plan's Standing constraints (docs/epics/0001-policy-corpus/delivery-plan.md). Whether services meet the
  definition is the agency's determination.

### institution-for-mental-diseases-defined

- Rule: 42 CFR 435.1010 gives its definitions for purposes of FFP. Under it, an institution for mental diseases means
  a hospital, nursing facility, or other institution of more than 16 beds that is primarily engaged in providing
  diagnosis, treatment or care of persons with mental diseases, including medical attention, nursing care and
  related services. Whether an institution is one is determined by its overall character as that of a facility
  established and maintained primarily for the care and treatment of individuals with mental diseases, whether or
  not it is licensed as such. An institution for Individuals with Intellectual Disabilities is not an institution
  for mental diseases.
- Citation: 42 CFR 435.1010, definition of institution for mental diseases; eCFR 2026-11-10; SSA 1905(i); 42 U.S.C.
  1396d(i)
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:4 "For purposes of FFP, the following definitions apply:"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:15 "means a hospital, nursing facility, or other institution of more than 16 beds that is primarily engaged in providing diagnosis, treatment or care of persons with mental diseases, including medical attention, nursing care and related services."
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:15 "Whether an institution is an institution for mental diseases is determined by its overall character as that of a facility established and maintained primarily for the care and treatment of individuals with mental diseases, whether or not it is licensed as such."
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:15 "An institution for Individuals with Intellectual Disabilities is not an institution for mental diseases."
- Source: docs/domain/sources/govinfo/42-usc-1396d-2024-edition-2026-11-14.html:111 "means a hospital, nursing facility, or other institution of more than 16 beds, that is primarily engaged in providing diagnosis, treatment, or care of persons with mental diseases, including medical attention, nursing care, and related services."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, this definition reaches no one through § 435.555
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.555(d)(1); state plan amendment
- Note: Could go either way, so dangerous: a person admitted to a psychiatric hospital of 40 beds that Medicaid does
  not pay for, told it is not an institution for mental diseases because it is not licensed as one, may gather
  proof for a month the State must deem met once they ask, and a person in a residential program of 12 beds, told
  it is one, may not meet the requirement unless another paragraph reaches the stay. § 435.555(d)(1)(ii)(C) cites
  no definition; the preamble gives the statute's, section 1905(i) of the Act
  (docs/domain/cms-2454-ifc/2026-11094.xml:1419, 91 FR 33382), whose words the first sentence of § 435.1010's
  repeats, and § 435.1010 adds the other two. That the rule uses § 435.1010's definition is an inference; the two
  agree on everything the statute says. The second sentence's "institution" and the first's "other institution" are
  as institution-defined gives it, which increment 2.3a wrote, and under decision record 0015 it has no row here:
  docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:14 "means an establishment that furnishes". The
  institution the last sentence leaves out is
  institution-for-individuals-with-intellectual-disabilities-defined, by inference, since that definition names
  "Institution for Individuals with Intellectual Disabilities or persons with related conditions" (:16). Inpatient
  hospital services, nursing facility services and ICF/IID services exclude services in an institution for mental
  diseases (:1419), so a stay there is reached by institution-for-mental-diseases-stay-is-a-hardship-event, or, for
  a person under 21 or 22, by inpatient-psychiatric-services-under-21-defined. Whether a place is an institution
  for mental diseases is the agency's determination.

### institution-for-individuals-with-intellectual-disabilities-defined

- Rule: 42 CFR 435.1010 gives its definitions for purposes of FFP. Under it, an institution for Individuals with
  Intellectual Disabilities or persons with related conditions means an institution, or distinct part of an
  institution, that is primarily for the diagnosis, treatment, or rehabilitation of Individuals with Intellectual
  Disabilities or persons with related conditions; and provides, in a protected residential setting, ongoing
  evaluation, planning, 24-hour supervision, coordination, and integration of health or rehabilitative services to
  help each individual function at their greatest ability.
- Citation: 42 CFR 435.1010, definition of institution for Individuals with Intellectual Disabilities or persons with
  related conditions; eCFR 2026-11-10
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:4 "For purposes of FFP, the following definitions apply:"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:16 "means an institution (or distinct part of an institution) that"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:17 "(a) Is primarily for the diagnosis, treatment, or rehabilitation of Individuals with Intellectual Disabilities or persons with related conditions; and"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:18 "(b) Provides, in a protected residential setting, ongoing evaluation, planning, 24-hour supervision, coordination, and integration of health or rehabilitative services to help each individual function at his greatest ability."
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, this definition reaches no one through § 435.555
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.555(d)(1); state plan amendment
- Note: Could go either way, so dangerous: a person in an institution for people with intellectual disabilities,
  told it is an institution for mental diseases, may count on the wrong paragraph and, if the stay is not ICF/IID
  services, not meet the requirement, and a person told such an institution never counts may gather proof for a
  month the State must deem met once they ask, where the stay is ICF/IID services. The definition matters here
  because the definition of institution for mental diseases leaves such an institution out, as
  institution-for-mental-diseases-defined says. Both conditions apply. Its "institution" is as institution-defined
  gives it, increment 2.3a's row, under decision record 0015's third exception. Persons with related conditions
  are as persons-with-related-conditions-defined gives them. The ICF/IID services that § 435.555(d)(1)(i) names are
  icf-iid-services-defined. Whether a place is such an institution is the agency's determination.

### persons-with-related-conditions-defined

- Rule: 42 CFR 435.1010 gives its definitions for purposes of FFP. Under it, persons with related conditions means
  individuals who have a severe, chronic disability that meets all of these conditions: it is attributable to
  cerebral palsy or epilepsy, or to any other condition, other than mental illness, found to be closely related to
  Intellectual Disability because it results in impairment of general intellectual functioning or adaptive behavior
  similar to that of persons with Intellectual Disability and requires similar treatment or services; it is
  manifested before the person reaches age 22; it is likely to continue indefinitely; and it results in
  substantial functional limitations in three or more of these areas of major life activity: self-care,
  understanding and use of language, learning, mobility, self-direction, and capacity for independent living.
- Citation: 42 CFR 435.1010, definition of persons with related conditions; eCFR 2026-11-10
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:4 "For purposes of FFP, the following definitions apply:"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:27 "means individuals who have a severe, chronic disability that meets all of the following conditions:"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:29 "(1) Cerebral palsy or epilepsy; or"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:30 "(2) Any other condition, other than mental illness, found to be closely related to Intellectual Disability"
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:31 "(b) It is manifested before the person reaches age 22."
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:32 "(c) It is likely to continue indefinitely."
- Source: docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:33 "(d) It results in substantial functional limitations in three or more of the following areas of major life activity:"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, this definition reaches no one through § 435.555
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.555(d)(1); state plan amendment
- Note: Could go either way, so dangerous: a person with cerebral palsy since childhood in an ICF/IID, told the
  facility serves only people with intellectual disability, may gather proof for a month the State must deem met
  once they ask, and a person whose disability began at 30, told they are a person with a related condition, may
  not meet the requirement unless another paragraph reaches the stay. All four conditions apply, and mental illness
  is not a related condition. The stored text of (a)(2) says "similar to that of mentally retarded persons" (:30),
  which the Rule gives in the words the rest of the section uses. The areas of major life activity are :34 to :39.
  The term is used by icf-iid-services-defined, through § 440.150(a)(2), and by
  institution-for-individuals-with-intellectual-disabilities-defined. Whether a person has a related condition is
  the agency's determination.

### incident-period-defined

- Rule: In FEMA's disaster assistance regulations, where all definitions in the Stafford Act and in 44 CFR 206.2
  apply, the incident period is the time interval during which the disaster-causing incident occurs. The incident
  period will be established by FEMA in the FEMA-State Agreement and published in the Federal Register.
- Citation: 44 CFR 206.32 introductory text and (f); eCFR 2026-11-12
- Source: docs/domain/sources/ecfr/2026-11-12/44-cfr-206.32.xml:4 "All definitions in the Stafford Act and in § 206.2 apply. In addition, the following definitions apply:"
- Source: docs/domain/sources/ecfr/2026-11-12/44-cfr-206.32.xml:10 "The time interval during which the disaster-causing incident occurs."
- Source: docs/domain/sources/ecfr/2026-11-12/44-cfr-206.32.xml:10 "The incident period will be established by FEMA in the FEMA-State Agreement and published in the"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, no incident period deems a month met
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: eCFR amendment; final rule: a change to 42 CFR 435.555(d)(2)(iv); state plan amendment
- Note: Could go either way, so dangerous: a person told the incident period is the time FEMA gives aid, which may
  run for months or years, may not meet the requirement in a later month no extension covers, and a person told it
  begins on the day of the declaration may gather proof for an earlier month the State must deem met. 42 CFR
  435.555(d)(2)(iv) uses "incident period" (docs/domain/cms-2454-ifc/2026-11094.xml:3766) and cites no definition;
  the preamble reads FEMA's term into it, saying a declaration identifies the "incident period" during which the
  disaster-causing event occurred and that FEMA designates it (:1527, :1530, 91 FR 33385). Reading this definition
  into § 435.555(d)(2)(iv) rests on the preamble, an inference. The dates of an incident period are a fact FEMA
  publishes in the Federal Register, so under decision record 0015 the definitions it uses, the incident of
  § 206.32(e) (44-cfr-206.32.xml:9) and § 206.2's major disaster and emergency (stored, read in
  docs/domain/sources/ecfr/2026-11-12/44-cfr-206.2.xml:24 and :13), are cited here and not rowed. The
  second sentence of (f), that no Federal assistance is approved unless the damage resulted from the incident in
  the incident period, is about FEMA's aid and cannot change a person's month, so it has no row (decision record
  0015). The preamble's account rests on a Congressional Research Service product at its footnote 94 (:1538), a
  secondary source, not stored. The row this definition serves is
  stafford-act-exception-lasts-through-the-incident-period.

### hardship-stay-or-travel-verified-first-from-reliable-information

- Rule: States that elect to provide an optional exception for short-term hardships under § 435.555 must attempt to
  use reliable information available to the State before seeking additional information from the individual to
  verify whether, for part or all of a month for which an applicable individual is required to demonstrate community
  engagement, the applicable individual received care specified at § 435.555(d)(1), or the applicable individual or
  their dependent had to travel outside of their community of residence for an extended period of time to receive
  medical services specified at § 435.555(d)(4).
- Citation: 42 CFR 435.557(g)(2) introductory text and (g)(2)(i); 91 FR 39030
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:120 "Verification of mandatory and optional exceptions."
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:123 "(2) States that elect to provide an optional exception for short-term hardships under"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:124 "(i) Attempt to use reliable information available to the State before seeking additional information from the individual to verify whether, for part or all of a month for which an applicable individual is required to demonstrate community engagement, the applicable individual received care specified at"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:124 "or the applicable individual or their dependent had to travel outside of their community of residence for an extended period of time to receive medical services specified at"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception; where it has not
  chosen, there is no hardship exception to verify
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment
- Note: Could go either way, so dangerous: a person who asked for the exception after a hospital stay, told the
  State will find everything itself, may not answer a request for more and may lose the month, and a person told
  they must send discharge papers with the request may gather documents the State's own claims data would show.
  § 435.557(a) defines reliable information available to the State:
  docs/domain/sources/federal-register/C1-2026-11094.xml:29 "information necessary for determining eligibility to
  which the agency has access or should have access including, but not limited to:", and its list includes claims
  adjudicated in the preceding 12 months and encounter data for the preceding 12 months (:37, :38). Where there is
  no such information, or it is not reasonably compatible with what the individual gave, § 435.557(b)(2) has the
  agency seek more from the individual, as mandatory-exception-verified-as-paragraph-b2-says quotes. The preamble
  says States may not have claims data, or it may lag (docs/domain/cms-2454-ifc/2026-11094.xml:2001,
  91 FR 33409), and for travel, that the State must first try to verify the condition and the services, with where
  and when they were received (:2004). Verification in general, § 435.557(a) to (c), is increment 2.6a's. The
  request itself is still needed (hardship-event-for-part-of-a-month-subject-to-request). Line 124 is on 91 FR
  39030, between the page markers on lines 100 and 147. Whether a person received the care or had to travel is the
  agency's determination.

### county-hardship-exception-applied-automatically

- Rule: States that elect to provide an optional exception for short-term hardships under § 435.555 must apply an
  automatic short-term hardship exception to applicable individuals if, for part or all of a month for which they
  are required to demonstrate community engagement, they reside in a county or equivalent unit of local government
  in which there exists an emergency or disaster as § 435.555(d)(2) specifies, or for which the Secretary has
  approved an unemployment-based short-term hardship exception as § 435.555(d)(3) specifies, without requesting any
  additional information from them. The person shows nothing. For an emergency under the National Emergencies Act,
  the exception exists when the emergency affects the ability of applicable individuals to demonstrate community
  engagement in the area (§ 435.555(d)(2)(i)), and CMS reviews the State's use of it (§ 435.555(d)(2)(iii)).
- Citation: 42 CFR 435.557(g)(2) introductory text and (g)(2)(ii); 42 CFR 435.555(d)(2)(i) and (iii); 91 FR 39030;
  91 FR 33473
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:123 "(2) States that elect to provide an optional exception for short-term hardships under"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:125 "(ii) Apply an automatic short-term hardship exception to applicable individuals if, for part or all of a month for which such applicable individuals are required to demonstrate community engagement, the individuals reside in a county or equivalent unit of local government in which there exists an emergency or disaster as specified at"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:125 "or for which the Secretary has approved an unemployment-based short-term hardship exception as specified at"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:125 "without requesting any additional information from such applicable individuals."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3759 "exists when the emergency affects the ability of applicable individuals to demonstrate community engagement in a particular county or other equivalent unit of local government, or multiple counties, or statewide."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3762 "CMS will review States' use and implementation of a short-term hardship exception based on an emergency declared pursuant to the National Emergencies Act"
- Tier: regulation
- State election: yes; the state chooses whether to provide the short-term hardship exception and whether to request
  the unemployment exception; where it has not chosen, no county exception applies
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment; court ruling
- Note: This row carries the research finding L8-19, "automatic county hardship needs no information or impact
  test" (docs/domain/research/2026-10-16-policy/ledger.md:127). The person gives no information, but for a national
  emergency the test of effect in § 435.555(d)(2)(i) still applies, so the delivery plan's words for this row,
  corrected on 2026-11-13, name (d)(2)(i) and (d)(2)(iii). The rule does not say who decides whether an emergency
  affects the ability of applicable individuals, beyond the State's notice of its plan to CMS and CMS's review of
  its use (docs/domain/cms-2454-ifc/2026-11094.xml:3761, :3762), and any reading of who decides is an inference.
  Whether that test is within the statute's event is the open question "Is the test of an emergency's effect in
  42 CFR 435.555(d)(2)(i) within the statute's event?" in docs/domain/open-questions.md, as
  national-emergency-must-affect-ability-to-meet-the-requirement sets out. Could go either way, so dangerous: a person
  in a declared disaster county, told they must prove the disaster kept them from working, may gather proof the
  State cannot ask for, and a person told every national emergency excepts everyone in the State may not meet the
  requirement in a month no exception reaches. The preamble says the State deems all applicable individuals in the
  affected areas to have demonstrated community engagement for the relevant months, without a request,
  verification from them or "any evaluation of the extent to which any such applicable individuals are affected by
  the circumstances" (docs/domain/cms-2454-ifc/2026-11094.xml:1580 and :1582, 91 FR 33386-33387), and that States
  must store and be able to produce records supporting verification of the emergency, disaster or unemployment rate
  for an audit or other review (:2011, 91 FR 33410). The same passage of the preamble speaks of areas in which
  "CMS has approved the designation" for a national emergency (:1580), which the open question "Must CMS approve a
  State's short-term hardship exception for a national emergency before the State applies it?" in
  docs/domain/open-questions.md takes up. The events are
  declared-emergency-or-disaster-in-the-county-is-a-hardship-event and high-unemployment-county-is-a-hardship-event,
  and no-request-needed-for-county-hardship-events bars a request.
  Line 125 is on 91 FR 39030. Whether a person resides in such a county is the agency's determination.

### undue-hardship-is-more-than-inconvenience

- Rule: The State Medicaid Manual says that, for the undue hardship exceptions to the transfer of assets and trust
  provisions, undue hardship exists when applying those provisions would deprive the individual of medical care such
  that their health or their life would be endangered, or would deprive them of food, clothing, shelter, or other
  necessities of life. Undue hardship does not exist when applying them merely causes the individual inconvenience,
  or might restrict their lifestyle but would not put them at risk of serious deprivation.
- Citation: State Medicaid Manual, Chapter 3, sections 3258.10.C.5 and 3259.8.A
- Source: docs/domain/sources/cms/smm-chapter-3-3257-to-3259.8.txt:793 "Undue hardship exists when application of the transfer of assets provisions would deprive the individual of medical care such that his/her health or his/her life would be endangered."
- Source: docs/domain/sources/cms/smm-chapter-3-3257-to-3259.8.txt:793 "Undue hardship also exists when application of the transfer of assets provisions would deprive the individual of food, clothing, shelter, or other necessities of life."
- Source: docs/domain/sources/cms/smm-chapter-3-3257-to-3259.8.txt:809 "Undue hardship does not exist when application of the transfer of assets provisions merely causes the individual inconvenience or when such application might restrict his or her lifestyle but would not put him/her at risk of serious deprivation."
- Source: docs/domain/sources/cms/smm-chapter-3-3257-to-3259.8.txt:1313 "Undue hardship exists when application of the trust provisions would deprive the individual of medical care"
- Source: docs/domain/sources/cms/smm-chapter-3-3257-to-3259.8.txt:1327 "Undue hardship does not exist when application of the trust provisions merely causes the individual inconvenience"
- Tier: agency guidance
- State election: yes; the state chooses the standard for a community under § 435.555(d)(4) that this reading
  informs, by the preamble's reading; where it has not chosen, this row names no default
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: CMS guidance; final rule
- Note: Could go either way, so dangerous: a person who must travel two hours each way for weeks of treatment, told
  only travel that endangers their health counts, may not ask for the exception of § 435.555(d)(4), and a person
  whose specialist is a short bus ride away, told any trip that is a nuisance counts, may not meet the requirement
  for that month. The manual's sections are on the undue hardship exceptions to the transfer of assets and trust
  provisions of section 1917 of the Act (docs/domain/sources/cms/smm-chapter-3-3257-to-3259.8.txt:791, :1311), and
  predate the community engagement requirement; the State's flexibility is at :811. The preamble's footnote 99
  cites "Section 3258.11, 3259.8(A) of the State Medicaid Manual" (docs/domain/cms-2454-ifc/2026-11094.xml:1636,
  91 FR 33388) for its reading that "the mere causation of inconvenience is insufficient to establish a" hardship
  (:1627), on which it rests its advice that a State's standard for a community make leaving it "pose some
  measurable complication" without being too onerous (:1631), as state-defines-community-for-the-travel-hardship
  sets out. The sentence on inconvenience is in 3258.10.C.5, "Undue Hardship Defined" (:793), printed on a page
  whose running header reads 3258.11 (:807); section 3258.11 itself is on transfers of assets and spousal
  impoverishment (:821), so the footnote's 3258.11 names the page header, an inference. For what a hardship is, the
  preamble draws on the manual only for inconvenience not being one, and leaves the standard to the State in its own
  words, a measurable complication that is not too onerous; it does not say the manual's test of endangered health
  or life, or of deprivation of the necessities of life, applies to the short-term hardship exception. The manual is
  stored as served, docs/domain/sources/cms/smm-chapter-3-p45_03.zip, and this row cites its derived text. Whether a
  person's travel is a hardship under a State's standard is the agency's determination.

### electing-state-offers-every-hardship-event

- Rule: The preamble says that, while the short-term hardship exception is optional for States, the statute does not
  offer States an option to select one or only some of the circumstances it describes to be the exclusive basis for
  granting a short-term hardship exception. For example, a State may not limit the exception only to individuals who
  reside in a county, or equivalent unit of local government, in which there exists an emergency or disaster
  declared by the President under the National Emergencies Act or the Stafford Act. A State electing the exception
  must deem an applicable individual to have demonstrated community engagement when the individual experiences any
  one of the short-term hardship events, though certain events include in their criteria a State request to
  effectuate them.
- Citation: Preamble to 42 CFR 435.555(a); 91 FR 33380
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1346 "the statute does not offer States an option to select one or only some of the circumstances described in section 1902(xx)(3)(B)(ii) of the Act to be the exclusive basis for granting a short-term hardship exception."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1346 "For example, a State may not limit the short-term hardship exception only to individuals who reside in a county (or equivalent unit of local government) in which there exists an emergency or disaster declared by the President under the NEA or the Stafford Act."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1347 "any one of the"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1348 "certain short-term hardship events include in their criteria a State request to effectuate them"
- Tier: preamble
- State election: yes; the state chooses whether to provide the short-term hardship exception, and whether to make
  the requests to CMS that some events include in their criteria; where it has not chosen, no short-term hardship
  event deems a month met
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment
- Note: Could go either way, so dangerous: a person in an electing State who was in the hospital, told the State
  offers only disaster exceptions, may gather proof for a month the State must deem met once they ask, and a person
  told an electing State must apply the unemployment exception in their county may count on one the State never
  requested and not meet the requirement. Paragraph (a)'s "any one of" (docs/domain/cms-2454-ifc/2026-11094.xml:3700)
  is in state-may-elect-the-short-term-hardship-exception. The preamble also says a State confirms its election in
  its State plan, may elect the option later through a State plan amendment, and may deselect it the same way
  (:1350, 91 FR 33380); deselecting it is an action with fair hearing rights, as
  ending-a-hardship-exception-is-an-action-with-hearing-rights sets out. The State's request is part of the event in
  high-unemployment-county-is-a-hardship-event and stafford-act-exception-extended-where-barriers-persist, and a
  national emergency exception needs the State's notice to CMS, in state-notifies-cms-of-a-national-emergency-exception.
  The preamble's Stafford Act is the "Robert T. Stafford Disaster Relief and Emergency Assistance Act" (:1337), and
  the regulation names it without the "Relief" (:3752), as
  declared-emergency-or-disaster-in-the-county-is-a-hardship-event says. Lines 1346 to 1350 are on 91 FR 33380,
  between the page markers on lines 1338 and 1369. Whether a State has elected the exception is a State fact, and
  whether a person experienced an event is the agency's determination.

### ending-a-hardship-exception-is-an-action-with-hearing-rights

- Rule: The preamble says CMS considers both a State's deselection of the short-term hardship exception option from
  its State plan and the expiration of a short-term hardship event to be an action under § 431.201, because the
  first reduces eligibility by removing the availability of an exception from the State plan, while the second ends
  the availability of an exception currently in use. So whenever a State deselects the option from its State plan,
  or upon an anticipated expiration of a short-term hardship event, the State must give all impacted beneficiaries a
  minimum of 10 days advance notice with fair hearing rights consistent with §§ 435.917 to 435.918 and 42 CFR part
  431, subpart E, and the advance notice must include the outreach content of § 435.561(c).
- Citation: Preamble to 42 CFR 435.555(c); 91 FR 33380
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1352 "We consider both deselection of the short-term hardship exception option from a State plan and the expiration of a short-term hardship event to be an"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1352 "because the former reduces eligibility by removing the availability of an exception from the State plan while the latter ends the availability of an exception currently in use."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1352 "whenever a State deselects the short-term hardship option from the State plan or upon an anticipated expiration of a short-term hardship event, the State must provide all impacted beneficiaries with a minimum of 10 days advance notice with fair hearing rights consistent with"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1352 "the advance notice in these circumstances must include the outreach content in new"
- Tier: preamble
- State election: yes; the state chooses whether to provide the short-term hardship exception and whether to deselect
  it later; where it has not chosen, no hardship exception is in use to end
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment
- Note: Could go either way, so dangerous: a person whose exception for a hospital stay is ending, told nothing will
  come in writing, may miss the chance to ask for a hearing, and a person told an exception keeps running until a
  hearing is held may not meet the requirement for the months after it ends. The regulation's procedures in
  § 435.555(c) do not say this themselves; it is the preamble's reading of § 431.201. The 10 days are
  advance-notice-at-least-10-days, and the hearing right is hearing-rights-at-denial-or-action, both in the topic on
  notices of noncompliance and fair hearings; § 431.201, which defines an action, is not stored and was not read.
  Outreach under § 435.561, its (b)(3)(iv)(A) and (B) and (c) included, is increment 2.8's. The preamble says the
  same of an exception's end once its calendar date is known (:1406, 91 FR 33381), as
  notice-of-the-hardship-determination-and-end-date sets out, and says a State deselects the option through a State
  plan amendment (:1350), as electing-state-offers-every-hardship-event sets out. Line 1352 is on 91 FR 33380,
  before the page marker on line 1369. Whether an exception has ended, and whether a hearing is granted, are the
  agency's or a hearing officer's determinations.

### state-identifies-noninstitutional-services-by-category-or-individually

- Rule: The preamble says a State may sometimes be able to identify the noninstitutional services of
  § 435.555(d)(1)(ii)(E) on a categorical basis, though a complete list is difficult, since many services, such as
  those authorized for section 1915(c) waivers, are also available under Medicaid to people without such a clinical
  need. One scenario that could meet the criteria is an individual whose hospital discharge care plan prescribes
  services that could be provided either in one of the institutions specified or in the individual's home or other
  noninstitutional setting, and who elects the noninstitutional services; the individual would still have to request
  the exception, but the State could make the categorical determination of their need without more review of their
  acuity. States could identify other circumstances that lead to a categorical determination, or could make
  individual evaluations for all applicable individuals who assert such needs; then the State would have to
  identify the particular noninstitutional services the individual receives that help them avoid the likelihood of
  requiring one of the institutional services in § 435.555(d)(1)(i) and (d)(1)(ii)(A) to (D).
- Citation: Preamble to 42 CFR 435.555(d)(1)(ii)(E); 91 FR 33384
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1458 "We believe it may sometimes be possible for States to identify these noninstitutional services on a categorical basis."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1458 "We concluded that it is difficult to identify a complete list of such services"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1459 "a scenario that could meet the specified criteria would be an individual whose hospital discharge care plan prescribes services that could be provided in either one of the institutions specified or in the individual's home or other noninstitutional setting and who elects the noninstitutional services."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1459 "While the individual would still have to request the exception, the State could make the categorical determination of the individual's need for"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1460 "States could identify other circumstances in which an individual receives certain noninstitutional services that, matched with discrete circumstances, could lead to the categorical determination"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1462 "States could also make individual evaluations for all applicable individuals who assert having services needs that, but for their receipt of noninstitutional services, would likely require that they be in one of the institutions specified in"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1462 "When making such individualized determinations, the State would have to identify the"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1463 "particular"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1464 "noninstitutional services that the individual receives that help the individual avoid the likelihood of requiring one of the institutional services described in"
- Tier: preamble
- State election: yes; the state chooses whether to provide the short-term hardship exception, and whether to
  identify these services by category, by individual evaluation, or both; where it has not chosen, this row names no
  default
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment
- Note: Could go either way, so dangerous: a person who left the hospital with a discharge plan for nursing care at
  home in place of a nursing facility, told home care never counts, may gather proof for a month the State must deem
  met once they ask, and a person receiving a waiver service that people without such a need also receive, told
  every waiver service counts, may not meet the requirement for that month. The paragraph is
  noninstitutional-services-that-prevent-a-stay-are-a-hardship-event. The preamble's reasons are that the statute
  requires a connection between the institutional services it names and any services of similar acuity, and that
  it names outpatient care relating to them (docs/domain/cms-2454-ifc/2026-11094.xml:1457). Section 1915(c) of the
  Act is not stored. Even a categorical determination waits on the request
  (hardship-event-for-part-of-a-month-subject-to-request). Lines 1457 to 1464 are on 91 FR 33384, between the page
  markers on lines 1454 and 1510. Which services a person receives, and whether without them a stay would be likely,
  is the agency's determination.

### state-defines-community-for-the-travel-hardship

- Rule: The preamble says CMS is not defining "community" for the travel hardship of § 435.555(d)(4), and gives
  States the discretion to determine what counts as a community. A State could reasonably define it to align with
  political subdivisions, so that an applicable individual, or their dependent, who must leave their political
  subdivision has left their community; or by proximity to the individual's residence, for example that an
  individual leaves their community when needing to travel more than 25 miles or a certain number of hours, or to
  stay overnight. Other definitions may be reasonable. States should develop standards for a community that make
  leaving it pose some measurable complication for applicable individuals and their dependents, while not creating
  a standard that is too onerous; for example, a State should not define a community to be an entire State. A
  community of residence has no meaning distinct from a community, and States have the discretion to develop the
  standards to evaluate whether services are not available within it, subject again to the hardship concept.
- Citation: Preamble to 42 CFR 435.555(d)(4); 91 FR 33387-33388
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1625 "Therefore, we are not defining this term for purposes of this rule and are instead providing States with the discretion to determine what would count as a"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1625 "to align with political subdivisions; that is, that when an applicable individual (or the dependent of such individual) must leave their political subdivision, they will have left their"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1625 "based on proximity to the individual's residence; for example, that an individual leaves their community when needing to travel more than 25 miles or a certain number of hours (or has to stay overnight)."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1631 "that make leaving it pose some measurable complication for applicable individuals and their dependents while at the same time not creating a standard that is too onerous."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1631 "to be an entire State such that only when applicable individuals or their dependents have to leave the State does the short-term hardship apply."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1640 "For purposes of evaluating the unavailability of the services within such community, we again believe that States should have the discretion to develop the standards to evaluate this, subject again to the"
- Tier: preamble
- State election: yes; the state chooses whether to provide the short-term hardship exception, what counts as a
  community, and its standard for services not available within it; where it has not chosen, this row names no
  default
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment
- Note: Could go either way, so dangerous: a person who must spend weeks in a city 200 miles away for treatment,
  told only leaving the State counts, may not ask for the exception, and a person who drives 10 minutes to a clinic
  in the next town, told any trip out of town counts, may not meet the requirement for that month. The 25 miles,
  the hours and the overnight stay are the preamble's examples, not a federal standard. The preamble says the
  word is subject to several interpretations and is generally not defined in title XIX
  (docs/domain/cms-2454-ifc/2026-11094.xml:1616, 91 FR 33387), and that it will vary between and within States
  (:1623, :1625). It rests the measurable complication on the reading that inconvenience alone is not a hardship,
  citing the State Medicaid Manual at footnote 99 (:1627, :1636), which undue-hardship-is-more-than-inconvenience
  carries. It adds that States may find helpful their processes for travel expenses for non-emergency medical
  transportation, or for out-of-State services under § 431.52, when designing the process (:1642, :1645,
  91 FR 33388); § 431.52 is not stored, and the CMCS letter #23-005 its footnote 100 cites is not stored, since no
  reading here rests on it. The paragraph is travel-for-medical-care-is-a-hardship-event, and an extended period
  of time is state-defines-extended-period-for-the-travel-hardship. Lines 1616 and 1623 are on 91 FR 33387, and
  lines 1625 to 1645 on 91 FR 33388, after the page marker on line 1624. A State's standard is a State fact, which
  for Colorado increment 4 writes. Whether a person or their dependent left their community is the agency's
  determination.

### state-defines-extended-period-for-the-travel-hardship

- Rule: The preamble says CMS is not defining "extended period of time" for the travel hardship of
  § 435.555(d)(4), and gives States discretion to create a definition and standard for it, consistent with the
  nature of the short-term hardship exception. Because part of a month is enough for any of the short-term hardship
  circumstances, an extended period of time could be less than a full month, and States are not permitted to
  require that it be at least a full month or longer.
- Citation: Preamble to 42 CFR 435.555(d)(4); 91 FR 33388
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1639 "in this rule and are thus providing States discretion to create a definition and standard for"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1639 "consistent with the nature of the short-term hardship exception."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1639 "is therefore sufficient for purposes of any of the short-term hardship circumstances"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1639 "could be less than a full month, and States are not permitted to require that it be at least a full month or longer."
- Tier: preamble
- State election: yes; the state chooses whether to provide the short-term hardship exception, and what counts as an
  extended period of time, though it may not require that the period be at least a full month; where it has not
  chosen, this row names no default
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment
- Note: Could go either way, so dangerous: a person away 10 days for surgery, told the State needs a whole month,
  may not ask for the exception, and a person away one afternoon for an appointment, told any trip is an extended
  period, may not meet the requirement for that month. The regulation's own words, "which could be for part or all
  of a month or longer" (docs/domain/cms-2454-ifc/2026-11094.xml:3771), are in
  travel-for-medical-care-is-a-hardship-event; the bar on requiring a full month is the preamble's reading of the
  statute's "for part or all of such month" (docs/domain/hr1/119hr1enr-title7-part3.md:612). Only the months in
  which the travel happens are reached (docs/domain/cms-2454-ifc/2026-11094.xml:1613, 91 FR 33387). Line 1639 is on
  91 FR 33388, after the page marker on line 1624. A State's standard is a State fact, which for Colorado increment
  4 writes. Whether a person's travel lasted an extended period of time is the agency's determination.

### hardship-stay-or-travel-documentation-from-2028

- Rule: The preamble says that, for a stay or similar services under § 435.555(d)(1), in the absence of reliable
  information available to the State, States must seek additional information to verify qualification for the
  short-term hardship exception. Beginning on January 1, 2028, when there is no reliable information available to
  the State, or the reliable information is not reasonably compatible with the information provided by or on behalf
  of the individual, the State must require documentation, for example from a provider, a medical bill or admission
  or discharge paperwork, if documentation is reasonably available, or other information, as § 435.557(b)(2)
  requires, if no documentation exists or is reasonably available. The State must ensure that the eligibility record
  includes sufficient information to substantiate its determination for the exception. For travel under
  § 435.555(d)(4), beginning on January 1, 2028, when no reliable information is available to the State, the State
  must require documentation if documentation is reasonably available, such as medical records providing the dates
  and location of services, and must also establish procedures to accept other information in the absence of
  reasonably available documentation.
- Citation: Preamble to 42 CFR 435.557(g)(2)(i); 91 FR 33409-33410
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2001 "In the absence of reliable information available to the State, States must seek additional information to verify qualification for the short-term hardship exception."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2001 "Beginning on January 1, 2028, when there is no reliable information available to the State or the reliable information is not reasonably compatible with the information provided by or on behalf of the individual, the State must require documentation (for example, from a provider, a medical bill or admission or discharge paperwork) if documentation is reasonably available, or other information, as required at"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2001 "if no documentation exists or is reasonably available."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2001 "The State must ensure that the eligibility record includes sufficient information to substantiate the State's eligibility determination for the short-term hardship exception."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2006 "Beginning on January 1, 2028, when no reliable information is available to the State, the State must require documentation if documentation is reasonably available, such as medical records providing the dates and location of services."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2006 "The State must also establish procedures to accept other information in the absence or reasonably available documentation."
- Tier: preamble
- State election: yes; the state chooses whether to provide the short-term hardship exception, and, before January
  1, 2028, whether to require documentation or accept other information under § 435.557(b)(2)(i); where it has not
  chosen, there is no hardship exception to verify
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; CMS guidance; state plan amendment
- Note: Could go either way, so dangerous: a parent whose child traveled for surgery in 2028, told their word is
  always enough, may not send the records the State asks for and may lose the month, and a person whose hospital
  stay left no paperwork they can get, told only documents count, may give up on an exception the State must
  accept other information for. The paragraph the preamble discusses is § 435.557(b)(2), in the correction:
  docs/domain/sources/federal-register/C1-2026-11094.xml:50 "(i) Before January 1, 2028, the agency may require
  documentation or accept other information as provided in" § 435.952(c), :51 "(ii) Beginning on January 1, 2028,
  when there is no reliable information available to the State or the reliable information is not reasonably
  compatible with the information provided by or on behalf of the individual, the agency must require documentation
  whenever documentation is reasonably available", and :53 "(A) Accept information other than documentation to
  verify an individual's eligibility when there is no reasonably available documentation". § 435.557(a) defines
  reliable information available to the State: :29 "information necessary for determining eligibility to which the
  agency has access or should have access". The passage on travel (docs/domain/cms-2454-ifc/2026-11094.xml:2006)
  names only the case where no reliable information is available, and the one on stays (:2001) also names
  information that is not reasonably compatible; § 435.557(b)(2)(ii) reaches both for each. The Rule reads the
  printed "in the absence or reasonably available documentation" (:2006) as "in the absence of", an inference.
  That the State tries reliable information first is hardship-stay-or-travel-verified-first-from-reliable-information,
  and verification in general, § 435.557(a) to (c), is increment 2.6a's. Lines 2001 and 2004 are on 91 FR 33409,
  and line 2006 on 91 FR 33410, after the page marker on line 2005. Whether documentation is reasonably available,
  and whether a person qualifies, is the agency's determination.

### state-verifies-the-relationship-to-a-dependent

- Rule: The preamble says that, for the travel hardship, the State must also verify the relationship to the
  individual who received care, if that individual was the applicable individual's dependent. To the extent
  possible, the State must use information available in the applicable individual's case record or the State's
  eligibility system, such as household composition data collected at application. If the information is not
  available there or from other reliable information available to the State, the State must seek additional
  information to verify the relationship. Beginning January 1, 2028, the State must obtain documentation if it is
  reasonably available; if it is not, the State must have procedures to accept other information sufficient, as the
  State determines, to verify the individual's eligibility. The latitude that lets States accept other information
  even if documentation is reasonably available does not apply to verifying guardianship status: if the applicable
  individual is the dependent's legal guardian, a court order or other legal instrument is required to verify the
  relationship.
- Citation: Preamble to 42 CFR 435.557(g)(2)(i); 91 FR 33410
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2008 "In addition, the State must verify the relationship to the individual who received care, if that individual was the applicable individual's dependent."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2008 "To the extent possible, the State must use information available in the applicable individual's case record or the State's eligibility system, such as household composition data collected at application, to verify the relationship."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2008 "If the information is not available in the case record or eligibility system or using other reliable information available to the State, the State must seek additional information to verify the relationship."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2008 "Beginning January 1, 2028, the State must obtain documentation if such is reasonably available."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2008 "If documentation is not reasonably available, the State must have procedures in place to accept other information sufficient to verify the individual's eligibility (as determined by the State)."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2008 "allowing States to accept other information even if documentation is reasonably available through January 31, 2027, does not apply to verifying guardianship status."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2008 "If the applicable individual is the dependent's legal guardian, a court order or other legal instrument is required to verify the relationship."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1760 "States may require documentation or accept other information (even if documentation is reasonably available) to verify an individual's compliance or deemed compliance with the community engagement requirement or status as a specified excluded individual through December 31, 2027."
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:50 "(i) Before January 1, 2028, the agency may require documentation or accept other information as provided in"
- Tier: preamble
- State election: yes; the state chooses whether to provide the short-term hardship exception, and what other
  information is sufficient where documentation is not reasonably available; where it has not chosen, there is no
  relationship to verify
- Verified: 2026-11-14, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; CMS guidance; state plan amendment
- Note: Could go either way, so dangerous: a grandmother who is her grandson's court-appointed guardian, told her
  word is enough, may not send the court order and may lose the month, and a parent whose child is already on their
  case, told they must bring a birth certificate, may gather documents the State's own records show. The sources
  conflict on when the latitude ends: this passage says "through January 31, 2027" (:2008), the preamble's section
  II.I.3, to which it points, says "through December 31, 2027" (:1760, 91 FR 33395), and § 435.557(b)(2)(i), in the
  correction, says "Before January 1, 2028" (docs/domain/sources/federal-register/C1-2026-11094.xml:50). The open
  question "Until when may a State accept other information to verify a dependent's relationship for the travel
  hardship when documentation is reasonably available?" in docs/domain/open-questions.md takes it up; for a
  guardian, the latitude does not apply in any case. The dependent's three meanings are
  hardship-dependent-minor-child-living-with-the-individual and the two rows after it, the third being a person the
  individual is guardian for. § 435.557(b)(2), in the correction: :51 "(ii) Beginning on January 1, 2028, when there
  is no reliable information available to the State or the reliable information is not reasonably compatible with
  the information provided by or on behalf of the individual, the agency must require documentation whenever
  documentation is reasonably available", and :53 "(A) Accept information other than documentation to verify an
  individual's eligibility when there is no reasonably available documentation". § 435.557(a) defines reliable
  information available to the State at :29. The preamble says the same of a guardian for the parent, guardian,
  caretaker relative or family caregiver exclusion (docs/domain/cms-2454-ifc/2026-11094.xml:1877). Line 2008 is on
  91 FR 33410, after the page marker on line 2005. Whether a person is the individual's dependent is the agency's
  determination.

## Work, community service, work programs and school

### one-or-more-ways-meets-the-requirement-for-a-month

- Rule: An applicable individual demonstrates community engagement for a month if the individual meets one or more
  of the conditions that § 435.552(a)(1) to (a)(7) list, so meeting any one of them is enough for that month.
- Citation: 42 CFR 435.552(a); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3523 "An applicable individual demonstrates community engagement for a month if the individual meets one or more of the following conditions:"
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person told they must meet more than one condition, such as working
  and going to school, may do more than the rule asks, and a person told that hours spread over several months add
  up to one month's may do less in a month than it asks. The statute says the same, with the criteria the Secretary
  sets: docs/domain/hr1/119hr1enr-title7-part3.md:574 "an applicable individual demonstrates community engagement
  under this paragraph for a month if such individual meets 1 or more of the following conditions with respect to
  such month, as determined in accordance with criteria established by the Secretary through regulation". The
  conditions on income, (a)(6) and (a)(7), are increment 2.5's, and which months are reviewed, § 435.556, is
  increment 2.7a's. Applicable individual is applicable-individual-defined. Line 3523 is on 91 FR 33470, after the
  page marker on line 3493. Whether a person meets a condition for a month is the agency's determination.

### work-at-least-80-hours

- Rule: An applicable individual who works not less than 80 hours demonstrates community engagement for the month.
- Citation: 42 CFR 435.552(a)(1); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3525 "(1) The individual works not less than 80 hours."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3523 "demonstrates community engagement for a month if the individual meets one or more of the following conditions"
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person told they need 80 hours a week, or a full-time job, may do more
  than the rule asks, and a person told that a few hours less than 80 in the month will do may do less. The statute
  says the same: docs/domain/hr1/119hr1enr-title7-part3.md:576 "(A) The individual works not less than 80 hours."
  What counts as work is § 435.552(b)'s definition of work, in this topic. Hours of work may also be combined with
  other activities under § 435.552(a)(5), combination-of-activities-at-least-80-hours. Whether a person worked 80
  hours in a month is the agency's determination.

### community-service-at-least-80-hours

- Rule: An applicable individual who completes not less than 80 hours of community service demonstrates community
  engagement for the month.
- Citation: 42 CFR 435.552(a)(2); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3526 "(2) The individual completes not less than 80 hours of community service."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3523 "demonstrates community engagement for a month if the individual meets one or more of the following conditions"
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person told they need more than 80 hours, or that volunteering counts
  only beside a job, may do more than the rule asks, and a person told that fewer hours will do may do less. The
  statute says the same: docs/domain/hr1/119hr1enr-title7-part3.md:578 "(B) The individual completes not less than
  80 hours of community service." What counts as community service is community-service-defined and the three rows
  after it. Whether a person completed 80 hours of community service in a month is the agency's determination.

### work-program-at-least-80-hours

- Rule: An applicable individual who participates in a work program for not less than 80 hours demonstrates
  community engagement for the month.
- Citation: 42 CFR 435.552(a)(3); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3527 "(3) The individual participates in a work program for not less than 80 hours."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3523 "demonstrates community engagement for a month if the individual meets one or more of the following conditions"
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person told a work program needs more than 80 hours may do more than
  the rule asks, and a person told that fewer hours will do may do less. The statute says the same:
  docs/domain/hr1/119hr1enr-title7-part3.md:580 "(C) The individual participates in a work program for not less
  than 80 hours." The statute gives work program the meaning of section 6(o)(1) of the Food and Nutrition Act of
  2008, at :746, and § 435.552(b) defines it with five kinds of program, in this topic. Whether a person took part
  in a work program for 80 hours in a month is the agency's determination.

### educational-program-at-least-half-time

- Rule: An applicable individual who is enrolled in an educational program at least half-time demonstrates
  community engagement for the month. The paragraph sets no number of hours for that enrollment.
- Citation: 42 CFR 435.552(a)(4); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3528 "(4) The individual is enrolled in an educational program at least half-time."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3523 "demonstrates community engagement for a month if the individual meets one or more of the following conditions"
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a student told they must be full-time, or must also work, may do more
  than the rule asks, and a student enrolled less than half-time who is told any enrollment is enough on its own
  may do less. what-matters-most.md section 12 lists the error "Half-time school contributes hours toward 80"; the
  correction is that enrollment at least half-time meets the requirement for the month on its own, with no number of
  hours, and States are not permitted to combine its hours with another activity's,
  no-combining-school-hours-when-at-least-half-time. The statute says the same:
  docs/domain/hr1/119hr1enr-title7-part3.md:582 "(D) The individual is
  enrolled in an educational program at least half-time." The enrollment status is determined by the school or
  institution under § 435.552(c), at docs/domain/cms-2454-ifc/2026-11094.xml:3578 "is determined by the school or
  institution", and what counts as an educational program is § 435.552(b)'s definition, both in this topic.
  Enrollment less than half-time counts as hours under § 435.552(d) and (e). Whether a person is enrolled at least
  half-time is the school's to determine, and whether they met the requirement is the agency's determination.

### combination-of-activities-at-least-80-hours

- Rule: An applicable individual who engages in any combination of work, community service, a work program and an
  educational program, the activities of § 435.552(a)(1) to (a)(4), for a total of not less than 80 hours
  demonstrates community engagement for the month.
- Citation: 42 CFR 435.552(a)(5); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3529 "(5) The individual engages in any combination of the activities described in paragraphs (a)(1) through (4) of this section, for a total of not less than 80 hours"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3523 "demonstrates community engagement for a month if the individual meets one or more of the following conditions"
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person told each activity needs 80 hours of its own may do more than
  the rule asks, and a person told a combination may total less than 80 hours may do less. what-matters-most.md section
  12 lists the error "Each activity needs 80 hours"; the correction is that the 80 hours are a total for the month that
  any combination of the four activities may reach, though school hours are not combined when enrollment is at least
  half-time, no-combining-school-hours-when-at-least-half-time. The statute says the
  same: docs/domain/hr1/119hr1enr-title7-part3.md:584 "(E) The individual engages in any combination of the
  activities described in subparagraphs (A) through (D), for a total of not less than 80 hours." How the hours are
  added up is § 435.552(e), in this topic; combining income with hours, (e)(2), is increment 2.5's. Whether a
  person's combined hours reach 80 in a month is the agency's determination.

### no-combining-school-hours-when-at-least-half-time

- Rule: States are not permitted to combine educational program hours with another activity if the individual is
  enrolled in an educational program at least half-time. Such enrollment meets § 435.552(a)(4) on its own.
- Citation: 42 CFR 435.552(a)(5); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3529 "however, States are not permitted to combine educational program hours with another activity if the individual is enrolled in an educational program at least half-time."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3528 "(4) The individual is enrolled in an educational program at least half-time."
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: burdensome
- Recheck: final rule; correction notice; eCFR amendment
- Note: A student enrolled at least half-time who is told the school only adds hours toward 80 may work or
  volunteer more than the rule asks. what-matters-most.md section 12 lists the error "Half-time school contributes hours
  toward 80"; the correction is that such enrollment meets § 435.552(a)(4) on its own and its hours are not combined
  with another activity's. Told the other way, that the school hours may be combined, the student would
  do no less, since the enrollment meets § 435.552(a)(4) on its own (an inference from (a)(4) and (a)(5)). The
  statute's subparagraph (E) has no such clause (docs/domain/hr1/119hr1enr-title7-part3.md:584), and its
  paragraph (2) has the conditions met "as determined in accordance with criteria established by the Secretary
  through regulation" (:574). § 435.552(e)(1) says the same from the other side:
  docs/domain/cms-2454-ifc/2026-11094.xml:3601 "need only be combined with educational program hours if the
  individual is enrolled in an educational program less than half-time". Whether a person is enrolled at least
  half-time is the school's to determine under § 435.552(c), and whether they met the requirement is the agency's
  determination.

### community-service-defined

- Rule: For § 435.552, community service means unpaid work, completed voluntarily or because of a mandate by court
  order, with a structured program, that is completed for the direct benefit of the community under the auspices
  of public or nonprofit organizations. It includes embedded activities of the program that allow a person to
  develop skills necessary to complete the community service. What the organizations include, and what they must
  do, is § 435.552(b)'s community service (i) and (ii).
- Citation: 42 CFR 435.552(b); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3535 "For purposes of this section"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3538 "Community service"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3539 "means unpaid work, completed voluntarily or because of a mandate by court order, with a structured program that is completed for the direct benefit of the community under the auspices of public or nonprofit organizations"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3539 "(including embedded activities of the program that allow an individual to develop skills necessary to complete community service)"
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; CMS guidance; state rule
- Note: Could go either way, so dangerous: a person doing court-ordered service who is told only volunteering counts may
  do more than the rule asks, and a person told that helping a neighbor on their own counts may do less, since the work
  must be with a structured program under the auspices of a public or nonprofit organization. what-matters-most.md
  section 12 lists the error "Court-ordered service doesn't count"; the correction is that the definition names unpaid
  work completed voluntarily or because of a mandate by court order. The definition's own words name no State choice.
  The preamble's reading, docs/domain/cms-2454-ifc/2026-11094.xml:477 "States are responsible for determining which
  activities qualify as community service under the definition at" § 435.552(b) (91 FR 33356), is a row of its own,
  state-decides-which-activities-are-community-service. The definition is modeled on TANF's community service programs
  at 45 CFR 261.2(h) (:459 and :462, 91 FR 33355), not stored, https://www.ecfr.gov/current/title-45/section-261.2. The
  statute does not define community service (docs/domain/hr1/119hr1enr-title7-part3.md:578 names it only). The opening
  words "For purposes of this section" make the definition § 435.552's. The preamble's example of an embedded activity
  is a computer training class taken to give tech tutoring to seniors, which "would count towards an individual's
  community service hours" (:475, 91 FR 33356). The preamble reads service done "to fulfill a court order or other
  mandate" as countable (:479), where the definition names "a mandate by court order", and which governs for another
  mandate is an open question, court-ordered-or-other-mandated-service-counts. Line 3539 is on 91 FR 33470, after the
  page marker on line 3493. Whether an activity is community service for a person is the agency's determination.

### community-service-organizations-include-501c3-and-others

- Rule: The public or nonprofit organizations under whose auspices community service is completed include
  organizations described in section 501(c)(3) of the Internal Revenue Code of 1986, 26 U.S.C. 501(c)(3), and other
  organizations. Each is still a public or nonprofit organization, as the definition's opening words require.
- Citation: 42 CFR 435.552(b); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3541 "(i) Include organizations described in section 501(c)(3) of the Internal Revenue Code of 1986 (26 U.S.C. 501(c)(3)) and other organizations."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3539 "under the auspices of public or nonprofit organizations"
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person told only a 501(c)(3) organization counts may pass over a city
  agency or a congregation's program and do more than the rule asks, and a person told any organization will do, a
  for-profit business among them, may complete hours the definition does not reach. what-matters-most.md section 12
  lists the error "Community service must be a 501(c)(3)"; the correction is that the organizations include 501(c)(3)
  organizations and other organizations, and the preamble says a State must not restrict community service to 501(c)(3)
  organizations, state-may-not-limit-community-service-to-501c3-organizations. 26 U.S.C. 501(c)(3), in the stored 2024
  edition of the United States Code: docs/domain/sources/govinfo/26-usc-501-2024-edition-2026-12-01.html:33 "(3)
  Corporations, and any community chest, fund, or foundation, organized and operated exclusively for religious,
  charitable, scientific, testing for public safety, literary, or educational purposes". Whether an organization is
  described in 501(c)(3) is a fact about the organization, which 26 U.S.C. 508(c)(1) does not make turn on notice to the
  Secretary for the organizations it names. In the stored 2024 edition, an organization organized after October 9, 1969,
  docs/domain/sources/govinfo/26-usc-508-2024-edition-2026-12-01.html:20 "shall not be treated as an organization
  described in section 501(c)(3)" unless it has given notice to the Secretary that it is applying for recognition of
  such status (line 21), and :27 "Subsections (a) and (b) shall not apply to" churches, their integrated auxiliaries,
  and conventions or associations of churches (line 28), or an organization that is not a private foundation and whose
  gross receipts in each taxable year are normally not more than $5,000 (line 29). Whether an organization is a public
  or nonprofit organization is the agency's determination.

### community-service-organization-oversees-no-partisan-purpose

- Rule: The public or nonprofit organization must provide oversight of the community service activity, and the
  activity must not serve a partisan purpose.
- Citation: 42 CFR 435.552(b); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3542 "(ii) Must provide oversight of the activity, which must not serve a partisan purpose"
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person told volunteering for a candidate's campaign counts may
  complete hours the definition does not reach, and a person told the organization must supervise every hour in
  person may pass over a program that oversees its volunteers another way and do more than the rule asks. The
  preamble reads oversight as what the structured program provides, docs/domain/cms-2454-ifc/2026-11094.xml:471
  "although our definition does not expressly require that qualifying community service activities be supervised"
  (91 FR 33355), and gives partisan campaigning as an excluded activity at :477 "Campaigning or volunteering for a
  partisan political candidate or committee would also be excluded activities" (91 FR 33356). Whether an activity
  serves a partisan purpose is the agency's determination.

### community-service-organization-tracks-type-dates-hours-and-contact

- Rule: The public or nonprofit organization must have a process in place to track the community service each
  person completes, including the type of community service activity, the dates and hours it is completed, and a
  point of contact who can confirm the hours completed.
- Citation: 42 CFR 435.552(b); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3542 "and have a process in place to track the community service completed by individuals, including the type of community service activity, dates and hours the community service is completed, and a point of contact who can confirm the hours completed."
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person told any group will do may serve with one that keeps no record
  of who served, when and for how long, and complete hours the definition does not reach, and a person told they
  must keep the organization's records themselves may do more than the rule asks. The preamble ties the tracking
  to the structured program at docs/domain/cms-2454-ifc/2026-11094.xml:471 "the public or nonprofit organization
  must provide oversight of the activity and have a process in place to track the community service completed by
  individuals" (91 FR 33355). How the State verifies community service hours is increment 2.6a's (:480, section
  II.I.6.b of the preamble). Whether an organization's process meets this is the agency's determination.

### educational-program-institution-of-higher-education

- Rule: For § 435.552, an educational program means a program that is one of the four kinds § 435.552(b) lists.
  The first is an institution of higher education as defined in section 101 of the Higher Education Act of 1965,
  20 U.S.C. 1001.
- Citation: 42 CFR 435.552(b); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3544 "Educational program"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3545 "means a program that is one of the following:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3547 "(i) An institution of higher education as defined in section 101 of the Higher Education Act of 1965 (20 U.S.C. 1001);"
- Tier: regulation
- State election: yes; the state chooses which institutions are legally authorized in the State in which the
  institution is located, which may not be the State running the requirement, to provide a program of education
  beyond secondary education, as 20 U.S.C. 1001(a)(2) asks; where it has not chosen, an institution not legally
  authorized within the State in which it is located does not meet 1001(a)(2)
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a student at a community college told only a four-year university counts may
  work or volunteer more than the rule asks, and a student at a school that is not accredited, or is run for profit,
  told any college counts may count enrollment this kind does not reach. Section 101 has two subsections that define the
  term, rowed as institution-of-higher-education-five-conditions and institution-of-higher-education-also-includes, and
  a third, (c), on the list of accrediting agencies, cited in the first of those rows' Note. The statute names this kind
  first: docs/domain/hr1/119hr1enr-title7-part3.md:740 "(i) an institution of higher education (as defined in section
  101 of the Higher Education Act of 1965); and". The statute's definition "includes" its two kinds (:738), and the
  preamble reads it as "not exclusive" and adds a high school and a high school equivalency program
  (docs/domain/cms-2454-ifc/2026-11094.xml:503, 91 FR 33357); the regulation's list, "one of the following", has the
  statute's two kinds and those two. The State election comes from 1001(a)(2), the law of the State in which the
  institution is located. Line 3547 is on 91 FR 33470, after the page marker on line 3493. Whether a person's school is
  an institution of higher education is the agency's determination.

### institution-of-higher-education-five-conditions

- Rule: Under section 101(a) of the Higher Education Act of 1965, 20 U.S.C. 1001(a), an institution of higher
  education is an educational institution in any State that meets all five of these conditions: (1) it admits as
  regular students only persons having a certificate of graduation from a school providing secondary education, or
  the recognized equivalent of such a certificate, or persons who meet the requirements of 20 U.S.C. 1091(d); (2) it
  is legally authorized within that State to provide a program of education beyond secondary education; (3) it
  provides an educational program for which it awards a bachelor's degree, or provides not less than a 2-year
  program that is acceptable for full credit toward such a degree, or awards a degree that is acceptable for
  admission to a graduate or professional degree program, subject to review and approval by the Secretary of
  Education; (4) it is a public or other nonprofit institution; and (5) it is accredited by a nationally recognized
  accrediting agency or association, or, if not so accredited, it has been granted preaccreditation status by such
  an agency or association that the Secretary has recognized for the granting of preaccreditation status, and the
  Secretary has determined that there is satisfactory assurance that it will meet the accreditation standards of
  such an agency or association within a reasonable time.
- Citation: HEA sec. 101(a); 20 U.S.C. 1001(a)
- Source: docs/domain/sources/govinfo/20-usc-1001-2024-edition-2026-12-01.html:19 "means an educational institution in any State that"
- Source: docs/domain/sources/govinfo/20-usc-1001-2024-edition-2026-12-01.html:20 "(1) admits as regular students only persons having a certificate of graduation from a school providing secondary education, or the recognized equivalent of such a certificate, or persons who meet the requirements of section 1091(d) of this title;"
- Source: docs/domain/sources/govinfo/20-usc-1001-2024-edition-2026-12-01.html:21 "(2) is legally authorized within such State to provide a program of education beyond secondary education;"
- Source: docs/domain/sources/govinfo/20-usc-1001-2024-edition-2026-12-01.html:22 "provides an educational program for which the institution awards a bachelor's degree or provides not less than a 2-year program that is acceptable for full credit toward such a degree, or awards a degree that is acceptable for admission to a graduate or professional degree program, subject to review and approval by the Secretary;"
- Source: docs/domain/sources/govinfo/20-usc-1001-2024-edition-2026-12-01.html:23 "(4) is a public or other nonprofit institution; and"
- Source: docs/domain/sources/govinfo/20-usc-1001-2024-edition-2026-12-01.html:24 "(5) is accredited by a nationally recognized accrediting agency or association, or if not so accredited, is an institution that has been granted preaccreditation status by such an agency or association that has been recognized by the Secretary for the granting of preaccreditation status, and the Secretary has determined that there is satisfactory assurance that the institution will meet the accreditation standards of such an agency or association within a reasonable time."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3547 "(i) An institution of higher education as defined in section 101 of the Higher Education Act of 1965 (20 U.S.C. 1001);"
- Tier: statute
- State election: yes; the state chooses which institutions are legally authorized in the State in which the
  institution is located, which may not be the State running the requirement, to provide a program of education
  beyond secondary education; where it has not chosen, an institution not legally authorized within the State in
  which it is located does not meet paragraph (2)
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; CMS guidance
- Note: Could go either way, so dangerous: a student at an accredited public community college told it must award a
  bachelor's degree may do more than the rule asks, since a 2-year program acceptable for full credit toward one meets
  paragraph (3), and a student at a school run for profit, or one with no accreditation or preaccreditation, told it
  counts may count enrollment paragraphs (4) and (5) do not reach. Each "and" binds: the institution meets all five.
  Subsection (a) opens "For purposes of this chapter, other than subchapter IV" (line 19), and § 435.552(b) takes the
  definition by reference. The list of accrediting agencies paragraph (5) turns on is one the Secretary of Education
  publishes, under subsection (c), handled under decision record 0015's second exception:
  docs/domain/sources/govinfo/20-usc-1001-2024-edition-2026-12-01.html:32 "the Secretary shall publish a list of
  nationally recognized accrediting agencies or associations that the Secretary determines". 20 U.S.C. 1091(d), which
  paragraph (1) names, sets how a student without a certificate of graduation becomes eligible for assistance under the
  Act's subchapter IV, docs/domain/sources/govinfo/20-usc-1091-2024-edition-2026-12-01.html:62 "to be eligible for any
  assistance under subparts 1, 3, and 4 of part A". Its standards are an examination "approved by the Secretary" with a
  score "specified by the Secretary" ((d)(1)(A)(i), line 64), a process the State prescribes and the Secretary may
  disapprove ((A)(ii), line 65), the institution's own determination after 6 credit hours ((A)(iii), line 66), and a
  secondary school education in a home school setting treated as a home school or private school under State law ((B),
  line 68); (A) is for a student enrolled in an eligible career pathway program, which (d)(2) defines (lines 70 to 77),
  and which is part of the standards. Whether an institution admits as regular students only persons with a certificate
  of graduation or its recognized equivalent, or who meet those requirements, and so meets paragraph (1), is a fact the
  institution, the Secretary and the State hold, stored and cited here under decision record 0015's second exception, so
  1091(d) has no row (a judgment call under decision record 0015). The Secretary is the Secretary of Education
  (docs/domain/sources/govinfo/20-usc-1003-2024-edition-2026-12-01.html:76). Nonprofit is
  nonprofit-institution-under-the-higher-education-act and State is state-under-the-higher-education-act. Quoted from
  govinfo's United States Code, 2024 Edition, current through 2025-01-06; a search of Public Law 119-21 as enrolled
  found no amendment of the section (its manifest entry). Whether an institution meets these conditions is a fact the
  institution and the Department of Education hold, and whether a person's school counts is the agency's determination.

### institution-of-higher-education-also-includes

- Rule: Under section 101(b) of the Higher Education Act of 1965, 20 U.S.C. 1001(b), an institution of higher
  education also includes (1) any school that provides not less than a 1-year program of training to prepare
  students for gainful employment in a recognized occupation and that meets paragraphs (1), (2), (4) and (5) of
  20 U.S.C. 1001(a); and (2) a public or nonprofit private educational institution in any State that, in place of
  the requirement in 1001(a)(1), admits as regular students individuals who are beyond the age of compulsory school
  attendance in the State in which the institution is located, or who will be dually or concurrently enrolled in
  the institution and a secondary school.
- Citation: HEA sec. 101(b); 20 U.S.C. 1001(b)
- Source: docs/domain/sources/govinfo/20-usc-1001-2024-edition-2026-12-01.html:26 "also includes"
- Source: docs/domain/sources/govinfo/20-usc-1001-2024-edition-2026-12-01.html:27 "(1) any school that provides not less than a 1-year program of training to prepare students for gainful employment in a recognized occupation and that meets the provision of paragraphs (1), (2), (4), and (5) of subsection (a); and"
- Source: docs/domain/sources/govinfo/20-usc-1001-2024-edition-2026-12-01.html:28 "(2) a public or nonprofit private educational institution in any State that, in lieu of the requirement in subsection (a)(1), admits as regular students individuals"
- Source: docs/domain/sources/govinfo/20-usc-1001-2024-edition-2026-12-01.html:29 "(A) who are beyond the age of compulsory school attendance in the State in which the institution is located; or"
- Source: docs/domain/sources/govinfo/20-usc-1001-2024-edition-2026-12-01.html:30 "(B) who will be dually or concurrently enrolled in the institution and a secondary school."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3547 "(i) An institution of higher education as defined in section 101 of the Higher Education Act of 1965 (20 U.S.C. 1001);"
- Tier: statute
- State election: yes; the state chooses the age of compulsory school attendance in the State in which the
  institution is located, which may not be the State running the requirement, and which institutions are legally
  authorized in that State under 1001(a)(2); where it has not chosen, paragraph (2)(A) names no age, and an
  institution not legally authorized within the State in which it is located does not meet 1001(a)(2)
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; CMS guidance
- Note: Could go either way, so dangerous: a student in a 1-year program of training for a recognized occupation
  told only a degree program counts may do more than the rule asks, and a student in a short course that is not a
  1-year program, or at a school that does not meet 1001(a)(1), (2), (4) and (5), told it counts may count
  enrollment this subsection does not reach. Paragraph (2)'s words "in lieu of the requirement in subsection
  (a)(1)" replace that requirement alone, so such an institution still meets 1001(a)(2) to (a)(5) (an inference
  from those words; the paragraph does not list them). The school of paragraph (1) need not meet 1001(a)(3), which
  the paragraph leaves out. Secondary school, in (2)(B), is defined in this chapter by 20 U.S.C. 1003(16), which
  gives the meaning of 20 U.S.C. 7801, rowed in high-school-defined. Subsection (b) opens "For purposes of this
  chapter, other than subchapter IV" (line 26). Quoted from govinfo's United States Code, 2024 Edition, current
  through 2025-01-06; a search of Public Law 119-21 as enrolled found no amendment of the section (its manifest
  entry). Whether a person's school counts is the agency's determination.

### nonprofit-institution-under-the-higher-education-act

- Rule: Under the Higher Education Act, 20 U.S.C. 1003(13), nonprofit, as applied to a school, agency, organization
  or institution, means one owned and operated by one or more nonprofit corporations or associations, no part of the
  net earnings of which inures, or may lawfully inure, to the benefit of any private shareholder or individual.
- Citation: HEA sec. 103(13); 20 U.S.C. 1003(13)
- Source: docs/domain/sources/govinfo/20-usc-1003-2024-edition-2026-12-01.html:18 "In this chapter:"
- Source: docs/domain/sources/govinfo/20-usc-1003-2024-edition-2026-12-01.html:66 "means a school, agency, organization, or institution owned and operated by one or more nonprofit corporations or associations, no part of the net earnings of which inures, or may lawfully inure, to the benefit of any private shareholder or individual."
- Source: docs/domain/sources/govinfo/20-usc-1001-2024-edition-2026-12-01.html:23 "(4) is a public or other nonprofit institution; and"
- Tier: statute
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; CMS guidance
- Note: Could go either way, so dangerous: a student at a private nonprofit college told only a public college
  counts may do more than the rule asks, and a student at a college run for profit told nonprofit means any private
  school may count enrollment 20 U.S.C. 1001(a)(4) does not reach. The definition applies "In this chapter"
  (line 18), chapter 28 of title 20, which holds 20 U.S.C. 1001(a)(4) and (b)(2). It reaches the institution of
  higher education alone: the term nonprofit in the high school's definition, 20 U.S.C. 7801(45), is in another
  chapter, which defines no nonprofit of its own (high-school-defined). A school for profit may still offer a
  program of career and technical education, career-and-technical-education-defined, which sets no such condition.
  Quoted from govinfo's United States Code, 2024 Edition, current through 2025-01-06; a search of Public Law
  119-21 as enrolled found no amendment of the section (its manifest entry). Whether an institution is nonprofit is
  a fact the institution and the Department of Education hold.

### state-under-the-higher-education-act

- Rule: Under the Higher Education Act, 20 U.S.C. 1003(21)(A), a State, in which an institution of higher education
  must be, includes, in addition to the several States of the United States, the Commonwealth of Puerto Rico, the
  District of Columbia, Guam, American Samoa, the United States Virgin Islands, the Commonwealth of the Northern
  Mariana Islands and the Freely Associated States, which 1003(21)(B) names as the Republic of the Marshall
  Islands, the Federated States of Micronesia and the Republic of Palau.
- Citation: HEA sec. 103(21); 20 U.S.C. 1003(21)
- Source: docs/domain/sources/govinfo/20-usc-1003-2024-edition-2026-12-01.html:85 "includes, in addition to the several States of the United States, the Commonwealth of Puerto Rico, the District of Columbia, Guam, American Samoa, the United States Virgin Islands, the Commonwealth of the Northern Mariana Islands, and the Freely Associated States."
- Source: docs/domain/sources/govinfo/20-usc-1003-2024-edition-2026-12-01.html:87 "means the Republic of the Marshall Islands, the Federated States of Micronesia, and the Republic of Palau."
- Source: docs/domain/sources/govinfo/20-usc-1001-2024-edition-2026-12-01.html:19 "means an educational institution in any State that"
- Tier: statute
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; CMS guidance
- Note: Could go either way, so dangerous: a student enrolled at a university in Puerto Rico or Guam, perhaps
  online, told only a school in one of the 50 States counts may do more than the rule asks, and a student at a
  school outside every place the definition names, told any school anywhere counts, may count enrollment
  20 U.S.C. 1001 does not reach. The statute's own definition of State for the requirement, "1 of the 50 States or
  the District of Columbia" (docs/domain/hr1/119hr1enr-title7-part3.md:744), says which States run the
  requirement, and this one says where an institution of higher education may be; the two do not meet (an
  inference from their words). The definition applies "In this chapter" (line 18). Quoted from govinfo's United
  States Code, 2024 Edition, current through 2025-01-06; a search of Public Law 119-21 as enrolled found no
  amendment of the section (its manifest entry). Whether a person's school counts is the agency's determination.

### educational-program-career-and-technical-education

- Rule: The second kind of educational program is a program of career and technical education as defined in
  section 3(5) of the Carl D. Perkins Career and Technical Education Act of 2006, 20 U.S.C. 2302(5).
- Citation: 42 CFR 435.552(b); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3548 "(ii) A program of career and technical education as defined in section 3(5) of the Carl D. Perkins Career and Technical Education Act of 2006 (20 U.S.C. 2302(5));"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3545 "means a program that is one of the following:"
- Tier: regulation
- State election: yes; the state chooses the challenging State academic standards adopted by a State with which a
  program at the secondary level is aligned, and, as the State involved, which licenses it recognizes as a
  recognized postsecondary credential, as career-and-technical-education-defined and
  recognized-postsecondary-credential-defined say, in the statute's words "a State" and "the State involved", which
  may not be the State running the requirement; where it has not chosen, the regulation sets no default
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person in a welding or nursing assistant program at a technical
  school told only a college counts may do more than the rule asks, and a person in a single course that is not a
  sequence of courses, told it counts, may count a program 20 U.S.C. 2302(5) does not reach. The statute names this
  kind second, citing section 3 as a whole: docs/domain/hr1/119hr1enr-title7-part3.md:742 "(ii) a program of
  career and technical education (as defined in section 3 of the Carl D. Perkins Career and Technical Education Act
  of 2006)". The regulation cites section 3(5), the paragraph that defines the term, as the preamble does
  (docs/domain/cms-2454-ifc/2026-11094.xml:505, 91 FR 33357). The preamble reads the definition as reaching only
  those secondary education programs that provide technical skills proficiency (:503). Line 3548 is on 91 FR 33470,
  after the page marker on line 3493. Whether a person's program is one is the agency's determination.

### career-and-technical-education-defined

- Rule: Under the Perkins Act, 20 U.S.C. 2302(5), career and technical education means organized educational
  activities that (A) offer a sequence of courses that (i) provides individuals with rigorous academic content and
  relevant technical knowledge and skills needed to prepare for further education and careers in current or
  emerging professions, which shall be, at the secondary level, aligned with the challenging State academic
  standards adopted by a State under 20 U.S.C. 6311(b)(1); (ii) provides technical skill proficiency or a
  recognized postsecondary credential, which may include an industry-recognized credential, a certificate or an
  associate degree; and (iii) may include prerequisite courses, other than a remedial course, that meet the
  requirements of (A); (B) include competency-based, work-based or other applied learning that supports the
  development of academic knowledge, higher-order reasoning and problem-solving skills, work attitudes,
  employability skills, technical skills, and occupation-specific skills, and knowledge of all aspects of an
  industry, including entrepreneurship, of an individual; (C) to the extent practicable, coordinate between
  secondary and postsecondary education programs through programs of study; and (D) may include career
  exploration at the high school level or as early as the middle grades.
- Citation: Perkins Act sec. 3(5); 20 U.S.C. 2302(5)
- Source: docs/domain/sources/govinfo/20-usc-2302-2024-edition-2026-12-01.html:37 "means organized educational activities that"
- Source: docs/domain/sources/govinfo/20-usc-2302-2024-edition-2026-12-01.html:38 "(A) offer a sequence of courses that"
- Source: docs/domain/sources/govinfo/20-usc-2302-2024-edition-2026-12-01.html:39 "(i) provides individuals with rigorous academic content and relevant technical knowledge and skills needed to prepare for further education and careers in current or emerging professions"
- Source: docs/domain/sources/govinfo/20-usc-2302-2024-edition-2026-12-01.html:39 "which shall be, at the secondary level, aligned with the challenging State academic standards adopted by a State under section 6311(b)(1) of this title;"
- Source: docs/domain/sources/govinfo/20-usc-2302-2024-edition-2026-12-01.html:40 "(ii) provides technical skill proficiency or a recognized postsecondary credential, which may include an industry-recognized credential, a certificate, or an associate degree; and"
- Source: docs/domain/sources/govinfo/20-usc-2302-2024-edition-2026-12-01.html:41 "(iii) may include prerequisite courses (other than a remedial course) that meet the requirements of this subparagraph;"
- Source: docs/domain/sources/govinfo/20-usc-2302-2024-edition-2026-12-01.html:43 "(B) include competency-based, work-based, or other applied learning that supports the development of academic knowledge, higher-order reasoning and problem-solving skills, work attitudes, employability skills, technical skills, and occupation-specific skills, and knowledge of all aspects of an industry, including entrepreneurship, of an individual;"
- Source: docs/domain/sources/govinfo/20-usc-2302-2024-edition-2026-12-01.html:44 "(C) to the extent practicable, coordinate between secondary and postsecondary education programs through programs of study"
- Source: docs/domain/sources/govinfo/20-usc-2302-2024-edition-2026-12-01.html:45 "(D) may include career exploration at the high school level or as early as the middle grades"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3548 "(ii) A program of career and technical education as defined in section 3(5) of the Carl D. Perkins Career and Technical Education Act of 2006 (20 U.S.C. 2302(5));"
- Tier: statute
- State election: yes; the state chooses the challenging State academic standards adopted by a State under
  20 U.S.C. 6311(b)(1), with which a program at the secondary level is aligned, in the statute's words "a State",
  which may not be the State running the requirement; where it has not chosen, the statute sets no default, and the
  alignment reaches a program at the secondary level alone
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; CMS guidance
- Note: Could go either way, so dangerous: a person in a certificate program for a trade, with hands-on training,
  told only a degree program counts may do more than the rule asks, and a person taking one course, or a course
  that leads to no technical skill proficiency or credential, told it counts may count activities (A) does not
  reach. Each "and" binds: the activities offer a sequence of courses meeting (A)(i) and (A)(ii), and include the
  applied learning of (B); (A)(iii) and (D) say what the activities "may include", and (C) applies "to the extent
  practicable". Left out under decision record 0015's first exception, because none can exclude a program: the
  terms defined elsewhere in 2302 that follow "may include" in (A)(i), (A)(ii) and (D), the kinds of applied
  learning after "or other" in (B), and the examples after "which may include" in (C), each read on lines 39 to 45.
  Recognized postsecondary credential is recognized-postsecondary-credential-defined. The State academic standards
  of 20 U.S.C. 6311(b)(1), not stored, are a fact each State publishes, under decision record 0015's second
  exception. State, in 2302, means "each of the several States of the United States, the District of Columbia, the
  Commonwealth of Puerto Rico, and each outlying area"
  (docs/domain/sources/govinfo/20-usc-2302-2024-edition-2026-12-01.html:244). The section opens "Unless
  otherwise specified, in this chapter:" (line 16). Quoted from govinfo's United States Code, 2024 Edition, current
  through 2025-01-06; a search of Public Law 119-21 as enrolled found no amendment of the section (its manifest
  entry). Whether a person's program meets the definition is the agency's determination.

### recognized-postsecondary-credential-defined

- Rule: Under the Perkins Act, 20 U.S.C. 2302(43), a recognized postsecondary credential, one of the two things
  career and technical education may provide under 2302(5)(A)(ii), has the meaning given in 29 U.S.C. 3102(52): a
  credential consisting of an industry-recognized certificate or certification, a certificate of completion of an
  apprenticeship, a license recognized by the State involved or Federal Government, or an associate or
  baccalaureate degree.
- Citation: Perkins Act sec. 3(43); 20 U.S.C. 2302(43); WIOA sec. 3(52); 29 U.S.C. 3102(52)
- Source: docs/domain/sources/govinfo/20-usc-2302-2024-edition-2026-12-01.html:221 "has the meaning given the term in section 3102 of title 29."
- Source: docs/domain/sources/govinfo/29-usc-3102-2024-edition-2026-12-01.html:227 "means a credential consisting of an industry-recognized certificate or certification, a certificate of completion of an apprenticeship, a license recognized by the State involved or Federal Government, or an associate or baccalaureate degree."
- Tier: statute
- State election: yes; the state chooses which licenses it recognizes, as the State involved, in the statute's
  words, which may not be the State running the requirement; where it has not chosen, a license is a recognized
  postsecondary credential only if the Federal Government recognizes it
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; CMS guidance
- Note: Could go either way, so dangerous: a person in a program that ends in an apprenticeship certificate or a
  State license told only a degree counts may do more than the rule asks, and a person in a program that ends in a
  certificate no industry recognizes told it counts may count a program 20 U.S.C. 2302(5)(A)(ii) does not reach,
  unless the program provides technical skill proficiency, the other branch. 29 U.S.C. 3102 opens "In this Act, and
  the core program provisions that are not in this Act, except as otherwise expressly provided:" (line 16), and
  2302(43) brings its paragraph (52) into the Perkins Act. Quoted from govinfo's United States Code, 2024 Edition,
  current through 2025-01-06; a search of Public Law 119-21 as enrolled found no amendment of either section, its
  citations of 3102(52) in a new provision of title 26 amending neither (the manifest entries and increment 2.4's
  inventory). Whether a credential is recognized is a fact the industry, the State or the Federal Government
  holds, and whether a person's program counts is the agency's determination.

### educational-program-high-school

- Rule: The third kind of educational program is a high school as defined in title VIII of the Elementary and
  Secondary Education Act, 20 U.S.C. 7801 et seq.
- Citation: 42 CFR 435.552(b); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3550 "(iii) A high school as defined in title VIII of the Elementary and Secondary Education Act (20 U.S.C. 7801"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3545 "means a program that is one of the following:"
- Tier: regulation
- State election: yes; the state chooses how the diploma a high school grants is defined by the State, and what is
  secondary education as determined under State law, as high-school-defined says, in the statute's words "the
  State" and "State law", which may not be the State running the requirement; where it has not chosen, the
  regulation sets no default
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person aged 19 or older still finishing high school told school
  counts only at a college may do more than the rule asks, and a person in a program that grants no diploma, or
  that does not include grade 12, told it counts as a high school may count enrollment this kind does not reach.
  The statute's definition does not name a high school; the preamble adds it, reading the statute's definition as
  "not exclusive" (docs/domain/cms-2454-ifc/2026-11094.xml:503, 91 FR 33357), and names the definition it uses,
  20 U.S.C. 7801(28) (:507 and :510). TANF's satisfactory attendance at secondary school, 45 CFR 261.2(l), not
  stored, https://www.ecfr.gov/current/title-45/section-261.2, is the preamble's model (:503). The words "as
  defined in title VIII" are read through the definitions section the preamble names, 20 U.S.C. 7801, which is
  section 8101 of the Act (an inference from :505 and :507). Line 3550 is on 91 FR 33470, after the page marker on
  line 3493. Whether a person's school is a high school is the agency's determination.

### high-school-defined

- Rule: Under section 8101(28) of the Elementary and Secondary Education Act, 20 U.S.C. 7801(28), a high school is
  a secondary school that (A) grants a diploma, as defined by the State; and (B) includes, at least, grade 12.
  Under 7801(45), a secondary school is a nonprofit institutional day or residential school, including a public
  secondary charter school, that provides secondary education, as determined under State law, except that the term
  does not include any education beyond grade 12.
- Citation: ESEA sec. 8101(28); ESEA sec. 8101(45); 20 U.S.C. 7801(28); 20 U.S.C. 7801(45)
- Source: docs/domain/sources/govinfo/20-usc-7801-2024-edition-2026-12-01.html:198 "means a secondary school that"
- Source: docs/domain/sources/govinfo/20-usc-7801-2024-edition-2026-12-01.html:199 "(A) grants a diploma, as defined by the State; and"
- Source: docs/domain/sources/govinfo/20-usc-7801-2024-edition-2026-12-01.html:200 "(B) includes, at least, grade 12."
- Source: docs/domain/sources/govinfo/20-usc-7801-2024-edition-2026-12-01.html:284 "means a nonprofit institutional day or residential school, including a public secondary charter school, that provides secondary education, as determined under State law, except that the term does not include any education beyond grade 12."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:507 "The definition of high school at 20 U.S.C. 7801(28) is a secondary school"
- Tier: statute
- State election: yes; the state chooses how the diploma is defined by the State, and what is secondary education
  as determined under State law, in the statute's words "the State" and "State law", which may not be the State
  running the requirement; where it has not chosen, the statute sets no default
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; CMS guidance
- Note: Could go either way, so dangerous: a person at a public charter high school told only a traditional public
  school counts may do more than the rule asks, and a person at a school run for profit, or one that grants no
  diploma the State defines, told it counts may count enrollment the definition does not reach. Each "and" binds:
  the school grants a diploma and includes grade 12, and it is a secondary school. The preamble quotes both
  paragraphs, (28) at docs/domain/cms-2454-ifc/2026-11094.xml:510 and (45) at :515 (91 FR 33357), and it is (45)
  that excludes education beyond grade 12. 7801 defines no nonprofit, and the Higher Education Act's definition,
  nonprofit-institution-under-the-higher-education-act, applies in its own chapter, so the word is read in its
  ordinary meaning here (an inference). A public secondary charter school, which "including" adds, is defined in
  20 U.S.C. 7221i, not stored; "including" cannot narrow the schools (45) reaches, so it has no row (a judgment
  call). State, in 7801, "means each of the 50 States, the District of Columbia, the Commonwealth of Puerto Rico,
  and each of the outlying areas" (docs/domain/sources/govinfo/20-usc-7801-2024-edition-2026-12-01.html:295). The
  section opens "Except as otherwise provided, in this chapter:" (line 18). Quoted from govinfo's United States
  Code, 2024 Edition, current through 2025-01-06; a search of Public Law 119-21 as enrolled found no amendment of
  the section (its manifest entry). The rest of 7801 is left out, because the rule uses no other of its terms (the
  plan's mark of 2026-11-13). Whether a person's school is a high school is the agency's determination.

### educational-program-state-approved-high-school-equivalency

- Rule: The fourth kind of educational program is a State-approved program of study leading to a certificate of
  high school equivalence, for an applicable individual who has not received a high school diploma.
- Citation: 42 CFR 435.552(b); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3554 "(iv) A State-approved program of study leading to a certificate of high school equivalence for an applicable individual who has not received a high school diploma."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3545 "means a program that is one of the following:"
- Tier: regulation
- State election: yes; the state chooses which programs of study leading to a certificate of high school
  equivalence it approves, and the rule does not say which State agency approves; where it has not chosen, no
  program is one of this kind
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state rule
- Note: Could go either way, so dangerous: a person in a State-approved GED class at a community college told only
  a diploma program counts may do more than the rule asks, and a person studying for the test alone, or in a
  program the State has not approved, or who already has a diploma, told it counts may count study this kind does
  not reach. The preamble gives "a GED program offered at a community college" as an example of a State-approved
  program (docs/domain/cms-2454-ifc/2026-11094.xml:510, 91 FR 33357), and reads independent study and self-paced
  online preparation outside one as not counting, a reading of its own. The statute does not name this kind; the
  preamble adds it (:503). TANF's course of study leading to a certificate of general equivalence, 45 CFR 261.2(l),
  not stored, https://www.ecfr.gov/current/title-45/section-261.2, is the preamble's model (:503). Line 3554 is on
  91 FR 33470, after the page marker on line 3493. Whether a program is State-approved is a fact the State holds,
  and whether a person's enrollment counts is the agency's determination.

### work-for-money

- Rule: For § 435.552, work means work in exchange for money; work in exchange for goods or services, which the
  regulation calls in-kind work; and unpaid work other than community service. The first is work in exchange for
  money.
- Citation: 42 CFR 435.552(b); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3556 "Work"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3557 "means:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3559 "(i) Work in exchange for money;"
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person who is self-employed or drives for an app, told only a job
  with an employer counts, may do more than the rule asks, and a person told money received without work, such as
  a pension, counts as work may count hours that are not work. what-matters-most.md section 12 lists the error "Work
  means paid employment"; the correction is that work has three kinds, work in exchange for money, work in exchange for
  goods or services and unpaid work other than community service, the last two being work-for-goods-or-services and
  unpaid-work-other-than-community-service. Income as its own way to meet the requirement,
  § 435.552(a)(6) and (a)(7), is increment 2.5's. The preamble says a person "does not need to be an employee of a
  company or organization to meet this definition" and names self-employment and independent contracting as work
  (docs/domain/cms-2454-ifc/2026-11094.xml:436, 91 FR 33354), and reads the definition as generally aligned with
  SNAP's definition of working at 7 CFR 273.24, not stored, https://www.ecfr.gov/current/title-7/section-273.24
  (:445, 91 FR 33355). The statute does not define work (docs/domain/hr1/119hr1enr-title7-part3.md:576 names it
  only). Line 3559 is on 91 FR 33470, after the page marker on line 3493. Whether a person's hours are work is the
  agency's determination.

### work-for-goods-or-services

- Rule: The second kind of work is work in exchange for goods or services, which the regulation calls in-kind work.
- Citation: 42 CFR 435.552(b); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3560 "(ii) Work in exchange for goods or services"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3560 "in-kind"
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a building superintendent paid in reduced rent, told only paid work
  counts, may do more than the rule asks, and a person told that goods or services received without work count
  may count hours that are not work. what-matters-most.md section 12 lists the error "Work means paid employment"; the
  correction is that work in exchange for goods or services is work, and so is unpaid work other than community service,
  unpaid-work-other-than-community-service. The preamble gives the example of a property manager or building
  superintendent paid in free or reduced rent, and says those hours "would count toward meeting the 80-hour
  requirement" (docs/domain/cms-2454-ifc/2026-11094.xml:440, 91 FR 33355). Line 3560 is on 91 FR 33470, after the
  page marker on line 3493. Whether a person's hours are work is the agency's determination.

### unpaid-work-other-than-community-service

- Rule: The third kind of work is unpaid work, other than community service as § 435.552(b) defines it.
  Community service is a way to meet the requirement of its own, under § 435.552(a)(2).
- Citation: 42 CFR 435.552(b); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3561 "(iii) Unpaid work (other than community service as defined in this paragraph (b))."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3526 "(2) The individual completes not less than 80 hours of community service."
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: an unpaid intern told only paid work counts may do more than the rule
  asks, and a person told any unpaid activity counts, such as study on their own, may count hours that are not
  work. what-matters-most.md section 12 lists the error "Work means paid employment"; the correction is that unpaid work
  other than community service is work, beside work for money and work for goods or services. The preamble names an
  unpaid trial period when applying for a job and an unpaid internship, and says unpaid
  work "can benefit an individual or private entity and does not need to benefit the community"
  (docs/domain/cms-2454-ifc/2026-11094.xml:442, 91 FR 33355); a family caregiver's unpaid caregiving is
  caregiving-hours-below-80-count-as-unpaid-work, which rests on :443. The open question "Does unpaid help given to a
  specific individual outside any organization, or through a group that is neither public nor nonprofit, count as unpaid
  work?" is in docs/domain/open-questions.md. Community service "counts separately as a qualifying activity and thus is
  not counted as work" (:462), and its hours can still be combined with work's under § 435.552(a)(5). SNAP's definition
  of unpaid work, 7 CFR 273.24, not stored, https://www.ecfr.gov/current/title-7/section-273.24, has the work verified
  under standards the State agency sets; the regulation leaves those words out because Medicaid has its own verification
  requirements (:453, footnote 29, 91 FR 33355), which increment 2.6a writes. Line 3561 is on 91 FR 33470, after the
  page marker on line 3493. Whether a person's unpaid hours are work is the agency's determination.

### work-program-wioa-title-i

- Rule: For § 435.552, a work program means a program that is one of the five kinds § 435.552(b) lists. The first
  is a program under title I of the Workforce Innovation and Opportunity Act, Pub. L. 113-128, 29 U.S.C. 3111 et
  seq.
- Citation: 42 CFR 435.552(b); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3563 "Work program"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3564 "means a program that is one of the following:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3567 "(i) A program under title I of the Workforce Innovation and Opportunity Act (WIOA) (Pub. L. 113-128) (29 U.S.C. 3111"
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person in job training through an American Job Center funded under
  WIOA title I, told only SNAP's programs count, may do more than the rule asks, and a person in a training program
  outside the five kinds told any job training counts may count hours a work program does not reach.
  what-matters-most.md section 12 lists the error "Job training programs generally count"; the correction is that a
  program is a work program when it is one of the five kinds § 435.552(b) lists, and
  work-program-state-employment-and-training says why the third kind is open within its words. The statute
  gives work program the meaning of section 6(o)(1) of the Food and Nutrition Act of 2008
  (docs/domain/hr1/119hr1enr-title7-part3.md:746), whose first kind is the same:
  docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html:306 "(A) a program under title I of the
  Workforce Innovation and Opportunity Act". The preamble says the regulation incorporates that definition "with
  one modification" (docs/domain/cms-2454-ifc/2026-11094.xml:482, 91 FR 33356). Title I is the program's own
  authority, cited here and not rowed (the plan's mark of 2026-11-13); its first section, 29 U.S.C. 3111, on State
  workforce development boards, is stored (docs/domain/sources/govinfo/29-usc-3111-2024-edition-2026-12-01.html:16),
  and the rest of title I is not. Whether a program is one under title I is a fact the program and the Department
  of Labor hold, and whether a person's participation counts is the agency's determination.

### work-program-trade-act-section-236

- Rule: The second kind of work program is a program under section 236 of the Trade Act of 1974, 19 U.S.C. 2296.
- Citation: 42 CFR 435.552(b); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3571 "(ii) A program under section 236 of the Trade Act of 1974 (19 U.S.C. 2296);"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3564 "means a program that is one of the following:"
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a worker in training approved under the Trade Act told it does not count may
  do more than the rule asks, and a person told any training after a layoff counts may count hours this kind does not
  reach. what-matters-most.md section 12 lists the error "Job training programs generally count"; the correction is that
  a program is a work program when it is one of the five kinds § 435.552(b) lists, and
  work-program-state-employment-and-training says why the third kind is open within its words. The statute's second kind
  is the same: docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html:307 "(B) a program under section 2296
  of title 19;". Section 236 is training for adversely affected workers, cited here and not rowed (the plan's mark of
  2026-11-13). Its Termination Date note in the stored 2024 Edition, current through 2025-01-06, says:
  docs/domain/sources/govinfo/19-usc-2296-2024-edition-2026-12-01.html:238 "No trade adjustment assistance, vouchers,
  allowances, or other payments or benefits may be provided under this part after June 30, 2022, except as otherwise
  provided, see section 285 of Pub. L." 93-618, "as modified by section 406(a)(7) of Pub. L." 114-27, "set out as notes
  preceding section 2271 of this title." (the line writes the dash in each Public Law number as an HTML entity, given
  here as a hyphen). The stored page for section 2271 carries the same note, ending
  docs/domain/sources/govinfo/19-usc-2271-2024-edition-2026-12-01.html:118 "set out as notes preceding this section.",
  and does not set out section 285. Those notes are stored in the 2024 Edition's page for the part,
  docs/domain/sources/govinfo/19-usc-chapter-12-subchapter-ii-part-2-2024-edition-2026-12-01.html, whose Termination
  Date note sets out section 285. Its (a)(1), at :115, says trade adjustment assistance, vouchers, allowances, and other
  payments or benefits "may not be provided under chapter 2 [this part] after December 31, 2007." Its (a)(2), at :116,
  says "Notwithstanding paragraph (1), a worker shall continue to receive trade adjustment" assistance "benefits and
  other benefits under chapter 2 for any week for which the worker meets the eligibility requirements of that chapter,
  if on or before December 31, 2007, the worker is" (A) "certified as eligible for trade adjustment assistance benefits
  under chapter 2 of this title [this part]; and" (:117) and (B) "otherwise eligible to receive trade adjustment
  assistance benefits under chapter 2." (:118). Section 406(a)(7) of Pub. L. 114-27 has section 285, "as in effect on
  Jan. 1, 2014, shall be applied and administered" beginning July 1, 2021, subject to section 406(b) (:126), "in subsec.
  (a), by substituting" June 30, 2022 for December 31, 2007 wherever appearing (:127). Section 406(b) keeps chapters 2,
  3, 5 and 6 of title II as in effect on June 29, 2015 "on and after July 1, 2021" (:63) for workers certified "pursuant
  to petitions filed under section 221 of that Act [19 U.S.C. 2271] before July 1, 2021;" (:64). Section 285 does not
  name training. That training under section 236, which the part page holds as § 2296 (line 1391), is one of the other
  benefits under chapter 2 that a worker certified on or before June 30, 2022 and otherwise eligible continues to
  receive is an inference from those lines. Whether the text set out on lines 114 to 125 is section 285 as in effect on
  Jan. 1, 2014 was not checked, and the edition does not reflect law after 2025-01-06. Whether a program under section
  236 runs for a person is a fact the Department of Labor holds, under decision record 0015's second exception, and
  whether a person's participation counts is the agency's determination.

### work-program-state-employment-and-training

- Rule: The third kind of work program is a program of employment and training operated or supervised by a State
  or political subdivision of a State that meets standards approved by the Governor of the State, including a
  program under section 6(d)(4) of the Food and Nutrition Act of 2008, 7 U.S.C. 2015(d)(4), other than a
  supervised job search program or job search training program. Such a program may include supervised job search
  or job search training as subsidiary activities, as long as that activity is less than half the required hours
  of the program.
- Citation: 42 CFR 435.552(b); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3572 "(iii) A program of employment and training operated or supervised by a State or political subdivision of a State that meets standards approved by the Governor of the State, including a program under subsection (d)(4) of section 6 of the Food and Nutrition Act of 2008 (7 U.S.C. 2015(d)(4)), other than a supervised job search program or job search training program. However, a program under this subsection may include supervised job search or job search training as subsidiary activities as long as such activity is less than half the required hours of the program;"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3564 "means a program that is one of the following:"
- Tier: regulation
- State election: yes; the state chooses through its Governor the standards a program operated or supervised by
  the State or a political subdivision must meet, and the State or political subdivision chooses which programs
  of employment and training it operates or supervises; where it has not chosen, the regulation sets no default
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; CMS guidance
- Note: Could go either way, so dangerous: a person in a county-run job training program that meets the Governor's
  standards, told only SNAP's employment and training counts, may do more than the rule asks, and a person whose program
  is mostly job search, told it counts, may count hours this kind does not reach. what-matters-most.md section 12 lists
  the error "Job training programs generally count"; the correction is that a program is a work program when it is one
  of the five kinds § 435.552(b) lists. Until its correction of 2026-12-01, section 12's own correction called the five
  a closed list, which was wrong as well, since this kind takes programs by what they are and not by name. The kind is
  open within its words: any program of employment and training a State or political subdivision operates or supervises
  that meets standards the Governor approves, of which SNAP's employment and training program under 7 U.S.C. 2015(d)(4)
  is one ("including"). SNAP's program is stored for this Note, cited and not rowed (the plan's mark of 2026-11-13):
  paragraph (d)(4), Employment and training, opens at
  docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html:119, and defines an employment and training
  program at :128, with supervised job search programs and job search training programs among its components at :129 and
  :130. The statute's third kind stops at "other than a supervised job search program or job search training program"
  (:308). The sentence on subsidiary activities is the regulation's own, and the preamble says it follows SNAP's
  regulation at 7 CFR 273.24(a)(3)(iii), not stored, https://www.ecfr.gov/current/title-7/section-273.24, so that job
  search "is not the primary component" (docs/domain/cms-2454-ifc/2026-11094.xml:484, 91 FR 33356, with footnote 31's
  case studies at :493). The regulation and the statute are read here as consistent, since a program whose job search is
  less than half its hours is not a job search program (an inference from their words; the preamble gives no other
  reading). What the required hours of the program are is the program's to say. Whether a program meets the Governor's
  standards is a fact the State holds, and whether a person's participation counts is the agency's determination.

### work-program-for-veterans-dol-or-va

- Rule: The fourth kind of work program is a program of employment and training for veterans operated by the
  Department of Labor or the Department of Veterans Affairs. For this paragraph, any employment and training
  program of the Department of Labor or Veterans Affairs that serves veterans must be an approved work program.
- Citation: 42 CFR 435.552(b); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3573 "(iv) A program of employment and training for veterans operated by the Department of Labor or the Department of Veterans Affairs. For the purposes of this paragraph, any employment and training program of the Department of Labor or Veterans Affairs that serves veterans must be an approved work program; and"
- Source: docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html:309 "(D) a program of employment and training for veterans operated by the Department of Labor or the Department of Veterans Affairs, and approved by the Secretary; and"
- Source: docs/domain/hr1/119hr1enr-title7-part3.md:746 "has the meaning given such term in section 6(o)(1) of the Food and Nutrition Act of 2008."
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; CMS guidance
- Note: Could go either way, so dangerous: a veteran in a Department of Labor or Veterans Affairs program for
  veterans, told it must also be approved by the Secretary of Agriculture, may do more than the rule asks if the
  regulation governs, and a veteran told any such program counts may count hours the statute does not reach if
  its approval governs. what-matters-most.md section 12 lists the error "Job training programs generally count"; the
  correction is that a program is a work program when it is one of the five kinds § 435.552(b) lists, and
  work-program-state-employment-and-training says why the third kind is open within its words. The statute gives work
  program the meaning of 7 U.S.C. 2015(o)(1), whose fourth kind
  needs the Secretary's approval, and the preamble reads that Secretary as the Secretary of Agriculture
  (docs/domain/cms-2454-ifc/2026-11094.xml:482, "approved by the Secretary of the U.S. Department of Agriculture
  (USDA)", 91 FR 33356). The regulation drops the approval and adds its second sentence. The preamble says the
  regulation incorporates the statute's definition "with one modification as described further in this section"
  (:482), and the modification it then describes is the subsidiary job search of the third kind (:484); it says
  nothing else of veterans in its discussion of work programs, :481 to :500. Which governs is the open question
  "Does a work program for veterans need the approval of the Secretary of Agriculture?", in
  docs/domain/open-questions.md; this row picks no side. No provision names which programs for veterans the
  Departments operate (the plan's mark of 2026-11-13). Line 3573 is on 91 FR 33470, after the page marker on line
  3493. Whether a person's participation counts is the agency's determination.

### work-program-workforce-partnership

- Rule: The fifth kind of work program is a workforce partnership under section 6(d)(4)(N) of the Food and
  Nutrition Act of 2008, 7 U.S.C. 2015(d)(4)(N).
- Citation: 42 CFR 435.552(b); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3574 "(v) A workforce partnership under subsection (d)(4)(N) of section 6 of the Food and Nutrition Act of 2008 (7 U.S.C. 2015(d)(4)(N))."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3564 "means a program that is one of the following:"
- Tier: regulation
- State election: yes; the state chooses through its SNAP agency whether to certify programs to the Secretary of
  Agriculture as workforce partnerships, as workforce-partnership-defined says; where it has not chosen, a
  program the Secretary certifies is still one
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person training with an employer's certified workforce partnership,
  told only government programs count, may do more than the rule asks, and a person in an employer's program that
  has not been certified, told it counts, may count hours this kind does not reach. what-matters-most.md section 12
  lists the error "Job training programs generally count"; the correction is that a program is a work program when it is
  one of the five kinds § 435.552(b) lists, and work-program-state-employment-and-training says why the third kind is
  open within its words. The statute's fifth kind is
  the same: docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html:310 "(E) a workforce partnership
  under subsection (d)(4)(N).". What a workforce partnership is, is workforce-partnership-defined, and how it is
  certified is workforce-partnership-certification. Neither the regulation nor 7 U.S.C. 2015(d)(4)(B)(ii) sets a
  condition on a participant's own household, though the certification speaks of assisting participants who are
  members of households participating in SNAP (a reading of their words; a judgment call). Line 3574 is on
  91 FR 33470, after the page marker on line 3493. Whether a person's participation counts is the agency's
  determination.

### workforce-partnership-defined

- Rule: Under section 6(d)(4)(B)(ii) of the Food and Nutrition Act of 2008, 7 U.S.C. 2015(d)(4)(B)(ii), a
  workforce partnership is a program that (aa) is operated by a private employer, an organization representing
  private employers, or a nonprofit organization providing services relating to workforce development, or by an
  entity identified as an eligible provider of training services under section 122(d) of the Workforce Innovation
  and Opportunity Act, 29 U.S.C. 3152(d); (bb) the Secretary certifies, or the State agency certifies to the
  Secretary, (AA) would assist participants who are members of households participating in the supplemental
  nutrition assistance program in gaining high-quality, work-relevant skills, training, work, or experience that
  will increase the ability of the participants to obtain regular employment; (BB) would provide participants
  with not less than 20 hours per week of training, work, or experience under (AA); (CC) would not use any funds
  authorized to be appropriated by the Act; (DD) would provide sufficient information, on request by the State
  agency, for the State agency to determine that participants who are members of households participating in the
  supplemental nutrition assistance program are fulfilling any applicable work requirement under 2015(d) or (o);
  (EE) would be willing to serve as a reference for such participants for future employment or work-related
  programs; and (FF) meets any other criteria established by the Secretary; and (cc) is in compliance with the
  Fair Labor Standards Act of 1938, 29 U.S.C. 201 et seq., if applicable. A workforce partnership includes a
  multistate program.
- Citation: FNA sec. 6(d)(4)(B)(ii); 7 U.S.C. 2015(d)(4)(B)(ii)
- Source: docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html:143 "means a program that"
- Source: docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html:144 "(aa) is operated by"
- Source: docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html:145 "(AA) a private employer, an organization representing private employers, or a nonprofit organization providing services relating to workforce development; or"
- Source: docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html:146 "(BB) an entity identified as an eligible provider of training services under section 122(d) of the Workforce Innovation and Opportunity Act (29 U.S.C. 3152(d));"
- Source: docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html:148 "(bb) the Secretary certifies, or the State agency certifies to the Secretary"
- Source: docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html:149 "would assist participants who are members of households participating in the supplemental nutrition assistance program in gaining high-quality, work-relevant skills, training, work, or experience that will increase the ability of the participants to obtain regular employment;"
- Source: docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html:150 "would provide participants with not less than 20 hours per week of training, work, or experience under subitem (AA);"
- Source: docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html:151 "(CC) would not use any funds authorized to be appropriated by this chapter;"
- Source: docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html:152 "(DD) would provide sufficient information, on request by the State agency, for the State agency to determine that participants who are members of households participating in the supplemental nutrition assistance program are fulfilling any applicable work requirement under this subsection or subsection (o);"
- Source: docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html:153 "(EE) would be willing to serve as a reference for participants who are members of households participating in the supplemental nutrition assistance program for future employment or work-related programs; and"
- Source: docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html:154 "(FF) meets any other criteria established by the Secretary"
- Source: docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html:156 "(cc) is in compliance with the Fair Labor Standards Act of 1938 (29 U.S.C. 201 et seq.), if applicable."
- Source: docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html:158 "includes a multistate program."
- Tier: statute
- State election: yes; the state chooses through its SNAP agency whether to certify programs to the Secretary
  as workforce partnerships; where it has not chosen, a program the Secretary certifies is still one
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; CMS guidance
- Note: Could go either way, so dangerous: a person in a certified program run by a nonprofit or a group of
  employers, told only a program the State runs counts, may do more than the rule asks, and a person in an
  employer's training program that no one has certified, told it counts, may count hours a workforce partnership
  does not reach. Each "and" binds: the program meets (aa), (bb) and (cc), and the certification covers each of
  (AA) to (FF). (AA) and (BB) are each "subject to subparagraph (N)(ii)" (lines 149 and 150), and (FF) goes on "on
  the condition that the Secretary shall not establish any additional criteria that would impose significant
  paperwork burdens on the workforce partnership" (line 154). The Secretary is the Secretary of Agriculture, as
  the preamble reads the same Act (docs/domain/cms-2454-ifc/2026-11094.xml:482); the Act's definitions section,
  7 U.S.C. 2012, is not stored. The list of eligible providers of training services under 29 U.S.C. 3152(d) is one
  each State keeps, a fact the State publishes, under decision record 0015's second exception, and 3152 is stored
  (docs/domain/sources/govinfo/29-usc-3152-2024-edition-2026-12-01.html). Whether the Fair Labor Standards Act
  applies is the certification's concern under (cc), and the Act is not stored. The definitions apply "In this
  chapter" (line 127). Quoted from govinfo's United States Code, 2025 Edition, current through 2026-01-23, whose
  Amendments note names Public Law 119-21 for subsections (f) and (o) and not (d) (its manifest entry). Whether a
  program is certified is a fact the Secretary and the State agency hold, and whether a person's participation
  counts is the agency's determination.

### workforce-partnership-certification

- Rule: Under section 6(d)(4)(N)(i) of the Food and Nutrition Act of 2008, 7 U.S.C. 2015(d)(4)(N)(i), in
  certifying that a program meets (AA) and (BB) of 2015(d)(4)(B)(ii)(I)(bb) to be certified as a workforce
  partnership, the Secretary or the State agency requires the program to submit sufficient information that
  describes (I) the services and activities of the program that would provide participants with not less than
  20 hours per week of training, work, or experience under those subitems; and (II) how the program would provide
  those services and activities so that they would directly enhance the employability or job readiness of the
  participant.
- Citation: FNA sec. 6(d)(4)(N)(i); 7 U.S.C. 2015(d)(4)(N)(i)
- Source: docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html:188 "In certifying that a program meets the requirements of subitems (AA) and (BB) of subparagraph (B)(ii)(I)(bb) to be certified as a workforce partnership, the Secretary or the State agency shall require that the program submit to the Secretary or State agency sufficient information that describes"
- Source: docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html:189 "(I) the services and activities of the program that would provide participants with not less than 20 hours per week of training, work, or experience under those subitems; and"
- Source: docs/domain/sources/govinfo/7-usc-2015-2025-edition-2026-12-01.html:190 "(II) how the program would provide services and activities described in subclause (I) that would directly enhance the employability or job readiness of the participant."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3574 "(v) A workforce partnership under subsection (d)(4)(N) of section 6 of the Food and Nutrition Act of 2008 (7 U.S.C. 2015(d)(4)(N))."
- Tier: statute
- State election: yes; the state chooses through its SNAP agency whether to certify programs as workforce
  partnerships, and if it does, it requires this information; where it has not chosen, the Secretary's
  certification requires it
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; CMS guidance
- Note: Could go either way, so dangerous: a person in a certified workforce partnership who works fewer than
  20 hours a week in it, told the program's 20 hours a week are theirs to meet, may do more than the rule asks,
  and a person told a program counts before it is certified may count hours this kind does not reach. The 20 hours
  a week describe what the program would provide; the person's own hours count under § 435.552(a)(3) and (a)(5), at
  80 a month (an inference from both texts). Left out under decision record 0015's first exception, because none
  changes whether a person's participation counts for Medicaid: (N)(ii), a State agency's use of a partnership to
  supplement its program; (N)(iii), the State agency's list of certified partnerships and its offer of the list to
  household members, the list a fact the State agency holds, at line 195; (N)(iv), the effect on other workers and
  on selection; and (N)(v), the limits on reporting, whose (IV), information for the State agency to verify a
  participant's work requirements, is cited for increment 2.6a at line 208. Quoted from govinfo's United States
  Code, 2025 Edition, current through 2026-01-23, whose Amendments note names Public Law 119-21 for subsections (f)
  and (o) and not (d) (its manifest entry). Whether a program is certified is a fact the Secretary and the State
  agency hold.

### school-determines-enrollment-status

- Rule: An applicable individual's enrollment status in an educational program, full-time, half-time or less than
  half-time, is determined by the school or institution.
- Citation: 42 CFR 435.552(c); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3578 "An applicable individual's enrollment status in an educational program (full-time, half-time, less than half-time) is determined by the school or institution."
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a student whose school counts them as half-time, told the State counts
  their credits by a measure of its own, may take on more hours than the rule asks, and a student told any
  enrollment is half-time may rely on enrollment the school counts as less than half-time. what-matters-most.md section
  12 lists the error "6 credit hours is half-time"; the correction is that the school or institution determines whether
  a load is half-time, and 6 credit hours less than half-time count as 77.94 hours a month, below 80,
  six-credit-hours-less-than-half-time-count-as-77-point-94-hours. The preamble says the
  State "shall use the enrollment status determined by the school or institution" and "This standard applies to
  all educational programs under new" § 435.552(b) (docs/domain/cms-2454-ifc/2026-11094.xml:523, 91 FR 33358).
  Its reasons are the Department of Education's half-time student, which defers to the institution,
  half-time-student-as-the-institution-determines, and SNAP's student rule at 7 CFR 273.5(b)(10), not stored,
  https://www.ecfr.gov/current/title-7/section-273.5. The preamble adds that the status is reported to the
  National Student Clearinghouse, a data source a State can use to verify enrollment (:523), which increment 2.6a
  writes. The statute says "at least half-time" and does not say who decides
  (docs/domain/hr1/119hr1enr-title7-part3.md:582). Line 3578 is on 91 FR 33470, after the page marker on line
  3493. A person's enrollment status is a fact the school or institution holds, and whether their enrollment meets
  the requirement is the agency's determination.

### enrollment-begins-first-day-of-term

- Rule: The individual's enrollment status begins on the first day of the school term for the educational program.
- Citation: 42 CFR 435.552(c)(1); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3580 "(1) The enrollment status of the individual begins on the first day of the school term for the educational program."
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a student whose term starts on the first day of a month, for example
  September 1, told their status begins only when the term's add and drop period ends, may look for other hours for that
  month, which their status covers in full, and a student told it begins when they register may count months before the
  term's first day. The open question "Does the month in which a student's enrollment status begins partway count as a
  month of enrollment?" is in docs/domain/open-questions.md. The preamble says the rule follows SNAP's student rules at
  7 CFR 273.5(c), not stored, https://www.ecfr.gov/current/title-7/section-273.5
  (docs/domain/cms-2454-ifc/2026-11094.xml:524, 91 FR 33358). What happens between terms is
  enrollment-continues-through-vacation-and-recess. Line 3580 is on 91 FR 33470, after the page marker on line 3493. The
  first day of a term is a fact the school holds, and whether a person was enrolled in a month is the agency's
  determination.

### enrollment-continues-through-vacation-and-recess

- Rule: The enrollment status continues through normal periods of attendance, vacation and recess. During
  vacation and recess, the enrollment status is based on the individual's status just before the school break.
- Citation: 42 CFR 435.552(c)(2); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3581 "(2) The enrollment status will continue through normal periods of attendance, vacation, and recess. During periods of vacation and recess, the enrollment status shall be based on the individual's status just prior to the school break."
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a full-time student told the summer or winter break is a month with no school
  may look for 80 hours of work they do not need, and a student who was less than half-time before a break, told the
  break counts as a month of school on its own, may not add the other hours their status needs. That such a student
  keeps their less than half-time status through the break, and with it the hours their credit hours count under
  § 435.552(d), is a reading of (c)(2), which keeps the "status" (line 3581), with (d)(1)(i), which counts "each one
  credit hour of instruction" (line 3589) (an inference). That inference is one reading of the open question "Does a
  student enrolled less than half-time before a school break count their credit hours in a break month?", which is in
  docs/domain/open-questions.md. The preamble's reason is that a break is too short to apply for, start and work 80
  hours at a job (docs/domain/cms-2454-ifc/2026-11094.xml:524, 91 FR 33358). Its example of a student who graduates from
  high school and starts community college in the fall is school-break-keeps-the-status-before-the-break. Line 3581 is
  on 91 FR 33470, after the page marker on line 3493. Whether a period is a vacation or recess is a fact the school
  holds, and a person's status during it is the agency's determination.

### enrollment-ends-at-end-of-month-of-leaving

- Rule: The enrollment status ends at the end of the month in which the student is expelled, withdraws, completes
  the school term and is not registered for the next school term (optional terms such as winter or summer
  sessions excluded), or graduates, unless the student is enrolled in another educational program.
- Citation: 42 CFR 435.552(c)(3); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3582 "(3) The enrollment status will end at the end of the month that the student is expelled, withdraws, completes the school term and is not registered for the next school term (excluding optional terms such as winter or summer sessions), or graduates (unless the student is enrolled in another educational program)."
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a student who withdraws mid-month, told their status ended that day,
  may look for hours the rest of the month does not need, and a student who finished a term and did not register
  for the next, told the gap is a break, may count months after their status ended. A student not registered for
  an optional summer or winter session is not, by that alone, out of school. The preamble's example of a student
  enrolled in another educational program is a high school graduate already enrolled in a community college whose
  term has not begun (docs/domain/cms-2454-ifc/2026-11094.xml:525, 91 FR 33358). The open question "By when must a
  student be registered for the next school term for their enrollment status to continue?" is in
  docs/domain/open-questions.md. Line 3582 is on 91 FR 33470, after the page marker on line 3493. Whether and when a
  student left is a fact the school holds, and a person's status is the agency's determination.

### less-than-half-time-credit-hour-times-3-a-week

- Rule: If an applicable individual is enrolled in an educational program less than half-time, as the school
  determines, the educational program hours are as § 435.552(d) says. For a program that uses credit hours, each
  credit hour of instruction is multiplied by 3 to get the education hours in a week.
- Citation: 42 CFR 435.552(d), (d)(1) and (d)(1)(i); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3586 "If an applicable individual is enrolled in an educational program for less than half-time as determined by the school, the educational program hours shall be the following:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3588 "(1) For educational programs that use credit hours:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3589 "(i) Multiply the number of each one credit hour of instruction by 3 to get the total of education hours in a week."
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a student taking 4 credit hours, told only time in class counts, may
  count 4 hours a week where the rule counts 12 and look for hours they do not need, and a student told every
  credit counts for more than 3 hours a week may come up short. The preamble reads 1 credit hour as 1 hour of
  instruction and 2 hours of work outside class, based on the Carnegie Unit
  (docs/domain/cms-2454-ifc/2026-11094.xml:530 and :533, 91 FR 33358, with footnote 34's secondary source at :552),
  and says the Carnegie Unit is used in the credit hour definition at 34 CFR 600.2, which approximates "One hour of
  classroom or direct faculty instruction and a minimum of two hours of out-of-class student work each week"
  (docs/domain/sources/ecfr/2026-11-27/34-cfr-600.2.xml:45), and in the Department of Education's guidance of
  2011, GEN-11-06, not stored, https://fsapartners.ed.gov/sites/default/files/attachments/dpcletters/GEN1106.pdf
  (:536, footnote 35 at :561). The regulation states the factor of 3 itself, so neither source changes it. The
  month's total is weekly-education-hours-times-weeks-in-a-month. Line 3589 is on 91 FR 33470, after the page
  marker on line 3493. A program's credit hours are a fact the school holds, and a person's hours are the agency's
  determination.

### weekly-education-hours-times-weeks-in-a-month

- Rule: For a program that uses credit hours, the weekly total under § 435.552(d)(1)(i) is multiplied by 4.33
  weeks to get the total hours in a 1-month period.
- Citation: 42 CFR 435.552(d)(1)(ii); 91 FR 33470
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3590 "(ii) Multiply the weekly total as determined under paragraph (d)(1)(i) of this section by 4.33 weeks to get total hours in a 1-month period."
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a student told a month is 4 weeks counts 12 hours for each credit hour
  where the rule counts 12.99 and may look for hours they do not need, and a student told a month is 5 weeks may
  count hours the rule does not give. The preamble works the figure for 1 credit hour, 3 hours a week "for a total
  of 12.99 hours in a month" (docs/domain/cms-2454-ifc/2026-11094.xml:533, 91 FR 33358), and footnote 33 gives
  4.33 as 52 weeks divided by 12 months (:546). This row carries the preamble's 12.99, which the inventory had as
  a row of its own. Line 3590 is on 91 FR 33470, after the page marker on line 3493. A person's hours in a month
  are the agency's determination.

### non-credit-hour-programs-count-class-and-activity-hours

- Rule: If an applicable individual is enrolled in an educational program less than half-time, as the school
  determines, the educational program hours are as § 435.552(d) says. For an educational program that does not use
  credit hours, the hours spent attending class and participating in educational activities count towards meeting
  the requirement.
- Citation: 42 CFR 435.552(d) and (d)(2); 91 FR 33470-33471
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3592 "(2) For educational programs that do not use credit hours, the hours spent"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3594 "attending class and participating in educational activities will count towards meeting this requirement."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3586 "If an applicable individual is enrolled in an educational program for less than half-time as determined by the school"
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person in a welding course that counts clock hours, told only time in
  a classroom counts, may leave out lab or shop hours and look for hours they do not need, and a person told study
  on their own counts as an educational activity may count hours the program does not. Like the rest of
  § 435.552(d), it applies when the person is enrolled less than half-time as the school determines. The
  preamble's examples, in which an hour of hands-on training, lab work or clinical activity counts as an hour, are
  non-credit-programs-count-hands-on-lab-and-clinical-hours. The preamble says SNAP and TANF use similar standards
  (docs/domain/cms-2454-ifc/2026-11094.xml:582 and footnote 37 at :592, 91 FR 33359), citing 7 CFR 273.24(a)(1)
  and (a)(3) and 273.7(e)(4)(i) (:585), not stored, https://www.ecfr.gov/current/title-7/section-273.7. Line 3592
  is on 91 FR 33470 and line 3594 on 91 FR 33471, either side of the page marker on line 3593. A person's hours are
  the agency's determination.

### combination-of-activities-defined

- Rule: An applicable individual may demonstrate community engagement for a month by engaging in any combination of
  the activities in § 435.552(a)(1) to (a)(4), work, community service, a work program and an educational program,
  for a total of not less than 80 hours.
- Citation: 42 CFR 435.552(e); 91 FR 33471
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3599 "An applicable individual may demonstrate community engagement for a month if the individual engages in any combination of activities described in paragraphs (a)(1) through (4) of this section for a total of not less than 80 hours."
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person with 50 hours of work and 30 of community service, told each
  activity needs 80 hours, may look for hours they do not need, and a person told hours from different months, or
  hours of an activity outside (a)(1) to (a)(4), add to the total may count hours that do not. what-matters-most.md
  section 12 lists the error "Each activity needs 80 hours"; the correction is that the 80 hours are a total for the
  month across the activities combined. It says nearly what
  § 435.552(a)(5) says, combination-of-activities-at-least-80-hours; each paragraph has its own row because each
  takes its own text (decision record 0006). (e)(1) to (e)(4) say how the hours are combined; (e)(2), the hours
  for work, community service and a work program determined separately, with its (i) and (ii), is increment 2.5's.
  The statute: docs/domain/hr1/119hr1enr-title7-part3.md:584. Line 3599 is on 91 FR 33471, after the page marker
  on line 3593. A person's total is the agency's determination.

### school-hours-combined-only-when-less-than-half-time

- Rule: The hours for work under § 435.552(a)(1), community service under (a)(2) and a work program under (a)(3)
  need only be combined with educational program hours if the individual is enrolled in an educational program
  less than half-time.
- Citation: 42 CFR 435.552(e)(1); 91 FR 33471
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3601 "(1) The hours for work under paragraph (a)(1) of this section, community service under paragraph (a)(2) of this section, and participating in a work program under paragraph (a)(3) of this section, need only be combined with educational program hours if the individual is enrolled in an educational program less than half-time."
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a student enrolled at least half-time, told they must add work or
  community service hours to their school hours, may do more than the rule asks, and a student enrolled less than
  half-time, told their school hours need nothing added, may count school alone short of 80. what-matters-most.md
  section 12 lists the error "Half-time school contributes hours toward 80"; the correction is that school hours are
  combined with the other activities' when enrollment is less than half-time, and enrollment at least half-time meets
  the requirement on its own. The preamble's reason
  is that a student enrolled at least half-time "would already have demonstrated community engagement as specified
  at" § 435.552(a)(4) (docs/domain/cms-2454-ifc/2026-11094.xml:627, 91 FR 33360),
  educational-program-at-least-half-time, and no-combining-school-hours-when-at-least-half-time says the same from
  (a)(5). Line 3601 is on 91 FR 33471, after
  the page marker on line 3593. Whether a person is enrolled less than half-time is the school's determination
  under § 435.552(c), and whether their combined hours meet the requirement is the agency's.

### less-than-half-time-hours-calculated-under-d

- Rule: The hours for less than half-time enrollment in an educational program must be calculated as
  § 435.552(d) provides.
- Citation: 42 CFR 435.552(e)(3); 91 FR 33471
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3605 "(3) The hours for less than half-time enrollment in an educational program must be calculated as provided in paragraph (d) of this section."
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a student in a credit-hour program, told only hours in class are added,
  may undercount their school hours and look for hours they do not need, and a student told their school's own
  count of study time is added may count hours § 435.552(d) does not give. How (d) counts them is
  less-than-half-time-credit-hour-times-3-a-week, weekly-education-hours-times-weeks-in-a-month and
  non-credit-hour-programs-count-class-and-activity-hours. Line 3605 is on 91 FR 33471, after the page marker on
  line 3593. A person's hours are the agency's determination.

### hours-added-together-for-the-total

- Rule: After the agency determines an applicable individual's hours for work, completing community service,
  participating in a work program and less than half-time enrollment in an educational program, the hours must be
  added together. Adding them gives the total hours for the combined activities.
- Citation: 42 CFR 435.552(e)(4); 91 FR 33471
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3606 "(4) After the agency determines an applicable individual's hours for work, completing community service, participating in a work program, and less than half-time enrollment in an educational program, the hours must be added together. Adding the hours will provide the total hours for the combined activities."
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person told only their largest activity counts may look for hours
  they do not need, and a person told hours of one activity count twice, such as community service counted as
  work and as community service, may count hours that are not there. what-matters-most.md section 12 lists the error
  "Each activity needs 80 hours"; the correction is that the activities' hours are added together for the month's total.
  Community service counts separately and not
  as work (docs/domain/cms-2454-ifc/2026-11094.xml:462, 91 FR 33355), as unpaid-work-other-than-community-service
  says. The preamble's example adds 4 credit hours, 51.96 hours, to 30 hours of paid work for 81.96 (:628,
  91 FR 33360); that the State may stop counting there is state-may-stop-counting-once-80-hours-are-shown. Line
  3606 is on 91 FR 33471, after the page marker on line 3593. A person's total is the agency's determination.

### half-time-student-as-the-institution-determines

- Rule: For the title IV programs of the Higher Education Act, a half-time student is, except as the definition's
  paragraph (2) provides, an enrolled student carrying a half-time academic workload, as determined by the
  institution, that amounts to at least half of the workload of the applicable minimum requirement in the
  definition of a full-time student. Under paragraph (2), a student enrolled solely in a program of study by
  correspondence is a half-time student if carrying a workload of at least 12 hours of work a week, or earning at
  least six credit hours per semester, trimester or quarter, and no such student is more than a half-time student.
  For an undergraduate in a program that measures progress in credit hours and uses standard terms, the full-time
  minimum is 12 semester hours or 12 quarter hours per academic term.
- Citation: 34 CFR 668.2(b); eCFR 2026-11-27
- Source: docs/domain/sources/ecfr/2026-11-27/34-cfr-668.2.xml:161 "an enrolled student who is carrying a half-time academic workload, as determined by the institution, that amounts to at least half of the workload of the applicable minimum requirement outlined in the definition of a full-time student."
- Source: docs/domain/sources/ecfr/2026-11-27/34-cfr-668.2.xml:162 "(2) A student enrolled solely in a program of study by correspondence who is carrying a workload of at least 12 hours of work per week, or is earning at least six credit hours per semester, trimester, or quarter. However, regardless of the work, no student enrolled solely in correspondence study is considered more than a half-time student."
- Source: docs/domain/sources/ecfr/2026-11-27/34-cfr-668.2.xml:141 "For an undergraduate student, an institution's minimum standard must equal or exceed one of the following minimum requirements, based on the type of program:"
- Source: docs/domain/sources/ecfr/2026-11-27/34-cfr-668.2.xml:142 "(1) For a program that measures progress in credit hours and uses standard terms (semesters, trimesters, or quarters), 12 semester hours or 12 quarter hours per academic term."
- Source: docs/domain/sources/ecfr/2026-11-27/34-cfr-668.2.xml:38 "(b) The following definitions apply to all Title IV, HEA programs:"
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; eCFR amendment
- Note: Could go either way, so dangerous: a student taking 6 semester hours that their school counts as
  half-time, told 6 hours can never be half-time, may look for hours they do not need, and a student told 6 hours
  is always half-time may rely on a load their school counts as less than half-time. This definition governs the
  title IV programs, not § 435.552, under which the school or institution determines enrollment status,
  school-determines-enrollment-status. It is here because the preamble rests a reading on it: "6 semester hours for
  an academic term could be sufficient for half-time enrollment", as the institution determines
  (docs/domain/cms-2454-ifc/2026-11094.xml:574, 91 FR 33359), which is
  six-semester-hours-can-be-half-time-if-the-institution-says-so. The full-time definition's other minimums, for
  programs without terms or with nonstandard terms, clock hours, a series of courses, cooperative education,
  correspondence and subscription-based programs (lines 143 to 153), are not restated, since the preamble names
  only the standard-term figure and calls the standards "illustrative" (:574). Read from the eCFR's versioner as of
  2026-11-27 (its manifest entry). A person's enrollment status is a fact the school holds.

### state-must-offer-every-way-to-meet-the-requirement

- Rule: The preamble says the statute requires States to make available all of the ways to demonstrate community
  engagement that section 1902(xx)(2) of the Act lists, that a State may not make only a subset of them available,
  such as allowing a work program but not community service, and that applicable individuals must be allowed to
  demonstrate community engagement by meeting any one or more of the conditions in § 435.552.
- Citation: Preamble to 42 CFR 435.552(a); 91 FR 33354
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:434 "We note that the statute requires States to make all of the options for demonstrating community engagement listed in section 1902(xx)(2) of the Act available."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:434 "States are not permitted to make only a subset of these options available, such as by allowing individuals to demonstrate community engagement through participation in a work program but not by completing community service."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:434 "Applicable individuals must be allowed to demonstrate community engagement by meeting any one or more of the conditions described at new"
- Tier: preamble
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: Could go either way, so dangerous: a person told their State counts only paid work may give up community
  service or school that would meet the requirement, and a person told the State must therefore find them a place
  in a work program may wait for one, since the preamble says "We are not requiring States to establish new work
  programs" (docs/domain/cms-2454-ifc/2026-11094.xml:499, 91 FR 33357). The regulation's own words are
  one-or-more-ways-meets-the-requirement-for-a-month. Line 434 is on 91 FR 33354, between the page markers on lines
  418 and 439. Whether a person meets one of the conditions is the agency's determination.

### self-employment-and-independent-contracting-are-work

- Rule: The preamble says a person does not need to be an employee of a company or organization to meet the
  definition of work, and that working for oneself, by being self-employed through starting or owning a business,
  or as an independent contractor, meets the definition of work at § 435.552(b).
- Citation: Preamble to 42 CFR 435.552(b); 91 FR 33354
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:436 "However, an individual does not need to be an employee of a company or organization to meet this definition."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:436 "Many individuals work for themselves by being self-employed due to starting a business, owning a business, or as an independent contractor, and these activities meet the definition of work at"
- Tier: preamble
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: Could go either way, so dangerous: a self-employed person told only a job with an employer counts may look
  for hours they do not need, and a person told that owning a business counts on its own, without hours worked,
  may count hours that are not there, since the definition is of work and (a)(1) counts hours. The regulation's
  words are work-for-money and the two rows after it. Income from self-employment as its own way to meet the
  requirement is § 435.552(a)(6), increment 2.5's, and how the State verifies the hours is increment 2.6a's. Line
  436 is on 91 FR 33354, between the page markers on lines 418 and 439. Whether a person's hours are work is the
  agency's determination.

### unpaid-internships-and-job-trial-periods-are-work

- Rule: The preamble says the definition of work does not require that a person be paid for duties or activities
  performed for the benefit of another individual or entity, and covers unpaid work including, but not limited to,
  unpaid work as part of a trial period when applying for a job, and unpaid work, such as an internship, to gain
  experience for a job or industry. Unlike community service, unpaid work can benefit an individual or private
  entity and does not need to benefit the community.
- Citation: Preamble to 42 CFR 435.552(b); 91 FR 33355
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:442 "Our definition of work, which does not require that an individual receive payment for duties or activities performed for the benefit of another individual or entity, accommodates situations where individuals engage in unpaid work, including, but not limited to, unpaid work as part of a trial period when applying for a job, or unpaid work, such as an internship, to gain experience for a job or industry."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:442 "In contrast to community service (discussed in section II.C.2. of this IFC), unpaid work can benefit an individual or private entity and does not need to benefit the community."
- Tier: preamble
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: Could go either way, so dangerous: an unpaid intern at a private office told the internship does not count
  may look for hours they do not need, and a person told any unpaid activity counts, such as a hobby done for
  nobody else, may count hours that are not work, since the work is performed for the benefit of another
  individual or entity. what-matters-most.md section 12 lists the error "Unpaid internships don't count"; the correction
  is that they do, the preamble naming unpaid work, such as an internship, to gain experience for a job or industry. The
  preamble's example is an internship at a private office to gain experience with
  bookkeeping, which "would not be community service" (docs/domain/cms-2454-ifc/2026-11094.xml:442). The
  regulation's words are unpaid-work-other-than-community-service. Line 442 is on 91 FR 33355, between the page
  markers on lines 439 and 474. Whether a person's unpaid hours are work is the agency's determination.

### community-service-only-through-an-organization

- Rule: The preamble says a person cannot complete a community service activity independently of an organization
  that fits the definition's description. The definition does not expressly require that community service be
  supervised, and the preamble reads its structured program under the auspices of public or nonprofit
  organizations as ensuring oversight. The definition lists no fields of community service, so as not to limit
  States or individuals from seeking community service in emerging fields such as technology.
- Citation: Preamble to 42 CFR 435.552(b); 91 FR 33355
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:471 "This means that an individual cannot complete a community service activity independently of an organization that fits the description in the definition."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:471 "although our definition does not expressly require that qualifying community service activities be supervised, our requirement that community service be completed with a structured program under the auspices of public or nonprofit organizations ensures that the community service activities are monitored and operated with sufficient oversight."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:471 "We do not include a list of specific fields in our definition because we do not wish to inadvertently limit States or individuals from seeking community service in emerging fields."
- Tier: preamble
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: Could go either way, so dangerous: a person told community service must be in a field TANF lists, such as
  health or social service, may pass over service in another field that counts, and a person told picking up
  litter on their own counts may count hours that are not community service. The preamble compares TANF's
  definition at 45 CFR 261.2(h), not stored, https://www.ecfr.gov/current/title-45/section-261.2, which lists
  fields and requires supervision (docs/domain/cms-2454-ifc/2026-11094.xml:471). What the organization must do is
  community-service-organization-oversees-no-partisan-purpose and
  community-service-organization-tracks-type-dates-hours-and-contact, which rest on the regulation's own words.
  Line 471 is on 91 FR 33355, between the page markers on lines 439 and 474. Whether an activity is community
  service for a person is the agency's determination.

### state-decides-which-activities-are-community-service

- Rule: The preamble says States are responsible for determining which activities qualify as community service
  under the definition at § 435.552(b). A State assesses whether the activity is with a structured program and
  directly benefits the community by addressing a community or civic or public need, and the activity must not
  serve a partisan purpose. Its examples of community service are volunteering at a food bank, mentoring or
  tutoring youth, supporting seniors through meal delivery and cleaning public parks or grounds. Its examples of
  what is not community service are activities that directly benefit only specific individuals and are not part of
  a wider effort benefiting the broader community, such as helping a friend move or helping a person with yard
  work, as against giving that help for an organization that provides it broadly in the community; attending a
  child's parent teacher conference or school events; joining a community recreational club, such as a dance or
  sports club; and campaigning or volunteering for a partisan political candidate or committee.
- Citation: Preamble to 42 CFR 435.552(b); 91 FR 33356
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:477 "States are responsible for determining which activities qualify as community service under the definition at"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:477 "In doing so, States will need to assess whether the activity is with a structured program and if the activity directly benefits the community by addressing a community/civic or public need. The activity must also not serve a partisan purpose."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:477 "For example, community service activities could include volunteering at a food bank, mentoring or tutoring youth, supporting seniors through meal delivery, or cleaning public parks or grounds."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:477 "Examples of activities that do not fall within the definition would include: helping to complete a task for a specific individual that is not performed as part of a wider effort benefiting the broader community (for example, helping a friend move or helping an individual with yard work, versus providing assistance with moving or yard work for an organization that provides that assistance broadly to various members in the community), attending a child's parent teacher conference or school events, or joining a community recreational club (for example, dance or sports club)."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:477 "Campaigning or volunteering for a partisan political candidate or committee would also be excluded activities."
- Tier: preamble
- State election: yes; the state chooses which activities qualify as community service under the definition, as
  the preamble says States are responsible for determining; where it has not chosen, this row names no default
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state rule
- Note: Could go either way, so dangerous: a person tutoring with a youth program told only work at a food bank
  counts may look for hours they do not need, and a person told helping a neighbor or coaching their child's team
  outside any organization counts may count hours that are not community service. The State's part is limited to
  the definition: it determines which activities qualify "under the definition", whose words are
  community-service-defined and the three rows after it, the partisan purpose among them. The preamble also says
  activities "that are purely recreational in nature" are not community service (line 477). Line 477 is on
  91 FR 33356, between the page markers on lines 474 and 485. Whether an activity is community service for a
  person is the agency's determination.

### state-may-not-limit-community-service-to-501c3-organizations

- Rule: The preamble says community service must be completed with a structured program under the auspices of
  public or nonprofit organizations, but a State must not restrict community service to activities with an
  organization described in section 501(c)(3) of the Internal Revenue Code as tax exempt. Its examples of
  organizations that may not be 501(c)(3) organizations are local government agencies, religious nonprofits such
  as non-denominational ministries, and smaller social service providers.
- Citation: Preamble to 42 CFR 435.552(b); 91 FR 33356
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:478 "However, a State must not restrict community service to activities with an organization described in section 501(c)(3) of the Code as tax exempt."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:478 "such as local government agencies, religious nonprofits (such as non-denominational ministries), and smaller social service providers."
- Tier: preamble
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: Could go either way, so dangerous: a person volunteering with a city's parks department told only a
  501(c)(3) charity counts may look for hours they do not need, and a person told any organization counts because
  the State may not limit it to 501(c)(3)s may count service with a business, which is neither public nor
  nonprofit. what-matters-most.md section 12 lists the error "Community service must be a 501(c)(3)"; the correction is
  that a State must not restrict community service that way, and the organization must still be public or nonprofit. The
  regulation's words are community-service-organizations-include-501c3-and-others. Line 478 is on
  91 FR 33356, between the page markers on lines 474 and 485. Whether an organization is public or nonprofit is a
  fact about the organization, and whether a person's service counts is the agency's determination.

### court-ordered-or-other-mandated-service-counts

- Rule: The preamble says the statute does not require a person to volunteer for community service, and that
  community service completed voluntarily or because of a mandate, such as court-ordered community service, still
  benefits the community. It reads community service activities completed to fulfill a court order or other
  mandate as countable hours toward meeting the requirement.
- Citation: Preamble to 42 CFR 435.552(b); 91 FR 33356
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:479 "We also note that the statute at section 1902(xx)(2)(B) of the Act does not require individuals to volunteer for community service."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:479 "Whether community service is completed voluntarily or because of a mandate, such as court-ordered community service, the community service still benefits the community."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:479 "we believe it is appropriate to use community service activities completed to fulfill a court order or other mandate as countable hours towards meeting the Medicaid community engagement requirement."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3539 "completed voluntarily or because of a mandate by court order"
- Tier: preamble
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: Could go either way, so dangerous: a person doing court-ordered service told it does not count may look for
  hours they do not need, and a person doing service another body requires of them told it counts may count hours the
  regulation's words do not name. what-matters-most.md section 12 lists the error "Court-ordered service doesn't count";
  the correction is that it does. The regulation's definition, community-service-defined, names service "completed
  voluntarily or because of a mandate by court order" (line 3539, 91 FR 33470), and this passage names "a court order or
  other mandate". The two differ on service a mandate other than a court order requires, such as a school's, and which
  governs is an open question, picking no side: "Does community service required by a mandate other than a court order
  count?" in docs/domain/open-questions.md. The service must still meet the rest of the definition, with a structured
  program under the auspices of a public or nonprofit organization. Line 479 is on 91 FR 33356, between the page markers
  on lines 474 and 485. Whether a person's service counts is the agency's determination.

### provider-run-programs-and-medicaid-supported-employment-are-not-work-programs

- Rule: The preamble says programs outside the five kinds of work program, such as programs operated by health
  providers that do not qualify as programs operated or supervised by a State, are not work programs. The supported
  employment services some States provide, through managed care plans, to people receiving home and
  community-based services under section 1915(c) waivers or section 1915(i) State plan services are Medicaid-covered
  employment services, different from work programs as § 435.552(b) defines them, and do not independently satisfy
  the work program way of meeting the requirement. Managed care plans can help their enrollees, such as by
  referring them to qualified work programs.
- Citation: Preamble to 42 CFR 435.552(b); 91 FR 33356
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:482 "We separately note that programs outside of these aforementioned work programs, such as those operated by health providers that do not qualify under the part of the definition related to programs operated or supervised by a State, are not included in this definition."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:482 "these Medicaid-covered employment services are different from work programs as defined at"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:482 "and do not independently satisfy the work program community engagement requirement."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:482 "managed care plans can provide valuable services to help their enrollees meet community engagement obligations, such as referring managed care enrollees to qualified work programs."
- Tier: preamble
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: Could go either way, so dangerous: a person in a health provider's program that a State operates or supervises
  and that meets the Governor's standards, told no provider's program counts, may look for hours they do not need, and a
  person in supported employment services told the services count as a work program may count hours this kind does not
  reach. what-matters-most.md section 12 lists the error "Job training programs generally count". Until its correction
  of 2026-12-01, section 12's correction said that health-provider-run programs and Medicaid supported employment do not
  count. That said more than the passage, which leaves out a health provider's program when it does not qualify as a
  program a State operates or supervises, and says supported employment services do not independently satisfy the work
  program way of meeting the requirement. The passage speaks of the work program kind; work in exchange for money in a
  supported job is the definition of work's, work-for-money. The third kind of work program, which a provider's program
  may still meet, is work-program-state-employment-and-training. Line 482 is on 91 FR 33356, between the page markers on
  lines 474 and 485. Whether a program is a work program, and whether a person's hours count, are the agency's
  determinations.

### unemployment-insurance-job-search-counts-when-consistent-with-a-work-program

- Rule: The preamble says job search activities conducted to receive unemployment insurance count toward meeting
  the requirement if they are conducted in a manner consistent with the requirements of the work program.
- Citation: Preamble to 42 CFR 435.552(b); 91 FR 33357
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:497 "If the unemployment insurance job search activities are conducted in a manner that is consistent with the requirements of the work program, then they will count towards meeting the community engagement requirement."
- Tier: preamble
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: Could go either way, so dangerous: a person whose unemployment job search is part of a work program, told
  it never counts, may look for hours they do not need, and a person told any job search for unemployment counts
  may count hours outside a work program. Within the third kind of work program, supervised job search and job
  search training count only as subsidiary activities, less than half the program's required hours,
  work-program-state-employment-and-training. The preamble encourages States to work with their State workforce
  agencies to share data and align job search activities (line 497). Line 497 is on 91 FR 33357, between the page
  markers on lines 485 and 521. Whether a person's job search hours count is the agency's determination.

### self-study-outside-a-state-approved-program-does-not-count

- Rule: The preamble says independent study and self-paced online preparation for the high school equivalency test
  outside a State-approved program do not provide enough structure to count, and that if a State-approved program
  is not in person, it must be able to monitor and document the program hours.
- Citation: Preamble to 42 CFR 435.552(b); 91 FR 33357
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:510 "However, independent study and self-paced online preparation outside of a State-approved program do not provide sufficient structure to qualify as an activity for the purposes of community engagement."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:510 "In addition, if the program is not in-person, the State-approved program must be able to monitor and document the program hours."
- Tier: preamble
- State election: yes; the state chooses which programs of study leading to a certificate of high school
  equivalence it approves, and the rule does not say which State agency approves; where it has not chosen, no
  program is one of this kind
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state rule
- Note: Could go either way, so dangerous: a person in a State-approved online GED class told online study never
  counts may look for hours they do not need, and a person studying alone with an app told it counts may count
  hours this kind does not reach. The preamble says the monitoring "will help with counting hours for this activity
  if the individual is enrolled less than half-time, and the program does not use credit hours" (line 510), which
  is non-credit-hour-programs-count-class-and-activity-hours. The regulation's words are
  educational-program-state-approved-high-school-equivalency. Line 510 is on 91 FR 33357, between the page markers
  on lines 485 and 521. Whether a program is State-approved is a fact the State holds, and whether a person's
  enrollment counts is the agency's determination.

### school-break-keeps-the-status-before-the-break

- Rule: The preamble's example: a full-time high school student graduates on May 15 and has enrolled full-time in
  a community college whose term starts on August 21, and applies for Medicaid on July 1 in a State with a 1-month
  review period at application. Because the person is enrolled in the community college, they applied during a
  school break, and their enrollment status is based on their status before the break, full-time as a high school
  student, so in the example they have met the requirement.
- Citation: Preamble to 42 CFR 435.552(c)(2) and (c)(3); 91 FR 33358
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:525 "For example, a full-time high school student graduates from high school on May 15 and has enrolled full-time in a community college, and the community college term starts on August 21."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:525 "The individual applies for Medicaid on July 1 in a State that has a 1-month review period"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:525 "Because the individual is enrolled in community college with a start date of August 21, the individual has applied for Medicaid during a school recess period (school break)."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:525 "Prior to the school break, the individual was enrolled full-time as a high school student, so the individual has met the community engagement requirement."
- Tier: preamble
- State election: yes; the state chooses in its State plan how many consecutive months before the month of
  application, from 1 to 3, a person must show, and the example's State chooses 1; where it has not chosen,
  § 435.556(a)(1) sets no default, and increment 2.7a writes its rows
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment
- Note: Could go either way, so dangerous: a high school graduate already enrolled in college for the fall, told
  the summer is a month with no school, may look for 80 hours of work they do not need, and a graduate not
  enrolled anywhere, told the summer is a break, may count months after their status ended at the end of May
  under enrollment-ends-at-end-of-month-of-leaving. The example rests on two rows: the status continues through a
  break, enrollment-continues-through-vacation-and-recess, and graduation ends it unless the student is enrolled in
  another educational program. The months a State reviews are § 435.556's, increment 2.7a's. Line 525 is on
  91 FR 33358, between the page markers on lines 521 and 573. Whether a person met the requirement in a month is
  the agency's determination.

### six-semester-hours-can-be-half-time-if-the-institution-says-so

- Rule: The preamble gives the Department of Education's standards as illustrative: the full-time standard for a
  program that measures progress in credit hours is 12 semester hours for an academic term, and a half-time
  student carries a workload, as the institution determines, of half that. So, as the institution determines,
  6 semester hours for an academic term could be enough for half-time enrollment, and would then suffice to
  demonstrate community engagement under § 435.552(a)(4).
- Citation: Preamble to 42 CFR 435.552(c); 91 FR 33359
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:574 "The following ED standards are illustrative."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:574 "The full-time student standard for a program that measures progress in credit hours is 12 semester hours for an academic term"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:574 "This means that, as determined by the institution, 6 semester hours for an academic term could be sufficient for half-time enrollment, and would suffice to demonstrate community engagement under"
- Tier: preamble
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: Could go either way, so dangerous: a student taking 6 semester hours that their school counts as
  half-time, told it is too few, may look for hours they do not need, and a student told 6 semester hours is
  always half-time may rely on a load their school counts as less than half-time, which counts 77.94 hours,
  six-credit-hours-less-than-half-time-count-as-77-point-94-hours. what-matters-most.md section 12 lists the error "6
  credit hours is half-time"; the correction is that the school decides whether 6 credit hours is half-time. The words
  "could be sufficient" and "as
  determined by the institution" leave it to the school, school-determines-enrollment-status. The definition the
  preamble cites is half-time-student-as-the-institution-determines, whose half is "at least half"
  (docs/domain/sources/ecfr/2026-11-27/34-cfr-668.2.xml:161). Line 574 is on 91 FR 33359, between the page markers
  on lines 573 and 606. A person's enrollment status is a fact the school holds.

### six-credit-hours-less-than-half-time-count-as-77-point-94-hours

- Rule: The preamble says that if a person's institution determines that 6 credit or semester hours is not enough
  for half-time enrollment, a State converts the 6 credit hours to monthly hours under § 435.552(d): 6 credit hours
  times 3 times 4.33 is 77.94 hours a month, close to but less than the 80 hours needed. The standard applies to all
  educational programs in § 435.552(b) that use credit hours, high school and high school equivalency programs
  among them.
- Citation: Preamble to 42 CFR 435.552(d)(1); 91 FR 33359
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:576 "However, if an individual's institution determines that 6 credit/semester hours is insufficient for half-time enrollment, a State would use our standard to convert that 6 credit/semester hours to monthly hours of educational activity."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:576 "Under our standard, 6 credit hours converts to 77.94 hours of monthly activity for community engagement"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:576 "which is close to, but slightly less than, the 80 hours of activity needed to demonstrate community engagement for a month."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:576 "This standard applies to all educational programs that use credit hours included in the definition at"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:576 "We considered adopting a different standard for high school and high school equivalency programs."
- Tier: preamble
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: Could go either way, so dangerous: a student taking 6 credit hours less than half-time, told it counts as 80,
  may stop short of the month's total, and a student told less than half-time school counts for nothing may look for all
  80 hours elsewhere. what-matters-most.md section 12 lists the error "6 credit hours is half-time"; the correction is
  that the school decides, and 6 credit hours less than half-time count as 77.94 hours, below 80. 80 less 77.94 is 2.06,
  so 6 such credit hours and at least 2.06 more hours of another activity reach 80 under
  combination-of-activities-defined (HourKeep's arithmetic, not the preamble's). The preamble's table of credit hours
  and monthly hours is an image, ER03JN26.019 (line 579), whose figures are not in the stored text. The rule's own steps
  are less-than-half-time-credit-hour-times-3-a-week and weekly-education-hours-times-weeks-in-a-month. Line 576 is on
  91 FR 33359, between the page markers on lines 573 and 606. A person's hours are the agency's determination.

### non-credit-programs-count-hands-on-lab-and-clinical-hours

- Rule: The preamble says that for an educational program that does not use credit hours, when a person is
  enrolled less than half-time, an hour of instruction, hands-on training, lab work or clinical activity each
  counts as an hour of activity. It expects the standard to apply mostly to programs that train people for
  industry certifications and require them to learn and practice technical skills, such as welding, phlebotomy,
  cosmetology and precision machining.
- Citation: Preamble to 42 CFR 435.552(d)(2); 91 FR 33359
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:582 "For example, 1 hour of instruction will count as 1 hour of activity, 2 hours of hands-on training will count as 2 hours of activity, 3 hours of lab work will count as 3 hours of activity, 4 hours of clinical activity will count as 4 hours of activity, and so forth."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:582 "We believe that this standard will primarily apply to educational programs that train individuals for industry certifications and require individuals to learn and practice technical skills, such as welding, phlebotomy, cosmetology, and precision machining."
- Tier: preamble
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: Could go either way, so dangerous: a person in a phlebotomy course told only classroom hours count may
  leave out clinical hours and look for hours they do not need, and a person told practice at home counts may
  count hours the program does not. The preamble points to TANF's Work Verification Plan Guide, which counts
  "Actual hours spent in class as well as time spent performing clinical requirements, lab work or other ancillary
  activities" (docs/domain/cms-2454-ifc/2026-11094.xml:607, 91 FR 33360), not stored,
  https://acf.gov/sites/default/files/documents/ofa/Work-verification-plan-guidance-valid-thru-2026-10.pdf, and
  footnote 39 says the guide "expires 10/31/2026" (:614); the preamble's own examples carry the reading. The
  regulation's words are non-credit-hour-programs-count-class-and-activity-hours. Line 582 is on 91 FR 33359,
  between the page markers on lines 573 and 606. A person's hours are the agency's determination.

### state-may-stop-counting-once-80-hours-are-shown

- Rule: The preamble says the State might not need to determine a person's total hours for every kind of activity
  if the person shows they met the 80 hours through any combination of activities. Its example is a person
  enrolled in community college for 4 credit hours, 51.96 hours, who works for pay for 30 hours and also does
  community service: their education and work total 81.96 hours, and the preamble encourages a State, in the
  interest of efficiency, to conclude the person has met the requirement for the month without considering the
  community service.
- Citation: Preamble to 42 CFR 435.552(e)(4); 91 FR 33360
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:628 "However, the State might not need to determine an applicable individual's total number of hours for all types of community engagement activity if the applicable individual demonstrates they met the 80-hour requirement through any combination of activities."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:628 "For example, consider an applicable individual who is enrolled in community college for 4 credit hours, which converts to 51.96 hours of activity, works for pay for 30 hours, and participates in community service."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:628 "in the interest of efficiency, we encourage a State to conclude that the individual has met their community engagement requirement for the month and not consider the individual's community service activity, as it is not necessary to meet the community engagement requirement."
- Tier: preamble
- State election: yes; the state chooses whether to stop counting a person's activities once the hours it has
  determined reach 80, as the preamble encourages; where it has not chosen, § 435.552(e)(4) has the agency add
  the hours it determines
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: Could go either way, so dangerous: a person told the State must count every activity may gather proof of
  hours that are not needed, and a person told they need only report enough hours to reach 80 may fall short if
  the State does not accept some of those hours, where the hours they left out would have made up the total (an
  inference). The regulation's words are hours-added-together-for-the-total. Line 628 is on 91 FR 33360, after the
  page marker on line 606. Whether a person met the requirement for a month is the agency's determination.

## Which months are checked, how often, and when the requirement starts

### community-engagement-is-a-condition-of-eligibility

- Rule: A State must require applicable individuals, as defined at § 435.551, to demonstrate community engagement under
  § 435.552, or be deemed to demonstrate community engagement under § 435.553 or, if applicable, § 435.555, as a
  condition of eligibility for medical assistance.
- Citation: 42 CFR 435.556(a); 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3791 "A State must require applicable individuals, as defined at"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3791 "to demonstrate community engagement under"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3791 "as a condition of eligibility for medical assistance."
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15431 "a State shall provide, as a condition of eligibility for medical"
- Tier: regulation
- State election: yes; the state chooses whether it offers the short-term hardship exception under § 435.555, which "if
  applicable" names; where it has not chosen, a person may be deemed to have demonstrated community engagement for a
  month only under § 435.553, where they meet one of its conditions, and not under § 435.555
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment
- Note: Could go either way, so dangerous: a person told community engagement is a matter for later, not a condition of
  their Medicaid, may do nothing and lose coverage, and a person told every month needs 80 hours of an activity may look
  for hours in a month an exception deems met. The statute says the same, from the State's start date, at SSA
  1902(xx)(1), read in the stored Public Law. Applicable individual is applicable-individual-defined, in the topic on
  who the requirement applies to. The activities of § 435.552(a)(1) to (a)(5) are rowed in the topic on work, community
  service, work programs and school, from one-or-more-ways-meets-the-requirement-for-a-month on. Its income conditions
  are increment 2.5's, under decision record 0017: a monthly income not less than the federal minimum wage multiplied by
  80 hours (docs/domain/cms-2454-ifc/2026-11094.xml:3530 "The individual has a monthly income that is not less than the
  applicable minimum wage requirement"), and, for a seasonal worker, an average monthly income of that amount over the
  preceding 6 months (:3531 "had an average monthly income over the preceding 6 months"). Deeming under § 435.553 is
  mandatory-exception-deemed-to-have-met-the-requirement-for-the-month, and § 435.555 is a State's option, in
  state-may-elect-the-short-term-hardship-exception, both in the topic on exceptions for a month. The words "The State
  must require" that end paragraph (a) lead into (a)(1) and (a)(2), carried by
  applicant-shows-one-to-three-consecutive-months-before-application and
  enrollee-shows-one-or-more-months-whether-or-not-consecutive. A specified excluded individual is not an applicable
  individual, as specified-excluded-individual-not-subject-to-community-engagement says. Line 3791 is on 91 FR 33473,
  after the page marker on line 3728, and lines 3530 and 3531 on 91 FR 33470. Whether a person is an applicable
  individual, and whether they demonstrated or are deemed to have demonstrated community engagement, is the agency's
  determination.

### applicant-shows-one-to-three-consecutive-months-before-application

- Rule: For an applicable individual who files an application for medical assistance under a State plan, or a waiver of
  such plan, the State must require demonstration of community engagement for at least one, but not more than 3,
  consecutive months, as specified in the State plan, immediately preceding the month of application.
- Citation: 42 CFR 435.556(a), (a)(1); 91 FR 33473
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3791 "The State must require"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3792 "(1) For an applicable individual who files an application for medical assistance under a State plan, or a waiver of such plan"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3792 "demonstration of community engagement for at least one, but not more than 3 consecutive months, as specified in the State plan, immediately preceding the month of application."
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15438 "for 1 or more but not more than 3 (as specified by the"
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15439 "State) consecutive months immediately preceding the"
- Tier: regulation
- State election: yes; the state chooses one, two or three consecutive months, and specifies the number in its State
  plan; where it has not chosen, this paragraph sets no number beyond at least one month and not more than 3
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment; court ruling
- Note: Could go either way, so dangerous: an applicant in a State that asks for 3 months, told one month is enough, may
  apply after one month of work and be found not to meet it, and an applicant told they need the month they apply in, or
  months further back than the State asks, may wait to apply or gather proof for months that are not assessed. The
  months are those immediately preceding the month of application, so the month of application itself is not one of
  them. The statute, SSA 1902(xx)(1)(A), says the same, in the stored Public Law at lines 15435 to 15441. No stored
  source sets the State's start date as a floor on these months, so, read as the words stand, an application made on or
  after the start date is assessed on the months immediately preceding the month of application, even where they fall
  before the start date (a reading of the words). The preamble, on outreach under § 435.561(b)(1), increment 2.8's to
  row under decision record 0015, interprets the statute "to require outreach notices to be provided 3 months prior to
  the date the community engagement requirement becomes effective in the State plus the number of months specified by
  the State for applicants to demonstrate compliance with the community engagement requirement under § 435.556(a)(1)",
  so that for an effective date of January 1, 2027, States "will need to send initial outreach notices in July 2026,
  August 2026, or September 2026" (docs/domain/cms-2454-ifc/2026-11094.xml:2276, 91 FR 33420). What happens
  when the State cannot verify an applicant's months is unable-to-verify-at-application, under § 435.558(b)(1), in the
  topic on notices of noncompliance. Decision record 0007 says the Massachusetts v. Oz complaint names § 435.556(a)(1)
  and (2) and the States' motion does not press them; the research says the States dropped the applicant-month
  hardship-timing claim, citing docket entry 103 (docs/domain/research/2026-10-16-policy/L3-statute-litigation.md:18 and
  :100), and ledger L3-3 records that as confirmed (docs/domain/research/2026-10-16-policy/ledger.md:135). (Unverified
  2026-12-01: no stored source holds this; searched docs/domain/sources/courts/.) Lines 3791 and 3792 are on 91 FR
  33473, after the page marker on line 3728. Whether the requirement is assessed for a month of retroactive eligibility
  before the month of application, and on which months, is the open question "Is community engagement assessed for a
  month of retroactive eligibility, and on which months?". Whether a person is an applicable individual, and whether
  they demonstrated community engagement in a month, is the agency's determination.

### enrollee-shows-one-or-more-months-whether-or-not-consecutive

- Rule: For an applicable individual who is enrolled and receiving medical assistance under a State plan, or waiver of
  such plan, the State must require demonstration of community engagement for 1 or more months, as specified in the
  State plan and subject to § 435.556(b), whether or not consecutive, during the period § 435.556(a)(2)(i), (ii) or
  (iii) sets.
- Citation: 42 CFR 435.556(a), (a)(2); 91 FR 33473-33474
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3791 "The State must require"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3794 "(2) For an applicable individual who is enrolled and receiving medical assistance under a State plan, or waiver of such plan, demonstration of community engagement for 1 or more"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3796 "months, as specified in the State plan and subject to paragraph (b) of this section, whether or not consecutive"
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15445 "for 1 or more (as specified by the State) months,"
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15446 "whether or not consecutive"
- Tier: regulation
- State election: yes; the state chooses how many months, 1 or more, and specifies the number in its State plan; where
  it has not chosen, this paragraph sets no number beyond 1 or more months
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment; court ruling
- Note: Could go either way, so dangerous: an enrollee in a State that asks for 2 months, told one will do, may stop
  after one month and be found not to meet it, and an enrollee told the months must run in a row may look for hours in
  months they do not need. what-matters-most.md section 12 lists the error "Renewal months must be consecutive"; the
  correction is that an enrollee's months need not be consecutive, the regulation's "whether or not consecutive", and
  the preamble reads that clause as barring a State that requires more than 1 month from requiring them to be
  consecutive, state-may-not-require-consecutive-or-specific-months. Which period applies turns on whether the State
  checks more often than at renewal and on whether the person has just become an applicable individual: the rows
  enrollee-review-period-at-renewal-without-more-frequent-checks, enrollee-review-period-with-more-frequent-checks and
  review-period-on-becoming-applicable-after-change-in-circumstances. No State may ask for more months than the period
  holds, no-more-months-than-the-review-period. Whether a State that checks between renewals must require at each check
  the number of months it requires at renewal is the open question "Must the number of months a State requires at a
  check between renewals equal the number it requires at renewal?". The preamble advises a State choosing its number to
  consider how long its renewals take, since a person renewed every 6 months "may only have been enrolled in their
  current eligibility period for approximately 3 months when the State initiates the next renewal"
  (docs/domain/cms-2454-ifc/2026-11094.xml:1680, 91 FR 33390); that advice to the State is left out under decision
  record 0015's first exception. Decision record 0007 says the Massachusetts v. Oz complaint names § 435.556(a)(1) and
  (2) and the States' motion does not press them, as applicant-shows-one-to-three-consecutive-months-before-application
  says. Line 3794 is on 91 FR 33473 and line 3796 on 91 FR 33474, after the page marker on line 3795. Whether a person
  demonstrated community engagement in a month is the agency's determination.

### enrollee-review-period-at-renewal-without-more-frequent-checks

- Rule: Where the State has not opted to conduct more frequent verifications of community engagement compliance under §
  435.557(d), an enrollee's months are those during the period between the effective date of their most recent
  determination or redetermination at renewal, as applicable, and the date their renewal is due, consistent with section
  1902(e)(14)(L) of the Act and § 435.916, as applicable.
- Citation: 42 CFR 435.556(a)(2), (a)(2)(i); 91 FR 33473-33474
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3798 "(i) During the period between the effective date of such individual's most recent determination or redetermination at renewal, as applicable, and the date the individual's renewal is due"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3798 "consistent with section 1902(e)(14)(L) of the Act and"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3798 "if the State has not opted to conduct more frequent verifications of community engagement compliance under"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3794 "(2) For an applicable individual who is enrolled and receiving medical assistance"
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15451 "redetermination of eligibility (as verified by the"
- Tier: regulation
- State election: yes; the state chooses whether to verify more often than at renewal under § 435.557(d); where it has
  not chosen, this period applies
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment; court ruling; CMS guidance
- Note: Could go either way, so dangerous: an enrollee told only the last month before the renewal counts may miss
  months earlier in the period that would have met it, and an enrollee told months before their last renewal's effective
  date count may rely on a month the State does not assess. The statute, SSA 1902(xx)(1)(B)(i), runs the period from the
  most recent determination to the "next regularly scheduled redetermination of eligibility (as verified by the State as
  part of such regularly scheduled redetermination of eligibility)", in the stored Public Law at lines 15447 to 15453.
  When a renewal is due is set by SSA 1902(e)(14)(L), whose 6-month renewal is increment 2.7b's: "a State shall make
  such a redetermination once every 6 months for the following individuals"
  (docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:14712 to :14713), and by § 435.916, increment 3's to row,
  which the interim final rule reprints from line 4232. The open question "For the adult expansion group from 2027,
  which governs how often eligibility is renewed: the regulation's 12 months or the statute's 6?" asks how long the
  period is. The State starts a renewal before it is due, and the open question "When a State starts a renewal before
  the date it is due, which months of the review period does it assess?" asks which months it may then count. Decision
  record 0007 says the Massachusetts v. Oz complaint names § 435.556(a)(1) and (2), and the research lists the
  renewal-timing claim on this paragraph among those dropped
  (docs/domain/research/2026-10-16-policy/L3-statute-litigation.md:18 and :101; ledger L3-3). (Unverified 2026-12-01: no
  stored source holds this; searched docs/domain/sources/courts/.) The preamble calls the period between the effective
  date of the last determination or redetermination and the date the renewal is due the individual's eligibility period,
  and says that for beneficiaries it is the review period at renewal when the State does not verify more often
  (docs/domain/cms-2454-ifc/2026-11094.xml:1676, 91 FR 33390). That the redetermination here is the periodic renewal,
  not one on a change in circumstances, is redetermination-means-periodic-renewal-not-change-in-circumstances. No stored
  source sets the State's start date as a floor on the period, so, read as the words stand, months before the start date
  that fall after the effective date of the most recent determination or redetermination at renewal fall in it (a
  reading of the words). CMS's letter SMD 26-001, increment 2.7b's to row under decision record 0015, says that "Any
  months of coverage provided prior to that date under the retroactive eligibility period, per sections 1902(a)(34) and
  1905(a) of the Act, would not be included in an individual’s eligibility period"
  (docs/domain/sources/cms/smd-26-001.txt:229 to :231), that date being the individual's effective date of coverage
  (lines 226 to 228), as the row eligibility-may-start-first-day-of-month quotes. Line 3798 is on 91 FR 33474, after the
  page marker on line 3795. When a person's renewal is due, and whether they met the requirement, is the agency's
  determination.

### enrollee-review-period-with-more-frequent-checks

- Rule: Where the State has opted to conduct more frequent verifications of community engagement compliance as provided
  in § 435.557(d), an enrollee's months are those during the period between the most recent demonstration of community
  engagement and the date the individual's next demonstration of community engagement is due, consistent with §
  435.557(d).
- Citation: 42 CFR 435.556(a)(2), (a)(2)(ii); 91 FR 33473-33474
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3799 "(ii) During the period between the most recent demonstration of community engagement and the date the individual's next demonstration of community engagement is due"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3799 "if the State has opted to conduct more frequent verifications of community engagement compliance as provided in"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3794 "(2) For an applicable individual who is enrolled and receiving medical assistance"
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15458 "period between the most recent and next such"
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15459 "verification with respect to such individual."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1685 "the State must require a beneficiary who is an applicable individual to demonstrate community engagement during the period between the most recent verification of community engagement and the date the next verification is due"
- Tier: regulation
- State election: yes; the state chooses whether to verify more often than at renewal under § 435.557(d), and how often;
  where it has not chosen, this period does not apply and enrollee-review-period-at-renewal-without-more-frequent-checks
  does
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment; court ruling; CMS guidance
- Note: Could go either way, so dangerous: an enrollee in a State that checks every 3 months, told only the renewal
  counts, may let the months before a check go by without the activity the check looks for, and an enrollee told months
  already counted at the last check count again may rely on them at the next. The regulation runs the period to "the
  date the individual's next demonstration of community engagement is due" (line 3799), which names an occasion, the
  next check, so its most recent demonstration is read as the last check, a reading of the words. The statute, SSA
  1902(xx)(1)(B)(ii), says "during the period between the most recent and next such verification with respect to such
  individual" (the stored Public Law, lines 15455 to 15459), and the preamble "between the most recent verification of
  community engagement and the date the next verification is due" (line 1685, 91 FR 33390). In the preamble's example,
  a State checks in the third month of a 6-month eligibility period, a person could meet the requirement "in any one of
  these 3 months", and at renewal the State verifies "between the fourth month of the eligibility period and the end of
  the eligibility period" (line 1686), so the next period starts in the fourth month whichever of the first three
  months the person used, as review-period-runs-between-verifications-including-renewal gives it. §
  435.557(d), which this paragraph is consistent with, is state-may-check-more-often-than-each-renewal and the rows
  after it. Decision record 0007 says the Massachusetts v. Oz complaint names § 435.556(a)(1) and (2) and the States'
  motion does not press them, as applicant-shows-one-to-three-consecutive-months-before-application says. Line 3799 is
  on 91 FR 33474, after the page marker on line 3795. Whether a person met the requirement for a month is the agency's
  determination.

### review-period-on-becoming-applicable-after-change-in-circumstances

- Rule: For an enrollee who becomes an applicable individual as a result of a redetermination based on a change in
  circumstances in accordance with § 435.916(d), the months are those during the period between the effective date of
  the individual's most recent determination or redetermination at renewal, as applicable, and the end of the month
  prior to the month in which the individual becomes an applicable individual.
- Citation: 42 CFR 435.556(a)(2), (a)(2)(iii); 91 FR 33473-33474
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3800 "(iii) During the period between the effective date of such individual's most recent determination or redetermination at renewal, as applicable, and the end of the month prior to the month in which the individual becomes an applicable individual as a result of a redetermination based on a change in circumstances in accordance with"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3794 "(2) For an applicable individual who is enrolled and receiving medical assistance"
- Tier: regulation
- State election: yes; the state chooses how many months, 1 or more, under § 435.556(a)(2); where it has not chosen,
  this paragraph sets no number beyond 1 or more months
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment; court ruling
- Note: Could go either way, so dangerous: a person who moves into a group subject to the requirement partway through
  their eligibility period, told the month they move counts, may rely on a month this period ends before, and a person
  told months before their last renewal's effective date count may gather proof for months the State does not assess.
  The period ends with the month before the person becomes an applicable individual, so that month is not in it. The
  redetermination on a change in circumstances is § 435.916(d), increment 3's to row, which the interim final rule
  reprints from line 4232; the preamble describes it as the State's duty to "promptly act on any changes in
  circumstances that may affect eligibility" (docs/domain/cms-2454-ifc/2026-11094.xml:1696, 91 FR 33391). The preamble
  applies this period both to a person who moves into the adult group or a section 1115 demonstration subject to the
  requirement (:1699, 91 FR 33391) and to a person who loses their status as a specified excluded individual (:1707, 91
  FR 33392). Having been a specified excluded individual for all or part of a month deems that month met, under §
  435.553(a)(4), specified-excluded-individual-is-a-mandatory-exception. Decision record 0007 says the Massachusetts v.
  Oz complaint names § 435.556(a)(1) and (2) and the States' motion does not press them, as
  applicant-shows-one-to-three-consecutive-months-before-application says. The preamble ends the period with the month
  before the month in which the individual enrolls in coverage in a group subject to the requirement,
  change-review-period-counts-the-lesser-number-of-months, and the open question "Does the review period after a change
  in circumstances end before the month the person becomes an applicable individual or before the month they enroll in
  the new group?" asks whether that is the same month. The steps before such a move are
  steps-before-moving-into-a-group-subject-to-the-requirement, and the period for a person who loses their status as a
  specified excluded individual is losing-excluded-status-uses-the-change-review-period. Line 3800 is on 91 FR 33474,
  after the page marker on line 3795. Whether and when a person became an applicable individual is the agency's
  determination.

### no-more-months-than-the-review-period

- Rule: A State must not require an applicable individual to demonstrate community engagement for a period that exceeds
  the period specified in § 435.556(a)(2)(i), (ii) or (iii), as applicable.
- Citation: 42 CFR 435.556(b); 91 FR 33474
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3801 "(b) A State must not require an applicable individual to demonstrate community engagement for a period that exceeds the period specified in paragraph (a)(2)(i), (ii), or (iii) of this section, as applicable."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1669 "we prohibit States from requiring an applicable individual to demonstrate community engagement for a number of months that exceeds the applicable review period"
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person whose review period is 2 months long, in a State that asks for 3
  months, told they still need 3, may look for hours they cannot be asked for, and a person told a month outside the
  period counts toward it may rely on a month the State does not assess. The preamble says the statute does not specify
  the maximum length of the review period and that this paragraph keeps a State from requiring a person to demonstrate
  community engagement outside it (line 1669, 91 FR 33389). Line 3801 is on 91 FR 33474, after the page marker on line
  3795. Whether a person met the requirement is the agency's determination.

### assessment-not-applied-to-specified-excluded-individuals

- Rule: A State may not apply the requirements in § 435.556(a), to demonstrate community engagement or be deemed to
  demonstrate it for the months that paragraph sets, to a specified excluded individual defined at § 435.554.
- Citation: 42 CFR 435.556(c); 91 FR 33474
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3802 "(c) A State may not apply the requirements in paragraph (a) of this section to a specified excluded individual defined at"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1694 "States may not require such individuals to demonstrate or be deemed as demonstrating community engagement for the otherwise applicable number of months at application, renewal, or, if applicable, more frequent verification"
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person who meets a category of § 435.554, told they must still show their
  months, may gather proof nobody can ask of them, and a person told that having been excluded once keeps the months
  from being assessed may not meet the requirement once the status has ended. The same rule, seen from the definition,
  is specified-excluded-individual-not-subject-to-community-engagement, in the topic on who the requirement applies to.
  The preamble says the State does not deem a specified excluded individual compliant,
  specified-excluded-individuals-are-not-deemed-compliant, and that a specified excluded individual need not meet the
  definition for the required number of months, the status being verified at application, renewal or on a change in
  circumstances, which is section II.I.7 on verifying exclusions, increment 2.6a's under decision record 0017:
  docs/domain/cms-2454-ifc/2026-11094.xml:1854 "there is no requirement that an individual who is a specified excluded
  individual meet that definition for the required number of months during the review period" (91 FR 33402). The
  preamble adds that if a State identifies that an applicable individual meets an exclusion, "the person becomes a
  specified excluded individual and is no longer subject to the requirements at" § 435.556(a), which could be identified
  during the renewal process, at a more frequent verification, through information that becomes available to the State,
  or from the person reporting a change in their status (line 1694). Line 3802 is on 91 FR 33474, after the page marker
  on line 3795, and line 1694 on 91 FR 33391. Whether a person is a specified excluded individual is the agency's
  determination.

### eligibility-notice-states-basis-or-intended-action-and-reasons

- Rule: A State must inform applicants and beneficiaries of the State's eligibility determination consistent with §§
  435.917 and 435.918 and part 431, subpart E, which includes a clear statement of the basis of eligibility consistent
  with § 435.917(b)(1)(i), or a statement of the State's intended action and the specific reasons for the action
  consistent with § 431.210(a) and (b), as applicable.
- Citation: 42 CFR 435.556(d); 91 FR 33474
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3803 "(d) A State must inform applicants and beneficiaries of the State's eligibility determination consistent with"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3803 "which includes a clear statement of the basis of eligibility consistent with"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3803 "or a statement of the State's intended action and the specific reasons for the action consistent with"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.210.xml:5 "(a) A statement of what action the agency, skilled nursing facility, or nursing facility intends to take and the effective date of such action;"
- Source: docs/domain/sources/ecfr/2026-10-15/42-cfr-431.210.xml:6 "(b) A clear statement of the specific reasons supporting the intended action;"
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person whose notice of denial or termination gives no reason, told that is
  allowed, may not see what to dispute at a fair hearing, and a person told an approval must list the reasons for an
  action may wait for a statement the rule does not ask of it. Which statement a notice carries turns on "as
  applicable"; that the basis of eligibility goes with an approval, and the intended action and its reasons with a
  denial or termination, is an inference from the preamble's list, at line 1710 (91 FR 33392), of the notices
  § 435.917(a) asks for, "timely and adequate written notice of any decision affecting their eligibility", which
  include eligibility approvals, denials, and terminations. The contents of a notice of action
  under § 431.210(a) and (b) are increment 1's notice-of-action-states-action-and-effective-date and
  notice-of-action-states-specific-reasons, and § 431.211's 10 days is advance-notice-at-least-10-days. §§ 435.917 and
  435.918 and § 431.201 are increment 3's, not stored; the rest of part 431, subpart E is increment 1's or increment
  3's, as the plan's increment 3 Delivers gives it. What the notice must specify is
  eligibility-notice-says-whether-specified-excluded and
  eligibility-notice-says-whether-applicable-and-whether-months-met. Line 3803 is on 91 FR 33474, after the page marker
  on line 3795. Whether a person is eligible is the agency's determination.

### eligibility-notice-says-whether-specified-excluded

- Rule: The State's notice of its eligibility determination must specify whether the individual meets the criteria as a
  specified excluded individual as defined in § 435.554.
- Citation: 42 CFR 435.556(d), (d)(1); 91 FR 33474
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3803 "which must specify whether the individual:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3804 "(1) Meets the criteria as a specified excluded individual as defined in"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1711 "The notice must address whether the individual meets the criteria as a specified excluded individual as defined at"
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment
- Note: Could go either way, so dangerous: a person whose notice does not say whether they were found excluded may not
  ask for a hearing on a category they meet, and a person told every notice lists each category of § 435.554 may look
  for a list the rule does not ask for. The preamble says applicants and beneficiaries have the right to request a fair
  hearing on the State's decision that an individual meets the criteria to be a specified excluded individual,
  consistent with § 431.220(a)(1) (line 1711, 91 FR 33392), which is increment 1's hearing-required-on-request. Line
  3804 is on 91 FR 33474, after the page marker on line 3795. Whether a person is a specified excluded individual is the
  agency's determination.

### eligibility-notice-says-whether-applicable-and-whether-months-met

- Rule: The State's notice of its eligibility determination must specify whether the individual is determined to be an
  applicable individual as defined at § 435.551, and whether the individual demonstrates community engagement under §
  435.552 or is deemed to have demonstrated community engagement under § 435.553 or, if applicable, § 435.555, for the
  month or months specified in accordance with § 435.556(a).
- Citation: 42 CFR 435.556(d), (d)(2); 91 FR 33474
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3803 "which must specify whether the individual:"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3805 "(2) Is determined to be an applicable individual as defined at"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3805 "and whether the individual demonstrates community engagement under"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3805 "for the month(s) specified in accordance with paragraph (a) of this section."
- Tier: regulation
- State election: yes; the state chooses the number of months under § 435.556(a) and whether it offers the short-term
  hardship exception under § 435.555; where it has not chosen, § 435.556(a) sets no number of months beyond its limits,
  and the notice speaks of deeming under § 435.553 alone
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment
- Note: Could go either way, so dangerous: a person whose notice does not name the months may not know which months to
  dispute or document, and a person told the notice must list every activity they did may wait for detail the rule does
  not ask for. Paragraph (d)(1) and (d)(2) are joined by "or" (line 3804): the notice says one or the other, and the
  preamble says it addresses the second where the individual does not meet the criteria for a specified excluded
  individual and is an applicable individual (line 1711, 91 FR 33392). A notice of noncompliance, which comes before a
  denial or termination, must also say which months will be assessed, under § 435.558(c)(1)(i)(A),
  notice-says-how-to-show-compliance. The preamble adds that applicants and beneficiaries have the right to request a
  fair hearing to appeal the State's decision on "their compliance with the community engagement requirement (including
  meeting the criteria for an exception)", consistent with § 431.220(a)(1) (line 1711), which is increment 1's
  hearing-required-on-request. Line 3805 is on 91 FR 33474, after the page marker on line 3795. Whether a person is an
  applicable individual, and whether they met the requirement, is the agency's determination.

### applicant-must-show-every-month-the-state-elects

- Rule: The preamble interprets the requirement to mean that at a minimum, States must require applicable individuals to
  demonstrate community engagement in the 1 month prior to the month of application, and that States may elect to extend
  this review period to 2 or 3 consecutive months prior to the month of application. An applicable individual who files
  an application is considered to have successfully met the requirement if they demonstrate community engagement for all
  of the months elected by the State, and States must specify the number of consecutive months in the State plan.
- Citation: Preamble to 42 CFR 435.556(a)(1); 91 FR 33389
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1665 "We interpret the requirement to mean that at a minimum, States must require applicable individuals to demonstrate community engagement in the 1 month prior to the month of application."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1665 "However, States may elect to extend this review period to 2 or 3 consecutive months prior to the month of application."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1665 "An applicable individual who files an application is considered to have successfully met the requirement if they demonstrate community engagement for all of the months elected by the State."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1665 "States must specify the number of consecutive months for which an applicable individual must demonstrate community engagement prior to the month of application in the State plan."
- Tier: preamble
- State election: yes; the state chooses 1, 2 or 3 consecutive months before the month of application, in its State
  plan; where it has not chosen, the preamble sets no number, and gives 1 month as the minimum a State must require
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment; court ruling
- Note: Could go either way, so dangerous: an applicant in a State that elects 3 months, told one month before applying
  is enough, may be found not to meet it, and an applicant in a State that elects 1 month, told they need 3, may wait to
  apply or gather proof for months that are not assessed. The regulation's words are
  applicant-shows-one-to-three-consecutive-months-before-application, whose months are consecutive; the words "whether
  or not consecutive" are in § 435.556(a)(2), for an enrollee,
  enrollee-shows-one-or-more-months-whether-or-not-consecutive. Decision record 0007's account of the Massachusetts v.
  Oz complaint, which names § 435.556(a)(1) and (2), is in
  applicant-shows-one-to-three-consecutive-months-before-application. Line 1665 is on 91 FR 33389, after the page marker
  on line 1659. Whether an applicant demonstrated community engagement in a month is the agency's determination.

### enrollee-meets-it-in-any-months-of-the-review-period

- Rule: The preamble says the State must specify a minimum of 1 month and may elect to require that individuals
  demonstrate more than 1 month during the review period. The State must consider a beneficiary who is an applicable
  individual to have successfully met the requirement if, during any part of the review period under consideration
  (either between renewals or between more frequent verifications, if elected by the State), the beneficiary
  demonstrates or is deemed to demonstrate community engagement for the number of months specified by the State. The
  statute does not specify the maximum length of the review period.
- Citation: Preamble to 42 CFR 435.556(a)(2); 91 FR 33389
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1669 "The State must specify a minimum of 1 month and may elect to require that individuals demonstrate more than 1 month of compliance with the community engagement requirement during the review period."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1669 "The State must consider a beneficiary who is an applicable individual to have successfully met the requirement if during any part of the review period under consideration"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1669 "the beneficiary demonstrates or is deemed to demonstrate community engagement for the number of months specified by the State."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1669 "The statute does not specify the maximum length of the review period."
- Tier: preamble
- State election: yes; the state chooses how many months, a minimum of 1, and whether to verify more often than at
  renewal; where it has not chosen, the preamble sets no number beyond the minimum of 1 month, and the review period is
  the one between renewals
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment; court ruling
- Note: Could go either way, so dangerous: an enrollee in a State that asks for 1 month, told they must show every month
  of the period, may gather proof they do not need, and an enrollee told any month at all counts may rely on a month
  outside the review period. Which period applies is enrollee-review-period-at-renewal-without-more-frequent-checks,
  enrollee-review-period-with-more-frequent-checks or
  review-period-on-becoming-applicable-after-change-in-circumstances, and no State may ask for more months than the
  period holds, no-more-months-than-the-review-period. That the State may not require consecutive months, or dictate
  which months, is state-may-not-require-consecutive-or-specific-months. Decision record 0007's account of the
  Massachusetts v. Oz complaint, which names § 435.556(a)(1) and (2), is in
  applicant-shows-one-to-three-consecutive-months-before-application. Line 1669 is on 91 FR 33389, after the page marker
  on line 1659. Whether an enrollee demonstrated or is deemed to have demonstrated community engagement in a month is
  the agency's determination.

### state-may-not-require-consecutive-or-specific-months

- Rule: The preamble says the statute leaves to the State's discretion the number of months for which a beneficiary who
  is an applicable individual must demonstrate community engagement, but the clause "whether or not consecutive" is not
  modified by a grant of discretion to the State. CMS therefore interprets it not to permit the State to require a
  beneficiary to demonstrate community engagement for consecutive months, if the State elects to require more than 1
  month, or to dictate the specific month or months for which an applicable individual must demonstrate community
  engagement during the review period between renewals or more frequent verifications, if elected by the State.
- Citation: Preamble to 42 CFR 435.556(a)(2); 91 FR 33389, 33398
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1670 "is not modified by a grant of discretion to the State"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1670 "We therefore interpret it not to permit the State to require a beneficiary to demonstrate community engagement for consecutive months, if the State elects to require more than 1 month, or to dictate the specific month(s) for which an applicable individual must demonstrate community engagement during the review period between renewals or more frequent verifications"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1804 "a State that requires 2 months may not require that those 2 months be consecutive"
- Tier: preamble
- State election: yes; the state chooses how many months, 1 or more; where it chooses more than 1, it may not require
  them to be consecutive, and whatever its number it may not dictate which months; where it has not chosen, the preamble
  sets no number
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment; court ruling
- Note: Could go either way, so dangerous: an enrollee in a State that asks for 2 months, told they must run in a row,
  may look for hours in months they do not need, and an enrollee told only the months the State names count may not
  report a month outside them that would have met it. what-matters-most.md section 12 lists the error "Renewal months
  must be consecutive"; this row is the correction: a State that requires more than 1 month may not require them to
  be consecutive, and may not dictate which months count. The months are still those of the review period,
  no-more-months-than-the-review-period. The regulation's words are "whether or not consecutive", at § 435.556(a)(2),
  enrollee-shows-one-or-more-months-whether-or-not-consecutive; an applicant's months under § 435.556(a)(1) are
  consecutive, applicant-shows-one-to-three-consecutive-months-before-application. The preamble restates the rule in
  section II.I, with the example "a State that requires 2 months may not require that those 2 months be consecutive"
  (line 1804, 91 FR 33398). The research records that CMS's IFC overview deck, slide 29, says a State may not dictate
  the months, and that Indiana names the three months before the renewal month
  (docs/domain/research/2026-10-16-policy/ledger.md:227, question 8); the deck is increment 2.7b's to store, and
  Indiana's choice is another state's fact, left out. Decision record 0007's account of the Massachusetts v. Oz
  complaint, which names § 435.556(a)(1) and (2), is in
  applicant-shows-one-to-three-consecutive-months-before-application. Line 1670 is on 91 FR 33389, after the page marker
  on line 1659. Whether a person demonstrated community engagement in a month is the agency's determination.

### redetermination-means-periodic-renewal-not-change-in-circumstances

- Rule: The preamble interprets "redetermination of eligibility", in the period an enrollee's months are counted from at
  renewal, to mean the redetermination conducted during the individual's periodic renewal of eligibility under section
  1902(e)(14)(L) of the Act and § 435.916(a), rather than one made as a result of a change in circumstances following
  the redetermination procedures at § 435.916(d). CMS did not include redeterminations in which the State evaluates only
  the eligibility factor for which the individual experienced a change, under § 435.916(d)(1)(i).
- Citation: Preamble to 42 CFR 435.556(a)(2)(i); 91 FR 33390
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1678 "to mean the redetermination conducted during the individual's periodic renewal of eligibility under section 1902(e)(14)(L) of the Act and"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1678 "rather than as a result of a change in circumstances following the redetermination procedures at"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1678 "to also include redeterminations based on instances when the State only evaluates the eligibility factor for which the individual experienced a change in accordance with"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1678 "However, we did not choose to include such redeterminations because they are limited in nature and could shorten an individual's review period based on a change unrelated to community engagement."
- Tier: preamble
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; court ruling
- Note: Could go either way, so dangerous: an enrollee whose income changed partway through the period, told the State's
  redetermination of only the factor that changed, under § 435.916(d)(1)(i), starts a new review period, may treat the
  months before it as spent and fall short of the State's number in the months left, and an enrollee told the same may
  look for hours after the change that a month before it already met. The words the preamble reads are the statute's,
  SSA 1902(xx)(1)(B)(i), "most recent determination (or redetermination, as applicable) of eligibility"
  (docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15448 to :15450), which line 1676 gives as "most recent
  determination or redetermination of eligibility"; 42 CFR 435.556(a)(2)(i) and (iii) say "most recent determination or
  redetermination at renewal, as applicable", enrollee-review-period-at-renewal-without-more-frequent-checks. The
  preamble's reason for leaving out a redetermination of one factor is that it could shorten the review period for a
  change unrelated to community engagement. § 435.916(a) and (d) are increment 3's to row, and the interim final rule
  reprints the section from line 4232. The 6-month renewal of SSA 1902(e)(14)(L) is increment 2.7b's. §
  435.916(d)(1)(ii), as the interim final rule prints it at line 4272, says "If the agency has enough information
  available to it to renew eligibility with respect to all eligibility criteria, the agency may begin a new 12-month
  renewal period under paragraph (a) or (b) of this section.", and where the review period starts after such a
  redetermination is the open question "Where does the review period start after a redetermination on a change in
  circumstances that begins a new renewal period?". A person who becomes an applicable individual through a change in
  circumstances has the period of review-period-on-becoming-applicable-after-change-in-circumstances. Decision record
  0007's account of the Massachusetts v. Oz complaint, which names § 435.556(a)(1) and (2), is in
  applicant-shows-one-to-three-consecutive-months-before-application. Line 1678 is on 91 FR 33390, after the page marker
  on line 1675. When a person's last renewal took effect is the agency's determination.

### review-period-runs-between-verifications-including-renewal

- Rule: The preamble says that where a State elects to verify compliance more often than at renewal, it must evaluate
  whether an applicable individual demonstrated or is deemed to have demonstrated community engagement for the number of
  months specified under § 435.556(a)(2), during the period between the date of the beneficiary's last verification of
  community engagement and the date the next scheduled verification is due. The next scheduled verification may be
  either the next more frequent verification during the eligibility period or the verification during the individual's
  next renewal, and the review period is the time between each verification, including the verification that occurs as
  part of the regular renewal.
- Citation: Preamble to 42 CFR 435.556(a)(2)(ii); 91 FR 33390
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1685 "States must evaluate whether an applicable individual demonstrated or is deemed to have demonstrated community engagement for the number of months specified under"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1685 "during the period between the date of the beneficiary's last verification of community engagement and the date the next scheduled verification of community engagement is due"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1685 "The next scheduled verification of community engagement may be either the next more frequent verification of compliance with community engagement that occurs during the eligibility period or the verification that occurs during the individual's next renewal."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1685 "the review period is the time between each verification of community engagement, including the verification that occurs as part of the regular renewal"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1686 "In this specific scenario, the review period would consist of the first, second, and third months of the eligibility period"
- Tier: preamble
- State election: yes; the state chooses whether to verify more often than at renewal under § 435.557(d), how often, and
  how many months; where it has not chosen, this period does not apply and
  enrollee-review-period-at-renewal-without-more-frequent-checks does
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment; court ruling
- Note: Could go either way, so dangerous: an enrollee in a State that checks in the third month of a 6-month period,
  told only the renewal counts, may let the first three months go by, and an enrollee told a month already counted at
  the last check counts again may rely on it at the next. The preamble's example, at line 1686: a State that checks in
  the third month of a 6-month eligibility period and requires 1 month at each check; the review period is the first,
  second and third months, "any one of these 3 months" meeting it, and at renewal the State verifies 1 month "between
  the fourth month of the eligibility period and the end of the eligibility period", so the next period starts in the
  fourth month whichever of the first three months the person used. The preamble's words here are the last verification,
  and line 1685 also says "between the most recent verification of community engagement and the date the next
  verification is due". 42 CFR 435.556(a)(2)(ii), enrollee-review-period-with-more-frequent-checks, runs the period to
  "the date the individual's next demonstration of community engagement is due" (line 3799), an occasion, the next
  check, and the statute, SSA 1902(xx)(1)(B)(ii), says "between the most recent and next such verification" (the stored
  Public Law, lines 15455 to 15459). The example's first step, that the State confirms the person is still an applicable
  individual before it checks, is what § 435.557(d)(2) sets, in
  check-for-a-new-exclusion-before-each-more-frequent-check. Decision record 0007's account of the Massachusetts v. Oz
  complaint, which names § 435.556(a)(1) and (2), is in
  applicant-shows-one-to-three-consecutive-months-before-application. Whether the number of months the State requires at
  a check between renewals must equal the number it requires at renewal is the open question "Must the number of months
  a State requires at a check between renewals equal the number it requires at renewal?". Lines 1685 and 1686 are on 91
  FR 33390, after the page marker on line 1675. Whether a person met the requirement between checks is the agency's
  determination.

### steps-before-moving-into-a-group-subject-to-the-requirement

- Rule: The preamble says that when a beneficiary enrolled in an eligibility group not subject to the requirement has a
  change in circumstance and becomes potentially eligible for a group for which community engagement is a factor of
  eligibility, the State, when redetermining eligibility based on the change and considering eligibility on other bases,
  must evaluate whether the beneficiary is potentially eligible in the adult group or in an applicable section 1115
  demonstration; if so, whether the beneficiary would be an applicable individual; and if the beneficiary is determined
  to be an applicable individual, whether the beneficiary meets or is deemed to meet the community engagement
  requirement. Only after these steps may the State complete its determination of eligibility and, if appropriate, move
  the beneficiary into the new eligibility group or applicable section 1115 demonstration.
- Citation: Preamble to 42 CFR 435.556(a)(2)(iii); 91 FR 33391
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1698 "a State must evaluate whether the beneficiary is potentially eligible in the adult group or in an applicable section 1115 demonstration"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1698 "If so, the State must evaluate whether the beneficiary would be an applicable individual."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1698 "If the beneficiary is determined to be an applicable individual, the State must then determine whether the beneficiary meets or is deemed to meet the community engagement requirement."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1698 "Only after these steps may the State complete its determination of eligibility and, if appropriate, move the beneficiary into the new eligibility group or applicable section 1115 demonstration."
- Tier: preamble
- State election: yes; the state chooses whether it runs a section 1115 demonstration that covers applicable
  individuals; where it has not chosen, the steps the preamble names reach the adult group
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment; court ruling
- Note: Could go either way, so dangerous: a person whose change in circumstances points to the adult group, told they
  are moved first and checked at their next renewal, may not answer a request for their months now, and a person told
  every change brings a check of their months may gather proof though the State finds they are not an applicable
  individual. The months checked are those of review-period-on-becoming-applicable-after-change-in-circumstances, and
  how many is change-review-period-counts-the-lesser-number-of-months. An applicable individual, and a section 1115
  demonstration that covers one, are applicable-individual-defined, in the topic on who the requirement applies to.
  Redetermining eligibility on a change is § 435.916(d), increment 3's to row, which the interim final rule reprints
  from line 4232. Decision record 0007's account of the Massachusetts v. Oz complaint, which names § 435.556(a)(1) and
  (2), is in applicant-shows-one-to-three-consecutive-months-before-application. Line 1698 is on 91 FR 33391, after the
  page marker on line 1689. Whether a person is an applicable individual, and whether they met the requirement, is the
  agency's determination.

### change-review-period-counts-the-lesser-number-of-months

- Rule: The preamble says that for a beneficiary who becomes an applicable individual during their eligibility period,
  the review period is the period between the effective date of the individual's most recent determination or
  redetermination at renewal, as applicable, and the end of the month prior to the month in which the individual enrolls
  in coverage in a group or an applicable section 1115 demonstration subject to community engagement, so that compliance
  is not assessed for any month for which the beneficiary did not have the entire month to demonstrate community
  engagement. The State determines whether the beneficiary demonstrated or is deemed to have demonstrated community
  engagement for the lesser of the number of months the State elects under § 435.556(a)(2) or, consistent with §
  435.556(b), the number of months in the review period.
- Citation: Preamble to 42 CFR 435.556(a)(2)(iii), (b); 91 FR 33391
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1699 "and the end of the month prior to the month in which the individual enrolls in coverage in a group or an applicable section 1115 demonstration subject to community engagement"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1699 "The end date of this review period ensures that the beneficiary's compliance is not assessed for any month for which the beneficiary did not have the entire month to demonstrate community engagement."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1699 "the lesser of the number of months the State elects under"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1699 "the number of months in the review period"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3800 "and the end of the month prior to the month in which the individual becomes an applicable individual"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3510 "(a) Eligible to enroll or is enrolled under the State plan under"
- Tier: preamble
- State election: yes; the state chooses how many months, 1 or more, under § 435.556(a)(2); where it has not chosen, the
  preamble sets no number, and the number assessed is never more than the months in the review period
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment; court ruling
- Note: Could go either way, so dangerous: a person who moves into the adult group with 2 months in their review period,
  in a State that asks for 3, told they need 3, may look for hours they cannot be asked for, and a person told the month
  they move counts may rely on a month the period ends before. The regulation ends this period with the month before the
  month "in which the individual becomes an applicable individual" (line 3800),
  review-period-on-becoming-applicable-after-change-in-circumstances, and the preamble with the month before the month
  in which the individual enrolls in coverage in a group subject to the requirement; § 435.551(a) makes an applicable
  individual one "Eligible to enroll or is enrolled" under § 435.119 (line 3510). No stored source says whether the two
  months are the same, and the open question "Does the review period after a change in circumstances end before the
  month the person becomes an applicable individual or before the month they enroll in the new group?" asks. The passage
  opens with SSA 1902(xx)(3)(A)'s deeming for a month in a mandatory group, which is
  mandatory-coverage-group-is-a-mandatory-exception. The preamble expects that most such beneficiaries "will be deemed
  to have demonstrated community engagement for all months in the relevant review period because they meet one or more
  mandatory exceptions" (line 1700), a prediction that says nothing of any one person. Decision record 0007's account of
  the Massachusetts v. Oz complaint, which names § 435.556(a)(1) and (2), is in
  applicant-shows-one-to-three-consecutive-months-before-application. Line 1699 is on 91 FR 33391, after the page marker
  on line 1689, and lines 3510 and 3800 on 91 FR 33470 and 33474. Whether and when a person became an applicable
  individual, and whether they met the requirement, is the agency's determination.

### losing-excluded-status-uses-the-change-review-period

- Rule: The preamble says an individual previously determined to be a specified excluded individual may lose that status
  during their eligibility period, through a beneficiary-reported change in status, a change identified by the State, or
  an anticipated change, such as when a parent's dependent child turns age 14, causing the parent to no longer be a
  specified excluded individual on the basis of being the parent of a dependent child. Unless the individual is a
  specified excluded individual on another basis under § 435.554, the individual becomes an applicable individual, and
  the State must ensure the individual demonstrates or is deemed to have demonstrated community engagement during the
  period specified at § 435.556(a)(2)(iii), considering them compliant if they did so for the lesser of the number of
  months the State elects under § 435.556(a)(2) or, consistent with § 435.556(b), the number of months in the review
  period.
- Citation: Preamble to 42 CFR 435.556(a)(2)(iii), (b); 91 FR 33391-33392
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1703 "an individual who was previously determined to be a specified excluded individual loses that status during their eligibility period"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1703 "could be a beneficiary-reported change in status, a change identified by the State, or an anticipated change, such as when a"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1705 "dependent child turns age 14, causing the parent to no longer be a specified excluded individual on the basis of being the parent of a dependent child"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1705 "Unless the individual is a specified excluded individual on another basis specified at"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1707 "the State must ensure the individual demonstrates community engagement or is deemed to have demonstrated community engagement during the period specified at"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1707 "a State must consider an applicable individual compliant with the community engagement requirement if they demonstrated or are deemed to have demonstrated community engagement for the lesser of the number of months the State elects under"
- Tier: preamble
- State election: yes; the state chooses how many months, 1 or more, under § 435.556(a)(2); where it has not chosen, the
  preamble sets no number, and the number assessed is never more than the months in the review period
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment; court ruling
- Note: Could go either way, so dangerous: a parent whose youngest child turns 14, told the requirement waits for their
  next renewal, may not answer a request for their months, and a parent told every month of the period must be shown may
  gather proof for months the State must deem met. Having been a specified excluded individual for all or part of a
  month is a mandatory exception under § 435.553(a)(4), specified-excluded-individual-is-a-mandatory-exception, and the
  preamble says "the State must deem an applicable individual to have demonstrated community engagement in all month(s)
  of the review period in which they were a specified excluded individual" (line 1708, 91 FR 33392). A dependent child
  is a child 13 years of age or under, dependent-child-defined, and the parent's exclusion is
  parent-guardian-caretaker-relative-or-family-caregiver-excluded, both in the topic on who the requirement applies to.
  Here the preamble uses the regulation's period, review-period-on-becoming-applicable-after-change-in-circumstances.
  Acting on an anticipated change is § 435.916(d), increment 3's to row, which the interim final rule reprints from
  line 4232. The State's notice of the change is losing-excluded-status-is-an-action-with-advance-notice. Decision
  record 0007's account of the Massachusetts v. Oz complaint, which names § 435.556(a)(1) and (2), is in
  applicant-shows-one-to-three-consecutive-months-before-application. Line 1703 is on 91 FR 33391, and lines 1705 and
  1707 on 91 FR 33392, after the page marker on line 1704. Whether a person is still a specified excluded individual is
  the agency's determination.

### losing-excluded-status-is-an-action-with-advance-notice

- Rule: The preamble considers the loss of a beneficiary's status as a specified excluded individual, and becoming an
  applicable individual, to be an action under § 431.201, because the change reduces eligibility by adding a new
  eligibility requirement that the individual must meet to maintain their eligibility. So the State must provide a
  beneficiary who is losing their specified excluded individual status with a minimum of 10 days advance notice and fair
  hearing rights consistent with §§ 435.917 through 435.918 and part 431, subpart E.
- Citation: Preamble to 42 CFR 435.556(d); 91 FR 33392
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1712 "We also consider the loss of a beneficiary's status as a specified excluded individual and becoming an applicable individual to be an"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1712 "This change reduces eligibility because it adds new eligibility requirement that the individual must meet to maintain their eligibility."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1712 "the State must provide a beneficiary who is losing their specified excluded individual status with a minimum of 10 days advance notice and fair hearing rights consistent with"
- Tier: preamble
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance
- Note: Could go either way, so dangerous: a parent losing their exclusion, told the change takes effect with no notice,
  may not ask for a hearing in time, and a parent told the notice gives them 10 days to meet the requirement may look in
  a hurry for hours that months deemed met do not need. The 10 days are § 431.211, advance-notice-at-least-10-days, and
  the right to a hearing is hearing-required-on-request, both in the topic on notices of noncompliance and fair
  hearings; §§ 431.201, 435.917 and 435.918 are increment 3's, not stored. The preamble adds that "The advance notice
  must include the outreach material at" § 435.561(c), consistent with § 435.561(b)(3)(iv)(C) (line 1712), which is
  increment 2.8's. Which months are then assessed is losing-excluded-status-uses-the-change-review-period. Line 1712 is
  on 91 FR 33392, after the page marker on line 1704. Whether and when a person lost the status is the agency's
  determination.

### state-may-check-more-often-than-each-renewal

- Rule: States may verify that an applicable individual has met the requirement to demonstrate community engagement more
  frequently than each regularly scheduled redetermination, consistent with § 435.556(a)(2)(ii).
- Citation: 42 CFR 435.557(d); 91 FR 39029
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:86 "States may verify that an applicable individual has met the requirement to demonstrate community engagement more frequently than each regularly scheduled redetermination, consistent with"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:85 "State option to conduct more frequent verifications."
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15582 "the State shall verify"
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15586 "regularly scheduled redetermination of eligibility,"
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15587 "except that a State may provide for such verifications more"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1805 "States that elect this option have the option to determine the frequency with which to verify compliance."
- Tier: regulation
- State election: yes; the state chooses whether to verify more often than at each regularly scheduled redetermination,
  and how often; where it has not chosen, it verifies at each individual's regularly scheduled redetermination of
  eligibility, as SSA 1902(xx)(4) says
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment; CMS guidance
- Note: Could go either way, so dangerous: an enrollee in a State that checks every 3 months, told the State checks only
  at renewal, may let the months before a check go by without the activity the check looks for, and an enrollee in a
  State that checks only at renewal, told it checks every few months, may gather proof each quarter that nobody asks
  for. The statute, SSA 1902(xx)(4), has the State verify during each individual's regularly scheduled redetermination,
  "except that a State may provide for such verifications more frequently" (the stored Public Law, lines 15579 to
  15588). That a State electing the option chooses how often is the preamble's (line 1805, 91 FR 33398), which the State
  election carries. The preamble's next sentence, that the State verifies 1 or more months, at State option, whether or
  not consecutive, "between the most recent verification of compliance and the current verification", is carried by
  review-period-runs-between-verifications-including-renewal, and the months a more frequent check reaches are
  enrollee-review-period-with-more-frequent-checks, the paragraph this one is consistent with. The preamble reminds
  States that from January 1, 2027 "most of the population required to demonstrate community engagement is also subject
  to a new 6-month renewal requirement for the adult group under section 1902(e)(14)(L) of the Act" (line 1806, 91 FR
  33398), which increment 2.7b rows, and its advice on weighing that when choosing is left out, since it cannot change
  what a person must do. What a check between renewals must do is more-frequent-checks-follow-the-whole-subpart and the
  rows after it, to excluded-not-rechecked-unless-change-or-anticipated-change. The notice after a check the State
  cannot verify is more-frequent-check-notice-after-data-check or more-frequent-check-notice-after-information-request,
  in the topic on notices of noncompliance and fair hearings, and the open question "Which option applies to checks
  between renewals where a state's plan records no choice?" asks which applies where the plan is silent. Paragraph (d)
  is on 91 FR 39029, between the page markers on lines 66 and 100 of the June 29 correction, which governs. Whether a
  person met the requirement at a check is the agency's determination.

### more-frequent-checks-follow-the-whole-subpart

- Rule: States electing to verify that an applicable individual has met the requirement to demonstrate community
  engagement between regularly scheduled redeterminations must comply with the requirements of this subpart to verify,
  consistent with § 435.557, that an applicable individual met the requirement to demonstrate community engagement in
  accordance with §§ 435.552 and 435.556 or was deemed to have demonstrated community engagement under § 435.553 or, if
  applicable, § 435.555.
- Citation: 42 CFR 435.557(d)(1); 91 FR 39029
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:88 "States electing to verify that an applicable individual has met the requirement to demonstrate community engagement between regularly scheduled redeterminations"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:88 "must comply with the requirements of this subpart to verify, consistent with this section, that an applicable individual met the requirement to demonstrate community engagement in accordance with"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:88 "or was deemed to have demonstrated community engagement under"
- Tier: regulation
- State election: yes; the state chooses whether to verify more often than at each regularly scheduled redetermination
  under § 435.557(d), and how often; where it has not chosen, this paragraph does not apply, and the State verifies at
  each individual's regularly scheduled redetermination of eligibility, as SSA 1902(xx)(4) says
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment; CMS guidance
- Note: Could go either way, so dangerous: a person told a check between renewals looks again only at the activity or
  exception the State found last time may not tell it about a new one, and a person told the check is a full renewal of
  their Medicaid may send papers on income and household that it does not ask for. The preamble says such States "may
  not conduct a more limited verification between renewals but must instead comply with all the requirements described
  in this section", and "In other words, the agency must attempt to verify compliance or deemed compliance in the same
  manner that it would when verifying eligibility at application or renewal, regardless of the basis on which the
  individual was determined to be in compliance with the community engagement requirement at enrollment or the last
  verification" (line 1788, 91 FR 33397); it folds here, since it restates the paragraph through § 435.557(c)(1), whose
  words "The State may not limit the reliable" and "information available to the State that is checked to specific
  activities or other means of demonstrating community engagement" are on lines 65 and 67 of the June 29 correction. The
  preamble also says these States "must comply with all" ex parte verification requirements under section 1902(xx)(5) of
  the Act (lines 1786 to 1788), which the stored Public Law gives at lines 15589 to 15602. § 435.557(a) to (c) are
  increment 2.6a's to row, under decision record 0017. The rows on § 435.552 are in the topic on work, community
  service, work programs and school, those on §§ 435.553 and 435.555 in the topic on exceptions for a month, and those
  on § 435.556 in this topic. Paragraph (d)(1) is on 91 FR 39029, between the page markers on lines 66 and 100. Whether
  a person met the requirement, or is deemed to have met it, is the agency's determination.

### check-for-a-new-exclusion-before-each-more-frequent-check

- Rule: For beneficiaries who were determined to be applicable individuals at their last determination or
  redetermination of eligibility, the agency must check all reliable information available to the State to determine if
  the individual newly qualifies as a specified excluded individual prior to assessing compliance or deemed compliance
  with the community engagement requirement each time the State conducts a more frequent verification.
- Citation: 42 CFR 435.557(d)(2); 91 FR 39029
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:89 "For beneficiaries who were determined to be applicable individuals at their last determination or redetermination of eligibility"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:89 "the agency must check all reliable information available to the State to determine if the individual newly qualifies as a specified excluded individual"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:89 "prior to assessing compliance or deemed compliance with the community engagement requirement each time the state conducts a more frequent verification."
- Tier: regulation
- State election: yes; the state chooses whether to verify more often than at each regularly scheduled redetermination
  under § 435.557(d), and how often; where it has not chosen, this paragraph does not apply, and the State verifies at
  each individual's regularly scheduled redetermination of eligibility, as SSA 1902(xx)(4) says
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment; court ruling: an order in Massachusetts
  v. Oz or Taylor v. Kennedy on § 435.557(a)(vii) or (a)(viii)
- Note: Could go either way, so dangerous: a person who has become pregnant since their last renewal, told the State
  will find a new exclusion in its own records, may not tell it, where the State holds no record of it, and a person
  told the State looks for hours first may gather hours they would not need. The preamble says the same three times:
  "the State must first check all reliable information available to the State to confirm the individual is not a
  specified excluded individual" (line 1788, 91 FR 33397); before verifying compliance "the State must first confirm the
  individual is an applicable individual subject to the community engagement requirement and not a specified excluded
  individual" (line 1805, 91 FR 33398); and "when conducting more frequent verifications, the State must not conduct a
  more frequent verification for a specified excluded individual but must begin the verification process by confirming
  that beneficiaries who have been applicable individuals have not become specified excluded individuals" (line 1856, 91
  FR 33402). Each folds here. Reliable information available to the State is defined at § 435.557(a), "information
  necessary for determining eligibility to which the agency has access or should have access" (line 29 of the June 29
  correction), which increment 2.6a rows under decision record 0017. Its (a)(vii) and (a)(viii), the 12-month limits on
  claims and encounter data, are what decision record 0007 says the States' motion in Massachusetts v. Oz pressed and
  Taylor v. Kennedy challenges, and the court in Massachusetts v. Oz upheld the twelve-month lookback, as
  frailty-verification-uses-no-information-older-than-12-months says; the rows on them are 2.6a's. Who is a specified
  excluded individual is § 435.554, in the topic on who the requirement applies to, and
  specified-excluded-individual-not-subject-to-community-engagement says such a person is not subject to the
  requirement. Paragraph (d)(2) is on 91 FR 39029. Whether a person newly qualifies as a specified excluded individual
  is the agency's determination.

### more-frequent-check-uses-all-reliable-information-before-asking

- Rule: If the individual continues to be an applicable individual, the agency must attempt to verify that the
  individual demonstrated community engagement in accordance with §§ 435.552 and 435.556, or was deemed to have
  demonstrated community engagement, under § 435.553 or, if applicable, § 435.555, using all reliable information
  available to the State for all relevant months, before requesting additional information and documentation from the
  individual consistent with § 435.557 and initiating the noncompliance procedures under § 435.558.
- Citation: 42 CFR 435.557(d)(3); 91 FR 39029
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:90 "If the individual continues to be an applicable individual, the agency must attempt to verify that the individual demonstrated community engagement in accordance with"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:90 "using all reliable information available to the State for all relevant months, before requesting additional information and documentation from the individual consistent with this section and initiating the noncompliance procedures under"
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15597 "establish processes and use reliable information available to"
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15601 "without requiring, where possible, the applicable"
- Tier: regulation
- State election: yes; the state chooses whether to verify more often than at each regularly scheduled redetermination
  under § 435.557(d), and how often; where it has not chosen, this paragraph does not apply, and the State verifies at
  each individual's regularly scheduled redetermination of eligibility, as SSA 1902(xx)(4) says
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment; court ruling: an order in Massachusetts
  v. Oz or Taylor v. Kennedy on § 435.557(a)(vii) or (a)(viii)
- Note: Could go either way, so dangerous: a person told the State must look in its own records first may not answer a
  request it then sends, and a person told the State always asks first may send pay stubs for months its payroll data
  already shows. The statute, SSA 1902(xx)(5), has the State use reliable information available to it "without
  requiring, where possible, the applicable individual to submit additional information" (the stored Public Law, lines
  15589 to 15602). The preamble restates the paragraph, "before requesting information from the individual or initiating
  noncompliance procedures in accordance with" § 435.558 (line 1788, 91 FR 33397), and adds that when the State cannot
  verify a required month from reliable information, it "must comply with the requirements at § 435.557(b)(2) and seek
  additional information from the individual to verify their continued eligibility" (line 1790, 91 FR 33397). §
  435.557(a) to (c), the definition of reliable information available to the State and the requests to the person
  "consistent with this section" among them, are increment 2.6a's under decision record 0017; the account of the
  lawsuits on § 435.557(a)(vii) and (a)(viii) is in check-for-a-new-exclusion-before-each-more-frequent-check. The
  relevant months are those of enrollee-review-period-with-more-frequent-checks. The noncompliance procedures after a
  check between renewals are more-frequent-check-notice-after-data-check and
  more-frequent-check-notice-after-information-request, and the open question "Which option applies to checks between
  renewals where a state's plan records no choice?" asks which applies where the plan is silent. Paragraph (d)(3) is on
  91 FR 39029. Whether a person met the requirement for a month is the agency's determination.

### excluded-status-not-rechecked-between-renewals-without-new-information

- Rule: The agency may not reverify the specified excluded status of an individual between regularly scheduled
  redeterminations if the individual was determined to be a specified excluded individual at their last determination or
  redetermination of eligibility or during a more frequent verification of community engagement under § 435.557, unless
  the agency has information indicating the individual's specified excluded individual status has changed.
- Citation: 42 CFR 435.557(d)(4); 91 FR 39029
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:91 "The agency may not reverify the specified excluded status of an individual between regularly scheduled redeterminations if the individual was determined to be a specified excluded individual at their last determination or redetermination of eligibility"
- Source: docs/domain/sources/federal-register/C1-2026-11094.xml:91 "or during a more frequent verification of community engagement under this section unless the agency has information indicating the individual's specified excluded individual status has changed."
- Tier: regulation
- State election: yes; the state chooses whether to verify more often than at each regularly scheduled redetermination
  under § 435.557(d); where it has not chosen, it makes no more frequent verification for (d)(4) to limit, the preamble
  reading the paragraph as a limit on that process (line 1856)
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; CMS guidance; state plan amendment
- Note: Could go either way, so dangerous: a parent whose youngest child turns 14 before their renewal, told their
  status is never looked at again before then, may not expect the requirement to reach them, and a parent told the State
  rechecks their status at every check may send proof the State already holds. The research ledger calls the error
  burdensome (L2-20, ledger line 95); this row writes both directions. The paragraph sits under (d), headed "State
  option to conduct more frequent verifications" (C1-2026-11094.xml lines 84 to 91), after (d)(1) to (d)(3), which
  govern the checks of a State that elects the option, and the preamble reads it as a limit on that process: "States
  may not reverify a specified excluded individual's status as such between regular scheduled renewals as part of the
  more frequent verification process (if elected by the State), unless the State has information indicating the
  individual's status has changed", and the option "does not apply to specified excluded individuals" (line 1856,
  91 FR 33402), which folds here. The preamble's reading that information of an anticipated change also
  counts is excluded-not-rechecked-unless-change-or-anticipated-change. Which months are assessed when a person loses
  the status is losing-excluded-status-uses-the-change-review-period, and the notice it takes is
  losing-excluded-status-is-an-action-with-advance-notice. Paragraph (d)(4) is on 91 FR 39029. Whether a person's status
  has changed is the agency's determination.

### excluded-not-rechecked-unless-change-or-anticipated-change

- Rule: The preamble says that more frequent verifications are specific to applicable individuals, so, consistent with §
  435.557(d)(4), individuals identified as specified excluded individuals during their most recent verification are not
  subject to more frequent verifications, unless the State has information indicating the individual is no longer a
  specified excluded individual, or that the individual may be losing their status as a specified excluded individual
  due to an anticipated change, such as turning age 19.
- Citation: Preamble to 42 CFR 435.557(d)(4); 91 FR 33397
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1788 "more frequent verifications are specific to applicable individuals"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1788 "individuals identified as specified excluded individuals during their most recent verification are not subject to more frequent verifications, unless the State has information indicating the individual is no longer a specified excluded individual"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:1788 "or that the individual may be losing their status as a specified excluded individual due to an anticipated change, such as turning age 19"
- Tier: preamble
- State election: yes; the state chooses whether to verify more often than at each regularly scheduled redetermination
  under § 435.557(d); where it has not chosen, it makes no more frequent verification, for this row to reach
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment
- Note: Could go either way, so dangerous: a parent whose youngest child turns 14 next month, told a check between
  renewals cannot look at their status until it has changed, may not expect the requirement to reach them, and a parent
  told every check looks at their status may send proof the State already holds. The regulation's words, in
  excluded-status-not-rechecked-between-renewals-without-new-information, are information indicating the status "has
  changed"; the preamble adds information that the person may be losing it to an anticipated change. § 435.916(d)(2), in
  the interim final rule's text of that section, has the agency, where it "has information about anticipated changes in
  a beneficiary's circumstances that may affect his or her eligibility", redetermine eligibility "at the appropriate
  time based on such changes" (line 4273); § 435.916 is increment 3's to row. The preamble's "section II.H.d.2." is the
  passage headed Changes in an Individual's Status as a Specified Excluded Individual (lines 1701 to 1708), whose
  example is a parent whose dependent child turns age 14 (lines 1703 and 1705), carried by
  losing-excluded-status-uses-the-change-review-period. The passage does not say which status turning age 19 ends. Line
  1788 is on 91 FR 33397, after the page marker on line 1781. Whether a person is losing the status is the agency's
  determination.

### requirement-is-a-condition-of-eligibility-from-january-1-2027

- Rule: Unless granted an exemption under § 435.560, the agency must require applicable individuals, as defined at
  § 435.551, to comply with the requirement to demonstrate community engagement under §§ 435.552 and 435.556, or be
  deemed to have demonstrated community engagement under § 435.553 or, if applicable, § 435.555, as a condition of
  eligibility for medical assistance furnished on or after January 1, 2027.
- Citation: 42 CFR 435.559(a); 91 FR 33478
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3996 "(a) Unless granted an exemption under"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3996 "the agency must require applicable individuals, as defined at"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3996 "to comply with the requirement to demonstrate community engagement under"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3996 "or be deemed to have demonstrated community engagement under"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3996 "as a condition of eligibility for medical assistance furnished on or after January 1, 2027."
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15422 "in paragraph (11), beginning not later than the first day of the"
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15423 "first quarter that begins after December 31, 2026"
- Tier: regulation
- State election: yes; the state chooses whether to implement before January 1, 2027 under § 435.559(b), whether to
  request the exemption under § 435.560, which CMS temporarily may grant, and whether it offers the short-term hardship
  exception under § 435.555, which "if applicable" names; where it has not chosen, the requirement is a condition of
  eligibility for medical assistance furnished on or after January 1, 2027, and a person may be deemed to have
  demonstrated community engagement for a month only under § 435.553, where they meet one of its conditions, and not
  under § 435.555
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment; CMS guidance
- Note: Could go either way, so dangerous: a person told the requirement does not start until later, or that their State
  has an exemption it has not been granted, may do nothing in the months the State assesses and lose coverage, and a
  person told it reaches medical assistance before January 1, 2027, in a State that has not chosen to start early, may
  gather proof for an application made, or a renewal initiated, before that date, at which the State does not check
  it, or put off applying. The statute, SSA 1902(xx)(1), sets the start, except as provided in its paragraph (11),
  "beginning not later than the first day of the first quarter that begins after
  December 31, 2026" (the stored Public Law, lines 15421 to 15423). The preamble says the requirement "applies to
  applicable individuals already enrolled in the State's Medicaid program as of that date, as well as to those newly
  applying on or after that date who enroll" (line 2144, 91 FR 33416). When an enrollee is first checked is
  enrollee-first-checked-at-first-renewal-initiated-on-or-after-start, and an application pending on the date is
  application-before-start-decided-under-rules-on-submission. The good faith effort exemption is increment 2.7b's to
  row, under decision record 0015: under § 435.560(a), CMS "temporarily may exempt a State from the requirement to
  implement" §§ 435.550 through 435.559 and 435.561 through 435.563 in accordance with § 435.559 where the State submits
  a request and CMS determines it is demonstrating a good faith effort (docs/domain/cms-2454-ifc/2026-11094.xml:4006 to
  :4009). CMS's letter SMD 26-006, also increment 2.7b's, offers all states an optional "hold harmless" period through
  June 30, 2027, during which states that elect the option "may suspend denials of eligibility and disenrollments when
  applicable individuals do not demonstrate compliance with community engagement"
  (docs/domain/sources/cms/smd-26-006.txt:50 to :52), and says it "applies only to the requirement at section
  1902(xx)(1) of the Act and 42 C.F.R. § 435.559 to condition initial or continued eligibility on demonstration of
  community engagement" (lines 76 to 78); the skill's watch list follows which states elect it. Applicable individual is
  applicable-individual-defined, in the topic on who the requirement applies to, and the words of paragraph (a) after it
  read as community-engagement-is-a-condition-of-eligibility reads them for § 435.556(a).
  adult-group-eligibility-subject-to-community-engagement, in the topic on who the requirement applies to, rests its
  State election on this paragraph and § 435.559(b). Line 3996 is on 91 FR 33478, after the page marker on line 3976.
  Whether a State is granted an exemption is CMS's determination; whether a person is an applicable individual, and
  whether they demonstrated or are deemed to have demonstrated community engagement, is the agency's determination.

### state-may-implement-before-january-1-2027

- Rule: The agency may elect to implement §§ 435.550 through 435.563 before January 1, 2027, under the State plan or a
  demonstration project under section 1115 of the Act.
- Citation: 42 CFR 435.559(b); 91 FR 33478
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3997 "(b) The agency may elect to implement"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3997 "before January 1, 2027, under the State plan or a demonstration project under section 1115 of the Act."
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15424 "option of the State under a waiver or demonstration project"
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15425 "under section 1115 or the State plan, such earlier date as the"
- Source: docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html:15426 "State may specify"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2132 "A State has the option to implement the community engagement requirement before January 1, 2027, either under the State plan or a section 1115 demonstration."
- Tier: regulation
- State election: yes; the state chooses whether to implement §§ 435.550 through 435.563 before January 1, 2027, and
  whether under the State plan or a demonstration project under section 1115 of the Act; where it has not chosen,
  § 435.559(a) makes the requirement a condition of eligibility for medical assistance furnished on or after January 1,
  2027, unless the State is granted an exemption under § 435.560
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment
- Note: Could go either way, so dangerous: a person in a State that has chosen an earlier date, told the requirement
  starts on January 1, 2027, may let months go by that the State assesses, and a person in a State that has not, told it
  has already started, may gather proof for an application made, or a renewal initiated, before the State's start
  date, at which the State does not check it, or put off applying. The statute, SSA 1902(xx)(1), gives the State the
  option, "under a waiver or demonstration project under section 1115 or the State plan", of "such
  earlier date as the State may specify" (the stored Public Law, lines 15423 to 15426), and the preamble says the same
  at line 2132 (91 FR 33415). Section 1115 of the Act is 42 U.S.C. 1315, Demonstration projects, stored under decision
  record 0015's second exception, since whether a State runs a demonstration project, and what it covers, is a fact
  about that State: docs/domain/sources/govinfo/42-usc-1315-2024-edition-2026-12-01.html:19 "In the case of any
  experimental, pilot, or demonstration project which, in the judgment of the Secretary, is likely to assist in
  promoting the objectives of", and its paragraph (1) lets the Secretary waive compliance with requirements of sections
  it lists, section 1396a of the title among them, "to the extent and for the period he finds necessary" (line 20). The
  stored edition is current through 2025-01-06 and so lacks the subsection (g) that Public Law 119-21 section 71118 adds
  (the stored Public Law, lines 15366 to 15400), which this row does not rely on. Who is an applicable individual under
  a demonstration is applicable-individual-under-a-demonstration, in the topic on who the requirement applies to. The
  date a State chooses is its implementation date, implementation-date-defined, and what it changes for a person already
  enrolled is enrollee-first-checked-at-first-renewal-initiated-on-or-after-start. Colorado's date is a Colorado fact
  for increment 4. Line 3997 is on 91 FR 33478, after the page marker on line 3976. Whether a State has chosen an
  earlier date is a fact about that State, in its State plan or demonstration.

### enrollee-first-checked-at-first-renewal-initiated-on-or-after-start

- Rule: For a beneficiary who is enrolled as of the State's implementation date, the agency must verify compliance with
  the community engagement requirement at the applicable individual's first renewal initiated on or after the
  implementation date.
- Citation: 42 CFR 435.559(c); 91 FR 33478
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:3998 "(c) For a beneficiary who is enrolled as of the State's implementation date, the agency must verify compliance with the community engagement requirement at the applicable individual's first renewal initiated on or after the implementation date."
- Tier: regulation
- State election: yes; the state chooses its implementation date, January 1, 2027 or an earlier date under § 435.559(b),
  and when it initiates each renewal; where it has not chosen, its date is January 1, 2027, and the first check is at
  the first renewal initiated on or after that date, unless the State is granted an exemption under § 435.560
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment; CMS guidance
- Note: Could go either way, so dangerous: an enrollee whose renewal is due on January 31, 2027 and was initiated in
  November 2026, told that renewal checks community engagement, may gather proof the State does not ask for at it, and
  an enrollee whose renewal the State initiates in the first week after its implementation date, told the check waits
  for the renewal after, may let the months the State assesses go by. The preamble says the requirement "applies to
  applicable individuals already enrolled in the State's Medicaid program as of that date, as well as to those newly
  applying on or after that date who enroll" (line 2144, 91 FR 33416), and that the statute does not explicitly state
  when States must first verify compliance for individuals already enrolled (line 2144). Its reading, with when a
  renewal is initiated, is renewal-initiated-when-ex-parte-review-begins. A person enrolled after the date from an
  application submitted before it is application-before-start-decided-under-rules-on-submission. The months the check
  reaches are enrollee-review-period-at-renewal-without-more-frequent-checks. CMS's letter SMD 26-001, increment 2.7b's
  to row under decision record 0015, beside increment 1's four rows from reschedule-2027-renewals-to-six-months to
  shortened-renewal-period-needs-advance-notice, says states will need updates for "a determination of compliance with
  community engagement, at each scheduled renewal on or after January 1, 2027"
  (docs/domain/sources/cms/smd-26-001.txt:172 and :173), and, for the 6-month renewals of SSA 1902(e)(14)(L), that CMS
  interprets "scheduled" "to refer to the date when the state initiates the" renewal process (line 268). Line 3998 is on
  91 FR 33478, after the page marker on line 3976. Which renewal is a person's first on or after the date, and whether
  they met the requirement at it, is the agency's determination.

### eligibility-effective-up-to-third-month-before-application

- Rule: The agency must make eligibility for Medicaid effective no later than the third month before the month of
  application if the individual received Medicaid services, at any time during that period, of a type covered under the
  plan, and would have been eligible for Medicaid at the time he received the services if he had applied (or someone had
  applied for him), regardless of whether the individual is alive when application for Medicaid is made.
- Citation: 42 CFR 435.915(a), (a)(1), (a)(2); eCFR 2026-11-30
- Source: docs/domain/sources/ecfr/2026-11-30/42-cfr-435.915.xml:4 "(a) The agency must make eligibility for Medicaid effective no later than the third month before the month of application if the individual"
- Source: docs/domain/sources/ecfr/2026-11-30/42-cfr-435.915.xml:5 "(1) Received Medicaid services, at any time during that period, of a type covered under the plan; and"
- Source: docs/domain/sources/ecfr/2026-11-30/42-cfr-435.915.xml:6 "(2) Would have been eligible for Medicaid at the time he received the services if he had applied (or someone had applied for him), regardless of whether the individual is alive when application for Medicaid is made."
- Tier: regulation
- State election: no
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; CMS guidance
- Note: Could go either way, so dangerous: a new applicant in the adult group told their Medicaid can reach back to the
  third month before the month they apply may count on it to pay a bill from a month it does not reach, and one told it
  cannot reach back at all may not ask the State about care in the month before. From 2027 the sources conflict on how
  far back it reaches, for that group and for everyone else, and the open question "For an applicant from 2027, which
  governs how far back eligibility reaches: the regulation's third month before the month of application, or the
  statute's month before for the adult expansion group and second month before for everyone else?" sets out both.
  Public Law 119-21 section 71112(a), increment 2.7b's to row under decision record 0015, amends SSA 1902(a)(34) so
  that for an individual who "is enrolled under paragraph (10)(A)(i)(VIII)", assistance is made available for care and
  services "furnished in or after the month before the month in which the individual made application" (the stored
  Public Law, lines 14909 to 14921), and for an individual who "is not described in subparagraph (A)", for care and
  services furnished "in or after the second month before the month in which the individual made application" (lines
  14927 to 14931). Section 71112(b) amends SSA 1905(a) the same way, striking "the third month before the month in
  which the recipient makes application for assistance" (lines 14938 to 14946). Section 71112(d) applies the
  amendments to individuals whose eligibility is "based on an application made on or after the first day of the first
  quarter that begins after December 31, 2026" (lines 14967 to 14973). CMS's letter SMD 26-001, also increment 2.7b's,
  says that individuals enrolled in the adult group under section 1902(a)(10)(A)(i)(VIII) "will be limited to a maximum
  of one month" of retroactive eligibility prior to the month of application (docs/domain/sources/cms/smd-26-001.txt:249
  and :250, footnote 16, page 6). The preamble names § 435.915 once, for applications pending on the State's
  implementation date (line 2138), application-before-start-decided-under-rules-on-submission. The paragraph's words,
  "he" among them, are eCFR's as of 2026-11-30, and its lead-in ends with a dash that the first Source stops before.
  Whether the requirement is assessed for a month of retroactive eligibility, and on which months, is the open question
  "Is community engagement assessed for a month of retroactive eligibility, and on which months?". Whether a person
  would have been eligible in an earlier month is the agency's determination.

### eligibility-may-start-first-day-of-month

- Rule: The agency may make eligibility for Medicaid effective on the first day of a month if an individual was eligible
  at any time during that month.
- Citation: 42 CFR 435.915(b); eCFR 2026-11-30
- Source: docs/domain/sources/ecfr/2026-11-30/42-cfr-435.915.xml:7 "(b) The agency may make eligiblity for Medicaid effective on the first day of a month if an individual was eligible at any time during that month."
- Tier: regulation
- State election: yes; the state chooses whether to make eligibility effective on the first day of a month in which an
  individual was eligible at any time, and specifies the date in its State plan under § 435.915(c); where it has not
  chosen, this paragraph does not apply, and eligibility is effective on the date its State plan specifies
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment
- Note: Could go either way, so dangerous: an applicant in a State that makes coverage effective on the date of
  application, told it starts on the first of the month, may count on coverage for care earlier in that month that it
  does not reach, and an applicant in a State that uses the first of the month, told it starts on the day they apply,
  may pay for or put off care it covers. The date also starts the eligibility period whose renewal checks an enrollee's
  months, enrollee-review-period-at-renewal-without-more-frequent-checks: CMS's letter SMD 26-001, increment 2.7b's to
  row under decision record 0015, says an individual's effective date of coverage "(which marks the start of their
  eligibility period) is determined in accordance with the state plan and may be either the date of application or the
  first day of the month of application" (docs/domain/sources/cms/smd-26-001.txt:226 to :228, its footnote 15 citing
  § 435.915(b) and (c)), and that months of coverage before that date under the retroactive eligibility period "would
  not be included in an individual’s eligibility period" (lines 229 to 231). eCFR spells the paragraph's "eligiblity"
  so, and the Source quotes it as served. Whether a person was eligible in a month is the agency's determination.

### state-plan-specifies-effective-date

- Rule: The State plan must specify the date on which eligibility will be made effective.
- Citation: 42 CFR 435.915(c); eCFR 2026-11-30
- Source: docs/domain/sources/ecfr/2026-11-30/42-cfr-435.915.xml:8 "(c) The State plan must specify the date on which eligibility will be made effective."
- Tier: regulation
- State election: yes; the state chooses the date on which eligibility will be made effective, within § 435.915(a) and
  (b), and specifies it in its State plan; where it has not chosen, this paragraph sets no date
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; eCFR amendment; state plan amendment
- Note: Could go either way, so dangerous: a person told every State makes Medicaid effective on the same date may count
  on coverage for days of the month their State's plan does not reach, or give up on days it does. SMD 26-001, increment
  2.7b's to row, gives the effective date as either the date of application or the first day of the month of
  application, in accordance with the state plan (docs/domain/sources/cms/smd-26-001.txt:227 and :228); the
  first-of-the-month option is in the regulation as eligibility-may-start-first-day-of-month. Colorado's date is a
  Colorado fact for increment 4. The paragraph is line 8 of the eCFR copy as of 2026-11-30. The date a person's
  eligibility took effect is the agency's determination.

### implementation-date-defined

- Rule: The preamble considers a State's implementation date to be the date on which fulfilling the community engagement
  requirement becomes a condition of eligibility for applicable individuals. Applicable individuals who submit an
  application for medical assistance on or after the implementation date must be required to demonstrate or be deemed to
  demonstrate community engagement as a condition of eligibility, and beginning on the implementation date, enrolled
  beneficiaries must demonstrate or be deemed to have demonstrated community engagement as part of periodic renewals of
  eligibility, or more frequently, if elected by the State.
- Citation: Preamble to 42 CFR 435.559(a), (c); 91 FR 33415
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2134 "to be the date on which fulfilling the community engagement requirement becomes a condition of eligibility for applicable individuals."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2134 "applicable individuals who submit an application for medical assistance on or after the implementation date must be required to demonstrate or be deemed to demonstrate community engagement as a condition of eligibility."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2134 "Beginning on the implementation date, enrolled beneficiaries must demonstrate or be deemed to have demonstrated community engagement as part of periodic renewals of eligibility, or more frequently, if elected by the State."
- Tier: preamble
- State election: yes; the state chooses its implementation date, January 1, 2027 or an earlier date under § 435.559(b),
  and whether to verify more often than at each renewal under § 435.557(d); where it has not chosen, the requirement is
  a condition of eligibility for medical assistance furnished on or after January 1, 2027, under § 435.559(a), unless
  the State is granted an exemption under § 435.560, and enrollees are checked at periodic renewals
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment
- Note: Could go either way, so dangerous: a person who applies on or after the State's implementation date, told the
  requirement reaches only people already enrolled, may apply without the months the State asks for, and an enrollee
  told they must show community engagement from the date itself, rather than at a renewal, may gather proof before any
  check asks for it. The regulation uses the term in § 435.559(c),
  enrollee-first-checked-at-first-renewal-initiated-on-or-after-start, and § 435.559(a) and (b) set the date,
  requirement-is-a-condition-of-eligibility-from-january-1-2027 and state-may-implement-before-january-1-2027. More
  frequent checks are state-may-check-more-often-than-each-renewal. The notice before the date is increment 2.8's to
  row, under decision record 0015: the preamble says that, "As required at" § 435.561(b)(1), "States must notify certain
  individuals of the requirement to demonstrate community engagement before the State's implementation date" (line
  2134), and § 435.561(b)(1) sets that notice "Three months plus the number of months specified by the State under"
  § 435.556(a)(1) before January 1, 2027 or, if applicable, before "the State's earlier implementation date as elected
  by the state under" § 435.559(b) (docs/domain/cms-2454-ifc/2026-11094.xml:4057 and :4058, 91 FR 33478). Line 2134 is
  on 91 FR 33415, after the page marker on line 2124. Whether a person is an applicable individual is the agency's
  determination.

### application-before-start-decided-under-rules-on-submission

- Rule: The preamble says that applications submitted before implementation of the community engagement requirement, for
  which eligibility determinations have not yet been made, must be adjudicated according to the policies in place on the
  date the application was submitted, consistent with § 435.915, which provides that the effective date of Medicaid
  coverage is based on the date an application is submitted. If applicable individuals included on such an application
  are determined eligible and enrolled, the State must then apply the new requirement to them in accordance with the
  requirements for enrolled beneficiaries. In the preamble's example, of a State with an implementation date of January
  1, 2027 that requires community engagement in the month before the month of application, an application submitted on
  December 15, 2026 must be adjudicated based on the eligibility rules in place on December 15, 2026, even if the
  determination is not made until January 15, 2027, so the State must not evaluate whether the individual is an
  applicable individual and whether they demonstrated community engagement in November 2026; if the person is determined
  eligible and enrolled, the applicability of the requirement and their compliance with it will be evaluated as part of
  their next scheduled periodic renewal of eligibility.
- Citation: Preamble to 42 CFR 435.559(a); 91 FR 33415-33416
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2138 "These pending applications must be adjudicated according to the policies in place on the date the application was submitted, consistent with"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2138 "which provides that the effective date of Medicaid coverage is based on the date an application is submitted."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2138 "If applicable individuals included on such an application are determined eligible and enrolled, the State must then apply the new community engagement requirement to these individuals in accordance with requirements for"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2142 "An application for medical assistance that is submitted on December 15, 2026, must be adjudicated based on the eligibility rules in place on December 15, 2026, even if an eligibility determination is not made until January 15, 2027 (after the implementation date)."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2142 "the State must not evaluate whether the individual is an applicable individual and whether the individual demonstrated community engagement in November 2026, the month before the month of application."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2142 "then the applicability of the community engagement requirement and the individual's compliance with the requirement will be evaluated as part of the person's next scheduled periodic renewal of eligibility."
- Tier: preamble
- State election: yes; the state chooses its implementation date, January 1, 2027 or an earlier date under § 435.559(b),
  and the number of months before the month of application it requires; where it has not chosen, its date is January 1,
  2027, and an application submitted before that date is adjudicated under the rules in place on the date it was
  submitted
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment
- Note: Could go either way, so dangerous: a person who applied in December 2026, told their application will be judged
  on the new requirement, may gather proof for a month the State must not evaluate, and the same person, told the
  requirement will never reach them, may not prepare for the renewal at which it is first evaluated. § 435.559(a) makes
  the requirement a condition of eligibility "for medical assistance furnished on or after January 1, 2027" (line 3996),
  requirement-is-a-condition-of-eligibility-from-january-1-2027, and the preamble applies that to an application pending
  on the date through § 435.915, eligibility-effective-up-to-third-month-before-application and the two rows after it.
  The example's State also does not elect more frequent verifications (line 2142). The months the next renewal checks
  are enrollee-review-period-at-renewal-without-more-frequent-checks. The notice on enrolling is increment 2.8's to row,
  under decision record 0015: the preamble says "the individual must be notified of the community engagement requirement
  when they enroll in coverage, in accordance with the outreach requirements in section II.L. of this IFC and" § 435.561
  (line 2142), and § 435.561(b)(2) has that notice "Upon enrollment, during the period of time between the initial
  outreach notice and implementation of the community engagement requirement"
  (docs/domain/cms-2454-ifc/2026-11094.xml:4064, 91 FR 33479). Line 2138 is on 91 FR 33415, after the page marker on
  line 2124, and the paragraph ends on 91 FR 33416, where line 2142 is, after the page marker on line 2139. When an
  application was submitted, and whether a person is an applicable individual, is the agency's determination.

### renewal-initiated-when-ex-parte-review-begins

- Rule: The preamble interprets the statute, at the paragraph it cites as section 1902(xx)(a)(1)(B) of the Act, to allow
  States to begin verifying an applicable individual's compliance with community engagement at the first renewal
  initiated on or after the State's implementation date. A renewal is considered initiated when the State begins
  reviewing reliable information available to the State in an effort to complete a beneficiary's renewal without
  requiring a renewal form or other information from the beneficiary in accordance with § 435.916(a)(2) (ex parte
  renewal).
- Citation: Preamble to 42 CFR 435.559(c); 91 FR 33416
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2149 "we interpret section 1902(xx)(a)(1)(B) of the Act to allow States to begin verifying an applicable individual's compliance with community engagement at the first renewal initiated on or after the State's implementation date."
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2149 "A renewal is considered initiated when the State begins reviewing reliable information available to the State in an effort to complete a beneficiary's renewal without requiring a renewal form or other information from the beneficiary in accordance with"
- Source: docs/domain/cms-2454-ifc/2026-11094.xml:2151 "We conclude it is a reasonable approach to base the first required verification of an enrolled beneficiary's compliance with the community engagement requirement on when a renewal is initiated in relation to the State's implementation date."
- Tier: preamble
- State election: yes; the state chooses its implementation date, January 1, 2027 or an earlier date under § 435.559(b),
  and how far ahead of the end of an eligibility period it initiates a renewal; where it has not chosen, its date is
  January 1, 2027, and the first check is at the first renewal initiated on or after that date, unless the State is
  granted an exemption under § 435.560
- Verified: 2026-12-01, read in source
- Error direction: dangerous
- Recheck: final rule; correction notice; CMS guidance; state plan amendment
- Note: Could go either way, so dangerous: an enrollee whose renewal is due on January 31, 2027 and was initiated in
  November 2026, told the State checks community engagement at it because it ends after the State's date, may gather
  proof the State does not ask for, and an enrollee whose renewal the State initiates in the first week of January 2027,
  told it is too soon after the date to count, may let the months it assesses go by. The preamble says the statute "does
  not explicitly state when States must first verify compliance" for individuals already enrolled (line 2144), and that
  its language "is ambiguous for eligibility periods that began prior to a State's implementation date and for which the
  renewal process is under way" on that date (line 2146). It considered first assessing compliance based on the end date
  of the eligibility period and did not take it, because "many States have a renewal process that takes between 60 to 90
  days", so a renewal due on January 31, 2027 could be initiated as early as November 2026 and the State would have to
  request information about community engagement before its implementation date (line 2151). The statute's paragraph is
  SSA 1902(xx)(1)(B), in the stored Public Law at lines 15442 to 15459; the preamble writes it "1902(xx)(a)(1)(B)". Its
  reading is "Consistent with other guidance provided to States when applying a change in policy that affects renewals"
  (line 2146), and footnote 107 cites CMS's letter SMD 26-001 (line 2156), increment 2.7b's to row under decision record
  0015, which says CMS interprets "scheduled" "to refer to the date when the state initiates the" renewal process,
  "because the renewal process is not a single moment or day and can take several weeks or months"
  (docs/domain/sources/cms/smd-26-001.txt:268 to :270). § 435.916(a)(2), the renewal on the basis of information
  available to the agency, is increment 3's to row: "The agency must make a redetermination of eligibility without
  requiring information from the individual if able to do so" (docs/domain/cms-2454-ifc/2026-11094.xml:4240, 91 FR
  33480). Which months a State assesses when it initiates a renewal before the date it is due is the open question "When
  a State starts a renewal before the date it is due, which months of the review period does it assess?". The rule this
  reads is enrollee-first-checked-at-first-renewal-initiated-on-or-after-start. Lines 2144 to 2156 are on 91 FR 33416,
  after the page marker on line 2139. When a person's renewal was initiated is the agency's determination.
