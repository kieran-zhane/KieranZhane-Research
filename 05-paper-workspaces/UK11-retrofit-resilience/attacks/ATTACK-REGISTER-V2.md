# UK-11 attack register, protocol v2

Written 2026-08-06 by the ADVERSARY under `00-strategy/ADVERSARIAL-PROTOCOL-V2.md`, section 2.
Append only. Amendments are appended with reasons and never overwrite.

**Blindness declaration.** Read: `README.md`, `RESULTS.md`, `BLOCKERS.md`, `audit/AUDIT.md`,
`data/raw/MANIFEST.md`, `manuscript/MANUSCRIPT.md`, `manuscript/red-team/round2-referee-2-econometrician.md`,
the column headers of `data/processed/analysis_panel.csv` and `la_static.csv`, and a grep restricted to
`^import`, `^from` and `sys.path` lines across `code/*.py`.
Not read: `code/03_analysis.py`, `code/05_redteam.py`, `code/06_round2.py`, `code/04_figures.py` bodies,
and none of `data/processed/*.json`. The import grep is declared as a partial-code read; it returned
module names only and no analysis logic.

Target journal: Ecological Economics. Status on arrival: recorded SUBMISSION READY, Rev 4, manuscript and
journal-formatted docx complete, one QA audit and two three-referee red-team rounds passed.

---

## Part 1. Audit of the attacks this paper already passed

The pre-specified attacks are Sections H, I, J, K, L, M, P, Q, R, S, T and U of `RESULTS.md`, plus the
B3 lead placebo. Judged on one question only: could this attack have returned a result contradicting the
claim it is said to test?

### A-prior-1. Section S, band exclusion. NOT CAPABLE. Signature: algebraic identity.

Claim tested: the null's interval excludes the entire 0.87 to 3.88 pp reclassification band, evidenced by
`0 of 999` pairs-cluster bootstrap draws at or below the floor of minus 0.87.

The headline estimate is `b = +0.0755`, `se = 0.1913`. The floor lies `(0.0755 + 0.87) / 0.1913 = 4.94`
standard errors below the estimate. The expected number of draws below a 4.94 sigma point in `B = 999`
is about `4e-4`. "0 of 999" is not an independent test of the exclusion; it is the analytic interval
restated. The same holds for the full battery (`+0.1753`, `se 0.1732`, floor `6.04` sigma away).

The bootstrap does perform one genuine function, which should be kept and relabelled: it confirms the
hand-rolled cluster covariance, analytic `se 0.1732` against bootstrap `0.1750`. It performs no function
as an exclusion test.

### A-prior-2. Section J, the band grid. NOT CAPABLE. Signature: hand-written candidate list.

`s` in {0.3, 0.4, 0.5, 0.742} and `f` in {0.5, 0.7, 0.9}. Only `s = 0.742` is computed; the other three
`s` values and all three `f` values are chosen. `BLOCKERS.md` item 8 records that `f` "is not published
at any geography". The floor of 0.87, against which the entire Section S result and the abstract sentence
are stated, is the product of two chosen numbers, `5.807 x 0.3 x 0.5`. The grid has no point between
`s = 0.5` and `s = 0.742` and no point below `f = 0.5`, that is, no candidate on the side that would
lower the floor and break the exclusion. Section S states the floor "is a grid choice, not a computed
bound" and then leads with the result anyway.

### A-prior-3. Section R, adversarial Monte Carlo. GENUINE IN FORM, TRUNCATED IN CONTENT. Signature: a factorial truncating the dimension that would lower the number.

This is the only attack in the set that builds worlds where the claim is false and asks whether the
machinery detects them, and it deserves credit for that. Two defects.

First, the DGP list is three hand-written processes, not a derived space. The heterogeneity dimension is
`beta_i` proportional to baseline fuel poverty, described as "the worst case for collinearity" without
derivation. The paper's own Section H says `IMD 2019 x year` "alone is sufficient to kill it"
(`+0.106, p = 0.744`), so the actual worst case is `beta_i` proportional to `IMD`, and it was not run.

Second, the DGP is `y = alpha_i + delta_t + beta_i x_it + gamma_t bfp_i + eps_it`. It contains no
`region x year` term and no `IMD x year` term. Two of the battery's three arms therefore face a
confounder that is orthogonal to them by construction, which is the easiest possible world in which to
show that the battery spares a true effect.

Third, the imposed magnitude is `1.0`, while the abstract says the simulation "recovers a true effect of
conventional magnitude". The conventional estimate is `1.759`. The simulated effect is 57 per cent of it.

