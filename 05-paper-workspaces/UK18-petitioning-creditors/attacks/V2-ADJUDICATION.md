# UK-18 adjudication, adversarial protocol v2

Adjudicated 2026-08-07. The ADJUDICATOR wrote neither `ATTACK-REGISTER-V2.md` nor `V2-RUN.md`
and did not run the analysis. Sources read from disk: the register, `attacks/V2-RUN.md`,
`results/v2_results.json`, `manuscript/MANUSCRIPT.md`, `RESULTS.md`, and the four processed
parquets. Every load-bearing figure below was rebuilt independently in the shared venv at
SEED=0.

Target on file: Journal of Financial Stability.

---

## 1. Control audit: did both controls behave as registered?

Protocol v2 admits an attack only if the claim-false world returns OVERTURNED and the
claim-true world returns SURVIVES. Checked for every limb.

| attack limb | claim-false | claim-true | admissible |
|---|---|---|---|
| A-1 share and dominance, 12 band-off cells | OVERTURNED (0.2851; R 0.8441) | SURVIVES (0.5095; R 2.0979) | yes |
| A-1, 12 band-on cells | OVERTURNED | **FAILS** (R 1.0327; bound 0.3812) | no, scores nothing |
| A-2 volume base family | OVERTURNED (0.2500) | SURVIVES (1.0000) | yes |
| A-3 order and petition recall | OVERTURNED (0.6029, 0.7447) | SURVIVES (1.0000, 1.0000) | yes |
| A-3 template gap | OVERTURNED (16.91 pp) | **FAILS** (63.96 pp where zero required) | no, claim UNTESTED |
| A-4 repeat advertisement | OVERTURNED (2.722 pp) | SURVIVES (0.0 at every W) | yes |
| A-5 lender rule (SIC limb carries it) | OVERTURNED (0.1294) | SURVIVES (0.0000) | yes |
| A-6 lag direction | OVERTURNED (+60.95 days) | SURVIVES (+0.00 days) | yes |
| A-6 year profile | OVERTURNED (+13.91 pp) | **FAILS** (+4.79 pp where zero required) | no, claim UNTESTED |

Three limbs are inadmissible and the ANALYST reported all three as inadmissible rather than
banking their favourable numbers. Two points for the record. First, excluding the band-on
sub-grid is conservative in the paper's favour: those cells return a lower floor (0.3853) and
a lower ratio (0.8127) than the cells that scored. Second, the A-6 claim-true control passes
by algebraic identity, since a constant lag forces a difference of exactly zero; it warrants
the arithmetic but not the power of the test.

## 2. Verdicts against the registered conditions

Mechanical: a computed number against a threshold fixed before it was computed.

| registered claim | condition | computed | verdict |
|---|---|---|---|
| Abstract: least favourable admissible interval 44.6 to 55.9 | OVERTURNED below 44.6 | **41.75** (pool, day-clustered); 43.99 on E1 and E2 only | OVERTURNED |
| S5.1: HMRC largest by a factor of 1.36 | OVERTURNED if R 2.5th pct at or below 1.00 | **0.9333**; 1.0332 survey-only; point spread 0.2195 above the 0.20 limit | OVERTURNED |
| Abstract: 87.4 per cent of the volume recovery, every rebasing raises it | OVERTURNED if any derived base below 83.1 | **71.1**, on the 2023-05 to 2023-07 base; 31 of 81 bases below 83.1 | OVERTURNED |
| Manifest and 5.6: 14,128 orders a complete census | OVERTURNED below 0.95 recall | **0.8009** | OVERTURNED |
| Abstract and 1: 24,688 a census of advertised petitions | OVERTURNED below 0.90 recall | **0.9688** | SURVIVES |
| 24,688 notices counted as 24,688 petitions | WEAKENED at 2.0 per cent repeats with share move under 1.0 pp | repeats **3.27 per cent**, max share move 0.66 pp | WEAKENED |
| Abstract: lender share at most 6.1 per cent | OVERTURNED if any derived rule exceeds 6.1 | SIC rule **6.93**, union 7.81 | OVERTURNED |
| Abstract: lender share under a quarter of HMRC | OVERTURNED if upper over 44.6 exceeds 0.25 | 0.220 to 0.243 | SURVIVES |
| Abstract and 6.4: presented share at most advertised | OVERTURNED if lag differs by over 14 days | **+0.95 days** (-3.78 to +5.33) | SURVIVES |
| Presentation-dated year and month profile | limb inadmissible | not scored | UNTESTED |
| Template-correlated recall bias in the composition | limb inadmissible | not scored | UNTESTED |

Eleven limbs: three certified, one weakened, two untested, five overturned.

## 3. Independent recomputation

Rebuilt from `census_petitions.parquet`, `labelled_sample.parquet`, `orders_census.parquet`,
`official_compulsory.parquet` and a streamed read of `companies_basic.parquet`. Reproduced to
the printed precision: E1 0.5025 with normal interval 0.446 to 0.559; E2 by year 27.2, 50.5,
49.8, 58.2, 58.3; the rise 31.01 pp; implied volumes 907, 2,443, 2,830, 4,005, 2,304; the
volume recovery 87.4 per cent on calendar 2022; the day-clustered bootstrap floors 0.4175 and
0.4399 and the ratio percentiles 0.9333 and 1.0332, to four decimals; reconciliation r 0.712
and 0.921, level ratio 0.920, 97.2 per cent overlap on 13,348 numbers; conversion 60.6, 66.7
and 62.5 per cent; A-2 minimum 71.1 with 31 of 81 bases below 83.1; A-4 repeats 3.27 per
cent; A-3 recalls 0.8009 and 0.9688; the lag difference +0.95 days.

