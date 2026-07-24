"""UK-41 G1 step 2: range-read five more StockEtablissement columns at census scale.

Columns: dateCreationEtablissement, dateDebut, activitePrincipaleEtablissement,
nomenclatureActivitePrincipaleEtablissement, trancheEffectifsEtablissement.
Saved row-aligned with data/processed/etab_census.parquet (same row-group order).
Alignment verified against the cached Stage-0 field sample (row group 0).
Byte accounting to results/g1_sirene_extra.json.
"""

import runpy
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

sys.path.insert(0, str(Path(__file__).resolve().parent))
from uk41_lib import PROC, RES, save_json, d2i, naf_section_codes, NA_I32

ns = runpy.run_path(str(Path(__file__).resolve().parent / "00_stage0.py"),
                    run_name="not_main")
RangeHTTPFile = ns["RangeHTTPFile"]
URLS = ns["URLS"]

COLS = ["dateCreationEtablissement", "dateDebut", "activitePrincipaleEtablissement",
        "nomenclatureActivitePrincipaleEtablissement", "trancheEffectifsEtablissement"]

TRANCHE_CODE = {c: i for i, c in enumerate(
    ["NN", "00", "01", "02", "03", "11", "12", "21", "22", "31", "32",
     "41", "42", "51", "52", "53"])}


def main():
    out = PROC / "etab_extra.parquet"
    state = {}
    if out.exists():
        print("[cache] etab_extra.parquet exists")
        return
    f = RangeHTTPFile(URLS["sirene_etab"])
    pf = pq.ParquetFile(f)
    md = pf.metadata
    print(f"remote parquet: rows {md.num_rows:,}, row groups {md.num_row_groups}")
    creation, debut, naf, nomen, tranche = [], [], [], [], []
    t0 = time.time()
    for rg in range(md.num_row_groups):
        t = pf.read_row_group(rg, columns=COLS, use_threads=False)
        dfrg = t.to_pandas()
        del t
        creation.append(d2i(dfrg["dateCreationEtablissement"]))
        debut.append(d2i(dfrg["dateDebut"]))
        naf.append(naf_section_codes(dfrg["activitePrincipaleEtablissement"],
                                     dfrg["nomenclatureActivitePrincipaleEtablissement"]))
        nomen.append((dfrg["nomenclatureActivitePrincipaleEtablissement"] == "NAFRev2")
                     .fillna(False).to_numpy())
        tranche.append(dfrg["trancheEffectifsEtablissement"].map(TRANCHE_CODE)
                       .fillna(-1).astype(np.int8).to_numpy())
        if rg == 0:
            # alignment check against the Stage-0 field sample (first 50,000 rows = rg 0)
            samp = pd.read_parquet(PROC / "etab_fieldsample.parquet",
                                   columns=["dateCreationEtablissement", "dateDebut",
                                            "activitePrincipaleEtablissement"])
            k = min(50000, len(dfrg))
            a = d2i(samp["dateCreationEtablissement"].iloc[:k])
            b = creation[0][:k]
            match_creation = bool(np.array_equal(a, b))
            match_naf = bool(
                (samp["activitePrincipaleEtablissement"].iloc[:k].fillna("~")
                 .to_numpy() ==
                 dfrg["activitePrincipaleEtablissement"].iloc[:k].fillna("~")
                 .to_numpy()).all())
            state["alignment_rg0_creation"] = match_creation
            state["alignment_rg0_naf"] = match_naf
            print(f"alignment check on row group 0: creation {match_creation}, "
                  f"naf {match_naf}")
            assert match_creation and match_naf, "row order misalignment vs Stage-0 sample"
        del dfrg
        if rg % 40 == 0:
            print(f"   rg {rg}/{md.num_row_groups}, {f.bytes_fetched/1e6:,.0f} MB, "
                  f"{time.time()-t0:,.0f}s", flush=True)
    df = pd.DataFrame({
        "creation_days": np.concatenate(creation),
        "period_start_days": np.concatenate(debut),
        "section_code": np.concatenate(naf),
        "naf_rev2": np.concatenate(nomen),
        "tranche_code": np.concatenate(tranche),
    })
    assert len(df) == md.num_rows
    df.to_parquet(out, index=False)
    state.update({
        "rows": int(len(df)),
        "bytes_fetched": int(f.bytes_fetched),
        "n_requests": int(f.n_requests),
        "creation_missing_share": float((df["creation_days"] == NA_I32).mean()),
        "period_start_missing_share": float((df["period_start_days"] == NA_I32).mean()),
        "naf_rev2_share": float(df["naf_rev2"].mean()),
        "section_X_share": float((df["section_code"] == 21).mean()),
        "columns": COLS,
    })
    print(f"done: {len(df):,} rows, {f.bytes_fetched:,} bytes via {f.n_requests} requests")
    save_json(RES / "g1_sirene_extra.json", state)


if __name__ == "__main__":
    main()