### A-prior-4. Section Q, variance retention. NOT CAPABLE. Signature: a control threshold chosen rather than derived from its own null.

"The battery leaves 56.7 per cent of the identifying variance and the treatment SE falls 0.315 to 0.173."
No threshold is stated at which the diagnostic would have returned over-absorption. The falling-SE limb
is close to mechanical: `region x year` absorbs the 2023 and 2024 national and regional LILEE collapse,
which dominates outcome variance, so the residual outcome variance falls faster than the residual
treatment variance almost by construction. A diagnostic without a decision boundary is not an attack.

### A-prior-5. Section P, the dilution feasibility ceiling. NOT CAPABLE. Signature: a control threshold chosen rather than derived.

The ceiling is `0.0581 x 2.92 = 0.1696` claims per 1,000, computed at the all-tenure population mean
claim rate. Section T of the same document declares that exact assumption indefensible for the MDE
arithmetic, re-bases it over treated baselines of 1x to 5x, and withdraws the "245 per cent" headline
because of it. The ceiling was not re-based. The correction is applied where it strengthens the paper
and withheld where it would weaken it. With the denominator fixed at 1x the ceiling cannot return
"feasible" for any coefficient above 0.17, so the verdict "infeasible as treatment effects" was
determined before the coefficients were looked at.

### A-prior-6. Section P2, the tenure control. NOT CAPABLE. Signature: a control world that does not embody the truth of the claim it is meant to confirm.

`private rented share x year` is added and the s.21 coefficient moves from `+0.3436` to `+0.3449`. That
is read as refuting the tenure hypothesis. No positive control was run: the control is never shown able
to absorb a coefficient that is tenure-generated, so "it moves by 0.001" is equally consistent with a
dead regressor. The control is one Census 2021 cross-section interacted with year in a panel that
already carries LA fixed effects, so it can only shift linear-in-year loadings on a time-invariant share.
The hypothesis was in any case already refuted by the paper's own Section T2 before the test was run:
69.9 per cent of ECO recipients are owner-occupiers.

### A-prior-7. Section I, threshold sensitivity. NOT CAPABLE AS A BOUND. Signature: hand-written candidate list.

p70, p75, p80. "Defensible thresholds" is undefined and the reported factor of 2.02 is a property of the
three chosen points, with no candidate outside them. The onset threshold is the design's only tuning
parameter and the pipeline can vary it continuously.

### A-prior-8. B3 lead placebo. NOT CAPABLE at the relevant magnitude.

`audit/AUDIT.md` E3 records it: flow-based placebo against a stock-based treatment, delivery persistence
`r = 0.778`. The audit itself says it has "limited power against slow-moving targeting-on-trends".

### A-prior-9. Section U, six methodology editions machine-read. GENUINE, AND PASSED.

The one attack here I would certify. It could have found an efficiency-linked predictor in any of six
editions and did not; the term counts are exact, reproducible from manifested PDFs, and the archive
retrieval of the five superseded editions is real work. Two residual qualifications, neither fatal:
the counts are taken after a hand-applied strip of the indicator's own name, and `Mosaic` is a
proprietary segmentation whose inputs are undisclosed, so the finding is about the named predictor list
rather than about the model's information content.

### A-prior-10. The audit and the two red-team rounds.

`audit/AUDIT.md` is real verification of reproduction and external anchors: byte-identical re-runs,
parser-independent hand-parses of Birmingham and Rutland from raw XLSX, gov.uk re-downloads with
checksum comparison, a code-vintage sweep that found a real gap (R1, six missing relabels). Round-2
referee 2 is the strongest artefact in the workspace: independent full-dummy exact-rank estimation of all
five Table 4 rows, an independent pairs-cluster bootstrap, an independent group-time re-implementation,
about 120 numbers checked, two failures found (Table 6 weight cells) and one real bad control identified
(baseline fuel poverty).

It nonetheless illustrates batch A's finding exactly. It asked whether the argument persuades, not
whether the paper's own attacks could have failed, and it did not raise that question about any of
Sections J, P, P2, Q or S. Two of the three unfailable attacks now in the paper, the Monte Carlo and the
band-exclusion bootstrap, were supplied by that referee and adopted. A red-team folder is not evidence
of verification.

### Summary judgement

