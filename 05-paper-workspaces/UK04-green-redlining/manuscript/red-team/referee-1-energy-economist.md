# Referee Report — Referee 1 (Energy Economics)

**Manuscript:** "Green Redlining or Rural Reality? Energy Performance, Deprivation, and the Geography of Mortgage Credit in England and Wales"
**Journal:** Energy Economics (Elsevier)
**Referee profile:** senior energy economist; buildings policy, energy-efficiency regulation, housing
**Date:** 16 July 2026

---

## Summary of the paper

The paper assembles an open-data panel of 318 English and Welsh local authorities linking EPC lodgements, deprivation, Price Paid transactions, UK Finance postcode-sector mortgage balances (to 2021Q4), possessions, and the ONS rural–urban classification. It reports four facts: (i) a modest deprivation gradient in D-or-below certificate shares (53.0% → 56.7% across IMD deciles); (ii) an F/G tail that is rural rather than deprived (corr 0.68 with rural postcode share; the deprivation coefficient flips positive conditional on rurality); (iii) a cross-sectional association of −0.124 to −0.180 log points of outstanding mortgage credit per lodged certificate per SD of D-share, conditional on deprivation, across six denominator treatments; and (iv) a pooled +2.0–2.4% per-SD transactions response in the four months after the 21 January 2026 announcement of the 2030 EPC-C rental mandate. Two MEES-2018 event studies fail joint pre-trend tests (F = 8.4 and 8.0) and are reported as descriptive.

## Overall assessment

This is an unusually well-documented manuscript. The pipeline reproduces bit-identically under independent audit, every coefficient in the text matches the archived regression printout, references have been independently verified, and the claim discipline (associational wording, disclosed power limits, failed pre-trend tests reported rather than buried) is well above the norm for policy-adjacent distributional work. The rural reversal of the F/G–deprivation gradient (§6.1) is a genuine and policy-relevant contribution, and the 2026 announcement window, whatever its present power, stakes out a design that the field will re-run.

The paper nevertheless cannot be published in its current form, for one central reason and several subsidiary ones. The central reason: the headline quantity — outstanding mortgage credit per lodged EPC certificate — is not, as named and interpreted, an economically meaningful measure of *credit allocation*, and the paper's six-specification robustness suite defends it against the wrong attack. The suite convincingly shows the result is not a *denominator* artefact (the population-denominator and free-denominator specifications settle that). It does nothing to show the result is a *credit* fact rather than a house-price, tenure, and rurality fact. Most strikingly, the credit regression (equation 2, Table 2) never includes the rurality control that the paper's own Section 6.1 shows is the dominant geography of low-rated stock — the title asks "Rural Reality?" and then declines to ask that question of its own headline regression. Until that is fixed, Sections 6.2, 7.1 and 7.2 overclaim.

I recommend **major revision**. All the required analyses are feasible within the paper's own open-data architecture; none requires restricted data.

---

## MAJOR comments

### M1. The headline credit fact: robust to denominators, not yet interpretable as "credit allocation" — the survival question

The paper's abstract calls this "a credit-quantity gradient with direct implications for mandate design", and §1 (fourth-paragraph sequence, finding three) states: "mortgage credit is already allocated away from low-EPC areas conditional on deprivation; this is the robust distributional fact." I accept, on the strength of specifications (2) and (3) of Table 2, that the negative β_D is **not** a certificate-denominator artefact: log(lending) with a free log-certificates control gives −0.124, and lending per resident — which involves no certificate denominator at all — gives −0.173. The audit's concern (43/296 LAs above one certificate per dwelling; non-classical error correlated with both regressors) is genuinely met by those two rows. Credit per lodged certificate is an awkward, hybrid quantity — a partial-coverage stock of £ balances divided by a cumulated count of certification *events* — but the finding does not stand or fall on it.

What the suite does not address is what the association *is*. Outstanding balances are price × leverage × mortgaged-tenure share. Three confounders are first-order, all measurable in the paper's own data or in open data, and none is controlled:

(a) **Rurality.** Section 6.1 establishes that low-rated stock is primarily rural (corr(F/G, rural) = 0.68; R² = 0.49) and that rural LAs are less deprived (corr = −0.42), so the IMD control does not proxy rurality. Rural areas have older owners, higher outright ownership, lower prices and thinner mortgage markets for reasons wholly unconnected to lender treatment of energy labels. **Required:** add z(rural share) to every row of Table 2. If β_D collapses, the headline fact is "rural areas carry less mortgage debt", the paper's title question answers itself, and §§6.2/7.1/7.2 must be rewritten around that answer. If β_D survives, the paper is substantially stronger. Either way this single regression is decisive and its absence is the manuscript's most conspicuous omission.

(b) **House-price levels.** Lower-rated areas are cheaper areas; balances scale with prices. The monthly panel already contains LA median prices (used in equation 3). **Required:** a specification controlling log median price (2021 cross-section), and/or lending normalised by an estimate of local housing value, so the reader can see how much of −0.14 is a price gradient rather than a quantity gradient. Absent this, the phrase "credit-quantity gradient" (abstract, §7.1, §9) is not established: £ balances are not quantities.

(c) **Tenure mix.** Census 2021 tenure shares (outright, mortgaged, social, private rented) are open at LA level. Social and outright-owned dwellings carry no mortgage; their geography correlates with both regressors. **Required:** tenure-share controls, or an explicit demonstration of why they cannot be included.

(d) **Spatial structure.** N = 296 cross-section with HC1 errors and no regional structure. London alone (33 boroughs: lowest D-shares, extreme lending levels) could carry a large share of the gradient. **Required:** region fixed effects (9 English regions) and a drop-London row; ideally Conley or region-clustered standard errors as a robustness footnote.

(e) **Numerical accuracy of the headline range.** "12–18% less" converts log points to percent incorrectly at the top end: exp(−0.124) − 1 = −11.7% and exp(−0.180) − 1 = −16.5%. The correct percent band is roughly 12–16.5% (the −13% conversion of the headline −0.140 is done correctly in §6.2). Fix in the abstract, highlights, §1, §6.2, §7.1, §9 and the visual abstract.

(f) **Diagnostic consistency.** §4 reports "27 of 296 English LAs exceed one certificate per 2.3 residents by 2021Q4"; the audit (AUDIT.md §2c) reports 43 of 296 LAs above one certificate per approximated *dwelling*. Report the dwelling-based 43/296 figure (or both, with the approximations stated); as it stands the manuscript quotes only the smaller number.

To be clear about the standard I am applying: I am *not* asking the paper to identify lender behaviour — §6.2 already concedes, correctly, that the cross-section "cannot distinguish lender behaviour from demand composition, tenure mix, price levels, or transaction frequency". I am asking the paper to stop using allocation language ("credit is already allocated away from low-EPC areas") for an association it has not conditioned on the paper's own preferred alternative geography (rurality), on prices, or on tenure. Either run the controls and let the language follow the result, or rename the fact throughout as a *mortgage-debt-intensity* association.

### M2. The 2026 announcement study must pass the paper's own pre-trend bar — at present it visibly does not

Section 6.4 calls the 2026 design "the cleaner design". The paper imposes joint pre-trend tests on both MEES outcomes and demotes them to "descriptive" when they fail. No joint pre-trend test is reported for the 2026 design. On the paper's own Table A3, four of eleven pre-announcement transaction coefficients are individually significant (2025-02: −0.0262*; 2025-03: −0.0830*; 2025-04: +0.0608*; 2025-06: −0.0256*), and two of those are *not* SDLT months. A joint Wald test on the eleven (or, ex-SDLT, nine) pre-announcement interactions will very likely reject a flat pre-path. By the standard the paper applies in Table 3, the 2026 DiD would then also be "descriptive".

