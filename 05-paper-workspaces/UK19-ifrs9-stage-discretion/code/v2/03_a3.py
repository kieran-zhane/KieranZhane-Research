"""A3: is the discretion-free benchmark a scale artefact rather than a
classification result.

Fit log(sigma_eps / mean) = a + b log(mean) across every bank-quarter ratio the
pipeline constructs, excluding the stage-2 share, then ask where the stage-2
share sits against that relation.

FALSIFICATION (register, verbatim): OVERTURNED if the stage-2 share's
studentised residual lies inside +/- 1.96 AND the lambda predicted by the fitted
relation at its mean is at least 0.55. WEAKENED if inside +/- 1.96 but predicted
lambda below 0.55. SURVIVES if the studentised residual is at most minus 1.96.

Both positive controls run before the real data. Deterministic, SEED = 0.
"""

import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E  # noqa: E402
import v2common as V  # noqa: E402
from a1lib import full_design  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
p = V.load_panel()
MIX, QUALITY = V.control_blocks(p)
S3 = MIX + QUALITY
out = {"attack": "A3", "seed": V.SEED}

# ------------------------------------------------- derive the comparison set
ratios = []
for c in p.columns:
    if c in ("s2_share",) or not pd.api.types.is_numeric_dtype(p[c]):
        continue
    v = p[c].to_numpy(float)
    ok = np.isfinite(v)
    if ok.sum() < 100:
        continue
    if float(((v[ok] >= 0) & (v[ok] <= 1)).mean()) >= 0.99 and np.nanstd(v[ok]) > 0:
        ratios.append(c)
print(f"derived comparison set: {len(ratios)} panel ratios in [0, 1] on at least "
      f"99 per cent of non-missing rows")


def measure(name, series=None):
    """Identical S3 first stage, identical trimming, identical ANOVA."""
    d = p.copy()
    if series is not None:
        d[name] = series
    d = d[np.isfinite(d[name])].copy()
    d = d[d[name].between(d[name].quantile(0.001), d[name].quantile(0.999))]
    ctrl = [c for c in S3 if c != name]
    Q = E.basis(full_design(d, ctrl))
    codes, _ = pd.factorize(d.LEI_Code)
    r, k = E.resid_on_basis(Q, d[name].to_numpy(float))
    vc = E.vc_fast(codes, r, k)
    mean = float(d[name].mean())
    return {"n_obs": int(len(d)), "mean": mean, "sd_mu": np.sqrt(vc["sigma2_mu"]),
            "sd_eps": np.sqrt(vc["sigma2_eps"]), "lambda": vc["style_share"],
            "sd_eps_over_mean": np.sqrt(vc["sigma2_eps"]) / mean if mean > 0 else np.nan,
            "n_banks": vc["n_banks"], "dropped_self_from_controls": name in S3}


# ---------------------------------------------------------------- the fit set
# Members that are numerically inside the column space of their own first stage
# have sigma_eps = 0 by construction (the exposure weights and w_core, w_dilutive,
# ns_S_other are exact linear combinations of the remaining S3 controls), so
# log(sigma_eps/mean) is undefined for them. They are excluded. The gap is not a
# judgement call: the eight excluded members have sd_eps/mean below 1e-13 and the
# smallest retained member has 0.0245.
DEGEN = 1e-6
_all = []
for c in ratios:
    m = measure(c)
    _all.append({"measure": c, **m})
FITSET = pd.DataFrame(_all)
FITSET["degenerate"] = ~(FITSET["sd_eps_over_mean"] > DEGEN) | ~np.isfinite(
    FITSET["sd_eps_over_mean"]) | ~(FITSET["mean"] > 0)
print(f"  excluded as numerically spanned by their own first stage: "
      f"{list(FITSET.loc[FITSET.degenerate, 'measure'])}")
print(f"  largest excluded sd_eps/mean {FITSET.loc[FITSET.degenerate, 'sd_eps_over_mean'].max():.2e}; "
      f"smallest retained {FITSET.loc[~FITSET.degenerate, 'sd_eps_over_mean'].min():.4f}")


