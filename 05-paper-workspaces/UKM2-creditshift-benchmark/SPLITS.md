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
| `rate_shock` | 2022–2024 (observable only 2022Q1–Q3 at the 202509 release) | out-of-time (early rate-shock vintages) |
| `post_rate_shock` | 2025+ | excluded (not observable for 36m) |

The versioned split rule is serialised by `code/build_splits.py` to
`data/processed/SPLIT_RULE.json` (`rule_version = creditshift-v1.0.0`, with a
`rule_hash`), and the same version + hash + data release are stamped into
`results/creditshift_gse.json`. The **data release** (latest reporting month, 202509
here) is part of the version identity, because it fixes the 36m cutoff and hence the
later-regime composition.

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
`min(60,000, n_regime)` rows with `random_state = 0 + canonical_index(regime) + 1`,
where `canonical_index` is the regime's fixed position in the ordered list
`[gfc, post_gfc_calm, covid_forbearance, rate_shock]` (keyed to the regime name, not
to its position among the regimes that happen to be observable, so a future release
that changes observability cannot silently shift a draw). No regime row is ever in
train/calib — the split is a clean temporal out-of-time design (train on the calm
past, test on each later regime).

## 5. Reproduction
The reference numbers are computed on a stratified loan-level sample (≤50k loans per
origination quarter at `SEED=0`), which is part of the versioned recipe. Reproduction
is two stages:
```
# 1. build the stratified frame from a licensed download (label + regime + <=50k/quarter cap)
#    via _shared-credit-data/code/gse_freddie.py with DEFAULT_REGIME_BINS
# 2. run the benchmark against that frame:
_shared-credit-data/.venv/bin/python code/run_creditshift_gse.py --frame /path/to/licensed_frame
```
writes `results/creditshift_gse.json`. Same `SEED=0`, same sizes, same cutoff, same
data release → identical numbers on a fixed frame. The `--frame` flag (default: the
sample directory) is the documented hook for a licensed frame; there is no hard-coded
data path in the reproduction command. A user who runs on the full population instead
of the ≤50k/quarter sample reproduces the split logic but not the sample-based point
estimates.

## 6. Provenance / limitations
- Regime boundaries are macro windows chosen to mirror the three named crises;
  they are an analyst choice, not a Freddie product.
- `covid_forbearance` default reads artificially LOW because CARES-Act
  forbearance suppressed D180 delinquency — a measurement confound, not low risk.
  Any COVID result is caveated accordingly.
- SFLLD carries **no protected attributes** (race/sex); any subgroup analysis
  uses observable features (credit-score / LTV bands, region) only.
