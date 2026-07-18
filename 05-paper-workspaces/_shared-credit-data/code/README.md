# Shared conformal-credit machinery (`_shared-credit-data/code`)

Distribution-free (conformal) prediction for probability-of-default (PD), built
for **UK-M1** and reused by **UK-M2 / UK-M3**. The library produces *set-valued*
PD predictions with a **coverage guarantee** and quantifies where and by how much
that guarantee breaks under regime shift — the headline object of UK-M1
(coverage, not AUC, is the metric; see `../../UKM1-conformal-credit/SPEC.md`).

> **Status / scope.** Everything here runs **now** on public UCI data and a
> synthetic regime panel, and is validated (below). These are *machinery-building
> and validation* substrates only. The paper's empirical headline (coverage
> across the GFC / COVID / 2022–24 rate-shock regimes) is **GSE-gated**
> (Freddie/Fannie loan performance, user-registration-blocked — see
> `../docs/DATA-ACCESS.md`, `../docs/NOVELTY-GATE.md`, and
> `../../UKM1-conformal-credit/BUILD-STATUS.md`). Never present a UCI or
> synthetic number as the empirical result.

## Install / run

```bash
# shared venv (create once; all three papers use it)
python3 -m venv ../.venv
../.venv/bin/python -m pip install pandas numpy scipy scikit-learn matplotlib \
    statsmodels xlrd openpyxl xgboost lightgbm shap

# reproduce the validation report + figure
../.venv/bin/python validate.py         # writes validation_out.txt, validation_figure.png
```

On this build (macOS/arm64, Python 3.13) **all** optional learners import and fit
(`xgboost` 3.3.0, `lightgbm` 4.6.0, `shap` 0.52.0). If a future environment cannot
build them, the core stack is sufficient: use `kind="gbm"`
(`HistGradientBoostingClassifier`) as a drop-in for xgboost/lightgbm, and a
permutation/coefficient attribution in place of SHAP. The conformal guarantee is
model-agnostic and does not depend on any optional package.

## Modules

| module | contents |
|---|---|
| `data.py` | Loaders `load_taiwan`, `load_german`; `generate_regime_panel(...)` synthetic panel with **known** covariate + macro-shock shift and stored ground-truth PD; `frame_to_xy` adapter. |
| `models.py` | Base PD learners (`make_pd_model` / `fit_pd_model`, `kind ∈ {gbm, logistic, xgboost, lightgbm}`), `predict_proba_matrix`, and `DomainClassifier` (covariate-shift likelihood-ratio weights). |
| `splits.py` | `random_split` (exchangeable — sanity only) and `regime_ordered_split` (time-ordered, **no cross-boundary leakage**). |
| `conformal.py` | `SplitConformal` (LAC / APS), `MondrianConformal`, `WeightedConformal`, `AdaptiveConformalInference` (ACI); `conformal_quantile`. |
| `metrics.py` | `marginal_coverage`, `group_coverage`, `average_set_size`, `ece`, `auc`, `coverage_report`. |
| `validate.py` | The load-bearing validation harness (sections A/B1/B2/C). |

## Core API

All conformal predictors consume a class-probability matrix `P` of shape
`(n, K)` from **any** base model (`predict_proba_matrix(model, X)`; for binary PD
column 1 = P(default)) and return a **boolean membership matrix** `S` of shape
`(n, K)`, where `S[i, k]` is True iff class `k` is in point `i`'s prediction set.
Labels `y` are integer class indices in `0..K-1` (0 = non-default, 1 = default).

```python
import data, models, splits, conformal, metrics

X, y, _ = data.load_taiwan()
sp = splits.random_split(len(y), seed=0)                 # exchangeable: sanity only
m  = models.fit_pd_model(X[sp.train], y[sp.train], kind="gbm", seed=0)
Pc = models.predict_proba_matrix(m, X[sp.cal])
Pt = models.predict_proba_matrix(m, X[sp.test])

cp = conformal.SplitConformal(score="lac", alpha=0.1, seed=0).calibrate(Pc, y[sp.cal])
S  = cp.predict_set(Pt)
print(metrics.marginal_coverage(S, y[sp.test]),         # ~ 0.90
      metrics.average_set_size(S))
```

Common shape: every predictor exposes `fit` (no-op; the base model is fit
outside), `calibrate(...)`, and `predict_set(...)`; `SplitConformal` also has
`coverage_and_size(P_test, y_test)`.

- **Nonconformity scores.** `score="lac"` — Least-Ambiguous set Classifier,
  `s(x,y)=1-p̂(y|x)` (Sadinle et al. 2019): efficient, exact marginal coverage.
  `score="aps"` — Adaptive Prediction Sets (Romano et al. 2020): larger but more
  adaptive sets, better conditional coverage. The randomised APS per-rank score
  is provably non-decreasing in rank, so its sets are nested prefixes with no
  post-hoc monotonisation.
