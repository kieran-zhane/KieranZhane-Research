# UK-18 protocol v2 run record, ANALYST

Run 2026-08-06. Register: `attacks/ATTACK-REGISTER-V2.md`, six attacks A-1 to A-6.
Code: `code/v2/`, shared venv, SEED=0, Python only, no network, no pip install.
Machine-readable output: `results/v2_results.json` (23 KB). Bootstrap and matcher
intermediates written to the session scratchpad, not to `results/`.

Every attack ran both registered positive controls before touching real data. Where a
control failed, the affected limb is reported INADMISSIBLE and its claim UNTESTED, and
no result from it is scored. No control was adjusted.

---

## 0. Manuscript against the results object, before any attack

Register section 2 item 3 alleged literal duplication: manuscript Table 2's 2023
Jeffreys interval and `RESULTS.md` Table 2's 2023 day-clustered interval each reproduce
the pooled window interval character for character. All five year intervals were
recomputed under both treatments at four decimal places
(`code/v2/a0_manuscript_check.py`).

| | Jeffreys 95% | day-clustered 95% |
|---|---|---|
| pooled window | 0.4963 to 0.5343 | 0.4942 to 0.5255 |
| 2022 | 0.2673 to 0.3066 | 0.2611 to 0.2885 |
| 2023 | 0.4963 to 0.5340 | 0.4941 to 0.5246 |
| 2024 | 0.4897 to 0.5289 | 0.4878 to 0.5194 |
| 2025 | 0.5687 to 0.6090 | 0.5678 to 0.6042 |
| 2026 | 0.5720 to 0.6076 | 0.5718 to 0.6020 |

**Not a defect.** Zero exact reproductions. The 2023 cells differ from the pooled cells
in the fourth decimal (0.5340 against 0.5343; 0.5246 against 0.5255) and collide only
after rounding to one decimal place for display. The allegation is cleared. The paper
should print three decimals in Table 2 so the collision does not recur in review.

Register discrepancies 1 and 2 (abstract ceiling against body floor on the lender share;
the 1.36 factor carrying no interval) are attacks A-5 and A-1 and are answered below.

---

## 1. A-1, the dominance factor and the least-favourable interval

**Controls.** Grid built as registered: three estimators (unweighted in-window pool,
E1 year-stratified, E2 template post-stratified) by four uncertainty treatments (normal,
Wilson, Jeffreys Monte Carlo at 20,000 draws, paired day-cluster bootstrap at 10,000
replicates resampling distinct `published_date` inside each year) by the rate-homogeneity
band off and on. 24 cells.

| control | required | returned | |
|---|---|---|---|
| synthetic R = 1.00, HMRC in same-day blocks | dominance OVERTURNED | OVERTURNED, min R 2.5th pct 0.8441 | PASS |
| synthetic true share 0.400 | share OVERTURNED | OVERTURNED, min lower bound 0.2851 | PASS |
| synthetic R = 3.50 | dominance SURVIVES | SURVIVES, min R 2.5th pct 2.0979 | PASS |
| synthetic true share 0.620, no batching | share SURVIVES | SURVIVES, min lower bound 0.5095 | PASS |

All four pass **on the twelve band-off cells**. The twelve band-on cells fail both
claim-true controls: on the R = 3.50 world they return a 2.5th percentile of 1.0327, and
on the true-share-0.620 world a lower bound of 0.3812. The band as registered (the pooled
Wilson box over all nine template strata) adds the same sampling uncertainty the interval
already carries, so a band-on cell cannot return SURVIVES on a world where the claim is
true. The band-on sub-grid is therefore excluded and scores nothing. Verdicts below rest
on the twelve control-passing cells only, which is the conservative direction.

**Result on the real panel.**

- Minimum admissible lower bound on the window HMRC share: **0.4175**, in the unweighted
  in-window pool under the day-cluster bootstrap. Below the abstract's 0.446.
- Dropping the pool and keeping only the two survey estimators: **0.4399**, still below
  0.446.
