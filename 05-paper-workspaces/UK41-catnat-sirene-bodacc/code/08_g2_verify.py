"""UK-41 G2 verification pass: re-derive the load-bearing numbers by an independent
code path (pure-pandas groupby direct standardisation, not the bincount estimator)
and compare with results/headline.json, attack.json, support.json. No network.
Prints PASS/DIFF per item; exits non-zero if any load-bearing number disagrees.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from uk41_lib import PANEL, RES, win_days, age_band, SECTION_ORDER

TOL = 5e-4  # per-1000 tolerance
ok = True


def check(name, got, want, tol=TOL):
    global ok
    m = abs(got - want) <= tol
    ok = ok and m
    print(f"[{'PASS' if m else 'DIFF'}] {name}: got {got:.5f}, recorded {want:.5f}")


def matched_excess(u, exp_set, ctl_set, exposure_col, win, size_map, dims=("sector", "age", "size")):
    """Independent direct-standardisation of the control rate to exposed cells."""
    start, end = win_days(win)
    creation = u["creation_days"].to_numpy()
    closure = u["closure_days"].to_numpy()
    alive = (creation <= start) & (closure > start)
    y = np.zeros(len(u), dtype=bool)
    for c in ["op1", "op2", "op3", "op4"]:
        o = u[c].to_numpy()
        y |= (o >= start) & (o <= end)
    exposc = u[exposure_col].astype(str)
    age = age_band(creation, np.int64(start))
    size = exposc.map(size_map).fillna(0).astype(int).to_numpy()
    sect = u["section_code"].to_numpy()
    cell = np.zeros(len(u), dtype=np.int64)
    if "sector" in dims: cell = cell * 22 + sect
    if "age" in dims: cell = cell * 4 + age
    if "size" in dims: cell = cell * 4 + size
    df = pd.DataFrame({"cell": cell, "y": y.astype(float), "alive": alive,
                       "exp": exposc.isin(exp_set).to_numpy(),
                       "ctl": exposc.isin(ctl_set).to_numpy()})
    df = df[df["alive"]]
    g1 = df[df["exp"]].groupby("cell")["y"].agg(["size", "sum"]).rename(columns={"size": "n1", "sum": "e1"})
    g0 = df[df["ctl"]].groupby("cell")["y"].agg(["size", "sum"]).rename(columns={"size": "n0", "sum": "e0"})
    j = g1.join(g0, how="inner")  # covered cells
    N1 = j["n1"].sum()
    p1 = j["e1"].sum() / N1
    p0 = float(((j["n1"] / N1) * (j["e0"] / j["n0"])).sum())
    return (p1 - p0) * 1000, p1 * 1000, p0 * 1000, int(df[df["exp"]]["y"].shape[0]), int(N1)


def main():
    u = pd.read_parquet(PANEL / "universe.parquet")
    coh = pd.read_parquet(PANEL / "cohorts.parquet")
    size = pd.read_parquet(PANEL / "commune_size.parquet")
    size_map = dict(zip(size["commune"].astype(str), size["size_band"].astype(int)))
    ctl = set(json.loads((PANEL / "controls.json").read_text())["communes"])
    ctl = set(map(str, ctl))
    hl = json.loads((RES / "headline.json").read_text())
    at = json.loads((RES / "attack.json").read_text())

    def cset(name, clean=True):
        s = coh[coh["cohort"] == name]
        if clean: s = s[s["clean"]]
        return set(s["commune"].astype(str))

    exp = cset("flood2023")

    # 1. headline etab S3 matched excess
    exc, p1, p0, nexp, ncov = matched_excess(u, exp, ctl, "commune", "post", size_map)
    check("flood2023 etab S3 excess/1000", exc, hl["etab_post"]["S3_full"]["excess_per_1000"])
    check("flood2023 etab S3 p1/1000", p1, hl["etab_post"]["S3_full"]["p1"] * 1000)
    check("flood2023 etab S3 p0/1000", p0, hl["etab_post"]["S3_full"]["p0_matched"] * 1000)

    # 2. siege S3 matched excess
    exc_s, _, _, _, _ = matched_excess(u, exp, ctl, "siege_commune", "post", size_map)
    check("flood2023 siege S3 excess/1000", exc_s, hl["siege_post"]["S3_full"]["excess_per_1000"])
    check("address wedge/1000", exc - exc_s, hl["address_wedge_S3"]["wedge_per_1000"])

    # 3. raw (S0) excess
    exc0, _, _, _, _ = matched_excess(u, exp, ctl, "commune", "post", size_map, dims=())
    check("flood2023 etab S0 raw excess/1000", exc0, hl["etab_post"]["S0_raw"]["excess_per_1000"])

    # 4. pre-period placebo point and DiD
    exc_pre, _, _, _, _ = matched_excess(u, exp, ctl, "commune", "pre", size_map)
    check("flood2023 pre excess/1000", exc_pre, at["attack1b_did_flood2023_clean"]["pre_excess_per_1000"])
    check("flood2023 DiD/1000", exc - exc_pre, at["attack1b_did_flood2023_clean"]["did_excess_per_1000"])

    # 5. drought cross-sectional excess
    exc_dr, _, _, _, _ = matched_excess(u, cset("drought2022"), ctl, "commune", "post", size_map)
    check("drought2022 etab S3 excess/1000", exc_dr,
          at["attack1_robustness_grid"]["drought2022_clean_ctlPrimary_post"]["excess_per_1000"])

    # 6. misplacement share among exposed-by-etab
    start, _ = win_days("post")
    alive = (u["creation_days"].to_numpy() <= start) & (u["closure_days"].to_numpy() > start)
    sub = u.loc[alive & u["commune"].astype(str).isin(exp).to_numpy(), ["commune", "siege_commune"]].astype(str)
    mis = float((sub["siege_commune"] != sub["commune"]).mean())
    check("misplacement share exposed-etab", mis * 1000,
          hl["misplacement_exposed_etab"]["share_siege_differs"] * 1000)

    print("\nVERIFICATION " + ("PASS: all load-bearing numbers reproduce independently"
                               if ok else "FAILED: differences above"))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
