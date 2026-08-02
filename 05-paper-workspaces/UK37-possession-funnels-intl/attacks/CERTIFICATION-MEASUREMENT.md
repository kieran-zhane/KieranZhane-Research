# UK-37 measurement rebuild: certification

Adjudicated 2026-08-02 under adversarial protocol v2 by an agent that wrote none of
the spec, the register, the analysis or the run report. Sources: SPEC-MEASUREMENT.md,
attacks/ATTACK-REGISTER-MEASUREMENT.md, results/measurement.json,
attacks/MEASUREMENT-RUN.md, attacks/v2r3_restriction.json.

## Verdict

publishable: False (against the Journal of Official Statistics ladder in SPEC-MEASUREMENT.md)

28 of 37 attacks admissible on two-sided controls: 13 SURVIVES, 3 WEAKENED, 11 OVERTURNED, 1 VOID.
9 inadmissible, so the claims they were meant to test are UNTESTED, which is not the same as true.

## What the paper now is

What is left is a single-series measurement note plus a screening instrument, and it is one rung below where the SPEC aimed. The certified core is narrow but solid and independently reproducible: a published FCA and Bank of England table asserts a regulated against non-regulated compression contrast of 5.6965 over 2009 to 2025 on eight cells carrying thousands of possessions each (C1, C2, C3); the publisher's own note rows carry at least nine dated reporting instructions, one of them inside the terminal endpoint year (C6, C7); and a documentation-first restriction procedure returns UNDERPOWERED on that contrast at step 1, on the width floor, with the failure attributable to dispersion of 280 against an allowance of 18 rather than to thin counts, since the counts alone would give a standard error of 0.047 (C12, C13, C14, C17, weakened by C15 and C16). The procedure itself is a real artefact: one module, no series-specific branch, all five terminal states reachable, eight of eight controls passing, and demonstrably returning COLLAPSES on a panel where the contrast is false by construction (C18, C26). The transportable primitive, a screening headroom computed from a published count series alone, has a clean signature and agrees with the realised outcome on the two series it has been tried on (C27). The central contribution is therefore the diagnosis, not the verdict: that a headline ratio on a large published administrative table can be unreadable for reasons invisible in the ratio, and that the binding constraint is dispersion rather than sample size. What the paper can no longer be is a methods paper about a general procedure. The second full application is deleted, so the demonstration set is one real series returning one terminal state (C33 overturned); the panel's dispersion claim is overturned (C34) and its floor-ordering claim untested (C29); documentation-first segmentation is shown to produce the same verdict as break-search on the only panel available (C28 overturned); the empirical demonstration that the documented move is visible as a material level shift does not survive modelling the publisher's other documented dates (C8 overturned); and the 'neither reading is licensed' position is gone, because both of its limbs are untested (C22, C23) and their conjunction is overturned (C24). The screening panel may be reported only in its restated form: for 222 of 245 published series the counts alone settle the outcome whatever the dispersion, and only 23 series had the arithmetic capacity to pass, all of which fail on dispersion.

## Certified claims (16), the exact sentences the manuscript may use

- C1 (M1, SURVIVES). The FCA and Bank of England Mortgage Lenders and Administrators Return, sheet 1.7 sections A and B, asserts a regulated versus non-regulated compression contrast of rho_full = 5.6965 on possessions per arrears case over 2009 to 2025; the figure was rebuilt independently from the published workbook and reproduces to a relative difference of 2.2e-08, the median over the twelve conventions the published sheets support is 5.8285, and no convention cell falls below 2.20.

- C2 (M2, SURVIVES). The contrast rests on eight individually large cells and not on thin data: the eight adjudicating possession cells carry between 2,973 and 36,978 possessions and the eight arrears cells between 39,076.75 and 217,796.50 cases on four-quarter means, so the smallest possession cell clears the 25-event floor by a factor of 118.92 and the smallest arrears cell clears the 500-case floor by a factor of 78.15.

- C3 (M3, SURVIVES). Each label-stable segment either side of the excised span asserts less than half the straddling contrast: rho_pre = 1.6875 over 2009 to 2015 and rho_post = 1.6845 over 2018 to 2025 against rho_full = 5.6965, a ratio of 0.2962, and the ratio remains 0.2957 and 0.2962 under the two alternative segment pairs the procedure admits.

