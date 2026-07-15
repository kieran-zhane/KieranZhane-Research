# RESULTS — UK-4 "Priced Out by the Meter" (stage G2: results-real)

**Rev 2 — post-audit corrections applied** (independent audit
`audit/AUDIT.md`, 2026-07-15, verdict *CONFIRM G2 WITH CORRECTIONS*;
bit-identical reproduction of Rev 1; all discrepancies D-2…D-8 addressed
below). Original run and Rev 2 re-run: 2026-07-15. All numbers below were
computed by the pipeline on downloaded data (provenance:
`data/raw/MANIFEST.md`). Reproduce with:

```
.venv/bin/python code/01_download.py   # downloads + manifest
.venv/bin/python code/02_clean.py      # builds LA panels (incl. RUC11 rurality)
.venv/bin/python code/03_analysis.py   # writes data/processed/analysis_results.txt
.venv/bin/python code/04_figures.py    # writes figures/Figure_1..3
```

Full regression printout: `data/processed/analysis_results.txt` (verbatim
source of every coefficient quoted here).

## Framing note (audit §5)

The research question is **"does energy-efficiency-based allocation of
mortgage credit disadvantage deprived areas?"** — the computed answer is
**more nuanced than a green-redlining narrative**, and nothing in this file
should be read as an affirmative redlining finding: the deprivation gradient
in low-rated stock is modest (+3.75 pp across the LA IMD decile range), F/G
stock is concentrated in rural rather than deprived LAs, and mortgage
possession claims load on deprivation, not on low-EPC stock. The robust
distributional fact is a *credit-quantity* gradient: areas with more
D-or-below certificates carry substantially less outstanding mortgage credit,
conditional on deprivation (cross-sectional, associational).

## 0. Data actually obtained (row counts)

| dataset | rows / coverage |
|---|---|
| MHCLG live table D1 (**revised vintage of 19 May 2026** — LA-allocation revision; e.g. our E&W 2026Q1 lodgement total is 437,200 vs "416,000" in the 23-Apr-2026 first-release statistical bulletin) | 22,260 LA-quarter rows after harmonising to 318 current LADs (296 England + 22 Wales), 2008Q4–2026Q1 |
| MHCLG live table EB1 (existing dwellings only; robustness denominator) | same structure, used at 2021Q4 cross-section |
| HMLR Price Paid Data 2015–2026 (category A) | 9,614,295 transactions; district→LA match 100.0000%; 43,529 LA-month rows (2015-01–2026-05) |
| English IMD 2019 (File 7, LSOA) | 32,844 LSOAs → population-weighted scores for 296 current English LADs |
| MoJ possessions LA CSV | 528,532 raw rows → 29,492 LA-quarter rows, 2003Q1–2026Q1 |
| UK Finance postcode-sector mortgage stock | 11,087 sectors × 35 quarters (2013Q2–2021Q4), 322,474 non-missing obs; sector→LAD match 99.99%; 12,580 LAD-quarter rows. **Coverage caveat (audit D-5):** participating lenders only (~72–74% of UK residential balances per audit §2b tie-out vs FCA/BoE MLAR); suppressed residuals <1%. Series discontinued at Q4 2021. |
| ONSPD Feb 2026 | postcode→LAD lookup; RUC11 rural-share per LAD; WIMD 2019 ranks (1,909 Welsh LSOAs) |

Panels: `panel_la_quarter.parquet` 22,260 rows × 318 LAs;
`panel_la_month.parquet` 43,529 rows × 318 LAs.

**Denominator caveat (audit D-2, applies throughout).** All "stock
composition" quantities are computed over **cumulative lodged EPC
certificates** (2008Q4→t), **not dwellings**: a re-certified dwelling is
counted at each lodgement, new-build certificates are included in D1 (D-7),
and certification intensity varies systematically across areas (computed
diagnostics: corr(z(certs/pop), z(IMD)) = +0.29; corr with z(D-share) =
−0.22; 27 of 296 LAs exceed 1 certificate per 2.3 residents at 2021Q4 —
England-wide, cumulative certificates reach 27,391,760 by 2025Q4, of the
order of the national dwelling stock). Everything below is therefore worded
**"per lodged EPC certificate"**, and the credit-allocation result carries a
full denominator-robustness suite (§iii).

## (i) MEES diff-in-diff (treatment intensity = z(F/G share of certificates, 2017Q4))

Treatment distribution across 318 LAs: mean F/G share 0.0682, p25 0.0466,
p75 0.0797, max 0.3562.

Two-way fixed effects (LA + quarter), SEs clustered by LA.
**April 2018 phase** (window 2015Q1–2019Q4, post = 2018Q2+), N = 6,360:

| outcome | β (z(F/G)×post) | SE | p |
|---|---|---|---|
| log transactions | +0.0269 | 0.0041 | <0.0001 |
| log median price | −0.0028 | 0.0030 | 0.36 |
| log outstanding mortgage stock (UKF) | −0.0185 | 0.0028 | <0.0001 |

