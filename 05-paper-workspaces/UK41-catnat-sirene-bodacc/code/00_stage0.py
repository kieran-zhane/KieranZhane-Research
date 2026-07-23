"""UK-41 Stage-0 gate: CatNat (GASPAR) x SIRENE x BODACC identification checks.

Runs the five named checks on real downloaded data:
  (1) gaspar        CatNat certification-act register downloads and parses
  (2) sirene        both address concepts populate; dissolved establishments retained
  (3) bodacc        insolvency records download; depth by year; SIREN join match rate
  (4) joins         three-way join on a seeded commune sample; siege misplacement share
  (5) refusals      refused certifications visible in the open register or not

Usage: 00_stage0.py [step ...] with steps in
  gaspar bodacc sirene_ul sirene_etab joins finalize   (default: all, in order)

All downloads are polite (identifying User-Agent), cached under data/raw/, and
byte-accounted. SEED=0 for the seeded commune sample. No accounts, no walls.
"""

import csv
import hashlib
import io
import json
import re
import sys
import time
import urllib.request
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

SEED = 0
WS = Path(__file__).resolve().parents[1]
RAW = WS / "data" / "raw"
PROC = WS / "data" / "processed"
RES = WS / "results"
for d in (RAW, PROC, RES):
    d.mkdir(parents=True, exist_ok=True)

UA = "UK41-stage0-research/1.0 (academic research, public open data; kieranzhane@gmail.com)"
RETRIEVAL_DATE = "2026-07-23"

URLS = {
    "gaspar": "https://files.georisques.fr/GASPAR/gaspar.zip",
    "sirene_ul": (
        "https://static.data.gouv.fr/resources/base-sirene-des-entreprises-et-de-leurs-"
        "etablissements-siren-siret/20260701-093003/stock-stockunitelegale-parquet.parquet"
    ),
    "sirene_etab": (
        "https://static.data.gouv.fr/resources/base-sirene-des-entreprises-et-de-leurs-"
        "etablissements-siren-siret/20260701-093629/stock-stocketablissement-parquet.parquet"
    ),
    "bodacc_api": "https://bodacc-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/annonces-commerciales",
    "datagouv_search": "https://www.data.gouv.fr/api/1/datasets/?q=catastrophe+naturelle&page_size=20",
}

STATE_PATH = RES / "stage0_state.json"


def load_state():
    if STATE_PATH.exists():
        return json.loads(STATE_PATH.read_text())
    return {"bytes_downloaded": {}, "checks": {}}


def save_state(state):
    STATE_PATH.write_text(json.dumps(state, indent=2, ensure_ascii=False, default=str))


def http_get(url, timeout=180):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def download_to(url, dest, timeout=600):
    if dest.exists() and dest.stat().st_size > 0:
        print(f"[cache] {dest.name} already on disk ({dest.stat().st_size:,} bytes)")
        return dest.stat().st_size
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    n = 0
    with urllib.request.urlopen(req, timeout=timeout) as r, open(dest, "wb") as f:
        while True:
            chunk = r.read(1 << 20)
            if not chunk:
                break
            f.write(chunk)
            n += len(chunk)
    print(f"[download] {dest.name}: {n:,} bytes")
    return n


def sha256_of(path, cap_mb=4096):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(1 << 20)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


