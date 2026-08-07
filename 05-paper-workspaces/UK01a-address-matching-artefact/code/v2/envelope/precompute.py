#!/usr/bin/env python3
"""Precompute two small side tables so the envelope sweep never touches the
big register files again.

  1. n_at_pn per company_number  -- a6_clustering_ladder.refilter()'s
     concentration key (postcode + primary street number), counted on the FULL
     register exactly as refilter() does, then kept only for the analysis
     sample's companies.
  2. lodgement_year per premises_key -- a5_vintage.attach_vintage().

Streamed row group by row group; nothing over 50 MB is held.
"""
from __future__ import annotations

import gc
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

P = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
         "Summer 2026 Research/05-paper-workspaces/UK01a-address-matching-artefact")
PROC = P / "data" / "processed"
OUT = Path(__file__).resolve().parent

sample_cn = pd.read_parquet(PROC / "analysis_sample.parquet",
                            columns=["company_number"])["company_number"]
want = set(sample_cn.astype(str))
print(f"sample companies: {len(want):,}")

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
        print(f"  row group {i}/{pf.metadata.num_row_groups}", flush=True)

allh = np.concatenate(hashes)
del hashes
gc.collect()
uniq, cnt = np.unique(allh, return_counts=True)
print(f"register rows with a key: {len(allh):,}; distinct pn keys: {len(uniq):,}")
del allh
gc.collect()

cn = np.concatenate(keep_cn)
hh = np.concatenate(keep_h)
n_at_pn = cnt[np.searchsorted(uniq, hh)]
out = pd.DataFrame({"company_number": cn, "n_at_pn": n_at_pn.astype("int32")})
out = out.drop_duplicates("company_number")
out.to_parquet(OUT / "n_at_pn.parquet", index=False)
print(f"wrote n_at_pn.parquet: {len(out):,} rows; "
      f"<=5 share {float((out['n_at_pn'] <= 5).mean()):.4f}")

del uniq, cnt, cn, hh, n_at_pn, out
gc.collect()

prem = pd.read_parquet(PROC / "epc_premises.parquet",
                       columns=["premises_key", "lodgement_date"])
prem["lodgement_year"] = prem["lodgement_date"].dt.year.astype("Int16")
prem[["premises_key", "lodgement_year"]].to_parquet(OUT / "lodgement.parquet",
                                                    index=False)
print(f"wrote lodgement.parquet: {len(prem):,} rows")
