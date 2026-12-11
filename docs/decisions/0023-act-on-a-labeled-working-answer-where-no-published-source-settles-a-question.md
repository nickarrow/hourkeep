# 0023. Act on a labeled working answer where no published source settles a question

Date: 2026-12-10

Status: Accepted on 2026-12-10, decided by the owner

## Context

Every row in `docs/domain/community-engagement-extract.md` rests on a stored source a reader can open, and so does every
answer under decision record 0022, which says an answer that is not published does not count. `AGENTS.md` sets the
floor: any rule HourKeep encodes carries a citation to what says it, and "Anything that cannot carry one is a guess and
gets labelled rather than shipped quietly." The hhs-benefits skill adds that "A hedge with no next action is worse than
a verdict."

Many open questions may never get a published answer. CMS has answered some only in settings that are wide but not
published. On November 24 and December 2, 2026 it held calls with the vendors that support state Medicaid systems, each
attended by many people from outside government, more than 200 on one of them by the owner's estimate. There it answered
questions HourKeep lists as open, among them whether every state, and not only those that sued in Massachusetts v. Oz,
is to drop the words of the medically frail definition the court vacated, and how a state's hold harmless period under
CMS's letter SMD 26-006 works for a person. The calls set no not-for-attribution ground rules, CMS gave its answers to
help vendors and states with questions on Public Law 119-21, and the owner may use what he learned on them for HourKeep,
as he confirmed on 2026-12-10. Other questions nobody has answered at all. The owner was on the calls, and until now the
corpus has used what he heard only as leads, never quoted, cited or named in a tracked file.

While a question stays open, nothing HourKeep shows a person can rest on its answer, and organizations that read the
corpus are held up the same way. The owner, on 2026-12-10: "I don't want to put words in CMS' mouth, but they also
provided answers to try and help the community, us." And later that day: "the reality is, we may never get actual
answers documented. I can ask CMS, but it may just never happen, and if it never happens, leaving the questions open
means that HourKeep can't progress." He asked for a way to "document this as we know it, and still proceed forward",
knowing it "would be a much less strong position than a documented source".

## Decision

Two kinds of line may join an open question in `docs/domain/open-questions.md`, after its last `Source` and before its
`Note`. Both are the owner's, in words he approves. Neither answers or narrows the question, so it stays in the open
form with its reasons, and decision record 0022's rule that an unpublished answer does not count stands.

The first records what CMS said where it did not publish:

```
- Understood: YYYY-MM-DD, from <event>: <what the owner understood CMS to say>
```

`YYYY-MM-DD` is the date the owner approved the line, and `<event>` names the setting by its kind and month and names no
person. After the colon comes his paraphrase of CMS's answer, in one or two plain sentences and with no quotation marks,
because it is his understanding and not CMS's words. Only what CMS said counts, not what anyone else on the call said or
asked. An agent may draft the line from his notes of the call, which stay out of the repository and are never quoted,
cited or stored.

The second says what HourKeep does until a published source settles the question:

```
- Working answer: YYYY-MM-DD: <what HourKeep does, and what that rests on>
- Error direction: <dangerous, burdensome or neither>
- Next step: <what HourKeep tells a person to do>
```

A working answer rests on an understanding the question holds or, where nobody has answered, on the stored sources
alone. Its error direction uses a row's three words, by a row's definitions, for what follows if the working answer is
wrong. Its next step protects the person whichever way the answer turns out, which is how a working answer meets
`AGENTS.md`'s rule that a person be told what they can do next. Where no step can do that, HourKeep takes the reading
whose error costs a person least, and the working answer says so. On whether the vacatur reaches the states that did not
sue, for example, a working answer might treat the vacated words as gone in every state, with a next step telling a
person in such a state to claim the medically frail exclusion, ask their agency to confirm it and keep a record of any
hours until it does.

HourKeep acts on a working answer. The skill restates it, the open questions page shows it, and the app may use it,
labeled as HourKeep's working answer and not published by CMS wherever a person reads it, on a screen or in the printed
package. To a person it is Conditional, naming the unpublished answer it depends on, and it comes with its next step. It
never states anyone's status: whether the requirement applies to a person, and whether they met it, stay Deferred, as
`docs/design.md` decides. Nor does it stand in for a state's choice, since where a state has published nothing HourKeep
says it does not know what the state chose. No row rests on a working answer or an understanding, and in the skill's
Precedence both rank below every published source.