class RangeHTTPFile:
    """Seekable read-only file over HTTP range requests, with byte accounting."""

    def __init__(self, url, block=256 * 1024, sleep=0.01):
        self.url = url
        self.block = block
        self.sleep = sleep
        self.pos = 0
        self.bytes_fetched = 0
        self.n_requests = 0
        self._cache_start = -1
        self._cache = b""
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=60) as r:
            self._size = int(r.headers["Content-Length"])
        self.closed = False

    def size(self):
        return self._size

    def tell(self):
        return self.pos

    def seek(self, offset, whence=0):
        if whence == 0:
            self.pos = offset
        elif whence == 1:
            self.pos += offset
        elif whence == 2:
            self.pos = self._size + offset
        return self.pos

    def _fetch(self, start, end):
        end = min(end, self._size - 1)
        req = urllib.request.Request(
            self.url, headers={"User-Agent": UA, "Range": f"bytes={start}-{end}"}
        )
        for attempt in range(4):
            try:
                with urllib.request.urlopen(req, timeout=300) as r:
                    data = r.read()
                break
            except Exception as e:  # noqa: BLE001
                if attempt == 3:
                    raise
                time.sleep(2.0 * (attempt + 1))
        self.n_requests += 1
        self.bytes_fetched += len(data)
        if self.sleep:
            time.sleep(self.sleep)
        return data

    def read(self, n=-1):
        if n is None or n < 0:
            n = self._size - self.pos
        if n == 0:
            return b""
        start, end = self.pos, self.pos + n - 1
        # serve from cache when fully contained
        if self._cache_start >= 0 and start >= self._cache_start and end < self._cache_start + len(self._cache):
            off = start - self._cache_start
            self.pos += n
            return self._cache[off : off + n]
        if n < self.block:
            self._cache = self._fetch(start, start + self.block - 1)
            self._cache_start = start
            self.pos += n
            return self._cache[:n]
        data = self._fetch(start, end)
        self.pos += len(data)
        return data

    def readable(self):
        return True

    def seekable(self):
        return True

    def writable(self):
        return False

    def close(self):
        self.closed = True

    def flush(self):
        pass


def norm_commune(s):
    s = str(s).strip().upper()
    if len(s) == 4:
        s = "0" + s
    return s


# ---------------------------------------------------------------- check 1 + 5


