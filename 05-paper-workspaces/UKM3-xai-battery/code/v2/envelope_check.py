"""envelope_check.py -- UK-M3 envelope check over the derived candidate space.

The abstract carries one statistic: the recourse regime-effect drop
D = (mean bootstrap-retrain survival) - (crisis-retrain survival), printed raw
(0.429 scorecard headline; 0.180 gbm; 0.266 mlp at B=8) and matched-threshold
("a threshold-independent collapse of 0.125 to 0.253" at B=10; since withdrawn
at repair, this range is not a bound over the derived space). The published
envelope over every printed cell is therefore [0.1254, 0.4294].

This script derives the FULL product space of the levers the released pipeline
itself varies for that statistic, using the shared candidate_space tool (levels
read off the source by AST, never typed), evaluates D on every admissible cell,
and reports the true extremes with their winning cells.

Dimensions discovered from the paper's own code:
  D_model       MODELS = ("scorecard", "gbm", "mlp")      [run_xai_temporal_gse]
  D_tau_rule    raw own-training-quantile tau (fit_single_zoo) vs matched
                reject-rate tau (run_xai_referee.matched_threshold)
  D_action_cap  the recourse escalation loop `for level in (1, 2)`: cap 1 =
                credit-score raise only, cap 2 = full released action set
  D_B           B_RETRAIN = 8 (temporal run) vs B_REFEREE = 10 (referee run);
                both bootstrap counts are used by printed numbers

Reproduction is asserted before the sweep: at the published cells the recomputed
drops must match results/xai_temporal_gse.json and results/xai_referee.json to
1e-9, or the run aborts.

Run:   .../.venv/bin/python envelope_check.py [--space-only]
Out:   attacks/out/envelope.json ; console log
"""
from __future__ import annotations

import argparse
import gc
import json
import sys
import time
from pathlib import Path

import numpy as np

import common as C                      # repoints T.LOCAL to the shared parts
import run_xai_temporal_gse as T
from common import (SEED, N_RECOURSE, MODELS, matched_threshold, survival,
                    BOOT_SEED0)
from run_xai_temporal_gse import (rejected_instances, flip_to_counterfactual,
                                  fit_single_zoo, bootstrap_zoos)
from explainers import good_standing_reference

TOOLS = C.WS.parent / "_shared-tools"
sys.path.insert(0, str(TOOLS))
from candidate_space import (CandidateSpace, module_literal, for_loop_levels,  # noqa: E402
                             function_level)

T_SRC = C.WS / "code" / "run_xai_temporal_gse.py"
R_SRC = C.WS / "code" / "run_xai_referee.py"
OUT_JSON = C.ATT / "out" / "envelope.json"
PUB_T = C.OUT / "xai_temporal_gse.json"
PUB_R = C.OUT / "xai_referee.json"
t0 = time.time()


# --------------------------------------------------------------------------- #
# The candidate space, derived from the released pipeline sources             #
# --------------------------------------------------------------------------- #
def build_space() -> CandidateSpace:
    sp = CandidateSpace(
        paper="UK-M3",
        claim="abstract recourse statistic: regime-effect drop D = "
              "bootstrap-mean survival minus crisis-retrain survival")
    t = sp.add_source(T_SRC, alias="T")
    r = sp.add_source(R_SRC, alias="R")

    sp.add_dimension("D_model", module_literal(t, "MODELS"))
    sp.add_dimension("D_tau_rule",
                     function_level("raw", t, "fit_single_zoo"),
                     function_level("matched", r, "matched_threshold"))
    sp.add_dimension("D_action_cap",
                     for_loop_levels(t, target="level",
                                     why="recourse escalation levels (1, 2)"))
    sp.add_dimension("D_B", module_literal(t, "B_RETRAIN"),
                     module_literal(r, "B_REFEREE"))

    # -- constructs the audit finds that are NOT dimensions of this statistic --
    sp.dismiss("name:METHODS",
               "attribution-method axis of the disagreement and stability "
               "tests; the recourse survival formula contains no attribution "
               "term, so it is not a lever of this claim")
    sp.dismiss("name:FEATURES",
               "the fixed ten-column feature schema applied jointly to every "
               "model and block; one schema used together, not alternative "
               "levels of a knob")
    sp.dismiss("name:GSE_PRIOR_SIGN",
               "declared economic-prior signs consumed by the monotonicity "
               "reporting, not by the recourse statistic")
    sp.dismiss("name:RECOURSE_DOWN",
               "the three lowered features are applied jointly as the single "
               "level-2 action; the level structure is already claimed by "
               "D_action_cap")
    sp.dismiss("name:MODELS",
               "the referee script iterates the identical three levels already "
               "claimed by D_model from the temporal source; one level set, "
               "one dimension")
    sp.dismiss("kw:seed",
               "distinct pinned draw seeds for distinct instance sets "
               "(disagreement SEED, stability SEED+1, recourse SEED+2), a "
               "disjoint-sampling device, not levels of one knob")
    sp.dismiss("kw:scaler",
               "scaler=shared on the base fit versus scaler=None (fresh refit) "
               "on every retrain is the released honest-retrain design; both "
               "are fixed roles of the comparison, not a grid")
    sp.dismiss("kw:size",
               "size= carries two callee-local symbols (the bootstrap resample "
               "length n and the instance cap n_cap), each a fixed function of "
               "pinned constants, not levels of one knob")
    # k in (TOPK, TOPK_ALT): stability-test loop; key is the level-set hash.
    sp.dismiss("levels:" + __import__("hashlib").sha256(
        repr([3, 5]).encode()).hexdigest()[:10],
               "k parameterises the rank-overlap stability test; the recourse "
               "statistic has no k term")
    sp.build()
    return sp


