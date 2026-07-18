# RESULTS — UK-8: The First Backtest, UK Edition

**Rev 4 — post-red-team computations, 2026-07-16.** Sources: `audit/AUDIT.md`
(Rev 2), the three Journal of Financial Stability referee reports in
`manuscript/red-team/`, and the binding ruling in `05-paper-workspaces/ADJUDICATIONS.md`
§A11. Verdict: unanimous major revision, no desk-reject.
**Status: G2 results-real.** Every number below was computed by the listed command on
data downloaded by `code/01_download.py` (provenance: `data/raw/MANIFEST.md`).
Pipeline: `01_download.py → 02_clean.py → 03_analysis.py → 03b_redteam.py →
04_figures.py`, run with `.venv/bin/python` (pinned `requirements.txt`).

> ### The headline claim of Rev 2 and Rev 3 does not survive. Read §3 first.
>
> The rank inversion is **not** robust to sector-specific pre-trend baselines: under
> the sector analogue of this pipeline's own fourth baseline, **ρ flips to +0.14**.
> It is also **not** robust to using rates per active company rather than counts
> (**ρ = +0.04**). The defensible claim is now bounded: *the CBES Late Action sectoral
> ranking was **not positively informative** about near-term realised insolvency
> stress; every estimate relative to pre-pandemic **levels** is negative, none is
> significant, and the sign does not survive **trend** or **rate** counterfactuals.*

**Rev 4 changes** (vs Rev 2/3), all required by §A11:
1. Sector-specific pre-trend baselines computed — the decisive test (§3.2). ρ flips.
2. n = 7 evidence quantified exactly: exact null, joint permutation, power (§3.3).
3. The powered flagged-vs-rest count test run with inference (§4) — **it is not
   significant**, and it fails the same pre-trend and rate hardenings.
4. Leave-one-out reported in **both** directions (§3.5).
5. Sector-mapping perturbation grid, 36 mappings (§3.6).
6. Insolvency rates per active company, on a newly downloaded ONS denominator (§5).
7. Exposure-weighted rank variant (§3.7).
8. Claim-accuracy errors fixed (§7): the "never positive" scope, the −0.64
   definition/window conflation, and the 78,588-vs-79,650 total.
9. Table 3 vs Table A1 reconciliation gap found and closed (§7.4).

**Rev 2 changes** (vs Rev 1, retained): (1) headline count definition switched to the
Insolvency Service's recommended definition — non-bulk, excluding 'Administration to
CVL' (double-counted companies) and 'Moratorium' — with the Rev 1 broader definition
dual-reported as a robustness variant; (2) Chart 4.4 digitisation calibration fixed
(spurious 55-pp gridline removed; scale bias −2.1% corrected); (3) baseline
sensitivity section added; (4) wording fixes; (5) vacuous ex-bulk robustness replaced
by the composition robustness that binds; (6) licence/disclosure statements (§8).

## Verification of referee-asserted values

`03b_redteam.py` recomputes every value the referees asserted, independently, and logs
agreement to `data/processed/redteam_referee_checks.csv`: **33 AGREE, 1 DISAGREE**
(detailed in §7.5). Nothing was adopted on trust.

## 0. Data actually used

| dataset | rows/coverage | producing command |
|---|---|---|
| Insolvency Service record-level company insolvencies, GB | 214,420 records (203,686 England & Wales; 10,734 Scotland), 2016-01 to 2026-05, SIC 2007 to 5-digit | `01_download.py`; parsed in `02_clean.py` |
| E&W section×quarter panel (analysis panel) | 902 rows = 41 quarters (2016Q1–2026Q1) × 22 SIC sections; 189,806 official-definition / 199,656 all-records E&W insolvencies after dropping partial 2026Q2 | `02_clean.py` → `data/processed/insolvency_section_quarter.csv` |
| CBES Chart 4.4 sectoral projections | 7 sectors × 3 scenarios, digitised from p. 43 of the BoE CBES results PDF | `02_clean.py` → `data/processed/cbes_chart44_sectoral.csv` |
| ONS energy intensity by SIC section | 20 sections, 1990–2024; 2019 values used | `02_clean.py` → `data/processed/energy_intensity_section.csv` |
| DESNZ QEP 3.4.1 non-domestic prices | 89 quarters, 2004Q1–2026Q1 | `02_clean.py` → `data/processed/qep_prices_quarterly.csv` |

**Count definition (headline).** Per the Insolvency Service README shipped with the
record-level data: exclude bulk cases, 'Administration to CVL' and 'Moratorium'.
Verified reconciliation: under this filter the record-level file reproduces the
published Table 1b total for 2023 (25,164; quarterly 5,957 / 6,403 / 6,007 / 6,797)
and Table 1c Manufacturing 2023 (1,993) **exactly** (computed in this workspace;
the audit verified the full section×year grid). The Rev 1 broader all-records
definition is retained as `broad` everywhere.

