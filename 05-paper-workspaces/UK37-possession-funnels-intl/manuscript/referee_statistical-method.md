# Referee report

**Manuscript:** A Published Contrast That Cannot Be Read: Dispersion Rather Than Thin Counts in an Official Arrears and Possessions Table, and a Documentation-First Restriction Procedure

**For:** Statistical Journal of the IAOS

**Referee background:** count-data modelling, design-based inference

**Recommendation: major revision**

---

## Summary and overall assessment

This is a measurement paper and it should be judged as one. It asks whether a published ratio can be read, answers no, and declines to substitute an answer of its own. That is a legitimate and, in this journal, an entirely normal submission. The discipline behind it is unusual: floors fixed before intervals are inspected, a verdict function with five reachable terminal states, controls that must pass before the procedure is admissible on real data, and a documented refusal to use a break the paper's own detection ladder cannot see. I read the results object and the certification record alongside the manuscript, and the numbers in the text reproduce.

My recommendation is major revision rather than minor for two reasons, and neither requires new data.

The first is that Section 4.2 generalises the paper's diagnosis using a panel whose own numbers show a different mechanism, and as written that section is not supportable. The second is that the paper leads with the least robust of the three variance estimates it possesses and buries the most robust one. The central verdict is more secure than the manuscript makes it look, and the framing that carries it is more fragile than the manuscript makes it look. Both are presentation and emphasis rather than analysis, but between them they change what a reader takes away, so they are not cosmetic.

I want to be explicit about what I am not asking for. I am not asking for an interpretive claim about conduct regulation, and I am not asking for the point estimate on the stable contrast to be promoted; the results object itself labels that quantity as not for reporting and the paper is right to leave it alone. Where I ask for more, it is for quantities the paper has already computed and has already had certified, and in two places I am asking the authors to make a claim stronger than they currently do, not weaker.

---

## Major points, ranked by how much they threaten the paper

### Major 1. Section 4.2 generalises a dispersion finding using a panel that fails on counts

This is the point that most threatens the paper, because it is the only place where the manuscript asserts something its own evidence contradicts.

The section is headed "The condition is not peculiar to one table", and it closes:

> "It is also, on the evidence assembled here, the constraint that decides: as section 3.7 records, it is the width floor and not the denominator floor that fails, and no series in the panel is rescued by the counts it carries."

The last clause is the problem. The screening panel's own record in the results object, at the M34 real block, says the following about the 245 computed series. The median of `phi_min_grid` across the panel is 1.59591, with quartiles 1.23592 and 2.51042. The median minimum endpoint-year total is 30 events, with quartiles 15 and 55. Of the 245, 222 have a minimum endpoint-year total below roughly 303, which is precisely the arithmetic condition for "unable to pass at any dispersion" at the screen's fixed carrying factor; the median of that subgroup is 27 events per endpoint year and its median `phi_min_grid` is 1.549845. And 100 of the 245 fail the procedure's own event floor of 25.

So for the typical panel series the dispersion is essentially Poisson and the binding constraint is the counts. That is the exact opposite of the MLAR diagnosis, which is fat counts and severe dispersion. The panel does not show that the MLAR condition is common; it shows that most published possession series are too small to carry a comparison at this resolution even under Poisson variance. Those are two different findings and the paper should not let the second stand in for the first, particularly when its title is "Dispersion Rather Than Thin Counts".

The composition compounds this. Of the 245 computed series, 209 are individual court-level series and 19 are Spanish regional high courts; only 13 are national grain. A panel of county courts with a median of 30 possessions a year is not evidence about whether national administrative ratio tables carry excess dispersion.

The certification anticipated part of this: the note on the 245-of-245 sentence records that the claim as a dispersion claim is OVERTURNED and that only the count form survives. The manuscript quotes the count form correctly. The defect is at the level of the paragraph rather than the sentence: certified sentences are composed into an uncertified inference by the section heading and the closing clause.

**What would fix it.** Retitle the section so that it does not assert generality of "the condition". Report the panel result for what the object supports: at the MLAR floor and the MLAR carrying factor, 245 of 245 computed published series fail the width floor, and for 222 of them the failure survives at Poisson dispersion, so for those the binding constraint is the counts and not the dispersion. Then say in one sentence that the panel therefore does not evidence the MLAR mechanism and is not offered as doing so, and that the transportable object is the screen rather than the diagnosis. Give the panel's composition, at 209 court-level, 19 regional, 13 national and 4 format rows, so a reader can see what the count is a count of. Add the median `phi_min_grid` of 1.59591; it is the single most informative number about the panel and it is currently absent.

