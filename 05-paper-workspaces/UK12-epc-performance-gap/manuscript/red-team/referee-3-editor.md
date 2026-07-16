# Referee 3 report — Energy Economics (editor's-eye review)

**Manuscript:** "Does the Label Lie? Modelled Energy Ratings, Metered Reality, and the Measurement Base of Green Credit" (G3 working draft, ~8,986 words body)
**Referee role:** Referee 3, acting with an editor's eye on desk-screening, framing, novelty, and citability
**Materials consulted:** MANUSCRIPT.md; RESULTS.md (Rev 2); audit/AUDIT.md; references/VERIFICATION-REPORT.md; figures/Figure_1–3.png; manuscript/visual_abstract.png; independent literature check (July 2026)
**Date:** 16 July 2026

---

## Summary verdict

**Recommendation: Major revision. Desk-reject: NO** — I would send this out for review at *Energy Economics*, but only after the cover-letter-level problems below are fixed; as currently titled and positioned I estimate a 30–40% probability a handling editor bounces it as "building-science measurement exercise, wrong journal" before a referee ever sees the distress regressions, which are the paper's actual economics.

The computational work is unusually solid — the independent audit reproduced everything byte-identically, the level-band treatment is more honest than most published work in this literature, and the reference apparatus has been independently verified (and, on my reading, the required fixes from the verification report are now applied in the text). The problems are positioning problems and two genuine analytical gaps, not integrity problems. But at this journal, positioning problems are what kill papers at the desk.

---

## 1. Desk-rejection risk: what triggers it, concretely

Three things put this manuscript at desk risk at *Energy Economics*, in descending order of danger:

**(a) The title reads like Building Research & Information.** "Does the Label Lie?" announces a certificate-accuracy paper. The handling editor sees fifty EPC-accuracy submissions a year and redirects them to *Energy and Buildings*. The economics — the informativeness of a pricing basis for credit products, and a label-versus-meter horse race on distress outcomes — is invisible until Section 5.4. An editor triages on title + abstract + highlights; two of those three currently lead with measurement, not with markets.

**(b) The "first to combine" claim is falsifiable in one Google search.** The Conclusion opens: "Joining two open national datasets that had never been combined". This is wrong as stated. DESNZ's **National Energy Efficiency Data-Framework (NEED)** has linked meter-level gas and electricity consumption to domestic properties — including EPC ratings — for the whole GB stock for over a decade, publishes median consumption by EPC band annually, and releases an anonymised record-level public sample. Few et al. [11] (cited!) join EPC-modelled and metered energy at certificate level for a national GB panel. A referee or editor who knows NEED reads "never been combined" and stops trusting the paper. See MAJOR 1.

**(c) Ecological cross-section with three regressors.** Tables 3–4 are cross-sectional WLS on 295 local authorities with HC1 errors and no spatial structure. At *Energy Economics*, an associational cross-section of aggregates can survive **if** it is framed as a measurement/information paper (which it is) and **if** the obvious spatial and compositional confounds are dispatched (which they currently are not — see MAJOR 2). Without that, referees will write "correlations between aggregates, no identification, reject" — even though the paper explicitly claims no identification.

None of these three is fatal, and all three are fixable without touching a computed number. That is why my answer on desk rejection is no — conditional on the fixes.

---

## 2. Contribution framing: does the abstract earn its economics?

The first sentence is good — genuinely good: "Green mortgage products and minimum-efficiency mandates increasingly price and regulate housing on the Energy Performance Certificate (EPC), a modelled rating rather than a measurement. We test that measurement base…" That is an economic question (the measurement base of a pricing and regulatory instrument), not "we describe a discrepancy". The paper clears the *Energy Economics* framing bar in its opening two sentences.

It then partially squanders that opening. The remainder of the abstract is a results inventory in building-science units: three ratios (0.652, 0.519, 0.698), a decile gradient, and only in the final sentence a return to the economic stakes. Two specific failures:

