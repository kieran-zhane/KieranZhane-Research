# UK-12 — Independent Reference Verification Report

**Paper:** *Does the Label Lie? Modelled Energy Ratings, Metered Reality, and the Measurement Base of Green Credit*
**Manuscript:** `manuscript/MANUSCRIPT.md` (54 references)
**Gate:** G3 mandatory independent reference-verification pass (PAPER-PROTOCOL.md §3)
**Verifier:** dedicated reference-verification agent (independent re-verification from scratch; author's `verified.csv` not relied upon)
**Date:** 16 July 2026

---

## Verdict

**FIXES REQUIRED — G3 not passed.**

| Verdict | Count |
|---|---|
| OK | 38 |
| MISMATCH | 8 |
| CLAIM-GAP | 6 |
| UPGRADE-PROPOSED | 2 |
| **Total** | **54** |

No reference is fabricated. Every DOI resolves and every stable URL returns HTTP 200. All 54 entries correspond to real, correctly-attributed works. The failures are (a) eight bibliographic inaccuracies, (b) six in-text claims that the cited source does not support as worded — two of which **invert** the source's actual finding — and (c) one mandatory working-paper→journal upgrade under the standing policy.

**Formatting integrity: PASS.** Programmatic check confirms in-text markers appear in strict order of first appearance 1→54, all 54 are cited, the reference list contains exactly 54 entries numbered 1–54, no dangling entries, no unused entries, no out-of-range markers. Every peer-reviewed entry carries a DOI.

---

## Method

- **Existence/accuracy:** all 41 DOI-bearing entries queried against the Crossref REST API; authors, year, title, container, volume/issue/pages/article-number compared field-by-field against the manuscript. Cross-checks via OpenAlex and Semantic Scholar.
- **Claim-support:** each in-text marker's sentence read against the source abstract or full text. Full texts retrieved and searched for: Guin & Korhonen (BoE SWP 852 PDF), Ferentinos et al. (BoE SWP 918 PDF, the working-paper version of the *Energy Economics* article), Majcen et al. (TU Delft open-access chapters for both 2013 papers), Kaza et al. (IMT/UNC research-report version).
- **Web/data sources:** all 13 non-DOI URLs status-checked; GOV.UK entries verified against the GOV.UK **content API** (authoritative title, `first_published_at`, `public_updated_at`, publishing organisation) rather than the rendered page.
- **Upgrade check:** both BoE staff working papers searched for journal versions; all websites/reports checked for peer-reviewed equivalents.

---

## Per-reference verdict table

| # | Short cite | Verdict | Note |
|---|---|---|---|
| 1 | DESNZ, PRS energy performance consultation | **MISMATCH** | Year + title wrong; URL/response conflated. Also a quotation issue — see F1 |
| 2 | DESNZ, Warm Homes Plan | **MISMATCH** | Cited 2025; page first published **21 Jan 2026** |
| 3 | Dafermos & Nikolaidi 2021, *J Financial Stability* 54, 100871 | OK | Crossref exact match; supports GSF debate |
| 4 | Guin, Korhonen & Moktan 2022, *Econ Letters* 213, 110320 | OK | Exact match; supports green/brown risk differentials |
| 5 | DESNZ/BRE, SAP guidance | **MISMATCH** | No year; publisher is DESNZ (not "DESNZ / BRE") on GOV.UK |
| 6 | Sunikka-Blank & Galvin 2012, *BRI* 40(3), 260–273 | **CLAIM-GAP** | 30% is the **sample average**, not the least-efficient subset — see F2 |
| 7 | Galvin & Sunikka-Blank 2016, *Energy* 95, 415–424 | OK | Exact match; supports overstated ex-ante retrofit savings |
| 8 | de Wilde 2014, *Autom. Constr.* 41, 40–49 | OK | Exact match |
| 9 | Majcen et al. 2013, *Energy Policy* 54, 125–136 | **MISMATCH** | Source says "around 200,000"; manuscript says "over 200,000" — see F3 |
| 10 | Few et al. 2023, *Energy & Buildings* 288, 113024 | OK | Exact match; over-prediction concentrated in worst bands confirmed |
| 11 | Kaza, Quercia & Tian 2014, *Cityscape* 16(1) | **MISMATCH** | Pages **279–298**, not 263–282 — see F4. "32% lower odds" verified correct |
| 12 | An & Pivo 2020, *Real Estate Econ.* 48(1), 7–42 | OK | Exact match |
| 13 | Billio et al. 2022, *JREFE* 65, 419–450 | **CLAIM-GAP** | Uses *provisional* (modelled) ratings, not "measured" efficiency — see F5 |
| 14 | Guin & Korhonen 2020, BoE SWP 852 | OK | PDF verified: SWP No. 852, January 2020. Selection caveat confirmed (see note U2) |
| 15 | DESNZ, fuel poverty methodology handbook | **MISMATCH** | Actual title is "handbook**s**" (plural); no year given |
| 16 | Majcen et al. 2013, *Energy Policy* 61, 460–471 | **CLAIM-GAP** | Source finds occupancy has *limited* impact — claim inverts it — see F6 |
| 17 | van den Brom et al. 2018, *BRI* 46(1), 54–70 | OK | Exact match; supports household-characteristic variation |
| 18 | Cozza et al. 2020, *Energy & Buildings* 224, 110235 | OK | Exact match; −23% pre-retrofit vs +2% post confirms asymmetry |
| 19 | Coyne & Denny 2021, *Energy Efficiency* 14(6), 57 | **MISMATCH** | Title omits "**in Ireland**" |
| 20 | Meles et al. 2023, *Energy Efficiency* 16(7), 74 | OK | Exact match |
| 21 | Kelly 2011, *Energy* 36(9), 5610–5620 | OK | Title matches published version; "SAP explains very little of the variance" confirmed |
| 22 | Hamilton et al. 2013, *Energy Policy* 60, 462–480 | **CLAIM-GAP** | Paper reports retrofits *do* save energy — see F7 |
| 23 | Anderson, White & Finney 2012, *Energy Policy* 49, 40–52 | OK | Exact match |
| 24 | Gram-Hanssen 2013, *Energy Efficiency* 6, 447–457 | OK | Exact match |
| 25 | Sorrell et al. 2009, *Energy Policy* 37(4), 1356–1371 | OK | Exact match |
| 26 | Aydin, Kok & Brounen 2017, *RAND J Econ* 48(3), 749–782 | OK | Exact match |
| 27 | Allcott & Greenstone 2012, *JEP* 26(1), 3–28 | OK | Exact match |
| 28 | Gerarden et al. 2017, *JEL* 55(4), 1486–1525 | OK | Exact match |
| 29 | Metcalf & Hassett 1999, *REStat* 81(3), 516–528 | OK | Exact match; "realized returns fall short of engineering promises" is the paper's own framing |
| 30 | Fowlie et al. 2018, *QJE* 133(3), 1597–1644 | OK | Exact match; "projected savings more than three times actual" confirms "roughly a third" |
| 31 | Crawley et al. 2019, *Energies* 12(18), 3523 | OK | Exact match; band misclassification (24% of band D) confirmed |
| 32 | Hardy & Glew 2019, *Energy Policy* 129, 1168–1178 | OK | Exact match |
| 33 | Olaussen et al. 2017, *Energy Policy* 111, 246–254 | OK | Exact match; "no effect of the energy label itself" supports the claim |
| 34 | Stangenberg et al. 2026, *Ecological Economics* 240, 108791 | OK | Exact match; "limited information value" supports the claim |
| 35 | Eichholtz, Kok & Quigley 2010, *AER* 100(5), 2492–2509 | OK | Exact match |
| 36 | Brounen & Kok 2011, *JEEM* 62(2), 166–179 | OK | Exact match |
| 37 | Aydin, Brounen & Kok 2020, *J Urban Econ* 117, 103243 | OK | Exact match |
| 38 | Hyland, Lyons & Lyons 2013, *Energy Econ* 40, 943–952 | OK | Exact match |
| 39 | Fuerst et al. 2015, *Energy Econ* 48, 145–156 | OK | Exact match |
| 40 | Pasichnyi et al. 2019, *Energy Policy* 127, 486–499 | OK | Exact match |
| 41 | Ferentinos, Gibberd & Guin 2023, *Energy Econ* 120, 106555 | **CLAIM-GAP** | Estimand is **all** F/G properties, not rental — see F8 |
| 42 | Bell, Battisti & Guin 2023, BoE SWP 1016 | **UPGRADE-PROPOSED** | Journal version exists; also a claim-gap — see F9/U1 |
| 43 | Longhi 2015, *Energy Econ* 49, 440–450 | **CLAIM-GAP** | Claim **reverses** the source's finding — see F10 |
| 44 | Guan et al. 2023, *Nature Energy* 8, 304–316 | OK | Exact match; decile-level burden divergence confirmed |
| 45 | MHCLG, EPB live tables (D1/D3) | OK | Content API: MHCLG, updated 19 May 2026 |
| 46 | DESNZ, stacked electricity statistics | **MISMATCH** | Cited 2026; last updated **18 Dec 2025**. Title differs from GOV.UK |
| 47 | DESNZ, stacked gas statistics | OK | Updated 5 May 2026 — 2026 correct |
| 48 | MHCLG, IoD2019 File 7 | OK | Published 26 Sep 2019 |
| 49 | DESNZ, sub-regional fuel poverty 2026 | OK | Published 14 May 2026 |
| 50 | MoJ, possession statistics Jan–Mar 2026 | OK | Published 21 May 2026 |
| 51 | ONS, Census 2021 TS054 (Nomis) | OK | HTTP 200 |
| 52 | DESNZ, ECUK 2025 Table U3 | OK | Published 25 Sep 2025 |
| 53 | ONS Open Geography lookup | **UPGRADE-PROPOSED** | Homepage URL is not a stable dataset locator — see U3 |
| 54 | Robinson 1950, *Am. Sociol. Rev.* 15(3), 351–357 | OK | Exact match |

---

## Required fixes

### F1 — [1] GOV.UK PRS reference: three defects (bibliographic + quotation)

The entry reads *"Department for Energy Security and Net Zero, 2026. Improving the energy performance of privately rented homes in England and Wales: consultation and government response."* with URL `.../improving-the-energy-performance-of-privately-rented-homes`.

GOV.UK content API for that URL returns: title **"Improving the energy performance of privately rented homes"**; `first_published_at` **2020-09-30**; `public_updated_at` **2025-02-07**; organisations DESNZ + BEIS. The **2026 government response** is not on this page — it is on a *different* page, `.../improving-the-energy-performance-of-privately-rented-homes-2025-update` ("Improving the energy performance of privately rented homes: 2025 update", updated **21 Jan 2026**, government response published 21 Jan 2026), which is where the EPC-C-by-2030 policy is actually confirmed with a compliance date of 1 October 2030.

Additionally, §1 states: *"the government has committed to bringing as many privately rented homes as possible to EPC band C by 2030 [1]"*. The source sentence is: *"The government has committed to upgrade as many private rented sector homes as possible to Energy Performance Certificate (EPC) Band C by 2030, where practical, cost-effective and affordable."* The manuscript's wording is near-verbatim but unquoted, and **drops the material qualifier "where practical, cost-effective and affordable"** — which matters for §6.3, where mandate design is the argument.

**Fix — split into two references and restore the qualifier:**

```
[1] Department for Energy Security and Net Zero, 2025. Improving the energy performance
    of privately rented homes. GOV.UK consultation outcome, published 30 September 2020,
    updated 7 February 2025 (accessed 15 July 2026).
    https://www.gov.uk/government/consultations/improving-the-energy-performance-of-privately-rented-homes

[1b] Department for Energy Security and Net Zero, 2026. Improving the energy performance
    of privately rented homes: 2025 update — government response. GOV.UK, published
    7 February 2025, government response 21 January 2026 (accessed 15 July 2026).
    https://www.gov.uk/government/consultations/improving-the-energy-performance-of-privately-rented-homes-2025-update
```

and in §1 either quote exactly with attribution, or reword to: *"the government has committed to upgrading as many privately rented homes as possible to EPC band C by 2030, where practical, cost-effective and affordable [1], with the 2026 government response setting a single compliance date of 1 October 2030 [1b]"*.

> Note: adding `[1b]` requires renumbering 1–54 → 1–55. Order-of-appearance integrity must be re-run after the edit. If the supervisor prefers to avoid renumbering, cite the **2025-update** page alone as `[1]` (it carries both the commitment and the response) and drop the 2020 page.

### F2 — [6] Sunikka-Blank & Galvin: the 30% is misattributed

§2.1 states: *"German households in the least efficient dwellings consumed roughly 30% less than their calculated rating, with the shortfall largest for low-income occupants who heat fewer rooms to lower temperatures"*.

The source abstract: *"The results indicate that occupants consume, on average, 30% less heating energy than the calculated rating. This phenomenon is identified as the 'prebound' effect and increases with the calculated rating."*

So: (a) 30% is the **average across all 3,400 German homes**, not the least-efficient subset; (b) because prebound **increases** with the calculated rating, the least-efficient dwellings show a **larger** shortfall (~40% for a home rated 300 kWh/m²·yr); (c) the income link is **tentative** in the 2012 paper (it suggests there "could be a correlation" between prebound and income) and is stated firmly only in Galvin & Sunikka-Blank 2016 [7].

This matters beyond pedantry: the manuscript is *understating* its own supporting literature, and the misattribution sits in the paragraph that anchors the paper's headline deprivation-gradient result.

**Fix:** *"German households consumed on average roughly 30% less heating energy than their calculated rating, with the shortfall rising as the calculated rating worsens — reaching about 40% for the worst-rated dwellings [6]; the association with low income, and with heating fewer rooms to lower temperatures, is developed in [7]."*

### F3 — [9] Majcen et al.: "over 200,000" overstates the sample

§2.1 says *"for over 200,000 labelled Dutch dwellings"*. The source says *"A database of around 200,000 labels"*; the companion paper [16] describes it as *"nearly 200,000 energy label certificates"*.

**Fix:** "over" → "around" (or "nearly").

Secondary: *"high-rated dwellings consume slightly more"* — the source says energy-efficient dwellings "consume more than predicted" without qualifying the magnitude as slight. Drop "slightly" or attribute the magnitude.

### F4 — [11] Kaza et al.: wrong page range

Cited as *Cityscape* 16(1), **263–282**. The correct range is **279–298**.

This is demonstrable arithmetically, not just by index lookup: the preceding article in the same issue (Walls, "Comparing Subsidies, Loans, and Standards for Improving Home Energy Efficiency") occupies **253–278** — verified by extracting the printed folios from the HUD PDF (first page 253, last page 278). A Kaza range of 263–282 would overlap it, which is impossible within a single issue. 279–298 follows Walls exactly and matches the article's 20-page length. Independent indexes confirm 279–298.

The author's log records "author PDF (first page 263, 20 pp)" — this appears to be the source of the error; that PDF did not download successfully during this pass (0-byte/0-page file), and its folio could not be reproduced.

**Fix:** `Cityscape 16(1), 279–298.`

The "odds 32% lower" claim in §2.3 is **verified correct** (source: *"the odds of default for households in ENERGY STAR houses are 32 percent lower"*; the UNC/IMT report states *"default risks are on average 32 percent lower in energy-efficient homes, controlling for other loan determinants"*).

### F5 — [13] Billio et al.: "measured" should be "modelled/rated"

§2.3 says *"Billio et al. [13] find Dutch default probabilities decline with **measured** building efficiency"*.

The source constructs its panel *"by combining Dutch loan-level mortgage information with **provisional building energy ratings** provided by the Netherlands Enterprise Agency"* — i.e. **modelled** ratings, not measurements.

This is a self-inflicted wound: eight lines later the manuscript asserts *"Every paper in this strand measures efficiency by a certificate or label."* As worded, §2.3 contradicts itself and hands a referee an easy shot at the paper's central modelled-vs-metered distinction.

**Fix:** "measured building efficiency" → "modelled building energy ratings" (or "provisional energy labels").

### F6 — [16] Majcen et al.: claim inverts the source on occupancy

§2.1 says the authors *"trace the causes to **occupancy assumptions**, actual indoor temperatures and dwelling-system interactions [16]"*.

The source abstract: *"It showed that average indoor temperature, ventilation rate and accuracy of U-value have a large influence on the theoretical gas consumption; whereas **the number of occupants and internal heat load have a rather limited impact**."*

Indoor temperature ✓ and dwelling-system interactions ✓ are supported. **Occupancy assumptions are explicitly the variables the paper finds to have limited impact** — the claim asserts the opposite of the finding.

**Fix:** *"trace the causes to average indoor temperature, ventilation rate and the accuracy of assumed U-values, while finding occupant numbers and internal heat loads to matter comparatively little [16]."*

### F7 — [22] Hamilton et al.: "weak links" is not the paper's conclusion

§2.1 says *"the Homes Energy Efficiency Database shows weak links between recorded efficiency measures and delivered energy [22]"*.

The paper's own summary of findings is that energy demand **is** influenced by size, age and energy performance, and that housing retrofits (cavity insulation, glazing, boiler replacements) **do** save energy. Nothing located in this pass supports "weak links"; the available evidence points the other way.

The full text sits behind a paywall and could not be retrieved during this pass (ScienceDirect 403; UCL Discovery 403; CyberLeninka unreachable), so this is flagged rather than definitively refuted — **but the burden is on the author to produce the supporting passage.**

**Fix (choose one):**
1. Quote the specific passage from the full text that supports "weak links" and record it in `verified.csv`; or
2. Re-word to what the paper does support — e.g. *"the Homes Energy Efficiency Database links recorded retrofit measures to metered demand and finds measured savings materially below engineering expectations [22]"* (verify the magnitude before asserting it); or
3. Drop [22] from this sentence — [21] and [10] already carry the UK evidence, and the sentence survives without it.

### F8 — [41] Ferentinos et al.: the estimand is not rental properties

§2.3 says *"Policy-side work examines minimum-standard transition risk — the price discount on F/G-rated **rental** properties after the UK's MEES regulations [41]"*.

Verified against the BoE SWP 918 full text (the working-paper version of the *Energy Economics* article — same authors, same £5k–£9k result). The paper estimates the discount on **sale transaction prices of all F/G properties regardless of tenure**, and says so explicitly:

> *"it is assumed that all properties with EPC rating F and G, independent of their type of tenure, are eligible to be affected in a similar way by the MEES 2018 policy."*

The paper's own reasoning is that the effect **spills over** from the rental market to the owner-occupied market because any property might ultimately be let. MEES *targets* the private rented sector; the *estimated price effect* is on F/G properties across all tenures. Restricting the description to "rental properties" mis-describes both the sample and the identification.

**Fix:** *"the price discount on F/G-rated properties across all tenures (about £5,000–£9,000) following the UK's MEES regulations for the private rented sector [41]."*

**Upgrade status: already satisfied.** The manuscript correctly cites the published *Energy Economics* 120, 106555 (2023) version rather than the working paper. Crossref metadata matches the entry exactly.

### F9 — [42] Bell et al.: cited for the opposite of its finding

§2.3 says *"and lenders' **emerging pricing** of transition risk in mortgage rates [42]"*.

The paper's result: *"We find **no evidence** of lenders charging higher rates on riskier mortgages against energy-inefficient properties. Overall, our findings do not provide conclusive evidence that lenders took energy efficiency into account when setting interest rates prior to regulatory interventions."*

"Lenders appear to be increasingly differentiating mortgage interest rates based on energy efficiency" is the paper's **motivating anecdote** in its opening lines — not its finding. As cited, the manuscript attributes the anecdote to the paper as a result.

**Fix:** *"and evidence that UK lenders did **not** price energy efficiency into mortgage rates before the relevant regulatory interventions [42]."*

This re-wording strengthens the manuscript's argument rather than weakening it: a finding that lenders did not price the label pre-regulation sits naturally with §6.1's contention that label-based risk differentials are more plausibly selection than cash-flow effects.

### F10 — [43] Longhi: claim reverses the source

§2.3 says *"Household energy expenditures are known to respond **more to household circumstances than to dwelling characteristics** [43]"*.

The source abstract: *"Socio-economic characteristics have a **moderate** impact, while **dwelling characteristics** and especially household size have **much larger** impacts. The largest changes in energy expenditures are due to changes in household size."*

Longhi's ranking is: household size (largest) > dwelling characteristics (large) > socio-economic characteristics (moderate). On the natural reading of "household circumstances" as socio-economic circumstances, the manuscript asserts the reverse of the finding.

§6.4 compounds this: *"the energy-affordability problem manifests as forgone consumption... exactly as the household-level deprivation literature reports [23,43]"* — Longhi studies energy **expenditures** and household size; it does not report that fuel-poor households under-consume. [23] (Anderson et al.) does support that claim and can carry the sentence alone.

**Fix:**
- §2.3: *"Residential energy expenditures depend heavily on household size and dwelling characteristics, with the largest changes driven by changes in household size [43]"* — this still supports the manuscript's argument (indeed more directly), because household size and composition are exactly what SAP's standardised-occupancy assumption holds fixed.
- §6.4: drop [43], cite [23] alone.

---

## Upgrade check (standing policy: peer-reviewed > working paper > website)

### U1 — [42] Bell, Battisti & Guin: journal version exists — **upgrade required**

BoE Staff Working Paper No. 1016 (March 2023) was published as:

> **Bell, J., Battisti, G., Guin, B., 2023. The greening of lending: Evidence from banks' pricing of energy efficiency before climate-related regulation. *Economics Letters* 230, 111212. https://doi.org/10.1016/j.econlet.2023.111212**

Crossref-verified: same three authors, *Economics Letters* vol. 230, article 111212, September 2023. The standing policy requires replacing the working paper with the peer-reviewed version.

**Fix:** replace entry [42] with the *Economics Letters* citation above (and apply the F9 re-wording).

### U2 — [14] Guin & Korhonen: **no journal version — keep as is**

BoE Staff Working Paper No. 852 was checked for a journal version across Crossref, Semantic Scholar, OpenAlex and targeted web search. **None exists.** The SSRN DOI (10.2139/ssrn.3532373) is the correct stable identifier. The PDF confirms the entry exactly: "Staff Working Paper No. 852 — Does energy efficiency predict mortgage performance? — Benjamin Guin and Perttu Korhonen — January 2020". **No change required.**

The manuscript's characterisation is **supported**. §2.3 and §6.1 say the authors "are careful to note that the residual association may reflect unobserved borrower selection rather than the bill channel". The paper states:

> *"Does this imply that there is a causal relationship between higher energy efficiency and lower mortgage payment arrears? Not necessarily. In fact, there is a set of factors which we do not control for. For example, mortgage borrowers with different levels of financial literacy, risk aversion or time preferences might be more or less inclined..."*

The paper also explicitly names and tests an "income selection effect" against an "energy savings effect", controlling for borrower income at origination. Both the caveat and the selection framing are the authors' own. **Claim verified.**

### U3 — [53] ONS Open Geography: unstable locator

The entry cites `https://geoportal.statistics.gov.uk/` — the portal **homepage**, not the dataset. The protocol requires a *stable URL* for datasets. A homepage does not identify the LSOA11→LSOA21→LAD22 best-fit lookup and will not resolve to it in future.

**Fix:** cite the specific ArcGIS item/FeatureServer URL for the lookup actually used (the pipeline's `data/raw/MANIFEST.md` records the exact export URL — promote it into the reference).

### Other sources — no upgrade available

References [1], [2], [5], [15], [45]–[52] are regulation, official statistics and datasets with no peer-reviewed equivalent for the facts they support. Retention is correct under the protocol's carve-out. [11] Kaza is already the published *Cityscape* version; *Cityscape* assigns no DOI, so the SSRN link is acceptable, though the HUD stable URL (`https://www.huduser.gov/portal/periodicals/cityscpe/vol16num1/`) would be the preferable locator for the published article.

---

## Minor bibliographic fixes

| # | Current | Correct to |
|---|---|---|
| 2 | "…, 2025. Warm Homes Plan." | "…, 2026. Warm Homes Plan. GOV.UK policy paper, published 21 January 2026, updated 18 March 2026" |
| 5 | "Department for Energy Security and Net Zero / BRE. Standard Assessment Procedure (SAP): …" | "Department for Energy Security and Net Zero, 2026. Standard Assessment Procedure. GOV.UK guidance, updated 8 June 2026" (drop "/ BRE" — GOV.UK lists DESNZ only; add year) |
| 15 | "Fuel poverty statistics methodology handbook" | "…, 2026. Fuel poverty statistics methodology handbook**s**. GOV.UK guidance, updated 26 March 2026" |
| 19 | "Mind the Energy Performance Gap: testing the accuracy of building Energy Performance Certificates." | "…building Energy Performance Certificates **in Ireland**." |
| 46 | "…, 2026. Stacked electricity consumption statistics: domestic electricity by lower layer super output area, 2010–2024." | "…, **2025**. Stacked electricity consumption statistics data. GOV.UK statistical data set, updated 18 December 2025" (last updated 2025-12-18, not 2026) |

---

## Checks that passed

- **Order-of-appearance integrity:** first-appearance sequence is exactly 1, 2, 3, …, 54. **PASS.**
- **Completeness:** all 54 entries cited in body; reference list has exactly 54 entries numbered 1–54; no gaps, no duplicates. **PASS.**
- **No dangling/unused entries.** **PASS.**
- **No out-of-range markers.** **PASS.**
- **DOI presence:** all 41 peer-reviewed entries carry a resolving DOI; the 13 without DOIs are GOV.UK/ONS/Nomis sources that have none. **PASS.**
- **DOI resolution:** 41/41 resolve via Crossref with matching metadata. **PASS.**
- **URL resolution:** 13/13 return HTTP 200. **PASS.**
- **No fabricated references.** **PASS.**

## Claims specifically stress-tested at the coordinator's request

| Target | Outcome |
|---|---|
| Prebound magnitudes are Sunikka-Blank & Galvin's own | **FAIL** — 30% is the sample average, not the least-efficient subset (F2) |
| Performance-gap UK evidence cited accurately | **PARTIAL** — [10] Few et al. and [21] Kelly accurate; [22] Hamilton unsupported as worded (F7) |
| Guin & Korhonen and the efficiency-credit strand | **PASS** — claim and selection caveat both verified from the SWP 852 full text (U2) |
| Ferentinos et al. published version supports the claim | **FAIL** — published version cited correctly, but the estimand is all-tenure F/G properties, not rental (F8) |
| Verbatim "EPC Band C by 2030" GOV.UK quote | **FAIL** — near-verbatim but unquoted; drops "where practical, cost-effective and affordable"; reference points at the wrong page (F1) |

## Re-verification trigger

Fixes F1 and U1 change reference entries. Under PAPER-PROTOCOL.md §G5, reference re-verification re-runs if citations change. F1 as drafted also renumbers 1–54 → 1–55, which **requires re-running the order-of-appearance check** after the edit.
