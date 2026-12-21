"""What the review pages are made from and where they go, the addresses they link to, and the start-here rows."""

from __future__ import annotations

import re

from corpus_check.constants import PLAIN_GRADE_CEILING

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
# A CFR part's groups are its title, 42, 28, 44, 29, 34 or 45, its section, and the paragraph it names, if any, such
# as (a)(1), the first of a range. Title 28 holds 28 CFR 35.108, which 42 CFR 435.554(a) incorporates, title 44 holds
# 44 CFR 206.32(f), which 42 CFR 435.555 brings in, title 29 holds 29 CFR 500.20(s)(1), which the preamble to
# 42 CFR 435.552(g) quotes for 26 U.S.C. 45R(d)(5)(B), title 34 holds 34 CFR part 99, FERPA's rules, on which
# CMS's sample FERPA consent form rests, and 34 CFR 668.2(b), and title 45 holds 45 CFR 84.68 and 92.205, two of the
# laws on reasonable modifications the interim final rule's preamble names in its section II.I.7.e; another title,
# such as 26 CFR, is text, and a number before the title, as in 144 CFR, is not read as 44.
CFR_PART = re.compile(r"\b(42|28|44|29|34|45) CFR (\d+\.\d+)((?:\([A-Za-z0-9]+\))*)[^\s;,]*")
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
# Other CMS guidance a Citation names links, as a letter does, to the address the manifest cites for its stored copy,
# keyed by the words the Citation names it by: the verification plan supplement, the sample FERPA consent form and
# FAQs, the informational bulletins of 2025-12-08, 2026-11-18 and 2026-12-18, the key functional requirements for
# community engagement implementation, and the slide deck on the interim final rule of 2026-07-27. A document not
# keyed, or not in the manifest, stays text.
GUIDANCE_SOURCE = {
    "CMS MAGI Verification Plan Supplement for community engagement":
        "docs/domain/sources/cms/magi-verification-plan-supplement-ce-2026-12-16.pdf",
    "CMS Sample FERPA Consent Form and FAQs":
        "docs/domain/sources/cms/sample-ferpa-consent-form-and-faqs-2026-11-12.pdf",
    "CMS CIB of 2026-11-18": "docs/domain/sources/cms/cib-2026-11-18.pdf",
    "CMS CIB of 2026-12-18": "docs/domain/sources/cms/cib-2026-12-18.pdf",
    "CMS Key Functional Requirements for Community Engagement Implementation":
        "docs/domain/sources/cms/key-functional-reqs-ce-2026-11-12.pdf",
    "CMS CIB of 2025-12-08": "docs/domain/sources/cms/cib-2025-12-08.pdf",
    "CMS IFC overview slide deck of 2026-07-27": "docs/domain/sources/cms/ce-requirement-ifc-deck-2026-07-27.pdf",
}
GUIDANCE_PART = re.compile("(" + "|".join(re.escape(name) for name in GUIDANCE_SOURCE) + r")(?!\d)")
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

