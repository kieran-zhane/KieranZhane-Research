"""Verify the v2 vectorised rebuild reproduces the paper's own numbers.

Nothing is attacked here. This checks that the machinery the sweeps run on is
the paper's machinery: if a reported cell does not reproduce, the sweeps are
testing a different pipeline and every later result is void.
"""

import json
import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from prep import load_prep                                    # noqa: E402
from cells import corporate_groups, eval_cell                 # noqa: E402

prep = load_prep()
groups, evd, _ = corporate_groups(prep)
sc, blk = {}, {}
RT = json.load(open(WS / "results" / "redteam_fixes.json"))
HEAD = json.load(open(WS / "results" / "headline.json"))

base = dict(metric="avg_days", cutoff="last_filing", demeaned=False,
            pool="poolC_repaired", validity="presence", dedup="entity",
            matching="cohort_sector", activity="all")


def cell(**kw):
    c = dict(base)
    c.update(kw)
    return eval_cell(prep, c, groups, evd, sc, blk)


checks = []


def chk(name, got, want_k, want_n):
    ok = (got["k"] == want_k and got["n"] == want_n)
    checks.append((name, f"{got['k']}/{got['n']}", f"{want_k}/{want_n}", ok))
    print(f"  {'OK ' if ok else 'MISMATCH'} {name}: {got['k']}/{got['n']} "
          f"(paper {want_k}/{want_n}) share {got['share']:.3f}")


ct = RT["rt3_after_pool_C"]["cut_table"]
print("groups:", len(groups), "(paper 56)")
checks.append(("n_corporate_groups", len(groups), 56, len(groups) == 56))

print("drift cells against results/redteam_fixes.json (repaired pool C):")
chk("primary avg_days", cell(), ct["primary avg_days"]["k_exceed"],
    ct["primary avg_days"]["n_events"])
chk("primary pct_late", cell(metric="pct_late"),
    ct["primary pct_late"]["k_exceed"], ct["primary pct_late"]["n_events"])
chk("naive event cutoff avg_days", cell(cutoff="event"),
    ct["naive event cutoff avg_days"]["k_exceed"],
    ct["naive event cutoff avg_days"]["n_events"])
chk("naive event cutoff pct_late", cell(cutoff="event", metric="pct_late"),
    ct["naive event cutoff pct_late"]["k_exceed"],
    ct["naive event cutoff pct_late"]["n_events"])
chk("demeaned avg_days", cell(demeaned=True),
    ct["demeaned avg_days"]["k_exceed"], ct["demeaned avg_days"]["n_events"])
chk("demeaned pct_late", cell(demeaned=True, metric="pct_late"),
    ct["demeaned pct_late"]["k_exceed"], ct["demeaned pct_late"]["n_events"])
chk("sector-matched only", cell(matching="sector_matched_events"),
    ct["sector-matched only"]["k_exceed"], ct["sector-matched only"]["n_events"])
chk("active controls avg_days", cell(activity="active_365"),
    ct["active controls avg_days"]["k_exceed"],
    ct["active controls avg_days"]["n_events"])
chk("active controls pct_late", cell(activity="active_365", metric="pct_late"),
    ct["active controls pct_late"]["k_exceed"],
    ct["active controls pct_late"]["n_events"])
chk("strict-valid avg_days", cell(validity="strict"),
    RT["rt5_nil_validity"]["strict_avg_days"]["k"],
    RT["rt5_nil_validity"]["strict_avg_days"]["n"])
chk("strict-valid pct_late", cell(validity="strict", metric="pct_late"),
    RT["rt5_nil_validity"]["strict_pct_late"]["k"],
    RT["rt5_nil_validity"]["strict_pct_late"]["n"])
chk("group de-duplicated avg_days", cell(dedup="group_first"),
    RT["rt4_drift_group_dedup"]["k"], RT["rt4_drift_group_dedup"]["n"])
chk("baseline-matched avg_days", cell(matching="baseline_tercile"),
    RT["rt9_baseline_matched"]["avg_days"]["k"],
    RT["rt9_baseline_matched"]["avg_days"]["n"])
chk("baseline-matched pct_late",
    cell(matching="baseline_tercile", metric="pct_late"),
    RT["rt9_baseline_matched"]["pct_late"]["k"],
    RT["rt9_baseline_matched"]["pct_late"]["n"])
chk("pre-repair pool A avg_days", cell(pool="poolA_prerepair"),
    HEAD["metrics"]["avg_days"]["headline"]["k_exceed"],
    HEAD["metrics"]["avg_days"]["headline"]["n_events"])

n_ok = sum(c[3] for c in checks)
print(f"\n{n_ok}/{len(checks)} checks reproduce exactly")
json.dump({"checks": [{"name": a, "v2": str(b), "paper": str(c), "ok": bool(d)}
                      for a, b, c, d in checks],
           "n_ok": int(n_ok), "n_checks": len(checks)},
          open(Path(__file__).resolve().parent / "_verify_prep.json", "w"),
          indent=2)
if n_ok != len(checks):
    sys.exit(1)
