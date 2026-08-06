"""Verify the v2 silence rebuild against results/redteam_fixes.json."""

import json
import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from prep import load_prep                                    # noqa: E402
from cells import corporate_groups                            # noqa: E402
from silence import SilenceCache, silence_cell                # noqa: E402

prep = load_prep()
groups, evd, _ = corporate_groups(prep)
cache = SilenceCache(prep)
RT = json.load(open(WS / "results" / "redteam_fixes.json"))

base = dict(dedup="entity", pool="poolC_repaired", matching="cohort_sector",
            tenure=0, shift=0, window=365, duty=550)


def cell(**kw):
    c = dict(base)
    c.update(kw)
    return silence_cell(prep, cache, c, groups, evd)


checks = []


def chk(name, got, ref, keys=("k", "n")):
    ok = all(got[k] == ref[k] for k in keys)
    extra = ""
    for k in ("risk_ratio_vs_pooled", "control_pooled", "simulation_p_one_sided"):
        if k in ref:
            same = abs(float(got[k]) - float(ref[k])) < 5e-4
            ok = ok and same
            extra += f" {k} {got[k]:.4f} vs {float(ref[k]):.4f}{'' if same else ' DIFF'}"
    checks.append((name, ok))
    print(f"  {'OK ' if ok else 'MISMATCH'} {name}: {got['k']}/{got['n']} "
          f"(paper {ref['k']}/{ref['n']}){extra}")


print("silence cells against results/redteam_fixes.json:")
chk("pool C entity", cell(), RT["rt3_silence_pool_C"])
chk("pool D entity", cell(pool="poolD_nodissolved"), RT["rt3_silence_pool_D"])
chk("pool C tenure>=4", cell(tenure=4), RT["rt3_silence_pool_C_ge4"])
chk("group de-duplicated", cell(dedup="group_first"),
    RT["rt4_silence_group_dedup"])
chk("second-stage excluded", cell(dedup="no_second_stage"),
    RT["rt4_silence_excl_second_stage"])
chk("event date -30d", cell(shift=30),
    RT["rt6_operating_characteristics"]["event_date_shift_30d"])

n_ok = sum(c[1] for c in checks)
print(f"\n{n_ok}/{len(checks)} silence checks reproduce exactly")
json.dump({"checks": [{"name": a, "ok": bool(b)} for a, b in checks],
           "n_ok": int(n_ok), "n_checks": len(checks)},
          open(Path(__file__).resolve().parent / "_verify_silence.json", "w"),
          indent=2)
if n_ok != len(checks):
    sys.exit(1)