Nine pre-specified attacks. One capable and passed (U). One capable in form but truncated on the
dimension that would have hurt (R). Seven incapable of returning a result contradicting their claim
(S, J, Q, P, P2, I, B3). The paper's arithmetic is, so far as the audit and referee reproduction reach,
exact. What is missing is not accuracy. It is a single attack on the headline that could have failed.

---

## Part 2. What this paper inherits

**No cross-workspace code dependency.** `grep -E '^(import|from) |_shared|sys.path' code/*.py` returns
only `json, os, re, sys, zipfile, hashlib, datetime, numpy, pandas, statsmodels, scipy, matplotlib,
requests, pypdf`. UK-11 imports nothing from `_shared-credit-data/` or `_shared-infrastructure/`, and
every input in `MANIFEST.md` is a manifested gov.uk, Nomis or ONS download with a checksum. The batch A
`assign_regime(orig_year)` channel does not reach this paper. That specific propagation risk is absent.

The propagation risk that is present is internal, and it has the same shape.

1. **`hdfe()`, written in `05_redteam.py` and reused by `06_round2.py`.** Every controlled number in
   Rev 3 and Rev 4 comes out of this one hand-rolled routine: the headline null and its interval, the
   band-exclusion bootstrap, the variance-retention diagnostic, the Monte Carlo battery columns, the
   possessions battery, the feasibility-ceiling inputs and the tenure test. It has already produced one
   confirmed defect, the absorbed-parameter count assuming a single connected component (349 against the
   true 341), found by a referee and not by the pipeline. The only independent check that exists covers
   Table 4's five rows by full-dummy estimation. The possessions battery, the tenure test, the
   Monte Carlo and the bootstrap have no independent estimator behind them. A second defect in `hdfe()`
   moves all of them together and nothing in the workspace would separate the movements.
2. **The April-2023 `SUCCESSOR` map in `02_clean.py`.** Upstream of the treatment, both outcomes, the
   deprivation control, the tenure control and the denominator. Already produced one confirmed defect
   (audit R1, six pre-2013/14 relabels absent). A residual mapping error is common-mode: it would move
   the metric arm and the hardship arm in the same direction and neither would flag the other.
3. **The fixed Census 2021 TS041 denominator.** Under every intensity, every rate, the 5.81 per cent
   dilution share, every MDE, every feasibility ceiling and the 49 to 245 per cent range. A denominator
   error is not detectable by any internal consistency check in this workspace, because everything that
   could check it shares it.
4. **Edition-differenced treatment.** Publication-time, not installation-time. Disclosed. It is the
   single largest unmodelled measurement error in the treatment and it enters the Monte Carlo as truth,
   because the Monte Carlo simulates outcomes on the observed treatment paths and never perturbs them.
5. **Cross-paper, without shared code.** The MoJ Q1 2026 possessions bundle and the same LAD
   harmonisation are the same objects UK-16 and UK-36 handle. A boundary or claimant-type error would be
   correlated across the three and caught by none of them, because each rebuilt it separately.

Consequence for the claims: a defect in 1 falsifies every Rev 3 and Rev 4 claim simultaneously; a defect
in 2 or 3 falsifies the targeting result, the null, the band and the hardship arm simultaneously. The
verification the paper carries is deep on reproduction and shallow on common-mode failure.

---

## Part 3. Registered attacks

Adjudication is mechanical. Every attack carries two positive controls. An attack that fails either
control is inadmissible and its claim is recorded UNTESTED, which is not the same as true.
Every candidate space is enumerated in code from the panel's own columns and values. No hand-written
lists. The script prints the winning cell beside every reported number.

Shared derivation, used by A2 and A4, built by inspecting `analysis_panel.csv` columns:

```
PRE_DETERMINED = [c for c in panel.columns if c in
                  {"region", "imd_avg_score", "hh_census2021"}]        # 3, none movable by a boiler
CONTROL_SETS   = [s for s in powerset(PRE_DETERMINED) if len(s) >= 1]  # 7
TREATMENTS     = [c for c in panel.columns if c.startswith("cum_eco")
                  or c.startswith("eco_flow")]                        # 3
YEARS          = sorted(panel.loc[panel.metric == "LILEE", "year"].unique())   # 6
WINDOWS        = [(a, b) for a in YEARS for b in YEARS if b - a >= 3]  # 6
WEIGHTS        = ["unweighted", "hh_census2021"]                       # 2
CELLS          = product(CONTROL_SETS, TREATMENTS, WINDOWS, WEIGHTS)   # 252
```

---

### A1. The band-exclusion sentence. Target: the abstract.

