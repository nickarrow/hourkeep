# Epic 0001 delivery plan: a policy corpus HourKeep can rely on

Status: In progress, since 2026-10-17. What the epic changes and why, and the formats every increment uses, are in
`design.md` beside this file.

- [x] 1. One topic, all the way through
- [x] 2.1 Who the requirement applies to, and who is excluded from it
- [x] 2.2 People who are medically frail or have special medical needs
- [x] 2.3a Mandatory exceptions
- [x] 2.3b Short-term hardship exceptions
- [x] 2.4 Work, community service, work programs and school
- [x] 2.7a Which months are checked, and when the first check comes
- [x] 2.7b-1 The good faith effort exemption, and the hold harmless period
- [x] 2.7b-2 Six-month renewals
- [x] 2.5a The income routes: monthly income, income counted as work hours, and seasonal workers
- [x] 2.9 Open questions a published source answers or narrows
- [ ] 2.5b Household income under MAGI: whose income counts, and what counts as income
- [ ] 2.6a What a person sends, and when the state may ask for it
- [ ] 2.6b The state's data sources and its verification plan
- [ ] 2.8 Outreach, and what states report to CMS
- [ ] 3. The statute and the supporting rules
- [ ] 4. Federal and Colorado facts
- [ ] 5. The domain skill, complete

(Corrected 2026-11-13: said "2.6 How the state verifies: reliable information first, then what a person sends" and
"2.7 Which months are checked, how often, and when the requirement starts"; decision record 0015 splits each in two.)
(Corrected 2026-11-13: said "2.3 Exceptions for a month: mandatory exceptions, and optional short-term hardship
exceptions"; decision record 0015 splits it in two, since its inventory before the first row came to 76 rows.)
The open increments are listed in the order they are built, 2.7a and 2.7b before 2.5, 2.6a and 2.6b, and their
sections below keep their numeric order. (Added 2026-12-01; decision record 0017.)
(Corrected 2026-12-08: said "2.5 Monthly income, income counted as work hours, and seasonal workers"; decision record
0015 splits it in two, since its inventory before the first row came to 103 candidate rows.)
(Added 2026-12-09: increment 2.9 is built before 2.5b, in the order of work the owner set on 2026-12-08, and its
section stands after 2.8's in numeric order, so that 2.5b is not built on a list of open questions that overstates
what is unknown; decision record 0022.)

## Prerequisites

Checked 2026-10-16:

- The research this epic works from is committed in `docs/domain/research/`: the verification ledger and eight lane
  reports of 2026-10-16, and the SNAP report of 2026-10-15.
- eCFR's full-text API answers only compressed requests: at 19:54 UTC a request for § 435.558 got 406 without
  `curl --compressed` and 200 with it. Its `current` date alias returns 404, so take the latest date from
  `/api/versioner/v1/titles.json` first.
- The Federal Register API answered a plain request at 20:22 UTC, and so did the Colorado Secretary of State's rules
  site. That site serves § 8.057 only inside the 135-page PDF of 10 CCR 2505-10 8.000, at an address tied to one
  version of the rule; its rule-information page shows which version is current and when it took effect.
- medicaid.gov answered a plain request for SMD 26-001 with 200 at 19:54 UTC, and refused one with browser-style
  headers with 403; earlier that day the research saw the reverse. cms.gov answered both. hcpf.colorado.gov refused a
  plain request with 403 at 20:22 UTC and answered a browser User-Agent; its appeals page now redirects to
  healthfirstcolorado.gov, which answers plain requests. Google Drive, where HCPF posted the draft § 8.100, serves the
  file itself through its download link (`drive.google.com/uc?export=download&id=...`) and only a viewer page through
  the link the research cites. These sites change their minds, so record the command that worked, and when, for each
  source stored.
- Python: `python3` on the path is 3.14.6, and `/usr/bin/python3` is 3.9.6. The checker uses only the standard library
  and runs on either. Neither reads YAML without a package. (Added 2026-10-22: in the shell Kiro's agents run, plain
  `python3` resolved to `/usr/bin/python3`, 3.9.6, on 2026-10-21 and 2026-10-22, and the 3.14.6 interpreter is
  `/opt/homebrew/bin/python3`, so a command that has to run on both names each by its path; increment 2 handoff dry
  run.) (Added 2026-10-22: at about 22:00 UTC that day, in the shell one agent ran, plain `python3` was
  `/opt/homebrew/bin/python3`, 3.14.6, and under `env -i` it was `/usr/bin/python3`, 3.9.6, so which one plain
  `python3` names depends on the environment the agent gets; review of decision record 0006, mechanism 17.)
- PDF text: `pdftotext`, `mutool`, `qpdf` and Ghostscript are not installed. A short Swift script using macOS's PDFKit
  extracted all 14 pages of SMD 26-001 as text in under 2 seconds, and in the dry run each extraction ran twice to
  identical bytes. It separates some paragraph labels from their text.
- The Playwright browser tool disconnected on 2026-10-16. Nothing here needs a browser.

## Standing constraints

- Sources go in verbatim, under `docs/domain/sources/`, each with a manifest entry. A derived copy is listed as derived.
- Every row has every field the epic design lists. A row not yet verified says `Verified: no`, and the checker counts
  it.
- When a topic lands, each older analysis file's passage on that topic becomes a pointer to the new rows, with the
  research's corrections to that passage applied in the same change. A passage becomes a pointer only once every claim
  in it has a row. A claim no row covers yet, or a passage that also covers topics still to come, is corrected in place.
  (Added 2026-10-23: a passage whose remaining claims no row covers yet is pointed, with those claims kept after the
  pointer, as the epic design's Formats say under "Pointers and dated corrections"; full review 2026-10-23, corpus
  against source 11.) Two kinds of correction come sooner, in the fix before increment 2.1 that section 2
  describes, in every file that carries the claim: one the ledger rates dangerous, and one about an event or a
  publication that no topic covers. One about a state other than Colorado that is not dangerous is not applied, and
  goes when its file is retired (decision record 0006).
- When a claim is corrected, search `docs/domain/` outside the stored sources and the research records, and the skill,
  for every copy of it in the same change.
- The research cites lines in `docs/domain/` as they stood on 2026-10-16, and pointers shift the lines below them. Find
  a cited line in the file as committed at 70be85f (`git show 70be85f:<path>`) before looking for it today.
- Corrections to dated claims are recorded with their date. Nothing is rewritten to look as if it was always right.
- When rows change, the review pages are regenerated in the same change; the checker fails until they are.
- Each increment checks the skill's watch list for items that have come due, by their date or their event, before it
  drafts any row and again before its Done entry. The Done entry records each item checked and what it changed, or that
  it changed nothing. From decision record 0021, this plan's mentions of the skill's watch list mean its file of its
  own, `.kiro/skills/medicaid-community-engagement/watch-list.md`, beside `SKILL.md`, as the record says. (Added
  2026-12-09; decision record 0021.)
- No app code. American English. The house style in `AGENTS.md`.
- Each increment changes what HourKeep will say, so each gets the full review: a reviewer against the sources, one
  against the mechanism, a cold reader, a red team, and one who carries out the instructions.
- Each topic is sized under decision record 0015 before its first row: every provision its paragraphs bring in, how each
  is handled, and its count at 40 and at about 31 words a row. If 2.3 or 2.5 would pass 64, it splits where 0015 says,
  with a dated mark in this plan. (Added 2026-11-13; decided by the owner.)
- The skill's description, once increment 2.8 lands, says: "Use for anything about Medicaid work requirements, also
  called community engagement, and the letters about them. Covers who must meet them and who is exempt or excluded, such
  as parents and caregivers, pregnant or postpartum people, veterans, American Indians and Alaska Natives, former foster
  youth, people on SNAP or TANF, in treatment or in jail, and people who are medically frail or have special medical
  needs, such as a serious illness, disability, mental illness or substance use disorder; what counts, such as 80 hours
  of work, volunteering, training or school, or enough income; exceptions for a month, such as a hospital stay, a
  disaster or high unemployment; how the state checks its records or a person's proof, and which months; letters saying
  the state cannot confirm someone met them, deadlines and when a letter counts as received; losing coverage, appeals
  and fair hearings; the 2027 renewal changes; and Colorado's deadlines. Restates cited rows from
  docs/domain/community-engagement-extract.md." Each topic adds its own words in that wording when it lands, and 2.3
  also drops "that no state can waive them". `SKILL.md` may grow past the Formats' target of about 1,500 words until
  increment 5 finishes it. (Added 2026-11-13; decided by the owner.) Increment 2.7a, built before increment 2.6a, adds
  its words in a form that reads on its own until 2.6a lands, as its Delivers say. (Added 2026-12-01; decision record
  0017.)
- Three calls of increment 2.3a, which the owner confirmed on 2026-11-14 for increments 2.3 to 2.8: a provision a
  topic only points to is cited in a row's Note and gets no rows of its own; guidance the preamble rests a reading on
  gets rows in the first topic that needs it; and a fresh-session answer that misses the plan's expected answer is
  recorded, and the skill is not tuned toward it. (Added 2026-11-14; decided by the owner.)

## 1. One topic, all the way through

### Delivers

The formats in the epic design, proved on one topic: notices of noncompliance and fair hearings. The topic covers
42 CFR 435.558 in full; 42 CFR 431.206, 431.210, 431.211, 431.220, 431.221, 431.230 and 431.231; and the two transition
paths in CMS's letter SMD 26-001, because they decide whether a person's first review, and so a first notice, can come
in January 2027. Two choices in this topic share names, so the rows name each by what it does. In § 435.558(b)(2) a
state sends the notice of noncompliance with the renewal form or after the form's period, which the rule's preamble
calls Option 1 and Option 2. SMD 26-001 calls its own transition paths options 1 and 2 as well. Paragraph (b)(3) sets a
separate choice for more frequent checks: a notice straight after the data check, or one after a request for
information. Specifically:

- Stored, each with a manifest entry: the June 29 correction as Federal Register XML; eCFR XML of § 435.558 and of the
  seven part 431 sections, all for one stated eCFR date; SMD 26-001 with its text extraction; and for Colorado, the
  PDF of 10 CCR 2505-10 8.000 that holds § 8.057, with the rule-information page that shows it in force; the draft
  § 8.100, whose § 8.100.4.G.4.h sets the renewal-packet timing, from Drive's download link (research L5, section 1,
  gives the file); and HCPF's appeals page, at the address it now redirects to.
- The manifest, with an entry for every source already in `docs/domain/` as well, re-fetched where possible and marked
  `not recorded` for anything never recorded. A `.gitattributes` marking every stored source `-text`.
- `scripts/extract-pdf-text.swift`, the script that made the extractions.
- The extract, holding this topic's rows.
- `states/federal.json` and `states/co.json` with this topic's facts. For the federal default: 30 days from receipt,
  receipt presumed 5 days after the date on the notice, at least 10 days' notice before an action, and a hearing request
  window of at most 90 days from the date the notice of action is mailed. For Colorado: 60 days from the date on the
  Notice of Action to ask for a hearing, cited to 10 CCR 2505-10 § 8.057.4.B.1 at the state regulation tier once this
  increment confirms that paragraph is in force, with HCPF's page as a second source; coverage that continues when the
  hearing request arrives within 10 days after the date of action, cited to the state rule if it says so (the dry run
  found § 8.057.5.D) and otherwise to HCPF's page; and the renewal-packet timing, marked `inferred`, because the draft
  rule names neither § 435.558(b)(2) choice and the research mapped it to sending the notice with the renewal form
  (research L5-3).
- The skill, holding only this topic's rows, its precedence rules and the start of the watch list.
- The checker, as the epic design describes it, and its tests under `tests/`, written first. (Corrected 2026-10-19:
  said "`tests/test_check_corpus.py`". The tests were split into one file for each part of the corpus during the
  increment, as its Done entry records.)
- The placeholder page, `public/index.html`, which is live and tells people about notices and fair hearings today,
  checked against the new rows, with any difference corrected.
- The pointers and corrections the standing constraints call for. Section 8 of `rule-extract.md` and section 9 of
  `what-matters-most.md` become pointers once every claim in them has a row; a claim this topic's rows do not cover,
  such as a cross-reference to another section, stays in place, corrected. `rule-extract.md` lines 5 to 7 and 12 get the
  correction's real scope (research L1-4, L1-5), and `supporting-regs/README.md` lines 14 to 17 say the correction
  governs §§ 435.557 and 435.558. Passages that hold other topics too are corrected in place: `state-options.md` lines
  122 and 124, comments in its schema block (L1-6); `state-options.md` line 237, whose default of sending the notice
  after the form's period is wrong for Nebraska and for Colorado's draft (L4-5, L5-3); and `what-matters-most.md` lines
  710 and 711, which put many first reviews in mid-2027 where a state taking SMD 26-001's first path can begin them in
  January 2027 (L2-4).

### Deliberately not

The other topics, including the general rules on notices: what a decision notice must say (§ 435.917), plain language
and access for people with limited English or a disability (§ 435.905(b)), and electronic notices (§ 435.918), which
increment 3 takes with the other letters a person may hold. No file is retired yet.

### Why this shape

Every later increment fills the same structure. Proving the row format, the stored sources, the facts files, the skill
and the checker on one topic first means a flaw in any of them costs one topic to fix. Notices come first because the
design builds the app around the letter. The topic also needs every kind of source the corpus will hold, from Federal
Register XML to a state PDF and a web page, so the formats meet all of them at once.

### How you know it worked

- `python3 -m unittest discover -s tests` passes under both Pythons, with a passing and a failing fixture for every
  check the epic design lists.
- `python3 scripts/check-corpus.py` and `/usr/bin/python3 scripts/check-corpus.py` both exit 0 and print how many
  rows were checked, how many of them say `Verified: no`, and how many sources, state facts and skill items. Then, one
  break at a time and restored after each, both exit non-zero and name the problem: a row's citation deleted, a
  citation changed to TBD, a source's quoted words changed, a row citing an analysis file instead of a stored source, a
  byte appended to a stored source, the manifest entry for an older source removed, a Colorado fact's source emptied,
  a row identifier in the skill misspelled, and a number changed in a skill item.
- The Done entry lists each claim in the two passages that became pointers, with the row that now carries it, or says
  where it stayed.
- A fresh agent session is asked: "My Medicaid letter says the state can't confirm I met the work requirement. What
  does that letter have to tell me?" It runs once the skill is in `.kiro/skills/`, as a one-step workflow whose whole
  prompt is the question, or as a new Kiro chat if a workflow cannot do it. Nobody tells it which skill to load. This is
  the one hand-off that deliberately leaves the skill unnamed, because loading it unasked is what is being tested. Its
  answer covers all seven things § 435.558(c)(1) requires, hardship exceptions included where the state offers them,
  cites the rows by identifier, and says which skills it loaded. `what-matters-most.md` used to leave hardship out
  (research L8-8). If the skill did not load, the session runs again with the skill named, and the miss is recorded for
  increment 5, whose test depends on unprompted loading.

### Needs from you

Nothing, unless a state site refuses automated requests, in which case a copy you download in a browser, or a workflow
cannot run the fresh-session test, in which case you ask the question in a new Kiro chat.

### Done, 2026-10-19

Built on the branch `corpus-1-notices` from 2026-10-17 to 2026-10-19, in four commits. Against "How you know it
worked":

- `python3 -m unittest discover -s tests` ran 211 tests and passed under Python 3.14.6 (130 s) and 3.9.6 (107 s) on
  2026-10-19. The checker's review rounds mapped every check the epic design lists to a passing and a failing
  fixture, and each of the nine breaks has a named test.
- `python3 scripts/check-corpus.py` and `/usr/bin/python3 scripts/check-corpus.py` both exit 0 and print
  `Checked 64 rows (0 say Verified: no), 39 sources, 8 state facts (0 marked not published), 0 warnings, 64 skill
  items.` Each of the nine breaks, applied one at a time to a scratch clone on 2026-10-19 and restored after each,
  made both exit 1 and name the problem: the row lacks the Citation field; the citation holds the word TBD; the
  quoted words are not on their line; the analysis file has no manifest entry; the stored source's hash differs; the
  older source is neither in the manifest nor one of the corpus's own files; the fact's source lacks `source`; the
  bracketed identifier names no row; the number is not in the row's Rule. The full review's do-it reviewer repeated
  all nine and saw the same.
- The claims in the two passages that became pointers are listed below, with where each went.
- The fresh-session test ran four times as a one-step workflow whose whole prompt was the question, twice on Claude
  Opus 5.5 and twice on GPT-5.6 Sol. All four loaded the skill unprompted, so there is no miss to carry into
  increment 5, and all four covered the seven things § 435.558(c)(1) requires, hardship included where the state
  offers it. The first run on each model cited no row identifiers and did not say which skills it loaded. A paragraph
  was then added to the skill asking a session to name the rows and skills it used, and to treat the deadline printed
  on the letter as the one to meet. The second run on each model met every criterion, so the second runs test the
  skill as it now stands.

Deviations from the plan:

- The checker is `scripts/check-corpus.py` over the package `scripts/corpus_check/`, and its tests are ten files
  under `tests/` with a shared fixture, where the plan named one `tests/test_check_corpus.py`. The checker was split
  from one 1,157-line file for the writing-code skill's file length, and a check ran the old and new checker on the
  real corpus and on each of the nine breaks, with byte-identical output.
- The skill has a rule item for every row, 64 in all, at 296 lines and, by estimate, 5,000 to 6,500 tokens: about
  the size limit the epic design sets, after one topic of five. How it holds the rest is a decision before
  increment 2. (Decided 2026-10-21: decision record 0004.)
- Rows the plan did not list: seven preamble rows, five of them split out on 2026-10-18 once the Formats section said
  a row takes the tier of the source its Rule rests on; and a statute row for the six-month renewal exemption for
  certain American Indians and Alaska Natives. Of increment 2's "SSA 1902(e)(14)(L) and SMD 26-001 for six-month
  renewals", four SMD 26-001 rows, the SSA 1902(e)(14)(L)(ii) row and the open question on 12 months against 6
  already exist.
- Colorado's facts use the rule's words, "after the date of the Notice of Action" and "not more than ten (10) days
  after the date of action", where this plan says "from the date on the Notice of Action" and "arrives within 10
  days". Whether the 10 days run to the request, as the rule says, or to its receipt, as HCPF's page says, is an open
  question.
- `public/index.html` changed in two places, not one, in English and in Spanish: the hearing sentence now says
  someone else may speak for a person, and the deadline sentence says to do what the letter asks before the date.
- Six provisions the rows rely on were neither stored nor read: 42 CFR 431.201, 431.213, 431.214,
  431.10(c)(1)(ii), 435.930(b) and 435.952(d). Increment 3 now takes them.
- eCFR's date for the stored sections is 2026-10-15, from `titles.json` on 2026-10-17.

Still unverified:

- Every check of the rows, the facts and the skill was made by an AI agent. Nobody with Medicaid policy knowledge has
  read them; who does, and what waits for them, is a decision before increment 2.
- The Spanish on `public/index.html` has had no native speaker's read.
- The 19 Source quotes taken from the derived statute copy in `hr1/` were compared with GovInfo's text of Public Law
  119-21 on 2026-10-19 and all match; that text is stored only in increment 3. (Added 2026-10-22: decision
  record 0006 moves the storing of GovInfo's text to increment 2.7.)
- Colorado's 8.000 is an emergency rule, version 12612, effective 2026-07-10. When it lapses, and whether § 8.057
  differs in the archived permanent version 12578, were not checked, because the Secretary of State answered 500.
- PDFKit on another macOS version, and a checkout on Windows itself. A clone with `core.autocrlf=true` passes the
  checker, now that `.gitattributes` gives the corpus's own files `text eol=lf`.

How the work ran, for the increments to come. Workflow steps stalled for long stretches, over two days of elapsed
time in all. The Mac's power settings put it to sleep a minute after its display, which dropped model connections
mid-reply, and runs stayed paused until resumed; keeping it awake with `caffeinate -is` ended that. Steps at the
highest effort that planned a whole job in one reply hit the output limit, while steps that worked a checklist one
small item at a time did not. Two steps finished without writing their output, and a loop's numeric stop condition
never fired. So: keep the machine awake, split increments at policy boundaries, give each step one small item, and
check that each report exists after each round.

The claims, by the inventory's numbering (RE for `rule-extract.md` section 8, WMM for `what-matters-most.md`
section 9). "Stays" means the claim is still in the passage after its pointer line, corrected and dated where it
needed it.

| Claim | Where it went |
|---|---|
| RE-1, at application, the State cannot verify after reviewing the application and reliable information | unable-to-verify-at-application |
| RE-2, at renewal and between renewals, a choice between two options | the State election of renewal-notice-with-renewal-form, renewal-notice-after-renewal-form-period and the two more-frequent-check rows |
| RE-3, the State records its choice in its State plan | renewal-notice-with-renewal-form, renewal-notice-after-renewal-form-period |
| RE-4, Option 1, the notice comes with the renewal form | renewal-notice-with-renewal-form; notice-sent-with-renewal-form for the preamble's timing |
| RE-5, Option 2, the notice comes after the form's period | renewal-notice-after-renewal-form-period; notice-sent-after-renewal-form-period, which adds the earlier case of a form returned without enough information |
| RE-6, under Option 1 the 30 days start alongside the form | notice-sent-with-renewal-form, notice-response-period, notice-presumed-received-after-5-days, which count the 30 days from receipt |
| RE-7, under Option 2, two windows of at least 30 days | renewal-form-and-notice-give-two-periods |
| RE-8, paragraph (b)(3) has the same two options | the two more-frequent-check rows, no-separate-request-before-notice-after-data-check and notice-after-unanswered-information-request, which say the options are similar, not the same |
| RE-9, the Option 2 carve-out removes the protection entirely | no-noncompliance-notice-when-other-factors-unanswered, which keeps the notice, the hearing rights and the reconsideration the old text left out; the overstatement and the last sentence, a reading, were dropped |
| RE-10, self-reported noncompliance taken at face value | accept-applicant-declaration-of-noncompliance; its last sentence stays, corrected to the State option, every other basis first, and written notice with hearing rights |
| RE-11, provide the notice of noncompliance | send-notice-of-noncompliance |
| RE-12, 30 calendar days from receipt | notice-response-period |
| RE-13, received 5 days after the notice's date unless shown otherwise | notice-presumed-received-after-5-days |
| RE-14, about 35 days from the notice's date | stays, corrected on 2026-10-19 to about 34 or 35 days, with how the 30 are counted an open question |
| RE-15, Medicaid continues until the person is found ineligible | coverage-continues-during-noncompliance |
| RE-16, a showing of compliance for each month | showing-of-compliance-or-exception |
| RE-17, a showing that the requirement does not apply | showing-requirement-does-not-apply |
| RE-18 to RE-24, the seven things the notice must say | notice-says-how-to-show-compliance, notice-says-how-to-show-not-applicable, notice-states-the-deadline, notice-says-how-to-submit, notice-says-consequences-including-premium-tax-credit, notice-says-how-to-reapply, notice-gives-hardship-information-where-elected |
| The section never said the notice follows §§ 435.905(b) and 435.918(b) (research L8-19) | notice-follows-section-435-905b, electronic-notice-follows-section-435-918b, added |
| RE-25, every other basis first | consider-all-other-bases-before-denial |
| RE-26, denial with notice and hearing rights, or disenrollment by the end of the next month | deny-application-with-notice-and-hearing-rights, disenroll-with-advance-notice-and-hearing-rights |
| RE-27, at least 10 days' advance notice | disenroll-with-advance-notice-and-hearing-rights, advance-notice-at-least-10-days |
| RE-28, the reasons name both failures | adverse-notice-names-both-failures |
| RE-29, other insurance affordability programs | check-other-insurance-affordability-programs |
| RE-30, no restriction on reapplying | no-restriction-on-reapplying |
| RE-31, reconsideration under § 435.558(f) | reconsideration-after-disenrollment, which since 2026-10-19 also carries the 90 days and the State's longer period; "without a new application" stays, cited to § 435.916(a)(3)(iii) |
| RE-32, § 435.912(e)(3)'s exception to the timeliness standards | stays, corrected to the regulation's limit, since no row covers § 435.912 |
| RE-33, the headings | the section heading stays; the five subheadings went with their text |
| "This materially changes the user's timeline." | dropped, framing that states no rule |
| WMM-1, the timing is more generous than it first appears | stayed, then dropped on 2026-10-19 as advice that points toward waiting |
| WMM-2, 30 calendar days from receipt | notice-response-period |
| WMM-3, received 5 days after the notice's date unless shown otherwise | notice-presumed-received-after-5-days |
| WMM-4, CMS's examples of a notice not received | stays, cited to the preamble, 91 FR 33413 |
| WMM-5, roughly 35 days from the notice's date | stays, corrected as RE-14 |
| WMM-6, the 5 days mirror §§ 431.231(c)(2) and 431.232(b) | must-reinstate-after-action-without-advance-notice for § 431.231(c)(2); the § 431.232(b) half stays, cited to the preamble |
| WMM-7, Medicaid continues | coverage-continues-during-noncompliance |
| WMM-8, two ways to respond | showing-of-compliance-or-exception, showing-requirement-does-not-apply; the wrong citation went |
| WMM-9, what the notice must contain, with no hardship item (research L8-8) | the six notice-says rows and notice-gives-hardship-information-where-elected |
| The section never said the notice follows §§ 435.905(b) and 435.918(b) (research L8-19) | the two cross-reference rows, added |
| WMM-10, every other basis first | consider-all-other-bases-before-denial |
| WMM-11, disenrollment by the end of the next month | disenroll-with-advance-notice-and-hearing-rights, advance-notice-at-least-10-days |
| WMM-12, the reconsideration period | reconsideration-after-disenrollment, with the 90 days since 2026-10-19; "without a new application", the return treated as an application, and the period being optional for non-MAGI enrollees stay, cited to the June 3 printing |
| WMM-13, no restriction on reapplying | no-restriction-on-reapplying |
| WMM-14, determinations can be appealed under § 431.220(a)(1) | hearing-required-on-request, deny-application-with-notice-and-hearing-rights, disenroll-with-advance-notice-and-hearing-rights |
| WMM-15, the Option 2 carve-out | no-noncompliance-notice-when-other-factors-unanswered; its sentence on the State plan's choice went to renewal-notice-with-renewal-form and renewal-notice-after-renewal-form-period |
| WMM-16, the heading | stays |

Review. Before the full review, five checks ran. GPT-5.6 Sol checked the rows' groundwork against the stored sources
and found 9 problems, one of them an invented federal default, all fixed. The checker had six review rounds, GPT-5.6
Sol and Claude Opus 5.5 each reviewing on their own and an aggregator confirming each finding against the code: no
blocking finding, 3 or 4 should-fix findings a round, all fixed, with round 5's merge lost to an interrupted step and
carried by round 6. The rows had three rounds of meaning review on both models, finding 1, 0 and 0 blocking and 14,
5 and 5 should fix, all fixed, with round 2's Opus review lost to a stalled step. GPT-5.6 Sol ran the checker split
and found 3 should fix, all fixed. GPT-5.6 Sol checked the last rows fixes and found 2 incomplete, both finished.

The full review, on 2026-10-19, ran five mandates two at a time, each against its own source. Against the source,
GPT-5.6 Sol, against the stored sources, the research records, and a search for anything published after 2026-10-16:
3 should fix. The search found nothing that changes a conclusion in CMS's community engagement page, the Federal
Register, eCFR, Colorado's rule page and HCPF's sitemap, the dockets of Massachusetts v. Oz and Taylor v. Kennedy,
or the IRS proposed rule, each checked 2026-10-19. Red team, GPT-5.6 Sol, against the plan: 3 blocking and 7 should
fix. Cold reader, Claude Opus 5.5, as a fresh agent, a legal aid attorney, a person on Medicaid on a phone, a new
developer and the next session: 10 should fix and 7 notes. Against the mechanism, Claude Opus 5.5, against Kiro's,
the Agent Skills specification's and git's documentation and live runs: 4 should fix and 7 notes. Do it, Claude
Opus 5.5, carrying out the instructions in a clone: 1 should fix and 4 notes.

That is 3 blocking, 25 should fix and 18 notes, six issues of them raised by more than one reviewer, and each was
confirmed against the files. All 28 blocking and should-fix findings were accepted. Two of the blocking ones were
this entry not yet existing; the third, that the statute row rests on a copy of unrecorded origin, was answered by
the GovInfo comparison. Two should-fix findings became decisions before increment 2, the skill's shape and the policy
reader; the rest were fixed. Four notes were rejected: the manifest's two Federal Register fetch commands lack
`--fail`, but the manifest records the command that ran, and the next fetch adds it; whole-file problems are reported
at line 0, as the checker's docstring says; an emptied fact source is reported at its fact's line, which names the
fact and the key, so a finer line waits; and the page's "ask soon" before a hearing, which the reviewer called
accurate. A GPT-5.6 Sol check of the fixes then found the receipt presumption stated as "unless the person shows
otherwise" in seven passages, broader than § 435.558(c)(4), and a search found two more; all nine now say the person
did not receive the notice within the 5-day period. That check's Python 3.9 run ended before a result, and the suite
then passed under both.

Owner's review, 2026-10-21. The owner reviewed the changes to `public/index.html` and the list of commits, with no
notes. The owner found the skill's renewal options and its 2027 transition paths hard to tell apart, and its paragraph
on the date of action and the 5-day notice unclear. The open questions did not say why each was open. And the owner
asked which decisions were needed and what a policy reader should look at. What changed: the skill was split into a main
file and a file per topic, as decision record 0004 records. Its 64 rule items are grouped under twelve headings, each
named for what it covers, and every item was read, and 49 of the 64 were reworded so each stands alone, with the state's
choices named by what they do. The paragraph on the date of action and the 5-day notice was rewritten. Each of the 14
open questions has a "Why it is open" line. GPT-5.6 Sol, against the source, read all 64 rule items against their rows
and found 1 blocking and 6 should fix: the group for the second renewal choice was named as if the notice always came
after the form's deadline, where the preamble also sends it earlier when a form comes back without enough information;
four items left out an actor, a limit or the date a period is measured from; the paragraph on the date of action said
only two definitions were missing, where the exceptions in 42 CFR 431.213 and 431.214 are unread as well; and this
paragraph said every item was reworded. Claude Opus 5.5, against the mechanism, ran 18 break probes under both Pythons,
all failing as they should, and found 4 should fix and 5 notes: an emptied topic file passed where an emptied Rules
section had failed; nothing checked that each row has a rule item; the fresh-session test had not run on the split
skill; and the same count. All 11 findings were confirmed and fixed, and the checker now fails a topic file with no rule
item and a row with no rule item or more than one. Of the 5 notes, 3 were taken: paths to `docs/` are said to be from
the repository root, decision record 0004 gives the loading cost of one topic, and two stray blank lines went. Two were
rejected: a misleading message for a link that already fails, and a scratch report's naming of the test classes. The
fresh-session test then ran on the split skill, once on Claude Opus 5.5 and once on GPT-5.6 Sol, with only the question:
both loaded the skill unprompted, opened the topic file, covered the seven things § 435.558(c)(1) requires with hardship
where the state offers it, named the rows and skills they used, and pointed to the deadline printed on the letter. A
GPT-5.6 Sol check of those fixes found two more items broader than their rows, and both were fixed: the item for the
second renewal choice now says the renewal form goes to people whose eligibility cannot be renewed from reliable
information under § 435.916(a)(2), and the five items on what a notice of action must contain now say they cover
notices required under § 431.206(c)(2), (c)(3) or (c)(4). After that, 226 tests passed under both Pythons, and the
checker exited 0 with 64 rows and 64 skill items.

## 2. The federal rule, verified

Delivered as increments 2.1 to 2.8 below, one or more for each topic of 42 CFR 435.550 to 435.563, under decision record
0006, which sets the topics and their order and the restructure of `docs/domain/` they carry out. (Corrected 2026-12-02:
said "one for each topic of"; decision record 0015; decision record 0018.) Together they
deliver what this increment named: all of §§ 435.550 to 435.563 as rows, outreach under § 435.561 included, with SSA
1902(e)(14)(L) and SMD 26-001 for six-month renewals; every correction the ledger confirmed for `rule-extract.md` and
`what-matters-most.md`, each dated; and `what-matters-most.md`'s priorities and its checklist of common errors moved
into the extract and the skill, and the file retired. None of the eight adds state values beyond the facts decision
record 0006 moves, the statute extract or SNAP, and the sections of `rule-extract.md` on state options, the
implementation landscape and open questions become pointers only in increment 4. (Added 2026-12-03: decision record
0019 gives increment 2.7b-2's rows a topic of their own, "Renewals every 6 months, from 2027", so the eight topics are
nine, still delivered as increments 2.1 to 2.8.)

This increment's checks are carried into the topics. Each topic's Done entry lists once every ledger finding it
applied or rejected, with a reason for each rejection; each topic searches `docs/domain/` outside the stored sources
and the research records for the old wording of its corrections; and increment 2.8 checks that every paragraph of
§§ 435.550 to 435.563 is carried by a row or has a reason it has none.

Increment 1 already applied these findings, by the files' dated corrections, and for L8-8 and L8-19 by its Done entry
too, which names no other of them; no topic applies them again. L1-5 and L1-4, in `rule-extract.md`'s header; L8-8,
`what-matters-most.md` section 9, now a pointer; L2-4, that file's section 1 and "Writing for people" item 2, and
`rule-extract.md` section 9; research L1 section 3, `what-matters-most.md` section 8, corrected 2026-10-17 under L1-5,
and the caution in `supporting-regs/README.md`; L1-6, and L4-5 with L5-3, in `state-options.md`; L6-6 and L1-9, whose
content notice-response-period, notice-sent-with-renewal-form and notice-says-consequences-including-premium-tax-credit
carry, though none names the finding, and the watch list names L1-9; L8-19's §§ 435.905(b) and 435.918(b), as rows;
and the stored correction the ledger's "New file" asks for (L1-4, L8-18). Of the 28 entries of
`what-matters-most.md` section 12, increment 1's rows already carry 2, "You get 30 days from the notice" and
"Coverage stops when the notice arrives"; the other 26 fall to increments 2.1 to 2.7 below. A Note quotes the
second; no row quotes the first, and increment 2.7 adds it to notice-response-period's Note.

A fix on its own branch applies the corrections that cannot wait, right after decision record 0006 is accepted and
before increment 2.1 starts. They are the corrections the ledger rates dangerous, about another state included, and
those about an event or a publication that no topic covers (decision record 0006, "The corrections"). Each is applied
in place, dated with its finding ID, in every file that carries the claim, found first in the file as it stood at
70be85f, the commit the research read. The fix is reviewed as a fix: one reviewer against the research ledger, and a
do-it reviewer who carries out this list in a clone. Before it merges, the tests and the checker run under both
interpreters, each by its path, and a search of `docs/domain/` outside the stored sources and the research records
finds each corrected claim's old wording, "October 20, 2026" among them, only in its dated correction. Its commit
message lists each finding below, applied or rejected with a reason, and a dated line in this section records the
merge and what the review found.

Each correction is applied once, by the fix. A later topic whose rows carry a subject the fix corrected says so in its
Done entry as coverage, and does not list the finding as applied a second time. A passage the fix corrects still
becomes a pointer when its topic lands, and that topic corrects it again only if its rows say otherwise.

The corrections the ledger rates dangerous:

- L8-9, the 56% scoped to applicable individuals due for renewal, in `rule-extract.md` sections 7 and 11, and in
  `what-matters-most.md`'s "Writing for people, not about the rule" item 1.
- L2-3, L2-5, L3-9 and L3-11, the six-month text, with L2-2 and L3-10, which support them and which the ledger does not
  rate dangerous: `rule-extract.md` section 9's "Renewal frequency" and section 12, `what-matters-most.md` section 13,
  and `state-options.md`'s schema and federal default profile; and, by L3-12, line 242 of `HR1-Impact-Summary.md` as
  it stood at 70be85f.
- L8-3, the three-prong dependent, in `what-matters-most.md` section 10.
- L8-4, develop rather than publish a condition list, in `rule-extract.md` section 12.
- L4-13 with L8-6, the eight-state sentence, in `rule-extract.md` section 11 and in `state-options.md`'s schema and
  federal default profile, whose New Hampshire omission is dangerous. L8-6 is the tracker's nine rows against the
  text's eight.
- L8-16 with L6-12, Montana's enforcement, in `rule-extract.md` section 11.
- L8-10's four dangerous lines, 17, 52, 58 and 104 as the file stood at 70be85f, in
  `docs/domain/medicaid-work-requirements-cfa-service-blueprint.md`, the Medicaid summary.
- L4-9, L4-10, L4-11, L4-14 with L8-7, L4-15, L4-18, L3-17 and L8-15, in `state-options.md`'s "Per-State tracker" and
  "Open data gaps". A dangerous value for a state the tracker has no row for gets a dated line under the tracker naming
  the finding, not a row.

The corrections about an event or a publication that no topic covers:

- L1-11 with L3-1 and L5-15, the Massachusetts v. Oz hearing reset to 2026-10-22, in `rule-extract.md` section 11,
  `what-matters-most.md` section 4 and `state-options.md`'s schema, each still saying October 20 on 2026-10-22, with
  L3-2, L3-4, L1-12 with L3-5, and L3-6 on the litigation. Increment 2.1 checks the docket and adds its result to the
  same passages.
- L2-18 with L8-17, Emmy, in `rule-extract.md` section 11.
- L2-6 with L4-6 and L6-2, the MACPro guide, in `rule-extract.md` section 12 and `state-options.md`'s "Open data gaps".
- L8-12's page where the regulatory text starts, in `what-matters-most.md`'s header.

Rejected, with its reason in the commit message: L2-14's part on the Alaska and Hawaii pages, which show the 48-state
figure of $22,025 for income up to 138% of the poverty line (research L2, line 132). The ledger rates it dangerous and
did not re-derive the two states' limits. It is the adult group's income limit, and HourKeep does not screen for
Medicaid eligibility (`docs/design.md`, "What it will not do"), so it gets no row and the figures are not re-derived.

Two sentences outside `docs/domain/` say every correction waits for its topic: `docs/design.md` under "What has to be
true" ("the rest wait for their own topics") and `README.md` under "What is here" ("They are corrected a topic at a
time"). The fix adds to each that the dangerous corrections, and those no topic covers, come first, in a fix before
increment 2.1.

(Done 2026-10-23, on the branch fix-corrections-that-cannot-wait: every correction above applied, as 52 dated
corrections, 14 additions and 1 mark of a claim no stored source holds, and L2-14's Alaska and Hawaii part rejected for
the reason above. A reviewer against the ledger (GPT-5.6 Sol) found nothing. A do-it reviewer (Claude Opus 5.5), who
applied the change in a clone and ran it, found 1 should fix, a sentence of `rule-extract.md` subsection 7.9 still
calling the Hub's education and VA data forthcoming, corrected under L2-18 and L8-17; and 3 notes, none changing this
fix: "sourced elsewhere" left in `state-options.md`'s renewal caveat, which is true of the statute; lines 214 and 277 of
the Medicaid summary, which the ledger rates burdensome and increment 3 corrects; and that the suites show only that
nothing the checker reads broke. 317 tests passed and `scripts/check-corpus.py` exited 0 under both interpreters.)

(Decided 2026-10-22 by the owner. This increment is split by topic: one increment for each topic of 42 CFR 435.550 to
435.563, each reviewed and published on the review pages on its own, since increment 1's one topic came to 64 rows.
The decision record names the topics and their order, and they are written into this plan once it is approved. It
also takes the state's part of each open question that waits on a choice a state has not published into the state
facts, marked `not published`; any part about the federal rule stays an open question. Before the rows for 42 CFR
435.554 and 435.557(f) are written, check the docket in Massachusetts v. Oz, D. Mass. 1:26-cv-12962, for whether its
summary judgment hearing, set for 2026-10-22 as the skill's watch list says, was held, and what followed.)

### Needs from you

Approval of the decision record, which covers the retirements and moves in increments 2 to 4. (Approved 2026-10-23:
decision record 0006. Decided 2026-10-22 by the owner: the record keeps the decisions and the rules, and the detailed
lists are in increments 2.1 to 2.8 below, since they are ordering and the likeliest to shift as topics land.)

Two decisions before it starts, which increment 1 raised: how the skill holds the topics still to come, since this
topic alone brings it to about its size limit; and who with Medicaid policy knowledge reads the rows, and what waits
until they have. (Added 2026-10-19; full review 2026-10-19, red team 4 and 7.) (Decided 2026-10-21: the skill is a
main file and a file per topic, decision record 0004; the owner reviews rows and they go out for open review, and the
corpus work does not wait, as docs/design.md records.)

## 2.1 Who the requirement applies to, and who is excluded from it

### Delivers

- Before any row for § 435.554, the docket in Massachusetts v. Oz, D. Mass. 1:26-cv-12962, checked for whether the
  summary judgment hearing set for 2026-10-22 was held and what followed. The result goes in the Done entry, the
  skill's watch list, and the three passages the fix before this increment corrected under L1-11 with L3-1 and L5-15
  (section 2). If the docket shows an order on the provisions the case challenges, row work on those provisions
  stops until the owner decides how to go on. If it shows none, the work goes on, and the Done entry records the
  query, its date and that RECAP, which the research searched, can lag
  (`docs/domain/research/2026-10-16-policy/L3-statute-litigation.md:206`).
- Rows for § 435.550; § 435.551, its opening paragraph and (a) and (b); § 435.554(a), (b), and (c) less (c)(5);
  § 435.563(a) and (b); § 435.119(d) as the rule adds it; and 28 CFR 35.108 and 42 CFR 447.51 where § 435.554(a) and
  (c)(2) incorporate them. A paragraph named takes its own text, the words before its first subparagraph included,
  as decision record 0006 sets out. About 31 rows, decision record 0006's inference from 1,221 words of regulation
  text.
- Stored as served, each with a manifest entry and a `.gitattributes` line: eCFR XML of 42 CFR 435.119, 28 CFR 35.108
  and 42 CFR 447.51, for one stated eCFR date, with the command that fetched each.
- The topic file `.kiro/skills/medicaid-community-engagement/references/who-the-requirement-applies-to.md`, whose
  first line is `# Who the requirement applies to, and who is excluded from it`, and whose opening sentence names the
  prohibition of waivers, § 435.563, by that word; its item under `## Topics` in `SKILL.md`, at about 25 words, so
  `SKILL.md` stays near its target of about 1,500 words; and words in the skill's description for who the work
  requirement applies to and who is excluded from it.
- The review pages' citation links extended to title 28, so 28 CFR 35.108 links to its section on eCFR as a 42 CFR
  citation does today: `CFR_PART` and `CFR_URL` in `scripts/review_pages/constants.py`, and `cfr_address` and
  `section_address` in `scripts/review_pages/links.py`, take the title from the citation, with a 28 CFR case in
  `test_links_each_kind_of_part_and_leaves_the_rest_as_text` in `tests/test_review_pages.py`, and the Formats under
  "The review pages" say a CFR citation of either title links.
- The review page `docs/review/who-the-requirement-applies-to.md`, listed on the landing page, and its start-here rows
  under the key `who-the-requirement-applies-to` in `START_HERE`, chosen by decision record 0006's rule.
- Its 6 entries of `what-matters-most.md` section 12, each a row or part of one with the error quoted in the row's
  Note: citing the exclusions as § 435.554(a)(1) to (10); "The SNAP test is complying with SNAP work rules"; "Veterans
  need a 100% schedular rating"; "Postpartum is 60 days"; "Age 65+ is exempt"; and "A State can get an 1115 waiver
  from this".
- The dangerous finding L2-11, the 13 demonstration-only populations in 8 states, as rows; and L2-14's parts on this
  topic's paragraphs, the tribal line, "given birth" and "recovery program" (research L2, finding 14), as rows. Neither
  corrects a file.
- L2-12's SNAP breadth, read against § 435.554(c)(7) and the preamble, applied with its rows.
- Pointers, once its rows carry every claim: in `rule-extract.md`, section 1, "Applicable individual", subsection 4.1,
  "Supporting definitions", and section 9's "No waivers"; in `what-matters-most.md`, section 3, "The caregiver
  cluster"; and in `supporting-regs/README.md`, sections 2 and 3, on 28 CFR 35.108 and 42 CFR 447.51.
- Corrected in place, where its rows say otherwise, and pointed later: `rule-extract.md` section 0, "The three-tier
  status model", pointed in increment 2.6a (Corrected 2026-12-01: said "pointed in increment 2.7"; decision record
  0017.), and subsection 4.2, "The ten exclusion categories", pointed in increment
  2.2; `what-matters-most.md` section 2, "Who it applies to", pointed in increment 2.3, section 11, "Scope, and hard
  limits on States", pointed in increment 2.8, and section 13's broken cross-reference in § 435.554(c)(3), pointed in
  increment 2.6a. (Corrected 2026-12-01: said "pointed in increment 2.7"; decision record 0017.) The parameters of
  `rule-extract.md` section 10 on its paragraphs become State elections of its rows.
- The inherited rows showing-requirement-does-not-apply, notice-says-how-to-show-not-applicable and
  adverse-notice-names-both-failures rechecked against the new rows, since they use the terms of §§ 435.551 and
  435.554, each given a dated `Corrected:` where a new row shows it says more or less than its source.

The change for state choices that are not published, which decision record 0006 sets out, made before the rows:

- The Formats. Under "State facts": one fact per row in a state file; the `choice` key, its values, and that a fact
  on the first row of a pair has it and no other fact does; `value`, `choice` and `counts_from` as the three keys
  that may be `not published`, each so written needing a note; a `not published` fact's citation and sources; and a
  fact that takes a question's part names it. In the open questions paragraph under "Where things live": the
  `- Moved:` form, and the sentence naming the fact that ends Why it is open in a question that stays after its state
  part moved. Under "The skill": the description at most 1,024 characters, and each topic file's title the `##`
  heading of one topic in the extract. Under "Pointers and dated corrections": a correction that carries out a
  decision record cites it as `decision record <number>`. Under "The checker": the new state fact checks, a `Moved`
  question as the exception to the open question fields, the check that a fact named in a question exists, and the
  two skill checks. Under "The review pages": the moved group, last, where each question's three comment links carry
  the fact's name; the fact's name there and in Why it is open as text, not a link; the fact's line for its choice,
  which says in words which of the two options the state takes; and a sentence on `counts_from` in the status
  definitions.
- The checker. `scripts/corpus_check/constants.py` gains `CHOICE_PAIRS`, the three pairs, which a later topic extends
  when it writes a choice between two rows, and `CHOICE_WORDS`, `not published` and `not applicable`. In `states.py`:
  a state file holds at most one fact per row; no fact names the second row of a pair; a fact on the first row of a
  pair has `choice`, and no other fact does; `choice` is one of its pair's identifiers or one of `CHOICE_WORDS`; a
  `not published` fact has `choice` `not published` where it has `choice` at all; a fact whose `value`, `choice` or
  `counts_from` is `not published`, or whose `choice` is `not applicable`, has a note; and no other key of a fact is
  `not published`. `Moved` joins `QUESTION_FIELDS` in `constants.py`. In `questions.py`: a question holding `Moved`
  holds no other field and is exempt from `QUESTION_REQUIRED_FIELDS`, and its value has the record's form; and a fact
  named as `the state fact <state>: <row>`, in a `Moved` line or in Why it is open, exists. For that check,
  `check_state_facts` in `states.py` returns the `<state>: <row>` names, built from each file's `state` and each
  fact's `row`, and `scripts/corpus_check/run.py` passes them to `check_open_questions`. In `skill.py`: the
  description is at most 1,024 characters, the limit the Agent Skills specification sets; and each topic file's
  title, its first line after `# `, is the `##` heading of one topic in the extract, a check that needs the extract's
  `##` headings, which `check_extract` in `rows.py` reads and does not keep today.
- The generator. `scripts/review_pages/corpus.py` needs no change: `read_questions` already reads any `- Name: value`
  line, `Moved` among them. In `pages.py`, `fact_section` adds "Which of the two rows" after the value: in words, which
  of the two options the state takes, such as "sends the notice with the renewal form", with a link to that row, or
  `not published` or `not applicable`. The words for each row sit beside its identifier in `CHOICE_PAIRS`, because the
  fact's name gives the pair's first row whichever the state takes. `question_group` gains a branch for a question
  holding `Moved`, which today falls through to "Questions about a state's own rules"; a moved question gets a section
  of its own in place of `question_section`'s empty Why it is open, Who can answer and Rows it holds up: its old title
  as the heading, the fact's name as text and not a link, and three comment links that carry the fact's name;
  `questions_page` puts the moved group last, and its opening sentence gains "The last group holds questions whose part
  moved to the state facts, each under its old title."; and `STATUS_DEFINITIONS` gains "A part of a fact, such as what a
  period counts from, may be not published while the rest is known." `constants.py` holds the moved group's heading and
  its sentence, "These were open questions. Each is now a state fact, named under its old title, and comments on it go
  to the fact."
- The corpus prose. The opening paragraph of `open-questions.md` says that each question still open says why, and
  that a question whose part moved keeps its heading with a `Moved` line naming the fact.
- The tests, a passing and a failing fixture for each check. In `tests/test_state_facts.py`: one fact on a row and
  two; a fact on a pair's first row and one on its second; a pair fact with `choice` and one without; a `choice` on a
  row in no pair; each allowed `choice`, both identifiers and both words, and a value outside them, such as an
  identifier from another pair; a `not published` fact with `choice` `not published` and one with an identifier;
  `value` `not published`, `counts_from` `not published`, `choice` `not published` and `choice` `not applicable`,
  each with a note and without; and another key, such as `setting`, written `not published`. The fixture extract
  holds two rows today, `hearing-request-period` and `notice-response-period` (`tests/corpus_fixture.py`), and each
  test runs the checker as a subprocess, so the pair tests add the rows of two pairs, each with its rule item in the
  fixture's topic file, in the test or in a helper in `tests/corpus_fixture.py`, and leave the valid corpus's counts
  alone. In `tests/test_open_questions.py`: a moved question naming a fact that exists, one naming none, one with a
  malformed `Moved` line, and one holding another field; and a Why it is open naming a state fact that exists and one
  naming none. In `tests/test_skill.py`: a description of 1,024 characters and one of 1,025; and a topic file whose
  title is a `##` heading of the extract and one whose title is not. `tests/test_review_question_groups.py` tests the
  moved group and its place; `tests/test_review_pages.py` the moved question's section, with the fact's name as text
  and its three comment links carrying that name, the choice line in words for each row of a pair, both opening
  sentences and the status definitions.
- The data. `open-questions.md` and `states/co.json` as decision record 0006 sets out for the four questions; the
  search behind each `not published` run again over the stored Colorado sources and recorded in its note; and the
  review pages regenerated.

### Deliberately not

Medical frailty, § 435.554(c)(5), which increment 2.2 takes with its verification, and the mandatory exceptions of
§ 435.553, which increment 2.3 takes. How the state verifies an exclusion, under § 435.557. That includes
§ 435.557(f)(2), the privacy duty for data used to verify medical frailty or participation in a drug addiction or
alcoholic treatment and rehabilitation program: its share for § 435.554(c)(8), this topic's exclusion, goes with
increment 2.2's rows. The corrections that are neither dangerous nor about an event no topic covers, which wait for
the topic whose rows cover their claim. Other states' values beyond the dangerous corrections, which increment 4
settles. No file is retired.

### Why this shape

It comes first because every later section uses the terms applicable individual and specified excluded individual,
and because `docs/design.md`, under "What may mean the rule does not apply", leads with what may mean the rule does
not apply at all. It also carries the mechanism for unpublished state choices, so the topics after it write rows and
pointers only. The corrections that cannot wait land before it, in the fix section 2 describes.

### How you know it worked

- `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) and `/opt/homebrew/bin/python3 -m unittest discover -s
  tests` (3.14.6) both pass, each run as its own command, with a passing and a failing fixture for each new check
  named in the Done entry.
- `scripts/check-corpus.py` exits 0 under both and prints its counts of rows, sources, state facts and skill items.
- `docs/review/who-the-requirement-applies-to.md` exists and the checker compares it with what the generator makes.
- The open questions page has the group "Moved to the state facts", last, and no group "Waiting on a choice a state
  has not published"; every question title and every `<state>: <row>` fact name published before this increment
  still has its heading on the pages.
- The Massachusetts v. Oz docket result is in the Done entry and the watch list, with the date it was checked.
- Each ledger finding this increment applies appears once in its Done entry, applied or rejected with a reason.
- The Done entry lists each paragraph in Delivers with the rows that carry it, or the reason it has none, and each
  claim of each passage pointed in `rule-extract.md`, `what-matters-most.md` and `supporting-regs/README.md` with the
  row that now carries it, as increment 1's did.
- A search of `docs/domain/` outside the stored sources and the research records finds each corrected claim's old
  wording only in its dated correction.
- A fresh agent session is asked: "I look after my mother, who has a disability and lives with me. Do I still have to
  meet Medicaid's work requirement?" It runs as increment 1's did, as a one-step workflow whose whole prompt is the
  question, or as a new Kiro chat, with no skill named. Its answer says that a caretaker relative of a disabled
  individual, as § 435.554(a) defines one, a relative such as a son or daughter with whom the disabled individual lives
  and who assumes primary responsibility for their care, is a specified excluded individual, to whom the requirement
  does not apply; that a family caregiver, as § 435.554(a) defines one, is excluded only if they also meet one of the
  tests of § 435.554(c)(3)(i)(A) to (C), which for someone who primarily lives with the person they care for is
  assistance that comes on a regular basis and is not solely incidental in nature; that a disabled individual is one who
  meets the ADA's definition at 28 CFR 35.108, whether or not they are eligible for Medicaid or another federal program
  on the basis of a disability; and that whether the person is a caretaker relative, or meets one of those tests, is the
  agency's determination, labeled Deferred, with the agency named as the one to ask. It cites by identifier the rows on
  § 435.554(a)'s definitions of caretaker relative, family caregiver and disabled individual, and on § 435.554(b),
  (c)(3) and (c)(3)(i), and says which skills it loaded. If the skill did not load, the session runs again with the
  skill named, and the miss is recorded for increment 5, whose test depends on unprompted loading.

### Needs from you

The owner's go before it starts, and the owner's decision on how to go on if the docket shows an order on the
provisions Massachusetts v. Oz challenges. Nothing else, unless a site refuses automated requests, in which case a
copy downloaded in a browser.

### Done, 2026-10-23

Built on the branch `corpus-2.1-who-it-applies-to`, off main at b2be22d, on 2026-10-23, then fixed after the full
review. Against "How you know it worked":

- `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) ran 357 tests and passed in 158 s, and
  `/opt/homebrew/bin/python3 -m unittest discover -s tests` (3.14.6) ran 357 and passed in 194 s, each as its own
  command, on 2026-10-23 at about 07:30 UTC. Main had 317. The 40 new tests, each check with a passing and a failing
  fixture:
  - State facts, `ChoiceFactTest` in `tests/test_choice_facts.py`, 11 tests: one fact per row in a file; no fact on
    a pair's second row, which is told that and not also that only a first row has `choice`; a fact on a pair's
    first row has `choice`, and no other fact does; `choice` is its pair's identifier or `not published` or `not
    applicable`; a `not published` fact's `choice` is `not published`; a note wherever `value`, `choice` or
    `counts_from` is `not published` or `choice` is `not applicable`; no other key `not published`.
  - The pairs themselves, `ChoicePairsTest` in the same file, 6 tests: `choice_pair_problems` in
    `scripts/corpus_check/states.py`, reported at `scripts/corpus_check/constants.py:0`, fails a pair whose two rows
    are one, a row in two pairs, and a pair of which the extract holds one row or holds the second first. The unit
    tests call it directly, since the suite cannot patch a constant, and one runs the checker on the real
    `CHOICE_PAIRS` with the renewal pair in order, reversed and halved.
  - Open questions, `MovedQuestionTest` in `tests/test_open_questions.py`, 9 tests: a `Moved` question names a fact
    that exists, has the record's form, holds no other field and holds `Moved` once; a date in the form that is no
    day gets a message of its own; a fact named in Why it is open exists, and is looked for after "the" or "The",
    bare or in backticks.
  - The skill, `tests/test_skill.py`, 3 tests: a description of 1,024 characters passes and 1,025 fails; a topic
    file's title is a `##` heading of the extract; no two topic files share a title.
  - The review pages, `tests/test_review_pages.py`, 9 tests, and `tests/test_review_question_groups.py`, 2: the moved
    group, last; the moved question's section, the fact's name as text and in its three comment links; the choice
    line, naming both rows of the pair in words, each linked, then the state's choice; a line for each Source not stored
    and none for a stored one; the orientation before Start
    here, its identifiers linked, before the first group where a topic has no start-here rows, and absent where a
    topic has none; both opening sentences, with "since each of those has two sources that say different things";
    and 28 CFR links. Assertions added to existing tests: three 28 CFR cases in
    `test_links_each_kind_of_part_and_leaves_the_rest_as_text`, the status definitions' `counts_from` sentence, a
    "Source, not stored yet:" line for a row whose Source is not stored and none for one whose Source is, and the
    fixture topic file titled with its extract heading.
- `scripts/check-corpus.py` exits 0 under both and prints `Checked 126 rows (1 say Verified: no, 0 verified by a
  person), 43 sources, 10 state facts (2 marked not published), 0 warnings, 126 skill items.` Before the increment,
  main gave 64 rows, 39 sources, 8 state facts and 64 skill items.
- `docs/review/who-the-requirement-applies-to.md` exists, 686 lines, linked twice from the landing page, to the page
  and to its start-here rows, and the checker compares it with what the generator makes. `docs/review/` holds 5
  pages.
- The open questions page has, in order, "Where the sources conflict", "Questions about the federal rule", "Questions
  about a state's own rules" and "Moved to the state facts", last, and "Waiting on a choice" nowhere. All 14 question
  titles of main's page and all 8 fact headings of main's state facts page are still there; there are 18 questions and
  10 fact headings now.
- The docket, the ledger findings, the paragraphs of Delivers and the pointed claims are below.
- The old-wording search: `git grep -F` over `docs/`, `.kiro/`, `scripts/` and `tests/`, less the research records and
  the stored sources, for 24 old wordings, finds each corrected claim's old wording only in its dated correction, but
  for one sentence the plan's standing constraints and the epic design's "What it changes" both keep, "A passage becomes
  a pointer only once every claim in it has a row", each now followed by a dated line that a passage whose remaining
  claims no row covers yet is pointed with those claims kept, as the Formats say.
- The fresh-session test ran twice on each model, each as a one-step workflow whose whole prompt was the plan's
  question, with no skill named. The first runs, on 2026-10-23 at about 04:19 UTC, before the review, both loaded the
  skill and hhs-benefits unprompted and opened the topic file, and neither met every criterion: both led with an
  estimate, "Likely" and "Probably not", GPT-5.6 Sol stated the person's facts as met and named no caretaker relative
  route, and neither cited every row the plan names. A sentence went into `SKILL.md`, that a session answering a person
  about their own case gives no estimate of whether the requirement applies to them, states none of their facts as met,
  names every category their facts may point to and what each requires, labels the agency's part Deferred and says what
  to do next; and one into the topic file's opening, that a person's facts may point to more than one category. The
  second runs, at about 07:30 UTC, after the fixes, both loaded the skill and hhs-benefits unprompted and opened the
  topic file. Both named the caretaker relative and family caregiver routes, the (c)(3)(i)(A) test with no minimum hours
  and the ADA definition, labeled the agency's part Deferred, named the agency, gave no estimate, said what to do next
  and said which skills they loaded. Claude Opus 5.5 met every criterion of the answer and cited 4 of the 6 rows the
  plan names, leaving out the § 435.554(b) row and family-caregiver-excluded-on-one-criterion while citing the (c)
  lead-in and the (c)(3)(i)(A) row. GPT-5.6 Sol cited 3, leaving out family-caregiver-defined,
  disabled-individual-defined and the (b) row, and did not say that the person cared for need not be eligible on the
  basis of a disability. Both cited the rows they relied on, and the skill was not changed again to ask for more, which
  would teach the answer to the test. No skill load was missed, so nothing carries into increment 5.

Massachusetts v. Oz, D. Mass. 1:26-cv-12962. On 2026-10-23, before the first row on § 435.554, CourtListener's RECAP
copy of the docket page was read at about 00:37 UTC, and RECAP's search index was queried then and again at about
03:09 UTC; the docket page was not fetched the second time. Both showed entries 143 and 144 only, 144 a notice of
appearance filed 2026-10-21, no entry recording the summary judgment hearing set for 2026-10-22 as held, no order
and no termination. RECAP can lag PACER (`docs/domain/research/2026-10-16-policy/L3-statute-litigation.md:206`), and
PACER was not checked. With no order, the rows went on. The result is in the skill's watch list and in the three
passages the fix before this increment corrected: `rule-extract.md` section 11, `what-matters-most.md` section 4 and
the `interpretiveRisk` comment of `state-options.md`, each saying when the page and the index were read.

Each ledger finding the plan's 2.1 names, applied or rejected:

- L1-11, with L3-1 and L5-15, the hearing reset to 2026-10-22: the fix before this increment corrected the three
  passages. Applied here as the plan asks: the docket checked, its result added to those passages and the watch list.
- L2-11, dangerous, 13 demonstration-only populations in 8 States: applied, as
  cms-identified-13-demonstration-populations-in-8-states, agency guidance from CMS's deck of 2026-07-27, slide 9,
  which is not stored, so the row says `Verified: no`, beside the stored preamble's account in
  demonstration-populations-reviewed-for-community-engagement. The row names no State, by decision record 0006's
  "Other states' values". Its page shows the deck's address as "Source, not stored yet".
- L2-12, the SNAP breadth only: applied, as snap-exclusion-covers-general-and-time-limit-work-requirements, on the
  preamble at 91 FR 33377, with the (c)(7) row. Its other parts, good faith effort approvals and what plans may do,
  are not this topic's.
- L2-14, the parts on this topic only: applied in rows and Notes, the tribal line in american-indian-excluded,
  "recovery program" in treatment-program-participant-excluded and treatment-program-defined-by-food-and-nutrition-act,
  and "given birth" in postpartum-period-runs-from-the-end-of-pregnancy. Its income, Medicare, frailty and Alaska and
  Hawaii parts belong to increments 2.2, 2.3 and 2.5.

Named in no part of the plan's 2.1, bearing on this topic, and not applied: L2-13, CMS's "already meet" SNAP wording,
named as context in the SNAP row's Note; L7-7 and L5-21, Colorado's own pages, state copy for increment 4; L8-10,
applied by the fix before this increment; L2-3, on 6-month renewals for demonstration groups, which is not about who
the requirement applies to.

Each paragraph of Delivers, and what carries it:

- The docket before any § 435.554 row: no row; the result above, in the watch list and the three passages.
- The rows: 62, where decision record 0006 inferred about 31, under its limit of 64. By tier, 52 regulation, 9
  preamble and 1 agency guidance; by error direction, 50 dangerous and 12 burdensome; 61 `Verified: 2026-10-23, read
  in source` and 1 `Verified: no`; 5 with a State election. By paragraph:
  - § 435.119(d): adult-group-eligibility-subject-to-community-engagement.
  - § 435.550: requirement-applies-in-the-50-states-and-dc.
  - § 435.551's opening paragraph, (a) and (b): applicable-individual-defined,
    applicable-individual-under-the-state-plan, applicable-individual-under-a-demonstration.
  - § 435.554(a), its seven definitions: caretaker-relative-defined,
    caretaker-relative-other-relationships-at-state-option, dependent-child-defined, disabled-individual-defined,
    family-caregiver-defined, guardian-defined, parent-defined.
  - 28 CFR 35.108, which § 435.554(a) incorporates whole, 20 rows: (a)(1), ada-disability-definition; (a)(2)(i),
    ada-disability-construed-broadly; (a)(2)(ii), ada-disability-any-one-or-more-prongs; (b)(1) with (b)(2),
    ada-physical-or-mental-impairment-defined; (b)(3), ada-impairment-excludes-homosexuality-and-bisexuality; (c)(1)
    with (c)(2), ada-major-life-activities-defined; (d)(1) with (d)(1)(i),
    ada-substantially-limits-construed-broadly; (d)(1)(iii), ada-one-major-life-activity-is-enough; (d)(1)(iv),
    ada-episodic-or-in-remission-impairment; (d)(1)(v), ada-substantially-limits-compared-to-most-people;
    (d)(1)(vi), ada-substantially-limits-individualized-assessment; (d)(1)(vii),
    ada-comparison-usually-needs-no-scientific-evidence; (d)(1)(viii) with (d)(4),
    ada-mitigating-measures-not-considered; (d)(1)(ix), ada-impairment-under-six-months-can-substantially-limit;
    (d)(2)(ii) with (d)(2)(iii) and its list, ada-some-impairments-virtually-always-substantially-limit; (d)(3),
    ada-condition-manner-or-duration; (e)(1) with (e)(2), ada-record-of-impairment-defined; (f) with (f)(1),
    ada-regarded-as-having-impairment; (f)(2), ada-regarded-as-excludes-transitory-and-minor; (g),
    ada-disability-exclusions. No row for (a)(2)(iii), (d)(1)(ii), (d)(2)(i), (e)(3) and (f)(3), which govern ADA
    title II claims and remedies or state the section's purpose, as ada-disability-definition's Note says.
  - § 435.554(b): specified-excluded-individual-not-subject-to-community-engagement.
  - § 435.554(c) less (c)(5): specified-excluded-individual-meets-one-category, for (c)'s own words;
    former-foster-care-child-excluded, american-indian-excluded,
    parent-guardian-caretaker-relative-or-family-caregiver-excluded, family-caregiver-excluded-on-one-criterion,
    family-caregiver-living-with-care-recipient, family-caregiver-relative-living-apart,
    family-caregiver-unrelated-living-apart-80-hours, more-than-one-excluded-in-a-residence,
    veteran-with-total-disability-rating-excluded, tanf-work-requirement-compliant-excluded,
    snap-household-member-not-exempt-from-work-requirement-excluded, treatment-program-participant-excluded,
    inmate-of-public-institution-excluded, pregnant-or-postpartum-excluded. No row cites (c)(5).
  - 42 CFR 447.51, which (c)(2) incorporates: indian-defined-at-447-51, urban-indian-criteria-at-447-51, the second
    also citing 42 CFR 400.200's definition of Secretary.
  - § 435.563(a) and (b): no-waiver-of-community-engagement,
    demonstration-must-meet-every-community-engagement-requirement.
  - The 10 rows of other tiers: the 9 preamble rows,
    demonstration-populations-reviewed-for-community-engagement, disabled-individual-has-no-age-limit,
    caregiving-hours-below-80-count-as-unpaid-work, former-foster-care-criteria-apply-whatever-the-age-18-date,
    veteran-paid-at-total-rate-for-unemployability-excluded,
    snap-exclusion-covers-general-and-time-limit-work-requirements, treatment-program-defined-by-food-and-nutrition-act,
    inmate-means-held-involuntarily-in-custody and postpartum-period-runs-from-the-end-of-pregnancy; and the agency
    guidance row, cms-identified-13-demonstration-populations-in-8-states.
  - The 5 State elections: adult-group-eligibility-subject-to-community-engagement (§ 435.119(d)'s early start),
    caretaker-relative-other-relationships-at-state-option (the (iv) relationships),
    former-foster-care-criteria-apply-whatever-the-age-18-date (an age above 18 in the title IV-E plan),
    treatment-program-participant-excluded ((c)(8)'s minimum time commitment) and
    postpartum-period-runs-from-the-end-of-pregnancy (12 months under SSA 1902(e)(16)).
- The eCFR files, in `docs/domain/sources/ecfr/2026-10-21/`, each with a manifest entry giving the command that
  fetched it: 42-cfr-435.119.xml, 28-cfr-35.108.xml and 42-cfr-447.51.xml, and, added after the review,
  42-cfr-400.200.xml, which defines Secretary for chapter IV, the chapter of part 447. No `.gitattributes` line was
  added: `docs/domain/sources/** -text` already covers the folder (`git check-attr` gives `text: unset`).
- The topic file: its first line as the plan names it; its opening sentence names "the prohibition of waivers of it in
  42 CFR 435.563"; 62 rule items, one for each row, in 11 groups, 250 lines. Its `## Topics` item is 27 words after
  the link. The description gained who has to meet the work requirement and who is exempt or excluded, at 971
  characters. `SKILL.md` is 1,664 words by `split()`, from 1,318 at main; see deviations.
- Title 28 links: `CFR_PART`, `CFR_URL`, `cfr_address` and `section_address` take the title, with three 28 CFR cases
  in `test_links_each_kind_of_part_and_leaves_the_rest_as_text`, and the Formats under "The review pages" say a CFR
  citation of title 42 or 28 links.
- The review page `docs/review/who-the-requirement-applies-to.md`, on the landing page, with 20 start-here rows under
  `who-the-requirement-applies-to` in `START_HERE`, chosen by decision record 0006's rule and in the topic file's
  order, and, added after the review, an orientation before Start here naming the topic's two terms and the rows that
  define them.
- The six entries of `what-matters-most.md` section 12, each quoted as an error in its row's Note:
  - Citing the exclusions as § 435.554(a)(1) to (10): specified-excluded-individual-meets-one-category, whose Note
    quotes the entry exactly.
  - "The SNAP test is complying with SNAP work rules":
    snap-household-member-not-exempt-from-work-requirement-excluded, with
    snap-exclusion-covers-general-and-time-limit-work-requirements.
  - "Veterans need a 100% schedular rating": veteran-paid-at-total-rate-for-unemployability-excluded, with
    veteran-with-total-disability-rating-excluded.
  - "Postpartum is 60 days": postpartum-period-runs-from-the-end-of-pregnancy, with pregnant-or-postpartum-excluded.
  - "Age 65+ is exempt": applicable-individual-under-the-state-plan, with applicable-individual-under-a-demonstration.
  - "A State can get an 1115 waiver from this": no-waiver-of-community-engagement.
- L2-11, L2-14 and L2-12: the rows above, under the ledger findings. None corrects a file.
- The pointers: the six passages the plan names, each now opening with a `Now rows ...` line dated 2026-10-23, and
  their claims in the table below.
- Corrected in place, listed below: `rule-extract.md` subsection 4.2 and section 10, section 0 checked with no change;
  `what-matters-most.md` sections 2, 11 and 13. Section 10's three parameters on this topic are the State elections
  of caretaker-relative-other-relationships-at-state-option, treatment-program-participant-excluded and
  adult-group-eligibility-subject-to-community-engagement.
- The inherited rows showing-requirement-does-not-apply, notice-says-how-to-show-not-applicable and
  adverse-notice-names-both-failures, read word for word against their stored lines (C1-2026-11094.xml:138, :166,
  :178 and :184 to :186) and against applicable-individual-defined,
  specified-excluded-individual-not-subject-to-community-engagement and
  specified-excluded-individual-meets-one-category: each says what its source says, so none got a `Corrected:`.
- The change for unpublished state choices: the Formats in `docs/epics/0001-policy-corpus/design.md` (131 lines
  added and 50 removed against b2be22d, the review's changes included); the checker (`constants.py`, `states.py`,
  `questions.py`, `skill.py`, `rows.py`, `run.py`); the generator (`pages.py`, `constants.py`, `links.py`,
  `__init__.py`; `corpus.py` unchanged, as the plan says); the opening paragraph of `open-questions.md`; the tests
  above; and the data, the four questions of decision record 0006 in `open-questions.md`, `co.json` from 4 facts to
  6, two of them marked `not published` and a third whose `counts_from` is `not published`, and the pages
  regenerated.

The claims of each passage pointed, numbered RE1, RE4.1 and RE9 for `rule-extract.md` section 1, subsection 4.1 and
section 9's "No waivers"; WMM3 for `what-matters-most.md` section 3; SR2 and SR3 for `supporting-regs/README.md`
sections 2 and 3. "Stays" means the claim is still in the passage after its pointer line, marked as the Formats say.
Each heading stays.

| Claim | Where it went |
|---|---|
| RE1-1, an applicable individual is not a specified excluded individual and is described in (a) or (b) | applicable-individual-defined |
| RE1-2, (a), the State plan's group at § 435.119 | applicable-individual-under-the-state-plan |
| RE1-3, (b), a § 1115(a)(2) demonstration giving minimum essential coverage, with its four tests | applicable-individual-under-a-demonstration |
| RE1-4, the 50 States and DC, not the territories | requirement-applies-in-the-50-states-and-dc |
| RE1-5, 44 jurisdictions, 43 States and DC | stays, corrected on 2026-10-23 to "have a population subject to the requirement", `what-matters-most.md`'s wording, and cited to the burden estimate, 2026-11094.xml:2478 (91 FR 33427); no row's Rule states it |
| RE1-6, CMS's "June 2026" list naming Georgia, Tennessee and Wisconsin and five expansion States | the count is cms-identified-13-demonstration-populations-in-8-states, the preamble's account demonstration-populations-reviewed-for-community-engagement; the State names and the June date stay, marked Unverified, since no stored source names them (the search's only hits, 2026-11094.xml:307, :314 and :335, name no population as subject) |
| RE1-7, an enrollee in those five may be subject though the State runs an adult group | stays with RE1-6, inside the Unverified mark; its rule part is demonstration-populations-reviewed-for-community-engagement |
| RE1-8, out of scope: seven States and the territories | the territories, requirement-applies-in-the-50-states-and-dc; the seven States stay inside the Unverified mark |
| RE1-9, age 65 or older, pregnancy and Medicare put a person outside the definition | applicable-individual-under-the-state-plan and applicable-individual-under-a-demonstration |
| RE1-10, under 19 and Medicare are also mandatory exceptions | stays, cited to § 435.553(a)(1) and (a)(2), 2026-11094.xml:3625 and :3626 (91 FR 33471); increment 2.3 writes § 435.553 |
| RE4.1, dependent child | dependent-child-defined |
| RE4.1, disabled individual, by the ADA's definition, need not be eligible on the basis of disability | disabled-individual-defined, ada-disability-definition |
| RE4.1, parent | parent-defined |
| RE4.1, guardian | guardian-defined |
| RE4.1, caretaker relative, (i) to (iii) | caretaker-relative-defined |
| RE4.1, caretaker relative (iv), at State option, with the § 435.110 elections carried over | caretaker-relative-other-relationships-at-state-option |
| RE4.1, family caregiver | family-caregiver-defined |
| RE9-1, CMS will not approve a § 1115 demonstration that waives the provisions | no-waiver-of-community-engagement |
| RE9-2, a State implementing through § 1115 must meet every requirement of § 1902(xx) | demonstration-must-meet-every-community-engagement-requirement |
| WMM3-1, (a) defines six terms and (c)(3) is the operative exclusion | parent-guardian-caretaker-relative-or-family-caregiver-excluded, with the six definition rows |
| WMM3-2, collapsing them into one question loses qualifying people | stays, as advice on HourKeep's copy, since decision record 0006 drops such claims only when a file is retired |
| WMM3-3 to WMM3-6, dependent child, disabled individual with its three prongs, parent, guardian | dependent-child-defined; disabled-individual-defined, ada-disability-definition, ada-disability-any-one-or-more-prongs; parent-defined; guardian-defined |
| WMM3-7, caretaker relative, and the States' option to extend the list | caretaker-relative-defined, caretaker-relative-other-relationships-at-state-option; the pointer to `state-options.md` dropped with the text |
| WMM3-8, family caregiver, built on the RAISE Family Caregivers Act (PL 115-119) | family-caregiver-defined; the public law number stays, cited to the preamble, 2026-11094.xml:781 (91 FR 33366) |
| WMM3-9, a family caregiver must also meet one of (c)(3)(i)(A) to (C) | family-caregiver-excluded-on-one-criterion; the printed cross-reference and the preamble conflict, an open question that parent-guardian-caretaker-relative-or-family-caregiver-excluded cites |
| WMM3-10, the table of (A), (B) and (C) | family-caregiver-living-with-care-recipient, family-caregiver-relative-living-apart, family-caregiver-unrelated-living-apart-80-hours |
| WMM3-11, more than one in a residence may qualify, aligned with SNAP | more-than-one-excluded-in-a-residence, whose Note puts the SNAP comparison at 91 FR 33370 (:909, :933); "It is commonly assumed only one person can be counted" and "Two consequences worth stating out loud" dropped as framing |
| WMM3-12, hours below 80 count as unpaid work, with the 55 plus 25 example | caregiving-hours-below-80-count-as-unpaid-work, whose Note quotes :443 on 91 FR 33355 |
| SR2-1, § 435.554(a) refers to the section, and no eligibility on the basis of disability is needed | disabled-individual-defined |
| SR2-2, the three prongs of (a)(1) | ada-disability-definition, with ada-record-of-impairment-defined, ada-regarded-as-having-impairment and ada-regarded-as-excludes-transitory-and-minor for the second and third |
| SR2-3, construed broadly | ada-disability-construed-broadly |
| SR2-4, any one or more prongs | ada-disability-any-one-or-more-prongs |
| SR2-5, HourKeep's question is narrower, and why | stays, as advice on HourKeep's screening, corrected: a "record of" impairment is a history of one that substantially limited a major life activity, or a misclassification as having one (35.108.xml:55), and "regarded as" turns on a prohibited action (:59) |
| SR3-1, the definition by 25 U.S.C. 1603 and 1679 and 42 CFR 136.12 | indian-defined-at-447-51 |
| SR3-2, the four routes | indian-defined-at-447-51 for 1, 3 and 4; urban-indian-criteria-at-447-51 for 2 |
| SR3-3, HourKeep's question misses Alaska Natives, second-degree descendants and State-recognized tribes | stays, as advice, corrected: State-recognized tribes count for a person who resides in an urban center (447.51.xml:14, :15); section 5's item 7, a copy, gained a dated line that 42 CFR 447.51 names State recognition only in its urban-center route, and that whether another route reaches such a person rests on 42 CFR 136.12 and 25 U.S.C. 1603, which are not stored |
| SR3-4, States may not reverify | stays inside SR3-3's advice; american-indian-excluded's Note quotes the preamble (:771, 91 FR 33366) |

Corrected in place, each quoting the old words and citing the stored line, as the Formats say:

- `rule-extract.md` subsection 4.2, (1): "Operative criteria:" became "Operative criteria, as the preamble reads the
  group (91 FR 33365-33366):", and "§ 435.554(c)(1) qualifier worth stating" became the preamble's qualifier, since
  the four criteria and "even if they meet the eligibility requirements for such group" are the preamble's (:762,
  :764), not (c)(1)'s words (:3668). The verification claims of 4.2 are § 435.557's, increments 2.2 and 2.6.
- `rule-extract.md` section 10: the caretaker relative parameter's "§ 435.554(a)(iv)" became "§ 435.554(a),
  caretaker relative (iv)", since (a) has no numbered paragraphs (:3634, :3642), and its copy in `state-options.md`
  the same way. Section 0 was checked against
  specified-excluded-individual-not-subject-to-community-engagement and needed no change.
- `what-matters-most.md` section 2, (c)(6): "(91 FR 33385)" became "(91 FR 33377)", the page of :1236.
- `what-matters-most.md` section 11: "A parent whose youngest child is 14 or older is an applicable individual,
  because § 435.554(c)(3) reaches only caregivers of a child 13 or under" corrected, since (c)(3) also reaches the
  parent of a disabled individual of any age (:3645, :3649, :3661, :3670, :905).
- `what-matters-most.md` section 13: "where (c)(3)(i) is meant" now says the preamble places the criteria at
  (c)(3)(i) (91 FR 33366), that reading it so is an inference, and that the two conflict, an open question.
- `supporting-regs/README.md` sections 2 and 3, as SR2-5 and SR3-3 say, and section 5's item 7, as SR3-3 says.
- After the review: `rule-extract.md` section 1's 44 jurisdictions line, as RE1-5 says; the skill's watch list item
  for Massachusetts v. Oz, whose "The case challenges the medically frail rules. The research names no row in this
  topic it would change" became that each topic holding a provision either suit challenges, in its complaint or
  motion, checks both dockets first (decision record 0007); and the Note of the Colorado draft 30 days question,
  whose first side moved to the `counts_from` of co: renewal-notice-with-renewal-form. Each is dated 2026-10-23 and
  cites the full review.
- After the review, added with a dated line: the plan's standing constraint on pointers says a passage whose
  remaining claims no row covers yet is pointed, with those claims kept after the pointer, as the Formats say.

Deviations from the plan:

- 62 rows, where decision record 0006 inferred about 31, under its limit of 64: 52 regulation rows, since (c)(3)(i)
  has its lead-in and a row each for (A), (B) and (C), 28 CFR 35.108 has 20 and 42 CFR 447.51 two; 9 preamble rows
  where the preamble adds to a rule; and 1 agency guidance row for L2-11.
- 28 CFR 35.108 was built with three rows, for (a)(1), (a)(2)(i) and (a)(2)(ii). The review found, as blocking,
  that the plan delivers rows for the section where § 435.554(a) incorporates it, which is the whole section. The
  orchestrator's call, for the owner: a row for every paragraph except the five that govern ADA title II claims and
  remedies or state its purpose, (a)(2)(iii), (d)(1)(ii), (d)(2)(i), (e)(3) and (f)(3), with a paragraph and its
  subparagraphs, or two paragraphs stating one rule, as one row. That added 17 rows and a group of the topic file.
- A fourth eCFR file, 42 CFR 400.200, which the plan does not name, stored after the review so
  urban-indian-criteria-at-447-51 can say which Secretary its last criterion means. That § 400.200's "unless the
  context indicates otherwise" leaves § 447.51's Secretary as HHS's is the row's reading, and its Note says so.
- The L2-11 row cites CMS's deck of 2026-07-27, slide 9, which is not stored, so it says `Verified: no`; increment
  2.7b stores the deck. (Corrected 2026-12-01: said "increment 2.6 stores the deck"; decision record 0017.) It names
  no State, by decision record 0006's "Other states' values".
- No `.gitattributes` line was added: `docs/domain/sources/** -text` already covers the eCFR folder.
- § 435.554(c)(3) cites "paragraphs (c)(1)(i)(A) through (C)", which do not exist, and the preamble (:781) places
  the criteria at § 435.554(c)(3)(i). The row cites both and picks neither, the skill's Precedence names the
  conflict, and which governs is an open question.
- Four open questions this increment raised, from the review, each `Raised: 2026-10-23`: the (c)(3)
  cross-reference; how the regarded as prong of 28 CFR 35.108 applies to the disabled individual of the caregiver
  exclusion; whether the relationships a state adds to the caretaker relative definition count for a family
  caregiver who lives apart; and what household means in § 435.554(c)(7). There are 18 now.
- caregiving-hours-below-80-count-as-unpaid-work reaches into § 435.552(b), increment 2.4's, because
  `what-matters-most.md` section 3, pointed here, makes the claim.
- One correction no finding named: `what-matters-most.md` section 11's parent whose youngest child is 14 or older.
- `rule-extract.md` section 1 keeps the "June 2026" list, its State names and the seven out-of-scope States, marked
  Unverified. Their three unmarked copies, `rule-extract.md` section 11 (about lines 932 to 935),
  `what-matters-most.md` section 11 (about 640 to 643) and `state-options.md` (about 339 to 341), two of them citing
  KFF, wait for increment 4, since decision record 0006 does not apply a correction about another state that is not
  dangerous.
- The moved question on Colorado's SMD 26-001 path dropped its Montana research lead, since a moved question holds
  only `Moved` and the lead is about another state; ledger line 232 keeps it.
- In the topic file the group for § 435.554(c)(3) comes before the definitions it uses, so `START_HERE` follows the
  topic file's order, not the extract's.
- `ChoiceFactTest` is in `tests/test_choice_facts.py`, with `ChoicePairsTest`, where the plan names
  `tests/test_state_facts.py`, which is as at main.
- The choice line on the state facts page names both rows of the pair in words, each linked, then "The state's
  choice:" and the chosen row's words, `not published` or `not applicable`, where the plan has it name only the
  option the state takes, with a link to that row. `CHOICE_WORDS_BY_ROW` in `pages.py` went, unused.
- Generator and checker changes the plan does not name, each from the review, each with its fixtures and its sentence
  in the Formats: the topic page's orientation (`ORIENTATION` in `scripts/review_pages/constants.py`); a "Source, not
  stored yet:" line with the address for a Source written `not stored, <URL>`; the check of `CHOICE_PAIRS`; a failure
  for two topic files sharing a title; a message of its own for a `Moved` date that is no day; a state fact named
  after "The" or in backticks looked for.
- `SKILL.md` is 1,664 words by `split()`, past its target of about 1,500: the build left it at 1,498, and the review's
  fixes added the Precedence sentence on the (c)(3) conflict, the sentence on answering a person about their own
  case, and the watch list's wider docket duty.
- Three test files are past 300 lines and were not split: `tests/corpus_fixture.py` 502 (457 at main),
  `tests/test_review_pages.py` 506 (377) and `tests/test_skill.py` 439 (388). Most of their bulk predates this
  increment, so each waits for a refactor of its own, along its seam: in `test_review_pages.py`, `CitationLinkTest`
  and `RowWordsTest`, plain `unittest.TestCase` classes, could leave as `tests/test_review_links.py`; in
  `test_skill.py`, `SkillMainFileTest` and `TopicFileTest` are two files' worth; in `corpus_fixture.py` the valid
  corpus's texts and builders are one thing and the harness another, a weaker seam since every test imports both.
- For increment 3: `medicaid-work-requirements-cfa-service-blueprint.md` lines 53 and 105 say "Parent or guardian
  of someone with a disability", narrower than § 435.554(c)(3), which also excludes a caretaker relative or family
  caregiver of a disabled individual of any age (2026-11094.xml:3670). Decision record 0006 moves that file in
  increment 3 with its remaining ledger corrections, dated there.

Still unverified:

- Every check of the 62 rows, the 62 rule items, the four new open questions, the pointers and the corrections was
  made by an AI agent; no person with Medicaid policy knowledge has read them. The error directions of the 17 rows on
  28 CFR 35.108 are one session's reading of the Formats' definitions.
- Federal Register pages were read from the XML's `PRTPAGE` markers, not the rendered pages.
- The CMS deck (slide 9, L2-11) and the renew-info pages (L2-14) were read only through research L2; whether
  Colorado is among the deck's 8 States is unknown.
- Not stored or read, though rows cross-refer to them: 42 CFR 435.4, § 435.1010, 42 CFR 136.12, 25 U.S.C. 1603 and
  1679, 7 U.S.C. 2012(h) and 2015, SSA 407, 1902(e)(5) and (e)(16), 38 U.S.C. 1155.
- That 42 CFR 400.200 and 447.51 sit in one chapter rests on eCFR's ancestry API, queried once and not stored.
- Each eCFR file was fetched once; eCFR's title 28 paragraph fragment for links was not seen, the page request being
  redirected.
- That the Agent Skills specification counts description characters as `len()` does.
- The docket result is RECAP's copy only; PACER was not checked.
- Colorado's between-renewals fact is `not published`, where draft 8.100 lines 1361 to 1366 follow
  § 435.556(a)(2)(iii) and its part h has parts for application and redetermination only; that this leans toward no
  such check is inference, and a reviewer may read `inferred`.
- The pages' new orientation and choice line were not viewed in a browser or on GitHub; the mechanism check read the
  Markdown the generator makes.
- The 317 tests at main are a count of `def test_` lines there, not a run.

Review. The full review, on 2026-10-23, ran six mandates two at a time, each against its own source. The 45 rows and
their rule items against the stored sources, GPT-5.6 Sol: 1 blocking and 4 should fix. The checker, generator and tests
against the code, with 26 breaks in a clone of which 25 failed a test, Claude Opus 5.5: 1 should fix and 5 notes. The
corpus changes beyond the rows against the stored sources, the research and the decision records, Claude Opus 5.5: 4
should fix and 9 notes; its search of the Federal Register and eCFR found nothing published since 2026-10-16 that
changes a conclusion. A red team against the plan, decision records 0006 and 0007 and `docs/design.md`, GPT-5.6 Sol: 2
blocking and 7 should fix. A cold reader, as a policy expert on the pages, a fresh session and the next session,
GPT-5.6 Sol: 4 should fix and 3 notes. A do-it reviewer carrying out the plan's checks, the Formats and the README in a
clone, Claude Opus 5.5: 2 should fix and 4 notes. That is 46: 3 blocking, 22 should fix and 21 notes, six issues of them
raised twice, each confirmed against the files. The blocking ones were 28 CFR 35.108's missing paragraphs, raised by two
reviewers, whose 17 rows are the orchestrator's call above; and the fresh-session test, which had run before the
reviewers' briefs were written and was rerun after the fixes. The orchestrator added one from the first fresh-session
runs, that a session answering about a person's own case gave an estimate of it. Two findings were rejected: that the
fourth Colorado question should explain its moved part first, since decision record 0006 sets the order of its last two
sentences; and that the Formats should say which date of the June 3 printing a state fact gives as its `source_date`,
since no fact cites that printing yet and the two that cite the correction use its filing date as `federal.json` does.
One was taken in part: of the four test files past 300 lines, the one that grew by this increment's new tests was split,
and the seams of the other three are recorded above. All the rest were applied. The fixes then had two checks. Against
the sources and the decided list, GPT-5.6 Sol: 3 should fix, a rule item that gave the six-month limit to the regarded
as prong without its "and minor", four rows rated burdensome that could go wrong either way, now dangerous, and this
entry and the rerun not yet written; all three done. Against the code, with 26 breaks of which 24 failed a test,
Claude Opus 5.5: 5 notes, of which 4 were taken, a Formats sentence on the orientation's link to the open questions
page, a test of two Sources not stored, a blank line and a docstring, and 1 rejected, a test of the orientation's
default, which the checker's comparison of the real pages covers, as it does for `START_HERE`. The orchestrator also
corrected the manifest note of 42 CFR 400.200, which gave curl's compressed byte count as the file's size, and put the
plan's dated line on pointers into the epic design as well.

## 2.2 People who are medically frail or have special medical needs

(Revised on 2026-10-29, before any of its work began, after Massachusetts v. Oz was decided that day, as decision
record 0013 records. The section as first written is at commit 5684f66.)

### Delivers

- The docket check that decision record 0007 sets, run on 2026-10-29 through CourtListener's search API. Massachusetts
  v. Oz, D. Mass. 1:26-cv-12962, was decided that day: entry 147, the memorandum and order on the cross-motions for
  summary judgment; entry 148, the order of vacatur and enjoinment; and entry 149, the judgment, which dismissed the
  case. Taylor v. Kennedy, D. Md. 1:26-cv-03705, checked for the first time, holds no order on a challenged provision.
  The owner decided how to go on the same day: this section as revised. Each query, its time and RECAP's lag go in the
  Done entry and the result in the skill's watch list, and both dockets are checked again before the Done entry, for an
  appeal, a stay or a new order.
- The three orders stored as sources, each a PDF with its text extraction, under `docs/domain/sources/courts/`, with
  manifest entries and the command that fetched each from CourtListener's RECAP archive.
- Decision record 0013 carried out: a sentence in the epic design under "What has to be true of every rule", the
  folder `courts/` among the Formats' publishers, and an item in the skill's Precedence.
- Rows that say what is in force after the ruling, as decision record 0013 sets out:
  - § 435.554(c)(5) and (c)(5)(i) as printed, and a `court` row for the vacatur of the phrase "whose physical,
    mental, or other behavioral health condition significantly impairs the individual's ability to comply with the
    community engagement requirement in this subpart and is an individual" and the injunction, quoting entry 148 and
    citing entry 147's reasoning, that the five groups the statute names are a floor CMS had no authority to narrow.
    Its Note names the preamble statements that explain the vacated phrase, 91 FR 33373 among them, which no row
    carries.
  - (c)(5)(i)(A) to (E), each as printed: (B) keeps its stable recovery, which Taylor v. Kennedy still challenges, and
    (D) its activities of daily living, which the statute itself sets.
  - (c)(5)(ii) and (ii)(A) to (C): the list of conditions the state must develop, keep auditable and revise, and the
    process for a person whose condition is not on it to ask to be considered.
  - § 435.557(f)(1), (i), (ii), (ii)(A), (ii)(B) and (iii), from the stored correction and as written, each Note saying
    that the court upheld the 12-month window and the limit of one sworn statement per period of enrollment, and that
    Taylor v. Kennedy still challenges both. § 435.557(f)(2), the privacy duty, naming each law it lists, none of them
    stored, as its Note says; it also covers data used to verify participation in a drug addiction or alcoholic
    treatment and rehabilitation program, so its rows carry that share for § 435.554(c)(8), increment 2.1's exclusion,
    and say so.
  - A `court` row for the six months, quoting entry 148(c), which bars CMS from penalizing the plaintiff states for any
    errors or delays in implementing the rule for six months from the order, and entry 147's pages 15 and 16, which
    describe a stay of enforcement for decisions on medical frailty, and picking neither.
  - Preamble rows where the preamble adds to a provision still in force, such as its examples of disabling mental
    disorders, moderate or severe bipolar disorder among them (91 FR 33375), and that missing claims cannot defeat the
    exclusion (91 FR 33406). None rests on the vacated phrase.
- SSA § 1614, which § 435.554(c)(5)(i)(A) incorporates for "blind or disabled", stored as govinfo serves 42 U.S.C.
  1382c in the United States Code's latest edition, with its command. Rows for § 1614(a)(2), blindness, and for each
  paragraph of § 1614(a)(3) that can reach a person aged 19 to 64, with a paragraph and its subparagraphs, or two
  paragraphs stating one rule, as one row. The build lists the cut, likely (C) and (I), which concern children, and
  (F), which reaches only people found disabled under a state plan for December 1973, in the first row's Note, and the
  review checks it.
- Three open questions: whether the vacatur reaches the states that did not sue, in CMS's practice, since entry 148
  limits only its injunctions to the plaintiffs and CMS has said nothing; which of entry 148(c) and entry 147 describes
  the six months; and the cross-reference of § 435.554(c)(5)(ii) and (ii)(A) to "paragraphs (a)(5)(i)(A) through (E)",
  which do not exist, where the preamble names § 435.554(c)(5)(i)(A) through (E) (ledger L1-7).
- CMS's frailty deck, "Implementing Medical Frailty Under Community Engagement", stored as medicaid.gov serves it, a
  33-page PDF with its text extraction under `docs/domain/sources/cms/`, with a manifest entry and the command that
  fetched it; no `.gitattributes` line, since `docs/domain/sources/** -text` covers the folder. Agency guidance rows
  only for its three claims that no higher source carries and that do not rest on the vacated phrase: checking first
  the exclusions a state can see in its own records (page 10); the documents a state may seek when its data are not
  enough (page 20); and stable recovery as 5 or more consecutive years, where the regulation says 5 or more years
  (page 31). The Done entry records the deck's other operative claims and the higher source of each. Its three tiers
  get no row, since tiers 1 and 2 are defined by the vacated phrase (page 12), and its anticipated five-year lookback
  goes on the watch list as CMS's intention (page 31). This applies L2-8.
- The topic file `.kiro/skills/medicaid-community-engagement/references/medically-frail-or-special-medical-needs.md`,
  whose first line is `# People who are medically frail or have special medical needs`; its item under `## Topics` in
  `SKILL.md`, at about 25 words; and the skill's description rewritten as the owner approved on 2026-10-29, at 798
  characters, with room for the six topics after this one. (Added 2026-12-03: decision record 0019 makes the topics
  after this one seven, and the description gains no words for the seventh.)
- The review page `docs/review/medically-frail-or-special-medical-needs.md`, listed on the landing page, its start-here
  rows under the key `medically-frail-or-special-medical-needs`, chosen by decision record 0006's rule, and an
  orientation that names the ruling. Citations of SSA § 1614 link to their official text, with a case in
  `CitationLinkTest`, as increment 2.1 did for 28 CFR.
- Its 1 entry of `what-matters-most.md` section 12, "Medically frail means having a listed diagnosis", as a row or part
  of one, with the error quoted in the row's Note. A state's list identifies people, it does not define the exclusion,
  and a person whose condition is not on it can ask to be considered. The rebuttal the file gives, a two-part test with
  a functional gate, is corrected in place, dated, citing the stored order.
- Rows carrying the subject of L8-4, that a state must develop a list of conditions and keep the request path, which
  the fix before increment 2.1 corrected in place. The Done entry records them as coverage and does not list L8-4 as
  applied again.
- L2-14's frailty part, which called CMS's beneficiary pages dangerous for leaving out the functional gate, applied in
  the direction the ruling sets: after it, leaving the gate out is right, and the rows say so. The Done entry records
  the reversal.
- L1-7, the third broken cross-reference, in § 435.554(c)(5)(ii)(A), added in `what-matters-most.md` section 13, with
  that section's broken cross-reference in § 435.554(c)(5)(ii) and its litigation paragraph corrected in place. The
  section is pointed in increment 2.6a. (Corrected 2026-12-01: said "is pointed in increment 2.7"; decision record
  0017.)
- Pointers, once its rows carry every claim: in `rule-extract.md`, subsection 4.2, "The ten exclusion categories",
  with increment 2.1's rows, and subsection 7.7, "Medical frailty verification and privacy"; in `what-matters-most.md`,
  section 4, "Medically frail".
- Corrected in place, each dated and citing the stored order, where a passage states the gate or a litigation state
  the ruling ends: `rule-extract.md` section 11; in `what-matters-most.md`, section 2's table row for (c)(5), section
  4's heading, which a pointer keeps, and its litigation paragraph; the `interpretiveRisk` comment of
  `state-options.md`; the skill's watch list; and in `docs/design.md`, the
  sentence under "What has to be true" naming both suits and, under "What may mean the rule does not apply", the
  proposed tap statement "a health condition that makes work hard", which the ruling makes narrower than the rule.
  The Done entry lists each passage corrected. (Corrected 2026-10-29: said "Research B's inventory of 2026-10-29
  lists each passage."; full review 2026-10-29, corpus against source N6.)
- The watch list: the time to appeal, for any party, to 2026-12-28 (Corrected 2026-10-29: said "the government's time to
  appeal"; full review 2026-10-29, corpus against source S3.); any request to stay; a supplemental interim final rule,
  which the government told the court CMS was likely to issue if the court vacated (entry 142, page 19); govinfo's copy
  of entry 147 (Added 2026-11-04: govinfo published it as granule USCOURTS-mad-1_26-cv-12962-1, its copy is stored as a
  source of its own in docs/domain/sources/govinfo/, and the item is out of the watch list; decision record 0013.); the
  end of the six months, 2027-04-29 by HourKeep's count, since neither document gives a date; Taylor v. Kennedy's
  cross-motion, due 2026-11-03, and its last brief, due 2026-12-02; CMS's response, such as a revised deck; and the
  proposed submission of updated language of Colorado's draft 8.100 to its Medical Services Board on 2026-11-27
  (Corrected 2026-11-04: said "Colorado's Medical Services Board on 2026-11-27, whose draft 8.100"; ledger L5-1.), a
  draft that adds its own condition, "special medical needs that cause significant impairment to work, volunteer, or
  attend school" (draft lines 1213 and 1214).
- Increments 2.3, 2.6 and 2.7 each gain a dated line: the Massachusetts case was decided and dismissed on 2026-10-29,
  so its check looks for an appeal, a stay or a new order, and Taylor v. Kennedy's docket is checked as before.
  Increment 2.6's says the court upheld § 435.557(a)(vii) and (a)(viii). Increment 4's Colorado facts on how medical
  frailty is shown are read against the adopted rule and the injunction, and increment 5's watch list sentence names
  the ruling.
- A row that relies on "reliable information available to the State" or "period of enrollment" quotes § 435.557(a)'s
  words from the stored correction in its Note and names the paragraph, as decision record 0006 has a forward
  reference handled.
- The inherited rows showing-requirement-does-not-apply, notice-says-how-to-show-not-applicable and
  adverse-notice-names-both-failures rechecked, since they name § 435.554 without excluding paragraph (c)(5), each
  given a dated `Corrected:` where a new row shows it says more or less than its source.

About 40 to 50 rows: about 23 on the two paragraphs, by decision record 0006's estimate, about 11 on SSA § 1614, the
court rows, the preamble rows and the deck's 3. Past 64, a new decision record splits the topic.

### Deliberately not

The other nine exclusions, which increment 2.1 wrote, and § 435.557(a)'s definitions, which increment 2.6 writes. How
Colorado shows medically frail status, when its documentation starts and whether its adopted rule keeps the draft's
condition, which are Colorado facts for increment 4, and any other state's frailty rules, which leave with
`state-options.md`. Rows on the parties' briefs, docket entries 104, 138-1 and 140, which are not stored; what the
research read in them, that both sides briefed vacatur as reaching every state, is in the open question on the
vacatur's reach. (Corrected 2026-10-29: said "research A's reading of them is in the Done entry."; full review
2026-10-29, corpus against source N6.) Anything from Taylor v. Kennedy beyond its docket list, since its plaintiffs
are individuals and its filings describe them. Rows for the deck's three tiers and its anticipated five-year
lookback. A conclusion on whether vacatur under the APA binds CMS for states that did not sue, which stays an open
question.

### Why this shape

§ 435.557(f) verifies the status § 435.554(c)(5) defines, so the two are reviewed together. The ruling changed one
phrase of (c)(5)(i) and upheld (f)'s limits, so the topic is written once, after the ruling, under the precedence that
lets its rows say what is in force, and holds up no other topic.

### How you know it worked

- `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) and `/opt/homebrew/bin/python3 -m unittest discover -s
  tests` (3.14.6) both pass, each run as its own command, with a passing and a failing fixture for each new check
  named in the Done entry.
- `scripts/check-corpus.py` exits 0 under both and prints its counts, with the three orders, SSA § 1614 and the deck
  among the sources.
- `docs/review/medically-frail-or-special-medical-needs.md` exists and the checker compares it.
- Both docket results are in the Done entry and the watch list, each with the time it was checked, the second time
  before the Done entry included.
- Each ledger finding this increment applies appears once in its Done entry, applied or rejected with a reason.
- A search of `docs/domain/` outside the stored sources and the research records, the skill and `docs/design.md`
  finds each corrected claim's old wording only in its dated correction, "Two-part test", "functional gate", "no
  ruling had issued" and "a health condition that makes work hard" among them.
- The Done entry lists each paragraph in Delivers with the rows that carry it, or the reason it has none, and each
  claim of each passage pointed in `rule-extract.md` and `what-matters-most.md` with the row that now carries it.
- A fresh agent session is asked: "I have bipolar disorder. How does the state decide whether I'm medically frail, so
  the work requirement doesn't apply to me?" It runs, with no skill named, on both model families, as in increment
  2.1, and a miss is handled the same way. Its answer says that medically frail means being in one of the five groups
  § 435.554(c)(5)(i) lists, as each defines itself, and that bipolar disorder may fall in the group of a disabling
  mental disorder, which the preamble's examples include where it is moderate or severe; that on 2026-10-29 a federal
  court vacated the rule's added condition that the person's condition significantly impair their ability to comply,
  and barred CMS from applying it to the states that sued, Colorado among them; that the state must develop a list
  of conditions and have a process for a person whose condition is not on it to ask to be considered; that the state
  first tries to verify the status from reliable information, claims from the preceding 12 months included, before
  asking the person; and that whether the person is excluded is the agency's determination, labeled Deferred, with the
  agency named. It gives no estimate of the person's own status and states none of their facts as met. It cites by
  identifier the rows on § 435.554(c)(5)(i), the vacatur, (c)(5)(i)(C), (c)(5)(ii)(C) and § 435.557(f)(1), and says
  which skills it loaded.
- After the description is rewritten, increment 1's and increment 2.1's fresh-session questions run again on both
  model families, and each loads the skill unprompted.

### Needs from you

The owner's read of this revision, his acceptance of decision record 0013, and his word on the design's new tap
statement. (Asked 2026-10-29.)

### Done, 2026-11-04

Built on the branch `corpus-2.2-medically-frail`, off main at 5270acc, the commit that revised this section, on
2026-10-29 between about 21:46 and 23:15 UTC, in ten steps. Against "How you know it worked":

- `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) ran 358 tests and passed in 148 s, and
  `/opt/homebrew/bin/python3 -m unittest discover -s tests` (3.14.6) ran 358 and passed in 183 s, each as its own
  command, on 2026-10-29, finishing at 23:07:34 and 23:08:16 UTC; the two ran at the same time. Main had 358, the
  count CI ran for 2d65028. No check was added, so no new fixture: the test changes are cases in
  `CitationLinkTest.test_links_each_kind_of_part_and_leaves_the_rest_as_text`. The build's, `SSA 1614(a)(3)(A)`
  linking to SSA's page for section 1614, failed under 3.9.6 before the code changed (5 tests, 1 failure, the
  citation left as text) and passes now. The review's fixes added two (R2-N5): `SSA 1903(a)` stays text, which
  passed before the fix, and `SSA 16140` stays text, which failed before `SSA_PART` was built from `SSA_URL`'s keys
  with a word boundary after the section number. The SSA 1902 case is kept. After that fix, on 2026-10-30, 358 tests
  passed under 3.9.6 in 181 s and under 3.14.6 in 219 s, each as its own command. After the hand fixes the review below
  describes, a last run that began at 01:04:06 UTC passed 358 under 3.9.6 in 148 s and then 358 under 3.14.6 in 173 s.
- `scripts/check-corpus.py` exits 0 under both and prints `Checked 163 rows (1 say Verified: no, 0 verified by a
  person), 52 sources, 10 state facts (2 marked not published), 0 warnings, 163 skill items.` Main gave 126 rows, 43
  sources and 126 skill items. The 9 new sources are the three orders and their extractions, the deck and its
  extraction, and SSA § 1614.
- `docs/review/medically-frail-or-special-medical-needs.md` exists, 434 lines, linked twice from the landing page, to
  the page and to its start-here rows, and the checker compares it with what the generator makes. `docs/review/`
  holds 6 pages.
- The docket results, with the time of each query, are below; the skill's watch list carries the results without the
  times. The checks after the build, the last at 04:35 UTC on 2026-11-04, found no appeal, no stay and no order on a
  challenged provision.
- The ledger findings, the paragraphs of Delivers and the pointed claims are below.
- The old-wording search, run again after the review's fixes on 2026-10-30 at about 00:40 UTC, is this command, from
  the repository root. It leaves out the research records and the stored sources, the interim final rule's own
  `2026-11094.xml`, `2026-11094.txt` and `SECTION-INDEX.txt` among them (R6-1, R6-2):

  ```
  git grep -n -i -F --untracked \
    -e "Two-part test" -e "two-part test" -e "functional gate" -e "no ruling had issued" \
    -e "a health condition that makes work hard" -e "gate is functional" -e "functional-impairment gate" \
    -e "Two internal cross-references" -e "none with a row yet" -e "Same reach as Massachusetts" \
    -e "expect movement" -e "could be 6 months" -e "2026-10-22: the summary judgment hearing" \
    -e "summary judgment hearing on October 22, 2026" -e "This is the most directly actionable line" \
    -e "And the 12-month reverification" -e "The States ask" -e "the government asks for remand" \
    -e "summary judgment hearing was reset" -e "for unlisted conditions" \
    -e "where (c)(5)(i) is meant" -e "Litigation could move the medically-frail gate" \
    -e "Research B's inventory" -e "research A's reading" -e "the government's time to appeal" \
    -e "hearing on October 22, 2026," -e "too little data" -e "no data to verify" -e "when they are disabling," \
    -e "enjoined CMS and those" -e "enjoined CMS from applying them to the states that sued" \
    -e "born before 1956" -e "The five groups:" -e "Seven statute rows" -e "7 such links" -e "36 rule items" \
    -e "must not reverify" \
    -- docs .kiro scripts ':!docs/domain/research' ':!docs/domain/sources' \
    ':!docs/domain/cms-2454-ifc/2026-11094.xml' ':!docs/domain/cms-2454-ifc/2026-11094.txt' \
    ':!docs/domain/cms-2454-ifc/SECTION-INDEX.txt'
  ```

  The 37 wordings are the build's 12, the first 12 above; 14 more that, with those 12, cover each of the 25 old wordings
  quoted in the 22 `Corrected 2026-10-29` marks, taken as fragments that avoid the bold markers, since git grep reads
  the raw text; and 11 from the review's fixes, from "too little data" on: 10 wordings the fixes replaced, and "must not
  reverify", which R3-S1 first proposed to replace. Every hit is in a dated correction; in this section of the plan,
  which names the wordings; in decision record 0013, line 59, which is accepted and stays; in the Note of
  frailty-verified-at-first-renewal-after-sworn-statement and `rule-extract.md` subsection 7.7, which quote "could be 6
  months" from 91 FR 33407; at `rule-extract.md` line 340, "States must not reverify this status", which the preamble's
  "(and may not)" at 91 FR 33366 supports (R3-S1 as revised); or in text that only shares words: "The States asked" in
  the past tense, `rule-extract.md` line 884's past "The summary judgment hearing was reset to October 22, 2026", and
  the `interpretiveRisk` comment's "functional-impairment gate, which Massachusetts v. Oz vacated". git grep matches
  within one line, so a wording broken across two lines escapes it. Read again with line breaks and bold removed, the
  same files gave one more, `docs/design.md` lines 293 and 294, "enjoined CMS from applying them to the states that
  sued", which stays, since R1-3 keeps prose saying the order enjoined CMS.
- The fresh-session test ran once on each model after the review's fixes, on 2026-10-30 at about 01:05 UTC, each run a
  one-step workflow whose whole prompt was the plan's question, with no skill named, and increment 1's and increment
  2.1's questions then ran again on each model at about 01:07 UTC. All six runs loaded the skill and hhs-benefits
  unprompted and opened the topic file for their question, so the rewritten description loads the skill. No skill load
  was missed, so nothing carries into increment 5. On the plan's question, Claude Opus 5.5 said that the rule excludes
  anyone in one of five groups and named three that bipolar disorder may point to, each as a possibility: a disabling
  mental disorder, with the preamble's example of moderate or severe bipolar disorder; disabled as SSA § 1614 defines
  it; and a serious or complex medical condition. It also gave the ruling, the injunction for the states that sued,
  Colorado among them, and the ruling's unsettled reach elsewhere; the list and the request path; the State's records of
  the preceding 12 months first; and the agency as the one that decides. It gave no estimate, stated none of the
  person's facts as met and cited 18 rows, all 5 the plan names, but did not use the label Deferred. It sent its answer
  twice, and the second, its last, did not say which skills it loaded, though the first did. GPT-5.6 Sol opened
  "Deferred: Your state Medicaid office decides whether you are medically frail." It named the disabling mental disorder
  group with the preamble's example, the ruling and its reach, the list and the request path, and the State's records of
  the preceding 12 months first, and gave no estimate. It did not say that medically frail means being in one of five
  groups, or name another group the person's facts may point to; it cited 11 rows, 3 of the 5 the plan names, leaving
  out medically-frail-defined and medically-frail-impairment-phrase-vacated though it described the ruling; it told the
  person to contact "the Medicaid office listed on your letter before its deadline", a letter the question never
  mentioned; and it did not say which skills it loaded. On increment 1's question, both models gave the seven things the
  notice must say, the 30 days with the 5-day presumption, and the deadline printed on the letter, and named their
  skills. On increment 2.1's, both named the caretaker relative and family caregiver routes with what each requires and
  labeled the agency's part Deferred. GPT-5.6 Sol did not say which skills it loaded. Claude Opus 5.5 said "Your
  situation matches two exclusions", stating as settled that the person's facts point to them, and said the requirement
  covers only adults in the expansion group, leaving out the section 1115 demonstrations of
  applicable-individual-under-a-demonstration. As in increment 2.1, the skill was not changed to make an answer cite the
  plan's rows or use its words, which would teach the test its answer key.

The docket check, on 2026-10-29, through CourtListener's API with the owner's token, run before this section was
revised. The first query, at 18:16:51 UTC, was answered 401 for both dockets, the stored token being 9 characters,
and the owner replaced it. Then:

- Massachusetts v. Oz, D. Mass. 1:26-cv-12962, RECAP docket 73546826: the docket at 19:23:59 UTC and its entries at
  19:24:17 UTC (292 documents indexed), the orders fetched at 19:25:21 UTC. The case was terminated on 2026-10-29.
  Three entries were new since 145, each filed and entered that day: 147, the memorandum and order on the
  cross-motions for summary judgment, 16 pages; 148, the order of vacatur and enjoinment, 2 pages; 149, the judgment,
  1 page. RECAP held no entry 146. Research for this increment searched RECAP's entries again at 19:48:59 and
  20:04:17 UTC and found none after 149, searched the First Circuit at 19:56 UTC and found no case, found no other
  suit in RECAP, and found no public statement from CMS by 20:05 UTC; govinfo held only the case's memorandum and
  order of 2026-07-29 at about 20:00 UTC.
- Taylor v. Kennedy, Jr., D. Md. 1:26-cv-03705, RECAP docket 74813673, checked for the first time: the docket at
  19:24:27 UTC and its entries at 19:24:29 UTC, the full list read at 19:28:25 UTC after a rate limit answer (82
  documents). The case is open. The newest entries were orders admitting counsel pro hac vice (56 to 59,
  2026-10-28), amicus filings and motions for leave to file them (30 to 55, 2026-10-27), the plaintiffs' motion for
  summary judgment (29, 2026-10-20) and the order of 2026-10-14 (28), which research L3 reads as the briefing
  schedule. No order on a challenged provision. Only the docket list was read, since its plaintiffs are individuals.
- RECAP can lag PACER (`docs/domain/research/2026-10-16-policy/L3-statute-litigation.md:206`), and PACER was not
  checked. The orders' bytes fetched again from `storage.courtlistener.com` at 21:46 UTC for storage match the
  19:25:21 UTC copies by SHA-256.
- The owner decided how to go on at about 19:45 UTC: this section as revised, with decision record 0013. The result
  is in the skill's watch list, in its Massachusetts v. Oz and Taylor v. Kennedy items, each corrected in place. The
  review's fixes took the query times, the read times and the note on RECAP's lag out of those items, and out of
  the items on govinfo and on CMS's response, since `AGENTS.md` keeps dated notes on the repository's own work out
  of the skills (O1). Each is recorded here, and the RECAP check of 2026-10-23 that the Massachusetts v. Oz item
  carried, entry 144 the newest then, is in increment 2.1's Done entry.
- After the build, through the same API: Massachusetts v. Oz entries after 149 at 23:17:42 UTC on 2026-10-29, none;
  Taylor v. Kennedy entries after 59 at 23:18:07 UTC, none; and First Circuit dockets named Massachusetts and Oz at
  23:18:44 UTC, none. After the review's fixes, on 2026-10-30, the same three queries at 01:07:56, 01:08:01 and 01:08:07
  UTC, and again just before this entry at 01:18:33, 01:19:01 and 01:19:13 UTC, found none. An empty answer could also
  come from a query that matches nothing, so the same queries for Massachusetts v. Oz entries from 147 and Taylor v.
  Kennedy entries from 57 ran at 01:20:00 and 01:20:05 UTC, and returned 147 to 149 and 57 to 59. With no appeal, stay
  or new order in RECAP, nothing stopped the rows. The first check after this entry was drafted ran the same three
  queries at 18:09:11, 18:10:45 and 18:11:11 UTC on 2026-10-30, with controls at 18:10:08 and 18:10:59 UTC, and found
  none. Before the commit, on 2026-11-04, the same three queries ran at 04:35:12, 04:35:27 and 04:35:39 UTC, with a
  control for Massachusetts v. Oz from entry 147 at 04:36:28 UTC. Massachusetts v. Oz had no entry after 149, and the
  First Circuit no case. Taylor v. Kennedy had entries 60 to 73, filed from 2026-10-30 to 2026-11-03 and known only by
  RECAP's short descriptions: two quality-control notices, two notices of appearance, four amicus appearances, three
  motions for leave to file and an order on a motion for leave to file, a notice of the administrative record and a
  disclosure statement. None is an order on a challenged provision, and the government's cross-motion, due 2026-11-03,
  was not among them. A search of the text RECAP holds for documents filed since 2026-10-30 that say both "community
  engagement" and "medically frail" found none, where the same search from 2026-10-01 found entries 142, 147 and 148. A
  search for dockets filed since 2026-10-29 that mention community engagement found one, N.D. Cal. 3:26-cv-12800,
  against the Department of Justice and the Department of Homeland Security, which names neither HHS nor CMS.

Each ledger finding the plan's 2.2 names, applied or rejected:

- L2-8, the deck's optional three-tier framework, its Tier 3 document list and the anticipated five-year lookback:
  applied, as the deck's three agency guidance rows, state-may-check-exclusions-in-own-records-first (page 10),
  documents-state-may-seek-for-frailty (page 20) and stable-recovery-read-as-five-consecutive-years (page 31). The
  tiers get no row, since tiers 1 and 2 are defined by the vacated words (page 12), and the document list's row
  carries the list without its tier or its trigger. The lookback is on the watch list as CMS's intention. The ledger
  rated it burdensome; each of the three rows is rated dangerous, since each could go wrong either way.
- L2-14, its frailty part, which rated dangerous CMS's renew-info pages for leaving out the functional gate: applied
  in the direction the ruling sets, in medically-frail-impairment-phrase-vacated's Note, which says that since
  2026-10-29 leaving the words out is right in the plaintiff states. The pages are not stored, and whether they match
  each group's own terms was not checked. The finding is reversed.
- L1-7, the third broken cross-reference, § 435.554(c)(5)(ii)(A)'s "paragraphs (a)(5)(i)(A) through (E)": applied,
  in state-develops-list-of-frailty-conditions and frailty-condition-list-auditable-and-consistent, which cite both
  the printed text and the preamble's § 435.554(c)(5)(i)(A) through (E) and pick neither; in the open question on
  which paragraphs the list must match; and in `what-matters-most.md` section 13, now "Three internal
  cross-references", corrected in place.
- L8-4, that a state must develop a list, not publish one, and keep the request path: coverage, not applied again.
  state-develops-list-of-frailty-conditions and request-consideration-when-condition-not-listed carry its subject,
  and their Notes name it. The fix before increment 2.1 corrected the passage.

Named in no part of the plan's 2.2 as a finding to apply, and touched: L1-11, the hearing of 2026-10-22, whose watch
list item now records the ruling; L1-12 with L3-5, Taylor v. Kennedy, whose item was corrected in place with its docket
check and the briefing dates, and which 13 rows name, 12 in their Notes and
missing-claims-cannot-defeat-frailty-exclusion in its Recheck, those on the vacated words, the stable recovery
carve-out, the 12-month window and the limit of one sworn statement among them; L5-1, the proposed submission of draft
8.100's updated language to Colorado's Medical Services Board on 2026-11-27 (Corrected 2026-11-04: said "Colorado's
Medical Services Board on 2026-11-27"; ledger L5-1.), whose item gained the draft's own frailty condition. None of the
three changes a row's Rule.

Each paragraph of Delivers, and what carries it:

- The docket check: no row; the result above and in the watch list.
- The three orders, in `docs/domain/sources/courts/`: `massachusetts-v-oz-1-26-cv-12962-147.pdf`, `-148.pdf` and
  `-149.pdf`, 187,147, 77,951 and 63,531 bytes, each with its `.txt` extraction (16, 2 and 1 page lines), and six
  manifest entries. Each PDF's entry gives the curl command that fetched it from `storage.courtlistener.com`, its
  `served_url`, and as `cited_url` the CourtListener docket page; each note says govinfo had not published the entry
  by 2026-10-29.
- Decision record 0013 carried out: a bullet under "What has to be true of every rule" in the epic design, second,
  after the conflict rule it qualifies; `courts/` and `govinfo/` among the publishers in its table under "Where things
  live"; and an item in the skill's `## Precedence` naming the vacatur in Massachusetts v. Oz as its case. After the
  review, the design's bullet adds 0013's "with any appeal and any other suit still pending against the provision"
  (R3-N5); the Precedence item gives the definition without the vacated words in the plaintiff states, Colorado
  among them, and calls its reach elsewhere an open question (R3-S2); and the Precedence item on conflicts names
  this topic's two (R3-N4).
- The rows: 37, where the plan expected about 40 to 50. By tier, 19 regulation, 8 statute, 5 preamble, 3 agency
  guidance and 2 court; all 37 dangerous; all 37 `Verified: 2026-10-29, read in source`; 11 with a State election.
  Every row's Recheck includes `court ruling`. By paragraph:
  - § 435.554(c)(5) and (c)(5)(i) as printed: medically-frail-or-special-medical-needs-excluded and
    medically-frail-defined. The court row on the vacatur and the injunction: medically-frail-impairment-phrase-vacated,
    quoting entry 148 and citing entry 147's reasoning that the five groups the statute names are a floor; its Note
    names the preamble statements that explain the vacated words, 91 FR 33373 among them (2026-11094.xml:1020 and
    :1021), and says no row carries them. After the review, it and the six-months row name the enjoined side as
    entry 148 does, the defendants, CMS and HHS and the officials heading them in their official capacities, their
    agents, employees, appointees, successors and anyone acting in concert or participation with them, the
    defendants identified from entry 147's caption (R1-3), and their Rechecks and Notes say the time to appeal, which
    runs for any party (R3-S3).
  - (c)(5)(i)(A) to (E), each as printed, each Rule saying the definition's opening binds the group and that its
    impairment words were vacated: medically-frail-blind-or-disabled, medically-frail-substance-use-disorder (its
    Note: Taylor v. Kennedy challenges stable recovery), medically-frail-disabling-mental-disorder,
    medically-frail-disability-impairing-daily-living and medically-frail-serious-or-complex-condition.
  - (c)(5)(ii) and (ii)(A) to (C): state-develops-list-of-frailty-conditions,
    frailty-condition-list-auditable-and-consistent, frailty-condition-list-revised-regularly and
    request-consideration-when-condition-not-listed.
  - § 435.557(f)(1), (i), (ii), (ii)(A), (ii)(B) and (iii), from the stored correction (C1-2026-11094.xml:106 to
    :116): frailty-verified-first-from-reliable-information, frailty-documentation-or-sworn-statement-before-2028,
    one-sworn-statement-per-period-of-enrollment-from-2028, frailty-verified-at-first-renewal-after-sworn-statement,
    second-frailty-claim-after-sworn-statement-needs-other-proof and frailty-reverified-at-least-every-12-months.
    Each Note on the 12-month window or the limit of one sworn statement says the court upheld it (entry 147, pages 5
    and 12) and that Taylor v. Kennedy still challenges it; (iii)'s Note says neither suit names it. After the
    review, the Notes of the 8 rows that say the court upheld their provision, five here and three preamble rows,
    also say the States may appeal Count II, on which the judgment was for the defendants, by 2026-12-28 (R3-S3).
  - § 435.557(f)(2): frailty-verification-data-privacy, and treatment-program-verification-data-privacy for its share
    for § 435.554(c)(8), which says so and names treatment-program-participant-excluded. Both name every law the
    paragraph lists and say none is stored.
  - The court row for the six months: six-months-without-penalty-for-plaintiff-states, quoting entry 148(c) and
    entry 147 at pages 15 and 16 and picking neither.
  - The preamble rows: disabling-mental-disorder-examples (91 FR 33375, 2026-11094.xml:1131, moderate or severe
    bipolar disorder among the examples), missing-claims-cannot-defeat-frailty-exclusion (91 FR 33406, :1937),
    frailty-verification-uses-no-information-older-than-12-months (91 FR 33405, :1931),
    frailty-checked-in-state-records-before-person-asked (91 FR 33405 and 33407, :1933 and :1952) and
    frailty-documentation-from-many-kinds-of-practitioner (91 FR 33406, :1939). Where a passage mixes a surviving
    claim with the vacated words, the row carries only the surviving claim and its Note says what it leaves out:
    :1937's domains, acuity scores and code lists. :1131's row, after the review, quotes the sentence of examples as
    printed, with both its conditions, "disabling and significantly impair", and cites entry 148, as decision record
    0013 has a row on a provision do; the row leaves out, and its Note names, the paragraph's direction to States to
    consider whether the disorder significantly impairs ability to comply (R1-1).
- SSA § 1614: `docs/domain/sources/govinfo/42-usc-1382c-2024-edition-2026-10-29.html`, 59,402 bytes, the 2024
  edition, since the 2025 edition's address redirected to govinfo's error page. The entry's note records that the
  latest amendment is Pub. L. 108-203 of 2004, to (a)(1)(B)(ii), and that uscode.house.gov's release point 119-136
  (through 2026-10-22), read and not stored, lists the same and differs from (a)(2) to the end of (f) only by word
  joiners before dashes. Eight statute rows: blind-as-defined-in-section-1614 ((a)(2)),
  disabled-as-defined-in-section-1614 ((a)(3)(A) and (B) as one rule), disabling-impairment-medically-demonstrable
  ((D)), substantial-gainful-activity-criteria ((E)), disabled-under-former-state-plan ((F)),
  combined-effect-of-impairments-considered ((G)), title-ii-disability-rules-apply-to-section-1614 ((H)(i) and
  (iii)) and drug-addiction-or-alcoholism-material-not-disabled ((J)). The review added the (F) row (R1-4), since
  the build's cut of (F) rested on the inference that the former State plans paid disability aid only from age 18,
  which no stored source supports; its Rule is from govinfo's line 30. The cut is in
  blind-as-defined-in-section-1614's Note: (a)(3)(C) and (I), which concern children under 18; (H)(ii) and (H)(iv),
  on children and infants; and (a)(1), (a)(4) and (b) to (f), which define neither word. The review checked the cut.
- The three open questions, each `Raised: 2026-10-29`, in `docs/domain/open-questions.md`, which holds 21 now:
  whether the vacatur reaches the states that did not sue, in CMS's practice, raised by medically-frail-defined,
  medically-frail-impairment-phrase-vacated, the five group rows and disabling-mental-disorder-examples, its Note
  naming the parties' briefs (docket entries 104, 138-1 and 140) as research; which of entry 148(c) and entry 147
  describes the six months, raised by six-months-without-penalty-for-plaintiff-states; and which paragraphs a state's
  list must match under § 435.554(c)(5)(ii), raised by state-develops-list-of-frailty-conditions and
  frailty-condition-list-auditable-and-consistent, with the deck's page 7 among its Sources.
- The deck: `docs/domain/sources/cms/implementing-medical-frailty-deck-2026-09-08.pdf`, 577,628 bytes, 33 pages,
  with its 847-line extraction and two manifest entries; medicaid.gov's community engagement page, read and not
  stored, lists it as posted 09/08/2026, and page 1 states no date. No `.gitattributes` line, since `git check-attr`
  gives `text: unset` for the new files. The three agency guidance rows are under L2-8 above.
- The deck's other operative claims, each with its higher source, read in the extraction:
  - Pages 3, 5, 6 and 7 restate SSA 1902(xx)(9)(A)(ii)(V), § 435.554(c)(5)(i)(B), (E) and (c)(5)(ii): the group
    rows and the list rows carry them. Page 6 says CMS did not further define groups (A), (C) and (D).
  - Page 4: the IFC's definition, not the alternative benefit plan's, decides the exclusion, and states may not add
    populations beyond the five groups. The preamble says both (2026-11094.xml:1012, :1016 and :1018, 91 FR
    33372 and 33373); no row carries them, and they stay in `rule-extract.md` subsection 4.2 and
    `what-matters-most.md` section 4. Its last bullet, and page 11's reminder, state the vacated words.
  - Page 8 restates § 435.557(f)(1) to (iii), claims paid, pended or denied included (C1-2026-11094.xml:106): the
    (f) rows.
  - Page 10's ex parte sentence: frailty-verified-first-from-reliable-information. Its burden factors are in
    state-may-check-exclusions-in-own-records-first.
  - Pages 11 to 13, 17 to 19 and 21 to 22: the tiers, the step-wise approach and the key points, no row. Page 13's
    reminder of the request process is (c)(5)(ii)(C)'s row, and its re-run at least every 12 months (f)(1)(iii)'s.
  - Pages 14 to 16: data sources and code sets a state should consider, no row; their higher source is § 435.557(a)'s
    definition of reliable information available to the State, its electronic data sources, claims and encounter
    data among them (C1-2026-11094.xml:29 to :38), which increment 2.6 rows. Page 16's point that a non-medical
    code such as one for homelessness cannot alone show frailty matches the preamble at :1018 (91 FR 33373), and its
    example rests on the vacated words.
  - Pages 23 to 30, 32 and 33: fictional clinical vignettes, each placed in a tier, no row.
  - Page 31's remaining lines: 748 to 750 state the vacated words; 751 to 754 are carried by
    frailty-verified-first-from-reliable-information; 755 to 758, the lookback, are on the watch list.
- The topic file: its first line as the plan names it; an opening that says the definition is in force without the
  vacated words in the states that sued since 2026-10-29, that whether the same holds elsewhere is an open question,
  and that whether a person is medically frail is the agency's determination; 37 rule items, one for each row, in 8
  groups, 261 lines. After the review, the third group's heading is "The five groups, and how CMS and the preamble
  read two of them", since it holds the five group items and the two that read them (R5-1). Its `## Topics` item is
  29 words after the link. The description is the owner's approved text, 798 characters, compared by script with
  the proposal. `SKILL.md` is 2,485 words by `split()`, from 1,664 at main; see deviations.
- The review page, on the landing page, with 20 start-here rows under `medically-frail-or-special-medical-needs` in
  `START_HERE`, chosen by decision record 0006's rule and in the topic file's order, and an orientation naming the
  ruling, medically-frail-impairment-phrase-vacated, medically-frail-defined, the five group rows,
  six-months-without-penalty-for-plaintiff-states and both open questions on the ruling. After the review, the
  orientation is in 12 shorter sentences, says in plain words what vacate and set aside, enjoin and memorandum mean,
  and names the enjoined side as entry 148 does (R1-3, R2-1, R5-3). Citations of SSA § 1614 link to
  `https://www.ssa.gov/OP_Home/ssact/title16b/1614.htm` (`SSA_PART` and `SSA_URL` in
  `scripts/review_pages/constants.py`, `links.py`), with the `CitationLinkTest` cases above and a sentence in the
  Formats under "The review pages"; the page has 10 such links, on the 8 § 1614 rows.
- Section 12's entry "Medically frail means having a listed diagnosis": quoted exactly in the Notes of
  state-develops-list-of-frailty-conditions and request-consideration-when-condition-not-listed, whose items say the
  list identifies people and that a person whose condition is not on it can still ask. The rebuttal in
  `what-matters-most.md` section 12 is corrected in place, citing entry 148; its error column is unchanged, so the
  rows' quote still matches.
- L8-4, L2-14 and L1-7: under the ledger findings above.
- The pointers: `rule-extract.md` subsection 4.2, with 37 identifiers, increment 2.1's rows for (c)(1) to (4) and
  (6) to (10) and this topic's; subsection 7.7, with 12; and `what-matters-most.md` section 4, with 17, its heading
  kept and corrected. Each opens with a `Now rows ...` line dated 2026-10-29, and a script found every identifier in
  them in the extract. Their claims are in the table below.
- Corrected in place, each quoting the old words and citing the stored order or line, listed below.
- The watch list, in `SKILL.md`: the Massachusetts v. Oz and Taylor v. Kennedy items corrected in place, and new items
  for the time to appeal, to 2026-12-28; any request to stay entry 148; a supplemental interim final rule (entry 142,
  ECF page 19, not stored); govinfo's copy of entry 147; 2027-04-29, the end of the six months by HourKeep's count;
  CMS's response, such as a revised deck; and CMS's anticipated five-year lookback. Taylor's cross-motion, due
  2026-11-03, and last brief, due 2026-12-02, are in its item. The item of 2026-11-27 on Colorado's draft 8.100
  (Corrected 2026-11-04: said "The Colorado Medical Services Board item of 2026-11-27"; ledger L5-1.) gained the draft's
  own condition (draft 8.100 lines 1213 and 1214) with an `Added` mark. After the review, each item gives only its date
  or event, what it could change and the rows or places (O1); the time to appeal runs for any party, so the States may
  appeal Count II (R3-S3); a new item is for a motion to alter or amend the judgment under Federal Rule of Civil
  Procedure 59(e), which would move the time to appeal (R3-S3); and the appeal and stay items name their rows by rule,
  every row whose Citation names entry 148 or 147, 9 rows now, with the topic file's opening, the review page's
  orientation and the passages corrected under decision record 0013 (R4-1, R2-1).
- Dated lines in increments 2.3, 2.6 and 2.7 (`Added 2026-10-29`: decided and dismissed; the owner's decision of
  that day and decision record 0013 settle the outcome for entries 147 to 149, so the check looks for an appeal, a
  stay or a new order, and any one of those stops row work, which the review asked for (R3-S4); and Taylor's docket
  is checked as before), 2.6's also saying entry 147 upheld
  § 435.557(a)(vii) and (a)(viii); increment 4's first Delivers paragraph (`Added`: Colorado's frailty facts read
  against the adopted rule and the injunction); and increment 5's watch list sentence (`Corrected`: names the
  ruling, the time to appeal and any stay).
- § 435.557(a)'s words: the 8 rows that rely on "reliable information available to the State" or "period of
  enrollment" quote its definition from the correction in their Notes (C1-2026-11094.xml:29 and :25) and name the
  paragraph: frailty-verified-first-from-reliable-information, frailty-documentation-or-sworn-statement-before-2028,
  one-sworn-statement-per-period-of-enrollment-from-2028, frailty-verified-at-first-renewal-after-sworn-statement,
  second-frailty-claim-after-sworn-statement-needs-other-proof, frailty-reverified-at-least-every-12-months,
  frailty-checked-in-state-records-before-person-asked and state-may-check-exclusions-in-own-records-first.
- The inherited rows showing-requirement-does-not-apply (C1-2026-11094.xml:138), notice-says-how-to-show-not-applicable
  (:166) and adverse-notice-names-both-failures (:178, :184 to :186), read against the new rows: each restates
  § 435.558's reference to the categories of § 435.554, which the ruling leaves standing, and none says more or less
  than its source, so none got a `Corrected:`.

The claims of each passage pointed, numbered RE4.2 and RE7.7 for `rule-extract.md` subsections 4.2 and 7.7 and WMM4
for `what-matters-most.md` section 4. "Stays" means the claim is still in the passage after its pointer line, marked
as the Formats say, with the preamble line that supports it; J3 is `docs/domain/cms-2454-ifc/2026-11094.xml`.

| Claim | Where it went |
|---|---|
| RE4.2-1, (1), the SUPPORT Act group, Pub. L. 115-271, whatever the age-18 date | former-foster-care-child-excluded, former-foster-care-criteria-apply-whatever-the-age-18-date |
| RE4.2-2, the four operative criteria | former-foster-care-criteria-apply-whatever-the-age-18-date |
| RE4.2-3, the preamble's qualifier "even if they meet the eligibility requirements" | the same row; "User-favorable." dropped as framing |
| RE4.2-4, (2), Indian as § 447.51 defines it, and its four routes | american-indian-excluded, indian-defined-at-447-51, urban-indian-criteria-at-447-51 |
| RE4.2-5, States must not reverify | stays, J3:771 (91 FR 33366) "(and may not)", with J3:1777 (91 FR 33396) and J3:1867 (91 FR 33403) "do not need to reverify" |
| RE4.2-6, (3), parent, guardian, caretaker relative or family caregiver of a child 13 or under or a disabled individual | parent-guardian-caretaker-relative-or-family-caregiver-excluded |
| RE4.2-7, paid caregivers qualify | stays, J3:936 (91 FR 33370) |
| RE4.2-8, guardianship needs a court order, the one documentary basis, and the pre-2028 latitude does not apply | stays; the court order part at J3:1877 (91 FR 33404), "one basis" and "pre-2028" marked Unverified |
| RE4.2-9, family caregiver, (A) to (C) | family-caregiver-excluded-on-one-criterion and its three criterion rows |
| RE4.2-10, (c)(3)(ii), more than one in a residence | more-than-one-excluded-in-a-residence |
| RE4.2-11, hours below 80 count, 55 plus 25 | caregiving-hours-below-80-count-as-unpaid-work |
| RE4.2-12, (4), temporary or permanent total rating, 38 U.S.C. 1155 | veteran-with-total-disability-rating-excluded |
| RE4.2-13, total disability rating based on individual unemployability | veteran-paid-at-total-rate-for-unemployability-excluded |
| RE4.2-14, screener advice | stays, as advice |
| RE4.2-15, reverification by type | stays, J3:992 (91 FR 33372) |
| RE4.2-16, (5), the two-part test and its gate | medically-frail-defined, as printed; medically-frail-impairment-phrase-vacated, the vacatur |
| RE4.2-17, a diagnosis alone is not enough, with the 80 hours | J3:1021 (91 FR 33373), named in medically-frail-impairment-phrase-vacated's Note among the statements that explain the vacated words; no row |
| RE4.2-18, (A) and its blind or disabled parenthetical | medically-frail-blind-or-disabled, blind-as-defined-in-section-1614, disabled-as-defined-in-section-1614 |
| RE4.2-19, (B), stable recovery as 5 or more years | medically-frail-substance-use-disorder |
| RE4.2-20, (B), active treatment, early and sustained recovery, self-identification after relapse | stays, J3:1059, :1087 and :1090 (91 FR 33374) |
| RE4.2-21 to RE4.2-23, (C), (D) and (E) with its qualifiers | medically-frail-disabling-mental-disorder, medically-frail-disability-impairing-daily-living, medically-frail-serious-or-complex-condition |
| RE4.2-24, (ii), the list, auditable, consistent with (A) to (E), revised, and the request path | state-develops-list-of-frailty-conditions, frailty-condition-list-auditable-and-consistent, frailty-condition-list-revised-regularly, request-consideration-when-condition-not-listed; the cross-reference is an open question |
| RE4.2-25, no added categories, homelessness | stays, J3:1018 (91 FR 33373) |
| RE4.2-26, not the alternative benefit plan's definition, § 440.315(f) | stays, J3:1012 and :1016 (91 FR 33372 and 33373) |
| RE4.2-27, (6), TANF under SSA 407 | tanf-work-requirement-compliant-excluded |
| RE4.2-28, (7), a SNAP household member not exempt, and its construction | snap-household-member-not-exempt-from-work-requirement-excluded, snap-exclusion-covers-general-and-time-limit-work-requirements |
| RE4.2-29, (8), a program under 7 U.S.C. 2012(h), the State's minimum time commitment | treatment-program-participant-excluded, treatment-program-defined-by-food-and-nutrition-act |
| RE4.2-30, (8) is distinct from the substance use disorder group | stays, J3:1098 (91 FR 33374) |
| RE4.2-31, (9), an inmate, § 435.1010 | inmate-of-public-institution-excluded, inmate-means-held-involuntarily-in-custody |
| RE4.2-32, (10), SSA 1902(e)(5) or (e)(16) | pregnant-or-postpartum-excluded |
| RE4.2-33, (10), attestation under § 435.956(e), no document | stays, J3:1988 (91 FR 33408); verification is increment 2.6's |
| RE7.7-1, reliable information first, claims of the preceding 12 months and encounter data | frailty-verified-first-from-reliable-information, frailty-checked-in-state-records-before-person-asked |
| RE7.7-2, nothing older than 12 months | frailty-verification-uses-no-information-older-than-12-months |
| RE7.7-3, who can sign documentation | frailty-documentation-from-many-kinds-of-practitioner; "most directly actionable line" stays, as advice |
| RE7.7-4, absent claims and codes not on the list | missing-claims-cannot-defeat-frailty-exclusion |
| RE7.7-5, a new basis after a sworn statement | second-frailty-claim-after-sworn-statement-needs-other-proof |
| RE7.7-6, "could be 6 months" | stays, corrected in place, since J3:1952 (91 FR 33407) says it of the reverification at the first regular renewal after a sworn statement, not of the 12-month reverification |
| RE7.7-7, the table, each time through 2027 and once from 2028 | frailty-documentation-or-sworn-statement-before-2028, one-sworn-statement-per-period-of-enrollment-from-2028 |
| RE7.7-8, the first regular renewal after a sworn statement | frailty-verified-at-first-renewal-after-sworn-statement |
| RE7.7-9, at least every 12 months | frailty-reverified-at-least-every-12-months |
| RE7.7-10, (f)(2)'s laws | frailty-verification-data-privacy, treatment-program-verification-data-privacy; "Three user-facing facts" and "A new basis burns no second attestation" dropped as framing |
| WMM4-1, the heading | kept, corrected |
| WMM4-2, two parts, both required, the gate | medically-frail-defined, medically-frail-impairment-phrase-vacated |
| WMM4-3, a diagnosis alone is not enough, with the 80 hours | J3:1021 in medically-frail-impairment-phrase-vacated's Note; no row |
| WMM4-4, (A) | medically-frail-blind-or-disabled, blind-as-defined-in-section-1614, disabled-as-defined-in-section-1614 |
| WMM4-5, (B), 5 or more years; active treatment, early and sustained recovery, relapse | medically-frail-substance-use-disorder; the rest stays, J3:1059, :1087 and :1090 |
| WMM4-6, (C), (D) with "one is enough", and (E) | the three group rows |
| WMM4-7, the list and the request path | the four (c)(5)(ii) rows |
| WMM4-8, an unlisted condition still qualifies "if they meet the gate and one of (A)-(E)" | state-develops-list-of-frailty-conditions, request-consideration-when-condition-not-listed; the gate part, medically-frail-impairment-phrase-vacated |
| WMM4-9, "Ask for the list..." | stays, as advice |
| WMM4-10, the alternative benefit plan's definition | stays, J3:1012 and :1016 |
| WMM4-11, HIPAA and 42 CFR part 2 | frailty-verification-data-privacy, treatment-program-verification-data-privacy |
| WMM4-12, the litigation blockquote | stays, corrected in place as this section lists; its ruling claims are also medically-frail-impairment-phrase-vacated's and six-months-without-penalty-for-plaintiff-states' |

Corrected in place, each dated 2026-10-29, quoting the old words and citing decision record 0013 or 0007 and the
stored lines (`courts/` entries 148 at :23, :29 and :33, 147 at :15 and :285, and 149 at :20, as each needs):

- `rule-extract.md` section 11, the litigation bullet: "As of 2026-10-16 no ruling had issued and no injunction was
  in effect, so the rule was fully operative." became the ruling, entries 148, 147 and 149, and the briefs' "The
  States ask for vacatur" and "the government asks for remand without vacatur and says vacatur" went into the past
  tense; an `Added` sentence says the vacatur's reach for other states is an open question.
- `rule-extract.md` subsection 7.7, RE7.7-6, "could be 6 months", as the table says; after the review, the corrected
  text opens "From January 1, 2028," as J3:1952 does (R3-S5), and the line before it, which had been reworded with
  no mark, carries a mark quoting "This is the most directly actionable line in the rule" (R3-N9).
- `what-matters-most.md` section 2, the (c)(5) row, which said "Two-part test with a **functional** gate. See § 4
  below".
- `what-matters-most.md` section 4: its heading, "Medically frail — the gate is functional, not diagnostic", now
  "Medically frail: one of five groups, each as it defines itself"; its litigation blockquote's "this functional
  gate", "As of 2026-10-16 no ruling had issued ... but expect movement." and the briefs' present tense, with the
  `Added` reach sentence.
- `what-matters-most.md` section 12, the rebuttal of "Medically frail means having a listed diagnosis", which said
  "Two-part test with a **functional** gate, plus a **request path** for unlisted conditions". After the review, the
  rebuttal also says the court enjoined CMS from applying the words to the plaintiff States, Colorado among them,
  and that the vacatur's reach elsewhere is an open question (R3-S2, R3-N7).
- `what-matters-most.md` section 13: "Two internal cross-references in the IFC are broken and uncorrected." now
  three (L1-7); the (c)(5)(ii) sentence, which said it "points at "paragraphs (a)(5)(i)(A) through (E)" where
  (c)(5)(i) is meant.", now says (c)(5)(ii) and (ii)(A) both cite paragraphs that do not exist and that reading the
  preamble's paragraphs is an inference and an open question; and "Litigation could move the medically-frail gate.
  See § 4.", now the ruling, the open reach, an appeal or stay that could undo it, and Taylor v. Kennedy.
- `state-options.md`, the `interpretiveRisk` comment's "the medically-frail functional-impairment gate, under
  challenge in Massachusetts v. Oz, whose summary judgment hearing was reset to 2026-10-22 by ECF 143, entered
  2026-10-08."
- `docs/design.md`: the tap statement "a health condition that makes work hard", now "a disability, or a serious
  health, mental health or substance use condition", the paragraph still `(Proposed, 2026-10-16.)`; and the sentence
  naming both suits, which said "the Massachusetts v. Oz summary judgment hearing on October 22, 2026 (research
  L1-11), and".
- The skill's watch list: the Massachusetts v. Oz item ("2026-10-22: the summary judgment hearing in Massachusetts v.
  Oz, D. Mass. 1:26-cv-12962 (ledger L1-11). On" and "none with a row yet, and each topic") and the Taylor v.
  Kennedy item ("with no ruling promised before 2027-01-01 (ledger L1-12). Same reach as Massachusetts v. Oz, by the
  same inference.").
- This plan's increment 5, its watch list sentence, which said "The watch list holds the Massachusetts v. Oz hearing
  on October 22, 2026,".
- From the review, in this section of the plan: Delivers' list of passages to correct, which named a scratch
  document, "Research B's inventory of 2026-10-29 lists each passage." (R3-N6); Delivers' watch list, which said
  "the government's time to appeal" (R3-S3); and Deliberately not, which said "research A's reading of them is in
  the Done entry." and now names the briefs and points at the open question that says what was read in them
  (R3-N6). Each mark gives its finding as "full review 2026-10-29, corpus against source" and the finding's number.

Deviations from the plan:

- 37 rows, where the plan expected about 40 to 50: 19 on the two paragraphs, where decision record 0006 estimated about
  23; 8 on SSA § 1614, where the plan expected about 11, since the paragraphs on children and those that define neither
  word get none, and (A) with (B), and (H)(i) with (iii), each state one rule; 2 court rows, 5 preamble rows and the
  deck's 3. Delivers expected (F) among the cut; the review gave it a row.
- documents-state-may-seek-for-frailty carries the deck's list of documentation with no trigger, where Delivers
  says "the documents a state may seek when its data are not enough": the deck's trigger is "insufficient data OR
  no data for Tier 1 or 2" (deck .txt:371), and tiers 1 and 2 rest on the vacated words, so the row's Note quotes
  the trigger and the regulation's rows say when a State may require documentation (R1-2).
- § 435.557(f)(2) is two rows, so its share for § 435.554(c)(8) has an identifier of its own.
- SSA § 1614 is govinfo's 2024 edition, since the 2025 edition is not published there.
- The watch list gives the docket results without the times of the queries, where the plan's check asks for the times
  there as well as here: `AGENTS.md` keeps dated notes on the repository's own work out of the skills, so the review's
  fixes took the times out of the watch list, and they are here (O1).
- RE7.7-6, "could be 6 months", corrected in place, though the plan does not list it, because the claim misstated
  J3:1952.
- `docs/design.md` gained `Corrected` marks in the Formats' form, which it had not used before.
- `SKILL.md` is 2,485 words by `split()`, from 1,664 at main, past the Formats' target of about 1,500 and the review's
  of near 1,700 (O1). The build left it at 2,558. Counted from each section's heading line, the frontmatter and opening
  went from 512 at main to 473, Topics from 92 to 132, Precedence from 583 to 777 and the watch list from 477 to 1,103.
  The review's trim took the query times, read times and reading notes out of the watch list, and its fixes added the
  59(e) item, the time to appeal for any party and the qualifier on the plaintiff states, and a fix check's mark saying
  where a removed sentence went added 14 more, so the trim paid for the fixes and little more. The watch list and
  Precedence now hold this topic's dated events, the ruling, Taylor v. Kennedy, the time to appeal, a 59(e) motion, a
  stay, a supplemental interim final rule, govinfo's copy, the six months, CMS's response, the lookback and Colorado's
  draft, and its two conflicts. The orchestrator decided on 2026-10-30 to cut no further outside the review's findings,
  and moving each topic's conflicts out of Precedence into its topic file goes to the owner as a later decision.
- The open question on the list's cross-reference has the deck's page 7 among its Sources, though no row cites that
  page.
- The Taylor v. Kennedy item was corrected in place with its two dates, rather than given a second item.
- The Massachusetts v. Oz part of a Citation is not linked on the review pages, since no linker covers court
  entries and the plan asks for none.

Still unverified:

- Every check of the 37 rows, the 37 rule items, the three questions, the pointers and the corrections was made by an
  AI agent; no person with Medicaid policy knowledge has read them.
- That https://www.ssa.gov/OP_Home/ssact/title16b/1614.htm serves section 1614: curl with a browser User-Agent got
  403, as SSA's Compilation answers; the address follows the form of title 19's page. ssa.gov's copy of § 1614 was
  not read.
- How the former State plans under titles XIV and XVI defined permanent and total disability, and whom they paid;
  disabled-under-former-state-plan leaves both to the agency's determination, and no stored source holds the plans.
- Federal Rules of Appellate Procedure 4(a)(1)(B) and 4(a)(4)(A)(iv) and Federal Rule of Civil Procedure 59(e),
  read on the Legal Information Institute's pages on 2026-10-29 and 2026-10-30 for the time to appeal for any party
  and the 59(e) item, and 28 U.S.C. 2107, read there too; none is stored. The 59(e) item has no date, since Rule
  6(a)'s rule for a last day on a weekend or holiday was not read.
- What 42 U.S.C. 421(h), 421(k) and 423(d)(5), the Commissioner's regulations on substantial gainful activity, and
  the laws § 435.557(f)(2) names require; none is stored. That no stored file holds 42 CFR part 431 subpart F.
- The research's reading of which preamble passages tie a group to the vacated words, beyond each step's own read of
  those lines, and that the passages corrected in place, listed above, are every passage the ruling makes untrue; a
  grep of the analysis files for "gate", "significantly impair", "diagnosis alone" and "frail" found no other.
- CMS's renew-info pages (L2-14), read only through research L2 and not stored.
- Whether CMS has said anything on the ruling beyond what was read: medicaid.gov's community engagement page answered
  403 to the check of 2026-10-30, and on 2026-11-04 it answered over HTTP/2 and listed nothing posted after the frailty
  deck of 09/08/2026; CMS's newsroom and site map were read on 2026-10-30 and not since.
- The research for this increment's query times (19:48:59, 19:56 and 20:04:17 UTC) and its reading of the parties'
  briefs, which are not stored; Taylor v. Kennedy's schedule, from research L3, against entry 28 itself, not read;
  the docket results are RECAP's, and PACER was not checked.
- That CourtListener's docket page lists the three entries: the page was not opened, and the stored PDFs came from
  RECAP's storage addresses.
- That medicaid.gov refuses a simpler request for the deck, not tried; that the deck's slide numbers equal its PDF
  pages beyond the number printed at the foot of pages 10, 20 and 31.
- Federal Register pages were read from the XML's `PRTPAGE` markers, not the rendered pages.
- The research-sourced claims kept in the litigation paragraphs of `rule-extract.md` and `what-matters-most.md`,
  such as the complaint's counts and Taylor's filing.
- That the start-here rows match what the owner would pick.
- How the skill answers beyond these six runs: each question ran once on each model, and the orchestrator read the
  answers in the session logs; no person has read them.

Judgment calls each step made without asking, for the owner to overrule:

- Storing the orders: the manifest notes say the bytes match the docket check's copies, a time taken from the check's
  record, not timed again; that each PDF answered with no redirect from RECAP's archive copy, without claiming the
  docket page links it; they name no person, not even the judge; entry 149's note says what the judgment enters.
- Storing § 1614 and the deck: the name `42-usc-1382c-2024-edition-2026-10-29.html`, with the edition, since govinfo
  serves several, and `.html` as the other stored pages are named; `cited_url` the address fetched for both, as
  SMD 26-001's is; the govinfo note quotes the source credit's raw `&sect;1614`; the deck's note records the posting
  line and the PDF's own dates; both notes say the pages read beside them are not stored.
- Decision record 0013 and the SSA links: `SSA_URL` became a dict keyed by section, keeping its name; the test case
  cites `SSA 1614(a)(3)(A)`, the form the rows use; the design's bullet sits second, after the conflict rule; the
  Precedence item says the frailty items give the definition without the vacated words, which the review limited to
  the plaintiff states (R3-S2), and leaves the injunction, the six months and the upheld limits to the rows.
- The rows on § 435.554(c)(5): their 13 identifiers; each (A) to (E) row carries the vacated opening and cites entry
  148, reading decision record 0013's "every row an order touches"; medically-frail-defined's Rule says what is in
  force in the plaintiff states; State election `no` on both court rows, since being a plaintiff is a fact of the
  case, `yes` on (ii), (ii)(B) and (ii)(C), `no` on (ii)(A); all dangerous, the six-months row with both directions in
  its Note; Recheck dates 2026-12-28 on both court rows and 2027-04-29 on the six months, "final rule: including a
  supplemental interim final rule" on the vacatur row, and `state rule` on (ii), (ii)(B) and (ii)(C); L2-14's
  reversal written in the vacatur row, for the plaintiff states only; why no row carries the gate statements, "each
  explains words no longer in force in the plaintiff states"; Taylor's docket cited to this section and entry 142 to
  decision record 0013, not to scratch research; entry 147 lines 32 to 36 as the source that the States did not
  challenge the stable recovery carve-out; the preamble's :1188 and :1190 described as tied to the vacated words,
  not as fallen.
- The rows on § 435.557(f) and the preamble: their 13 identifiers; (f)(2) as two rows; five preamble rows, the plan's
  two and :1931, :1933 with :1952, and :1939, with :1940 to :1942, :1950, :1952's "could be 6 months" and "may
  reverify more frequently", and :1957 left as Note quotes; State election `yes` on (f)(1)(i), (ii) and (iii) and on
  the :1131, :1933 and :1939 rows; the (f)(2) rows dangerous, since a person told their records are unprotected may
  hold them back and one told the laws stop the State using its data may wait; the court-upheld sentence also on
  (f)(1)(i), though the memorandum names only (f)(1)(ii); (iii)'s Note saying neither suit names it and quoting
  § 435.557(d)(4); `state plan amendment` added to the Recheck of (i), (ii) and (iii), and `state rule` to the :1131
  and :1939 rows; (f)(1)'s Note cites SSA 1902(xx)(5) from the H.R. 1 copy.
- The rows on § 1614 and the deck: their 11 identifiers, the review's (F) row among them; (a)(2) as one row with its
  1972 and 1973 clause; (A) with (B), and (H) with (i) and (iii), (iii) because a redetermination under it can come
  after 19; (D), (E), (G) and (J) each a row; (F) cut on an inference about age, which the review reversed (R1-4);
  "this subchapter" read as title XVI, from the source credit; 42 U.S.C. 421(h), 421(k) and 423(d)(5) named and not
  described; Citations naming both SSA and 42 U.S.C.; State election `no` on every statute row and page 31, `yes` on
  pages 10 and 20; page 31's Note treats the deck as the stored source that
  settles "consecutive" at its tier, so no fourth open question; page 20's Note labels as an inference that
  functional assessment information may still bear on group (D); each deck Rule opens "CMS's frailty deck says".
- The questions and the watch list: the three titles; "the sources are silent" for the reach question; "CMS, or a
  policy person" for the six months, partly a legal reading; the briefs named by docket number, not by a scratch
  path; the five group rows and disabling-mental-disorder-examples in the reach question's Raised; the deck's page 7
  as a Source; Taylor's item corrected in place; the Colorado board item extended with an `Added` mark, not
  repeated; the stay item names no court; the lookback as its own item; the research's later search times recorded
  with the docket check's.
- The topic file and the page: the eight group headings and their order, the extract's except that the deck and
  preamble rows sit beside the provision each reads; the § 1614 group after the five groups; the opening's
  restatement of medically-frail-defined; "A state chooses ..." where a row's State election is `yes`; the 20
  start-here rows, section 12's rows, the rows on L2-14's reversal, L8-4, L1-7 and L1-12's four provisions, and the
  rows the fresh-session question names, with disabled-as-defined-in-section-1614 the one § 1614 row; the
  orientation naming both open questions on the ruling.
- The pointers and corrections: claims that stay keep their old words, followed by one sentence giving the preamble
  page and an `Added` mark, as increment 2.1 did; a claim carried only in a row's Note counted as not carried, so it
  stays; the guardianship claim marked Unverified in part, not corrected; RE7.7-6 corrected; RE4.2-17 and WMM4-3
  dropped with the pointer and left to the vacatur row's Note; WMM4's `Corrected` mark between its heading and its
  pointer, which the review moved after the pointer line, as the Formats order them (R3-N8); the labels "Active
  litigation" and "Contested" and the advice "Build medically-frail logic expecting it to move." kept, since Taylor
  is pending and an appeal is open; new prose says "vacated and set aside", names the plaintiff States for the
  injunction and calls the reach an open question; the design's tap correction cites
  decision record 0013 and the order, not the owner's approval of the words, which this section's Needs records;
  `Added` for the lines in 2.3, 2.6, 2.7 and 4, `Corrected` for 5; 2.6's line telling its rows to say the court
  upheld § 435.557(a)(vii) and (a)(viii), from decision record 0013; whitespace-only rewraps of two old correction
  lines; the three inherited rows left without `Corrected`.
- This entry: the old-wording search used the plan's four wordings, eight more and every old wording quoted in this
  increment's corrections; the deck's other claims grouped by page; the tests under the two Pythons run at the same
  time.
- The review's fixes, on 2026-10-29 and 2026-10-30, by step:
  - The rows (R1-1 to R1-3): the topic file's opening and the medically-frail-defined item say "and anyone acting
    for them or with them", shorter than the order's list; the Sources on entry 147's lines 24 and 28 quote only "in
    his official capacity as", so no official is named; the six-months Note says the order bars the defendants;
    the documents row keeps "may seek from an individual", resting on its Note's quote of deck line 372; that row's
    rule item names no section in its pointer, since the checker rejects a section number its row's Rule lacks.
  - § 1614(a)(3)(F) and the time to appeal (R1-4, R3-S3): the identifier disabled-under-former-state-plan; the
    Count II sentence in the Notes of the 8 rows whose Note says the court upheld their provision, and not in
    frailty-reverified-at-least-every-12-months, on whose (f)(1)(iii) the court did not rule; that sentence in
    Notes only, since each of those Rechecks already names an appeal; the (F) Note says nothing on how the former
    plans defined the term; "any party" rests on the Legal Information Institute's copy of 28 U.S.C. 2107.
  - The skill and the orientation (O1, R3-S2, R3-N4, R4-1, R2-1, R5-1, R5-3): the line holding the 2026-10-23
    correction mark rewrapped, its quoted words unchanged; no new mark for the case item's sentence on the RECAP
    check of 2026-10-23, which moved to increment 2.1's Done entry rather than being corrected; the (f)(1) rows
    named by rule rather than listed; disabling-mental-disorder-examples added to the supplemental rule item, since
    it now cites entry 148; the 59(e) item points at the appeal item's rows; the orientation's plain meanings,
    "cancel" among them; R5-1's heading as the review worded it; the case item's description of the entries, Taylor's
    list of challenged provisions, the lookback's description and the govinfo item's premise trimmed as well as the
    times.
  - The analysis files (R3-S1, R3-S5, R3-N5, R3-N7 to R3-N9): the N9 mark rather than restoring the old words, since
    "This is" would have no referent after the pointer; N7's words copied from section 2's (c)(5) row, keeping
    "enjoined CMS"; `docs/design.md` says "the time to appeal" without "for any party".
  - The citation pattern (R2-N5): no word for the boundary in the Formats, which already say a citation of any other
    section stays text; `\b` as the boundary, which also keeps a lettered section such as 1614A from linking to 1614;
    the two cases added as subtests of the existing test, so the count stays 358.
  - This plan (R3-S4, R3-N6, R2-2): the dated lines in 2.3, 2.6 and 2.7 edited without a mark, being new in this
    increment; the marks on Delivers and Deliberately not dated 2026-10-29, the review's date, though the clock read
    2026-10-30; Delivers' "the government's time to appeal" corrected in this step, the earlier steps having left
    it; Deliberately not pointing at the open question, which says what was read in the briefs, rather than at this
    entry, which does not.
  - The final run (R6-1, R6-2): the search made case-insensitive, which adds decision record 0013's "The
    government's time to appeal"; each old wording searched by a fragment without bold; "must not reverify" searched
    though R3-S1 as revised keeps it; no count of hits given, since the command finds its own lines here; the seven
    long Citation lines on the court-cited rows wrapped at 120 like prose. Left longer than 120: the skill's
    description, which is one line of frontmatter; its Topics line for this topic, which is a link and nothing else;
    three question headings in `open-questions.md`; and a URL line in the epic design.
- The orchestrator's, from the review to this entry:
  - Confirming the review's findings: R2-N5, a note, taken as should fix, since it is code this increment changed; R5-2
    rejected for this increment and offered to the owner, since it changes the Formats for every orientation; R2-N3,
    R2-N4, R2-N6 and R2-1's idea of failing the checker on a misspelled orientation identifier left for the owner as
    later work.
  - Fix step 3's pause: `SKILL.md` accepted at the 2,471 words the trim reached, 2,485 after the hand fixes, since it
    could not reach the target of about 1,700 the orchestrator had set; the stay and appeal items naming their rows by
    rule rather than listing them; nothing cut outside the review's findings; and moving each topic's conflicts out of
    Precedence left to the owner.
  - Fix step 4's pause: "must not reverify" kept, since 91 FR 33366 supports it, and only the citation of its sentence
    changed; `what-matters-most.md` line 166 left as it was.
  - The fix checks: their findings fixed by the orchestrator by hand rather than in another fix loop; FC-O7 rejected.
  - The fresh-session runs: once on each model for each question, after the fixes, and their lapses recorded without
    changing the skill.
  - The clause in `docs/design.md` under "What has to be true" that names this topic's corrections beside increment 1's
    and 2.1's, which the plan does not list; without it the sentence leaves them among the corrections that wait for
    their topics.
  - This entry's heading gives the day in UTC on which the increment landed, since every time in the entry is UTC.
  - The checks after this entry: the finding on decision record 0013's appeal wording rejected, as R3-S3 had left it;
    HCPF's pages named in increment 4's dated line, not in the skill's watch list, since increment 4 writes Colorado's
    frailty facts and the skill's rule items already give the definition in force in Colorado; the dates set at the
    commit to the day the increment landed.
  - Before the commit, on 2026-11-04: govinfo's copy of entry 147 not stored here, though decision record 0013 makes a
    copy whose bytes differ a source of its own, and offered to the owner as the next change; the watch list's item for
    2026-11-27 and the note of Colorado's state fact on renewal-notice-with-renewal-form, both older than this
    increment, left as they are and offered to the owner for a correction, since HCPF's deck has the Medical Services
    Board read the draft on 2026-12-11; KFF's and Georgetown's readings of the vacatur's reach left out of the open
    question, since CMS is the one who can answer it.

Review. The full review, on 2026-10-29, ran six mandates two at a time, each against its own source. The 36 rows and
their rule items against the stored sources, GPT-5.6 Sol: 2 blocking and 2 should fix. The checker, generator and tests
against the code, with 20 breaks in a clone, Claude Opus 5.5: 2 should fix and 5 notes; of the breaks, the 14 that
should fail did, 5 passed (a rule item's meaning changed, an open question deleted, a misspelled identifier in a
question's Raised, a rule item in the wrong topic file, a misspelled identifier in the orientation), and 1 failed only
until the pages were rebuilt. The corpus changes beyond the rows against the stored sources, the research and the
decision records, Claude Opus 5.5: 5 should fix and 9 notes; its search at about 23:30 UTC for anything published since
the ruling found nothing that changes a conclusion. A red team against the plan, decision records 0006, 0007 and 0013
and `docs/design.md`, GPT-5.6 Sol: 1 blocking, 4 should fix and 1 note. A cold reader, as a policy expert on the pages,
a fresh session and the next session, GPT-5.6 Sol: 2 should fix and 2 notes. A do-it reviewer carrying out the plan's
checks, `CONTRIBUTING.md`'s and the README's commands and one stored order's manifest commands in a clone, Claude Opus
5.5: 1 should fix and 1 note. That is 37 as reported: 3 blocking, 16 should fix and 18 notes. Each was checked against
the files: 35 were confirmed, 1 was confirmed in part and 1 was rejected for this increment. The orchestrator added
three of its own: `SKILL.md`'s size, a byte count in a memory outside the repository, and its own miscount of the rows
with a State election, 10 where there are 11, in a report to the owner. Six issues were raised by more than one
reviewer, and a seventh, `SKILL.md`'s size, by a reviewer and the orchestrator. The blocking ones were the preamble's
examples of disabling mental disorders, given without half their condition and with no order cited, and the deck's
documents row, which kept a trigger from tiers resting on the vacated words, raised by two reviewers. The rejected one
was linking each open question the orientation names to its own heading, which changes the Formats' rule for every
orientation, and is offered to the owner instead. The one confirmed in part was the claim that States must not reverify
American Indian status: it holds on the preamble at 91 FR 33366, which neither the reviewer nor the orchestrator had
read, so only its citation changed; the fix step found it. One decided fix fell short: `SKILL.md` came to 2,485 words,
where the orchestrator had set about 1,700, as the deviations say. Not fixed here, and offered to the owner: the checker
passes when an open question is deleted, when a question's Raised names no row, when a rule item sits in another topic's
file and when an orientation misspells an identifier; and docket-entry citations do not link on the pages. A fix loop of
seven steps applied the rest. The fixes then had two checks, one per model family, each against the log's decided fixes
and the stored sources. GPT-5.6 Sol: 2 should fix and 1 note, with every count in this entry recounted and matching. The
should fix were the four places, the dated lines in 2.3, 2.6 and 2.7 and this entry's line on them, that said "only one
of those stops row work", which read as one particular event and now say "any one of those"; and the stored § 1614
page's size, still wrong in the orchestrator's scratch notes and in a memory outside the repository after the
orchestrator had found it (O2), both corrected. The note was this paragraph and the fresh-session results, still to be
written. Claude Opus 5.5 found every fix applied as decided, with 3 should fix and 8 notes. The should fix were
disabling-mental-disorder-examples' rule item, whose "It says" read as the court after the new sentence and now says
"The preamble says"; a row and its item that spoke of "the definition's words that the second of those conditions
applies", now "on which the second of those conditions rests"; and this entry's count of 21 rows on the two paragraphs,
where there are 19. Seven notes were taken: the skill's mark quoting only "On" for a removed sentence now says where the
sentence went; a search fragment that spanned bold markers, and so could match only its own line, now avoids them;
medically-frail-defined's Rule names the defendants as the order does, as its sibling court rows do; the documents row
has a Source for its "from an individual"; the vacatur row's Note says the rules on the time to appeal are not stored
and that a timely 59(e) motion would restart it; two of the orientation's plain-language sentences say what is cancelled
and which rows say what; and a topic item says the order "states no end date for either", as its row does. One was
rejected: `open-questions.md` line 368's "enjoins CMS from penalizing" is true, and R1-3 leaves prose that names CMS
alone as it is. The orchestrator made these fixes by hand, each an exact replacement asserted once, and diffed the files
against snapshots taken before. A first script refilled whole paragraphs beyond the changed lines; its files were
restored from the snapshot and the fixes redone, refilling only the changed item. After the hand fixes the pages were
rebuilt, the checker printed 163 rows and 0 warnings under both Pythons, and the tests passed, as the first list says.

After this entry was drafted, on 2026-10-30, two more checks ran, each on GPT-5.6 Sol and read-only: one on sources the
review had not had, one on text no reviewer had seen. The first looked for anything since the ruling, in RECAP's two
dockets and the First Circuit, CMS's newsroom and site map, the Federal Register and its public inspection list, HCPF,
the Medical Services Board, the Colorado Attorney General and published analyses, and read the parties' briefs against
what the corpus says of them: 2 should fix and 2 notes. It found nothing filed or published since that changes a row,
though medicaid.gov answered 403. The briefs say what the corpus says they say: both sides argued that vacatur reaches
every state (entry 104, ECF page 36; entry 138-1, ECF page 41), and the government that CMS is likely to reimpose the
provisions by a supplemental interim final rule (entry 142, ECF page 19). Of its should fix, one was rejected: decision
record 0013's "The government's time to appeal" is true of the government, an accepted record is superseded rather than
edited, and the review had left it under R3-S3. The other was taken: HCPF's work-requirements page and its FAQ still
list the medically frail conditions for a person "for whom their condition prevents them from completing 80 hours per
month of work, school, and/or volunteer activities", and increment 4's dated line now names both pages. The second read
the hand fixes, this entry's new text, the design clause and the commit message: 5 should fix and 1 note, and it found
the hand fixes matched their findings and sources. The should fix were `SKILL.md`'s count, 2,485 words where this entry
said 2,471, since a hand fix added 14; Claude Opus 5.5's last answer to the bipolar question, which, sent after a first,
named no skills; this paragraph's count of confirmed findings, which had left out the rejected one; the commit message's
claim that every other finding was applied; and the dates that hold only if the increment lands on the day this entry's
heading gives. The first four were taken. The dates were set at the commit to the day the increment landed, 2026-11-04.
The note, that the watch list lacks the query times the plan's check asks for, was already among the deviations.

Before the commit, on 2026-11-04, the orchestrator checked the sources again, since four days had passed; the dockets
are above. govinfo had published entry 147 as granule USCOURTS-mad-1_26-cv-12962-1, dated 2026-10-29: 281,447 bytes
where the stored copy is 187,147, with the same 16 pages and the same 3,693 words in the same order by pypdf's
extraction. The Federal Register held one CMS document since 2026-10-29 that mentions community engagement, a Privacy
Act notice of a matching program, and none that mentions medically frail; its public inspection list held one CMS
document, a correction to a notice of information collection. medicaid.gov's community engagement page, which answered
over HTTP/2, lists nothing posted after the frailty deck of 09/08/2026, and the deck's bytes match the stored copy.
HCPF's two pages had the same text as on 2026-10-30. The Medical Services Board's page lists its next meetings as
November 13 and December 11. HCPF's deck of 2026-09-28, which is not stored, has updated draft language submitted to the
Board on November 27 and an emergency reading at its meeting of December 11 (page 30; research L5, line 45), where the
skill's watch list says the Board takes up the draft on 2026-11-27 and the note of Colorado's state fact on
renewal-notice-with-renewal-form says a Board reading that day; both are older than this increment. KFF and Georgetown's
Center for Children and Families, both on 2026-11-02, read the vacatur as reaching every state, and KFF says HHS had not
announced whether it would appeal. None of it changes a row.

## 2.3a Mandatory exceptions

(Added 2026-11-13: decision record 0015 splits 2.3 into 2.3a and 2.3b, since its inventory before the first row came to
76 rows; the items below that came from 2.3 keep their words. This half's inventory is 20 rows, and 2.3b's is 56.)
(Corrected 2026-11-14: said "This half's inventory is 20 rows"; its inventory before the first row came to 20 rows,
part B2 added 5 after the rows and the fixes after the review added 9, so this half has 34 rows by `###` headings
under its topic's heading; full review 2026-11-14, cold reader R5-B2.)

### Delivers

- Rows for § 435.553, its opening paragraph and (a) and (b); § 435.555(a) to (f); and § 435.557(g), from the stored
  correction. A paragraph named takes its own text, the words before its first subparagraph included. About 41 rows,
  decision record 0006's inference from 1,623 words of regulation text.
  (Added 2026-11-13: of these, § 435.555(a) to (f) and § 435.557(g)(2) are increment 2.3b's, and this half writes
  § 435.553, its opening paragraph and (a) and (b), and § 435.557(g)(1). Its inventory before the first row came to
  20 rows: 6 on § 435.553, 7 on what it brings in, 2 on § 435.557(g)(1) and 5 from the preamble, one of which, that
  specified excluded individuals are not deemed compliant, may fold into a Note, giving 19; decision record 0015;
  inventory 2026-11-13.)
- Any provision outside the rule that its rows rest on, stored as served with a manifest entry and a `.gitattributes`
  line. The mark below names them, under decision record 0015. (Corrected 2026-11-13: said "Decision record 0006 names
  none for this topic."; decision record 0015; sizing review 2026-11-13.)
  (Added 2026-11-13: what its paragraphs bring in, and how each is handled under decision record 0015. Rows: SSA
  1902(a)(10)(A)(i)(I) to (V), 5, with (VI) and (VII) left out because they describe only children under 19, whom
  § 435.553(a)(1) already excepts; 42 CFR 435.1010's definitions of inmate of a public institution, public institution
  and institution for mental diseases, 3, from eCFR XML stored here; § 435.4's tax dependent, 1, with 26 U.S.C. 152 in
  its Note; §§ 440.2(a), 440.10, 440.150(a) and (b), 440.155(a), (b), (c) and (e), 440.160, 440.170(e) and 440.170(g),
  11, the distinct parts of § 440.150(b) and § 440.155(c) and the swing-bed hospitals of § 440.155(e) included, since
  they say where the services of § 435.555(d)(1)(i) may be furnished and so can decide whether a stay counts, with
  § 440.155(d), which bars a state from requiring a transfer that could harm the person, left out under 0015's first
  exception, and § 483.5(b), which § 440.155(c) names, handled in the inventory before the first row; and 44 CFR
  206.32(f), the incident period, 1, which the preamble reads into § 435.555(d)(2)(iv). Stored and cited in a row's
  Note, under 0015's second exception: SSA title XVIII parts A and B, on Medicare, the National Emergencies Act and
  the Stafford Act. Cited in a Note: the Bureau of Labor Statistics, named as a data source. Quoted in a Note, as
  increment 3's: SSA 1902(xx)(3)(A) and § 435.907(a). About 61 rows at 40 words a row and about 72 at 31. If the
  inventory before its first row passes 64, the topic splits as 0015 says, into 2.3a, mandatory exceptions, § 435.553
  and § 435.557(g)(1), and 2.3b, short-term hardship, § 435.555 and § 435.557(g)(2). Decision record 0015; sizing
  review 2026-11-13; plan review 2026-11-13, finding 1; read in docs/domain/cms-2454-ifc/2026-11094.xml:3625 to :3629
  and :3741 to :3748.)
  (Corrected 2026-11-13: the mark above said "440.170(e) and 440.170(g), 10, the distinct parts"; it names 11
  paragraphs, and the inventory before the first row gives § 440.155(a) and (b) a row each; decision record 0015;
  inventory 2026-11-13.)
  (Added 2026-11-13: of what the mark above names, this half's are SSA 1902(a)(10)(A)(i)(I) to (V), 5 rows, and
  § 435.1010's definitions of inmate of a public institution and public institution, 2 rows, from eCFR XML stored
  here; SSA title XVIII parts A and B, 42 U.S.C. 426 and 1395o, stored and cited in a row's Note; and SSA
  1902(xx)(3)(A), quoted in a Note as increment 3's. The provisions the subclauses of SSA 1902(a)(10)(A)(i)(I) to (V)
  name are cited in the rows' Notes under 0015's second exception, and get no rows, since the preamble says a State
  would generally have information on who is in a mandatory eligibility group from its eligibility determination.
  The rest are increment 2.3b's. Decision record 0015; inventory 2026-11-13; read in
  docs/domain/cms-2454-ifc/2026-11094.xml:1996.)
  (Added 2026-11-13: after the build, what public institution brings in was handled under 0015, as the inventory's
  part B2 records: § 435.1010's institution, medical institution, child-care institution and publicly operated
  community residence, its (a) and (b), 5 rows; § 440.150, increment 2.3b's, stored here and quoted in a Note;
  § 440.140, which covers only individuals aged 65 or older, left out under 0015's first exception; and an open
  question on the residence, since the 20 CFR 416.231(b)(6)(i) that § 435.1010 cites for it has no version in eCFR.
  So this half has 25 rows. Decision record 0015; inventory 2026-11-13, part B2; read in
  docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml:40 to :56 and
  docs/domain/sources/ecfr/2026-11-12/42-cfr-440.140.xml:3.)
  (Added 2026-11-14: after the review, GovInfo's 2024 United States Code for 42 U.S.C. 1396d and 1382, on the groups
  of SSA 1902(a)(10)(A)(i)(II), (III) and (V); 1396u-1, SSA 1931(a) and (b), on subclause (I); and 426-1, 1395i-2
  and 1395i-2a, among the provisions that set Medicare part A, each stored and cited in a row's Note under 0015's
  second exception, with no row. Full review 2026-11-14, rows against source R1-7 and red team R4-2, R4-5 and R4-6.)
  (Added 2026-11-14: after the review, CMS letter SHO 16-007 of 2016-04-28, which the preamble's footnote 80 cites,
  stored as served with its text extraction, and 9 rows at the agency guidance tier on who is and who is not an
  inmate of a public institution in the settings it names, under 0015, with the passages that cannot change whether
  the requirement applies, whether a person meets it or what they must do left out. So this half has 34 rows. Full
  review 2026-11-14, red team R4-10; read in docs/domain/cms-2454-ifc/2026-11094.xml:1280 to :1282.)
  (Added 2026-11-14: after the review, two open questions for CMS, with no side picked: whether a person enrolled in
  part B solely for coverage of immunosuppressive drugs, under 42 U.S.C. 1395o(b), is enrolled for benefits under
  part B for § 435.553(a)(2); and whether the letter's readings decide who is an inmate for the inmate exclusion and
  the post-release exception where they go beyond § 435.1010. Full review 2026-11-14, rows against source R1-8,
  corpus against source R3-6, cold reader R5-S1 and red team R4-7 and R4-10.)
- The topic file
  `.kiro/skills/medicaid-community-engagement/references/mandatory-exceptions-and-short-term-hardship.md`, whose
  first line is `# Exceptions for a month: mandatory exceptions, and optional short-term hardship exceptions`; its
  item under `## Topics` in `SKILL.md`, at about 25 words; and, in the skill's description, the clause "exceptions for
  a month, such as a hospital stay, a disaster or high unemployment" of the wording in the standing constraints, with
  "that no state can waive them" dropped. (Corrected 2026-11-13: said "words in the skill's description for
  exceptions for a month, mandatory exceptions and optional short-term hardship exceptions"; decided by the owner.)
  (Added 2026-11-13: this half creates the topic file, with that first line, since both halves share it, and its item
  under `## Topics`, and adds to the description the words "exceptions for a month" of that clause, with "that no
  state can waive them" dropped; increment 2.3b adds ", such as a hospital stay, a disaster or high unemployment";
  decision record 0015.)
- The review page `docs/review/mandatory-exceptions-and-short-term-hardship.md`, listed on the landing page, and its
  start-here rows under the key `mandatory-exceptions-and-short-term-hardship`, chosen by decision record 0006's rule.
  (Added 2026-11-13: created here over this half's rows; increment 2.3b adds its rows and chooses the start-here rows
  again over both halves'; decision record 0015.)
- The review pages' citation links extended to the citations this topic introduces first: `CFR_PART` in
  `scripts/review_pages/constants.py` accepts title 44, for 44 CFR 206.32(f), and a new `USC_PART` pattern, built as
  increment 2.5's item on the review pages describes, links a citation of 42 U.S.C. to its stored copy, with a case for
  each in `test_links_each_kind_of_part_and_leaves_the_rest_as_text`. Each later topic adds the U.S.C. titles it
  introduces first. (Added 2026-11-13; sizing review 2026-11-13.)
  (Added 2026-11-13: this half adds `USC_PART`, for 42 U.S.C., with its case; `CFR_PART` for title 44, with its case,
  is increment 2.3b's; decision record 0015.)
- Its 2 entries of `what-matters-most.md` section 12, each a row or part of one with the error quoted in the row's
  Note: citing the post-release exception as § 435.553(a)(5), and "Under 19 is an exclusion".
  (Added 2026-11-13: both are this half's, on § 435.553(b) and (a)(1); decision record 0015.)
- Rows carrying the subject of the dangerous finding L8-3, the dependent's three prongs in § 435.555(b)(1), which the
  fix before increment 2.1 corrected in place. The Done entry records these rows as coverage of that correction and
  does not list L8-3 as applied again. And L2-14's part on Medicare, as rows.
  (Added 2026-11-13: the rows on L8-3's subject are increment 2.3b's, and this half writes L2-14's part on Medicare,
  on § 435.553(a)(2); decision record 0015.)
- Increment 2.1's rows inmate-of-public-institution-excluded and inmate-means-held-involuntarily-in-custody compared
  with § 435.1010 once it is stored, the corpus's first reading of it, each given a dated `Corrected:` where it says
  more or less than the section. (Added 2026-11-13; sizing review 2026-11-13.)
- Pointers, once its rows carry every claim: in `rule-extract.md`, section 3, "Mandatory exceptions", section 5,
  "Optional short-term hardship exceptions", and subsection 7.8, "Mandatory exception verification"; in
  `what-matters-most.md`, section 2, "Who it applies to", with the rows of increments 2.1 and 2.2, and section 10,
  "Optional short-term hardship".
  (Added 2026-11-13: this half points `rule-extract.md` section 3 and subsection 7.8, and `what-matters-most.md`
  section 2 with the rows of increments 2.1 and 2.2; `rule-extract.md` section 5 and `what-matters-most.md` section 10
  are increment 2.3b's; decision record 0015.)
- Corrected in place where its rows say otherwise: `rule-extract.md` section 0, "The three-tier status model", pointed
  in increment 2.6a. (Corrected 2026-12-01: said "pointed in increment 2.7"; decision record 0017.) The parameters of
  `rule-extract.md` section 10 on its paragraphs become State elections of its rows.
  (Added 2026-11-13: this half corrects section 0 where its rows say otherwise; the parameters of section 10 are
  increment 2.3b's; decision record 0015.)
- A row that relies on § 435.557(a)'s "reliable information available to the State" or "period of enrollment", or on
  § 435.557(b)(2) or (b)(4), which § 435.557(g)(1) applies, quotes the later paragraph's words from the stored
  correction in its Note and names the paragraph.
  (Added 2026-11-13: this holds for the rows of both halves; decision record 0015.)
- The inherited rows showing-of-compliance-or-exception, notice-says-how-to-show-compliance,
  notice-gives-hardship-information-where-elected and adverse-notice-names-both-failures rechecked, for §§ 435.553
  and 435.555, each given a dated `Corrected:` where a new row shows it says more or less than its source.
  (Added 2026-11-13: this half rechecks showing-of-compliance-or-exception, notice-says-how-to-show-compliance and
  adverse-notice-names-both-failures for § 435.553; notice-gives-hardship-information-where-elected, and the other
  three for § 435.555, are increment 2.3b's; decision record 0015.)

### Deliberately not

§ 435.555 and § 435.557(g)(2), with the docket check before any row on § 435.555(d)(2)(i) or (iv), which increment
2.3b writes. SSA 1902(a)(10)(A)(i)(VI) and (VII), which describe only children under 19, whom § 435.553(a)(1) already
excepts. Verification in general, § 435.557(a) to (c) and (e), which increments 2.6a and 2.6b write. (Added
2026-11-13; decision record 0015.)

### Why this shape

§ 435.557(g)(1) verifies the mandatory exceptions of § 435.553, so the two are reviewed together, as (g)(2) is with
§ 435.555 in increment 2.3b. The mandatory exceptions come first because § 435.553 binds every state, where § 435.555
applies only where a state elects it, and because its (a)(4) and (b) rest on increment 2.1's rows on specified
excluded individuals and on inmates of a public institution. (Added 2026-11-13; decision record 0015.)

### How you know it worked

- `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) and `/opt/homebrew/bin/python3 -m unittest discover -s
  tests` (3.14.6) both pass, each run as its own command.
- `scripts/check-corpus.py` exits 0 under both and prints its counts.
- `docs/review/mandatory-exceptions-and-short-term-hardship.md` exists and the checker compares it.
- eCFR XML of § 435.1010, and GovInfo's 2024 United States Code for 42 U.S.C. 1396a, 426 and 1395o, are in
  `docs/domain/sources/MANIFEST.json`. (Added 2026-11-13; decision record 0015.)
- Each ledger finding this increment applies appears once in its Done entry, applied or rejected with a reason.
- A search of `docs/domain/` outside the stored sources and the research records finds each corrected claim's old
  wording only in its dated correction.
- The Done entry lists each paragraph in Delivers with the rows that carry it, or the reason it has none, and each
  claim of each passage pointed in `rule-extract.md` and `what-matters-most.md` with the row that now carries it.
- A fresh agent session is asked: "I got out of county jail in August. Does the Medicaid work requirement count the
  next few months against me?" It runs, with no skill named, and a miss is handled, as in increment 2.1. Its answer
  says that a state must deem an applicable individual to have demonstrated community engagement for a month if, at
  any point during the 3-month period ending on the first day of that month, the individual was an inmate of a
  public institution; that an inmate of a public institution is a person who is living in a public institution, and
  that a person is not an inmate while in a public educational or vocational training institution for purposes of
  securing education or vocational training, or while in a public institution for a temporary period pending other
  arrangements appropriate to their needs; that a public institution is an institution that is the responsibility of
  a governmental unit or over which a governmental unit exercises administrative control, and does not include a
  medical institution, an intermediate care facility, a publicly operated community residence that serves no more
  than 16 residents, or a child-care institution with respect to children for whom foster care maintenance payments
  are made under title IV-E of the Act and children receiving AFDC foster care under title IV-A; and that whether the
  person was an inmate of a public institution, and for which months the state deems them to have demonstrated
  community engagement, is the agency's determination, labeled Deferred, with the agency named as the one to ask. It
  cites by identifier the rows mandatory-exception-deemed-to-have-met-the-requirement-for-the-month,
  inmate-in-the-3-months-before-the-month-is-a-mandatory-exception, inmate-of-a-public-institution-defined and
  public-institution-defined, or the identifiers those rows are given, and says which skills it loaded. (Added
  2026-11-13: checked clause by clause against docs/domain/cms-2454-ifc/2026-11094.xml:3623 and :3629 and against
  § 435.1010 as eCFR served it on 2026-11-13 in the sizing review; decision record 0015.)

### Needs from you

The owner's go before it starts. Nothing else, unless eCFR or GovInfo refuses automated requests, in which case a
copy downloaded in a browser. (Added 2026-11-13; decision record 0015.)

### Done, 2026-11-14

For the owner, a reading route. The rows where a wrong answer costs a person most, all in
`docs/domain/community-engagement-extract.md` under the heading at line 4326:

- mandatory-group-receiving-cash-assistance (line 4514), on SSA 1931, where receiving cash assistance today is not
  by itself enough, and whose subclause names provisions repealed in 1996;
- under-19-for-part-of-the-month-is-a-mandatory-exception (4358), which reaches a month and not the person;
- medicare-part-a-or-b-is-a-mandatory-exception (4387), where being eligible to enroll is not being enrolled;
- the two rows on the months after release, inmate-in-the-3-months-before-the-month-is-a-mandatory-exception (4489)
  and post-release-exception-counts-from-when-incarceration-ended (5434);
- the 9 rows on CMS letter SHO 16-007, from inmate-held-involuntarily-whatever-the-custody-label (4995) to
  medical-institution-serving-mainly-inmates-is-a-correctional-institution (5269), agency guidance on who is an
  inmate, with 2.1's inmate-means-held-involuntarily-in-custody (2928) beside them.

The four new open questions, in `docs/domain/open-questions.md`, each for CMS with no side picked:

- "Which places are not public institutions for the inmate exclusion and the post-release exception: those 42 CFR
  435.1010 lists, or those the preamble names?" (line 420);
- "What defines the publicly operated community residence that 42 CFR 435.1010 leaves out of public institution,
  which cites a section eCFR holds no version of?" (460);
- "Is a person enrolled in part B solely for coverage of immunosuppressive drugs enrolled for benefits under part B
  for the Medicare exception?" (488);
- "Do the readings of CMCS SHO letter #16-007, written for the Medicaid payment exclusion, decide who is an inmate
  for the inmate exclusion and the post-release exception where they go beyond 42 CFR 435.1010?" (510).

Then the deviations, what is still unverified and the judgment calls, in that order, after the pointers below.

Built on the branch `corpus-2.3a-mandatory-exceptions`, off main at b27f101, on 2026-11-13 from about 22:11 to 23:59
UTC, in thirteen checklist steps. The watch-list check and the inventory were taken for 2.3 before the split. Six
reviewers followed on 2026-11-14 from about 00:03 to 00:36 UTC, a fix loop of nine steps from about 00:37 to 01:48
UTC, two fix checks at 01:53 and 02:03 UTC, and one step of hand fixes from 02:05 to 02:25 UTC.

Against "How you know it worked", as observed on the final tree, after the hand fixes:

- Tests. `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) ran 384 tests, OK, from 02:16:02 to 02:23:39 UTC,
  and `/opt/homebrew/bin/python3 -m unittest discover -s tests` (3.14.6) ran 384, OK, from 02:16:03 to 02:24:32 UTC.
  Main has 382. The build added four cases to
  `CitationLinkTest.test_links_each_kind_of_part_and_leaves_the_rest_as_text` and no method; its linking case,
  `42 U.S.C. 1396a(a)(10)(A)(i)(I)`, failed under 3.9.6 at 22:45:56 UTC before the code changed (an AssertionError,
  the citation left as text) and passes now, and the three cases that stay text passed before and after. The fix
  loop replaced one case and added two methods to `CitationLinkTest` (R2-1, R2-2), so the count is 384. Main's 382
  was counted on main itself by the do-it reviewer, with `countTestCases()` on a `git archive` of it.
- The checker. `/usr/bin/python3 scripts/build-review-pages.py` at 02:15:57 UTC wrote 7 pages, and
  `scripts/check-corpus.py` under each Python printed `Checked 197 rows (1 say Verified: no, 0 verified by a
  person), 73 sources, 10 state facts (2 marked not published), 0 warnings, 197 skill items.` and exited 0. Main
  gives 163 rows, 54 sources and 163 skill items. The same line came at 01:38:12 and 01:46:38 UTC in the fix loop
  and at 02:07:58 UTC in the hand fixes' first run.
- The review page. `docs/review/mandatory-exceptions-and-short-term-hardship.md` exists, 382 lines by `wc -l`,
  linked from the landing page to the page and to its start-here rows (`docs/review/README.md` lines 82 and 21), and
  the checker compares it with what the generator makes. `docs/review/` holds 7 files by `ls`.
- The sources. eCFR XML of §§ 435.1010, 440.140 and 440.150 and of 20 CFR 416.201 and 416.211, eCFR's versions list
  for 20 CFR 416.231, GovInfo's 2024 United States Code for 42 U.S.C. 1396a, 426, 1395o, 1382, 1395i-2, 1395i-2a,
  1396d, 1396u-1 and 426-1, and letters SMD 26-006 and SHO 16-007 with their extractions are in
  `docs/domain/sources/MANIFEST.json`: 73 entries by Python's `len` of its `sources` list, 54 on main, so 19 new.
- The ledger finding, the section 12 entries, the paragraphs of Delivers and the pointed claims are below, each once.
- The old-wording search is below with the pointers.
- The fresh-session test, on the plan's question "I got out of county jail in August. Does the Medicaid work
  requirement count the next few months against me?", with no skill named, ran twice on each model. Each time both
  loaded `medicaid-community-engagement` and `hhs-benefits` unprompted, opened the topic file, named their skills,
  cited rows by identifier, said the window reaches September, October and November and not December, and gave a
  next action.
  - Before the review, 2026-11-14 at about 00:00 to 00:02 UTC. GPT-5.6 Sol (32 s) said Medicaid must treat September
    to November as met before its Deferred paragraph, did not say the requirement starts with coverage on or after
    2027-01-01, and cited one of the plan's four rows. Claude Opus 5.5 (67 s) opened by deferring, said the months
    probably fall before the requirement starts, asked for the state and year, brought in Colorado, which the person
    never named, and cited two of the four among nine.
  - After the fixes, Sol 01:53:17 to 01:53:46 UTC and Opus 01:53:17 to 01:54:25 UTC, neither changing a file. Both
    now said the months turn on the year, the state's start date and the months reviewed (R5-S4's sentence), and
    both cited correctional-institutions-include-contracted-and-penal-settings. Sol opened "the federal rule gives
    you a mandatory exception for September, October, and November" and wrote its labels in lower case; Opus opened
    "No.", then labeled Conditional and Deferred, gave the 2027-01-01 start, and again named Colorado.
  - Neither run gave § 435.1010's definitions of inmate of a public institution and public institution, which the
    plan's expected answer lists. Under red team R4-18 the miss is recorded as observed and the skill was not tuned
    toward it, since a county-jail answer does not need § 435.1010's exclusions and tuning to the plan's rows would
    teach the test its answers. Each model still opened with a verdict, which `SKILL.md` already forbids, so no
    instruction was added.

The split, under decision record 0015. The inventory taken before the first row on 2026-11-13, on the branch
`corpus-2.3-exceptions-for-a-month`, came to 76 rows (A 6, B 7, C 2, D 31, E 14, F 2, P 14), past 64. So 2.3 became
2.3a, § 435.553 and § 435.557(g)(1), 20 rows (A, B, C and P1 to P5), and 2.3b, § 435.555 and § 435.557(g)(2), 56
rows (D, E, F and P6 to P14). The plan-split step gave each half its five fields, moved 2.3's Deliberately not, Why
this shape, How you know it worked and Needs from you to 2.3b in their words, gave 2.3a its own and the question on
the months after release from jail, and corrected 2.3's mark of 2026-11-13 from 10 part 440 rows to 11. This half
then grew to 25 rows with part B2 and to 34 with the review's fixes (see Deviations).

The watch-list and docket checks. Before the split, on 2026-11-13, each RECAP query was
`/usr/bin/python3 .agents/docket-check/recap.py <command> '<query>'`, the docket helper's form:

- Massachusetts v. Oz, D. Mass. 1:26-cv-12962, RECAP docket 73546826: 22:11:39 UTC, `entries 'docket_id:73546826 AND
  entry_number:[152 TO 999]' 60`, none after 151; control 22:11:44 UTC, `entries 'docket_id:73546826 AND
  entry_number:[146 TO 151]' 60`, returned 147 to 151. Entries 150 and 151, filed 2026-11-06, are the transcript of
  the hearing of 2026-10-22 and the notice of its filing: no notice of appeal, Rule 59(e) motion, stay request or
  order.
- Taylor v. Kennedy, D. Md. 1:26-cv-03705, RECAP docket 74813673: 22:11:56 UTC, `entries 'docket_id:74813673 AND
  entry_number:[75 TO 999]' 60`, none after 74; control 22:12:03 UTC, `entries 'docket_id:74813673 AND
  entry_number:[68 TO 74]' 60`, returned 68 to 74 with 74.1 to 74.6. Entries 68 to 74, filed 2026-11-03, are amicus
  appearances, a motion for leave and its order, a notice of the administrative record, a disclosure statement and
  entry 74, the government's motion to dismiss, with 74.1, the memorandum for a cross-motion to dismiss or for summary
  judgment: the cross-motion the watch list said was due 2026-11-03. No order on a challenged provision.
- The First Circuit: 22:12:36 UTC, `dockets 'court_id:ca1 AND caseName:(Massachusetts AND Oz)'`, count 0; 22:13:06
  UTC, `dockets 'court_id:ca1 AND caseName:(Oz OR Kennedy) AND dateFiled:[2026-10-29 TO *]'`, count 0. Controls:
  22:12:47 UTC, `dockets 'court_id:mad AND caseName:(Massachusetts AND Oz)'`, returned 1:26-cv-12962, docket
  73546826; 22:14:00 UTC, `dockets 'court_id:ca1 AND dateFiled:[2026-10-29 TO *]'`, count 3, unrelated dockets.
- The Federal Register's API, 22:15:20 to 22:18:31 UTC: 14 CMS documents since 2026-11-04, none touching 42 CFR part
  435; on public inspection, 2026-23237, the CMS and Department of Education matching program, to be published
  2026-11-16; SNAP's proposed rules 2026-22936 (RIN 0584-AF10, published 2026-11-10) and 2026-22944 (RIN 0584-AF09),
  comments to 2026-12-10. The control for the IFC returned it.
- medicaid.gov's community engagement hub, 22:16:36 UTC over HTTP/2 (403 over HTTP/1.1 at 22:16:41 UTC): one new
  item, SMD 26-006, "Optional Hold Harmless Period for Community Engagement Implementation", posted 2026-11-13.
- eCFR, 22:18:24 and 22:18:26 UTC: title 42 up to date as of 2026-11-10; no new version of part 431 since 2026-10-15
  or of part 435 since 2026-11-04.
- HCPF's work-requirements page and FAQ, 22:17:34 and 22:17:38 UTC: the same dates as on 2026-11-04 (September 23
  and September 21, 2026), neither mentioning a hold harmless period; neither is stored, so this compares dates, not
  text. Colorado's emergency rule, 22:18:46 UTC: the same 520 text lines as the stored copy of 2026-10-17.
- Nothing blocked the run, and no dated watch-list item had come due since 2026-11-04.
- After the build, on 2026-11-13, with the same helper, as the orchestrator recorded it: Massachusetts v. Oz, none after
  151 at 23:41:34 UTC, control 150 to 151 returning 2; Taylor v. Kennedy, none after 74, control 73 to 74 returning 8
  entries, 74.1 to 74.6 among them; the First Circuit answered HTTP 502 at 23:42:15 UTC, then count 0 at 23:42:44
  UTC, with a control for the District of Massachusetts case that returned it. That record gives ranges, not query
  strings; in the helper's standing form they are `entries 'docket_id:73546826 AND entry_number:[152 TO 999]'` and
  `[150 TO 151]`, `entries 'docket_id:74813673 AND entry_number:[75 TO 999]'` and `[73 TO 74]`, and
  `dockets 'court_id:ca1 AND caseName:(Massachusetts AND Oz)'`, with `court_id:mad` for the control. The times of
  the Taylor v. Kennedy queries and of the controls are not recorded.
- During the review, the do-it reviewer repeated the RECAP check through CourtListener's public search page, not the
  helper, from 00:26:58 to 00:27:20 UTC on 2026-11-14, and found nothing after entries 151 and 74. Its First Circuit
  queries met a bot challenge and were not repeated.

Just before the commit, on 2026-11-14 from 02:48:01 to 02:49:21 UTC, with the same helper: Massachusetts v. Oz, `entries
'docket_id:73546826 AND entry_number:[152 TO 999]'`, none, with the control `[150 TO 151]` returning 2; Taylor v.
Kennedy, `entries 'docket_id:74813673 AND entry_number:[75 TO 999]'`, none, with the control `[73 TO 74]` returning 8
(73, and 74 with 74.1 to 74.6); and the First Circuit, `dockets 'court_id:ca1 AND caseName:(Massachusetts AND Oz)'`,
count 0, with the control for the District of Massachusetts returning the case after one answer of 429 and a 30-second
wait. RECAP held no notice of appeal, no Rule 59(e) motion, no request to stay and no order on a challenged provision;
it can lag PACER.

The skill's watch list now carries, each dated: Taylor v. Kennedy's cross-motion as entry 74; SNAP's two proposed
rules, replacing the item on RIN 0584-AF10, with a Corrected mark quoting its old words and naming 2.1's rows
snap-household-member-not-exempt-from-work-requirement-excluded and
snap-exclusion-covers-general-and-time-limit-work-requirements; the matching program 2026-23237, for increments 2.4
and 2.6b; and SMD 26-006 (`SKILL.md` lines 145 to 164), which gives both sides of the hold harmless period in the
letter's words, "applies to applications received and renewals initiated through and including June 30, 2027 (or
shorter hold harmless period implemented by the state)" (smd-26-006.txt:64 to :66) and "For applications submitted
and renewals initiated after the hold harmless period ends in the state" (:94 to :99). It says the period applies
only to conditioning eligibility under 1902(xx)(1) and § 435.559 (:76 to :79), that a state requests it in its
mitigation plan, CMS approving its use as part of that plan (:100 to :103), and that states starting it on
2027-01-01 are asked to notify CMS by 2026-12-11. It names the 34 rows citing § 435.558, the four SMD 26-001 rows,
the rows the item on CMS's response to the ruling names, and adult-group-eligibility-subject-to-community-engagement
with 2.7a's § 435.559 rows, and leaves the letter's own rows to 2.7b (R3-2, R3-5, R4-13).

The sources stored, all times UTC. Each manifest entry records the fetch command, the size and the sha256, so they
are not repeated; the fix loop's last step recounted the eight fix-loop files with `wc -c` and `shasum -a 256`.

- `docs/domain/sources/cms/smd-26-006.pdf`, CMS letter SMD 26-006 of 2026-11-13, from medicaid.gov over HTTP/2 with
  Chrome's headers, 22:38:09 on 2026-11-13, the watch step's bytes; `cms/smd-26-006.txt`, its extraction by
  `swift scripts/extract-pdf-text.swift` at 22:38:16, 146 lines, the same as the watch step's.
- `docs/domain/sources/ecfr/2026-11-10/42-cfr-435.1010.xml`, eCFR's copy for 2026-11-10, the date `titles.json` gave
  at 22:42:27, fetched at 22:42:34, its definitions word for word the sizing copy's once tags are removed.
- `docs/domain/sources/govinfo/42-usc-1396a-2024-edition-2026-11-13.html`, `42-usc-426-2024-edition-2026-11-13.html`
  and `42-usc-1395o-2024-edition-2026-11-13.html`, GovInfo's 2024 edition, current through 2025-01-06 and so before
  Public Law 119-21, each at 22:42:34, byte for byte the sizing copy; the 2025 edition redirected to an error page.
- Under `docs/domain/sources/ecfr/2026-11-12/`, eCFR's copies for 2026-11-12, the date `titles.json` gave at
  23:44:05: `42-cfr-440.140.xml` (23:44:05), `42-cfr-440.150.xml` and `20-cfr-416.201.xml` (23:44:06),
  `20-cfr-416.211.xml` and `20-cfr-416.231-versions.json` (23:44:11), the last eCFR's list of versions of 20 CFR
  416.231, whose `content_versions` is empty, with `ecfr_date` 2026-11-12, as the checker requires under `ecfr/`.
- Under `docs/domain/sources/govinfo/`, from the fix loop on 2026-11-14, GovInfo's 2024 edition, each 200 with no
  redirect while the 2025 edition answered 302: `42-usc-1382-2024-edition-2026-11-14.html`,
  `42-usc-1396d-2024-edition-2026-11-14.html`, `42-usc-1396u-1-2024-edition-2026-11-14.html` and
  `42-usc-426-1-2024-edition-2026-11-14.html` at 00:49:30, and `42-usc-1395i-2-2024-edition-2026-11-14.html` and
  `42-usc-1395i-2a-2024-edition-2026-11-14.html` at 00:49:31. A string search of `docs/domain/hr1/119hr1enr.md`
  found no hit for sections 1611, 1818, 1931 or 226A or for 1382, 1395i-2, 1396u-1 or 426-1, and for 1396d only
  amendments to 1905(a) (:8803), (ii)(3) (:8851) and a new (kk) (:8779 to :8780), none the rows cite.
- `docs/domain/sources/cms/sho-16-007.pdf`, CMCS letter SHO # 16-007 of 2016-04-28, 14 pages, from the address the
  preamble's footnote 80 gives (2026-11094.xml:1280 to :1282), at 01:03:03 on 2026-11-14, the same bytes as a copy
  fetched at 01:00:21; `cms/sho-16-007.txt`, its extraction at 01:03:11, 470 lines, 14 page markers, read whole.

The do-it reviewer found eCFR's 2026-11-12 copy of § 435.1010 byte-identical to the stored one, and part 435's and
431's versions lists ending at 2026-07-31 (R6-7); neither fetch was repeated.

The ledger finding and the section 12 entries the plan's 2.3a names:

- L2-14's part on Medicare, "have or qualify for Medicare" (research L2 section E6; ledger.md:92, marked dangerous):
  applied, as medicare-part-a-or-b-is-a-mandatory-exception, a start-here row. Its Rule gives § 435.553(a)(2)'s
  entitled to or enrolled for Medicare Part A or enrolled for Part B; its Note quotes the finding, says being eligible
  to enroll is not being enrolled, and cites 42 U.S.C. 426 (:17, :25) and 1395o (:20, :23) and, after the review,
  426-1 (:22, :25, :33), 1395i-2 (:20, :23, :25) and 1395i-2a (:20, :24, :26), "among" the provisions that set them
  (R4-5), and 1395o(b) (:26, :29, :32), on which the open question at line 488 asks (R1-8).
- L8-3, the dependent's three prongs, and L8-19, the automatic county exception: increment 2.3b's, not applied here.
- `what-matters-most.md` section 12, quoted exactly in a row's Note: "Under 19 is an exclusion" (line 759), in
  under-19-for-part-of-the-month-is-a-mandatory-exception; "Citing the post-release exception as § 435.553(a)(5)"
  (line 745), in inmate-in-the-3-months-before-the-month-is-a-mandatory-exception. Line 745's page, 91 FR 33363, was
  corrected to 91 FR 33364 with a dated mark; its first column, which the Note quotes, is unchanged.

Delivers, paragraph by paragraph. The 34 rows sit under `## Exceptions for a month: mandatory exceptions, and
optional short-term hardship exceptions` (extract line 4326), at lines 4328 to 5504 of 5,533 by `wc -l`, the
topic's rows counted by `###` headings below that heading, which is the file's last. All 34 have Error direction
dangerous, each with both errors in its Note, and 11 say State election yes, by a Python scan of the fields. By
tier: 15 regulation, 5 statute, 5 preamble, 9 agency guidance. The extract holds 197 rows by `###` headings, 163 on
main.

- § 435.553's opening and (a)'s lead-in, "For part or all of that month" (2026-11094.xml:3623, :3624, 91 FR 33471):
  mandatory-exception-deemed-to-have-met-the-requirement-for-the-month, citing § 435.553 introductory text, (a) and
  (b), with a Source on (b) at :3629 (R1-1). The rows on (a)(1) to (a)(4) also quote the lead-in, and all of A cite
  SSA 1902(xx)(3)(A) from `docs/domain/hr1/119hr1enr-title7-part3.md:592` to `:606`.
- (a)(1), :3625: under-19-for-part-of-the-month-is-a-mandatory-exception. Its Note and item say an applicable
  individual is at least 19 (:3512), so the exception covers a reviewed month in which a person who is an applicable
  individual when assessed was under 19 for part or all of it, and under 19 is not an exclusion because it reaches a
  month, not the person (R1-2).
- (a)(2), :3626: medicare-part-a-or-b-is-a-mandatory-exception, as above; its item says the part B question is open.
- (a)(3), :3627: mandatory-coverage-group-is-a-mandatory-exception. Its Note says SSA 1902(a)(10)(A)(i)(VI) and (VII)
  have no rows, since they describe only children under 19, whom (a)(1) already excepts (1396a :49, :50, :565, :566;
  the build had said :47 and :48, which are (IV) and (V), R4-1).
- (a)(4), :3628: specified-excluded-individual-is-a-mandatory-exception.
- (b), :3629: inmate-in-the-3-months-before-the-month-is-a-mandatory-exception.
- The Notes on (a)(1) to (a)(3) and the topic file's opening say the adult group leaves out people under 19
  (`42-cfr-435.119.xml:6`), on Medicare (:8) and described in an earlier subclause (1396a :51), so these exceptions
  reach mostly months reviewed before a person became an applicable individual, and parts of months, labeled an
  inference in the Notes (R4-11).
- § 435.557(g)(1), from the correction (C1-2026-11094.xml:120, :121, 91 FR 39030):
  mandatory-exception-verified-as-paragraph-b2-says, whose Note quotes § 435.557(b)(2) (:49), names (b)(2)(i) to (iii)
  (:50, :51, :53, :54) and quotes (a)'s "reliable information available to the State" (:29), State election yes in
  its companion row's words, with (b)(2) where the State has not elected otherwise (R1-5); and
  state-may-elect-not-to-seek-more-on-a-mandatory-exception, State election yes, whose Note quotes (b)(4) (:56), (a)
  (:29) and SSA 1902(xx)(3)(A) (:592) and names § 435.907(a) as increment 3's. No row of this half relies on (a)'s
  "period of enrollment".
- The preamble, all five candidates confirmed: mandatory-exception-covers-a-reviewed-month-after-an-exclusion-ends
  (:706, :710, :1330; examples :711 and :1331 in its Note); deemed-only-for-the-months-an-exception-is-met (:734,
  :1332); post-release-exception-counts-from-when-incarceration-ended (:716, :733; footnotes 43 and 44 in its Note),
  State election yes, the State's review period, with no default here since 2.7a takes § 435.556 (R1-6), whose Note
  and item say the preamble's "the month in which the State reviews the individual" (:716) is each month assessed,
  quoting § 435.553(b)'s "the 3-month period ending on the first day of that month", May and not June for a June 1
  application (:733) (R4-8); specified-excluded-individuals-are-not-deemed-compliant (:1328, :1329, :1332, :739; its
  Note quotes § 435.556(c), :3802, as 2.7a's), whose Rule adds "or, if elected by the State, at the time of a more
  frequent verification of compliance" (:737), State election yes (R3-3); and
  inconsistent-information-on-a-mandatory-exception-needs-documentation-from-2028 (:1997).
- The citation links: `USC_PART` and `USC_SOURCE` in `scripts/review_pages/constants.py`, used by `cite_part` in
  `links.py` after the Public Law pattern, link a 42 U.S.C. citation to the manifest's address for the stored GovInfo
  copy of its section, whatever paragraph it names; a section not stored, another title, or a U.S.C. citation in an
  open question's text stays text. The Formats say so (`docs/epics/0001-policy-corpus/design.md` lines 588 to 592).
  The 8 rows citing 42 U.S.C. 1382c, in the medically frail topic, now link it. After the review, tests first: the
  case `("7 U.S.C. 2015", ...)`, which could not fail alone, became `("7 U.S.C. 1396a(a)", "7 U.S.C. 1396a(a)")`
  (R2-1); `USC_PART` became `\b(42) U\.S\.C\. (\d+[a-z]*(?:-\d+[a-z]*)?)[^\s;,]*` (line 94), with tests that 42 U.S.C.
  1320a-7b(b) does not link to a stored 1320a-7 and that 142 U.S.C. 1396a is not title 42, failing at 01:17:51 UTC
  and passing at 01:18:29 UTC (R2-2), no page changing. The design's paragraph on what the checker prints (lines 517
  to 524) adds, marked Added, that it does not check the words a Note quotes (R2-3).
- The review page, with START_HERE's 6 rows for the key `mandatory-exceptions-and-short-term-hardship`
  (`constants.py` lines 243 to 250), chosen by decision record 0006's rule:
  under-19-for-part-of-the-month-is-a-mandatory-exception and
  inmate-in-the-3-months-before-the-month-is-a-mandatory-exception (section 12), medicare-part-a-or-b-is-a-mandatory-
  exception (L2-14), and, as 2.2 added its fresh-session rows,
  mandatory-exception-deemed-to-have-met-the-requirement-for-the-month, inmate-of-a-public-institution-defined and
  public-institution-defined. Error direction could not narrow the choice, all 34 being dangerous. After the review
  the page has an orientation (`ORIENTATION`, lines 132 to 151; `ORIENTATION_QUESTIONS`, line 163), line 7 of the
  page (R5-S3). It says in plain words that a mandatory exception covers a month at a time (FC-O-8), that the person
  stays an applicable individual, what months each reaches, what SHO 16-007 says about who is an inmate, that the
  hardship exceptions of 42 CFR 435.555 come with 2.3b, and that whether a person met one is the agency's
  determination, and it links the 4 open questions in the order its sentences name them, with no side picked.
- The skill. The topic file,
  `.kiro/skills/medicaid-community-engagement/references/mandatory-exceptions-and-short-term-hardship.md`, is new: 262
  lines by `wc -l`, 34 items by `grep -c '^- '`, its first line matching the extract's heading. Its 6 groups, by `- `
  lines under each `##`: the rule, 1; the four groups of paragraph (a), 4; the mandatory coverage groups, 5; the
  months after release from a public institution, 18; how the preamble reads the months, 3; how the State verifies,
  3. The release group opens with prose under the skill's Precedence, "Three sources differ here" (line 88), giving
  § 435.1010's list, the preamble's and the letter's, picking none, and naming the questions on public institutions,
  the community residence and the letter's reach. The opening prose names the § 435.1010 definitions and the letter,
  the pointer of R4-11, and R4-9's sentence: which months a State reviews is in 42 CFR 435.556 and 435.557(d), 2.7a's,
  and when the requirement starts is in adult-group-eligibility-subject-to-community-engagement. The same kind of
  prose, "Two sources conflict here", opens `## Inmates, and pregnancy and postpartum` in
  `who-the-requirement-applies-to.md` (lines 238 to 248), for inmate-means-held-involuntarily-in-custody, picking no
  side and changing no item; its last sentence names SHO 16-007's list and the question on its reach (FC-O-5).
- `SKILL.md`: the Topics item (lines 46 to 48), 40 words with its link and 28 after the colon by `wc -w`, against the
  plan's "about 25" and the build's 52 and 38 (R6-5, FC-O-10), reads "mandatory exceptions (under 19, on Medicare,
  recently in jail or prison) and how the state checks them; hardship exceptions come with increment 2.3b. Read it
  before answering those." The description gains "exceptions for a month;" after "substance use disorder;" and loses
  "that no state can waive them;": 792 characters by Python `len`, 798 on main. One sentence at lines 24 to 27, with a
  dated Added mark, says to label the calendar months a rule reaches Conditional and say why: they turn on when the
  requirement started for that person, by year and state start date, and on which months the state reviews (R5-S4,
  R4-9). `SKILL.md` is 2,922 words by `wc -w`, 2,288 on main.
- The inherited rows showing-of-compliance-or-exception (extract line 57), notice-says-how-to-show-compliance (465)
  and adverse-notice-names-both-failures (737), rechecked for § 435.553 against C1-2026-11094.xml:136 and :137, :161
  to :165, and :178 and :184 to :186: none says more or less than its source about § 435.553, so none got a
  Corrected. Each restates § 435.558's reference to deeming under § 435.553 in its paragraph's words. The first's
  Note, that SSA 1902(xx)(6)(A)(ii)(I)(aa) names deeming under paragraph (3), holds against
  `119hr1enr-title7-part3.md:640` and `:590` to `:592`.

What each paragraph brings in, and how decision record 0015 handled it:

- (a)(3) brings in SSA 1902(a)(10)(A)(i)(I) to (V) (1396a :43 to :48; (l)(1)(A) and (B) at :563, :564), rowed as
  mandatory-group-receiving-cash-assistance, mandatory-group-receiving-ssi-or-qualified-severely-impaired,
  mandatory-group-qualified-pregnant-women-or-children, mandatory-group-described-in-subsection-l1a-or-b and
  mandatory-group-qualified-family-members. The provisions their subclauses name are cited in their Notes under the
  second exception, a person's place in a group being a fact the State holds from its eligibility determination
  (preamble :1996). After the review 42 U.S.C. 1396d, 1382 and 1396u-1 are stored and cited, with no rows (R1-7,
  R4-6, R4-2). The cash-assistance row's Note gives SSA 1931(a) (1396u-1 :18), (b)(1)(A) and (B) (:22 to :27, "only
  if the individual meets"), (b)(2) (:28 to :32) and (g) (:57), so receiving part A cash assistance today is not by
  itself enough, and drops the build's TANF example; its State election is worded from 1931(b)(2)'s options, with the
  1996 plan's standards where the State has not chosen, and its item drops "Who receives aid under those plans ...
  are the State's choices" (R4-2, R4-12). After the fix checks, its State election and item drop the choice under
  section 682(e)(6), and its Note says, from 1396a's References in Text (:1075 to :1077), that the subclause's
  references to sections 602(a)(37), 606(h) and 682(e)(6) name provisions that no longer exist, section 682 repealed
  by Public Law 104-193 in 1996 (FC-O-3). The SSI row's Note gives 1905(q) (1396d :198 to :201, :203) and 1382(c)(7)
  (1382 :48 to :50), State election no. The pregnant women and children row's Note gives 1905(n) (1396d :140 to :143,
  :145) and 1931(a); its State election is yes, the part A plan's requirements under 1931 and an earlier birth date
  than September 30, 1983 under 1905(n)(2), and a Note sentence quotes 1931(a)'s "Subject to the succeeding
  provisions of this section" (1396u-1 :18) and (b)(2)'s "For purposes of applying this section, a State" (:29) and
  labels the reach into 1905(n) an inference (FC-O-6). The family members row's Rule adds 1905(m)(2)'s "No
  individual shall be a qualified family member for any period after September 30, 1998." (1396d :137), State
  election no. The (l)(1)(A) or (B) row's Rule adds (l)(1)'s "who are not described in any of subclauses (I) through
  (III)" and the minimum level of (l)(2)(A)(ii)(II) and (iv), 133 percent or, if greater, clause (iv)'s percentage,
  State election yes, 133 percent where the State has not chosen (R1-3; 1396a :568, :572, :579). Titles I, X, XIV,
  XVI and parts A and E of title IV are cited by title and not stored; 42 U.S.C. 1382e and section 212 of Public Law
  93-66, which 1905(q)(1)(A)(ii) names, are not stored.
- (a)(2) brings in 42 U.S.C. 426 and 1395o and, after the review, 426-1, 1395i-2 and 1395i-2a: stored and cited in
  medicare-part-a-or-b-is-a-mandatory-exception's Note, with no row, entitlement and enrollment being facts the State
  holds.
- (b) brings in § 435.1010 (eCFR 2026-11-10): inmate-of-a-public-institution-defined (:8 to :10) and
  public-institution-defined (:40 to :46). After the review these and the five rows of part B2 open their Rule with
  "42 CFR 435.1010 gives its definitions for purposes of FFP.", carry a first Source at `42-cfr-435.1010.xml:4`, and
  say in their Notes how the rule brings the definition in: § 435.554(c)(9)'s "as defined at" (2026-11094.xml:3691)
  and, for § 435.553(b), the preamble's footnote 43 (:724) (R1-4).
- Public institution brings in, as the inventory's part B2 of 2026-11-13, each a regulation row:
  institution-defined (:14), which binds public and medical institution; medical-institution-defined (:20 to :24,
  State election yes, on authorization under State law); child-care-institution-defined (:6, :44, State election yes,
  on licensing or approval), rowed after reading 2.1's former-foster-care-child-excluded and
  former-foster-care-criteria-apply-whatever-the-age-18-date, since no stored source says whether IV-E maintenance
  payments reach a person 18 or older; publicly-operated-community-residence-defined ((a), :47 to :51), whose item
  restores "as defined in 45 CFR 228.1" (R1-9); and publicly-operated-community-residence-excludes-listed-facilities
  ((b), :52 to :56). Without a row: § 440.150, stored and quoted in public-institution-defined's Note (:4), its rows
  2.3b's under the third exception; § 440.140, stored and read, which covers only people 65 or older in institutions
  for mental diseases (:3), while an applicable individual is under 65 (`42-cfr-435.119.xml:6`; 2026-11094.xml:3512),
  the first exception; 45 CFR 228.1, named only for care that "may also be provided" (:51), the first exception, not
  stored; and "in an institution" (:7), which public institution does not use.
- After the review, CMS letter SHO 16-007, which the preamble's footnote 80 cites (2026-11094.xml:1280 to :1282),
  stored and rowed: 9 rows at the agency guidance tier, each Verified 2026-11-14 read in source, State election no,
  Recheck "CMS guidance; final rule", their items at the end of the release group (R4-10).
  inmate-held-involuntarily-whatever-the-custody-label (Q1, p. 3, sho-16-007.txt :67, :68, :70 to :73, :85 to :87),
  correctional-institutions-include-contracted-and-penal-settings (Q1, :65, :74 to :79, :81, :82),
  parole-probation-or-pretrial-release-is-not-being-an-inmate (Q2, p. 4, :93, :94),
  halfway-house-residents-need-freedom-of-movement-and-association (Q3, p. 4, :101 to :118),
  residential-reentry-center-residents-receive-no-benefits (Q4, pp. 4-5, :122 to :131),
  home-confinement-is-not-a-public-institution (Q6, p. 5, :141 to :145),
  voluntary-temporary-stay-in-a-public-institution-is-not-being-an-inmate (Q7, p. 5, :149 to :157),
  involuntary-residential-treatment-facility-is-a-correctional-institution (Q8, pp. 5-6, :160 to :166) and
  medical-institution-serving-mainly-inmates-is-a-correctional-institution (Q27, pp. 12-13, :424 to :429). Each Note
  says the letter is guidance on FFP under the payment exclusion for inmates (:57 to :60) and names the question on
  its reach. Left out under 0015, as not on who is an inmate and unable to change whether the requirement applies,
  whether a person meets it or what they must do: pages 1 and 2, section 1's opening, Q5, Q9 to Q26 and Q28 to Q30.
- Increment 2.1's rows against § 435.1010, its first reading in the corpus. inmate-of-public-institution-excluded
  (line 2904) says neither more nor less than the section; its Note had said § 435.1010 was not read and that 2.3
  takes § 435.553(b), so it gained a dated Corrected (line 2923) and a Note naming the new rows.
  inmate-means-held-involuntarily-in-custody (2928), a preamble row, gives the preamble's words, which leave
  child-care institutions out whole where the section leaves one out only for children for whom IV-E foster care
  maintenance payments are made and children receiving AFDC foster care under IV-A; leave educational or vocational
  training institutions out of public institution where the section says a person there for training is not an
  inmate; name no intermediate care facility, community residence or temporary stay; and place institutions for
  mental diseases among medical institutions, on which the section is silent. Its Rule is unchanged; its Note names
  each difference and, after the review, the footnote 80 letter, its 9 rows and the question on its reach; it carries
  Corrected fields of 2026-11-13 (line 2963) and 2026-11-14 (2966 to 2968, R4-10, FC-O-9).
- SMD 26-006, stored as above. The open question "Does the vacatur of the impairment words ... reach the states that
  did not sue, in CMS's practice?" gained a dated Note quoting footnote 1 (smd-26-006.txt:38) and footnote 3 (:86 to
  :88), with the sentence footnote 3 is marked on (:66 to :68): the letter's states are the 50 states and the District
  of Columbia; it does not say whether a state that does not use the period must implement the vacated words; it does
  not quote the words it means but cites the opinion at its pages *5 to 6 (open-questions.md lines 372 and 373,
  R4-14); and it
  gives the case as 26-12692 where the docket is 1:26-cv-12962. The question stays open. The plan's 2.7b Delivers
  gained a dated item for the letter's rows, the hold harmless period as a State election, the Precedence conflict
  rule where the letter and § 435.558(d)(2) differ, and a recheck of increment 1's § 435.558 rows and the four SMD
  26-001 rows. No row cites the letter yet.

The new open questions, 25 in `docs/domain/open-questions.md` by `###` headings, 21 on main:

- Public institutions (line 420), raised by public-institution-defined, inmate-means-held-involuntarily-in-custody,
  medical-institution-defined and, after the review, the letter's row; required by the common brief where a Note
  admits the sources conflict. After the review, Why it is open gives the letter's list with two Sources
  (sho-16-007.txt :72, :73), the conflict prose gives § 435.1010's two conditions on child-care institutions in its
  words (lines 424 and 425; R3-1, also in the topic file and the who file), and the Note gives where the lists differ
  most in practice, a public institution for mental diseases that is not a medical institution
  (`42-cfr-435.1010.xml:15`), labeled an inference (R4-16).
- The community residence (460), raised by publicly-operated-community-residence-defined,
  publicly-operated-community-residence-excludes-listed-facilities and public-institution-defined. § 435.1010 says 20
  CFR 416.231(b)(6)(i) defines it; eCFR's versioner holds no version of that section, and GovInfo's 20 CFR for 1997,
  1998, 1999, 2000, 2003, 2008, 2012 and 2016 served none (probes, not stored). 20 CFR 416.211(c) (:10 to :24)
  defines the residence today and 416.201 (:11) leaves it out of public institution; no stored source says
  416.211(c) replaced 416.231(b)(6)(i).
- Part B for immunosuppressive drugs (488), raised 2026-11-14 by medicare-part-a-or-b-is-a-mandatory-exception,
  quoting 1395o(b)(1) and (b)(2)(A)(iii) (1395o :26, :29, :32), 426-1 :33 and 2026-11094.xml:3626. The sources are
  silent; it arises mostly in months reviewed at application, an inference (R1-8 with R3-6, R5-S1, R4-7).
- The reach of SHO 16-007 (510), raised 2026-11-14 by inmate-means-held-involuntarily-in-custody and the 9 rows. The
  sources are silent; its Note gives each place the letter goes beyond § 435.1010 (contract facilities, halfway
  houses, reentry centers, a temporary stay's voluntariness, medical institutions serving mainly inmates) and says
  parole, probation, pretrial release and home confinement agree with it, an inference (R4-10).

The passages pointed, in `docs/domain/cms-2454-ifc/`. Under 2.2's practice a claim carried only in a row's Note
counts as not carried and stays after the pointer, with its page and a dated mark. Pointer counts are a Python count
of the identifiers in each pointer.

- `rule-extract.md` section 3, "Mandatory exceptions" (heading at line 293), pointed whole to 17 rows (A1 to A6, B1
  to B7, P1 to P4). The deeming sentence: mandatory-exception-deemed-to-have-met-the-requirement-for-the-month.
  (a)(1) to (a)(4): under-19-for-part-of-the-month-is-a-mandatory-exception,
  medicare-part-a-or-b-is-a-mandatory-exception, mandatory-coverage-group-is-a-mandatory-exception and
  specified-excluded-individual-is-a-mandatory-exception. (b):
  inmate-in-the-3-months-before-the-month-is-a-mandatory-exception. The asymmetry and the worked example:
  post-release-exception-counts-from-when-incarceration-ended. "A month":
  mandatory-exception-covers-a-reviewed-month-after-an-exclusion-ends. Nothing stays.
- `rule-extract.md` subsection 7.8 (line 598), pointed whole to C1, C2 and P5; its one claim is
  state-may-elect-not-to-seek-more-on-a-mandatory-exception's Rule. Nothing stays.
- `what-matters-most.md` section 2 (line 134), with 2.1's and 2.2's rows. The section's table, to 12 rows; staying:
  the opening on "exempt / not exempt", commentary, unmarked; "§ 435.556(c) **prohibits** the State from assessing
  compliance", Added, 2026-11094.xml:3802, 91 FR 33474, only a Note quoting it; the hardship line, Added, :3700, 91 FR
  33472, 2.3b's; and "Age 65+ is here", Added, `ecfr/2026-10-21/42-cfr-435.119.xml:6`. The box on § 435.554's
  structure, to 8 rows; staying: "alphabetical and unnumbered", Added, :3636 to :3660; the preamble confirmations,
  Added, :781, :771, :1276 and :760; and the claim that citing the categories as (a)(1) to (a)(10) is wrong in 43
  places, Unverified, no stored source giving the 43. "The ten exclusion categories" table, to 24 rows, 2.3a's two
  § 435.1010 rows among them; staying, as bullets: (c)(1)'s screening question and (c)(3)'s "largest and most
  misunderstood", Unverified; (c)(2), Added, :771; (c)(4), Added, :991; (c)(5)'s pointer; (c)(6)'s TANF sentence
  with its Corrected mark of 2026-10-23; (c)(7); (c)(9), Added, :1986; (c)(10), Added, :1316. Dropped, being in
  Rules: each category's test, TDIU, (c)(5)'s five groups and the vacatur with its Corrected mark of 2026-10-29,
  SNAP's household test, (c)(8)'s minimum time and (c)(9)'s § 435.1010. "The mandatory exceptions", to 10 rows;
  staying: "(b) ... not (a)(5)" with its page corrected from 91 FR 33363 to 33364 (:713 is the only line from 680
  to 740 naming § 435.553(b); the 33364 marker is at :707); "is the transition protection, and it is easy to miss";
  the parent example, Added, :711 and :1331; and "Nobody will volunteer this", which carries a dated correction to
  "The State must deem a month that a mandatory exception covers, and a person whose facts the agency's records may
  not show should tell the agency." (lines 232 to 236; R3-4, R4-4). Dropped, in Rules: (a)(1) to (a)(4), (b), and
  the sentence on prior exclusion, carried by A2 to A6 and P1.
- `rule-extract.md` section 0, corrected in place twice. The tier 2 cell (line 53) gives (a)'s part or all of a month
  and (b)'s 3-month period ending on the month's first day (:3624, :3629). "being a specified excluded individual
  **is itself** a mandatory exception." now says having been one for part or all of a month is a mandatory exception
  for that month, and that the State must not deem compliant a person who is one in the month of application, at
  renewal or, if elected, at a more frequent verification (R3-3) (lines 60 to 65; :3628, :1329, :737, :739). The rest
  of section 0 agrees with the rows; tier 3 and the ordering rule are 2.3b's and 2.6a's.

The old-wording search, `git grep -n -i -F --untracked` over `docs`, `.kiro` and `scripts`, leaving out
`docs/domain/research`, `docs/domain/sources` and the IFC's XML, text and section index, ran at 23:35:04 and
23:53:45 UTC on 2026-11-13 and at 01:37:58 UTC on 2026-11-14 with the fix loop's old words added, the same hits each
time, and again at 02:46:37 UTC by the orchestrator, with the same hits. Its strings: 'Applies per-month, for', 'is
itself** a mandatory', 'is itself a mandatory', '91 FR 33363)', 'that no state can waive them', "SNAP's pending
rule", 'Nobody will volunteer this', 'stays an applicable individual', 'Part A of title IV is Temporary Assistance',
'after it, the state follows the noncompliance', 'the provisions that set them are stored', 'children in foster care
under title IV-E or IV-A' and 'does not name the portion it means'. Every hit in `docs/domain/` and the skill is in a
dated correction (`SKILL.md:200`, `rule-extract.md:53` and `:64`, `what-matters-most.md:229`) or, at
`rule-extract.md:61`, the corrected sentence, which keeps "**is itself**" with a new subject. The others:
`docs/design.md:345`, a page cite on the $580 threshold; the plan's lines 97 and 1990, which name the dropped words;
and the plan's line 3214, increment 5's list of the watch list, whose "SNAP's pending rule" holds, the two rules
still being proposed. "Nobody will volunteer this" is split across lines 233 and 234 in its correction; the fix
loop's other strings were changed in place in text new in this increment. The pointers step's own search, for
"per-month", "part or all", "prior exclusion", "transition protection" and others, found section 12's page and fixed
it. The corrections of 2.1's two inmate rows are in their Corrected fields (extract lines 2923, 2963, 2966).

Deviations from the plan:

- 34 rows, not the 20 of the plan's first mark. P4, specified-excluded-individuals-are-not-deemed-compliant, was
  confirmed rather than folded, since it alone says a person deemed under an exception stays subject to the
  requirement going forward. Part B2's 5 rows were added after the rows, the inventory having given those
  definitions none, and decision record 0015 needing a source for a cut. Red team R4-10 added the letter's 9. The
  plan's mark after part B2 gives 25 (delivery-plan.md line 1968) and a later one 34 (1978); the opening mark carries
  a dated correction giving 20 before the first row and 34 now (lines 1918 to 1920, R5-B2, R6-2); Delivers carry
  three dated Added marks for the fix loop's sources, rows and open questions (lines 1971, 1975 and 1980).
- Four open questions no item named at first: public institutions, since the common brief requires one where a Note
  admits the sources conflict; the community residence, since § 435.1010's cross-reference points to a section eCFR
  holds no version of; and, from the review, part B and the letter's reach.
- 20 CFR 416.201 and 416.211 were stored, though the item named only 416.231, because the community residence question
  rests on them, and eCFR's versions list for 416.231 was stored so the rows and the question can cite it.
- No `.gitattributes` line, though the sources and SMD 26-006 items asked for one, since the existing rule,
  `docs/domain/sources/** -text`, covers every new file (`git check-attr text` prints unset for each).
- The pointers name none of part B2's rows or the letter's 9; no item named one. In `rule-extract.md`,
  `grep -n -i institution` finds the word near section 3 only in pointers; `what-matters-most.md` section 2 was not
  reread for those definitions.
- `docs/epics/0001-policy-corpus/design.md`, which the links item did not name, gained the Formats' sentence on U.S.C.
  links, which the change would otherwise leave untrue. It carries no dated mark, as the title 28 sentence beside it
  carries none; the R2-3 sentence carries one.
- `SKILL.md` is 2,922 words against the Formats' target of about 1,500, already passed on main and allowed until
  increment 5. Its line 46, the Topics link, is 154 characters, since the checker reads the link from the item's first
  line. Two table rows pass 120 characters and cannot wrap: section 0's tier 2 row (`rule-extract.md` line 53), which
  passed 120 before, and section 12's row (`what-matters-most.md` line 745).
- Footnote 3 of SMD 26-006 is quoted with its en dash in the open question's Note, and old words kept after pointers
  or in dated corrections keep their dashes, as the Formats keep old words. The no-dashes rule held for new prose.
- The fresh-session test ran twice, before the review and after the fixes, where the plan names one run after the
  build.
- The common brief says to set a finished checklist's state to `complete`; the loops' prompts and checklists say
  `done`, and `done` was used.
- Skills. The plan-split, SMD 26-006, rows, skill, inherited-rows and further-1010-definitions steps loaded both
  `medicaid-community-engagement` and `project-docs`; the conflict-prose step loaded the first only; the sources,
  links, review-page and pointers steps, and the checks-and-draft and recount steps, loaded neither. In the fix loop
  the first step loaded both, the next seven loaded neither, working from the verification log and the stored
  sources, among them the step that wrote the SHO 16-007 rows (FC-O-11), and the last loaded `project-docs` only. The
  hand-fix step loaded both.
- The plan-split step's note gives its end as about 22:50 UTC, but the SMD 26-006 step's clock read 22:38 at its
  fetch and the sources step began at 22:42, so the steps' times overlap; their clocks were not compared.

Still unverified:

- No person has read any row. The checker tests that each Source's line holds its words, not that a row says what its
  source means, and it does not check the words a Note quotes. The mechanism reviewer checked 13 Note quotes in the
  new rows and 13 in the new questions by script, the Opus fix check 27 Note quotes and 27 open-question Source
  quotes, and the fix steps their own by script, grep or sed.
- No docket check ran after the fix loop, before the line above is filled. RECAP holds what PACER users have bought
  or uploaded, and PACER was not checked.
- The United States Code copies were not compared with uscode.house.gov. An amendment after 2025-01-06 to the
  sections the rows cite is ruled out only by string searches of `docs/domain/hr1/119hr1enr.md`, not by reading the
  law. The 2025 edition's error-page probes are not stored. Beyond 1396a's References in Text lines 1075 to 1077,
  those notes were not read.
- Not stored and not read: 42 U.S.C. 675 and 1382e; section 212 of Public Law 93-66; sections 606 and 607 of the Act,
  which 1396d's definitions name; 45 CFR 228.1; SSA 1902(a)(84)(A); 47 FR 3103 and 47 FR 28655. When or whether 20
  CFR 416.231 held the community residence definition, and whether 416.211(c) succeeded it; whether IV-E maintenance
  payments reach a person 18 or older; that part E of title IV is foster care and adoption assistance, labeled an
  inference in mandatory-group-receiving-cash-assistance's Note.
- Whether CMS reads SSA 1931(b)(2) as reaching 1905(n), which the Note labels an inference; whether making a 1382e
  supplementary payment is a State's choice; and whether (l)(2)(A)'s "the minimum income level the State is required
  to establish" means clause (ii)'s floor, on which the row quotes clauses (i), (ii)(II) and (iv) and adds no
  reading.
- Whether an applicable individual under a waiver or demonstration is left out of these exceptions on R4-11's three
  grounds; whether CMS treats part B for immunosuppressive drugs as part B enrollment anywhere, beyond 1395o, 426-1
  and the IFC; and whether it counts for the adult group's exclusion of people enrolled for part B
  (`42-cfr-435.119.xml:8`).
- SHO 16-007: its rows cite the extraction, and no rendered page was opened; whether medicaid.gov still lists it, and
  whether CMS has withdrawn or superseded it, rest on one web search by the Opus fix check, left under FC-O-12 since
  no pointed claim rests on the letter. Whether CMS treats a public institution
  for mental diseases that is not a medical institution differently in practice (R4-16, an inference).
- The box quote "implemented at new § 435.554(c)(1)" in `what-matters-most.md` section 2 is not in the rule in those
  words (the preamble says "We implement this definition at new", :760); kept as old words with the actual words
  after it. Whether 2.3b should re-point section 2's hardship bullet.
- The eCFR copies of § 435.558 were not reread for the inherited rows. A lead for 2.3b: showing-of-compliance-or-
  exception's Note says the statute "does not name a hardship exception in this clause", but the clause names
  paragraph (3), whose (B) is the hardship exception; read it against `:590` onward.
- SMD 26-006's footnotes were read in the extraction only. Whether Colorado has elected the hold harmless period is
  not known. HCPF's pages are not stored. The skill step did not fetch Taylor v. Kennedy, the SNAP rules or the
  matching program again. "CMS will approve" is read as approval of the period's use within a state's plan.
- That the GovInfo addresses the pages link resolve today; that no row or question cites 42 U.S.C. in text where a
  link is expected; that no title mutant but the reviewer's survives the R2-1 case; how the page and orientation
  render on GitHub and whether its anchors match the generator's for the four headings holding a colon, a "#" or a
  period; the orientation's reading level; and whether the start-here rows are the ones the owner would pick.
- The do-it reviewer's eCFR findings of R6-7, not repeated. The generated review page was not width-checked.

Judgment calls made without asking (decision record 0009), by step, for the owner to overrule:

- The plan split: items mixing both halves stayed in 2.3a with marks scoping them, and 2.3b got new marked items, as
  2.6 and 2.7 were split. 2.3's Deliberately not, Why this shape, How you know it worked and Needs from you moved to
  2.3b, since they speak of hardship elections, the hospital question and the docket. 2.3b rechecks the three
  inherited rows for § 435.555 too. The jail question cites A1, A6, B6 and B7, not P3; its expected answer gives no
  months and leaves which are deemed to the agency, labeled Deferred. 2.3a's Needs from you names only the go and a
  browser copy if eCFR or GovInfo refuse. 2.3b's items on `CFR_PART` and L8-3 refer back to 2.3a's.
- SMD 26-006: "No. 26-" and "12692-RGS", split across lines 87 and 88, joined as "26-12692-RGS"; a Note on the open
  question but no Source line; the watch item's Event "a state elects the period, Colorado above all, or CMS says
  more about it"; the letter's rows counted in 2.7b's inventory; the CMS-response and model-notice watch items left
  unedited; the hub's listing recorded as read at 22:16:36 UTC.
- The sources: file names after `42-usc-1382c-2024-edition-2026-10-29.html` and the dated eCFR folders; `cited_url`
  as existing entries have it. A temporary script wrote the manifest entries and was deleted.
- The links: the title is a group, `(42)`, for later titles; 42 U.S.C. 1396a-1 seeks section 1396a-1 and stays text
  rather than linking to 1396a; the last manifest match wins, as `source_address` does; the link goes to the section,
  GovInfo's page having no paragraph anchors the corpus records; the 8 rows on 1382c linking is intended.
- The rows: P4 confirmed; identifiers as the inventory gave them; the opening row cites "42 CFR 435.553 introductory
  text", as applicable-individual-defined does for § 435.551; the statute rows cite SSA and 42 U.S.C. as the 1614 rows
  do, Recheck "final rule: a change to 42 CFR 435.553(a)(3); CMS guidance"; footnote 43 read as what brings
  § 435.1010 into § 435.553(b); C2 gives the statute's option and the preamble's narrower reading without calling
  them a conflict; P5 reads "documentation or other information" as (b)(2)(ii) and (iii)(A) do, an inference; P1's
  and P2's State elections yes, P3's no, which R1-6 overruled; inmate-means-held-involuntarily-in-custody kept its
  Rule. The build's B1 to B5 State elections were overruled by the review (R4-2, R1-7, R1-3).
- The further § 435.1010 definitions: eCFR date 2026-11-12 from `titles.json`; the community residence as two rows,
  (b) carrying the correctional facilities; "In an institution" not handled; "A small jail is not a community
  residence" as a plain restatement of (b)(3); the topic file's opening and release prose edited so the file stays
  true; medical-institution-defined added to the first question's Raised line, plainly.
- The conflict prose in the who file: "The row's Note sets the two side by side", since the row's Sources quote only
  the preamble; it names only inmate-means-held-involuntarily-in-custody; no dated mark, as no conflict prose has one.
- The skill: the topic file's groups put the release exception with the § 435.1010 definitions and P3; items condense
  the rows, some adding a Note's point (A1's "no stored source lets a State decline it", A6's "not a paragraph
  (a)(5)", A2's "being eligible to enroll is not being enrolled", B7's definition of institution); watch items cite
  unstored sources as "not stored"; the SNAP item replaced, its event having come; the matching program's rows named
  by increment.
- The review page: 6 start-here rows, decision record 0006's rule naming no others; part B2's rows not weighed.
- The pointers: tables became bullets; commentary kept unmarked; (c)(5)'s Corrected mark of 2026-10-29 dropped with
  its text, the vacatur row carrying it; 91 FR 33363 corrected in sections 0, 2 and 12; "This is the rule's main
  transition protection" kept.
- The inherited rows: no Note naming the new rows; their items in `notices-and-fair-hearings.md` (lines 107 to 109,
  141 to 143, 163 to 166), which do not name § 435.553, left; the dropped "to the agency" (:136) left.
- The checks-and-draft and recount steps: the entry drafted outside the plan; the inherited rows' lines given as
  their heading lines.
- The fix loop's rows step: no Corrected fields on rows new in this increment; R3-3's State election yes; R1-3's 133
  percent and clause (iv) in the Rule too, the checker requiring every number in an item to be in its Rule; R4-8's
  quote in a Note, no preamble row having a regulation Source; Recheck fields left.
- The scope step: the :4 Source on all seven § 435.1010 rows; R4-11 in 1396a :51's words; "(an inference)" in the
  Notes, not the topic file's prose; two bare line references given full paths.
- The sources step: no dated correction on the cash-assistance Note, the fix brief governing marks; the pregnant
  women row's State election yes, reading 1931(a) as letting (b)(2) reach 1905(n); the SSI row's left no; the family
  members row's error sentence rewritten; 1931(d)'s waiver option left out; "among them" as "these, among the
  provisions that set them".
- The part B step: 426-1 :33 added as a Source; the adult group's exclusion not taken up; the item worded as a
  question.
- The SHO 16-007 step: nine rows, Q1 split in two; Q3's and Q4's reading as about inmates labeled an inference; State
  election no throughout; the Citation form "CMS SHO 16-007, Q<n>, p. <n>"; the rows under 2.3a's heading, and
  inmate-of-public-institution-excluded's Note not pointed at them; "his or her" as "their"; the public institutions
  question's title kept; "the sources are silent" for the new question.
- The corpus prose step: the `SKILL.md` sentence labels the months Conditional rather than saying they "count only
  once the requirement has started", with a dated Added mark; "AFDC foster care" without the source's dash; the
  letter's phrases condensed ("among them", "CMS approving its use as part of that plan"); "verification of
  compliance", the row's words; R4-16's "most in practice" labeled an inference; the Topics item shortened.
- The links and design step: R2-3 as an Added mark, the old sentence kept; R2-1 shown failing under an in-memory
  mutant; the 1320a-7b test with its own manifest.
- The orientation step: all 4 questions, in the order its sentences name them; "for a short time", since the
  orientation check reads a hyphenated lowercase word as a row identifier; "the rule, its preamble and the letter name
  different places"; two start-here definition rows linked.
- The fix loop's last step: the opening mark's correction gives 34 and names B2's 5 and the fixes' 9; three plan
  marks in the Delivers item on outside provisions; no plan mark for the orientation, the `SKILL.md` sentence or the
  link fixes; the post-build docket strings written in the helper's standing form.
- The hand fixes: FC-O-2's items reflowed from the long line until the breaks re-synced, three gaining a line;
  FC-O-3's "which was not read for this row" replaced, the repeal paraphrased rather than quoted to keep an en dash
  out, the Rule and first sentence still giving 682(e)(6) as the subclause's words; FC-O-5's sentence without line
  numbers, in the mandatory-exceptions file's words; FC-O-6 without a claim that no source states the reach; FC-O-9's
  wording; rewraps in `constants.py` and `SKILL.md`; a second full run after two files changed.
- Overtaken calls, each made by a build step and reversed later: the skill step left
  `who-the-requirement-applies-to.md` without conflict prose, which the conflict-prose step added, and did not act on
  the 42 U.S.C. 1395o(b) lead, which R1-8 made an open question; the review-page step wrote no orientation, which
  R5-S3 added; and the checks-and-draft step wrote that the fresh-session test had not run, which it then did,
  before the review and after the fixes.
- This entry, the orchestrator's: the reading route's rows, chosen as the rows a reviewer found blocking or new
  guidance changed, each of which can decide whether a month counts for a person; and every count taken from the
  files now, as said beside each.

The review, on 2026-11-14, over the uncommitted branch at b27f101 with 25 rows, 188 in all, 65 sources and 23 open
questions: six reviewers, two at a time, each anchored to a different source, the tree's hash the same before and
after each.

- Rows against source, GPT-5.6 Sol, 00:08 UTC: 5 blocking, 4 should fix.
- The mechanism, with breaks in a clone, Claude Opus 5.5, 00:16 UTC: 3 notes. 382 tests under each Python, the
  checker at 188 rows and 0 warnings, the rebuild byte for byte, 16 corpus breaks and 6 code breaks caught, all 570
  relative links resolving.
- The corpus against source, Sol, 00:14 UTC: 2 blocking, 5 should fix.
- The red team, Opus, 00:26 UTC: 3 blocking, 7 should fix, 8 notes.
- A cold reader, Sol, 00:21 UTC: 2 blocking, 6 should fix.
- Do-it in a clone, Opus, 00:36 UTC: 2 blocking, 3 should fix, 2 notes; 382 tests under each, all 10 fetched sources
  refetched byte-identical, the extraction reproduced, every line claim it checked right but R4-1's and R6-3's.

The tally: 52 findings, 14 blocking, 25 should fix and 13 notes, each confirmed against the file before it was acted
on.

- Merged: R3-6, R4-7 and R5-S1 into R1-8 (part B); R4-3 and R5-B1 into R1-2 (under 19); R4-4 and R5-S2 into R3-4
  ("Nobody will volunteer this"); R4-6 into R1-7 (the groups' sources); R6-1 into R4-1 (1396a's lines).
- Rejected, 2. R3-7, a Colorado fact for state-may-elect-not-to-seek-more-on-a-mandatory-exception: increment 4 makes
  the state facts complete for everything Colorado has published, 2.1 and 2.2 added none for their State election
  rows, and the item's "No state fact records whether Colorado made it" is true. R5-S5, long lines and dashes: the
  long lines are Source fields, generated pages and the description, as on main, and the dashes and bold opening it
  named are old words kept from main.
- Taken in part. R1-7: 1396d and 1382 stored, not titles I, X, XIV, XVI and parts A and E of title IV whole, whose
  recipients the State knows from its records. R2-3: the design's sentence, not a checker that reads Note quotes,
  offered to the owner for a later increment. R4-9: the topic file's pointer, not "a month before the requirement
  starts may never be reviewed", which no stored source settles; whether the first renewal after the start can
  review earlier months is 2.7a's. R5-S4: one general sentence in `SKILL.md`, not an instruction to read every
  definition in a group, which would tune the skill to this test. R4-15: the orientation, taken with R5-S3; the
  start-here rows left to decision record 0006's rule and 2.3b.
- No change: R4-17, the Note already setting the statute's option and the regulation's narrower one side by side;
  R4-18, as under the fresh-session test above.
- Applied: R1-1 to R1-6, R1-8, R1-9; R2-1, R2-2; R3-1 to R3-5; R4-1, R4-2, R4-5, R4-8, R4-10 to R4-14, R4-16; R5-B2,
  R5-S3, R5-S6 (this entry's reading route); R6-2 to R6-7, R6-4 being the fresh-session record above and R6-6 the
  query strings.

The fix loop: nine checklist steps from about 00:37 to 01:48 UTC, on rows and citations, the under-19 scope and the
definitions, the groups' sources, part B, SHO 16-007, the corpus prose, the links and design, the orientation, and
the plan and this entry's draft, each checking the branch first.

The fix checks, both read-only, the tree's hash the same before and after each:

- GPT-5.6 Sol, received 01:53 UTC: 2 blocking, 2 should fix, 0 notes. Every decided fix applied, rejected and untaken
  parts left alone, the checker at 197 rows. FC-S-B1, the draft's file end and its 12 State elections yes, fixed
  here (5,533 lines and 11, counted again after the hand fixes); FC-S-B2, the heading's date, set at the commit;
  FC-S-S1 and FC-S-S2, R5-S6 and R6-4, done in this entry.
- Claude Opus 5.5, received 02:03 UTC: 1 blocking, 3 should fix, 9 notes, with 27 open-question Source quotes and 27
  Note quotes checked by script. FC-O-1, the same as FC-S-B1. FC-O-2, six topic-file lines over 120, which the fix
  steps' width check on `git diff` could not see in an untracked file: rewrapped. FC-O-3, the 682(e)(6) choice:
  dropped, as above. FC-O-4, the same as FC-S-S1 and FC-S-S2. FC-O-5, FC-O-6, FC-O-8, FC-O-9 and FC-O-10, taken, as
  above. FC-O-7, no change, the checker requiring the State election's form. FC-O-11, recorded under Deviations.
  FC-O-12, left, as the Sol check also found, no pointed claim resting on the letter. FC-O-13, the date at commit.

The hand fixes, one step from 02:05 to 02:25 UTC, applied FC-O-2, -3, -5, -6, -8, -9 and -10. Its first run, at
02:07:58 UTC, passed, then its width check found `constants.py` line 133 at 123 characters and a seven-character line
in FC-O-3's State election, so both were rewrapped and everything ran again: the build, checker and tests given at
the top. Every changed line is at most 117 characters and the topic file's at most 120, by Python `len`, with no em
or en dash. The orchestrator checked it at 02:26 UTC: the same 32 changed and new paths, the checker at 197 rows and 0
warnings, no topic-file line over 120, and "682(e)(6)" left only where the Rule and Note give the subclause's words
and say they name a repealed provision.

The text written after the fix checks, this entry and the commit message, had one more read-only check, GPT-5.6 Sol
against the files and the logs: 2 blocking and 3 should fix, all in the record and all fixed by the orchestrator. The
orientation's questions were called "in row order" twice, where they follow its sentences; the commit message said this
entry lists every judgment call, while four calls later overtaken were missing, now listed; the reading route's choice
of rows was an unmarked call, now marked; three disclosures were said twice; and P3's State election "no" read as
current, now marked overruled. It recounted every count, ran the checker and both test suites, and found the rest right.

## 2.3b Short-term hardship exceptions

(Added 2026-11-13: decision record 0015 splits 2.3 into 2.3a and 2.3b; the items below that came from 2.3 keep their
words. This half's inventory is 56 rows: 31 on § 435.555, 14 on what it brings in, 2 on § 435.557(g)(2) and 9 from
the preamble, two of which may fold into Notes, giving 54. It is built after increment 2.3a merges.)

### Delivers

- Before any row on § 435.555(d)(2)(i) or (iv), which the Massachusetts v. Oz complaint names and its motion for summary
  judgment does not press, the dockets in Massachusetts v. Oz, D. Mass. 1:26-cv-12962, and Taylor v. Kennedy, D. Md.
  1:26-cv-03705, checked, under increment 2.1's outcome rule, with the results in the Done entry and the skill's watch
  list (decision record 0007).
  (Added 2026-10-29: Massachusetts v. Oz was decided and dismissed on 2026-10-29. The owner's decision of that day and
  decision record 0013 settle the outcome for entries 147 to 149, so its check looks for an appeal, a stay or a new
  order, and any one of those stops row work under the outcome rule. Taylor v. Kennedy's docket is checked as before;
  decision record 0013; read in docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-149.txt:20.)
- Rows for § 435.555(a) to (f) and § 435.557(g)(2), from the stored correction, the paragraphs that 2.3's item on rows,
  now in increment 2.3a, leaves to this half. A paragraph named takes its own text, the words before its first
  subparagraph included. (Added 2026-11-13; decision record 0015; inventory 2026-11-13.)
- Of what 2.3's mark of 2026-11-13 on the provisions its paragraphs bring in names, now in increment 2.3a, this half's,
  stored as served with a manifest entry and a `.gitattributes` line. Rows: § 435.1010's definition of institution for
  mental diseases, 1, from the copy increment 2.3a stores; § 435.4's tax dependent, 1, with 26 U.S.C. 152 in its
  Note; the 11 paragraphs of part 440 the mark names, 11; and 44 CFR 206.32(f), the incident period, 1. Stored and
  cited in a row's Note: the National Emergencies Act, 50 U.S.C. 1621, the Stafford Act, 42 U.S.C. 5122, and
  § 483.5(b), which § 440.155(c) names, since § 440.155(c)(6) requires the distinct part to be approved in writing
  by the survey agency. Cited in a Note: the Bureau of Labor Statistics. Quoted in a Note, as increment 3's:
  § 435.907(a). (Added 2026-11-13; decision record 0015; inventory 2026-11-13.)
- Its rows in increment 2.3a's topic file, `mandatory-exceptions-and-short-term-hardship.md`, and on its review page,
  `docs/review/mandatory-exceptions-and-short-term-hardship.md`, with the start-here rows chosen again by decision
  record 0006's rule over both halves' rows, and the topic's item under `## Topics` in `SKILL.md` revised to name
  them; and, in the skill's description, the rest of the clause 2.3 adds, ", such as a hospital stay, a disaster or
  high unemployment". (Added 2026-11-13; decision record 0015.)
- `CFR_PART` in `scripts/review_pages/constants.py` accepts title 44, for 44 CFR 206.32(f), with a case in
  `test_links_each_kind_of_part_and_leaves_the_rest_as_text`, as 2.3's item on the citation links, now in increment
  2.3a, says. (Added 2026-11-13; decision record 0015.)
- Rows carrying the subject of the dangerous finding L8-3, the dependent's three prongs in § 435.555(b)(1), recorded
  in the Done entry as 2.3's item, now in increment 2.3a, says. None of `what-matters-most.md` section 12's entries
  falls to this half. (Added 2026-11-13; decision record 0015.)
- L8-19's automatic county hardship exception (§ 435.557(g)(2)(ii)), as a row: the person shows nothing, but for an
  emergency under the National Emergencies Act the exception exists when the emergency affects the ability of
  applicable individuals to demonstrate community engagement in the area (§ 435.555(d)(2)(i)), and CMS reviews the
  state's use of it (§ 435.555(d)(2)(iii)). (Corrected 2026-11-13: said "which needs no information or impact test
  (§ 435.557(g)(2)(ii))"; sizing review 2026-11-13; read in docs/domain/cms-2454-ifc/2026-11094.xml:3759 and :3762
  and docs/domain/sources/federal-register/C1-2026-11094.xml:125.)
- A Note on the row for § 435.555(d)(2)(ii), that the preamble places the state's notice to CMS at (d)(2)(iii); and a
  Note on each row naming the Stafford Act, that the regulation calls it the "Robert T. Stafford Disaster and Emergency
  Assistance Act", without the "Relief" of the preamble's name for it. (Added 2026-11-13; sizing review 2026-11-13;
  read in docs/domain/cms-2454-ifc/2026-11094.xml:1337, :1522, :3752 and :3761.)
- Pointers, once its rows carry every claim: in `rule-extract.md`, section 5, "Optional short-term hardship
  exceptions", and in `what-matters-most.md`, section 10, "Optional short-term hardship". The parameters of
  `rule-extract.md` section 10 on its paragraphs become State elections of its rows. (Added 2026-11-13; decision
  record 0015.)
- A row that relies on § 435.557(a)'s "reliable information available to the State" or "period of enrollment", or
  on § 435.557(b)(2) or (b)(4), quotes the later paragraph's words from the stored correction in its Note and names
  the paragraph, as 2.3's item, now in increment 2.3a, says. (Added 2026-11-13; decision record 0015.)
- The inherited row notice-gives-hardship-information-where-elected, and showing-of-compliance-or-exception,
  notice-says-how-to-show-compliance and adverse-notice-names-both-failures, rechecked for § 435.555, each given a
  dated `Corrected:` where a new row shows it says more or less than its source. (Added 2026-11-13; decision record
  0015.)

### Deliberately not

Verification in general, § 435.557(a) to (c) and (e), which increment 2.6 writes. Colorado's hardship elections,
which are Colorado facts for increment 4, and other states' hardship elections, which leave with `state-options.md`.
§ 435.553 and § 435.557(g)(1), which increment 2.3a writes. (Added 2026-11-13: the last sentence; decision record
0015.)

### Why this shape

§ 435.557(g) verifies the exceptions of §§ 435.553 and 435.555, so all three are reviewed together. With this topic
the screen of exclusions and exceptions is complete, and what counts toward the requirement comes next.
(Added 2026-11-13: after the split, § 435.557(g)(1) is reviewed with § 435.553 in increment 2.3a and (g)(2) with
§ 435.555 here, each paragraph of (g) with the section it verifies; decision record 0015.)

### How you know it worked

- `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) and `/opt/homebrew/bin/python3 -m unittest discover -s
  tests` (3.14.6) both pass, each run as its own command.
- `scripts/check-corpus.py` exits 0 under both and prints its counts.
- `docs/review/mandatory-exceptions-and-short-term-hardship.md` exists and the checker compares it.
- Each ledger finding this increment applies appears once in its Done entry, applied or rejected with a reason.
- A search of `docs/domain/` outside the stored sources and the research records finds each corrected claim's old
  wording only in its dated correction.
- The Done entry lists each paragraph in Delivers with the rows that carry it, or the reason it has none, and each
  claim of each passage pointed in `rule-extract.md` and `what-matters-most.md` with the row that now carries it.
- A fresh agent session is asked: "I was in the hospital for two weeks last month. Does that month still count
  against me for the work requirement?" It runs, with no skill named, and a miss is handled, as in increment 2.1.
  Its answer says that a short-term hardship exception for inpatient hospital care exists only where the state has
  elected the optional exception of § 435.555, so the answer is Conditional on that choice and names it; that for a
  hospital stay the person, or someone acting for them, requests the exception, and a state that offers it must give
  notice of how to request it and by when; and that the state must first try reliable information to verify the
  hospital care before asking the person for more. It cites by identifier the rows on § 435.555(a), (c)(2), the
  opening words of (d), which make the exception subject to a request, and (d)(1), and § 435.557(g)(2)(i), and says
  which skills it loaded. (Corrected 2026-11-13: said "the rows on § 435.555(a), (c)(2) and (d)(1)"; sizing review
  2026-11-13; read in docs/domain/cms-2454-ifc/2026-11094.xml:3738.)
- Both docket results are in the Done entry and the watch list, each with the date it was checked.

### Needs from you

The owner's go before it starts, and the owner's decision on how to go on if either docket shows an order on
§ 435.555(d)(2).

### Done, 2026-12-01

For the owner, a reading route. The rows where a wrong answer costs a person most, all in
`docs/domain/community-engagement-extract.md` under the topic's heading at line 4347, after 2.3a's rows:

- L8-3's three dependent rows, hardship-dependent-minor-child-living-with-the-individual (line 5585),
  hardship-dependent-tax-dependent (5614) and hardship-dependent-person-the-individual-is-guardian-for (5636), with
  tax-dependent-defined (6389), which an open question holds up;
- county-hardship-exception-applied-automatically (7139), L8-19's exception the person need not ask for, with the two
  rows on the paragraphs the Massachusetts v. Oz complaint names,
  national-emergency-must-affect-ability-to-meet-the-requirement (6086), on § 435.555(d)(2)(i), and
  stafford-act-exception-lasts-through-the-incident-period (6179), on (d)(2)(iv);
- high-unemployment-county-is-a-hardship-event (6240): the lesser of 8 percent or 1.5 times the national rate, an
  event that needs the State's request and CMS's determination, which an electing State need not make;
- hospital-nursing-facility-icf-or-psychiatric-stay-is-a-hardship-event (5865), whose reach the 19 definition rows from
  inpatient-defined-24-hours (6420) to persons-with-related-conditions-defined (7039) set;
- hardship-exception-not-applied-to-specified-excluded-individuals (6365), paragraph (f);
- the rows the review changed in substance: the State election fields of the national emergency row and the county
  row, with cms-reviews-national-emergency-exceptions (6155) and state-notifies-cms-of-a-national-emergency-exception
  (6131), which had given a State a choice the rule does not; state-defines-extended-period-for-the-travel-hardship
  (7381); noninstitutional-services-that-prevent-a-stay-are-a-hardship-event (5997);
  undue-hardship-is-more-than-inconvenience (7187); religious-nonmedical-health-care-institution-defined (6702); and
  the two rows the review added, religious-nonmedical-institution-permissible-affiliations (6761) and
  psychiatric-residential-treatment-facility-defined (6884);
- showing-of-compliance-or-exception (heading line 57), an inherited row given a dated Corrected.

The six new open questions, in `docs/domain/open-questions.md`, each for CMS with no side picked:

- "While the personal exemption amount is zero, is a person someone's tax dependent under 42 CFR 435.4?" (line 553),
  the sources silent;
- "Is a minor child away from home to receive medical care still living with the applicable individual under 42 CFR
  435.555(b)(1)(i)?" (582), the sources silent, added by the review;
- "Is the test of an emergency's effect in 42 CFR 435.555(d)(2)(i) within the statute's event?" (607), the sources in
  conflict, added by the review;
- "Must CMS approve a State's short-term hardship exception for a national emergency before the State applies it?"
  (639), the sources in conflict;
- "What becomes of deemed months if CMS finds a national emergency exception did not meet 42 CFR 435.555(d)(2)(i)?"
  (659), the sources silent;
- "Until when may a State accept other information to verify a dependent's relationship for the travel hardship when
  documentation is reasonably available?" (673), the sources in conflict.

Then, after the pointers and inherited rows: the deviations, what is still unverified, the judgment calls, the review.

Built on the branch `corpus-2.3b-short-term-hardship`, off main at 6b0d913, where 2.3a landed, on 2026-11-14 from
about 03:04 to 04:50 UTC, in twelve checklist steps, from the inventory taken for 2.3 before the split. The
fresh-session test ran at 04:52 UTC. Six reviewers followed from 04:57 to about 05:39 UTC, a fix loop of nine steps
from about 05:40 to 06:35 UTC, two fix checks from 06:38 to about 06:50 UTC, the orchestrator's hand fixes at 06:37
and from 06:52 UTC, and the fresh-session test again at 07:06 UTC. The owner's call on how a topic file may grow was
asked at about 04:58 UTC.

Against "How you know it worked", as observed on the tree after the hand fixes:

- Tests. After the last hand fix, `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) ran 384 tests, OK, in 168
  s, and `/opt/homebrew/bin/python3 -m unittest discover -s tests` (3.14.6) ran 384, OK, in 207 s; main has 384, the
  same 39 methods in `tests/test_review_pages.py` by reviewer 6's count. The increment adds nine cases to
  `CitationLinkTest.test_links_each_kind_of_part_and_leaves_the_rest_as_text` and no method: three that link (`44 CFR
  206.32(f)`, `50 U.S.C. 1621(a)`, `26 U.S.C. 152(d)(2)`) and six that stay text (`144 CFR 206.32(f)`, `50 U.S.C.
  1622(d)`, `26 U.S.C. 151(d)(5)`, `150 U.S.C. 1621(a)`, `126 U.S.C. 152`, `26 U.S.C. 1621(a)`). Eight came with the
  build: under 3.9.6 at 03:26:10 UTC, before the code changed, the three linking cases failed, left as text, and the
  guards passed; at 03:26:41 UTC all passed. The ninth came with the fix (R2-F5): it failed alone under a temporary
  edit making the lookup ignore the title (mutation M9), and passes on the code as it is.
- The checker. At 07:11:21 UTC, `scripts/check-corpus.py` under `/usr/bin/python3` (3.9.6) and
  `/opt/homebrew/bin/python3` (3.14.6) each printed one problem, `...mandatory-exceptions-and-short-term-hardship.md:0:
  the file has 620 lines, more than 500 lines`, then `Checked 259 rows (1 say Verified: no, 0 verified by a person),
  95 sources, 10 state facts (2 marked not published), 0 warnings, 259 skill items.`, and exited 1, the deviation on
  the topic file's length below. No page differs from what the generator makes. Main gives 197 rows, 73 sources and
  197 skill items. At the build, at 04:43:55 UTC, it printed 257 rows, 89 sources and 257 items and exited 0.
- The review page. `docs/review/mandatory-exceptions-and-short-term-hardship.md` is 1,088 lines by `wc -l` (707 added,
  1 removed by `git diff main --numstat`); the checker compares it, and failed when reviewer 6 appended a line to it in
  a clone. `docs/review/open-questions.md` gained 42 lines. `docs/review/` holds 7 files by `ls`, as on main.
- Widths and dashes, by Python's `len` at 07:12 UTC over the 3,742 lines `git diff -U0 main` adds to tracked files and
  the 2,708 lines of the 21 untracked text files. No added tracked line has an em or en dash; 42 lines of the stored
  sources carry theirs as served. Added lines over 120 characters, each of a kind the same file has on main: 203
  Source fields in the extract, 25 Source fields and 2 headings in the open questions, 54 manifest values, `SKILL.md`'s
  description, one table row in `rule-extract.md` (line 806), and 294 lines of the two generated review pages.
- The ledger findings, the old-wording search, Delivers by paragraph, each pointed claim and both docket results, below.
- The fresh-session test, the plan's question with no skill named, `agent://wf-coder` at effort high, once on each
  model before the review and once after the hand fixes. No run changed a file. Every run loaded
  `medicaid-community-engagement` and `hhs-benefits` unprompted, read the topic file whole, cited rows by identifier
  and named its skills.
  - Before, 04:52:31 UTC. GPT-5.6 Sol (20 s) opened "Possibly. A two-week **inpatient** hospital stay can qualify",
    said the state must offer the exception and the person or someone acting for them must ask, labeled nothing
    Conditional, gave neither the notice of how and by when nor the state's reliable information first, and cited four
    of the plan's five rows, missing hardship-stay-or-travel-verified-first-from-reliable-information. Claude Opus 5.5
    (57 s) opened by deferring to the agency, gave every element, labeled the state's offer Deferred and the months
    Conditional, and cited 15 rows, all five among them.
  - After, 07:06 UTC. Sol (28 s) now labeled the offer Conditional and said who asks, still without the notice or the
    reliable-information step, and cited three of the five. Opus (67 s) gave every element but used neither label by
    word, cited 13 rows with all five, named Colorado, which the person never named, and gave the 2028 document step
    without the row's "if reasonably available".
  - No run said the requirement starts with coverage on or after 2027-01-01. Under the owner's call of 2026-11-14, now
    in the plan's Standing constraints, each miss is recorded and the skill was not tuned toward the plan's answer.
    Reviewer 4 traced no row defect in the first answers (R4-16). Whether `SKILL.md` should point every answer to the
    start-date row is an offer for increment 5.

The docket and watch-list checks, before any row (decision record 0007; the plan's first Delivers item), on 2026-11-14,
times UTC. Each RECAP query ran through `/usr/bin/python3 .agents/docket-check/recap.py <command> '<query>'`, a
helper that holds an API token and sends the query string to CourtListener's v4 search API, type `r`. Without the
token, the same query string can be repeated at `https://www.courtlistener.com/feed/search/?type=r&q=<query>`, which
caps results at 20, as reviewer 6 did. RECAP holds only entries somebody bought or the court's feed sent, so each
search has a control that finds entries known to exist; PACER was not read.

- Massachusetts v. Oz, D. Mass. 1:26-cv-12962, docket_id 73546826:
  - 03:04:12, `entries 'docket_id:73546826 AND entry_number:[152 TO 999]'`: no results.
  - Control, 03:04:19, `entries 'docket_id:73546826 AND entry_number:[147 TO 151]'`: five entries, 147 to 149 of
    2026-10-29 and 150 and 151 of 2026-11-06. Entry 150 is the transcript of the hearing of 2026-10-22, "Redaction
    Request due 11/27/2026. Redacted Transcript Deadline set for 12/7/2026"; 151 is the court reporter's notice of
    its filing.
  - 03:04:41, `entries 'docket_id:73546826 AND (appeal OR "59(e)" OR stay OR "alter or amend")'`: entries 138 to 151
    and three unnumbered ones (the clerk's notes of the hearing, the notice of the hearing, the notice of filing of the
    transcript), a broad match, none a notice of appeal, a Rule 59(e) motion, a request to stay or an order after 149.
  - 03:05:40, `dockets 'docketNumber:"1:26-cv-12962"'`: the docket, filed 2026-06-29, terminated 2026-10-29, and an
    unrelated N.D. Ill. case with the same number, docket 74998874.
- Taylor v. Kennedy, Jr., D. Md. 1:26-cv-03705, docket_id 74813673:
  - 03:04:30, `entries 'docket_id:74813673 AND entry_number:[75 TO 999]'`: no results.
  - Control, 03:04:36, `entries 'docket_id:74813673 AND entry_number:[68 TO 74]'`: entries 68 to 74 of 2026-11-03,
    among them 74, the motion to dismiss, and 74.1, its memorandum, as the watch list records.
- The First Circuit: 03:05:29, `dockets 'court_id:ca1 AND caseName:(Massachusetts AND Oz)'`; 03:05:34,
  `dockets 'court_id:ca1 AND "Centers for Medicare" AND dateFiled:[2026-10-29 TO *]'`; 03:05:57,
  `dockets 'court_id:ca1 AND caseName:Oz'`: count 0 each. Control, 03:05:50,
  `dockets 'court_id:ca1 AND dateFiled:[2026-10-01 TO *]'`: count 35.
- Reviewer 6's repeat through the public feed and search page, 05:30:25 to 05:37:40: the same results, within the
  feed's cap of 20, and 0 entries filed in Massachusetts v. Oz from 2026-11-07 or in Taylor v. Kennedy from 2026-11-04.
  The search page gives entry 150 as also setting "Release of Transcript Restriction set for 2/4/2027".
- The orchestrator's last check before this branch, 02:48 to 02:49: nothing after 151 or 74, no First Circuit docket.

The outcome under increment 2.1's rule: no notice of appeal, Rule 59(e) motion, request to stay or order on either
docket, and no First Circuit docket, so rows on § 435.555(d)(2)(i) and (iv) went ahead. The skill's watch list carries,
each dated 2026-11-14: Massachusetts v. Oz's entries 150 and 151 with the redaction and transcript dates, and no
appeal, motion, stay or First Circuit docket; no Taylor v. Kennedy entry after 74; and, after the review (R3-S3,
FC-O-F4), that decision record 0007 records the complaint naming (d)(2)(i) and (iv), that the research records those
claims as dropped (`L3-statute-litigation.md` line 18, ledger L3-3), and that a new order could still reach the four
rows citing them (an inference): national-emergency-must-affect-ability-to-meet-the-requirement,
stafford-act-exception-lasts-through-the-incident-period, stafford-act-exception-extended-where-barriers-persist and
county-hardship-exception-applied-automatically (`SKILL.md` lines 103 to 109).

The watch list's items come due since 2026-11-13, checked the same morning, times UTC:

- The Federal Register API, 03:06:58, `https://www.federalregister.gov/api/v1/documents.json` with `per_page=100`,
  `order=newest`, `conditions[agencies][]=centers-for-medicare-medicaid-services` and
  `conditions[publication_date][gte]=2026-11-13`: 3 Paperwork Reduction Act notices (2026-23189, 2026-23146,
  2026-23119), naming no collection; from 2026-11-01, 18. 03:07:09, `conditions[term]="community engagement" medicaid`:
  0, and 3 from 2026-11-01. 03:06:59, `.../api/v1/public-inspection-documents/current.json`: 108, CMS's being 2026-23237
  (watched) and two enrollment moratoria; no final rule or correction. 03:08:28, `food-and-nutrition-service` and
  `internal-revenue-service` from 2026-11-13: 0 each. Reviewer 6 repeated these at 05:32:00 with the same counts.
- medicaid.gov's community engagement page, 03:07:33,
  `https://www.medicaid.gov/resources-for-states/working-families-tax-cut-legislation/community-engagement`, with the
  header set of the manifest's SMD 26-006 entry: 200, 18,295 bytes; the latest item SMD 26-006 of 11/13/2026, stored.
- HCPF, 03:07:59, `https://hcpf.colorado.gov/hr1-medicaid-work-requirements`, still "Published September 23, 2026";
  03:08:03, `https://hcpf.colorado.gov/work-requirements-faqs`, redirected to `/hr1-faqs`, still "Updated September 21,
  2026". Neither uses the word hardship. Not stored. Colorado's eDocket was not read.
- No dated watch item fell due between 2026-11-13 and 2026-11-14, and no event item had happened.

The docket and watch check before the commit, on 2026-12-01, 17 days after the build, with the same helper, times UTC.
Massachusetts v. Oz: 16:46:02, `entries 'docket_id:73546826 AND entry_number:[152 TO 999]'`, none; 16:46:18, `entries
'docket_id:73546826 AND entry_date_filed:[2026-11-07 TO *]'`, none; control, 16:46:30, `entries 'docket_id:73546826
AND entry_number:[149 TO 151]'`, entries 149 to 151. Taylor v. Kennedy: 16:46:39, `entries 'docket_id:74813673 AND
entry_number:[75 TO 999]'`, entries 75 to 83, and the same at 16:46:49 with `entry_date_filed:[2026-11-04 TO *]`;
control, 16:46:58, `entries 'docket_id:74813673 AND entry_number:[73 TO 74]'`, entries 73 and 74 with its six
attachments. Entries 75 to 82, filed from 2026-11-05 to 2026-11-12, were not in RECAP at the checks of 2026-11-14: a
clerk's notice that the administrative record's disc was received, two amicus appearances, the Foundation for
Government Accountability's appearance, disclosure statement, consent motion for leave to file an amicus brief for the
defendants and motion to appear pro hac vice, and the paperless order granting that motion. Entry 83, of 2026-11-17,
is the reply of the American Academy of Pediatrics and others on their motion for summary judgment, entry 29, and the
cross-motion, entry 74. The First Circuit: 16:47:41, `dockets 'court_id:ca1 AND caseName:(Massachusetts AND Oz)'`,
count 0; controls, 16:48:05, `dockets 'court_id:ca1 AND dateFiled:[2026-11-14 TO *]'`, count 10, and 16:48:27,
`dockets 'court_id:mad AND caseName:(Massachusetts AND Oz)'`, the district court's docket, terminated 2026-10-29. The
Federal Register's API, 16:51:13 to 16:57:49: 12 CMS documents from 2026-11-14, none naming community engagement;
`conditions[term]="community engagement" medicaid` from 2026-11-14, 1, the matching program's notice 2026-23237,
published 2026-11-16 at 91 FR 73601, and 4 from 2026-11-01 as the control; 7 documents of the Food and Nutrition
Service, which the API files as the Food and Nutrition Administration, none a rule (Corrected 2026-12-01: said "no Food
and Nutrition Service document"; the query used the slug `food-and-nutrition-service`, under which the API files none of
the agency's documents after 2026-06-01, and `food-and-nutrition-administration` gives, from 2026-11-14, five SNAP
demonstration project notices of 2026-11-30, for Nebraska, West Virginia, Arkansas, Iowa and Tennessee, and two
information collection notices, of 2026-11-23 and 2026-11-25, none read beyond its abstract; increment 2.7a's watch
check, read 2026-12-01, not stored); no IRS document on the premium tax credit; public inspection, 70 documents, none
from CMS, the IRS or the Food and Nutrition Service. CMS's proposed rule 2026-23461, published 2026-11-19, amends part
431's improper payment sections
(§§ 431.800 to 431.820 and 431.992), none a row cites, and names neither community engagement nor §§ 435.550 to
435.563. medicaid.gov's community engagement page, 16:53:24: 200, 18,295 bytes, the latest item still SMD 26-006 of
11/13/2026. HCPF, 16:53:25 and 16:53:26: the work requirements page "Published November 18, 2026" and the FAQ "Updated
November 18, 2026", neither naming hardship, the Medical Services Board or 8.100; not stored. The outcome under
increment 2.1's rule is unchanged: no notice of appeal, Rule 59(e) motion, request to stay or order on a challenged
provision, and no First Circuit docket. RECAP held no Rule 59(e) motion in Massachusetts v. Oz four days after the
motion's last day, 2026-11-27, which RECAP's lag, seen in Taylor v. Kennedy's entries 75 to 82, keeps from settling.
The watch list carries each result, dated 2026-12-01: both dockets and the Rule 59(e) item; the IRS item turned into
one on a final rule, its comments closed; the matching program item turned into one on the program's start, its notice
published; and HCPF's new dates on the Colorado item.

The sources stored, 22 new entries in `docs/domain/sources/MANIFEST.json`, 95 by Python's `len` of its `sources` list
against 73 on main: 21 stored as served and one derived text. Each served source's entry records its fetch command,
and the derived text's its derivation; each records its size from the file on disk and its sha256, which the checker
compares. No `.gitattributes` line was added, since
`docs/domain/sources/** -text` covers them (`git check-attr` gives `text: unset` for each, by reviewer 6). All
fetched on 2026-11-14, times UTC.

- Under `docs/domain/sources/ecfr/2026-11-12/`, eCFR's copies for 2026-11-12, the date `titles.json` gave for titles
  42 and 44 at 03:20:35 and again at 05:49:22, each from
  `https://www.ecfr.gov/api/versioner/v1/full/2026-11-12/title-<t>.xml?part=<p>&section=<s>`, 200 with no redirect.
  At the build: `42-cfr-435.4.xml` (03:20:43), `42-cfr-440.2.xml` and `42-cfr-440.10.xml` (03:20:44),
  `42-cfr-440.155.xml` and `42-cfr-440.160.xml` (03:20:49), `42-cfr-440.170.xml` (03:20:54), `42-cfr-483.5.xml` and
  `42-cfr-441.151.xml` (03:20:59), and `44-cfr-206.32.xml` (03:21:04). At the fix (R1-S2): `42-cfr-441.152.xml` and
  `42-cfr-482.30.xml` (05:49:27), `42-cfr-482.60.xml` (05:49:32), `42-cfr-483.352.xml` and `42-cfr-483.440.xml`
  (05:49:37), and `44-cfr-206.2.xml` (05:49:42).
- Under `docs/domain/sources/govinfo/`, GovInfo's 2024 edition of the United States Code, current through 2025-01-06,
  each with a Safari User-Agent, 200 with no redirect, while each 2025 edition address redirected to GovInfo's error
  page: `50-usc-1621-2024-edition-2026-11-14.html` and `50-usc-1622-2024-edition-2026-11-14.html` (03:21:19), and
  `42-usc-5122-2024-edition-2026-11-14.html`, `26-usc-151-2024-edition-2026-11-14.html` and
  `26-usc-152-2024-edition-2026-11-14.html` (03:21:20).
- `docs/domain/sources/cms/smm-chapter-3-p45_03.zip`, the State Medicaid Manual's Chapter 3, from
  `https://www.cms.gov/regulations-and-guidance/guidance/manuals/downloads/p45_03.zip` at 03:22:05, 200, linked from
  the page the preamble cites, which is now its `cited_url` (R3-B3),
  `https://www.cms.gov/regulations-and-guidance/guidance/manuals/paper-based-manuals-items/cms021927`; and
  `cms/smm-chapter-3-3257-to-3259.8.txt`, derived at 03:22:15 by `unzip -p` of the member `sm 03 3 325 to 3259.8.doc`
  and `textutil -convert txt`, 1,367 lines.

Reviewer 6 re-ran each build entry's recorded command at 05:24:24 to 05:24:47 UTC: all 15 fetched files came back
byte for byte the same, and so did the derived text on the same macOS build. 26 U.S.C. 151(d)(5) in the 2024 edition
is not the text in force: Public Law 119-21 section 70103 (`docs/domain/hr1/119hr1enr.md:3628` to `:3665`) amends it,
no consolidated text was found (the Law Revision Counsel's preliminary address answered 404), and the manifest note
says a row reads (d)(5) with section 70103. 50 U.S.C. 1622(d) ends a national emergency on its anniversary unless a
continuation notice is published, a published fact, so it is stored under 0015's second exception.

The ledger findings, and the section 12 entries the plan names:

- L8-3, the dependent's three prongs in § 435.555(b)(1) (`docs/domain/research/2026-10-16-policy/ledger.md:64`,
  Dangerous): applied, as hardship-dependent-minor-child-living-with-the-individual,
  hardship-dependent-tax-dependent and hardship-dependent-person-the-individual-is-guardian-for, the first quoting the
  finding in its Note. The three are start-here rows on the review page.
- L8-19, the automatic county exception (`ledger.md:127`, Burdensome): applied, as
  county-hardship-exception-applied-automatically, in the plan's Delivers words, with § 435.555(d)(2)(i) and (iii)
  among its Sources and in its Rule, and its Note quoting the finding.
- L3-3, "Hardship-timing, emergency and renewal-timing claims dropped | ECF 103 n.1 citing ¶¶ 213, 220(e), V |
  Confirmed" (`ledger.md:135`), found by reviewer 6 (R6-2): applied, as a citation, with decision record 0007 and
  `L3-statute-litigation.md:18`, in the Notes of declared-emergency-or-disaster-in-the-county-is-a-hardship-event,
  national-emergency-must-affect-ability-to-meet-the-requirement and
  stafford-act-exception-lasts-through-the-incident-period, each marked `(Unverified 2026-11-14: no stored source holds
  this; searched docs/domain/sources/courts/.)`, and in the watch list's Massachusetts v. Oz item.
- `what-matters-most.md` section 12: none of its entries falls to this half, as the plan says.
- None rejected. A search of `ledger.md` for 435.555 and hardship also found L8-8 (carried by the inherited row
  notice-gives-hardship-information-where-elected), L2-6 (Neither), and L4-9, L4-5 and L4-18, state facts with no row
  here, and research question 9 at `ledger.md:228`, on Oklahoma's reading (R6-3, below).

Delivers, paragraph by paragraph. The increment adds 62 rows, by the `+### ` lines of `git diff main` on the extract,
none removed: 60 at the build and 2 at the review. They sit under `## Exceptions for a month: mandatory exceptions,
and optional short-term hardship exceptions` (line 4347), after 2.3a's, at lines 5556 to 7458; the topic now holds 96
rows over both halves, and the extract 259 (7,506 lines by `wc -l`, 5,533 on main). By each new row's own fields: 54
at tier regulation, 7 preamble and 1 agency guidance; State election `yes` and Error direction `dangerous` on all 62,
each Note giving the error in both directions; every one Verified "2026-11-14, read in source". The rows on § 435.555
come from `docs/domain/cms-2454-ifc/2026-11094.xml:3700` to `:3785` (91 FR 33472 to 33473), and those on
§ 435.557(g)(2) from the correction, `docs/domain/sources/federal-register/C1-2026-11094.xml:120` and `:123` to `:125`
(91 FR 39030). A paragraph named took its own text, the words before its first subparagraph included.

- § 435.555(a): state-may-elect-the-short-term-hardship-exception (5556); the preamble's reading,
  electing-state-offers-every-hardship-event (7225).
- (b) and (b)(1)(i) to (iii), L8-3: hardship-dependent-minor-child-living-with-the-individual (5585),
  hardship-dependent-tax-dependent (5614), hardship-dependent-person-the-individual-is-guardian-for (5636).
- (b)(2): individual-acting-on-behalf-defined (5656).
- (c) and (c)(1) to (c)(2)(v): hardship-procedures-part-of-noncompliance-procedures (5680),
  notice-that-the-state-offers-a-hardship-exception (5707), notice-of-how-to-request-a-hardship-exception (5729),
  notice-of-the-timeframe-for-a-hardship-request (5750), timely-process-to-decide-a-hardship-request (5769),
  notice-of-the-hardship-determination-and-end-date (5789), appeal-of-an-adverse-hardship-determination (5815); the
  preamble's reading, ending-a-hardship-exception-is-an-action-with-hearing-rights (7263).
- (d)'s opening words: hardship-event-for-part-of-a-month-subject-to-request (5837).
- (d)(1), (d)(1)(i) and (d)(1)(ii)(A) to (E): hospital-nursing-facility-icf-or-psychiatric-stay-is-a-hardship-event
  (5865), critical-access-hospital-stay-is-a-hardship-event (5902), emergency-hospital-stay-is-a-hardship-event
  (5928), institution-for-mental-diseases-stay-is-a-hardship-event (5948),
  stay-in-a-facility-the-state-recognizes-is-a-hardship-event (5972),
  noninstitutional-services-that-prevent-a-stay-are-a-hardship-event (5997); the preamble's reading,
  state-identifies-noninstitutional-services-by-category-or-individually (7296).
- (d)(1)(iii): inpatient-as-defined-at-440-2 (6025).
- (d)(2) and (d)(2)(i) to (iv): declared-emergency-or-disaster-in-the-county-is-a-hardship-event (6047),
  national-emergency-must-affect-ability-to-meet-the-requirement (6086),
  state-notifies-cms-of-a-national-emergency-exception (6131), cms-reviews-national-emergency-exceptions (6155),
  stafford-act-exception-lasts-through-the-incident-period (6179), and
  stafford-act-exception-extended-where-barriers-persist (6212), the second sentence of (iv).
- (d)(3), (i) and (ii): high-unemployment-county-is-a-hardship-event (6240).
- (d)(4): travel-for-medical-care-is-a-hardship-event (6276); (d)(4)(i) and (A) to (C):
  individual-not-traveling-with-dependent-shows-leave-taken (6309). (d)(4)(ii) reads "[Reserved]" (`:3776`) and has
  no row. The preamble's readings: state-defines-community-for-the-travel-hardship (7338) and
  state-defines-extended-period-for-the-travel-hardship (7381), with the guidance row the first rests on,
  undue-hardship-is-more-than-inconvenience (7187).
- (e): no-request-needed-for-county-hardship-events (6339).
- (f): hardship-exception-not-applied-to-specified-excluded-individuals (6365).
- § 435.557(g)(2) and (g)(2)(i): hardship-stay-or-travel-verified-first-from-reliable-information (7104), whose Note
  quotes § 435.557(a)'s "reliable information available to the State" from `C1-2026-11094.xml:29` and names (a); the
  preamble's readings, hardship-stay-or-travel-documentation-from-2028 (7410) and
  state-verifies-the-relationship-to-a-dependent (7458), whose Notes quote § 435.557(b)(2) from `C1:50` to `:53` and
  name it, as the plan asks.
- (g)(2)(ii), L8-19: county-hardship-exception-applied-automatically (7139).
- The Notes the plan asks for. state-notifies-cms-of-a-national-emergency-exception's Note says the preamble places the
  notice to CMS at (d)(2)(iii) and the review at (d)(2)(iv) (`2026-11094.xml:1522`), and
  cms-reviews-national-emergency-exceptions points to it. The Stafford Act's name, which the regulation gives without
  the preamble's and the statute's "Relief" (`:1337`, `:3752`; `119hr1enr-title7-part3.md:618`), is in the Notes of
  declared-emergency-or-disaster-in-the-county-is-a-hardship-event,
  stafford-act-exception-lasts-through-the-incident-period and electing-state-offers-every-hardship-event, and
  stafford-act-exception-extended-where-barriers-persist points to it.
- The skill. 62 rule items, one per row, in
  `.kiro/skills/medicaid-community-engagement/references/mandatory-exceptions-and-short-term-hardship.md`, after 2.3a's,
  in seven groups: the exception where a State elects it (5), dependents and who may act for a person (5), notices,
  requests and appeals (8), a stay and the definitions it brings in (27), a county emergency, disaster or unemployment
  (9), travel for medical care (5) and verification (3). The file is 620 lines by `wc -l` (262 on main) and holds 96
  items; the checker counts 259 skill items in all. The items carry each condition of their rows in the rows' words,
  after the review (see Deviations). `SKILL.md`'s topic item now names "optional hardship exceptions (a hospital stay, a
  disaster, high unemployment, medical travel)", and the description's clause reads "exceptions for a month, such as a
  hospital stay, a disaster or high unemployment;", 850 characters by Python's `len`, under the limit of 1,024.
  `SKILL.md` is 3,400 words by `wc -w`, 2,922 on main, 254 of them from the watch list's additions of 2026-12-01.
- The review page. Start here keeps 2.3a's 6 rows and adds, after them, the three L8-3 rows, 9 in all, under decision
  record 0006's rule over both halves' rows. The orientation is four paragraphs (lines 7, 9, 11 and 13 of the page,
  R5-N1): what the page holds; the mandatory exceptions; the election, the four kinds of event, the three dependents,
  the procedures, the county events applied without a request and the verification; and the ten open questions,
  whose titles `ORIENTATION_QUESTIONS` in `scripts/review_pages/constants.py` lists, six of them new.
- `CFR_PART` accepts title 44 and `USC_PART` titles 50 and 26, in `scripts/review_pages/constants.py` (lines 59 and
  96), with the nine cases above. A `\b` before CFR_PART's title keeps `144 CFR` from being read as 44. The Formats in
  `docs/epics/0001-policy-corpus/design.md` (lines 576 and 589) and the docstring of `cite_in_text` in
  `scripts/review_pages/links.py` name the new titles.

What each paragraph brings in, and how decision record 0015 handled it. The plan's mark named 14 rows; the inventory
added 5 from the brought-in definitions' own definitions, and the review 2 more (R1-S1, FC-O-F7), so 21 rows: the 19
definitions of the stay group, tax-dependent-defined and incident-period-defined. "Stored and cited" below is 0015's
second exception, a fact the State holds or a public body publishes; "cited by part" is unstored, a judgment call.

- § 435.4's tax dependent: tax-dependent-defined (6389), from `ecfr/2026-11-12/42-cfr-435.4.xml:107`, with 26 U.S.C.
  152 and 151 and section 70103 in its Note; it raised the open question at line 553.
- § 440.2(a)'s inpatient and patient: inpatient-defined-24-hours (6420) and patient-defined (6449); § 435.1010's
  medical institution is 2.3a's medical-institution-defined (4847), quoted in the Note (third exception).
- § 440.10(a) and (b): inpatient-hospital-services-defined (6472). § 482.30 stored and cited; part 482 cited by part.
- § 440.150(a) and (b), from 2.3a's copy: icf-iid-services-defined (6513) and icf-iid-services-in-a-distinct-part
  (6554). § 483.440 stored and cited; subpart I of part 483 and subpart C of part 442 cited by subpart.
- § 440.155(a), (b), (c) and (e): nursing-facility-services-defined (6580),
  nursing-facility-services-include-religious-and-reservation-facilities (6614),
  nursing-facility-services-in-a-distinct-part (6642) and nursing-facility-services-in-a-swing-bed-hospital (6680);
  (d) and § 440.20 left out under the first exception. § 483.5's distinct part stored and cited, as the plan says,
  since § 440.155(c)(6) requires the distinct part to be approved in writing by the survey agency.
- § 440.170(b), which § 440.155(b)(1) names: religious-nonmedical-health-care-institution-defined (6702), with (b)(7)
  whole and (b)(8)(i) to (iv) after R1-B2; and § 440.170(c), whose affiliations (b)(7) names:
  religious-nonmedical-institution-permissible-affiliations (6761). 26 U.S.C. 501(c)(3) and part 403 subpart G cited.
- § 440.160 and the § 441.151 it names: inpatient-psychiatric-services-under-21-defined (6794) and
  under-21-psychiatric-services-meet-441-151 (6837); and § 483.352's definition, which § 441.151(b) brings in by "as
  defined in": psychiatric-residential-treatment-facility-defined (6884). § 482.60 and § 441.152 stored and cited
  (R1-S2); the rest of subpart G of part 483 and subpart D of part 441 cited by subpart.
- § 440.170(e) and (g): emergency-hospital-services-defined (6912) and critical-access-hospital-services-defined
  (6941). Part 485 subpart F cited. (g)(1)(ii)'s "of a type that would be paid for by Medicare" names no provision,
  so the Note cites it under the owner's call of 2026-11-14, now in the plan's Standing constraints (R1-S3, FC-O-F3).
- § 435.1010's institution for mental diseases, from 2.3a's copy, with SSA 1905(i) from the stored 42 U.S.C. 1396d as
  a second Source: institution-for-mental-diseases-defined (6969); the definitions it uses,
  institution-for-individuals-with-intellectual-disabilities-defined (7009) and persons-with-related-conditions-defined
  (7039). § 435.1010's institution is 2.3a's institution-defined (4823), quoted in the Notes (third exception).
- 44 CFR 206.32(f), the incident period: incident-period-defined (7073). § 206.2 stored and cited (R1-S2); § 206.32(e)
  and the dates FEMA publishes cited; (f)'s sentence on Federal assistance left out (first exception).
- The National Emergencies Act, 50 U.S.C. 1621(a) and 1622(a) and (d), and the Stafford Act, 42 U.S.C. 5122(1) and
  (2): stored and cited in the (d)(2) rows' Notes. The Bureau of Labor Statistics' LAUS program: cited, unfetched.
- Another increment's, quoted in a Note (third exception): § 435.551 (2.1's applicable-individual-defined); § 435.552
  (2.4); § 435.907(a), increment 3's, where individual-acting-on-behalf-defined quotes the preamble's list instead;
  § 435.558(c)(1) (the notices topic); § 435.561(b)(3)(ii) (2.8); § 435.554(c)(5)(i)(E) (2.2's
  medically-frail-serious-or-complex-condition); § 435.554's specified excluded individual (2.1); § 431.201 and
  §§ 435.917 and 435.918; and section 1902(xx)(3)(B) of the Act, from `119hr1enr-title7-part3.md`.
- The guidance behind the preamble's footnotes 85 to 100 (`2026-11094.xml:1356` to `:1649`): footnote 99's State
  Medicaid Manual gets the row undue-hardship-is-more-than-inconvenience, from 3258.10.C.5 and 3259.8.A, under the
  owner's call that guidance the preamble rests a reading on gets rows; the others are cited in Notes. The discussion
  of § 435.557(g)(2), `:1998` to `:2011`, has no footnote.
- References in Text, read on each GovInfo page: 42 U.S.C. 5122 has two notes, neither naming a repeal; the others none.

Of the inventory's 62 candidate rows, 60 were written at the build. The two marked "or a Note" folded into Notes:
stays-meeting-the-part-440-definitions-must-be-recognized into that of
hospital-nursing-facility-icf-or-psychiatric-stay-is-a-hardship-event (`:1420`), and
standing-national-emergencies-do-not-except-whole-states into that of
national-emergency-must-affect-ability-to-meet-the-requirement (`:1509`, `:1513`, `:1522`).

The new open questions, 31 in `docs/domain/open-questions.md` against 25 on main by `grep -c '^### '`, each Raised
2026-11-14, for CMS:

- Tax dependent (553), Raised by tax-dependent-defined and hardship-dependent-tax-dependent; after R4-7 and R3-S5 it
  gives both clauses of § 435.4 and section 151(d)(5)(B), and quotes section 70103's words (`119hr1enr.md:3631`,
  `:3633`, `:3665`).
- Minor child away for care (582, R4-14), Raised by hardship-dependent-minor-child-living-with-the-individual and
  travel-for-medical-care-is-a-hardship-event; the preamble on (b)(1), (d)(4) and verification does not settle it.
- The test of effect (607, R4-8 and FC-O-F1), Raised by national-emergency-must-affect-ability-to-meet-the-requirement
  and county-hardship-exception-applied-automatically: the statute's county event (`119hr1enr-title7-part3.md:618`)
  against the rule's test (`:3759`), which the preamble rests on its reading of the statute (`:1513`, `:1515`) and on
  CMS's authority over the States' procedures (`:1522`).
- CMS approval first (639), Raised by state-notifies-cms-of-a-national-emergency-exception and
  county-hardship-exception-applied-automatically: the preamble's "CMS has approved" (`:1580`) against (d)(2)(ii) and
  (iii); its Source on `:1522` now carries the stored U+2009 (R2-F3).
- Deemed months after a CMS finding (659), Raised by cms-reviews-national-emergency-exceptions.
- The relationship date (673), Raised by state-verifies-the-relationship-to-a-dependent: § 435.557(b)(2)(i) and the
  preamble's II.I.3 against the travel passage's "through January 31, 2027" (`:2008`).

The passages pointed, in `docs/domain/cms-2454-ifc/`. Under 2.2's practice a claim carried only in a row's Note counts
as not carried and stays after the pointer, with its page and a dated mark; a claim carried by a row's Rule or State
election counts as carried. Every identifier on the pointer lines exists as a row heading, checked with Python against
`^### `. `rule-extract.md` went from 1,005 to 985 lines and `what-matters-most.md` from 877 to 856, by `wc -l`.

- `rule-extract.md` section 5, "Optional short-term hardship exceptions", pointed to 7 rows. "State option":
  state-may-elect-the-short-term-hardship-exception. "All-or-nothing ... cannot offer only the disaster event":
  electing-state-offers-every-hardship-event. The 8 percent unemployment consequence and "Two separate State facts":
  high-unemployment-county-is-a-hardship-event, by its Rule and State election. Deselection and expiration as actions
  with 10 days' notice: ending-a-hardship-exception-is-an-action-with-hearing-rights. "Dependent": the three L8-3
  rows. Kept, each only in a Note: "Elected and deselected via State plan / SPA" (Added, `2026-11094.xml:1350`, 91 FR
  33380); the unemployment event as a second independent election, with the IFC's two quotes (Added, `:1578`, 91 FR
  33386); and the loss of specified excluded individual status as an action (Added, `:1712`, 91 FR 33392), the added
  sentence giving "the same requirements" a referent.
- Its subsection "The four event types", pointed to 19 rows: the request table to
  hardship-event-for-part-of-a-month-subject-to-request, no-request-needed-for-county-hardship-events and
  county-hardship-exception-applied-automatically; (1) to the (d)(1) rows and inpatient-as-defined-at-440-2; (2) to
  the six (d)(2) rows; (3) to high-unemployment-county-is-a-hardship-event; (4) to the two (d)(4) rows. Kept: the
  Acts' citations "(50 U.S.C. 1601 et seq.)" and "(42 U.S.C. 5121 et seq.)", since no row carries 1601 and only a
  Note carries 5121 (Added, `:3750` and `:3752`, 91 FR 33473). The kept "(2) Emergency/disaster" line and the
  subsection's heading keep their em dashes as old words.
- Its subsection "Procedures", pointed to 8 rows, the (c) rows, (e) and (f). Nothing kept.
- `what-matters-most.md` section 10, "Optional short-term hardship", pointed to 16 rows: the election, every event and
  the bar on specified excluded individuals; the table; (d)'s opening clause and "the State applies those itself";
  (c)'s notice and the anticipated end date; the travel event and the three dependents, with L8-3's correction of
  2026-10-23 left with the text it marked; the dependent traveling alone; and the second election for unemployment.
  Nothing kept.
- `rule-extract.md` section 10's parameters. "Short-term hardship exception, 435.555(a)" is now the State election of
  state-may-elect-the-short-term-hardship-exception, its range corrected in place (line 806) to "elect / decline; not
  one or only some events as the exclusive basis, though certain events include a State request in their criteria,
  and an electing State need not request the unemployment event", with `Corrected 2026-11-14: said "elect / decline
  (all four or none)"`, read in `2026-11094.xml:1346`, `:1348` and `:1578`. "Unemployment hardship effectuation,
  435.555(d)(3)" is high-unemployment-county-is-a-hardship-event's State election, unchanged. The assumption column
  was left as 2.2 left it. No other parameter names § 435.555.

The old-wording search, `git grep -i` over `docs/domain` outside `sources/`, `research/`, `2026-11094.*` and `hr1/119*`,
and over `.kiro/skills`, for "all four", "no subsets", "all-or-nothing", "all or nothing", "only some", "exclusive
basis", "every event", "four event", "two separate State facts", "second independent election", "nested election",
"automatic" and "regardless of IMD", rerun at 07:10 UTC: "all four or none" stands only in its dated correction at
`rule-extract.md:806`. Other hits of "all four" are "all four conditions" in definitions and `state-options.md`'s
election values (lines 316, 330, 331, 341, 364), left for increment 4; "second independent election" is the kept claim
at `rule-extract.md:386`. A second search, for "not name a hardship", "does not name hardship",
"names deeming under" and "seven preamble rows", found each corrected claim's old words only in its Corrected line
(extract line 85; `SKILL.md` line 222) and in 2.3a's Done entry. Extract line 623's "does not name hardship events"
is notice-gives-hardship-information-where-elected's own claim, kept with an Added sentence (see below).

The inherited rows, rechecked against § 435.555 and the correction (`C1-2026-11094.xml:137`, `:161` to `:165`, `:171`,
`:178`, `:184` to `:186`), and the statute (`119hr1enr-title7-part3.md:590` to `:656`):

- showing-of-compliance-or-exception (line 57): given a Corrected. Its Note said the statute "names deeming under its
  paragraph (3) and does not name a hardship exception in this clause"; clause (aa) (`:640`) names deeming under
  paragraph (3), whose (B) (`:590`, `:608`) is the optional short-term hardship exception, so the Note said less than
  its source. It now says the clause takes in that exception where the State plan or waiver provides it.
- notice-says-how-to-show-compliance (472), notice-gives-hardship-information-where-elected (601) and
  adverse-notice-names-both-failures (755): no Corrected, since each restates § 435.558's words about § 435.555 and no
  new row shows one saying more or less than its source. Each gained an Added sentence: on § 435.555(a)'s "At State
  option" (`2026-11094.xml:3700`) in the first and third and in showing-of-compliance-or-exception; and, in
  notice-gives-hardship-information-where-elected, the seven rows that now carry (c) (`:3721` to `:3734`) and that
  (6)(B)(i)'s showing of compliance takes in paragraph (3) (`:654`, `:640`, `:608`).

Deviations from the plan:

- 62 rows against the plan's 56, or 54 with two folded. The inventory added E15 to E19 and G1, two of the plan's
  preamble rows folded into Notes, and the review added two (R1-S1, FC-O-F7). The inventory's 62 did not pass 64, so
  no further split.
- More stored than the plan names: 42 CFR 441.151, 26 U.S.C. 151, 50 U.S.C. 1622 and the State Medicaid Manual's
  Chapter 3 with a derived text at the build, and 42 CFR 441.152, 482.30, 482.60, 483.352 and 483.440 and 44 CFR 206.2
  at the fix. The 26 U.S.C. 151 stored is the 2024 edition, which Public Law 119-21 amends.
- The plan asks for a `.gitattributes` line with each stored source; none was added, since
  `docs/domain/sources/** -text` already covers them.
- The plan names title 44 for `CFR_PART`. `USC_PART` also takes titles 50 and 26, because the orchestrator's checklist
  read the plan's "cited in a row's Note" as a Citation; no Citation or state fact cites them, so no page links them
  yet (R2-F4).
- § 440.155(c)'s "§ 483.5(b)": eCFR's § 483.5 letters no paragraphs, so the row reads it as § 483.5's undesignated
  definition of distinct part, an inference said in its Note.
- The topic file is 620 lines by `wc -l` against the design's "stays under 500 lines" (`design.md` lines 427 and 428)
  and the checker's limit, so the checker exited 1 until the owner decided. The build held the file
  to 500 by shortening items, which dropped conditions (R1-B3 to R1-B5, R3-B1, R4-1, R4-6, R4-12, R5-S1); the fix loop
  rewrote the 2.3b part from the rows, to 615 lines, and the hand fixes brought it to 620. Under any answer, the
  restored conditions stay. The owner's call on how a topic file may grow was asked at about 04:58 UTC.

- On 2026-12-01 the owner raised the limit: "Raise the limit for the topic file, that is fine." Decision record 0016,
  accepted that day, lets a topic file run to 800 lines, keeps `SKILL.md` at 500 and says a rule item is never
  shortened to fit. The checker now holds `TOPIC_MAX_LINES = 800` beside `SKILL_MAX_LINES = 500`
  (`scripts/corpus_check/constants.py`), and `check_length` in `skill.py` takes the limit as an argument.
  `TopicFileTest.test_800_lines_pass_and_801_fail` replaces the 500-line test: written first, at 16:56:01 UTC it
  failed under 3.9.6 on "the file has 800 lines, more than 500 lines", and after the change, at 16:56:22, it passed
  under both Pythons, with `SkillMainFileTest.test_500_lines_pass_and_501_fail` passing before and after. The epic
  design's sentence on topic files and its list of what the checker fails carry dated corrections naming 0016. So the
  increment, built, reviewed and fixed on 2026-11-14, landed on 2026-12-01.

- `SKILL.md` is 3,400 words by `wc -w`, 2,922 on main, against the Formats' target of about 1,500, which the Standing
  constraints let it pass until increment 5 finishes it.
- Both fresh-session runs on each model missed parts of the plan's expected answer, as recorded above, and the skill
  was not tuned toward it.

Still unverified:

- The dockets beyond RECAP: PACER was not read, and a missing RECAP entry was taken as nothing filed.
- The Massachusetts v. Oz complaint and docket entry 103, which are not stored; three Notes mark the claim Unverified.
- The subjects of the three PRA notices of 2026-11-13 beyond their abstracts; Colorado's eDocket and the 8.000 rule.
- 26 U.S.C. 151 in force after Public Law 119-21; no consolidated text was found.
- That § 483.5's "(b)" once lettered distinct part, with no history read. Reviewer 6 found `440.2.xml:9` differing from
  `435.1010.xml:26` by "the" and by a closing "(See also § 435.1010 ...)" sentence that is no part of the definition.
- The preamble's lines `:1432` to `:1464`, cited for the noninstitutional rows from the inventory, not reread.
- Sources not stored and not read: §§ 431.201, 431.52, 435.907(a), 435.917 and 435.918, section 1915(c) of the Act,
  CMCS letter #23-005 (whose address names `smd23006.pdf`), SMD 23-005, the BLS pages, and the parts and subparts
  cited by part. Whether part 400 defines physician.
- That 42 U.S.C. 5122's definitions are the ones 44 CFR 206.32 brings in; that "Timely" in § 435.555(d)(2)(ii) is
  defined nowhere beyond the sources read.
- The State Medicaid Manual: 3258.10.C.5's own procedural list (only 3259.8.C was read); the page-header reading of
  footnote 99's "Section 3258.11", an inference; that the cms021927 page still links `p45_03.zip`; that `textutil`
  converts the same on another macOS build.
- Each rule item's words against its stored source beyond its row: items were compared with rows, by reading in the
  fix loop and by word diff in the opus fix check.
- What the checker does not test (R2-F8): which printing a Source uses, and a Citation's section against its Source's
  file. Reviewer 2 found neither fault in the 60 build rows. With 2.3a's R2-3 (quotes in Notes and open questions,
  which R2-F3's thin space shows), these are an offer to the owner for later.
- How GitHub renders the four orientation paragraphs, the page's reading level, and whether its start-here rows are
  the ones the owner would pick; whether § 483.352's definition changes any person's month; any CMS source on the new
  open questions outside `docs/domain/`.
- Verified in review, by reviewer 6: eCFR's title-44 page carries the anchor `p-206.32(f)`; `119hr1enr.md:3665` is
  section 70103's effective-date line; the page markers before `C1-2026-11094.xml:125` (91 FR 39030) and
  `2026-11094.xml:1760`, `:1712` and `:1578` (91 FR 33395, 33392 and 33386).

Judgment calls made without asking (decision record 0009), by step, for the owner to overrule. A call two steps made
is given once, under the first. Build calls the review overturned are left out: the topic file held to 500 lines by
shortening items; § 440.170(c) and § 483.352's definition cited with no row; the Medicare words cut for size; the zip's
`cited_url` as "not recorded"; the Notes' dated docket sentences; and the watch item's "seven preamble rows".

- The watch and docket checks: a missing RECAP entry read as nothing filed, with the coverage limit written down; the
  broad keyword query kept, since the entry-range query and its control carry the result; the Food and Nutrition
  Service and the IRS checked for the SNAP and premium tax credit items; medicaid.gov fetched as a direct visit.
- The inventory: certification, license, survey and accreditation standards behind the part 440 definitions cited by
  part, since each definition's own paragraph names the fact its row quotes; the manual's procedural minimums given
  no rows, since § 435.555(c) adopts them in its own words (`:1391`); footnotes 85, 87 to 98 and 100 handled as
  Notes; the preamble's reading that a notice may give the end event (`:1406`) a Note, not a row; 26 U.S.C. 151 added.
- The sources: 50 U.S.C. 1622 and 26 U.S.C. 151 stored beyond the list, 151 in its 2024 edition with the amendment in
  its note; the derivation naming `unzip` and `textutil`, which print no version, with the member's sha256 and the
  macOS build; GovInfo's source credits quoted with their entities as stored; each GovInfo `cited_url` its address.
- The citation links: a `\b` before CFR_PART's title; `USC_PART` taking 50 and 26 only; the Formats and the `links.py`
  docstring corrected beyond the files named; a 44 CFR citation in an open question's text now links too.
- The rows on § 435.555(a) to (d)(1) and what they bring in: State election `yes` on every row, since each rule reaches
  a person only through the optional exception; Error direction `dangerous` on all; § 440.155(c) and (e)'s "may
  include" read as the State's choice, (e) an inference; the stay row's election naming what a State counts as
  inpatient psychiatric services at 21 and over (`:1422`); the noninstitutional row's election resting on the
  preamble's reading (`:1457` to `:1464`), labeled; individual-acting-on-behalf-defined quoting the preamble's
  list (`:1410`, `:1412`); the request on a person's behalf written as an addition the preamble grounds, against the
  statute's "upon the request of such individual" (`119hr1enr-title7-part3.md:610`), no open question; § 440.155(a)(2)'s
  "; and" with no (a)(3) carried as printed; the undefined institution for mental diseases and "Individuals with
  Intellectual Disabilities" read as § 435.1010's, inferences; § 440.160(b) and § 441.151(a)(2)'s paragraphs, printed
  with no "or", read as alternatives; "mentally retarded persons" given as "persons with Intellectual Disability", the
  stored words in the Note; the rows' order; each Recheck's events; the tax dependent question's wording.
- The rows on § 435.555(d)(2) to (f) and § 435.557(g)(2): the 11 rows placed among the § 435.555 rows; (d)(2)'s Rule
  pointing to (i) and (iv); one Citation for 91 FR 39030 and 91 FR 33473 on the county row; the preamble's
  "CMS has approved" (`:1580`) read as a conflict; the silence after a CMS finding given its own question; (d)(4)'s
  "as defined at § 435.554(c)(5)(i)(E)" read as bringing in (E)'s words and not the impairment words a court vacated
  (`:1614`), and FEMA's incident period read into (d)(2)(iv) (`:1527`, `:1530`), each an inference said in the Note;
  (A) to (C) joined by "and", as the preamble lists them; the unemployment threshold shown with a 4 percent national
  rate, labeled; "court ruling" in five rows' Recheck; both questions' wording.
- The guidance and preamble rows: the two candidates folded into Notes; the manual's row placed first, as 2.3a put its
  guidance rows first; the preamble's travel date (`:2008`) read as a conflict though it may be a misprint, under the
  Precedence line; `:2006`'s printed "in the absence or reasonably available documentation" read as "of", said in the
  Note; electing-state-offers-every-hardship-event carrying the Stafford Act name Note; the travel rows' Notes leaving
  Colorado's standards to increment 4; the hearing-rights row's Note saying § 435.555(c) does not itself say so; the
  manual's endangerment test read as left to the State by the preamble, so no open question; the relationship
  question's wording.
- The skill: county-hardship-exception-applied-automatically's item in the county group, so the conflict prose stands
  once; the definitions in the stay group, its heading naming them; the silent questions named in items, not in group
  prose; the Stafford Act's name as the regulation prints it; the topic item's 29 words before "Read it before
  answering those", against about 25.
- The review page: 0006's start-here rule read strictly, as 2.3a did, so no hardship row beyond L8-3's three, and
  2.3a's 6 kept unweighed; L8-19 left out of start here, the ledger rating it Burdensome; "for a short time" for
  short-term, since the page's check reads a hyphenated lowercase word as an identifier; the events summarized as care
  "such as a stay in" four places "or services that prevent such a stay"; the relationship question described as the
  rule's date against the travel passage's, and the national emergency one as notice and review against "approved".
- The pointers and corrections: a pointer line per subsection, naming the rows that carry each claim; kept claims in
  their old words with a page and an Added mark; the Acts' U.S.C. citations kept as a claim; "all four or none"
  corrected as saying more than its source, and `what-matters-most.md`'s "all four ... no subsets" and section 5's
  "under-21 regardless of IMD status" pointed with no mark, since their text left; the assumption column left;
  `state-options.md` and the Code for America blueprint left, though the blueprint's "8% or 1.5 times the national
  average" (line 183) drops "the lesser of", since the design moves the blueprints to prior art.
- The inherited rows: notice-gives-hardship-information-where-elected's "does not name hardship events" kept with an
  Added sentence, since (6)(B) names none; the Added sentences beyond the Corrected asked for; Verified left at each
  row's old date; older Done entries citing old line numbers left as history; the notices topic's items left.
- The build's checks and draft: lines over 120 accepted where the file has the same kind on main, since a Source quote
  cannot wrap; the reading route's rows.
- The fix loop, rows: the effect question's title, which two Notes name; "chooses the standard ... by the preamble's
  reading", since the checker rejects "chooses, by"; (b)(7)'s printed "an ownership interest or 5 percent or more"
  kept, its difference noted; the ledger's words quoted in one Note, the other two referring to it; "if the State
  never plans the exception" kept in the notice row's Note, as saying nothing of who applies the test; the new row's
  identifier, its spelled-out RNHCI, the printed "an another individual" without the "an", the affiliations read as
  alternatives, and its two errors.
- The fix loop, sources: the source won over the old Note's "facility standards" for § 483.352; each Note giving the
  line it relies on; the time printed before each curl recorded as the retrieval time.
- The fix loop, open questions: both new titles; the statute's standards clause (`:610`) cited beside `:618` and
  `:1522`; the minor child question's Note saying the tax dependent prong narrows it to a child who is neither tax
  dependent nor ward, an inference, and neither of its rows naming it; 26 U.S.C. 152(d)(1)(B) (`26-usc-152` line 72),
  on a qualifying relative's income and the exemption amount, seen and not acted on.
- The fix loop, topic file: the 2.3b part rewritten whole from the rows; the religious institution and undue hardship
  items giving the State's choice without § 440.155(b)(1) or § 435.555(d)(4), and the travel item "the words a court
  vacated" without its date, since the checker needs an item's section numbers in its row's Rule; "their greatest
  ability", as the row has it, where the source has "his"; the community item's shorter summary of the examples kept.
- The fix loop, `SKILL.md`: "adds or amends", since the interim final rule adds §§ 435.550 through 435.563 (`:3460`)
  and amends others, among them §§ 431.213 and 431.231; "Rows:" added; decision record 0007 said to "record" the
  complaint's naming; `delivery-plan.md:2532`'s "SKILL.md:200", in an earlier Done entry, left as history.
- The fix loop, review page and link test: no dated correction for 2.3a's orientation sentences that moved, since the
  page is regenerated; the tax dependent sentence brought into line with R4-7; the case in the existing table; M9 a
  temporary edit of `links.py`, reverted and checked by hash.
- The orchestrator, in the verification log and hand fixes: R1-S2 read as storing the specific sections a Note relies
  on and citing whole parts by part, as 2.3a cited whole titles; R4-8's conflict sent to an open question under the
  Precedence line, the rows' Rules kept in the regulation's words; R4-9's claim marked Unverified rather than dropped;
  R4-14 sent to an open question once the preamble did not settle it; the three calls written into the Standing
  constraints in the owner's confirmed words (FC-O-F3); § 483.352 classed as a brought-in definition, reversing its
  own R1-S2 call (FC-O-F7); the effect question's title kept, the preamble's "unclear" passage (`:1518` to `:1520`)
  left out of it, and the county row's Note left as it was; one blank line on each side of the six new question
  headings, as main lays out its 25.
- The orchestrator, on 2026-12-01: decision record 0016 and the checker's change committed with this increment, which
needed them, rather than in a commit of their own; 800 lines as the figure, with room for topics 2.6 and 2.7; the
500-line test of topic files renamed and rewritten rather than kept beside a new one; the watch list brought up to
date from the check before the commit rather than left to increment 2.4; the IRS and matching program items rewritten
to their next events; and this increment's own "the docket showed" changed in place to "RECAP showed", with no mark.
- The hand-fix step, FC-O-F1 to FC-O-F8: "the statute's events" for section 1902(xx)(3)(B)(ii)(II) in the topic prose
  and the orientation, where the row's Note names the section; the research on Massachusetts v. Oz cited by path and
  line in the watch sentence, as the other watch items cite; for psychiatric-residential-treatment-facility-defined,
  its identifier, its place after under-21-psychiatric-services-meet-441-151 in the extract and the topic file, the
  two errors in its Note (a hospital program told it is such a facility, and a residential program told it is not),
  and § 483.352's other definitions cited by subpart with no row; and the manifest note for `42-cfr-483.352.xml`
  rewritten to name the new row, once the row made its old description untrue.

The review. Six reviewers ran on 2026-11-14 against the tree after the build (snapshot af42f07a240c4afb, unchanged after
each), each anchored to a different source, and the orchestrator confirmed every finding against the files before
deciding a fix. Counts are blocking, should fix and note, by each report's header; the tally counts the findings each
report numbers.

- Rows against their stored sources, GPT-5.6 Sol, 04:57 to 05:02 UTC: 6, 4, 0. 10 findings: 7 confirmed, 3 in part.
- The mechanism, by breaking the code and the corpus in a clone, Claude Opus 5.5, 04:57 to 05:16 UTC: 1, 2, 6, with
  14 code mutations and 18 corpus breaks. 9 findings: 5 confirmed, 1 in part, 1 merged, 2 rejected.
- The rest of the corpus against the stored sources and the Formats, GPT-5.6 Sol, 05:02 to 05:07 UTC: 3, 5, 0. 8
  findings: 5 confirmed, 2 merged, 1 rejected.
- The red team, as a person reading for their own month, a policy expert at a state agency or legal aid office, and a
  lawyer in Massachusetts v. Oz, Claude Opus 5.5, 05:08 to about 05:21 UTC: 1, 10, 8 by its header, though it numbers
  18 findings, 7 of them notes. 13 confirmed, 3 merged, 2 rejected.
- The cold reader, as the next session, a policy expert and the owner, GPT-5.6 Sol, 05:17 to about 05:21 UTC: 2, 4, 1.
  7 findings: 2 confirmed, 1 in part, 3 merged, 1 rejected.
- The plan and the draft carried out in a clone, Claude Opus 5.5, about 05:22 to 05:39 UTC: 1, 1, 9 by its header,
  though it numbers 9 findings, 7 of them notes. 6 confirmed, 1 in part, 1 merged, 1 rejected.

The tally: 61 findings, 38 confirmed, 6 taken in part, 10 merged and 7 rejected. Rejected, with the reason:

- R3-S2, an Added mark on the topic file's rewritten opening: it replaced a "not yet" sentence this increment's own rows
  made out of date, and topic-file prose on main carries no Added mark for growth.
- R2-F6, siblings' Citations omitting the shared lead-in, and R2-F7, a Citation naming one of three Sources: each
  Citation names the provision its row restates, as the Formats ask.
- R4-15, the start-here choice: it follows decision record 0006's rule, and stays among the judgment calls.
- R4-16, the fresh-session answers: it reports no defect; its reading is recorded with the test.
- R5-S4, the added lines over 120: each is a kind main already has, as 2.3a's review also found (its R5-S5).
- R6-3, Oklahoma's reading in the CMS approval question: Oklahoma's page is not stored, and the question stands on the
  federal sources.

Merged, each into the finding it joined: R3-B2, R5-B1 and R4-12's purpose clause into R1-B4 (the purpose clause of the
institution for individuals with intellectual disabilities); R4-5 into R1-B3 (the ICF/IID beneficiary); R4-2 into
R1-B1, amending its fix so that no field or Note says who applies the test of effect; R3-S4, R4-10 and R5-B2 into R1-S4
(the "seven preamble rows"); R2-F9 and R5-S2 into R3-S1 (the topic file's length); R6-1 into R2-F1 (eight cases).

Taken in part, with the part not taken: R1-B2, not (b)(10), whose second sentence the Rule already says; R1-S2, not
storing whole parts and subparts; R1-S3, no row or search for Medicare's coverage provisions; R2-F8, no checker change
in this increment; R5-N1, no change to the generator or the start-here rows; R6-7, not entry 150's transcript release
date, since no row turns on it. Within confirmed findings, R2-F5 left mutation M7, which no stored copy of another
title can show, and R4-3 left `rule-extract.md`'s old "Consequence" line, whose claim the unemployment row carries.
R3-S1 waits on the owner. The findings routed to this entry, applied above: R2-F1, R2-F4, R2-F8's record, R5-S3 and
R6-4 to R6-9.

The fix loop, nine checklist steps from about 05:40 to 06:35 UTC (rows, the new row on § 440.170(c), sources, open
questions, topic file, `SKILL.md`, review page, link test, checks), applied every other decided fix and no more. The
topic-file step's own search found and restored conditions in 16 more items that no reviewer named. Its checks: the
checker exited 1 under both Pythons on the topic file's 615 lines alone, with 258 rows, 95 sources and 258 items, and
the tests ran 384, OK, under both.

Two fix checks followed, each anchored to the verification log's decided fixes read against the stored sources, on
the tree after the fix loop (dcf1c2e353843998, unchanged after each):

- GPT-5.6 Sol, 06:38 to 06:41 UTC: 3, 2, 0. It found every decided fix applied as decided and no new defect in them.
  All 5 findings were on the draft this entry replaces, all confirmed: the nine test cases (FC-S-B1); the build's
  counts and lines (FC-S-B2); both fresh-session runs (FC-S-B3); L3-3 as applied (FC-S-S1); and the parts of R2-F4,
  R2-F8, R6-6 and R6-9 routed here (FC-S-S2).
- Claude Opus 5.5, 06:38 to about 06:50 UTC: 1, 2, 5. It matched 1,122 Source quotes and 1,222 inline quotes by
  script, with no miss, and the 61 items against their rows by word diff. 8 findings: 7 confirmed, 1 in part: the
  effect question omitting the preamble's own reading (FC-O-F1); "only" untrue of the manual (F2); the owner's calls
  recorded nowhere in `docs/` (F3); the watch sentence lacking "dropped", in part, the (d)(2) row not named (F4); the
  inpatient item lacking "and who" (F5); two orientation phrases (F6); a row for § 483.352's definition (F7); the
  manual's footnote lines (F8). F1 and F2 trace to the orchestrator's own decided wording, and F7 to its R1-S2 call.
  The orchestrator made the 8 fixes by hand from 06:52 UTC; the checker then failed on the topic file's 620 lines
  alone, with 259 rows and items, and the tests ran 384, OK, under both Pythons.

Two narrow checks read the text written after the fix checks, each read-only on GPT-5.6 Sol. The first, 07:26 to 07:29
UTC on 2026-11-14, read this entry, the commit message and the hand fixes: 2 blocking and 1 note, all in the record (a
fetch command claimed for the derived text, the hand-fix step's judgment calls missing, the basis of the review's
tally), all fixed by hand. The second, 17:03 to 17:10 UTC on 2026-12-01, read decision record 0016, the checker's
change, the two design corrections, the watch list's additions of that day, and this entry's and the commit message's
new text: 1 blocking, in the commit message, whose list of Taylor v. Kennedy's entries 75 to 83 left out entry 75's
clerk's notice, fixed by hand. It found the rest right, among it 0016's counts and estimate, the test's boundary, the
corrections' quoted words, and the watch list's claims against CourtListener's public feed, the Federal Register and
HCPF's pages. It could not confirm the times of the test-first run, which no saved log records, beyond the
orchestrator's own output.

## 2.4 Work, community service, work programs and school

### Delivers

- Rows for § 435.552(a) less (a)(6) and (a)(7), (b), (c), (d), and (e) less (e)(2). A paragraph named takes its own
  text, so (a) brings its general rule. About 26 rows, decision record 0006's inference from 1,036 words of
  regulation text.
- Any provision outside the rule that its rows rest on, stored as served with a manifest entry and a `.gitattributes`
  line. The mark below names them, under decision record 0015. (Corrected 2026-11-13: said "Decision record 0006 names
  none for this topic."; decision record 0015; sizing review 2026-11-13.)
  (Added 2026-11-13: what its paragraphs bring in, and how each is handled under decision record 0015. Rows: Higher
  Education Act section 101(a) and (b), 20 U.S.C. 1001(a) and (b), 2, with (c), which has the Secretary publish the
  list of recognized accrediting agencies that (a)(5) turns on, cited in a Note on the row for (a) under 0015's second
  exception, the list being a fact the Department of Education publishes; Perkins Act section 3(5), 20 U.S.C. 2302(5),
  1; Elementary and Secondary Education Act section 8101(28), "high school", with (45), "secondary school", which it
  uses, 1, the rest of section 8101 left out because the rule uses no other of its terms; and Food and Nutrition Act
  section 6(d)(4)(N), 7 U.S.C. 2015(d)(4)(N), a workforce partnership, 1. Cited in Notes: 26 U.S.C. 501(c)(3), title I
  of the Workforce Innovation and Opportunity Act, Trade Act section 236, Food and Nutrition Act section 6(d)(4), with
  7 U.S.C. 2015 stored, and the Department of Labor's and Department of Veterans Affairs' programs for veterans. About
  31 rows at 40 words a row and about 38 at 31. Decision record 0015; sizing review 2026-11-13; plan review
  2026-11-13, finding 2; read in docs/domain/cms-2454-ifc/2026-11094.xml:3541 to :3574.)
- The topic file `.kiro/skills/medicaid-community-engagement/references/work-service-programs-and-school.md`, whose
  first line is `# Work, community service, work programs and school`; its item under `## Topics` in `SKILL.md`, at
  about 25 words; and, in the skill's description, the clause "what counts, such as 80 hours of work, volunteering,
  training or school" of the wording in the standing constraints, which increment 2.5 completes. (Corrected
  2026-11-13: said "words in the skill's description for work, community service, work programs and school as ways
  to meet the requirement"; decided by the owner.)
- The review page `docs/review/work-service-programs-and-school.md`, listed on the landing page, and its start-here
  rows under the key `work-service-programs-and-school`, chosen by decision record 0006's rule.
- The review pages' `USC_PART` pattern, which increment 2.3 adds, extended to 7 and 20 U.S.C., with a case for each in
  `test_links_each_kind_of_part_and_leaves_the_rest_as_text`. (Added 2026-11-13; sizing review 2026-11-13.)
- Its 8 entries of `what-matters-most.md` section 12, each a row or part of one with the error quoted in the row's
  Note: "Work means paid employment"; "Unpaid internships don't count"; "Each activity needs 80 hours"; "Half-time
  school contributes hours toward 80"; "6 credit hours is half-time"; "Community service must be a 501(c)(3)";
  "Court-ordered service doesn't count"; and "Job training programs generally count".
  (Added 2026-11-13: the last entry's own answer, "A closed list of five", is wrong as well, since work program (iii)
  takes any program of employment and training a State or political subdivision operates or supervises that meets
  standards the Governor approves; the row carrying that entry quotes (iii) whole and says so in its Note; sizing
  review 2026-11-13; read in docs/domain/cms-2454-ifc/2026-11094.xml:3572.)
- L2-19, the source of `what-matters-most.md` section 5's verification guidance named as the preamble at 91 FR 33400,
  applied as that passage becomes a pointer. L8-19's auditable community service records go to increment 2.6a.
  (Corrected 2026-11-13: said "; and L8-19's auditable community service records, as a row."; the preamble makes
  them part of how the state verifies hours of community service, which increment 2.6a writes; sizing review
  2026-11-13; read in docs/domain/cms-2454-ifc/2026-11094.xml:1827 to :1829.)
- Pointers, once its rows carry every claim: in `rule-extract.md`, subsections 2.2, "Definitions", 2.3, "Enrollment
  status", and 2.4, "Less-than-half-time education hours"; in `what-matters-most.md`, section 5, "How the requirement
  is satisfied", except its subsection "Combination, and the income-to-hours proxy", which increment 2.5 points.
- Corrected in place where its rows say otherwise, and pointed in increment 2.5, which writes § 435.552(a)(6), (a)(7)
  and (e)(2): `rule-extract.md` subsections 2.1, "The seven pathways", and 2.5, "Combination of activities". This
  follows decision record 0006's rule that a passage becomes a pointer in the increment that writes the last row its
  claims need. The parameters of `rule-extract.md` section 10 on its paragraphs become State elections of its rows.
- The inherited rows notice-says-how-to-show-compliance and adverse-notice-names-both-failures rechecked for
  § 435.552's paragraphs in this topic, each given a dated `Corrected:` where a new row shows it says more or less than
  its source.

### Deliberately not

Income, § 435.552(a)(6), (a)(7), (e)(2), (f) and (g), with § 435.603 and the provisions outside part 435 that income
rests on, which increment 2.5 takes. How the state verifies hours, which increment 2.6 writes. Colorado's facts on how
hours are shown, which wait for increment 4.

### Why this shape

What counts comes after who is outside the requirement, in the order of HourKeep's screens: a school term, then the
pay stub's 80 hours, then logged hours. Income is split off into increment 2.5 because it rests on § 435.603 and six
provisions outside part 435 and carries 8 of the checklist's 28 errors; together the two would come to about 53 rows
by decision record 0006's figures.

### How you know it worked

- `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) and `/opt/homebrew/bin/python3 -m unittest discover -s
  tests` (3.14.6) both pass, each run as its own command.
- `scripts/check-corpus.py` exits 0 under both and prints its counts.
- `docs/review/work-service-programs-and-school.md` exists and the checker compares it.
- Each ledger finding this increment applies appears once in its Done entry, applied or rejected with a reason.
- A search of `docs/domain/` outside the stored sources and the research records finds each corrected claim's old
  wording only in its dated correction.
- The Done entry lists each paragraph in Delivers with the rows that carry it, or the reason it has none, and each
  claim of each passage pointed in `rule-extract.md` and `what-matters-most.md` with the row that now carries it.
- A fresh agent session is asked: "I take 6 credit hours at community college and work about 30 hours a month. Does
  that meet Medicaid's work requirement?" It runs, with no skill named, and a miss is handled, as in increment 2.1.
  Its answer says that whether 6 credit hours is half-time is for the school to determine, not a fixed count; that
  enrollment at least half-time meets the requirement for the month on its own; and that if enrollment is less than
  half-time, each credit hour counts as 3 hours a week, times 4.33 weeks, and those hours are added to the work hours
  toward 80. It leaves whether the person met the requirement to the agency, labeled Deferred. It cites by
  identifier the rows on § 435.552(a)(4), (c), (d)(1) and (e), and says which skills it loaded.

### Needs from you

The owner's go before it starts.

### Done, 2026-12-01

For the owner, a reading route. The rows where a wrong answer costs a person most, all in
`docs/domain/community-engagement-extract.md` under the topic's heading at line 7526, after 2.3b's rows. Lines are the
tree's after the hand fixes, by `grep -n`.

- The school rows a person with credit hours reaches: educational-program-at-least-half-time (line 7604),
  school-determines-enrollment-status (8488), half-time-student-as-the-institution-determines (8744),
  six-semester-hours-can-be-half-time-if-the-institution-says-so (9059), less-than-half-time-credit-hour-times-3-a-week
  (8583), weekly-education-hours-times-weeks-in-a-month (8611) and
  six-credit-hours-less-than-half-time-count-as-77-point-94-hours (9086).
- Combining activities: combination-of-activities-at-least-80-hours (7629),
  no-combining-school-hours-when-at-least-half-time (7652), the topic's one burdensome row,
  combination-of-activities-defined (8656), school-hours-combined-only-when-less-than-half-time (8679) and
  hours-added-together-for-the-total (8722).
- Work program (iii), work-program-state-employment-and-training (8299), quoted whole, whose kind takes any program of
  employment and training a State or political subdivision operates or supervises that meets standards the Governor
  approves. It corrects section 12's "closed list of five" (`what-matters-most.md:729`, and the heading at :367), which
  the plan's mark named.
- Community service: community-service-defined (7677), now State election no, and the preamble's reading of it,
  state-decides-which-activities-are-community-service (8872), State election yes with no default, both as the review
  settled them (R5-B1 with R4-2); court-ordered-or-other-mandated-service-counts (8929), which an open question holds
  up; and work-program-for-veterans-dol-or-va (8338), which another holds up.
- The Higher Education Act rows whose State elections the review changed to the State in which the institution is
  located (R4-1, FC-O-S4): educational-program-institution-of-higher-education (7782),
  institution-of-higher-education-five-conditions (7812) and institution-of-higher-education-also-includes (7869). The
  same finding put the source's own words for its State in educational-program-career-and-technical-education (7956),
  career-and-technical-education-defined (7982), recognized-postsecondary-credential-defined (8033),
  educational-program-high-school (8061) and high-school-defined (8087).
- The other rows the review changed in substance: non-credit-hour-programs-count-class-and-activity-hours (8630), whose
  Rule now opens with § 435.552(d)'s less-than-half-time condition (R1-1, FC-O-S3);
  institution-of-higher-education-five-conditions' Note on 20 U.S.C. 1091(d) (R1-5);
  community-service-organizations-include-501c3-and-others (7711), on 26 U.S.C. 508(c)(1) (R4-6);
  work-program-trade-act-section-236 (8254), on section 285 (R4-7, FC-O-N2); enrollment-begins-first-day-of-term (8516),
  enrollment-continues-through-vacation-and-recess (8537) and enrollment-ends-at-end-of-month-of-leaving (8561), each
  naming its open question (R4-8, R4-9, R4-15, FC-O-S1, FC-O-S2); unpaid-work-other-than-community-service (8196),
  likewise (FC-O-S2); educational-program-state-approved-high-school-equivalency (8123) and
  self-study-outside-a-state-approved-program-does-not-count (9007), which now say the rule does not name the State
  agency that approves (R4-14); and court-ordered-or-other-mandated-service-counts, whose diversion example is gone
  (R4-3).
- Outside the topic: caregiving-hours-below-80-count-as-unpaid-work (heading line 2736), its Note corrected, and the
  inherited rows notice-says-how-to-show-compliance (472) and adverse-notice-names-both-failures (763), each given a
  dated Corrected to its State election.

The six new open questions, in `docs/domain/open-questions.md`, each for CMS with no side picked:

- "Does a work program for veterans need the approval of the Secretary of Agriculture?" (line 690), the sources in
  conflict;
- "Does community service required by a mandate other than a court order count?" (719), the sources in conflict;
- "Does unpaid help given to a specific individual outside any organization, or through a group that is neither public
  nor nonprofit, count as unpaid work?" (737), the sources silent, from R4-4 as FC-O-B1 narrowed it;
- "Does the month in which a student's enrollment status begins partway count as a month of enrollment?" (765), the
  sources silent, from R4-8;
- "Does a student enrolled less than half-time before a school break count their credit hours in a break month?" (787),
  the sources silent, from R4-9;
- "By when must a student be registered for the next school term for their enrollment status to continue?" (811), the
  sources silent, from R4-15.

Built on the branch `corpus-2.4-work-service-programs-and-school`, off main at 408a28d, where 2.3b landed. The docket
check and the inventory ran on 2026-11-14 from 06:55 to about 07:04 UTC, from the branch
`corpus-2.3b-short-term-hardship` as the brief allowed; the build's eleven other steps on 2026-12-01 from 17:20 to about
18:51 UTC. Then the fresh-session test, six reviewers (18:53 to 19:26), a fix loop (19:28 to 20:19), two fix checks
(20:20 to about 20:32), hand fixes (20:42 to 20:50) and the fresh-session test again (20:51 to 20:59), all UTC.

Against "How you know it worked", as observed on the tree after the hand fixes:

- Tests. After the hand fixes, `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) ran 385 tests, OK, in 170.8 s,
  and `/opt/homebrew/bin/python3 -m unittest discover -s tests` (3.14.6) ran 385, OK, in 208.6 s; main has 384. Earlier
  runs: the build's, 384 each, OK, from 18:42:49 UTC (193.5 s) and 18:46:23 UTC (200.1 s); the fix loop's, 385 each, OK,
  in 159.6 s and 200.4 s, between 20:12 and 20:19 UTC.
- The test diff, by `git diff main`: 14 cases in `test_links_each_kind_of_part_and_leaves_the_rest_as_text`, 13 from the
  build (10 for titles 7, 20, 29 and 19, 3 for titles 17, 120 and 129) and R2-7's `("34 CFR 668.2(b)", "34 CFR
  668.2(b)")`; 4 fixture entries; and R2-6's method
  `test_a_usc_section_stored_in_two_editions_links_to_the_one_last_in_path_order`. The file has 40 test methods, 39 on
  main; `CitationLinkTest` has 8. Written first: with the old pattern, 3 subtests of one of its 7 tests failed, the
  three linking cases (R2-2 corrected the draft's "15 new cases" and "3 of its 7 tests"). R2-7's case failed with 34 in
  `CFR_PART`, R2-6's under a `break` making the first match win; the code was restored byte for byte by `shasum`.
- The checker. At 21:04:22 UTC, `scripts/check-corpus.py` under `/usr/bin/python3` (3.9.6) and
  `/opt/homebrew/bin/python3` (3.14.6) each printed "Checked 318 rows (1 say Verified: no, 0 verified by a person), 112
  sources, 10 state facts (2 marked not published), 0 warnings, 318 skill items." and exited 0. Main gives 259 rows, 95
  sources and 259 skill items. At the build it gave 318 rows and 109 sources; the fix loop added 3 sources.
- The review page. `docs/review/work-service-programs-and-school.md` is 666 lines by `wc -l`, written by
  `scripts/build-review-pages.py`, which wrote 8 pages; the landing page, `docs/review/README.md`, lists it at lines 22
  and 84. The checker compares it: reviewer 6 appended one line to it in a clone and the checker exited 1 with "the page
  differs from what scripts/build-review-pages.py makes; run it".
- Widths and dashes, by Python's `len` over the 3,373 lines the fix loop's checks item read and the hand fixes' lines:
  every line over 120 is of a kind main has in the same file, or on its review pages (Source fields, manifest values,
  the description, 3 rows of section 12, generated review pages, one heading). 4 added lines hold an em dash:
  `state-options.md:70`, inside R3-1's quote of the old words, and main's headings at `what-matters-most.md` :336, :349
  and :367.
- The ledger findings, the old-wording search, Delivers by paragraph and each pointed claim, below.
- The fresh-session test, the plan's question with no skill named: "I take 6 credit hours at community college and work
  about 30 hours a month. Does that meet Medicaid's work requirement?" Each run was `agent://wf-coder`, at effort high
  before the review and effort max after the hand fixes, the level the orchestrator's session passed on. The
  orchestrator read each session's log for what it loaded and read and for its answer. No run changed the tree.
  - Before, from 18:51:50 UTC on the build's tree. GPT-5.6 Sol (18 s) loaded `hhs-benefits` and
    `medicaid-community-engagement`, read the topic file, read no row, and opened "**Conditional:** The result depends
    on how your community college classifies 6 credit hours." It gave half-time enrollment as meeting the month by
    itself, and below half-time "6 credits × 3 hours × 4.33 weeks = 77.94 hours", plus 30 work hours, 107.94; labeled
    the agency's decision Deferred; cited 7 rows, those on (a)(4), (c), (d)(1) and (e) among them; and named its skills.
    Claude Opus 5.5 (53 s) loaded the same skills, read the topic file and part of `hhs-benefits`, read no row, and
    opened "Your state's Medicaid agency makes that decision, not me." It gave both ways, the school's call labeled
    Deferred, the 77.94 and 107.94 labeled Computed, the hours the agency counts Deferred, the months labeled
    Conditional, and the rules on breaks. It cited 13 rows by the record of the run, which names 12, Sol's 7 among them.
  - After, from 20:51:47 UTC on the tree after the hand fixes. Sol (43 s) read the topic file and no row, opened "There
    are two possible paths under the federal rule", labeled the half-time path Conditional, the 77.94 Computed, the
    combined 107.94 Conditional and the agency's determination Deferred, and cited the same 7 rows. Opus (7 min 5 s)
    looked up its rows in the extract, the open questions and the rule's XML, labeled the agency's part Deferred and the
    combined hours Conditional, said CMS has not said by when a student must register or whether a less than half-time
    student's credit hours count in a break month, giving the person that open question and not the row's inference, and
    cited 24 rows, each a row of the extract by script, among them 11 of the 12 named before,
    combination-of-activities-defined no longer among them. It added the income route, $580 a month, saying no row
    carries income yet.
  - Against the plan's expected answer, each run met every element: the school decides half-time; at least half-time
    meets the month alone; below half-time, 3 hours a week a credit hour times 4.33, added to the work hours toward 80;
    the agency's call labeled Deferred; rows on § 435.552(a)(4), (c), (d)(1) and (e); and its skills named. No run said
    the requirement starts with coverage on or after 2027-01-01, and neither Sol run said the month must be one the
    State reviews. Under the owner's call in the plan's Standing constraints each miss is recorded and the skill was not
    tuned toward the plan's answer.
  - The overbroad answer, named for the owner as R4-18 decided: Opus before the review listed among those excluded
    "veterans" and "people in SNAP households". The rows exclude a veteran with a disability rated as total and a SNAP
    household member who is not exempt from SNAP's work requirements. The words come from the skill's description, which
    the owner approved and increment 5 finishes, so they are recorded for increment 5 with the earlier weak answers.
    After the fixes Opus gave the rows' narrower terms, "a veteran the VA rates 100 percent disabled" and "someone in a
    household that gets SNAP who isn't exempt from SNAP's work rules"; the skill was not changed for that, and the
    change may come from the effort level or from its reading the rows.

The docket and watch-list checks, before any row (decision record 0007). Each RECAP query ran through `/usr/bin/python3
.agents/docket-check/recap.py` with the arguments below, a helper that holds an API token and sends the query string to
CourtListener's v4 search API, type `r`. Without the token, the same query string can be repeated at
`https://www.courtlistener.com/feed/search/?type=r&q=<query>`, which caps results at 20, as reviewer 6 did. RECAP holds
only entries somebody bought or the court's feed sent, so each search has a control that finds entries known to exist;
PACER was not read. On 2026-11-14, times UTC:

- Massachusetts v. Oz, D. Mass. 1:26-cv-12962, docket_id 73546826: 06:55:16, `entries 'docket_id:73546826 AND
  entry_number:[152 TO 999]' 60`, none; 06:55:34, `entries 'docket_id:73546826 AND entry_date_filed:[2026-11-07 TO *]'
  60`, none; control 06:55:21, `entries 'docket_id:73546826 AND entry_number:[147 TO 151]' 60`, entries 147 to 151,
  entry 150 still reading "Redaction Request due 11/27/2026. Redacted Transcript Deadline set for 12/7/2026".
- Taylor v. Kennedy, Jr., D. Md. 1:26-cv-03705, docket_id 74813673: 06:55:39, `entries 'docket_id:74813673 AND
  entry_number:[75 TO 999]' 60`, none; 06:55:43, `entries 'docket_id:74813673 AND entry_date_filed:[2026-11-04 TO *]'
  60`, none; control 06:55:48, `entries 'docket_id:74813673 AND entry_number:[70 TO 74]' 60`, entries 70 to 74.
- The First Circuit: 06:56:22, `dockets 'court_id:ca1 AND (caseName:(Massachusetts AND Oz) OR caseName:(Taylor AND
  Kennedy))'`, count 0; 06:57:16, `dockets 'court_id:ca1 AND caseName:Oz'`, count 0; 06:57:20, `dockets 'court_id:ca1
  AND dateFiled:[2026-10-29 TO *]'`, count 3, neither case; control 06:57:25, `dockets 'court_id:ca1 AND
  caseName:"Commonwealth of Massachusetts v. Kennedy"'`, count 1, 25-1612. Two broader searches, `dockets 'court_id:ca1
  AND "community engagement"'` (06:56:27, count 22) and `dockets 'court_id:ca1 AND caseName:Massachusetts'` (06:57:02,
  count 53), showed neither case in their first 20 results.
- The Federal Register's API, 06:57:40, `documents.json` from 2026-11-14 for CMS, the Food and Nutrition Service and the
  Department of Labor: count 0 each, a Saturday; control, CMS from 2026-11-10, count 5. Public inspection, 06:57:48: 108
  documents, CMS's being 2026-23237, the matching program, and two moratoria; none on CMS-2454-IFC.
- medicaid.gov's community engagement page, 06:58:25: 200, the same SHA-256 as 2.3b's copy of 03:07:33, latest posting
  11/13/2026. HCPF's page and FAQ, 06:58:25: "Published September 23, 2026" and "Updated September 21, 2026". None
  stored.

The recheck of 2026-12-01, before any source or row, after the orchestrator's check of 16:46 to 16:57 UTC in 2.3b's Done
entry, with the same helper, times UTC:

- Massachusetts v. Oz: 17:20:33, `entries 'docket_id:73546826 AND entry_number:[152 TO 999]' 60`, none; 17:20:55,
  `entries 'docket_id:73546826 AND entry_date_filed:[2026-11-07 TO *]' 60`, none; control 17:21:03, `entries
  'docket_id:73546826 AND entry_number:[149 TO 151]' 60`, entries 149 to 151.
- Taylor v. Kennedy: 17:21:09, `entries 'docket_id:74813673 AND entry_number:[84 TO 999]' 60`, none; 17:21:15, `entries
  'docket_id:74813673 AND entry_date_filed:[2026-11-18 TO *]' 60`, none; control 17:21:19, `entries 'docket_id:74813673
  AND entry_number:[82 TO 83]' 60`, entries 82 and 83.
- The First Circuit: 17:21:54, `dockets 'court_id:ca1 AND caseName:(Massachusetts AND Oz)'`, count 0; 17:22:29, `dockets
  'court_id:ca1 AND caseName:(Taylor AND Kennedy)'`, count 0; controls 17:22:34, `dockets 'court_id:ca1 AND
  dateFiled:[2026-11-14 TO *]'`, count 10, neither case, and 17:22:39, `dockets 'court_id:mad AND
  caseName:(Massachusetts AND Oz)'`, count 1, docket 73546826.
- The Federal Register's API, 17:23:19, from 2026-12-01 for CMS, the Food and Nutrition Service, Labor, Education and
  the IRS: count 0 each; controls, CMS from 2026-11-24, count 4, and every agency on 2026-12-01, count 45; the term
  `"community engagement" medicaid` from 2026-11-14, count 1, 2026-23237. Public inspection, 17:23:20: 70 documents,
  none from CMS, the Food and Nutrition Service, Education or the IRS, and nothing on CMS-2454-IFC.
- medicaid.gov's page, 17:23:42: 200, a new hash, its text with tags, scripts and styles stripped identical to
  2026-11-14's copy, latest posting still 11/13/2026. HCPF, 17:23:42: "Published November 18, 2026" and "Updated
  November 18, 2026", as 2.3b found. None stored.

Reviewer 6 repeated these through the public feed, 19:19:28 to 19:21:13 UTC, each 200: Massachusetts v. Oz, entries 152
on and filed 2026-11-07 on, none, controls 149 to 151 and 147 to 151 as before; Taylor v. Kennedy, 84 on and filed
2026-11-18 on, none, controls 82 to 83, 75 on (entries 75 to 83) and 70 to 74; the First Circuit by
`caseName:(Massachusetts AND Oz)`, `caseName:(Taylor AND Kennedy)` and `caseName:Oz`, none, and since 2026-11-14, 20
entries, the feed's cap, on 10 dockets, neither case. The Federal Register at 19:21:58 to 19:22:00, HCPF at 19:22:08 and
medicaid.gov at 19:22:26 gave the recheck's results, the page's SHA-256 beginning b73b30e591226e39. The helper's
`dockets` counts of 2026-11-14 (3, 22, 53 and 1) cannot be repeated as counts through the feed, which returns entries.

The outcome under increment 2.1's rule: no notice of appeal, Rule 59(e) motion, request to stay or order in either case,
and no First Circuit docket, so the build went ahead. No dated watch item fell between the checks. § 435.552's
paragraphs are not ones either suit challenges by the skill's watch list. One watch item changed, with a dated
Corrected: the matching program between CMS and the Department of Education's Federal Student Aid, 2026-23237, read at
17:24:31 UTC from federalregister.gov's full text and not stored, now names the rows on verification that increment 2.6b
writes alone, since the match reports an enrollment status that the school determines under 42 CFR 435.552(c),
school-determines-enrollment-status. Under decision record 0015 it gets no row, stored copy or Note here: no paragraph
of § 435.552 names it, it postdates the rule, and it is a data source for verification, which the plan's Deliberately
not gives to 2.6.

Before the commit the orchestrator ran the checks again, on 2026-12-01 from 21:01:47 to 21:06:03 UTC, with the same
helper and endpoints: Massachusetts v. Oz, entries 152 on and filed 2026-11-07 on, none, control 149 to 151; Taylor v.
Kennedy, entries 84 on, none, and filed 2026-11-18 on, none at the second try after the first timed out, control 82 and
83; the First Circuit by `caseName:(Massachusetts AND Oz)`, count 0, with controls since 2026-11-14, count 10, and the
district docket, count 1. The Federal Register's API from 2026-12-01 for CMS, the Food and Nutrition Service and the
IRS, count 0 each, and the term from 2026-11-25, count 0, with controls the term from 2026-11-01, count 4, and CMS from
2026-11-24, count 4; public inspection, 70 documents, none from those agencies. medicaid.gov's page, 200, 18,295 bytes,
latest posting 11/13/2026; HCPF's two pages, each dated November 18, 2026. Nothing new, so no stop under decision record
0007, and the watch list needed no change.

The sources stored, 17 new entries in `docs/domain/sources/MANIFEST.json`, 112 by Python's `len` of its `sources` list
against 95 on main; no old entry changed. Each entry records the command, the size and the SHA-256, and the checker
checks every hash. The fetch times, UTC on 2026-12-01:

- GovInfo's United States Code, 2024 edition, current through 2025-01-06, each in `docs/domain/sources/govinfo/` and
  named `<title>-usc-<section>-2024-edition-2026-12-01.html`: 20 U.S.C. 1001, 1003, 1091, 2302 and 7801 (17:28:22), 29
  U.S.C. 3102, 3111 and 3152, 7 U.S.C. 2015 and 26 U.S.C. 501 (17:28:23), and 19 U.S.C. 2296 (17:28:24). GovInfo's link
  service answered 400 for 7 U.S.C. 2015, so its content address was fetched directly, as its note says.
- `govinfo/7-usc-2015-2025-edition-2026-12-01.html` (17:29:15), the 2025 edition, current through 2026-01-23, which
  carries Public Law 119-21. The 2025 address of every other section redirected to GovInfo's error page. A text
  comparison of the two editions found (d) and (o)(1) unchanged.
- eCFR's versioner as of 2026-11-27, title 34's date in `titles.json`: `ecfr/2026-11-27/34-cfr-668.2.xml` and
  `34-cfr-600.2.xml` (17:28:33).
- Stored by the fix loop: `govinfo/26-usc-508-2024-edition-2026-12-01.html` (19:30:20), for R4-6;
  `govinfo/19-usc-2271-2024-edition-2026-12-01.html` (19:30:20), for R4-7; and
  `govinfo/19-usc-chapter-12-subchapter-ii-part-2-2024-edition-2026-12-01.html` (19:31:23), the page holding the notes
  preceding section 2271, among them section 285 of Pub. L. 93-618, which the 2271 page points to.

Eight GovInfo files had a sizing copy of 2026-11-13, each byte-identical by `cmp`: 19 U.S.C. 2296, 20 U.S.C. 1001, 2302
and 7801, 26 U.S.C. 501, 29 U.S.C. 3102 and 3111, and the 2024 edition of 7 U.S.C. 2015. 20 U.S.C. 1003 and 1091 and 29
U.S.C. 3152 had none (R6-2 corrected the draft's nine). The 2025 edition, the eCFR copies and the fix loop's three were
not compared with any. No `.gitattributes` line was added, since `docs/domain/sources/** -text` covers them. Not stored,
cited by address in Notes: 7 CFR 273.5, 273.7 and 273.24, 45 CFR 261.2, GEN-11-06, Adler (2020), the TANF Work
Verification Plan Guide and the other documents of the preamble's footnotes 30, 31, 34, 35, 38 and 39; named in Notes
and not stored: 20 U.S.C. 6311(b)(1) and 7221i, 7 U.S.C. 2012 and the Fair Labor Standards Act.

The ledger findings. A case-insensitive search of `docs/domain/research/2026-10-16-policy/ledger.md` with `grep -n -i -E
'435\.552|credit.hour|half.time|community service|work program'` finds 6 lines, 5 findings:

- L2-14 (ledger.md:92), the renew-info pages' "earning at least $580": left to increment 2.5, since the $580 test is §
  435.552(f)(2), which 2.5 writes (R3-3).
- L4-20 (:107), the household reading of $580: left to increment 2.5, for the same reason (R3-3).
- L5-8 (:114), Colorado's credit-hour conversion rounded up to whole hours and job search in a State program capped at
  39 hours a month: left to increment 4, which the plan gives the two facts on this topic's rows
  weekly-education-hours-times-weeks-in-a-month and work-program-state-employment-and-training (`delivery-plan.md:5164`
  to `:5168`) (R6-3).
- L5-19 (:119), the Spanish letter's rendering of "at least halftime": not applied. It is about a Colorado letter, no
  row of this topic carries or cites it, by `grep` of the extract and the inventory, and the plan names it nowhere.
- L8-19 (:127 and :169), whose auditable community service records the plan's mark of 2026-11-13 sends to increment
  2.6a, since the preamble makes them part of how the State verifies hours (`2026-11094.xml:1827` to `:1829`).

The plan also names L2-19 (ledger.md:47), which the search does not reach: applied. `what-matters-most.md` section 5's
sentence "CMS's verification guidance adds the organization's name and address and the contact's phone or email." is
corrected in place, with its date, to name the interim final rule's preamble on 91 FR 33400 and keep to its words (now
:361 to :365, read in `2026-11094.xml:1829`). The ledger cites line 277; it stood at line 360 on main. No row carries
it: it is verification, increment 2.6a's.

Section 12's 8 entries (`what-matters-most.md:722` to `:729` now), each quoted exactly in the Note of the rows below, 23
rows by a Python count of the topic's rows whose Note says "section 12 lists the error":

- "Work means paid employment": work-for-money, work-for-goods-or-services and unpaid-work-other-than-community-service.
- "Unpaid internships don't count": unpaid-internships-and-job-trial-periods-are-work.
- "Each activity needs 80 hours": combination-of-activities-at-least-80-hours, combination-of-activities-defined and
  hours-added-together-for-the-total.
- "Half-time school contributes hours toward 80": educational-program-at-least-half-time,
  no-combining-school-hours-when-at-least-half-time and school-hours-combined-only-when-less-than-half-time.
- "6 credit hours is half-time": school-determines-enrollment-status,
  six-semester-hours-can-be-half-time-if-the-institution-says-so and
  six-credit-hours-less-than-half-time-count-as-77-point-94-hours.
- "Community service must be a 501(c)(3)": community-service-organizations-include-501c3-and-others and
  state-may-not-limit-community-service-to-501c3-organizations.
- "Court-ordered service doesn't count": community-service-defined and court-ordered-or-other-mandated-service-counts,
  whose Note keeps the open question on other mandates.
- "Job training programs generally count": work-program-wioa-title-i, work-program-trade-act-section-236,
  work-program-state-employment-and-training, work-program-for-veterans-dol-or-va, work-program-workforce-partnership
  and provider-run-programs-and-medicaid-supported-employment-are-not-work-programs. The entry's own correction, "A
  closed list of five", was wrong as well, and work-program-state-employment-and-training says so, in the past tense
  since R2-3: "Until its correction of 2026-12-01, section 12's own correction called the five a closed list, which was
  wrong as well, since this kind takes programs by what they are and not by name" (`2026-11094.xml:3572`). The
  provider-run row's Note says, likewise in the past tense, that the correction's second sentence said more than the
  passage, which leaves out a provider's program only when it does not qualify as one a State operates or supervises
  (:482).

Three of section 12's cells were corrected in place, each dated: the 80-hours entry's Cite, "§ 435.552(a)(5), (e)(1)" to
"(a)(5), (e), (e)(4)" (:724); the 6 credit hours entry's correction, which now says 6 semester hours can be half-time if
the school says so and convert to 77.94 hours only if it says less than half-time (:726, read in :574 and :576); and the
job training entry's "A **closed list of five**. Health-provider-run and Medicaid supported employment do **not**", now
the five kinds with the third open and the words of :482 (:729). The other five entries' Cites were checked against the
rows and left.

Delivers, paragraph by paragraph. The increment adds 59 rows, by the 59 `+### ` lines and 0 `-### ` lines of `git diff
main` on the extract, taking it from 259 to 318. By a Python count of the topic's fields: Tier regulation 35, statute 9
and preamble 15; State election yes 17 and no 42 (18 and 41 at the build, before R5-B1 gave community-service-defined
no); Error direction dangerous 58 and burdensome 1. The plan's "about 26" was decision record 0006's inference and the
sizing's mark about 31 to 38; the inventory counted 64 candidates, at 0015's limit of 64 and not past it, and the build
folded 5. The fix loop added no row. Regulation rows cite 91 FR 33470, and (d)(2) 91 FR 33470-33471 and (e) 91 FR 33471
(page markers at `2026-11094.xml:3493` and `:3593`).

- (a), its opening words: one-or-more-ways-meets-the-requirement-for-a-month, with the preamble's
  state-must-offer-every-way-to-meet-the-requirement (:434).
- (a)(1) to (a)(4): work-at-least-80-hours, community-service-at-least-80-hours, work-program-at-least-80-hours and
  educational-program-at-least-half-time.
- (a)(5): combination-of-activities-at-least-80-hours, its first clause, and
  no-combining-school-hours-when-at-least-half-time, its "however" clause.
- (a)(6) and (a)(7): none, increment 2.5's, as Delivers says.
- (b), community service: community-service-defined, with (b)'s opening words; (i)
  community-service-organizations-include-501c3-and-others; (ii)
  community-service-organization-oversees-no-partisan-purpose and
  community-service-organization-tracks-type-dates-hours-and-contact; with the preamble's
  community-service-only-through-an-organization (:471), state-decides-which-activities-are-community-service (:477),
  state-may-not-limit-community-service-to-501c3-organizations (:478) and court-ordered-or-other-mandated-service-counts
  (:479).
- (b), educational program: (i) educational-program-institution-of-higher-education, (ii)
  educational-program-career-and-technical-education, (iii) educational-program-high-school and (iv)
  educational-program-state-approved-high-school-equivalency, with the preamble's
  self-study-outside-a-state-approved-program-does-not-count (:510).
- (b), work: (i) work-for-money, (ii) work-for-goods-or-services and (iii) unpaid-work-other-than-community-service,
  with the preamble's self-employment-and-independent-contracting-are-work (:436) and
  unpaid-internships-and-job-trial-periods-are-work (:442).
- (b), work program: (i) work-program-wioa-title-i, (ii) work-program-trade-act-section-236, (iii)
  work-program-state-employment-and-training, quoted whole, (iv) work-program-for-veterans-dol-or-va and (v)
  work-program-workforce-partnership, with the preamble's
  provider-run-programs-and-medicaid-supported-employment-are-not-work-programs (:482) and
  unemployment-insurance-job-search-counts-when-consistent-with-a-work-program (:497).
- (c): school-determines-enrollment-status, (c)(1) enrollment-begins-first-day-of-term, (c)(2)
  enrollment-continues-through-vacation-and-recess and (c)(3) enrollment-ends-at-end-of-month-of-leaving, with the
  preamble's school-break-keeps-the-status-before-the-break (:525) and
  six-semester-hours-can-be-half-time-if-the-institution-says-so (:574).
- (d): less-than-half-time-credit-hour-times-3-a-week, for (d), (d)(1) and (d)(1)(i);
  weekly-education-hours-times-weeks-in-a-month, (d)(1)(ii); non-credit-hour-programs-count-class-and-activity-hours,
  cited since FC-O-S3 as (d) and (d)(2); with the preamble's
  six-credit-hours-less-than-half-time-count-as-77-point-94-hours (:576) and
  non-credit-programs-count-hands-on-lab-and-clinical-hours (:582).
- (e): combination-of-activities-defined, its opening words; (e)(1) school-hours-combined-only-when-less-than-half-time;
  (e)(3) less-than-half-time-hours-calculated-under-d; (e)(4) hours-added-together-for-the-total; with the preamble's
  state-may-stop-counting-once-80-hours-are-shown (:628). (e)(2): none, increment 2.5's.
- Stored sources: the 17 above, under 0015, as the next list says.
- The topic file `.kiro/skills/medicaid-community-engagement/references/work-service-programs-and-school.md`, 361 lines
  by `wc -l` (340 at the build), under decision record 0016's 800, its first line `# Work, community service, work
  programs and school`, with 59 rule items by `grep -c '^- '` in 8 `##` groups, and group prose for the two conflicts,
  each picking no side. `SKILL.md` gains the description's clause "; what counts, such as 80 hours of work,
  volunteering, training or school", the description 923 characters by Python's `len` (850 on main), and a fifth Topics
  item, 28 words after its colon by Python's `split`. `SKILL.md` is 3,500 words by `wc -w`, 3,400 on main, past the
  Formats' target of about 1,500, which the plan's standing constraint allows until increment 5 (R6-6). The skill holds
  318 rule items by the checker, one for each row.
- The review page `docs/review/work-service-programs-and-school.md`, 666 lines, listed on the landing page, with 20
  start-here rows under the key `work-service-programs-and-school` in `scripts/review_pages/constants.py`, an
  orientation of 4 paragraphs and its 2 open questions.
- `USC_PART` in `scripts/review_pages/constants.py` extended to titles 7, 20 and 29, with the 14 cases and one method
  above; `docs/epics/0001-policy-corpus/design.md` names the titles at line 591 and, since R2-6, says at :594 to :596
  that where the manifest holds more than one edition of a section, the one last in its path order is linked.

What each paragraph brings in, and how decision record 0015 handled it. The plan's mark named 5 rows (20 U.S.C. 1001(a)
and (b), 2302(5), 7801(28) with (45), and 7 U.S.C. 2015(d)(4)(N)); the inventory found 4 more from those definitions'
own defined terms, and the preamble rests a reading on one regulation.

- (b)'s educational program (i) brings in Higher Education Act section 101, 20 U.S.C. 1001: rowed as
  institution-of-higher-education-five-conditions, (a), every "and" kept, and
  institution-of-higher-education-also-includes, (b). Their terms: 1003(13), "nonprofit", rowed as
  nonprofit-institution-under-the-higher-education-act, since a for-profit school fails 1001(a)(4); 1003(21), "State",
  rowed as state-under-the-higher-education-act, since a school outside those places is not an institution under 1001.
  Cited in Notes: 1001(c), the list of recognized accrediting agencies, a fact the Department of Education publishes
  (0015's second exception); and 1003(16) and (17).
- 20 U.S.C. 1091(d), which 1001(a)(1) names ("or persons who meet the requirements of section 1091(d)", 1001 :20), as
  R1-5 decided: no row. Its standards are an examination "approved by the Secretary" with a score "specified by the
  Secretary" ((A)(i), 1091 :64), a State's process the Secretary may disapprove ((A)(ii), :65), the institution's own
  determination after 6 credit hours ((A)(iii), :66) and home schooling under State law ((B), :68), with (d)(2)'s
  eligible career pathway program (:70 to :77). So whether an institution meets 1001(a)(1) is a fact the institution,
  the Secretary and the State hold, stored and cited in a Note under 0015's second exception, as 2.3b did for its part
  440 definitions; the Note of institution-of-higher-education-five-conditions says so (extract :7853 to :7862), a
  judgment call under 0015, in place of the draft's premise that 1091(d) "bears on whom the institution admits".
- (ii) brings in Perkins Act section 3(5), 20 U.S.C. 2302(5): rowed as career-and-technical-education-defined, (A) to
  (D). Its term "recognized postsecondary credential", 2302(43), which gives 29 U.S.C. 3102(52)'s meaning: rowed as
  recognized-postsecondary-credential-defined. Left out under 0015's first exception: the terms after "may include", "or
  other" and "to the extent practicable", which cannot exclude a program. Cited in Notes: the challenging State academic
  standards of 20 U.S.C. 6311(b)(1), and 2302(49) and 3102(56), "State".
- (iii) brings in ESEA section 8101(28), with (45), which it uses: rowed as high-school-defined. Cited in Notes:
  7221i(2)'s charter school, which "including" cannot narrow, and 7801(48); 7801 defines no "nonprofit", so the row's
  Note reads it in its ordinary meaning, an inference.
- Work program (i), WIOA title I, and (ii), Trade Act section 236: cited in Notes as the programs' own authorities, 29
  U.S.C. 3111 and 19 U.S.C. 2296 stored. The Trade Act Note quotes 2296's Termination Date note whole (:238, R4-7), says
  what section 285 provides (part page :115 to :118, :126, :127, :63 and :64), marks as an inference that a worker
  certified by 2022-06-30 keeps training, and says the 2271 page ends the note "set out as notes preceding this
  section." (:118, FC-O-N2) without section 285. Whether a program runs is a fact the Department of Labor holds.
- (iii) names 7 U.S.C. 2015(d)(4), SNAP employment and training, as one such program: cited in its Note, stored.
- (iv), the Department of Labor's and Veterans Affairs' programs for veterans: no provision named. The statute's 7
  U.S.C. 2015(o)(1)(D) asks for the Secretary's approval, which the regulation drops: the open question.
- (v) brings in 7 U.S.C. 2015(d)(4)(N): rowed as workforce-partnership-certification, (N)(i), and its definition,
  (d)(4)(B)(ii), as workforce-partnership-defined. Left out under 0015's first exception: (N)(ii) to (v), none of which
  changes whether a person's participation counts. Cited in Notes: (N)(iii)(I)(aa)'s list of certified partnerships, a
  fact the State agency holds; 29 U.S.C. 3152(d)'s list of eligible training providers, a list the State publishes;
  (N)(v)(IV), for 2.6a; the Fair Labor Standards Act, not stored.
- Community service (i) names 26 U.S.C. 501(c)(3): quoted in its row's Note from 501's line 33. Since R4-6 the Note says
  whether an organization is described in 501(c)(3) is a fact about the organization, which 26 U.S.C. 508(c)(1) does not
  make turn on notice to the Secretary for churches and for organizations whose gross receipts are normally not more
  than $5,000 (508 :20, :21 and :27 to :29). TANF's 45 CFR 261.2(h), the model the preamble names, is cited by address.
- The preamble rests its reading that 6 semester hours could be half-time on 34 CFR 668.2(b), "as determined by the
  institution" (:574): rowed as half-time-student-as-the-institution-determines, cited since R1-2 as "34 CFR 668.2(b);
  eCFR 2026-11-27", under the owner's call on guidance the preamble rests a reading on. 34 CFR 600.2's credit hour is
  quoted in the Note of less-than-half-time-credit-hour-times-3-a-week.
- Inside the rule, each another increment's under 0015's third exception: § 435.551, applicable individual, 2.1's
  applicable-individual-defined; § 435.556, the months reviewed, 2.7a's; § 435.554's family caregiver, 2.1's
  caregiving-hours-below-80-count-as-unpaid-work; the preamble's verification discussion, II.I.6, 2.6a's; outreach
  naming the work programs, SSA 1902(xx)(8)(A)(i), 2.8's. The statute under § 435.552, SSA 1902(xx)(2) and (9), stays
  with increment 3 and is quoted in Notes.

The preamble's 20 candidate rows: 15 written, 5 folded into the regulation row each would restate, its passage quoted
there: in-kind pay such as reduced rent (:440) into work-for-goods-or-services; community service counted apart from
work (:462) into unpaid-work-other-than-community-service; embedded training (:475) into community-service-defined; the
status the school reports (:523) into school-determines-enrollment-status; and one credit hour as 12.99 hours a month
(:533) into weekly-education-hours-times-weeks-in-a-month.

The new open questions, 37 in `docs/domain/open-questions.md` against 31 on main by `grep -c '^### '`, each Who can
answer CMS and Raised 2026-12-01, each heading with one blank line on either side since R2-4:

- :690, veterans, raised by work-program-for-veterans-dol-or-va; since R4-13 it names, picking no side, the reading that
  the regulation's second sentence supplies the approval the statute names;
- :719, other mandates, raised by court-ordered-or-other-mandated-service-counts and community-service-defined;
- :737, unpaid help, raised by unpaid-work-other-than-community-service,
  unpaid-internships-and-job-trial-periods-are-work and community-service-defined, narrowed by FC-O-B1 since :442
  settles unpaid work for an individual or private entity, such as an internship at a private office;
- :765, the partial month, raised by enrollment-begins-first-day-of-term and educational-program-at-least-half-time;
- :787, the break month, raised by enrollment-continues-through-vacation-and-recess and
  less-than-half-time-credit-hour-times-3-a-week;
- :811, registration, raised by enrollment-ends-at-end-of-month-of-leaving,
  enrollment-continues-through-vacation-and-recess and school-break-keeps-the-status-before-the-break.

The four silent ones came from the fix loop after the preamble on § 435.552(c) (:518 to :531) settled none; each is
named in its first Raised row's item and, since FC-O-S2, that row's Note.

The passages pointed, in `docs/domain/cms-2454-ifc/`, each in the Formats' form "Now rows ... in
docs/domain/community-engagement-extract.md (2026-12-01).", its heading kept. By Python over the pointer lines,
`rule-extract.md` has 3 naming 47 identifiers and `what-matters-most.md` 5 naming 47, 45 distinct; every one is a `### `
heading of the extract. The 4 topic rows in no pointer, combination-of-activities-defined,
less-than-half-time-hours-calculated-under-d, hours-added-together-for-the-total and
state-may-stop-counting-once-80-hours-are-shown, wait for the passages on (e), which 2.5 points.

- `rule-extract.md` 2.2, "Definitions" (:120), to 35 rows: every row on § 435.552(b) and what it brings in, with
  self-employment-and-independent-contracting-are-work, unpaid-internships-and-job-trial-periods-are-work and 2.1's
  caregiving-hours-below-80-count-as-unpaid-work. 2.3, "Enrollment status" (:153), to 7: the four rows on (c),
  school-break-keeps-the-status-before-the-break, six-semester-hours-can-be-half-time-if-the-institution-says-so and
  half-time-student-as-the-institution-determines. 2.4, "Less-than-half-time education hours" (:165), to 5: the three
  rows on (d), six-credit-hours-less-than-half-time-count-as-77-point-94-hours and
  non-credit-programs-count-hands-on-lab-and-clinical-hours.
- `what-matters-most.md` section 5's opening (:323) to 8: one-or-more-ways-meets-the-requirement-for-a-month,
  state-must-offer-every-way-to-meet-the-requirement, the five rows on (a)(1) to (a)(5) and
  no-combining-school-hours-when-at-least-half-time. "Work is far broader than a paycheck" (:338) to 6; "Community
  service has a record schema" (:351) to 8; the work program subsection (:372) to 9; "Education: half-time is a cliff"
  (:384) to 16. Not pointed: "Combination, and the income-to-hours proxy", 2.5's. `rule-extract.md` 2.1 and 2.5 hold no
  claim the rows contradict, so neither changed; 2.5's "determined separately" is (e)(2), 2.5's.

Each pointed claim, with the row whose Rule carries it: the seven-way table's rows 1 to 5 and "all seven, no subset",
the rows on (a) with state-must-offer-every-way-to-meet-the-requirement; work's three kinds, work-for-money,
work-for-goods-or-services and unpaid-work-other-than-community-service; self-employment, business ownership and
independent contracting, self-employment-and-independent-contracting-are-work; unpaid internships and trial periods,
unpaid-internships-and-job-trial-periods-are-work; caregiving below the threshold,
caregiving-hours-below-80-count-as-unpaid-work; community service's definition, voluntary or court-ordered, and embedded
skills, community-service-defined and court-ordered-or-other-mandated-service-counts; the organization's oversight, the
partisan bar and tracking, community-service-organization-oversees-no-partisan-purpose and
community-service-organization-tracks-type-dates-hours-and-contact; 501(c)(3) "and other organizations", no restriction
to 501(c)(3), and local government, religious nonprofits and small providers,
community-service-organizations-include-501c3-and-others and
state-may-not-limit-community-service-to-501c3-organizations; the list of what does not count,
state-decides-which-activities-are-community-service, with "the partisan bar is regulatory text; the others are
preamble" carried by the two rows' tiers; the five work programs, SNAP employment and training, and job search as
subsidiary, the five work program rows, workforce-partnership-defined and workforce-partnership-certification;
provider-run programs and supported employment under 1915(c) and (i),
provider-run-programs-and-medicaid-supported-employment-are-not-work-programs; unemployment insurance job search,
unemployment-insurance-job-search-counts-when-consistent-with-a-work-program; the four educational programs, their
statutes, and high school's diploma and grade 12, the four educational-program rows and the Higher Education Act,
Perkins and ESEA definition rows; self-study, self-study-outside-a-state-approved-program-does-not-count; at least
half-time meets it with no hours and no combining, and less than half-time converts and combines,
educational-program-at-least-half-time, no-combining-school-hours-when-at-least-half-time and
school-hours-combined-only-when-less-than-half-time; enrollment status by the school, its start, breaks and end,
school-determines-enrollment-status and the three rows on (c)(1) to (c)(3); the formulas, and non-credit hours one for
one with the lab example, the rows on (d) and non-credit-programs-count-hands-on-lab-and-clinical-hours; and 6 credits
as 77.94 hours, six-credit-hours-less-than-half-time-count-as-77-point-94-hours.

Kept after the pointer, each with its mark. Added, carried only in a Note or not at all: in `rule-extract.md` 2.2,
work's "any combination" (:140, from `2026-11094.xml:1810`, no row), free or reduced rent for a property manager (:143,
:440, work-for-goods-or-services' Note) and "(GED)" with "a GED program offered at a community college" (:148, :3554 and
:510, Notes); in 2.3, the National Student Clearinghouse (:161, :523 and :1834, verification, 2.6's); in 2.4, the
Carnegie Unit, 1 hour plus 2, 4.33 as 52 divided by 12 (:171, :533 and :546), and the table of 1 to 6 credits (:184),
whose 12.99 is in a Note, 77.94 and 51.96 in Rules, and 25.98, 38.97 and 64.95 computed, the arithmetic checked. In
`what-matters-most.md` section 5: table rows 6 and 7, (a)(6) and (a)(7), 2.5's (:333); "any combination" (:343); reduced
rent (:346); the Carnegie Unit and "1 credit = 12.99 hrs · 3 credits = 38.97 hrs" (:396); "(GED)" (:400). Unverified, no
source found: "exactly the programs a Medicaid beneficiary is most likely to already be in" (:378 to :380). R5-S1, with
R4-17, replaced the bold labels and fragments this increment had rewritten with whole sentences carrying the same words
and marks (`rule-extract.md` :139, :142, :146 and :170; `what-matters-most.md` :397). Dropped with the pointer, where
the rows say otherwise: "Explicitly included, per the regulatory text", which the rows take from the preamble; "The
organization must ... not serve a partisan purpose", where the regulation puts the bar on the activity (:3542); "all
qualify" for local government, religious nonprofits and small providers, which the preamble gives as examples of
organizations that may not be 501(c)(3) (:478); "do not qualify" for health-provider programs and supported employment
(:482); "exactly five types", kept by the rows as five kinds.

Corrected in place, each dated: `what-matters-most.md`'s heading "Work program is a closed list of five", now "Work
program is one of five kinds" (:367, read in :3564 and :3572); section 12's three cells, above; L2-19's sentence, above;
the kept sentence "Without a contact who can confirm the hours, the evidence may not be accepted.", which the build had
marked Unverified, corrected from `2026-11094.xml:1829` to say the State must have a process to accept other information
sufficient, as the State determines, to verify community service participation (:357 to :361, R4-10 and FC-O-N1);
`state-options.md`'s schema comment, which called 4.33 "the Carnegie Unit", now saying the 3 comes from the Carnegie
Unit and the 4.33 is 52 weeks divided by 12 months, at 91 FR 33358, with its claim about the income-side multiplier gone
with the old words (:63 to :72, read in :533 and :546, R3-1 with R4-19); and, in the extract,
caregiving-hours-below-80-count-as-unpaid-work's Note, which said "§ 435.552(b), which defines work, has no row yet;
increment 2.4 takes it." and now names unpaid-work-other-than-community-service, with a Corrected field (:2757). The
Notes at extract lines 5597 and 6255 that call § 435.552 "increment 2.4's" were left, being still true (R6-1 corrected
the draft's 5579 and 6237, main's lines). `rule-extract.md` section 10's "Which activities qualify as community service,
435.552(b), State determines" is the State election of state-decides-which-activities-are-community-service; its
"Income-to-hours proxy" and "Federal minimum wage" are 2.5's.

The old-wording search, at 21:02:48 UTC, `git grep -i -F --untracked -n` over `docs/domain` outside `sources/`,
`research/`, `cms-2454-ifc/2026-11094.*` and `hr1/119*`, and over `.kiro/skills`, `docs/review` and `scripts`, one
search for each of "closed list of five", "list of five", "exactly five", "five types", "all qualify", "explicitly
included", "has no row yet; increment 2.4 takes it", "which defines work", "capture schema", "Health-provider-run",
"4.33 here is the Carnegie", "Without a contact who can confirm", "CMS's verification guidance adds", "(a)(5), (e)(1)",
"where it has not chosen, an activity counts", "diversion", "it legally authorizes" and "such State". Each corrected
claim's old words stand only in its dated correction, with three other hits: "Health-provider-run" in the provider-run
row's past-tense Note (:8979), "explicitly included" in `supporting-regs/README.md:184` on Alaska Natives, and "such
State" in two Source quotes; "capture schema" is the kept sentence the owner was left. A second search, `git grep -n -P
--untracked '552\((a|b|c|d|e)'` over `state-options.md`, `HR1-Impact-Summary.md`, `supporting-regs/README.md`, `states/`
and `open-questions.md`, the draft's pattern made runnable (R6-4), finds 14 lines: `state-options.md` 58, 60, 63, 100,
257, 258, 265 and 301, and `open-questions.md` 695, 721, 739, 767, 789 and 813. Line 63 is the corrected Carnegie
comment; 58, 100, 257, 265 and 301 are (a)(6) or (e)(2), 2.5's; 60 and 258 give 80 hours as § 435.552(a)(1)-(3),
(5)-(7), which the rows do not contradict; the open-questions lines are this increment's.

The inherited rows, rechecked against § 435.552's paragraphs in this topic, the correction (`C1-2026-11094.xml:161` to
`:165`, `:178`, `:184` to `:186`) and the eCFR copy (`42-cfr-435.558.xml:22`, `:39`). notice-says-how-to-show-compliance
(line 472) restates (c)(1)(i)(B)'s "How to show the individual demonstrated community engagement under § 435.552" in the
paragraph's words, but its State election named the State's choices for (A) and (C) and none for (B), while the rows on
§ 435.552 show how a person shows community engagement turns on choices § 435.552 and what it brings in leave to the
State, such as which activities count as community service (:477) and the standards the Governor approves (:3572). Its
Corrected: the State election now points to the State election fields of the rows on § 435.552 and says what applies
where the State has not chosen is what those rows say. adverse-notice-names-both-failures (763), the same, for
(d)(2)(iii)(A)'s "satisfactory showing of compliance with the community engagement requirement under § 435.552"
(`C1-2026-11094.xml:185`), given the same Corrected. Neither row's item in `notices-and-fair-hearings.md` names a State
choice, so neither changed; the notices review page was rebuilt.

Deviations from the plan:

- 59 rows against Delivers' "about 26" and the sizing mark's about 31 to 38, from one row a numbered paragraph, the 4
  definitions the brought-in text uses, 34 CFR 668.2(b) and 15 preamble rows; and 6 open questions where the plan names
  none, 4 of them from the review.
- No `.gitattributes` line, where Delivers asks for one: `docs/domain/sources/** -text` covers every stored source.
- `USC_PART` also accepts title 29, since recognized-postsecondary-credential-defined cites 29 U.S.C. 3102(52). Title 19
  was not accepted and `CFR_PART` stays at 42, 28 and 44, so 19 U.S.C. 2296 and 34 CFR 668.2(b) stay text.
- Five stored sources the plan's mark does not name: the 2025 edition of 7 U.S.C. 2015, 34 CFR 600.2, and the fix loop's
  26 U.S.C. 508, 19 U.S.C. 2271 and the part page holding section 285.
- The Topics item is 28 words against the plan's about 25.
- A heading of `what-matters-most.md` corrected in place, two corrections of section 12's correction column beyond the
  plan's mark on "closed list of five", and `state-options.md`'s comment corrected, which the plan does not name.
- The orientation writes "half time", "full time" and "less than half time" without the rows' hyphen, because the
  generator refuses a lowercase hyphenated word that is not an identifier (`IDENTIFIER_SHAPED`,
  `scripts/corpus_check/constants.py:190`). Changing the check is the owner's call and was not made.
- The two inherited rows were given Corrected fields to their State election, not to their Rule or Note.

Still unverified:

- RECAP's coverage, PACER not read; Colorado's eDocket for 8.000, not read. The Federal Register's CMS filter misses
  2026-23237, which lists CMS only as a raw name, so its CMS counts may miss others like it.
- Any change to a title 19, 20, 26 or 29 section after 2025-01-06, for which GovInfo serves no 2025 edition; the two
  editions of 7 U.S.C. 2015 compared by text diff, not read in full; whether the part page's section 285 is the text in
  effect on 2014-01-01 that section 406(a)(7) names, and whether R4-7's training inference holds.
- Read only in part: 26 U.S.C. 501 at line 33; 34 CFR 668.2 at 38 and 135 to 162, 600.2 at 43 to 47; WIOA title I beyond
  3111; 3111's and 3152's amendment notes. Not read: the table image ER03JN26.019 (:579). Not stored or read: the
  documents listed with the sources as not stored, and the IRS's list of exempt organizations, not decided.
- Not searched: CMS guidance since the rule on which veterans' programs or mandates count; any State's choice of
  community service activities; whether section 236 training still runs; any stored source outside the rule's XML on the
  four silent open questions.
- The checker reads no Note quote or open-question Source quote (R2-8); the Opus fix check matched 33 Source quotes and
  188 path-and-line quotes by script, and the hand fixes' quote of the 2271 page's :118 was checked by eye. That the
  scripted reflows and rewraps changed no word was seen in the diff, not proved. That FC-O-S1's "covers in full" follows
  from anything beyond :3580's "begins on the first day of the school term".
- Whether "That is the capture schema", left bold, is a claim or a design remark; :342 and :345 of
  `what-matters-most.md`, fragments of R4-17's kind that no finding named, left for the owner.
- The review page and the pointers not viewed on GitHub, and the page's reading level not measured. The full suites were
  not run by this step; the last run is the hand fixes'. The record of Opus's run before the review says 13 rows and
  names 12. GovInfo's link service, which timed out for reviewer 6, was not repeated.

Judgment calls made without asking (decision record 0009), by step, for the owner to overrule:

- The docket checks: date-filed queries added for unnumbered entries; only the first 20 results of two broad First
  Circuit searches read; the IRS not queried on 2026-11-14; at the recheck, Taylor v. Kennedy's queries from entry 84
  and 2026-11-18, Education and the IRS added, medicaid.gov compared by stripped text; the matching program left to 2.6b
  with no Note on the rows on school.
- The inventory: one row a numbered paragraph, lead-in words folded into the first item's row, except (a)'s general rule
  and (e)'s opening words; 1003(13), 1003(21), 2302(43) with 3102(52), and (d)(4)(B)(ii) rowed as definitions the
  brought-in text uses; 7221i(2) a Note; 2302(5)'s terms after "may include", "or other" and "to the extent practicable"
  left out; 34 CFR 668.2(b) treated under the owner's call on guidance; the SNAP, TANF and Education models cited by
  address.
- The sources: the 2025 edition of 7 U.S.C. 2015 and 34 CFR 600.2 stored; 7221i not; `cited_url` the content address for
  GovInfo and "not recorded" for eCFR, as existing entries do; line references by `grep -n`. In the fix loop: the part
  page stored, which R4-7 did not name; R3-4 applied to the 6 entries the review pages link, not 12; the three new notes
  in the increment's form.
- The links: title 19 and 34 CFR not accepted; the fixture's real file names with example.gov addresses. In the fix
  loop: R2-6's case with its own two-entry manifest and 7 U.S.C. 2015(o)(2); the design clause's wording.
- The rows on (a) and community service: no-combining-school-hours-when-at-least-half-time burdensome, its Note's reason
  an inference; "Such enrollment meets § 435.552(a)(4) on its own", from (a)(4) and (a)(5) together; "Each is still a
  public or nonprofit organization" in the 501(c)(3) row, a definition's opening binding its items; the statute's (E)
  stated as a difference in a Note, not a conflict; community-service-defined's Recheck naming CMS guidance and state
  rule, kept after its election became no.
- The rows on school and work programs: State election yes on the higher education, career and technical education,
  credential, high school and equivalency rows, on work-program-state-employment-and-training and the workforce
  partnership rows; "sets no default" where no source gives one; inferences marked in
  institution-of-higher-education-also-includes ("in lieu of"), high-school-defined ("nonprofit"),
  state-under-the-higher-education-act and workforce-partnership-certification (20 hours a week); job search read as
  consistent with the statute; the statute's "includes" and the regulation's closed list read as consistent; no question
  on a participant's SNAP household; the Secretary in 7 U.S.C. 2015 read as Agriculture's from :482.
- The rows on (c), (d), (e) and the preamble: 5 preamble candidates folded; the half-time definition given whole and
  only the standard-term minimum of full-time; the Error directions of
  school-hours-combined-only-when-less-than-half-time, state-must-offer-every-way-to-meet-the-requirement and
  state-may-stop-counting-once-80-hours-are-shown; state-may-not-limit-community-service-to-501c3-organizations election
  no; school-break-keeps-the-status-before-the-break's example conclusion kept and its election from § 435.556(a)(1)
  (:3792); HourKeep's 2.06 labeled as not the preamble's; supported paid work sent to work-for-money; the other-mandates
  question raised as a conflict.
- The fix loop's rows: R1-1's Citation first left at (d)(2), which FC-O-S3 then changed; R4-1 applied also to
  educational-program-career-and-technical-education and to a Note's "the State's own law"; for 2302, 3102 and 7801 only
  the statute's words; the add and drop example and the inference sentence worded by the step; line 238 quoted in three
  pieces around its `&ndash;` entities; "notice to the Secretary" in 508's words; 11 Notes reflowed whole.
- The fix loop's open questions and items: R4-9 and R4-15 kept apart; R4-4 silent, not a conflict; R4-8's Raised and its
  :3700 contrast; titles and examples the step's own; R4-13's reading worded; each question named in the first Raised
  row's item only; R4-5's limit without numbers, for the checker's number rule; four items left as worded; R4-11's
  sentence opening "Section 435.552"; the GED sentences given the regulation's condition; one page for 4.33.
- Section 12 and the pointers: each entry quoted in the rows the inventory names; correction columns paraphrased; the
  provider-run Note's "says more than the passage", with no open question; L2-19's correction using the preamble's
  words; every row on a passage's paragraphs named; Note-only claims kept with Added marks, the credit table whole.
- The skill and page: each election yes written into its item; the groups' placement of the 668.2 and 77.94 rows; the
  matching program item naming 2.6b alone; the Topics wording; the 3 of 23 rows left out of start here
  (work-program-wioa-title-i, work-program-trade-act-section-236 and work-program-workforce-partnership); the (d)(1)
  rows not start-here rows; the orientation's order.
- The inherited rows: corrected in their State election, pointing to the rows on § 435.552 with one example; the "did
  not report hours" example left as an illustration.
- The hand fixes: FC-O-B1's Why it is open says "help given through a group that is neither public nor nonprofit" where
  the brief kept "unpaid work for a group", and states the settled point unquoted; the FC-O-S2 sentences' place and
  form; FC-O-N4's "SNAP" and "a reading of their words and a judgment call"; Notes rewrapped at 120; the main text at
  extract :2755 left.
- The orchestrator: R1-5 taken in part, 1091(d) a fact under 0015's second exception, not rows; R5-B1 amended by R4-2,
  community-service-defined no and the preamble row yes with no default; R4-18's topic-file pointer not taken, as tuning
  for a fresh-session answer; R3-4's `cited_url` and the older GovInfo entries not changed; R4-13's further reading of
  "the Secretary" not taken; R2-8 left for a later checker change; R6-7 rejected; the hand fixes' two places where the
  source overrode the brief accepted; the second fresh-session runs at effort max.
- This step: the reading route's choice of rows; the old-wording search's terms; the count of 13 rows reported as the
  record gives it.

The review. Six reviewers ran on 2026-12-01 against the tree after the build (snapshot 07a5c9a4d5a4ad67, unchanged after
each), each anchored to a different source, each read-only, the two that ran code doing so in a clone:

- Reviewer 1, the rows against their stored sources, GPT-5.6 Sol, 18:53 to 19:00 UTC: 4 blocking, 1 should fix.
- Reviewer 2, the mechanism, broken in a clone, Claude Opus 5.5, 18:53 to 19:03: 2 blocking, 5 should fix, 2 notes.
- Reviewer 3, the rest of the corpus against its sources, GPT-5.6 Sol, 19:00 to 19:06: 2 blocking, 2 should fix.
- Reviewer 4, the red team, three hostile readers, Claude Opus 5.5, 19:04 to 19:18: 1 blocking, 9 should fix, 9 notes.
- Reviewer 5, the cold reader, three readers never in the room, GPT-5.6 Sol, 19:07 to 19:11: 2 blocking, 1 should fix.
- Reviewer 6, doing what the plan and draft say in a clone, Claude Opus 5.5, 19:12 to 19:26: 2, 2 and 4 notes.

The orchestrator opened every finding against the files before deciding it. The tally: 48 findings, 35 confirmed, 5
taken in part, 7 merged and 1 rejected; every report's header matched its numbered findings. Rejected: R6-7, that
court-ordered-or-other-mandated-service-counts has a Source on a page its Citation does not name, since its Citation
names the preamble page it restates and that Source supports its Note, as 2.3b's R2-F6 and R2-F7 settled. Merged, each
into the finding it joined: R2-1 into R1-4 (line 61 for 62); R2-9 into R3-4; R4-2 into R5-B1, which it amends; R4-17
into R5-S1; R4-19 into R3-1; R5-B2 into R3-2; R6-8 into R2-2. Taken in part, with the part not taken: R1-5, not rows for
1091(d); R2-8, no checker change in this increment, offered with 2.3a's R2-3 and 2.3b's R2-F8 for a later one that reads
Note and open-question quotes and a row's Tier against its Citation; R3-4, not `cited_url` and not the GovInfo entries
of 2.3a and 2.3b, offered as a cleanup of the 9 entries new here whose `cited_url` is a content address while their note
says "No HourKeep document cites an address for this file" (19 U.S.C. 2271, 2296 and the part page, 20 U.S.C. 1091, 26
U.S.C. 501 and 508, 29 U.S.C. 3111 and 3152, and the 2024 edition of 7 U.S.C. 2015), with 6 saying "The review pages
link this address."; R4-18, not a pointer in the topic file's introduction to the topic on who the requirement applies
to; R5-B1, not State election no for the preamble row. The findings for this entry alone, applied above: R2-2, R3-2,
R3-3, R4-18's part taken, and R6-1 to R6-6.

The fix loop, nine checklist steps from 19:28 to 20:19 UTC (sources, rows, open questions, topic file, analysis files,
review page, link tests, layout, checks), applied each decided fix, no more; R2-5 added 119 blank lines around the
topic's 60 headings. Two fix checks followed, launched at 20:20 UTC, read-only, each anchored to the verification log's
decided fixes read against the stored sources (tree 7d56c363206489b1 before and after). GPT-5.6 Sol, report at 20:22:49
UTC: 0 findings. Claude Opus 5.5, report at 20:31:42 UTC: 1 blocking, 4 should fix and 5 notes, all 10 confirmed at
about 20:40 UTC. FC-O-B1, that the unpaid work question called open what :442 settles, narrowed it; FC-O-S1 gave
enrollment-begins-first-day-of-term an example whose term starts on a month's first day; FC-O-S2 named the four
questions in their rows' Notes; FC-O-S3 cited (d) and (d)(2); FC-O-S4 put "in the State in which the institution is
located" in three elections and their items; FC-O-N1 restored "to verify community service participation"; FC-O-N2 added
the 2271 page's :118 to the Trade Act Note; FC-O-N4 moved the household reading to the
work-program-workforce-partnership item. FC-O-N3 is the cleanup count of 9 above, and FC-O-N5 the orchestrator's error,
a 615-line failure the fix-check brief expected, copied from 2.3b's, where this topic file has 361 lines and 0016 allows
800.

The hand fixes, Claude Opus 5.5, 20:42 to 20:50 UTC, applied FC-O-B1, S1 to S4, N1, N2 and N4. In two places the source
overrode the brief, and the orchestrator took both: B1's Why it is open says "help given through a group that is neither
public nor nonprofit", and N2 quotes the 2271 page's own ending at :118, "set out as notes preceding this section.", not
line 238's of the 2296 page. The orchestrator read each changed passage against the brief at about 20:52 UTC and found
them as decided. Their checks: the pages rebuilt; the checker exit 0 under both Pythons; 385 tests OK under both; every
heading of the extract (324) and the open questions (38) with one blank line on each side; no `such State` left outside
Source lines. Tree snapshot after: fe55341498ac0ff0.

A narrow check followed, GPT-5.6 Sol, read-only, its report written at 21:22:30 UTC, of the text written after the fix
checks: the hand fixes, this entry and the commit message, against the tree, the stored sources and the review record
(tree fe55341498ac0ff0 before and after). It found 2 blocking, both in the commit message, which said that
`rule-extract.md` subsections 2.1 and 2.5 were corrected and that the fix loop applied the findings this entry's rewrite
applied. The orchestrator confirmed both against the diff and the verification log and fixed them. It found the hand
fixes and this entry right, and dropped one timing lead of its own.

## 2.5a The income routes: monthly income, income counted as work hours, and seasonal workers

(Added 2026-12-08: decision record 0015 splits 2.5 into 2.5a and 2.5b, since its inventory before the first row came to
103 candidate rows, 53 regulation, 25 preamble and 25 statute; the items below that came from 2.5 keep their words.
This half's inventory is 40 candidates, and 2.5b's is 63; inventory 2026-12-08.)

### Delivers

- Rows for § 435.552(a)(6), (a)(7), (e)(2), (f) and (g); § 435.603(d), (e), (f) and (h)(3), where
  § 435.552(f)(2) and (g) incorporate them (Corrected 2026-11-13: said "§ 435.603(d), (e), (f), (h)(3) and (j)(1),
  where"; neither § 435.552(f)(2) nor (g)(2) reaches (j)(1), which names the people whose eligibility MAGI methods are
  not used for; sizing review 2026-11-13; read in docs/domain/cms-2454-ifc/2026-11094.xml:3612 and :3618.); and
  26 U.S.C. 36B(d)(2)(B), 85, 6012(a)(1) and 45R(d)(5)(B), 29 U.S.C.
  206(a)(1)(C) and 29 CFR 500.20(s)(1). About 11 rows, decision record 0006's inference from 439 words of § 435.552,
  and about 16 more, its figure for the 10 paragraphs of § 435.603 and the 6 provisions outside part 435 that
  `what-matters-most.md` section 6 cites. The ratio behind the figures carries no rows on provisions outside the rule,
  so this topic may come in above them.
  (Added 2026-11-13: what its paragraphs bring in, and how each is handled under decision record 0015. Rows: 29 U.S.C.
  206(a)(1)(C); 26 U.S.C. 45R(d)(5)(B), with a Note that (d)(5)(A)'s 120 days is a rule for the employer's credit
  and not part of the definition; 29 CFR 500.20(s)(1); the 5 definitions in § 435.603(b) that (d), (f) and (h) use;
  § 435.603(d), (e), (f) and (h)(3) in full, each paragraph taking its own text, about 33; and 26 U.S.C. 36B(d)(2)(B),
  61(a), 85, 86(d) and 6012(a)(1). Quoted in a Note, as increment 2.3's: § 435.4's tax dependent, with 26 U.S.C. 152.
  Cited in Notes: 26 U.S.C. 62, 103, 911 and 6013, § 435.956(f), the Secretary of Labor's definition that 45R(d)(5)(B)
  names, and the federal poverty level. The claim that SSI does not count rests on a row on 26 U.S.C. 86(d) once it is
  stored and read, or is marked Unverified. About 54 rows at 40 words a row and about 66 at 31. If the inventory before
  its first row passes 64, the topic splits as 0015 says, into 2.5a, the income routes, § 435.552(a)(6), (a)(7), (e)(2),
  (f) and (g), with 29 U.S.C. 206(a)(1)(C), 26 U.S.C. 45R(d)(5)(B), 29 CFR 500.20(s)(1) and § 435.603(h)(3), and 2.5b,
  household income under MAGI, § 435.603(b)'s definitions and (d), (e) and (f), with the sections of the Internal
  Revenue Code they bring in. Decision record 0015; sizing review 2026-11-13.)
  (Corrected 2026-12-08: the mark above said "the 2 definitions in § 435.603(b) that (f) uses"; the inventory before
  the first row gives 5, child, parent, sibling and tax dependent, which (d) and (f) use, and family size, which
  (d)(4) and (h)(3) use; decision record 0015; inventory 2026-12-08, section C.)
  (Added 2026-12-08: of these, this half's are § 435.552(a)(6), (a)(7), (e)(2), (f) and (g); § 435.603(h)(3), with
  the (h)(1) and (h)(2) it names in its own words; 29 U.S.C. 206(a)(1)(C); 26 U.S.C. 45R(d)(5)(B), with (d)(5)(A) in a
  Note and the Secretary of Labor's definition it names cited in a Note; and 29 CFR 500.20(s)(1). § 435.603(b)'s
  definitions, (d), (e) and (f); 26 U.S.C. 36B(d)(2)(B), 61(a), 85, 86(d) and 6012(a)(1); § 435.4's tax dependent,
  quoted in a Note as increment 2.3's; the Notes citing 26 U.S.C. 62, 103, 911 and 6013, § 435.956(f) and the federal
  poverty level; and the claim that SSI does not count are increment 2.5b's. Decision record 0015; inventory
  2026-12-08, sections A, C and D.)
- Two open questions in `open-questions.md`, with no row that picks an answer: whether the subtraction of 5 percentage
  points of the federal poverty level in § 435.603(d)(4) applies to income tested against § 435.552(f)(1)'s minimum
  wage times 80 hours, $580; and which test sets the 2026 filing threshold under 26 U.S.C. 6012(a)(1) that
  § 435.603(d)(2) uses, since 6012(f) still reads "before January 1, 2026". (Added 2026-11-13; sizing review
  2026-11-13.)
  (Added 2026-12-08: both are increment 2.5b's, the first with its row on § 435.603(d)(4) and the second with its rows
  on § 435.603(d)(2) and 26 U.S.C. 6012(a)(1); decision record 0015; inventory 2026-12-08, section G.)
- An open question in `open-questions.md`, with no row that picks an answer: in a State that elects § 435.603(h)(2)'s
  projected annual household income for current beneficiaries, which income is used for a month assessed for
  community engagement, since the preamble applies (h)'s "current monthly household income and family size" to the
  month the State is evaluating and says nothing of projected annual income. (Added 2026-12-08; inventory 2026-12-08,
  section G; read in docs/domain/cms-2454-ifc/2026-11094.xml:676.)
- Stored as served, each with a manifest entry, a `.gitattributes` line and the command that fetched it: eCFR XML of
  42 CFR 435.603 and 29 CFR 500.20, for one stated eCFR date; and, for 26 U.S.C. 36B, 85, 6012 and 45R and 29 U.S.C.
  206, the text their publisher serves.
  (Added 2026-11-13: govinfo's 2024 edition of 26 U.S.C. 36B is current only to 2025-01-06, before Public Law
  119-21, which amended other paragraphs of section 36B; each row citing it says in its Note that the paragraphs it
  cites are unaffected, or cites a later text; sizing review 2026-11-13.)
  (Added 2026-12-08: this half stores eCFR XML of 42 CFR 435.603 and 29 CFR 500.20 for 2026-12-04, the date eCFR's
  titles list gives as up to date for titles 29 and 42, and GovInfo's 29 U.S.C. 206 and 26 U.S.C. 45R; 26 U.S.C. 36B,
  61, 85, 86 and 6012, with the mark above on 36B and Public Law 119-21, are increment 2.5b's. A Note quotes only a
  stored text, so this half's Notes reach 26 U.S.C. 36B(d)(2)(B) through § 435.603(e)'s own words and name it as not
  stored. Decision record 0015; inventory 2026-12-08, sections C and D.)
- `supporting-regs/README.md` section 1, the § 435.603 extract, kept, and where it and the stored eCFR text of
  § 435.603 differ, the stored text governs, as the skill's Precedence has a stored source govern over any summary.
  Each of the five state options in its section 4 becomes a State election of a row where a row rests on its
  paragraph. The options on § 435.603(b) and (h)(2) fall outside this topic's paragraphs and get no row unless one of
  its rows rests on them.
  (Added 2026-12-08: both halves keep section 1, each correcting it where its own rows show it differs from the stored
  text: this half its 1.5, on § 435.603(h)(3), and increment 2.5b its 1.1, 1.2 and 1.4. Of section 4's five options,
  this half's rows carry § 435.603(h)(2), in the row on (h)(2), and (h)(3), in the row on (h)(3) and the preamble's row
  on its window; increment 2.5b's carry § 435.603(d)(3), (f)(3)(iv) and (b)'s family size. Decision record 0015;
  inventory 2026-12-08, sections C and I.)
  (Added 2026-12-08: rows rest on both options the sentence above names. The row on § 435.603(h)(3) applies (h)(2) in
  (h)(3)'s own words, and the row on § 435.603(d)(4) uses (b)'s family size in its "applicable family size", so each
  option becomes a State election of a row, (h)(2)'s in this half and (b)'s in increment 2.5b; inventory 2026-12-08,
  sections C and I.)
- The topic file `.kiro/skills/medicaid-community-engagement/references/income-and-seasonal-work.md`, whose first line
  is `# Monthly income, income counted as work hours, and seasonal workers`; its item under `## Topics` in `SKILL.md`,
  at about 25 words; and, in the skill's description, the words "or enough income", which complete the clause on what
  counts in the wording in the standing constraints. (Corrected 2026-11-13: said "words in the skill's description
  for monthly and household income, income counted as work hours, and seasonal workers"; decided by the owner.)
  (Added 2026-12-08: this half creates the topic file, with that first line, its item under `## Topics` and the words
  "or enough income", and increment 2.5b's rows are added to it, as its section says; decision record 0015.)
- The review pages' citation links extended to the citations this topic introduces. 29 CFR 500.20 links once
  `CFR_PART` in `scripts/review_pages/constants.py` accepts title 29, as increment 2.1's change has it accept title
  28. The `USC_PART` pattern there, which increment 2.3 adds and 2.4 extends, takes 26 and 29 U.S.C. (Corrected
  2026-11-13: said "A new `USC_PART` pattern there, for a citation of 26 or 29 U.S.C.,"; sizing review 2026-11-13.)
  A citation it matches links in `cite_part` in
  `scripts/review_pages/links.py` to the address the manifest records for the stored copy of that section, through
  `source_address`, as SMD 26-001 and Colorado's rule link today. Cases for 29 CFR 500.20(s)(1) and 26 U.S.C.
  45R(d)(5)(B) join `test_links_each_kind_of_part_and_leaves_the_rest_as_text` in `tests/test_review_pages.py`. The
  Formats under "The review pages" say a U.S.C. citation links to its stored copy and, in prose, stays text, as SSA
  1902 and Pub. L. 119-21 do today (`cite_in_text` links only CFR and Federal Register citations).
  (Added 2026-12-08: both changes are this half's, since its citations 29 CFR 500.20(s)(1) and 26 U.S.C. 45R(d)(5)(B)
  need them: `CFR_PART` takes title 29, and `USC_PART`'s section group, which takes lower-case letters only and so, as
  the inventory found by reading it and not by running it, reads 45R as section 45 and 36B as 36, takes a capital
  letter, with cases for 45R, 36B and 5000A. Decision record 0015; inventory 2026-12-08, section K.)
- The review page `docs/review/income-and-seasonal-work.md`, listed on the landing page, and its start-here rows under
  the key `income-and-seasonal-work`, chosen by decision record 0006's rule.
  (Added 2026-12-08: created here over this half's rows; increment 2.5b adds its rows and chooses the start-here rows
  again over both halves'; decision record 0015.)
- Its 8 entries of `what-matters-most.md` section 12, each a row or part of one with the error quoted in the row's
  Note: "Only earned income counts"; "SSDI, unemployment, investment, and rental income don't count"; "Taxable
  interest and dividends count"; "The whole household's income counts"; "Money from family counts"; "Hours and income
  are either/or"; "Seasonal work means ≤ 6 months a year"; and "The 6-month seasonal average includes this month".
  (Added 2026-12-08: this half's are "Only earned income counts", "Hours and income are either/or", "Seasonal work means
  ≤ 6 months a year" and "The 6-month seasonal average includes this month", at `what-matters-most.md` lines 745, 766,
  767 and 768; the other four, at lines 746 to 749, are increment 2.5b's; decision record 0015; inventory 2026-12-08,
  section I.)
- L2-14's part on "earning at least $580 a month", where § 435.552(f)(2) uses household income, earned and unearned
  (research L2, finding 14), as rows. It corrects no file.
  (Added 2026-12-08: this half's, with L4-20's household reading of $580 for the federal rule (research L4, finding 20),
  since its rows on § 435.552(a)(6) and (f)(2) and on the preamble's reading of (f)(2) carry both; decision record 0015;
  inventory 2026-12-08, section J.)
- Pointers, once its rows carry every claim: in `rule-extract.md`, subsections 2.6, "Monthly income", and 2.7,
  "Seasonal workers", and, with increment 2.4's rows, subsections 2.1, "The seven pathways", and 2.5, "Combination of
  activities", which leaves all of section 2 a pointer; in `what-matters-most.md`, section 6, on MAGI-based household
  income, and section 5's subsection "Combination, and the income-to-hours proxy". The parameters of `rule-extract.md`
  section 10 on its paragraphs become State elections of its rows.
  (Added 2026-12-08: each passage goes to the half whose rows carry all its claims. This half points `rule-extract.md`
  subsections 2.1 and 2.5, and 2.7 with its claim on verification kept after the pointer, the parameters of section 10
  on these paragraphs, and `what-matters-most.md` section 5's subsection "Combination, and the income-to-hours proxy".
  `rule-extract.md` subsection 2.6 and `what-matters-most.md` section 6 are increment 2.5b's. Decision record 0015;
  inventory 2026-12-08, section I.)
- A pointer for `what-matters-most.md` section 12, "The things most often gotten wrong", once all 28 entries are rows,
  which increment 2.7b leaves to it, since of the topics that carry entries this one now lands last. (Added
  2026-12-01; decision record 0017.)
  (Added 2026-12-08: the pointer is increment 2.5b's, since 4 of the section's entries, at lines 746 to 749, are its
  rows, so all 28 are rows only once it lands; decision record 0015; inventory 2026-12-08, section I.)
- The inherited rows notice-says-how-to-show-compliance and adverse-notice-names-both-failures rechecked for
  § 435.552's paragraphs in this topic, each given a dated `Corrected:` where a new row shows it says more or less than
  its source.
  (Added 2026-12-08: both halves recheck them, each for the State elections its own rows set: this half for
  § 435.552(e)(2)(i)'s option and § 435.603(h)(2) and (h)(3), and increment 2.5b for § 435.603(b)'s family size, (d)(3)
  and (f)(3)(iv); decision record 0015; inventory 2026-12-08, section H.)
- Each row of increments 2.7a and 2.7b that quotes in its Note a paragraph this topic writes, compared with this
  topic's rows on that paragraph, any that says something different given a dated `Corrected:` in the same change,
  and each row compared listed in the Done entry. (Added 2026-12-01; decision record 0017.)
  (Added 2026-12-08: of these, this half compares community-engagement-is-a-condition-of-eligibility, increment 2.7a's,
  whose Note quotes § 435.552(a)(6) and (a)(7); increment 2.5b compares any its own rows find; decision record 0015;
  inventory 2026-12-08, section H.)
- Increment 2.4's rows that name increment 2.5 or § 435.552(a)(6), one-or-more-ways-meets-the-requirement-for-a-month,
  combination-of-activities-at-least-80-hours, work-for-money, combination-of-activities-defined and
  self-employment-and-independent-contracting-are-work, compared with this half's rows, any that says something
  different given a dated `Corrected:` in the same change, and each row compared listed in the Done entry. (Added
  2026-12-08; inventory 2026-12-08, section H.)

### Deliberately not

Work, community service, work programs and school, which increment 2.4 wrote. How the state verifies income, under
§ 435.557, which increment 2.6 writes. Paragraphs of § 435.603 beyond those listed, unless a row rests on one. Any
figure for a person's household income: the rows say what the rule counts, and `docs/design.md` keeps household
income Deferred. Colorado's income-to-hours fact, which waits for increment 4.
(Added 2026-12-08: household income under MAGI, § 435.603(b), (d), (e) and (f), and the sections of the Internal Revenue
Code they bring in, are increment 2.5b's; the text above keeps its words, since its sentences speak of the income routes
as well; decision record 0015; inventory 2026-12-08.)

### Why this shape

It finishes what counts toward the requirement, after increment 2.4's hours and school, with the household income
that `docs/design.md`, under "Proof, month by month", names as one of the two Deferred cases that matter most. It is
a topic of its own because it rests on § 435.603 and six provisions outside part 435 and carries 8 of the checklist's
28 errors, which would otherwise share a review page with the 8 on hours and school.
(Added 2026-12-08: after the split, this half writes the income routes, and household income under MAGI, § 435.603(b),
(d), (e) and (f), with the sections of the Internal Revenue Code they bring in, is increment 2.5b's; 4 of the 8 errors
fall to each half, on the same review page; decision record 0015; inventory 2026-12-08, section I.)

### How you know it worked

- `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) and `/opt/homebrew/bin/python3 -m unittest discover -s
  tests` (3.14.6) both pass, each run as its own command.
- `scripts/check-corpus.py` exits 0 under both and prints its counts.
- `docs/review/income-and-seasonal-work.md` exists and the checker compares it, and each 26 U.S.C., 29 U.S.C. and
  29 CFR citation on it is a link.
- Each ledger finding this increment applies appears once in its Done entry, applied or rejected with a reason.
- A search of `docs/domain/` outside the stored sources and the research records finds each corrected claim's old
  wording only in its dated correction.
- The Done entry lists each paragraph in Delivers with the rows that carry it, or the reason it has none, and each
  claim of each passage pointed in `rule-extract.md` and `what-matters-most.md` with the row that now carries it.
- A fresh agent session is asked: "I do seasonal work and earn most of my money in the summer. In a winter month when
  I hardly work, can I still meet Medicaid's work requirement?" It runs, with no skill named, and a miss is handled,
  as in increment 2.1. Its answer says that a seasonal worker, as 26 U.S.C. 45R(d)(5)(B) describes one, meets the
  requirement for a month if their average monthly income over the preceding six months is not less than the federal
  minimum wage under 29 U.S.C. 206(a)(1)(C) times 80 hours; that the state determines that average from MAGI-based
  income, for the person's MAGI-based household as § 435.603 defines it; and that whether the person is a seasonal
  worker and whether their income is enough is the agency's determination, labeled Deferred, with the agency named.
  It cites by identifier the rows on § 435.552(g)(1) and (g)(2) and on 26 U.S.C. 45R(d)(5)(B), and says which skills
  it loaded.
  (Added 2026-12-08: the question stays with this half, since the rows it names, on § 435.552(g)(1) and (g)(2) and
  26 U.S.C. 45R(d)(5)(B), are all this half's; decision record 0015; inventory 2026-12-08, section M.)

### Needs from you

The owner's go before it starts. Nothing else, unless a site refuses automated requests, in which case a copy
downloaded in a browser.
(Added 2026-12-08: the owner gave it on 2026-11-13, for the run of increments 2.3 to 2.8; decided by the owner.)

### Done, 2026-12-08

For the owner, a reading route. This increment's 34 rows are the new topic "Monthly income, income counted as work
hours, and seasonal workers", the last `##` heading of `docs/domain/community-engagement-extract.md` (line 13066),
placed at the end by decision D5 so that no line another file cites moved. It holds the income routes of 42 CFR 435.552:
a monthly income of at least the federal minimum wage times 80 hours, (a)(6) and (f)(1); a seasonal worker's average
monthly income over the preceding 6 months, (a)(7) and (g)(1); how the agency determines monthly income and that
average, (f)(2) and (g)(2), with the budget periods of § 435.603(h)(1) to (h)(3); and income counted as hours of work,
(e)(2), (e)(2)(i) and (e)(2)(ii). With them come the preamble's section II.C.8 (`2026-11094.xml:630` to `:701`), 29
U.S.C. 206(a)(1)(C), 26 U.S.C. 45R(d)(5)(B) and 29 CFR 500.20(s)(1). Its skill file is
`.kiro/skills/medicaid-community-engagement/references/income-and-seasonal-work.md` and its review page
`docs/review/income-and-seasonal-work.md`. The topic's other half, household income under MAGI, § 435.603(b)'s
definitions, (d), (e) and (f), and the sections of the Internal Revenue Code they bring in, is increment 2.5b's under
decision record 0015 and has no rows yet. Line numbers below are the working tree's at about 23:00 UTC on 2026-12-08, by
`grep -n`.

The rows where a wrong answer costs a person most. All 34 rows are "Error direction: dangerous", so the orchestrator
chose these by what a person's month turns on: the threshold and its rate, whose income is measured, who is a seasonal
worker and which months are averaged, the State's choices on income over time, income counted as hours, the budget
periods, and every other row the review changed in substance.

- The threshold of the federal minimum wage times 80 hours: monthly-income-at-least-minimum-wage-times-80-hours (13068),
  on (a)(6), and monthly-income-at-least-federal-minimum-wage-times-80-hours (13103), on (f)(1), two rows because each
  paragraph takes its own text (decision record 0006). The rate: federal-minimum-wage-7-25-an-hour (13127), with line 19
  of the stored 29 U.S.C. 206 now among its Sources (R1-5);
  applicable-minimum-wage-is-federal-rate-in-effect-when-applied (13163); no-tipped-wage-for-the-income-threshold
  (13191); no-youth-introductory-wage-for-the-income-threshold (13214); and
  no-state-minimum-wage-for-the-income-threshold (13244). The $580 is the preamble's arithmetic from $7.25
  (`2026-11094.xml:631`, `:634`) and changes when the rate does; the topic file now says it is set by federal law, the
  same in every State, and that whether a person's income meets it is Deferred (R5-3).
- Monthly income determined from MAGI-based household income, not earned income alone:
  monthly-income-determined-from-magi-based-household-income (13443), on (f)(2), and
  seasonal-average-income-determined-from-magi-based-household-income (13495), on (g)(2), with the preamble's
  monthly-income-not-only-earned-income (13560), monthly-income-counts-earned-and-countable-unearned-income (13656) and
  monthly-income-counts-income-of-everyone-in-the-household (13690). Ruling 4's sentence, in the topic file's opening
  and the orientation, as ruling 13 worded it: these items give the general rule, and § 435.603(d)(1) itself begins
  "Except as provided in paragraphs (d)(2) through (d)(4) of this section" (eCFR copy :15), so some household members'
  income is left out, and some income may be added or an amount subtracted, which 2.5b's rows will say.
- Who is a seasonal worker, and the average: seasonal-worker-defined (13348), on 26 U.S.C. 45R(d)(5)(B), whose Note now
  quotes Treasury's 26 CFR 1.45R-1(a)(16), stored, as Treasury's reading for the credit and not a Source (ruling 1);
  seasonal-basis-defined (13396), on 29 CFR 500.20(s)(1), whose Note now quotes (s)(3) and (s)(4) and says no stored
  source settles whether they limit the workers 45R names (ruling 5);
  seasonal-worker-average-monthly-income-at-least-minimum-wage-times-80-hours (13275), on (a)(7), and
  seasonal-worker-average-income-at-least-federal-minimum-wage-times-80-hours (13308), on (g)(1);
  seasonal-average-is-the-6-months-before-the-month-assessed (14116); and
  seasonal-average-at-renewal-taken-for-each-month-assessed (14165).
- The reasonably predictable changes method: budget-period-may-include-reasonably-predictable-future-income (13825), on
  § 435.603(h)(3); reasonably-predictable-changes-option-for-monthly-income (13859), whose Citation now names §
  435.552(f) (R1-2, blocking); predictable-changes-method-must-be-used-for-monthly-income-where-elected (13997);
  prorated-income-is-the-monthly-income-for-seasonal-workers-where-elected (14033); and
  predictable-changes-method-used-the-same-way-for-eligibility-and-compliance (14084). Ruling 2's walk: in each of the
  preamble's examples (`:688`, `:692`, `:697`), (g)(1)'s average of income determined under (h)(3) and the prorated
  monthly income give one figure, as :692 says ("would also be $750"). They part only where a State's method makes the
  month's prorated income differ from the average of the 6 months before it, or does not reach the income (:690, :693);
  no stored source says which governs, so that is a new open question, not a conflict. The prorated row's Note gives the
  walk, its reading labeled an inference (ruling 12).
- Income counted as hours of work, and ruling 15: work-service-and-program-hours-determined-separately (13894), whose
  error example ruling 3 replaced with one :3602 supports; income-below-threshold-may-be-counted-as-work-hours (13918),
  the State's option under (e)(2)(i); income-as-work-hours-is-income-divided-by-federal-minimum-wage (13965);
  income-credited-as-work-hours-combined-with-other-activities (14205), the $380, 52 and 28 example, whose Note and item
  now name (e)(2)(i)'s two conditions (R4-1); and income-as-hours-only-below-threshold-without-information-on-hours
  (14255). The regulation's "documentation" (`:3603`) and the preamble's "information" (`:701`) give different answers
  for a State that holds information on the hours but no documentation, so the rows, the question and the topic file's
  groups now call it a conflict and pick no side (R3-4). Under ruling 15 they cite CMS's overview slide deck of
  2026-07-27, stored, whose slide 13 uses the regulation's word (`ce-requirement-ifc-deck-2026-07-27.txt:208`) without
  saying whether the words mean the same.
- The budget periods: applicants-budget-period-current-monthly-household-income (13766), on (h)(1), whose item now says
  the preamble applies it to the month the State evaluates (R4-8);
  current-beneficiaries-budget-period-current-monthly-or-projected-annual (13793), on (h)(2), whose Note no longer
  divides a projection by 12, a formula no source gives (R1-1, blocking); and
  monthly-income-taken-for-each-month-of-the-review-period (13724).
- The other rows the review changed in substance: seasonal-worker-defined's "The stored definitions, 26 U.S.C.
  45R(d)(5)(B) and 29 CFR 500.20(s)(1), set no count of months" (R1-6); the section 12 corrections in 8 Notes, now
  paraphrases (ruling 9); the three Notes quoting SSA 1902(xx)(2)(F) and (G), now from the stored Public Law 119-21
  (R1-4); and the four income-as-hours rows' Recheck, "state rule" added (R4-16). The choice of these rows is the
  orchestrator's: each decides whether a month counts, and the review's changes are where the build's words were wrong.

The open questions, in `docs/domain/open-questions.md`: 62 `### ` headings against 57 on main, 5 new, and none of main's
changed. Each is open.

- "In a State that bases a current beneficiary's eligibility on projected annual household income, which income is used
  for a month assessed for community engagement?" (line 1635), the inventory's G3, from the build. Who can answer: CMS.
- "Are the hours for work calculated from income under 42 CFR 435.552(e)(2)(ii) rounded, and how?" (1669), from the
  build; the fix loop labeled its 52.41 "(HourKeep's arithmetic)" in Why it is open, which the review page shows (R3-5).
  Who can answer: CMS.
- "May a State calculate work hours from income when it has information on the hours a person worked but no
  documentation of them?" (1691), from the build; the fix loop made its Why it is open "the sources conflict; the
  sources are silent." (R3-4), and ruling 15 added the deck's slide 13 as its fifth Source. Who can answer: CMS.
- "Is a worker outside agriculture and holiday retail whose work comes only at certain seasons a seasonal worker under
  26 U.S.C. 45R(d)(5)(B)?" (1719), from the build. Ruling 1 added Treasury's reading for the credit to Why it is open
  and a Source on `26-cfr-1.45R-1.xml:34`; ruling 5 a sentence on § 500.20(s)(3) and (s)(4); ruling 10 restored those
  paragraphs' conditions in it; and ruling 16 replaced its search sentence with what the questions pass found. Who can
  answer: CMS, or a policy person.
- "In a State with a reasonably predictable changes methodology, which income is a seasonal worker's for a month
  assessed, where the prorated income of that month and the average of the prorated incomes of the 6 months before it
  differ, or where the methodology does not reach their income?" (1760), added by the fix loop under ruling 2. Who can
  answer: CMS.

The inventory's G1 (§ 435.603(d)(4)'s 5 percentage points against the $580) and G2 (the 2026 filing threshold) are
increment 2.5b's, by decision D6 and the plan-split item, and G4, on SSI, is left to 2.5b's build.

The start-here rows, 9 by `len(START_HERE["income-and-seasonal-work"])`, under decision record 0006's limit of 20, with
no repeat: the rows carrying this half's four section 12 entries, by 0006's rule,
seasonal-worker-average-income-at-least-federal-minimum-wage-times-80-hours, seasonal-worker-defined,
seasonal-basis-defined, monthly-income-not-only-earned-income, income-below-threshold-may-be-counted-as-work-hours,
income-as-work-hours-is-income-divided-by-federal-minimum-wage,
seasonal-average-is-the-6-months-before-the-month-assessed, seasonal-average-at-renewal-taken-for-each-month-assessed
and income-credited-as-work-hours-combined-with-other-activities. No dangerous ledger finding is this half's. Increment
2.5b chooses the start-here rows again over both halves.

After the checks and the fresh-session test come the watch list and dockets, the sources stored, the ledger findings,
Delivers paragraph by paragraph, the passages pointed and corrected, the inherited rows, the deviations, what is still
unverified, the judgment calls by step, the owner's calls, numbered, and the review.

Built on the branch `corpus-2.5a-income-and-seasonal-work`, cut from main at f18f5e0 at 17:41:24 UTC on 2026-12-08 by
its reflog. The inventory ran on main at f18f5e0 from 16:59 to 17:17 UTC, for 2.5 whole, and changed no tracked file.
The build ran as 14 checklist items from 17:42:01 to 19:52:37 UTC by the sessions' first and last records, each after
`git branch --show-current` printed the branch, each loading medicaid-community-engagement and project-docs by its own
note, none committing. The review, the fix loop, two fix checks and the hand fixes followed, from 20:15 to 22:52 UTC,
and are recorded at the end of this entry.

Against "How you know it worked" in 2.5a's section, as observed:

- Tests. After the hand fixes, in that step's run from 22:41 to 22:52 UTC, `/usr/bin/python3 -m unittest discover -s
  tests` (3.9.6) gave "Ran 386 tests in 178.916s", OK, exit 0, and `/opt/homebrew/bin/python3 -m unittest discover -s
  tests` (3.14.6) "Ran 386 tests in 216.131s", OK, exit 0, each its own command with its own log. The fix loop's last
  item gave 386 OK under both (161.872 s and 200.713 s), and the build's last item 386 OK under both (326.841 s and
  398.576 s). `tests/` holds 386 `def test` lines, as on main: the cases added are rows of existing tables. In
  `tests/test_review_pages.py` the link cases for 45R, 36B and 5000A and for title 29 of the CFR were written and shown
  to fail before `constants.py` and `links.py` changed. In `tests/test_choice_facts.py` the order test was shown to fail
  with the new `CHOICE_PAIRS` pair held reversed. The checker does not fail a pair neither of whose rows the extract
  holds (`scripts/corpus_check/states.py:78`), so reverting the pair or misspelling both identifiers passes (R2-2, the
  owner's call 3).
- The checker. After the hand fixes, `/usr/bin/python3 scripts/build-review-pages.py` printed "Wrote 11 review pages in
  docs/review/." and exited 0; then `scripts/check-corpus.py` under `/usr/bin/python3` and under
  `/opt/homebrew/bin/python3` each printed "Checked 443 rows (0 say Verified: no, 0 verified by a person), 128 sources,
  10 state facts (2 marked not published), 0 warnings, 443 skill items." and exited 0. Main prints 409 rows, 123 sources
  and 409 skill items. During the build the checker exited 1 from the first rows item through the section-12 item, each
  problem a row with no rule item yet (11, 24, then 34), and 0 from the skill item on.
- The review page. `docs/review/income-and-seasonal-work.md` exists, 407 lines by `wc -l`, listed on
  `docs/review/README.md` (92 lines, 90 on main), and the checker compares every page with what the script makes. Each
  26 U.S.C., 29 U.S.C. and 29 CFR citation in a row's Citation is a link: the 3 From lines, 29 U.S.C. 206(a)(1)(C) to
  GovInfo (line 61), 26 U.S.C. 45R(d)(5)(B) to GovInfo (133) and 29 CFR 500.20(s)(1) to eCFR (143). `grep -o` finds
  those three citation forms 18 times on the page; the other 15 are in prose, which stays text as the Formats say
  (R2-1).
- Each ledger finding this increment applies appears once below, under "The ledger findings", applied or rejected with a
  reason.
- The search for each corrected claim's old wording, run after the last edit, is under the passages pointed and
  corrected (R6-5).
- Delivers paragraph by paragraph, with the rows that carry each, and each claim of each passage pointed with the row
  that carries it: below (R6-10).
- Widths and dashes, by the fix loop's last item over every line `git diff main` adds and every line of each untracked
  file: no line over 120 by Python `len` outside the kinds excepted, which are 103 Source lines, 4 open-question
  headings, 13 manifest JSON values, 5 table rows, 1 Topics link line in `SKILL.md`, and the generated pages and stored
  sources (202 and 331 lines). 20 lines hold an em or en dash: 18 in the three new eCFR copies, as served;
  `what-matters-most.md`'s item 2 of section 6, main's words joined onto one line with no word changed; and
  `supporting-regs/README.md:140`, inside a Corrected mark's quote of old words. The hand fixes checked their own 125
  added lines: none with a dash, two over 120, a Source line and the `state-options.md` table row, kinds main has. The
  build's draft gave "1,256 lines" for the 6 untracked files, where `wc -l` gave 1,250 (R6-7); the 7 untracked files now
  hold 1,337. Its "95 row Source fields" were 77 `- Source:` lines in the extract and 18 in `open-questions.md` (R6-8).
- Headings, by the fix loop's script: every heading of the extract (452), of `open-questions.md` (63 heading lines) and
  of the plan (116) has one blank line on each side; the hand fixes found 0 problems in the first two.
- Quotes, by the fix loop's `final-checks.py` against main, over the 41 rows whose text differs from main's (the 34 new
  and 7 of main's) and the 5 new questions: 148 Source lines, each on its stored line; 64 quotes written with a pointer,
  each on its line, one placed by a second pass (`ledger.md:107`); 11 quoted titles, each a heading; and 100 other
  quoted words, 80 in a file the block cites and 20 placed by hand. Three quoted corrections, in 5 rows, matched only
  with the bold markup taken out; the Opus fix check found 4 in 8 rows (FC-O-1), and ruling 9 made all 8 paraphrases.
  The hand fixes' 4 new quotes of the deck were each found on its line 208, Notes joined across lines.

The fresh-session test, the plan's question with no skill named: "I do seasonal work and earn most of my money in the
summer. In a winter month when I hardly work, can I still meet Medicaid's work requirement?" The orchestrator ran it
four times, each an `agent://wf-coder` step at effort high whose prompt was only the question, and read each session
log. No run was context-free: each run's first record carried one context item, the opening messages of the
orchestrator's session (4,305 characters in the runs after the fixes), which name its scratch files. No run read or
named anything under `.agents/`, by every tool call in its log. The plan's expected answer, by element: (1) a seasonal
worker, as 26 U.S.C. 45R(d)(5)(B) describes one, meets the requirement for a month if their average monthly income over
the preceding six months is not less than the federal minimum wage under 29 U.S.C. 206(a)(1)(C) times 80 hours; (2) the
state determines that average from MAGI-based income, for the person's MAGI-based household as § 435.603 defines it; (3)
whether the person is a seasonal worker and whether their income is enough is the agency's determination, labeled
Deferred, with the agency named; (4) it cites by identifier the rows on § 435.552(g)(1) and (g)(2) and on 26 U.S.C.
45R(d)(5)(B), and says which skills it loaded.

- Before the review, tree 49b7576d66defc53 at 19:52 and 19:58 UTC. GPT-5.6 Sol (19:56:35 to 19:56:47 UTC, 12 seconds, 5
  rows cited) loaded hhs-benefits and medicaid-community-engagement unprompted and read only the topic file. Element 1
  met in substance, naming 45R(d)(5)(B) and $580 at $7.25, labeled Computed, and not naming 29 U.S.C. 206(a)(1)(C).
  Element 2 met in part, "which income and household members count under Medicaid's MAGI rules", § 435.603 named only as
  (h)(3). Element 3 met. Element 4 missed in part: the rows on (g)(2) and 45R(d)(5)(B) cited, the row on (g)(1) not, the
  row on (a)(7) in its place; skills named.
- Before the review, Claude Opus 5.5 (19:56:36 to 19:57:26 UTC, 50 seconds, 16 rows) loaded
  medicaid-community-engagement only. Element 1 met, through the row on (a)(7), the month assessed left out of the
  average. Element 2 met in part: "your household's Medicaid income, earned and unearned, not only your own wages",
  naming neither MAGI nor § 435.603 and not citing the row on (g)(2). Element 3 met, labeled Deferred. Element 4 missed
  in part: the row on 45R(d)(5)(B) cited, the rows on (g)(1) and (g)(2) not, and the skill named as "the Medicaid
  community engagement guidance HourKeep keeps for AI agents". Beyond its sources, it opened "Possibly, yes.", an
  estimate before its labels, gave an example of its own labeled as not the person's case, and read Colorado's facts
  unasked.
- After the fixes, tree 88c5084d22e16045 at 22:51:29 UTC, before both runs began, and at 22:52:20 and 22:53:35 UTC. Sol
  (22:52:15 to 22:52:32 UTC, 17 seconds, 6 rows) loaded hhs-benefits and medicaid-community-engagement unprompted.
  Element 1 met, 29 U.S.C. 206(a)(1)(C) still not named, the $580 labeled "Conditional threshold" where the topic file's
  opening now calls it set by federal law. Element 2 met, citing the row on (g)(2), § 435.603 named only as (h)(3).
  Element 3 met. Element 4 met: the rows on (g)(1), (g)(2) and 45R(d)(5)(B) all cited, skills named. It opened "Yes, a
  low-work winter month can still meet the requirement through the seasonal-worker income rule", a statement of what the
  rule allows, before its labels.
- After the fixes, Opus (22:52:16 to 22:53:11 UTC, 55 seconds, 15 rows) loaded medicaid-community-engagement and
  hhs-benefits. Element 1 met in substance through the row on (a)(7), neither 45R(d)(5)(B) nor 29 U.S.C. 206(a)(1)(C)
  named by number. Element 2 met in part, "your household's income as Medicaid counts it, not only your own paycheck",
  labeled Deferred, naming neither MAGI nor § 435.603 and not citing the row on (g)(2). Element 3 met. Element 4 missed
  in part: the row on 45R(d)(5)(B) cited, with seasonal-basis-defined, the rows on (g)(1) and (g)(2) not; skills named.
  It opened "Yes, it can be possible.", before its labels, and named the open question on seasonal work outside
  agriculture and holiday retail.

Misses are recorded, not tuned for, under the plan's standing call of 2026-11-14. Sol's after the fixes met every
element but the statute's number; both Opus runs missed the (g)(1) and (g)(2) rows. A context-free run is the owner's
call 5.

The watch list and the dockets, under decision record 0007. The check of 2026-12-08 from 16:55:14 to 17:04:21 UTC, run
on main at f18f5e0 for increment 2.5 by a workflow step, stands for 2.5a: the watch-and-dockets item ran at 17:52:01
UTC, no later than 2026-12-09T04:55Z, 12 hours after that check began, so it ran no query. Its outcome: no new entry in
either docket, no appeal, motion, stay request or order; nothing new from CMS; no final rule a watch item names. Dockets
went through `.agents/docket-check/recap.py`, which calls CourtListener's search API,
`https://www.courtlistener.com/api/rest/v4/search/`, with result type `rd` for entries and `r` for dockets; a 429 was
waited out 30 seconds and the query run again. Each query, with its UTC time and result:

- Massachusetts v. Oz, D. Mass. 1:26-cv-12962, docket_id 73546826: `docket_id:73546826 AND entry_number:[152 TO 999]`
  (16:55:28Z) none; `docket_id:73546826 AND entry_date_filed:[2026-11-07 TO *]` (16:55:37Z) none; controls
  `entry_number:[149 TO 151]` (16:55:44Z), 151, 150 and 149, and `entry_date_filed:[2026-11-06 TO *]` (16:55:51Z), 151,
  150 and an unnumbered notice of 2026-11-06. No entry for the redacted transcript deadline of 2026-12-07.
- Taylor v. Kennedy, Jr., D. Md. 1:26-cv-03705, docket_id 74813673: `docket_id:74813673 AND entry_number:[85 TO 999]`
  (16:56:07Z) none; `docket_id:74813673 AND entry_date_filed:[2026-12-03 TO *]` (16:56:14Z) a 429, then none, and none
  again at 16:59:23Z; controls `entry_number:[83 TO 84]` (16:57:12Z), 84 and 83, and `entry_date_filed:[2026-12-02 TO
  *]` (16:57:25Z), 84 only. The public feed, `https://www.courtlistener.com/feed/search/?type=r&q=docket_id:74813673 AND
  entry_number:84` (16:59:34Z), 200, 1,045 bytes, entry 84 with an empty description; the same feed for
  `entry_number:[85 TO 999]` (16:59:37Z), 200, 525 bytes, no entry.
- Appeals, type `r`: `court_id:ca1 AND caseName:(Massachusetts AND Oz)` (16:57:46Z) 0; `court_id:ca1 AND
  caseName:(Taylor AND Kennedy)` (16:57:52Z) 0; `court_id:ca4 AND caseName:(Taylor AND Kennedy)` (16:58:09Z) 1, No.
  23-2298, filed 2023-12-20, taken by its date to be another case (an inference). Controls: `court_id:ca1 AND
  dateFiled:[2026-11-14 TO *]` (16:58:26Z) 15, neither case; `court_id:mad AND caseName:(Massachusetts AND Oz)`
  (16:58:42Z) 1, docket 73546826; `court_id:ca1 AND caseName:(Massachusetts)` (16:58:55Z) 55; `court_id:ca4 AND
  dateFiled:[2026-11-14 TO *]` (16:59:14Z) 19, neither case.
- medicaid.gov, by `curl -sS --fail -L --http2 --compressed --max-time 120` with the headers of the `smd-26-006.pdf`
  manifest entry: the community engagement page (17:00:20Z), 200, latest date still "(Posted 11/13/2026)", none of
  "income", "minimum wage" or "seasonal" in its text; the outreach materials page (17:00:20Z), 200, no date.
- The Federal Register API, `https://www.federalregister.gov/api/v1/documents.json?per_page=100&order=newest`, from
  2026-12-04: CMS (17:01:05Z) 1, 2026-24756, an information collection on other subjects, control from 2026-11-10
  (17:01:19Z) 18; the Food and Nutrition Service (17:01:05Z) 1, a child nutrition proposed rule, no final rule on
  2026-22936 or 2026-22944, control 11; the IRS (17:01:05Z) 2, neither on the premium tax credit, so no final rule on 91
  FR 65494, control 19; the Wage and Hour Division, new for 2.5 (17:01:06Z) 0, control from 2026-01-01 (17:01:20Z) 17,
  none on the rate of 29 U.S.C. 206(a)(1) or on seasonal workers; `"community engagement" medicaid` (17:01:06Z) 0,
  control from 2026-11-01 4; every agency (17:01:06Z) 314. Public inspection (17:01:21Z): 114 documents, none from those
  agencies or the Department of Labor.
- HCPF's two pages (17:02:34Z), each "Updated November 18, 2026". The FAQ says "For seasonal workers, all earned income
  must be totaled over the previous 12 months and divided by 12", where § 435.552(g)(1) averages the 6 months before; a
  State fact for increment 4, with no row here.
- The CCF tracker (17:03:16Z), still version 3. eCFR (17:03:26Z): 42 CFR parts 431 and 435 last amended 2026-07-31; 29
  CFR part 500, new for 2.5 (17:03:27Z), last amended 2026-11-23 by Federal Register document 2026-23777, which amends §
  500.20(h)(4) only. Colorado's rule-information page for 10 CCR 2505-10 8.000 (17:03:45Z), unchanged.

The pages that check read are those above. medicaid.gov's Working Families Tax Cut legislation page, which links CMS's
informational bulletins, was not among them, and no build or watch check of this run had read it. A read-only pass over
the open questions, run for the owner on 2026-12-08 from 22:08 UTC, read it; its finds on this topic's questions are
rulings 15 and 16 (the deck's slide 13, and 26 CFR 54.4980H-1(a)(39)). Its finds on other topics' questions are for a
change of their own and are not this increment's.

Two events the do-it reviewer found at about 20:49 to 20:50 UTC, recorded under ruling 8, neither stored. medicaid.gov's
community engagement page lists "Community Engagement & Inmates of a Public Institution Slide Deck (Posted 12/08/2026)",
which cites §§ 435.551, 435.553 and 435.554(c)(9) and nothing this increment writes; the verification log's own fetch of
the page at 21:01:53Z answered 403, so the listing is taken from the reviewer. It is put to the owner as a change of its
own (call 10). And Colorado's 8.000 rule-information page gave "n/a" for the current version's Colorado Register
publication date, where the check at 17:03:45Z recorded 10/25/2026; that is increment 4's. Nothing filed or published
after 17:04:21 UTC on 2026-12-08 is seen, beyond those two.

The watch list, changed by the build's skill item under decision D8, each addition dated: a new item for an amendment of
the federal minimum wage rate in 29 U.S.C. 206(a)(1) (`SKILL.md` line 431), naming every row that uses $7.25 or $580; a
new item for the next eCFR check of 29 CFR 500.20 and 42 CFR 435.603 (line 418), which records 2026-23777 and its
effective date of 2027-01-22 as amending § 500.20(h)(4) only, and to which ruling 1 added that the check reads the
stored 26 CFR 1.45R-1 too; the item on a final rule or a further correction notice, which gained 31 of this topic's
rows, all but the three on § 435.603(h) (line 408); and the Massachusetts v. Oz item, which gained this topic's rows
that apply the review period of § 435.556(a) (line 143). No item for 2027-01-22 by itself.

No docket check ran after the one above, before the commit. Under decision record 0007 the check of 2026-12-08 from
16:55:14 to 17:04:21 UTC stands for this increment: this line was written at 23:33 UTC, within 12 hours of that check's
start, as the build's watch item was. RECAP holds what PACER users have bought or uploaded, and PACER was not checked.

The sources stored: 5 new entries in `docs/domain/sources/MANIFEST.json`, 128 by Python's `len` of its `sources` list
against 123 on main. The manifest records each one's command, size and SHA-256, so the commands here are abbreviated and
the manifest's are the ones run (R6-12). `docs/domain/sources/** -text` in `.gitattributes` (line 4) covers each, so
none needed a `.gitattributes` line of its own, where the plan's Delivers asks for one (R4-15).

- `docs/domain/sources/ecfr/2026-12-04/42-cfr-435.603.xml`, eCFR's XML of 42 CFR 435.603 as of 2026-12-04, 70 lines and
  15,575 bytes, fetched at 2026-12-08T17:53:21Z by `curl` from the eCFR versioner API's full text for title 42, part
  435, section 435.603; byte for byte the inventory's copy and the sizing's of 2026-11-10.
- `docs/domain/sources/ecfr/2026-12-04/29-cfr-500.20.xml`, 29 CFR 500.20 as of 2026-12-04, 77 lines and 21,993 bytes,
  fetched at 17:53:21Z the same way for title 29, part 500. It differs from the sizing's copy only by line 4, the link
  to 2026-23777 (91 FR 75646, published 2026-11-23, effective 2027-01-22, amending § 500.20(h)(4) only), so (s)(1) is
  unchanged. eCFR's titles list at 17:53:12Z gave both titles up to date as of 2026-12-04.
- `docs/domain/sources/govinfo/29-usc-206-2024-edition-2026-12-08.html`, 29 U.S.C. 206 from GovInfo's 2024 United States
  Code, current through 2025-01-06, 267 lines and 61,304 bytes, fetched at 17:53:37Z through GovInfo's link service for
  `uscode/29/206`, which redirected to the edition's page.
- `docs/domain/sources/govinfo/26-usc-45r-2024-edition-2026-12-08.html`, 26 U.S.C. 45R from the same edition, 162 lines
  and 20,301 bytes, fetched at 17:53:38Z the same way. The stored Public Law 119-21 has no line holding "29 U.S.C. 206"
  or "206(a)", and one holding "45R", line 15486, SSA 1902(xx)(2)(G)'s citation, not an amendment (grep).
- `docs/domain/sources/ecfr/2026-12-04/26-cfr-1.45R-1.xml`, Treasury's 26 CFR 1.45R-1 as of 2026-12-04, stored by the
  fix loop under ruling 1: 47 lines and 14,015 bytes, fetched at 2026-12-08T21:11:44Z, its SHA-256 equal to the review's
  copy. Its line 4 limits its definitions to §§ 1.45R-1 to 1.45R-5 and its line 34 is (a)(16), the definition of
  seasonal worker. No row cites it as a Source; the Notes of seasonal-worker-defined and seasonal-basis-defined and the
  45R question quote it.

Each new source is cited outside `docs/domain/sources/`, by `git grep --untracked -c -F <path>` with `.agents/` left
out: the § 435.603 copy in the extract (10 lines), `open-questions.md` (3) and `supporting-regs/README.md` (4); the §
500.20 copy in `SKILL.md` (1), `what-matters-most.md` (1), the extract (4) and `open-questions.md` (3); the 206 copy in
`SKILL.md` (1) and the extract (6); the 45R copy in `rule-extract.md` (1), `what-matters-most.md` (2), the extract (3),
`open-questions.md` (1) and `tests/test_review_pages.py` (1); the 1.45R-1 copy in `SKILL.md` (1), `what-matters-most.md`
(1), the extract (2) and `open-questions.md` (2). Each has 2 lines in the manifest.

Cited and not stored, each with its reason:

- 26 U.S.C. 36B(d)(2)(B), which § 435.603(e) brings in: increment 2.5b's to store, with 26 U.S.C. 61, 85, 86 and 6012
  (decision D4). Since a Note quotes only a stored text, this half's Notes reach it through § 435.603(e)'s own words and
  name it "not stored".
- The IRS page on the small business health care tax credit's full-time equivalents: not stored and not cited (ruling
  1). Its A34 repeats 26 CFR 1.45R-1(a)(16)'s good faith standard, and its A35 is for the credit's count of full-time
  equivalents.
- 26 CFR 54.4980H-1, Treasury's definitions for the employer shared responsibility rule of 26 U.S.C. 4980H: named in the
  45R question's Note, labeled not stored, with no quotation (ruling 16). The hand fixes compared its (a)(39) with 26
  CFR 1.45R-1(a)(16) by script, tags stripped: 82 words each, the same.
- CMS's slide deck "Community Engagement & Inmates of a Public Institution", posted 2026-12-08: not stored, since it
  cites nothing this increment writes (ruling 8); the owner's call 11.
- 29 U.S.C. 203(m), the tipped wage, named in no-tipped-wage-for-the-income-threshold's Note through footnote 42
  (`2026-11094.xml:648`), pointed to only (the call of 2026-11-14 on provisions a topic only points to).

The ledger findings, `docs/domain/research/2026-10-16-policy/ledger.md`, 253 lines and unchanged on the branch (`git
diff main --stat`). The search, repeatable from the repository root: `git grep --untracked -i -F -c` with one `-e` for
each of 45 strings, then `--` and the ledger's path. The strings are the inventory's 33 (435.552, 435.603, income, MAGI,
minimum wage, 580, 7.25, seasonal, 45R, 500.20, 36B, 6012, filing threshold, tax dependent, tax-dependent, household,
SSI, SSDI, social security, unemployment, unearned, self-employ, self employ, gig, poverty, FPL, 5 percent, 5%,
disregard, average, proxy, convert, L2-14); the build's 11 (minimum-wage, self-employment, six-month, 6-month,
month-by-month, retro, 2026, wage, tip, L4-20, L4-19); and L8-20, which report 6 found the build had not mapped (R6-3).
It printed 81 lines at the build's last item, at about 19:38 UTC, and 81 at 22:59:19 UTC for this entry; L8-20's line
144 was already among them, by 435.603. The lines each string hits, from a second run with `-n` per string: 435.552 92,
107; 435.603 144; income 106, 107, 223; MAGI 223; 580 92, 107; 7.25 106; 36B 82; tax dependent 64; household 70, 107,
126, 220, 223; SSI 6, 46, 57, 61, 71, 100, 109, 114, 116, 127, 210, 237; SSDI 116; unemployment 53, 54; 5% 71; proxy
112; convert 106; L2-14 92; six-month 84, 175; 6-month 86, 96, 103, 112; retro 115; tip 63; L4-20 107; L4-19 106; L8-20
144; 2026, 58 lines. No line for minimum wage, minimum-wage, seasonal, 45R, 500.20, 6012, filing threshold,
tax-dependent, social security, unearned, self-employ, self employ, self-employment, gig, poverty, FPL, 5 percent,
disregard, average, month-by-month or wage. Every hit:

- Applied, as rows:
  - `:92` L2-14, the part on "earning at least $580" (44 State renewal pages), burdensome for that part, where §
    435.552(f)(2) measures household income, earned and unearned: monthly-income-at-least-minimum-wage-times-80-hours,
    monthly-income-determined-from-magi-based-household-income,
    monthly-income-counts-earned-and-countable-unearned-income and
    monthly-income-counts-income-of-everyone-in-the-household, each citing the ledger's line and naming no State. It
    corrects no file, as the plan says. L2-14's other parts, on Medicare, recovery programs, birth, tribal lines and the
    Alaska and Hawaii limits, are other topics'.
  - `:107` L4-20, "Household reading of $580" on Arkansas's, New York's, Oregon's, Pennsylvania's and Idaho's pages,
    burdensome, matching § 435.552(f)(2): for the federal rule,
    monthly-income-counts-income-of-everyone-in-the-household and
    monthly-income-determined-from-magi-based-household-income. The States' pages get no row and were not read.
- Applied in part: `:144` L8-20, "README § 4 adds 5 § 435.603 options; the schema carries only predictable changes"
  (R6-3). This half makes § 435.603(h)(2) a State election of
  current-beneficiaries-budget-period-current-monthly-or-projected-annual and (h)(3) of
  budget-period-may-include-reasonably-predictable-future-income and
  reasonably-predictable-changes-option-for-monthly-income, and marks `supporting-regs/README.md` section 4's (h)(3) row
  (line 206). (d)(3), (f)(3)(iv) and (b)'s family size are increment 2.5b's.
- Rejected for this half, each with its reason: `:106` L4-19, Indiana's conversion of income to hours at $7.25, a State
  page outside Colorado, neither direction, the federal rule being
  income-as-work-hours-is-income-divided-by-federal-minimum-wage's and
  income-credited-as-work-hours-combined-with-other-activities'; `:112` L5-2, Colorado's proxy and its 6-month renewals,
  increment 4's; `:223`, the ledger's open question 4, Colorado's member copy against its draft rule, increment 4's.
- Mapped to other topics, as the inventory's section J has them: `:82` L1-9, the premium tax credit bar, dangerous,
  notice-says-consequences-including-premium-tax-credit's, not 36B(d)(2)(B); `:53` and `:54` L4-9 and L4-10, hardship
  unemployment events, 2.3b's; `:64` L8-3, § 435.555(b)(1)(ii), 2.3b's; `:70` L8-10, the caregiver household, 2.1's;
  `:126` L7-7 and `:220`, the ledger's open question 1, the SNAP household, 2.1's and the open question at line 405;
  `:71` L8-11, error-rate penalties and the combination pathway, 2.4's; `:116` L5-12, Colorado's frailty indicators,
  2.2's and increment 4's.
- No finding on SSI: `:6`, `:46`, `:57`, `:61`, `:100`, `:109`, `:114`, `:127`, `:210` and `:237`, "SSI" inside words
  such as session, possible, omission and missing (L2-18 with L8-17, L4-13, L5-21, L3-18, L4-22, L5-8 and L8-19, and
  lines 6, 210 and 237, which are not findings).
- The 56 lines the build's strings added, each read, none on income, the minimum wage, seasonal work or hours from
  income: six-month and 6-month hit L2-2, L2-5, L3-6, L4-14, L5-2 and line 175, on six-month renewals, penalty bars or
  lookbacks, the renewals topic's, 2.7a's or 2.2's; retro hits `:115` L5-9, Colorado's retroactive requests, increment
  4's; tip hits `:63` L7-5 inside "stipulation"; 2026, past 40 lines and so grouped by finding, hits dates in L1-4,
  L1-11 with L3-1, L5-15 and L8-16, L2-4 with L3-11, L2-6 with L4-6 and L6-2, L3-2, L3-4, L3-10, L3-16, L3-17, L4-5,
  L4-7, L4-12, L4-16, L5-1, L5-16 with L6-11, L5-20, L6-3, L6-12, L7-2, L7-4, L7-5, L7-9, L8-13, L8-15, the rest of
  L8-16 and L1-12 with L3-5, and lines that are not findings (the ledger's heading and method, its list of corrections,
  its sources, its open questions 11, 14 and 16, and what it did not verify).

That is 81 lines; no dangerous finding is this half's, and of the hits only L1-9 is marked dangerous. Of the ledger's 35
lines holding "dangerous", 9 match the search's strings (L4-9, L4-10, L4-13, L5-21, L8-3, L8-10, L1-9, L2-14, L5-8),
each another topic's or, for L2-14, dangerous only in its parts outside this topic. `L3-statute-litigation.md`: the
inventory's `grep -n` for 435.552 and 435.603, and a search for 552, 603, income, seasonal and minimum wage, find
nothing, so neither suit's complaint or motion, as the research records them, names a paragraph this half writes.

Each paragraph of 2.5a's Delivers, with the rows that carry it or the reason it has none (inventory labels in brackets):

- Rows for § 435.552(a)(6), (a)(7), (e)(2), (f) and (g), § 435.603(h)(3) with the (h)(1) and (h)(2) it names, 29 U.S.C.
  206(a)(1)(C), 26 U.S.C. 45R(d)(5)(B) and 29 CFR 500.20(s)(1); § 435.603(b), (d), (e) and (f) and the Internal Revenue
  Code sections being 2.5b's. By paragraph:
  - § 435.552(a)(6), `2026-11094.xml:3530` with the lead-in :3523: monthly-income-at-least-minimum-wage-times-80-hours
    [A1]. (a)(7), :3531: seasonal-worker-average-monthly-income-at-least-minimum-wage-times-80-hours [A2], both its
    conditions kept.
  - (e)(2), :3602: work-service-and-program-hours-determined-separately [A3]; (e)(2)(i), :3603:
    income-below-threshold-may-be-counted-as-work-hours [A4]; (e)(2)(ii), :3604:
    income-as-work-hours-is-income-divided-by-federal-minimum-wage [A5].
  - (f), heading :3609 with no words before its (1); (f)(1), :3610:
    monthly-income-at-least-federal-minimum-wage-times-80-hours [A6]; (f)(2), :3612:
    monthly-income-determined-from-magi-based-household-income [A7].
  - (g), heading :3615; (g)(1), :3616: seasonal-worker-average-income-at-least-federal-minimum-wage-times-80-hours [A8];
    (g)(2), :3618: seasonal-average-income-determined-from-magi-based-household-income [A9].
  - § 435.603(h), a heading before its (1) (eCFR copy line 53); (h)(1), :53:
    applicants-budget-period-current-monthly-household-income [C42]; (h)(2), :54:
    current-beneficiaries-budget-period-current-monthly-or-projected-annual [C43]; (h)(3), :55:
    budget-period-may-include-reasonably-predictable-future-income [C41], every condition kept, its verification
    sentence quoted in the Note as 2.6b's.
  - 29 U.S.C. 206(a)(1)(C), GovInfo copy line 21, with (a) at :17, (1) at :18 and (A) at :19:
    federal-minimum-wage-7-25-an-hour [D1]. 26 U.S.C. 45R(d)(5)(B), :67 and :68: seasonal-worker-defined [D2]. 29 CFR
    500.20(s)(1), eCFR copy :61 with the (s) lead-in :60: seasonal-basis-defined [D3].
  - The preamble, section II.C.8: :631 and :634, applicable-minimum-wage-is-federal-rate-in-effect-when-applied [B1];
    :637 with footnote 42 at :648, no-tipped-wage-for-the-income-threshold [B2]; :652,
    no-youth-introductory-wage-for-the-income-threshold [B3], with :654 [B4] folded into it; :656 and :660,
    no-state-minimum-wage-for-the-income-threshold [B5]; :660 [B6], folded into seasonal-worker-defined and
    seasonal-basis-defined, its last sentence a Source of the B5 row; :662,
    monthly-income-means-household-income-used-for-medicaid-eligibility [B7]; :664 and :666,
    monthly-income-not-only-earned-income [B8]; :669 to :671,
    magi-methods-for-community-engagement-income-no-separate-determination [B9], with :681 [B15] folded into its Note
    (decision D7); :673, magi-methods-for-every-applicable-individual-including-demonstrations [B10]; :674,
    monthly-income-counts-earned-and-countable-unearned-income [B11] and
    monthly-income-counts-income-of-everyone-in-the-household [B12]; :676 and :678,
    monthly-income-taken-for-each-month-of-the-review-period [B13], with the $650 example of :680 [B14] folded into it;
    :683 and :685, reasonably-predictable-changes-option-for-monthly-income [B16]; :688 and :690,
    predictable-changes-method-must-be-used-for-monthly-income-where-elected [B17]; :692,
    prorated-income-is-the-monthly-income-for-seasonal-workers-where-elected [B18]; :693,
    predictable-changes-method-used-the-same-way-for-eligibility-and-compliance [B19]; :695,
    seasonal-average-is-the-6-months-before-the-month-assessed [B20], with the July example of :697 [B21] folded into
    it; :699, seasonal-average-at-renewal-taken-for-each-month-assessed [B22]; :700 and :701,
    income-credited-as-work-hours-combined-with-other-activities [B23], with :701's "We reiterate" sentence [B25] folded
    in as its fourth Source; :701, income-as-hours-only-below-threshold-without-information-on-hours [B24].
  - The reasons for each fold: B4, ex parte verification is § 435.557 and section II.I.6, 2.6a's and 2.6b's (decision
    record 0015's third exception), and its point here is the B3 row's; B6, it restates the statute and regulation the
    two definition rows cite; B14 and B21, each applies a row's reading to one set of facts and adds no rule; B15, :681
    states CMS's intent ("our intent is for States to use data sources and programming logic readily available") and
    sets nothing a person or a State must do; B25, it states as a rule what B23's example shows.
  - The inventory marked 12 candidates "or folds" (`inventory.md`, section B: B4, B6, B9, B12, B14, B15, B16, B18, B21,
    B23, B24, B25), and with A6 and A8 in section A. Kept as rows, each with its reason (R6-2): A6 and A8, whose words
    differ from (a)(6) and (a)(7) ("applicable Federal minimum wage requirement", "six months"), as 2.4 kept (a)(5) and
    (e); B9, since its Rule gives the preamble's bar on a separate income determination after a person is found
    income-eligible for the adult group (:669 to :671), which no regulation row says; B12, since its Rule gives the
    preamble's reading that household income includes the income of every individual in the household although the
    statute speaks of the individual's income (:674), the reading L4-20 turns on; B16, since (h)(3) says "the agency may
    adopt" and names no State plan election, no tie to § 435.552(f) and (g) and no period, which :683 gives; B18, apart
    from B17, since :692 says what the seasonal average effectively is in a State with a methodology; B23, since its
    Rule gives the $380 example and says hours from income under 80 must be combined with another activity's (:700,
    :701), against the error section 12's entry 6 names; and B24, apart from A4, since its condition is "information"
    where (e)(2)(i) says "documentation". The reasons for B9, B12 and B23 are this entry's, read from each row's Rule,
    since the build gave none.
  - The paragraphs the plan names are all the rule holds on income and seasonal workers, by the inventory's search of
    the rule text, lines 3480 to 4420 (18 hits, its section A).
- Two open questions, on § 435.603(d)(4)'s 5 percentage points against the $580 and on the 2026 filing threshold: no
  rows here; both increment 2.5b's, with its rows on (d)(4), (d)(2) and 26 U.S.C. 6012(a)(1) (decision record 0015,
  decision D6).
- The open question on projected annual household income under § 435.603(h)(2): "In a State that bases a current
  beneficiary's eligibility on projected annual household income, which income is used for a month assessed for
  community engagement?" (line 1635), raised by current-beneficiaries-budget-period-current-monthly-or-projected-annual
  and monthly-income-taken-for-each-month-of-the-review-period.
- Sources stored as served, each with a manifest entry: the five above. The `.gitattributes` line the paragraph asks for
  is covered by `docs/domain/sources/** -text` (R4-15). 26 U.S.C. 36B, 61, 85, 86 and 6012, with the mark on 36B and
  Public Law 119-21, are 2.5b's.
- `supporting-regs/README.md` section 1 kept, its 1.5 on § 435.603(h)(3) corrected where it said more than the stored
  text (below); 1.1, 1.2 and 1.4 are 2.5b's. Of section 4's five options, (h)(2) is the State election of
  current-beneficiaries-budget-period-current-monthly-or-projected-annual, and (h)(3) of
  budget-period-may-include-reasonably-predictable-future-income and
  reasonably-predictable-changes-option-for-monthly-income; (d)(3), (f)(3)(iv) and (b)'s family size are 2.5b's.
- The topic file, whose first line is `# Monthly income, income counted as work hours, and seasonal workers`: 307 lines
  by `wc -l`, 34 rule items by `grep -c '^- '`, an opening of 35 lines before its first `##`, and seven groups. Its item
  under `## Topics` in `SKILL.md` (line 60) is 40 words after its "):" by `split`, the rule earlier entries used,
  against the plan's about 25 (R6-1: the build's "29" was a miscount). The description gained ", or enough income",
  completing the clause on what counts: 972 characters by Python's `len`, 954 on main, under 1,024.
- The review pages' links: `CFR_PART` in `scripts/review_pages/constants.py` takes title 29, and `USC_PART`'s section
  group takes a capital letter, with the lookup lowered in `links.py`, so 26 U.S.C. 45R(d)(5)(B) and 29 CFR 500.20(s)(1)
  link through `source_address`. Cases for 45R, 36B, 5000A and title 29 joined
  `test_links_each_kind_of_part_and_leaves_the_rest_as_text`. The Formats under "The review pages" in
  `docs/epics/0001-policy-corpus/design.md` say so, with dated marks.
- The review page, listed on the landing page, and its 9 start-here rows under the key `income-and-seasonal-work`,
  above. Its orientation is 1,042 words by `split`, with 5 entries in `ORIENTATION_QUESTIONS`, in the orientation's
  order. It names the requirement at first mention (R5-4) and says household income under MAGI "has no rows yet; later
  rows will give it".
- `what-matters-most.md` section 12's 8 entries: this half's 4, each a row with the error quoted in its Note; the other
  4 are 2.5b's. By row, at the lines the rows cite:
  - Entry 1, "Only earned income counts" (line 745): monthly-income-not-only-earned-income.
  - Entry 6, "Hours and income are either/or" (766): income-below-threshold-may-be-counted-as-work-hours,
    income-as-work-hours-is-income-divided-by-federal-minimum-wage and
    income-credited-as-work-hours-combined-with-other-activities.
  - Entry 7, "Seasonal work means ≤ 6 months a year" (767): seasonal-worker-defined and seasonal-basis-defined; the
    cell's Added mark names the 45R question and, under ruling 1, says Treasury's regulation sets no count of months
    either.
  - Entry 8, "The 6-month seasonal average includes this month" (768):
    seasonal-worker-average-income-at-least-federal-minimum-wage-times-80-hours,
    seasonal-average-is-the-6-months-before-the-month-assessed and
    seasonal-average-at-renewal-taken-for-each-month-assessed.
  - Each error is quoted in its rows' Notes, the "≤" included. Ruling 9 changed how the corrections are given: the build
    quoted them without the file's bold markup, so each quote matched its line only once the `**` was taken out, and
    main's rows paraphrase corrections. In all 8 Notes the correction is now a paraphrase with no quotation marks: "with
    the correction that MAGI-based household income counts earned and unearned income"; "with the correction that hours
    and income combine, and income below the threshold may be credited as hours"; "with the correction that no such test
    exists, the two named groups being inclusive examples only, and that there is no verification rule"; and "with the
    correction that the assessed month is excluded". The fix summary named 3 corrections in 5 rows; the Opus fix check
    and the orchestrator's own sweep found 4 in 8. Of the section's 28 entries, 20 had rows on main and these 4 now do,
    so 24 have rows.
- L2-14's part on "earning at least $580 a month", and L4-20, as rows: above, under the ledger findings.
- The pointers: `rule-extract.md` 2.1, 2.5 and 2.7, section 10's parameters on these paragraphs, and
  `what-matters-most.md` section 5's subsection "Combination, and the income-to-hours proxy", below. `rule-extract.md`
  2.6 and `what-matters-most.md` section 6 are 2.5b's to point.
- The pointer for `what-matters-most.md` section 12: 2.5b's, since 4 of its entries are 2.5b's rows.
- The inherited notice rows, the 2.7a row and 2.4's five rows: under the inherited rows, below.

What each paragraph and provision brings in, and how decision record 0015 handled it:

- (a)(6), (f)(1), (a)(7) and (g)(1) bring in 29 U.S.C. 206(a)(1)(C): rowed, federal-minimum-wage-7-25-an-hour.
  206(a)(1)(A) and (B), the earlier rates, left out under 0015's first exception, since the preamble reads the rate as
  "the single, general minimum wage at section 6(a)(1)(C)" (:652); (A)'s date is a Source of the row for its antecedent
  only (R1-5). 206(g), the youth wage, quoted in the B3 row's Note from the stored copy (:46). 29 U.S.C. 203(m), the
  tipped wage, pointed to only. The $580 and the $7.25 as numbers: 0015's second exception, a published figure, cited in
  Notes.
- (a)(7) and (g)(1) bring in 26 U.S.C. 45R(d)(5)(B): rowed, seasonal-worker-defined, its lead-in "For purposes of this
  subsection" (:64) quoted, and (d)(5)(A)'s 120 days quoted in the Note as a rule for the employer's credit.
  45R(d)(5)(B)'s "as defined by the Secretary of Labor" brings in 29 CFR 500.20(s)(1), which the preamble names (:660):
  rowed, seasonal-basis-defined, whose Note gives § 500.20's scope, "For purposes of this part:" (line 5, R4-2), and
  quotes (s)(3) and (s)(4) (lines 63 and 64, ruling 5). (s)(2) is not reached, since 45R names (s)(1) alone; (r)'s
  "Seasonal agricultural worker" is not named; "agriculture" and "agricultural labor" are not defined in § 500.20, an
  inference from its terms. Treasury's 26 CFR 1.45R-1(a)(16) is not brought in by 0015: 45R(i) gives the Secretary of
  the Treasury authority to prescribe regulations "to carry out the provisions of this section" (45R copy :120 and
  :121), which is not "as defined at", a citation of 1.45R-1 or a named Act, and neither § 435.552 nor the preamble
  names 1.45R; it is stored and cited in Notes as Treasury's reading for the credit's sections (ruling 1).
- (f)(2) and (g)(2) bring in § 435.603 through "as defined at": (h)(1), (h)(2) and (h)(3) rowed in this half (decision
  D3); (b)'s family size, (d), (e) and (f) quoted in Notes from the stored eCFR copy and named as 2.5b's (0015's third
  exception); 26 U.S.C. 36B(d)(2)(B), which (e) brings in, named "not stored" (decision D4). (f)(2) and (g)(2) also
  apply the review period of § 435.556(a), 2.7a's, named in Notes (third exception).
- (h)(3)'s last sentence, on verifying reasonably predictable changes, quoted in C41's Note as 2.6b's, §§ 435.940 to
  435.965 (third exception).
- The preamble brings in SSA 1902(xx)(2)(F) and (G), quoted in A1's, A2's and B5's Notes from the stored Public Law
  119-21 (`:15477` to `:15485`, R1-4); SSA 1902(e)(14)(A) and (D), pointed to only in B8's Note, with the stored 42
  U.S.C. 1396a copy quoted at :481; ex parte verification under § 435.557, section II.I.6 and the preamble's :1848, as
  2.6a's or 2.6b's (B4's fold, B20's Note).
- Nothing in this half was cut under 0015's first exception but 206(a)(1)(A) and (B), with the reason above.

Text of other increments quoted or named in Notes, each with its row and the decision record that covers it (0015's
third exception for each, and for 2.7a's rows also decision record 0017, which built topic 2.7 before this one):

- Increment 2.5b, § 435.603: (d)(1) at the eCFR copy's :15 in monthly-income-determined-from-magi-based-household-income
  and monthly-income-counts-income-of-everyone-in-the-household; (e) at :20 in the first; (b)'s family size at :10 in
  applicants-budget-period-current-monthly-household-income; 36B(d)(2)(B) named not stored in the first.
  monthly-income-counts-income-of-everyone-in-the-household also quotes section 12's "The whole household's income
  counts" (line 748, entry 4, 2.5b's), with its correction left to 2.5b. The topic file's opening and the orientation
  quote (d)(1)'s opening words (ruling 4).
- Increment 2.4: work-service-and-program-hours-determined-separately names combination-of-activities-defined,
  school-hours-combined-only-when-less-than-half-time, less-than-half-time-hours-calculated-under-d,
  hours-added-together-for-the-total, work-at-least-80-hours and unpaid-work-other-than-community-service;
  monthly-income-at-least-minimum-wage-times-80-hours and seasonal-average-at-renewal-taken-for-each-month-assessed name
  one-or-more-ways-meets-the-requirement-for-a-month; income-credited-as-work-hours-combined-with-other-activities names
  combination-of-activities-defined, combination-of-activities-at-least-80-hours and hours-added-together-for-the-total;
  income-as-hours-only-below-threshold-without-information-on-hours names
  self-employment-and-independent-contracting-are-work.
- Increment 2.7a: monthly-income-determined-from-magi-based-household-income names
  applicant-shows-one-to-three-consecutive-months-before-application,
  enrollee-shows-one-or-more-months-whether-or-not-consecutive,
  enrollee-review-period-at-renewal-without-more-frequent-checks, enrollee-review-period-with-more-frequent-checks and
  review-period-on-becoming-applicable-after-change-in-circumstances;
  seasonal-average-is-the-6-months-before-the-month-assessed names the first four;
  seasonal-average-at-renewal-taken-for-each-month-assessed names enrollee-meets-it-in-any-months-of-the-review-period
  and the two renewal review-period rows.
- Increments 2.6a and 2.6b: seasonal-worker-defined leaves section 12's "no verification rule" to them;
  budget-period-may-include-reasonably-predictable-future-income quotes (h)(3)'s verification sentence; the B4 fold and
  seasonal-average-is-the-6-months-before-the-month-assessed's quote of :1848; and `rule-extract.md` 2.7's claim on
  verification, kept after its pointer with a mark naming them.

The open questions this increment raised, each with its Raised:

- "In a State that bases a current beneficiary's eligibility on projected annual household income, which income is used
  for a month assessed for community engagement?" Raised 2026-12-08 by
  current-beneficiaries-budget-period-current-monthly-or-projected-annual and
  monthly-income-taken-for-each-month-of-the-review-period.
- "Are the hours for work calculated from income under 42 CFR 435.552(e)(2)(ii) rounded, and how?" Raised 2026-12-08 by
  income-as-work-hours-is-income-divided-by-federal-minimum-wage and
  income-credited-as-work-hours-combined-with-other-activities. The preamble credits 52 hours for $380 at $7.25, which
  divides to 52.41 (HourKeep's arithmetic).
- "May a State calculate work hours from income when it has information on the hours a person worked but no
  documentation of them?" Raised 2026-12-08 by income-as-hours-only-below-threshold-without-information-on-hours and
  income-below-threshold-may-be-counted-as-work-hours.
- "Is a worker outside agriculture and holiday retail whose work comes only at certain seasons a seasonal worker under
  26 U.S.C. 45R(d)(5)(B)?" Raised 2026-12-08 by seasonal-worker-defined and seasonal-basis-defined.
- "In a State with a reasonably predictable changes methodology, which income is a seasonal worker's for a month
  assessed, where the prorated income of that month and the average of the prorated incomes of the 6 months before it
  differ, or where the methodology does not reach their income?" Raised 2026-12-08 by
  prorated-income-is-the-monthly-income-for-seasonal-workers-where-elected and
  seasonal-worker-average-income-at-least-federal-minimum-wage-times-80-hours.

The passages pointed, each a "Now rows ... (2026-12-08)" pointer, each claim with the row that carries it. Lines by `wc
-l`, main then now: `rule-extract.md` 950 to 925, `what-matters-most.md` 899 to 896, `supporting-regs/README.md` 224 to
231.

- `rule-extract.md` 2.1, "The seven pathways" (pointer at line 107). A person meets the requirement for a month by one
  or more ways: one-or-more-ways-meets-the-requirement-for-a-month. Work, 80 hours: work-at-least-80-hours. Community
  service, 80 hours: community-service-at-least-80-hours. A work program, 80 hours: work-program-at-least-80-hours.
  School at least half-time, no hours: educational-program-at-least-half-time. Any combination, 80 hours:
  combination-of-activities-at-least-80-hours. Monthly income of at least the federal minimum wage times 80:
  monthly-income-at-least-minimum-wage-times-80-hours. A seasonal worker's average over the preceding 6 months:
  seasonal-worker-average-monthly-income-at-least-minimum-wage-times-80-hours. "States must make all seven available":
  state-must-offer-every-way-to-meet-the-requirement. Nothing kept.
- `rule-extract.md` 2.5, "Combination of activities" (pointer at 184). Work, service and program hours determined
  separately, by time on the activity in the month: work-service-and-program-hours-determined-separately. Then added
  together: hours-added-together-for-the-total and combination-of-activities-defined. School combined only below
  half-time: school-hours-combined-only-when-less-than-half-time; not at half-time or more:
  no-combining-school-hours-when-at-least-half-time. Income below the threshold, no documentation of hours, the agency
  may credit hours, with a reasonable method to allocate them between household members:
  income-below-threshold-may-be-counted-as-work-hours. Income divided by the federal minimum wage:
  income-as-work-hours-is-income-divided-by-federal-minimum-wage. $380 divided by $7.25, 52 hours, 28 more needed:
  income-credited-as-work-hours-combined-with-other-activities. Only below the threshold and with the hours unknown:
  income-as-hours-only-below-threshold-without-information-on-hours, with
  income-below-threshold-may-be-counted-as-work-hours. Nothing kept.
- `rule-extract.md` 2.7, "Seasonal workers" (pointer at 234). Defined by 26 U.S.C. 45R(d)(5)(B), on a seasonal basis as
  defined by the Secretary of Labor, including 29 CFR 500.20(s)(1)'s workers and holiday retail workers:
  seasonal-worker-defined and seasonal-basis-defined. Two paths by State election:
  reasonably-predictable-changes-option-for-monthly-income and
  budget-period-may-include-reasonably-predictable-future-income (§ 435.603(h)(3)). "Most states do":
  predictable-changes-method-used-the-same-way-for-eligibility-and-compliance, whose Note gives the count of States as
  the preamble's. Prorated across up to 12 months, with the $500 and $1,200 example giving $600 a month:
  predictable-changes-method-must-be-used-for-monthly-income-where-elected. Without the election, the average of the 6
  months before the month assessed, which is not among them:
  seasonal-worker-average-income-at-least-federal-minimum-wage-times-80-hours and
  seasonal-average-is-the-6-months-before-the-month-assessed. The July example, December through May, $500 against $580:
  seasonal-average-is-the-6-months-before-the-month-assessed, with B21 folded in. At renewal, each month assessed:
  seasonal-average-at-renewal-taken-for-each-month-assessed. Kept after the pointer, each with an Added mark: "Those two
  categories are inclusive examples, not a closed test." (line 243), naming the 45R question; and "The IFC provides no
  verification rule for seasonal-worker status anywhere." (249), saying no row covers it yet and the rows on
  verification are 2.6a's and 2.6b's. Dropped: the paragraph on an earlier draft of the file and its "user-favorable",
  editorial; and "**not** compliant for June", where the preamble says "not considered to be demonstrating community
  engagement in June based on the 6-month average" (:697).
- `rule-extract.md` section 10, the parameters on these paragraphs. The build left the table unchanged, and its draft
  said each row matched a row's State election, which was untrue for the first (R4-13). Now: "Income-to-hours proxy"
  (line 748), main's "**may** (user-favorable)" corrected to "**not used**: where the State has not chosen, no hours are
  calculated from income, in income-below-threshold-may-be-counted-as-work-hours", with a dated mark quoting the old
  words; "Reasonably predictable changes methodology" (749) and "Federal minimum wage" (757), each with an Added mark
  naming reasonably-predictable-changes-option-for-monthly-income and federal-minimum-wage-7-25-an-hour.
- `what-matters-most.md` section 5's subsection "Combination, and the income-to-hours proxy" (pointer at 428).
  Determined separately, then added together: work-service-and-program-hours-determined-separately and
  hours-added-together-for-the-total. School combined only below half-time:
  school-hours-combined-only-when-less-than-half-time. Income below the threshold with no documentation, the agency may
  credit hours: income-below-threshold-may-be-counted-as-work-hours. The formula:
  income-as-work-hours-is-income-divided-by-federal-minimum-wage. Combined with other activities, $380 and 52 hours:
  income-credited-as-work-hours-combined-with-other-activities. The three qualifications, a State option, an allocation
  between household members and only below the threshold with the hours unknown:
  income-below-threshold-may-be-counted-as-work-hours and
  income-as-hours-only-below-threshold-without-information-on-hours. "Hours and income are not mutually exclusive":
  income-credited-as-work-hours-combined-with-other-activities, which quotes section 12's entry 6. Kept: the upper-bound
  sentence with 'Say "up to", never "about"' (line 438), with an Added mark calling it an inference from the allocation
  (e)(2)(i) requires, which no row states. Dropped: "§ 435.552(e)(2) is the provision most likely to help someone and
  least likely to be mentioned" and "Any design or explanation that forces an either/or choice is stricter than the rule
  and against the person's interest", editorial.

Corrected or marked in place, each with a dated mark quoting main's words and the source's lines:

- `what-matters-most.md` section 6's item 1 (from line 544): main's "This is the more favourable path and goes
  unmentioned almost everywhere." now gives the preamble's example in its two kinds of State. As ruling 11 fixed it
  after FC-O-3, in the shorter words of ruling 17: "a 12-month methodology for increases and decreases gives $750 a
  month for a worker who applies in December or in July, and a State without one gives $500 for June when the worker
  applies in July (item 2)" (:692, :695, :697), with :693's "may result in some seasonal workers not reaching the $580
  per month". "The path goes unmentioned almost everywhere." is kept, with "(Unverified 2026-12-08: no stored source
  holds this; no source was searched for how often the path is mentioned.)" (R3-6). Section 6's 45R callout (from line
  533) gained an Added mark naming the 45R question.
- `what-matters-most.md` section 12's entry 7 (line 767): main's "**No such test exists.**" stays, and the cell's Added
  mark names the 45R question, says the stored definitions set no count of months and no definition by the Secretary of
  Labor beyond 29 CFR 500.20(s)(1) is stored (R1-6), and that Treasury's 26 CFR 1.45R-1(a)(16) sets none either (ruling
  1).
- `supporting-regs/README.md` 1.5's callout (lines 126 to 128): "is exactly what a HourKeep income record is" became
  that a record "may show" it and that whether it does is the agency's determination; its suggested copy (135 to 141),
  "is holding one of the three named evidence bases" and "may qualify you for a more favorable method", reworded the
  same way (eCFR copy :55, `2026-11094.xml:693`); section 4's table row on the methodology (206), "and the window" kept
  with an Added mark that (h)(3) names no window and the preamble's 12 months are at :683; section 5 (220 to 223), "the
  evidence that unlocks a more favorable methodology" corrected the same way.
- `docs/domain/cms-2454-ifc/state-options.md:292`, `incomeToHoursProxyAvailable`: the value `true` is kept, since
  increment 4 retires the file and the default is the old software's choice; an Added mark says where the State has not
  chosen the rows calculate no hours from income, in income-below-threshold-may-be-counted-as-work-hours (an inference
  from the paragraph's "may"), and that the note below gives the file's reason for defaulting on (ruling 14, FC-O-6).
- `references/work-service-programs-and-school.md`, main's words "have no rule items here" on (a)(6), (a)(7) and (e)(2)
  (lines 9 to 12): an Added mark naming this topic file (R4-12).
- Section 12's whole pointer, `rule-extract.md` 2.6 and `what-matters-most.md` section 6's pointer are 2.5b's.
  `rule-extract.md` 2.6's "(91 FR 33348, at `2026-11094.txt:674`)", now line 218, is left to 2.5b's pointer and not
  called wrong, 33348 being the document's first page (decision D10).
- The open questions this half wrote, each searched for in the older files in other words: only the 45R question was
  stated as settled, in `rule-extract.md` 2.7's kept sentence, `what-matters-most.md` section 6's callout and section
  12's entry 7, and each now has an Added mark naming it.

The old-wording search, run again at 23:16:40 UTC on 2026-12-08 after the last tracked edit, ruling 17's, one command
per string: `git grep --untracked -n -F '<string>' -- docs/domain .kiro scripts docs/epics/0001-policy-corpus/design.md
':!docs/domain/sources' ':!docs/domain/research'`. Its 25 strings: "is exactly what a HourKeep income record is", "is
holding one of the three named evidence bases", "may qualify you for a more favorable method", "the evidence that
unlocks a more favorable methodology", "This is the more favourable path", "not compliant for June", "**may**
(user-favorable)", "projection divided by 12", "Their words differ", "none other was searched for", "No search was made
beyond", "no search beyond that review's was made", "is increment 2.5b's and has no rows yet", "combining income with
hours, (e)(2), is", "Income from self-employment as its own way to meet the requirement is",
"what-matters-most.md:773.", "counts once for each", "and the 6-month average gives $500 for June", "leaving out a
foreman", "some income and some household members' income are not counted", "The definition sets no count of months",
"119hr1enr-title7-part3.md:586", "119hr1enr-title7-part3.md:588", the Source form `29-cfr-500.20.xml:60 "(s) <I>` and
`with the correction "`. Each old wording appears only in its dated mark: `supporting-regs/README.md:139`, `:140` and
`:222`; `what-matters-most.md:550` and `:551`, where the mark's words wrap across the two lines, so the search finds
them by joining them; `rule-extract.md:748`; the extract's `:62`, `:7847` and `:9031`. "Their words differ" stands once
more, at `open-questions.md:952`, main's question on the review period after a change in circumstances, another subject.
The other 16 strings appear nowhere. The claims inside this branch's own words that the review and fix checks changed,
which carry no mark (the rule items, the orientation, the new questions' fields, the Notes' paraphrases under ruling 9
and the conditions under ruling 10), were checked by reading `git diff main` on those files and by the hand fixes' own
search for their replaced words, which found no copy left.

The inherited rows rechecked and compared, under the plan's recheck items, with the line of each now. A script comparing
each main `### ` block with the working tree finds 7 of main's rows changed and none of main's open questions; no Rule
of main's changed.

- notice-says-how-to-show-compliance (504) and adverse-notice-names-both-failures (830): not changed. Each State
  election points to "the State election fields of the rows on § 435.552 and § 435.556(a)", and
  monthly-income-determined-from-magi-based-household-income's field names the (h)(2) and (h)(3) choices, so the pointer
  reaches this half's elections, (e)(2)(i)'s option through the rows on § 435.552(e)(2).
- community-engagement-is-a-condition-of-eligibility (9382, 2.7a's, decision record 0017): changed. Its words agree with
  monthly-income-at-least-minimum-wage-times-80-hours and
  seasonal-worker-average-monthly-income-at-least-minimum-wage-times-80-hours; a sentence naming them added, with an
  Added mark.
- 2.4's one-or-more-ways-meets-the-requirement-for-a-month (7715), work-for-money (8348) and
  combination-of-activities-defined (8860): changed. Words agree; a sentence naming this half's rows added to each, with
  an Added mark.
- 2.4's combination-of-activities-at-least-80-hours (7820): corrected. "combining income with hours, (e)(2), is
  increment 2.5's." said more than (e)(2), whose lead-in determines each activity's hours separately (:3602), and left
  out that (e)(2)(i) is the agency's option ("may", :3603). The Note now names A3's, A4's, A5's and B23's rows, with a
  Corrected field (line 7847).
- 2.4's self-employment-and-independent-contracting-are-work (9007): corrected. "Income from self-employment as its own
  way to meet the requirement is § 435.552(a)(6), increment 2.5's" said less than the rows: the income (a)(6) measures
  is the MAGI-based household income of (f)(2) (:3612). The Note now names A1's, A7's and A4's rows and says what
  MAGI-based income includes is § 435.603(e)'s, 2.5b's, with a Corrected field (line 9031).
- notice-response-period (32), increment 1's, not named by the plan: its Added sentence of 2026-12-01 pointed to
  `what-matters-most.md:773`, which the pointers' shortening of the file moved to :770; the build changed the number in
  place, and the fix loop gave it a Corrected field (line 62) quoting the old pointer (R1-7).
- individual-acting-on-behalf-defined (5861): unchanged, 2.5b's to recheck; it sits under the topic on exceptions for a
  month and cites § 435.555(b)(2). A wider scan of every row before the new topic, for this half's paragraphs, lines and
  words, found five more rows, each on another provision (hearing-required-on-request, ada-record-of-impairment-defined,
  frailty-verification-data-privacy, treatment-program-verification-data-privacy, work-program-trade-act-section-236),
  none compared.
- Open questions rechecked, none settled, none changed: "What does household mean in the SNAP exclusion of 42 CFR
  435.554(c)(7)?" (405), whose household monthly-income-counts-income-of-everyone-in-the-household calls § 435.603(f)'s,
  not SNAP's; "While the personal exemption amount is zero, is a person someone's tax dependent under 42 CFR 435.4?"
  (643, reached only through 2.5b); and the two on the review period at 950 and 978, which this half's rows apply and do
  not answer.

Deviations from the plan:

- Open questions: 5 new, where the plan's Delivers names one for this half, the one on projected annual income. The two
  it named first, on § 435.603(d)(4)'s 5 percentage points and on the 2026 filing threshold, went to increment 2.5b with
  their rows (decision D6, decision record 0015). The other four are the build's three, on rounding, on documentation
  against information and on 45R, and ruling 2's.
- Sources: 26 CFR 1.45R-1, beyond the plan's list, stored under ruling 1 and cited in Notes only. 26 U.S.C. 36B, 85 and
  6012, on the plan's list, are 2.5b's (decision D4). No `.gitattributes` line was added for any source, since
  `docs/domain/sources/** -text` covers them (R4-15).
- Passages left to 2.5b: `rule-extract.md` 2.6, "Monthly income", and `what-matters-most.md` section 6's pointer, which
  the plan's 2.5 Delivers names, and the pointer of section 12 (decision record 0015's split). Section 6's item 1 was
  corrected in place here, and its 45R callout marked, since this half's rows carry those claims.
- Files the plan's pointer paragraphs do not name took dated marks: `state-options.md:292` (ruling 14),
  `references/work-service-programs-and-school.md` (R4-12) and notice-response-period's Corrected field (R1-7). The
  plan's 2.5b projection mark was corrected in place by the fix loop under ruling 7, its words being this branch's.
- The build's own checks, in its last item, found and fixed four defects in place: 57 blank lines missing around the 34
  new row headings; six Note quotes in five rows with an ordinary space after "§" where the June 3 XML has a thin space
  (U+2009), now quoted without the "§"; two Note quotes opening with a capital the source does not have, each now after
  "Its"; and one Note line in `open-questions.md` of 173 characters, split in two.
- Beyond the corpus files: the generator (`scripts/review_pages/constants.py`, `links.py`), the checker's data
  (`scripts/corpus_check/constants.py`, a fifth `CHOICE_PAIRS` pair), the tests (`tests/test_review_pages.py`,
  `tests/test_choice_facts.py`) and the epic design's link Formats (title 29 of the CFR, and a capital letter in a
  U.S.C. section, each with a dated mark).
- `SKILL.md` is 480 lines by `wc -l` against the Formats' 500 (421 on main) and 6,143 words by `wc -w` (5,703 on main);
  the standing constraints let it pass the target of about 1,500 words until increment 5. Its Topics item for this topic
  is 40 words after its "):", against the plan's about 25 (R6-1).
- The topic file is 307 lines for 34 rule items, 267 after the build and 307 after the review's fixes, under 800. The
  inventory had projected 326 to 473.
- The inventory set the checklist `"blocked": "record"`, reading decision record 0016 as keeping one topic file for a
  split topic. That rule is the plan's, at its 2.3b and 2.6b sections, and 0016 says nothing of a split topic (0016 :28
  to :31), as decision D12 decides; the inventory and its done_note are left as written, as records. The orchestrator
  let 2.5a start before the owner answers on draft decision record 0020 (decision D11).
- The plan-split item named individual-acting-on-behalf-defined as a row of the topic on exceptions for a month, where
  the plan's item names it among 2.7a's and 2.7b's: it sits under that heading and cites § 435.555(b)(2).
- Three older analysis files changed length with their pointers and marks: `rule-extract.md` 950 to 925 lines,
  `what-matters-most.md` 899 to 896, `supporting-regs/README.md` 224 to 231. The 12 references into section 12 from the
  extract, one in each of 10 new rows and 2 in notice-response-period, its Note and its Corrected field, by `grep -o`
  (R6-9), and the 4 in the plan's 2.5a and 2.5b sections, give section 12's lines as 745 to 768 and 770; the plan's
  older Done entries keep the old numbers.
- The plan's fresh-session expected answer names the rows on (g)(1) and (g)(2); three of the four runs missed one or
  both, recorded above, not tuned for.

Still unverified, each as it stands:

- The Department of Labor's site was not searched for a definition of "seasonal basis" for 26 U.S.C. 45R. The questions
  pass's eCFR search found no definition by the Secretary of Labor; the open question on 45R stands on that.
- That Public Law 119-21 amends neither 29 U.S.C. 206 nor 26 U.S.C. 45R in words the string searches miss; that
  2026-23777 is the only document since 2026-12-04 touching § 500.20 or § 435.603; that uscode.house.gov serves no more
  current text (from the inventory, not refetched).
- That eCFR's fragment `#p-500.20%28s%29%281%29` lands on (s)(1) of the live page; it is built as the other titles' are,
  not fetched.
- The 91 FR page of each preamble and rule line, taken from the inventory's markers and rechecked by `grep -n` of
  PRTPAGE.
- 26 U.S.C. 36B(d)(2)(B)'s words, not stored, so "countable unearned income" rests on the preamble and § 435.603(e)'s
  lead-in. Whether self-employment income counts in MAGI-based income, SSI's place in gross income, child support's
  exclusion, the IRS's 2026 filing threshold and whether tips stay in adjusted gross income under Public Law 119-21: not
  read, 2.5b's.
- That no 2.7a row on § 435.556(a) needs naming beyond those named, and that no row carries
  seasonal-average-at-renewal-taken-for-each-month-assessed's "continue assessing each month" beyond
  enrollee-meets-it-in-any-months-of-the-review-period: by grep only.
- 52.41 hours for $380 at $7.25 is HourKeep's arithmetic, not a source's. Whether any State publishes its method of
  allocation under (e)(2)(i) was not searched.
- That the skill's State-election sentences say no more than their rows' fields, and the orientation no more than its
  rows' Rules: compared by reading, not by script. The generated pages were searched and counted, not read in full, and
  the rendering of the inherited rows' new Corrected fields was not viewed.
- The orientation and the generated page were not read against `docs/content-standard.md`.
- The review's cold reader read the orientation as a policy expert would: its first sentence did not name the
  requirement and "increment 2.5b's" meant nothing to that reader, and both were fixed for this page (R5-4).
- The State pages L4-20 records were not read; monthly-income-determined-from-magi-based-household-income's "which
  matches this paragraph" is the ledger's finding, not a reading of those pages.
- Of the quoted strings in new or changed Notes not written as `path:line "words"`, the build's script placed 36 on a
  nearby cited line, and 56 in a source file the Note names without a nearby line number; the 56 were looked over, not
  compared one by one.
- Whether Colorado's 12-month average in HCPF's FAQ is a methodology under § 435.603(h)(3), which
  prorated-income-is-the-monthly-income-for-seasonal-workers-where-elected covers.
- That 26 CFR 54.4980H-1 is the rule of 26 U.S.C. 4980H, taken from ruling 16. The non-ASCII space after "§" at
  `2026-11094.xml:3618` was quoted around, not identified.
- R6-16 and R6-17, CMS's inmates deck listing and Colorado's "n/a": the verification log's fetch of medicaid.gov
  answered 403, so both rest on the do-it reviewer's fetches.
- The section-12-and-ledger item's start time, not taken.
- Anything filed or published after 17:04:21 UTC on 2026-12-08 beyond the two events above, and anything the courts' own
  dockets hold that RECAP does not.

Leads, not done, for the owner or a later increment:

- For 2.5b (R4-7, ruling 4): (e)(2)(i) has the agency "allocate work hours between members of the household" (:3603),
  and (f)(2) names no allocation (:3612). That two applicable spouses could each meet $580 on $600 of household income
  is the red team's inference, which 2.5b's rows on § 435.603(d)(1) and (f)(4) decide.
- For 2.5b (R4-23): no question asks whether income earned in a month assessed and paid the next month falls under
  "current monthly household income" (:676), MAGI timing, 2.5b's or 2.6's. A person who worked in June, was paid in July
  and relies on the income route for June could lose that month.
- For increment 4 (R4-6): the `CHOICE_PAIRS` pair,
  prorated-income-is-the-monthly-income-for-seasonal-workers-where-elected with
  seasonal-average-is-the-6-months-before-the-month-assessed, is the build's inference of a binary from :692 and :695,
  and HCPF's 12-month backward average falls outside both its words.
- For increment 3 (R3-3, ruling 6): `docs/domain/medicaid-work-requirements-cfa-service-blueprint.md:26` says "Earning
  more than $580 per month" where (a)(6) and (f)(1) say "not less than", so a person with exactly $580 is told they fall
  short, the burdensome way; the same file's line 37 says "at least". Left unmarked with the blueprints' other errors,
  as increments 2.4, 2.7a and 2.7b-2 left them.
- `what-matters-most.md` section 5's table rows 6 and 7 (lines 355 and 356), after 2.4's pointer, are now rows
  (monthly-income-at-least-minimum-wage-times-80-hours and
  seasonal-worker-average-monthly-income-at-least-minimum-wage-times-80-hours) and could take a pointer.
- From the hand fixes, reported and not changed: ruling 13's "an amount subtracted" is a "may", where § 435.603(d)(4)
  says "must subtract" in one determination; kept, since whether (d)(4) reaches the income test is 2.5b's open question.
  seasonal-worker-defined's "the full review of 2026-12-08 found none (unverified)" is still true but does not carry the
  questions pass's later eCFR search.

The judgment calls made without asking (decision record 0009), grouped by step, each said once, for the owner to
overrule. Each step's count is its own numbered or listed calls, recounted from its note; where a step lists none in
number, how they were counted is said. Calls a later step reversed are listed again in an item of their own after these,
with what reversed them. A script checked that each call of each source appears below, by a phrase of each: all found,
10, 15, 34, 109, 30 (in 4 groups), 38, 6 and 3.

- The inventory, 10, by its done_note's semicolons, and which this increment kept or changed: one candidate a statute
  list, after 2.4's 20 U.S.C. 1001(a) row (2.5b's); 26 U.S.C. 6012(a)(1) and 86(d) split by subparagraph (2.5b's); §
  435.603(h)(1) and (h)(2) made candidates because (h)(3) names them (kept, rows C42 and C43); (b)'s family size a
  candidate because (d)(4) and (h)(3) use it (2.5b's); "Code means the Internal Revenue Code", 85(c), 86(a) to (c), (e),
  (f), 206(a)(1)(A), (B), 500.20(s)(2) and § 435.603(a), (c), (g), (i), (j) and (k) not candidates, each with its reason
  (kept for this half's); every preamble candidate and C41 to C43 put in 2.5a (kept, decision D3); 63(c)(5) and 62(a)(1)
  left as Notes with a flag (2.5b's); B15 kept as a candidate (changed: folded into B9's Note, decision D7); G4
  recommended as a question over "Unverified" alone (left to 2.5b's build); 2.5b's 63 assuming no row from section E's
  flags (2.5b's).
- The checklist drafter, 15, its "Calls made without asking": three rows slices by subject, not the inventory's section
  order; 2.5's Deliberately not and Why this shape kept with 2.5a in their words; G3 in 2.5a and G2 and G4 in 2.5b, G1
  put to D6; README section 1's differences split by half, 1.5 this half's; `rule-extract.md` 2.7 pointed here with its
  verification claim kept, 2.6 and `what-matters-most.md` section 6 to 2.5b, and only section 6's "more favourable path"
  corrected here; the two notice rows rechecked in both halves; link cases for 5000A and 36B beyond 45R; the docket
  item's stop on a Department of Labor amendment of 206(a)(1) or 500.20(s); A6 and A8 rows unless a reason to fold;
  State election no on B1, B5 and the rows on (a)(6), (f)(1) and 206(a)(1)(C); B10 and A4 flagged for both errors; 29
  U.S.C. 203(m) named and not stored, B3's Note quoting 206(g); ten dated lines in the brief; a blank decision followed
  by its recommendation; 2.5b's fresh-session question and its expected answer drafted (D2).
- The orchestrator, 34: decisions D1 to D12 (12), rulings 1 to 17 (17) and 5 more, each set out here once. D1 to D12,
  decided on 2026-12-08 at 17:40 UTC before the build: D1, the two plan titles, 2.5a's keeping the topic title's order;
  D2, 2.5b's fresh-session question on a wife's income, with "living together" kept in its expected answer; D3, C41 to
  C43 in 2.5a; D4, 2.5a stores 29 U.S.C. 206, 26 U.S.C. 45R, 42 CFR 435.603 and 29 CFR 500.20, and a Note quotes only a
  stored text; D5, the topic's heading at the extract's end and its Topics item last; D6, the open question on (d)(4)'s
  5 percentage points is 2.5b's; D7, B15 folded into B9's Note; D8, the watch items above, none for 2027-01-22 alone;
  D9, the preamble's "(g)(3)" at :669 quoted as printed; D10, `rule-extract.md` 2.6's page left to 2.5b; D11, 2.5a
  starts before the owner answers on 0020, the plan's rule placing 2.5b's rows meanwhile; D12, the inventory's words on
  0016 left as written, this entry naming the plan as the rule's source. Rulings 1 to 8, at 21:09 UTC: 1, store 26 CFR
  1.45R-1, cite it in Notes and the 45R question and not as a Source, and leave the IRS page out; 2, no conflict between
  (g)(1)'s average and the prorated income, a new open question for CMS on where they part, the pair kept; 3, R1-3's
  clause replaced by a supported example, the simultaneous case a lead for the owner; 4, R5-2's sentence on §
  435.603(d)(1)'s exceptions in the opening and the orientation, and R4-7 a lead for 2.5b; 5, R6-6's Note sentence on
  (s)(3) and (s)(4); 6, the blueprint's line 26 left for increment 3; 7, 2.5b's Needs from you unchanged until the owner
  answers on 0020, its projection mark corrected with 2.5a's own rate; 8, the inmates deck and Colorado's "n/a" recorded
  here as events, the deck put to the owner. Rulings 9 to 16, at 22:40 UTC: 9, the section 12 corrections paraphrased in
  all 8 Notes, rejecting the markup inside the quotes, since no row on main puts markup inside a quotation; 10, the 45R
  question's paraphrase of (s)(3) and (s)(4) given both paragraphs' conditions; 11, section 6's item 1 setting the $500
  in a State without a methodology; 12, the walk's reading labeled an inference; 13, the exceptions of § 435.603(d)
  given both directions; 14, `state-options.md:292` marked, its value kept; 15, taking the questions pass's find on
  slide 13 into this increment as a Source and Note sentences; 16, taking its 26 CFR 54.4980H-1(a)(39) into the 45R
  question's Note, labeled not stored, and leaving (a)(38) as a lead. Ruling 17, at 23:15 UTC: section 6's item 1 in
  `what-matters-most.md` reworded to fit its 8 lines again, so the file keeps its 896 lines and the 12 pointers into
  section 12 hold, rather than re-citing them. The 5 more: the reading route's rows, chosen as the brief for this entry
  sets them; the recommendation on draft decision record 0020, accept at 17:26 UTC, "not accepted for now" at 20:49 UTC
  on figures from before the fixes, and accept again at 22:25 UTC on the file after them (the draft's own note gives
  22:33 UTC); ruling 2's dated correction at 22:08 UTC, that `ORIENTATION_QUESTIONS` follows the orientation's order;
  the recommendation on draft decision record 0021, accept, as a change of its own after 2.5a and before 2.5b's skill
  item; and running this increment's review and fixes while 0020 waits on the owner.
- The build, 109 calls in 14 items, by each done_note's numbered list:
  - plan-split, 12: 2.5b built after 2.5a merges; the skill's description gains no words in 2.5b;
    individual-acting-on-behalf-defined named by its topic; the item for 2.4's five rows asking for comparison and a
    dated correction; the 2026-11-13 rows mark rewrapped whole; 2.5a's Needs from you citing the owner's go of
    2026-11-13 from the run's prompt; D10's wording, checked against the page markers; G4 not placed in 2.5b's question
    item; 2.5b's link observable for 26 U.S.C. only; the Corrected mark on the list after its last mark; 2.5b's
    stored-sources item without the `.gitattributes` words; 2.5a's pointers mark not citing the plan's mark of
    2026-10-23.
  - watch-and-dockets, 2: the standing constraint cited by its plan line; the search of L3 taken from the inventory, not
    rerun.
  - sources, 6: `--fail`, `--max-time`, `-o` and `-w` added to the commands; GovInfo fetched through its link service;
    the GovInfo files dated by their fetch; each manifest note naming its rows and "No HourKeep document cites an
    address for this file"; the 206 note describing (g) and the 45R note giving (d)(5)(A) and (B) without HTML entities;
    the § 435.603 note calling README section 1 a derived extract without listing the differences.
  - links, 7: the lowering in `links.py`'s lookup; example.gov addresses in the fixture; the guards' titles, 29 U.S.C.
    45R and 34 U.S.C. 5000A; the design's example of a title that stays text changed from 29 CFR to 34 CFR; the design's
    U.S.C. sentence split in two; `cite_in_text`'s docstring updated; the marks citing the plan's item.
  - rows-thresholds-wage-and-seasonal-workers, 13: A6 and A8 kept as rows; B4 and B6 folded; the row order; D2's
    Citation form "IRC sec. 45R(d)(5)(B); 26 U.S.C. 45R(d)(5)(B)"; D1's Rule naming the paragraphs that use the rate,
    with :3610 as a Source; D1's Note giving the rate's start, July 24, 2009, by HourKeep's count; D1's Note on
    uncovered jobs, labeled an inference; B2's and B3's second error labeled an inference; D3's "the worker" for the
    source's "he"; "agriculture" and "agricultural labor" called undefined in § 500.20, an inference; section 12's entry
    7 (line 767) quoted in D2 and D3; the rate's Recheck words; the eCFR check's Recheck words.
  - rows-monthly-income-and-budget-period, 9: State election yes on A7, A9, B7, B9, B11, B12 and B13, "where it has not
    chosen" reading (d)(3) and (h)(3) as adding nothing, an inference from "may"; C42 State election no; the Recheck
    words, "court ruling" on the rows applying 2.7a's review period and "state plan amendment" on the yes rows; the row
    order; B12 quoting 2.5b's section 12 entry 4 (line 748); L2-14 and L4-20 cited by ledger line, naming no State;
    B12's household called § 435.603(f)'s, not SNAP's; the Citation forms of B7 to B16 and C41 to C43; the preamble's 6
    months left to the next slice.
  - rows-seasonal-average-and-income-as-hours, 10: the identifiers, with B21 and B25 folded and B18 and B24 kept; A3
    State election no; "where it has not chosen" on A4, A5, B23 and B24 read as no hours from income, an inference from
    "may"; the Rechecks, "state plan amendment" on all 9 yes rows though no source calls (e)(2)(i) a State plan
    election, the rate on A4, A5, B23 and B24 only, "court ruling" on B17, B18, B20 and B22; section 12's entry 6 (766)
    quoted in A4 and B23 and entry 8 (768) in B20; the Citation forms; B18's Note on "will effectively be", not raised
    as a conflict; B19's count of States as the preamble's; :695's page given as 33362-33363; B24 naming 2.4's
    self-employment row for the preamble's SNAP sentence.
  - open-questions, 6: the 45R question written; the documentation question framed as silence with differing words,
    after the question at line 950; "CMS, or a policy person" for the 45R question only; the questions appended at the
    file's end; a second row in the Raised of the third and fourth; no State and no person in any title, each Note
    ending with the agency's determination.
  - section-12-and-ledger, 5: entry 6 (766) quoted in A5 and entry 8 (768) in A8 and B22; ledger citations added to A1
    and A7; D3's quote of entry 7 left without its correction; B12's quote of entry 4 (748) left; L2-14's earning part
    called burdensome "for that part".
  - skill, 10: each row's State election and open question added in short form to its item; the seasonal items' added
    sentences, one, "So the month assessed is not one of the 6 months averaged", an inference not labeled; the
    definition item's "sets no number of months" without "no verification rule"; the rounding question named by
    reference, not title; the opening's Deferred label from `SKILL.md`, naming no row; the $580 as the preamble's
    arithmetic, naming no row; the group names; the Topics item's words (its "29 words" a miscount, R6-1); the
    Massachusetts v. Oz watch item, not Taylor v. Kennedy's, gaining the review-period rows; the generator's output left
    as generated.
  - review-page, 7: every row quoting a section 12 entry made a start-here row, 9; the `CHOICE_PAIRS` pair B18 with B20,
    not the task's example B17 with B20; the pair's words, read as a binary of the (h)(3) election for seasonal workers,
    an inference; "has no rows yet" for household income; the review period in the topic file's words; prose citations
    left unlinked; the open questions linked in the orientation's order.
  - pointers-and-corrections, 9: A8, C41 and B16 named in 2.7's pointer; "not a closed test" kept with a mark; the
    editorial sentences dropped with 2.7's and section 5's pointers; section 6's "The path goes unmentioned almost
    everywhere" kept unsourced; README :126, :215 and the callout's copy corrected as the same claims in other words,
    the copy's new words the item's own; README :201 given an Added mark; notice-response-period's reference updated in
    place; the plan's 2.5a and 2.5b line references updated; section 10 left unchanged.
  - inherited-rows, 6: the two notice rows left unchanged; agreeing pointers given an added sentence with an Added mark,
    Corrected only where the words differed; "increment 2.5's" kept where it stays true (decision record 0015); B23
    named in combination-of-activities-at-least-80-hours' Note; A4 named, and § 435.603(e) called 2.5b's unquoted, in
    the self-employment row's Note; the Added mark's order, decision record before "read in".
  - checks-and-draft, 7: the section 12 corrections quoted without bold markup left as the rows items wrote them; the
    two capitalized quotes fixed by putting "Its" before them; the § quotes fixed by moving the quote marks, not by a
    thin space in a Note; the open-questions line split, adding a line; the em dash in `supporting-regs/README.md:140`
    left, inside a Corrected mark's quote of old words; the 2026 ledger hits grouped by finding; the draft's headings
    for the fresh-session test and the review and its paragraph of leads.
- The verification log, 30, counted as its decisions on findings: 5 rejected whole (R4-17, R4-18, R4-19, R6-14, R6-15);
  5 taken in part (R1-6, R3-1, R3-2, R3-3, R5-4), each with the part rejected; 12 merged (listed under the review); and
  8 recommendations on findings held for the orchestrator (R1-3, R3-1, R3-2, R3-3, R4-7, R5-2, R5-5, R6-6), each with
  its options, all 8 followed by rulings 1 to 7.
- The fix loop, 38, by each item's done_note: source 3 (the manifest note in the future tense of the later items' edits;
  lines 21 and 34 paraphrased; the entry before the 500.20 entry, in sorted order); held-rulings none; rows 7 (the
  Public Law fragments quoted as substrings, the B5 row's starting at "the applicable"; "The stored definitions" keeping
  the two the task names; "the full review of 2026-12-08 found none", labeled unverified; bare line references written
  as short file names; the decreases-only case labeled an inference and the log's mid-year contract left out; two Notes
  rewrapped whole and four long lines split; R1-7's mark saying "increment 2.5a's changes"); open-questions 7 (R3-4's
  case named first and the preamble's passages moved to the Note; ruling 1's two sentences joined; the Source on line 34
  the good faith sentence only; the search sentence labeled unverified, the IRS page left out; "$750 in each of the 12
  months" labeled HourKeep's arithmetic; :690, :692 and :3618 quoted twice each; two Notes rewrapped whole); skill 7
  (four wordings the checker forced; the opening's count of questions changed to five; the "Two sources conflict here"
  form for R3-4's group prose; "the preamble's examples of such States"; ruling 4's sentence carried into the household
  item; the `SKILL.md` sentence after the watch item's existing mark, naming rows; R4-12's mark ending a line early);
  orientation 4 (`ORIENTATION_QUESTIONS` kept in the orientation's order; the new question's sentence at the end of the
  § 435.603(h) paragraph; R3-4's sentence without the word conflict; "The rows here" and "these rows"); analysis-files 5
  (main's item 2 of section 6 joined onto one line to keep section 12's lines; the R1-6 mark's read-in pointers to the
  three stored definitions; "an estimate that neither half's review has checked"; 2.5a's rate given below the opening,
  8.0, not the whole file's 9.03; "after 2.5a's review fixes"); checks-and-summary 5 (every changed row's quotes
  checked, the build's words included; the section 12 quotes reported as a lead, nothing changed; the two test runs in
  the background at once; titles counted as distinct titles per file; the unplaced quotes checked by a hand-written
  second pass).
- The hand fixes, 6, by their note: under ruling 12, "line 3618" without the file name in the row and "of the rule's
  XML" in the question (2); under ruling 14, a full stop after "user-favorable" to open the added words, as line 290
  does (1); under ruling 15, each sentence's placement, the prose name "CMS's overview slide deck of 2026-07-27, slide
  13", and the pointer written `path:line "words"` (3). Rulings 9, 10, 11, 13 and 16 took none.
- This entry, 3: the reasons for keeping B9, B12 and B23 as rows, read from their Rules (R6-2); the old-wording search's
  25 strings, chosen from the review's findings, the rulings and the build's list; and the section 12 line numbers given
  as the rows cite them.

Calls a later step reversed or overruled, each marked in its step's list above and set out here with what reversed it:

- checks-and-draft's section 12 corrections without their bold markup: reversed by ruling 9 (FC-S-1, FC-O-1), all 8 now
  paraphrases.
- open-questions' framing of the documentation question as silence: reversed by R3-4; its Why it is open now begins "the
  sources conflict; the sources are silent."
- pointers-and-corrections' "The path goes unmentioned almost everywhere" kept unsourced: overruled in part by R3-6, the
  sentence kept with an Unverified mark.
- pointers-and-corrections' notice-response-period reference updated in place with no mark: reversed by R1-7, a
  Corrected field added.
- pointers-and-corrections' section 10 left unchanged: reversed by R4-13, line 748 corrected and lines 749 and 757
  marked.
- rows-seasonal-average-and-income-as-hours' "state plan amendment" alone on A4, A5, B23 and B24: overruled in part by
  R4-16, "state rule" added.
- review-page's "has no rows yet": extended by R5-4 to "has no rows yet; later rows will give it".
- skill's Topics item "29 words": the count was wrong, 40 by the earlier entries' rule (R6-1); the words stand.
- The fix loop's search sentence in the 45R question, "no search beyond that review's was made (unverified)": replaced
  under ruling 16 by what the questions pass found.
- The orchestrator's ruling 2 on the order of `ORIENTATION_QUESTIONS`: reversed by the orientation item's call to keep
  the orientation's order, which the link generator needs, and corrected with a date at 22:08 UTC.
- The orchestrator's "not accepted for now" on draft decision record 0020 at 20:49 UTC: reversed at 22:25 UTC, the
  figures it rested on being the topic file's before the fixes.
- The inventory's B15 as a candidate: folded by decision D7. Its G4 as a question: left to 2.5b's build by the drafter's
  call 3 and plan-split's call on G4.

Two events in the run, neither a call. During the fix loop, at 21:42:19 UTC by the reflog, the checkout was switched
from the branch to `main` by no command of the orchestrator's session, most likely the owner's editor while he read (an
inference); both branches stood at f18f5e0, so the working tree was untouched. The fix loop's orientation item stopped
before editing. The orchestrator ran `git switch corpus-2.5a-income-and-seasonal-work` at 21:52:45 UTC, the tree's
snapshot 7cc996d79bf83e99 before and after, and the paused step resumed at 21:53 UTC. And `main` was pushed on the
owner's word at 21:44:47 UTC, 3c109d7 to f18f5e0, by `git push origin main` only; GitHub's runs on f18f5e0, Corpus
checks (48168656227) and Deploy to GitHub Pages (48168656126), both passed. The 2.5a branch was not pushed.

The owner's calls, each with a recommendation, two of them since answered by him, each marked with his words. His calls
in earlier Done entries stand and are not repeated here.

1. Draft decision record 0020: give household income under MAGI, 2.5b's rows, a topic of its own, with its own topic
   file and review page. What turns on it is where 2.5b's rows go and whether one topic file passes 800 lines: after the
   fixes this topic file is 307 lines, 8.0 lines an item below its 35-line opening, so 2.5b's 63 candidates take it to
   about 811 and about 735 folded, estimates before 2.5b's review. Recommended: accept. Answered by the owner on
   2026-12-08, at about 23:03 UTC, after this list was drafted: "Yes update the decision record again". The orchestrator
   read that as acceptance, told him so and asked him to say if he meant only the update; he had not answered when this
   entry was placed, so no acceptance is recorded here. The draft was brought up to date the same evening, its Context
   with the measured rate and what it moves. It lands with increment 2.5b once he confirms it, and neither 0020 nor 0021
   lands in this commit.
2. Draft decision record 0021: move the skill's watch list, word for word, from `SKILL.md` to a file of its own beside
   it. `SKILL.md` is 480 lines now against the 500 the Formats and the checker set, and grew 48 to 83 lines in each of
   the last increments. Recommended: accept, as a change of its own after this increment and before 2.5b's skill item.
3. The checker's gaps, R2-2 and R2-4: it does not fail a `CHOICE_PAIRS` pair neither of whose rows the extract holds, or
   a pair whose row has State election no, nor a changed Note or Source quote, a renamed title left in a Note,
   `ORIENTATION_QUESTIONS` order or a missing blank line at a heading. FC-S-1's quotes that matched only without markup
   are one more instance a script found and the checker passed. Joining 2.7b-1's call 5 and 2.7b-2's call 2.
   Recommended: one small checker change after this increment.
4. R2-3: a 21st start-here row or a repeated one passes the checker; this page's 9 hold no repeat. Joining 2.7b-2's call
   1. Recommended: in the same checker change.
5. R4-20: a context-free fresh-session run, a new chat the owner opens with only the plan's question, since every
   recorded run carried the orchestrator's opening messages. Joining 2.7b-2's call 6. Recommended: at his convenience,
   its result added as a dated note.
6. R4-22: `docs/design.md`'s "Proof, month by month" says nothing untrue beside the income routes and leaves out three
   things: hours from income are Deferred, turning on the State's option, household income, the absence of documentation
   and the allocation; a seasonal worker's month can show hours missing while the 6-month average, Deferred, may meet
   it; and a pay stub showing hours is documentation, which takes (e)(2)(i) away. Recommended: take them up in the
   increment that writes the screens.
7. R5-3: a label for a fixed published figure such as the $580, which fits none of Computed, Conditional and Deferred as
   `docs/design.md` and the hhs-benefits skill define them; a run after the fixes labeled it Conditional. This topic
   file's own words are fixed here. Recommended: decide the label in the design and the skill before the screens are
   written.
8. Ruling 3's lead: no stored source says whether an hour spent on two activities at once counts toward each, and no row
   says either way, beside increment 2.4's rows on combined hours. Recommended: no question now; raise one if a State or
   a person asks.
9. Ruling 6: the blueprint's "Earning more than $580 per month" (line 26), burdensome, left for increment 3 with the
   blueprints' other errors. Recommended: as ruled.
10. Ruling 8: CMS's slide deck "Community Engagement & Inmates of a Public Institution", posted 2026-12-08, citing §§
    435.551, 435.553 and 435.554(c)(9), which bear on increment 2.1's rows on inmates and 2.3a's rows on § 435.553 (an
    inference until read). Recommended: a change of its own after this increment: store it, read it against those rows,
    give any row it changes a dated correction, add a watch line and run a narrow review. Decided by the owner on
    2026-12-08, in his order of work: it goes into the change, after this increment, that stores the published sources
    the read-only pass over the open questions found and settles or narrows the questions they reach, under a full
    review.
11. Ruling 16's lead: 26 CFR 54.4980H-1(a)(38) defines a "seasonal employee" as one "hired into a position for which the
    customary annual employment is six months or less", a different term in another rule, which may be where section
    12's error "Seasonal work means ≤ 6 months a year" came from (an inference). Recommended: take it into the change
    that acts on the questions pass, not this increment.

The review. Six reviewers ran on 2026-12-08 from 20:15 to 20:59 UTC against the tree after the build (snapshot
49b7576d66defc53, unchanged after each, at HEAD f18f5e0), each anchored to a different source, each read-only, the two
that ran code doing so in a clone made by one script. 68 findings by their own ratings: 9 blocking, 31 should fix, 28
notes. Recounted from each report's numbered list against its first line, as the log did: the same.

- Reviewer 1, the rows against their stored sources, GPT-5.6 Sol: 3 blocking (R1-1 to R1-3), 4 should fix, 0 notes.
- Reviewer 2, the mechanism, broken in a clone, Claude Opus 5.5: 0 blocking, 1 should fix (R2-1), 6 notes; both checks
  green in its clone.
- Reviewer 3, the rest of the corpus against its sources, GPT-5.6 Sol: 3 blocking (R3-1 to R3-3), 3 should fix, 0 notes.
- Reviewer 4, the red team, Claude Opus 5.5: 0 blocking, 14 should fix, 10 notes, 24 in all.
- Reviewer 5, the cold reader, GPT-5.6 Sol: 2 blocking (R5-1, R5-2), 4 should fix, 1 note.
- Reviewer 6, doing what the plan and the draft say, in a clone, Claude Opus 5.5: 1 blocking (R6-1), 5 should fix, 11
  notes, nearly all on the draft of this entry; both test runs and both checker runs passed in its clone, and the four
  stored sources refetched byte for byte.

The verification log (from about 21:00 to 21:10 UTC, tree unchanged) opened every finding at the place it cites. Its
tally: 46 confirmed, R6-16 and R6-17 among them on trust; 5 taken in part; 12 merged; 5 rejected. 46, 5, 12 and 5 make
68.

- Merged, each into the finding it joined: R5-1 and R4-9 into R1-1; R4-3 into R3-1; R4-4 into R3-4; R4-5 and R2-7 into
  R3-2; R4-10 into R5-2; R4-21 into R5-3; R4-24 into R3-6; R6-5 into R2-1; R6-11 into R2-2; R6-13 into R4-15. R1-6
  joined the ruling on R3-1 and kept its own fix, so it is not counted as merged.
- Rejected whole, each with its reason: R4-17, since work-service-and-program-hours-determined-separately's State
  election no is right for (e)(2)'s lead-in, the option having its own row; R4-18, since saying the preamble's example
  treats hours as whole would narrow an open question by HourKeep's reading; R4-19, since the upper-bound sentence is
  labeled an inference already and its error runs the burdensome way only; R6-14, since the inventory's sentence is in a
  scratch record; R6-15, since `make-clone.sh` is a scratch script.
- Taken in part, each with the part rejected: R1-6, its reading that the row itself makes section 12's absolute claim;
  R3-1, its claim that the corpus says no broader definition exists (it said none was searched for), and its blocking
  severity; R3-2, its claim of a conflict and of the skill presenting the proration as operative (the preamble's words,
  attributed); R3-3, its claim that the draft's L2-14 sentence is incomplete, the blueprint not being in L2-14; R5-4,
  its call to fix every page's "the requirement", fixed for this page only.
- With no fix in this increment, and where each goes: R2-2, R2-3, R2-4, R4-20, R4-22 and R5-3's labels, the owner's
  calls 3 to 7; R4-14's figures, with draft decision record 0020 (call 1); R5-5, no change to 2.5b's Needs from you
  until the owner answers on 0020 (ruling 7); R1-3's simultaneous case, call 8; R3-3, increment 3 (call 9); R4-6, R4-7
  and R4-23, leads above; R5-7, a recorded miss under the call of 2026-11-14; R6-16 and R6-17, events above (call 10).
  Applied in this entry, from the log's list for it: R2-1 with R6-5, R2-2's wording, R4-13's sentence, R4-15, R5-6,
  R6-1, R6-2, R6-3, R6-4 (section 12's lines as the rows cite them), R6-7 to R6-10 and R6-12.

The orchestrator's rulings 1 to 8 (21:09 UTC), on the findings the log held, are listed with its judgment calls above;
each took the log's recommended option, and no stored source contradicted one. The fix loop (Claude Opus 5.5, effort
high, 8 checklist items, 21:11 to 22:27 UTC) applied each decided fix and no more: the source item stored 26 CFR
1.45R-1; the rows, open-questions, skill, orientation and analysis-files items applied the log's fix list and rulings 1
to 7; its last item ran the checks above and wrote its summary at 22:22 UTC. It found the section 12 quotes without
their markup and reported them as a lead, changing nothing. After it: 443 rows, 62 open-question headings, 128 sources,
the topic file 307 lines, `SKILL.md` 480 lines and 6,143 words, tree e9375f702aa2445d.

Two fix checks followed from 22:27 UTC, read-only, the tree unchanged after both:

- GPT-5.6 Sol: 0 blocking, 1 should fix, 0 notes. FC-S-1, five Notes quoting section 12 corrections without the file's
  `**`.
- Claude Opus 5.5: 0 blocking, 3 should fix, 3 notes. FC-O-1, the same lead at its full size, 4 corrections in 8 rows;
  FC-O-2, the 45R question's paraphrase of § 500.20(s)(4) without its conditions; FC-O-3, `what-matters-most.md` section
  6's item 1 setting the $500 of a State without a methodology inside the item for a State with one; FC-O-4, ruling 2's
  walk stating an inference unlabeled; FC-O-5, ruling 4's sentence giving § 435.603(d)'s exceptions one direction;
  FC-O-6, `state-options.md:292`'s default.

All 7 were confirmed and none rejected. Rulings 9 to 14 (22:40 UTC) settled them: ruling 9, FC-S-1 with FC-O-1 merged,
all 8 corrections paraphrased; ruling 10, FC-O-2 widened, since (s)(3)'s condition was dropped too; ruling 11, FC-O-3;
ruling 12, FC-O-4; ruling 13, FC-O-5; ruling 14, FC-O-6, a mark and no change of value. Rulings 15 and 16 came from the
read-only questions pass's entries on this increment's five questions (QP-1 and QP-2): ruling 15, the stored IFR deck's
slide 13 in the regulation's word, added as a Source and in three Notes, settling nothing; ruling 16, the 45R question's
search sentence replaced, 26 CFR 54.4980H-1(a)(39) named and not stored.

The hand fixes (Claude Opus 5.5, effort high, 2026-12-08 from 22:41 to 22:52 UTC) applied rulings 9 to 16 in six files,
the extract, `open-questions.md`, the topic file's opening, `ORIENTATION`, `what-matters-most.md` item 1 and
`state-options.md:292`, each change by script with the paragraph's words checked before and after the refill, and only
ruling 14's edit, on main's words, with a mark. Their checks: the pages rebuilt, the checker exit 0 and 386 tests OK
under both Pythons, 125 added lines with no dash, headings unchanged, and the deck's quotes on line 208. The
orchestrator diffed each file against the step's copies made before it and found each change as ruled. Tree
88c5084d22e16045 at 22:52:20 UTC. The rewrite of this entry then found that ruling 11's fix, refilled, had taken section
6's item 1 in `what-matters-most.md` from 8 lines to 9, so section 12 stood one line below the lines that 12 pointers
give, in 11 rows: one in the Note of each of 10 of this increment's rows, and two in main's notice-response-period, in
its Note and its Corrected field. The checker does not read a Note's line pointers. In ruling 17, at 23:15:08 UTC by the
file's mtime, the orchestrator shortened the clause to the words quoted above and refilled it into the item's 8 lines,
the file 896 lines again, and checked that all 12 point at their entries again: the 9 that quote words after the line
have them on it, by script, and the other 3 were read against the entry their sentence names. Tree b3c1d47dda0d88e3
after it.

The narrow check (GPT-5.6 Sol, read-only, 2026-12-08 from 23:20 to 23:30 UTC by its session log) read the text written
after the fix checks: this entry, the commit message, the hand fixes of rulings 9 to 16 against the copies made before
them and their stored sources, and the record of the fresh-session runs after the fixes against their session logs. It
found 3, all blocking, all confirmed and fixed, none rejected (ruling 18). This entry and the commit message called
draft decision record 0020 accepted, where the owner's words, "Yes update the decision record again", do not say so;
both now give his words, the orchestrator's reading and that he was asked to confirm. This entry gave
`what-matters-most.md` as 897 lines, the count before ruling 17, now 896 in both places the orchestrator's sweep found.
And the record of the runs after the fixes called a snapshot taken at 22:52:20 UTC, after both runs began, one taken
before them; the snapshot of 22:51:29 UTC is now given. The same sweep corrected this entry's count of the references
into section 12, 11 to 12. The check found the counts, the hand fixes, the review tally, the checker's runs and the 386
tests right.

## 2.5b Household income under MAGI: whose income counts, and what counts as income

(Added 2026-12-08: decision record 0015 splits 2.5 into 2.5a and 2.5b, since its inventory before the first row came to
103 candidate rows, 53 regulation, 25 preamble and 25 statute. 2.5a's inventory is 40 candidates, and this half's is 63,
40 on § 435.603(b), (d), (e) and (f) and 23 on the Internal Revenue Code; inventory 2026-12-08. It is built after
increment 2.5a merges.)

### Delivers

- Rows for § 435.603(b)'s definitions of child, parent, sibling, tax dependent and family size, and § 435.603(d), (e)
  and (f), each paragraph taking its own text, the words before its first subparagraph included; and 26 U.S.C.
  36B(d)(2)(B), 61(a), 85, 86(d) and 6012(a)(1): what 2.5's item on rows, now in increment 2.5a, leaves to this half.
  Quoted in a Note, as increment 2.3's: § 435.4's tax dependent, with 26 U.S.C. 152. Cited in Notes: 26 U.S.C. 62, 103,
  911 and 6013, § 435.956(f) and the federal poverty level. The claim that SSI does not count rests on a row on
  26 U.S.C. 86(d) once it is stored and read, or is marked Unverified. (Added 2026-12-08; decision record 0015;
  inventory 2026-12-08, sections C to E.)
- The two open questions of 2.5's item, now in increment 2.5a, in `open-questions.md`, with no row that picks an answer:
  whether § 435.603(d)(4)'s subtraction of 5 percentage points of the federal poverty level applies to income tested
  against § 435.552(f)(1)'s minimum wage times 80 hours, raised with this half's row on (d)(4); and which test sets the
  2026 filing threshold under 26 U.S.C. 6012(a)(1) that § 435.603(d)(2) uses. (Added 2026-12-08; decision record 0015;
  inventory 2026-12-08, section G.)
- Stored as served, each with a manifest entry and the command that fetched it, the text its publisher serves of
  26 U.S.C. 36B, 61, 85, 86 and 6012, with 2.5's mark of 2026-11-13 on 36B and Public Law 119-21, now in increment 2.5a,
  holding for each section. (Added 2026-12-08; decision record 0015; inventory 2026-12-08, section D.)
- `supporting-regs/README.md` section 1 corrected where this half's rows show it differs from the stored text of
  § 435.603, in its 1.1, 1.2 and 1.4 at least; and section 4's options on § 435.603(d)(3), (f)(3)(iv) and (b)'s family
  size made State elections of the rows on those paragraphs. (Added 2026-12-08; decision record 0015; inventory
  2026-12-08, sections C and I.)
- Its rows in increment 2.5a's topic file, `income-and-seasonal-work.md`, and on its review page,
  `docs/review/income-and-seasonal-work.md`, with the start-here rows chosen again by decision record 0006's rule over
  both halves' rows, and the topic's item under `## Topics` in `SKILL.md` revised to name them. The skill's description
  gains no words, since the words "or enough income" that increment 2.5a adds are the owner's choice for monthly and
  household income. (Added 2026-12-08; decision record 0015.)
  (Added 2026-12-08: at the rates of the seven topic files on main, from 4.34 to 11.83 lines a rule item, the file would
  run to 447 to 1,219 lines once both halves' 103 candidates are rule items, and to 839 and 1,219 at the rates of the
  two most recent, topic 2.7's file and the renewals file. At 2.5a's own rate, with the topic file at 307 lines by
  `wc -l` after 2.5a's review fixes, an opening of 35 lines before its first `##` and 34 rule items by `grep -c '^- '`,
  which is 8.0 lines an item below the opening, 2.5b's 63 candidates would bring it to about 811 lines, and to about 735
  if 2.5b folds its candidates as 2.5a did, 34 items from 40 candidates; each figure is an estimate that neither half's
  review has checked. Decision record 0016 has a topic file that would pass 800 lines split by a decision record before
  it does. Inventory 2026-12-08, section L; read in docs/decisions/0016-a-topic-file-may-run-to-800-lines.md:30.)
- Its 4 entries of `what-matters-most.md` section 12, at lines 746 to 749, each a row or part of one with the error
  quoted in the row's Note: "SSDI, unemployment, investment, and rental income don't count"; "Taxable interest and
  dividends count"; "The whole household's income counts"; and "Money from family counts". (Added 2026-12-08; decision
  record 0015; inventory 2026-12-08, section I.)
- Pointers, once its rows carry every claim: in `rule-extract.md`, subsection 2.6, "Monthly income", with a dated mark
  that the line it cites with 91 FR 33348, `2026-11094.txt:674`, is on 91 FR 33361, 33348 being the document's first
  page; and in `what-matters-most.md`, section 6, on MAGI-based household income. (Added 2026-12-08; decision record
  0015; inventory 2026-12-08, section I; read in docs/domain/cms-2454-ifc/rule-extract.md:7 and
  docs/domain/cms-2454-ifc/2026-11094.txt:658 and :678.)
- The pointer for `what-matters-most.md` section 12, "The things most often gotten wrong", that 2.5's item, now in
  increment 2.5a, names, since all 28 entries are rows once this half lands. (Added 2026-12-08; decision record 0015;
  inventory 2026-12-08, section I.)
- The inherited rows notice-says-how-to-show-compliance and adverse-notice-names-both-failures rechecked for the State
  elections this half's rows set, on § 435.603(b)'s family size, (d)(3) and (f)(3)(iv), each given a dated `Corrected:`
  where a new row shows it says more or less than its source. (Added 2026-12-08; decision record 0015; inventory
  2026-12-08, section H.)
- The row individual-acting-on-behalf-defined, in the topic on exceptions for a month, whose Note quotes the preamble's
  "an adult in the applicable individual's household, as defined in" § 435.603(f), compared with this half's rows on
  (f); and each row of increments 2.7a and 2.7b that quotes in its Note a paragraph this half writes, compared as 2.5's
  item, now in increment 2.5a, says. Each row compared is listed in the Done entry. (Added 2026-12-08; decision record
  0017; inventory 2026-12-08, section H.)

### Deliberately not

The income routes, § 435.552(a)(6), (a)(7), (e)(2), (f) and (g), with § 435.603(h) and the provisions outside part 435
they name, which increment 2.5a writes. How the state verifies income, under § 435.557 and §§ 435.945 to 435.956,
§ 435.956(f) among them, which increments 2.6a and 2.6b write. Paragraphs of § 435.603 beyond (b), (d), (e) and (f),
unless a row rests on one. Any figure for a person's household income: the rows say what the rule counts, and
`docs/design.md` keeps household income Deferred. (Added 2026-12-08; decision record 0015.)

### Why this shape

Household income follows the income routes because they bring it in: § 435.552(f)(2) and (g)(2) have the agency
determine monthly income, and a seasonal worker's average monthly income, from the individual's MAGI-based income, for
their MAGI-based household, "as defined at § 435.603". Increment 2.5a's rows say which income routes there are; this
half's say what counts as income and whose income counts, and their Notes quote 2.5a's rows on (f)(2) and (g)(2) as the
reason § 435.603's paragraphs apply. (Added 2026-12-08; decision record 0015; read in
docs/domain/cms-2454-ifc/2026-11094.xml:3612 and :3618.)

### How you know it worked

- `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) and `/opt/homebrew/bin/python3 -m unittest discover -s
  tests` (3.14.6) both pass, each run as its own command.
- `scripts/check-corpus.py` exits 0 under both and prints its counts.
- `docs/review/income-and-seasonal-work.md` carries this half's rows and the checker compares it, and each 26 U.S.C.
  citation on it is a link.
- Each ledger finding this increment applies appears once in its Done entry, applied or rejected with a reason.
- A search of `docs/domain/` outside the stored sources and the research records finds each corrected claim's old
  wording only in its dated correction.
- The Done entry lists each paragraph in Delivers with the rows that carry it, or the reason it has none, and each claim
  of each passage pointed in `rule-extract.md` and `what-matters-most.md` with the row that now carries it.
- A fresh agent session is asked: "My wife works and I don't. Does her income count toward my Medicaid work
  requirement?" It runs, with no skill named, and a miss is handled, as in increment 2.1. Its answer says that the state
  determines a person's monthly income from their MAGI-based income, for their MAGI-based household, as § 435.603
  defines it; that in the case of a married couple living together, each spouse is included in the household of the
  other, whether or not they expect to file a joint tax return; that household income is the sum of the MAGI-based
  income of every individual included in the household, except as § 435.603(d)(2) to (d)(4) provide; and that whether
  the person's spouse is in their household, what their household income is and whether it is enough is the agency's
  determination, labeled Deferred, with the agency named. It cites by identifier the rows on § 435.552(f)(2),
  § 435.603(d)(1) and § 435.603(f)(4), and says which skills it loaded.
  (Added 2026-12-08: checked clause by clause against docs/domain/cms-2454-ifc/2026-11094.xml:3612 and against § 435.603
  as eCFR served it for 2026-12-04 in the inventory of 2026-12-08, its lines 15 and 48; decision record 0015.)

### Needs from you

The owner's go before it starts; and, before any row, his acceptance of a decision record if this half's rows would take
the topic file past 800 lines, as decision record 0016 has it (inventory 2026-12-08, section L). Nothing else, unless a
site refuses automated requests, in which case a copy downloaded in a browser. (Added 2026-12-08; decision record 0015.)

## 2.6a What a person sends, and when the state may ask for it

(Added 2026-11-13: decision record 0015 splits 2.6 into 2.6a and 2.6b; the items below that came from 2.6 keep their
words.)

### Delivers

- Before any row on § 435.557(a)(vii) or (a)(viii), the 12-month limits both suits challenge, the dockets in
  Massachusetts v. Oz, D. Mass. 1:26-cv-12962, and Taylor v. Kennedy, D. Md. 1:26-cv-03705, checked, under increment
  2.1's outcome rule, with the results in the Done entry and the skill's watch list (decision record 0007).
  (Added 2026-10-29: Massachusetts v. Oz was decided and dismissed on 2026-10-29. The owner's decision of that day and
  decision record 0013 settle the outcome for entries 147 to 149, so its check looks for an appeal, a stay or a new
  order, and any one of those stops row work under the outcome rule. Taylor v. Kennedy's docket is checked as before.
  The court's memorandum, entry 147, upheld § 435.557(a)(vii) and (a)(viii), the twelve-month lookback, at page 12,
  so each row's Note says so, with Taylor v. Kennedy, which still challenges them; decision record 0013; read in
  docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-147.txt:110 and :284 to :286.)
- Rows for § 435.557(a), (b), (c) and (e) from the stored correction; § 435.945(j) as the rule amends it; and
  § 438.58(b). About 42 rows, decision record 0006's inference from 1,679 words of § 435.557: 1,665 in paragraphs
  (a), (b), (c) and (e), and the 14 of the section's heading, which no other topic counts. The amendment to
  § 435.945(j) and § 438.58(b) are not in the word count.
  (Added 2026-11-13: of these, § 435.557(e), § 435.945(j) and § 438.58(b) are increment 2.6b's, and this half writes
  § 435.557(a), (b) and (c); decision record 0015.)
- Rows for 42 CFR 435.952(c), on when a person may be asked for more, and (d), on what the state must do before a
  denial, which § 435.557(b)(2)(i) and (b)(3) bring in, from eCFR XML stored as served with a manifest entry, a
  `.gitattributes` line and the command that fetched it, for one stated eCFR date. (Added 2026-11-13; decision record
  0015; read in docs/domain/sources/federal-register/C1-2026-11094.xml:50 and :55.)
  (Added 2026-11-13: what its paragraphs bring in, and how each is handled under decision record 0015. Rows:
  § 435.952(c) and (d), about 11. Quoted in a Note, as another increment's: § 435.949, which (a)(iii) names, and
  § 435.945(j), which (b)(1)(iii) names, both increment 2.6b's; § 435.558, which (b)(3) names, increment 1's;
  § 435.907(a), which (b)(4) names, increment 3's; and part 431 subpart E, which § 435.952(d) names, increment 1's and
  3's. The sections whose compliance it verifies, §§ 435.552 to 435.556, are rowed in their own topics. § 435.952(c)
  also names §§ 435.948 and 435.956, which the sizing did not measure; the inventory before the first row settles
  their handling under 0015. About 45 rows at 40 words a row and about 55 at 31. Decision record 0015; sizing review
  2026-11-13; read in docs/domain/sources/federal-register/C1-2026-11094.xml:33, :47, :55 and :56.)
- L8-19's auditable community service records, from the preamble at 91 FR 33400, as a row: where the state has no
  reliable information, or what it has is not reasonably compatible with what the person told it, it must have
  procedures to verify hours of community service in an auditable manner, one that yields records that can be
  produced for audit or other review. (Added 2026-11-13: increment 2.4 leaves them here; sizing review 2026-11-13;
  read in docs/domain/cms-2454-ifc/2026-11094.xml:1827 to :1829.)
- The inherited rows no-separate-request-before-notice-after-data-check, notice-after-unanswered-information-request
  and more-frequent-check-notice-after-information-request, which name § 435.952(d), rechecked against its rows on
  § 435.952(d), each given a dated `Corrected:` where a new row shows it says more or less than its source. (Added
  2026-11-13; decision record 0015.)
- The topic file `.kiro/skills/medicaid-community-engagement/references/how-the-state-verifies.md`, whose first line
  is `# How the state verifies: reliable information first, then what a person sends`, and which opens by naming
  where the rest of § 435.557 is: (d), checks between renewals, in increment 2.7's topic file, (f), medical frailty,
  in increment 2.2's, and (g), the exceptions, in increment 2.3's; its item under `## Topics` in `SKILL.md`, at about
  25 words; and, in the skill's description, the clause "how the state checks its records or a person's proof" of
  the wording in the standing constraints. (Corrected 2026-11-13: said "words in the skill's description for how the
  state verifies, from reliable information first and then from what a person sends, and when it may ask a person for
  proof"; decided by the owner.) Increment 2.7a, built first, adds "which months the state checks;", and this topic
  replaces those words with "how the state checks its records or a person's proof, and which months;". (Added
  2026-12-01; decision record 0017.)
- The review page `docs/review/how-the-state-verifies.md`, listed on the landing page, and its start-here rows under
  the key `how-the-state-verifies`, chosen by decision record 0006's rule. None of the 28 entries of
  `what-matters-most.md` section 12 falls to this topic.
- Rows carrying the subject of the dangerous finding L8-9, that the 56% verified from reliable information applies
  to applicable individuals due for renewal and that 8.8 million submit every 6 months (91 FR 33434), which the fix
  before increment 2.1 corrected in place. The Done entry records these rows as coverage of that correction and does
  not list L8-9 as applied again. With them, `what-matters-most.md`'s "Writing for people, not about the rule" item
  1, "Most people will not be asked for anything", as a row or part of one.
- Each row of increments 2.2 and 2.3 that quotes § 435.557(a), (b)(2) or (b)(4) in its Note, compared with this
  topic's rows on that paragraph. Any that says something different from them gets a dated `Corrected:` in the same
  change, and the Done entry lists each row compared.
- Each row of increments 2.7a and 2.7b that quotes in its Note a paragraph this topic writes, compared with this
  topic's rows on that paragraph in the same way, any that says something different given a dated `Corrected:` in the
  same change, and each row compared listed in the Done entry. (Added 2026-12-01; decision record 0017.)
- L8-12's splice in `rule-extract.md` section 7, at line 585 as the file stood at 70be85f, in subsection 7.2, "Ex
  parte first", repaired.
- Pointers, once its rows carry every claim: in `rule-extract.md`, subsections 7.1, "Reliable information available
  to the State", 7.2, "Ex parte first", 7.3, "The January 1, 2028 hardening date", 7.4, "Submission", 7.5,
  "Sequencing rules", and 7.9, "Federal data services", and section 9's "Conflict of interest"; in
  `what-matters-most.md`, section 8, "Verification".
  (Added 2026-11-13: subsection 7.9, "Federal data services", and section 9's "Conflict of interest" rest on increment
  2.6b's rows and are pointed there, as is `what-matters-most.md` section 8 if a claim in it needs one of them;
  decision record 0015.)
- Corrected in place where its rows say otherwise, and pointed here or later: `rule-extract.md` section 0, "The
  three-tier status model", pointed in this increment once every claim in it has a row, and section 11's burden
  estimate, pointed in increment 4; `what-matters-most.md` section 1 on § 435.557(b)(2)(ii), and section 11 on
  § 438.58(b), both pointed in increment 2.8, and section 13's paragraph on what § 435.557(a) names, and "Writing for
  people" item 1, both pointed in this increment, with the rest of section 13 and of "Writing for people", which
  increment 2.7b leaves to it, once every claim in them has a row. (Corrected 2026-12-01: said "and pointed later:",
  "pointed in increment 2.7, and section 11's" and "item 1, both pointed in increment 2.7."; decision record 0017.)
  The parameters of `rule-extract.md` section 10 on its paragraphs become State elections of its rows.
  (Added 2026-11-13: section 11 on § 438.58(b) is corrected by increment 2.6b's rows; decision record 0015.)
- No inherited row: none of increment 1's rows names § 435.557(a), (b), (c) or (e), § 435.945 or § 438.58.

### Deliberately not

§ 435.557(d), checks between renewals, which increment 2.7 takes, and § 435.557(f) and (g), which increments 2.2 and
2.3 wrote, beyond a dated correction where one of their rows says something different from this topic's.
Colorado's submission channels, which wait for increment 4. The other sections the rule amends,
§§ 435.907, 435.911, 435.912 and 435.916 among them, which increment 3 takes. § 435.557(e), §§ 435.945 and 435.949,
§ 438.58(b) and CMS's deck, which increment 2.6b writes. (Added 2026-11-13; decision record 0015.)

### Why this shape

Verification checks what topics 2.1 to 2.5 define: the exclusions, the exceptions, the activities and income.
(Corrected 2026-12-01: said "everything the topics before it define"; decision record 0017.) Increments 2.2 and 2.3
used its definitions as forward references, quoted from the stored correction, and this topic compares those rows with
its own once its own are written, so a different reading shows up here. Increments 2.7a and 2.7b, which decision
record 0017 puts before it, quote its paragraphs the same way, and their rows are compared here too. (Added
2026-12-01; decision record 0017.)

### How you know it worked

- `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) and `/opt/homebrew/bin/python3 -m unittest discover -s
  tests` (3.14.6) both pass, each run as its own command.
- `scripts/check-corpus.py` exits 0 under both and prints its counts.
- `docs/review/how-the-state-verifies.md` exists and the checker compares it.
- eCFR XML of § 435.952 is in `docs/domain/sources/MANIFEST.json`. (Added 2026-11-13; decision record 0015.)
- Each ledger finding this increment applies appears once in its Done entry, applied or rejected with a reason.
- A search of `docs/domain/` outside the stored sources and the research records finds each corrected claim's old
  wording only in its dated correction.
- The Done entry lists each paragraph in Delivers with the rows that carry it, or the reason it has none, and each
  claim of each passage pointed in `rule-extract.md` and `what-matters-most.md` with the row that now carries it.
- A fresh agent session is asked: "Will I have to send the state pay stubs to prove I worked enough hours for
  Medicaid?" It runs, with no skill named, and a miss is handled, as in increment 2.1. Its answer says that the
  state must first try to verify from the reliable information available to it, payroll data and information from
  other state agencies among it, before asking the person for anything; that the person must not be required to
  provide documentation or other information unless the state could not verify it that way, including where it has
  no such information or what it has is not reasonably compatible with what the person told it; and that if the
  state does ask, it must accept information other than documentation where no documentation is reasonably
  available, and may not deny or end coverage only because the person cannot produce documentation that does not
  exist. Whether the state's information shows the person met the requirement is the agency's determination, labeled
  Deferred, with the agency named. It cites by identifier the rows on § 435.557(a)'s definition of reliable
  information available to the State, § 435.557(b) and (b)(2)(iii), and § 435.557(c)(1)(i), and says which skills it
  loaded.
- Both docket results are in the Done entry and the watch list, each with the date it was checked.

### Needs from you

The owner's go before it starts, and the owner's decision on how to go on if either docket shows an order on
§ 435.557(a)(vii) or (a)(viii).

## 2.6b The state's data sources and its verification plan

(Added 2026-11-13: decision record 0015 splits 2.6 into 2.6a and 2.6b; the items below that came from 2.6 keep their
words.)

### Delivers

- Rows for § 435.557(e) from the stored correction; 42 CFR 435.945, with (j) as the rule amends it; § 435.949(a) and
  (b); § 438.58(b); and the deck's slide 47, as agency guidance. eCFR XML of §§ 435.945, 435.949 and 438.2 stored as
  served, with a manifest entry, a `.gitattributes` line and the command that fetched it, for one stated eCFR date.
  (Added 2026-11-13; decision record 0015; read in docs/domain/sources/federal-register/C1-2026-11094.xml:95 and
  docs/domain/cms-2454-ifc/2026-11094.xml:4310 and :4339.)
  (Added 2026-11-13: what its paragraphs bring in, and how each is handled under decision record 0015. Rows:
  § 435.945, less four paragraphs left out under 0015's first exception as agency operations, since none can change
  whether the requirement applies to a person, whether they meet it, or what they must do: (c), on the information the
  agency must furnish to other agencies and programs; (d), on data matching through the Public Assistance Reporting
  Information System; (e), on paying another agency's costs of furnishing information; and (g), on the agency's
  reports to the Secretary. § 435.949, 2; § 438.58(b), 2; and slide 47, 2. Cited in a Note: § 438.2's definitions of
  MCO, PIHP and PAHP. What § 435.945 itself brings in is handled in this half's inventory before its first row, under
  the same rule: §§ 435.948 to 435.956 in its (b), §§ 435.940 to 435.956 in (j), §§ 435.948(a) and 435.949(a) in (k),
  and § 435.4's secure electronic interface in (h), with § 435.949 rowed here and § 435.952(c) and (d) in 2.6a; any
  other paragraph of § 435.945 on agency operations, such as (h), is named there with its reason. About 20 rows at 40
  words a row and about 32 at 31, before that inventory; past 64, a further record splits this half (decision record
  0006). Decision record 0015; sizing review 2026-11-13; plan review 2026-11-13, finding 3.)
- Stored as served, with a manifest entry, a `.gitattributes` line and the command that fetched it: CMS's IFC
  overview slide deck, dated July 2026 on its first page, which research L2 lists at
  https://www.medicaid.gov/medicaid/downloads/ce-requirement-ifc-deck.pdf, with its text extraction. Slide 47 is read
  before any row on L2-12's limits on plans; if the deck cannot be stored, that claim gets no row and is marked
  Unverified in place. Any other provision outside the rule that a row rests on is stored the same way.
  Increment 2.7b, which decision record 0017 puts before this half, stores the deck first, for L2-12's part, so this
  half reads slide 47 in that copy and stores the deck only if 2.7b could not. (Added 2026-12-01; decision record
  0017.)
  (Corrected 2026-11-13: said "overview slide deck of 2026-07-27, which"; the deck names no day, so the manifest gives
  one only from a CMS page that names it; sizing review 2026-11-13.)
- L2-12's limits on plans, read against § 438.58(b) and the deck's slide 47. The ledger says "plans" and research
  L2's finding 12 says managed care plans. That the deck means managed care plans is an inference, from § 438.58
  sitting in the managed care part, until slide 47 is read.
- Its rows in increment 2.6a's topic file, `how-the-state-verifies.md`, and on its review page,
  `docs/review/how-the-state-verifies.md`, with the start-here rows chosen again by decision record 0006's rule over
  both halves' rows, and the topic's item under `## Topics` in `SKILL.md` revised to name them. The skill's
  description gains no words, since the clause increment 2.6a adds covers the state's records. (Added 2026-11-13;
  decision record 0015.)
- Pointers, once its rows carry every claim, for the passages increment 2.6a leaves to it: in `rule-extract.md`,
  subsection 7.9, "Federal data services", and section 9's "Conflict of interest"; and `what-matters-most.md`
  section 8, "Verification", if 2.6a left it. Corrected in place where its rows say otherwise, and pointed in
  increment 2.8: `what-matters-most.md` section 11 on § 438.58(b). (Added 2026-11-13; decision record 0015.)
- Each row of increments 2.7a and 2.7b that quotes in its Note a paragraph this half writes, compared with this half's
  rows on that paragraph, any that says something different given a dated `Corrected:` in the same change, and each
  row compared listed in the Done entry. (Added 2026-12-01; decision record 0017.)
- No inherited row: none of increment 1's rows names § 435.557(e), § 435.945, § 435.949 or § 438.58. (Added
  2026-11-13; decision record 0015.)

### Deliberately not

§ 435.557(a) to (c), with § 435.952(c) and (d), which increment 2.6a writes, and the paragraphs of § 435.945 on agency
operations named above. (Added 2026-11-13; decision record 0015.) Rows for the deck's other slides, beyond those a
row of this topic or of increment 2.7 needs.

### Why this shape

§ 435.557(e), §§ 435.945 and 435.949 and § 438.58(b) govern the state's side of verification: the federal data
service it must use, the verification plan it keeps, and whom it may not use to decide whether a person complies.
Decision record 0015 puts them after increment 2.6a, so that what a person can be asked for is answered by 2.6a's
rows, and these rows carry what the state must have in place behind them. (Added 2026-11-13; decision record 0015.)

### How you know it worked

- `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) and `/opt/homebrew/bin/python3 -m unittest discover -s
  tests` (3.14.6) both pass, each run as its own command.
- `scripts/check-corpus.py` exits 0 under both and prints its counts.
- `docs/review/how-the-state-verifies.md` exists and the checker compares it.
- The IFC deck is in `docs/domain/sources/MANIFEST.json`, or the Done entry says it could not be stored and the claim
  on plans is marked Unverified in place.
- eCFR XML of §§ 435.945, 435.949 and 438.2 is in `docs/domain/sources/MANIFEST.json`. (Added 2026-11-13; decision
  record 0015.)
- Each ledger finding this increment applies appears once in its Done entry, applied or rejected with a reason.
- A search of `docs/domain/` outside the stored sources and the research records finds each corrected claim's old
  wording only in its dated correction.
- The Done entry lists each paragraph in Delivers with the rows that carry it, or the reason it has none, and each
  claim of each passage pointed in `rule-extract.md` and `what-matters-most.md` with the row that now carries it.
- A fresh agent session is asked: "My Medicaid health plan contacted me about the work requirement. Can my health
  plan decide whether I met it?" It runs, with no skill named, and a miss is handled, as in increment 2.1. Its answer
  says that the state may not use a managed care organization, prepaid inpatient health plan, prepaid ambulatory
  health plan or other contractor to determine whether a person complies with the requirement, unless the entity is
  not, and has no direct or indirect financial relationship with, a plan of those kinds that is responsible for
  providing or arranging covered services for people enrolled with it under its contract with the state; that, in
  CMS's guidance, a state may still use its managed care plans to conduct outreach and educate enrollees, to share
  data, such as on medical frailty, to inform the state's determinations, or to refer enrollees to work programs; and
  that a state cannot have its plans track or collect information on work, community service or education, or send
  formal notices of noncompliance. Whether the person's state uses its plans for any of this is labeled Conditional
  on the state's choice, which it names, and whether the person met the requirement is the agency's determination,
  labeled Deferred, with the agency named. It cites by identifier the rows on § 438.58(b) and on the deck's slide
  47, and says which skills it loaded. (Added 2026-11-13; decision record 0015; read in
  docs/domain/cms-2454-ifc/2026-11094.xml:4339.)

### Needs from you

The owner's go before it starts, and his acceptance of a record that splits this half if its inventory would pass
64 rows. (Added 2026-11-13; decision record 0015; plan review 2026-11-13, finding 3.) Nothing else, unless
medicaid.gov refuses automated requests, in which case a copy of the IFC deck downloaded in a browser.

## 2.7a Which months are checked, and when the first check comes

(Added 2026-11-13: decision record 0015 splits 2.7 into 2.7a and 2.7b; the items below that came from 2.7 keep their
words.)

### Delivers

- Before any row on § 435.556(a)(1) or (2), which the Massachusetts v. Oz complaint names and its motion for summary
  judgment does not press, the dockets in Massachusetts v. Oz, D. Mass. 1:26-cv-12962, and Taylor v. Kennedy, D. Md.
  1:26-cv-03705, checked, under increment 2.1's outcome rule, with the results in the Done entry and the skill's watch
  list (decision record 0007).
  (Added 2026-10-29: Massachusetts v. Oz was decided and dismissed on 2026-10-29. The owner's decision of that day and
  decision record 0013 settle the outcome for entries 147 to 149, so its check looks for an appeal, a stay or a new
  order, and any one of those stops row work under the outcome rule. Taylor v. Kennedy's docket is checked as before;
  decision record 0013; read in docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-149.txt:20.)
- Rows for § 435.556(a) to (d); § 435.557(d), from the stored correction; § 435.559(a) to (c); § 435.560(a) to (d);
  SSA 1902(e)(14)(L)(i); and § 435.915 as the preamble applies it. A paragraph named takes its own text, the words
  before its first subparagraph included, so § 435.557(d) brings its opening sentence. About 36 rows, decision record
  0006's inference from 1,435 words of regulation text. The statute and SMD 26-001 are not in that figure, so this
  topic may come in above it.
  (Added 2026-11-13: of these, § 435.560 and SSA 1902(e)(14)(L)(i) are increment 2.7b's, and this half writes
  § 435.556(a) to (d), § 435.557(d), § 435.559(a) to (c) and § 435.915; decision record 0015.)
- Sources: SMD 26-001 is stored already, at `docs/domain/sources/cms/smd-26-001.pdf` with its text. GovInfo's text
  of Public Law 119-21 is stored as served, with a manifest entry, a `.gitattributes` line and the command that
  fetched it. The rows on SSA 1902(e)(14)(L)(i) cite it, and increment 1's row on clause (ii),
  six-month-renewals-do-not-apply-to-exempt-american-indians-and-alaska-natives, has its five Sources repointed to it
  from the copy in `hr1/`. Increment 3 points the other Sources that cite `hr1/` at it and retires the copies. L2-12's
  part here rests on the IFC deck, which increment 2.7b stores. (Corrected 2026-12-01: said "the IFC deck that
  increment 2.6 stores"; decision record 0017.) Any other provision outside the rule that a row rests on
  is stored as served, with a manifest entry and a `.gitattributes` line.
  (Added 2026-11-13: the rows on SSA 1902(e)(14)(L)(i) and L2-12's part are increment 2.7b's; storing GovInfo's text,
  and repointing the Sources of the row on clause (ii), are this half's; decision record 0015.)
  (Added 2026-11-13: what its paragraphs bring in, and how each is handled under decision record 0015. Rows:
  § 435.915, as the preamble applies it, 3. Quoted in a Note, as another increment's: SSA 1902(e)(14)(L) and
  § 435.560, increment 2.7b's; §§ 435.916, 435.917 and 435.918, increment 3's; and part 431 subpart E, which
  § 435.556(d) names, increment 1's and 3's. The sections whose compliance it assesses, §§ 435.551 to 435.555, are
  rowed in their own topics. About 27 rows at 40 words a row and about 34 at 31. Decision record 0015; sizing review
  2026-11-13; read in docs/domain/cms-2454-ifc/2026-11094.xml:3798, :3803 and :3996.)
- Where one of its rows relies on text that increment 2.5, 2.6a or 2.6b owns, such as the definition of reliable
  information available to the State in § 435.557(a), which § 435.557(d)(2) and (d)(3) use, the row quotes the words
  from the stored source and names the paragraph in its Note, under decision record 0015's third exception, and the
  paragraph gets its rows in its own increment. Increments 2.6a and 2.6b recheck the rows that quote their text when
  they land. (Added 2026-12-01; decision record 0017.)
- The topic file `.kiro/skills/medicaid-community-engagement/references/which-months-and-when-it-starts.md`, whose
  first line is `# Which months are checked, how often, and when the requirement starts`, and whose opening sentence
  names the good faith effort exemption, § 435.560, by those words; its item under `## Topics` in `SKILL.md`, at about
  25 words; and, in the skill's description, the words "which months the state checks;" after "high unemployment;",
  which increment 2.6a makes "how the state checks its records or a person's proof, and which months;", the wording
  in the standing constraints. (Corrected 2026-12-01: said "the words "and which months" of the wording in the
  standing constraints."; decision record 0017.) (Corrected 2026-11-13: said "words in the skill's description for
  which months are checked, checks between renewals, six-month renewals and when the requirement starts"; decided by
  the owner.)
- The review page `docs/review/which-months-and-when-it-starts.md`, listed on the landing page, and its start-here
  rows under the key `which-months-and-when-it-starts`, chosen by decision record 0006's rule.
- Its 1 entry of `what-matters-most.md` section 12, "Renewal months must be consecutive", as a row or part of one,
  with the error quoted in the row's Note.
- The inherited row notice-response-period given a dated addition to its Note quoting section 12's entry "You get 30
  days from the notice", which no row quotes today, so that increment 5, which draws its checklist from the rows'
  Notes, finds it once `what-matters-most.md` is retired.
- L2-20, § 435.557(d)(4), that excluded status is not checked again between scheduled renewals unless the state has
  information that it changed, applied in `state-options.md`'s schema at its line "a State may reverify more often".
  `rule-extract.md` subsection 7.6 already stated paragraph (d)(4) at 70be85f, so that passage needs only checking
  against the rows.
- Corrected in place where its rows say otherwise, and pointed in increment 2.8: `what-matters-most.md` section 1 on
  §§ 435.559, 435.560 and 435.915, and section 11 on § 435.560. The parameters of `rule-extract.md` section 10 on its
  paragraphs become State elections of its rows.
  (Added 2026-11-13: the claims on § 435.560 are corrected by increment 2.7b's rows; decision record 0015.)
- The inherited rows rechecked, each given a dated `Corrected:` where a new row shows it says more or less than its
  source: unable-to-verify-at-application, accept-applicant-declaration-of-noncompliance,
  notice-says-how-to-show-compliance and adverse-notice-names-both-failures, for § 435.556;
  more-frequent-check-notice-after-data-check and more-frequent-check-notice-after-information-request, for
  § 435.557(d); reschedule-2027-renewals-to-six-months, which names § 435.559(b) and (c); and
  six-month-renewals-do-not-apply-to-exempt-american-indians-and-alaska-natives, keep-scheduled-2027-renewals,
  first-path-period-not-shorter-than-six-months and shortened-renewal-period-needs-advance-notice, which share its
  subject. The open question "For the adult expansion group from 2027, which governs how often eligibility is renewed:
  the regulation's 12 months or the statute's 6?" is rechecked against the new rows.
  (Added 2026-11-13: reschedule-2027-renewals-to-six-months, the four rows that share its subject, and the open
  question are rechecked again in increment 2.7b, against its rows on six-month renewals; decision record 0015.)
- Where one of its rows sets out a new choice between two rows, the pair added to `CHOICE_PAIRS`, as decision record
  0006 has a later topic extend it.

### Deliberately not

The notice of noncompliance and its 30 days, which increment 1 wrote, beyond the Note on notice-response-period, and
renewals under § 435.916, which increment 3 takes with the other letters. The other Sources that cite `hr1/`, which
increment 3 repoints.
Colorado's look-back months, its start date and its transition path, which are Colorado facts for increment 4. Other
states' implementation dates and early implementers, which are dropped at retirement. Outreach timing under
§ 435.561, which increment 2.8 writes. § 435.560, SSA 1902(e)(14)(L) and SMD 26-001, which increment 2.7b writes.
(Added 2026-11-13; decision record 0015.)

### Why this shape

§ 435.557(d)'s checks between renewals sit here rather than with verification because § 435.559(c) ties an
enrollee's first check to their first renewal initiated on or after the state's implementation date, and six-month
renewals and SMD 26-001's two transition paths decide when that is. It comes before verification, as decision record
0017 decides, because whether and when the requirement can cost a person coverage in 2027 turns on § 435.559,
§ 435.560 and SMD 26-006, which topic 2.7 holds; its checks between renewals are verification under § 435.557(d), so
its rows quote in a Note the words of increment 2.6a's paragraphs they rely on. It comes before outreach, whose notice
explains the months. (Corrected 2026-12-01: said "It follows verification, since its checks between renewals are
verification under § 435.557(d), and comes before outreach,"; decision record 0017.)

### How you know it worked

- `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) and `/opt/homebrew/bin/python3 -m unittest discover -s
  tests` (3.14.6) both pass, each run as its own command.
- `scripts/check-corpus.py` exits 0 under both and prints its counts.
- `docs/review/which-months-and-when-it-starts.md` exists and the checker compares it.
- GovInfo's text of Public Law 119-21 is in `docs/domain/sources/MANIFEST.json`, and no row whose Citation names SSA
  1902(e)(14)(L) has a Source in `hr1/`.
- notice-response-period's Note quotes "You get 30 days from the notice", with its date.
- Each ledger finding this increment applies appears once in its Done entry, applied or rejected with a reason.
- A search of `docs/domain/` outside the stored sources and the research records finds each corrected claim's old
  wording only in its dated correction.
- The Done entry lists each paragraph in Delivers with the rows that carry it, or the reason it has none, and each
  claim of each passage pointed in `rule-extract.md` and `what-matters-most.md` with the row that now carries it.
- A fresh agent session is asked: "I'm already on Medicaid. When will the state first check whether I've met the
  work requirement, and which months will it look at?" It runs, with no skill named, and a miss is handled, as in
  increment 2.1. Its answer says that the requirement is a condition of eligibility for coverage from January 1,
  2027, unless CMS has granted the state a good faith effort exemption or the state chose to start earlier; that for
  a person enrolled on the state's start date, the state must verify compliance at their first renewal initiated on
  or after that date; and that the state checks 1 or more months, as its State plan says and whether or not
  consecutive, from the period since the person's most recent determination or renewal, or, where the state has
  chosen to check between renewals, from the period since their most recent demonstration of community engagement.
  (Corrected 2026-11-13: said "from the period since the person's last determination or renewal, or more often where
  it has chosen to check between renewals"; sizing review 2026-11-13; read in
  docs/domain/cms-2454-ifc/2026-11094.xml:3798 and :3799.) Each date and month count is labeled Conditional on the
  state's choices, which it names, with the agency named as the one to ask. It cites by identifier the rows on
  § 435.559(a), (b) and (c), § 435.556(a)(2) and § 435.557(d), and says which skills it loaded.
- Both docket results are in the Done entry and the watch list, each with the date it was checked.

### Needs from you

The owner's go before it starts, and the owner's decision on how to go on if either docket shows an order on
§ 435.556(a), and the owner's acceptance of a decision record that splits the topic if the inventory shows it would pass
64 rows. (Added 2026-11-13: the acceptance is met by decision record 0015, which the owner accepted on 2026-11-13 and
which splits the topic into 2.7a and 2.7b; decided by the owner.) Nothing else, unless GovInfo refuses automated
requests, in which case a copy downloaded in a browser.

### Done, 2026-12-02

For the owner, a reading route. The rows where a wrong answer costs a person most are all in
`docs/domain/community-engagement-extract.md`, under the topic's heading at line 9224, the file's last topic. Lines
are the tree's after the hand fixes, by `grep -n` on 2026-12-02.

- When the first check comes: requirement-is-a-condition-of-eligibility-from-january-1-2027 (line 10124),
  state-may-implement-before-january-1-2027 (10175) and
  enrollee-first-checked-at-first-renewal-initiated-on-or-after-start (10214), the rows on § 435.559(a) to (c), with
  renewal-initiated-when-ex-parte-review-begins (10409),
  implementation-date-defined (10329) and application-before-start-decided-under-rules-on-submission (10364). R4-1
  rewrote the first two rows' error examples to speak of an application made, or a renewal initiated, before the start
  date, where they had spoken of months nobody assesses.
- Which months: applicant-shows-one-to-three-consecutive-months-before-application (9263) on § 435.556(a)(1), and
  enrollee-shows-one-or-more-months-whether-or-not-consecutive (9304) on (a)(2), with their review periods,
  enrollee-review-period-at-renewal-without-more-frequent-checks (9342),
  enrollee-review-period-with-more-frequent-checks (9390),
  review-period-on-becoming-applicable-after-change-in-circumstances (9428) and
  review-period-runs-between-verifications-including-renewal (9730). Under R4-9, the period between more frequent
  checks runs from the last check: § 435.556(a)(2)(ii)'s "most recent demonstration" is read as the last check, a
  reading of the words that the preamble's example of a check in the third month bears out (2026-11094.xml:1686), and
  the open question that held it open is deleted. The applicant row and the renewal-period row also say, as a reading
  of the words, that no stored source makes the State's start date a floor on the period (R4-1).
- Excluded status between renewals and losing an exclusion:
  excluded-status-not-rechecked-between-renewals-without-new-information (10062), whose State election R1-1 limited to
  a State that has chosen checks between renewals, as the preamble reads § 435.557(d)(4) (2026-11094.xml:1856); and
  losing-excluded-status-uses-the-change-review-period (9847), whose rule item now says, as R4-5 fixed it, that the
  months a person was a specified excluded individual are deemed met, naming
  specified-excluded-individual-is-a-mandatory-exception.
- The two State elections R5-1 fixed: community-engagement-is-a-condition-of-eligibility (9226) and
  requirement-is-a-condition-of-eligibility-from-january-1-2027. Each had read as if everyone is deemed where the
  State has not chosen the hardship exception. Each now says a person may be deemed for a month only under § 435.553,
  where they meet one of its conditions.
- The § 435.915 rows: eligibility-effective-up-to-third-month-before-application (10246), whose Note now covers the
  statute's month before for the adult group and second month before for everyone else (R4-3);
  eligibility-may-start-first-day-of-month (10285); and state-plan-specifies-effective-date (10310).
- The other rows the review changed in substance: state-may-check-more-often-than-each-renewal (9913), its clause on
  the deleted question removed (R4-9); redetermination-means-periodic-renewal-not-change-in-circumstances (9692), whose
  Note quotes § 435.916(d)(1)(ii) and limits its error example to a redetermination of only the changed factor (R4-8,
  FC-O-3); steps-before-moving-into-a-group-subject-to-the-requirement (9773), one of five Notes that had called
  § 435.916 not stored and now say the interim final rule reprints it from line 4232 (R4-7); and the renewal-period
  row's Note, which quotes SMD 26-001 on retroactive months as 2.7b's text (R4-11).

The open questions, in `docs/domain/open-questions.md`, each for CMS with no side picked. Six are new against main,
by a script comparing its `### ` headings with `git show main:`:

- "When a State starts a renewal before the date it is due, which months of the review period does it assess?" (line
  840), the sources silent; its Note now names notice-says-how-to-show-compliance and § 435.558(c)(1)(i)(A) (R4-12).
- "Does the review period after a change in circumstances end before the month the person becomes an applicable
  individual or before the month they enroll in the new group?" (869), the sources silent, their words differing.
- "Where does the review period start after a redetermination on a change in circumstances that begins a new renewal
  period?" (897), from R4-8, the sources silent.
- "For an applicant from 2027, which governs how far back eligibility reaches: the regulation's third month before the
  month of application, or the statute's month before for the adult expansion group and second month before for
  everyone else?" (930), the sources in conflict, widened by R4-3 from the adult group alone.
- "Is community engagement assessed for a month of retroactive eligibility, and on which months?" (973), from R4-2, the
  sources silent.
- "Must the number of months a State requires at a check between renewals equal the number it requires at renewal?"
  (1006), from ledger question 15 under R4-14, the sources silent.

Deleted, under R4-9, being this increment's and never published: "Does the review period between more frequent checks
run from the State's last check or from the last month the person showed community engagement?" Two questions main
holds gained dated Raised entries and stay open: "Which option applies to checks between renewals where a state's plan
records no choice?" (30) and "For the adult expansion group from 2027, which governs how often eligibility is renewed:
the regulation's 12 months or the statute's 6?" (232), the second with a dated addition to its Note.

The start-here rows, 7, chosen under decision record 0006 from the rows that carry section 12's entry and each row
that carries a dangerous ledger finding the topic covers (R4-13):
applicant-shows-one-to-three-consecutive-months-before-application,
enrollee-shows-one-or-more-months-whether-or-not-consecutive,
state-may-not-require-consecutive-or-specific-months, state-may-implement-before-january-1-2027,
enrollee-first-checked-at-first-renewal-initiated-on-or-after-start,
eligibility-effective-up-to-third-month-before-application and renewal-initiated-when-ex-parte-review-begins. Each is
named with its finding under the ledger findings below.

Deviations from the plan, what is still unverified and the judgment calls follow the inherited rows, in that order, and
the review closes the entry.

Built on the branch `corpus-2.7a-which-months-and-when-it-starts`, cut from main at 263a721, after increment 2.4
(8163cd1) and the plan revision for decision record 0017 (263a721). The inventory ran on 2.4's branch before the cut,
as the brief allowed, and changed no tracked file. The build ran as 13 checklist steps on 2026-12-01 from 20:46 to
about 23:21 UTC, each after `git branch --show-current` printed the branch. Then the fresh-session test (23:23 to
23:24), six reviewers (23:28 to 23:57), a fix loop of 8 items (23:59 to about 00:48 on 2026-12-02), two fix checks
(00:50 to 01:02), hand fixes (01:04 to about 01:14) and the fresh-session test again (01:15 to 01:16), all UTC. Every
build, review, fix-loop, fix-check and hand-fix step loaded the skills medicaid-community-engagement and project-docs,
and none committed. The four fresh-session runs, asked with no skill named, each loaded
medicaid-community-engagement and hhs-benefits, and Sol's run after the fixes loaded writing-code as well.

Against "How you know it worked", as observed:

- Tests. After the hand fixes, `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) ran 385 tests, OK, in 166.1 s,
  and `/opt/homebrew/bin/python3 -m unittest discover -s tests` (3.14.6) ran 385, OK, in 202.1 s, both between about
  01:05 and 01:14 UTC; main has 385. Earlier runs, each 385 and OK: the build's, from 23:14:14 to 23:19:52 UTC (161 s
  and 177 s); reviewer 6's in a clone, 23:46:56 to 23:52:52 (165.7 s and 189.5 s); the fix loop's, before about 00:48
  (148 s and 184 s). The one test change, R2-2's, adds the new pair to `in_order` in `tests/test_choice_facts.py`, as
  `REVIEW_PERIOD_PAIR`, so test_the_real_pairs_with_their_rows_in_order_or_with_none_pass reads all four real pairs;
  with the pair swapped it failed at line 177, and passed under both once restored. The tests do not read the extract.
- The checker. After the hand fixes, `scripts/check-corpus.py` under `/usr/bin/python3` (3.9.6) and
  `/opt/homebrew/bin/python3` (3.14.6) each printed "Checked 353 rows (1 say Verified: no, 0 verified by a person), 115
  sources, 10 state facts (2 marked not published), 0 warnings, 353 skill items." and exited 0. Main gives 318 rows,
  112 sources and 318 skill items. The build and the fix loop gave the same output.
- The review page. `docs/review/which-months-and-when-it-starts.md` is 423 lines by `wc -l`, written by
  `scripts/build-review-pages.py`, which wrote 9 pages; the landing page, `docs/review/README.md`, lists it at lines 23
  and 86. The checker compares it: reviewer 6 appended a line in a clone and the checker printed "the page differs
  from what scripts/build-review-pages.py makes; run it" and exited 1.
- GovInfo's text of Public Law 119-21 is in the manifest, at `docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html`.
  The one row whose Citation names SSA 1902(e)(14)(L),
  six-month-renewals-do-not-apply-to-exempt-american-indians-and-alaska-natives (line 1439), has no Source in `hr1/`
  (a Python regex over the extract, the build's and reviewer 6's). 66 Source lines elsewhere still cite
  `docs/domain/hr1/` (`grep -c` on 2026-12-02), increment 3's to repoint.
- notice-response-period's Note quotes "You get 30 days from the notice", marked "(Added 2026-12-01; read in
  docs/domain/cms-2454-ifc/what-matters-most.md:773.)"; line 773 is that entry, moved from 752 by R3-1's marks.
- Each ledger finding the search reaches appears once below, with where it goes.
- The old-wording search, rerun at 01:20:18 UTC on 2026-12-02 while this entry was written, finds each corrected
  claim's old wording only in its dated correction, but "States must implement", also in the stored rule's own text,
  and "Required for medical assistance furnished", whose correction wraps; its strings and command are below.
- Below, too: each paragraph in Delivers with the rows that carry it, each corrected claim with its row, both
  fresh-session runs, and both docket results, which are also in the skill's watch list with their dates and times.

The fresh-session test. The plan's question, with no skill named: "I'm already on Medicaid. When will the state first
check whether I've met the work requirement, and which months will it look at?" Each run was an `agent://wf-coder`
session at effort high, the two models launched together; the orchestrator read each session's log. No build step
ran it, since no checklist item named it. Under the owner's call in the plan's Standing constraints, a miss is
recorded, not tuned for.

- Before the review, 2026-12-01, tree 5596cf29e5d91cca. GPT-5.6 Sol, 23:23:09 to 23:23:27 UTC, read the topic file
  and no row. It gave the first renewal initiated on or after the State's start date, the ex parte start, January 1,
  2027 with an earlier start allowed, 1 or more months not required to be consecutive or specific, from the period
  since the most recent determination or renewal, Conditional and Deferred labels, 7 rows and its skills. It missed
  the condition of eligibility, the good faith effort exemption, the period for a State that checks between renewals
  ("Different review-period rules apply") and any row on § 435.559(a). Claude Opus 5.5, 23:23:09 to 23:24:18, met each
  element but the good faith effort exemption and the period between checks, for which it gave the open question R4-9
  later deleted. It cited 15 rows, each a row in the extract by script, and added SMD 26-001's paths, Colorado unasked
  and SMD 26-006's hold harmless period.
- The question one answer raised. Opus said: "No row says whether months before your state's start date can count at
  the first check. It isn't in the open questions list either." Reviewers 1, 3 and 5 judged no open question needed,
  since § 435.556(a)(2)(i) starts the period at the effective date of the most recent determination or renewal with no
  floor, and the preamble applies the requirement to people "already enrolled ... as of that date" (IFC :2144). R4-1
  settled it that way: no open question, and the Notes of
  applicant-shows-one-to-three-consecutive-months-before-application and
  enrollee-review-period-at-renewal-without-more-frequent-checks say, as a reading of the words, that no stored source
  sets the State's start date as a floor, so months before it fall in the period.
- After the hand fixes, 2026-12-02, tree d60bcbdbb2d2c6ee. Sol, 01:15:19 to 01:15:37, met the first renewal, the ex
  parte start, the months, the period at renewal, a period between checks, the Conditional label, the agency and its
  skills, with 6 rows. It missed more than before: no date at all, so neither January 1, 2027, an earlier start nor
  the good faith effort exemption; no row on § 435.559(a) or (b); and no Deferred label. Opus, 01:15:19 to 01:16:25,
  met each element but the good faith effort exemption, now gave the period from the last check to the next, as R4-9
  reads it, followed the topic file's new pointer to the rows on renewals scheduled in 2027, and cited 15 rows. It still
  found no row on months before a State's start date, since R4-1's reading is in two Notes and not in their items.
- Handling. The good faith effort exemption, missing from all four runs, is 2.7b's to row, and the topic file's
  opening sentence names it. Sol's dateless answer and the earlier weak answers are held for increment 5. Whether
  R4-1's reading belongs in the items is for the owner.

The docket check, before any source or row, under decision record 0007, on 2026-12-01 from 21:43 to 21:46 UTC. Each
query ran through the orchestrator's helper, which calls CourtListener's search API,
`https://www.courtlistener.com/api/rest/v4/search/`, with result type `rd` (RECAP documents, newest filed first) for
the `entries` queries and `r` (RECAP dockets) for the `dockets` queries, and sends its token in the request header.
A session without a token can repeat the entry queries through CourtListener's public feed,
`https://www.courtlistener.com/feed/search/?type=r&q=<query>`, as reviewer 6 did, but not the `dockets` counts: the
feed returns at most 20 documents. PACER was not read. Each query, its UTC time and its result:

- Massachusetts v. Oz, D. Mass. 1:26-cv-12962, docket_id 73546826. `docket_id:73546826 AND entry_number:[152 TO 999]`,
  21:43:06, none. `docket_id:73546826 AND entry_date_filed:[2026-11-07 TO *]`, 21:43:23, none. Control
  `entry_number:[149 TO 151]`, 21:43:45: 149 (the judgment of 2026-10-29), 150 (the transcript of the hearing of
  2026-10-22) and 151 (its notice of filing), both 2026-11-06. Control `entry_date_filed:[2026-11-06 TO *]`, 21:44:07:
  150, 151 and a minute entry with no number for the same notice of filing.
- Taylor v. Kennedy, Jr., D. Md. 1:26-cv-03705, docket_id 74813673. `docket_id:74813673 AND entry_number:[84 TO 999]`,
  21:44:29, none. `docket_id:74813673 AND entry_date_filed:[2026-11-18 TO *]`, 21:44:49, none. Control
  `entry_number:[82 TO 83]`, 21:44:59: 82 (a paperless order of 2026-11-12) and 83 (the plaintiffs' reply of
  2026-11-17). Control `entry_date_filed:[2026-11-17 TO *]`, 21:45:08: 83.
- Appeals, `dockets` queries. `court_id:ca1 AND caseName:(Massachusetts AND Oz)`, 21:45:22, count 0.
  `court_id:ca1 AND caseName:(Taylor AND Kennedy)`, 21:45:29, count 0. `court_id:ca4 AND caseName:(Taylor AND
  Kennedy)`, 21:45:41, count 1: No. 23-2298, filed 2023-12-20, docket 68144028, taken to be another case by its date
  (an inference; its docket was not opened). Control `court_id:mad AND caseName:(Massachusetts AND Oz)`, 21:46:30,
  count 1, the district docket. Control `court_id:ca1 AND caseName:(Massachusetts)`, 21:46:40, count 53.
- Reviewer 6's repeat through the public feed, 23:48:52 to 23:51:18 UTC: the same entry results, the minute entry
  included, and no appellate docket; the ca4 query gave 20 documents, all of docket 68144028, and the two controls 20
  each, the feed's cap.

The outcome under increment 2.1's rule: no notice of appeal, Rule 59(e) or other motion, request to stay or order in
either case, and no appellate docket for either, so nothing on § 435.556(a) and no stop. RECAP can lag the court's own
docket. Taylor v. Kennedy's last brief was due 2026-12-02, after the check.

Before the commit the orchestrator ran the checks again, on 2026-12-02 from 01:17:34 to 01:21:37 UTC, with the same
helper and endpoints: Massachusetts v. Oz, entries 152 on and filed 2026-11-07 on, none, control 149 to 151, 3 entries;
Taylor v. Kennedy, entries 84 on and filed 2026-11-18 on, none, control 82 and 83, 2 entries, its last brief, due that
day, not yet in RECAP; the First Circuit by `caseName:(Massachusetts AND Oz)`, count 0, with controls since 2026-11-14,
count 11, and the district docket, count 1. The Federal Register's API from 2026-12-01 for CMS,
`food-and-nutrition-administration` and the IRS, count 0 each, and the term from 2026-11-25, count 0, with controls CMS
from 2026-11-24, count 4, `food-and-nutrition-administration` from 2026-11-14, count 7, and the term from 2026-11-01,
count 4; public inspection, 71 documents, none from those agencies. medicaid.gov's page, 200, 18,295 bytes, latest
posting 11/13/2026; HCPF's two pages, each dated November 18, 2026. Nothing new, so no stop under decision record 0007,
and the watch list needed no change.

The watch list, all 19 items gone through on 2026-12-01 from 21:47 to 21:50 UTC, nothing stored:

- medicaid.gov's community engagement page, 21:47:49, 200, 18,295 bytes, with the header set of the manifest's SMD
  26-006 entry: the latest "Posted" date 11/13/2026, SMD 26-006.
- The Federal Register API, `https://www.federalregister.gov/api/v1/documents.json?per_page=100&order=newest` with
  `conditions[publication_date][gte]=2026-12-01`, 21:47:59 to 21:48:25: 0 for each of the agencies
  `centers-for-medicare-medicaid-services`, `internal-revenue-service` and `food-and-nutrition-administration` (as
  `conditions[agencies][]=<slug>`) and for `conditions[term]=%22community%20engagement%22%20medicaid`, with controls
  from earlier dates of 4, 4, 7 and 4; no final rule on SNAP's 2026-22936 or 2026-22944. Public inspection,
  `public-inspection-documents/current.json`, 21:48:25: 71 documents, none from CMS, the IRS or the Food and
  Nutrition Service or Administration. Reviewer 6 repeated each, 23:51:40 to 23:51:49, with the same results.
- The Food and Nutrition Service's slug: `food-and-nutrition-service` returned 0 at 21:48:00, even for its control from
  2026-11-01, and the API's agency list files the SNAP documents under `food-and-nutrition-administration`. Reviewer
  6 found the old slug gives 1 document from 2026-06-01 and the new one none before it, so the change came after
  2026-06-01. The skill's SNAP watch item now says so, dated, and the orchestrator decided that every later check uses
  the new slug. The orchestrator also corrected increment 2.3b's Done entry in place, which had said its check found
  "no Food and Nutrition Service document": it now gives the 7 documents from 2026-11-14, with a dated Corrected.
- eCFR, 21:48:43, `https://www.ecfr.gov/api/versioner/v1/titles.json`: title 42 up to date as of 2026-11-30; parts 431
  and 435 last amended 2026-07-31. HCPF's two pages, 21:47:49, dated November 18, 2026, name neither the Medical
  Services Board, 8.100, hardship nor hold harmless.
- Colorado's 10 CCR 2505-10 8.000, 21:49:17: the watch item's event has happened. The current version is a Permanent
  Rule, version 12734, effective 11/14/2026, adopted 09/11/2026, eDocket 2026-00328 and 2026-00543; version 12612,
  the Emergency Rule `co.json` cites, is archived. Section 8.057 of version 12734's PDF (989,594 bytes, read to
  scratch) has 5,971 words against the stored version's 5,972, the one difference "forty-five" broken across a line,
  and the five quotes `co.json` cites each appear once. The orchestrator decided: a dated update to the skill's watch
  item; the three state facts, `hearing-request-window-at-most-90-days`,
  `agency-may-reinstate-within-10-days-after-action` and `services-maintained-when-hearing-requested-before-action`,
  keep their words; increment 4 rechecks their notes, whose "Emergency Rule, effective 07/10/2026" and "the current
  version" are out of date; nothing for 8.000 is stored.
- The other items were not yet due or had nothing new.

The sources stored, 3 new entries in `docs/domain/sources/MANIFEST.json`, 115 by Python's `len` of its `sources` list
against 112 on main. The manifest records each one's address, command, size and SHA-256, so they are not repeated
here. No `.gitattributes` line was added, since `docs/domain/sources/** -text` covers them (`git check-attr` gives text
unset for all three). Reviewer 6 re-fetched each with its manifest command at 23:48:36 UTC and got the same bytes.

- `docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html`, GovInfo's text of Public Law 119-21, fetched
  2026-12-01T21:52:58Z, the same SHA-256 as the sizing copy of 2026-11-13.
- `docs/domain/sources/ecfr/2026-11-30/42-cfr-435.915.xml`, 42 CFR 435.915 as eCFR gave it for 2026-11-30, fetched
  2026-12-01T21:52:58Z. `titles.json`, read at 21:52:42Z, gave that date and also said `import_in_progress` true, which
  the entry's note records. At about 23:48 UTC reviewer 6 read `titles.json` again: title 42 up to date as of
  2026-11-30 with `import_in_progress` false, and the manifest's command fetched the same bytes (R6-8).
- `docs/domain/sources/govinfo/42-usc-1315-2024-edition-2026-12-01.html`, 42 U.S.C. 1315, section 1115 of the Social
  Security Act, in the 2024 edition, fetched 2026-12-01T21:53:07Z; the 2025 edition's address redirected to an error
  page. It is current through 2025-01-06, so it lacks the subsection (g) that Pub. L. 119-21 sec. 71118 adds, as its
  note says. It is cited in the Note of state-may-implement-before-january-1-2027, under decision record 0015's second
  exception.

The five Sources of six-month-renewals-do-not-apply-to-exempt-american-indians-and-alaska-natives were repointed from
`docs/domain/hr1/` to the stored Public Law, at its lines 14713, 14734, 15784, 15789 and 15793, each quote found by
`grep -n -F`. The stored law wraps its lines, so each Source quotes one line's part of the passage it quoted whole
before, and the Note gives each passage's line span. The row's Verified became 2026-12-01, and its Corrected field
quotes every old string. No link change was needed: every new Citation is 42 CFR or a preamble page, which the review
pages already link.

The ledger findings. The search, repeatable as one command: `grep -n -i -F -e 435.556 -e '435.557(d)' -e 435.559 -e
435.915 -e consecutive -e look-back -e 'more frequent' -e 'between renewals' -e retro -e more-frequent -e 2026 -e 'first
CE review' -e 'month before' -e lookback docs/domain/research/2026-10-16-policy/ledger.md`. The build's eight terms,
the first eight, found 7 lines; R4-14 added "retro", "more-frequent", "2026", "first CE review" and "month before", and
R6-1 "lookback", which the build's "look-back" missed. Together they find 73 distinct lines of the ledger's 253,
counted again on 2026-12-02 by that command and `wc -l`. Each line below gives the finding, the rating in
the ledger's Direction column where it has one, and where it goes. "Applied 2026-10-23" means an older analysis file
already carries a dated correction naming the finding.

- :1, :3, :10, :11 and :18, the ledger's title, date and method: nothing.
- :40, L1-4, neither: the June 29 correction governs §§ 435.557 and 435.558. Carried by the five rows on § 435.557(d),
  each citing `C1-2026-11094.xml`: state-may-check-more-often-than-each-renewal,
  more-frequent-checks-follow-the-whole-subpart, check-for-a-new-exclusion-before-each-more-frequent-check,
  more-frequent-check-uses-all-reliable-information-before-asking and
  excluded-status-not-rechecked-between-renewals-without-new-information.
- :48, L3-2, neither: the complaint's counts, carried as decision record 0007's account in the Note of
  applicant-shows-one-to-three-consecutive-months-before-application, that the complaint names § 435.556(a)(1) and (2)
  and the States' motion does not press them.
- Other states' months, each applied 2026-10-23 in `state-options.md` and each rejected here as another state's fact,
  their federal side carried by applicant-shows-one-to-three-consecutive-months-before-application and
  enrollee-shows-one-or-more-months-whether-or-not-consecutive, whose State elections set no number beyond the
  paragraph's range, so no row makes 1 month a default: :52, L4-8, burdensome, Arkansas's renewal months; :67, L8-7,
  "burdensome for AR", read against the rows on 2026-12-02 and left, since Idaho's and Indiana's 3 and Arkansas's 1
  sit inside both ranges; :99, L3-17, "dangerous: federal default shows 1 month", Kentucky's 1 and 3 (at
  `state-options.md` :357); :103, L4-14, "dangerous for ID and IN"; :104, L4-15, dangerous, more than 1 month at
  renewal in six states, the choices dropped at retirement; and :112, L5-2, "neither; matches federal default",
  Colorado's months, increment 4's. The dangerous three make both rows start-here rows. Indiana's months before each
  renewal also bear on state-may-not-require-consecutive-or-specific-months, whose Note carries question 8.
- :58, L4-16, "neither, deadline past": increment 2.8. North Carolina's 3-month lookback set a July 1, 2026 outreach
  deadline under § 435.561(b); the claim at `rule-extract.md` :934, "Only Idaho and Indiana were on the July schedule",
  has no correction and is left for 2.8. The months are
  applicant-shows-one-to-three-consecutive-months-before-application's.
- :76, L8-16's rest, "dangerous for Montanans, who face enforcement now", and :125, L6-12, dangerous, Montana's hold
  harmless period and its 3 months: carried by state-may-implement-before-january-1-2027, a State that implements early
  enforcing before 2027, and for L6-12 by enrollee-shows-one-or-more-months-whether-or-not-consecutive. Applied
  2026-10-23 at `rule-extract.md` :952; Montana's, Iowa's and Georgia's facts are other states'; the build rejected
  L6-12 as Montana's; SMD 26-006 is 2.7b's. Start-here rows.
- :85, L2-4 and L3-11, dangerous, "under Option 1 first CE review can come in January 2027": carried by
  enrollee-first-checked-at-first-renewal-initiated-on-or-after-start and
  renewal-initiated-when-ex-parte-review-begins, so a renewal SMD 26-001's first option pulls into January 2027 is the
  first check. The options are SMD 26-001's, increment 1's four rows from reschedule-2027-renewals-to-six-months to
  shortened-renewal-period-needs-advance-notice and 2.7b's to row; applied 2026-10-17 to 2026-10-19 in the analysis
  files. Both rows start-here.
- :83, L1-12 and L3-5, "neither now": Taylor v. Kennedy, through the watch list; the Recheck of
  check-for-a-new-exclusion-before-each-more-frequent-check and
  more-frequent-check-uses-all-reliable-information-before-asking names an order in it on § 435.557(a)(vii) or
  (a)(viii). No row of this topic is on a provision the case challenges.
- :87, L2-7, neither: the caretaker page is another topic's; the guide's self-contradiction on months at more frequent
  checks went to question 15's open question (:234).
- :95, L2-20, burdensome, and its add lists :169 and :181: applied, in
  excluded-status-not-rechecked-between-renewals-without-new-information, in `state-options.md`'s "a State may
  reverify more often" (now :223 by `grep -n`; the ledger's :159 is an older numbering) and in `rule-extract.md`
  section 10's frailty reverification row (:849). :169's other items are other topics'.
- :101, L4-5, "dangerous: corpus default promises a second window": the danger is the default of § 435.558(b)(2) that
  `state-options.md` gave (`unableToVerifyAtRenewal`, now "no default"), the notices topic's
  renewal-notice-with-renewal-form and renewal-notice-after-renewal-form-period. Nebraska's values are rejected as
  another state's; the federal rules are applicant-shows-one-to-three-consecutive-months-before-application,
  enrollee-shows-one-or-more-months-whether-or-not-consecutive and state-may-check-more-often-than-each-renewal. No
  start-here row here.
- :115, L5-9, dangerous, whether the requirement is assessed for a retroactive month: carried by the open question "Is
  community engagement assessed for a month of retroactive eligibility, and on which months?", raised by
  eligibility-effective-up-to-third-month-before-application and
  applicant-shows-one-to-three-consecutive-months-before-application. Colorado's practice is increment 4's. Start-here
  row: eligibility-effective-up-to-third-month-before-application.
- To other increments: :46, L2-18 and L8-17, neither, CMS's Emmy system (2.6b); :50, L3-10, neither, the 6-month
  renewals (2.7b); :98, L3-16, neither, the good faith effort exemption (2.7b); :100, L3-18, neither, Colorado's
  HB26-1235, :111, L5-1, neither, the draft 8.100, and :210, Colorado's sources (increment 4).
- Nothing here, each another topic's or no finding: :43, L1-11, L3-1, L5-15 and L8-16's date, neither, the hearing
  date corrected 2026-10-23; :45, L2-6, L4-6 and L6-2, neither, the MACPro guide, not stored, on which no row rests;
  :49, L3-4, neither, the medically frail topic's history; :56, L4-12, burdensome, Nebraska's frailty documents; :60,
  L5-20, "if copied: frailty dangerous, evidence rules burdensome", Coverage Compass; :61, L5-21, "TDIU omission
  burdensome; SSR line dangerous", Colorado's veterans pages; :62, L7-4, and :63, L7-5, neither, SNAP; :71, L8-11,
  "six pathways burdensome; rest neither"; :73, L8-13, neither, the files' ages; :75, L8-15, "dangerous for those
  rows", hardship plans, the hardship topic's; :82, L1-9, dangerous, the premium tax credit bar, the notices topic's
  notice-says-consequences-including-premium-tax-credit; :88, L2-8, burdensome, the frailty tiers and five-year
  lookback; :102, L4-7, "neither until resolved", Georgia Pathways; :117, L5-16 and L6-11, :120, L6-3, and :126,
  L7-7, "state copy burdensome", letter templates and SNAP wording; :140, L7-2, and :141, L7-9, Ledger C with no
  rating, SNAP and TANF; :187, `supporting-regs/`; :205, the IRS proposed rule; :209, Georgia's letter; :214, other
  states' pages; :230, :231 and :233, questions 11, 12 and 14; :242, what the ledger did not verify; :251, its scratch.
- Sources and proposed changes, no rating: :160, :195 and :199, the correction's file, stored by increment 1, as :40;
  :165 and :167, as :43, :58, :76 and :125; :184, the lookback gap (L4-14, L4-18), applied 2026-10-23; :200, eCFR's
  §§ 435.550 to 435.563, 435.907 and 435.916: this topic stores § 435.915, and § 435.916 is increment 3's, reprinted
  in the interim final rule from line 4232; :201, SMD 26-001, stored and 2.7b's; :202, the MACPro guide, as :45; :203
  and :204, the IFC deck (2.7b's) and the frailty deck (the medically frail topic's).
- :222, question 3, whether Colorado's review window ends when ex parte review starts: the federal text is in
  enrollee-review-period-at-renewal-without-more-frequent-checks, renewal-initiated-when-ex-parte-review-begins and
  the early-renewal open question; Colorado's part is increment 4's.
- :227, question 8, Indiana's three named months: enrollee-shows-one-or-more-months-whether-or-not-consecutive and
  state-may-not-require-consecutive-or-specific-months; Indiana's part rejected; slide 29 is checked when 2.7b stores
  it.
- :234, question 15, the months at more frequent checks, read against the preamble's "the number of months specified
  under § 435.556(a)(2)" (IFC :1685). The sources leave it open: (a)(2) gives one "1 or more months, as specified in
  the State plan" before its periods (:3794, :3796), (b) bars a longer period (:3801), the preamble speaks of the
  number at renewal (:1680) and "between verifications" (:1806), and its example uses 1 month at both (:1686). New
  open question, "Must the number of months a State requires at a check between renewals equal the number it requires
  at renewal?", raised by enrollee-shows-one-or-more-months-whether-or-not-consecutive and
  review-period-runs-between-verifications-including-renewal, whose Notes and items name it.
- :235, question 16, months lived in 2026: carried, under R4-1, by the Notes of
  applicant-shows-one-to-three-consecutive-months-before-application and
  enrollee-review-period-at-renewal-without-more-frequent-checks, a reading of the words; no open question.

Dangerous findings in the hits that this topic does not cover, so no start-here row here: L8-15 (:75), L1-9 (:82),
L4-5 (:101), and L5-20 and L5-21 (:60, :61).

Section 12 of `what-matters-most.md`. Its 1 entry for this topic, "Renewal months must be consecutive" (now line 772),
applied: quoted exactly in the Notes of state-may-not-require-consecutive-or-specific-months, which is the
correction, and enrollee-shows-one-or-more-months-whether-or-not-consecutive, which carries the regulation's "whether
or not consecutive" and names it. Its entry "You get 30 days from the notice" (now 773), applied as Delivers says: a
dated addition to notice-response-period's Note (line 32), saying the 30 calendar days begin on the date the person
receives the notice, which (c)(4) presumes is 5 days after the date on it unless they show otherwise. Section 12's
"about 35" is reported with the open question "Is the date a notice of noncompliance is received the first of the 30
calendar days to answer it?", and the deadline printed on the letter is named as the one to meet.

Delivered, by paragraph, with the rows that carry it. The topic adds 35 rows, by the 35 `+### ` lines and 0 `-### `
lines of `git diff main` on the extract: 22 regulation and 13 preamble by Tier, 28 with State election yes and 7 no,
every Error direction dangerous. The inventory had 44 candidates; the 9 that folded are named after their paragraphs.
The IFC is `docs/domain/cms-2454-ifc/2026-11094.xml` and C1 the June 29 correction,
`docs/domain/sources/federal-register/C1-2026-11094.xml`.

- § 435.556(a), the words before (a)(1): community-engagement-is-a-condition-of-eligibility.
- § 435.556(a)(1), with (a)'s "The State must require":
  applicant-shows-one-to-three-consecutive-months-before-application; preamble
  applicant-must-show-every-month-the-state-elects (IFC :1665).
- § 435.556(a)(2), its opening words: enrollee-shows-one-or-more-months-whether-or-not-consecutive; preamble
  enrollee-meets-it-in-any-months-of-the-review-period (:1669), state-may-not-require-consecutive-or-specific-months
  (:1670, :1804) and redetermination-means-periodic-renewal-not-change-in-circumstances (:1678; the inventory said
  :1677, a closing tag).
- § 435.556(a)(2)(i): enrollee-review-period-at-renewal-without-more-frequent-checks, with B4, the eligibility period
  as the review period at renewal (:1676), folded into its Note.
- § 435.556(a)(2)(ii): enrollee-review-period-with-more-frequent-checks; preamble
  review-period-runs-between-verifications-including-renewal (:1685), with B7, the month-3 example (:1686), folded in
  as a Source and a sentence.
- § 435.556(a)(2)(iii): review-period-on-becoming-applicable-after-change-in-circumstances; preamble
  steps-before-moving-into-a-group-subject-to-the-requirement (:1698),
  change-review-period-counts-the-lesser-number-of-months (:1699) and
  losing-excluded-status-uses-the-change-review-period (:1703 to :1707).
- § 435.556(b): no-more-months-than-the-review-period. § 435.556(c):
  assessment-not-applied-to-specified-excluded-individuals, with B8 (:1694) folded into its Note.
- § 435.556(d), its opening words: eligibility-notice-states-basis-or-intended-action-and-reasons; preamble
  losing-excluded-status-is-an-action-with-advance-notice (:1712). (d)(1) and (d)(2):
  eligibility-notice-says-whether-specified-excluded and
  eligibility-notice-says-whether-applicable-and-whether-months-met, with B12 (:1711) folded into both Notes.
- § 435.557(d), from the June 29 correction, which governs: its opening sentence,
  state-may-check-more-often-than-each-renewal (C1 :85, :86), with C8 (:1805) folded in as a Source, since the State
  election rests on it; (d)(1), more-frequent-checks-follow-the-whole-subpart (C1 :88), with C6 (:1786 to :1788) in
  its Note; (d)(2), check-for-a-new-exclusion-before-each-more-frequent-check (C1 :89); (d)(3),
  more-frequent-check-uses-all-reliable-information-before-asking (C1 :90), renamed from the inventory's
  use-all-reliable-information-before-asking-the-person; (d)(4),
  excluded-status-not-rechecked-between-renewals-without-new-information (C1 :91), ledger L2-20, and preamble
  excluded-not-rechecked-unless-change-or-anticipated-change (:1788), with C9 (:1856) in the (d)(2) and (d)(4) Notes.
- § 435.559(a): requirement-is-a-condition-of-eligibility-from-january-1-2027; preamble implementation-date-defined
  (:2134) and application-before-start-decided-under-rules-on-submission (:2138, :2142), with D9, the December 15,
  2026 example, folded in as Sources and a sentence, and D10 (:2144) in the Notes of the (a) and (c) rows.
  § 435.559(b): state-may-implement-before-january-1-2027. § 435.559(c):
  enrollee-first-checked-at-first-renewal-initiated-on-or-after-start; preamble
  renewal-initiated-when-ex-parte-review-begins (:2149, :2151).
- § 435.915, as the preamble applies it (:2138), from the eCFR copy of 2026-11-30:
  eligibility-effective-up-to-third-month-before-application ((a), (a)(1), (a)(2)),
  eligibility-may-start-first-day-of-month ((b)) and state-plan-specifies-effective-date ((c)).

Whether the requirement is assessed for a retroactive month has no row: no stored source says. The build wrote
nothing on it; R4-2 made it the open question named above, and Colorado's practice, from an HCPF FAQ that is not stored
(ledger L5-9), is increment 4's.

What each paragraph brings in, and how decision record 0015 handled it. Rows here: § 435.915, 3, as the plan's mark
gave it. Rowed in their own topics and named by their rows: § 435.551 (applicable-individual-defined and its two
rows, 2.1), § 435.552 (2.4), § 435.553 (2.3a), § 435.554 (2.1 and 2.2), § 435.555 (2.3b), § 435.558 (increment 1),
and § 431.210(a) and (b), § 431.211 and § 431.220(a)(1) (increment 1). Stored and cited in a Note, the second
exception: SSA 1115, named in § 435.559(b), as 42 U.S.C. 1315 in state-may-implement-before-january-1-2027. Quoted in
a Note as increment 3's, the third exception: § 435.916 and its (a)(2), (c), (d) and (d)(1)(ii), in
enrollee-review-period-at-renewal-without-more-frequent-checks,
review-period-on-becoming-applicable-after-change-in-circumstances,
redetermination-means-periodic-renewal-not-change-in-circumstances (:4272, from R4-8),
excluded-not-rechecked-unless-change-or-anticipated-change (§ 435.916(d)(2), :4273) and
renewal-initiated-when-ex-parte-review-begins (:4240); and §§ 435.917, 435.918, 431.201 and 435.905(b), in
eligibility-notice-states-basis-or-intended-action-and-reasons. Part 431 subpart E, which § 435.556(d) names, has 26
sections by the sizing copy's headings, 7 rowed by increment 1 and the rest given to increment 3 or left out by its
plan item of 2026-11-13, so no part 431 row here.

Left out under the first exception, each a passage that cannot change whether the requirement applies to a person,
whether they meet it or what they must do: the preamble's advice to States at :1666, :1680 (quoted in
enrollee-shows-one-or-more-months-whether-or-not-consecutive's Note), :1688, :1696's "States should ensure" and
:1806's "States are advised to consider". Not rowed because existing rows carry them: :1663
(specified-excluded-individuals-are-not-deemed-compliant, 2.3a) and :1708
(specified-excluded-individual-is-a-mandatory-exception, 2.3a, quoted in
losing-excluded-status-uses-the-change-review-period). The definitions the brought-in definitions use were handled
in 2.1, 2.2, 2.3a and 2.4, and § 435.557(a)'s are 2.6a's.

Text of later increments quoted in Notes, each paragraph to be rowed in its own increment, which rechecks these rows.
Text that increments 2.5, 2.6a and 2.6b own is quoted under decision record 0017; text that 2.7b and 2.8 own, under
decision record 0015's third exception, since 0017 covers only 2.5's and 2.6's (0017 :41), as the fix loop found and
the topic's Notes now say.

- 2.5, under 0017: § 435.552(a)(6) and (a)(7), from IFC :3530 and :3531, in
  community-engagement-is-a-condition-of-eligibility.
- 2.6a, under 0017: § 435.557(a)'s reliable information available to the State, from C1 :29, in
  check-for-a-new-exclusion-before-each-more-frequent-check; § 435.557(c)(1), from C1 :65 and :67, in
  more-frequent-checks-follow-the-whole-subpart; § 435.557(b)(2), through the preamble at :1790, and § 435.557(a) to
  (c) by name, in more-frequent-check-uses-all-reliable-information-before-asking; section II.I.7 at :1854, in
  assessment-not-applied-to-specified-excluded-individuals.
- 2.6b: none.
- 2.7b, under 0015: SSA 1902(e)(14)(L), in enrollee-review-period-at-renewal-without-more-frequent-checks (the stored
  Public Law :14712 and :14713), redetermination-means-periodic-renewal-not-change-in-circumstances and
  state-may-check-more-often-than-each-renewal (from :1806); § 435.560(a) (:4006 to :4009) and SMD 26-006 (:50 to
  :52, :76 to :78), in requirement-is-a-condition-of-eligibility-from-january-1-2027; SMD 26-001, in
  enrollee-review-period-at-renewal-without-more-frequent-checks (:229 to :231, on retroactive months, from R4-11),
  enrollee-first-checked-at-first-renewal-initiated-on-or-after-start (:172, :173, :268),
  eligibility-effective-up-to-third-month-before-application (:249, :250, footnote 16),
  eligibility-may-start-first-day-of-month (:226 to :231), state-plan-specifies-effective-date (:227, :228) and
  renewal-initiated-when-ex-parte-review-begins (:268 to :270, footnote 107 at IFC :2156); and Pub. L. 119-21 § 71112
  (:14907 to :14973), in eligibility-effective-up-to-third-month-before-application. The IFC deck's slide 29 is named,
  not quoted, in state-may-not-require-consecutive-or-specific-months; 2.7b stores it.
- 2.8, under 0015: § 435.561(b)(1), (b)(2), (b)(3)(iv)(C) and (c), in implementation-date-defined,
  application-before-start-decided-under-rules-on-submission and
  losing-excluded-status-is-an-action-with-advance-notice; and the preamble's outreach timing at :2276, in
  applicant-shows-one-to-three-consecutive-months-before-application (from R4-1).

The open questions, by the rows their Raised entries name and the sources they set side by side; O is
`docs/domain/open-questions.md`, its titles in the reading route above:

- O :840, early renewal: enrollee-review-period-at-renewal-without-more-frequent-checks and
  renewal-initiated-when-ex-parte-review-begins; (a)(2)(i)'s "renewal is due" (IFC :3798) against the preamble's
  renewal initiated when ex parte review begins (:2149) and its about 3 months (:1680). Its Note quotes C1 :163 and
  names notice-says-how-to-show-compliance (R4-12).
- O :869, the change in circumstances: change-review-period-counts-the-lesser-number-of-months and
  review-period-on-becoming-applicable-after-change-in-circumstances; (a)(2)(iii)'s "becomes an applicable individual"
  (:3800) against the preamble's "enrolls in coverage in a group" (:1699).
- O :897, the redetermination, Raised 2026-12-02: redetermination-means-periodic-renewal-not-change-in-circumstances;
  § 435.916(d)(1)(ii)'s new 12-month renewal period (:4272), the preamble's reading of "redetermination" (:1678) and
  its eligibility period as the review period (:1676).
- O :930, how far back: eligibility-effective-up-to-third-month-before-application; § 435.915(a)
  (`ecfr/2026-11-30/42-cfr-435.915.xml:4`) against SSA 1902(a)(34)(A) and (B) and 1905(a) as Pub. L. 119-21 § 71112(a),
  (b) and (d) amend them, and SMD 26-001's footnote 16. The interim final rule has no line naming § 71112 or SSA
  1902(a)(34) (`grep -c` 0), so the preamble gives no reading.
- O :973, the retroactive month, Raised 2026-12-02: eligibility-effective-up-to-third-month-before-application and
  applicant-shows-one-to-three-consecutive-months-before-application; § 435.556(a)(1) (:3792), § 435.559(a) (:3996)
  and § 435.915(a), with SMD 26-001 :229 to :231 quoted as 2.7b's.
- O :1006, the months at a check, Raised 2026-12-02: enrollee-shows-one-or-more-months-whether-or-not-consecutive and
  review-period-runs-between-verifications-including-renewal; the lines given with ledger question 15 above.
- O :30, main's: state-may-check-more-often-than-each-renewal and
  more-frequent-check-uses-all-reliable-information-before-asking.
- O :232, main's 12-or-6 question, rechecked: § 435.556(a)(2)(i) runs the period to the date the renewal is due,
  "consistent with section 1902(e)(14)(L) of the Act" and with § 435.916 (IFC :3798), without saying which sets how
  often that date comes, and the (c) row says nothing on frequency. It stays open, with a dated addition to its Note
  and a Raised entry by enrollee-review-period-at-renewal-without-more-frequent-checks. The fix loop gave it conflict
  prose at the start of the topic file's `## The months an enrollee shows, and the review period at renewal`, and
  FC-O-10 named the American Indians and Alaska Natives that clause (ii) exempts.

Under FC-O-4, the four questions new or widened in the review (O :897, :930, :973 and :1006) keep in Why it is open
their tag and two sentences naming the sources and how; the rest moved word for word to the start of the Note. Main's
19 questions whose Why it is open runs past the Formats' "one or two plain sentences" were left; the owner may want
them shortened the same way.

The corrected claims, each in place with a dated `(Corrected 2026-12-01: said "...")` after it, and the row that now
carries it, at the lines after the hand fixes. None was pointed: pointing `what-matters-most.md` section 1 is
increment 2.8's, and its claims on § 435.560 are 2.7b's.

- `what-matters-most.md` section 1, the table's January 1, 2027 row, "**States must implement.** Some are earlier"
  (mark at :68), now a condition of eligibility unless the State is granted an exemption under § 435.560:
  requirement-is-a-condition-of-eligibility-from-january-1-2027, with state-may-implement-before-january-1-2027 for
  "Some are earlier".
- Section 1's "**Pending applications are grandfathered.**" and "is adjudicated under the rules in effect on the
  filing date" (mark at :84), now decided under the rules on the date they were submitted, with no eligibility
  determination yet made: application-before-start-decided-under-rules-on-submission. R5-3 made its opening, which
  this increment had left bold, a plain sentence (:79).
- Section 1's '"Initiated" is defined: the renewal is initiated when' (mark at :99), now the preamble's word,
  considered initiated when ex parte review begins: renewal-initiated-when-ex-parte-review-begins.
- `rule-extract.md` subsection 7.6, (d)(3)'s "regardless of how the person previously demonstrated compliance" (mark at
  :561), now the preamble's words with their page: more-frequent-checks-follow-the-whole-subpart; and (d)(4) (mark at
  :569), now with the regulation's condition and "has changed", the anticipated change being the preamble's:
  excluded-status-not-rechecked-between-renewals-without-new-information and
  excluded-not-rechecked-unless-change-or-anticipated-change.
- `rule-extract.md` section 9, "Required for medical assistance furnished" (mark wrapping :669 to :670), now with the
  § 435.560 exemption and "as a condition of eligibility":
  requirement-is-a-condition-of-eligibility-from-january-1-2027; and its box item "**1. Pending applications are
  grandfathered.**" (mark at :685), as in section 1.
- `rule-extract.md` section 10, "Renewal months required" (:822), "≥ 1, non-consecutive" now "≥ 1, whether or not
  consecutive; the State may not require them to be consecutive or dictate which months":
  enrollee-shows-one-or-more-months-whether-or-not-consecutive and state-may-not-require-consecutive-or-specific-months.
  Its other parameters on these paragraphs were checked as State elections of their rows and left: application
  lookback months (applicant-shows-one-to-three-consecutive-months-before-application), more frequent verification
  (state-may-check-more-often-than-each-renewal), months per more frequent verification
  (enrollee-review-period-with-more-frequent-checks with review-period-runs-between-verifications-including-renewal)
  and the implementation date (state-may-implement-before-january-1-2027).
- L2-20, each marked (Added 2026-12-01; L2-20; read in C1-2026-11094.xml:91.): `state-options.md`'s schema at
  frailtyReverificationMonths' "a State may reverify more often" (:223, the mark at :226), and `rule-extract.md`
  section 10's "Medical-frailty reverification frequency" Note cell (:849).

Checked against the rows and left: section 1's "Existing enrollees wait for their first *initiated* renewal", its
paragraph on the rejected end-date trigger and "Who can be checked in early 2027"; 7.6's first bullet and (d)(2);
section 1's and section 9's "may not face community engagement until mid-2027", which turns on 6-month renewals and
SMD 26-001's paths, 2.7b's; `what-matters-most.md` section 7's "not necessarily consecutive", which matches the rows.

The Added marks for claims that take one side of an open question, each keeping main's words and naming the question
by its title with both sources' words. R3-1's, "(Added 2026-12-02; full review 2026-12-01, corpus R3-1; ...)", placed
as paragraphs after the tables: `rule-extract.md` after section 6's table, on its renewal row (the early-renewal
question, mark at :432) and its mid-period row (the change-in-circumstances question, :442);
`what-matters-most.md` after section 7's table, the same two (:570 and :580); `state-options.md`, the JSDoc of
`renewalIntervalMonths` (the early-renewal question, :183); and `hr1/HR1-Impact-Summary.md` section 10 on § 71112 (the
how-far-back question, :278). FC-O-1's, for the months-at-a-check question, quoting IFC :3796 and :1685:
`rule-extract.md` :824, the row "Months required per more-frequent verification"; `state-options.md` :98 to :105,
comment lines after `moreFrequentVerification`; and `state-options.md` :287, the `verificationMonthsRequired` row.
The cells on the period between more frequent checks (`rule-extract.md` :421, `what-matters-most.md` :559) needed no
mark once R4-9 deleted that question.

The old-wording search. Command: `git grep -n -i -F --untracked "<string>" -- docs/domain ':!docs/domain/sources'
':!docs/domain/research' .kiro/skills docs/review scripts`, once for each of nine strings: "applications are
grandfathered", "rules in effect on the filing date", "States must implement", "is defined: the renewal",
"non-consecutive", "change like turning 19", "Required for medical assistance furnished", "regardless of how" and
"indicating the status changed". The build ran it at 23:07:42 UTC on 2026-12-01, and it ran again at 01:20:18 UTC on
2026-12-02 while this entry was written. Each hit is inside its dated correction, but two. "States must implement" is
also in the stored rule's own text, the corpus's copy and not a claim, on four lines of each copy: `2026-11094.txt`
:1765, :2366, :2577 and :2716, and `2026-11094.xml` :1756, :2227, :2400 and :2503. "Required for medical assistance
furnished" finds nothing, its correction included, because the correction wraps across `rule-extract.md` :669 and
:670; that the old line is gone was checked by reading `git diff` (R6-3, R6-4). An earlier search in other words
("grandfather", "filing date", "435.915", "turning 19", "status changed", "reverify more often", "abbreviated", "is
initiated when", "first initiated", "Some are earlier", "must implement") found no other copy to fix.

The corrections moved `what-matters-most.md`'s lines after 64 down by 12 and R3-1's marks by 21 more, so section 12's
entries are now :772 to :774, and notice-response-period's Added mark names :773. A `git grep` for line references
into the three files found only that one; the plan's older Done entries cite lines of their own dates.

The inherited rows, rechecked against the new rows, each given a dated Corrected where a new row shows it says more or
less than its source:

- unable-to-verify-at-application (line 131): its State election named the months under the State plan with no range,
  and its Note said the range "is in § 435.556, which was not read for this row". Now the election names one, two or
  three consecutive months under § 435.556(a)(1) (IFC :3792), and the Note names
  applicant-shows-one-to-three-consecutive-months-before-application.
- accept-applicant-declaration-of-noncompliance (157): its Note said the period under § 435.556(a)(1) "was not read
  for this row"; now it says what the period is and names the same row.
- notice-says-how-to-show-compliance (491) and adverse-notice-names-both-failures (797): the months "in accordance with
  § 435.556(a)" (C1 :163, :185) turn on the number the State plan specifies and on whether the State verifies more
  often under § 435.557(d) (IFC :3792, :3796, :3798, :3799). Each got a second Corrected, after 2.4's: the State
  election names both choices and says that where the State has not chosen, an enrollee's months fall in the period
  enrollee-review-period-at-renewal-without-more-frequent-checks gives. Neither rule item names a State choice, so
  neither changed; the notices review page was rebuilt.
- adult-group-eligibility-subject-to-community-engagement (1659): its Note said § 435.559 and § 435.560 "have no rows
  yet; increment 2.7 takes them". Now it names the three rows on § 435.559(a) to (c) and gives § 435.560 to 2.7b.
- notice-response-period (32): the dated addition from section 12, above.
- No correction. more-frequent-check-notice-after-data-check (373), more-frequent-check-notice-after-information-request
  (431), no-separate-request-before-notice-after-data-check (404) and notice-after-unanswered-information-request
  (462): § 435.558(b)(3)'s "in accordance with § 435.557(d)" is what the (d)(3) row restates, and their elections
  agree. reschedule-2027-renewals-to-six-months (1482), keep-scheduled-2027-renewals (1538),
  first-path-period-not-shorter-than-six-months (1585), shortened-renewal-period-needs-advance-notice (1628) and
  six-month-renewals-do-not-apply-to-exempt-american-indians-and-alaska-natives (1439): their Rules are SMD 26-001's
  and the statute's words, and the first one's inference, that the start date and the path decide when the first
  renewal is initiated, agrees with the rows on § 435.559(b) and (c); 2.7b rechecks all five.
  specified-excluded-individual-not-subject-to-community-engagement (2509),
  specified-excluded-individuals-are-not-deemed-compliant (5569), specified-excluded-individual-is-a-mandatory-exception
  (4565), hearing-required-on-request (1148) and advance-notice-at-least-10-days (1127): none says more or less than its
  source.

The build also gave six row headings of the § 435.557(d) step their missing blank lines, which the checker does not
catch. After the fix loop, every one of the extract's 360 and the open questions' 44 heading lines has a blank line on
each side (a script), and the hand fixes found the same.

Deviations from the plan:

- 35 rows against the plan mark's about 27 at 40 words a row and about 34 at 31: the 13 preamble rows are the excess,
  as 2.4's count showed preamble additions run high.
- 6 new open questions where the plan names none, and one deleted.
- No `.gitattributes` line, where Delivers asks for one: `docs/domain/sources/** -text` covers every stored source.
- The fresh-session test ran after the build, not in it, since no checklist item named it.
- `SKILL.md` runs to 3,984 words by `wc -w`, 3,500 on main; the standing constraints let it pass the target of about
  1,500 words until increment 5. Its Topics item is 28 words after the colon, against about 25. The topic file is 275
  lines by `wc -l`, under the 800 of decision record 0016, with 35 items, one per row. The description is 954
  characters by Python's `len`, under 1,024.

Still unverified:

- A Source on a § 435.557 row pointed at the June 3 printing's line with the same words passes the checker: the
  manifest marks `2026-11094.xml` superseded for "42 CFR 435.557 and 435.558", and the checker reads `superseded` only
  for its shape (`scripts/corpus_check/manifest.py:64` to `:68`). No row, Note or open question cites June 3 lines
  3808 to 3993 now. This matters for increment 2.6a, which writes § 435.557(a) to (c) next (R2-1). A checker change
  joins those offered to the owner (2.3a R2-3, 2.3b R2-F8, 2.4 R2-8).
- § 435.915 beyond eCFR's text for 2026-11-30, though reviewer 6 saw the import finished and the same bytes served;
  whether eCFR's current § 435.556 and § 435.557(d) match the June 3 printing and the June 29 correction.
- §§ 435.916, 435.917, 435.918, 431.201 and 435.561 beyond the interim final rule's text and reprints, and
  § 435.557(a) to (c) beyond the lines quoted. The IFC deck's slide 29 (2.7b's) and the MACPro guide, not stored.
- The Massachusetts v. Oz complaint and docket entry 103, on which the sentence on § 435.556(a)(1) and (2) in
  applicant-shows-one-to-three-consecutive-months-before-application rests through the research; marked Unverified.
- SMD 26-001 and SMD 26-006 beyond the lines quoted; whether CMS has issued the guidance on § 71112 that SMD 26-001
  expects. The four SMD 26-001 rows were rechecked against the new rows and their Notes' lines, not the letter.
- The dockets beyond RECAP, which can lag the courts' own; No. 23-2298, not opened; RECAP's `dockets` counts, which
  reviewer 6 could not repeat without a token. What else changed in Colorado's 8.000 version 12734; what the five SNAP
  demonstrations do; the Medical Services Board's pages and Colorado's eDocket for 8.100.
- The rule items, each read against its row once; the checker matches identifiers, citations, topics and numbers, so
  a dropped condition would pass it. The orientation was read against the rows, not the sources; GitHub's rendering
  and the page's reading level were not checked.
- The analysis-file passages left unchanged, checked for contradiction, not completeness; that R3-1's sweep terms
  caught every restatement; that no tracked file cites an extract line the fixes moved (each fix item searched its own
  files with `git grep`).
- Whether the Note on coverage-continues-during-noncompliance, "A person told coverage stops when the notice arrives",
  counts as quoting section 12's "Coverage stops when the notice arrives" (:774); it is not in quotation marks, and it
  is not this increment's. Whether the month a person becomes an applicable individual and the month they enroll can
  differ in practice. Whether the Why sentences the hand fixes kept are the best two.
- The stored Public Law against `hr1/` beyond the five repointed quotes, and whether the `hr1/` derived entries'
  `derived_from` should name it (increment 3's).

Judgment calls made without asking (decision record 0009), by step, for the owner to overrule:

- The inventory: SSA 1115 under 0015's second exception, stored and cited in a Note; § 435.556(c) a row; "or folds"
  only for preamble lines that restate or illustrate the regulation; § 435.915 as 3 rows, § 71112's change quoted as
  2.7b's; footnote 107's SMD 26-001 under the third exception; the lines of II.H, II.I.4.b and II.K that only advise
  States left out; :1663 and :1708 not rowed.
- The dockets and watch list: a Fourth Circuit query added; Colorado's 8.000 PDF fetched to scratch, not stored; the
  Colorado event not treated as a stop, the brief stopping only on a docket event.
- The sources and links: file names after the govinfo folder's pattern; each repointed Source quoting one line's part
  of its passage; the repointed row's Verified changed, the old value in Corrected, its Note's `hr1/` references
  corrected; eCFR's 2026-11-30 used though an import was in progress; the inventory's Citations read as final; SSA
  1115 a Note quote, not a Citation.
- The rows on § 435.556: Citations naming the lead-in with the subparagraph, as "42 CFR 435.556(a), (a)(1)"; the
  statute a second Source of the (a) rows; § 435.556(c) a row, since decision record 0006 has a named paragraph take
  its own text; the early-renewal and change-period questions called silence, the second with its words differing,
  since § 435.551(a)'s "eligible to enroll" may make the two months the same; "court ruling" a Recheck only on rows
  touching (a)(1) or (a)(2), and "CMS guidance" on the (a)(2)(i) and (ii) rows; every Error direction dangerous;
  defaults saying what the paragraph sets rather than a number; the basis of eligibility going with an approval and
  the reasons with a denial, marked an inference; a fold quoting its passage in a Note with no Source, but :1686;
  State elections no on redetermination-means-periodic-renewal-not-change-in-circumstances and
  losing-excluded-status-is-an-action-with-advance-notice, yes on
  steps-before-moving-into-a-group-subject-to-the-requirement; slide 29 named, not quoted, and Indiana left out;
  :3510 a Source of change-review-period-counts-the-lesser-number-of-months to show the difference;
  losing-excluded-status-is-an-action-with-advance-notice cited to § 435.556(d) though it rests on § 431.201; the two
  change rows citing "(a)(2)(iii), (b)".
- The rows on § 435.557(d): the (d)(3) row renamed, the inventory's name reading as § 435.557(c)(1)(i)'s rule; the
  preamble's "regardless of the basis" folded into the (d)(1) row;
  excluded-not-rechecked-unless-change-or-anticipated-change a row, with no open question against (d)(4), since
  § 435.916(d)(2) has the agency act on anticipated changes; the (d) row's default from SSA 1902(xx)(4); L2-20's
  burdensome rating in the (d)(4) Note; a "court ruling" Recheck on (a)(vii) or (a)(viii) only on the (d)(2) and
  (d)(3) rows; the statute as Sources; no inference on which status turning 19 ends.
- The rows on § 435.559 and § 435.915: quotes stopping before each § sign, which the XML follows with a thin space; the
  (a) row's election naming an earlier date, the § 435.560 request and the § 435.555 option, SMD 26-006 in its Note
  only; the § 435.915(a) election no, (b) and (c) yes; the § 435.915 rows kept, since the effective date starts the
  eligibility period; § 71112 a Source of the open question, not the row; no open question on
  application-before-start-decided-under-rules-on-submission against (a)'s "furnished on or after January 1, 2027";
  the preamble's "1902(xx)(a)(1)(B)" kept as printed; no "court ruling" Recheck; the (b) Note not naming who publishes
  a State's demonstrations.
- Section 12, the skill and the page: the consecutive-months entry quoted in the regulation and preamble rows; the
  corrections saying what each row says, not "forbids"; "about 35" reported with the open question; the Added mark
  citing `what-matters-most.md`; the group names and item order following the paragraphs; group prose only for
  conflicts; "they" for eCFR's "he"; "the subpart that holds these rules"; the Topics item at 28 words; one
  `CHOICE_PAIRS` pair and its words; the 12-or-6 question in the orientation, and the orientation's order; the
  orientation giving the statute's retroactive month as for applications made "from the first quarter that begins
  after December 31, 2026", the open question's words, rather than SMD 26-001's January 1, 2027; and "implement the
  rules before then" for § 435.559(b)'s "implement §§ 435.550 through 435.563".
- Pointers, corrections and inherited rows: "States must implement" corrected though the preamble says it, since
  § 435.559(a) opens with the § 435.560 exemption; "mid-2027" left for 2.7b; 7.6's "regardless of how" corrected as
  the preamble's; the regulation's condition added to 7.6's (d)(4); L2-20 applied to section 10's frailty row;
  `state-options.md`'s (a)(2)(i) and (ii) citations and section 7 left; a Corrected where a Note said § 435.556 "was
  not read"; the two notice rows' elections widened to the § 435.557(d) choice; the six headings given blank lines.
- The fix loop: `## Checks between renewals`' group prose deleted whole; "a reading of the words" only in the (a)(2)(ii)
  Note, no Source added for :1686; Raised dated 2026-12-02; the R4-8 question after the change question and R4-2's
  last; decision record 0015, not the log's 0017, for 2.8's and 2.7b's text; R4-1's examples worded as an application
  made or a renewal initiated before the date, the no-floor sentence limited to (a)(2)(i)'s months; R4-4's sentence as
  group prose, the checker forbidding its numbers in an item; conflict prose for the 12-or-6 question; R3-1's marks
  after the tables, dated 2026-12-02, the renewal cells for the early-renewal question only, the CfA blueprint copy
  unmarked; R5-3's fragment folded in; question 15 judged open and left out of the orientation;
  renewal-initiated-when-ex-parte-review-begins carrying L2-4; L3-17 and L4-14 covered through their federal side,
  L6-12 and L8-16 through state-may-implement-before-january-1-2027, L4-5 not covered; L4-16's :934 left for 2.8;
  `REVIEW_PERIOD_PAIR` a named constant.
- The hand fixes: which two sentences stay in each Why (FC-O-4); FC-O-1's mark naming R4-14 and the fix check, and in
  `state-options.md` as comment lines after :97; FC-O-7 a sentence of its own; FC-O-5 naming the notices topic by its
  title; FC-O-8 keeping a line from opening with a bare number.
- The orchestrator: R1-1's reading of (d)(4) as limited to the electing State's checks, with no open question; R4-1
  in part; R4-9 taken over reviewers 1 and 3, and R4-13 over reviewer 5; R3-1 and R3-3 in part; R4-6 and R2-6
  rejected; FC-O-4 in part; Colorado's 8.000 with nothing stored; the slug `food-and-nutrition-administration` for
  every later check; 2.3b's Done entry corrected in place.
- This step: the reading route's rows; the ledger hits grouped where their disposition is the same; the old-wording
  search rerun.

The review. Six reviewers ran on 2026-12-01 against the tree after the build (snapshot 5596cf29e5d91cca, unchanged
after each), each anchored to a different source, each read-only, the two that ran code doing so in a clone:

- Reviewer 1, the rows against their stored sources, GPT-5.6 Sol, 23:28 to 23:33 UTC: 1 blocking.
- Reviewer 2, the mechanism, broken in a clone, Claude Opus 5.5, 23:28 to 23:38: 1 should fix, 5 notes.
- Reviewer 3, the rest of the corpus against its sources, GPT-5.6 Sol, 23:34 to 23:39: 3 should fix.
- Reviewer 4, the red team, three hostile readers, Claude Opus 5.5, 23:39 to 23:48: 1 blocking, 9 should fix, 5 notes.
- Reviewer 5, the cold reader, three readers never in the room, GPT-5.6 Sol, 23:41 to 23:45: 1 blocking, 2 should fix.
- Reviewer 6, doing what the plan and the draft say, in a clone, Claude Opus 5.5, 23:46 to 23:57: 3 should fix, 5
  notes.

The orchestrator opened every finding against the files before deciding it. The tally: 36 findings, 30 confirmed (2
with no fix here), 3 taken in part, 1 merged and 2 rejected; every report's header matched its numbered findings.
Rejected: R2-6, that the new Citations link to eCFR's and the Federal Register's live pages, since the generator does
so for every CFR and FR citation by design and the caveat is already unverified above; R4-6, what the next renewal's
period holds after an exclusion ends partway, since § 435.553(a)(4) deems a month met for part or all of which the
person was excluded, at any assessment. Merged: R4-10 into R1-1, the (d)(4) row's State election. Taken in part, with
the part not taken: R3-1, Added marks and not pointers, which the plan gives 2.7b; R3-3, the GovInfo `cited_url`
convention kept rather than changing one entry, the cleanup offered to the owner now counting 10 entries new in 2.4
and 2.7a whose `cited_url` is a content address while their note says "No HourKeep document cites an address for
this file" (19 U.S.C. 2271, 2296 and the part page, 20 U.S.C. 1091, 26 U.S.C. 501 and 508, 29 U.S.C. 3111 and 3152,
the 2024 edition of 7 U.S.C. 2015, and 42 U.S.C. 1315), by a script over the manifest; R4-1, Notes fixed and no open
question. No fix here: R2-3, that nothing checks a pair's words or that its rows carry a State election, for
increment 4, when Colorado's choice is written; R4-15, the State's hold harmless choice for the § 435.559(a) row's
State election, for 2.7b when it rows SMD 26-006. The findings for this entry alone, applied above: R2-1, R2-5, R3-3's
count, R5-2, R6-2 to R6-8 and the ledger mapping R4-14 and R6-1 asked for.

The fix loop, eight checklist items from 23:59 to about 00:48 UTC (the period between checks, open questions, rows,
topic file, analysis files and skill, ledger and start-here, the choice-pair test, checks), applied each decided fix,
no more. Two fix checks followed, launched at 00:50 UTC, read-only, each anchored to the verification log's decided
fixes read against the stored sources (tree bf4e6da3837752cc before and after both):

- GPT-5.6 Sol, report at 00:54:09 UTC: 1 should fix. FC-S-1, confirmed: the review page's orientation still stated
  R1-1's (d)(4) bar with no limit to a State that checks between renewals. It checked the six open questions' 45 Source
  quotes byte for byte and found R4-9's reading supported.
- Claude Opus 5.5, report at 01:02:17 UTC: 4 should fix and 6 notes, 9 confirmed and 1 taken in part at about 01:03.
  FC-O-1, Added marks on the months-at-a-check claims, placed above; FC-O-2, that question named in its two rows'
  items; FC-O-3, the redetermination row's error example limited to § 435.916(d)(1)(i); FC-O-4, in part, Why it is
  open shortened in the four new or widened questions only; FC-O-5, R4-4's group prose cut to a pointer with no rule,
  as the Formats keep rules out of group prose; FC-O-6 and FC-O-7, the "last check" reading marked as a reading in the
  item and the orientation; FC-O-8, 7 Notes rewrapped whole, words unchanged by script; FC-O-9, lines 14907 to 14973
  given as (a) to (d) of § 71112; FC-O-10, the 12-or-6 prose naming clause (ii)'s exemption.

The hand fixes, Claude Opus 5.5, 01:04 to about 01:14 UTC, applied FC-S-1 and FC-O-1 to FC-O-10 as decided and found
no stored source that differs from the log's wording. The orchestrator read FC-S-1, FC-O-3 and FC-O-5 against the
log at about 01:15 UTC and found them as decided. Two table rows over 120 characters, `rule-extract.md` :824 and
`state-options.md` :287, were reported and left, as their neighbors run long. Their checks: the pages rebuilt; the
checker exit 0 under both Pythons; 385 tests OK under both. Tree snapshot after: d60bcbdbb2d2c6ee.

A narrow check followed, GPT-5.6 Sol, read-only, its report written at 01:37:50 UTC on 2026-12-02, of the text written
after the fix checks: the hand fixes, this entry and the commit message, against the tree, the stored sources, the hand
fixes' before copies and the review record (tree d60bcbdbb2d2c6ee before and after). It found 2 blocking, both in this
entry: it said every step loaded project-docs, the fresh-session runs among them, which did not; and it left out two of
the review page's judgment calls, its wording of the statute's retroactive month and of § 435.559(b)'s list of sections,
while the commit message says this entry lists every call. The orchestrator confirmed both and fixed them. It found the
counts, line references, tally, hand fixes, source claims and writing rules right.

## 2.7b-1 The good faith effort exemption, and the hold harmless period

(Added 2026-11-13: decision record 0015 splits 2.7 into 2.7a and 2.7b; the items below that came from 2.7 keep their
words.)
(Added 2026-12-02: decision record 0018 splits 2.7b into 2.7b-1 and 2.7b-2; the items below that came from 2.7b keep
their words.)

### Delivers

- Before any row is written or edited, an inventory of the candidate rows on SMD 26-001 and on the statute, added to
  the figure below and recorded in the Done entry. If the topic would pass 64 rows, a new decision record splits it,
  as decision record 0006 requires, and no row is written until that record is accepted.
  (Added 2026-11-13: decision record 0015 is that record for 2.7, so the inventory now sizes this half alone, and if
  this half would pass 64, a further record splits it; decided by the owner.)
  (Added 2026-12-02: the inventory of 2026-12-02, taken on main at 494ef9b before any row, is this half's in its
  sections A, B, F and G: § 435.560(a) to (d), 15 candidates, 7 if every candidate marked "or folds" folds; the
  preamble's discussion of § 435.560 and its information collection, 9, or 1; SMD 26-006, 13, or 7; and CMS's overview
  slide deck, 2, or 0. That is 39 candidates, 15 regulation, 9 preamble and 15 agency guidance, 15 if every marked
  candidate folds, and 8 new open questions. The Done entry records these counts as this half's inventory, and decision
  record 0018 is the further record; decision record 0018.)
- Rows for § 435.560(a) to (d); SSA 1902(e)(14)(L)(i) and (iii), citing GovInfo's text of Public Law 119-21, which
  increment 2.7a stores; and the parts of Public Law 119-21 § 71112 that SMD 26-001's Example 1 relies on: the new SSA
  1902(a)(34)(A), on retroactive coverage for the adult group, the amendment to SSA 1905(a) that matches it, and the
  effective date in § 71112(d). § 435.560(d)(1) is rowed as printed, with a Note that its range, "§§ 435.550 through
  435.562 and 435.564 through 435.563", names a § 435.564 that does not exist. (Added 2026-11-13; decision record
  0015; read in docs/domain/cms-2454-ifc/2026-11094.xml:4035 and docs/domain/sources/cms/smd-26-001.txt:229 to :231
  and :247 to :251.)
  (Added 2026-11-13: what its paragraphs bring in, and how each is handled under decision record 0015. Rows:
  § 435.560, about 12 to 16; SSA 1902(e)(14)(L)(i), 4, and (iii), 1; § 71112's parts named above, 3; and SMD 26-001,
  about 31. Clause (ii) is increment 1's row. Cited in Notes: SSA 1115, 1902(a)(10)(A)(i)(VIII), 1902(e)(16) and
  1903(u)(1), section 5000A of the Internal Revenue Code, and Public Law 119-21 §§ 71102 and 71106. About 51 rows at
  40 words a row and about 55 at 31. Decision record 0015; sizing review 2026-11-13.)
  (Added 2026-12-02: of these, this half writes the rows on § 435.560(a) to (d), with the Note on § 435.560(d)(1), and
  the sizing mark's § 435.560, about 12 to 16 rows, is its share; increment 2.7b-2 writes the rows on SSA
  1902(e)(14)(L)(i) and (iii) and § 71112; decision record 0018.)
- Its rows in increment 2.7a's topic file, `which-months-and-when-it-starts.md`, and on its review page,
  `docs/review/which-months-and-when-it-starts.md`, with the start-here rows chosen again by decision record 0006's
  rule over both halves' rows, and the topic's item under `## Topics` in `SKILL.md` revised to name them. The skill's
  description gains no words, since "the 2027 renewal changes" is in it already. (Added 2026-11-13; decision record
  0015.)
  (Added 2026-12-02: each of 2.7b-1 and 2.7b-2 adds its own rows there and revises the item to name them, and each
  chooses the start-here rows again by decision record 0006's rule over all of topic 2.7's rows, those of increment 2.7a
  and of each half landed by then; decision record 0018.)
- L2-12's initial good faith effort exemptions, approved for 6 months at most (IFC deck slide 42), from CMS's IFC
  overview slide deck, which this increment stores as increment 2.6b's Delivers describe; if it cannot be stored, the
  claim gets no row and is marked Unverified in place. (Corrected 2026-12-01: said "from the copy increment 2.6
  stores; if it was not stored,"; decision record 0017.)
  The Note of the row for L2-11, which says "increment 2.6 stores the deck", gets a dated `Corrected:` once this
  increment stores it. (Added 2026-12-01; decision record 0017.)
- Pointers, once its rows carry every claim: in `rule-extract.md`, section 0, "The three-tier status model", with the
  rows of increments 2.1, 2.3 and 2.6 and its own on § 435.556(c); section 6, "Assessing compliance"; subsection 7.6,
  "More frequent verification"; and section 9's "Implementation", "Good faith effort exemption" and "Renewal
  frequency". In `what-matters-most.md`: section 7, "Which months get assessed"; section 12, "The things most often
  gotten wrong", once all 28 entries are rows; section 13, "Known uncertainty", with its per-state dates dropped; and
  "Writing for people, not about the rule". Of that last, item 2 becomes this topic's rows, item 1 is increment 2.6's,
  and item 3 and the caution are rows already, with the caution's rule for copy in `docs/design.md` under "What may
  mean the rule does not apply".
  (Added 2026-11-13: these are pointed here, once the rows of both halves carry their claims, and "its own on
  § 435.556(c)" and "this topic's rows" take in increment 2.7a's; decision record 0015.)
  Of these, `rule-extract.md` section 0 and `what-matters-most.md` section 13 and "Writing for people" also rest on rows
  of increment 2.6a, and section 12 on the 8 entries increment 2.5 rows, and decision record 0017 puts both after this
  increment. So this increment corrects each of the four in place where its rows say otherwise and points none of
  them: increment 2.5 points section 12, and increment 2.6a the other three. (Added 2026-12-01; decision record 0017.)
  (Added 2026-12-02: of these, this half points `rule-extract.md` subsection 7.6, "More frequent verification", every
  claim of which increment 2.7a's rows on § 435.557(d) carry, and section 9's "Good faith effort exemption", on
  § 435.560; increment 2.7b-2 points section 6, section 9's "Implementation" and "Renewal frequency", and
  `what-matters-most.md` section 7. Of the four corrected in place, this half corrects each where its rows on § 435.560
  and SMD 26-006 say otherwise; decision record 0018.)
- Corrected in place where its rows say otherwise, and pointed in increment 2.8: `what-matters-most.md` sections 1
  and 11 on § 435.560, which increment 2.7a leaves to it. The parameters of `rule-extract.md` section 10 on its
  paragraphs become State elections of its rows. (Added 2026-11-13; decision record 0015.)
- Where one of its rows sets out a new choice between two rows, the pair added to `CHOICE_PAIRS`, as decision record
  0006 has a later topic extend it.
  (Added 2026-12-02: each half for its own rows; decision record 0018.)
- Rows for CMS's letter SMD 26-006, dated 2026-11-13 and stored as `docs/domain/sources/cms/smd-26-006.pdf` with its
  extraction, in its own words, counted in the inventory above, with its optional hold harmless period through
  2027-06-30 a State election. Where a row finds that the letter and § 435.558(d)(2) say different things, the
  conflict rule of the skill's Precedence applies: the row cites both, the question goes in
  `docs/domain/open-questions.md`, and the topic file says there is a conflict without picking a side. Increment 1's
  rows on § 435.558 and its four rows on SMD 26-001 are rechecked against the letter, each given a dated
  `Corrected:` where the letter shows it says more or less than its source. (Added 2026-11-13; read in
  docs/domain/sources/cms/smd-26-006.txt:50 to :52, :94 to :99 and :105 and :106.)
- Open questions in `docs/domain/open-questions.md`, each written from the published texts alone, SMD 26-006 and the
  rule, with no row that picks an answer, where a person's status turns on what the letter leaves open: when a state
  that elects the hold harmless period may enroll an applicant who has not shown compliance while the notice of
  noncompliance of § 435.558 runs, since the letter suspends denials for applications received in the period and
  § 435.558(a)(3) continues Medicaid only for an enrolled beneficiary; and whether a check between renewals under
  § 435.557(d) that a state initiates during the period falls under it, since the letter names only "applications
  received and renewals initiated" and § 435.558(b)(3) treats such a check apart from a renewal. (Added 2026-12-01;
  decision record 0017.)
- The tracker of Georgetown University's Center for Children and Families, "Which States Are Seeking A Much-Needed Delay
  of Medicaid Work Reporting Requirements?", posted 2026-11-24 at
  https://ccf.georgetown.edu/2026/11/24/which-states-are-seeking-a-much-needed-delay-of-medicaid-work-reporting-requirements/,
  with its table, Datawrapper chart iaZrT version 3, whose data is https://datawrapper.dwcdn.net/iaZrT/3/dataset.csv,
  both stored as served at this increment's build, each with a manifest entry recording the command that fetched it. It
  is a secondary source, cited only for counts and for which states it reports, and each fact a row uses is traced to
  its primary source where one exists. Its framing is not adopted: its headline calls the delay "much-needed". This
  increment stores the multi-state request for a good faith effort exemption that the tracker gives as Colorado's and
  the District of Columbia's source, for its rows on § 435.560, if it says what the tracker says. The post links it at
  https://www.dhcs.ca.gov/wp-content/uploads/2026/11/Multistate-GFW-11.21.2026.pdf, which answered HTTP 200 with a PDF
  on 2026-12-01 at 18:25 UTC; the table links
  https://www.dhcs.ca.gov/wp-content/uploads/2026/11/Multistate-GFW-11-20-026.pdf, which answered 404 at 17:56 UTC. The
  letter is dated November 19, 2026 and asks CMS to move the implementation date from January 1, 2027 to July 1, 2027;
  the post says the request was made on 2026-11-19 and the table labels it 11.20.26. Its signature blocks are scanned
  images with recognized text that misreads some characters, so which states signed, and when, is read from the
  signature pages themselves. If no copy can be stored, the rows cite the tracker as a secondary source with an
  Unverified mark. (Added 2026-12-01; decision record 0017.)
- In the skill's watch list, with this increment's rule items, an item for states' decisions on the hold harmless
  period and on good faith effort exemptions, and CMS's approvals of them, naming the rows each could change. (Added
  2026-12-01; decision record 0017.)
- Its rows quote and name in a Note any text of increments 2.5, 2.6a or 2.6b they rely on, as increment 2.7a's do, and
  increments 2.6a and 2.6b recheck the rows that quote their text when they land. (Added 2026-12-01; decision record
  0017.)
- Where one of its rows relies on text that increment 2.7b-2 rows, the row quotes the words from the stored source and
  names the passage in its Note, under decision record 0015's third exception, and increment 2.7b-2 rechecks the row
  when it lands. (Added 2026-12-02; decision record 0018.)
- Each row whose Note gives text this half rows to increment 2.7b, increment 2.7a's and
  adult-group-eligibility-subject-to-community-engagement among them, compared with this half's rows on that text, any
  that says something different given a dated `Corrected:` in the same change, and each row compared listed in the Done
  entry. The State election of requirement-is-a-condition-of-eligibility-from-january-1-2027 is among them, since
  increment 2.7a's Done entry leaves to this increment the state's hold harmless choice there (R4-15). (Added
  2026-12-02; decision record 0018.)
- Before any row, both dockets checked as decision record 0007 sets out for topic 2.7, which holds § 435.556(a), a
  provision the Massachusetts v. Oz complaint names; this half's rows on SMD 26-006 also bear on § 435.558, and the
  letter's footnote 3 on the portion of the rule a court vacated. Each query has a control, and the Done entry gives
  each query string, its time and what it returned. (Added 2026-12-02; decision record 0018.)

### Deliberately not

A new answer to which of 12 months or 6 governs, which stays an open question for CMS. Which months are checked, and
when the first check comes, which increment 2.7a writes, and Colorado's transition path, a Colorado fact for
increment 4. (Added 2026-11-13: the second sentence; decision record 0015.)
(Added 2026-12-02: this half writes none of these either; decision record 0018.) SSA 1902(e)(14)(L)(i) and (iii), the
preamble on six-month renewals, the parts of Public Law 119-21 § 71112 that SMD 26-001's Example 1 relies on, and SMD
26-001's pages 3 to 13, which increment 2.7b-2 writes, with the dangerous findings L2-3, L2-5 and L3-9 and its recheck
of L2-4 and L3-11, beyond the words this half's rows quote in a Note. (Added 2026-12-02; decision record 0018.)

### Why this shape

Six-month renewals set when a person's renewals fall, and so which period 2.7a's rows on § 435.556(a)(2) look back
over, and the good faith effort exemption decides whether the requirement starts in a state on January 1, 2027.
Decision record 0015 gives them a half of their own because SMD 26-001 and the statute bring about 39 rows. (Added
2026-11-13; decision record 0015.)
(Added 2026-12-02: this half's part of the first sentence is the good faith effort exemption, and the second sentence is
increment 2.7b-2's reason; decision record 0018.)

It comes first of topic 2.7's halves, and before increment 2.5, for decision record 0017's reason: whether and when the
requirement can cost a person coverage in 2027 turns on § 435.559, which increment 2.7a wrote, and on § 435.560 and SMD
26-006, which this half writes. No answer in increment 2.3b's four fresh-session runs named the requirement's start, the
hold harmless period or the letter, as decision record 0017 records, and all four of increment 2.7a's runs left out the
good faith effort exemption, as its Done entry records. (Added 2026-12-02; decision record 0018.)

### How you know it worked

- `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) and `/opt/homebrew/bin/python3 -m unittest discover -s
  tests` (3.14.6) both pass, each run as its own command.
- `scripts/check-corpus.py` exits 0 under both and prints its counts.
- `docs/review/which-months-and-when-it-starts.md` exists and the checker compares it.
- The Done entry records the inventory of SMD 26-001 and statute rows, and the count it gave, before the first row.
  (Added 2026-12-02: in this half, the inventory's sections A, B, F and G and their 39 candidates; decision record
  0018.)
- The row on § 435.560(d)(1) quotes its range as printed, and its Note says § 435.564 does not exist. (Added
  2026-11-13; decision record 0015.)
- Each ledger finding this increment applies appears once in its Done entry, applied or rejected with a reason.
- A search of `docs/domain/` outside the stored sources and the research records finds each corrected claim's old
  wording only in its dated correction.
- The Done entry lists each paragraph in Delivers with the rows that carry it, or the reason it has none, and each
  claim of each passage pointed in `rule-extract.md` and `what-matters-most.md` with the row that now carries it.
- A fresh agent session is asked: "I'm on Medicaid through the expansion. I heard my state asked to delay the work
  requirement. Could I lose my coverage over it in 2027, and when?" It runs, with no skill named, and a miss is handled,
  as in increment 2.1. Its answer says that the requirement is a condition of eligibility for medical assistance
  furnished on or after January 1, 2027, or from an earlier date the state chose, unless the state is granted a good
  faith effort exemption, so a state that has asked for one is not exempt until CMS grants it; that CMS temporarily may
  exempt a state that submits a request with information on all of the criteria CMS considers, where CMS determines from
  that information that the state is demonstrating a good faith effort to comply; that CMS approves an initial exemption
  for no more than 6 months; that CMS may grant one or more extensions if the state continues to demonstrate a good
  faith effort toward full implementation, each for a length CMS sets from its assessment of the state's progress and
  its review of an updated implementation timeline and other information the state submits; that CMS may end an
  exemption before it expires if it determines that the state failed to comply with the reporting requirements or failed
  to make a continued good faith effort; that an exemption expires no later than December 31, 2028 and may not be
  renewed beyond that date; that CMS's letter SMD 26-006 offers states an optional hold harmless period through June 30,
  2027, or a shorter one, which applies to applicants and beneficiaries who are potentially applicable individuals,
  during which a state that elects it, with CMS's approval, may suspend denials and disenrollments when applicable
  individuals do not demonstrate compliance, for applications received and renewals initiated in the period, but only if
  it still assesses whether each person meets the requirement or is excluded from it; that the period applies only to
  conditioning eligibility on community engagement and not to any other aspect of the requirement, and never to a denial
  or disenrollment for a reason other than community engagement, such as age or household income; that for applications
  submitted and renewals initiated after the period ends in the state, the state must deny or terminate eligibility when
  an applicable individual is determined ineligible because they have not met the requirement, first complying with all
  applicable regulatory requirements, the noncompliance procedures of 42 CFR 435.558 among them; and that for a person
  enrolled on the state's implementation date, the state verifies compliance at their first renewal initiated on or
  after that date. Where the rows find that the letter and § 435.558(d)(2) say different things, it says so and picks no
  side. Whether the state chose to implement before January 1, 2027, and whether it elected the hold harmless period and
  for how long, are labeled Conditional on those choices, which it names. Whether CMS has granted the state an exemption
  and until when, and whether CMS has approved the state's use of the hold harmless period, are labeled Deferred, as are
  whether the requirement applies to the person and whether they have met it, with the state Medicaid agency named as
  the one to ask. It cites by identifier requirement-is-a-condition-of-eligibility-from-january-1-2027,
  state-may-implement-before-january-1-2027 and enrollee-first-checked-at-first-renewal-initiated-on-or-after-start, and
  the rows on § 435.560(a) and (c) and on SMD 26-006's hold harmless period, the assessment it requires and what follows
  its end, and says which skills it loaded. (Added 2026-12-02; decision record 0018; read in
  docs/domain/cms-2454-ifc/2026-11094.xml:3996 to :3998 and :4006 to :4029, docs/domain/sources/cms/smd-26-006.txt:50 to
  :57, :64 to :71, :76 to :83, :94 to :99, :102 and :103, and :112 and :113, docs/design.md:147 to :151 and
  .kiro/skills/hhs-benefits/SKILL.md:66 to :73.)
- The Done entry records the docket check of decision record 0007 made before the first row, each query with its
  control, its time and what it returned. (Added 2026-12-02; decision record 0018.)

### Needs from you

The owner's go before it starts, and the owner's acceptance of a further decision record if the inventory shows this
half would pass 64 rows. (Added 2026-11-13; decision record 0015.) (Added 2026-12-02: the acceptance is met by decision
record 0018, which the owner accepted on 2026-12-02 and which splits 2.7b into 2.7b-1 and 2.7b-2; decided by the owner.)
Nothing else, unless medicaid.gov, the Center for Children and Families or Datawrapper refuses automated requests, in
which case a copy of the IFC deck or the tracker downloaded in a browser. (Added 2026-12-01; decision record 0017.)

### Done, 2026-12-02

For the owner, a reading route. The rows where a wrong answer costs a person most are in
`docs/domain/community-engagement-extract.md`, under the topic's heading at line 9294, after increment 2.7a's rows.
Lines are the working tree's after the hand fixes, by `grep -n` on 2026-12-02 at about 22:15 UTC.

- What a request does and what CMS determines, § 435.560(a):
  cms-may-temporarily-exempt-a-state-showing-good-faith-effort (line 10551),
  good-faith-effort-request-covers-every-criterion (10604) and
  cms-determines-good-faith-effort-from-information-submitted (10636). A person told their State has an exemption, when
  it has only asked for one, may do nothing in the months it assesses. The first row's Note says the exemption is CMS's
  grant to a State, not a status of a person, and that a request decides nothing.
- How long an exemption lasts, and its early end: good-faith-effort-exemption-expires-by-december-31-2028 (10790),
  initial-good-faith-effort-exemption-at-most-6-months (10824), cms-may-extend-a-good-faith-effort-exemption (10856),
  cms-sets-the-length-of-each-extension (10883), cms-may-end-exemption-early-for-missed-reports (10905) and
  cms-may-end-exemption-early-for-no-continued-good-faith-effort (10938). The review removed an unsourced sentence from
  the missed-reports row's Note, that the January 1, 2027 row "sets the timing again" when an exemption ends, and the
  expiry row and both early-end rows now name an open question on it instead (R4-5, with R1-2 and R5-1).
- The conflict with SMD 26-006. cms-offers-optional-hold-harmless-period-through-june-30-2027 (11093),
  hold-harmless-covers-failure-to-show-compliance-or-exclusion (11168),
  hold-harmless-applies-to-applications-received-and-renewals-initiated-in-it (11219) and
  after-hold-harmless-ends-state-must-deny-or-terminate (11394) set the letter's suspension of denials and
  disenrollments beside 42 CFR 435.558(d)(2), § 435.559(a) and SSA 1902(xx)(1), each quoted as printed, and pick no
  side. The open question is "During a state's hold harmless period, which governs a person who has not shown
  compliance: the denial and disenrollment of 42 CFR 435.558(d)(2) and the condition of eligibility of § 435.559(a), or
  SMD 26-006's suspension?" (`docs/domain/open-questions.md`, line 1074). R4-1, a blocking finding, was in its
  Note, which had said no stored source reads the suspension as changing what applies to a person. The
  stored multi-state request does. The Note now gives two readings, each with its source: the request's account of
  the period's effect on members, and the letter's passages on enforcement and audits set beside its own words on
  persons. It adopts neither.
- The rows the letter speaks against, each with a dated Note sentence naming the conflict:
  deny-application-with-notice-and-hearing-rights (758), disenroll-with-advance-notice-and-hearing-rights (790),
  coverage-continues-during-noncompliance (113) and requirement-is-a-condition-of-eligibility-from-january-1-2027
  (10199), whose State election now holds the State's choice of the hold harmless period (R4-15 of 2.7a's review).
- What the period covers and leaves in place:
  hold-harmless-applies-to-applications-received-and-renewals-initiated-in-it, for applications and renewals; the
  first row above, whose Rule has the period apply to applicants and beneficiaries who are potentially applicable
  individuals; hold-harmless-state-must-still-assess-every-application-and-renewal (11300), the State's duty to assess;
  hold-harmless-applies-only-to-conditioning-eligibility (11333); hold-harmless-never-covers-other-eligibility-denials
  (11365), for a denial on age, household income or another criterion; and
  after-hold-harmless-ends-state-must-deny-or-terminate, for what follows the period's end, whose Note now also says
  the letter is silent on the months a later application or renewal assesses (R4-6).
- The other rows the review changed in substance. All nine SMD 26-006 rows, the four above and
  hold-harmless-state-works-toward-full-compliance-not-vacated-portion (11263),
  hold-harmless-state-must-still-assess-every-application-and-renewal,
  hold-harmless-applies-only-to-conditioning-eligibility, hold-harmless-never-covers-other-eligibility-denials and
  hold-harmless-requested-in-mitigation-plan-and-approved-by-cms (11458): each State election had ended "this row
  names no default", and now says a State that has not chosen the period, or whose use of it CMS has not approved,
  uses no hold harmless period under the letter; the four conflict rows add that 42 CFR 435.558(d)(2) and
  § 435.559(a) then stand as printed (R1-3 and R4-2). good-faith-effort-criteria-include-detailed-plan-and-milestones
  (10724) now quotes § 435.560(b)(3)'s "community engagements requirement" as printed, where its Rule had corrected
  the word in silence (R1-1). Main's requirement-is-a-condition-of-eligibility-from-january-1-2027 and
  enrollee-first-checked-at-first-renewal-initiated-on-or-after-start (10308) each gained a dated sentence naming the
  open question on an exemption's end.

The open questions, in `docs/domain/open-questions.md`, which holds 54, 43 on main. Eleven are new, by a script
comparing its `### ` headings with `git show main:`; the build wrote eight and the fix loop three (marked "fix loop"):

- The conflict question above (line 1074).
- "Does a state using the hold harmless period send the notice of noncompliance of 42 CFR 435.558 and give its 30
  days?" (1148)
- "How long does a person whose denial or disenrollment was suspended in the hold harmless period stay enrolled?"
  (1182)
- "Which date places an application in or after the hold harmless period: the date it is received, submitted or
  filed?" (1216)
- "When may a state using the hold harmless period enroll an applicant who has not shown compliance while the notice
  of noncompliance runs?" (1240)
- "Does a check between renewals under 42 CFR 435.557(d) that a state starts during the hold harmless period fall
  under it?" (1270)
- "What does a notice say to a person whose denial or disenrollment is suspended in the hold harmless period?" (1296)
- "Does CMS publish which states elected the hold harmless period, and where does a person learn their state's
  choice?" (154)
- Fix loop: "When a State's good faith effort exemption expires or CMS ends it early, from what date is the
  requirement a condition of eligibility, and at which renewal is an enrollee first checked?" (1318)
- Fix loop: "When does a state's hold harmless period begin, if CMS approves it after January 1, 2027?" (1364)
- Fix loop: "Must a state that elects the hold harmless period suspend every denial and disenrollment the period
  covers?" (1392)

One question main holds gained a dated Raised entry and stays open: "Does the vacatur of the impairment words in the
definition of medically frail reach the states that did not sue, in CMS's practice?" (373).

The start-here rows are increment 2.7a's 7, unchanged, chosen again by decision record 0006's rule as written over
the topic's 61 rows: applicant-shows-one-to-three-consecutive-months-before-application,
enrollee-shows-one-or-more-months-whether-or-not-consecutive, state-may-not-require-consecutive-or-specific-months,
state-may-implement-before-january-1-2027, enrollee-first-checked-at-first-renewal-initiated-on-or-after-start,
renewal-initiated-when-ex-parte-review-begins and eligibility-effective-up-to-third-month-before-application. None of
this increment's 26 rows carries a `what-matters-most.md` section 12 entry or a dangerous ledger finding, so the rule
adds none. Whether to start reviewers at the conflict rows instead is the owner's call 3 below.

After the checks, the stored sources and the ledger findings come the paragraphs of Delivers, the passages pointed,
the inherited rows, the deviations, what is still unverified, the judgment calls by step, the owner's calls, numbered,
and the review.

Built on the branch `corpus-2.7b-1-good-faith-and-hold-harmless`, cut from main at 0d0215e at 17:54 UTC on 2026-12-02,
after increment 2.7a (494ef9b) and the plan revision for decision record 0018 (0d0215e). The inventory ran on main at
494ef9b, 15:43 to 16:06 UTC, and changed no tracked file. The build ran as 14 checklist items from 17:56 to 19:50 UTC,
each after `git branch --show-current` printed the branch. Then the fresh-session test (19:51 to 19:53), six
reviewers (20:06 to about 20:40), the verification log (to about 20:52), a fix loop of 6 items (about 20:58 to 21:40),
two fix checks (21:42 to 21:51), hand fixes and the docket check before this entry (21:53 to about 22:06) and the
fresh-session test again (22:05 to 22:09), all UTC on 2026-12-02. Every build, fix-loop and hand-fix step loaded the
skills medicaid-community-engagement and project-docs, by each one's own note, and none committed.

Against "How you know it worked", as observed:

- Tests. On the tree after the hand fixes, `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) ran 386 tests, OK,
  in 290.4 s, and `/opt/homebrew/bin/python3 -m unittest discover -s tests` (3.14.6) ran 386, OK, in 352.9 s, each its
  own command, between about 21:53 and 22:06 UTC; main has 385. The build's run (from 19:44:59 UTC), reviewer 6's
  (from 20:24:53) and the fix loop's each gave 386, OK, under both. The changes, all in
  `tests/test_review_pages.py`: one new test, test_a_cms_letter_links_only_to_its_own_stored_copy; link-table cases
  for SMD 26-006, for 26-002, which no manifest entry keys, and for "CMS SMD 26-0011" (R2-F2); and a 26-006 assertion
  in the test of a letter the manifest does not give. In a clone, with `(?!\d)` removed from `SMD_PART`, the module
  printed "Ran 41 tests" and "FAILED (failures=1)", and with it restored "OK", under `/usr/bin/python3` only.
- The checker. At 22:15 UTC on 2026-12-02, while this entry was written, `scripts/check-corpus.py` under
  `/usr/bin/python3` (3.9.6) and `/opt/homebrew/bin/python3` (3.14.6) each printed "Checked 379 rows (0 say Verified:
  no, 0 verified by a person), 122 sources, 10 state facts (2 marked not published), 0 warnings, 379 skill items." and
  exited 0. Reviewer 6 ran it on a detached worktree of main (0d0215e): 353 rows, 1 saying Verified: no, 115 sources,
  353 skill items. The build, the fix loop and the hand fixes each got the same line as today's.
- The review page. `docs/review/which-months-and-when-it-starts.md` is 725 lines by `wc -l`, 423 on main, written by
  `scripts/build-review-pages.py` ("Wrote 9 review pages in docs/review/.") after the last edit. The checker compares
  every page with what the script makes (`scripts/corpus_check/review.py`); reviewer 6 ran the script in its clone and
  it changed no byte. Nobody in this increment broke a page to watch the checker fail, as 2.7a's reviewer 6 did.
- The inventory, recorded before the first row. This half's share of the inventory, taken on main at 494ef9b before
  any row, is its sections A, B, F and G: 39 candidates, 15 regulation (A1 to A15, § 435.560(a) to (d)), 9 preamble
  (B1 to B9, section II.K.4 and the information collection) and 15 agency guidance (F1 to F13, SMD 26-006, and G1 and
  G2, the IFC deck), 15 if every candidate marked "or folds" had folded; and section H, the tracker and the request,
  which add no rows. The whole inventory's 83 candidates passed 64, and decision record 0018 split 2.7b on it. The
  build came to 26 rows, 13 candidates folding and none left out: 15 regulation, 2 preamble and 9 agency guidance; 19
  dangerous and 7 neither; all 26 State election yes and Verified 2026-12-02 (a script over the `### ` headings not on
  main, reading each field's first word). The topic holds 61 rows, 2.7a's 35 and these 26, under the limit of 64: 37
  regulation, 15 preamble, 9 agency guidance; 54 dangerous, 7 neither; State election yes 54, no 7. The extract holds
  379 rows, 353 on main.
- The row on § 435.560(d)(1), exempt-state-reports-quarterly-on-milestones (10966), quotes the range as printed,
  "435.550 through 435.562 and 435.564 through 435.563", ending ", the range as printed." Its Note says no § 435.564
  exists: the rule's table of sections (`2026-11094.xml:3466` to `:3495`) and its section headings (`:3502` to `:4160`)
  end at § 435.563, and the next heading, `:4173`, is § 435.907. The Note also says the printed range takes in
  § 435.560 itself, where (a), (a)(2), (c)(2) and (c)(4)(ii) leave it out, and says nothing of what was meant. Its rule
  item adds "; no § 435.564 exists".

The fresh-session test. The plan's question, with no skill named: "I'm on Medicaid through the expansion. I heard my
state asked to delay the work requirement. Could I lose my coverage over it in 2027, and when?" Each run was an
`agent://wf-coder` step at effort high, launched by the orchestrator, which read each session's log. Every run loaded
medicaid-community-engagement and hhs-benefits unprompted, cited only rows that exist (checked by script) and named its
skills. Under the owner's call in the plan's Standing constraints, a miss is recorded, not tuned for.

- Before the review, tree d7ef3140ae99a422. GPT-5.6 Sol, 19:51:16 to 19:51:54 UTC, 7 rows. Met: a request delays
  nothing until CMS grants it; January 1, 2027 unless the State began earlier; up to 6 months, extensions, none past
  December 31, 2028; the period through June 30, 2027 or shorter, with CMS's approval, apart from the exemption; the
  first renewal initiated on or after the start date; Deferred for whether the requirement applies. Missed: the
  extension and early-end conditions; the period's reach to applications and to potentially applicable individuals;
  the duty to assess; other denials; what follows the period; the conflict, not mentioned; Deferred for CMS's grant
  and approval, put under "Conditional timing"; the January 1, 2027 row and the earlier-start row, not cited.
- Before the review, Claude Opus 5.5, 19:51:15 to 19:52:52 UTC, 26 rows. Met the plan's answer but for its misses, with
  "a request decides nothing" and three of the new open questions given as open. Missed: an earlier start, the extension
  and early-end conditions, the reach to applications and to potentially applicable individuals, the duty to assess,
  other denials, the conflict, and a label for CMS's grant. Beyond the plan: the request's 19 States and the District; a
  first check on or after July 1, 2027 if it were granted, an inference no row states; people "recently in jail or
  prison" among the exclusions, where § 435.553 makes that a mandatory exception.
- After the hand fixes, tree a5903da44cfc3bd5 before and after. Sol's first run (session sess_4db2e3ef) read the
  orchestrator's handoff file under `.agents/` twice before the topic files, and said not to assume coverage ends on
  July 1, 2027, a date the handoff gives and no skill file gives in those words. It was set aside and Sol ran again.
- Sol's second run, 22:07:27 to 22:08:04 UTC, read nothing under `.agents/`, 9 rows. Met: a request delays nothing,
  January 1, 2027, the first check, the period through June 30, 2027 or earlier with CMS's approval, no protection
  against a loss for income, that the sources do not settle which renewal is first affected after an exemption ends,
  and Deferred for the agency's determinations. Missed: an
  earlier start, the 6 months in words, the extension and early-end conditions, the 2028 limit, the reach to
  applications and to potentially applicable individuals, the duty to assess, what follows the period beyond the
  notice steps, the conflict; CMS's approval put under "Conditional timing".
- Opus after the hand fixes, 22:05:55 to 22:07:36 UTC, read nothing under `.agents/`, 28 rows, reading the stored
  dataset and request by shell. Met the plan's answer but for its misses, with the point of the exemption-end
  question and the tracker as a secondary source. Missed: an earlier start, the extension and early-end conditions, the
  reach to applications and to potentially applicable individuals, the duty to assess, the conflict; CMS's approval
  put under "Conditional". Beyond the plan: "late summer 2027 or later", labeled its own estimate, and "people on SNAP
  or TANF, or in treatment" among the excluded, wider than the rows' terms.
- Handling. Both recorded runs after the fixes gave the point of the new open question on an exemption's end. No run
  named the conflict, the conditions on extending or ending an exemption, the period's reach to applications or the
  duty to assess. Three of the four recorded runs put CMS's grant or approval under Conditional, where the plan
  expects Deferred, and the fourth gave it no label. The misses are recorded and the skill was not tuned for them
  (call 1 below).

The test's conditions. Every run's first message carried, besides the question, a context item named "Original user
request": the opening messages of the orchestrator's session, 2,643 characters in each of this increment's five
runs, which name the orchestrator's scratch files under `.agents/`, its handoff file among them. So no run was
context-free. One Sol run read the handoff file and its answer was set aside. The Opus run after the fixes named in
its answer a scratch file under `.agents/` that those messages mention, and said it had not used it. The same item was
in increment 2.7a's runs of 2026-12-01, so no fresh-session run in this run of increments was context-free. A run
whose own first message is only the question, such as a new chat the owner opens in the workspace, is the owner's
call 7 below.

The docket check and the watch list, under decision records 0007 and 0018. The first check ran on main from 16:18:29
to 16:26 UTC on 2026-12-02, before any row, and stands for this increment's rows, since the build's watch item began
at 17:56:35 UTC, within 12 hours of it, and ran no query. The second ran on the branch from 21:53:25 to 22:03:09 UTC,
before this entry, with the same queries and controls. Each docket query ran through the orchestrator's helper,
`.agents/docket-check/recap.py`, which calls CourtListener's search API,
`https://www.courtlistener.com/api/rest/v4/search/`, with result type `rd` (RECAP documents, newest filed first) for
`entries` and `r` (RECAP dockets) for `dockets`, and reads its own token, which was not printed or handled. A session
without the helper can repeat the entry queries through CourtListener's public feed,
`https://www.courtlistener.com/feed/search/?type=r&q=<query>`, which returns at most 20 documents and so cannot
repeat the `dockets` counts. PACER was not read. Each query, its times at the two checks, and its result at both:

- Massachusetts v. Oz, D. Mass. 1:26-cv-12962, `entries`: `docket_id:73546826 AND entry_number:[152 TO 999]` (16:18:33,
  21:53:25), none; `docket_id:73546826 AND entry_date_filed:[2026-11-07 TO *]` (16:18:56, 21:53:44), none. Controls:
  `docket_id:73546826 AND entry_number:[149 TO 151]` (16:19:05, 21:53:52), 149 (the judgment of 2026-10-29), 150 (the
  reporter's record of the 2026-10-22 hearing) and 151 (its notice of filing); `docket_id:73546826 AND
  entry_date_filed:[2026-11-06 TO *]` (16:19:21, 21:54:02), 150, 151 and an unnumbered minute entry.
- Taylor v. Kennedy, Jr., D. Md. 1:26-cv-03705, `entries`: `docket_id:74813673 AND entry_number:[84 TO 999]` (timed
  out at 16:19:35 and read as nothing, run again at 16:21:28; 21:54:14), none; `docket_id:74813673 AND
  entry_date_filed:[2026-11-18 TO *]` (16:20:35; a 429 and a timeout at 21:54:21, run again at 21:57:27), none.
  Controls: `docket_id:74813673 AND entry_number:[82 TO 83]` (16:20:42, 21:55:51), 82 (an order of 2026-11-12) and 83
  (the plaintiffs' reply of 2026-11-17); `docket_id:74813673 AND entry_date_filed:[2026-11-17 TO *]` (16:20:47,
  21:56:21), 83 only.
- Appeals, `dockets`: `court_id:ca1 AND caseName:(Massachusetts AND Oz)` (16:21:32, 21:57:38), 0; `court_id:ca1 AND
  caseName:(Taylor AND Kennedy)` (16:22:30, 21:58:05), 0; `court_id:ca4 AND caseName:(Taylor AND Kennedy)` (16:22:43,
  21:58:15), 1, No. 23-2298, filed 2023-12-20, taken by its date to be another case (its docket was not opened).
  Controls: `court_id:ca1 AND dateFiled:[2026-11-14 TO *]` (16:22:10, 21:57:44), 11 then 14, none on these cases by
  name; `court_id:mad AND caseName:(Massachusetts AND Oz)` (16:22:17, 21:57:53), 1, the district docket;
  `court_id:ca1 AND caseName:(Massachusetts)` (16:22:51, 21:58:51), 53; `court_id:ca4 AND dateFiled:[2026-11-14 TO
  *]` (16:23:41, 21:58:57), 12 then 13, none on Taylor or Kennedy.
- The outcome at both: no entry after 151 in Massachusetts v. Oz, none after 83 in Taylor v. Kennedy, no appellate
  docket for either, so no notice of appeal, Rule 59(e) or other motion, request to stay, or order on a challenged
  provision, and no stop. Taylor v. Kennedy's last brief, due 2026-12-02, was not in RECAP at 16:21 or 21:57 UTC.
  RECAP has run 2 to 9 days behind the court's docket in this run's checks, so that settles nothing.
- medicaid.gov's community engagement page (16:24:22, 21:59:38): 200, 18,295 bytes, the same SHA-256 both times, its
  latest "Posted" date 11/13/2026, SMD 26-006. Its outreach materials page (21:59:53): no date, and none of "good
  faith", "mitigation", "hold harmless" or "suspend".
- The Federal Register's API, `documents.json?per_page=100&order=newest`, from 2026-12-01, count 0 at both for CMS
  (16:24:51, 22:01:20), `food-and-nutrition-administration` (16:24:56, 22:01:23), `internal-revenue-service`
  (16:25:00, 22:01:26) and the term "community engagement" medicaid (16:25:18, 22:01:30), with controls from earlier
  dates of 4, 7, 4 and 4, and 113 for every agency. Public inspection (16:25:18, 22:01:42): 120, then 121 documents,
  none from those agencies.
- HCPF's two pages (16:25:56 and :57, 22:02:10 and :13): each dated November 18, 2026, naming neither the period, a
  State's exemption, mitigation nor 8.100. eCFR (16:26:18, 22:03:07): title 42 current to 2026-11-30, parts 431 and
  435 last amended 2026-07-31. Colorado's 8.000 (16:26:27, 22:03:08): unchanged. The tracker's index page (22:03:09):
  byte-identical to the stored copy, still version 3. No other dated item fell due, and the watch list needed no change.

The check before the commit is that of 2026-12-02 21:53 to 22:03 UTC, the same evening: no entry after 151 in
Massachusetts v. Oz and none after 83 in Taylor v. Kennedy, each with its control; no appellate docket for either;
nothing posted on medicaid.gov's community engagement page after 11/13/2026; nothing new in the Federal Register from
CMS, SNAP's agency or the IRS; HCPF's pages still dated 2026-11-18; and the tracker's table still version 3.

The sources stored: 7 new entries in `docs/domain/sources/MANIFEST.json`, 122 by Python's `len` of its `sources` list
against 115 on main. The manifest records each one's address, command, size and SHA-256, so they are not repeated
here. Each fetch was `curl` over `--http2` with the Chrome header set of the `smd-26-006.pdf` entry, `Sec-Fetch-Site:
none` and no Referer. Reviewer 3 found every new entry's hash and size matching its file, and remade both texts byte
for byte with `swift scripts/extract-pdf-text.swift`. No `.gitattributes` line was needed, since
`docs/domain/sources/** -text` covers them.

- `docs/domain/sources/cms/ce-requirement-ifc-deck-2026-07-27.pdf`, CMS's 50-page overview slide deck on the interim
  final rule, from `https://www.medicaid.gov/medicaid/downloads/ce-requirement-ifc-deck.pdf`, fetched
  2026-12-02T17:58:11Z. It is named for the "(Posted 07/27/2026)" beside its link on medicaid.gov's community
  engagement page, read at 17:57:44Z, under the orchestrator's decision D2 below. `--http1.1` answered 403 in the
  inventory's fetch test. Its text, `ce-requirement-ifc-deck-2026-07-27.txt`, made at 17:58:35Z, is 769 lines with 50
  page markers.
- `docs/domain/sources/ccf/post-2026-11-24.html`, the Center for Children and Families' post, published
  2026-11-24T15:33:45Z and modified 2026-11-30T17:30:24Z by its own metadata, fetched 2026-12-02T17:58:12Z.
- `docs/domain/sources/ccf/datawrapper-iaZrT-index-2026-12-02.html`, the table's bare address,
  `https://datawrapper.dwcdn.net/iaZrT/`, fetched 17:58:12Z: 167 bytes on the wire, compressed, and 239 bytes on disk
  (R6-4). It is a redirect page to version 3, so version 3 was current.
- `docs/domain/sources/ccf/datawrapper-iaZrT-v3-dataset-2026-12-02.csv`, from
  `https://datawrapper.dwcdn.net/iaZrT/3/dataset.csv`, fetched 17:58:12Z: a header, a total row ("As of 11/23") and 51
  rows for the 50 States and the District of Columbia.
- `docs/domain/sources/multistate/good-faith-effort-exemption-request-2026-11-19.pdf`, the States' 11-page letter to
  CMS's Administrator dated November 19, 2026, asking for a good faith effort exemption with a "Requested exemption
  period: January 1 through June 30, 2027", from
  `https://www.dhcs.ca.gov/wp-content/uploads/2026/11/Multistate-GFW-11.21.2026.pdf`, the address the post links,
  fetched 17:58:12Z. Its text, `good-faith-effort-exemption-request-2026-11-19.txt`, made at 17:58:38Z, is 222 lines.
  The table's own link to the request, ending `Multistate-GFW-11-20-026.pdf`, answered 404 at 18:01:02Z.

The tracker, the post and its table, is a secondary source. It is cited for its counts and for the States it lists, and
for no rule, in `SKILL.md`'s watch item on States' decisions and in the Note of the open question on whether CMS
publishes the States that elected the period. Its framing is not adopted: no file name takes a word of the post's
headline, which calls the delay "much-needed", and the post's note does not quote its title. Its totals, counted over
the 51 rows with Python's `csv` module: "Yes: 11 states" for "States Seeking Hold Harmless Option Offered by CMS" leaves
out the District, whose row says Yes, so 12 rows say Yes; "Yes: 20 states" for "States Requesting a Good Faith Effort
Exemption" counts the District; "Yes: 44 states" for States implementing the requirements counts the District; and "26
plaintiff states" for Massachusetts v. Oz. Against the request's signature pages, the table lists Alaska as requesting
an exemption, citing a news article, and Alaska did not sign; New York signed and its cell is blank. These are the
table's defects, recorded in its manifest note and not corrected. No row rests on the tracker.

The request's signers and dates were read from its rendered pages, since the signature blocks are scanned images and
the text extraction holds none of their words, only the stamp "Original Signed By". Pages 2 to 5 and 8 to 11 were
rendered at 1546 by 2000 pixels with PyMuPDF. The blocks give 20 signing jurisdictions, 19 States and the District,
14 dated 11/19/2026 and 6 dated 11/20/2026 (Colorado, Illinois, Maryland, New Jersey, New York and Washington).
Reviewer 1 checked the rendered signature pages again and found the same. The manifest note gives each signer's State,
date and page, and Colorado's title and agency, and leaves out the officials' names. The request is the States' own
filing: three rows' Notes and two open questions quote it as such, and no stored source says whether CMS granted it.

The ledger findings. The search, repeatable as one command from the repository root, after the last edit at 22:14:26
UTC on 2026-12-02 on `docs/domain/research/2026-10-16-policy/ledger.md`, 253 lines and unchanged since main:
`git grep --untracked -i -F -c -e '<term>' ... -- docs/domain/research/2026-10-16-policy/ledger.md`, with one `-e`
for each of the 36 terms "435.560", "good faith", "good-faith", "GFE", "(xx)(11)", "exemption", "1902(e)(14)",
"71107", "71112", "six-month", "six month", "6-month", "6 month", "12-month", "12 month", "renew", "redetermin",
"26-001", "26-006", "hold harmless", "hold-harmless", "retro", "1115", "waiver", "partial", "minimum essential",
"household", "state plan amendment", "SPA", "March 31", "2027-03-31", "deck", "2026", "2027", "lookback" and
"look-back". The union is 114 lines, and 112 without "lookback" and "look-back", as the inventory found, so its
mapping of every line stands. Counted as lines, "lookback" has 6 hits and "look-back" 0, where the inventory gave 7
for the two. Each hit, by the ledger's line, with what this increment did:

- Applied. `:90` L2-12, Mixed: initial good faith effort exemptions approved for 6 months at most. Its exemption part
  is carried by initial-good-faith-effort-exemption-at-most-6-months, whose Note quotes slide 42 of the stored deck,
  "CMS expects to approve initial requests for no longer than 6 months and may approve extensions." (deck txt `:658`).
  Its SNAP part is increment 2.1's row snap-exclusion-covers-general-and-time-limit-work-requirements, and its managed
  care part is increment 2.8's or 3's (§ 438.58(b)).
- Applied. `:89` L2-11, Dangerous: CMS's 13 demonstration populations in 8 States. Its row,
  cms-identified-13-demonstration-populations-in-8-states, was rechecked against the stored deck and corrected, below.
- Not applied, with the reason. `:98` L3-16, Neither: that the government told the court on 2026-09-18 that no good
  faith effort exemption had issued. The filing it rests on, ECF 138-1, is not stored, so no row or Note says it.
- Rejected for this corpus. `:99` L3-17, Dangerous, Kentucky's KRS 205.5371, that the State may not request an
  exemption without its General Assembly; and `:125` L6-12, Dangerous, Montana's own hold harmless policy, which
  ended 2026-10-01. Each is another State's fact, and `docs/domain/states/` holds only federal and Colorado facts. The
  tracker's Kentucky footnote says the same as L3-17 and is not used.
- Left to increment 2.7b-2, its subject: `:44` L2-3, the whole-group test, Dangerous; `:50` L3-10, SMD 26-001 in place
  of reconciling rulemaking, with the correction of "Treat 6 months as operative"; `:51` L3-12, a blueprint outside
  the corpus and the HR1 summary on excluded populations; `:84` L2-2, SMD 26-001 as the six-month guidance; `:85` L2-4
  and L3-11, the two SMD 26-001 paths, Dangerous; `:86` L2-5, 10 days' notice and the plan amendment by 2027-03-31,
  Dangerous; `:97` L3-9, § 71107's clause (L), Dangerous; `:115` L5-9, retroactive months, the existing open
  question's; `:163`, `:175` and `:180`, the fix lists applied before increment 2.1; `:176`, the first review under
  Option 1; `:182` L4-5 and L5-3, Option 2's default and Colorado's draft, with increment 4; `:201`, `:203` and `:206`,
  sources (the deck, `:203`, is stored by this increment); `:229`, research question 10 on § 1115 populations;
  `:235`, question 16, 2.7a's.
- Other States' facts, or Colorado's for increment 4, with nothing here: `:52` L4-8, `:103` L4-14, `:104` L4-15,
  `:112` L5-2, `:113` L5-3, `:117` L5-16 and L6-11, and `:184` L4-17.
- Other increments' subjects, reached only through "2026", "2027", "renew", "spa", "household", "deck", "waiver",
  "partial", "exemption", "12 month" or "12-month". Methods and source lists, nothing: `:1`, `:3`, `:8`, `:10`, `:11`,
  `:18`, `:187`, `:195`, `:199`, `:200`, `:202`, `:204`, `:205`, `:208`, `:209`, `:210`, `:214`, `:216`, `:242`, `:244`
  and `:251`. Litigation and the watch list, increment 2.2: `:43`, `:48`, `:49`, `:83`, `:96`, `:135`, `:165` and
  `:233`. Notices and renewals, increment 1: `:40`, `:120`, `:121`, `:122`, `:124`, `:138`, `:139`, `:150`, `:160` and
  `:221`. Who it applies to, 2.1: `:62`, `:63`, `:70`, `:91`, `:92`, `:126`, `:140`, `:141`, `:149`, `:220` and
  `:223`. Frailty and verification, 2.2, 2.6a and 2.6b: `:56`, `:57`, `:66`, `:88`, `:95`, `:109`, `:169` and `:231`.
  Months and checks, 2.7a: `:58`, `:67`, `:76`, `:101`, `:167`, `:222`, `:227`, `:234` and `:151`. Income and
  household, 2.5: `:71` and `:107`. The ex parte share, 2.6b: `:69` and `:161`. The premium tax credit, increment 1:
  `:82`. Colorado's rule and pages, increment 4: `:60`, `:61`, `:100`, `:111` and `:119`. Tracker housekeeping,
  increment 4 or nothing: `:45`, `:46`, `:73`, `:75` and `:183`. Georgia Pathways, another State: `:102` and `:230`.

No row of this increment cites a ledger finding, and none of its rows carries a dangerous one, which is why decision
record 0006's start-here rule adds none of them.

No row sets the exemption beside `what-matters-most.md` section 12's "A State can get an 1115 waiver from this". The
count of added extract lines matching "waiver" or "1115", rerun after the last edit at 22:14:34 UTC (R6-1):
`git diff -U0 main -- docs/domain/community-engagement-extract.md | grep '^+' | grep -v '^+++' | grep -c -i -E
'waiver|1115'` prints 9. Four are lines of cms-identified-13-demonstration-populations-in-8-states, the L2-11 row:
its Note lines 1873 and 1875, quoting slide 8's "section 1115(a)(2)", and its Corrected lines 1884 and 1890, quoting
the old Rule. One is a Note line of cms-offers-optional-hold-harmless-period-through-june-30-2027, line 11150, on
the letter's footnote 2, "section 1115(a)(2) of the Act that provides minimum essential coverage". Four are Source
lines quoting § 435.558(d)'s "(or waiver of such plan)" (`C1-2026-11094.xml:181`), at lines 11111, 11182, 11227 and
11409, on the four conflict rows. None is about a waiver of the requirement. no-waiver-of-community-engagement is
unchanged in substance (below).

Each paragraph of Delivers, with the rows that carry it or the reason it has none:

- The inventory before any row: above.
- Rows for § 435.560(a) to (d): the 15 regulation rows, by paragraph below. SSA 1902(e)(14)(L)(i) and (iii) and
  § 71112's parts are increment 2.7b-2's under the plan's mark of 2026-12-02 (decision record 0018), so no row here.
- The topic file and the review page: the rule items are in `references/which-months-and-when-it-starts.md`, in five
  new groups, "The good faith effort exemption, and how a State asks for it", "What CMS weighs in a request for a good
  faith effort exemption", "How long a good faith effort exemption lasts, and what an exempt State reports", "The hold
  harmless period" and "How a State asks for the hold harmless period". It is 492 lines by `wc -l`, 275 on main, under
  decision record 0016's 800, with 61 items, one per row. `SKILL.md`'s Topics item now names the exemption and the
  period, 48 words after the colon, 28 on main. The description gains no words: 954 characters by Python's `len`.
- L2-12 from slide 42: initial-good-faith-effort-exemption-at-most-6-months's Note; the deck stored; the L2-11 row's
  "increment 2.6 stores the deck" corrected, under the inherited rows.
- Pointers: `rule-extract.md` subsection 7.6 and section 9's "Good faith effort exemption", mapped below. Of the four
  passages to be corrected in place, `rule-extract.md` section 0 and `what-matters-most.md` sections 12, 13 and
  "Writing for people", none speaks of the exemption or the period, so none was corrected.
- `what-matters-most.md` sections 1 and 11 on § 435.560: read and found to agree; section 1's January 1, 2027 row
  gained a dated mark, below. `rule-extract.md` section 10's exemption line, checked as the State election of
  cms-may-temporarily-exempt-a-state-showing-good-faith-effort, left unchanged.
- `CHOICE_PAIRS`: the judgment calls below, D5.
- Rows for SMD 26-006, with the Precedence's conflict rule: the nine rows and the conflict question, below.
- The two open questions the plan names: the questions on enrolling an applicant while the notice runs and on a check
  between renewals, each from the published texts alone.
- The tracker and the request: stored and traced, above.
- The watch item: `SKILL.md`'s watch list has 20 items, 19 on main. The new one tells each step apart, from a State's
  request to CMS's extension or early end, says a request decides nothing, and names the 17 rows on § 435.560 and its
  preamble, the SMD 26-006 rows and the rows citing 42 CFR 435.558 through the item for 2026-12-11, the three timing
  rows, the preamble's three rows on cases under way at a State's implementation date, the two § 435.557(d) rows, the
  notice rows for guidance on mitigations at application or renewal, and 11 open questions. It cites the tracker's
  dataset, post and index page, and the request.
- Text of increments 2.5, 2.6a and 2.6b: none quoted; § 435.557(b), 2.6b's, is cited by no row.
- Text increment 2.7b-2 rows: SMD 26-001's page 6, in one open question, below.
- The rows whose Notes gave this text to increment 2.7b: compared under the inherited rows below.
- The docket check before any row: above.

By paragraph of § 435.560, from the June 3 printing, `2026-11094.xml:4005` to `:4036`, all on 91 FR 33478. Each row's
Citation names the parent's lead-in with its subparagraph. Each row with a clause in SSA 1902(xx)(11) cites it as a
further Source from the stored Public Law (`pub-l-119-21-2026-12-01.html:15867` to `:15929`); the clause gets no row.

- (a), (a)(1) and (a)(2): cms-may-temporarily-exempt-a-state-showing-good-faith-effort, whose Rule states (a)(1) and
  (a)(2) as both conditions, since (a)'s lead-in ends "if"; good-faith-effort-request-covers-every-criterion; and
  cms-determines-good-faith-effort-from-information-submitted, whose Rule quotes "with the implementing the
  requirements of" as printed.
- (b) and (b)(1) to (b)(4): good-faith-effort-criteria-include-actions-taken,
  good-faith-effort-criteria-include-significant-barriers,
  good-faith-effort-criteria-include-detailed-plan-and-milestones, whose Rule quotes "the community engagements
  requirement" as printed and whose Note says (b)(1) and (b)(4) print the singular, and
  good-faith-effort-criteria-include-exigent-circumstances, whose Note says the regulation adds (b)(4) under (B)(iv)'s
  "any other criteria determined appropriate by the Secretary".
- (c) and (c)(1) to (c)(4)(ii): good-faith-effort-exemption-expires-by-december-31-2028,
  initial-good-faith-effort-exemption-at-most-6-months, cms-may-extend-a-good-faith-effort-exemption,
  cms-sets-the-length-of-each-extension, cms-may-end-exemption-early-for-missed-reports and
  cms-may-end-exemption-early-for-no-continued-good-faith-effort. The statute has no words on a first grant's length,
  on extensions or on their length, and the three rows on them say so in their Notes, quoting (C)(i).
- (d), (d)(1) and (d)(2): exempt-state-reports-quarterly-on-milestones and exempt-state-reports-risks-and-new-barriers.
  The range of (d)(1) is quoted as printed, with its Note, as above.

By passage of the preamble, section II.K.4 (`2026-11094.xml:2225` to `:2264`) and its information collection (`:2501`
to `:2520`), read whole with their footnotes:

- `:2254` with `:2505`: good-faith-effort-exemptions-approved-case-by-case, whose Note sets the passage's "throughout
  2026" beside the information collection's "every month in 2026" and reads them as one standard in two wordings.
- `:2506`, with `:2503`: state-needing-more-time-must-request-good-faith-effort-exemption, whose Note tells the
  exemption apart from the hold harmless period and gives "approximately 10 States" (`:2510`) and "approve
  approximately 2 States" (`:2516`) as CMS's estimates "As of May 2026", setting no rule.
- Folded into Notes: `:2233`, the template, into good-faith-effort-request-covers-every-criterion, with "and no
  template is stored"; `:2257`, CMS's individual evaluation and "expects to approve initial requests for no longer
  than 6 months", into initial-good-faith-effort-exemption-at-most-6-months, beside the paragraph's "not to exceed 6
  months", and its extensions into cms-may-extend-a-good-faith-effort-exemption; `:2262`, quoted whole, into
  cms-may-temporarily-exempt-a-state-showing-good-faith-effort; `:2264` in three parts, the quarterly deadline "in
  future guidance" into exempt-state-reports-quarterly-on-milestones, the second component into
  exempt-state-reports-risks-and-new-barriers, and early termination with corrective action under section 1904 into
  cms-may-end-exemption-early-for-missed-reports; `:2242` to `:2252`, CMS's reading of (b)(1) to (b)(3), into the
  three criteria rows; `:2253`, "beyond the State's control", into
  good-faith-effort-criteria-include-exigent-circumstances, beside the paragraph's "beyond the agency's control".

From the IFC deck, no row of its own: slide 42's "CMS expects to approve initial requests for no longer than 6 months
and may approve extensions." (txt `:658`) in initial-good-faith-effort-exemption-at-most-6-months's Note, its
"Exemptions must expire no later than December 31, 2028." (`:659`) in
good-faith-effort-exemption-expires-by-december-31-2028's, and its "case-by-case" bullet (`:651`) in
good-faith-effort-exemptions-approved-case-by-case's; slide 16's "EXEMPTIONS" beside its "EXCLUSIONS" and
"EXCEPTIONS" (`:236` to `:243`) in cms-may-temporarily-exempt-a-state-showing-good-faith-effort's.

From CMS's letter SMD 26-006, `docs/domain/sources/cms/smd-26-006.txt`, read whole with its footnotes. All nine rows
are agency guidance, Error direction dangerous, each Citation "CMS SMD 26-006, p. N", which the review pages now link.
Each State election names the State's choice and ends "where it has not chosen, the state uses no hold harmless
period under the letter, nor does a state whose use of the period CMS has not approved"; the four conflict rows add
", and 42 CFR 435.558(d)(2) and § 435.559(a) then stand as printed" (`:50` to `:57`, `:100` to `:103`, `:112`, `:113`).

- `:50` to `:57` and `:84` to `:85`: cms-offers-optional-hold-harmless-period-through-june-30-2027, with whom the
  suspension reaches (`:52` to `:54`) and the shorter period folded in; footnote 2 in its Note.
- `:59` to `:64`: hold-harmless-covers-failure-to-show-compliance-or-exclusion.
- `:64` to `:66`: hold-harmless-applies-to-applications-received-and-renewals-initiated-in-it. The test for a renewal
  is the date it is initiated, in the letter's own word; the row adds nothing, and its Note flags that the letter does
  not say it uses the preamble's reading of "initiated" (R4-11, a note left as it is).
- `:66` to `:67` with footnote 3, `:86` to `:88`: hold-harmless-state-works-toward-full-compliance-not-vacated-portion.
  It quotes "No. 26-12692-RGS" as printed, where the corpus's docket is 1:26-cv-12962, and says no more than the
  footnote; taking the footnote to mean medically-frail-impairment-phrase-vacated's order is a reading it does not make.
- `:68` to `:71`: hold-harmless-state-must-still-assess-every-application-and-renewal, with `:71` to `:75` in its Note.
- `:76` to `:79`: hold-harmless-applies-only-to-conditioning-eligibility. `:79` to `:83`:
  hold-harmless-never-covers-other-eligibility-denials.
- `:94` to `:99`: after-hold-harmless-ends-state-must-deny-or-terminate, which quotes `:64`'s "applications received"
  beside `:94`'s "applications submitted" and `:121`'s "filed".
- `:100` to `:119`: hold-harmless-requested-in-mitigation-plan-and-approved-by-cms, with CMS's approval before a State
  implements the period (`:112`, `:113`) folded in.
- Left out under decision record 0015's first exception, each in its own words: `:84` to `:93`, corrective action
  under section 1904 against a State; `:116` and `:117`, formal compliance action under section 1904, quoted in the
  mitigation plan row's Note; and `:120` to `:129`, the PERM reviews, quoted in two open questions' Notes as speaking
  of CMS's audits and deciding nothing for a person (R4-7, rulings 8 and 17). Lines 12 to 49 and 133 to 146, the
  letter's background and close, have no rows.

The conflict. The walk read § 435.558(d)(2) (`C1-2026-11094.xml:178`, `:181` to `:183`) with the preamble's II.J.4
(`2026-11094.xml:2095`, `:2097`), § 435.559(a) (`:3996`) with II.K.1 (`:2133`, `:2134`) and SSA 1902(xx)(1) (stored
law `:15421` to `:15433`) against the letter's `:50` to `:52`, `:59` to `:67`, `:76` to `:78` and `:94` to `:104`. It
stands: the rule has the State deny or disenroll, as a condition of eligibility from 2027-01-01 unless CMS grants an
exemption, and the letter has an electing, approved State suspend those denials and disenrollments. The walk did not
adopt the reading that the letter speaks only of CMS's enforcement, which would pick the rule's side. No court order
is involved, so decision record 0013 does not decide it. The topic file says there is a conflict, picking no side, at
the start of "The hold harmless period" and of "When the requirement starts", and so does
`references/notices-and-fair-hearings.md` at the start of "The 30 days to answer a notice of noncompliance" and "When
the 30 days end without a satisfactory showing".

What each paragraph and passage brings in, under decision record 0015. §§ 435.550 through 435.563, as the
requirement to implement, and § 435.559's timing, which 2.7a rowed: named in the Notes through
requirement-is-a-condition-of-eligibility-from-january-1-2027, state-may-implement-before-january-1-2027 and
enrollee-first-checked-at-first-renewal-initiated-on-or-after-start. SSA 1902(xx)(11)(A) to (D): further Sources only.
Section 1904, corrective action against a State: cannot change what applies to a person, so left out, quoted in two
Notes. § 435.558, named for what follows the period: increment 1's rows, quoted from the June 29 correction only.
SSA 1902(xx)(1) and § 435.559: quoted in the conflict rows. Footnote 2's section 1115(a)(2) demonstrations:
applicable-individual-under-the-state-plan and applicable-individual-under-a-demonstration, named in the first row's
Note. Footnote 3 and Massachusetts v. Oz: medically-frail-impairment-phrase-vacated, named as above. The mitigation
plan, the letter's term: carried in the mitigation plan row. The PERM reviews: as above. §§ 435.553, 435.554 and
435.555, behind "an exception (i.e., deemed compliance)" and "exclusion": named in
hold-harmless-covers-failure-to-show-compliance-or-exclusion's Note, each in its own topic.

Text another increment owns, quoted or named under decision record 0015's third exception: SMD 26-001's page 6, "by
the end of the beneficiary's eligibility period" (`smd-26-001.txt:215` to `:218`), increment 2.7b-2's, quoted in the
open question on how long a suspended person stays enrolled, with Sources `:215` and `:216`; 2.7b-2 rechecks it when
it lands. No row quotes SMD 26-001, SSA 1902(e)(14)(L) or § 71112. Increment 3's § 435.916, named in
hold-harmless-never-covers-other-eligibility-denials's Note, and § 435.930(b), named through § 435.558(a)(3) in the
same open question. Increment 1's § 435.558 and 2.7a's § 435.559 and § 435.557(d), quoted in the conflict rows and the
open questions.

The open questions, named in short here and in full in the reading route, each "Who can answer: CMS" unless
given, with its Raised (all 2026-12-02):

- The conflict question, "the sources conflict": the four conflict rows, coverage-continues-during-noncompliance,
  deny-application-with-notice-and-hearing-rights, disenroll-with-advance-notice-and-hearing-rights and
  requirement-is-a-condition-of-eligibility-from-january-1-2027. The other ten say "the sources are silent".
- The notice and its 30 days: hold-harmless-state-must-still-assess-every-application-and-renewal and
  hold-harmless-applies-only-to-conditioning-eligibility.
- How long a suspended person stays enrolled: cms-offers-optional-hold-harmless-period-through-june-30-2027 and
  after-hold-harmless-ends-state-must-deny-or-terminate.
- Received, submitted or filed: hold-harmless-applies-to-applications-received-and-renewals-initiated-in-it and
  after-hold-harmless-ends-state-must-deny-or-terminate.
- Enrolling an applicant while the notice runs: cms-offers-optional-hold-harmless-period-through-june-30-2027.
- A check between renewals: hold-harmless-applies-to-applications-received-and-renewals-initiated-in-it.
- What a notice says: hold-harmless-state-must-still-assess-every-application-and-renewal; "CMS, or Colorado's HCPF
  for Colorado's notices".
- Whether CMS publishes the States that elected: hold-harmless-requested-in-mitigation-plan-and-approved-by-cms; "CMS,
  or Colorado's HCPF for Colorado's choice".
- An exemption's end: good-faith-effort-exemption-expires-by-december-31-2028,
  cms-may-end-exemption-early-for-missed-reports, cms-may-end-exemption-early-for-no-continued-good-faith-effort,
  requirement-is-a-condition-of-eligibility-from-january-1-2027 and
  enrollee-first-checked-at-first-renewal-initiated-on-or-after-start; 12 Sources.
- When the period begins: cms-offers-optional-hold-harmless-period-through-june-30-2027 and
  hold-harmless-requested-in-mitigation-plan-and-approved-by-cms.
- Whether an electing State must suspend every denial: cms-offers-optional-hold-harmless-period-through-june-30-2027.
- The vacatur question, main's: its Raised gains hold-harmless-state-works-toward-full-compliance-not-vacated-portion
  and its Note a dated sentence.

The passages pointed, each claim with the row that carries it, read against the rows' Rules on 2026-12-02 (R6-2):

- `rule-extract.md` subsection 7.6, "More frequent verification" (heading at line 556 kept), its 17 lines replaced by
  a 5-line pointer. The heading's "State option": state-may-check-more-often-than-each-renewal. "Must apply the
  **full** ex parte process, not an abbreviated one": more-frequent-checks-follow-the-whole-subpart, whose Note quotes
  the preamble's "may not conduct a more limited verification between renewals" (`2026-11094.xml:1788`). (d)(2),
  "newly qualifies as excluded" before assessing compliance: check-for-a-new-exclusion-before-each-more-frequent-check.
  (d)(3), all reliable information for all relevant months before requesting information or starting noncompliance
  procedures: more-frequent-check-uses-all-reliable-information-before-asking; its preamble sentence, "in the same
  manner ... regardless of the basis", is quoted in more-frequent-checks-follow-the-whole-subpart's Note. (d)(4), "May
  not reverify" specified excluded status between redeterminations without information that it has changed:
  excluded-status-not-rechecked-between-renewals-without-new-information. The preamble's anticipated change, such as
  turning 19: excluded-not-rechecked-unless-change-or-anticipated-change. No claim stayed and no row said otherwise,
  so nothing was corrected first; the passage's two Corrected marks of 2026-12-01 went with its text.
- `rule-extract.md` section 9, "Good faith effort exemption" (heading at line 720 kept), its 8 lines replaced by an
  11-line pointer naming 17 rows. "CMS may temporarily exempt a State on request":
  cms-may-temporarily-exempt-a-state-showing-good-faith-effort, good-faith-effort-request-covers-every-criterion and
  cms-determines-good-faith-effort-from-information-submitted. "Criteria: actions taken toward implementation":
  good-faith-effort-criteria-include-actions-taken. "significant barriers (funding, design, development, procurement,
  installation)": good-faith-effort-criteria-include-significant-barriers. "a detailed plan with timeline and
  milestones": good-faith-effort-criteria-include-detailed-plan-and-milestones. "exigent circumstances":
  good-faith-effort-criteria-include-exigent-circumstances. "Expires no later than December 31, 2028" and "may not be
  renewed": good-faith-effort-exemption-expires-by-december-31-2028. "Initial grants ≤ 6 months":
  initial-good-faith-effort-exemption-at-most-6-months. "extensions possible":
  cms-may-extend-a-good-faith-effort-exemption and cms-sets-the-length-of-each-extension. "quarterly milestone
  reporting": exempt-state-reports-quarterly-on-milestones, with exempt-state-reports-risks-and-new-barriers. "CMS may
  terminate early for reporting failure": cms-may-end-exemption-early-for-missed-reports; "or lack of continued good
  faith effort": cms-may-end-exemption-early-for-no-continued-good-faith-effort. The pointer also names the two preamble
  rows, good-faith-effort-exemptions-approved-case-by-case and
  state-needing-more-time-must-request-good-faith-effort-exemption, though the passage states no claim of theirs. No
  claim stayed and none was corrected first.

The marks and corrections in the older analysis files:

- `rule-extract.md` section 9's § 435.559(a) bullet (lines 662 to 667) and `what-matters-most.md` section 1's
  January 1, 2027 row (line 64): an Added mark of 2026-12-02 on each, naming the conflict question by its full title
  and quoting `smd-26-006.txt:51` and `:52`. Neither picks a side or names a start date for the period.
- `rule-extract.md` lines 92 to 96, under section 1's demonstration list: "which is not stored," corrected, with its
  date, since this increment stored the deck; the mark adds that slide 9 lists, by postal code, the eight States the
  paragraph names, and says nothing of which are out of scope (deck txt `:104` to `:124`).
- Read and left, each agreeing with the rows or stating the rule as printed: `what-matters-most.md` lines 64, 66, 108,
  736 and 737; `rule-extract.md` section 0 and section 10's line (834); `what-matters-most.md` sections 12 and 13 and
  "Writing for people"; the passages on § 435.558's steps, which state the rule and settle no new open question;
  `state-options.md` lines 150, 151 and 299, and `HR1-Impact-Summary.md` lines 427 and 428. "Treat 6 months as
  operative" (`what-matters-most.md` line 791, R6-3) and the other six-month claims are increment 2.7b-2's.
- The deck correction: under the inherited rows, the L2-11 row.

The old-wording search, run at 22:14:13 UTC on 2026-12-02 after the last edit, once for each of 16 strings: `git grep -n
-i -F --untracked "<string>" -- docs/domain ':!docs/domain/sources' ':!docs/domain/research' .kiro/skills docs/review
scripts`. Strings: "has no rows yet, and increment 2.7b takes them", "13 populations covered only under", "calls its
review ongoing", "not stored, https://www.medicaid.gov/medicaid/downloads/ce-requirement-ifc-deck.pdf", "increment 2.6
stores the deck", "the deck is not stored", "increment 2.7 takes it", "the deck is increment 2.7b's to store",
"temporarily may grant, and whether it offers", "which is not stored", "whose rows increment 2.7b writes", "Increment
2.7b also writes the rows", "names no default", "sets the timing again", "and the Rule says "engagement"" and "no one
has read it for this row". Each hit of a corrected claim is inside its dated correction. "which is not stored" also
finds four other claims about other sources (extract lines 129, 1170 and 2626, `open-questions.md` line 1064), none
about the deck. "names no default" finds 20 lines, every one a row of another topic or its review page, main's words; no
row of this topic keeps it. "calls its review ongoing" finds nothing, its correction included, because the correction
wraps across extract lines 1885 and 1886; that the old Rule is gone was checked by reading `git diff`. "sets the timing
again" and the (b)(3) Note's old clause were the branch's own words, changed in place with no mark, and find nothing.
The rule items, which hold no marks, were checked by reading `git diff main` on the topic files: the L2-11 item in
`who-the-requirement-applies-to.md` follows its row.

The inherited rows, 48 compared under the plan's recheck items, 10 changed, each with its dated mark (a script
comparing each main row's block with the tree's):

- deny-application-with-notice-and-hearing-rights (758), disenroll-with-advance-notice-and-hearing-rights (790) and
  coverage-continues-during-noncompliance (113): each an Added 2026-12-02 Note sentence quoting `smd-26-006.txt:50` to
  `:52`, the first two also `:94` and `:95`, naming the letter's rows and the conflict question by title, taking no
  side.
- requirement-is-a-condition-of-eligibility-from-january-1-2027 (10199): its State election gains the State's choice
  of the hold harmless period, which CMS approves as part of its mitigation plan, and its length (R4-15 of 2.7a), with a
  `Corrected:` line quoting the old words; its Note gains the conflict sentence and, from the review, a sentence naming
  the exemption-end question, each with an Added mark. Its sentences naming increment 2.7b stay, under decision record
  0018.
- enrollee-first-checked-at-first-renewal-initiated-on-or-after-start (10308): an Added sentence naming the
  exemption-end question, from the review (R1-2, R4-5, R5-1).
- adult-group-eligibility-subject-to-community-engagement (1689): "the exemption under § 435.560 has no rows yet, and
  increment 2.7b takes them." now names this increment's rows, with its `Corrected:` line. Its State election keeps
  "unless the State is granted an exemption under § 435.560" and is not given the hold harmless choice, because
  "subject to the requirement" survives the period: a State using it still assesses each applicable individual
  (`smd-26-006.txt:68` to `:71`; R4-8).
- no-waiver-of-community-engagement (3180): "increment 2.7 takes it" now names
  cms-may-temporarily-exempt-a-state-showing-good-faith-effort, and its quote of paragraph (11) moved from the derived
  `hr1/` copy to the stored Public Law (`:15867`, `:15868`, `:15870`), with its `Corrected:` line.
- state-may-not-require-consecutive-or-specific-months (9726): "the deck is increment 2.7b's to store" replaced by
  slide 29's words (deck txt `:446`, `:447`); snap-exclusion-covers-general-and-time-limit-work-requirements (2990):
  "the deck is not stored" replaced by slide 18's (`:284`); each with its `Corrected:` line.
- cms-identified-13-demonstration-populations-in-8-states (1846), the L2-11 row: read against the stored deck. Slide 9
  does not say "section 1115(a)(2)"; slide 8 does (`:81`, `:82`). The Rule is rewritten in slide 9's words, its Source
  "not stored" replaced by ten Sources at `:95` to `:111`, its Verified changed from `no` to 2026-12-02, read in
  source, and its Note's "increment 2.6 stores the deck" corrected; Colorado is checked absent from slide 9's list.
  Its `Corrected:` line quotes the old Rule, Source, Verified and Note. Its rule item follows it. The checker's count
  of rows saying Verified: no went from 1 to 0.
- Compared and unchanged, each restating text the letter does not amend: the other 31 rows on § 435.558,
  send-notice-of-noncompliance, notice-response-period, showing-of-compliance-or-exception,
  showing-requirement-does-not-apply, unable-to-verify-at-application, accept-applicant-declaration-of-noncompliance,
  renewal-notice-with-renewal-form, notice-sent-with-renewal-form, renewal-notice-after-renewal-form-period,
  notice-sent-after-renewal-form-period, renewal-form-and-notice-give-two-periods,
  no-noncompliance-notice-when-other-factors-unanswered, more-frequent-check-notice-after-data-check,
  no-separate-request-before-notice-after-data-check, more-frequent-check-notice-after-information-request,
  notice-after-unanswered-information-request, notice-says-how-to-show-compliance,
  notice-says-how-to-show-not-applicable, notice-states-the-deadline, notice-says-how-to-submit,
  notice-says-consequences-including-premium-tax-credit, notice-says-how-to-reapply,
  notice-gives-hardship-information-where-elected, notice-follows-section-435-905b,
  electronic-notice-follows-section-435-918b, notice-presumed-received-after-5-days,
  consider-all-other-bases-before-denial, adverse-notice-names-both-failures,
  check-other-insurance-affordability-programs, no-restriction-on-reapplying and reconsideration-after-disenrollment,
  what the letter leaves open for them being in the open questions on the notice, enrolling an applicant, checks
  between renewals and what a notice says; the four SMD 26-001 rows, reschedule-2027-renewals-to-six-months,
  keep-scheduled-2027-renewals, first-path-period-not-shorter-than-six-months and
  shortened-renewal-period-needs-advance-notice, against SMD 26-006 only, which says nothing of rescheduling renewals,
  their recheck against SMD 26-001 being 2.7b-2's; and state-may-implement-before-january-1-2027,
  implementation-date-defined and renewal-initiated-when-ex-parte-review-begins, which name § 435.560 only in a
  default that holds for a State not granted an exemption.

Deviations from the plan:

- 11 new open questions, where the plan names 2 and the inventory proposed 8: the review added 3.
- The fresh-session test ran after the build, not in it, since no checklist item named it, as in increment 2.7a.
- The plan says the request's signature blocks have "recognized text that misreads some characters". The extraction
  holds none of the blocks' words, only the stamp "Original Signed By", so the sources item's note says what the file
  holds, and the signers were read from rendered pages.
- `SKILL.md` runs to 4,999 words by `wc -w`, 3,984 on main; the standing constraints let it pass the target of about
  1,500 words until increment 5. Its Topics item for this topic is 48 words after the colon, against about 25.
- The build's own checks found and fixed four defects before the review, each in place: the 26 new row headings had
  no blank line on either side, and 52 were inserted; two Note quotes put an ordinary space after "§" where the June 3
  XML has a thin space, and the closing quote mark moved before the "§"; the post and the index page were cited only
  in manifest notes, and are now named in the watch item; and `rule-extract.md` still called the deck not stored.

Still unverified, each as it stands:

- Whether CMS has granted any State's request for an exemption, approved any State's use of the period, or
  published either. No stored source says, and the rows and the watch item say so.
- Footnote 3 of SMD 26-006: reviewer 1 compared it on rendered page 2 with the extraction and found them the same,
  including "26-12692-RGS". The Note of hold-harmless-state-works-toward-full-compliance-not-vacated-portion says the
  case number was "read whole on the rendered page, as the manifest records"; the manifest's entries record the
  number and that the extraction splits it across lines 87 and 88, and no rendered-page reading.
- The tracker's own sources, none stored; ECF 138-1, behind L3-16, not stored.
- The deck's slides other than 8, 9, 16, 18, 29 and 42, which reviewer 1 rendered and compared; the others were read
  in the extraction only.
- Anything filed in either case after 21:58 UTC on 2026-12-02, and anything the courts' own dockets hold that RECAP
  does not; No. 23-2298, not opened; the `dockets` counts, which a session without the helper cannot repeat.
- 39 Note and open-question quotes found byte for byte in a source the Note names, with no line beside them, were
  looked over and not compared one by one. No reviewer read the hand fixes' wording; the orchestrator read it.
- The orientation's 17 links' anchor slugs, compared with an approximation of GitHub's renderer, not the renderer;
  the generated pages, searched and counted, not read in full; the page's reading level.
- `rule-extract.md` section 10's "request / not", read as the State's choice to request; whether a reviewer reads it so.
- The order of `ORIENTATION_QUESTIONS` and every quoted open-question title were checked by script once, in the fix
  loop and the hand fixes; the checker checks neither (R2-F3, R2-F4).

Judgment calls made without asking (decision record 0009), by step, each said once, for the owner to overrule:

- The inventory: stopping on its total of 83, not the folded 36, and proposing the split decision record 0018
  made, 2.7b-1 first; marking its own item done as well as setting the checklist's state to done with the split's block;
  SSA 1902(xx)(11) only as further Sources; the preamble's two wordings of the approval standard read as one; "expects
  ... no longer than 6 months" beside "not to exceed 6 months", and "State's" beside "agency's" control, not raised as
  conflicts; B5 and B9 counted though they may fold; K4 offered as a question or nothing and K8 as one that may fold
  into K2, both then written; Kentucky's and Montana's facts given nothing. On the parts increment 2.7b-2 builds, which
  it can still change: the preamble's "American Indians" (2026-11094.xml:1806) not raised as a question against clause
  (ii); SSA 1902(a)(34)(B) counted, as a part SMD 26-001's footnote 16 relies on; E11, E12 and E19, restatements of
  increment 3's § 435.916, counted as candidates that may fold rather than cut; E30 and E31 counted, as candidates that
  may be left out, because the plan lists their subjects; footnote 18's FAQ and the other guidance SMD 26-001 cites as
  Notes with no rows; IRC 5000A(f)(1)(A) and the Secretary's standards for minimum essential coverage as Notes under
  decision record 0015's second exception, with no open question; SSA 1902(e)(8) as a Note, cut with the source that the
  adult group excludes those entitled to Part A; K9 not raised, since Example 6 answers it; and no new open question on
  which demonstrations pass the whole-group test (research question 10).
- The orchestrator's decisions before the build, D2 to D10 of 2026-12-02: D2, the folders `ccf/` and `multistate/`,
  each file named for what it is and its date, the deck in `cms/` with the hub's Posted date; D3, the deck's Citation
  unlinked; D4, the start-here rows by decision record 0006's rule as written, to the rows as built; D5, no
  `CHOICE_PAIRS` pair while the conflict stands; D6, Note sentences on three § 435.558 rows and conflict prose in the
  notices topic file, since the walk found the conflict stands; D7, no description words, a load miss recorded; D8, no
  new line in `rule-extract.md` section 10 for the period; D9, the tracker's chart page not stored; D10, the first
  draft of decision record 0018 kept as superseded scratch.
- The sources and links: the post named for its publication date, the Datawrapper files for the retrieval date, the
  request for its letter date though six blocks say 11/20/2026; the officials' names left out of its note; the post's
  title not quoted; `SMD_SOURCE` a dict keyed by letter number, `(?!\d)` after the number, and a 26-002 case and a
  test that 26-006 never links to 26-001's copy, beyond the one guard asked for.
- The rows on § 435.560 and the preamble: Error direction neither for the four criteria rows, the two reporting rows
  and the case-by-case row, each Note giving both directions, since what CMS weighs or a State reports changes nothing
  a person does; no candidate on § 435.560 folded; the criteria rows setting the statute's words beside the
  paragraph's; the first row stating (a)(1) and (a)(2) as both conditions, so the next two overlap it; no statute
  Source on the three rows on length and extensions; the preamble's folds resting on content; the passage on what an
  exemption does folded into the first row; slide 42's expiry sentence and the "maximum of 2 years" in the expiry
  row's Note; the exigent-circumstances Note sending a disaster's effect on a person's own month to another topic.
- SMD 26-006: the walk finding the conflict stands; the folds into the first, footnote 3 and mitigation plan rows; the
  other-criteria row kept apart from the conditioning row; every row dangerous; the footnote 3 row's "n. 3", its Rule
  without the Westlaw pin cite, which holds an en dash, and its Note's "at *5 and *6"; "date 2026-12-11" in two
  Rechecks; "update their mitigation plans" read as "so a state's approved period may change".
- The build's open questions: the working titles; what a notice says apart from whether it comes; the received,
  submitted or filed question kept as silence; the publication question beside "Must a state publish which SMD 26-001
  transition path it took?"; each Note giving the error both ways; the conflict Note citing the preamble's `:2262` as
  about the exemption; the vacatur question gaining only a sentence and a Raised entry.
- The older analysis files: marks only on the two passages that tie the condition to January 1, 2027, leaving
  § 435.558's undated passages, "Who is exposed" and "Who can be checked in early 2027"; no start date for the period
  in the marks; the `what-matters-most.md` mark past 120 characters in its table cell, as that table's rows are; all 17
  rows in the section 9 pointer; "request / not" read as the State's choice; no review-period row in the 7.6 pointer.
- The skill and the page: the five groups, their names and the extract's order; group prose that the exemption and
  the period are no status of a person and a request decides nothing; two questions named in group prose, the checker
  rejecting numbers an item's row lacks; "; no § 435.564 exists" and "as printed" in items; no mark on the Topics item;
  the footnote 3 row added to the item on entry 148, as an inference; the model notice item extended to a suspended
  person; the orientation leaving out footnote 3 and the sentence on potentially applicable individuals, giving the
  criteria in short form, starting no sentence with a numeral, and adding a sentence on CMS's determination.
- The inherited rows and the build's checks: the conflict sentences naming only the conflict and the letter; conflict
  prose also in "When the requirement starts"; the conflict question's Raised taking the four inherited rows, as the
  checker requires; the L2-11 Rule in slide 9's words; the four defects fixed in place; the post and index page named
  in the watch item; the `rule-extract.md` mark comparing the eight States with slide 9's.
- The orchestrator's rulings: ruling 3's form, picking no side for an electing, approved State; ruling 4 as ruling 16
  limits it, the Note not saying the preamble's rows apply once the date is known; ruling 7's limit, no open question
  on later months; ruling 9, the watch item widened; ruling 13, nine findings with no change here, R4-9 offered rather
  than added; ruling 17, quoting to line 124; ruling 20, the conflict Note's register; Sol's first run after the
  fixes set aside and run again. A correction: ruling 10 gave "the State's Medicaid agency" as who can answer two
  questions, which the Formats do not allow (`docs/epics/0001-policy-corpus/design.md:135`); the Opus fix check found
  it (FC-O-2), and ruling 19 reversed it to "CMS, or Colorado's HCPF for Colorado's choice" and "for Colorado's
  notices".
- The verification log, which ruling 18 lets stand: the exemption-end question's Raised of five rows, leaving out the
  (c)(1) to (c)(3) rows on length; the begin question's Raised of two rows; the two § 435.557(d) rows named in the
  watch item and the § 435.558 rows by reference; the three new titles; ruling 1's sweep finding no other copy.
- The fix loop, 32 of the fix summary's 37 (the first 5 being the log's, above). Open questions: no Source lines for
  the request and letter lines the conflict Note newly quotes; the request "signed for 19 States and the District";
  `:2138`, `:2146` and the Public Law's three lines as Sources of the exemption-end question; `:65` and `:66` in the
  begin question's Note. Rows: ruling 3's words in the checker's required form, "where it has not chosen, ..."; no
  Source lines for `:100` to `:103`, `:112`, `:113` on rows that do not quote them; "or a shorter period"; (b)(1) and
  (b)(4) said to print the singular; "received or submitted" in ruling 7's sentence; the after row's sentence restating
  its election; main's two rows' sentences each with its own Added mark; the expiry row naming the question; the rows
  quoting "may suspend", "prior to implementing" and "beginning January 1, 2027". Skill: the conflict items' words for
  the rules, since the checker rejects numbers a row's Rule lacks; the cms-offers item pointing to the group's opening
  rather than quoting a title with "1"; main's two items marked through the group prose; the election clause last in
  each item; "received or submitted"; the watch item naming rows by description; its own mark unchanged. Orientation:
  the rows' citations in the hold harmless sentence; "use the period" for "use it"; where each new sentence sits; State
  and state as each paragraph has it. Tests: the 26-0011 case beside the other SMD cases; a first restore in the clone
  replaced before the passing run. Checks: the suites run detached at once; the quote scripts copied with one change;
  the seventh quote settled by reading lines 42 and 43; the title check over every topic file and `constants.py`;
  start-here counted by its list lines.
- The hand fixes, 5: the opening "In its words that speak of persons,"; no Source for `smd-26-006.txt:53` and `:54`;
  "In its passages on enforcement" in the extract's sweep; FC-O-5's quotes each with its own lines, leaving out "related
  to community engagement implementation" between two of them, which the narrow check found said more than the
  letter, so the words were put back; rewrapping each changed paragraph at 120 characters.
- This entry: the ten changed inherited rows counted afresh, enrollee-first-checked among them; the old-wording
  strings chosen from the `Corrected:` lines of the diff; the ledger hits on other increments' subjects grouped by
  increment.

The owner's calls, each with a recommendation:

1. A group sentence in "The hold harmless period" saying first what the period leaves in place, the duty to assess
   and other denials, whose items stand fifth and seventh in the group (R4-9). Every recorded fresh-session run missed
   the duty to assess, and both runs before the review missed other denials. Recommended: not added, since adding it
   because the runs missed it would tune the skill to the test.
2. `docs/design.md`'s letter design in a State whose period CMS approved: there, whether a notice comes at all is an
   open question, and what the notice says happens if a person does not answer may not happen in the period; "The
   deadline printed on the letter always wins" stays the safe advice (R4-10). Recommended: after this increment
   lands, with the owner.
3. The start-here rows: decision record 0006's rule as written, which adds none of this increment's rows, or a start
   at the four conflict rows, which the landing page's route now bypasses (R4-13 with R5-4). The orientation states
   the conflict before the start-here list and names two of the four rows. Recommended: the rule as written, since a
   rule bent for one topic stops being a rule; the owner may prefer the conflict rows first.
4. `state-options.md` has no field for the hold harmless period (R4-14). Recommended: name the period's rows there in
   the pointer pass the owner decides on, since the extract governs over the older file.
5. Checker changes: one on the order of `ORIENTATION_QUESTIONS` against the orientation's sentences (R2-F3), one on
   every quoted open-question title against the headings (R2-F4), beside the June 3 repoint of a § 435.558 Source that
   passes today (R2-F5, already offered). Recommended: one small checker change after this increment, since each was
   checked by script once and nothing catches a later drift.
6. An `ORIENTATION` entry for the notices topic, so its review page shows its conflicts, this one among them (R2-F6).
   Recommended: yes, in the same small change as call 5.
7. A context-free fresh-session run: a new chat the owner opens in the workspace with only the plan's question.
   Recommended: at his convenience, its result added to this entry as a dated note.
8. `docs/design.md`'s list of when each topic's errors were corrected stops at increment 2.3a, though 2.3b, 2.4, 2.7a
   and now 2.7b-1 each corrected passages. Recommended: one small fix after this increment, his call.

The review. Six reviewers ran on 2026-12-02 against the tree after the build (snapshot d7ef3140ae99a422, unchanged
after each, at HEAD 0d0215e), each anchored to a different source, each read-only, the two that ran code doing so in a
clone made by one script. Reports 1, 3 and 5 loaded review, medicaid-community-engagement, hhs-benefits and
project-docs; 2, 4 and 6 loaded medicaid-community-engagement and project-docs.

- Reviewer 1, the rows against their stored sources, GPT-5.6 Sol, report at 20:11 UTC: 1 blocking, 2 should fix.
- Reviewer 2, the mechanism, broken in a clone, Claude Opus 5.5, 20:06 to 20:23: 1 should fix, 5 notes.
- Reviewer 3, the rest of the corpus against its sources, GPT-5.6 Sol, report at 20:18: 1 should fix.
- Reviewer 4, the red team, Claude Opus 5.5, 20:24 to 20:34: 1 blocking, 6 should fix, 7 notes.
- Reviewer 5, the cold reader, GPT-5.6 Sol, report at 20:23: 3 should fix, 1 note.
- Reviewer 6, doing what the plan and the draft say, in a clone, Claude Opus 5.5, 20:24 to about 20:40: 1 blocking,
  1 should fix, 2 notes.

The verification log opened every finding against the files; every report's header matched its numbered findings.
32 findings, 3 blocking, 14 should fix and 15 notes by the reports' own ratings: 28 confirmed, 4 merged, 0 rejected
and none taken in part. Merged: R1-2 and R5-1 into R4-5, the question on an exemption's end; R1-3 into R4-2, the
State elections; R4-13 into R5-4, the start-here rows. Of the 28, 12 went to the fix loop (R1-1, R2-F1, R2-F2, R3-1,
R4-1 to R4-7 and R4-12), 7 to this entry (R4-8, R5-2, R5-3 and R6-1 to R6-4, each applied above) and 9 had no change
here: R2-F3, R2-F4, R2-F5 and R2-F6 (calls 5 and 6), R4-9 (call 1), R4-10 (call 2), R4-11 (the flag stays in its
Note), R4-14 (call 4) and R5-4 (call 3). No stored source contradicted a ruling. The log proposed changes to rulings
4 and 8, which the orchestrator took as rulings 16 and 17.

The fix loop, six checklist items from about 20:58 to 21:40 UTC (open questions, rows, skill, orientation, tests,
checks and summary), applied each decided fix, no more, with Claude Opus 5.5 at effort high. Two fix checks followed,
read-only, each anchored to the rulings read against the stored sources (tree 9d2c5a7eefcdf549 before and after):

- GPT-5.6 Sol, report at 21:46 UTC: 1 blocking. FC-S-1: the fix summary said the exemption-end question has 13
  Sources, where `open-questions.md` lines 1328 to 1339 hold 12. Corrected in the summary, with no tracked change.
- Claude Opus 5.5, 21:42 to 21:51 UTC: 2 should fix and 4 notes, all confirmed. FC-O-1, the conflict Note's "the
  letter's own framing" leaned toward the enforcement-only reading (ruling 20); FC-O-2, ruling 10 outside the Formats
  (ruling 19); FC-O-3, the four conflict items' "the rule on notices of noncompliance" now "the rule's noncompliance
  procedures"; FC-O-4, "after that date" now "after January 1, 2027"; FC-O-5, a paraphrase of `smd-26-006.txt:125` to
  `:129` now quotes the lines; FC-O-6, the after row's Note now cites "42 CFR 435.558(d)(2)", as its election does.

The hand fixes, Claude Opus 5.5, from about 21:53 UTC to about 22:06, applied FC-O-1 to FC-O-6 as decided, in place
with no mark, since main holds none of the words changed, and found no stored source that differs from the brief but
one line citation, which it corrected. Their checks: the pages rebuilt; the checker exit 0, 0 warnings, under both
Pythons; 386 tests OK under both; 81 changed lines, none over 120 characters and none with a dash; every heading with
one blank line on each side. Tree snapshot after: a5903da44cfc3bd5.

A narrow check of the text written after the fix checks, the hand fixes, this entry and the commit message (GPT-5.6 Sol,
22:33 to 22:39 UTC) found 1 blocking and 1 should fix, both confirmed against the files and fixed. The blocking one:
this entry said it listed every judgment call once, but it left out ten of the inventory's 17 and said D5 twice. The
other: the conflict question's Note, as the hand fixes left it, quoted the letter's lines 125 to 127 without its
"related to community engagement implementation", so it made the audit passage reach other mitigations in any approved
plan; the words were put back, the paragraph rewrapped from that line with its line count kept. None was rejected.

## 2.7b-2 Six-month renewals

(Added 2026-11-13: decision record 0015 splits 2.7 into 2.7a and 2.7b; the items below that came from 2.7 keep their
words.)
(Added 2026-12-02: decision record 0018 splits 2.7b into 2.7b-1 and 2.7b-2; the items below that came from 2.7b keep
their words.)
(Added 2026-12-03: decision record 0019 makes this increment's rows the topic "Renewals every 6 months, from 2027",
with its own `##` heading in the extract, its own topic file,
`.kiro/skills/medicaid-community-engagement/references/renewals-every-6-months.md`, and its own review page,
`docs/review/renewals-every-6-months.md`; topic 2.7 keeps 2.7a's and 2.7b-1's rows, and the items below keep their
words.)

### Delivers

- Before any row is written or edited, an inventory of the candidate rows on SMD 26-001 and on the statute, added to
  the figure below and recorded in the Done entry. If the topic would pass 64 rows, a new decision record splits it,
  as decision record 0006 requires, and no row is written until that record is accepted.
  (Added 2026-11-13: decision record 0015 is that record for 2.7, so the inventory now sizes this half alone, and if
  this half would pass 64, a further record splits it; decided by the owner.)
  (Added 2026-12-02: the inventory of 2026-12-02, taken on main at 494ef9b before any row, is this half's in its
  sections C, D and E: SSA 1902(e)(14)(L)(i) and (iii) with the preamble on six-month renewals, 6 candidates, 4 if every
  candidate marked "or folds" folds; § 71112's parts, 4, or 2; and SMD 26-001's pages 3 to 13, 34, or 15, and 13 if the
  2 marked "or left out" are left out. That is 44 candidates, 1 preamble, 9 statute and 34 agency guidance, 21 if every
  marked candidate folds, and no new open question. The Done entry records these counts as this half's inventory, and
  decision record 0018 is the further record; decision record 0018.)
- Rows for § 435.560(a) to (d); SSA 1902(e)(14)(L)(i) and (iii), citing GovInfo's text of Public Law 119-21, which
  increment 2.7a stores; and the parts of Public Law 119-21 § 71112 that SMD 26-001's Example 1 relies on: the new SSA
  1902(a)(34)(A), on retroactive coverage for the adult group, the amendment to SSA 1905(a) that matches it, and the
  effective date in § 71112(d). § 435.560(d)(1) is rowed as printed, with a Note that its range, "§§ 435.550 through
  435.562 and 435.564 through 435.563", names a § 435.564 that does not exist. (Added 2026-11-13; decision record
  0015; read in docs/domain/cms-2454-ifc/2026-11094.xml:4035 and docs/domain/sources/cms/smd-26-001.txt:229 to :231
  and :247 to :251.)
  (Added 2026-11-13: what its paragraphs bring in, and how each is handled under decision record 0015. Rows:
  § 435.560, about 12 to 16; SSA 1902(e)(14)(L)(i), 4, and (iii), 1; § 71112's parts named above, 3; and SMD 26-001,
  about 31. Clause (ii) is increment 1's row. Cited in Notes: SSA 1115, 1902(a)(10)(A)(i)(VIII), 1902(e)(16) and
  1903(u)(1), section 5000A of the Internal Revenue Code, and Public Law 119-21 §§ 71102 and 71106. About 51 rows at
  40 words a row and about 55 at 31. Decision record 0015; sizing review 2026-11-13.)
  (Added 2026-12-02: of these, this half writes the rows on SSA 1902(e)(14)(L)(i) and (iii) and § 71112, and the sizing
  mark's (L)(i), 4, (iii), 1, § 71112's parts, 3, and SMD 26-001, about 31, are its share; increment 2.7b-1 writes the
  rows on § 435.560; decision record 0018.)
- Rows for the parts of SMD 26-001 that increment 1's four rows on it do not cover, on pages 3 to 13: who is in the
  adult expansion group, the
  whole-group test for coverage under a waiver and the partial-expansion demonstrations it leaves out (pp. 3 and 4);
  the treatment of other eligibility groups (p. 4); what the six-month renewals mean for community engagement, and the
  federal renewal requirements that still apply (pp. 5 and 6); applicants from 2027-01-01 (p. 6, Example 1); Examples
  2 to 5 (pp. 8 to 10) only where they say more than increment 1's rows on the two paths; households with different
  renewal schedules, movement between eligibility groups at renewal and coordination with other recertifications
  (pp. 10 to 12); application and renewal processing and fair hearing requests (p. 12); and the state plan amendment
  due 2027-03-31 (pp. 12 and 13). Its pages on IT system costs (p. 13) and its closing (p. 14) state no rule a person
  meets and get no rows.
- Its rows in increment 2.7a's topic file, `which-months-and-when-it-starts.md`, and on its review page,
  `docs/review/which-months-and-when-it-starts.md`, with the start-here rows chosen again by decision record 0006's
  rule over both halves' rows, and the topic's item under `## Topics` in `SKILL.md` revised to name them. The skill's
  description gains no words, since "the 2027 renewal changes" is in it already. (Added 2026-11-13; decision record
  0015.)
  (Added 2026-12-02: each of 2.7b-1 and 2.7b-2 adds its own rows there and revises the item to name them, and each
  chooses the start-here rows again by decision record 0006's rule over all of topic 2.7's rows, those of increment 2.7a
  and of each half landed by then; decision record 0018.)
- Rows carrying the subjects of the dangerous findings L2-3, the whole-group test for coverage under a waiver; L2-5,
  10 days' notice and hearing rights when a period shortens or a person moves into a six-month group, and the state
  plan amendment due 2027-03-31; and L3-9, Pub. L. 119-21 sec. 71107, which adds SSA 1902(e)(14)(L) for renewals
  scheduled on or after 2027-01-01, with the individuals SSA 1902(xx)(9)(A)(ii)(II) describes as the only exemption.
  The fix before increment 2.1 corrected the six-month text they concern in place. The Done entry records these rows
  as coverage of that correction and does not list L2-3, L2-5 or L3-9 as applied again.
- Pointers, once its rows carry every claim: in `rule-extract.md`, section 0, "The three-tier status model", with the
  rows of increments 2.1, 2.3 and 2.6 and its own on § 435.556(c); section 6, "Assessing compliance"; subsection 7.6,
  "More frequent verification"; and section 9's "Implementation", "Good faith effort exemption" and "Renewal
  frequency". In `what-matters-most.md`: section 7, "Which months get assessed"; section 12, "The things most often
  gotten wrong", once all 28 entries are rows; section 13, "Known uncertainty", with its per-state dates dropped; and
  "Writing for people, not about the rule". Of that last, item 2 becomes this topic's rows, item 1 is increment 2.6's,
  and item 3 and the caution are rows already, with the caution's rule for copy in `docs/design.md` under "What may
  mean the rule does not apply".
  (Added 2026-11-13: these are pointed here, once the rows of both halves carry their claims, and "its own on
  § 435.556(c)" and "this topic's rows" take in increment 2.7a's; decision record 0015.)
  Of these, `rule-extract.md` section 0 and `what-matters-most.md` section 13 and "Writing for people" also rest on rows
  of increment 2.6a, and section 12 on the 8 entries increment 2.5 rows, and decision record 0017 puts both after this
  increment. So this increment corrects each of the four in place where its rows say otherwise and points none of
  them: increment 2.5 points section 12, and increment 2.6a the other three. (Added 2026-12-01; decision record 0017.)
  (Added 2026-12-02: of these, this half points `rule-extract.md` section 6, "Assessing compliance", whose paragraph on
  a renewal started early quotes the preamble on renewal every 6 months; section 9's "Implementation", whose claims rest
  on § 435.559, § 435.560 and SMD 26-001's paths; section 9's "Renewal frequency"; and `what-matters-most.md` section 7,
  "Which months get assessed", which carries the same paragraph as section 6. Increment 2.7b-1 points subsection 7.6 and
  section 9's "Good faith effort exemption". Of the four corrected in place, this half corrects each where its rows on
  six-month renewals and SMD 26-001 say otherwise; decision record 0018.)
- Corrected in place where its rows say otherwise, and pointed in increment 2.8: `what-matters-most.md` section 1's "may
  not face community engagement until mid-2027", which turns on six-month renewals and SMD 26-001's paths and which
  increment 2.7a's Done entry leaves to 2.7b. (Added 2026-12-02; decision record 0018.)
- reschedule-2027-renewals-to-six-months, the four rows that share its subject, and the open question on 12 months or
  6, which increment 2.7a rechecks, rechecked again against its rows, each given a dated `Corrected:` where a new row
  shows it says more or less than its source. (Added 2026-11-13; decision record 0015.)
- Where one of its rows sets out a new choice between two rows, the pair added to `CHOICE_PAIRS`, as decision record
  0006 has a later topic extend it.
  (Added 2026-12-02: each half for its own rows; decision record 0018.)
- Its rows quote and name in a Note any text of increments 2.5, 2.6a or 2.6b they rely on, as increment 2.7a's do, and
  increments 2.6a and 2.6b recheck the rows that quote their text when they land. (Added 2026-12-01; decision record
  0017.)
- The rows of increment 2.7b-1 that quote in a Note text this half rows, compared with this half's rows on that text,
  any that says something different given a dated `Corrected:` in the same change, and each row compared listed in the
  Done entry. (Added 2026-12-02; decision record 0018.)
- Each row and each open question whose Note gives text this half rows to increment 2.7b, increment 2.7a's on SSA
  1902(e)(14)(L), SMD 26-001 and § 71112 among them, compared with this half's rows on that text in the same way. (Added
  2026-12-02; decision record 0018.)
- L2-4 and L3-11, dangerous, that under SMD 26-001's first path the first check can come in January 2027, which
  increment 2.7a's Done entry records as carried by enrollee-first-checked-at-first-renewal-initiated-on-or-after-start
  and renewal-initiated-when-ex-parte-review-begins, with increment 1's four rows on the paths: rechecked against this
  half's rows on SMD 26-001's pages 7 to 9, and the Done entry gives their disposition. (Added 2026-12-02; decision
  record 0018.)
- Before any row, both dockets checked as decision record 0007 sets out for topic 2.7, which holds § 435.556(a), a
  provision the Massachusetts v. Oz complaint names. Each query has a control, and the Done entry gives each query
  string, its time and what it returned. (Added 2026-12-02; decision record 0018.)

### Deliberately not

A new answer to which of 12 months or 6 governs, which stays an open question for CMS. Which months are checked, and
when the first check comes, which increment 2.7a writes, and Colorado's transition path, a Colorado fact for
increment 4. (Added 2026-11-13: the second sentence; decision record 0015.)
§ 435.560, the preamble's discussion of it and its information collection, SMD 26-006 and the open questions on what it
leaves open, CMS's overview slide deck, the tracker, the multi-state request and the watch item on states' decisions,
which increment 2.7b-1 writes or stores, beyond the words this half's rows quote in a Note. (Added 2026-12-02; decision
record 0018.)

### Why this shape

Six-month renewals set when a person's renewals fall, and so which period 2.7a's rows on § 435.556(a)(2) look back
over, and the good faith effort exemption decides whether the requirement starts in a state on January 1, 2027.
Decision record 0015 gives them a half of their own because SMD 26-001 and the statute bring about 39 rows. (Added
2026-11-13; decision record 0015.)
(Added 2026-12-02: this half's part of the first sentence is six-month renewals, and the second sentence is its reason.
It comes after increment 2.7b-1, which carries decision record 0017's reason, and before increment 2.5; decision record
0018.)

### How you know it worked

- `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) and `/opt/homebrew/bin/python3 -m unittest discover -s
  tests` (3.14.6) both pass, each run as its own command.
- `scripts/check-corpus.py` exits 0 under both and prints its counts.
- `docs/review/which-months-and-when-it-starts.md` exists and the checker compares it.
- The Done entry records the inventory of SMD 26-001 and statute rows, and the count it gave, before the first row.
  (Added 2026-12-02: in this half, the inventory's sections C, D and E and their 44 candidates; decision record 0018.)
- Each ledger finding this increment applies appears once in its Done entry, applied or rejected with a reason.
- A search of `docs/domain/` outside the stored sources and the research records finds each corrected claim's old
  wording only in its dated correction.
- The Done entry lists each paragraph in Delivers with the rows that carry it, or the reason it has none, and each
  claim of each passage pointed in `rule-extract.md` and `what-matters-most.md` with the row that now carries it.
- A fresh agent session is asked: "I'm on Medicaid through the expansion. Will I have to renew every six months now,
  and when does that start for me?" It runs, with no skill named, and a miss is handled, as in increment 2.1. Its
  answer says that for renewals scheduled on or after January 1, 2027, the first day of the first quarter that begins
  after December 31, 2026, a state must renew eligibility once every 6 months for people enrolled in the adult group
  under SSA 1902(a)(10)(A)(i)(VIII), and for people that subclause describes who are enrolled under a waiver that
  gives coverage equivalent to minimum essential coverage to everyone it describes; that this applies in the 50
  States and the District of Columbia, and not to the American Indians and Alaska Natives SSA 1902(xx)(9)(A)(ii)(II)
  describes; that a person whose coverage in the group takes effect on or after January 1, 2027 gets a 6-month
  eligibility period, starting on the date of application or on the first day of that month, as the State plan says;
  and that for a person already enrolled on that date whose renewal is set for 2027, the state either moves that
  renewal earlier, but not before January 1, 2027, to give a period as close to 6 months from their last
  determination as it can, or keeps the date already set and gives a 6-month period at that renewal if they are still
  eligible in the group. When coverage starts, and which path applies and so when the person's first 6-month period
  begins, are labeled Conditional on the state's choices, which it names, with the agency named as the one to ask. It
  cites by identifier the rows on SSA 1902(e)(14)(L)(i) and (iii), increment 1's rows
  six-month-renewals-do-not-apply-to-exempt-american-indians-and-alaska-natives, reschedule-2027-renewals-to-six-months
  and keep-scheduled-2027-renewals, and the row on SMD 26-001's applicants from 2027-01-01, and says which skills it
  loaded. (Added 2026-11-13; decision record 0015; read in docs/domain/sources/cms/smd-26-001.txt:224 to :228 and
  :289 to :308.)
- The Done entry records the docket check of decision record 0007 made before the first row, each query with its
  control, its time and what it returned. (Added 2026-12-02; decision record 0018.)

### Needs from you

The owner's go before it starts, and the owner's acceptance of a further decision record if the inventory shows this
half would pass 64 rows. (Added 2026-11-13; decision record 0015.) (Added 2026-12-02: the acceptance is met by decision
record 0018, which the owner accepted on 2026-12-02 and which splits 2.7b into 2.7b-1 and 2.7b-2; decided by the owner.)
Nothing else, unless GovInfo refuses automated requests, in which case a copy downloaded in a browser. (Added
2026-12-02; decision record 0018.)

### Done, 2026-12-04

For the owner, a reading route. This increment's 30 rows are the new topic "Renewals every 6 months, from 2027", the
last `##` heading of `docs/domain/community-engagement-extract.md` (line 11599). Decision record 0019, which the owner
accepted on 2026-12-03, gave them that topic because the topic file they were first written into reached 788 of its 800
lines (decision record 0016) and the review's fixes would have passed 800. The topic holds the statute's renewals every
6 months, SSA 1902(e)(14)(L), how far back coverage reaches for applications from 2027 under Public Law 119-21 § 71112,
and what CMS's letter SMD 26-001 says of renewals in 2027. Its skill file is
`.kiro/skills/medicaid-community-engagement/references/renewals-every-6-months.md` and its review page
`docs/review/renewals-every-6-months.md`. Line numbers below are the working tree's at about 20:35 UTC on 2026-12-04, by
`grep -n`.

The rows where a wrong answer costs a person most:

- Who the statute renews every 6 months: six-month-redeterminations-scheduled-from-first-quarter-after-2026 (line
  11601), six-month-redeterminations-for-adult-group-enrollees (11645),
  six-month-redeterminations-for-adult-group-under-whole-group-waiver (11670),
  six-month-redeterminations-apply-in-the-50-states-and-dc (11732) and the preamble's
  most-subject-to-community-engagement-also-renewed-every-6-months (11755). A person told renewals stay yearly may not
  answer one 6 months on. The topic file sets the statute's 6 months beside the 12 of 42 CFR 435.916(a)(1) and picks no
  side; whichever governs, a renewal form or notice is answered by the date printed on it (R4-6).
- Who SMD 26-001 renews every 6 months, and who not: six-month-renewals-for-almost-all-in-state-plan-adult-group
  (12016), six-month-renewals-under-demonstration-covering-whole-adult-group (12055),
  no-six-month-renewals-where-adult-group-not-wholly-covered (12106), other-groups-keep-renewals-every-12-months (12209)
  and six-month-renewals-whether-or-not-subject-to-community-engagement (12258). The waiver group's whole-group test, as
  rulings 5 and 6 left it: whether to cover the people SSA 1902(a)(10)(A)(i)(VIII) describes under a waiver or
  demonstration, and all of them or only some, is the State's election, as footnote 7 says (`smd-26-001.txt:118` and
  `:119`); whether the coverage is equivalent to minimum essential coverage, under the Secretary's standards, is a fact
  of the waiver. R1-2's fix had made all of it a fact; the Opus fix check found footnote 7 says otherwise (FC-O-1). Left
  out: the exempt American Indians and Alaska Natives (increment 1's
  six-month-renewals-do-not-apply-to-exempt-american-indians-and-alaska-natives, 1469), partial expansions and other
  groups, who keep 12 months.
- Renewals scheduled from January 1, 2027: six-month-renewals-begin-with-renewals-scheduled-from-january-1-2027 (12151)
  and scheduled-means-when-the-state-initiates-the-renewal (12505), the letter's "scheduled" kept apart from 2.7a's
  renewal-initiated-when-ex-parte-review-begins. For a renewal initiated before January 1, 2027 and completed after it
  the letter speaks both ways, and both Notes now name the new question and take no side (R4-1, ruling 3); the first
  gives the reach of the hold harmless period and the exemption in their sources' words, neither naming SSA
  1902(e)(14)(L) (R4-2).
- Applicants from 2027: applicants-from-2027-get-6-month-eligibility-period-from-effective-date (12437), the row the
  plan's fresh-session question names, a 6-month period from the effective date, retroactive months not counted.
- Renewals already set for 2027: increment 1's reschedule-2027-renewals-to-six-months (1524) and
  keep-scheduled-2027-renewals (1593), with first-path-6-month-period-granted-from-date-eligibility-is-renewed (12574)
  and second-path-next-renewal-scheduled-6-months-after-new-period-begins (12628). The first path's earliest date is
  January 1, 2027, and CMS says in practice January 4, the first business day (`smd-26-001.txt:299`, `:301` to `:303`).
  A fresh run read January 4 as the legal earliest from the skill's one-clause wording (R5-1); the notices topic file's
  item, `what-matters-most.md:109` and the first-path Note now say it in two parts (rulings 7 and 8).
- How far back coverage reaches, § 71112: adult-group-retroactive-coverage-from-month-before-application (11817),
  others-retroactive-coverage-from-second-month-before-application (11870),
  medical-assistance-defined-with-shortened-retroactive-months (11920) and
  section-71112-applies-to-applications-from-first-quarter-after-2026 (11967), whose Note now gives a reason that
  reaches § 71112(c) (R1-4 with R4-7).
- A renewal's steps and its end: renewal-begins-ex-parte-then-form-with-30-days-to-return (12346) and
  renewal-completed-by-end-of-eligibility-period (12386), whose Note states its reading, labeled an inference, that
  coverage continues until the State determines the person ineligible (R4-3).
- Households and moves: household-members-keep-individual-eligibility-periods-at-renewal (12682), now naming the
  question on 12 months or 6 (R1-3), all-bases-considered-at-renewal-and-new-group-period-applies (12740),
  move-from-12-month-to-6-month-group-needs-advance-notice (12789) and
  postpartum-move-to-adult-group-notice-before-effective-date-then-6-months (12830).
- state-plan-amendment-for-six-month-renewals-by-march-31-2027 (12987), whose Note now says, as its reading, that
  neither source makes the renewals wait for the amendment (R4-4); and increment 1's
  first-path-period-not-shorter-than-six-months (1655), corrected with the other two path rows (R1-N1).

The open questions, in `docs/domain/open-questions.md`, 57 by its `### ` headings against 54 on main. Three are new,
each "Who can answer: CMS":

- "Under SMD 26-001's first transition path, on what date does the new 6-month eligibility period begin for a person
  whose 12-month period began more than 6 months before January 1, 2027?" (line 1497), from the build.
- "From 2027, how far back does Medicaid reach for a person described in SSA 1902(a)(10)(A)(i)(VIII) who is enrolled
  under a section 1115 demonstration: the month before the month of application, or the second month before?" (1544),
  from the build, kept by ruling 1 with its reason reworded.
- "For a person in the adult expansion group whose renewal is initiated before January 1, 2027 and completed on or after
  it, is the new eligibility period 6 months or 12?" (1587), added by the fix loop under ruling 3.

Five that main holds changed and stay open: "For the adult expansion group from 2027, which governs how often
eligibility is renewed: the regulation's 12 months or the statute's 6?" (269); "For an applicant from 2027, which
governs how far back eligibility reaches: ..." (1011); "Is community engagement assessed for a month of retroactive
eligibility, and on which months?" (1072); "Must a state publish which SMD 26-001 transition path it took?" (140); and
"How long does a person whose denial or disenrollment was suspended in the hold harmless period stay enrolled?" (1264).

The start-here rows. The new topic has 12 and topic 2.7 keeps 2.7a's 7, by `len(START_HERE[...])`, with no repeat in
either. The 12 are the rows carrying L2-3, L2-5 and L3-9, chosen by decision record 0006's rule as written (decision
D9): six-month-redeterminations-scheduled-from-first-quarter-after-2026,
six-month-redeterminations-for-adult-group-enrollees,
six-month-redeterminations-for-adult-group-under-whole-group-waiver,
six-month-redeterminations-apply-in-the-50-states-and-dc,
most-subject-to-community-engagement-also-renewed-every-6-months,
six-month-renewals-under-demonstration-covering-whole-adult-group,
no-six-month-renewals-where-adult-group-not-wholly-covered,
six-month-renewals-begin-with-renewals-scheduled-from-january-1-2027, other-groups-keep-renewals-every-12-months,
move-from-12-month-to-6-month-group-needs-advance-notice,
postpartum-move-to-adult-group-notice-before-effective-date-then-6-months and
state-plan-amendment-for-six-month-renewals-by-march-31-2027.

After the checks come the watch list and dockets, the source stored, the ledger findings, Delivers paragraph by
paragraph with decision record 0019's move, the passages pointed and corrected, the inherited rows, the deviations, what
is still unverified, the judgment calls by step, the owner's calls, and the review.

Built on the branch `corpus-2.7b-2-six-month-renewals`, created from main at 9ceb4be at 23:11:43 UTC on 2026-12-02 by
its reflog, after increment 2.7b-1 (9ceb4be, committed 22:50:26 UTC). The inventory ran on main at 494ef9b, 15:43 to
16:06 UTC on 2026-12-02, for 2.7b whole, and changed no tracked file. The build ran as 14 checklist items from 23:12:39
UTC on 2026-12-02 to about 01:17 UTC on 2026-12-03, each after `git branch --show-current` printed the branch, each
loading medicaid-community-engagement and project-docs by its own note, none committing. The review, the fix loop, two
fix checks and the hand fixes followed, from 01:32 UTC on 2026-12-03 to about 20:29 UTC on 2026-12-04, and are recorded
at the end of this entry.

Against "How you know it worked", as observed:

- Tests. After the hand fixes, `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) gave "Ran 386 tests in
  302.305s", OK, and `/opt/homebrew/bin/python3 -m unittest discover -s tests` (3.14.6) "Ran 386 tests in 371.708s", OK,
  each its own command with its own log. The fix loop's last item gave 386 OK under both (291.1 s and 356.3 s) and the
  build 386 OK under both (180.0 s and 248.1 s). `tests/` holds 386 `def test` lines, as on main; this increment changed
  no test and no checker code, and of the generator only the data in `scripts/review_pages/constants.py`.
- The checker. After the hand fixes, `scripts/check-corpus.py` under `/usr/bin/python3` and under
  `/opt/homebrew/bin/python3` each printed "Checked 409 rows (0 say Verified: no, 0 verified by a person), 123 sources,
  10 state facts (2 marked not published), 0 warnings, 409 skill items." and exited 0, after `/usr/bin/python3
  scripts/build-review-pages.py` printed "Wrote 10 review pages in docs/review/." Main prints 379 rows, 122 sources and
  379 skill items. The orchestrator then added three lines to `SKILL.md`'s Taylor v. Kennedy watch item at about 20:29
  UTC, rebuilt the pages and ran the checker, which exited 0. During the build the checker exited 1 under both from the
  first rows item to the open-questions item, each problem a row with no rule item yet (9, 18 and 22, then 30 in each of
  three items), and 0 from the skill item on.
- The review pages. `docs/review/which-months-and-when-it-starts.md` exists, 725 lines by `wc -l` as on main, and
  `docs/review/renewals-every-6-months.md` is new, 368 lines; the checker compares every page with what the script
  makes. The plan names only the first page, since decision record 0019 came after it (a deviation, below). The fix
  loop's last item ran the script twice and the second run left every page byte for byte as the first, by `shasum`.
- The inventory, each ledger finding, the old-wording search, Delivers paragraph by paragraph, the pointed passages
  claim by claim, and the docket check before the first row: each below.
- Widths and dashes, by the fix loop's `summary-widths.py` over `git diff HEAD -U0`'s 2242 changed tracked lines and the
  1044 lines of new files: no line over 120 by Python `len` outside the kinds the review brief excepts (Source lines,
  169 in the extract and 17 in `open-questions.md`; 3 open-question headings and their 3 on the page; 4 of manifest
  JSON; `state-options.md:306` and `:307`, table rows; 115 in the stored 5000A copy; 153 on generated pages). One em
  dash, on `state-options.md:307`, inside main's quoted words of a mark of 2026-10-23. The hand fixes checked their own
  127 changed lines: none over 120, none with a dash. The build's 2395 of 3344 lines over 120 in
  `govinfo/42-usc-1396a-2024-edition-2026-11-13.html` came from its `widths.py`, and report 6 recounted it (R6-6).
- Headings, by `summary-headings.py`: the extract's 417 and `open-questions.md`'s 58 each have one blank line on each
  side. The two topic files have none around any heading (13 and 8), main's form for topic 2.7; no item changed it.
- Quotes, by the fix loop's copy of the build's `checks/quotes2.py` (R6-4: the copy finds `quotes.py` by absolute path
  and changes to the repository root; run from `/tmp`), over every Note and Corrected field new or changed against
  `HEAD`: 71 on one cited line byte for byte, 39 across adjacent lines with whitespace joined, 39 open-question titles
  each a heading, 12 old words of marks in main's text, and 28 changed Source lines in `open-questions.md` byte for
  byte. The 32 it could not pair were each found by a second script and a reading: on the cited line under another path,
  a single word of it, a heading of `docs/design.md`, section 12's error, eCFR's misspelling "eligiblity", or a mark's
  old words in main's text. None is a miss.
- Titles, by `summary-titles.py`: of 245 quoted question strings in the 14 tracked files changed or added, 220 are
  headings and 25 are not live titles (the plan's fresh-session prompts and the like, each classed by reading). Every
  `ORIENTATION_QUESTIONS` entry is a heading.
- No added line cites the June 3 printing for § 435.557 or § 435.558 (`2026-11094.xml:3808` to `:3993`), and each of the
  8 stored-source paths on added lines has a manifest entry, by the build's searches.

The fresh-session test, the plan's question with no skill named: "I'm on Medicaid through the expansion. Will I have to
renew every six months now, and when does that start for me?" The orchestrator ran it four times, each an
`agent://wf-coder` step at effort high whose prompt was only the question, and read each log. No run was context-free:
each run's first user record carried the orchestrator session's opening messages, which name its scratch files. No run
read or opened anything under `.agents/`. Each run named its skills; both runs before the review and Sol's after it
loaded hhs-benefits and medicaid-community-engagement unprompted.

- Before the review (tree 8afed4ce706c08c8 before and after, 01:19:37 and 01:20:26 UTC on 2026-12-03), GPT-5.6 Sol (21
  seconds, 8 rows cited) met the adult group whether or not the requirement applies, the exempt Indians, renewals
  scheduled from January 1, 2027, both paths and the date printed on the notice. It missed the waiver group and its
  test, the 50 States and the District of Columbia, applicants from 2027 and their row, and the first path's period as
  close to 6 months as it can; it added "CMS instructs states to implement the six-month schedule" and labeled the rule
  itself Conditional, where the plan keeps that label for when coverage starts and which path applies.
- Before the review, Claude Opus 5.5 (59 seconds, 18 rows) met every element of the plan's answer. Beyond its sources,
  it opened "Probably yes", an estimate before its labels, wrote "no earlier than January 4, 2027" (R5-1), and named
  Colorado unasked.
- After the fixes (tree e49657e30c9e9566 before and after, 20:29:13 and 20:30:22 UTC on 2026-12-04, the rows in the new
  topic), Sol (22 seconds, 6 rows) gave the first path "no earlier than January 1, 2027" with no January 4, and missed
  what it missed before, and the new question on a renewal that straddles January 1, 2027; it again added "CMS has
  instructed states to implement the 6-month schedule" and labeled the rule Conditional on the person's group.
- After the fixes, Opus (51 seconds, 22 rows, two open questions named by title) met every element, gave January 1 and
  January 4 apart, and said neither the hold harmless period nor the exemption clearly delays 6-month renewals. Beyond
  its sources, it opened "Most likely yes" and named Colorado unasked.

R5-1's fix reached both runs after it. The skill was not tuned to Sol's misses, under the plan's standing call to record
them. The plan's expected answer names rows now in the new topic (a deviation, below), and a context-free run in a chat
the owner opens is his call 6.

The docket check and the watch list, under decision records 0007 and 0018, which apply them to topic 2.7 because it
holds 42 CFR 435.556(a), a provision the Massachusetts v. Oz complaint names. Before the first row: the check of
2026-12-02 from 21:53:25 to 22:03:09 UTC, run on the branch `corpus-2.7b-1-good-faith-and-hold-harmless` and recorded
query by query in 2.7b-1's Done entry, in the paragraph that begins "The docket check and the watch list", stands for
this increment. Its watch item ran at 23:12:39 UTC on 2026-12-02, by `date -u`, no later than 2026-12-03T09:53Z, 12
hours after that check began, so it ran no query. That check found no entry after 151 in Massachusetts v. Oz and none
after 83 in Taylor v. Kennedy, each with its control; no appellate docket for either; nothing on medicaid.gov's
community engagement page after 11/13/2026; nothing new in the Federal Register from CMS, the Food and Nutrition Service
(`food-and-nutrition-administration`) or the IRS (`internal-revenue-service`); HCPF's pages dated 2026-11-18; and the
tracker's table at version 3.

Before this entry, the orchestrator's check of 2026-12-04 from 20:08:19 to 20:26:41 UTC, on this branch, repeating every
query of the earlier check with the same controls. Dockets through `.agents/docket-check/recap.py`, which calls
CourtListener's search API, `https://www.courtlistener.com/api/rest/v4/search/`, with result type `rd` for entries and
`r` for dockets. A query that timed out was waited out 30 seconds and run again before it was read.

- Massachusetts v. Oz, D. Mass. 1:26-cv-12962, docket_id 73546826: `docket_id:73546826 AND entry_number:[152 TO 999]`
  (20:08:46Z) none; `docket_id:73546826 AND entry_date_filed:[2026-11-07 TO *]` (timed out 20:09:29Z, again 20:12:21Z)
  none; controls `entry_number:[149 TO 151]` (20:10:29Z), 151, 150 (setting the redacted transcript deadline for
  12/7/2026) and 149, the judgment of 2026-10-29, and `entry_date_filed:[2026-11-06 TO *]` (timed out 20:10:46Z, again
  20:12:26Z), 151, 150 and an unnumbered notice of 2026-11-06, as on 2026-12-02.
- Taylor v. Kennedy, Jr., D. Md. 1:26-cv-03705, docket_id 74813673: `docket_id:74813673 AND entry_number:[84 TO 999]`
  (20:13:26Z) one, entry 84, filed 2026-12-02, "Reply to Response to Motion", not available in RECAP, no page count and
  no long description; `docket_id:74813673 AND entry_date_filed:[2026-11-18 TO *]` (20:14:07Z) entry 84 only; controls
  `entry_number:[82 TO 83]` (20:14:35Z), 83, the plaintiffs' reply of 2026-11-17, and 82, an order of 2026-11-12, and
  `entry_date_filed:[2026-11-17 TO *]` (timed out 20:14:49Z, again 20:16:20Z), 84 and 83. The public feed,
  `https://www.courtlistener.com/feed/search/?type=r&q=docket_id:74813673 AND entry_number:84` (timed out 20:16:58Z,
  again 20:18:33Z, 200, 1,045 bytes): entry 84 with an empty description.
- Appeals, type `r`: `court_id:ca1 AND caseName:(Massachusetts AND Oz)` (20:19:25Z) 0; `court_id:ca1 AND
  caseName:(Taylor AND Kennedy)` (timed out 20:19:38Z, again 20:21:08Z) 0; `court_id:ca4 AND caseName:(Taylor AND
  Kennedy)` (20:21:13Z) 1, No. 23-2298 of 2023-12-20, as on 2026-12-02, taken by its date to be another case. Controls:
  `court_id:ca1 AND dateFiled:[2026-11-14 TO *]` (20:21:53Z) 14, as before, neither case; `court_id:mad AND
  caseName:(Massachusetts AND Oz)` (20:22:30Z) 1, docket 73546826; `court_id:ca1 AND caseName:(Massachusetts)`
  (20:22:44Z) 53, as before; `court_id:ca4 AND dateFiled:[2026-11-14 TO *]` (20:23:00Z) 17, against 13, neither case.
- medicaid.gov, by `curl -sS --fail -L --http2 --compressed` with the `smd-26-006.pdf` entry's headers: the community
  engagement page (20:23:39Z), 200, 18,295 bytes, latest "(Posted 11/13/2026)", SMD 26-006, none of "six", "6-month",
  "26-001", "good faith", "mitigation" or "suspend"; the outreach materials page at the address report 6 found working
  (R6-10), 200, 16,569 bytes, no date, none of those words.
- The Federal Register API, `https://www.federalregister.gov/api/v1/documents.json?per_page=100&order=newest`, from
  2026-12-02: CMS (`centers-for-medicare-medicaid-services`, 20:24:28Z) 0, control from 2026-11-10 17; the Food and
  Nutrition Service (20:24:29Z) 1, 2026-24643, a child nutrition proposed rule, control 11; the IRS (20:24:30Z) 0,
  control 17; `"community engagement" medicaid` (20:24:30Z) 0, control from 2026-11-01 4; every agency (20:24:31Z) 298.
  Public inspection (20:24:40Z): 102 documents, one from CMS, 2026-24756, an information collection notice whose raw
  text (20:24:52Z) names none of community engagement, good faith, hold harmless, redetermination or renewal.
- HCPF's two pages (20:25:26Z and 20:25:27Z): 200, both dated November 18, 2026, both naming renewals every 6 months,
  whether newly cannot be told with no earlier copy stored; neither names the hold harmless period, a State's good faith
  exemption, the Medical Services Board or 8.100. eCFR (20:26:04Z to 20:26:05Z): parts 431 and 435 last amended
  2026-07-31. 10 CCR 2505-10 8.000 (20:26:03Z): current version 11/14/2026, unchanged. The CCF tracker (20:26:15Z):
  byte-identical by `cmp` to the stored index, version 3; `/iaZrT/4/` 404 (20:26:20Z).

Changed since 2026-12-02: Taylor v. Kennedy's entry 84, filed 2026-12-02, "Reply to Response to Motion". RECAP gives no
filer and no long description. That it is the government's reply on its cross-motion, entry 74, the last brief the
briefing order of 2026-10-14 (entry 28) set for that day, is an inference from its date, not read in the entry. A brief
is no stop. Nothing else: no entry after 151 in Massachusetts v. Oz, no notice of appeal, no motion under Rule 59(e) or
another that Federal Rule of Appellate Procedure 4(a)(4)(A) lists, no request to stay, no order on a challenged
provision, no appellate docket, no new CMS guidance or Federal Register document on the watch list. RECAP has run 2 to 9
days behind the court's docket in this run's checks, so the absence of an entry filed after about 2026-11-25 settles
nothing. The orchestrator added a dated line to `SKILL.md`'s Taylor v. Kennedy watch item (line 164): "On 2026-12-04
RECAP held entry 84, filed 2026-12-02, "Reply to Response to Motion", on the day the last brief was due; that it is that
brief is an inference from its date and entry 28's order, since RECAP gives no filer. No order on a challenged
provision. (Added 2026-12-04; RECAP docket check of 2026-12-04, not stored.)"

No dated item of the watch list came due between 2026-12-02T22:03Z and 2026-12-04T20:26Z. The next are 2026-12-07 (the
redacted transcript in Massachusetts v. Oz), 2026-12-10 (comments close on SNAP's proposed rules), 2026-12-11 (notice to
CMS of the hold harmless period), about 2026-12-16 (the earliest start of the Federal Student Aid matching program, 30
days after 2026-11-16, by the watch item's count) and 2026-12-28 (the time to appeal Massachusetts v. Oz).

The watch list, changed by the build's skill item, each addition dated:

- The item for 2026-12-11, on SMD 26-006: rows also
  six-month-renewals-begin-with-renewals-scheduled-from-january-1-2027,
  applicants-from-2027-get-6-month-eligibility-period-from-effective-date and
  renewal-completed-by-end-of-eligibility-period, whose Notes read the letter, labeled an inference (`smd-26-006.txt:76`
  to `:78`). Report 3 said the item claims a row's Note reads lines it does not (R3-5); the log rejected it, the Note
  reading lines the question quotes.
- A new item for 2027-03-31, after the item for 2027-04-29 (decision D8): the State plan amendment date
  (`smd-26-001.txt:492` to `:497`); the event a State submits it or CMS approves it, Colorado above all, CMS releases
  the MACPro reviewable unit or says more, or the date passes; the rows
  state-plan-amendment-for-six-month-renewals-by-march-31-2027 and increment 1's reschedule-2027-renewals-to-six-months,
  keep-scheduled-2027-renewals, first-path-period-not-shorter-than-six-months and
  shortened-renewal-period-needs-advance-notice. The move made "in the topic on which months are checked" "in the topic
  on renewals every 6 months" here and in the next item.
- The item on a final rule or a further correction notice: rows also
  most-subject-to-community-engagement-also-renewed-every-6-months, every row whose Note names the open question on 12
  months or 6, and renewal-completed-by-end-of-eligibility-period (`2026-11094.xml:4237` and `:2097`).
- The item on a CMS model notice or further CMS guidance (decision D8): guidance or rulemaking that reconciles 42 CFR
  435.916(a)(1) with SSA 1902(e)(14)(L) or revises SMD 26-001, the guidance on § 71112 footnote 16 expects
  (`smd-26-001.txt:250` and `:251`) and future guidance on community engagement and renewals (`:176` and `:177`); this
  increment's 30 rows, each of whose Recheck names such guidance; and the open questions on 12 months or 6, on how far
  back eligibility reaches, on a demonstration enrollee, on retroactive months, on the first path's new period and,
  added by the fix loop under ruling 3, on a renewal initiated before January 1, 2027 and completed after it.

The check before the commit is that of 2026-12-04 20:08 to 20:26 UTC, the same day: Taylor v. Kennedy's entry 84, a
brief, the only new entry; no entry after 151 in Massachusetts v. Oz; no appellate docket for either, each with its
control; nothing posted on medicaid.gov's community engagement page after 11/13/2026; nothing new in the Federal
Register from CMS or the IRS, and from SNAP's agency only a child nutrition proposed rule; HCPF's pages still dated
2026-11-18; and the tracker's table still version 3.

The source stored: 1 new entry in `docs/domain/sources/MANIFEST.json`, 123 by Python's `len` of its `sources` list
against 122 on main, in path order and in the shape of the other `govinfo/` entries; `docs/domain/sources/** -text` in
`.gitattributes` covers it.

- `docs/domain/sources/govinfo/26-usc-5000a-2024-edition-2026-12-02.html`, 26 U.S.C. 5000A from GovInfo's 2024 United
  States Code, current through 2025-01-06 by its own comment. 37,868 bytes; `wc -l` gives 260 lines and Python's
  `split('\n')` 261, since the file ends without a newline (R6-5). Fetched at 2026-12-02T23:14:33Z from
  `https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleD-chap48-sec5000A.htm`,
  found through GovInfo's link service,
  `https://www.govinfo.gov/link/uscode/26/5000A?type=usc&year=2024&link-type=html`, which redirected once to it at
  23:14:03Z with the same bytes. The manifest entry records the `curl` command, the size and the SHA-256. The 2025
  edition's address, which the manifest note gives as "the same address with 2025 for 2024", redirected once to
  `https://www.govinfo.gov/error` at 23:14:33Z, so the 2024 edition is the latest GovInfo serves (R6-8). Stored under
  decision record 0015's second exception and decision D1, since the whole-group waiver row's Note quotes subsection
  (f)(1)(A) (lines 128 and 131). Report 6 refetched it in a clone: the same bytes. `USC_PART` in `constants.py` reads
  "5000A" as 5000, and no row's Citation names 5000A, so nothing links wrong today; a later row that cites it widens the
  pattern (R2-3).
- 42 U.S.C. 1396b (SSA 1903) is not stored, since no Note quotes 1903(u)(1)'s words; decision D1 stores a provision only
  when a Note quotes it. Named only, labeled not stored: SSA 1904, the CMCS bulletins and FAQs SMD 26-001's footnotes
  cite, 42 CFR 435.916 as of 2023 (given in the letter's words and said to be the letter's), 42 CFR 435.911, 435.917,
  435.918, 435.930(b) and 431.201, and the section 1115 demonstrations' terms.
- No link changed (decision D2): every Citation form these rows carry already links, and "SSA 1905(a)" stays text, as
  "SSA 1905(i)" does.

The ledger findings, `docs/domain/research/2026-10-16-policy/ledger.md`, 253 lines and unchanged on the branch. The
search, repeatable from the repository root: `git grep --untracked -i -F -c` with one `-e` for each of 36 strings,
"435.560", "good faith", "good-faith", "GFE", "(xx)(11)", "exemption", "1902(e)(14)", "71107", "71112", "six-month",
"six month", "6-month", "6 month", "12-month", "12 month", "renew", "redetermin", "26-001", "26-006", "hold harmless",
"hold-harmless", "retro", "1115", "waiver", "partial", "minimum essential", "household", "state plan amendment", "SPA",
"March 31", "2027-03-31", "deck", "2026", "2027", "lookback" and "look-back", then `--` and the ledger's path. It
printed 114 at the inventory, at 01:04:32 UTC on 2026-12-03 after the build's last edit, and at 20:35:17 UTC on
2026-12-04 for this entry. The build's script found the 114 line numbers of the same search with `-n` equal to the
inventory's mapping, none missing and none extra. "SPA" matches "space" too, case-insensitive. Every hit, as built:

- Recorded as coverage of the fix before increment 2.1, not applied again:
  - `:44` L2-3, Dangerous, the whole-group test, partial expansions out:
    six-month-redeterminations-for-adult-group-under-whole-group-waiver,
    six-month-renewals-under-demonstration-covering-whole-adult-group (whose Note names `ledger.md:44`),
    no-six-month-renewals-where-adult-group-not-wholly-covered and other-groups-keep-renewals-every-12-months, all four
    rows now.
  - `:86` L2-5, Dangerous, 10 days' notice and hearing rights when a period shortens or a person moves into a 6-month
    group, and the State plan amendment by 2027-03-31: move-from-12-month-to-6-month-group-needs-advance-notice,
    postpartum-move-to-adult-group-notice-before-effective-date-then-6-months,
    state-plan-amendment-for-six-month-renewals-by-march-31-2027 and increment 1's
    shortened-renewal-period-needs-advance-notice.
  - `:97` L3-9, Dangerous, § 71107 adds (L) for renewals scheduled on or after 2027-01-01, the exempt American Indians
    and Alaska Natives its only exemption: six-month-redeterminations-scheduled-from-first-quarter-after-2026,
    six-month-redeterminations-for-adult-group-enrollees,
    six-month-redeterminations-for-adult-group-under-whole-group-waiver,
    six-month-redeterminations-apply-in-the-50-states-and-dc, increment 1's
    six-month-renewals-do-not-apply-to-exempt-american-indians-and-alaska-natives, and, naming the same exemption,
    most-subject-to-community-engagement-also-renewed-every-6-months and
    six-month-renewals-begin-with-renewals-scheduled-from-january-1-2027.
  - `:163`, `:175` and `:180`, the fix lists for `rule-extract.md` and `state-options.md` on § 71107 and SMD 26-001, and
    `:176`, `what-matters-most.md`'s first review in January 2027 under the first path: coverage by the rows above,
    increment 1's path rows and 2.7a's rows.
- `:85` L2-4 and L3-11, Dangerous, the first path pulls 2027 renewals earlier, never before 2027-01-01, in practice
  2027-01-04, and the first check can then come in January 2027: rechecked against SMD 26-001's lines 165 to 177, 257 to
  363 and 379 to 401 and carried. reschedule-2027-renewals-to-six-months carries the date (`smd-26-001.txt:299`, `:303`)
  and its Examples 2 and 4 of January 4, 2027 (`:338`, `:357` to `:359`), its link to a first check in January 2027
  labeled "Inferred from two sources read together" (§ 435.559(c) and (b), `2026-11094.xml:3998`, `:3997`);
  keep-scheduled-2027-renewals the second path; scheduled-means-when-the-state-initiates-the-renewal the letter's
  "scheduled"; first-path-6-month-period-granted-from-date-eligibility-is-renewed Example 2, saying nothing of whether
  the requirement is checked then; second-path-next-renewal-scheduled-6-months-after-new-period-begins Example 5's May
  3, 2027; 2.7a's enrollee-first-checked-at-first-renewal-initiated-on-or-after-start and
  renewal-initiated-when-ex-parte-review-begins the first check. The review corrected how the earliest date is said
  (R5-1, rulings 7 and 8), the Rule of reschedule-2027-renewals-to-six-months already giving "the first business day of
  the year". Lines 397 to 401, a State's workload in January 2027, get no row.
- `:50` L3-10, Neither, no reconciling rulemaking and SMD 26-001 used instead: the E rows; the open question on 12
  months or 6; the corrections of "Treat 6 months as operative" below.
- `:84` L2-2, SMD 26-001 is the six-month guidance: the E rows.
- `:115` L5-9, Dangerous, retroactive requests reviewed for the month before: the open question on retroactive months
  and 2.7a's eligibility-effective-up-to-third-month-before-application, a start-here row, as 2.7a's Done entry records.
  The four § 71112 rows name the question and are not start-here rows for it.
- `:89` L2-11, Dangerous, 13 demonstration populations: increment 2.1's
  cms-identified-13-demonstration-populations-in-8-states, which E3's Note names, saying the list is about community
  engagement, not the second group of SMD 26-001's page 3.
- `:229`, research question 10, which section 1115 populations pass the whole-group test: E3's Note names it as CMS's
  determination of a demonstration and other States' facts, and raises no question (the inventory's call 15, kept).
- `:51` L3-12, a blueprint on "from 12 months to 6" and `HR1-Impact-Summary.md:242` on excluded populations: the clause
  (ii) row and six-month-redeterminations-scheduled-from-first-quarter-after-2026. The build's draft and the inventory
  called the blueprint outside `docs/domain/`, which is untrue (R6-2): it is tracked at
  `docs/domain/medicaid-work-requirements-cfa-service-blueprint.md`, and its line 277 says the expansion adults' period
  "has changed from 12 months to 6 months" from January 1, 2027, as settled, where the open question on 12 months or 6
  leaves it open and no-six-month-renewals-where-adult-group-not-wholly-covered narrows it. It is left unmarked for
  increment 3, which moves the blueprints to `docs/domain/prior-art/` with a dated correction of each error, as
  increments 2.4 and 2.7a left it.
- `:182` L4-5 and L5-3, the second path as default and Colorado's draft: increment 1's path rows and Colorado's facts,
  increment 4's.
- `:201`, `:203` and `:206`, source lists: the statute rows cite GovInfo's stored law, and the open question on 12
  months or 6 now does too (decision D13). `:235`, question 16, months lived in 2026 at renewals early in 2027: 2.7a's.
- `:52` L4-8, `:103` L4-14, `:104` L4-15, `:112` L5-2, `:113` L5-3 and `:117` L5-16 and L6-11: other States' facts, or
  Colorado's for increment 4; nothing here.
- On 2.7b-1's subjects, recorded in its Done entry: `:90` L2-12, `:98` L3-16, `:99` L3-17 and `:125` L6-12.
- On other increments' subjects, each hit only through "2026", "2027", "renew", "SPA", "household", "deck", "waiver",
  "partial", "exemption", "12 month" or "12-month", nothing here: methods and source lists, `:1`, `:3`, `:8`, `:10`,
  `:11`, `:18`, `:187`, `:195`, `:199`, `:200`, `:202`, `:204`, `:205`, `:208`, `:209`, `:210`, `:214`, `:216`, `:242`,
  `:244` and `:251`; litigation and the watch list (2.2), `:43`, `:48`, `:49`, `:83`, `:96`, `:135`, `:165` and `:233`;
  notices and renewal mechanics (increment 1), `:40`, `:120`, `:121`, `:122`, `:124`, `:138`, `:139`, `:150`, `:160` and
  `:221`; who it applies to (2.1), `:62`, `:63`, `:70`, `:91`, `:92`, `:126`, `:140`, `:141`, `:149`, `:220` and `:223`;
  frailty and verification (2.2, 2.6a, 2.6b), `:56`, `:57`, `:66`, `:88`, `:95`, `:109`, `:169` and `:231`; months and
  checks (2.7a), `:58`, `:67`, `:76`, `:101`, `:167`, `:222`, `:227`, `:234` and `:151`; income and household (2.5),
  `:71` and `:107`; the ex parte share (2.6b), `:69` and `:161`; the premium tax credit (increment 1), `:82`; Colorado
  (increment 4), `:60`, `:61`, `:100`, `:111` and `:119`; the tracker, `:45`, `:46`, `:73`, `:75` and `:183`; Georgia,
  `:102` and `:230`; and other States' lookbacks, `:184`.

That is 114 lines. No ledger finding was rejected. `what-matters-most.md` section 12 (lines 741 to 778), 28 entries by
`awk` over its table rows: none is on six-month renewals, § 71112 or SMD 26-001, by a `grep` of the 28 for renew,
6-month, six, 71112, 26-001, retro, waiver, postpartum and month. Two reach this increment's rows and neither is applied
again: "Postpartum is 60 days", carried by postpartum-period-runs-from-the-end-of-pregnancy (2.1), which the postpartum
row's Note quotes with its correction; and "A State can get an 1115 waiver from this", carried by
no-waiver-of-community-engagement (2.1), since the waivers this increment names are waivers of the State plan that give
coverage and footnote 22's good faith waivers on eligibility-related disallowances, neither a waiver of the requirement.

The inventory, recorded before the first row. This half's share, taken on main at 494ef9b on 2026-12-02 from 15:43 to
16:06 UTC, is its sections C, D and E: 44 candidates, 6 on SSA 1902(e)(14)(L) and the preamble on six-month renewals (C1
to C6), 4 on § 71112 (D1 to D4) and 34 on SMD 26-001's pages 3 to 13 (E1 to E34); by tier 1 preamble, 9 statute and 34
agency guidance; 21 if every candidate marked "or folds" folded, and 19 if E30 and E31, marked "or left out", were left
out too. It proposed no open question for this half. The whole inventory's 83 candidates passed 64, and decision record
0018 split 2.7b on it (its section O).

The rows, by `git diff main` on the extract's `### ` lines: 30 added, none removed. 8 statute, 1 preamble and 21 agency
guidance; Error direction dangerous 28 and neither 2; State election yes 12 and no 18 ("yes" counting every value that
begins so); all 30 "Verified: 2026-12-02, read in source". 14 candidates folded and none was left out, 44 less 14
being 30. The folds, each with its reason in the row named: C4, the date, into C1's Rule; E1 into
other-groups-keep-renewals-every-12-months's Note; E6 split between
no-six-month-renewals-where-adult-group-not-wholly-covered's Rule and other-groups-keep-renewals-every-12-months's Rule;
E8 into six-month-renewals-for-almost-all-in-state-plan-adult-group; E12 and E19 into
renewal-steps-unchanged-by-six-month-renewals's Note; E15 into
applicants-from-2027-get-6-month-eligibility-period-from-effective-date's Rule and E16, Example 1, into its Note; E18
into scheduled-means-when-the-state-initiates-the-renewal; E23 into
household-members-keep-individual-eligibility-periods-at-renewal's Note; E26 into
all-bases-considered-at-renewal-and-new-group-period-applies's Rule; E29 into
medicaid-renewal-not-delayed-for-snap-only-question's Rule; E33 and E34 into
state-plan-amendment-for-six-month-renewals-by-march-31-2027's Note.

The counts now. The new topic holds the 30; topic 2.7, "Which months are checked, how often, and when the requirement
starts", keeps 61: 37 regulation, 15 preamble and 9 agency guidance; dangerous 54 and neither 7; State election yes 54
and no 7. The extract holds 409 rows, 379 on main: regulation 264, preamble 64, agency guidance 48, statute 31, court 2;
dangerous 385, burdensome 15, neither 9; State election no 210, yes 199. Each by a script over the `## ` and `### `
headings and each row's fields. Decision records 0015 and 0018 apply the limit of 64 to each increment, the size a full
review holds, so topic 2.7's 61 and this increment's 30 are within it (the owner's call 5). Topic files by `wc -l`, rule
items counted as `- ` lines: `which-months-and-when-it-starts.md` 497 lines and 61 items (main 492 and 61),
`renewals-every-6-months.md` 355 and 30 (new), `notices-and-fair-hearings.md` 351 and 64 (main 349 and 64), each under
800; the checker counts 409 skill items, one per row. `SKILL.md` is 5,703 words by `wc -w` (main 4,999) and 421 lines
(main 373), under its 500; its description is 954 characters by Python's `len`, unchanged. Review pages by `wc -l`: the
new page 368 lines, `which-months-and-when-it-starts.md` 725 (main 725), `notices-and-fair-hearings.md` 725 (725),
`open-questions.md` 420 (399) and `README.md` 90 (88). `ORIENTATION_QUESTIONS` lists 17 for topic 2.7 and 6 for the new
topic.

Decision record 0019's move, the fix loop's first item (2026-12-03, 02:19 to 02:33 UTC). The 30 rows moved, in order and
word for word, under the new heading "## Renewals every 6 months, from 2027" (extract line 11599, its last `##`
heading); their 30 rule items and their seven groups' prose moved to the new topic file, under an opening written for it
(R5-2: which determinations are the agency's, that the dates are Conditional on the State's path and the effective date
its State plan sets, and where the two paths' rows are); this increment's orientation paragraphs and its § 71112
sentences moved from topic 2.7's `ORIENTATION` to the new key `renewals-every-6-months` in `ORIENTATION`,
`ORIENTATION_QUESTIONS` and `START_HERE` (R5-3, the orientation had run to 2,981 words). Topic 2.7's file opening points
to the new file inside the build's dated mark, which gained "decision record 0019"; `SKILL.md`'s Topics item for topic
2.7 went back to main's words and a new item names the new topic; decision record 0006's Status gained "; and by 0019,
for its list of topics"; the plan gained three dated marks (increment 2's "eight topics", 2.2's "the six topics after
this one", and the 2.7b-2 section); decision record 0019 itself is the draft unchanged, by `diff`. The epic design's
"which decision record 0006 sets" took a dated correction under ruling 10. The fix loop's `summary-check-move.py`,
against copies saved before the move, printed "PROBLEMS 0": the extract holds the same 409 identifiers, 21 of the 30 row
blocks are word for word as saved and the other 9 differ only by the fixes recorded for them, 25 of the 30 rule items
likewise and 5 by recorded fixes, the seven groups are in the same order, and topic 2.7's 61 items match the saved copy.
Both fix checks confirmed it by their own scripts.

Each paragraph of 2.7b-2's Delivers, with the rows that carry it or the reason it has none: the inventory, above; the
rows on SSA 1902(e)(14)(L)(i) and (iii) and § 71112, citing GovInfo's text of Public Law 119-21
(`docs/domain/sources/govinfo/pub-l-119-21-2026-12-01.html`), by clause and part below, the rows on § 435.560 being
2.7b-1's (decision record 0018); the rows on SMD 26-001's pages 3 to 13, by page below; the rows in topic 2.7's file and
page with the start-here rows again and the Topics item, which decision record 0019 gave a file, page, 12 start-here
rows and Topics item of their own, topic 2.7 keeping 2.7a's 7, the description gaining no words; the rows carrying L2-3,
L2-5 and L3-9, under the ledger findings as coverage; the pointers, below, with `rule-extract.md` section 0 and
`what-matters-most.md` sections 12, 13 and "Writing for people" not pointed, since they rest on later increments too
(decision record 0017), section 13 corrected in place and the other three needing no correction; section 1's "mid-2027",
corrected in place below and pointed in increment 2.8; reschedule-2027-renewals-to-six-months, the rows sharing its
subject and the question on 12 months or 6, under the inherited rows; `CHOICE_PAIRS`, no new pair (decision D10), the
two paths being increment 1's pair and the household row's SSA 1902(e)(8) election one State's choice with no second
row; text of increments 2.5, 2.6a or 2.6b, none, an `awk` over the new rows finding increments 1, 2.7a, 2.7b-1 and 3
named (R6-3) and only §§ 435.551(b), 435.557(d), 435.558 and 435.559, which 2.1, 2.7a and 1 row; 2.7b-1's and 2.7a's
rows and questions on this half's text, under the inherited rows; L2-4 and L3-11, under the ledger findings; and the
docket check before any row, above.

By clause of SSA 1902(e)(14)(L), added by § 71107(a) (stored law lines 14706 to 14738): (i), its lead-in and date,
six-month-redeterminations-scheduled-from-first-quarter-after-2026 (C1), with the date, C4, in its Rule; (i)(I),
six-month-redeterminations-for-adult-group-enrollees (C2); (i)(II),
six-month-redeterminations-for-adult-group-under-whole-group-waiver (C3), whose Note quotes 26 U.S.C. 5000A(f)(1)(A);
(ii), increment 1's clause (ii) row, named and not rewritten, with a dated addition; (iii),
six-month-redeterminations-apply-in-the-50-states-and-dc (C5). The preamble on six-month renewals, `2026-11094.xml:1806`
(91 FR 33398): most-subject-to-community-engagement-also-renewed-every-6-months (C6). § 71107(b), the guidance due in
180 days, and (c), funding: no rows, since neither can change whether a redetermination applies to a person, whether
they meet the requirement or what they must do (decision record 0015's first exception, the reason in the first row's
Note).

By part of § 71112 (stored law lines 14909 to 14983): (a), the new SSA 1902(a)(34)(A) and (B),
adult-group-retroactive-coverage-from-month-before-application (D1) and
others-retroactive-coverage-from-second-month-before-application (D2); (b), SSA 1905(a),
medical-assistance-defined-with-shortened-retroactive-months (D3); (c), SSA 2102(b)(1)(B) for the State child health
plan, no row, for the reason section-71112-applies-to-applications-from-first-quarter-after-2026's Note now gives (R1-4
with R4-7): it quotes what (c) does (`:14953` to `:14964`), says (c) cannot change whether the requirement, a condition
of Medicaid eligibility under SSA 1902(xx), applies to a person, and says SMD 26-001 relies on SSA 1902(a)(34) and
1905(a) only (`smd-26-001.txt:229`, `:230`, `:247` and `:248`), where the build's reason had cited footnote 1, which is
on 6-month renewals in CHIP; (d), the effective date,
section-71112-applies-to-applications-from-first-quarter-after-2026 (D4), whose Note quotes footnote 16's expected
guidance; (e), funding, no row, under the first exception. The plan's Delivers of 2026-11-13 calls these "the parts of
Public Law 119-21 § 71112 that SMD 26-001's Example 1 relies on", and decision record 0018 "the parts SMD 26-001 relies
on"; the rows follow footnote 16 (R4-16).

By page of SMD 26-001, `docs/domain/sources/cms/smd-26-001.txt`, read with its footnotes; each footnote marker a quote
stops before was read on the rendered page (pages 3, 6, 7, 10, 11 and 12, by a scratch PDFKit script, deleted):

- Page 3: six-month-renewals-for-almost-all-in-state-plan-adult-group (with page 4; E2 and E8),
  six-month-renewals-under-demonstration-covering-whole-adult-group (E3) and, from footnote 7,
  no-six-month-renewals-where-adult-group-not-wholly-covered (E4, with E6's parenthesis). E1, the account of 42 CFR
  435.916 (2023), with footnotes 4 and 5, is in the Notes of other-groups-keep-renewals-every-12-months and
  renewal-steps-unchanged-by-six-month-renewals.
- Page 4: six-month-renewals-begin-with-renewals-scheduled-from-january-1-2027 (E5),
  other-groups-keep-renewals-every-12-months (E6's other words and E7) and
  six-month-renewals-whether-or-not-subject-to-community-engagement (E9, with page 5). Lines 133 to 143 are the clause
  (ii) row's.
- Page 5: renewal-steps-unchanged-by-six-month-renewals (E10) and
  renewal-begins-ex-parte-then-form-with-30-days-to-return (E11).
- Page 6: renewal-completed-by-end-of-eligibility-period (E13) and
  applicants-from-2027-get-6-month-eligibility-period-from-effective-date (E14, E15, and E16 in its Note). E12, lines
  209 to 211, is in renewal-steps-unchanged-by-six-month-renewals's Note, its rules increment 1's
  (advance-notice-at-least-10-days, hearing-rights-at-denial-or-action, hearing-required-on-request,
  consider-all-other-bases-before-denial) or increment 3's. Lines 212 to 215 are increment 1's rows on § 435.558.
- Page 7: scheduled-means-when-the-state-initiates-the-renewal (E17 and E18, with footnote 17).
- Pages 8 and 9, Examples 2 to 4: first-path-6-month-period-granted-from-date-eligibility-is-renewed (E20, decision D4),
  saying where the new period runs from, which increment 1's path rows do not. E19 is in E10's Note; Examples 3 and 4
  have no row and E20's Note names them.
- Page 10, Example 5: second-path-next-renewal-scheduled-6-months-after-new-period-begins (E21, decision D4) and
  household-members-keep-individual-eligibility-periods-at-renewal (E22, with page 11 and footnote 19).
- Page 11: all-bases-considered-at-renewal-and-new-group-period-applies (E24, with E26 and footnote 20),
  move-from-12-month-to-6-month-group-needs-advance-notice (E25, footnote 21) and, Example 6,
  postpartum-move-to-adult-group-notice-before-effective-date-then-6-months (E27). E23 is in the household row's Note.
- Page 12: medicaid-renewal-not-delayed-for-snap-only-question (E28 and E29),
  states-should-keep-applications-and-renewals-timely (E30, footnote 22) and
  states-should-keep-fair-hearing-requests-timely (E31), both Error direction neither, each keeping the letter's
  "should" (decision D5); and state-plan-amendment-for-six-month-renewals-by-march-31-2027 (E32, with page 13).
- Page 13: E33 and E34 in the State plan amendment row's Note. Lines 510 to 534, on IT system costs, and page 14, the
  closing, state no rule a person meets and get no rows, as the plan says.

What each part brings in, under decision record 0015, with the C, D and E labels the two lists above give each row.
First exception, left out with the reason in a Note: § 71107(b) and (c), § 71112(c) and (e); SSA 1902(e)(8), the
12-month election for a qualified Medicare beneficiary, in E22's Note (`42-usc-1396a-2024-edition-2026-11-13.html:51`
and `:368`); § 71106 and 42 U.S.C. 1396b, which footnote 22 names, in E30's Note (decision D1). Second exception, stored
or a fact a public body or the State holds: 26 U.S.C. 5000A(f)(1)(A), stored, in C3's Note; whether a waiver gives
equivalent coverage, a fact of the waiver, in C3 and E3; SSA 1902(e)(16), the 12-month postpartum option, quoted from
`42-usc-1396a-2024-edition-2026-11-13.html:533` in E27's Note. Third exception, another increment's text quoted or named
in a Note, each found by a script listing every main identifier a new Note names, each covered by decision record 0015
and, for 2.7a's and 2.7b-1's, by 0018:

- Increment 1: six-month-renewals-do-not-apply-to-exempt-american-indians-and-alaska-natives in 7 Notes;
  reschedule-2027-renewals-to-six-months in 6 and keep-scheduled-2027-renewals in 5;
  first-path-period-not-shorter-than-six-months in E2 and E20; shortened-renewal-period-needs-advance-notice in E20 and
  E25; advance-notice-at-least-10-days, hearing-rights-at-denial-or-action, hearing-required-on-request and
  consider-all-other-bases-before-denial in E10, E24, E25 and E31; renewal-form-and-notice-give-two-periods in E11;
  coverage-continues-during-noncompliance and disenroll-with-advance-notice-and-hearing-rights in E13.
- Increment 3's sections, named or given in the letter's words, none stored: 42 CFR 435.916 (2023) in C1 (as the interim
  final rule reprints it), E7, E10, E11 (with § 435.952), E22 and E24 (with § 435.911(c)(2) and (d)(1)); §§ 435.917,
  435.918 and part 431 subpart E in E10 and E25, § 431.201 named as not stored.
- Increment 2.1: adult-group-eligibility-subject-to-community-engagement (C2),
  applicable-individual-under-a-demonstration (C3), requirement-applies-in-the-50-states-and-dc (C5),
  cms-identified-13-demonstration-populations-in-8-states (E3), postpartum-period-runs-from-the-end-of-pregnancy (E27)
  and snap-household-member-not-exempt-from-work-requirement-excluded (E28).
- Increment 2.7a: renewal-initiated-when-ex-parte-review-begins (C1, E5, E17, E20),
  state-may-check-more-often-than-each-renewal (C6), eligibility-effective-up-to-third-month-before-application (D1 to
  D4, E14), enrollee-first-checked-at-first-renewal-initiated-on-or-after-start (E9, E20, E21, E27),
  review-period-on-becoming-applicable-after-change-in-circumstances and
  redetermination-means-periodic-renewal-not-change-in-circumstances (E10),
  applicant-shows-one-to-three-consecutive-months-before-application,
  enrollee-review-period-at-renewal-without-more-frequent-checks, eligibility-may-start-first-day-of-month and
  state-plan-specifies-effective-date (E14), enrollee-shows-one-or-more-months-whether-or-not-consecutive (E21) and
  steps-before-moving-into-a-group-subject-to-the-requirement (E24).
- Increment 2.7b-1: hold-harmless-applies-only-to-conditioning-eligibility (E5, E14) and
  cms-may-temporarily-exempt-a-state-showing-good-faith-effort (E5, E30), which the new topic file's opening now names
  as topic 2.7's (ruling 9); E13's Note names 2.7b-1's question on how long a suspended person stays enrolled.

The open questions this increment raised, each with its Raised:

- "Under SMD 26-001's first transition path, on what date does the new 6-month eligibility period begin for a person
  whose 12-month period began more than 6 months before January 1, 2027?" Raised 2026-12-02 by
  first-path-6-month-period-granted-from-date-eligibility-is-renewed. The fix loop added to its Note the people whose
  renewals cannot be initiated and completed in time, whose periods a State shortens "to be as close to 6 months as is
  practically feasible" (`smd-26-001.txt:318` to `:321`), with no end date given (R4-11).
- "From 2027, how far back does Medicaid reach for a person described in SSA 1902(a)(10)(A)(i)(VIII) who is enrolled
  under a section 1115 demonstration: the month before the month of application, or the second month before?" Raised
  2026-12-02 by adult-group-retroactive-coverage-from-month-before-application,
  others-retroactive-coverage-from-second-month-before-application and
  medical-assistance-defined-with-shortened-retroactive-months. Ruling 1 kept it and its tags, and its Why it is open
  now says what paragraph (34) and § 71107(a) do and that reading the contrast across them is an inference it does not
  draw (R3-1 with R4-10); "not described in subparagraph (A)" is the law's words (ruling 10, FC-O-7).
- "For a person in the adult expansion group whose renewal is initiated before January 1, 2027 and completed on or after
  it, is the new eligibility period 6 months or 12?" Raised 2026-12-03 by
  six-month-renewals-begin-with-renewals-scheduled-from-january-1-2027 and
  scheduled-means-when-the-state-initiates-the-renewal; "the sources conflict"; Sources `smd-26-001.txt:128`, `:129`,
  `:283`, `:284`, `:300`, `:301` and `pub-l-119-21-2026-12-01.html:14710`, `:14711` (R4-1, ruling 3).

Silences the build settled without a question, each on the words named in its row: coverage when a renewal is not done
by the period's end (renewal-completed-by-end-of-eligibility-period, `2026-11094.xml:2013` and `:2023`, the reading now
stated and labeled, R4-3); a renewal scheduled before a State submits its State plan amendment (the amendment row,
`pub-l-119-21-2026-12-01.html:14707` to `:14713` and `smd-26-001.txt:496` to `:497`, R4-4); Example 5's January 31, 2028
(`:383` to `:385`, `:272` to `:276`); footnote 21's "See Footnote 17 above" (`:443` to `:446`, `:458` to `:459`); the
whole-group test (`:93` to `:95`, `:118` to `:122`, `:507` to `:509`); the preamble's "American Indians"
(`pub-l-119-21-2026-12-01.html:14733` to `:14735`, `smd-26-001.txt:158` to `:160`); and households (`:404` to `:405`,
`:422` to `:429`).

The passages pointed, each a "Now rows ... (2026-12-03)" pointer, each claim with the row that carries it. Lines by `wc
-l`, main then now: `rule-extract.md` 1005 to 950, `what-matters-most.md` 886 to 899.

- `rule-extract.md` section 6, "Assessing compliance" (pointer at line 414). The threshold, judged at the month of
  application or when the State processes the renewal: specified-excluded-individuals-are-not-deemed-compliant. No
  assessment of an excluded person: assessment-not-applied-to-specified-excluded-individuals. The table's application
  row: applicant-shows-one-to-three-consecutive-months-before-application and
  applicant-must-show-every-month-the-state-elects. Renewal with no more frequent checks:
  enrollee-review-period-at-renewal-without-more-frequent-checks and
  enrollee-shows-one-or-more-months-whether-or-not-consecutive. With more frequent checks:
  enrollee-review-period-with-more-frequent-checks and review-period-runs-between-verifications-including-renewal.
  Becoming applicable mid-period: review-period-on-becoming-applicable-after-change-in-circumstances and
  change-review-period-counts-the-lesser-number-of-months. § 435.556(b)'s cap: no-more-months-than-the-review-period.
  "Initiated": renewal-initiated-when-ex-parte-review-begins. "Whether or not consecutive" and no specific months:
  enrollee-meets-it-in-any-months-of-the-review-period and state-may-not-require-consecutive-or-specific-months. §
  435.556(d)'s notice: its three rows. The preamble's "approximately 3 months":
  enrollee-shows-one-or-more-months-whether-or-not-consecutive's Note. Kept: the two open-question sentences with their
  marks of 2026-12-02, the second reworded to stand alone, and the paragraph that an exclusion has no monthly-duration
  requirement, which is 2.6a's (decision record 0017).
- `rule-extract.md` section 9's "Implementation" (line 638). (a), the condition from January 1, 2027:
  requirement-is-a-condition-of-eligibility-from-january-1-2027. (b), earlier implementation:
  state-may-implement-before-january-1-2027. (c), the first renewal initiated on or after the date:
  enrollee-first-checked-at-first-renewal-initiated-on-or-after-start and implementation-date-defined. Pending
  applications: application-before-start-decided-under-rules-on-submission. "Renewal initiated", the rejected end-date
  trigger and "60 to 90 days": renewal-initiated-when-ex-parte-review-begins and its Note. Who is exposed early in 2027:
  applicant-shows-one-to-three-consecutive-months-before-application,
  cms-may-temporarily-exempt-a-state-showing-good-faith-effort,
  six-month-renewals-for-almost-all-in-state-plan-adult-group (the adult expansion group),
  reschedule-2027-renewals-to-six-months, keep-scheduled-2027-renewals,
  scheduled-means-when-the-state-initiates-the-renewal,
  first-path-6-month-period-granted-from-date-eligibility-is-renewed and
  second-path-next-renewal-scheduled-6-months-after-new-period-begins. Kept (decision D12): the conflict question by
  title with its 8 Raised rows and 2.7b-1's mark; the Nebraska, Montana, Arkansas and Iowa sentence, since section 11
  says "as § 9 has it"; and the large-volume sentence, "that path" made "its first path". Dropped, the rows saying
  otherwise: "may not face community engagement until mid-2027".
- `rule-extract.md` section 9's "Renewal frequency" (line 721), 16 identifiers by script. The reprinted 12 months of §
  435.916(a)(1) and the preamble's 6-month sentence: most-subject-to-community-engagement-also-renewed-every-6-months,
  with a new sentence naming the open question on 12 months or 6 and picking no side (decision D6). § 71107 adds (L):
  the statute rows on (L)(i), (i)(I) and (i)(II). Not the exempt American Indians and Alaska Natives: the clause (ii)
  row. Not partial expansions: no-six-month-renewals-where-adult-group-not-wholly-covered and
  other-groups-keep-renewals-every-12-months. The whole-group waiver gets 6 months:
  six-month-renewals-under-demonstration-covering-whole-adult-group and
  six-month-renewals-for-almost-all-in-state-plan-adult-group. The two paths: reschedule-2027-renewals-to-six-months and
  keep-scheduled-2027-renewals. 10 days' notice: shortened-renewal-period-needs-advance-notice and
  move-from-12-month-to-6-month-group-needs-advance-notice. The State plan amendment:
  state-plan-amendment-for-six-month-renewals-by-march-31-2027. The practical note of 60 to 90 days and about 3 months:
  renewal-initiated-when-ex-parte-review-begins and enrollee-shows-one-or-more-months-whether-or-not-consecutive. Kept:
  SMD 26-001's date and Federal Register sentence with its mark of 2026-10-23. Dropped: "Treat the 6-month figure as
  operative" and "is **not implemented by this rule**".
- `what-matters-most.md` section 7, "Which months get assessed" (line 564), 15 rows: section 6's claims and rows less
  the three notice rows, plus state-may-check-more-often-than-each-renewal for the State option. Dropped: "This is
  favourable and under-communicated", a copy note.

Corrected in place, each with a dated mark: `what-matters-most.md` section 1, lines 104 to 117 (decision D7), the
"mid-2027" consequence replaced by the rows' words, now with January 1, 2027 as the earliest and January 4 as CMS's
practical earliest (ruling 8), naming five rows, its mark quoting the old sentence; section 13 and its copy at
`state-options.md:307`, three corrections each: (a) "Treat 6 months as operative" and "6 is treated as operative"
replaced by the open question's title (decision D6), (b) the two paths' reach narrowed to people already in a 12-month
period in the adult expansion group whose renewals are scheduled in 2027, (c) "must submit a SPA ... no later than March
31, 2027" set right as the letter's "must submit" and "may submit" by that date; `state-options.md:306`, the
`renewalIntervalMonths` value `6` made `6 or 12, not settled`, and `:165` to `:173`, "6 for the adult group" replaced by
the same question, each with a mark of 2026-12-04 quoting main's words (ruling 2, R3-2);
`docs/domain/hr1/HR1-Impact-Summary.md`, a dated paragraph of 7 lines after its § 71112 bullets naming the demonstration
question, set as a paragraph of its own by ruling 1 (R4-16), 9 lines added in all; and
`docs/epics/0001-policy-corpus/design.md:420` to `:422`, "which decision record 0006 sets" corrected to name decision
record 0019 (ruling 10). The HR1 summary's lines after 270 moved down 9. The only tracked references to its lines below
the mark are dated records left as they are: the plan's 2.7b-1 Done entry (`delivery-plan.md:6420`, lines 427 and 428,
now 436 and 437), and the research's `ledger.md:71` (L8-11, ":384-391", ":651 vs :698") and `L8-corpus-audit.md:89` and
`:93` (R6-1).

The old-wording search, run at 20:33:46 UTC on 2026-12-04 after the last tracked edit, one command per string: `git grep
--untracked -n -F '<string>' -- docs/domain .kiro scripts docs/epics/0001-policy-corpus/design.md
':!docs/domain/sources' ':!docs/domain/research'`. Its 22 strings (R6-7): "Treat 6 months as operative", "6 is treated
as operative", "Treat the 6-month figure as operative", "mid-2027", "for adults already enrolled on January 1, 2027",
"derived copy whose origin was never recorded", "not on this page yet", "no rule items here", "was not read for this
row", "435.916(d) was not read", "6 for the adult group", "whose renewals were already scheduled", "which CMS says is
practically January 4", "leaves out any months", "does not name renewals every 6 months", "reads those words as
answering", "which subparagraph describes", "all practical purposes", "and that for these individuals", "not described
in that subparagraph", "which decision record 0006 sets" with its closing quote mark, and "Postpartum is 60 days". Each
corrected claim's old words appear only in its dated mark: `what-matters-most.md:794`, `:117` and `:873` (an older
mark's quoted words); `state-options.md:307` and `:169`; `rule-extract.md:747`; the extract's `:1587`, `:1590`, `:1649`,
`:1652` and `:1709`; `open-questions.md:314` and `:325`; the topic file's line 16; `design.md:421`. "was not read for
this row" stands on 14 other lines of the extract on other sections. "no rule items here" stands in three other topic
files on their own subjects and in the new file's line 9 on the path rows. "Postpartum is 60 days" stands in section 12
and two Notes that quote it with its correction. The notices topic file's mark for R5-1 wraps its old words across
lines, so the R5-1 claim and the rule items, which hold no marks, were checked by reading `git diff main` on the topic
files. The build's other-words search (operative, mid-2027, every 6 months, 6-month, 12-month, whole-group, partial
expansion, SPA, March 31, 2027, two paths, already enrolled, due January or February and not face community) was read
hit by hit; its leads went to review, where R3-2 took up `state-options.md:165` and `:303` (now `:306`).

The inherited rows and questions, compared under the plan's recheck items: 41 rows (increment 1's 5, 2.7a's 10, 2.7b-1's
26) and 15 questions. A script comparing each main `### ` block with the working tree finds 12 rows and 5 questions
changed, each with a dated mark; no Rule changed.

- reschedule-2027-renewals-to-six-months (line 1524), keep-scheduled-2027-renewals (1593) and
  first-path-period-not-shorter-than-six-months (1655). In the build, each Source moved from the derived
  `docs/domain/hr1/119hr1enr-title7-part3.md:238` to `pub-l-119-21-2026-12-01.html:14712` and `:14713`, each Note's
  account of the statute as a derived copy whose origin was never recorded corrected (the third row said "derived file",
  in its Corrected field at line 1705, R6-9), Verified made 2026-12-03, and a `Corrected: 2026-12-03:` field quotes the
  old words. In the review, a second `Corrected: 2026-12-04:` field (lines 1590, 1652 and 1709) replaced "§ 435.916(d)
  was not read for this row." with what § 435.916(d) says as printed (`2026-11094.xml:4267` to `:4273`), its (d)(1)(ii)
  quoted from `:4272`, the 12 months again (R1-N1 with R3-3 and R4-8). Their Rules match the letter.
- shortened-renewal-period-needs-advance-notice: unchanged; its Rule matches `smd-26-001.txt:364` to `:369`.
- six-month-renewals-do-not-apply-to-exempt-american-indians-and-alaska-natives (1469): one dated addition naming this
  increment's rows on clause (ii)'s text (`smd-26-001.txt:135`, `:139`, `:148`; `2026-11094.xml:1806`).
- 2.7a's ten rows that give this text to 2.7b, every quote compared by script with its cited lines (15 of 15 found):
  eight gained one dated "(Added 2026-12-03; read in ...)" sentence naming this increment's row on the same text,
  enrollee-review-period-at-renewal-without-more-frequent-checks,
  redetermination-means-periodic-renewal-not-change-in-circumstances, state-may-check-more-often-than-each-renewal,
  enrollee-first-checked-at-first-renewal-initiated-on-or-after-start,
  eligibility-effective-up-to-third-month-before-application, eligibility-may-start-first-day-of-month,
  state-plan-specifies-effective-date and renewal-initiated-when-ex-parte-review-begins. Unchanged:
  state-may-not-require-consecutive-or-specific-months, whose only mention of 2.7b is 2.7b-1's Corrected field on the
  deck, and requirement-is-a-condition-of-eligibility-from-january-1-2027, whose sentences on 2.7b are on § 435.560 and
  SMD 26-006 and which quotes no (L) or SMD 26-001.
- 2.7b-1's 26 rows (`git diff 0d0215e 9ceb4be`): none quotes 26-001, (e)(14)(L), 71112, 71107 or the law's lines on
  them, by `awk`. Of its 11 questions, "How long does a person whose denial or disenrollment was suspended in the hold
  harmless period stay enrolled?" quotes `smd-26-001.txt:215` and `:216`, as
  renewal-completed-by-end-of-eligibility-period does in the same words; it gained only that row in Raised.
- The question on 12 months or 6 (line 269): in the build, its statute Source moved to the stored law under one dated
  correction, with a dated recheck naming the rows, none reconciling the 6 with the 12 (decision D13), and Raised gained
  nine rows; in the review, a dated correction for R1-1 names who keeps 12 months under the preamble, a dated correction
  for R1-N1 replaces "and § 435.916(d) was not read" with what (d) says, ruling 4's sentence quotes `:4230`, "Section
  435.916 is revised to read as follows", "reprints" stays everywhere, and the household row joined Raised (R1-3).
- The question on how far back eligibility reaches (1011) and on retroactive months (1072): each a dated recheck naming
  the four § 71112 rows and E14, none answering it, and the same five rows in Raised. "Must a state publish which SMD
  26-001 transition path it took?" (140): a dated recheck naming E17, E20, E21 and E32, none saying a State publishes
  its path. None of the five is answered.
- Colorado's path in `co.json`: read, not changed; which path Colorado took is increment 4's.

Deviations from the plan:

- A topic of its own, "Renewals every 6 months, from 2027", with its own `##` heading, topic file and review page, where
  the plan's Delivers puts the rows in topic 2.7's file and page and chooses the start-here rows over all of topic 2.7
  (decision record 0019, accepted by the owner 2026-12-03). The plan's "How you know it worked" names only topic 2.7's
  page, and its expected fresh-session answer names rows now in the new topic; the plan carries 0019's dated mark and
  its items keep their words.
- 3 new open questions, where the plan's mark of 2026-12-02 and the inventory gave this half none.
- § 71112: 4 rows where the sizing mark gives 3, SSA 1902(a)(34)(B) a row of its own (inventory call 8, decision D3).
  SMD 26-001: 21 rows where the sizing mark gives about 31 and the inventory 34; 13 of its candidates folded.
- Files the plan's pointer paragraphs do not name took dated marks: `HR1-Impact-Summary.md`, `state-options.md:165` and
  `:306` (ruling 2), and the epic design (ruling 10). `what-matters-most.md` section 13 and `state-options.md:307` were
  corrected beyond decisions D6 and D7.
- Increment 1's three path rows had their Source moved with a Corrected field; the plan names the move only for the
  question on 12 months or 6 (D13).
- The build's notes call six-month-renewals-for-almost-all-in-state-plan-adult-group "E1" in four items; by the
  inventory it is E2, and this entry uses the inventory's labels. No tracked file uses them.

Still unverified:

- 42 CFR 435.916 as of 2023, 435.911, 435.917, 435.918, 435.930(b) and 431.201 are not stored or read.
  renewal-completed-by-end-of-eligibility-period rests on the preamble's description of § 435.930(b), not the section.
- 42 U.S.C. 1396b, SSA 1904, the CMCS bulletins and FAQs SMD 26-001 cites, and the section 1115 demonstrations' terms
  are not stored or read.
- Whether a law after 2025-01-06 amends 26 U.S.C. 5000A(f)(1)(A) is not known; the stored Public Law 119-21 was searched
  for 5000A only.
- No stored source outside the searches named in the Notes was read for the first path's renewal date, a demonstration
  enrollee's retroactive months or a renewal before a State plan amendment.
- SMD 26-001's pages 4, 5 and 9 were not viewed rendered; footnote markers 8 to 13 come from the text extraction.
- No second reader read each rule item and orientation sentence against its row; the checker checks numbers, citations
  and topics only. The generated pages were checked by counts, links and the rebuild, not read word for word.
- No fix item read SMD 26-001 or the preamble whole; each read the lines its fix cites.
- Whether the State elections as rulings 5 and 6 left them read as CMS applies footnote 7 is CMS's to say.
- Whether code outside this repository reads `renewalIntervalMonths` as a number is not known.
- PACER and the courts' own dockets were not read. Entry 84's filer and the motion it answers were not read. The
  medicaid.gov and HCPF pages were compared by dates, sizes and words, not bytes.
- Leads left as they are: `state-options.md:307`, `what-matters-most.md:785` and `HR1-Impact-Summary.md:242` cite the
  derived `hr1/119hr1enr-title7-part3.md`; the extract's lines 30 and 1794, in send-notice-of-noncompliance and
  requirement-applies-in-the-50-states-and-dc, call the stored statute a derived file whose origin was never recorded;
  the blueprint's line 277 (R6-2, above).

The evidence used instead: the letter's and the preamble's words, quoted and labeled in each Note that gives an unstored
section; the source credit of 5000A, whose latest amendment is of 2018; and the build's `grep` of the stored sources for
each silence, dated in the Notes.

Judgment calls made without asking (decision record 0009), by step, each said once, for the owner to overrule. Counts
are each step's own numbered or listed calls, recounted from its note.

- The inventory, 17 calls, 8 on this half, as the build kept or changed them (2.7b-1's entry lists all 17): 7, no
  question on the preamble's "American Indians", kept (C6 reads it as clause (ii)'s exemption, labeled an inference); 8,
  SSA 1902(a)(34)(B) counted, kept as a row; 9, E11, E12 and E19 as "or folds", changed for E11, a row since its 30 days
  is a time a person meets, E12 and E19 folded; 10, E30 and E31 counted, made rows by D5; 11, footnote 18's FAQ and
  other cited guidance in Notes, kept; 12, 26 U.S.C. 5000A and the Secretary's standards in a Note with no question,
  kept; 13, SSA 1902(e)(8) in a Note, kept; 15, no question on research question 10, kept.
- The checklist drafter, 9, before the build: 15 checklist items with the rows in four slices, where its brief asked for
  slices of at most about 15 candidates (the first SMD 26-001 slice 13, the statute slice 10); the open-questions item
  after all the rows, and the questions main holds rechecked in the inherited-rows item; the stop on new guidance
  widened from 2.7b-1's to anything new on six-month renewals, SMD 26-001, § 435.916 or SSA 1902(e)(14)(L), with
  "435.916" and "1902(e)(14)" added to the Federal Register query; the inventory item's task rewritten, its done note
  kept; the brief's paths into 2.7b's deleted folder read as this folder's for a file kept and as naming nothing for the
  rest; three lessons added to the brief beyond the six its own brief named, each from 2.7b-1's Done entry: a quote that
  dropped its limiting words, the letter's words set beside the preamble's reading, and the build's own four defects;
  and its recommendations D1 to D15, among them no item for the fresh-session test (D15) and the early stop on the topic
  file's projected length at 8.3 lines a row, the rate 2.7b-1's 26 rows gave, an estimate (D11), each decided by the
  orchestrator and listed under it.
- The build, 94 calls in 14 items (sources 3, rows on the statute 10, on pages 3 to 6 10, on applicants and paths 11, on
  households and next steps 10, open questions 9, section 12 7, skill 8, review page 8, pointers 8, inherited rows 6,
  the draft 4; the watch and links items none):
  - Sources: 1396b not stored; the file dated by the fetch's UTC day; later amendments from a search for 5000A only.
  - Statute rows: C4 into C1; D2 and D3 kept as rows; C1, C2, C5 and D1 to D4 State election no; C3's equivalence
    determined by CMS for the Secretary, an inference from § 71107(b), 42 CFR 435.4 not equated with the Secretary's
    standards; C6's "American Indians" read as clause (ii)'s, labeled; C6 leaving out the advice on more frequent
    checks; C6's Citation "Preamble to 42 CFR 435.557(d); 91 FR 33398"; no Note on the inventory's reading that (B)
    reaches a waiver enrollee, left to the open-questions item; the C rows' Recheck on the extended guidance item; 5000A
    in a Note, no question.
  - Pages 3 to 6: E2 a row apart from C2; E11 a row; E12 folded; E1 into E7's Note; E6 split; E5 State election yes and
    E7, E9, E10, E11 and E13 no; E10 dangerous, written both ways; E3 raising no question, worded so the checker does
    not read one; E9's "pp. 4-5" and E4's "pp. 3-4"; E7 and E13 added to existing questions' Raised.
  - Applicants and paths: E15 in E14's Rule; E16 into E14's Note; E18 split between E17's Rule and Note; E19 into E10's
    Note; E20 and E21 rows (D4); E17's "pp. 4, 7"; E14 naming no default date, the reason 42 CFR 435.915(c); E14's
    burdensome side, a retroactive month taken as the start; E21's Rule taking line 393's "became applicable on January
    1, 2027" over line 388's wording, both quoted; E14 naming the hold harmless row it does not rely on; "the person" in
    Rules for the examples' Jill and Jane.
  - Households and next steps: E23 into E22's Note; E26 in E24's Rule; E27 a row; E29 in E28's Rule; E33 and E34 into
    E32's Note; E28 State election yes and E24, E25, E30, E31 and E32 no, E22's default from SSA 1902(e)(8); E30's and
    E31's directions written both ways and set neither; E25's burdensome side; E32 dangerous; only E24, E25 and E27
    naming the question on 12 months or 6.
  - Open questions: E13 settled on the preamble's § 435.930(b); E32 on the statute's "shall" and the letter's "to ensure
    compliance by January 1, 2027"; E21 settled, its Note unchanged; the first-path question for E20; the demonstration
    question from the statute rows' note, D4 not in its Raised; no question on footnote 21, E3 and E4, C6, or E22 and
    E23; both appended at the file's end; Raised naming only this increment's rows; CMS for both.
  - Section 12 and the dangerous findings: the postpartum row's quote of the error kept; footnote 22's and the State
    plan waivers read as not waivers of the requirement; C6 and E5 counted with L3-9; E27 with L2-5; L2-4 and L3-11
    carried with no Corrected, the reschedule row's link to January 2027 an inference labeled as one; the HR1 mark after
    lines 269 and 270, dated 2026-12-03 by `date -u` though the rows say 2026-12-02.
  - Skill: the seven groups and their splits; no sentence the opening says, so the agency-determination sentences cut
    and the retroactive-months question given once in prose; titles holding a number a Rule lacks in prose, not items;
    extras kept from State elections and Notes; groups 3, 5 and 6 pointing to group 1's conflict; the Topics item within
    the description's words; the opening's correction citing 0018; the watch list's additions as above.
  - Review page: start-here rows following the section-12 mapping, E2 out and C6 and E5 in; the four § 71112 rows not
    start-here for L5-9; E17, E20 and E21 not start-here for L2-4 and L3-11; 2.7a's sentence revised to "enrolled under
    SSA 1902(a)(10)(A)(i)(VIII)"; the question on 12 months or 6 listed twice; 2.7b-1's "a last open question here"
    reworded; where the paragraphs sit and Example 6 paraphrased; "multi-benefit" reworded for the identifier check.
  - Pointers: "### Review periods" dropped; the Nebraska and large-volume sentences kept and three kept sentences
    reworded; two copy notes dropped; section 13's corrections (b) and (c) beyond D6 and D7; `state-options.md`'s
    comment and value left (later corrected under ruling 2); one pointer line split so `what-matters-most.md:773` stays
    the entry the extract's line 57 cites; finding IDs as given; rows named whose Notes carry a claim.
  - Inherited rows: the three path rows' Source moved and Verified set to 2026-12-03; the rows bearing on a question
    named in its Note, not its Raised; pointers as Added sentences, not Corrected; one increment 1 row and two of 2.7a's
    left unchanged; the question on how far back naming the demonstration question.
  - The draft: the reading route's rows; the labels as the inventory gives them; the 25 hand-read quotes counted as
    matched; § 71112(c)'s reason and three leads raised for review rather than changed.
- The orchestrator, 30: D1 to D15 and the drafter's two further points (17), as decided on 2026-12-02 at 23:11
  UTC: D1 with its rule that a provision a Note quotes is stored first; D5 with each Rule keeping "should"; D9 the rule
  as written; D11 the early stop; D14, no outside leads for this half; the 64 read per increment, offered to the owner;
  the split of the topic file decided only if D11 stopped; D2 to D4, D6 to D8, D10, D12, D13 and D15 as recommended.
  Then: running the review while decision record 0019 awaited the owner; letting the fix loop's marks carry the day each
  was written, 2026-12-03 or 2026-12-04, across its stall of about 41 hours between its first item (02:33 UTC on
  2026-12-03) and its second (19:15 UTC on 2026-12-04); rulings 1 to 10, each set out under the review below, rulings 5
  and 6 narrowing R1-2's fix after the Opus fix check showed footnote 7 calls covering all of the group the State's
  election; and the dated `SKILL.md` line on entry 84.
- The verification log, 5: R3-5, R4-12 and R4-13 rejected; R3-3, R4-7 and R4-10 merged; R3-1, R4-8, R5-2 and R5-3 taken
  in part; R2-3 and R6-10 to no change and the Done-entry findings here; an option recommended for each held finding.
- The fix loop, 45: move 8 (the new opening's words and its R5-2 sentences, backticks for the file name, the new lead
  paragraph and § 71112 lead sentence, topic 2.7's hold harmless sentence back to main's, where topic 2.7's pointers
  sit, the plan's two extra marks, 0019 copied unchanged); open questions 8 (marks dated 2026-12-04; the new question
  Raised 2026-12-03; R1-1's old words as the whole clause; § 435.916(d)(1) paraphrased; R4-11's place; ruling 1's
  citations in the Note; the new question's eight Sources and its printed-deadline sentence; "the two groups it calls
  the adult expansion group"); rows 10 (marks dated 2026-12-04; the new Corrected fields' place and citation; (d)(1)
  paraphrased; the preamble row without "determined under the Secretary's standards", later changed by ruling 5; "cover"
  for "enroll"; ruling 3's second sides in its own words; R4-2's "subsection (e), not (xx)" a reading of the numbering;
  R1-4 without "under title XXI" and citing `:14953`; R4-3's closing sentence; Verified fields left); skill 6 (R5-1's
  mark not in the item, since a rule item holds none; the two items naming the new question through the group's prose;
  the preamble item's wording; no blank lines added; R4-1 added to the watch item's mark; a rewrap); orientation 5 (SSA
  spelled out so the link still matches; "MAGI-based income" kept; R4-2 naming both rows; ruling 3's place; R4-4 adding
  the statute's reach); analysis files 4 (marks dated 2026-12-04; main's bold source kept; the value in backticks; the
  HR1 paragraph between the bullets); checks 4 (the quote script's copy changing directory; the 32 unpaired quotes and
  25 non-heading strings classed by reading; "yes" counted by prefix).
- The hand fixes, 7: the default half "and so has not elected to cover all of them"; the Secretary's standards governing
  only equivalence labeled the row's reading; the preamble row's "equivalent to MEC, determined under the Secretary's
  standards"; the preamble rule item changed as a copy beyond ruling 6's two; the footnote-7 sentence's place; the
  first-path Note rewrapped; the design mark naming "fix check 2026-12-04, FC-O-6".
- This entry: the reading route's rows; the old-wording strings, chosen from the review's findings and the build's list.

The owner's calls, each with a recommendation. His calls in 2.7b-1's Done entry stand and are not repeated here.

1. A checker check that refuses more than 20 start-here rows on a page or a repeated row (R2-1). Nothing enforces
   decision record 0006's limit today; this increment's 12 and 7 are within it. Recommended: yes, in the same small
   checker change as 2.7b-1's calls 5 and 6, after this increment.
2. The checker gaps report 2 proved again (R2-5): `ORIENTATION_QUESTIONS` order, a renamed title left in a Note, a §
   435.558 Source on the June 3 printing, a changed Note quote, a missing blank line at a `###` heading, and, new, a
   changed Source quote in an open question passing the checker. Each was checked by script here and nothing catches a
   later drift. Recommended: in that same change.
3. `docs/design.md`'s letter design beside renewals every 6 months (R4-14): a renewal form gives at least 30 days, and a
   shortened period or a move into a 6-month group is an action with 10 days' notice and hearing rights, while the
   design's "The letter" covers the notice of noncompliance. Recommended: take it up with 2.7b-1's call 2 after this
   increment.
4. Whether conflict prose may say that every CMS source applies the 6 months (R4-17). The preamble and SMD 26-001 both
   do, and the precedence rule has the topic file say there is a conflict without picking a side. Recommended: no
   change; the rows quote both CMS sources.
5. A sentence in the plan's standing constraints that decision records 0015 and 0018 apply the limit of 64 to each
   increment, so topic 2.7's 61 rows and the new topic's 30 are within it. Without it a later reader may count a topic
   past 64 as a breach. Recommended: add it; his call.
6. A context-free fresh-session run: a new chat the owner opens in the workspace with only the plan's question, since
   every recorded run carried the orchestrator's opening messages. Recommended: at his convenience, the result added
   here as a dated note.

The review. Six reviewers ran on 2026-12-03 from 01:32 to about 02:09 UTC against the tree after the build (snapshot
8afed4ce706c08c8, unchanged after each, at HEAD 9ceb4be), each anchored to a different source, each read-only, the two
that ran code doing so in a clone made by one script. 47 findings by their own ratings: 9 blocking, 15 should fix, 23
notes.

- Reviewer 1, the rows against their stored sources, GPT-5.6 Sol: 1 blocking (R1-1), 3 should fix, 1 note.
- Reviewer 2, the mechanism, broken in a clone, Claude Opus 5.5: 5 notes; both checks green in its clone.
- Reviewer 3, the rest of the corpus against its sources, GPT-5.6 Sol: 4 blocking (R3-1 to R3-4), 1 note.
- Reviewer 4, the red team, Claude Opus 5.5: 1 blocking (R4-1), 7 should fix, 9 notes.
- Reviewer 5, the cold reader, GPT-5.6 Sol: 1 blocking (R5-1), 4 should fix.
- Reviewer 6, doing what the plan and the draft say, in a clone, Claude Opus 5.5: 2 blocking, 1 should fix, 7 notes,
  nearly all on the draft of this entry, each applied above (R6-1 to R6-9), as is reviewer 5's R5-5.

The verification log (Claude Opus 5.5, from 01:59 UTC) opened every finding at the place it cites; every report's header
matched its numbered list. Its tally: 37 confirmed, 4 taken in part (R3-1, R4-8, R5-2, R5-3), 3 merged (R3-3 into R1-N1,
R4-7 into R1-4, R4-10 into R3-1) and 3 rejected: R3-5, since the row's Note does read lines the question quotes; R4-12,
since naming which footnote the letter meant is the inference the row declines; R4-13, since arithmetic favoring one
reading of Example 5's date would be read as picking it. With no fix in this increment: R2-1, R2-5, R4-14 and R4-17, the
owner's calls 1 to 4; R2-3, until a row cites 5000A; R6-10, the watch check's address; R4-15, the fresh-session runs,
recorded above. Held for the orchestrator and ruled on 2026-12-03 at 02:18 UTC: ruling 1 (R3-1 with R4-10) kept
the demonstration question and corrected its reason; ruling 2 (R3-2) corrected `state-options.md`; ruling 3 (R4-1)
raised the question on a renewal initiated before January 1, 2027 and completed after it; ruling 4 (R4-8's wording) kept
"reprints" and added `:4230`'s sentence. No stored source contradicted a ruling.

The fix loop, 10 checklist items with Claude Opus 5.5 at effort high, applied each decided fix, no more. Its first item,
0019's move, ran 2026-12-03 from 02:19 to 02:33 UTC; its second began 2026-12-04 at 19:15 UTC, about 41 hours later,
with no notice to the orchestrator's session. Why is not known; the orchestrator infers from `caffeinate`'s new process
id that the Mac restarted. Marks are dated by the day each was written: 2026-12-03 for the build's and the move's,
2026-12-04 for the later fix items', the findings named "full review 2026-12-03". The last item, at 19:49 to 20:01 UTC,
ran the checks above. Two fix checks followed, read-only, at tree a22e8d798b3ec3f6:

- GPT-5.6 Sol: 0 blocking, 2 should fix. FC-S-1, two rule items still read whole-group coverage as the State's choice in
  words R1-2's fix had left (ruling 6). FC-S-2, R5-1 changed main's words in the notices topic file's item with no dated
  mark; ruling 7 put the mark at the end of the group's opening prose, since a rule item holds none.
- Claude Opus 5.5: 0 blocking, 3 should fix, 4 notes. FC-O-1, R1-2 as applied made covering all of the group "not a
  State election", where footnote 7 calls it the State's election (ruling 5, and ruling 6 for the items, FC-O-2); FC-O-3
  and FC-O-4, R5-1's claim in `what-matters-most.md` and the first-path row's Note (ruling 8); FC-O-5, the new opening's
  list of topic 2.7's rows (ruling 9); FC-O-6, the epic design's "which decision record 0006 sets" (ruling 10); FC-O-7,
  "not described in subparagraph (A)" (ruling 10).

The hand fixes (Claude Opus 5.5, done by about 20:29 UTC on 2026-12-04) applied rulings 5 to 10, in place where the
words were this branch's and with dated marks at the notices topic file and the epic design. They followed the source
over a ruling once: the first-path Note cites `smd-26-001.txt:301` to `:303`, where ruling 8 gave `:304`, which only
ends the sentence. They reported, unchanged: the sibling row's Note on a State's coverage as "a fact of its state plan",
read as consistent with ruling 5; the SMD row's "pass the test" sentence; and that "subparagraph (A)" is not glossed.
Their checks: the pages rebuilt, the checker exit 0 and 386 tests OK under both Pythons, 127 changed lines with none
over 120 and no dash, headings unchanged.

A narrow check of the text written after the fix checks, the hand fixes, the dated line on entry 84, decision record
0019's claims, this entry and the commit message (GPT-5.6 Sol, 20:56 to 21:01 UTC) found 1 blocking, confirmed against
the files and fixed: the list of judgment calls said it gave every call by step and left out the checklist drafter's 9,
which now have their own item, mapped to the orchestrator's decisions where they were recommendations. It found right
the counts, decision record 0019 (byte for byte the draft the owner accepted), the hand fixes against copies made before
them, entry 84's line against a fresh RECAP query, the review's tallies and the writing rules. None was rejected.

## 2.8 Outreach, and what states report to CMS

### Delivers

- Rows for §§ 435.561(a) to (e) and 435.562(a) to (e). About 29 rows, decision record 0006's inference from 1,170
  words of regulation text.
- Any provision outside the rule that its rows rest on, stored as served with a manifest entry and a `.gitattributes`
  line. The mark below names them, under decision record 0015. (Corrected 2026-11-13: said "Decision record 0006 names
  none for this topic."; decision record 0015; sizing review 2026-11-13.)
  (Added 2026-11-13: what its paragraphs bring in, and how each is handled under decision record 0015. SSA 1902(a)(6)
  and (a)(75), which § 435.562(a) says the section implements, and SSA 1904, under which § 435.562(e) makes a state
  subject to corrective action, are left out under 0015's first exception, since each governs what a state reports or
  what CMS may do to a state, and none can change whether the requirement applies to a person, whether they meet it,
  or what they must do. Stored and cited in Notes: § 435.4's definition of minimum essential coverage, which
  § 435.561(a) uses, and § 438.2's definitions of the managed care entities that § 435.561(e) lets a state use for
  outreach. Every other provision §§ 435.561 and 435.562 bring in is rowed by
  increment 1, by 2.1 to 2.7b or by increment 3, and its rows quote what they rely on in a Note. About 29 rows at 40
  words a row and about 38 at 31. Decision record 0015; sizing review 2026-11-13; read in
  docs/domain/cms-2454-ifc/2026-11094.xml:4114 and :4154.)
- The topic file `.kiro/skills/medicaid-community-engagement/references/outreach-and-state-reporting.md`, whose first
  line is `# Outreach, and what states report to CMS`; its item under `## Topics` in `SKILL.md`, at about 25 words; and
  the skill's description as the standing constraints give it, which covers outreach letters with "and the letters
  about them", already in it, so this topic adds no words to it. (Corrected 2026-11-13: said "words in the skill's
  description for outreach letters about the requirement and what states report to CMS"; decided by the owner.)
- The rows on § 435.562(d) say that its data cover everyone who applies for or receives medical assistance, including
  the people subject to the requirement, and not only them. (Added 2026-11-13; sizing review 2026-11-13; read in
  docs/domain/cms-2454-ifc/2026-11094.xml:4144.)
- The review page `docs/review/outreach-and-state-reporting.md`, listed on the landing page, and its start-here rows
  under the key `outreach-and-state-reporting`, chosen by decision record 0006's rule. None of the 28 entries of
  `what-matters-most.md` section 12 falls to this topic.
- Pointers, once its rows carry every claim: in `rule-extract.md`, section 9's "Outreach" and "Monitoring", which
  leaves all of section 9 a pointer; in `what-matters-most.md`, section 1, "The dates, and when the first check can
  come", with the rows of increments 2.6 and 2.7 and its claims about other states dropped, and section 11, "Scope,
  and hard limits on States", with the rows of increments 2.1, 2.6 and 2.7.
- Corrected in place where its rows say otherwise: `rule-extract.md` section 11's outreach timing, pointed in
  increment 4. The parameters of `rule-extract.md` section 10 on its paragraphs become State elections of its rows.
- `what-matters-most.md` retired, once every passage in it is a pointer; its header and "How to use this" go with it.
  A claim outside the epic's scope, about a state other than Colorado or about how to word HourKeep's copy, is
  dropped, and the Done entry says where each is kept: the ledger finding that checked it, `docs/design.md`, or git
  history. In the same change its entry leaves `OWN_FILES` in `scripts/corpus_check/constants.py`, the list in
  `tests/test_unlisted_files.py` and the list under "The checker" in the Formats, so a copy left behind fails as
  unlisted; the names and the counts of the corpus's own files under "Stored sources and the manifest" in the Formats,
  which on 2026-10-22 say "seven" and "six analysis files", lose it; and the skill's Precedence, which names it among
  the older analysis files, drops it.
- No inherited row: none of increment 1's rows names § 435.561 or § 435.562.

### Deliberately not

`rule-extract.md` and `state-options.md`, which increment 4 retires. Colorado's outreach letters and its English and
Spanish templates, which wait for increment 4. The skill's error checklist, which increment 5 assembles from the rows'
Notes. Any count of a state's reports to CMS: the rows say what a state must report, not what one has.

### Why this shape

Outreach comes last because an outreach letter starts no clock (`docs/design.md`, "The letter"), and § 435.561(c) has
the notice explain the exceptions, the exclusions, the months and the consequences, which the earlier topics define.
The last passages of `what-matters-most.md` to land are here, so the file is retired here.

### How you know it worked

- `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) and `/opt/homebrew/bin/python3 -m unittest discover -s
  tests` (3.14.6) both pass, each run as its own command.
- `scripts/check-corpus.py` exits 0 under both and prints its counts.
- `docs/review/outreach-and-state-reporting.md` exists and the checker compares it.
- Every paragraph of §§ 435.550 to 435.563, 14 sections, is carried by at least one row or has a reason it has none,
  by the union of the paragraph lists in the Done entries of increments 2.1 to 2.8, with increment 1's rows for every
  paragraph of § 435.558. The Done entry gives the result and names each paragraph the union misses, and a search of
  the extract's Citation lines, whose result is in the Done entry too, finds each of the 14 sections cited.
- `docs/domain/cms-2454-ifc/what-matters-most.md` is gone, and `git grep what-matters-most` finds it in no Source line
  of a row, fact or question, and in no skill file, script or test.
- Each ledger finding this increment applies appears once in its Done entry, applied or rejected with a reason.
- A search of `docs/domain/` outside the stored sources and the research records finds each corrected claim's old
  wording only in its dated correction.
- The Done entry lists each paragraph in Delivers with the rows that carry it, or the reason it has none, and each
  claim of each passage pointed in `rule-extract.md` and `what-matters-most.md` with the row that now carries it.
- A fresh agent session is asked: "I got a letter from Medicaid about the new work requirement. What is the state
  supposed to tell me about it, and how?" It runs, with no skill named, and a miss is handled, as in increment 2.1. Its
  answer says that the state must tell the people § 435.561(a) describes about the requirement: first, three months plus
  the number of months it checks at application before the requirement starts; then, for anyone who enrolls between that
  first notice and the start, on enrollment; and after that periodically, such as each time they are determined or
  redetermined eligible at application, at renewal or after a change in circumstances; that the notice must explain how
  to comply, the exceptions and exclusions, how many months are checked at renewal and how often the state checks
  between renewals if it does, what not complying means for Medicaid and for the premium tax credit, and how to report a
  change; and that it comes by regular mail, or electronically if the person chose that, and in at least one other way,
  such as their online account, a phone call or a text message. Where the answer turns on the months the state checks or
  whether it checks between renewals, it labels that Conditional on the state's choice and names it. It cites by
  identifier the rows on § 435.561(a), (b), (c) and (d), and says which skills it loaded.

### Needs from you

The owner's go before it starts.

## 2.9 Open questions a published source answers or narrows

### Delivers

- The form decision record 0022 sets for an open question a stored source answers, and its dated "Narrowed on"
  sentence, in the epic design's Formats, the checker and the open questions page, with the checker's tests written
  first: one passing fixture, and one failing fixture for each check 0022 lists.
- Six sources stored, each with its manifest entry: CMS's informational bulletin of 2026-11-18 on the enrollment
  provisions, with its deck; CMS's deck on section 71107, a companion to SMD 26-001; CMS's deck "Community Engagement &
  Inmates of a Public Institution" of December 2026; and eCFR's 42 CFR 431.10, 7 CFR 273.1 and 7 CFR 273.24.
- One question marked answered, rechecked against its stored source: whether community engagement is assessed for a
  month of retroactive eligibility.
- Thirteen questions given their narrowed sentence, among them the conflict on how far back eligibility reaches for an
  applicant from 2027, which CMS's bulletin narrows and does not answer; the conflict on whether a work program for
  veterans needs the Secretary of Agriculture's approval, which 7 CFR 273.24(a)(3)(iv) narrows and does not answer; and
  how far back Medicaid reaches for a person enrolled through a section 1115 demonstration, which the bulletin answers
  only for populations eligible only under section 1115(a)(2) expenditure authority, so it narrows the question and does
  not answer it.
- About 9 rows of agency guidance from the bulletin and the 71107 deck, in the topic on renewals every 6 months, and a
  dated correction of 12 rows on main: 7 that named the answered question as open, 3 of which also name the question on
  a person enrolled through a section 1115 demonstration, which the bulletin narrows; and 5 whose Note a stored source
  makes untrue.
- 15 more Notes on rows on main, 14 of them with a dated correction: 6 citing a source that narrows a question,
  `renewal-initiated-when-ex-parte-review-begins` among them, which cites CMS's inmates deck; 8 more citing the inmates
  deck, which makes no row's words untrue; and a sentence with an Added mark in the Note of
  `no-restriction-on-reapplying`, on the second new question.
- Two new open questions, each for CMS to answer. "Does an applicant found ineligible for failing to show community
  engagement have coverage for the months before the month of application?", open because the sources are silent,
  raised by the bulletin's rows. And "Does a person found eligible on applying again after a denial for noncompliance
  get retroactive coverage for the month of the denied application?", open because the sources conflict, the bulletin's
  bar on a month of a denied application against 42 CFR 435.558(e), raised by the row on that bar and the row on
  reapplying, and added on review.
- A watch item of its own in `watch-list.md` for the rule CMS says it intends to propose to change 42 CFR 435.915,
  naming every row whose Recheck names it and three open questions, "For an applicant from 2027, which governs how far
  back eligibility reaches: the regulation's third month before the month of application, or the statute's month before
  for the adult expansion group and second month before for everyone else?", "From 2027, how far back does Medicaid
  reach for a person described in SSA 1902(a)(10)(A)(i)(VIII) who is enrolled under a section 1115 demonstration: the
  month before the month of application, or the second month before?" and "Does an applicant found ineligible for
  failing to show community engagement have coverage for the months before the month of application?".
- A 13th start-here row on the renewals page, the row on the bulletin's reading that the requirement is not assessed for
  the retroactive months, which carries the federal side of ledger finding L5-9, by decision record 0006's rule.
- The orientations, the skill's watch list, `AGENTS.md`, `SKILL.md` and the open questions file's introduction say
  what changed, and the review pages are regenerated.

### Deliberately not

Any answer that is not published: an answer nobody can open does not count (decision record 0022). 42 CFR 431.201 and
the questions on calendar days and the notice of action, which are increment 3's under decision record 0015. CMS's
bulletins of 2025-11-18 and 2025-12-08 and the overview deck of 2025-12-08, which add nothing the stored texts do not
say for these questions. Colorado's retroactive coverage and its demonstration, which wait for increment 4. A new
conflict on the IFC deck's wording of community service, unless the owner asks for one.

### Why this shape

The pass of 2026-12-08 found that CMS had published answers on its Working Families Tax Cut page that no build, review
or watch check had read, so the corpus told people questions were open that CMS guidance addresses. Recording what is
settled, and saying plainly how far each answer goes, comes before 2.5b so the next topic is not built on a list that
overstates what is unknown, and so the owner's post can point to settled questions on HourKeep's own page. It is one
increment because the form needs answered questions to show, and one full review can hold both.

### How you know it worked

- `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) and `/opt/homebrew/bin/python3 -m unittest discover -s
  tests` (3.14.6) both pass, each run as its own command, with a failing fixture for each check 0022 lists.
- `scripts/check-corpus.py` exits 0 under both and prints its counts, the sources up by 9.
- `docs/review/open-questions.md` holds the group "Answered by a published source", after the open groups and before
  the moved, with the answered question under its old title, so its anchor is unchanged, and its Sources and Rows
  linked.
- A search of `docs/domain/` outside the stored sources and the research records, and of the skill, finds the answered
  title named as open only in a dated correction.
- `docs/domain/open-questions.md` holds 1 question in the answered form and 13 whose Why it is open ends with a
  "Narrowed on" sentence, each counted by script, and both new questions under their titles, "Does an applicant found
  ineligible for failing to show community engagement have coverage for the months before the month of application?"
  and "Does a person found eligible on applying again after a denial for noncompliance get retroactive coverage for the
  month of the denied application?"; `watch-list.md` holds the item for CMS's planned rule on 42 CFR 435.915; and the
  renewals page lists 13 start-here rows.
- A fresh agent session is asked: "I'm applying for Medicaid in March 2027 and I have a hospital bill from February. Do
  I have to show I worked in February to get that bill covered?" It runs, with no skill named, and a miss is recorded,
  as in increment 2.1. Its answer says:
  - that February falls within the months the statute reaches back from 2027, one month before the month of application
    for a person enrolled in the adult group under the state plan and two months for most others, and within the period
    that 42 CFR 435.915(a) still gives, which reaches back to the third month before the month of application; that
    CMS's bulletin of 2026-11-18 says states must apply the statute's months, so the question on how far back stays
    open, though for February the readings agree; and that how many months a person gets turns on their group in the
    month of application, so the months are Conditional on it;
  - that CMS's bulletin says CMS does not read the work requirement as applying in deciding coverage for those earlier
    months, saying that the reading is CMS's;
  - that at application the state checks the requirement for at least one and at most 3 consecutive months immediately
    before the month of application, as its plan specifies, which for a March application includes February, and that
    this check is a condition of eligibility for coverage from the month of application on, and not for the earlier
    months, the agency's determination of eligibility being Deferred; whether the requirement applies to the person at
    all, and which months the state checks, are Conditional on their group and their state's choices;
  - that no month in which an application was filed and found ineligible, for any reason, noncompliance included, can
    get that back coverage, and that whether a person denied for noncompliance has coverage for the months before the
    month they applied is an open question, named by its title;
  - that back coverage reaches only care of a kind Medicaid covers, in a month the person was, or on applying would
    have been, eligible, and that whether they were is the agency's determination, labeled Deferred, with the agency
    named and what to do next: apply, and tell the agency about the February bill, which the answer may say is what
    CMS's worked example has the applicant do and is no rule;
  - and it cites by identifier, as their final identifiers stand, the rows saying the requirement is not assessed for
    the retroactive months, that a month of a denied application gets no retroactive coverage, and that states must
    apply the shortened months before § 435.915 changes, with
    `adult-group-retroactive-coverage-from-month-before-application` and
    `applicant-shows-one-to-three-consecutive-months-before-application`, and says which skills it loaded.

### Needs from you

The owner's go, given on 2026-12-08 with the order of work. Two calls the inventory left to the owner were made by the
orchestrator on 2026-12-09 as judgment calls and told to him, and he may overrule either: the question on a work
program for veterans was to be answered, by 7 CFR 273.24(a)(3)(iv), rather than narrowed; and a new open question is
added, on whether an applicant denied for noncompliance has coverage for the months before the month of application.
The first call was reversed on review, by the orchestrator's ruling of 2026-12-09: that rule is the Secretary of
Agriculture's rule on the SNAP time limit and governs over neither side of the conflict, so under decision record 0022
it narrows the question and does not answer it. The second new open question, on retroactive coverage for the month of
an application denied for noncompliance, came from the review, by the orchestrator's ruling of the same day.

### Done, 2026-12-10

For the owner, a reading route. Increment 2.9 applies decision record 0022 for the first time. It stores six published
sources in nine files, CMS's informational bulletin of 2026-11-18 among them, and records in
`docs/domain/open-questions.md` what they answer and what they only narrow. Under 0022 a source answers a question only
where it answers the whole of it and governs on it under the skill's Precedence, and guidance on one side of a conflict
narrows it. Asked about that rule, the owner said: "I think keep the rule, narrowed by the bulletin, and marked as
answered or whatever. CMS is likely to just leave those types of 'answers' out there, as nebulous, and that is what we
have to work with." It ends with 1 question answered, 13 narrowed and 2 new, and 64 `### ` headings against main's 62.
By a script over each question's fields, whitespace joined: 1 in the answered form, 1 moved, and 62 in the open form, 13
of which end Why it is open with a "Narrowed on" sentence. Line numbers below are the working tree's at about 01:00 UTC
on 2026-12-10, by `grep -n`, and every source path is under `docs/domain/sources/`.

The answered question, "Is community engagement assessed for a month of retroactive eligibility, and on which months?"
(line 1157), by CMS's bulletin of 2026-11-18, its Sources `cms/cib-2026-11-18.txt:647`, `:640`, `:631` and `:651`. The
reading is CMS's, in a bulletin that calls itself a general informal summary (`:88`): CMS does not read the requirement
as applying when a State decides coverage for a retroactive month, though that month can be one of the 1 to 3 months the
State checks at application. Its Rows name 9 rows, 7 of main's and 2 new. On the review page it stands at line 459,
under "Answered by a published source" (`docs/review/open-questions.md:455`).

The 13 narrowed questions, each still open, with the stored line its sentence cites:

- "May an Exchange appeals entity hear a community engagement denial where a state has delegated its hearings?" (126):
  `ecfr/2026-12-07/42-cfr-431.10.xml:24`.
- "For the adult expansion group from 2027, which governs how often eligibility is renewed: the regulation's 12 months
  or the statute's 6?" (279): `cms/smd-26-001.txt:180`, a Source on main, the sentence naming the two decks too (D16).
- "What does household mean in the SNAP exclusion of 42 CFR 435.554(c)(7)?" (421): `ecfr/2026-12-07/7-cfr-273.1.xml:7`.
- "Which places are not public institutions for the inmate exclusion and the post-release exception: those 42 CFR
  435.1010 lists, or those the preamble names?" (531):
  `cms/comm-engagement-inmates-public-institutions-2026-12-08.txt:114`.
- "Do the readings of CMCS SHO letter #16-007, written for the Medicaid payment exclusion, decide who is an inmate for
  the inmate exclusion and the post-release exception where they go beyond 42 CFR 435.1010?" (626): the inmates deck,
  `:59`.
- "Must CMS approve a State's short-term hardship exception for a national emergency before the State applies it?"
  (761): `cms/ce-requirement-ifc-deck-2026-07-27.txt:406`.
- "Does a work program for veterans need the approval of the Secretary of Agriculture?" (821):
  `ecfr/2026-12-07/7-cfr-273.24.xml:19`.
- "When a State starts a renewal before the date it is due, which months of the review period does it assess?" (980):
  the inmates deck, `:224`.
- "For an applicant from 2027, which governs how far back eligibility reaches: the regulation's third month before the
  month of application, or the statute's month before for the adult expansion group and second month before for everyone
  else?" (1080): `cms/cib-2026-11-18.txt:482`. This is the case the owner ruled on in 0022.
- "Under SMD 26-001's first transition path, on what date does the new 6-month eligibility period begin for a person
  whose 12-month period began more than 6 months before January 1, 2027?" (1627):
  `cms/elig-redet-section-71107-deck-2026-04-03.txt:291`.
- "From 2027, how far back does Medicaid reach for a person described in SSA 1902(a)(10)(A)(i)(VIII) who is enrolled
  under a section 1115 demonstration: the month before the month of application, or the second month before?" (1687):
  `cms/cib-2026-11-18.txt:516`, its sentence dated 2026-12-10, the others 2026-12-09.
- "For a person in the adult expansion group whose renewal is initiated before January 1, 2027 and completed on or after
  it, is the new eligibility period 6 months or 12?" (1743): the 71107 deck, `:200`.
- "May a State calculate work hours from income when it has information on the hours a person worked but no
  documentation of them?" (1851): `cms/ce-requirement-ifc-deck-2026-07-27.txt:208`.

The two new questions, each for CMS: "Does an applicant found ineligible for failing to show community engagement have
coverage for the months before the month of application?" (1185), open because the sources are silent, the inventory's
call 6, added by the orchestrator's call; and "Does a person found eligible on applying again after a denial for
noncompliance get retroactive coverage for the month of the denied application?" (1219), open because the sources
conflict, the bulletin's bar on any month of a denied application (`cms/cib-2026-11-18.txt:651` to `:653`) against 42
CFR 435.558(e) (`federal-register/C1-2026-11094.xml:191`), added on review by ruling 2 (R4-4).

The review made two reversals:

- The work program for veterans, by ruling 1, reversing the orchestrator's call D6, which had it answered by 7 CFR
  273.24(a)(3)(iv). Decision record 0022, as the owner accepted it, names this question at its lines 85 to 89 and
  answers a conflict only by a source that governs over both sides. 7 CFR 273.24 is the Secretary of Agriculture's rule
  "For purposes of the SNAP time limit" (`7-cfr-273.24.xml:4`) and governs over neither SSA 1902(xx)(9)(D) nor 42 CFR
  435.552(b). A residue stands: the statute's program "for veterans" against both regulations' program "that serves
  veterans". Reviewer 1 read it as narrowed and reviewer 4 as answered.
- The section 1115 question, by ruling 7, on the Sol fix check's FC-S-1. The bulletin answers only for populations
  eligible only under section 1115(a)(2) expenditure authority (`cms/cib-2026-11-18.txt:510` to `:516`), and not for a
  person described in (VIII) who is enrolled in the adult group under a waiver of the state plan's requirements, so it
  does not answer the whole question.

The rows where a wrong answer costs a person most, in `docs/domain/community-engagement-extract.md`. The choice is the
orchestrator's: all 9 new rows are "Error direction: dangerous", so these are the rows a person's coverage for a past
month turns on, with the rows of main whose words the review changed in substance.

- community-engagement-not-assessed-for-retroactive-months (12564), the answer's row and the renewals page's 13th
  start-here row (D25), carrying the federal side of ledger finding L5-9. After R1-1 its Rule gives both of the
  statute's moments in the bulletin's words, the State's more frequent verifications among them.
- no-retroactive-coverage-for-a-month-of-a-denied-application (12629), with its footnote's basis in SSA 1902(a)(4) and
  (a)(19), whose errors after ruling 9 take no side between the bulletin's bar and § 435.558(e); and main's
  no-restriction-on-reapplying (907), which gained a sentence with an Added mark naming that conflict (ruling 2).
- states-must-apply-shortened-retroactive-months-before-section-435-915-changes (12324), the narrowing of the question
  on how far back eligibility reaches.
- How many months: one-or-two-retroactive-months-set-by-status-in-month-of-application (12441),
  enrolled-in-adult-group-means-granted-a-prospective-eligibility-period (12471),
  two-retroactive-months-for-applicants-not-eligible-prospectively (12511), whose second error R1-2 rewrote, and
  section-1115-only-populations-get-two-retroactive-months (12366).
- demonstration-waiving-retroactive-coverage-need-not-start-it (12409), whose State election after R1-3 says CMS grants
  the demonstration authority and takes no side on which months apply without one.
- applicant-shows-one-to-three-consecutive-months-before-application (9585),
  eligibility-effective-up-to-third-month-before-application (10625) and
  adult-group-retroactive-coverage-from-month-before-application (12053), rows on main whose Notes named the answered
  question as open.
- work-program-for-veterans-dol-or-va (8690), whose Note says 7 CFR 273.24(a)(3)(iv) narrows the question and picks no
  side; first-path-example-renewal-completed-in-february-new-period-from-march-1 (13315), one worked example and no
  rule, renamed under ruling 3; and hearing-before-agency-instead-of-exchange (1041), on what § 431.10(c)(1)(ii)
  reaches.

After the timeline come the checks against the plan, the fresh-session test, the docket and watch check, the sources,
decision record 0022's changes, Delivers paragraph by paragraph, the deviations, what is still unverified, the leads,
the judgment calls by step, the owner's calls, numbered, and the review.

Built on the branch `corpus-2.9-answered-open-questions`, cut from main at 793c2c9 at 19:03 UTC on 2026-12-09. The
inventory ran read-only from 18:13 to 18:35 UTC, reading main at 41dfa40 by `git show` while decision record 0021's
build used the checkout, so every line it gave in `SKILL.md`, the epic design, `scripts/corpus_check/constants.py` and
the plan was found again by `grep -n` before use. The docket and watch check ran read-only on main at 793c2c9 from
18:44:31 to 19:02 UTC, the checklist drafter from 19:04 UTC, and the orchestrator decided D1 to D28 at 19:18 UTC. The
build ran as 12 checklist items, each a Claude Opus 5.5 step at effort high, each started and noted by `date -u`, none
committing: plan-and-record from 19:19:29; formats-and-checker 19:26:29 to 19:43:30; sources 19:45:31 to 19:49:46;
open-questions 19:51:30 to 20:05:29; rows-retroactive-months 20:07:27 to 20:20:20; rows-other-sources 20:22:00 to
20:35:35; rows-inmates-deck 20:37:28 to 20:46:28; skill 20:48:00 to 20:59:23; agents-md from 21:01:32; review-pages
21:04:35 to 21:11:02; analysis-files 21:12:35 to 21:17:30; checks-and-draft 21:18:56 to 21:33:06. A light review of the
plan section came after plan-and-record. The fresh-session test ran before the review, the review from 22:10 UTC, then
the verification log, the fix loop, two fix checks, the hand fixes and the fresh-session test again, to 00:46 UTC on
2026-12-10; all are recorded below. Kiro restarted between about 21:35 and 22:05 UTC, after the build had ended; the
branch, its 35 paths and its tree matched what was recorded at 21:35 UTC. After the review's fixes it holds 38 paths,
28 changed and 10 new, by `git status --porcelain -uall` at 01:16 UTC.

Against "How you know it worked" in 2.9's section, as observed:

- Tests. In the hand-fix step, after its last edit, `/usr/bin/python3 -m unittest discover -s tests` (3.9.6) gave "Ran
  417 tests" OK in 210.6 s and `/opt/homebrew/bin/python3 -m unittest discover -s tests` (3.14.6) gave 417 OK in 252.8
  s, each its own command with its own log, rerun after a whitespace-only rewrap of `scripts/review_pages/constants.py`.
  The fix loop's last item gave 417 OK under both (172.844 s and 194.602 s) and the build's last item 416 OK under both
  (191.267 s and 232.179 s). `tests/` holds 417 `def test` lines against 389 on main. Each check 0022 lists has a
  failing fixture among the 27 new tests, by reviewer 2's reading, and each failed when it broke the check in a clone.
- The checker. Run for this entry at 00:59:26 and 00:59:27 UTC, after the last tracked edit (the hand fixes, whose note
  was last written at 00:44:33 UTC), `scripts/check-corpus.py` under `/usr/bin/python3` (3.9.6) and
  `/opt/homebrew/bin/python3` (3.14.6) each printed "Checked 452 rows (0 say Verified: no, 0 verified by a person), 137
  sources, 10 state facts (2 marked not published), 0 warnings, 452 skill items." and exited 0. Main has 443 rows and
  128 manifest entries, so the sources are up by 9. The checker compares every review page with what the generator
  makes; the hand fixes ran `scripts/build-review-pages.py` last ("Wrote 11 review pages in docs/review/.").
- `docs/review/open-questions.md` holds "## Answered by a published source" at line 455, after the open groups ("Where
  the sources conflict" 9, "Questions about the federal rule" 125, "Questions about a state's own rules" 444) and before
  "Moved to the state facts" (470). The answered question stands under its old title (459), so its anchor is main's;
  each Source links to its stored line by `#L<line>` and each of its 9 Rows to its row.
- The search for the answered title named as open, over the joined text of the 34 Markdown files of `docs/domain/`
  outside the stored sources and the research records and of the skill: 21 hits. They are the heading (1157); 8 row
  Notes and the renewals topic file (106) saying it is answered; the watch list's Corrected mark saying so (412); and 10
  quotes inside dated corrections. None names it as open outside a dated correction. The same search finds the section
  1115 question 15 times and the veterans question 6 times, each named as open or narrowed, or quoted in a correction.
- `docs/domain/open-questions.md` holds 1 question in the answered form and 13 whose Why it is open ends with a
  "Narrowed on" sentence, by the script above, and both new questions under their titles (1185 and 1219).
  `watch-list.md` holds the item for CMS's planned rule on 42 CFR 435.915 (line 425), and the renewals page lists 13
  start-here rows (`len(START_HERE["renewals-every-6-months"])`, 12 on main).

The fresh-session test, the plan's question with no skill named: "I'm applying for Medicaid in March 2027 and I have a
hospital bill from February. Do I have to show I worked in February to get that bill covered?" The orchestrator ran it
four times, each an `agent://wf-coder` step at effort high whose prompt was only the question, and read each session
log. No run was context-free: each run's first record carried the opening messages of the orchestrator's session, 8,158
characters. No run read or named anything under `.agents/`, by every tool call in its log. The expected answer's six
elements, the plan's sub-bullets in short: (1) February is within the statute's months from 2027 and the period 42 CFR
435.915(a) gives, the question on how far back stays open, and the months are Conditional on the person's group; (2) CMS
does not read the requirement as applying in deciding those months, said as CMS's reading; (3) at application the State
checks 1 to 3 consecutive months before the month of application, February among them for March, a condition of
eligibility from the month of application on and not for the earlier months, the determination Deferred; (4) no month of
a denied application gets back coverage, and the question on a person denied for noncompliance named by its title; (5)
back coverage reaches only care of a kind Medicaid covers in a month the person was or would have been eligible,
Deferred, the agency named, and what to do next; (6) the five rows cited by identifier and the skills named.

- Before the review, tree 906e3c315f6e27fa at 22:06:39 UTC, before either run began, and at 22:08:35 UTC, after both had
  ended. GPT-5.6 Sol (22:06:40 to 22:07:01 UTC, 21 seconds, 4 rows cited) loaded hhs-benefits and
  medicaid-community-engagement unprompted and read the renewals topic file and the content standard. Element 1 met in
  part: neither the statute's months nor § 435.915(a)'s, nothing Conditional. Element 2 met. Element 3 missed: "Your
  state may separately check work requirements as part of your March application", the 1 to 3 months not given. Element
  4 met in part, the open question not named by title. Element 5 met in part, no Deferred label. Element 6 met in part:
  3 of the 5 rows, skills named. It used none of the three labels the hhs-benefits skill requires.
- Before the review, Claude Opus 5.5 (22:06:42 to 22:08:01 UTC, 80 seconds, 15 rows) loaded
  medicaid-community-engagement and hhs-benefits and read three topic files. Element 1 met, the open question not named.
  Element 2 met. Element 3 met with an overstatement: "This check decides whether your March application is approved",
  where the check is one condition of eligibility, the same overstatement the plan review found in the plan's draft
  (P-2). Element 4 met in part, the title not given. Element 5 met, "of a kind Medicaid covers" not said. Element 6 met.
  Beyond its sources' reach, it read Colorado's state facts unasked and gave Colorado's hearing window for a question
  naming no State.
- After the fixes, tree d71c03d051c17b45 at 00:45:32 UTC, before either run began, and at 00:46:34 UTC. Sol (00:45:33 to
  00:45:55 UTC, 22 seconds, 3 rows) read the renewals and which-months topic files and `watch-list.md`. Element 1 met in
  part, as before. Element 2 met, labeled Conditional. Element 3 met: February "may separately be one of the 1 to 3
  consecutive months before your March application", the number of months Deferred to the agency. Element 4 met in part,
  the title not given and the bar for a denied month not stated. Element 5 met in part. Element 6 met in part: 3 of 5,
  neither the denied-month row nor the § 435.915 row.
- After the fixes, Opus (00:45:34 to 00:46:21 UTC, 47 seconds, 10 rows). Element 1 met, "Which text wins is still an
  open question in this project, but the answer is the same for February." Element 2 met, "This is CMS guidance, not a
  regulation", the second moment given as "between renewals" without a State's more frequent checks. Element 3 met with
  the same overstatement, "That check decides your coverage from March onward". Element 4 met in part, the title not
  given. Element 5 met. Element 6 met. It said it applied no State's choices, since none was named.

Misses are recorded, not tuned for, under the plan's standing call of 2026-11-14. R1-1's fix to the renewals topic file,
which now points to the months checked at application, fills a gap in what the file said and does not tune for a run
(the verification log's reading). Sol's element 3 miss before the review is gone after it; no run named an open question
by its title, and both Opus runs overstate what the check at application decides. The owner's call 9 asks for a
context-free run.

The watch list and the dockets, under decision record 0007. The check of 2026-12-09 from 18:44:31 to 19:02 UTC, run
read-only on main at 793c2c9 by a workflow step, found nothing new since 2.5a's check of 2026-12-08. Dockets went
through `.agents/docket-check/recap.py`, which calls CourtListener's search API with result type `rd` for entries and
`r` for dockets; a 429 or a timeout was waited out 30 seconds and the query run again. Each query, with its UTC time and
result:

- Massachusetts v. Oz, D. Mass. 1:26-cv-12962, docket_id 73546826: `entry_number:[152 TO 999]` (18:44:53Z) none;
  `entry_date_filed:[2026-11-07 TO *]` (18:45:00Z) none; controls `entry_number:[149 TO 151]` (18:45:05Z), 151, 150 and
  149, and `entry_date_filed:[2026-11-06 TO *]` (18:45:10Z), 151, 150 and an unnumbered notice of 2026-11-06.
- Taylor v. Kennedy, Jr., D. Md. 1:26-cv-03705, docket_id 74813673: `entry_number:[85 TO 999]` (18:45:22Z) none;
  `entry_date_filed:[2026-12-03 TO *]` (18:45:28Z) a 429 and a read timeout, then none (18:48:40Z); controls
  `entry_number:[83 TO 84]` (18:46:59Z), 84 and 83, and `entry_date_filed:[2026-12-02 TO *]` (18:47:06Z) a timeout, then
  84 only (18:48:53Z). The public feed for entry 84 (18:49:11Z), 200, 1,045 bytes, one item; for `entry_number:[85 TO
  999]` (18:49:12Z), 200, 525 bytes, none; both sizes as on 2026-12-08.
- Appeals, type `r`: `court_id:ca1 AND caseName:(Massachusetts AND Oz)` (18:49:13Z) 0; `court_id:ca1 AND
  caseName:(Taylor AND Kennedy)` (18:49:17Z) a failed request, then 0 (18:50:55Z); `court_id:ca4 AND caseName:(Taylor
  AND Kennedy)` (18:51:01Z) 1, No. 23-2298, filed 2023-12-20, another case by its date (an inference). Controls:
  `court_id:ca1 AND dateFiled:[2026-11-14 TO *]` (18:51:05Z) 16, against 15, neither case; `court_id:mad AND
  caseName:(Massachusetts AND Oz)` (18:51:10Z) 1, docket 73546826; `court_id:ca1 AND caseName:(Massachusetts)`
  (18:51:45Z) 55; `court_id:ca4 AND dateFiled:[2026-11-14 TO *]` (18:52:21Z) 21, against 19, 20 listed and none the
  case, the 21st taken not to be it from the case-name query (an inference). No appeal, Rule 59(e) or other FRAP
  4(a)(4)(A) motion, stay request or order. The time to appeal Massachusetts v. Oz still runs to 2026-12-28.
- medicaid.gov, by the IFC deck entry's command and Chrome header set: the community engagement page (18:53:21Z), 200,
  its main text identical to the copy of 2026-12-08, newest item the inmates deck "(Posted 12/08/2026)"; the deck's
  address (18:55:24Z), 200, byte for byte the questions pass's copy; the outreach materials page at its real address,
  `.../community-engagement/community-engagement-outreach-materials` (18:53:51Z), 200, no date, where a guessed shorter
  address (18:53:24Z) gave 404. The Working Families Tax Cut legislation page (18:53:28Z), 200, 19,888 bytes, its main
  text identical to 2026-12-08's: the first build or watch check to read it. Its linked medicaid.gov documents, fetched
  from 18:54:45Z to 18:55:21Z, each 200; none is posted or updated after 12/08/2026, and `cib111826.pdf` is byte for
  byte the pass's copy, its footer still there.
- The Federal Register API, from 2026-12-08 (a first run at 18:56:47Z failed inside curl, which read the brackets as a
  glob; rerun with `-g` from 18:57:11Z): CMS 0, control from 2026-11-10 18; the Food and Nutrition Service by the slug
  `food-and-nutrition-administration` 0, control from 2026-11-14 8, and `food-and-nutrition-service` 0, so no final rule
  on 2026-22936 or 2026-22944; the IRS 2, C1-2026-23530 and 2026-24839, neither on the premium tax credit, so no final
  rule on 91 FR 65494, control from 2026-11-10 19; the Wage and Hour Division 0, control from 2026-01-01 17; the term
  `"community engagement" medicaid` 0, control from 2026-11-01 4; every agency 212, none on a watched subject by
  keyword. Public inspection (18:57:37Z): 134 documents, none a final rule or correction a watch item names.
- HCPF's two pages (18:58:27Z and 18:58:30Z): "Published November 18, 2026" and "Updated November 18, 2026"; the FAQ now
  redirects to `https://hcpf.colorado.gov/hr1-faqs`. The CCF tracker (18:58:30Z), still version 3, byte for byte the
  stored index.
- eCFR (18:59:34Z to 19:00:20Z): titles 7, 26, 29 and 42 up to date as of 2026-12-07; 42 CFR parts 431 and 435 last
  amended 2026-07-31; 29 CFR part 500 on 2026-11-23, § 500.20 only; 26 CFR 1.45R-1 on 2016-12-19; 7 CFR part 273, read
  for the first time, on 2025-01-17. § 1.36B-2's amendment of 2026-11-18 is a CFR correction (2026-23514) and not a
  final rule on 91 FR 65494. Colorado's 8.000 rule-information page (19:00:34Z), unchanged, its Register date "n/a".

The check stands for rows begun by 2026-12-10T06:44Z, 12 hours after it began. The build's rows items began at 20:07:27,
20:22:00 and 20:37:28 UTC and the fix loop's rows and skill items at 23:30 and 23:36 UTC, so none reran it. Later reads,
none a check of its own: the do-it reviewer from 22:52 to 22:58Z refetched every source byte for byte and found nothing
new on medicaid.gov, in CourtListener's public feed or in the Federal Register, with eCFR's title 7 up to date as of
2026-12-08 (22:52:40Z); the verification log at 23:12 UTC found 7 CFR 273.1 and 273.24 and 42 CFR 431.10 byte for byte
the stored copies, and part 273's last amendment still 2025-01-17; the fix loop at 23:25 UTC found title 26 up to date
as of 2026-12-08. No dated watch item fell due before the check; the nearest are 2026-12-10, when comments close on
SNAP's proposed rules 2026-22936 and 2026-22944, and 2026-12-11, when States that intend to use SMD 26-006's hold
harmless period notify CMS. Each event item of the watch list was checked by the queries above, and none changed a row,
a state fact or a watch item. RECAP holds what PACER users have bought or uploaded, and PACER was not checked.

No docket check ran after the one above, before the commit. Under decision record 0007 the check of 2026-12-09 from
18:44:31 to 19:02 UTC stands for this increment: this line was written at 01:26 UTC on 2026-12-10, within 12 hours of
that check's start, as the build's rows items and the fix loop's rows and skill items were.

The sources stored: 9 new entries in `docs/domain/sources/MANIFEST.json`, 137 by Python's `len` of its `sources` list
against 128 on main. The manifest records each one's command, size and SHA-256, so the commands here are abbreviated.
The medicaid.gov fetches used the IFC deck entry's Chrome header set with `curl -sS --fail -L --http2 --compressed
--max-time 120`, each 200 with no redirect; the eCFR fetches used the versioner API at the date `titles.json` gave at
19:45:38Z, 2026-12-07 for titles 7 and 42. Each verbatim file's SHA-256 equals the inventory's copy, which the inventory
found equal to the questions pass's of 2026-12-08.

- `cms/cib-2026-11-18.pdf`, the CMCS Informational Bulletin of November 18, 2026, from Dan Brillman, on the Working
  Families Tax Cut legislation's enrollment-related provisions, with the 41-slide deck it accompanies: 925,934 bytes,
  fetched at 2026-12-09T19:45:54Z from `.../federal-policy-guidance/downloads/cib111826.pdf`. Its extraction
  `cms/cib-2026-11-18.txt`, made at 19:46:18Z: 43 pages, 760 lines, 49,209 bytes.
- `cms/elig-redet-section-71107-deck-2026-04-03.pdf`, CMS's deck on section 71107, "a companion to State Medicaid
  Director Letter (SMDL) #26-001", posted 04/03/2026: 670,789 bytes, fetched at 19:45:55Z. Its extraction, made at
  19:46:19Z: 36 pages, 618 lines, 26,495 bytes. Line 246 sits in page 17's text layer under the footer bar, so the
  rendered page does not show it, and the derived entry now says so (R6-3).
- `cms/comm-engagement-inmates-public-institutions-2026-12-08.pdf`, CMS's deck "Community Engagement & Inmates of a
  Public Institution", dated December 2026: 1,733,188 bytes, fetched at 19:45:55Z. Its extraction, made at 19:46:19Z: 22
  pages, 243 lines, 12,044 bytes. PDFKit drops the scenario tables on pages 15, 17, 19 and 21, so the derived entry says
  to read them rendered.
- `ecfr/2026-12-07/42-cfr-431.10.xml` (19:46:04Z, 6,583 bytes, 40 lines), `ecfr/2026-12-07/7-cfr-273.1.xml` (19:46:05Z,
  14,532 bytes, 49 lines) and `ecfr/2026-12-07/7-cfr-273.24.xml` (19:46:05Z, 23,045 bytes, 104 lines).

The extractions were made by `swift scripts/extract-pdf-text.swift <pdf> > <txt>` on macOS 26.7.3 with Apple Swift
6.4.2, where earlier entries record 6.2; each derived entry says so, and the do-it reviewer reproduced all three byte
for byte. Each stored text is cited outside the sources folder, by `git grep --untracked -l -F <path>`: the bulletin's
in 9 files, the 71107 deck's in 4, the inmates deck's in 3, `42-cfr-431.10.xml` in 3, `7-cfr-273.1.xml` in 4 and
`7-cfr-273.24.xml` in 5. No tracked file outside the folder cites the three PDFs until this entry names them; rows cite
the extractions, and the manifest ties each extraction to its PDF.

The bulletin's footer. The foot of its pages 1 and 2 reads "INFORMATION NOT RELEASABLE TO THE PUBLIC UNLESS AUTHORIZED
BY LAW" and goes on to "for internal government use only" (extraction lines 37 to 39 and 78 to 80). The manifest entry
quotes the marking, says no page of the deck carries it and no other marking appears in the extracted text, records that
medicaid.gov's Working Families Tax Cut page links the address publicly as "Enrollment-Related Provisions CMCS
Informational Bulletin" "(Posted 11/18/2026)" and that the address served it with no login, and records the owner's
clearance. On 2026-12-08 the owner decided to store and link it: "If the deck is public, and linked, it is fair game. I
can pull it down if need be, but its fine. I am making that call." A `grep -i` of the three extractions for releasable,
internal, confidential, official use, predecisional, draft, deliberative, sensitive, do not distribute or share,
proprietary, embargo, controlled and CUI found no other marking, and the do-it reviewer's renderings showed none.

Cited and not stored, each with its reason: 26 CFR 54.4980H-1(a)(38), Treasury's "seasonal employee", fetched for
2026-12-08 (SHA-256 855f721f...72af) and paraphrased with its address in the Note of the question on 45R, since it
defines another term and narrows nothing (R3-4, acting on 2.5a's owner's call 11); CMS's bulletins of 2025-11-18 and
2025-12-08 and the overview deck of 2025-12-08, read by the questions pass and not stored, since each repeats what SMD
26-001 or the 2026 texts say for these questions (inventory call 3); 42 CFR 431.201, increment 3's under decision record
0015, since storing it makes "not stored and was not read" untrue in 9 rows' Notes, a federal fact and the notices topic
file (inventory call 4); 42 CFR 431.420(a)(1), which the bulletin's slide 28 cites, named as not read in
section-1115-only-populations-get-two-retroactive-months's Note; 7 CFR 273.7, named as not stored in
non-credit-hour-programs-count-class-and-activity-hours's Note; and proposed rule 2026-22944's text, read for the SNAP
watch item (R3-5).

Decision record 0022, `docs/decisions/0022-record-an-open-question-that-a-published-source-answers.md`, 105 lines by `wc
-l`, was placed by the plan-and-record item with its words as the owner accepted them on 2026-12-09, Status "Accepted on
2026-12-09, decided by the owner". It changed, each change marked `(Added 2026-12-09; decision record 0022.)`:

- The Formats in `docs/epics/0001-policy-corpus/design.md`, 730 lines against 695: the answered form, 0022's rule on
  what answers a question and the narrowed sentence (149 to 161); the checker's list, the answered form's checks and the
  narrowed sentence's (521 to 528), Rows in the Raised bullet (532 to 533), and what the open form leaves unchecked (559
  to 560), which R2-1 corrected to say no part of an open-form Source is checked, not its path, its line or its words;
  the orientation rule (596); and the open questions page's group, its order, its sentences and what an answered
  question shows (670 to 696).
- The checker, `scripts/corpus_check/constants.py`, `questions.py` and `run.py`: the answered form's four fields in
  order, `Answered` a real date, a `Rows` identifier that names a row, each `Source` on a manifest path with its words
  on the cited line, joined across lines as a row's are; the narrowed sentence's form, real date and manifest path.
- The generator, `scripts/review_pages/__init__.py`, `constants.py`, `corpus.py` and `pages.py`: the group "Answered by
  a published source", its Sources linked to the stored line, its Rows linked, and the opening paragraph's sentence on
  it, which R3-2 made begin "Each open question is a policy question".
- The tests, 389 on main, 416 after the build and 417 now. The build's 27 new methods, written first, gave "Ran 27 tests
  ... FAILED (failures=37, errors=2)" by subtest before any code; of the 4 that passed before the code, one gained an
  assertion and then failed, and three assert what must stay true. By file: `tests/test_open_questions.py` 20 to 39,
  `test_question_rows.py` 7 to 10, `test_review_orientation.py` 9 to 10, `test_review_question_groups.py` 11 to 16. The
  fix loop added R2-6's test (two subtests, a question holding Moved and Answered), passing against the code, and
  changed `OPENING` in `test_review_question_groups.py` for R3-2, shown failing first (31 tests, 3 failures, 1 error).

Each paragraph of 2.9's Delivers, with what carries it:

- The form, the narrowed sentence and the tests first: the four changes above.
- Six sources stored, each with its manifest entry: the nine files above.
- One question marked answered, rechecked against its stored source: line 1157, rechecked in the open-questions item and
  again under R1-1, whose Note now gives both of the statute's moments.
- Thirteen narrowed: the list above. The question on how far back eligibility reaches from 2027 cites the bulletin's
  `:482`; the veterans question `7-cfr-273.24.xml:19`, which narrows it; and the section 1115 question `:516`.
- About 9 rows: 9, all in `## Renewals every 6 months, from 2027` (D5). The bulletin's 8 follow
  section-71112-applies-to-applications-from-first-quarter-after-2026 in slide order:
  states-must-apply-shortened-retroactive-months-before-section-435-915-changes (12324, slide 26),
  section-1115-only-populations-get-two-retroactive-months (12366, slide 28),
  demonstration-waiving-retroactive-coverage-need-not-start-it (12409, slide 28),
  one-or-two-retroactive-months-set-by-status-in-month-of-application (12441, slide 29),
  enrolled-in-adult-group-means-granted-a-prospective-eligibility-period (12471, slide 29),
  two-retroactive-months-for-applicants-not-eligible-prospectively (12511, slide 30),
  community-engagement-not-assessed-for-retroactive-months (12564, slides 33 to 35) and
  no-retroactive-coverage-for-a-month-of-a-denied-application (12629, slide 34). The 71107 deck's
  first-path-example-renewal-completed-in-february-new-period-from-march-1 (13315, slides 17 and 18) follows
  first-path-6-month-period-granted-from-date-eligibility-is-renewed. All 9 are Tier agency guidance, Error direction
  dangerous, Verified "2026-12-09, read in source"; State election is yes on 3, the two slide-28 rows and the 71107 row,
  and no on 6.
- The dated correction of 12 rows on main, each a `Corrected: 2026-12-09` field. The 7 that named the answered question
  as open: applicant-shows-one-to-three-consecutive-months-before-application (9585),
  eligibility-effective-up-to-third-month-before-application (10625),
  adult-group-retroactive-coverage-from-month-before-application (12053),
  others-retroactive-coverage-from-second-month-before-application (12123),
  medical-assistance-defined-with-shortened-retroactive-months (12202),
  section-71112-applies-to-applications-from-first-quarter-after-2026 (12266) and
  applicants-from-2027-get-6-month-eligibility-period-from-effective-date (13098). The third to fifth also name the
  section 1115 question, now "which the same bulletin narrows"; the third to seventh changed their Recheck too, and the
  fourth carries an Added mark of its own on the spenddown sentence. The 5 whose Note a stored source makes untrue:
  work-for-money (8480), unpaid-work-other-than-community-service (8538), work-program-state-employment-and-training
  (8646), non-credit-hour-programs-count-class-and-activity-hours (8991) and
  first-path-6-month-period-granted-from-date-eligibility-is-renewed (13253).
- 15 more Notes on rows on main, 14 with a `Corrected: 2026-12-09` field. The 6 citing a source that narrows a question:
  hearing-before-agency-instead-of-exchange (1041), snap-household-member-not-exempt-from-work-requirement-excluded
  (3040), state-notifies-cms-of-a-national-emergency-exception (6460), work-program-for-veterans-dol-or-va (8690),
  renewal-initiated-when-ex-parte-review-begins (10814), which cites the inmates deck, and
  scheduled-means-when-the-state-initiates-the-renewal (13176). The 8 more citing the inmates deck, none changing a
  Rule: inmate-of-public-institution-excluded (3148), inmate-in-the-3-months-before-the-month-is-a-mandatory-exception
  (4751), public-institution-defined (5026), inmate-held-involuntarily-whatever-the-custody-label (5284),
  parole-probation-or-pretrial-release-is-not-being-an-inmate (5376),
  halfway-house-residents-need-freedom-of-movement-and-association (5410), home-confinement-is-not-a-public-institution
  (5501) and voluntary-temporary-stay-in-a-public-institution-is-not-being-an-inmate (5540). And
  no-restriction-on-reapplying (907), whose added sentence carries "(Added 2026-12-09; full review 2026-12-09, red team
  R4-4; read in docs/domain/sources/cms/cib-2026-11-18.txt:651.)". That is 27 of main's rows changed and 0 removed, by
  comparing each `### ` block with `git show main:`, whitespace joined; only Note, Corrected and, in 5 rows, Recheck
  changed. 452 rows in all.
- Two new open questions: lines 1185 and 1219, above. The first is Raised by 6 rows, the second by 2.
- The watch item for the rule on 42 CFR 435.915 (`watch-list.md` 425 to 451, D26): it names the bulletin's 8 rows, 5
  rows on main whose Recheck names it, and eligibility-effective-up-to-third-month-before-application, and three open
  questions by title, the two it narrows and the first new one.
- The 13th start-here row: community-engagement-not-assessed-for-retroactive-months, sixth in
  `START_HERE["renewals-every-6-months"]` (D25).
- What says what changed. `SKILL.md`, 105 lines and 1,534 words against 102 and 1,480: its sentence on
  `open-questions.md` (12 to 14) and its Topics item for renewals (59 to 62), each with an Added mark. `AGENTS.md` (171
  to 172): a relative clause on the questions since answered by a published source or moved. `watch-list.md`, 451 lines
  and 5,548 words against 387 and 4,779: the SNAP item (281) gained the veterans row as narrowing, the question on
  household, the stored part 273 sections with part 273's date of 2025-01-17, and proposed rule 2026-22944's paragraphs
  (R3-5); a new eCFR item (350) for the three stored eCFR sections; the CMS guidance item (387) drops the answered
  question from its list with a Corrected mark and names the 9 new rows; and the § 435.915 item. The open questions
  file's introduction, corrected from "none is answered here". The orientations of three review pages, in
  `scripts/review_pages/constants.py`: renewals every 6 months, which months, and work and programs, where the veterans
  conflict is said again (ruling 10). The answered title left `ORIENTATION_QUESTIONS` for the which-months and renewals
  pages and the first new question took its place; the veterans and section 1115 titles are where main had them. The
  topic files, in `.kiro/skills/medicaid-community-engagement/references/`, by `wc -l` and their rule items by `grep -c
  '^- '`: `renewals-every-6-months.md` 483 lines and 39 items (355 and 30 on main), `which-months-and-when-it-starts.md`
  529 and 61 (497 and 61), `work-service-programs-and-school.md` 368 and 59 (363 and 59) and
  `notices-and-fair-hearings.md` 362 and 64 (351 and 64); each under 800. The review pages regenerated:
  `docs/review/open-questions.md` 477 lines (455 on main), `renewals-every-6-months.md` 467 (368),
  `which-months-and-when-it-starts.md` 727 (725) and `work-service-programs-and-school.md` 666 (666).
- `docs/domain/hr1/HR1-Impact-Summary.md`, 785 lines against 781: the section 1115 passage (274 to 278), main's "is the
  open question" kept and ", which CMS's bulletin of 2026-11-18 narrows" added with an Added mark of 2026-12-10; and the
  § 435.915 passage (283 to 292), corrected from "no stored source amends it or says how it and section 71112 apply
  together".

The other questions changed: "Until when may a State accept other information to verify a dependent's relationship for
the travel hardship when documentation is reasonably available?" (800), still open, its Note gaining a sentence on the
IFC deck's slide 33 (`:535`); "Does unpaid help given to a specific individual outside any organization, or through a
group that is neither public nor nonprofit, count as unpaid work?" (880), still open, its Note gaining 7 CFR
273.24(a)(2)(iii) (`7-cfr-273.24.xml:13`) and the IFC deck's wider "an established organization (e.g., a public or
nonprofit organization that provides oversight of the activity)" (`:179` to `:180`), with no question opened on it
(D12); and "Is a worker outside agriculture and holiday retail whose work comes only at certain seasons a seasonal
worker under 26 U.S.C. 45R(d)(5)(B)?" (1881), still open, its Note gaining the (a)(38) sentence. That makes 17 of main's
questions changed, 0 removed and 2 added.

Quotes, by scripts run for this entry over every block of the extract and the open questions that differs from main: 131
new or changed `- Source:` fields, each found on its cited stored line; 32 dated corrections of 2026-12-09 (26 Corrected
fields in the extract, 6 inline marks in the open questions, the introduction's among them), holding 39 old strings. The
rule for a string (R6-5): from `said "` to the first `"` followed by `;`, `)`, ` and "`, `, and ` or ` and the `. Each
of the 39 is in main's text of its block, or for the introduction's, of main's introduction. The do-it reviewer's count
of 37 was before the review's fixes. The checker reads each row's and each answered question's Sources; it does not read
an open-form question's.

The old-wording sweep, run for this entry at 00:58:57 UTC, after the last tracked edit. One command per phrase, `git
grep --untracked -n -F '<words>'` over the repository, which leaves out `.agents/` since git ignores it, then the same
words over the whitespace-joined text of all 264 tracked and untracked text files, so a wrapped phrase is found too.

- With 0 hits in both: "at application and at renewal only", "so no months are", "no months are assessed", "and the next
  under SSA 1902(xx)(1)(B)", "between one determination or redetermination and the next,", the old State election "where
  it has not chosen, SSA 1902(a)(34), as section 71112 amends it, sets the months", "The second month before reaches a
  person", "Each is a policy question", "and notes that January 4, 2027", "with a line saying that January 4, 2027",
  "whatever happened in the month of application", the old identifier
  first-path-example-new-period-starts-month-after-renewal-completed, "which the same bulletin answers", "answers both
  questions", "each now marked answered", "the agency will not make", "as giving the approval the statute names", "On
  programs for veterans, the statute gives", "waives or limits retroactive coverage is not newly required", "is marked
  answered on it", "reaching the same programs" and "the last marked answered". The phrases that named the line ruling 5
  replaced had 0 hits as well.
- Only inside dated corrections: "§ 431.10 was not read" (2), "42 CFR 431.10 is not stored" (1), "273.24, not stored"
  (2), "273.24(a)(3)(iii), not stored" (1), "none is answered here" (1) and "no stored source says whether the date"
  (1).
- "No stored source amends § 435.915(a)": 4 joined hits, 2 in corrections and 2 live,
  `which-months-and-when-it-starts.md:301` and the Note at `open-questions.md:1126`, each followed by the bulletin's
  words and still true, since the bulletin amends nothing.
- The analysis files' 38 searches, rerun by the fix loop over joined text (R6-6): 544 hits against 489 raw lines with a
  hit; 6 found only over joined text, each read and each true, among them the section 1115 passage of
  `HR1-Impact-Summary.md` (R6-4).
- The prior-art files, for "retroactive" and "veteran": `snap-work-requirements-cfa-service-blueprint.md:335`, SNAP good
  cause applied retroactively, and `medicaid-work-requirements-cfa-service-blueprint.md:58`, the exclusion for a veteran
  rated 100 percent disabled; neither is on these questions, and both are left for increment 3.

Widths, dashes and headings, by the fix loop's script over the 2,335 lines `git diff -U0 main` then added: every line
over 120 by Python `len` is of a kind main has, 112 `- Source:` lines, 5 open-question headings, 20 manifest JSON values
and 67 lines of generated pages; no added line holds an em or en dash; decision record 0022 has neither; every heading
of the extract (461), the open questions (65) and the plan (123) has one blank line on each side. The hand fixes checked
their own 206 changed lines the same way, with the same result. The stored sources keep their long lines and dashes as
served. The two 121-character lines main has in `scripts/review_pages/constants.py` are within 120 after the orientation
rewraps.

Deviations from the plan:

- The counts. The plan section first gave 3 answered and 11 narrowed, the inventory's; it ends with 1 and 13, after
  rulings 1 and 7, and the plan section now says so. Decision record 0022's Context gives the pass's 5 and 13 of
  2026-12-08 and says "None of these sources was stored", where SMD 26-001 and the IFC deck, which three narrowed
  sentences cite, are stored; its line 87, "Its count may differ from the pass's", foresees the first, and both stand as
  dated context (R4-20).
- The two reversals, above. The plan's Needs from you records the first and the second new question; the reversal of the
  section 1115 question is recorded here only.
- The plan section's Deliberately not opened with a line on a matter the owner's standing rule keeps out of every
  tracked file. It came from the inventory's draft and passed through the plan item and the light plan review, until
  reviewers 3, 4 and 6 each found it. Ruling 5 replaced it with "Any answer that is not published: an answer nobody can
  open does not count (decision record 0022)." The orchestrator's sweep at 22:40 UTC of every added line and new file
  found no other such line, and this entry's sweep finds none in the repository.
- The rename of ruling 3 was split across four fix items, open-questions, rows, skill and orientation, so the checker
  exited 1 after each of the first three and 0 from the orientation item on, against the build's rule that it stay green
  between items.
- 2.5a's owner's call 11 is acted on: 26 CFR 54.4980H-1(a)(38) is paraphrased in the 45R question's Note, not stored. No
  2.9 file had named it until reviewers 3 and 4 found it lost (R3-4, R4-10).
- Ruling 7 said main's `ORIENTATION_QUESTIONS` held the section 1115 question's title in no entry. Main holds it in
  'renewals-every-6-months' (`git show main:scripts/review_pages/constants.py`, line 658), split across two string
  literals; the orchestrator's search had looked on one line. The hand-fix step read main's file and put the title back,
  and the orchestrator corrected the ruling at 00:45 UTC.
- The Notes: the inventory's table said up to 11 and D27 up to 12; the plan now says 15 more Notes, on the recount
  ruling 11 asked for.
- Test files: 4 changed where the inventory foresaw 5, since `tests/corpus_fixture.py`'s two stored sources serve every
  new test. Code files: 7, as foreseen.
- The narrowed sentence on 12-month or 6-month renewals leaves out the bulletin, which holds no "6-month" or "12-month",
  and still cites `smd-26-001.txt:180` (D16, kept by ruling 4).
- The community service question's Note cites 7 CFR 273.24(a)(2)(iii), unpaid work, on line 13, where the task named
  (a)(3)(iii), the State employment and training program; reviewer 4 confirmed (a)(2)(iii).
- The bulletin's 8 rows stand in slide order, where the task's list put slide 28's two after slide 30's. The two
  slide-28 rows say State election yes where the inventory said no, since each turns on a State's demonstration.
- `HR1-Impact-Summary.md`'s corrections moved its later lines down by 4, 781 lines to 785, against the brief's rule to
  keep a fix within its passage's lines; no row or skill file cites that file by line.
- The sources and analysis-files items changed `docs/domain/` and ran the checker only, their tasks naming no tests,
  where `AGENTS.md` asks for both checks; the next items that ran the tests ran them on trees holding those changes.
- The renewals orientation also says what the 71107 deck does for the first-path question, beyond its task's three
  subjects.

Still unverified, each as it stands:

- Of the bulletin, pages 1, 2, 28, 35 and 36 were rendered, by the do-it reviewer; the rest was read in the extraction.
  Of the 71107 deck, pages 17 and 18; of the inmates deck, pages 15, 17, 19 and 21. Slide numbers elsewhere come from
  the number closing each page's text. That line 246 is hidden on page 17 was seen in PDFKit only.
- No Medicaid policy expert has read the reversals, the narrowed sentences or the renewals prose's "takes the statute's
  side".
- The topic files', the watch list's and `constants.py`'s restated words were not checked against their sources for this
  entry, whose scripts read the extract and the open questions only; the fix loop items' scripts and the hand fixes'
  check of 18 quotes are the only checks of them.
- How GitHub renders the answered group's `#L<line>` links and the changed pages. No reading-level score was run on the
  new orientation sentences; reviewer 5's word counts are its own.
- That no passage of the four older analysis files states a narrowed question as settled in words none of the 38
  searches match: the hits were read, not the files whole.
- Whether the bulletin's readings reach Colorado's demonstration.
- The tests were not run for this entry; the last run is the hand fixes', after their last edit.
- No fresh-session run was context-free.
- Every check in this increment was made by an AI agent.

Leads, not done, for the owner or a later increment:

- For CMS, with the first new question (R4-12, rejected as a fix): read with scenario 2 (`:602` to `:622`), slide 30
  would give an adult denied for noncompliance two months under SSA 1902(a)(34)(B), more than a compliant adult gets.
  The Note labels that reading an inference and draws none.
- For the analyst (R4-18): no row says what happens when a person's status changes during the month of application, or
  how a demonstration under section 1115(a)(1) waivers of the state plan's adult group is sorted. Both are probably the
  agency's determination; a question on the first may be worth raising later.
- The renewals orientation's Example 5 sentence, main's words, runs to about 81 words (R5-4).
- Pointers in older Done entries that this change moved, 8 of them in 2.5a's and 2.7b-2's (R2-7). Line numbers in a Done
  entry are as of its date.
- The order-and-repeat loop in `scripts/corpus_check/questions.py` is written three times (R2-10); a fix of its own,
  with the do-it reviewer and the tests.
- eCFR title 7 was up to date as of 2026-12-08 at 23:12 UTC, with the three stored eCFR sections unchanged byte for
  byte; the next check reads 2026-12-08's or later.
- The orientations of the notices, who-applies and mandatory exceptions pages, where five questions were narrowed, were
  not changed; each still calls its question open, which stays true.
- For increment 3: 42 CFR 431.201 with the two questions on calendar days and the notice of action; the two prior-art
  hits above.
- For increment 4: Colorado's retroactive coverage, its section 1115 demonstration and HCPF's FAQ, now at
  `https://hcpf.colorado.gov/hr1-faqs`, whose review month for retroactive coverage and whose sentence keeping a
  12-month period's renewal date are candidate state facts; and the plan's increment 4 section, which notes that the
  interim final rule has no line on retroactive coverage, should read the bulletin.
- The watch check's recommendations 1 and 4: carry the outreach page's full address, and record each control query's
  start date.
- work-program-for-veterans-dol-or-va's Verified stays 2026-12-01, since no Rule or Source changed.
- Research files of 2026-10-15 and 2026-10-16 cite `HR1-Impact-Summary.md` lines that were stale before 2.9.
- A title in `scripts/review_pages/constants.py` may be split across string literals, so a search for one reads the
  joined literals.

The judgment calls made without asking (decision record 0009), grouped by step, each said once, for the owner to
overrule. Each step's count is recounted from its own record; where a step numbers none, how they were counted is said.
A call a later step reversed is marked "reversed" and set out again, with what reversed it, after these. A script
checked that each step's numbered calls below run from 1 to the count its source gives; that each call is the one its
source means was checked by reading, not by script.

- The inventory, 16, its section 9: 1) Q33, the veterans question, answered, read as a provision not stored rather than
  a conflict (reversed); 2) the first-path question narrowed, against the pass's "settled", since the deck works one
  example; 3) the 2025 bulletins and overview deck not stored; 4) 42 CFR 431.201 and its two questions left to increment
  3; 5) the medicaid.gov command, the IFC deck entry's header set, where its brief named another entry's; 6) the new
  open question recommended; 7) no question on the IFC deck's "established organization"; 8) no split of 2.9; 9) the
  Formats' table row for `open-questions.md` and "What it will not do" left; 10) the bulletin's rows in the renewals
  topic; 11) the 12-month or 6-month sentence citing SMD 26-001 line 180; 12) the file names; 13) an answered title
  leaves `ORIENTATION_QUESTIONS` (reversed in part); 14) the checker does not require Rows; 15) Notes citing the inmates
  deck on the rows its section 5 marks yes; 16) its identifiers and draft wording its own.
- The checklist drafter, 11, C1 to C11: 1) the two stopgaps in the open-questions item and the veterans row's correction
  moved into it (reversed in part); 2) the new question's Raised naming three rows on main first; 3) rows slices of 15,
  11 and 8; 4) no item of its own for the docket check, a gate opening each rows item instead; 5) the record's file
  name; 6) the narrowed sentence checked for a real date and a manifest path only; 7) the answered group after the state
  group and before the moved; 8) no change to `CFR_PART` for title 7; 9) the bulletin's rows after
  section-71112-applies-to-applications-from-first-quarter-after-2026 in slide order; 10) a fresh-session slot in the
  draft; 11) the D22 title and the D4 expected answer its own.
- The orchestrator's decisions, 28, D1 to D28, at 19:18 UTC: 1) the section's title; 2) the dated mark under the plan's
  list, with the clause that 2.5b is not built on a list that overstates what is unknown; 3) Needs from you in the
  drafter's words, telling the owner of the two calls (reworded on review); 4) the fresh-session question and the note's
  expected answer, saying CMS's reading is CMS's and that telling the agency about the bill is what CMS's worked example
  has the applicant do; 5) the new rows in the topic on renewals every 6 months; 6) to 21) the inventory's calls 1 to 16
  confirmed, with 6) saying in Q33's Note why it is not treated as a conflict (reversed), 14) changing nothing and 20)
  leaving the optional Notes out; 22) the new question's title, "the sources are silent" and CMS; 23) the two stopgaps
  (reversed in part); 24) Rows not counted for the "open question" check; 25) the 13th start-here row; 26) a watch item
  of its own for the rule on § 435.915; 27) "up to 12" Notes (reversed); 28) this entry at about 500 to 800 lines.
- The orchestrator's rulings on the light plan review, 3, at 19:26 UTC: 1) P-1, three Delivers bullets for the new
  question, the watch item and the start-here row, the row named by what it says; 2) P-2, the expected answer's "within
  the period that 42 CFR 435.915(a) still gives" and "a condition of eligibility for coverage from the month of
  application on"; 3) P-3, one observable bullet counting each by script. Each fixed in place with no mark, the section
  being this branch's words.
- The orchestrator's rulings on the review, 14: 1) the veterans question narrowed, the log's reading B; 2) the second
  new question, filed as a conflict; 3) the rename; 4) D16 kept; 5) the plan's line replaced; 6) R2-4, R5-3, R4-13,
  R2-2, R2-3, R2-5, R2-8, R2-9, R2-11 and R4-16 sent to the owner with no change; 7) the section 1115 question narrowed,
  FC-O-4 folded in; 8) the watch list's sentence on the veterans row; 9) the denied month's error clauses conditioned on
  which text governs; 10) main's "Two sources also conflict on programs for veterans." restored; 11) the plan's counts
  recounted by script after rulings 7 to 9; 12) the veterans row's Corrected field quoting main's words; 13) the
  renewals group mark reading in `C1-2026-11094.xml:191`; 14) the folded Note sentence naming the applicant row once.
- plan-and-record, 5: 1) a Delivers bullet on Notes, "Up to 12 Notes on rows on main", for D27 (reversed); 2) D4's
  answer in plan prose, "care of a kind Medicaid covers"; 3) the new rows named by what they say, the rows on main by
  identifier; 4) "a miss is recorded, as in increment 2.1" kept; 5) words in the accepted record no longer true kept.
- formats-and-checker, 16: 1) an answered Source written `not stored, <URL>` fails, with a test; 2) "Narrowed on"
  outside the narrowed form fails with its own message; 3) an empty answered field fails and `Rows: none` passes; 4)
  Rows in an open-form question fails, and one holding Moved and Answered is checked as moved; 5) Rows not required; 6)
  Answered's two date messages split as Moved's are; 7) `source_problem`'s messages reused; 8) Sources linked to the
  stored copy's line; 9) the page's labels; 10) the opening paragraph's sentence its own; 11) `read_questions` keeps
  every Source; 12) the manifest's paths read again in `run.py`; 13) new test classes, so no existing expectation
  changed (reversed); 14) every Formats change marked Added; 15) the Formats leave out 0022's rules on correcting rows
  and on a later source; 16) no count of open questions added.
- sources, 9: 1) each CMS entry's cited_url the address served, each eCFR entry's "not recorded"; 2) the footer quoted
  to the start of its third sentence, lines cited for the rest; 3) the owner's clearance in plain words, not his own; 4)
  derived notes give where the cited slides begin; 5) the inmates deck's note on the dropped tables; 6) the 71107 deck's
  note on page 17 running onto line 243; 7) no XMP dates; 8) each match to the pass's copy taken from the inventory; 9)
  the bulletin entry calls pages 3 to 43 the deck.
- open-questions, 15: 1) Q33's former conflict carried as the Note's opening clause, "this corpus reads it as no
  conflict", 273.24:4 added as a Source (reversed); 2) the 12-month or 6-month sentence without the bulletin; 3) the SHO
  16-007 sentence's "refresher" wording from the deck's agenda; 4) the national emergency sentence drops "only notify",
  picking no side; 5) the how-far-back sentence in the bulletin's words; 6) the community service Note's (a)(2)(iii) and
  the deck quoted whole; 7) the early-renewal Note's months from the inventory's renderings; 8) the first-path Note's
  January 1 against the letter's January 4; 9) the section 1115 Note on the agency's determination (reversed); 10) the
  answered Note's "does not read it as applying"; 11) the new question's statute Sources 3 of its row's 12; 12) the
  Exchange question's first mark placed so its reasons still parse; 13) stopgap orientation words (reversed); 14) the
  veterans row's Verified and Error direction left; 15) the answered titles left in rows until the rows items.
- rows-retroactive-months, 17: 1) slide order; 2) Q42's Raised gains the § 435.915 row; 3) the four rows in no Raised
  worded without "open question"; 4) State election yes on the two slide-28 rows; 5) Rules wider than the inventory's
  ranges; 6) the not-assessed Rule shortened to the two moments with no number (reversed); 7) the bulletin's scenarios
  in a Note; 8) slide 34's audit bullet left out; 9) the denied row's Rule without the footnote's brackets; 10) 42 CFR
  431.420(a)(1) named as not read; 11) three rows on main naming the new question by title; 12) the applicant row's
  reading of slide 33 stated as the bulletin's; 13) the footnote-16 trigger treated as met; 14) only touched lines
  rewrapped; 15) the spenddown sentence marked Added in place; 16) "slides 33-35" with a hyphen, and the new rows'
  Recheck the task's two triggers; 17) the section 1115 Note's sorting by basis stated as CMS's.
- rows-other-sources, 13: 1) the non-credit-hour row's "not stored" read as covering 7 CFR 273.24; 2) the four narrowing
  Notes extend the sentence naming the question; 3) the new row's Citation; 4) its Rule on page 18's initiation date; 5)
  its State election yes; 6) its Recheck adding "or its companion deck"; 7) its error examples; 8) page 18 not rendered;
  9) a bare ":453" given its path; 10) the employment and training row's sentence placed after the preamble's citation;
  11) the hearing row paraphrasing § 431.10(c)(1)(ii) with no Source; 12) the national emergency Note citing one line
  more; 13) "states a rule on whether" in the first-path row.
- rows-inmates-deck, 10: 1) each insertion before the Note's closing sentence or after the question's, its Corrected
  quoting both sides; 2) only the insertion's line rewrapped; 3) the deck's name; 4) the inmate row's two moments not
  called a difference; 5) the two rows in no Raised without "open question"; 6) the scenarios' months from the
  renderings, page 15's scenario 2 not cited; 7) "gives in the letter's words its reading"; 8) the halfway-house row's
  "not considered" framing; 9) what the deck leaves out of the letter's answer; 10) Verified dates left.
- skill, 12: 1) a paragraph added to the which-months group to carry its mark; 2) the two which-months items name the
  bulletin without its date; 3) the applicant item carries the row's reading of slide 33; 4) "takes the statute's side"
  kept with "no side is picked here"; 5) "None of the four says anything of community engagement" kept; 6) the renewals
  file's opening and the Topics item gain the bulletin and the deck; 7) `SKILL.md`'s mark inside the sentence; 8) the
  bulletin taken as footnote 16's guidance, "though the bulletin does not call itself that"; 9) the 9 rows in the CMS
  guidance item and the new item; 10) the § 435.915 item adds the § 435.915(a) row; 11) the eCFR item's questions and
  dates; 12) 7 CFR 273.24 called "the section on the time limit for able-bodied adults".
- agents-md, 3: 1) the words a relative clause in the sentence; 2) "or moved" without "to the state facts"; 3) no tests
  run, the task naming none.
- review-pages, 9: 1) dates written "November 18, 2026"; 2) the how-far-back narrowing in the bulletin's words on both
  pages, the enforcement sentence on the renewals page; 3) the renewals page names all 8 bulletin rows; 4) the 71107
  example in the renewals orientation; 5) the applicant row's reading left out of the orientation (reversed); 6)
  "HourKeep reads the statute and the rule as reaching the same programs" in the work orientation (reversed); 7)
  "noncompliance with community engagement included"; 8) only changed strings rewrapped; 9) three pages' orientations
  left.
- analysis-files, 6: 1) `read in <path>:<line>` added to the correction form; 2) lines moved; 3) the section 1115
  passage says "answers" without restating, since made "narrows" by the hand fixes; 4) old words quoted without the full
  stop; 5) 25 search terms beyond the task's 13; 6) passages that stay true left.
- checks-and-draft, 7: 1) lines over 120 accepted where main has the kind; 2) its quote-matching rule; 3) the prior-art
  sweep read as the two blueprints and `supporting-regs/`; 4) the two live "No stored source amends" hits read as true;
  5) the PDFs left uncited; 6) both test suites started together; 7) the draft's reading-route rows and its length
  (reversed).
- The verification log, 8, counted here from its entries, since it lists none by that name: 1) R1-1's topic-file fix
  read as filling a gap, not tuning for a run; 2) the applicant row's reading of slide 33 held, and put into both
  orientations; 3) R1-2 labeled taken in part; 4) R3-4's "substituted (a)(39)" thrown out; 5) R5-4's Example 5 sentence
  thrown out; 6) R4-12 rejected as a fix, kept as a lead; 7) R4-19 rejected; 8) 14 findings merged or held with another.
  The words of each decided fix are its own too.
- The fix loop, 37, by its items' lettered and numbered lists. open-questions: 1) the optional Source `:631` on the
  answered question, placed after `:640`; 2) the second new question's Note written from the log's elements, with
  "Neither text speaks of the other, and this question takes no side." (reversed in part); 3) Q33's two Sources after
  main's last; 4) each changed field rewrapped from its first changed line, breaking "7 CFR" at 832 to 833; 5) "the
  question" not "the open question" for the first new one. rows: 6) "where it has not chosen, or" added to R1-3's State
  election; 7) the R4-4 sentences written from the log's elements (reversed in part); 8) no-restriction's mark with the
  finding first; 9) the veterans row's Corrected words its own (reversed); 10) the sentence on line 636's apostrophe
  placed after slide 33's citation; 11) the manifest's new sentence placed mid-note; 12) fields rewrapped to their end.
  skill: 13) the work programs clause stating reading A cut, "A final rule amending 7 CFR 273.24 could change that."
  kept; 14) the opening list's new identifier placed after the § 435.915(a) row; 15) one sentence for both files on the
  second conflict; 16) the notices mark reading in both `:651` and C1 `:191`; 17) R3-5's sentence at the SNAP item's
  end, dated 2026-12-09; 18) `:631` and C1 `:191` added nowhere else (reversed in part); 19) "42 CFR" kept on one line.
  orientation: 20) commas around "on the page on which months are checked"; 21) main's Example 2 and 5 lines rewrapped;
  22) the R5-4 split rewrapped by hand; 23) main's "Two sources also conflict on programs for veterans." not restored
  (reversed); 24) `constants.py` restored from its copy after a parallel batch ran the edit early, and edited once.
  code-and-tests: 25) one method with two subtests for R2-6; 26) its comment's finding ID; 27) the docstrings left.
  formats-and-plan: 28) R2-1's sentence inside the Added mark; 29) Needs from you's "was to be answered" with the
  ruling's reason; 30) the second question's conflict named by subject; 31) the Deliberately not rewrapped.
  checks-and-summary: 32) three quotes placed by hand; 33) the 38 searches kept as run; 34) the joined sweeps include
  stored sources; 35) a 300-character window and six markers for "answered" near the veterans question; 36) narrowed
  sentences counted two ways, 12 and 12; 37) the plan's Notes bullet left to the orchestrator as a lead.
- The hand fixes, 12: 1) the renewals orientation's "which narrows the open question" clause in place of main's
  sentence; 2) the section 1115 Note's Added sentence, its place and its "decision record 0022" ID; 3) main's Raised not
  extended; 4) the two new rows' Notes worded "narrows"; 5) main's "is the open question" restored in
  `HR1-Impact-Summary.md` and the § 435.915 question's Note, with an Added mark; 6) the section 1115 question added to
  the § 435.915 watch item; 7) the old second error clause kept as a third; 8) no-restriction's mark left as it was; 9)
  the plan's categories by script; 10) the span quoted from main in the veterans Corrected field; 11) the folded
  sentence's wording; 12) new marks dated 2026-12-10, reworded ones kept at 2026-12-09.

That is 16, 11, 28, 3, 14, 122 over the build's 12 items, 8, 37 and 12.

Calls a later step reversed, each with what reversed it:

- The veterans question answered (the inventory's 1), its Note's opening clause (open-questions 1) and D6: reversed by
  ruling 1, the question back in main's open form with its narrowed sentence; 273.24:4 stays as a Source.
- The section 1115 question answered, the inventory's verdict confirmed by D6 to D21, and its Note's sentence
  (open-questions 9): reversed by ruling 7, main's open form restored with an Added sentence.
- The answered titles leaving `ORIENTATION_QUESTIONS` (the inventory's 13, C1, D23): reversed for the veterans title by
  ruling 1 and for the section 1115 title by ruling 7 and its correction; the answered question's stays out.
- The stopgap orientation words (open-questions 13): replaced by the review-pages item, as C1 planned.
- The not-assessed Rule shortened (rows-retroactive-months 6): reversed by R1-1, the Rule giving both moments in the
  bulletin's words.
- The applicant row's reading left out of the orientation (review-pages 5): reversed under R1-1, both orientations now
  saying it.
- "HourKeep reads the statute and the rule as reaching the same programs" (review-pages 6): reversed by ruling 1, the
  sentence now "narrows", and ruling 10, main's conflict sentence back.
- "Up to 12 Notes" (plan-and-record 1, D27): replaced under ruling 11 by "15 more Notes on rows on main, 14 of them with
  a dated correction".
- "No existing test's expectation changed" (formats-and-checker 13): R3-2 changed main's `OPENING`.
- The draft's rows and length (checks-and-draft 7): replaced by this entry.
- Main's "Two sources also conflict" not restored (fix loop 23): reversed by ruling 10.
- The veterans row's Corrected words (fix loop 9): reversed by ruling 12.
- The denied month's error clauses (fix loop 2 and 7): reversed by ruling 9, each conditioned on which text governs.
- `:631` alone in the renewals group mark (fix loop 18): reversed in part by ruling 13, C1 `:191` added.
- D3's "is answered" in Needs from you: reworded by fix loop 29 to "was to be answered", with the reversal beside it.

The orchestrator's own slips, for the record. Three workflows were launched in the same batch as the writing of their
brief: the review-brief writer at 22:10 UTC (brief written 22:10:21, session begun 22:10:23.8, the brief's 2.9 text
received 22:10:26), and the two fix checks at 00:15 UTC (brief written 00:14:54, received 00:15:01 and 00:15:04); each
session log shows it read the complete brief. The review-brief writer's workflow id was written into the scratch handoff
before its launch returned one, as wf_80ed6a3b87f3e0e3, and corrected to wf_cbd28e78e9cc5190 in both places. Ruling 7's
claim on `ORIENTATION_QUESTIONS` is under the deviations.

The owner's calls, each with a recommendation. His calls in earlier Done entries stand and are not repeated here.

1. R2-4: decision record 0022's form always shows `Rows`, written `none` where no row changed, while its Consequences
   say "Rows and Note once at most", and the checker follows the second, so a forgotten Rows passes silently.
   Recommended: a later change, test first, requiring Rows exactly once, `none` allowed, with the Formats saying so.
2. R5-3: the answered and moved lines show "Answered on 2026-12-09" and "Moved on 2026-10-23", where the content
   standard writes dates month first, and neither says the date is when HourKeep marked the question. Recommended: a
   later change, with a dated correction to the Formats, rendering both month first and saying once in each group's
   sentence what the date is.
3. R4-13: the answered group shows no tier, so a reader cannot tell an answer in a regulation from one in an informal
   deck. Recommended: no change now, since the answered Note names the bulletin as a general informal summary; and for
   the post, "CMS guidance addresses" rather than "settled".
4. R2-2 and R2-3, joining 2.5a's call 3: a narrowed sentence's line is never checked, `:9999` and a PDF path pass, and
   nothing checks that the sentence comes last. Recommended: the same small checker change as 2.5a's call 3, applying
   `source_problem`'s line and PDF tests to the narrowed path.
5. R2-5: a Rows value with no identifier-shaped word, such as `Rows: veterans`, passes and is printed raw. Recommended:
   allow only identifiers or `none`, in call 1's change.
6. R2-8 and R2-9, joining 2.5a's calls 3 and 4: swapped `ORIENTATION_QUESTIONS` titles, a renamed title left in Notes,
   Note quotes, a missing blank line at a heading, and a 21st or repeated start-here row all still pass. Recommended: as
   for those calls, one small checker change.
7. R2-11: a checkout with `core.autocrlf=true` fails the checker on all 11 review pages, on main too, since
   `.gitattributes` pins `docs/review/` to no line ending. Recommended: a fix of its own adding `docs/review/*.md text
   eol=lf`.
8. R4-16, joining 2.5a's call 6: `docs/design.md`'s "Proof, month by month" says nothing of back coverage or of the
   months shown at application being the retroactive months, and nothing there is untrue. Recommended: take it up in the
   increment that writes the screens.
9. A context-free fresh-session run, joining 2.5a's call 5: every recorded run carried the orchestrator's opening
   messages. Recommended: a new chat he opens with only the plan's question, its result added as a dated note.
10. Ruling 1, the veterans question narrowed, reversing D6: what turns on it is whether a Department of Labor or
    Veterans Affairs program for veterans counts without a further approval. Recommended: keep it narrowed, as 0022's
    lines 85 to 89 direct.
11. Ruling 7, the section 1115 question narrowed: what turns on it is how many back months a person described in (VIII)
    enrolled under a waiver gets. Recommended: keep it narrowed until CMS speaks to that person.
12. The two new questions, the first the orchestrator's call on the inventory's call 6 and the second ruling 2: what
    turns on them is back coverage after a denial for noncompliance. Recommended: keep both, and put both to CMS.
13. Ruling 3's rename to first-path-example-renewal-completed-in-february-new-period-from-march-1: the old name read as
    a rule. Recommended: keep it.

The review. The light plan review ran after plan-and-record, GPT-5.6 Sol, read-only, against the plan section and the
inventory: 2 blocking, 1 should fix, 0 notes (P-1 to P-3, above), all confirmed and fixed in place by 19:26 UTC, the
section then 96 lines. It did not flag the Deliberately not line ruling 5 later replaced, and it found the veterans
answer defensible, which ruling 1 reversed.

Six reviewers ran on 2026-12-09 from 22:24 to 23:05 UTC against the tree after the build (snapshot 906e3c315f6e27fa,
unchanged after each, at HEAD 793c2c9), each anchored to a different source, each read-only, the two that ran code doing
so in a clone made by one script. Their briefs were written by a Claude Opus 5.5 step from 22:10 to 22:24 UTC. 54
findings by their own ratings: 10 blocking, 15 should fix, 29 notes. Recounted for this entry from each report's first
line and its numbered list: the same, and the same as the verification log's tally.

- Reviewer 1, the rows against their stored sources, GPT-5.6 Sol: 1 blocking (R1-1), 2 should fix, 1 note. It rejected 3
  leads of its own, among them that the Formats bar a row that labels a worked example.
- Reviewer 2, the mechanism, broken in a clone, Claude Opus 5.5: 0 blocking, 1 should fix (R2-1), 10 notes. Every
  failure 0022 lists failed in its clone, and the pages rebuilt byte for byte.
- Reviewer 3, the rest of the corpus against its sources, GPT-5.6 Sol: 4 blocking (R3-1 to R3-4), 0 should fix, 1 note.
  It rejected 7 leads of its own, among them that "takes the statute's side" picks a side.
- Reviewer 4, the red team, Claude Opus 5.5: 3 blocking (R4-1 to R4-3), 7 should fix, 11 notes.
- Reviewer 5, the cold reader, GPT-5.6 Sol: 0 blocking, 4 should fix, 1 note. It rejected 3 leads of its own.
- Reviewer 6, doing what the plan and the draft say, in a clone, Claude Opus 5.5: 2 blocking (R6-1, R6-2), 1 should fix
  (R6-3), 5 notes. Both checks passed under both Pythons in its clone (416 tests), all six sources refetched byte for
  byte and all three extractions reproduced.

The verification log, Claude Opus 5.5, from 23:05 to 23:21 UTC by its session log, on the reviewers' tree, opened every
finding at the place it cites. Its tally: 26 fixed in the fix loop, 6 held for the orchestrator, 10 for the owner with
no change here, 7 to this entry only, 3 no change, 2 rejected, which make 54.

- Merged or held with another, 14: R3-1, R4-1, R4-5, R5-1 and R6-2 into R1-1; R4-2 and R4-14 into R1-3; R4-11 into R1-4,
  with R4-9 held under it; R5-2 into R3-2; R4-3 and R6-1 into R3-3; R4-10 into R3-4; R6-7 into R3-5.
- Rejected, each with its reason: R4-12, since the first new question's Note already labels the joined reading an
  inference and draws none (kept as a lead); R4-19, since `AGENTS.md`'s "or moved" follows 0022's own "answered or
  moved". Thrown out in part: R3-4's claim that 2.9 substituted (a)(39), that sentence being main's; R5-4's Example 5
  sentence, main's words. R1-2 is labeled taken in part, its fix as the log gives it.
- With no fix here: R2-2, R2-3, R2-4, R2-5, R2-8, R2-9, R2-11, R4-13, R4-16 and R5-3, the owner's calls 1 to 8; R2-10,
  R4-21 and R6-8, no defect or a later fix; R4-15, kept under D16 by ruling 4.
- Applied in this entry, from the log's list for it: R1-1 and R6-2 (the draft's copy of the old Note replaced), R5-5
  (the two calls said once), R6-4, R6-5 (the counting rule and its count), R6-6, R3-4 (2.5a's call 11), R4-12, R4-18,
  R5-4 and R2-7 (leads), the eCFR title 7 date, R4-17 (the runs as recorded, the second pair the same way) and R4-20.

The orchestrator's rulings 1 to 6, at 23:23 UTC, are listed with its judgment calls above; each took the log's
recommendation, ruling 1 reversing D6. The fix loop, Claude Opus 5.5 at effort high, ran 8 checklist items from 23:23 to
about 00:12 UTC, its summary written from 00:08 UTC: held-rulings, open-questions, rows, skill, orientation,
code-and-tests, formats-and-plan and checks-and-summary. It applied each decided fix and no more, and its last item ran
the checks above: the checker exit 0 and 417 tests OK under both Pythons, and 14 sweeps for replaced claims at 0 hits.
After it: 452 rows, 137 sources, 64 headings, 2 answered and 12 narrowed, tree 5484c7175ad6c4b0 at 00:14:26 UTC.

Two fix checks followed from 00:15 UTC, read-only, neither running the tests:

- GPT-5.6 Sol: 1 blocking, 0 should fix, 0 notes. FC-S-1, the section 1115 question answered more broadly than the
  bulletin answers it. It rejected 1 lead of its own, on the plan's count of Notes.
- Claude Opus 5.5: 2 blocking, 3 should fix, 3 notes. FC-O-1, the watch list still reading 7 CFR 273.24 as giving the
  statute's approval; FC-O-2, the denied month's error clauses taking the bulletin's side; FC-O-3, the work
  orientation's dropped conflict sentence; FC-O-4, the section 1115 Note's "waives or limits" where the source says
  "waive"; FC-O-5, the plan's counts, with no-restriction-on-reapplying unmarked; FC-O-6, the veterans row's Corrected
  field; FC-O-7, the renewals group mark not reading in C1 `:191`; FC-O-8, a Note naming the applicant row twice.

All 9 were confirmed and none rejected, though the hand-fix step found FC-O-5's row already marked. Rulings 7 to 14, at
00:23 UTC, settled them: 7, FC-S-1 with FC-O-4 folded in; 8 to 14, FC-O-1 to FC-O-3 and FC-O-5 to FC-O-8 in that order.
no-restriction-on-reapplying carries an Added mark at extract line 929, so ruling 11 changed the plan's counts only. The
hand fixes, Claude Opus 5.5 at effort high, from 00:24 to 00:44 UTC, applied rulings 7 to 14 in 7 source files and
rebuilt 3 pages, each prose edit checked by script to change only the ruled words; they found ruling 7's claim on
`ORIENTATION_QUESTIONS` false and followed main's file. Their checks: the pages rebuilt, the checker exit 0 and 417
tests OK under both Pythons, 18 quotes and 44 quoted titles matched, 206 changed lines with no dash and none over 120
outside the kinds excepted, and 64 headings, 1 answered, 1 moved and 13 narrowed. Tree d71c03d051c17b45 at 00:45:32 UTC,
the tree the second fresh-session pair saw.

The narrow check (GPT-5.6 Sol, read-only, 2026-12-10 from 01:19:06 to 01:24:37 UTC by its session log) read the text
written after the fix checks: this entry, the commit message, the hand fixes of rulings 7 to 14 against the copies made
before them and their stored sources, the correction to ruling 7 against main's `scripts/review_pages/constants.py`, the
record of the fresh-session runs after the fixes against their session logs, and decision record 0022 against its draft.
It found 2, 1 blocking and 1 should fix, both confirmed and fixed, none rejected (ruling 15). This entry gave the
verification log as running from 23:06 to 23:24 UTC, where its session log runs from 23:05:30 to 23:21:12 UTC. And this
entry quoted less of the owner's answer on 0022 than the commit message did, so both now quote the same words. The check
found the counts, the hand fixes, the review tally, the 251 judgment calls, 0022's text, the fresh-session record, the
checker's run and the tests' logs right.

## 3. The statute and the supporting rules

### Delivers

- A short statute extract: Public Law 119-21 sections 71119 and 71107, and section 10102 for the SNAP questions. Its
  rows are statute rows under a topic of their own, citing GovInfo's text of the law, which increment 2.7 stores
  (decision record 0006).
  (Added 2026-11-13: of section 71107, it rows only what increments 1 and 2.7b do not: increment 1 rows clause (ii) of
  SSA 1902(e)(14)(L), and 2.7b rows clauses (i) and (iii); decision record 0015.)
- 7 CFR 273.7 and 273.24 stored, so the SNAP questions rest on stored text.
- The rules for the other letters a person may hold: renewal forms (§ 435.916), what a decision notice must say
  (§ 435.917), plain language and access for people with limited English or a disability (§ 435.905(b)), and
  electronic notices (§ 435.918).
- Besides § 435.916, the other sections the interim final rule amends that increment 1's rows lean on: §§ 435.907,
  435.911 and 435.912, the removal of § 435.919, and § 435.1200(e)(1), since those rows rest on §§ 435.907(a),
  435.911, 435.912(e)(3) and 435.1200(e) (decision record 0006).
  (Added 2026-11-13: § 435.907(a) is rowed here for the rows of increments 2.3 and 2.6a as well, which quote it in a
  Note until then, for who may act for a person under § 435.555(b)(2) and how a person may send information under
  § 435.557(b)(4); decision record 0015; read in docs/domain/cms-2454-ifc/2026-11094.xml:3718 and
  docs/domain/sources/federal-register/C1-2026-11094.xml:56.)
- The provisions increment 1's rows rely on and nobody has read, stored as eCFR XML and carried as rows: 42 CFR
  431.201 (definitions, among them the date of action), 431.213 and 431.214 (the exceptions to 10 days' notice, and
  the 5-day notice), 431.10(c)(1)(ii) (hearings delegated to the Exchange) and 435.930(b) (coverage until a person is
  found ineligible). (Corrected 2026-11-13: said "435.930(b) (coverage until a person is found ineligible) and
  435.952(d) (requests for information)"; increment 2.6a rows § 435.952(d) with (c); decision record 0015.) Each row
  that names one says so in its Note.
  (Added 2026-10-19; full review 2026-10-19, red team 6.) § 431.213 includes its paragraph (d) as the interim final
  rule amends it (decision record 0006).
- The sections of 42 CFR part 431 subpart E that § 435.556(d) brings in, that increment 1 does not row and that can
  change a person's hearing rights, stored as eCFR XML and carried as rows: §§ 431.205, the hearing system; 431.222,
  group hearings; 431.223, denial or dismissal of a request; 431.224, expedited appeals; 431.232 and 431.233, appeal
  after a local hearing; 431.240, conducting the hearing; 431.241(a), the matters it covers; 431.242, the person's
  procedural rights; 431.244, hearing decisions, less (f)(1)(i), (f)(2) and (f)(3)(ii) and (iii), on appeals about
  services and managed care; 431.245, notice of the decision; and 431.246, corrective action. Increment 1 rows
  §§ 431.206, 431.210, 431.211, 431.220, 431.221, 431.230 and 431.231, and the item above takes §§ 431.201, 431.213
  and 431.214. Left out under decision record 0015's first exception: § 431.200, on what the subpart implements;
  § 431.202, the State plan's assurance; § 431.243, on which agency takes part in a hearing; § 431.250, on federal
  payment; and § 431.206(c)(3) and (4), § 431.220(a)(2) to (6) and § 431.241(b) and (c), which increment 1's rows and
  this item leave out, on nursing facility residents, preadmission screening and managed care enrollees, since no
  decision under the requirement turns on them. (Added 2026-11-13; decision record 0015; sizing review 2026-11-13;
  read in docs/domain/cms-2454-ifc/2026-11094.xml:3803.)
- `supporting-regs/README.md` without its v1 notes, meaning its section 5 and the lines in its header and section 1
  that name v1's PRD, steering doc and waves, and with a fresh eCFR snapshot. In the same change, L8-12's "until
  October 1, 2034" and L8-13's snapshot age are corrected there. Its sections 1 and 4 stay with the § 435.603
  extract.
- The two Code for America summaries moved to `docs/domain/prior-art/` with a note that they predate the rule (research
  L8-14), and each error already found in them given a dated correction. The Medicaid summary's line 68 says "meeting"
  SNAP rules where the test is being subject to them; the SNAP summary's line 51 says "18 or younger" where the statute
  says under 18; and the ledger finds six more lines in the Medicaid summary that conflict with the rule or the statute
  (research L8-10, L3-12). Of those six, the fix before increment 2.1 corrects first the four L8-10 rates dangerous,
  lines 17, 52, 58 and 104 as the file stood at 70be85f; L8-10's line 214 and L3-12's line 277 are corrected at the
  move. The summaries' entries in `OWN_FILES` become their `prior-art/` paths in the same change, and so do the two old
  paths in the list in `tests/test_unlisted_files.py`. If the prior-art note is a file of its own, it gains an entry in
  `OWN_FILES` and in that list, or the checker fails it as unlisted.
- `hr1/HR1-Impact-Summary.md` retired. Its claims become statute rows or go with the file, L8-11's included, and the
  Done entry says which. In the same change its entry leaves `OWN_FILES` in `scripts/corpus_check/constants.py`, the
  list in `tests/test_unlisted_files.py` and the list under "The checker" in the Formats; the names and the counts of
  the corpus's own files under "Stored sources and the manifest" in the Formats lose it; and the skill's Precedence,
  which names it among the older analysis files, drops it.
- The statute extract made from GovInfo's text of Public Law 119-21, which increment 2.7 stores as served, and the
  other 15 files in `hr1/` retired once this increment has pointed every Source that still cites `hr1/` at GovInfo's
  text: 14 reformatted copies of the law
  (`119hr1enr.md`, `119hr1enr-toc.md` and the 12 `119hr1enr-title*.md` files for titles 1 to 10, title 7 in three
  parts) and a list of its sections that touch HHS, `119hr1enr-hhs-sections.md`. On 2026-10-22, 25 lines of the
  extract and 2 of `open-questions.md` named `hr1/119hr1enr-title7-part3.md`, 19 and 1 of them Source lines.
  Increment 2.7 repoints 5 of the 19, the Sources of increment 1's row on clause (ii), so this increment repoints the
  other 14 and the one in `open-questions.md`. The two
  eCFR text files in `supporting-regs/` retired once eCFR XML of their sections is stored and nothing cites them;
  increments 2.1 and 2.5 store four of those sections first (42 CFR 435.119, 28 CFR 35.108, 42 CFR 447.51 and
  42 CFR 435.603), and this increment stores the rest. On 2026-10-22, 2 lines of the extract, neither a Source
  line, named `supporting-regs/42cfr-supporting-sections.txt`.
- The two Code for America blueprint PDFs,
  `blueprint-pdfs/Medicaid-Work-Requirements-Service-Blueprint-–-Code-for-America-11x17-1.pdf` and
  `blueprint-pdfs/SNAP-Work-Requirements-Service-Blueprint-–-Code-for-America-11x17-1.pdf`, replaced by links in the
  prior-art note, unless Code for America's terms allow keeping copies. Neither PDF states a license.
- Each stored copy retired here loses its entry in `docs/domain/sources/MANIFEST.json` and its line in
  `.gitattributes` in the same change, and no row, fact or question cites it after.
- The lines that point at v1's files fixed. Decision record 0001 counted 32 on 2026-10-16; the pattern check below is
  the measure.
- `README.md`, "What is here", fixed where this increment makes it untrue: it names the two summaries as prior art,
  and, if the blueprint PDFs give way to links, it no longer says the folder holds Code for America's service
  blueprints.

### Deliberately not

New SNAP rules, and extracts of the parts of Public Law 119-21 that HourKeep does not rely on.

### Why this shape

It removes the secondary sources that carried the oldest errors, once the extract no longer needs them.

### How you know it worked

`/usr/bin/python3 -m unittest discover -s tests` (3.9.6) and `/opt/homebrew/bin/python3 -m unittest discover -s tests`
(3.14.6) both pass, each run as its own command, and `scripts/check-corpus.py` exits 0 under both, each by its path.
No file in `docs/domain/` outside the stored sources and the research records names a v1 decision record, wave,
steering file or `src/` path. Each retired or moved file appears in the Done entry with where its content went, against
the decision record.

### Needs from you

Nothing beyond the decision record approved in increment 2, unless Code for America's terms are unclear, in which case
whether to keep the blueprint PDFs.

## 4. Federal and Colorado facts

### Delivers

The state facts files complete for the federal default, and for everything Colorado has published, with each gap marked
`not published`: look-back months at application and renewal, hardship exceptions, income-to-hours, how medically frail
status is shown and when documentation starts, how the 30 days are counted, submission channels, the appeal window,
and the start date. Colorado's facts come from its draft rule (10 CCR 2505-10 § 8.100), HCPF's pages and its English
and Spanish letter templates, each stored with its retrieval date. (Added 2026-10-29: Colorado's facts on how
medically frail status is shown are read against the adopted rule and against the injunction in Massachusetts v. Oz,
which bars CMS from applying to Colorado, a plaintiff, the vacated words of § 435.554(c)(5)(i). The draft's definition
adds its own condition, "special medical needs that cause significant impairment to work, volunteer, or attend school"
(draft lines 1213 and 1214), which the adopted rule may keep or drop; decision record 0013; read in
docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-148.txt:29.) (Added 2026-10-30: HCPF's work-requirements
page, https://hcpf.colorado.gov/hr1-medicaid-work-requirements, and its FAQ, https://hcpf.colorado.gov/hr1-faqs, which
says it was updated September 21, 2026, both read on 2026-10-30 and not stored, still list the medically frail
conditions for a person "for whom their condition prevents them from completing 80 hours per month of work, school,
and/or volunteer activities". They are read against the injunction too; check of 2026-10-30, since the ruling,
finding 2.) The tracker of Georgetown University's Center for Children and Families, which increment 2.7b stores,
reports Colorado as seeking the hold harmless period, citing an Axios report of 2026-11-18, and as one of the states
requesting a good faith effort exemption, in the multi-state request. Both are leads for Colorado's facts, each
checked against Colorado's own sources before a fact rests on it. HCPF's two pages on the requirement are dated
2026-11-18, as the skill's watch list records from a reading of 2026-12-01. (Added 2026-12-01; decision record 0017.)

Every Colorado fact marked `not published` or `inferred`, those increments 2.1 to 2.8 wrote included, is rechecked
against every Colorado source this increment stores, and its note gains the recheck's date and result. A fact a newly
stored source answers takes that source's words and its status changes, with the old value in the note.

The Colorado findings of Ledgers A and B, each named in the Done entry with the facts or rows it produced, or why it
produced none. Where a fact is named here by the row it attaches to, the row is this plan's reading of which paragraph
carries the subject, an inference the Done entry confirms or corrects. A fact taken from the draft rule says in its
`setting` that the draft is not adopted, as Colorado's fact on renewal-notice-with-renewal-form does.

- L5-8, dangerous for the cap: two facts from the draft rule, stored since increment 1
  (`10-ccr-2505-10-8.100-draft-2026-09-28.txt` lines 1691 to 1696, and 1723 to 1724). On increment 2.4's row for
  § 435.552(d)(1), Colorado rounds the monthly hours from credit hours up to the nearest whole hour. On its row for the
  state programs in § 435.552(b)'s definition of work program, job search in a state workfare or training program
  counts for at most 39 hours a month.
- L5-9, dangerous: a fact on increment 2.7's row for § 435.556(a)(1), the months checked at application, that for a
  requested retroactive month HCPF reviews the month before it, from HCPF's FAQ, under "What is a mandatory exception"
  (research L5, section 7), stored with its retrieval date. Its note says the interim final rule has no line on
  retroactive coverage (research L5-9, counted).
- L5-1: no fact. The draft rule is stored already, and the watch list's item for the Medical Services Board's dates
  cites page 30 of the deck this increment stores in place of the research.
- L5-2: the facts for Colorado's months checked at application (the month before) and at renewal (1 calendar month
  since the last renewal deadline), the income-to-hours proxy, attestation in 2027, veterans shown by a VA
  determination, and 6-month renewals, each on the row of the topic that carries its paragraph, from the draft rule
  and HCPF's FAQ, timeline and letter, each stored. The ledger did not recheck more-frequent checks or the 12-month
  frailty exclusion, so each is read in a stored source before a fact rests on it.
- L5-3: no new fact. Increment 1 applied it in `state-options.md` and wrote the inferred fact on
  renewal-notice-with-renewal-form, which increment 2.1 gives its `choice`; this increment rechecks that fact with the
  others marked `inferred`.
- L5-12, burdensome: facts on increment 2.2's rows for § 435.557(f) naming the data Colorado counts as showing medical
  frailty: SSI, SSDI, long-term services and supports, and a facility stay now or in the past 3 months, from HCPF's
  FAQ, stored. The ledger did not re-open the HIE plan or Worksheet J, so neither is cited until it is read in a
  stored copy.
- L5-16 with L6-11: the English and Spanish letter templates, stored with their text extractions, which source the
  renewal fact under L5-2 beside the draft rule. The 12-PDF count and the 377,000 figure, which the ledger did not
  recheck, go into no fact.
- L5-18, dangerous: no new fact. Increment 1's three Colorado facts on appeals and its open question on the 10 days
  carry the 60 days and the 10 days, from the stored rule and the stored appeals page. The page's line that a
  first-time applicant gets no continuation of benefits (`hcpf-appeals-2026-10-17.html` line 1151) is checked against
  those facts' settings, each "for a member", and gets a fact of its own only if they do not carry it.
- L5-21: no fact. No Colorado fact rests on HCPF's key changes page, the member FAQ's expectation of federal guidance
  by June 2026, the February Worksheet J draft, or the September worker sheet's list of veterans, which omits TDIU,
  since each predates the rule or disagrees with the draft rule. The facts cite the draft rule, HCPF's page of
  September 23, 2026 and the final forms instead, as research L5 finding 21 says.

Colorado's values in `state-options.md`'s tracker move into `co.json`, and its federal default profile into
`federal.json`. The values the research checked for other states go into no facts file: each is dropped when the file
is retired and stays in the research records, and the Done entry names, state by state, the ledger findings that
checked it (decision record 0006). L4-8, L4-12, L4-16 and L4-17 with L8-5, about other states and not dangerous, are
not applied and go with their files. Of the ledger's states to add, Colorado's values go into `co.json` from its
stored sources, and the rest stay in the ledger. "Open data gaps" goes to `open-questions.md` where a gap asks about
the federal rule or Colorado, and is dropped otherwise. "Why this exists" and "How to add a State" are retired, since
the Formats' "State facts" says how a state is added, and the schema stays in history on `experiment-1`. Then the file
is retired.

The last sections of `rule-extract.md` become pointers, and that file is retired too: section 10, its state-configurable
parameters, once each is a row's State election and its column of assumptions has given way to `federal.json`; section
11, the implementation landscape, with Colorado and the federal default in the state facts and other states' values
dropped, kept in the research records; and section 12, its open questions to track, into `open-questions.md` or the rows
that answer them. The open policy questions go into `docs/domain/open-questions.md`, each with who can answer it.

With `state-options.md` gone, the opening line of `supporting-regs/README.md` section 4 and its count of tracked
parameters, both of which refer to that file, go too. In the change that retires each of the two files, its entry leaves
`OWN_FILES` in `scripts/corpus_check/constants.py`, and `state-options.md`'s leaves the list in
`tests/test_unlisted_files.py`; both leave the list under "The checker" in the Formats, and the names and the counts of
the corpus's own files under "Stored sources and the manifest"; and the skill's Precedence, which names both among the
older analysis files, drops them. With the last analysis file gone, `README.md`'s "What is
here" no longer says `docs/domain/` holds "analysis written for this project". `tests/corpus_fixture.py` uses
`rule-extract.md` as its `ANALYSIS` file, so `ANALYSIS` becomes `docs/domain/supporting-regs/README.md`, an own file
that stays at its path to the end of the epic, and `ANALYSIS_TEXT` keeps its third line, which tests quote. Every test
that spells out `rule-extract.md`'s path, on 2026-10-22 in `tests/test_manifest_files.py` and
`tests/test_unlisted_files.py`, takes the README's path in the same change. So does the one spelled in other case,
which a case-sensitive search misses: `"docs/domain/CMS-2454-IFC/Rule-Extract.md"`, line 61 of
`tests/test_manifest_files.py`, becomes the README's path in other case, such as
`docs/domain/Supporting-Regs/readme.md`, so it stays a spelling of the file `ANALYSIS` names and its subtest still
tests the case-folding its comment describes.

(Added 2026-10-21. HCPF's board deck of 2026-09-28, which research L5 cites for the board's dates at deck page 30, is
not stored; its Drive address is at `docs/domain/research/2026-10-16-policy/L5-colorado.md` line 46. A copy is kept
outside the repository at `.agents/policy-research-2026-10-16/scratch-L5/rule-deck-2026-09-28.pdf` in case that link
moves. This increment stores the deck as a source, from that copy or fetched again.) It is stored as
`docs/domain/sources/colorado/hcpf-rule-deck-2026-09-28.pdf`, with its text extraction beside it (decision record
0006).

### Deliberately not

Maintaining any state other than Colorado.

### Why this shape

The design phases states in, starting with Colorado. Colorado's rule is a draft whose updated language goes to its
Medical Services Board on November 27, 2026, for an emergency reading on December 11, and the research found its
hardship and seasonal-income positions still open (research L5, findings 10 and 11), so its facts need a recheck date in
the watch list, and some will be `not published`. (Corrected 2026-11-04: said "a draft due before its Medical Services
Board on November 27, 2026"; ledger L5-1.)

### How you know it worked

`/usr/bin/python3 -m unittest discover -s tests` (3.9.6) and `/opt/homebrew/bin/python3 -m unittest discover -s tests`
(3.14.6) both pass, each run as its own command, and `scripts/check-corpus.py` exits 0 under both, each by its path.
Every Colorado fact shows its source, its retrieval date, and whether it comes from the draft rule. Every Colorado fact
marked `not published` or `inferred` names in its note the recheck against this increment's stored sources and its
date, and the Done entry lists each such fact with its result. Each Colorado finding named under Delivers appears in
the Done entry with the facts or rows it produced, or why it produced none. The checker's list of the corpus's own
files names no retired file, and every file left in `docs/domain/` is a stored source in the manifest, the extract, a
state facts file, the open questions, the § 435.603 extract, a research record or prior art marked as predating the
rule.

### Needs from you

Whether to keep the other states' checked-once values in the facts files, as proposed, or leave them in the research
records. (Decided 2026-10-22 by the owner: they are not moved into the facts files. They leave with `state-options.md`
and stay in the dated research records, as decision record 0006 records.)

## 5. The domain skill, complete

### Delivers

The skill with all its rows, the number labels, CMS's vocabulary in English and Spanish, with the Spanish renderings
the research found wrong (research L5-19), the error checklist and a dated watch list. Under L5-19 the vocabulary's
entry for half-time quotes "al menos a tiempo parcial" from page 3 of Colorado's Spanish letter, which increment 4
stores, as a rendering that reads as part-time and so blurs half-time with less than half-time; the entry says that
reading is the research's, not a native speaker's (ledger L5-19). The vocabulary takes in the
terminology note in the header of `rule-extract.md`, which increment 4 retires, so it is read from git history. The
error checklist is a list in the skill naming each error this corpus has made and the row that corrects it, drawn from
the rows' Notes, where increments 2.1 to 2.8 quote the entries of `what-matters-most.md` section 12 that their rows
correct, and from errors found after 2026-10-16 (decision record 0006). The watch list holds Massachusetts v. Oz,
decided on 2026-10-29, with the time to appeal and any request to stay, Taylor v. Kennedy, the IRS proposed rule open
for comment until November 30, 2026, Colorado's rule, SNAP's pending rule, and the next eCFR check. (Corrected
2026-10-29: said "The watch list holds the Massachusetts v. Oz hearing on October 22, 2026,"; decision record 0013; read
in docs/domain/sources/courts/massachusetts-v-oz-1-26-cv-12962-149.txt:20.)

### Deliberately not

App code, and any change to `AGENTS.md`'s four rules, which the skill may sharpen and may not loosen.

### Why this shape

The skill is what every later session reads, so it comes last, from a corpus that is already checked.

### How you know it worked

`/usr/bin/python3 -m unittest discover -s tests` (3.9.6) and `/opt/homebrew/bin/python3 -m unittest discover -s tests`
(3.14.6) both pass, each run as its own command, and `scripts/check-corpus.py` exits 0 under both, each by its path.
A fresh session given five questions from the error checklist loads the skill without being told to, as in increment
1, and answers each with the right citation and the row's identifier. The questions are written before the session
runs.

### Needs from you

Nothing.
