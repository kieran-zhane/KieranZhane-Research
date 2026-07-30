# UK-35 G3 Novelty Re-Scan — Test-Retest Reliability of Energy Certificates

Date: 2026-07-24
Scope: mandatory G3 re-scan of the "first census-scale, cross-register measurement" claim (Abstract; Introduction para 4; Section 2.1; Conclusion).

## Verdict: NARROW

The claim as currently worded is **false in its unqualified, single-register form** and **survives only when narrowed to the cross-register (multi-country) element**. One specific prior work — Crawley et al. (2019) — already performed a census-scale, real repeat-certificate test-retest measurement in a single register (England and Wales) at **n = 1.6 million dwellings**, which is larger, not smaller, than UK-35's 207,217 English pairs. The manuscript's own characterisation of this paper (Introduction para 4 and Section 2.1 para 2) is factually wrong and must be corrected regardless of the novelty outcome.

### What must change

1. **Delete or rewrite the "first census-scale" contribution.** Abstract/Introduction para 5 ("First, it is the first census-scale measurement of energy-label test-retest reliability... three to four orders of magnitude larger than any prior audit") is refuted by Crawley et al. (2019), who already measured band-level test-retest disagreement from real same-dwelling repeat EPCs at 1.6 million dwellings in England and Wales — roughly 8x *larger* than UK-35's English pair count, not smaller. The "three to four orders of magnitude larger than any prior audit" framing is true only relative to the tens-of-dwellings mystery-shopper literature; it silently ignores Crawley, which is the paper's own cited second-closest neighbour.

2. **Fix a factual error in the paper's own literature description.** Introduction para 4 and Section 2.1 para 2 both describe Crawley et al. as a "forward-uncertainty study" that "propagat[es] plausible input uncertainty through the rating calculation" and "perturbs inputs and observes the modelled output." This is not what the paper does. Crawley et al. (2019), Section 2.2–2.4 and throughout: they identify a subset of 1.6 million dwellings in the public E&W register with **exactly two EPCs recorded** (i.e., the same repeat-pair construction UK-35 uses), plot the first-vs-second rating distribution, and back out a semiparametric Gaussian measurement-error model consistent with the *observed* spread between the two real assessments. It is an empirical repeat-pairs design, not a simulation. Verified directly from the full text (Energies 12(18), 3523, retrieved and parsed in full): abstract states "using repeated EPC assessments of 1.6 million existing dwellings in England and Wales," and Section 2.3 reports "48% of dwellings stay in the same band upon second measurement, whilst 33% move to a higher band and 19% to a lower band" — a headline strikingly close in construction to UK-35's own raw disagreement statistic (51.5%).

