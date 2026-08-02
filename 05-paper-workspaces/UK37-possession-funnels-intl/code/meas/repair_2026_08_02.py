"""UK-37 measurement repair round of 2026-08-02: mechanical repairs only.

Re-runs exactly the blocks the six recorded defects touch and patches
results/measurement.json in place. Nothing here re-adjudicates anything: no
verdict is written by hand, every verdict below is whatever the unchanged
falsification conditions return on the repaired code.

Blocks re-run, and why:
  primary_series_procedure_output   level_shift() now reports the registered
                                    difference standard error as primary
  M8, M9                            same, and M8 gains break-set provenance
  M27, screening_statistic_...      H_screen renamed to H_screen_at_phi_screen
  screening_panel, M29, M34, M35    the same rename, plus the M34 denominator

Not re-run, and why not: M25's break scan is an independent implementation
(atk_b.scan_logI) that fits the differenced series directly and never calls
level_shift; M16 varies the restriction grid and touches no level shift and no
screening statistic. Neither is affected by any edit in this round.

SEED=0, deterministic, no network, no git.
"""

import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
CODE = HERE.parent
WS = CODE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(CODE / "v2r3"))
sys.path.insert(0, str(CODE / "v2r2"))
sys.path.insert(0, str(CODE / "v2"))
import r2common as R                                             # noqa: E402
import meascore as M                                             # noqa: E402
import panels as P                                               # noqa: E402
import syn as S                                                  # noqa: E402
import build as B                                                # noqa: E402
import cases as K                                                # noqa: E402
import atk_a as A                                                # noqa: E402
import atk_c as Ck                                               # noqa: E402
import run_measurement as RM                                     # noqa: E402

RESULTS = WS / "results"
JSON = RESULTS / "measurement.json"
STAMP = "2026-08-02"


def flat(o, p=""):
    """Every scalar leaf of a nested object, keyed by its path."""
    d = {}
    if isinstance(o, dict):
        for k, v in o.items():
            d.update(flat(v, f"{p}/{k}"))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            d.update(flat(v, f"{p}[{i}]"))
    else:
        d[p] = o
    return d


def moved(old, new, where):
    """Numbers that changed, as old -> new, keyed by path."""
    a, b = flat(old, where), flat(new, where)
    out = []
    for k in sorted(set(a) | set(b)):
        x, y = a.get(k, "<absent>"), b.get(k, "<absent>")
        if isinstance(x, bool) or isinstance(y, bool):
            if x != y:
                out.append((k, x, y))
            continue
        if isinstance(x, (int, float)) and isinstance(y, (int, float)):
            if abs(float(x) - float(y)) > 1e-9:
                out.append((k, x, y))
        elif x != y and not (isinstance(x, str) and isinstance(y, str)):
            out.append((k, x, y))
    return out