- **The economic stakes are never quantified anywhere in the paper.** How large is the UK green-mortgage market the paper says is priced on this measure? Not one number. Cocco, Mendes & Naaraayanan (LBS/CEPR working paper, March 2026, "Green Mortgages") report green products at 10–15% of UK mortgage offerings and — directly relevant — find **no evidence that green-mortgage financial benefits reflect lower credit risk**. That paper is a gift to your framing and you don't cite it. One sentence with a market-size number in the abstract converts "measurement exercise" into "mispriced market segment".
- **Three level numbers in the first 150 words is two too many.** Lead with the band once ("roughly 0.52–0.70, centred on 0.65") and move the components to Section 5.2. As written, the abstract asks a triaging editor to referee the denominator debate before telling them why they care.

Required abstract shape (first 200 words): economic instrument and its scale → the untested assumption → r = 0.019 → the distress horse race result → one band sentence on the level → policy consequence. The pieces all exist; they are in the wrong order and drowning in ratios.

---

## 3. Is the prebound/performance gap news? (the novelty verdict — blunt)

I checked the literature independently. Verdict: **the existence, direction, and social gradient of the gap are not news, and the paper should stop implying they are. The orthogonality result and the distress horse race are news.** Specifically:

**Not novel:**
- EPCs over-predict consumption, worst for the worst bands: Sunikka-Blank & Galvin [7] (2012, Germany), Majcen et al. [10] (NL), Cozza et al. [19] (CH), Coyne & Denny [20] (IE), and decisively for the UK, Few et al. [11] (2023) — *certificate-level, metered, national GB sample*. The paper's own Section 2.1 concedes all of this.
- The income/deprivation gradient of the prebound effect: Sunikka-Blank & Galvin and Galvin & Sunikka-Blank [8] established it; the paper's Figure 2 is a (valuable) national-census confirmation at area level, not a discovery. The manuscript mostly words this correctly ("this is the prebound pattern … reproduced across 33,755 neighbourhoods") — keep that discipline everywhere.
- The *idea* that the prebound effect undermines green finance sized on modelled savings has been stated qualitatively in the green-loans literature ("you cannot save energy that you are not actually consuming"). The conceptual joining is anticipated; the *empirical* joining is not.
- Government data infrastructure already joins certificates to meters: **NEED** (see MAJOR 1). "Never been combined" is not merely overclaiming — it is factually false.
- Realized (metered) energy use predicting mortgage default has an antecedent: Mathew/Wallace and colleagues (LBL/Berkeley, commercial and multifamily mortgages, US) find building-level source EUI and energy-price exposure associated with default. Section 2.3's "Every paper in this strand measures efficiency by a certificate or label. None tests whether the label tracks the realized energy costs" is true only for the *residential label* strand; qualify it and cite the commercial-mortgage energy-factors work.

**Genuinely novel (and the paper should bet everything on these):**
1. **The cross-area orthogonality result, r = 0.019.** Nobody has reported that the certificate book carries essentially *zero cross-area signal* for realized energy purchase across the full geography of a country. Few et al. show over-prediction at certificate level; over-prediction is compatible with high rank correlation (a biased but informative measure). Near-zero correlation is a different and much sharper indictment of the label *as an underwriting and targeting variable at the level where portfolios and mandates aggregate*. This is the citable atom of the paper.
2. **The label-versus-meter horse race on court distress outcomes.** No prior paper — Guin & Korhonen [5,15], Billio et al. [14], Kaza et al. [12] — puts the modelled and metered measures into competition on distress outcomes. The finding that the meter dominates for mortgage possessions and the label enters *negative* conditional on deprivation and tenure is new and is the paper's *Energy Economics* content.
3. **Full-census, open-data, one-command reproducibility.** A real contribution, correctly emphasised, and rare in this literature. But it is a *method/credibility* contribution, not a headline.

The Introduction's contribution paragraph (Section 1, "The paper contributes to three literatures") already approximates this ordering. The Conclusion, title, and visual abstract do not. Alignment is the fix, not new analysis.

---

## 4. The title

"Does the Label Lie?" — catchy, and I understand the temptation. Three problems:

1. **It over-promises.** The paper's own closing sentence answers: "the label does not exactly lie, but it is close to uninformative about realized energy use." A question title whose in-text answer is "no, but…" invites the Betteridge's-law snark in referee reports and on social media, and worse, invites the *wrong* citations (EPC-bashing grey literature) instead of the right ones (credit-risk and policy-design papers).
2. **It signals the wrong journal.** See §1(a).
3. **It buries the finding.** The one thing you want a scanning reader to retain — modelled and metered are essentially uncorrelated across areas — is absent.

