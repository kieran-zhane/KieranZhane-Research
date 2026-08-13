# Response to Reviewers: UK-11, Revision 5 (round-2 referees, plus a self-reported withdrawal)

Manuscript: "Retrofitting the Metric: Energy-Efficiency Subsidies and the Reflexivity of England's Fuel-Poverty Indicator"

Round-2 referees: R1 (ecological economist), R2 (applied econometrician), R3 (editor). R1 and R3 recommended major/moderate revision; R2 attacked the paper's headline coefficient with independent estimation, independent inference, and adversarial simulation. Governing adjudications: `ADJUDICATIONS.md` §A6 and `ADJUDICATIONS.md` §A7 (both binding), together with the A6 correction of 16 July 2026. Numbers cited below are from `RESULTS.md`, computed by `code/06_round2.py` (→ `data/processed/round2_summary.json`), `code/05_redteam.py` (→ `redteam_summary.json`) and, for Rev 5, `attacks/envelope_check.py` (→ `attacks/envelope_check.json`). Round-1 referee points were addressed in the Rev 3 rebuild.

---

## 0a. Revision 5: a claim we are withdrawing before you have to ask

We are withdrawing the paper's band-exclusion result and the "precise null" description that carried it. No referee asked for this. We found it ourselves, by deriving the paper's own specification family from its own analysis code rather than probing it one dimension at a time, and we would rather report it than have it found in review.

What Rev 4 claimed, and what is now withdrawn. That the deepest effect the clean-controls interval admits is 0.300 pp, below the 0.87 pp floor of the reclassification band, so the published local rate registers less than the minimum mechanical reclassification local delivery would produce.

Why it fails. That is a statement about a family of specifications made from a single cell. Rev 4's robustness was a one-at-a-time star through that cell, which touches 15 of the 252 cells the analysis code actually spans, under 6%. Parsing `code/v2/a2_interval.py` gives four dimensions and their levels: 7 pre-determined control subsets, 3 treatment definitions, 6 estimation windows, 2 weightings. All 252 product cells are admissible and all were estimated. The published cell reproduces exactly (b = +0.0755, se = 0.1913, p = 0.6935, CI [−0.2996, +0.4505], N = 1,776, 296 clusters), so this is our estimator on our data.

What the family admits, each extreme with its winning cell. Over the 72 cells that meet §5.2's own definition of clean controls, the coefficient runs from −1.3814 (se 0.4658, p = 0.0033; deprivation and region controls, contemporaneous cumulative stock, 2021 to 2024, household-weighted) to +1.0807 (se 0.4270, p = 0.0119; deprivation, region and household controls, lagged cumulative stock, 2019 to 2022, household-weighted), and the deepest effect an admissible interval admits is 2.2944 pp at the first of those cells. Nineteen of the 72 have lower limits at or below −0.87. Over the wider 252-cell reading the coefficient runs from −4.9987 (household controls, contemporaneous cumulative stock, 2021 to 2024, household-weighted) to +2.7123 (deprivation controls, lagged cumulative stock, 2019 to 2022, household-weighted). The dimension carrying this is the estimation window, the one Rev 4 never varied: on our own controls and our own treatment the coefficient moves monotonically from +1.033 (p = 0.012) over 2019 to 2022 to −1.188 (p = 0.002) over 2021 to 2024, with the published cell at the middle.

What we now say instead, and what we refuse to say. This design cannot bound the metric effect. The withdrawn description was a precise null, and we do not replace it with a hedged one: we do not claim the effect is probably small, because the family does not support that either. The reclassification band now lies inside what the family admits, so these statistics neither exclude nor confirm pure reclassification.