**Joint pre-trend tests (audit D-3) — BOTH main outcomes fail.** Wald tests
that the eight pre-2018Q1 event-study interactions are jointly zero
(cluster-robust; statsmodels F-form, F = W/8):

| outcome | F(8, ·) | p |
|---|---|---|
| log transactions | 8.4 | 2.6e-10 |
| log median price | 1.9 | 0.064 |
| log lending | 8.0 | 7.1e-10 |

(The audit's W-statistics 67.0 / 64.3 are the same tests in χ²-form = 8F.)

**Consequently the MEES-2018 DiD estimates are reported as DESCRIPTIVE, not
causal — for transactions as well as lending:**

- *Transactions* (+2.7% per SD): pre-path oscillates (−0.058 in 2016Q1,
  +0.045 in 2017Q4); the large 2017Q4 coefficient sits one quarter before
  commencement and is plausibly **anticipation** (the 2015 Regulations
  pre-announced the April-2018 deadline), which is observationally
  equivalent to a pre-trend in this design.
- *Lending* (−1.9% per SD): smooth **monotone declining pre-path** from
  +0.029 (2016Q1) through the 2018Q1 base to −0.031 (2021Q4) (Figure 2b) —
  the relative credit decline in high-F/G areas pre-dates the mandate; the
  honest statement is that credit was already draining from low-EPC areas
  before MEES and the drain continued through both phases.

**April 2020 phase** (2019Q1–2021Q4, post = 2020Q2+; N = 3,816) —
**COVID-confounded, not interpretable**: transactions +0.0125 (SE 0.0053);
price +0.0048 (SE 0.0027); lending −0.0084 (SE 0.0015).

## (ii) 21 January 2026 Warm Homes Plan announcement (EPC C by 1 Oct 2030, PRS)

Monthly LA panel; treatment = share of certificates rated D-or-below at
2025Q4, **z-standardised over the 318-LA cross-section** (audit D-8 fix;
Rev 1 standardised over LA-months, β 0.0236 vs 0.0238 — immaterial); LA +
month FE; cluster LA; base 2025-12; window 2025-01–2026-05; N = 5,401.

Pooled post DiD (post = 2026-02+), **with audit-D-10 robustness rows**:

| sample | log transactions β (SE, p) | log median price β (SE, p) |
|---|---|---|
| full window | **+0.0238 (0.0079, p=0.003)** | +0.0098 (0.0047, p=0.037) |
| drop SDLT months 2025-03/04 | +0.0238 (0.0084, p=0.005) | +0.0106 (0.0035, p=0.003) |
| drop provisional 2026-04/05 | +0.0195 (0.0070, p=0.005) | +0.0142 (0.0046, p=0.002) |
| drop both | +0.0199 (0.0069, p=0.004) | +0.0148 (0.0039, p=0.0001) |

High-D-share LAs saw ~2–2.4% more transactions per SD in the four months
after the announcement, robust to the SDLT-forestalling months and to the
provisional final months. Monthly event-study coefficients (Figure 3) are
individually insignificant post-announcement (2026-02 +0.0122 (SE 0.0093),
2026-03 +0.0077 (0.0124), 2026-04 +0.0172 (0.0154), 2026-05 +0.0214
(0.0212)).

**Power/validity limits (explicit):** PPD complete only to ~2026-03
(national counts 42,002 in 2026-03 → 14,746 in 2026-05: registration lag);
month FE absorb aggregate but not differential lag; 2025-03/04 SDLT
forestalling contaminates the pre-period (122,843 → 33,683 national counts);
with 4 post months the design detects only effects ≳2% on transactions.

## (iii) Distributional facts (England, certificates lodged to 2025Q4)

EPC band shares of lodged certificates by LA IMD decile (Figure 1; decile 10
= most deprived): share D-or-below rises from 0.5296 (decile 1) to 0.5672
(decile 10); gap +3.75 pp. Full table:
`data/processed/fig1_epc_by_imd_decile.csv`.

Cross-LA OLS (N=296, HC1):
- share_D_below ~ z(IMD): β = +0.0079 (SE 0.0045, p = 0.077)
- share_FG ~ z(IMD): β = −0.0036 (SE 0.0015, p = 0.014)

**Rurality test (audit D-4 — now tested, not asserted).** Using the RUC11
rural postcode share per LAD (computed from ONSPD; mean 0.243 across 318
LADs): share_FG ~ z(IMD) + z(rural share), N=296, R²=0.493:
**β_rural = +0.0215 (SE 0.0028, p = 3.9e-14)**; β_IMD **flips positive**
conditional on rurality: +0.0053 (SE 0.0011, p = 1.2e-06);
corr(share_FG, rural share) = 0.681. The F/G concentration is primarily a
**rural** phenomenon (the unconditional negative IMD gradient reflected
rural LAs being less deprived on average, corr(rural share, z(IMD)) =
−0.42); *within* a rurality level, more deprived LAs do carry more F/G
stock.

- Mortgage possession claims per 1,000 lodged certificates (2019) ~ z(F/G)
  + z(IMD): β_FG = −0.1032 (SE 0.0182), β_IMD = +0.1980 (SE 0.0219) —
  possessions load on deprivation, not low-EPC stock.

**Credit-allocation cross-section (2021Q4) with denominator-robustness suite
(audit D-2), N=296, HC1:**

| specification | β_D | SE | p |
|---|---|---|---|
| headline: log(lending **per lodged certificate**) ~ z(D)+z(IMD) | −0.1402 | 0.0238 | 4.0e-09 |
| free denominator: log(lending) ~ z(D)+z(IMD)+log(certificates) | −0.1237 | 0.0198 | 4.1e-10 |
| population denominator: log(lending/pop) ~ z(D)+z(IMD) | −0.1734 | 0.0213 | 3.6e-16 |
| headline + certification-rate control z(certs/pop) | −0.1678 | 0.0226 | 1.2e-13 |
| EB1 (existing-dwellings-only) denominator | −0.1712 | 0.0231 | 1.2e-13 |
| fully EB1 (denominator + z(D-share) both from EB1) | −0.1797 | 0.0218 | 1.6e-16 |

A 1-SD higher D-or-below share **is associated with** 12–18% less
outstanding mortgage credit per certificate/resident, conditional on
deprivation, in every denominator treatment (β_IMD in the headline spec:
−0.3044, SE 0.0188). Cross-sectional and associational — no causal wording.
Lending numerator covers participating UK Finance lenders (~73% of
balances), all tenures; denominator is certificates — a level-interpretation
mismatch partially resolved by the per-certificate wording.

Wales (22 LAs): Spearman ρ(mean WIMD-2019 rank, share D-or-below) = 0.089 —
no meaningful gradient; WIMD not comparable to English IMD (BLOCKERS §5).

## Figures (300 dpi, colour-blind-safe: viridis ordinal bands, Okabe–Ito series)

- **Figure_1_epc_composition_by_imd_decile.png** — *EPC band composition of
  lodged domestic certificates by LA IMD decile (England, cumulative
  lodgements 2008Q4–2025Q4, revised D1 vintage of 19 May 2026). Share rated
  D-or-below printed above each bar. Certificates, not dwellings;
  re-certified dwellings counted per lodgement.*
- **Figure_2_mees_event_study.png** — *MEES event studies, top-quartile
  F/G-share LAs vs rest, base 2018Q1, 95% CI, cluster-LA. (a) log
  transactions 2016Q1–2019Q4; (b) log outstanding mortgage stock
  2016Q1–2021Q4 (COVID shaded). Joint pre-trend tests reject flat pre-paths
  for BOTH panels (F=8.4 and F=8.0, p<1e-9): estimates are descriptive.*
- **Figure_3_2026_announcement_event_study.png** — *Event study around the
  21 Jan 2026 Warm Homes Plan announcement: coefficients on z(share
  D-or-below, 2025Q4) × month, base 2025-12, 95% CI, cluster-LA. (a) log
  transactions; (b) log median price. Final two months shaded provisional.
  Post window 4 months — monthly effects below ~2–4% undetectable.*

## Honest bottom line (Rev 2)

1. The **credit-quantity gradient is the robust fact**: −12% to −18% less
   outstanding mortgage credit per certificate/resident per SD of
   D-or-below share, conditional on IMD, across six denominator treatments.
   Cross-sectional, associational.
2. **Both MEES event studies fail joint pre-trend tests** (transactions
   F=8.4, lending F=8.0; p<1e-9): the +2.7% transactions and −1.9% lending
   DiDs are descriptive; the 2017Q4 transactions uptick is plausibly
   anticipation, which this design cannot separate from a pre-trend.
3. The **2026 announcement transactions effect (+2.0–2.4% per SD) is
   robust** to SDLT and provisional-month exclusions, with disclosed
   short-window power limits.
4. The distributional pattern **does not support an affirmative
   green-redlining narrative**: the deprivation gradient in D-or-below
   certificates is modest (+3.75 pp deciles 1→10); F/G stock is
   predominantly **rural** (tested, RUC11), and within rurality mildly
   deprivation-tilted; possessions load on deprivation, not EPC.

## Attribution

Contains HM Land Registry data © Crown copyright and database right 2026,
licensed under the Open Government Licence v3.0. ONS Postcode Directory:
Office for National Statistics licensed under OGL v3.0; contains OS data ©
Crown copyright and database right 2026; contains Royal Mail data © Royal
Mail copyright and database right 2026. MHCLG EPC live tables (revised
vintage 19 May 2026), English IoD 2019, MoJ possession statistics: © Crown
copyright, OGL v3.0. UK Finance / Council of Mortgage Lenders
postcode-sector lending data: reuse terms pending written confirmation
(BLOCKERS.md §1); derived aggregates only.
