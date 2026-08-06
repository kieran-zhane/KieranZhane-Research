"""UK-22 v2: A6 exit-definition integrity (re-identification and uncounted departures)."""
from __future__ import annotations

import os

import numpy as np
import pandas as pd

import v2common as V
from v2common import RAW, RESULTS, SEED

import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from common import TEC_SNAPSHOTS, norm_series  # noqa: E402

SNAPS = [s for s, _ in TEC_SNAPSHOTS]
TS = {s: pd.Timestamp(s) for s in SNAPS}


def load_snapshots() -> pd.DataFrame:
    frames = []
    for snap, fname in TEC_SNAPSHOTS:
        df = pd.read_csv(os.path.join(RAW, fname), low_memory=False)
        df.columns = [c.replace("﻿", "").strip() for c in df.columns]
        df["pid"] = df["Project ID"].astype(str).str.slice(0, 15)
        pno = ("Project Number" if "Project Number" in df.columns
               else ("Project No" if "Project No" in df.columns else None))
        df["proj_no"] = df[pno].astype(str) if pno else pd.NA
        df = df.sort_values(["pid", "MW Effective From"], na_position="first")
        g = df.groupby("pid", as_index=False).agg(
            cum_max=("Cumulative Total Capacity (MW)", "max"),
            cum_last=("Cumulative Total Capacity (MW)", "last"),
            net_inc=("MW Increase / Decrease", "sum"),
            customer=("Customer Name", "first"),
            project_name=("Project Name", "first"),
            connection_site=("Connection Site", "first"),
            status=("Project Status", "last"),
            proj_no=("proj_no", "first"))
        g["snapshot"] = snap
        g["has_pno"] = pno is not None
        frames.append(g)
    p = pd.concat(frames, ignore_index=True)
    p["triple"] = (norm_series(p["project_name"]).fillna("") + "|" +
                   norm_series(p["connection_site"]).fillna("") + "|" +
                   norm_series(p["customer"]).fillna(""))
    return p


def terminal_states(p: pd.DataFrame) -> list[str]:
    """Derived, not listed: a status is terminal if no persisting project is
    ever observed leaving it for a different status."""
    outs = {}
    for a, b in zip(SNAPS[:-1], SNAPS[1:]):
        A = p[p.snapshot == a].set_index("pid")["status"]
        B = p[p.snapshot == b].set_index("pid")["status"]
        j = A.to_frame("a").join(B.to_frame("b"), how="inner")
        for s, grp in j.groupby("a"):
            outs.setdefault(s, [0, 0])
            outs[s][0] += int((grp["b"] != s).sum())
            outs[s][1] += len(grp)
    return sorted([s for s, (o, n) in outs.items() if o == 0]), \
        {str(s): {"out_transitions": o, "at_risk": n} for s, (o, n) in outs.items()}