What is untouched. The paper's measurement argument, which is its actual contribution: the LILEE indicator conditions on the attribute ECO upgrades, so it cannot separate genuine welfare improvement from definitional reclassification. That rests on the published construction of the indicator and the published methodology of the small-area model, not on any coefficient. So do the targeting result ($r = 0.70$), the possessions power arithmetic, and the levy incidence. Sections 6.2 and 6.4 are rewritten and §5.6 now sets out the derivation; Appendix Table A8 reports the clean-controls coefficient over its derived specification family, every extreme quoted with the winning cell that produced it.

Where Rev 4 could have caught it. The evidence was already in this workspace. `code/v2/a2_interval.py` enumerates these same 252 cells and `results/v2_a2.json` records the −7.218 lower limit. The attack was filed as inadmissible because its gate applied a threshold calibrated for a single interval to a maximum-over-252-cells statistic. The gate was wrong, not the sweep.

---

## 0. Summary of what changed in Rev 4 (retained; item 3 is now withdrawn, see §0a)

The round-2 econometrician was right that a defended null must be defended to the standard of an effect, and that on that standard the manuscript had five specific weaknesses. All five are now repaired with computed evidence, and the repairs strengthen the null:

1. The headline moves off the full battery and onto a clean-controls specification (region-by-year FE and IMD-by-year, both pre-determined with respect to delivery): b = +0.075, se = 0.191, p = 0.694, 95% CI [−0.300, +0.451]. The "+0.585 = signature of convergence" reading is withdrawn, because baseline fuel poverty is treatment-exposed (55.3% of the cumulative stock predates the 2019 rate; corr(stock_2018, fp_2019) = 0.50).
2. The null is now demonstrated, not asserted: 56.7% of the within-authority treatment variance survives the battery and the treatment standard error falls (0.315 to 0.173); adversarial Monte Carlo on the observed delivery paths recovers a true homogeneous −1.0 at −0.98, a true baseline-proportional effect at −1.31, and a true homogeneous effect at the conventional magnitude itself, −1.759, at −1.76 to −1.77, while only a zero-effect process reproduces the observed collapse.
3. WITHDRAWN IN REV 5, see §0a. Rev 4 used the reclassification band in its falsifiable direction and stated it on the interval rather than on a bootstrap count: the deepest effect the clean-controls interval admits is 0.300 pp, below the 0.87 pp floor of the band, so the published local rate registers less than the minimum mechanical reclassification local delivery would produce for the cumulative-stock treatment. That exclusion fails at admissible cells of the paper's own specification family and is withdrawn. Containment remains demoted, and "statistically indistinguishable" remains removed; neither containment nor exclusion is now offered as a result.
4. The possessions MDE arithmetic is re-based: the required fall is 49 to 245% of plausible treated baselines, not a flat 245%. The three battery-surviving positive coefficients are reported and interpreted: measured against the dilution feasibility ceiling at the population baseline (≈0.17 claims/1,000) they sit at 2.47, 7.35 and 1.73 times it, and since the same section adopts a treated baseline of three times the population mean, only the section 21 margin is infeasible as a treatment effect. The tenure explanation is refuted by direct test, with a demonstration that the control absorbs a calibrated pure-tenure coefficient completely.
5. The share-of-variance cells of Table 6, which sets the balance and the TWFE variance weights against the group-time class, are corrected to two-way FWL values (72.0/9.0/19.0), the `hdfe()` degrees-of-freedom bug is fixed (341 absorbed parameters across 9 FE components, not 349), and the levy is signed: regressive under both bracketing pass-through assumptions.

Two of these are pipeline rebuttals of a referee-supplied hypothesis, adopted per `ADJUDICATIONS.md` §A6: the tenure channel proposed to explain the surviving positives was tested and does not explain them (the section 21 coefficient moves from +0.344 to +0.345 under a private-rented-share-by-year control), and the one Monte Carlo cross-check that disagreed with R2 (§R below) does not touch the inference.

---

## 1. Referee 1 (ecological economist)