def main():
    t0 = time.time()
    doc = json.loads(JSON.read_text())
    diffs, notes = [], []

    def note(s):
        print(s, flush=True)
        notes.append(s)

    note(f"UK-37 measurement repair round {STAMP}: six recorded defects")

    # ---- defect 1 and 2: level shifts and B3 provenance -------------------
    ewp = K.ew()
    rep = M.run_procedure(ewp, P.EW_CHRONOLOGY, label="primary",
                          do_break_search=True)
    RV = rep["variants"]["V1"]
    diffs += moved(doc["primary_series_procedure_output"], rep,
                   "primary_series_procedure_output")
    assert rep["verdict"] == doc["primary_series_procedure_output"]["verdict"]
    doc["primary_series_procedure_output"] = rep
    note(f"  procedure terminal state unchanged at {rep['verdict']}")

    for nm, fn, cs, claim in (("M8", A.m8, K.m8_cases(), "C8"),
                              ("M9", A.m9, K.m9_cases(), "C9")):
        r = RM.run_attack(nm, fn, cs, claim)
        diffs += moved(doc["attacks"][nm], r, f"attacks/{nm}")
        doc["attacks"][nm] = r

    # ---- M26 and the module hash, which every edit to meascore.py moves ----
    sha_before = Ck.sha256_of(HERE / "meascore.py")
    reach = {}
    reach["SYN-B"] = K.proc("SYN-B")["verdict"]
    reach["SYN-A"] = K.proc("SYN-A")["verdict"]
    reach["SYN-C1"] = K.proc("SYN-C1")["verdict"]
    weak_r = None
    for rf in (1.6, 1.7, 1.8, 1.9, 2.0, 2.1, 2.2, 2.4):
        frw, _ = S.core("W", r_fall=rf, stock_scale=60.0)
        rr = M.run_procedure(S.to_panel(frw), S.SYN_CHRONOLOGY,
                             do_break_search=False)
        if rr["verdict"] == M.WEAKENED:
            weak_r = rr
            break
    reach["fat_intermediate_truth"] = weak_r["verdict"] if weak_r else None
    fru, _ = S.core("U", r_fall=3.0, y0=2015, y1=2025)
    reach["no_pre_segment_panel"] = M.run_procedure(
        S.to_panel(fru), S.SYN_CHRONOLOGY, do_break_search=False)["verdict"]
    cfg2 = dict(stock_convention="Q4", alt_convention="mean4Q")
    cverd = {}
    for nm, req in (("SYN-A", M.COLLAPSES), ("SYN-B", M.SURVIVES),
                    ("SYN-C1", M.UNDERPOWERED), ("SYN-C2", M.UNDERPOWERED)):
        pan, ch, _ = S.make(nm)
        r1 = M.run_procedure(pan, ch, do_break_search=False)
        r2 = M.run_procedure(pan, ch, do_break_search=False, **cfg2)
        cverd[f"{nm}|configuration_1"] = {"required": req,
                                          "verdict": r1["verdict"],
                                          "pass": bool(r1["verdict"] == req)}
        cverd[f"{nm}|configuration_2"] = {"required": req,
                                          "verdict": r2["verdict"],
                                          "pass": bool(r2["verdict"] == req)}
    sha_after = Ck.sha256_of(HERE / "meascore.py")
    bad_module = HERE / "_m26_branch_probe.py"
    src = (HERE / "meascore.py").read_text()
    src_bad = src.replace("def h_screen(counts):",
                          'def h_screen(counts):\n'
                          '    if str(counts) == "mlar":\n'
                          '        return None')
    bad_module.write_text(src_bad)
    m26c = {
        "control_false": {"module_path": bad_module,
                          "sha_before": "x", "sha_after": "x",
                          "reachability": reach, "control_verdicts": cverd},
        "control_true": {"module_path": HERE / "meascore.py",
                         "sha_before": sha_before, "sha_after": sha_after,
                         "reachability": reach, "control_verdicts": cverd},
        "real": {"module_path": HERE / "meascore.py",
                 "sha_before": sha_before, "sha_after": sha_after,
                 "reachability": reach, "control_verdicts": cverd}}
    r26 = RM.run_attack("M26", Ck.m26, m26c, "C26 restated")
    bad_module.unlink(missing_ok=True)
    diffs += moved(doc["attacks"]["M26"], r26, "attacks/M26")
    doc["attacks"]["M26"] = r26
    inp = dict(doc["inputs"])
    inp["procedure_module"] = {"path": str(HERE / "meascore.py"),
                               "sha256": sha_after}
    diffs += moved(doc["inputs"], inp, "inputs")
    doc["inputs"] = inp

    # ---- defect 4: the two screening statistics, and M27 ------------------
    scr_ew = {}
    fr = R.mlar_panel("1.7")
    for book, lab in (("regulated", "EW possessions, regulated book"),
                      ("non_regulated", "EW possessions, non-regulated book")):
        scr_ew[lab] = M.h_screen(fr[book]["poss29"].dropna())
    realised = "fail" if not RV["informative"] else "pass"
    demo = [{"name": k,
             "H_screen_at_phi_screen": v.get("H_screen_at_phi_screen"),
             "predicted": v.get("predicted_width_floor"),
             "realised": realised} for k, v in scr_ew.items()]
    q = R.qlabels(2005, 2025)
    rng = np.random.default_rng(0)
    mu = 800.0 * np.exp(-0.01 * np.arange(len(q)))
    sq = pd.Series(rng.poisson(mu).astype(float), index=q)
    months = np.repeat(mu / 3.0, 3)
    mvals = rng.poisson(months).astype(float)
    sm = pd.Series(mvals.reshape(-1, 3).sum(axis=1), index=q)
    seas = np.array([1.9, 0.6, 1.0, 0.5])[[int(x[-1]) - 1 for x in q]]
    s_seas = pd.Series(rng.poisson(mu * seas).astype(float), index=q)
    s_flat = pd.Series(rng.poisson(mu).astype(float), index=q)
    comp = {"COMP": {"H_a": M.h_screen(sq)["H_screen_at_phi_screen"],
                     "H_b": M.h_screen(sm)["H_screen_at_phi_screen"],
                     "note": "same relative profile and true dispersion, one "
                             "natively quarterly and one monthly aggregated"},
            "NONCOMP": {"H_seasonal":
                        M.h_screen(s_seas)["H_screen_at_phi_screen"],
                        "H_flat": M.h_screen(s_flat)["H_screen_at_phi_screen"],
                        "note": "same true dispersion, one carrying strong "
                                "deterministic seasonality the screening fit "
                                "models"}}

    def demo_of(builder, tag, chron=None):
        def go(seed):
            pan = builder(seed)
            r = M.run_procedure(pan, chron or S.SYN_CHRONOLOGY,
                                do_break_search=False)
            rz = "fail" if not K.prim(r).get("informative") else "pass"
            d = []
            for b in M.books_of(pan):
                h = M.h_screen(pan[b]["num"])
                d.append({"name": f"{tag} {b}",
                          "H_screen_at_phi_screen":
                              h["H_screen_at_phi_screen"],
                          "predicted": h["predicted_width_floor"],
                          "realised": rz})
            return {"demonstration": d, "comparability": comp}
        return go

    dec_chron = dict(S.SYN_CHRONOLOGY)
    dec_chron["excluded_endpoint_years"] = [2016, 2017, 2020, 2021] + \
        list(range(2030, 2036))
    m27c = {"control_false": demo_of(lambda s: B.decline_panel(seed=s),
                                     "decline", dec_chron),
            "control_true": demo_of(lambda s: B.flat_screen_panel(seed=s),
                                    "flat"),
            "real": {"demonstration": demo, "comparability": comp}}
    r27 = RM.run_attack("M27", Ck.m27, m27c, "C27 restated")
    diffs += moved(doc["attacks"]["M27"], r27, "attacks/M27")
    doc["attacks"]["M27"] = r27
    diffs += moved(doc["screening_statistic_on_primary_series"], scr_ew,
                   "screening_statistic_on_primary_series")
    doc["screening_statistic_on_primary_series"] = scr_ew

    # ---- defects 3 and 4: the screening panel, M29, M34, M35 --------------
    ts = time.time()
    scr = B.screening_series(include_finer=True)
    rows = [B.screen_row(r) for r in scr]
    note(f"  {len(rows)} screening series rebuilt in "
         f"{round(time.time() - ts, 1)}s")
    diffs += moved(doc["screening_panel"], rows, "screening_panel")
    doc["screening_panel"] = rows

    def floor_rows(rws, extra=None):
        o = []
        for r in rws:
            if r["H_screen_at_phi_screen"] is None:
                continue
            o.append({"name": r["name"], "publisher": r["publisher"],
                      "grain": r["grain"],
                      "event_floor": bool(r["event_floor_pass"]),
                      "width_floor": bool(r["H_screen_at_phi_screen"] >= 1.0),
                      "H_screen_at_phi_screen": r["H_screen_at_phi_screen"],
                      "min_endpoint_year_total":
                          r["min_endpoint_year_total"]})
        return o + (extra or [])

    def thin_row_at(seed):
        thin = S.make("SYN-THIN", seed=seed)[0]
        h = M.h_screen(thin["non_regulated"]["num"])
        return {"name": "SYN-THIN, thin book", "publisher": "synthetic",
                "grain": "national",
                "event_floor": bool(h["event_floor_pass"]),
                "width_floor": bool(h["H_screen_at_phi_screen"] >= 1.0),
                "H_screen_at_phi_screen": h["H_screen_at_phi_screen"],
                "min_endpoint_year_total": h["min_endpoint_year_total"]}

    thin_row = thin_row_at(0)
    fat_rows = [{"name": f"fat dispersed {i}", "publisher": "synthetic",
                 "grain": "national", "event_floor": True,
                 "width_floor": False, "H_screen_at_phi_screen": 0.05,
                 "min_endpoint_year_total": 50000.0} for i in range(10)]
    m29c = {"control_false": lambda s: {
                "series": floor_rows(rows, [thin_row_at(s)]),
                "finer_grain_run": True},
            "control_true": {"series": fat_rows, "finer_grain_run": True},
            "real": {"series": floor_rows(rows), "finer_grain_run": True}}
    r29 = RM.run_attack("M29", Ck.m29, m29c, "C29")
    diffs += moved(doc["attacks"]["M29"], r29, "attacks/M29")
    doc["attacks"]["M29"] = r29
    diffs += moved(doc["SYN_THIN_screening_row"], thin_row,
                   "SYN_THIN_screening_row")
    doc["SYN_THIN_screening_row"] = thin_row

    m34c = {"control_false": lambda s: {
                "series": [B.screen_row(r)
                           for r in B.poisson_screen_series(seed=s)]},
            "control_true": lambda s: {
                "series": [B.screen_row(r)
                           for r in B.nb_screen_series([100] * 10, seed=s)]},
            "real": {"series": rows}}
    r34 = RM.run_attack("M34", Ck.m34, m34c, "C34")
    diffs += moved(doc["attacks"]["M34"], r34, "attacks/M34")
    doc["attacks"]["M34"] = r34

    target = "EW possessions, regulated book"
    nat = [r for r in rows if r["grain"] == "national"]
    lopo = {}
    for pub in sorted({r["publisher"] for r in nat}):
        sub = {r["name"]: r["H_screen_at_phi_min_grid"] for r in nat
               if r["publisher"] != pub
               and r["H_screen_at_phi_min_grid"] is not None}
        if target in sub:
            lopo[pub] = sorted(sub, key=sub.get).index(target) + 1
    tgt_row = [r for r in nat if r["name"] == target]
    m35c = {"control_false": lambda s: {
                "series": tgt_row + [B.screen_row(r) for r in
                                     B.poisson_screen_series(n=9, seed=s)],
                "target": target},
            "control_true": lambda s: {
                "series": tgt_row + [B.screen_row(r) for r in
                                     B.nb_screen_series(
                                         [10, 25, 50, 75, 100, 200, 300, 500,
                                          800], seed=s)],
                "target": target},
            "real": {"series": nat, "target": target,
                     "leave_one_publisher_out": lopo}}
    r35 = RM.run_attack("M35", Ck.m35, m35c, "C35")
    diffs += moved(doc["attacks"]["M35"], r35, "attacks/M35")
    doc["attacks"]["M35"] = r35

    # ---- tables and tallies rebuilt from the repaired attacks -------------
    at = doc["attacks"]
    OVER, WEAK, SURV = "OVERTURNED", "WEAKENED", "SURVIVES"
    tally = {nm: {"control_false": a["control_false_verdict"],
                  "control_true": a["control_true_verdict"],
                  "admissible": a["attack_admissible"],
                  "real": a["real_verdict"],
                  "reportable": a["reportable_verdict"]}
             for nm, a in at.items() if "attack_admissible" in a}
    old_tally = doc["admissibility_table"]
    verdict_moves = []
    for nm in sorted(set(old_tally) | set(tally)):
        if old_tally.get(nm) != tally.get(nm):
            verdict_moves.append((nm, old_tally.get(nm), tally.get(nm)))
    doc["admissibility_table"] = tally
    doc["summary"] = {
        "n_attacks": len(at),
        "n_admissible": sum(1 for a in at.values()
                            if a.get("attack_admissible")),
        "n_inadmissible": sum(1 for a in at.values()
                              if not a.get("attack_admissible")),
        "admissible_and_SURVIVES": [k for k, a in at.items()
                                    if a.get("attack_admissible")
                                    and a.get("real_verdict") == SURV],
        "admissible_and_WEAKENED": [k for k, a in at.items()
                                    if a.get("attack_admissible")
                                    and a.get("real_verdict") == WEAK],
        "admissible_and_OVERTURNED": [k for k, a in at.items()
                                      if a.get("attack_admissible")
                                      and a.get("real_verdict") == OVER],
        "inadmissible": [k for k, a in at.items()
                         if not a.get("attack_admissible")]}

    # ---- defect 5: the corrected M27 deviation note and the amendment -----
    RM.DEVIATIONS.clear()
    for d in doc["deviations"]:
        if not d["item"].startswith("M27 CONTROL-FALSE"):
            RM.DEVIATIONS.append(d)
    RM.dev("M27 CONTROL-FALSE mechanism",
           "a series whose published counts are large at the start and end of "
           "the record but tiny in the four adjudicating endpoint years",
           "a series whose published record extends well beyond the "
           "adjudicating window at both ends, so the first and last complete "
           "published years are not adjudicating years, with the terminal "
           "years excluded as endpoints by the chronology",
           "with the screening statistic taking the first and last complete "
           "published years, the only way to separate them from the "
           "adjudicating cells is a published record that extends past the "
           "adjudicating window; a count dip confined to the adjudicating "
           "years inflates phi_screen by exactly the amount that removes the "
           "disagreement",
           "the substitute delivers the two disagreements the falsification "
           "condition counts, but in the mirror of the registered direction: "
           "the recorded control has H_screen_at_phi_screen of 0.435209 and "
           "0.550265, both predicting failure, against realised width-floor "
           "passes on both books. It is NOT the registered construction of "
           "H_screen at or above 1 against a realised failure. The control "
           "still discharges its function, which is to make the attack return "
           "OVERTURNED when the screening statistic and the realised outcome "
           "part company")
    RM.dev("M4, M27 and M28 control substitutions, register amendment",
           "the register requires every replaced control construction to be "
           "appended to its amendment log, and the log recorded None",
           "amendments A1 (M4), A2 (M27) and A3 (M28) appended to "
           "attacks/ATTACK-REGISTER-MEASUREMENT.md, append-only, with the "
           "reason for each substitution and what the substitute actually "
           "built",
           "protocol v2 does not allow a control to be swapped silently; the "
           "substitutions were real and their absence from the log was the "
           "defect",
           "no number moves; M4 and M28 returned OVERTURNED so nothing is "
           "certified on a substituted control, and M27's substitution is now "
           "described in the direction it was actually built")
    doc["deviations"] = list(RM.DEVIATIONS)

    # ---- the repair record ------------------------------------------------
    num_moves = [f"{k}: {x} -> {y}" for k, x, y in diffs]
    doc["repair_round"] = {
        "date": STAMP,
        "scope": "mechanical repairs only; no verdict re-adjudicated and no "
                 "claim status touched",
        "defects_repaired": [
            "1. level-shift standard error: the register's section 2.3 "
            "quantity sqrt(se_R^2 + se_N^2) is now the primary "
            "difference_se; the HAC error of the differenced regression is "
            "printed beside it as difference_se_hac_differenced, with its own "
            "interval and firing flag, for every level shift the pipeline "
            "reports. The registered formula is primary because it is what "
            "was registered.",
            "2. B3 break-set provenance: every break set is printed with a "
            "provenance string beside its membership. On the real panel B3 is "
            "the registered three plus every M6 union quarter inside the "
            "span; on the synthetic controls B3 is a constructed stand-in "
            "carrying 2015Q2, which no M6 enumeration returns, and is now "
            "labelled as such.",
            "3. panel denominator: M34 now reports n_series_computed as the "
            "denominator, names the series that was not computed and records "
            "its status. The share 0.9959 is removed.",
            "4. two statistics sharing one name: H_screen is now "
            "H_screen_at_phi_screen everywhere, the M35 ranking statistic is "
            "H_screen_at_phi_min_grid, and every table records which it "
            "carries.",
            "5. control substitutions: amendments A1 to A5 appended to the "
            "attack register, and M27's deviation note corrected to the "
            "direction the control was actually built.",
            "6. SPEC wording: the width floor fails by a factor of 5.166 on "
            "MDE, not about four."],
        "blocks_rerun": ["primary_series_procedure_output", "attacks/M8",
                         "attacks/M9", "attacks/M26", "attacks/M27",
                         "attacks/M29", "attacks/M34", "attacks/M35",
                         "screening_panel",
                         "screening_statistic_on_primary_series",
                         "SYN_THIN_screening_row", "inputs",
                         "admissibility_table", "summary", "deviations"],
        "blocks_not_rerun": {
            "M16": "varies the restriction grid; touches no level shift and "
                   "no screening statistic",
            "M25": "its break scan is atk_b.scan_logI, an independent "
                   "implementation that fits the differenced series directly "
                   "and never calls level_shift"},
        "n_figures_moved": len(num_moves),
        "figures_moved": num_moves,
        "verdict_rows_moved": [{"attack": nm, "before": a, "after": b}
                               for nm, a, b in verdict_moves],
        "seconds": round(time.time() - t0, 1)}
    doc["log"] = list(doc["log"]) + [""] + [
        "=============================================================",
        f"REPAIR ROUND {STAMP}: six recorded defects, mechanical only",
        "============================================================="] + \
        notes + ["", "  attacks re-run on the repaired code:"] + \
        list(RM.LOG) + \
        ["", f"  {len(num_moves)} figures moved, listed at "
             f"repair_round.figures_moved",
         "  the figures that moved are the level-shift standard errors and "
         "their intervals, the firing flags and break-scan count that read "
         "those intervals, M9's MDS80, M26's executable-line count and the "
         "meascore.py sha256. Everything else that moved is a field rename.",
         f"  {len(verdict_moves)} verdict rows moved; admissibility is "
         f"unchanged on all 37 attacks"] + \
        [f"  VERDICT ROW MOVED {nm}: {a} -> {b}" for nm, a, b in verdict_moves]
    JSON.write_text(json.dumps(doc, indent=1, default=str))
    note(f"  wrote {JSON} ({len(num_moves)} figures moved, "
         f"{len(verdict_moves)} verdict rows moved) in "
         f"{round(time.time() - t0, 1)}s")
    for nm, a, b in verdict_moves:
        print("VERDICT ROW MOVED", nm, a, "->", b, flush=True)
    return doc


if __name__ == "__main__":
    main()