def analyse(p: pd.DataFrame, term=None, term_tab=None) -> dict:
    if term is None:
        term, term_tab = terminal_states(p)
    ivs, exits_rows = [], []
    cond_prev = {}
    d_first = set()
    for a, b in zip(SNAPS[:-1], SNAPS[1:]):
        A = p[p.snapshot == a]
        B = p[p.snapshot == b]
        yrs = (TS[b] - TS[a]).days / 365.25
        setB = set(B["pid"])
        ex = A[~A["pid"].isin(setB)]
        both_pno = bool(A["has_pno"].iloc[0]) and bool(B["has_pno"].iloc[0])
        pnoB = set(B.loc[B["proj_no"].notna() &
                         (B["proj_no"].astype(str) != "nan"), "proj_no"].astype(str))
        tripB = set(B["triple"])
        for _, r in ex.iterrows():
            by_pno = bool(both_pno and str(r["proj_no"]) in pnoB
                          and str(r["proj_no"]) not in ("nan", "<NA>"))
            by_trip = bool(r["triple"] in tripB and r["triple"] != "||")
            exits_rows.append({"from": a, "to": b, "pid": r["pid"],
                               "reid_pno": by_pno, "reid_triple": by_trip,
                               "reid_any": by_pno or by_trip,
                               "pno_checkable": both_pno})
        # uncounted departures: first interval in which the condition turns true
        Bp = B[B["pid"].isin(setA if False else set(A["pid"]))].copy()
        cl = pd.to_numeric(Bp["cum_last"], errors="coerce").fillna(0.0)
        ni = pd.to_numeric(Bp["net_inc"], errors="coerce").fillna(0.0)
        condB = ((cl <= 0) | (ni <= 0) | Bp["status"].isin(term)).to_numpy()
        n_new = 0
        for pid, c in zip(Bp["pid"].to_numpy(), condB):
            if c and not cond_prev.get(pid, False) and pid not in d_first:
                d_first.add(pid)
                n_new += 1
            cond_prev[pid] = bool(c)
        ivs.append({"from": a, "to": b, "years": yrs, "at_risk": len(A),
                    "exits": len(ex), "uncounted": n_new})
    E = pd.DataFrame(exits_rows)
    n_ex = len(E)
    r_any = float(E["reid_any"].mean()) if n_ex else 0.0
    r_pno = float(E.loc[E["pno_checkable"], "reid_pno"].mean()) \
        if E["pno_checkable"].any() else float("nan")
    r_trip = float(E["reid_triple"].mean()) if n_ex else 0.0
    d = len(d_first)

    # Leg 3: lambda and S under the four combinations
    iv = pd.DataFrame(ivs)
    pyears = float((iv["at_risk"] * iv["years"]).sum())
    reid_by_iv = (E.groupby(["from", "to"])["reid_any"].sum()
                  if n_ex else pd.Series(dtype=float))
    # uncounted departures allocated to the interval in which they first qualify
    combos = {}
    for rm in (False, True):
        for cz in (False, True):
            ex_i = iv["exits"].to_numpy(float).copy()
            if rm:
                for k, (a, b) in enumerate(zip(SNAPS[:-1], SNAPS[1:])):
                    ex_i[k] -= float(reid_by_iv.get((a, b), 0.0))
            extra = d if cz else 0
            tot = ex_i.sum() + extra
            lam = 100.0 * tot / pyears
            # discrete survival, extra departures spread pro rata over intervals
            add = (extra * ex_i / ex_i.sum()) if (extra and ex_i.sum() > 0) else \
                np.zeros(len(ex_i))
            S = float(np.prod(1 - (ex_i + add) / iv["at_risk"].to_numpy(float)))
            combos[f"reid_removed={rm},zero_counted={cz}"] = {
                "exits": round(float(tot), 2), "lambda_pc_per_yr": round(lam, 4),
                "S_3_42y": round(S, 4)}
    lam_max = max(v["lambda_pc_per_yr"] for v in combos.values())
    S_min = min(v["S_3_42y"] for v in combos.values())
    if lam_max > 4.66 or S_min < 0.85 or r_any > 0.25:
        verd = "OVERTURNED"
    elif (2.80 < lam_max <= 4.66) or (0.10 < r_any <= 0.25) or \
            (0.85 <= S_min < 0.90):
        verd = "WEAKENED"
    else:
        verd = "SURVIVES"
    return {"exits_total": n_ex, "project_years": round(pyears, 1),
            "terminal_states_derived": term,
            "status_out_transitions": term_tab,
            "r_any": round(r_any, 4), "r_by_project_number": round(r_pno, 4)
            if r_pno == r_pno else None,
            "r_by_name_triple": round(r_trip, 4),
            "uncounted_departures_d": d, "combinations": combos,
            "lambda_max": lam_max, "S_min": S_min, "verdict": verd,
            "intervals": ivs}