def step_gaspar(state):
    print("\n===== CHECK 1: GASPAR CatNat register =====")
    dest = RAW / "gaspar.zip"
    n = download_to(URLS["gaspar"], dest)
    state["bytes_downloaded"]["gaspar.zip"] = dest.stat().st_size
    zf = zipfile.ZipFile(dest)
    names = zf.namelist()
    print(f"zip members ({len(names)}):")
    for nm in names:
        print("   ", nm, zf.getinfo(nm).file_size, "bytes")
    cat_names = [nm for nm in names if "catnat" in nm.lower()]
    assert cat_names, "no catnat member found in gaspar.zip"
    cat_name = cat_names[0]
    rawb = zf.read(cat_name)
    for enc in ("utf-8", "cp1252", "latin-1"):
        try:
            txt = rawb.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    df = pd.read_csv(io.StringIO(txt), sep=";", dtype=str)
    print(f"\ncatnat file: {cat_name}, encoding {enc}")
    print(f"rows (certification acts, commune x peril x episode grain): {len(df):,}")
    print("columns:", list(df.columns))
    # date parsing
    datecols = [c for c in df.columns if c.lower().startswith("dat")]
    for c in datecols:
        df[c + "_p"] = pd.to_datetime(df[c], errors="coerce", dayfirst=False, format="mixed")
    commune_col = next(c for c in df.columns if "commune" in c.lower() and c.lower().startswith("cod"))
    risk_col = next(c for c in df.columns if "risque" in c.lower() and c.lower().startswith("lib"))
    deb_col = next((c for c in df.columns if re.match(r"dat(e|_)?_?deb", c.lower())), None)
    arr_col = next((c for c in df.columns if "arrete" in c.lower() and c.lower().startswith("dat")), None)
    df[commune_col] = df[commune_col].map(norm_commune)
    n_comm = df[commune_col].nunique()
    print(f"unique communes with at least one act: {n_comm:,}")
    if deb_col:
        d = df[deb_col + "_p"]
        print(f"event start dates: min {d.min()}  max {d.max()}")
    perils = df[risk_col].value_counts()
    print("peril distribution (top 12):")
    print(perils.head(12).to_string())
    lag_stats = {}
    if deb_col and arr_col:
        lag = (df[arr_col + "_p"] - df[deb_col + "_p"]).dt.days
        lag = lag[(lag >= 0) & (lag < 4000)]
        lag_stats = {
            "n": int(lag.notna().sum()),
            "median_days": float(lag.median()),
            "p25": float(lag.quantile(0.25)),
            "p75": float(lag.quantile(0.75)),
            "p95": float(lag.quantile(0.95)),
        }
        print(f"administrative lag (arrete date minus event start), days: "
              f"median {lag_stats['median_days']:.0f}, IQR {lag_stats['p25']:.0f}-{lag_stats['p75']:.0f}, "
              f"p95 {lag_stats['p95']:.0f}, n {lag_stats['n']:,}")

    # ---- check 5: refusals visible?
    print("\n===== CHECK 5: refused certifications observable? =====")
    refusal_cols = [c for c in df.columns if re.search(r"refus|decision|reconn|avis|suite", c, re.I)]
    print("decision-like columns in catnat file:", refusal_cols or "NONE")
    refusal_values = {}
    for c in refusal_cols:
        refusal_values[c] = df[c].value_counts(dropna=False).head(10).to_dict()
        print(f"  values of {c}:", refusal_values[c])
    # scan every member's header for refusal-like fields
    member_hits = {}
    for nm in names:
        try:
            head = zf.read(nm)[:4000]
            for enc2 in ("utf-8", "cp1252"):
                try:
                    h = head.decode(enc2)
                    break
                except UnicodeDecodeError:
                    continue
            first = h.splitlines()[0] if h else ""
            if re.search(r"refus|non_reconn|nonreconn|decision", first, re.I):
                member_hits[nm] = first[:200]
        except Exception:
            pass
    print("gaspar.zip members whose header mentions refus/non-reconnu/decision:",
          member_hits or "NONE")
    # data.gouv catalogue search for a refusals dataset
    try:
        cat = json.loads(http_get(URLS["datagouv_search"], timeout=60))
        titles = [d["title"] for d in cat.get("data", [])]
        print("data.gouv catalogue, top 'catastrophe naturelle' datasets:")
        for t in titles:
            print("   -", t)
        refusal_ds = [t for t in titles if re.search(r"refus|non reconn", t, re.I)]
        print("catalogue titles mentioning refusals:", refusal_ds or "NONE")
    except Exception as e:  # noqa: BLE001
        refusal_ds = None
        print("data.gouv catalogue search failed:", e)

    # persist a slim catnat panel for the joins step
    keep = [commune_col, risk_col]
    if deb_col:
        keep.append(deb_col + "_p")
    if arr_col:
        keep.append(arr_col + "_p")
    slim = df[keep].copy()
    slim.columns = ["commune", "peril", "date_debut", "date_arrete"][: len(keep)]
    slim.to_parquet(PROC / "catnat_slim.parquet")

    state["checks"]["c1_gaspar"] = {
        "file": cat_name,
        "n_acts": int(len(df)),
        "n_communes": int(n_comm),
        "date_min": str(df[deb_col + "_p"].min().date()) if deb_col else None,
        "date_max": str(df[deb_col + "_p"].max().date()) if deb_col else None,
        "perils_top": perils.head(12).to_dict(),
        "admin_lag_days": lag_stats,
        "columns": list(df.columns),
    }
    state["checks"]["c5_refusals"] = {
        "decision_like_columns_in_catnat": refusal_cols,
        "decision_value_counts": refusal_values,
        "zip_members_with_refusal_fields": member_hits,
        "datagouv_refusal_datasets": refusal_ds,
    }
    save_state(state)


# ------------------------------------------------------------------- check 3


BODACC_WINDOW = ("2024-01-01", "2024-12-31")


