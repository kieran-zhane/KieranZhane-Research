"""A2: the abstract's "14 to 45 points" collapse range.

Registered condition (A2): let [L, U] be range (ii), the confound-screened range
at alpha = 0.1 in percentage points.
  OVERTURNED if U < 40.0 or L > 18.0
  WEAKENED   if 40.0 <= U < 45.0, or |L - 14.0| > 2.0, or range (iii)'s upper
             endpoint is below 40.0
  SURVIVES   if L is within 2.0 of 14.0 and U is at least 45.0 on the screened set.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier

sys.path.insert(0, str(Path(__file__).resolve().parent))
import synth  # noqa: E402
from _common import (FEATURES, PAPER, SEED, cc_set, derive_alphas, derive_horizons,
                     dump, label_at, load_panel, observed_cutoff, per_class_qhat,
                     dump as _d, mx, wilson, worst)  # noqa: E402

MIN_DEF = 200
REGIME_ALIASES = {"COVID-19": "covid_forbearance", "COVID": "covid_forbearance",
                  "crisis": "gfc", "post-crisis calm": "post_gfc_calm",
                  "rate shock": "rate_shock"}


def derive_confounded_regimes() -> list[str]:
    """Cells the manuscript itself FLAGS IN ITS RESULTS TABLES as confounded:
    table captions and table rows only, so a discussion mention of the word does
    not screen a cell."""
    t = (PAPER / "manuscript/MANUSCRIPT.md").read_text()
    flagged = set()
    for line in t.split("\n"):
        s = line.strip()
        if not (s.startswith("Table ") or s.startswith("|")):
            continue
        if "confound" not in s.lower():
            continue
        for alias, reg in REGIME_ALIASES.items():
            if alias in s:
                flagged.add(reg)
    return sorted(flagged)


def a2_cells(calib, control, panels, alphas, horizon_tag, seed=SEED):
    """Identical code path for real run and both controls."""
    cells = []
    for alpha in alphas:
        P_cal = np.column_stack([1 - calib["p1"].values, calib["p1"].values])
        qk = per_class_qhat(P_cal, calib["y"].values, alpha)
        Pc = np.column_stack([1 - control["p1"].values, control["p1"].values])
        ctrl_cov = mx.group_coverage(cc_set(Pc, qk), control["y"].values,
                                     control["y"].values).get(1, {}).get("coverage")
        for name, d in panels:
            nd = int(d["y"].sum())
            if nd < MIN_DEF:
                continue
            P_t = np.column_stack([1 - d["p1"].values, d["p1"].values])
            cov = mx.group_coverage(cc_set(P_t, qk), d["y"].values,
                                    d["y"].values).get(1, {}).get("coverage")
            lo, hi = wilson(int(round(cov * nd)), nd)
            cells.append({"regime": name, "alpha": float(alpha), "horizon": horizon_tag,
                          "n": int(len(d)), "defaults": nd, "cov_default": float(cov),
                          "wilson": [lo, hi], "nominal": 1.0 - alpha,
                          "gap_vs_nominal_pp": 100.0 * (1.0 - alpha - cov),
                          "control_cov": float(ctrl_cov),
                          "gap_vs_control_pp": 100.0 * (ctrl_cov - cov)})
    return cells


def a2_verdict(cells, confounded):
    a = 0.1
    printed = [c for c in cells if c["alpha"] == a]
    screened = [c for c in printed if c["regime"] not in confounded]
    if not screened:
        return {"verdict": "WEAKENED", "reason": "screened set empty"}

    def rng_of(key, cs):
        lo = min(cs, key=lambda c: c[key])
        hi = max(cs, key=lambda c: c[key])
        return {"L": lo[key], "U": hi[key],
                "L_cut": {k: lo[k] for k in ("regime", "horizon", "defaults")},
                "U_cut": {k: hi[k] for k in ("regime", "horizon", "defaults")}}

    r_i = rng_of("gap_vs_nominal_pp", printed)
    r_ii = rng_of("gap_vs_nominal_pp", screened)
    r_iii = rng_of("gap_vs_control_pp", screened)
    L, U = r_ii["L"], r_ii["U"]
    v = []
    if U < 40.0 or L > 18.0:
        v.append("OVERTURNED")
    if (40.0 <= U < 45.0) or abs(L - 14.0) > 2.0 or r_iii["U"] < 40.0:
        v.append("WEAKENED")
    if abs(L - 14.0) <= 2.0 and U >= 45.0:
        v.append("SURVIVES")
    if not v:
        v.append("WEAKENED")
    return {"verdict": worst(v), "range_i_as_printed": r_i, "range_ii_screened": r_ii,
            "range_iii_control_referenced": r_iii, "confounded_screened": confounded,
            "n_cells_alpha0.1": len(printed), "n_screened": len(screened)}


# --------------------------------------------------------------------------- #
def build_real(H, alphas):
    df0 = load_panel()
    cutoff = observed_cutoff(H)
    df = df0[df0["date"] <= cutoff].copy()
    df["y"] = label_at(df, H)
    pre = df[df["reg"] == "pre_gfc"].sample(frac=1.0, random_state=SEED)
    train, calib, control = pre.iloc[:300_000], pre.iloc[300_000:360_000], pre.iloc[360_000:410_000]
    model = HistGradientBoostingClassifier(random_state=SEED, max_iter=300).fit(
        train[FEATURES], train["y"])
    panels = []
    for i, r in enumerate([x for x in sorted(df["reg"].unique()) if x != "pre_gfc"]):
        d = df[df["reg"] == r]
        if len(d) < 2000 or d["date"].min() > cutoff:
            continue
        panels.append((r, d.sample(min(60_000, len(d)), random_state=SEED + i + 1)))
    calib, control = calib.copy(), control.copy()
    for fr in [calib, control] + [p[1] for p in panels]:
        fr["p1"] = model.predict_proba(fr[FEATURES])[:, 1]
    return calib, control, panels


# --------------------------------------------------------------------------- #
def exact_rate_cell(env, frame, q1, target_cov, seed):
    """Thin a synthetic regime's defaulters so its default-class coverage under
    the calm per-class quantile is exactly ``target_cov`` by construction."""
    from fractions import Fraction
    fr = frame.copy().reset_index(drop=True)
    fr["p1"] = synth.p1(env["model"], fr)
    dd = fr[fr["y"] == 1]
    covered = (1.0 - dd["p1"].values) <= q1
    idx_c = np.asarray(dd.index[covered])
    idx_u = np.asarray(dd.index[~covered])
    nc, nu = len(idx_c), len(idx_u)
    # Exact rate: pick N a multiple of the target's denominator, so k / N is the
    # target EXACTLY and the constructed gap carries no rounding knife-edge.
    den = Fraction(target_cov).limit_denominator(1000).denominator
    cap = min(int(nc / target_cov), int(nu / (1 - target_cov)))
    N = (cap // den) * den
    k, m = int(round(target_cov * N)), N - int(round(target_cov * N))
    rs = np.random.default_rng(seed)
    keep = np.concatenate([rs.permutation(idx_c)[:k], rs.permutation(idx_u)[:m]])
    out = pd.concat([fr[fr["y"] == 0], fr.loc[keep]], ignore_index=True)
    return out


def synth_control(targets, seed, alphas):
    env = synth.calm_block(seed=seed, n=200_000, base_rate=0.07)
    calib = env["calib"].copy()
    control = env["control"].copy()
    calib["p1"] = synth.p1(env["model"], calib)
    control["p1"] = synth.p1(env["model"], control)
    q1 = synth.cp.conformal_quantile(1.0 - calib[calib["y"] == 1]["p1"].values, 0.1)
    panels = []
    for i, (name, tgt) in enumerate(targets.items()):
        t = synth.tilted_regime(env, min(tgt + 0.10, 0.85), n=90_000, name=name,
                                date=1 + i, seed=seed + 31 + i)
        panels.append((name, exact_rate_cell(env, t["frame"], q1, tgt, seed + 51 + i)))
    return calib, control, panels


def main():
    alphas, horizons = derive_alphas(), derive_horizons()
    confounded = derive_confounded_regimes()
    out = {"alphas": alphas, "horizons": horizons, "confounded_regimes": confounded,
           "controls": {}, "real": {}}

    # CONTROL, CLAIM FALSE: true default-class coverage 0.70 in every shifted regime.
    cal, ctl, pan = synth_control({"s1": 0.70, "s2": 0.70, "s3": 0.70}, 101, alphas)
    cf = a2_cells(cal, ctl, pan, alphas, "synth")
    out["controls"]["claim_false"] = {"cells": cf, **a2_verdict(cf, [])}

    # CONTROL, CLAIM TRUE: two shifted regimes at 0.76 and 0.45 -> true range [14, 45].
    cal, ctl, pan = synth_control({"s1": 0.76, "s2": 0.45}, 202, alphas)
    ct = a2_cells(cal, ctl, pan, alphas, "synth")
    out["controls"]["claim_true"] = {"cells": ct, **a2_verdict(ct, [])}

    ok = (out["controls"]["claim_true"]["verdict"] == "SURVIVES"
          and out["controls"]["claim_false"]["verdict"] == "OVERTURNED")
    out["admissible"] = bool(ok)

    if ok:
        allc = []
        for H in horizons:
            cal, ctl, pan = build_real(H, alphas)
            allc += a2_cells(cal, ctl, pan, alphas, H)
        out["real"] = {"cells": allc, **a2_verdict(allc, confounded)}
    dump("a2", out)
    print(f"A2 admissible={out['admissible']} true={out['controls']['claim_true']['verdict']} "
          f"(L={out['controls']['claim_true'].get('range_ii_screened',{}).get('L'):.2f} "
          f"U={out['controls']['claim_true'].get('range_ii_screened',{}).get('U'):.2f}) "
          f"false={out['controls']['claim_false']['verdict']} "
          f"(U={out['controls']['claim_false'].get('range_ii_screened',{}).get('U'):.2f})")
    if out["real"]:
        r = out["real"]
        print(f"  REAL screened [{r['range_ii_screened']['L']:.1f}, {r['range_ii_screened']['U']:.1f}] pp "
              f"U at {r['range_ii_screened']['U_cut']}; printed U="
              f"{r['range_i_as_printed']['U']:.1f}; control-ref U={r['range_iii_control_referenced']['U']:.1f} "
              f"-> {r['verdict']}")


if __name__ == "__main__":
    main()
