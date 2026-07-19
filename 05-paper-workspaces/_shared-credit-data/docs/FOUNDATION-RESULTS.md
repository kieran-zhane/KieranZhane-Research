# Foundation result — Freddie SFLLD full-population default by regime (2026-07-19)

First real empirical result of the methods trio. Full population, not a sample:
**48,597,636 loans across 107 origination quarters (1999Q1–2025Q3), 1,470,263 defaults.**
Aggregate rates only (licence-safe; no loan-level rows are committed — the raw data and
derived samples stay gitignored).

## Default definition
`default = 1` iff a loan EVER reaches D180 (Current Loan Delinquency Status >= 6, i.e.
180+ days past due) OR terminates with a credit-event Zero Balance Code in {02, 03, 09}
(third-party sale, short sale / charge-off, REO disposition). Source: Freddie SFLLD
General User Guide + FAQ (Jan 2026). Verified on real data: 2019Q1 reproduces at 3.33%.

## Default rate by regime (origination vintage)
| Regime | Vintages | Loans | Defaults | Ever-default rate |
|---|---|---:|---:|---:|
| pre_gfc | 1999–2004 | 13,035,393 | 339,511 | 2.60% |
| **gfc** | **2005–2008** | **5,276,337** | **556,635** | **10.55%** |
| post_gfc_calm | 2009–2019 | 18,071,911 | 462,515 | 2.56% |
| covid_forbearance | 2020–2021 | 8,010,112 | 78,791 | 0.98% † |
| rate_shock | 2022–2024 | 3,560,908 | 32,798 | 0.92% * |
| post_rate_shock | 2025 | 642,975 | 13 | 0.00% * |

`*` **Right-censored**: 2022+ vintages have had little time to default, so raw
ever-default understates their eventual rate. The modelling therefore uses a
**fixed-horizon** default label (default within K months of origination), derived from
`default_period`, so every vintage is compared over the same window. The pre_gfc / gfc /
post_gfc_calm comparison is already long-observed (>= 6 years) and robust.

`†` **COVID reads artificially low beyond censoring — a live confound.** CARES-Act
forbearance (2020–2021) let borrowers pause payments without tripping the D180
delinquency threshold, masking distress; COVID vintages are also prime-refi heavy and
only ~4–5 years observed. So the 0.98% reflects **policy suppression + composition +
censoring, not low underlying risk.** COVID is a regime shift in the OPPOSITE direction
from the GFC (defaults suppressed, not amplified), which the coverage analysis exploits
but must caveat.

## The finding
GFC-vintage loans defaulted at **~4x** the surrounding calm eras (10.55% vs ~2.6%). This
is the macroeconomic regime shift UK-M1 exploits: a PD model and its conformal
calibration built on calm-era data face a test distribution whose default rate is 4x
higher, which is exactly where distribution-free coverage guarantees are expected to
break (and where regime-weighted / adaptive conformal should repair them).

## Provenance
`build_freddie_foundation.py` (full-population summary + seeded stratified sample,
<=50k loans/quarter, SEED=0) -> `data/processed/freddie_vintage_summary.csv` and
`freddie_regime_summary.csv` (both gitignored). Per-quarter default rates and the single
cosmetic summary-label fix (2005Q2) are in the run log; per-loan regime assignment is
computed from each loan's own vintage and is correct.
