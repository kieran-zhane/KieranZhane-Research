# UK-37 restriction test: ANALYST run record

Run 2026-08-01 by the ANALYST under ADVERSARIAL-PROTOCOL-V2.md against
`attacks/RESTRICTION-TEST-REGISTER.md`, which the ADVERSARY registered blind
before any number on the restricted window existed.

Code: `code/v2r3/r3core.py`, `code/v2r3/r3controls.py`,
`code/v2r3/run_restriction.py`. SEED = 0, deterministic, no network, no
installs. Machine-readable output: `attacks/v2r3_restriction.json`, copied to
the register's own required filename `attacks/restriction_test_results.json`.
Console log: `attacks/v2r3_intermediate/run_restriction.log`.

## Verdict

**UNDERPOWERED**, at step 1 of the registered decision rule, on the width
floor.

The register is explicit about how this must be read: UNDERPOWERED is terminal,
"may never be reported as, or softened into, a survival", and is "explicitly
NOT to be read as thin data favouring the claim". The paper's required
statement is that the England and Wales regulated versus non-regulated
compression contrast **is not separable from the 2016 perimeter move on public
MLAR data**.

## Panel

| | |
|---|---|
| file | `UK16-arrears-without-possessions/data/raw/mlar-statistics-detailed-long-run.xlsx` |
| sha256 | `b0afc4d91697632cb05ebf8458e303d828dc5214679cf7c5358270de036e7a6d` |
| sheet | 1.7, arrears in detail, unsecuritised and securitised |
| books | section A = regulated, section B = non-regulated |
| numerator | item 29, new possessions in quarter, four quarters summed |
| denominator | item 5, accounts in arrears >= 1.5 per cent of balance, four-quarter mean (the headline convention) |
| loader | `code/v2r2/r2common.py mlar_panel()`, the headline's own assembly; no re-derivation |
| T | 2025 — all four quarters of 2025 present and complete — so S = 16 |

Two independent checks that the panel was held fixed and the estimators were
run unchanged:

* `rho_full` recomputed from the panel is **5.6965**; the headline pipeline's
  own straddling statistic Q(2025) in `results/within_perimeter.json` is
  **5.697**.
* the R2-A3 step 2 differential level shift at 2016Q2 recomputed here is
  **−0.46868**; R2-A3 as run recorded **−0.46868**.
* the tiling identity `rho_full = rho_pre × rho_bridge × rho_post` holds to a
  log residual of **0.0** (exactly) in all four variants, against the
  register's 1e−9 tolerance.

## Step 0. Positive controls — MANDATORY, run first, same code path, nothing changed

| control | required | returned | pass |
|---|---|---|---|
| A, compression FALSE by construction | COLLAPSES | **COLLAPSES** | yes |
| B, compression TRUE by construction | SURVIVES | **SURVIVES** | yes |
| C1, width floor must bite | UNDERPOWERED | **UNDERPOWERED** (width floor) | yes |
| C2, event floor must bite | UNDERPOWERED | **UNDERPOWERED**, event floor named | yes |

**Control A** — three segments all decaying 1.5 per cent a quarter, every
intensity constant, so true rho is 1.000 over every window; the only event is
the low-intensity second-charge segment moving from the non-regulated book into
the regulated book at 2016Q2.

```
rho_pre 1.0020   rho_bridge 2.8341   rho_post 1.0482   rho_full 2.9767
rho_stable 1.0623   SE 0.0859   95% CI [0.8976, 1.2572]   LB 0.898 < 1.50
min cell P 752      min cell A 14,866      informative: yes
```

The straddling comparison returns **2.98** on a panel with no enforcement
difference anywhere — inside the SPEC's disclosed 2.6 to 3.9 prior — and the
restriction test returns 1.06 and COLLAPSES. The three-part reclassification
finding fires: verdict COLLAPSES, rho_full 2.98 >= 2.20, rho_bridge 2.83 >=
1.80 with lower bound 2.58 > 1.00. The power floor is met on all three
criteria, so the construction cannot be dismissed as thin.

**Control B** — the identical panel and relabelling with a genuine threefold
regulated compression underneath.

```
rho_pre 1.5575   rho_bridge 3.2456   rho_post 1.5794   rho_full 7.9838
rho_stable 3.0278   SE 0.0925   95% CI [2.5256, 3.6298]   LB 2.526 >= 2.20
min segment 1.5575 >= 1.20 floor        informative: yes
```

The test discards the relabelling inflation (7.98 straddling) and keeps a real
contrast of about 3.0. No non-primary variant lands in a worse band, so no
step-3(c) downgrade applies. The test is two-sided: it is capable of returning
SURVIVES on a panel where the claim is true and the same confound is present.

