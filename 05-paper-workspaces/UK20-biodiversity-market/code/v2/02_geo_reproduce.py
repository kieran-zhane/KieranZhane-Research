"""UK-20 v2, step 0b: prove lib_geo reproduces the paper's geography build.

Rebuilds the required rung, the in-district falsification, the concordance and
the geography-imputed cut at the paper's own settings and compares against
results/ladder_attack.json.  Caches the Geo object outside results/.
"""
import json
import pickle
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib_ladder as L  # noqa: E402
import lib_geo as G  # noqa: E402

CACHE = Path("/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---Kieran-s-MacBook-Air-Portfolio-Summer-2026-Research/a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/uk20_geo.pkl")
CACHE.parent.mkdir(parents=True, exist_ok=True)

t0 = time.time()
if CACHE.exists():
    geo = pickle.loads(CACHE.read_bytes())
    print(f"geo loaded from cache ({time.time()-t0:.1f}s)")
else:
    geo = G.Geo()
    CACHE.write_bytes(pickle.dumps(geo))
    print(f"geo built ({time.time()-t0:.1f}s)")

ref = json.loads((L.RES / "ladder_attack.json").read_text())
lad_nb, nca_nb = geo.nb(250.0, 500.0)
eng = [c for c in geo.LAD.codes if str(c).startswith("E")]
deg = [len(lad_nb.get(c, ())) for c in eng]
ln = geo.lad_ncas("min1")
print(f"  lad neighbour degree mean {np.mean(deg):.3f}  paper {ref['a2_lad_neighbour_degree_mean']}")
print(f"  isolated districts {sum(d==0 for d in deg)}  paper {ref['a2_lad_isolated']}")
print(f"  sites in an NCA {len(geo.site_nca)}  paper {ref['a2_sites_in_nca']}")
print(f"  districts with an NCA {len(ln)}  paper {ref['a2_districts_with_nca']}")
print(f"  mean NCAs per district {np.mean([len(v) for v in ln.values()]):.3f}  "
      f"paper {ref['a2_mean_ncas_per_district']}")

full = L.load_real()
A = L.register_tables(full)
A, S, g_of = L.estimate(A)
allocs = geo.allocs
res = A[A.m.notna()].merge(
    allocs[["ref", "dev_ref", "orig_lad24cd", "site_lad24cd", "cross_lad", "dist_km",
            "body", "orig_ruc", "dest_ruc"]].drop_duplicates(["ref", "dev_ref"]),
    on=["ref", "dev_ref"], how="left")
rt = G.required_tier_fn(ln, lad_nb, nca_nb)
res["dest_nca"] = res.ref.map(geo.site_nca)
res["tier_req"] = [rt(o, d, n) for o, d, n in
                   zip(res.orig_lad24cd, res.site_lad24cd, res.dest_nca)]
Gt = res[res.tier_req.notna()].copy()
ins = Gt[Gt.orig_lad24cd == Gt.site_lad24cd]
print(f"\n  in-district n {len(ins)}  paper {ref['a2a_n']}")
print(f"  in-district share m=1 {float((ins.m==1.0).mean()):.4f}  paper {ref['a2a_share_m1_allocations']}")
conc = float((Gt.tier_req == Gt.m).mean())
pe = float(sum((Gt.tier_req == t).mean() * (Gt.m == t).mean() for t in L.STATUTORY))
kappa = (conc - pe) / (1 - pe)
print(f"  concordance {conc:.4f} kappa {kappa:.4f}  paper {ref['a2b_concordance_allocations']} / {ref['a2b_kappa']}")

by = Gt.groupby("tier_req").agg(mean_recovered_m=("m", "mean"))
A2 = A.merge(allocs[["ref", "dev_ref", "orig_lad24cd", "site_lad24cd"]]
             .drop_duplicates(["ref", "dev_ref"]), on=["ref", "dev_ref"], how="left")
A2["req"] = [rt(o, d, geo.site_nca.get(r))
             for o, d, r in zip(A2.orig_lad24cd, A2.site_lad24cd, A2.ref)]
imp = A2[A2.area_units > 0].copy()
imp["m_imp"] = np.where(imp.m.notna(), imp.m, imp.req.map(by.mean_recovered_m.to_dict()))
imp = imp[imp.m_imp.notna()]
H_imp = float(np.sum(imp.area_units * imp.m_imp) / np.sum(imp.area_units))
P_imp = float(np.sum(imp.area_units / imp.m_imp) / np.sum(imp.area_units))
print(f"  geography-imputed H {H_imp:.4f}  paper {ref['a2f_H_geography_imputed']}")
print(f"  geography-imputed P {P_imp:.4f}  paper {ref['a2f_premium_geography_imputed']}")
print(f"  imputed units {imp.area_units.sum():.2f}  paper {ref['a2f_imputed_units']}")
print(f"\n  centroid-count percentiles k25/k50/k75 = {geo.k_percentiles()}")
print(f"total {time.time()-t0:.1f}s")
