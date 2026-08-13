# UK-22 gate exceptions

Ten cross-reference findings verified by hand on 8 August 2026. Every target is a named
section cited for the METHOD, DETECTOR or ARGUMENT behind a figure the citing sentence
itself reports, or an argument the citing clause summarises. Numeric support attributes
every number in a sentence to every internal reference in it, so "X, using the detector of
Section n" fails whenever Section n defines the detector without reprinting X. Lexical
support scores one clause against a whole section body, which is what a summary reference
looks like.

Both target sections were checked directly: Section 4.4 runs lines 170 to 196 and contains
neither 69.6 nor 47.7; Section 5.4 runs 338 to 377 and contains neither 3,155 nor 9,731.
Both define the machinery the citing sentences apply.

None is a pass. Each carries its evidence, is printed on every run, and goes stale if its
finding stops firing. Entries are pinned to a line, so re-run the gate after any edit.

Format: `- check | file:line | evidence`

- xrefs | manuscript/MANUSCRIPT.md:26 | Section 4.4 is "The group-affiliation detector", lines 170 to 196, and defines the detector. The 69.6 and 47.7 are match rates the citing sentence reports, produced by that detector rather than printed in its definition.
- xrefs | manuscript/MANUSCRIPT.md:88 | Section 5.7 is cited for the queue-exit argument it makes; the citing clause summarises it rather than repeating its wording.
- xrefs | manuscript/MANUSCRIPT.md:94 | Section 5.6 is "The attack outcome and the restated headline", cited for the restatement it performs. A forward reference to a conclusion shares little vocabulary with the sentence pointing at it.
- xrefs | manuscript/MANUSCRIPT.md:212 | Section 5.4 runs 338 to 377 and is the behavioural-validation section; 3,155 and 9,731 are counts the citing sentence reports and that section does not reprint.
- xrefs | manuscript/MANUSCRIPT.md:232 | Same target, cited for its argument rather than its numbers.
- xrefs | manuscript/MANUSCRIPT.md:410 | Section 4.4 again. Re-pinned from :375 on 13 August 2026: the envelope repair lengthened the manuscript and moved this finding. The citing sentence is now "What the carve-out has in its favour is the argument of Section 4.4, which is definitional, and nothing else", which cites 4.4 for the definitional argument it makes rather than for any wording or figure it prints. Section 4.4 is "The group-affiliation detector" at line 170.
- xrefs | manuscript/response-to-reviewers.md:79 | Section 6.3 is "Design implications, stated with the trade-off attached", cited in one clause of a reply summarising that discussion.
- xrefs | manuscript/response-to-reviewers.md:179 | Section 2.6 is "The delta", cited in one clause of a reply pointing at the quantity it defines.
- xrefs | manuscript/response-to-reviewers.md:259 | Section 5.4 cited in a single clause of a reply describing what that section concluded.
- xrefs | manuscript/response-to-reviewers.md:261 | Section 4.6 is "The age confound and direct standardisation", cited in one clause naming the correction it applies.

## What would close these properly

All ten fall to the same improvement recorded on UK-15, UK-18, UK-19 and UK-20: attribute
a number to its nearest owning reference rather than to every reference in the sentence,
and treat a section cited for a method, a detector or an argument as supporting that thing
rather than the figures the citing sentence reports. This is now the fifth paper carrying
the same exception class, which is itself the argument for making the improvement rather
than continuing to record it.
