"""One streaming pass over the panel that produces everything A3 to A6 need.

Runs the paper's own pass-B loop (including its adaptive-Bernoulli reservoir and
its rng consumption order) so the reservoir index sets it emits are the ones the
shipped tables were computed on, and alongside it accumulates FULL-CELL binned
sufficient statistics for the whole derived family x regime x transition grid.

Writes results/v2_grid.pkl for the attack scripts to adjudicate.
"""
from __future__ import annotations

import pickle
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

sys.path.insert(0, str(Path(__file__).resolve().parent))
import grid_core as G  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "results"
# the 233 MB regenerable grid pickle lives OUTSIDE results/ (large-intermediate rule)
GRID_DIR = Path(__file__).resolve().parents[2] / "data" / "processed"
t0 = time.time()


def main() -> None:
    models, med, mu, sd, rng, n_train = G.fit_families()
    families = list(models)                      # by reflection, not typed
    names = G.state_names()
    pf = pq.ParquetFile(G.PANEL)

    # ---- derive the candidate spaces from the panel itself ----------------- #
    trans_seen, regimes_seen = set(), set()
    for b in pf.iter_batches(batch_size=4_000_000,
                             columns=["from_state", "to_state", "regime"]):
        d = b.to_pandas()
        d = d[d["to_state"] <= 5]
        trans_seen |= set(map(tuple, d[["from_state", "to_state"]]
                              .drop_duplicates().to_numpy().tolist()))
        regimes_seen |= set(d["regime"].unique().tolist())
    # derived filter, not a hand list: a transition changes state, and it must
    # originate in a non-absorbing state (absorbing states emit no rows).
    TR = sorted((f, t) for f, t in trans_seen if f != t)
    print(f"[derive] states={names}", flush=True)
    print(f"[derive] transitions={len(TR)} regimes={sorted(regimes_seen)}", flush=True)
    S_CUR, S_D30, S_D90, S_FMOD = (names.index("CURRENT"), names.index("DELINQ_EARLY"),
                                   names.index("DELINQ_SERIOUS"), names.index("FORB_MOD"))
    GROUPS = sorted(regimes_seen - {"calm_pre"}) + ["calm_control", "calm_train"]

    cells: dict = {}                 # (fam, grp, f, t) -> Cell     FULL cell
    res: dict = {}                   # (fam, grp, f, t) -> pipeline reservoir
    rowlvl: dict = {}                # grp -> row-level store for from_state D90
    for m in families:
        for g in GROUPS:
            for f, t in TR:
                res[(m, g, f, t)] = {"pp": [], "yy": [], "ids": [],
                                     "rate": 1.0, "buf": 0, "n": 0, "ev": 0}

    def reservoir_add(a, p, y, ids):
        """Verbatim from 03_calibration_gse.py; ids ride along without rng use."""
        if a["rate"] < 1.0:
            keep = rng.random(len(p)) < a["rate"]
            p, y, ids = p[keep], y[keep], ids[keep]
        if len(p):
            a["pp"].append(p); a["yy"].append(y); a["ids"].append(ids)
            a["buf"] += len(p)
        while a["buf"] > G.RES_CAP:
            pp = np.concatenate(a["pp"]); yy = np.concatenate(a["yy"])
            ii = np.concatenate(a["ids"])
            m_ = rng.random(len(pp)) < 0.5
            a["pp"] = [pp[m_]]; a["yy"] = [yy[m_]]; a["ids"] = [ii[m_]]
            a["buf"] = int(m_.sum())
            a["rate"] *= 0.5

    offset = 0
    for batch in pf.iter_batches(batch_size=2_000_000, columns=G.COLS):
        d = batch.to_pandas()
        d = d.assign(_rid=np.arange(offset, offset + len(d), dtype=np.int64))
        offset += len(d)
        d = d[d["to_state"] <= 5]
        grp = d["regime"].copy()
        calm = grp == "calm_pre"
        if calm.any():
            ctrl = calm & (G.loan_hash(d["loan_id"]) == 0)
            grp = grp.mask(calm, "calm_train")
            grp = grp.mask(ctrl, "calm_control")
        d = d.assign(_grp=grp)
        if not len(d):
            continue
        X = G.feats(d, med, mu, sd)
        fs = d["from_state"].to_numpy()
        ts = d["to_state"].to_numpy()
        rid = d["_rid"].to_numpy()
        age = d["loan_age"].to_numpy()
        Pm, Pm_raw = {}, {}
        for mname, model in models.items():
            Pm[mname] = G.predict(model, mname, X, fs, prior_correct=True)
            if mname == "mlp_hazard":
                Pm_raw[mname] = G.predict(model, mname, X, fs, prior_correct=False)
        for mname in families:
            P = Pm[mname]
            for r in d["_grp"].unique():
                mr = (d["_grp"] == r).to_numpy()
                if r != "calm_train":
                    _ = rng.random(mr.sum())        # pipeline's pooled 5% draw
                for f, t in TR:
                    mk = mr & (fs == f)
                    if not mk.any():
                        continue
                    p = P[mk, t]
                    y = (ts[mk] == t)
                    key = (mname, r, f, t)
                    a = res[key]
                    a["n"] += int(mk.sum()); a["ev"] += int(y.sum())
                    if r != "calm_train":
                        reservoir_add(a, p, y, rid[mk])
                    c = cells.get(key)
                    if c is None:
                        c = cells[key] = G.Cell()
                    c.add(p, y)
        # row-level store for the two serious-delinquency transitions (A5, A6)
        msel = fs == S_D90
        if msel.any():
            rec = {"rid": rid[msel], "grp": d["_grp"].to_numpy()[msel],
                   "to": ts[msel], "age": age[msel]}
            for mname in families:
                rec[mname] = Pm[mname][msel].astype(np.float64)
            rec["mlp_hazard__nocorr"] = Pm_raw["mlp_hazard"][msel].astype(np.float64)
            rowlvl.setdefault("all", []).append(rec)
        if offset % 20_000_000 < 2_000_000:
            print(f"  ...{offset:,} rows ({time.time()-t0:.0f}s)", flush=True)

    print(f"[B] pass done ({time.time()-t0:.0f}s)", flush=True)

    # compact
    out_cells = {}
    for k, c in cells.items():
        idx, pos, neg, rep = c.compact()
        out_cells[k] = dict(idx=idx, pos=pos, neg=neg, rep=rep,
                            n=c.n, ev=c.ev, sum_p=c.sum_p_all)
    out_res = {}
    for k, a in res.items():
        if a["n"] == 0:
            continue
        ids = np.concatenate(a["ids"]) if a["ids"] else np.array([], np.int64)
        p = np.concatenate(a["pp"]) if a["pp"] else np.array([])
        y = np.concatenate(a["yy"]) if a["yy"] else np.array([], bool)
        # the pipeline's own gate for reporting an AUC on a reservoir cell
        auc = None
        if len(p) and y.sum() >= 20 and (len(y) - y.sum()) >= 20:
            cc = G.Cell(); cc.add(p, y)
            _i, pos, neg, rep = cc.compact()
            auc = G.auc_binned(pos, neg)
        e = dict(n=a["n"], ev=a["ev"], rate=a["rate"], res_n=int(len(p)),
                 res_ev=int(y.sum()) if len(y) else 0, auc_reservoir=auc)
        if k[2] == S_D90:            # only the two A6 transitions need row detail
            e.update(ids=ids, p=p, y=y)
        out_res[k] = e
    rl = {}
    if rowlvl:
        parts = rowlvl["all"]
        rl = {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}

    GRID_DIR.mkdir(parents=True, exist_ok=True)
    with open(GRID_DIR / "v2_grid.pkl", "wb") as fh:
        pickle.dump(dict(families=families, states=names, transitions=TR,
                         groups=GROUPS, cells=out_cells, res=out_res, rowlvl=rl,
                         n_train=n_train, S=dict(CUR=S_CUR, D30=S_D30,
                                                 D90=S_D90, FMOD=S_FMOD)), fh)
    print(f"wrote {GRID_DIR/'v2_grid.pkl'}  total {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
