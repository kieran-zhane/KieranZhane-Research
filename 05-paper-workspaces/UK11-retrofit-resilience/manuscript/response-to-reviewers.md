# Response to Reviewers — UK-11

Manuscript: "Retrofitting the Metric: Energy-Efficiency Subsidies and the Reflexivity of England's Fuel-Poverty Indicator" (previously "Retrofitting the Metric: What Britain's Energy-Efficiency Subsidies Do and Do Not Change")

Referees: R1 (ecological economist), R2 (econometrician), R3 (editor). All three recommended major revision. Date: 16 July 2026. Governing adjudication: `ADJUDICATIONS.md` §A4 and §A5. All numbers cited below are from `RESULTS.md` Rev 3 and `data/processed/redteam_summary.json`.

---

## 0. Summary: what the referees did to this paper

All three referees, from three disciplinary angles, independently identified the same defect: the paper's own corrected account of the measurement machinery (the small-area model predicts local rates from static attributes that retrofit cannot change) was inconsistent with its interpretation of its own local-authority estimates. All three prescribed the same test: region-by-year fixed effects.

We ran it, together with the baseline-attribute-by-year controls R3 specified. The headline did not survive.

| Specification | b (pp per +100 measures/1,000 hh) | se | p |
|---|---|---|---|
| LA + year FE (the published headline) | −1.759 | 0.315 | < 0.001 |
| Plus region × year FE | −0.920 | 0.223 | < 0.001 |
| Plus IMD 2019 × year | +0.106 | 0.325 | 0.744 |
| Plus baseline fuel poverty × year | +0.585 | 0.269 | 0.031 |
| Full battery | +0.175 | 0.174 | 0.314 |

The estimate halves under region × year and dies under attribute × year, retaining −10.0% of baseline with the sign reversed. Conditioning on baseline fuel poverty alone flips it positive and significant, which is the signature of convergence by baseline level rather than of local delivery. The group-time design agrees: residualising on region × year cuts the ATT from −0.757 to −0.275.

Three further computations compound it. The definitional band (0.87 to 3.88 pp) contains the −1.76 pp headline, so the data cannot reject that the entire effect was reclassification. The possessions MDE (0.415 claims/1,000) requires treated households' claims to fall 245% of baseline, so the null is uninformative. And TWFE places 72.4% of its weight on the 51 always-treated authorities the group-time design excludes, so the reported "corroboration" was never apples-to-apples.

Per §A5, the evaluation paper is withdrawn and the paper is rebuilt as the measurement-critique paper the data supports. We have not softened the headline into "suggestive evidence": the battery returns p = 0.314 with the sign reversed, and the manuscript says so in the abstract, Section 6.2, Section 7.1, and the conclusion. We are grateful to all three referees; the paper is more honest and, we think, more useful than the one submitted.

**Four referee assertions were corrected by the pipeline** (16 of 20 verified exactly). All four are documented in §5 below. In three of the four the correction strengthens the referee's own point.

---

## 1. Referee 1 (ecological economist)

### MAJOR 1. The corrected measurement mechanism is inconsistent with the LA-level causal narrative. Run region × year FE; rewrite §7.1.

**Accepted in full; this is the change that reorganised the paper.**

- (a) Data-generating-process paragraph added as new Section 5.1 ("What the indicator can register"), stating precisely which channels local delivery can and cannot reach the published local estimate through: it cannot reach it directly; it reaches it only via the regional total (allocated across authorities by static attribute profiles) and via annual re-estimation. Section 3 carries the same account in the policy setting.
- (b) Region × year FE estimated, and the attribute × year controls R3 asked for. Result in Table 4 and Figure 4: **the headline does not survive** (−1.759 → −0.920 → +0.175, p = 0.314). Reported as the paper's governing result (Section 6.2), not as a robustness check, exactly as you framed it: this is a decomposition of the measurement channel. Your prediction that either outcome would be informative was right; the outcome was the destructive one.
- (c) §7.1 rewritten. The LA-level causal narrative is gone. The Band C removal argument is now made only where it is true (household definition; national and regional totals), and the LA estimates are characterised as "the official model's spatial allocation of a national decline across authority types that happen to correlate with delivery."
- (d) Event-time/calendar-time collinearity now conceded for the CS design, not only for Figure 3 (Section 6.3, Table 7: e = +3 and +4 are identified from calendar 2023–24 by a cohort that is never pre-tested).