# The highest grade an orientation may have, decision record 0028's ceiling for the plain fields, taken from it so
# the two cannot drift, and the most words a sentence of an orientation may have, the limit the owner set on
# 2026-12-17.
ORIENTATION_GRADE_CEILING = PLAIN_GRADE_CEILING
ORIENTATION_SENTENCE_MAX_WORDS = 30
# The orientation a topic page opens with, one or more paragraphs joined by a blank line, before Start here, keyed
# by topic file as START_HERE is; each word in it shaped like an identifier must be a row's, and links to the row. A
# topic file with none opens with Start here. Its grade and each paragraph's, by scripts/corpus_check/reading_level.py
# with each row identifier counted as one word of one syllable and rounded to one decimal place, must be at most
# ORIENTATION_GRADE_CEILING, and each of its sentences must have at most ORIENTATION_SENTENCE_MAX_WORDS words, an
# identifier counting as one; a paragraph with no words, or an orientation over either, stops the build.
ORIENTATION = {
    "who-the-requirement-applies-to": (
        "Two terms run through this page. A person the requirement applies to is what the rule calls an applicable "
        "individual, as applicable-individual-defined sets out. A person the rule excludes from it is a specified "
        "excluded individual, as specified-excluded-individual-not-subject-to-community-engagement and "
        "specified-excluded-individual-meets-one-category set out. Whether a person is either is the agency's "
        "determination."
    ),
    "medically-frail-or-special-medical-needs": (
        "On 2026-10-29, in Massachusetts v. Oz, a federal court vacated and set aside some words of the definition of "
        "medically frail. They are the words that require a condition to significantly impair a person's ability to "
        "comply. To vacate and set aside words of a rule is to cancel them. The court also enjoined the defendants "
        "from applying those words to the states that sued, Colorado among them. To enjoin is to order someone not to "
        "do something. The enjoined side is the defendants, CMS and HHS and the officials heading them in their "
        "official capacities. It is also their agents, employees, appointees, successors and anyone acting in concert "
        "or participation with them. The order is set out in medically-frail-impairment-phrase-vacated. The rows on "
        "the definition are medically-frail-defined and the five group rows from medically-frail-blind-or-disabled to "
        "medically-frail-serious-or-complex-condition. They quote the text as printed and say the words were vacated. "
        "Of these rows, medically-frail-defined says what is in force in the states that sued. Whether the vacatur "
        "reaches the states that did not sue is an open question. What the six months in "
        "six-months-without-penalty-for-plaintiff-states cover is another open question, since the order and the "
        "memorandum, the court's written reasons, differ. Whether a person is medically frail is the agency's "
        "determination."
    ),
    "mandatory-exceptions-and-short-term-hardship": (
        "This page holds the mandatory exceptions of 42 CFR 435.553. It also holds the optional hardship exceptions "
        "for a short time of 42 CFR 435.555. It holds the definitions the exceptions bring in, among them "
        "inmate-of-a-public-institution-defined and public-institution-defined. And it gives what CMS letter SHO "
        "16-007 says about who is an inmate.\n\n"
        "A mandatory exception covers a month at a time. For that month, the State must treat a person as having met "
        "the requirement, as mandatory-exception-deemed-to-have-met-the-requirement-for-the-month sets out. A person "
        "who meets one is still an applicable individual, which is not the same as being excluded. The exceptions "
        "reach a month in which, for part or all of it, a person was in one of four groups. Two groups are being under "
        "19 and being entitled to or enrolled for Medicare part A, or enrolled for part B. The other two are being "
        "described in a mandatory coverage group and being a specified excluded individual. The exceptions also reach "
        "a month if, at any point in the 3 months ending on its first day, a person was an inmate of a public "
        "institution.\n\n"
        "The hardship exceptions apply only in a State that elects them, as "
        "state-may-elect-the-short-term-hardship-exception sets out. The preamble reads the statute on the events, as "
        "electing-state-offers-every-hardship-event sets out. By that reading, an electing State may not make one or "
        "only some of the events the exclusive basis for the exception. Some events, though, need a request from the "
        "State to CMS. The preamble says an electing State need not request the unemployment event, as "
        "high-unemployment-county-is-a-hardship-event sets out. A State must not apply the hardship exceptions to a "
        "specified excluded individual. The events reach part or all of a month. One is care such as a stay in a "
        "hospital or a nursing facility. A stay in an intermediate care facility for individuals with intellectual "
        "disabilities or a psychiatric hospital is such care too. Services without which such a stay would likely "
        "follow also count as this event. Another is living in a county with an emergency or disaster the President "
        "declared. It must have been declared under the National Emergencies Act or the Stafford Act. Another is "
        "living in a county with high unemployment, as CMS determines on the State's request. The county's "
        "unemployment rate must be at or above the lesser of 8 percent or 1.5 times the national rate. The last is "
        "travel by the person or their dependent "
        "outside their community for an extended period. The travel is for medical care, not available there, for a "
        "serious or complex medical condition. A dependent here may be a minor child living with the person, or a tax "
        "dependent of any age. A dependent may also be someone for whom a court appointed the person guardian. The "
        "rows on dependents are hardship-dependent-minor-child-living-with-the-individual and the two after it. For a "
        "stay or travel, the person or someone acting for them asks for the exception. For those two events, the State "
        "must say how and by when to ask, and must decide in a timely way. For those two events, the State must also "
        "give notice of its decision and the anticipated date a granted exception ends. For those two events, it must "
        "allow an appeal of an adverse decision too. For a stay or travel, before asking the person for more, the "
        "State must try the reliable information available to it. For a county event, the State applies the exception "
        "without a request, as county-hardship-exception-applied-automatically sets out.\n\n"
        "Whether a person enrolled in part B only for coverage of immunosuppressive drugs is enrolled for benefits "
        "under part B, for the Medicare exception, is an open question. Which places are not public institutions, for "
        "the inmate exclusion and the exception for the months after release, is another open question. The rule, its "
        "preamble and the letter name different places. The letter's readings were written for the Medicaid payment "
        "exclusion. Whether they decide who is an inmate for the inmate exclusion and that exception, where they go "
        "beyond the rule, is a third open question. What defines the publicly operated community residence that the "
        "rule leaves out of public institution is a fourth open question. The rule cites a section for it that eCFR "
        "holds no version of. The statute's event is living in a county with an emergency the President declared under "
        "the National Emergencies Act. The rule adds that the exception exists when the emergency affects people's "
        "ability to meet the requirement in the area. The preamble reads the statute's events as describing "
        "circumstances that affect a person's ability to meet the requirement. The preamble rests the test on CMS's "
        "authority to set standards for the States' procedures. Whether that test, as the preamble reads the statute, "
        "is within the statute's event is an open question. The rule has the State notify CMS of an exception for a "
        "national emergency, and has CMS review its use. The preamble speaks of areas where CMS has approved one. "
        "Whether CMS must approve it before the State applies it is another open question. What becomes of the months "
        "a State has deemed met, if CMS finds that exception did not meet the test of the emergency's effect, is an "
        "open question too. The rule defines a tax dependent by section 152 of the Internal Revenue Code and by a "
        "deduction for a personal exemption. Whether the clause on the deduction adds a condition while the exemption "
        "amount is zero is another open question. Whether a minor child away from home for medical care is still "
        "living with the person, for the travel hardship, is an open question as well. Until when a State may accept "
        "other information to verify a dependent's relationship for the travel hardship, when documentation is "
        "reasonably available, is a last open question here. The rule allows it before January 1, 2028. The preamble's "
        "passage on the travel hardship says through January 31, 2027. Whether a person met an exception, and for "
        "which months, is the agency's determination."
    ),
    # (Added 2026-12-20: paragraph 1's last sentence names the page on how each activity and exclusion is verified; full
    # review 2026-12-19, red team R4-8.)
    "work-service-programs-and-school": (
        "This page holds the ways of meeting the requirement for a month in 42 CFR 435.552(a) other than by income. "
        "The ways are work, community service or a work program for at least 80 hours, or enrollment in an educational "
        "program at least half time. A combination of those activities for a total of at least 80 hours is a way too. "
        "Meeting any one of them is enough for the month, as one-or-more-ways-meets-the-requirement-for-a-month sets "
        "out. The preamble reads the statute as requiring a State to make all of them available, in "
        "state-must-offer-every-way-to-meet-the-requirement. The page also holds the definitions in § 435.552(b) of "
        "community service, an educational program, work and a work program. It holds the provisions of other federal "
        "laws those definitions bring in. It holds when enrollment status begins, continues and ends, under (c), and "
        "how school hours count when enrollment is less than half time, under (d). And it holds how activities are "
        "added together, under (e). Section 435.552(a)(6), (a)(7) and (e)(2), on income and on how hours are "
        "determined, are not on this page, and neither is how a State verifies hours. That is on the page on how each "
        "activity and exclusion is verified, starting at "
        "state-must-try-income-data-sources-for-work-hours-before-asking-the-person.\n\n"
        "Work has three kinds: work in exchange for money, work in exchange for goods or services, and unpaid work "
        "other than community service. The rows are work-for-money, work-for-goods-or-services and "
        "unpaid-work-other-than-community-service. An educational program has four kinds, from an institution of "
        "higher education to a State-approved program of study leading to a certificate of high school equivalency. A "
        "work program has five kinds. The third is in work-program-state-employment-and-training. It is a program of "
        "employment and training operated or supervised by a State or a political subdivision of a State. The program "
        "meets standards approved by the Governor of the State. A supervised job search program or job search training "
        "program is not one of this kind. So the kind takes programs by what they are and not by name.\n\n"
        "The school or institution determines a person's enrollment status: full time, half time or less than half "
        "time, as school-determines-enrollment-status sets out. The preamble says that 6 semester hours for an "
        "academic term could be enough to be enrolled half time, as the institution determines, in "
        "six-semester-hours-can-be-half-time-if-the-institution-says-so. Enrollment at least half time meets the "
        "requirement for the month on its own. States are not permitted to combine the hours of that enrollment with "
        "another activity, in no-combining-school-hours-when-at-least-half-time. For enrollment less than half time in "
        "a program that uses credit hours, each credit hour counts as 3 hours a week, under "
        "less-than-half-time-credit-hour-times-3-a-week. For that enrollment, the hours a week are then multiplied by "
        "4.33 weeks for the month, under weekly-education-hours-times-weeks-in-a-month. Those hours are added to the "
        "hours of work, community service and a work program toward the 80, under hours-added-together-for-the-total. "
        "In the preamble's example, 6 credit hours less than half time come to 77.94 hours a month, in "
        "six-credit-hours-less-than-half-time-count-as-77-point-94-hours.\n\n"
        "Two sources conflict on community service. The rule defines it, in community-service-defined, as unpaid work "
        "completed voluntarily or because of a mandate by court order. The work is completed with a structured program "
        "for the direct benefit of the community, under the auspices of public or nonprofit organizations. The "
        "preamble reads community service completed to fulfill a court order or other mandate as countable, in "
        "court-ordered-or-other-mandated-service-counts. Whether community service that a mandate other than a court "
        "order requires, such as a school's, counts is an open question. Two sources also conflict on programs for "
        "veterans. The statute gives work program the meaning of section 6(o)(1) of the Food and Nutrition Act of "
        "2008. Its fourth kind is a program of employment and training for veterans operated by the Department of "
        "Labor or the Department of Veterans Affairs. The statute's fourth kind is also approved by the Secretary, "
        "whom the preamble names as the Secretary of Agriculture. The rule's fourth kind, in "
        "work-program-for-veterans-dol-or-va, has no such approval. It adds that any employment and training program "
        "of the Department of Labor or Veterans Affairs that serves veterans must be an approved work program. The "
        "Secretary of Agriculture's own rule on the time limit in the Supplemental Nutrition Assistance Program is 7 "
        "CFR 273.24(a)(3)(iv). It says any such program shall be an approved work program. That narrows the open "
        "question of whether a work program for veterans needs the approval of the Secretary of Agriculture, and does "
        "not answer it. Whether an activity counts, how many hours count and whether a person met the requirement for "
        "a month are the agency's determination. A person's enrollment status is the school's or institution's to "
        "determine."
    ),
    "which-months-and-when-it-starts": (
        "This page holds which months a State checks when a person applies and when they renew, under 42 CFR "
        "435.556(a) to (d). It holds checks between renewals, under 42 CFR 435.557(d), and when the requirement "
        "starts, under 42 CFR 435.559(a) to (c). It holds the date eligibility takes effect, under 42 CFR 435.915 as "
        "the preamble applies it. It also holds the good faith effort exemption of 42 CFR 435.560, which CMS may grant "
        "to a State. And it holds the optional hold harmless period of CMS's letter SMD 26-006. The page on renewals "
        "every 6 months, from 2027, holds the statute's renewals every 6 months for the adult expansion group. That "
        "page also holds how far back coverage reaches for applications from 2027, under section 71112 of Public Law "
        "119-21. And it holds what CMS's letter SMD 26-001 says about renewals in 2027.\n\n"
        "An applicant shows community engagement for 1, 2 or 3 consecutive months immediately before the month of "
        "application. The State specifies the number in its State plan, in "
        "applicant-shows-one-to-three-consecutive-months-before-application. An enrollee shows it for 1 or more months "
        "during a review period, whether or not consecutive, as the State plan specifies, in "
        "enrollee-shows-one-or-more-months-whether-or-not-consecutive. The preamble reads that clause as not "
        "permitting a State that requires more than 1 month to require them to be consecutive. In that reading, the "
        "State also may not dictate the specific month or months a person must show during the review period, in "
        "state-may-not-require-consecutive-or-specific-months.\n\n"
        "Which review period applies turns on a choice the State makes. Where the State checks only at renewal, the "
        "period starts at the effective date of the person's most recent determination or redetermination at renewal. "
        "In that case, the period runs to the date their renewal is due, in "
        "enrollee-review-period-at-renewal-without-more-frequent-checks. A State may opt to check more often, as "
        "state-may-check-more-often-than-each-renewal allows. Where it has, the period runs from the most recent "
        "demonstration of community engagement to the date the next one is due, in "
        "enrollee-review-period-with-more-frequent-checks. The preamble's example reads the most recent demonstration "
        "as the last check, in review-period-runs-between-verifications-including-renewal. How long the period at "
        "renewal runs turns on how often eligibility is renewed. Which source governs how often eligibility is renewed "
        "for the adult expansion group from 2027, the regulation's 12 months or the statute's 6, is an open question. "
        "Which months of the review period a State assesses when it starts a renewal before the date it is due is "
        "another open question. The preamble says a renewal is initiated when the State begins reviewing the reliable "
        "information available to it, in renewal-initiated-when-ex-parte-review-begins. It reviews that information to "
        "try to renew the person without asking them for a renewal form or other information. Where the period starts "
        "after a redetermination on a change in circumstances that begins a new renewal period is another open "
        "question.\n\n"
        "A person may have been found to be an applicable individual at their last determination or redetermination. "
        "Before each check between renewals, the State must check all reliable information available to it. The check "
        "is for whether that person newly qualifies as a specified excluded individual, in "
        "check-for-a-new-exclusion-before-each-more-frequent-check. If they are still an applicable individual, the "
        "State must try that information for all relevant months. It must do so before asking them for more, in "
        "more-frequent-check-uses-all-reliable-information-before-asking. A person may instead have been found to be a "
        "specified excluded individual. That finding may come at their last determination or redetermination, or at a "
        "check between renewals. Take a State that has chosen to check between renewals. There the agency may not "
        "check that status again between regularly scheduled redeterminations unless one condition holds. The "
        "condition is that it has information indicating the status has changed, in "
        "excluded-status-not-rechecked-between-renewals-without-new-information.\n\n"
        "A person may become an applicable individual through a redetermination on a change in circumstances. Their "
        "review period then ends with the month before the month they become one, in "
        "review-period-on-becoming-applicable-after-change-in-circumstances. The preamble ends it with the month "
        "before the month they enroll in a group, or a section 1115 demonstration, subject to the requirement. The "
        "preamble also has the State determine whether they met the requirement for the lesser of the number of months "
        "it requires and the number in that period, in change-review-period-counts-the-lesser-number-of-months. "
        "Whether those two months can differ, and which ends the period where they do, is an open question.\n\n"
        "A State may be granted an exemption under 42 CFR 435.560. Unless it is, the requirement is a condition of "
        "eligibility for medical assistance furnished on or after January 1, 2027, in "
        "requirement-is-a-condition-of-eligibility-from-january-1-2027. A State may elect to implement the rules "
        "before then, in state-may-implement-before-january-1-2027. Take a person enrolled as of the State's "
        "implementation date. The State must verify compliance at their first renewal initiated on or after that date, "
        "in enrollee-first-checked-at-first-renewal-initiated-on-or-after-start. The rule has "
        "eligibility made effective no later than the third month before the month of application where its conditions "
        "are met, in eligibility-effective-up-to-third-month-before-application. The statute speaks to applications "
        "made from the first quarter that begins after December 31, 2026. For those applications, assistance is "
        "available to a person enrolled in the adult expansion group. It is for care and services furnished in or "
        "after the month before the month of application. For everyone else, it is for care and services furnished in "
        "or after the second month before the month of application. The statute's rows, under section 71112 of Public "
        "Law 119-21, are on the page on renewals every 6 months, from 2027. The two conflict. Which governs how far "
        "back eligibility reaches for an applicant from 2027 is an open question. "
        "CMS's informational bulletin of November 18, 2026 says states must implement the statute's change. It also "
        "says CMS intends to propose changes to § 435.915 to align it with the statute. The bulletin is guidance and "
        "amends neither text. So it narrows that question and does not settle it.\n\n"
        "The same bulletin says the statute requires a showing of community engagement only at two points. One is at "
        "application. The other is between the most recent determination or redetermination and the next regularly "
        "scheduled one. Where a State elects more frequent verifications, the other is between those. CMS does not "
        "read the requirement as applying in one case. That is when a State determines whether a person is eligible "
        "for coverage in the months of retroactive eligibility. That reading is in "
        "community-engagement-not-assessed-for-retroactive-months, on the page on renewals every 6 months, from 2027. "
        "The months an applicant shows at application, in "
        "applicant-shows-one-to-three-consecutive-months-before-application, can be the same calendar months. The "
        "bulletin treats that showing as a condition of eligibility at application. The bulletin says it is not a "
        "condition of coverage in those months. The bulletin also speaks of a month in which an applicant filed an "
        "application but was found "
        "ineligible. It says retroactive eligibility would be prohibited for any such month. That holds whatever the "
        "reason, in no-retroactive-coverage-for-a-month-of-a-denied-application. The reasons include noncompliance "
        "with community engagement. Whether an applicant found ineligible for failing to show community engagement has "
        "coverage for the months before the month of application is another open question. Whether a person was "
        "eligible in an earlier month, and whether they met the "
        "requirement, are the agency's determination.\n\n"
        "The good faith effort exemption is a grant by CMS to a State, not a status of a person. CMS temporarily may "
        "exempt a State from the requirement to implement §§ 435.550 through 435.559 and 435.561 through 435.563 if "
        "both of the following hold. First, the State submits a request that includes information on all of the "
        "criteria in § 435.560(b). Second, CMS determines, based on the information submitted, that the State is "
        "demonstrating a good faith effort, in cms-may-temporarily-exempt-a-state-showing-good-faith-effort. Among the "
        "criteria CMS will consider are the State's actions toward implementing the requirement and significant "
        "barriers or challenges. The rest are the State's detailed plan and timeline and milestones, and exigent "
        "circumstances beyond the agency's control. CMS will approve an initial exemption for a period not to exceed 6 "
        "months, in initial-good-faith-effort-exemption-at-most-6-months. CMS may grant one or more extensions if the "
        "State continues to demonstrate a good faith effort. It may terminate an exemption early if it determines the "
        "State has failed to comply with the reporting requirements. It may also do so if it determines the State has "
        "failed to make a continued good faith effort. An exemption shall expire no later than December 31, 2028, and "
        "may not be renewed beyond that date, in good-faith-effort-exemption-expires-by-december-31-2028. It is an "
        "open question from what date the requirement is a condition of eligibility when a State's exemption expires "
        "or CMS ends it early. The same question asks at which renewal an enrollee is then first checked. A State's "
        "request decides nothing.\n\n"
        "CMS's letter SMD 26-006 offers all states an optional hold harmless period through June 30, 2027, in "
        "cms-offers-optional-hold-harmless-period-through-june-30-2027. During the period, states that elect the "
        "option may suspend denials of eligibility and disenrollments when applicable individuals do not demonstrate "
        "compliance with community engagement. A state may implement it for a shorter duration. The period is separate "
        "from the good faith effort exemption. A state requests the period in its mitigation plan. CMS approves its "
        "use as part of that plan, in hold-harmless-requested-in-mitigation-plan-and-approved-by-cms. Take a state "
        "that has not chosen the period, or whose use of it CMS has not approved. It uses no hold harmless period "
        "under the letter. In that state, 42 CFR 435.558(d)(2) and § 435.559(a) stand as printed. A state may use the "
        "period only if it assesses all relevant applications received or renewals initiated during it. The assessment "
        "is whether individuals meet the requirement, including through deemed compliance, or are excluded from it, in "
        "hold-harmless-state-must-still-assess-every-application-and-renewal. The period does not apply to denials and "
        "disenrollments for reasons other than community engagement, such as age or household income, in "
        "hold-harmless-never-covers-other-eligibility-denials. The letter also speaks to applications submitted and "
        "renewals initiated after the period ends in the state. For those, the state must deny or terminate "
        "eligibility when an applicable individual is determined ineligible because they have not met the requirement. "
        "Before it does, it must comply with all applicable regulatory requirements, in "
        "after-hold-harmless-ends-state-must-deny-or-terminate. The noncompliance procedures of 42 CFR 435.558 are "
        "among them.\n\n"
        "Two sources conflict on the period. The rule is at 42 CFR 435.558(d)(2). It has the State deny the "
        "application of, or disenroll, a person determined ineligible after making no satisfactory showing. Under § "
        "435.559(a), community engagement is a condition of eligibility from January 1, 2027, unless the State is "
        "granted an exemption under § 435.560. The letter says a state that elects the period may suspend those "
        "denials and disenrollments. Which governs a person who has not shown compliance during a state's period is an "
        "open question, since the two conflict. Whether a state using the period sends the notice of noncompliance and "
        "gives its 30 days is another open question. How long a person whose denial or disenrollment was suspended "
        "stays enrolled is another open question. Which date places an application in or after the period, the date it "
        "is received, submitted or filed, is an open question too. When a state using the period may enroll an "
        "applicant who has not shown compliance while the notice of noncompliance runs is another open question. "
        "Whether a check between renewals that a state starts during the period falls under it is another open "
        "question. What a notice says to a person whose denial or disenrollment is suspended is another open question. "
        "When a state's period begins, if CMS approves it after January 1, 2027, is another open question. Whether a "
        "state that elects the period must suspend every denial and disenrollment it covers is another open question. "
        "Whether CMS publishes which states elected the period, and where a person learns their state's choice, is a "
        "last open question here. Whether a State is granted an exemption, or approved to use the period, and for how "
        "long, is CMS's determination. Which months count, whether the requirement applies to a person and whether "
        "they met it are the agency's determination."
    ),
    "renewals-every-6-months": (
        "This page holds renewals every 6 months for the adult expansion group under the Social Security Act (SSA). "
        "They are at SSA 1902(e)(14)(L), which section 71107(a) of Public Law 119-21 adds. The page also holds the "
        "preamble's reminder that most of the people required to demonstrate community engagement are also subject to "
        "them. It holds how far back coverage reaches for applications from 2027, under section 71112 of the same law. "
        "It gives what CMS's informational bulletin of November 18, 2026 says of those months, community engagement in "
        "them included. And it gives what CMS's letter SMD 26-001, and CMS's companion deck to it, say about renewals "
        "in 2027.\n\n"
        "Subject to the exemption in its clause (ii), SSA 1902(e)(14)(L)(i) has a State make a redetermination of "
        "eligibility once every 6 months. It covers redeterminations scheduled on or after the first day of the first "
        "quarter that begins after December 31, 2026, in "
        "six-month-redeterminations-scheduled-from-first-quarter-after-2026. It names two groups. The first is "
        "individuals enrolled under SSA 1902(a)(10)(A)(i)(VIII), in "
        "six-month-redeterminations-for-adult-group-enrollees. The second is individuals described in SSA "
        "1902(a)(10)(A)(i)(VIII) who are otherwise enrolled under a waiver of the State plan, in "
        "six-month-redeterminations-for-adult-group-under-whole-group-waiver. That waiver provides coverage equivalent "
        "to minimum essential coverage (MEC) to all individuals SSA 1902(a)(10)(A)(i)(VIII) describes. For "
        "this clause a State is 1 of the 50 States or the District of Columbia, in "
        "six-month-redeterminations-apply-in-the-50-states-and-dc. The exemption in clause (ii) is for certain "
        "American Indians and Alaska Natives. It is "
        "six-month-renewals-do-not-apply-to-exempt-american-indians-and-alaska-natives, on the page on notices of "
        "noncompliance and fair hearings. The preamble reminds States that most of the "
        "population required to demonstrate community engagement is also subject to the new 6-month renewal "
        "requirement. It dates this from January 1, 2027, in "
        "most-subject-to-community-engagement-also-renewed-every-6-months. 42 CFR 435.916(a)(1), as the interim final "
        "rule reprints it, speaks of Medicaid beneficiaries whose financial eligibility is determined using MAGI-based "
        "income. MAGI-based income is income based on modified adjusted gross income (MAGI). That paragraph says their "
        "eligibility must be renewed once every 12 months, and no more frequently than once every 12 months, except as "
        "its paragraph (d) provides. Which governs how often eligibility is renewed for the adult expansion group from "
        "2027 is an open question. The two conflict. Whichever governs, a renewal form or notice from the agency "
        "is answered by the date printed on it. The agency is the one to ask.\n\n"
        "The rule has eligibility made effective no later than the third month before the month of application, where "
        "its conditions are met. That is eligibility-effective-up-to-third-month-before-application, on the page on "
        "which months are checked. The statute's change applies where eligibility is based on an application made on "
        "or after one day, in section-71112-applies-to-applications-from-first-quarter-after-2026. That day is the "
        "first day of the first quarter that begins after December 31, 2026. For such an application, it makes "
        "assistance available to a person determined eligible and enrolled under SSA 1902(a)(10)(A)(i)(VIII), in "
        "adult-group-retroactive-coverage-from-month-before-application. That assistance is for care and services "
        "furnished in or after the month before the month of application, with a condition. The change also makes "
        "assistance available to everyone else determined eligible, in "
        "others-retroactive-coverage-from-second-month-before-application. For them it is for care and services "
        "furnished in or after the second month before the month of application, with that condition. The condition is "
        "that the person was, or upon application would have been, eligible when the care and services were furnished. "
        "Section 71112 makes the same change to the definition of medical assistance, in "
        "medical-assistance-defined-with-shortened-retroactive-months. For an applicant from 2027, which governs how "
        "far back eligibility reaches, the rule or the statute, is an open question. The two conflict.\n\n"
        "CMS's informational bulletin of November 18, 2026 says states must implement the statute's change. It says "
        "CMS intends to propose changes to 42 CFR 435.915 to align it with the statute. It also says what CMS "
        "anticipates if a final rule is not effective before January 1, 2027. In that case, CMS anticipates it would "
        "not take enforcement action against some states, in "
        "states-must-apply-shortened-retroactive-months-before-section-435-915-changes. They are states that applied "
        "the implementing policies discussed in the bulletin's deck. The "
        "bulletin is guidance and amends neither text. So it narrows the question of which governs and does not settle "
        "it. It has a State decide from the month of application whether 1 or 2 months of retroactive eligibility "
        "apply. The State uses the person's eligibility status and group in that month, in "
        "one-or-two-retroactive-months-set-by-status-in-month-of-application. SSA 1902(a)(34)(A), which gives the "
        "month before, uses the word enrolled. The bulletin reads enrolled as granted an eligibility period for "
        "coverage going forward, based on eligibility in the month of application, in "
        "enrolled-in-adult-group-means-granted-a-prospective-eligibility-period. SSA 1902(a)(34)(B) gives the second "
        "month before. The bulletin reads (B) as reaching a person not eligible for coverage going forward based on "
        "their eligibility in the month of application. That person is one for whom retroactive eligibility applies, "
        "in two-retroactive-months-for-applicants-not-eligible-prospectively. It also reads (B) as reaching a "
        "population eligible only under a section 1115 demonstration's expenditure authority, unless the demonstration "
        "expressly makes it not applicable, in section-1115-only-populations-get-two-retroactive-months. One open "
        "question asks how far back Medicaid reaches from 2027 for a person described in SSA 1902(a)(10)(A)(i)(VIII) "
        "who is enrolled under a section 1115 demonstration. Is it the month before the month of application, or the "
        "second month before? The bulletin's reading narrows that question and does not answer it. A State that waives "
        "retroactive eligibility through a section 1115 demonstration is not newly required to begin providing it, in "
        "demonstration-waiving-retroactive-coverage-need-not-start-it. Whether 1 month or 2, medical assistance for "
        "care and services furnished in those months has a condition. It is available only if the person was, or upon "
        "application would have been, eligible when they were furnished.\n\n"
        "The bulletin also speaks of the months of retroactive eligibility. CMS does not read the requirement as "
        "applying in one case. That is when a State determines whether a person is eligible for coverage in those "
        "months. CMS's reason is that the statute requires a showing of community engagement only at two points. One "
        "is at application. The other is between one determination or redetermination and the next regularly scheduled "
        "one. Where a State elects more frequent verifications, it is between those, in "
        "community-engagement-not-assessed-for-retroactive-months. The months an applicant shows at application can be "
        "the same calendar months as the retroactive months. Those months are in "
        "applicant-shows-one-to-three-consecutive-months-before-application, on the page on which months are checked. "
        "The bulletin has that showing made as a condition of eligibility at application. It is not, in its "
        "reading, a condition of coverage in those months. The bulletin also speaks of a month in which an "
        "applicant filed an application but was found "
        "ineligible for any reason. It says retroactive eligibility would be prohibited for any such month, in "
        "no-retroactive-coverage-for-a-month-of-a-denied-application. The reasons include noncompliance with "
        "community engagement. Whether an applicant found ineligible for failing to show community engagement has "
        "coverage for the months before the month of application is another open question. Whether a person was "
        "eligible in an earlier month, and whether they met the requirement, are the agency's determination.\n\n"
        "CMS's letter SMD 26-001 describes the two groups, whose financial eligibility is determined using MAGI "
        "methodologies. The first is almost all individuals enrolled under the state plan in the adult group, in "
        "six-month-renewals-for-almost-all-in-state-plan-adult-group. The second is almost all individuals described "
        "in SSA 1902(a)(10)(A)(i)(VIII) who are enrolled under a waiver of the state plan. That waiver provides "
        "coverage equivalent to MEC to all of them. This second group is generally persons enrolled only through a "
        "section 1115 demonstration that provides MEC to the entire adult group population, in "
        "six-month-renewals-under-demonstration-covering-whole-adult-group. The letter calls the two together the "
        "adult expansion group. It says 6-month renewals do not apply in a state that has not elected to cover all "
        "individuals described in SSA 1902(a)(10)(A)(i)(VIII). The election is to cover them through the state plan or "
        "a section 1115 demonstration that provides them with MEC. The letter also speaks of a state that does not "
        "cover the group under its state plan. If that state covers persons described in it only through a partial "
        "expansion under a section 1115 demonstration, those persons would not be subject to 6-month renewals, in "
        "no-six-month-renewals-where-adult-group-not-wholly-covered. States must continue renewals once every 12 "
        "months for the exempt American Indians and Alaska Natives and for other MAGI-based groups. For non-MAGI "
        "groups they must continue them at least once every 12 months, in other-groups-keep-renewals-every-12-months. "
        "Except for those exempt, 6-month renewals begin with renewals scheduled on or after January 1, 2027, in "
        "six-month-renewals-begin-with-renewals-scheduled-from-january-1-2027. Except for those exempt, they reach "
        "everyone enrolled in the adult expansion group, whether or not they are subject to community engagement, in "
        "six-month-renewals-whether-or-not-subject-to-community-engagement. CMS's letter SMD 26-006 says its hold "
        "harmless period applies only to the requirement at section 1902(xx)(1) of the Act and 42 CFR 435.559. That is "
        "the requirement to condition initial or continued eligibility on demonstration of community engagement, in "
        "hold-harmless-applies-only-to-conditioning-eligibility. The good faith effort exemption reaches the "
        "requirements of subsection (xx) of SSA 1902. In the interim final rule's words, it reaches 42 CFR 435.550 "
        "through 435.559 and 435.561 through 435.563, in cms-may-temporarily-exempt-a-state-showing-good-faith-effort. "
        "Both rows are on the page on which months are checked. Neither the period nor the exemption names SSA "
        "1902(e)(14)(L).\n\n"
        "The letter says 6-month renewals do not change the steps a State must take to complete a renewal, in "
        "renewal-steps-unchanged-by-six-month-renewals. A State begins by trying to renew eligibility from available, "
        "reliable information without contacting the person. That is an ex parte renewal. When it cannot renew that "
        "way, it sends a prepopulated renewal form and asks for the information it needs. It gives at least 30 days to "
        "return the form and that information, in renewal-begins-ex-parte-then-form-with-30-days-to-return. CMS "
        "reminds states that they generally must complete a renewal by the end of the person's eligibility period, in "
        "renewal-completed-by-end-of-eligibility-period.\n\n"
        "The letter speaks of a person who applies and whose effective date of coverage in the adult expansion group "
        "is on or after January 1, 2027. For that person, the letter has the state provide a 6-month eligibility "
        "period that starts on that date. The state plan sets the date as the date of application or the first day of "
        "the month of application. The letter does not count any months of retroactive coverage before that date as "
        "part of the 6-month eligibility period, in "
        "applicants-from-2027-get-6-month-eligibility-period-from-effective-date. The letter "
        "gives a State two paths for people already enrolled in a 12-month eligibility period in the adult expansion "
        "group on January 1, 2027. These are people whose annual renewals have already been scheduled to occur in "
        "2027. The paths are reschedule-2027-renewals-to-six-months and keep-scheduled-2027-renewals, on the page on "
        "notices of noncompliance and fair hearings. Under both, CMS reads \"scheduled\" as the date the state "
        "initiates the renewal, in scheduled-means-when-the-state-initiates-the-renewal. That reading sits beside the "
        "preamble's reading of when a renewal is initiated, in renewal-initiated-when-ex-parte-review-begins. The "
        "letter does not say a renewal is initiated when the ex parte check begins. The letter's passages differ for a "
        "person in the adult expansion group whose renewal is initiated before January 1, 2027 and completed on or "
        "after it. Its page 4 says persons determined or redetermined eligible in either group on or after January 1, "
        "2027 will have their eligibility renewed every 6 months. That reaches such a person. Its reading of "
        "\"scheduled\" keys on the date renewals for the cohort are initiated, rather than the date a person's renewal "
        "is completed. That leaves such a person out. For such a person, whether the new eligibility period is 6 "
        "months or 12 is an open question, since the two passages conflict.\n\n"
        "In the letter's Example 2, on the first path, a person's eligibility period is May 1, 2026, to April 30, "
        "2027. Their renewal is initiated on January 4, 2027. If they continue to be eligible for the adult expansion "
        "group and meet all factors of eligibility, the state grants a 6-month eligibility period. That period is "
        "based on the date their eligibility is renewed, in "
        "first-path-6-month-period-granted-from-date-eligibility-is-renewed. On the first path, the date the new "
        "6-month period begins is an open question for a person whose 12-month period began more than 6 months before "
        "January 1, 2027. CMS's companion deck to the letter works Example 2 for one case. In that case, a renewal is "
        "initiated on January 1, 2027 and completed in February, with the person found eligible. That gives a new "
        "6-month period from March 1, 2027 through August 31, 2027, in "
        "first-path-example-renewal-completed-in-february-new-period-from-march-1. The deck states no rule for a "
        "renewal completed in another month, so the question stays open.\n\n"
        "In Example 5, on the second path, a person's eligibility period is August 1, 2026, through July 31, 2027. "
        "Their renewal is initiated on May 3, 2027, as already planned. The state determines they continue to be "
        "eligible for the adult expansion group and meet the community engagement requirements. It schedules the next "
        "renewal for January 31, 2028. The letter says that date is 6 months after the new eligibility period begins "
        "on August 1, 2027, in second-path-next-renewal-scheduled-6-months-after-new-period-begins.\n\n"
        "Members of one household may have different eligibility periods. A state may neither shorten nor extend a "
        "person's period to align renewal dates across the household in a manner inconsistent with what the letter "
        "lists, in household-members-keep-individual-eligibility-periods-at-renewal. It lists section 1902(e)(14)(L) "
        "of the Act, 42 CFR 435.916(a) (2023), and a state's election under section 1902(e)(8) of the Act and 42 CFR "
        "435.916(b) (2023).\n\n"
        "At renewal a state must consider all bases of eligibility before finding a person ineligible. It must account "
        "for the factors of any group the person may be eligible for. Those include compliance with or exception from "
        "community engagement requirements, if applicable. It must apply the new group's eligibility period, in "
        "all-bases-considered-at-renewal-and-new-group-period-applies. A state must notify a person found eligible for "
        "a different group of the decision. For a move from a group with a 12-month eligibility period to one with a "
        "6-month period, the state must also give at least 10 days' advance notice. The notice comes with fair hearing "
        "rights. The letter asks for both because CMS considers the move a reduction in eligibility, and so an action "
        "under 42 CFR 431.201, in move-from-12-month-to-6-month-group-needs-advance-notice. In the letter's Example 6, "
        "a person is in the group for pregnant women. Their 12-month extended postpartum coverage ends May 31, 2027. "
        "At a renewal initiated March 1, 2027, the state first evaluates all factors of eligibility, including "
        "compliance with or exception from community engagement requirements as applicable. The state then finds them "
        "eligible for the adult expansion group. The state gives at least 10 days' advance notice and fair hearing "
        "rights before the change takes effect. It renews their eligibility for 6 months, June 1, 2027, through "
        "November 30, 2027, in postpartum-move-to-adult-group-notice-before-effective-date-then-6-months.\n\n"
        "Say a person did not answer a question needed only to recertify eligibility for SNAP. A state may not delay "
        "completing their Medicaid renewal because of that. SNAP is the Supplemental Nutrition Assistance Program, "
        "also called food stamps. A renewal form for several benefits must make clear which questions must be answered "
        "to renew Medicaid. It must also make clear what information must be provided to renew Medicaid, in "
        "medicaid-renewal-not-delayed-for-snap-only-question.\n\n"
        "The letter says states should make every effort now to keep application and renewal processing timely, in "
        "states-should-keep-applications-and-renewals-timely. They should also make every effort now to keep fair "
        "hearing request processing timely and plan for enough capacity for more requests, in "
        "states-should-keep-fair-hearing-requests-timely. States that cover the adult group in their state plan must "
        "submit a state plan amendment through the CMS system the letter calls MACPro. The amendment attests that they "
        "will conduct redeterminations once every 6 months. CMS is developing a MACPro reviewable unit so that states "
        "may submit it no later than March 31, 2027. That is to ensure compliance by January 1, 2027, in "
        "state-plan-amendment-for-six-month-renewals-by-march-31-2027. The March 31, 2027 date is one for States, not "
        "one a person meets. SSA 1902(e)(14)(L)(i) names no state plan amendment. It reaches redeterminations "
        "scheduled on or after the first day of the first quarter that begins after December 31, 2026. The letter's "
        "date is to ensure compliance by January 1, 2027. So neither makes renewals every 6 months wait for the "
        "amendment. That is the row's reading of their words. Whether a person is in the adult expansion group or "
        "exempt from renewals every 6 months is the agency's determination. The agency also determines when their "
        "renewal is scheduled and how long their eligibility period runs."
    ),
    "income-and-seasonal-work": (
        "This page holds the ways of meeting the Medicaid work requirements, also called community engagement, for a "
        "month by income, in 42 CFR 435.552. One is a monthly income of at least the applicable Federal minimum wage "
        "times 80 hours. It is under § 435.552(a)(6) and (f)(1), in "
        "monthly-income-at-least-minimum-wage-times-80-hours and "
        "monthly-income-at-least-federal-minimum-wage-times-80-hours. The other is for a seasonal worker. It is an "
        "average monthly income over the preceding 6 months of at least the same amount. It is under (a)(7) and "
        "(g)(1), in seasonal-worker-average-monthly-income-at-least-minimum-wage-times-80-hours and "
        "seasonal-worker-average-income-at-least-federal-minimum-wage-times-80-hours. The page also holds how the "
        "agency determines the monthly income and the average, under (f)(2) and (g)(2). It also holds the budget "
        "periods and the reasonably predictable changes of 42 CFR 435.603(h)(1) to (h)(3). It holds counting a monthly "
        "income below the threshold as hours of work, under § 435.552(e)(2). And it holds how the preamble reads these "
        "rules. The other ways of meeting the requirement for a month are on the page on work, community service, work "
        "programs and school. So is how activities are added together.\n\n"
        "The rate is $7.25 an hour, in federal-minimum-wage-7-25-an-hour. The preamble reads the applicable minimum "
        "wage as the Federal minimum wage in effect when a State applies the threshold, in "
        "applicable-minimum-wage-is-federal-rate-in-effect-when-applied. It says States may not use a tipped wage or a "
        "State minimum wage in its place. It also says the lower wage for workers under 20 in their first 90 days of "
        "employment is not used. These are in no-tipped-wage-for-the-income-threshold, "
        "no-state-minimum-wage-for-the-income-threshold and no-youth-introductory-wage-for-the-income-threshold. The "
        "preamble gives the threshold in 2026 as $7.25 times 80 hours, $580. That is its own arithmetic from the rate, "
        "and it changes when the rate does.\n\n"
        "A seasonal worker is a worker who performs labor or services on a seasonal basis as defined by the Secretary "
        "of Labor, in seasonal-worker-defined. It includes workers covered by 29 CFR 500.20(s)(1) and retail workers "
        "employed exclusively during holiday seasons. What § 500.20(s)(1) says of labor performed on a seasonal basis "
        "is in seasonal-basis-defined. Neither sets a number of months. Whether a worker outside agriculture and "
        "holiday retail whose work comes only at certain seasons is a seasonal worker under 26 U.S.C. 45R(d)(5)(B) is "
        "an open question.\n\n"
        "The agency must determine the monthly income, and a seasonal worker's average monthly income, in "
        "monthly-income-determined-from-magi-based-household-income and "
        "seasonal-average-income-determined-from-magi-based-household-income. It uses the individual's MAGI-based "
        "income, for their MAGI-based household, as defined at 42 CFR 435.603. It applies that income to a month in "
        "the review period. The review period is the period the months a State requires must fall in. The preamble "
        "says monthly income is the same as the household income used for financial eligibility for Medicaid, in "
        "monthly-income-means-household-income-used-for-medicaid-eligibility. It says CMS considered counting only "
        "earned income and did not, in monthly-income-not-only-earned-income. Household income under MAGI means what § "
        "435.603(b), (d), (e) and (f) say of whose income counts and what counts as income. It also means what the "
        "sections of the Internal Revenue Code those paragraphs bring in say of the same. It is on the page on "
        "household income: whose income counts, and what counts as income. That page gives § 435.603(d)(1)'s general "
        "rule in household-income-is-sum-of-magi-based-income-of-household-members. The rows here that name MAGI-based "
        "income or the MAGI-based household take those words from § 435.603. They do not say what those words hold, "
        "and the rows on that page do. The rows here on the preamble's reading of household income give the general "
        "rule. § 435.603(d)(1) itself begins \"Except as provided in paragraphs (d)(2) through (d)(4) of this "
        "section\". So some household members' income is left out, and some income may be added or an amount "
        "subtracted. The rows here do not say this, and the rows on that page do.\n\n"
        "Which income is used for a month turns on choices the State makes under § 435.603(h). Financial eligibility "
        "for an applicant must be based on current monthly household income and family size, in "
        "applicants-budget-period-current-monthly-household-income. So must that of others not receiving Medicaid "
        "benefits when eligibility is determined. For a current beneficiary, a State may elect in "
        "its State plan between two bases, in current-beneficiaries-budget-period-current-monthly-or-projected-annual. "
        "One is current monthly household income. The other is projected annual household income for the remainder of "
        "the current calendar year. The preamble applies current monthly household income to each month of the review "
        "period the State evaluates, in monthly-income-taken-for-each-month-of-the-review-period. Which income is used "
        "for a month assessed for community engagement, in a State that bases a current beneficiary's eligibility on "
        "projected annual household income, is an open question. A State may adopt a reasonable method to include a "
        "prorated portion of reasonably predictable future income, in "
        "budget-period-may-include-reasonably-predictable-future-income. The preamble speaks of a State with such a "
        "methodology for seasonal workers. There, it says the prorated total will effectively be the monthly income "
        "used, in prorated-income-is-the-monthly-income-for-seasonal-workers-where-elected. In a State without one, it "
        "says the State uses the average income over 6 months, in "
        "seasonal-average-is-the-6-months-before-the-month-assessed. Those are the 6 months preceding the month of the "
        "review period it is assessing. In a State without one, it says the State takes "
        "that average at renewal for each month assessed, in "
        "seasonal-average-at-renewal-taken-for-each-month-assessed. In a State with such a methodology, two incomes "
        "can differ. One is the prorated income of a month assessed. The other is the average of the prorated incomes "
        "of the 6 months before it. In such a State, where the two differ or the methodology does not reach a "
        "seasonal worker's income, which income is theirs for the month assessed is an open question.\n\n"
        "Under § 435.552(e)(2), the hours for work, community service and a work program must be determined "
        "separately. Each is based on the time spent on that activity in the month, in "
        "work-service-and-program-hours-determined-separately. The agency may calculate the hours for work from the "
        "monthly income on two conditions, in income-below-threshold-may-be-counted-as-work-hours. One is that the "
        "monthly income is below the minimum wage times 80 hours. The other is that the agency does not have "
        "documentation of the number of hours worked. If it does calculate them, it must use a reasonable method to "
        "allocate work hours between members of the household. It must divide the monthly income by the Federal "
        "minimum wage, in income-as-work-hours-is-income-divided-by-federal-minimum-wage. In the preamble's example, "
        "$380 a month is credited as 52 hours of work, in "
        "income-credited-as-work-hours-combined-with-other-activities. The person would then need 28 more hours of "
        "community engagement activities. Whether those hours are rounded, and how, is an open question. The preamble "
        "says the option must only be used when two things are true, in "
        "income-as-hours-only-below-threshold-without-information-on-hours. The monthly income is below the minimum "
        "wage times 80 hours, and the State does not have information regarding the number of hours worked. § "
        "435.552(e)(2) says documentation where the preamble says information. Whether a State may calculate work "
        "hours from income when it has information on the hours a person worked but no documentation of them is "
        "another open question. Whether a person's monthly income or average monthly income meets the threshold is the "
        "agency's determination. The agency also determines whether a person is a seasonal worker and how many hours "
        "of work a person is credited from income."
    ),
    "household-income": (
        "This page holds household income under 42 CFR 435.603. It covers who is in a person's household. It covers "
        "whose income household income sums, and whose it leaves out. It covers what counts as income, what is left "
        "out of it, and who must file a tax return. It also holds the sections of the Internal Revenue Code that § "
        "435.603 brings in. 42 CFR 435.552(f)(2) and (g)(2) bring § 435.603 into the Medicaid work requirements, also "
        "called community engagement. Under them, the agency determines the monthly income, and a seasonal worker's "
        "average monthly income. It determines both from the individual's MAGI-based income, for their MAGI-based "
        "household, as defined at 42 CFR 435.603. The income is applied to a month in the review period, in "
        "monthly-income-determined-from-magi-based-household-income and "
        "seasonal-average-income-determined-from-magi-based-household-income. Those rows are on the page on monthly "
        "income, income counted as work hours, and seasonal workers. So are the ways of meeting the requirement for a "
        "month by income, and the preamble's reading of household income. So are the budget periods of § "
        "435.603(h).\n\n"
        "Under § 435.603(b), child means a natural or biological, adopted or step child. Under (b), parent means a "
        "natural or biological, adopted or step parent, and sibling means a natural or biological, adopted, half or "
        "step sibling. Tax dependent has the meaning in 42 CFR 435.4. These are in magi-child-defined, "
        "magi-parent-defined, magi-sibling-defined and magi-tax-dependent-has-meaning-in-435-4. Family size is the "
        "number of persons counted as members of an individual's household. A pregnant woman's own family size counts "
        "her plus the number of children she is expected to deliver. In the family size of others in her household, "
        "she counts as either 1 or 2 persons or as herself plus the number of children she is expected to deliver. The "
        "State chooses which, in magi-family-size-defined. Except as § 435.603(d)(2) to (d)(4) provide, household "
        "income is the sum of the MAGI-based income of every individual included in the individual's household, in "
        "household-income-is-sum-of-magi-based-income-of-household-members. § 435.603(d)(2)(i) is on an individual who "
        "meets two conditions. They are included in the household of their natural, adopted or step parent. And they "
        "are not expected to be required to file a tax return under section 6012(a)(1) of the Internal Revenue Code. "
        "The test is for the taxable year in which eligibility for Medicaid is being determined. Such an individual's "
        "MAGI-based income is not included in household income, whether or not they file a tax return, in "
        "child-income-not-in-household-income-when-not-required-to-file. The paragraph names no age. The same test "
        "applies to a tax dependent other than a spouse or child, described in § 435.603(f)(2)(i). If they are not "
        "expected to be required to file, their MAGI-based income is not included in the household income of the "
        "taxpayer, in tax-dependent-income-not-in-taxpayer-household-income-when-not-required-to-file. At State "
        "option, household income may also include cash support provided by the person claiming such a tax dependent. "
        "It may include only support that is actually available and exceeds nominal amounts, in "
        "cash-support-from-claiming-taxpayer-in-household-income-at-state-option. What amount is nominal is an open "
        "question. Under § 435.603(d)(4), a State must subtract an amount equivalent to 5 percentage points of the "
        "Federal poverty level. The amount is for the applicable family size, in "
        "five-percentage-points-of-fpl-subtracted-for-highest-income-standard-group. The State does so only to "
        "determine eligibility under the eligibility group with the highest income standard using MAGI-based "
        "methodologies. It does not do so to determine eligibility for a particular eligibility group. Whether the "
        "subtraction applies to the monthly income tested for community engagement is an open question.\n\n"
        "MAGI-based income is income calculated using the same financial methodologies used to determine modified "
        "adjusted gross income. That is modified adjusted gross income as defined in section 36B(d)(2)(B) of the "
        "Internal Revenue Code. § 435.603(e) makes exceptions to those methodologies, in "
        "magi-based-income-calculated-by-36b-modified-adjusted-gross-income-methods. An amount received as a lump sum "
        "is counted as income only in the month received, in lump-sum-counted-as-income-only-in-month-received. What a "
        "lump sum is, and what a reservation and near mean in § 435.603(e)(3)(iv)(A), is an open question. "
        "Scholarships, awards or fellowship grants used for education purposes and not for living expenses are "
        "excluded from income, in education-scholarships-awards-and-fellowships-excluded-from-income. How one used "
        "partly for education and partly for living expenses is counted is another open question. Two sources conflict "
        "here, and the sources are also silent. § 435.603(e) counts income by the methodologies of modified adjusted "
        "gross income. Its exceptions do not name parent mentor compensation. SSA 1902(e)(14)(J), by contrast, "
        "disregards a nominal amount of parent mentor compensation. § 435.603(e)(1) counts an amount received as a "
        "lump sum only in the month received. Against that, SSA 1902(e)(14)(K)(i)(II) to (IV) reach qualified lottery "
        "winnings and qualified lump sum income from gambling, at or above an amount (K) sets. They have a State count "
        "that income in equal monthly installments over a period of months. (J) and (K) speak of determining income "
        "eligibility. No stored source says whether that reaches the income tested under § 435.552(f)(2) and (g)(2). "
        "Which governs the MAGI-based income tested for community engagement is an open question, and this page picks "
        "no side.\n\n"
        "§ 435.603(e)(3) is headed American Indian/Alaska Native exceptions. Under it, the 8 rows in the group on "
        "those exceptions each leave a kind of distribution, payment or assistance out of income. The first leaves out "
        "distributions from Alaska Native Corporations and Settlement Trusts, in "
        "alaska-native-corporation-and-settlement-trust-distributions-excluded. The last leaves out student financial "
        "assistance provided under the Bureau of Indian Affairs education programs, in "
        "bureau-of-indian-affairs-student-financial-assistance-excluded. Whether these exceptions leave income out for "
        "anyone who receives it, or only for American Indians and Alaska Natives, is an open question. No row picks an "
        "answer. The preamble of the 2012 final rule that wrote (e)(3) calls its items types of income received by "
        "American Indians and Alaska Natives. It does not say whether they are excluded for a person who receives them "
        "and is not one. So it narrows the question and does not answer it. Which conditions property must meet for "
        "distributions from it to be excluded under § 435.603(e)(3)(ii) is another open question.\n\n"
        "Who is in a person's household is set by § 435.603(f). § 435.603(f)(1) is on an individual who expects to "
        "file a tax return. The return is for the taxable year in which an initial determination or renewal of "
        "eligibility is being made. The paragraph applies where that individual also does not expect to be claimed as "
        "a tax dependent by another taxpayer. For that individual, the household is the taxpayer and, subject to § "
        "435.603(f)(5), all persons they expect to claim as a tax dependent, in "
        "household-of-taxpayer-not-claimed-as-tax-dependent. Take an individual who expects to be claimed as a tax "
        "dependent by another taxpayer. Their household is the household of the taxpayer claiming them, in "
        "household-of-individual-claimed-as-tax-dependent-is-claiming-taxpayers, except in three cases. The first is "
        "an individual other than a spouse or child, in "
        "tax-dependent-other-than-spouse-or-child-household-under-nonfiler-rules. The second is an individual under "
        "the age the State specifies who expects to be claimed by one parent. That individual is living with both "
        "parents, and the parents do not expect to file a joint tax return, in "
        "child-claimed-by-one-parent-of-parents-not-filing-jointly-household-under-nonfiler-rules. The third is an "
        "individual under that age who expects to be claimed by a parent who is not the custodial parent, in "
        "child-claimed-by-non-custodial-parent-household-under-nonfiler-rules. A court order or binding separation, "
        "divorce or custody agreement establishing physical custody controls, in "
        "custody-order-or-binding-agreement-establishing-physical-custody-controls. Where there is none, or there is a "
        "shared custody agreement, the custodial parent is the parent with whom the child spends most nights, in "
        "custodial-parent-is-parent-with-whom-child-spends-most-nights.\n\n"
        "§ 435.603(f)(3) sets the household in those three cases. It also sets it for individuals who do not expect to "
        "file a Federal tax return and do not expect to be claimed as a tax dependent, in "
        "household-of-nonfiler-is-individual-and-relatives-living-with-them. The household is the individual and, if "
        "living with them, their spouse, in nonfiler-household-includes-spouse-living-with-individual. It also "
        "includes their children under the age the State specifies, if living with them, in "
        "nonfiler-household-includes-children-under-specified-age. For an individual under that age, it also includes "
        "their parents and siblings under that age, if living with them, in "
        "nonfiler-under-specified-age-household-includes-parents-and-siblings. The preamble of the 2012 final rule "
        "that wrote § 435.603(f)(3)(iii) reads the age as limiting the siblings (an inference). By that reading, the "
        "parents are in the household, in "
        "full-time-students-19-or-20-may-share-household-with-parents-and-siblings-under-19. The State elects the age "
        "in its State plan, from the two that household-rules-age-is-19-or-21-for-full-time-students-as-state-elects "
        "sets out. A married couple living together are each in the other spouse's household, in "
        "married-couple-living-together-each-in-other-spouses-household. That holds whether or not they expect to file "
        "a joint tax return. It also holds whether or not one expects to be claimed as a tax dependent by the other. "
        "Whether a spouse on a joint tax return who does not live with the individual is in the individual's household "
        "under § 435.603(f)(1) is an open question. § 435.603(f)(5) covers a taxpayer who files and is not claimed. It "
        "applies where, consistent with the procedures the State adopts, the taxpayer cannot reasonably establish that "
        "another individual is their tax dependent. The tax year is the one in which Medicaid is sought. Whether the "
        "other individual is in the taxpayer's household is then set by the rules for individuals who neither file nor "
        "are claimed, in taxpayer-unable-to-establish-tax-dependent-household-under-nonfiler-rules. § 435.603(f) "
        "leaves some of its words undefined, such as living with, married, spouse and most nights. What they mean is "
        "an open question. Whether a person is someone's tax dependent under 42 CFR 435.4 while the personal exemption "
        "amount is zero is another open question. For a month assessed that falls in an earlier taxable year than the "
        "determination, which taxable year § 435.603(d)(2) and (f) use is another open question.\n\n"
        "What counts as income comes from the Internal Revenue Code. Modified adjusted gross income is adjusted gross "
        "income increased by three amounts, in "
        "modified-adjusted-gross-income-is-adjusted-gross-income-increased-by-three-amounts. The first is any amount "
        "excluded from gross income under section 911. The second is any amount of interest received or accrued by the "
        "taxpayer during the taxable year which is exempt from tax. The third is the portion of the taxpayer's social "
        "security benefits not included in gross income under section 86 for the taxable year. Except as otherwise "
        "provided, gross income means all income from whatever source derived, in "
        "gross-income-is-all-income-from-whatever-source-derived. It includes but is not limited to compensation for "
        "services and gross income derived from business. It also includes interest, rents, dividends, annuities and "
        "pensions. The Treasury's regulation says wages, salaries, tips and bonuses, among other compensation, are "
        "income to the recipients unless excluded by law, in tips-are-income-to-the-recipient. Gross income includes "
        "unemployment compensation, in unemployment-compensation-is-in-gross-income. Unemployment compensation means "
        "any amount received under a law of the United States or of a State which is in the nature of unemployment "
        "compensation. A social security benefit is any amount received by the taxpayer by reason of entitlement to "
        "one of two benefits. One is a monthly benefit under title II of the Social Security Act. The other is a tier "
        "1 railroad retirement benefit, in "
        "social-security-benefit-is-title-ii-monthly-benefit-or-tier-1-railroad-retirement-benefit. Repayments reduce "
        "it, in social-security-benefits-reduced-by-repayments-during-year. It includes one part of a benefit under a "
        "workmen's compensation act, in "
        "workers-compensation-substituted-for-reduced-social-security-benefit-counts-as-one. That part equals the "
        "reduction the benefit causes in a social security benefit. Checks delivered before the end of the month they "
        "are issued for are deemed received in the next month, in "
        "early-delivered-social-security-check-deemed-received-in-next-month. Gross income does not include amounts "
        "received under workmen's compensation acts as compensation for personal injuries or sickness, with one "
        "exception, in workers-compensation-for-injury-or-sickness-not-in-gross-income. The exception is amounts "
        "attributable to, and not in excess of, deductions allowed under section 213 for any prior taxable year. CMS's "
        "guidance on MAGI lists common types of income that are not taxable, in "
        "cms-lists-ssi-workers-compensation-and-child-support-as-income-excluded-from-magi. They are supplemental "
        "security income, Temporary Assistance to Needy Families and veterans' disability. They are also workers' "
        "compensation, child support, federal tax credits and cash assistance. It gives them as examples of income "
        "that is not considered taxable. It says such income is therefore excluded from MAGI. So the questions on "
        "supplemental security income and on child "
        "support received are answered. With 26 U.S.C. 104(a)(1), so is the question on a workers' compensation "
        "benefit beyond the part treated as a social security benefit. Gross income does not include the value of "
        "property acquired by gift, bequest, devise or inheritance. But the income from such property is not excluded, "
        "in gifts-and-inheritances-not-in-gross-income-but-income-from-them-is. An amount transferred by or for an "
        "employer to, or for the benefit of, an employee is not excluded as a gift, in "
        "employer-transfers-to-employee-not-excluded-as-gifts. The Code writes these rules for a taxable year. Whether "
        "income is counted for a month assessed in the month it is earned or in the month it is received is an open "
        "question. Whether pay a person elects to put before tax into a retirement plan or a cafeteria plan is counted "
        "is another open question.\n\n"
        "Whether a household member is expected to be required to file a tax return turns on section 6012(a)(1) of the "
        "Internal Revenue Code. The 10 rows of the group on who must file restate that section. A return must be made "
        "by every individual having for the taxable year gross income which equals or exceeds the exemption amount, in "
        "return-required-of-individual-with-gross-income-at-or-over-exemption-amount. An individual its clauses (i) to "
        "(iv) describe, whose gross income is less than the sums those clauses give, is excepted, in the rows after "
        "it. Which test and which amounts decide whether a person is required to file a tax return for a taxable year "
        "beginning in 2026 is an open question. The amounts the Internal Revenue Service publishes for each year are "
        "stored for 2026. This page states none. Who is in a person's household, and what their household income is, "
        "are the agency's determination. The agency also determines whether a household member is expected to be "
        "required to file a tax return. It also determines whether the income is enough to meet the requirement."
    ),
    # (Corrected 2026-12-19: paragraph 10 said "Paragraph (e), on the electronic data service set up by the Secretary,
    # has no rows yet. Its rows will be on a later page, on the state's data sources and its verification plan. So will
    # the rows on the State's data sources under §§ 435.945 and 435.949 and on its verification plan. That page is
    # increment 2.6b's."; increment 2.6b, decision record 0027.)
    # (Corrected 2026-12-20: paragraph 10 said "The preamble on verifying each activity and each exclusion will be on a
    # later page, on how each activity and exclusion is verified. That page is increment 2.6d's."; increment 2.6d,
    # decision record 0027.)
    "how-the-state-verifies": (
        "This page holds how the State verifies three things for the Medicaid work requirements, also called community "
        "engagement. The first is that an applicable individual has demonstrated community engagement. An applicable "
        "individual is someone described in § 435.551(a) or (b) who is not a specified excluded individual as defined "
        "at § 435.554, in applicable-individual-defined. The second is that an applicable individual is deemed to have "
        "demonstrated it. A State must deem them to have done so for a month in which one of the mandatory exceptions "
        "of § 435.553 applies to them, in mandatory-exception-deemed-to-have-met-the-requirement-for-the-month. At "
        "State option, it may also deem them to have done so for certain months, in "
        "state-may-elect-the-short-term-hardship-exception. Those are months in which, for all or part of the month, "
        "they experience one of the hardship events of § 435.555(d). The third is that a person is a specified "
        "excluded individual. A person is one if they meet one of the categories listed in § 435.554(c), in "
        "specified-excluded-individual-meets-one-category. Community engagement is not a condition of eligibility for "
        "specified excluded individuals, in specified-excluded-individual-not-subject-to-community-engagement.\n\n"
        "The rules are in 42 CFR 435.557(a), (b) and (c), as the correction of June 29, 2026 prints them. Paragraph "
        "(a) defines period of enrollment and reliable information available to the State. Paragraph (b) has the State "
        "check that information before asking the person, identify its data sources and document them in its "
        "verification plan. It also says when the State must seek more from the person, what it may require, what it "
        "must accept, and from whom and how. Paragraph (c) sets the order of checks at application and renewal. The "
        "page also holds the preamble's reading of those paragraphs. It holds slides 32 to 34 of CMS's overview slide "
        "deck of July 27, 2026 on the interim final rule, too. And it holds the preamble's estimate of how many people "
        "due for renewal will need to provide information.\n\n"
        "The agency must set up processes to use reliable information available to the State to verify these things. "
        "It must do so before it asks the person for more information, in "
        "state-must-verify-from-reliable-information-before-asking-the-person. Reliable information available to the "
        "State means information necessary for determining eligibility to which the agency has access or should have "
        "access, in reliable-information-available-to-the-state-defined. It includes, but is not limited to, "
        "information from other State or local agencies, and payroll data. It includes what is in the State's "
        "eligibility system and in the person's case record. It also includes information from electronic data sources "
        "the agency has found to be effective, as documented in its verification plan. It includes information from "
        "Federal agencies and other data sources provided through the electronic service set up by the Secretary. It "
        "includes claims relevant to the person that were adjudicated in the preceding 12 months. They count whether "
        "paid, pended or denied. And it includes encounter data, as relevant to the person, for the preceding 12 "
        "months. These four are in the rows after it. The agency must identify data sources that provide reliable "
        "information. It must document its policies and procedures for verifying compliance. It does so in its "
        "verification plan under 42 CFR 435.945(j). It must ask for and use information from the data sources it "
        "identifies and documents. These are in state-must-identify-data-sources-of-reliable-information and the rows "
        "after it.\n\n"
        "At application and renewal, the State may not limit the reliable information it checks to specific "
        "activities, exceptions or exclusions. Take a person who appears to be an applicable individual. The State "
        "must keep checking until it verifies whether one of three things is true of them, in "
        "state-must-not-limit-reliable-information-checked-and-must-check-until-verified. Two are that the person has "
        "demonstrated community engagement or is deemed to have demonstrated it. The third is that they are a "
        "specified excluded individual. At application and renewal, the State must verify compliance or deemed "
        "compliance for the period specified at § 435.556. When it does, the agency must try to verify using all "
        "reliable information available to the State for all relevant months, in "
        "state-must-try-all-reliable-information-for-all-relevant-months-before-asking. It must do so before it asks "
        "the person for more information. The agency may ask the person for more only after checking all of that "
        "information, in "
        "state-may-ask-and-start-noncompliance-procedures-only-after-checking-all-reliable-information. Even then, it "
        "may ask only if it verified none of the three. Only then may it also start the noncompliance procedures under "
        "§ 435.558, as appropriate. At application and renewal, the agency must not require a person to provide "
        "documentation or other additional information unless one condition holds, in "
        "person-not-required-to-send-documentation-unless-reliable-information-could-not-verify. The condition is that "
        "information the agency needs could not be verified using reliable information available to the State. That "
        "includes when no reliable information is available to the State. It also includes when that information is "
        "not reasonably compatible with what "
        "was provided by or on behalf of the person. Say the agency has enough information to determine that a person "
        "qualifies as a specified excluded individual. In that case it must determine they are one, in "
        "state-must-apply-an-exclusion-whenever-it-has-sufficient-information. It must do "
        "so whether or not they also meet the requirement or the criteria for an exception.\n\n"
        "In Massachusetts v. Oz, D. Mass. 1:26-cv-12962, the court's memorandum upheld (a)(vii) and (a)(viii) against "
        "the States' objections. Those paragraphs are on claims and encounter data for the preceding 12 months. A "
        "ruling that upholds a provision changes no row. The memorandum describes them as limits for verifying medical "
        "frailty. But the definition's opening words reach every verification under §§ 435.550 through 435.563, and "
        "the rows pick no side on that description. Taylor v. Kennedy, D. Md. 1:26-cv-03705, still challenges the 12 "
        "months. The rows' Notes say where each suit stood at the docket check of December 14, 2026. Which date the 12 "
        "months of claims and encounter data count back from is an open question.\n\n"
        "Paragraph (b)(2) names two cases. In the first, there is no reliable information available to the State. In "
        "the second, that information is not reasonably compatible with what was provided by or on behalf of the "
        "person. In either, the agency must seek more information from the person, in "
        "state-must-seek-more-from-the-person-when-no-reliable-information-or-not-reasonably-compatible. The paragraph "
        "excepts verifying that a person is medically frail or otherwise has special medical needs, as defined at § "
        "435.554(c)(5). It is also subject to § 435.557(g)(1). Its exception, its condition and the two cases it names "
        "apply to each rule of paragraph (b)(2) that follows. What makes the State's reliable information reasonably "
        "compatible with what a person says under § 435.557, and whether the rule for income in § 435.952(c)(1) "
        "reaches hours, is an open question. Before January 1, 2028, the agency may require documentation or accept "
        "other information as provided in § 435.952(c), in "
        "before-2028-state-may-require-documentation-or-accept-other-information. The preamble says States may do so "
        "through December 31, 2027, in "
        "through-2027-state-may-require-documentation-or-accept-other-information-even-if-reasonably-available. It "
        "says they may do so even if documentation is reasonably available. "
        "Whether, before 2028, the limit on documentation in § 435.952(c)(2)(ii) reaches a State that requires "
        "documentation under § 435.557(b)(2)(i) is an open question. From January 1, 2028, the agency must require "
        "documentation whenever documentation is reasonably available, in "
        "from-2028-state-must-require-documentation-whenever-reasonably-available. What makes documentation reasonably "
        "available under § 435.557(b)(2) is an open question. The preamble gives examples of reasonably available "
        "documentation. They include paystubs, and transcripts or class schedules. They include a document from a "
        "community service organization that shows the hours a person volunteered. They also include a document from "
        "the Department of Veterans Affairs showing disability status. And they include approval notices from SNAP or "
        "TANF, in documentation-generally-reasonably-available-such-as-paystubs. When there is no reasonably available "
        "documentation, the agency must accept other information, in "
        "state-must-accept-other-information-when-no-documentation-is-reasonably-available. It may not deny or "
        "terminate eligibility solely for one reason, in "
        "no-denial-solely-for-lack-of-documentation-where-none-exists-or-is-reasonably-available. The reason is that "
        "the person is unable to produce documentation where none exists or is reasonably available. Read as printed, "
        "the word none is the subject of both verbs. So those words say where none exists or none is reasonably "
        "available. That is a reading. The row keeps the printed words. Whether a person's own statement is "
        "information other than documentation under § 435.557(b)(2), and whether it must be made under penalty of "
        "perjury, is an open question.\n\n"
        "The rows before-2028-state-may-require-documentation-or-accept-other-information, "
        "through-2027-state-may-require-documentation-or-accept-other-information-even-if-reasonably-available and "
        "cms-deck-says-chance-to-furnish-before-denial-and-self-declaration-before-2028 give that latitude until 2028. "
        "The preamble's passage on verifying the relationship to a dependent for the travel hardship of § "
        "435.555(d)(4) says that latitude runs through January 31, 2027. Until when a State may accept other "
        "information to verify a dependent's relationship for the travel hardship when documentation is reasonably "
        "available is an open question. This page picks no side.\n\n"
        "Take a case where the agency ends or denies eligibility based on reliable information available to the State. "
        "Before it does, it must comply with §§ 435.558 and 435.952(d), in "
        "person-must-have-chance-to-furnish-information-before-denial-on-reliable-information. It must also give a "
        "person the chance to furnish the information and documentation required to verify their status. That is their "
        "compliance, deemed compliance or specified excluded individual status. It must accept information and "
        "documentation from the individuals and via the modalities specified at § 435.907(a), in "
        "state-must-accept-information-from-the-individuals-and-by-the-modalities-of-the-application. The preamble "
        "says the State must allow these people to send any required information, in "
        "who-may-submit-information-and-how. They are the person, and an adult who is in the person's household, as "
        "defined in § 435.603(f). They are also an adult who is in the person's family, as defined in section "
        "36B(d)(1) of the Internal Revenue Code. And they are an authorized representative. If the person is "
        "incapacitated, someone acting responsibly for them may send it too. All these people may use any of the "
        "ways through which "
        "States must accept applications. These include online, by phone, by mail, in person or via other commonly "
        "available electronic means.\n\n"
        "The preamble gives an estimate, in "
        "burden-estimate-56-percent-due-for-renewal-verified-ex-parte-and-8-8-million-provide-information. It rests on "
        "State-reported renewal data from calendar year 2025. It estimates that about 20 million applicable "
        "individuals will be due for renewal. It estimates that about 56% of them will have their compliance with, or "
        "exception or exclusion from, the requirement verified ex parte. It estimates that the remaining 44%, or 8.8 "
        "million beneficiaries, will need to provide information to the State. The estimate is for applicable "
        "individuals due for renewal, not for applicants. It is a count across States, not a statement about any one "
        "person.\n\n"
        "The rest of § 435.557 is on other pages. Paragraph (d), on checks between renewals, is on the page on which "
        "months are checked, starting at state-may-check-more-often-than-each-renewal. Paragraph (f), on verifying "
        "medical frailty, is on the page on people who are medically frail, starting at "
        "frailty-verified-first-from-reliable-information. Paragraph (g), on verifying exceptions, is on the page on "
        "exceptions for a month, starting at mandatory-exception-verified-as-paragraph-b2-says. Paragraph (e), on the "
        "electronic data service set up by the Secretary, is on the page on the state's data sources and its "
        "verification plan. It starts at "
        "state-must-obtain-community-engagement-information-through-the-secretarys-electronic-service. That page also "
        "holds the State's data sources under §§ 435.945 and 435.949, and its verification plan. The rules of 42 CFR "
        "435.952 on what a person may be asked for are on the page on what a person may be asked for. They start at "
        "state-must-determine-or-renew-eligibility-on-reasonably-compatible-information. Most of the preamble on "
        "verifying each activity and each exclusion is on the page on how each activity and exclusion is verified. It "
        "starts at state-must-try-income-data-sources-for-work-hours-before-asking-the-person. The rows here name § "
        "435.952 in their rules only where their paragraphs do, "
        "quote it in their notes, and state no rule of it.\n\n"
        "Whether the State's information shows that a person met the requirement is the agency's determination. The "
        "agency also determines whether that information shows they were deemed to have met it. It determines whether "
        "the information shows they are a specified excluded individual. It determines whether that information is "
        "reasonably compatible with what the person said. It also determines whether documentation is reasonably "
        "available to them. And it determines whether what they send is enough. Some rules turn on a choice the State "
        "makes. One is which data sources it finds effective. Another is whether it requires documentation or accepts "
        "other information before 2028. Where a rule turns on such a choice, the row's State election says so."
    ),
    # (Corrected 2026-12-19: paragraph 12 said "will be on a later page. That page is on the state's data sources and
    # its verification plan."; increment 2.6b, decision record 0027.)
    # (Corrected 2026-12-20: paragraph 12 said "The interim final rule's preamble on verifying each activity and each
    # exclusion will be on a later page. That page is on how each activity and exclusion is verified."; increment 2.6d,
    # decision record 0027.)
    "what-a-person-may-be-asked-for": (
        "This page holds the rules on what a person may be asked for when the State verifies Medicaid eligibility. "
        "They are in 42 CFR 435.952(b), (c) and (d). The page also holds § 435.948, on financial information the "
        "agency must request from other agencies and programs. It holds § 435.956(e), on pregnancy, and (f), on date "
        "of birth and household. It holds the preamble of the 2012 final rule on those sections. It also holds CMS's "
        "Medicaid and CHIP FAQ 93181, on which eligibility factors a State may accept an individual's own attestation "
        "for. And it holds FAQ 91841, on how a State may verify former foster care status. As eCFR serves § 435.952(b) "
        "and (c), they print \"§ or 435.956\". That is a misprint, and the rows quote it as printed.\n\n"
        "These rules are for Medicaid eligibility in general. They were written in 2012 and amended since. Their "
        "stored text does not name the community engagement requirement. The requirement brings in paragraphs of § "
        "435.952 through 42 CFR 435.557, as the rows' notes say. Before January 1, 2028, the agency may require "
        "documentation or accept other information as provided in § 435.952(c), in "
        "before-2028-state-may-require-documentation-or-accept-other-information. Before terminating or denying "
        "eligibility based on reliable information available to the State, the agency must comply with §§ 435.558 and "
        "435.952(d), in person-must-have-chance-to-furnish-information-before-denial-on-reliable-information. Both "
        "rows are on the page on how the State verifies. Section 435.952(c) names §§ 435.948, 435.949 and 435.956. The "
        "stored sources read here do not say how far § 435.952(b), § 435.948 and § 435.956 reach the requirement "
        "beyond what § 435.952(c) brings in. The rows pick no side.\n\n"
        "Say information is provided by or on behalf of an individual. If it is reasonably compatible with information "
        "obtained by the agency, the agency must determine or renew eligibility based on it. This is in "
        "state-must-determine-or-renew-eligibility-on-reasonably-compatible-information. Section 435.4 defines terms "
        "as used in part 435. It does not define reasonably compatible.\n\n"
        "A person must not be required to provide additional information or documentation unless at least one of two "
        "conditions holds. This is in "
        "no-request-for-more-unless-information-cannot-be-obtained-electronically-or-is-not-reasonably-compatible. The "
        "first is that some information cannot be obtained electronically. It is information needed by the agency in "
        "accordance with § 435.948, § 435.949, § or 435.956 (as printed). The second is that information obtained "
        "electronically is not reasonably compatible with what the person provided. The verification plan described in "
        "§ 435.945(j) provides when that is so. What was provided on the person's behalf counts too. Paragraph (c)(1) "
        "sets a rule for income information from an electronic data match, in "
        "income-or-resource-data-reasonably-compatible-if-both-on-the-same-side-of-the-standard. If one condition "
        "holds, it shall be considered reasonably compatible with income information provided by or on behalf of a "
        "person. The condition is that both are either above or at or below the applicable standard or other relevant "
        "threshold. The same rule holds for resource information. The 2012 preamble says Medicaid agencies will set "
        "forth their policies in verification plans, in "
        "verification-plan-sets-when-a-data-match-is-reasonably-compatible. It says those plans will include when the "
        "State considers a data match reasonably compatible. What makes the State's reliable information reasonably "
        "compatible with what a person says under § 435.557, and whether the rule for income in § 435.952(c)(1) "
        "reaches hours, is an open question.\n\n"
        "Take information provided by or on behalf of a person. Say it is not reasonably compatible with information "
        "obtained through an electronic data match. In that case, the agency must seek additional information from the "
        "person, in data-not-reasonably-compatible-agency-must-seek-additional-information-from-the-individual. That "
        "includes a statement which reasonably explains the discrepancy, in "
        "additional-information-may-be-a-statement-which-reasonably-explains-the-discrepancy. It also includes other "
        "information (which may include documentation), in "
        "other-information-may-include-documentation-only-where-electronic-data-not-available-and-match-not-effective. "
        "Documentation from the person is permitted only to the extent two things are true. Electronic data are not "
        "available, and establishing a data match would not be effective. The rule names factors to weigh in whether a "
        "match would be effective. They include administrative costs and the impact on program integrity.\n\n"
        "The agency must provide the individual a reasonable period to furnish any additional information required "
        "under paragraph (c), in agency-must-provide-a-reasonable-period-to-furnish-additional-information. The 2012 "
        "preamble speaks to this period's length, in "
        "state-retains-discretion-to-determine-the-length-of-the-reasonable-period-to-furnish-information. It says CMS "
        "is retaining the discretion afforded States to determine the length of this period. At application and "
        "renewal, whether the 30 days of 42 CFR 435.558 give that reasonable period is an open question.\n\n"
        "The agency must establish an exception for special circumstances. It permits, case by case, a person's own "
        "attestation for all eligibility criteria. It applies in two cases. One is when documentation does not exist "
        "at the time of application or renewal. The other is when it is not reasonably available. The rule gives "
        "examples. They are people who are homeless or have experienced domestic violence or a natural disaster. The "
        "exception does not apply if documentation is specifically required under title XI or XIX. The rules for "
        "verifying citizenship and immigration status are an example, in "
        "agency-must-permit-case-by-case-self-attestation-when-documentation-does-not-exist-or-is-not-reasonably-"
        "available. From 2028, whether § 435.952(c)(2) and (c)(3) govern what a State may ask for under § "
        "435.557(b)(2)(ii) and (iii) is an open question. Before 2028, whether the limit on documentation in § "
        "435.952(c)(2)(ii) reaches a State that requires documentation under § 435.557(b)(2)(i) is an open question. "
        "Whether a person's own statement is information other than documentation under § 435.557(b)(2), and whether "
        "it must be made under penalty of perjury, is an open question.\n\n"
        "The rule of § 435.952(d) is on information received under §§ 435.940 through 435.960, in "
        "no-denial-termination-or-reduction-unless-agency-sought-more-information-and-gave-notice-and-hearing-rights. "
        "The agency may not deny or terminate eligibility or reduce benefits for any person on the basis of it unless "
        "two things have happened. First, the agency has sought additional information from the person in accordance "
        "with paragraph (c). Second, it has provided proper notice and hearing rights to the person. It must have "
        "provided them in accordance with the subpart that holds those sections. It must also have done so in "
        "accordance with subpart E of part 431. The 2012 preamble speaks of information obtained through data matches, "
        "in no-denial-or-termination-on-data-matches-without-an-opportunity-to-validate-or-dispute. It says States may "
        "not deny or terminate eligibility based on it without providing the person with an opportunity to validate or "
        "dispute it. It also says § 435.952(d) does not preclude States from approving eligibility based "
        "on electronic data sources, in "
        "paragraph-d-covers-every-verification-rule-and-does-not-preclude-approval-on-electronic-data.\n\n"
        "The agency must request information relating to financial eligibility, in "
        "agency-must-request-financial-information-from-other-agencies-and-programs-to-the-extent-it-is-useful. It "
        "must request it from other agencies in the State and other States and Federal programs. It must do so to the "
        "extent the agency finds such information useful to verifying the financial eligibility of a person. The rows "
        "after it list that information. It includes information on wages, net earnings from self employment, unearned "
        "income and resources. Its sources include the State Wage Information "
        "Collection Agency (SWICA). They also include the Internal Revenue Service (IRS) and the Social Security "
        "Administration (SSA). It also includes information on eligibility or enrollment from the Supplemental "
        "Nutrition Assistance Program. The same goes for the State program funded under part A of title IV of the Act. "
        "It also goes for other insurance affordability programs. Some of this information may be available through "
        "the electronic service set up under § 435.949. To that extent, the agency must obtain it "
        "through that service, in "
        "financial-information-available-through-the-section-435-949-electronic-service-must-be-obtained-through-it. "
        "The 2012 preamble says a State may approve eligibility based on financial information the person attests to. "
        "It says the State may then follow up with data matching after enrollment. It says the State may instead "
        "conduct the match before finalizing the determination, in "
        "state-may-approve-on-self-attested-financial-information-and-match-after-enrollment-or-match-first. That is "
        "subject to timeliness standards set under § 435.912.\n\n"
        "The agency must accept an individual's own attestation of pregnancy unless the State has information that is "
        "not reasonably compatible with it. This is subject to the requirements of § 435.952, in "
        "agency-must-accept-self-attestation-of-pregnancy-unless-it-has-information-not-reasonably-compatible. The "
        "agency may verify date of birth and the individuals that comprise an individual's household, as defined in § "
        "435.603(f). It may do so in accordance with § 435.945(a), in "
        "agency-may-verify-date-of-birth-and-household-under-section-435-945a-or-other-reasonable-procedures. It may "
        "also do so through other reasonable verification procedures consistent with the requirements in § 435.952.\n\n"
        "CMS's FAQ 93181 is dated May 21, 2012. It says that an individual's own attestation is permitted for all "
        "factors of eligibility, except as required by law. The exceptions it names are citizenship and immigration "
        "status, in cms-faq-self-attestation-permitted-for-all-factors-of-eligibility-except-as-required-by-law. CMS's "
        "FAQ 91841 is dated December 27, 2013. It speaks of eligibility requirements that are not financial, other "
        "than citizenship and immigration status. It says States have broad flexibility under § 435.956 regarding "
        "verification of them. It says States may, for example, accept an individual's own attestation of former "
        "foster care status. They may also accept it for the enrollment in Medicaid required for eligibility under the "
        "group for former foster care children, in "
        "cms-faq-states-have-broad-flexibility-under-435-956-and-may-accept-self-attestation-of-former-foster-care-"
        "status.\n\n"
        "The rest of verification is on other pages. Section 435.557(a) to (c) is on the page on how the State "
        "verifies, starting at state-must-verify-from-reliable-information-before-asking-the-person. Those paragraphs "
        "are on reliable information available to the State and when the State must seek more from the person. They "
        "are also on what it may require and what it must accept, and the order of checks. The rows on § 435.557(e), "
        "on the State's data sources under §§ 435.945 and 435.949 and on its verification plan are on another page. "
        "That page is on the state's data sources and its verification plan, starting at "
        "state-must-obtain-community-engagement-information-through-the-secretarys-electronic-service. Most of the "
        "interim final rule's preamble on verifying each activity and each exclusion is on another page. That page is "
        "on how each activity and exclusion is verified, starting at "
        "state-must-try-income-data-sources-for-work-hours-before-asking-the-person. Where a row's note quotes that "
        "preamble, such as on pregnancy or "
        "former foster care status, the row states no rule of it.\n\n"
        "Whether information is reasonably compatible is the agency's determination. So is whether it can be obtained "
        "electronically. So is whether documentation exists or is reasonably available. So are whether an explanation "
        "is reasonable and whether a person's case falls within the exception for special circumstances. So are "
        "whether a period given to a person is reasonable and whether what a person sends is enough. Where a rule "
        "turns on a choice the State makes, the row's State election says so. Such choices include the circumstances "
        "its verification plan sets and the length of the reasonable period. Where the sources are silent, the rows' "
        "notes say so and pick no side."
    ),
    # (Corrected 2026-12-20: paragraph 20 said "The preamble on verifying each activity and each exclusion will be on a
    # later page, on how each activity and exclusion is verified. So will the supplement's lines for each factor and
    # CMS's functional requirements document. So will the bulletin's words on verifying the American Indian and Alaska
    # Native exclusion."; increment 2.6d, decision record 0027.)
    "state-data-sources-and-verification-plan": (
        "This page holds the State's data sources and its verification plan for the Medicaid work requirements, also "
        "called community engagement. Its rules are in 42 CFR 435.557(e), as the correction of June 29, 2026 prints "
        "it. They are also in 42 CFR 435.945 and 435.949, on verifying Medicaid eligibility in general. And they are "
        "in 42 CFR 438.58(b), as the interim final rule prints it, and 42 CFR 431.10(c)(2). The page also holds the "
        "preamble of the interim final rule, and of the 2012 final rule, on those sections. It holds a slide of CMS's "
        "overview slide deck of July 27, 2026, CMS's FAQ 93176 and CMS's bulletin of December 18, 2026. It holds CMS's "
        "verification plan supplement for community engagement, posted December 16, 2026. And it holds CMS's sample "
        "consent form and FAQs under the Family Educational Rights and Privacy Act, with 34 CFR 99.3, 99.5, 99.30, "
        "99.31(a)(11) and 99.37.\n\n"
        "Take information on compliance with, or exception or exclusion from, the requirement. To the extent it is "
        "available through the Secretary's electronic data service, the agency must obtain it there, except as § "
        "435.945(k) and § 435.557(e)(2) provide, in "
        "state-must-obtain-community-engagement-information-through-the-secretarys-electronic-service. It does so "
        "consistent with §§ 435.945 and 435.949. Say information from a new data source becomes available through that "
        "service. Say the source also holds reliable information relevant to verifying the requirement. Then the State "
        "must connect to it, in state-must-connect-to-a-new-data-source-on-the-secretarys-service-within-12-months. It "
        "may connect through the service, or directly or by an alternative source or mechanism if approved under § "
        "435.945(k). It must do so as soon as practicable, but no later than 12 months after the information first "
        "becomes available through the service. The stored sources do not say when information from any source first "
        "became available, and the rows give no date.\n\n"
        "The Secretary may determine that a State needs no waiver under § 435.945(k) to connect to a Federal data "
        "source in another way, in "
        "secretary-may-find-no-waiver-needed-for-a-direct-connection-to-a-federal-data-source. The other way is a "
        "direct connection or an alternative mechanism. The source is one that is accessible through the service. This "
        "is for verifying compliance or deemed compliance with, or exclusion from, the requirement. The Secretary may "
        "do so if it determines that the connection or mechanism is likely to meet the criteria in § 435.945(k). Say "
        "the State does not use the service for that source, and no such waiver is needed. Then it must set up the "
        "connection or mechanism within the same 12 months.\n\n"
        "Section 435.949 says the Secretary will set up an electronic service, in "
        "states-must-obtain-eligibility-information-through-the-secretarys-electronic-service. Through it, States may "
        "verify or obtain certain information from Federal agencies and other data sources. Say information related to "
        "Medicaid eligibility is available through it. To that extent, States must obtain it there, subject to subpart "
        "C of part 433 and except as § 435.945(k) provides. The preamble says the Federal Data Services Hub, operated "
        "by CMS, is an electronic service through which States can access data sources, in "
        "hub-operated-by-cms-is-expected-to-carry-community-engagement-data-sources. It says CMS expects to add "
        "sources for the requirement, such as the National Student Clearinghouse and the VA. It does not say that "
        "every source it names will become available.\n\n"
        "Except where the law requires other procedures, the agency may accept attestation, in "
        "agency-may-accept-attestation-except-where-the-law-requires-other-procedures. Citizenship and immigration "
        "status are such a case. What is attested is what the agency needs to know to determine whether a person is "
        "eligible for Medicaid. The agency may then ask for nothing more, documents included. It may come from the "
        "person or from others the rule names, such as someone acting responsibly for a minor. Whether a State may "
        "accept it as the other information of § 435.557(b)(2) is part of an open question. That question asks whether "
        "a person's own statement is information other than documentation, and whether it must be made under penalty "
        "of perjury. A line of CMS's supplement on family caregivers narrows it.\n\n"
        "CMS's bulletin of December 18, 2026 says agencies may accept a person's own declaration regarding Indian "
        "status at § 435.945, in "
        "cms-cib-says-agencies-may-accept-a-self-declaration-of-indian-status-under-section-435-945. It names no "
        "paragraph of that section. From January 1, 2028, the agency must require documentation whenever it is "
        "reasonably available, in from-2028-state-must-require-documentation-whenever-reasonably-available. The stored "
        "sources do not say how the bulletin's sentence sits with that rule. The rows pick no side.\n\n"
        "The agency must request and use information relevant to verifying a person's eligibility in accordance with "
        "§§ 435.948 through 435.956, in "
        "agency-must-request-and-use-information-in-accordance-with-sections-435-948-to-435-956. Before it asks "
        "another agency or program for information on a person under the subpart that holds § 435.945, it must tell "
        "the person, in agency-must-inform-the-individual-before-requesting-information-from-another-agency. It tells "
        "them it will obtain and use that information. The use is to verify income and eligibility, or for other "
        "purposes directly connected to the administration of the State plan. The 2012 preamble says beneficiaries "
        "cannot be asked to bear any of the costs of data matching, in "
        "beneficiaries-cannot-be-asked-to-bear-the-costs-of-data-matching. Paragraphs (c), (d), (e), (g), (h) and (i) "
        "of § 435.945 have no rows. None can change whether the requirement applies to a person, whether they meet it "
        "or what they must do.\n\n"
        "With the Secretary's approval, the agency may use other sources or another mechanism, if they meet certain "
        "tests, in agency-may-use-an-alternative-source-or-mechanism-with-the-secretarys-approval. The other sources "
        "take the place of those in § 435.948(a). The other mechanism takes the place of the service of § 435.949(a). "
        "The alternative must reduce the administrative costs and burdens on people and States. It must do so while "
        "maximizing accuracy and minimizing delay. It must meet the rules on how information is kept confidential, "
        "disclosed, maintained or used. And it must promote coordination with other insurance affordability programs. "
        "The 2012 preamble says States may seek that approval across the board or in specific circumstances, in "
        "states-may-seek-approval-for-alternative-sources-across-the-board-or-in-specific-circumstances. They describe "
        "those circumstances in their verification plans. The preamble says States need no approval to use data "
        "sources beyond those in § 435.948.\n\n"
        "The agency must develop, update and on request submit to the Secretary a verification plan, in "
        "agency-must-develop-and-on-request-submit-a-verification-plan-covering-community-engagement. The plan "
        "describes the policies and procedures it adopted to carry out § 435.557 and §§ 435.940 through 435.956. That "
        "is § 435.945(j), as the interim final rule amends it. The interim final rule's preamble says CMS added a "
        "supplement on community engagement to the MAGI verification plan, in "
        "preamble-says-verification-plan-supplement-describes-how-the-state-verifies-and-when-it-asks-the-person. It "
        "says States will be required to document and submit their plans to CMS. Those plans describe how the State "
        "will determine and verify compliance, exceptions and specified excluded individual status. They also describe "
        "its use of ex parte processes and reliable data sources, and when it will ask the person for information. "
        "CMS's FAQ 93176, of May 21, 2012, says verification plans will be public and available upon request, in "
        "cms-faq-says-verification-plans-will-be-public-and-available-upon-request-with-no-federal-approval-process. "
        "It says CMS is not setting up a Federal approval process.\n\n"
        "CMS's supplement has the State say, for each data source listed, whether it will use it and for which "
        "categories, in "
        "verification-plan-supplement-has-the-state-mark-when-each-data-source-is-used-and-how-often-after-enrollment. "
        "The State also marks whether it uses the source at application, at renewal and after enrollment. If it uses "
        "one after enrollment, it must also say how often. The supplement says States must not mark sources as used "
        "more often after enrollment to verify exclusions, which it says the statute does not permit. Where § "
        "435.557(a) requires a data source, the State should enter YES, unless it has not yet connected to it, in "
        "verification-plan-supplement-has-the-state-enter-yes-for-a-required-data-source-unless-not-yet-connected. "
        "That line sets no time to connect, and the row gives the 12 months of § 435.557(e)(1) as governing. The "
        "supplement says CMS will review and acknowledge each State's supplement. It does not call that an approval, "
        "and the rows pick no side on whether it and the FAQ describe one process.\n\n"
        "Say a State requires paper documentation when there is no data source, or the data are not reasonably "
        "compatible with what was provided by or for the person. The supplement has that State describe how it found "
        "that using an electronic data source was not effective, in "
        "verification-plan-supplement-state-requiring-paper-documentation-explains-why-electronic-data-not-effective. "
        "It says so in accordance with § 435.952(c), and its lines name no year. Whether, before 2028, the limit on "
        "documentation in § 435.952(c)(2)(ii) reaches a State that requires documentation under § 435.557(b)(2)(i) is "
        "an open question. The supplement narrows that question and does not answer it. The supplement is CMS's "
        "template and instructions for the verification plan a State submits, and names no author or date on its face. "
        "It is CMS's by its medicaid.gov address, and by its own words that CMS reviews and acknowledges each State's "
        "supplement. No stored source holds a State's completed plan.\n\n"
        "Under 34 CFR part 99, a parent's rights and consent pass to the student once the student becomes an eligible "
        "student, in rights-and-consent-of-parents-transfer-to-an-eligible-student. An eligible student is one who is "
        "18 or older, or who attends school beyond high school. CMS's sample says that, to verify compliance based on "
        "enrollment, only the eligible student can give permission to access their education records, in "
        "only-the-eligible-student-may-consent-to-a-national-student-clearinghouse-check. Other members of the "
        "household cannot give it, even if they may sign the application or renewal form for the student. The sample "
        "says the State must get the student's affirmative permission before it checks the Clearinghouse. It says a "
        "State cannot opt everyone in and have them opt out. A school may give out some information without consent, "
        "as the rows below on directory information say. So whether every such check needs that permission is an open "
        "question.\n\n"
        "Except as § 99.31 provides, a school needs written consent before it discloses information from a student's "
        "education records that identifies them, in "
        "consent-to-disclose-education-records-must-be-signed-dated-written-and-name-records-purpose-and-recipient. "
        "The parent or eligible student signs and dates it. It must name the records, the purpose and who may receive "
        "them. It may be electronic if it identifies and authenticates the person who gives it and shows their "
        "approval. The sample adds that a State using the Hub must tell the student their records will pass through "
        "it, in cms-ferpa-faq-says-consent-must-say-records-pass-through-the-hub-and-be-the-students-own. When records "
        "are disclosed with consent, the school must give a copy to the parent or eligible student who asks, in "
        "eligible-student-may-request-a-copy-of-education-records-disclosed-with-consent.\n\n"
        "The sample's FAQs say a recorded phone attestation, standing alone, is not that consent, in "
        "cms-ferpa-faq-says-a-recorded-phone-attestation-alone-is-not-consent. They say that for an application by "
        "phone, the student must complete the consent by an electronic confirmation after the call. The sample form "
        "says the student's permission lasts until they cancel it, in "
        "cms-ferpa-faq-says-a-student-may-cancel-consent-for-future-checks-only. The sample form tells the student "
        "they may cancel it at any time by writing to the State Medicaid agency. A State's own form may say otherwise. "
        "Cancelling stops future checks and does not undo checks already done. The sample says the State must also get "
        "the student's permission before it puts Clearinghouse enrollment data in a form or notice sent to another "
        "household member, in "
        "cms-ferpa-faq-says-school-information-goes-in-notices-to-other-household-members-only-with-permission.\n\n"
        "A school may disclose, without the consent of § 99.30, information it has designated as directory "
        "information, in "
        "school-may-disclose-designated-directory-information-including-enrollment-status-without-consent. It does so "
        "under the conditions of § 99.37. Directory information includes a student's enrollment status and dates of "
        "attendance, and not their social security number. A school may disclose it if it has given public notice, in "
        "directory-information-disclosure-requires-public-notice-and-opt-out-and-consent-if-identified-by-ssn. The "
        "notice says what it designates, that a parent or eligible student may refuse, and how long they have to say "
        "so in writing. If the notice limits disclosure to specific parties or purposes, the school must keep to it. "
        "If a social security number or other information that is not directory information is used to identify the "
        "student, the school needs the consent of § 99.30. The sample says the State needs the student's permission, "
        "and says nothing of directory information. Whether the Clearinghouse check can be such a disclosure, without "
        "the student's consent, is an open question. What a school designated, and whether a student opted out, are "
        "facts the school holds.\n\n"
        "The sample consent form and FAQs name no author or date on their face, and call themselves a sample. The "
        "file's metadata names \"CMCS DSG NSC/VBA Program Manager\" as its creator. The site that hosts it says the "
        "CMCS Data and Systems Group maintains it. HourKeep stores it as agency guidance, and each row that cites it "
        "gives this caveat in its note.\n\n"
        "The preamble names three kinds of plan: a managed care organization (MCO), a prepaid inpatient health plan "
        "(PIHP) and a prepaid ambulatory health plan (PAHP). A State may not use an MCO, PIHP, PAHP or other "
        "contractor to determine whether a beneficiary complies with the requirement, unless a condition holds, in "
        "state-may-not-use-an-mco-pihp-pahp-or-other-contractor-to-determine-compliance-unless-not-one-and-not-tied-to-"
        "one. The condition looks to an MCO, PIHP or PAHP responsible for covered services for those enrolled with it. "
        "Its contract with the State makes it responsible for providing or arranging for them. The entity must not be "
        "such a plan, and must have no direct or indirect financial relationship with one. The Medicaid agency may "
        "delegate eligibility determinations or fair hearings only to a government agency of one kind, in "
        "medicaid-agency-may-delegate-eligibility-determinations-only-to-a-government-agency-with-merit-personnel-"
        "standards. That kind keeps personnel standards on a merit basis. The preamble on § 438.58(b) reminds States "
        "of this rule. Whether a State may use a contractor that meets the condition to determine compliance, given "
        "that rule, is an open question.\n\n"
        "The preamble says States may elect to use their managed care plans for some tasks, in "
        "preamble-says-states-may-use-managed-care-plans-to-educate-enrollees-share-data-and-refer-to-work-programs. "
        "Plans could do outreach and teach enrollees about the requirement. They could share data they hold about "
        "enrollees with the State, to inform whether the requirement applies to them. They could refer enrollees to "
        "work programs at American Job Centers. Many such services cannot count in setting capitation rates. The "
        "payment a State makes a plan for each person enrolled with it is based on those rates. But the preamble says "
        "States cannot delegate to plans tasks unrelated to providing Medicaid-covered services, in "
        "preamble-says-states-cannot-delegate-to-plans-tracking-unrelated-to-covered-services-or-formal-notifications. "
        "Nor can they delegate other tasks that would be unreasonable to include in capitation rates. For example, "
        "they cannot have plans track or gather information not related to covered services. Collecting information on "
        "work, community service or education is such a task. The preamble gives it as an example of the first kind, "
        "tasks not related to covered services. Nor could States use their plans to issue formal notifications "
        "regarding noncompliance with the requirement. The preamble does not say whether those are notices of "
        "noncompliance under § 435.558.\n\n"
        "Slide 47 of CMS's overview deck says States may not use their managed care plans to determine beneficiary "
        "compliance, in "
        "cms-deck-says-no-prohibition-on-states-delegating-some-support-activities-to-managed-care-plans. It says the "
        "same of other contractors with direct or indirect financial relationships with plans. It also says there is "
        "no prohibition on States delegating some support activities to plans. It says this in fewer words than § "
        "438.58(b). Its row gives the regulation's words as governing.\n\n"
        "The rest of verification is on other pages. Section 435.557(a) to (c) is on the page on how the State "
        "verifies, starting at state-must-verify-from-reliable-information-before-asking-the-person. That page holds "
        "reliable information available to the State, and the data sources the State documents in its verification "
        "plan. Section 435.952(b) to (d), § 435.948 and § 435.956(e) and (f) are on the page on what a person may be "
        "asked for. It starts at state-must-determine-or-renew-eligibility-on-reasonably-compatible-information. Most "
        "of the preamble on verifying each activity and each exclusion is on the page on how each activity and "
        "exclusion is verified. It starts at "
        "state-must-try-income-data-sources-for-work-hours-before-asking-the-person. So are the supplement's lines for "
        "each factor and pages 7 and 8 of CMS's functional requirements document. So is slide 24 of the bulletin, on "
        "documents that could verify Indian status. The bulletin's other words on verifying the American Indian and "
        "Alaska Native exclusion are in the notes of "
        "state-must-verify-from-reliable-information-before-asking-the-person and american-indian-excluded. Where a "
        "row here quotes another page's row in its note, it states no rule of it.\n\n"
        "Whether a person met the requirement, was deemed to have met it or is excluded is the agency's determination. "
        "So is whether information on them is available through the service, and what it shows. So are whether a data "
        "source is effective and whether information verifies eligibility. So are whether a consent is valid and "
        "whether a check ran. So is whether an entity is an MCO, PIHP or PAHP, or has a direct or indirect financial "
        "relationship with one. Whether the Secretary approved a State's alternative source or mechanism, or found no "
        "waiver needed, is a fact CMS or the State holds.\n\n"
        "Many rules here turn on a choice the State makes. One is whether it seeks the Secretary's approval for an "
        "alternative source or mechanism. Others are which data sources it uses, when and how often. Others are "
        "whether it accepts attestation and, before 2028, whether it requires paper documentation. Others are whether "
        "it checks the Clearinghouse and how it seeks a student's consent. Still others are whether it delegates "
        "determinations or hearings, and how it uses its managed care plans. Where a rule turns on such a choice, the "
        "row's State election says so. What a State's verification plan says is a fact the State holds."
    ),
    "how-each-activity-and-exclusion-is-verified": (
        "This page holds how the State verifies each activity and each exclusion for the Medicaid work requirements, "
        "also called community engagement. Most of it is from the preamble of the interim final rule. The preamble is "
        "the part CMS printed before the rule's text, to explain it. This page has its section II.I.6, on verifying "
        "hours of work, community service, work programs and school. It has its section II.I.7, on verifying that a "
        "person is a specified excluded individual. That is a person the rule leaves out of the requirement. A few "
        "parts of those sections are on other pages, as a paragraph near the end says. The page also holds lines of "
        "CMS's verification plan supplement for community engagement, posted December 16, 2026. It holds pages 7 and 8 "
        "of CMS's Key Functional Requirements for Community Engagement Implementation, updated August 2026. Here that "
        "is called the functional requirements document. And it holds slide 24 of CMS's bulletin of December 18, 2026 "
        "on American Indians and Alaska Natives.\n\n"
        "The preamble says States must try to verify that a person met the requirement on an ex parte basis, in "
        "state-must-try-income-data-sources-for-work-hours-before-asking-the-person. That means from reliable "
        "information available to the State, without asking the person for more. At a minimum, States must try the "
        "reliable information they rely on to verify income, to the extent those data sources show hours worked. Not "
        "all work shows up in those data, and the data may not give hours. So States should also consider other "
        "available data sources on hours worked, paid, unpaid or in kind. If there are any, they should connect to "
        "them, unless doing so is not effective. Say the State cannot verify work hours from its reliable information. "
        "Here that includes, at State option, the equivalency standard, which calculates work hours from monthly "
        "income. Or say that information is not reasonably compatible with what the person gave. Then the State must "
        "seek information from the person to verify work hours.\n\n"
        "A family caregiver is a specified excluded individual if they meet one of three criteria, the preamble says, "
        "in state-must-verify-hours-of-a-family-caregiver-who-neither-lives-with-nor-is-related-to-the-person. The "
        "first is that they live with the dependent child or disabled individual they help. The second is that they "
        "are a relative of that child or individual. A relative here is one the caretaker relative definition names. "
        "But the caregiver need not live with them or assume primary responsibility for them. For both, the help must "
        "occur on a regular basis and not be solely incidental in nature. The third is for a caregiver who neither "
        "lives with nor is related to them. Such a caregiver must give at least 80 hours of help a month that is not "
        "solely incidental in nature. So States must verify the hours of care that caregiver gives. The preamble "
        "places these criteria at § 435.554(c)(3)(i)(A) through (C). Section 435.554(c)(3) as printed cites paragraphs "
        "that do not exist. Which criteria a family caregiver must meet is an open question. Whether the relationships "
        "a state adds to the caretaker relative definition count for a caregiver who lives apart is another open "
        "question.\n\n"
        "Where possible, the preamble says, States must use reliable information available to the State to verify a "
        "family caregiver's hours of help, in "
        "state-must-try-reliable-information-for-caregiving-hours-then-seek-them-from-the-person. CMS recognizes that "
        "such care is unique, and unlikely to show up in that information. Without that information, the State must "
        "seek information from the person to verify caregiving hours. That includes the hours of help. It also "
        "includes anything else the State needs to back its finding. The finding may be on their status as a family "
        "caregiver or as a specified excluded individual. Or it may be on the caregiving hours counted as work.\n\n"
        "What counts as community service may differ from State to State, the preamble says. So States are best placed "
        "to find sources of reliable information that will be effective for those hours, in "
        "state-must-have-procedures-to-verify-community-service-hours-in-an-auditable-manner. Where possible, CMS "
        "recommends that States set up data exchanges with the organizations through which people serve. CMS expects "
        "many cases with no reliable information. Say there is none, or it is not reasonably compatible with what was "
        "given by or for the person. Then the State must have procedures in place to verify community service hours in "
        "an auditable manner. That means in a way that yields records that can be produced for an audit or other "
        "review. The case record must hold sufficient information, including documentation when applicable, to back "
        "the finding. Beginning on January 1, 2028, in those same two cases, the State must require documentation if "
        "it is reasonably available. From that date, if it is not, the State must have a process to accept other "
        "information. It must be sufficient, as the State determines, to verify the service.\n\n"
        "The preamble gives examples of what may support a finding of community service hours, in "
        "information-supporting-community-service-hours-may-include-program-dates-hours-organization-and-contact. They "
        "may include what kind of program it is, the dates and hours served and what the person did. They may also "
        "include the organization's name and address. And they may include a contact there who can confirm the hours. "
        "These are examples. They are not a list the State must require or a person must send.\n\n"
        "As the preamble restates, a person may meet the requirement for a month with at least 80 hours in a work "
        "program. That term has the meaning the Food and Nutrition Act of 2008 gives it. That ties it to the work "
        "program rules of the Supplemental Nutrition Assistance Program (SNAP). Work programs vary by State, so States "
        "are best placed to find sources of reliable information on them, the preamble says, in "
        "state-encouraged-to-use-snap-data-sources-for-work-program-hours-then-must-seek-them-from-the-person. CMS "
        "encourages State Medicaid agencies to ask their SNAP program which data sources it uses to verify work "
        "programs. It encourages them to use those sources where possible. Where the State cannot verify 80 hours from "
        "its reliable information, it must seek information from the person on their hours. Beginning on January 1, "
        "2028, in that case, States must require documentation when it is reasonably available. From that date, they "
        "must also have a process to accept other information when it is not reasonably available. Their procedures "
        "for work program hours must also yield an auditable record that backs the finding, in "
        "state-procedures-for-work-program-hours-must-produce-an-auditable-record.\n\n"
        "As the preamble restates, a person meets the requirement if enrolled in an educational program at least half "
        "time, as the school or institution determines. The preamble says States may set up data exchanges with their "
        "State university system or other educational settings, in "
        "state-must-try-reliable-information-such-as-school-or-clearinghouse-data-for-enrollment-then-seek-it-from-the-"
        "person. Or they may buy data from a third party such as the National Student Clearinghouse. They may do so if "
        "they meet all privacy and data sharing laws that apply. States must also find and connect to other sources of "
        "reliable information on educational status, unless doing so would not be effective. The preamble says this "
        "matters most for schools the Clearinghouse data might miss. Those include community colleges, high school "
        "equivalency programs, high schools, and technical or vocational schools. States must try to verify half time "
        "enrollment from their reliable information. For a person enrolled less than half time, they must try to "
        "verify the hours or participation. Say there is no such information, or it is not reasonably compatible with "
        "what was given by or for the person. Then the State must seek information from the person. Beginning on "
        "January 1, 2028, in those cases, the State must require documentation if it is reasonably available. From "
        "that date, if it is not, the State must accept information other than documentation, as § 435.557(b)(2)(iii) "
        "requires. A student's consent to a Clearinghouse check is on the page on the state's data sources. The rows "
        "here say nothing of it.\n\n"
        "A person may also meet the requirement by a combination of activities. So States must have procedures to "
        "calculate the hours of a person enrolled less than half time, the preamble says, in "
        "state-must-seek-credit-or-instruction-hours-from-a-student-enrolled-less-than-half-time-when-no-data-source-"
        "has-them. Say the State has no data source with credit or participation hours for such students. Then it must "
        "seek information from the person, to find their hours from their credit or instruction hours.\n\n"
        "To verify a combination, the preamble says States must verify the hours of each activity on its own, then add "
        "them for the month, in "
        "state-must-add-each-activitys-verified-hours-and-not-ask-when-reliable-information-already-shows-enough. The "
        "activities are work, community service, a work program and school. The State must have procedures in place to "
        "add the hours. It must not ask the person for documentation or other information when the hours its reliable "
        "information shows already add up to enough for the month. Say more is needed for one or more activities. Then "
        "the State must count the total across them, in "
        "state-must-combine-hours-in-reliable-information-with-hours-the-person-shows-when-more-is-needed. The total "
        "joins the hours in its own information with the hours the person's documents or other information show. In "
        "the preamble's example, the State verifies 40 hours of work from its own data. The person's documents show 42 "
        "hours of community service. The State must combine them, 40 + 42 = 82 hours. It must determine that the "
        "person met the requirement that month. Whether a State may calculate work hours from income when it has "
        "information on hours worked but no documentation of them is an open question.\n\n"
        "The preamble says monthly income here is found the same way as for financial eligibility under § 435.603, in "
        "state-should-verify-monthly-income-with-the-data-sources-it-uses-for-financial-eligibility. Both use methods "
        "based on modified adjusted gross income. States generally do not need separate data sources for the income "
        "route. They should use the data sources they use to verify financial eligibility. Say the State does not "
        "elect a reasonable predictable changes methodology. Then, for a seasonal worker, an average income for the "
        "past 6 months must be calculated for each month they must show.\n\n"
        "For many exclusions, the preamble says, States may have information to verify the status, in "
        "state-may-hold-records-to-verify-many-exclusions-and-may-hold-none-for-some. It may be the State's own "
        "records, claims, payment and encounter data. The preamble gives these for medical frailty. It gives them for "
        "a drug addiction or alcoholic treatment and rehabilitation program too. It may be the records of another "
        "federal, State or local agency. The preamble's examples are a veteran's disability rating, and meeting the "
        "work requirements of Temporary Assistance for Needy Families (TANF). Another is being, or recently having "
        "been, in a county carceral facility. For some exclusions, the State may have no reliable information at all. "
        "Which date the 12 months of claims and encounter data count back from is an open question. For some "
        "exclusions, the status may already have been verified for another part of Medicaid eligibility, in "
        "exclusion-status-already-verified-for-another-eligibility-factor-needs-no-further-verification. Pregnancy and "
        "American Indian status are the preamble's examples. It says no more verification would then be needed.\n\n"
        "The preamble says Medicaid applications already ask the questions for the group for former foster care "
        "children, in "
        "state-should-verify-former-foster-care-status-from-the-applications-questions-and-need-not-reverify-before-"
        "age-26. They ask whether a person is under 26. They ask whether the person is not enrolled in a group of "
        "section 1902(a)(10)(A)(i)(I) through (VII) of the Social Security Act, even if they meet that group's rules. "
        "They ask whether the person was in the foster care of any State on turning 18. A State may set a higher age "
        "than 18 in its title IV-E plan. And they ask whether the person was enrolled in Medicaid in any State while "
        "in that care. States should use these data in their eligibility system to verify the exclusion. This is "
        "information not subject to change, so States need not reverify it until the person turns 26. CMS expects "
        "States to find few former foster care children in the adult group, in "
        "state-should-move-a-former-foster-care-child-in-the-adult-group-to-that-group-if-eligible-or-find-them-"
        "excluded. Some may be in a section 1115 demonstration that provides minimum essential coverage. States should "
        "find out whether people in the adult group, or in such a demonstration, meet the former foster care group's "
        "criteria. If so, States should move them to that group, if eligible. Or they should determine that the person "
        "is excluded on this basis.\n\n"
        "Slide 24 of CMS's bulletin lists documents that could verify Indian status if the Medicaid or Children's "
        "Health Insurance Program (CHIP) agency requires documentation, in "
        "cms-cib-lists-documents-that-could-verify-indian-status-if-the-agency-requires-documentation. They could also "
        "verify eligibility for services from an Indian health provider. The slide says the list at § 435.407(a)(5), "
        "which HourKeep has not stored, or any of its own could be used. One is evidence the person has ever received, "
        "or is eligible to receive, services from an Indian health provider or through its referral. Others are for "
        "California Indians, for some spouses and pregnant people, and for urban Indians. The slide names no year. It "
        "does not say how its list fits with the rule from January 1, 2028. That rule has the agency require "
        "documentation whenever it is reasonably available. The rows pick no side.\n\n"
        "One exclusion is for parents, guardians, caretaker relatives and family caregivers of a dependent child 13 or "
        "under, or of a disabled individual. Each part of it has its own definition and rules. So the information that "
        "verifies each part varies, and so does the reliable information on it, in "
        "state-must-identify-parents-and-caregivers-promptly-from-reliable-information-then-seek-information-from-the-"
        "person. For all parts, the preamble says, States must design reasonable procedures and use their reliable "
        "information. The aim is to identify those who qualify promptly and determine that they are excluded. Say "
        "there is no such information, or it is not reasonably compatible with what was given by or for the person. "
        "Then the State must seek information from the person. Beginning on January 1, 2028, in those cases, the State "
        "must require documentation if it is reasonably available. If none is, it must accept other information "
        "sufficient, as the State determines, consistent with § 435.557(b)(2)(iii). In all cases, the State must "
        "verify that the person cared for is a dependent child or a disabled individual, in "
        "state-must-verify-the-person-cared-for-is-a-dependent-child-or-disabled-individual-and-the-childs-age. For a "
        "child's age, States should rely as far as they can on household data in their eligibility system. If the age "
        "is not in the case record or that system, the State must get it from the applicant or beneficiary.\n\n"
        "The preamble then turns to the disability of the person cared for, in "
        "state-must-try-reliable-information-for-the-disability-of-the-person-cared-for-to-the-extent-it-has-their-"
        "consent. To the extent the State has consent to see that person's information, States must try their reliable "
        "information to verify the disability. Where there is no such information, as when the State lacks that "
        "consent, it must seek information from the applicant or beneficiary. The State must collect sufficient "
        "information to show that the person cared for meets the definition of a disabled individual. It may require "
        "the minimum information needed to determine that, in "
        "state-may-not-require-the-cared-for-persons-name-and-without-consent-takes-a-statement-or-screening-tool. But "
        "it may not require the name of the person cared for, or other identifying information. Nor may it determine "
        "that a caregiver does not qualify only because they decline to identify the person they help. Say the "
        "caregiver lacks that person's consent to release identifying information. Then the State must require a "
        "statement or screening tool from the caregiver, sufficient to verify the definition is met. The preamble does "
        "not say how this bar fits with the rule from 2028 to require documentation whenever it is reasonably "
        "available. The rows read neither into the other. How the regarded as prong of 28 CFR 35.108 applies to the "
        "disabled individual of this exclusion is an open question.\n\n"
        "States may need more to verify the exclusion, such as the hours of care, the preamble says, in "
        "state-should-seek-all-caregiver-information-in-a-single-request-and-may-use-plain-language-screening-"
        "questions. They may use screening questions to find people who may qualify as caregivers, then follow up for "
        "more. That may include documentation, if applicable. When a State has information that a person may qualify, "
        "it should try to get all it needs in one request. For example, one request should cover both a family "
        "caregiver's hours and the disability of the person cared for, whenever it can. Many family caregivers do not "
        "see themselves as caregivers. So States should consider plain language screening questions in applications "
        "and forms. The questions must have enough detail for the State to decide eligibility from the answers.\n\n"
        "The preamble says the State must also verify how a caregiver is related to the person they help, in "
        "state-must-verify-a-caregivers-relationship-and-should-use-household-data-for-a-parent-or-caretaker-relative. "
        "That person is the dependent child or disabled individual. It is to confirm that the caregiver is their "
        "parent, guardian, caretaker relative or family caregiver. For a parent or caretaker relative, States should "
        "rely on the household data from the application, kept in their eligibility system, whenever possible. For a "
        "guardian, the preamble names no date. It says the State must require a court order or other legal "
        "instrument, in accordance with applicable State law. Before January 1, 2028, § 435.557(b)(2)(i) "
        "lets the agency require documentation or accept other information. Whether, before 2028, a State must require "
        "that order or may accept other information for a guardian is an open question. The sources conflict, and the "
        "rows pick no side.\n\n"
        "Whether a caregiver lives with or is related to the person they help is critical to whether they are a family "
        "caregiver, the preamble says, in "
        "state-should-verify-a-caregivers-shared-residence-or-relationship-from-its-system-and-ask-only-if-it-lacks-"
        "them. When possible, States should rely on the household and relationship data from the application, kept in "
        "their eligibility system. They should ask the person for more on this only if their system lacks it. Where "
        "their reliable information cannot settle the status on its own, States must get sufficient information from "
        "the person. States must determine what is sufficient. That information must back the State's determination "
        "either way. A family caregiver who lives with or is related to the person they help need not show a minimum "
        "number of hours, in "
        "state-must-verify-a-resident-or-related-family-caregivers-assistance-is-regular-and-not-solely-incidental. "
        "But the State must collect what it needs to verify that the help occurs on a regular basis and is not solely "
        "incidental in nature.\n\n"
        "Take a veteran with a total disability rating from the Department of Veterans Affairs (VA). Say the State "
        "does not have an established data connection to VA. Then the preamble says it must request documentation from "
        "the person, in "
        "state-with-no-data-connection-to-va-must-request-documentation-of-a-veterans-total-disability-rating. The "
        "documentation shows a permanent or temporary rating of 100 percent. Or it shows total disability based on "
        "individual unemployability, even if the combined rating is below 100 percent. CMS understands such "
        "documentation is readily available through VA, and veterans may find it on VA's website. Before January 1, "
        "2028, § 435.557(b)(2)(i) lets the agency require documentation or accept other information. A State that "
        "requests documentation acts within that paragraph. The preamble does not say such a State may not accept "
        "other information. To read the two this way is a reading, and the rows keep each source's words. States must "
        "reverify a temporary total rating at least once every 12 months, in "
        "temporary-total-disability-rating-reverified-at-least-every-12-months-and-at-most-at-each-renewal. That is "
        "because VA's finding of a temporary condition means it is subject to change and likely to improve. States may "
        "reverify it at each renewal, but not more often. Section 435.557(d)(4) bars checking an excluded status "
        "between renewals unless the agency has information that it changed, in "
        "excluded-status-not-rechecked-between-renewals-without-new-information. For a permanent rating, States must "
        "rely on VA's finding that the condition is not likely to improve, in "
        "permanent-total-disability-rating-relied-on-and-not-reverified-once-verified. Once it is verified, they must "
        "not reverify it.\n\n"
        "The preamble says federal civil rights rules for people with disabilities must be observed throughout, in "
        "state-must-provide-reasonable-modifications-where-necessary-to-avoid-discrimination-on-the-basis-of-"
        "disability. So must federal privacy protections. It names three laws. They are section 504 of the "
        "Rehabilitation Act of 1973, section 1557 of the Patient Protection and Affordable Care Act, and the Americans "
        "with Disabilities Act. Some people the requirement applies to meet one of those laws' definitions of a person "
        "with a disability. Yet they may qualify for no exclusion or exception. They may need reasonable modifications "
        "to comply. The preamble reminds States that they must provide them where necessary to avoid discrimination on "
        "the basis of disability under those laws. The row's note quotes what three regulations under those laws say "
        "of reasonable modifications. It gives them no rows.\n\n"
        "States must have a process to get information from the TANF agency and the SNAP agency, the preamble says, in "
        "state-must-have-a-process-to-obtain-information-from-the-tanf-and-snap-agencies. The information is to "
        "determine whether a person meets either exclusion. The TANF exclusion is for people who comply with the work "
        "requirements the State sets under section 407 of the Social Security Act for TANF. The SNAP exclusion is for "
        "a member of a household that gets SNAP who is not exempt from a work requirement under the Food and Nutrition "
        "Act of 2008. A State that cannot yet get these data must set up a process to get all it needs from both "
        "programs. What household means in the SNAP exclusion is an open question. Say there is no reliable "
        "information, as when SNAP or TANF returns nothing on the person. Or say it is not reasonably compatible with "
        "what was given by or for the person. Then the State must seek information from the person, in "
        "state-must-seek-information-from-the-person-when-tanf-or-snap-returns-nothing-or-is-not-reasonably-"
        "compatible. Beginning on January 1, 2028, in those cases, the State must require documentation if it is "
        "reasonably available. If none is, it must have a process to accept other information, consistent with § "
        "435.557(b)(2)(iii). Elsewhere, of the TANF exclusion, the preamble says States should not rely on or require "
        "reporting from the individual. That paragraph points to section II.I.7.f for working with the TANF agency. To "
        "read that sentence as about how the State gets the data, and not about when the TANF agency's information "
        "falls short, is a reading. The rows keep each source's words.\n\n"
        "One exclusion is for people in a drug addiction or alcoholic treatment and rehabilitation program. States "
        "must try to verify that from adjudicated claims, payment and encounter data, the preamble says, in "
        "state-must-try-claims-payment-and-encounter-data-for-treatment-program-participation-then-obtain-it-from-the-"
        "person. They must also try other relevant information the State has. Say there is no reliable information, or "
        "it is not reasonably compatible with what was given by or for the person. Then the preamble says States must "
        "obtain \"sufficient to verify the individual's current participation\" in such a program. The printed "
        "sentence has no noun after sufficient, and the row reads none into it. Beginning on January 1, 2028, in those "
        "cases, the State must require documentation if it is reasonably available. If none is, § 435.557(b)(2)(iii) "
        "has the State accept other information. It must be sufficient, as the State determines.\n\n"
        "States must have procedures to get data on whether a person is an inmate of a public institution, the "
        "preamble says, in "
        "state-must-have-procedures-to-obtain-data-on-inmates-and-should-use-connections-built-under-the-caa-2024. "
        "They must use their reliable information as far as they can. They use it to determine whether a person is an "
        "inmate, or was one at any point in the past 3 months. The past 3 months are for the exception of § "
        "435.553(b). To get these data, from jails and prisons too, States should use connections they built under "
        "section 205 of the Consolidated Appropriations Act, 2024. That section concerns the bar on ending enrollment "
        "because of incarceration. States may also consider processes from section 1115 demonstrations for people "
        "reentering the community. A State with no process to get this information must set one up. Say there is no "
        "reliable information, including before that process is set up. Or say it is not reasonably compatible with "
        "what was given by or for the person. Then the State must obtain sufficient documentation, if reasonably "
        "available, or other information from the person. Beginning on January 1, 2028, in those cases, the State must "
        "require documentation if reasonably available. From that date, it may accept other information only when none "
        "is. It must also have a process to do so.\n\n"
        "The preamble says the State must accept an attestation of pregnancy or of entitlement to postpartum medical "
        "assistance unless it has information not reasonably compatible with it, in "
        "state-must-accept-an-attestation-of-pregnancy-or-postpartum-entitlement-unless-not-reasonably-compatible. The "
        "preamble ties this to § 435.956(e), whose stored text speaks of pregnancy only. People may report a pregnancy "
        "when they apply, as a change after they enroll, or at renewal, in "
        "state-must-use-reliable-information-for-pregnancy-or-postpartum-without-requiring-information. A change may "
        "come during a check more often than at renewal, if the State elects such checks. States should use what is in "
        "their eligibility system or the case record, such as the application. The preamble also speaks of checking, "
        "at renewal or more often, whether someone first found subject to the requirement is now excluded. For that, "
        "States may identify pregnancy or postpartum status from claims data, encounter data, health records or other "
        "reliable information. The State must use such data to decide on this exclusion. It must do so without "
        "requiring information from the person. The rows do not say whether health records are reliable information "
        "as the rule defines it.\n\n"
        "CMS's verification plan supplement is its form and instructions for the plan a State sends in. It names no "
        "author or date on its face. In its Section A, the State says how it will verify that a person met the "
        "requirement, or is excepted or excluded, in "
        "verification-plan-supplement-has-the-state-say-for-each-factor-its-process-and-whether-it-requires-"
        "documentation. It reminds States that § 435.557 and section 1902(xx)(5) of the Social Security Act require "
        "them to rely on reliable information to the maximum extent possible. For each factor, the State marks YES or "
        "NO on whether it uses the same process as for Medicaid itself. It also marks YES or NO on whether it requires "
        "documentation when there are no data or the data are not reasonably compatible. The supplement says that from "
        "January 1, 2028, with limited exceptions, States must require documentation when they cannot verify by data. "
        "It does not name those exceptions. Nor does it say whenever documentation is reasonably available. The rule's "
        "words govern over it. A column for mandatory exceptions only asks whether the State accepts information "
        "without further verification when no data source exists, in "
        "verification-plan-supplement-has-the-state-say-if-it-accepts-auditable-self-declarations-for-mandatory-"
        "exceptions. The State marks YES if it accepts the person's own auditable declarations without other "
        "information or documentation.\n\n"
        "Another column has the State sum up what it accepts in one case, in "
        "verification-plan-supplement-has-the-state-summarize-what-it-accepts-without-reasonably-available-"
        "documentation. The case is that no documentation is reasonably available, and the data cannot verify the "
        "facts or are not reasonably compatible with what the person gave. States should say in what form they accept "
        "it and what the person must give. The supplement's example is for the family caregiver exclusion. It says the "
        "State may require a statement under penalty of perjury. The statement gives the relationship and the type and "
        "frequency of help. It also says that the person cared for is disabled. Whether a person's own statement is "
        "information other than documentation, and whether it must be made under penalty of perjury, is an open "
        "question. The example does not settle it.\n\n"
        "In its Section B, the supplement's tables list the data sources States may or must use, in "
        "verification-plan-supplement-lists-data-sources-a-state-may-or-must-use-for-qualifying-activities. That table "
        "is for the activities, monthly income and seasonal workers. Another is for the exclusions, in "
        "verification-plan-supplement-lists-data-sources-a-state-may-or-must-use-for-exclusions. A third is for the "
        "mandatory and optional exceptions, in "
        "verification-plan-supplement-lists-data-sources-a-state-may-or-must-use-for-mandatory-and-optional-"
        "exceptions. The sources include the Internal Revenue Service, the National Student Clearinghouse, SNAP, TANF "
        "and VA. They also include the State's eligibility system, Medicaid claims and encounter data, and electronic "
        "health records. The tables do not say which sources a State may use and which it must. The stored text does "
        "not keep their cells in place. So the rows tie no source to a category, and name none as one a given State "
        "uses. The supplement is CMS's by its medicaid.gov address. It is also CMS's by its own words that CMS reviews "
        "and acknowledges each State's supplement.\n\n"
        "The functional requirements document names no author on its face. Each page's footer gives only that it was "
        "updated in August 2026, and the page number. It says it is meant as an optional tool. It says that completing "
        "all its items does not guarantee CMS policy compliance or systems approval. The site that hosts it says in "
        "its footer that the CMCS Data and Systems Group maintains it. CMCS is CMS's Center for Medicaid and CHIP "
        "Services. The site heads its table of the same items Potential Functional Requirements (Pending Policy "
        "Decisions). That the document is CMS's rests on that site and its address. The rows on the rule it restates "
        "govern over it.\n\n"
        "Page 8 says a system's eligibility logic currently includes, for people the requirement applies to, using "
        "electronic data to check whether any qualifying test is met, in "
        "cms-functional-requirements-list-community-service-and-work-program-hours-by-self-declaration. One is income "
        "of at least $580 a month or, if seasonal, the 6 month average. Others are 80 hours of work, or school at "
        "least half time, each verified by electronic data or documentation. Others are 80 hours of community service "
        "or of a work program. Page 8 has each of those verified by the person's own declaration under penalty of "
        "perjury. The last is any combination of activities equaling 80 hours. Page 8 names no year for that "
        "declaration. Page 2 has a system accept the person's own declaration through 2027 when reliable information "
        "is unavailable. From January 1, 2028, when there is no reliable information or it is not reasonably "
        "compatible, § 435.557(b)(2)(ii) governs. It has the agency require documentation whenever it is reasonably "
        "available. To read page 8 with page 2 and the rule this way is a reading. Page 8 does not state it.\n\n"
        "Page 7 lists a data exchange task for the State, in "
        "cms-functional-requirements-say-obtain-data-through-the-hub-where-available-including-clearinghouse-education-"
        "data. The task is to get verification data through the Federal Data Services Hub, run by CMS, where "
        "available. Where the Hub is not available, the State uses an approved direct or alternative connection. The "
        "line ends with the words including National Student Clearinghouse data for education. It does not say whether "
        "those data reach the State through the Hub or another connection. The row reads the line neither way. Page 7 "
        "also lists connecting to a new reliable data source, or an approved alternative, within 12 months of it "
        "becoming available through the Hub. When federal education enrollment information and VA disability data "
        "first became available through the Hub is an open question. That date starts the 12 months of § "
        "435.557(e)(1). A notice of a matching program between CMS and the Department of Education's Federal Student "
        "Aid, 91 FR 73601, gives no such date.\n\n"
        "The rest of verification is on other pages. Section 435.557(a) to (c) is on the page on how the State "
        "verifies, starting at state-must-verify-from-reliable-information-before-asking-the-person. So is the "
        "preamble's paragraph that restates § 435.557(c)(1)(i)(B). The bulletin's other words on verifying Indian "
        "status are in the notes of that row and of american-indian-excluded. Section 435.557(e), the Hub and the "
        "State's verification plan are on the page on the state's data sources and its verification plan. That page "
        "starts at state-must-obtain-community-engagement-information-through-the-secretarys-electronic-service. It "
        "also holds the preamble's paragraph on making VA data available through the Hub. And it holds the "
        "supplement's other lines. Section 435.952(b) to (d), § 435.948 and § 435.956(e) and (f) are on the page on "
        "what a person may be asked for. It starts at "
        "state-must-determine-or-renew-eligibility-on-reasonably-compatible-information. Verifying medical frailty, "
        "the preamble's section II.I.7.e, is on the page on people who are medically frail. It starts at "
        "frailty-verified-first-from-reliable-information. That section's paragraph on reasonable modifications is on "
        "this page. Each row here names in its note the rows of other pages it qualifies, and what it adds to each. "
        "Where a row here quotes another page's row in its note, it states no rule of it.\n\n"
        "Whether a person met the requirement, was deemed to have met it or is excluded is the agency's determination. "
        "So is whether the State's information is reasonably compatible with what they gave. So is whether information "
        "is sufficient to verify their status or hours. So is whether documentation is reasonably available to them. "
        "So are whether a data source would be effective, and whether a family caregiver's help occurs on a regular "
        "basis and is not solely incidental in nature. HourKeep labels each of these Deferred, and names the agency as "
        "the one to ask. Which data sources a State has and uses are facts the State holds. So is whether it has the "
        "consent of a person cared for to see their information. A person's enrollment status is a fact the school or "
        "institution holds. What makes the State's reliable information reasonably compatible with what a person says "
        "is an open question. So is whether the rule for income in § 435.952(c)(1) reaches hours. What makes "
        "documentation reasonably available is another open question.\n\n"
        "Many rules here turn on a choice the State makes. Some are which data sources it uses for each activity and "
        "exclusion, and whether connecting to one would not be effective. Others are whether it uses the equivalency "
        "standard for work hours. Others are whether it elects a reasonable predictable changes methodology for "
        "seasonal workers. Others are whether it accepts a person's own declaration of Indian status or requires "
        "documentation. Another is whether it has a data connection to VA, until VA data reach the Hub and § "
        "435.557(e)(1) applies. Others are how it screens for caregivers, and what information it finds sufficient. "
        "Still others are whether it reverifies a temporary disability rating at each renewal, and whether it checks "
        "more often than at renewal. Where a rule turns on such a choice, the row's State election says so. An answer "
        "that turns on it is Conditional on that choice, and HourKeep names the choice. What a State's verification "
        "plan says is a fact the State holds."
    ),
    "outreach-about-the-requirement": (
        "This page holds outreach about the Medicaid work requirements, also called community engagement. Outreach "
        "here is the notice of the requirement that the State must send under 42 CFR 435.561. The rule calls it an "
        "outreach notice. It is not the notice of noncompliance of § 435.558, which is on the page on notices and fair "
        "hearings. This page has paragraph (a) of § 435.561, on whom the State must notify, and paragraph (b), on "
        "when. It has section II.L of the preamble of the interim final rule, on outreach. The preamble is the part "
        "the federal Centers for Medicare and Medicaid Services, CMS, printed before the rule's text, to explain it. "
        "The page also has passages elsewhere in the preamble that speak of outreach under § 435.561. Slide 44 of "
        "CMS's overview slide deck of July 27, 2026 on the rule is folded into the rows' notes. So are CMS's "
        "informational bulletin of December 8, 2025 and pages 11 and 12 of CMS's Key Functional Requirements for "
        "Community Engagement Implementation, updated August 2026. None of the three has a row of its own. The "
        "bulletin came before the rule. The Key Functional Requirements name no author and call themselves an optional "
        "tool. The rows on the rule govern over all three.\n\n"
        "The State must send the notice to people who are eligible to enroll or are enrolled in the adult group of "
        "§ 435.119, in state-must-notify-those-eligible-for-or-enrolled-in-the-adult-group-of-the-requirement. It must "
        "also send it to people who are otherwise eligible to enroll or are enrolled in a demonstration project under "
        "section 1115(a)(2) of the Social Security Act. The project must provide coverage equivalent to minimum "
        "essential coverage requirements as defined in § 435.4. Such a person must meet all four tests of "
        "§ 435.561(a)(2), each in a row of its own. The first test is being at least 19 and under 65 years of age, in "
        "state-must-notify-demonstration-enrollees-aged-at-least-19-and-under-65-who-meet-the-other-tests. The second "
        "test is not being pregnant, in "
        "state-must-notify-demonstration-enrollees-who-are-not-pregnant-and-meet-the-other-tests. The third test is "
        "not being entitled to or enrolled for benefits under Medicare part A, or enrolled for benefits under part B, "
        "in "
        "state-must-notify-demonstration-enrollees-not-entitled-to-or-enrolled-in-medicare-who-meet-the-other-tests. "
        "The fourth test is not being otherwise eligible to enroll under the State plan, in "
        "state-must-notify-demonstration-enrollees-not-otherwise-eligible-under-the-state-plan-who-meet-the-other-tests"
        ".\n\n"
        "The statute requires States to notify enrolled applicable individuals, the preamble says. An applicable "
        "individual is what the rule calls a person the requirement applies to. But CMS believes it is necessary and "
        "appropriate to go further. So it requires the first and periodic notices to go to all individuals enrolled in "
        "the adult group or an applicable section 1115 demonstration, not only to applicable individuals. That is in "
        "preamble-says-outreach-goes-to-everyone-in-the-group-not-only-applicable-individuals. The rule's own "
        "paragraph (a) reaches people eligible to enroll as well as those enrolled. The preamble's reason is that a "
        "person's status can change and make them subject to the requirement. CMS's slide deck says the same group "
        "includes specified excluded individuals and those who qualify for an exception. A specified excluded "
        "individual is a person the rule leaves out of the requirement. The preamble also says not every individual "
        "who receives an outreach notice will be required to comply, in "
        "preamble-says-not-everyone-who-gets-an-outreach-notice-must-comply. It does not say which. Getting the notice "
        "does not by itself mean the requirement applies to a person. Nor does it mean that it does not.\n\n"
        "CMS reads the outreach requirement of § 435.561(a) to require that notices go to the affected individual, the "
        "preamble says. That is in "
        "preamble-says-outreach-notice-goes-to-the-affected-individual-and-a-web-page-does-not-satisfy-it. CMS reads "
        "the statute to mean that States must direct the notice's content to the people who must get it, not to the "
        "general public. A general, public notice, such as a web page about the requirement, would not satisfy the "
        "outreach requirement. The preamble says States must still put program information on their public website. It "
        "must include information related to community engagement, in "
        "preamble-says-state-website-must-include-information-on-community-engagement. CMS is not requiring States to "
        "do more public outreach, but it encourages them to consider it. That is in "
        "preamble-says-cms-does-not-require-and-encourages-general-public-outreach.\n\n"
        "Passages elsewhere in the preamble say States must ensure they conduct outreach consistent with § 435.561. "
        "One is for States implementing the family caregiver part of the exclusion, in "
        "preamble-says-state-implementing-family-caregiver-exclusion-must-conduct-outreach-under-435-561. Another is "
        "for States that develop their lists and implement the medically frail exclusion, in "
        "preamble-says-state-implementing-medically-frail-exclusion-must-conduct-outreach-under-435-561. The preamble "
        "also says States must give information about work programs that meet the requirements. That information is "
        "part of the outreach sent to certain individuals about how to comply, in "
        "preamble-says-states-must-give-information-on-work-programs-in-the-outreach. CMS is not requiring States to "
        "set up new work programs, and is not prohibiting it either.\n\n"
        "The first notice comes before the requirement starts, in "
        "first-outreach-notice-three-months-plus-the-application-months-before-january-1-2027-or-an-earlier-date. The "
        "rule has the State send it 3 months, plus the number of months it specifies under § 435.556(a)(1), before "
        "January 1, 2027. If the State elected an earlier implementation date under § 435.559(b), the count runs back "
        "from that date instead. Under § 435.556(a)(1), the State specifies 1 to 3 consecutive months before the month "
        "of application, for applicants to show they met the requirement. The preamble says this means sending the "
        "notices in the fourth, fifth or sixth month before the requirement becomes effective, in "
        "preamble-says-first-outreach-notices-go-in-the-fourth-fifth-or-sixth-month-before-the-start. In its example, "
        "a State with an effective date of January 1, 2027 will need to send them in July, August or September 2026, "
        "for 3, 2 or 1 months. Which month is Conditional on the months the State checks at application, and on its "
        "date. The statute counts the same months back from December 31, 2026, a day earlier, and the preamble names a "
        "month rather than a day. The sources conflict on the day, which is an open question.\n\n"
        "CMS may grant a State a good faith effort exemption under § 435.560, which exempts it for a time from "
        "implementing § 435.561. Where a State's exemption ends after January 1, 2027, no stored source says whether "
        "or by when it sends a first notice. That is an open question. For a State that later implements the adult "
        "group or such a demonstration, the count runs back from the date that expansion takes effect, in "
        "first-outreach-notice-before-a-later-adult-group-or-demonstration-expansion-takes-effect. Between the first "
        "notice and the start of the requirement, the State must also send the notice upon enrollment, in "
        "outreach-notice-upon-enrollment-between-the-first-notice-and-the-start.\n\n"
        "The State must also send the notice periodically. It must send it on each occasion § 435.561(b)(3) lists. One "
        "is when a person is determined or redetermined eligible at application, at renewal or based on a change in "
        "circumstances. That is in "
        "outreach-notice-when-determined-or-redetermined-eligible-at-application-renewal-or-a-change-in-circumstances. "
        "Another is when the State elects the hardship exception of § 435.555(a), which is an exception for a short "
        "time, in outreach-notice-when-the-state-elects-the-short-term-hardship-exception. Another is each time that "
        "exception becomes available to applicable individuals for an event described in § 435.555(d)(2). "
        "It is also each time the State effectuates the unemployment event of "
        "§ 435.555(d)(3). Both are in "
        "outreach-notice-each-time-a-disaster-hardship-becomes-available-or-an-unemployment-hardship-is-effectuated. "
        "Whether CMS must approve an exception for a national emergency before the State applies it is an open "
        "question.\n\n"
        "Three more occasions come when the State reduces a person's eligibility and sends the advance notice of "
        "§ 431.211. One is for deselecting the hardship exception, in "
        "outreach-notice-with-the-advance-notice-on-deselection-of-the-short-term-hardship-exception. One is for the "
        "anticipated expiration of a hardship event of § 435.555(d)(2) and (3), in "
        "outreach-notice-with-the-advance-notice-on-the-anticipated-expiration-of-a-short-term-hardship-event. One is "
        "for the loss of a person's status as a specified excluded individual, in "
        "outreach-notice-with-the-advance-notice-on-the-loss-of-specified-excluded-status. The last is upon request by "
        "CMS, if monitoring data the State reports under § 435.562, or other information, indicate a need for "
        "increased outreach or a potential compliance issue. That is consistent with § 435.562(e)(2), in "
        "outreach-notice-upon-request-by-cms-on-monitoring-data-or-a-potential-compliance-issue.\n\n"
        "The preamble says CMS is requiring ongoing, periodic outreach each time a person described in § 435.561(a) is "
        "provided an eligibility determination notice, in "
        "preamble-says-periodic-outreach-each-time-an-eligibility-determination-notice-is-provided. The rows read this "
        "as adding no occasion to the rule's list. The preamble says States may choose to conduct more outreach on an "
        "ad hoc or routine basis, in "
        "preamble-says-states-may-conduct-additional-outreach-on-an-ad-hoc-or-routine-basis. CMS believes its "
        "definition of periodic outreach will let States provide more outreach if CMS requests it, when their "
        "monitoring data indicate potential problems or concerning trends. That is in "
        "preamble-says-cms-may-request-more-outreach-when-monitoring-data-show-problems-or-concerning-trends. The "
        "preamble asked for comment on the periodic occasions, so the final rule may change them.\n\n"
        "It is possible, the preamble says, that a State electing the hardship exception will also ask CMS to "
        "effectuate the unemployment event. It says the request would be separate from the State plan amendment that "
        "elects the exception, and not part of it. It adds that any approval of the request would come only after "
        "approval of the amendment. It says the State would still be required to conduct outreach upon both occasions, "
        "in "
        "preamble-says-electing-the-hardship-exception-and-a-separate-unemployment-request-are-two-outreach-occasions"
        ".\n\n"
        "The preamble speaks of changes related to a person's status as a specified excluded individual, or to showing "
        "or being deemed to show community engagement. Not all such changes will affect their eligibility, it says. "
        "But States should have procedures for people to report them, since a person may not know whether a change may "
        "affect their eligibility. That is in "
        "preamble-says-states-should-have-procedures-for-reporting-changes-a-person-may-not-know-affect-eligibility"
        ".\n\n"
        "An outreach notice starts no clock of its own. The deadlines a person meets are the ones printed on their "
        "letters. One is the time to respond on a notice of noncompliance. Another is the time to ask for a hearing on "
        "a notice of action, such as the advance notice sent with the outreach notice on losing excluded status. No "
        "row here makes an outreach notice itself a deadline, or says that getting one means the requirement applies. "
        "The preamble says the outreach sent to certain individuals about how to comply must include information about "
        "work programs that meet the requirements. Not getting an outreach notice does not by itself mean the "
        "requirement does not apply to a person. No row says that a State's failure to send one changes a denial. "
        "The rows say what the State must send and when, not that a person will get it. Where the sources word a "
        "rule differently, the rows keep each source's words and pick no side.\n\n"
        "Paragraphs (c) to (e) of § 435.561, on what the notice says, how it is sent and who may send it, come later. "
        "Decision record 0026 puts their rows on this page. Decision record 0030 leaves to that later work whether the "
        "page's topic file would then pass 800 lines and must be split. What States report to CMS, under § 435.562, "
        "will have a page of its own. Each row here names in its note the rows of other pages it qualifies, and what "
        "it adds to each.\n\n"
        "The Medicaid agency determines whether the requirement applies to a person. It also determines whether they "
        "are a specified excluded individual or excepted for a month. It determines whether they are eligible to "
        "enroll or are enrolled in the adult group or a demonstration. It determines whether and when they were "
        "determined or redetermined eligible. It determines whether an event exists in their county. Whether or when "
        "the State notified them is its determination too. HourKeep labels each of these Deferred, and names the "
        "agency as the one to ask. CMS decides whether to grant a State a good faith effort exemption. It also "
        "decides, on a State's request, whether a county meets the unemployment test of § 435.555(d)(3). And it "
        "decides whether to ask for more outreach.\n\n"
        "Many rules here turn on a choice the State makes. One is whether it implements the adult group or a section "
        "1115 demonstration, and when a later expansion takes effect. Another is how many months before the month of "
        "application it specifies under § 435.556(a)(1). Another is whether it elects an implementation date earlier "
        "than January 1, 2027 under § 435.559(b). Where it has not, and CMS has not exempted it, its date is January "
        "1, 2027. Others are whether it elects the hardship exception, whether it later deselects it, and whether it "
        "asks CMS to effectuate the unemployment event. Still others are whether it engages in general public "
        "outreach, establishes new work programs or conducts more outreach than the rule requires. Where a rule turns "
        "on such a choice, the row's State election says so. An answer that turns on it is Conditional on that choice, "
        "and HourKeep names the choice."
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
    "state-data-sources-and-verification-plan": (
        "Is a person's own statement information other than documentation under 42 CFR 435.557(b)(2), and must it be "
        "made under penalty of perjury?",
        "Before 2028, does the limit on documentation in 42 CFR 435.952(c)(2)(ii) reach a State that requires "
        "documentation under 42 CFR 435.557(b)(2)(i)?",
        "May the National Student Clearinghouse check of a student's enrollment be a disclosure of directory "
        "information under 34 CFR 99.31(a)(11) and 99.37, without the student's consent?",
        "May the National Student Clearinghouse check of a student's enrollment be a disclosure of directory "
        "information under 34 CFR 99.31(a)(11) and 99.37, without the student's consent?",
        "May a State use a contractor that is not, and has no direct or indirect financial relationship with, an MCO, "
        "PIHP or PAHP to determine compliance with the community engagement requirement, given 42 CFR 431.10(c)(2)?",
    ),
    "how-each-activity-and-exclusion-is-verified": (
        "Which criteria must a family caregiver meet under 42 CFR 435.554(c)(3), which cites paragraphs that do not "
        "exist?",
        "Do the relationships a state adds to the caretaker relative definition count for a family caregiver who lives "
        "apart?",
        "May a State calculate work hours from income when it has information on the hours a person worked but no "
        "documentation of them?",
        "Which date do the 12 months of claims and encounter data in 42 CFR 435.557(a)(vii) and (a)(viii) count back "
        "from?",
        "How does the regarded as prong of 28 CFR 35.108 apply to the disabled individual of the caregiver exclusion?",
        "Before 2028, must a State require a court order or other legal instrument to verify a guardian for the "
        "caregiver exclusion, or may it accept other information under 42 CFR 435.557(b)(2)(i)?",
        "What does household mean in the SNAP exclusion of 42 CFR 435.554(c)(7)?",
        "Is a person's own statement information other than documentation under 42 CFR 435.557(b)(2), and must it be "
        "made under penalty of perjury?",
        "When did federal education enrollment information and VA disability data first become available through the "
        "Federal Data Services Hub, which starts the 12 months of 42 CFR 435.557(e)(1)?",
        "What makes the State's reliable information reasonably compatible with what a person says under 42 CFR "
        "435.557, and does the rule for income in 42 CFR 435.952(c)(1) reach hours?",
        "What makes documentation reasonably available under 42 CFR 435.557(b)(2)?",
    ),
    "outreach-about-the-requirement": (
        "Does a State starting on January 1, 2027 send its first outreach notice by the date the statute counts back "
        "from December 31, 2026, or the one the rule counts back from January 1, 2027?",
        "When a State's good faith effort exemption ends after January 1, 2027, must it send the first outreach "
        "notice of 42 CFR 435.561(b)(1), and by what date?",
        "Must CMS approve a State's short-term hardship exception for a national emergency before the State applies "
        "it?",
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
    "state-data-sources-and-verification-plan": (),
    "how-each-activity-and-exclusion-is-verified": (
        "state-should-verify-monthly-income-with-the-data-sources-it-uses-for-financial-eligibility",
    ),
    "outreach-about-the-requirement": (),
}
