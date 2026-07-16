# Independent Reference-Verification Report — UK-4 "Green Redlining or Rural Reality?"

**Verifier:** dedicated reference-verification agent (independent pass; author's log not trusted, all 38 references re-verified from scratch)
**Date:** 2026-07-15
**Scope:** `manuscript/MANUSCRIPT.md` (38 references) per PAPER-PROTOCOL.md §Research integrity #3 — existence & accuracy, claim-support, upgrade check, formatting, plus a directed adjudication of the Ouazad & Kahn (RFS 2022) retraction question.
**Method:** programmatic marker-order/dangling-entry check; Crossref API metadata pull for all 24 DOI-bearing entries; HTTP resolution of all 17 non-DOI URLs; abstract/full-text content checks for every quantitative or contestable claim (Crossref abstracts, publisher pages, gov.uk pages, legislation.gov.uk regulation text, and full-text extraction of the 82-page PRS government-response PDF); web adjudication of the retraction via the journal of record.

---

## VERDICT: **FIXES REQUIRED — 3 minor fixes, then G3 PASS**

No reference fails existence, accuracy, or claim-support. **36 of 38 are fully verified OK.** Two carry upgrade proposals (one of which — [4] — is a standing-policy requirement, not merely a suggestion) and one formatting fix (missing DOI on [34]). Nothing requires re-analysis or re-wording of results.

| Category | Count | Entries |
|---|---|---|
| OK | 36 | [1]–[3], [5]–[13], [15]–[33], [35]–[38] |
| MISMATCH | 0 | — |
| CLAIM-GAP | 0 | — |
| UPGRADE-PROPOSED | 2 | [4], [14] |

### Required fixes (exact)

1. **[4] Guin & Korhonen SWP 852 → peer-reviewed version (standing-policy requirement).** A peer-reviewed equivalent now exists and states the manuscript's exact claim in its abstract (arrears differential robust to borrower income and LTV controls):
   > Guin, B., Korhonen, P., Moktan, S. (2022). Risk differentials between green and brown assets? *Economics Letters* 213, 110320. https://doi.org/10.1016/j.econlet.2022.110320
   Replace [4] with this entry (optionally retaining SWP 852 as a companion working-paper citation for the fuller analysis). **In-text consequential edit:** §2.2 "Guin and Korhonen show" → "Guin, Korhonen and Moktan show" (and the §1 sentence attributing the finding to "the Bank of England" remains accurate either way).
2. **[34] add the DOI** (protocol: every entry with a DOI where one exists): append `https://doi.org/10.3386/w32117`. Verified via Crossref: Callaway, Goodman-Bacon & Sant'Anna, NBER WP 32117, Feb 2024. It remains an unpublished working paper as of July 2026 (arXiv revisions through Dec 2025; no journal version found), so no venue upgrade is available — citing the WP is correct.
3. **[14] Kaza et al. — replace the SSRN link with the canonical journal URL and add pages.** SSRN returns 403 to non-browser clients and is not the version of record. Verified canonical:
   > Kaza, N., Quercia, R.G., Tian, C.Y. (2014). Home energy efficiency and mortgage risks. *Cityscape* 16(1), 279–298. https://www.huduser.gov/portal/periodicals/cityscpe/vol16num1/ch13.pdf
   (URL resolves 200; the 32%-lower-default-odds finding verified against the article.)

### Optional (not blocking)

- **[26] HM Land Registry PPD:** the S3 website root returns 403 to direct requests (no index document); individual files resolve (verified `pp-2024.csv` → 200). Consider citing the stable landing page https://www.gov.uk/government/collections/price-paid-data in the reference list and keeping the S3 endpoint in `data/raw/MANIFEST.md`.
- **[2] Warm Homes Plan:** page shows "Published: 21 January 2026; Last updated: 18 March 2026". The cited date (21 January 2026) is the correct publication date; optionally note the update in the reference.
- **[16] Munnell et al.:** no DOI exists (AEA did not register pre-1998 DOIs); the IDEAS URL resolves. JSTOR stable URL (https://www.jstor.org/stable/2118254) is an equally acceptable alternative.

---

## Adjudication: Ouazad & Kahn (RFS 2022) — retraction claim **CONFIRMED; exclusion is correct; no orphan-citation**

The author excluded Ouazad & Kahn (2022), "Mortgage Finance and Climate Change: Securitization Dynamics in the Aftermath of Natural Disasters," *Review of Financial Studies* 35(8), 3617–3665 (doi:10.1093/rfs/hhab124), on the ground that it is retracted. Verified directly against the journal of record:

- **Original article** is flagged "RETRACTED" on Oxford Academic (RFS 35(8):3617).
- **Expression of Concern:** *RFS* 37(11):3594, November 2024 (https://academic.oup.com/rfs/article/37/11/3594/7747706), issued while a special committee appointed by the journal's editorial leadership examined whether the main results were correct using the paper's stated methodology and data, following the critique/replication by LaCour-Little, Pavlov & Wachter ("Adverse Selection and Climate Risk: A Response to Ouazad and Kahn (2022)," *RFS* 2024).
- **Retraction notice:** *RFS* 38(5):1594, published online 23 January 2025 (https://academic.oup.com/rfs/article/38/5/1594/7986119).

**Finding:** the retraction claim is **correct**; the paper must not be cited as evidence, and the author's exclusion decision stands. **Orphan-citation check:** a programmatic scan of the manuscript body finds no securitization, hurricane, natural-disaster, or GSE-credit-risk-transfer claims (zero hits for `securiti|hurricane|natural disaster` in MANUSCRIPT.md). The climate-finance strand (§2.3) rests on Garbarino & Guin [18] (flood-risk lending) and Bernstein et al. [19] (sea-level-rise capitalisation), neither of which traces intellectually to Ouazad & Kahn. No idea in the manuscript requires attribution to the retracted paper.

---

## Formatting checks (programmatic)

- **Order of appearance:** first appearances run strictly [1]→[38]. **PASS.**
- **Dangling markers (used but not listed):** none. **PASS.**
- **Unused entries (listed but never cited):** none. **PASS.**
- **DOIs:** present for all 24 entries with registered DOIs except [34] (fix #2 above). [1]–[3], [7], [24]–[32] are regulations, policy documents, and datasets with no DOI (stable URLs verified); [16] has no DOI in existence; [4]/[14] are covered by fixes #1/#3.

---

## Per-reference verdict table

Existence = URL/DOI resolves and bibliographic metadata (authors, year, title, venue, volume/pages) match the source of record. Claim = every in-text sentence carrying the marker is supported by the source.

| # | Reference (short) | Existence & accuracy | Claim-support | Verdict |
|---|---|---|---|---|
| 1 | DESNZ/MHCLG PRS gov. response, 21 Jan 2026 | PDF resolves (200); 82 pp; published 21 Jan 2026 (gov.uk consultation outcome page) | Full-text verified: EPC-C-equivalent from **1 Oct 2030**; **£10,000** cost cap; **Property Value Adjustment** for properties < **£100,000** (spend capped at 10% of value); SI aimed to come **into force 2027**; dual-metric standard with **fabric first**; England & Wales | **OK** |
| 2 | HM Government, Warm Homes Plan (2026) | Page resolves; **Published 21 January 2026** (updated 18 Mar 2026) | Confirms EPC C across 2 metrics by Oct 2030, £10k cap; published alongside [1] | **OK** |
| 3 | Green Finance Institute, Green Mortgages directory | Page resolves; directory table present (updated Mar 2026) | Page states verbatim growth "from 4 in 2019 to 90+ today" — matches "four in 2019 to more than ninety" | **OK** (website permitted: market fact with no academic equivalent) |
| 4 | Guin & Korhonen (2020), BoE SWP 852 | BoE page + PDF resolve; metadata correct | SWP 852 supports the claim (arrears lower for efficient properties, robust to income & LTV) — but a **peer-reviewed equivalent now exists**: Guin, Korhonen & Moktan (2022), *Econ. Letters* 213, 110320, whose abstract states the identical result | **UPGRADE-PROPOSED** (required fix #1) |
| 5 | Bell, Battisti & Guin (2023), Econ. Letters 230, 111212 | Crossref exact match (title, authors, vol, art. no.) | Title/content = the cited claim (no EE pricing before climate-related regulation) | **OK** |
| 6 | Aaronson, Hartley & Mazumder (2021), AEJ:Policy 13(4), 355–392 | Crossref exact match | Abstract: "meaningful and lasting effects … through reduced credit access and subsequent disinvestment" — supports persistence-through-credit-channel claims in §1, §2.3, §7.1 | **OK** |
| 7 | SI 2015/962 | legislation.gov.uk resolves; correct instrument | Reg 23 verified: no new tenancy of sub-standard domestic property from **1 Apr 2018**; no continued letting from **1 Apr 2020**; band-E floor; non-domestic 2023 date sits in the non-domestic chapter as the manuscript states | **OK** |
| 8 | Ferentinos, Gibberd & Guin (2023), Energy Econ. 120, 106555 | Crossref exact match | Publisher abstract: affected properties' prices fell "about £5,000 to £9,000" relative to unaffected — matches manuscript's £5,000–£9,000 | **OK** |
| 9 | Brounen & Kok (2011), JEEM 62(2), 166–179 | Crossref exact match | Canonical Netherlands EU-label adoption + capitalisation study — supports §2.1 sentence | **OK** |
| 10 | Fuerst et al. (2015), Energy Econ. 48, 145–156 | Crossref exact match | Abstract: A/B sell at **5%** premium (C 1.8%) relative to D; discounts below D in the paper — matches "premia of around 5% relative to D, with discounts below D" | **OK** |
| 11 | Fuerst et al. (2016), Energy Policy 92, 20–33 | Crossref exact match | Abstract: **E −3.6%, F −6.5%** discounts vs band D — matches exactly | **OK** |
| 12 | Hyland, Lyons & Lyons (2013), Energy Econ. 40, 943–952 | Crossref exact match | Sale **and rental** price capitalisation in Ireland — matches | **OK** |
| 13 | Aydin, Brounen & Kok (2020), JUE 117, 103243 | Crossref exact match | IV design (quasi-experimental) confirming capitalisation not purely selection — matches §2.1 | **OK** |
| 14 | Kaza, Quercia & Tian (2014), Cityscape 16(1) | Real; correct venue; **pages 279–298 missing**; SSRN URL 403s to non-browser clients | 32% lower default odds for ENERGY STAR homes — supports "default less" | **UPGRADE-PROPOSED** (required fix #3: HUD canonical URL + pages) |
| 15 | Billio et al. (2022), JREFE 65(3), 419–450 | Crossref match (online-first 2021; print issue 2022 as cited) | Abstract: efficiency associated with lower default probability (Dutch loan-level) — matches | **OK** |
| 16 | Munnell et al. (1996), AER 86(1), 25–53 | IDEAS metadata exact match (authors in order, vol/issue/pages); no DOI exists | Verified: minority denial-rate gap **persists after creditworthiness controls** ("important, though significantly diminished, role") — the csv claim and the §2.3 "template" framing are both accurate | **OK** |
| 17 | Nguyen (2019), AEJ:Applied 11(1), 1–32 | Crossref exact match | Abstract: closings → persistent, highly localised lending declines — supports "branch-level contractions … persistent local effects" | **OK** |
| 18 | Garbarino & Guin (2021), JFS 54, 100874 | Crossref exact match | Lenders did not mark down valuations/lending after flood events — supports "failed to reprice flood risk" | **OK** |
| 19 | Bernstein, Gustafson & Lewis (2019), JFE 134(2), 253–272 | Crossref exact match | SLR-exposed coastal properties trade at a discount — supports qualitative in-text claim | **OK** |
| 20 | Gillingham, Harding & Rapson (2012), Energy J. 33(2), 37–62 | Crossref exact match | Abstract: split-incentive market failures; rentals less likely insulated — supports under-provision claim | **OK** |
| 21 | Petrov & Ryan (2021), Energy Policy 157, 112458 | Crossref exact match | Landlord–tenant gap persists under mandatory disclosure (Ireland) — matches | **OK** |
| 22 | Roberts, Vera-Toscano & Phimister (2015), Energy Policy 87, 216–223 | Crossref exact match | Rural fuel poverty qualitatively distinct; rural fuel-poor more exposed to price shocks — supports §2.4, §6.1, §7.2 | **OK** |
| 23 | Fowlie, Greenstone & Wolfram (2018), QJE 133(3), 1597–1644 | Crossref exact match | Realised savings far below engineering projections (costs ≈ 2× savings) — matches both uses | **OK** |
| 24 | SI 2019/595 | legislation.gov.uk resolves; correct instrument | Verified: **£3,500 (inc. VAT)** cost cap for the domestic E-floor | **OK** |
| 25 | MHCLG EPC live tables (D1/EB1, revised 19 May 2026) | Page resolves; **both D1 and EB1 listed**; page confirms tables "revised on the 19 May 2026 due to a processing error for allocating local authorities" | Matches the manuscript's vintage disclosure exactly (incl. the 23 Apr 2026 first-release bulletin) | **OK** |
| 26 | HMLR Price Paid Data (S3 endpoint) | Files resolve (pp-2024.csv → 200); bucket root 403s (no index) — expected S3 behaviour | Data source; provenance in MANIFEST | **OK** (optional: cite gov.uk PPD collection landing page) |
| 27 | MHCLG English IoD 2019 | Page resolves (200) | Data source | **OK** |
| 28 | MoJ possession statistics Jan–Mar 2026 | Page resolves (200); release slug matches | Data source (LA CSV, 2003–2026Q1) | **OK** |
| 29 | UK Finance postcode-sector lending (Q4 2021 final) | Page WAF-blocks non-browser clients (403) — documented; prior audit tied mirror content to canonical page totals (GB £1,135.9bn / NI £22.4bn to £0.1bn) in a real browser | Data source; discontinuation after Q4 2021 (published 1 Jul 2022) consistent with page | **OK** (keep the reuse-terms-pending caveat as worded) |
| 30 | London Datastore mirror | Page resolves (200) | Mirror provenance; content-verification documented in audit | **OK** |
| 31 | ONS Postcode Directory (Feb 2026), geoportal | Page resolves (200) | Data source (sector→LAD, RUC11, WIMD ranks) | **OK** |
| 32 | MHCLG Dwelling Stock Estimates, 31 Mar 2024 | Page resolves; states **25.6 million** dwellings | Matches "approximately 25.6 million" benchmark for the certificate-denominator caveat | **OK** |
| 33 | Hardy & Glew (2019), Energy Policy 129, 1168–1178 | Crossref exact match | Abstract: **27%** of EPCs flagged; estimated true error rate **36–62%** — supports "imperfect measurements" (and the csv claim) | **OK** |
| 34 | Callaway, Goodman-Bacon & Sant'Anna, NBER WP 32117 (2024) | Verified: WP 32117, Feb 2024, correct authors/title; still unpublished (Jul 2026) | Paper shows continuous-treatment TWFE needs stronger parallel-trends assumptions and averages heterogeneous effects in hard-to-interpret ways — precisely the §5 inference-discipline claim | **OK** — formatting fix: add DOI 10.3386/w32117 |
| 35 | Roth (2022), AER:Insights 4(3), 305–322 | Crossref exact match | Abstract: pre-trend tests low-powered; conditioning on passing distorts inference — supports §5 and §8 | **OK** |
| 36 | Malani & Reif (2015), JPubE 124, 1–17 | Crossref exact match | Anticipation of pre-announced policy ≈ pre-trend in event studies (tort reform) — supports all three uses | **OK** |
| 37 | Best & Kleven (2018), REStud 85(1), 157–193 | Crossref match (online 2017; print issue 2018 as cited) | UK stamp-duty notches/stimulus cause large transaction re-timing — supports SDLT-exclusion motivation | **OK** |
| 38 | Besley, Meads & Surico (2014), JPubE 119, 61–70 | Crossref exact match | Stamp-duty holiday shifted timing/prices — supports SDLT robustness treatment | **OK** |

---

## Notes for the record

- The two apparent year discrepancies surfaced by Crossref ([15] "2021", [37] "2017") are online-first dates; the manuscript correctly cites the print issues (JREFE 65(3) 2022; REStud 85(1) 2018). Not mismatches.
- Claim-check highlights beyond metadata: the MEES capitalisation citations ([8], [10], [11]) were verified against publisher abstracts to the stated figures (£5,000–£9,000; ~5% A/B premium vs D; E −3.6% / F −6.5%); the [1] policy details were verified against the full extracted text of the 82-page government-response PDF, including the PVA mechanics (10%-of-value spend requirement below £100,000).
- `references/verified.csv` now carries three independent columns (`independent_verdict`, `independent_check_date`, `independent_notes`) recording this pass row-by-row.
- After fixes #1–#3 land (one reference swap + in-text author names, one DOI addition, one URL/pages correction), this manuscript's reference apparatus meets the G3 bar. Re-run the marker-order check after the [4] swap (no renumbering is needed — the swap is in-place).
