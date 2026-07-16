# Referee Report — Referee 3 (editorial perspective)

**Journal:** Energy Economics (Elsevier)
**Manuscript:** "When the Wind Pays Back: Cannibalisation, Negative Prices, and Credit Risk in Great Britain's Renewables Fleet"
**Draft reviewed:** G3 working manuscript, 2026-07-15 (~8,100 words, 4 figures, 5 appendix tables, 47 references, visual abstract)
**Date of report:** 2026-07-16
**Recommendation:** **Major revision**
**Would I desk-reject?** **No — narrowly.** See Section 1; as currently framed and titled, I estimate a 40–50 % chance this manuscript never reaches referees at this journal. The revision must eliminate that risk, because the underlying material deserves review.

---

## 0. Summary of the submission

The paper computes, from the open settlement record of the GB Contracts-for-Difference scheme (110,639 unit-day observations, 2016–2026), four sets of descriptive facts: (i) generation-weighted capture ratios for the CfD wind fleets declining from ~parity in 2017–18 to 0.88–0.92 in 2024–26; (ii) negative-price hours on the contractual reference price rising from 0 (2017) to 168 (2025), with wind fleets generating 1.6–2.2× as much per day on negative-price days; (iii) the two-sided cash-flow record, including the 2022 portfolio-wide payback (−£346 m) and the H1-2026 solar-vintage payback; (iv) cross-vintage realized strike-versus-capture gaps spanning +£130.55/MWh (Investment Contracts) to −£2.95/MWh (AR4, 2025), plus the observation that zero of 22 AR3 contracts have activated while 5,454 MW of contracted offshore capacity operates merchant. Section 7 translates these into project-finance narrative; the SPV-accounts empirical credit work is explicitly deferred to further research.

The data work is exemplary. The independent QA audit (byte-identical reproduction, checksummed raw data, three external ground-truth checks) and the reference-verification apparatus are better than what accompanies 95 % of submissions I see. The institutional analysis in Sections 3 and 6.4 is genuinely well-informed. The problems are framing, positioning, and the gap between what the title promises and what the paper computes. These are fixable, which is why my recommendation is major revision rather than reject.

---

## 1. Desk-rejection risk — be honest about what triggers it

Three things put this manuscript at desk risk at Energy Economics specifically:

**(a) It reads as a measurement paper, and the editor will see that within 200 words.** The abstract's second sentence is: "We quantify this revenue erosion, and its transmission into project credit risk … using open contract-level settlement data covering 110,639 unit-days over 2016–2026, hourly reference prices, the full auction and contract registers, and the national renewables planning database." That is a data inventory, not a contribution. The four research questions in §1 ("How far have capture prices … fallen?", "How has exposure … grown?", "What do actual CfD payment flows … reveal?") are all measurement questions. Energy Economics rejects "we describe a dataset" papers at the desk regardless of how good the dataset is; the journal's own recent CfD papers (Veenstra & Mulder 2024; Fabra 2023) and its cannibalisation canon (Hirth 2013; López Prol et al. 2020; Brown & Reichenberg 2021; Stiewe et al. 2025) all lead with a question or a mechanism, then bring data to it.

**(b) The paper's own abstract concedes the headline analysis is future work.** The closing sentence — "and set out how linking the portfolio to SPV accounts can price them" — tells the editor that the credit-risk paper advertised in the title is the *next* paper. §7 opens with the same concession: "we compute no default probabilities or spreads here." An editor reads that pairing (title says "Credit Risk", §7 says "we compute no [credit metrics]") as an over-claim, and over-claims are a desk trigger.

**(c) Single-country descriptive institutional detail without a stated general lesson.** GB-focused papers do fine at this journal (Grubb & Newbery published in The Energy Journal; GB studies appear in EE regularly), but only when the general point is explicit. The general point is available and the paper never states it: two-sided CfDs are now the **default EU instrument** for new renewable support under the 2024 Electricity Market Design reform, so a decade-long realized record of how a national two-sided CfD portfolio actually behaved — including carve-out bite, payback liquidity, and activation-option exercise — is evidence every EU market will need. One paragraph in the introduction making that point converts "a GB data paper" into "the first realized evidence on the contract Europe just standardised on." Write that paragraph.

