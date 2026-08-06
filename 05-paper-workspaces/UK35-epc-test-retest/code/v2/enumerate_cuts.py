#!/usr/bin/env python3
"""Mechanical enumeration of the pipeline's cut-defining parameters.

Register section 2.4 and A5(a): the candidate space is DERIVED by parsing the
scripts, never written out by hand. Two extractors, both purely structural:

  1. interval windows: every ast.Compare in which an elapsed-time expression is
     bounded below and above by integer literals, including chained compares,
     plus every string literal of the form interval_<lo>_<hi>d.
  2. loop dimensions: every `for a, b in ((<str>, ...), ...)` whose iterable is
     a tuple of tuples with a string first element, and every `for x in (<str>,
     ...)` of bare string literals. The set of first elements is the dimension.

Nothing is named by hand.
"""
from __future__ import annotations

import ast
import re
from pathlib import Path

CMP = {ast.GtE: ">=", ast.Gt: ">", ast.LtE: "<=", ast.Lt: "<"}


def expr_key(node):
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Subscript):
        base = expr_key(node.value)
        try:
            sl = ast.literal_eval(node.slice)
            return f"{base}[{sl!r}]"
        except Exception:
            return f"{base}[?]"
    if isinstance(node, ast.Attribute):
        return f"{expr_key(node.value)}.{node.attr}"
    return None


def collect_bounds(tree):
    """Return {expr_key: set of (op, int)} with line numbers."""
    out = {}
    for n in ast.walk(tree):
        if not isinstance(n, ast.Compare):
            continue
        terms = [n.left] + list(n.comparators)
        for i, op in enumerate(n.ops):
            o = CMP.get(type(op))
            if o is None:
                continue
            left, right = terms[i], terms[i + 1]
            if isinstance(right, ast.Constant) and isinstance(right.value, int) \
                    and not isinstance(right.value, bool):
                k = expr_key(left)
                if k:
                    out.setdefault(k, set()).add((o, right.value, n.lineno))
            if isinstance(left, ast.Constant) and isinstance(left.value, int) \
                    and not isinstance(left.value, bool):
                k = expr_key(right)
                flip = {">=": "<=", ">": "<", "<=": ">=", "<": ">"}[o]
                if k:
                    out.setdefault(k, set()).add((flip, left.value, n.lineno))
    return out


def windows_from_tree(tree):
    """A window is a lower and an upper integer bound on the SAME elapsed-time
    expression inside ONE conjunction or one chained comparison."""
    w = set()

    def emit(local):
        for k, s in local.items():
            los = sorted({v for o, v in s if o in (">=", ">")})
            his = sorted({v for o, v in s if o in ("<=", "<")})
            for lo in los:
                for hi in his:
                    if 1 <= lo < hi <= 3650:
                        w.add((lo, hi, k))

    def strip(d):
        return {k: {(o, val) for o, val, _ in s} for k, s in d.items()}

    for n in ast.walk(tree):
        if isinstance(n, ast.Compare) and len(n.ops) >= 2:
            emit(strip(collect_bounds(n)))
        if isinstance(n, ast.BoolOp) and isinstance(n.op, ast.And):
            local = {}
            for v in n.values:
                for k, s in collect_bounds(v).items():
                    local.setdefault(k, set()).update({(o, val) for o, val, _ in s})
            emit(local)
        if isinstance(n, ast.BinOp) and isinstance(n.op, ast.BitAnd):
            local = {}
            for v in (n.left, n.right):
                for k, s in collect_bounds(v).items():
                    local.setdefault(k, set()).update({(o, val) for o, val, _ in s})
            emit(local)
    return w


def loop_dimensions(tree):
    dims = []
    for n in ast.walk(tree):
        if not isinstance(n, ast.For):
            continue
        it = n.iter
        if not isinstance(it, (ast.Tuple, ast.List)):
            continue
        vals, kind = [], None
        for el in it.elts:
            if isinstance(el, (ast.Tuple, ast.List)) and el.elts and \
                    isinstance(el.elts[0], ast.Constant) and \
                    isinstance(el.elts[0].value, str):
                vals.append(el.elts[0].value); kind = "tuple"
            elif isinstance(el, ast.Constant) and isinstance(el.value, str):
                vals.append(el.value); kind = "bare"
        if len(vals) >= 2 or (kind == "bare" and len(vals) >= 1):
            tgt = n.target
            name = (tgt.elts[0].id if isinstance(tgt, ast.Tuple)
                    and isinstance(tgt.elts[0], ast.Name)
                    else getattr(tgt, "id", "?"))
            dims.append({"target": name, "lineno": n.lineno,
                         "values": sorted(set(vals)), "kind": kind})
    return dims


def enumerate_code(code_dir: Path, skip=("v2",)):
    res = {"files": {}, "interval_windows": set(), "dimension_values": {}}
    for f in sorted(code_dir.rglob("*.py")):
        if any(p in skip for p in f.parts):
            continue
        try:
            tree = ast.parse(f.read_text())
        except SyntaxError:
            continue
        w = windows_from_tree(tree)
        lits = {(int(a), int(z)) for a, z in
                re.findall(r"interval_(\d+)_(\d+)d", f.read_text())}
        dims = loop_dimensions(tree)
        res["files"][f.name] = {
            "windows": sorted({(lo, hi) for lo, hi, _ in w}),
            "window_sources": sorted({f"{k}:{lo}-{hi}" for lo, hi, k in w}),
            "string_windows": sorted(lits),
            "loop_dimensions": dims}
        res["interval_windows"] |= {(lo, hi) for lo, hi, _ in w} | lits
        for d in dims:
            key = f"{f.name}:{d['target']}@L{d['lineno']}"
            res["dimension_values"][key] = d["values"]
    res["interval_windows"] = sorted(res["interval_windows"])
    return res


def windows_in_text(path: Path):
    t = path.read_text()
    w = {(int(a), int(z)) for a, z in re.findall(r"interval_(\d+)_(\d+)d", t)}
    w |= {(int(a), int(z)) for a, z in
          re.findall(r"(\d+)\s*to\s*(\d+)\s*days?", t)}
    return sorted({(a, z) for a, z in w if 1 <= a < z <= 3650})


if __name__ == "__main__":
    import json
    here = Path(__file__).resolve().parent.parent
    e = enumerate_code(here)
    print(json.dumps({"interval_windows": e["interval_windows"],
                      "dimension_values": e["dimension_values"]}, indent=1))
