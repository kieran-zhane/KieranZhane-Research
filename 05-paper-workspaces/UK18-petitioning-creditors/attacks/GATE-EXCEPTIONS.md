# UK-18 gate exceptions

Eight cross-reference findings verified by hand on 8 August 2026. Every target is a
method, uncertainty, limitation or conclusion section cited for the ANALYSIS behind a
figure that the citing sentence itself reports. Numeric support attributes every number in
a sentence to every internal reference in it, so a sentence of the form "X, estimated as
Section n describes" fails whenever Section n describes the estimator without reprinting X.

None is a pass. Each carries its evidence, is printed on every run, and goes stale if its
finding stops firing. Re-run the gate after any edit, because entries are pinned to a line.

Format: `- check | file:line | evidence`

- xrefs | manuscript/MANUSCRIPT.md:19 | Section 6.4 is "Limitations". The 7.10 is a figure the citing sentence reports and the limitation section discusses the caveat attaching to it, without reprinting it.
- xrefs | manuscript/MANUSCRIPT.md:29 | Section 7 is the Conclusion, cited for the argument the sentence summarises. The lexical arm scores one clause against a whole conclusion and matches 1 of 13 distinctive words, which is what a forward reference to a summary looks like.
- xrefs | manuscript/MANUSCRIPT.md:77 | Section 5.4 is "Full creditor-type composition", cited for the composition analysis. The 1,798, 23 and 24 are counts stated in the citing sentence.
- xrefs | manuscript/MANUSCRIPT.md:111 | Table 1 is cited for the classification it tabulates; the 0.3 is a rate the citing sentence computes from it rather than a cell the table prints.
- xrefs | manuscript/MANUSCRIPT.md:127 | Same relation to Table 1: 23.5 is derived in the citing sentence, not printed in the table.
- xrefs | manuscript/MANUSCRIPT.md:157 | Section 4.2 is "Uncertainty", cited for how the intervals are constructed. The six figures listed are the resulting estimates and intervals, which the uncertainty section produces rather than contains.
- xrefs | manuscript/MANUSCRIPT.md:175 | Same target, same relation, for the recode figures 6.1, 9.1 and 1.8.
- xrefs | manuscript/MANUSCRIPT.md:175 | Section 4.1 is "Estimand and estimators", cited for the estimator definitions. The 2.4, 56.4 and 61.1 are results computed with those estimators.

## What would close these properly

All eight fall to one improvement: attribute a number to its nearest owning reference
rather than to every reference in the sentence, and treat a section cited for an estimand,
an estimator, an uncertainty treatment or a limitation as supporting that method rather
than the figures the citing sentence reports.