### MAJOR 4. A battery-surviving positive result on no-fault evictions is buried; this violates the paper's own symmetry principle.
Accepted, and this is the core `ADJUDICATIONS.md` §A6 change. Section 6.5 now reports, in the body text, that under the full battery two possession margins survive and are positive: pooled landlord +0.419 (p = 0.018) and accelerated section 21 +0.344 (p < 0.001). The label "fragile" is corrected to apply only to the arrears margin, which collapses. The surviving positives are interpreted, not buried and not celebrated: they exceed the dilution feasibility ceiling computed at the population baseline (0.170 claims/1,000 for landlord, 0.047 for accelerated, 0.037 for mortgage) by 2.47, 7.35 and 1.73 times. Because that ceiling scales with the treated group's own baseline, and the same section treats a treated baseline of three times the population mean as plausible, only the accelerated margin is infeasible as a treatment effect; for the pooled landlord and mortgage margins the infeasibility verdict is withdrawn, and they are reported as unexplained rather than disposed of. Table A5 carries a per-margin verdict column. The renoviction/displacement reading is placed in the future-work agenda as a live question, not as a finding.

### MAJOR 5. The 245% dilution headline uses the all-household baseline; treated households are not average.
Accepted; re-based (§6.5, Table 9 note). The required fall is presented as a function of the treated-group baseline: 245% at the population mean, 82% at three times the mean, 49% at five times the mean. The abstract, Highlights, §6.5, and §7.1 now state 49 to 245%. The flat claim that the design could not detect complete elimination is no longer asserted; it holds only at the population-average baseline, which the paper's own targeting result refutes. The per-margin dilution point is added: landlord claims can fall only among the ~30% of ECO recipients who rent and mortgage claims only among owner-occupiers, so the effective treated shares are 1.75% and 4.06%, making both margins less detectable still.

### MAJOR 6. The cost side ducks a computation the open-data standard permits.
Accepted and computed (§6.6, Table A7). The ONS Family Spending decile tables (workbook 1, FYE 2025, table 3.1, OGL v3.0, added as reference [61]) permit a first-order incidence calculation without microdata. Under a flat per-household pass-through the levy takes 0.537% of the lowest decile's income against 0.040% of the highest (ratio 13.3); under a pass-through proportional to energy consumption, 0.390% against 0.057% (ratio 6.9). The levy is regressive under both bracketing assumptions; only the magnitude moves. The net effect remains uncomputable and is not claimed.

### MAJOR 8. The static-predictor claim is verified only for the 2026 methodology edition; the panel spans six.
Accepted (§3). All six methodology editions spanning the panel (data years 2019 to 2024, published 2021 to 2026) were machine-read: the predictor set is static in every edition, contains no efficiency-linked term in any edition, and every edition states the regional-constraint step. The claim that re-estimation is "annual" is corrected to "periodic"; the producer changes the predictor set between editions and warns that year-on-year movements are not reliably comparable, which reinforces rather than qualifies the argument.

### MAJOR 1. The generalisation is asserted where it is only conditional.
Partly addressed. The abstract's closing clause is softened from "a property shared by the efficiency-conditioned energy-poverty metrics now proliferating" to the prospective "a configuration whose preconditions European buildings policy is now assembling"; §7.3 was already conditional. The proposed second instance (the Dutch TNO/LILEK monitor) and the Governance Regulation (EU) 2018/1999 are not added: they require new-source verification beyond this pipeline-alignment pass, and this revision adds no citation it has not resolved and logged. Flagged as pending positioning work.

### MAJOR 2 and MAJOR 3. Contrast-class taxonomy (2M perverse sign) and concept anchoring (performativity, formative measurement).
Not implemented in this pass. These are textual/citation additions (MacKenzie on Barnesian performativity; Espeland and Sauder on reactivity; Bollen/Diamantopoulos on formative versus reflective measurement; a three-way contrast taxonomy in §7.3). They require new peer-reviewed citations that would need to be verified and logged before use, and the Rev 4 mandate is to align the manuscript to the recomputed numbers. Flagged as pending; the paper's existing measurement-critique framing is retained.

