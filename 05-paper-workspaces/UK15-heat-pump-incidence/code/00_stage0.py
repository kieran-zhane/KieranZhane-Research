#!/usr/bin/env python3
"""
00_stage0.py - Stage-0 identification gate for UK-15 (candidate E6),
"Who Gets the Grant? Heat pump diffusion and subsidy incidence from the EPC register".

Named checks (NEXT-WAVE-ENERGY.md, E6):
  (i)   validate the EPC heat-pump detector against BUS LA totals on three LAs
        before scaling (published grain: LA x financial year and LA cumulative;
        LA x month does not exist publicly - documented, validation runs on the
        published grain plus the all-LA cross-section and the national monthly
        series);
  (ii)  confirm heat-source field consistency across EPC schema vintages
        (RdSAP changes, annual files 2012-2026);
  (iii) check the Scottish register's field compatibility for GB-wide framing.

Structural additions (programme lesson 3a - can the design's unit be observed):
  - lodgement-year span actually on disk (RQ1 window);
  - UPRN fill rate by year (the property-level join key);
  - prior-certificate observability for BUS-era heat-pump properties (the
    certificate-update install detector and the prior-EPC-band margin of RQ1);
  - LA join-key match rate between EPC local_authority codes and BUS area codes.

Everything is streamed; nothing holds the 68 GB register in memory.
Outputs: results/stage0.json, data/processed/hp_la_month.csv,
         data/processed/ew_year_stats.csv. Deterministic, no sampling.
"""

from __future__ import annotations

import json
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats as sps

WS = Path(__file__).resolve().parent.parent
EPC_DIR = Path(
    "/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
    "Summer 2026 Research/02-datasets/data/raw/epc"
)
RAW = WS / "data" / "raw"
PROC = WS / "data" / "processed"
RES = WS / "results"
BUS_XLSX = RAW / "BUS_statistics_May_2026.xlsx"
SCOT_DIR = RAW / "scotland_epc"

CHUNK = 500_000
USECOLS_P1 = [
    "local_authority", "local_authority_label", "lodgement_date",
    "mainheat_description", "main_fuel", "uprn", "tenure",
    "transaction_type", "postcode",
]
USECOLS_P2 = ["uprn", "lodgement_date", "mainheat_description"]

BUS_START = "2022-05-23"          # scheme opened for grant vouchers
BUS_LA_CUTOFF = "2026-03-31"      # Q1.2 covers to March 2026
HP_RE = re.compile(r"heat pump|pwmp gwres", re.IGNORECASE)

SCOT_REQUIRED = [
    "MAINHEAT_DESCRIPTION", "MAIN_FUEL", "TENURE",
    "LOCAL_AUTHORITY_LABEL", "DATA_ZONE", "LODGEMENT_DATE",
    "CURRENT_ENERGY_RATING", "POSTCODE",
]


def year_files() -> list[Path]:
    return [EPC_DIR / f"certificates-{y}.csv" for y in range(2012, 2027)
            if (EPC_DIR / f"certificates-{y}.csv").exists()]


def is_hp(s: pd.Series) -> pd.Series:
    return s.fillna("").str.contains(HP_RE)


