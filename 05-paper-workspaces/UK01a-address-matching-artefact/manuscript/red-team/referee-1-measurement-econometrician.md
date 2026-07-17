# Referee Report 1 — Energy Economics

**Manuscript:** "One Address, 75,522 Companies: How the Registered Office Inverts Effect Estimates in Firm-Level Address Matching" (G3 working draft, 2026-07-16)

**Referee profile:** applied microeconometrics; measurement error, record linkage, administrative data.

**Recommendation: MAJOR REVISION.**

I reproduced the pipeline outputs rather than trusting the manuscript. Every number I checked in Tables 2–10 and A1–A3 reproduces exactly from `data/processed/01_epc_stats.json`, `02_match_stats.json`, `03_analysis_stats.json`, and from independent recomputation on `analysis_sample.parquet`, `ch_addresses.parquet`, and `regoffice_concentration.parquet`, including refitting M1 and M4 from the microdata (coefficients agree to three decimals). The sign reversal is real: it is present in the raw unadjusted rates of the unfiltered T1 sample (band A 5.46%, band C 1.63%, band F 0.51% open insolvency), not manufactured by the model, the separation handling, or the sample-size difference between M1 and M4; I verified in the code that the concentration filter is the only difference between the two specifications. The concentration measurement (81.36% / 39.46% asymmetry, maximum 75,522, care-of 1 of 75,522), the T2 floor-mismatch rate (81.88% = 316,874/386,976), and the selection profiles (median co-registrants 52 under T1 vs 2 register-wide) all reproduce exactly.

That is the good news, and it is substantial: this is one of the most reproducible manuscripts I have refereed. However, I went beyond reproduction and ran diagnostics the authors did not, and three of them change the paper materially. The inversion survives; the paper's *explanation* of it, its *inference*, and one piece of its *narrative about its own estimation pathologies* do not.

---

## MAJOR POINTS

### MAJOR 1. The mechanism is misattributed: the band-A inversion is driven by insolvency practitioners' addresses (reverse causality), not by "well-rated agent buildings hosting high-insolvency shells"

Section 5.4 states: "Agent offices are large, modern, well-rated office buildings (bands A and B), and they host tens of thousands of shell, dormant, and agent-administered companies whose open-insolvency rates are high; the tripled event rate is the signature of that population entering the sample," and claims this "explains every feature of this table." It does not. I decomposed the unfiltered T1 sample by register-wide address concentration:

| Stratum (companies at address) | n | Events | Rate |
|---|---:|---:|---:|
| ≤5 | 150,018 | 1,332 | 0.89% |
| 6–10 | 24,144 | 296 | 1.23% |
| 11–100 | 114,834 | 1,977 | 1.72% |
| 101–1,000 | 146,103 | 7,225 | 4.95% |
| >1,000 | 50,013 | 125 | **0.25%** |

Two facts contradict the manuscript's story. First, the mega-agent stratum (>1,000 companies per address) has the *lowest* open-insolvency rate in the table — formation-agent shells are overwhelmingly young, live companies, not insolvent ones. Second, the stratum that contributes 68% of M4's events (101–1,000) is dominated by a different institution entirely. I flagged every register address hosting ≥3 companies of which ≥50% are in an open insolvency status — the signature of an **insolvency practitioner's office**, to which a company's registered office is routinely migrated upon the office-holder's appointment. There are 2,767 such addresses on the register, and **74.1% of all unfiltered T1 events (8,123 of 10,955) sit at them**. The three largest in the sample are unambiguous: 26 Stroudley Rd, Brighton (265 matched firms, 263 in open insolvency), Riverside House, Irwell St, Manchester (155/136), and 340 Deansgate, Manchester (125/95). Dropping **those three addresses alone** — 3 of 2.7 million — moves the M4 band-A odds ratio from 2.62 to **0.538** (CI 0.45–0.65), i.e., back to the filtered estimate. The band-A inversion is not a diffuse property of agent contamination; it is a handful of IP offices in well-rated buildings whose resident population is insolvent *by construction of the address field*.

