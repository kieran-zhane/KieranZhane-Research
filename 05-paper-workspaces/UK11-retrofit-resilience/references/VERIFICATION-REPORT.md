# UK-11 Reference Verification Report — independent G3 gate pass

**Paper:** UK11-retrofit-resilience — *Retrofitting the Metric: What Britain's Energy-Efficiency Subsidies Do — and Don't — Change*
**Manuscript audited:** `manuscript/MANUSCRIPT.md` (50 references, superscript `[n]`, order of appearance)
**Agent:** dedicated reference-verification agent (independent pass; the author's `references/verified.csv` was **not** relied upon — every reference was re-resolved from scratch)
**Date:** 16 July 2026
**Protocol:** `05-paper-workspaces/PAPER-PROTOCOL.md` §Research integrity 3, §Agent assignment policy

---

## Verdict

> ## **FIXES REQUIRED** — G3 not passed
>
> 2 MISMATCH · 7 CLAIM-GAP · 2 UPGRADE-PROPOSED · 39 OK
>
> No fabricated or non-existent references. All 29 DOIs resolve with exactly matching metadata; all 21 non-DOI URLs resolve HTTP 200. Formatting and numbering are clean. The blockers are **two factual errors against cited government sources** (the Warm Homes Plan headline figure and the NAO report number), **one claim the cited methodology document actively contradicts** ([41]), and **a peer-reviewed replacement now available for the paper's key working paper** ([10], mandatory under the standing upgrade policy).
>
> Fixes are surgical: 9 edits to `MANUSCRIPT.md`, none touching a computed result, a table, or a figure. No renumbering is required if the prescribed wordings are used.

### Counts by category

| Verdict | Count | References |
|---|---:|---|
| **OK** | 39 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 29, 31, 32, 33, 34, 35, 36, 37, 38, 43, 44, 45, 46, 47, 48, 49 |
| **MISMATCH** | 2 | 40, 42 |
| **CLAIM-GAP** | 7 | 11, 26, 27, 28, 30, 39, 41 |
| **UPGRADE-PROPOSED** | 2 | 10, 50 |

---

## 1. Per-reference verdict table

Method key: `CR` = Crossref REST API (title/authors/venue/volume/pages/year re-fetched); `URL` = live resolution (HTTP status + title/`og:title`); `PDF` = source PDF downloaded and text-searched; `OA` = OpenAlex; `RePEc` = EconPapers/IDEAS abstract.

| # | Short cite | Existence & accuracy | Claim-support | Verdict |
|---:|---|---|---|---|
| 1 | Boardman 1991, *Fuel Poverty* | Book, no DOI. Internet Archive copy resolves 200; title/author confirmed | Origin of the fuel-poverty concept; efficiency as durable remedy | **OK** |
| 2 | Hills 2012, CASE Report 72 | `PDF` 237pp: "Getting the measure of fuel poverty", "CASE report 72", "John Hills", "Low Income High Costs" all present | LIHC replaced the 10% indicator; re-drew the fuel-poor population | **OK** — *upgrade check: strongest available. Primary review document; no peer-reviewed equivalent exists for the review itself. Keep.* |
| 3 | DESNZ 2026 FP Methodology Handbook | `PDF` 113pp, title block exact: "Fuel Poverty Methodology Handbook (Low Income Low Energy Efficiency) 26 March 2026" | LILEE defined exactly as claimed: "FPEER … of band D or below" + "residual household income would be below the official poverty line if they were to spend their modelled energy costs" + "Household income (after housing costs)". Manuscript's "below Band C" ≡ handbook's "band D or below" | **OK** |
| 4 | SI 2014/3220 | `URL` 200, title matches | "Band C", "31st December 2030", "Fuel Poverty Energy Efficiency Rating" all confirmed in the instrument | **OK** |
| 5 | BEIS 2021, *Sustainable Warmth* | `URL` 200. `og:title` = "**[Withdrawn]** Sustainable warmth: protecting vulnerable households in England" | 2021 strategy; adopted LILEE | **OK** — *minor: gov.uk marks the page withdrawn/superseded. Cited as the historical strategy, which is correct; adding "(withdrawn)" to the entry is optional housekeeping.* |
| 6 | Rosenow 2012, *Energy Policy* 49, 373–382 | `CR` exact | GB supplier-obligation history since the 1990s | **OK** |
| 7 | Goodhart 1984 | `CR` exact; book-chapter, *Monetary Theory and Practice*, pp. 91–121 | Goodhart's law | **OK** — *optional: add pp. 91–121.* |
| 8 | Campbell 1979, *Eval. & Prog. Planning* 2(1), 67–90 | `CR` exact | Campbell's law | **OK** |
| 9 | Strathern 1997, *European Review* 5(3), 305–321 | `CR` exact | "measure becomes a target" formulation | **OK** |
| 10 | Guin & Korhonen 2020, BoE SWP 852 | `URL` 200; "Staff Working Paper No. 852", "Published on 31 January 2020", authors confirmed | Claim itself is exactly supported by the abstract | **UPGRADE-PROPOSED** — *peer-reviewed version now exists; see §3.1. Mandatory under protocol §3.* |
| 11 | Callaway & Sant'Anna 2021, *J. Econometrics* 225(2), 200–230 | `CR` exact | Group-time ATT estimator — correctly attributed at §2.4 L65 and §5 L114 | **CLAIM-GAP** — *§1 L39 only: bundled into the negative-weights claim, which is not CS's result. See §2.7.* |
| 12 | Goodman-Bacon 2021, *J. Econometrics* 225(2), 254–277 | `CR` exact | 2×2 decomposition under staggered timing — correctly attributed throughout | **OK** |
| 13 | de Chaisemartin & D'Haultfœuille 2020, *AER* 110(9), 2964–2996 | `CR` exact | Negative weights under heterogeneous effects. Abstract: "weights that may be negative" — exact | **OK** |
| 14 | Moore 2012, *Energy Policy* 49, 19–26 | `CR` exact | `RePEc` abstract: "the size of the problem depends on the definition and chosen threshold"; "income composition and thresholds also govern the distribution of the target populations" — supports "different headcounts *and profiles*" precisely | **OK** |
| 15 | Thomson et al. 2017, *Indoor & Built Env.* 26(7), 879–901 | `CR` exact | `OA` abstract: energy poverty "temporally and spatially dynamic"; "lack of consensus on how [it] should be conceptualised and measured" | **OK** |
| 16 | Bouzarovski & Petrova 2015, *ERSS* 10, 31–40 | `CR` exact | `OA` abstract: integrated framework; deprivation broader than any single indicator | **OK** |
| 17 | Middlemiss 2017, *Critical Social Policy* 37(3), 425–443 | `CR` exact | `CR` abstract: "a new definition ('Low income, high costs')… resulting in energy efficiency measures being prioritised as the appropriate solution"; "this new politics is symbolic". Supports "reframed the problem" and "redirecting attention" | **OK** — *soft note: "shrinking its apparent scale" is not in the abstract (it is well documented that LIHC cut the headcount, and the paper's body covers it). Verify the page or drop the clause.* |
| 18 | Robinson et al. 2018, *ERSS* 36, 79–93 | `CR` exact | `OA` abstract: "the effect of a change in indicator upon the spatial distribution"; "implications for the targeting of limited alleviation resources" — supports the claim verbatim | **OK** |
| 19 | Deller et al. 2021, *Energy Economics* 103, 105551 | `CR` exact | `RePEc` abstract: "three commonly used indicators… can imply very different targeting policies"; older households "more likely… identified as energy poor when using expenditure-based indicators, but… less likely to self-identify as unable to afford adequate warmth" — supports weak overlap *and* the administrative-vs-experienced gap | **OK** |
| 20 | Liddell & Morris 2010, *Energy Policy* 38(6), 2987–2997 | `CR` exact | Health harms of fuel poverty | **OK** |
| 21 | Hernández 2016, *Soc. Sci. & Med.* 167, 1–10 | `CR` exact | Energy insecurity as lived material/social condition | **OK** |
| 22 | Bhattacharya et al. 2003, *AJPH* 93(7), 1149–1154 | `CR` exact | Heat-or-eat under cold shocks (US) | **OK** |
| 23 | Beatty et al. 2014, *JRSS A* 177(1), 281–294 | `CR` exact | `OA` abstract: "reductions in food expenditure are considerably larger in poorer households" | **OK** |
| 24 | Fowlie et al. 2018, *QJE* 133(3), 1597–1644 | `CR` exact | `OA` abstract: "the model-projected savings are more than three times the actual savings" — supports "well below engineering projections" exactly | **OK** — *see §2.5 for a framing note on the sentence that follows.* |
| 25 | Allcott & Greenstone 2012, *JEP* 26(1), 3–28 | `CR` exact | Energy-efficiency gap framing | **OK** |
| 26 | Sorrell et al. 2009, *Energy Policy* 37(4), 1356–1371 | `CR` exact | Abstract concludes direct rebound "should generally be **less than 30%**" — a ceiling, not a "substantial fraction" | **CLAIM-GAP** — see §2.4 |
| 27 | Hong et al. 2006, *Energy & Buildings* 38(10), 1171–1181 | `CR` exact | Abstract supports "indoor temperatures rose"; does **not** establish "far smaller than predicted" | **CLAIM-GAP** — see §2.3 |
| 28 | Webber et al. 2015, *Energy Policy* 84, 35–43 | `CR` exact | Abstract **contradicts** "modest": impacts "higher than predicted", rebound "lower than has often been assumed" | **CLAIM-GAP** — see §2.2 |
| 29 | Adan & Fuerst 2016, *Energy Efficiency* 9, 1207–1219 | `CR` exact (vol 9, issue 5) | `OA` abstract: −10.5% gas from CWI; −13.3% for bundles; heterogeneous by measure — supports "modest, positive, heterogeneous" | **OK** |
| 30 | Sovacool 2015, *Energy* 93, 361–371 | `CR` exact (vol 93 P1) | Abstract is a **broadly favourable** assessment of Warm Front; does not emphasise design instability | **CLAIM-GAP** — see §2.2 |
| 31 | Rosenow & Eyre 2016, *ERSS* 21, 141–144 | `CR` exact | `S2` abstract: "dramatic policy failure"; analyses "the reasons for the failure" — fully supports the Green Deal half | **OK** |
| 32 | Kaza et al. 2014, *Cityscape* 16(1), 279–298 | `OA` biblio confirms vol 16, issue 1, first page 279; authors Kaza; Quercia; Tian. HUD PDF resolves 200. **No DOI exists** for this article — stable HUD URL is correct | Abstract: "default and prepayment risks are significantly lower in such certified homes" — supports "substantially lower default odds" | **OK** — *upgrade check: strongest available. Cityscape (HUD) is the canonical US reference for this claim; the Kaza et al. 2016 Housing Policy Debate paper is about **location** efficiency, not dwelling efficiency, so it is not a substitute. Keep.* |
| 33 | Billio et al. 2022, *JREFE* 65, 419–450 | `CR` exact (vol 65, issue 3) | `CR` abstract: "building energy efficiency is associated with a lower probability of mortgage default" (Dutch) | **OK** |
| 34 | Callaway, Goodman-Bacon & Sant'Anna 2024, NBER WP 32117 | `CR` exact; type `report` | Continuous-dose DiD needs stronger assumptions | **OK** — *upgrade check performed: **no peer-reviewed version exists.** Crossref + OpenAlex return only NBER WP 32117, SSRN 4716682, and arXiv 2107.02637. The two AEA P&P 2024 items (`10.1257/pandp.20241047`, `…20241049`) are separate short companion papers, not this paper. Correctly cited as a working paper. Keep.* |
| 35 | Roth 2022, *AER: Insights* 4(3), 305–322 | `CR` exact | `CR` abstract: "conventional pre-trends tests may have low power"; pretesting "can distort estimation and inference" — supports all three uses (L65, L116, L233) | **OK** |
| 36 | SI 2018/1183 | `URL` 200, title exact | Explanatory note confirms the home-heating cost reduction obligation and the period "to 31st March 2022" | **OK** |
| 37 | SI 2022/875 | `URL` 200, title exact | "band D premises", "band E, F and G", whole-house provisions confirmed | **OK** |
| 38 | BEIS 2022, ECO4 Government Response | `PDF` 122pp, title block exact | All four claims confirmed verbatim: "**£1 billion per annum**"; "up to **50%** of the obligation target to be met under the reformed **ECO4 Flex**"; "band **D-G** homes"; "**whole house** assessment" + "minimum requirement (MR)" | **OK** |
| 39 | Ofgem, GBIS scheme page | `URL` 200, title exact | Page supports "single insulation measures" and "complements ECO4"; does **not** state "£1 billion" (zero hits) and gives the end date as **April 2026**, not March | **CLAIM-GAP** — see §2.6 |
| 40 | NAO 2021, Green Homes Grant | `URL` 200, title exact. **PDF cover reads "SESSION 2021-22 · 8 SEPTEMBER 2021 · HC 302"** | "far below plan" supported (expected "up to 600,000 households"; delivered "an expected 47,500 homes") | **MISMATCH** — see §2.1 |
| 41 | DESNZ 2026, sub-regional FP methodology | `PDF` 6pp resolves; document's own title block: "Sub-Regional Fuel Poverty in England, 2026 (2024 data) Methodology Document, 14 May 2026" | Small-area/model/regional-constraint claim **supported**; the "dwelling-stock inputs the programme changes" claim is **contradicted** by the predictor list | **CLAIM-GAP** — see §2.1 (the substantive one) |
| 42 | DESNZ 2026, Warm Homes Plan | `URL` 200; `og:title` "Warm Homes Plan"; publication date 21 January 2026 confirmed | **PDF (152pp) states £15 billion, not £13.2 billion.** "13.2" appears **zero** times in the full document | **MISMATCH** — see §2.1 |
| 43 | DESNZ HEE detailed reports | `URL` 200; `og:title` "Household Energy Efficiency Statistics" | Treatment data source; OGL v3.0 | **OK** |
| 44 | DESNZ sub-regional FP data 2026 | `URL` 200; `og:title` "Sub-regional fuel poverty data 2026 (2024 data)" — exact | Outcome data source | **OK** |
| 45 | MoJ possession statistics Q1 2026 | `URL` 200; `og:title` "Mortgage and landlord possession statistics: January to March 2026" — exact | Hardship outcome data | **OK** |
| 46 | MHCLG IMD 2019 | `URL` 200; `og:title` "English indices of deprivation 2019" | Deprivation control | **OK** |
| 47 | ONS Census 2021 TS041 (Nomis) | `URL` 200; title "TS041 - Number of Households - Nomis" | Household denominator | **OK** |
| 48 | BEIS 2022, GHG voucher release | `URL` 200; `og:title` "**Green Homes Grant voucher release, October 2022**" | GHG voucher measures by LA | **OK** — *minor: manuscript renders the title as "Green Homes Grant Voucher Scheme statistics: October 2022 (final release)". Align to the published title.* |
| 49 | Robinson 1950, *ASR* 15(3), 351–357 | `CR` exact (Crossref lists first page 351 only; 351–357 is the correct full range) | Ecological-inference caveat | **OK** |
| 50 | Understanding Society, UKDS SN 6614 | `URL` 200 | Companion study data source | **UPGRADE-PROPOSED** — citable DOI exists; see §3.2 |

---

## 2. Required fixes

### 2.1 Blocking — factual errors and an unsupported attribution

---

**FIX 1 — [42] Warm Homes Plan: the headline figure is wrong (£13.2bn → £15bn). MISMATCH.**

The manuscript states £13.2 billion in **two** places. The published Warm Homes Plan (the cited source, downloaded and searched in full — 152 pages) states **£15 billion**. The string "13.2" does not occur anywhere in the document.

Source text: *"The Warm Homes Plan will deliver **£15 billion** of public investment to upgrade **up to 5 million homes** and lift up to a million families out of fuel poverty by 2030."* Also: *"the government will invest £15 billion over this Parliament"*; *"Our £15 billion package, including an additional £1.5 billion announced at the Budget"*.

(£13.2bn was the pre-publication commitment figure carried in earlier reporting; the plan as published supersedes it. Because the sentence cites [42], the number must match [42].)

- **L73** — replace:
  > commits £13.2 billion to upgrade around five million homes by 2030, with capital grants for low-income households and loans for others [42]

  with:
  > commits £15 billion to upgrade up to five million homes by 2030 — and to lift up to a million families out of fuel poverty — with capital grants for low-income households and loans for others [42]

- **L237** — replace:
  > the Warm Homes Plan commits £13.2 billion to upgrade around five million homes by 2030 [42]

  with:
  > the Warm Homes Plan commits £15 billion to upgrade up to five million homes by 2030 [42]

*Optional strengthening, fully supported by the plan:* the £15bn breaks down as "£5 billion for low-income schemes · £2 billion for consumer loans · £2.7 billion for the Boiler Upgrade Scheme · £1.1 billion for Heat Networks", with "£4.4 billion in direct capital grants". The plan's own fuel-poverty target ("lift up to a million families out of fuel poverty by 2030") is a gift to §7.3's argument — it is a LILEE-scored target, exactly the point the paper makes.

---

**FIX 2 — [41] the sub-regional model has no efficiency input; the "second coupling" claim is contradicted by its own source. CLAIM-GAP.**

This is the most consequential finding of the audit and needs the supervisor's attention, because it touches an argument rather than a number.

The manuscript claims the fuel-poverty outcome is **doubly** coupled to treatment: (i) definitionally, via the Band C threshold, and (ii) via the small-area estimation model's *dwelling-stock inputs*, which the programme is said to change.

I downloaded and read the cited methodology document [41]. It lists the model's predictors exhaustively:

> "The LILEE fuel poverty model currently uses the following **six variables**… • **Tenure** – owner occupied, private rented, social rented (Experian) • **Dwelling age** – pre-1919, 1919 to 1944, 1945 to 1980, post-1980 (Experian) • **Household composition** (Experian) • **Mosaic household classifications by postcode** (Experian) • **Dwelling type** – terraced, detached, semi-detached, bungalow, flat (Experian) • **Government office region**"

Occurrences in the whole document of `EPC`: **0**. `SAP`: **0**. `FPEER`: **0**. `energy efficiency`: **0**. `insulation`: **0**. `band`: **0**. `efficiency rating`: **0**.

Every dwelling input is a **static structural attribute** — age and type. A retrofit does not change a dwelling's age or its type. **The programme changes none of the model's inputs.** Channel (ii) as stated does not exist, and [41] is the document that shows it does not.

What [41] *does* support, and what the manuscript should say instead: the LA-level series moves over time through (a) the **regional constraint** — "a multiplying factor calculated from the modelled and published regional fuel poverty proportions applied to each COA fuel poor total", i.e. the EHS-based regional totals, which *do* embed measured efficiency improvements — and (b) **annual re-estimation of the model's coefficients** ("This process was newly carried out for these latest statistics using 2024 data").

Note this cuts partly in the paper's favour: one *mechanical* channel is weaker than claimed, so the definitional (Band C) coupling — the paper's central and fully supported argument, evidenced by [3] — carries the thesis alone. But a referee who opens [41] will find the predictor list, and the current wording will not survive contact with it.

- **L71** — replace:
  > The outcome is thus doubly coupled to treatment: definitionally (Band C threshold) and through the estimation model's dwelling-stock inputs [41].

  with:
  > The outcome is thus coupled to treatment definitionally, through the Band C threshold. A second, looser channel runs through the estimation itself: the small-area model's own predictors are static dwelling and household attributes (tenure, dwelling age, dwelling type, household composition, Mosaic classification, region) that retrofit does not change, so LA-level movement enters through the regional totals to which the estimates are constrained — totals that do embed measured efficiency improvement — and through the model's annual re-estimation [41].

- **L104** — replace:
  > which responds to retrofits partly by definition (the Band C threshold) and partly through the small-area estimation model's dwelling-stock inputs [3,41]

  with:
  > which responds to retrofits by definition, through the Band C threshold [3], and which is measured by a small-area model whose LA-level estimates are constrained to regional totals that themselves embed efficiency improvement [41]

- **L227** — replace:
  > and the sub-regional outcome series is itself modelled from dwelling-stock inputs the programme changes [41]

  with:
  > and the sub-regional outcome series is a modelled estimate constrained to regional fuel-poverty totals that themselves move with the national efficiency of the stock [41]

- **L243** (limitations) — the existing hedge *"modelling error correlated with dwelling-stock change could contribute to the measured association"* is now the more precise statement and can stand; consider adding one clause noting the model's predictors are static, so the small-area machinery is not itself a mechanical transmission channel.

---

**FIX 3 — [40] NAO report number is wrong (HC 635 → HC 302). MISMATCH.**

Verified from the NAO report PDF cover page: *"SESSION 2021-22 · 8 SEPTEMBER 2021 · **HC 302** · REPORT by the Comptroller and Auditor General · Green Homes Grant Voucher Scheme"*.

HC 635 is a **different document** — the Public Accounts Committee report of the same name (a committee report, not the NAO value-for-money report). The URL cited is the NAO report, so the HC number must be the NAO's.

- **L341** — replace:
  > [40] National Audit Office (2021). *Green Homes Grant Voucher Scheme.* HC 635, Session 2021–22. https://www.nao.org.uk/reports/green-homes-grant/

  with:
  > [40] National Audit Office (2021). *Green Homes Grant Voucher Scheme.* HC 302, Session 2021–22, 8 September 2021. https://www.nao.org.uk/reports/green-homes-grant/

*Claim-support for [40] is otherwise sound:* NAO states the scheme was expected to "enable up to 600,000 households to save up to £600 on their energy bills" and that it "will have upgraded an expected 47,500 homes" — "far below plan" is well supported.

---

### 2.2 Blocking — two retrofit-evaluation sources cited against their own findings

**FIX 4 — [28] Webber et al. and [30] Sovacool at L55. CLAIM-GAP.**

Current text (L55):
> UK-specific ex-post evaluations at area level find modest, positive, but heterogeneous energy savings from large retrofit schemes [28,29], and assessments of English fuel-poverty programmes (Warm Front, the Green Deal's failure) emphasise design instability and targeting difficulty [30,31].

Two problems, both of which a referee at *Ecological Economics* would catch because both papers are well known in this literature:

**[28] Webber et al. 2015 contradicts "modest".** Its abstract:
> "The results suggest that the actual impacts of the KWZ scheme have been **higher than predicted**, and that the scale of any **performance gaps or rebound effects have been lower than has often been assumed**."

Webber is the leading UK area-level ex-post evaluation and it is evidence *against* the rebound/shortfall framing the paragraph is building. Citing it for "modest" savings inverts it. (Its heterogeneity finding is real and citable: "impacts on energy use in lower income areas are consistent with predictions, but… impacts in middle and higher income areas are higher than predicted" — note the heterogeneity runs by income, which is directly relevant to a targeted programme.)

**[30] Sovacool 2015 is a broadly favourable assessment of Warm Front**, not a critique emphasising instability. Its abstract:
> "**Warm Front not only lessened the prevalence of fuel poverty**; it cut greenhouse gas emissions, produced an average extra annual income of **£1894.79 per participating household**, and reported **exceptional customer satisfaction** with more than 90 percent of its customers praising the scheme. This study details the history, benefits, and challenges of the program, and it teases out six noteworthy lessons…"

"Design instability" is [31]'s finding (Green Deal), not [30]'s. Sovacool does draw lessons including on targeting, but the paper's thrust is positive and the current sentence misrepresents it.

- **L55** — replace the sentence with:
  > UK-specific ex-post evaluations at area level find positive but heterogeneous energy savings from large retrofit schemes, and not uniformly smaller than predicted: Webber et al. find the Kirklees Warm Zone scheme outperformed its predictions, with smaller performance gaps and rebound than commonly assumed, and savings that tracked predictions in lower-income areas while exceeding them in middle- and higher-income ones [28]; Adan and Fuerst find cavity-wall insulation cut annual gas consumption by 10.5% and measure bundles by up to 13.3% [29]. Assessments of English fuel-poverty programmes are correspondingly mixed: Sovacool's evaluation of Warm Front credits it with reducing fuel poverty and delivering large per-household gains while drawing lessons on eligibility and targeting [30], whereas Rosenow and Eyre's post mortem of the Green Deal documents outright policy failure and the instability of British retrofit design [31].

  This is longer, but it is what the four sources actually say — and it strengthens §2.2, because Webber outperforming predictions makes the paper's *own* null on hardship more striking, not less.

- **L233** — the same issue, smaller. Replace:
  > a nontrivial achievement given the documented targeting failures of earlier British schemes [30,31]

  with:
  > a nontrivial achievement given the documented targeting and delivery difficulties of earlier British schemes [30,31]

  ("failures" is defensible for the Green Deal [31] but not for Warm Front [30], which Sovacool credits with reaching 2.3 million fuel-poor homes.)

---

### 2.3 [27] Hong et al. 2006 — "far smaller than predicted" is not established. CLAIM-GAP.

Current text (L55): *"…documented in English retrofit programmes directly, where post-refurbishment fuel-consumption savings in Warm Front dwellings were **far smaller than predicted** while indoor temperatures rose [27]."*

The published abstract (retrieved via OpenAIRE; Crossref/OpenAlex/S2 carry no abstract for this record) reports:
> "cavity wall and loft insulation can reduce the space heating fuel consumption by **10%** in centrally heated properties and **17%** in non-centrally heated properties. However, the introduction of a gas central heating system, although theoretically more efficient, **has no significant impact in reducing fuel consumption even after adjusting for increased internal temperature**."

- "**indoor temperatures rose**" — supported ("increased internal temperature").
- "**savings far smaller than predicted**" — **not established**. The abstract reports no comparison against predicted savings. The citable finding is sharper anyway: a theoretically-more-efficient heating system delivered *no significant* consumption reduction despite higher internal temperatures.
- "**Warm Front dwellings**" — the abstract does not name Warm Front (it says "a major domestic energy efficiency refurbishment programme", 1,372 households across five major English urban areas). The authors are the Warm Front Study Group and the sample is consistent with Warm Front, so this is very likely correct — but it should be confirmed against the full text before print. *(I could not retrieve the full text: UCL Discovery is behind Cloudflare and the Elsevier landing page is bot-blocked. This is the one item I flag as verified-by-abstract only.)*

- **L55** — replace:
  > documented in English retrofit programmes directly, where post-refurbishment fuel-consumption savings in Warm Front dwellings were far smaller than predicted while indoor temperatures rose [27]

  with:
  > documented in English retrofit programmes directly, where insulation cut space-heating fuel consumption by 10–17% but a new, theoretically more efficient gas central-heating system produced no significant consumption reduction once higher internal temperatures were accounted for [27]

**Action for the author:** confirm from the full text of Hong et al. (2006) that the programme studied is Warm Front, and if the paper does contain an explicit measured-vs-predicted comparison, cite it with the page and the original wording may be restored.

---

### 2.4 [26] Sorrell et al. 2009 — "substantial" overstates a <30% ceiling. CLAIM-GAP.

Sorrell's abstract concludes:
> "For household energy services in the OECD, the paper concludes that the direct rebound effect **should generally be less than 30%**."

The paper also "points to a number of potential sources of bias that may lead the effect to be **overestimated**" — i.e. its thrust is that rebound is *smaller* than commonly assumed. Two manuscript sentences lean the other way:

- **L55** — replace:
  > a substantial fraction of efficiency improvements is taken as warmer homes rather than lower bills — the direct rebound effect [26]

  with:
  > part of the efficiency improvement is taken as warmer homes rather than lower bills — the direct rebound effect, which Sorrell et al. put at generally below 30% for OECD household energy services [26]

- **L221** — replace:
  > plausibly because efficiency gains are taken substantially as warmth rather than cash [26,27]

  with:
  > plausibly because efficiency gains are taken partly as warmth rather than cash [26,27]

Quantifying the ceiling at L55 is better for the paper: it pre-empts a referee asking "how much is substantial?" and makes §6.3's third reading (comfort-taking) an honest partial explanation rather than an implied full one.

---

### 2.5 Framing note (non-blocking) — the rebound sentence sits directly after Fowlie

At L55, *"Part of the shortfall is behavioural…"* follows the Fowlie et al. [24] sentence. The citation is to [26,27], not [24], so this is **not** a misattribution. But Fowlie et al. explicitly reject rebound *in their own sample*:

> "Although this might be attributed to the 'rebound' effect… the article **fails to find evidence of significantly higher indoor temperatures at weatherized homes**."

A referee will notice that the paragraph offers rebound as the explanation for a shortfall whose benchmark study rules it out. One clause fixes it and shows command of the literature — e.g. open the sentence with *"Part of the shortfall may be behavioural — though Fowlie et al. find no temperature rebound in their own sample —…"*. Recommended, not required.

---

### 2.6 [39] Ofgem GBIS — cited page supports neither the £1bn nor the March date. CLAIM-GAP.

Current text (L69): *"The Great British Insulation Scheme (2023 – March 2026, about £1 billion) runs alongside ECO4 as a single-measure insulation scheme [39]."*

The Ofgem page says:
> "The Great British Insulation Scheme is a new government energy efficiency scheme (formerly known as ECO+)… unlike ECO4's 'whole house' approach, this scheme will **mostly deliver single insulation measures**… The scheme **began in April 2023 and is scheduled to end in April 2026**."

- "single insulation measures" / "complements ECO4" — **supported**.
- "**about £1 billion**" — **not on the page** (zero occurrences of "billion"; also zero on the gov.uk GBIS guidance page).
- "**March 2026**" — the page says **April 2026**. *The manuscript's March 2026 is nevertheless correct in substance*: I verified SI 2023/873 (The Electricity and Gas (Energy Company Obligation) Order 2023), whose explanatory note establishes the ECO4A scheme — the legal vehicle for GBIS — *"for the period to **31st March 2026**"*. Ofgem's "April 2026" is loose scheme-year phrasing. So keep March 2026 and cite the instrument that says so.

**Fix:** add SI 2023/873 as the authoritative source for the GBIS period, and either source the £1bn to a government document or drop the figure. Because [39] is already the 39th first-appearing reference and SI 2023/873 would first appear in the same sentence, **the clean way to avoid renumbering is to fold the instrument into entry [39] as a combined source**:

- **L339** — replace:
  > [39] Ofgem. *Great British Insulation Scheme* (scheme page). https://www.ofgem.gov.uk/environmental-and-social-schemes/great-british-insulation-scheme

  with:
  > [39] The Electricity and Gas (Energy Company Obligation) Order 2023, SI 2023/873 (establishing the ECO4A scheme, the legal basis of the Great British Insulation Scheme, for the period to 31 March 2026). https://www.legislation.gov.uk/uksi/2023/873/contents/made — and Ofgem, *Great British Insulation Scheme* (scheme page). https://www.ofgem.gov.uk/environmental-and-social-schemes/great-british-insulation-scheme

- **L69** — if the £1bn figure is retained, it needs a source; if not, replace:
  > The Great British Insulation Scheme (2023 – March 2026, about £1 billion) runs alongside ECO4 as a single-measure insulation scheme [39]

  with:
  > The Great British Insulation Scheme (April 2023 – 31 March 2026) runs alongside ECO4 as a mainly single-measure insulation scheme [39]

  Note this leaves the ECO4 "roughly £1 billion per year" at L69 untouched — that figure **is** confirmed verbatim in [38] ("£1 billion per annum").

---

### 2.7 [11] at L39 — minor misattribution in the staggered-DiD bundle. CLAIM-GAP.

The audit brief asked specifically whether Goodman-Bacon, de Chaisemartin–D'Haultfœuille and Callaway–Sant'Anna are attributed to the right claims. **They are, everywhere except L39.**

- **L65 (§2.4)** — *"the TWFE coefficient aggregates many two-by-two comparisons, some with negative weights [12,13], and continuous-dose designs require stronger assumptions still [34]"* → **correct**.
- **L114 (§5)** — *"…is a weighted average of many 2×2 comparisons with possibly negative weights, and mixes short- and long-run responses [12,13,34]"* → **correct**. *"Group-time ATTs are estimated Callaway–Sant'Anna-style [11]"* → **correct**.
- **L39 (§1)** — *"because TWFE with a continuous, cumulative, staggered treatment is a weighted average of many two-by-two comparisons with possibly negative weights **[11,12,13]**, we corroborate with a Callaway–Sant'Anna-style group-time design…"* → **[11] does not belong in this bracket.** The 2×2 decomposition is Goodman-Bacon [12]; the possibly-negative weights are de Chaisemartin–D'Haultfœuille [13] ("weights that may be negative" — their abstract, verbatim). Callaway–Sant'Anna's contribution is the group-time estimator, which is what the *rest* of the sentence invokes.

**Fix (order-preserving — no renumbering).** [11] must keep its first appearance ahead of [12] and [13], so reorder the clause rather than deleting the marker. Replace at **L39**:

> Third, because TWFE with a continuous, cumulative, staggered treatment is a weighted average of many two-by-two comparisons with possibly negative weights [11,12,13], we corroborate with a Callaway–Sant'Anna-style group-time design around the onset of high-delivery episodes

with:

> Third, we corroborate the TWFE estimate with a Callaway–Sant'Anna-style group-time design [11] around the onset of high-delivery episodes, because TWFE with a continuous, cumulative, staggered treatment is a weighted average of many two-by-two comparisons [12] with possibly negative weights [13]

This preserves first-appearance order 11 → 12 → 13, and attributes each result to the paper that produced it.

---

## 3. Upgrade proposals (standing policy: peer-reviewed over websites/working papers)

### 3.1 [10] Guin & Korhonen SWP 852 → **a peer-reviewed version EXISTS. Replace.**

> **Guin, B., Korhonen, P., Moktan, S. (2022). Risk differentials between green and brown assets? *Economics Letters* 213, 110320. https://doi.org/10.1016/j.econlet.2022.110320**

Verified via Crossref (`10.1016/j.econlet.2022.110320`, *Economics Letters* vol. 213, article 110320, 2022, PII S016517652200026X) and the RePEc/IDEAS record, which cross-links it from the BoE working-paper entry `boe/boeewp/0852`.

**Identification is unambiguous** — the two abstracts are near-verbatim:

| BoE SWP 852 (2020) | *Economics Letters* 213 (2022) |
|---|---|
| "We examine a **unique micro-level data set on residential mortgages in the United Kingdom**." | "Using a **unique micro-level dataset in the UK**…" |
| "…mortgages against **energy-efficient properties are less frequently in payment arrears** than mortgages against energy-inefficient properties." | "…mortgages against **energy-efficient properties are less frequently in payment arrears** than mortgages against energy-inefficient properties." |
| "This result is **robust when controlling for other relevant determinants of mortgage default including borrower income and the loan to value ratio**." | "This result is **robust to controlling for other relevant determinants of mortgage default including borrower income and loan-to-value (LTV)**." |
| "We conclude that **energy efficiency is a relevant predictor of mortgage defaults**." | "We conclude that **the energy efficiency of a property is a relevant predictor of mortgage payment arrears**." |

Same data, same finding, same controls, same conclusion; **Moktan added as third author** on publication.

The manuscript's claim at L61 — *"loans against energy-efficient properties are less frequently in arrears, robust to income and loan-to-value controls"* — is supported **word for word** by the *Economics Letters* abstract, so the upgrade is frictionless.

**Edits required:**

- **L275** — replace:
  > [10] Guin, B., Korhonen, P. (2020). Does energy efficiency predict mortgage performance? Bank of England Staff Working Paper No. 852. https://www.bankofengland.co.uk/working-paper/2020/does-energy-efficiency-predict-mortgage-performance

  with:
  > [10] Guin, B., Korhonen, P., Moktan, S. (2022). Risk differentials between green and brown assets? *Economics Letters* 213, 110320. https://doi.org/10.1016/j.econlet.2022.110320

- **L61** — the author name changes (three authors now). Replace:
  > Guin and Korhonen show, in UK mortgage micro-data, that loans against energy-efficient properties are less frequently in arrears, robust to income and loan-to-value controls [10]

  with:
  > Guin et al. show, in UK mortgage micro-data, that loans against energy-efficient properties are less frequently in arrears, robust to income and loan-to-value controls [10]

- **L35 and L237** cite [10] by number only — no text change needed.

*If the author prefers to retain the working paper for its fuller exposition, the acceptable form is to cite the journal article as [10] and note the working-paper version parenthetically. The journal article must be the primary citation.*

### 3.2 [50] Understanding Society → replace the beta URL with the citable DOI

The manuscript cites a `beta.ukdataservice.ac.uk` URL. UKDS mints a versioned DOI per edition; the current edition is the 22nd (2026), verified via DataCite (22 editions registered under `10.5255/ukda-sn-6614-*`). `https://doi.org/10.5255/UKDA-SN-6614-22` resolves 200 → `datacatalogue.ukdataservice.ac.uk/studies/study/6614`.

- **L361** — replace:
  > [50] University of Essex, Institute for Social and Economic Research. *Understanding Society: the UK Household Longitudinal Study.* UK Data Service, Study Number 6614. https://beta.ukdataservice.ac.uk/datacatalogue/studies/study?id=6614

  with:
  > [50] University of Essex, Institute for Social and Economic Research (2026). *Understanding Society: Waves 1–15, 2009–2024 and Harmonised BHPS: Waves 1–18, 1991–2009.* [data collection]. 22nd Edition. UK Data Service. SN: 6614. https://doi.org/10.5255/UKDA-SN-6614-22

  This is also the citation form UKDS's own End User Licence requires, which matters given the blocker documented at L241.

### 3.3 Upgrade checks performed and **cleared** (no action)

- **[2] Hills CASE Report 72** — asked for explicitly in the brief. **Strongest available.** The Fuel Poverty Review's final report is the primary document that proposed LIHC; there is no peer-reviewed equivalent for the review itself. The peer-reviewed *critiques* of it are already cited alongside ([14] Moore, [17] Middlemiss, [18] Robinson). Keep as is.
- **[32] Kaza et al., *Cityscape* 16(1)** — asked for explicitly in the brief. **Strongest available.** *Cityscape* (HUD) is the canonical outlet for this result and the article carries **no DOI**, so the stable HUD PDF URL is the correct locator. The nearest alternative by the same team — Kaza, Riley, Quercia & Tian (2016), *Housing Policy Debate* 26(5), `10.1080/10511482.2016.1159972` — is about **location** efficiency (transit/commuting), not dwelling energy efficiency, and does **not** substitute for the claim. Keep as is.
- **[34] Callaway, Goodman-Bacon & Sant'Anna, NBER WP 32117** — **no peer-reviewed version exists.** Crossref and OpenAlex return only the NBER working paper, SSRN `10.2139/ssrn.4716682`, and arXiv `10.48550/arxiv.2107.02637`. The AEA P&P 2024 items (`10.1257/pandp.20241047` "Event Studies with a Continuous Treatment"; `…20241049`) are distinct short companion papers. Correctly cited as a working paper. Keep as is.
- **All 21 government/dataset sources** ([3]–[5], [36]–[48]) are datasets, legislation, and regulatory documents with no academic equivalent — correctly reserved to websites/reports under protocol §3. No upgrades apply.

---

## 4. Formatting and numbering integrity — **PASS**

Checked programmatically over the body text (excluding the reference list and appendix):

| Check | Result |
|---|---|
| Marker occurrences parsed | 97 (including grouped markers `[7,8,9]`, `[12,13,34]`, etc.) |
| Distinct references cited | 50 |
| First-appearance order | `[1, 2, 3, …, 50]` — **strictly ascending, no violations** |
| Every reference 1–50 cited in body | **Yes** |
| Every reference 1–50 present in list | **Yes** |
| Dangling entries (listed, never cited) | **None** |
| Cited but not listed | **None** |
| Markers in appendix | None (appendix is self-contained) |
| DOI present wherever one exists | **Yes** — the 21 entries without a DOI are 1 book, 1 CASE report, 3 statutory instruments, and 16 government datasets/reports/pages, none of which has a DOI. [32] *Cityscape* confirmed to have no DOI. |

Two cosmetic title alignments (non-blocking):

- **[48]** — manuscript renders "Green Homes Grant Voucher Scheme statistics: October 2022 (final release)"; the published gov.uk title is "**Green Homes Grant voucher release, October 2022**".
- **[41]** — manuscript renders "Sub-regional fuel poverty statistics methodology: 2026"; the document's title block reads "**Sub-Regional Fuel Poverty in England, 2026 (2024 data) Methodology Document**" (14 May 2026), with the running header "Sub-regional fuel poverty statistics methodology".

---

## 5. Summary of edits required for G3

| # | Ref | Line(s) | Type | Edit |
|---:|---|---|---|---|
| 1 | [42] | L73, L237 | MISMATCH | £13.2 billion → **£15 billion**; "around five million" → "up to five million" |
| 2 | [41] | L71, L104, L227 | CLAIM-GAP | Remove the "dwelling-stock inputs the programme changes" channel; replace with the regional-constraint mechanism |
| 3 | [40] | L341 | MISMATCH | HC 635 → **HC 302**, Session 2021–22, 8 September 2021 |
| 4 | [28],[30] | L55, L233 | CLAIM-GAP | Rewrite to match Webber's and Sovacool's actual findings |
| 5 | [27] | L55 | CLAIM-GAP | Drop "far smaller than predicted"; use the 10–17% / no-significant-impact findings. **Confirm Warm Front naming from full text** |
| 6 | [26] | L55, L221 | CLAIM-GAP | "substantial fraction"/"substantially" → "part"/"partly"; add the <30% ceiling |
| 7 | [39] | L69, L339 | CLAIM-GAP | Fold SI 2023/873 into entry [39] for the 31 March 2026 period; source or drop "about £1 billion" |
| 8 | [11] | L39 | CLAIM-GAP | Reorder clause so [11]→[12]→[13] and each result is attributed to its own paper |
| 9 | [10] | L61, L275 | UPGRADE | Replace SWP 852 with *Economics Letters* 213, 110320; "Guin and Korhonen" → "Guin et al." |
| 10 | [50] | L361 | UPGRADE | Replace beta URL with `10.5255/UKDA-SN-6614-22`, 22nd Edition |
| — | [48], [41], [5], [7] | L351, L337, L265, L269 | cosmetic | Title alignment; optional "(withdrawn)" note; optional pp. 91–121 |

**Re-verification trigger:** fixes 9 and 10 change reference entries; fixes 1–8 change in-text claims but not the reference list (except [40], [39], and the [10] entry). Under protocol §G5, a reference re-verification re-runs if citations change — this report constitutes the baseline for that re-run.

**No edits were made to `MANUSCRIPT.md` by this agent**, per the audit brief.

---

## 6. Method statement

Independent re-verification, not a review of the author's log. Every reference was re-resolved from primary sources during this pass:

- **29 DOIs** re-fetched from the **Crossref REST API** and compared field by field (title, author family names, container title, volume, issue, page range, print/online/issued year, work type) against the manuscript's entry. All 29 matched. Script: `indep_verify_dois.py`.
- **21 non-DOI URLs** re-resolved live with a browser user-agent; HTTP status and `<title>`/`og:title` captured. All 21 returned 200 with matching titles.
- **6 source PDFs downloaded and text-searched in full** (Hills CASE 72, 237pp; DESNZ Methodology Handbook, 113pp; DESNZ sub-regional methodology, 6pp; ECO4 Government Response, 122pp; Warm Homes Plan, 152pp/84MB; NAO Green Homes Grant report) — this is what surfaced the £15bn, HC 302, and [41] predictor-list findings.
- **Claim-support** checked sentence by sentence against abstracts retrieved from Crossref, OpenAlex, Semantic Scholar, OpenAIRE, and RePEc/EconPapers — deliberately using multiple providers because Crossref carries no abstract for ~half of the Elsevier records here (Hong, Deller, Webber, Moore, Sorrell, Sovacool, Fowlie all required a fallback provider).
- **Upgrade searches** run against Crossref and OpenAlex for [10], [34], [32], and [50] (DataCite for the UKDS DOI series).
- **Formatting integrity** checked programmatically (marker parsing, first-appearance ordering, dangling/unused detection, DOI presence).

**Coverage limitation, stated honestly:** one item — **[27] Hong et al. (2006)** — was verified against its published abstract only. UCL Discovery is behind a Cloudflare interstitial and the Elsevier landing page is bot-blocked, so the full text could not be retrieved in this environment. The Warm Front identification and any measured-vs-predicted comparison should be confirmed by the author from the PDF. Every other reference was verified against either the publisher's authoritative metadata record or the source document itself.
