# A7 on C7: the Dutch construction, which replaced the WITHDRAWN 99.9977 audit.
# Register section 4, A7.
import csv
import io
import json
import zipfile
from collections import Counter, defaultdict

import numpy as np
import pandas as pd

import v2common as V

AID = "A7"
THRESH = ("OVERTURNED if any variant differs from baseline by more than "
          "log(1.10) in absolute log rate ratio, or flips interval coverage of "
          "1; WEAKENED if the largest difference is in (log 1.05, log 1.10]")
NL = V.COUNTRIES["netherlands"]
_, S3 = V.rungs_for("netherlands")["S3"]
EFG = {"E", "F", "G"}
ZIP = V.W / "data/raw/ep-online/v20260701_v4_csv.zip"
LIVE = V.W / "data/raw/netherlands/cbs_86247NED_gebieden_2026_regios.json"
CELLS = V.CTRL / "nl_cells_prefix_pc4_band.csv"

raw = json.loads(LIVE.read_text())
live = {k[2:] for k in
        ((r.get("Key") or "").strip() for r in (raw["value"] if isinstance(raw, dict) else raw))
        if k.startswith("GM")}

if not CELLS.exists():
    cell = Counter()
    z = zipfile.ZipFile(ZIP)
    with z.open(z.infolist()[0].filename) as fh:
        st = io.TextIOWrapper(fh, encoding="utf-8-sig", newline="")
        st.readline()
        st.readline()
        for row in csv.DictReader(st, delimiter=";"):
            k = (row.get("BAGVerblijfsobjectID") or row.get("BAGLigplaatsID")
                 or row.get("BAGStandplaatsID") or "")
            if not k or len(k) < 4:
                continue
            pc = (row.get("Postcode") or "").replace(" ", "").upper()
            pc4 = pc[:4] if len(pc) >= 4 and pc[:4].isdigit() else ""
            if (row.get("Gebouwklasse") or "") != "W":
                continue
            cell[(k[:4], pc4, row.get("Energieklasse") or "")] += 1
    with open(CELLS, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["prefix", "pc4", "band", "n"])
        for (p, q, b), n in sorted(cell.items()):
            w.writerow([p, q, b, n])

cl = pd.read_csv(CELLS, dtype={"prefix": str, "pc4": str, "band": str}).fillna({"band": ""})
cl["is_live"] = cl.prefix.isin(live)
cl["efg"] = cl.band.isin(EFG)

modal = (cl[cl.is_live & (cl.pc4 != "")].groupby(["pc4", "prefix"]).n.sum()
         .reset_index().sort_values(["pc4", "n"], ascending=[True, False])
         .drop_duplicates("pc4").set_index("pc4").prefix.to_dict())


def expo_from(df, code_col):
    g = df.groupby(code_col).apply(
        lambda d: pd.Series({"cw": d.n.sum(), "efgw": d.loc[d.efg, "n"].sum()}),
        include_groups=False).reset_index()
    g["share_efg_v"] = g.efgw / g.cw
    return g.rename(columns={code_col: "gemeente_code"})[["gemeente_code", "share_efg_v", "cw"]]


def published_codes(df):
    return np.where(df.is_live, df.prefix,
                    df.pc4.map(modal).fillna(df.prefix))


nl = V.load("netherlands")
bal = set(nl.groupby("gemeente_code").year.nunique().pipe(lambda s: s[s == 10]).index)


def run(sample, expo_baseline, expo_livecodes, ycol):
    out = {}
    b = sample.merge(expo_baseline, on="gemeente_code", how="inner")
    out["baseline"] = V.fit_gradient(b, ycol, NL["off"], "share_efg_v", S3, NL["cluster"])
    l = sample.merge(expo_livecodes, on="gemeente_code", how="inner")
    out["live_prefix_only"] = V.fit_gradient(l, ycol, NL["off"], "share_efg_v", S3,
                                             NL["cluster"])
    out["balanced_panel"] = V.fit_gradient(b[b.gemeente_code.isin(bal)], ycol,
                                           NL["off"], "share_efg_v", S3, NL["cluster"])
    return out


