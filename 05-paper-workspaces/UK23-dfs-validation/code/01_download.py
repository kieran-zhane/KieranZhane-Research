"""UK-23 (E4) G1 data pull: NESO DFS datasets + demand outturn + day-ahead forecast.

Downloads open CSV resources from the NESO Data Portal CKAN API into data/raw/,
records bytes and sha256 into results/download_manifest.json.
Run with the shared venv. Deterministic; retrieval date 2026-07-20.
"""
import hashlib
import json
import os
import sys
import time
import urllib.request

WS = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RAW = os.path.join(WS, "data", "raw")
RES = os.path.join(WS, "results")
os.makedirs(RAW, exist_ok=True)
os.makedirs(RES, exist_ok=True)

API = "https://api.neso.energy/api/3/action/package_show?id={}"

# dataset slug -> {resource name -> local filename}
WANTED = {
    "demand-flexibility-service-live-events": {
        "DFS Utilisation Report - LIVE": "dfs_2022-23_live_utilisation.csv",
        "Utilisation Report Summary - LIVE": "dfs_2022-23_live_summary.csv",
        "DFS Service Requirement - LIVE": "dfs_2022-23_live_requirement.csv",
        "Service Update Industry Notifications - LIVE": "dfs_2022-23_live_notifications.csv",
    },
    "demand-flexibility-service-test-events": {
        "DFS Utilisation Report - TEST": "dfs_2022-23_test_utilisation.csv",
        "Utilisation Report Summary - TEST": "dfs_2022-23_test_summary.csv",
        "DFS Service Requirement - TEST": "dfs_2022-23_test_requirement.csv",
        "Service Update Industry Notifications - TEST": "dfs_2022-23_test_notifications.csv",
    },
    "demand-flexibility-service": {
        "DFS Utilisation Report": "dfs_2023-24_utilisation.csv",
        "DFS Utilisation Report Summary": "dfs_2023-24_summary.csv",
        "DFS Service Requirements": "dfs_2023-24_requirement.csv",
        "DFS Industry Notification": "dfs_2023-24_notifications.csv",
    },
    "demand-flexibility": {
        "DFS Utilisation Report (Archive 2025/2026)": "dfs_2025-26_archive_utilisation.csv",
        "DFS Utilisation Report Summary (Archive 2025/2026)": "dfs_2025-26_archive_summary.csv",
        "DFS Service Requirement (Archive 2025/2026)": "dfs_2025-26_archive_requirement.csv",
        "DFS Industry Notification (Archive 2025/2026)": "dfs_2025-26_archive_notifications.csv",
        "DFS Utilisation Report": "dfs_current_utilisation.csv",
        "DFS Utilisation Report Summary": "dfs_current_summary.csv",
        "DFS Service Requirement": "dfs_current_requirement.csv",
    },
    "historic-demand-data": {
        "Historic Demand Data 2022": "demanddata_2022.csv",
        "Historic Demand Data 2023": "demanddata_2023.csv",
        "Historic Demand Data 2024": "demanddata_2024.csv",
        "Historic Demand Data 2025": "demanddata_2025.csv",
        "Historic Demand Data 2026": "demanddata_2026.csv",
    },
    "1-day-ahead-demand-forecast": {
        "Historic Day Ahead Demand Forecasts": "da_demand_forecast_historic.csv",
        "Day Ahead National Demand Forecast": "da_demand_forecast_current.csv",
    },
}

UA = {"User-Agent": "uk23-dfs-validation-research/0.1 (open-data pull)"}


def fetch_json(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def download(url, dest):
    req = urllib.request.Request(url, headers=UA)
    h = hashlib.sha256()
    n = 0
    with urllib.request.urlopen(req, timeout=600) as r, open(dest, "wb") as f:
        while True:
            chunk = r.read(1 << 20)
            if not chunk:
                break
            f.write(chunk)
            h.update(chunk)
            n += len(chunk)
    return n, h.hexdigest()


def main():
    manifest = []
    total = 0
    for slug, wanted in WANTED.items():
        pkg = fetch_json(API.format(slug))["result"]
        by_name = {r["name"]: r for r in pkg["resources"]}
        for rname, fname in wanted.items():
            if rname not in by_name:
                print(f"MISSING resource {rname!r} in {slug}", flush=True)
                manifest.append({"dataset": slug, "resource": rname, "file": fname,
                                 "status": "missing-on-portal"})
                continue
            url = by_name[rname]["url"]
            dest = os.path.join(RAW, fname)
            t0 = time.time()
            nbytes, sha = download(url, dest)
            total += nbytes
            print(f"{fname}: {nbytes:,} bytes in {time.time()-t0:.1f}s", flush=True)
            manifest.append({
                "dataset": slug, "resource": rname, "file": fname, "url": url,
                "bytes": nbytes, "sha256": sha, "retrieved": "2026-07-20",
                "licence": pkg.get("license_title") or pkg.get("license_id") or "NESO Open Licence",
                "status": "ok",
            })
    with open(os.path.join(RES, "download_manifest.json"), "w") as f:
        json.dump(manifest, f, indent=2)
    print(f"TOTAL {total:,} bytes across {sum(1 for m in manifest if m['status']=='ok')} files")


if __name__ == "__main__":
    sys.exit(main())
