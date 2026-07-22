"""UK-22 (E2) 04 - THE G2 ATTACK on the headline statistic.

The headline (script 03) is the zombie capacity share: 15.52 per cent of the
691.37 GW on the GB transmission connection queue at 17 July 2026 is held by
entities whose latest Companies House filing shows negligible balance-sheet
substance. This script attacks it against the two most obvious confounds that a
referee reaches for, before any construction defence is written.

ATTACK 1 - THE SPECIAL-PURPOSE-VEHICLE CONFOUND.
  Claim: a dormant or micro-entity filing is the ordinary legal form of a
  project SPV owned by a well capitalised parent. The statistic would then
  measure corporate structure, not absence of capital.
  Measurement leg: carve group-affiliated thin capacity out of the numerator
  using three detectors of increasing generosity, and see what survives.
    strict   - registered office shared with a capitalised filer or with a
               group/subsidiary filer, under the UK-1a registered-office
               concentration filter (address holds <= 50 companies).
    primary  - strict, OR a name stem (first token, or first two tokens) shared
               with a capitalised filer where the stem is held by 2 to 500
               companies register-wide. Deliberately generous: it will flag
               unrelated companies that happen to share a place name, which
               errs in the critic's favour.
    maximal  - primary with the concentration filter switched OFF, so a company
               registered at a mass-registration hub counts as group-affiliated
               because some FTSE filer also uses that hub. Absurd on its face
               and reported only as a bound.
  Behavioural leg: if thin filings were merely the SPV legal form, thin entities
  would behave like capitalised ones in the queue. Queue-exit rates test that.

ATTACK 2 - THE INCORPORATION-AGE / FILING-LIFECYCLE CONFOUND.
  Claim: a company incorporated recently cannot yet have filed substantive
  accounts (first accounts fall due 21 months after incorporation), so the
  statistic measures how young the queue's entrants are, not their substance.
  Tests: restrict to developers old enough to have filed (age >= 3 and >= 5
  years at the snapshot date), and direct-standardise the 2026 age-band-specific
  thin shares to the developer-age composition of the February 2023 register,
  which predates the entry wave.

VERDICT RULE, fixed before the attacked values were computed and identical to
the rule used elsewhere in the programme: let H be the headline. The statistic
SURVIVES if the attacked value is at least (2/3)H, is WEAKENED if it lies in
[(1/3)H, (2/3)H), and is OVERTURNED if it falls below (1/3)H. The verdict is
taken on the PRIMARY variant of each attack, the one most favourable to the
critic short of absurdity.

Deterministic, no network. SEED=0.
"""
from __future__ import annotations

import json
import os

import numpy as np
import pandas as pd

from common import (AS_AT, PROC, RESULTS, SEED, cluster_bootstrap_share,
                    jprint, wilson)

out: dict = {"paper": "UK-22 (E2) The Zombie Queue", "stage": "G2 attack",
             "seed": SEED, "as_at": str(AS_AT.date())}

tec = pd.read_parquet(os.path.join(PROC, "queue_panel.parquet"))
cur = tec[tec.snapshot == "2026-07-17"].copy()
TOT_GW = float(cur.cap_mw.sum()) / 1000
THIN_GW = float(cur.loc[cur.thin, "cap_mw"].sum()) / 1000
H = THIN_GW / TOT_GW
print(f"Headline under attack H = {H * 100:.2f} per cent "
      f"({THIN_GW:.2f} GW of {TOT_GW:.2f} GW)")
print(f"Verdict thresholds: SURVIVES >= {H * 2 / 3 * 100:.2f}, "
      f"WEAKENED >= {H / 3 * 100:.2f}, OVERTURNED below that")
out["headline_under_attack"] = round(H, 5)
out["threshold_survives"] = round(H * 2 / 3, 5)
out["threshold_overturned"] = round(H / 3, 5)


def verdict(value: float) -> str:
    if value >= H * 2 / 3:
        return "SURVIVES"
    if value >= H / 3:
        return "WEAKENED"
    return "OVERTURNED"


# ===========================================================================
# ATTACK 1 - the SPV / parent-group confound
# ===========================================================================
jprint("ATTACK 1 - the special-purpose-vehicle confound")
thin = cur[cur.thin]
a1 = {}
for label, col in [("strict", "grp_addr"), ("primary", "grp_any"),
                   ("maximal", "grp_any_open")]:
    carved = float(thin.loc[thin[col], "cap_mw"].sum()) / 1000
    resid = THIN_GW - carved
    share = resid / TOT_GW
    v = verdict(share)
    a1[label] = {"detector": col,
                 "group_affiliated_projects": int(thin[col].sum()),
                 "group_affiliated_gw": round(carved, 5),
                 "residual_standalone_gw": round(resid, 5),
                 "residual_share": round(share, 5),
                 "ratio_to_headline": round(share / H, 4),
                 "verdict": v}
    print(f"  {label:8s} detector {col:14s}: group-affiliated "
          f"{carved:6.2f} GW ({int(thin[col].sum()):3d} projects), residual "
          f"{resid:6.2f} GW = {share * 100:5.2f} per cent of the register "
          f"({share / H:.2f} x H) -> {v}")