### MAJOR 2. The possessions null is underpowered on a contaminated proxy; the asymmetry is overdrawn.

**Accepted in full. Your arithmetic was right and your conclusion is now the paper's.**

- (i) Formal MDE and dilution arithmetic added (Section 5.4 method, Section 6.5 and Table 9 results). Landlord MDE = 0.415 claims/1,000, requiring a **245%** fall among treated households: the design could not detect complete elimination of possession risk. Your central claim is confirmed and computed (`K_landlord_mde_exceeds_elimination = True`).
- (ii) Claim-type decomposition and moratorium exclusion added (Table 9, Appendix Table A5). You were right that pooling matters, though not in the direction expected: the pooled null conceals arrears-driven −0.223 (p = 0.017) and accelerated s.21 +0.199 (p = 0.028), which nearly cancel.
- (iii) The asymmetry language is withdrawn throughout. "Does not respond at all" is gone; the Highlights bullet is gone; the abstract now says hardship "cannot adjudicate" with the 245% figure; Section 6.5 is retitled "Hardship is unmeasured, not unchanged."
- (iv) The exhaustiveness claim is qualified. Ofgem's debt and arrears indicators are cited [43] and explicitly described as supplier and national level, not authority level, hence unusable in this design and flagged as the obvious target for future work (Sections 2.3 and 6.5).
- (v) The thermal/capability point is now made explicitly in Section 6.5 and Section 7.1: "a retrofit that lets a household keep warm without rationing is hardship relief that every financial-distress measure used here scores as a null." The design is described as bounding "the severe financial-legal margin," never "hardship."

### MAJOR 3. Quantify "partly by definition".

**Accepted; this became one of the paper's two central results.** New Section 5.3 (method), Section 6.4 and Table 8 (results). Equation (3) gives mechanical exits as h·s·f/10. Result: **pure-reclassification band 0.87 to 3.88 pp, which contains the −1.759 pp headline** (`headline_inside_band = True`). Your reading is now the paper's claim, in your own words: the data cannot reject that the entire measured effect is definitional. Per §A4 the adjective changed from "partly definitional" to "indistinguishable from wholly definitional."

Your band (~1–3 pp) agrees with our computed 0.87–3.88 pp, but by an offsetting-errors route; see §5 below for the two corrected inputs. The limits are stated rather than hidden: the ECO band matrix is not published in any edition (`J_eco_band_matrix_published = False`), so s is a labelled grant-scheme analogue, and f is not published at all and is entered as a grid.

### MAJOR 4. Capabilities/energy-justice literature; credit prior recognition; bound the generalisation.

**Accepted in full.**

- (a) Added: Day, Walker and Simcock [25] on capabilities, which now supplies the paper's explanation for why an efficiency-defined indicator and experienced deprivation decouple; Middlemiss and Gillard [26] on lived experience; Sovacool and Dworkin [27] on energy justice; Porter [29] and Merry [30] on the sociology of quantification. Section 2.1 now carries a paragraph on each, and the capabilities point does real work in Sections 6.5 and 7.1 rather than sitting in the literature review.
- (b) Prior recognition credited. Section 2.1 now states the circularity "has been noticed in UK policy commentary and grey literature since the metric change, including in the Committee on Fuel Poverty's annual reporting" [28], and that "we do not claim the observation as ours." The contribution is located as first quantification, not first observation.
- (c) Generalisation bounded and evidenced, not asserted. New Section 7.3 names the instruments (2023 Commission Recommendation on energy poverty [9]; EED recast [10]; EPBD recast [11], whose band apparatus we verified) and identifies the design margin by contrast: expenditure-based (2M, hidden energy poverty) and self-reported (EU-SILC) indicators are not reflexive to retrofit. The abstract's generalisation is now earned by that section rather than gestured at.

### MAJOR 5. The distributional analysis omits the cost side.

