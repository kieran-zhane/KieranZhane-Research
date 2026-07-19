# CreditShift (UK-M2) — reproducible split rule

The benchmark artifact is a set of **fixed, documented, versioned regime splits**
over the Freddie Mac Single-Family Loan-Level Dataset (SFLLD). We do NOT
redistribute loan rows (GSE licence); we ship the recipe that reproduces the
splits byte-identically from a licensed download. Everything below is
deterministic at `SEED=0`.

## 1. Regime taxonomy (keyed on origination vintage)
Each loan is assigned a regime from its **origination year** (an analyst choice —
Freddie does not publish regimes), via `gse_freddie.DEFAULT_REGIME_BINS`:

| regime | origination years | role |
|---|---|---|
| `pre_gfc` | 1999–2004 | **calm train block** (train + calibrate + control) |
| `gfc` | 2005–2008 | out-of-time crisis |
| `post_gfc_calm` | 2009–2019 | out-of-time (post-crisis calm) |
| `covid_forbearance` | 2020–2021 | out-of-time (forbearance-confounded) |
| `rate_shock` | 2022–2024 | out-of-time (rate shock) |
| `post_rate_shock` | 2025+ | excluded (not observable for 36m) |

## 2. Fixed-horizon label
Binary default within a fixed horizon `H = 36` months of origination:
`y = 1` iff the loan has a D180/credit-event (`default == 1`) with
`0 <= (default_period − date in months) <= 36`, else `0`.

Only vintages **fully observed for H** are kept: with the latest reporting month
`LATEST = 202509`, the cutoff vintage is `202509 − 36m = 202209`. Loans
originated after 202209 are dropped (partial observation). This is why
`post_rate_shock` is excluded and `rate_shock` is truncated to its 2022Q1–2022Q3
vintages. Rule matches UK-M1 (`add_months(LATEST, −H)`).

## 3. Train / calibrate / control partition (the calm block)
`pre_gfc` is shuffled **once** with `DataFrame.sample(frac=1.0, random_state=0)`
and sliced by position:

| fold | rows | use |
|---|---|---|
| train | first 300,000 | fit every baseline |
| calib | next 60,000 | conformal calibration (split-CP + per-class thresholds) |
| control | next 50,000 | in-distribution reference (decay is measured against this) |

## 4. Out-of-time test sets
For each later regime present before the cutoff, draw
`min(60,000, n_regime)` rows with `random_state = 0 + i + 1` (i = regime index in
the ordered list). No regime row is ever in train/calib — the split is a clean
temporal out-of-time design (train on the calm past, test on each later regime).

## 5. Reproduction
```
_shared-credit-data/.venv/bin/python code/run_creditshift_gse.py
```
reads the loan-level parquet sample, rebuilds the label + splits above, fits the
zoo, and writes `results/creditshift_gse.json`. Same `SEED=0`, same sizes, same
cutoff → identical numbers. To run on a full licensed SFLLD download, point the
loader at the licensed frame produced by `_shared-credit-data/code/gse_freddie.py`
with the same `DEFAULT_REGIME_BINS`; the split logic is unchanged.

## 6. Provenance / limitations
- Regime boundaries are macro windows chosen to mirror the three named crises;
  they are an analyst choice, not a Freddie product.
- `covid_forbearance` default reads artificially LOW because CARES-Act
  forbearance suppressed D180 delinquency — a measurement confound, not low risk.
  Any COVID result is caveated accordingly.
- SFLLD carries **no protected attributes** (race/sex); any subgroup analysis
  uses observable features (credit-score / LTV bands, region) only.
