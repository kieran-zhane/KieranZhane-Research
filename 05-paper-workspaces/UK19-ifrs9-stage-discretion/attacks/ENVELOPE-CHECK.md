# UK-19 envelope check: the abstract's interval against the paper's own product space

Run 2026-08-08 by the ANALYST with the shared tool
`_shared-tools/candidate_space.py` v1.0. Deterministic, SEED = 0, single
process. Script `code/v2/10_envelope.py`, console log `code/v2/envelope.log`,
machine output `code/v2/envelope.json`. `attacks/WITHDRAWN.txt` was written
before this sweep. The manuscript was not edited at this stage.

CLAIM UNDER TEST. Abstract: "We therefore report the interval 0.318 to 0.865,
not a point." Conclusion: "the least favourable sample cut, the 93 continuously
reporting banks, leaves 0.318". Section 5.3: "0.318 the lowest figure any
reported cut produces". Both endpoints are read off a one-at-a-time star: the
specification ladder is varied on the full panel only, and each of the four
robustness cuts is applied one at a time at S3 only.

## The space, derived from the paper's own code

Sources parsed and fingerprinted: `code/04_attack.py` (sha256 561faa6aead9e8d9,
452 lines) and `code/06_redteam_fixes.py` (sha256 baf4b0624e971c60, 630 lines).
No level typed by hand; the tool refuses hand-written lists. Twelve varying
constructs flagged by the under-enumeration audit were dismissed with recorded
reasons (result-accumulator dicts, merge plumbing, Monte Carlo draw counts, the
Table 3 benchmark-measure vocabulary, the split-half construction switch), each
judged not a dimension of the interval statistic; the judgements are in
`envelope.json`.