Required: retitle around the information result and the economic object. Workable candidates:
- "Nearly orthogonal: EPC-modelled energy ratings, metered consumption, and the measurement base of green credit"
- "The label and the meter: what energy performance certificates (don't) reveal about realized energy use and credit distress"
- Keeping a softened echo: "The label does not lie — it is uninformative: EPCs, metered energy, and green credit at national scale"

I will not insist on a specific title, but I will insist the interrogative goes.

---

## 5. The levels band (0.652 / 0.519 / 0.698): hedging or rigour?

Editorially, this **works** — with two repairs. The pattern-versus-level split is the right analytical call, it is audit-backed (AUDIT.md §2.4 shows even the maximum-parity stack cannot reach 1.0), and Section 4.3/5.2 execute it transparently. This is better claim discipline than most of the published prebound literature, which reports single-point gaps from far shakier constructions. It does not read as hedging *in the body*.

Two repairs required:

**(a) The "100% of local authorities" headline is not robust to the paper's own preferred denominator correction — and the invariance language papers over this.** Section 5.2 states the pattern claims are invariant to "the share of areas below any correspondingly rescaled line". That formulation is circular for the economically meaningful claim ("every LA consumes less than its certificate book models"). Check the arithmetic: the Census-household rebasing raises the national ratio by a factor of 0.698/0.652 ≈ 1.071. Brent's headline ratio is 0.955; 0.955 × 1.071 ≈ 1.02 — **Brent likely crosses parity under the Census-household basis**, and the "100%" becomes ~99.7%. TS054 gives per-LA household counts, so this is directly computable: recompute the per-LA ratios on the Census-household denominator and report the actual below-parity share under that basis. If it is 317/318, say "all but one" — that is still a spectacular fact, and it is bulletproof, where "100%" plus a rescaling footnote is a referee's target.

**(b) The abstract should carry one band, not three point estimates** (see §2). In the body, the band paragraph (Section 4.3) is exactly right; leave it.

---

## 6. Citability: what gets this cited, and is it foregrounded enough?

**The hook is r = 0.019, and it is 80% foregrounded.** It leads the abstract's findings ("First, …essentially uncorrelated"), leads the Highlights, and organises Section 6.1 ("The result that organises the policy discussion… is the information result"). Good. It is missing from: the title (fix per §4), the standalone Figure 1 annotation box (the figure states n and the median ratio but not r — add "cross-LA correlation r = 0.019" to the box; the visual abstract has it, the journal figure does not), and the Conclusion's opening sentence.

What will get this cited:
- **r = 0.019** by everyone writing on EPC reform, green supporting factors, and mandate design — *if* it is in the title/abstract where scanners find it.
- **The distress horse race** by the credit-risk-and-efficiency literature (Guin et al., Billio et al. successors) — this is what makes the paper citable in *finance* venues, not just energy ones.
- **The open-data pipeline** by replicators and by the property-level companion paper.

What will get it ignored: the levels. 0.652 is not citable — it is construction-specific and the paper says so. Do not let any summary artifact (highlights, visual abstract title) lead with it.

One analytical footnote referees may raise on the hook itself: cross-LA variance in modelled kWh/dwelling is visibly compressed (Figure 1 x-range effectively 15,000–25,000). Range restriction attenuates r. Report the coefficients of variation of both axes alongside r, and/or note the Spearman (0.102) and intensity-basis values as you do — one added sentence pre-empts the "your r is small because your x doesn't vary" objection.

---

## 7. Policy punch: lands or pulls?

**Mostly lands.** Section 6 is the strongest discussion section I have seen in this literature-space in some time: the green-supporting-factor warning (6.1), the "benchmark reformed metrics against metered outturns" target (6.2), the metered-performance compliance route for the 2030 mandate (6.3), and the LILEE circularity caution (6.4) are all concrete, actionable, and correctly hedged to the ecological design.

Two places the punch is pulled:

- **6.1 stops one sentence short.** After relocating the burden of proof to selection effects, the natural closing blow is: *a green supporting factor calibrated on labels would grant capital relief on collateral whose realized energy-cost advantage is unmeasured at portfolio level* — and now you can add: consistent with Cocco et al. (2026), who find green-mortgage pricing benefits unrelated to credit risk. Say it.
- **The negative label coefficient is left as a mystery**, "(housing-stock vintage, tenure mix, urban form)" in one parenthesis (5.4). This is not just under-interpretation — it is an unexploited result. Better-labelled areas (newer stock) showing *more* claims conditional on deprivation is exactly what a recent-origination/high-leverage cohort story predicts, and it cuts directly against reading Guin et al.'s label–arrears association as a bill channel. Test it (MAJOR 2(b)) and then say what it means.