# --------------------------------------------------------------------------- #
# Statistic machinery                                                          #
# --------------------------------------------------------------------------- #
def flip_capped(zoo, name, X_rej, good_ref, cap: int):
    """The released escalation, stopped at ``cap``. cap=2 IS the released
    flip_to_counterfactual; asserted below."""
    tau = zoo.thresholds[name]
    n = len(X_rej)
    cf = X_rej.copy()
    flipped = np.zeros(n, bool)
    level_used = np.zeros(n, int)
    for level in (1, 2)[:cap]:
        todo = ~flipped
        if not todo.any():
            break
        cand = T.apply_recourse(zoo, X_rej[todo], level, good_ref)
        ok = zoo.pd_orig(name, cand) < tau
        idx = np.where(todo)[0][ok]
        cf[idx] = cand[ok]
        flipped[idx] = True
        level_used[idx] = level
    return cf, flipped, level_used


def measure_all():
    """Per (model, cap, rule): crisis survival + the 10 per-bootstrap
    survivals (seed0=1000; boots 0..7 are the temporal run's 8)."""
    st = C.base_state()
    st.pop("pre"), st.pop("gfc")        # free the raw frames; arrays suffice
    gc.collect()
    base = st["base"]
    Xtr_gfc, ytr_gfc = st["Xtr_gfc"], st["ytr_gfc"]
    good_ref = good_standing_reference(base)

    pub_t = json.loads(PUB_T.read_text())["models"]
    pub_r = json.loads(PUB_R.read_text())["models"]

    cells = {}          # (model, rule, cap) -> dict
    checks = []
    for name in MODELS:
        print(f"\n== MODEL {name} " + "=" * 50, flush=True)
        Xr = rejected_instances(base, name, N_RECOURSE, seed=SEED + 2)

        # counterfactual sets at both caps; cap=2 must equal the released one
        packs = {}
        for cap in (1, 2):
            cf, fl, lv = flip_capped(base, name, Xr, good_ref, cap)
            packs[cap] = dict(cf_valid=cf[fl], validity=float(np.mean(fl)),
                              n_valid=int(fl.sum()))
        cf2, fl2, lv2 = flip_to_counterfactual(base, name, Xr, good_ref)
        assert np.array_equal(packs[2]["cf_valid"], cf2[fl2]), \
            "cap=2 escalation does not reproduce the released construction"

        # crisis retrain + the 10 bootstrap retrains (first 8 = temporal run)
        z_gfc = fit_single_zoo(name, Xtr_gfc, ytr_gfc, base, seed=SEED)
        boots = bootstrap_zoos(name, base, C.B_REFEREE, seed0=BOOT_SEED0)
        r_pre = float(base.decision(name, base.X_test_orig).mean())
        tau_gfc_m = matched_threshold(z_gfc, name, base.X_test_orig, r_pre)
        taus_b_m = [matched_threshold(zb, name, base.X_test_orig, r_pre)
                    for zb in boots]

        for cap in (1, 2):
            cfv = packs[cap]["cf_valid"]
            for rule in ("raw", "matched"):
                if rule == "raw":
                    reg = survival(z_gfc, name, cfv, z_gfc.thresholds[name])
                    bs = [survival(zb, name, cfv, zb.thresholds[name])
                          for zb in boots]
                else:
                    reg = survival(z_gfc, name, cfv, tau_gfc_m)
                    bs = [survival(zb, name, cfv, tb)
                          for zb, tb in zip(boots, taus_b_m)]
                cells[(name, rule, cap)] = dict(
                    regime_survival=reg, boot_survivals=bs,
                    n_valid=packs[cap]["n_valid"],
                    validity=packs[cap]["validity"])
                print(f"  cap={cap} rule={rule:7s} n_valid="
                      f"{packs[cap]['n_valid']:3d} regime={reg:.6f} "
                      f"boot8={np.mean(bs[:8]):.6f} boot10={np.mean(bs):.6f}",
                      flush=True)

        # ---- reproduction assertions at the published cells ----------------- #
        rec_t = pub_t[name]["recourse_robustness"]
        rec_r = pub_r[name]["recourse_robustness"]
        got = cells[(name, "raw", 2)]
        d8 = float(np.mean(got["boot_survivals"][:8]) - got["regime_survival"])
        d10 = float(np.mean(got["boot_survivals"]) - got["regime_survival"])
        gm = cells[(name, "matched", 2)]
        dm10 = float(np.mean(gm["boot_survivals"]) - gm["regime_survival"])
        for label, got_v, pub_v in [
                ("raw_B8_drop", d8, rec_t["regime_effect_robustness_drop"]),
                ("raw_B8_bootmean", float(np.mean(got["boot_survivals"][:8])),
                 rec_t["robustness_bootstrap"]),
                ("raw_regime", got["regime_survival"],
                 rec_t["robustness_regime_pre_to_gfc"]),
                ("raw_B10_drop", d10, rec_r["raw"]["regime_effect_drop"]),
                ("matched_B10_drop", dm10,
                 rec_r["matched_threshold"]["regime_effect_drop"]),
                ("tau_gfc_matched", tau_gfc_m, rec_r["tau_gfc_matched"]),
                ("validity", got["validity"], rec_t["recourse_validity"]),
        ]:
            ok = abs(got_v - pub_v) < 1e-9
            checks.append({"model": name, "check": label, "recomputed": got_v,
                           "published": pub_v, "match": bool(ok)})
            if not ok:
                raise SystemExit(f"REPRODUCTION FAILURE {name} {label}: "
                                 f"recomputed {got_v} vs published {pub_v}")
        print(f"  reproduction: raw B8 drop {d8:+.6f}, raw B10 {d10:+.6f}, "
              f"matched B10 {dm10:+.6f} all match published to 1e-9", flush=True)

        del z_gfc, boots
        gc.collect()
    return cells, checks


