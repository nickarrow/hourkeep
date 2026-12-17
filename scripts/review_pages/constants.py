"""What the review pages are made from and where they go, the addresses they link to, and the start-here rows."""

from __future__ import annotations

import re

REVIEW = "docs/review/"  # the review pages, from the repository root
OPEN_QUESTIONS = "docs/domain/open-questions.md"
LANDING_PAGE = "README.md"
OPEN_QUESTIONS_PAGE = "open-questions.md"
STATE_FACTS_PAGE = "state-facts.md"
DOMAIN_FROM_REVIEW = "../domain/"  # the corpus, docs/domain/, as a page in docs/review/ links it
EXTRACT_FROM_REVIEW = "../domain/community-engagement-extract.md"  # the extract, as a page in docs/review/ links it
LEDGER_FROM_REVIEW = "../domain/research/2026-10-16-policy/ledger.md"  # the research ledger, likewise
CODE_OF_CONDUCT_FROM_REVIEW = "../../CODE_OF_CONDUCT.md"  # the code of conduct, at the repository root, likewise
FEDERAL_STATE = "federal"  # the state file whose facts come first
# The open questions page's groups, in the order it shows them, each its ## heading and the sentence under it. The
# owner decided on 2026-10-22 that conflicts come first, since each of those has two sources that say different
# things.
CONFLICT_GROUP = "Where the sources conflict"
FEDERAL_GROUP = "Questions about the federal rule"
STATE_RULES_GROUP = "Questions about a state's own rules"
STATE_CHOICE_GROUP = "Waiting on a choice a state has not published"
# A question whose part moved to the state facts, as decision record 0006 sets out, goes in this group, last, and
# the opening paragraph gains MOVED_OPENING when one does.
MOVED_GROUP = "Moved to the state facts"
MOVED_OPENING = "The last group holds questions whose part moved to the state facts, each under its old title."
# A question a stored source answers, as decision record 0022 sets out, goes in this group, after the open groups and
# before the moved one, and the opening paragraph gains ANSWERED_OPENING, before MOVED_OPENING, when one does.
ANSWERED_GROUP = "Answered by a published source"
ANSWERED_OPENING = ("A group after the open questions holds questions a published source now answers, each under "
                    "its old title.")
# An open question holding a working answer, as decision record 0023 sets out, goes in this group whatever its
# reasons, after the other open groups and before the answered one. The opening paragraph gains WORKING_ANSWER_OPENING,
# before ANSWERED_OPENING, when any question holds an understanding or a working answer. Each understanding, the
# working answer, its error direction and its next step are shown after the question's Rows it holds up, under the
# labels below, and an understanding with no working answer is shown, so labeled, in its question's own group.
WORKING_ANSWER_GROUP = "Open, with a working answer HourKeep acts on"
WORKING_ANSWER_OPENING = (
    "A group after the other open questions holds those on which HourKeep acts on a working answer until a published "
    "source settles them, whatever their reasons, so a question whose sources conflict may stand there. A working "
    "answer is what HourKeep does meanwhile, and an understanding is what HourKeep's maintainer understood CMS to say "
    "where CMS did not publish it. The date beside each is the day the maintainer approved its words. CMS has "
    "published neither, neither answers the question, and anyone who can confirm or correct one can comment on it.")
# An open question holding the plain layer of decision record 0028 shows its Plain question as its heading, with an
# empty anchor inside it carrying the anchor GitHub gives the record's title, then IN_THE_RECORD_LABEL and the title,
# its Summary, PLAIN_ANSWER_LABEL and its Plain working answer where it holds one, then THE_RECORD_LABEL and its
# fields. A plain question that is its title word for word is shown as the title, with no anchor and no
# IN_THE_RECORD_LABEL line. The opening paragraph gains PLAIN_OPENING, before WORKING_ANSWER_OPENING, when any question
# still open holds a plain question.
IN_THE_RECORD_LABEL = "In the record: "
PLAIN_ANSWER_LABEL = "HourKeep's working answer: "
THE_RECORD_LABEL = "The record:"
PLAIN_OPENING = (
    "Each question still open is shown under a plain question, with its record title under it where the two differ. "
    "The plain question, the summary and HourKeep's working answer in plain words restate the record in plainer words "
    "and rank below it, so where they differ, the record is right. A comment names the question by its record title, "
    "which the comment links fill in.")
UNDERSTOOD_LABEL = "What HourKeep's maintainer understood CMS to say, not published by CMS"
WORKING_ANSWER_LABEL = "HourKeep's working answer, not published by CMS"
IF_WORKING_ANSWER_WRONG = "If this working answer were wrong:"
NEXT_STEP_LABEL = "What HourKeep tells a person to do:"
QUESTION_GROUPS = (
    (CONFLICT_GROUP, "Two sources say different things, and HourKeep does not pick a side until someone who can "
                     "decide says which governs."),
    (FEDERAL_GROUP, "The federal rule raises these and does not answer them. CMS can settle them, and anyone who "
                    "knows how CMS reads its rule can help."),
    (STATE_RULES_GROUP, "A state's own rules or its Medicaid agency's pages leave these unclear. The state's "
                        "Medicaid agency can settle them."),
    (STATE_CHOICE_GROUP, "The federal rule lets a state choose, and no stored source says what the state chose. The "
                         "state's adopted rules, or its Medicaid agency, can settle these."),
    (WORKING_ANSWER_GROUP, "These are still open. Until a published source settles each, HourKeep acts on the working "
                           "answer shown, which its maintainer approved and CMS has not published."),
    (ANSWERED_GROUP, "These were open questions. A published source now answers each, named under its old title."),
    (MOVED_GROUP, "These were open questions. Each is now a state fact, named under its old title, and comments on "
                  "it go to the fact."),
)
# The two reasons of the Formats that decide a group, as corpus_check's OPEN_REASONS writes them.
CONFLICT_REASON = "the sources conflict"
STATE_CHOICE_REASON = "it turns on a choice the state has not published"

# The three ways to comment, on every row, open question and state fact.
ISSUE_FORM = "https://github.com/nickarrow/hourkeep/issues/new?template=row-review.yml"
GOOGLE_FORM = "https://forms.gle/Tvs27CNLg6Jdip429"  # the landing page's plain link to the Google Form
# The Google Form with its question "Which row, state fact or open question?", entry 399684664, filled in with the
# name that follows, as read from the public form page on 2026-10-21.
GOOGLE_FORM_FOR = ("https://docs.google.com/forms/d/e/1FAIpQLSfmdg1bA4lF_frlMIl8LGIjwUS0ymtHKcqar2aB_h0evB97yQ/viewform"
                   "?usp=pp_url&entry.399684664=")
EMAIL = "policy@hourkeep.app"
CONDUCT_EMAIL = "conduct@hourkeep.app"  # where a breach of the code of conduct is reported (decision record 0011)

# The parts of a citation the pages link to the official text. Each pattern's whole match becomes the link's words.
# A CFR part's groups are its title, 42, 28, 44 or 29, its section, and the paragraph it names, if any, such as
# (a)(1), the first of a range. Title 28 holds 28 CFR 35.108, which 42 CFR 435.554(a) incorporates, title 44 holds
# 44 CFR 206.32(f), which 42 CFR 435.555 brings in, and title 29 holds 29 CFR 500.20(s)(1), which the preamble to
# 42 CFR 435.552(g) quotes for 26 U.S.C. 45R(d)(5)(B); another title is text, and a number before the title, as in
# 144 CFR, is not read as 44.
CFR_PART = re.compile(r"\b(42|28|44|29) CFR (\d+\.\d+)((?:\([A-Za-z0-9]+\))*)[^\s;,]*")
CFR_TITLE_42 = "42"
CFR_URL = "https://www.ecfr.gov/current/title-{}/section-{}"
CFR_PARAGRAPH = "#p-{}"  # eCFR's id for a paragraph, the section and paragraph percent-encoded
# eCFR gives the items of 42 CFR 435.557(a), its definitions, ids by the defined term, such as
# p-435.557(a)(Reliable%20information%20available%20to%20the%20State)(vii), and none by the item's number, so a
# citation of an item, such as 42 CFR 435.557(a)(vii), links to the definitions paragraph itself.
CFR_DEFINITIONS = {(CFR_TITLE_42, "435.557"): "(a)"}
# In an open question's text, a 42 CFR reference, and not a 28 CFR one, may be followed by a list of bare sections,
# as in "42 CFR 431.211, 431.221 and 431.231", and may be shortened to a section sign, as in "§ 431.206(c)(2)". Both
# link to title 42 only for a section in parts 400 to 499, which hold the Medicare and Medicaid rules the corpus
# cites, so that Colorado's 8.057 or 8.100 never does. A paragraph alone, such as the (c)(3) in "(c)(2), (c)(3)",
# stays text.
CFR_SECTION = r"(4\d\d\.\d+)((?:\([A-Za-z0-9]+\))*)(?![A-Za-z0-9]|\.\d)"
CFR_LISTED = re.compile(r"(, | and | or )" + CFR_SECTION)  # one more bare section, straight after the last
CFR_SECTION_SIGN = re.compile(r"§ " + CFR_SECTION)
CFR_TITLE = re.compile(r"\b(\d+) CFR\b")  # a section sign links only where the text names title 42 and no other
FR_PART = re.compile(r"(\d+) FR (\d+)(?:-\d+)?")
FR_URL = "https://www.federalregister.gov/citation/{}-FR-{}"  # the first page of a range
# A CMS letter to state Medicaid directors links to the address the manifest cites for its stored PDF, keyed by the
# letter's number, and a letter not keyed, or not in the manifest, stays text.
SMD_SOURCE = {
    "26-001": "docs/domain/sources/cms/smd-26-001.pdf",
    "26-006": "docs/domain/sources/cms/smd-26-006.pdf",
}
SMD_PART = re.compile(r"CMS SMD (" + "|".join(re.escape(letter) for letter in SMD_SOURCE) + r")(?!\d)")
# A CMS Medicaid and CHIP FAQ's address, medicaid.gov/faq/<path>/<number>, links to the address the manifest cites for
# its stored copy in cms/, found by the FAQ's number, which FAQ_SOURCE takes; a FAQ not stored stays text.
FAQ_PART = re.compile(r"medicaid\.gov/faq/\d{4}-\d{2}-\d{2}/(\d+)")
FAQ_SOURCE = r"^docs/domain/sources/cms/faq-{}-[^/]*\.html$"
# Colorado's 10 CCR 2505-10 8.000 holds the sections numbered 8.000 to 8.099, so a section such as 8.100.4 is in
# another rule of the same volume and is left as text.
CCR_PART = re.compile(r"10 CCR 2505-10 8\.0\d\d[^\s;,]*")
CCR_SOURCE = re.compile(r"^docs/domain/sources/colorado/10-ccr-2505-10-8\.000-[^/]*\.pdf$")
# Colorado's draft 10 CCR 2505-10 8.100, cited in a part that says it is the draft, links to the stored draft.
CCR_DRAFT_PART = re.compile(r"10 CCR 2505-10 8\.100(?![0-9])[^\s;,]*(?=.*\bdraft\b)")
CCR_DRAFT_SOURCE = re.compile(r"^docs/domain/sources/colorado/10-ccr-2505-10-8\.100-draft-[^/]*\.pdf$")
# A section of the Social Security Act links to its page in SSA's Compilation, keyed by section number. The number
# ends at a word boundary, so SSA 16140 does not link to section 1614, and any section not keyed stays text.
SSA_URL = {
    "1614": "https://www.ssa.gov/OP_Home/ssact/title16b/1614.htm",
    "1902": "https://www.ssa.gov/OP_Home/ssact/title19/1902.htm",
}
SSA_PART = re.compile(r"SSA (" + "|".join(re.escape(section) for section in SSA_URL) + r")\b[^\s;,]*")
PUBLIC_LAW_PART = re.compile(r"Pub\. L\. 119-21")
PUBLIC_LAW_URL = "https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm"
# A section of the United States Code links to the address the manifest records for its stored copy in govinfo/,
# whatever paragraph it names. A U.S.C. part's groups are its title, 42, 50, 26, 7, 20 or 29 so far, and its section,
# such as 1396a, 1396a-1, 1320a-7b, 45R or 5000A, and the copy is found by both: USC_SOURCE takes them, escaped, the
# section in lower case, as the stored copies' names give it. A section not stored, or another title, stays text, and
# a number before the title, as in 142 U.S.C., is not read as 42.
USC_PART = re.compile(r"\b(42|50|26|7|20|29) U\.S\.C\. (\d+[A-Za-z]*(?:-\d+[A-Za-z]*)?)[^\s;,]*")
USC_SOURCE = r"^docs/domain/sources/govinfo/{}-usc-{}-\d{{4}}-edition-[^/]*\.html$"
# A docket entry, "docket entry <n>", in a citation that names the number of a case whose entries are stored, links to
# the address its RECAP copy in courts/, the copy the rows cite, was fetched from: that copy's manifest served_url,
# since the address the manifest cites for each RECAP copy is the case's docket page. Each case's RECAP copies, keyed
# by its docket number; an entry not stored stays text, and govinfo's copy of entry 147 is not the one linked.
COURT_CASES = {"1:26-cv-12962": "docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-{}.pdf"}
DOCKET_ENTRY_PART = re.compile(r"docket entry (\d+)")
NOT_RECORDED = "not recorded"
# A row's Source that is not stored yet, 'not stored, <URL>', whose address its page shows.
NOT_STORED_ADDRESS = re.compile(r"^not stored, (\S+)$")