**Controls C1 and C2** — thin data must not read as survival.

```
C1  rho_stable 2.796  SE 0.2758 > 0.20   min P 46  min A 892   -> UNDERPOWERED
C2  rho_stable 2.526  min cell P 20 < 25 (event floor named)   -> UNDERPOWERED
```

In both the truth is favourable and the point estimate lands near 2.8; both
return UNDERPOWERED rather than SURVIVES, which is the behaviour the floor
exists to produce. C2 also fails the denominator floor at 446 arrears cases,
which is arithmetic of the construction, not a departure from the rule; the
event floor is named as required.

**Construction audit.** Run noiselessly, the controls reproduce the register's
own hand-computed arithmetic to within **0.001 per cent** (control A) and
**0.410 per cent** (control B) on rho_pre, rho_post, rho_bridge, rho_full and
rho_stable. Control B's residual is the within-year weighting of a declining
intensity, which the register computed at annual grain.

**Admissibility: the test is ADMISSIBLE.** Control A fires, control B does not
collapse, and both power-floor controls return UNDERPOWERED.

## Step 1. Power check, before anything is interpreted

The register's three floors, on the PRIMARY variant V1:

| floor | threshold | observed | passes |
|---|---|---|---|
| event, all 8 possession cells | P >= 25 | min **2,973** | yes, by a factor of 119 |
| denominator, all 8 arrears cells | A >= 500 | min **39,077** | yes, by a factor of 78 |
| width | SE(ln rho_stable) <= 0.20 | **0.7860** | **NO** |
| width, equivalent | upper/lower bound ratio <= 2.20 | **21.78** | **NO** |
| width, equivalent | phi × Σ1/P over 8 cells <= 0.026406 | **0.4079** | **NO** |

The eight possession cells:

| cell | P | A |
|---|---|---|
| regulated 2009 | 36,978 | 217,796 |
| regulated 2015 | 7,077 | 125,754 |
| regulated 2018 | 4,620 | 137,601 |
| regulated 2025 | 4,940 | 135,746 |
| non-regulated 2009 | 15,985 | 170,320 |
| non-regulated 2015 | 4,050 | 77,151 |
| non-regulated 2018 | 2,973 | 47,368 |
| non-regulated 2025 | 4,478 | 39,077 |

MDE80 = **9.047**, against the 1.751 the width floor implies. R2-A3's own
"uninformative if the minimum detectable rho exceeds 2.20" clause is therefore
also failed, by a factor of four.

**Why the width floor fails, and why it is not a counting problem.** Σ1/P over
the eight cells is 0.0014564, which at phi = 1 would give SE = 0.047 — far
inside the floor. The register's own illustration is that at phi = 1 the
primary pair needs roughly 300 possessions per cell; every cell here carries
between 2,973 and 36,978. The floor fails entirely on dispersion: at these
counts the largest phi the floor can carry is **18.13**, and the estimated
overdispersion is **280.05**.

That is not an artefact of the phi specification, and it is not COVID:

| quasi-Poisson fit | phi |
|---|---|
| union of adjudicating windows, trend + seasonals + segment indicator (used) | 280.05 |
| union, trend + seasonals only (the register's literal words) | 292.77 |
| 2009Q1–2015Q4 alone, no COVID quarter in it | 152.79 |
| 2018Q1–2025Q4 alone | 206.93 |
| 2018Q1–2025Q4 excluding 2020 and 2021 | 60.80 |

Every specification, including the pre segment which contains no COVID quarter
and the post segment with COVID removed, exceeds the 18.13 the floor allows.
MLAR quarterly possession flows are administrative counts driven by court
listing, policy and lender behaviour; they are nowhere near Poisson around a
log-linear trend. The verdict is the same under both phi specifications, so
the deviation recorded below does not carry it.

Because the PRIMARY variant is not informative, the register's step 1 stops the
run at UNDERPOWERED unless an **informative** non-primary variant returns
COLLAPSES. None of V2, V3 or V4 is informative either, so the one registered
exception does not apply.

## Steps 2 to 4. Everything the register requires printed, adjudicating nothing

The integrity branch does **not** fire, so V1 remains PRIMARY.

| | pre | post | k | rho_pre | rho_bridge | rho_post | rho_full | rho_stable | SE | 95% CI | MDE80 | informative | band |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **V1** (primary) | 2009–2015 | 2018–2025 | 1.230769 | 1.6875 | 2.0040 | 1.6845 | 5.6965 | 3.6175 | 0.7860 | [0.775, 16.884] | 9.047 | no | — |
| V2 | 2009–2013 | 2018–2025 | 1.454545 | 1.3191 | 2.5637 | 1.6845 | 5.6965 | 3.1941 | 0.8527 | [0.601, 16.989] | 10.905 | no | — |
| V3 | 2009–2015 | 2019–2025 | 1.333333 | 1.6875 | 2.1814 | 1.5476 | 5.6965 | 3.5962 | 0.8273 | [0.711, 18.198] | 10.155 | no | — |
| V4 (year-end A) | 2009–2015 | 2018–2025 | 1.230769 | 1.5858 | 2.0207 | 1.6938 | 5.4276 | 3.3739 | 0.7860 | [0.723, 15.747] | 9.047 | no | — |

The band column is left empty deliberately. All four variants fail the power
floor, and a band read off an uninformative interval is not a verdict. For
completeness the mechanical band each interval would carry is COLLAPSES in
every case, because every lower bound is below 1.50 — that is the width of the
interval speaking, not the data, and it is recorded in the JSON rather than
here so that it cannot be quoted as a result.

No cell falls below 50 possessions, so register rule 2's Monte Carlo arm is not
triggered on the real panel and all intervals are analytic.

**Level shifts** (R2-A3 step 2 estimator, Newey-West 4 lags, run unchanged):

| break | gamma_R − gamma_N | 95% CI | \|d\| > 0.35 | CI excludes 0 | fires |
|---|---|---|---|---|---|
| 2014Q2 | −0.2452 | [−0.4845, −0.0060] | no | yes | **no** |
| 2015Q2 | −0.2774 | [−0.5214, −0.0335] | no | yes | **no** |
| 2016Q2 (R2-A3's registered date) | −0.4687 | [−0.7014, −0.2359] | yes | yes | **yes** |
| 2016Q1 (the workbook's own date) | −0.5182 | [−0.6899, −0.3466] | yes | yes | **yes** |

The integrity branch reads only the first two rows, and neither reaches 0.35,
so the primary pre segment is not declared contaminated and V1 stays PRIMARY.

The 2016 rows are R2-A3's own falsification condition and they fire. The sign
is **negative**: regulated log intensity fell relative to non-regulated at the
perimeter move. That is exactly the direction the ADVERSARY registered in
advance for a LOW-intensity second-charge segment moving into the regulated
book, and it is the opposite of the direction R2-A3's own control assumed.

**Perimeter jump at 2016Q2, descriptive only.** Regulated arrears cases
+20,415 (+15.9 per cent) against the mean of the four preceding quarters;
non-regulated −9,749 (−13.6 per cent). The implied share of the regulated
arrears denominator arriving at the perimeter move is **13.7 per cent**. Per
the register this is descriptive and may not be used to argue any verdict
should be disregarded.

**Undocumented break scan, downgrade-only.** 45 candidate quarters inside the
adjudicating windows; 9 fire (|d| > 0.35 with interval excluding zero), the
largest at 2015Q4, −0.4104 [−0.599, −0.222]. Under the register this can only
cap a SURVIVES at WEAKENED; it never relocates a window and never upgrades. It
is inert here because the verdict is UNDERPOWERED.

**Reclassification finding.** None of the three registered labels applies,
because each is conditioned on a verdict of COLLAPSES, WEAKENED or SURVIVES and
this run reaches none of them. The component facts are recorded:

* condition (ii) rho_full >= 2.20: **TRUE**, rho_full = 5.6965.
* condition (iii) rho_bridge >= 1.80 with lower bound above 1.00: **FALSE**.
  rho_bridge = 2.0040, but its 95 per cent interval is [0.733, 5.481] and
  includes 1.00.
* rho_bridge is not below 1.00, so the relabelling did not work against the
  claim either.

The E&W contrast is therefore **neither confirmed nor withdrawn** by this test.
No repository-wide withdrawal sweep is triggered, because the withdrawal
trigger requires a COLLAPSES verdict, and it was not reached.

## MLAR reporting-instruction changes, enumerated from the workbook

Nine distinct dated statements, read out of the workbook notes rather than
hand-listed. Two matter for this test:

* **Notes sheet, 2015Q4 / 2016Q1**: "most 2nd charge loans go into a separate
  reporting category (non-regulated) up to Q4 2015" and "From Q1 2016 2nd
  charge lending is included in the regulated section." The workbook dates the
  move to **2016Q1**, one quarter earlier than the 2016Q2 the register assumed.
  This does not move any window: the pre segment ends in 2015 and the post
  segment begins in 2018, so both sit further from the documented date than the
  register supposed and the buffers are if anything larger.
* **Sheet 1.7, 2025Q2**: "some arrears cases have been reclassified as
  possessions in 2025 Q2, resulting in an increase in the stock. This increase
  is not fully reflected in the new possessions number as it is a correction."
  This is a documented reporting change on the headline sheet, inside the
  **terminal endpoint year**. It contaminates the T endpoint of every variant
  and was not anticipated in the register. It is recorded here as a limitation;
  it is not used to move a window.

The remaining seven (sheets 1.11, 1.21, 1.32, 1.33 at 2015Q1, 2019Q4, 2020Q1,
2020Q2, 2024Q3) are on sheets the test does not read, or in years that are not
endpoints, and are listed in the JSON.

## Deviations from the register

Five, all recorded in the JSON with reasons; none changes the verdict.

1. **phi regression.** The register says "trend plus quarter seasonals over the
   union of the adjudicating windows". The union is two blocks with the bridge
   excised between them, so a single trend across the gap charges the excised
   relabelling step to dispersion. On the registered controls the literal fit
   returns phi of 2.2, 2.3, 10.3 and 13.8, against the register's own statement
   that on the controls "estimated phi is near 1 and the power floor is
   exercised by cell size rather than by dispersion". One indicator for the
   post-bridge block was added, which absorbs that step and nothing else. Both
   specifications are computed and printed and the ladder is re-run under the
   literal one. On the real panel: 280.05 with the indicator, 292.77 without;
   both far above the 18.13 the floor allows; **verdict UNDERPOWERED either
   way**.
2. **Bridge window in the non-primary variants.** The register names the bridge
   for the primary and the fallback but not for V3. Each variant's bridge is
   taken as the gap between its own pre end and its own post base, which is the
   only definition under which the register's required tiling identity holds for
   every variant, and which reproduces the registered bridge exactly for V1, V2
   and V4.
3. **Break set at 2015Q2.** 2015Q2 is not in R2-A3's registered break set, and
   2014Q2 and 2015Q2 are four quarters apart, so carrying both dummies with a
   linear trend is near-collinear. At 2014Q2 R2-A3's set is used exactly; at
   2015Q2 the tested date is substituted for the other pre-window candidate.
   Four further specifications are computed and printed. The branch does not
   fire under the primary specification nor under three of the four
   supplementary ones.
4. **Width floor read on the governing interval as well as on SE.** The
   register gives the two as equivalent; they separate only when a Monte Carlo
   interval governs. Both are applied. No effect on the real panel, where no
   Monte Carlo interval is computed.
5. **Control arrears stocks are not redrawn.** Only quarterly possession counts
   are Poisson draws, per the register's own control text and its variance
   model, which fixes arrears as administrative counts.

## Two findings the ADVERSARY asked to have checked

**(1) The direction error in R2-A3's own positive control is confirmed.** The
ADVERSARY, reading R2-A3's definition blind, judged that its "false by
construction" control relabels a HIGH-intensity segment into the regulated
book, which drives the straddling rho **below** 1 rather than "above 2.2, an
apparent confirmation" as R2-A3's register claims. As actually run,
`v2r2_results.json` records that control returning **rho_headline = 0.6781**.
The ADVERSARY is right. The ANALYST who ran R2-A3 evidently noticed and added a
mirrored control, which returns 1.7981 — still not an apparent confirmation.
The controls registered here use the opposite, documentarily correct direction
and control A does manufacture an apparent confirmation, at 2.98.

**(2) A separate defect in R2-A3's admissibility logic, found while checking
(1).** `v2r2_results.json` records R2-A3's two-sided control, `control_true`,
returning **OVERTURNED** with `fires: false` — that is, the control required to
demonstrate the attack can return SURVIVES on a panel where the claim is true
did not do so — and yet R2-A3 is recorded as `admissible: true` and its
OVERTURNED verdict stands in the round-two tally. Under protocol v2 section 2 an
attack whose control does not behave as registered is not admissible. This is
outside the scope of the present run and is flagged, not adjudicated. The
restriction test here passes its two-sided control: control B returns SURVIVES.

## What this run does and does not license

It licenses one sentence: **on public MLAR data the England and Wales regulated
versus non-regulated compression contrast cannot be separated from the 21 March
2016 perimeter move**, because after excising the label-unstable bridge the
quarterly possession series carry enough overdispersion that no interval on the
restricted statistic can distinguish 1.50 from 2.20.

It does not license reporting rho_stable = 3.62 as a restricted headline. It
does not license reporting that the contrast survived restriction. It equally
does not license withdrawing the contrast as a measurement artefact: the
withdrawal trigger requires COLLAPSES and was not reached, and both
label-stable segments carry point compression ratios (1.69 and 1.68) that are
inconsistent with the whole contrast living in the bridge. The honest position
is that the question is not answerable on this data with this estimator, which
the register anticipated in its "why it can fail" clause 4 and named in advance
as an honest and publishable limitation.
