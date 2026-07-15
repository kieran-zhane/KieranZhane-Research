# RESULTS — UK-4 "Priced Out by the Meter" (stage G2: results-real)

Run date: 2026-07-15. All numbers below were computed by the pipeline on
downloaded data (provenance: `data/raw/MANIFEST.md`). Reproduce with:

```
.venv/bin/python code/01_download.py   # downloads + manifest
.venv/bin/python code/02_clean.py      # builds LA panels
.venv/bin/python code/03_analysis.py   # writes data/processed/analysis_results.txt
.venv/bin/python code/04_figures.py    # writes figures/Figure_1..3
```

Full regression printout: `data/processed/analysis_results.txt` (verbatim
source of every coefficient quoted here).

## 0. Data actually obtained (row counts)

| dataset | rows / coverage |
|---|---|
| MHCLG live table D1, domestic EPC lodgements by band × LA × quarter | 22,260 LA-quarter rows after harmonising to 318 current LADs (296 England + 22 Wales), 2008Q4–2026Q1 |
| HMLR Price Paid Data 2015–2026 (category A) | 9,614,295 transactions; district→LA match 100.0000%; aggregated to 43,529 LA-month rows (2015-01–2026-05) |
| English IMD 2019 (File 7, LSOA) | 32,844 LSOAs → population-weighted scores for 296 current English LADs |
| MoJ possessions LA CSV | 528,532 raw rows → 29,492 LA-quarter rows, 2003Q1–2026Q1 |
| UK Finance postcode-sector mortgage stock | 11,087 sectors × 35 quarters (2013Q2–2021Q4), 322,474 non-missing sector-quarter obs; sector→LAD match 99.99% (ONSPD); 12,580 LAD-quarter rows |
| ONSPD Feb 2026 | full UK postcode directory (sector→LAD modal lookup) |
| WIMD 2019 (via ONSPD documents) | 1,909 Welsh LSOA ranks |

Panels: `panel_la_quarter.parquet` 22,260 rows × 318 LAs;
`panel_la_month.parquet` 43,529 rows × 318 LAs.

**Stock-measure caveat (applies throughout).** "Certified stock" = cumulative
EPC lodgements 2008Q4→t. Dwellings re-certified after retrofit are counted
under each rating lodged (no property-level dedup without the gated bulk
register — see BLOCKERS.md §2). Never-transacted/never-let dwellings are absent.

## (i) MEES diff-in-diff (treatment intensity = z(F/G share of certified stock, 2017Q4))

Treatment distribution across 318 LAs: mean F/G share 0.0682, p25 0.0466,
p75 0.0797, max 0.3562.

Two-way fixed effects (LA + quarter), SEs clustered by LA.
**April 2018 phase** (window 2015Q1–2019Q4, post = 2018Q2+), N = 6,360:

| outcome | β (z(F/G)×post) | SE | p |
|---|---|---|---|
| log transactions | **+0.0269** | 0.0041 | <0.0001 |
| log median price | −0.0028 | 0.0030 | 0.36 |
| log outstanding mortgage stock (UKF) | **−0.0185** | 0.0028 | <0.0001 |

**April 2020 phase** (2019Q1–2021Q4, post = 2020Q2+; N = 3,816) —
**COVID-confounded, not interpretable as a clean MEES effect**: transactions
+0.0125 (SE 0.0053, p=0.018); price +0.0048 (SE 0.0027, p=0.077); lending
−0.0084 (SE 0.0015, p<0.0001).

**Event study (Figure 2; top-quartile-F/G LAs vs rest, base 2018Q1).**
- log transactions (2016Q1–2019Q4, N=5,088): pre-period coefficients
  significant at 5% in 2016Q1 and 2017Q4; post significant in 2018Q4, 2019Q4.
  Post-period point estimates are positive but the pre-path is not flat —
  supportive of, not conclusive for, a sell-off response.
- **log lending: ALL 15 quarterly interactions significant** — a smooth,
  monotonically declining relative path from +0.029 (2016Q1) through zero at
  the 2018Q1 base to −0.031 (2021Q4). **This is a clear pre-trend: the
  relative decline of mortgage stock in high-F/G areas pre-dates MEES.** The
  DiD β above therefore over-states any causal MEES lending effect; the
  honest statement is that credit was already draining from low-EPC areas
  before the mandate and the drain continued/steepened through both phases.

## (ii) 21 January 2026 Warm Homes Plan announcement (EPC C by 1 Oct 2030, PRS)

Monthly LA panel, treatment = z(share of certified stock rated D or below,
2025Q4); LA + month FE; cluster LA; base month 2025-12; window
2025-01–2026-05; N = 5,401 (318 LAs).

Pooled post DiD (post = 2026-02 onward):
- **log transactions: β = +0.0236 (SE 0.0079, p = 0.0028)** — high-D-share
  LAs saw ~2.4% more transactions per SD of D-or-below share in the four
  months after the announcement.
- log median price: β = +0.0098 (SE 0.0047, p = 0.036).

