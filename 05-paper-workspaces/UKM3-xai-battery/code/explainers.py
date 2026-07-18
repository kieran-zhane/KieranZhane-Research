"""
explainers.py — attribution methods that produce per-instance, signed feature
contributions, and from them the top-k ADVERSE-ACTION REASONS for each instance.

Adverse-action reasons (US ECOA/Reg-B "principal reasons"; the same object the
EBA/ECB expect a lender to be able to justify) are, for a REJECTED applicant, the
features that push the score TOWARD default the most. So a reason is a feature
whose signed attribution is positive (raises PD) and large. We report the top-k
such features per instance, per method.

Four attribution methods are provided; the battery uses the first three as
per-instance explainers and the fourth as a global cross-check:

  1. shap_attributions      — SHAP. Exact where possible:
                                scorecard -> LinearExplainer (log-odds space)
                                gbm/gbm_monotone -> TreeExplainer (log-odds/margin)
                                mlp -> PermutationExplainer over predict_proba
                                       (probability space) with a background masker.
  2. gradient_attributions  — the "gradient/linear" method:
                                scorecard -> analytic coef * x_scaled (log-odds)
                                others    -> central finite-difference saliency
                                             d P(default)/dx_j * x_j  (prob space)
  3. occlusion_attributions — model-agnostic counterfactual-style attribution:
                                set feature j to a neutral reference (the median of
                                the "good-standing" training population) and record
                                the DROP in PD. A large drop => the actual value was
                                driving the rejection => a strong adverse reason.
  4. permutation_importance_global — sklearn permutation importance on the test
                                set (unsigned, global). Used only for the
                                global-ranking disagreement cross-check, never for
                                per-instance reasons.

Sign convention (uniform across methods): a POSITIVE attribution means the
feature pushes the score toward DEFAULT. Standardisation in models.py is a
positive per-feature affine map, so signs are preserved and comparable.

Scale caveat: methods 1–2 mix log-odds and probability spaces across model
classes. The battery only ever compares methods WITHIN one model, and only uses
RANK and SIGN of the attributions — both invariant to the positive monotone
rescaling that separates those spaces. Cross-model magnitudes are never compared.
"""
from __future__ import annotations

from typing import Optional

import numpy as np

try:
    import shap
    _HAVE_SHAP = True
except Exception:                       # pragma: no cover
    _HAVE_SHAP = False

from sklearn.inspection import permutation_importance

from models import Zoo, _positive_class_proba


# --------------------------------------------------------------------------- #
# Reference profile for the occlusion / counterfactual method                 #
# --------------------------------------------------------------------------- #
def good_standing_reference(zoo: Zoo) -> np.ndarray:
    """A neutral 'good-standing' reference profile in ORIGINAL units.

    Median of the non-default training rows. Used both as the occlusion baseline
    and as the source of 'healthy' target values for recourse.
    """
    good = zoo.X_train_orig[zoo.y_train == 0]
    return np.median(good, axis=0)


# --------------------------------------------------------------------------- #
# 1. SHAP                                                                      #
# --------------------------------------------------------------------------- #
def shap_attributions(zoo: Zoo, name: str, X_orig: np.ndarray,
                      background_orig: Optional[np.ndarray] = None,
                      max_background: int = 80,
                      seed: int = 0) -> np.ndarray:
    """Per-instance SHAP values (signed toward default), shape (n, n_features).

    Requires the ``shap`` package; raises if unavailable (the battery degrades
    gracefully by dropping this method from the method set — see battery.py).
    """
    if not _HAVE_SHAP:
        raise RuntimeError("shap not available")
    est = zoo.models[name]
    Xs = zoo.scale(X_orig)

    if background_orig is None:
        background_orig = zoo.X_train_orig
    rng = np.random.default_rng(seed)
    bidx = rng.choice(len(background_orig),
                      size=min(max_background, len(background_orig)), replace=False)
    bg = zoo.scale(background_orig[bidx])

    kind = _model_kind(name)
    if kind == "linear":
        explainer = shap.LinearExplainer(est, bg)
        vals = _shap_values(explainer(Xs))
    elif kind == "tree":
        # tree_path_dependent: exact TreeSHAP in the additive margin (log-odds)
        # space, no background needed, and avoids a shap/xgboost categorical-
        # detection false positive on the interventional path.
        explainer = shap.TreeExplainer(est,
                                       feature_perturbation="tree_path_dependent")
        vals = _shap_values(explainer(Xs, check_additivity=False))
    else:  # mlp / generic -> permutation SHAP over P(default)
        f = _proba_fn(est)
        masker = shap.maskers.Independent(bg, max_samples=len(bg))
        explainer = shap.PermutationExplainer(f, masker, seed=seed)
        vals = _shap_values(explainer(Xs))
    return np.asarray(vals, float)


def _shap_values(explanation) -> np.ndarray:
    """Extract an (n, features) array of default-class SHAP values."""
    v = np.asarray(explanation.values, float)
    if v.ndim == 3:
        # (n, features, classes) -> take the positive (default) class
        return v[:, :, -1]
    return v


def _model_kind(name: str) -> str:
    if name == "scorecard":
        return "linear"
    if name in ("gbm", "gbm_monotone"):
        return "tree"
    return "mlp"


def _proba_fn(est):
    def f(X):
        return _positive_class_proba(est, est.predict_proba(np.asarray(X, float)))
    return f