Balancing these: the topic is core Energy Economics territory, the data are novel at the unit-of-settlement level, and the AR3 finding is genuinely new to the academic literature. I would send it out. But I have sat on enough editorial decisions to know that two out of three handling editors, seeing "Credit Risk" in the title and "we compute no default probabilities or spreads" in §7, would bounce it. Do not gamble on drawing the sympathetic third.

---

## 2. The title — retitle required

"When the Wind Pays Back: Cannibalisation, Negative Prices, and Credit Risk in Great Britain's Renewables Fleet."

The main title is good: "When the Wind Pays Back" is catchy, truthful (the 2022 payback and the AR4/solar reversals are real findings), and memorable. Keep it.

The subtitle over-promises twice:

1. **"Credit Risk."** The paper computes no credit metric. Section 7 is careful, well-disciplined institutional analysis — the best of its kind I've seen on CfDs — but it is a mapping from measured revenue facts to credit *language*, with the credit *evidence* (SPV accounts, leverage, spreads, defaults) explicitly deferred (§8: "deliberately not attempted here"). A reader arriving via the title looking for credit-risk results will leave feeling misled, and referees from the project-finance side will say so. Either compute one credit-relevant magnitude (see Major point M3 — this is my preferred resolution) or take "Credit Risk" out of the title.
2. **"Great Britain's Renewables Fleet."** Every ratio, exposure share, and payment flow is computed on the **CfD fleet**. The extension to the merchant/RO/FiT fleet is an assumption the paper itself flags as "untested here" (§8, limitation 1). The title should say what was measured.

Required: retitle. Two options that are both catchy and truthful:

- *"When the Wind Pays Back: Cannibalisation, Negative Prices, and the Two-Sided Floor in Great Britain's CfD Portfolio"* (if the credit computation is not added), or
- *"When the Wind Pays Back: Revenue Risk and the Activation Option in Great Britain's CfD Portfolio, 2016–2026"* (if M3 is implemented — and this version foregrounds the paper's most citable finding).

---

## 3. Contribution framing — the lede is buried

The paper's genuinely novel result is not the capture-ratio series. Capture-ratio declines are documented in "essentially every studied market" (the paper's own words, §2), GB capture rates are published routinely by LCP Delta, Cornwall Insight, Modo Energy and others, and the paper's increment — that the series is computed on the *contractually settled* unit-day reference rather than reconstructed from exchange data — is a provenance refinement, not an economic finding. It is a good refinement (the settled series is the one that governs cash flows), but nobody will cite this paper for confirming that GB looks like Germany.

The novel results are:

1. **The AR3 activation anomaly** (§6.4, §7.3): an entire auction vintage — 5,454 MW of contracted offshore capacity, all operational or commissioning — holding a national support contract dormant for years because the option value of merchant operation exceeded the floor value of a £40-class strike. This is, as the paper says, "the cleanest publicly observable exercise of the CfD activation option," and to my knowledge no academic paper has documented it systematically. It is the finding practitioners, policy-makers (AR3 non-activation has direct levy-cost implications), and the real-options literature will cite.
2. **The vintage cross-section as distinct financial instruments** (Table A2): +£130.55 to −£2.95/MWh realized gaps in a single year, under one legal template. "Each allocation round is a distinct financial instrument sharing one legal template" (§6.4) is the paper's best sentence and should be in the abstract.
3. **The generation-intensity mechanism** (1.6–2.2× on negative-price days) as the arithmetic link between correlated output and carve-out bite.

Currently the AR3 finding is research question (iv) of four, first appears two-thirds through the abstract, and gets its section at 6.4 after three sections of context-setting. Restructure: lead the abstract and introduction with the option-exercise finding and the vintage cross-section, and demote the capture-ratio series to what it actually is — the well-understood backdrop against which the novel findings sit. The current ordering (capture ratios first, anomaly last) is the ordering of the analysis pipeline, not of the contribution.

---

## 4. Positioning against the literature

The literature review is competent and honest, and the reference verification is unusually rigorous. Three positioning gaps remain, and each is one a knowledgeable referee will find:

