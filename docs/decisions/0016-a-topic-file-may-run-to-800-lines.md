# 0016. A topic file may run to 800 lines

Date: 2026-12-01

Status: Accepted on 2026-12-01, decided by the owner

## Context

The epic design's Formats say a topic file "stays under 500 lines", and the checker fails a topic file, as it fails
`SKILL.md`, past 500 lines, with one constant for both (`SKILL_MAX_LINES` in `scripts/corpus_check/constants.py`). The
Agent Skills specification gives that figure for `SKILL.md`: "Keep your main `SKILL.md` under 500 lines. Move detailed
reference material to separate files." For a reference file it gives none, saying "Keep individual reference files
focused. Agents load these on demand, so smaller files mean less use of context."
([agentskills.io/specification](https://agentskills.io/specification), read 2026-12-01; decision record 0004.)

Topic 2.3, exceptions for a month, holds 96 rule items over its two halves, 34 from increment 2.3a and 62 from 2.3b.
On 2026-11-14 2.3b's build wrote the topic file at 541 lines and then shortened items until it had 500. The review
found conditions lost in the shortening: whose active treatment counts for ICF/IID services, the purpose of an
institution for individuals with intellectual disabilities, that written certification still applies to psychiatric
care given in an emergency, whose expectation of a 24-hour stay counts, and the months in which leave counts for a
person who does not travel with their dependent, among others (full review 2026-11-14, R1-B3 to R1-B5, R3-B1 and
R4-1). Restored at full length, the file is 620 lines and 65,006 bytes (`wc -lc`). On 2026-11-14 a fresh session on
each model family read it whole at 620 lines before answering a question on a hospital stay. Decision record 0015
sized topics 2.6 and 2.7 at about 75 and 78 rows or more.

## Decision

A topic file may run to 800 lines. `SKILL.md` keeps the Formats' limit of 500 lines, the specification's figure.

A rule item is never shortened to fit a line count. A topic file that would pass 800 lines is split by a decision
record before it does, as decision record 0015 splits a topic past 64 rows.

## Consequences

The checker counts `SKILL.md` against 500 lines and each topic file against 800, each with a test of the count that
passes and the one that fails. The epic design's sentence on topic files and its list of what the checker fails carry
dated corrections naming this record. Topic 2.3's file passes at 620 lines.

A topic file of 800 lines at the widths topic 2.3's file has is about 84,000 bytes, roughly 21,000 tokens at four
characters a token, an estimate. A session reads it after `SKILL.md` when a question falls in its topic.

## Alternatives considered

Splitting topic 2.3 into two topics, each with its own `##` heading, topic file and review page. It would change
decision record 0006's eight topics and rename the heading and files increment 2.3a committed.

Keeping 500 lines by shortening items, which is how the conditions above were lost.
