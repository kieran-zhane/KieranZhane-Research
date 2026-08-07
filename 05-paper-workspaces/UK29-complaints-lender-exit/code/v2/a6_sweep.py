"""A6: manuscript numbers against results objects, plus the calendar arithmetic.

Register: attacks/ATTACK-REGISTER-V2.md, Attack A6.

Usage:
  a6_sweep.py                     controls + real sweep against stored objects
  a6_sweep.py --alt <results_dir> additionally sweep against a regenerated tree
                                  (CONTROL-T)
"""

import json
import os
import re
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import v2lib as V  # noqa: E402

CODE = os.path.dirname(HERE)
WS = os.path.dirname(CODE)
MS = os.path.join(WS, "manuscript", "MANUSCRIPT.md")
RESULTS_MD = os.path.join(WS, "RESULTS.md")
OBJECTS = ["panel.json", "headline.json", "attack.json", "support.json",
           "redteam_fixes.json"]
OUT = os.path.join(V.RESULTS, "v2_a6.json")

RELTOL = 5e-3
NPERTURB = 10

SCI = re.compile(r"([0-9]+(?:\.[0-9]+)?)\s*\\times\s*10\^\{(-?[0-9]+)\}")
NUM = re.compile(r"(?<![0-9A-Za-z.^{])"
                 r"([0-9]{1,3}(?:,[0-9]{3})+(?:\.[0-9]+)?|[0-9]+\.[0-9]+|"
                 r"[0-9]+)")


# ------------------------------------------------------------------ leaves

def flatten(obj, path, out):
    if isinstance(obj, dict):
        for k, v in obj.items():
            flatten(v, f"{path}.{k}", out)
    elif isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj):
            flatten(v, f"{path}[{i}]", out)
    elif isinstance(obj, bool):
        return
    elif isinstance(obj, (int, float)) and np.isfinite(obj):
        out.append((float(obj), path))


def load_leaves(resdir):
    leaves = []
    for f in OBJECTS:
        p = os.path.join(resdir, f)
        if not os.path.exists(p):
            continue
        with open(p) as fh:
            flatten(json.load(fh), f[:-5], leaves)
    vals = np.array([v for v, _ in leaves])
    order = np.argsort(vals)
    return vals[order], [leaves[i][1] for i in order]


# -------------------------------------------------------------- extraction

def extract(text):
    """(value, literal, start, context) for every numeric literal."""
    found = []
    masked = list(text)
    for m in SCI.finditer(text):
        v = float(m.group(1)) * (10.0 ** int(m.group(2)))
        found.append((v, m.group(0), m.start()))
        for i in range(m.start(), m.end()):
            masked[i] = " "
    mt = "".join(masked)
    for m in NUM.finditer(mt):
        lit = m.group(1)
        v = float(lit.replace(",", ""))
        found.append((v, lit, m.start()))
    out = []
    for v, lit, s in found:
        lo = max(0, s - 60)
        hi = min(len(text), s + 60)
        out.append({"value": v, "literal": lit, "pos": s,
                    "context": re.sub(r"\s+", " ", text[lo:hi])})
    out.sort(key=lambda d: d["pos"])
    return out


def decimals(lit):
    lit = lit.replace(",", "")
    if "\\times" in lit:
        base = lit.split("\\times")[0].strip()
        return len(base.split(".")[1]) if "." in base else 0
    return len(lit.split(".")[1]) if "." in lit else 0


def display_ok(leaf, item):
    """Does the leaf round to the printed literal at the printed precision?"""
    lit = item["literal"]
    if "\\times" in lit:
        m = SCI.match(lit)
        base = float(m.group(1))
        ex = int(m.group(2))
        d = decimals(lit)
        return round(leaf / (10.0 ** ex), d) == round(base, d)
    d = decimals(lit)
    return round(leaf, d) == round(float(lit.replace(",", "")), d)


def sweep(items, vals, paths):
    res = []
    for it in items:
        v = it["value"]
        j = int(np.searchsorted(vals, v))
        best, bestp, bestd = None, None, np.inf
        for k in (j - 1, j, j + 1):
            if 0 <= k < len(vals):
                d = abs(vals[k] - v)
                if d < bestd:
                    bestd, best, bestp = d, float(vals[k]), paths[k]
        denom = max(abs(v), 1e-12)
        rel = bestd / denom if best is not None else np.inf
        r = dict(it)
        r["nearest"] = best
        r["nearest_path"] = bestp
        r["rel"] = float(rel)
        r["matched"] = bool(rel <= RELTOL)
        r["display_ok"] = bool(r["matched"] and display_ok(best, it))
        res.append(r)
    return res


