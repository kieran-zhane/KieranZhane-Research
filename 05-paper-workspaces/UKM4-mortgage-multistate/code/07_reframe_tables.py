"""UK-M4 reframed paper: the diagnostic tables.

After the red team, the paper's claim is no longer that regime change breaks
transition-specific calibration. It is that four checkable properties of the public
SFLLD panel bound what a multistate model estimated on it can support, and that three
of the four are invisible to the evaluation designs currently in use. This script
emits every table the reframed manuscript needs, for all three model families:

  T1  field availability: FORB_MOD trigger population by calendar year (the
      instrument change: assistance from 2014, deferral from 2016)
  T2  sojourn-time support: duration-in-state distribution by state and regime
      (the calm era's degenerate one-month forbearance)
  T3  discrimination and calibration together, per transition x regime x family,
      with the delta against the held-out in-distribution calm control
  T4  the calm training cell sizes that underpin each origin state

Reads the v3 panel and the committed results JSON. Deterministic (SEED=0).
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

PANEL = Path("/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---Kieran-s-MacBook-Air-Portfolio-Summer-2026-Research/a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/ukm4_parts_v3/panel.parquet")
RES = Path(__file__).resolve().parent.parent / "results"
SEED = 0
CTRL_MOD = 5
REGIMES = ["calm_control", "gfc", "post_gfc", "covid", "rate_shock", "post"]
FAMILIES = ["mnl_hazard", "gbm", "mlp_hazard"]
STATE_NAME = {0: "CURRENT", 1: "DELINQ_EARLY", 2: "DELINQ_SERIOUS", 3: "FORB_MOD"}
out = {"seed": SEED}
pf = pq.ParquetFile(PANEL)


def loan_hash(s):
    return pd.util.hash_pandas_object(s, index=False).to_numpy() % np.uint64(CTRL_MOD)


# ---- T1 field availability by calendar year --------------------------------- #
print("=" * 78)
print("T1  FORB_MOD trigger population by calendar year (the instrument change)")
parts = []
for b in pf.iter_batches(batch_size=3_000_000,
                         columns=["month", "from_state", "from_fsrc"]):
    d = b.to_pandas()
    d = d[d["from_state"] == 3]
    if not len(d):
        continue
    d = pd.DataFrame({"yr": (d["month"] // 100).astype(int),
                      "modification": ((d["from_fsrc"] & 1) > 0).astype(int),
                      "assistance": ((d["from_fsrc"] & 2) > 0).astype(int),
                      "deferral": ((d["from_fsrc"] & 4) > 0).astype(int)})
    parts.append(d.groupby("yr").sum())
t1 = pd.concat(parts).groupby(level=0).sum().astype(int)
print(t1.to_string())
first = {c: int(t1.index[t1[c] > 0].min()) for c in t1.columns if (t1[c] > 0).any()}
print("  first populated year:", first)
out["t1_trigger_by_year"] = {str(k): v for k, v in t1.to_dict("index").items()}
out["t1_first_populated_year"] = first

# ---- T2 sojourn support ------------------------------------------------------ #
print("=" * 78)
print("T2  duration-in-state support, by origin state and regime")
buf = {}
for b in pf.iter_batches(batch_size=3_000_000,
                         columns=["loan_id", "from_state", "duration", "regime"]):
    d = b.to_pandas()
    d = d[d["from_state"] <= 3]
    if not len(d):
        continue
    g = d["regime"].copy()
    calm = g == "calm_pre"
    if calm.any():
        g = g.mask(calm, None).mask(calm & (loan_hash(d["loan_id"]) == 0), "calm_control")
    d = d.assign(_g=g)
    d = d[d["_g"].notna()]
    for (st, rg), sub in d.groupby(["from_state", "_g"], observed=True):
        buf.setdefault((int(st), rg), []).append(sub["duration"].to_numpy())
t2 = {}
for st in (0, 1, 2, 3):
    print(f"  {STATE_NAME[st]}:")
    for rg in REGIMES:
        a = buf.get((st, rg))
        if not a:
            continue
        a = np.concatenate(a)
        rec = {"n": int(len(a)), "max": int(a.max()), "mean": float(a.mean()),
               "share_dur_1": float((a == 1).mean()),
               "p95": float(np.percentile(a, 95))}
        t2[f"{st}|{rg}"] = rec
        print(f"    {rg:13} n={rec['n']:>9,}  max={rec['max']:>4}  "
              f"mean={rec['mean']:6.2f}  share(dur==1)={rec['share_dur_1']:.4f}  "
              f"p95={rec['p95']:.0f}")
out["t2_sojourn"] = t2
del buf

# ---- T4 calm training cell sizes -------------------------------------------- #
print("=" * 78)
print("T4  calm-era TRAINING person-months available per origin state")
cell = {0: 0, 1: 0, 2: 0, 3: 0}
for b in pf.iter_batches(batch_size=3_000_000,
                         columns=["loan_id", "from_state", "to_state", "regime"]):
    d = b.to_pandas()
    d = d[(d["regime"] == "calm_pre") & (d["to_state"] <= 5) & (d["from_state"] <= 3)]
    if not len(d):
        continue
    d = d[loan_hash(d["loan_id"]) != 0]
    for st, n in d["from_state"].value_counts().items():
        cell[int(st)] += int(n)
for st, n in cell.items():
    print(f"  {STATE_NAME[st]:15}: {n:,}")
out["t4_calm_training_cell"] = {STATE_NAME[k]: v for k, v in cell.items()}

# ---- T3 discrimination + calibration + delta vs in-distribution control ------ #
print("=" * 78)
print("T3  AUC / ICI / delta-ICI vs held-out calm control, all three families")
cal = json.loads((RES / "calibration_by_regime.json").read_text())
t3 = {}
for fam in FAMILIES:
    m = cal["models"][fam]
    t3[fam] = {}
    print(f"  --- {fam} ---")
    for key in cal["transitions"]:
        base = m.get("calm_control", {}).get(key, {}).get("ici")
        row = {}
        line = f"    {key:6} calm_ICI={('%.4f' % base) if base is not None else ' n.a. '}"
        for rg in REGIMES:
            e = m.get(rg, {}).get(key)
            if not e:
                continue
            row[rg] = {"n": e["n"], "events": e["events"], "freq": e["freq"],
                       "mean_pred": e["mean_pred"], "ici": e.get("ici"),
                       "auc": e.get("auc"),
                       "delta_ici": (None if (e.get("ici") is None or base is None)
                                     else e["ici"] - base)}
            if rg != "calm_control":
                a = e.get("auc")
                d = row[rg]["delta_ici"]
                line += (f"  {rg[:8]}:AUC={('%.3f' % a) if a is not None else ' - '}"
                         f",d={('%+.4f' % d) if d is not None else '  n.a.'}")
        t3[fam][key] = row
        print(line)
out["t3_auc_ici_delta"] = t3

with open(RES / "reframe_tables.json", "w") as f:
    json.dump(out, f, indent=1, default=float)
print("=" * 78)
print("wrote results/reframe_tables.json")
