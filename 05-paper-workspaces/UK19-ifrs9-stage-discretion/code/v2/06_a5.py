"""A5: the EUR 357.5bn comparability magnitude, repriced at the conservative end.

Pricing population fixed at the banks reporting at 2025Q2; denominator fixed at
the EUR 1,544,083m stage-2 stock; only the style input varies.

FALSIFICATION (register, verbatim): OVERTURNED if the reallocation under (ii)
falls below 11.6 per cent of the 2025Q2 stage-2 stock; WEAKENED between 11.6 and
18.6 per cent; SURVIVES at or above 18.6 per cent. If (i) does not reproduce
23.2 per cent to within 0.5 percentage points the attack halts.

Controls first. Deterministic, SEED = 0.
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
PERIODS = sorted(p.Period.unique())
LAST = PERIODS[-1]
codes, banks = pd.factorize(p.LEI_Code)
nb = len(banks)
lei = p.LEI_Code.to_numpy()
y_real = p.s2_share.to_numpy(float)
DENOM = 1544083.0
out = {"attack": "A5", "seed": V.SEED, "denominator_meur": DENOM}

Q = {"S3": E.basis(full_design(p, MIX + QUALITY)),
     "S4": E.basis(full_design(p, MIX + QUALITY, nsa=True))}

with open(os.path.join(HERE, "a1_results.json")) as f:
    a1 = json.load(f)
WIN = a1["observed"]["ten_lowest"][0]
print(f"A1 winning cell: {WIN['spec']} minT={WIN['minT']} q_book={WIN['q_book']} "
      f"q_core={WIN['q_core']} q_scope={WIN['q_scope']} tail={WIN['tail']} "
      f"({WIN['n_banks']} banks, {WIN['n_obs']} obs)")
Ti = p.groupby("LEI_Code").size()
bb = p.groupby("LEI_Code")["gca_tot"].median()
bc = p.groupby("LEI_Code")["w_core"].median()
bs = p.groupby("LEI_Code")["scope_ratio_oth_vs_cre"].median()
keep_win = Ti.index[(Ti >= WIN["minT"]) & (bb >= WIN["min_book_meur"])
                    & (bc >= WIN["min_core"]) & (bs >= WIN["min_scope"])]
rows_win = np.flatnonzero(np.isin(lei, keep_win))
out["winning_cell"] = {k: WIN[k] for k in ("spec", "minT", "q_book", "q_core", "q_scope",
                                           "tail", "n_banks", "n_obs", "style_share")}

last = p[p.Period == LAST].copy()
print(f"pricing population: {len(last)} banks reporting at {LAST}; stage-2 stock in the "
      f"panel EUR {last.gca_s2.sum():,.0f}m (register fixes the denominator at "
      f"EUR {DENOM:,.0f}m)")


def style_from(yv, spec, rows=None, tail=0.0):
    """Per-bank mean residual, exactly the paper's pricing input."""
    yy = yv
    if tail > 0 and rows is not None:
        lo, hi = np.quantile(yv[rows], [tail, 1 - tail])
        yy = yv.copy()
        yy[rows] = np.clip(yv[rows], lo, hi)
    r, k = E.resid_on_basis(Q[spec], yy, rows)
    cds = codes if rows is None else codes[rows]
    m, ok, _ = E.bank_means(cds, r, 4)
    return m, ok


def price(m, ok):
    """Gross reallocation if every bank staged at the median residual style."""
    med = float(np.median(m[ok]))
    sel = last[np.isin(last.LEI_Code.to_numpy(), banks[ok])].copy()
    idx = pd.Index(banks).get_indexer(sel.LEI_Code.to_numpy())
    exc = (m[idx] - med) * sel["gca_tot"].to_numpy(float)
    pos = float(exc[exc > 0].sum())
    neg = float(exc[exc < 0].sum())
    return {"n_priced": int(len(sel)), "out_meur": pos, "in_meur": -neg,
            "gross_meur": pos - neg, "pc_of_stock": 100 * (pos - neg) / DENOM,
            "median_style_pp": 100 * med}


def run_all(yv, tag):
    res = {}
    m, ok = style_from(yv, "S3")
    res["i_full_panel_S3"] = price(m, ok)
    mw, okw = style_from(yv, WIN["spec"], rows_win, WIN["tail"])
    res["ii_winning_cell"] = price(mw, okw)
    m4, ok4 = style_from(yv, "S4")
    res["iii_full_panel_S4"] = price(m4, ok4)
    for k, v in res.items():
        print(f"  [{tag}] {k:<20} {v['n_priced']:3d} banks priced, gross EUR "
              f"{v['gross_meur']:,.0f}m = {v['pc_of_stock']:.1f} per cent of the stock")
    return res


def verdict_of(res):
    x = res["ii_winning_cell"]["pc_of_stock"]
    return "OVERTURNED" if x < 11.6 else ("WEAKENED" if x < 18.6 else "SURVIVES")


# ------------------------------------------------------------- synthetic base
r_s3, k_s3 = E.resid_on_basis(Q["S3"], y_real)
vc0 = E.vc_fast(codes, r_s3, k_s3)
fitted = y_real - r_s3
sd_eps = np.sqrt(vc0["sigma2_eps"])
sd_mu = np.sqrt(vc0["sigma2_mu"])
in_win = np.isin(banks, keep_win)


def synth(mask, seed):
    rs = np.random.default_rng(seed)
    mu = rs.normal(0.0, sd_mu, size=nb) * mask
    return fitted + mu[codes] + rs.normal(0.0, sd_eps, size=len(p))


# =============================== POSITIVE CONTROL 1: CLAIM FALSE (must OVERTURN)
print("\n== positive control, CLAIM FALSE: zero residual style on the winning cell")
res_f = run_all(synth((~in_win).astype(float), V.SEED), "claim false")
v_f = verdict_of(res_f)
print(f"  control verdict: {v_f} (must be OVERTURNED)")
out["control_claim_false"] = {**res_f, "verdict": v_f, "passes": v_f == "OVERTURNED"}

# =============================== POSITIVE CONTROL 2: CLAIM TRUE (must SURVIVE)
print("\n== positive control, CLAIM TRUE: the same bank effect everywhere")
res_t = run_all(synth(np.ones(nb), V.SEED), "claim true")
v_t = verdict_of(res_t)
gap = abs(res_t["ii_winning_cell"]["pc_of_stock"] - res_t["i_full_panel_S3"]["pc_of_stock"])
print(f"  (ii) minus (i) = {gap:.2f} percentage points (register asks for within 1.0)")
print(f"  control verdict: {v_t} (must be SURVIVES with (ii) within 1 pp of (i))")
out["control_claim_true"] = {**res_t, "verdict": v_t, "gap_pp": float(gap),
                             "passes": bool(v_t == "SURVIVES" and gap <= 1.0)}

# ================================================================= the attack
print("\n== A5 on the real panel")
res = run_all(y_real, "observed")
repro = res["i_full_panel_S3"]["pc_of_stock"]
print(f"  reproduction check: (i) gives {repro:.2f} per cent against the published 23.2")
if abs(repro - 23.2) > 0.5:
    out["verdict"] = "HALTED_reproduction_failure"
else:
    v = verdict_of(res)
    adm = out["control_claim_false"]["passes"] and out["control_claim_true"]["passes"]
    out["verdict_if_admissible"] = v
    out["verdict"] = v if adm else "INADMISSIBLE"
out["observed"] = res
print(f"\nA5 VERDICT: {out['verdict']}")
with open(os.path.join(HERE, "a5_results.json"), "w") as f:
    json.dump(out, f, indent=2, default=float)
print("wrote a5_results.json")
