# UK-37 adversarial protocol v2, round two: ANALYST run report

Run 2026-07-31 by the ANALYST on the register at attacks/ATTACK-REGISTER-R2.md, which was written blind by the ADVERSARY and is not editable. Code: code/v2r2/. Shared venv, SEED=0, no network, no new downloads. Machine-readable results: attacks/v2r2_results.json; per-attack detail and full logs: attacks/v2r2_intermediate/.

## Headline

| attack | control (claim FALSE) | control (claim TRUE) | adjudicating statistic | value | verdict |
|---|---|---|---|---|---|
| R2-A1 | OVERTURNED | SURVIVES | rho_adj at the register's own segment intensity ratio k = 3 | 3.4497 | SURVIVES |
| R2-A2 | OVERTURNED | SURVIVES | minimum rho over the three denominator depths | 6.3614 | SURVIVES |
| R2-A3 | OVERTURNED (literal), OVERTURNED (mirror) | OVERTURNED | pre-MCD rho; differential level shift at 2016Q2 | 1.6875; -0.4687 | OVERTURNED |
| R2-A4 | OVERTURNED (literal), OVERTURNED (calibrated) | SURVIVES | calibrated minimum over the derived cut set | 1.3505 | OVERTURNED |
| R2-A5 | OVERTURNED | WEAKENED | rho_bound at the 90th percentile | 2.5251 | SURVIVES |

Tally: 2 OVERTURNED, 3 SURVIVES.

Every attack fired on its claim-FALSE positive control, so all five real results are admissible under protocol v2 section 2. Two attacks fail their claim-TRUE two-sided control, which is reported in full below and is a statement about those attacks rather than about the claim.

## The estimand as the register fixes it

I_b,y = P_b,y / A_b,y, P the four-quarter sum of MLAR item 29 new possessions, A the four-quarter mean of MLAR item 5 arrears cases, C_b = I_b,2009 / I_b,term, rho = C_R / C_N. The terminal year is the latest complete calendar year in the panel; 2025Q4 is present and complete for both books on every item used, so term = 2025 and the headline rho is 5.6965 with a 95 per cent Poisson bootstrap interval of 5.4454 to 5.9680. Reproducing the pipeline exactly: regulated 36978 possessions over 217796.5 arrears cases in 2009 against 4940 over 135745.8 in 2025; non-regulated 15985 over 170320.0 against 4478 over 39076.8.

## R2-A1  Composition inside the non-regulated book

Verdict SURVIVES. Controls: claim-FALSE construction returns OVERTURNED with rho_adj 1.0000 against an apparently confirming headline of 5.5714; claim-TRUE construction returns SURVIVES with rho_adj 3.0000. Both controls behave as registered.

Field probe. The register's PRIMARY source for steps 2 and 3, a within-book buy-to-let or second-charge split at the arrears and possession grain, does not exist. Walking every sheet of the workbook finds 16 product-labelled rows, all of them in tables 1.32 (nature of loan), 1.33 (purpose of loan), 2.2 (characteristics of new lending) or the prose Notes sheet, and 0 of them inside an arrears-in-detail table. The fallback share path is therefore in force and is taken from MLAR itself: table 1.33 'Buy to let' per cent of balances outstanding, section A item 16 for the regulated book and section B item 13 for the non-regulated book.

The share path is the confound in one line. Buy-to-let is 38.4 per cent of the non-regulated book's balances in 2009 and 95.5 per cent in 2025; on the regulated book it moves from 0.32 to 0.14 per cent. The non-regulated book is not the same asset class at the two ends of the window and the register is right about that.

Decomposition, at the register's own segment intensity ratio k = 3 (I_buy-to-let over I_other, the value its positive control fixes):

| quantity | regulated | non-regulated |
|---|---|---|
| C (unadjusted) | 4.6654 | 0.8190 |
| between term, log points | -0.0036 | 0.4980 |
| C within, composition held fixed | 4.6486 | 1.3475 |

rho_adj = 3.4497 with an interval of 3.2976 to 3.6141, above the 2.20 SURVIVES floor. The register's equivalent clause, OVERTURNED if C_N_within is at least 1.80, does not fire: C_N_within is 1.3475. Composition does explain a real part of the non-regulated book's apparent episode parity, since holding it fixed turns a compression factor of 0.8190 into 1.3475, that is from mild expansion into mild compression, but not enough to close the gap.