### MAJOR 7. The band comparison mixes levels; national accounting would resolve it.
Rev 4 addressed this by switching to the exclusion direction; Rev 5 withdraws that switch (§0a). R1's tension was that if §5.1 is right the LA coefficient cannot be local reclassification, so its position inside the band is a coincidence. We still stop using containment as evidence, for exactly R1's reason. We can no longer offer exclusion in its place: the LA-level coefficient is smaller in magnitude than the band's floor at some admissible cells and deeper than it at others, reaching −1.3814 (p = 0.0033) at deprivation-and-region controls with contemporaneous cumulative stock over 2021 to 2024, household-weighted. §6.4 now reports that neither direction is available, and §5.1's transmission argument is carried by the published methodology of the small-area model rather than by an out-of-sample confirmation we cannot support.

### R1 minors.
- Minor 1 (statistically indistinguishable): the phrase is removed from the abstract, from the Highlights, and from the reclassification band subsection §6.4.
- Minor 2 (Highlights bullet 2 length and markup): the Highlights are rewritten to five short bullets.
- Minor 3 (equation 3 units, phase-split on m): the units of the calibration are stated in §5.3, which sets out the definitional channel; the phase split sensitivity is not added.
- Minor 4 (MDE conventions): 80% power and a 5% two-sided test are stated in §5.4.
- Minor 5 (CS mortgage ATT dismissed in passing): §6.5 now states it is 3.5 times its own feasibility ceiling, which is above the three-times treated baseline the same section adopts.
- Minor 6 (Hills design intention): not added.
- Minor 7 (two-track feasibility): §7.4 unchanged.
- Minor 8 (grammar, documented Python): not changed in this pass.
- Minor 9 (LIHC relabel footnote): the coverage notes in the data source summary of Table 1 are retained.
- Minor 10 (figure cosmetics): outstanding, flagged.
- Minor 11 (JEL and keywords, add performativity): keyword unchanged.
- Minor 12 (term ordering): not changed.

---

## 2. Referee 2 (applied econometrician)

We record that R2 re-ran the pipeline and re-estimated the control battery of Table 4, which reports the estimated metric effect under each specification, by independent full-dummy least squares (all five coefficients exact), ran an independent pairs-cluster bootstrap and adversarial Monte Carlo, and found the null robust. The five required repairs are done.

### M1. Demonstrate the null is not an over-control artefact; remove the contaminated control; withdraw the convergence claim.
Accepted in full.
- (i) The treatment-variance absorption diagnostic is added (§5.6, §6.2): the battery leaves 56.7% of within-authority treatment variance and the treatment SE falls from 0.315 to 0.173.
- (ii) The clean-controls specification (region-by-year FE + IMD-by-year: +0.075, se 0.191, p = 0.694, CI [−0.300, +0.451]) is added as a row of Table 4, plotted in the new Figure 5, and carries the headline null.
- (iii) The placebo-recovery Monte Carlo is added (§5.6, §6.2): a true −1.0 survives the battery at −0.98, a true baseline-proportional effect at −1.31, only zero-effect reproduces the collapse.
- The baseline-fuel-poverty-by-year arm is flagged as treatment-exposed throughout: in §5.2, in the treatment-exposed diagnostic row of Table 4, which carries the clean controls and the full battery beside it, and in the Figure 4 caption; 55.3% of the Dec-2025 stock predates the 2019 rate, corr = 0.50. The "signature of convergence" claim is withdrawn from the Introduction, §6.2, and the Conclusion; the sign flip is now stated to be uninterpretable.

