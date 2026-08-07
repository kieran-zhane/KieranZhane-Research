# RESULTS, UK-2 "Supplier Failure and Backward-Priced Revenue: Evidence from a Verified Census of 56 GB Supplier Failures"

**Status: Rev 4, revised against the adversarial-protocol-v2 adjudication (`attacks/V2-ADJUDICATION.md`); Rev 3 was the post-red-team computation round (three referees, Energy Economics; unanimous Major revision, no desk-reject; binding adjudication `05-paper-workspaces/ADJUDICATIONS.md` §A10).** All numbers computed 2026-07-15/16 by the commands shown, on data downloaded 2026-07-15 (`data/raw/MANIFEST.md`). Python: `.venv` (`requirements.txt`).

> **Rev 3 headline change, the cap attribution does not survive its own test.** The red team required a horse race between the cap-squeeze and a *cap-free* price-momentum benchmark (current wholesale cost minus a mechanical trailing average of itself, defined over the whole 2016 to 2025 sample). I ran it. **Momentum fits at least as well as the regulator's allowance in every specification, and better at matched parameter counts (§8).** The cap-specific component of the allowance returns HR 0.90 (95% CI 0.51 to 1.57, p = 0.70), but that test is not powered: its minimum detectable effect at 80% power is HR 2.98 per £500/yr (§8b), so it is uninformative about absence and adjudicates nothing. The mechanism the data support is *backward-priced revenue rigidity*, of which the price cap is one instance, not the cause. The title, the abstract and §6 to §7 must drop "the cap did it" and claim the margin mechanism instead. Detail in **§8** below.

### Rev 3 verification of referee-supplied values

