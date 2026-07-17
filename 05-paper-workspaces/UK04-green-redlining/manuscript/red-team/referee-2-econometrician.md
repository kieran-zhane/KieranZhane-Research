# Referee Report 2 — Energy Economics

**Manuscript:** "Green Redlining or Rural Reality? Energy Performance, Deprivation, and the Geography of Mortgage Credit in England and Wales"
**Referee profile:** applied econometrician. I reproduce things; I do not accept a number I cannot trace.
**What I did:** full independent re-estimation of every quoted coefficient from the processed panels (`data/processed/panel_la_quarter.parquet`, `panel_la_month.parquet`, `rural_lad.csv`, `imd_lad_current.csv`, the raw `EB1_existing_domestic_EPCs_by_band_LA.ods`), written in my own code path, not a re-run of `code/03_analysis.py`; cross-checks of figure inputs (`es_mees_coefs.csv`, `es_mees_lending_ext.csv`, `es_2026_coefs.csv`, `fig1_epc_by_imd_decile.csv`) against the text; and a set of additional identification, power, and spatial-dependence probes the paper does not run. I also read `audit/AUDIT.md` and confirm its reproduction claims independently.

---

## 1. Reproduction: everything reproduces

I re-estimated, in independent code, every number I was able to trace, and all of them match `data/processed/analysis_results.txt` and the manuscript to the printed precision:

- **Credit cross-section (Table 2).** β_D = −0.1402 (HC1 SE 0.0238, p = 4.0e-09, N = 296) exactly; the full six-spec suite reproduces as −0.1237 / −0.1734 / −0.1678 / −0.1712 / −0.1797 (SEs 0.0198 / 0.0213 / 0.0226 / 0.0231 / 0.0218), including the two EB1 specifications, which I rebuilt from the raw ODS. β_IMD = −0.3044 (0.0188) ✓. Diagnostics corr(certs/pop, IMD) = +0.291, corr(certs/pop, D-share) = −0.220, 27/296 LAs above 1 certificate per 2.3 residents ✓.
- **MEES-2018 (Table 3).** DiD +0.0269 (0.0041), −0.0028 (0.0030), −0.0185 (0.0028), N = 6,360 ✓. Joint pre-trend Wald tests: F = 8.372 (p = 2.56e-10) transactions, F = 8.035 (p = 7.08e-10) lending, F = 1.868 (p = 0.064) price ✓. The claimed χ²-form equivalence W = 8F gives 67.0 and 64.3 exactly as stated in the Table 3 note ✓. MEES-2020 rows (Table A2) ✓.
- **2026 announcement (Table 4, Table A3).** Pooled DiD +0.0238 (0.0079, p = 0.0028), and all three robustness rows (+0.0238 / +0.0195 / +0.0199; prices +0.0106 / +0.0142 / +0.0148) ✓. All 32 monthly event-study coefficients in Table A3 ✓. N = 5,401 = 318×17 − 5 missing cells ✓.
- **Distributional facts.** Decile endpoints 0.5296 → 0.5672, gap 3.75 pp ✓; Table A1 matches `fig1_epc_by_imd_decile.csv` ✓; rurality regression β_rural = +0.0215 (0.0028, p = 3.88e-14), β_IMD sign flip to +0.0053 (0.0011, p = 1.16e-06), R² = 0.493, corr(F/G, rural) = 0.681, corr(rural, z(IMD)) = −0.416 ✓; possessions β_FG = −0.1032 (0.0182), β_IMD = +0.1980 (0.0219) ✓; Wales ρ = 0.089 ✓.
- **Figure–text consistency.** Quoted path values (−0.058 at 2016Q1 and +0.045 at 2017Q4 for transactions; +0.029 at 2016Q1 and −0.031 at 2021Q4 for lending) match the archived CSVs to rounding, and Figures 2–3 plot those CSVs.
- **Timing of the headline cross-section.** I verified in `03_analysis.py` (the `l21` block) and in the data that the treatment z(D-share) in Table 2 is measured on certificates cumulated to **2021Q4**, matching the 2021Q4 lending vintage. There is no treatment/outcome timing mismatch in the headline regression; the Table 2 note ("cumulative lodged EPCs 2008Q4–2021Q4") is accurate. The 2025Q4 shares are used only where they should be (Figure 1, the rurality cross-section, and the 2026 event-study treatment).