Band F's "protection" (OR 0.625) is a separate channel and closer to the manuscript's story: F-rated agent/serviced stock hosting young live shells (7 Bell Yard, WC2A 2JR, band F, hosts 6,089 matched firms with 26 events, 0.43%). Note also that the 15.3% band-F share of the >1,000 stratum is what drags F down.

This matters for three reasons. (i) The dominant mechanism is **reverse causality — the outcome moves the regressor**: insolvency causes the registered address to change, and the new address's EPC band is then attributed to the firm. That is not linkage error in any existing sense (the link is string-correct and the address is genuinely current); it is outcome-driven reassignment of the linking variable, and to my knowledge it is undocumented — a *stronger* novelty claim than the one the paper makes, and the authors should make it. (ii) The institutional section (Section 2) must add the insolvency-practice rule that produces it (registered-office change on appointment of a liquidator/administrator). (iii) The channel contaminates the *filtered* model too: see Major 3.

**Required:** decompose the M4 inversion by channel (IP-signature addresses vs formation-agent addresses vs residual), rewrite Sections 5.4 and 7.1 accordingly, add the address-migration institution to Section 2, and add a leave-out or IP-screen diagnostic. I suggest a less outcome-circular screen than mine, e.g., flag an address if ≥k co-registered companies *other than the focal firm* are in an insolvency status.

### MAJOR 2. Inference: nothing is clustered, and the headline "p < 10⁻⁷⁷" does not survive clustering — while clustering itself is a cheap diagnostic the paper misses

The band regressor is constant within premises, and the whole point of the paper is that thousands of firms share one premises (a matched premises hosts up to ~30,600 companies; M4 has 476,437 observations at ~109,000 premises). Every model in the paper uses iid standard errors. Refitting M4 with standard errors clustered on `premises_key`:

- band A: OR 2.621, CI [0.891, 7.703], **p = 0.080**
- band F: OR 0.625, CI [0.330, 1.186], p = 0.150

All six M4 band terms lose conventional significance. The claims "p < 10⁻⁷⁷" (title-adjacent, Abstract, Sections 1, 5.4, 8) and "directional, sign-reversing, and arbitrarily significant in large samples" (Section 7.1) are artefacts of treating 42,000 replicates of one building's certificate as independent observations. M1 is essentially unaffected by clustering (band F: OR 2.042, CI [1.360, 3.064], p = 5.7×10⁻⁴; band A p = 0.020) because the filtered sample has ~1.5 firms per premises — which is itself a nice result the authors should report.

This also falsifies Section 7.1's claim that "No goodness-of-fit statistic, no standard error, and no match-rate audit flags it." A premises-clustered standard error — the correct default for any premises-level regressor — flags it loudly: the naive model's precision collapses by two orders of magnitude while the filtered model's does not. That is a *cheaper* diagnostic than anything on the current checklist and it belongs on it.

**Required:** (i) cluster all models at the premises level (or registered-address level; report both if they differ); (ii) restate every headline significance claim; (iii) correct Section 7.1 and add clustering to the Section 7.2 checklist. The point estimates and the inversion survive; the rhetoric of "enormous precision" does not, and a measurement paper cannot itself commit the clustered-data error.

### MAJOR 3. Outcome-informative sample construction inside the "clean" model: missing-SIC deletion removes 15% of events, and IP-signature addresses persist through the filter

Two findings from the microdata that the manuscript does not report:

1. **Listwise deletion on SIC is informative on the outcome.** The primary sample has 150,018 firms and 1,332 events (0.888%); the estimation sample has 148,594 and 1,131. The 1,424 dropped firms — all dropped for missing `sic_section` — have an open-insolvency rate of **14.1%** (201 events; 199 of the 201 are in Liquidation). Companies in liquidation disproportionately carry no SIC in the snapshot. The deletion removes 15.1% of the events, non-randomly. By band, the dropped events are B 28, C 60, D 63, E 32, F 6, G 11 — dropped-firm event rates *rise* with band (F 26%, G 37%), so the M1 gradient likely survives and may steepen, but this must be shown, not assumed. **Required:** report the differential; re-estimate with an explicit "SIC missing" category rather than deletion.