# The paragraph a topic page opens with, before Start here, keyed by topic file as START_HERE is; each word in it
# shaped like an identifier must be a row's, and links to the row. A topic file with none opens with Start here.
ORIENTATION = {
    "who-the-requirement-applies-to": (
        "Two terms run through this page. A person the requirement applies to is what the rule calls an applicable "
        "individual, as applicable-individual-defined sets out, and a person the rule excludes from it is a "
        "specified excluded individual, as specified-excluded-individual-not-subject-to-community-engagement and "
        "specified-excluded-individual-meets-one-category set out. Whether a person is either is the agency's "
        "determination."
    ),
    "medically-frail-or-special-medical-needs": (
        "On 2026-10-29, in Massachusetts v. Oz, a federal court vacated and set aside the words of the definition of "
        "medically frail that require a condition to significantly impair a person's ability to comply. To vacate and "
        "set aside words of a rule is to cancel them. The court also enjoined the defendants from applying those "
        "words to the states that sued, Colorado among them. To enjoin is to order someone not to do something. The "
        "enjoined side is the defendants, CMS and HHS and the officials heading them in their official capacities, "
        "their agents, employees, appointees, successors and anyone acting in concert or participation with them. The "
        "order is set out in medically-frail-impairment-phrase-vacated. The rows on the definition, "
        "medically-frail-defined and the five group rows from medically-frail-blind-or-disabled to "
        "medically-frail-serious-or-complex-condition, quote the text as printed and say the words were vacated, and "
        "medically-frail-defined says what is in force in the states that sued. Whether the vacatur reaches the "
        "states that did not sue is an open question. What the six months in "
        "six-months-without-penalty-for-plaintiff-states cover is another open question, since the order and the "
        "memorandum, the court's written reasons, differ. Whether a person is medically frail is the agency's "
        "determination."
    ),
    "mandatory-exceptions-and-short-term-hardship": (
        "This page holds the mandatory exceptions of 42 CFR 435.553 and the optional hardship exceptions for a "
        "short time of 42 CFR 435.555. The page also holds the definitions the exceptions bring in, among them "
        "inmate-of-a-public-institution-defined and public-institution-defined, and what CMS letter SHO 16-007 "
        "says about who is an inmate.\n\n"
        "A mandatory exception covers a month at a time: the State must treat a person as having met the "
        "requirement for that month, as mandatory-exception-deemed-to-have-met-the-requirement-for-the-month sets "
        "out. A person who meets one is still an applicable individual, which is not the same as being excluded. "
        "The exceptions reach a month in which a person was, for part or all of it, under 19, entitled to or "
        "enrolled for Medicare part A or enrolled for part B, described in a mandatory coverage group, or a "
        "specified excluded individual, and a month in which, at any point in the 3 months ending on its first "
        "day, they were an inmate of a public institution.\n\n"
        "The hardship exceptions apply only in a State that elects them, as "
        "state-may-elect-the-short-term-hardship-exception sets out. The preamble reads the statute as not letting "
        "an electing State make one or only some of the events the exclusive basis for the exception, in "
        "electing-state-offers-every-hardship-event, though some events need a request from the State to CMS, and "
        "the preamble says an electing State need not request the unemployment event, as "
        "high-unemployment-county-is-a-hardship-event sets out. A State must not apply them to a specified "
        "excluded individual. The events reach part or all of a month. They are care such as a stay in a hospital, "
        "a nursing facility, an intermediate care facility for individuals with intellectual disabilities or a "
        "psychiatric hospital, or services that prevent such a stay; living in a county with an emergency or "
        "disaster the President declared under the National Emergencies Act or the Stafford Act, or with an "
        "unemployment rate at or above the lesser of 8 percent or 1.5 times the national rate, as CMS determines "
        "on the State's request; and travel by the person or their dependent outside their community for an "
        "extended period, for medical care, not available there, for a serious or complex medical condition. A "
        "dependent here may be a minor child living with the person, a tax dependent of any age, or a person for "
        "whom a court appointed them guardian, as hardship-dependent-minor-child-living-with-the-individual and "
        "the two rows after it set out. For a stay or travel, the person or someone acting for them asks for the "
        "exception, and the State must say how and by when to ask, decide in a timely way, give notice of its "
        "decision and the anticipated date a granted exception ends, and allow an appeal of an adverse decision. "
        "Before asking the person for more, the State must try the reliable information available to it. For a "
        "county event, the State applies the exception without a request, as "
        "county-hardship-exception-applied-automatically sets out.\n\n"
        "Whether enrolling in part B only for coverage of immunosuppressive drugs counts for the Medicare "
        "exception is an open question. Which places are not public institutions is another open question, since "
        "the rule, its preamble and the letter name different places. Whether the letter's readings, written for "
        "the Medicaid payment exclusion, decide who is an inmate where they go beyond the rule is a third open "
        "question. What defines the publicly operated community residence that the rule leaves out of public "
        "institution is a fourth open question. The statute's event is living in a county with an emergency the "
        "President declared under the National Emergencies Act, and the rule adds that the exception exists when "
        "the emergency affects people's ability to meet the requirement in the area. The preamble reads the "
        "statute's events as describing circumstances that affect a person's ability to meet the requirement, and "
        "rests the test on CMS's authority to set standards for the States' procedures, so whether that test, as "
        "the preamble reads the statute, is within the statute's event is an open question. The rule has the "
        "State notify CMS of an exception for a national emergency and CMS review its use, and the preamble "
        "speaks of areas where CMS has approved one, so whether CMS must approve it before the State applies it "
        "is another open question. What becomes of the months a State has "
        "deemed met, if CMS finds its use of that exception did not comply, is an open question too. The rule "
        "defines a tax dependent by section 152 of the Internal Revenue Code and by a deduction for a personal "
        "exemption, and whether the clause on the deduction adds a condition while the exemption amount is zero is "
        "another open question. Whether a minor child away from home for medical care is still living with the "
        "person, for the travel hardship, is an open question as well. Until when a State may accept other "
        "information on a dependent's relationship, when documentation is reasonably available, is a last open "
        "question here, since the rule allows it before January 1, 2028 and the preamble's passage on the travel "
        "hardship says through January 31, 2027. Whether a person met an exception, and for which months, is the "
        "agency's determination."
    ),
    "work-service-programs-and-school": (
        "This page holds the ways of meeting the requirement for a month in 42 CFR 435.552(a) other than by income: "
        "work, community service or a work program for at least 80 hours, enrollment in an educational program at "
        "least half time, or a combination of those activities for a total of at least 80 hours. Meeting any one of "
        "them is enough for the month, as one-or-more-ways-meets-the-requirement-for-a-month sets out, and the "
        "preamble reads the statute as requiring a State to make all of them available, in "
        "state-must-offer-every-way-to-meet-the-requirement. The page also holds the definitions of community "
        "service, an educational program, work and a work program in § 435.552(b), with the provisions of other "
        "federal laws they bring in; when enrollment status begins, continues and ends, under (c); how school hours "
        "count when enrollment is less than half time, under (d); and how activities are added together, under (e). "
        "Section 435.552(a)(6), (a)(7) and (e)(2), on income and on how hours are determined, and how a State "
        "verifies hours are not on this page.\n\n"
        "Work has three kinds: work in exchange for money, work in exchange for goods or services, and unpaid work "
        "other than community service, as work-for-money, work-for-goods-or-services and "
        "unpaid-work-other-than-community-service set out. An educational program has four kinds, from an "
        "institution of higher education to a State-approved program of study leading to a certificate of high "
        "school equivalency. A work program has five kinds. The third, in "
        "work-program-state-employment-and-training, is a program of employment and training operated or "
        "supervised by a State or a political subdivision of a State that meets standards approved by the Governor "
        "of the State, other than a supervised job search program or job search training program, so it takes "
        "programs by what they are and not by name.\n\n"
        "A person's enrollment status, full time, half time or less than half time, is determined by the school or "
        "institution, as school-determines-enrollment-status sets out. The preamble says that, as the institution "
        "determines, 6 semester hours for an academic term could be enough to be enrolled half time, in "
        "six-semester-hours-can-be-half-time-if-the-institution-says-so. Enrollment at least half time meets the "
        "requirement for the month on its own, and States are not permitted to combine its hours with another "
        "activity, in no-combining-school-hours-when-at-least-half-time. For enrollment less than half time in a "
        "program that uses credit hours, each credit hour counts as 3 hours a week, times 4.33 weeks for the month, "
        "under less-than-half-time-credit-hour-times-3-a-week and weekly-education-hours-times-weeks-in-a-month. "
        "Those hours are added to the hours of work, community service and a work program toward the 80, under "
        "hours-added-together-for-the-total. In the preamble's example, 6 credit hours less than half time come to "
        "77.94 hours a month, in six-credit-hours-less-than-half-time-count-as-77-point-94-hours.\n\n"
        "Two sources conflict on community service. The rule defines it, in community-service-defined, as unpaid "
        "work completed voluntarily or because of a mandate by court order, with a structured program for the "
        "direct benefit of the community under the auspices of public or nonprofit organizations. The preamble "
        "reads community service completed to fulfill a court order or other mandate as countable, in "
        "court-ordered-or-other-mandated-service-counts. Whether service that another mandate requires, such as a "
        "school's, counts is an open question. Two sources also conflict on programs for veterans. The statute gives "
        "work program the meaning of section 6(o)(1) of the Food and Nutrition Act of 2008, whose fourth kind is a "
        "program of employment and training for veterans operated by the Department of Labor or the Department of "
        "Veterans Affairs and approved by the Secretary, whom the preamble names as the Secretary of Agriculture. The "
        "rule's fourth kind, in work-program-for-veterans-dol-or-va, has no such approval, and adds that any "
        "employment and training program of the Department of Labor or Veterans Affairs that serves veterans must be "
        "an approved work program. The Secretary of Agriculture's own rule on the time limit in the Supplemental "
        "Nutrition Assistance Program, 7 CFR 273.24(a)(3)(iv), says any such program shall be an approved work "
        "program, which narrows the open question of whether such a program needs that approval and does not answer "
        "it. Whether an activity counts, how many hours count and whether a person met the requirement for a month are "
        "the agency's determination, and a person's enrollment status is the school's or institution's."
    ),
    "which-months-and-when-it-starts": (
        "This page holds which months a State checks when a person applies and when they renew, under 42 CFR "
        "435.556(a) to (d); checks between renewals, under 42 CFR 435.557(d); when the requirement starts, under 42 "
        "CFR 435.559(a) to (c); and the date eligibility takes effect, under 42 CFR 435.915 as the preamble applies "
        "it. It also holds the good faith effort exemption of 42 CFR 435.560, which CMS may grant to a State, and the "
        "optional hold harmless period of CMS's letter SMD 26-006. The statute's renewals every 6 months for the adult "
        "expansion group, how far back coverage reaches for applications from 2027 under section 71112 of Public Law "
        "119-21, and what CMS's letter SMD 26-001 says about renewals in 2027 are on the page on renewals every 6 "
        "months, from 2027.\n\n"
        "An applicant shows community engagement for 1, 2 or 3 consecutive months immediately before the month they "
        "apply, as the State specifies in its State plan, in "
        "applicant-shows-one-to-three-consecutive-months-before-application. An enrollee shows it for 1 or more "
        "months, as the State plan specifies, whether or not consecutive, during a review period, in "
        "enrollee-shows-one-or-more-months-whether-or-not-consecutive. The preamble reads that clause as not "
        "permitting a State that requires more than 1 month to require them to be consecutive, or to dictate the "
        "specific month or months a person must show during the review period, in "
        "state-may-not-require-consecutive-or-specific-months.\n\n"
        "Which review period applies turns on a choice the State makes. Where it has not opted to check more often "
        "than at renewal, the period runs from the effective date of the person's most recent determination or "
        "redetermination at renewal to the date their renewal is due, in "
        "enrollee-review-period-at-renewal-without-more-frequent-checks. Where it has opted to check more often, as "
        "state-may-check-more-often-than-each-renewal allows, the period runs from the most recent demonstration of "
        "community engagement to the date the next one is due, in enrollee-review-period-with-more-frequent-checks. "
        "The preamble's example reads the most recent demonstration as the last check, in "
        "review-period-runs-between-verifications-including-renewal. "
        "How long the period at renewal runs turns on how often eligibility is renewed, and which source governs that "
        "for the adult expansion group from 2027 is an open question. Which months a State assesses when it starts a "
        "renewal before the date it is due is another open question. The preamble says a "
        "renewal is initiated when the State begins reviewing the reliable information available to it to renew a "
        "person without asking them for a renewal form or other information, in "
        "renewal-initiated-when-ex-parte-review-begins. Where the period starts after a redetermination on a change in "
        "circumstances that begins a new renewal period is another open question.\n\n"
        "For a person determined to be an applicable individual at their last determination or redetermination, the "
        "State must check all reliable information available to it, before each check between renewals, to see whether "
        "they newly qualify as a specified excluded individual, in "
        "check-for-a-new-exclusion-before-each-more-frequent-check. If they are still an applicable individual, it "
        "must try that information for all relevant months before asking them for more, in "
        "more-frequent-check-uses-all-reliable-information-before-asking. In a State that has chosen to check between "
        "renewals, for a person determined to be a specified excluded individual at their last determination or "
        "redetermination, or at a check between renewals, the agency may not reverify that status between regularly "
        "scheduled redeterminations unless it has information indicating the status has changed, in "
        "excluded-status-not-rechecked-between-renewals-without-new-information.\n\n"
        "A person who becomes an applicable individual through a redetermination on a change in circumstances has a "
        "review period that ends with the month before the month they become one, in "
        "review-period-on-becoming-applicable-after-change-in-circumstances. The preamble ends it with the month "
        "before the month they enroll in a group, or a section 1115 demonstration, subject to the requirement, and has "
        "the State determine whether they met it for the lesser of the number of months it requires and the number of "
        "months in that period, in change-review-period-counts-the-lesser-number-of-months. Whether those two months "
        "can differ, and which ends the period where they do, is an open question.\n\n"
        "Unless the State is granted an exemption under 42 CFR 435.560, the requirement is a condition of eligibility "
        "for medical assistance furnished on or after January 1, 2027, in "
        "requirement-is-a-condition-of-eligibility-from-january-1-2027, and a State may elect to implement the rules "
        "before then, in state-may-implement-before-january-1-2027. For a person enrolled as of the State's "
        "implementation date, the State must verify compliance at their first renewal initiated on or after that date, "
        "in enrollee-first-checked-at-first-renewal-initiated-on-or-after-start. The rule has eligibility made "
        "effective no later than the third month before the month of application where its conditions are met, in "
        "eligibility-effective-up-to-third-month-before-application. The statute, for applications made from the first "
        "quarter that begins after December 31, 2026, makes assistance available to a person enrolled in the adult "
        "expansion group for care and services furnished in or after the month before the month of application, and to "
        "everyone else in or after the second month before it. Its rows, under section 71112 of Public Law 119-21, "
        "are on the page on renewals every 6 months, from 2027. Which governs is an open question, since the two "
        "conflict. CMS's informational bulletin of November 18, 2026 says states must implement the statute's "
        "change, and that CMS intends to propose changes to § 435.915 to align it with the statute. The bulletin is "
        "guidance and amends neither text, so it narrows that question and does not settle it.\n\n"
        "The same bulletin says the statute requires a showing of community engagement only at application and "
        "between one determination or redetermination and the next regularly scheduled one, or between more "
        "frequent verifications where a State elects them, and that CMS does not read the requirement as "
        "applying when a State determines whether a person is eligible for coverage in the months of retroactive "
        "eligibility, in community-engagement-not-assessed-for-retroactive-months, on the page on renewals every 6 "
        "months, from 2027. The months an applicant shows at application, in "
        "applicant-shows-one-to-three-consecutive-months-before-application, can be the same calendar months; the "
        "bulletin has that showing made as a condition of eligibility at application, and not of coverage in those "
        "months. It also says retroactive eligibility would be prohibited for any month in which an "
        "applicant filed an application but was found ineligible for any reason, noncompliance with community "
        "engagement included, in no-retroactive-coverage-for-a-month-of-a-denied-application. Whether an applicant "
        "found ineligible for failing to show community engagement has coverage for the months before the month of "
        "application is another open question. Whether a person was eligible in an earlier month, and whether they "
        "met the requirement, are the agency's determination.\n\n"
        "The good faith effort exemption is a grant by CMS to a State, not a status of a person. CMS temporarily may "
        "exempt a State from the requirement to implement §§ 435.550 through 435.559 and 435.561 through 435.563 if "
        "both of the following hold: the State submits a request that includes information on all of the criteria in § "
        "435.560(b), and CMS determines, based on the information submitted, that the State is demonstrating a good "
        "faith effort, in cms-may-temporarily-exempt-a-state-showing-good-faith-effort. The criteria CMS will consider "
        "are the State's actions toward implementing the requirement, significant barriers or challenges, its detailed "
        "plan and timeline and milestones, and exigent circumstances beyond the agency's control. CMS will approve an "
        "initial exemption for a period not to exceed 6 months, in "
        "initial-good-faith-effort-exemption-at-most-6-months. It may grant one or more extensions if the State "
        "continues to demonstrate a good faith effort, and may terminate an exemption early if it determines the State "
        "has failed to comply with the reporting requirements or to make a continued good faith effort. An exemption "
        "shall expire no later than December 31, 2028, and may not be renewed beyond that date, in "
        "good-faith-effort-exemption-expires-by-december-31-2028. From what date the requirement is a condition of "
        "eligibility when a State's exemption expires or CMS ends it early, and at which renewal an enrollee is then "
        "first checked, is an open question. A State's request decides nothing.\n\n"
        "CMS's letter SMD 26-006 offers all states an optional hold harmless period through June 30, 2027, during "
        "which states that elect the option may suspend denials of eligibility and disenrollments when applicable "
        "individuals do not demonstrate compliance with community engagement, in "
        "cms-offers-optional-hold-harmless-period-through-june-30-2027. A state may implement it for a shorter "
        "duration. It is a separate mechanism from the good faith effort exemption: a state requests the period in its "
        "mitigation plan, and CMS approves its use as part of that plan, in "
        "hold-harmless-requested-in-mitigation-plan-and-approved-by-cms. A state that has not chosen the period, or "
        "whose use of it CMS has not approved, uses no hold harmless period under the letter, and there 42 CFR "
        "435.558(d)(2) and § 435.559(a) stand as printed. A state may not use the period unless it assesses whether "
        "individuals meet the requirement, including through deemed compliance, or are excluded from it, for "
        "all relevant applications received or renewals initiated during the period, in "
        "hold-harmless-state-must-still-assess-every-application-and-renewal. The period does not apply to denials and "
        "disenrollments based on eligibility criteria other than community engagement, such as age or household "
        "income, in hold-harmless-never-covers-other-eligibility-denials. For applications submitted and renewals "
        "initiated after the period ends in the state, the state must deny or terminate eligibility when an applicable "
        "individual is determined ineligible because they have not met the requirement, and must first comply with all "
        "applicable regulatory requirements, the noncompliance procedures of 42 CFR 435.558 among them, in "
        "after-hold-harmless-ends-state-must-deny-or-terminate.\n\n"
        "Two sources conflict on the period. The rule, at 42 CFR 435.558(d)(2), has the State deny the application of, "
        "or disenroll, a person determined ineligible after making no satisfactory showing, and § 435.559(a) makes "
        "community engagement a condition of eligibility from January 1, 2027 unless the State is granted an exemption "
        "under § 435.560. The letter says a state that elects the period may suspend those denials and disenrollments. "
        "Which governs during a state's period is an open question, since the two conflict. Whether a state using the "
        "period sends the notice of noncompliance and gives its 30 days is another open question. How long a person "
        "whose denial or disenrollment was suspended stays enrolled is another open question. Which date places an "
        "application in or after the period, the date it is received, submitted or filed, is an open question too. "
        "When a state using the period may enroll an applicant who has not shown compliance while the notice of "
        "noncompliance runs is another open question. Whether a check between renewals that a state starts during the "
        "period falls under it is another open question. What a notice says to a person whose denial or disenrollment "
        "is suspended is another open question. When a state's period begins, if CMS approves it after January 1, "
        "2027, is another open question. Whether a state that elects the period must suspend every denial and "
        "disenrollment it covers is another open question. Whether CMS publishes which states elected the period, and "
        "where a person learns their state's choice, is a last open question here. Whether a State is granted an "
        "exemption, or approved to use the period, and for how long, is CMS's determination. Which months count, "
        "whether the requirement applies to a person and whether they met it are the agency's determination."
    ),
    "renewals-every-6-months": (
        "This page holds renewals every 6 months for the adult expansion group under the Social Security Act (SSA), "
        "at SSA 1902(e)(14)(L), which section 71107(a) of Public Law 119-21 adds, and the preamble's reminder that "
        "most of the people required to "
        "demonstrate community engagement are also subject to them; how far back coverage reaches for applications "
        "from 2027, under section 71112 of the same law, and what CMS's informational bulletin of November 18, 2026 "
        "says of those months, community engagement in them included; and what CMS's letter SMD 26-001, and CMS's "
        "companion deck to it, say about renewals in 2027.\n\n"
        "SSA 1902(e)(14)(L)(i), subject to the exemption in its clause (ii), has a State make a redetermination of "
        "eligibility once every 6 months, for redeterminations scheduled on or after the first day of the first "
        "quarter that begins after December 31, 2026, in "
        "six-month-redeterminations-scheduled-from-first-quarter-after-2026. "
        "It names two groups: individuals enrolled under SSA 1902(a)(10)(A)(i)(VIII), in "
        "six-month-redeterminations-for-adult-group-enrollees, and individuals described in SSA "
        "1902(a)(10)(A)(i)(VIII) who are otherwise enrolled under a waiver of the State plan that provides coverage "
        "equivalent to minimum essential coverage (MEC) to all individuals it describes, in "
        "six-month-redeterminations-for-adult-group-under-whole-group-waiver. For this clause a State is 1 of the 50 "
        "States or the District of Columbia, in six-month-redeterminations-apply-in-the-50-states-and-dc. The "
        "exemption in clause (ii), for certain American Indians and Alaska Natives, is "
        "six-month-renewals-do-not-apply-to-exempt-american-indians-and-alaska-natives, on the page on notices of "
        "noncompliance and fair hearings. The preamble reminds States that from January 1, 2027 most of the population "
        "required to demonstrate community engagement is also subject to the new 6-month renewal requirement, in "
        "most-subject-to-community-engagement-also-renewed-every-6-months. 42 CFR 435.916(a)(1), as the interim final "
        "rule reprints it, says the eligibility of Medicaid beneficiaries whose financial eligibility is determined "
        "using MAGI-based income, that is, income based on modified adjusted gross income (MAGI), must be renewed "
        "once every 12 months, and no more frequently than once every 12 months, except as its paragraph (d) "
        "provides. Which governs for the adult expansion group from 2027 is an open question, since the two conflict. "
        "Whichever governs, a renewal form or notice from the agency is answered by the date printed on it, and the "
        "agency is the one to ask.\n\n"
        "The rule has eligibility made effective no later than the third month before the month of application where "
        "its conditions are met, in eligibility-effective-up-to-third-month-before-application, on the page on which "
        "months are checked. The statute, for eligibility based on an "
        "application made on or after the first day of the first quarter that begins after December 31, 2026, in "
        "section-71112-applies-to-applications-from-first-quarter-after-2026, makes assistance available to a person "
        "determined eligible and enrolled under SSA 1902(a)(10)(A)(i)(VIII) for care and services furnished in or "
        "after the month before the month of application, in "
        "adult-group-retroactive-coverage-from-month-before-application, "
        "and to everyone else determined eligible in or after the second month before it, in "
        "others-retroactive-coverage-from-second-month-before-application, in each case if the person was, or upon "
        "application would have been, eligible when the care and services were furnished. Section 71112 makes the same "
        "change to the definition of medical assistance, in "
        "medical-assistance-defined-with-shortened-retroactive-months. Which governs, the rule or the statute, is an "
        "open question, since the two conflict.\n\n"
        "CMS's informational bulletin of November 18, 2026 says states must implement the statute's change, and that "
        "CMS intends to propose changes to 42 CFR 435.915 to align it with the statute. It says that if a final rule "
        "is not effective before January 1, 2027, CMS anticipates it would not take enforcement action against a "
        "state that applied the implementing policies discussed in the bulletin's deck, in "
        "states-must-apply-shortened-retroactive-months-before-section-435-915-changes. The bulletin is guidance and "
        "amends neither text, so it narrows the question of which governs and does not settle it. It has a State use "
        "a person's eligibility status and group in the month of application to decide whether 1 or 2 months of "
        "retroactive eligibility apply, in one-or-two-retroactive-months-set-by-status-in-month-of-application. It "
        "reads enrolled, in SSA 1902(a)(34)(A), which gives the month before, as granted an eligibility period for "
        "coverage going forward based on eligibility in the month of application, in "
        "enrolled-in-adult-group-means-granted-a-prospective-eligibility-period. It reads the second month before, in "
        "SSA 1902(a)(34)(B), as reaching a person for whom retroactive eligibility applies but who is not eligible "
        "for coverage going forward based on their eligibility in the month of application, in "
        "two-retroactive-months-for-applicants-not-eligible-prospectively, and a population eligible only under a "
        "section 1115 demonstration's expenditure authority, unless the demonstration expressly makes it not "
        "applicable, in section-1115-only-populations-get-two-retroactive-months, which narrows the open question of "
        "whether a person described in SSA 1902(a)(10)(A)(i)(VIII) who is enrolled under a section 1115 demonstration "
        "is covered from the month before or from the second month before, and does not answer it. A State that waives "
        "retroactive eligibility through a section 1115 demonstration is not newly required to begin providing it, in "
        "demonstration-waiving-retroactive-coverage-need-not-start-it. Whether 1 month or 2, medical assistance is "
        "available for care and services furnished in those months only if the person was, or upon application "
        "would have been, eligible when they were furnished.\n\n"
        "The bulletin also says CMS does not read the requirement as applying when a State determines whether a "
        "person is eligible for coverage in the months of retroactive eligibility, since the statute requires a "
        "showing of community engagement only at application and between one determination or redetermination and "
        "the next regularly scheduled one, or between more frequent verifications where a State elects them, in "
        "community-engagement-not-assessed-for-retroactive-months. The months an applicant shows at application, in "
        "applicant-shows-one-to-three-consecutive-months-before-application, on the page on which months are "
        "checked, can be the same calendar months; the bulletin has that showing made as a condition of "
        "eligibility at application, and not of coverage in those months. It says retroactive eligibility would "
        "be prohibited for any month in which an applicant filed an application but was found ineligible for any "
        "reason, noncompliance with community engagement included, in "
        "no-retroactive-coverage-for-a-month-of-a-denied-application. Whether an applicant found ineligible for "
        "failing to show community engagement has coverage for the months before the month of application is "
        "another open question. Whether a person was eligible in an earlier month, and whether they met the "
        "requirement, are the agency's determination.\n\n"
        "CMS's letter SMD 26-001 says the two groups, whose financial eligibility is determined using MAGI "
        "methodologies, are almost all individuals enrolled under the state plan in the adult group, in "
        "six-month-renewals-for-almost-all-in-state-plan-adult-group, and almost all "
        "individuals described in SSA 1902(a)(10)(A)(i)(VIII) who are enrolled under a waiver of the state plan that "
        "provides coverage equivalent to MEC to all of them, generally persons enrolled only through a section 1115 "
        "demonstration that provides MEC to the entire adult group population, in "
        "six-month-renewals-under-demonstration-covering-whole-adult-group. The letter calls the two together the "
        "adult expansion group. It says 6-month renewals do not apply in a state that has not elected to cover all "
        "individuals described in SSA 1902(a)(10)(A)(i)(VIII) through the state plan or a section 1115 demonstration "
        "that provides them with MEC, and that in a state that does not cover the group under its state plan and "
        "covers persons described in it only through a partial expansion under a section 1115 demonstration, those "
        "persons would not be subject to 6-month renewals, in "
        "no-six-month-renewals-where-adult-group-not-wholly-covered. States must "
        "continue renewals once every 12 months for the exempt American Indians and Alaska Natives and for other "
        "MAGI-based groups, and at least once every 12 months for non-MAGI groups, in "
        "other-groups-keep-renewals-every-12-months. Except for those exempt, 6-month renewals begin with renewals "
        "scheduled on or after January 1, 2027, in "
        "six-month-renewals-begin-with-renewals-scheduled-from-january-1-2027, "
        "and they reach everyone enrolled in the adult expansion group, whether or not they are subject to community "
        "engagement, in six-month-renewals-whether-or-not-subject-to-community-engagement. CMS's letter SMD 26-006 "
        "says its hold harmless period applies only to the requirement at section 1902(xx)(1) of the Act and 42 CFR "
        "435.559 to condition initial or continued eligibility on demonstration of community engagement, in "
        "hold-harmless-applies-only-to-conditioning-eligibility, and the good faith effort exemption reaches the "
        "requirements of subsection (xx) of SSA 1902 and, in the interim final rule's words, 42 CFR 435.550 through "
        "435.559 and 435.561 through 435.563, in cms-may-temporarily-exempt-a-state-showing-good-faith-effort, both "
        "on the page on which months are checked; neither names SSA 1902(e)(14)(L).\n\n"
        "The letter says 6-month renewals do not change the steps a State must take to complete a renewal, in "
        "renewal-steps-unchanged-by-six-month-renewals. A State begins by trying to renew eligibility from available, "
        "reliable information without contacting the person, an ex parte renewal; when it cannot, it sends a "
        "prepopulated renewal form, asks for the information it needs, and gives at least 30 days to return the form "
        "and that information, in renewal-begins-ex-parte-then-form-with-30-days-to-return. CMS reminds states that "
        "they generally must complete a renewal by the end of the person's eligibility period, in "
        "renewal-completed-by-end-of-eligibility-period.\n\n"
        "For a person who applies and whose effective date of coverage in the adult expansion group is on or after "
        "January 1, 2027, the letter has the state provide a 6-month eligibility period that starts on that date, "
        "which the state plan sets as the date of application or the first day of the month of application, and "
        "does not count any months of retroactive coverage before that date as part of the 6-month eligibility "
        "period, in applicants-from-2027-get-6-month-eligibility-period-from-effective-date. For people already "
        "enrolled in a 12-month eligibility period in the adult expansion group on January 1, 2027, whose annual "
        "renewals have already been scheduled to occur in 2027, it gives a State two paths, "
        "reschedule-2027-renewals-to-six-months and keep-scheduled-2027-renewals, on the page on notices of "
        "noncompliance and fair hearings. Under both, CMS reads \"scheduled\" as the date the state initiates the "
        "renewal, in scheduled-means-when-the-state-initiates-the-renewal. That reading sits beside the preamble's "
        "reading of when a renewal is initiated, in renewal-initiated-when-ex-parte-review-begins, and the letter "
        "does not say a renewal is initiated when the ex parte check begins. For a person in the adult expansion "
        "group whose renewal is initiated before January 1, 2027 and completed on or after it, the letter's page 4 "
        "says persons determined or redetermined eligible in either group on or after January 1, 2027 will have "
        "their eligibility renewed every 6 months, which reaches them, while its reading of \"scheduled\" keys on the "
        "date renewals for the cohort are initiated rather than the date a person's renewal is completed, which "
        "leaves them out. Whether their new eligibility period is 6 months or 12 is an open question, since the two "
        "passages conflict.\n\n"
        "In the letter's Example 2, on the first path, a person whose eligibility period is May 1, 2026, to April 30, "
        "2027 has their renewal initiated on January 4, 2027; if they continue to be eligible for the adult expansion "
        "group and meet all factors of eligibility, the state grants a 6-month eligibility period based on the date "
        "their eligibility is renewed, in first-path-6-month-period-granted-from-date-eligibility-is-renewed. On what "
        "date that new period begins, for a person whose 12-month period began more than 6 months before January 1, "
        "2027, is an open question. CMS's companion deck to the letter works Example 2 for one case: a renewal "
        "initiated on January 1, 2027 and completed in February, with the person found eligible, gives a new 6-month "
        "period from March 1, 2027 through August 31, 2027, in "
        "first-path-example-renewal-completed-in-february-new-period-from-march-1. The deck states no rule for a "
        "renewal completed in another month, so the question stays open. In Example 5, on the second path, a "
        "person whose eligibility period is August 1, "
        "2026, through July 31, 2027 has their renewal initiated on May 3, 2027, as already planned; the state "
        "determines they continue to be eligible for the adult expansion group and meet the community engagement "
        "requirements, and schedules the next renewal for January 31, 2028, which the letter says is 6 months after "
        "the new eligibility period begins on August 1, 2027, in "
        "second-path-next-renewal-scheduled-6-months-after-new-period-begins.\n\n"
        "Members of one household may have different eligibility periods, and a state may neither shorten nor extend "
        "a person's period to align renewal dates across the household in a manner inconsistent with section "
        "1902(e)(14)(L) of the Act, 42 CFR 435.916(a) (2023), and a state's election under section 1902(e)(8) of the "
        "Act and 42 CFR 435.916(b) (2023), in household-members-keep-individual-eligibility-periods-at-renewal. At "
        "renewal a state must consider all bases of eligibility before finding a person ineligible, account for the "
        "factors of any group the person may be eligible for, including compliance with or exception from community "
        "engagement requirements if applicable, and apply the new group's eligibility period, in "
        "all-bases-considered-at-renewal-and-new-group-period-applies. A state must notify a person found eligible "
        "for a different group of the decision, and when it moves them from a group with a 12-month eligibility "
        "period to one with a 6-month period it must also give at least 10 days' advance notice with fair hearing "
        "rights, since CMS considers the move a reduction in eligibility and so an action under 42 CFR 431.201, in "
        "move-from-12-month-to-6-month-group-needs-advance-notice. In the letter's Example 6, a person in the group "
        "for pregnant women whose 12-month extended postpartum coverage ends May 31, 2027 is found eligible for the "
        "adult expansion group at a renewal initiated March 1, 2027, after the state evaluates all factors of "
        "eligibility, including compliance with or exception from community engagement requirements as applicable; "
        "the state gives at least 10 days' advance notice and fair hearing rights before the change takes effect and "
        "renews their eligibility for 6 months, June 1, 2027, through November 30, 2027, in "
        "postpartum-move-to-adult-group-notice-before-effective-date-then-6-months. A state may not delay completing "
        "a Medicaid renewal because a person did not answer a question needed only to recertify eligibility for SNAP, "
        "the Supplemental Nutrition Assistance Program, also called food stamps, and a renewal form for several "
        "benefits must make clear which questions must be answered, and what "
        "information must "
        "be provided, to renew Medicaid, in medicaid-renewal-not-delayed-for-snap-only-question.\n\n"
        "The letter says states should make every effort now to keep application and renewal processing timely, in "
        "states-should-keep-applications-and-renewals-timely, and to keep fair hearing request processing timely and "
        "plan for enough capacity for more requests, in states-should-keep-fair-hearing-requests-timely. States that "
        "cover the adult group in their state plan must submit a state plan amendment through the CMS system the "
        "letter calls MACPro attesting that "
        "they will conduct redeterminations once every 6 months, and CMS is developing a MACPro reviewable unit so "
        "that states may submit it no later than March 31, 2027, to ensure compliance by January 1, 2027, in "
        "state-plan-amendment-for-six-month-renewals-by-march-31-2027. That date is one for States, not one a person "
        "meets. SSA 1902(e)(14)(L)(i) names no state plan amendment and reaches redeterminations scheduled on or "
        "after the first day of the first quarter that begins after December 31, 2026, and the letter's date is to "
        "ensure compliance by January 1, 2027, so neither makes renewals every 6 months wait for the amendment; that "
        "is the row's reading of their words. Whether a person is in the adult expansion group or exempt from "
        "renewals every 6 months, when their "
        "renewal is scheduled and how long their eligibility period runs are the agency's determination."
    ),
    "income-and-seasonal-work": (
        "This page holds the ways of meeting the Medicaid work requirements, also called community engagement, for a "
        "month by income, in 42 CFR 435.552. One is a monthly income of at least the applicable Federal minimum wage "
        "times 80 hours, under § 435.552(a)(6) and (f)(1), in monthly-income-at-least-minimum-wage-times-80-hours and "
        "monthly-income-at-least-federal-minimum-wage-times-80-hours. The other is for a seasonal worker: an average "
        "monthly income over the preceding 6 months of at least the same amount, under (a)(7) and (g)(1), in "
        "seasonal-worker-average-monthly-income-at-least-minimum-wage-times-80-hours and "
        "seasonal-worker-average-income-at-least-federal-minimum-wage-times-80-hours. The page also holds how the "
        "agency determines the monthly income and the average, under (f)(2) and (g)(2), with the budget periods and "
        "the reasonably predictable changes of 42 CFR 435.603(h)(1) to (h)(3); counting a monthly income below the "
        "threshold as hours of work, under § 435.552(e)(2); and how the preamble reads them. The other ways of "
        "meeting the requirement for a month, and how activities are added together, are on the page on work, "
        "community service, work programs and school.\n\n"
        "The rate is $7.25 an hour, in federal-minimum-wage-7-25-an-hour. The preamble reads the applicable minimum "
        "wage as the Federal minimum wage in effect when a State applies the threshold, in "
        "applicable-minimum-wage-is-federal-rate-in-effect-when-applied. It says States may not use a tipped wage or "
        "a State minimum wage in its place, and that the lower wage for workers under 20 in their first 90 days of "
        "employment is not used, in no-tipped-wage-for-the-income-threshold, "
        "no-state-minimum-wage-for-the-income-threshold and no-youth-introductory-wage-for-the-income-threshold. The "
        "preamble gives the threshold in 2026 as $7.25 times 80 hours, $580, its own arithmetic from the rate, which "
        "changes when the rate does.\n\n"
        "A seasonal worker is a worker who performs labor or services on a seasonal basis as defined by the Secretary "
        "of Labor, including workers covered by 29 CFR 500.20(s)(1) and retail workers employed exclusively during "
        "holiday seasons, in seasonal-worker-defined. What § 500.20(s)(1) says of labor performed on a seasonal basis "
        "is in seasonal-basis-defined. Neither sets a number of months. Whether a worker outside agriculture and "
        "holiday retail whose work comes only at certain seasons is a seasonal worker is an open question.\n\n"
        "The agency determines the monthly income, and a seasonal worker's average monthly income, from the "
        "individual's MAGI-based income, for their MAGI-based household, as defined at 42 CFR 435.603, applied to a "
        "month in the review period, in monthly-income-determined-from-magi-based-household-income and "
        "seasonal-average-income-determined-from-magi-based-household-income. The review period is the period the "
        "months a State requires must fall in. The preamble says monthly income is the same as the household income "
        "used for financial eligibility for Medicaid, in "
        "monthly-income-means-household-income-used-for-medicaid-eligibility, and that CMS considered counting only "
        "earned income and did not, in monthly-income-not-only-earned-income. Household income under MAGI, meaning "
        "what § 435.603(b), (d), (e) and (f) and the sections of the Internal Revenue Code they bring in say of whose "
        "income counts and what counts as income, is on the page on household income: whose income counts, and what "
        "counts as income. That page gives § 435.603(d)(1)'s general rule in "
        "household-income-is-sum-of-magi-based-income-of-household-members. The rows here that name MAGI-based "
        "income or the MAGI-based household take those words "
        "from § 435.603 and do not say what they hold; the rows on that page do. The rows here on the preamble's "
        "reading of household income give the general rule, and § 435.603(d)(1) itself begins \"Except as provided in "
        "paragraphs (d)(2) through (d)(4) of this section\", so some household members' income is left out, and some "
        "income may be added or an amount subtracted, which these rows do not say and the rows on that page do.\n\n"
        "Which income is used for a month turns on choices the State makes under § 435.603(h). Financial eligibility "
        "for an applicant, and for others not receiving Medicaid benefits when eligibility is determined, must be "
        "based on current monthly household income and family size, in "
        "applicants-budget-period-current-monthly-household-income. For a current beneficiary, a State may elect in "
        "its State plan current monthly household income or projected annual household income for the remainder of "
        "the current calendar year, in "
        "current-beneficiaries-budget-period-current-monthly-or-projected-annual. The preamble applies current "
        "monthly household income to each month of the review period the State evaluates, in "
        "monthly-income-taken-for-each-month-of-the-review-period. Which income is used for a month assessed, in a "
        "State that bases a current beneficiary's eligibility on projected annual household income, is an open "
        "question. A State may adopt a reasonable method to include a prorated portion of reasonably predictable "
        "future income, in budget-period-may-include-reasonably-predictable-future-income. In a State with such a "
        "methodology for seasonal workers, the preamble says the prorated total will effectively be the monthly "
        "income used, in prorated-income-is-the-monthly-income-for-seasonal-workers-where-elected. In a State "
        "without one, it says the State uses the average income over the 6 months preceding the month of the review "
        "period it is assessing, in seasonal-average-is-the-6-months-before-the-month-assessed, and at renewal takes "
        "that average for each month assessed, in seasonal-average-at-renewal-taken-for-each-month-assessed. Which "
        "income is a seasonal worker's for a month assessed in a State with such a methodology, where the prorated "
        "income of that month and the average of the prorated incomes of the 6 months before it differ, or where the "
        "methodology does not reach their income, is an open question.\n\n"
        "Under § 435.552(e)(2), the hours for work, community service and a work program are determined separately, "
        "from the time spent on each activity in the month, in work-service-and-program-hours-determined-separately. "
        "Where the monthly income is below the minimum wage times 80 hours and the agency does not have "
        "documentation of the number of hours worked, the agency may calculate the hours for work from the monthly "
        "income, using a reasonable method to allocate work hours between members of the household, in "
        "income-below-threshold-may-be-counted-as-work-hours. If it does, it divides the monthly income by the "
        "Federal minimum wage, in income-as-work-hours-is-income-divided-by-federal-minimum-wage. In the preamble's "
        "example, $380 a month is credited as 52 hours of work, and the person would need 28 more hours of community "
        "engagement activities, in income-credited-as-work-hours-combined-with-other-activities. Whether those hours "
        "are rounded, and how, is an open question. The preamble says the option must only be used when the monthly "
        "income is below that amount and the State does not have information regarding the number of hours worked, "
        "in income-as-hours-only-below-threshold-without-information-on-hours. § 435.552(e)(2) says documentation "
        "where the preamble says information, and whether a State may calculate hours from income when it has "
        "information on the hours worked but no documentation of them is another open question. Whether a person's "
        "monthly income or average monthly income meets the threshold, whether a person is a seasonal worker, "
        "and how many hours of work a person is credited from income are the agency's "
        "determination."
    ),
    "household-income": (
        "This page holds household income under 42 CFR 435.603. That means who is in a person's household, whose "
        "income household income sums and whose it leaves out, what counts as income and what is left out of it, and "
        "who must file a tax return. It also holds the sections of the Internal Revenue Code that § 435.603 brings in. "
        "42 CFR 435.552(f)(2) and (g)(2) bring § 435.603 into the Medicaid work requirements, also called community "
        "engagement. Under them, the agency determines the monthly income, and a seasonal worker's average monthly "
        "income, from the individual's MAGI-based income, for their MAGI-based household, as defined at 42 CFR "
        "435.603. The income is applied to a month in the review period, in "
        "monthly-income-determined-from-magi-based-household-income and "
        "seasonal-average-income-determined-from-magi-based-household-income. Those rows are on the page on monthly "
        "income, income counted as work hours, and seasonal workers. So are the ways of meeting the requirement for a "
        "month by income, the preamble's reading of household income and the budget periods of § 435.603(h).\n\n"
        "Under § 435.603(b), child and parent mean a natural or biological, adopted or step child or parent, and "
        "sibling means a natural or biological, adopted, half or step sibling. Tax dependent has the meaning in 42 CFR "
        "435.4. These are in magi-child-defined, magi-parent-defined, magi-sibling-defined and "
        "magi-tax-dependent-has-meaning-in-435-4. Family size is the number of persons counted as members of an "
        "individual's household. A pregnant woman's own family size counts her plus the number of children she is "
        "expected to deliver. The State chooses whether, in the family size of others in her household, she counts as "
        "1 or 2 persons or as herself plus the number of children she is expected to deliver, in "
        "magi-family-size-defined. Household income is the sum of the MAGI-based income of every individual included "
        "in the individual's household, except as § 435.603(d)(2) to (d)(4) provide, in "
        "household-income-is-sum-of-magi-based-income-of-household-members. § 435.603(d)(2)(i) is on an individual "
        "included in the household of their natural, adopted or step parent who is not expected to be required to file "
        "a tax return under section 6012(a)(1) of the Internal Revenue Code. The test is for the taxable year in which "
        "eligibility for Medicaid is being determined, and such an individual's MAGI-based income is not included in "
        "household income, whether or not they file a tax return, in "
        "child-income-not-in-household-income-when-not-required-to-file. The paragraph names no age. The same test "
        "leaves the MAGI-based income of a tax dependent other than a spouse or child, described in § "
        "435.603(f)(2)(i), out of the household income of the taxpayer, in "
        "tax-dependent-income-not-in-taxpayer-household-income-when-not-required-to-file. At State option, household "
        "income may also include actually available cash support, exceeding nominal amounts, provided by the person "
        "claiming such a tax dependent, in cash-support-from-claiming-taxpayer-in-household-income-at-state-option. "
        "What amount is nominal is an open question. Under § 435.603(d)(4), a State must subtract an amount equivalent "
        "to 5 percentage points of the Federal poverty level for the applicable family size, in "
        "five-percentage-points-of-fpl-subtracted-for-highest-income-standard-group. It does so only to determine "
        "eligibility under the eligibility group with the highest income standard using MAGI-based methodologies, and "
        "not to determine eligibility for a particular eligibility group. Whether the subtraction applies to the "
        "monthly income tested for community engagement is an open question.\n\n"
        "MAGI-based income is income calculated using the same financial methodologies used to determine modified "
        "adjusted gross income as defined in section 36B(d)(2)(B) of the Internal Revenue Code, with the exceptions § "
        "435.603(e) makes, in magi-based-income-calculated-by-36b-modified-adjusted-gross-income-methods. An amount "
        "received as a lump sum is counted as income only in the month received, in "
        "lump-sum-counted-as-income-only-in-month-received. What a lump sum is, and what a reservation and near mean "
        "in § 435.603(e)(3)(iv)(A), is an open question. Scholarships, awards or fellowship grants used for education "
        "purposes and not for living expenses are excluded from income, in "
        "education-scholarships-awards-and-fellowships-excluded-from-income, and how one used partly for each is "
        "counted is another open question. Two sources conflict here, and the sources are also silent. § 435.603(e) "
        "counts income by the methodologies of modified adjusted gross income, and its exceptions do not name parent "
        "mentor compensation, while SSA 1902(e)(14)(J) disregards a nominal amount of parent mentor compensation. § "
        "435.603(e)(1) counts an amount received as a lump sum only in the month received. Against that, SSA "
        "1902(e)(14)(K)(i)(II) to (IV) have a State count qualified lottery winnings and qualified lump sum income "
        "from gambling, at or above an amount (K) sets, in equal monthly installments over a period of months. (J) and "
        "(K) speak of determining income eligibility, and no stored source says whether that reaches the income tested "
        "under § 435.552(f)(2) and (g)(2). Which governs the MAGI-based income tested for community engagement is an "
        "open question, and this page picks no side.\n\n"
        "Under § 435.603(e)(3), headed American Indian/Alaska Native exceptions, the 8 rows in the group on those "
        "exceptions each leave a kind of distribution, payment or assistance out of income. They run from "
        "distributions from Alaska Native Corporations and Settlement Trusts, in "
        "alaska-native-corporation-and-settlement-trust-distributions-excluded, to student financial assistance "
        "provided under the Bureau of Indian Affairs education programs, in "
        "bureau-of-indian-affairs-student-financial-assistance-excluded. Whether these exceptions leave income out for "
        "anyone who receives it, or only for American Indians and Alaska Natives, is an open question, and no row "
        "picks an answer. The preamble of the 2012 final rule that wrote (e)(3) calls its items types of income "
        "received by American Indians and Alaska Natives. It does not say whether they are excluded for a person who "
        "receives them and is not one, so it narrows the question and does not answer it. Which conditions property "
        "must meet for distributions from it to be excluded under § 435.603(e)(3)(ii) is another open question.\n\n"
        "Who is in a person's household is set by § 435.603(f). § 435.603(f)(1) is on an individual who expects to "
        "file a tax return for the taxable year in which an initial determination or renewal of eligibility is being "
        "made. It applies where that individual also does not expect to be claimed as a tax dependent by another "
        "taxpayer. For that individual, the household is the taxpayer and, subject to § 435.603(f)(5), all persons "
        "they expect to claim as a tax dependent, in household-of-taxpayer-not-claimed-as-tax-dependent. For an "
        "individual who expects to be claimed as a tax dependent by another taxpayer, it is the household of the "
        "taxpayer claiming them, in household-of-individual-claimed-as-tax-dependent-is-claiming-taxpayers, except in "
        "three cases. The first is an individual other than a spouse or child, in "
        "tax-dependent-other-than-spouse-or-child-household-under-nonfiler-rules. The second is an individual under "
        "the age the State specifies who expects to be claimed by one parent and is living with both parents, whose "
        "parents do not expect to file a joint tax return, in "
        "child-claimed-by-one-parent-of-parents-not-filing-jointly-household-under-nonfiler-rules. The third is an "
        "individual under that age who expects to be claimed by a parent who is not the custodial parent, in "
        "child-claimed-by-non-custodial-parent-household-under-nonfiler-rules. A court order or binding separation, "
        "divorce or custody agreement establishing physical custody controls, in "
        "custody-order-or-binding-agreement-establishing-physical-custody-controls. Where there is none, or custody is "
        "shared, the custodial parent is the parent with whom the child spends most nights, in "
        "custodial-parent-is-parent-with-whom-child-spends-most-nights.\n\n"
        "§ 435.603(f)(3) sets the household in those cases, and for individuals who do not expect to file a Federal "
        "tax return and do not expect to be claimed as a tax dependent, in "
        "household-of-nonfiler-is-individual-and-relatives-living-with-them. The household is the individual and, if "
        "living with them, their spouse, in nonfiler-household-includes-spouse-living-with-individual, and their "
        "children under the age the State specifies, in nonfiler-household-includes-children-under-specified-age. For "
        "an individual under that age, it also includes their parents and siblings under that age, if living with "
        "them, in nonfiler-under-specified-age-household-includes-parents-and-siblings. The preamble of the 2012 final "
        "rule that wrote § 435.603(f)(3)(iii) reads the age as limiting the siblings, with the parents in the "
        "household (an inference), in "
        "full-time-students-19-or-20-may-share-household-with-parents-and-siblings-under-19. The State "
        "elects the age in its State plan, from the two that "
        "household-rules-age-is-19-or-21-for-full-time-students-as-state-elects sets out. A married couple living "
        "together are each in the other spouse's household, in "
        "married-couple-living-together-each-in-other-spouses-household. That holds whether or not they expect to file "
        "a joint tax return and whether or not one expects to be claimed as a tax dependent by the other. Whether a "
        "spouse on a joint tax return who does not live with the individual is in the individual's household under § "
        "435.603(f)(1) is an open question. § 435.603(f)(5) covers a taxpayer who files and is not claimed and who, "
        "consistent with the procedures the State adopts, cannot reasonably establish that another individual is their "
        "tax dependent for the tax year in which Medicaid is sought. Whether that individual is in the taxpayer's "
        "household is then set by the rules for individuals who neither file nor are claimed, in "
        "taxpayer-unable-to-establish-tax-dependent-household-under-nonfiler-rules. § 435.603(f) leaves some of its "
        "words undefined, such as living with, married, spouse and most nights, and what they mean is an open "
        "question. Whether a person is someone's tax dependent under 42 CFR 435.4 while the personal exemption amount "
        "is zero is another open question. For a month assessed that falls in an earlier taxable year than the "
        "determination, which taxable year § 435.603(d)(2) and (f) use is another open question.\n\n"
        "What counts as income comes from the Internal Revenue Code. Modified adjusted gross income is adjusted gross "
        "income increased by three amounts, in "
        "modified-adjusted-gross-income-is-adjusted-gross-income-increased-by-three-amounts. The first is any amount "
        "excluded from gross income under section 911. The second is any amount of interest received or accrued by the "
        "taxpayer during the taxable year which is exempt from tax. The third is the portion of the taxpayer's social "
        "security benefits not included in gross income under section 86 for the taxable year. Gross income means, "
        "except as otherwise provided, all income from whatever source derived, including but not limited to "
        "compensation for services, gross income derived from business, interest, rents, dividends, annuities and "
        "pensions, in gross-income-is-all-income-from-whatever-source-derived. The Treasury's regulation says wages, "
        "salaries, tips and bonuses, among other compensation, are income to the recipients unless excluded by law, in "
        "tips-are-income-to-the-recipient. Gross income includes unemployment compensation, meaning any amount "
        "received under a law of the United States or of a State which is in the nature of unemployment compensation, "
        "in unemployment-compensation-is-in-gross-income. A social security benefit is any amount received by the "
        "taxpayer by reason of entitlement to a monthly benefit under title II of the Social Security Act or a tier 1 "
        "railroad retirement benefit, in "
        "social-security-benefit-is-title-ii-monthly-benefit-or-tier-1-railroad-retirement-benefit. Repayments reduce "
        "it, in social-security-benefits-reduced-by-repayments-during-year. It includes the part of a benefit under a "
        "workmen's compensation act that equals the reduction that benefit causes in a social security benefit, in "
        "workers-compensation-substituted-for-reduced-social-security-benefit-counts-as-one. Checks delivered before "
        "the end of the month they are issued for are deemed received in the next month, in "
        "early-delivered-social-security-check-deemed-received-in-next-month. Gross income does not include amounts "
        "received under workmen's compensation acts as compensation for personal injuries or sickness, except amounts "
        "attributable to, and not in excess of, deductions allowed under section 213 for any prior taxable year, in "
        "workers-compensation-for-injury-or-sickness-not-in-gross-income. CMS's guidance on MAGI lists supplemental "
        "security income, Temporary Assistance to Needy Families, veterans' disability, workers' compensation, child "
        "support, federal tax credits and cash assistance as common types of income that are not taxable, in "
        "cms-lists-ssi-workers-compensation-and-child-support-as-income-excluded-from-magi. It gives them as examples "
        "of income that is not considered taxable, and therefore excluded from MAGI. So the questions on supplemental "
        "security income and on child support received are answered, and, with 26 U.S.C. 104(a)(1), so is the question "
        "on a workers' compensation benefit beyond the part treated as a social security benefit. Gross income does "
        "not include the value of property acquired by gift, bequest, devise or inheritance, but the income from such "
        "property is not excluded, in gifts-and-inheritances-not-in-gross-income-but-income-from-them-is. An amount "
        "transferred by or for an employer to, or for the benefit of, an employee is not excluded as a gift, in "
        "employer-transfers-to-employee-not-excluded-as-gifts. The Code writes these rules for a taxable year, and "
        "whether income is counted for a month assessed in the month it is earned or in the month it is received is an "
        "open question. Whether pay a person elects to put before tax into a retirement plan or a cafeteria plan is "
        "counted is another open question.\n\n"
        "Whether a household member is expected to be required to file a tax return turns on section 6012(a)(1) of the "
        "Internal Revenue Code, in the 10 rows of the group on who must file. A return must be made by every "
        "individual having for the taxable year gross income which equals or exceeds the exemption amount, in "
        "return-required-of-individual-with-gross-income-at-or-over-exemption-amount. An individual its clauses (i) to "
        "(iv) describe, whose gross income is less than the sums those clauses give, is excepted, in the rows after "
        "it. Which test and which amounts decide whether a person is required to file a tax return for a taxable year "
        "beginning in 2026 is an open question. The amounts the Internal Revenue Service publishes for each year are "
        "stored for 2026, and this page states none. Who is in a person's household, what their household income is, "
        "whether a household member is expected to be required to file a tax return, and whether the income is enough "
        "to meet the requirement are the agency's determination."
    ),
    "how-the-state-verifies": (
        "This page holds how the State verifies three things for the Medicaid work requirements, also called "
        "community engagement. The first is that an applicable individual has demonstrated community engagement. "
        "An applicable individual is an individual who is not a specified excluded individual as defined at § "
        "435.554 and who is described in paragraph (a) or paragraph (b) of § 435.551, in "
        "applicable-individual-defined. The second is that an applicable individual is deemed to have "
        "demonstrated it. A State must deem an applicable individual to have demonstrated community engagement "
        "for a month in which one of the mandatory exceptions of § 435.553 applies to them, in "
        "mandatory-exception-deemed-to-have-met-the-requirement-for-the-month. At State option, it may also do so "
        "for a month in which, for all or part of it, they experience one of the hardship events of § 435.555(d), "
        "in state-may-elect-the-short-term-hardship-exception. The third is that an individual is a specified "
        "excluded individual. An individual is a specified excluded individual if he or she meets one of the "
        "categories listed in § 435.554(c), in specified-excluded-individual-meets-one-category. Community "
        "engagement is not a condition of eligibility for specified excluded individuals, in "
        "specified-excluded-individual-not-subject-to-community-engagement.\n\n"
        "The rules are in 42 CFR 435.557(a), (b) and (c), as the correction of June 29, 2026 prints them. "
        "Paragraph (a) defines period of enrollment and reliable information available to the State. Paragraph "
        "(b) has the State check that information before asking the person, identify its data sources and "
        "document them in its verification plan. It also says when the State must seek more from the person, what "
        "it may require, what it must accept, and from whom and how. Paragraph (c) sets the order of checks at "
        "application and renewal. The page also holds the preamble's reading of those paragraphs and slides 32 to "
        "34 of CMS's overview slide deck of July 27, 2026 on the interim final rule. It also holds the preamble's "
        "estimate of how many people due for renewal will need to provide information.\n\n"
        "The agency must establish processes to use reliable information available to the State to verify these "
        "things before requesting additional information from the individual, in "
        "state-must-verify-from-reliable-information-before-asking-the-person. Reliable information available to "
        "the State means information necessary for determining eligibility to which the agency has access or "
        "should have access, in reliable-information-available-to-the-state-defined. It includes, but is not "
        "limited to, information from other State or local agencies, information in the State's eligibility "
        "system, information in the individual's case record and payroll data. It also includes information from "
        "electronic data sources the agency has determined to be effective, as documented in its verification "
        "plan. It includes information from Federal agencies and other data sources provided through the "
        "electronic service established by the Secretary. It includes claims relevant to the individual that have "
        "been adjudicated in the preceding 12 months, including those that have been paid, pended or denied. And "
        "it includes encounter data, as relevant to the individual, for the preceding 12 months. These four are "
        "in the rows after it. The agency must identify data sources that provide reliable information and "
        "document its policies and procedures for verifying compliance in its verification plan under 42 CFR "
        "435.945(j). It must request and use information from the data sources it identifies and documents. Both "
        "are in state-must-identify-data-sources-of-reliable-information and the rows after it.\n\n"
        "At application and renewal, the State may not limit the reliable information it checks to specific "
        "activities, exceptions or exclusions. It must continue to check until it verifies whether an individual "
        "who appears to be an applicable individual has demonstrated community engagement, is deemed to have "
        "demonstrated it, or is a specified excluded individual, in "
        "state-must-not-limit-reliable-information-checked-and-must-check-until-verified. At application and "
        "renewal, where the State must verify compliance or deemed compliance for the period specified at § 435.556, "
        "the agency must attempt to verify using all reliable "
        "information available to the State for all relevant months before requesting additional information from "
        "the individual, in state-must-try-all-reliable-information-for-all-relevant-months-before-asking. Only "
        "after checking all of it without successfully verifying compliance, deemed compliance or specified "
        "excluded individual status may the agency request additional information from the individual and "
        "initiate the noncompliance procedures under § 435.558, as appropriate, in "
        "state-may-ask-and-start-noncompliance-procedures-only-after-checking-all-reliable-information. An "
        "individual must not be required to provide documentation or other additional information unless "
        "information needed by the agency could not be verified using reliable information available to the "
        "State, in person-not-required-to-send-documentation-unless-reliable-information-could-not-verify. That "
        "includes when there is no reliable information available to the State or the reliable information is not "
        "reasonably compatible with the information provided by or on behalf of the individual. The agency must "
        "determine that an individual is a specified excluded individual whenever it has sufficient information "
        "to determine they qualify as such, in "
        "state-must-apply-an-exclusion-whenever-it-has-sufficient-information. It must do so regardless of "
        "whether they also demonstrate community engagement or meet the criteria for an exception.\n\n"
        "In Massachusetts v. Oz, D. Mass. 1:26-cv-12962, the court's memorandum upheld (a)(vii) and (a)(viii), on "
        "claims and encounter data for the preceding 12 months, against the States' objections. A ruling that "
        "upholds a provision changes no row. The memorandum describes them as limits for verifying medical "
        "frailty. But the definition's opening words reach every verification under §§ 435.550 through 435.563, "
        "and the rows pick no side on that description. Taylor v. Kennedy, D. Md. 1:26-cv-03705, still challenges "
        "the 12 months. The rows' Notes say where each suit stood at the docket check of December 14, 2026. Which "
        "date the 12 months count back from is an open question.\n\n"
        "When there is no reliable information available to the State, or that information is not reasonably "
        "compatible with the information provided by or on behalf of the individual, the agency must seek "
        "additional information from the individual, in "
        "state-must-seek-more-from-the-person-when-no-reliable-information-or-not-reasonably-compatible. That "
        "paragraph excepts verifying that an individual is medically frail or otherwise has special medical "
        "needs, as defined at § 435.554(c)(5), and is subject to § 435.557(g)(1). Its exception, its condition "
        "and the two circumstances it names apply to each rule of paragraph (b)(2) that follows. What makes the "
        "State's information reasonably compatible with what a person says, and whether the rule for income in § "
        "435.952(c)(1) reaches hours, is an open question. Before January 1, 2028, the agency may require "
        "documentation or accept other information as provided in § 435.952(c), in "
        "before-2028-state-may-require-documentation-or-accept-other-information. The preamble says States may do "
        "so even if documentation is reasonably available, through December 31, 2027, in "
        "through-2027-state-may-require-documentation-or-accept-other-information-even-if-reasonably-available. "
        "Whether, before 2028, the limit on documentation in § 435.952(c)(2)(ii) reaches a State that requires "
        "documentation under § 435.557(b)(2)(i) is an open question. Beginning on January 1, 2028, the agency "
        "must require documentation whenever documentation is reasonably available, in "
        "from-2028-state-must-require-documentation-whenever-reasonably-available. What makes documentation "
        "reasonably available is an open question. The preamble's examples of reasonably available documentation "
        "include paystubs, a document from a community service organization that shows the hours an individual "
        "volunteered, and transcripts or class schedules. They also include a document from the Department of "
        "Veterans Affairs showing disability status and approval notices from SNAP or TANF, in "
        "documentation-generally-reasonably-available-such-as-paystubs. The agency must accept information other "
        "than documentation when there is no reasonably available documentation, in "
        "state-must-accept-other-information-when-no-documentation-is-reasonably-available. It may not deny or "
        "terminate eligibility solely because the individual is unable to produce documentation where none exists "
        "or is reasonably available, in "
        "no-denial-solely-for-lack-of-documentation-where-none-exists-or-is-reasonably-available. Read as "
        "printed, the word none is the subject of both verbs, so those words say where none exists or none is "
        "reasonably available. That is a reading, and the row keeps the printed words. Whether a person's own "
        "statement is information other than documentation, and whether it must be made under penalty of perjury, "
        "is an open question.\n\n"
        "The rows before-2028-state-may-require-documentation-or-accept-other-information, "
        "through-2027-state-may-require-documentation-or-accept-other-information-even-if-reasonably-available "
        "and cms-deck-says-chance-to-furnish-before-denial-and-self-declaration-before-2028 give that latitude "
        "until 2028. The preamble's passage on verifying the relationship to a dependent for the travel hardship "
        "of § 435.555(d)(4) describes it as running through January 31, 2027. Until when a State may accept other "
        "information to verify a dependent's relationship for the travel hardship when documentation is "
        "reasonably available is an open question, and this page picks no side.\n\n"
        "Before terminating or denying eligibility based on reliable information available to the State, the "
        "agency must comply with §§ 435.558 and 435.952(d), in "
        "person-must-have-chance-to-furnish-information-before-denial-on-reliable-information. It must also give "
        "individuals the opportunity to furnish the information and documentation required to verify their "
        "compliance, deemed compliance or specified excluded individual status. It must accept information and "
        "documentation from the individuals and via the modalities specified at § 435.907(a), in "
        "state-must-accept-information-from-the-individuals-and-by-the-modalities-of-the-application. The "
        "preamble says the State must allow these people to submit any required information, in "
        "who-may-submit-information-and-how. They are the individual, and an adult who is in the individual's "
        "household, as defined in § 435.603(f), or family, as defined in section 36B(d)(1) of the Internal "
        "Revenue Code. They are also an authorized representative, or, if the individual is incapacitated, "
        "someone acting responsibly for the individual. They may use any of the modalities through which States "
        "must accept applications, including online, by phone, by mail, in person or via other commonly available "
        "electronic means.\n\n"
        "The preamble estimates, from State-reported renewal data from calendar year 2025, that approximately 56% "
        "of the approximately 20 million applicable individuals due for renewal will have their compliance with, "
        "or exception or exclusion from, the requirement verified ex parte, in "
        "burden-estimate-56-percent-due-for-renewal-verified-ex-parte-and-8-8-million-provide-information. It "
        "estimates that the remaining 44%, or 8.8 million beneficiaries, will need to provide information to the "
        "State. The estimate is for applicable individuals due for renewal, not for applicants. It is a count "
        "across States, not a statement about any one person.\n\n"
        "The rest of § 435.557 is on other pages. Paragraph (d), on checks between renewals, is on the page on "
        "which months are checked, starting at state-may-check-more-often-than-each-renewal. Paragraph (f), on "
        "verifying medical frailty, is on the page on people who are medically frail, starting at "
        "frailty-verified-first-from-reliable-information. Paragraph (g), on verifying exceptions, is on the page "
        "on exceptions for a month, starting at mandatory-exception-verified-as-paragraph-b2-says. Paragraph (e), "
        "on the electronic data service established by the Secretary, has no rows yet. Its rows, with those on "
        "the State's data sources under §§ 435.945 and 435.949 and on its verification plan, will be on a later "
        "page, on the state's data sources and its verification plan. That page is increment 2.6b's. The rules of "
        "42 CFR 435.952 on what a person may be asked for are on the page on what a person may be asked for, "
        "starting at state-must-determine-or-renew-eligibility-on-reasonably-compatible-information. The "
        "preamble on verifying each activity and each exclusion will be on a later page, on how each activity and "
        "exclusion is verified. That page is increment 2.6d's. The rows here name § 435.952 in their rules only "
        "where their paragraphs do, quote it in their notes, and state no rule of it.\n\n"
        "Whether the State's information shows that a person met the requirement, was deemed to have met it or is "
        "a specified excluded individual is the agency's determination. So are whether that information is "
        "reasonably compatible with what the person said, whether documentation is reasonably available to them "
        "and whether what they send is enough. Where a rule turns on a choice the State makes, such as which data "
        "sources it finds effective or whether it requires documentation or accepts other information before "
        "2028, the row's State election says so."
    ),
    "what-a-person-may-be-asked-for": (
        "This page holds the rules on what a person may be asked for when the State verifies Medicaid "
        "eligibility. They are in 42 CFR 435.952(b), (c) and (d). The page also holds § 435.948, on financial "
        "information the agency must request from other agencies and programs, and § 435.956(e), on pregnancy, "
        "and (f), on date of birth and household. It holds the preamble of the 2012 final rule on those sections. "
        "And it holds CMS's Medicaid and CHIP FAQs 93181, on which eligibility factors a State may accept an "
        "individual's own attestation for, and 91841, on how a State may verify former foster care status. As "
        "eCFR serves § 435.952(b) and (c), they print \"§ or 435.956\", a misprint the rows quote as printed.\n\n"
        "These rules are for Medicaid eligibility in general. They were written in 2012 and amended since, and "
        "their stored text does not name the community engagement requirement. The requirement brings in "
        "paragraphs of § 435.952 through 42 CFR 435.557, as the rows' notes say. Before January 1, 2028, the "
        "agency may require documentation or accept other information as provided in § 435.952(c), in "
        "before-2028-state-may-require-documentation-or-accept-other-information. Before terminating or denying "
        "eligibility based on reliable information available to the State, the agency must comply with §§ "
        "435.558 and 435.952(d), in "
        "person-must-have-chance-to-furnish-information-before-denial-on-reliable-information. "
        "Both rows are on the page on how the State verifies. Section 435.952(c) names §§ 435.948, 435.949 and "
        "435.956. The stored sources read here do not say how far § 435.952(b), § 435.948 and § 435.956 reach "
        "the requirement beyond what § 435.952(c) brings in, and the rows pick no side.\n\n"
        "If information provided by or on behalf of an individual is reasonably compatible with information obtained "
        "by the agency, the agency must determine or renew eligibility based on it, in "
        "state-must-determine-or-renew-eligibility-on-reasonably-compatible-information. Section 435.4, "
        "which defines the terms used in part 435, does not define it.\n\n"
        "An individual must not be required to provide additional information or documentation unless at least one of "
        "two conditions holds, in "
        "no-request-for-more-unless-information-cannot-be-obtained-electronically-or-is-not-reasonably-compatible. The "
        "first is that information needed by the agency in accordance with § 435.948, § 435.949, § or 435.956 (as "
        "printed) cannot be obtained electronically. The second is that information obtained electronically is not "
        "reasonably compatible, as provided in the verification plan described in § 435.945(j) with information "
        "provided by or on behalf of the individual. Income information obtained through an electronic data match "
        "shall be considered reasonably compatible with income information provided by or on behalf of an individual "
        "if both are either above or at or below the applicable standard or other relevant threshold. The same holds "
        "for resource information, in "
        "income-or-resource-data-reasonably-compatible-if-both-on-the-same-side-of-the-standard. The 2012 preamble "
        "says Medicaid agencies will set forth their policies in verification plans, which will include the "
        "circumstances in which information obtained through an electronic data match is considered by the State to be "
        "reasonably compatible, in verification-plan-sets-when-a-data-match-is-reasonably-compatible. What makes the "
        "State's reliable information reasonably compatible with what a person says under § 435.557, and whether the "
        "rule for income in § 435.952(c)(1) reaches hours, is an open question.\n\n"
        "If information provided by or on behalf of an individual is not reasonably compatible with information "
        "obtained through an electronic data match, the agency must seek additional information from the individual, "
        "in data-not-reasonably-compatible-agency-must-seek-additional-information-from-the-individual. That includes "
        "a statement which reasonably explains the discrepancy, in "
        "additional-information-may-be-a-statement-which-reasonably-explains-the-discrepancy. It also includes other "
        "information (which may include documentation), in "
        "other-information-may-include-documentation-only-where-electronic-data-not-available-and-match-not-effective. "
        "Documentation from the individual is permitted only to the extent electronic data are not available and "
        "establishing a data match would not be effective, considering the factors the rule names, such as "
        "administrative costs and the impact on program integrity.\n\n"
        "The agency must provide the individual a reasonable period to furnish any additional information required "
        "under paragraph (c), in agency-must-provide-a-reasonable-period-to-furnish-additional-information. The 2012 "
        "preamble says CMS is retaining the discretion afforded States to determine the length of this period, in "
        "state-retains-discretion-to-determine-the-length-of-the-reasonable-period-to-furnish-information. At "
        "application and renewal, whether the 30 days of 42 CFR 435.558 give that reasonable period is an open "
        "question.\n\n"
        "The agency must establish an exception to permit, case by case, an individual's own attestation for all "
        "eligibility criteria when documentation does not exist at the time of application or renewal, or is not "
        "reasonably available. The rule gives as examples individuals who are homeless or have experienced domestic "
        "violence or a natural disaster. The exception does not apply if documentation is specifically required under "
        "title XI or XIX, such as requirements for verifying citizenship and immigration status, in "
        "agency-must-permit-case-by-case-self-attestation-when-documentation-does-not-exist-or-is-not-reasonably-"
        "available. From 2028, whether § 435.952(c)(2) and (c)(3) govern what a State may ask for under § "
        "435.557(b)(2)(ii) and (iii) is an open question. Before 2028, whether the limit on documentation in § "
        "435.952(c)(2)(ii) reaches a State that requires documentation under § 435.557(b)(2)(i) is an open question. "
        "Whether a person's own statement is information other than documentation under § 435.557(b)(2), and whether "
        "it must be made under penalty of perjury, is an open question.\n\n"
        "The agency may not deny or terminate eligibility or reduce benefits for any individual on the basis of "
        "information received under §§ 435.940 through 435.960 unless two things have happened, in "
        "no-denial-termination-or-reduction-unless-agency-sought-more-information-and-gave-notice-and-hearing-rights. "
        "First, the agency has sought additional information from the individual in accordance with paragraph (c). "
        "Second, it has provided proper notice and hearing rights to the individual in accordance with the subpart "
        "that holds those sections and subpart E of part 431. The 2012 preamble says States may not deny or terminate "
        "eligibility based on information obtained through data matches without providing the individual with an "
        "opportunity to validate or dispute such information, in "
        "no-denial-or-termination-on-data-matches-without-an-opportunity-to-validate-or-dispute. It also says § "
        "435.952(d) does not preclude States from approving eligibility based on electronic data sources, in "
        "paragraph-d-covers-every-verification-rule-and-does-not-preclude-approval-on-electronic-data.\n\n"
        "The agency must request information relating to financial eligibility from other agencies in the State and "
        "other States and Federal programs, in "
        "agency-must-request-financial-information-from-other-agencies-and-programs-to-the-extent-it-is-useful. It "
        "must do so to the extent the agency determines such information is useful to verifying the financial "
        "eligibility of an individual. The rows after it list that information. It includes information related to "
        "wages, net earnings from self employment, unearned income and resources from the State Wage "
        "Information Collection Agency (SWICA), the Internal "
        "Revenue Service (IRS) and the Social Security Administration (SSA), among other sources. It also includes "
        "information related to eligibility or enrollment from the Supplemental Nutrition Assistance Program, the "
        "State program funded under part A of title IV of the Act, and other insurance affordability programs. To the "
        "extent that this information is available through the electronic service established in accordance with § "
        "435.949, the agency must obtain it through that service, in "
        "financial-information-available-through-the-section-435-949-electronic-service-must-be-obtained-through-it. "
        "The 2012 preamble says a State may approve eligibility based on financial information the individual attests "
        "to and follow up with data matching after enrollment. It may instead conduct the match before finalizing the "
        "determination, subject to timeliness standards established in accordance with § 435.912, in "
        "state-may-approve-on-self-attested-financial-information-and-match-after-enrollment-or-match-first.\n\n"
        "The agency must accept an individual's own attestation of pregnancy unless the State has information that "
        "is not reasonably compatible with it, subject to the requirements of § 435.952, in "
        "agency-must-accept-self-attestation-of-pregnancy-unless-it-has-information-not-reasonably-compatible. "
        "The agency may verify date of birth and the individuals that comprise an individual's household, as "
        "defined in § 435.603(f), in accordance with § 435.945(a) or through other reasonable verification "
        "procedures consistent with the requirements in § 435.952, in "
        "agency-may-verify-date-of-birth-and-household-under-section-435-945a-or-other-reasonable-procedures.\n\n"
        "CMS's FAQ 93181, dated May 21, 2012, says that an individual's own attestation is permitted for all "
        "factors of eligibility, except as required by law, naming citizenship and immigration status, in "
        "cms-faq-self-attestation-permitted-for-all-factors-of-eligibility-except-as-required-by-law. CMS's FAQ "
        "91841, dated December 27, 2013, says States have broad flexibility under § 435.956 regarding "
        "verification of eligibility requirements that are not financial, other than citizenship and immigration "
        "status. It says States may, for example, accept an individual's own attestation of former foster care "
        "status and enrollment in Medicaid required for eligibility under the group for former foster care "
        "children, in "
        "cms-faq-states-have-broad-flexibility-under-435-956-and-may-accept-self-attestation-of-former-foster-"
        "care-status.\n\n"
        "The rest of verification is on other pages. Section 435.557(a) to (c) is on the page on how the State "
        "verifies, starting at state-must-verify-from-reliable-information-before-asking-the-person. Those paragraphs "
        "are on reliable information available to the State, when the State must seek more from the person, what it "
        "may require and what it must accept, and the order of checks. The rows on § 435.557(e), on the State's data "
        "sources under §§ 435.945 and 435.949 and on its verification plan will be on a later page, on the state's "
        "data sources and its verification plan. The interim final rule's preamble on verifying each activity and each "
        "exclusion will be on a later page, on how each activity and exclusion is verified. Where a row's note quotes "
        "that preamble, such as on pregnancy or former foster care status, the row states no rule of it.\n\n"
        "Whether information is reasonably compatible, whether it can be obtained electronically and whether "
        "documentation exists or is reasonably available are the agency's determination. So are whether an explanation "
        "is reasonable, whether a person's case falls within the exception for special circumstances, whether a period "
        "given to a person is reasonable and whether what a person sends is enough. Where a rule turns on a choice the "
        "State makes, such as the circumstances its verification plan sets or the length of the reasonable period, the "
        "row's State election says so. Where the sources are silent, the rows' notes say so and pick no side."
    ),
}
# The open questions an orientation names, keyed by topic file, each by its title, in the order the words "open
# question" stand in the orientation; each of those links to its question's heading on the open questions page. An
# orientation not keyed here links its first "open question" to the page.
ORIENTATION_QUESTIONS = {
    "medically-frail-or-special-medical-needs": (
        "Does the vacatur of the impairment words in the definition of medically frail reach the states that did not "
        "sue, in CMS's practice?",
        "Which describes the six months in Massachusetts v. Oz: the order's bar on penalties for errors or delays in "
        "implementing the rule, or the memorandum's stay of enforcement for decisions on medical frailty?",
    ),
    "mandatory-exceptions-and-short-term-hardship": (
        "Is a person enrolled in part B solely for coverage of immunosuppressive drugs enrolled for benefits under "
        "part B for the Medicare exception?",
        "Which places are not public institutions for the inmate exclusion and the post-release exception: those 42 "
        "CFR 435.1010 lists, or those the preamble names?",
        "Do the readings of CMCS SHO letter #16-007, written for the Medicaid payment exclusion, decide who is an "
        "inmate for the inmate exclusion and the post-release exception where they go beyond 42 CFR 435.1010?",
        "What defines the publicly operated community residence that 42 CFR 435.1010 leaves out of public "
        "institution, which cites a section eCFR holds no version of?",
        "Is the test of an emergency's effect in 42 CFR 435.555(d)(2)(i) within the statute's event?",
        "Must CMS approve a State's short-term hardship exception for a national emergency before the State applies "
        "it?",
        "What becomes of deemed months if CMS finds a national emergency exception did not meet 42 CFR "
        "435.555(d)(2)(i)?",
        "While the personal exemption amount is zero, is a person someone's tax dependent under 42 CFR 435.4?",
        "Is a minor child away from home to receive medical care still living with the applicable individual under "
        "42 CFR 435.555(b)(1)(i)?",
        "Until when may a State accept other information to verify a dependent's relationship for the travel "
        "hardship when documentation is reasonably available?",
    ),
    "work-service-programs-and-school": (
        "Does community service required by a mandate other than a court order count?",
        "Does a work program for veterans need the approval of the Secretary of Agriculture?",
    ),
    "which-months-and-when-it-starts": (
        "For the adult expansion group from 2027, which governs how often eligibility is renewed: the regulation's 12 "
        "months or the statute's 6?",
        "When a State starts a renewal before the date it is due, which months of the review period does it assess?",
        "Where does the review period start after a redetermination on a change in circumstances that begins a new "
        "renewal period?",
        "Does the review period after a change in circumstances end before the month the person becomes an applicable "
        "individual or before the month they enroll in the new group?",
        "For an applicant from 2027, which governs how far back eligibility reaches: the regulation's third month "
        "before the month of application, or the statute's month before for the adult expansion group and second "
        "month before for everyone else?",
        "Does an applicant found ineligible for failing to show community engagement have coverage for the months "
        "before the month of application?",
        "When a State's good faith effort exemption expires or CMS ends it early, from what date is the requirement a "
        "condition of eligibility, and at which renewal is an enrollee first checked?",
        "During a state's hold harmless period, which governs a person who has not shown compliance: the denial and "
        "disenrollment of 42 CFR 435.558(d)(2) and the condition of eligibility of § 435.559(a), or SMD 26-006's "
        "suspension?",
        "Does a state using the hold harmless period send the notice of noncompliance of 42 CFR 435.558 and give its "
        "30 days?",
        "How long does a person whose denial or disenrollment was suspended in the hold harmless period stay enrolled?",
        "Which date places an application in or after the hold harmless period: the date it is received, submitted or "
        "filed?",
        "When may a state using the hold harmless period enroll an applicant who has not shown compliance while the "
        "notice of noncompliance runs?",
        "Does a check between renewals under 42 CFR 435.557(d) that a state starts during the hold harmless period "
        "fall under it?",
        "What does a notice say to a person whose denial or disenrollment is suspended in the hold harmless period?",
        "When does a state's hold harmless period begin, if CMS approves it after January 1, 2027?",
        "Must a state that elects the hold harmless period suspend every denial and disenrollment the period covers?",
        "Does CMS publish which states elected the hold harmless period, and where does a person learn their state's "
        "choice?",
    ),
    "renewals-every-6-months": (
        "For the adult expansion group from 2027, which governs how often eligibility is renewed: the regulation's 12 "
        "months or the statute's 6?",
        "For an applicant from 2027, which governs how far back eligibility reaches: the regulation's third month "
        "before the month of application, or the statute's month before for the adult expansion group and second "
        "month before for everyone else?",
        "From 2027, how far back does Medicaid reach for a person described in SSA 1902(a)(10)(A)(i)(VIII) who is "
        "enrolled under a section 1115 demonstration: the month before the month of application, or the second month "
        "before?",
        "Does an applicant found ineligible for failing to show community engagement have coverage for the months "
        "before the month of application?",
        "For a person in the adult expansion group whose renewal is initiated before January 1, 2027 and completed on "
        "or after it, is the new eligibility period 6 months or 12?",
        "Under SMD 26-001's first transition path, on what date does the new 6-month eligibility period begin for a "
        "person whose 12-month period began more than 6 months before January 1, 2027?",
    ),
    "income-and-seasonal-work": (
        "Is a worker outside agriculture and holiday retail whose work comes only at certain seasons a seasonal "
        "worker under 26 U.S.C. 45R(d)(5)(B)?",
        "In a State that bases a current beneficiary's eligibility on projected annual household income, which "
        "income is used for a month assessed for community engagement?",
        "In a State with a reasonably predictable changes methodology, which income is a seasonal worker's for a "
        "month assessed, where the prorated income of that month and the average of the prorated incomes of the 6 "
        "months before it differ, or where the methodology does not reach their income?",
        "Are the hours for work calculated from income under 42 CFR 435.552(e)(2)(ii) rounded, and how?",
        "May a State calculate work hours from income when it has information on the hours a person worked but no "
        "documentation of them?",
    ),
    "household-income": (
        "In a State that includes a tax dependent's cash support under 42 CFR 435.603(d)(3), what amount of support is "
        "nominal?",
        "Does the subtraction of 5 percentage points of the federal poverty level in 42 CFR 435.603(d)(4) apply to the "
        "monthly income tested for community engagement?",
        "What are a lump sum under 42 CFR 435.603(e)(1), and a reservation and near under (e)(3)(iv)(A)?",
        "How is a scholarship, award or fellowship grant used partly for education and partly for living expenses "
        "counted under 42 CFR 435.603(e)(2)?",
        "Do SSA 1902(e)(14)(J) and (K), on parent mentor compensation and on lottery and gambling winnings, govern the "
        "MAGI-based income tested for community engagement where 42 CFR 435.603(e) says otherwise?",
        "Do the American Indian and Alaska Native exceptions of 42 CFR 435.603(e)(3) leave income out for anyone who "
        "receives it, or only for American Indians and Alaska Natives?",
        "Which conditions must property meet for distributions from it to be excluded under 42 CFR 435.603(e)(3)(ii)?",
        "Is a spouse on a joint tax return who does not live with the individual in the individual's household under "
        "42 CFR 435.603(f)(1)?",
        "What do the words of the household rules in 42 CFR 435.603(f) that the section does not define mean: living "
        "with, living together, married, spouse, non-custodial parent, most nights and full-time student?",
        "While the personal exemption amount is zero, is a person someone's tax dependent under 42 CFR 435.4?",
        "For a month assessed for community engagement that falls in an earlier taxable year than the determination, "
        "which taxable year do 42 CFR 435.603(d)(2) and (f) use?",
        "Is income counted for a month assessed for community engagement in the month it is earned or in the month it "
        "is received?",
        "Is pay a person elects to put before tax into a retirement plan or a cafeteria plan counted in the MAGI-based "
        "income tested for community engagement?",
        "Which test and which amounts decide whether a person is required to file a tax return under 26 U.S.C. "
        "6012(a)(1) for a taxable year beginning in 2026, as 42 CFR 435.603(d)(2) uses it?",
    ),
    "how-the-state-verifies": (
        "Which date do the 12 months of claims and encounter data in 42 CFR 435.557(a)(vii) and (a)(viii) count back "
        "from?",
        "What makes the State's reliable information reasonably compatible with what a person says under 42 CFR "
        "435.557, and does the rule for income in 42 CFR 435.952(c)(1) reach hours?",
        "Before 2028, does the limit on documentation in 42 CFR 435.952(c)(2)(ii) reach a State that requires "
        "documentation under 42 CFR 435.557(b)(2)(i)?",
        "What makes documentation reasonably available under 42 CFR 435.557(b)(2)?",
        "Is a person's own statement information other than documentation under 42 CFR 435.557(b)(2), and must it be "
        "made under penalty of perjury?",
        "Until when may a State accept other information to verify a dependent's relationship for the travel hardship "
        "when documentation is reasonably available?",
    ),
    "what-a-person-may-be-asked-for": (
        "What makes the State's reliable information reasonably compatible with what a person says under 42 CFR "
        "435.557, and does the rule for income in 42 CFR 435.952(c)(1) reach hours?",
        "At application and renewal, do the 30 days of 42 CFR 435.558 give the reasonable period of 42 CFR "
        "435.952(c)(2)(iii)?",
        "From 2028, do 42 CFR 435.952(c)(2) and (c)(3) govern what a State may ask for under 42 CFR 435.557(b)(2)(ii) "
        "and (iii)?",
        "Before 2028, does the limit on documentation in 42 CFR 435.952(c)(2)(ii) reach a State that requires "
        "documentation under 42 CFR 435.557(b)(2)(i)?",
        "Is a person's own statement information other than documentation under 42 CFR 435.557(b)(2), and must it be "
        "made under penalty of perjury?",
    ),
}

