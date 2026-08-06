"""UK-26 protocol v2 shared preparation.

Rebuilds the paper's matched-set machinery in a vectorised form so that the
derived cut spaces of attacks A3, A4 and A5 can be swept. Nothing here changes
the paper's design: every rule is copied from code/common.py and
code/9x_redteam_fixes.py. Verified against results/headline.json and
results/redteam_fixes.json by v2/00_verify_prep.py.

Writes a pickle to the scratchpad (outside results/), never to results/.
"""

import pickle
import sys
from pathlib import Path

import numpy as np
import pandas as pd

WS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(WS / "code"))
from common import (COHORT_DAYS, DUTY_ESTABLISHED_DAYS, MIN_CONTROLS,   # noqa: E402
                    MIN_VALID_REPORTS, SEED, SILENCE_DAYS, load_firms,
                    load_panel, norm_number, wilson, newcombe_diff)

SCRATCH = Path("/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---"
               "Kieran-s-MacBook-Air-Portfolio-Summer-2026-Research/"
               "a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad")
SCRATCH.mkdir(parents=True, exist_ok=True)
CACHE = SCRATCH / "uk26_v2_prep.pkl"

INSOLVENT_STATUSES = {
    "Liquidation", "In Administration",
    "In Administration/Administrative Receiver",
    "Administrative Receiver", "Voluntary Arrangement",
    "In Administration/Receiver Manager", "Receiver Manager",
    "Live but Receiver Manager on at least one charge",
}
UK10_CVL = (WS.parent / "UK10-britcredit-benchmark" / "data" / "processed" /
            "gazette_cvl_liq_2022_2024.parquet")

METRIC_COLS = ["avg_days", "pct_late", "avg_days_dm", "pct_late_dm"]


def _day(x):
    v = pd.to_datetime(x)
    if isinstance(v, pd.Timestamp):
        return np.datetime64(v, "D").astype(np.int64)
    return v.values.astype("datetime64[D]").astype(np.int64)


