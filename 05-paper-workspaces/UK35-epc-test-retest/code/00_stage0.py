#!/usr/bin/env python3
"""
00_stage0.py - UK35 (The Unstable Label) Stage-0 gate.

Named identification checks, on real data:
  (1) same-dwelling repeat certificates identifiable with a stable key, and
      at what match rate (E&W UPRN; SCO OSG_REFERENCE_NUMBER; FR replacement
      linkage numero_dpe_remplace plus BAN address id; NL blocked user-side);
  (2) repeat-pair counts per register and per pair-interval band, with the
      pairs-within-2-years count reported separately;
  (3) disagreement rate on the headline band for short-interval pairs in
      each register;
  (4) FR July-2021 re-versioning locatable as an instrument break; NL NTA
      8800 switch (blocked user-side, documented).

Deterministic: SEED=0. The FR sample departement is chosen by a
pre-registered rule (the departement whose post-2021 DPE count is closest
to 150,000), not hand-picked.
"""

from __future__ import annotations

import gzip
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.csv as pacsv

SEED = 0
np.random.seed(SEED)

WS = Path(__file__).resolve().parent.parent
RAW = WS / "data" / "raw"
PROC = WS / "data" / "processed"
RES = WS / "results"
for d in (RAW, PROC, RES):
    d.mkdir(parents=True, exist_ok=True)

EW_DIR = Path(
    "/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
    "Summer 2026 Research/02-datasets/data/raw/epc"
)
SCO_DIR = Path(
    "/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
    "Summer 2026 Research/05-paper-workspaces/UK15-heat-pump-incidence/"
    "data/raw/scotland_epc"
)

BAND = {c: i for i, c in enumerate("ABCDEFG")}
EPOCH = pd.Timestamp("1970-01-01")


def to_days(dt: pd.Series) -> pd.Series:
    """Days since epoch, robust to pandas 3 non-nanosecond resolutions."""
    return (dt - EPOCH).dt.days
OUT: dict = {"meta": {"seed": SEED, "date": "2026-07-23"}}

def read_csv_cols(f: Path, cols: list[str],
                  block_size: int = 1 << 25) -> pd.DataFrame:
    """pyarrow CSV read of selected columns, with a serial fallback for
    files containing quoted embedded newlines."""
    kw = dict(
        read_options=pacsv.ReadOptions(block_size=block_size),
        convert_options=pacsv.ConvertOptions(
            include_columns=cols,
            column_types={c: pa.string() for c in cols}),
    )
    try:
        tab = pacsv.read_csv(f, parse_options=pacsv.ParseOptions(
            invalid_row_handler=lambda row: "skip"), **kw)
    except pa.ArrowInvalid:
        tab = pacsv.read_csv(f, parse_options=pacsv.ParseOptions(
            invalid_row_handler=lambda row: "skip",
            newlines_in_values=True), **kw)
    return tab.to_pandas()


INTERVAL_BANDS = [
    ("0-1y", 1, 365),
    ("1-2y", 366, 730),
    ("2-5y", 731, 1826),
    ("5-10y", 1827, 3652),
    ("10y+", 3653, 10**9),
]


