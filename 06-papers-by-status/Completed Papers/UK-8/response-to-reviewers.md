# Response to reviewers: UK-8

Manuscript: "Backtesting a Supervisory Climate Stress Test: A Validation Protocol and the Endogenous-Policy Blind Spot in Sectoral Credit Rankings" (formerly "The First Backtest: What Britain's 2021–2024 Energy Crisis Reveals About Climate Stress-Test Credit Rankings").

Target journal: Journal of Financial Stability. Revision: Rev 4, 2026-07-18.

This document maps every MAJOR and MINOR point from the three G5 referee reports to the change made, or, where the pipeline rebutted a referee's suggestion with computed evidence, to why the change was not made. The binding resolution is `05-paper-workspaces/ADJUDICATIONS.md` §A11, which the three reports triggered; where two referees pointed in different directions, §A11 governs and is cited. Every empirical value cited below is in `RESULTS.md` and was produced by the pipeline (`code/03_analysis.py`, `code/03b_redteam.py`); no value is asserted on a referee's authority (33 of 34 referee-asserted values were independently reproduced by `03b_redteam.py`; the one disagreement is handled under Referee 2 MINOR context).

## Headline change (all three referees; §A11 points 1–2)

The central Rev 2/Rev 3 claim, a robust directional "inversion", does not survive and has been deleted. The manuscript is reframed as a validation-protocol paper with an honest negative result: the CBES Late Action sectoral ranking was not positively informative about near-term insolvency. All point estimates against pre-pandemic levels are negative and none is significant (exact null P(rho <= -0.321) = 0.249; joint permutation p = 0.157); the sign is not robust, reversing to +0.14 under sector-specific pre-trend counterfactuals and to +0.04 on insolvency rates per active company. The title, abstract, highlights, introduction, results, discussion and conclusion now lead with the reusable protocol and the endogenous-policy blind spot rather than the correlation. The word "inverted"/"inversion" as a finding is removed throughout; Figure 4 and Section 6.4 report the sign flip prominently.

---

## Referee 1 (climate finance / macroprudential)

### MAJOR

M1: Document the watchlist premise or lose the paper. Reframed as a hypothetical-use test, as §A11 point 7 permits. We do not claim to document that supervisors and banks consume CBES-style rankings as near-term watchlists (the pinning of BoE follow-up communications / bank Pillar 3 / rating-agency heat maps is a literature task recorded in `BLOCKERS.md` item 9 and not settled from a data pipeline). The introduction (§1) and methods (§5.3) now state explicitly that the exercise asks the conditional question: if the published ordering were consumed as a near-term sectoral vulnerability signal, would it have been informative? Limitation 8 (§8) states that if such rankings are not so used, the scope mismatch is the whole story. No unverified watchlist citation was fabricated.

M2(i): Language: stop dressing a null as a robust inversion. Done. Abstract, highlights, §6 and §9 now state "not positively informative", "no detectable positive information", with the exact null and joint-permutation probabilities. "Robust across every variant" is removed; the dependence of the variants is stated (§6.3).

M2(ii): Leave-one-out, both directions. Added (Table A8, §6.7). Excluding oil and gas extraction/mining gives rho = -0.600 (favourable); excluding the degenerate coke and petroleum cell gives -0.257 (unfavourable); dropping either of the two largest-excess sectors halves it to -0.143. Both directions reported per §A11 point 4, to avoid repeating the UK-12 selective-reporting error.

M2(iii): Add the powered flagged-versus-rest test. Added (Table 7, §6.6), and the pipeline rebuts the referee's expectation that it "should carry the paper". Computed with inference, it is not significant: the most favourable specification (Poisson DiD, 84 division clusters) gives flagged x post = -0.1063 (SE 0.056, p = 0.058; 95% CI [-0.216, +0.003], containing zero), and every hardening (negative binomial p = 0.568; rate offset p = 0.444; division-specific trends p = 0.382) shrinks the estimate and takes p above 0.38. Per §A11 point 3 and the programme discipline note in RESULTS §4, it is reported as a directionally consistent but statistically insignificant contrast, not promoted because it is the result we would prefer.

M2(iv): Window-end sensitivity. Added (Table A7, §6.7): three starts by three ends, positive in 0 of 9 cells, range -0.214 to -0.577.

M3: CVL-led composition; administration margin; condition the headline. Done. The administration margin (where secured bank creditors appear) is added: rho = -0.314 (n = 6, p = 0.544). The compulsory margin (closest to creditor-initiated default) is uninformative, rho = -0.036. Both are in Table 4 and §6.2. The credit-relevance qualification now travels with the headline: it is stated in the abstract-adjacent §1 caveat (compulsory margin uninformative), §6.2, §7.1 and Limitation 4.

