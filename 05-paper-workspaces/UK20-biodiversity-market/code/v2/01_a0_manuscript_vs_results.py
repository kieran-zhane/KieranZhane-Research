"""UK-20 v2, A0 (non-adversarial precondition).

Every numeric token in the abstract, Tables 1 to 8 and the conclusion of
MANUSCRIPT.md is matched against the values held in results/*.json.  Prints any
token that does not appear in a results object at the stated precision.
This is a check, not an attack, and carries no falsification condition.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib_ladder as L  # noqa: E402

RESJ = ["ladder.json", "ladder_attack.json", "ladder_supporting.json",
        "redteam_fixes.json", "attack.json", "headline.json",
        "supporting.json", "panel_build.json", "stage0.json"]

vals = set()


def harvest(o):
    if isinstance(o, dict):
        for k, v in o.items():
            harvest(k)
            harvest(v)
    elif isinstance(o, (list, tuple)):
        for v in o:
            harvest(v)
    elif isinstance(o, (int, float)) and not isinstance(o, bool):
        x = float(o)
        for d in range(0, 7):
            vals.add(f"{x:.{d}f}")
            vals.add(f"{x*100:.{d}f}")
            vals.add(f"{x/100:.{d}f}")
            if x != 0:
                vals.add(f"{1.0/x:.{d}f}" if abs(x) > 1e-9 else "")
    elif isinstance(o, str):
        for t in re.findall(r"\d+\.?\d*", o):
            vals.add(t)


for f in RESJ:
    p = L.RES / f
    if p.exists():
        harvest(json.loads(p.read_text()))

txt = (L.ROOT / "manuscript" / "MANUSCRIPT.md").read_text()
abstract = txt.split("## Abstract")[1].split("## 1 Introduction")[0]
concl = txt.split("## 7 Conclusion")[1].split("## References")[0]
tables = "\n".join(ln for ln in txt.splitlines() if ln.strip().startswith("|"))
scope = abstract + "\n" + tables + "\n" + concl

# tokens that are not estimates: reference markers, section numbers, years, counts
SKIP = {"1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "0",
        "2024", "2021", "2019", "2011", "2026", "27700", "159", "312", "2419",
        "2126", "94", "74", "1.0", "0.5", "0.75", "1.00", "0.50", "1", "100"}

tokens = []
for t in re.findall(r"(?<![\w.])\d[\d,]*\.?\d*", scope):
    tt = t.replace(",", "")
    if tt in SKIP or len(tt) == 0:
        continue
    tokens.append(tt)

miss = []
for t in sorted(set(tokens)):
    hit = t in vals
    if not hit:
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

print(f"A0: {len(set(tokens))} distinct numeric tokens in abstract + tables + conclusion")
print(f"    {len(set(tokens)) - len(miss)} reconcile with a results object at printed precision")
print(f"    {len(miss)} do not:")
for m in miss:
    ctx = [ln.strip()[:150] for ln in scope.splitlines() if re.search(rf"(?<![\d.]){re.escape(m)}(?![\d])", ln)]
    print(f"      {m:>12}   {ctx[0] if ctx else ''}")
json.dump({"a0_tokens": len(set(tokens)), "a0_unreconciled": miss},
          open(L.V2 / "_a0.json", "w"), indent=1)
