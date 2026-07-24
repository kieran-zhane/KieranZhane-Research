# UK36 G1: rebuild the E&W EPC aggregate at LA x lodgement-year x band x fuel.
# The UK04 aggregate (LA x year x band x tenure) lacks the fuel dimension; the
# pre-specified fuel attack (the UK-12 lesson) needs it. The 68 GB register is
# read in place from 02-datasets in bounded-memory chunks; only the aggregate
# (a few hundred KB) is written into this workspace. Deterministic, SEED n/a.

from pathlib import Path

import pandas as pd

EPC_DIR = Path(
    "/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
    "Summer 2026 Research/02-datasets/data/raw/epc"
)
W = Path(__file__).resolve().parent.parent
OUT = W / "data" / "processed" / "ew_epc_la_year_band_fuel.csv"

USECOLS = ["local_authority", "current_energy_rating", "lodgement_date", "main_fuel"]
CHUNK = 1_000_000
VALID_BANDS = set("ABCDEFG")

SOLID_TOKENS = ("wood", "coal", "anthracite", "smokeless", "biomass", "dual fuel", "solid")


def fuel_cat(s: str) -> str:
    if s is None or s != s or str(s).strip() == "":
        return "unknown"
    t = str(s).lower()
    if "mains gas" in t:
        return "mains_gas"
    if "electric" in t:
        return "electricity"
    if "oil" in t or "b30" in t or "biodiesel" in t:
        return "oil"
    if "lpg" in t or "lng" in t:
        return "lpg"
    if any(k in t for k in SOLID_TOKENS):
        return "solid_biomass"
    if "community" in t or "heat network" in t:
        return "community"
    return "other"


def main() -> None:
    parts = []
    for y in range(2012, 2027):
        f = EPC_DIR / f"certificates-{y}.csv"
        if not f.exists():
            continue
        n = 0
        for chunk in pd.read_csv(
            f, usecols=USECOLS, dtype=str, chunksize=CHUNK,
            encoding="utf-8", on_bad_lines="skip", low_memory=False,
        ):
            n += len(chunk)
            chunk["band"] = chunk["current_energy_rating"].str.strip().str.upper()
            chunk = chunk[chunk["band"].isin(VALID_BANDS)]
            chunk["fuel"] = [fuel_cat(v) for v in chunk["main_fuel"].to_numpy()]
            chunk["ly"] = chunk["lodgement_date"].str.slice(0, 4)
            g = (
                chunk.groupby(["local_authority", "ly", "band", "fuel"], dropna=False)
                .size().rename("n").reset_index()
            )
            parts.append(g)
        print(f"  certificates-{y}.csv: {n:,} rows streamed", flush=True)

    agg = (
        pd.concat(parts, ignore_index=True)
        .groupby(["local_authority", "ly", "band", "fuel"], dropna=False)["n"]
        .sum().reset_index()
    )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    agg.to_csv(OUT, index=False)
    print(f"-> {OUT.name}: {len(agg):,} rows, {agg.n.sum():,} certificates, "
          f"{agg.local_authority.nunique()} LAs", flush=True)


if __name__ == "__main__":
    main()