**CBES digitisation.** No machine-readable annex exists, so Chart 4.4 (p. 43) was
rendered at 4× and bar heights measured by colour segmentation, calibrated by
least-squares on the axis gridlines (`02_clean.py::digitise_cbes_chart44`). Rev 2
fixes the calibration (candidates capped at the 50-pp axis maximum). Corrected values
agree with the audit's independent re-digitisation to ≤0.2 pp; stated precision
**±0.5 pp**. All uses are rank-based, and the sector ranking is identical under
pipeline and audit values in all three scenarios.

**CBES Chart 4.4 values as digitised (Rev 2)** (pp change in cumulative 30-year bank
impairment rate vs year 0; exposure shares printed on the chart):

| CBES sector (SIC mapping) | exposure share % | Early Action | Late Action | No Additional Action |
|---|---|---|---|---|
| Manufacturing, coke & petrol (C19) | 0.43 | 29.9 | 29.0 | 12.0 |
| Gas, steam, electricity & AC supply (D35) | 2.25 | 20.4 | 18.5 | 7.1 |
| Petrol & gas extraction, mining & quarrying (B05–09) | 1.94 | 39.4 | 45.4 | 19.5 |
| Manufacturing, other (C13–33 excl 19) | 6.90 | 38.5 | 38.7 | 19.9 |
| Manufacturing, food (C10–12) | 1.25 | 13.8 | 14.0 | 12.3 |
| Crop & animal production (A01) | 1.12 | 8.4 | 10.2 | 9.5 |
| Forestry & fishing (A02–03) | 0.04 | 7.6 | 8.2 | 8.2 |

CBES Late Action is the NGFS Delayed Transition (disorderly) scenario **as
operationalised by the Bank** (CBES results PDF p. 21, which also notes the CBES
scenarios "are not identical to those produced by the NGFS").

## 1. Dating the shock (`03_analysis.py`, `data/processed/shock_dating.csv`)

- Non-domestic gas price, 2019 average: **2.333 p/kWh**; electricity: **12.239 p/kWh**.
- Gas first reached ≥2× its 2019 average in **2022Q2**; peaked **2023Q1 at 6.925 p/kWh
  (2.97× 2019)**. Electricity peaked **2023Q4 at 27.898 p/kWh (2.28× 2019)**.
- Crisis window used throughout: **2021Q3–2024Q4** (wholesale spike from Aug/Sep 2021;
  retail non-domestic prices remain far above baseline through 2024).

## 2. Realised excess insolvencies (E&W), 2021Q3–2024Q4 vs 2019 baseline

Command: `.venv/bin/python code/03_analysis.py` → `data/processed/excess_by_section.csv`.
Baseline = 2019 mean quarterly count per sector; expected = baseline × 14 quarters;
excess = actual − expected. Sections O, T, U (not meaningfully subject to corporate
insolvency / negligible counts) and V (industry not captured) excluded.

- **Aggregate (official definition): expected 58,894, actual 78,588 → excess +19,694
  (+33.4%).** Broad definition: +18,829 (+31.0%).
- Highest % excess (official): Education **+83.9%**, Other services **+56.5%**,
  Agriculture/forestry/fishing **+53.6%**, Transport & storage **+50.2%**,
  Information & communication **+48.6%**, Real estate **+42.2%**.
- Lowest: Water/waste **−8.4%**, Electricity & gas supply **+10.2%**, Manufacturing
  **+20.1%**, Administrative services **+22.5%**, Construction **+25.8%**.
- The realised toll is concentrated in low-energy-intensity, consumer-facing services
  rather than energy-intensive industry, though under the official definition mining
  & quarrying (+36.3%) sits slightly above the all-section aggregate.

### Baseline sensitivity (Rev 2; `data/processed/baseline_sensitivity.csv`)

The aggregate excess is **baseline-sensitive** and the headline must be read as
"relative to a flat 2019 baseline", 2019 being the highest pre-pandemic year:

| baseline (official definition) | expected | excess | % excess |
|---|---|---|---|
| flat 2019 [HEADLINE] | 58,894 | +19,694 | **+33.4%** |
| 2019 seasonal-matched | 58,729 | +19,859 | +33.8% |
| 2017–19 average | 54,268 | +24,320 | **+44.8%** |
| linear pre-trend 2016–19, extrapolated | 69,738 | +8,850 | **+12.7%** |

(Broad definition: +31.0% / +31.4% / +31.6% / +12.2%. The near-identity of the
2017–19 broad variant is an artefact of bulk cases inflating 2017–18 broad counts;
official counts were rising steeply pre-COVID, so an average-based baseline raises
the excess while a trend-based counterfactual roughly halves it.) The sectoral
*rankings* in §3–4 are less exposed, as a common baseline shift moves all sectors
together; sector-specific pre-trends are not modelled.

