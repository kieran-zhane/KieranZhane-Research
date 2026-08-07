#!/usr/bin/env python3
"""Assemble results/v2_a9.json from the sweep that was killed before it wrote.

`a9_threshold_sweep.py` ran both controls and every real grid point to N = 150
and was killed by the OS on the next point. Its per-point output is in
`a9.log`, printed as each point landed; the three points it never reached are in
`a9_tail.jsonl` from `a9_tail.py`. Nothing here is recomputed and nothing is
rounded further: the log lines are the run's own printed values, and the verdict
is `a9_threshold_sweep.verdict` applied unchanged to the assembled rows.

Provenance is written into the artefact. The log carries n, events, band A odds
ratio, band A clustered p and band F odds ratio per point, which is every
quantity the registered falsification condition reads; band G and the iid column
were printed only for the tail points and are absent for the rest, and the
artefact says so rather than implying they were computed and dropped.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _v2common import RESULTS, dump  # noqa: E402
from a9_threshold_sweep import COARSE, CTL_TO, DENSE_TO, TAIL_TARGETS, verdict  # noqa: E402

HERE = Path(__file__).resolve().parent
LINE = re.compile(
    r"\[(FALSE|TRUE|REAL)\]\s+N=(\d+)\s+n=\s*([\d,]+)\s+ev=\s*(\d+)\s+"
    r"A_OR=([\d.eE+-]+)\s+A_p=([\d.eE+-]+)\s+F_OR=([\d.eE+-]+)")


def parse_log() -> dict[str, list[dict]]:
    arms: dict[str, list[dict]] = {"FALSE": [], "TRUE": [], "REAL": []}
    for ln in (HERE / "a9.log").read_text().splitlines():
        m = LINE.search(ln)
        if not m:
            continue
        tag, n, nn, ev, a_or, a_p, f_or = m.groups()
        arms[tag].append({"N": int(n), "n": int(nn.replace(",", "")),
                          "events": int(ev), "band_A_or": float(a_or),
                          "band_A_p_clustered": float(a_p),
                          "band_F_or": float(f_or), "source": "a9.log"})
    return arms


def main() -> None:
    arms = parse_log()
    tail = [json.loads(x) for x in
            (HERE / "a9_tail.jsonl").read_text().splitlines() if x.strip()]
    have = {r["N"] for r in arms["REAL"]}
    for r in tail:
        if r["N"] not in have:
            r["source"] = "a9_tail.jsonl"
            arms["REAL"].append(r)
    arms["REAL"].sort(key=lambda r: r["N"])

    cf_v, ct_v, rv = (verdict(arms["FALSE"]), verdict(arms["TRUE"]),
                      verdict(arms["REAL"]))
    n_sig_cf = sum(1 for r in arms["FALSE"] if r["band_A_p_clustered"] <= 0.05)
    out = {
        "attack": "A9", "claim": "C6",
        "provenance": (
            "the sweep process was killed by the OS after N=150 and before it wrote "
            "its own artefact; rows to N=150 are its printed output in a9.log, the "
            "three remaining grid points are a9_tail.jsonl, and the verdict is the "
            "sweep's own verdict() applied to the assembled rows"),
        "columns_available": (
            "N, n, events, band A odds ratio, band A clustered p, band F odds ratio "
            "for every point; band G and the iid p only for the three tail points"),
        "grid_real_points": len(arms["REAL"]),
        "deviation": (f"COMPUTE BOUND. Registered grid: every integer 1-100 plus the "
                      f"realised values above 100. Run: every integer 1-{DENSE_TO}, then "
                      f"{COARSE}, then the realised values nearest {TAIL_TARGETS} plus "
                      f"the maximum (the no-filter case). Controls run 1-{CTL_TO}. Every "
                      f"integer in the adjudicated region is run."),
        "control_false": {"verdict": cf_v, "rows": arms["FALSE"],
                          "n_N_with_band_A_significant": n_sig_cf,
                          "required": "OVERTURNED, band A not significant at any N",
                          "passes": bool(cf_v["verdict"] == "OVERTURNED"
                                         and n_sig_cf == 0)},
        "control_true": {"verdict": ct_v, "rows": arms["TRUE"],
                         "required": "SURVIVES, no N<=5 losing significance",
                         "passes": bool(ct_v["verdict"] == "SURVIVES")},
    }
    out["admissible"] = bool(out["control_false"]["passes"]
                             and out["control_true"]["passes"])
    out["real"] = ({"rows": arms["REAL"], **rv} if out["admissible"]
                   else {"skipped": "attack inadmissible; claim C6 UNTESTED by A9"})
    dump(out, RESULTS / "v2_a9.json")
    print("control FALSE", cf_v["verdict"], f"sig at {n_sig_cf}/{len(arms['FALSE'])}")
    print("control TRUE ", ct_v["verdict"])
    print("REAL         ", rv["verdict"], json.dumps(
        {k: v for k, v in rv.items() if k != "verdict"}))


if __name__ == "__main__":
    main()
