# Referee 3 report — Energy Economics (editor's-eye review)

**Manuscript:** "Green Redlining or Rural Reality? Energy Performance, Deprivation, and the Geography of Mortgage Credit in England and Wales" (~8,700 words, G3 draft)

**Referee:** Referee 3, acting with an editor's eye (desk-screening + citability focus)

**Date:** 2026-07-16

**Recommendation: MAJOR REVISION. Desk-reject: NO — narrowly.** I would send this out, but I want to be explicit that the submitted version carries three desk-level vulnerabilities (§1 below), any one of which a colder editor would use to kill it in ten minutes. Two of them are fixable by rewriting; one requires new estimation. The underlying assets — the EPC-composition × mortgage-credit join and the first event study of the 21 January 2026 announcement — are real and worth publishing somewhere. Whether that somewhere is *Energy Economics* is a live question (§8).

---

## 1. Desk-reject risk: the concrete triggers

I screened this the way I screen everything in my pile: title, abstract, first claim I can check in under a minute, data statement. Here is what that screen finds.

**Trigger 1 — the "first" claim fails a one-search check.** The abstract says "the first national, fully open-data mapping of EPCs, deprivation, mortgage lending, transactions, and possessions", and §1 escalates: "the three required components (the geography of the low-rated stock, the geography of mortgage credit, and the market response to efficiency mandates) **have never been joined in one open dataset**." Two of those three components are individually well-mapped in existing work, one of them in an annual *official statistical release* (ONS, "Energy efficiency of housing in England and Wales") that any handling editor at this journal knows exists. See §2. An editor who finds the ONS release — thirty seconds on gov.uk — stops reading. Your sister papers in this programme have already died exactly this death. The claim must be narrowed to the one join that is actually new before this goes anywhere near a submission system.

**Trigger 2 — the title.** A question title on a hot-button term, where the paper's answer is "neither, quite." Plus: the title says "England and Wales" while every core regression is England-only (N = 296); Wales contributes a 22-LA rank correlation of 0.089 and nothing else. See §5.

**Trigger 3 — the data statement.** The key credit variable (i) ends 2021Q4, (ii) belongs to a discontinued series, and (iii) carries "reuse terms pending written confirmation" in the manuscript's own attribution block. Elsevier's data policy requires authors to *have* the rights, not to be awaiting them. As written this is not submittable. See §6.

None of these is fatal to the research. All three are fatal to the current text. My desk decision is "send out" only because the audit trail (bit-identical reproduction, six-way denominator suite, symmetric pre-trend reporting) signals a paper that will survive revision — that discipline is genuinely above the bar for what crosses my desk.

---

## 2. Novelty — I searched, hard. Three closest prior works and the delta

The instruction to this programme after four demolished novelty claims was to check before claiming. I checked. The news is mixed: the paper's *composite* is new; two of its four headline "facts" are not, and the framing currently rests on the two that are not.

### The three closest works

**(1) Buyuklieva, Oléron-Evans, Bailey & Dennett (2024), "Variations in domestic energy efficiency by property, neighbourhood and local authority type: where are the largest challenges for the net-zero transition of the UK's residential stock?", *Frontiers in Sustainability* 5:1329034** (journal version of the 2023 GISRUK paper, arXiv:2302.09628). Peer-reviewed. ~14 million property-level EPCs, 2008–2022, England and Wales, multilevel models partitioning energy-efficiency variance across property, neighbourhood, and local-authority scales, with deprivation geodemographics and rural–urban classification. Its findings: conditional on stock characteristics, *more deprived neighbourhoods have higher energy efficiency*; rural residents occupy leakier homes; LA-level variance is small (~2%). **This is the manuscript's Fact 1 and Fact 2 — the entire "Rural Reality" half of the title — already in the peer-reviewed literature, at finer resolution (property-level, multilevel) than this paper's LA aggregates, and it is uncited.** This is precisely the failure mode that sank your sister papers.