**Claim.** Abstract: "Its interval excludes the entire band pure definitional reclassification would
produce (0.87 to 3.88 pp; 0 of 999 bootstrap draws): the published rate registers less than the minimum
mechanical reclassification." Repeated in Highlight 4, section 6.4, section 7.1 and section 9.

**Confound.** The sentence has two moving parts and the paper has only tested one. The interval side is
fixed at `L = -0.300` (clean controls). The band side is `floor = h.s.f/10 = 5.807 . s . f`, in which `f`
is recorded by the workspace as unpublished at any geography. The interval excludes every floor above
`|L| = 0.300`, that is, every `(s, f)` with `s.f >= 0.300 / 5.807 = 0.05166`. The claim therefore is not
"the interval excludes the band". It is "s.f is at least 0.052", asserted about an unpublished quantity.
The chosen floor of 0.87 corresponds to `s.f = 0.15`, a factor of 2.90 above what the interval requires,
so the paper is claiming less than the interval supports at its own grid and more than the data support
about `f`.

**Exact computation.**
1. `L_clean` and `L_batt`: the 95 per cent lower confidence limits of the clean-controls and full-battery
   estimates, analytic and bootstrap percentile. Report `B_star = max(|L|)` over the four, which is the
   smallest reclassification floor the paper can claim to exclude.
2. Derive the `s` candidate set programmatically from the published per-scheme pre/post EPC matrices in
   HEE Table 4.4, one `s` per published sub-table (LAD Phases 1 to 3, HUG Phases 1 to 2, SHDF Waves 1 to
   2.2), computed as the share of sub-Band-C dwellings reaching Band C or better. Do not use the four
   chosen values. Print the resulting set and its cardinality.
3. Derive an `f` grid on `[f_lo, 0.95]` in steps of 0.01, with `f_lo` set by the only computable lower
   anchor in open data: the LILEE share among all English households, `2,472,012 / 24,845,794 = 0.0995`.
   `f` cannot credibly be below the unconditional rate, and everything above it is admissible because
   `f` is unpublished.
4. Over the full derived `(s, f)` product, compute `floor = 5.807 . s . f` and report
   `share_of_space_with_floor_below_B_star` and `min(floor)`.

**FALSIFICATION CONDITION (numbers).**
- OVERTURNED if `min(floor)` over the derived `(s, f)` space is at or below `B_star`, that is, if any
  admissible `(s, f)` puts the reclassification floor inside the achieved interval. Equivalently
  overturned if `min(s) . f_lo . 5.807 <= B_star`.
- OVERTURNED also if `share_of_space_with_floor_below_B_star >= 0.05`.
- WEAKENED if `min(floor) <= 0.87`, that is, if any admissible `(s, f)` puts the floor below the value
  the abstract quotes, since the abstract then names a band the derived space does not support.
- SURVIVES only if `min(floor) > 0.87` over the entire derived space.
- Regardless of verdict, record `B_star` and replace "0.87 to 3.88" in the abstract, Highlights and
  section 6.4 with the interval-supported statement: "the interval excludes every reclassification floor
  above `B_star` pp".

**Positive control, claim FALSE by construction (must return OVERTURNED).** Re-run the whole exclusion
test on a synthetic outcome in which the published LA rate *does* register local band-crossings at
exactly the band floor: `y_synth = y_hat(alpha_i + delta_t) - 0.87 * x_it * (IMD_i / mean(IMD)) + eps`,
`eps` drawn at the calibrated `sigma = 1.0344`, 200 replications, seed 0. `IMD` loading is used because
`IMD x year` is the control Section H says alone removes the estimate, so this is the configuration most
hostile to detection. The exclusion test must return "not excluded" (bootstrap draws at or below minus
0.87 greater than zero, or `L <= -0.87`) in at least 80 per cent of replications. If it returns
"excluded" in more than 20 per cent, the test cannot distinguish a rate that registers mechanical
reclassification from one that does not, and A1's target claim is recorded UNTESTED.

**Positive control, claim TRUE by construction (must return SURVIVES).** Same construction with the
treatment coefficient set to zero, `y_synth = y_hat(alpha_i + delta_t) + eps`. The exclusion test must
return "excluded" in at least 95 per cent of replications.

---

### A2. The precise null and its interval. Target: the abstract.

**Claim.** Abstract: "on controls fixed before delivery, is a precise null (+0.08 pp, p = 0.69, 95 per
cent CI [-0.30, +0.45])". Highlight 3, section 1, section 6.2, section 9.