### Major 2. The dispersion estimate is dominated by mean-model misfit, and the robustness statement made for it is far narrower than the paper's own grid

Section 3.4 says:

> "The result does not depend on which of the two admissible dispersion specifications is taken, at 280.05281 under the segment specification and 292.76921 under the literal one."

Those two specifications are both log-linear trends and differ by a single indicator for the post-bridge block. Reporting agreement between them is close to reporting that a number agrees with itself. The manuscript's own derived grid, at the M14 real block, runs from 52.30107 at `quarterly|included|period_fixed_effects|max_over_books` to 1262.22175 at `annual|excluded|linear|pooled`, a factor of twenty-four. Replacing the linear trend with year effects at the same grain and the same seasonal treatment divides the estimate by 5.36, from 280.05281 to 52.30107.

That is the signature of a mean function that does not fit, not of extra-Poisson noise in the ordinary sense. The regulated book falls from 36,978 possessions in 2009 to 4,620 in 2018 by the paper's own Table 1. No log-linear trend can track that path, and the Pearson chi-square is then measuring the residual of a mean model rather than the variability of the counts around a correct one. A referee who works with count data will reach this objection within a page, and the paper currently has no answer in the text even though it has a complete answer in the results object.

The manuscript mentions the grid at Section 2.5 as "the eighteen cells scored at `m14()`" and never prints a single value from it. A reader cannot discover from the paper that a defensible specification exists that divides the headline figure by five.

**What would fix it, and here the evidence is stronger than the prose.** Print the grid range in Section 2.5, ideally as a small table of the eighteen cells or at minimum as minimum, median and maximum. Say plainly that at the linear specifications the estimate is dominated by departure of the mean path from log-linearity, and that year effects absorb most of it. Then make the robustness claim on the minimum rather than on the pair: at the best-fitting admissible mean model the dispersion is 52.30107, the standard error of the log stable contrast is 0.339679 and the width floor still fails against 0.20. That claim is certified. M14 stands at SURVIVES with `H_realised_at_phi_min` of 0.346685, and the M16 minimum-standard-error cell records exactly 0.339679 at that dispersion cell. It is a materially stronger statement than the one now made, because it says the verdict holds at the most favourable defensible mean model rather than at two near-identical unfavourable ones. Section 3.5 already carries the 0.3397 figure but attributes it to the window space and labels the whole claim weakened; the dispersion-grid version of it is a separate and stronger fact, and the weakening applies to the window-space claim, not to the grid.

I would keep 280.05281 in the paper. I would stop letting it carry the abstract on its own.

### Major 3. The paper owns a block bootstrap and does not tell the reader it exists

This is the most valuable thing in the results object and it is invisible in the manuscript.

Section 3.4 says:

> "The governing interval on the stable contrast has an upper-to-lower bound ratio above 2.20 under every dispersion choice the register enumerates, at 21.78435, 517.33873, 3.03622 and 3.78687, so it cannot separate the ladder's thresholds of 1.50 and 2.20."

The four numbers are not four dispersion choices. The M22 real block names them: `registered` at a standard error of 0.786018, `phi_annual` at 1.594056, `block_bootstrap` at 0.28332, and `phi_min_grid` at 0.339678. The third is a moving-block bootstrap, at three-year blocks and 2,000 replications, on the annual log intensity difference, implemented at `code/meas/atk_a.py block_bootstrap_se()` and used again at M12, where the registered overturn condition was a bootstrap standard error at or below 0.20 and did not fire.

That estimate is the only one in the paper that does not assume independent quasi-Poisson cells. It is the estimate a count-data referee will ask for, and the paper has it, and it clears the floor: 0.28332 against 0.20. Describing it as a "dispersion choice" is a misdescription, and quoting only its bound ratio inside an unlabelled list discards the entire methodological point.

**What would fix it.** Describe the bootstrap in Section 2.5 in two sentences, report its standard error in Section 3.5 beside the analytic one, and state what it buys: the verdict does not depend on the quasi-Poisson variance function at all. State also the honest caveats, which are real and which I would rather see in the paper than raised against it. There are fifteen annual points across the two retained segments; a three-year moving block over that gives thirteen starts; and because the pre and post years are concatenated before blocking, some blocks straddle the excised bridge. A bootstrap standard error from fifteen points is itself imprecise. Say all of that and the number still does more work than any other robustness statement in the paper.

In the same revision, label the four figures in the Section 3.4 list. And note, because the object records it, that two of the four intervals do not contain 1.50. The certified clause "it cannot separate the ladder's thresholds of 1.50 and 2.20" is fine as a statement that the interval cannot be placed on one side of both thresholds, but as written it invites the stronger and incorrect reading that the evidence is consistent with 1.50 under every choice. One clause fixes it.

