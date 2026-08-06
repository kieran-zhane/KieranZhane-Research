"""A8. Is the event set selectively detected by notice text?

Registered in attacks/ATTACK-REGISTER-V2.md Part 3 A8.
"""

import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

WS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(WS / "code"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (COHORT_DAYS, MIN_CONTROLS, SEED, newcombe_diff,   # noqa: E402
                    norm_number, wilson)
from prep import load_prep                                    # noqa: E402
from cells import corporate_groups                            # noqa: E402
from silence import _dedup, _stats                            # noqa: E402

DUTY, WINDOW = 550, 365
SUFFIXES = [
    "PUBLIC LIMITED COMPANY", "LIMITED LIABILITY PARTNERSHIP",
    "COMPANY LIMITED", "LIMITED", "LTD", "PLC", "LLP", "L L P",
    "CYFYNGEDIG", "CYF", "AND COMPANY", "CO",
]
MULTI = " and other companies"

prep = load_prep()
gaz = pd.read_parquet(WS.parent / "_shared-infrastructure" / "data" /
                      "processed" / "gazette_events_sample.parquet")
gaz["d"] = pd.to_datetime(gaz["published_date"], errors="coerce")
BOUND = gaz["event_type"].isin(["administrator_appointment", "winding_up_order"])
bounded = gaz[BOUND].copy()
print(f"bounded notices: {len(bounded)} "
      f"({int((bounded['event_type'] == 'administrator_appointment').sum())} "
      f"administrations, "
      f"{int((bounded['event_type'] == 'winding_up_order').sum())} winding-up)")


def normalise(s):
    s = str(s).upper()
    s = re.sub(r"\s+AND OTHER COMPANIES\s*$", " ", s, flags=re.I)
    s = re.sub(r"[^A-Z0-9 ]+", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    for suf in SUFFIXES:
        if s.endswith(" " + suf):
            s = s[: -(len(suf) + 1)].strip()
    return re.sub(r"\s+", " ", s).strip()


ppr_norm = {}
for n, nm in zip(prep.firms["num_norm"], prep.firms["name"]):
    ppr_norm.setdefault(normalise(nm), []).append(n)
unique_ppr = {k: v[0] for k, v in ppr_norm.items() if len(v) == 1}
print(f"PPR reporters with a unique normalised name: {len(unique_ppr)} "
      f"of {prep.nfirm}")


# ------------------------------------------------------- detection mechanism
def phrase_leg(df):
    has = df["company_number"].notna()
    ph = df["company_name"].str.contains(MULTI, case=False, na=False)
    k1, n1 = int(ph[has].sum()), int(has.sum())
    k0, n0 = int(ph[~has].sum()), int((~has).sum())
    d, lo, hi = newcombe_diff(k1, n1, k0, n0)
    return {"with_number": [k1, n1, k1 / n1], "without_number": [k0, n0, k0 / n0],
            "diff": d, "ci": [lo, hi],
            "abs_diff_gt_0.02_and_excludes_0":
                bool(abs(d) > 0.02 and not (lo <= 0 <= hi))}


# ------------------------------------------------- silence on an event set
def build_events(failed_nums, extra_event_day=None):
    evs = []
    for ev in prep.events:
        if ev["num_norm"] in failed_nums:
            evs.append(ev)
    for num, day in (extra_event_day or {}).items():
        # extra_event_day never contains a detected event, so no double count;
        # a reporter blanked in a control world is still in prep.failed_mask
        # and must be re-added here.
        code = prep.codes.get(num)
        if code is None or num in failed_nums:
            continue
        evs.append({"num_norm": num, "code": code,
                    "name": prep.firms["name"].iloc[code],
                    "event_day": int(day), "event_type": "recovered",
                    "sic": (prep.sic[code] if isinstance(prep.sic[code], str)
                            else None),
                    "first_filing_day": int(prep.first_filing_day[code]),
                    "first_end_day": int(prep.first_end_day[code]),
                    "variant": {}})
    return evs


def group_silence(events, poolmask):
    groups, evd, _ = corporate_groups(prep, events=events)
    rows = []
    for ev in events:
        t = ev["event_day"]
        if (t - ev["first_filing_day"]) < DUTY:
            continue
        day, ok = prep.last_filing_day_before(t)
        gap = np.where(ok, t - day, 10 ** 9)
        cohort = np.abs(prep.first_end_day - ev["first_end_day"]) <= COHORT_DAYS
        cand = (poolmask & cohort & (prep.first_filing_day <= t - DUTY))
        if ev["sic"] is not None:
            cs = cand & (prep.sic == ev["sic"])
            if int(cs.sum()) >= MIN_CONTROLS:
                cand = cs
        idx = np.flatnonzero(cand)
        if len(idx) == 0:
            continue
        rows.append({"num_norm": ev["num_norm"],
                     "failed_silent": bool(gap[ev["code"]] > WINDOW),
                     "n_controls": int(len(idx)),
                     "control_silent_share": float((gap[idx] > WINDOW).mean())})
    ded = _dedup(rows, {"dedup": "group_first"}, groups, evd)
    return _stats(ded), rows


def recovery_leg(df, poolmask, detected_nums, tag):
    """Exact normalised-name recovery from notices with no extracted number."""
    nn = df[df["company_number"].isna()].copy()
    nn["norm"] = nn["company_name"].map(normalise)
    nn["match"] = nn["norm"].map(unique_ppr)
    hit = nn[nn["match"].notna()]
    rec = {}
    for num, day in zip(hit["match"], hit["d"]):
        code = prep.codes[num]
        if prep.failed_mask[code] and num in detected_nums:
            continue
        d = int(np.datetime64(day, "D").astype(int))
        if d > prep.first_filing_day[code]:
            rec[num] = min(rec.get(num, d), d)
    rec = {k: v for k, v in rec.items() if k not in detected_nums}
    pool2 = poolmask.copy()
    for num in rec:
        pool2[prep.codes[num]] = False
    base_stat, base_rows = group_silence(build_events(detected_nums), poolmask)
    aug_stat, aug_rows = group_silence(
        build_events(detected_nums, extra_event_day=rec), pool2)
    det_sil = [r["failed_silent"] for r in base_rows]
    rec_sil = [r["failed_silent"] for r in aug_rows
               if r["num_norm"] in rec]
    if rec_sil and det_sil:
        d, lo, hi = newcombe_diff(sum(rec_sil), len(rec_sil),
                                  sum(det_sil), len(det_sil))
    else:
        d, lo, hi = float("nan"), float("nan"), float("nan")
    out = {"tag": tag, "notices_without_number": len(nn),
           "exact_name_matches": len(hit),
           "recovered_reporters": len(rec),
           "recovered_in_control_pool": int(sum(poolmask[prep.codes[n]]
                                                for n in rec)),
           "detected_silence": [int(sum(det_sil)), len(det_sil)],
           "recovered_silence": [int(sum(rec_sil)), len(rec_sil)],
           "silence_share_diff": d, "silence_share_diff_ci": [lo, hi],
           "base": {k: base_stat[k] for k in
                    ["k", "n", "share", "control_pooled",
                     "risk_ratio_vs_pooled", "newcombe_diff_vs_pooled",
                     "simulation_p_one_sided"]},
           "augmented": {k: aug_stat[k] for k in
                         ["k", "n", "share", "control_pooled",
                          "risk_ratio_vs_pooled", "newcombe_diff_vs_pooled",
                          "simulation_p_one_sided"]}}
    nc = aug_stat["newcombe_diff_vs_pooled"]
    out["fires_overturned"] = bool(aug_stat["risk_ratio_vs_pooled"] < 1.30
                                   or (nc[1] <= 0 <= nc[2]))
    out["fires_weakened"] = bool(rec_sil and abs(d) > 0.15
                                 and not (lo <= 0 <= hi))
    return out


detected = {ev["num_norm"] for ev in prep.events}
poolC = prep.pool["poolC_repaired"]

# ---------------------------------------------------------- positive controls
print()
print("=" * 70)
print("A8 positive controls")
print("=" * 70)
adm = bounded[bounded["event_type"] == "administrator_appointment"]
adm_num = adm[adm["company_number"].notna()]
sil_of = {}
for ev in prep.events:
    day, ok = prep.last_filing_day_before(ev["event_day"])
    sil_of[ev["num_norm"]] = bool(ok[ev["code"]]
                                  and (ev["event_day"] - day[ev["code"]])
                                  > WINDOW)
w = np.array([3.0 if sil_of.get(norm_number(c), False) else 1.0
              for c in adm_num["company_number"]])
rng = np.random.default_rng(SEED)
n_blank = int(round(0.25 * len(adm_num)))
sel_sel = rng.choice(adm_num.index.to_numpy(), size=n_blank, replace=False,
                     p=w / w.sum())
b_sel = bounded.copy()
b_sel.loc[sel_sel, "company_number"] = np.nan
blanked_sel = {norm_number(c) for c in adm_num.loc[sel_sel, "company_number"]}
det_sel = {n for n in detected if n not in blanked_sel}
pool_sel = poolC.copy()
for n in blanked_sel & detected:
    pool_sel[prep.codes[n]] = True
r_sel = recovery_leg(b_sel, pool_sel, det_sel, "selective world")
# strict reading of protocol v2 section 2: the claim-false world must return
# OVERTURNED, not merely a non-SURVIVES verdict
ctrl_over = r_sel["fires_overturned"]
print(f"  selective world: {r_sel['recovered_reporters']} recovered; detected "
      f"silence {r_sel['detected_silence']}, recovered "
      f"{r_sel['recovered_silence']}, diff {r_sel['silence_share_diff']:+.3f} "
      f"({r_sel['silence_share_diff_ci'][0]:+.3f} to "
      f"{r_sel['silence_share_diff_ci'][1]:+.3f}); overturned "
      f"{r_sel['fires_overturned']}, weakened {r_sel['fires_weakened']}")

rng2 = np.random.default_rng(SEED)
sel_uni = rng2.choice(adm_num.index.to_numpy(), size=n_blank, replace=False)
b_uni = bounded.copy()
b_uni.loc[sel_uni, "company_number"] = np.nan
blanked_uni = {norm_number(c) for c in adm_num.loc[sel_uni, "company_number"]}
det_uni = {n for n in detected if n not in blanked_uni}
pool_uni = poolC.copy()
for n in blanked_uni & detected:
    pool_uni[prep.codes[n]] = True
r_uni = recovery_leg(b_uni, pool_uni, det_uni, "unselective world")
ctrl_surv = not (r_uni["fires_overturned"] or r_uni["fires_weakened"])
print(f"  unselective world: {r_uni['recovered_reporters']} recovered; "
      f"detected silence {r_uni['detected_silence']}, recovered "
      f"{r_uni['recovered_silence']}, diff {r_uni['silence_share_diff']:+.3f}; "
      f"overturned {r_uni['fires_overturned']}, weakened "
      f"{r_uni['fires_weakened']} -> SURVIVES = {ctrl_surv}")
ADMISSIBLE_REC = ctrl_over and ctrl_surv
print(f"A8 recovery leg admissible: {ADMISSIBLE_REC}")

# the phrase leg carries its own controls: a world where detection is a
# function of notice complexity, and one where it is not
ph_real = phrase_leg(bounded)
b_ph_over = bounded.copy()
mult = b_ph_over["company_name"].str.contains(MULTI, case=False, na=False)
b_ph_over.loc[mult, "company_number"] = np.nan       # complexity blocks it
ph_over = phrase_leg(b_ph_over)
rng3 = np.random.default_rng(SEED)
b_ph_surv = bounded.copy()
drop = rng3.random(len(b_ph_surv)) < 0.25            # blanking independent of text
b_ph_surv.loc[b_ph_surv.index[drop], "company_number"] = np.nan
ph_surv = phrase_leg(b_ph_surv)
ctrl_ph_over = ph_over["abs_diff_gt_0.02_and_excludes_0"]
ctrl_ph_surv = not ph_surv["abs_diff_gt_0.02_and_excludes_0"]
ADMISSIBLE_PH = ctrl_ph_over and ctrl_ph_surv
print(f"  phrase leg controls: complexity world fires "
      f"{ctrl_ph_over}, independent world fires "
      f"{not ctrl_ph_surv} -> admissible {ADMISSIBLE_PH}")

# ------------------------------------------------------------------- the run
print()
print("=" * 70)
print("A8 the run as registered")
print("=" * 70)
print(f"  multi-company phrase share: with a number "
      f"{ph_real['with_number'][0]}/{ph_real['with_number'][1]} = "
      f"{ph_real['with_number'][2]:.5f}; without "
      f"{ph_real['without_number'][0]}/{ph_real['without_number'][1]} = "
      f"{ph_real['without_number'][2]:.5f}; difference "
      f"{ph_real['diff']:+.5f} ({ph_real['ci'][0]:+.5f} to "
      f"{ph_real['ci'][1]:+.5f})")
r_real = recovery_leg(bounded, poolC, detected, "as filed")
print(f"  notices without a number: {r_real['notices_without_number']}; exact "
      f"name matches to a PPR reporter: {r_real['exact_name_matches']}; "
      f"recovered reporters: {r_real['recovered_reporters']} "
      f"({r_real['recovered_in_control_pool']} of them in the control pool)")
print(f"  base group silence {r_real['base']['k']}/{r_real['base']['n']}, RR "
      f"{r_real['base']['risk_ratio_vs_pooled']:.3f}; augmented "
      f"{r_real['augmented']['k']}/{r_real['augmented']['n']}, RR "
      f"{r_real['augmented']['risk_ratio_vs_pooled']:.3f}, Newcombe "
      f"{r_real['augmented']['newcombe_diff_vs_pooled'][0]:+.3f} "
      f"({r_real['augmented']['newcombe_diff_vs_pooled'][1]:+.3f} to "
      f"{r_real['augmented']['newcombe_diff_vs_pooled'][2]:+.3f})")
print(f"  recovered silence {r_real['recovered_silence']} against detected "
      f"{r_real['detected_silence']}, difference "
      f"{r_real['silence_share_diff']:+.3f}")

ph_verdict = ("OVERTURNED" if ph_real["abs_diff_gt_0.02_and_excludes_0"]
              else "SURVIVES")
rec_verdict = ("OVERTURNED" if r_real["fires_overturned"] else
               ("WEAKENED" if r_real["fires_weakened"] else "SURVIVES"))
print()
print(f"A8 phrase leg (admissible {ADMISSIBLE_PH}): {ph_verdict}")
print(f"A8 recovery leg (admissible {ADMISSIBLE_REC}): {rec_verdict}")

json.dump({"phrase_leg": {"admissible": bool(ADMISSIBLE_PH),
                          "controls": {"complexity_world": ph_over,
                                       "independent_world": ph_surv},
                          "result": ph_real, "verdict": ph_verdict},
           "recovery_leg": {"admissible": bool(ADMISSIBLE_REC),
                            "controls": {"selective": r_sel,
                                         "unselective": r_uni},
                            "result": r_real, "verdict": rec_verdict}},
          open(Path(__file__).resolve().parent / "_a8.json", "w"),
          indent=2, default=str)