M4: Sector-specific pre-trends and denominator drift. This is the binding change (also Referee 2 MAJOR 1; §A11). Sector-specific linear and Poisson log-linear pre-trend baselines are computed (Table 5, Figure 4, §6.4): the sign reverses to +0.14. Insolvency rates per active company are computed on a newly downloaded ONS denominator (Table 6, §6.5): rho = +0.04. The §5.1 claim that rankings are "insulated from baseline choice" is deleted as false at sector level.

M5: Policy timing and resolve the §7.1 tension. The internal tension is resolved (§7.1–7.2): the manuscript now states once that the ranking failed as a net-of-policy predictor, which is the only kind a realised outcome can test, and that whether it was correct gross-of-policy is unidentified here. The fine-grained pre-/support/post EBRS timing decomposition the referee requested was not run in this revision (it is a further pipeline computation; the two clean pre-support quarters are thin, as the referee notes). The unresolved tension the referee and Referee 2 both flag (food manufacturing is ETII-eligible yet has the largest excess) is now stated explicitly in §7.2 rather than glossed.

M6: Accountable mechanism apportionment. §7.3 now pairs each of the four mechanisms with the evidence for and against it (exposure weighting does not overturn the sign, so horizon/unit mismatch is not solely responsible; leave-one-out shows the result does not hinge on extraction, so the producer/user asymmetry is not the driver; the pre-trend and rate counterfactuals show the count-based sign is not identified). We still decline to assign point weights across four channels on seven sectors and one episode, and say so.

### MINOR

1: Digitisation. (a) The manuscript now states (§4.3, Limitation 6) that a formal request to the Bank for the underlying values is the appropriate primary route and had not been made at the time of writing; making such a request is outside a pipeline's remit and is recorded for the user in `BLOCKERS.md` item 8 (also Referee 3 MAJOR 3). (b) The independent re-digitisation values are in the replication package. (c) The earlier calibration defect (spurious 55-pp gridline, -2.1% scale bias) caught and corrected before the reported values is now acknowledged in §4.3.

2: Highlights vs abstract inconsistency and limits. Highlights cut to five, each <= 85 characters; the false range is removed. The abstract is 238 words. The variant inventory is in §6, not the abstract.

3: Table 3 vs Table A1 reconciliation. Closed (RESULTS §7.4): the 74-expected / 125-actual gap was sections O/T/U retained inside the CBES panel's "Rest of economy"; `02_clean.py` now routes them to an explicit excluded bucket and the two tables reconcile exactly (58,894 / 78,588). Section 4.2 states the analysed total is over 18 sections and gives the all-section total (79,650).