### Major 4. The registered requirement to report the factor-of-two result is not discharged, and the answer given in its place is circular

Section 5 says:

> "The floors are functions of the decision rather than universal constants. The width floor of 0.20 exists to separate 1.50 from 2.20, and a user whose decision needs less resolution faces a weaker floor ... That does not rescue this comparison, because the bound ratio exceeds 2.20 under every dispersion choice enumerated."

The bound-ratio floor of 2.20 is the standard-error floor of 0.20 re-expressed. For the analytic interval the ratio is exactly exp(3.92 x SE), and exp(3.92 x 0.20) = 2.1902. So the objection "what if my decision needs less resolution" is being answered by re-applying the very floor the objection asks to relax. As a piece of reasoning this does not work, and a referee will notice it because it is the obvious place to attack an UNDERPOWERED verdict.

The paper's own specification requires better. SPEC-MEASUREMENT.md, registered risk 3, states that the paper "must present the floor as a function of the decision, not as a universal constant, and must report what MLAR would return under a decision needing only a factor-of-two resolution". The manuscript does not report it.

**What would fix it.** Compute it and report it, on the paper's own construction rule. The 0.20 floor is ln(2.20 / 1.50) / 1.96 = 0.19540 rounded; the analogous floor for separating 1.00 from 2.00 is ln(2) / 1.96 = 0.35365. At the primary dispersion the standard error is 0.786018 and that decision also fails. At the minimum of the dispersion grid it is 0.339679 and that decision passes. Under the block bootstrap it is 0.28332 and that decision passes.

The resulting statement is the honest answer to the question my brief asks, whether UNDERPOWERED is right or is an artefact of the variance model. It is right at the registered floor, and it is right there under all three variance estimates, which is a good deal more than the paper currently claims. It is not right at a factor-of-two floor under two of the three. Saying so costs the paper nothing and pre-empts the strongest available objection, whereas the circular sentence currently in Section 5 invites it.

While revising that paragraph: the numeral 2.20 does two unrelated jobs in this paper, as `FLOORS["width_ratio"]` and as `LADDER["survives_lb"]`, and Section 2.3 introduces them in adjacent clauses. Disambiguate, or a reader will think the bound-ratio floor is the ladder threshold.

### Major 5. The screening primitive is not series-neutral, and 245 of 245 is close to tautological as a result

Section 2.8 describes the statistic as computed "from one published quarterly count series and from nothing else", and Section 3.7 stresses a signature that "accepts no segmentation, documentation or second-book argument". The signature check is real and I verified it. But the function is not free of the demonstration series.

At `code/meas/meascore.py h_screen()`, the allowance is formed as `phi_max = (FLOORS["width_se"] / K_SCREEN) ** 2 / sum_inv` with `K_SCREEN = 1.230769` fixed at module level, and `sum_inv = 4.0 * (1.0 / P_first + 1.0 / P_last)`. The constant 1.230769 is MLAR's own carrying factor, S / (L_pre + L_post) = 16 / 13, from this paper's segmentation of this series. The factor of 4.0 is the inflation from a two-cell to an eight-cell comparison, again the MLAR design. So the screen asks of every series whether it could pass the MLAR floor under the MLAR segmentation and the MLAR cell structure, whatever that series' own span or design would be. That is a defensible screen, but it is not "from the counts and nothing else", and the count of 245 of 245 is a count against a fixed external yardstick rather than a property discovered in the series.

Two further technical points on the same function. It admits any series with twelve positive quarters and imposes no count admissibility, so the Pearson chi-square over residual degrees of freedom is being taken as a dispersion estimate on series whose quarterly counts are in single figures; that estimator is poorly behaved at small fitted means, and the panel duly contains `phi_screen` down to 0.46929 and `phi_min_grid` down to 0.29208. And unlike `phi_primary()`, which floors the estimate at 1.0, `h_screen()` applies no floor, so sub-Poisson noise inflates the headroom. The two dispersion paths in the same module treat the same estimator differently.

**What would fix it.** In Section 2.8, state exactly which constants are inherited from the demonstration series and say that the screen is a fixed-yardstick test rather than a series-adapted one. Report the count with that qualifier attached. Report how many of the 245 fall below the procedure's own event floor of 25, which is 100, and either exclude them or flag them. Note the absence of a phi floor in the screen and say whether it matters.

Relatedly, the transportability claim at Section 3.6 and the Conclusion, "one module with no series-specific branch: zero matches across 690 executable lines", is true as stated and I would not withdraw it, but the token scan behind it is a seven-item list of lower-case strings at `code/meas/atk_c.py TOKENS`. A numeric constant equal to the demonstration series' carrying factor is invisible to it. Add half a sentence: no series-specific branch, and one series-specific constant, named.

