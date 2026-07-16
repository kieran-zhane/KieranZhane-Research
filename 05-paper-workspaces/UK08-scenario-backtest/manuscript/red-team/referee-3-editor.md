# Referee 3 report — Journal of Financial Stability (editor's-eye review)

**Manuscript:** "The First Backtest: What Britain's 2021–2024 Energy Crisis Reveals About Climate Stress-Test Credit Rankings" (G3 working draft, 2026-07-15, ~8,800 words)
**Referee role:** JFS Referee 3, acting with an editor's eye — desk-screen survivability, citability, and priority-claim verification.
**Materials consulted:** MANUSCRIPT.md; RESULTS.md (Rev 2); audit/AUDIT.md; references/VERIFICATION-REPORT.md; Figures 1–3; visual_abstract.png. Independent web verification of the priority claim performed 2026-07-16 (six sweeps, detailed in Part A).
**Recommendation:** **Major revision.** **Desk-reject: NO.**

---

## Summary of the paper

The paper digitises the Bank of England's CBES Chart 4.4 sectoral projections (seven climate-vulnerable sectors, 30-year cumulative impairment-rate changes), constructs realised excess company insolvencies for England & Wales over 2021Q3–2024Q4 from record-level Insolvency Service data reconciled exactly to the published statistics, and asks whether the CBES disorderly-transition sector ranking was ordinally informative about the first realised energy-price stress. Answer: the ranking inverted (Spearman ρ from −0.32 to −0.64 across definitions and windows, −0.04 on the compulsory-liquidation margin, never positive, never significant at n = 7). The aggregate excess (+33.4% against a flat-2019 baseline; +12.7% under a pre-trend counterfactual) fell on low-energy-intensity services; targeted fiscal support (EBRS/EBDS) shielded precisely the sectors the scenarios flag. The paper offers the backtest, a four-mechanism decomposition of the inversion, an endogenous-policy argument, and an open validation protocol.

---

## Part A. The priority claim — independent verification

This is the make-or-break claim, and this programme has already caught one false priority claim in a sister paper, so I searched for counterexamples myself rather than relying on the author-side verification pass.

**Searches performed (2026-07-16):** (1) backtest/validation of climate stress tests against realised outcomes; (2) climate stress test × energy crisis × ex-post evaluation × insolvencies; (3) CBES × backtest/evaluation/energy crisis; (4) energy crisis 2022 as natural experiment/natural stress test for transition-risk predictions; (5) NGFS scenarios vs realised outcomes / retrospective assessment; (6) "first backtest"/"first ex-post" climate scenario credit outcomes; plus targeted checks of the Acharya et al. (2023) review, the 2025 "Climate risk stress testing: a critical survey and classification" hit, ECB OP 328 (second economy-wide exercise), the 2025 EU-wide stress test climate integration, and the market-pricing event-study literature around the Russian invasion.

**Verdict: the priority claim is SUSTAINED as of 2026-07-16 — for the claim as it should be worded, which is narrower than the claim as it is currently worded in two places.**

No prior study confronts a supervisory climate stress test's published *financial-risk projections* with realised *credit outcomes*. My sweeps independently reproduce the verification agent's negative result, and I found the same near-neighbours plus two more:

1. **NGFS (2022), "Not too late"** [cited, ref 33] — qualitative; but note carefully: that note *does* compare realised fossil-price developments against NGFS scenario price trajectories (secondary coverage of it states that by mid-2022 oil prices had already risen by the amount the orderly 1.5°C scenario required by 2040). That is a confrontation of scenario *projections* (input price paths) with *realised outcomes*. It does not touch credit or bank outputs, so it does not refute a claim about financial-outcome backtesting — but it strictly refutes the abstract's current sentence "**none of their projections has ever been confronted with realised outcomes**." Your own reference [33] is the counterexample to your own sentence as worded. Tighten to "credit-loss projections" / "financial-risk outputs" (MAJOR 2 below).
2. **Ramadiah, Fricke & Caccioli (2022), "Backtesting macroprudential stress tests," *JEDC* 137, 104333** — backtests fire-sale stress-test *models* on historical bank data; conventional, not climate, not a supervisory exercise's published output. Not a counterexample — but it is the closest methodological antecedent in existence, its title contains your title's key word, and it is **absent from the manuscript**. The author-side verification report flagged it as an optional addition; I make it mandatory (MAJOR 6). Omitting the nearest neighbour from a paper whose value rests on a priority claim looks evasive even when it is not.
3. **Market-pricing event studies of the 2022 shock** (Deng, Leippold, Wagner & Wang, "Stock Prices and the Russia-Ukraine War," SSRN 4121382; the related CEPR/VoxEU columns; Bolton–Kacperczyk-descended carbon-beta work). These confront transition-risk *measures* with realised *equity returns* around exactly your shock. Different object (market prices, not credit; academic measures, not supervisory outputs) — not counterexamples, but a hostile referee will raise them, and §2.2/§2.4 should place them in one sentence.
4. **ONS (2022), "Rising business insolvencies amid high energy prices," 7 October 2022 (Kumar & Carrera)** — an official ONS analysis connecting UK business insolvencies to energy prices, published inside your window. This does not touch the backtest claim, but it bears directly on §2.4's secondary novelty claim that the insolvency wave's "sectoral anatomy has, to our knowledge, not been systematically documented." That sentence is hedged, and the ONS piece is an early, short statistical article rather than a full anatomy — but after the sister-paper incident, this pattern (novelty claim + uncited official product in the same space) is precisely what must not reach a referee. Cite it and characterise the difference (MAJOR 6).

**Bottom line on "first":** the claim survives — no one has done this — but only the *qualified* version is defensible: *first backtest of a supervisory climate stress test's published outputs against realised credit outcomes*. The unqualified title "The First Backtest" and the abstract's "none of their projections has ever been confronted with realised outcomes" both overreach the defensible claim and must be tightened. A priority claim you cannot defend to the letter is a priority claim you will lose in review.

---

## Part B. Desk-screen verdict

**Would I send this out? Yes.** Three reasons, stated bluntly because the margin is thinner than the authors may think:

1. **The question is genuinely novel and squarely JFS.** Stress-test validation is core JFS territory (Borio, Drehmann & Tsatsaronis 2014 — your ref [6] — is a JFS paper). Extending the validation tradition to climate exercises, where the review literature explicitly contains nothing, is a real gap, independently verified.
2. **The data integrity is far above the desk-screen bar.** Exact to-the-last-digit reconciliation of record-level data against the published official statistics, an independent byte-level reproduction audit, a documented and independently re-digitised chart extraction, and a fully open pipeline. Most submissions in this space arrive with none of that.
3. **The paper is honest.** n = 7, the insignificance, the baseline sensitivity (+12.7% to +44.8%), the CVL-led composition, and the definition-dependence are all stated in the abstract and highlights, not buried. That honesty is what converts a fragile statistic into a credible institutional finding.

**What would have made me desk-reject:** if the seven-sector rank correlation were the paper's whole contribution. A ρ on seven digitised points, p = 0.48, is not a JFS paper; it is a blog post. The paper survives my screen because the correlation is (or should be — see Part D) the *demonstration* inside a larger contribution: the validation protocol, the machine-readable CBES dataset, the exact-reconciliation insolvency anatomy, and the endogenous-policy result. The current title and abstract sell the correlation first. Fix the framing before an editor with less patience reads it, because desk rejection is decided on the title, abstract, and Figure 2 — and Figure 2 is currently a seven-point scatter plot with an insignificant ρ printed on it (see MINOR 3).

Institutional risk does not move my desk-screen needle (Part E), but the chronology error (MAJOR 1) would if it survived to submission: the paper's central premise is currently misdated in three places.

---

## Part C. Is a null publishable in JFS?

The finding is not a null; it is a *directional inversion that cannot reach significance by construction*. Those are different objects and the paper should exploit the difference more than it does:

- **The data are a census, not a sample.** The seven sectors are the *entire published output* of the CBES; the insolvency panel is the *complete population* of E&W company insolvencies. "The CBES Late Action ranking was inverted against realised excess insolvencies over 2021Q3–2024Q4" is not an estimate with sampling error — it is an exact historical fact about the exercise's first encounter with a realised stress. The p-values answer a different (superpopulation/generalisation) question. §5.3 gestures at this but never states it plainly. State it: the descriptive claim is exact; only the *generalisation* to future episodes is uncertain. This is the correct epistemic frame for a validation-infrastructure paper, and it is what makes an "insignificant" result publishable.
- **JFS precedent supports it.** The journal has published stress-test critique and validation work whose value is institutional rather than asymptotic. The bar the paper must clear is "does this change how supervisors should treat scenario outputs," not "is ρ significant" — and the endogenous-policy result (§7.2) clears it.
- **But**: as a *standalone result paper*, seven points would be a note, not an article. The contribution that makes it an article is the protocol + dataset + anatomy + policy-endogeneity argument. Which is Part D.

---

## Part D. The reframing question: result or protocol?

**The paper's durable contribution is the validation protocol and the endogenous-policy blind spot, not the ρ.** The correlation will be revised by the next episode; the protocol (open pipeline, count-definition duality, baseline grid, digitisation audit, explicit confounder decomposition) and the structural argument (governments shield exactly the sectors scenarios flag, so gross-of-policy rankings systematically misorder net-of-policy outcomes) are what future exercises and the NGFS revision will cite. §7.2–7.3 are the best pages in the manuscript. The four-mechanism decomposition in §7.1 is genuinely good.

The manuscript is therefore currently mis-led, though not badly: the abstract spends its first two-thirds on the backtest numbers and reaches the protocol in its final clause ("and contribute a reusable, fully open validation protocol"). Invert the emphasis:

- **Title:** "The First Backtest" alone is ambiguous (first backtest of what?) and indefensibly broad. Required: qualify the priority object in the title itself, e.g. *"The First Backtest of a Supervisory Climate Stress Test: Sectoral Credit Rankings and Britain's 2021–2024 Energy Crisis."* This simultaneously fixes findability: nobody searching for "supervisory climate stress test" finds the current title, and citability lives on search.
- **Abstract:** lead the final third with the protocol and the policy-endogeneity result as co-headline findings, not afterthoughts. Also see MAJOR 7 (selective range) and MINOR 1 (length).
- **Do not over-rotate.** The backtest *result* is the news hook and the visual abstract is built on it; keep it first in the narrative, but the abstract's and conclusion's "what does the reader take away" sentences must be about the protocol and the policy blind spot. The current conclusion (§9) actually gets this balance right — the abstract does not.

---

## Part E. Institutional risk (Bank of England)

**The disclosure is adequate — better than adequate.** §4.3 documents the digitisation method, the ±0.5 pp precision, the independent re-digitisation agreeing to ≤0.2 pp, the rank-invariance argument (minimum adjacent gap 2.0 pp, 4× the precision bound), the re-plot-not-reproduce decision, and the exact attribution line; the Data-availability and Acknowledgements sections repeat the © Bank of England attribution and confirm the PDF is not redistributed. The audit trail (AUDIT.md §2) shows the calibration bug was found and fixed before the manuscript. As an editor I have no copyright concern: facts/values extracted from a published chart, re-plotted with attribution, are standard practice, and the manuscript's tone toward the Bank is scrupulously non-triumphalist (it states five separate times that CBES was not an insolvency forecast).

