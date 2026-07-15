# UK-12 Independent QA Audit — "Does the Label Lie?"

**Auditor:** independent QA agent (verification-only; no source files or RESULTS.md edited)
**Date:** 2026-07-15
**Scope:** RESULTS.md (G2 candidate) against code/01–04, data/raw (MANIFEST-checksummed), data/processed, figures/, per PAPER-PROTOCOL.md
**Method:** full re-run of 02→04 on the existing raw data; manual re-derivation of the unit construction from the raw ODS/CSVs; spot checks of geography mapping; two external ground-truth comparisons; claim-safety and licence review.

---

## VERDICT: **CONFIRM G2 — WITH CORRECTIONS**

Every reported number reproduces exactly (all pipeline outputs byte-identical on re-run). The
unit-comparability construction is documented, internally verified, and — decisively — the headline
gap **cannot** be an artefact of mismatched denominators (bounding analysis in §2.4). External
ground truths pass. The corrections required (§8) are framing, quantification, and caveat items,
none of which touches a computed number.

---

## 1. Reproduction — PASS (exact)

Re-ran `02_clean.py`, `03_analysis.py`, `04_figures.py` in the project venv (pins in
`requirements.txt` match installed versions: pandas 3.0.3, numpy 2.5.1, statsmodels 0.14.6,
scipy 1.18.0). Results diffed against the pre-audit outputs (backed up before the run):

| artefact | outcome |
|---|---|
| `cleaning_log.txt` | identical |
| `analysis_output.txt` | identical |
| `fig3_coefficients.csv` | identical |
| `Figure_1.png`, `Figure_2.png`, `Figure_3.png` | **byte-identical** |