# ------------------------------------------------------------ the calendar

def calendar_gaps():
    cc = V.load_panel()
    ev, exrows, post = V.build_events(cc)
    rows = []
    for k, v in ev.items():
        pre = v["pre_indices"]
        exit_year = v["exit_year"]
        for h in (0, 4):
            if len(pre) <= h:
                continue
            i = int(pre[-1 - h])
            ey, em = cc.at[i, "end_year"], cc.at[i, "end_month"]
            src = "window"
            if not np.isfinite(ey) or not np.isfinite(em):
                ny, nm = V.L.nominal_end(cc.at[i, "period"])
                ey, em = ny, nm
                src = "nominal_period_end"
            gap = (exit_year - int(ey)) * 12 + (1 - int(em))
            rows.append({"key": k, "h": h, "period": cc.at[i, "period"],
                         "end_year": int(ey), "end_month": int(em),
                         "months": float(cc.at[i, "months"]),
                         "end_src": src, "exit_year": exit_year,
                         "gap_months": int(gap)})
    return rows


def naming_floor_check():
    """Section 5.4: does a final return of at least 1,000 received sit at or
    above twice the six-month naming floor 'on any window'?"""
    cc = V.load_panel()
    last = (cc.sort_values("pidx").groupby("nk", as_index=False).tail(1))
    ev, exrows, post = V.build_events(cc)
    exfirms = {cc.at[i, "nk"] for i in exrows}
    gone = last[(last["pidx"] < cc["pidx"].max())
                & (~last["nk"].isin(exfirms))]
    big = gone[gone["received"] >= 1000]
    return {"disappearances_unverified": int(len(gone)),
            "restricted_ge_1000": int(len(big)),
            "restricted_on_twelve_month_windows": int((big["months"] >= 12)
                                                      .sum()),
            "twelve_month_floor": 1000, "six_month_floor": 500,
            "claim_false_for_twelve_month_rows":
                bool((big["months"] >= 12).sum() > 0)}


# -------------------------------------------------------------- the verdict

def verdict(abs_items, other_items, min_gap):
    abs_bad = [r for r in abs_items if not r["matched"] or not r["display_ok"]]
    oth_bad = [r for r in other_items
               if not r["matched"] or not r["display_ok"]]
    if abs_bad:
        return "OVERTURNED", abs_bad, oth_bad
    if min_gap < 24:
        return "OVERTURNED", abs_bad, oth_bad
    if 1 <= len(oth_bad) <= 5:
        return "WEAKENED", abs_bad, oth_bad
    if len(oth_bad) == 0:
        return "SURVIVES", abs_bad, oth_bad
    return "WEAKENED", abs_bad, oth_bad


def split_abstract(text):
    a = text.index("## Abstract")
    b = text.index("## 1 Introduction")
    return text[a:b], text[:a] + text[b:]