**What I do require:** the paper nowhere states whether the authors **asked the Bank for the underlying Chart 4.4 values** before digitising. That is the first question any referee, and certainly any Bank-affiliated reader, will ask: "did you try the front door?" Either (a) request the data from the Bank now and report the outcome (a positive response eliminates the digitisation apparatus entirely; a refusal strengthens §7.3's publish-backtestable-outputs argument and is itself a finding), or (b) if a request was made, say so in §4.3 in one sentence. See MAJOR 3.

Residual editor-level worry: none beyond that. The digitised-data risk is fully mitigated by the rank-based design; the one place magnitude is used (none — I checked: every downstream use is ordinal) is a non-issue.

---

## MAJOR points

**MAJOR 1 — The chronology of the paper's central premise is misstated in three places, and the correct chronology is more interesting.**
- Abstract: "…published projected changes in cumulative 30-year credit-impairment rates…; **months later**, the 2021–2024 energy crisis delivered a realised shock…" — false. The CBES *results* were published 24 May 2022; the crisis began August–September 2021, i.e. roughly **eight months before** the projections were published. The shock came months *after* the scenario design (June 2021), months *before* the results.
- §1: "and it arrived within months of the projections' publication" — same error.
- §3.2: "**Within months of the CBES results**, the scenario's core mechanism … materialised" directly contradicts the next sentence of the same paragraph ("prices spiked from August–September 2021").
Required fix: state the true timeline — scenarios fixed June 2021 (pre-shock); shock onset August–September 2021; projections published May 2022 (mid-shock); outcome window 2021Q3–2024Q4. Then *use* it: (i) participants could partially observe the shock while producing their projections and the ranking still inverted — that strengthens the paper; (ii) the post-CIGA robustness window (2022Q2–) almost coincides with the post-publication window; add a strictly post-publication variant (2022Q3–2024Q4) and label it the out-of-sample test. As it stands, a referee who catches "months later" will (unfairly but fatally) infer the authors don't understand their own natural experiment.

**MAJOR 2 — Tighten the priority claim to the version you can defend (title + abstract sentence 1).** As detailed in Part A: (a) abstract sentence 1, "none of their projections has ever been confronted with realised outcomes," is refuted by your own ref [33], which confronts NGFS scenario *price paths* with realised prices — reword to "none of their credit-loss projections" or "financial-risk outputs"; (b) the title must carry the qualifier "of a supervisory climate stress test" (see Part D); (c) the same tightening applies to §1 ¶2 ("no supervisory climate stress test has ever been **validated** against realised outcomes" is fine as worded — keep that formulation everywhere).

**MAJOR 3 — Document (or make) a data request to the Bank of England.** §4.3 asserts "No machine-readable annex of the CBES sectoral results exists" but is silent on whether the authors requested the values from the Bank. Ask, and report the outcome in one sentence in §4.3. Any answer improves the paper (Part E). Publishing a criticism of the Bank built on digitised values without having asked the Bank for the numbers is the single largest avoidable institutional-risk exposure in the manuscript.

**MAJOR 4 — The outcome measure conflates firm-population growth with distress; add an insolvency-*rate* robustness.** Excess insolvency *counts* relative to a sector's own 2019 baseline (Eq. 1) rise mechanically if the sector's population of active companies grew 2019→2024 — a serious concern exactly where the excess is largest (Education +83.9%, Other services, ICT: sectors with post-2019 incorporation booms). The Insolvency Service/ONS publish the ingredients for rates per active company (business demography by SIC section; the Insolvency Service itself publishes liquidation rates per 10,000 active companies). Recompute the section-level gradient (§6.3) and, as far as the seven-sector mapping allows, the backtest (§6.2) on rates. If the inversion survives on rates, the paper is much harder to attack; if it does not, that is a finding you need before a referee finds it. At minimum, Section 8's "sector-specific pre-trends are not modelled" limitation must be extended to name denominator growth explicitly.

**MAJOR 5 — Report an exposure-weighted variant of the backtest, or explicitly defuse the weighting objection.** The equal-weighted rank correlation treats forestry & fishing (0.04% of participating banks' lending) the same as other manufacturing (6.90%). Supervisory consumption of the ranking is exposure-weighted by construction. Note that the inversion is *driven by* small-exposure sectors (food 1.25%, agriculture 1.12%) inverting against large-exposure ones — a referee will ask whether the "inversion" matters for bank-book risk at all. Two acceptable responses: (i) an exposure-share-weighted rank statistic (weighted Kendall/Spearman) reported alongside Table 4; (ii) a paragraph in §7.1 (it belongs with mechanism 2, horizon/unit mismatch) stating plainly that on an exposure-weighted basis the realised outcome is dominated by other manufacturing under-shooting its rank — which still supports inversion — and that the paper's claim concerns the published ranking as consumed, not loan-book loss allocation. Do at least (ii); (i) is cheap and I would do both.

**MAJOR 6 — Literature: add the three near-neighbours the priority claim must be defended against.** (a) Ramadiah, Fricke & Caccioli (2022, JEDC 137, 104333) in §2.3 — mandatory; it is the nearest antecedent to "backtesting stress tests" as a research programme and its absence is conspicuous. (b) ONS (2022), "Rising business insolvencies amid high energy prices" (7 Oct 2022) in §2.4 — cite it and soften "whose sectoral anatomy has, to our knowledge, not been systematically documented" to acknowledge the official descriptive analysis while stating what it lacks (no scenario confrontation, five quarters of a fourteen-quarter window, no count-definition/baseline sensitivity). (c) One sentence in §2.2 or §2.4 placing the market-pricing event studies of the same shock (Deng, Leippold, Wagner & Wang) as the equity-price counterpart to your credit-outcome exercise.

**MAJOR 7 — The abstract's reported range shades favourable; give the honest floor.** Abstract: "Spearman ρ = −0.32 … (−0.50 …; −0.64 …), and never positive across all computed variants." "Never positive" is true, but the abstract's quoted variants imply a floor of −0.32 while the compulsory-liquidation-only variant — the margin closest to creditor-initiated default, i.e. the margin closest to what CBES actually projects — is **−0.04, effectively zero** (Table 4). §1 and §6.4 report this honestly ("the compulsory margin … is merely uninformative"); the abstract must too. One clause suffices: "…never positive (though the creditor-initiated compulsory-liquidation margin is uninformative, ρ ≈ 0)." The paper's credibility strategy is total transparency; the abstract is the one place it currently slips, and it is the place everyone reads.

---

## MINOR points

**MINOR 1 — Abstract length and format.** ~330 words against Elsevier/JFS norms (~100–150). It is also number-saturated (fourteen quantities). Halve it; move the variant grid to the text.

**MINOR 2 — Highlights non-compliant.** Six bullets (Elsevier maximum five); at least one exceeds the 85-character limit (the Spearman bullet clearly; the first bullet is borderline at ~85). Cut to five, ≤85 characters each.

**MINOR 3 — Figure 2 is the paper's weakest visual and it is carrying the headline.** A seven-point scatter with an insignificant ρ in bold invites the one-line dismissal. The slopegraph in the visual abstract is the correct form for an ordinal claim — promote a slopegraph (predicted rank vs realised rank) to Figure 2, and move the scatter to the appendix. Also, the "rest of economy: +35%" dashed-line label sits awkwardly mid-panel and the y-axis label wraps clumsily ("(official definition), 2021Q3–2024Q4 vs 2019 baseline (%)").

**MINOR 4 — "insolvency-moratorium quarters" (abstract) conflates two instruments.** The CIGA restrictions on statutory demands/winding-up petitions are not the Part A1 "Moratorium" procedure (which is a count-definition exclusion elsewhere in the same paper). Say "the quarters affected by CIGA winding-up restrictions."

**MINOR 5 — State the p-value method for n = 7.** Presumably exact permutation (the quoted minimum 0.0004 ≈ 2/7! confirms it); say so in §5.3, and report Kendall's τ alongside Spearman in Table A3 (ties, robustness — one line of code).

**MINOR 6 — Coke & petroleum (C19) is noise; show ρ without it.** With 4 realised insolvencies against 3.5 expected, its rank is meaningless (the paper concedes "tiny cells … carries no weight"). Add an n = 6 ex-C19 variant to Table A3 so the concession is backed by a number.

**MINOR 7 — Make the census/superpopulation point explicit in §5.3** (see Part C): the descriptive inversion is exact; the p-values speak only to generalisation across episodes. Two sentences.

**MINOR 8 — Data availability must name the archive.** "…are in the repository manifest" — at submission this must be a persistent, citable location (Zenodo DOI or equivalent), not a relative path. JFS increasingly expects it and the paper's whole ethos demands it.

**MINOR 9 — Visual abstract.** Good — the slopegraph is the right form, the honesty subtitle ("negative in every computed variant, never significant") is exactly right, attribution and OGL lines present. Two nits: the title repeats the unqualified "The first backtest" (update in tandem with MAJOR 2); JFS does not require visual abstracts, so ensure the caption in the manuscript survives without it.

**MINOR 10 — Small consistency sweeps.** (a) §1 gives the full variant range "−0.04 to −0.64"; §6.2's parallel sentence says "from −0.04 to −0.64 and is never positive" — good — but Table 4's headline block omits the NAA rows that §6.2 discusses; the pointer to Table A3 suffices, just make sure the "never positive" claim is always explicitly scoped to Late Action variants (NAA official is +0.21). (b) "the minimum attainable two-sided p at ρ = 1 is ≈ 0.0004" appears twice (§1, §5.3); once is enough. (c) Fig. 1 y-axis "official definition" appears three times across caption and axis; trim.

---

## Citability, fit, and the editor's overall read

- **Fit:** JFS is the right first target. Stress-test validation is a JFS lineage ([6] is a JFS paper); the policy-endogeneity argument speaks to the journal's supervisory readership. Energy Economics (the stated fallback) would take it but would bury the financial-stability contribution; Climate Policy would take the §7.3 material only. I would not advise a central-bank WP series first — the paper's independence *is* part of its value (no supervisor will publish the first backtest of a supervisor).
- **Citability:** high, if retitled for findability. The citing communities are (i) the scenario-design/critique literature (will cite the inversion), (ii) the NGFS short-term-scenario workstream (will cite the protocol and §7.3), (iii) the fiscal-shield/COVID-support literature (will cite the EBRS/EBDS result as the energy-crisis analogue of Gourinchas et al.). The endogenous-policy sentence — scenarios omit the reaction function that reliably shields flagged sectors — is the single most quotable idea in the paper and should appear, in exactly one crisp sentence, in the abstract.
- **Structure:** sound. §7 is the paper's core and reads well; §2 is efficient; §4.2–4.3's transparency is a model. Length appropriate for JFS after abstract cuts.
- **The audit trail** (independent reproduction, exact reconciliation, corrected digitisation with disclosed root cause) is the strongest I have seen in this space and the manuscript rightly summarises it in §4.2–4.3 without self-congratulation.

## Recommendation

**Major revision.** **Desk-reject: NO** — I would send this out, and I expect it to survive review once MAJORs 1–7 are addressed. None of the seven requires new identification strategy or threatens the finding's direction; they require chronological accuracy (1), a defensible priority claim (2, 6), one institutional courtesy with upside (3), two robustness hardenings a referee will otherwise extract painfully (4, 5), and abstract honesty/compliance (7, plus MINORs 1–2). The priority claim itself — the paper's highest-stakes assertion — is, on my independent verification, correct in its qualified form and currently overclaimed in its unqualified form in exactly two places (title, abstract sentence 1). Fix those two places and the claim is safe.

**Counts: 7 MAJOR, 10 MINOR.**

*Sources consulted in the independent priority-claim verification (Part A):* NGFS "Not too late" press page and secondary coverage (greencentralbanking.com, 14 Sep 2022); Ramadiah–Fricke–Caccioli, JEDC 137 (2022) 104333; Deng–Leippold–Wagner–Wang, SSRN 4121382 and associated CEPR/VoxEU columns; ONS release "Rising business insolvencies amid high energy prices" (7 Oct 2022, Kumar & Carrera); Acharya et al., Annual Review of Financial Economics 15 (2023); ECB 2022 SSM climate stress test report; ECB OP 281 and OP 328; BIS FSI Insights 34; ECB Macroprudential Bulletin (2025) on climate in the EU-wide stress test; Bank of England CBES pages; plus the null results of six targeted web sweeps for any prior backtest of a supervisory climate exercise against realised outcomes.
