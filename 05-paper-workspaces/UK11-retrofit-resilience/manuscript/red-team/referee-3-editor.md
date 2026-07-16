# Referee Report — Referee 3 (editorial focus)

**Journal:** Ecological Economics (Elsevier)
**Manuscript:** "Retrofitting the Metric: What Britain's Energy-Efficiency Subsidies Do and Do Not Change"
**Reviewer role:** Referee 3, acting with an editor's eye: desk-screening judgement, contribution framing, fit, and citability
**Date:** 16 July 2026

---

## Recommendation

**Major revision.** Desk-reject: **No** — but narrowly, and I want the authors to understand why it is narrow. This paper has a genuine conceptual hook that Ecological Economics readers would value — a statutory poverty indicator that embeds the policy instrument's intermediate output, so that the instrument "improves" the indicator partly by arithmetic — and the empirical work underneath it is unusually careful and transparently reproducible. But the manuscript currently *packages* that hook as a UK administrative-data programme evaluation, which is exactly the genre this journal bounces to Energy Policy at the desk. Roughly 40% of handling editors here would desk-reject this version on scope, and they would not be wrong to. The revision required is not cosmetic: the paper must lead with, generalise, and quantitatively support the measurement-reactivity argument, or it should go to Energy Policy, where it would be accepted faster and read by fewer of the people who should cite it.

---

## 1. What the paper does and whether it should exist

The authors assemble a 296-LA English panel (2017–2025) linking 3.64m ECO retrofit measures — cleverly recovered by differencing eight annual editions of cumulative delivery statistics — to the official LILEE fuel-poverty rate, IMD, and MoJ possession claims. Findings: (i) delivery is strongly targeted at deprivation (3.5x quintile gradient, r = 0.70); (ii) a naive cross-sectional gradient of −0.52 pp collapses to −0.06 under two baseline controls; (iii) within-LA, accumulated retrofit stock predicts falls in the official metric (TWFE −1.76 pp per 100 measures/1,000 hh; CS-style ATT −0.76 pp, −1.93 pp at e = +4, clean pre-trends); (iv) possession claims do not move. The interpretive frame: LILEE conditions on the dwelling attribute the subsidy upgrades, so the metric effect is partly definitional, and the paper's core empirical fact is the *asymmetry* — the metric responds, the independent hardship measure does not.

The dataset construction is a real contribution (the edition-differencing is validated exactly against published England totals, and the audit trail is exemplary — this is among the most reproducible manuscripts I have refereed). The question is whether the paper wrapped around it is an Ecological Economics paper. Right now it is about 70% an Energy Policy paper wearing an Ecological Economics epigraph.

## 2. Desk-rejection risk — be concrete

What triggers scope-bounce at this journal, and where this manuscript sits on each:

1. **Single-country administrative evaluation with no generalisation.** The abstract's first sentence is "England measures fuel poverty with the Low Income Low Energy Efficiency (LILEE) indicator…" — an institutional detail of one country's statistics. The generalising claim ("an open question for metric-based sustainability policy") appears only in the abstract's final clause and in one sentence of §1 ("a feature that we argue is structural to efficiency-defined energy-poverty metrics generally", L35) that is asserted, never developed. An editor skimming the first 200 words sees: UK indicator, UK subsidy, UK panel. That is the desk-reject profile.
2. **No engagement with this journal's own indicator literature.** Ecological Economics has a deep tradition on the performativity and reactivity of sustainability indicators (Beyond-GDP, SDG indicator critique, composite-index critique). The paper cites Goodhart, Campbell, and Strathern — good — but connects to none of the journal's own literature on what indicators do to the policies scored against them. A referee from that community will ask why this is not framed as a case study in indicator reflexivity with energy poverty as the instance.
3. **Method-forward, concept-light section architecture.** Sections 4–6 (data, methods, results) are two-thirds of the main text and read like Energy Economics; Section 7.1, where the conceptual payoff lives, is two paragraphs.

Points 1–3 are all fixable with framing work; none requires new data. That is why my answer on desk rejection is no. But I want to be blunt: if the authors submit this version, they are gambling on drawing an editor who reads to Section 7.

## 3. Contribution framing (MAJOR 1)

**The abstract leads with a data exercise; the conceptual contribution is buried.** The Goodhart argument does not arrive until the antepenultimate sentence ("Because LILEE is partly defined on efficiency, these are effects on the policy metric, not evidence of reduced hardship"). Restructure the abstract to open with the general phenomenon in one or two sentences — something like: *When a poverty indicator is defined on the attribute a subsidy upgrades, the subsidy improves the indicator partly by construction; whether it relieves the deprivation the indicator stands for is a separate question.* Then England/LILEE/ECO as the test case. The current abstract is also a results inventory (231 words, seven reported coefficients); at this journal an abstract carrying two numbers and one idea will be read; one carrying seven numbers will be skimmed.

