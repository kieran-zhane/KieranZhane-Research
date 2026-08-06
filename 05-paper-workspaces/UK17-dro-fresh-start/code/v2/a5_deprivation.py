"""A5. Is the deprivation-gradient null a null or a dead instrument?

Attacks C6 (+0.57 per cent per SD, z = 0.38, MDE 2.97 per cent per SD).
"""
import json
import re

import numpy as np
import pandas as pd
import statsmodels.api as sm

import v2common as V

OUT = V.RESULTS / "v2"
OUT.mkdir(exist_ok=True)


def panel():
    la = pd.read_csv(V.PROC / "la_panel.csv")
    d = la.dropna(subset=["imd_avg_score", "adult_pop"]).copy()
    d["imd_z"] = (d["imd_avg_score"] - d["imd_avg_score"].mean()) / d["imd_avg_score"].std()
    return d


def gradient(df, ycol, offcol):
    """The published Section 4.5 model: Poisson, log prior-year offset, HC1."""
    g = df[(df[ycol] > 0) & (df[offcol] > 0)]
    X = sm.add_constant(g[["imd_z"]].to_numpy(dtype=float))
    r = sm.GLM(g[ycol].to_numpy(dtype=float), X, family=sm.families.Poisson(),
               offset=np.log(g[offcol].to_numpy(dtype=float))).fit(cov_type="HC1")
    return {"coef": float(r.params[1]), "se": float(r.bse[1]),
            "z": float(r.params[1] / r.bse[1]),
            "pct_per_sd": float(100 * (np.exp(r.params[1]) - 1)), "n": int(g.shape[0])}


def diff_of_gradients(df, y2="dro_2024", o2="dro_2023", y1="dro_2023", o1="dro_2022"):
    a = gradient(df, y2, o2)
    b = gradient(df, y1, o1)
    delta = a["coef"] - b["coef"]
    se = float(np.sqrt(a["se"] ** 2 + b["se"] ** 2))
    return {"reform": a, "placebo": b, "delta": float(delta), "se": se,
            "z": float(delta / se), "pct_per_sd": float(100 * (np.exp(delta) - 1)),
            "mde_pct_per_sd_95": float(100 * (np.exp(1.96 * se) - 1))}


def scan(df):
    cols = [c for c in df.columns if re.match(r"^[a-z]{3}_\d{4}$", c)]
    prefixes = sorted({c.split("_")[0] for c in cols})
    years = sorted({int(c.split("_")[1]) for c in cols})
    cells = []
    for p in prefixes:
        for y in years[:-1]:
            a, b = f"{p}_{y + 1}", f"{p}_{y}"
            if a in df.columns and b in df.columns:
                g = df[(df[a] > 0) & (df[b] > 0)]
                if len(g) < 30:
                    continue
                r = gradient(g, a, b)
                cells.append({"cell": f"{p}:{y}->{y + 1}", **r})
    return cells, prefixes, years


def mde_ladder(df, ladder, seed=0):
    """Impose known gradients on the 2024 column and find where |z| reaches 1.96."""
    g0 = df[(df["dro_2023"] > 0) & (df["dro_2024"] > 0)].copy()
    tot = g0["dro_2024"].sum()
    rows = []
    for th in ladder:
        rng = np.random.default_rng(seed)
        lam = g0["dro_2023"].to_numpy(dtype=float) * np.exp(th * g0["imd_z"].to_numpy())
        gfix = tot / lam.sum()
        sim = g0.copy()
        sim["dro_2024"] = rng.poisson(lam * gfix).astype(float)
        r = diff_of_gradients(sim)
        rows.append({"theta": float(th), "pct_per_sd": float(100 * (np.exp(th) - 1)),
                     "z": r["z"], "delta_pct": r["pct_per_sd"]})
    fired = [r for r in rows if abs(r["z"]) >= 1.96]
    mde = min((r["pct_per_sd"] for r in fired), default=None)
    return rows, mde


def run_a5(df, tag, verbose=True):
    step1 = diff_of_gradients(df)
    cells, prefixes, years = scan(df)
    F = sum(1 for c in cells if abs(c["z"]) >= 1.96)
    th = np.abs([c["coef"] for c in cells])
    ladder = [0.0] + sorted(np.percentile(th, np.arange(10, 101, 10)).tolist())
    rows, mde = mde_ladder(df, ladder)
    if mde is None:
        mde_report = float("inf")
    else:
        mde_report = mde
    if abs(step1["z"]) >= 1.96 or mde_report > 4.46 or F <= 2:
        verdict = "OVERTURNED"
    elif 2.97 < mde_report <= 4.46 or 3 <= F <= 5:
        verdict = "WEAKENED"
    else:
        verdict = "SURVIVES"
    res = {"tag": tag, "step1": step1, "n_scan_cells": len(cells),
           "prefixes": prefixes, "years": years, "F_firing_cells": F,
           "firing": [c["cell"] for c in cells if abs(c["z"]) >= 1.96],
           "ladder": rows, "MDE_emp_pct_per_sd": mde_report, "verdict": verdict,
           "scan": cells}
    if verbose:
        print(f"[A5 {tag}] z(Delta)={step1['z']:+.2f}  MDE_emp="
              f"{mde_report if np.isfinite(mde_report) else 'inf'}  "
              f"F={F}/{len(cells)} -> {verdict}")
    return res


def main():
    d = panel()
    g0 = d[(d["dro_2023"] > 0) & (d["dro_2024"] > 0)].copy()
    tot = g0["dro_2024"].sum()
    # ---- control FALSE: a real +6 per cent per SD reform-specific gradient
    rng = np.random.default_rng(0)
    lam = g0["dro_2023"].to_numpy(dtype=float) * np.exp(0.06 * g0["imd_z"].to_numpy())
    f = d.copy()
    sim = rng.poisson(lam * (tot / lam.sum())).astype(float)
    f.loc[g0.index, "dro_2024"] = sim
    out = {"control_false": run_a5(f, "control_false")}
    # ---- control TRUE: gradient exactly zero
    rng = np.random.default_rng(0)
    lam0 = g0["dro_2023"].to_numpy(dtype=float)
    t = d.copy()
    t.loc[g0.index, "dro_2024"] = rng.poisson(lam0 * (tot / lam0.sum())).astype(float)
    out["control_true"] = run_a5(t, "control_true")
    out["controls_pass"] = (out["control_false"]["verdict"] == "OVERTURNED"
                            and out["control_true"]["verdict"] == "SURVIVES")
    out["admissible"] = bool(out["controls_pass"])
    out["real"] = (run_a5(d, "real") if out["admissible"]
                   else {"verdict": "NOT RUN: attack inadmissible"})
    (OUT / "a5.json").write_text(json.dumps(out, indent=2, default=str))


if __name__ == "__main__":
    main()
