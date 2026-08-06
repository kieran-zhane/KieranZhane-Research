"""A6. The placebo space, derived rather than six hand-chosen Aprils.

Attacks C1 (is the reform distinguishable from the noise of its own machinery?).
"""
import json

import numpy as np
import pandas as pd

import v2common as V

OUT = V.RESULTS / "v2"
OUT.mkdir(exist_ok=True)
NBOOT = 4000
TREAT = pd.Period("2024-04", "M")
START = pd.Period("2015-01", "M")


def derive_placebo_space(ew):
    """Every admissible fake reform month, with a reason for every rejection."""
    reforms = sorted(set(V.C.REFORMS.values()) | {TREAT})
    keep, rej = [], {}
    have = ew.loc[ew["DRO_NSA"].notna(), "period_m"]
    for tau in pd.period_range(START + 1, pd.Period("2024-03", "M"), freq="M"):
        end = tau + 11
        if end >= pd.Period("2024-03", "M"):
            rej[str(tau)] = "evaluation window not entirely before 2024-03"
            continue
        if end > have.max():
            rej[str(tau)] = "evaluation window beyond the series"
            continue
        if any(V.C.COVID_BLOCK[0] <= p <= V.C.COVID_BLOCK[1]
               for p in pd.period_range(tau, end, freq="M")):
            rej[str(tau)] = "evaluation window overlaps the COVID block"
            continue
        if any(abs((tau - r).n) < 3 for r in reforms):
            rej[str(tau)] = "within three months of a dated reform"
            continue
        r = V.fit_cell(ew, tau, end, fit_end=tau - 1, want_interval=False)
        if r["n_fit"] < 2 * r["n_params"] or not r["admissible"]:
            rej[str(tau)] = f"dof/admissibility (n={r['n_fit']}, p={r['n_params']})"
            continue
        keep.append(tau)
    return keep, rej


def run_a6(ew, tag, verbose=True):
    P, rej = derive_placebo_space(ew)
    obs = V.fit_cell(ew, *V.POST12, n_boot=NBOOT)
    observed = float(obs["pct_excess_point"])
    cells = []
    for tau in P:
        r = V.fit_cell(ew, tau, tau + 11, fit_end=tau - 1, n_boot=NBOOT)
        if not r["admissible"]:
            continue
        cells.append({"tau": str(tau), "pct": float(r["pct_excess_point"]),
                      "excess": float(r["excess_point"]),
                      "lo95": float(r.get("excess_lo95", np.nan)),
                      "hi95": float(r.get("excess_hi95", np.nan))})
    pcts = np.array([c["pct"] for c in cells])
    q95, q99 = np.percentile(pcts, [95, 99])
    M = float(pcts.max())
    share_above = float((pcts > observed).mean())
    excl = [c for c in cells if np.isfinite(c["lo95"])
            and not (c["lo95"] <= 0 <= c["hi95"])]
    rank = float(100 * (pcts < observed).mean())
    if observed <= q95 or share_above >= 0.05:
        verdict = "OVERTURNED"
    elif q95 < observed <= q99 or M > 18.1:
        verdict = "WEAKENED"
    else:
        verdict = "SURVIVES"
    res = {"tag": tag, "n_placebos": len(cells), "n_rejected": len(rej),
           "placebo_months": [c["tau"] for c in cells],
           "observed_pct": observed, "mean": float(pcts.mean()),
           "sd": float(pcts.std(ddof=1)), "max": M, "q95": float(q95),
           "q99": float(q99), "share_exceeding_observed": share_above,
           "percentile_rank_of_observed": rank,
           "share_intervals_excluding_zero": len(excl) / len(cells),
           "largest_placebos": sorted(cells, key=lambda c: -c["pct"])[:6],
           "verdict": verdict}
    if verbose:
        print(f"[A6 {tag}] |P|={len(cells)} observed {observed:+.1f}%  "
              f"q95 {q95:+.1f} q99 {q99:+.1f} max {M:+.1f}  "
              f"share above {share_above:.3f}  "
              f"{len(excl)}/{len(cells)} exclude zero -> {verdict}")
    return res, rej


def main():
    ew = V.load()
    false_df, _ = V.synth_series(ew, mult=None, seed=0)
    out = {}
    out["control_false"], rej = run_a6(false_df, "control_false")
    mult = V.step_mult(TREAT, 1.247, ew)
    true_df, _ = V.synth_series(ew, mult=mult, seed=0)
    out["control_true"], _ = run_a6(true_df, "control_true")
    out["controls_pass"] = (out["control_false"]["verdict"] == "OVERTURNED"
                            and out["control_true"]["verdict"] == "SURVIVES")
    out["admissible"] = bool(out["controls_pass"])
    if out["admissible"]:
        out["real"], rej = run_a6(ew, "real")
    else:
        out["real"] = {"verdict": "NOT RUN: attack inadmissible"}
    out["rejection_reasons_sample"] = dict(list(rej.items())[:12])
    (OUT / "a6.json").write_text(json.dumps(out, indent=2, default=str))


if __name__ == "__main__":
    main()
