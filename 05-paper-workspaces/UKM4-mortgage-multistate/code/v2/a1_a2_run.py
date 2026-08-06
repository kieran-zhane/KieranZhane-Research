"""A1 and A2 on the FULL population: every origination quarter's raw SFLLD
monthly performance file, 1999Q1 to 2025Q3. No model, no state rule beyond the
manuscript's own current-period modification-flag definition.

The accumulators and the two verdict functions are imported unchanged from
raw_scan.py, which is the same code the positive controls were gated on.
"""
from __future__ import annotations

import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import raw_scan as R  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "results"
WORKERS = 4
R.CHUNK = 1_000_000


def one(key: str):
    qs = R.quarters()
    a1, a2 = R.A1Acc(), R.A2Acc()
    for ch in R.stream(qs[key].performance, chunksize=R.CHUNK):
        a1.add(ch)
        a2.add(ch)
    a2.close()
    return key, a1, a2


def main() -> None:
    t0 = time.time()
    keys = sorted(R.quarters())
    print(f"A1/A2 population scan: {len(keys)} quarters, {WORKERS} workers",
          flush=True)
    A1, A2 = R.A1Acc(), R.A2Acc()
    done = 0
    with Pool(WORKERS) as pool:
        for key, a1, a2 in pool.imap_unordered(one, keys):
            A1.merge(a1)
            A2.merge(a2)
            done += 1
            if done % 10 == 0 or done == len(keys):
                print(f"  {done}/{len(keys)} ({time.time()-t0:.0f}s) last={key}",
                      flush=True)

    # n_panel_calm is measured from the rebuilt panel, not typed, when available
    n_calm = None
    try:
        import pyarrow.parquet as pq
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "_ex", Path(__file__).resolve().parents[1] / "01_extract_states.py")
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        fmod = mod.STATE_NAMES.index("FORB_MOD")
        pf = pq.ParquetFile(
            "/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---Kieran-s-"
            "MacBook-Air-Portfolio-Summer-2026-Research/"
            "a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/ukm4_parts_v3/panel.parquet")
        n_calm = 0
        for b in pf.iter_batches(batch_size=4_000_000,
                                 columns=["from_state", "regime"]):
            d = b.to_pandas()
            n_calm += int(((d["from_state"] == fmod) & (d["regime"] == "calm_pre")).sum())
    except Exception as e:                                   # panel not built yet
        print(f"  [warn] panel calm cell not measured: {e}", flush=True)
    n_used = n_calm if n_calm else 367
    res = {"n_quarters": len(keys), "n_panel_calm_measured": n_calm,
           "n_panel_calm_used": n_used,
           "A1": R.a1_verdict(A1), "A2": R.a2_verdict(A2, n_used),
           "rows_scanned": int(sum(A1.rows_by_month.values()))}
    import pickle
    with open(OUT / "v2_a1_a2_acc.pkl", "wb") as fh:
        pickle.dump({"A1": A1, "A2": A2}, fh)
    (OUT / "v2_a1_a2_population.json").write_text(json.dumps(res, indent=1))
    print(f"A1 {res['A1']['verdict']}  bac n_pre={res['A1']['bac']['n_pre']:,}/"
          f"{res['A1']['bac']['n_all']:,}  pdef n_pre={res['A1']['pdef']['n_pre']:,}/"
          f"{res['A1']['pdef']['n_all']:,}", flush=True)
    print(f"A2 {res['A2']['verdict']}  R_pop={res['A2']['R_pop']} "
          f"rate={res['A2']['run_rate_multi']:.6f} q={res['A2']['q_zero']:.4f}",
          flush=True)
    print(f"rows={res['rows_scanned']:,} total {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