By CBES Chart 4.4 sector, official definition
(`data/processed/excess_by_cbes_sector.csv`):

| CBES sector | expected | actual | % excess (official) | % excess (broad) |
|---|---|---|---|---|
| Manufacturing (food) | 406 | 782 | **+92.6%** | +82.3% |
| Crop & animal production | 133 | 215 | **+61.7%** | +63.2% |
| Petrol & gas extraction, mining | 91 | 124 | +36.3% | +21.9% |
| Forestry & fishing | 52.5 | 70 | +33.3% | +33.3% |
| Manufacturing (coke & petrol) | 3.5 | 4 | +14.3% (tiny cells) | +42.9% |
| Manufacturing (other) | 4,781 | 5,445 | **+13.9%** | +9.0% |
| Gas, steam, electricity & AC supply | 245 | 270 | +10.2% | +15.1% |
| Rest of economy | 53,256 | 71,803 | **+34.8%** | +32.7% |

## 3. Backtest: did the CBES/NGFS sectoral ranking predict the realised toll? **It was not positively informative — but the inversion is bounded, not robust.**

Command: `.venv/bin/python code/03_analysis.py` and `code/03b_redteam.py` →
`data/processed/rank_correlations.csv`, `redteam_*.csv`.

### 3.1 The variants within the level-baseline class (Rev 2 headline, retained)

- **Headline (official definition, flat 2019 baseline): Spearman ρ (CBES Late Action
  pp vs realised % excess, n=7) = −0.321 (p=0.482)**; post-CIGA window 2022Q2–2024Q4:
  **−0.500 (p=0.253)**. Pearson r: −0.438 (p=0.326).
- Broad count definition, **full window**: ρ = −0.536 (p=0.215). Broad **and**
  post-CIGA: −0.643 (p=0.119). These are two changes, not one (see §7.2).
- Composition variants (official): CVL-only ρ = −0.200 (n=6; coke & petrol drops out,
  zero 2019 CVL baseline); compulsory-only 2023Q1–2024Q4 ρ = −0.036;
  **administration-only ρ = −0.314 (n=6, p=0.544)** — new in Rev 4 (referee 1 M3).
  The administration margin is where secured bank creditors actually appear, so this
  is the margin closest to CBES's object; it does not order positively either.
- Sector detail (official): two of the **three** sectors with the lowest projected
  Late Action stress — crop & animal production (10.2 pp) and food manufacturing
  (14.0 pp); **forestry & fishing (8.2 pp) is the lowest** — had the highest realised
  excess (+61.7%, +92.6%). Of the two highest-projected sectors, other manufacturing
  (38.7 pp) came in at +13.9%, far below the rest-of-economy benchmark (+34.8%),
  while oil & gas extraction/mining (45.4 pp) came in at +36.3%, marginally *above*
  the benchmark (below it, +21.9% vs +32.7%, under the broad definition).

### 3.2 THE DECISIVE TEST: sector-specific pre-trend baselines — **ρ flips to +0.14**

Referee 2 MAJOR 1, ratified by §A11. Rev 2's §5.1 claimed the sectoral rankings are
"insulated from baseline choice, since a common baseline shift moves all sectors
together". **That claim is false at sector level and has been deleted.** The sector
analogue of this pipeline's own fourth aggregate baseline (linear pre-trend, which
already halved the aggregate excess to +12.7%) reverses the sign.

Command: `03b_redteam.py` → `data/processed/redteam_sector_pretrends.csv`,
`redteam_baseline_family_rho.csv`. Trends fitted on 2016Q1–2019Q4 quarterly official
counts, extrapolated across the window.

| Sector-level baseline | family | n | ρ |
|---|---|---|---|
| 2019 seasonal-matched | level | 7 | −0.179 |
| **Flat 2019 (headline)** | level | 7 | **−0.321** |
| 2018–19 average | level | 7 | −0.536 |
| 2017–19 average | level | 7 | −0.714 |
| Linear trend 2016–19, degenerate sector dropped | trend | 6 | −0.371 |
| Linear trend 2016–19, degenerate scored as maximal excess | trend | 7 | **+0.143** |
| **Poisson log-linear trend 2016–19** | trend | 7 | **+0.143** (p=0.76) |

**Level-type baselines: ρ ∈ [−0.714, −0.179], positive in 0 of 4.
Trend-type baselines: ρ ∈ [−0.371, +0.143], positive in 2 of 3.**

The mechanism is traceable and is *not* a numerical artefact:

- **Extraction/mining** was on a steep pre-2019 **downtrend**: annual official
  insolvencies **54 → 29 → 29 → 26** over 2016–19 (unwinding the 2015–16 oil-price
  collapse). A trend counterfactual therefore expects very few: Poisson-trend expected
  **36.2** against a realised **124**, i.e. **+243% excess** — at the *top* of the CBES
  ranking, exactly where the scenario "wants" it. Under a *linear* trend the expected
  count goes **negative** (−21.9), which is why that specification is degenerate and
  must be reported both ways.