Sensitivity that must travel with the result. The whole k curve is printed in the JSON. rho_adj stays above 2.20 out to k = 20 (2.3896), but the register's second, equivalent OVERTURNED clause is reached earlier: C_N_within crosses 1.80 at k = 11.84. The two clauses therefore disagree for k above about twelve, and a defender and an attacker will each pick their clause. At the adjudicated k = 3 neither fires. As k tends to infinity C_N_within tends to 2.0356, so the confound is bounded and cannot be made arbitrarily large.

## R2-A2  The balance-based arrears denominator and its drift

Verdict SURVIVES. Controls: claim-FALSE construction returns OVERTURNED (headline depth gives rho 3.0000, the deep depth gives 1.0000); claim-TRUE construction returns SURVIVES with a deep-depth rho of 3.0000. Both behave as registered.

MLAR publishes the five severity bands separately for each book, so the primary arm is identified and the register's feared UNDECIDABLE outcome does not arise.

| denominator depth | C regulated | C non-regulated | rho | 95 per cent interval | smallest possession cell |
|---|---|---|---|---|---|
| at least 1.5 per cent | 4.8666 | 0.7650 | 6.3614 | 6.0723 to 6.6601 | 4478 |
| at least 5 per cent | 10.3851 | 0.9464 | 10.9727 | 10.4530 to 11.4946 | 4478 |
| at least 7.5 per cent | 19.3409 | 1.0813 | 17.8860 | 17.0177 to 18.8074 | 4478 |

The minimum over the three depths is 6.3614 at the ge1.5 depth, above the 2.20 floor, so the attack returns SURVIVES. Going deeper strengthens rather than weakens the contrast: at the at-least-7.5-per-cent depth the regulated book's compression factor is 19.3409 against 1.0813 on the non-regulated book. No cell has fewer than 50 possessions, so the Poisson rule in binding rule 2 is not in force anywhere in this attack.

MANDATORY ABSTRACT CAVEAT, TRIGGERED. The registered caveat threshold is |log(D_R / D_N)| above 0.22 and the measured value is 1.0338. The share of at-least-7.5-per-cent cases among all at-least-1.5-per-cent cases rises from 0.1075 to 0.4272 on the regulated book, a factor of 3.9742, against 0.2968 to 0.4195, a factor of 1.4135, on the non-regulated book. The two books' severity mixes did not drift alike, and the register requires that to be carried into the abstract whatever the verdict. The direction is unfavourable to the rival story rather than to the claim: the regulated book's arrears stock became far deeper while its possession rate fell.

Rate mechanism. MLAR carries its own average interest rate on each book (table 1.22 item 16), so the Bank Rate fallback was not needed and is reported beside it. Regressing the quarterly log change in arrears cases on the log change in that rate, book-interacted, with book fixed effects and Newey-West standard errors at four lags over 152 book-quarters, the interaction is 0.0852 with a 95 per cent interval of -0.2962 to 0.4666, which includes zero. On the Bank Rate plus one percentage point fallback the interaction is 0.0631 with an interval of -0.0125 to 0.1387, also including zero. The differential rate mechanism the confound needs is not visible in the denominator.

## R2-A3  The perimeter moved, so the same loan changes book

Verdict OVERTURNED. This is the attack that lands.

Controls. The register's literal construction, second charge relabelled out of the non-regulated book into the regulated book, returns OVERTURNED. It does not reproduce the apparently confirming headline the register expects, because moving a high-intensity segment INTO the regulated book pushes the headline the other way: the headline on that construction is 0.6781. A mirror construction with the same magnitudes in the opposite direction, added and labelled as an addition, does manufacture an apparent confirmation of 1.7981 and the attack still returns OVERTURNED, via a pre-MCD sub-window rho of 1.0000 and a differential level shift of -0.5653 log points. The claim-TRUE two-sided control returns OVERTURNED and therefore FAILS: the level-shift arm fires on a construction carrying a genuine threefold regulated compression, because the relabelling step is present there too. That is a documented weakness of the arm, which the register itself anticipates when it calls the 2016Q2 test a joint test.

Step 1, documentation. The three statutory dates are printed from documentation and the workbook's own notes were searched for dated reporting-instruction changes; the following were found and are in the JSON: the Notes sheet stating that most second-charge loans sat in the non-regulated category up to 2015Q4 and are included in the regulated section from 2016Q1, balances moved between books at one institution for 2019Q4 and 2020Q1, a regulated to non-regulated buy-to-let reclassification at one institution affecting series from 2015Q1, a 2020Q2 reclassification of loans with an extra drawing facility, a 2024Q3 revision, and a 2025Q2 reclassification of arrears cases as possessions in tables 1.6 and 1.7.

