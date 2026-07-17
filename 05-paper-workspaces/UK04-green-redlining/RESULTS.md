# RESULTS — UK-4 — **Rev 3, post-red-team rebuild**

Run date: 2026-07-17. Every number below was computed by the Rev 3 pipeline
on data documented in `data/raw/MANIFEST.md` and the pre-built register
aggregate `data/processed/epc_la_year_band_tenure.csv`. Full printout:
`data/processed/analysis_results.txt`. Reproduce:

```
python code/00_epc_aggregate.py    # 68 GB register -> LA x year x band x tenure (committed, ~71s)
python code/01_download.py         # downloads + manifest (UK Finance removed; Census TS054 added)
python code/02_clean.py            # ppd_la_month, tenure, rural, centroids, possessions, imd
python code/03_analysis.py         # triple-difference + pre-trend + spatial + power
python code/04_figures.py          # Figure_1 incidence, Figure_2 triple-diff event study
```

## What changed at Rev 3 (three referees, unanimous Major revision)

1. **UK Finance data DROPPED entirely** (user decision): unconfirmable reuse
   terms, series discontinued 2021Q4, ~73% lender coverage. The
   credit-allocation claim is **deleted, not rescued** — referee 2 showed
   β_D = −0.1402 collapses to −0.0346 (p=0.16) under one house-price control
   from our own PPD panel and −0.0173 (p=0.25) under full controls.
2. **The paper is rebuilt** around the one design with a real identifying
   restriction: the 21 January 2026 EPC-C-by-2030 announcement, which binds
   the **private-rented sector only**. Identification = triple-difference
   (D-or-below share × PRS share × post) on Land Registry transactions.
3. **Composition rebuilt from the property-level register** (23,568,263
   domestic certificates, 2012–2026), aggregated by `00_epc_aggregate.py` to
   LA × year × band × tenure. This retires the certificates-vs-dwellings
   denominator problem and adds the tenure resolution the design needs.
4. MEES and the IMD/rural composition facts are **demoted to appendix /
   descriptive** (see §5).

## Independent verification of the register aggregate (adopt nothing on trust)

Computed directly from `epc_la_year_band_tenure.csv` (matches the figures the
coordinator supplied — I recomputed, did not adopt): **23,568,263**
certificates, **320** LAs, D-or-below share **53.24%**, private-rented share
**18.77%**.

## THE CENTRAL RESULT: the triple-difference does NOT identify

### Face-value estimate (log transactions), monthly LA panel 2024-01–2026-05, N=9,214, 318 LAs, LA + month FE, cluster-LA:

| term | β | SE | p |
|---|---|---|---|
| zD × post (low-EPC, any tenure) | +0.0169 | 0.0073 | 0.021 |
| zPRS × post (high-PRS, any EPC) | −0.0140 | 0.0081 | 0.087 |
| **zD × zPRS × post (triple-diff γ)** | **+0.0235** | **0.0068** | **0.0005** |

Prices: **γ = +0.0009 (SE 0.0065, p=0.88) — null.** So no price response on
the PRS margin at all.

### The joint pre-trend test the prior draft never ran — and it FAILS

Cluster-robust joint Wald test that the 24 pre-announcement monthly triple
interactions (zD×zPRS×month) are zero:

| outcome | triple-diff pre-trend F(24, ·) | p |
|---|---|---|
| **log transactions** | **7.62** | **4.7e-20** |
| log median price | 8.51 | 1.3e-22 |

For comparison, the naive zD×post design (the prior headline) fails too:
F(24)=5.84 (p=9.6e-15) transactions; excl. SDLT months F(22)=5.05 (p=1.3e-11);
prices F(24)=3.43 (p=2.9e-07). (Red-team referee 2 reported F(11)=7.66 on a
shorter 2025-only window; my longer 25-month window reproduces the same
verdict independently — the design fails pre-trends whichever window is used.)

**These failures are the same order as, or worse than, the MEES event studies
(F=8.4/8.0) that this project already demoted to "descriptive."** By the
paper's own claim-discipline standard, the +2.35% triple-difference **cannot
be attributed to the announcement.** The pre-period path is visibly not flat
(Figure 2): individually significant swings of −0.033 (2024-03), −0.024
(2025-07), etc.