# Sensitivity of the strict detector to the concentration-filter threshold.
sens = {}
for k in [10, 20, 50, 100, 250, 1000]:
    small = cur["n_at_addr"].fillna(1e9) <= k
    big_ex = (cur["big_at_addr"].fillna(0) -
              cur["accounts_category"].isin(
                  {"FULL", "GROUP", "MEDIUM", "AUDITED ABRIDGED"}).astype(int))
    flag = small & ((big_ex >= 1) | (cur["group_at_addr"].fillna(0) >= 1))
    carved = float(cur.loc[cur.thin & flag, "cap_mw"].sum()) / 1000
    sens[k] = round((THIN_GW - carved) / TOT_GW, 5)
print("  Concentration-filter sensitivity (address detector only), residual share:")
print("   ", {f"<= {k}": f"{v * 100:.2f} pc" for k, v in sens.items()})
a1["addr_filter_sensitivity"] = sens

# Bootstrap interval on the primary attacked statistic.
flags_primary = (cur["thin"] & ~cur["grp_any"]).to_numpy(dtype=bool)
clus = cur["norm"].fillna("__UNMATCHED__" + cur["pid"]).to_numpy()
bm, blo, bhi = cluster_bootstrap_share(cur["cap_mw"].to_numpy(dtype=float),
                                       flags_primary, clus, 2000, SEED)
print(f"  Primary attacked statistic, developer-cluster bootstrap: mean "
      f"{bm * 100:.2f}, 95 per cent [{blo * 100:.2f}, {bhi * 100:.2f}]")
a1["primary_bootstrap"] = {"mean": round(bm, 5), "lo95": round(blo, 5),
                           "hi95": round(bhi, 5)}

# --- behavioural leg -------------------------------------------------------
# If a thin filing were only the SPV legal form of a capitalised parent, thin
# entities would not leave the queue more often than capitalised ones.
snaps = sorted(tec.snapshot.unique())
risk = []
for a, b in zip(snaps[:-1], snaps[1:]):
    A = tec[tec.snapshot == a].copy()
    B = set(tec.loc[tec.snapshot == b, "pid"])
    A["exit"] = ~A["pid"].isin(B)
    A["from_snap"], A["to_snap"] = a, b
    risk.append(A)
R = pd.concat(risk, ignore_index=True)
R["grp"] = np.where(~R.thin, "substantive",
                    np.where(R.grp_any, "thin, group-affiliated",
                             "thin, standalone"))
R.loc[~R.matched, "grp"] = "unmatched"
bt = R.groupby("grp").agg(at_risk=("exit", "size"), exits=("exit", "sum"),
                          gw_at_risk=("cap_mw", lambda s: s.sum() / 1000))
bt["exit_rate"] = bt.exits / bt.at_risk
bt["ci_lo"], bt["ci_hi"] = zip(*[wilson(int(e), int(n))
                                 for e, n in zip(bt.exits, bt.at_risk)])
print("\n  Behavioural leg: per-interval queue-exit rate by substance group")
print(bt.to_string(float_format=lambda x: f"{x:,.4f}"))
a1["behavioural"] = json.loads(bt.reset_index().to_json(orient="records"))
base = float(bt.loc["substantive", "exit_rate"])
for g in ["thin, standalone", "thin, group-affiliated"]:
    if g in bt.index:
        print(f"    {g}: {bt.loc[g, 'exit_rate'] / base:.2f} x the substantive "
              f"exit rate ({int(bt.loc[g, 'exits'])} exits on "
              f"{int(bt.loc[g, 'at_risk'])} at-risk project-intervals)")

# Two-proportion test, thin-standalone against substantive, plus the minimum
# detectable rate ratio at this sample size (reported whether or not the test
# rejects, so a null would come with its MDE).
from scipy import stats  # noqa: E402