def verdict(r):
    base = r["baseline"]
    diffs, flip = [], False
    for k, v in r.items():
        if k == "baseline" or v is None:
            continue
        diffs.append(abs(v["beta_per10pp"] - base["beta_per10pp"]))
        if (v["ci95"][0] > 1) != (base["ci95"][0] > 1) or \
           (v["ci95"][1] < 1) != (base["ci95"][1] < 1):
            flip = True
    d = max(diffs) if diffs else 0.0
    if d > np.log(1.10) or flip:
        return "OVERTURNED", d
    return ("WEAKENED" if d > np.log(1.05) else "SURVIVES"), d


cl_pub = cl.copy()
cl_pub["code"] = published_codes(cl_pub)
E_PUB = expo_from(cl_pub, "code")
E_LIVE = expo_from(cl[cl.is_live].assign(code=cl[cl.is_live].prefix), "code")

real = run(nl, E_PUB, E_LIVE, NL["y"])
real_v, real_d = verdict(real)

# ------------------------------------------------------------- CONTROL-FALSE -
g = V.rng()
live_arr = np.array(sorted(live))
cf_cells = cl.copy()
mask = ~cf_cells.is_live.values
codes = published_codes(cf_cells).copy()
codes[mask] = g.choice(live_arr, size=int(mask.sum()), replace=True)
cf_cells["code"] = codes
E_CF = expo_from(cf_cells, "code")

corr = nl.merge(E_PUB, on="gemeente_code", how="inner")
rate0 = V.year_effects(corr, NL["y"], NL["off"])
corr["y_syn"] = V.poisson_draw(
    corr[NL["off"]].values * rate0
    * np.exp(np.log(1.20) * corr.share_efg_v.values * V.EXPO_MULT), V.rng())
syn = corr[["gemeente_code", "year", NL["off"], "offgas_share", "income_z",
            "woz_z", "y_syn"]]
syn.to_csv(V.CTRL / "a7_control_false_nl.csv", index=False)
cf_r = run(syn, E_CF, E_LIVE, "y_syn")
cf_v, cf_d = verdict(cf_r)

# -------------------------------------------------------------- CONTROL-TRUE -
nat = cl.groupby("band").n.sum()
nat_share = (nat / nat.sum()).to_dict()
ct_cells = cl.copy()
tot_def = ct_cells.loc[~ct_cells.is_live].groupby(["prefix", "pc4"]).n.sum().reset_index()
rows = []
for _, r in tot_def.iterrows():
    for b, s in nat_share.items():
        if s > 0:
            rows.append({"prefix": r.prefix, "pc4": r.pc4, "band": b,
                         "n": r.n * s, "is_live": False, "efg": b in EFG})
ct_cells = pd.concat([ct_cells[ct_cells.is_live], pd.DataFrame(rows)],
                     ignore_index=True)
ct_cells["code"] = published_codes(ct_cells)
E_CT = expo_from(ct_cells, "code")

corr2 = nl.merge(E_CT, on="gemeente_code", how="inner")
rate02 = V.year_effects(corr2, NL["y"], NL["off"])
corr2["y_syn"] = V.poisson_draw(
    corr2[NL["off"]].values * rate02
    * np.exp(np.log(1.20) * corr2.share_efg_v.values * V.EXPO_MULT), V.rng())
syn2 = corr2[["gemeente_code", "year", NL["off"], "offgas_share", "income_z",
              "woz_z", "y_syn"]]
syn2.to_csv(V.CTRL / "a7_control_true_nl.csv", index=False)
ct_r = run(syn2, E_CT, E_LIVE, "y_syn")
ct_v, ct_d = verdict(ct_r)


def brief(r):
    return {k: (None if v is None else
                {"rr": round(v["rr"], 4), "ci95": [round(x, 4) for x in v["ci95"]],
                 "n_obs": v["n_obs"], "n_areas": v["n_areas"]}) for k, v in r.items()}


V.write_part(AID, V.verdict_obj(
    AID, "C7", {**brief(real), "max_abs_log_diff": round(real_d, 4),
                "threshold_log_1.10": round(float(np.log(1.10)), 4)},
    THRESH, real_v, cf_v, ct_v,
    {"control_false": {**brief(cf_r), "max_abs_log_diff": round(cf_d, 4)},
     "control_true": {**brief(ct_r), "max_abs_log_diff": round(ct_d, 4)},
     "defunct_prefixes": int((~cl.is_live).sum()),
     "certificates_woning_on_defunct_prefixes": int(cl.loc[~cl.is_live, "n"].sum()),
     "balanced_gemeenten": len(bal)}))