# --------------------------------------------------------------------------- #
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--space-only", action="store_true")
    args = ap.parse_args()

    sp = build_space()
    print(sp.summary(), flush=True)
    if args.space_only:
        return

    cells, checks = measure_all()

    def stat(cell):
        rec = cells[(cell["D_model"], cell["D_tau_rule"],
                     cell["D_action_cap"])]
        bs = rec["boot_survivals"][: cell["D_B"]]
        return float(np.mean(bs) - rec["regime_survival"])

    res = sp.extremes(stat)
    base_cell = {"D_model": "scorecard", "D_tau_rule": "raw",
                 "D_action_cap": 2, "D_B": 8}
    print("\n" + res.report(
        title="UK-M3 abstract recourse drop D over the derived space",
        direction="min", base_cell=base_cell), flush=True)

    # per-cell table with the survival decomposition for the record
    per_cell = []
    for c, v in sorted(res.values.items(), key=lambda kv: kv[1]):
        rec = cells[(c["D_model"], c["D_tau_rule"], c["D_action_cap"])]
        bs = rec["boot_survivals"][: c["D_B"]]
        per_cell.append(dict(
            cell=c.to_json(), drop=v,
            regime_survival=rec["regime_survival"],
            boot_mean=float(np.mean(bs)), boot_std=float(np.std(bs)),
            z=float(v / np.std(bs)) if np.std(bs) > 0 else None,
            n_valid=rec["n_valid"], validity=rec["validity"]))

    # published endpoints read from the paper's own results JSONs, not typed
    pub_t = json.loads(PUB_T.read_text())["models"]
    pub_r = json.loads(PUB_R.read_text())["models"]
    pub_cells = {}
    for m in MODELS:
        pub_cells[f"raw_B8_cap2_{m}"] = \
            pub_t[m]["recourse_robustness"]["regime_effect_robustness_drop"]
        pub_cells[f"raw_B10_cap2_{m}"] = \
            pub_r[m]["recourse_robustness"]["raw"]["regime_effect_drop"]
        pub_cells[f"matched_B10_cap2_{m}"] = \
            pub_r[m]["recourse_robustness"]["matched_threshold"]["regime_effect_drop"]
    pub_min, pub_max = min(pub_cells.values()), max(pub_cells.values())
    published_envelope = {
        "published_cells_drop_values": pub_cells,
        "published_min": pub_min, "published_max": pub_max,
        "abstract_sentences": [
            "scorecard recourse survival falls from 0.943 to 0.514",
            "leaves a threshold-independent collapse of 0.125 to 0.253"]}  # withdrawn

    out = {
        "generated_by": "code/v2/envelope_check.py",
        "statistic": "D = mean over the first B bootstrap-retrain survivals "
                     "minus crisis-retrain survival, on the valid "
                     "counterfactual set of the (model, action-cap) cell, "
                     "thresholds per the rule of the cell",
        "space": sp.to_json(),
        "extremes": res.to_json(base_cell=base_cell),
        "per_cell": per_cell,
        "published_envelope": published_envelope,
        "true_min_below_published_min":
            bool(res.min_value < published_envelope["published_min"] - 1e-9),
        "true_max_above_published_max":
            bool(res.max_value > published_envelope["published_max"] + 1e-9),
        "reproduction_checks": checks,
        "runtime_s": round(time.time() - t0, 1)}
    OUT_JSON.write_text(json.dumps(out, indent=2, default=float))
    print(f"\nwritten: {OUT_JSON}\nDONE in {out['runtime_s']}s", flush=True)


if __name__ == "__main__":
    main()
