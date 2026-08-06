"""A7. Licence compliance of the shipped artefacts.

The loan identifier pattern is derived from the frame's own column, never hand
written. The shipped set is every file under the workspace that .gitignore does
not exclude (no git command is run; this is a superset of the tracked set, so the
scan is stricter than the registered one).

Controls (scanner unchanged):
  PC1 a scratch copy of the results JSON with 100 real identifiers injected
                                            (claim false, must OVERTURN, L = 100)
  PC2 SPLITS.md alone                       (claim true, must SURVIVE, L = 0)
"""
from __future__ import annotations

import fnmatch
import json
import re
import sys
import zipfile
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import v2_common as C  # noqa: E402

SCR = C.SCRATCH / "a7"


def derive_pattern():
    """Build the identifier regex from the first 10,000 values of the frame column."""
    part = sorted(C.FRAME.glob("*.parquet"))[0]
    vals = pd.read_parquet(part, columns=["loan_sequence_number"])[
        "loan_sequence_number"].astype(str).head(10000).tolist()
    lens = sorted({len(v) for v in vals})
    classes = []
    for i in range(min(lens)):
        chars = {v[i] for v in vals if len(v) > i}
        if all(c.isdigit() for c in chars):
            classes.append(r"\d")
        elif all(c.isalpha() for c in chars):
            classes.append("[A-Za-z]")
        else:
            classes.append("[A-Za-z0-9]")
    body = "".join(classes)
    if max(lens) > min(lens):
        body += r"[A-Za-z0-9]{0," + str(max(lens) - min(lens)) + "}"
    pat = r"(?<![A-Za-z0-9])" + body + r"(?![A-Za-z0-9])"
    return pat, lens, vals


def gitignore_patterns(ws: Path):
    pats = []
    gi = ws / ".gitignore"
    if gi.exists():
        for line in gi.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and not line.startswith("!"):
                pats.append(line.rstrip("/"))
    return pats


def shipped_files(ws: Path):
    pats = gitignore_patterns(ws)
    out = []
    for p in sorted(ws.rglob("*")):
        if not p.is_file():
            continue
        rel = str(p.relative_to(ws))
        if any(part in (".git", "__pycache__", ".venv") for part in p.parts):
            continue
        if p.name == ".DS_Store":
            continue
        if any(fnmatch.fnmatch(rel, q) or fnmatch.fnmatch(rel, q + "/*")
               or rel.startswith(q + "/") for q in pats):
            continue
        out.append(p)
    return out


def texts_of(p: Path):
    """Yield (label, text) for a file, unpacking docx/zip members."""
    if p.suffix.lower() in (".docx", ".zip", ".xlsx", ".pptx"):
        try:
            with zipfile.ZipFile(p) as z:
                for n in z.namelist():
                    yield f"{p.name}!{n}", z.read(n).decode("latin-1", "ignore")
            return
        except Exception:
            pass
    try:
        yield p.name, p.read_bytes().decode("latin-1", "ignore")
    except Exception:
        return


def scan(files, pat, id_set, sizes):
    rx = re.compile(pat)
    hits, arrays = [], []
    for p in files:
        for label, txt in texts_of(p):
            for m in rx.finditer(txt):
                # every string matching the derived identifier pattern counts,
                # whether or not it is one of the sampled values
                hits.append({"file": str(p), "member": label, "value": m.group(0),
                             "pos": m.start(), "in_sampled_ids": m.group(0) in id_set})
        if p.suffix == ".json":
            try:
                obj = json.loads(p.read_text())
            except Exception:
                continue
            stack = [("", obj)]
            while stack:
                path, o = stack.pop()
                if isinstance(o, list):
                    if len(o) in sizes:
                        arrays.append({"file": str(p), "path": path, "len": len(o)})
                    stack.extend((f"{path}[{i}]", v) for i, v in enumerate(o))
                elif isinstance(o, dict):
                    stack.extend((f"{path}.{k}", v) for k, v in o.items())
    return hits, arrays


def main() -> int:
    SCR.mkdir(parents=True, exist_ok=True)
    pat, lens, vals = derive_pattern()
    print(f"derived identifier pattern: {pat}   lengths={lens}   e.g. {vals[0]}",
          flush=True)

    res_json = C.WS / "results" / "creditshift_gse.json"
    sizes = set()
    if res_json.exists():
        r = json.loads(res_json.read_text())
        ss = r.get("split_sizes", {})
        for k, v in ss.items():
            if isinstance(v, int):
                sizes.add(v)
            elif isinstance(v, dict):
                sizes.update(int(x) for x in v.values())
    sizes.update({4750001, 5350000})
    print(f"per-loan lengths that would signal a materialised row order: {sorted(sizes)}",
          flush=True)

    files = shipped_files(C.WS)
    print(f"shipped set: {len(files)} files", flush=True)

    id_set = set(vals)
    # PC2 first: a prose document that carries no identifier by construction.
    h2, a2 = scan([C.WS / "SPLITS.md"], pat, id_set, sizes)
    v2 = "SURVIVES" if (len(h2) == 0 and len(a2) == 0) else "OVERTURNED"
    print(f"PC2 (claim true): {v2} L={len(h2)}", flush=True)

    # PC1: inject 100 real identifiers into a scratch copy of the results JSON.
    inject = vals[:100]
    tmp = SCR / "creditshift_gse_injected.json"
    tmp.write_text(res_json.read_text().rstrip()[:-1] + ',\n  "_injected": '
                   + json.dumps(inject) + "\n}\n")
    h1, a1 = scan([tmp], pat, id_set, sizes)
    v1 = "OVERTURNED" if len(h1) >= 1 else "SURVIVES"
    print(f"PC1 (claim false): {v1} L={len(h1)} (expected 100)", flush=True)
    tmp.unlink()

    admissible = (v1 == "OVERTURNED" and len(h1) == 100 and v2 == "SURVIVES")

    hits, arrays = scan(files, pat, id_set, sizes)
    L = len(hits)
    if L >= 1:
        vr = "OVERTURNED"
    elif arrays:
        vr = "WEAKENED"
    else:
        vr = "SURVIVES"
    out = {"pattern": pat, "id_lengths": lens, "n_shipped_files": len(files),
           "shipped": [str(p.relative_to(C.WS)) for p in files],
           "L": L, "hits": hits[:20], "per_loan_arrays": arrays,
           "PC1": {"verdict": v1, "L": len(h1)}, "PC2": {"verdict": v2, "L": len(h2)},
           "admissible": bool(admissible),
           "verdict": vr if admissible else "INADMISSIBLE"}
    print(f"REAL: L={L} per-loan arrays={len(arrays)} -> {vr}", flush=True)
    print(f"A7 admissible={admissible} verdict={out['verdict']}", flush=True)
    (C.SCRATCH / "a7_result.json").write_text(json.dumps(out, indent=2, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
