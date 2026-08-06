"""Diagnostic for A2's claim-true control: did the rank-reversal actually inject
a large threshold-independent reordering? Reported alongside the control result;
does not alter A2's registered falsification condition."""
import json

import numpy as np
from scipy.stats import spearmanr
from sklearn.metrics import roc_auc_score

import common as C
from a2_matched import rank_reverse

st = C.base_state()
base = st["base"]
pool = base.X_test_orig
j = base.idx("credit_score")
Xrev = rank_reverse(st["Xtr_pre"], j)
out = {"transform_check": {
    "spearman_orig_vs_reversed_column":
        float(spearmanr(st["Xtr_pre"][:, j], Xrev[:, j]).statistic),
    "sorted_values_identical":
        bool(np.allclose(np.sort(st["Xtr_pre"][:, j]), np.sort(Xrev[:, j])))},
    "models": {}}
for n in C.MODELS:
    z = C.fit_single_zoo(n, Xrev, st["ytr_pre"], base, seed=C.SEED)
    p0 = base.pd_orig(n, pool)
    p1 = z.pd_orig(n, pool)
    out["models"][n] = {
        "auc_base": float(roc_auc_score(base.y_test, p0)),
        "auc_reversed": float(roc_auc_score(base.y_test, p1)),
        "spearman_scores_base_vs_reversed": float(spearmanr(p0, p1).statistic),
        "declined_set_jaccard": float(
            len(set(np.where(p0 >= np.quantile(p0, 0.748))[0])
                & set(np.where(p1 >= np.quantile(p1, 0.748))[0]))
            / len(set(np.where(p0 >= np.quantile(p0, 0.748))[0])
                  | set(np.where(p1 >= np.quantile(p1, 0.748))[0])))}
    print(n, out["models"][n])
print(out["transform_check"])
(C.ATT / "out" / "a2_ctrl_diag.json").write_text(json.dumps(out, indent=2))
