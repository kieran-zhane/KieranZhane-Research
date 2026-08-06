"""A3. Recipe completeness: can a third party actually pin the frame.

P is derived by inspect.signature from the frame-building entry point named in
Appendix C and code/README (gse_freddie), never listed. P* is the subset that
demonstrably changes a rebuilt origination quarter. M counts the members of P*
not pinned in the shipped documents D.

Controls (checker unchanged):
  PC1 one currently pinned member deleted from a temp SPLIT_RULE.json copy
                                                (claim false, must OVERTURN, M+1)
  PC2 temp SPLIT_RULE.json augmented with all of P*  (claim true, must SURVIVE, M=0)
"""
from __future__ import annotations

import inspect
import json
import re
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import v2_common as C  # noqa: E402

sys.path.insert(0, str(C.SHARED / "code"))
import gse_freddie as g  # noqa: E402

RAW = C.WS.parents[1] / "02-datasets" / "Freddie Data"
QUARTER = "2000Q1"  # smallest fully matured origination quarter in the archive
DOCS = [C.WS / "data" / "processed" / "SPLIT_RULE.json",
        C.WS / "SPLITS.md",
        C.WS / "code" / "README.md",
        C.WS / "manuscript" / "MANUSCRIPT.md"]


# ---------------------------------------------------------------- step 1: P
def derive_P():
    """Keyword parameters of the frame-building entry point plus the module
    constants their defaults resolve to. Nothing hand-listed."""
    entry = [g.build_modelling_frame, g.read_origination, g.read_performance]
    consts = {id(v): k for k, v in vars(g).items() if k.isupper()}
    P = {}
    for fn in entry:
        for name, par in inspect.signature(fn).parameters.items():
            if par.default is inspect.Parameter.empty:
                continue
            P[name] = {"param": name, "value": par.default,
                       "const": consts.get(id(par.default)),
                       "fn": fn.__name__}
    return P


# ------------------------------------------------- step 2: P* by perturbation
def perturb(value):
    """A neighbouring admissible value, chosen by type, not by parameter name."""
    if isinstance(value, bool):
        return (not value), "bool flip"
    if isinstance(value, int):
        return value + 1, "int + 1"
    if isinstance(value, (frozenset, set)):
        v = sorted(value)
        return type(value)(v[:-1]), "drop last element"
    if isinstance(value, (list, tuple)):
        v = list(value)
        if v and isinstance(v[0], tuple) and len(v[0]) == 3:
            lo, hi, nm = v[0]
            v[0] = (lo, lo, nm)
            return v, "collapse first interval to its start"
        return v[:-1], "drop last element"
    return value, "no admissible neighbour"


def frame_differs(a: pd.DataFrame, b: pd.DataFrame) -> bool:
    if list(a.columns) != list(b.columns) or len(a) != len(b):
        return True
    for c in a.columns:
        s1, s2 = a[c], b[c]
        if not s1.astype("object").fillna("<NA>").equals(s2.astype("object").fillna("<NA>")):
            return True
    return False


# ------------------------------------------------------ step 3: pinning check
def _tokens(value):
    """Whole-token literals whose joint presence would fix the value."""
    if isinstance(value, bool):
        return []
    if isinstance(value, int):
        return [str(value)]
    if isinstance(value, (list, tuple, set, frozenset)):
        out = []
        for el in value:
            if isinstance(el, tuple):
                out.extend(str(x) for x in el)
            else:
                out.append(str(el))
        return out
    return [str(value)]


def _present(tok: str, text: str) -> bool:
    if re.fullmatch(r"-?\d+", tok):
        return re.search(rf"(?<![\d.]){re.escape(tok)}(?![\d.])", text) is not None
    return tok in text


def pinned(rec, text: str):
    if rec["param"] in text:
        return True, f"param name {rec['param']!r}"
    if rec["const"] and rec["const"] in text:
        return True, f"constant name {rec['const']!r}"
    toks = _tokens(rec["value"])
    if toks and all(_present(t, text) for t in toks):
        return True, f"all {len(toks)} value tokens present"
    return False, "not pinned"


def doc_text(rule_override: str | None = None) -> str:
    parts = []
    for p in DOCS:
        parts.append(rule_override if (rule_override is not None
                                       and p.name == "SPLIT_RULE.json") else p.read_text())
    return "\n".join(parts)


def count_M(Pstar, text):
    misses, hits = [], []
    for rec in Pstar:
        ok, why = pinned(rec, text)
        (hits if ok else misses).append({"param": rec["param"], "const": rec["const"],
                                         "why": why})
    return len(misses), misses, hits