| dimension | levels | read from |
| --- | --- | --- |
| D_spec | S0, S1a, S1b, S2, S3, S4 | SPECS registry dict in 06_redteam_fixes.py; spec() call tags in 04_attack.py |
| D_minq | 4, 16 | variance_components min_obs default; the banks_ge_16q filter literal |
| D_core | off, w_core >= 0.5 | the core-lending row filter of 04_attack.py |
| D_size | off, gca_tot >= EUR 10bn | the loan-book row filter of 04_attack.py |
| D_tail | 0, 0.001, 0.01 | tail fractions in trimming or winsorising calls anywhere in code/*.py |

Full product 144 cells, all admissible, all 144 computable. The paper's
published exploration is the star through (S3, full panel, no trim): 11 of 144
cells, 7.6 per cent of the space.

Estimator identity: the v2 basis machinery, previously verified to 1.2e-14
against the published routine, and all ten published anchor cells reproduced
here before any extreme was computed (S0 0.865237, S1a 0.865126, S1b 0.612948,
S2 0.868022, S3 0.551391, S4 0.474739, core cut 0.528175, size cut 0.514598,
winsorised 0.463039, T >= 16 cut 0.317738; every one matched to 1e-6).

## True extremes over the derived space

| extreme | style share | winning cell |
| --- | --- | --- |
| minimum | 0.128 | S4 with home-supervisor effects, continuous reporters T >= 16, w_core >= 0.5, gca_tot >= EUR 10bn, untrimmed outcome; 80 banks, 1,663 observations, sigma_mu 0.99 pp, F = 4.04 |
| maximum | 0.882 | S2 quality-only specification, all reporters, gca_tot >= EUR 10bn, untrimmed outcome; 103 banks, 1,997 observations, sigma_mu 6.78 pp, F = 146.2 |

Full precision: minimum 0.127586 (F p-value 6.8e-27 on 79 and 1,486 degrees of
freedom), maximum 0.882250. Cells evaluated 144 of 144; skipped 0.

## Certified family bounds

The bracketed intervals below are true extremes over the named sub-space, each
carried by the winning cells shown above or in the tables that follow.

- [0.128, 0.882] over the full 144-cell product of the paper's own dimensions.
- [0.128, 0.553] over the 48 confound-admissible cells, specification S3 or S4,
  the control sets at least as rich as the attacked specification.
- [0.260, 0.553] over the 24 cells of S3 alone, the specification the paper's
  own robustness section uses.

## Comparison with the published bound

The published interval 0.318 to 0.865 is a star range, and both of its
endpoints sit strictly inside the space the paper's own code varies.

- Lower endpoint. 27 of the 144 cells, and 24 of the 48 confound-admissible
  cells, fall below 0.318. The true minimum 0.128 is 0.190 below it. Twelve of
  the 48 confound-admissible cells also fall below 0.230, the register's
  OVERTURNED threshold of 0.318 minus one delete-one-bank jackknife standard
  error, a bar the paper's own sampling noise cannot explain.
- Upper endpoint. 10 of the 144 cells exceed 0.865. The paper's own published
  S2 full-panel figure, 0.868, already exceeds it; the true maximum is 0.882.
- The star the paper published reaches 0.3177 to 0.8680 and touches 7.6 per
  cent of the space. This is the portfolio's dominant defect, reproduced here:
  the star extremes were published as bounds and the true extremes sit outside
  them in both directions. UK-19 is not one of the two papers whose published
  bound was the true extreme.

The sentence "0.318 the lowest figure any reported cut produces" is literally
true of the reported set and false of the space: the binding constraint is not
the sample cut alone but the cut CROSSED with the richer specification, a cross
the paper never computes.

## Ten lowest confound-admissible cells

| rank | style share | spec | minq | core | size | tail | banks | obs | F |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0.1276 | S4 | 16 | 0.5 | 10000 | 0 | 80 | 1,663 | 4.04 |
| 2 | 0.1279 | S4 | 16 | 0.5 | 10000 | 0.001 | 80 | 1,663 | 4.05 |
| 3 | 0.1375 | S4 | 16 | 0.5 | 10000 | 0.01 | 80 | 1,663 | 4.31 |
| 4 | 0.1422 | S4 | 16 | 0.5 | off | 0 | 88 | 1,841 | 4.47 |
| 5 | 0.1428 | S4 | 16 | 0.5 | off | 0.001 | 88 | 1,841 | 4.48 |
| 6 | 0.1488 | S4 | 16 | off | 10000 | 0 | 84 | 1,788 | 4.72 |
| 7 | 0.1495 | S4 | 16 | off | 10000 | 0.001 | 84 | 1,788 | 4.74 |
| 8 | 0.1520 | S4 | 16 | 0.5 | off | 0.01 | 88 | 1,841 | 4.75 |
| 9 | 0.1600 | S4 | 16 | off | 10000 | 0.01 | 84 | 1,788 | 5.05 |
| 10 | 0.1881 | S4 | 16 | off | off | 0 | 93 | 1,984 | 5.94 |

The minimum is not a lone artefact: every one of these cells keeps 80 to 93
banks and 1,663 to 1,984 observations, samples the size of the paper's own
binding 93-bank cut, and every F is significant at any conventional level.

## Per-specification envelope

| specification | floor | floor cell | ceiling | n cells |
| --- | --- | --- | --- | --- |
| S0 | 0.6979 | T >= 16 with w_core >= 0.5 | 0.8812 | 24 |
| S1a | 0.6951 | T >= 16 with w_core >= 0.5 | 0.8793 | 24 |
| S1b | 0.2933 | T >= 16, w_core >= 0.5, gca_tot >= 10bn | 0.6138 | 24 |
| S2 | 0.6823 | T >= 16 alone | 0.8822 | 24 |
| S3 | 0.2598 | T >= 16, w_core >= 0.5, gca_tot >= 10bn; 80 banks, 1,663 obs, F = 8.29 | 0.5532 | 24 |
| S4 | 0.1276 | T >= 16, w_core >= 0.5, gca_tot >= 10bn; 80 banks, 1,663 obs, F = 4.04 | 0.4772 | 24 |

## The data-derived extension the code literals do not reach

The tool's space is a lower bound on the true space (limitation L4): the code
names T thresholds 4 and 16 only, while the panel's own T support continues to
22. The register's pre-identified single cells on that support, computed in
V2-RUN.md with the identical estimator and recorded in
`code/v2/named_cells.json`, extend the floor further:

| cut (data-derived T support) | S3 | S4 |
| --- | --- | --- |
| T >= 18 | 0.2741 | 0.1497 |
| T >= 20 | 0.2686 | 0.1268 |
| T >= 22 | 0.2232 | 0.1079 |

The lowest of these, 0.1079 at S4 with T >= 22 (79 banks, 1,738 observations,
F = 3.66), sits below the code-literal envelope minimum. Any repaired interval
quoting 0.128 as the floor of the code-derived space must therefore say which
space it bounds, and must not present it as the floor of every defensible cut.

## What survives, reported with equal prominence

The qualitative headline is not in doubt anywhere in the space. The smallest F
statistic over all 144 cells is 4.04 (p = 6.8e-27): every admissible cell, at
every specification and every cut the paper's own code can produce, rejects
the null of no persistent bank component. What fails is the interval that
carries the headline, at both ends. The persistent component is real; its
published lower bound is not.

## Limitations

The space is derived from the two sources named above; dimensions varied in
other files, edited between runs, or realised through global state are
invisible (L1, L2, L6). Five of the six dimensions carry runtime-derived
levels read off the pipeline source text by regex at build time, flagged L3 in
the tool report. Continuous parameters are enumerated only at the values the
code names (L4), and the section above shows that extension beyond those
values lowers the floor further. Levels and provenance, exclusion rules
(none), dismissals, and the full tool report are in `code/v2/envelope.json`.
