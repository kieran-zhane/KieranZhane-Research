# RESULTS — UK-8: CBES scenario backtest

**Rev 5 — v2 adjudication and envelope repair, 2026-08-07.** Sources: the v2
adversarial reverification (`attacks/V2-ADJUDICATION.md`, 2026-08-06), the
envelope and precision measurement (`attacks/ENVELOPE-CHECK.md`, 2026-08-07),
and, for the Rev 4 layer they amend, `audit/AUDIT.md`, the three referee
reports in `manuscript/red-team/`, and `05-paper-workspaces/ADJUDICATIONS.md`
§A11. **Read §13 first: it carries the adjudicated headline, the exact
permutation p-values, the within-class decomposition, the pre-shock placebo,
the precision intervals and the derived-space envelope.**
**Status: G2 results-real.** Every number below was computed by the listed command on
data downloaded by `code/01_download.py` (provenance: `data/raw/MANIFEST.md`).
Pipeline: `01_download.py → 02_clean.py → 03_analysis.py → 03b_redteam.py →
04_figures.py`, run with `.venv/bin/python` (pinned `requirements.txt`); Rev 5
additions computed by `code/v2/envelope_check.py`, `code/v2/envelope_followup.py`,
`code/v2/raster_resolution.py` and `code/v2/repair_precision_intervals.py`.

> ### The Rev 4 headline was OVERTURNED by the v2 adjudication. Read §13 first.
>
> Rev 4 read the pooled Late Action correlation (**ρ = −0.321**) as evidence the
> CBES ranking carried no information. The v2 adjudication overturned that
> reading: the pooled figure is an artefact of crossing the chart's three
> printed risk-channel classes (within every class the projected ordering is
> exactly right at the headline specification, ρ = +1.000 on all three outcome
> measures), the same pooled negative appears in pre-shock placebo windows with
> no energy shock (median −0.368), and over the full derived space of 24,840
> admissible specifications the statistic spans −1.0000 to +0.9429 with both
> signs nominally significant. The pooled sign is unidentified; the paper now
> leads with the within-class result, the placebo, and the specification space.
> The Rev 4 claim sentences are withdrawn; see `attacks/WITHDRAWN.txt`.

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

## 3. Backtest: the pooled statistic and its variants (Rev 4 layer; the adjudicated reading of every number in this section is §13)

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
  four. P(ρ ≤ −0.5) = 0.133; P(ρ ≤ −0.643) = 0.069. (Rev 5 correction: the Rev 4
  print of 0.055 for the last tail was the strict tail, an artefact of a
  floating-point boundary comparison; permutations attaining the boundary value
  belong in the tail, as they are counted in the other two tails. See §13.2.)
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

Early Action's digitised point values imply the same ordering as Late Action, so
its point ρs coincide throughout; at the stated ±0.5 pp precision that identity
is withdrawn (four admissible Early Action orderings; §13.4). **No Additional
Action is positive in three official variants at the digitised point values:
+0.214 (headline), +0.179 (post-CIGA), +0.357 (compulsory-only)** — see §7.1;
the precision-admissible intervals for those variants are in §13.4.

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

Ratio of growth factors = 1.210 / 1.348 = 0.898. (Rev 5 wording fix, per
adjudication W9: 0.898 is a ratio of growth factors, and +21.0% is 39.7% below
+34.8%; the Rev 4 gloss conflated the two.) Both referee-asserted values (+21%,
+34.8%) reproduce exactly. But the test's inference, which no referee ran:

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
three official variants at the digitised point values: +0.214 (headline), +0.179
(post-CIGA), +0.357 (compulsory-only 2023Q1–2024Q4).** Rev 5 note: even the
narrower scope Rev 4 substituted is withdrawn twice over — the Early Action
point-identity does not survive the stated digitisation precision (§13.4), and
Table A9's own broad mapping grid contains 2 positive cells of 36 (§3.6) — and
the joint formulation carries an exact p ≈ 0.16 (§3.3).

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

## 12. What Rev 4 meant for the claim — WITHDRAWN, superseded by §13