This is an unusually reproducible paper. No number failed. My concerns are about identification, inference, and internal consistency of the claim discipline — not arithmetic.

---

## 2. MAJOR points

### MAJOR 1. β_D is not a certification-intensity artefact — but it is not a "credit-allocation" fact either. It is largely a house-price and North–South gradient, and the manuscript's headline framing does not survive the controls the paper could have run.

**On the shared-source problem I was asked to interrogate.** The treatment (D-or-below share of lodged certificates) and the denominator (lodged-certificate count) both derive from the lodgement flow, and the denominator error is non-classical (corr +0.29 with IMD, −0.22 with D-share). I decomposed the headline coefficient: regressing the numerator and denominator separately on z(D) + z(IMD) gives β_D = −0.285 on log(lending) and β_D = −0.145 on log(certificates). The denominator therefore moves *with* the treatment in the direction that **attenuates** the headline coefficient (−0.285 − (−0.145) = −0.140): high-D areas lodge *fewer* certificates, which mechanically *raises* their lending-per-certificate. This is consistent with the pattern in Table 2 — every specification that removes or controls the certificate denominator (population denominator −0.173, cert-rate control −0.168, EB1 −0.171/−0.180) makes the coefficient *larger* in magnitude, not smaller. **Verdict: the six-spec suite genuinely spans the certification-intensity channel, and β_D is not manufactured by it.** On this specific point the paper is sound and the audit's D-2 fix worked.

**The problem is what β_D is called.** The outcome is £ of outstanding balances. Section 6.2 concedes in one sentence that the association "cannot distinguish lender behaviour from demand composition, tenure mix, price levels, or transaction frequency", but the abstract ("mortgage credit is already allocated away from low-EPC areas"), the highlights, the section heading ("How is credit allocated…"), the visual abstract, and the conclusion all present a 12–18% *credit-allocation* gradient. I tested how much of β_D is price and geography, using only variables already in the paper's own pipeline:

| specification (N = 296, HC1 unless noted) | β_D | SE | p |
|---|---|---|---|
| headline (reproduction) | −0.1402 | 0.0238 | 4.0e-09 |
| + log median price 2021Q4 | **−0.0346** | 0.0246 | 0.16 |
| + churn control (transactions/pop, 2015–2021 mean) | −0.1298 | 0.0274 | 2.1e-06 |
| + rural share (RUC11, the paper's own variable) | −0.0899 | 0.0191 | 2.5e-06 |
| + price + churn + rural | **−0.0197** | 0.0162 | 0.22 |
| + region FE (9 ONS regions + Wales n/a; England only) | **−0.0530** | 0.0236 | 0.025 |
| + price + churn + rural + region FE | **−0.0173** | 0.0150 | 0.25 |
| population denominator + price + churn + rural | −0.0371 | 0.0124 | 0.003 |
| free denominator + price + churn + rural | −0.0153 | 0.0141 | 0.28 |

A single control — the log of the LA's own median transaction price, from the paper's own PPD panel — removes **75%** of the headline coefficient and its significance (price coefficient +0.71, p = 4e-28; corr(z(D), log price) = −0.42; the same happens with the 2021 annual mean price, β_D = −0.0429, p = 0.16). Region fixed effects alone remove 62%. With price, churn, rurality, and region FE together, β_D is −0.017 (p = 0.25). The only version that survives full controls is the population-denominator one, at −0.037 — a fifth of the headline magnitude. β_IMD suffers identically (−0.304 → −0.147 with the price control), for the same reason: deprived areas have cheap houses.

I acknowledge the bad-control objection: EPC ratings are capitalised into prices (the paper's own refs [8], [10], [13]), so conditioning on price partially conditions on the outcome of the mechanism, and my price-controlled β_D is a lower bound on any allocation effect. But the objection cuts both ways: precisely because £-balances scale with collateral values, a £-stock-per-certificate gradient of the same order as the price gradient is *expected under zero differential credit allocation*. The paper cannot adjudicate between "lenders allocate less credit to low-EPC areas" and "low-EPC areas have cheaper houses, so the same loans are smaller in £". Nothing in the manuscript distinguishes loan *counts* from loan *sizes*.

**Required for acceptance:** (i) add the price-conditional and region-FE specifications to Table 2 and report them with the same prominence as the denominator suite; (ii) reword the abstract, highlights, §6.2 heading, visual abstract, and conclusion from "less mortgage credit / credit allocated away" to something the data supports — e.g. "lower outstanding £ mortgage balances per certificate, largely reflecting lower property values"; (iii) either present the 12–18% band with an explicit statement that most of it is absorbed by local price levels, or make the surviving ~4% population-denominator, price-conditional estimate the quoted magnitude. As written, the paper's "most robust" fact — the one fact the abstract says survives everything — is robust to the denominator but not to the first control an Energy Economics reader will ask for.

### MAJOR 2. The 2026 announcement event study fails a joint pre-trend test that the paper never runs — violating its own stated standard — and the price result does not survive region×month fixed effects.

Section 1 states: "every event study carries its pre-trend test". This is not true of the paper's centrepiece novelty. Table 3 reports joint pre-trend tests for MEES; no pre-trend test is reported anywhere for the 2026 design, despite §6.4 calling it "the cleaner design" and despite Table A3 showing individually significant pre-announcement coefficients (2025-02, 2025-03, 2025-04, 2025-06 for transactions; five months for prices).

I ran the test the paper's protocol requires: a cluster-robust joint Wald test that the eleven pre-2025-12 z(D)×month interactions are zero, in the paper's own specification:

- **log transactions: F(11,·) = 7.66, p = 9.6e-12.**
- excluding the SDLT months 2025-03/04: F(9,·) = 6.53, p = 1.5e-08.
- log median price: F(11,·) = 3.87, p = 3.0e-05.

These are the same order as the MEES failures (F = 8.4, 8.0) that the paper itself used to demote the MEES DiDs to "descriptive". By the manuscript's own claim-discipline rule, the +2.4% announcement effect must carry its failed pre-trend test and the same descriptive label — or the paper must argue explicitly why an oscillating pre-path (SDLT forestalling, −0.083/+0.061) is benign here but disqualifying for MEES. It cannot silently apply two standards. Note also that the post-window coefficients (+0.012 to +0.021) are *smaller* than several pre-window swings; the pooled significance rests on the post months being consistently positive, which four months cannot distinguish from the tail of the pre-period oscillation.

To be fair to the design, I also probed it in directions that support it: (a) a permutation test (1,000 reassignments of z(D) across LAs, exact TWFE recomputation) gives two-sided p < 0.001, permutation SD 0.0063 — the transactions estimate is not cluster-SE fragility; (b) with region×month fixed effects the transactions coefficient is, if anything, larger (+0.0263, SE 0.0076); (c) dropping the partially treated month 2026-01 from the pre-period (the announcement is 21 January; the paper leaves January in "pre" without comment) gives +0.0235 (0.0081). **But the price result dies under region×month FE: +0.0044 (SE 0.0045, p = 0.32)** — the "+0.98% to +1.48% per SD" price claim in §6.4 and the abstract is a between-region trend, not a within-region response, and should be withdrawn or reported as such.

**Power.** The pooled cluster SE of 0.0079 implies an 80%-power MDE of 2.2% — the paper's "roughly 2%" disclosure is accurate and I confirm it. But the flip side is not disclosed: the estimate (+2.38%) sits essentially *at* the design's MDE. If the true effect were 1%, the design's power is 24% and the expected published magnitude conditional on significance is 2.0× the truth; at a true 1.5%, power 47% and exaggeration 1.45×. A first significant estimate at the MDE boundary of a four-month window is exactly the configuration in which Type-M error is largest. The re-estimation promise in §7.3 is the right instinct; the current text should state the exaggeration risk, not only the detection threshold.

**Required:** report the joint pre-trend test for the 2026 design; relabel the transactions result symmetrically with MEES (descriptive/suggestive) or justify the asymmetry; drop or demote the price claim (it fails region×month FE); add the 2026-01 exclusion row; add one sentence on Type-M risk at the MDE.

### MAJOR 3. Spatial dependence is unaddressed, and it matters quantitatively: Moran's I of the headline residuals is 0.64, and the cross-sectional HC1 inference is not credible as stated.

The paper estimates cross-sections over 296 contiguous local authorities with HC1 standard errors and panels with LA-clustered standard errors, with no spatial correlation structure and no regional controls anywhere. Both the treatment and the outcome are strongly spatially organised. Using LAD population-weighted centroids from the ONSPD (the paper's own source):

- **Moran's I of the headline Table 2 residuals (k = 10 nearest neighbours, row-standardised): I = 0.644, permutation p < 0.001.** Moran's I of z(D-share) itself is 0.33. Residual spatial correlation of this size means the HC1 SEs in Table 2 (and Table A4) are overstated in precision by a large factor; the effective number of independent observations is far below 296.
- Clustering the headline SEs by ONS region (9 clusters) gives SE 0.031 vs 0.024 — still "significant", but 9 clusters is below any credible asymptotic threshold, and the more important finding is the *point estimate*: within-region β_D is −0.053 (MAJOR 1), so most of the headline association is *between* broad regions. A reader cannot tell "low-EPC areas get less credit" from "the North has older housing stock, lower prices, and smaller mortgage balances".
- In the panels, LA-clustering is not the issue; common regional shocks are. MEES-2018 transactions falls from +0.0269 to **+0.0151** (SE 0.0047, cluster-LA, FEs absorbed) under region×quarter FE — a 44% drop — while lending is more stable (−0.0185 → −0.0152). The 2026 transactions DiD is robust (+0.0263), the 2026 price DiD is not (+0.0044, n.s.; see MAJOR 2).

**Required:** Conley (spatial HAC) or region-clustered wild-bootstrap SEs for every cross-sectional estimate; region FE columns in Table 2 and Table A4; region×time FE robustness rows for all three panel designs; and a Moran's I diagnostic reported alongside Table 2. None of this needs new data — I computed all of it from files already in `data/raw/`.

---

## 3. MINOR points

1. **Pre-trend tests are run on a different estimator than the DiDs they qualify.** Table 3's F-tests come from the *binary top-quartile* event study, while the pooled DiDs are *continuous-treatment*. I ran the continuous-treatment pre-trend tests: F = 12.4 (transactions) and F = 21.1 (lending) — worse. The descriptive labels survive (a fortiori), but the paper should test the design it pools, or state the mismatch. (Also: the ES window starts 2016Q1 while the DiD pre-period starts 2015Q1; 2015 is untested.)
2. **2026-01 sits in the pre-period.** The announcement is 21 January 2026 and post = 2026-02+, so a one-third-treated month anchors the control period; §6.4 defines post but never flags this. My check (drop 2026-01: +0.0235, SE 0.0081) shows it is innocuous — say so in the robustness table.
3. **Stale-snapshot present tense.** The lending cross-section is 2021Q4, but the abstract and §6.2/§7.2 narrate it in the 2026 present ("mortgage credit *is already allocated* away…", "as the 2030 mandate arrives, low-EPC areas *are* already credit-thin"). §8 concedes it is "a 2021 snapshot". Use past/dated wording in the abstract and discussion; four and a half years is a long time in a mortgage market undergoing the very product shift the paper documents ([3]).
4. **UK Finance coverage could itself be spatially selective.** The ~73% participating-lender coverage is disclosed, but the identifying assumption ("participating-lender share does not vary systematically across areas") is exactly the kind of claim the paper elsewhere tests. Specialist/non-bank lenders concentrate in precisely the low-EPC, high-yield rental stock. At minimum, flag the direction of the possible bias.
5. **Whole-sector modal allocation is not disclosed.** §4 says postcode sectors "map to districts through the ONSPD with a 99.99% match rate", but `02_clean.py` (`sector_to_lad`) assigns each sector's *entire* lending to its modal LAD. Sectors straddling LAD boundaries introduce lending measurement error correlated with urban form. One sentence, and ideally a robustness check dropping straddling sectors.
6. **Wales in the 2026 design.** Welsh LAs have mean z(D-share) = +0.81 — treatment partially proxies country. Region×month FE absorbs this (and the transactions result survives), but the manuscript should note that the 2026 identifying variation is disproportionately Welsh/Northern and show the England-only row.
7. **Quarterly median price is the median of monthly medians** (`build_panels` in `02_clean.py`), not the quarterly median. Harmless for the ES, but state it, or compute the true quarterly median from the transaction file.
8. **Outliers/possessions: pass.** I verified the headline β_D is robust to excluding City of London and Isles of Scilly (−0.130) and to trimming the DV at 2/98% (−0.133); the possessions claims-rate has no pathological outliers (max 2.7 per 1,000). No action needed — report for completeness.

---

## 4. Answers to the specific questions in my brief

- **Do the numbers reproduce?** Yes — every one I checked, exactly (Section 1). Nothing failed.
- **Is β_D identified, or a certification-intensity artefact?** Not a certification-intensity artefact: the shared-lodgement-source error *attenuates* β_D (denominator decomposition, Section 2, MAJOR 1), and the six-spec suite genuinely covers that channel. But it is identified only as a conditional correlation in £-balances; as the "credit-allocation" fact the paper headlines, it is not identified — ~75% of it is local price levels and ~60% is between-region variation, and it is statistically dead under both together.
- **Timing mismatch (UK Finance 2021Q4 vs EPC 2025Q4)?** Checked in code and data: the headline uses 2021Q4 treatment against 2021Q4 lending — no mismatch. The genuine timing problem is narrative (MINOR 3).
- **Is "descriptive" sufficient for the failed MEES event studies?** Reporting them is correct (Roth [35] is properly invoked; suppressing them would be worse). But the paper then *uses* the descriptive lending pre-path as affirmative evidence ("credit was already declining… the endpoint of a gradual reallocation", §6.3/§7.1) — an interpretation the failed design cannot carry, particularly since the same smooth drift is what a regional price/composition trend produces, and MEES transactions halves under region×quarter FE. Descriptive labels must apply to the interpretation, not only the coefficient.
- **2026 power:** MDE(80%) = 2.2% pooled; the +2.38% estimate sits at the boundary; exaggeration ratio ≈ 2 if the truth is 1%. Distinguishable from noise (permutation p < 0.001), but not — on the paper's own pre-trend standard, which it fails at F = 7.66 — attributable to the announcement yet.
- **Spatial dependence:** Moran's I = 0.644 on headline residuals; HC1 SEs not credible; region FE moves the point estimates materially. Must be addressed (MAJOR 3).

## Recommendation: **MAJOR REVISION**

The data infrastructure, reproducibility, and disclosure discipline are the best I have refereed in this literature, and the rurality result (Fact 2) is clean, well-identified for what it claims, and novel. But the paper's self-declared "most robust fact" is mislabelled in a way that its own data refutes (MAJOR 1), its headline natural experiment violates the paper's own pre-trend protocol (MAJOR 2), and the inference framework ignores first-order spatial dependence (MAJOR 3). All three are fixable with data already in the repository, which is why this is a major revision and not a rejection.

**Counts: 3 MAJOR, 8 MINOR. Numbers failing reproduction: 0.**

---
*Independent re-analysis code: `referee2_repro.py`, `referee2_part2.py` (referee's scratch area); all probes computable from `data/processed/` and `data/raw/` as shipped.*