# ---------------------------------------------------------------- pass 1
def pass1() -> dict:
    year_stats: dict[str, dict] = {}
    lodg_year_all: Counter = Counter()
    lodg_year_hp: Counter = Counter()
    la_month_rows: list[pd.DataFrame] = []
    hp_first: dict[str, str] = {}      # uprn -> first HP lodgement date (BUS era)
    tt_hp: Counter = Counter()         # transaction types among retrofit HP rows
    subtype: Counter = Counter()

    t0 = time.time()
    for f in year_files():
        fy = f.stem.split("-")[1]
        st = defaultdict(float)
        n = 0
        for ch in pd.read_csv(f, usecols=USECOLS_P1, dtype=str, chunksize=CHUNK,
                              encoding="utf-8", on_bad_lines="skip",
                              low_memory=False):
            n += len(ch)
            for c in ["mainheat_description", "main_fuel", "uprn", "postcode",
                      "tenure", "local_authority"]:
                st[f"fill_{c}"] += ch[c].notna().sum()

            hp = is_hp(ch["mainheat_description"])
            st["hp"] += int(hp.sum())
            d = ch.loc[hp].copy()
            if len(d):
                md = d["mainheat_description"].str.lower()
                subtype["air"] += int(md.str.contains("air source|air-source|awyr").sum())
                subtype["ground"] += int(md.str.contains("ground source|ground-source|ddaear").sum())
                subtype["community"] += int(md.str.contains("community").sum())
                subtype["welsh_language"] += int(md.str.contains("pwmp gwres").sum())
                newd = d["transaction_type"].fillna("").str.lower().str.contains("new dwelling")
                st["hp_new_dwelling"] += int(newd.sum())
                r = d.loc[~newd].copy()   # retrofit-candidate HP lodgements
                tt_hp.update(r["transaction_type"].fillna("(missing)").str.lower().value_counts().to_dict())
                r["month"] = r["lodgement_date"].str.slice(0, 7)
                g = (r.groupby(["local_authority", "local_authority_label", "month"],
                               dropna=False).size().rename("n").reset_index())
                la_month_rows.append(g)
                bus = r[(r["lodgement_date"] >= BUS_START) & r["uprn"].notna()]
                for u, dt in zip(bus["uprn"], bus["lodgement_date"]):
                    prev = hp_first.get(u)
                    if prev is None or dt < prev:
                        hp_first[u] = dt

            ly = ch["lodgement_date"].str.slice(0, 4).fillna("????")
            lodg_year_all.update(ly.value_counts().to_dict())
            lodg_year_hp.update(ly[hp].value_counts().to_dict())

        year_stats[fy] = {
            "rows": n,
            **{k: round(v / n, 4) for k, v in st.items() if k.startswith("fill_")},
            "hp": int(st["hp"]),
            "hp_new_dwelling": int(st["hp_new_dwelling"]),
            "hp_rate_pct": round(100 * st["hp"] / n, 3) if n else 0.0,
        }
        print(f"  pass1 {f.name}: {n:,} rows, {int(st['hp']):,} HP "
              f"({100 * st['hp'] / n:.2f}%), {time.time() - t0:.0f}s", flush=True)

    la_month = (pd.concat(la_month_rows, ignore_index=True)
                .groupby(["local_authority", "local_authority_label", "month"],
                         dropna=False)["n"].sum().reset_index())
    PROC.mkdir(parents=True, exist_ok=True)
    la_month.to_csv(PROC / "hp_la_month.csv", index=False)
    pd.DataFrame(year_stats).T.to_csv(PROC / "ew_year_stats.csv")
    return {
        "year_stats": year_stats,
        "lodg_year_all": dict(sorted(lodg_year_all.items())),
        "lodg_year_hp": dict(sorted(lodg_year_hp.items())),
        "subtype": dict(subtype),
        "tt_hp_top": dict(Counter(tt_hp).most_common(10)),
        "hp_first": hp_first,
        "la_month": la_month,
    }


