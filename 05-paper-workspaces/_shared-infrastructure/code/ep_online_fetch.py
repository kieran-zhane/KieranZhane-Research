"""Acquire the EP-Online complete file and every retained daily mutation file.

Writes to UK36-label-credit-gradient/data/raw/ep-online/ (the primary copy) and
hard-links the complete file into the other two consuming paper workspaces, so
each workspace is self-contained without triplicating a 220 MB payload.

Usage: python ep_online_fetch.py
"""
from __future__ import annotations

import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ep_online_client as ep  # noqa: E402

REPO = ep.REPO
WS = os.path.join(REPO, "05-paper-workspaces")
PRIMARY = os.path.join(WS, "UK36-label-credit-gradient", "data", "raw", "ep-online")
LINK_INTO = [
    os.path.join(WS, "UK35-epc-test-retest", "data", "raw", "ep-online"),
    os.path.join(WS, "UK39-field-birthdays", "data", "raw", "ep-online"),
]
MUT_DIR = os.path.join(WS, "UK35-epc-test-retest", "data", "raw", "ep-online-mutaties")


def main() -> int:
    log = {"retrieved_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}

    # --- 1. complete file (totaalbestand), CSV variant -----------------------
    status, info = ep.download_info_total("csv")
    print(f"[total] DownloadInfo HTTP {status} bestandsnaam={info.get('bestandsnaam')}")
    if status != 200:
        raise SystemExit(f"total-file DownloadInfo failed: {status} {info}")
    dest = os.path.join(PRIMARY, info["bestandsnaam"])
    if os.path.exists(dest):
        meta = {"path": dest, "bytes": os.path.getsize(dest), "sha256": ep.sha256_of(dest)}
        print("[total] already on disk, skipping download")
    else:
        meta = ep.fetch_to_file(info["downloadUrl"], dest)
    print(f"[total] {meta['bytes']:,} bytes sha256={meta['sha256']}")
    log["totaalbestand"] = {"bestandsnaam": info["bestandsnaam"], **meta}

    for d in LINK_INTO:
        os.makedirs(d, exist_ok=True)
        tgt = os.path.join(d, info["bestandsnaam"])
        if not os.path.exists(tgt):
            os.link(dest, tgt)
            print(f"[total] hard-linked into {d}")

    # --- 2. every retained daily mutation file -------------------------------
    os.makedirs(MUT_DIR, exist_ok=True)
    today = dt.date(2026, 7, 30)
    muts, misses = [], []
    for back in range(0, 75):
        day = today - dt.timedelta(days=back)
        iso = day.isoformat()
        status, info = ep.download_info_mutation(iso)
        if status != 200:
            misses.append({"date": iso, "status": status})
            print(f"[mut] {iso} HTTP {status}")
            continue
        dest = os.path.join(MUT_DIR, info["bestandsnaam"])
        if os.path.exists(dest):
            meta = {"path": dest, "bytes": os.path.getsize(dest), "sha256": ep.sha256_of(dest)}
        else:
            meta = ep.fetch_to_file(info["downloadUrl"], dest)
        print(f"[mut] {iso} HTTP 200 {info['bestandsnaam']} {meta['bytes']:,} bytes")
        muts.append({"date": iso, "bestandsnaam": info["bestandsnaam"], **meta})

    log["mutatiebestanden"] = muts
    log["mutatiebestanden_absent"] = misses
    out = os.path.join(PRIMARY, "_fetch_log.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(log, fh, indent=1)
    print(f"\n[done] {len(muts)} mutation files, {len(misses)} absent dates; log -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