**(a) Van Steenberghe & Ovaere (2025) [47] is the closest academic prior and is engaged only once, in §7.1.** It is a GB-CfD paper, on negative prices, using the same institutional terrain, quantifying generator behaviour under the six-hour rule, and it is under revision at JAERE. It must appear in §2 with an explicit statement of the delta: they estimate *behavioural response* of offshore units to the carve-out; this paper measures *fleet-wide realized revenue, exposure, payment flows, and the vintage cross-section including activation deferral*. That is a real and defensible difference — state it, because if the handling editor sends this to Ovaere's group (a natural referee choice), an unengaged near-neighbour paper is the first thing they will notice. Also re-verify the 77–92 % figure against the version of record before submission; at least one circulating version of that paper reports a 69–83 % range for a related comparison, and the working paper may change at publication.

**(b) The "first" claims are fragile as worded.** "The first published capture-ratio series computed from the CfD settlement record itself" (§1) survives scrutiny only because of the qualifier "from the CfD settlement record itself" — GB capture-price series are published continuously by consultancies and analysts. Similarly, the AR3 deferral is well known in practitioner commentary (e.g., David Turver's "Offshore Wind Bankers Beware" Substack — which the paper's own audit file uses for a ground-truth check on payment totals — and Watt-Logic's CfD commentary), even if never academically documented. The paper's wording "has to our knowledge not been systematically documented in the academic literature" is defensible; but add a sentence acknowledging the analyst commentary explicitly. Claiming novelty over a practitioner literature you cite in your own audit trail, without acknowledging it in the manuscript, is the kind of thing that draws a hostile referee paragraph. Scope every "first" claim as "first in the academic literature / first on the settled reference price" and cite the analyst practice.

**(c) The generalizability hook is missing** (see §1(c) above): the EU's 2024 market-design reform makes two-sided CfDs the standard instrument. One paragraph, two citations (the EMD regulation; Schlecht et al. 2024 already in the list), and the paper's relevance stops being parochial.

---

## 5. Citability — what gets this paper cited vs ignored

Cited: (i) the AR3 activation-option finding — unique, quotable ("zero of twenty-two contracts activated; 5.5 GW merchant by choice"), policy-live; (ii) Table A2 (realized moneyness by vintage-year) — the reference table every subsequent UK CfD paper will lift; (iii) the intensity ratio as a parameterisation for carve-out revenue-at-risk (the paper even tells lenders how to use it, §7.1). The commitment that all series "update daily with the underlying open data" plus the reproducible pipeline materially raises citation prospects — data papers with maintained public pipelines accumulate citations.

Ignored: the capture-ratio series as headline. If the abstract's first quantitative claim remains "capture ratios fell from 1.00–1.02 to 0.88–0.92," the paper files itself under "another country's value-factor decline," reference [n] in someone's literature table.

The AR3 finding is the hook and it is buried (see §3). One structural change would do more for citations than anything else: **give AR3 its own exhibit** — a timeline figure (per plant: commissioning date, merchant window shaded, register expected start date, indexed strike vs realized market price) — and put the deferral in the title or first sentence of the abstract. Figure 4 currently makes the anomaly *invisible* (AR3 is absent from the chart, noted only in the caption); an absence is not a figure. At minimum, add a ghost line/annotation to Figure 4 at AR3's indexed strike level labelled "AR3: awarded 2019, never activated."

---

## 6. MAJOR points

**M1. Reframe the contribution (desk-risk).** Rewrite the abstract and the first page of §1 to lead with an economic question and the two novel findings (activation option; vintage cross-section), not the dataset. Move the data inventory to the end of the abstract in one clause. Add the EU-CfD generalizability paragraph. The current abstract (~300 words) is also over-long for this journal — cut to ≤200 words, and remove row counts ("110,639 unit-days" belongs in §4, not the abstract).

**M2. Retitle.** Remove or earn "Credit Risk"; replace "Renewables Fleet" with "CfD Portfolio" (or equivalent). Concrete options in §2 of this report.

**M3. Compute at least one credit-relevant magnitude, or cut §7 by half.** The paper's ingredients permit at least two computations that would transform §7 from narrative into evidence, both within the all-public-data constraint:
   (i) **The realized value of the AR3 deferral option.** The AR3 plants' metered output is public (Elexon B1610 per-BMU generation), and the paper already has capture prices and indexed strikes. Estimate the merchant premium earned during deferral: Σ generation × (realized capture price − indexed AR3 strike) over 2023–2025, even as a bounded range using fleet capture ratios and plant capacity factors. This turns "the option was valuable" (§7.3, asserted) into "the option was worth ≈£X bn to the vintage" — a number that would be quoted in every subsequent policy discussion of CfD activation rules, and would justify "credit" (or at least "option value") in the title.
   (ii) **Carve-out revenue-at-risk by vintage:** negative hours × intensity-weighted generation share × strike, per year — the paper describes exactly this calculation qualitatively in §7.1 ("weighting by the 1.6–2.2× intensity ratio roughly doubles the revenue-at-risk per negative hour") without ever producing the number.
   If neither is added, §7 must shrink: at present it is ~1,900 words of implications for ~2,600 words of results, and a results:implications ratio approaching 1 is a structural weakness referees will flag.

**M4. Strengthen the cannibalisation evidence against the composition objection.** The capture-ratio decline is measured on a fleet whose composition changed radically over the sample (1.5 → 27.2 TWh; new sites, new locations, new technologies). A referee will ask: is the decline a market phenomenon or an entry-composition artefact (new units in different locations/profiles)? The paper never separates them, yet the data trivially permit it: compute the capture-ratio series for a **balanced panel of units live since ≤2018** alongside the full-fleet series. If within-unit ratios decline in parallel, the market interpretation is secured; if not, that is itself a finding. This requires no causal identification — it is one additional cut of data the authors already have — and without it, phrases like "the cannibalisation record" (§6.1 heading) claim more than the aggregate series shows. Quarterly or monthly resolution on the same chart would also help distinguish trend from the 10 annual observations the paper repeatedly (and honestly) worries about.

**M5. Engage Van Steenberghe & Ovaere (2025) in §2 and scope all "first" claims.** As detailed in §4(a)–(b) of this report. Also acknowledge the practitioner commentary on AR3 deferral and GB capture rates explicitly.

**M6. Fix the internal contradiction on AR4's moneyness.** §6.4 states AR4 in 2025 was "the first vintage to realize less than its own capture price," and §1 calls it "the first vintage whose indexed strike sits below its own realized capture price." Table A2, two rows up, shows AR1 (2022: strike £129.98 vs capture £179.58) and AR2 (2022: £93.30 vs £173.11) realizing far less than their capture prices, and §6.4's own preceding paragraph says so ("In the crisis year 2022, AR1 and AR2 both paid back heavily"). The claim needs its intended qualifier — presumably "the first vintage out of the money in a *normal-price* year" or "whose strike sits below capture at post-crisis price levels" — in the abstract, §1, and §6.4 consistently. As written it is falsified by the paper's own table, and any careful referee will catch it.

---

## 7. MINOR points

**m1.** "Generate 1.6–2.2 times more per day" (abstract, highlights, §6.2): the intensity ratio is defined as mean-on ÷ mean-off, so fleets generate 1.6–2.2 times *as much*, i.e. 60–120 % *more*. "Times more" overstates by one unit. Fix throughout (abstract, Highlights bullet 3, §6.2, §7.1).

**m2.** Visual abstract says "wind earns 9–11 % below the market average by 2025"; the manuscript's headline range is 8–12 % (and the audit's D1 correction landed on 8–12). Align. Also the visual abstract's subtitle scopes to "full years" 2017–2025 while the paper headlines 2024–26 — pick one convention.