**(2) Rae (2015), "The illusion of transparency: the geography of mortgage lending in Great Britain", *Journal of European Real Estate Research* 8(2), 172–188.** Uses **the same CML/UK Finance postcode-sector lending dataset** this paper uses, from its first (December 2013) release: maps the national geography of outstanding mortgage debt, documents lender-level spatial specialisation, and **correlates lending with socio-economic composition (NS-SeC)** — explicitly framing the supply-side-only caveat this manuscript repeats in §6.2. There is a companion working paper on London. Uncited. The manuscript's implicit claim that the geography of this dataset is virgin territory is false; the sentence "the geography of mortgage credit... [has] never been joined" survives only in the narrow sense that Rae did not have EPCs.

**(3) Fuerst, Huang & Sheppard (2025), "The impact of minimum energy efficiency standards on the private rental market", *Energy Policy* (in press, S0301421525005464; final ms dated Dec 2025).** Peer-reviewed. 520,000+ rental listings linked to seven million sales records; EPC-index DiD **plus a sharp RDD at the F/G boundary**; finds no rent effects of MEES, no D/E spillovers, and — directly on this paper's territory — **"a slight increase in PRS property sales relative to other housing tenures following the implementation of MEES."** That is the same quantity margin as this manuscript's MEES transactions DiD (+2.7%, descriptive) and the same landlord-exit mechanism the manuscript invokes to interpret the 2026 announcement response (§7.2: "the margin of adjustment is sale or withdrawal"). Uncited. A property-level, peer-reviewed, better-identified paper on the MEES quantity margin makes this paper's failed LA-level MEES DiD close to redundant (see §4).

**Also material, cite them:** ONS, *Energy efficiency of housing in England and Wales* (annual; LA-level median EPC, urban/larger-rural/smaller-rural splits — smaller rural median 59 vs urban 68 in England: the rural fact, in official statistics); Bank of England Staff Working Paper No. 1,167 (Jan 2026), "Product innovation in the UK mortgage market: the case of green mortgages" — EPCs matched to originations, showing EPC became *pricing-relevant in 2018* with green discounts to 15bp by 2022, which is the natural companion to this paper's finding that the lending pre-path was already declining pre-2018 (§6.3) and must be engaged there; DESNZ sub-regional fuel-poverty statistics (the LILEE indicator is literally an official annual joint mapping of low income × low energy efficiency at LSOA level, i.e. the state already publishes a deprivation × inefficiency joint distribution); Wilson & Kearns / CaCHE and the London-scale "Inequitable efficiency" paper (*Energy Policy* 2025, S0301421525005646) for the sociodemographic-EPC strand.

### Novelty verdict

**What is genuinely new (and worth having):**
- The **join of area EPC composition to the UK Finance lending geography, conditional on deprivation** — the credit-quantity gradient (Table 2). Nobody has put the CML/UK Finance postcode data against the EPC live tables. Rae had lending × socio-economics without EPCs; Buyuklieva et al. had EPCs × deprivation × rurality without credit; Guin et al./BoE have EPC × credit at loan level without geography. The tri-variate area-level join is this paper's property.
- The **first event-study estimates for the 21 January 2026 announcement.** I found no prior paper. First-mover on the decade's reference policy event is a real, citable asset.
- The **denominator-discipline apparatus** for the EPC live tables (certificates-not-dwellings, six-way suite) has genuine practical value for everyone who will use D1/EB1 after the 2026 announcement.

**What is not new:** the deprivation gradient in EPC stock (modest) and the rural concentration of the F/G tail. Both exist in peer-reviewed work (Buyuklieva et al. 2024) and official statistics (ONS EEH). Facts 1 and 2 are *confirmatory replications at coarser resolution*, and the manuscript must say so. The paper's title, abstract opener, and "contribution 1" currently rest on the two non-novel facts. Invert the structure: the credit gradient and the announcement study are the paper; the stock map is scene-setting that corroborates ONS/Buyuklieva.

**Required (M1):** cite all of the above; delete "have never been joined in one open dataset" and "has not previously existed"; rewrite abstract, §1 contribution paragraph, and Highlight 1 around the two genuine deltas. Add an explicit "relative to Buyuklieva et al. and the ONS release, our contribution is the credit margin" sentence in §2.4.

---