**Accepted in full, and computed.** New Section 6.6 and Appendix Table A6, from published supplier-reported costs (HEE 2025 ed T5.1) over GB households.

- (i) Levy stated: **£57.23 per GB household-year (2023–25 mean)**; cumulative programme cost 2013–2025 **£11.32bn**; ECO4-era **£1.63bn/yr**. Note this materially corrects your figure; see §5.
- (ii) The net effect is now framed as the delivery gradient minus levy incidence.
- (iii) "The distributional side is unambiguous" is **withdrawn** in terms.
- Your Goodhart point is adopted and is one of the paper's better paragraphs: because LILEE's income arm is net of modelled fuel costs, the levy pushes households toward the indicator on the income arm while retrofits push them out on the efficiency arm, so "the indicator nets two opposing arms of the same policy and reports the difference as progress."
- **We decline to sign the regressivity.** Per §A5 the incidence by decile is not computable without LCFS/NEED consumption-by-decile data. Section 6.6 states the direction is widely held but "we have not computed that incidence here and do not assert it." Reporting an unsigned quantity as regressive would be the same error the paper criticises.
- Smaller items: (a) the ecological caveat now bounds the equity claim (Section 6.1 states it licenses claims about areas, not households, and leans on the eligibility rule for household-level progressivity); (b) quintile construction is by LA count on the 296-authority cross-section, and the unweighted IMD means for merged authorities are disclosed in Table A4 as affecting approximately 10 authorities.

### R1 minors

1. Highlights causal verb: fixed. All five Highlights are rewritten; the old bullet 2 no longer exists.
2. Abstract "recovered by differencing": fixed. Section 4 now states "Only the flows are recovered by differencing; the cumulative total is read directly from the published edition."
3. Positive flow coefficients: accepted, and now consistent with the paper's thesis. Section 6.2's convergence finding supersedes the old "too noisy" reading.
4. CS threshold sensitivity and control composition: done (Tables 5 and 6). The ATT doubles (−0.62 to −1.26, factor 2.02).
5. Figure 2 units: fixed. The caption now states the conversion explicitly ("equivalently −0.523 per 10 measures as in Table 3").
6. Reference [50] "21st Edition" vs DOI `-22`: **this is a correct citation that you read as an error, and that is our fault for not annotating it.** DataCite confirms the suffix and edition label are offset by one (`-22` = 21st Edition, 2026; `-21` = 20th; `-20` = 19th; `-23` does not exist). Reference [62] now carries a clarifying note. Per §A4, a correct citation a referee reads as wrong still costs credibility.
7. Fixed denominator: disclosed in Section 8 as before. Not re-run with mid-year estimates: with the headline withdrawn, the denominator sensitivity no longer bears on any surviving claim.
8. Title/scope "Britain": fixed. See R3 MAJOR 5.
9. "The 2019 move from LIHC to LILEE": fixed. Sections 2.1 and 3 now say the metric was adopted in the 2021 strategy and applied from data year 2019.

---

## 2. Referee 2 (econometrician)

We record with thanks that you re-ran `03_analysis.py` in an isolated copy and regenerated `analysis_summary.json` byte-identically. As with the earlier audit, no computational error was found. The failures were inferential, and they were ours.

### M1. CS assumes unconditional parallel trends between groups the paper's own r = 0.70 disqualifies.

**Accepted.** Your balance figures reproduce exactly (never-treated IMD 15.89 vs treated 22.21 vs always-treated 27.98; all four AGREE). Table 6 now reports the balance in the manuscript.

- (b) Region × year FE: run, and decisive (Table 4). The CS design residualised on region × year falls from −0.757 to −0.275 (boot se 0.130, p = 0.034), a 64% attenuation.
- (c) Balance table: added (Table 6).
- (a) Doubly-robust conditional group-time estimation: **not run, and we state why rather than claim it as pending.** With the TWFE headline reversed under the battery and the CS estimate attenuating 64% under region × year alone, a conditional CS estimate would refine a quantity the paper no longer claims. Your framing was that if the estimates do not survive, "that is itself a finding consistent with the paper's thesis." That is what happened, and it is now the paper.
- Your asymmetry charge is upheld and removed: the CS design is no longer promoted to "the paper's main internal-validity result" while Figure 3 is demoted. Section 6.3 now applies the same scepticism to both, and Figure 3's caption states the contrast does not survive the battery.