Step 2, level shift. Breaks at 2014Q2, 2016Q2, 2020Q1, fitted per book on 77 common quarters with Newey-West standard errors at four lags. The registered break is 2016Q2. gamma is -0.7690 on the regulated book and -0.3003 on the non-regulated book, and the difference is -0.4687 with a 95 per cent interval of -0.7014 to -0.2359. The registered OVERTURNED clause is |difference| above 0.35 with an interval excluding zero, and both parts hold. Placing the break instead at 2016Q1, the quarter MLAR's own notes date the reclassification to, gives a difference of -0.5182 with an interval of -0.6899 to -0.3466, so the finding is not an artefact of which of the two quarters is used.

The raw discontinuity is visible without any regression. At 2016Q1 the regulated book's arrears count jumps from a four-quarter mean of 125,754 to 141,585, a factor of 1.126, while its balances move by a factor of only 1.022; the non-regulated book's arrears count falls by a factor of 0.746 on balances that move by 1.020. Roughly twenty thousand arrears cases changed book in one quarter for a reason that has nothing to do with lender conduct, and the denominator of the claim's statistic changed with them.

Two caveats on the sign and on the standard error, both of which cut in the claim's favour and neither of which changes the verdict, because the registered clause is two-sided and names the interval on the difference. First, the sign is the opposite of the mechanical relabelling story: second charge moved into the regulated book, which should have raised the regulated book's possession intensity, and the estimated regulated shift is negative. Second, the interval on the difference is computed by fitting the same regression to the differenced left hand side, which is the correct Newey-West interval for a difference of two coefficients estimated on identical regressors. The two books' residuals are correlated at 0.922, so the interval that would follow from combining the two marginal standard errors as if the books were independent is much wider, -1.0685 to 0.1312, and would include zero. That choice is the single most consequential implementation decision in this arm and it is recorded here rather than buried.

Step 3, sub-windows. On 2009 to 2015, entirely pre-MCD, rho is 1.6875 with an interval of 1.6141 to 1.7626. On 2017 to 2025, entirely post-MCD, rho is 1.8496 with an interval of 1.7370 to 1.9666. Both sit in the WEAKENED band. The register's escape clause for the pre-MCD arm does not apply: the minimum detectable rho at 80 per cent power is 1.0653 on the pre-MCD window and 1.0918 on the post-MCD window, both far below 2.2, so neither arm is uninformative and neither can be set aside for lack of sample. Neither sub-window on its own reaches the SURVIVES floor. The headline of 5.6965 is therefore substantially a straddling-window number: it is larger than the compression measured inside either regime taken alone.

Step 4, maximal second-charge reallocation. MLAR carries no second-charge rows, and the register's named FLA fallback is not obtainable offline, so the second-charge population is sized from the MLAR-documented 2016Q1 discontinuity itself under five counterfactual estimators, the largest of which implies 17.33 per cent of the regulated arrears book. Moving that population to the non-regulated book in the terminal year with none of its possessions, which is the direction least favourable to the claim, gives rho 2.9396, above the 1.50 OVERTURNED trigger and above the 2.20 floor. The reallocated fraction at which rho first falls below 1.50 is 0.39, that is, 39 per cent of the whole regulated arrears book would have to be second charge with no possessions at all. This arm does not fire.

Verdict logic. pre-MCD sub-window rho in [1.50, 2.20); differential level shift at 2016Q2 exceeds 0.35 log points with an interval excluding zero; post-MCD sub-window rho below 2.20. The OVERTURNED trigger is the level-shift clause; the two sub-window clauses independently withhold SURVIVES.

## R2-A4  A few quarters and a few lenders

Verdict OVERTURNED on the register's literal definition of the calibrated minimum, and this is the arm where the register is internally ambiguous. All three readings are reported below and the ADJUDICATOR should see all three.

Controls. The literal construction, one base-year quarter of the regulated book at 3.2 times the normal possession count, returns OVERTURNED. It does not reproduce the register's stated headline of 3.2 or its stated 69 per cent swing, because one quarter at 3.2 times inside a four-quarter year multiplies the year by 1.55, not by 3.2: the headline it produces is 1.5500 and the swing is 0.3548. A calibrated variant with the artefact quarter at 9.8 times, which does reproduce the register's stated headline of 3.2000 and its stated swing of 0.6875, is added and returns OVERTURNED as well. The claim-TRUE control returns SURVIVES with a calibrated minimum of 2.6291, so this attack passes its two-sided control.

