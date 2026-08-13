# UK-18 envelope check

Run 2026-08-08 by the ANALYST. Tool: `_shared-tools/candidate_space.py` v1.0
(AST-derived space; hand-written level lists refused). Script:
`code/v2/envelope_check.py`, output `code/v2/_envelope.json`, SEED=0, shared
venv, no network. Sources parsed and fingerprinted:

| source | sha256 (first 16) | role |
|---|---|---|
| code/v2/a1_dominance.py | 3ff33a42b65fb1f3 | estimator x uncertainty x band grid, the paper's own A-1 analysis code |
| code/v2/v2lib.py | b3828ca50941e26c | shared estimator helpers |
| code/uk18lib.py | b698fd3fec8197da | the paper's estimator library (wilson, strat_estimate, poststrat_posterior) |

Cross-check: every band-off cell's point and interval lower bound reproduces
the paper's own `a1_dominance.run_attack` grid to 4 decimals (CLEAN), the grid
the v2 ADJUDICATOR independently rebuilt on 2026-08-07. Upper bounds are the
mirrored quantile or z-limit of the identical objects, same seeds, same draw
counts (20,000 Jeffreys draws; 10,000 day-cluster bootstrap replicates).

## 1 The statistic and the published bounds

The abstract carries the window HMRC share of advertised petitions,
2022-01-01 to 2026-07-19: point 50.6 per cent (E2 preferred, Jeffreys 49.6 to
53.4), and the claim that the least favourable admissible interval is E1's
44.6 to 55.9 per cent. Section 5.1 carries the dominance factor (HMRC over
the residual category) as a bare 1.36 (1.35 in the pre-RT13 display). The
abstract also claims the volume-recovery share 87.4 per cent (83.1 to 91.7)
is the floor of its base family ("every rebasing ... raises that share").

## 2 The derived space

Dimensions read off the paper's own analysis code, not supplied:

| dimension | levels | provenance |
|---|---|---|
| D_estimator | pool, E1_year, E2_template | a1_dominance.py:140, loop over `est` |
| D_uncertainty | normal, wilson, jeffreys_mc, day_cluster_boot | a1_dominance.py:155, loop over `unc` |
| D_band | False, True | a1_dominance.py:189, loop over `band` |

Full product 24 cells. One exclusion rule (kind: structural): the 12 band-on
cells subtract the pooled Wilson half-width from interval bounds that already
carry the same stratum-rate sampling variance, double-counting one
uncertainty; both registered claim-true controls fail on that sub-grid
(V2-RUN.md section 1), so it cannot score. ADMISSIBLE CELLS: 12. A
one-at-a-time star through any base cell reaches 7 of the 24 product cells,
6 of the 12 admissible (50 per cent).

Sixteen audited varying constructs are claimed by no dimension and are each
dismissed with a recorded reason (see `_envelope.json`). The one that needed a
real judgement: `uk18lib.PETITIONER_RES_V1` v `PETITIONER_RES_V2`, the parser
generations. v1 is dismissed as an instrument the paper's own Stage-0 gate
ruled out before any result (fails on 14.3 per cent of in-window notices,
83.7 per cent of failures Scottish-route), the same rule that makes
E0-with-backfill and the 2016 anchor inadmissible. Sensitivity if it were
admitted: B1 measures the v1 level gap at up to 4.18 pp downward, uniform
across years, which would push every floor below by about that much.

## 3 Envelope of the abstract statistic (window HMRC share)

Values in per cent. The published bounds: floor 44.6, ceiling 55.9, preferred
point 50.6.

| extreme | value (%) | winning cell |
|---|---:|---|
| minimum interval lower bound (floor) | 41.8 | unweighted in-window pool, day-clustered bootstrap, band off |
| maximum interval upper bound (ceiling) | 55.9 | year-stratified design (E1), normal 95 per cent interval, band off |
| minimum point estimate | 47.7 | unweighted in-window pool, any uncertainty treatment, band off |
| maximum point estimate | 50.9 | template post-stratified (E2), attack-step renormalised convention, band off |

Full admissible grid at 4 decimals (reference, not extremes):

| estimator | uncertainty | point | lo95 | hi95 |
|---|---|---:|---:|---:|
| pool | normal | 0.4765 | 0.4198 | 0.5332 |
| pool | wilson | 0.4765 | 0.4205 | 0.5332 |
| pool | jeffreys_mc | 0.4765 | 0.4198 | 0.5336 |
| pool | day_cluster_boot | 0.4765 | 0.4175 | 0.5322 |
| E1_year | normal | 0.5025 | 0.4461 | 0.5590 |
| E1_year | wilson | 0.5025 | 0.4455 | 0.5578 |
| E1_year | jeffreys_mc | 0.5025 | 0.4476 | 0.5577 |
| E1_year | day_cluster_boot | 0.5025 | 0.4399 | 0.5574 |
| E2_template | normal | 0.5094 | 0.4842 | 0.5347 |
| E2_template | wilson | 0.5094 | 0.4844 | 0.5348 |
| E2_template | jeffreys_mc | 0.5094 | 0.4963 | 0.5343 |
| E2_template | day_cluster_boot | 0.5094 | 0.4941 | 0.5274 |