def pair_stats(df: pd.DataFrame, key: str, day: str, band: str,
               method: str | None) -> dict:
    """Consecutive same-key pairs, interval bands, short-pair disagreement."""
    df = df.sort_values([key, day], kind="mergesort")
    same = df[key].to_numpy()[1:] == df[key].to_numpy()[:-1]
    gap = df[day].to_numpy()[1:] - df[day].to_numpy()[:-1]
    b0 = df[band].to_numpy()[:-1]
    b1 = df[band].to_numpy()[1:]
    keep = same & (gap >= 0)
    gap, b0, b1 = gap[keep], b0[keep], b1[keep]
    if method is not None:
        m0 = df[method].to_numpy()[:-1][keep]
        m1 = df[method].to_numpy()[1:][keep]
        same_method = m0 == m1
    else:
        same_method = np.ones(len(gap), bool)

    out = {"n_pairs": int(len(gap))}
    bands = {}
    for name, lo, hi in INTERVAL_BANDS:
        bands[name] = int(((gap >= lo) & (gap <= hi)).sum())
    bands["0d_same_day"] = int((gap == 0).sum())
    out["pairs_by_interval"] = bands
    out["n_pairs_within_2y"] = int((gap <= 730).sum())
    out["n_pairs_over_2y"] = int((gap > 730).sum())

    for label, mask in [
        ("le2y", (gap <= 730) & (gap > 0)),
        ("le1y", (gap <= 365) & (gap > 0)),
        ("le2y_same_method", (gap <= 730) & (gap > 0) & same_method),
    ]:
        n = int(mask.sum())
        if n == 0:
            out[f"{label}"] = {"n": 0}
            continue
        dis = b0[mask] != b1[mask]
        up = b1[mask] < b0[mask]   # towards A
        down = b1[mask] > b0[mask]
        out[label] = {
            "n": n,
            "n_disagree": int(dis.sum()),
            "disagree_rate": round(float(dis.mean()), 4),
            "share_up": round(float(up.mean()), 4),
            "share_down": round(float(down.mean()), 4),
            "n_2plus_classes": int((np.abs(b1[mask] - b0[mask]) >= 2).sum()),
        }
    return out


# --------------------------------------------------------------- E&W
def england_wales() -> None:
    t0 = time.time()
    cols = ["uprn", "lodgement_date", "current_energy_rating", "report_type"]
    parts = []
    n_rows = 0
    n_uprn = 0
    for y in range(2012, 2027):
        f = EW_DIR / f"certificates-{y}.csv"
        if not f.exists():
            continue
        d = read_csv_cols(f, cols)
        n_rows += len(d)
        u = pd.to_numeric(d["uprn"], errors="coerce")
        n_uprn += int(u.notna().sum())
        day = pd.to_datetime(d["lodgement_date"], errors="coerce",
                             format="%Y-%m-%d")
        b = d["current_energy_rating"].map(BAND)
        rt = pd.to_numeric(d["report_type"], errors="coerce")
        keep = u.notna() & day.notna() & b.notna()
        parts.append(pd.DataFrame({
            "uprn": u[keep].astype("int64"),
            "day": to_days(day[keep]).astype("int32"),
            "band": b[keep].astype("int8"),
            "method": rt[keep].fillna(-1).astype("int16"),
        }))
        print(f"  E&W {y}: {len(d):,} rows ({time.time()-t0:.0f}s)",
              flush=True)
    df = pd.concat(parts, ignore_index=True)
    del parts
    # de-duplicate exact duplicate lodgements (same uprn, day, band, method)
    n_before = len(df)
    df = df.drop_duplicates()
    res = {
        "n_certificates": n_rows,
        "n_with_valid_uprn": n_uprn,
        "uprn_match_rate": round(n_uprn / n_rows, 4),
        "n_usable_rows": n_before,
        "n_after_dedup": len(df),
        "n_distinct_dwellings": int(df["uprn"].nunique()),
    }
    res.update(pair_stats(df, "uprn", "day", "band", "method"))
    res["method_note"] = ("method = report_type code; RdSAP revision dating "
                          "by lodgement date is a G1 task")
    OUT["england_wales"] = res
    print(json.dumps(res, indent=2), flush=True)
    print(f"E&W done in {time.time()-t0:.0f}s", flush=True)


