"""
data.py — data adapters for the shared conformal-credit machinery.

Two roles:

1. Loaders for the two NO-REGISTRATION public credit datasets that ship in
   ``../data/raw`` (see ``../data/raw/MANIFEST.md``). These are *prototyping
   scaffolds only* — small, static, single-period cross-sections. They validate
   the machinery (exchangeable sanity + a scorer to wrap). They are NOT the
   empirical base for the paper: the regime-shift headline is GSE-gated
   (Freddie/Fannie, registration-walled — see ``../docs/DATA-ACCESS.md`` and
   ``../docs/NOVELTY-GATE.md``).

2. ``generate_regime_panel`` — a fully synthetic loan panel with a KNOWN
   covariate shift and a KNOWN default-rate change across regimes, plus stored
   ground-truth PD. This is what lets us *check* that split conformal loses
   coverage across a regime boundary and that weighted/adaptive CP repairs it,
   with a mechanism we control. Randomness is driven ONLY by the ``seed``
   argument via ``numpy.random.default_rng`` — never a global/unseeded RNG.

Data-adapter contract (how a real GSE frame plugs in): every consumer in this
library speaks the tuple ``(X, y, meta)`` where

    X    : 2-D float array / DataFrame of feature columns
    y    : 1-D int array of the binary default label in {0, 1} (1 = default)
    meta : DataFrame carrying at least a regime/date column (and optionally
           borrower-group columns for Mondrian / fairness analysis).

``load_regime_frame`` documents the canonical column layout; a GSE loader only
has to emit a DataFrame with feature columns + a binary ``default`` column + a
``regime`` (or date) column and it drops straight in. See ``README.md``.
"""
from __future__ import annotations

from pathlib import Path
from typing import Optional

import numpy as np
import pandas as pd

RAW = (Path(__file__).resolve().parent.parent / "data" / "raw")

# Canonical column names used across the library.
DEFAULT_COL = "default"     # binary target, 1 = default / bad
REGIME_COL = "regime"       # categorical regime label
DATE_COL = "date"           # monotone ordinal time index (sortable)


# --------------------------------------------------------------------------- #
# Real public datasets (prototyping scaffolds only)                            #
# --------------------------------------------------------------------------- #
def load_taiwan(path: Optional[Path] = None):
    """UCI 'Default of Credit Card Clients' (Taiwan, Apr–Sep 2005).

    Returns ``(X, y, feature_names)``:
      X : (30000, 23) float ndarray of features (ID column dropped)
      y : (30000,) int ndarray, 1 = default next month
    The header is on the 2nd row of the .xls (row 0 is a group banner), so we
    read with ``header=1`` (this matches the MEMORY hard-rule note).
    """
    path = Path(path) if path is not None else (RAW / "default_of_credit_card_clients.xls")
    df = pd.read_excel(path, header=1)
    df = df.rename(columns={"default payment next month": DEFAULT_COL,
                            "PAY_0": "PAY_1"})  # PAY_0 is a documented mislabel
    y = df[DEFAULT_COL].astype(int).to_numpy()
    feats = [c for c in df.columns if c not in ("ID", DEFAULT_COL)]
    X = df[feats].astype(float).to_numpy()
    return X, y, feats


def load_german(numeric: bool = True, path: Optional[Path] = None):
    """UCI Statlog (German Credit), 1000 loans.

    Returns ``(X, y, feature_names)`` with the target recoded to {0, 1}
    (original 1=good, 2=bad  ->  0=good, 1=bad). ``numeric=True`` uses the
    fully numeric variant (24 features); ``numeric=False`` one-hot-encodes the
    original categorical form.
    """
    if numeric:
        path = Path(path) if path is not None else (RAW / "german.data-numeric")
        g = pd.read_csv(path, sep=r"\s+", header=None)
        y = (g.iloc[:, -1].astype(int) == 2).astype(int).to_numpy()
        X = g.iloc[:, :-1].astype(float).to_numpy()
        feats = [f"f{i}" for i in range(X.shape[1])]
        return X, y, feats
    path = Path(path) if path is not None else (RAW / "german.data")
    g = pd.read_csv(path, sep=r"\s+", header=None)
    y = (g.iloc[:, -1].astype(int) == 2).astype(int).to_numpy()
    Xdf = g.iloc[:, :-1]
    cat_cols = [c for c in Xdf.columns if Xdf[c].dtype == object]
    Xdf = pd.get_dummies(Xdf, columns=cat_cols, drop_first=True)
    feats = [str(c) for c in Xdf.columns]
    return Xdf.astype(float).to_numpy(), y, feats