The price outcome is worse. Table A3's price pre-path is a near-monotone relative *uptrend* in high-D areas across 2025: −0.029 (2025-04) → −0.022 → −0.029 → −0.018 → −0.018 → −0.019 → −0.009 → −0.004 → base 0 (2025-12). The pooled post-announcement price coefficient (+0.010 to +0.015, strengthening as months are dropped — Table 4) is exactly what a continuing pre-existing differential trend would produce with no announcement effect at all. As written, §6.4's "the price coefficient ... strengthens as contaminated months are removed" presents a trend artefact as a robustness virtue.

**Required:**
1. Report joint pre-trend tests for the 2026 design (transactions and price), full-window and ex-SDLT, exactly as for MEES, and apply the same descriptive/causal labelling rule symmetrically.
2. Add a robustness row including a z(D-share) × linear-month-trend term; report whether the pooled post coefficients survive a differential-trend control. This is the single most informative check available in a 17-month window.
3. Acknowledge that with one pre-year, differential *seasonality* by D-share (rural spring-market cycles) is not absorbed by month fixed effects and cannot be separated from the announcement in this window.
4. Delete or heavily qualify "the cleaner design"; "cleaner event date" is defensible, "cleaner design" is not while the pre-path looks like this.
5. The transactions result may survive points 1–2 in weakened form (+2% pooled, individually insignificant months, upper bound of interest). If it does, it is worth reporting as the disclosed first reading the paper already frames it as. If the price result does not survive the trend control — and Table A3 suggests it will not — drop the price column from the headline claims (abstract: "with a smaller positive price coefficient") rather than caveating it.

This is not a request to cut §6.4. A dated, national, differentially binding announcement observed in open monthly data is precisely what this journal's readership wants first estimates of, and the honest four-month reading has value. But the paper cannot demand F-tests of MEES and hand the 2026 design a pass.

### M3. The rural-incidence policy conclusion outruns the evidence: F/G is not the 2030 margin, and the whole stock is not the PRS

Section 7.2 opens: "The rural margin is the binding one. Because the F/G tail loads on rurality ... the 2030 mandate's exemption and support architecture will bind hardest in rural private rented stock." Two gaps sit under that sentence.

First, **band mismatch**. The 2030 mandate binds all D-or-below private rented stock; F/G is the MEES margin, ~7% of certificates, while D-or-below is ~55%. The paper demonstrates the rurality of F/G (β_rural = +2.15 pp, R² = 0.49) but never reports the rurality gradient of the D-or-below share — the actually mandate-exposed mass. Appendix Table A4 has share_D_below ~ z(IMD) but no rural-augmented version. **Required:** report share_D_below ~ z(IMD) + z(rural) alongside the F/G version. If D-share rurality is weak, the "rural margin is the binding one" claim holds only for the (small, deepest-retrofit-gap) tail and §7.2 must say so; if strong, the claim is properly grounded.

Second, **tenure mismatch**. Every exposure measure in the paper is computed over the whole certificate stock, but the mandate is PRS-only, and PRS concentration is characteristically urban. Rural F/G stock is disproportionately owner-occupied; the geography of *PRS* F/G (or PRS D-or-below) stock may differ materially from the geography the paper maps. The manuscript nowhere flags this wedge; §7.3 even lists "heterogeneity by private-rented-sector share" as a future extension, implicitly conceding the gap. **Required:** either (a) bring in an open tenure-resolved source (Census 2021 PRS shares by LA at minimum, interacted with the composition measures; the English Housing Survey and the fuel-poverty detailed tables provide tenure × band national splits that can bound the wedge), or (b) rewrite §7.2's incidence claims as conditional: "if the tenure mix of low-rated stock is similar across the rural gradient, then ...". As written, the paper's strongest policy sentence rests on an untested composition assumption.

### M4. The MEES event studies: a failed pre-trend test is a dead design, and the current presentation still gives it a pulse

The paper's treatment of the MEES designs is more honest than most — the joint F-tests are computed, reported prominently, and the estimates labelled descriptive, with Roth [35] and Malani & Reif [36] correctly cited. But Table 3 still prints pooled DiD coefficients with standard errors and p-values (< 0.0001) in the main text under a "Verdict: descriptive" column. Experience says exactly those numbers will be quoted as effects ("MEES raised transactions 2.7% and cut lending 1.9%") regardless of the label. A failed pre-trend test is not a caveat on an estimate; it removes the estimate's interpretation entirely — what remains is the *path*, not the β.

