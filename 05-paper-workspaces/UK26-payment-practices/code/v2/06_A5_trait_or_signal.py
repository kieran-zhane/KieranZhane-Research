"""A5. Is silence a signal before failure, or a chronic filing trait?

Registered in attacks/ATTACK-REGISTER-V2.md Part 3 A5. Horizons are derived in
183-day steps from the surviving-event rule, not listed.
"""

import json
import sys
from pathlib import Path

import numpy as np

WS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(WS / "code"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import SEED                                       # noqa: E402
from prep import load_prep                                    # noqa: E402
from cells import corporate_groups                            # noqa: E402
from silence import SilenceCache, silence_cell                # noqa: E402

STEP = 183
DUTY = 550
CELL = dict(dedup="group_first", pool="poolC_repaired",
            matching="cohort_sector", tenure=0, shift=0, window=365,
            duty=DUTY)

prep = load_prep()
groups, evd, _ = corporate_groups(prep)
panel_first_end = int(np.datetime64(prep.panel["end"].min(), "D").astype(int))

# ------------------------------------------------- derived horizon set
h = 0
horizons = []
while True:
    surv = sum(1 for ev in prep.events
               if (ev["event_day"] - h - ev["first_filing_day"]) >= DUTY
               and (ev["event_day"] - h) >= panel_first_end)
    # group events, not entity events: de-duplicate the survivors
    present = [ev["num_norm"] for ev in prep.events
               if (ev["event_day"] - h - ev["first_filing_day"]) >= DUTY
               and (ev["event_day"] - h) >= panel_first_end]
    ngroup = len({r for r, ms in groups.items()
                  for m in ms if m in present})
    if h > 0 and ngroup < 30:
        break
    horizons.append({"h": h, "entity_events": surv, "group_events": ngroup})
    h += STEP
    if h > 3000:
        break
print("=" * 70)
print("A5 derived horizon set")
print("=" * 70)
for r in horizons:
    print(f"  h = {r['h']:4d} days: {r['entity_events']} entity events, "
          f"{r['group_events']} group events")
H_MAX = horizons[-1]["h"]
TARGET = 1098
reach = TARGET <= H_MAX
print(f"  largest attained h at >= 30 group events: {H_MAX} days; "
      f"1,098 days reached: {reach}")
H_TEST = TARGET if reach else H_MAX

cache = SilenceCache(prep, shifts=(0,), horizons=[r["h"] for r in horizons]
                     + ([TARGET] if reach and TARGET not in
                        [r["h"] for r in horizons] else []))


def profile(cache_, **kw):
    out = []
    for r in horizons:
        st = silence_cell(prep, cache_, CELL, groups, evd, h=r["h"],
                          duty_at_t=True, **kw)
        if st["n"] == 0:
            continue
        st["h"] = r["h"]
        out.append(st)
    return out


def summarise(prof, h_test):
    d0 = [p for p in prof if p["h"] == 0][0]
    cand = [p for p in prof if p["h"] <= h_test]
    dh = max(cand, key=lambda p: p["h"])
    diff0 = d0["share"] - d0["control_pooled"]
    diffh = dh["share"] - dh["control_pooled"]
    return {"h_used": dh["h"], "diff_at_0": diff0, "diff_at_h": diffh,
            "ratio": diffh / diff0 if diff0 else float("nan"),
            "sim_p_at_h": dh["simulation_p_one_sided"],
            "newcombe_at_h": dh["newcombe_diff_vs_pooled"],
            "k_at_h": dh["k"], "n_at_h": dh["n"],
            "share_at_h": dh["share"], "pooled_at_h": dh["control_pooled"],
            "rr_at_h": dh["risk_ratio_vs_pooled"]}


# ---------------------------------------------------------- positive controls
print()
print("=" * 70)
print("A5 positive controls")
print("=" * 70)
# trait world: each failed reporter's whole history shifted so its last filing
# is a draw from the empirical distribution of last filing dates, independent
# of its event date; the number of reports is unchanged.
rng = np.random.default_rng(SEED)
last_all = np.array([int(np.datetime64(d, "D").astype(int))
                     for d in prep.firms["last_filing"].dropna()])
trait_shift = {}
for ev in sorted(prep.events, key=lambda e: e["num_norm"]):
    code = ev["code"]
    st = prep.f_start[code]
    en = prep.f_start[code + 1] if code + 1 < prep.nfirm else len(prep.f_code)
    own_last = int(prep.f_day[st:en].max())
    trait_shift[ev["num_norm"]] = (int(rng.choice(last_all)) - own_last,
                                   prep.f_day[st:en].copy())


def trait_gap(ev, t):
    sh, days = trait_shift[ev["num_norm"]]
    d = days + sh
    d = d[d < t]
    return (t - int(d.max())) if len(d) else 10 ** 9


def signal_gap(ev, t):
    """Compliant half-yearly filing to exactly 400 days before the event."""
    last = ev["event_day"] - 400
    if t > last:
        return t - last
    k = int(np.ceil((last - t) / STEP))
    return t - (last - k * STEP)


prof_trait = profile(cache, failed_gap_fn=trait_gap)
s_trait = summarise(prof_trait, H_TEST)
ctrl_over = (s_trait["ratio"] >= 0.50 and s_trait["sim_p_at_h"] < 0.01)
print(f"  trait world: diff at 0 {s_trait['diff_at_0']:+.3f}, at "
      f"h={s_trait['h_used']} {s_trait['diff_at_h']:+.3f}, ratio "
      f"{s_trait['ratio']:.3f}, sim p {s_trait['sim_p_at_h']:.4f} "
      f"-> OVERTURNED = {ctrl_over}")

prof_sig = profile(cache, failed_gap_fn=signal_gap)
s_sig = summarise(prof_sig, H_TEST)
ctrl_surv = (s_sig["ratio"] < 0.25
             or (s_sig["newcombe_at_h"][1] <= 0 <= s_sig["newcombe_at_h"][2]))
print(f"  signal world: diff at 0 {s_sig['diff_at_0']:+.3f}, at "
      f"h={s_sig['h_used']} {s_sig['diff_at_h']:+.3f}, ratio "
      f"{s_sig['ratio']:.3f} -> SURVIVES = {ctrl_surv}")
ADMISSIBLE = ctrl_over and ctrl_surv
print(f"A5 admissible: {ADMISSIBLE}")

# ------------------------------------------------------------------- the run
print()
print("=" * 70)
print("A5 the horizon profile as registered")
print("=" * 70)
prof = profile(cache)
for p in prof:
    print(f"  h = {p['h']:4d}: failed {p['k']}/{p['n']} = {p['share']:.3f}, "
          f"control mean {p['control_mean']:.3f} pooled "
          f"{p['control_pooled']:.3f}, RR {p['risk_ratio_vs_pooled']:.2f}, "
          f"diff {p['newcombe_diff_vs_pooled'][0]:+.3f} "
          f"({p['newcombe_diff_vs_pooled'][1]:+.3f} to "
          f"{p['newcombe_diff_vs_pooled'][2]:+.3f}), sim p "
          f"{p['simulation_p_one_sided']:.4f}")
s = summarise(prof, H_TEST)
print(f"  difference at h = 0: {s['diff_at_0']:+.4f}")
print(f"  difference at h = {s['h_used']}: {s['diff_at_h']:+.4f} "
      f"(ratio {s['ratio']:.3f}, sim p {s['sim_p_at_h']:.4f})")

fire_over = s["ratio"] >= 0.50 and s["sim_p_at_h"] < 0.01
fire_weak = 0.25 <= s["ratio"] < 0.50 and s["sim_p_at_h"] < 0.05
certified = (s["ratio"] < 0.25
             or (s["newcombe_at_h"][1] <= 0 <= s["newcombe_at_h"][2]))
verdict = ("OVERTURNED" if fire_over else
           ("WEAKENED" if fire_weak else
            ("SURVIVES" if certified else "WEAKENED")))
print()
print(f"A5 VERDICT: {verdict}")

out = {"admissible": ADMISSIBLE, "horizon_set": horizons,
       "h_max_at_30_group_events": H_MAX,
       "reached_1098": bool(reach), "h_tested": s["h_used"],
       "controls": {"trait_world": s_trait, "signal_world": s_sig,
                    "overturned_passes": bool(ctrl_over),
                    "survives_passes": bool(ctrl_surv)},
       "profile": [{k: p[k] for k in
                    ["h", "k", "n", "share", "control_mean", "control_pooled",
                     "risk_ratio_vs_pooled", "newcombe_diff_vs_pooled",
                     "simulation_p_one_sided"]} for p in prof],
       "summary": s, "verdict": verdict}
json.dump(out, open(Path(__file__).resolve().parent / "_a5.json", "w"),
          indent=2, default=str)
