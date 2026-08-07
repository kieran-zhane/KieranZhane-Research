# Response to reviewers: UK-8

Manuscript: "Backtesting a Supervisory Climate Stress Test: A Validation Protocol and a Pooling Artefact in Sectoral Credit Rankings" (formerly "... the Endogenous-Policy Blind Spot in Sectoral Credit Rankings", and before that "The First Backtest: What Britain's 2021-2024 Energy Crisis Reveals About Climate Stress-Test Credit Rankings").

Target journal: Journal of Banking Regulation. Revision: Rev 5, 2026-08-07.

This document maps every MAJOR and MINOR point from the three archived referee reports (`manuscript/red-team/`) to the change made, and then records the further, larger revision that an adversarial reverification of the paper forced after those reports were addressed. Two revision rounds are therefore documented. Round one (Rev 4) answered the referees. Round two (Rev 5) applied the findings of a registered attack battery, an independent adjudication (`attacks/V2-ADJUDICATION.md`) and a full specification-space envelope check (`attacks/ENVELOPE-CHECK.md`): the Rev 4 headline reading did not survive them, and the paper was reframed around what did. Every empirical value cited below is in `RESULTS.md` (Rev 5) and was produced by the pipeline (`code/03_analysis.py`, `code/03b_redteam.py`) or by the audited verification code in `code/v2/`; no value is asserted on a referee's authority (33 of 34 referee-asserted values were independently reproduced; the one disagreement is handled under Referee 2 below).

## The Rev 5 reframe, stated first

The Rev 4 manuscript read the pooled Late Action rank correlation (Spearman rho = -0.321, n = 7) as evidence that the CBES sectoral ranking carried no information about realised near-term insolvency. Four independent findings, each reproduced by an adjudicator from raw sources, overturned that reading, and the current manuscript leads with them.

1. The chart prints its seven sectors in three risk-channel classes, and within every printed class the projected ordering matches the realised ordering exactly at the headline specification (rho = +1.000 in all three classes, on official counts, on the broad definition and on rates per active company). An exact block permutation over all 24 within-class relabellings shows the observed configuration maximises the pooled statistic. The pooled negative is a between-class artefact of pooling the classes the publication prints separately (Section 6.2).
2. The same pooled negative appears in pre-shock placebo windows containing no energy shock (twelve values, median -0.368, official-only median -0.411), so it is not a property of the energy crisis (Section 6.4). The energy-intensity gradient, by contrast, is absent pre-shock (placebo median +0.131) and survives rate rebasing, so it is retained as the paper's episode-specific empirical result (Section 6.9).
3. The Late Action scenario schedules its transition stress from 2031, so the tested window lies wholly inside the scenario's delay decade; the calendar-matched arm is No Additional Action, which is positive under every reading the digitisation precision admits (counts +0.07 to +0.32; rates +0.43 to +0.61; no reading significant) but carries no quotable point value, because its ordering rests on bar-height gaps of one and two native pixels of the published raster (Sections 3.2, 4.3, 6.2).
4. Over the full derived space of 24,840 admissible specifications, built programmatically from the paper's own code, the pooled statistic ranges from -1.0000 to +0.9429 with both directions nominally significant; the earlier published range of -0.04 to -0.71 was a 23-cell one-dimension-at-a-time star and its true extremes lie outside it on both sides. The sign is unidentified and the paper now publishes the space, with the winning specification beside every extreme, rather than a bound (Section 7.1).

Consequential corrections in the same round: all seven-sector and six-sector p-values are now exact permutation values as the methods always claimed (headline p moves from 0.482 to 0.498, and five further Table 4 values shift at the third decimal; Section 5.3, Tables 4 and A3); one exact-null tail was corrected from 0.055 to 0.069 (boundary-attaining permutations belong in the tail; Section 6.3); the Chart 4.4 description was corrected to gross-of-counterfactual, measured relative to the year 0 impairment rate; the digitisation Monte Carlo is restated as the algebraic invariance it is (Section 4.3); the causal connective in the abstract was removed as untestable in this design; and the released dataset now carries the digitisation precision beside the values. The visual abstract and Figure 2 were redrawn with the three printed classes marked.

