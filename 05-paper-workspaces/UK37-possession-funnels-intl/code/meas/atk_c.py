"""Attacks M26 to M37 of attacks/ATTACK-REGISTER-MEASUREMENT.md."""

import ast
import hashlib
import inspect
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import meascore as M                                             # noqa: E402
import syn as S                                                  # noqa: E402
import atk_a as A                                                # noqa: E402

OVER, WEAK, SURV = "OVERTURNED", "WEAKENED", "SURVIVES"
res = A.res
TOKENS = ["mlar", "fca", "cbi", "ireland", "irish", "second charge", "1.7"]


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def executable_lines(path):
    """Source with docstrings and comments removed."""
    src = Path(path).read_text()
    tree = ast.parse(src)
    doc_lines = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef,
                             ast.ClassDef)):
            if (node.body and isinstance(node.body[0], ast.Expr)
                    and isinstance(node.body[0].value, ast.Constant)
                    and isinstance(node.body[0].value.value, str)):
                d = node.body[0]
                for ln in range(d.lineno, (d.end_lineno or d.lineno) + 1):
                    doc_lines.add(ln)
    out = []
    for i, line in enumerate(src.splitlines(), start=1):
        if i in doc_lines:
            continue
        code = line.split("#")[0]
        if code.strip():
            out.append((i, code))
    return out


# ================================================================== M26
def m26(case):
    path = case["module_path"]
    d1, d2 = case["sha_before"], case["sha_after"]
    hits = []
    for ln, code in executable_lines(path):
        low = code.lower()
        for t in TOKENS:
            if t in low:
                hits.append({"line": ln, "token": t, "code": code.strip()[:120]})
    reach = case["reachability"]
    missing = [s for s in M.TERMINAL_STATES if s not in reach.values()]
    ctrl = case["control_verdicts"]
    failed = {k: v for k, v in ctrl.items() if not v["pass"]}
    v = SURV
    if d1 != d2 or hits or missing or failed:
        v = OVER
    elif case.get("needs_extra_config"):
        v = WEAK
    return res(v, module=str(path), sha256_before=d1, sha256_after=d2,
               sha256_identical=bool(d1 == d2),
               token_hits_in_executable_lines=hits,
               n_executable_lines=len(executable_lines(path)),
               reachability=reach, unreachable_states=missing,
               control_verdicts=ctrl, failed_controls=list(failed))


# ================================================================== M27
def m27(case):
    sig = list(inspect.signature(M.h_screen).parameters)
    bad_args = [p for p in sig
                if re.search(r"segment|window|chronolog|document|book|pre|post",
                             p, re.I)]
    rows = []
    for r in case["demonstration"]:
        rows.append({"series": r["name"],
                     "H_screen_at_phi_screen": r["H_screen_at_phi_screen"],
                     "predicted": r["predicted"],
                     "realised": r["realised"],
                     "agrees": bool(r["predicted"] == r["realised"])})
    dis = [r for r in rows if not r["agrees"]]
    comp = case["comparability"]
    a, b = comp["COMP"]["H_a"], comp["COMP"]["H_b"]
    comp_gap = abs(a - b) / max(min(a, b), 1e-12)
    v = SURV
    if len(dis) >= 2 or bad_args or comp_gap > 0.25:
        v = OVER
    elif len(dis) == 1:
        v = WEAK
    return res(v, h_screen_signature=sig, disallowed_arguments=bad_args,
               agreement_table=rows,
               agreement_table_carries="H_screen_at_phi_screen",
               n_disagreements=len(dis),
               comparability=comp,
               comparability_carries="H_screen_at_phi_screen",
               comparability_relative_gap=M.rnd(comp_gap, 6))


# ================================================================== M28
def m28(case):
    v = SURV
    per = case["panels"]
    same = [p for p in per if p["verdict_documentation"] == p["verdict_break"]]
    if len(same) == len(per):
        v = OVER
    elif same:
        v = WEAK
    return res(v, panels=per, n_panels=len(per),
               n_panels_with_identical_verdicts=len(same))


