# Independent Reference Verification Report — UK07

**Manuscript:** `manuscript/MANUSCRIPT.md` (G3 draft, 2026-07-15, 46 references)
**Verifier:** dedicated reference-verification agent (independent pass; author's `verified.csv` not relied upon)
**Date:** 2026-07-15
**Method:** every DOI resolved via Crossref API (metadata compared field-by-field against the reference list); abstracts obtained from Crossref/Semantic Scholar/OpenAlex/IDEAS-RePEc/publisher pages and checked against every in-text use of each marker; arXiv preprint verified via arXiv API; all 12 URL sources fetched and content-checked; citation order and list integrity checked by script.

---

## 1. Formatting and integrity checks (all pass)

| Check | Result |
|---|---|
| First-appearance order of markers [1]–[46] strictly increasing | **PASS** (script-verified: 1,2,…,46 in order) |
| Every reference cited at least once in the body | **PASS** (no unused entries) |
| Every in-text marker has a list entry | **PASS** (no dangling markers; none in appendix) |
| Reference list numbered 1–46, complete | **PASS** |
| DOIs present where they exist | **PASS** for all 32 journal articles. Optional: add arXiv DOI `10.48550/arXiv.2607.04781` to [13]. [33] is a monograph (ISBN, no article DOI — acceptable). [35]–[46] are legislation/regulatory/data sources with no DOIs. |

## 2. Per-reference verdicts

Verdicts: **OK** = existence, metadata, and claim-support all confirmed. **MISMATCH** = bibliographic error. **CLAIM-GAP** = cited source does not support the specific claim. Notes flag borderline-but-acceptable support.

| # | Reference (short) | Existence/metadata | Claim-support | Verdict |
|---|---|---|---|---|
| 1 | Sensfuß et al. 2008, Energy Policy 36(8) | Crossref ✓ exact | Merit-order effect claims — definitional to the paper ✓ | OK |
| 2 | Hirth 2013, Energy Econ 38 | Crossref ✓; published title incl. quirky subtitle "…solar wind power variability…" matches ScienceDirect exactly | Abstract confirms wind value factor 110% → 50–80% at 30% penetration ✓ | OK |
| 3 | López Prol et al. 2020, Energy Econ 85 | Crossref ✓ | Abstract: cannibalisation, California CAISO ✓ | OK |
| 4 | Würzburg et al. 2013, Energy Econ 40(S1) | Crossref ✓ (vol 40, S159–S171) | Abstract: merit-order survey + DE/AT evidence ✓ | OK |
| 5 | Zipp 2017, Renew Energy 113 | Crossref ✓ | Abstract: German–Austrian market, declining market revenues for wind/PV ✓ | OK |
| 6 | Clò et al. 2015, Energy Policy 77 | Crossref ✓ | Abstract confirms €2.3/MWh (solar) and €4.2/MWh (wind) exactly ✓ | OK |
| 7 | Stiewe et al. 2025, Energy Econ 143 | Crossref ✓ (authors, vol, art. 108251) | Abstract confirms "just above 1 pp" wind / "almost 4 pp" solar per pp domestic+neighbour penetration ✓ | OK |
| 8 | Nicolosi 2010, Energy Policy 38(11) | Crossref ✓ | Abstract: inflexibility, negative price regime, German extreme events ✓ | OK |
| 9 | Fanone et al. 2013, Energy Econ 35 | Crossref ✓ | Abstract: models negative spikes as structural feature ✓ | OK |
| 10 | De Vos 2015, Electr J 28(4) | Crossref ✓ | Abstract: negative prices driven by system constraints **and support mechanisms for wind/PV** ✓ | OK |
| 11 | Steffen 2018, Energy Econ 69 | Crossref ✓ | Abstract confirms PF dominance in low-risk jurisdictions, debt-overhang driver, non-utility sponsors ✓ | OK |
| 12 | Kleimeier & Megginson 2000, JACF 13(1) | Crossref ✓ | Abstract: PF loans distinct, cash-flow-based credits ✓ | OK |
| 13 | Bartolini et al. 2026, arXiv:2607.04781 | arXiv API ✓ (title, 3 authors, 2026-07-06, q-fin.PR) | Abstract contains "yet to be explored" + dual price/volume uncertainty — supports intro and §2/§3/§7.3 uses ✓. *Optional: add DOI 10.48550/arXiv.2607.04781.* | OK |
| 14 | McDonald & Siegel 1986, QJE 101(4) | Crossref ✓ (p. 707–) | Canonical option-to-wait claim ✓ | OK |
| 15 | Joskow 2011, AER 101(3) | Crossref ✓ | Abstract: LCOE inappropriate for intermittent techs; value depends on when output occurs ✓ | OK |
| 16 | Brown & Reichenberg 2021, Energy Econ 100 | Crossref ✓ | Abstract: decline is artefact of forcing capacity vs CO₂ pricing ✓ | OK |
| 17 | Green & Vasilakos 2010, Energy Policy 38(7) | Crossref ✓ | Abstract: GB 2020 wind, higher price volatility, above-average wind → below-average prices ✓ (note: paper also finds wind revenues near base-load in competitive case; manuscript's direction claim is supported) | OK |
| 18 | Staffell & Pfenninger 2018, Energy 145 | Crossref ✓ | Abstract: weather impact on GB supply/demand ✓ | OK |
| 19 | Schlecht et al. 2024, Energy Policy 186 | Crossref ✓ (title with "differences" confirmed) | Abstract: conventional CfDs distort dispatch/investment; proposes financial CfDs ✓ | OK |
| 20 | Veenstra & Mulder 2024, Energy Econ 136 | Crossref ✓ | Abstract: analyses CfD **design elements**, distortion trade-offs ✓ — but neither [19] nor [20] proposes a "**capability-based**" variant; that term is unsupported by the cited pair | **CLAIM-GAP (minor)** |
| 21 | Beiter et al. 2024, Nat Energy 9, 20–26 | Nature ✓ (online 5 Dec 2023; print issue Jan 2024, vol 9 pp 20–26 — citing 2024 is correct by issue) | Abstract: CfD's primary role is risk management/market creation; enables financing ✓ | OK |
| 22 | Newbery 2016, Energy Policy 94 | Crossref ✓ | Abstract centres on capacity auctions; "missing markets" rationale supports the long-term-contract defence, but the CfD-specific cost-of-capital claim rests on [21]. Acceptable as a secondary cite. | OK (note) |
| 23 | Grubb & Newbery 2018, Energy J 39(6), 1–26 | Crossref ✓ | Abstract: EMR 2013, CfD + capacity auctions, finance rationale ✓ | OK |
| 24 | Onifade 2016, Energy Policy 95 | Crossref ✓ | Abstract: CfD+CM hybrid scheme description ✓ | OK |
| 25 | Bunn & Yusupov 2015, Energy Policy 82 | Crossref ✓ | Abstract: RO→CfD transition, risk/return of renewables ✓; §7.2 use (RO context) acceptable | OK |
| 26 | Welisch & Poudineh 2020, Renew Energy 147 | Crossref ✓ | Abstract: UK CfD auction design/outcomes ✓ | OK |
| 27 | Jansen et al. 2020, Nat Energy 5 | Crossref + Nature ✓ | Abstract: bids fell 11.9%/yr 2015–19; DE/NL subsidy-free; UK 2019 potentially negative-subsidy ✓ | OK |
| 28 | Fabra 2023, Energy Econ 126 | Crossref + publisher ✓ | Crisis-driven market-design debate incl. CfDs/PPAs ✓ | OK |
| 29 | Corielli et al. 2010, JMCB 42(7) | Crossref ✓ | Abstract: >1,000 deals, nonfinancial contracts as risk/agency control priced into spreads and leverage ✓ | OK |
| 30 | Byoun & Xu 2014, J Corp Fin 26 | Crossref ✓ | Abstract: offtake/concession contracts vs governance structures — substitution reading supported ✓ | OK |
| 31 | Egli et al. 2018, Nat Energy 3 | Crossref + Nature ✓ | Abstract: financing conditions (margins, tenors, DSCRs) for German PV/wind improved with experience ✓ | OK |
| 32 | Steffen 2020, Energy Econ 88 | Crossref ✓ | Abstract confirms offshore wind has highest cost of capital of the three techs ✓; the "**largest single lever on renewable competitiveness**" phrasing is stronger than this source states — see advisory note A2 | OK (note) |
| 33 | Dixit & Pindyck 1994 (book) | Princeton UP monograph, ISBN ✓ | Canonical real-options treatment ✓ | OK |
| 34 | Boomsma et al. 2012, EJOR 220(1) | Crossref ✓ | Abstract: timing + capacity under support schemes, **including uncertainty about scheme change** ✓ | OK |
| 35 | Energy Act 2013 c.32 | legislation.gov.uk ✓ (Part 2 Ch.2, ss.6–26: CfDs and counterparty) | Statutory basis ✓ | OK |
| 36 | DESNZ AR7 results (accessible webpage) | gov.uk ✓ (published 14 Jan 2026, updated 10 Feb 2026) | Offshore £65.45/£64.23 (2012) = £91.20/£89.49 (2024); 8,245 MW; both price bases ✓. Capacity-weighted £90.91 (2024 base) reproduces exactly. Page covers **offshore only** — consistent with how [36] is used (AR7 onshore/solar figures in §6.4/Table A1 are sourced from the LCCC register, not [36]) | OK |
| 37 | BEIS AR3 results | gov.uk ✓ (20 Sep 2019, rev. 11 Oct 2019) | Offshore clearing £39.65 (2023/24) and £41.611 (2024/25), 2012 prices; 5,466 MW; project list incl. Dogger Bank phases, Sofia, Seagreen, Forthwind ✓ | OK |
| 38 | DESNZ AR6 results PDF | asset URL ✓ (3 Sep 2024; text-extracted) | Offshore £58.87; offshore permitted-reduction £54.23; floating 400 MW @ £139.93 (GreenVolt); onshore £50.90; solar £50.07 — all 2012 prices ✓ | OK |
| 39 | Frontier Economics, "Impact of negative pricing on renewable support" | URL live ✓, but page is **undated**; content discusses the March 2020 consultation as current → article is ~2020, **not 2023** as cited | §3 use (six-hour rule from AR2; AR4 any-hour rule) **supported** ✓. §7.1 use — "AR2 generators cutting output by 77–92% during qualifying periods [39]" — **NOT in this source** (checked twice, full text). The 77–92% finding is from **Van Steenberghe & Ovaere (2025)**, "Market inefficiencies in renewable support policies: Evidence from offshore wind Contracts for Difference in Great Britain", Ghent University FEB Working Paper 2025/1124 (Oct 2025; R&R at *JAERE*) — verified in the WP PDF: "generators awarded a CfD in Allocation Round (AR) 2 reduce generation by 77-92% when prices are negative for six or more consecutive hours" | **MISMATCH (year) + CLAIM-GAP (misattributed finding)** |
| 40 | BEIS 2020 CfD amendments — govt response | gov.uk ✓ (consultation 2 Mar–29 May 2020; response 24 Nov 2020) | Confirms extension to any negative day-ahead hour for AR4+ ✓ | OK |
| 41 | SSE Seagreen press release | sse.com ✓ (17 Oct 2023) | 1.1 GW (1,075 MW), all 114 turbines fully operational ✓ (release does not mention the CfD — manuscript only uses operational status, fine) | OK |
| 42 | LCCC Data Portal — Actual CfD Generation | dp.lowcarboncontracts.uk ✓ | Unit-level generation, payments, BMRP/IMRP; **OGL v3 stated on page** ✓. Note A3: portal says "updated daily"; manuscript §1/§7.4 say "updated weekly" — verify wording | OK (note) |
| 43 | OGL v3.0, National Archives | ✓ | Attribution statement matches manuscript's licence wording ✓ | OK |
| 44 | Elexon BMRS licence page | URL exists (Cloudflare-blocked to bots); licence terms confirmed via Elexon licence text: attribution "Contains BMRS data © Elexon Limited copyright and database right [year]", no-endorsement clause ✓ | Manuscript's Elexon attribution and no-endorsement statement conform ✓ | OK |
| 45 | DESNZ REPD quarterly extract | gov.uk ✓ (Q1 2026 available; ≥150 kW threshold stated — was 1 MW until 2021; OGL v3) | Supports provenance + ≥150 kW caveat ✓ | OK |
| 46 | Modo Energy negative-prices article | URL live ✓, publisher/date ✓ (18 Sep 2024) — but the page at the cited URL is titled "**Negative prices: Why do they happen and why will they continue to grow?**", not "Negative prices: what do they mean for battery energy storage?" as listed | N2EX counts at the cited URL: 29 (2022), 107 (2023), 149 (Jan–Sep 2024) — matches §4's cross-check ✓ | **MISMATCH (title)** |

## 3. Required fixes (G3-blocking)

**F1. [39] — misattributed quantitative finding (§7.1).** The sentence "the behavioural response is already documented for the six-hour rule, with AR2 generators cutting output by 77–92 % during qualifying periods [39]" attributes to the Frontier Economics article a result it does not contain. The result is from:

> Van Steenberghe, M., Ovaere, M., 2025. Market inefficiencies in renewable support policies: Evidence from offshore wind Contracts for Difference in Great Britain. Ghent University Faculty of Economics and Business Administration Working Paper 2025/1124, October 2025. https://wps-feb.ugent.be/Papers/wp_25_1124.pdf (RePEc: https://ideas.repec.org/p/rug/rugwps/25-1124.html; under revise-and-resubmit at the Journal of the Association of Environmental and Resource Economists — check for a published version before submission).

Add this as a new reference for the 77–92% claim (append and renumber per order of appearance — it would first appear in §7.1, i.e., after current [45]/[46] first uses; renumbering check required after the edit). Keep [39] for the six-hour-rule institutional description in §3, which it does support.

**F2. [39] — year.** The reference list dates the Frontier Economics article 2023. The page is undated and its content (the March 2020 proposal discussed as pending) indicates ~2020. Change to "Frontier Economics, 2020" or "n.d. (accessed 15 July 2026)".

**F3. [46] — title.** The article at the cited Modo Energy URL is titled "Negative prices: Why do they happen and why will they continue to grow?" (18 September 2024). Either correct the title in the reference list or, if the intended source is a different Modo piece with the battery-storage title, correct the URL. The negative-hour counts used in §4 are present at the currently cited URL, so correcting the title is the minimal fix.

**F4. [19,20] — unsupported term (§2).** "…proposes financial or capability-based variants [19,20]": [19] proposes financial CfDs; [20] analyses design elements and quantifies distortion trade-offs; neither proposes a "capability-based" variant. Either reword (e.g., "proposes financial variants and quantifies the design trade-offs [19,20]") or add a source that actually develops capability-based CfDs (e.g., the DESNZ REMA consultation documents) for that term.

## 4. Advisory notes (not G3-blocking)

- **A1. [21] Beiter et al.** Published online 5 Dec 2023; print issue Nature Energy 9(1), Jan 2024, pp. 20–26. Citing 2024 matches the issue of record — no change needed; do not "fix" this to 2023.
- **A2. [32] Steffen 2020.** "the cost of capital … is both the largest single lever on renewable competitiveness and systematically highest for offshore wind [32]": the second half is verified; "largest single lever" is stronger than the cited source states. Soften, or add Hirth & Steffen (2016), "The role of capital costs in decarbonizing the electricity sector", Environ. Res. Lett. 11(11) 114010, https://doi.org/10.1088/1748-9326/11/11/114010, which directly supports the dominance-of-capital-costs claim (also usable at the "[21,22]" sentence in §2).
- **A3. [42] update frequency.** The LCCC portal states the dataset is updated daily; the manuscript says "updated weekly" (§1, §7.4). Verify against the portal metadata and align.
- **A4. [13] arXiv.** Add DOI 10.48550/arXiv.2607.04781 for completeness; re-check closer to submission whether the preprint has been published.
- **A5. [22] Newbery 2016.** Support for the CfD risk-transfer/cost-of-capital sentence is indirect (missing-markets rationale). Acceptable as secondary cite; no change required.
- **A6. Upgrade scan.** No predatory or weak-venue citations found (venues: Energy Economics, Energy Policy, Nature Energy, AER, QJE, EJOR, JMCB, JCF, JACF, Renewable Energy, Energy, The Energy Journal, The Electricity Journal). Website/report citations ([36]–[46]) are all regulation, datasets, or market facts with no peer-reviewed equivalent, per protocol. The one genuine upgrade is F1's working paper for the behavioural finding (peer-reviewed version pending — re-verify at G4/G5).

## 5. Verdict

**FIXES REQUIRED before G3.** 42 of 46 references verify clean on existence, metadata, and claim-support. Three references need correction (one substantive misattribution [39]/F1–F2; one title error [46]/F3; one wording-level claim gap [20]/F4). Formatting, ordering, and DOI coverage all pass. After F1–F4 are applied (and the renumbering re-checked), the reference apparatus meets the protocol's G3 standard.
