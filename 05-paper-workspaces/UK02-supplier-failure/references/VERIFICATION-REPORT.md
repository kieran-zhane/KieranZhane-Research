# Independent Reference Verification Report — UK02 (Energy-Supplier Failure and the Cap-Squeeze)

**Verifier:** independent reference-verification agent (pre-G3 pass, re-verified from scratch; author's log not trusted as input)
**Manuscript:** `manuscript/MANUSCRIPT.md` (45 references, superscript [n], order of appearance)
**Date:** 2026-07-16
**Methods:** all 26 DOIs resolved via Crossref API (metadata compared field-by-field); all 19 non-DOI URLs fetched live (HTTP status + page text); NAO report PDFs (HC 68, HC 1202) downloaded and text-searched; Ofgem decision pages, both SoLR press releases, and the January-2026 State of the Market PDF fetched and read; portal-derived numeric claims re-checked against the pipeline's archived raw CSVs; citation order and dangling-entry checks run programmatically.

---

## 1. Programmatic integrity checks

| Check | Result |
|---|---|
| Reference list contiguous [1]–[45] | PASS |
| Every entry cited at least once in body | PASS (no dangling entries) |
| Order of first appearance = numbering | PASS (first-appearance sequence is exactly 1…45) |
| Markers outside [1]–[45] | none |

## 2. Per-reference verdicts

Verdicts: **OK** = exists, metadata exact, supports the claim(s) at its in-text markers. **MISMATCH** = a stated detail does not match the source. **CLAIM-GAP** = source does not support (part of) the sentence citing it. **UPGRADE-PROPOSED** = a sharper/peer-reviewed attribution exists.

| # | Reference (short) | Verdict | Notes |
|---|---|---|---|
| 1 | NAO, *The energy supplier market*, June 2022 | OK | **HC 68, Session 2022-23, published 22 June 2022** (verified from report PDF). All cited figures verified in the PDF: "Since July 2021, Ofgem has transferred nearly 2.4 million customers of **28 energy suppliers** … through the SOLR process" + Bulb in special administration; Bulb "approximately **1.6 million** customers"; "peak of **70 suppliers in mid-2018**"; SoLR levy recouped via network/standing charges; Ofgem's "'low bar' approach to licensing"; small suppliers "more reliant on customer credit balances to finance their" operations; hedging discussion. Consider adding "HC 68, Session 2022-23" to the entry for precision. |
| 2 | NAO, *Investigation into Bulb Energy*, March 2023 | OK* | **HC 1202, Session 2022-23**, published 29 March 2023 ✓. SAR from 24 Nov 2021 ✓; transfer to Octopus-owned HiveCo effective **20 December 2022** ✓ (supports "taxpayer financing until the transfer … in December 2022"). Note: this report says Bulb had **1.5 m** customers; the manuscript's "1.6–1.7 m" range rests on [1] (~1.6 m) and the lists (1.7 m) — acceptable, but be aware [2] itself says 1.5 m. *One in-text use of [2] is a pointer error — see §3, Fix 1.* |
| 3 | Tariff Cap Act 2018, c. 21 | OK | legislation.gov.uk live (HTTP 200), c. 21 correct. |
| 4 | Ofgem, *Default tariff cap: decision — overview*, Nov 2018 | OK | Page live (redirects to canonical `/decision/…` path — cosmetic). Publication date 6 November 2018 ✓; cap in force 1 January 2019 supported (page links "Default tariff cap level: 1 January to 31 March 2019"). |
| 5 | Guan et al. 2023, *Nature Energy* 8:304–316 | OK | Crossref exact: title, 12 authors (Guan…Hubacek), vol 8(3), pp 304–316, 2023, DOI resolves. Supports "global reach and burden" / "global scale of the household cost burden". **Note: this reference is missing from the author's `verified.csv` log** (now appended). |
| 6 | Ofgem, *Price cap — decision on changes to the wholesale methodology*, Aug 2022 | OK | Published 4 August 2022 ✓. Page text confirms **all three** claimed elements verbatim: "quarterly updates, reduce the notice period between the cap level announcement and start date and update the wholesale methodology to include backwardation costs". |
| 7 | Ofgem, *Decision on strengthening financial resilience*, Apr 2023 | OK | Published 5 April 2023 ✓. Page text confirms both claimed elements: suppliers to "ringfence their Renewable Obligation (RO) attributable to domestic supply and to enhance the existing Financial Responsibility Principle (FRP) set out in supplier licences". |
| 8 | Littlechild 2019, *J. Regulatory Economics* 55:107–139 | OK | Crossref exact (55(2), 2019). Claim (regulatory tightening 2008–2016 eroding competition) matches title/thesis. |
| 9 | Hortaçsu, Madanizadeh & Puller 2017, *AEJ:EP* 9(4):192–226 | CLAIM-GAP (minor) | Crossref exact. But the study is **US (Texas "Power to Choose")**; the sentence claims inertia/premia "in Great Britain and elsewhere [9]". [9] supports "elsewhere", not GB. Reword or add a GB source (e.g. [11], or Ofgem/CMA inertia evidence) — see §3, Fix 6. |
| 10 | Pollitt & Brophy Haney 2014, *Electricity J.* 27(1):66–73 | OK | Crossref exact; claim matches title. |
| 11 | CMA, *Energy market investigation: final report*, June 2016 | OK | gov.uk case page live; final report published 24 June 2016 ✓; detriment quantification is in the final report (cited object). "Loyalty penalty" is in quotes as a phrase — acceptable, though the 2016 report's own term is "customer detriment". |
| 12 | Hviid & Waddams Price 2012, *Economic J.* 122(562):F236–F252 | OK | Crossref exact. Supports "non-discrimination clauses raised rather than lowered prices". |
| 13 | Waddams Price & Zhu 2016, *Energy J.* 37(2):111–132 | OK | Crossref exact. Same claim-support as [12]. |
| 14 | Deller et al. 2021, *Energy J.* 42(3):1–26 | OK | Crossref exact (6 authors match). Claim is the title. |
| 15 | Simshauser 2018, *Energy Economics* 75:54–70 | OK | Crossref exact. "Modes of failure" claim matches. |
| 16 | Simshauser & Whish-Wilson 2017, *Energy Economics* 62:92–103 | OK | Crossref exact. Victoria/SE-Queensland contrast matches. |
| 17 | Esplin et al. 2020, *Energy Policy* 147:111829 | OK | Crossref exact. Re-imposed regulated offers (VDO/DMO era) claim consistent. |
| 18 | Brown, Eckert & Olmstead 2022, *Energy Economics* 116:106387 | OK | Crossref exact. Alberta regulated-default procurement claim matches. |
| 19 | Joskow 2008, *Energy J.* 29(SI2):9–42 | OK | Crossref exact (issue "2_suppl" = SI2). Full text checked (MIT copy): discusses retailers that "had more completely hedged their retail supply obligations with forward contracts", default-service design risk, and the California insolvency lesson. "Adequately capitalised intermediaries" is a fair paraphrase, slightly interpretive. |
| 20 | Busby et al. 2021, *ERSS* 77:102106 | OK | Crossref exact (10 authors match). Supports Uri account incl. household exposure. |
| 21 | Littlechild & Kiesling 2021, *Electricity J.* 34(6):106969 | OK | Crossref exact. Griddy pass-through exposure is a central topic. |
| 22 | Levin et al. 2022, *Joule* 6(1):1–7 | OK | Crossref exact (5 authors match). "Who bears wholesale risk" lesson matches. |
| 23 | Kaplan & Meier 1958, *JASA* 53:457–481 | OK | Crossref exact (53(282)). |
| 24 | Cox 1972, *JRSS-B* 34(2):187–202 | OK | Crossref exact. |
| 25 | Cameron & Trivedi 2013, *Regression Analysis of Count Data*, 2nd ed., CUP | UPGRADE-PROPOSED | Book exists; DOI resolves (CUP monograph, 2013) ✓; fine for "count-data models for event rates" and offset/IRR usage. But §5.1's load-bearing **aggregate-Poisson-with-offset ≡ piecewise-exponential individual hazard equivalence** is classically due to **Holford (1980), *Biometrics* 36(2):299–305, doi:10.2307/2529982** and **Laird & Olivier (1981), *JASA* 76(374):231–240, doi:10.1080/01621459.1981.10477634** (both DOIs verified live via Crossref). Recommend adding one or both at the equivalence sentence — see §3, Fix 4. |
| 26 | Altman 1968, *J. Finance* 23(4):589–609 | OK | Crossref exact. |
| 27 | Shumway 2001, *J. Business* 74(1):101–124 | OK | Crossref exact. Hazard-vs-static claim matches. |
| 28 | Lane, Looney & Wansley 1986, *JBF* 10(4):511–531 | OK | Crossref exact. First Cox application to bank failure — matches. |
| 29 | Audretsch & Mahmood 1995, *REStat* 77(1):97–103 | OK | Crossref exact (first page 97). Age-gradient claim matches. |
| 30 | Mata & Portugal 1994, *JIE* 42(3):227–245 | OK | Crossref exact (first page 227). Entry-cohort claim matches. |
| 31 | Ofgem data portal: retail market indicators | OK | URL live (200 via redirect to `/news-and-insight/data/data-portal/retail-market-indicators`). Numeric claims re-verified against the archived raw CSV: **40** active (Dec-2015), **70** peak (Mar & Jun 2018 — series maximum), **17** (Dec-2025) ✓. |
| 32 | Ofgem, *State of the Market highlights*, Jan 2026 | MISMATCH (URL) | The publication exists and the quoted figure is verified: the January-2026 *State of the market: energy retail highlights* PDF states "There are **22 active suppliers** in the domestic gas and electricity retail market" ✓. But the cited URL (`…/energy-data-and-research/energy-data-publications`) redirects to a generic data landing page, not the document. Fix URL to `https://www.ofgem.gov.uk/transparency-document/state-market-energy-retail-highlights-january-2026` — see §3, Fix 2. |
| 33 | Ofgem data portal: cap cost components (Direct Debit) | OK (note) | Data re-verified against archived raw CSV: 2021-summer wholesale allowance **£385**, 2021/22-winter **£520**, totals **£1,216** → **£4,059** (Jan–Mar 2023), 24 periods ✓ (matches §3.2 and Appendix B exactly). Note: the cited URL currently 301-redirects to itself for non-JS clients (loops for curl; loads in a browser); the `/news-and-insight/data/data-portal/all-available-charts` variant returns 200 directly. Consider recording the alternate path alongside the archived copy. |
| 34 | The Energy Shop failure list | OK | Live 200. Independently confirmed it carries **both** documented errors exactly as §4.1 states: "Solarplicity 13/08/2019 7,500 **SSE**" and "Toto Energy **18/12/2019**". |
| 35 | EnergyScanner failure list | OK | Live 200. Confirmed it names **SSE** for Solarplicity (second of the "two lists"); dates Toto 23 Oct 2019 (correct). |
| 36 | AquaSwitch failure list | OK | Live 200 (2021–22 events incl. UKEIH per author's archive; page content JS-rendered, not re-parsed here). |
| 37 | Choose.co.uk energy crisis 2021 guide | OK | Live 200. |
| 38 | BusinessEnergyUK failure list | OK | Live 200. Shows Solarplicity → EDF and Toto → October 2019 (consistent with census). |
| 39 | Ofgem data portal: wholesale market indicators | OK | Cited URL returns 200 directly. |
| 40 | Wikipedia/MediaWiki API (infobox founding years) | MISMATCH (count) | API live. The entry says "(**28 suppliers**; CC BY-SA)" but Table 1 and §4.4 say **29** spells with entry year, and `data/processed/km_spells.csv` contains **29** spells, all with `entry_source` = a Wikipedia infobox, 29 unique supplier names. (Possible origin of "28": the raw JSON resolves Avro Energy's infobox to the *Octopus Energy* page, so there are 28 distinct Wikipedia pages behind 29 spells.) Harmonise to 29 (optionally "29 spells from 28 distinct Wikipedia pages") — see §3, Fix 3. |
| 41 | Ofgem press release: Solarplicity → EDF, Aug 2019 | OK | Live; published **16 August 2019**; appoints **EDF Energy** for Solarplicity's 7,500 domestic (+500 business) customers, switch-over 17 August ✓. Fully supports census correction (i) — EDF, not SSE. |
| 42 | Ofgem press release: Toto → EDF, Oct 2019 | OK (note) | Live; published **26 October 2019**; EDF appointed for Toto's **134,000** customers, switch-over 27 October ✓. Establishes October 2019 (refuting the 18-December list error). The specific **23 October** ceased-trading day is established by Ofgem's *separate* release "Ofgem protects customers of failed supplier Toto Energy" (published 23 Oct 2019, verified live: `https://www.ofgem.gov.uk/press-release/ofgem-protects-customers-failed-supplier-toto-energy`). Recommend adding that URL — see §3, Fix 5. |
| 43 | Seabold & Perktold 2010 (statsmodels) | OK | Crossref exact (SciPy Proc., pp 92–96). |
| 44 | Davidson-Pilon 2019 (lifelines), *JOSS* 4(40):1317 | OK | Crossref exact. |
| 45 | Machado, Oliveira & Fernandes 2009, *IEEE TVCG* 15(6):1291–1298 | OK | Crossref exact. |

**Counts: OK 41 · MISMATCH 2 ([32] URL, [40] count) · CLAIM-GAP 1 ([9], minor) · UPGRADE-PROPOSED 1 ([25]).** Plus one in-text pointer error involving [2]/[3] (below), found by the marker-context sweep.

## 3. Summary verdict: **FIXES REQUIRED** (3 required, 4 recommended — all quick edits)

### Required before G3

1. **§2.1 wrong in-text pointer.** "…quantified the detriment from the 'loyalty penalty' and paved the way for the Domestic Gas and Electricity (Tariff Cap) Act 2018 **[2]**." → must be **[3]** (the Act). [2] is the NAO Bulb investigation and cannot support this sentence. (No renumbering consequences: [3] already first appears in §1.)
2. **[32] URL.** Replace the generic `https://www.ofgem.gov.uk/energy-data-and-research/energy-data-publications` with the actual document page: `https://www.ofgem.gov.uk/transparency-document/state-market-energy-retail-highlights-january-2026` (exact title: *State of the market: energy retail highlights*, January 2026). The quoted "22 active suppliers" figure itself is verified in that PDF.
3. **[40] internal inconsistency.** Reference says "28 suppliers"; Table 1, §4.4 and `km_spells.csv` say **29** spells with Wikipedia-sourced entry years. Change to 29 (or "29 spells from 28 distinct Wikipedia pages").

### Recommended (non-blocking)

4. **§5.1 equivalence attribution.** Alongside [25], cite the classical sources for the Poisson-offset ≡ piecewise-exponential-hazard equivalence: Holford (1980), *Biometrics* 36(2):299–305, https://doi.org/10.2307/2529982; and/or Laird & Olivier (1981), *JASA* 76(374):231–240, https://doi.org/10.1080/01621459.1981.10477634 (both verified). [25] supports the offset/IRR machinery but is not the origin of the equivalence result the paper leans on.
5. **Toto day-precision.** §4.1 says "Ofgem's release establishes 23 October 2019"; the cited release [42] (26 Oct) establishes October and the SoLR, but the 23-October day comes from Ofgem's 23-Oct-2019 "protects customers" release. Add that URL to [42] or to the census event row's sources.
6. **§2.1 [9] wording.** "…in Great Britain and elsewhere [9]" — [9] is a Texas study. Reword (e.g. "…exhibit substantial inertia and pay persistent premia on default tariffs [9]; in Great Britain the CMA quantified the resulting detriment [11]") or add a GB inertia source.
7. **NAO precision (optional).** Add report numbers to [1] and [2]: **HC 68** (Session 2022-23) and **HC 1202** (Session 2022-23) respectively.

### No action needed (recorded for the file)

- [4], [6], [7] cited `/publications/...` URLs now 301-redirect to `/decision/...` canonical paths — links work.
- [33] cited URL redirect-loops for plain HTTP clients (browser OK); alternate `/news-and-insight/…` path returns 200.
- Centrica corroboration pages in the author's census log return 403 to scripts (bot protection) but exist (independently corroborated); the author's local archive covers them.
- **No Bank of England / central-bank working papers are cited in this manuscript**, so the programme-wide retitled-published-version check (BoE SWP 852 class of problem) has no targets here.

## 4. Special-attention findings (per dispatch)

- **NAO numbering:** no mis-numbering is possible in this manuscript because it cites no HC numbers; the correct numbers, verified from the report PDFs, are **HC 68** (*The energy supplier market*, Session 2022-23, 22 June 2022) and **HC 1202** (*Investigation into Bulb Energy*, Session 2022-23, March 2023). The failure counts match the NAO exactly: NAO reports 28 suppliers through the SoLR process since July 2021 plus Bulb in special administration ("29 suppliers (domestic and non-domestic)" July 2021–May 2022); the manuscript's census reproduces 28 SoLR events (Aug 2021–Feb 2022, incl. 3 non-domestic) plus Bulb, and its intro figure of 26 domestic failures in the window (25 SoLR + Bulb) is internally consistent.
- **Poisson-offset ≡ piecewise-exponential equivalence [25]:** the equivalence is real, but Cameron & Trivedi is a generalist citation for it; the precise attribution is Holford (1980) / Laird & Olivier (1981) — proposed as an addition (Fix 4), not a correction.
- **Cap-mechanism claims:** every specific mechanism claim traced to [3], [4], [6], [33] checks out against the cited pages and the archived portal data (six-month periods until Oct 2022; quarterly + shorter notice + backwardation in the Aug-2022 decision; allowance/total values £385/£520/£1,216/£4,059 on the restated basis).
- **Ofgem RO-ringfencing decision [7]:** page text matches the manuscript's two claimed elements exactly (RO receipts attributable to domestic supply; enhanced FRP), publication 5 April 2023.
- **Texas/Uri claims [20]–[22]:** metadata exact; Griddy pass-through exposure, days-long scarcity pricing, retailer defaults and the securitisation/uplift mutualisation are all within the cited papers' content.
- **Author's log coverage:** `verified.csv` had no row for reference [5] (Guan et al. 2023) — added in this pass. All other 44 references were present and my independent verdicts (appended columns) agree with the author's log except where flagged above.
