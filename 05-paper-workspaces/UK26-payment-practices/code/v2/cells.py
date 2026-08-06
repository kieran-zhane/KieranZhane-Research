"""UK-26 protocol v2: the derived drift cut space, one cell at a time.

The dimension list is read off the pipeline's own parameter surface
(code/common.py build_matched_sets and headline_from_sets, code/9x_redteam_fixes.py
cut_table_for_pool and RT9) rather than written out by hand, and is printed with
its cardinality by 03_A3_drift_sweep.py.
"""

import re
import sys
from itertools import combinations
from pathlib import Path

import numpy as np

WS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(WS / "code"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import MIN_CONTROLS, wilson, binom_p_two_sided   # noqa: E402
from prep import METRIC_COLS, candidate_block                # noqa: E402

# ---------------------------------------------------------------- dimensions
DIMS = {
    "metric": ["avg_days", "pct_late"],
    "cutoff": ["last_filing", "event"],
    "demeaned": [False, True],
    "pool": ["poolC_repaired", "poolA_prerepair", "poolD_nodissolved"],
    "validity": ["presence", "strict"],
    "dedup": ["entity", "group_first", "no_second_stage"],
    "matching": ["cohort_sector", "cohort_only", "sector_matched_events",
                 "baseline_tercile"],
    "activity": ["all", "active_365"],
}


def corporate_groups(prep, events=None):
    """RT4's deterministic clustering, reproduced (union-find over three rules)."""
    events = prep.events if events is None else events
    ev_by_num = {e["num_norm"]: e for e in events}
    fseq, evd, evt, names = {}, {}, {}, {}
    for e in events:
        code = e["code"]
        s, ok = None, None
        # every filing (any kind) strictly before the event date
        st = prep.f_start[code]
        en = (prep.f_start[code + 1] if code + 1 < prep.nfirm
              else len(prep.f_code))
        days = prep.f_day[st:en]
        fseq[e["num_norm"]] = frozenset(int(d) for d in days
                                        if d < e["event_day"])
        evd[e["num_norm"]] = e["event_day"]
        evt[e["num_norm"]] = e["event_type"]
        names[e["num_norm"]] = e["name"]
    first_tok = {n: re.split(r"[^A-Z]+", names[n].upper().strip())[0]
                 for n in fseq}
    parent = {n: n for n in fseq}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[max(ra, rb)] = min(ra, rb)

    for a, b in combinations(sorted(fseq), 2):
        sa, sb = fseq[a], fseq[b]
        e1 = (len(sa) >= 3 and len(sb) >= 3 and (sa <= sb or sb <= sa)
              and len(sa & sb) >= 3 and max(sa) == max(sb))
        e2 = evd[a] == evd[b] and evt[a] == evt[b]
        e3 = first_tok[a] == first_tok[b] and len(first_tok[a]) >= 4
        if e1 or e2 or e3:
            union(a, b)
    groups = {}
    for n in fseq:
        groups.setdefault(find(n), []).append(n)
    return groups, evd, ev_by_num


# --------------------------------------------------------------- cell engine
def event_rows(prep, cell, stats_cache, blocks, d_shift=None, permute=None):
    """Per-event exceedance rows for one cell (before de-duplication)."""
    metric = cell["metric"]
    key = "D_" + metric + ("_dm" if cell["demeaned"] else "")
    poolmask = prep.pool[cell["pool"]]
    rows = []
    for ev in prep.events:
        bk = (cell["validity"], cell["cutoff"], ev["num_norm"])
        if bk not in blocks:
            blocks[bk] = candidate_block(prep, ev, cell["validity"],
                                         cell["cutoff"], stats_cache)
        blk = blocks[bk]
        if blk is None:
            continue
        keep = poolmask[blk["idx"]]
        if cell["activity"] == "active_365":
            keep = keep & blk["active"]
        sic_ok = None
        sector_used = False
        if ev["sic"] is not None:
            sic_ok = keep & (blk["sic"] == ev["sic"])
            if int(sic_ok.sum()) >= MIN_CONTROLS:
                sector_used = True
        if cell["matching"] in ("cohort_sector", "sector_matched_events",
                               "baseline_tercile"):
            sel = sic_ok if sector_used else keep
        else:                                        # cohort_only
            sel = keep
        if cell["matching"] == "sector_matched_events" and not sector_used:
            continue
        d_ctl = blk[key][sel]
        if cell["matching"] == "baseline_tercile":
            bkey = "base_" + metric + ("_dm" if cell["demeaned"] else "")
            bases = blk[bkey][sel]
            if len(bases) < MIN_CONTROLS:
                continue
            t1, t2 = np.quantile(bases, [1 / 3, 2 / 3])
            bf = blk["failed"][bkey]
            if bf <= t1:
                mask = bases <= t1
            elif bf <= t2:
                mask = (bases > t1) & (bases <= t2)
            else:
                mask = bases > t2
            if int(mask.sum()) < MIN_CONTROLS:
                continue
            d_ctl = d_ctl[mask]
        if len(d_ctl) < MIN_CONTROLS:
            continue
        d_fail = blk["failed"][key]
        if d_shift is not None:
            d_fail = d_fail + d_shift.get(ev["num_norm"], 0.0)
        if permute is not None:
            d_ctl = d_ctl.copy()
            j = int(permute[ev["num_norm"]] * len(d_ctl))
            d_fail, d_ctl[j] = float(d_ctl[j]), d_fail
        rows.append({"num_norm": ev["num_norm"],
                     "exceeds": bool(d_fail > float(np.median(d_ctl))),
                     "n_controls": int(len(d_ctl))})
    return rows


def dedup_rows(rows, cell, groups, evd):
    if cell["dedup"] == "entity":
        return rows
    present = {r["num_norm"]: r for r in rows}
    if cell["dedup"] == "group_first":
        keep = set()
        for _, members in groups.items():
            ms = [m for m in members if m in present]
            if not ms:
                continue
            first = min(evd[m] for m in ms)
            firsts = [m for m in ms if evd[m] == first]
            exceeding = [m for m in firsts if present[m]["exceeds"]]
            keep.add(min(exceeding) if exceeding else min(firsts))
        return [present[m] for m in sorted(keep)]
    # no_second_stage
    drop = set()
    for _, members in groups.items():
        ms = [m for m in members if m in present]
        if not ms:
            continue
        first = min(evd[m] for m in ms)
        drop |= {m for m in ms if evd[m] > first}
    return [r for r in rows if r["num_norm"] not in drop]


def eval_cell(prep, cell, groups, evd, stats_cache, blocks, d_shift=None,
              permute=None):
    rows = event_rows(prep, cell, stats_cache, blocks, d_shift=d_shift,
                      permute=permute)
    rows = dedup_rows(rows, cell, groups, evd)
    n = len(rows)
    k = sum(r["exceeds"] for r in rows)
    p, lo, hi = wilson(k, n)
    return {"k": k, "n": n, "share": p, "wilson_lo": lo, "wilson_hi": hi,
            "binom_p": binom_p_two_sided(k, n) if n else float("nan")}


def cell_label(cell):
    return "|".join(f"{k}={cell[k]}" for k in DIMS)
