# Independent QA Audit — UK-4 "Priced Out by the Meter" (G2 claims)

**Auditor:** independent QA agent (verification-only pass; no code or RESULTS.md edits)
**Audit date:** 2026-07-15
**Scope:** RESULTS.md + `data/processed/analysis_results.txt` at stage G2, per PAPER-PROTOCOL.md
**Method:** full re-run of `code/02_clean.py → 03_analysis.py → 04_figures.py` on the existing raw data; independent re-implementation of high-risk steps; external ground-truth checks against UKHPI, MHCLG EPC statistics, gov.uk, and the canonical UK Finance publication page (loaded in a real browser to bypass the WAF).

---

## VERDICT: **CONFIRM G2 — WITH CORRECTIONS**

Every headline number reproduces **bit-identically** and no computational error was found. The corrections required are wording/characterisation changes (and one added robustness table) that must land in the manuscript before G3. None of them reverses a headline result; two of them (D-2, D-3) would be desk-rejection bait at Energy Economics if left unfixed.

---

## 1. Reproduction

Re-ran 02→04 on the raw files in `data/raw/` (spot-verified 6 of 20 files against MANIFEST.md sha256 prefixes and byte sizes — all match, including `D1_domestic_EPCs_by_band_LA.ods`, `UKF_mortgage_lending_postcode_Q4_2021.xlsx`, `ONSPD_FEB_2026.zip`, `pp-2019.csv`, `pp-2025.csv`, `IoD2019_File7…csv`).

| artefact | result |
|---|---|
| `analysis_results.txt` | **identical** (byte-for-byte diff clean) |
| `es_mees_coefs.csv`, `es_mees_lending_ext.csv`, `es_2026_coefs.csv`, `fig1_epc_by_imd_decile.csv` | **identical** |
| `Figure_1/2/3.png` | **identical sha256** pre/post re-run |
| console counts (9,614,295 PPD rows; 100.0000% match; 22,260 EPC rows; 318 LAs; 11,087 sectors; 322,474 obs; 99.9901% sector match; 528,532 MoJ rows; 32,844 LSOAs) | **all reproduce exactly** |

Headline claims vs reproduced values: β_D = −0.1402 (SE 0.0238, N=296) ✓; MEES-2018 transactions +0.0269 (SE 0.0041) ✓; lending −0.0185 (SE 0.0028) ✓; 2026 pooled DiD transactions +0.0236 (SE 0.0079, p=0.0028) ✓; F/G~IMD β=−0.0036 (SE 0.0015, p=0.014) ✓; D-share gradient 0.5296→0.5672 ✓.

## 2. High-risk items

### 2a. The 100.0000% PPD→LA match — **LEGITIMATE, not a fallback bucket**

Investigated the harmonisation in `02_clean.py` end-to-end:

- The PPD `district` field is a **standardised finite vocabulary**: exactly **361 distinct strings** across 9.61M category-A rows (2015–2026). 347 match the EPC-live-table name map (after `DISTRICT_FIX` normalisation); the remaining **14 route through the explicit `NAME_TO_CODE` table** — and all 14 are genuine pre-2019 abolished districts (Bournemouth, Poole, Christchurch, the five Dorset districts, Suffolk Coastal, Waveney, Forest Heath, St Edmundsbury, Taunton Deane, West Somerset) mapped to their statutory successors. There is **no residual/garbage bucket**; an unmatched name would surface as NaN and be printed by the code's own `UNMATCHED` diagnostic.
- **No row duplication:** the 346 name-map keys are unique (no key maps to two LA codes), and the post-merge row count (9,614,295) equals the sum of the twelve yearly category-A input counts exactly — merge conserved rows.
- Codes receiving multiple names are precisely the 2019–2023 LGR mergers (North Yorkshire 8, Somerset 7, Dorset 6, …), as intended.

100.00% is therefore the *expected* outcome for a closed vocabulary with a complete lookup, not a symptom of failure-absorption.

### 2b. UK Finance workbook provenance — **CONTENT-VERIFIED against the canonical publication** (stronger than the BLOCKERS.md status)

