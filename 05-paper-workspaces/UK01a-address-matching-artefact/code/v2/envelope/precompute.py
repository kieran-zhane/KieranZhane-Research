#!/usr/bin/env python3
"""Precompute two small side tables so the envelope sweep never touches the
big register files again.

  1. n_at_pn per company_number  -- a6_clustering_ladder.refilter()'s
     concentration key (postcode + primary street number), counted on the FULL
     register exactly as refilter() does, then kept only for the analysis
     sample's companies.
  2. lodgement_year per premises_key -- a5_vintage.attach_vintage().

Streamed row group by row group; nothing over 50 MB is held.

Both tables are derived artefacts of `data/processed/ch_addresses.parquet` and
`data/processed/epc_premises.parquet`, which `code/01_parse_epc.py` and
`code/02_match.py` build.  They are NOT inputs anyone has to find: run this
file, or just run `run_envelope.py`, which calls `build()` when either table is
missing.  Earlier revisions expected `lodgement.parquet` to be sitting beside
the runner already, which made the envelope unreproducible on a fresh checkout.
"""
from __future__ import annotations

import gc
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

# code/v2/envelope/precompute.py -> the workspace root
P = Path(__file__).resolve().parents[3]
PROC = P / "data" / "processed"
OUT = Path(__file__).resolve().parent

N_AT_PN = OUT / "n_at_pn.parquet"
LODGEMENT = OUT / "lodgement.parquet"


def build(verbose: bool = True) -> None:
    """Write n_at_pn.parquet and lodgement.parquet beside this file."""
    def say(*a):
        if verbose:
            print(*a, flush=True)

    sample_cn = pd.read_parquet(PROC / "analysis_sample.parquet",
                                columns=["company_number"])["company_number"]
    want = set(sample_cn.astype(str))
    say(f"sample companies: {len(want):,}")

    pf = pq.ParquetFile(PROC / "ch_addresses.parquet")
    hashes = []
    keep_cn, keep_h = [], []
    for i in range(pf.metadata.num_row_groups):
        t = pf.read_row_group(i, columns=["company_number", "postcode", "addr_norm",
                                          "primary_number", "reg_addr_key"])
        ch = t.to_pandas()
        del t
        ch = ch[ch["reg_addr_key"].notna()]
        pn = ch["primary_number"].astype("string")
        key = np.where(pn.notna(),
                       ch["postcode"].astype(str) + "|#" + pn.fillna("").astype(str),
                       ch["postcode"].astype(str) + "|@"
                       + ch["addr_norm"].fillna("").astype(str))
        h = pd.util.hash_array(np.asarray(key, dtype=object))
        hashes.append(h)
        m = ch["company_number"].astype(str).isin(want).to_numpy()
        keep_cn.append(ch["company_number"].astype(str).to_numpy()[m])
        keep_h.append(h[m])
        del ch, pn, key, h, m
        gc.collect()
        if i % 8 == 0:
            say(f"  row group {i}/{pf.metadata.num_row_groups}")

    allh = np.concatenate(hashes)
    del hashes
    gc.collect()
    uniq, cnt = np.unique(allh, return_counts=True)
    say(f"register rows with a key: {len(allh):,}; distinct pn keys: {len(uniq):,}")
    del allh
    gc.collect()

    cn = np.concatenate(keep_cn)
    hh = np.concatenate(keep_h)
    n_at_pn = cnt[np.searchsorted(uniq, hh)]
    out = pd.DataFrame({"company_number": cn, "n_at_pn": n_at_pn.astype("int32")})
    out = out.drop_duplicates("company_number")
    out.to_parquet(N_AT_PN, index=False)
    say(f"wrote n_at_pn.parquet: {len(out):,} rows; "
        f"<=5 share {float((out['n_at_pn'] <= 5).mean()):.4f}")

    del uniq, cnt, cn, hh, n_at_pn, out
    gc.collect()

    prem = pd.read_parquet(PROC / "epc_premises.parquet",
                           columns=["premises_key", "lodgement_date"])
    prem["lodgement_year"] = prem["lodgement_date"].dt.year.astype("Int16")
    prem[["premises_key", "lodgement_year"]].to_parquet(LODGEMENT, index=False)
    say(f"wrote lodgement.parquet: {len(prem):,} rows")


def ensure(verbose: bool = True) -> None:
    """Build the side tables only if one of them is missing."""
    if N_AT_PN.exists() and LODGEMENT.exists():
        return
    missing = [p.name for p in (N_AT_PN, LODGEMENT) if not p.exists()]
    if verbose:
        print(f"side table(s) {missing} absent; rebuilding from "
              f"data/processed/ ...", flush=True)
    build(verbose=verbose)


if __name__ == "__main__":
    build()