3. **Reposition the true delta from Crawley et al.** The real differences are:
   - Crawley does not restrict to short intervals or characteristics-identical pairs; the renovation confound is handled only by an implicit "rating should not decrease" monotonicity assumption (borrowed from Filippidou et al.'s Dutch retrofit work), not an explicit attack.
   - Crawley is single-register (England and Wales only, 2008–2016 vintage of the open data).
   - Crawley's policy translation is a single illustrative number (13% probability an E dwelling is rated F or lower) rather than a systematic multi-boundary Monte Carlo flip-share across several named statutory thresholds.
   - Crawley explicitly flags, in its own 2019 discussion (Section 7, "Thirdly, the implications outside the UK are considered"): *"To the authors' knowledge, there is currently no equivalent quantification of uncertainty for another country."* This is the closest thing in the literature to a pre-registered gap statement for the cross-register claim, and it supports rather than undermines UK-35's narrower claim.

4. **The cross-register claim (contribution #2) appears to hold.** No study — English, French, EU-project (QualDeEPC, X-tendo, BPIE mapping), or grey literature — was found that runs a repeat-pair test-retest design on two or more national energy-certificate registers side by side. Cross-country EPC literature that does exist is about scheme/scale harmonisation (the "Babel tower of EPCs" mapping work), not reliability measurement. The defensible wording is close to what the manuscript already states for this specific contribution, but it should stand alone rather than be bundled with the now-refuted "first census-scale" claim.

### Recommended replacement wording

Replace the threefold contribution list (paragraph ending "...three to four orders of magnitude larger than any prior audit") with something like:

> "First, within the England and Wales register, this is — to our knowledge — the first repeat-pair test-retest measurement that explicitly attacks the renovation confound via a short-interval, characteristics-identical restriction and reports the result under that restriction, rather than inferring a measurement-error model from an unrestricted repeat-pair sample as in the largest prior audit, Crawley et al. (2019, n = 1.6 million dwellings). Second, it is the first cross-register measurement we are aware of, with the same design run independently on two national registers of different construction, extending a gap Crawley et al. themselves noted in 2019 ('no equivalent quantification of uncertainty for another country'). Third, it translates the measured noise into flip shares at several named statutory boundaries via Monte Carlo reclassification, rather than a single illustrative threshold-crossing probability."

And correct the Crawley description in both the Introduction and Section 2.1 to state plainly that Crawley et al. use real repeat certificates at large scale (1.6 million dwellings), and that the delta is the renovation-attack restriction, the second register, and the systematic threshold translation — not "empirical versus simulated."

## Closest prior works found (ranked by proximity to the UK-35 construct)

1. **Crawley, J., Biddulph, P., Northrop, P. J., Wingfield, J., Oreszczyn, T., and Elwell, C. (2019). "Quantifying the Measurement Error on England and Wales EPC Ratings." *Energies*, 12(18), 3523. DOI 10.3390/en12183523.**
   Real same-dwelling repeat-certificate test-retest design (not simulation), n = 1.6 million E&W dwellings with exactly two EPCs, 2008–2016 vintage. Reports 48% same band / 33% up / 19% down on the unrestricted sample; fits a semiparametric Gaussian measurement-error model; discusses a single rental-threshold crossing probability (13%, E→F). Single register only; no renovation-attack restriction; no systematic multi-threshold translation. **This is the single most important pre-emption risk for the "census-scale" claim and requires the Section 2.1 rewrite above.**

2. **Hardy, A. L. R., and Glew, D. (2019). "An analysis of errors in the Energy Performance Certificate database." *Energy Policy*, 129, 1168–1178.** (already cited, [6])
   Error-catalogue / internal-consistency study on the E&W register; estimates 36–62% of certificates contain at least one identifiable field error. Not a test-retest design (single certificate against plausibility rules, not paired against a second real assessment of the same dwelling). Manuscript's existing characterisation of this paper is accurate.

3. **Jenkins, D., Simpson, S., and Peacock, A. (2017). "Investigating the consistency and quality of EPC ratings and assessments." *Energy*, 138, 480–489. DOI 10.1016/j.energy.2017.07.105.**
   UK "mystery shopper" study, 29 dwellings, four assessments each plus one reference assessment. Average difference between highest and lowest rating for the same property was 11.1 EPC points; almost two-thirds of dwellings varied by at least two bands. True test-retest design, same construct as UK-35, but tiny N and commissioned rather than register-drawn. **This is a UK-based analogue of the French UFC-Que Choisir audits that the manuscript currently omits from Section 2.1** — it predates and is cited by both Hardy & Glew and Crawley, and is a closer sibling to the "third closest work" category than the manuscript's current framing suggests (it belongs alongside, not instead of, the French consumer-audit citation).

4. **UFC-Que Choisir (2022). DPE reliability mystery-shopper audits.** (already cited, [8]) Confirmed small-N, commissioned, France only. Manuscript's characterisation is accurate.

5. **Yuan, M., and Choudhary, R. (2023). "Energy Performance Certificate renewal — An analysis of reliability of simple non-domestic buildings' EPC ratings and pragmatic improving strategies in the UK." *Energy Policy*, 178, 113581. DOI 10.1016/j.enpol.2023.113581.**
   Real repeat-certificate design comparing original and renewed EPCs of the *same* non-domestic (office) buildings in England and Wales; finds unchanged buildings rated ~10 points better on renewal when the original was already above the regulatory minimum. This is a 2020–2026-vintage successor in the Hardy & Glew / EPC-reliability lineage that uses real repeat pairs (same construct as UK-35) but on non-domestic buildings, single register, no renovation-confound restriction, no cross-register element, no threshold Monte Carlo. Not currently cited anywhere in the manuscript; worth adding to Section 2.1 or the methods-lineage discussion as the most recent same-register precedent, distinguishing UK-35 by domestic-stock scope and the cross-register design.

6. **Filippidou, F., et al. (Dutch retrofit EPC analysis, cited within Crawley et al. as their source [21] for the monotonicity assumption).** Not independently verified in this scan beyond Crawley's citation of it; flagged only because Crawley borrows a renovation-confound handling assumption from this Dutch EPC work, which means a Netherlands-register precedent for at least the renovation-confound problem (though apparently not a full test-retest reliability measurement) may exist and is worth a follow-up check before the Netherlands leg of UK-35 (if unblocked) is written up.

7. **QualDeEPC (EU Horizon project), "D2.1 Report on local EPC situation and cross-country comparison matrix" (2020), and X-tendo, "Energy Performance Certificates: assessing their status and potential" (2020).** Cross-country EPC *scheme* comparisons (methodology, scale design, cost, quality-assurance regime mapping) — not reliability/test-retest measurements. Relevant only as evidence that no EU project has run a cross-register repeat-pair reliability audit; they do not compete with the claim, they corroborate its absence.

8. **No large-scale, register-based (non-mystery-shopper) French DPE test-retest study was found.** The ADEME Observatoire DPE's own numbering design (one unique 13-digit number per certificate, structured to avoid "two diagnostics with the same code") is consistent with the manuscript's own SPEC.md Stage-0 finding that the French replacement-key field does not resolve in the open data — independent corroboration that the French leg's pairing difficulty is a real register property, not a UK-35 construction artefact.

9. **No Scotland, Netherlands, Germany, or Belgium repeat-certificate test-retest reliability study was found** at any scale. The Netherlands Court of Audit finding of "unreliable evidence...approved in 14% of cases" concerns self-reported proof documents used to justify a label, not label-vs-label repeat-assessment disagreement, and is not a competing design.

## On the manuscript's three named nearest neighbours (Section 2.1)

**Not the right three, as currently described** — the *set* of three is defensible (Hardy & Glew, Crawley et al., French consumer audits are genuinely the three closest bodies of work), but:

- The **Crawley et al. description is factually wrong** (see above) and must be corrected before submission; this is an accuracy problem independent of the novelty verdict, and it currently makes the paper's stated delta from Crawley invalid as written.
- **Jenkins et al. (2017)** is a closer sibling to the French UFC-Que Choisir framing than the manuscript currently acknowledges (same "commissioned mystery-shopper, tiny N" category, just conducted in the UK register rather than France) and should at minimum be added as a citation alongside item 3, even if it doesn't change the ranking.
- **Yuan and Choudhary (2023)** is the closest thing to a "Hardy and Glew 2020–2026 successor" that this scan surfaced, and is not currently cited anywhere in the manuscript. It should be added, both because it is a real repeat-certificate design (same construct) and because its absence would look like an incomplete literature scan to a referee who knows the EPC-reliability literature.

## Summary for the record

- Condition 1 (label-vs-label repeat-pair reliability, not accuracy-vs-metered): **pre-empted** by Crawley et al. (2019) and, in miniature, Jenkins et al. (2017) and Yuan & Choudhary (2023).
- Condition 2 (census/large-register scale, not mystery-shopper): **pre-empted** by Crawley et al. (2019) at 1.6 million dwellings — larger than UK-35's English leg.
- Condition 3 (cross-register / cross-country comparison): **not pre-empted** by anything found in this scan; this is the genuinely defensible novel element.