Nothing in the reframe weakens the parts of the paper the referees tested: every reconciliation, table and mechanism they probed reproduces exactly as in Rev 4, and the validation protocol remains the primary contribution, now with the printed-structure and precision requirements its own first application showed to be necessary.

---

## Referee 1 (climate finance / macroprudential)

### MAJOR

M1: Document the watchlist premise or lose the paper. Reframed as a hypothetical-use test. We do not claim to document that supervisors and banks consume CBES-style rankings as near-term watchlists; the introduction (Section 1) and methods (Section 5.3) state the conditional framing, and the final limitation in Section 8 states that if such rankings are not so used, the scope mismatch is the whole story. No unverified watchlist citation was fabricated.

M2(i): Language: stop dressing a null as a robust inversion. Done, and Rev 5 went further than the referee asked: the pooled statistic is no longer presented as a finding about the ranking at all. The abstract and Section 6.2 present it with its exact p (0.498), its within-class decomposition (+1.000 in all three printed classes), and its pre-shock placebo (median -0.368); Section 7.1 states the sign is unidentified over the specification space.

M2(ii): Leave-one-out, both directions. Added (Table A8, Section 6.8). Excluding oil and gas extraction/mining gives rho = -0.600 (favourable); excluding the degenerate coke and petroleum cell gives -0.257 (unfavourable); dropping either of the two largest-excess sectors halves it to -0.143. Both directions reported.

M2(iii): Add the powered flagged-versus-rest test. The flagged-versus-rest contrast and its inference are added as Table 7 and Section 6.7, and the numbers rebut the referee's expectation that it "should carry the paper". Computed with inference, it is not significant: the most favourable specification (Poisson DiD, 84 division clusters) gives flagged x post = -0.1063 (SE 0.0560, p = 0.058; 95% CI [-0.216, +0.003], containing zero), and every hardening (negative binomial p = 0.568; rate offset p = 0.444; division-specific trends p = 0.382) shrinks the estimate and takes p above 0.38. It is reported as a directionally consistent but statistically insignificant contrast.

M2(iv): Window-end sensitivity. Added (Table A7, Section 6.8): three starts by three ends, positive in 0 of 9 cells, range -0.214 to -0.577. Rev 5 adds the scope statement that this is a within-slice fact, not a bound: the full-space range is in Section 7.1.

M3: CVL-led composition; administration margin; condition the headline. Done. The administration margin (where secured bank creditors appear) is reported: rho = -0.314 (n = 6, exact p = 0.564). The compulsory margin (closest to creditor-initiated default) is uninformative, rho = -0.036 (exact p = 0.964). Both are in Table 4 and Section 6.2, and the credit-relevance qualification travels with the pooled statistic wherever it is quoted.

M4: Sector-specific pre-trends and denominator drift. This was the binding Rev 4 change (also Referee 2 MAJOR 1). Sector-specific linear and Poisson log-linear pre-trend baselines are computed (Table 5, Figure 4, Section 6.5): the pooled sign reverses to +0.143 (exact p = 0.783). Insolvency rates per active company are computed on a newly downloaded ONS denominator (Table 6, Section 6.6): rho = +0.036 (exact p = 0.964). The earlier claim that rankings are insulated from baseline choice was deleted as false at sector level. Rev 5 subsumes both threats into the derived specification space of Section 7.1, where baseline family and denominator are two of the twelve dimensions.

M5: Policy timing and resolve the tension. The manuscript states once that a realised outcome can only test the net-of-policy version of a ranking, and that whether the CBES ordering was correct gross of policy is unidentified here (Section 7.2). Rev 5 additionally withdraws any causal attribution of the incidence to the fiscal shield: the within-class orderings were right, the flagged-versus-rest contrast is insignificant, and the causal connective had no admissible test. The unresolved tension both referees flagged (food manufacturing is ETII-eligible yet has the largest excess; EBRS began October 2022, the ETII tier April 2023) is stated explicitly in Section 7.2.