**m3.** Figure 1: the pre-2025 solar line is acknowledged noise (five units, <30 GWh/yr) yet is drawn at full visual weight, and its swings (1.00 in 2022, 0.84 in 2021) dominate the eye. Grey it out or dash it pre-2025. Consider annotating 2022 on the chart as the gas-crisis artefact, since the text works hard to stop readers misreading it.

**m4.** Figures carry embedded titles ("Figure 1 - Cannibalisation: …") inside the PNG. Elsevier wants captions in the manuscript, not burned into artwork. Strip in the submission versions.

**m5.** Figure 4: add the AR3 ghost/annotation (see §5). Also the AR6 series is a single dot that reads as a stray mark; label it or suppress until two points exist.

**m6.** The 5,454 MW is *contracted* CfD capacity, not plant nameplate: e.g., Seagreen's AR3 contract covers roughly 450 MW of a ~1.1 GW plant. The sentence "5,454 MW of operational or commissioning offshore wind is running merchant" (abstract, §6.4) conflates the two — if anything the merchant plant capacity is larger. Say "5,454 MW of contracted CfD capacity, attached to operational or commissioning plants," which is both precise and strengthens the point.

**m7.** The capture-ratio baseline is the simple time-average of the hourly IMRP. The value-factor literature variously uses time-average and load/volume-weighted baselines; one sentence of sensitivity (does a demand-weighted baseline move the 2025 ratio materially?) would pre-empt the standard referee query.