def step_bodacc(state):
    print("\n===== CHECK 3: BODACC procedures collectives =====")
    # depth census by year
    url = (URLS["bodacc_api"] + "/records?select=count(*)%20as%20n"
           "&group_by=year(dateparution)&where=familleavis%3D'collective'&limit=60")
    j = json.loads(http_get(url, timeout=120))
    depth = {int(r["year(dateparution)"]): int(r["n"]) for r in j["results"]}
    print("parsed collective-procedure notices by parution year:")
    for y in sorted(depth):
        print(f"   {y}: {depth[y]:,}")
    # judgment-nature census for the window year (what event types are observable)
    url2 = (URLS["bodacc_api"] + "/records?select=count(*)%20as%20n%2C%20typeavis_lib"
            "&group_by=typeavis_lib&where=familleavis%3D'collective'&limit=20")
    j2 = json.loads(http_get(url2, timeout=120))
    typ = {r["typeavis_lib"]: int(r["n"]) for r in j2["results"]}
    print("notice types, all years:", typ)

    dest = RAW / f"bodacc_collective_{BODACC_WINDOW[0]}_{BODACC_WINDOW[1]}.csv"
    if not dest.exists():
        w = (f"familleavis%3D'collective'%20AND%20dateparution%3E%3Ddate'{BODACC_WINDOW[0]}'"
             f"%20AND%20dateparution%3C%3Ddate'{BODACC_WINDOW[1]}'")
        sel = "id%2Cdateparution%2Ctypeavis%2Cregistre%2Cville%2Ccp%2Cnumerodepartement%2Ctribunal%2Cjugement"
        url3 = URLS["bodacc_api"] + f"/exports/csv?where={w}&select={sel}&delimiter=%3B"
        download_to(url3, dest, timeout=1800)
    state["bytes_downloaded"][dest.name] = dest.stat().st_size
    bod = pd.read_csv(dest, sep=";", dtype=str)
    print(f"window export {BODACC_WINDOW[0]}..{BODACC_WINDOW[1]}: {len(bod):,} notices, "
          f"{dest.stat().st_size:,} bytes")
    sirens = (
        bod["registre"].fillna("").str.replace(" ", "", regex=False)
        .str.extract(r"(\d{9})", expand=False)
    )
    ok = sirens.notna()
    print(f"notices with a parsable 9-digit SIREN in registre: {ok.sum():,} "
          f"({ok.mean()*100:.2f} per cent)")
    # judgment nature distribution (top)
    nat = bod["jugement"].fillna("").str.extract(r'"nature":\s*"([^"]+)"', expand=False)
    print("top judgment natures in window:")
    print(nat.value_counts().head(8).to_string())
    slim = pd.DataFrame({
        "siren": sirens,
        "date": bod["dateparution"],
        "cp": bod["cp"],
        "ville": bod["ville"],
        "nature": nat,
        "typeavis": bod["typeavis"],
    })
    slim.to_parquet(PROC / "bodacc_window.parquet")
    state["checks"]["c3_bodacc"] = {
        "depth_by_year": depth,
        "notice_types": typ,
        "window": BODACC_WINDOW,
        "window_notices": int(len(bod)),
        "window_siren_parse_rate": float(ok.mean()),
        "window_unique_sirens": int(sirens.dropna().nunique()),
        "top_natures": nat.value_counts().head(8).to_dict(),
    }
    save_state(state)


# ------------------------------------------------------------------- check 2


UL_COLS = ["siren", "etatAdministratifUniteLegale", "dateCreationUniteLegale"]