### M2. Pre-trend evidence does not cover the driving cohort.

**Accepted in full; confirmed by independent recomputation.** Table 7 now reports the full composition.

- (a) Per-event treated counts and cohort-to-calendar mapping: added (Table 7).
- (b) **Cohort 2020 contributes zero pre-onset placebos** (`L_cohort2020_contributes_zero_placebos = True`): stated explicitly in Section 6.3. It supplies 43 of 87 treated authorities and is the sole source of e = +4.
- (c) Power quantified: per-event MDEs 0.58 to 1.17 pp, larger than the −0.757 ATT the test is meant to protect. The manuscript states "a test that cannot detect a pre-trend the size of the effect licenses nothing." Rambachan–Roth sensitivity [49] is cited as the right next step for designs that survive this scrutiny, with the observation that ours does not, so bounding an estimate we withdraw would be misplaced precision.
- (d) "Clean pre-trends" is withdrawn in terms (Section 6.3), as is the abstract's "insignificant pre-trends." Your reading of the e = −1 placebo (−0.367, half the ATT, same sign) is now in the text as consistent with anticipation or differential trends.

### M3. The p75 binarisation is consequential; no sensitivity reported.

**Accepted; your figures reproduce exactly.** All three of your threshold values AGREE with our independent recomputation within 0.005 pp (−0.624 / −0.757 / −1.257 at p70 / p75 / p80). Table 5 reports the range with bootstrap SEs and cohort composition. Per the coordinator's instruction the paper now reports **the range −0.62 to −1.26 (a factor of 2.02) wherever the CS estimate appears, never a point estimate**. The excluded always-treated group is characterised (Table 6) and the estimand-scope sentence is in Section 8: "Neither estimator describes the effect of ECO."

### M4. The two claims about the outcome's construction are in tension.

**Accepted; this is R1 MAJOR 1 and R3 MAJOR 2, and all three of you were right.** We verified the description against [54]: the model's six predictors are static attributes (tenure, dwelling age, household composition, Mosaic, dwelling type, region), constrained to regional totals and re-estimated annually. We are in the world where the small-area model does **not** incorporate LA-level EPC data, so the definitional coupling operates on the totals, not locally, and the LA estimates are allocation. Section 5.1 says which world we are in and derives the consequence. The Section 7.2 "delivery-linked measurement" recommendation is rewritten accordingly (now Section 7.4, "Publish the decomposition, because only the department can"): it no longer presumes the LA estimates can be decomposed, and instead asks DESNZ to publish the ECO band matrix and the LILEE status of treated households, which is what would convert our band into an estimate.

### M5. "Sign, significance, and dynamics all match" overstates the agreement.

**Accepted; your implied-dose computation reproduces exactly** (all five values AGREE within 0.02 pp). Section 6.3 now reports the comparison in your terms: agreement within 0.10 pp at e = 0 to +2 (ratios 1.16, 1.25, 1.06), divergence of **2.00× and 2.17×** at e = +3 and +4, which are exactly the cells identified from calendar 2023–24 with no pre-tested cohort. Your sentence is now the paper's: "the designs agree where the data can discipline them and diverge exactly where differential-shock confounding would appear." The claim of full agreement is withdrawn.

### R2 minors