- **Internal structure:** sheet `UKF time series` contains 11,087 postcode-sector rows × 35 quarterly columns spanning exactly **2013 Q2 → 2021 Q4** (the claimed back-series), plus 121 `XX Other` area-residual rows correctly excluded by the pipeline's regex. Cross-sheet check: sector N21 2, 2021Q4 = £341,029,138.97 in both the lookup sheet and the time-series sheet.
- **Canonical tie-out (real browser, WAF passed):** `ukfinance.org.uk/data-and-research/data/mortgage-lending-within-uk-postcodes` lists the identical file (`UK Mortgage Lending Q4 2021.xlsx`, 01/07/2022, "7 MB") and prints headline statistics: publishable at sector level **£1,135.9bn (GB) and £22.4bn (NI)**. The mirror workbook's sector-row sums reproduce both **to the £0.1bn**: GB (non-BT) = 1,135.9; NI (BT) = 22.4. Publishable-sector counts: workbook 9,010 GB / 236 NI vs page 9,001 / 234 (0.1% gap, counting convention). This is materially stronger evidence of mirror integrity than the unverifiable byte checksum.
- **Sector spot checks:** M14 5 (Manchester) 53.2→45.2 £M and CF10 1 (Cardiff) 21.6→14.1 £M show smooth quarterly paths; SW1A 1 is suppressed after 2013Q2 — consistent with the official redaction rules. Truly independent per-sector cross-checks are **not possible**: Wayback CDX holds no archived vintage workbooks (confirmed — only the notes PDF and sibling SME files are archived), and the London Datastore and Cardiff University catalogues point to the same single file. The BLOCKERS.md claim of no archived vintages is accurate.
- **Official notes PDF** (archived copy of `UKF-Postcode-Lending-Notes-Definitions-for-website.pdf` retrieved): redaction filters (<10 borrowers / concentration / small-lender opt-outs) remove "**under 1 per cent of mortgage lending**" — matching the audit's computed 0.38–0.77% `Other`-row residual. In this workbook redacted sectors appear as **blank (NaN), not "0"**, so the pipeline's `dropna` treats them correctly (verified: zero cells with value 0 in 2021Q4).
- **Coverage caveat for the manuscript:** the £1,158bn UK sector-level total is ~72–74% of total UK residential mortgage balances (~£1.6trn, FCA/BoE MLAR 2021Q4) — the series covers participating lenders only. Levels are therefore partial; this matters for the *interpretation* of `log(lending per certificate)` if participating-lender share varies systematically across areas. One sentence needed in the Data section.

### 2c. The per-certified-dwelling denominator — **MISLABELED but the finding is robust** (correction required)

The denominator of the core β_D regression is **cumulative EPC lodgements**, not dwellings, and the gap is material:

- England cumulative lodgements reach **27.4M by 2025Q4 vs ~25.4M dwellings** — the counter has overtaken the housing stock nationally.
- At the regression snapshot (2021Q4), **43 of 296 LAs already exceed 1 certificate per (approximated) dwelling** (City of London ≈2.5, Kensington & Chelsea ≈1.40, Westminster ≈1.32, Salford ≈1.29; Manchester ≈1.4 using its 329,563 certificates).
- The measurement error is **non-classical**: certification intensity (certificates per capita) correlates +0.29 with z(IMD) and −0.22 with z(D-share) — i.e., the denominator inflation is systematically related to both regressors.
- **Robustness (audit-computed, HC1, N=296):** the result survives every denominator treatment:

| specification | β_D | SE |
|---|---|---|
| headline: log(lending / cum. certificates) ~ z(D)+z(IMD) | −0.1402 | 0.0238 |
| free denominator: log(lending) ~ z(D)+z(IMD)+log(cum_total) | −0.1237 | 0.0198 |
| population denominator: log(lending / pop) ~ z(D)+z(IMD) | −0.1734 | 0.0213 |
| headline + certification-rate control | −0.1678 | 0.0226 |

**Correction:** the manuscript must (i) rename the quantity "mortgage stock per **lodged EPC certificate**" (or "per certified-stock unit"), never "per certified dwelling"; (ii) present the robustness table above (or equivalent); (iii) carry the existing stock-measure caveat into the results text, not only the data section. Optional strengthening: `EB1` (existing-dwellings-only lodgements) is already in `data/raw/` and unused — it removes the new-build A/B inflow and is a natural robustness denominator.

### 2d. The 21 Jan 2026 event date and SDLT contamination — **VERIFIED / HANDLED**

