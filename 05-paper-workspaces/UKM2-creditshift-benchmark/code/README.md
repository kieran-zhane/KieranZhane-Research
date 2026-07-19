# CreditShift (UK-M2) — code

A **released, versioned benchmark of credit-model robustness across regime change**
(GFC / COVID+forbearance / 2022–24 rate shock) on the Freddie Mac Single-Family
Loan-Level Dataset (SFLLD), shipped the only way the GSE licence allows: **as
deterministic build scripts and a versioned split rule, never as loan rows.**

> **Reconciliation note (read first).** An earlier scaffold in this directory
> (`build_splits.py` in its pre-data form, plus a `splits_manifest_synthetic.json`)
> encoded a DIFFERENT benchmark — three regimes GFC/COVID/RATE_SHOCK with a
> within-regime loan-id sha256 fold — that never matched the pipeline which
> produced the paper. That scaffold is **retired**. The canonical benchmark is the
> temporal out-of-time design in `run_creditshift_gse.py`, and `build_splits.py`
> now serialises exactly that rule to `data/processed/SPLIT_RULE.json`. There is
> one benchmark, one rule version (`creditshift-v1.0.0`), one rule hash.

---

## The canonical benchmark

| script | what it does |
|---|---|
| `build_splits.py` | Serialises the **one canonical split rule** to `data/processed/SPLIT_RULE.json`: the versioned, hashable recipe (regime bins by origination vintage, 36-month label, SEED=0 shuffle + positional train/calibrate/control partition, per-regime out-of-time draws, the ≤50k/quarter stratified sampling rule, and the data-release observation window that is part of the version identity). |
| `run_creditshift_gse.py` | **Runs the benchmark**: rebuilds the label + temporal out-of-time splits, fits the baseline zoo (logistic · HistGBM · MLP · XGBoost · LightGBM), runs the standardized decay suite (AUC, ECE, Brier, marginal AND class-conditional conformal coverage), the GFC adaptation comparison, and the reference ranking; stamps `rule_version` + `rule_hash` + data release into the output; writes `results/creditshift_gse.json`. |
| `04_figures.py` | Regenerates the three figures from `results/creditshift_gse.json`. |
| `baselines.py` | Legacy harness from the synthetic-scaffold phase; retained only for the shared-library sanity checks it exercises. It is NOT the benchmark and does not produce any paper number. |

The split rule is a **clean temporal out-of-time design**: train, calibrate and the
decay-reference control fold are drawn ONLY from the pre_gfc calm block; each later
regime is a pure test set; no test-regime loan ever enters training. Regimes are
assigned from the **origination vintage** via the shared
`gse_freddie.DEFAULT_REGIME_BINS` (pre_gfc 1999–2004, gfc 2005–2008,
post_gfc_calm 2009–2019, covid_forbearance 2020–2021, rate_shock 2022–2024,
post_rate_shock 2025+ excluded).

---

## Reproduce the paper (with a licensed SFLLD download)

Two stages, both part of the versioned recipe:

```bash
VENV=../../_shared-credit-data/.venv/bin/python

# 0. (once) write / inspect the canonical rule
$VENV build_splits.py            # -> data/processed/SPLIT_RULE.json

# 1. Build the stratified loan-level frame from a licensed download:
#    derive the 36m label, assign the origination-vintage regime, and apply the
#    <=50k-loans-per-origination-quarter cap at SEED=0 that defines the sample the
#    paper reports on (via ../../_shared-credit-data/code/gse_freddie.py).
#    -> a directory of loan-level parquet shards (the "frame").

# 2. Run the benchmark against that frame:
$VENV run_creditshift_gse.py --frame /path/to/licensed_frame
#    -> results/creditshift_gse.json   (SEED=0, deterministic for a fixed frame)

# 3. Figures:
$VENV 04_figures.py
```

A user who **skips stage 1** and runs stage 2 on the full population reproduces the
**split logic** byte-identically but NOT the sample-based point estimates (the
per-quarter cap re-weights within-regime time composition; see the paper §5.2).

---

## Versioning — three axes

Comparability holds only within a fixed setting of all three:

1. **Split rule** — the regime bins, horizon/label, SEED=0 shuffle + partition
   sizes, and the ≤50k/quarter sampling cap; serialised with a `rule_hash` in
   `SPLIT_RULE.json` and stamped into `results/creditshift_gse.json`.
2. **Data release (observation window)** — the latest reporting month (202509
   here) fixes the 36-month cutoff (202209) and hence the later-regime
   composition; a later release matures the peak-rate 2023–24 vintages absent from
   `rate_shock` at this release. Pinned alongside the seed and bins.
3. **Baseline zoo** and hyperparameters.

---

## Licence — ship the rule, never the rows

- Freddie/Fannie Terms prohibit redistributing the data or any materialised
  split/loan-id list. This repo commits only: the scripts, `SPLIT_RULE.json`, the
  aggregate `results/creditshift_gse.json`, prose and figures. **No loan-level row
  is ever committed** (`.gitignore` blocks `data/raw/` and `data/processed/_local/`).
- Every downstream user registers with the GSEs independently (free, user-side).
  CreditShift lowers the cost of *re-engineering comparable splits*, not the cost
  of *access*.

## Shared library (`../../_shared-credit-data/code`)

`gse_freddie` (licensed-frame loader + `DEFAULT_REGIME_BINS` + 36m label) ·
`conformal.SplitConformal` (split-conformal coverage) · `metrics`
(`auc`, `ece`, `marginal_coverage`, `group_coverage`, `average_set_size`).