- Minimum 2.5th percentile of R = HMRC / residual: **0.9333**, same cell. At or below 1.00.
- Restricted to the two survey estimators: 1.0332, inside the registered WEAKENED band.
- R point estimate by estimator: pool 1.2034, E1 1.3560, E2 1.4229. Spread **0.2195**,
  above the registered 0.20 point-defensibility limit.

**Least-favourable interval: OVERTURNED.** 44.6 is not the floor; the admissible floor is
41.8, and 44.0 even after the pool is removed.

**Dominance factor: OVERTURNED.** A ratio quoted as 1.36 with no interval has an
admissible 2.5th percentile of 0.93, and 1.03 on the narrowest defensible restriction.
The quantity is also not stable to two decimals across the estimators the paper itself
runs.

---

## 2. A-2, the volume decomposition on its own base family

**Controls.** Base space derived programmatically from the 55-month census grid: all
contiguous windows of 3, 6 and 12 months starting on or after 2022-04 and ending on or
before 2024-12. 81 bases, every one with a positive volume rise.

| control | required | returned | |
|---|---|---|---|
| non-HMRC volume growing 3 times as fast | OVERTURNED | 0.2500 exactly | PASS |
| non-HMRC monthly volume exactly flat | SURVIVES | 1.0000 exactly | PASS |

**Result. OVERTURNED.** Minimum recovery share over the derived space is **0.7130**, on
the 2023-05 to 2023-07 base. Distribution over the 81 bases: minimum 0.713, lower quartile
0.787, median 0.877, upper quartile 0.963, maximum 1.221. **31 of 81 bases fall below the
0.831 lower bound the abstract quotes** and 40 of 81 below the 0.874 point. The winning
base is not one the paper names.

The abstract's "every rebasing that answers the base-year objection raises that share" is
false on the paper's own quarter, half-year and year granularities. The defensible
statement is a range, not a floor.

---

## 3. A-3, census recall against the external frame

Query frame: 3,682 official compulsory liquidations registered 2025-07 to 2026-05.
Company numbers resolved to registered names through `companies_basic.parquet`
(name coverage 0.9823).

| control | required | returned | |
|---|---|---|---|
| seeded 25 per cent deletion from both censuses | both limbs OVERTURNED | order 0.6029, petition 0.7447 | PASS |
| 2,000 census-drawn petitions through the same pipeline | petition recall at least 0.99 | 1.0000 | PASS |
| 2,000 orders-census-drawn numbers, same pipeline | order recall at least 0.99 | 1.0000 | PASS |
| ChD-only 25 per cent deletion (added, template limb) | template gap OVERTURNED | 16.91 pp | PASS |

**Orders census: OVERTURNED.** Order recall **0.8009**, against a 0.95 threshold. This is
not an end-of-window artefact: monthly recall runs 0.7441 to 0.8852 with no trend across
the eleven months. The claim that "the combined winding-up order record for 2022-2026 is
a complete census (14,128), not a sample" is false. One official compulsory liquidation in
five has no matching Gazette 2452 record.

Supplementary, outside the register: order recall on four equivalent eleven-month windows
is 0.8457 (2022-07 to 2023-05), 0.8466, 0.8374 and 0.8009. The shortfall is not confined
to the inherited `gazette_events_sample.parquet` portion that supplies the 2022 to 2024
orders; it is a property of the whole record. The inherited panel is not uniquely at
fault, and the year-total match against the same feed never could have detected this.

**Petition census: SURVIVES.** Petition recall on the number-or-name channel **0.9682**,
above the 0.95 threshold. The numbered channel alone returns 0.5883, so the name channel
is carrying it, which is the correct reading of the 64.5 per cent snippet-number ceiling.
The petition census, which is what the headline share rests on, holds.

**Template-gap limb: INADMISSIBLE, claim untested.** The claim-true census-drawn control
returns a 63.96 pp gap where it must return approximately zero, and on the real frame the
estimator returns a recall of 1.076 for the non-ChD remainder, which is out of range. The
statistic is not identified: it cannot separate a template-correlated miss rate from a
template-correlated conversion rate. No number from this limb is reported as a result.

---

## 4. A-4, repeat advertisement in the denominator

