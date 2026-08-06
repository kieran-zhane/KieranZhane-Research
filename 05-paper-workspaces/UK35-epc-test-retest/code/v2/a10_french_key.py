#!/usr/bin/env python3
"""A10 for K10. The French replacement key fails to resolve because the join is
broken. Normalised join across the download plus a 100-value API probe.
"""
from __future__ import annotations

import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v2lib import SEED, admissible, dump

WS = Path(__file__).resolve().parent.parent.parent
RAW = WS / "data" / "raw"
API = "https://data.ademe.fr/data-fair/api/v1/datasets/{ds}/lines"
DATASETS = ["dpe03existant", "dpe-france"]
N_PROBE = 100


def norm(s: pd.Series) -> pd.Series:
    return (s.fillna("").astype(str).str.strip().str.upper()
            .str.replace(r"[^A-Z0-9]", "", regex=True))


def universe():
    vals = []
    for f in sorted((RAW / "fr_dpe").glob("*.parquet")):
        vals.append(norm(pq.read_table(f, columns=["numero_dpe"])
                         .to_pandas()["numero_dpe"]))
    d17 = pq.read_table(RAW / "fr_dpe_dept17.parquet",
                        columns=["numero_dpe"]).to_pandas()["numero_dpe"]
    vals.append(norm(d17))
    u = pd.concat(vals, ignore_index=True)
    return set(u[u != ""].tolist()), int(len(u))


def probe_one(ds, value, timeout=20):
    q = urllib.parse.urlencode({"qs": f'numero_dpe:"{value}"', "size": 1,
                                "select": "numero_dpe"})
    try:
        with urllib.request.urlopen(f"{API.format(ds=ds)}?{q}",
                                    timeout=timeout) as r:
            j = json.loads(r.read().decode())
        return int(j.get("total", 0)) > 0, None
    except Exception as e:  # network or dataset error, recorded not swallowed
        return False, str(e)[:120]


def attack(left_values, uni, label, do_probe=True):
    left = norm(pd.Series(left_values))
    left = left[left != ""]
    hit = left.isin(uni)
    share = float(hit.mean()) if len(left) else 0.0
    rng = np.random.default_rng(SEED)
    idx = rng.permutation(len(left))[:N_PROBE]
    sample = left.to_numpy()[idx]
    probes = {ds: {"resolved": 0, "attempted": 0, "errors": []}
              for ds in DATASETS}
    if do_probe:
        for ds in DATASETS:
            for v in sample:
                ok, err = probe_one(ds, v)
                probes[ds]["attempted"] += 1
                probes[ds]["resolved"] += int(ok)
                if err and len(probes[ds]["errors"]) < 3:
                    probes[ds]["errors"].append(err)
                time.sleep(0.05)
    r_main = probes["dpe03existant"]["resolved"]
    if share > 0.01 or r_main > 5:
        v = "OVERTURNED"
    elif share <= 0.001 and r_main <= 1:
        v = "SURVIVES"
    else:
        v = "WEAKENED"
    return {"label": label, "links_tested": int(len(left)),
            "links_resolved": int(hit.sum()),
            "resolution_share": round(share, 8),
            "probe_sample": int(len(sample)), "probes": probes,
            "verdict": v}


def main():
    uni, n_uni = universe()
    d17 = pq.read_table(RAW / "fr_dpe_dept17.parquet",
                        columns=["numero_dpe", "numero_dpe_remplace"]).to_pandas()
    rem = d17["numero_dpe_remplace"]
    rem = rem[rem.notna() & (rem.astype(str).str.strip() != "")]
    out = {"attack": "A10", "claim": "K10", "seed": SEED,
           "deviation": "the 34-departement download (3,857,497 rows) does not "
                        "carry numero_dpe_remplace; the replacement keys are "
                        "taken from the dept-17 extract, the only file that "
                        "publishes the column, and joined against the full "
                        "download plus dept 17",
           "join_universe_rows": n_uni, "join_universe_distinct": len(uni),
           "replacement_keys_available": int(len(rem))}

    rng = np.random.default_rng(SEED)
    present = d17["numero_dpe"].dropna().to_numpy()
    cf_vals = present[rng.permutation(len(present))[:N_PROBE]]
    cf = attack(cf_vals, uni, "control_false")
    synth = [f"2199E{i:07d}X" for i in range(N_PROBE)]
    ct = attack(synth, uni, "control_true")
    out["control_false"] = {"construction": "100 numero_dpe values drawn from "
                                            "the download itself", **cf}
    out["control_true"] = {"construction": "100 synthetic well-formed DPE "
                                           "numbers absent from the register",
                           **ct}
    out["control_false_verdict"] = cf["verdict"]
    out["control_true_verdict"] = ct["verdict"]
    out["attack_admissible"] = admissible(cf["verdict"], ct["verdict"])

    real = attack(rem.to_numpy(), uni, "real")
    out["real"] = real
    out["verdict"] = real["verdict"] if out["attack_admissible"] else "INADMISSIBLE"
    print(dump("a10_french_key", out))
    print("CF", cf["verdict"], cf["resolution_share"],
          cf["probes"]["dpe03existant"]["resolved"])
    print("CT", ct["verdict"], ct["resolution_share"],
          ct["probes"]["dpe03existant"]["resolved"])
    print("ADM", out["attack_admissible"], "REAL", out["verdict"],
          real["links_tested"], real["resolution_share"],
          real["probes"]["dpe03existant"]["resolved"],
          real["probes"]["dpe-france"]["resolved"])


if __name__ == "__main__":
    main()