- Event date independently confirmed: the Warm Homes Plan and the PRS MEES government response (EPC C by 1 Oct 2030) were published **21 January 2026** ([gov.uk Warm Homes Plan](https://www.gov.uk/government/publications/warm-homes-plan/warm-homes-plan-html); [government response PDF](https://assets.publishing.service.gov.uk/media/69722b193f2908a349040547/prs-homes-energy-performance-government-response.pdf); trade coverage dated 21/01/2026 — [Elmhurst Energy](https://www.elmhurstenergy.co.uk/blog/2026/01/21/warm-homes-plan-revealed-15bn-programme-sets-direction-for-home-upgrades-epc-reform-and-rental-standards/), [transportandenergy.com](https://transportandenergy.com/2026/01/21/warm-homes-plan-released-by-uk-government/)). `references/verified.csv` cites the correct primary source.
- SDLT forestalling (2025-03 spike / 2025-04 trough) is disclosed in RESULTS.md and visible in Figure 3. **Audit robustness:** dropping 2025-03/04 from the pooled DiD leaves transactions β unchanged (+0.0236, SE 0.0084, p=0.005); dropping the provisional months 2026-04/05 gives +0.0193 (p=0.005); dropping both, +0.0197 (p=0.004). Price: +0.0098 → +0.0105 (p=0.003) without SDLT months. **The 2026 announcement result is robust; add these rows to the manuscript's robustness section.**

## 3. Econometrics

- **Specifications as claimed:** two-way FE (`C(la_code)` + `C(qstr)`/`C(mstr)`), SEs clustered by LA in all panel models; HC1 in the cross-sections, as stated. The manual event-study dummy construction correctly avoids the patsy full-rank/pinv trap (the audit independently tripped that trap and confirmed the pipeline's guard is real and necessary).
- **z-standardisation:** `fg17_z` is standardised over the 318-LA cross-section; `db25_z` is standardised over LA-**month** rows. Because the monthly panel is 99.9% balanced this is immaterial (DiD β 0.0236 vs 0.0238 when standardised over LAs), but standardise over LAs for consistency at G3.
- **Pre-trends — the key econometric finding of this audit:** joint Wald tests on the eight pre-2018Q1 event-study interactions reject flat pre-paths for **both** outcomes, not only lending: log lending F=64.3 (p≈7e-11, smooth monotone drift — honestly and prominently documented in RESULTS.md and Figure 2b) **and log transactions F=67.0 (p≈2e-11)** (oscillating: −0.058 in 2016Q1, +0.045 in 2017Q4). RESULTS.md describes the transactions pre-path as "not flat — supportive of, not conclusive for" — directionally honest but understated. Note the +0.045 at 2017Q4 is one quarter before commencement and plausibly *anticipation* (the 2015 Regulations pre-announced the 2018 deadline), which is observationally equivalent to a pre-trend here. **Correction:** report the joint pre-trend F-tests for both outcomes and present the MEES transactions +2.7% symmetrically with lending as descriptive/suggestive, not causal.
- The COVID-confounding of the 2020 phase and the 4-month/provisional-data limits of the 2026 window are correctly and prominently disclosed.

## 4. External ground truth

| check | pipeline | external | assessment |
|---|---|---|---|
| E+W transactions 2023-06 | 65,169 | UKHPI sales volume 59,637 | +9.3%; expected direction — UKHPI volume snapshots lag final PPD registrations |
| E+W transactions 2024-03 | 58,378 | UKHPI 57,034 | +2.4% — **pass** |
| Manchester (E08000003) cumulative EPCs to 2025Q4 | 329,563 (cum_D 108,517, cum_F 6,900, cum_G 2,101) | independent raw re-read of MHCLG D1 ODS | **exact match, all four values** |
| E+W domestic EPC lodgements 2026Q1 | 437,200 | [published Q1-2026 statistical release](https://www.gov.uk/government/statistics/energy-performance-of-building-certificates-in-england-and-wales-january-to-march-2026/energy-performance-of-buildings-certificates-statistical-release-january-to-march-2026-england-and-wales): "416,000" | +5%; the downloaded table is the **revised** vintage ("…to 31 March 2026 — Revised") vs the 23-Apr-2026 release snapshot; cite the table vintage in the manuscript |

## 5. Claim-safety review ("green redlining" framing)

- RESULTS.md itself is disciplined: the −14% fact is labelled "associational, not causal", the D-gradient is called "modest", and Honest-bottom-line #4 states the gradient is "more subtle than the green-redlining prior". **The workspace slug "green-redlining" must not migrate into the title/abstract as an affirmative finding** — the paper's own numbers (D-share 53.0%→56.7% across IMD deciles, ≈+0.8pp per SD; F/G *negatively* related to deprivation) do not support a redlining narrative, and the possessions regression (β_FG = −0.10) actively cuts against low-EPC areas being distress-prone.
- "F/G stock skews to affluent **rural** LAs" (audit brief) / "(rural/older-detached)" (RESULTS.md §iii): **no rurality variable exists anywhere in the pipeline** — only deprivation is tested. Either add the ONS Rural-Urban Classification or write "less-deprived" only.
- The −14% credit-allocation fact: keep all statements cross-sectional ("is associated with"); prohibit "reduces/causes/drives" anywhere near it. Also disclose that the lending numerator covers participating UK Finance lenders (~73% of balances), all tenures/all dwellings, while the denominator is certificates — a level-interpretation mismatch that the reworded "per certificate" phrasing partially resolves.
- 2026 announcement: "+2.4% more transactions per SD" is defensible as a pooled DiD with the disclosed power limits; monthly coefficients individually insignificant is correctly stated.

## 6. Licences / reuse

| dataset | status | manuscript requirement |
|---|---|---|
| HMLR PPD | OGL v3 + HMLR address-data conditions; used in aggregate only ✓ | attribution: "Contains HM Land Registry data © Crown copyright and database right 2026. This data is licensed under the Open Government Licence v3.0." Address fields not redistributed ✓ |
| ONSPD Feb 2026 | OGL v3 with mandatory multi-attribution | include all three: ONS OGL source statement; "Contains OS data © Crown copyright and database right 2026"; "Contains Royal Mail data © Royal Mail copyright and database right 2026" |
| IMD 2019 / MHCLG live tables D1–EB1 / MoJ possessions | OGL v3 ✓ | standard OGL attribution |
| **UK Finance postcode lending** | **UNRESOLVED** — audit confirms **no licence statement** on the canonical page (checked in-browser) nor on the London Datastore mirror page (publisher listed as CML) | Before publication the authors must obtain from UK Finance either (a) written permission to reuse/republish derived aggregates, or (b) confirmation that the transparency-commitment publication permits academic reuse with attribution. Until then the manuscript may report **derived LA-level aggregates and regression outputs only** (no redistribution of the sector-level file), must credit "UK Finance / Council of Mortgage Lenders postcode-sector lending data", note the series was discontinued at Q4 2021 (final release 1 July 2022), and note the mirror provenance with the content tie-out in §2b above |

## 7. Discrepancy register

| # | severity | finding | correction required |
|---|---|---|---|
| D-1 | — (**pass**) | 100.0000% PPD match is genuine (closed name vocabulary + complete explicit mapping; row conservation exact) | none; keep the printed match-rate diagnostic |
| D-2 | **MEDIUM** | Core β_D denominator is cumulative certificates, not dwellings; nationally certificates now exceed dwellings; 43/296 LAs >1 cert/dwelling at 2021Q4; error correlates with both regressors | rename to "per lodged EPC certificate"; add denominator-robustness table (β_D −0.12 to −0.17 across specs); consider EB1 variant |
| D-3 | **MEDIUM** | MEES **transactions** event study also fails a joint pre-trend test (F=67.0, p≈2e-11); RESULTS.md language is milder than the formal test | report joint F-tests for both outcomes; frame +2.7% as descriptive; discuss anticipation vs pre-trend at 2017Q4 |
| D-4 | LOW | "rural/older-detached"/"affluent rural" characterisation untested (no rurality variable) | add ONS RUC or restate as "less-deprived" |
| D-5 | LOW | UKF lending excludes suppressed residual (`XX Other` 0.4–0.8%; redacted sectors <1% per official notes) and covers ~73% of lender balances | one-sentence coverage caveat in Data section |
| D-6 | LOW | Published Q1-2026 EPC release headline (416k) vs revised live-table total (437k): vintage gap | cite the D1 table vintage/revision date |
| D-7 | LOW | D1 includes new-dwelling EPCs → A/B shares mechanically inflated where construction is high | note in Data; EB1 robustness optional |
| D-8 | INFO | `db25_z` standardised over LA-months not LAs (β 0.0236 vs 0.0238 — immaterial) | standardise over LAs at G3 for cleanliness |
| D-9 | INFO | London Datastore description says "9,273 GB postcode sectors" (stale CML-era text) vs 11,087 rows incl. NI in the workbook | no action; provenance resolved by canonical tie-out |
| D-10 | — (**pass**) | 2026 DiD robust to dropping SDLT months (+0.0236 unchanged) and provisional months (+0.0193, p=0.005) | add robustness rows to manuscript |

## 8. Bottom line

The pipeline is reproducible to the byte, the two highest-risk items (the 100% match and the mirrored UK Finance workbook) both check out cleanly under adversarial inspection, external ground truth passes, and the written claims are already unusually honest for a G2 document. The required corrections are: reword the denominator (D-2), formalise and symmetrise the pre-trend caveat (D-3), drop the untested "rural" adjective (D-4), and resolve the UK Finance reuse terms before any public release. With those, G2 is confirmed.
