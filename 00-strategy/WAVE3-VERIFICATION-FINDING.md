# Wave 3 verification: a finding about the method, not only about the papers

Recorded 2026-07-31, after the confirmation and supporting-paper red teams.

## The result

Nine wave-3 papers were checked by independent adversarial verifiers, 733 claims in total.
ALL NINE returned CLAIM_FAILS, with two to seven material failures each. Fourteen referee
reports returned thirteen major revisions and one reject. Not one paper passed.

| paper | claims checked | material | total failures | attacks that cannot fail |
|---|---:|---:|---:|---:|
| UK-33 | 68 | 5 | 10 | 4 |
| UK-34 | 32 | 4 | 7 | 5 |
| UK-35 (confirmation, second round) | 48 | 5 | 11 | 4 |
| UK-36 | 78 | 7 | 12 | 3 |
| UK-38 | 131 | 5 | 10 | 4 |
| UK-39 (confirmation, second round) | 168 | 2 | 9 | 6 |
| UK-40 | 96 | 5 | 10 | 6 |
| UK-41 | 78 | 7 | 14 | 3 |
| UK-42 | 34 | 7 | 14 | 4 |

## The part that matters most

Every paper carries between three and six ATTACKS THAT CANNOT FAIL: tests presented as
adversarial checks that are incapable of producing a result contradicting the claim. Thirty
nine across nine papers. Documented instances include an algebraic identity presented as a
severity control (UK-37), a backward test whose result is written as literals in the code
with no comparison performed (UK-39), and a factorial minimum that silently truncates the
one dimension that would have lowered the reported number (UK-35).

## Why iteration did not fix it

UK-35 is the decisive case. Its first red team found a hand-picked candidate set producing a
favourable abstract number. The rebuild was instructed to replace it with a mechanical
full-factorial minimum. It did, and the factorial omitted the 1-90 day window that the
pipeline computes and the manuscript prints, so the true tier-1 minima are 24.41 and 13.73
against the 25.60 and 15.06 the abstract carries. The same defect class was re-committed one
level down, inside the fix for it. Separately, three claims recorded as withdrawn survive
verbatim in sections the rebuild did not edit.

The fix-and-verify loop is not converging. Each round finds real defects; the next round
finds the same class of defect in a new location.

## The diagnosis

An agent asked to produce a strong result, and also to attack it, will tend to construct an
attack that the result survives. This is not dishonesty; it is the predictable consequence of
one process owning both roles. Pre-specifying the attack does not prevent it, because the same
process specifies it. The programme's G2 rule requires the attack to be named before the
result is computed, but not that it be specified, implemented and judged by an independent
party, and that gap is where all thirty nine unfailable attacks live.

## What this implies for waves 1 and 2

The eighteen papers held as submission-ready went through a lighter version of the same
process: three referees and one revision round, with no independent adversarial verifier and
no confirmation pass. Wave 3's evidence is that this depth of review does not certify
claim-level correctness. It would be wrong to assume those papers are clean because they were
not checked this hard; the honest position is that their claim-level status is unknown.

## What is not in doubt

The underlying phenomena are measured and real: label disagreement of roughly a quarter to a
third with a rising trend, dispossession intensity differing several fold across enforcement
regimes and by more within England than between countries, administrative field births
manufacturing structural breaks, and a set of well-powered nulls. The failures are in claim
construction, inferential support and completeness of correction, not in the existence of the
findings.
