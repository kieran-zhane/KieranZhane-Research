# Referee 2 report — Journal of Financial Stability

**Manuscript:** "The First Backtest: What Britain's 2021–2024 Energy Crisis Reveals About Climate Stress-Test Credit Rankings" (G3 working draft, 2026-07-15)

**Referee profile:** applied econometrician. I re-derived every headline statistic from the raw record-level Insolvency Service CSV with my own code (not the authors' pipeline), re-digitised Chart 4.4 from the Bank of England PDF with a third, independent code path, and ran the perturbation and counterfactual tests reported below. Where I cite the authors' numbers I have traced them to `data/processed/*.csv` and reproduced them from `data/raw/record_level/record-level-data.csv` directly.

---

## 1. Summary of what I verified

The paper backtests the digitised CBES Chart 4.4 sectoral impairment ranking (seven sectors) against realised excess company insolvencies in England and Wales over 2021Q3–2024Q4, and reports a rank inversion: Spearman ρ = −0.32 (official count definition), −0.50 post-CIGA, −0.54/−0.64 broad definition, never positive across Late Action variants; an aggregate excess of +19,694 (+33.4%, range +12.7% to +44.8% across baselines); a flat-to-inverted energy-intensity gradient (ρ = −0.19 across 18 sections, OLS −6.4 pp per decade of intensity); and a DiD of −0.093 log points (official; −0.115 broad).

**Reproduction verdict: full pass.** Working from the raw record-level CSV with independent code, I reproduced, exactly:

| Claim (location) | Manuscript value | My independent value |
|---|---|---|
| E&W / Scotland record counts (§4.1) | 203,686 / 10,734 | 203,686 / 10,734 |
| Panel counts, official / broad (§4.1) | 189,806 / 199,656 | 189,806 / 199,656 |
| Reconciliation: 2023 total & quarters (§4.2) | 25,164; 5,957/6,403/6,007/6,797 | identical, to the last digit |
| Reconciliation: Manufacturing 2023 (§4.2) | 1,993 | 1,993 |
| Aggregate excess (§6.1, Table A1) | +19,694 (+33.4%) | +19,694 (+33.4%) |
| Baseline variants (Table A1) | +33.8 / +44.8 / +12.7% | +33.8 / +44.8 / +12.7% |
| Table 3 sector excesses | all eight rows | identical |
| Table 4 / Table A3 correlations | −0.321/−0.500/−0.536/−0.643/−0.200/−0.036; NAA +0.214/−0.143; Pearson −0.438 | all identical (p-values too) |
| Intensity gradient (§6.3) | ρ = −0.189 (broad −0.255), slope −6.4 | −0.189 / −0.255 / −6.40 |
| DiD (Table A4) | −0.093 (0.077, p 0.231); −0.115 (0.075, p 0.123) | −0.0926 (0.0773, 0.2311); −0.1154 (0.0748, 0.1227) |
| Shock dating (Table A5) | all six values | identical |
| Missing-industry share (§4.1) | 2.0% panel / 1.2% window | 2.04% / 1.18% |
| CBES "Unknown" = section V (§5.2) | asserted | verified: exactly 4,082 = 4,082 |
| DiD terciles {A,B,C,D,E,H} vs {J,K,L,M,N,P} (§5.4) | asserted | verified against ONS 2019 intensities |
| Min attainable two-sided p at n=7 (§5.3) | ≈ 0.0004 | 2/5040 = 0.000397 |

Not a single number failed to reproduce. The independent audit (`audit/AUDIT.md`) had already confirmed byte-identical pipeline re-runs and found two substantive problems — the Rev 1 count definition contradicting Insolvency Service guidance, and a digitisation calibration bug (a spurious 55-pp gridline biasing the scale by −2.1%) — and I verified that both Rev 2 corrections are genuinely implemented: the headline is now the official definition, and the corrected chart values in `data/processed/cbes_chart44_sectoral.csv` agree with the audit's re-digitisation to ≤ 0.20 pp and with my own to ≤ 0.20 pp. This is an unusually transparent and reproducible piece of empirical work, and I want that on the record before the criticism.

## 2. The digitisation (§4.3): independently verified; ρ provably invariant within the stated error

I re-digitised Chart 4.4 from p. 43 of the BoE PDF with separate code (6× render, own gridline detection in a different bar-free strip — 11 gridlines detected, spacings 96–97 px, calibration 12.8915 px/pp at 4×-equivalent against the audit's 12.894, max fit residual 0.57 px, own bar-top convention). My Late Action values: 29.20, 18.59, 45.59, 38.76, 14.15, 10.37, 8.36 — within 0.20 pp of the pipeline and within 0.01 pp of the audit on every sector. Rank order identical; ρ identical (−0.321).

On the ±0.5 pp question: the smallest adjacent gap in the Late Action values is 2.01 pp (forestry & fishing 8.23 vs crop & animal 10.24). Two values can only swap ranks if their gap is exceeded by the sum of their errors, so with errors bounded by ±0.5 pp — indeed by ±1.0 pp — no rank can flip and ρ is *exactly* invariant, not merely stable. I confirmed this by Monte Carlo (20,000 draws per error width, uniform errors on all seven values): at U(±0.5), U(±0.7) and U(±1.0), ρ = −0.321 in every single draw; at U(±1.5) and U(±2.0) the only alternative value that ever occurs is −0.393 (the forestry/crop swap), i.e. a *stronger* inversion. P(ρ ≥ 0) = 0 at every error width tested. The sign is unconditionally stable within (and far beyond) the digitisation error. Section 4.3's claims are correct and, if anything, understated; the authors could state the exact-invariance argument in one sentence.

## 3. The sector mapping (§5.2): the sign survives perturbation; the magnitude does not

This was my key test. The SIC mapping (C19; D35; B05–09; C10–12; C13–33 ex 19; A01; A02–03) is division-faithful to the chart labels, and the audit verified letter-vs-division consistency on all 195,574 dual-coded records. But the mapping is still a researcher degree of freedom at the boundaries, so I recomputed the backtest under every combination of the defensible alternatives: Food = {C10–12, C10–11, C10 only}; Crop = {A01, A01 excluding 01.6 support activities and 01.7 hunting}; Extraction/mining = {B05–09, B05–08 (ex mining-support), B06+B09 (oil & gas only)}; Other manufacturing = {C13–33 ex 19, additionally ex C33 repair & installation}. That is 36 mappings × 3 definition/window variants:

- **Official definition, headline window:** ρ ranges from **−0.429 to −0.036; positive in 0 of 36 mappings.**
- **Official, post-CIGA window:** ρ from **−0.536 to −0.286; 0 of 36 positive.**
- **Broad definition:** ρ from **−0.679 to +0.036; 2 of 36 positive** — the corner combining Food = C10 only with extraction = B06+B09, where ρ = +0.036 (≈ zero).

So: no defensible alternative mapping produces a positively informative ranking, and under the paper's headline definition the sign survives all 36. The inversion does **not** die on this test. Two qualifications belong in the paper, though. First, the single most influential choice is the extraction/mining boundary: narrowing the sector to oil & gas (B06+B09) raises its realised excess from +36.3% to +71.4% and moves the headline ρ from −0.32 to −0.14. The chart label explicitly says "mining and quarrying", so B05–09 is the right base mapping — but the reader should be shown this sensitivity. Second, dropping the degenerate coke & petroleum cell (4 insolvencies against 3.5 expected; the paper itself says it "carries no weight", §6.2) gives ρ = −0.257 at n = 6; the honest range under mapping perturbation is roughly ρ ∈ [−0.68, 0], i.e. "somewhere between moderately inverted and uninformative", not "inverted". A mapping-perturbation table should be added to the appendix.

## 4. MAJOR points

### MAJOR 1. The inversion is not robust to sector-specific pre-trend counterfactuals; §5.1's insulation claim is false at the sector level, and the one baseline family the paper omits is the one that flips the sign

Section 5.1 argues: "the sectoral rankings that carry the backtest are less exposed to baseline choice, since a common baseline shift moves all sectors together (sector-specific pre-trends are not modelled, a limitation noted in Section 8)." The first clause is true only for *common* shifts. I computed the sector-level analogues of the paper's own four baselines (official definition, headline window):

| Sector-level baseline | ρ (Late Action vs % excess) |
|---|---|
| Flat 2019 (headline) | −0.321 |
| 2019 seasonal-matched | −0.179 (n=7); −0.257 excl. coke & petroleum |
| 2017–19 average | −0.714 |
| 2018–19 average | −0.536 |
| Linear pre-trend 2016–19 per sector | −0.371 (n=6: extraction's expected count goes *negative* and drops out) / **+0.143** if the degenerate cell is instead scored as maximal excess |
| Poisson log-linear pre-trend 2016–19 per sector | **+0.143** (p = 0.76, n=7) |

Under a sector-specific trend counterfactual — the sector-level version of exactly the baseline the paper itself reports at the aggregate level (Table A1, +12.7%) — the sign flips. The mechanism is traceable: extraction/mining insolvencies were *falling* steeply pre-2019 (54 → 29 → 29 → 26 over 2016–19, unwinding the 2015–16 oil-price collapse), so any trend counterfactual expects very few and turns the realised 124 into a large positive excess (+243% under the Poisson trend) — at the top of the CBES ranking, where the scenario "wants" it; meanwhile utilities (D35) insolvencies were *rising* steeply pre-2019 (47 → 45 → 62 → 70, the small-supplier failure wave), so its realised 270 becomes a −42% shortfall. Both extrapolations are themselves questionable (four years of fitted trend extrapolated five years out, on counts of 6–70 per year), and I do not claim ρ = +0.14 is the truth; +0.14 is as uninformative as −0.32. But that is precisely the point: **the paper's single defended claim — "the robust finding is the direction of the inversion" (abstract), "robust across every computed variant" (§5.3, §6.2, §9) — holds only within the class of baselines the paper computes, and fails in the class it acknowledges omitting.** As written, the robustness claim is partly an artefact of not running the one counterfactual family that hurts.

Required: (i) compute and report sector-level trend counterfactuals (linear and log-linear/Poisson at minimum), with the degenerate-cell issue handled explicitly; (ii) rewrite §5.1, §6.4, the abstract and §9 so the directional claim is conditioned on level-type baselines ("relative to pre-pandemic levels") rather than asserted as baseline-robust; (iii) promote the §8 limitation from a sentence to the quantitative statement that under sector pre-trend counterfactuals the backtest is uninformative in either direction. The paper can survive this — "not positively informative under any baseline; inverted relative to pre-pandemic levels; uninformative relative to sector trends" is still a publishable and interesting null — but the current headline cannot.

### MAJOR 2. The n = 7 evidential content must be quantified, and the "robust across variants" framing corrected for the near-total dependence of the variants

The paper is admirably explicit that nothing is significant, and its power arithmetic (§5.3: minimum attainable p ≈ 0.0004) is correct. But it never tells the reader the two numbers that matter for the "direction, not significance" defence:

1. **Under the null of an uninformative ranking, P(ρ ≤ −0.321) = 0.249** (exact, 5040 permutations). The headline inversion arises by pure chance one time in four. P(ρ ≤ −0.5) = 0.133; P(ρ ≤ −0.643) = 0.055.
2. **The six Late Action variants are not six pieces of evidence.** They re-use the same seven sectors with overlapping windows and definitions. I ran the exact joint permutation test (permuting sector labels once, jointly across all six outcome vectors, preserving their dependence): **P(all six ρ < 0 | null) = 0.157**, and P(mean ρ ≤ observed −0.373) = 0.153. The paper's strongest formulation — "never positive across all computed variants" — has an exact p-value of about 0.16.

On the other side, and to be fair to the authors, the design is not vacuous as a directional test: simulating a truly informative ranking (Gaussian copula), P(sample ρ > 0 | true ρs = 0.5) = 0.87, and P(sample ρ > 0 | true ρs = 0.7) = 0.965. So observing uniformly negative estimates *is* informative against strong positive ordinal informativeness (the data reject "the ranking is a good near-term watchlist" at roughly the 3–13% level depending on the benchmark), while being entirely consistent with "the ranking is noise". That is the epistemically correct statement, and it is weaker than "the ranking is inverted". The abstract's opening result sentence ("The ranking is inverted") and the conclusion's "ran against the published climate-scenario ranking in every variant" should be recast as: *the published ranking carried no detectable positive information for realised near-term insolvency stress; every point estimate is negative (joint permutation p ≈ 0.16); a strongly informative ranking is rejected, an uninformative one is not.* I would insist on the 0.249 and 0.157 figures appearing in §5.3/§6.2, and on the power-against-informativeness simulation appearing at least in a footnote, because together they define exactly what this backtest can and cannot say. This complements, rather than repeats, the paper's existing small-n caveats.

### MAJOR 3. Claim-accuracy failures in the abstract and highlights: "never positive across all computed variants" is contradicted by the paper's own Table A3, and the −0.64 attribution is misleading

- Abstract: "…and never positive across all computed variants." Table A3 reports No Additional Action correlations of **+0.214, +0.179, +0.357** (official variants). The sentence is only true of Late Action (and its rank-identical Early Action twin). §6.2 scopes it correctly ("Across all Late Action variants computed…"); the abstract and Highlights ("never positive") do not. As written the abstract is factually contradicted by the appendix. Scope it: "never positive for the transition scenarios (Late/Early Action)".
- Abstract: "(−0.50 excluding the insolvency-moratorium quarters; −0.64 under a broader count definition)". −0.643 is broad **and** post-CIGA; the broad definition on the full window is −0.536. The compression invites the reader to believe the definition alone moves −0.32 to −0.64. Same issue in §1 ("under a broader count definition it reaches −0.64" — reached only in combination with the window restriction). State the 2×2 correctly.
- §6.1/abstract: "England and Wales recorded 78,588 company insolvencies (official definition)". The all-section E&W official total over the window is **79,650**; 78,588 excludes sections O, T, U and V (1,062 records, of which 937 are "industry not captured"). The aggregate excess of +19,694 is likewise over the 18 analysed sections. This does not change anything material, but a paper whose §4.2 sells reconciliation "exact to the last digit" must not describe a filtered total as the E&W total. Say "in the 18 SIC sections analysed".

## 5. MINOR points

1. **Tiny-cell fragility of the rank statistic (§6.2, Table 3).** Coke & petroleum has 4 insolvencies against 3.5 expected; a half-count change in its baseline (seasonal matching) moves its excess from +14% to +33% and the headline ρ from −0.32 to −0.18. Given the paper's own admission that the cell "carries no weight", report the n = 6 correlation (−0.26 headline) alongside n = 7 everywhere, or headline n = 6.
2. **Definition/composition probes (§6.4): verified and honestly reported.** CVL-only −0.200 (n=6), compulsory-only −0.036 reproduce exactly. I would push one implication harder: the compulsory-liquidation margin is the closest observable analogue to creditor-initiated default — the object nearest to bank impairment — and there the correlation is zero, not negative. That reinforces the horizon/unit-mismatch reading over the "inversion" framing, and belongs in §7.1, not only §6.4.
3. **The fiscal-shield mechanism (§3.3, §7.1–7.2) has an internal tension the paper should confront:** food manufacturing is itself relatively energy-intensive and its subsectors appear on the ETII eligibility list, yet it shows the *largest* excess (+92.6%). EBRS was universal; the targeted (ETII) tier only ran from April 2023. The policy-shield story explains why heavy industry did not blow up; it does not explain why food and agriculture did. The four-mechanism discussion is good; the abstract's "Targeted fiscal support shielded precisely the high-energy-intensity sectors" is stated with more confidence than the paper's own §7.1 ("we cannot cleanly apportion") supports.
4. **Intensity gradient (§6.3):** reproduces exactly (−0.189/−0.255, slope −6.40). For symmetry with MAJOR 1, note that under sector-level trend baselines this *subsidiary* result strengthens (I get ρ ≈ −0.42 under linear-trend counterfactuals, n=17; −0.28 under 2017–19 averages) — the gradient claim, unlike the seven-sector backtest, is baseline-robust, and the paper is entitled to say so.
5. **DiD (§5.4, Table A4):** reproduces exactly; specification (interaction with two-way FE, main effects absorbed) is correctly implemented; the 12-cluster caveat with [35] is appropriate. Since [35] is cited anyway, a wild cluster bootstrap p-value would cost one line and pre-empt the obvious referee query; the estimates are insignificant either way.
6. **§4.3 could state the exact-invariance argument** (min adjacent gap 2.01 pp ⇒ ranks provably invariant to ±1.0 pp errors) instead of the weaker "factor of four" heuristic; it is a stronger and shorter defence. My verification: pipeline vs audit vs my own third digitisation agree to ≤ 0.2 pp on all 21 values; all three give identical ranks and identical ρ.
7. **Figure 2** annotation, benchmark line (+35%) and caption values all match the data; Figure 1's visual claim (rest-of-economy above CBES aggregate throughout the window) is correct. Figure 2's caption gives "−0.54" for the broad definition — consistent with Table 4's −0.536, but see MAJOR 3 on the abstract's −0.64.
8. **Provenance:** manifest with SHA-256 checksums, OGL/©BoE licence handling, and the no-redistribution treatment of the BoE PDF are all in order; the paper correctly re-plots rather than reproduces Chart 4.4.

## 6. What the audit did and did not catch

The workspace audit (AUDIT.md) was genuine and effective: it caught the count-definition error (Rev 1's −0.54 headline included double-counted Administration-to-CVL cases; the corrected official-definition headline is −0.32), the digitisation calibration bug (spurious 55-pp gridline, −2.1% scale bias), the vacuous ex-bulk robustness, and the aggregate baseline sensitivity; I verified all six required corrections were implemented in Rev 2. What the audit did **not** test — and what this report adds — is the sector-*level* baseline counterfactual (MAJOR 1), the exact null/joint-permutation quantification of the n = 7 direction claim (MAJOR 2), and the systematic mapping perturbation (§3, favourable to the paper). The audit's scope note ("sector-specific pre-trends were not examined by the pipeline") flagged the right gap without computing it; it turns out to be the binding one.

## 7. Recommendation

**Major revision.**

The empirical work is exact, transparent, and independently reproducible to a degree I rarely see; the digitisation is verified three ways and the headline count definition reconciles to the published statistics to the last digit. The mapping-perturbation test — the one I expected to kill the paper — favours it: no defensible SIC mapping produces a positively informative ranking, and the official-definition sign survives all 36 alternatives I computed. But the paper's single defended claim, the *direction* of the inversion, is (i) unquantified where it can be quantified exactly (null probability 0.25 for the headline; 0.16 for the six-variant sweep), (ii) overstated in the abstract relative to the paper's own Table A3, and (iii) not robust to sector-specific pre-trend counterfactuals, which flip ρ to +0.14 — a baseline family the paper itself legitimises at the aggregate level and admits omitting at the sector level. All three problems are fixable without new data, and the honest version of the paper — a rigorous demonstration that the first realised transition-like shock found the published climate-vulnerability ranking carrying no detectable near-term credit information, with the fiscal reaction function as a structural reason — remains a genuine contribution to this journal's stress-testing validation literature [6–10]. I would referee a revision constructively.

### Required for acceptance

1. Compute and report sector-level trend counterfactuals; recast every "robust in direction" statement as conditional on level-type baselines (MAJOR 1).
2. Report the exact null probabilities (0.249 headline; 0.157 joint across variants) and the power-against-informativeness simulation; reframe abstract/§9 from "the ranking is inverted" to "the ranking was not positively informative; all point estimates negative" (MAJOR 2).
3. Fix the abstract/highlights scoping errors: NAA positive variants; −0.64 attribution; 78,588 vs 79,650 (MAJOR 3).
4. Add the mapping-perturbation table (36 mappings; extraction-boundary sensitivity −0.32 → −0.14) and dual-report n = 6 without coke & petroleum (§3, MINOR 1).

---

*Counts: 3 MAJOR, 8 MINOR. Numbers failing to reproduce: none (0 of ~60 checked). Verification artefacts: independent recomputation from raw record-level CSV; exact 5040-permutation null and joint variant test; 36-mapping perturbation grid; 100,000-draw digitisation Monte Carlo at five error widths; third independent digitisation of Chart 4.4 (max deviation 0.20 pp from pipeline, 0.01 pp from audit); sector-level baseline counterfactuals incl. Poisson log-linear trends.*