- **`MondrianConformal`** — group-conditional: `calibrate(P, y, groups)` /
  `predict_set(P, groups)`; a separate quantile per group → per-group coverage
  (the equal-reliability object, RQ3). Groups absent at calibration fall back to
  the pooled quantile.
- **`WeightedConformal`** — covariate-shift weighted CP (Tibshirani et al. 2019):
  `calibrate(P, y, X)` / `predict_set(P, X)`. A domain classifier estimates
  likelihood-ratio weights `w(x)=dP_target/dP_source`; each test point gets its
  own weighted calibration quantile. Corrects covariate shift (P(y|x) assumed
  stable).
- **`AdaptiveConformalInference`** — ACI (Gibbs & Candès 2021): `calibrate(P, y)`
  then `run(P_test, y_test)` streaming the test set **in time order**. Updates
  `α_{t+1}=α_t+γ(α−err_t)`; returns realised coverage, avg set size, membership,
  and the `α_t` trajectory. Repairs *any* drift online, at a set-size cost.

## Data-adapter contract — how a real GSE frame plugs in

Every consumer speaks a DataFrame with three kinds of column. Emit exactly this
and the whole library runs unchanged; nothing else about the GSE loader matters.

| column(s) | meaning | canonical name |
|---|---|---|
| feature columns | numeric borrower/loan covariates | *(any names)* |
| binary target | 1 = default, 0 = non-default | `default` (`data.DEFAULT_COL`) |
| regime / date | ordered macro regime **or** a sortable time index | `regime` / `date` |
| *(optional)* group | borrower-group column(s) for Mondrian / fairness | *(any names)* |

```python
# GSE adapter sketch (drop-in): build such a frame, then:
X, y, feats = data.frame_to_xy(gse_df)                      # -> arrays
sp = splits.regime_ordered_split(                           # time-ordered, no leakage
        gse_df, date_col="date", boundary=<origination-year at a crisis onset>)
#   ...or source_regimes=[...], target_regimes=[...]
m  = models.fit_pd_model(X[sp.train], y[sp.train], kind="gbm")
Pc = models.predict_proba_matrix(m, X[sp.cal]); Pt = models.predict_proba_matrix(m, X[sp.test])
cp = conformal.SplitConformal("lac", alpha=0.1).calibrate(Pc, y[sp.cal])
metrics.group_coverage(cp.predict_set(Pt), y[sp.test],
                       groups=gse_df.iloc[sp.test]["regime"])   # regime-conditional coverage
```

The discrete-time survival / annual-default framing of the SPEC maps directly:
one row per loan-year, `default` = the year's default indicator, `regime`/`date`
= the observation year, features = the loan-year covariates. Weighted-CP and ACI
consume the same objects; ACI additionally requires the test rows to be streamed
in date order (the harness sorts by `date`).

**Discipline the splits enforce:** `regime_ordered_split` never places a target
row in train/calibration — no shuffling across a regime boundary (the whole point
of the paper). `random_split` is exchangeable and is used **only** for the UCI
sanity check, never where a temporal claim is implied.

## Validation (`validate.py` → `validation_out.txt`, `validation_figure.png`)

- **(A) Exchangeable sanity.** UCI Taiwan random split, LAC & APS, α∈{0.1,0.2}:
  coverage lands on nominal (Taiwan LAC 0.8976 / 0.7972; APS 0.8971 / 0.8020,
  8 seeds). German likewise. If this failed, the implementation would be wrong.
- **(B1) Regime-shift loss + repair (mandated).** Synthetic macro-shock panel,
  pre-crisis calibration → post-crisis test: split-CP coverage **0.811** (loses
  ~0.09), ACI restores to **0.900** at a set-size cost (1.25→1.53), weighted-CP
  partially repairs (+0.02, it corrects only the covariate component). A control
  (split-CP *within* the source era) holds nominal (0.902), isolating the shift
  as the cause.
- **(B2) Weighted-CP ideal setting.** Pure covariate shift with the shifting
  feature hidden from the PD model: split-CP under-covers (0.886) and weighted-CP
  restores coverage (0.896) — validating the weighting itself.
- **(C) Mondrian equal-reliability.** Heteroscedastic borrower groups: pooled
  split-CP per-group gap 0.078 → Mondrian 0.009.

Numbers above are the actual harness output (8 seeds each); rerun `validate.py`
to regenerate. Exit code 0 iff the mandated checks (A)+(B1) pass.

## References (methods implemented)

- Sadinle, Lei & Wasserman (2019), *Least-ambiguous set-valued classifiers* (LAC).
- Romano, Sesia & Candès (2020), *Classification with valid and adaptive coverage* (APS).
- Tibshirani, Foygel Barber, Candès & Ramdas (2019), *Conformal prediction under covariate shift* (weighted CP).
- Gibbs & Candès (2021), *Adaptive conformal inference under distribution shift* (ACI).
- Vovk et al. — Mondrian / group-conditional conformal prediction.