- **Utilities (D35)** was trending *up* pre-2019 — **47 → 45 → 62 → 70** (the
  small-supplier failure wave) — so a trend counterfactual expects **468.4** against a
  realised **270**: a **−42% shortfall**, at a mid-high projected rank.

Neither extrapolation is credible as truth (four years of fitted trend pushed five
years out, on counts of 6–70 a year), and **+0.14 is as uninformative as −0.32**
(p = 0.76). That is the point: the sign of this backtest is not identified across
baseline families. **Figure 4 reports this flip prominently.**

### 3.3 What the n = 7 evidence is actually worth (exact; referee 2 MAJOR 2)

Command: `03b_redteam.py` → `data/processed/redteam_evidence.csv`. Exact permutation
over all 5040 orderings; power by 200,000-draw Gaussian-copula simulation.

- **Exact null: P(ρ ≤ −0.321) = 0.249.** The headline arises by chance one time in
  four. P(ρ ≤ −0.5) = 0.133; P(ρ ≤ −0.643) = 0.055.
- **The six Late Action variants are not six pieces of evidence** — same seven sectors,
  nested windows, overlapping records. Exact joint permutation (labels permuted once,
  jointly, preserving dependence): **P(all six ρ < 0 | null) = 0.157**; P(mean ρ ≤
  observed −0.373) = 0.153. The strongest available formulation, "never positive
  across Late Action variants", has an exact p ≈ 0.16.
- **Power.** P(sample ρ > 0 | true ρs = 0.7) = **0.963**; = 0.876 at ρs = 0.5; 0.740 at
  ρs = 0.3; 0.998 at ρs = 0.9. So the design **can** reject a strongly informative
  ranking, and **cannot distinguish uninformative from anti-informative**. The
  epistemically correct statement is: *no detectable positive ordinal information;
  a strongly informative ranking is rejected; noise is not.*

### 3.4 Window start/end grid (referee 1 M2(iv); referee 3 MAJOR 1)

`redteam_window_grid.csv`. Rev 2 varied only the window start. Three starts × three
ends, including the strictly **post-publication** window (2022Q3+, i.e. after the CBES
results were published on 24 May 2022):

| start \ end | 2023Q4 | 2024Q4 | 2025Q4 |
|---|---|---|---|
| 2021Q3 (shock onset) | −0.214 | **−0.321** | −0.464 |
| 2022Q2 (post-CIGA) | −0.536 | −0.500 | −0.577 |
| 2022Q3 (post-publication) | −0.536 | −0.500 | −0.500 |

Positive in **0 of 9**. Within the level-baseline class the sign is stable to the
window dimension Rev 2 never varied.

### 3.5 Leave-one-out — **both** directions (referee 1 M2(ii))

`redteam_leave_one_out.csv`. Reporting only the favourable direction would repeat the
UK-12 error, so all seven are reported:

| excluded sector | ρ (n=6) |
|---|---|
| **Petrol & gas extraction, mining** | **−0.600** (favourable) |
| Forestry & fishing | −0.429 |
| Gas, steam, electricity & AC supply | −0.314 |
| Manufacturing (other) | −0.257 |
| **Manufacturing (coke & petrol)** — the degenerate 4-insolvency cell | **−0.257** (unfavourable) |
| Manufacturing (food) | −0.143 |
| Crop & animal production | −0.143 |

No single sector drives the result; dropping the two sectors with the largest realised
excess (food, crop) roughly halves it to −0.143.

### 3.6 Sector-mapping perturbation, 36 mappings (referee 2 §3) — a genuine robustness

`redteam_mapping_grid.csv`. Every combination of the defensible boundary choices:
Food ∈ {C10–12, C10–11, C10}; Extraction ∈ {B05–09, B05–08, B06+B09}; Other
manufacturing ∈ {C13–33 ex 19, C13–32 ex 19}; Crop ∈ {A01, A01 ex 01.6/01.7}.

| variant | ρ range | positive |
|---|---|---|
| Official, headline window | [−0.429, **−0.072**] | **0 of 36** |
| Official, post-CIGA | [−0.536, −0.286] | **0 of 36** |
| Broad, headline window | [−0.679, **+0.036**] | **2 of 36** |

**Required disclosure:** the most influential single choice is the extraction boundary.
Narrowing "mining and quarrying" to oil & gas only (B06+B09) raises that sector's
realised excess and moves the headline **ρ from −0.321 to −0.143**. The chart label
says "mining and quarrying", so B05–09 is the correct base mapping, but the
sensitivity is real and is reported.

### 3.7 Exposure-weighted rank (referee 3 MAJOR 5)

`redteam_exposure_weighted.csv`. The inversion is driven by sectors that are 1.1–1.3%
of participating banks' loan books, so a weighted statistic is required. Weighted
Spearman (weighted Pearson on ranks, weights = CBES end-2020 exposure shares):