k1 = int(bt.loc["thin, standalone", "exits"]); n1 = int(bt.loc["thin, standalone", "at_risk"])
k0 = int(bt.loc["substantive", "exits"]); n0 = int(bt.loc["substantive", "at_risk"])
ft = stats.fisher_exact([[k1, n1 - k1], [k0, n0 - k0]], alternative="two-sided")
p0 = k0 / n0
# MDE: smallest rate ratio detectable at alpha=0.05, power=0.80, given n1, n0
za, zb = 1.959963984540054, 0.8416212335729143
lo, hi = 1.0, 20.0
for _ in range(200):
    mid = (lo + hi) / 2
    p1 = min(p0 * mid, 0.999)
    pbar = (p1 * n1 + p0 * n0) / (n1 + n0)
    se0 = np.sqrt(pbar * (1 - pbar) * (1 / n1 + 1 / n0))
    se1 = np.sqrt(p1 * (1 - p1) / n1 + p0 * (1 - p0) / n0)
    if (abs(p1 - p0) - za * se0) / se1 >= zb:
        hi = mid
    else:
        lo = mid
mde_rr = hi
print(f"    Fisher exact, thin-standalone against substantive: "
      f"odds ratio {ft.statistic:.2f}, p = {ft.pvalue:.4g}")
print(f"    Minimum detectable rate ratio at this sample size "
      f"(alpha 0.05, power 0.80): {mde_rr:.2f}x")
a1["behavioural_test"] = {"thin_standalone_exits": k1, "thin_standalone_at_risk": n1,
                          "substantive_exits": k0, "substantive_at_risk": n0,
                          "odds_ratio": round(float(ft.statistic), 4),
                          "p_value": float(ft.pvalue),
                          "mde_rate_ratio_80pc_power": round(float(mde_rr), 3)}

# Conditional behavioural leg: the exit gradient must not be a proxy for the
# project being young or early-stage, so it is re-cut within age band and
# within project status.
R["age_band"] = R["age_yrs"].map(lambda a: "unknown" if pd.isna(a)
                                 else ("<3" if a < 3 else ("3-5" if a < 5 else "5+")))
cond = (R[R.grp.isin(["substantive", "thin, standalone"])]
        .groupby(["age_band", "grp"])
        .agg(at_risk=("exit", "size"), exits=("exit", "sum")))
cond["exit_rate"] = cond.exits / cond.at_risk
print("\n  Exit rate within age band (substantive against thin-standalone):")
print(cond.to_string(float_format=lambda x: f"{x:,.4f}"))
a1["behavioural_by_age"] = json.loads(cond.reset_index().to_json(orient="records"))

cond2 = (R[R.grp.isin(["substantive", "thin, standalone"])]
         .groupby(["status", "grp"])
         .agg(at_risk=("exit", "size"), exits=("exit", "sum")))
cond2["exit_rate"] = cond2.exits / cond2.at_risk
print("\n  Exit rate within project status (substantive against thin-standalone):")
print(cond2.to_string(float_format=lambda x: f"{x:,.4f}"))
a1["behavioural_by_status"] = json.loads(cond2.reset_index().to_json(orient="records"))

out["attack_1_spv"] = a1

# ===========================================================================
# ATTACK 2 - the incorporation-age / filing-lifecycle confound
# ===========================================================================
jprint("ATTACK 2 - the incorporation-age / filing-lifecycle confound")
a2 = {}
matched = cur[cur.matched].copy()
print(f"  Mean developer age, thin {matched.loc[matched.thin, 'age_yrs'].mean():.2f} "
      f"years against substantive "
      f"{matched.loc[~matched.thin, 'age_yrs'].mean():.2f} years "
      f"(capacity-unweighted, project level)")
a2["mean_age_thin"] = round(float(matched.loc[matched.thin, "age_yrs"].mean()), 3)
a2["mean_age_substantive"] = round(float(matched.loc[~matched.thin, "age_yrs"].mean()), 3)

for cut in [3.0, 5.0]:
    sub = matched[matched.age_yrs >= cut]
    tot = float(sub.cap_mw.sum()) / 1000
    th = float(sub.loc[sub.thin, "cap_mw"].sum()) / 1000
    share = th / tot
    v = verdict(share)
    a2[f"age_ge_{int(cut)}"] = {
        "projects": int(len(sub)), "gw": round(tot, 5), "thin_gw": round(th, 5),
        "share": round(share, 5), "ratio_to_headline": round(share / H, 4),
        "verdict": v}
    print(f"  Restricted to developers incorporated >= {cut:.0f} years before "
          f"the snapshot: {tot:6.2f} GW, thin {th:6.2f} GW = "
          f"{share * 100:5.2f} per cent ({share / H:.2f} x H) -> {v}")

# Direct standardisation to the February 2023 register's developer-age
# composition (that snapshot predates the entry wave the confound points at).
BANDS = [(-np.inf, 2), (2, 3), (3, 5), (5, 10), (10, np.inf)]
LBL = ["<2", "2-3", "3-5", "5-10", "10+"]


