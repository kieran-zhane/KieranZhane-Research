# Referee Report — Ecological Economics

**Manuscript:** "Retrofitting the Metric: What Britain's Energy-Efficiency Subsidies Do and Do Not Change"
**Referee 2** (applied econometrics, policy evaluation, difference-in-differences)
**Date:** 16 July 2026

---

## Summary of the paper

The paper assembles a 296-LA × 2017–2025 open-data panel linking edition-differenced ECO delivery flows to the official (LILEE) fuel-poverty rate and to court possession claims. It reports (i) strong targeting of ECO on deprivation (r = 0.70; 3.5× quintile gradient); (ii) collapse of a raw cross-sectional long-difference gradient (−0.52 → −0.06 pp per 10 measures/1,000 hh) under two baseline controls; (iii) within-LA TWFE estimates of −1.76 pp per +100 measures/1,000 hh on the official metric, corroborated by a binarised-onset, Callaway–Sant'Anna-style group-time design (post-onset ATT −0.757 pp, deepening to −1.93 pp at e = +4); (iv) null effects on possession claims; and (v) a rejected ECO3→ECO4 instrument reported as a design lesson. The framing — effects on the metric are not effects on hardship because LILEE embeds the treated dwelling attribute — is the paper's central contribution.

The question is well chosen for this journal, the data construction is unusually careful, and the estimand discipline (metric vs hardship) is mostly maintained. My concerns are with the causal weight placed on the group-time design and its pre-trend evidence, the sensitivity of the binarisation, and an unresolved tension in how the modelled outcome can transmit LA-specific treatment at all. These are fixable, but they require new analysis, not wording changes.

## Reproduction

I re-ran `code/03_analysis.py` against `data/processed/analysis_panel.csv` in an isolated copy (workspace venv, Python 3.13). The regenerated `analysis_summary.json` is **byte-identical** to the deposited one. I then checked every number in the manuscript against that JSON and the pipeline code:

- Table 2: r = 0.697 (JSON `selection.pearson_r_imd_cumECOdec2021` = 0.6967) ✓; r = 0.508 ✓; quintile means 56.96 / 76.49 / 88.35 / 119.02 / 198.91 ✓; Q5/Q1 = 3.49 ("3.5×") ✓.
- Table 3 / Figure 2: −0.523 (se 0.082, R² 0.378) and −0.060 (se 0.033, p = 0.0668, R² 0.867), N = 296 ✓; figure slopes −0.052 / −0.006 are these ÷10 ✓.
- Table 4: B1 −1.7587 (se 0.3146, p = 2.3e−08), N = 1,776, R² 0.858 ✓; B2 +0.0119 (0.0080, p = 0.135), N = 1,480 ✓; B3 lead −0.0083 (0.0090, p = 0.355) with lag +0.0135 (0.0088), N = 1,184 ✓. I verified in the code that the lead is a genuine within-LA `shift(-1)` and that the LILEE-only filter yields the balanced 296 × 6 panel.
- Table 5: ATT −0.7568 (boot se 0.2669, p = 0.0046, B = 999) ✓; all nine event-time cells match `F_CS.event_time` to rounding (e = +4: −1.9332, se 0.4825) ✓; threshold 10.2635 ✓; cohorts 43/27/7/10, never-treated 158, always-treated 51 ✓; pre-onset Wald 2.950 (df 4), p = 0.566 ✓.
- Table 6: −0.0255 (0.1481, p = 0.864), N = 2,066; −0.0419 (0.0288, p = 0.145), N = 2,064 ✓; Ns reconcile with the stated Isles of Scilly / Melton 2020 / City of London 2023 gaps ✓.
- Appendix A2: medians 6.41/4.93, persistence r = 0.778, IMD b = −0.287 (p = 0.0008), baseline-fp b = +0.186 (p = 0.134), model F = 5.875 ("5.9") ✓. A3: all coefficients, SEs, p-values, F = 1.112 (p = 0.332), N = 888, R² 0.897, and the quartile path means ✓. A1: England cumulative 3,641,293 and annual flows, incl. the 179,127-raw / 179,129-floored distinction ✓.
- Figures 1–3 are consistent with `04_figures.py` and with the stated annotations (median 103, Bradford 602, Isles of Scilly 0; quartile divergence −4.76 vs −1.07 by 2024).

