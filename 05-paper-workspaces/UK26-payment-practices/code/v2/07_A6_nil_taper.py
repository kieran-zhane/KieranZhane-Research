"""A6. The nil-taper claim carries no contrast.

Registered in attacks/ATTACK-REGISTER-V2.md Part 3 A6.
"""

import json
import sys
from pathlib import Path

import numpy as np

WS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(WS / "code"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import newcombe_diff, wilson                      # noqa: E402
from prep import load_prep                                    # noqa: E402
from cells import corporate_groups, dedup_rows, event_rows    # noqa: E402

prep = load_prep()
groups, evd, _ = corporate_groups(prep)
panel = prep.panel

# last filed report by (end, filing) order, with its nil flag, per firm
allr = panel.copy()
allr["code"] = allr["num_norm"].map(prep.codes)
allr = allr.dropna(subset=["code"])
allr["code"] = allr["code"].astype(np.int64)
allr = allr.sort_values(["code", "end", "filing"], kind="mergesort")
A_code = allr["code"].to_numpy()
A_filing = (allr["filing"].values.astype("datetime64[D]").astype(np.int64))
A_nil = allr["nil"].to_numpy()


def nil_last_at(cutoff_day):
    sel = A_filing <= cutoff_day
    code = A_code[sel]
    out = np.full(prep.nfirm, np.nan)
    if len(code) == 0:
        return out
    ends = np.r_[np.flatnonzero(code[1:] != code[:-1]), len(code) - 1]
    out[code[ends]] = A_nil[sel][ends].astype(float)
    return out


def prob_zero(p, n):
    return float((1.0 - p) ** n)


def leg(validity, dedup, tag):
    sc, blk = {}, {}
    base = dict(metric="avg_days", cutoff="last_filing", demeaned=False,
                pool="poolC_repaired", validity=validity, dedup="entity",
                matching="cohort_sector", activity="all")
    rows = dedup_rows(event_rows(prep, base, sc, blk),
                      {**base, "dedup": dedup}, groups, evd)
    keep = {r["num_norm"] for r in rows}
    k_f = n_f = 0
    ctl_rates, ctl_k, ctl_n = [], 0, 0
    poolmask = prep.pool["poolC_repaired"]
    for ev in prep.events:
        if ev["num_norm"] not in keep:
            continue
        v = ev["variant"][validity]
        cutoff = v["L_day"]
        nl_event = nil_last_at(ev["event_day"] - 1)   # failed: filing < event
        nl_cut = nil_last_at(cutoff)                  # controls: filing <= L
        if not np.isnan(nl_event[ev["code"]]):
            n_f += 1
            k_f += int(nl_event[ev["code"]] > 0)
        b = blk[(validity, "last_filing", ev["num_norm"])]
        idx = b["idx"][poolmask[b["idx"]]]
        if ev["sic"] is not None:
            s = idx[prep.sic[idx] == ev["sic"]]
            if len(s) >= 5:
                idx = s
        vals = nl_cut[idx]
        vals = vals[~np.isnan(vals)]
        if len(vals) == 0:
            continue
        ctl_rates.append(float(vals.mean()))
        ctl_k += int(vals.sum())
        ctl_n += len(vals)
    mean_rate = float(np.mean(ctl_rates))
    pooled_rate = ctl_k / ctl_n
    pz_mean = prob_zero(mean_rate, n_f)
    pz_pooled = prob_zero(pooled_rate, n_f)
    pz_pb = float(np.prod([1 - r for r in ctl_rates]))
    d, lo, hi = newcombe_diff(k_f, n_f, ctl_k, ctl_n)
    out = {"tag": tag, "k_failed": k_f, "n_failed": n_f,
           "failed_wilson": list(wilson(k_f, n_f)),
           "control_mean_rate": mean_rate, "control_pooled_rate": pooled_rate,
           "control_pooled_k_n": [ctl_k, ctl_n],
           "p_zero_under_mean_rate": pz_mean,
           "p_zero_under_pooled_rate": pz_pooled,
           "p_zero_poisson_binomial": pz_pb,
           "newcombe_diff_vs_pooled": [d, lo, hi],
           "control_rate_needed_for_p_below_0.05":
               float(1 - 0.05 ** (1 / n_f))}
    print(f"  [{tag}] failed nil-last {k_f}/{n_f}; control mean "
          f"{mean_rate:.4f} pooled {pooled_rate:.4f}; P(0 of {n_f}) = "
          f"{pz_mean:.3f} (mean rate), {pz_pooled:.3f} (pooled), "
          f"{pz_pb:.3f} (Poisson binomial); Newcombe {d:+.4f} "
          f"({lo:+.4f} to {hi:+.4f})")
    return out


print("=" * 70)
print("A6 positive controls")
print("=" * 70)
pz_over = prob_zero(0.011, 55)
ctrl_over = pz_over > 0.05
print(f"  OVERTURNED control (control rate 0.011, failed 11 of 55): "
      f"P(0 of 55) = {pz_over:.3f} > 0.05 -> {ctrl_over}")
pz_surv = prob_zero(0.15, 55)
ctrl_surv = pz_surv <= 0.05
print(f"  SURVIVES control (control rate 0.15, failed 0 of 55): "
      f"P(0 of 55) = {pz_surv:.5f} <= 0.05 -> {ctrl_surv}")
ADMISSIBLE = ctrl_over and ctrl_surv
print(f"A6 admissible: {ADMISSIBLE}")

print()
print("=" * 70)
print("A6 the run as registered")
print("=" * 70)
legs = [leg("presence", "entity", "primary (field presence)"),
        leg("strict", "entity", "strict non-nil validity"),
        leg("presence", "group_first", "group de-duplicated")]
primary = legs[0]
fire = primary["p_zero_under_mean_rate"] > 0.05
verdict = "OVERTURNED" if fire else "SURVIVES"
print()
print(f"A6 P(0 of {primary['n_failed']} | matched-control rate) = "
      f"{primary['p_zero_under_mean_rate']:.3f} (> 0.05 -> {fire})")
print(f"A6 the control nil-last rate would have to exceed "
      f"{primary['control_rate_needed_for_p_below_0.05']:.4f} for zero to be "
      f"surprising")
print(f"A6 VERDICT: {verdict}")

json.dump({"admissible": ADMISSIBLE,
           "controls": {"overturned_p_zero": pz_over,
                        "survives_p_zero": pz_surv},
           "legs": legs, "verdict": verdict,
           "falsification_fired": {"p_zero_above_0.05": bool(fire)}},
          open(Path(__file__).resolve().parent / "_a6.json", "w"),
          indent=2, default=str)