| variant | unweighted ρ | exposure-weighted ρ |
|---|---|---|
| Official headline | −0.321 | **−0.362** |
| Official post-CIGA | −0.500 | −0.365 |
| Broad headline | −0.536 | −0.705 |

Exposure weighting does **not** overturn the sign — it slightly strengthens the
headline, because the large-exposure sector (other manufacturing, 6.90%) undershot its
high projected rank. This is a robustness the paper may claim.

### 3.8 Scenario scope — "never positive" is FALSE as previously written

Early Action ranks the seven sectors identically to Late Action, so its ρs are
identical throughout. **No Additional Action is positive in three official variants:
+0.214 (headline), +0.179 (post-CIGA), +0.357 (compulsory-only)** — see §7.1.

## 4. The powered flagged-vs-rest test (referee 1 M2(iii)) — **it is not significant**

Referee 1 argued this test "should carry the paper" as "the one statistically
disciplined result available", on thousands of insolvencies rather than seven ranks.
It was computed properly, with inference. **It does not carry the paper.**

Command: `03b_redteam.py` → `data/processed/redteam_flagged_vs_rest.csv`.

The seven CBES Chart 4.4 sectors are **exactly SIC sections A, B, C and D** (verified:
crop A01 + forestry/fishing A02–03 = A; extraction B05–09 = B; food C10–12 + coke &
petrol C19 + other C13–33 = C; utilities D35 = D). The descriptive contrast:

| group | expected | actual | excess |
|---|---|---|---|
| Flagged (CBES sectors) | 5,712.0 | 6,910 | **+21.0%** |
| Rest of economy | 53,182.5 | 71,678 | **+34.8%** |

Ratio of ratios = 0.898: the flagged group's proportional rise was **10.2% lower**.
Both referee-asserted values (+21%, +34.8%) reproduce exactly. But the test's
inference, which no referee ran:

| specification | flagged × post | se | p |
|---|---|---|---|
| Poisson DiD, division FE, 84 division clusters (n=1,419) | **−0.1063** | 0.0560 | **0.058** |
| … negative binomial (α=1) instead of Poisson | −0.0331 | 0.0580 | 0.568 |
| … Poisson with log(active companies) offset (rate-based) | −0.0430 | 0.0561 | 0.444 |
| … Poisson + division-specific log-linear trends (n=2,829) | −0.0568 | 0.0650 | 0.382 |

**The most favourable specification reaches p = 0.058 — not significant at 5%** (95% CI
[−0.216, +0.003], which contains zero). Every hardening shrinks the estimate to roughly
a third of its size and takes p above 0.38: modelling the overdispersion, using the
rate denominator, and allowing sectors their own pre-trends each independently
dissolve it. The pre-trend threat that killed the rank statistic (§3.2) kills this test
too.

This matters for programme discipline (cf. `ADJUDICATIONS.md` §A5): the powered test
must be held to the same evidential bar as the statistic it was meant to replace. It
is reported as what it is — a directionally consistent, statistically insignificant
contrast — not promoted because it is the result we would prefer.

## 5. Insolvency rates per active company (referee 3 MAJOR 4) — **ρ = +0.04**

New real data (Rev 4): ONS UK Business Counts via the Nomis API (dataset NM_142_1),
active enterprises with legal status **"Company (including building society)"**,
England and Wales, by SIC division, 2016–2024 — the population at risk of exactly the
procedures in the numerator. E&W companies **1,824,805 (2019) → 1,906,290 (2024),
+4.5%**. Command: `01_download.py` → `02_clean.py` →
`data/processed/active_companies_division_year.csv`.

Excess counts conflate growth in a sector's company population with distress. Rebasing
on rates (expected = 2019 rate × active companies in each window quarter):

| CBES sector | company population 2019→2024 | count excess | **rate excess** |
|---|---|---|---|
| Manufacturing (food) | **+21.4%** | +92.6% | **+59.5%** |
| Crop & animal production | **+11.4%** | +61.7% | **+48.1%** |
| Petrol & gas extraction, mining | +0.6% | +36.3% | +33.3% |
| Forestry & fishing | **+28.3%** | +33.3% | **+9.3%** |
| Manufacturing (other) | −3.9% | +13.9% | +15.3% |
| Manufacturing (coke & petrol) | 0.0% | +14.3% | +11.1% |
| Gas, steam, electricity & AC supply | +7.7% | +10.2% | +2.0% |
| Rest of economy | +4.8% | +34.8% | +29.1% |

**ρ (Late Action vs rate-based excess, n=7) = +0.036 (p=0.94)** — the inversion
disappears entirely on rates. The reason is visible in the table: the three sectors
whose realised excess drove the inversion (food, crop, forestry) had the **fastest-
growing company populations**, while other manufacturing — the large-exposure sector
that "undershot" — was the only flagged sector whose population **shrank**. Referee 3's
suspicion was correct, and it is the same defect as §3.2 seen from a different angle:
the count-based excess measure loads on sector population dynamics that have nothing
to do with the energy shock.