# ================================================================== M29
def m29(case):
    rows = case["series"]
    tab = {"event_pass_width_pass": 0, "event_pass_width_fail": 0,
           "event_fail_width_pass": 0, "event_fail_width_fail": 0}
    for r in rows:
        e = "pass" if r["event_floor"] else "fail"
        w = "pass" if r["width_floor"] else "fail"
        tab[f"event_{e}_width_{w}"] += 1
    fail_any = [r for r in rows if not (r["event_floor"] and r["width_floor"])]
    sole_width = [r for r in rows if r["event_floor"] and not r["width_floor"]]
    v = SURV
    if tab["event_fail_width_pass"] >= 1:
        v = OVER
    elif fail_any and len(sole_width) < 0.5 * len(fail_any):
        v = OVER
    elif not case.get("finer_grain_run", True):
        v = WEAK
    return res(v, cross_tabulation=tab, n_series=len(rows),
               n_failing_any_floor=len(fail_any),
               n_width_floor_sole_failure=len(sole_width),
               finer_grain_run=bool(case.get("finer_grain_run", True)),
               table_carries=("the width_floor column and every "
                              "H_screen_at_phi_screen value below are "
                              "evaluated at phi_screen; this table does NOT "
                              "carry H_screen_at_phi_min_grid"),
               series=rows[:400])


# ================================================================== M30
def m30(case):
    rec = case["reconciliation"]
    bad = rec["n_cells_failing"] / max(rec["n_cells"], 1)
    miss = case["missing_endpoint_cells"]
    v = SURV
    if bad > 0.05 or miss or not case["numerator_is_a_flow"]:
        v = OVER
    elif case.get("format_collapse_relative_change") is not None \
            and case["format_collapse_relative_change"] > 0.20:
        v = WEAK
    return res(v, reconciliation=rec,
               share_of_cells_failing=M.rnd(bad, 6),
               missing_endpoint_cells=miss,
               numerator_is_a_flow=bool(case["numerator_is_a_flow"]),
               flow_check=case.get("flow_check"),
               cell_presence=case.get("cell_presence"),
               format_collapse_relative_change=case.get(
                   "format_collapse_relative_change"))


# ================================================================== M31
QTOK = [re.compile(r"Q\s*[1-4]\s*20\d\d", re.I),
        re.compile(r"20\d\d\s*Q\s*[1-4]", re.I)]
MONTH_RE = re.compile(
    r"\b(january|february|march|april|may|june|july|august|september|"
    r"october|november|december)\w*\s+20\d\d\b", re.I)


def quoted_token_ok(quote):
    if any(p.search(quote) for p in QTOK):
        return True
    return bool(MONTH_RE.search(quote))


def m31(case):
    entries = case["chronology"]["entries"]
    out = []
    for e in entries:
        q = e.get("quotation", "")
        ok = bool(q) and quoted_token_ok(q) and len(q.split()) <= 15 \
            and all(e.get(f) for f in ("publication_title", "publication_date",
                                       "page", "assigned_quarter"))
        out.append({"id": e.get("id"), "class": e.get("class"),
                    "quotation": q[:120], "passes": ok})
    crit = [o for o in out if o["class"] == "SEGMENTATION-CRITICAL"]
    per = [o for o in out if o["class"] == "PERIPHERAL"]
    crit_fail = [o for o in crit if not o["passes"]]
    per_fail = [o for o in per if not o["passes"]]
    sha_ok = bool(case["sha_recorded_before_panel_load"])
    v = SURV
    if crit_fail or not crit or not sha_ok:
        v = OVER
    elif per and len(per_fail) / len(per) > 0.30:
        v = WEAK
    return res(v, entries=out, n_entries=len(out),
               n_segmentation_critical=len(crit),
               n_segmentation_critical_failing=len(crit_fail),
               peripheral_failure_rate=M.rnd(
                   len(per_fail) / len(per), 4) if per else None,
               chronology_sha256=case["chronology"].get("sha256"),
               sha_recorded_before_panel_load=sha_ok)