# The rows a reviewer with little time starts from, keyed by topic file, in the order each topic page lists them.
START_HERE = {
    "notices-and-fair-hearings": (
        "notice-says-how-to-show-compliance",
        "notice-says-how-to-show-not-applicable",
        "notice-states-the-deadline",
        "notice-says-how-to-submit",
        "notice-says-consequences-including-premium-tax-credit",
        "notice-says-how-to-reapply",
        "notice-gives-hardship-information-where-elected",
        "notice-response-period",
        "notice-presumed-received-after-5-days",
        "coverage-continues-during-noncompliance",
        "consider-all-other-bases-before-denial",
        "deny-application-with-notice-and-hearing-rights",
        "disenroll-with-advance-notice-and-hearing-rights",
        "reconsideration-after-disenrollment",
        "hearing-request-window-at-most-90-days",
        "services-maintained-when-hearing-requested-before-action",
        "recovery-if-action-upheld",
        "agency-may-reinstate-within-10-days-after-action",
        "reschedule-2027-renewals-to-six-months",
        "keep-scheduled-2027-renewals",
    ),
    "who-the-requirement-applies-to": (
        "applicable-individual-under-the-state-plan",
        "applicable-individual-under-a-demonstration",
        "demonstration-populations-reviewed-for-community-engagement",
        "cms-identified-13-demonstration-populations-in-8-states",
        "specified-excluded-individual-meets-one-category",
        "parent-guardian-caretaker-relative-or-family-caregiver-excluded",
        "family-caregiver-excluded-on-one-criterion",
        "family-caregiver-living-with-care-recipient",
        "family-caregiver-relative-living-apart",
        "family-caregiver-unrelated-living-apart-80-hours",
        "dependent-child-defined",
        "veteran-with-total-disability-rating-excluded",
        "veteran-paid-at-total-rate-for-unemployability-excluded",
        "snap-household-member-not-exempt-from-work-requirement-excluded",
        "snap-exclusion-covers-general-and-time-limit-work-requirements",
        "treatment-program-participant-excluded",
        "treatment-program-defined-by-food-and-nutrition-act",
        "pregnant-or-postpartum-excluded",
        "postpartum-period-runs-from-the-end-of-pregnancy",
        "no-waiver-of-community-engagement",
    ),
    "medically-frail-or-special-medical-needs": (
        "medically-frail-or-special-medical-needs-excluded",
        "medically-frail-defined",
        "medically-frail-impairment-phrase-vacated",
        "six-months-without-penalty-for-plaintiff-states",
        "medically-frail-blind-or-disabled",
        "medically-frail-substance-use-disorder",
        "medically-frail-disabling-mental-disorder",
        "disabling-mental-disorder-examples",
        "medically-frail-disability-impairing-daily-living",
        "medically-frail-serious-or-complex-condition",
        "disabled-as-defined-in-section-1614",
        "state-develops-list-of-frailty-conditions",
        "frailty-condition-list-auditable-and-consistent",
        "request-consideration-when-condition-not-listed",
        "frailty-verified-first-from-reliable-information",
        "frailty-checked-in-state-records-before-person-asked",
        "frailty-verification-uses-no-information-older-than-12-months",
        "missing-claims-cannot-defeat-frailty-exclusion",
        "frailty-documentation-or-sworn-statement-before-2028",
        "one-sworn-statement-per-period-of-enrollment-from-2028",
    ),
    "mandatory-exceptions-and-short-term-hardship": (
        "mandatory-exception-deemed-to-have-met-the-requirement-for-the-month",
        "under-19-for-part-of-the-month-is-a-mandatory-exception",
        "medicare-part-a-or-b-is-a-mandatory-exception",
        "inmate-in-the-3-months-before-the-month-is-a-mandatory-exception",
        "inmate-of-a-public-institution-defined",
        "public-institution-defined",
        "hardship-dependent-minor-child-living-with-the-individual",
        "hardship-dependent-tax-dependent",
        "hardship-dependent-person-the-individual-is-guardian-for",
    ),
    "work-service-programs-and-school": (
        "educational-program-at-least-half-time",
        "combination-of-activities-at-least-80-hours",
        "no-combining-school-hours-when-at-least-half-time",
        "work-for-money",
        "work-for-goods-or-services",
        "unpaid-work-other-than-community-service",
        "unpaid-internships-and-job-trial-periods-are-work",
        "community-service-defined",
        "community-service-organizations-include-501c3-and-others",
        "state-may-not-limit-community-service-to-501c3-organizations",
        "court-ordered-or-other-mandated-service-counts",
        "work-program-state-employment-and-training",
        "work-program-for-veterans-dol-or-va",
        "provider-run-programs-and-medicaid-supported-employment-are-not-work-programs",
        "school-determines-enrollment-status",
        "six-semester-hours-can-be-half-time-if-the-institution-says-so",
        "six-credit-hours-less-than-half-time-count-as-77-point-94-hours",
        "combination-of-activities-defined",
        "school-hours-combined-only-when-less-than-half-time",
        "hours-added-together-for-the-total",
    ),
    "which-months-and-when-it-starts": (
        "applicant-shows-one-to-three-consecutive-months-before-application",
        "enrollee-shows-one-or-more-months-whether-or-not-consecutive",
        "state-may-not-require-consecutive-or-specific-months",
        "state-may-implement-before-january-1-2027",
        "enrollee-first-checked-at-first-renewal-initiated-on-or-after-start",
        "renewal-initiated-when-ex-parte-review-begins",
        "eligibility-effective-up-to-third-month-before-application",
    ),
    "renewals-every-6-months": (
        "six-month-redeterminations-scheduled-from-first-quarter-after-2026",
        "six-month-redeterminations-for-adult-group-enrollees",
        "six-month-redeterminations-for-adult-group-under-whole-group-waiver",
        "six-month-redeterminations-apply-in-the-50-states-and-dc",
        "most-subject-to-community-engagement-also-renewed-every-6-months",
        "community-engagement-not-assessed-for-retroactive-months",
        "six-month-renewals-under-demonstration-covering-whole-adult-group",
        "no-six-month-renewals-where-adult-group-not-wholly-covered",
        "six-month-renewals-begin-with-renewals-scheduled-from-january-1-2027",
        "other-groups-keep-renewals-every-12-months",
        "move-from-12-month-to-6-month-group-needs-advance-notice",
        "postpartum-move-to-adult-group-notice-before-effective-date-then-6-months",
        "state-plan-amendment-for-six-month-renewals-by-march-31-2027",
    ),
    "income-and-seasonal-work": (
        "seasonal-worker-average-income-at-least-federal-minimum-wage-times-80-hours",
        "seasonal-worker-defined",
        "seasonal-basis-defined",
        "monthly-income-not-only-earned-income",
        "income-below-threshold-may-be-counted-as-work-hours",
        "income-as-work-hours-is-income-divided-by-federal-minimum-wage",
        "seasonal-average-is-the-6-months-before-the-month-assessed",
        "seasonal-average-at-renewal-taken-for-each-month-assessed",
        "income-credited-as-work-hours-combined-with-other-activities",
    ),
    "household-income": (
        "child-income-not-in-household-income-when-not-required-to-file",
        "tax-dependent-income-not-in-taxpayer-household-income-when-not-required-to-file",
        "cash-support-from-claiming-taxpayer-in-household-income-at-state-option",
        "modified-adjusted-gross-income-is-adjusted-gross-income-increased-by-three-amounts",
        "gross-income-is-all-income-from-whatever-source-derived",
        "unemployment-compensation-is-in-gross-income",
        "social-security-benefit-is-title-ii-monthly-benefit-or-tier-1-railroad-retirement-benefit",
    ),
    "how-the-state-verifies": (
        "burden-estimate-56-percent-due-for-renewal-verified-ex-parte-and-8-8-million-provide-information",
    ),
    "what-a-person-may-be-asked-for": (),
}