Section-level population growth confirms the mechanism (`redteam_rates_section.csv`):
Education +15.2%, Human health +31.1%, Accommodation & food +29.3%, Other services
+28.7%, Real estate +28.7% — the sectors carrying the largest count-based excess — vs
ICT −17.2% and Professional services −10.4%. **The energy-intensity gradient, by
contrast, survives the rate rebasing**: ρ = **−0.222** on rates (n=18) against −0.189
on counts.

## 6. Energy-intensity gradient — also inverted (weaker under official definition)

- **Spearman ρ (ONS 2019 energy intensity vs % excess, official, n=18 SIC sections) =
  −0.189 (p=0.453)**; post-CIGA window −0.166 (p=0.510); broad definition −0.255
  (p=0.307).
- OLS of % excess (official) on log10(intensity): slope **−6.4 pp per tenfold
  intensity increase** (Figure 3).
- DiD (log quarterly insolvencies, 2019Q1–2024Q4, high-intensity tercile
  {A,B,C,D,E,H} vs low tercile {J,K,L,M,N,P}, post = 2021Q3+, section & quarter FE,
  SEs clustered by section — only 12 clusters, so inference is indicative):
  **high×post = −0.093 log points (SE 0.077, p=0.231), n=288** under the official
  definition; −0.115 (SE 0.075, p=0.123) under the broad definition. High-energy-
  intensity sectors saw, if anything, *smaller* insolvency increases.
  (`data/processed/did_estimates.csv`)

## 7. Claim-accuracy corrections and reconciliation (referee 2 MAJOR 3; referee 1 minor 3)

### 7.1 "Never positive across all computed variants" — **false; deleted**
Contradicted by this pipeline's own output. **No Additional Action is positive in
three official variants: +0.214 (headline), +0.179 (post-CIGA), +0.357
(compulsory-only 2023Q1–2024Q4).** The correct scope is *"never positive for the
transition scenarios (Late Action and its rank-identical Early Action twin), within
level-type baselines"* — and even that carries an exact joint p ≈ 0.16 (§3.3).

### 7.2 "−0.64 under a broader count definition" — **conflates definition with window**
−0.643 is broad **and** post-CIGA. The correct 2×2 (Late Action, official/broad ×
full/post-CIGA window):

| | full window 2021Q3–2024Q4 | post-CIGA 2022Q2–2024Q4 |
|---|---|---|
| **official** | −0.321 | −0.500 |
| **broad** | −0.536 | −0.643 |

The definition alone moves −0.321 → −0.536; the window alone moves −0.321 → −0.500.

### 7.3 "78,588 E&W insolvencies" — **that is the filtered total, not the E&W total**
78,588 is the total over the **18 analysed SIC sections**. The **all-section E&W
official total for the window is 79,650** (expected 60,095), the difference being
sections O/T/U (125) and V "industry not captured" (937). Broad all-section: 80,625
actual / 61,954 expected. A paper that sells to-the-last-digit reconciliation must say
"in the 18 SIC sections analysed". Verified by `03_analysis.py` MEMO lines.

### 7.4 Table 3 vs Table A1 reconciliation gap — **found and closed**
Referee 1's 74-expected / 125-actual discrepancy is **exactly sections O (public
administration), T (households as employers) and U (extraterritorial organisations)**:
they were excluded from the 18-section aggregate but silently retained inside the CBES
panel's "Rest of economy". Fixed in `02_clean.py` (Rev 4) by routing O/T/U to an
explicit `Excluded section` bucket dropped from both tables. The two tables now
reconcile **exactly** (58,894 expected / 78,588 actual on both). Effect on the
headline: rest-of-economy excess moves +34.83% → +34.78% (both print as +34.8%);
no correlation changes.

### 7.5 Referee-value verification: 33 AGREE, 1 DISAGREE
`data/processed/redteam_referee_checks.csv`. **The one disagreement:** referee 2 gives
the official-definition mapping grid's **maximum** ρ as −0.036; I compute **−0.072**
(range [−0.429, −0.072] vs their [−0.429, −0.036]). Both are the same corner mapping
(Food = C10 only, Extraction = B06+B09), and the two values are adjacent achievable
Spearman values at n=7 (Σd² = 58 vs 60) — a single rank-pair difference, most likely a
boundary detail in the crop or C33 handling. **The conclusion is identical either way**
(the corner is ≈ 0, negative; 0 of 36 positive), and their broad-grid maximum (+0.036)
reproduces exactly. I report my computed value, not theirs.

## 8. Confounders (documented, not "controlled away")

Causal claims are deliberately avoided; the backtest is descriptive because the crisis
window is saturated with policy interventions:

1. **Sector-specific pre-trends are now the first-order threat, not a limitation** — see
   §3.2. The measured "excess" is defined against a flat 2019 level; sectors were on
   materially different pre-2019 trajectories, and rebasing on those trajectories
   reverses the sign of the backtest.
2. **Company-population growth** contaminates count-based excess and, on rates, the
   inversion vanishes (§5). This and (1) are the same defect from two angles.
3. **CIGA 2020 winding-up restrictions (Jun 2020–Mar 2022)** suppressed insolvencies
   before and in the first three quarters of the window; part of measured "excess" is
   mechanical catch-up. The post-CIGA window addresses this: within level baselines the
   inversion strengthens (official −0.500; broad+post-CIGA −0.643).
4. **Composition shift (CIGA mechanism):** the CVL share of E&W cases rose sharply
   while compulsory liquidations were suppressed, and the inversion is CVL-led:
   CVL-only ρ = −0.200 (n=6); **compulsory-only ρ = −0.036 ≈ 0** — the margin closest
   to creditor-initiated default, and the honest floor that belongs in any abstract
   (§A11 point 9). The administration margin, where secured bank creditors appear, is
   −0.314 (n=6).
5. **Energy Bill Relief Scheme (Oct 2022–Mar 2023)** and **Energy Bills Discount
   Scheme (Apr 2023–Mar 2024, with an Energy & Trade Intensive Industries top-up)**
   subsidised exactly the high-energy-intensity firms CBES flags — one candidate
   explanation for the inverted gradient (scenarios assume no such fiscal shield).
   Referee 2 minor 3 notes the tension this leaves unresolved: food manufacturing is
   itself energy-intensive and ETII-eligible, yet has the largest realised excess.
6. CBES projects **credit impairments on large banks' books over 30 years**; realised
   insolvencies are dominated by small companies over 3.5 years. Chart 4.4 sector
   shares (e.g. oil & gas 1.94% of loan books) show bank exposure is skewed to large
   corporates that can absorb input-cost shocks; horizon and unit mismatch are
   inherent to any first backtest and are stated as such.
7. Industry is missing for **2.0% of E&W records over the full panel (1.2% within the
   analysis window)**; section V is excluded from all tables.
8. **Chronology (referee 3 MAJOR 1, for the manuscript):** the scenarios were fixed
   June 2021 (pre-shock); the shock began **August–September 2021**; the CBES results
   were published **24 May 2022**, i.e. roughly **eight months after** the shock began,
   not "months later". The strictly post-publication window (2022Q3+) is computed in
   §3.4 and gives −0.500.

## 9. Figures (all 300 dpi, Okabe-Ito colour-blind-safe, `code/04_figures.py`; official count definition throughout)

**Figure_1_timeline.png** — *Company insolvencies in England & Wales (official
Insolvency Service count definition), quarterly index (2019 average = 100),
2016Q1–2025Q4: the seven CBES climate-vulnerable sectors (Chart 4.4 aggregate) vs the
rest of the economy (top panel); DESNZ average non-domestic gas and electricity prices
in pence per kWh excl. CCL (bottom panel). Grey shading marks the energy-crisis
analysis window 2021Q3–2024Q4. Throughout the crisis the rest of the economy rises
above the climate-vulnerable aggregate — the opposite ordering to the CBES sectoral
stress ranking. CIGA insolvency restrictions (Jun 2020–Mar 2022) explain the 2020–21
trough.*

**Figure_2_backtest_scatter.png** — *Realised excess company insolvencies (E&W,
official definition, 2021Q3–2024Q4 vs a flat 2019 baseline, %) against CBES Late
Action projected change in cumulative 30-year bank impairment rate (pp; authors'
digitisation of Chart 4.4, p. 43, © Bank of England), seven sectors. Spearman
ρ = −0.32 (n=7, p=0.48; exact null P(ρ ≤ −0.32) = 0.25). Two of the **three**
lowest-projected-stress sectors — food manufacturing and crop & animal production —
carry the largest realised excess, while the highest-projected sectors land near (oil
& gas extraction/mining, +36%) or far below (other manufacturing, +14%) the
rest-of-economy benchmark of +35% (dashed line). The negative sign holds against
pre-pandemic levels only: under sector-specific pre-trend counterfactuals it reverses
to +0.14 (Figure 4), and on rates per active company it is +0.04.*

**Figure_3_intensity_gradient.png** — *Realised excess company insolvencies by SIC
section (letters, E&W, official definition, 2021Q3–2024Q4 vs 2019, %) against ONS 2019
energy intensity (TJ per £ million GVA, reallocated to final consumer, log scale),
18 sections. Spearman ρ = −0.19 (p=0.45); OLS slope −6.4 pp per tenfold intensity
increase. The energy-crisis insolvency toll did not follow the energy-intensity
gradient — if anything it ran the other way, consistent with targeted non-domestic
energy-bill support and a services-led post-moratorium rebound. Unlike the seven-sector
backtest, this gradient survives the rate rebasing (ρ = −0.222 on rates per active
company).*

