# UK-M4 red-team verification (2026-07-22) — the headline does NOT survive

Three referees (O4.8) reviewed the G4 draft: one REJECT, two MAJOR REVISION. An
independent QA audit checked 303 numbers and returned MATERIAL_ERRORS. Rather than
accept or dismiss the reports, the five most damaging claims were re-tested directly
against the v3 panel and the committed JSONs by `code/06_verify_referee_claims.py`.
ALL FIVE ARE CONFIRMED. The paper cannot be submitted as framed.

## 1. CONFIRMED — the trigger fields are not populated for most of the window
FORB_MOD loan-months by trigger and calendar year (from the released panel):

| trigger | first year populated | 1999-2013 | 2020 |
|---|---|---:|---:|
| modification_flag | 2000 | present throughout | 285 |
| borrower_assistance | **2014** | **0** | 72,562 |
| payment_deferral | **2016** | **0** | 3,207 |

The borrower-assistance code records exactly zero loan-months from 1999 through 2013
and the deferral flag zero through 2015. The "composition inversion" of Finding 2
(100% modification in the calm era to 96% assistance in COVID) is therefore
substantially a change in what Freddie Mac RECORDS, not in what borrowers or servicers
DO. The same defect undermines Finding 3: the D90->FORB_MOD "structural zero" in the
calm era is partly a field that did not exist. No economic interpretation of either
finding is defensible across the 2014 boundary.

## 2. CONFIRMED — the calibration era has degenerate support for the headline state
Duration-in-state for FORB_MOD: calm era n=368 person-months, **max duration 1, and
100% of spells last exactly one month**. COVID: n=123,904, mean 5.89, max 25, p95 15.
The calm-fitted model never observed a multi-month forbearance spell. Evaluating it on
spells of 5 to 25 months is extrapolation beyond covariate support, not calibration
drift. The headline ICI of 0.80 measures the former, and the paper attributed it to the
latter.

## 3. CONFIRMED — only 280 training person-months underpin the headline transition
Calm-era rows with from_state==3 available to training: **280**. A headline claim rests
on a cell of that size.

## 4. CONFIRMED — the models have no discriminative power where the paper's story lives
GBM AUC by transition: 2->3 = **0.500** in every regime; 2->5 = 0.491-0.498; 2->0 =
0.509-0.524; 3->0 = 0.448-0.530 out of regime. Only CURRENT->D30 discriminates (0.762
to 0.822). On the loss-relevant transitions these models carry no risk ranking at all,
so "calibration" there is the drift of an essentially constant score. The AUCs were
computed and stored in the results JSON and never reported in the manuscript.

## 5. CONFIRMED — conditional calibration already fails in-distribution, and
##    foreclosure calibration IMPROVES out of regime
GBM ICI in the held-out calm control vs deltas by regime:
- 2->5 foreclosure: calm 0.0508, deltas **-0.0122 (gfc), -0.0105 (post_gfc), -0.0269
  (covid), -0.0234 (rate_shock)**. Calibration is BETTER out of regime.
- 2->0 cure: calm 0.0991, deltas +0.008 to +0.031 (modest).
- 0->1: calm 0.0043, deltas +0.0006 to +0.0015 (negligible).
The narrative "regime change breaks transition-specific calibration" is not supported:
most rare transitions are already miscalibrated in-distribution, and the flagship
foreclosure transition improves. The paper never used its own control as a benchmark.

## 6. CONFIRMED — "all three families reproduce this pattern" is false
Sign of (mean_pred - freq) on 2->5: mnl_hazard is POSITIVE in all six regimes (never
under-predicts, so no sign flip); mlp_hazard is negative only in the calm control; only
the GBM shows the described under-then-over pattern. The claim in Section 5.5, and the
identification argument in Section 4.2 that rests on it, are both unsupported.

## Also material, from the QA audit (303 numbers checked)
- "a fifth of movements out of serious delinquency" uses the wrong denominator: 0.2036
  is a monthly hazard over all at-risk D90 months; the share of actual exits is 64.6%.
- "within 2 per cent" is 2.43% (factor 0.9757), and holds for one family only
  (MNL 1.123, MLP 0.696).
- "loss fields populated on 87 to 97 per cent": the rate-shock vintage is 65.3%.
- "all six states countable in every regime": STAGE0's own threshold is 1,000 loans and
  credit events are 184 and 222 in two vintages, flagged MARGINAL by STAGE0 itself.
- The ICI reservoir (RES_CAP 1.5M, filled in row-group order) is a biased oldest-vintage
  sample for the high-volume transitions, while frequency and mean prediction in the
  same cell use all rows.
- The three trigger sources overlap, so Table 3's "total" column does not sum.

## Consequence
The organising claim of the G4 draft (pooled calibration passes while transition-
specific calibration fails under regime change) is not supportable on this data with
this design. What IS supported, and is a genuine contribution, is the set of reasons
why: an instrument change at 2014/2016, degenerate calibration-era support, absent
discrimination on loss-relevant transitions, and in-distribution failure that regime
change does not worsen. That is a measurement and negative-results paper, not the paper
currently drafted. Decision recorded in the workspace; manuscript NOT submitted.