def main():
    with open(MS) as fh:
        ms = fh.read()
    abstract, rest = split_abstract(ms)
    vals, paths = load_leaves(V.RESULTS)
    print(f"leaves: {len(vals)} from {len(OBJECTS)} results objects")

    a_items = extract(abstract)
    o_items = extract(rest)
    print(f"manuscript literals: abstract {len(a_items)}, elsewhere "
          f"{len(o_items)}")

    # ------------------------------------------------------------ CONTROL-F
    rng = np.random.default_rng(0)
    idx = rng.choice(len(o_items), size=NPERTURB, replace=False)
    factors = 1.0 + rng.uniform(0.01, 0.20, NPERTURB) * rng.choice(
        [-1.0, 1.0], NPERTURB)
    base = sweep([o_items[int(i)] for i in idx], vals, paths)
    flagged = 0
    detail = []
    for j, i in enumerate(idx):
        it = dict(o_items[int(i)])
        it["value"] = it["value"] * factors[j]
        r = sweep([it], vals, paths)[0]
        was_clean = base[j]["matched"] and base[j]["display_ok"]
        now_flag = (not r["matched"]) or (not r["display_ok"])
        if now_flag:
            flagged += 1
        detail.append({"literal": o_items[int(i)]["literal"],
                       "factor": float(factors[j]),
                       "clean_matched": bool(was_clean),
                       "perturbed_flagged": bool(now_flag)})
    print(f"CONTROL-F: {flagged}/{NPERTURB} perturbed numbers flagged "
          f"(need >=9)")

    out = {"seed": 0, "reltol": RELTOL, "leaves": int(len(vals)),
           "control_F": {"flagged": flagged, "need": 9,
                         "detail": detail, "passes": bool(flagged >= 9)}}

    # -------------------------------------------------------------- the real
    a_res = sweep(a_items, vals, paths)
    o_res = sweep(o_items, vals, paths)
    gaps = calendar_gaps()
    g4 = [g["gap_months"] for g in gaps if g["h"] == 4]
    g0 = [g["gap_months"] for g in gaps if g["h"] == 0]
    min4 = min(g4)
    v, abad, obad = verdict(a_res, o_res, min4)
    print(f"abstract unmatched/rounding-fail: {len(abad)}; elsewhere "
          f"{len(obad)}; min h=4 gap {min4} months -> {v}")
    for r in abad:
        print(f"  ABSTRACT {r['literal']}  nearest {r['nearest']} "
              f"({r['nearest_path']}) rel {r['rel']:.3g}")

    out["real"] = {
        "abstract_literals": len(a_res),
        "abstract_unmatched": [
            {k: r[k] for k in ("literal", "value", "nearest", "nearest_path",
                               "rel", "matched", "display_ok", "context")}
            for r in abad],
        "other_literals": len(o_res),
        "other_unmatched_count": len(obad),
        "other_unmatched": [
            {k: r[k] for k in ("literal", "value", "nearest", "nearest_path",
                               "rel", "matched", "display_ok", "context")}
            for r in obad[:80]],
        "calendar": {"h4_gaps": {g["key"]: g["gap_months"]
                                 for g in gaps if g["h"] == 4},
                     "h0_gaps": {g["key"]: g["gap_months"]
                                 for g in gaps if g["h"] == 0},
                     "min_h4_gap_months": int(min4),
                     "min_h0_gap_months": int(min(g0)),
                     "rows": gaps},
        "naming_floor": naming_floor_check(),
        "verdict": v,
    }

    # ------------------------------------------------------- named checks
    named = {}
    for tag, needle in (("bigbook_p_3.7e-07", "3.7"),
                        ("rowlevel_null_max_1.12", "1.12"),
                        ("fos_rows_6696", "6,696"),
                        ("fos_bc_uphold_2651", "2,651")):
        inms = needle in ms
        with open(RESULTS_MD) as fh:
            rmd = fh.read()
        named[tag] = {"in_manuscript": bool(inms),
                      "in_RESULTS_md": bool(needle in rmd)}
    hits = []
    for target in (3.7e-07, 1.12, 6696.0, 2651.0):
        j = int(np.searchsorted(vals, target))
        cand = [(abs(vals[k] - target), paths[k])
                for k in (j - 1, j, j + 1) if 0 <= k < len(vals)]
        cand.sort()
        hits.append({"target": target,
                     "nearest": cand[0][1] if cand else None,
                     "abs_diff": float(cand[0][0]) if cand else None})
    named["nearest_leaf_for_each"] = hits
    out["real"]["named_checks"] = named

    # ------------------------------------------------- CONTROL-T (optional)
    if "--alt" in sys.argv:
        alt = sys.argv[sys.argv.index("--alt") + 1]
        av, ap = load_leaves(alt)
        a2 = sweep(a_items, av, ap)
        o2 = sweep(o_items, av, ap)
        ab2 = [r for r in a2 if not r["matched"] or not r["display_ok"]]
        ob2 = [r for r in o2 if not r["matched"] or not r["display_ok"]]
        new_a = [r["literal"] for r in ab2
                 if r["literal"] not in {x["literal"] for x in abad}]
        new_o = [r["literal"] for r in ob2
                 if r["literal"] not in {x["literal"] for x in obad}]
        print(f"CONTROL-T: regenerated tree leaves {len(av)}; new abstract "
              f"flags {len(new_a)}, new other flags {len(new_o)}")
        out["control_T"] = {
            "alt_dir": alt, "alt_leaves": int(len(av)),
            "abstract_flags": len(ab2), "other_flags": len(ob2),
            "new_abstract_flags": new_a, "new_other_flags": new_o[:40],
            "nondeterminism_detected": bool(new_a or new_o),
            "passes": bool(not new_a)}
        out["admissible"] = bool(out["control_F"]["passes"]
                                 and out["control_T"]["passes"])
    else:
        out["admissible"] = None

    with open(OUT, "w") as fh:
        json.dump(out, fh, indent=2, default=str)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