### Major 6. The variance model's assumptions are never stated, and the one that matters is the whole result

The interval rests on SE(ln rho_stable) = k sqrt(phi sum 1/P_i). Three assumptions are embedded and none is written down.

First, the eight annual counts are treated as mutually independent. Second, the variance function var = phi mu is applied at annual grain with phi estimated at quarterly grain. Third, the arrears denominators are treated as known constants; in `variant()` the eight A values are computed and never enter the variance at all.

The first is the one that decides the paper. The dispersion is estimated from residuals around a smooth trend, which are systematic and serially correlated rather than idiosyncratic. It is then applied as though the excess were independent noise at the cell level. A double difference cancels whatever is common to a book or to a year and retains only the idiosyncratic part, so a phi driven by trend misfit will over-price the variance of a double difference. That is very likely why the block bootstrap, which resamples realised annual differences and so cancels the common part automatically, returns 0.28332 where the analytic formula returns 0.786018, a factor of 2.77.

**What would fix it.** A short paragraph in Section 2.3 or 2.5 listing the three assumptions, noting that the quasi-Poisson standard error is an upper bound under them, and pointing forward to the bootstrap as the estimate that does not need the first. The third assumption should also be flagged where the counts-only benchmark is quoted, because "the counts alone would give a standard error of 0.0470" is likewise conditional on treating the denominators as fixed.

### Major 7. There is no statement of what the counts are a realisation of

MLAR is a regulatory return covering the lenders in scope. Every possession in the book is counted. On a census the design variance of a published cell is zero, and every standard error in this paper is therefore model-based, resting on a superpopulation the paper never specifies. This is not a pedantic point: it is the whole reason a reader cannot simply take 5.696531 off the table and be done.

The manuscript currently gestures the other way. The keyword list carries "design-based power"; Section 1 promises "a design-based statement about the interval the series supports". For this object those phrases are misnomers, and at this journal a reader will know it.

**What would fix it.** One paragraph in Section 2.2 fixing the superpopulation, saying that the observed counts are treated as realisations of a stochastic process whose mean path is the object of interest, that the resulting intervals are model-based and conditional on that treatment, and that the alternative reading, in which the census is taken as exact and the contrast is 5.696531 with no uncertainty, is exactly the reading the paper is arguing against and for what reason. Then replace "design-based" with "model-based" in the keyword list and in Section 1. The Hoenig and Heisey defence at reference [5] is correctly placed and should stay; it protects against retrospective observed power, which is a different objection from this one.

---

## Minor points

1. **Section 3.5 reports one number three times.** SE_realised / SE_Poisson = sqrt(phi) exactly, at 16.735, and the headroom H = (0.20 / SE)^2 exactly, at 0.06474. So "the counts alone would give 0.0470", "0.7860 realised" and "280.05 against an allowance of 18.13" are algebraically the same statement. They read as three corroborating facts. Say once that they are identities and the section becomes shorter and more honest. The abstract does the same thing in one sentence and should be adjusted with it.

2. **Section 2.5 mis-describes the allowance.** "The allowance against which any estimate is read is the largest dispersion the observed counts can carry while still meeting the width floor" is not quite right: phi_max = (0.20 / k)^2 / sum_inv also depends on k, hence on the segmentation. At k = 1 the same eight counts allow 27.47 rather than 18.13. Add "at this segmentation".

3. **The 0.20 floor is never derived.** Give the derivation, ln(2.20 / 1.50) / 1.96 = 0.19540 rounded to 0.20, in Section 2.3. Without it the floor looks arbitrary and Section 5's defence of it as a function of the decision cannot be checked. Note in the same place that the bound-ratio limb is the same constraint re-expressed, since exp(3.92 x 0.20) = 2.1902, and that it therefore binds separately only on the Monte Carlo branch where the interval is not symmetric in logs.

4. **"21 of 21 seeds" carries no uncertainty.** An exact one-sided 95 per cent lower bound on the underlying rate from 21 successes in 21 trials is 0.867. Either report that or describe the seed sweep as a reachability and determinism demonstration rather than a power study, which is what it is.

5. **The controls run at a dispersion two orders of magnitude below the application.** At the M19 real block the positive control's dispersion ranges from 1.09191 to 2.53951 across seeds and its standard errors from 0.065838 to 0.099571; the negative control is similarly near-Poisson. So Section 3.6's "An UNDERPOWERED return is only informative if the procedure can return the other states. It can." is warranted as a statement about the code and not as a statement about anything at this series' dispersion. Say which of the two it is. The certification permits the near-threshold rate at a true stable contrast of 2.775 to be reported as a power statement; reporting it would tell a reader more about the procedure's operating characteristics than 21 of 21 at a truth of 5.000000 does, and it is the number I would want.