All headline numbers in RESULTS.md were traced line-by-line to `analysis_output.txt` and match:
national ratios 0.763/0.643/0.655/**0.652**; 2024 LA median 0.674 (p10 0.497, p90 0.783); **100%
of 318 LAs** metered<modelled in 2022–24 (98.4% in 2019); cross-LA per-dwelling **r = 0.019**
(Spearman 0.102), intensity r = 0.025; window-matched 2019 ratio 0.649; decile gradient 2024
**D1 0.602 → D10 0.830** (D1/D10 0.726), 2019 0.691 → 0.969; on-gas gradient D1 0.603, D10 0.831;
off-gas medians 0.693 (n=284) / 0.700 (n=199); IMD WLS beta +0.0260 (se 0.0083, p=1.65e-03);
inversion betas +0.292 / −0.181 / −0.170 / +0.331; all four distress regressions incl.
**mortgage claims: metered +0.135 (se 0.016, p=4.0e-17) vs label −0.055 (se 0.016, p=7.7e-04)**;
R² 0.556/0.355/0.363/0.278; robustness [3b]–[3d]. No discrepancies.

## 2. Unit-comparability construction — TRACED, SOUND, NOT AN ARTEFACT

**The construction** (code/02_clean.py `load_epc()` + `main()`):

- *Modelled*, per LA: D3 sheet `D3_by_LA`, window 2020Q1–2024Q4 —
  `mean intensity = Σ Energy Consumption Current (kWh/m² pa) ÷ Σ Number Lodgements`, and
  `mean floor area = Σ Total Floor Area (m²) ÷ Σ Number Lodgements`; modelled kWh/dwelling =
  product of the two. Floor area source: **the EPC certificates themselves** (same D3 rows) —
  no external floor-area assumption is imported.
- *Metered*, per LA: Σ LSOA domestic gas kWh + Σ LSOA domestic electricity kWh ÷ Σ domestic
  electricity meters (household proxy).

**Verification performed:**

1. **D3 column semantics.** The RESULTS §0 verification reproduces: Adur 2008/4 —
   178,042 ÷ 522 = 341.0766, equal to the file's own published "Average Energy Use per Dwelling"
   column. Two further LA-quarters checked against the published average: Manchester 2024/4
   (200.5135) and Brent 2023/2 (213.9285) — pipeline derivation matches the published column to
   full float precision. So the "kWh/m² pa" column is a *sum of per-certificate intensities* and
   the pipeline treats it correctly. (Note MHCLG's own "Average Energy Use per Dwelling" header is
   mislabelled — it is kWh/m², not kWh/dwelling; the pipeline does not rely on it.)
2. **End-to-end LA recomputation** from raw ODS for Brent (I=197.89, A=74.40 → 14,723 kWh/dw),
   Isles of Scilly (334.75 × 92.83 → 31,075) and Manchester (210.83 × 72.67 → 15,320): all equal
   `la_panel.csv` values exactly.
3. **Aggregation-order (Jensen) bias, between cells:** computing the modelled national figure from
   quarter-level products instead of window grand means changes it by **+0.02%** nationally
   (LA-level −0.45% to +0.65%); corr(cell intensity, cell floor area) across 6,557 LA-quarter
   cells is −0.045. Between-cell covariance is negligible.
4. **Within-cell (certificate-level) cov(I,A)** is not computable from open aggregates (D3 has no
   size × intensity cross-tab; checked all 8 sheets). It is negative in the literature
   (small dwellings are more intense), so E[I]·E[A] overstates the stock-consistent E[I·A] —
   correctly flagged in RESULTS §0 and honest-limit #4, but unquantified.

**2.4 Bounding: can mismatched denominators create the 0.652?** No. Audit arithmetic
(assumption-transparent, for the manuscript to reproduce with citations):

| adjustment (direction favouring parity) | ratio becomes |
|---|---|
| headline (2024) | 0.652 |
| (a) households (Census 2021 E&W 24.78m) instead of 26.52m elec meters (+7.0%) | 0.698 |
| (b) within-cell Jensen at plausible corr(I,A) = −0.3 (sd_I≈80, sd_A≈45) | 0.690 |
| (b′) Jensen at the *theoretical maximum* corr(I,A) = −1 | 0.797 |
| (a) + (b′) stacked | 0.853 |
| (a) + (b′) + like-for-like end-use scope (metered restricted to SAP scope, −17…−21%) | **≈ 0.67–0.71** |

Even the maximum-parity stack cannot reach 1.0, and the like-for-like scope restriction pulls it
back to ≈0.69. Moreover the cross-LA dispersion findings (r = 0.019; 100% of LAs below the line;
decile gradient) are invariant to these level rescalings. **The 0.652 level is
construction-sensitive within roughly ±0.05–0.15 and should be presented as indicative (as
RESULTS already states); the pattern claims are artefact-proof.**

**Denominator caveat found (correction #2):** metered kWh "per household" uses electricity meters;
2024 E&W meters = 26,517,262 vs Census 2021 households 24,782,800 (**meters exceed households by
~7%**, deflating the ratio; meters-per-household also varies across areas — second homes, voids,
flats — and contributes to extremes like Isles of Scilly 0.200, which RESULTS flags as an
artefact). RESULTS says "household proxy" but does not quantify.

## 3. Definitional wedge — DIRECTION STATED CORRECTLY; QUANTIFICATION MISSING

- SAP/RdSAP "energy consumption current" covers **space heating + hot water + lighting** at
  standardised occupancy; metered gas+electricity additionally covers **appliances + cooking**.
  The scope difference pushes metered **up** — so the observed metered-35%-BELOW-modelled result
  is *conservative* with respect to scope. RESULTS states the coverage facts correctly in §0,
  §Figure 1 caption and honest-limit #3, and never uses the wedge to inflate the gap.
- **However**, RESULTS nowhere (i) draws the direction conclusion explicitly ("the scope wedge
  cannot explain the gap; it deepens it"), nor (ii) quantifies it. Audit calculation: appliances +
  cooking ≈ 17–21% of domestic consumption (ECUK end-use tables, Table U3; Eurostat 2024 EU shape
  concurs: heating 61.5%, hot water 15.6%, lighting+appliances 14.8%, cooking 6.4%). Restricting
  metered to SAP scope gives a like-for-like national ratio of **≈ 0.52–0.54** — i.e. on common
  scope the shortfall is ~46–48%, larger than the headline 35%.
- The residual (scope-adjusted) gap = prebound/behavioural shortfall + SAP standard-occupancy
  assumptions + certificate-flow selection + the level biases in §2.4. RESULTS does not decompose
  behaviour vs assumptions (it cannot, at area level) but correctly names the estimand as the
  cross-area/cross-decile pattern. The manuscript must carry the ≈0.52–0.54 like-for-like figure
  with an ECUK citation (correction #1).

## 4. Circularity — LILEE FLAGGED; MORTGAGE RESULT CLEAN OF MECHANICAL CIRCULARITY, BUT ADD A TENURE-EXPOSURE CAVEAT

- **LILEE fuel poverty**: mechanically embeds an EPC-based efficiency component. Flagged in three
  places (RESULTS §3 preamble, honest-limit #6, and the CAVEAT emitted inside
  `analysis_output.txt`). Adequate. The fuel-poverty "label survives" row must never be sold as an
  independent finding — RESULTS already marks it "(partly mechanical)". PASS.
- **Mortgage-distress result (the novel claim)**: MoJ possession claims are court records with no
  mechanical dependence on either the EPC label or metered kWh; no LILEE-style circularity exists.
  PASS on circularity.
- **Possession-claims denominator**: all four distress outcomes are per 1,000 *households*, where
  households = **2024 electricity meters of the LA** (code/02_clean.py line ~354). So mortgage
  claims are **not** per mortgaged household and landlord claims are **not** per rented household.
  A cross-LA tenure-composition confound follows: LAs with more mortgaged owner-occupiers
  mechanically generate more mortgage claims per 1,000 all-tenure households, and mortgage
  prevalence plausibly correlates with metered kWh/hh (larger owner-occupied dwellings). Income
  deprivation is controlled; tenure mix is not. **The "+0.135 metered, p≈4e-17 vs label −0.055"
  contrast is real as computed, but "metered carries the mortgage-distress signal" needs a
  tenure-exposure robustness check** (Census 2021 TS054 owned-with-mortgage share as control, or
  claims per 1,000 mortgaged households) before the manuscript leads with it (correction #3).
- Minor: MoJ rows with unallocated LA ("Not Identified", la_code 1000) are dropped from numerators
  (~2% of 2025 mortgage claims); 2019 per-1000 columns use 2024 meter denominators (unused in
  RESULTS; harmless but should be fixed or removed).

## 5. Panel construction — PASS (two wording corrections)

- **LSOA11→LSOA21 mapping** (ONS best-fit lookup, 34,753 → 35,672; U 33,647 / S 1,900 / M 239 /
  X 10 rows). Spot checks:
  - *Split* E01033583 (Newham, 1→9 children): every child in the panel carries the parent IMD
    score 27.315 exactly — correct best-fit behaviour.
  - *Merges* E01034068 (parents E01019105 + E01019103; scores 12.851/9.53, pops 1,303/1,126):
    expected pop-weighted 11.3115 = panel 11.3115. Second merge E01033769: expected 29.7835 =
    panel 29.7835. Exact.
  - Decile re-ranking equal-count (3,375–3,376 per decile) reproduces.
  - **Wording issue:** honest-limit #7 says split/merge approximations "affect <1% of areas".
    Merge/irregular pop-weighting affects 0.35% of LSOA21s (fine), but *split children that
    replicate the parent score* are **5.33%** of LSOA21s. "<1%" is only true on the narrow
    reading; reword (correction #5).
- **2019 window-matched comparison**: window = certificates lodged **2015Q1–2019Q4**, i.e. the
  contemporaneous five-year lodgement window ending in the consumption year, mirroring
  2020Q1–2024Q4 for 2024. Correctly implemented (`EPC_WINDOW_PRE`) and documented. PASS.
- **"Widened in the crisis" framing (§[1] heading)**: internally inconsistent with the paper's own
  window-matched check. Under contemporaneous windows the ratio is ~0.65 in *both* 2019 (0.649)
  and 2024 (0.652) — no stock-consistent widening; under the fixed 2020–24 window the 0.763→0.652
  fall is entirely the ~14.5% crisis fall in metered consumption against a fixed benchmark. Both
  facts are in RESULTS, but the heading asserts "widened in the crisis" unconditionally, and the
  sentence "reflects newer, better-rated lodgements, not behaviour" (which is about the 2019
  *level* under the fixed window) can be misread as denying the behavioural fall. Reword
  (correction #4).

## 6. External ground truth — PASS (both checks)

1. **National metered totals.** Pipeline LSOA-aggregate 2024 E&W domestic: electricity
   **88.63 TWh**, gas **255.21 TWh** (26,517,262 elec meters). Independent DESNZ LA-level stacked
   product (different file, different geography build): 88.65 TWh / 255.32 TWh / 26,526,058 meters
   — agreement within **0.05%**. Published DESNZ "Subnational electricity and gas consumption
   summary report 2024" (fetched from gov.uk during audit): GB all-sector electricity 249,248 GWh
   and gas 438,005 GWh, and **29.3m consuming domestic electricity meters** — the LA file's GB
   domestic meter count reproduces 29.3m exactly, and the implied domestic shares (elec 97.4/249.2
   ≈ 39%, gas 280.4/438.0 ≈ 64%) sit exactly where DESNZ's domestic shares historically sit. The
   report's YoY texture (mean domestic gas −0.8% in 2024, elec rebound) matches the panel's
   13,022→12,967 kWh/hh.
2. **D3 modelled value vs published live table.** The gov.uk live-tables page (fetched during
   audit) lists Table D3 with the **same asset URL, title, ~4.2 MB size and 2026Q1 coverage** as
   MANIFEST.md; the local file's sha256 matches the manifest. Within the published table, the
   pipeline's derived mean intensity equals MHCLG's own published per-dwelling average for
   Manchester 2024/4 (200.51 kWh/m²) and Brent 2023/2 (213.93 kWh/m²) to full precision.
   (All five other key raw files' sha256s were also re-hashed and match MANIFEST.md.)

## 7. Claim-safety & licences

- **Ecological-inference wording**: present and prominent (§0 "Ecological design", Figure 1/2
  caption notes, honest-limits #1). PASS.
- **Causal language**: RESULTS uses "predicts", "carries the signal", "association" — no causal
  overclaim found in RESULTS.md or figure titles. The Figure 2 title ("deprived areas use far less
  energy than their EPC labels imply") is area-level and caption-qualified. PASS — but see
  manuscript cautions: "signal" must not become "energy bills cause arrears" at G3, and the
  README's "flips a policy consensus" framing exceeds what an ecological cross-section supports.
- **Licences**: all ten sources are OGL v3.0 (blanket statement in MANIFEST.md; raw payloads
  gitignored per protocol). At manuscript stage the OGL attribution statement ("Contains public
  sector information licensed under the Open Government Licence v3.0") plus the ONS source
  statement for the geography lookup must appear; not yet present anywhere user-facing
  (correction #6, G3 gate).
- Timing/definition footnotes not yet documented: DESNZ **gas year** runs mid-May→mid-May (2024
  gas year = May 2024–May 2025) and gas LSOA data are weather-corrected, vs calendar-year
  electricity and calendar-quarter EPC windows (minor, correction #7).

## 8. Discrepancies and corrections required

| # | severity | item | correction |
|---|---|---|---|
| 1 | **Moderate** | Definitional wedge direction stated but never explicitly drawn or quantified; a reader can miss that scope makes 0.652 *conservative* | Add to RESULTS/manuscript: like-for-like (SAP-scope) national ratio ≈ 0.52–0.54, appliances+cooking ≈ 17–21% of metered (cite ECUK Table U3); state explicitly that the scope wedge deepens, not explains, the gap |
| 2 | **Moderate** | Metered denominator = electricity meters, ~7% above Census households; deflates all ratio levels; unquantified | Quantify (0.652 → ≈0.698 on a Census-household basis) or rebase; state that pattern claims are invariant |
| 3 | **Moderate** | Mortgage/landlord claims per 1,000 *all-tenure* households; tenure-exposure confound on the novel metered-mortgage claim | Robustness: control for owned-with-mortgage share (Census TS054) or rate per mortgaged household; until then, phrase as "per 1,000 households (all tenures)" |
| 4 | **Moderate** | §[1] heading "widened in the crisis" contradicts the paper's own window-matched finding (~0.65 in both periods) | Reword: fixed-benchmark ratio fell 0.763→0.652 (metered fell ~14.5% in the crisis); stock-consistent (window-matched) gap is ~0.65 in both periods |
| 5 | Minor | Honest-limit #7 "<1% of areas" — split-children score replication touches 5.33% of LSOA21s (merges/irregular 0.35%) | Reword to separate the two approximation types with their true shares |
| 6 | Minor (blocks G3, not G2) | OGL v3 / ONS attribution statements absent from user-facing docs | Add to manuscript data section |
| 7 | Minor | Gas-year (mid-May–mid-May) and weather-correction of DESNZ gas not documented; MoJ "Not Identified" rows (~2%) silently dropped; 2019 possession rates use 2024 denominators (unused) | Add footnotes; fix or drop the unused 2019 rate columns |
| 8 | Note | MHCLG D3 column "Average Energy Use per Dwelling" is mislabelled at source (units are kWh/m²) | Keep the existing derivation; add a note so referees don't misread the source table |

None of the eight items alters a computed number; #1–#4 are required in the manuscript before G3.

## 9. Manuscript cautions (carry-forward)

1. Lead with the pattern claims (r ≈ 0.02; 100% of LAs; decile gradient) — they are invariant to
   every level bias found; treat 0.652 as indicative with the §2.4 sensitivity range.
2. Never present the fuel-poverty "label survives" row without the LILEE mechanical caveat.
3. The mortgage result is associational, area-level, and tenure-unadjusted; do not use causal or
   household-level language ("bills push households into arrears" is not supported).
4. Isles of Scilly (0.200) is an off-gas/second-home artefact — keep it annotated, not headline.
5. EPC live tables describe certificates *lodged* (selected flow, ~29.3m lodgements 2009–2026Q1),
   not the stock; keep the selection caveat attached to every gap statement.

---
*Audit outputs verified byte-identical; pre-audit copies retained in the session scratchpad. The
only environment mutation during audit (pypdf installed into `.venv` for PDF extraction) was
reverted.*