The arithmetic of this paper is sound. What fails is the quantifiers laid over it: least
favourable, every rebasing, at most, complete.

### 3.1 The error the run did not report: the order census excludes Scotland

The A-3 verdict is right and its diagnosis is understated. The 20 per cent order shortfall is
not diffuse attrition. Recall by company-number prefix on the 3,682-company query frame:

- England and Wales, 3,188 companies: recall **0.9188**
- Scotland, 467 companies: recall **0.0000**

There are zero SC-prefixed numbers among the 13,348 distinct numbers in
`orders_census.parquet`, against 4,578 in the official record. The absence is present in both
sources: the paper's own 2452 pull carries 5,417 numbered orders and no SC number, and the
inherited `gazette_events_sample.parquet` carries 8,124 and no SC number. The 2450 petition
pull, by contrast, carries 706 SC numbers. The order record is missing a jurisdiction, not a
tail, and the year-total match against the same feed could never have shown it.

This propagates into a figure the abstract carries. The 60.6 per cent Gazette-order conversion
arm runs over 7,137 numbered petitions of which 373 are Scottish, and every one of those
converts at exactly zero by construction. On English and Welsh numbers alone the arm is
**64.3 per cent**, and the Scottish rows convert at 87.7 per cent once the official record is
allowed in. Most of the 6.1-point gap the paper attributes to the outcome universe is this
hole. Section 5.5 already discloses the mirror-image Northern Ireland hole in the official
arm, on 58 petitions; the Scottish hole is six times larger and undisclosed.

### 3.2 Manuscript arithmetic, checked independently of any attack

1. **The abstract contradicts its own Table 3.** "Every rebasing that answers the base-year
   objection raises that share" fails on the manuscript's own printed numbers: calendar 2023
   gives (4,005 - 2,443) / (6,881 - 4,834) = 76.3 per cent, below the 83.1 the abstract
   quotes. The paper uses the 2023 plateau as a base elsewhere, in the rise family. No attack
   was needed to find this. `RESULTS.md` RT4, a round-1 red-team correction, asserts the same
   false least-favourability over a two-member menu.
2. **Ceiling against floor.** The abstract says "at most 6.1 per cent"; Section 5.4 says "a
   lower bound twice over" and Limitation 8 repeats it. The derived rule confirms the body:
   6.93 per cent on register SIC divisions 64, 65 and 66, still 6.89 after three plainly
   non-financial secondary-SIC matches are struck by hand.
3. **The audit breakdown does not sum.** Section 5.4 reports "six petitions ... (an insurance
   premium finance lender on five notices, an equipment lessor and a bridging lender)", which
   is seven. On disk the premium finance lender appears on four notices, so the total of six
   is right and the parenthetical is wrong.
4. **The pooling-convention bound is stated too tightly.** Section 4.1 puts the gap between
   the two conventions at "at most 0.3 percentage points in any year". On recomputation the
   2022 Q4 cell differs by 0.6 pp and the H2 2022 base by 0.4 pp, and that base carries the
   +22.7 rise figure.
5. **Cleared.** The register alleged literal duplication of the pooled interval into the 2023
   row. Recomputed under both treatments: zero exact reproductions. The collision is a
   one-decimal display artefact. Print three decimals.
6. **Register defect.** The register asserts `presented_date_raw` is populated on all 360 rows
   with 298 in window. On disk it is 264 of 360 and 219 of 300. The ANALYST disclosed the
   deviation and ran on 219.

## 4. Withdrawal sweep

The withdrawn +17.1 point cut appears 29 times in 10 files. Every appearance in
`MANUSCRIPT.md`, `RESULTS.md` and `response-to-reviewers.md` is an explicit record of the
withdrawal; none is a live claim. The withdrawal held.

## 5. Did the red team do real work here?

Yes, unlike batch A, and the register says so. RT3's withdrawal of the +17.1 cut is genuine
self-inflicted damage, RT12 rescoped the estimand, RT2 corrected the MDE multiplier. But two
of the round-1 outputs are themselves defective: RT4 installed the false "calendar 2022 is
the least favourable base" that A-2 overturns, and RT7's hand sweep of 118 names produced the
6.1 per cent the abstract then inverted into a ceiling. A red team can add claims that fail.

## 6. Verdict

**Not submission ready.** Five of eleven registered limbs overturned, one weakened, two
untested. Four abstract sentences are false as written and one more, the quarter claim,
survives only against a floor this run has just replaced.

The paper underneath is better than that summary sounds. Its central measurement, that HMRC is
the petitioning creditor on about half of advertised UK winding-up petitions, reproduces
exactly, and the petition census on which it rests passes an external recall test at 0.9688,
which is the check that overturned UK-33 at 0.60. The failures are of superlatives and of the
order-side record, not of the headline.

**Honest ladder.** Not Journal of Financial Stability. Lead with the measurement finding, as
UK-37 did: Journal of Official Statistics, or International Insolvency Review for the applied
read, with Journal of Credit Risk as a floor. If the 27.4-hour full-text fetch that Section
6.5 already names as required pre-submission work is run, the survey estimator becomes a
tabulation, the mixed-strata uncertainty and the homogeneity assumption both disappear, and
Journal of Banking and Finance becomes arguable again. That is the single highest-return
repair in this workspace and the paper already knows it.
