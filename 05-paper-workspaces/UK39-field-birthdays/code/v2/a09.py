"""A9 against C9. Confound: the name counts are a naming-convention artefact.

Registered condition: n_new_min = minimum new-name count over normalisations
N-a, N-b, N-c. OVERTURNED if n_new_min < 50; WEAKENED if 50 <= n_new_min < 80;
SURVIVES if n_new_min >= 80.
"""
import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402

H2017 = lib.WS / "data/raw/hmda/hmda_2017_dc_all-records_labels.csv"
H2018 = lib.WS / "data/raw/hmda/hmda_2018_dc_lar.csv"


def header_of(path: Path) -> list:
    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        return next(csv.reader(f))


def n_a(names):
    return [x for x in names]


def n_b(names):
    out = []
    for x in names:
        s = re.sub(r"[^a-z0-9]+", "_", x.strip().lower())
        s = re.sub(r"_+", "_", s).strip("_")
        out.append(s)
    return out


def n_c(names):
    keep = []
    for s in n_b(names):
        if s.startswith("derived_") or s.endswith("_name"):
            continue
        keep.append(s)
    return keep


RULES = {"N-a": n_a, "N-b": n_b, "N-c": n_c}


def run(h_old, h_new):
    """The attack. Identical code path for both controls and the real data."""
    counts, dis = {}, {}
    for name, fn in RULES.items():
        a, b = set(fn(h_old)), set(fn(h_new))
        counts[name] = len(b - a)
        dis[name] = len(a - b)
    winner = min(counts, key=lambda k: (counts[k], k))
    n_new_min = counts[winner]
    if n_new_min < 50:
        v = lib.OVERTURNED
    elif n_new_min < 80:
        v = lib.WEAKENED
    else:
        v = lib.SURVIVES
    return v, {"new_by_rule": counts, "disappearing_by_rule": dis,
               "winning_rule": winner, "n_new_min": n_new_min,
               "schema_size_old": len(h_old), "schema_size_new": len(h_new)}


h17 = header_of(H2017)
h18 = header_of(H2018)

# CONTROL-FALSE: two headers identical but for ten renamed columns.
base = [f"col_{i:03d}" for i in range(100)]
cf_new = list(base)
for i in range(10):
    cf_new[i] = f"brandnew_{i:03d}"
cf_v, cf_d = run(base, cf_new)

# CONTROL-TRUE: real 2017 header, synthetic 2018 header = the names shared
# under N-b (kept in their raw 2017 spelling) plus 90 names in neither
# normalisation of 2017.
shared_b = set(n_b(h17)) & set(n_b(h18))
shared_raw = [x for x in h17 if n_b([x])[0] in shared_b]
ct_new = shared_raw + [f"novelfield_{i:03d}" for i in range(90)]
ct_v, ct_d = run(h17, ct_new)

real_v, real_d = run(h17, h18)
real_d["shared_names_under_N_b"] = len(shared_b)

lib.report("A9", "C9", cf_v, ct_v, real_d, real_v,
           {"control_false": cf_d, "control_true": ct_d,
            "normalisations": list(RULES)})
