# UK-20 gate exceptions

Six cross-reference findings verified by hand on 8 August 2026. Every one is a sentence
that reports a figure and cites a section for the analysis behind it, or points at a
section whose argument it summarises. Numeric support attributes every number in a
sentence to every internal reference in it, so "X, which Section n attacks" fails whenever
Section n performs the attack without reprinting X.

None is a pass. Each carries its evidence, is printed on every run, and is reported stale
if its finding stops firing.

Format: `- check | file:line | evidence`

- xrefs | manuscript/MANUSCRIPT.md:51 | The sentence describes the register extract and its coverage, giving 98.1 as a property of that extract, and cites Section 5.4 for the coverage attack that later interrogates it. Section 5.4 runs lines 203 to 240 and does not reprint the extract's own coverage figure.
- xrefs | manuscript/MANUSCRIPT.md:69 | Same relation. The 138 is a count stated in the resolving sentence itself; Section 5.4 is cited for the attack on resolution, not as the source of the count.
- xrefs | manuscript/MANUSCRIPT.md:143 | The free-ladder pair 0.8696 and 0.9091 are the argmax the citing sentence itself reports; Section 5.3, lines 170 to 203, is cited for the refitting procedure that produces them and does not reprint the pair.
- xrefs | manuscript/response-to-reviewers.md:7 | The letter lists what Table 8 was corrected to carry against what it previously carried, so the superseded figures 72, 15.6, 15.7 and 14.2 are absent from the current table by construction. That absence is the point of the sentence.
- xrefs | manuscript/response-to-reviewers.md:70 | Section 5.4 is cited for the argument it makes about coverage. The lexical arm scores one clause of a reply against a section body and matches 1 of 6 distinctive words, which is what a summary reference looks like.
- xrefs | manuscript/response-to-reviewers.md:134 | The reply states that Section 5.2 already framed the placebo correctly and the change is to the abstract. The clause summarises the section rather than repeating its wording, so the lexical arm matches 1 of 6 distinctive words.

## A caution about this file's line numbers

Every entry is pinned to a file and a line, so editing the manuscript or a letter above an
entry moves the finding and the entry goes stale. That happened here: removing one clause
from the response letter shifted two findings by a line, and the gate reported both
exceptions as stale on the next run rather than silently continuing to suppress. Re-run
the gate after any edit and correct the line numbers it reports stale.

## What would close these properly

All six fall to the same improvement: attribute a number to its nearest owning reference
rather than to every reference in the sentence, and treat a section cited for a method or
an attack as supporting that method rather than the figures the citing sentence reports.
The response-letter cases would additionally need the check to recognise that a reply
naming a superseded value is describing a correction, not asserting the value.