Every expected value quoted by referees 1 and 2 was **re-computed from the committed data, never adopted on trust** (`code/06_redteam_analysis.py` prints mine beside theirs and auto-flags disagreement). **All 18 checks AGREE**, including the two that most matter: the identification simulation (gas-only DGP produces the observed M2 configuration with both terms significant in **0 of 2,000** draws; squeeze-only DGP reproduces the sign pattern 53.2% of the time, median squeeze HR 3.15) and the μ-weighted collinearity diagnostic (0.966 vs referee's 0.97). Two immaterial refinements are flagged in §10.

Rev 3 additions vs Rev 2 (adjudication A10 + referee requirements 1 to 11):
- **A10.3 / R1+R2** covariate misdescription resolved: signed **and** clipped estimates reported (§3); `02_clean.py` docstring corrected.
- **A10 / R2** margin restriction reparameterised and **rejected** (p = 0.0017 to 0.0033): the allowance, not the market cost, is the dominant lever (§4).
- **A10.1 / R2** M2a under the paper's own crisis deletion: **1.665 to 1.679, p < 0.001** (§5). Rev 4: over the full family of 33 admissible deletions the HR stays above 1.6 but **7 of 33 return p ≥ 0.05** (§5b).
- **A10.5 / R2** early-warning claim re-scoped: L1b dies without the episode (1.16, p = 0.42) (§6).
- **A10.4** inference: HAC(4) and moving-block bootstrap (§7). **A10.6** scan-corrected p (§8). **A10.10** momentum horse race (§9).
- **A10.8** the 2022 counterexample quantified and explained by composition (§11); the false §3.4 claim corrected.
- **A10.7** Figure 3 redrawn on SOQ; SOQ leads all tables. **R10** NB with estimated α̂ = 0.491.

Rev 2 changes vs Rev 1 (all audit corrections implemented):
- **C1** at-risk denominator convention disclosed; start-of-quarter (look-ahead-free) exposure dual-reported throughout (§2, §3).
- **C2** squeeze recomputed on a consistent TDCV basis (2.7 MWh elec / 11.5 MWh gas, matching the portal's restated cap series); anchors now −£975 (2021 Q4) / +£2,107 (2023 Q1).
- **C3** hazard-association framing; concentration p-value labelled descriptive (post-hoc window); M2 gas HR < 1 framed as conditional/mediation only (VIF computed); spark spread now enters a model (M4); working title revised to drop the causal "kills" phrasing.
- **C4** census narrative quarter-labels aligned to the code's convention; **C5** Bulb 1.7m-vs-NAO ~1.6m and Avro 580k-vs-600k count conflicts recorded in event `notes`; **C6** palette ΔE computation added as `code/05_palette_check.py`; **C7** Ofgem SoM Jan-2026 counting-basis footnote added; archived third-party HTML gitignored.

Pipeline (run in order from the paper folder):

```
.venv/bin/python code/01_download.py         # Ofgem data-portal chart data + Wikipedia founded years
.venv/bin/python code/01b_compile_events.py  # failure event list, source archiving + validation
.venv/bin/python code/02_clean.py            # processed panels (TDCV-consistent squeeze; SOQ; momentum)
.venv/bin/python code/03_analysis.py         # Rev 2 statistics (§1-§7 below)
.venv/bin/python code/04_figures.py          # Figure_1..3
.venv/bin/python code/05_palette_check.py    # CVD palette validation (exit 0 = all PASS)
.venv/bin/python code/06_redteam_analysis.py # Rev 3 red-team computations (§3-§11 below)
```

## 1. Data compiled (command: `01_download.py`, `01b_compile_events.py`)

| dataset | contents | rows / span |
|---|---|---|
| `data/raw/supplier_failures.csv` | failure events 2016 to 2025, each row with ceased-trading date, appointed SoLR, approx. customers, source URLs, and recorded count conflicts | **56 events** (51 domestic incl. Bulb special administration; 5 non-domestic-only) |
| `data/raw/ofgem_active_domestic_suppliers.csv` | Ofgem data portal: active domestic suppliers by fuel type (GB), quarterly end-of-quarter snapshots | Dec 2004 to Dec 2025; 40 (Dec-2015) → **70 peak (Mar-2018 and Jun-2018 snapshots, i.e. 2018 Q1/Q2)** → 17 (Dec-2025) |
| `data/raw/ofgem_supplier_entries_exits.csv` | Ofgem data portal: supplier entries and exits, quarterly | 2016 Q1 to 2025 Q4 |
| `data/raw/ofgem_elec_day_ahead_monthly.csv` | GB electricity day-ahead baseload, monthly average, £/MWh | Jun 2010 to Mar 2026 |
| `data/raw/ofgem_gas_day_ahead_monthly.csv` | GB gas (NBP) day-ahead, monthly average, p/therm | Oct 2009 to Mar 2026 |
| `data/raw/ofgem_spark_dark_spreads.csv` | Ofgem spark & dark spreads, monthly, £/MWh (spark central-efficiency used in M4) | Oct 2007 to Mar 2026 |
| `data/raw/ofgem_cap_costs_direct_debit.csv` | default tariff cap level + wholesale allowance per period, Direct Debit; **portal series is restated at current TDCVs (2,700 kWh / 11,500 kWh)** | 2018/19 winter to Jul-Sep 2026 (24 cap periods) |
| `data/raw/supplier_census_named.csv` | named supplier spells with Wikipedia-sourced entry years | 71 spells, 29 with entry year |

Event-list validation (enforced in code): every row ≥1 fetched source URL; **every 2021 to 2022 failure ≥2 independent sources** (audit: all 32 carry 3 to 5). All 12 source pages archived HTTP 200 (`data/raw/SOURCES_ARCHIVE.csv`). External ground truth (audit §5): the NAO's June-2022 figures, 28 SoLR failures since July 2021 plus Bulb, match the pipeline count exactly; the 70-supplier 2018 peak matches the NAO exactly.

Descriptives (command: `03_analysis.py`, section A):

- Domestic failures by year: 2016: 1 · 2018: 7 · 2019: 8 · 2020: 4 · **2021: 26** · 2022: 3 · 2025: 2 (2017, 2023, 2024: 0)
- Approx. domestic customers affected, summed over events: **5,934,250** (Bulb largest at 1.7 m per the compiled lists; NAO reports ~1.6 m, conflict recorded in the event row)
- Census counting basis: Ofgem data-portal methodology (active licensed suppliers with customers, white labels excluded). *Footnote for the manuscript:* Ofgem's State of the Market highlights (Jan 2026) cites "22 active suppliers" on a different counting basis; the portal series (17 at Dec-2025) is this paper's stated basis.

## 2. Temporal concentration on the 2021 spike (`03_analysis.py` §A; scan correction `06_redteam_analysis.py` §R7)

The window (Aug 2021 to Feb 2022) was chosen after inspecting the data. **Rev 3 answers the post-hoc objection rather than conceding it** (A10.6): I scanned all **114** seven-month windows in 2016 to 2025 and Bonferroni-corrected. The observed window is the argmin as expected, and the finding survives full multiplicity correction with ~17 orders of magnitude to spare. SOQ leads (A10.7):

| quantity | **start-of-quarter (primary)** | end-of-quarter (Rev-1 convention) |
|---|---|---|
| failures in window | 26/51 (51.0 %) | 26/51 (51.0 %) |
| supplier-months in window | 282/5,067 = 5.57 % | 214/4,998 = 4.28 % |
| exact binomial p (post-hoc window) | 1.51 × 10⁻¹⁹ | 2.29 × 10⁻²² |
| **scan-corrected p (114 windows, Bonferroni)** | **1.72 × 10⁻¹⁷** | **2.61 × 10⁻²⁰** |
| rate in window (per 100 supplier-months) | 9.22 | 12.15 |
| rate outside window | 0.52 | 0.52 |
| **rate ratio** | **17.6×** | 23.2× |

Peak months: Sep 2021 (9), Nov 2021 (9), Oct 2021 (4). Referee 2's expected scan-corrected values (2.6 × 10⁻²⁰ / 1.7 × 10⁻¹⁷): **both AGREE**.

**Rev 4 correction to the argmin sentence (`code/v2/a6_full_scan.py`).** The 114-window scan is not the space the window was selected from. Enumerating all **7,260** (start month, length) windows: five windows beat the observed one, and the argmin is **2021-09 to 2021-11, three months, 22/51 failures, rate ratio 27.3**. The observed seven-month window is the argmin of the 114 seven-month windows only. Correcting over all 7,260 windows the observed window still returns **p = 1.099 × 10⁻¹⁵**, so the concentration finding is untouched and only the argmin sentence was overstated. The manuscript now leads with the 7,260-window correction.

## 3. Population-level hazard model, the headline gradient (`03_analysis.py` §B, `06_redteam_analysis.py` §R1)

Quarterly Poisson GLM 2016 Q1 to 2025 Q4 (40 quarters, 51 events), offset log(active suppliers). "Squeeze" = cap wholesale allowance − market wholesale cost of the typical dual-fuel customer, both on the **current-TDCV basis (2.7 MWh elec + 11.5 MWh gas)**. All effects are **hazard associations**, not causal estimates. **SOQ leads** (A10.7).

**Covariate definition corrected (A10.3).** Rev 1 to 2 described the covariate as "the negative part; 0 pre-cap" but estimated the **signed** margin: it ranges **−4.21 to +1.95** and is negative in **22 of 40 quarters** (referee values −4.21/+1.95/22-of-40: **AGREE**), so surplus quarters contribute identifying variation. Both definitions are now reported; the clipped (shortfall-only) version is **stronger**:

| model | covariate | SOQ (primary) | EOQ |
|---|---|---|---|
| M1 | gas day-ahead, per +£50/MWh | 4.67 (2.00 to 10.87), p = 4 × 10⁻⁴ | 5.25 (1.98 to 13.97), p = 9 × 10⁻⁴ |
| **M2a signed** | margin, per £500/yr decrease | **2.730** (1.950 to 3.822), p = 4.9 × 10⁻⁹ | 3.033 (1.939 to 4.744), p = 1.2 × 10⁻⁶ |
| **M2a clipped** | shortfall only, per £500/yr | **3.305** (2.222 to 4.916), p = 3.6 × 10⁻⁹ | 3.756 (2.219 to 6.358), p = 8.3 × 10⁻⁷ |
| M2a split | shortfall arm | 2.529 (1.565 to 4.086), p = 1.5 × 10⁻⁴ | 2.876 (1.559 to 5.308), p = 7 × 10⁻⁴ |
| M2a split | surplus arm | 0.245 (0.045 to 1.340), p = 0.11 (n.s.) | 0.249 (0.045 to 1.381), p = 0.11 (n.s.) |
| M3 NB (α̂ = 0.491) | margin, per £500/yr | 2.794 (1.869 to 4.177), p = 5.5 × 10⁻⁷ | 3.177 (1.989 to 5.073), p = 1.3 × 10⁻⁶ |
| M4 spark spread | central-efficiency spark, per +£10/MWh | n/a | 1.42 (1.12 to 1.81), p = 0.003 |

Referee 2's clipped expectations (3.31 SOQ / 3.76 EOQ): **AGREE** (3.305 / 3.756). The split specification shows the significance is carried by the **shortfall** arm; the surplus arm is insignificant, so the symmetric log-linear form is not rejected but is not what identifies the result.

**M2 joint model, direction only, never a gradient (A10.2).** Rev 2 defended the joint model with *unweighted* diagnostics (corr 0.28, VIF 1.18 to 1.32). That was the wrong statistic for a Poisson likelihood. **Weighted by the fitted μ, corr(gas, squeeze) = 0.966** (SOQ 0.967; referee: 0.97, **AGREE**); 31 to 33 % of total fitted μ sits in two quarters. The joint squeeze HR is correspondingly unstable, **11.80** signed / **23.97** clipped (referee 23.97: **AGREE**) / 6.48 NB(α=1) / **7.29** NB(α̂) (referee 7.29: **AGREE**), against a simulation median of **3.15** under a squeeze-only DGP. **The 11.80 is a noise-inflated tail draw and must never be quoted as a gradient.** The Rev 2 sentence "not a collinearity artifact" is withdrawn; "mediation"/"absorption" framing is withdrawn (the conditional gas HR is significantly *below* one, over-absorption, not absorption; under NB(α̂) it is n.s. at 0.21 to 0.22, which is the specification on which "absorbed" would be accurate).

**What the joint model *is* good for (verified, not assumed):** an identification test. My own simulation (§R11, 2,000 draws each) confirms referee 2 exactly: under a **gas-only DGP** the observed configuration (gas HR < 1, squeeze HR > 1) appears in 3/2,000 = 0.1 % of draws and **with both terms significant in 0 of 2,000**; under a **squeeze-only DGP** the sign pattern appears 53.2 % of the time (referee 54 %: AGREE) with median squeeze HR 3.15 (referee 3.1: AGREE). **The margin-versus-level contrast is genuinely identified, not a definitional artefact.**

## 4. The margin restriction is REJECTED, the allowance is the dominant lever (`06_redteam_analysis.py` §R2)

Per A10, this replaces "the squeeze" as the paper's mechanism claim. Reparameterising the identity into its components on the cap-era sample (2019 Q1+, where both are observed), per £500/yr:

| convention | market cost HR | allowance HR | Wald test of β_cost + β_allow = 0 |
|---|---|---|---|
| **SOQ (primary)** | **3.095** (2.134 to 4.489), p = 2.6 × 10⁻⁹ | **0.076** (0.023 to 0.252), p = 2.6 × 10⁻⁵ | χ² = 8.63, **p = 0.0033** |
| EOQ | 3.556 (2.176 to 5.811), p = 4 × 10⁻⁷ | 0.061 (0.017 to 0.216), p = 1.5 × 10⁻⁵ | χ² = 9.85, **p = 0.0017** |

Referee 2's values (cost 3.19/3.67, allowance 0.07/0.06, p = 0.003/0.002): **all four AGREE**. **The pure-margin restriction is rejected**: the data do not accept the allowance and the cost entering with equal and opposite weight. The asymmetry is the finding, |log HR| **2.58 (allowance) vs 1.13 (cost)** on SOQ, **2.80 vs 1.27** on EOQ, i.e. the allowance side carries **2.2 to 2.3× the log-weight of the cost side**. "The squeeze, with these fixed weights, is the mechanism" is imposed, not found.

## 5. M2a under the paper's own crisis deletion (`06_redteam_analysis.py` §R4)

A10.1: previously unreported and the paper's best asset. Dropping all three crisis quarters (2021 Q3 to 2022 Q1) removes **26 of 51 failures**, leaving 37 quarters and 25 failures:

| sample | SOQ | EOQ |
|---|---|---|
| **excluding 2021 Q3 to 2022 Q1 (the paper's deletion)** | **1.665** (1.232 to 2.248), **p = 0.00089** | **1.679** (1.235 to 2.283), p = 0.00095 |
| excluding 2021 Q4 only | 2.238 (1.433 to 3.493), p = 0.0004 | 2.287 (1.450 to 3.607), p = 0.0004 |

Referee 2's expectations (1.66/1.68, p < 0.001): **AGREE**. This is one deletion out of a family; §5b reports the family, which is what the manuscript now claims.

## 5b. The leave-out-crisis FAMILY, not one deletion (`code/v2/a3_leaveout_windows.py`)

"The crisis window" has no unique definition. Enumerating every contiguous deletion of length 3 to 8 quarters that contains 2021 Q4 gives **33 admissible deletions**, of which the paper's own is one. Over the family: **minimum HR 1.6103**, the point estimate stays **above 1.6 in all 33**, and **21.2 % of the 33 intervals cover 1.0**. **7 of the 33 leave the gradient insignificant:**

| deletion | HR | 95 % CI | p | events left |
|---|---|---|---|---|
| 2021 Q3 to 2022 Q3 | 2.411 | 0.924 to 6.289 | 0.072 | 24 |
| 2021 Q3 to 2022 Q4 | 2.213 | 0.797 to 6.146 | 0.128 | 24 |
| 2021 Q1 to 2022 Q3 | 3.902 | 0.977 to 15.589 | 0.054 | 22 |
| 2021 Q3 to 2023 Q1 | 2.111 | 0.653 to 6.825 | 0.212 | 24 |
| 2020 Q4 to 2022 Q3 | 3.547 | 0.753 to 16.715 | 0.109 | 20 |
| 2021 Q1 to 2022 Q4 | 3.605 | 0.779 to 16.676 | 0.101 | 22 |
| 2021 Q3 to 2023 Q2 | 1.863 | 0.405 to 8.568 | 0.424 | 24 |

**What the manuscript may claim: a stable sign across every admissible deletion. What it must not claim, because the wording is withdrawn: that the gradient "survives excluding the crisis window entirely".** That word claimed robustness across the family and the family does not deliver it. The abstract, Highlight 4, §1, §6.2, §8 and the conclusion are rewritten accordingly; the cover letter too.

## 6. Early-warning claim re-scoped: the lagged signal is within-episode only (`06_redteam_analysis.py` §R5)

| spec (SOQ) | full sample | **excluding crisis window** |
|---|---|---|
| L1b margin, lagged 1 quarter | 1.858 (1.149 to 3.005), p = 0.012 | **1.159 (0.808 to 1.663), p = 0.421, DIES** |
| L2b margin, lagged 2 quarters | 1.434 (1.031 to 1.993), p = 0.032 | 1.183 (0.876 to 1.597), p = 0.273, dies |
| L1b excluding 2021 Q4 only | n/a | 1.438 (1.033 to 2.001), p = 0.031 |
| L1a gas, lagged 1 quarter | 1.99 (0.81 to 4.92), p = 0.14 (n.s.) | n/a |

Referee 2's expectation (1.16, p = 0.42): **AGREE** (1.159, p = 0.421). **The lagged "early-warning" content is an artefact of the single episode**: it is estimated entirely within the crisis and does not generalise. Per A10.5 the supervisory-indicator proposal must be demoted from proposal to corroboration; the abstract's "one- and two-quarter-ahead signal" must be re-scoped to "within the one realisation available".

## 7. Inference: HAC and block bootstrap (`06_redteam_analysis.py` §R6)

Residual lag-1 autocorrelation: **0.174** (M2a SOQ), 0.184 (M2a EOQ), confirming the referees' 0.18 to 0.37 range. HC0 is replaced/complemented:

| spec | HC0 | HAC (Newey-West, 4 lags) | moving-block bootstrap (L = 4, 2,000 reps) |
|---|---|---|---|
| **M2a [SOQ]** | 2.730 (1.950 to 3.822), p = 4.9 × 10⁻⁹ | 2.730 (**2.099 to 3.551**), p = 7 × 10⁻¹⁴ | 2.730 (**1.587 to 7.088**) |
| M2a [EOQ] | 3.033 (1.939 to 4.744) | 3.033 (2.180 to 4.221), p = 4.6 × 10⁻¹¹ | n/a |
| L1b [SOQ] | 1.858 (1.149 to 3.005), p = 0.012 | 1.858 (1.215 to 2.840), p = 0.0042 | 1.858 (**1.093 to 9.036**) |
| L2b [SOQ] | 1.434 (1.031 to 1.993), p = 0.032 | 1.434 (**0.946 to 2.172**), **p = 0.089, loses significance** | n/a |

What moves: **M2a is unaffected** (HAC actually tightens it; the block bootstrap widens it to 1.59 to 7.09 but excludes 1 comfortably). **L2b loses significance under HAC** (p = 0.089), and the block-bootstrap CI for L1b is enormous (1.09 to 9.04, barely excluding 1). Combined with §6, the lagged results cannot bear the weight Rev 2 put on them.

## 8. THE MOMENTUM HORSE RACE, the cap attribution does not survive (`06_redteam_analysis.py` §R8, §R8b)

**This is the Rev 3 finding, and it goes against the paper.** Referees 1 and 3 independently observed that the cap allowance is itself approximately a lagged moving average of past wholesale prices, so the squeeze ≈ *price momentum*, a mechanism that operates on any backward-priced retail book, **with or without a cap**. Construction: `momentum = current market wholesale cost − a strictly backward trailing average of itself` (6- and 12-month windows), on the **identical £/yr-per-typical-customer basis**, defined over the **full 2016 to 2025 sample** (where the squeeze is 0 by construction pre-cap). No look-ahead beyond what the squeeze already has.

Correlation with the squeeze: 0.836 (6-month), 0.881 (12-month); 0.847 within the cap era.

| specification (SOQ) | squeeze HR | momentum HR | AIC |
|---|---|---|---|
| A: squeeze only (M2a) | 2.730 (1.950 to 3.822) | n/a | 106.0 |
| B: **momentum-6m only (cap-free)** | n/a | **8.382** (5.280 to 13.306), p = 2 × 10⁻¹⁹ | **100.5** |
| C: **momentum-12m only (cap-free)** | n/a | **5.132** (3.799 to 6.932), p = 2 × 10⁻²⁶ | **99.6** |
| D: head-to-head (squeeze + mom6) | 1.191 (0.732 to 1.938), p = 0.48 | 5.082 (1.998 to 12.926), p = 0.0006 | 101.0 |
| E: head-to-head (squeeze + mom12) | 0.715 (0.383 to 1.335), p = 0.29 | 6.843 (2.704 to 17.318), p = 5 × 10⁻⁵ | 99.9 |

**Cap-era only** (2019 Q1+, so momentum gets no advantage from the pre-cap years the squeeze cannot reach): momentum still wins, AIC 70.4 vs 76.1 (SOQ, ΔAIC 5.7) and 73.9 vs 82.9 (EOQ, ΔAIC 9.0), each with one parameter apiece.

**I applied to myself the standard referee 2 imposed on M2** (this is why the head-to-head coefficients in D/E must *not* be quoted as a contrast): μ-weighted corr(squeeze, momentum) = **0.944 to 0.946**. The reliable evidence is therefore the **non-nested AIC comparison of the separate models**, which is scale-invariant and does not depend on the unstable joint contrast.

**Fairest race**, both benchmarks given the composition control the data demand (§9):

| specification | AIC squeeze + composition | AIC momentum + composition | ΔAIC | joint model |
|---|---|---|---|---|
| SOQ | 91.3 | **90.7** | 0.6 | squeeze 2.556 (p = 0.044), mom6 3.475 (p = 0.008), **both survive** |
| EOQ | 95.2 | **93.2** | 2.0 | squeeze 2.815 (p = 0.054), mom6 4.640 (p = 0.0014) |

**The sharpest test of cap-specificity** (referee 1 MAJOR 1(b)), decompose the allowance into the part a mechanical trailing average predicts and a **regulatory residual** (the discreteness and reset-lag that make the cap a cap and that momentum *cannot* mimic). The auxiliary regression gives R² = 0.513, so **49 % of allowance variance is genuinely regulatory-specific and well-measured**, yet it carries **no hazard information whatsoever**:

| convention | momentum-6m | **regulatory residual** |
|---|---|---|
| SOQ | 6.160 (3.378 to 11.232), p = 3 × 10⁻⁹ | **0.895 (0.512 to 1.565), p = 0.70** |
| EOQ | 8.565 (4.000 to 18.340), p = 3 × 10⁻⁸ | **0.968 (0.484 to 1.938), p = 0.93** |

**Verdict, the cap attribution is NOT earned, on the horse race alone.** Without the composition control, momentum beats the squeeze outright (referee 3's outcome iii), by 7.6 AIC at matched parameter counts rather than the 6.4 Rev 3 reported from a mismatched comparison (§8c). With the control, they are statistically indistinguishable (ΔAIC 0.6 to 2.0; outcome ii) and both retain independent significance. The regulatory-residual test contributes nothing either way, because it is not powered (§8b). The supported claim is **backward-priced revenue rigidity, the failure hazard responds to the gap between current wholesale cost and a backward-looking revenue benchmark, of which Ofgem's cap allowance is one instance and not a privileged one**. The Rev 2 title's cap-caused framing, and any claim that regulatory discreteness timed the cluster, must go. What survives and is worth the headline: the margin (not the price level) is the state variable (§3, §5), and the allowance side dominates the cost side within the margin (§4).

## 8b. The regulatory-residual test is NOT POWERED (`code/v2/a4_residual_power.py`)

The 0.895 (0.512 to 1.565), p = 0.70 above was read in Rev 3 as an exactly determined null. It is not. Simulating this exact design at a grid of true residual effects, 600 panels per grid point:

| θ | true residual HR per £500/yr | power |
|---|---|---|
| 0.1 | 1.199 | 0.187 |
| 0.3 | 1.725 | 0.373 |
| 0.5 | 2.482 | 0.705 |
| 0.6 | 2.977 | 0.857 |
| 0.8 | 4.282 | 0.995 |

**Minimum detectable HR at 80 % power: 2.98 per £500/yr.** The design cannot detect anything short of a near-tripling, and the reported interval admits a 49 % hazard reduction and a 57 % increase. **The exact-null wording is withdrawn from `RESULTS.md`, `MANUSCRIPT.md` §6.3 and the cover letter.** The reported quantity now stated is the MDE, and the test is reported as adjudicating nothing.

## 8c. The race at MATCHED parameter counts (`code/v2/a1_price_level_race.py`)

Rev 3's Table 4 compared a three-parameter squeeze model (M2a carries the cap-in-force dummy that Methods 5.1 requires) with two-parameter momentum models, and reported a 6.4 AIC gap. Rerun at matched parameter counts, SOQ, full sample:

| model | AIC, dummy in every model | AIC, dummy in no model |
|---|---|---|
| squeeze (M2a) | 106.041 | 110.668 |
| momentum-6m | 99.210 | 100.465 |
| momentum-12m | **98.397** | **99.643** |

**Momentum's advantage is 7.6 AIC (dummy in all) or 11.0 AIC (dummy in none), not 6.4.** Correcting the mismatch moves the result further in the direction §8 already concluded. Table 4's caption ("Single-covariate models") is the fault and is corrected; §6.3's "one parameter apiece" attaches to the cap-era comparison, where the dummy is identically 1 and drops, and is correct there.

*Caveat stated for the record:* the pre-cap-only race (12 quarters, 8 failures) yields an uninterpretable momentum HR of ~3,913 with a CI spanning seven orders of magnitude (p = 0.053), that sub-sample is far too thin to carry any inference and is reported only to forestall the suggestion that momentum's advantage was checked there.

## 9. The 2022 counterexample, and what the entrant-pool covariate can carry (`06_redteam_analysis.py` §R9; identity re-derived in `code/v2/98_document_checks.py`)

Referee 1's counterexample, from the paper's own `census_quarterly.csv`, is real and was never discussed:

| quarter | squeeze £/yr | allowance £ | failures | SOQ at risk | hazard/100 sup-months (SOQ) | entrant pool (SOQ) |
|---|---|---|---|---|---|---|
| 2021 Q3 | −480.2 | 385 | 10 | 49 | 6.80 | 9 |
| **2021 Q4** | **−975.2** | 520 | **14** | 44 | **10.61** | 4 |
| **2022 Q1** | **−975.5** | 520 | **2** | 26 | **2.56** | **0** |
| 2022 Q2 | +18.7 | 1,019 | 0 | 24 | 0.00 | 0 |
| **2022 Q3** | **−925.1** | 1,019 | **1** | 24 | **1.39** | **0** |
| 2022 Q4 | +1,167.3 | 2,335 | 0 | 23 | 0.00 | 0 |

Three quarters at essentially identical squeeze depth (−£975.52, −£975.17, −£925.08; spread £50.44) produced hazards spanning **7.6× (SOQ) / 12.4× (EOQ) / 14× on raw counts**. Referee 1's "~13×" is the **EOQ** ratio, **AGREE** (12.4×); on the look-ahead-free SOQ convention the gap is 7.6×, because the EOQ denominator already nets out 2021 Q4's own failures. This breaks the homogeneous-hazard premise: the covariate is the same and the outcome is not.

Adding the entrant-pool share of the at-risk pool (post-2015 net entrants still active ÷ active suppliers, SOQ, per 10 pp):

| model (SOQ) | margin HR | entrant-share HR (per 10 pp) | AIC |
|---|---|---|---|
| M2a baseline | 2.730 (1.950 to 3.822) | n/a | 106.0 |
| **M2a + composition** | **5.693** (2.688 to 12.058), p = 5.6 × 10⁻⁶ | **2.155** (1.146 to 4.052), p = 0.017 | **91.3** |
| M2a × composition (interaction) | 3.117 (1.605 to 6.056), p = 0.0008 | 1.975 (1.227 to 3.179), p = 0.005 | n/a |
| interaction term | **squeeze × entrant share: 1.651 (1.278 to 2.132), p = 0.00012** | | |

The control improves fit sharply (**ΔAIC −14.7**), the margin gradient *strengthens* rather than weakening, and the interaction is strongly significant. Every one of these numbers reproduces. **The Rev 3 reading of them does not.**

**Rev 4: the covariate carries no cohort content, and the frailty interpretation is WITHDRAWN.** Over every committed row, on both conventions, `entrant_pool == max(0, active_suppliers − 40)` with max absolute deviation **exactly 0.0** (40 EOQ rows, 39 SOQ rows). The baseline 40 is the December 2015 `Total` in `ofgem_active_domestic_suppliers.csv`; `02_clean.py` builds the series as `net_entry.cumsum().clip(lower=0)` from 2016 Q1 and the portal's net-entry series telescopes to the census level difference, so the identity is structural, not coincidental. Entered "per 10 pp" the covariate is therefore **max(0, 1 − 40/N)**, a clipped monotone deterministic function of the exposure count N that already enters the model as **log N in the offset**. Consequences, and nothing beyond them:

- the **ΔAIC −14.7** is a relaxation of the offset's unit exposure elasticity, not a second covariate;
- the interaction **1.651** is a **margin-by-f(N)** interaction, i.e. the gradient is steeper in quarters with more active suppliers;
- **"by 2022 Q1 that pool was empty"** is the statement **N ≤ 40**, true in all sixteen quarters from 2022 Q1 on.

The frailty and cohort readings are removed from the abstract, Highlight 5, §1, §2.1, §2.4, §3.4, §4.4, §5.1, §5.4, §6.3, §6.4, §7.1, §7.3, §8, the conclusion, Table 5's caption, Figure 3's caption and annotation, and the visual abstract. **Table 5's entrant-pool column is a count (9, 4, 0, 0), not the share its caption claimed; as a share 2021 Q3 is 9/49 = 18.4 %.** Corrected. (Proxy caveat retained: the portal's entries/exits series does not name firms.)

**Also corrected: "three quarters within £50/yr of one another" is £50.44** on the committed values (−975.52, −975.17, −925.08), so the manuscript now states 50.44 (§6.4).

**§3.4's claim is corrected (quarter-by-quarter audit).** The manuscript says the 2022 resets "raised the allowance substantially", implying that is why failures did not recur. Checking every quarter: the April 2022 reset raised the allowance £520 → £1,019 (**+£499, true**) and the October 2022 reset £1,019 → £2,335 (**+£1,316, true**), but **2022 Q3 (Jul-Sep) still sat at a −£925/yr squeeze**, within 5 % of the 2021 Q4 trough, because it ran on the April allowance while market cost spiked to £1,944/yr; the October reset had not yet arrived. **Referee 1 is right: the sentence is false as an explanation for Q3 2022.** The resets did not prevent a deep squeeze. What else differed between those quarters is **not identified here**: the at-risk count fell from 49 entering 2021 Q3 to 24 entering 2022 Q3, and no covariate in the public data separates the frailty of the population from its size.

## 10. Kaplan-Meier by entry cohort (command: `03_analysis.py`, section C)

Named subsample: 29 spells with Wikipedia-infobox entry years (year precision; entry = 1 July of founding year), 9 failure events. **Caveats: (i) entry years available for only 9 of 51 domestic failures; (ii) survivors enter via Wikipedia notability, which correlates with size/incumbency, so the incumbent survival advantage is partly a notability artifact. Log-rank p is descriptive.**

| cohort | n | events | S(10y) | median survival |
|---|---|---|---|---|
| pre-2010 incumbent | 15 | 2 | 1.00 | not reached |
| 2010 to 2014 entrant | 4 | 2 | 0.38 | 8.4 y |
| 2015+ entrant | 10 | 5 | 0.34 | 6.3 y |

Log-rank across cohorts: χ² = 12.58, p = 0.002 (descriptive). Referee 2 (m4) additionally notes that trade exits are censored as non-informative although Robin Hood Energy and Bristol Energy were distressed exits (bias direction *strengthens* the cohort contrast, since both are 2015+ spells), and that S(10y) = 1.00 for incumbents is knife-edge, Solarplicity's spell is 10.12 years under the 1-July entry convention, so a late-2009 founding would put its failure inside ten years. Both are recorded here as manuscript caveats; neither is a computation this stage can resolve.

## 11. Cox PH with time-varying covariates (command: `03_analysis.py`, section D)

lifelines `CoxTimeVaryingFitter`, supplier-month panel (29 suppliers, 2,314 supplier-months, 9 events, 2016-01 to 2025-12), ridge penalizer 0.01:

- gas day-ahead, per +£10/MWh: HR 0.970 (0.789 to 1.192), p = 0.77
- cap squeeze shortfall, per £500/yr: HR 0.942 (0.403 to 2.202), p = 0.89
- supplier age (years): HR 0.972 (0.933 to 1.012), p = 0.17
- age-only, unpenalized: **HR 0.836 per extra year of age (0.725 to 0.964), p = 0.014**

The supplier-level Cox is underpowered (9 events) and the named subsample under-represents 2021 crisis casualties; the population model (§3) is the paper's hazard-ratio estimate for market-wide covariates. The age gradient is directionally consistent with the KM cohort contrast.

## 12. Figures (command: `04_figures.py`; 300 dpi, Okabe-Ito CVD-safe palette)

Palette validation **computed by `code/05_palette_check.py`** (Machado et al. 2009 severity-1 protan/deutan simulation, CIE Lab ΔE; target ≥ 12): Figure 1 mark set min ΔE = 43.3; Figure 1c fill pair = 91.9; Figure 2 cohort set = 37.2; Figure 3 set = 33.8; all five checked sets PASS (worst pooled-across-figures pair 17.9, deutan, those marks never co-occur in one figure). Line styles / direct labels provide secondary encoding; single y-axis per panel.

- **Figure_1.png**, *Figure 1: The 2021 failure cluster against wholesale prices and the regulated margin. (a) Monthly GB domestic supplier failures (SoLR appointments plus the Bulb special administration), 2015 to 2025; (b) GB day-ahead wholesale prices, monthly averages, £/MWh (gas converted from p/therm at 29.3071 kWh/therm); (c) price-cap wholesale allowance minus contemporaneous market wholesale cost, typical dual-fuel Direct-Debit customer on the current-TDCV basis, £/year, negative (vermillion) = shortfall; 2021 Q4 quarterly mean −£975/yr. Shaded band: Aug 2021 to Feb 2022. Sources: Ofgem data portal; failure list compiled from Ofgem SoLR notices and four corroborating published lists.*
- **Figure_2.png**, *Figure 2: Kaplan-Meier survival by entry cohort, named subsample (29 suppliers, 9 failures; entry years from Wikipedia infoboxes, year precision; notability-selection caveat in §10). Shaded: 95 % CIs. Log-rank χ² = 12.6, p = 0.002 (descriptive).*
- **Figure_3.png**, *Figure 3 (Rev 3, redrawn on start-of-quarter exposure): Regulated margin vs realised failure hazard, price-cap era (2019 Q1 to 2025 Q4). Points: quarters (x = cap wholesale allowance − market wholesale cost, £/year, current-TDCV basis; y = domestic failures per 100 supplier-months, **start-of-quarter exposure**). Curve: Poisson fit (M2a) with 95 % CI. 2021 Q3/Q4 and 2022 Q1/Q3 are labelled: the last three sit within £50.44/yr of one another in margin depth with 14, 2 and 1 failures, so something other than the margin differs; §9 states what the public data can and cannot identify it as.*
  - **Rev 3 change (A10.7):** Figure 3 previously used EOQ exposure exclusively, which inflated the 2021 Q4 point by **69 %** (17.95 vs 10.61 per 100 supplier-months), referee 2's "~70 %" estimate: **AGREE**. The figure now uses SOQ throughout and annotates the counterexample rather than leaving it unexplained.

## 13. Verification log: agreements and disagreements with the referees

Auto-checked by `code/06_redteam_analysis.py` (prints mine vs theirs, flags automatically). **18/18 AGREE, no disagreements.**

| referee value | expected | computed | verdict |
|---|---|---|---|
| signed covariate range / negatives | −4.21 to +1.95; 22/40 | −4.214 to +1.951; 22/40 | AGREE |
| M2a clipped (SOQ / EOQ) | 3.31 / 3.76 | 3.305 / 3.756 | AGREE |
| cost HR (SOQ / EOQ) | 3.19 / 3.67 | 3.095 / 3.556 | AGREE (3.0 % / 3.1 %) |
| allowance HR (SOQ / EOQ) | 0.07 / 0.06 | 0.076 / 0.061 | AGREE |
| margin-restriction p (SOQ / EOQ) | 0.003 / 0.002 | 0.0033 / 0.0017 | AGREE |
| μ-weighted corr(gas, squeeze) | 0.97 | 0.966 | AGREE |
| joint HR clipped | 23.97 | 23.972 | AGREE |
| NB α̂ | 0.49 | 0.491 | AGREE |
| NB(α̂) joint squeeze | 7.29 | 7.289 | AGREE |
| M2a excl. crisis window (SOQ / EOQ) | 1.66 / 1.68 | 1.665 / 1.679 | AGREE |
| L1b excl. crisis window | 1.16, p = 0.42 | 1.159, p = 0.421 | AGREE |
| scan-corrected p (EOQ / SOQ) | 2.6e-20 / 1.7e-17 | 2.61e-20 / 1.72e-17 | AGREE |
| gas-only DGP, both significant | 0 / 2,000 | 0 / 2,000 | AGREE |
| squeeze-only DGP sign pattern / median HR | 54 % / 3.1 | 53.2 % / 3.15 | AGREE |
| 2021Q4→2022Q3 hazard gap | ~13× | 12.4× (EOQ) | AGREE |
| Figure 3 EOQ inflation | ~70 % | 69 % | AGREE |

**Two immaterial refinements (flagged, not disagreements):**
1. **A10's "|log HR| ≈ 2.8 vs 1.16"** mixes conventions: 2.80 is the **EOQ** allowance and 1.16 the **SOQ** cost. On a consistent convention the ratio is **2.29× (SOQ: 2.582/1.130)** or **2.21× (EOQ: 2.802/1.269)**, not 2.4×. The conclusion (allowance dominates cost by roughly 2×) is unchanged.
2. **Referee 1's "~13× hazard gap"** is the EOQ ratio (12.4× computed). On the SOQ convention the paper now leads with, the gap is **7.6×**. Still a homogeneous-hazard violation; the manuscript should quote the SOQ figure for consistency.

**Not computable at this stage (reported, not worked around):**
- **Cross-sectional cap exposure** (referee 1 MAJOR 1(b)(2)): apportioning failures between capped SVT books and unhedged fixed-tariff books requires per-supplier default-tariff shares. Ofgem's portal aggregates small suppliers ("Small Suppliers" column), so this is not derivable from data in hand; it needs administrators' reports or an Ofgem RFI. **This is the main remaining threat to any cap attribution** and, given §8, the manuscript must simply bound the claim rather than attempt it.
- **Institutional gaps** (A10.9: Energy Price Guarantee, Market Stabilisation Charge, first cap period 3 months not 6, 2017 PPM safeguard cap): these are manuscript/literature corrections, not computations. The PPM safeguard-cap robustness check *is* feasible, `data/raw/ofgem_cap_costs_prepayment.csv` is already downloaded, but was out of scope for this pass; flagged in BLOCKERS.
- **Deposit of the census with a DOI** (A10, R3): requires a Zenodo account, a user action.

## 14. Data provenance summary

- **Failure events**: Ofgem press releases/guidance (GB Energy, Solarplicity, Toto, Rebel, Tomato) + five published failure lists (The Energy Shop, EnergyScanner, AquaSwitch, Choose.co.uk, BusinessEnergyUK), fetched and archived 2026-07-15; per-row URLs in the CSV; ≥2 sources per 2021 to 2022 event; count conflicts (Bulb, Avro, National Gas and Power) recorded in `notes`. Date discrepancies (± days, announcement vs appointment) noted per row; analysis is monthly/quarterly.
- **Census, wholesale prices, cap levels**: Ofgem data portal chart data served by everviz (`https://app.everviz.com/inject/{id}/`; audit confirmed payloads byte-identical to the live portal and OGL-licensed). The cap series is restated by Ofgem at current TDCVs; the squeeze uses the matching basis (see `02_clean.py`).
- **Entry years**: Wikipedia infoboxes via MediaWiki API (28 unique suppliers parsed; CC BY-SA, attribute in the data-availability statement).
- **Licence hygiene**: archived third-party HTML under `data/raw/sources/` is for local verification only and is gitignored (`.gitignore`); Ofgem data is OGL v3.
- Non-domestic-only failures (CNG, MA Energy, Xcel, National Gas and Power, Uttily) retained in `supplier_failures.csv` flagged `domestic_supplier=False`, excluded from the domestic analysis.

## 15. Manuscript metadata: abstract length (`_shared-tools/submission_gate.py --check abstract`)

Recorded here so the count stated to the editor in `manuscript/response-to-reviewers.md` can be
checked against this ledger rather than taken on trust. Counted on the abstract of
`manuscript/MANUSCRIPT.md` and on the abstract of the built `manuscript/UK02.docx`, which carries
four inline equations as OMML objects.

| Counting convention | MANUSCRIPT.md | UK02.docx |
|---|---:|---:|
| Whitespace-separated tokens (every symbol inside an inline equation counted separately in the markdown) | 315 | 303 |
| Hyphenated compounds split into their parts | 333 | 319 |
| Each inline equation counted as one word, which is how Word counts it | 303 | 303 |

The markdown and the .docx agree at 303 because each OMML equation object occupies exactly one
token in Word. No abstract word limit for Energy Policy is recorded in
`03-journals/SUBMISSION-FACTS.md`; that is an absence in this programme's own notes and is not a
statement by the journal. The response letter therefore reports the count and asks the editor for
a limit rather than asserting one.