- C6 (M6, SURVIVES, with the register's qualifier). At least nine distinct dated reporting-instruction statements are enumerable programmatically from the workbook's own note rows: three independently written pattern families return 7, 2 and 0 hits and their union returns 9, of which two land on sheet 1.7 or inside an endpoint year of the headline comparison.

- C7 (M7, SURVIVES). A second documented reporting change sits inside the terminal endpoint year of the headline comparison: the sheet 1.7 note at 2025Q2 names both of the estimand's inputs, arrears cases and possessions, and replacing 2025 by 2024 as the terminal year moves rho_full by 34.72 per cent, from 5.6965 to 7.6743.

- C12 (M12, SURVIVES). The restricted statistic cannot be reported, because the primary variant fails the width floor: SE(ln rho_stable) = 0.7860 against a floor of 0.20, giving an interval of [0.7751, 16.8841] on a point estimate of 3.6175, an upper-to-lower bound ratio of 21.78 against a permitted 2.20 and MDE80 = 9.047 against the 1.751 the floor implies; the failure is not a quarterly-to-annual grain artefact, since an annual-grain dispersion estimate raises the standard error to 1.5941 and a three-year moving-block bootstrap at 2,000 replications returns 0.2833, both above the floor.

- C13 (M13, SURVIVES). The failure is not a small-numbers problem: the sum of inverse possession counts over the eight adjudicating cells is 0.0014564, which at a dispersion of 1 would give SE(ln rho_stable) = 0.0470, comfortably inside the 0.20 floor, while the event floor is cleared by a factor of 118.92 and the denominator floor by 78.15.

- C14 (M14, SURVIVES). The failure is dispersion: the quasi-Poisson overdispersion of the quarterly possession series is 280.05 under the primary specification and 292.77 under the register's literal one, against the 18.13 the observed cell counts can carry and still meet the width floor, and the minimum over an eighteen-cell dispersion grid enumerated programmatically from the estimator's own free parameters is 52.30, still nearly three times the allowance, at the cell quarterly, seasonals included, year fixed effects, maximum over books.

- C15 (M15, WEAKENED). The dispersion is not only a pandemic artefact: over 2009Q1 to 2015Q4, a window containing no pandemic quarter, the estimate is 152.79 under the registered linear-trend model and remains above the 18.13 allowance under all three mean models tested, but it falls to 87.45 under a quadratic trend and to 19.59 under year fixed effects, so the excess is materially sensitive to trend specification and this claim is reported as weakened.

- C16 (M16, WEAKENED). No cell of the variant space rescues the comparison: across 2,754 cells enumerated programmatically from the dimensions the pipeline actually varies, none passes all three floors, but the smallest standard error over that space is 0.3397, below the 0.40 the register set as its weakening threshold, so the four hand-listed variants may not be described as the space and this claim is reported as weakened.

- C17 (M17, SURVIVES). The verdict the procedure returns on the published series is UNDERPOWERED at step 1 of the registered decision rule, on the width floor, under both dispersion specifications, with standard errors of 0.7860 and 0.8037 and lower bounds of 0.7751 and 0.7487; the register that places the power floor at step 1 predates the results object on the filesystem.

- C18 (M18, SURVIVES). The procedure returns COLLAPSES when the contrast is false by construction, at 21 of 21 seeds, on a synthetic panel whose every intensity is constant so the true contrast is 1.000 at every date and whose only event is a low-intensity segment moving between books; the noiseless audit reproduces the construction's stated values to a maximum relative difference of 0.001 per cent, with rho_full = 2.9767 and rho_stable = 1.0000.

- C26 restated (M26, SURVIVES). The restriction procedure is a single module: its sha256 is identical before and after every run, a grep of its executable lines for series-specific tokens returns zero matches across 661 executable lines, all five terminal states are reachable by constructed input including UNDECIDABLE, and all eight registered control verdicts pass. This sentence carries no claim that the module has been run on two panels assembled by different publishers.

- C27 restated (M27, SURVIVES). The screening statistic H_screen, computed from a published quarterly count series alone by a function whose signature accepts no segmentation, documentation or second-book argument, agrees with the realised width-floor outcome on both series of the demonstration set, returning 0.0419 and 0.1041 and predicting failure where failure was realised, and differs by 6.49 per cent across the registered comparability pair. The demonstration set contains two series and both lie in the same cell of the agreement table.

- C35 restated (M35, WEAKENED). Within the thirteen national-grain series of the screening panel, the primary regulated book's dispersion headroom at the most favourable defensible specification is 0.2931, ranking 6 of 13, sitting inside the panel's Tukey fence of [-0.4992, 0.9438] and being neither the panel minimum nor its maximum, so it is not an outlier of that subset; but its rank moves by more than two positions when the Central Bank of Ireland series are removed, so this claim is reported as weakened.

- C37 (M37, SURVIVES). Control direction is a distinct and checkable failure mode of adversarial protocols: the sign of the manufactured headline is governed by the relabelled segment's intensity relative to the receiving book, with the zero crossing of ln rho_full located at an intensity ratio of exactly 1.000000 and no sign change anywhere in the moved-stock sweep at a fixed ratio of 1.000; the three recorded control headlines are 0.6781 for the literal claim-FALSE control, 1.7981 for its added mirror and 2.9767 for control A.

## Untested claims (9): attack inadmissible on its own controls

- C9, the pre segment is not contaminated so the integrity branch does not fire. Attack M9 inadmissible: its claim-FALSE control returned WEAKENED where OVERTURNED was required. The paper must either drop C9 or report that it could not test whether the branch's non-firing is a statement about the segment or about the branch's power. Untested is not true: the recorded MDS80 values of 0.3363 and 0.3429 sit just below the 0.35 trigger the branch reads against.

- C10, 13.7 per cent of the regulated arrears denominator arrives in the move quarter. Attack M10 inadmissible: its claim-TRUE control returned WEAKENED where SURVIVES was required. The moved-population figures reproduce arithmetically from the workbook (+20,414.5 and -9,748.75 at 2016Q2 against the mean of four preceding quarters) but no admissible attack tested them, and at the workbook's own documented date of 2016Q1 the corresponding figures are +15,831.0 and -19,572.75.

- C11, the excised bridge is itself undecided with an interval spanning 1.00. Attack M11 inadmissible: both controls returned OVERTURNED, so the attack returns OVERTURNED whatever it is fed and is deleted from the register. The paper may not assert that the bridge is undecided. The real run records the bridge interval as [1.7276, 2.3248], excluding 1.00, under a bridge-estimated dispersion.

- C19, the procedure returns SURVIVES when the contrast is true by construction. Attack M19 inadmissible: its claim-TRUE control returned OVERTURNED because the procedure returned SURVIVES at only 15 of 21 seeds against a required 19. Untested here points against the claim, not for it. The reachability of SURVIVES is separately certified through C26.

- C20, the power floor overrides a favourable truth at the width floor in one control and the event floor in the other. Attack M20 inadmissible: its claim-TRUE control returned OVERTURNED because the second control shows the event floor at 16 of 21 seeds against a required 19. The floor-attribution claim must be dropped or reported as untestable.

- C22 restated, the interval on rho_stable does not separate the ladder's thresholds of 1.50 and 2.20. Attack M22 inadmissible: its claim-TRUE control returned WEAKENED where SURVIVES was required. This does not license reporting rho_stable = 3.62; the width-floor failure is separately certified through C12 and C17.

- C23, withdrawing the contrast as a measurement artefact is equally not licensed. Attack M23 inadmissible: its claim-TRUE control returned OVERTURNED. The real run records all three registered reclassification conditions firing under a bridge-estimated dispersion, so the claim is not merely untested but actively in doubt, and the paper's 'neither reading is licensed' framing has no admissible support.

- C25, the undocumented break scan fires in 9 of 45 candidate quarters. Attack M25 inadmissible: its claim-TRUE control returned OVERTURNED. The scan's own null distribution places the observed 9 firings at the 99th percentile and the observed maximum of 0.41044 between the 95th and 99th, but no admissible attack certifies this and the manuscript may not use the 2015Q4 break.

- C29, the width floor and not the event or denominator floor is the binding constraint on published administrative count comparisons. Attack M29 inadmissible: its claim-FALSE control returned SURVIVES because the thin construction meant to occupy the cell {event floor fails, width floor passes} failed the width floor as well, leaving that cell empty by construction rather than by evidence. The claim must be reported as untestable on this panel.

## Withdrawn claims (15): the target list for the repository-wide sweep

- D-Group 1 in full, the four-jurisdiction comparison: the England and Wales against Ireland matched-severity dispossession comparison at every perimeter pairing, year, convention and matched-severity cell; the predicted conduct-regulation ordering Ireland > UK regulated >= Spain > US judicial > US non-judicial; the least-favourable-cut statements attached to it; the composition-null bound; the Irish funnel-stage description; the Irish court-list, orders-granted and repossession-reconciliation findings; the Spanish flows panel and every Spanish institutional-event reading; the whole-Enterprise FHFA benchmark; and the severity crosswalk as a finding. Sweep targets: 'matched severity', 'P_stock', 'P_flow', 13.97, 8.01, 4.56, 1.141, 2.182, 0.049, 12.238, 1.021, and the figures in results/attack_composition_bound.json, results/ie_orders.json, results/cbi_reconciliation.json, results/fhfa_extract.json, plus crosswalk cells (0.04, 20), (0.02, 10), 2.48, 4.13.

- D-Group 2 in full, the United States arm: the judicial against non-judicial level contrast (0.3087, 0.3634, -5.48 points, -9.66 points); the duration contrast as a retained secondary finding (1.727, 1.909, 1.225, 125 against 102 months, 21 against 11 months); the 40th-percentile time-to-completion statistic; the 180-day duration origin; and every claim resting on the Freddie loan-level sample (181,514, 145,112, 5,350,000).

- D-Group 3 in full, the within-country finance claim: the 6.637-fold fall read as a conduct-regulation statement (169.78, 25.58, 93.85, 108.53); the compression ratio Q(2024) = 7.674 [7.313, 8.059] and the sixteen-year Q table (6.454); the robustness suite offered as residual support (4.281, 5.600, 4.148, 12.960, 3.957, 5.774, 34.168); the 6,720-cell least-favourable cut (107,520, 1.647, 1.650, 2.512, 0.297); the exculpatory reading of the 2016 boundary move (-0.978, -0.487); the conversion rate as a regulatory variable; and the old target ladder and title.

- D21 reaffirmed and strengthened: rho_stable = 3.62 as a restricted headline, in any form, including as a weakened, illustrative or bracketed value. Sweep targets 3.6175, 3.62, 3.1941, 3.5962, 3.3739. C22, which was meant to license this prohibition, is untested, and the prohibition now rests on C12 and C17 instead.

- D22 reaffirmed: the mechanical band each uninformative interval would have carried, and 'COLLAPSES' as a verdict on the real published panel.

- C4, the tiling identity as a finding. Overturned at M4 and, by the register's own terms, dropped from the claim list entirely rather than weakened. Sweep targets: 'tiling identity', 'log residual of 0.0', 1e-9 quoted as evidence that the panel was held fixed.

- C5, the claim that the workbook dates the second-charge reclassification one quarter earlier than the Mortgage Credit Directive implementation date of 21 March 2016. Overturned at M5: the workbook's quarter-labelling convention could not be established mechanically and 21 March 2016 lies inside calendar 2016Q1. The 2016Q1 note rows may still be quoted as the publisher's own dating; the 'one quarter earlier than the statute' reading may not.

- C8, the documented 2016 move as a material differential level shift. Overturned at M8 and confirmed by independent recomputation: once the publisher's other documented quarters are modelled as breaks, the differential is 0.2649 at 2016Q1 and 0.0739 at 2016Q2, both below the registered 0.35 materiality trigger. Sweep targets -0.5182, -0.46868, [-0.6899, -0.3466], [-0.7014, -0.2359], and any sentence asserting that the documented move is visible in the data as a material differential shift.

- C21, the motivating demonstration's provenance and non-tunedness. Overturned at M21: no disclosed magnitude prior exists in SPEC.md or STAGE0.md, and only 12 of 60 grid cells land inside 2.6 to 3.9. Sweep targets 'the range the original specification predicted', 'the prior the original specification disclosed', '2.6 to 3.9', 'between 2.6 and 3.9'. Control A's rho_full = 2.9767 may be retained only as a synthetic illustration with no prior attached.

- C24, the single sentence the MLAR evidence licenses. Overturned at M24. Sweep targets: the word 'single' applied to a licensed sentence, and the 'neither reading is licensed' framing in every form, since both of its limbs are untested.

- C28, that documentation-first and break-search segmentation produce different verdicts. Overturned at M28: both rules return UNDERPOWERED on the only real panel. Only the arithmetic clause, that the dates differ, may be stated, and it must be labelled as carrying no consequence for the verdict.

- C30, C31, C32 and C33, the entire second full application and everything it implied: that the Central Bank of Ireland series admits the same estimand; that the publisher's documentation dates the contaminating moves to a quarter; the Irish panel's verdict, segment contrasts, bridge, tiling residual, dispersion, floors and control verdicts; and the claim that at least one series exercises a terminal state the primary series does not. Sweep targets: 'second application', 'Banks against Non-Banks', 'the Irish panel', UNDECIDABLE as an exercised state, any Irish rho, and any statement that the demonstration set contains more than one real series.

- C34, that overdispersion far above Poisson is the rule in published possession and foreclosure count series. Overturned at M34: the panel median of the most favourable defensible dispersion estimate is 1.5959, below the registered trigger of 5. Sweep targets: 'far above Poisson as a rule', 'systematically overconfident', and any panel-level dispersion claim. The 245-of-245 width-floor result may be reported only in the restated form given in the notes.

- C36, that protocol v2 section 2 was violated when R2-A3 was recorded admissible with a failed claim-TRUE control. Overturned at M36, classification NEITHER: protocol v2 contains no claim-TRUE requirement and R2-A3's own register registered none. Sweep targets: 'which protocol v2 section 2 does not permit', 'breach of protocol', and any framing of the reflexive section as a finding that a rule was broken rather than a proposal to add one.

- The 246-series framing itself. Only 245 series were computed; the share 0.9959 is a computed numerator over an uncomputed denominator and must not appear. Sweep target: '246 series', '245 of 246', 0.9959.

## Adjudicator reasoning

Admissibility. The register's gate is CONTROL-FALSE returns OVERTURNED and CONTROL-TRUE returns SURVIVES. Nine attacks fail it and I confirm all nine: M9 and M29 on the claim-false side, M10, M11, M19, M20, M22, M23 and M25 on the claim-true side. Their claims are untested, not true. Twenty-eight are admissible: 13 SURVIVES, 3 WEAKENED, 11 OVERTURNED, 1 VOID. I checked each verdict against the registered threshold and every one is read correctly; the tightest are M14 (52.30 against a weakening trigger of 50) and M15 (19.59 against an overturning trigger of 18.13).

Recomputation. Working from the published workbook, sha256 confirmed, and rebuilding the panel independently of the pipeline: all eight possession and eight arrears cells match exactly; rho_full 5.696531, rho_pre 1.687458, rho_post 1.684499, rho_bridge 2.004041, k = 16/13, rho_stable 3.617469, sum of inverse counts 0.001456372, SE 0.786019, MDE80 9.046915, allowance 18.1315, interval [0.7751, 16.8836], ratio 21.78, all reproduce. Dispersion reproduces exactly at 280.05281 and 292.76921 by an independently written Poisson IRLS, as do the subwindow values 152.7853 and 60.8009. The moved population reproduces at +20,414.5 and -9,748.75.

Level shifts. Reproduced exactly at -0.51418, -0.49086, -0.42710 and -0.46868. The adjudicated -0.51822 with [-0.6899, -0.3466] reproduces only under break set {2014Q2, 2016Q1, 2020Q1}; the run's B2 uses a different, equally defensible set. The B3 figures that drive M8's overturn, -0.26491 and -0.07387, reproduce exactly on the register's specified set, though the JSON records the wrong break list beside them. Separately, the register states the difference standard error as sqrt(se_R^2 + se_N^2) while the code reports the HAC error of the differenced regression, which is two to three times smaller because the books correlate at 0.92. Under the register's stated formula the adjudicated interval includes zero. C8 falls either way.

Screening panel. I rebuilt H_screen from source for twelve series across all five publishers; ten agree closely, one differs by 7 per cent on a 26-quarter court series, and the Irish non-banks aggregation is not recoverable from the file. The screen does discriminate: on the claim-false panel of ten pure-Poisson series the same code path returns 18.03 to 29.42, all passing. So the uniform failure is a finding, not a dead statistic. But it must be reported honestly: the threshold requires equal endpoint annual totals of about 303, and for 222 of 245 series a perfectly Poisson series of that published size would still fail. Only 23 series could have returned the other answer, and all 23 fail on dispersion.

Publishable. False for the Journal of Official Statistics. The SPEC's own risk 2 registered this outcome: both the second application and the panel's headline claim failed, so the ladder is walked down rather than the claims walked up.

## Defects found on independent recomputation, and what the paper would need

DISAGREEMENTS AND DEFECTS FOUND ON RECOMPUTATION.

1. B3 break set mis-recorded. The JSON prints B3 as five quarters including 2015Q2, which is not in the M6 enumeration. The recorded numbers (-0.26491 [-0.27308, -0.25675] and -0.07387 [-0.17968, 0.03195]) reproduce exactly on the register-specified set, the registered three plus all nine M6 quarters inside the span. Computation right, provenance field wrong. Fix the field before any level-shift number is printed.

2. Methods against code mismatch, protocol v2's third mechanical rule. Register section 2.3 states the difference standard error as sqrt(se_R^2 + se_N^2); meascore.py level_shift() reports the HAC error of the differenced regression instead. With residual correlations of 0.92 to 0.94 the two differ by a factor of 2.5 to 3.4. Under the register's own stated formula the adjudicated C8 interval at 2016Q1 becomes [-1.1227, 0.0863] and includes zero.

3. The C8 discrepancy the SCRIBE flagged is a break-set definition difference, not an arithmetic error. Every candidate value reproduces. The manuscript must name the break set beside every level shift.

4. Section 3.3 fired on a collection gap, not an established documentation failure. M31's chronology entries carry empty quotation strings and the recorded trigger is that no publisher documentation is on disk and no download was made. The SPEC's branch is 'the dates cannot be established from the publisher's own published documentation'. The paper must say the second application was not attempted, not that the publisher could not date its own moves. This is repairable at G1 and is the single cheapest route back to the intended paper.

5. Panel denominator. M34 reports 245 of 246 with a share of 0.9959; 245 were computed and one was not. The correct statement is 245 of 245 computed, one series not computed. That row still carries a phi_screen of 0.27732 with null outcomes.

6. Two statistics share one name. The panel's H_screen column is at phi_screen; M35 ranks on H at phi_min_grid. For the regulated book these are 0.041911 and 0.293119. Both are correct under their own registered computations and must never appear in the same table without labels.

7. Control substitutions without amendment. M4, M27 and M28 had their claim-FALSE constructions replaced; the register requires an appended amendment and the amendment log says None. M4 and M28 returned OVERTURNED, so nothing is certified on a substituted control. M27 returned SURVIVES, so its substitution matters: its deviation note also misdescribes what was built, claiming H_screen at or above 1 with a realised failure, while the recorded control has H_screen 0.435 and 0.550 predicting failure against realised passes. The control still discharges its function, but the note must be corrected.

8. Manuscript wording. The SPEC says the floor fails 'by a factor of about four on MDE'; the measured factor is 5.166 (9.046915 over 1.7514).

9. M12's block bootstrap returns SE 0.2833, implying MDE80 of 2.21 rather than 9.05. The registered weakening band is keyed to the annual-grain estimate only, so SURVIVES is correct, but the manuscript should print the bootstrap value beside the analytic one.

10. Untested is not neutral for C19 and C20. Their claim-true controls failed because the procedure returned SURVIVES on a true-by-construction panel at only 15 of 21 seeds and showed the event floor at 16 of 21. The reachability content is certified through C26; the reliability content is not.

11. Similarly C11 and C23. Under a bridge-estimated dispersion the bridge interval is [1.7276, 2.3248] and all three reclassification conditions fire. The paper cannot assert the bridge is undecided and cannot assert withdrawal is unlicensed.

WHAT IT WOULD NEED FOR THE JOURNAL OF OFFICIAL STATISTICS. Retrieve the second publisher's documentation and run M30 to M33 as designed, since the deletion was caused by a missing download rather than a demonstrated property; re-register and re-run the nine inadmissible attacks with two-sided controls that can actually be built, the M29 thin construction in particular; either obtain one real series returning a different terminal state or reframe explicitly around C33's failure; strike C4, C5, C8, C21, C24, C28, C34 and C36 from the claim list; restate C6 as 'at least nine'; and repair the level-shift standard error before any C8-adjacent number is used again. Failing those, the certified list supports a short, honest note for the Statistical Journal of the IAOS or Data and Policy, which is the fallback the SPEC's own risk 2 registered in advance.