**§1 has the same inversion.** The first ~350 words are Boardman → Hills → LILEE → statutory target. The paper's actual thesis appears in paragraph 3. And the sentence carrying it undersells it: "This paper's starting point is that, under LILEE, the question splits in two; this split is the paper's central contribution" (L35). A *split question* is a framing device, not a contribution. State the contributions as three: (i) conceptual — efficiency-defined energy-poverty metrics are structurally reflexive to retrofit policy (name this; see §7 below); (ii) data — the first delivery-linked panel of ECO at LA level, via edition-differencing; (iii) empirical — the metric/hardship asymmetry.

**Internationalise or remain parochial.** This is the sharpest fit question and the current answer is "parochial." The fix is genuinely available, which makes its absence frustrating: the EU now obliges member states to define and measure energy poverty (2023 Commission Recommendation on energy poverty; Energy Efficiency Directive recast; EPBD recast with its worst-performing-buildings and renovation-passport apparatus), and several member states are converging on efficiency-conditioned definitions and Minimum Energy Performance Standards scored against EPC bands. Every one of those regimes will face exactly the reflexivity this paper quantifies for England — the indicator counts sub-band dwellings, the policy upgrades bands, and progress becomes partly definitional. One well-built subsection (in §2.1 or §7) mapping which international energy-poverty indicators embed efficiency (LILEE; EPC-conditioned eligibility and reporting under EU instruments; contrast with expenditure-based 2M/LIHC-type and self-reported EU-SILC indicators, which are *not* reflexive to retrofit) would convert this from "a UK curiosity" to "the first quantification of a design flaw an entire class of indicators shares." That subsection is a condition of my recommendation.

**Whom is the general lesson for?** §7.3's three recommendations (dual-track reporting; delivery-linked decomposition; bill-and-budget evaluation) are good and concrete but addressed solely to the Warm Homes Plan evaluator. Re-address them to the designer of any efficiency-conditioned deprivation metric, with the UK as worked example.

## 4. The measurement-transmission puzzle (MAJOR 2)

This is my most substantive analytical concern, and the paper's own text creates it. §3 (L71) and §8 (L243) state, correctly per the cited methodology document, that the sub-regional small-area model's predictors are *static* attributes (tenure, dwelling age/type, household composition, Mosaic, region), so "the small-area machinery is not itself a mechanical transmission channel"; LA-level movement enters "through the regional constraint and annual re-estimation."

Take that seriously and it cuts against the headline estimates, not just against naive readings of them. If the model cannot see LA-specific retrofit, then an LA's estimated rate falls when (a) its region's total falls and/or (b) the re-estimated national coefficients on its static attribute mix fall. Channel (b) is the dangerous one: LAs rich in "ECO-typical" households (deprived, old stock, particular tenure mixes) will show falls whenever the national relationship between those attributes and fuel poverty weakens — which is exactly when national delivery ramps (2023–24) — *whether or not local delivery occurred*. The within-LA TWFE and even the CS design with clean pre-trends can load on this attribute-composition channel, because the coefficient shifts arrive discontinuously in the same years as the treatment intensification. In other words: the paper may be estimating "how much does the small-area model reallocate the national fall toward areas that look treated," not "how much does local treatment move the local metric."

I am not asserting the estimates are artefactual — local delivery and "looking treated" are correlated at r = 0.70, so the two stories overlap heavily — but the paper currently does not confront the distinction, and for a paper whose entire thesis is "know what your indicator can and cannot register," this is an unforced omission. Required:

- (a) Re-estimate the TWFE and CS specifications with **region × year fixed effects**, which absorb channel (a) entirely; report whether −1.76 survives.
- (b) Add **baseline-attribute × year interactions** (at minimum IMD-2019 × year and 2019-fuel-poverty × year; ideally the model's own predictor shares × year) to soak up channel (b); report what remains.
- (c) Add a subsection (§5 or §8) that walks the reader through the transmission channel explicitly and states which channels survive (a) and (b).

If the headline coefficient survives (a) and (b), the paper is materially stronger and the causal-on-the-metric language is earned. If it does not, the paper's thesis survives in amended form — the metric is even less informative about local delivery than claimed — but the abstract and Sections 6–7 must change. Either outcome is publishable *in this paper's framing*; that is a luxury most papers do not have, and the authors should use it.

## 5. Quantify the definitional component (MAJOR 3)

The central claim — the metric moves "partly by definition" (abstract; §6.2 L164; §7.1 calls it "closer to tautology than to evaluation") — is entirely qualitative. The paper concedes the decomposition "our open-data design cannot perform" (§7.3), but a *calibration* is available with published aggregates and the paper's own numbers, and its absence leaves the Goodhart hook resting on assertion.

The arithmetic the authors should present: −1.76 pp per 100 measures/1,000 households implies ~17.6 households leaving the official count per 100 measures, i.e. **~0.18 exits per measure**. ECO4's whole-house requirement implies several measures per treated dwelling (DESNZ publishes measures-per-household ratios); eligibility requires bands D–G and low income; DESNZ publishes the share of ECO4 upgrades reaching Band C or better. Multiply through: what fraction of treated dwellings plausibly cross Band C with a low-income household in residence per measure delivered? If that bound comfortably covers 0.18, the definitional channel can account for the whole effect and the "tautology" language is quantitatively earned. If it falls short, something else (income-side movement, the §4 transmission machinery) is in the coefficient, which matters for interpretation. Either way the paper must show the calculation. This is a half-page and transforms the contribution from "we relabelled a regression as a metric effect" to "we bounded how much of official progress is arithmetic."

## 6. The null as a finding — does it work editorially? (MAJOR 4)

In principle, yes — and I commend the honesty of the framing. A paper whose answer is "the metric moves, the hardship measure does not" is a real paper, *provided the null is informative*. Currently the reader cannot tell whether it is. Three problems:

1. **No minimum detectable effect.** Table 6 gives coefficients and p-values but never states what effect sizes the design could have detected. The mortgage CI (−0.042 ± 1.96 × 0.029) "does not exclude modest beneficial effects" (§6.3) — the paper's own words. Required: report MDEs, and translate them through the dilution arithmetic the authors already gesture at (treated households as a share of LA stock; possession claims as rare events) into the implied per-treated-household effect the design could rule out. If the honest answer is "we could only have detected implausibly large effects," then the null is weak evidence and the abstract's "the hardship outcomes are null" plus the Highlights' "Possession claims unchanged" and the visual abstract's "Hardship evidence unchanged" all overclaim. "No detectable response at this resolution, with power to rule out effects larger than X" is the citable, defensible sentence.
2. **One margin is not "hardship."** Possession claims are the extreme tail, as §6.3 concedes. The title and abstract nonetheless generalise to "hardship." Either add a second independent margin available at LA level in open data — candidates the authors should assess and either use or explicitly dismiss: ONS excess winter mortality by LA (the canonical fuel-poverty harm, per their own [20]); council-tax arrears collections data (MHCLG collection rates); StatXplore housing-benefit/UC caseload dynamics — or systematically narrow the language from "hardship" to "severe payment distress."
3. **Asymmetric standards.** The paper subjects the metric result to a heterogeneity-robust corroboration and event-study, and the null to a single TWFE specification. Run the same CS-style onset design on the possessions outcomes. A null that survives the paper's best design is far more quotable than a null from its weakest.

With those three repairs, the null-as-finding framing is not just workable but is the paper's selling point. Without them, Referee 2 will write "a paper with one mechanical result and one underpowered non-result," and I will not be able to defend it.

## 7. Title (MAJOR 5)

"Retrofitting the Metric" is excellent — keep it. The subtitle is not truthful in two ways:

- **"Britain."** The analysis is England-only (296 English LADs; sub-regional fuel poverty exists only for England — the paper says so at §8 L249). ECO being GB-wide does not license "Britain" in a title about estimated effects. Seven occurrences of "Britain/British" in framing text (including the Conclusion's "Britain's largest energy-efficiency subsidy") need the same audit.
- **"What … Subsidies Do and Do Not Change"** promises a general verdict that an ecological, area-level design on two outcomes cannot deliver — the paper itself insists on this in §8. And the "Do Not Change" half rests on the possibly-underpowered null of §6.

Suggested repairs, in order of my preference: *"Retrofitting the Metric: Energy-Efficiency Subsidies and the Reflexivity of England's Fuel-Poverty Indicator"*; or *"Retrofitting the Metric: What England's Energy-Efficiency Subsidies Change — and What the Indicator Cannot Show"*. If the authors keep a do/don't construction, "Britain" must become "England" and the abstract must carry the power caveat.

## 8. Positioning — I checked the gap claims

- **"The literature offers no answer" on whether subsidised retrofit causally improves household financial resilience (§2.3).** I probed this against the literatures I know: the efficiency–mortgage-performance strand ([10] Guin et al.; [32] Kaza et al.; [33] Billio et al., plus An & Pivo's commercial-mortgage work, which the authors could add) is uniformly correlational and says so; the programme-evaluation strand (Fowlie et al., Christensen et al., UK scheme evaluations) measures energy use, not finance; the energy-insecurity strand (Hernández; Memmott et al.) documents hardship but not retrofit-caused financial outcomes. The gap claim **holds up** — a genuinely well-scoped gap, and rarer than authors think. Two conditions: add "to our knowledge," and engage the adjacent energy-debt evidence (Ofgem arrears/PPM self-disconnection statistics; the UK fuel-debt literature) so a specialist referee cannot claim the margin was chosen in ignorance of nearer ones.
- **"First delivery-linked estimates of how ECO moves the official LILEE rate" (§2.2) and "first use of edition-differencing" (§1).** Plausible, but grey literature is the risk: NAO has audited ECO-adjacent schemes, DESNZ/BEIS commissioned ECO3 evaluations, and the Committee on Fuel Poverty's annual reports track LILEE progress against delivery. None of these, to my knowledge, estimates an LA-panel dose-response — but the authors must cite and distinguish them explicitly, because "first" claims that ignore government evaluations get punished in review.
- The measurement literature positioning (§2.1) is good; Middlemiss [17] correctly identified as the closest antecedent, and the LIHC→LILEE sharpening is a real and well-stated wedge.

## 9. Citability

What gets this cited: (i) the asymmetry fact, if the null is made informative — it is the quotable empirical sentence; (ii) the Goodhart-by-construction argument, if quantified (§5 above) and generalised (§3 above) — this is the concept the EU energy-poverty-measurement literature (Thomson, Bouzarovski, Deller lineages) will need a citation for as efficiency-conditioned indicators proliferate; (iii) the edition-differencing method, for UK empiricists. What currently smothers all three: the paper never *names* its concept. "Effects on the official metric" is a caveat, not a term of art. Coin and define one — "indicator reflexivity," "metric-embedded treatment," or similar — introduce it in the abstract, use it consistently, and put it in the keywords. Papers get cited for nameable ideas; the current keyword list ("fuel poverty; energy poverty; energy-efficiency retrofit; Energy Company Obligation; policy metrics; difference-in-differences") indexes the paper into the crowded categories and omits the distinctive one. Replace "difference-in-differences" with "Goodhart's law" or "measurement reactivity."

Also citable, and underplayed: the collapse result (−0.52 → −0.06) is a clean, teachable demonstration that naive evaluations of targeted programmes recover targeting. §7.2's one-sentence jab ("Published assessments of area-based programmes routinely make such comparisons") should either name examples or be cut; as written it is an unsupported swipe.

## 10. Presentation

- **Abstract:** 231 words, seven coefficients; restructure per §3 (concept first, two or three numbers). Check the current Guide for Authors word cap.
- **Highlights:** all five within the 85-character limit (checked). But the set leads with targeting, and the conceptual highlight is last; invert. Highlight 2 ("+100 ECO measures … **lowers** official fuel poverty") uses causal language the manuscript itself carefully avoids ("consistent with a causal effect," §1 L41) — change the verb. "1.8 pp" vs the text's −1.76: pick one rounding.
- **Figures:** clean, legible, honest — genuinely above average. Figure 2(b): the fitted line extends to ~150 on the residual axis where there is a single observation beyond ~55; truncate to data support. Figure 2 caption reports slopes per measure (−0.052) while Table 3 reports per 10 measures (−0.523); unify units or flag the conversion in the caption. Figure 3: x-axis runs to 2025 with no 2024+ data point; trim. Figure 1 is a strong opener.
- **Visual abstract:** well-designed, tells the three-panel story accurately, and panel 2's axis label ("Effect on official (LILEE) fuel-poverty rate") is properly hedged. Two fixes: its title reads "…do — and don't — change," which differs from the manuscript title; and panel 3's header "Hardship evidence unchanged" should become "No detectable change in hardship evidence" for the reason in §6. Confirm Elsevier's graphical-abstract pixel spec (the 3960 × 1290 file is slightly wider than the recommended ratio).
- **Length and structure:** 7,551 words of main text (~9,400 with references and appendix) is comfortably within range. Structure is logical. One stylistic burden: the metric-not-hardship caveat appears 14 times. Editorial honesty is a virtue; incantation is padding. State it with full force twice (once in §5, once in §7.1) and trust the reader.
- **Submission hygiene:** internal header block (target journal/status/date) to be removed; data and code availability points at repository-relative paths — mint an archival DOI (Zenodo or equivalent) before submission; declarations (funding, competing interests, CRediT) absent; JEL codes are harmless but not required here.

---

## Itemised requirements

### MAJOR

1. **Reframe for this journal or send elsewhere.** Abstract and §1 must lead with the general conceptual contribution (indicator reflexivity), state contributions explicitly, and add a subsection generalising to the class of efficiency-conditioned energy-poverty indicators internationally (EU 2023 Recommendation, EED/EPBD recasts, MEPS regimes). This is the desk-rejection trigger; it is also the difference between this being an Ecological Economics paper and an Energy Policy paper. (§3 of this report.)
2. **Confront the measurement-transmission puzzle.** The small-area model's static predictors mean LA estimates may respond to attribute composition × national re-estimation rather than local delivery. Re-estimate with region × year fixed effects and baseline-attribute × year interactions; add a subsection walking through the transmission channels and what survives. (§4.)
3. **Calibrate the definitional component.** Present the exits-per-measure arithmetic (~0.18 implied by the headline coefficient) against published ECO4 band-crossing and measures-per-dwelling aggregates; bound how much of −1.76 pp the mechanical channel can account for. (§5.)
4. **Make the null informative.** Report MDEs and the dilution-adjusted per-treated-household effects the design can rule out; run the CS-style design on possessions; add or explicitly dismiss a second hardship margin (excess winter mortality, council-tax arrears); align abstract/highlights/visual-abstract wording with what the power analysis supports. (§6.)
5. **Fix the title.** "Britain" → "England" (and audit the seven Britain/British framing uses); replace or qualify "Do and Do Not Change." (§7.)
6. **Harden the corroborating design.** Show robustness of the CS results to the onset threshold (e.g., 66th/80th percentiles); report cohort-specific ATTs and note that e = +3/+4 is identified by the 2020–21 cohorts only; state plainly that the 51 excluded always-treated LAs are the most intensively treated (and likely most deprived), so the corroboration covers mid-intensity adopters, not the programme's core.

### MINOR

1. Hedge the "no causal evidence" and "first" claims with "to our knowledge"; cite and distinguish the grey literature (NAO, DESNZ/BEIS ECO evaluations, Committee on Fuel Poverty reports) and the Ofgem arrears/self-disconnection statistics. (§8.)
2. Coin, define, and keyword the paper's concept; replace "difference-in-differences" in the keyword list with the conceptual term or "Goodhart's law." (§9.)
3. Abstract: cut to concept-first with at most three headline numbers; verify journal word cap. (§10.)
4. Highlights: reorder to lead with the asymmetry; fix the causal verb in Highlight 2; harmonise 1.8 vs 1.76. (§10.)
5. Figure 2: truncate fitted line in panel (b) to data support; unify slope units with Table 3. (§10.)
6. Figure 3: trim empty 2025 axis space. (§10.)
7. Visual abstract: align title punctuation with the manuscript title; soften panel 3 header; check Elsevier pixel spec. (§10.)
8. §7.2: name examples of "published assessments" that make naive comparisons, or delete the sentence.
9. Consolidate the metric-not-hardship caveat from 14 occurrences to two full-force statements.
10. Consider one paragraph connecting the "what should be measured" question to the needs/capabilities strand of energy-justice work (e.g., Day, Walker and Simcock 2016) — this journal's readership will expect the welfare-theoretic register, and it strengthens the case that hardship-anchored indicators are the right complement.
11. Submission hygiene: remove internal header block; archival DOI for data/code; add funding, competing-interest, and CRediT declarations.
12. Add An & Pivo (2020) to the efficiency–mortgage strand in §2.3 for completeness; align the [48] reference title with the published gov.uk title.

*Positive notes for the editor's file:* reference accuracy is excellent on spot-checking (the LILEE definition, SI 2014/3220 Band C/2030 target, ECO4 order provisions, and Warm Homes Plan figures all check out against the cited sources); the reproducibility apparatus (manifest, checksums, independent byte-identical audit) exceeds what this journal typically receives; and the rejected-IV section (§5, Appendix A2) reporting a failed design as a design lesson is the kind of research honesty referees should reward, not punish.

---

## Summary for the editor

Sound, honest, unusually well-audited empirical work carrying a genuinely important conceptual point that the current framing hides behind a UK programme evaluation. The two things that would make it an Ecological Economics paper — generalisation of the reflexivity argument beyond England, and quantification of the definitional channel it alleges — are both feasible without new data. The null result is publishable as the paper's answer if and only if it is shown to be informative. I recommend **major revision**; I do **not** recommend desk rejection, but I would tell the authors candidly that this version submitted unchanged runs a material risk of one.

**Recommendation: Major revision. Desk-reject: No.**