# ---------------------------------------------------------------- pass 2
def pass2(hp_first: dict[str, str]) -> dict:
    """Prior-certificate observability for BUS-era HP properties."""
    prior_any: set[str] = set()
    prior_nonhp: set[str] = set()
    t0 = time.time()
    keys = set(hp_first)
    for f in year_files():
        for ch in pd.read_csv(f, usecols=USECOLS_P2, dtype=str, chunksize=CHUNK,
                              encoding="utf-8", on_bad_lines="skip",
                              low_memory=False):
            ch = ch[ch["uprn"].notna()]
            ch = ch[ch["uprn"].isin(keys)]
            if not len(ch):
                continue
            first = ch["uprn"].map(hp_first)
            pri = ch[ch["lodgement_date"] < first]
            if len(pri):
                prior_any.update(pri["uprn"])
                nonhp = pri.loc[~is_hp(pri["mainheat_description"]), "uprn"]
                prior_nonhp.update(nonhp)
        print(f"  pass2 {f.name}: prior_any={len(prior_any):,} "
              f"prior_nonhp={len(prior_nonhp):,} {time.time() - t0:.0f}s", flush=True)
    n = len(hp_first)
    return {
        "bus_era_hp_uprns": n,
        "with_prior_cert": len(prior_any),
        "with_prior_nonhp_cert": len(prior_nonhp),
        "prior_cert_share": round(len(prior_any) / n, 4) if n else None,
        "prior_nonhp_share": round(len(prior_nonhp) / n, 4) if n else None,
    }


# ---------------------------------------------------------------- BUS tables
def load_bus() -> dict:
    la_pat = re.compile(r"^(E0[6789]\d{6}|W06\d{6})$")

    q = pd.read_excel(BUS_XLSX, sheet_name="Q1.2", skiprows=12)
    q.columns = ["area_code", "region", "county_ua", "lad", "hp", "biomass"]
    q["name"] = q["county_ua"].fillna(q["lad"]).fillna(q["region"])
    q = q[q["area_code"].astype(str).str.match(la_pat)]
    q["hp"] = pd.to_numeric(q["hp"], errors="coerce")
    q = q.dropna(subset=["hp"])[["area_code", "name", "hp"]]

    a = pd.read_excel(BUS_XLSX, sheet_name="A1.7", skiprows=11)
    a = a.rename(columns={a.columns[0]: "area_code"})
    fy_cols = [c for c in a.columns if str(c).startswith("20")]
    a = a[a["area_code"].astype(str).str.match(la_pat)]
    for c in fy_cols:
        a[c] = pd.to_numeric(a[c], errors="coerce")

    m = pd.read_excel(BUS_XLSX, sheet_name="M1.1", header=6)
    m = m[m["Voucher status"] == "Redemptions paid"]
    m = m[m["Technology type"].str.contains("heat pump", case=False, na=False)]
    months, vals = [], []
    for c in m.columns[2:]:
        lbl = str(c).replace("\n", " ").strip()
        if lbl.lower() == "total":
            continue
        dt = pd.to_datetime(lbl, errors="coerce")
        if pd.isna(dt):
            continue
        months.append(dt.strftime("%Y-%m"))
        vals.append(pd.to_numeric(m[c], errors="coerce").sum())
    monthly = pd.Series(vals, index=months).sort_index()
    return {"la_cum": q, "la_fy": a, "fy_cols": fy_cols, "monthly": monthly}


