#!/usr/bin/env python3
"""UK-1 stage 01: parse the non-domestic EPC register (2012-2026) to parquet.

Input  : 02-datasets/data/raw/epc-non-domestic-csv/certificates-{2012..2026}.csv
         (read in place, streamed in chunks; never copied)
Outputs: data/processed/epc_certificates.parquet   (certificate level, deduped)
         data/processed/epc_premises.parquet       (premises level, latest cert)
         data/processed/01_epc_stats.json          (every count this stage reports)

Unit of observation (documented rule, applied here and nowhere else):

  A certificate is one lodged EPC assessment. A *premises* can hold several
  certificates over time (re-let, re-sale, post-retrofit re-assessment), so the
  analytical unit is **premises x certificate-date**, keyed by

      premises_key = 'U:' + uprn                       when a UPRN is present
                   = 'A:' + norm_postcode + '|' + norm_address(address1..3)
                                                        otherwise

  Deduplication is applied in three ordered steps, each counted:
    D1  exact duplicate certificate_number (same certificate present twice in
        the annual files) -> keep the row with the latest lodgement_datetime.
    D2  premises x inspection_date duplicates -> keep the latest
        lodgement_datetime. This collapses re-issues and clerical re-lodgements
        of the SAME assessment, which are not new information about the premises.
    D3  nothing further is collapsed. Two certificates for the same premises on
        DIFFERENT inspection dates are two observations, by design: that is the
        within-premises time variation the paper uses.

  epc_premises.parquet then takes, per premises_key, the certificate with the
  latest inspection_date (ties broken on lodgement_datetime) as the
  cross-sectional 'current rating' snapshot.

Run:  .venv/bin/python code/01_parse_epc.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (  # noqa: E402
    BANDS,
    EPC_RAW,
    PROC,
    norm_address,
    norm_postcode,
    postcode_sector,
    floor_level,
    primary_number,
    unit_number,
)

CHUNK = 100_000

USE_COLS = [
    "certificate_number", "address1", "address2", "address3", "posttown",
    "postcode", "local_authority", "local_authority_label", "constituency_label",
    "asset_rating", "asset_rating_band", "property_type", "inspection_date",
    "lodgement_date", "lodgement_datetime", "transaction_type", "building_level",
    "main_heating_fuel", "floor_area", "building_emissions",
    "primary_energy_value", "uprn", "uprn_source",
]

SCHEMA = pa.schema([
    pa.field("certificate_number", pa.string()),
    pa.field("premises_key", pa.string()),
    pa.field("key_source", pa.string()),
    pa.field("uprn", pa.string()),
    pa.field("postcode", pa.string()),
    pa.field("postcode_sector", pa.string()),
    pa.field("posttown", pa.string()),
    pa.field("addr_norm", pa.string()),
    pa.field("addr_line1_norm", pa.string()),
    pa.field("primary_number", pa.string()),
    pa.field("unit_number", pa.string()),
    pa.field("floor_level", pa.string()),
    pa.field("local_authority", pa.string()),
    pa.field("local_authority_label", pa.string()),
    pa.field("constituency_label", pa.string()),
    pa.field("asset_rating", pa.float64()),
    pa.field("asset_rating_band", pa.string()),
    pa.field("property_type", pa.string()),
    pa.field("inspection_date", pa.timestamp("us")),
    pa.field("lodgement_date", pa.timestamp("us")),
    pa.field("lodgement_datetime", pa.timestamp("us")),
    pa.field("implausible_inspection_date", pa.bool_()),
    pa.field("transaction_type", pa.string()),
    pa.field("building_level", pa.string()),
    pa.field("main_heating_fuel", pa.string()),
    pa.field("floor_area", pa.float64()),
    pa.field("building_emissions", pa.float64()),
    pa.field("primary_energy_value", pa.float64()),
    pa.field("uprn_source", pa.string()),
    pa.field("source_file", pa.string()),
])


def clean_chunk(df: pd.DataFrame, source_file: str) -> pd.DataFrame:
    out = pd.DataFrame(index=df.index)
    out["certificate_number"] = df["certificate_number"].astype("string").str.strip()

    uprn = df["uprn"].astype("string").str.strip()
    # UPRNs are integers as strings; anything non-numeric is not a usable UPRN.
    uprn = uprn.where(uprn.str.fullmatch(r"\d+").fillna(False), pd.NA)
    out["uprn"] = uprn

    pc = df["postcode"].map(norm_postcode)
    out["postcode"] = pd.array(pc, dtype="string")
    out["postcode_sector"] = pd.array(df["postcode"].map(postcode_sector), dtype="string")
    out["posttown"] = df["posttown"].astype("string").str.strip().str.upper()

    addr_norm = [
        norm_address(a1, a2, a3)
        for a1, a2, a3 in zip(df["address1"], df["address2"], df["address3"])
    ]
    out["addr_norm"] = pd.array(addr_norm, dtype="string")
    out["addr_line1_norm"] = pd.array([norm_address(a) for a in df["address1"]], dtype="string")
    out["primary_number"] = pd.array([primary_number(a) for a in addr_norm], dtype="string")
    out["unit_number"] = pd.array([unit_number(a) for a in addr_norm], dtype="string")
    out["floor_level"] = pd.array([floor_level(a) for a in addr_norm], dtype="string")

    # premises key: UPRN when present, else postcode+normalised address.
    key = []
    ksrc = []
    for u, p, a in zip(out["uprn"], out["postcode"], out["addr_norm"]):
        if u is not pd.NA and not pd.isna(u):
            key.append("U:" + str(u))
            ksrc.append("uprn")
        elif (p is not pd.NA and not pd.isna(p)) and a:
            key.append("A:" + str(p) + "|" + str(a))
            ksrc.append("address")
        else:
            key.append(None)
            ksrc.append("none")
    out["premises_key"] = pd.array(key, dtype="string")
    out["key_source"] = pd.array(ksrc, dtype="string")

    for c in ["local_authority", "local_authority_label", "constituency_label",
              "property_type", "transaction_type", "building_level",
              "main_heating_fuel", "uprn_source"]:
        out[c] = df[c].astype("string").str.strip()

    band = df["asset_rating_band"].astype("string").str.strip().str.upper()
    out["asset_rating_band"] = band.where(band.isin(BANDS), pd.NA)

    for c in ["asset_rating", "floor_area", "building_emissions", "primary_energy_value"]:
        out[c] = pd.to_numeric(df[c], errors="coerce")

    for c in ["inspection_date", "lodgement_date"]:
        out[c] = pd.to_datetime(df[c], errors="coerce", format="%Y-%m-%d")
    out["lodgement_datetime"] = pd.to_datetime(df["lodgement_datetime"], errors="coerce")

    # Data-quality guard: the register contains typo'd inspection dates (e.g.
    # '0224-02-17' for a certificate lodged 2024-02-26). Such dates are FLAGGED
    # and set to null, not silently repaired to the date we think was intended.
    # The scheme began in 2008; the extract ends in 2026.
    bad = out["inspection_date"].notna() & (
        (out["inspection_date"] < pd.Timestamp("2008-01-01"))
        | (out["inspection_date"] > pd.Timestamp("2026-12-31"))
    )
    out["implausible_inspection_date"] = bad
    out.loc[bad, "inspection_date"] = pd.NaT

    out["source_file"] = source_file
    return out


def main() -> None:
    PROC.mkdir(parents=True, exist_ok=True)
    files = sorted(EPC_RAW.glob("certificates-*.csv"))
    if not files:
        sys.exit(f"No certificates-*.csv under {EPC_RAW}")

    stats: dict = {"files": {}, "raw_rows": 0}
    frames: list[pd.DataFrame] = []

    for f in files:
        n = 0
        for chunk in pd.read_csv(f, dtype=str, chunksize=CHUNK, low_memory=False,
                                 usecols=lambda c: c in USE_COLS):
            frames.append(clean_chunk(chunk, f.name))
            n += len(chunk)
        stats["files"][f.name] = n
        stats["raw_rows"] += n
        print(f"  {f.name}: {n:,} rows", flush=True)

    df = pd.concat(frames, ignore_index=True)
    del frames
    print(f"\nRaw certificate rows, all years: {len(df):,}")

    # ---------------------------------------------------------- coverage (raw)
    N = len(df)
    cov = {
        "uprn": int(df["uprn"].notna().sum()),
        "postcode_usable": int(df["postcode"].notna().sum()),
        "postcode_present_raw": int(N),  # every row has a postcode field; validity below
        "asset_rating_band": int(df["asset_rating_band"].notna().sum()),
        "floor_area": int(df["floor_area"].notna().sum()),
        "floor_area_positive": int((df["floor_area"] > 0).sum()),
        "asset_rating": int(df["asset_rating"].notna().sum()),
        "inspection_date": int(df["inspection_date"].notna().sum()),
        "primary_energy_value": int(df["primary_energy_value"].notna().sum()),
        "building_emissions": int(df["building_emissions"].notna().sum()),
        "premises_key": int(df["premises_key"].notna().sum()),
        "street_number_parsed": int(df["primary_number"].notna().sum()),
        "unit_number_parsed": int(df["unit_number"].notna().sum()),
        "floor_named_in_epc_address": int(df["floor_level"].notna().sum()),
    }
    stats["coverage_raw_counts"] = cov
    stats["coverage_raw_pct"] = {k: round(v / N * 100, 4) for k, v in cov.items()}
    stats["implausible_inspection_dates_flagged"] = int(df["implausible_inspection_date"].sum())
    stats["key_source_raw"] = df["key_source"].value_counts(dropna=False).to_dict()
    stats["uprn_source_raw"] = {
        str(k): int(v) for k, v in df["uprn_source"].value_counts(dropna=False).items()
    }

    # ---------------------------------------------------------- D1
    df = df.sort_values(["certificate_number", "lodgement_datetime"], na_position="first")
    dup_cert = int(df["certificate_number"].duplicated().sum())
    df = df.drop_duplicates("certificate_number", keep="last")
    stats["D1_duplicate_certificate_numbers_dropped"] = dup_cert
    stats["D1_rows_after"] = len(df)
    print(f"D1 duplicate certificate_number dropped: {dup_cert:,} -> {len(df):,}")

    # ---------------------------------------------------------- D2
    keyed = df["premises_key"].notna() & df["inspection_date"].notna()
    sub = df[keyed].sort_values(["premises_key", "inspection_date", "lodgement_datetime"],
                               na_position="first")
    dup_pi = int(sub.duplicated(["premises_key", "inspection_date"]).sum())
    sub = sub.drop_duplicates(["premises_key", "inspection_date"], keep="last")
    df = pd.concat([sub, df[~keyed]], ignore_index=True)
    stats["D2_premises_x_inspectiondate_duplicates_dropped"] = dup_pi
    stats["D2_rows_after"] = len(df)
    stats["rows_without_premises_key_or_date_retained"] = int((~keyed).sum())
    print(f"D2 premises x inspection_date duplicates dropped: {dup_pi:,} -> {len(df):,}")

    # ---------------------------------------------------------- write cert level
    df = df.sort_values(["premises_key", "inspection_date"], na_position="last")
    cert_path = PROC / "epc_certificates.parquet"
    pq.write_table(pa.Table.from_pandas(df[SCHEMA.names], schema=SCHEMA,
                                        preserve_index=False),
                   cert_path, compression="zstd")
    stats["epc_certificates_rows"] = len(df)
    print(f"Wrote {cert_path.name}: {len(df):,} rows")

    # ---------------------------------------------------------- premises level
    p = df[df["premises_key"].notna()].copy()
    p = p.sort_values(["premises_key", "inspection_date", "lodgement_datetime"],
                      na_position="first")
    n_certs_per_prem = p.groupby("premises_key", observed=True).size()
    latest = p.drop_duplicates("premises_key", keep="last").copy()
    latest["n_certificates"] = latest["premises_key"].map(n_certs_per_prem).astype("int32")
    first_insp = p.groupby("premises_key", observed=True)["inspection_date"].min()
    latest["first_inspection_date"] = latest["premises_key"].map(first_insp)

    prem_schema = SCHEMA.append(pa.field("n_certificates", pa.int32())) \
                        .append(pa.field("first_inspection_date", pa.timestamp("us")))
    prem_path = PROC / "epc_premises.parquet"
    pq.write_table(pa.Table.from_pandas(latest[prem_schema.names], schema=prem_schema,
                                        preserve_index=False),
                   prem_path, compression="zstd")

    stats["epc_premises_rows"] = len(latest)
    stats["premises_key_source"] = latest["key_source"].value_counts().to_dict()
    stats["certificates_per_premises"] = {
        "mean": round(float(n_certs_per_prem.mean()), 4),
        "median": float(n_certs_per_prem.median()),
        "max": int(n_certs_per_prem.max()),
        "share_premises_with_1_cert_pct": round(float((n_certs_per_prem == 1).mean() * 100), 4),
        "share_premises_with_2plus_certs_pct": round(float((n_certs_per_prem >= 2).mean() * 100), 4),
    }
    stats["premises_coverage_pct"] = {
        "postcode_usable": round(float(latest["postcode"].notna().mean() * 100), 4),
        "asset_rating_band": round(float(latest["asset_rating_band"].notna().mean() * 100), 4),
        "floor_area_positive": round(float((latest["floor_area"] > 0).mean() * 100), 4),
    }
    stats["band_distribution_premises"] = {
        str(k): int(v) for k, v in latest["asset_rating_band"].value_counts(dropna=False).items()
    }
    stats["band_distribution_certificates"] = {
        str(k): int(v) for k, v in df["asset_rating_band"].value_counts(dropna=False).items()
    }
    stats["inspection_year_certificates"] = {
        str(int(k)): int(v)
        for k, v in df["inspection_date"].dt.year.value_counts().sort_index().items()
    }
    stats["transaction_type_certificates"] = {
        str(k): int(v) for k, v in df["transaction_type"].value_counts(dropna=False).items()
    }
    print(f"Wrote {prem_path.name}: {len(latest):,} premises")

    with open(PROC / "01_epc_stats.json", "w") as fh:
        json.dump(stats, fh, indent=2, default=str)
    print(f"Wrote 01_epc_stats.json")


if __name__ == "__main__":
    main()