# --------------------------------------------------------------- Scotland
def scotland() -> None:
    t0 = time.time()
    cols = ["BUILDING_REFERENCE_NUMBER", "OSG_REFERENCE_NUMBER",
            "LODGEMENT_DATE", "CURRENT_ENERGY_RATING", "TYPE_OF_ASSESSMENT"]
    parts = []
    n_rows = 0
    n_osg = 0
    n_brn = 0
    files = sorted(SCO_DIR.glob("*.csv"))
    for f in files:
        d = read_csv_cols(f, cols, block_size=1 << 24)
        # row 1 of each file is a descriptive sub-header; drop non-data rows
        u = pd.to_numeric(d["OSG_REFERENCE_NUMBER"], errors="coerce")
        brn = pd.to_numeric(d["BUILDING_REFERENCE_NUMBER"], errors="coerce")
        day = pd.to_datetime(d["LODGEMENT_DATE"], errors="coerce",
                             format="%Y-%m-%d")
        b = d["CURRENT_ENERGY_RATING"].map(BAND)
        data_row = day.notna()
        n_rows += int(data_row.sum())
        n_osg += int((u.notna() & data_row).sum())
        n_brn += int((brn.notna() & data_row).sum())
        keep = brn.notna() & day.notna() & b.notna()
        parts.append(pd.DataFrame({
            "uprn": brn[keep].astype("int64"),
            "osg": u[keep].fillna(-1).astype("int64"),
            "day": to_days(day[keep]).astype("int32"),
            "band": b[keep].astype("int8"),
            "method": d["TYPE_OF_ASSESSMENT"][keep].fillna(""),
        }))
    df = pd.concat(parts, ignore_index=True)
    df["method"] = pd.factorize(df["method"])[0].astype("int16")
    n_before = len(df)
    df = df.drop_duplicates()
    res = {
        "n_files": len(files),
        "n_certificates": n_rows,
        "n_with_valid_osg_uprn": n_osg,
        "osg_key_match_rate": round(n_osg / n_rows, 4),
        "n_with_valid_building_ref": n_brn,
        "building_ref_match_rate": round(n_brn / n_rows, 4),
        "pairing_key_used": "BUILDING_REFERENCE_NUMBER (Property_UPRN)",
        "n_usable_rows": n_before,
        "n_after_dedup": len(df),
        "n_distinct_dwellings": int(df["uprn"].nunique()),
        "n_distinct_osg": int(df.loc[df["osg"] >= 0, "osg"].nunique()),
        "n_dwellings_2plus_certs": int(
            (df["uprn"].value_counts() >= 2).sum()),
    }
    res.update(pair_stats(df.drop(columns="osg"), "uprn", "day", "band",
                          "method"))
    res["publication_note"] = (
        "Scottish quarterly extracts appear deduplicated to one row per "
        "dwelling at publication (near-zero repeated Property_UPRN or "
        "OSG_UPRN across 40 quarterly files spanning 2016 Q2 to 2026 Q1); "
        "repeat pairs are structurally absent from the published open "
        "extract. G1 must confirm against the EPD publication note and the "
        "Scottish EPC register team.")
    OUT["scotland"] = res
    print(json.dumps(res, indent=2), flush=True)
    print(f"Scotland done in {time.time()-t0:.0f}s", flush=True)


# --------------------------------------------------------------- France
ADEME = "https://data.ademe.fr/data-fair/api/v1/datasets"
UA = {"User-Agent": "stage0-uk35-research/0.1 (public open data audit)"}