M6: Accountable mechanism apportionment. Section 7.3 pairs each mechanism with the evidence for and against it, and Rev 5 adds the mechanism the adjudication found dispositive at the headline specification: the pooling of the three printed classes itself. We still decline to assign point weights across the remaining channels on seven sectors and one episode, and say so.

### MINOR

Minor 1: Digitisation. (a) The manuscript states (Section 4.3, Section 8) that a formal request to the Bank for the underlying values is the appropriate primary route and had not been made at the time of writing (recorded in `BLOCKERS.md`). (b) The independent re-digitisation values are in the replication package; agreement is 0.2 pp or better. (c) The earlier calibration defect (spurious gridline, -2.1% scale bias) caught and corrected before the reported values were fixed is acknowledged in Section 4.3. Rev 5 adds the chart's native resolution (4.99 pixels per percentage point) and derives per arm which orderings the precision can support at all.

Minor 2: Highlights vs abstract inconsistency and limits. Highlights are five bullets consistent with the abstract; the false range is removed everywhere, and Section 7.1 replaces it with the true extremes over the derived product space of specifications, each with its winning specification beside it.

Minor 3: Table 3 vs Table A1 reconciliation. Closed (`RESULTS.md` §7.4): the gap was sections O/T/U retained inside the CBES panel's rest-of-economy; `02_clean.py` routes them to an explicit excluded bucket and the two tables reconcile exactly (58,894 expected / 78,588 actual). Section 4.2 gives the all-section total (79,650).

Minor 4: Cite Ramadiah, Fricke and Caccioli (2022, JEDC). Added in Section 2.3 and distinguished; the priority claim is scoped against it. Verified in `references/verified.csv`.

Minor 5: Forestry and fishing clarifying clause. Section 6.2 states forestry and fishing at +33.3%, below the +34.8% benchmark.

Minor 6: p-value method at n = 7. Rev 4 asserted exact permutation p-values; the reverification found the pipeline had written asymptotic values, and Rev 5 computes the exact values by full enumeration (Section 5.3): the headline p is 0.498 (was printed 0.482), and Tables 4 and A3 carry the exact values throughout. The minimum attainable two-sided value, 2/5040, is stated once.

Minor 7: Terciles note. Table A4 note states the terciles are the top and bottom thirds by 2019 energy intensity, with the middle six sections dropped.

Minor 8: Figure 2 harmonisation. Figure 2's caption benchmark is +35% (matching the on-image label), and the caption carries the pooled rho with its exact p, the within-class result, and a cross-reference to Figure 4, where the sector-specific pre-trend counterfactuals reverse the pooled sign. Rev 5 redrew the figure itself with the three printed classes coloured and the within-class orderings stated on-image.

Minor 9: Section 7.4 addressee-specificity. Section 7.4 names the concrete outcome variables (insolvency rates by sector, arrears, impairment charges by industry) against which the NGFS short-term vintage should be scored, and adds the printed-structure and precision requirements Rev 5 established.

Minor 10: Figure 1 note. Section 6.1 notes that over 2016-2019 the rest-of-economy line was already climbing while the climate-vulnerable aggregate was roughly flat, the feature the sector-specific pre-trend baselines exploit.

Minor 11: Data availability. The availability section names the red-team code and processed datasets; the released CBES dataset now carries the digitisation precision statement beside the values.

---

## Referee 2 (applied econometrician)

### MAJOR

MAJOR 1: Sector-specific pre-trend counterfactuals flip the sign; the insulation claim is false. Adopted as the decisive Rev 4 change (Table 5, Figure 4, Section 6.5). Level baselines: rho in [-0.714, -0.179], negative in 4 of 4. Trend baselines: rho in [-0.371, +0.143], positive in 2 of 3. The mechanism is reported (extraction on a steep pre-2019 downtrend, 54 to 26 insolvencies a year, Poisson-trend expected 36.2 against realised 124; utilities trending up 47 to 70, trend-expected 468.4 against realised 270). The insulation sentence was deleted. Rev 5 embeds the baseline dimension in the derived space and adds the pre-shock placebo, which shows the pooled negative predates the shock entirely (median -0.368; Section 6.4).

