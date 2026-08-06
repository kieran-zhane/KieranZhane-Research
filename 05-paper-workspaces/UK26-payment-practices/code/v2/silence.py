"""UK-26 protocol v2: the derived silence cut space.

silence_leg() in code/9x_redteam_fixes.py, re-expressed in numpy so the sweep of
A4 (and the horizon profile of A5) can run. Every rule is copied from that
function; 01_verify_silence.py proves the reproduction.
"""

import sys
from pathlib import Path

import numpy as np

WS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(WS / "code"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (COHORT_DAYS, MIN_CONTROLS, SEED, newcombe_diff,   # noqa: E402
                    wilson)

SIL_DIMS = {
    "dedup": ["entity", "group_first", "no_second_stage"],
    "pool": ["poolC_repaired", "poolA_prerepair", "poolD_nodissolved"],
    "matching": ["cohort_sector", "cohort_only", "sector_matched_events"],
    "tenure": [0, 4],
    "shift": [0, 30],
    "window": [183, 365, 548],
    "duty": [550, 730],
}


class SilenceCache:
    """Per event and per event-date shift: everything that does not depend on
    the cut dimensions."""

    def __init__(self, prep, shifts=(0, 30), horizons=(0,)):
        self.prep = prep
        self.data = {}
        for h in horizons:
            for sh in shifts:
                for ev in prep.events:
                    t = ev["event_day"] - sh - h
                    day, ok = prep.last_filing_day_before(t)
                    gap = np.where(ok, t - day, 10 ** 9)
                    cohort = (np.abs(prep.first_end_day - ev["first_end_day"])
                              <= COHORT_DAYS)
                    self.data[(h, sh, ev["num_norm"])] = {
                        "t": t, "gap": gap, "cohort": cohort,
                        "first_filing_day": prep.first_filing_day,
                    }

    def get(self, h, sh, num):
        return self.data[(h, sh, num)]


def silence_cell(prep, cache, cell, groups, evd, h=0, force_silent=None,
                 swap=None, trunc_failed_days=None, failed_gap_fn=None,
                 duty_at_t=False):
    """One silence cell. Returns the full statistic set.

    force_silent: optional dict num_norm -> bool overriding the failed firm's
    own silence indicator (positive controls).
    swap: optional dict num_norm -> float in [0,1); relabels one control as the
    failed unit within each matched set (the A4 OVERTURNED control).
    override_silent: optional callable(num, is_control_idx_array) for the A7
    style re-assignment; unused here.
    """
    poolmask = prep.pool[cell["pool"]]
    W, duty, sh, ten = cell["window"], cell["duty"], cell["shift"], cell["tenure"]
    rows = []
    for ev in prep.events:
        d = cache.get(h, sh, ev["num_norm"])
        t = d["t"]
        ref = t if duty_at_t else ev["event_day"]
        if (ref - ev["first_filing_day"]) < duty:
            continue
        if ten and prep.n_reports[ev["code"]] < ten:
            continue
        if failed_gap_fn is not None:
            f_silent = bool(failed_gap_fn(ev, t) > W)
        elif trunc_failed_days is not None:
            day, ok = prep.last_filing_day_before(
                ev["event_day"] - trunc_failed_days + 1)
            gap_f = (t - day[ev["code"]]) if ok[ev["code"]] else 10 ** 9
            f_silent = bool(gap_f > W)
        else:
            f_silent = bool(d["gap"][ev["code"]] > W)
        cand = (poolmask & d["cohort"]
                & (prep.first_filing_day <= t - duty)
                & ~prep.failed_mask)
        if ten:
            cand = cand & (prep.n_reports >= ten)
        sector_used = False
        if ev["sic"] is not None:
            cs = cand & (prep.sic == ev["sic"])
            if int(cs.sum()) >= MIN_CONTROLS:
                sector_used = True
        if cell["matching"] == "cohort_only":
            sel = cand
        else:
            sel = (cand & (prep.sic == ev["sic"])) if sector_used else cand
        if cell["matching"] == "sector_matched_events" and not sector_used:
            continue
        idx = np.flatnonzero(sel)
        if len(idx) == 0:
            continue
        c_sil = (d["gap"][idx] > W)
        if force_silent is not None and ev["num_norm"] in force_silent:
            f_silent = bool(force_silent[ev["num_norm"]])
        if swap is not None:
            j = int(swap[ev["num_norm"]] * len(c_sil))
            c_sil = c_sil.copy()
            f_silent, c_sil[j] = bool(c_sil[j]), f_silent
        rows.append({"num_norm": ev["num_norm"], "failed_silent": f_silent,
                     "n_controls": int(len(c_sil)),
                     "control_silent_share": float(c_sil.mean())})
    rows = _dedup(rows, cell, groups, evd)
    return _stats(rows)


def _dedup(rows, cell, groups, evd):
    if cell["dedup"] == "entity" or not rows:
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
            non_silent = [m for m in firsts if not present[m]["failed_silent"]]
            keep.add(min(non_silent) if non_silent else min(firsts))
        return [present[m] for m in sorted(keep)]
    drop = set()
    for _, members in groups.items():
        ms = [m for m in members if m in present]
        if not ms:
            continue
        first = min(evd[m] for m in ms)
        drop |= {m for m in ms if evd[m] > first}
    return [r for r in rows if r["num_norm"] not in drop]


def _stats(rows, n_draws=10000):
    n = len(rows)
    if n == 0:
        return {"k": 0, "n": 0}
    K = int(sum(r["failed_silent"] for r in rows))
    probs = np.array([r["control_silent_share"] for r in rows])
    ncs = np.array([r["n_controls"] for r in rows])
    p_f, lo_f, hi_f = wilson(K, n)
    mean_c = float(probs.mean())
    pooled_k = int(round(float((probs * ncs).sum())))
    pooled_n = int(ncs.sum())
    pooled_c = pooled_k / pooled_n
    rng = np.random.default_rng(SEED)
    draws = (rng.random((n_draws, n)) < probs).sum(axis=1)
    p_sim = float((draws >= K).mean())
    d, dlo, dhi = newcombe_diff(K, n, pooled_k, pooled_n)
    return {"k": K, "n": n, "share": p_f, "wilson": [lo_f, hi_f],
            "control_mean": mean_c, "control_pooled": pooled_c,
            "pooled_controls": {"k": pooled_k, "n": pooled_n},
            "expected_under_control_rates": float(probs.sum()),
            "risk_ratio_vs_mean": p_f / mean_c if mean_c else float("nan"),
            "risk_ratio_vs_pooled": p_f / pooled_c if pooled_c else float("nan"),
            "newcombe_diff_vs_pooled": [d, dlo, dhi],
            "simulation_p_one_sided": p_sim}


def sil_label(cell):
    return "|".join(f"{k}={cell[k]}" for k in SIL_DIMS)