A published source governs as soon as it speaks to the question. If it answers the question, the question takes decision
record 0022's answered form, so the working answer and any understanding leave it, its Note says whether the published
answer matched them, and HourKeep follows the new rows. If it narrows the question or contradicts the working answer,
the working answer is corrected with its date or withdrawn. The owner may withdraw one at any time, and each docket and
watch check lists those in force.

The review of a change that adds understandings gains one reviewer whose source is the owner's notes. It checks that CMS
said what each understanding says, that the paraphrase adds or drops no condition, and that the line quotes and names no
one, and it writes only to the review's scratch folder. Every other reviewer stays off the notes, and the review checks
each working answer's error direction and next step against the stored sources as it checks a row.

## Consequences

The Formats in the epic design change in four places. The paragraph on `open-questions.md` gains the two kinds of line,
and the checker's list gains their checks. The section on topic files gains a rule item that restates a working answer:
it opens with "Working answer, not published:" and ends with the title of its open question, where a row's item ends
with the row's identifier. The section on the review pages says how the open questions page shows both.

The checker fails an `Understood` line not in its form, with a date that is not a real date, or holding a quotation
mark. It fails a `Working answer` with no `Error direction` of the three words or no `Next step` after it, either kind
of line in a question holding `Answered` or `Moved` or out of its place, a working answer that no rule item restates,
and a working-answer item that names no open question holding one. Its tests come first, one for each failure.

The open questions page gains a group, after the open groups and before the answered questions, of the open questions on
which HourKeep works from a working answer. Each shows its understandings, its working answer, its error direction and
its next step, labeled as the maintainer's and not published by CMS, and the page's opening paragraph says what the
labels mean. Each keeps its comment links, so someone who was on a call can confirm or correct an understanding.

The skill's Precedence gains the rank above, and `SKILL.md` says a session answering a person may use a working answer,
labeled Conditional with its next step and naming its question, and never an understanding by itself. `AGENTS.md`'s
description of `open-questions.md` says it also holds the working answers HourKeep acts on. The watch list gains one
item for the questions that hold a working answer or an understanding, the event being a published text on any of them.

`docs/design.md` changes in three places, each with a dated mark. Under "Proof, month by month", Conditional also covers
what depends on an answer CMS has not published, named with its working answer. Under "What counts as working", a rule
HourKeep applies traces to a citation in the verified corpus or is a working answer, labeled and traced to its open
question. Under "What has to be true", the skill lists each working answer with its open question, and the decision of
2026-10-16 that anything a person reads waits until the rules it uses are verified gains that a working answer, which no
source can verify, may be used once the owner has approved it and the review that added it has checked it. Its sections
on states and on what HourKeep will not do stay as they are.

Outside the repository, the owner's posts may say what he understood and what HourKeep works from, in the same terms.

The change that first applies this reads every open question against the owner's notes of the CMS calls, read-only, and
drafts an understanding and a working answer for each question CMS answered there. It also lists the open questions
whose answers HourKeep's screens most need, as candidates for working answers on the stored sources alone, for the owner
to choose among. Then it builds the forms, the checks and the page, adds what the owner approved and has a full review
with the reviewer above. It is increment 2.10 of epic 0001, built before 2.5b.

## Alternatives considered

Keeping what CMS said on its calls as leads only, as the corpus has so far. The pages would go on calling a question
open without saying what CMS told a wide audience, and HourKeep could not act on it.

Recording understandings as information only, as the first draft of this record did. Readers would see what the owner
heard, but HourKeep, and anyone building on the corpus, still could not proceed on a question CMS may never answer in
writing.

Marking a question answered on the owner's account, or resting a row on an understanding. No reader could open the
answer to check it, `AGENTS.md`'s rule on citations would be broken, and the rows, which hold only what a reader can
open, would hold something nobody can.

Storing the notes, or a summary of the call, as a source, or quoting CMS from them, or naming who spoke. CMS did not
publish the call, the notes are the owner's and may be wrong in places, and exact words from it would be put in the
mouths of CMS and its staff without their consent.

Working answers only where CMS has spoken. Many questions will get no answer from anyone, and what keeps a working
answer safe is its next step, not the understanding behind it.

Always taking the reading whose error costs a person least, with no next step. That reading is not always clear: on the
vacatur, either reading can cost a person coverage if it is wrong, and a hedge with no next action leaves the person
nowhere to go.
