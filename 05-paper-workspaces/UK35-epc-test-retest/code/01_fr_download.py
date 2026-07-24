#!/usr/bin/env python3
"""
01_fr_download.py - UK35 G1: full-register download of the French DPE open
data (dpe03existant, post-July-2021 method), selected columns only, one
parquet per departement.

Source: ADEME data.ademe.fr, Licence Ouverte / Etalab 2.0, no registration.
Deterministic: departement list taken from the server-side aggregation,
sorted lexicographically; pagination follows the API's next cursor; SEED=0
(no sampling anywhere, the download is exhaustive per departement).

Idempotent: an existing per-departement parquet is not re-downloaded, so
the script can resume after interruption.

Column selection (17 fields), translation mapping recorded in
data/raw/MANIFEST.md:
  numero_dpe, date_etablissement_dpe, date_visite_diagnostiqueur,
  etiquette_dpe, identifiant_ban, score_ban, type_batiment,
  code_departement_ban, version_dpe, surface_habitable_logement,
  complement_adresse_logement, numero_etage_appartement,
  complement_adresse_batiment, periode_construction, annee_construction,
  type_energie_principale_chauffage, type_generateur_chauffage_principal
"""

from __future__ import annotations

import gzip
import hashlib
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
np.random.seed(SEED)

WS = Path(__file__).resolve().parent.parent
RAW = WS / "data" / "raw" / "fr_dpe"
RES = WS / "results"
RAW.mkdir(parents=True, exist_ok=True)
RES.mkdir(parents=True, exist_ok=True)

ADEME = "https://data.ademe.fr/data-fair/api/v1/datasets"
DATASET = "dpe03existant"
UA = {"User-Agent": "uk35-g1-research/0.1 (public open data audit)",
      "Accept-Encoding": "gzip"}

COLS = [
    "numero_dpe", "date_etablissement_dpe", "date_visite_diagnostiqueur",
    "etiquette_dpe", "identifiant_ban", "score_ban", "type_batiment",
    "code_departement_ban", "version_dpe", "surface_habitable_logement",
    "complement_adresse_logement", "numero_etage_appartement",
    "complement_adresse_batiment", "periode_construction",
    "annee_construction", "type_energie_principale_chauffage",
    "type_generateur_chauffage_principal",
]


def _get(url: str, timeout: int = 90, tries: int = 6) -> bytes:
    last: Exception | None = None
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                raw = r.read()
                if r.headers.get("Content-Encoding") == "gzip":
                    raw = gzip.decompress(raw)
                return raw
        except (urllib.error.URLError, urllib.error.HTTPError,
                TimeoutError, ConnectionError, OSError) as e:
            last = e
            time.sleep(min(60, 2 ** k))
    raise RuntimeError(f"download failed after {tries} tries: {url}") from last


def _total(qs: str | None = None) -> int:
    url = f"{ADEME}/{DATASET}/lines?size=0"
    if qs:
        url += "&qs=" + urllib.parse.quote(qs)
    return json.loads(_get(url))["total"]


def download_dept(dept: str, t0: float) -> dict:
    out = RAW / f"dept_{dept}.parquet"
    if out.exists():
        df = pd.read_parquet(out, columns=["numero_dpe"])
        return {"rows": len(df), "bytes": out.stat().st_size,
                "cached": True}
    pages = []
    url = (f"{ADEME}/{DATASET}/lines?size=10000"
           f"&select={','.join(COLS)}"
           "&qs=" + urllib.parse.quote(f'code_departement_ban:"{dept}"'))
    n_pages = 0
    n_rows = 0
    while url:
        d = json.loads(_get(url))
        if d["results"]:
            pages.append(pd.DataFrame(d["results"]))
            n_rows += len(d["results"])
        url = d.get("next")
        n_pages += 1
        print(f"    dept {dept} page {n_pages}: {n_rows:,} rows so far "
              f"({time.time()-t0:.0f}s)", flush=True)
    if pages:
        df = pd.concat(pages, ignore_index=True)
    else:
        df = pd.DataFrame(columns=COLS)
    for c in COLS:
        if c not in df.columns:
            df[c] = pd.NA
    df = df[COLS]
    df.to_parquet(out, index=False)
    print(f"  dept {dept}: {len(df):,} rows, {n_pages} pages "
          f"({time.time()-t0:.0f}s)", flush=True)
    return {"rows": len(df), "bytes": out.stat().st_size, "cached": False}


def main() -> None:
    t0 = time.time()
    meta: dict = {"seed": SEED, "dataset": DATASET,
                  "retrieval_date": time.strftime("%Y-%m-%d"),
                  "columns": COLS}
    meta["register_total_rows"] = _total()
    meta["register_rows_with_ban_id"] = _total("_exists_:identifiant_ban")

    agg = json.loads(_get(
        f"{ADEME}/{DATASET}/values_agg?field=code_departement_ban"
        "&agg_size=150&size=0"))
    counts = {str(a["value"]): int(a["total"]) for a in agg["aggs"]}
    meta["n_departements"] = len(counts)
    meta["rows_covered_by_departement_field"] = int(sum(counts.values()))

    depts = sorted(counts)
    # G2 analysis subset, pre-registered before any pair statistic was
    # computed on it: the 34 departement codes in lexicographic order up
    # to "33" (including Corsica 2A and 2B). The G2 gate needs only this
    # subset; the script stays idempotent and resumable to the full
    # census later. Downloaded SEQUENTIALLY, smallest departement first:
    # the ADEME lines endpoint throttles a concurrent burst (a 3-worker
    # run stalls with connections held open), so a single ordered client
    # is both faster in practice and gives steady per-departement
    # progress.
    g2_codes = sorted(d for d in depts if d <= "33")
    g2_order = sorted(g2_codes, key=lambda d: counts[d])
    meta["g2_subset_rule"] = "code_departement_ban <= '33' (lexicographic)"
    meta["g2_subset_codes"] = g2_codes
    meta["download_order"] = "sequential, ascending row count"
    per: dict = {}
    for d in g2_order:
        per[d] = download_dept(d, t0)
    depts = g2_codes
    per = {d: per[d] for d in depts}
    meta["per_departement"] = per
    meta["rows_downloaded"] = int(sum(v["rows"] for v in per.values()))
    meta["bytes_downloaded"] = int(sum(v["bytes"] for v in per.values()))

    # per-file sha256 for the manifest
    sha = {}
    for dept in depts:
        f = RAW / f"dept_{dept}.parquet"
        h = hashlib.sha256()
        with open(f, "rb") as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b""):
                h.update(chunk)
        sha[dept] = h.hexdigest()
    meta["sha256_per_departement"] = sha
    agg_h = hashlib.sha256(
        "".join(sha[d] for d in depts).encode()).hexdigest()
    meta["sha256_of_concatenated_file_hashes"] = agg_h
    meta["runtime_seconds"] = round(time.time() - t0, 1)

    (RES / "fr_download.json").write_text(json.dumps(meta, indent=2))
    print(f"\nDownloaded {meta['rows_downloaded']:,} rows, "
          f"{meta['bytes_downloaded']/1e6:.0f} MB across "
          f"{len(depts)} departements in {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
