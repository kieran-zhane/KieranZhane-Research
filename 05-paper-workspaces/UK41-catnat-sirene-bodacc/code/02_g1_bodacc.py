"""UK-41 G1 step 1: BODACC full-window pull (2021-2025) and the opening-event table.

Pulls the collective-procedure export for 2021, 2022, 2023 and 2025 (2024 is the
cached Stage-0 file), parses the jugement JSON (famille, nature, judgment date),
classifies opening judgments, dedupes, and freezes
data/processed/bodacc_events.parquet. Byte and hash accounting to
results/g1_bodacc.json.
"""

import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from uk41_lib import RAW, PROC, RES, http_download, sha256_of, save_json, d2i

API = ("https://bodacc-datadila.opendatasoft.com/api/explore/v2.1/catalog/"
       "datasets/annonces-commerciales")
YEARS = [2021, 2022, 2023, 2024, 2025]
SEL = ("id%2Cdateparution%2Ctypeavis%2Cregistre%2Cville%2Ccp%2C"
       "numerodepartement%2Ctribunal%2Cjugement")


def year_file(y):
    return RAW / f"bodacc_collective_{y}-01-01_{y}-12-31.csv"


def pull(y):
    dest = year_file(y)
    w = (f"familleavis%3D'collective'%20AND%20dateparution%3E%3Ddate'{y}-01-01'"
         f"%20AND%20dateparution%3C%3Ddate'{y}-12-31'")
    url = API + f"/exports/csv?where={w}&select={SEL}&delimiter=%3B"
    return http_download(url, dest, timeout=3600)


APO = str.maketrans({"’": "'"})


def classify(nature, famille):
    nat = (nature or "").translate(APO).lower()
    fam = (famille or "").translate(APO).lower()
    if "ouverture de liquidation" in nat or "ouverture d'une procedure de liquidation" in nat \
            or "ouverture de la liquidation" in nat:
        return "open_liq"
    if "redressement" in nat and "ouverture" in nat:
        return "open_rj"
    if "sauvegarde" in nat and "ouverture" in nat:
        return "open_sauv"
    if fam == "jugement d'ouverture":
        return "open_other"
    return "other"


def main():
    state = {"files": {}, "bytes_new": 0}
    frames = []
    re_fam = re.compile(r'"famille":\s*"([^"]*)"')
    re_nat = re.compile(r'"nature":\s*"([^"]*)"')
    re_dat = re.compile(r'"date":\s*"([^"]*)"')
    for y in YEARS:
        dest = year_file(y)
        existed = dest.exists()
        n = pull(y)
        if not existed:
            state["bytes_new"] += n
        df = pd.read_csv(dest, sep=";", dtype=str)
        state["files"][dest.name] = {
            "bytes": dest.stat().st_size,
            "sha256": sha256_of(dest),
            "notices": int(len(df)),
            "cached_from_stage0": bool(existed and y == 2024),
        }
        jug = df["jugement"].fillna("")
        fam = jug.str.extract(re_fam, expand=False)
        nat = jug.str.extract(re_nat, expand=False)
        jdate = jug.str.extract(re_dat, expand=False)
        siren = (df["registre"].fillna("").str.replace(" ", "", regex=False)
                 .str.extract(r"(\d{9})", expand=False))
        sub = pd.DataFrame({
            "siren": siren,
            "typeavis": df["typeavis"],
            "parution": df["dateparution"],
            "jdate": jdate,
            "famille": fam,
            "nature": nat,
        })
        frames.append(sub)
        print(f"{y}: {len(df):,} notices; parsable SIREN {siren.notna().mean()*100:.2f} "
              f"per cent; famille populated {fam.notna().mean()*100:.2f} per cent")

    allb = pd.concat(frames, ignore_index=True)
    n_all = len(allb)
    state["notices_total"] = int(n_all)
    state["typeavis_counts"] = allb["typeavis"].value_counts(dropna=False).to_dict()

    # initial notices only; the annulation and rectificatif shares are recorded
    ini = allb[allb["typeavis"] == "annonce"].copy()
    state["initial_share"] = float(len(ini) / n_all)
    ini["eclass"] = [classify(n, f) for n, f in zip(ini["nature"], ini["famille"])]
    state["eclass_counts_initial"] = ini["eclass"].value_counts().to_dict()
    state["siren_parse_rate_initial"] = float(ini["siren"].notna().mean())

    ev = ini[(ini["eclass"] != "other") & ini["siren"].notna()].copy()
    ev["event_days"] = d2i(ev["jdate"])
    ev["parution_days"] = d2i(ev["parution"])
    # judgment date fallback: parution date when jdate missing or unparsable
    bad = ev["event_days"] <= -2147480000
    state["jdate_fallback_share"] = float(bad.mean())
    ev.loc[bad, "event_days"] = ev.loc[bad, "parution_days"]
    # sanity: judgment date within [2015, 2026-12-31]; else fall back to parution
    lo, hi = d2i(pd.Series(["2015-01-01"]))[0], d2i(pd.Series(["2026-12-31"]))[0]
    wild = (ev["event_days"] < lo) | (ev["event_days"] > hi)
    state["jdate_out_of_range_share"] = float(wild.mean())
    ev.loc[wild, "event_days"] = ev.loc[wild, "parution_days"]
    ev["siren"] = ev["siren"].astype(np.int64)
    ev = ev.drop_duplicates(["siren", "eclass", "event_days"])
    ev = ev[["siren", "event_days", "parution_days", "eclass", "nature"]]
    ev.to_parquet(PROC / "bodacc_events.parquet", index=False)
    state["opening_events_deduped"] = int((ev["eclass"] != "other").sum())
    state["events_by_class"] = ev["eclass"].value_counts().to_dict()
    yr = (pd.to_datetime("1970-01-01") + pd.to_timedelta(ev["event_days"], unit="D")).dt.year
    state["openings_by_judgment_year"] = {int(k): int(v) for k, v in yr.value_counts().sort_index().items()}
    print("opening events (deduped, judgment-dated):", len(ev))
    print(ev["eclass"].value_counts().to_string())
    save_json(RES / "g1_bodacc.json", state)


if __name__ == "__main__":
    main()