# ================================================================== M32
def m32(case):
    ctrl = case["control_verdicts"]
    failed = [k for k, v in ctrl.items() if not v["pass"]]
    tiling = case["tiling_residual"]
    raised = case["raised"]
    st = case["state"]
    det = case["deterministic"]
    v = SURV
    if failed or (tiling is not None and tiling > M.TILING_TOLERANCE) \
            or raised or st not in M.TERMINAL_STATES or not det:
        v = OVER
    return res(v, control_verdicts=ctrl, failed_controls=failed,
               tiling_residual=tiling, raised=raised, state=st,
               deterministic_across_two_runs=bool(det),
               detail=case.get("detail"))


# ================================================================== M33
def m33(case):
    states = {r["series"]: r["state"] for r in case["demonstration"]}
    card = len({s for s in states.values()})
    v = SURV
    if card <= 1:
        v = OVER
    return res(v, states=states, cardinality=card,
               reasons={r["series"]: r.get("reason")
                        for r in case["demonstration"]},
               note=("cardinality is counted over the five-element terminal "
                     "state enumeration only, never over failing floors, "
                     "reason strings or phi"))


# ================================================================== M34
def m34(case):
    rows = case["series"]
    # the denominator is the set of series actually computed, never the set
    # assembled: a computed numerator over an uncomputed denominator is not a
    # share of anything.
    computed = [r for r in rows if r.get("status") == "computed"
                and r["H_screen_at_phi_min_grid"] is not None]
    uncomputed = [{"name": r["name"], "publisher": r["publisher"],
                   "status": r.get("status"), "phi_screen": r.get("phi_screen"),
                   "H_screen_at_phi_screen": r.get("H_screen_at_phi_screen"),
                   "H_screen_at_phi_min_grid": r.get(
                       "H_screen_at_phi_min_grid")}
                  for r in rows if r not in computed]
    pmins = [r["phi_min_grid"] for r in computed
             if r["phi_min_grid"] is not None]
    med = float(np.median(pmins)) if pmins else None
    q1 = float(np.percentile(pmins, 25)) if pmins else None
    q3 = float(np.percentile(pmins, 75)) if pmins else None
    below = [r for r in computed if r["H_screen_at_phi_min_grid"] < 1.0]
    pmaxs = [r["phi_max_grid"] for r in computed
             if r["phi_max_grid"] is not None]
    v = SURV
    if med is None or med < 5 or len(below) < 0.5 * len(computed):
        v = OVER
    elif med < 18.132:
        v = WEAK
    return res(v, n_series_assembled=len(rows),
               n_series_computed=len(computed),
               n_series_not_computed=len(uncomputed),
               series_not_computed=uncomputed,
               denominator="computed series only",
               phi_min_grid_median=M.rnd(med, 5),
               phi_min_grid_q1=M.rnd(q1, 5), phi_min_grid_q3=M.rnd(q3, 5),
               phi_max_grid_median=M.rnd(float(np.median(pmaxs)), 5)
               if pmaxs else None,
               n_H_screen_at_phi_min_grid_below_one=len(below),
               width_floor_statement=f"{len(below)} of {len(computed)} "
                                     f"computed series",
               share_over_computed_series=M.rnd(
                   len(below) / max(len(computed), 1), 4),
               table_carries=("H_screen_at_phi_screen and "
                              "H_screen_at_phi_min_grid are separate columns; "
                              "the width-floor count above is on "
                              "H_screen_at_phi_min_grid"),
               series=rows)