1. Causal-language leak in Highlights: fixed (all Highlights rewritten).
2. Table 5 skeleton: added as Table 7 (counts, cohorts, calendar years).
3. Positive flow coefficients: accepted; superseded by the convergence finding (Section 6.2).
4. Possessions MDE context: done at length (Table 9). PPML not run: with the design's MDE exceeding complete elimination of the outcome, the functional form is not what limits inference, and we prefer to state that than to add a specification that cannot change the conclusion.
5. Percentile bootstrap CIs: not added. The normal-approximation p-values are retained and labelled, and the estimates they attach to are now reported as a range (Table 5) rather than as point estimates, which addresses the underlying concern.
6. Figures: Figure 2's caption now states the fitted line is estimated on unbinned data and gives the unit conversion. Figure 3's dangling 2025 axis tick is a cosmetic issue in `04_figures.py` that we have **not** re-run, since the figure is now demoted to descriptive support; we flag it as an outstanding cosmetic fix rather than claim it done.
7. Replication-package hygiene (stale docstring in `03_analysis.py`): noted as outstanding; `code/` is untouched by this revision, which changed only the manuscript, the visual abstract, and this memo.
8. Keep the rejected instrument: kept, compressed into Section 5.5 with Table A2 carrying the detail, as you suggested.
9. Timing assumption: stated in Section 8 ("ATT(g,g) mixes partial exposure").
10. IMD for merged authorities: noted in Table A4 with the approximate count (~10 authorities).
11. The floored Oxford cell: no action needed, as you say; retained in Table A1.

---

## 3. Referee 3 (editor)

### MAJOR 1. Reframe for this journal or send elsewhere.

**Accepted in full; the paper is restructured around the concept.**

- Abstract is concept-first. It opens: "When a poverty indicator conditions on the attribute a subsidy upgrades, the subsidy improves the indicator partly by construction, and whether it relieves the deprivation the indicator represents becomes a question the indicator cannot answer." England/LILEE/ECO arrive as the test case in sentence three. It carries three headline numbers, not seven, and is within the 250-word cap.
- §1 inverted. It now opens on the general configuration, not on Boardman-to-Hills. The literature history moved to §2.1.
- **Contributions stated explicitly as three** (§1): conceptual (metric-embedded treatment as a structural property), data (the first delivery-linked LA panel of ECO via edition-differencing), and empirical/methodological (naive evaluation recovers targeting; the definitional band; the MDE bound). The "split question" framing device is gone.
- Generalisation subsection added as your condition of recommendation: **§7.3**, mapping the reflexivity onto the EU instruments and identifying the non-reflexive contrast class.
- §7.4's recommendations are re-addressed "to any government operating an efficiency-conditioned deprivation metric, with England as the worked example."

### MAJOR 2. The measurement-transmission puzzle.

**Accepted; you called the outcome correctly.** You wrote that if the coefficient survives (a) and (b) the paper is materially stronger, and if not, "the paper's thesis survives in amended form" and "the abstract and Sections 6–7 must change." It did not survive: region × year halves it, attribute × year reverses it (Table 4, Figure 4). The abstract, Sections 6 and 7 are rewritten accordingly. Your channel (b) diagnosis was precisely right: IMD × year alone is sufficient to kill the estimate (+0.106, p = 0.744), which is the attribute-composition channel doing exactly what you predicted.

### MAJOR 3. Quantify the definitional component.

**Accepted.** Your exits-per-measure arithmetic reproduces: the headline implies **0.176 LILEE exits per measure** (your 0.18; AGREE). Section 6.4 and Table 8 present the calculation. The band covers 0.176 comfortably, so, in your words, "the definitional channel can account for the whole effect and the 'tautology' language is quantitatively earned."

### MAJOR 4. Make the null informative.

**Accepted in full.**

1. MDEs reported with the dilution translation (Table 9): 245% of baseline required for the landlord margin. Your inference was right: the honest answer is that we could only have detected implausibly large effects, so the abstract's "the hardship outcomes are null," the Highlights' "Possession claims unchanged," and the visual abstract's "Hardship evidence unchanged" **all overclaimed and are all gone.** The visual abstract has been rebuilt from scratch (see §4 below).
2. "One margin is not hardship": accepted. The language is narrowed from "hardship" to the severe financial-legal margin throughout, and the capability/thermal point is stated explicitly. On second margins: excess winter mortality and council-tax collection rates were considered and are **explicitly dismissed rather than silently dropped**, on the ground that adding a second area-level margin with the same dilution problem would not repair the power failure that Table 9 quantifies; the fix is household-level linkage (Section 8), not more aggregates.
3. Asymmetric standards: accepted, and applied in the direction that cost us a result. The CS-style onset design is now run on possessions (Section 6.5). More importantly, the landlord decomposition that looked like a finding (arrears −0.223, p = 0.017) was subjected to the same battery that killed the metric headline and collapsed to +0.076 (p = 0.566), so it is reported as fragile and not as a finding (Table A5). Per §A5, ratified: no result in this paper is held to a lower evidential bar than the one that killed its headline.