The Rev 4 "defensible statement" that stood here is withdrawn in full. Its
"−0.04 to −0.71" range was a 23-cell one-dimension-at-a-time star through the
headline cell published as a product-space bound; the true range of the same
statistic over the derived product space is −1.0000 to +0.9429 (§13.5), the
star's readout being [−0.7143, +0.1429]. Its "no positive information" reading
was overturned by the within-class decomposition (§13.3) and the pre-shock
placebo (§13.6). The adjudicated statement of what the paper now claims is
§13.1. Do not quote this section; it is retained as audit trail only.

## 13. Rev 5: the v2 adjudication and envelope repair (2026-08-07)

Sources: `attacks/V2-ADJUDICATION.md` (adjudicator's independent rebuild, SEED 0),
`attacks/ENVELOPE-CHECK.md` (analyst's envelope and precision measurement),
`code/v2/_envelope_check_out.json`, `code/v2/_raster_resolution_out.json`,
`code/v2/_repair_precision_intervals.json`. Commands:
`envelope_check.py`, `envelope_followup.py`, `raster_resolution.py`,
`repair_precision_intervals.py` (all in `code/v2/`).

### 13.1 The adjudicated headline

> Pooled across the seven published sectors the Late Action ranking correlates
> negatively with realised excess insolvency (Spearman ρ = −0.321, n = 7, exact
> p = 0.498), but that pooled figure is an artefact of combining the three
> risk-channel classes the chart prints separately: within each class the
> projected ordering matches the realised ordering exactly at the headline
> specification (ρ = +1.000 in all three, on official counts, on the broad
> definition and on rates per active company), and the same pooled negative
> appears in pre-shock windows containing no energy shock (median −0.368), so
> it is not a property of the energy crisis. Over the full derived space of
> 24,840 admissible specifications the statistic spans −1.0000 to +0.9429 and
> both signs reach nominal significance: the pooled sign is unidentified.

Adjudication verdicts: A2, A1, A4, A3 OVERTURNED the Rev 4 claims; A7 and A6
SURVIVES; A5 inadmissible (causal "because" is UNTESTED and removed). Ladder:
Journal of Banking Regulation (below Journal of Financial Stability), per the
adjudication section 7.

### 13.2 Exact permutation p-values (change 5)

The pipeline's parenthetical p-values in §3 were scipy's asymptotic values;
Methods now computes exact two-sided permutation values (full enumeration,
5,040 orderings at n = 7, 720 at n = 6, boundary-attaining permutations counted
in the tail). Asymptotic → exact, at the printed precision:

| variant | ρ | asymptotic (Rev 4) | exact (Rev 5) |
|---|---|---|---|
| LA official headline | −0.321 | 0.482 | **0.498** |
| LA official post-CIGA / post-publication | −0.500 | 0.253 | **0.267** |
| LA broad | −0.536 | 0.215 | **0.236** |
| LA broad post-CIGA | −0.643 | 0.119 | **0.139** |
| LA CVL-only (n=6) | −0.200 | 0.704 | **0.714** |
| LA administration-only (n=6) | −0.314 | 0.544 | **0.564** |
| LA compulsory-only | −0.036 | 0.939 | **0.964** |
| LA rates per active company | +0.036 | 0.94 | **0.964** |
| Trend baselines (both +0.143 variants) | +0.143 | 0.76 | **0.783** |
| Linear trend, degenerate dropped (n=6) | −0.371 | — | **0.497** |
| 2019 seasonal-matched | −0.179 | — | **0.713** |
| 2018–19 average | −0.536 | — | **0.236** |
| 2017–19 average | −0.714 | — | **0.088** |

The Pearson r = −0.438 keeps its asymptotic p = 0.326 and is labelled
asymptotic; 18-section gradient p-values remain asymptotic and are labelled.
Tail convention fix: P(ρ ≤ −0.643) = 0.069 (was printed 0.055, the strict
tail; §3.3).

### 13.3 Within-class decomposition (A2, adjudicator's independent rebuild)

The chart prints three classes (recovered from the raster by
`code/v2/v2_chart_classes.py`, dashed dividers at columns 225.5 and 400.0):
Transition-vulnerable = {coke & petroleum C19, utilities D35}; Transition and
physical = {extraction B05–09, other manufacturing C13–33 ex 19}; Physical =
{food C10–12, crop A01, forestry & fishing A02–03}. At the headline
specification, within-class ρ = **+1.000 in all three classes on all three
outcome measures** (official counts, broad counts, rates per active company).
Block-stratified exact permutation over all 24 within-class relabellings:
**p = 1.000** — the observed configuration maximises the pooled ρ, so no
within-class reshuffling could make the pooled figure less negative.
Transition-exposed union (n=4): +0.800 official, +1.000 rates. The only
negative unions mix physical with transition sectors (−0.500 and −0.100).
Scope over the derived LA space: transition union positive in **82.0%** of
cells (exactly +1 in 18.7%); physical class positive in **67.7%** (+1 in
35.1%).

### 13.4 Digitisation precision: intervals for EA and NAA (envelope part 1)

Stated precision ±0.5 pp; cross-digitisation agreement 0.2 pp; native raster
resolution **4.99 px per pp** (712×567 raster, least squares over 21 bars; the
page 43 text layer has no numeric bar values). Minimum adjacent gaps: LA
**2.01 pp** (10 px) → single admissible ordering, all LA rank statistics are
exact points under the stated error model (an algebraic invariance, not a
Monte Carlo result). EA **0.77 pp** (4 px) and NAA **0.23 pp / 0.31 pp**
(1 px / 2 px, rows 395 vs 396 and 357 vs 359) → four admissible orderings each
at ±0.5 pp (NAA also four at ±0.2 pp; twelve at ±1.0 pp, sign no longer
determined). Consequences: EA and NAA rank statistics are quoted only as
intervals over admissible readings (`_repair_precision_intervals.json`):

| variant | Early Action | No Additional Action |
|---|---|---|
| official, 2021Q3–2024Q4 | [−0.500, −0.321], min exact p 0.267 | [+0.071, +0.321], min exact p 0.498 |
| official, 2022Q2–2024Q4 | [−0.571, −0.500], 0.200 | [0.000, +0.214], 0.595 |
| official, 2022Q3–2024Q4 | [−0.571, −0.500], 0.200 | [0.000, +0.214], 0.595 |
| broad, 2021Q3–2024Q4 | [−0.679, −0.536], 0.088 | [−0.214, −0.071], 0.595 |
| broad, 2022Q2–2024Q4 | [−0.679, −0.607], 0.088 | [−0.107, +0.036], 0.840 |
| official CVL-only (n=6) | [−0.600, −0.200], 0.242 | [−0.029, +0.200], 0.714 |
| official compulsory-only 2023Q1–2024Q4 | [−0.143, +0.071], 0.713 | [+0.036, +0.357], 0.444 |
| official rates per active company | [−0.143, +0.036], 0.713 | [+0.429, +0.607], 0.167 |

The calendar-matched NAA arm (LA transition scheduled from 2031; tested window
wholly inside the delay decade) is therefore **positive under every admissible
reading on the headline specification** (counts +0.07 to +0.32; rates +0.43 to
+0.61; grid medians +0.14 to +0.26; share of grid cells positive 0.637 to
0.773) but carries **no quotable point value**; its EA point-identity with LA
is likewise a property of the point read only. A1's registered falsification
conditions fire under all four NAA orderings; EA pooled stays negative under
all four of its orderings; no adjudicated verdict is precision-sensitive.

### 13.5 The derived-space envelope (envelope part 2; shared tool candidate_space.py v1.0)

Twelve dimensions derived from the paper's own code by AST inspection (arm as
stratum): count definition (2) × margin (4) × baseline (7) × window start (3)
× window end (3) × weighting (2) × denominator (2) × food (3) × extraction (3)
× other manufacturing (2) × crop (2) = 72,576 product cells per arm; 24,840
admissible (exclusions are impossibilities: margin sub-counts definition-free,
rates defined only for flat-2019, rates denominator unpublished for 2025);
**all 24,840 evaluated per arm, zero skipped**; 74,520 cell-strata, matching
the v2 run's defined count exactly. Late Action stratum:

| quantity | value | winning cell |
|---|---|---|
| TRUE MIN | **−1.0000** (n=5, exact p 0.017) | official, cvl_only, lin_trend_drop, 2021Q3–2023Q4, unweighted, counts, C10–12, B05–09, C13–32 ex19, A01 |
| TRUE MAX | **+0.9429** (n=6, exact p 0.017) | official, compulsory_only, lin_trend_drop, 2021Q3–2025Q4, unweighted, counts, C10–11, B05–08, C13–33 ex19, A01 |
| median | −0.2000; 8,280 of 24,840 positive (33.3%) | |

n=7-only cells (16,704): **[−0.9484, +0.7559]**, median −0.1429, 37.9%
positive; min (exact p 0.0028) at official, cvl_only, avg2018_19,
2022Q2–2024Q4, exposure-weighted; max (exact p 0.048) at broad, poisson_trend,
2022Q2–2025Q4, exposure-weighted, food C10. Both signs reach nominal
significance inside the space. The Rev 4 star: 23 of 24,840 cells (0.09%),
readout [−0.7143, +0.1429]; the published "−0.04 to −0.71" was that star's
readout; true extremes outside it by 0.29 (min) and 0.80 (max), the portfolio
defect exhibited on this paper. Named slices: the §7.1-sentence slice (4 level
baselines × 9 windows × 36 mappings × 4 margins × 2 definitions, unweighted
counts; 6,480 cells) runs **[−0.9429, +0.5429]** with 944 positive, 914 of
them official (min at official, administration_only, avg2018_19,
2021Q3–2024Q4, crop A01 ex 01.6/01.7; max at official, administration_only,
avg2017_19, 2021Q3–2023Q4, food C10, extraction B06+B09); the margin=all
continuity slice (2,592 cells) runs **[−0.8571, +0.2500]** with 30 positive,
all broad, none official. Other strata: NAA [−0.8630, +0.9783], median
+0.1786, 72.7% positive; EA cell-identical to LA at the point read. LA
rates-only slice (corrected machinery): [−0.7780, +0.5501], median −0.2000,
27.5% positive.

### 13.6 Pre-shock placebo (A4) and the gradient contrast (A7)

A4 (pooled LA statistic): six derived pre-shock windows (baseline year b,
start Q1 of b+1, end ≤ 2019Q4, ≥ 4 quarters) × two count definitions = twelve
values; **median −0.3676** (official-only −0.4107), range −0.5357 to +0.2594;
at least as negative as the crisis-window −0.321. A7 (18-section intensity
gradient, same windows): **median +0.1311** (official-only +0.1517), range
−0.3395 to +0.4791 — nothing resembling the crisis-window −0.189 appears
pre-shock. The pooled statistic is a standing pre-2020 feature; the gradient
is crisis-specific.

### 13.7 v2 machinery defect, found and fixed (recorded in the register appendix)

`v2_common.build_grid` passed the rate denominator pre-summed to
`Panel.expected_vec`, collapsing every sector's expected count to the
all-sector aggregate; 2,160 rates cells per arm were garbage (LA rates
headline read +0.1429 instead of the published +0.0357). Fixed at the call
site 2026-08-07; acceptance test reproduces Table 6 to the decimal (food
+59.5, crop +48.1, extraction +33.3, forestry +9.3, other +15.3, coke +11.1,
utilities +2.0) and LA rates ρ = +0.0357. Corrected A1 grid aggregates:
LA/EA median −0.2000 (was −0.1495), share positive 0.333 (was 0.387); NAA
median +0.1786 (was +0.2078), share 0.727 (was 0.750). No adjudicated verdict
changes. The paper's own pipeline (`03b_redteam.py`, Table 6) was always
correct.

### 13.8 Released dataset precision statement

`data/processed/cbes_chart44_sectoral.csv` now carries the precision beside
the values (columns `digitisation_precision_pp` = 0.5,
`min_adjacent_gap_pp` and `ordering_resolved_at_stated_precision` per arm), so
the machine-readable release cannot seed rank claims finer than the chart's
resolution (1–2 native pixels on the NAA pairs). Mirrored in
`02_clean.py::digitise_cbes_chart44` so the pipeline reproduces the release.