---

## MAJOR points (required)

**MAJOR 1 — Kill the "never been combined" claim; engage NEED; reposition the novelty.**
Conclusion ¶1 ("two open national datasets that had never been combined") and any equivalent phrasing must go. Required:
(i) cite and discuss NEED in Section 2.2 or 3 — it links meters to properties (with EPC ratings) for the GB stock, publishes consumption by EPC band, and has an anonymised public sample;
(ii) state precisely what is new: NEED and SERL link *at property level under restricted/consented access and do not publish the modelled-vs-metered comparison, its deprivation gradient, or any credit-distress linkage; this paper is the first fully open, fully reproducible, full-census area-level version, and the first to run the label-meter horse race on distress outcomes*;
(iii) reconcile r = 0.019 with NEED's published property-level band gradients (better bands consume less gas): explain why a within-stock band gradient (confounded with floor area and dwelling type) is compatible with near-zero *cross-area* correlation of the certificate book with metered totals. If you do not write this paragraph, a referee will write it for you, uncharitably.

**MAJOR 2 — The distress regressions need spatial and compositional armour.**
(a) *Spatial dependence:* 295 English LAs are not independent observations. Add region fixed effects (9 English regions) and/or Conley or region-clustered standard errors to Tables 3–4. If the meter-dominates-label contrast survives within-region variation, the result is much stronger; if it does not, the paper needs to know now.
(b) *Stock vintage:* the negative label coefficient plausibly proxies new-build share. The EPC live tables separately identify new-dwelling lodgements — construct the new-build share of certificates per LA and add it as a control (and interpret it; see §7).
(c) *Temporal stability:* RESULTS.md says 2019 possession outcomes with year-matched denominators were constructed. Report the 2019 replication of Table 3 (even in the appendix). A one-cross-section horse race is fragile; two cross-sections spanning the crisis are evidence.

**MAJOR 3 — Retitle and re-lead.** Interrogative title out; information result in (per §4). Align the Conclusion's first sentence and the visual abstract headline with the r = 0.019 hook. The abstract restructure per §2, including one sentence quantifying the green-mortgage market with a citation (Cocco et al. 2026 for product-share; UK Finance/BoE data if a lending-volume figure is wanted).