# --------------------------------------------------------------------------- #
# Synthetic regime panel with KNOWN ground truth                              #
# --------------------------------------------------------------------------- #
def generate_regime_panel(
    seed: int,
    n_per_regime: int = 4000,
    regimes: Optional[list[str]] = None,
    shift_strength: float = 0.4,
    crisis_logit_bump: float = 1.0,
    crisis_onset: Optional[int] = None,
    n_features: int = 6,
    base_default_rate: float = 0.10,
) -> pd.DataFrame:
    """Synthetic loan panel with a controlled covariate shift AND a controlled
    macro-shock concept shift across regimes, with the true PD stored per row so
    coverage behaviour is checkable against known ground truth.

    Two independently-tunable exchangeability breaks, mirroring how real loan
    panels violate exchangeability at macro turning points:

      1. Covariate shift (``shift_strength``): the predictive-feature means drift
         each regime step along the risk-increasing direction. The map from
         features to risk is unchanged; only the *population* moves. This alone
         is what weighted CP (Tibshirani et al. 2019) is designed to correct.

      2. Macro-shock concept shift (``crisis_logit_bump``): from ``crisis_onset``
         onward, a regime-level term is ADDED to the default logit that is NOT a
         function of any observed feature — systematic risk that raises PD for
         every borrower profile in a crisis. A model trained and calibrated on
         the pre-crisis (source) regimes cannot see it, so it *under-predicts*
         default in-crisis: true-class scores rise, and split CP calibrated
         pre-crisis loses coverage. This is the honest credit mechanism (SPEC:
         "macro shocks break exchangeability exactly when guarantees matter").
         ACI repairs it online; Mondrian repairs it given in-regime calibration.

    Ground truth: ``true_pd`` is the exact P(default|x, regime) used to draw each
    label — including the crisis bump — so an oracle calibrated on the true PD
    can be compared against the deployed (pre-crisis) model.

    Randomness depends ONLY on ``seed`` (numpy Generator). Same seed -> identical
    panel. Set ``crisis_logit_bump=0`` for a pure covariate-shift panel, or
    ``shift_strength=0`` for a pure concept-shift panel.

    Returns a tidy DataFrame with columns:
        feat_0 .. feat_{n_features-1} : float features
        regime   : ordered categorical regime label
        date     : monotone integer time index (regime block index; sortable)
        default  : binary label in {0,1} (1 = default)   [canonical target]
        true_pd  : ground-truth P(default | x, regime) used to draw the label
    """
    rng = np.random.default_rng(seed)
    if regimes is None:
        regimes = ["R0_calm", "R1_calm", "R2_stress", "R3_crisis"]
    R = len(regimes)
    d = int(n_features)
    if crisis_onset is None:
        crisis_onset = R // 2                          # first "crisis" regime

    # Fixed feature->risk law: three predictive features, the rest are noise.
    beta = np.zeros(d)
    beta[0] = 1.6
    beta[1] = -1.1
    if d > 2:
        beta[2] = 0.6
    # Intercept b0 set so regime 0 (no drift, no bump) sits near base rate.
    b0 = float(np.log(base_default_rate / (1.0 - base_default_rate)))

    # Covariate-shift direction: push feat_0 up and feat_1 down (both raise risk).
    shift_dir = np.zeros(d)
    shift_dir[0] = 1.0
    shift_dir[1] = -1.0

    frames = []
    for i, name in enumerate(regimes):
        mu = shift_strength * i * shift_dir            # regime covariate mean
        X = rng.normal(loc=mu, scale=1.0, size=(n_per_regime, d))
        # Macro-shock term: feature-independent logit bump, ramping in after onset.
        bump = crisis_logit_bump * max(0, i - crisis_onset + 1)
        logit = b0 + X @ beta + bump
        p = 1.0 / (1.0 + np.exp(-logit))               # true PD (known ground truth)
        y = (rng.random(n_per_regime) < p).astype(int)
        block = pd.DataFrame(X, columns=[f"feat_{j}" for j in range(d)])
        block[REGIME_COL] = name
        block[DATE_COL] = i                            # monotone time index
        block[DEFAULT_COL] = y
        block["true_pd"] = p
        frames.append(block)

    panel = pd.concat(frames, ignore_index=True)
    # Make regime an ordered categorical so time order is unambiguous.
    panel[REGIME_COL] = pd.Categorical(panel[REGIME_COL], categories=regimes, ordered=True)
    return panel


def frame_to_xy(df: pd.DataFrame, feature_cols: Optional[list[str]] = None,
                target_col: str = DEFAULT_COL):
    """Adapter: split a panel/GSE DataFrame into ``(X, y, feature_names)``.

    ``feature_cols=None`` auto-selects every numeric column that is not the
    target, the regime/date bookkeeping columns, or the ground-truth column.
    """
    reserved = {target_col, REGIME_COL, DATE_COL, "true_pd"}
    if feature_cols is None:
        feature_cols = [c for c in df.columns
                        if c not in reserved and pd.api.types.is_numeric_dtype(df[c])]
    X = df[feature_cols].astype(float).to_numpy()
    y = df[target_col].astype(int).to_numpy()
    return X, y, list(feature_cols)