**Confound.** The interval is the claim's entire content, and it is reported for one cell of a space the
pipeline varies along at least four axes. "Controls fixed before delivery" does not pick out a unique
specification: three variables in the panel satisfy it, the treatment has three admissible definitions,
the LILEE window has six admissible sub-windows and the estimator can be weighted or not. A null whose
lower limit is `-0.300` in the reported cell and `-0.9` in a neighbouring admissible cell is not precise.

**Exact computation.** Estimate every one of the 252 derived cells with `hdfe()` and, for the subset
where the design matrix admits it, independently with full-dummy `numpy.linalg.lstsq` and exact
`matrix_rank`, LA-clustered. For each cell record `b`, `se`, `p`, `L`, `U`, `n_fe_components`, `N`,
clusters. Report `max_cells |L|`, the winning cell, and the share of cells with `p < 0.05` and `b < 0`.
Print the winning cell beside every reported number.

**FALSIFICATION CONDITION (numbers).**
- OVERTURNED if at least 5 per cent of admissible cells return `b <= -0.87` with `p < 0.05`, that is, if
  an effect at or beyond the reclassification floor is recoverable inside the paper's own admissible
  specification space.
- OVERTURNED if `max_cells |L| >= 0.87`, since the band-exclusion sentence then fails in an admissible
  cell.
- WEAKENED if `max_cells |L| >= 0.60`. 0.60 is the paper's own controlled long-difference estimate
  restated per 100 measures, which section 6.4 lists as one of three of its own estimates falling below
  the band floor. An interval reaching that far is not a sixth of the conventional estimate and
  "precise null" is not a fair description.
- SURVIVES if `max_cells |L| < 0.60` and fewer than 5 per cent of cells reach `p < 0.05` with `b < 0`.

**Positive control, claim FALSE (must return OVERTURNED).** Impose a true homogeneous effect of `-1.759`,
the conventional magnitude, on the observed treatment paths, `y_synth = y_hat(alpha_i + delta_t)
- 1.759 * x_it + eps`, `sigma = 1.0344`, 200 replications, seed 0. Run the full 252-cell sweep unchanged.
The condition must fire, that is, at least 5 per cent of cells must return `b <= -0.87` with `p < 0.05`.
If it does not fire, the sweep cannot detect an effect of the size the paper says it rules out, and A2's
claim is UNTESTED.

**Positive control, claim TRUE (must return SURVIVES).** Same construction with a true effect of zero.
The sweep must return `max_cells |L| < 0.60` and under 5 per cent significant negative cells.

---

### A3. "Only a zero-effect process reproduces the collapse". Target: the abstract.

**Claim.** Abstract: "The null is demonstrated, not asserted: adversarial simulation recovers a true
effect of conventional magnitude, while only a zero-effect process reproduces the collapse." Section 1,
section 6.2, section 7.1, section 9.

**Confound.** The DGP set is three hand-written processes and the heterogeneity dimension is truncated
where it would hurt. `IMD 2019 x year` alone removes the estimate (`+0.106, p = 0.744`, Section H), so a
true effect loaded on `IMD` is the configuration the battery is most likely to destroy, and it was not
simulated. The DGP also contains no `region x year` component, so two of three battery arms face an
orthogonal confounder by construction. And the imposed magnitude is `1.0`, not the conventional `1.759`
the abstract's word "conventional" names.

**Exact computation.** Derive the DGP space rather than listing it:

```
LOADINGS = ["homogeneous"] + [c for c in panel.columns
            if c in {"imd_avg_score", "fp_rate_2019", "cum_eco_per1000_lag"}] \
           + ["region_mean_fp"]                                  # 5 heterogeneity loadings
MAGNITUDES = [0.0, 0.87, 1.0, 1.759]        # zero, band floor, paper's beta, conventional estimate
CONFOUNDERS = ["bfp_x_year", "region_x_year", "imd_x_year", "bfp_and_region_x_year"]   # 4
DGPS = product(LOADINGS, MAGNITUDES, CONFOUNDERS)                 # 80
```

Each loading is standardised to the stated mean effect. `alpha_i`, `delta_t`, the confounder loadings and
`sigma` are calibrated by least squares on the real outcome exactly as Section R does. 200 replications
per DGP, seed 0. For every DGP record the mean clean-controls and full-battery coefficients and the
fraction of replications whose full-battery coefficient falls inside the observed clean-controls interval
`[-0.300, +0.451]`.