### MAJOR 5. Fix the title.

**Accepted.** New title: **"Retrofitting the Metric: Energy-Efficiency Subsidies and the Reflexivity of England's Fuel-Poverty Indicator"**, which is your first-preference suggestion. "Retrofitting the Metric" is kept; "Britain" is gone; the do/don't construction is gone. All framing uses were audited: the remaining "British" occurrences refer to GB-wide programmes and policy history (the Great British Insulation Scheme as a proper noun; "British energy-efficiency policy"; "British retrofit design"), never to an estimated effect. The Conclusion's "Britain's largest energy-efficiency subsidy" is gone.

### MAJOR 6. Harden the corroborating design.

**Accepted; see R2 M3.** Threshold sensitivity (Table 5, p70/p75/p80, range −0.62 to −1.26); cohort composition per event time (Table 7); the always-treated exclusion characterised (Table 6), with the addition you did not ask for but which sharpens your point: TWFE places 72.4% of its weight on precisely those excluded authorities, so the two estimators never described the same population.

### R3 minors

1. "To our knowledge" hedges added to the gap and "first" claims (§1, §2.2, §2.3). Grey literature cited and distinguished: Committee on Fuel Poverty [28] and government-commissioned ECO evaluations are named in §2.2, with the distinction that none estimates an LA dose-response. Ofgem arrears data cited [43].
2. Concept named, defined, and keyworded: **metric-embedded treatment**, introduced in the abstract's first sentence, defined in §1, used consistently. Keywords now: fuel poverty; energy poverty; metric-embedded treatment; indicator reflexivity; Goodhart's law; measurement reactivity; Energy Company Obligation. "Difference-in-differences" removed as you asked.
3. Abstract: concept-first, three numbers, within cap.
4. Highlights: reordered to lead with the concept; causal verb gone; rounding harmonised.
5. Figure 2: caption now states the fitted line is on unbinned data and gives the unit conversion. Line truncation is a `04_figures.py` change not made in this pass; flagged as outstanding cosmetic.
6. Figure 3 axis: outstanding cosmetic, as above.
7. Visual abstract: rebuilt (§4 below).
8. §7.2's unsupported swipe at "published assessments": **deleted**. The sentence is replaced by the paper's own demonstration, which is now evidence rather than a jab.
9. Metric-not-hardship caveat consolidated from 14 occurrences to two full-force statements (Section 5.1 and Section 7.1), as you prescribed.
10. Capabilities paragraph added (§2.1, Day/Walker/Simcock [25]), and it does work in §6.5 and §7.1.
11. Submission hygiene: internal header block removed. Archival DOI noted as to be minted at submission. Funding, competing-interest, and CRediT declarations are for the submission package and are flagged as outstanding here.
12. An and Pivo added [42]; [60] title aligned to the published gov.uk title.

---

## 4. Visual abstract

Rebuilt (`manuscript/visual-abstract.py` → `visual_abstract.png`, 300 dpi). The Rev 2 version asserted "The official metric improves" and "Hardship evidence unchanged," both of which are withdrawn, so it could not be patched. The new three-panel story is: (1) Targeting is real (the quintile gradient, 3.5×, unaffected); (2) The estimate does not survive (the five-specification battery, −1.76 → +0.18, n.s.); (3) Indistinguishable from arithmetic (the conventional estimate plotted inside the computed 0.87–3.88 pp reclassification band). Every value is read at runtime from `analysis_summary.json` and `redteam_summary.json`, with assertions that the quintile means match the pipeline and that `headline_inside_band` is still true. The title now matches the manuscript title.

---

## 5. Where the pipeline corrected the referees

Per protocol, every referee-asserted number was recomputed independently rather than adopted. Sixteen of twenty verified exactly (including all of R2's threshold and implied-dose figures, and R3's exits-per-measure). Four are corrected. In three of them the correction strengthens the referee's own argument.