def step_sirene_ul(state):
    print("\n===== CHECK 2a: SIRENE StockUniteLegale (legal units) =====")
    out = PROC / "ul_slim.parquet"
    if out.exists():
        print("[cache] ul_slim.parquet exists")
        return
    f = RangeHTTPFile(URLS["sirene_ul"])
    pf = pq.ParquetFile(f)
    md = pf.metadata
    print(f"remote parquet: {f.size():,} bytes, rows {md.num_rows:,}, "
          f"row groups {md.num_row_groups}, columns {md.num_columns}")
    names = [md.schema.column(i).name for i in range(md.num_columns)]
    print("schema columns:", names)
    cols = [c for c in UL_COLS if c in names]
    assert "siren" in cols and "etatAdministratifUniteLegale" in cols
    tables = []
    for rg in range(md.num_row_groups):
        tables.append(pf.read_row_group(rg, columns=cols, use_threads=False))
    t = pa.concat_tables(tables)
    df = t.to_pandas()
    df["siren"] = pd.to_numeric(df["siren"], errors="coerce").astype("Int64")
    df.to_parquet(out)
    print(f"read {len(df):,} legal units via {f.n_requests} range requests, "
          f"{f.bytes_fetched:,} bytes fetched")
    etat = df["etatAdministratifUniteLegale"].value_counts(dropna=False)
    print("etatAdministratifUniteLegale (A active, C ceased):")
    print(etat.to_string())
    state["bytes_downloaded"]["sirene_ul_rangereads"] = int(f.bytes_fetched)
    state["checks"]["c2a_ul"] = {
        "num_rows": int(md.num_rows),
        "etat_counts": {str(k): int(v) for k, v in etat.items()},
        "bytes_fetched": int(f.bytes_fetched),
        "n_requests": int(f.n_requests),
    }
    save_state(state)


ETAB_CENSUS_COLS = [
    "siren", "etablissementSiege", "etatAdministratifEtablissement",
    "codeCommuneEtablissement",
]
ETAB_SAMPLE_COLS = ETAB_CENSUS_COLS + [
    "siret", "numeroVoieEtablissement", "typeVoieEtablissement",
    "libelleVoieEtablissement", "codePostalEtablissement",
    "libelleCommuneEtablissement", "dateCreationEtablissement", "dateDebut",
    "activitePrincipaleEtablissement",
]