## 3a Inert-dimension adjudication: D_uncertainty on the point functional

Re-run 2026-08-13 against the guarded enumerator, which now refuses any grid
dimension that never moves the statistic. `D_uncertainty` was flagged. It is a
GENUINE DEGENERACY, and only on the point functional; it is acknowledged there
with `inert_ok` and nowhere else.

Established from the source and from the values, not from plausibility:

1. The level is consumed on every cell. It is the second half of the key the
   statistic looks the cell up by, and the entry it selects exists for all
   twelve admissible cells (a level the statistic did not read would have
   raised, as UK-22's dead `tier_A_only` comparison silently did not).
2. It moves both interval functionals. Four levels give four distinct lower
   bounds and four distinct upper bounds in every one of the three estimators:
   lower-bound spread 0.002920 (pool), 0.007659 (E1), 0.012095 (E2);
   upper-bound spread 0.001355, 0.001526, 0.007444. The `extremes` calls for
   lo95 and hi95 pass the guard untouched.
3. It cannot move the point. The paper's own `a1_dominance.run_attack` binds
   `p1, p2 = pt[est]` at line 141, above and outside the `for unc` loop at
   line 155, so one point per estimator is shared by all four treatments. A
   point estimate does not depend on the method used to put an interval around
   it. The invariance is definitional.

Distinct point values per estimator: 1 of 4 in each. That is the degeneracy,
and it is the reason the point-minimum row below reads "any uncertainty
treatment".

MANUSCRIPT: this one stays out of the manuscript. The degeneracies worth
printing are those where a statistic provably ignores a choice the field
argues about; this is instead the definitional fact that a point estimator has
no interval method in it. Recording it here, with its evidence, is the whole
of what it warrants.

BASE-CELL TIE: before any enumeration, the published base cell (E1
year-stratified, normal 95 per cent, band off, which is the abstract's least
favourable interval) was reproduced through the envelope's own statistic and
compared against the pipeline's own `uk18lib.strat_estimate` on the cells
`11_headline.py` builds. Maximum absolute difference 0.0 across point, lower
and upper bound: 0.5025045906, 0.4460583297, 0.5589508516 both ways, against
`results/headline.json`'s stored 0.5025 and [0.4461, 0.5590]. The check is
enforced in the script and aborts the run if it exceeds 5e-7.

## 4 Comparison against the published bounds, both directions

1. FLOOR: published 44.6 is NOT the true extreme. The admissible floor is
   41.8 (0.4175), 2.9 pp below, in the unfavourable direction; restricted to
   the two survey estimators it is 44.0 (0.4399, E1 day-clustered), still
   below. This confirms A-1's OVERTURNED verdict and the portfolio's dominant
   defect: the published floor came from a two-cell menu (E1-normal v
   E2-Jeffreys, Table 1), and even the one-at-a-time star through the
   preferred cell reaches only 42.0 (0.4198), itself below 44.6 - so the
   published floor was not the floor of any space, star or product.
2. CEILING: published 55.9 IS the true extreme. The maximum upper bound over
   all 12 admissible cells is 0.5590, exactly the E1-normal ceiling the
   abstract prints. Reported plainly, as the protocol requires: one end of
   the published interval is the true extreme (the third such case in the
   programme, after UK-M2 and UK-M3's maximum).
3. POINT: the published points (50.3, 50.6) do not bound the admissible point
   range, 47.7 (pool) to 50.9 (E2 under the attack-step convention). The two
   E2 conventions coexisting in the pipeline differ by 0.36 pp on the window
   point: 11_headline carries the unlabelled 0.71 per cent stratum at rate 0
   (0.5058, which is also its Manski lower bound), the attack step
   renormalises over labelled strata (0.5094). Section 4.1 discloses two
   pooling conventions; this is a third coexisting pair and should be stated
   with them at the rebuild.
4. The abstract's preferred lower bound, 49.6 (E2 Jeffreys), is the MAXIMUM
   lower bound over the space: the headline interval sits at the most
   favourable corner of the admissible grid on the floor side.

## 5 Secondary statistic: the dominance factor (Section 5.1's 1.36)

R = HMRC share / residual trade-landlord-individual share, same admissible
cells, same replicates (the paper prints 1.36 with no interval; the pre-RT13
display value 1.35 survives only as a corrected-from record).

| extreme | value | winning cell |
|---|---:|---|
| minimum R point | 1.20 | unweighted in-window pool |
| maximum R point | 1.42 | template post-stratified (E2), renormalised convention |
| minimum R 2.5th percentile | 0.93 | unweighted in-window pool, day-clustered bootstrap |

Point spread 0.22 across admissible estimators, above the register's 0.20
two-decimal-defensibility limit; survey-only restriction puts the 2.5th
percentile at 1.03. A bare two-decimal factor is not defensible on this
record; the rebuild must carry the envelope or drop the factor.

## 6 Volume-recovery statistic over its derived base space (A-2 machinery)

HMRC share of the recovery in annual advertised-petition volume to calendar
2025, over the 81 contiguous 3, 6 and 12-month bases the census month grid
admits (start at or after 2022-04, end at or before 2024-12), re-run today
from `a2_volume.run_attack`, identical to the certified v2 result.

| extreme | value (%) | winning cell |
|---|---:|---|
| minimum recovery share | 71.3 | three-month base 2023-05 to 2023-07 |
| maximum recovery share | 122.1 | three-month base 2022-09 to 2022-11 |

31 of 81 bases fall below the abstract's 83.1 floor; 40 below the 87.4 point.
"Every rebasing that answers the base-year objection raises that share" is
false; the defensible statement is the range with both winning bases, noting
that shares above 100 mean non-HMRC volume fell on that base.

## 7 Band-on sensitivity (excluded cells, reported not scored)

The 12 band-on cells would put the share floor at 0.3853 and the R 2.5th
percentile at 0.8127. They are excluded because both claim-true controls fail
on them (a true share of 0.620 returns a bound of 0.3812), not because they
are unfavourable; the exclusion is conservative in the paper's favour and the
rebuilt manuscript should keep RT5's worst-case band as a separately stated
sensitivity, never subtracted from a sampling interval.

## 8 Census denominator, checked the way UK-33's was checked

State re-verified today from `results/v2_results.json` and the parquets:

- Petition census (the layer the headline rests on): external recall against
  3,682 official compulsory liquidations registered 2025-07 to 2026-05 is
  0.9682 on the number-or-name channel. SURVIVES the UK-33 test (which fired
  there at 0.60). The numbered channel alone is 0.5883, so any
  number-conditioned analysis inherits that ceiling, as the paper already
  caveats.
- Orders census (2452): recall 0.8009, OVERTURNED, and the shortfall is a
  jurisdiction, not a tail. Re-verified against the parquets today: 0
  SC-prefixed company numbers among the 13,541 numbered rows (13,348
  distinct) of the combined 14,128-notice orders record, against 4,578 SC
  companies in the official record; the petition pull carries 706 SC numbers,
  so the hole is specific to the 2452 slice of
  `_shared-infrastructure/code/gazette_pull.py` output (both the paper's own
  pull, 5,417 numbered orders, and the inherited
  `gazette_events_sample.parquet`, 8,124). NI-prefixed rows: 67. Scotland is
  278,480 of 5,734,779 register companies. Consequence for published figures:
  the 373 numbered Scottish petitions in the conversion window convert at
  exactly zero in the Gazette-order-only arm by construction; on English and
  Welsh numbers alone that arm is 64.3 per cent, so most of the published
  60.6-to-66.7 gap attributed to the outcome universe is this hole.
- Denominator noun: 3.27 per cent of the 24,688 notices are repeat
  advertisements of the same company within 365 days (A-4), so "24,688
  petitions" overstates distinct petitions by about 3 per cent; no share
  moves by as much as 1 pp under de-duplication. The defect is in the noun.

MANUSCRIPT STATUS ON THE 2452 SCOPE: not stated. Section 5.6 still reads "The
Gazette orders record itself is complete: its year totals match the feed
totals exactly" (an identity against the same feed, not a completeness test),
and Section 5.5 discloses only the mirror-image Northern Ireland hole in the
official arm (61 petitions); the Scottish hole in the Gazette arm (373
petitions, six times larger) is nowhere in the manuscript. The rebuild must
state it plainly wherever the orders record, the conversion range or the
reconciliation is used, and the defect note must reach the other papers
reading the 2452 slice.

## 9 Withdrawal sweep (run after attacks/WITHDRAWN.txt was written)

16 patterns; 48 audit-trail hits (pass by rule), 29 marker-exempt, 28 live
survivors across MANUSCRIPT.md, RESULTS.md, STAGE0.md,
response-to-reviewers.md, DATA-MANIFEST.md, results/attack.json,
results/redteam_fixes.json and two stale pipeline logs. Expected at this
stage: the five v2-overturned claims are still live in the manuscript because
the rebuild has not run. Two wording notes for the rebuild: (a) several
round-1 correction records say "corrected", which is not a marker word the
gate recognises, so those lines will keep failing the sweep until reworded or
marker-tagged ("superseded", "replaced"); (b) the abstract is a single
source line containing the word "withdrawn" once, which currently
marker-exempts every overturned claim inside it - the sweep cannot see into
that line, so the abstract must be checked by eye at the rebuild.

## 10 What this envelope does not cover

L1-L6 of the tool apply; the space is a lower bound. Dimensions living in
un-added pipeline files: the rise-family base choice (enveloped separately by
A-2, section 6 above), the conversion-arm cuts (RT1's four cuts, spread -9.5
to +2.8 pp, non-identified), and the lender-share rule family (A-5: derived
rules reach 6.9 to 7.8 per cent, overturning the abstract's 6.1 ceiling; the
quarter-of-HMRC claim survives at 0.243 against the 0.446 floor, and must be
restated against 41.8 if the rebuilt abstract keeps it, where it still holds:
9.3 / 41.8 = 0.222, and 10.83 / 41.8 = 0.259 on the union-rule upper bound,
which crosses a quarter and needs restating or scoping to the SIC rule).