**No reported number failed to reproduce.** I did not independently re-parse the raw XLSX editions or re-download the gov.uk anchors; for those I rely on `audit/AUDIT.md`, which reports independent hand-parses (Birmingham, Rutland, Oxford's −2 cell, North Yorkshire aggregation) and checksum-matched re-downloads. The audit's cautions E1–E7 are visibly implemented in the manuscript. This level of reproducibility is far above the norm and the authors should be commended for it.

However, reproducing the numbers is not the same as accepting the inference, and several of the checks I ran beyond the deposited outputs cut against the manuscript's stronger claims. Details below.

## MAJOR comments

### M1. The group-time design assumes unconditional parallel trends between groups the paper itself shows are very different

The CS-style estimator (Section 5; `cs_aggregates` in `03_analysis.py`) compares onset cohorts to **never-treated** LAs with **no covariate conditioning at all** — no doubly-robust adjustment, no region, no deprivation, nothing. From the deposited panel I computed group characteristics: never-treated LAs (n = 158) have mean IMD 15.9 and mean 2021 LILEE rate 10.7%; the treated cohorts (n = 87) have mean IMD 22.2 and 2021 rate 13.7%; the excluded always-treated (n = 51) have mean IMD 28.0 and 2021 rate 16.0%. The paper's own Section 6.1 establishes that delivery tracks deprivation (r = 0.70). So identification in Section 6.2's headline robustness check rests on much-less-deprived, lower-fuel-poverty LAs supplying counterfactual trends for more-deprived LAs, precisely across 2023–24, when the national LILEE rate moved sharply for reasons (energy prices, stock-wide efficiency trends) that plausibly did **not** move all deprivation strata in parallel. Raw group means in the panel: 2021→2024 the never-treated fell 1.70 pp, treated cohorts 3.51 pp, always-treated 4.88 pp — a monotone gradient in baseline level that is equally consistent with treatment effects and with level-dependent (non-parallel) responses to the 2023–24 shock.

The manuscript concedes exactly this threat — but only for the Figure 3 quartile contrast, which it demotes to "descriptive support" (Section 6.2, Section 5). The CS estimator, which shares the vulnerability in full, is instead promoted to "the paper's main internal-validity result for the metric outcome." That asymmetry is not defensible.

**Required:** (a) estimate the group-time ATTs conditionally — Callaway and Sant'Anna's own doubly-robust machinery exists for this; condition at minimum on IMD score and baseline (2019) rate, ideally within region; (b) add a region×year fixed-effects variant of the TWFE specification (year FE are national and absorb none of the regional differential shock; with 9 regions × 6 years this costs little); (c) report the covariate balance table across never-treated / cohorts / always-treated. If the estimates survive (a)–(c), the paper's claim is much stronger; if not, that is itself a finding consistent with the paper's thesis.

### M2. The pre-trend evidence does not cover the cohort that drives the results, and the manuscript over-reads it

I decomposed the event-time cells by cohort (replicating `cs_aggregates` cell-by-cell). The composition is:

- e = +4 is **cohort 2020 only** (43 LAs, calendar 2024). e = +3 is cohorts 2020 + 2021 (calendar 2023–24). The "deepening dynamics" (−1.26, −1.93) therefore live entirely in 2023–24 calendar time — the years of the large national LILEE movements flagged in M1.
- **Cohort 2020 contributes zero pre-onset placebos.** Its only pre-year is 2019, and the short-difference placebo needs 2018, which is a LIHC year outside the estimation panel. So the joint Wald (2.95, df 4, p = 0.566) is computed from at most 44 treated LAs (cohort 2021 contributes only e = −1; e = −4 rests on the 10 LAs of cohort 2024; e = −3 and −2 on 17). The largest cohort — the sole source of the headline e = +4 estimate — is never pre-tested.
- The one moderately sized placebo, e = −1 = −0.37 pp (se 0.25), is **half the magnitude of the overall post-onset ATT** (−0.757) and has the same sign. With 44 LAs behind it, "small and jointly insignificant" (Section 6.2) is doing a lot of work; it is equally consistent with anticipation (delivery ramping before it crosses the threshold) or with the differential trend of M1.

The manuscript cites Roth [35] and says the right words ("necessary, not sufficient", Section 5), but then the abstract claims "insignificant pre-trends" and Section 7.1 upgrades this to "clean pre-trends" as an argument that the profile "is what a genuinely effective delivery programme should produce." Given the composition above, a passed test this under-powered licenses very little.

**Required:** (a) report per-event-time treated counts and the cohort → calendar-year mapping in Table 5 (a single added column suffices); (b) state explicitly that cohort 2020 has no pre-period test; (c) quantify the power of the pre-test, or better, report Rambachan–Roth-style sensitivity bounds (what magnitude of post-onset violation, relative to the observed pre-trend uncertainty, would overturn the ATT?); (d) soften "clean pre-trends" throughout.

### M3. The 75th-percentile binarisation is consequential, not innocuous, and no sensitivity is reported

The manuscript presents the p75 flow threshold (10.26/1,000 hh) as "a transparent binarisation" (Section 5) but reports no sensitivity to it. I re-computed the overall post-onset ATT (point estimates, same estimator, same never-treated logic) at alternative thresholds using the deposited panel:

| Threshold | Overall post ATT | Cohorts (2020/2021/2023/2024) | Always-treated excluded | Never-treated |
|---|---|---|---|---|
| p70 (9.02) | −0.62 pp | 46/26/7/11 | 65 | 141 |
| p75 (10.26) | −0.76 pp | 43/27/7/10 | 51 | 158 |
| p80 (12.44) | −1.26 pp | 33/24/11/7 | 40 | 181 |

The point estimate **doubles** between p70 and p80. The sign is stable, so the qualitative claim survives, but the reported magnitude is an artefact of one untested tuning choice, and the manuscript quotes −0.757 (p = 0.005) to three digits. Relatedly, the 51 excluded always-treated LAs are the most deprived (mean IMD 28.0) and most heavily treated (mean cumulative stock 223.5/1,000 hh by Dec 2021 — nearly double the treated cohorts' 121.7). Excluding them is standard practice (no pre-period), but it changes the estimand: the ATT is for mid-intensity, late-onset LAs, whereas the TWFE coefficient is dominated by exactly the high-stock LAs the CS design drops. The two estimators do not estimate the same thing, which matters for how "corroboration" is claimed (see M5).

**Required:** a threshold-sensitivity table (at least p70/p75/p80, with bootstrap SEs), an explicit characterisation of the excluded always-treated group, and a sentence on estimand scope.

### M4. The paper's two claims about the outcome's construction are in tension, and the tension matters for identification

Section 3 states that the sub-regional model's predictors are "static attributes (tenure, dwelling age, dwelling type, household composition, Mosaic classification, region) that retrofit does not change, so LA-level movement enters through the regional totals to which the estimates are constrained ... and through the model's annual re-estimation," citing [41]. Section 8 repeats this to argue the small-area machinery "is not itself a mechanical transmission channel."

Taken at face value, this claim creates a problem the manuscript does not confront: **if LA-level estimates cannot register LA-specific efficiency change, what exactly does the −1.76 pp TWFE coefficient measure?** Under the stated mechanism, within-region cross-LA movement in the outcome is generated by regional totals (which do embed efficiency) being distributed across LAs via static attributes and re-estimated coefficients. Then the estimated "effect of delivery where it lands" could substantially be regional improvement allocated to attribute profiles that correlate with delivery (deprived, old, inefficient stock) — a modelled artefact with misattributed LA-level incidence. LA and national-year fixed effects do not absorb region-by-year shocks distributed this way; this is the same hole as M1(b), and region×year FE is the direct test.

Conversely, if the sub-regional model does incorporate LA-level EPC/efficiency data more directly than the manuscript says, the "static predictors" defence of Section 8 is wrong and the definitional coupling is tighter than described. Either way, the description of [41] needs to be verified and the paper needs to say which world it is in, because the interpretation of every fuel-poverty coefficient — including how "mechanical" the mechanical component is — depends on it.

**Required:** reconcile the description of the small-area methodology with [41] precisely (which inputs vary at LA level and over time?); run the region×year robustness; and adjust the Section 7.2 "delivery-linked measurement" recommendation accordingly, since it currently presumes the LA estimates can be decomposed in a way Section 3 says they cannot.

### M5. "Sign, significance, and dynamics all match" overstates the TWFE–CS agreement

I computed the implied-dose check the manuscript should contain. Using the deposited panel, the extra cumulative stock accumulated by treated cohorts relative to never-treated between g−1 and each event time, multiplied by the TWFE coefficient (−1.759/100), gives the TWFE-implied ATT profile: −0.19 (e=0), −0.40, −0.46, −0.61 (e=+3), −0.89 (e=+4). The CS profile is −0.22, −0.48, −0.51, −1.26, −1.93. At e = 0–2 the agreement is striking (within 0.05 pp) — genuinely strong corroboration the authors currently leave on the table. At e = +3 and +4 the CS estimates are **twice** the TWFE-implied dose response. Those are exactly the cells identified from calendar 2023–24 with no pre-tested cohort (M1, M2). So the honest statement is: the designs agree closely where the data can discipline them, and diverge precisely where differential-shock confounding would appear. Section 6.2's "Sign, significance, and dynamics all match ... the paper's main internal-validity result" should be replaced with this quantitative comparison, which is both more informative and more defensible.

**Required:** report the implied-dose comparison (one small table or figure) and discuss the e ≥ +3 divergence rather than claiming full agreement.

## MINOR comments

1. **Causal-language leak in the Highlights.** Highlight 2: "+100 ECO measures per 1,000 households **lowers** official fuel poverty by 1.8 pp" — a causal verb applied to the TWFE association, and the only place in the paper where the estimand discipline slips outright. Highlight 3's "−1.9 pp after 4 years" also carries no flag that this rests on a single cohort in a single calendar year (M2). Elsewhere the discipline is genuinely well maintained (e.g., Section 6.2's "It is evidence that ECO moves the policy metric; it is not, by itself, evidence of reduced hardship" is exemplary).
2. **Table 5 should show its skeleton.** Add treated-unit counts per event time (10/17/17/44 pre; 87/77/70/70/43 post) and the calendar years each cell draws on. Most of M2 becomes visible to the reader at a glance.
3. **B2/B3's positive flow coefficients deserve a sentence.** The lagged-flow coefficient is +0.012 (p = 0.135) and +0.014 with the lead control — "single-year flows are too noisy to detect" (Section 6.2) glosses over the fact that the point estimate is *positive*, consistent with contemporaneous targeting of delivery toward LAs with adverse level/trend movements. Say so; it strengthens, not weakens, the selection narrative.
4. **Possessions nulls need minimum-detectable-effect context.** Landlord claims: mean 2.92 per 1,000 hh (sd 2.29); the 95% CI on the stock coefficient is [−0.32, +0.27] per +100 measures/1,000 hh. For the median within-LA stock growth over the window (≈34/1,000 hh) that is roughly ±0.10 claims/1,000 hh, or ±3.4% of the outcome mean — so the design rules out only fairly large area-level effects. Section 6.3's second reading concedes this qualitatively; report the numbers. Also consider PPML given the count-rate outcome, and state whether conclusions change.
5. **CS inference detail.** The p = 0.005 is a normal approximation on the bootstrap SE (`p_normal` in the code). Report percentile bootstrap CIs as well; with B = 999 they are free.
6. **Figures.** Figure 3's x-axis runs to 2025 with no 2025 data point (LILEE 2024 is the last data year) — trim it, since the possessions panel *does* run to 2025 and the dangling tick invites misreading. Figure 2(b): the fitted line extends to residual ≈150 while the binned points end near 55; note in the caption that the line is fitted to unbinned LA-level data, or clip the line to the support. Otherwise the figures are clean, correctly labelled, and captions are self-contained.
7. **Replication-package hygiene.** The module docstring of `03_analysis.py` describes design C as "region FE + baseline rate," and a comment reads "region = first character grouping" — the code (correctly, per the manuscript) uses baseline rate + IMD, no region FE. The variable `reg` holds IMD. Stale comments in an otherwise exemplary package; fix before deposit.
8. **The rejected instrument (Section 5, Table A2): keep it.** It is honestly labelled (the audit's R4 correction — "shifter-relevance diagnostic, not a literal first-stage F" — is properly implemented), it is short, and the design lesson (eligibility-rule changes re-target by construction, and re-targeting is what exclusion cannot absorb) is genuinely useful to this journal's readership. I would compress the Section 5 paragraph by a third and let A2 carry the detail, but do not cut it.
9. **Timing assumption.** Treatment onset is defined on calendar-year flows (Dec–Dec) while fuel-poverty "data years" are modelled statistics with their own reference timing; ATT(g,g) mixes partial exposure. One sentence stating the assumed alignment would suffice.
10. **IMD for merged authorities** is an unweighted mean of predecessors (disclosed, Table A4). For quintile assignment this is harmless, but a household-weighted version (2019 households are available) would cost little; at minimum note the affected LAs are few (~10).
11. **One floored cell.** The Oxford 2019 −2 treatment is transparent and immaterial; Table A1's raw/floored distinction is exactly right. No action needed — noted here because I checked it.

## Assessment

The data infrastructure, the reproduction standard, and the metric-vs-hardship framing are the paper's real strengths, and the collapse result (Table 3) is convincing and important on its own. But the manuscript currently rests its causal corroboration on a group-time design whose control group the paper's own first result disqualifies from unconditional comparability, whose pre-trend test never touches the driving cohort, and whose magnitude doubles under an unreported tuning choice. All of my requests are implementable with the deposited data and code, and several (conditional CS, region×year FE, threshold table, implied-dose comparison) may well strengthen the paper. The nulls-plus-mechanical-metric thesis does not require the CS point estimates to be exactly right — which is all the more reason to present them with the sensitivity they actually have.

## Recommendation: **Major revision**

---

*Note on independence: this review used the manuscript, RESULTS.md, `analysis_summary.json`, the pipeline code, the figures, and `audit/AUDIT.md`. Reported reproductions were performed by this referee in an isolated environment; no project file was modified. Other referees' reports were not read.*