Step 1, the candidate set, derived and not listed. The script imports the pipeline's own ast-based discovery in 12_within_perimeter.py, which finds 6,720 non-year cells over 10 dimensions parsed out of the pipeline sources, and then adds the dimensions the register names, each read off a parsed literal or off the panel index rather than typed out: instrument sheet, possession numerator item, denominator depth over the published bands, annualisation and stock convention, base year, terminal year, and inclusion or exclusion of each individual quarter. That gives 491,400 cells.

Step 2, leave-one-quarter-out at the registered anchors. Over 77 quarters the minimum rho is 5.5429 at 2025Q1 and the largest relative swing is 0.0314 at 2009Q3, far below the registered 0.40 trigger. No single quarter carries this result.

Step 3, anchor matrix. Over base years 2008 to 2012 and terminal years 2021 to 2025 the minimum is 3.5882 at base 2012 and terminal 2022, and every one of the twenty-five cells is above 3.5. The full matrix is in the JSON.

Step 4, moratorium. Neither anchor year overlaps 2020Q1 to 2021Q2, so rho at the registered anchors is unchanged at 5.6965; with those six quarters removed the anchor-matrix minimum is 3.5882. The registered trigger, rho below 1.50 excluding the moratorium, does not fire.

Step 5, entity concentration. This is a BOUND and not a test, and the untestable part is stated as a limitation rather than reported as a passed check: MLAR is aggregated across firms, so a genuinely concentrated non-regulated book cannot be excluded from these data at all. What can be computed: the negative-binomial dispersion of quarterly possessions is 0.8148 raw and 0.0395 once detrended by a trailing four-quarter median on the regulated book, against 0.5222 and 0.0262 on the non-regulated book, so almost all of the raw overdispersion is trend rather than lumpiness. Attributing the largest single-quarter non-regulated excess over its trailing four-quarter median to one entity in each anchor year and removing it moves rho from 5.6965 to 5.7535, that is, upward.

Steps 1 and 6, the minimum and its calibration. The observed minimum over the 491,400 derived cells is 1.5546, and the winning cut is printed beside it: {'sheet': '1.6', 'num': 'poss30', 'depth': 'accounts35', 'conv': 'Q2', 'drop_quarter': '2022Q1', 'base_year': 2012, 'term_year': 2022, 'rho': 1.5546410148835097}. Under 2,000 Poisson bootstrap draws at SEED=0, redrawing possessions and every published band count, the distribution of that minimum has a 5th percentile of 1.3505, a median of 1.5308 and a 95th percentile of 1.6944.

| reading of 'the calibrated minimum' | value | verdict it implies |
|---|---|---|
| 5th percentile of the bootstrap minima, the phrase the register uses last | 1.3505 | OVERTURNED |
| the observed minimum itself | 1.5546 | WEAKENED |
| the observed minimum corrected for the downward bias the register says the calibration exists to remove | 5.7204 | SURVIVES |

The register says both 'because the minimum of many noisy ratios is downward-biased, calibrate the minimum' and 'apply the falsification condition to the calibrated minimum against the 5th percentile of bootstrap minima'. Those two sentences point at different numbers and at different verdicts. The ANALYST is not permitted to soften a falsification condition, so the verdict recorded is the one implied by the literal operational sentence, the 5th percentile, which is also the reading least favourable to the claim: OVERTURNED. The ADJUDICATOR is entitled to the other two rows and they are printed here rather than left in a log.

Substantively, the observed minimum of 1.5546 is reached at a single extreme corner of the space: the securitised-only instrument, the possession-sales numerator rather than new possessions, the whole loan book rather than the arrears stock as the denominator, a single-quarter stock convention, one quarter deleted, and the shortest available base-to-terminal pair. Every one of those dimensions is one the pipeline itself varies, so under protocol rule 1 the cell is admissible and cannot be argued away.

## R2-A5  Securitisation, portfolio sales and servicing

Verdict SURVIVES. Controls: the claim-FALSE construction, in which the regulated book sells 55 per cent of its arrears cases off the reported perimeter selected on intensity, produces an apparent headline of 2.6316 with no conduct change anywhere, and the attack returns OVERTURNED with rho_bound 1.3870. The claim-TRUE construction returns WEAKENED with rho_bound 1.6474 and therefore FAILS its two-sided requirement: at the registered 90th percentile the bound over-corrects when a genuine compression is present, because it re-adds the shed cases at a base-era intensity that a genuine conduct compression would itself have reduced. The bound is conservative in the claim's disfavour, which is the right direction for an attack but means a SURVIVES here is a strong result and a WEAKENED here would have been weak evidence.