### The face-value estimate is also fragile

| robustness (log transactions γ) | γ | SE | p |
|---|---|---|---|
| baseline (cluster-LA) | +0.0235 | 0.0068 | 0.0005 |
| cluster-REGION (10 clusters; few-cluster caveat) | +0.0235 | 0.0054 | <0.001 |
| region × month FE (HC1) | **+0.0145** | 0.0072 | 0.046 |
| England only | +0.0252 | 0.0068 | 0.0002 |
| drop SDLT months 2025-03/04 | +0.0241 | 0.0069 | 0.0005 |
| **drop provisional 2026-04/05** | **+0.0117** | 0.0063 | **0.065** |
| within-PRS D-share treatment | +0.0301 | 0.0074 | 0.0001 |
| + outright-share × post control | +0.0251 | 0.0073 | 0.0006 |

Two findings that kill the causal reading: (i) region×month FE cut γ by 38%
(to +0.0145) — most of the signal is between-region monthly variation, not
within-region response; (ii) **dropping the two provisional
registration-lag months (2026-04/05) removes significance (+0.0117,
p=0.065)** — the entire post response loads on the two months whose data are
materially incomplete (Figure 2: the two orange points). National PPD counts
fall 42,002 (2026-03) → 33,193 (2026-04) → 14,746 (2026-05): those months
will roughly double as registrations arrive.

### Power (honest MDE)

MDE at 80% power, 5% two-sided = 2.80 × SE:

| design | estimate | SE | MDE(80%) | \|est\|/MDE |
|---|---|---|---|---|
| naive DiD zD×post (transactions) | +3.39% | 0.0085 | 2.4% | 1.42 |
| triple-diff γ (transactions) | +2.35% | 0.0068 | 1.9% | 1.24 |
| triple-diff γ (prices) | +0.09% | 0.0065 | 1.8% | 0.05 |

The transactions estimates sit ~1.2–1.4× their MDE — a first significant
estimate at the detection boundary of a four-month window. If the true effect
were ~1%, power is low and the expected published magnitude conditional on
significance is ≈2× the truth (Type-M / exaggeration). Even setting the
failed pre-trend aside, this design cannot credibly distinguish a real ~1%
effect from noise on four months of partly-provisional data.

### Spatial dependence (referee 2's Moran's I concern, on the new design)

Moran's I (k=10 NN, row-standardised, 999-perm), N=318:

| quantity | I | perm p |
|---|---|---|
| z(EPC D-below share) | 0.343 | 0.001 |
| z(Census PRS share) | 0.472 | 0.001 |
| LA post−pre change in log transactions | 0.298 | 0.001 |

Treatment intensities and the outcome change are all strongly spatially
clustered; LA-clustered SEs alone overstate precision. Region-clustered SEs
and region×month FE are reported above. (The prior deleted credit
cross-section's residual Moran's I was 0.644; that regression no longer
exists.)

## What survives without UK Finance: one clean DESCRIPTIVE fact

**The incidence asymmetry (Figure 1).** From the property register
(tenure-resolved, all lodgement years):

| tenure | D-or-below share | certificates |
|---|---|---|
| owner-occupied | **65.3%** | 11,468,751 |
| private rented | **58.3%** | 4,423,537 |
| social rented | 40.0% | 4,253,570 |
| all | 53.2% | 23,568,263 |

**The 2030 EPC-C mandate binds private-rented stock, which is BETTER-rated
than the owner-occupied stock it leaves untouched.** The policy targets the
*better* half of the low-efficiency stock; the worst-rated stock is
owner-occupied and outside the mandate. This is a clean, novel, policy-
relevant descriptive fact that requires no identification — and it directly
contradicts a "worst-first" reading of the mandate. It also explains why the
triple-difference is weak: cross-LA corr(EPC D-below share, Census PRS share)
= **−0.179** (and within-PRS D-share vs PRS share = −0.285) — the areas with
the most low-EPC stock are *not* the high-PRS areas, so the interaction the
design needs is thin to begin with.