## 3. MAJOR — the headline credit-quantity gradient is under-specified, and the paper's own Fact 2 supplies the confounder (M2)

Equation (2) is `log(lending per certificate) ~ z(D-share) + z(IMD)`. Two regressors. The six-specification suite in Table 2 varies **only the denominator**; every specification has the same two-variable conditioning set. For the fact the paper calls "the robust distributional fact" and prices at 12–18%, this is not enough, and the paper has already told us why: **§6.1 demonstrates that low-rated stock loads on rurality (corr = 0.68, R² = 0.49) — and rurality is absent from equation (2).**

Walk the obvious alternative: rural areas have older detached stock (D/E/F-rated), older owners, and — first-order for the *outstanding-stock* numerator — **high outright-ownership rates**. An LA where half the owners hold no mortgage mechanically shows less outstanding lending per certificate, at any level of deprivation, with zero lender behaviour anywhere in the story. The same goes for price levels, tenure mix (PRS share), and transaction frequency. All of these are open data (Census 2021 tenure by LA including owned-outright share; PPD median prices, already in the pipeline; dwelling-age profiles in the EPC tables themselves). The manuscript concedes the point in words (§6.2 "cannot distinguish lender behaviour from demand composition, tenure mix, price levels, or transaction frequency") but does not run the regressions that words gesture at, despite having every variable to hand.

**Required:** re-estimate Table 2 adding, at minimum: z(rural share), log median price, owned-outright share, PRS share (and preferably an age-of-stock control). Report whether the D-share coefficient survives. If β_D collapses toward zero once rurality/tenure enter, the paper's central fact is a rediscovery of "rural pensioners own their homes outright" and the paper must be reframed again; if it survives at, say, −0.05 to −0.10, that is a *stronger and more citable* fact than the current −0.14, because it will have beaten its obvious alternatives. Either way the current Table 2 cannot be the headline. Secondary: the possessions regression uses z(F/G) while the credit regression uses z(D-share) — justify the switch or show both.

---

## 4. MAJOR — the 2026 announcement study: bundling, PRS-share heterogeneity, and an anticipation asymmetry (M3)

This is the paper's timeliest and most citable element, and I want it to survive. Three problems, in descending order.

**(a) The treatment is the bundle, not the mandate.** 21 January 2026 was not just the EPC-C-by-2030 PRS mandate: the same-day Warm Homes Plan is a ~£15bn package including up to £1.7bn of low/zero-interest retrofit consumer loans and grant programmes aimed precisely at low-EPC housing. `z(D-share)` therefore measures exposure to the *entire package* — mandate cost + subsidy windfall. A positive transactions/price response in high-D areas is at least as consistent with capitalised subsidy expectations as with landlord exit ahead of the mandate. The manuscript's §7.2 interpretation ("the margin of adjustment is sale or withdrawal... consistent with this margin beginning to move first") silently attributes the response to the mandate alone. Required: state the bundling explicitly in §6.4 and §7.3, and let the design do what it can —

**(b) — which means the PRS-share interaction belongs in this paper, not in "natural extensions."** The mandate binds only privately rented stock; the subsidy programmes are tenure-broad. `z(D-share) × PRS share` (Census 2021, open data, already at LA level) is the sharpest available discriminator between the two stories and the single most obvious referee demand. §7.3 explicitly lists heterogeneity by PRS share as a future extension. No. Four months of post data is thin for a triple-difference, and it may be underpowered — then *report it as underpowered*. Deferring the one test that identifies your interpretation, in a paper this proud of its claim discipline, reads badly. (The same critique applies in miniature to the MEES design: treatment is the F/G share of *all* certificates, not PRS F/G share.)