# ================================================================== M35
def m35(case):
    rows = case["series"]
    name = case["target"]
    hs = {r["name"]: r["H_screen_at_phi_min_grid"] for r in rows
          if r["H_screen_at_phi_min_grid"] is not None}
    if name not in hs:
        return res(OVER, reason="target series absent from the panel")
    vals = np.array(list(hs.values()), float)
    q1, q3 = np.percentile(vals, 25), np.percentile(vals, 75)
    iqr = q3 - q1
    lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    x = hs[name]
    order = sorted(hs, key=hs.get)
    rank = order.index(name) + 1
    is_extreme = bool(x == vals.min() or x == vals.max())
    outside = bool(x < lo or x > hi)
    lopo = case.get("leave_one_publisher_out", {})
    moved = [k for k, r in lopo.items() if abs(r - rank) > 2]
    v = SURV
    if is_extreme or outside:
        v = OVER
    elif moved:
        v = WEAK
    return res(v, target=name, H_screen_at_phi_min_grid=M.rnd(x, 6),
               ranked_on="H_screen_at_phi_min_grid, NOT "
                         "H_screen_at_phi_screen",
               rank=rank,
               n_series=len(vals), panel_median=M.rnd(float(np.median(vals)), 6),
               q1=M.rnd(float(q1), 6), q3=M.rnd(float(q3), 6),
               iqr=M.rnd(float(iqr), 6),
               tukey_fence=[M.rnd(float(lo), 6), M.rnd(float(hi), 6)],
               is_panel_extremum=is_extreme, outside_fence=outside,
               leave_one_publisher_out_ranks=lopo,
               ranks_moving_more_than_two=moved)


# ================================================================== M36
CTRL_TRUE_PAT = re.compile(
    r"(claim[^.\n]{0,20}(is\s+)?TRUE|control[- ]true|true by construction)"
    r"[^.\n]{0,200}(SURVIVES|must not (fire|return OVERTURNED))", re.I)


def m36(case):
    rec = case["recorded"]
    flags_ok = (rec["control_true_verdict"] == "OVERTURNED"
                and rec["control_true_fires"] is False
                and rec["admissible"] is True)
    proto_hits = [s for s in case["protocol_sentences"] if CTRL_TRUE_PAT.search(s)]
    reg_hits = case["register_true_control_hits"]
    if proto_hits:
        cls = "PROTOCOL"
    elif reg_hits:
        cls = "REGISTER"
    else:
        cls = "NEITHER"
    v = SURV
    if cls == "NEITHER" or not flags_ok:
        v = OVER
    elif cls == "REGISTER":
        v = WEAK
    return res(v, recorded=rec, recorded_flags_match_claim=bool(flags_ok),
               protocol_sentences_requiring_a_claim_true_control=proto_hits,
               register_claim_true_control_hits=reg_hits,
               classification=cls)


# ================================================================== M37
def m37(case):
    sweep = case["intensity_sweep"]
    xs = np.array([s["ratio"] for s in sweep], float)
    ys = np.array([s["ln_rho_full"] for s in sweep], float)
    lx = np.log(xs)
    cross = None
    for i in range(len(xs) - 1):
        if ys[i] == 0.0:
            cross = float(xs[i])
            break
        if ys[i] * ys[i + 1] < 0:
            w = -ys[i] / (ys[i + 1] - ys[i])
            cross = float(np.exp(lx[i] + w * (lx[i + 1] - lx[i])))
            break
    if cross is None:
        j = int(np.argmin(np.abs(ys)))
        cross = float(xs[j]) if abs(ys[j]) < 1e-9 else None
    stock = case["stock_sweep"]
    signs = {np.sign(round(s["ln_rho_full"], 9)) for s in stock}
    signs.discard(0.0)
    stock_sign_change = len(signs) > 1
    reg_ok = bool(case["register_apparent_confirmation_quote"])
    dist = abs(cross - 1.00) if cross is not None else np.inf
    # the register's two bands overlap on (0.02, 0.10]: OVERTURNED above 0.02
    # and WEAKENED between 0.02 and 0.10. The narrower band governs inside it.
    v = SURV
    if dist > 0.10 or stock_sign_change or not reg_ok:
        v = OVER
    elif dist > 0.02:
        v = WEAK
    return res(v, recorded_headlines=case["recorded_headlines"],
               register_apparent_confirmation_quote=case[
                   "register_apparent_confirmation_quote"],
               intensity_sweep=sweep, zero_crossing_ratio=M.rnd(cross, 6)
               if cross is not None else None,
               distance_from_unity=M.rnd(dist, 6) if np.isfinite(dist) else None,
               stock_sweep=stock,
               stock_sweep_sign_changes=bool(stock_sign_change))