Monthly event-study coefficients (Figure 3): individually insignificant
post-announcement (e.g. log transactions 2026-02 +0.0121 (SE 0.0093),
2026-03 +0.0076 (0.0123), 2026-04 +0.0171 (0.0152), 2026-05 +0.0212
(0.0210)) — the post window is 4 months, of which the last two are
provisional.

**Power/validity limits (explicit):**
1. PPD (downloaded 2026-07-15, HMLR file of 26 Jun 2026) is complete only to
   ~2026-03; national counts fall from 42,002 (2026-03) to 14,746 (2026-05)
   — registration lag, not a market collapse. Month FE absorb the aggregate
   shortfall but not any differential lag across LA types.
2. Pre-period is contaminated by the April-2025 SDLT threshold change
   (national counts: 122,843 in 2025-03 vs 33,683 in 2025-04 — forestalling),
   visible as large 2025-03/04 event-study coefficients.
3. With ~4 post months the design detects only effects ≳2% (transactions);
   monthly coefficients have SEs of 0.9–2.1 log points.

## (iii) Distributional facts (England, 2025Q4 certified stock)

EPC band shares by LA IMD decile (Figure 1; decile 10 = most deprived):
share rated D-or-below rises from 0.5296 (decile 1) to 0.5672 (decile 10);
gap +3.75 pp. Full 10×7 table: `data/processed/fig1_epc_by_imd_decile.csv`.

Cross-LA OLS (N=296, HC1 SEs):
- share_D_below ~ z(IMD score): β = +0.0079 (SE 0.0045, p = 0.077)
- share_FG ~ z(IMD score): **β = −0.0036 (SE 0.0015, p = 0.014)** — F/G
  stock concentrates in *less*-deprived (rural/older-detached) LAs. The
  "worst-first" F/G margin of MEES therefore did NOT primarily bind in
  deprived areas; the 2030 EPC-C margin (D-or-below) does tilt toward them,
  but the certified-stock gradient is modest (≈+0.8 pp per SD of IMD).
- Mortgage possession claims per 1,000 certified dwellings (2019) ~ z(F/G) +
  z(IMD): β_FG = −0.1032 (SE 0.0182), β_IMD = +0.1980 (SE 0.0219) —
  possessions load on deprivation, not on low-EPC stock.
- **log(mortgage stock per certified dwelling, 2021Q4) ~ z(share D-or-below)
  + z(IMD): β_D = −0.1402 (SE 0.0238, p < 0.0001), β_IMD = −0.3044
  (SE 0.0188, p < 0.0001)** — conditional on deprivation, a 1-SD higher
  D-or-below share is associated with ~14% less outstanding mortgage credit
  per certified dwelling. This cross-section is the paper's core
  "priced-out-by-the-meter" allocation fact (associational, not causal).

Wales (22 LAs): Spearman ρ(mean WIMD-2019 rank, share D-or-below) = 0.089 —
no meaningful rank gradient; WIMD not comparable to English IMD (BLOCKERS §5).

## Figures (300 dpi, colour-blind-safe: viridis for ordinal bands, Okabe–Ito for series)

- **Figure_1_epc_composition_by_imd_decile.png** — *EPC band composition of
  the certified dwelling stock by local-authority IMD decile (England,
  cumulative lodgements 2008Q4–2025Q4). Share rated D or below printed above
  each bar. Certified stock only; re-certified dwellings counted per
  lodgement.*
- **Figure_2_mees_event_study.png** — *MEES event studies, top-quartile
  F/G-share LAs vs rest, base 2018Q1, 95% CI, cluster-LA. (a) log
  transactions 2016Q1–2019Q4; (b) log outstanding mortgage stock
  2016Q1–2021Q4 (COVID period shaded). Panel (b) shows a monotone declining
  pre-path: the lending divergence pre-dates the April-2018 mandate.*
- **Figure_3_2026_announcement_event_study.png** — *Event study around the
  21 Jan 2026 Warm Homes Plan announcement: coefficients on z(share
  D-or-below, 2025Q4) × month, base 2025-12, 95% CI, cluster-LA. (a) log
  transactions; (b) log median price. Final two months shaded provisional
  (registration lag). Post window is 4 months — under-powered for monthly
  effects below ~2–4%.*

## Honest bottom line

1. The **credit-allocation gradient is real and large** (−14% mortgage stock
   per certified dwelling per SD of D-or-below share, conditional on IMD),
   but it is a cross-sectional fact.
2. The **MEES lending DiD fails its pre-trend test**; the transactions
   response (+2.7% per SD, prices flat) is consistent with landlord sell-off
   but the event study is not clean.
3. The **2026 announcement effect on transactions is positive and
   significant in the pooled DiD (+2.4% per SD)** with an honest
   short-window caveat; monthly dynamics are individually insignificant.
4. The IMD × EPC gradient is **more subtle than the green-redlining prior**:
   F/G stock skews to affluent rural LAs; D-or-below skews (mildly) to
   deprived LAs.