Caveats on this fact (documented, load-bearing): it is a **certificate-flow**
composition pooled over 2012–2026 (the committed aggregate carries no UPRN,
so latest-per-property dedup is not possible from it; a re-certified property
counts once per lodgement). As a *share* (D-or-below / all, within tenure)
it is robust to that, but it is a certificate share, not a dwelling share.
It partly replicates ONS annual EPC statistics and Buyuklieva et al. (2024,
Frontiers in Sustainability), who use ~14M property-level EPCs with
multilevel models by deprivation and rural/urban — so it must be **cited, not
led with** as novel, except for the specific tenure-incidence-vs-mandate framing.

## Demoted to appendix / descriptive (§5)

- **MEES event studies** (Apr 2018 / Apr 2020): both fail joint pre-trends
  (F=8.4 transactions, F=8.0 lending) — kept only as an appendix note.
  Fuerst, Huang & Sheppard (2025, Energy Policy) already own the MEES quantity
  margin with 520k property-level listings, a boundary RDD, and a finding of
  increased PRS sales post-MEES; an LA-level continuous-treatment DiD that
  fails its pre-trends cannot compete and is not presented as a result.
- **IMD × EPC gradient and the rural-vs-deprivation reversal**: confirmatory
  replications of Buyuklieva et al. (2024) and ONS annual statistics — cite,
  do not lead.

## Corrections carried from Rev 2

- Log-point→percent: log coefficients are reported as `exp(β)−1` percentages
  (γ=+0.0235 → +2.38%; the deleted credit band "12–18%" was overstated —
  −0.1237…−0.1797 → −11.6% to −16.4%). The credit claim is deleted regardless.

## Figures (300 dpi, colour-blind-safe: Okabe–Ito)

- **Figure_1_incidence_by_tenure.png** — D-or-below share of the certified
  stock by tenure (owner 65.3% > PRS 58.3% > social 40.0%; register,
  2012–2026). The mandate (PRS-only) binds the better-rated stock.
- **Figure_2_triple_diff_event_study.png** — triple-difference event study
  on log transactions: monthly zD×zPRS coefficients, 95% CI, base 2026-01
  (announcement). Pre-path not flat (joint F=7.62, p<1e-19); the post
  response loads on the two provisional registration-lag months. The design
  does not identify.

## HONEST ASSESSMENT: does a paper remain?

**The causal paper does not survive.** Every event-study design in this
project — MEES 2018, MEES 2020, the naive 2026 DiD, and now the
theoretically-motivated 2026 triple-difference — **fails a joint pre-trend
test.** The triple-difference, which was the identification the referees
demanded be brought into the paper, fails as decisively as the designs it was
meant to replace (F=7.62, p≈5e-20), is null on prices, halves under
region×month FE, and loses significance when the two incomplete months are
removed. Per the brief: this is the finding, stated plainly rather than
salvaged. There is no credible causal estimate of the 2026 announcement
effect in these data at this time.

**What remains is not a Q1-journal causal paper but could be one of:**
1. A short **descriptive / measurement note**: the tenure-resolved incidence
   fact (the mandate misses the worst, owner-occupied stock), plus the honest
   null — "why LA-level quasi-experimental designs cannot yet identify the
   2026 announcement effect" (four months of provisional data; pre-trends
   dominated by SDLT forestalling and spatial regional shocks; the D×PRS
   interaction is thin because low-EPC and high-PRS geographies diverge,
   corr = −0.18). This is publishable in *Energy Policy* or as a data
   descriptor, not *Energy Economics*, and much of the incidence fact
   replicates existing work (Buyuklieva 2024; ONS).
2. A **deferred re-estimation**: the announcement is real and recent; with
   completed PPD registrations (the 2026-04/05 months roughly doubling) and a
   longer post-window, the triple-difference should be re-run. But on
   *today's* data it does not identify, and the paper should not claim
   otherwise.

My recommendation to the user: **do not submit a causal claim.** Either (a)
reframe as the descriptive incidence note + documented null and target
*Energy Policy*, foregrounding the property-level tenure-resolved measurement
apparatus (the genuine, citable contribution) and citing Buyuklieva et al.
(2024), ONS, and Fuerst et al. (2025); or (b) shelve the announcement study
for re-estimation once 2026 registrations complete. The measurement
infrastructure and the audit/red-team trail are the real assets; the causal
result is not there.
