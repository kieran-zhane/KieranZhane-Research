"""UK-41 Stage-0 verification pass (gate agent, same day re-check).

Recomputes the load-bearing Stage-0 numbers from the on-disk raw and processed
data, mirroring the methods of 00_stage0.py, and compares them with
results/stage0.json. No network access. Prints PASS/DIFF per item.
"""

import hashlib
import io
import json
import re
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

WS = Path(__file__).resolve().parents[1]
RAW = WS / "data" / "raw"
PROC = WS / "data" / "processed"
RES = WS / "results"

ref = json.loads((RES / "stage0.json").read_text())
ok = True


def check(name, got, want):
    global ok
    match = got == want
    if not match:
        ok = False
    print(f"[{'PASS' if match else 'DIFF'}] {name}: got {got!r}, recorded {want!r}")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# 1. Raw file hashes
for fname in ["gaspar.zip", "bodacc_collective_2024-01-01_2024-12-31.csv"]:
    p = RAW / fname
    check(f"sha256 {fname}", sha256(p), ref["raw_file_hashes"][fname]["sha256"])
    check(f"bytes {fname}", p.stat().st_size, ref["raw_file_hashes"][fname]["bytes"])

# 2. CatNat register re-parse straight from the zip
with zipfile.ZipFile(RAW / "gaspar.zip") as z:
    member = [n for n in z.namelist() if "catnat" in n.lower()][0]
    cat = pd.read_csv(io.BytesIO(z.read(member)), sep=";", dtype=str, encoding="utf-8")
check("catnat member", member, ref["checks"]["c1_gaspar"]["file"])
check("catnat n_acts", len(cat), ref["checks"]["c1_gaspar"]["n_acts"])
check("catnat n_communes", cat["code_commune"].nunique(), ref["checks"]["c1_gaspar"]["n_communes"])
dd = pd.to_datetime(cat["date_debut"], errors="coerce")
check("catnat date_min", str(dd.min().date()), ref["checks"]["c1_gaspar"]["date_min"])
check("catnat date_max", str(dd.max().date()), ref["checks"]["c1_gaspar"]["date_max"])
peril = cat["lib_risque_jo"].value_counts()
check("catnat flood acts", int(peril.iloc[0]),
      ref["checks"]["c1_gaspar"]["perils_top"]["Inondations et/ou Coulées de Boue"])
sig = pd.to_datetime(cat["date_signature_arrete"], errors="coerce")
lag = (sig - dd).dt.days
lag = lag[(lag >= 0) & (lag < 4000)]
check("catnat lag n (filter [0,4000))", int(lag.notna().sum()), ref["checks"]["c1_gaspar"]["admin_lag_days"]["n"])
check("catnat lag median", float(lag.median()), ref["checks"]["c1_gaspar"]["admin_lag_days"]["median_days"])
check("catnat lag p95", float(lag.quantile(0.95)), ref["checks"]["c1_gaspar"]["admin_lag_days"]["p95"])
dec_cols = [c for c in cat.columns if re.search(r"decision|refus|reconnu|avis", c, re.I)]
check("catnat decision-like columns", dec_cols, ref["checks"]["c5_refusals"]["decision_like_columns_in_catnat"])

# 3. Establishment census from processed parquet
etab = pd.read_parquet(PROC / "etab_census.parquet")
check("etab rows", len(etab), ref["checks"]["c4_joins"]["etab_census_rows"])
check("etab closed F", int(etab["closed"].sum()), ref["checks"]["c4_joins"]["etat_counts"]["F_closed"])
check("etab active A", int((~etab["closed"]).sum()), ref["checks"]["c4_joins"]["etat_counts"]["A_active"])
etab_fr = etab[etab["commune"] != "??"]
sieges = etab_fr[etab_fr["etablissementSiege"]]
check("siege rows (STAGE0.md quotes 29,417,328)", len(sieges), 29417328)
siege_map = (
    sieges.drop_duplicates("siren")[["siren", "commune"]]
    .rename(columns={"commune": "siege_commune"})
)

# 4. BODACC window from raw CSV
bo = pd.read_csv(RAW / "bodacc_collective_2024-01-01_2024-12-31.csv", sep=";", dtype=str)
check("bodacc window notices", len(bo), ref["checks"]["c3_bodacc"]["window_notices"])
reg = bo["registre"].fillna("")
digits = reg.str.replace(r"[^0-9]", "", regex=True)
valid = digits.str.len() >= 9
sirens = digits[valid].str.slice(0, 9)
parse_rate = float(valid.mean())
print(f"[info] recomputed SIREN parse rate {parse_rate:.6f} vs recorded "
      f"{ref['checks']['c3_bodacc']['window_siren_parse_rate']:.6f}")
check("bodacc parse rate to 3dp", round(parse_rate, 3),
      round(ref["checks"]["c3_bodacc"]["window_siren_parse_rate"], 3))
check("bodacc unique sirens", int(sirens.nunique()), ref["checks"]["c3_bodacc"]["window_unique_sirens"])