**MAJOR 4 — Fix the "100%" claim.** Recompute per-LA ratios on the Census-household denominator (TS054 is per-LA) and report the below-parity share under that basis; adjust headline wording accordingly ("all but one", "99.7%", or "100%" if per-LA household counts in fact keep Brent below — compute it, don't assert it). Replace the circular "correspondingly rescaled line" invariance sentence with the actual computed shares under each construction. (See §5(a).)

**MAJOR 5 — Certificate-flow selection needs a check, not an assertion.**
Section 7 asserts "This selection cannot generate the near-zero cross-area correlation by itself (certified flows are large and their composition varies smoothly across areas)". No evidence is offered. Two cheap checks from data already in hand: (i) correlate the LA gap ratio (and the label-meter residuals) with certificate coverage (lodgements per household, computable from D3 + TS054); (ii) re-estimate r and the Table 3 contrast on the subsample of LAs in the top half of certificate coverage. If the results are invariant, say so with numbers; if not, that is itself a finding.

**MAJOR 6 — Qualify the "None tests" sentence and complete the credit-risk literature.**
Section 2.3's "Every paper in this strand measures efficiency by a certificate or label. None tests whether the label tracks the realized energy costs" must be scoped to residential label-based studies, with a citation to the commercial-mortgage energy-factors work (Mathew, Wallace et al., LBL/Berkeley: building-level source EUI and energy prices associated with commercial/multifamily default). Add Cocco et al. (2026) to 2.3 and 6.1. These additions *strengthen* the gap statement — the residential label strand is then the outlier in never having touched realized energy — but as written the universal negative is falsifiable.

---

## MINOR points

1. **Abstract length and furniture:** ~340 words; trim toward the journal's limit. Strip inline LaTeX (`$r = 0.019$`) from abstract and highlights — Elsevier's abstract field will mangle it.
2. **"Britain's" in the Conclusion:** "the modelled energy consumption of Britain's EPC certificate book" — the data are England and Wales (Scotland has a separate register). Same slip risk anywhere "Britain/UK/GB" appears; sweep the text. (Few et al./SERL as "Great Britain's" is correct.)
3. **Figure 1:** add r = 0.019 to the annotation box (it is the point of the figure and currently only in the caption); consider whether the 0–32,000 axis range serves the reader — the data occupy the upper-right quadrant, and a referee will ask why half the plotting area is empty. Keeping 0 and the 45° line is defensible; say so in the caption if challenged.
4. **Figure 3:** per-panel x-scales differ by an order of magnitude (mortgage claims ±0.15 vs landlord claims ±1). Fine for coefficients in outcome units, but flag it in the caption ("note differing horizontal scales") to prevent misreading of relative magnitudes.
5. **Figure 2:** excellent as is; the 2019-vs-2024 two-line design and the "label = meter" reference line are exactly right.
6. **Visual abstract:** currently double-barrelled (below-the-line + no-signal). House style for visual abstracts is one message. Make it the scatter with r = 0.019 as the banner; the decile inset can stay as the secondary panel but the headline should not be the question-title.
7. **Highlights:** all five within the 85-character limit by my count; but highlight 5 ("Like-for-like SAP-scope ratio is 0.52…") spends a scarce slot on the levels debate — consider replacing with the green-credit implication ("Label-based green credit rests on a measure near-orthogonal to realized energy costs").
8. **References:** the independent verification report (16 July 2026) found 8 bibliographic mismatches and 6 claim-support gaps; on my reading of the current text, the required fixes (F1–F10, U1) are applied (e.g., [42] is now the *Economics Letters* version cited for the *absence* of pre-regulation pricing; [43] Longhi now cited for household size; Kaza pages corrected). Per protocol, re-run the verification pass to certify, including the order-of-appearance check after the [1]/[2] renumbering.
9. **Data availability:** "the paper repository" — for submission, mint an archived DOI (Zenodo or similar) with the pinned environment; Energy Economics referees increasingly run the code.
10. **Ecological-inference framing:** Section 4.6 and 7 are exemplary; keep Robinson [54]. Do not let any revision re-introduce "predicts" language that shades causal — current text is clean.
11. **Length/structure:** ~9,000 words body is fine for this journal; Section 2 could lose 15% (2.1 in particular re-litigates building-science history the paper does not need at this length); the released space is better spent on MAJOR 1(iii) and MAJOR 2 interpretation.

---

## Fit: is Energy Economics right?

Yes — *conditionally*. The precedents are already in the reference list: Hyland et al. [38], Fuerst et al. [39], Ferentinos et al. [41], Longhi [43] are all *Energy Economics* papers on EPCs, capitalization, and household energy expenditure. The label-versus-meter informativeness test plus the credit-distress horse race is squarely within scope, and the green-supporting-factor implication gives it prudential-policy relevance the journal likes. But the conditionality is real: **if the revisions in MAJOR 1–3 are not made, this paper reads as Energy Policy (policy framing, descriptive core) or Energy and Buildings (measurement core), and an EE editor will see that too.** Energy Policy is the right fallback (the mandate-design material in 6.3 would lead there); Building Research & Information would waste the credit contribution entirely. Do not send this to a building-science venue — the distress horse race is the most valuable thing in it and would die there.

---

## Recommendation

**Major revision** (were this a formal referee report on a submitted manuscript). As an editorial screening judgement: **send out for review — desk-reject: NO** — after the retitle (MAJOR 3), the "never been combined"/NEED repair (MAJOR 1), and the "100%" recomputation (MAJOR 4), all of which I would require before external review because each is a credibility hazard visible to any competent referee within ten minutes.

The paper has a real, citable contribution: the near-orthogonality of the certificate book to metered reality across an entire country (r = 0.019), and the first direct competition between label and meter on the distress outcomes that motivate green credit. Its danger is that it currently dresses that economics in a building-science costume, headlined by a question its own conclusion answers "no". Undress it.

**Counts: 6 MAJOR, 11 MINOR.**
