#!/usr/bin/env python3
"""
01b_stock_composition.py - UK-15 G2 pipeline, step 1b.

Third streaming pass, capturing the dwelling-stock composition the attack needs
as controls: property type, tenure, and the certificate-level mains-gas flag,
counted per postcode over the whole 2012-2026 register.

  n_flat / n_house / n_bungalow / n_maisonette   property_type mix
  n_social / n_private_rent / n_owner            tenure mix
  n_gasflag_known / n_gasflag_y                  certificate-level mains gas
  floor_area_sum / floor_area_n                  mean floor area

Writes data/processed/pc_composition.parquet. Deterministic.
"""

from __future__ import annotations

import time
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
np.random.seed(SEED)

WS = Path(__file__).resolve().parent.parent
EPC_DIR = Path(
    "/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
    "Summer 2026 Research/02-datasets/data/raw/epc"
)
PROC = WS / "data" / "processed"
CHUNK = 400_000
USECOLS = ["postcode", "property_type", "tenure", "mains_gas_flag",
           "total_floor_area"]


def main() -> None:
    parts: list[pd.DataFrame] = []
    t0 = time.time()
    for y in range(2012, 2027):
        f = EPC_DIR / f"certificates-{y}.csv"
        if not f.exists():
            continue
        acc: list[pd.DataFrame] = []
        for ch in pd.read_csv(f, usecols=USECOLS, dtype=str, chunksize=CHUNK,
                              encoding="utf-8", on_bad_lines="skip",
                              low_memory=False):
            pc = (ch["postcode"].fillna("").str.upper()
                  .str.replace(r"\s+", " ", regex=True).str.strip())
            pt = ch["property_type"].fillna("").str.lower()
            tn = ch["tenure"].fillna("").str.lower()
            gf = ch["mains_gas_flag"].fillna("").str.upper()
            fa = pd.to_numeric(ch["total_floor_area"], errors="coerce")
            d = pd.DataFrame({
                "postcode": pc,
                "n_flat": pt.str.startswith("flat").astype("int32"),
                "n_house": pt.str.startswith("house").astype("int32"),
                "n_bungalow": pt.str.startswith("bungalow").astype("int32"),
                "n_maisonette": pt.str.startswith("maisonette").astype("int32"),
                "n_social": tn.str.contains("social").astype("int32"),
                "n_private_rent": tn.str.contains("private").astype("int32"),
                "n_owner": tn.str.contains("owner").astype("int32"),
                "n_gasflag_known": gf.isin(["Y", "N"]).astype("int32"),
                "n_gasflag_y": (gf == "Y").astype("int32"),
                "floor_area_sum": fa.fillna(0.0),
                "floor_area_n": fa.notna().astype("int32"),
            })
            acc.append(d.groupby("postcode", sort=False).sum())
        parts.append(pd.concat(acc).groupby(level=0).sum())
        print(f"  {f.name} done ({time.time() - t0:.0f}s)", flush=True)

    out = pd.concat(parts).groupby(level=0).sum().reset_index()
    out.to_parquet(PROC / "pc_composition.parquet", index=False)
    print(f"pc_composition: {len(out):,} postcodes, "
          f"{int(out['n_flat'].sum() + out['n_house'].sum()):,} "
          f"flat+house certificates, "
          f"gasflag known on {int(out['n_gasflag_known'].sum()):,}")


if __name__ == "__main__":
    main()
