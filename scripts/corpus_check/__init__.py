"""The policy corpus checker, run as scripts/check-corpus.py. One module per part of the corpus:
constants, report, files, dates, headings, rows, sources, superseded, manifest_entries, manifest, citation_links,
quotes, states, questions, plain_fields, reading_level, skill, quoted_titles, review, and run, which runs them in
order.

What it reads:
- the extract, docs/domain/community-engagement-extract.md: its one # title, on line 1, its ## topic headings, none
  used twice, the blank line before and after each heading, its rows, each row's fields, each field's value, and
  each Source, which must rest on a stored source with a manifest entry, other than a PDF, on a line that exists,
  holding the quoted words, a line that is no [[page N]] line of a PDF's extraction and none of the lines the
  manifest marks superseded, as superseded.py's docstring sets out; each eCFR date a Citation names, the date of eCFR
  text a Source rests on; a Citation's parts, here and in the state facts, separated by exactly '; '; and what each
  row's Citation links to on the review pages, against the CMS documents its Sources rest on, the pages they hold
  and the addresses the manifest gives the stored FAQs, as citation_links.py's docstring sets out; and each
  `path:line "words"` a Note quotes outside a dated mark, as quotes.py's docstring sets out;
- the manifest, docs/domain/sources/MANIFEST.json: each manifest entry's keys, which must be the listed ones and no
  others, with no empty string under any key of the entry or of its retrievals and superseded items, and each
  retrieval and superseded item holding its own keys and no others; its cited_url and each retrieval's served_url,
  an http:// or https:// address or `not recorded`; each retrieval's retrieved, a UTC ISO 8601 time with a Z or
  `not recorded`; each superseded item's by, which must name a manifest entry; for each PDF under
  docs/domain/sources/, an entry for its extraction, the PDF's path with .txt in place of .pdf, derived from that
  PDF by the script's command, whose first line is [[page 1]] and whose later [[page N]] lines each count one more
  than the last; a PDF extraction's derivation, the extraction script's command followed by its SHA-256 and the
  macOS and Swift versions, or `not recorded` for an entry derived from a PDF elsewhere; its path,
  which must be relative, in docs/domain/, free of `..` segments, and neither a research record nor one of the
  corpus's own files; and each stored source's presence, as a file git lists at exactly that path and not a symlink,
  its SHA-256 hash and its `git check-attr -z text` answer, which must be unset. A path that cannot be opened or
  hashed is reported as a problem;
- the state facts, every docs/domain/states/*.json git lists, federal.json and co.json required: each file's name,
  the federal file's name, which must be Federal default; each state fact's keys and values, its row, its checked
  value, which takes a row's Verified vocabulary less `no`, its citation as its first source's tier reads it, and
  each of its sources, checked as a row's Source is, with a url that is an http:// or https:// address; and each row
  of a pair in CHOICE_PAIRS, whose State election must be yes;
- the open questions, docs/domain/open-questions.md: each ### question's list of fields, in the forms and order
  questions.py's docstring sets out, among them the three plain fields of decision record 0028, which plain_fields.py
  holds to their limits, measured by reading_level.py; every word in Raised shaped like an
  identifier, which must name a row; every row whose Rule or Note says open question, which some question's
  Raised must name; the blank line before and after each heading; each Source, in any form, checked as a row's is
  and never on lines the manifest marks superseded; and each `path:line "words"` quoted in a field other than
  Source, as quotes.py's docstring sets out;
- the skill, .kiro/skills/medicaid-community-engagement/: its main file, SKILL.md, with its frontmatter, its length, its
  ## Topics, ## Precedence and ## Watch list headings, each exactly once, and the list items under ## Topics, each
  starting with a link to a topic file that exists, at least one of them, in the order of the extract's ## topic
  headings; the watch list file, watch-list.md, which must exist, which the text under ## Watch list must link, and in
  which, as anywhere in the skill, a bracketed word shaped like an identifier must name a row; and each topic file,
  every .md file directly in references/, which must be linked and hold at least one rule item: its first line, # and
  its title, its length, and each list item, which is a rule item, its ## group heading, continuation indent, words
  before the identifier, identifier, citation and numbers, each in its row's Rule or State election, and that its row
  stands under the ## topic the file's title names; and that each row of the extract has exactly one rule item across
  the topic files. A line inside a fenced code block is neither a heading nor a rule item; the bracketed-identifier
  scan still reads it. An absent SKILL.md is reported on a line of its own, neither references/ nor
  the watch list file is checked, and the rest is;
- the titles quoted after "open question" in the extract, the open questions and the skill, each of which must be the
  ### heading of a question in the open questions, as quoted_titles.py's docstring sets out;
- the review pages, docs/review/: each file there, at any depth, must be one scripts/build-review-pages.py makes and
  hold exactly its bytes, and each page it makes must be there. The pages are made in memory by importing the
  generator's package, scripts/review_pages/, which reads the corpus from the disk; nothing is written. When the
  generator cannot make them, as when an orientation names a row or an open question that does not exist, that is
  reported. A docs/review/ holding no file is reported absent on a line of its own and the rest is checked.

How it lists files: `git ls-files -z --cached --others --exclude-standard`, so files git ignores are skipped. Every file
it lists in docs/domain/ outside docs/domain/research/ must be a manifest path or one of the corpus's own files,
OWN_FILES in constants.py. The extract, the open questions, the manifest, the state files and the skill are read
only when git lists them, so one git ignores is missing, or for the skill absent, as it would be from a clone; when
git cannot list files, they are read from the disk.
"""
