"""A1 step 1: derive the candidate space by ast-parsing the paper's pipeline.

Runs BEFORE anything is fitted. Writes attacks/derived_space.json.

Collects, per the register:
 (a) every literal list/tuple/set/dict/range that is the iterable of a `for`
     whose body contains a call to an odds-ratio fitting routine,
 (b) every keyword argument of such a routine whose default is a bool or a
     literal,
 (c) every named constant used in a comparison that subsets the event set or
     the control set.
"""

import ast
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
WS = os.path.dirname(CODE)
ATTACKS = os.path.join(WS, "attacks")

FILES = ["01_panel.py", "02_headline.py", "03_attack.py", "04_support.py",
         "9x_redteam_fixes.py", "uk29lib.py"]

# Seed fitters: the library calls that actually fit a logit.
SEED_FITTERS = {"Logit", "newton_logit", "firth_logit"}


def call_names(node):
    out = set()
    for n in ast.walk(node):
        if isinstance(n, ast.Call):
            f = n.func
            if isinstance(f, ast.Name):
                out.add(f.id)
            elif isinstance(f, ast.Attribute):
                out.add(f.attr)
    return out


def literal_of(node):
    """Return (kind, levels) if the node is a literal iterable or a range of
    literals, else None."""
    if isinstance(node, (ast.List, ast.Tuple, ast.Set)):
        try:
            return (type(node).__name__.lower(), [ast.literal_eval(e)
                                                  for e in node.elts])
        except Exception:
            return (type(node).__name__.lower(), None)
    if isinstance(node, ast.Dict):
        try:
            return ("dict", [ast.literal_eval(k) for k in node.keys])
        except Exception:
            return ("dict", None)
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) \
            and node.func.id == "range":
        try:
            args = [ast.literal_eval(a) for a in node.args]
            return ("range", list(range(*args)))
        except Exception:
            return ("range", None)
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) \
            and node.func.attr in ("items", "keys", "values"):
        return literal_of(node.func.value)
    return None


def main():
    trees, srcs = {}, {}
    for f in FILES:
        pth = os.path.join(CODE, f)
        with open(pth) as fh:
            src = fh.read()
        srcs[f] = src
        trees[f] = ast.parse(src, filename=f)

    # ---- fixed point: functions whose body reaches a seed fitter are fitters
    fitters = set(SEED_FITTERS)
    funcs = {}
    for f, t in trees.items():
        for n in ast.walk(t):
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                funcs[(f, n.name)] = n
    changed = True
    while changed:
        changed = False
        for (f, name), n in funcs.items():
            if name in fitters:
                continue
            if call_names(n) & fitters:
                fitters.add(name)
                changed = True

    # ---- module-level literal bindings, for `for x in NAME`
    bindings = {}
    for f, t in trees.items():
        for n in t.body:
            if isinstance(n, ast.Assign) and len(n.targets) == 1 \
                    and isinstance(n.targets[0], ast.Name):
                lit = literal_of(n.value)
                if lit is not None:
                    bindings[(f, n.targets[0].id)] = lit

    # ---- (a) for-loops over literals whose body fits an odds ratio
    loops = []
    for f, t in trees.items():
        for n in ast.walk(t):
            if not isinstance(n, ast.For):
                continue
            body_calls = set()
            for b in n.body:
                body_calls |= call_names(b)
            if not (body_calls & fitters):
                continue
            lit = literal_of(n.iter)
            if lit is None and isinstance(n.iter, ast.Name):
                lit = bindings.get((f, n.iter.id))
            if lit is None and isinstance(n.iter, ast.Call) \
                    and isinstance(n.iter.func, ast.Attribute) \
                    and isinstance(n.iter.func.value, ast.Name):
                lit = bindings.get((f, n.iter.func.value.id))
            if lit is None:
                loops.append({"file": f, "line": n.lineno,
                              "target": ast.unparse(n.target),
                              "iter_src": ast.unparse(n.iter),
                              "kind": "non_literal", "levels": None})
            else:
                loops.append({"file": f, "line": n.lineno,
                              "target": ast.unparse(n.target),
                              "iter_src": ast.unparse(n.iter),
                              "kind": lit[0], "levels": lit[1]})

    # ---- (b) keyword args of fitter functions with bool/literal defaults
    kwdefs = []
    for (f, name), n in funcs.items():
        if name not in fitters:
            continue
        a = n.args
        allargs = list(a.args) + list(a.kwonlyargs)
        defaults = ([None] * (len(a.args) - len(a.defaults))
                    + list(a.defaults) + list(a.kw_defaults))
        for arg, d in zip(allargs, defaults):
            if d is None:
                continue
            try:
                val = ast.literal_eval(d)
            except Exception:
                continue
            kwdefs.append({"file": f, "func": name, "arg": arg.arg,
                           "default": val,
                           "is_bool_or_literal": True})

    # ---- (c) named constants in comparisons that subset events or controls
    SUBSET_TOKENS = ("event", "case", "control", "ctrl", "ctl", "pre",
                     "exiter", "risk", "roster", "pctl", "n_prior",
                     "received", "lastobs", "proxy")
    subsets = []
    for f, t in trees.items():
        for n in ast.walk(t):
            if not isinstance(n, ast.Compare):
                continue
            src = ast.unparse(n)
            low = src.lower()
            if not any(tok in low for tok in SUBSET_TOKENS):
                continue
            consts = []
            for c in [n.left] + list(n.comparators):
                try:
                    consts.append(ast.literal_eval(c))
                except Exception:
                    pass
            if not consts:
                continue
            subsets.append({"file": f, "line": n.lineno, "src": src,
                            "constants": consts})

    space = {
        "fitting_routines_discovered": sorted(fitters),
        "a_for_loops_over_literals": loops,
        "b_fitter_keyword_defaults": kwdefs,
        "c_subsetting_constants": subsets,
    }
    os.makedirs(ATTACKS, exist_ok=True)
    outp = os.path.join(ATTACKS, "derived_space.json")
    with open(outp, "w") as fh:
        json.dump(space, fh, indent=2, default=str)
    print("fitters:", sorted(fitters))
    print("\n(a) literal for-loop iterables whose body fits an OR:")
    for l in loops:
        if l["levels"] is not None:
            print(f"  {l['file']}:{l['line']} for {l['target']} in "
                  f"{l['iter_src']} -> {l['kind']} {l['levels']}")
    print("\n(a) non-literal iterables (recorded, not levels):")
    for l in loops:
        if l["levels"] is None:
            print(f"  {l['file']}:{l['line']} for {l['target']} in "
                  f"{l['iter_src']}")
    print("\n(b) fitter kwarg literal defaults:")
    for k in kwdefs:
        print(f"  {k['file']}:{k['func']}({k['arg']}={k['default']!r})")
    print("\n(c) subsetting constants:")
    for s in subsets:
        print(f"  {s['file']}:{s['line']} {s['src']}  -> {s['constants']}")
    print(f"\nWrote {outp}")


if __name__ == "__main__":
    main()