**(c) The anticipation asymmetry.** §6.3 (correctly) invokes anticipation to disqualify the MEES 2018 estimates: the 2015 Regulations pre-announced the deadline three years out, and "anticipation is observationally equivalent to a pre-trend." §6.4 then calls the 2026 announcement "effectively unanticipated in its final form." But EPC C for the PRS was consulted on in **December 2020** (proposing 2025/2028 dates), was re-consulted in 2025 (the very consultation whose response this is — the manuscript cites it as [1]), and was trailed in the press for months. What was news on 21 January was the *resolution* — the confirmed date, the £10,000 cap, the PVA — not the direction. A referee who has just been told anticipation kills the MEES design will ask why the identical logic leaves the 2026 design "clean," especially with those two significant negative pre-coefficients sitting in Table A3 (2025-02, 2025-06). Required: reframe the event as uncertainty-resolution, note what the anticipation logic implies (pre-announcement drift would bias the post estimate *toward zero* if high-D areas were already adjusting, or away, depending on the margin), and apply the §6.3 standard symmetrically — including a joint pre-period test for the 2026 design, which the paper conspicuously reports for MEES but not here.

**On timeliness vs fragility (the editor's question):** the four-month window is publishable *as framed* — "first, short-window reading... to be re-estimated as registrations complete" is the right posture, and the mechanical re-run design is a virtue. But be aware of the review clock: by the time this returns from first-round review there will be 10–12 months of post data, and I (or any referee) will require the updated estimates in the revision. Build that into the plan now; a revision that arrives still holding February–May 2026 will look like the estimate didn't survive the update. Timeliness is worth the fragility only if you submit immediately and update on demand.

---

## 5. MAJOR — the title, and what the question-title strategy costs (M5)

"Green Redlining or Rural Reality?" fails on four counts:

1. **The paper answers "neither, quite."** Redlining: not supported. Rural reality: yes for the F/G tail, but that is confirmatory of ONS/Buyuklieva (§2 above), and the D-or-below mass — the stock the 2030 mandate actually binds — is *pervasive*, not rural (53–57% everywhere). A question title whose two alternatives are respectively rejected and unoriginal is not framing; it is a promissory note the paper doesn't redeem.
2. **"Redlining" imports the US race-based, intent-laden analogy that §7.1 itself disavows** ("the historical analogy to mapped, categorical credit exclusion is not supported"). Leading with a charge you then withdraw buys clicks at the price of trust, and this journal's readership prices that correctly. It also positions the paper to be cited as "the green redlining paper" by advocacy literature on both sides, for a claim it does not make — bad citations, not good ones.
3. **"England and Wales"** — every substantive regression is England (N = 296); Wales appears as a 22-LA Spearman ρ = 0.089 aside. Either do Wales (WIMD analysis, even if separately scaled) or take it out of the title.
4. A nuanced negative *can* absolutely be a contribution — I would welcome a well-titled one — but the title must sell what the paper delivers: the credit gradient and the mandate. Something in the register of: *"Energy performance and the geography of mortgage credit in England: open-data evidence ahead of the 2030 EPC mandate."* Declarative, honest, search-findable by the people who will need to cite the 2026 announcement estimates. **Retitle required, not suggested.**

To answer the editorial question directly: posing a question the paper answers "neither" is evasive here because the question is borrowed heat — the term "green redlining" appears with no citation to anyone actually making the claim (§1 says "the concern is known as" without a source). If no policymaker, regulator, or advocacy body is on record using the term about UK mortgage lending, the paper is knocking down a phantom; if they are, cite them and the framing becomes legitimate hypothesis-testing. Find the source or drop the term.

---

## 6. MAJOR — the UK Finance data: reuse terms and the 2021 endpoint (M4)

**Reuse:** the manuscript's own attribution block says reuse terms are "pending written confirmation," and BLOCKERS.md is franker still. I cannot recommend acceptance of a paper whose central variable carries unconfirmed reuse permission, and no editor will transmit one to production. The derived-aggregates-only position is a reasonable legal reading of a transparency-commitment publication with no licence statement — but *reasonable reading* is the author's risk assessment, not a permission. Required before submission, not before acceptance: written confirmation from UK Finance (or a documented good-faith refusal-to-answer plus the publisher's own sign-off). The audit's content-verification of the mirror (§2b, tie-out to £0.1bn) resolves *provenance*; it does not resolve *permission*. To the direct question "would you accept a paper whose key credit variable has unconfirmed reuse permission?" — no.

**The 2021Q4 endpoint:** a 2026 paper whose credit geography is a snapshot from five years earlier, from a discontinued series covering ~73% of balances, needs to argue its continued relevance explicitly rather than in passing. The honest argument is available and the paper half-makes it: the 2021Q4 cross-section is the *pre-mandate-era baseline* — the last open observation of the credit geography before green-mortgage proliferation and the 2026 announcement — and the discontinuation itself is a policy finding (the transparency commitment lapsed exactly when the transition made it valuable; §7.2's call to monitor "quantities, by area, in open data" lands harder if you say plainly that the data to do so no longer exists). Promote the discontinuation from a caveat to a named finding and policy recommendation. That converts the paper's biggest data weakness into one of its more quotable points.

---

## 7. The MEES event studies: does including a dead design help or hurt? (editorial view)

Both MEES designs fail their pre-trend tests (F = 8.4, 8.0; p < 10⁻⁹) and are reported as descriptive. The reporting is honest and the *lending pre-path* (Fig. 2b: smooth monotone relative decline in high-F/G areas from 2016, no break at either compliance date) is genuinely informative — it is the dynamic counterpart of the cross-sectional gradient and, read against BoE SWP 1,167 (EPC pricing-relevant from 2018), tells a coherent story of gradual reallocation preceding regulation.

But as staged, the paper walks the reader through two failed designs before reaching its one live one, which makes §6 read as a salvage operation. And Fuerst, Huang & Sheppard (2025) now occupy the MEES quantity margin with property-level data and an RDD; an LA-level continuous-treatment DiD that fails its pre-trends cannot compete and shouldn't pretend to. **Required:** compress §6.3 to roughly half its length; retain the lending pre-path as the centrepiece (retitle the subsection around it — "Credit was leaving low-EPC areas before the mandate"); move the MEES transactions estimates and Table A2 entirely to the appendix; engage Fuerst et al. explicitly ("consistent with the property-level evidence of increased PRS sales post-MEES"). A dead design, clearly labelled and cut to its one informative residue, helps credibility. A dead design given equal floor time with the live one hurts pacing and invites the referee arithmetic "two of three designs failed."

---

## 8. Fit: is this an Energy Economics paper?

Honest answer: it is closer to *Energy Policy* than to *Energy Economics* as currently constituted.

- **For EE:** the Ferentinos/Gibberd/Guin precedent (EE 120, 106555) shows the journal takes MEES papers; the credit-allocation question is economics; the event-study apparatus and the Callaway/Roth/Malani-Reif inference discipline speak EE's language.
- **Against EE:** the paper's core results are a descriptive base map, an associational cross-section with (currently) two controls, two failed DiDs, and a four-month event window. EE's revealed preference is for identification or structure; this paper's strength is policy-relevant measurement. The nearest intellectual neighbours (Fuerst et al. 2025; Petrov & Ryan; Roberts et al.) all sit in *Energy Policy*, and the paper's best sections (7.2 mandate design, the monitoring pipeline) are policy-design sections.

If M2 (control suite) leaves the credit gradient standing and M3 (PRS-share heterogeneity) sharpens the announcement result, an EE submission is defensible with the announcement study foregrounded. If either dilutes, go to *Energy Policy* first — it is the natural home, the closest priors are there, and a confirmatory-plus-credit-margin paper will be *welcomed* there rather than tolerated. *JBF* is not realistic (nothing identifies lender behaviour). *Journal of Housing Economics* or *Regional Studies* are viable thirds for the geography angle. Do not burn six months at EE to collect the transfer letter.

## 9. Citability: what actually gets cited, and is it foregrounded?

Three citable assets, in order:

1. **The 2026 announcement estimates.** Every subsequent paper on the 2030 mandate — and there will be many — must cite the first event study. This is the asset with a shelf-life monopoly, and it is currently buried as Fact 4 of 4 in the abstract and Section 6.4 of 6. Foreground it.
2. **The credit-quantity gradient** (if it survives M2) — quotable number, policy salience, the green-mortgage-design implication in §7.2 ("finance for D-to-C, not discounts for A/B") is the paper's best sentence and should be in the abstract.
3. **The certificates-not-dwellings apparatus** — workmanlike, citable by every future user of the D1/EB1 tables.

The rural finding is *not* the hook — it is ONS/Buyuklieva's finding, confirmed. A paper that leads with it will be cited once, in a literature review, as "see also." Restructure abstract and introduction: announcement response first, credit gradient second, base map as scene-setting third.

---

## 10. Itemised points

### MAJOR (5)

| # | Section | Requirement |
|---|---|---|
| M1 | Abstract, §1, §2, Highlights | Novelty overclaim with four uncited priors (Buyuklieva et al. 2024; Rae 2015; Fuerst, Huang & Sheppard 2025; ONS EEH; plus BoE SWP 1,167). Delete "never been joined"/"has not previously existed"; cite all; rewrite contribution around (i) the EPC×credit×deprivation join and (ii) the 2026 event study. |
| M2 | §5 eq. (2), §6.2, Table 2 | Credit gradient conditioned on IMD only; add z(rural), log median price, owned-outright share, PRS share, stock-age controls (all open data); report whether the 12–18% band survives. Reconcile F/G vs D-share treatment choice across the possessions and credit regressions. |
| M3 | §6.4, §7.2–7.3 | Announcement study: (a) disclose mandate+subsidy bundling and stop attributing the response to the mandate alone; (b) estimate the D-share × PRS-share interaction now (report even if underpowered); (c) apply the anticipation logic symmetrically (Dec 2020 + 2025 consultations pre-announced EPC C; add a joint pre-period test for the 2026 design); (d) commit to re-estimation with completed registrations at revision. |
| M4 | §4, Data availability | UK Finance reuse permission must be resolved in writing before submission; additionally, promote the series discontinuation from caveat to named finding/policy recommendation, and argue the 2021Q4 baseline's relevance explicitly. |
| M5 | Title, §1, §7.1 | Retitle: declarative, drop the unanswered question, drop or source the "green redlining" term (currently cited to no one), fix "England and Wales" vs England-only analysis. Restructure abstract to lead with the announcement study and credit gradient. |

### MINOR (8)

1. §6.4 text says effects "below roughly 2%" undetectable; Fig. 3 caption says "2–4%". Reconcile.
2. Fig. 2 caption/window (2016Q1–) vs §5 estimation window (2015Q1–): state clearly which quarters enter the event-study dummies vs the pooled DiD; the "eight pre-2018Q1 interactions" needs to be checkable against the figure.
3. §6.3: compress; move MEES transactions DiD + Table A2 wholly to appendix; retitle the subsection around the lending pre-path (per §7 above).
4. §2.4: cite the DESNZ sub-regional fuel-poverty (LILEE) statistics — the state already publishes a low-income × low-efficiency joint indicator at LSOA; explain what your map adds (credit).
5. §6.2/§A4: possessions regression is a single 2019 cross-section; justify the year (pre-COVID) and show at least one alternative year.
6. Wales: either add a real WIMD-based analysis or remove Wales from title and trim §6.1's Wales paragraph to a footnote.
7. §1/[3]: "four in 2019 to more than ninety" green mortgages — also cite the peer-reviewed green-mortgage market literature now available (BoE SWP 1,167; the DESNZ Green Home Finance market review 2023) rather than the GFI directory alone.
8. Reference list: the verification report's three fixes appear to have landed ([4] Moktan swap, [34] DOI, [14] HUD URL) — confirm the in-text §2.2 attribution matches [4]'s three authors everywhere (§1 "the Bank of England has documented" is fine).

---

## 11. Summary for the editor

Reproducible, unusually honest in its uncertainty reporting, and sitting on two genuinely novel assets (the EPC×credit join; the first 21-Jan-2026 event study). But the submitted framing leads with its two *non*-novel facts under an overclaimed "first" and a question title it answers "neither," its headline regression omits the confounder its own Section 6.1 discovered, and its key variable carries unresolved reuse permission. Major revision. Desk-reject: no — narrowly, and only because the revision path is clearly executable. If the credit gradient does not survive the M2 controls, resubmit the announcement study to Energy Policy as a shorter paper and let the base map be what it is: a good appendix.
