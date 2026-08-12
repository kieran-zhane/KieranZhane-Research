# UK-19 gate exceptions

Seven cross-reference findings verified by hand on 8 August 2026. Each is a case where a
sentence reports a RESULT and cites a section for the METHOD behind it, or points at a
section whose argument it summarises rather than whose vocabulary it repeats. Numeric
support attributes every number in a sentence to every internal reference in it, so a
sentence of the form "X, computed as described in Section n" fails whenever Section n
describes the computation without printing X.

None of these is a pass. Each is one person's judgement with evidence, printed on every
run and reported as stale if its finding stops firing.

Format: `- check | file:line | evidence`

- xrefs | manuscript/MANUSCRIPT.md:87 | Section 5.14 is cited for the argument it makes, not for shared wording. The lexical arm scores one clause against a section body and finds 1 of 7 distinctive words, which is what a summary reference looks like.
- xrefs | manuscript/MANUSCRIPT.md:232 | Section 4.3 runs lines 167 to 172 and describes the per-half first-stage METHOD; it prints no three-decimal figure at all. The 0.586 and 0.409 in the citing sentence are results carried in Table 4, and the sentence cites 4.3 for how they were computed.
- xrefs | manuscript/MANUSCRIPT.md:306 | Same target and same relation. Section 4.3 is the split-half method; the six figures listed belong to the results tables, not to the method section that generated them.
- xrefs | manuscript/MANUSCRIPT.md:389 | Section 5.3 runs lines 246 to 252. The citing sentence says the full-panel attacked residual "sits in the middle of the interval of Section 5.3", which is a statement ABOUT that interval, and the four figures given are the scope statistics of the sentence itself.
- xrefs | manuscript/MANUSCRIPT.md:389 | Second finding on the same sentence, same evidence: 49 and 105 are counts stated in the sentence, not quantities attributed to Section 5.3.
- xrefs | manuscript/response-to-reviewers.md:156 | The letter reports what Table 4 was CORRECTED to carry. The 0.257 is the superseded value being reported as replaced, so by construction it is absent from the current table, which is the point of the sentence.
- xrefs | manuscript/response-to-reviewers.md:296 | The letter states that Table 4, Section 5.7, the abstract and the conclusion all now carry 0.464. It cites four locations in one clause, so lexical support scores that clause against Section 5.7 alone and matches none of its five distinctive words.

## What would close these properly

Six of the seven fall to one improvement: attribute a number to the nearest owning
reference rather than to every reference in the sentence, and treat a section cited for a
method as supporting the method rather than the figures. The seventh needs a lexical arm
that can score a multi-location clause against each location separately.
