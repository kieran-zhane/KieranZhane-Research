#!/usr/bin/env python3
"""A6. A third of the headline comes from a tenure block Table 4 does not show.

Partition the 69,259 English adoptions into the three reported tenure classes
plus a residual class, compute each block's C_IMD on the identical frame and
estimator, verify sum_g (N_g/N) C_g reproduces the aggregate to 4 dp, and
report the residual block's contribution share.

OVERTURNED if the residual contributes > 25 per cent of the aggregate, or if
|C_res| > 0.1235, or if the identity fails to 4 dp. WEAKENED if the
contribution is in [10, 25] per cent. SURVIVES if below 10 per cent.
Controls: residual reassigned to the 2,693 least-deprived LSOAs must OVERTURN;
a SEED=0 permutation of tenure labels preserving block sizes must SURVIVE.
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from v2common import RES, SEED, ci_bootstrap, concentration_index, load_frame, \
    load_installs

CLASSES = ["owner_occupied", "social_rented", "private_rented", "RESIDUAL"]


def classify(ten: pd.Series) -> pd.Series:
    lab = pd.Series("RESIDUAL", index=ten.index, dtype=object)
    lab[ten.str.contains("private", na=False)] = "private_rented"
    lab[ten.str.contains("social", na=False)] = "social_rented"
    lab[ten.str.contains("owner", na=False)] = "owner_occupied"
    return lab


def block_indices(f: pd.DataFrame, lsoa: pd.Series, lab: pd.Series,
                  boot: bool = False) -> dict:
    h = f["households"].to_numpy(float)
    r = f["imd_rank"].to_numpy(float)
    key = f[["lsoa11cd"]]
    tot = None
    res = {}
    n_all = np.zeros(len(f))
    for g in CLASSES:
        c = lsoa[lab == g].groupby(lsoa[lab == g]).size().rename("n")
        n = key.merge(c, left_on="lsoa11cd", right_index=True,
                      how="left")["n"].fillna(0).to_numpy(float)
        n_all += n
        d = {"N": int(n.sum()),
             "C": round(float(concentration_index(n, h, r)), 4)}
        if boot:
            d["boot"] = ci_bootstrap(n, h, r, seed=SEED)
        res[g] = d
    agg = float(concentration_index(n_all, h, r))
    N = n_all.sum()
    recon = sum(res[g]["N"] / N * res[g]["C"] for g in CLASSES)
    # unrounded reconstruction, for the 4 dp identity check
    recon_exact = 0.0
    for g in CLASSES:
        c = lsoa[lab == g].groupby(lsoa[lab == g]).size().rename("n")
        n = key.merge(c, left_on="lsoa11cd", right_index=True,
                      how="left")["n"].fillna(0).to_numpy(float)
        if n.sum() > 0:
            recon_exact += (n.sum() / N) * concentration_index(n, h, r)
    share = (res["RESIDUAL"]["N"] / N * res["RESIDUAL"]["C"]) / agg
    ok_id = abs(recon_exact - agg) < 5e-5
    v = "SURVIVES"
    if abs(share) > 0.25 or abs(res["RESIDUAL"]["C"]) > 0.1235 or not ok_id:
        v = "OVERTURNED"
    elif abs(share) >= 0.10:
        v = "WEAKENED"
    return {"blocks": res, "N_total": int(N), "aggregate_C": round(agg, 4),
            "identity_reconstruction": round(recon_exact, 6),
            "identity_holds_4dp": bool(ok_id),
            "residual_contribution_share": round(float(share), 4),
            "residual_N": res["RESIDUAL"]["N"],
            "verdict": v, "_recon_rounded": round(recon, 6)}


def main() -> dict:
    f = load_frame()
    m = load_installs()
    lab = classify(m["ten"])
    out = {"attack": "A6"}

    # ---- control, claim false: residual moved to the least-deprived LSOAs
    rng = np.random.default_rng(SEED)
    ls = m["lsoa11cd"].copy()
    nres = int((lab == "RESIDUAL").sum())
    least = (f.sort_values("imd_rank", ascending=False)["lsoa11cd"]
             .head(nres).to_numpy())
    ls_false = ls.copy()
    ls_false[lab == "RESIDUAL"] = least
    cf = block_indices(f, ls_false, lab)
    out["control_claim_false"] = {"world": "residual->least-deprived", **cf}
    print(f"  CONTROL false C_res={cf['blocks']['RESIDUAL']['C']:+.4f} "
          f"share={cf['residual_contribution_share']:+.3f} -> {cf['verdict']}")

    # ---- control, claim true: tenure labels permuted at SEED=0
    lab_perm = pd.Series(rng.permutation(lab.to_numpy()), index=lab.index)
    ct = block_indices(f, ls, lab_perm)
    out["control_claim_true"] = {"world": "tenure permutation SEED=0", **ct}
    print(f"  CONTROL true  C_res={ct['blocks']['RESIDUAL']['C']:+.4f} "
          f"share={ct['residual_contribution_share']:+.3f} -> {ct['verdict']}")

    ok = (cf["verdict"] == "OVERTURNED") and (ct["verdict"] == "SURVIVES")
    out["admissible"] = bool(ok)
    if not ok:
        out["result"] = "INADMISSIBLE: claim recorded UNTESTED"
        print("  A6 INADMISSIBLE")
        return out

    r = block_indices(f, ls, lab, boot=True)
    vc = m.loc[lab == "RESIDUAL", "tenure"].fillna("MISSING").value_counts()
    r["residual_tenure_values"] = {str(k): int(v) for k, v in vc.head(12).items()}
    out["real"] = r
    print(f"  REAL agg={r['aggregate_C']:+.4f} identity={r['identity_holds_4dp']}"
          f" recon={r['identity_reconstruction']:+.6f}")
    for g in CLASSES:
        b = r["blocks"][g]
        print(f"    {g:16s} N={b['N']:6,} C={b['C']:+.4f} "
              f"contrib={b['N'] / r['N_total'] * b['C']:+.5f}")
    print(f"  residual share of aggregate = "
          f"{r['residual_contribution_share']:+.3f} -> {r['verdict']}")
    return out


if __name__ == "__main__":
    o = main()
    (RES / "v2_a6.json").write_text(json.dumps(o, indent=2))
