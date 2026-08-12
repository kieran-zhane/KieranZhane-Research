# UK-15 gate exceptions

Four cross-reference findings verified by hand on 8 August 2026 and recorded as correct.
Each is a case where the check is right about its rule and wrong about this sentence.
None is a pass: each is one person's judgement with its evidence attached, re-checked on
every run, and reported as stale if the finding stops firing.

Format: `- check | file:line | evidence`

- xrefs | manuscript/MANUSCRIPT.md:52 | The numbers 58, 42, 53 and 47 belong to the commissioned evaluation cited as reference [2] in the same sentence, not to Section 1, which is cited only for the recipient-income figure. Numeric support attributes every number in a sentence to every internal cross-reference in it and cannot see that an external citation owns them.
- xrefs | manuscript/MANUSCRIPT.md:252 | The flagged 1 is the label of "Test 1", not a quantity, and 69,259 is the numerator count stated in the sentence itself rather than a figure attributed to Table 3, which reports the index under three denominators and correctly does not carry it.
- xrefs | manuscript/MANUSCRIPT.md:277 | The four block contributions are PRODUCTS of Table 4's own share and C_IMD columns and are therefore not printed in it. Verified: 0.475 x 0.1235 = +0.0587, 0.369 x -0.1243 = -0.0459, 0.117 x -0.0117 = -0.0014, 0.039 x 0.1517 = +0.0059, summing to +0.0173, which is the aggregate index. The sentence is exactly right; numeric support matches literals and cannot see a product.
- xrefs | manuscript/MANUSCRIPT.md:451 | Section 6.1 is headed "Why the index fails, stated as a general point" and is precisely the argument the citing sentence points at. The citation is correct; lexical support scores one short clause against a section heading and body and finds too little overlap to confirm it.

## What would make any of these stop being an exception

The first three would be closed by a numeric-support arm that attributes a number to the
nearest owning reference rather than to every reference in the sentence, and that can
evaluate products of a target table's own columns. The fourth would be closed by a
lexical arm that scores against the cited section's argument rather than its vocabulary.
Both are real improvements to the check and neither was in scope today.
