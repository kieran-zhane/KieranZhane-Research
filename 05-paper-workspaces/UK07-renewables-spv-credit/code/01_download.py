"""UK-7: Download real open data for cannibalisation / CfD revenue-risk analysis.

Sources (all open, no API key):
  1. LCCC Data Portal (dp.lowcarboncontracts.uk, CKAN) — OGL v3:
     - Actual CfD Generation and avoided GHG emissions (daily, per CfD unit,
       incl. strike price, CfD payments, market reference price, weighted IMRP)
     - CfD Contract Portfolio Status (contract register: tech, round, capacity,
       status, expected start date)
     - Auction Outcomes (per-project strike prices by allocation round,
       2012 real prices)
     - Forecast CfD Payments
     - IMRP actuals (GB day-ahead hourly price at settlement-period resolution,
       the CfD intermittent market reference price)
  2. Elexon Insights API (data.elexon.co.uk, open endpoints) — MID dataset
     (Market Index Data, half-hourly volume-weighted GB market index price,
     APXMIDP + N2EXMIDP) 2016-01-01 to present, as cross-check series for
     negative-price hours.
  3. DESNZ Renewable Energy Planning Database (REPD) quarterly extract
     (Q1 2026 CSV) for wider-fleet context.

Run:  .venv/bin/python code/01_download.py
Writes payloads to data/raw/ and a manifest to data/raw/MANIFEST.md.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import sys
import time
from pathlib import Path

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

UA = {"User-Agent": "UK7-research-pipeline/1.0 (academic; contact: kieranzhane@gmail.com)"}

LCCC_FILES = {
    # name -> (url, out filename)
    "actual_cfd_generation": (
        "https://dp.lowcarboncontracts.uk/datastore/dump/37d1bef4-55d7-4b8e-8a47-1d24b123a20e?format=csv",
        "lccc_actual_cfd_generation.csv",
    ),
    "cfd_contract_portfolio_status": (
        "https://dp.lowcarboncontracts.uk/datastore/dump/fdaf09d2-8cff-4799-a5b0-1c59444e492b?format=csv",
        "lccc_cfd_contract_portfolio_status.csv",
    ),
    "auction_outcomes": (
        "https://dp.lowcarboncontracts.uk/datastore/dump/55bd2d1e-d25d-4980-8569-ea27f6ec7217?format=csv",
        "lccc_auction_outcomes.csv",
    ),
    "forecast_cfd_payments": (
        "https://dp.lowcarboncontracts.uk/datastore/dump/b8820220-ee2e-451d-acf9-deafc374c989?format=csv",
        "lccc_forecast_cfd_payments.csv",
    ),
    "imrp_actuals": (
        "https://dp.lowcarboncontracts.uk/datastore/dump/d0e58993-d8b2-4ab5-90e0-518b1e7b2f1e?format=csv",
        "lccc_imrp_actuals.csv",
    ),
    "cfd_to_bm_unit_mapping": (
        "https://dp.lowcarboncontracts.uk/datastore/dump/c16f141d-2db9-4160-ade1-d0d19d224dc9?format=csv",
        "lccc_cfd_to_bm_unit_mapping.csv",
    ),
}

# --- Rev 3 (red-team) additions: AR3 deferral-premium inputs ---------------
# Per-BMU metered output (Elexon B1610) for the AR3 offshore plants. BMU
# identity is established from two independent public sources: LCCC's own
# CfD-to-BM-Unit mapping (Sofia only) and the Elexon BMU registry
# (leadPartyName / bmUnitName), downloaded below and cross-checked in
# 02_clean.py. Dogger Bank C has NO registered BMU (verified 2026-07-16) and
# therefore contributes no output.
ELEXON_BMUNITS_URL = "https://data.elexon.co.uk/bmrs/api/v1/reference/bmunits/all"
ELEXON_B1610_STREAM = "https://data.elexon.co.uk/bmrs/api/v1/datasets/B1610/stream"

AR3_BMUS = {
    "Seagreen": ["T_SGRWO-1", "T_SGRWO-2", "T_SGRWO-3", "T_SGRWO-4", "T_SGRWO-5", "T_SGRWO-6"],
    "Dogger Bank A": ["T_DBAWO-1", "T_DBAWO-2", "T_DBAWO-3", "T_DBAWO-4", "T_DBAWO-5"],
    "Dogger Bank B": ["T_DBBWO-1", "T_DBBWO-2", "T_DBBWO-3", "T_DBBWO-4", "T_DBBWO-5"],
    "Sofia": ["T_SOFOW-11", "T_SOFOW-12", "T_SOFOW-21", "T_SOFOW-22"],
}
B1610_START = dt.date(2022, 1, 1)
B1610_CHUNK_DAYS = 90

REPD_URL = (
    "https://assets.publishing.service.gov.uk/media/"
    "69fc56908cc72d2f863ea58d/REPD_publication_Q1_2026.csv"
)

ELEXON_MID_STREAM = "https://data.elexon.co.uk/bmrs/api/v1/datasets/MID/stream"
MID_START = dt.date(2016, 1, 1)
MID_END = dt.date.today()  # exclusive upper bound handled per chunk
MID_CHUNK_DAYS = 31
MID_OUT = RAW / "elexon_mid_2016_2026.csv"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def fetch(url: str, out: Path, retries: int = 4) -> None:
    for attempt in range(1, retries + 1):
        try:
            r = requests.get(url, headers=UA, timeout=300)
            r.raise_for_status()
            out.write_bytes(r.content)
            return
        except Exception as e:  # noqa: BLE001
            print(f"  attempt {attempt} failed: {e}", file=sys.stderr)
            time.sleep(3 * attempt)
    raise RuntimeError(f"download failed after {retries} attempts: {url}")


def download_lccc(manifest: list[dict]) -> None:
    for name, (url, fname) in LCCC_FILES.items():
        out = RAW / fname
        print(f"LCCC: {name} -> {fname}")
        fetch(url, out)
        n_rows = sum(1 for _ in open(out, encoding="utf-8", errors="replace")) - 1
        manifest.append(
            {
                "dataset": name,
                "source": "LCCC Data Portal (CKAN datastore dump)",
                "url": url,
                "file": fname,
                "licence": "UK Open Government Licence v3",
                "rows": n_rows,
                "sha256": sha256(out),
            }
        )


def download_repd(manifest: list[dict]) -> None:
    out = RAW / "repd_q1_2026.csv"
    print("DESNZ REPD Q1 2026")
    fetch(REPD_URL, out)
    n_rows = sum(1 for _ in open(out, encoding="utf-8", errors="replace")) - 1
    manifest.append(
        {
            "dataset": "repd_q1_2026",
            "source": "DESNZ Renewable Energy Planning Database, Q1 2026 extract",
            "url": REPD_URL,
            "file": out.name,
            "licence": "UK Open Government Licence v3",
            "rows": n_rows,
            "sha256": sha256(out),
        }
    )


def download_elexon_mid(manifest: list[dict]) -> None:
    """Elexon Insights MID dataset, chunked stream requests (open endpoint)."""
    frames: list[pd.DataFrame] = []
    d = MID_START
    n_req = 0
    while d <= MID_END:
        d2 = min(d + dt.timedelta(days=MID_CHUNK_DAYS - 1), MID_END)
        url = f"{ELEXON_MID_STREAM}?from={d.isoformat()}&to={d2.isoformat()}"
        for attempt in range(1, 5):
            try:
                r = requests.get(url, headers=UA, timeout=120)
                r.raise_for_status()
                rows = r.json()
                break
            except Exception as e:  # noqa: BLE001
                print(f"  MID {d}..{d2} attempt {attempt} failed: {e}", file=sys.stderr)
                time.sleep(3 * attempt)
        else:
            raise RuntimeError(f"Elexon MID chunk failed: {d}..{d2}")
        n_req += 1
        if rows:
            frames.append(pd.DataFrame(rows))
        if n_req % 10 == 0:
            got = sum(len(f) for f in frames)
            print(f"  MID: {n_req} requests, through {d2}, {got} rows")
        d = d2 + dt.timedelta(days=1)
        time.sleep(0.3)
    mid = pd.concat(frames, ignore_index=True)
    mid = mid.drop_duplicates(subset=["settlementDate", "settlementPeriod", "dataProvider"])
    mid = mid.sort_values(["settlementDate", "settlementPeriod", "dataProvider"])
    mid.to_csv(MID_OUT, index=False)
    manifest.append(
        {
            "dataset": "elexon_mid",
            "source": "Elexon Insights API (BMRS), MID dataset stream endpoint",
            "url": f"{ELEXON_MID_STREAM}?from={MID_START}&to={MID_END} (31-day chunks)",
            "file": MID_OUT.name,
            "licence": "Elexon BSC open data (free re-use with attribution)",
            "rows": len(mid),
            "sha256": sha256(MID_OUT),
        }
    )


def download_bmu_registry(manifest: list[dict]) -> None:
    """Elexon BMU registry — authoritative public BMU identity (lead party, name)."""
    out = RAW / "elexon_bmunits_all.json"
    print("Elexon BMU registry")
    fetch(ELEXON_BMUNITS_URL, out)
    n = len(json.loads(out.read_text()))
    manifest.append(
        {
            "dataset": "elexon_bmu_registry",
            "source": "Elexon Insights API, BM Unit reference registry",
            "url": ELEXON_BMUNITS_URL,
            "file": out.name,
            "licence": "Elexon BSC open data (free re-use with attribution)",
            "rows": n,
            "sha256": sha256(out),
        }
    )


def download_b1610(manifest: list[dict]) -> None:
    """Elexon B1610 half-hourly metered output for the AR3 offshore BMUs."""
    out = RAW / "elexon_b1610_ar3.csv"
    end = dt.date.today()
    frames: list[pd.DataFrame] = []
    for plant, bmus in AR3_BMUS.items():
        for bmu in bmus:
            d = B1610_START
            got = 0
            while d <= end:
                d2 = min(d + dt.timedelta(days=B1610_CHUNK_DAYS - 1), end)
                url = (
                    f"{ELEXON_B1610_STREAM}?from={d.isoformat()}T00:00Z"
                    f"&to={d2.isoformat()}T23:59Z&bmUnit={bmu}"
                )
                for attempt in range(1, 5):
                    try:
                        r = requests.get(url, headers=UA, timeout=180)
                        r.raise_for_status()
                        rows = r.json()
                        break
                    except Exception as e:  # noqa: BLE001
                        print(f"  B1610 {bmu} {d}..{d2} attempt {attempt}: {e}", file=sys.stderr)
                        time.sleep(3 * attempt)
                else:
                    raise RuntimeError(f"B1610 chunk failed: {bmu} {d}..{d2}")
                if rows:
                    df = pd.DataFrame(rows)
                    df["plant"] = plant
                    frames.append(df)
                    got += len(df)
                d = d2 + dt.timedelta(days=1)
                time.sleep(0.2)
            print(f"  {plant:14s} {bmu:12s} {got:7,} rows")
    b = pd.concat(frames, ignore_index=True)
    b = b.drop_duplicates(subset=["bmUnit", "settlementDate", "settlementPeriod"])
    b = b.sort_values(["bmUnit", "settlementDate", "settlementPeriod"])
    b.to_csv(out, index=False)
    manifest.append(
        {
            "dataset": "elexon_b1610_ar3",
            "source": "Elexon Insights API, B1610 half-hourly metered generation (AR3 offshore BMUs)",
            "url": f"{ELEXON_B1610_STREAM}?bmUnit=<20 AR3 BMUs>&from={B1610_START}&to={end}",
            "file": out.name,
            "licence": "Elexon BSC open data (free re-use with attribution)",
            "rows": len(b),
            "sha256": sha256(out),
        }
    )


def write_manifest(manifest: list[dict]) -> None:
    lines = [
        "# Data manifest — UK-7 (Cannibalisation and Credit)",
        "",
        f"Downloaded: {dt.datetime.now().isoformat(timespec='seconds')} by code/01_download.py",
        "",
        "| dataset | source | rows | file | sha256 (first 16) | licence |",
        "|---|---|---|---|---|---|",
    ]
    for m in manifest:
        lines.append(
            f"| {m['dataset']} | {m['source']} | {m['rows']:,} | {m['file']} "
            f"| `{m['sha256'][:16]}` | {m['licence']} |"
        )
    lines += ["", "## Full URLs", ""]
    for m in manifest:
        lines.append(f"- **{m['dataset']}**: {m['url']}")
        lines.append(f"  - sha256: `{m['sha256']}`")
    (RAW / "MANIFEST.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (RAW / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"Manifest written: {RAW / 'MANIFEST.md'}")


def main() -> None:
    manifest: list[dict] = []
    download_lccc(manifest)
    download_repd(manifest)
    download_elexon_mid(manifest)
    download_bmu_registry(manifest)
    download_b1610(manifest)
    write_manifest(manifest)


if __name__ == "__main__":
    main()