# ---------------------------------------------------------------------------
def control_false(p: pd.DataFrame) -> pd.DataFrame:
    """Re-key 30 per cent of persisting projects each interval, preserving the
    project number and the name triple; take a further 5 per cent to zero."""
    rng = np.random.default_rng(SEED)
    q = p.copy()
    remap: dict[str, str] = {}
    for k, (a, b) in enumerate(zip(SNAPS[:-1], SNAPS[1:])):
        setA = set(q.loc[q.snapshot == a, "pid"])
        mb = q.snapshot == b
        pers = q.loc[mb & q["pid"].isin(setA), "pid"].to_numpy()
        if len(pers) == 0:
            continue
        n_re = int(0.30 * len(pers))
        pick = rng.choice(pers, size=n_re, replace=False)
        for j, pid in enumerate(pick):
            remap[pid] = f"RK{k}_{j}"
        later = q.snapshot.isin(SNAPS[k + 1:])
        q.loc[later, "pid"] = q.loc[later, "pid"].map(
            lambda x: remap.get(x, x))
        rest = np.setdiff1d(pers, pick)
        n_z = int(0.05 * len(pers))
        if n_z and len(rest):
            zed = rng.choice(rest, size=min(n_z, len(rest)), replace=False)
            zz = set(zed)
            m2 = q.snapshot.isin(SNAPS[k + 1:]) & q["pid"].isin(
                {remap.get(x, x) for x in zz})
            q.loc[m2, "cum_last"] = 0.0
    return q


def control_true(p: pd.DataFrame) -> pd.DataFrame:
    """Stable keys, no zeroing, no terminal transitions, exits at 2.3 pc a year."""
    rng = np.random.default_rng(SEED)
    first = p.groupby("pid")["snapshot"].min()
    alive = set(first[first == SNAPS[0]].index)
    rows = []
    base = p.drop_duplicates("pid").set_index("pid")
    for k, s in enumerate(SNAPS):
        if k > 0:
            yrs = (TS[s] - TS[SNAPS[k - 1]]).days / 365.25
            keep = []
            for pid in sorted(alive):
                if rng.random() >= 0.023 * yrs:
                    keep.append(pid)
            alive = set(keep)
            alive |= set(first[first == s].index)
        for pid in sorted(alive):
            b = base.loc[pid]
            rows.append({"pid": pid, "cum_max": max(float(b["cum_max"]) if
                                                    pd.notna(b["cum_max"]) else 1.0, 1.0),
                         "cum_last": 1.0, "net_inc": 1.0,
                         "customer": b["customer"], "project_name": b["project_name"],
                         "connection_site": b["connection_site"],
                         "status": "Scoping", "proj_no": b["proj_no"],
                         "snapshot": s, "has_pno": b["has_pno"],
                         "triple": b["triple"]})
    return pd.DataFrame(rows)


if __name__ == "__main__":
    p = load_snapshots()
    TERM, TERMTAB = terminal_states(p)
    print("derived terminal states:", TERM)
    print("status out-transitions:", TERMTAB)
    cf = analyse(control_false(p), TERM, TERMTAB)
    ct = analyse(control_true(p), TERM, TERMTAB)
    print("A6 control FALSE ->", cf["verdict"], "r", cf["r_any"],
          "lam", cf["lambda_max"], "S", cf["S_min"])
    print("A6 control TRUE  ->", ct["verdict"], "r", ct["r_any"],
          "lam", ct["lambda_max"], "S", ct["S_min"], "d", ct["uncounted_departures_d"])
    ok = cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES"
    real = analyse(p, TERM, TERMTAB) if ok else None
    if real:
        print("A6 REAL ->", real["verdict"], "exits", real["exits_total"],
              "r", real["r_any"], "r_pno", real["r_by_project_number"],
              "d", real["uncounted_departures_d"], "terminal",
              real["terminal_states_derived"])
        print("  combos:", real["combinations"])
    for x in (cf, ct):
        x.pop("intervals", None), x.pop("status_out_transitions", None)
    V.jdump({"A6": {"admissible": ok, "control_false": cf, "control_true": ct,
                    "real": real}}, os.path.join(RESULTS, "v2_a6.json"))
    print("wrote v2_a6.json")
