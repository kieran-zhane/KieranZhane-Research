#!/usr/bin/env python3
"""
03_prior_cert.py - UK-15 G2 pipeline, step 3.

Second streaming pass over the register: for every property that received a
BUS-era retrofit heat-pump lodgement, find its latest certificate BEFORE that
lodgement. This gives

  - the observed-switcher subsample (properties with an earlier non-heat-pump
    certificate), used by attack A as a lodgement-propensity-conditioned
    universe;
  - the pre-install main_fuel, which is the property-level test of the
    gas-grid confound (was the dwelling on mains gas before the heat pump?);
  - the pre-install EPC band.

Deterministic. Writes data/processed/prior_cert.parquet.
"""

from __future__ import annotations

import re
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

CHUNK = 500_000
BUS_START = "2022-05-23"
BUS_END = "2026-03-31"
HP_RE = re.compile(r"heat pump|pwmp gwres", re.IGNORECASE)
USECOLS = ["uprn", "lodgement_date", "main_fuel", "current_energy_rating",
           "mainheat_description"]


def year_files() -> list[Path]:
    return [EPC_DIR / f"certificates-{y}.csv" for y in range(2012, 2027)
            if (EPC_DIR / f"certificates-{y}.csv").exists()]


def main() -> None:
    hp = pd.read_parquet(PROC / "hp_lodgements.parquet",
                         columns=["uprn", "lodgement_date", "transaction_type"])
    hp["uprn_i"] = pd.to_numeric(hp["uprn"], errors="coerce")
    tt = hp["transaction_type"].fillna("").str.lower()
    bus = hp[(hp["lodgement_date"] >= BUS_START)
             & (hp["lodgement_date"] <= BUS_END)
             & (~tt.str.contains("new dwelling"))
             & hp["uprn_i"].notna()].copy()
    first = (bus.groupby("uprn_i")["lodgement_date"].min()
             .rename("hp_date").reset_index())
    first["uprn_i"] = first["uprn_i"].astype("int64")
    print(f"BUS-era retrofit heat-pump UPRNs: {len(first):,}")

    keys = np.sort(first["uprn_i"].to_numpy())
    dates = first.set_index("uprn_i")["hp_date"]

    best: dict[int, tuple[str, str, str, bool]] = {}
    t0 = time.time()
    for f in year_files():
        for ch in pd.read_csv(f, usecols=USECOLS, dtype=str, chunksize=CHUNK,
                              encoding="utf-8", on_bad_lines="skip",
                              low_memory=False):
            u = pd.to_numeric(ch["uprn"], errors="coerce")
            m = u.notna().to_numpy()
            if not m.any():
                continue
            ui = np.zeros(len(ch), dtype="int64")
            ui[m] = u[m].astype("int64")
            pos = np.searchsorted(keys, ui)
            pos = np.clip(pos, 0, len(keys) - 1)
            hit = m & (keys[pos] == ui)
            if not hit.any():
                continue
            d = ch.loc[hit].copy()
            d["uprn_i"] = ui[hit]
            d["hp_date"] = d["uprn_i"].map(dates)
            d = d[d["lodgement_date"] < d["hp_date"]]
            if not len(d):
                continue
            d["is_hp"] = d["mainheat_description"].fillna("").str.contains(HP_RE)
            for uu, ld, mf, er, ih in zip(d["uprn_i"], d["lodgement_date"],
                                          d["main_fuel"].fillna(""),
                                          d["current_energy_rating"].fillna(""),
                                          d["is_hp"]):
                cur = best.get(uu)
                if cur is None or ld > cur[0]:
                    best[uu] = (ld, mf, er, bool(ih))
        print(f"  {f.name}: matched priors {len(best):,} "
              f"({time.time() - t0:.0f}s)", flush=True)

    out = pd.DataFrame(
        [(u, v[0], v[1], v[2], v[3]) for u, v in best.items()],
        columns=["uprn_i", "prior_date", "prior_main_fuel", "prior_band",
                 "prior_is_hp"])
    out = first.merge(out, on="uprn_i", how="left")
    out["prior_is_hp"] = out["prior_is_hp"].astype("boolean")
    out.to_parquet(PROC / "prior_cert.parquet", index=False)

    has_prior = out["prior_date"].notna()
    nonhp = has_prior & (out["prior_is_hp"] == False)  # noqa: E712
    washp = has_prior & (out["prior_is_hp"] == True)   # noqa: E712
    print(f"\nwith any prior certificate: {has_prior.sum():,} "
          f"({has_prior.mean():.1%})")
    print(f"latest prior certificate is NON-heat-pump (observed switch): "
          f"{nonhp.sum():,} ({nonhp.mean():.1%})")
    print(f"latest prior certificate ALREADY shows a heat pump "
          f"(detector false positive for a BUS-era install): "
          f"{washp.sum():,} ({washp.mean():.1%})")
    pf = out.loc[nonhp, "prior_main_fuel"].fillna("").str.lower()
    print("\npre-install main_fuel among observed switchers (top 10):")
    print(pf.value_counts().head(10).to_string())
    print(f"\nshare on mains gas before install: "
          f"{pf.str.contains('mains gas').mean():.3f}")


if __name__ == "__main__":
    main()