**Figure_4_baseline_family_rho.png** (new in Rev 4) — *The bound on the claim. Spearman
ρ between the CBES Late Action sectoral ranking and realised excess company insolvency
(E&W, official definition, 2021Q3–2024Q4), under seven baseline counterfactuals. Blue:
level-type baselines, which measure excess against pre-pandemic levels — ρ ∈ [−0.71,
−0.18], negative in 4 of 4. Orange: sector-specific pre-trend counterfactuals fitted on
2016Q1–2019Q4 — ρ ∈ [−0.37, +0.14], positive in 2 of 3. The sign of the backtest is not
identified across baseline families; no variant is significant at n = 7 (exact null
P(ρ ≤ −0.32) = 0.25). The "degenerate" specification is extraction/mining, whose steep
pre-2019 downtrend (54 → 26 insolvencies a year) drives a linear trend to a negative
expected count.*

## 10. Reproduction

```bash
cd UK08-scenario-backtest
.venv/bin/python code/01_download.py   # manifests to data/raw/MANIFEST.md
.venv/bin/python code/02_clean.py      # processed tables to data/processed/
.venv/bin/python code/03_analysis.py   # headline statistics (stdout + CSVs)
.venv/bin/python code/03b_redteam.py   # Rev 4 red-team battery -> redteam_*.csv
.venv/bin/python code/04_figures.py    # figures/Figure_{1,2,3,4}*.png
```

## 11. Licence and mandatory manuscript disclosures

- **Bank of England CBES results PDF is © Bank of England (p. 78), not OGL.** It is
  kept in `data/raw/` locally and excluded from any repo by `.gitignore`
  (`data/raw/*` except `MANIFEST.md`); it must not be redistributed.
- The manuscript **must** state: (a) no machine-readable annex of the CBES sectoral
  results exists; the seven sector values were **digitised by the authors** from
  Chart 4.4 (p. 43) by colour segmentation with gridline calibration, precision
  ±0.5 pp (verified against an independent re-digitisation to ≤0.2 pp); (b) source
  attribution "Source: Bank of England, Results of the 2021 Climate Biennial
  Exploratory Scenario (May 2022), Chart 4.4, © Bank of England"; values are
  **re-plotted** (as in Figure 2), the chart image itself is **not reproduced**
  (reproduction would require BoE permission); (c) the NGFS mapping hedge: Late
  Action is the NGFS Delayed Transition scenario *as operationalised by the Bank*,
  and the CBES scenarios "are not identical to those produced by the NGFS" (p. 21).
- Insolvency Service record-level data, ONS environmental accounts, DESNZ QEP and the
  ONS UK Business Counts denominator retrieved via Nomis (Rev 4) are **Open Government
  Licence v3**, Crown copyright; acknowledge accordingly (see `references/verified.csv`).
- **Referee 1 minor 1 / referee 3 MAJOR 3 (not a computation, flagged for the user):**
  the manuscript must state whether the Bank of England was asked for the Chart 4.4
  values before digitising. No such request has been made from this workspace, and
  making one is outside an analysis pipeline's remit. See `BLOCKERS.md`.

## 12. What Rev 4 means for the claim

The defensible statement, with every clause backed by a number in this file:

> The CBES Late Action sectoral ranking — the NGFS Delayed Transition scenario as
> operationalised by the Bank — carried **no detectable positive information** about
> which UK sectors would suffer near-term insolvency stress in the first realised
> energy shock. Measured against pre-pandemic **levels**, every estimate is negative
> (ρ = −0.32 headline; −0.04 to −0.71 across 4 baselines, 9 windows, 36 sector
> mappings, 7 leave-one-out deletions and 4 procedure margins) and **none is
> significant** (exact null P(ρ ≤ −0.32) = 0.25; joint p ≈ 0.16 across variants). The
> design **can** reject a strongly informative ranking (power 0.96 at true ρs = 0.7)
> but **cannot distinguish an uninformative ranking from an anti-informative one**.
> The negative sign is **not robust**: it reverses to **+0.14** under sector-specific
> pre-trend counterfactuals and to **+0.04** on insolvency rates per active company.
> The aggregate flagged-vs-rest contrast (+21% vs +34.8%) points the same way but is
> **not significant** (p = 0.058 at best; p > 0.38 once overdispersion, rates or
> sector trends are allowed for).

What is **not** bounded, and is what the paper should lead with (§A11 points 1–2): the
validation protocol itself, the exact reconciliation to published statistics, the
machine-readable CBES sectoral dataset, and the endogenous-policy blind spot — that
governments shield precisely the sectors scenarios flag, so a gross-of-policy ranking
systematically misorders net-of-policy outcomes, and a realised outcome can only ever
test the net-of-policy version.