**FALSIFICATION CONDITION (numbers).**
- OVERTURNED if any DGP with true mean effect `1.759` or `1.0` returns a full-battery coefficient inside
  `[-0.300, +0.451]` in at least 25 per cent of replications. "Only a zero-effect process reproduces the
  collapse" is then false: a true effect of headline magnitude reproduces it too.
- WEAKENED if the `beta proportional to imd_avg_score` DGP at magnitude `1.759` returns a mean
  full-battery coefficient with `|b| < 0.50`, that is, the battery destroys at least 72 per cent of a
  true conventional-magnitude effect on the loading the paper did not test.
- WEAKENED also if the abstract's word "conventional" is retained while the largest magnitude the
  simulation recovers is `1.0`, which is 57 per cent of `1.759`.
- SURVIVES if no true-effect DGP reaches 25 per cent inside-interval and the `IMD`-loaded DGP at `1.759`
  returns `|b| >= 0.50`.

**Positive control, claim FALSE (must return OVERTURNED).** Construct a DGP in which a true effect is
recoverable only outside the battery by making the effect exactly collinear with `IMD x year`:
`beta_i = -1.759 * IMD_i / mean(IMD)` with the confounder set to `imd_x_year`. The falsification
condition must fire on this DGP. If it does not, the DGP machinery cannot express a world in which the
battery destroys a true effect, and A3 is UNTESTED.

**Positive control, claim TRUE (must return SURVIVES).** The zero-magnitude DGPs at every loading and
confounder, 20 of the 80 cells, must all return a full-battery mean coefficient inside
`[-0.300, +0.451]` and must not trip the overturn condition.

---

### A4. "Infeasible as treatment effects". Target: section 6.5, Table A5, and RESULTS Section P.

**Claim.** Section 6.5: "at the population baseline this feasibility ceiling is 0.170 claims per 1,000
for the landlord margin and 0.047 for the accelerated margin. The surviving coefficients exceed these
ceilings by factors of 2.5 and 7.3 ... both are infeasible as treatment effects". Table A5 carries a
per-margin verdict of "infeasible" for three margins including mortgage at 1.7x.

**Confound.** The ceiling is `treated share x population mean claim rate`, computed with the treated
group's baseline set equal to the all-tenure population mean. Section T of the same document declares
that assumption indefensible, withdraws the "245 per cent" headline because of it, and re-bases over
treated baselines of 1x to 5x. Section T2 adds a second correction in the opposite direction, effective
treated share 1.75 per cent for the landlord margin and 4.06 per cent for the mortgage margin rather than
5.81 per cent. Neither correction was carried into the ceiling. The verdict "infeasible" is therefore a
property of a denominator the paper elsewhere rejects.

**Exact computation.** For each of the four margins in the panel
(`landlord_claims_per1000`, `arrears_landlord_per1000`, `accel_claims_per1000`, `mortgage_claims_per1000`)
compute the ceiling as a function of two derived quantities rather than one chosen one:

```
TENURE_SHARE[margin]  from HEE 2025 ed T4.3 ECO block: owner 0.699, private rented 0.142,
                      social rented 0.159, renter 0.301   # the paper's own published split
DENOM_SHARE[margin]   from Census TS054 columns in ons_census2021_ts054_tenure_la.csv:
                      England renter share and PRS share, computed, not assumed
MULTIPLES = [1.0 + 0.1*k for k in range(0, 51)]           # treated baseline 1.0x to 6.0x, derived grid
ceiling(margin, mult) = 0.0581 * TENURE_SHARE[margin]
                      * mult * (population_rate[margin] / DENOM_SHARE[margin])
```

Report, for each margin, the smallest multiple `m*` at which `ceiling >= |b_full_battery|`, and whether
`m*` lies inside the 1x to 5x range Section T itself treats as the plausible range.

**FALSIFICATION CONDITION (numbers).**
- OVERTURNED for a margin if `m* <= 3.0`. 3.0 is not chosen here: it is the multiple Section T labels
  "R1's case" and uses to withdraw the 245 per cent claim. A margin feasible at or below the multiple the
  paper itself adopts elsewhere cannot be called infeasible.
- WEAKENED for a margin if `3.0 < m* <= 5.0`, the top of Section T's own range.
- SURVIVES for a margin only if `m* > 5.0`.
- The paper's verdict is OVERTURNED as written if any of the three margins labelled "infeasible" in
  Table A5 returns `m* <= 3.0`.

