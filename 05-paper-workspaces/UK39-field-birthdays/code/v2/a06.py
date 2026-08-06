"""A6 against C6. Confound: the coincidence is chance.

Registered condition: OVERTURNED if h < 0.60 or p_chance >= 0.10; WEAKENED if
h >= 0.60 and 0.05 <= p_chance < 0.10; SURVIVES if h >= 0.60 and p_chance < 0.05.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402

B = 9_999
JUMP_PP = 5.0
DOC_EVENT = "2021-01"


def hit_rate(months_set, release_months, allmonths):
    ri = set(allmonths.index(m) for m in release_months)
    if not months_set:
        return float("nan")
    hits = 0
    for m in months_set:
        i = allmonths.index(m)
        if any(abs(i - r) <= 1 for r in ri):
            hits += 1
    return hits / len(months_set)


def attack(undocumented, release_months, allmonths, seed=lib.SEED):
    """Registered statistic: hit rate and its uniform-draw null."""
    h = hit_rate(undocumented, release_months, allmonths)
    rng = np.random.default_rng(seed)
    n = len(undocumented)
    ge = 0
    idx_all = np.arange(len(allmonths))
    ri = np.array([allmonths.index(m) for m in release_months])
    for _ in range(B):
        draw = rng.choice(idx_all, size=n, replace=False)
        hits = np.any(np.abs(draw[:, None] - ri[None, :]) <= 1, axis=1).sum()
        if hits / n >= h:
            ge += 1
    p_chance = (1 + ge) / (1 + B)
    if h < 0.60 or p_chance >= 0.10:
        v = lib.OVERTURNED
    elif p_chance >= 0.05:
        v = lib.WEAKENED
    else:
        v = lib.SURVIVES
    return v, {"n_undocumented": n, "h": round(float(h), 4),
               "p_chance": round(p_chance, 5),
               "undocumented_months": sorted(undocumented),
               "release_change_months": release_months}


prep = json.loads((lib.RES / "v2_prep_nl.json").read_text())
months = prep["months"]
tot = prep["certificates_by_month"]
cols = prep["columns"]

# 1. movement set: sup-F on every column's within-month populated share
movements = []
for c in cols:
    s = np.array([prep["populated_by_month"][c][m] / tot[m] for m in months])
    f, k = lib.supf(s)
    if k is None:
        continue
    jump = 100.0 * (s[k:].mean() - s[:k].mean())
    if abs(jump) >= JUMP_PP:
        movements.append({"column": c, "break_month": months[k],
                          "jump_pp": round(float(jump), 3),
                          "supF": round(f, 1)})
di = months.index(DOC_EVENT)
for mv in movements:
    mv["documented"] = abs(months.index(mv["break_month"]) - di) <= 1

# 2. release-change set: first month each Berekeningstype takes > 50 per cent
ber = prep["berekeningstype_by_month"]
seen, release_months = set(), []
for m in months:
    for val, cnt in ber[m].items():
        if cnt / tot[m] > 0.50 and val not in seen:
            seen.add(val)
            release_months.append(m)
release_months = sorted(set(release_months))

undoc = sorted({mv["break_month"] for mv in movements if not mv["documented"]})

# CONTROL-FALSE: months at least two months away from any release change.
rng = np.random.default_rng(lib.SEED)
ri = [months.index(m) for m in release_months]
far = [m for i, m in enumerate(months) if all(abs(i - r) >= 2 for r in ri)]
cf_months = list(rng.choice(far, size=min(len(undoc), len(far)), replace=False))
cf_v, cf_d = attack(cf_months, release_months, months)

# CONTROL-TRUE: the release-change months themselves.
ct_months = list(release_months)[:max(1, len(undoc))]
ct_v, ct_d = attack(ct_months, release_months, months)

real_v, real_d = attack(undoc, release_months, months)
real_d["n_movements_ge_5pp"] = len(movements)
real_d["n_documented"] = sum(1 for mv in movements if mv["documented"])
real_d["movements"] = movements
real_d["n_columns_scanned"] = len(cols)
lib.report("A6", "C6", cf_v, ct_v, real_d, real_v,
           {"control_false": cf_d, "control_true": ct_d,
            "note": ("The undocumented movement set is EMPTY: all movements of "
                     "5 pp or more sit within one month of the register's one "
                     "chronology entry. The registered CONTROL-FALSE replaces "
                     "the undocumented months, so it inherits cardinality zero "
                     "and h is undefined; the registered CONTROL-TRUE supplies "
                     "one month, at which the smallest attainable p_chance is "
                     "0.19, above the 0.10 overturn threshold. Neither control "
                     "was adjusted. A6 is inadmissible and C6 is untestable in "
                     "this register.")})