MAJOR 2: Quantify the n = 7 evidence; correct the "robust across variants" framing. Done (Section 6.3, Table A6): exact null P(rho <= -0.321) = 0.249; joint permutation P(all six < 0) = 0.157, P(mean <= -0.373) = 0.153; power against an informative ranking (0.963 at true rho_s = 0.7, 0.876 at 0.5, 0.740 at 0.3). Rev 5 corrects one tail value (P(rho <= -0.643) = 0.069, not 0.055: boundary-attaining permutations belong in the tail) and removes the summary phrase the adjudication overturned.

MAJOR 3: Claim-accuracy failures. All three fixed, and Rev 5 strengthened each fix. (a) The universal negativity claim is gone in every scope: No Additional Action is positive at the digitised point values in three official variants, the Early Action point-identity with Late Action is not supported at the stated precision (four admissible orderings each; Table A3 reports both arms as intervals), and even the broad mapping grid contains 2 positive corners of 36 (Table A9). (b) The -0.643 attribution is corrected: Section 6.2 and Table 4 give the 2x2 (definition alone moves -0.321 to -0.536; window alone to -0.500; -0.643 is broad and post-CIGA together). (c) 78,588 is described as the 18-section analysed total, with the all-section E&W official total (79,650) in Section 4.2.

### MINOR

Minor 1: Tiny-cell fragility / report n = 6. The n = 6 leave-one-out value excluding coke and petroleum (-0.257) is in Table A8. Table 3 prints the coke and petroleum cell's expected count of 3.5 against 4 realised insolvencies beside its printed class, and Section 6.2 states the cell carries no weight.

Minor 2: Compulsory margin into the discussion. Done: the compulsory margin (rho = -0.036, exact p = 0.964) is discussed in Section 6.2, Section 7.3 (horizon and unit mismatch) and Section 8.

Minor 3: Fiscal-shield internal tension (food manufacturing). Done: Section 7.2 states the tension explicitly, and Rev 5 goes further by withdrawing any causal shielding claim; the fiscal reaction is presented as a structural feature of what realised outcomes can test, not as this episode's explanation.

Minor 4: Intensity gradient survives trend baselines. Noted (Sections 6.6 and 6.9): the gradient survives the rate rebasing (rho = -0.222 on rates against -0.189 on counts) and, per Rev 5, is absent in pre-shock placebo windows (median +0.131), unlike the seven-sector pooled statistic; the paper claims this robustness for the gradient specifically.

Minor 5: DiD wild cluster bootstrap. Not run. The DiD estimates are statistically insignificant under the clustered SEs already reported (p = 0.231 official, p = 0.123 broad), so a bootstrap would not change the conclusion; no bootstrap value is invented.

Minor 6: Section 4.3 exact-invariance argument. Adopted and completed in Rev 5: the minimum adjacent Late Action gap is 2.01 pp, so the Late Action ordering cannot flip with errors bounded by 1.0 pp; this is stated as the algebraic fact it is, the Monte Carlo that formerly dressed it as simulation evidence is retired, and the same arithmetic is applied to the other two arms, whose orderings the precision does not determine (Early Action gaps 0.77 and 0.93 pp; No Additional Action 0.23 and 0.31 pp, one and two native pixels).

Minor 7: Figure 2 caption inconsistency. Resolved: the caption carries the headline-window values only; Table 4 reports the broad definition variants (-0.536 full window, -0.643 post-CIGA) with their exact permutation p-values.

Minor 8: Provenance in order. No action required; acknowledged.

Referee 2's single reproduction disagreement (mapping-grid maximum: referee -0.036 vs pipeline -0.072) is handled by reporting the pipeline's computed value in Table A9 ([-0.429, -0.072]); the conclusion for that slice (0 of 36 positive under the official definition) is identical either way, and their broad-grid maximum (+0.036) reproduces exactly.

