"""reproduce.py -- assert the repointed data source reproduces the published run."""
import json
import time

import numpy as np

import common as C

t0 = time.time()
pub = json.loads((C.OUT / "xai_temporal_gse.json").read_text())
st = C.base_state()
base = st["base"]
print(f"blocks: pre n={len(st['pre']):,} rate={st['pre']['y'].mean():.6f}  "
      f"gfc n={len(st['gfc']):,} rate={st['gfc']['y'].mean():.6f} cutoff={st['cutoff']}")
print("published rates:", pub["block_default_rates"], "cutoff", pub["cutoff_vintage"])

res = {"cutoff_match": st["cutoff"] == pub["cutoff_vintage"],
       "pre_rate": float(st["pre"]["y"].mean()),
       "gfc_rate": float(st["gfc"]["y"].mean()),
       "models": {}}
ok = True
for name in C.MODELS:
    p = pub["models"][name]
    z_gfc = C.fit_single_zoo(name, st["Xtr_gfc"], st["ytr_gfc"], base, seed=C.SEED)
    z_boot = C.bootstrap_zoos(name, base, C.B_RETRAIN, seed0=1000)
    Xr, cf, flipped, level, cfv = C.recourse_pack(base, name)
    reg = C.survival(z_gfc, name, cfv, z_gfc.thresholds[name])
    boot = [C.survival(zb, name, cfv, zb.thresholds[name]) for zb in z_boot]
    d = {"tau_pre": base.thresholds[name], "tau_pre_pub": p["tau_pre_gfc"],
         "tau_gfc": z_gfc.thresholds[name], "tau_gfc_pub": p["tau_gfc"],
         "validity": float(np.mean(flipped)),
         "validity_pub": p["recourse_robustness"]["recourse_validity"],
         "regime": reg,
         "regime_pub": p["recourse_robustness"]["robustness_regime_pre_to_gfc"],
         "boot_mean": float(np.mean(boot)),
         "boot_mean_pub": p["recourse_robustness"]["robustness_bootstrap"],
         "boot_std": float(np.std(boot)),
         "boot_std_pub": p["recourse_robustness"]["robustness_bootstrap_std"]}
    d["match"] = (abs(d["regime"] - d["regime_pub"]) < 1e-9
                  and abs(d["boot_mean"] - d["boot_mean_pub"]) < 1e-9
                  and abs(d["tau_gfc"] - d["tau_gfc_pub"]) < 1e-12)
    ok &= d["match"]
    res["models"][name] = d
    print(f"{name:10s} match={d['match']} regime {d['regime']:.6f} vs {d['regime_pub']:.6f}"
          f"  boot {d['boot_mean']:.6f} vs {d['boot_mean_pub']:.6f}")

res["all_match"] = bool(ok)
(C.CACHE / "reproduce.json").write_text(json.dumps(res, indent=2, default=float))
print("ALL MATCH:", ok, f"({round(time.time()-t0,1)}s)")