### M2. Quote the null with its confidence interval wherever it is claimed.
Accepted, and superseded in Rev 5. The abstract, §6.2, the targeting and delivery discussion in §7.2, and the Conclusion carry the interval [−0.300, +0.451], but they now attribute it to the headline cell and immediately report the specification family beside it. The claim that it rules out any reduction deeper than 0.300 pp, "a fifth of the conventional estimate", is withdrawn wherever it appeared (§0a). "Recovers targeting rather than any effect" is replaced by non-separability plus an explicit statement that the coefficient is not bounded by this design.

### M3. Use the band in its falsifiable direction.
Accepted in Rev 4 and withdrawn in Rev 5 (§0a). Rev 4 stated the exclusion on the interval: the deepest effect the clean-controls interval admits is 0.300 pp and the full battery 0.164 pp, so every reclassification floor above 0.300 pp lay outside them, the 0.87 pp floor included. Those two numbers are two cells of 252, and the family reaches −2.2944. Rev 4's own condition, that the exclusion holds for the cumulative stock and not for the annual flow, was the right instinct pointed at the wrong dimension: that concession varied the treatment while holding the window at 2019 to 2024, and varying the window instead breaks the exclusion on both cumulative-stock definitions. What survives here is the pairs-cluster bootstrap in its proper role, as the covariance check its SEs perform (0.183 against 0.191 clean; 0.175 against 0.173 battery), and the point that a draw count at a fixed floor is not reproducible under a true zero, which is why it was never offered as a second test. Containment remains demoted with its grid-floor caveat stated. "Statistically indistinguishable" remains removed.

### M4. Re-base the possessions MDE arithmetic.
Accepted (§6.5, Table 9 note): required falls of 49 to 245% of plausible treated baselines; the dilution feasibility ceiling (≈0.17 claims/1,000 at the population baseline) is added, and because it scales with the treated baseline it disposes of the section 21 coefficient (7.35 times the ceiling) but not of the pooled landlord (2.47) or mortgage (1.73) coefficients, which are reported as unexplained; the tenure mix bounds the per-margin dilution.

### M5. Correct Table 6's weight column.
Accepted: two-way (authority and year) FWL partialling gives 72.0/9.0/19.0, corrected in §6.3, in the note to Table 6's variance and balance columns, and in §8. The 72.4% headline and the qualitative claim survive; the 23.2% and 4.4% companion cells are corrected. RESULTS §I retains the superseded within-authority column under an auditable key.

### R2 minors.
- Minor 1 (`hdfe()` dof, connected components): fixed; §5.2 now counts absorbed parameters as levels minus components (341, not 349, for LA + region-by-year across 9 regions).
- Minor 2 (over-precise "reproduces exactly"): §5.2 and the note to Table 4, which reports the estimated metric effect under the control battery, now say to 10^-6 (coefficient) and 10^-3 (standard error).
- Minor 3 (the withdrawn Figure 4 x-axis label): the Rev 4 reply told you the label had already gone. It had not, and we correct that here. The string was still hard-coded in `code/04_figures.py`, so it survived into the rendered PNG and into the .docx; it is only now fixed at source, with both files rebuilt from it. The caption and the plotted tick of Figure 4, which shows the estimated metric effect under five specifications, now both read "conventional estimate". The R3 minors below record the same correction.
- Minor 4 (residualised CS placebo profile): §6.2 now notes the conditioned CS estimate has a −4 placebo of −0.248, comparable to its post-onset estimate, so its residual significance is not read as support.
- Minor 5 (percentile CIs for CS): not added; the CS estimates are reported as a range per the coordinator's instruction, which addresses the underlying concern.
- Minor 6 (accelerated-claims cluster count): the accelerated rows are estimated on N = 2,061 across 295 clusters, computed to `round2_summary.json` and recorded in `RESULTS.md` §W1; the manuscript reports the coefficients rather than the cluster count per row.
- Minor 7 (self-referential provenance sentences): retained in §4; not a Rev 4 numerical item.
- Minor 8 (band floor is a grid choice): stated in §6.4 in the same passage as the band.

---