Step 1 and 2, perimeters. The register's feared failure mode does not arise: MLAR publishes the whole arrears-in-detail table three times, unsecuritised (1.4), securitised (1.6) and both (1.7), at the same grain and by book.

| perimeter | table | rho | 95 per cent interval | C regulated | C non-regulated |
|---|---|---|---|---|---|
| unsecuritised only | 1.4 | 6.8793 | 6.4951 to 7.2927 | 3.9281 | 0.5710 |
| unsecuritised plus securitised (headline) | 1.7 | 5.6965 | 5.4454 to 5.9680 | 4.6654 | 0.8190 |
| securitised only | 1.6 | 3.9940 | 3.6828 to 4.3284 | 6.5571 | 1.6417 |

No perimeter falls below 1.50 and none falls below the bound, so neither of the two perimeter clauses fires.

Step 3, attrition. On the arrears-case flow identity with a cure and redemption rate assumed common across the books at 0.0940 a quarter, which is the assumption the register names as most favourable to the claim, cumulative unexplained exit over 2009 to 2025 is 110,225 arrears cases on the regulated book against 63,691 on the non-regulated book, so X is 1.7306. That is below the registered trigger of 2.0, and in any case the compound clause also requires the securitised-only perimeter rho to be below 1.50, which it is not.

Step 4, the adjudicating bound. Cumulative arrears cases that left the reported regulated book: 110,225, against a 2025 reported regulated arrears stock of 135,746. Re-adding all of them to the terminal year at the 90th percentile of the observed book-quarter intensity distribution (0.1384 per arrears case per year, from 154 book-quarters) gives rho_bound 2.5251, above the 2.20 floor. The whole percentile curve is printed in the JSON and in the log; rho_bound is 3.9289 at the median, 2.2933 at the 95th percentile and 1.9289 at the 99th, and there is no percentile at which it falls to 1.50: assuming every shed case carried the highest possession intensity any book-quarter in the panel ever recorded, 0.2132 a year, still leaves the bound at 1.7928, above the OVERTURNED trigger.

Step 5, external enumerator. MoJ England and Wales mortgage possession actions cannot be shed by a portfolio sale. Claims fall from 93,533 in 2009 to 23,946 in 2025 and repossessions from 32,457 to 4,646. Repossessions per claim move from 0.3470 to 0.1940, a compression of 1.7885, and claims per MLAR regulated arrears case compress by 2.4345. The registered WEAKENED trigger is a MoJ compression below 1.30 while the MLAR regulated book exceeds 2.20; the MoJ figure is 1.7885, above 1.30, so it does not fire. The two enumerators are not in conflict, but they are not the same size either: the court funnel compresses by about 1.8 while the MLAR regulated book compresses by 4.6654, and most of the difference sits in the earlier stage, where claims per arrears case compress by 2.4345.

## Implementation deviations, in full