2. **The reverse-causality channel of Major 1 leaks through the ≤5 filter.** 244 primary-sample firms sit at IP-signature addresses (≥3 co-registrants, ≥50% insolvent), of which 191 are events; 140 of M1's 1,131 estimation events (12.4%) are at such addresses. For these firms the certificate describes the liquidator's premises, not the firm's. I refit M1 excluding them: band A 0.506, band B 0.950, **band D 1.095 (p = 0.27)**, band E 1.284 (p = 0.012), band F 2.127 (p = 1.7×10⁻⁴), band G 0.911. The endpoints are robust; the middle of the gradient weakens and D loses significance. "Monotone from A through F" (Section 5.3) needs qualification, and the exclusion (or an equivalent screen) should be a reported robustness row in Table 10. Note my screen conditions on an outcome-based address property, so the event count falls mechanically; the authors should implement the leave-self-out version and discuss.

### MAJOR 4. The account of the separation fix is contradicted by the shipped results: the "erratic band-G" path survives the convergence guard and is concealed by Table 9's omission of band G

Section 5.1: "In an earlier run, separation caused five of seven models to report coefficients despite silent non-convergence, with erratic band-G odds ratios that moved from 0.81 to 3.35 across thresholds; those numbers were discarded, the cause diagnosed, and the guard added." I verified the guard (withholding coefficients from non-converged fits, GLM-IRLS with a Newton fallback) is sound, and that all eight shipped models and all nine threshold fits report `converged`. But the shipped, converged threshold path has band G = 0.83 at N=1 and **3.32 (p = 6×10⁻²⁷) at N=100** — numerically almost identical to the "erratic" 0.81→3.35 that the manuscript attributes to the cured pathology. The band-G instability is a real, converged feature of the data (the 11–100 stratum's G rate is 5.7%, consistent with G-rated buildings hosting IP/agent operations), not a convergence artefact — and Table 9 reports only bands A and F, so a reader cannot see it. This is selective reporting, and it interacts with Major 1: the G path is exactly where the contamination story frays.

**Required:** report band G (ideally all bands) in Table 9; correct the Section 5.1 narrative — the guard fixed silent non-convergence, it did not and could not fix the G path; discuss the G swing as part of the mechanism decomposition.

### MAJOR 5. "Monotone attenuation" is overstated in the text and is elevated to a diagnostic signature the paper's own data fail

Table 9 / Figure 4c: band A runs 0.485, 0.415, 0.506, 0.527, 0.844, 0.906, **0.751, 0.790**, 2.621 — non-monotone between N=25 and N=100, then a discontinuous jump when the >100 tail enters; band F *rises* from 1.879 (N=1) to 2.042 (N=5) before attenuating. Section 5.5's "the attenuation is monotone in N as contamination predicts" is literally false, and checklist item 4 ("monotone attenuation toward the naive estimate is the signature that distinguishes contamination from fragility") enshrines a criterion the paper's own path does not meet. The true pattern — attenuation toward one, then an abrupt inversion driven almost entirely by the 101–1,000 stratum (band A moves 0.79 → 2.62 on the entry of ~192,000 firms at >100-company addresses) — is more interesting and more consistent with the corrected mechanism (Major 1): the inversion requires the IP hubs, which live in the deep tail. **Required:** re-describe the path accurately; reformulate checklist item 4 (e.g., "attenuation of the filtered gradient as the threshold is relaxed, with instability concentrated where hub addresses enter").

### MAJOR 6. The title and framing hang the inversion on an address that never enters a single regression

71–75 Shelton Street (75,522 companies) has **zero** T1 matches; the maximum concentration present in any estimation sample is 9,055 (86–90 Paul St, which is band D — not A or B). The mega-agents that motivate the title, the abstract's first concrete number, and Figure 3 do not participate in the artefact the paper measures; the >1,000 stratum contributes 125 of 10,625 M4 events at a 0.25% rate and, if anything, *dilutes* the inversion. The title's implication — this address inverts your estimates — is rhetorically effective and substantively wrong. Shelton Street is a fine emblem of the register's address pathology and belongs in Section 4; it cannot carry the causal framing of the title and abstract. **Required:** retitle or add an explicit statement (Section 4.2 or 5.4) that the mega-hubs largely fail to match at T1 (their strings differ, they lack certificates under the identical string, etc. — the authors should establish why), and that the inversion is produced by mid-tail hubs, principally IP offices. As it stands, a careful reader who runs the data will conclude the title oversold, which is a bad look for a paper about verification.

---

## The central claim, adjudicated

**Is the sign reversal real?** Yes. It reproduces exactly from the shipped pipeline and from my independent refits; it is present in unadjusted rates; M1 and M4 differ only by the filter; no reported coefficient rests on a non-converged fit. The filter works, and the threshold evidence supports N ≤ 5 as non-knife-edge.

**Is it correctly distinguished from classical linkage error?** Partially. The contrast with the *exchangeable-error* benchmark (Neter et al. 1965; Scheuren–Winkler 1993; Lahiri–Larsen 2005) is correct: under exchangeable mismatch the naive estimator is attenuated toward zero and cannot change sign. But under *informative* linkage error — error correlated with the regressor and outcome, exactly the setting of refs [16], [23], [27] — the bias term is unrestricted and sign reversal is derivable in principle; Section 1.1 concedes this ("anticipates only in part"), and that concession is the right one, but Section 7.1's "differs fundamentally from classical linkage error" and the Abstract's flat contrast with "classical attenuating linkage error" overstate it. Say precisely: sign reversal is impossible under the exchangeable benchmark, available in principle under informative error, and undocumented as a measured phenomenon of hub-address concentration — that claim survives my checks. More importantly, the *dominant* channel here (Major 1) is not linkage error of either kind: the links are correct and current, and the regressor was moved by the outcome. That is a genuinely new failure mode, and the paper currently buries it under the wrong story.

**The concentration measure and the ≤5 threshold.** The size-biased asymmetry (81.36% of addresses vs 39.46% of companies) is correct, correctly computed (I reproduce both from `regoffice_concentration.parquet`), and the address-level vs firm-level framing in Section 4.2 is the best-written part of the paper. The ≤5 cut is adequately evidenced by Table 9 subject to Majors 4–5. One gap: the *filter* operates on string-level keys while the paper itself documents that hubs split across string variants (Shelton St 75,522 + 11,849; "85 Great Portland St" appears both bare and as "First Floor"). For the measurement this makes the reported concentration conservative, as claimed; for the *filter* it is anti-conservative — a hub split into variants each ≤5 passes. Report a robustness run with concentration computed at postcode+primary-number level.

**The estimand.** Sections 4.6 and 6 are honest and unusually good: the composition tables, the owner-occupier characterisation, and the register-deletes-its-dead demonstration (dissolution_date populated for 0 of 5,734,779; Gazette link rates 79.5% winding-up vs 31.5% CVL) all reproduce and the "association among survivors" framing is exactly right. The narrowness of the estimand does not undercut the methodological warning — the warning is about what the naive join does, and that is established. Two additions needed: the estimand statement should note that the regressor is measured at the snapshot date, i.e., *after* the outcome, for every firm (the address-migration channel makes this non-trivial precisely in the event group), and the missing-SIC selection of Major 3 belongs in the estimand discussion.

**Separation / convergence.** The fix is sound and correctly implemented (I audited `fit_logit` and `_pool_levels`); A+ pooling into A is defensible and pre-specified; all shipped fits converged. Two disclosures needed: (i) the zero-event pooling rule sends zero-event *band* levels to OTHER, whose dummy is dropped — i.e., they merge into the reference category (this happens to band G in M2); state it. (ii) Major 4's correction to the narrative.

**Is the advice actionable and correct?** The checklist is genuinely useful and mostly right. The care-of finding (structured field 0.45%, 1 of 75,522 at Shelton St; "C/O" in text 2.78%) reproduces exactly and the "agent status must be inferred, not read" conclusion is sound. The VOA fix (Section 7.3) is correctly identified and correctly contrasted with Crampton et al.'s licensed-occupier route. The checklist needs: cluster on premises/address (Major 2); screen for outcome-driven address migration / IP-signature addresses (Major 1); repair of item 4 (Major 5).

---

## MINOR POINTS

1. **Off-by-one:** "the median company matched to an EPC premises by exact address shares its registered address with 52 other companies" (§1; Abstract has "with 52 companies"). The measured median of companies-at-address is 52 *including* the firm; it shares with 51 others. Table 4's row label is correct; fix the prose.
2. RESULTS.md §2.2 carries stale multiplicity figures relative to the shipped JSON (mean 8.31 vs 10.25 companies per matched premises; max 30,610 vs 30,608; 1.57 vs 1.77 premises per matched company, max 72 vs 100). None are quoted in the manuscript, but the audit trail claims every number was computed by the shown command; regenerate RESULTS.md from the current run.
3. §5.1 reports the primary event rate as 0.888% (1 in 113) but M1's estimation-sample rate is 0.761%; with Major 3 on the table, give both explicitly and say why they differ.
4. Table 4 mixes denominators: "at address hosting >5" is 40.20% of the full register (5,734,779) here but 40.92% of keyed companies (5,633,517) in Table A2. Both are right; footnote the difference.
5. M2's band F CI [0.089, 4.738] on 112 events is quasi-separated in all but name; consider Firth logit [43] for the Gazette outcomes rather than reporting fragile Wald intervals.
6. The one-company-to-many-premises tie-break (keep the largest floor area) appears only in a code comment. It affects ~405 T1 companies, but floor area correlates with band; state the rule in §4.5 and note its insensitivity.
7. Figure 4c's y-axis truncates the no-filter band A point (2.62) at the top of the panel; the inversion should be visible, not clipped.
8. "postcode-and-number matching places firms on the wrong floor in 81.9% of testable pairs" (Abstract) — correct as computed (T2 conditional on both sides naming a floor), but "testable" carries a lot of weight; the all-tier figure is 80.5% and the share of pairs that are testable is 17%. One clause in §4.3 would inoculate it.
9. §7.1 "audited automated linkage errs at 15% to 37% with systematic but bounded consequences [16]" — "bounded" is not Bailey et al.'s word; their attenuation reaches 29% and they do not bound the general case. Drop "bounded".
10. The Gazette windows (CVL 2023-only) are honestly handled; consider moving the window-A/window-B definition from RESULTS.md into §3.3, since M2/M3 are otherwise hard to reconstruct from the manuscript alone.

---

## Summary for the editors

The paper documents a real, reproducible, and policy-relevant artefact, with exemplary computational transparency — every number I tested reproduces, which is rare. But the manuscript currently tells the wrong story about *why* the artefact occurs (the dominant channel is insolvency-driven address migration to practitioners' offices, a reverse-causality mechanism the paper never mentions, not shells at well-rated agent buildings); its headline precision claims rest on iid standard errors in exactly the clustered setting the paper is about; its estimation sample silently deletes 15% of events on an outcome-correlated missingness pattern; its threshold table omits the band whose behaviour contradicts the smooth-attenuation narrative; and its title is built on an address that never enters the analysis. All of this is fixable with the data and pipeline in hand — most of my diagnostics ran in minutes on the authors' own artefacts — and the corrected paper would be stronger and more novel than the current one. Major revision.

**Recommendation: Major revision.**