---

## Referee 3 (editor's-eye)

MAJOR 1: Chronology misstated. Fixed and used (abstract, Sections 1 and 3.2): the scenarios were fixed June 2021, the wholesale shock began August-September 2021, the CBES results were published 24 May 2022, and a strictly post-publication window is reported (rho = -0.500, exact p = 0.267; Tables 4 and A7). Rev 5 adds the scenario-calendar fact the chronology implies: the tested window lies wholly inside the Late Action delay decade, making No Additional Action the calendar-matched arm (Section 3.2).

MAJOR 2: Tighten the priority claim. Done. The priority claim is "the first backtest of a supervisory climate stress test's credit-loss projections against realised credit outcomes", scoped against Ramadiah et al. and against the NGFS's own price-path confrontation.

MAJOR 3: Document or make a data request to the Bank. Disclosed (Section 4.3 and Section 8): no request had been made at the time of writing; a request is the appropriate primary route; recorded in `BLOCKERS.md`.

MAJOR 4: Insolvency rate robustness. Done (Table 6, Section 6.6): rates per active company on the ONS UK Business Counts denominator. The seven-sector pooled correlation vanishes on rates (+0.036); the section-level gradient survives (-0.222).

MAJOR 5: Exposure-weighted variant. Done (Table A9, Section 6.8): weighting does not overturn the pooled sign (official headline -0.321 to -0.362; broad -0.536 to -0.705). Section 6.6 notes that other manufacturing, the large-exposure sector, undershot its high projected rank.

MAJOR 6: Literature near-neighbours. (a) Ramadiah, Fricke and Caccioli (2022) added and distinguished. (b) ONS (2022) on insolvencies and energy prices added, with the novelty claim scoped. (c) Deng, Leippold, Wagner and Wang added as the market-pricing counterpart. All verified in `references/verified.csv`.

MAJOR 7: Abstract honest floor. Superseded by the Rev 5 abstract, which is more conservative than the referee's request: it presents the pooled figure as an artefact with its decomposition and placebo, states that the sign is unidentified over the specification space, and quotes the compulsory margin as uninformative in Section 1.

MINOR points, in the report's order. The abstract was shortened from its Rev 3 length, the variant inventory moved to the text, and the five highlights are consistent with the abstract. The ordinal display is the visual abstract, redrawn in Rev 5 with the printed classes. The CIGA wording is corrected ("winding-up restrictions" distinguished from the Moratorium exclusion). The exact permutation method is stated and, per Rev 5, actually computed. The coke and petroleum leave-one-out value excluding that sector (-0.257) is in Table A8. The census and superpopulation point is stated in Section 5.3: the realised sectoral incidence is an exact historical fact over a census of E&W insolvencies, and p-values speak only to generalisation. The archive DOI remains a submission-time step. The visual abstract title was updated with the retitling. Consistency sweeps are done, with the withdrawn-claim list mechanically enforced against the whole workspace (`attacks/WITHDRAWN.txt`).

---

## Visual abstract

Regenerated from the processed outputs by `manuscript/visual-abstract.py` (values read or computed at run time, never hard-coded): the pooled rho (-0.32) is computed from `cbes_chart44_sectoral.csv` and `excess_by_cbes_sector.csv`; the slopegraph is coloured by the chart's three printed risk-channel classes, whose within-class orderings are exactly right at the headline specification; the subtitle states the pooled figure with its exact p, the within-class result, and the pre-shock placebo median. The © Bank of England attribution and OGL v3 lines are preserved.

## Integrity confirmation

Every empirical number in the revised manuscript traces to `RESULTS.md` (Rev 5). No withdrawn claim was reinstated: the withdrawn-claim list is at `attacks/WITHDRAWN.txt` and the entire workspace is swept against it mechanically before submission. Every envelope extreme quoted in the manuscript carries its winning specification beside it. Outstanding items requiring the user rather than the pipeline (a data request to the Bank; pinning watchlist-use citations; the archive DOI) are recorded in `BLOCKERS.md` and disclosed in the manuscript as such.