6. **Add the required-cell-size arithmetic to Section 2.4.** In the same register as the existing floor-dependence subsection, which is well done and which I would not change: at phi = 280.05281 and k = 1.230769 the width floor requires sum 1/P_i to be at or below 9.429e-5, that is roughly 84,800 events in each of the eight cells if they are equal. No possessions series in any jurisdiction in the panel reaches that. Label it arithmetic and not a finding, exactly as 2.4 is labelled. It is the clearest available statement of what the floor demands at this dispersion, and it is the natural place to concede, before a reader raises it, that a floor no attainable series can meet is a floor whose calibration the reader will want to inspect. At the minimum of the dispersion grid the same arithmetic gives roughly 15,800 per cell, which is within sight of the regulated book at 2009 and is a more useful anchor.

7. **The carrying step prices no uncertainty.** The factor k extrapolates the two segment log contrasts linearly across the excised bridge and no variance is added for the extrapolation, while the bridge is separately shown to be undecided over [0.6891, 5.8286]. This is conservative in the direction that matters for the verdict, so it does not threaten the result, but it means the reported interval is an interval for the extrapolated quantity conditional on the extrapolation being exact. One sentence in Section 2.3.

8. **Two different dispersions for the same series are both called dispersion.** The regulated book's `phi_screen` is 580.40188, fitted over all 77 quarters from 2007Q1, while the procedure's phi is 280.05281, fitted over the retained segments. The screen agrees with the realised outcome, as Section 3.7 says, but the magnitudes differ by a third and a reader comparing 0.041911 with the realised headroom of 0.06474 will want to know why. One clause on the different windows and mean models.

9. **Section 3.7's "differs by 6.49 per cent across the registered comparability pair" is unexplained.** Which pair, and what would have counted as too much? As it stands the figure cannot be evaluated.

10. **Section 2.2 says "This paper claims no value for rho"** and the paper then reports a standard error and an interval width for the log stable contrast. That is coherent, but say so once, in Section 2.3: the interval is reported as a width and not as a location, and here is why.

11. **Reference [17]** carries "n.d." and no URL for a systemic review that can be dated and located. **Reference [20]** cites the ECB manual with no chapter or section, and it carries the paper's headline policy recommendation; give the reclassification-adjustment locator. The reference file records both as verified only from a listing, so this is a pre-submission task rather than a query.

12. **The abstract is 199 words** against this journal's 200-word limit. Any of the additions above that touch the abstract will require something to leave. If it were my choice, the sentence beginning "Across 690 executable lines it carries no series-specific branch" would go to Section 1, and the space would buy the bootstrap.

13. **Data availability.** The workbook sha256 is given but not the release date or version label of the MLAR publication it was taken from. Add both.

---

## What I found strongest

The verdict is more robust than the paper claims. It holds at the registered dispersion, at the minimum of an eighteen-cell dispersion grid whose best-fitting cell divides the headline estimate by more than five, and under a moving-block bootstrap that abandons the count variance function altogether. Three estimates with substantially different assumptions, at 0.786018, 0.339679 and 0.28332, all exceed the floor of 0.20. A referee asked to attack an UNDERPOWERED verdict as an artefact of a variance model has to concede that this one is not, and the paper should say so directly rather than making me find it in the results object.

Two other things I want to record. Section 2.4, on the non-independence of the floors, is exactly the right way to handle a structurally empty cell and I would not change a word of it. And Section 3.8, which reports two registered checks that returned against the reading they were built to support, including the statement that the integrity branch cannot detect what it reads against, is the kind of reporting that makes the rest of the paper credible.

## What I found weakest

Section 4.2. It takes a panel of 245 series whose median dispersion at the best-fitting specification is 1.59591 and whose median endpoint-year total is 30, and offers it as evidence that the MLAR condition, which is severe dispersion on cells carrying thousands of events, is common rather than exceptional. The mechanism in the panel is thin counts, which is the thing the title says this paper is not about.

---

## Note on scope

I have deliberately not asked for anything that would turn this into a paper about mortgage conduct regulation, and nothing above requires the authors to read a contrast they have declined to read. Every quantity I have asked to see reported is already in `results/measurement_final.json` and already carries a certification verdict. In two places, Major 2 and Major 4, I am asking for a claim to be made more strongly than the manuscript now makes it, because the certified evidence supports the stronger form.
