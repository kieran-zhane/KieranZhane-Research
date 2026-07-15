#!/usr/bin/env python3
"""Parse a Companies House Accounts Data Product monthly zip (iXBRL) to parquet.

Input : data/raw/Accounts_Monthly_Data-<Month><Year>.zip
        (~258k inline-XBRL .html filings + a few nested .zip XBRL packages,
        which are counted but not parsed - documented limitation)
Output: data/processed/accounts_<tag>.parquet, one row per filing.

Extracted fields and the taxonomy concepts they accept (FRC 201x 'core'/'bus'
prefixes and legacy UK-GAAP fallbacks). Every field's REAL extraction coverage
is printed at the end - small/micro companies file abridged balance sheets, so
missing tags are an expected and reportable finding, not an error:

  company_number      bus:UKCompaniesHouseRegisteredNumber (fallback filename)
  balance_sheet_date  bus:BalanceSheetDate (fallback filename)
  total_assets        TotalAssets
  fixed_assets        FixedAssets
  current_assets      CurrentAssets
  net_current_assets  NetCurrentAssetsLiabilities
  total_assets_less_cl TotalAssetsLessCurrentLiabilities
  net_assets          NetAssetsLiabilities | NetAssetsLiabilitiesIncludingPensionAssetLiability
  equity              Equity | ShareholderFunds | ShareholdersFunds
  cash                CashBankOnHand | CashBankInHand
  creditors_within_1y Creditors with a *WithinOneYear* dimension member,
                      or legacy CreditorsDueWithinOneYear
  employees           AverageNumberEmployeesDuringPeriod | EmployeesTotal

Fact selection: undimensioned facts only (except creditors rule); where a
concept is tagged for both current and prior period, the fact whose context
instant/period-end is latest wins.

Run:  .venv/bin/python code/ixbrl_parse.py [zip-path] [--sample N] [--workers 8]
"""
from __future__ import annotations

import argparse
import datetime as dt
import io
import os
import random
import re
import sys
import zipfile
from multiprocessing import Pool
from pathlib import Path

import pandas as pd
from ixbrlparse import IXBRL
from tqdm import tqdm

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

FIELDS: dict[str, tuple[str, ...]] = {
    "total_assets": ("TotalAssets",),
    "fixed_assets": ("FixedAssets",),
    "current_assets": ("CurrentAssets",),
    "net_current_assets": ("NetCurrentAssetsLiabilities",),
    "total_assets_less_cl": ("TotalAssetsLessCurrentLiabilities",),
    "net_assets": (
        "NetAssetsLiabilities",
        "NetAssetsLiabilitiesIncludingPensionAssetLiability",
    ),
    "equity": ("Equity", "ShareholderFunds", "ShareholdersFunds"),
    "cash": ("CashBankOnHand", "CashBankInHand"),
    "employees": ("AverageNumberEmployeesDuringPeriod", "EmployeesTotal"),
}
ALL_NAMES = {n for names in FIELDS.values() for n in names} | {
    "Creditors",
    "CreditorsDueWithinOneYear",
}

FNAME_RE = re.compile(r"Prod\d+_\d+_([A-Z0-9]+)_(\d{8})\.html$")

ZIP_PATH: zipfile.ZipFile | None = None  # per-worker handle
ZIP_FILE: str = ""


def _init(zip_file: str) -> None:
    global ZIP_PATH, ZIP_FILE
    ZIP_FILE = zip_file
    ZIP_PATH = zipfile.ZipFile(zip_file)


def _ctx_date(fact) -> dt.date:
    c = fact.context
    for attr in ("instant", "enddate"):
        v = getattr(c, attr, None)
        if isinstance(v, dt.date):
            return v
    return dt.date.min


def _pick(facts: list) -> float | None:
    """Latest-dated fact value among candidates, or None."""
    if not facts:
        return None
    best = max(facts, key=_ctx_date)
    return best.value if isinstance(best.value, (int, float)) else None