# --------------------------------------------------------------------------- #
# 2. Gradient / linear saliency                                               #
# --------------------------------------------------------------------------- #
def gradient_attributions(zoo: Zoo, name: str, X_orig: np.ndarray,
                          eps: float = 1e-2) -> np.ndarray:
    """'Gradient x input' attribution, signed toward default, shape (n, features).

    For the logistic scorecard this is analytic (coef_j * x_scaled_j — the exact
    per-feature log-odds contribution). For non-linear models it is a central
    finite-difference saliency d P(default)/dx_j * x_j evaluated at each instance
    in the scaled space.
    """
    est = zoo.models[name]
    Xs = zoo.scale(X_orig)
    if name == "scorecard":
        coef = est.coef_.ravel()                     # log-odds per unit scaled x
        return Xs * coef[None, :]
    # finite-difference gradient in scaled space
    f = _proba_fn(est)
    n, d = Xs.shape
    grad = np.zeros_like(Xs)
    for j in range(d):
        Xp = Xs.copy(); Xp[:, j] += eps
        Xm = Xs.copy(); Xm[:, j] -= eps
        grad[:, j] = (f(Xp) - f(Xm)) / (2 * eps)
    return grad * Xs


# --------------------------------------------------------------------------- #
# 3. Occlusion / counterfactual-style attribution                             #
# --------------------------------------------------------------------------- #
def occlusion_attributions(zoo: Zoo, name: str, X_orig: np.ndarray,
                           reference_orig: Optional[np.ndarray] = None
                           ) -> np.ndarray:
    """Signed occlusion attribution, shape (n, features).

    For each feature j, replace x_j with the good-standing reference value and
    measure how much PD FALLS: attribution_j = PD(x) - PD(x with x_j -> ref_j).
    Positive => the actual value was inflating the score toward default (an
    adverse-action reason); ~0 => the value was already benign.
    """
    if reference_orig is None:
        reference_orig = good_standing_reference(zoo)
    X_orig = np.asarray(X_orig, float)
    base_pd = zoo.pd_orig(name, X_orig)
    n, d = X_orig.shape
    attr = np.zeros((n, d))
    for j in range(d):
        Xo = X_orig.copy()
        Xo[:, j] = reference_orig[j]
        attr[:, j] = base_pd - zoo.pd_orig(name, Xo)
    return attr


# --------------------------------------------------------------------------- #
# 4. Global permutation importance (unsigned, cross-check only)               #
# --------------------------------------------------------------------------- #
def permutation_importance_global(zoo: Zoo, name: str,
                                  n_repeats: int = 10, seed: int = 0) -> np.ndarray:
    """Global permutation importance on the test set, shape (features,)."""
    est = zoo.models[name]
    Xte = zoo.scale(zoo.X_test_orig)
    r = permutation_importance(est, Xte, zoo.y_test, scoring="roc_auc",
                               n_repeats=n_repeats, random_state=seed)
    return np.asarray(r.importances_mean, float)


# --------------------------------------------------------------------------- #
# Top-k adverse-action reasons                                                #
# --------------------------------------------------------------------------- #
def topk_reasons(attributions: np.ndarray, feature_names: list[str], k: int = 3,
                 positive_only: bool = True) -> list[list[str]]:
    """Turn a per-instance attribution matrix into top-k adverse-action reasons.

    A reason must push TOWARD default (positive attribution) when
    ``positive_only`` (the adverse-action semantics). Ties broken by attribution
    magnitude then feature order. Returns a list (per instance) of feature-name
    lists of length <= k.
    """
    A = np.asarray(attributions, float)
    out = []
    for row in A:
        order = np.argsort(-row)                     # descending signed value
        picks = [j for j in order if (row[j] > 0 or not positive_only)][:k]
        out.append([feature_names[j] for j in picks])
    return out


def topk_indices(attributions: np.ndarray, k: int = 3,
                 by: str = "signed") -> np.ndarray:
    """Top-k feature INDICES per instance. ``by='signed'`` ranks toward default;
    ``by='abs'`` ranks by |attribution| (for method-agreement over salient sets).
    Returns an (n, k) int array (padded with -1 if fewer than k qualify)."""
    A = np.asarray(attributions, float)
    key = np.abs(A) if by == "abs" else A
    n, d = A.shape
    kk = min(k, d)
    out = np.full((n, k), -1, int)
    order = np.argsort(-key, axis=1)[:, :kk]
    out[:, :kk] = order
    return out


ALL_PERINSTANCE_METHODS = ("shap", "gradient", "occlusion")


def compute_attributions(zoo: Zoo, name: str, X_orig: np.ndarray,
                         methods=ALL_PERINSTANCE_METHODS, seed: int = 0,
                         background_orig: Optional[np.ndarray] = None) -> dict:
    """Compute every requested per-instance method for one model.

    Returns ``{method_name: (n, features) attribution array}``. If SHAP is
    unavailable it is silently dropped from the returned dict (the battery adapts
    its method set to whatever is present).
    """
    out = {}
    for m in methods:
        if m == "shap":
            if not _HAVE_SHAP:
                continue
            out[m] = shap_attributions(zoo, name, X_orig,
                                       background_orig=background_orig, seed=seed)
        elif m == "gradient":
            out[m] = gradient_attributions(zoo, name, X_orig)
        elif m == "occlusion":
            out[m] = occlusion_attributions(zoo, name, X_orig)
        else:
            raise ValueError(f"unknown method {m!r}")
    return out


if __name__ == "__main__":
    from models import build_zoo
    zoo = build_zoo(seed=0)
    # explain the first 5 REJECTED test applicants under the GBM
    rej = np.where(zoo.decision("gbm", zoo.X_test_orig) == 1)[0][:5]
    Xr = zoo.X_test_orig[rej]
    attrs = compute_attributions(zoo, "gbm", Xr, seed=0)
    print("methods present:", list(attrs))
    for m, A in attrs.items():
        reasons = topk_reasons(A, zoo.feature_names, k=3)
        print(f"\n[{m}] top-3 adverse-action reasons:")
        for i, r in enumerate(reasons):
            print(f"   applicant {rej[i]:5d}: {r}")