class Prep:
    """Everything the sweeps need, in numpy."""

    def __init__(self):
        panel = load_panel()
        firms = load_firms().sort_values("num_norm").reset_index(drop=True)
        self.panel = panel
        self.firms = firms
        self.codes = {n: i for i, n in enumerate(firms["num_norm"])}
        self.nfirm = len(firms)

        # ---- pool flags exactly as 9x_redteam_fixes.py RT3 builds them
        cvl = pd.read_parquet(UK10_CVL)
        cvl_nums = set(cvl["company_number"].dropna().map(norm_number))
        pool_A = firms["control_pool"].to_numpy()
        in_cvl = firms["num_norm"].isin(cvl_nums).to_numpy()
        insolv = firms["company_status"].isin(INSOLVENT_STATUSES).to_numpy()
        in_reg = firms["in_register"].to_numpy()
        self.pool = {
            "poolA_prerepair": pool_A,
            "poolC_repaired": pool_A & ~in_cvl & ~insolv,
            "poolD_nodissolved": pool_A & ~in_cvl & ~insolv & in_reg,
        }
        self.failed_mask = firms["failed"].to_numpy()

        # ---- all filings (any kind) keyed for vectorised "last filing before t"
        fl = panel[["num_norm", "filing"]].dropna().copy()
        fl["code"] = fl["num_norm"].map(self.codes)
        fl = fl.dropna(subset=["code"])
        fl["code"] = fl["code"].astype(np.int64)
        fl["day"] = _day(fl["filing"])
        fl = fl.sort_values(["code", "day"], kind="mergesort")
        self.f_code = fl["code"].to_numpy()
        self.f_day = fl["day"].to_numpy()
        self.f_key = self.f_code * 100000 + self.f_day
        self.f_start = np.searchsorted(self.f_code, np.arange(self.nfirm),
                                       side="left")

        # firm-level dates
        self.first_filing_day = _day(firms["first_filing"])
        self.first_end_day = _day(firms["first_end"])
        self.first_valid_end_day = np.where(
            firms["first_valid_end"].notna().to_numpy(),
            _day(firms["first_valid_end"].fillna(pd.Timestamp("2000-01-01"))),
            np.iinfo(np.int64).min // 4)
        self.has_first_valid_end = firms["first_valid_end"].notna().to_numpy()
        self.sic = firms["sic_section"].where(
            firms["sic_section"].notna(), None).to_numpy()
        self.n_reports = firms["n_reports"].to_numpy()

        # ---- valid-report tables under both validity definitions
        self.valid_tables = {}
        for variant, mask in [("presence", panel["valid"].to_numpy()),
                              ("strict", (panel["valid"] & ~panel["nil"]).to_numpy())]:
            v = panel[mask].copy()
            v["code"] = v["num_norm"].map(self.codes)
            v = v.dropna(subset=["code"])
            v["code"] = v["code"].astype(np.int64)
            v = v.sort_values(["code", "end", "filing"], kind="mergesort")
            self.valid_tables[variant] = {
                "code": v["code"].to_numpy(),
                "filing_day": _day(v["filing"]),
                "end_day": _day(v["end"]),
                "vals": {c: v[c].to_numpy(dtype=float) for c in METRIC_COLS},
            }

        # ---- failed events
        self.events = self._build_events()

    # ------------------------------------------------------------------ stats
    def stats_at(self, variant, cutoff_day):
        """Per-firm baseline/final/D for reports filed on or before cutoff_day.

        Mirrors common.path_stats: rows ordered by (end, filing), baseline is
        the mean of the first two, final is the last, D = final - baseline.
        Returns dict of arrays of length nfirm (nan where fewer than
        MIN_VALID_REPORTS).
        """
        t = self.valid_tables[variant]
        sel = t["filing_day"] <= cutoff_day
        code = t["code"][sel]
        out = {"n_valid": np.zeros(self.nfirm, dtype=np.int64)}
        if len(code) == 0:
            for m in METRIC_COLS:
                for pre in ("base_", "final_", "D_"):
                    out[pre + m] = np.full(self.nfirm, np.nan)
            return out
        starts = np.flatnonzero(np.r_[True, code[1:] != code[:-1]])
        ends = np.r_[starts[1:], len(code)]
        counts = ends - starts
        gcode = code[starts]
        out["n_valid"][gcode] = counts
        i0, i1, il = starts, np.minimum(starts + 1, ends - 1), ends - 1
        for m in METRIC_COLS:
            x = t["vals"][m][sel]
            base = np.where(counts >= 2, (x[i0] + x[i1]) / 2.0, x[i0])
            fin = x[il]
            for pre, arr in (("base_", base), ("final_", fin),
                             ("D_", fin - base)):
                a = np.full(self.nfirm, np.nan)
                a[gcode] = arr
                out[pre + m] = a
        return out

    def last_filing_day_before(self, t_day):
        """For every firm, the day of its last filing strictly before t_day.

        Returns (day array, has_any bool array).
        """
        key = np.arange(self.nfirm, dtype=np.int64) * 100000 + t_day
        pos = np.searchsorted(self.f_key, key, side="left") - 1
        ok = pos >= self.f_start
        day = np.where(ok, self.f_day[np.maximum(pos, 0)], -1)
        return day, ok

    # ----------------------------------------------------------------- events
    def _build_events(self):
        f = self.firms[self.failed_mask]
        evs = []
        for _, r in f.iterrows():
            code = self.codes[r["num_norm"]]
            e_day = int(_day(r["event_date"]))
            ev = {"num_norm": r["num_norm"], "code": code, "name": r["name"],
                  "event_day": e_day, "event_type": r["event_type"],
                  "sic": r["sic_section"] if isinstance(r["sic_section"], str) else None,
                  "first_filing_day": int(self.first_filing_day[code]),
                  "first_end_day": int(self.first_end_day[code]),
                  "variant": {}}
            for variant in ("presence", "strict"):
                t = self.valid_tables[variant]
                sel = (t["code"] == code) & (t["filing_day"] < e_day)
                n_pre = int(sel.sum())
                if n_pre == 0:
                    ev["variant"][variant] = {"eligible": False, "n_pre": 0}
                    continue
                fd = t["filing_day"][sel]
                ed = t["end_day"][sel]
                ev["variant"][variant] = {
                    "eligible": n_pre >= MIN_VALID_REPORTS,
                    "n_pre": n_pre,
                    "L_day": int(fd[-1]),          # last by (end, filing) order
                    "first_valid_end_pre": int(ed[0]),
                }
            evs.append(ev)
        return evs


def candidate_block(prep, ev, variant, cutoff_mode, stats_cache):
    """Cohort candidate block for one event: every non-failed firm inside the
    cohort window with at least three valid reports at the cutoff.

    Sector restriction is NOT applied here; it is a mask applied downstream so
    that the {cohort and sector, cohort only} dimension can be swept.
    """
    vinfo = ev["variant"][variant]
    if not vinfo["eligible"]:
        return None
    cutoff = vinfo["L_day"] if cutoff_mode == "last_filing" else ev["event_day"]
    key = (variant, int(cutoff))
    if key not in stats_cache:
        stats_cache[key] = prep.stats_at(variant, cutoff)
    st = stats_cache[key]
    cand = (prep.has_first_valid_end
            & (np.abs(prep.first_valid_end_day - vinfo["first_valid_end_pre"])
               <= COHORT_DAYS)
            & (st["n_valid"] >= MIN_VALID_REPORTS)
            & ~prep.failed_mask
            & prep.pool["poolA_prerepair"])
    idx = np.flatnonzero(cand)
    blk = {"idx": idx, "sic": prep.sic[idx]}
    for m in METRIC_COLS:
        for pre in ("base_", "final_", "D_"):
            blk[pre + m] = st[pre + m][idx]
    # the failed firm's own stats at its own last pre-event filing
    fkey = (variant, int(vinfo["L_day"]))
    if fkey not in stats_cache:
        stats_cache[fkey] = prep.stats_at(variant, fkey[1])
    fst = stats_cache[fkey]
    blk["failed"] = {k: float(fst[k][ev["code"]]) for k in
                     [p + m for m in METRIC_COLS
                      for p in ("base_", "final_", "D_")]}
    # active-filer flag: control filed anything within SILENCE_DAYS before the
    # event date (cut_table_for_pool uses the event date for this screen)
    day, ok = prep.last_filing_day_before(ev["event_day"])
    blk["active"] = ok[idx] & ((ev["event_day"] - day[idx]) <= SILENCE_DAYS)
    return blk


def load_prep(rebuild=False):
    """Rebuild in process. Construction is under a second, so nothing large is
    written anywhere; the scratchpad cache path is kept only for reference."""
    return Prep()


if __name__ == "__main__":
    p = load_prep()
    print(f"firms {p.nfirm}, failed events {len(p.events)}")
    for k, v in p.pool.items():
        print(f"  {k}: {int(v.sum())}")