**m8.** Keywords: seven listed; check the journal's maximum (typically six for Elsevier). "Renewable energy" is the weakest — cut it.

**m9.** Highlights: all five pass the 85-character limit (checked), but bullet 4 packs two facts ("repaid £346m net; 2025 support hit £2.64bn"); consider splitting emphasis. The set is otherwise good — the AR3 bullet should move up to position 1 or 2 if the reframing (M1) is adopted.

**m10.** References: the G3-blocking fixes from the verification report appear to have been applied ([47] now carries the 77–92 % finding; the Modo title and the [19]/[20] wording are corrected) — good. Before submission: re-check [13] (arXiv 2026) and [47] (R&R at JAERE) for published versions; correct [39] to "n.d./c.2020" if not already finalised; add the arXiv DOI to [13].

**m11.** §7.4 "Summary for practitioners" is an unusual heading for this journal; the content is good — retitle ("Implications for credit analysis") or fold its final two sentences into the conclusion.

**m12.** H1-2026 partial-year results (solar net payer, AR4 −£18.39) are given near-headline prominence in the abstract and §6.3. They are legitimately interesting but six months of data; keep them, but keep the "partial" flag attached at every mention in the abstract (currently the abstract's "−£9.7 m" carries no partial-year marker — the year "2026" alone does not signal it to a reader in 2027).

---

## 8. Presentation

- **Abstract:** over-long (~300 words), data-inventory-led; see M1.
- **Highlights:** compliant and informative; reorder per M1.
- **Figures:** technically clean, 300 dpi, colour-blind-safe, honest partial-year markers — above average. Fixes per m3–m5. The missing figure is the AR3 timeline (see §5) — it would be the paper's signature exhibit.
- **Visual abstract:** well-constructed three-panel; fix the 9–11 %/8–12 % inconsistency (m2). Note the visual abstract tells the *capture-ratio* story, not the AR3 story — if the reframing is adopted, panel 3 should arguably become the activation anomaly.
- **Length and structure:** ~8,100 words is comfortable. Sections 3–5 (institutional/data/methods) are disciplined and appropriately sized. The imbalance is §7 (see M3). Tables are excellent; Table A2 should be promoted to the main text — it is the paper's most citable object and it is in the appendix.
- **Writing:** generally strong, occasionally over-dense ("a revealed option value of delay" in the abstract; several 60-word sentences in §6.4). The audit-and-reproducibility apparatus (§4, §5, Data availability) is a model.

---

## 9. Fit

Energy Economics is defensible **if and only if** M1–M4 are addressed: the journal has published the paper's entire reference frame (Hirth; López Prol; Brown & Reichenberg; Stiewe; Steffen ×2; Veenstra & Mulder; Fabra), and a realized, contract-grade record of a national two-sided CfD portfolio with an option-exercise finding belongs here. If the author prefers not to add the quantitative strengthening (M3/M4), the paper as it stands — institutionally rich, descriptive, design-focused — is a strong **Energy Policy** submission and would likely sail through there with only the retitle and repositioning. Utilities Policy and The Electricity Journal would take it readily but would waste the data work. The Energy Journal is a worse fit than either (it would want the structural model this paper deliberately avoids). My advice: do the revision properly and stay at Energy Economics; the AR3 finding deserves the wider readership.

---

## 10. Recommendation

**Major revision.**

**Desk rejection: No** — I would send this to referees on the strength of the data infrastructure and the AR3 finding. But I want to be explicit: in its current framing ("Credit Risk" in the title, a data-inventory abstract, the novel finding buried as question four of four, and the credit analysis self-described as not computed), this manuscript is at genuine risk of desk rejection from this journal, and the revision should be executed as if the desk decision depended on the first 200 words — because it does.

Major points: 6 (M1–M6). Minor points: 12 (m1–m12).
