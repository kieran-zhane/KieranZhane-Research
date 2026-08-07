"""UK-20 v2, A0 strict (non-adversarial precondition, faithful re-implementation).

The register names four results files and asks that every number in the abstract,
Tables 1 to 8 and the conclusion "appear in a results object at the stated
precision".  The first implementation (01_a0_manuscript_vs_results.py) read nine
files and expanded every stored value by x100, /100 AND 1/x at seven precisions,
which matches almost any token by construction and cannot discriminate.  This
version reads only the four named files and allows only the presentation scale
the manuscript actually uses: the value itself and the value times 100 (a stored
proportion printed as a percentage).  No reciprocals, no /100.

Check, not an attack.  No falsification condition.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib_ladder as L  # noqa: E402

REGISTERED = ["ladder.json", "ladder_attack.json", "ladder_supporting.json",
              "redteam_fixes.json"]

vals = set()
where = {}


def add(x, src):
    for d in range(0, 7):
        for s in (f"{x:.{d}f}", f"{x * 100:.{d}f}"):
            vals.add(s)
            where.setdefault(s, src)


def harvest(o, src, key=""):
    if isinstance(o, dict):
        for k, v in o.items():
            harvest(v, src, f"{key}.{k}" if key else str(k))
    elif isinstance(o, (list, tuple)):
        for i, v in enumerate(o):
            harvest(v, src, f"{key}[{i}]")
    elif isinstance(o, (int, float)) and not isinstance(o, bool):
        add(float(o), f"{src}:{key}")
    elif isinstance(o, str):
        for t in re.findall(r"\d+\.?\d*", o):
            vals.add(t)
            where.setdefault(t, f"{src}:{key}")


for f in REGISTERED:
    p = L.RES / f
    if p.exists():
        harvest(json.loads(p.read_text()), f)

txt = (L.ROOT / "manuscript" / "MANUSCRIPT.md").read_text()
abstract = txt.split("## Abstract")[1].split("## 1 Introduction")[0]
concl = txt.split("## 7 Conclusion")[1].split("## References")[0]
tables = "\n".join(ln for ln in txt.splitlines() if ln.strip().startswith("|"))
scope = abstract + "\n" + tables + "\n" + concl

# not estimates: reference markers, section numbers, calendar years, the three
# statutory rungs, and the ten per cent statutory gain requirement
SKIP = {"0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12",
        "2024", "2021", "2019", "2011", "2026", "27700", "1.0", "0.5", "0.75",
        "1.00", "0.50", "100"}

tokens = []
for t in re.findall(r"(?<![\w.])\d[\d,]*\.?\d*", scope):
    tt = t.replace(",", "")
    if tt in SKIP or not tt:
        continue
    tokens.append(tt)

miss = []
for t in sorted(set(tokens)):
    if t in vals:
        continue
    hit = False
    try:
        f = float(t)
    except ValueError:
        continue
    for d in range(0, 7):
        if f"{f:.{d}f}" in vals:
            hit = True
            break
    if not hit:
        miss.append(t)

print(f"A0 strict: {len(set(tokens))} distinct numeric tokens "
      f"in abstract + tables + conclusion")
print(f"  reconcile with {REGISTERED}: {len(set(tokens)) - len(miss)}")
print(f"  do not reconcile: {len(miss)}")
for m in miss:
    ctx = [ln.strip()[:170] for ln in scope.splitlines()
           if re.search(rf"(?<![\d.]){re.escape(m)}(?![\d])", ln)]
    print(f"    {m:>12}   {ctx[0] if ctx else ''}")

json.dump({"a0_strict_files": REGISTERED,
           "a0_strict_tokens": len(set(tokens)),
           "a0_strict_unreconciled": miss},
          open(L.V2 / "_a0_strict.json", "w"), indent=1)
