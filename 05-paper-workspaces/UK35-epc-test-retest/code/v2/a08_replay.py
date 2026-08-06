#!/usr/bin/env python3
"""A8 for K8. The replayed Dutch pairs are replay artefacts. Binary attack.

Four mechanical checks, run on the registered window path (real and
CONTROL-TRUE) and on the --replay-all path (CONTROL-FALSE).
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from v2lib import PROC, RES, RESV2, SEED, admissible, dump

CODE = Path(__file__).resolve().parent.parent
PY = sys.executable
SPLIT = "2026-07-15"


def run_build(replay_all, tag, d_from=None):
    out = RESV2 / f"a08_{tag}.json"
    panel = RESV2 / f"a08_{tag}_panel.csv"
    cmd = [PY, str(CODE / "nl_build_pairs.py"), "--out", str(out),
           "--panel", str(panel)]
    if d_from:
        cmd += ["--from", d_from]
    if replay_all:
        cmd.append("--replay-all")
    p = subprocess.run(cmd, capture_output=True, text=True)
    if not out.exists():
        raise SystemExit(f"build failed: {p.stderr[-2000:]}")
    return json.loads(out.read_text()), panel, p.returncode


def cluster_bootstrap_rate(dis, cluster, reps=4000, seed=SEED):
    rng = np.random.default_rng(seed)
    cl, inv = np.unique(np.asarray(cluster), return_inverse=True)
    k = np.bincount(inv, weights=dis.astype(float), minlength=len(cl))
    n = np.bincount(inv, minlength=len(cl)).astype(float)
    sig = np.column_stack([n, k])
    vals = []
    for _ in range(0, reps, 500):
        W = rng.multinomial(len(cl), np.full(len(cl), 1.0 / len(cl)),
                            size=500).astype(float)
        S = W @ sig
        v = np.where(S[:, 0] > 0, S[:, 1] / np.maximum(S[:, 0], 1), np.nan)
        vals.extend(v[~np.isnan(v)].tolist())
    return (round(float(np.percentile(vals, 2.5)), 6),
            round(float(np.percentile(vals, 97.5)), 6))


def checks(js, panel, tag):
    r = {"tag": tag}
    # (a) sequence integrity
    r["baseline_high_water_mark"] = js["baseline_last_processed_volgnummer"]
    r["volgnummer_first"] = js["volgnummer_first"]
    r["volgnummer_last"] = js["volgnummer_last"]
    r["volgnummer_gaps"] = js["volgnummer_gaps"]
    r["records_dropped_as_already_in_baseline"] = js[
        "records_dropped_as_already_in_baseline"]
    r["any_retained_at_or_below_high_water"] = bool(
        js["volgnummer_first"] <= js["baseline_last_processed_volgnummer"])
    # (b) self-pair audit
    d = pd.read_csv(panel, dtype=str, keep_default_na=False)
    cols = [c for c in d.columns if c not in ("key", "days")]
    a = [c for c in cols if c.endswith("_1")]
    b = [c.replace("_1", "_2") for c in a]
    payload_same = np.ones(len(d), bool)
    for x, y in zip(a, b):
        if y in d.columns:
            payload_same &= (d[x].to_numpy() == d[y].to_numpy())
    r["pairs"] = int(len(d))
    r["payload_fields_compared"] = len(a)
    r["identical_payload_pairs"] = int(payload_same.sum())
    r["self_pair_share"] = round(float(payload_same.mean()), 8)
    r["certificate_identifier_available"] = False
    r["same_survey_date_pairs"] = int(
        (d["opnamedatum_1"].to_numpy() == d["opnamedatum_2"].to_numpy()).sum())
    # (c) reproduction of the six ladder rungs against the published JSON
    pub = json.loads((RES / "nl_build_pairs.json").read_text())
    mism = []
    for got, want in zip(js["restriction_ladder"], pub["restriction_ladder"]):
        for f in ("pairs", "dwellings", "rate", "wilson95_lo", "wilson95_hi"):
            if got[f] != want[f]:
                mism.append(f"{want['restriction']}::{f}: {got[f]} vs {want[f]}")
    r["ladder_rungs_compared"] = len(js["restriction_ladder"])
    r["ladder_mismatches"] = mism
    # (d) split-half stability on the characteristics-identical rung
    d["days"] = pd.to_numeric(d["days"], errors="coerce")
    RANK = ["A+++++", "A++++", "A+++", "A++", "A+", "A", "B", "C", "D", "E",
            "F", "G"]
    m = (d["band_1"].isin(RANK) & d["band_2"].isin(RANK) & d["days"].notna()
         & (d["days"] >= 1) & (d["days"] <= 730)
         & (d["klasse_1"] == d["klasse_2"]) & (d["berek_1"] == d["berek_2"])
         & (d["type_1"] == d["type_2"]) & (d["subtype_1"] == d["subtype_2"])
         & (d["bouwjaar_1"] == d["bouwjaar_2"]) & (d["area_1"] == d["area_2"]))
    q = d[m]
    early = q["mutatiedatum_2"].to_numpy() < SPLIT.replace("-", "")
    dis = (q["band_1"] != q["band_2"]).to_numpy()
    halves = {}
    for name, sel in (("first_half", early), ("second_half", ~early)):
        if sel.sum() < 20:
            halves[name] = {"n": int(sel.sum()), "lo": None, "hi": None}
            continue
        lo, hi = cluster_bootstrap_rate(dis[sel], q["pc4"].to_numpy()[sel])
        halves[name] = {"n": int(sel.sum()),
                        "rate": round(float(dis[sel].mean()), 6),
                        "lo": lo, "hi": hi}
    r["split_half"] = halves
    h1, h2 = halves["first_half"], halves["second_half"]
    r["halves_overlap"] = bool(
        h1["lo"] is not None and h2["lo"] is not None
        and h1["lo"] <= h2["hi"] and h2["lo"] <= h1["hi"])
    fail = (r["self_pair_share"] > 0.001 or r["volgnummer_gaps"] != 0
            or r["any_retained_at_or_below_high_water"]
            or bool(mism) or not r["halves_overlap"])
    r["verdict"] = "OVERTURNED" if fail else "SURVIVES"
    return r


def main():
    out = {"attack": "A8", "claim": "K8", "seed": SEED,
           "structural_note": "CONTROL-TRUE as registered is the registered "
                              "window path, which is also the real "
                              "application; the true-side gate is therefore an "
                              "identity and carries no information"}
    js_t, pan_t, _ = run_build(False, "window")
    ct = checks(js_t, pan_t, "control_true_and_real")
    # --replay-all alone is a no-op on the registered window, which starts the
    # day after the pre-anchor file, so the control is run from 2026-06-30,
    # which is what re-includes the 8,906 pre-anchor records the register names
    js_f, pan_f, _ = run_build(True, "replayall", d_from="2026-06-30")
    cf = checks(js_f, pan_f, "control_false_replay_all_from_2026-06-30")
    out["control_false"] = cf
    out["control_true"] = ct
    out["control_false_verdict"] = cf["verdict"]
    out["control_true_verdict"] = ct["verdict"]
    out["attack_admissible"] = admissible(cf["verdict"], ct["verdict"])
    out["real"] = ct
    out["verdict"] = ct["verdict"] if out["attack_admissible"] else "INADMISSIBLE"
    print(dump("a08_replay", out))
    print("CF", cf["verdict"], "self", cf["self_pair_share"], "gaps",
          cf["volgnummer_gaps"], "belowHWM", cf["any_retained_at_or_below_high_water"],
          "mism", len(cf["ladder_mismatches"]))
    print("CT/REAL", ct["verdict"], "self", ct["self_pair_share"], "gaps",
          ct["volgnummer_gaps"], "mism", len(ct["ladder_mismatches"]),
          "overlap", ct["halves_overlap"], ct["split_half"])
    print("ADM", out["attack_admissible"], "VERDICT", out["verdict"])


if __name__ == "__main__":
    main()