def band(a: float) -> str:
    if pd.isna(a):
        return "unknown"
    for (lo, hi), l in zip(BANDS, LBL):
        if lo <= a < hi:
            return l
    return "unknown"


cur["age_band"] = cur["age_yrs"].map(band)
ref = tec[tec.snapshot == "2023-02-14"].copy()
# The confound is about the filing lifecycle, which depends on how old a company
# was WHEN OBSERVED, so the reference weights use age at the 2023 snapshot date,
# not age today. Unmatched capacity has no age and is excluded from both the
# weights and the rates, with the weights renormalised; leaving it in as a
# zero-thin band would deflate the standardised share purely because the 2023
# register had a worse Companies House match rate.
ref["age_at_snap"] = ((pd.Timestamp("2023-02-14") - ref["incorporation_date"])
                      .dt.days / 365.25)
ref["age_band"] = ref["age_at_snap"].map(band)
w_ref = ref[ref.matched].groupby("age_band")["cap_mw"].sum().reindex(LBL).fillna(0.0)
w_ref = w_ref / w_ref.sum()
cur_m = cur[cur.matched]
den = cur_m.groupby("age_band")["cap_mw"].sum().reindex(LBL)
num = cur_m[cur_m.thin].groupby("age_band")["cap_mw"].sum().reindex(LBL).fillna(0.0)
rates = num / den
std_share = float((rates.fillna(0.0) * w_ref).sum())
tab = pd.DataFrame({"weight_2023": w_ref, "thin_share_2026": rates,
                    "gw_2026": den / 1000})
print("\n  Age-band decomposition and direct standardisation:")
print(tab.to_string(float_format=lambda x: f"{x:,.4f}"))
print(f"  Age-standardised zombie share (2023 age composition applied to 2026 "
      f"band-specific shares): {std_share * 100:.2f} per cent "
      f"({std_share / H:.2f} x H) -> {verdict(std_share)}")
a2["standardised_to_2023_age_composition"] = {
    "share": round(std_share, 5), "ratio_to_headline": round(std_share / H, 4),
    "verdict": verdict(std_share),
    "bands": json.loads(tab.reset_index().to_json(orient="records"))}

# The 2023 register's own zombie share, measured the same way, as a check that
# the phenomenon is not new-entrant-only.
ref_share = float(ref.loc[ref.thin, "cap_mw"].sum() / ref.cap_mw.sum())
print(f"  For reference, the February 2023 register's own zombie share, same "
      f"measurement: {ref_share * 100:.2f} per cent "
      f"({ref.loc[ref.thin, 'cap_mw'].sum() / 1000:.2f} GW of "
      f"{ref.cap_mw.sum() / 1000:.2f} GW)")
a2["feb2023_register_share"] = round(ref_share, 5)
out["attack_2_age"] = a2

# ===========================================================================
# BOTH ATTACKS AT ONCE
# ===========================================================================
jprint("BOTH ATTACKS APPLIED JOINTLY")
joint = matched[(matched.age_yrs >= 3.0)]
jt = float(joint.cap_mw.sum()) / 1000
jth = float(joint.loc[joint.thin & ~joint.grp_any, "cap_mw"].sum()) / 1000
jshare = jth / jt
print(f"  Developers >= 3 years old AND no traceable capitalised affiliate: "
      f"{jth:.2f} GW of {jt:.2f} GW = {jshare * 100:.2f} per cent "
      f"({jshare / H:.2f} x H) -> {verdict(jshare)}")
out["joint_attack"] = {"gw": round(jt, 5), "thin_standalone_gw": round(jth, 5),
                       "share": round(jshare, 5),
                       "ratio_to_headline": round(jshare / H, 4),
                       "verdict": verdict(jshare)}

# ===========================================================================
# OVERALL G2 OUTCOME
# ===========================================================================
v1 = a1["primary"]["verdict"]
v2 = a2["age_ge_3"]["verdict"]
order = {"SURVIVES": 0, "WEAKENED": 1, "OVERTURNED": 2}
overall = max([v1, v2], key=lambda v: order[v])
jprint("G2 OUTCOME")
print(f"  Attack 1 (SPV confound, primary detector) : {v1} "
      f"({a1['primary']['residual_share'] * 100:.2f} per cent)")
print(f"  Attack 2 (age confound, age >= 3 years)   : {v2} "
      f"({a2['age_ge_3']['share'] * 100:.2f} per cent)")
print(f"  OVERALL                                   : {overall}")
out["attack_1_verdict"] = v1
out["attack_2_verdict"] = v2
out["overall_verdict"] = overall

with open(os.path.join(RESULTS, "attack.json"), "w") as f:
    json.dump(out, f, indent=2)
print(f"\nWrote {os.path.join(RESULTS, 'attack.json')}")