4: Cite Ramadiah, Fricke and Caccioli (2022, JEDC). Added as [38] in §2.3 and distinguished (fire-sale model backtest, not climate, not a supervisory exercise's published output); the priority claim is scoped against it. Verified in `references/verified.csv`.

5: Forestry and fishing clarifying clause. §6.2 now states forestry and fishing at +33.3%, below the +34.8% benchmark, avoiding the rank-vs-level misread.

6: p-value method at n = 7. §5.3 now states all rho p-values are exact permutation over the 5040 orderings; the minimum attainable value 2/5040 is given once.

7: Terciles note. Table A4 note now states the terciles are the top and bottom thirds by 2019 energy intensity, with the middle six sections dropped.

8: Figure 2 harmonisation. The caption benchmark is +35% (matching the on-image label) and the ρ point estimate; the -0.64 figure is removed from the caption, which now cross-references Figure 4 for the reversal. A separate post-CIGA twin panel was not added; the post-CIGA value is in Table 4.

9: §7.4 addressee-specificity. §7.4 now names the concrete outcome variables (insolvency rates by sector, arrears, impairment charges by industry) against which the NGFS short-term vintage [27] should be scored, and states that the CBES sectoral chart should be deprecated as a watchlist input unless relabelled.

10: Figure 1 note. The §6.1 walk-through now notes the pre-2019 divergence between the two lines (the visual signature of the pre-trend threat). The index panel ending is unchanged (partial 2026Q2 excluded).

11: Data availability. The availability section names the red-team code and processed datasets; the independent re-digitisation values are in the package.

---

## Referee 2 (applied econometrician)

### MAJOR

MAJOR 1: Sector-specific pre-trend counterfactuals flip the sign; §5.1 insulation claim is false. Adopted as the decisive change (Table 5, Figure 4, §6.4). Level baselines: rho in [-0.714, -0.179], negative in 4 of 4. Trend baselines: rho in [-0.371, +0.143], positive in 2 of 3. The mechanism is reported (extraction on a steep pre-2019 downtrend 54->26/yr, Poisson-trend expected 36.2 vs realised 124; utilities trending up 47->70). The §5.1 insulation sentence is deleted; the abstract, §6 and §9 condition the sign on level-type baselines.

MAJOR 2: Quantify the n = 7 evidence; correct the "robust across variants" framing. Done (§6.3, Table A6): exact null P(rho <= -0.321) = 0.249; joint permutation P(all six < 0) = 0.157, P(mean <= -0.373) = 0.153; power against an informative ranking (0.963 at true rho_s = 0.7, 0.876 at 0.5, 0.740 at 0.3). The abstract and §9 now say "not positively informative; all point estimates negative; a strongly informative ranking is rejected, noise is not".

MAJOR 3: Claim-accuracy failures. All three fixed. (a) "Never positive across all computed variants" is deleted; §6.2 states No Additional Action is positive in three official variants (+0.214, +0.179, +0.357), and the negative statement is scoped to Late/Early Action within level baselines. (b) The -0.64 attribution is corrected: §6.2 and Table 4 give the 2x2 (definition alone -0.536; window alone -0.500; -0.643 is broad and post-CIGA together). (c) 78,588 is now described as the 18-section analysed total, with the all-section E&W official total (79,650) given in §4.2 and §6.1.

### MINOR

1: Tiny-cell fragility / report n = 6. The n = 6 ex-coke-and-petroleum figure (-0.257) is reported in the leave-one-out (Table A8); the cell is flagged as carrying no weight in Table 3 and §6.2.

2: Compulsory margin ~ 0 into §7.1. Done: the compulsory margin being uninformative (rho = -0.036) is discussed in §6.2, §7.1 (horizon/unit mismatch) and Limitation 4 as reinforcing the mismatch reading over an "inversion" reading.

3: Fiscal-shield internal tension (food manufacturing). Done: §7.2 now states the tension explicitly (food manufacturing is energy-intensive and ETII-eligible yet has the largest excess; universal EBRS began only in October 2022, ETII only from April 2023), and the abstract no longer over-attributes to targeted support.

4: Intensity gradient survives trend baselines. Noted (§6.5, §6.8): the energy-intensity gradient survives the rate rebasing (rho = -0.222 on rates vs -0.189 on counts), unlike the seven-sector backtest; the paper claims this robustness for the gradient specifically.

5: DiD wild cluster bootstrap. Not run in this revision. The DiD estimates are statistically insignificant under the clustered SEs already reported (p = 0.231 official, p = 0.123 broad), so a wild cluster bootstrap would not change the conclusion; adding the bootstrap p-value is a deferred one-line pipeline addition, and no bootstrap value is invented here because every number must trace to `RESULTS.md`.

6: §4.3 exact-invariance argument. Adopted: §4.3 now states the minimum adjacent Late Action gap is 2.01 pp, so ranks are invariant to +/- 1.0 pp error, with the 20,000-draw Monte Carlo returning rho = -0.321 in every draw up to +/- 1.0 pp, replacing the weaker "factor of four" heuristic.

7: Figure 2 caption -0.54 vs -0.64. Resolved: the caption no longer carries -0.64; the broad-definition value (-0.536) is in Table 4.

8: Provenance in order. No action required; acknowledged.

Referee 2's single reproduction disagreement (mapping-grid maximum: referee -0.036 vs pipeline -0.072) is handled by reporting the pipeline's computed value in Table A9 ([-0.429, -0.072]); the conclusion (0 of 36 positive under the official definition) is identical either way (RESULTS §7.5).

---

## Referee 3 (editor's-eye)

### MAJOR

MAJOR 1: Chronology misstated in three places. Fixed and used (abstract, §1, §3.2): the scenarios were fixed June 2021 (pre-shock); the wholesale shock began August–September 2021; the CBES results were published 24 May 2022, roughly eight months after the shock began, not "months later". §3.2 no longer self-contradicts. The corrected chronology is used to strengthen the paper: participants producing projections in early 2022 could partially observe the shock and the ranking still failed to inform, and a strictly post-publication window (2022Q3–2024Q4) is reported (rho = -0.500; Table 4, Table A7).

MAJOR 2: Tighten the priority claim. Done. The title now reads "Backtesting a Supervisory Climate Stress Test: A Validation Protocol and the Endogenous-Policy Blind Spot in Sectoral Credit Rankings"; the priority claim is qualified throughout to "the first backtest of a supervisory climate stress test's credit-loss projections against realised credit outcomes". The abstract's refuted sentence ("none of their projections has ever been confronted with realised outcomes") is replaced by "none of their credit-loss projections has been confronted with a realised credit outcome", because the paper's own ref [33] (NGFS "Not too late") confronts scenario price paths with realised prices (§A11 point 5).

MAJOR 3: Document or make a data request to the Bank. Disclosed: §4.3 and Limitation 6 state that no request was made at the time of writing and that a request is the appropriate primary route; recorded for the user in `BLOCKERS.md` item 8. Sending correspondence on the authors' behalf is outside a pipeline's remit; the disclosure is the honest available action, and a refusal would itself support the §7.4 argument for publishing backtestable outputs.

MAJOR 4: Insolvency rate robustness. Done (Table 6, §6.5): rates per active company computed on the ONS UK Business Counts denominator [37]. The seven-sector correlation vanishes on rates (+0.04); the section-level energy-intensity gradient survives (-0.222). Denominator drift is now named in §6.5 and Limitation 2.

MAJOR 5: Exposure-weighted variant. Done (Table A9, §6.7): CBES-exposure-weighted rank correlations do not overturn the sign (official headline -0.321 -> -0.362; broad headline -0.536 -> -0.705), and §7.3 states that on an exposure-weighted basis the outcome is dominated by other manufacturing undershooting its high rank.

MAJOR 6: Literature near-neighbours. (a) Ramadiah, Fricke and Caccioli (2022, JEDC) added as [38], §2.3. (b) ONS (2022), "Rising business insolvencies and high energy prices" (7 October 2022) added as [39], §2.4, with the novelty claim softened to acknowledge it while stating what it lacks (no scenario confrontation, roughly the first third of the window, no count-definition/baseline sensitivity). The referee's cited title ("amid") and URL were corrected to the published title ("and") and the working URL per `references/verified.csv`. (c) The market-pricing event-study literature (Deng, Leippold, Wagner and Wang) is placed in §2.2 as the equity-price counterpart and added as [40], verified in `references/verified.csv`.

MAJOR 7: Abstract honest floor. The compulsory-liquidation margin being uninformative (rho ~ -0.04) is now in the §1 caveat and §6.2; the abstract leads with the non-robustness of the sign (reversal to +0.14 and +0.04) rather than an implied floor of -0.32, which is a stronger honesty statement than the single clause the referee requested.

### MINOR

1: Abstract length. Cut to 238 words from ~330; the variant grid moved to the text.

2: Highlights compliance. Five bullets, each <= 85 characters.

3: Figure 2 slopegraph. The ordinal slopegraph is the visual abstract (regenerated, see below), which is the promoted ordinal display; the seven-point scatter is retained as Figure 2 with a caption stating the bound (its on-image annotation carries only the ρ point estimate, no withdrawn claim). Regenerating Figure 2 itself as a slopegraph is a deferred figure-pipeline change; the substantive request (an ordinal display that does not invite the seven-point-scatter dismissal) is met by the visual abstract.

4: "insolvency-moratorium quarters" wording. Corrected: the manuscript uses "CIGA winding-up restrictions" and distinguishes them from the Part A1 Moratorium count-definition exclusion.

5: p-value method and Kendall tau. §5.3 states exact permutation. Kendall tau was not added to the tables in this revision; it is a one-line pipeline addition and would not change the qualitative conclusion (no significance at n = 7).

6: Coke and petroleum n = 6 variant. Provided via the leave-one-out (Table A8): excluding it gives -0.257.

7: Census/superpopulation point. Added (§5.3): the realised inversion is an exact historical fact over a census of E&W insolvencies; the p-values speak only to generalisation across future episodes.

8: Data availability archive DOI. Not yet minted (a submission-time step). The availability section describes the full open pipeline; a Zenodo DOI will be attached at submission.

9: Visual abstract title. Updated in tandem with the retitling (see below).

10: Consistency sweeps. The "never positive" claim is scoped to Late/Early Action within level baselines wherever it appears; the minimum-p statement appears once; figure captions are trimmed.

---

## Visual abstract

Regenerated from the processed outputs by `manuscript/visual-abstract.py` (values read/computed at run time, never hard-coded): the headline rho (-0.32) is computed from `cbes_chart44_sectoral.csv` and `excess_by_cbes_sector.csv`; the sector pre-trend flip (+0.14) is read from `redteam_baseline_family_rho.csv`; the rate-based correlation (+0.04) is computed from `redteam_rates_cbes.csv`. The title now reads "Backtesting a supervisory climate stress test: the sector ranking carried no positive information about the energy crisis"; the subtitle states the non-robustness (reversal to +0.14 under sector pre-trends, +0.04 on rates). The withdrawn "inverted" and "negative in every computed variant" claims are removed. The © Bank of England attribution and OGL v3 lines are preserved.

## Integrity confirmation

Every empirical number in the revised manuscript traces to `RESULTS.md` (Rev 4). No withdrawn claim was reintroduced: the directional "inversion" is stated only as a bounded, non-robust, insignificant negative correlation. The one added citation ([40] Deng et al.) and the two mandated additions ([37] ONS Business Counts denominator, [38] Ramadiah et al., [39] ONS 2022) are logged in `references/verified.csv`. Outstanding items requiring the user rather than the pipeline (a data request to the Bank; pinning watchlist-use citations) are recorded in `BLOCKERS.md` items 8–10 and disclosed in the manuscript as such.