# BODACC match rates into SIRENE, mirroring 00_stage0.py (int64 arrays)
ul = pd.read_parquet(PROC / "ul_slim.parquet", columns=["siren"])
ul_arr = np.unique(ul["siren"].dropna().astype(np.int64).to_numpy())
check("UL siren universe", int(len(ul_arr)), ref["checks"]["c4_joins"]["ul_siren_universe"])
bs_u = np.unique(sirens.astype(np.int64).to_numpy())
match_ul = float(np.isin(bs_u, ul_arr).mean())
check("bodacc->UL match rate (6dp)", round(match_ul, 6),
      round(ref["checks"]["c4_joins"]["bodacc_match_rate_ul"], 6))
etab_arr = np.unique(etab["siren"].to_numpy().astype(np.int64))
match_etab = float(np.isin(bs_u, etab_arr).mean())
check("bodacc->etab match rate (6dp)", round(match_etab, 6),
      round(ref["checks"]["c4_joins"]["bodacc_match_rate_etab"], 6))

# 5. Three-way join re-derivation
catn = pd.read_parquet(PROC / "catnat_slim.parquet")
catn["commune"] = catn["commune"].astype(str)
certified = set(catn["commune"].unique())
check("certified communes", len(certified), ref["checks"]["c4_joins"]["certified_communes_any_peril"])
flood = catn[catn["peril"].str.contains("nondation", na=False)]
flood_recent = flood[(flood["date_debut"] >= "2016-01-01") & (flood["date_debut"] <= "2023-12-31")]
flood_communes = set(flood_recent["commune"].unique())
check("flood 2016-2023 communes", len(flood_communes), ref["checks"]["c4_joins"]["flood_2016_2023_communes"])

in_cert = etab_fr["commune"].isin(certified)
check("etab share in certified commune (6dp)", round(float(in_cert.mean()), 6),
      round(ref["checks"]["c4_joins"]["etab_share_in_certified_commune"], 6))

exp_nat = etab_fr[etab_fr["commune"].isin(flood_communes)].merge(siege_map, on="siren", how="left")
check("etabs in flood communes", len(exp_nat), ref["checks"]["c4_joins"]["n_etab_in_flood_2016_2023_communes"])
exp_nat["commune"] = exp_nat["commune"].astype(str)
exp_nat["siege_commune"] = exp_nat["siege_commune"].astype(str)
mis_nat = float((exp_nat["siege_commune"] != exp_nat["commune"]).mean())
check("misplaced if siege, all rows (6dp)", round(mis_nat, 6),
      round(ref["checks"]["c4_joins"]["misplaced_if_siege_flood_communes"], 6))
exp_act = exp_nat[~exp_nat["closed"]]
mis_act = float((exp_act["siege_commune"] != exp_act["commune"]).mean())
check("misplaced if siege, active (6dp)", round(mis_act, 6),
      round(ref["checks"]["c4_joins"]["misplaced_if_siege_flood_communes_active"], 6))

# seeded sample: re-draw with SEED=0 and confirm the same 25 communes fall out
rng = np.random.default_rng(0)
cnt = etab_fr.groupby("commune", observed=True).size()
eligible = sorted(c for c in flood_communes if cnt.get(c, 0) >= 50)
sample = sorted(rng.choice(eligible, size=25, replace=False).tolist())
check("seeded communes reproduce from SEED=0", sample, ref["checks"]["c4_joins"]["seeded_sample_communes"])
sub = etab_fr[etab_fr["commune"].isin(sample)].merge(siege_map, on="siren", how="left")
check("seeded etabs", len(sub), ref["checks"]["c4_joins"]["seeded_sample_etabs"])
check("seeded active", int((~sub["closed"]).sum()), ref["checks"]["c4_joins"]["seeded_sample_active"])
sub["commune"] = sub["commune"].astype(str)
sub["siege_commune"] = sub["siege_commune"].astype(str)
mis_sub = float((sub["siege_commune"] != sub["commune"]).mean())
check("seeded misplaced if siege (6dp)", round(mis_sub, 6),
      round(ref["checks"]["c4_joins"]["seeded_misplaced_if_siege"], 6))

# debtors in seeded communes via establishment join
bod = pd.read_parquet(PROC / "bodacc_window.parquet")
bod_ok = bod.dropna(subset=["siren"]).copy()
bod_ok["siren"] = bod_ok["siren"].astype(np.int64)
deb_etabs = etab_fr[etab_fr["siren"].isin(set(bod_ok["siren"].tolist()))].copy()
deb_etabs["commune"] = deb_etabs["commune"].astype(str)
deb_commune = deb_etabs.groupby("siren")["commune"].agg(set)
check("bodacc debtors matched to etabs", int(len(deb_commune)),
      ref["checks"]["c4_joins"]["bodacc_debtors_matched_to_etabs"])
in_sample_deb = int(np.sum([len(c & set(sample)) > 0 for c in deb_commune]))
check("debtors in seeded communes", in_sample_deb, ref["checks"]["c4_joins"]["debtors_in_seeded_communes"])

print()
print("VERIFICATION " + ("PASS: all recomputed numbers match stage0.json" if ok else "FAILED: differences above"))