**Positive control, claim FALSE (must return OVERTURNED).** Set a margin's coefficient to a value that is
feasible by construction, `|b| = 0.5 * ceiling(margin, 1.0)`, and run the ceiling test unchanged. It must
return `m* < 1.0`, that is, feasible at the population baseline. If the test cannot return "feasible" for
a coefficient built to be half the ceiling, it is arithmetic with a fixed verdict.

**Positive control, claim TRUE (must return SURVIVES).** Set `|b| = 20 * ceiling(margin, 1.0)`. The test
must return `m* > 5.0` for that margin.

---

### A5. "Detection would require claims to fall by 49 to 245 per cent". Target: the abstract.

**Claim.** Abstract: "Hardship cannot adjudicate: detection would require treated households' claims to
fall by 49 to 245 per cent of plausible baselines." Highlight 5, section 6.5, section 7.1, section 9.

**Confound.** The two endpoints are computed under different conventions. 245 per cent uses a 5.81 per
cent treated share against the all-tenure population mean. 49 per cent uses the same 5.81 per cent share
against a 5x baseline. Section T2 then establishes that the landlord margin's effective treated share is
1.75 per cent, not 5.81 per cent, because 69.9 per cent of ECO recipients are owner-occupiers. The
correction is stated in prose and applied to neither endpoint, and Table 9's required-fall column keeps
the uncorrected 7.14 per 1,000. A range whose endpoints use different denominators is not a range.

**Exact computation.** For each margin recompute the required fall consistently:
`required_fall = MDE / (0.0581 * TENURE_SHARE[margin])`, expressed against a tenure-consistent baseline
`population_rate[margin] / DENOM_SHARE[margin] * mult`, over the derived `MULTIPLES` grid of A4. Report
the consistent range endpoints at `mult = 1.0` and `mult = 5.0` for every margin and the pooled range
the abstract should carry.

**FALSIFICATION CONDITION (numbers).**
- WITHDRAWN AS STATED if either recomputed endpoint differs from 49 or 245 by more than 5 percentage
  points of the stated value, that is, if the consistent lower endpoint falls outside `[46.6, 51.5]` or
  the consistent upper endpoint outside `[232.8, 257.3]`.
- OVERTURNED if the consistent lower endpoint falls below 100 per cent for any margin at `mult <= 3.0`,
  because the sentence "hardship cannot adjudicate" then rests on ruling out a sub-elimination fall the
  paper has not bounded.
- SURVIVES if both endpoints reproduce inside the tolerance and no margin is detectable below 100 per
  cent at `mult <= 3.0`.

**Positive control, claim FALSE (must return the detectable verdict).** Set the landlord `se` to one
tenth of its estimated value, so that `MDE = 0.0415` and detection needs a fall of roughly 5 per cent of
baseline. The computation must return "detectable" at `mult = 1.0`.

**Positive control, claim TRUE (must return the undetectable verdict).** Set the landlord `se` to ten
times its estimated value. The computation must return required falls above 1,000 per cent at every
multiple.

---

### A6. "Delivery is strongly targeted, r = 0.70". Target: the abstract and the paper's one positive finding.

**Claim.** Abstract: "Delivery is strongly targeted (r = 0.70 with deprivation)." Highlight 2, Table 2,
section 6.1 ("the finding in this paper that survives every subsequent test"), section 7.2.

**Confound.** `r = 0.697` is one cell. It pairs one of several published IMD summary measures with one of
eight available delivery snapshots. MHCLG File 10 publishes seven local-authority summaries of IMD 2019
(average rank, average score, proportion of LSOAs in the most deprived decile, extent, local
concentration, income scale, employment scale) and they order authorities differently: scale measures are
population counts and will correlate with delivery counts mechanically, rate measures will not. The
paper's own honesty item 5 records that IMD scores for the roughly ten merged authorities are unweighted
predecessor means, which is a defensible choice for a score and indefensible for a scale.

**Exact computation.** Enumerate the candidate space from the raw workbook rather than from a list:

```
IMD_MEASURES = [c for c in read(imd2019_file10).columns if "IMD" in c or "Scale" in c]  # print set
SNAPSHOTS    = sorted(panel.year.unique())                       # 8 delivery year-ends
INTENSITY    = ["cum_eco_per1000", "cum_eco_dec"]                # rate and count
METHODS      = ["pearson", "spearman"]
CELLS        = product(IMD_MEASURES, SNAPSHOTS, INTENSITY, METHODS)
```

Orient every IMD measure so that higher means more deprived. Report `min |r|`, `max |r|`, the winning
and losing cells, and whether any cell changes sign.