- R2-A1 step 2 and 3, primary source absent. MLAR carries no within-book buy-to-let or second-charge split at the arrears and possession grain; the probe that establishes this walks every sheet and is in the JSON. The register's fallback share path names Bank of England or UK Finance buy-to-let stock over an MLAR denominator; MLAR table 1.33 publishes the buy-to-let share of each book's own balances directly, which is the same ratio on a strictly better matched perimeter and needs no external series, so it was used.
- R2-A1 step 3, segment intensities. The register's fallback for segment-level intensities is a UK Finance owner-occupier and buy-to-let arrears and possessions series. It is not on disk and is not obtainable without a network pull, so the segment intensity RATIO k = I_buy-to-let / I_other is carried as a parameter and adjudicated at k = 3, the value the register's own positive control fixes. The whole k curve and both crossing values of k are reported. Under the two-segment model this is algebraically the registered shift-share decomposition, with within = dlog I minus dlog(1 + (k-1)s) and between the second term.
- R2-A1, a sup-over-k reading was considered and rejected. Taking the least-favourable k over an unbounded range would be more adversarial but destroys real signal: on the register's own claim-TRUE control it drives rho_adj to zero and returns OVERTURNED on a construction where the claim holds. The two-sided control exists to detect exactly that, so the point value the register itself supplies was used and the curve reported.
- R2-A3 step 2, interval on the differential level shift. The register specifies per-book regressions and a difference, but not how to interval the difference. It is computed by fitting the same regression to the difference of the two left hand sides, which is the correct Newey-West interval for a difference of coefficients on identical regressors. Combining the two marginal standard errors as if the books were independent, which ignores a residual correlation of 0.922, gives a much wider interval that includes zero and would stop the clause from firing. Both are printed.
- R2-A3 step 4, second-charge source. MLAR carries no second-charge rows and the register's FLA fallback is not obtainable offline, so the second-charge population is sized from the MLAR-documented 2016Q1 reclassification discontinuity under five counterfactual estimators, with the largest taken. The reallocation is run in the direction least favourable to the claim, moving cases and no possessions, and the full sweep and crossing fraction are reported.
- R2-A3 control, direction. The register's literal control construction moves the high-intensity second-charge segment into the regulated book, which is what MLAR documents but which pushes the headline down rather than up, so it does not produce the apparently confirming headline the register expects. It was run literally and a mirror-image construction was ADDED, never substituted, to supply the apparent confirmation. Both return OVERTURNED.
- R2-A4 step 1, base and terminal ranges in the derived cut set. The register's step 1 says base year and terminal year 'over the observed years' and its step 3 fixes base 2008 to 2012 and terminal 2021 to term. The unrestricted product includes adjacent-year pairs, which are a different estimand rather than a definitional cut, and on the register's own claim-TRUE control it drives the minimum to about 1.07 and returns OVERTURNED where the claim holds. The step 3 ranges were therefore used for the adjudicating cut set, and pairs are restricted to terminal after base.
- R2-A4 step 6, what 'the calibrated minimum' means. The register gives two incompatible definitions in adjacent sentences. The literal operational sentence, the 5th percentile of the bootstrap minima, is used for the verdict because it is the last thing the register says and the least favourable to the claim. All three readings and the verdicts they imply are tabulated above.
- R2-A4 control, magnitude. One quarter at 3.2 times the normal possession count multiplies a four-quarter year by 1.55, so the register's own stated headline of 3.2 and swing of 69 per cent are not what its construction produces. The literal construction was run, and a variant with the artefact at 9.8 times, which does reproduce the stated headline and swing, was added. Both return OVERTURNED.
- R2-A5 step 2, on-balance-sheet against unsecuritised. MLAR's split at the arrears and possession grain is unsecuritised against securitised, not on against off balance sheet; table 1.11 carries on and off balance sheet for balances only. Table 1.4 (unsecuritised) is therefore used as the on-balance-sheet-only perimeter, and the 1.11 balances split is reported beside it.
- R2-A5 step 3, new lending in accounts. MLAR publishes new lending in pounds, not in accounts, so the account decomposition converts gross advances at the book's own average balance per account and is reported as an approximation. The adjudicating bound in step 4 does not use it: it runs on the arrears-case flow identity, where MLAR publishes both the entry flow (item 1) and the stock (item 5).
- R2-A5 control, internal inconsistency in the register. The register's claim-FALSE construction states a sold-segment intensity of 0.090, a retained intensity of 0.019 and a measured compression of 2.6 on a book whose true intensity is 0.050. Those four numbers cannot all hold. The retained intensity and the measured compression, which are mutually consistent, were reproduced and the sold-segment intensity was solved from the mixture.
- Poisson rule. Binding rule 2 attaches exact Poisson intervals where a cell has fewer than 50 possessions and forces the worse verdict where the interval spans the governing threshold. No cell in any reported ratio on real data has fewer than 50 possessions, the smallest being 1,418 on the securitised-only regulated terminal cell, so the rule is nowhere in force and no verdict was moved by it.

## What the ADJUDICATOR is being handed

Three attacks return SURVIVES and two return OVERTURNED. The two that overturn do not question the size of the movement in the data; they question what the movement is a movement in. R2-A3 shows that the two books did not hold the same populations across the window, that roughly twenty thousand arrears cases changed book in one quarter by reclassification, that the differential level shift at that boundary exceeds the registered threshold with an interval excluding zero, and that neither the pre-MCD nor the post-MCD sub-window on its own reaches the SURVIVES floor: 1.6875 and 1.8496 against a straddling headline of 5.6965. R2-A4 shows that over a candidate space derived from the pipeline's own source the minimum is 1.5546, and that its noise-calibrated 5th percentile is 1.3505, below the OVERTURNED trigger, although two other defensible readings of the register's own calibration sentence give WEAKENED and SURVIVES.

Nothing here adjudicates anything outside the England and Wales perimeter contrast. The register says so and it is repeated here.