| control | required | returned | |
|---|---|---|---|
| 15 per cent duplicate ChD notices at a 45-day lag | OVERTURNED | share move 2.722 pp | PASS |
| every company appearing exactly once | SURVIVES | repeat share 0.0 at every W | PASS |

**Result. WEAKENED**, exactly on the registered boundary.

| W (days) | repeat share of notices | E2 window share move | rise move | recovery share move |
|---|---|---|---|---|
| 30 | 0.0112 | +0.216 pp | -0.025 pp | -0.346 pp |
| 60 | 0.0163 | +0.397 pp | +0.049 pp | -0.221 pp |
| 90 | 0.0183 | +0.443 pp | +0.137 pp | +0.077 pp |
| 180 | 0.0245 | +0.578 pp | +0.107 pp | +0.143 pp |
| 365 | **0.0327** | +0.635 pp | +0.092 pp | +0.605 pp |

The repeat share at 365 days is 3.27 per cent, at or above the registered 2.0 per cent
trigger, so "24,688 petitions" is a count of notices that overstates distinct petitions by
about three per cent, and the year denominators inherit that. No reported quantity moves
by as much as 1.0 point, so the composition estimate itself is robust: the defect is in
the noun, not in the share.

---

## 5. A-5, the lender ceiling in the abstract

Candidate space derived programmatically, replacing the 118-name hand sweep. Rule 1:
normalised-name match to a register entry with SIC in divisions 64, 65 or 66. Rule 2: a
token set derived from the register with no hand input, tokens kept when the Wilson lower
bound on P(token given lender) exceeds P(token over the whole register), then thresholded
by the Otsu maximiser of between-class variance on log lift. Rule 3: their union. All
three unioned with the paper's own `bank_or_lender` cell, which is what "recoding the
finance companies the classifier audit found missed" means.

| control | required | returned | |
|---|---|---|---|
| 20 seeded residual notices recoded to SIC 64191 names | OVERTURNED | max point 0.1347 | PASS |
| every non-HMRC petitioner replaced by a SIC 47 name | SURVIVES, point at most 0.045 | 0.0000 | PASS |

**Result. OVERTURNED on the ceiling.**

| rule | k of 298 | point | normal 95% | upper / 44.6 |
|---|---|---|---|---|
| SIC 64, 65, 66 | 22 | **0.0689** | 0.0354 to 0.1024 | 0.230 |
| derived token set | 18 | 0.0562 | 0.0245 to 0.0879 | 0.197 |
| union | 24 | **0.0742** | 0.0402 to 0.1083 | 0.243 |

Two of the three rules put the point above the abstract's 6.1 per cent ceiling, and every
rule puts the upper bound above the abstract's 9.3. The SIC rule is the load-bearing one
and it is clean: 19 petitioner strings match a register entry in divisions 64, 65 or 66,
of which 11 are already in the paper's bank cell and 8 sit in the residual bucket, and
inspection of the matched SIC codes shows 64191 banks, 64910 leasing, 64921 credit
granting, 64992 factoring and 65120 insurance. One match was dropped as a normaliser
collision (the string "Company" normalises to the empty key).

The body of the paper is right and the abstract is wrong: 6.1 per cent is a floor, not a
ceiling. **The quarter claim survives**: the largest derived upper bound over the
abstract's own 44.6 floor is 0.243, inside 0.25.

---

## 6. A-6, advertised against presented

`presented_date_raw` parsed on the in-window labelled sample. **Deviation:** the register
states the field is populated on all 360 rows and that 298 in-window notices carry it. On
disk 219 of the 300 in-window rows carry a raw string; all 219 parse. The attack ran on
219.

| control | required | returned | |
|---|---|---|---|
| synthetic 60-day HMRC lag, direction limb | OVERTURNED | +60.95 days | PASS |
| synthetic 60-day HMRC lag, year limb | OVERTURNED | +13.91 pp on 2022 | PASS |
| constant 21-day lag, direction limb | SURVIVES | +0.00 days exactly | PASS |
| constant 21-day lag, year limb | SURVIVES | **+4.79 pp on 2022** | **FAIL** |

