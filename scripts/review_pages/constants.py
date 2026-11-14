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
QUESTION_GROUPS = (
    (CONFLICT_GROUP, "Two sources say different things, and HourKeep does not pick a side until someone who can "
                     "decide says which governs."),
    (FEDERAL_GROUP, "The federal rule raises these and does not answer them. CMS can settle them, and anyone who "
                    "knows how CMS reads its rule can help."),
    (STATE_RULES_GROUP, "A state's own rules or its Medicaid agency's pages leave these unclear. The state's "
                        "Medicaid agency can settle them."),
    (STATE_CHOICE_GROUP, "The federal rule lets a state choose, and no stored source says what the state chose. The "
                         "state's adopted rules, or its Medicaid agency, can settle these."),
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
# A CFR part's groups are its title, 42 or 28, its section, and the paragraph it names, if any, such as (a)(1), the
# first of a range. Title 28 holds 28 CFR 35.108, which 42 CFR 435.554(a) incorporates; another title is text.
CFR_PART = re.compile(r"(42|28) CFR (\d+\.\d+)((?:\([A-Za-z0-9]+\))*)[^\s;,]*")
CFR_TITLE_42 = "42"
CFR_URL = "https://www.ecfr.gov/current/title-{}/section-{}"
CFR_PARAGRAPH = "#p-{}"  # eCFR's id for a paragraph, the section and paragraph percent-encoded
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
SMD_PART = re.compile(r"CMS SMD 26-001")
SMD_SOURCE = "docs/domain/sources/cms/smd-26-001.pdf"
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
# whatever paragraph it names. A U.S.C. part's groups are its title, 42 so far, and its section, such as 1396a,
# 1396a-1 or 1320a-7b, and the copy is found by both: USC_SOURCE takes them, escaped. A section not stored, or another
# title, stays text, and a number before the title, as in 142 U.S.C., is not read as 42.
USC_PART = re.compile(r"\b(42) U\.S\.C\. (\d+[a-z]*(?:-\d+[a-z]*)?)[^\s;,]*")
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
        "This page holds the mandatory exceptions. A mandatory exception covers a month at a time: the State "
        "must treat a person as having met the requirement for that month, as "
        "mandatory-exception-deemed-to-have-met-the-requirement-for-the-month sets out. A person who meets one is "
        "still an applicable individual, which is not the same as being excluded. The exceptions reach a month in "
        "which a person was, for part or all of it, under 19, entitled to or enrolled for Medicare part A or enrolled "
        "for part B, described in a mandatory coverage group, or a specified excluded individual, and a month in "
        "which, at any point in the 3 months ending on its first day, they were an inmate of a public institution. "
        "The page also holds the definitions the exceptions bring in, among them "
        "inmate-of-a-public-institution-defined and public-institution-defined, and what CMS letter SHO 16-007 says "
        "about who is an inmate. The optional hardship exceptions for a short time, in 42 CFR 435.555, are not on "
        "this page yet. Increment 2.3b adds them. Whether enrolling in part B only for coverage of immunosuppressive "
        "drugs counts for the Medicare exception is an open question. Which places are not public institutions is "
        "another open question, since the rule, its preamble and the letter name different places. Whether the "
        "letter's readings, written for "
        "the Medicaid payment exclusion, decide who is an inmate where they go beyond the rule is a third open "
        "question. What defines the publicly operated community residence that the rule leaves out of public "
        "institution is a fourth open question. Whether a person met an exception, and for which months, is the "
        "agency's determination."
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
    ),
}