def fit_and_locate(target, tag, quiet=False):
    """OLS of log(sigma_eps/mean) on log(mean) over the comparison set, then the
    target's position against it."""
    df = FITSET[~FITSET.degenerate].reset_index(drop=True)
    x = np.log(df["mean"].to_numpy())
    yv = np.log(df["sd_eps_over_mean"].to_numpy())
    X = np.column_stack([np.ones(len(x)), x])
    beta = np.linalg.lstsq(X, yv, rcond=None)[0]
    res = yv - X @ beta
    dofr = len(x) - 2
    s = float(np.sqrt((res @ res) / dofr))
    XtXi = np.linalg.inv(X.T @ X)
    x0 = np.array([1.0, np.log(target["mean"])])
    pred = float(x0 @ beta)
    obs = float(np.log(target["sd_eps_over_mean"]))
    h0 = float(x0 @ XtXi @ x0)
    stud_pred = (obs - pred) / (s * np.sqrt(1.0 + h0))
    stud_plain = (obs - pred) / s
    sd_eps_pred = float(np.exp(pred) * target["mean"])
    lam_pred = target["sd_mu"] ** 2 / (target["sd_mu"] ** 2 + sd_eps_pred ** 2)
    pr = (lambda *a, **k: None) if quiet else print
    pr(f"\n  [{tag}] comparison set n = {len(df)}; b = {beta[1]:.4f}, "
          f"residual sd = {s:.4f}")
    pr(f"    target mean {target['mean']:.4f}, observed sd_eps/mean "
          f"{target['sd_eps_over_mean']:.4f}, predicted {np.exp(pred):.4f}")
    pr(f"    studentised residual: prediction form {stud_pred:.3f}, "
          f"plain form {stud_plain:.3f}")
    pr(f"    lambda predicted by the relation at that mean = {lam_pred:.4f} "
          f"(observed {target['lambda']:.4f})")
    if stud_pred <= -1.96:
        v = "SURVIVES"
    elif abs(stud_pred) < 1.96:
        v = "OVERTURNED" if lam_pred >= 0.55 else "WEAKENED"
    else:
        v = "UNADJUDICABLE_noisier_than_predicted"
    pr(f"    verdict: {v}")
    return v, {"tag": tag, "n_comparison": int(len(df)), "b": float(beta[1]), "a": float(beta[0]),
               "resid_sd": s, "studentised_prediction": float(stud_pred),
               "studentised_plain": float(stud_plain),
               "predicted_sd_eps_over_mean": float(np.exp(pred)),
               "predicted_lambda": float(lam_pred), "target": target,
               "comparison_set": df.to_dict("records"), "verdict": v}


# =============================== POSITIVE CONTROL 1: CLAIM FALSE (must OVERTURN)
print("\n== positive control, CLAIM FALSE: a mechanical ratio rescaled to the "
      "stage-2 share's mean, preserving its own between and within structure")
s2 = measure("s2_share")
# The register's named example, the general-government exposure weight, is one of
# the eight degenerate members, so it cannot serve. Rather than choose a
# replacement, the control is run on EVERY eligible member of the derived set.
elig = list(FITSET.loc[~FITSET.degenerate, "measure"])
false_runs = []
for c in elig:
    v = p[c].to_numpy(float)
    sc = s2["mean"] / float(np.nanmean(v))
    t = measure("s2_share", series=v * sc)
    vv, dd = fit_and_locate(t, f"claim false via {c}", quiet=True)
    false_runs.append({"source": c, "verdict": vv,
                       "studentised": dd["studentised_prediction"],
                       "predicted_lambda": dd["predicted_lambda"]})
n_ovt = sum(1 for r in false_runs if r["verdict"] == "OVERTURNED")
print(f"\n  claim-false constructions: {n_ovt} of {len(false_runs)} return OVERTURNED")
v_false = "OVERTURNED" if n_ovt > 0 else "never OVERTURNED"
out["control_claim_false"] = {"n_constructions": len(false_runs),
                              "n_overturned": n_ovt, "runs": false_runs,
                              "registered_example_general_government_weight":
                                  "degenerate: numerically spanned by its own first stage",
                              "passes": n_ovt > 0}

# =============================== POSITIVE CONTROL 2: CLAIM TRUE (must SURVIVE)
print("\n== positive control, CLAIM TRUE: the same mean with within-bank noise "
      "divided by three")
bm = p.groupby("LEI_Code")["s2_share"].transform("mean").to_numpy(float)
quiet = bm + (p["s2_share"].to_numpy(float) - bm) / 3.0
t_true = measure("s2_share", series=quiet)
v_true, det_true = fit_and_locate(t_true, "claim true")
out["control_claim_true"] = {**det_true, "passes": v_true == "SURVIVES"}

# ================================================================= the attack
print("\n== A3 on the real stage-2 share")
verdict, det = fit_and_locate(s2, "observed")
out["observed"] = det
adm = out["control_claim_false"]["passes"] and out["control_claim_true"]["passes"]
out["controls_pass"] = bool(adm)
out["verdict_if_admissible"] = verdict
out["verdict"] = verdict if adm else "INADMISSIBLE"
if not adm:
    print("  a positive control failed: claim-false passes = "
          f"{out['control_claim_false']['passes']}, claim-true passes = "
          f"{out['control_claim_true']['passes']}")
print(f"\nA3 VERDICT: {verdict}")
with open(os.path.join(HERE, "a3_results.json"), "w") as f:
    json.dump(out, f, indent=2, default=float)
print("wrote a3_results.json")