**Direction limb: SURVIVES.** Mean lag 37.45 days for HMRC against 36.50 days for the
rest, difference **+0.95 days**, day-clustered 95 per cent interval -3.78 to +5.33 days,
well inside the registered 14-day condition. The abstract's asserted direction, that the
HMRC share of petitions presented is at most the share advertised, is not undermined by a
differential advertisement lag: there is no differential lag. RT12 asserted a direction
and computed nothing; this computes it and the assertion holds.

**Year-profile limb: INADMISSIBLE, claim untested.** The claim-true control moves the 2022
share by 4.79 points on a world with a constant lag and no creditor differential, because
a constant lag reassigns the boundary months of a trending series. The limb cannot return
"no movement" when there is none, so its real-panel numbers (2022 +7.91 pp, 2025 -4.08 pp)
are recorded in `results/v2_results.json` and are not scored.

---

## 7. Tally

| registered claim | verdict | source |
|---|---|---|
| S5.1: HMRC largest petitioner by a factor of 1.36, no interval | OVERTURNED | A-1 |
| Abstract: 44.6 to 55.9 is the least favourable admissible interval | OVERTURNED | A-1 |
| Abstract: 87.4 per cent of the volume recovery, every rebasing raises it | OVERTURNED | A-2 |
| Manifest and 5.6: 14,128 orders are a complete census | OVERTURNED | A-3 |
| Abstract and 1: 24,688 notices are a complete census of advertised petitions | SURVIVES on recall (0.9682) | A-3 |
| 24,688 notices counted as 24,688 petitions | WEAKENED (3.27 per cent repeats) | A-4 |
| Abstract: lender share at most 6.1 per cent | OVERTURNED | A-5 |
| Abstract: lender share under a quarter of HMRC at the least favourable bounds | SURVIVES | A-5 |
| Abstract and 6.4: HMRC share presented at most the share advertised | SURVIVES | A-6 |
| Year and month profile under a presentation-dated estimand | UNTESTED | A-6 year limb |
| Template-correlated recall bias in the composition estimate | UNTESTED | A-3 template limb |

Nine admissible limbs: five OVERTURNED, three SURVIVES, one WEAKENED. Three limbs
inadmissible on their own controls (A-1 band-on sub-grid, A-3 template gap, A-6 year
profile).

Blast radius for the rebuild, from a repository-wide literal sweep of this workspace
excluding `code/v2`: "1.36" 23 occurrences in 7 files, "87.4" 25 in 10, "83.1" 32 in 7,
"44.6" 31 in 9, "6.1 per cent" 12 in 4, "14,128" 11 in 8, "complete census" 5 in 5.

## 8. Deviations from the register

1. A-1 (b) names E2 as "HMRC only". R is undefined without a residual share, so the
   residual indicator was post-stratified on `template` by the identical function. The
   HMRC share limb is unaffected.
2. A-1 (c) band-on cells excluded from scoring after failing both claim-true controls.
   Their numbers are reported in `results/v2_results.json` and carry no verdict.
3. A-1 Wilson on a stratified estimator has no standard definition; the design-effective
   sample size was used, and the ratio lower bound comes from the delta method on log R
   with the multinomial covariance, as the register's own sighting note anticipates.
4. A-3 template limb: template is observed only for matched cases, so the recall gap was
   identified from the matched template mix against the census mix. That estimator failed
   its claim-true control and is reported inadmissible rather than repaired.
5. A-3 claim-true control extended to a second, orders-drawn query set so the order limb
   also has a claim-true world; the register specified only a petition-drawn set.
6. A-3 an extra ChD-only deletion control was added for the template limb. Added, not
   substituted.
7. A-5 the token support floor is derived by a Wilson test against the whole-register rate
   rather than left unspecified; the first implementation, a median document-frequency
   floor, admitted 58,063 singleton tokens and is recorded as rejected. The SIC rule,
   which carries the verdict, uses no threshold at all.
8. A-5 normalised keys shorter than three characters are excluded as normaliser
   collisions.
9. A-6 ran on the 219 rows that carry `presented_date_raw`, not the 298 the register
   states.