**FALSIFICATION CONDITION (numbers).**
- OVERTURNED if any cell in the rate-based subset (`cum_eco_per1000`) returns `|r| < 0.30` or a sign
  reversal.
- WEAKENED if `min |r|` over the rate-based subset is below 0.50, since "strongly targeted, r = 0.70"
  would then be the top of a range the paper reports as a point.
- SURVIVES if `min |r| >= 0.50` across every rate-based cell with no sign reversal.
- Count-based cells are reported separately and are not admissible evidence of targeting, since they
  correlate with authority size.

**Positive control, claim FALSE (must return OVERTURNED).** Permute `imd_avg_score` across authorities,
seed 0, 200 draws, and run the sweep unchanged. It must return `|r| < 0.30` in at least 95 per cent of
draws.

**Positive control, claim TRUE (must return SURVIVES).** Construct a synthetic delivery variable equal to
the reported quintile means (57.0, 76.5, 88.4, 119.0, 198.9) assigned by each authority's true IMD
quintile plus noise at the observed residual scale. The sweep must return `min |r| >= 0.50` across the
rate-based cells.

---

### A7. "The tenure hypothesis is refuted". Target: section 6.5 and RESULTS Section P2.

**Claim.** Section 6.5: "Adding private-rented-share-by-year (Census 2021 table TS054) moves the Section
21 coefficient from +0.344 to +0.345 ... The control that was supposed to absorb the coefficient does
nothing." RESULTS heading: "The tenure hypothesis is REFUTED."

**Confound.** A control that moves a coefficient by 0.001 has either refuted the hypothesis or has no
power against it, and nothing in the workspace distinguishes those. One Census 2021 cross-section
interacted with year, in a panel that already carries authority fixed effects, can shift only the linear
loading on a time-invariant share. No test was run showing this control can absorb a coefficient that is
tenure-generated.

**Exact computation.** Build a synthetic outcome in which the s.21 coefficient is entirely tenure-driven:
`y_synth = alpha_i + delta_t + kappa_t * PRS_i + eps`, with `kappa_t` calibrated by least squares on the
real `accel_claims_per1000` so that the induced coefficient on `cum_eco_per1000_lag` under the full
battery matches the observed `+0.3436` to within 0.02. Then add `PRS x year` and record the coefficient's
movement. Repeat over a derived grid of tenure regressors present in the TS054 extract
(`c2021_tenure_9` categories `0, 1001, 1002, 1003, 1004, 8`), each interacted with year.

**FALSIFICATION CONDITION (numbers).**
- The attack is INADMISSIBLE and the claim UNTESTED if, on the synthetic tenure-generated outcome,
  adding `PRS x year` moves the coefficient by less than 0.10 in absolute value, that is, if the control
  cannot absorb even a coefficient built to be pure tenure.
- OVERTURNED, meaning the refutation stands but for the wrong reason, if the control absorbs the
  synthetic coefficient by more than 0.25 and still moves the real one by less than 0.01: that is the
  only configuration in which "the control does nothing" is evidence about the real coefficient.
- SURVIVES only under that same configuration. Any other outcome leaves the refutation UNTESTED.

**Positive control, claim FALSE (must show absorption).** The synthetic tenure-generated outcome above,
which is the inadmissibility test.

**Positive control, claim TRUE (must show non-absorption).** Build a synthetic outcome in which the
coefficient is generated by a variable orthogonal to tenure, `y_synth = alpha_i + delta_t
+ 0.3436 * x_it + eps` with `x` the observed treatment. Adding `PRS x year` must move the coefficient by
less than 0.02.

---

## Part 4. Adjudication order and dependencies

1. A1 and A2 first. They share the interval and the derived specification sweep, and A1's band side
   cannot be adjudicated without `B_star` from A2.
2. A3 next. If A3 is overturned, A1's and A2's SURVIVES verdicts are void, because both rest on the
   battery sparing true effects.
3. A4 and A5 share the tenure and multiple grids and must be run together, or their conventions will
   diverge again in the same way the paper's did.
4. A6 and A7 are independent.

`hdfe()` is under A1, A2, A3, A4 and A7. Before any adjudication, re-estimate one cell of each of those
attacks with full-dummy `numpy.linalg.lstsq` and exact `matrix_rank`, LA-clustered, and record agreement
to six decimals on the coefficient. The existing independent check covers Table 4 only. If any
disagreement exceeds `1e-4` on a coefficient, all five attacks are suspended pending an estimator audit.

---

## Amendments

None. Append below with date, reason and author role.