def parse_one(member: str) -> dict:
    row: dict = {"file_name": member, "parse_error": None}
    m = FNAME_RE.search(member)
    row["company_number_file"] = m.group(1).zfill(8) if m else None
    row["balance_sheet_date_file"] = (
        dt.datetime.strptime(m.group(2), "%Y%m%d").date().isoformat() if m else None
    )
    try:
        assert ZIP_PATH is not None
        with ZIP_PATH.open(member) as f:
            x = IXBRL(io.TextIOWrapper(f, encoding="utf-8", errors="replace"))
    except Exception as exc:  # noqa: BLE001 - coverage accounting, not control flow
        row["parse_error"] = f"{type(exc).__name__}: {exc}"[:200]
        return row

    nums = [f for f in x.numeric if f.name in ALL_NAMES]
    for field, names in FIELDS.items():
        row[field] = _pick(
            [f for f in nums if f.name in names and not f.context.segments]
        )
    creditors = [
        f
        for f in nums
        if (
            f.name == "Creditors"
            and any("WithinOneYear" in str(s.get("value", "")) for s in f.context.segments)
        )
        or (f.name == "CreditorsDueWithinOneYear" and not f.context.segments)
    ]
    row["creditors_within_1y"] = _pick(creditors)

    for f in x.nonnumeric:
        if f.name == "UKCompaniesHouseRegisteredNumber" and f.value:
            row["company_number_tag"] = str(f.value).strip().zfill(8)
        elif f.name == "BalanceSheetDate" and f.value:
            v = f.value
            row["balance_sheet_date_tag"] = (
                v.isoformat() if isinstance(v, dt.date) else str(v)
            )
    return row


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("zip_path", nargs="?", default=None)
    ap.add_argument("--sample", type=int, default=0, help="random sample of N filings (0 = all)")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    zips = sorted(RAW.glob("Accounts_Monthly_Data-*.zip"))
    src = Path(args.zip_path) if args.zip_path else (zips[-1] if zips else None)
    if src is None or not src.exists():
        sys.exit("No Accounts_Monthly_Data-*.zip found in data/raw/")

    tag = src.stem.split("-")[-1].lower()
    out = ROOT / "data" / "processed" / f"accounts_{tag}.parquet"

    with zipfile.ZipFile(src) as z:
        members = [n for n in z.namelist() if n.endswith(".html")]
        skipped = [n for n in z.namelist() if not n.endswith(".html")]
    print(f"{src.name}: {len(members):,} iXBRL html filings, {len(skipped)} non-html members skipped (nested XBRL zips)")

    if args.sample:
        random.seed(args.seed)
        members = random.sample(members, min(args.sample, len(members)))
        print(f"Random sample of {len(members):,} filings (seed={args.seed})")

    rows = []
    with Pool(args.workers, initializer=_init, initargs=(str(src),)) as pool:
        for row in tqdm(pool.imap_unordered(parse_one, members, chunksize=50), total=len(members), unit="filing"):
            rows.append(row)

    df = pd.DataFrame(rows)
    # canonical columns: tag first, filename fallback
    df["company_number"] = df.get("company_number_tag").fillna(df["company_number_file"]) if "company_number_tag" in df else df["company_number_file"]
    df["balance_sheet_date"] = df.get("balance_sheet_date_tag").fillna(df["balance_sheet_date_file"]) if "balance_sheet_date_tag" in df else df["balance_sheet_date_file"]
    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(out, index=False)
    print(f"\nWrote {len(df):,} rows to {out}")

    n = len(df)
    ok = df["parse_error"].isna().sum()
    print(f"Parse success: {ok:,}/{n:,} = {ok/n:.2%}")
    print("\nExtraction coverage (share of ALL filings with a value):")
    for col in [
        "company_number_tag", "balance_sheet_date_tag", "total_assets",
        "fixed_assets", "current_assets", "net_current_assets",
        "total_assets_less_cl", "net_assets", "equity", "cash",
        "creditors_within_1y", "employees",
    ]:
        cov = df[col].notna().sum() if col in df else 0
        print(f"  {col:22s} {cov:>8,} / {n:,} = {cov/n:7.2%}")
    either = (df["net_assets"].notna() | df["equity"].notna()).sum()
    print(f"  {'net_assets OR equity':22s} {either:>8,} / {n:,} = {either/n:7.2%}")


if __name__ == "__main__":
    main()