## 3. Referee 3 (editor)

### MAJOR 2. Table A5 symmetry breach.
Accepted; same change as R1 MAJOR 4 and §A6. The battery-surviving positives are reported in the body and interpreted with the feasibility ceiling; the §5.1 allocation argument is explicitly not extended to possessions, because possession claims are administrative counts, not model-based allocations, so the coefficients cannot be waved away as measurement artefacts. The section 21 coefficient is infeasible as an effect at 7.35 times its ceiling and is residual confounding; the pooled landlord and mortgage coefficients, at 2.47 and 1.73, are not disposed of by that arithmetic at the treated baseline the paper adopts, and are reported as unexplained. The tenure hypothesis for all of them is refuted by direct test.

### MAJOR 6. Abstract and title surgery.
Abstract: "statistically indistinguishable" removed; the coefficient is quoted with its CI and, since Rev 5, with the family range beside it; the coefficient recital is cut; the generalisation clause is prospective. Length: the abstract runs to 250 words on a whitespace split with hyphenated compounds counted once, and to 248 words with the one inline equation counted as a single word, which is how Word counts it and what the submitted .docx reports. Both figures are computed from the manuscript and recorded in `RESULTS.md` §W2. The Rev 4 response asserted 251 and 249 for the same two conventions; both were off by one, and this is the correction. On the cap itself, we record what we can and cannot source rather than trimming to a number we cannot cite. The 250 figure asserted in the Rev 4 response is not sourced to a publisher record in this workspace, "250" appears in no referee report, and the Elsevier guide for authors could not be retrieved for verification, ScienceDirect having refused automated requests; third-party formatting templates corroborate 250 but are not the publisher. Round-2 R3 §5 suggested aiming nearer 180, which would make the overage larger rather than smaller. The abstract is therefore written to 250 words so that the question does not arise under the commonly cited figure, and the cap should be confirmed against the current guide for authors at submission. Title: retained, since it already leads with "Retrofitting the Metric" and names the reflexivity the paper quantifies.

### MAJOR 1. Positioning hole (Semple et al. 2024; Bridgen and Robinson 2023).
Not implemented in this pass. These are new peer-reviewed citations that would need independent verification and a nearest-neighbour reconciliation against the energy-poverty measurement literature of §2.1, the retrofit programme evaluation literature of §2.2, and the targeting result of §6.1; they are out of scope for a numerical-alignment revision and are flagged as pending. No novelty claim was strengthened in Rev 4.

### MAJOR 3. Strip revision scar tissue.
Partly addressed. Every passage rewritten for the Rev 4 numbers is now declarative (the convergence claim is stated as withdrawn only in this memo, not in the manuscript; the band and the Table 6 variance and balance corrections read as statements, not as retractions). One remaining "would give ... 4.4/23.2/72.4" note is phrased as a methodological alternative rather than a revision history. A full sweep of the residual "is withdrawn" constructions elsewhere in the paper is flagged as pending textual work.

### MAJOR 4. State the allocation result as a portable warning; separate the two mechanisms.
Partly addressed. §7.1 now states the indicator "fails twice, definitionally at construction and observationally at publication," separating the mechanisms R3 said were blurred. The portable "do not use model-based small-area statistics as evaluation outcomes" warning is present in §7.2 but not elevated to a standalone Highlights bullet; flagged.

### MAJOR 5. Cut length.
Not done; Rev 4 added the clean-controls specification, the null-demonstration subsection, the levy incidence, and the tenure test, which lengthen the paper. Length reduction is flagged as pending and does not bear on the numerical alignment.