| # | Referee claim | Computed | Verdict | Consequence |
|---|---|---|---|---|
| 1 | R1: 1.3–1.5 measures per treated home (→ 65–75 homes per 100 measures/1,000 hh) | **1.722** measures per treated home (3,641,293 / 2,114,533, HEE 2025 ed T1.4 / T1.6, England rows) → **58.1** homes, 5.81% of stock | DISAGREE | R1's dilution arithmetic was ~20% optimistic. Fewer homes are treated per 100 measures than assumed, so the definitional band shifts and, in the possessions calculation, the required fall among treated households rises. |
| 2 | R1: England landlord claims run at 4–6 per 1,000 households | **2.92** per 1,000 (computed panel mean 2019–2025, which includes the COVID collapse) | DISAGREE | **This strengthens R1's point.** A lower baseline makes the required fall larger: 245% of baseline rather than the ~100% their figures implied. The design's failure to detect is worse than the referee argued. |
| 3 | R1: ECO costs roughly £1bn/yr, about £35–40 per dual-fuel bill | **£1.63bn/yr** ECO4-era (2024 alone £1.90bn); **£57.23** per GB household-year (2023–25 mean); £11.32bn cumulative 2013–2025 (HEE 2025 ed T5.1 over 28,415,721 GB households) | DISAGREE (materially) | ~50% higher than R1's estimate. Direction right, magnitude understated; the cost side of the distributional ledger is heavier than the referee argued. |
| 4 | R1: pure-reclassification band ~1–3 pp | **0.87–3.88 pp** | AGREE on substance | Agreement arrives by offsetting errors: R1 over-estimated treated homes per measure (item 1) and under-estimated the band-crossing share. The conclusion (the headline sits inside the band) is unaffected. |

Verified exactly (AGREE): R2's threshold ATTs (−0.624 / −0.757 / −1.257 against their −0.62 / −0.76 / −1.26); R2's balance figures (never-treated IMD 15.89, treated 22.21, always-treated stock 223.5, cohort stock 121.6); all five of R2's TWFE implied-dose values (within 0.02 pp); R2's zero-placebo finding for cohort 2020; R1's landlord MDE (0.415 vs their 0.41); R3's exits-per-measure (0.176 vs their 0.18).

---

## 6. Not computable, and stated as such

Two quantities the referees reasonably wanted are not available from open data, and the manuscript says so rather than approximating them:

- **The ECO-specific band-crossing share.** DESNZ Table 4.4 publishes pre/post EPC matrices for the Exchequer-funded schemes only (LAD Phases 1–3, HUG Phases 1–2, SHDF Waves 1–2.2); no ECO matrix exists in the 2024 or 2025 editions (`J_eco_band_matrix_published = False`). We use a clearly labelled grant-scheme analogue (s = 0.742, pooled over 109,382 sub-Band-C dwellings) plus a sensitivity grid, and never present it as an ECO figure. Section 7.4 asks DESNZ to publish the matrix, which would convert our band into an estimate.
- **Levy incidence by income decile**, which requires LCFS or NEED consumption-by-decile data. Regressivity is therefore stated as widely held but **unsigned**, and Section 6.6 says explicitly that we have not computed it and do not assert it.

---

## 7. Outstanding items

Stated rather than quietly omitted:

- Cosmetic figure fixes in `04_figures.py` (Figure 2 panel (b) fitted-line truncation; Figure 3's empty 2025 axis space). Both figures are now demoted to descriptive support, and `code/` was not re-run in this pass. Captions carry the clarifications in the interim.
- Stale docstring/comment in `03_analysis.py` (R2 minor 7).
- Archival DOI, funding, competing-interest, and CRediT declarations for the submission package.
- Full-text confirmation that Hong et al. [34] study Warm Front specifically, carried over from the reference-verification pass (verified by published abstract only; Elsevier bot-blocked).
- The household-level companion study (Understanding Society [62]) that could carry the hardship claim, blocked on UK Data Service registration and documented in `BLOCKERS.md`.
