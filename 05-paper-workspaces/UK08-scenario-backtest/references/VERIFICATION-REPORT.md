# Independent Reference-Verification Report — UK08 (G3 gate pass)

**Manuscript:** `manuscript/MANUSCRIPT.md` (G3 working draft, 2026-07-15), 35 references, superscript order-of-appearance style.
**Verifier:** dedicated reference-verification agent (independent of the author's `verified.csv`), 2026-07-15.
**Method:** every DOI resolved via Crossref API and metadata (authors, title, venue, volume, pages, year) compared field-by-field against the reference list; every URL fetched (HTTP status + page/PDF title); claim-support checked against the source text itself (CBES results PDF downloaded and page-pins verified; BIS/ECB/NY Fed/IFoA PDFs downloaded and grepped; GOV.UK/NGFS/ONS/legislation.gov.uk page text extracted; NBER/OFR abstracts checked); four independent web-search sweeps for counterexamples to the gap claim; Crossref bibliographic searches for peer-reviewed versions of both cited working papers.

---

## Per-reference verdicts

| # | Reference (short) | Resolves | Metadata | Claim-support | Verdict |
|---|---|---|---|---|---|
| 1 | Bank of England (2022), CBES Results | Yes (page + PDF, 78 pp.) | Title/date exact; published 24 May 2022 | Chart 4.4 on **p. 43** ✓; NGFS "starting point… not identical" on **p. 21** ✓; "around a third of banks' total provisions… around 14% of banks' total corporate exposures" on p. 42 ✓; "will not be used to set capital requirements" ✓; fixed balance sheet ✓; 30-year horizon ✓; launch June 2021 ✓ | **OK** |
| 2 | Bank of England (2021), Key elements | Yes | Title/date exact (8 June 2021) | 3 scenarios, 30 years, largest UK banks & insurers, exploratory, "will not be used by the Bank to set capital requirements" — all on page ✓ | **OK** |
| 3 | NGFS (2021), Climate Scenarios Phase II | Yes | The un-suffixed slug is the June 2021 Phase II publication page (Phase III–V carry suffixed slugs; page serves `ngfs_climate_scenarios_phase2_june2021.pdf`) | Supports Net Zero 2050 / Delayed Transition / Current Policies underpinning ✓ | **OK** |
| 4 | Baudino & Svoronos (2021), FSI Insights 34 | Yes (page + PDF) | Authors/title/no. exact; note: dated **July 2021** | Source compares **three** completed pilot exercises (BdF/ACPR, DNB, BoE/PRA) and notes more are planned; it does **not** support "run by more than a dozen authorities" | **CLAIM-GAP** (fix 1) |
| 5 | ECB (2022), 2022 Climate Risk Stress Test | Yes (PDF) | "2022 climate risk stress test, July 2022" ✓ | Parallel supervisory exercise testing banks' own capabilities ✓ | **OK** (fix 3: add DOI 10.2866/97350, found in report imprint) |
| 6 | Borio, Drehmann & Tsatsaronis (2014), JFS 12, 3–15 | DOI ✓ | Crossref exact match | "ill-suited to early warning" — the paper's thesis ✓ | **OK** |
| 7 | Alfaro & Drehmann (2009), BIS QR | Yes (page + PDF) | Title/issue exact | PDF: "In nearly 70% of all cases, the hypothetical stress scenarios fall short of the severity of actual events"; "for none of the 11 countries that have experienced a banking crisis after 2007 do our stress tests anticipate the severe drop in GDP" — supports both [6,7] sentences ✓ | **OK** |
| 8 | Philippon, Pessarossi & Camara (2017), NBER WP 23083 | DOI ✓ | Crossref exact (authors, 2017) | NBER abstract: "stress tests are informative and unbiased on average. Model-based losses are good predictors of realized losses" — matches §1 and §2.3 wording ✓. Upgrade check: **no journal version exists** (Crossref bibliographic search) — WP citation with DOI is correct as-is | **OK** |
| 9 | Frame, Gerardi & Willen (2015), FRB Boston WP 15-4 | Yes | Page title/WP no. exact | OFHEO static model/scenario underpredicting GSE losses — exactly the WP's subject ✓ | **OK** — see flagged-caveat assessment below |
| 10 | Glasserman & Tangirala (2016), JAI 18(4), 82–97 | DOI verified: **10.3905/jai.2016.18.4.082** (Crossref: JAI 18(4), 82–97, 2016 — exact) | Exact | OFR/JAI abstract: 2013–2014 projected losses "nearly perfectly correlated" across rounds; predictability = lower information value ✓ | **UPGRADE-PROPOSED** (fix 2: add the DOI; the cited pm-research URL redirect-loops for non-browser clients) |
| 11 | Acharya et al. (2023), ARFE 15, 291–326 | DOI ✓ | Crossref exact (7 authors match) | Full text (NY Fed SR 977 twin) contains **zero** occurrences of "backtest"; "validation" appears only in the sense of validating the CRISK factor construction, never validation of exercises against realised outcomes — supports "validation not at all" ✓ | **OK** |
| 12 | DESNZ, Quarterly Energy Prices table 3.4.1 | Yes | GOV.UK page title matches; table 3.4.1 named on page | Shock-dating source ✓ | **OK** |
| 13 | Insolvency Service (2026), Company Insolvency Statistics May 2026 | Yes | Page "Company insolvencies, May 2026", published 19 June 2026; attachments titled "… — Company Insolvency Statistics May 2026" as cited | "Record-level data for England Wales and Scotland" ZIP listed ✓; long-run series + methodology present; bulk CVLs, Administration-to-CVLs, and Moratoriums carried as separate series, consistent with §4.2's count-definition description ✓ | **OK** |
| 14 | EBRS guidance | Yes (archived "[Withdrawn]" — scheme closed) | — | Page: "The Energy Bill Relief Scheme ran from **1 October 2022 to 31 March 2023**" ✓ | **OK** |
| 15 | EBDS guidance | Yes (archived "[Withdrawn]") | — | Page: "ran for 12 months from **1 April 2023 to 31 March 2024**"; ETII "higher level of support" ✓ | **OK** |
| 16 | Corporate Insolvency and Governance Act 2020 (c. 12) | Yes | legislation.gov.uk contents exact | Act contains statutory-demand prohibition and winding-up-petition restrictions (Sch. 10) ✓. Note: the **March 2022** end-date derives from amending SIs (tapered regime to 31 Mar 2022), not the Act's original text — manuscript wording is factually correct; optional supplementary cite (see fix 6c) | **OK** (minor note) |
| 17 | Battiston et al. (2017), Nat. Clim. Change 7, 283–288 | DOI ✓ | Crossref exact (incl. Schütze) | Network climate stress test; sectoral unevenness; amplification ✓. Nitpick: application is to the largest listed **EU/European** banks — "euro-area" in §2.1 is a hair loose (optional) | **OK** |
| 18 | Monasterolo (2020), ARRE 12, 299–320 | DOI ✓ | Exact | Survey ✓ | **OK** |
| 19 | Campiglio et al. (2018), Nat. Clim. Change 8, 462–468 | DOI ✓ | Exact | Framing paper ✓ | **OK** |
| 20 | Vermeulen et al. (2021), Ecol. Econ. 190, 107205 | DOI ✓ | Exact | DNB energy-transition stress test ✓ | **OK** |
| 21 | Alogoskoufis et al. (2021), ECB OP 281 | Yes (PDF) | All nine authors verified against PDF title page; Sept 2021 | "millions of companies worldwide" supports "covering millions of firms" ✓ | **OK** (fix 4: add DOI 10.2866/460490, found in imprint) |
| 22 | Reinders, Schoenmaker & van Dijk (2023), JIMF 131, 102797 | DOI ✓ | Exact | Contingent-claims mapping ✓ | **OK** |
| 23 | Pindyck (2013), JEL 51(3), 860–872 | DOI ✓ | Exact | "close to useless" is Pindyck's own phrase ✓ | **OK** |
| 24 | Chenet, Ryan-Collins & van Lerven (2021), Ecol. Econ. 183, 106957 | DOI ✓ | Exact | Radical uncertainty / precaution ✓ | **OK** |
| 25 | Fiedler et al. (2021), Nat. Clim. Change 11, 87–94 | DOI ✓ | Exact | Analytics outrunning science ✓ | **OK** |
| 26 | Trust et al. (2023), Emperor's New Climate Scenarios | Yes (PDF) | PDF title page: authors Sandy Trust, Sanjay Joshi, Tim Lenton, Jack Oliver; July 2023 — exact | Regulatory scenarios may understate risk; benign outputs from severe narratives ✓ | **OK** |
| 27 | NGFS (2025), Short-term Climate Scenarios | Yes | Page: "released on 7th May 2025 … the first publicly available tool … near-term impacts" | "First", May 2025 ✓; five-year horizon (2025–2030) confirmed via NGFS launch materials and independent coverage ✓ | **OK** |
| 28 | Parlatore & Philippon (2025), J. Finance 80(2), 833–873 | DOI ✓ | Crossref exact | Scenario design as optimal learning ✓ | **OK** |
| 29 | Kilian (2008), JEL 46(4), 871–909 | DOI ✓ | Exact | Classical survey ✓ | **OK** |
| 30 | Guan et al. (2023), Nat. Energy 8, 304–316 | DOI ✓ | Crossref exact (12 authors match) | Global household cost burden ✓ | **OK** |
| 31 | Moll, Schularick & Zachmann (2023), BPEA Fall 2023 | DOI ✓ | Title/authors/year exact; **pages: Crossref (publisher-deposited) gives 395–481**, manuscript gives 395–455 (likely article-only vs article+comments/discussion) | Substitution margins vs worst-case scenarios ✓ | **MISMATCH** (minor; fix 5) |
| 32 | Gourinchas et al. (2025), JEEA 23(2), 431–480 | DOI ✓ | Crossref exact | Abstract: COVID application, "absent government support, SME failure rates…" — supports the support-severs-exposure-failure-link reading ✓ | **OK** |
| 33 | ONS (2026), Energy use/energy intensity | Yes | Page confirms release date **05 June 2026**; title exact | Intensity gradient source ✓ | **OK** |
| 34 | Cameron, Gelbach & Miller (2008), REStat 90(3), 414–427 | DOI ✓ | Exact | Few-clusters inference caveat ✓ | **OK** |
| 35 | NGFS Scenarios Portal | Yes | — | Portal access for NGFS data, registration note ✓ | **OK** |

## Formatting checks

- **Order of appearance:** [1]–[35] first appear in strictly increasing order ([33] first appears in Table 1, [34] in §5.4, [35] in Data & code availability, which precedes the reference list). **PASS.**
- **Dangling/unused entries:** none — all 35 entries are cited at least once; no in-text marker lacks an entry. **PASS.**
- **DOIs present where they exist:** three gaps — [10] (10.3905/jai.2016.18.4.082), [5] (10.2866/97350) and [21] (10.2866/460490). [4], [7], [26], [1]–[3], [12]–[16], [27], [33], [35] have no DOI (correct — none exists). **FIX.**
- The author's `verified.csv` was accurate in every entry I re-checked; my column is added alongside it.

## The two flagged caveats (independent assessment)

1. **Glasserman & Tangirala DOI ([10]):** the peer-reviewed JAI article **has** a DOI — `10.3905/jai.2016.18.4.082` — which resolves in Crossref with exactly the cited metadata (JAI 18(4), 82–97, 2016). Add it. The pm-research URL enters a redirect loop for non-browser clients; keep or drop it, but the DOI should be the primary locator.
2. **Frame–Gerardi–Willen WP status ([9]):** **no peer-reviewed version exists.** Crossref bibliographic search returns only the FRB Boston WP 15-4 / Atlanta twin and SSRN postings (10.2139/ssrn.2593492). Caution: the superficially similar JEP 2015 article at 10.1257/jep.29.2.25 is a **different paper by a different team** (Frame, **Fuster, Tracy, Vickery**, "The Rescue of Fannie Mae and Freddie Mac") — swapping to it would be a misattribution. Keep the WP citation; optionally append the SSRN DOI.

## The "zero validation literature" gap claim (§1, §2.1, §2.2)

**Finding: accurate as stated, as of 2026-07-15.** Four independent search sweeps (backtest/validation of climate stress tests; NGFS scenarios vs realised outcomes; CBES backtest/insolvencies; energy crisis as natural stress test) plus Crossref bibliographic searches produced **no prior study confronting any supervisory climate stress test's projections with realised outcomes**. The Acharya et al. review's full text contains no backtesting/ex-post-outcome content (checked directly), and the 2025 survey literature that surfaced in the sweeps is likewise design-focused. Two adjacent-but-not-counterexample items surfaced, and citing them defensively would harden the claim against referees:
- **NGFS (2022), "Not too late — Confronting the growing odds of a late and disorderly transition"** — a *qualitative* NGFS note observing that the 2021–22 energy crisis resembles a disorderly-transition scenario ("more adverse and more immediate than any of the NGFS scenarios"). It anticipates the paper's §3.2 analogy but performs no outcome validation. Recommended citation in §3.2.
- **Ramadiah, Fricke & Caccioli (2022), "Backtesting macroprudential stress tests", *J. Economic Dynamics & Control* 137, 104333, https://doi.org/10.1016/j.jedc.2022.104333** — backtests *hypothetical macroprudential* (fire-sale) stress-test models on historical bank data; conventional, not climate, and not a supervisory exercise's published output. Optional addition to §2.3's validation-template paragraph.

Neither undermines "no supervisory climate stress test has ever been validated against realised outcomes" or "for climate exercises, the validation literature is empty."

## Summary verdict

**FIXES REQUIRED** (all minor; no existence failures, no fabricated references, no misattributed claims):

1. **[4] claim-gap (§1):** "parallel exercises have been run by more than a dozen authorities [4]" — FSI Insights 34 documents three completed pilots plus plans. Either (a) soften to "a growing number of authorities [4]", or (b) support the count with FSB & NGFS (2022), *Climate Scenario Analysis by Jurisdictions: Initial findings and lessons*, 15 Nov 2022, https://www.fsb.org/2022/11/climate-scenario-analysis-by-jurisdictions-initial-findings-and-lessons/ (URL verified), which surveys exercises across FSB/NGFS member jurisdictions.
2. **[10] add DOI:** https://doi.org/10.3905/jai.2016.18.4.082 (verified against Crossref).
3. **[5] add DOI:** https://doi.org/10.2866/97350 (from the report's imprint page).
4. **[21] add DOI:** https://doi.org/10.2866/460490 (from OP 281's imprint page).
5. **[31] page range:** publisher metadata gives pp. 395–481 (article + comments and discussion); the manuscript's 395–455 is presumably article-only. Verify against the printed volume and align (recommended: 395–481, per Crossref).
6. **Optional (recommended, non-blocking):** (a) cite NGFS (2022) *Not too late* in §3.2; (b) add Ramadiah et al. (2022) to §2.3; (c) add the Sch. 10 amending regulations (SI 2021/1091) beside [16] for the March-2022 end date; (d) §2.1 "euro-area banks" → "European banks" for [17]; (e) append SSRN DOI 10.2139/ssrn.2593492 to [9].

Once items 1–5 are applied, this manuscript **passes the G3 reference gate**. Re-run of this pass is not needed for items in 6 unless new references are added.