def _get(url: str, timeout: int = 120) -> bytes:
    req = urllib.request.Request(url, headers={**UA,
                                 "Accept-Encoding": "gzip"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read()
        if r.headers.get("Content-Encoding") == "gzip":
            raw = gzip.decompress(raw)
        return raw


def _total(dataset: str, qs: str | None = None) -> int:
    url = f"{ADEME}/{dataset}/lines?size=0"
    if qs:
        url += "&qs=" + urllib.parse.quote(qs)
    return json.loads(_get(url))["total"]


def france() -> None:
    t0 = time.time()
    res: dict = {}
    res["n_dpe03existant_total"] = _total("dpe03existant")
    res["n_dpe_france_old_method_total"] = _total("dpe-france")

    # (4) instrument break: monthly counts around July 2021, both registers
    monthly = {}
    for ym in ["2021-01", "2021-02", "2021-03", "2021-04", "2021-05",
               "2021-06", "2021-07", "2021-08", "2021-09", "2021-10",
               "2021-11", "2021-12"]:
        y, m = ym.split("-")
        nxt = f"{int(y)+1}-01-01" if m == "12" else f"{y}-{int(m)+1:02d}-01"
        q = f"date_etablissement_dpe:[{ym}-01 TO {nxt}}}"
        old = _total("dpe-france", q)
        new = _total("dpe03existant", q)
        monthly[ym] = {"old_method": old, "new_method": new}
    res["monthly_counts_2021"] = monthly

    # replacement linkage prevalence, whole register
    res["n_with_numero_dpe_remplace"] = _total(
        "dpe03existant", "_exists_:numero_dpe_remplace")
    res["n_with_identifiant_ban"] = _total(
        "dpe03existant", "_exists_:identifiant_ban")

    # ---- departement sample: pre-registered rule = count closest to 150k
    agg = json.loads(_get(
        f"{ADEME}/dpe03existant/values_agg?field=code_departement_ban"
        "&agg_size=120&size=0"))
    counts = {a["value"]: a["total"] for a in agg["aggs"]}
    dept = min(counts, key=lambda k: abs(counts[k] - 150_000))
    res["sample_departement"] = dept
    res["sample_departement_n"] = counts[dept]

    schema_keys = {f["key"] for f in json.loads(
        _get(f"{ADEME}/dpe03existant"))["schema"]}
    want = ["numero_dpe", "date_etablissement_dpe", "etiquette_dpe",
            "etiquette_ges", "numero_dpe_remplace", "identifiant_ban",
            "score_ban", "type_batiment", "code_postal_ban", "version_dpe",
            "methode_application_dpe", "surface_habitable_logement",
            "complement_adresse_logement", "periode_construction"]
    sel = [c for c in want if c in schema_keys]
    res["selected_columns"] = sel

    out = RAW / f"fr_dpe_dept{dept}.parquet"
    if out.exists():
        fr = pd.read_parquet(out)
    else:
        pages = []
        url = (f"{ADEME}/dpe03existant/lines?size=10000"
               f"&select={','.join(sel)}"
               f"&qs=" + urllib.parse.quote(f"code_departement_ban:{dept}"))
        n_pages = 0
        while url:
            d = json.loads(_get(url))
            pages.append(pd.DataFrame(d["results"]))
            url = d.get("next")
            n_pages += 1
            if n_pages % 4 == 0:
                print(f"  FR page {n_pages}, rows so far "
                      f"{sum(len(p) for p in pages):,} "
                      f"({time.time()-t0:.0f}s)", flush=True)
        fr = pd.concat(pages, ignore_index=True)
        fr.to_parquet(out, index=False)
    res["sample_rows_downloaded"] = len(fr)
    res["sample_bytes_on_disk"] = out.stat().st_size

    dt = pd.to_datetime(fr["date_etablissement_dpe"], errors="coerce",
                        format="mixed")
    fr = fr[dt.notna()].copy()
    fr["day"] = to_days(dt[dt.notna()]).astype("int32")
    fr["band"] = fr["etiquette_dpe"].map(BAND).astype("float32")

    # ---- route 1: explicit replacement linkage within the departement
    rep = fr.dropna(subset=["numero_dpe_remplace"])
    idx = fr.drop_duplicates("numero_dpe").set_index("numero_dpe")
    old = idx.reindex(rep["numero_dpe_remplace"])
    both = old["band"].notna().to_numpy() & rep["band"].notna().to_numpy()
    gap = rep["day"].to_numpy()[both] - old["day"].to_numpy()[both]
    b_old = old["band"].to_numpy()[both]
    b_new = rep["band"].to_numpy()[both]
    ok = gap >= 0
    gap, b_old, b_new = gap[ok], b_old[ok], b_new[ok]
    res["replacement_pairs"] = {
        "n_rows_with_link_in_sample": int(len(rep)),
        "n_resolved_within_sample": int(ok.sum()),
        "resolve_rate": round(float(ok.sum() / max(len(rep), 1)), 4),
        "n_le2y": int((gap <= 730).sum()),
        "disagree_rate_le2y": round(
            float((b_old != b_new)[gap <= 730].mean()), 4)
        if (gap <= 730).any() else None,
        "median_gap_days": float(np.median(gap)) if len(gap) else None,
    }
    # decisive purge check: are replaced DPE numbers anywhere in the open
    # dataset at all (not just this departement)? deterministic first 5
    probe = sorted(rep["numero_dpe_remplace"].dropna().unique())[:5]
    res["replacement_purge_probe"] = {
        v: _total("dpe03existant", f'numero_dpe:"{v}"') for v in probe}

    # ---- route 2: BAN address key, single-dwelling houses only
    if "type_batiment" in fr.columns:
        mais = fr[(fr["type_batiment"] == "maison")
                  & fr["identifiant_ban"].notna()
                  & fr["band"].notna()].copy()
    else:
        mais = fr[fr["identifiant_ban"].notna() & fr["band"].notna()].copy()
    res["ban_key"] = {
        "n_sample": len(fr),
        "n_with_ban_id": int(fr["identifiant_ban"].notna().sum()),
        "ban_match_rate": round(
            float(fr["identifiant_ban"].notna().mean()), 4),
        "n_maison_with_ban": len(mais),
    }
    mais["key"] = mais["identifiant_ban"].astype("category").cat.codes
    mais["band"] = mais["band"].astype("int8")
    # version guard: keep major version era together (all post-2021 = one
    # method family; version_dpe differences reported, not dropped)
    res["version_dpe_distribution"] = (
        fr["version_dpe"].value_counts(dropna=False).astype(int)
        .rename(lambda x: str(x)).to_dict())
    res["ban_pairs_maison"] = pair_stats(
        mais.rename(columns={"key": "uprn"}), "uprn", "day", "band", None)
    OUT["france"] = res
    print(json.dumps(res, indent=2, default=str), flush=True)
    print(f"France done in {time.time()-t0:.0f}s", flush=True)


# --------------------------------------------------------------- Netherlands
def netherlands() -> None:
    res: dict = {"status": "BLOCKED_USER_SIDE"}
    try:
        sw = json.loads(_get(
            "https://public.ep-online.nl/swagger/v5/swagger.json"))
        eps = {}
        for p, ops in sw["paths"].items():
            for m, spec in ops.items():
                eps[f"{m.upper()} {p}"] = (
                    "api_key" if spec.get("security") else "open")
        res["api_endpoints"] = eps
        try:
            _get("https://public.ep-online.nl/api/v5/Ping", timeout=30)
            res["ping_anonymous"] = "200 OK"
        except urllib.error.HTTPError as e:
            res["ping_anonymous"] = f"HTTP {e.code}"
    except Exception as e:  # noqa: BLE001
        res["probe_error"] = str(e)
    # open derivative checked and rejected for this design
    try:
        req = urllib.request.Request(
            "https://data.rivm.nl/data/alo/energielabels_2025.zip",
            method="HEAD", headers=UA)
        with urllib.request.urlopen(req, timeout=60) as r:
            res["rivm_snapshot_bytes"] = int(
                r.headers.get("Content-Length", 0))
    except Exception as e:  # noqa: BLE001
        res["rivm_probe_error"] = str(e)
    res["note"] = (
        "Every EP-Online v5 data endpoint requires a free personal API key "
        "(Authorization header); only Ping is anonymous. The open RIVM "
        "derivative is a 3.4 GB current-label snapshot: no superseded "
        "labels, so no repeat pairs. NL leg needs the user-side API key; "
        "NTA 8800 break check deferred until unblocked.")
    OUT["netherlands"] = res
    print(json.dumps(res, indent=2), flush=True)


def main() -> None:
    t0 = time.time()
    england_wales()
    scotland()
    france()
    netherlands()
    OUT["meta"]["runtime_seconds"] = round(time.time() - t0, 1)
    (RES / "stage0.json").write_text(json.dumps(OUT, indent=2,
                                                default=str))
    print(f"\nWrote results/stage0.json in {time.time()-t0:.0f}s total",
          flush=True)


if __name__ == "__main__":
    main()