# ---------------------------------------------------------------- check (i)
def check_detector(la_month: pd.DataFrame, bus: dict) -> dict:
    ep = la_month[(la_month["month"] >= BUS_START[:7])
                  & (la_month["month"] <= BUS_LA_CUTOFF[:7])]
    ep_la = ep.groupby("local_authority")["n"].sum()

    q = bus["la_cum"].set_index("area_code")
    common = sorted(set(ep_la.index) & set(q.index))
    match_rate = len(common) / len(q) if len(q) else 0.0

    j = pd.DataFrame({"epc": ep_la.reindex(common).fillna(0),
                      "bus": q.loc[common, "hp"],
                      "name": q.loc[common, "name"]})
    pear = float(np.corrcoef(j["epc"], j["bus"])[0, 1])
    spear = float(sps.spearmanr(j["epc"], j["bus"]).statistic)
    lp = np.log1p(j[["epc", "bus"]])
    pear_log = float(np.corrcoef(lp["epc"], lp["bus"])[0, 1])

    top3 = j.sort_values("bus", ascending=False).head(3)
    top3_tbl = [
        {"la": r["name"], "code": ix, "bus_redemptions": int(r["bus"]),
         "epc_hp_lodgements": int(r["epc"]),
         "epc_over_bus": round(r["epc"] / r["bus"], 3)}
        for ix, r in top3.iterrows()
    ]

    em = (la_month[(la_month["month"] >= "2022-05")]
          .groupby("month")["n"].sum())
    bm = bus["monthly"]
    ov = sorted(set(em.index) & set(bm.index))
    e, b = em.reindex(ov).fillna(0), bm.reindex(ov)
    r0 = float(np.corrcoef(e, b)[0, 1]) if len(ov) > 3 else None
    best_lag, best_r = 0, r0
    for lag in range(1, 7):
        if len(ov) > lag + 3:
            r = float(np.corrcoef(e.values[lag:], b.values[:-lag])[0, 1])
            if best_r is None or r > best_r:
                best_lag, best_r = lag, r

    return {
        "la_grain_note": "LA x month not published; validation grain is LA "
                         "cumulative (Q1.2, to Mar 2026) and LA x FY (A1.7)",
        "n_bus_las": int(len(q)), "n_common_las": len(common),
        "la_code_match_rate": round(match_rate, 4),
        "ew_bus_hp_redemptions_total": int(q["hp"].sum()),
        "ew_epc_hp_lodgements_bus_era": int(ep_la.sum()),
        "epc_over_bus_national": round(float(ep_la.reindex(common).fillna(0).sum()
                                             / q.loc[common, "hp"].sum()), 3),
        "pearson_la": round(pear, 4), "pearson_la_log": round(pear_log, 4),
        "spearman_la": round(spear, 4),
        "top3_validation": top3_tbl,
        "monthly_overlap_months": len(ov),
        "monthly_pearson_lag0": None if r0 is None else round(r0, 4),
        "monthly_best_lag": best_lag,
        "monthly_pearson_best": None if best_r is None else round(best_r, 4),
    }


# ---------------------------------------------------------------- check (iii)
def check_scotland() -> dict:
    files = sorted(SCOT_DIR.glob("Q* *.csv"))
    missing: dict[str, list[str]] = {}
    for f in files:
        try:
            cols = pd.read_csv(f, nrows=0, encoding="utf-8-sig",
                               engine="python").columns
        except Exception:
            cols = pd.read_csv(f, nrows=0, encoding="latin-1",
                               engine="python").columns
        cols = {c.strip().upper() for c in cols}
        miss = [c for c in SCOT_REQUIRED if c not in cols]
        if miss:
            missing[f.name] = miss

    def load(f: Path) -> pd.DataFrame:
        for enc in ("utf-8-sig", "latin-1"):
            try:
                return pd.read_csv(f, skiprows=[1], dtype=str, encoding=enc,
                                   usecols=lambda c: c.strip().upper() in
                                   {"MAINHEAT_DESCRIPTION", "MAIN_FUEL",
                                    "TENURE", "LODGEMENT_DATE"},
                                   on_bad_lines="skip", engine="python")
            except UnicodeDecodeError:
                continue
        raise RuntimeError(f"cannot decode {f}")

    out = {"n_quarterly_files": len(files),
           "files_missing_required_fields": missing}
    for tag, name in [("early", "Q2 2016.csv"), ("recent", "Q1 2026.csv")]:
        df = load(SCOT_DIR / name)
        df.columns = [c.strip().upper() for c in df.columns]
        hp = is_hp(df["MAINHEAT_DESCRIPTION"])
        out[tag] = {
            "file": name, "rows": len(df),
            "mainheat_fill": round(df["MAINHEAT_DESCRIPTION"].notna().mean(), 4),
            "tenure_fill": round(df["TENURE"].notna().mean(), 4),
            "hp": int(hp.sum()),
            "hp_rate_pct": round(100 * hp.mean(), 3),
        }
    return out