I do not think the MEES material should be cut wholesale: the lending pre-path (Figure 2b) is a substantive descriptive finding that connects the 2021 cross-section to a decade-long drift, and it belongs in the paper. I require restructuring rather than deletion:

1. **Remove the pooled MEES DiD coefficients from the main text** (Table 3's β/SE/p columns) or move them to the appendix with the 2020-phase estimates. Keep the event-study figure and the joint pre-trend tests in the main text. The main text should report paths and F-tests, not doomed βs.
2. **Do something constructive with the anticipation problem, or claim less.** The 2015 Regulations are the information event; 1 April 2018 is a compliance date announced three years earlier. Two feasible options: (a) re-anchor an event study on the March 2015 making of the Regulations (the quarterly panel reaches back to 2013 for lending and 2015 for PPD — even a lending-only 2013–2018 window would test whether the drift predates the *announcement*, which is the economically interesting question §6.3 currently speculates about); (b) apply Rambachan–Roth-style honest-DiD sensitivity bounds so the reader sees what magnitude of post-2018 effect would survive the observed pre-trend violation. Either would convert "descriptive" from a shrug into a bounded statement.
3. **Test the mundane alternative for the lending drift.** §6.3 interprets the monotone lending pre-path as "lenders and borrowers responding to the signal of impending efficiency regulation (or to correlated fundamentals)". Given corr(F/G, rural) = 0.68, the leading correlated fundamental is simply differential rural credit growth 2016–2021. Add z(rural) × quarter interactions to the lending event study: if the F/G path survives a rural path, the efficiency-signal reading gains real support; if it is absorbed, §6.3 and the §7.1 sentence "the MEES lending pre-path shows this gradient deepening smoothly" must be re-attributed to geography, not to energy labels.
4. The pre-trend tests are run on the binary top-quartile event study while the disqualified DiDs are continuous-treatment. Report the continuous-treatment event study (z(F/G) × quarter) and its joint test for consistency, or state why the binary version is the right test of the continuous design.

### M5. Reconcile the two descriptive nulls/paths with the adjacent literature — including this journal's own upstream paper

The MEES price DiD is a precise null (−0.0028, SE 0.0030) and passes its pre-trend test (F = 1.9, p = 0.064) — arguably the only clean MEES estimate in the paper — yet the manuscript never reconciles it with Ferentinos, Gibberd & Guin (2023, *Energy Economics*) [8], which found £5,000–£9,000 price effects on affected properties and which the paper cites as "directly upstream". The reconciliation is straightforward and should be stated with arithmetic: F/G properties are ~7% of certificates; a £5–9k effect on ~£150–250k properties is a 2–5% property-level effect; diluted into an LA *median* price it implies a movement of well under half a percent, below this design's resolution. As written, a careless reader concludes the paper contradicts [8]; a sentence of back-of-envelope aggregation shows it is consistent with — indeed powerless against — [8]. Symmetrically, state clearly that the LA-level design cannot detect property-level capitalisation, so the price nulls (2018 and 2026) are statements about area aggregates only. This matters for §7.2's "differential turnover, not yet differential prices": at this resolution the paper could not have seen the prices moving.

---

## MINOR comments

1. **Rurality measure.** RUC11 rural share of *postcodes* (mean 0.243) is not rural share of households or dwellings; postcode geography over-weights sparse areas. Use the population- or address-weighted rural share, or the ONS LAD-level RUC 2011 category (Mainly/Largely/Urban), at least as a robustness check for §6.1 and for the new controls under M1(a).
2. **Population denominator vintage.** Specification (3) divides 2021Q4 lending by the population field carried in the IoD2019 file (mid-2015 vintage). Six years of differential population growth is non-trivial; use ONS mid-2021 LA population estimates (open) or note the vintage explicitly.
3. **Highlights length.** Elsevier caps highlights at 85 characters including spaces; at least two bullets (the 12–18% bullet and the pre-trend bullet) exceed it. Also propagate the corrected percent band (M1e).
4. **Abstract scope slip.** "all 27.4 million domestic certificates lodged in England since 2008" — the paper's map is England *and Wales* (318 LADs), while the 27.4M figure is England-only (§4, A4). Make the abstract's coverage statement match.
5. **Possessions regression denominator.** Claims per 1,000 lodged certificates inherits the certificate-denominator problem the paper diagnoses elsewhere; add a per-population (or per-dwelling-estimate) robustness line so the §6.2/7.2 "possessions load on deprivation, not EPC" claim is denominator-proof.
6. **Table 3 degrees of freedom.** "F(8, ·)" — report the second degree of freedom (cluster count − 1 or the statsmodels df_denom) rather than a dot.
7. **Window mismatch presentation.** The pooled MEES DiD window is 2015Q1–2019Q4 (N = 6,360) but Figure 2a and the event study run 2016Q1–2019Q4 (N = 5,088). One clarifying sentence in §5 (the ES drops 2015 because the eight pre-quarters start 2016Q1) would prevent referees' arithmetic from failing, as mine initially did.
8. **Sector→LAD allocation.** Postcode sectors straddle LA boundaries; state the assignment rule (modal postcode? centroid?) and the share of lending in straddling sectors, since this is measurement error specific to the lending variable.
9. **"First" claims.** "the first national, fully open-data mapping" and "the first market-response estimates for the January 2026 announcement" — the first is plausible but should be softened to "to our knowledge"; descriptive EPC-deprivation mapping exists in the grey literature (fuel-poverty statistics, CSE/UCL mapping work), and the claim as worded invites a counterexample hunt.
10. **UK Finance reuse terms.** The manuscript is candid that reuse terms are "pending written confirmation" (§4, §Data availability). For Elsevier this is not a caveat but a precondition: the journal's data-availability check will require the confirmation in hand at acceptance. Resolve before resubmission.
11. **Wales rank check.** §6.1 reports Spearman ρ = 0.089 as "no meaningful rank correlation"; given WIMD ranks run low = deprived, state the sign convention in the text (the printout does; the manuscript does not), otherwise the sign is uninterpretable to the reader.
12. **Visual abstract.** Centre panel inherits the "12–18%" band (M1e) and the "six denominator treatments" framing; if the M1 controls change the headline band or its name, regenerate.

---

## Requests summarised (what I need to see in a revision)

1. Table 2 re-run with z(rural), log median price, Census-2021 tenure shares, region FE, and drop-London rows; headline language ("credit-quantity", "allocated away") revised to follow whatever survives. Percent band corrected; 43/296 diagnostic reported. (M1)
2. Joint pre-trend tests and a z(D)×trend robustness row for the 2026 design, with symmetric descriptive/causal labelling; price claims dropped or demoted if trend-contaminated; "cleaner design" removed. (M2)
3. share_D_below ~ z(IMD) + z(rural) reported; §7.2 incidence claims either supported with tenure-resolved evidence or rewritten as conditional. (M3)
4. MEES pooled βs out of the main text; 2015-announcement re-anchoring or honest-DiD bounds; z(rural)×quarter check on the lending drift. (M4)
5. Aggregation reconciliation with Ferentinos et al. (2023). (M5)
6. The twelve minor items.

## Recommendation

**Major revision.**

The data infrastructure, reproducibility, and candour are exemplary, and two of the four claimed facts (the modest deprivation gradient; the rural F/G reversal) are solid and useful. But the headline credit fact is currently defended against the artefact critique and not against the interpretation critique — its most obvious confounder is the paper's own titular alternative — and the 2026 study is exempted from the pre-trend discipline the paper imposes on itself elsewhere. Every fix I require is computable from the paper's existing open-data pipeline. If the credit gradient survives rurality, price, tenure and region controls, this becomes a strong Energy Economics paper; if it does not, the authors have the audit culture to report that too, and the paper survives in a more modest, more accurate form.