### R3 minors.
- Minor 1 (Semple and Bridgen positioning): see MAJOR 1, pending.
- Minor 2 ("statistically indistinguishable"): removed.
- Minor 3 (abstract concept-first, and its length): concept-first is done; the abstract is now 250 words, and the cap's provenance is settled rather than assumed, as the abstract item above sets out.
- Minor 4 (Highlights): rewritten, and rewritten again in Rev 5 since two of the five carried the withdrawn bound.
- Minors 5 to 7 (figure cosmetics, numbering): Figure 4's withdrawn x-axis label "(published headline)" is now actually fixed at source (`code/04_figures.py` L198) and the PNG and .docx rebuilt from it, the Rev 4 fix having never reached the rendered file; Figure 5 is redrawn to show the specification family against the band; Figure 5 remains in citation order after Figure 4.
- Minors 8 to 12 (hygiene, keywords, DOI, declarations): submission-package items, flagged.

---

## 4. Where the pipeline rebutted the referees with computed evidence

Per protocol, every referee-asserted number was recomputed rather than adopted: 18 round-2 cross-checks, 17 AGREE, 1 DISAGREE.

- Tenure hypothesis (`ADJUDICATIONS.md` §A6, adopted from round-2 R2 via the supervisor): refuted by direct test. The hypothesis was that the surviving positive possession coefficients are tenure composition, which the battery does not control. Adding private-rented-share-by-year (Census 2021 TS054, reference [60]) moves the section 21 coefficient from +0.344 (p = 0.0007) to +0.345 (p = 0.00018); controlling private and social rented share together gives +0.319. The control does nothing. The refutation now carries its own power demonstration: on a synthetic outcome in which tenure is the only channel, calibrated so the induced coefficient matches the observed +0.3436, the same control drives it to +0.0004, complete absorption, against 0.0013 on the real data. Neither branch of the disjunction the adjudication posed is what the data show: the section 21 coefficient is infeasible as a treatment effect (7.35 times the ceiling), the pooled landlord and mortgage coefficients are not (2.47 and 1.73), and the confounder proposed to explain any of them is not the explanation. Reported as unexplained (§6.5, A6 correction).
- Monte Carlo zero-effect TWFE (the one DISAGREE): R2's zero-effect data-generating process reproduces a TWFE of −0.84; the pipeline's, calibrated by least squares on the real outcome, reproduces −2.21, against an observed −1.76. This is a calibration difference in an unobserved object (the strength of the convergence-on-baseline channel), not a substantive disagreement: what discriminates the processes is the full-battery coefficient, where both implementations agree (R2 +0.011, pipeline −0.008, observed +0.175), and the pipeline's stronger channel is the more adversarial calibration, giving a true effect more opportunity to be destroyed. It does not touch the inference. Recorded as `R_disagreement_with_r2`.
- The three round-1 corrections that survive into Rev 4 (measures-per-home 1.722 not 1.4; landlord baseline 2.92 not 4 to 6; levy £57 not £35 to £40) are unchanged; the second and third strengthen the referees' own points.

---

## 5. Not computable, and stated as such

- The ECO-specific band-crossing share: no ECO pre/post EPC matrix is published in any edition; a labelled grant-scheme analogue plus a sensitivity grid is used, never as an ECO figure (§5.3, §6.4).
- The net distributional effect of the programme: benefit incidence at household level is unavailable in open data, so only the levy arm is signed; the net effect is not claimed (§6.6).
- The household-level hardship test: requires Understanding Society linkage, blocked on UK Data Service registration (`BLOCKERS.md`, §8).

## 6. New citations added in Rev 4

Two data sources were added, both verified to resolve and support the exact claim, and logged to `references/verified.csv`:
- [60] ONS Census 2021 table TS054 (Tenure), via Nomis, OGL v3.0, supports the private and social rented share by year tenure control used in §6.5 and in the landlord decomposition of Table A5, which carries a per-margin verdict.
- [61] ONS Family Spending workbook 1 (FYE 2025), table 3.1, OGL v3.0, supports the levy incidence by disposable-income decile (§6.6, Table A7).
No peer-reviewed citation was added, changed, or removed. No withdrawn claim was reintroduced.