def main() -> int:
    P = derive_P()
    print(f"P derived: {sorted(P)}", flush=True)

    qs = g.discover_files(RAW)
    q = [x for x in qs if x.key == QUARTER][0]
    orig = g.read_origination(q.origination)
    perf = g.read_performance(q.performance)
    base_kw = {"keep_diagnostics": True}  # the setting the shipped frame was built with
    base = g.build_modelling_frame(orig, perf, **base_kw)
    print(f"baseline rebuild {QUARTER}: {base.shape}", flush=True)

    Pstar, effects = [], {}
    for name, rec in P.items():
        # Perturb from the value the SHIPPED FRAME was actually built with, which
        # is the signature default unless the build overrides it.
        effective = base_kw.get(name, rec["value"])
        newval, how = perturb(effective)
        if newval == effective:
            effects[name] = f"no admissible neighbour ({how})"
            continue
        kw = dict(base_kw)
        if rec["fn"] != "build_modelling_frame":
            try:
                perf_alt = g.read_performance(q.performance, usecols=newval)
                alt = g.build_modelling_frame(orig, perf_alt, **kw)
                diff = frame_differs(base, alt)
                effects[name] = f"{how} -> quarter {'DIFFERS' if diff else 'identical'}"
                if diff:
                    Pstar.append(rec)
            except Exception as exc:
                effects[name] = (f"{how} raised {type(exc).__name__}; not an admissible "
                                 "neighbour, excluded from P* conservatively")
            print(f"  {name}: {effects[name]}", flush=True)
            continue
        kw[name] = newval
        try:
            alt = g.build_modelling_frame(orig, perf, **kw)
            diff = frame_differs(base, alt)
        except Exception as exc:
            effects[name] = f"perturbation raised {type(exc).__name__}; not admissible"
            continue
        effects[name] = f"{how} -> quarter {'DIFFERS' if diff else 'identical'}"
        if diff:
            Pstar.append(rec)
        print(f"  {name}: {effects[name]}", flush=True)

    names = [r["param"] for r in Pstar]
    print(f"P* (frame-determining, demonstrated) = {names}", flush=True)

    text = doc_text()
    M, misses, hits = count_M(Pstar, text)

    # PC1: delete one currently pinned member from a temp SPLIT_RULE.json copy.
    rule_text = (C.WS / "data" / "processed" / "SPLIT_RULE.json").read_text()
    pc1 = {"passed": False, "detail": []}
    for rec in Pstar:
        ok, _ = pinned(rec, text)
        if not ok:
            continue
        stripped = rule_text
        for tok in [rec["param"]] + ([rec["const"]] if rec["const"] else []) + _tokens(rec["value"]):
            stripped = stripped.replace(str(tok), "")
        M1, _, _ = count_M(Pstar, doc_text(stripped))
        pc1["detail"].append({"deleted": rec["param"], "M": M1, "M_base": M})
        if M1 == M + 1:
            pc1["passed"] = True
            pc1["member"] = rec["param"]
    print(f"PC1 (claim false): passed={pc1['passed']} {pc1['detail']}", flush=True)

    # PC2: temp SPLIT_RULE.json augmented with every member of P* and its value.
    aug = json.loads(rule_text)
    aug["rule"]["_a3_augmented_pins"] = {
        r["param"]: (sorted(r["value"]) if isinstance(r["value"], (set, frozenset))
                     else r["value"]) for r in Pstar}
    M2, _, _ = count_M(Pstar, doc_text(json.dumps(aug, indent=2, default=str)))
    pc2 = {"passed": M2 == 0, "M": M2}
    print(f"PC2 (claim true): passed={pc2['passed']} M={M2}", flush=True)

    admissible = bool(pc1["passed"] and pc2["passed"])
    if not admissible:
        verdict = "INADMISSIBLE"
    elif M >= 1:
        verdict = "OVERTURNED"
    else:
        rule_only = (C.WS / "data" / "processed" / "SPLIT_RULE.json").read_text()
        all_in_rule = all(pinned(r, rule_only)[0] for r in Pstar)
        verdict = "SURVIVES" if all_in_rule else "WEAKENED"

    out = {"quarter": QUARTER, "P": sorted(P), "P_star": names, "effects": effects,
           "M": M, "misses": misses, "hits": hits,
           "PC1": pc1, "PC2": pc2, "admissible": admissible, "verdict": verdict}
    print(f"A3 M={M} misses={[m['param'] for m in misses]} verdict={verdict}", flush=True)
    (C.SCRATCH / "a3_result.json").write_text(json.dumps(out, indent=2, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