# ---------------------------------------------------------------- verdict
def verdict(res: dict) -> tuple[str, list[str]]:
    notes: list[str] = []
    ys = res["ew"]["year_stats"]
    fills = [v["fill_mainheat_description"] for v in ys.values()]
    hits = [v["hp"] for v in ys.values()]
    ok_ii = min(fills) >= 0.95 and min(hits) > 0
    if not ok_ii:
        notes.append(f"check (ii): mainheat_description min fill {min(fills):.3f}"
                     f", min yearly HP count {min(hits)}")

    d = res["detector"]
    ok_corr = d["spearman_la"] >= 0.70
    ratios = [t["epc_over_bus"] for t in d["top3_validation"]]
    ok_ratio = all(0.2 <= r <= 5.0 for r in ratios)
    if not ok_corr:
        notes.append(f"check (i): all-LA Spearman {d['spearman_la']} < 0.70")
    if not ok_ratio:
        notes.append(f"check (i): top-3 EPC/BUS ratios {ratios} outside [0.2, 5]")
    notes.append("check (i) grain: LA x month not published; validated on LA "
                 "cumulative + LA x FY + national monthly")

    s = res["scotland"]
    ok_iii = (not s["files_missing_required_fields"]
              and s["early"]["hp"] > 0 and s["recent"]["hp"] > 0)
    if not ok_iii:
        notes.append(f"check (iii): {s['files_missing_required_fields'] or 'no HP hits'}")

    p = res["prior"]
    thin_prior = p["prior_nonhp_share"] is not None and p["prior_nonhp_share"] < 0.30
    if thin_prior:
        notes.append(f"prior-EPC-band margin thin: only "
                     f"{p['prior_nonhp_share']:.1%} of BUS-era HP properties "
                     f"have an earlier non-HP certificate")

    span = res["ew"]["lodg_year_all"]
    yrs = [y for y in span if y.isdigit()]
    notes.append(f"lodgement span on disk: {min(yrs)}-{max(yrs)} "
                 f"(RQ1 window trims to this)")

    if ok_ii and ok_corr and ok_ratio and ok_iii and not thin_prior:
        return "PASS", notes
    if ok_ii and ok_iii and (ok_corr or ok_ratio):
        return "MARGINAL", notes
    return "FAIL", notes


def main() -> None:
    RES.mkdir(parents=True, exist_ok=True)
    print("=== Stage-0 UK-15 (E6) ===", flush=True)

    print("\n[1/5] England and Wales register, pass 1 (fields, detector, LA x month)")
    ew = pass1()

    print("\n[2/5] England and Wales register, pass 2 (prior-certificate observability)")
    prior = pass2(ew.pop("hp_first"))

    print("\n[3/5] BUS official statistics tables")
    bus = load_bus()
    print(f"  Q1.2 LAs: {len(bus['la_cum'])}, E&W HP redemptions to Mar 2026: "
          f"{int(bus['la_cum']['hp'].sum()):,}")

    print("\n[4/5] Detector validation against BUS (check i)")
    det = check_detector(ew["la_month"], bus)
    for k, v in det.items():
        print(f"  {k}: {v}")

    print("\n[5/5] Scottish register compatibility (check iii)")
    scot = check_scotland()
    print(json.dumps({k: v for k, v in scot.items()}, indent=2)[:1200])

    res = {
        "run_date": "2026-07-20",
        "ew": {k: v for k, v in ew.items() if k != "la_month"},
        "prior": prior,
        "detector": det,
        "scotland": scot,
    }
    v, notes = verdict(res)
    res["verdict"], res["notes"] = v, notes

    with open(RES / "stage0.json", "w") as fh:
        json.dump(res, fh, indent=2)
    print(f"\nVERDICT: {v}")
    for n in notes:
        print(f"  - {n}")
    print(f"\nwrote {RES / 'stage0.json'}")


if __name__ == "__main__":
    main()