def step_sirene_etab(state):
    print("\n===== CHECK 2b: SIRENE StockEtablissement (establishments) =====")
    out = PROC / "etab_census.parquet"
    f = RangeHTTPFile(URLS["sirene_etab"])
    pf = pq.ParquetFile(f)
    md = pf.metadata
    print(f"remote parquet: {f.size():,} bytes, rows {md.num_rows:,}, "
          f"row groups {md.num_row_groups}, columns {md.num_columns}")
    names = [md.schema.column(i).name for i in range(md.num_columns)]
    print("schema columns:", names)
    # per-column compressed size for the census columns (budget check)
    idx = {names[i]: i for i in range(len(names))}
    for c in ETAB_CENSUS_COLS:
        if c not in idx:
            print("MISSING column:", c)
            continue
        tot = sum(
            md.row_group(rg).column(idx[c]).total_compressed_size
            for rg in range(md.num_row_groups)
        )
        print(f"   column {c}: total compressed {tot/1e6:,.1f} MB")

    # field-population sample: 3 row groups spread across the file
    sample_rgs = sorted({0, md.num_row_groups // 2, md.num_row_groups - 1})
    scols = [c for c in ETAB_SAMPLE_COLS if c in idx]
    stabs = [pf.read_row_group(rg, columns=scols, use_threads=False) for rg in sample_rgs]
    samp = pa.concat_tables(stabs).to_pandas()
    print(f"\nfield-population sample: row groups {sample_rgs}, {len(samp):,} rows")
    popstats = {}
    for c in scols:
        popstats[c] = float(samp[c].notna().mean())
    print(pd.Series(popstats).sort_values(ascending=False).to_string())
    closed = samp[samp["etatAdministratifEtablissement"] == "F"]
    print(f"sample closed establishments: {len(closed):,} "
          f"({len(closed)/len(samp)*100:.1f} per cent)")
    closed_datedebut_ok = float(closed["dateDebut"].notna().mean()) if len(closed) else None
    if len(closed):
        yrs = pd.to_datetime(closed["dateDebut"], errors="coerce").dt.year
        print(f"closed rows with dateDebut (closure-period start) populated: "
              f"{closed_datedebut_ok*100:.1f} per cent; closure years span "
              f"{int(yrs.min())}-{int(yrs.max())}")
    creation = pd.to_datetime(samp["dateCreationEtablissement"], errors="coerce").dt.year
    print(f"establishment creation years span {int(creation.min())}-{int(creation.max())}")
    samp.head(50000).to_parquet(PROC / "etab_fieldsample.parquet")

    if out.exists():
        print("[cache] etab_census.parquet exists, skipping full census read")
    else:
        # memory-lean streaming read: per row group, reduce to compact numpy arrays
        sirens, sieges, etats, communes = [], [], [], []
        commune_index = {}
        t0 = time.time()
        for rg in range(md.num_row_groups):
            t = pf.read_row_group(rg, columns=ETAB_CENSUS_COLS, use_threads=False)
            dfrg = t.to_pandas()
            del t
            sirens.append(
                pd.to_numeric(dfrg["siren"], errors="coerce").fillna(-1).astype(np.int32).to_numpy()
            )
            sieges.append(dfrg["etablissementSiege"].fillna(False).astype(bool).to_numpy())
            etats.append((dfrg["etatAdministratifEtablissement"] == "F").to_numpy())
            comm = dfrg["codeCommuneEtablissement"].fillna("??").astype(str)
            codes = np.empty(len(comm), dtype=np.int32)
            for i, v in enumerate(comm):
                c = commune_index.get(v)
                if c is None:
                    c = len(commune_index)
                    commune_index[v] = c
                codes[i] = c
            communes.append(codes)
            del dfrg
            if rg % 20 == 0:
                print(f"   row group {rg}/{md.num_row_groups}, "
                      f"{f.bytes_fetched/1e6:,.0f} MB fetched, {time.time()-t0:,.0f}s",
                      flush=True)
        rev = np.array(sorted(commune_index, key=commune_index.get))
        df = pd.DataFrame({
            "siren": np.concatenate(sirens),
            "etablissementSiege": np.concatenate(sieges),
            "closed": np.concatenate(etats),
            "commune_code": np.concatenate(communes),
        })
        del sirens, sieges, etats, communes
        df["commune"] = pd.Categorical.from_codes(df["commune_code"], categories=rev)
        df = df.drop(columns=["commune_code"])
        df.to_parquet(out)
        print(f"census read complete: {len(df):,} rows via {f.n_requests} range requests, "
              f"{f.bytes_fetched:,} bytes fetched")

    state["bytes_downloaded"]["sirene_etab_rangereads"] = int(f.bytes_fetched)
    state["checks"]["c2b_etab"] = {
        "num_rows": int(md.num_rows),
        "field_population_sample_rows": int(len(samp)),
        "field_population": popstats,
        "sample_closed_share": float((samp["etatAdministratifEtablissement"] == "F").mean()),
        "closed_dateDebut_populated": closed_datedebut_ok,
        "bytes_fetched": int(f.bytes_fetched),
    }
    save_state(state)


# ------------------------------------------------------------------- check 4


def step_joins(state):
    print("\n===== CHECK 4: three-way join and the siege misplacement share =====")
    rng = np.random.default_rng(SEED)
    cat = pd.read_parquet(PROC / "catnat_slim.parquet")
    etab = pd.read_parquet(PROC / "etab_census.parquet")
    ul = pd.read_parquet(PROC / "ul_slim.parquet")
    bod = pd.read_parquet(PROC / "bodacc_window.parquet")

    n_etab = len(etab)
    etat = etab["closed"].map({False: "A_active", True: "F_closed"}).value_counts()
    print(f"establishment census rows: {n_etab:,}")
    print("establishment state (closed = etatAdministratifEtablissement F):")
    print(etat.to_string())
    closed_share = float(etab["closed"].mean())

    # SIREN universes as sorted numpy arrays (memory-lean membership tests)
    ul_arr = np.unique(ul["siren"].dropna().astype(np.int64).to_numpy())
    print(f"legal-unit SIREN universe: {len(ul_arr):,}")

    # BODACC match rate (check 3 completion)
    bs = bod["siren"].dropna().astype(np.int64)
    bs_u = np.unique(bs.to_numpy())
    match_ul = float(np.isin(bs_u, ul_arr).mean())
    print(f"BODACC window unique debtor SIRENs: {len(bs_u):,}; "
          f"matched in StockUniteLegale: {match_ul*100:.2f} per cent")
    etab_arr = np.unique(etab["siren"].to_numpy().astype(np.int64))
    match_etab = float(np.isin(bs_u, etab_arr).mean())
    print(f"matched to at least one establishment row: {match_etab*100:.2f} per cent")

    # certified communes
    cat["commune"] = cat["commune"].astype(str)
    certified = set(cat["commune"].unique())
    flood = cat[cat["peril"].str.contains("nondation", na=False)]
    flood_recent = flood[(flood["date_debut"] >= "2016-01-01") & (flood["date_debut"] <= "2023-12-31")]
    flood_recent_communes = set(flood_recent["commune"].unique())
    print(f"ever-certified communes (any peril): {len(certified):,}")
    print(f"communes with a flood act with event start 2016-2023: {len(flood_recent_communes):,}")

    etab_fr = etab[etab["commune"] != "??"]
    in_cert = etab_fr["commune"].isin(certified)
    print(f"establishments with a commune code: {len(etab_fr):,}; "
          f"in an ever-certified commune: {in_cert.mean()*100:.2f} per cent")

    # siege commune lookup per SIREN
    sieges = etab_fr[etab_fr["etablissementSiege"]]
    siege_map = (
        sieges.drop_duplicates("siren")[["siren", "commune"]]
        .rename(columns={"commune": "siege_commune"})
    )
    print(f"siege rows: {len(sieges):,}; unique SIRENs with a siege commune: {len(siege_map):,}")

    # national misplacement: establishments in flood-recent communes
    exp_nat = etab_fr[etab_fr["commune"].isin(flood_recent_communes)].merge(
        siege_map, on="siren", how="left"
    )
    exp_nat["commune"] = exp_nat["commune"].astype(str)
    exp_nat["siege_commune"] = exp_nat["siege_commune"].astype(str)
    misplaced_nat = float((exp_nat["siege_commune"] != exp_nat["commune"]).mean())
    exp_nat_active = exp_nat[~exp_nat["closed"]]
    misplaced_nat_active = float(
        (exp_nat_active["siege_commune"] != exp_nat_active["commune"]).mean()
    )
    print(f"establishments in 2016-2023 flood-certified communes: {len(exp_nat):,}; "
          f"share whose siege commune differs (misplaced by a siege join): "
          f"{misplaced_nat*100:.2f} per cent (active only: {misplaced_nat_active*100:.2f})")

    # seeded commune sample
    cnt = etab_fr.groupby("commune", observed=True).size()
    eligible = sorted(c for c in flood_recent_communes if cnt.get(c, 0) >= 50)
    sample = sorted(rng.choice(eligible, size=25, replace=False).tolist())
    print(f"\nseeded sample (SEED={SEED}): 25 communes from {len(eligible):,} eligible "
          f"(flood act 2016-2023, at least 50 establishments)")
    sub = etab_fr[etab_fr["commune"].isin(sample)].merge(siege_map, on="siren", how="left")
    sub["commune"] = sub["commune"].astype(str)
    sub["siege_commune"] = sub["siege_commune"].astype(str)
    sub_active = sub[~sub["closed"]]
    sub_closed = sub[sub["closed"]]
    mis_sub = float((sub["siege_commune"] != sub["commune"]).mean())
    mis_sub_active = float((sub_active["siege_commune"] != sub_active["commune"]).mean())
    print(f"sample establishments: {len(sub):,} (active {len(sub_active):,}, "
          f"closed {len(sub_closed):,})")
    print(f"misplaced-if-siege share: all {mis_sub*100:.2f} per cent, "
          f"active {mis_sub_active*100:.2f} per cent")

    # subsequent insolvency measurability: BODACC window debtors with an
    # establishment in the sampled communes
    bod_ok = bod.dropna(subset=["siren"]).copy()
    bod_ok["siren"] = bod_ok["siren"].astype(np.int64)
    deb_etabs = etab_fr[etab_fr["siren"].isin(set(bod_ok["siren"].tolist()))].copy()
    deb_etabs["commune"] = deb_etabs["commune"].astype(str)
    deb_commune = deb_etabs.groupby("siren")["commune"].agg(set)
    n_deb_matched = len(deb_commune)
    in_cert_deb = float(np.mean([len(c & certified) > 0 for c in deb_commune]))
    in_sample_deb = int(np.sum([len(c & set(sample)) > 0 for c in deb_commune]))
    print(f"\nBODACC 2024 debtors matched to establishments: {n_deb_matched:,}")
    print(f"share of matched debtors with at least one establishment in an "
          f"ever-certified commune: {in_cert_deb*100:.2f} per cent")
    print(f"matched debtors with an establishment in the 25 sampled communes: "
          f"{in_sample_deb:,}")
    per_comm = []
    for c in sample:
        n_est = int(cnt.get(c, 0))
        n_ins = int(np.sum([c in s for s in deb_commune]))
        per_comm.append({"commune": c, "n_etabs": n_est, "n_bodacc_2024_debtors": n_ins})
    pc = pd.DataFrame(per_comm)
    print(pc.to_string(index=False))
    pc.to_csv(RES / "stage0_seeded_communes.csv", index=False)

    state["checks"]["c4_joins"] = {
        "etab_census_rows": int(n_etab),
        "etat_counts": {str(k): int(v) for k, v in etat.items()},
        "closed_share": closed_share,
        "ul_siren_universe": int(len(ul_arr)),
        "bodacc_unique_sirens": int(len(bs_u)),
        "bodacc_match_rate_ul": match_ul,
        "bodacc_match_rate_etab": match_etab,
        "certified_communes_any_peril": len(certified),
        "flood_2016_2023_communes": len(flood_recent_communes),
        "etab_share_in_certified_commune": float(in_cert.mean()),
        "n_etab_in_flood_2016_2023_communes": int(len(exp_nat)),
        "misplaced_if_siege_flood_communes": misplaced_nat,
        "misplaced_if_siege_flood_communes_active": misplaced_nat_active,
        "seeded_sample_communes": sample,
        "seeded_sample_etabs": int(len(sub)),
        "seeded_sample_active": int(len(sub_active)),
        "seeded_sample_closed": int(len(sub_closed)),
        "seeded_misplaced_if_siege": mis_sub,
        "seeded_misplaced_if_siege_active": mis_sub_active,
        "bodacc_debtors_matched_to_etabs": int(n_deb_matched),
        "debtors_share_in_certified_commune": in_cert_deb,
        "debtors_in_seeded_communes": int(in_sample_deb),
    }
    save_state(state)


def step_finalize(state):
    total = sum(state["bytes_downloaded"].values())
    state["total_bytes_downloaded"] = int(total)
    state["seed"] = SEED
    state["retrieval_date"] = RETRIEVAL_DATE
    print(f"\ntotal bytes downloaded or range-fetched: {total:,} "
          f"({total/1e9:.2f} GB, cap 2 GB)")
    (RES / "stage0.json").write_text(
        json.dumps(state, indent=2, ensure_ascii=False, default=str)
    )
    print("results/stage0.json written")


STEPS = {
    "gaspar": step_gaspar,
    "bodacc": step_bodacc,
    "sirene_ul": step_sirene_ul,
    "sirene_etab": step_sirene_etab,
    "joins": step_joins,
    "finalize": step_finalize,
}

if __name__ == "__main__":
    todo = sys.argv[1:] or list(STEPS)
    state = load_state()
    for s in todo:
        STEPS[s](state)
    save_state(state)
