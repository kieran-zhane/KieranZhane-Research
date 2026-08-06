"""A7. Is the control rate the right comparator? Size and age are unmatched.

Registered in attacks/ATTACK-REGISTER-V2.md Part 3 A7.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

WS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(WS / "code"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import COHORT_DAYS, MIN_CONTROLS, SEED            # noqa: E402
from prep import load_prep                                    # noqa: E402
from cells import corporate_groups                            # noqa: E402
from silence import SilenceCache, _dedup, _stats              # noqa: E402

DUTY, WINDOW = 550, 365
prep = load_prep()
groups, evd, _ = corporate_groups(prep)
cache = SilenceCache(prep, shifts=(0,))

reg = pd.read_parquet(WS.parent / "_shared-infrastructure" / "data" /
                      "processed" / "companies_basic.parquet",
                      columns=["company_number", "accounts_category",
                               "incorporation_date"]).drop_duplicates(
    "company_number")
f = prep.firms.merge(reg, left_on="num_norm", right_on="company_number",
                     how="left")
acct = f["accounts_category"].fillna("__NA__").to_numpy()
inc = pd.to_datetime(f["incorporation_date"], errors="coerce")
decade = np.where(inc.notna(), (inc.dt.year // 10 * 10).fillna(-1), -1)
has_reg = (f["accounts_category"].notna() & inc.notna()).to_numpy()
poolmask = prep.pool["poolC_repaired"]
print(f"register cover for size and age: {has_reg.mean():.3f} of reporters")


def rows_for(extra_match, silent_vec=None, restrict=None):
    out, dropped = [], []
    for ev in prep.events:
        d = cache.get(0, 0, ev["num_norm"])
        t = d["t"]
        if (ev["event_day"] - ev["first_filing_day"]) < DUTY:
            continue
        if not has_reg[ev["code"]]:
            dropped.append(ev["num_norm"])
            continue
        if restrict is not None and ev["num_norm"] not in restrict:
            continue
        cand = (poolmask & d["cohort"] & (prep.first_filing_day <= t - DUTY)
                & ~prep.failed_mask & has_reg)
        if ev["sic"] is not None:
            cs = cand & (prep.sic == ev["sic"])
            if int(cs.sum()) >= MIN_CONTROLS:
                cand = cs
        if extra_match:
            cand = (cand & (acct == acct[ev["code"]])
                    & (decade == decade[ev["code"]]))
        idx = np.flatnonzero(cand)
        if len(idx) < MIN_CONTROLS:
            dropped.append(ev["num_norm"])
            continue
        if silent_vec is None:
            fs = bool(d["gap"][ev["code"]] > WINDOW)
            cs_ = d["gap"][idx] > WINDOW
        else:
            fs = bool(silent_vec[ev["code"]])
            cs_ = silent_vec[idx]
        out.append({"num_norm": ev["num_norm"], "failed_silent": fs,
                    "n_controls": int(len(idx)),
                    "control_silent_share": float(cs_.mean())})
    return out, dropped


CELL = {"dedup": "group_first"}


def arms(silent_vec=None):
    """Both arms on the identical event set (the set the matched arm keeps)."""
    m_rows, dropped = rows_for(True, silent_vec=silent_vec)
    m_rows = _dedup(m_rows, CELL, groups, evd)
    keep = {r["num_norm"] for r in m_rows}
    u_rows, _ = rows_for(False, silent_vec=silent_vec, restrict=keep)
    u_rows = [r for r in u_rows if r["num_norm"] in keep]
    return _stats(u_rows), _stats(m_rows), dropped


# ---------------------------------------------------------- positive controls
print()
print("=" * 70)
print("A7 positive controls")
print("=" * 70)
obs_u, obs_m, dropped = arms()
m_obs = obs_u["control_pooled"]
s_obs = obs_u["share"]

# size world: silence depends only on accounts_category, calibrated so the
# marginal matches and failed firms inherit an elevated raw rate by size mix
# calibrated on the population the attack actually uses (register-matched
# firms), with k solved by bisection so the control marginal is exactly the
# observed one even where the 0.95 cap binds, and alpha the smallest value on
# a fixed grid whose implied failed raw mean reaches the observed share.
ev_codes = np.array([e["code"] for e in prep.events])
ev_codes = ev_codes[has_reg[ev_codes]]
cats = sorted(set(acct))
ctl_idx = np.flatnonzero(poolmask & has_reg)
g = np.array([(acct[ctl_idx] == c).mean() for c in cats])
fsh = np.array([(acct[ev_codes] == c).mean() for c in cats])


def calibrate(alpha):
    w = ((fsh + 1e-3) / (g + 1e-3)) ** alpha
    wmap = dict(zip(cats, w))
    wc = np.array([wmap[c] for c in acct])
    lo, hi = 0.0, 1e6
    for _ in range(200):
        k = (lo + hi) / 2
        if np.clip(k * wc, 0, 0.95)[ctl_idx].mean() < m_obs:
            lo = k
        else:
            hi = k
    p = np.clip(hi * wc, 0, 0.95)
    return p, float(p[ev_codes].mean()), float(p[ctl_idx].mean())


best = None
for alpha in np.arange(0.0, 8.01, 0.05):
    p, fm, cm = calibrate(alpha)
    if best is None:
        best = (alpha, fm, cm, p)
    if fm >= s_obs:
        best = (alpha, fm, cm, p)
        break
alpha, fm, cm, p_size = best
print(f"  size world: alpha {alpha:.2f}, control marginal {cm:.3f} "
      f"(observed {m_obs:.3f}), failed raw mean {fm:.3f} "
      f"(observed {s_obs:.3f})")
rng = np.random.default_rng(SEED)
sv_size = rng.random(prep.nfirm) < p_size
u_size, m_size, _ = arms(silent_vec=sv_size)
ctrl_over = ((m_size["risk_ratio_vs_pooled"] < 1.30
              or (m_size["newcombe_diff_vs_pooled"][1] <= 0
                  <= m_size["newcombe_diff_vs_pooled"][2])
              or m_size["simulation_p_one_sided"] > 0.05)
             and u_size["risk_ratio_vs_pooled"] > 1.60)
print(f"  size world: unmatched RR {u_size['risk_ratio_vs_pooled']:.3f}, "
      f"matched RR {m_size['risk_ratio_vs_pooled']:.3f}, matched sim p "
      f"{m_size['simulation_p_one_sided']:.4f} -> OVERTURNED = {ctrl_over}")

rng2 = np.random.default_rng(SEED)
p_fail = np.where(prep.failed_mask, 0.51, 0.27)
sv_fail = rng2.random(prep.nfirm) < p_fail
u_fail, m_fail, _ = arms(silent_vec=sv_fail)
ctrl_surv = (m_fail["risk_ratio_vs_pooled"]
             >= 0.90 * u_fail["risk_ratio_vs_pooled"]
             and m_fail["simulation_p_one_sided"] < 0.01)
print(f"  failure world: unmatched RR {u_fail['risk_ratio_vs_pooled']:.3f}, "
      f"matched RR {m_fail['risk_ratio_vs_pooled']:.3f}, matched sim p "
      f"{m_fail['simulation_p_one_sided']:.4f} -> SURVIVES = {ctrl_surv}")
ADMISSIBLE = ctrl_over and ctrl_surv
print(f"A7 admissible: {ADMISSIBLE}")

# constructibility diagnostic: can ANY calibration of a pure-size world reach
# the unmatched ratio the falsification condition requires?
constructibility = []
for a in (1.25, 2.0, 3.0, 4.0, 6.0, 8.0):
    p_a, fm_a, cm_a = calibrate(a)
    sv_a = np.random.default_rng(SEED).random(prep.nfirm) < p_a
    ua, ma, _ = arms(silent_vec=sv_a)
    constructibility.append({"alpha": a, "design_ratio": fm_a / cm_a,
                             "unmatched_rr": ua["risk_ratio_vs_pooled"],
                             "matched_rr": ma["risk_ratio_vs_pooled"]})
    print(f"    alpha {a:4.2f}: design {fm_a / cm_a:.3f}, realised unmatched "
          f"RR {ua['risk_ratio_vs_pooled']:.3f}, matched RR "
          f"{ma['risk_ratio_vs_pooled']:.3f}")
print(f"  maximum realised unmatched RR attainable in a pure-size world: "
      f"{max(c['unmatched_rr'] for c in constructibility):.3f} "
      f"(condition requires > 1.60)")

# ------------------------------------------------------------------- the run
print()
print("=" * 70)
print("A7 the run as registered")
print("=" * 70)
print(f"  restricted event set: {obs_m['n']} groups "
      f"({len(set(dropped))} dropped for want of a register match or "
      f"controls)")
for tag, st in (("unmatched (cohort and sector)", obs_u),
                ("size and age matched", obs_m)):
    print(f"  {tag}: {st['k']}/{st['n']} = {st['share']:.3f} against pooled "
          f"{st['control_pooled']:.3f}, RR {st['risk_ratio_vs_pooled']:.3f}, "
          f"Newcombe {st['newcombe_diff_vs_pooled'][0]:+.3f} "
          f"({st['newcombe_diff_vs_pooled'][1]:+.3f} to "
          f"{st['newcombe_diff_vs_pooled'][2]:+.3f}), sim p "
          f"{st['simulation_p_one_sided']:.4f}")
ratio = obs_m["risk_ratio_vs_pooled"] / obs_u["risk_ratio_vs_pooled"]
print(f"  matched / unmatched ratio of ratios: {ratio:.3f}")

fire_over = ((obs_m["risk_ratio_vs_pooled"] < 1.30
              or (obs_m["newcombe_diff_vs_pooled"][1] <= 0
                  <= obs_m["newcombe_diff_vs_pooled"][2])
              or obs_m["simulation_p_one_sided"] > 0.05)
             and obs_u["risk_ratio_vs_pooled"] > 1.60)
fire_weak = ratio < 0.75
certified = ratio >= 0.90 and obs_m["simulation_p_one_sided"] < 0.01
verdict = ("OVERTURNED" if fire_over else
           ("WEAKENED" if fire_weak else
            ("SURVIVES" if certified else "WEAKENED")))
print()
print(f"A7 VERDICT: {verdict}")

json.dump({"admissible": ADMISSIBLE,
           "controls": {"size_world": {"unmatched": u_size, "matched": m_size,
                                       "alpha": float(alpha)},
                        "failure_world": {"unmatched": u_fail,
                                          "matched": m_fail},
                        "overturned_passes": bool(ctrl_over),
                        "survives_passes": bool(ctrl_surv),
                        "constructibility": constructibility},
           "unmatched": obs_u, "matched": obs_m,
           "n_dropped": len(set(dropped)),
           "ratio_of_ratios": float(ratio), "verdict": verdict},
          open(Path(__file__).resolve().parent / "_a7.json", "w"),
          indent=2, default=str)
