"""UK-38 G2 panel assembly.

Builds the country-level analysis panel from the Stage-0 processed outputs
(EBA defaulted-share panel, SILC arrears, HPI) and the G1 conditioners
(ECB MIR outstanding mortgage rates, BIS policy rates, BIS household DSR,
household debt-to-GDP from Eurostat tipspd22 with BIS WS_TC fill).

Writes data/processed/analysis_panel.csv and results/panel.json.
Deterministic, no randomness.
"""

import json
import os

import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(BASE, "data", "raw")
PROC = os.path.join(BASE, "data", "processed")
RESULTS = os.path.join(BASE, "results")

stage0 = json.load(open(os.path.join(RESULTS, "stage0.json")))
reg = stage0["checks"]["1_register"]
WARNED = set(reg["warned_union"])
UNIVERSE = sorted(set(reg["warned_union"]) | set(reg["controls"]))

# Warning cohorts and act counts from the register
acts = pd.DataFrame(reg["register"])
acts["year"] = acts["identifier"].str.split("/").str[1].astype(int)
cohort = acts.groupby("country")["year"].min()
n_acts = acts.groupby("country").size()

# Euro-area members over the shock window (for CBPOL mapping to XM).
EURO = {"AT", "BE", "CY", "DE", "EE", "ES", "FI", "FR", "GR", "IE", "IT",
        "LT", "LU", "LV", "MT", "NL", "PT", "SI", "SK"}
# HR adopted the euro 2023-01; its experienced 2022 shock was under the
# kuna peg shadowing the ECB. Mapped to XM with a flag.
EURO_HR = EURO | {"HR"}

panel = pd.DataFrame(index=UNIVERSE)
panel.index.name = "iso"
panel["warned"] = [i in WARNED for i in panel.index]
panel["cohort"] = cohort.reindex(panel.index)
panel["n_acts"] = n_acts.reindex(panel.index).fillna(0).astype(int)

# --- EBA outcome -----------------------------------------------------------
eba = pd.read_csv(os.path.join(PROC, "eba_rre_country_quarter.csv"),
                  dtype={"Period": str})
P0, P1, PPRE = "202112", "202506", "202003"
for p, tag in ((P0, "t0"), (P1, "t1"), (PPRE, "pre")):
    d = eba[eba["Period"] == p].set_index("iso")
    panel[f"eba_{tag}_share_pct"] = d["def_share"].reindex(panel.index) * 100
    if tag == "t1":
        panel["eba_t1_banks"] = d["banks"].reindex(panel.index)
        panel["eba_t1_size_bn"] = d["total"].reindex(panel.index) / 1000
panel["d_share_pp"] = panel["eba_t1_share_pct"] - panel["eba_t0_share_pct"]
panel["d_pre_pp"] = panel["eba_t0_share_pct"] - panel["eba_pre_share_pct"]

# --- SILC outcome ----------------------------------------------------------
silc = pd.read_csv(os.path.join(PROC, "silc_arrears_country_year.csv"))
s21 = silc[silc["time"] == 2021].set_index("geo")["value"]
slast = (silc[silc["time"] >= 2022].sort_values("time")
         .groupby("geo").last())
panel["silc_2021"] = s21.reindex(panel.index)
panel["silc_latest"] = slast["value"].reindex(panel.index)
panel["silc_latest_year"] = slast["time"].reindex(panel.index)
panel["d_silc_pp"] = panel["silc_latest"] - panel["silc_2021"]

# --- HPI boom and correction ----------------------------------------------
hpi = pd.read_csv(os.path.join(PROC, "hpi_boom_correction.csv"), index_col=0)
panel["boom_hpi_15_21"] = hpi["hpi_growth_2015_2021_pct"].reindex(panel.index)
panel["hpi_21_24"] = hpi["hpi_change_2021_2024_pct"].reindex(panel.index)
panel["hpi_source"] = np.where(panel["boom_hpi_15_21"].notna(), "prc_hpi_a", "")

# GB fill from BIS residential property prices (annual averages of the
# quarterly nominal index, matching the Eurostat annual-average convention).
spp = pd.read_csv(os.path.join(RAW, "bis", "spp_gb_q.csv"))
spp["year"] = spp["TIME_PERIOD"].str[:4].astype(int)
ann = spp.groupby("year")["OBS_VALUE"].mean()
if {2015, 2021, 2024} <= set(ann.index) and pd.isna(panel.loc["GB", "boom_hpi_15_21"]):
    panel.loc["GB", "boom_hpi_15_21"] = (ann[2021] / ann[2015] - 1) * 100
    panel.loc["GB", "hpi_21_24"] = (ann[2024] / ann[2021] - 1) * 100
    panel.loc["GB", "hpi_source"] = "bis_spp"

# --- Household debt to GDP: tipspd22 (EU) + BIS WS_TC fill -----------------


def eurostat_frame(path, filters):
    d = json.load(open(path))
    dims = d["id"]
    sizes = d["size"]
    cats = {k: list(d["dimension"][k]["category"]["index"].keys())
            for k in dims}
    mult = [int(np.prod(sizes[i + 1:])) for i in range(len(sizes))]
    recs = []
    for flat, val in d["value"].items():
        flat = int(flat)
        idx = {k: cats[k][(flat // mult[i]) % sizes[i]]
               for i, k in enumerate(dims)}
        if all(idx.get(k) in v for k, v in filters.items()):
            recs.append({**idx, "value": val})
    return pd.DataFrame(recs)


hd = eurostat_frame(os.path.join(RAW, "eurostat", "tipspd22.json"),
                    {"unit": ["PC_GDP"]})
hd["geo"] = hd["geo"].replace({"EL": "GR", "UK": "GB"})
hd = hd[hd["geo"].isin(UNIVERSE)]
hd["time"] = hd["time"].astype(int)
hd15 = hd[hd["time"] == 2015].set_index("geo")["value"]
hd21 = hd[hd["time"] == 2021].set_index("geo")["value"]
panel["hh_debt_gdp_2021"] = hd21.reindex(panel.index)
panel["d_hh_debt_15_21"] = (hd21 - hd15).reindex(panel.index)
panel["hh_debt_source"] = np.where(panel["hh_debt_gdp_2021"].notna(),
                                   "tipspd22", "")

tc = pd.read_csv(os.path.join(RAW, "bis", "tc_households_gdp_q.csv"))
tc = tc[tc["BORROWERS_CTY"].isin(UNIVERSE)]
tc15 = tc[tc["TIME_PERIOD"] == "2015-Q4"].set_index("BORROWERS_CTY")["OBS_VALUE"]
tc21 = tc[tc["TIME_PERIOD"] == "2021-Q4"].set_index("BORROWERS_CTY")["OBS_VALUE"]
fill = panel["hh_debt_gdp_2021"].isna()
panel.loc[fill, "hh_debt_gdp_2021"] = tc21.reindex(panel.index)[fill]
panel.loc[fill, "d_hh_debt_15_21"] = (tc21 - tc15).reindex(panel.index)[fill]
panel.loc[fill & panel["hh_debt_gdp_2021"].notna(), "hh_debt_source"] = "bis_tc"

# --- BIS household DSR (partial) ------------------------------------------
dsr = pd.read_csv(os.path.join(RAW, "bis", "dsr_households_q.csv"))
dsr = dsr[dsr["BORROWERS_CTY"].isin(UNIVERSE)]
d21 = dsr[dsr["TIME_PERIOD"] == "2021-Q4"].set_index("BORROWERS_CTY")["OBS_VALUE"]
d23 = dsr[dsr["TIME_PERIOD"] == "2023-Q4"].set_index("BORROWERS_CTY")["OBS_VALUE"]
panel["dsr_2021q4"] = d21.reindex(panel.index)
panel["d_dsr_21q4_23q4"] = (d23 - d21).reindex(panel.index)

# --- Policy-rate shock (universal, euro members mapped to XM) --------------
cb = pd.read_csv(os.path.join(RAW, "bis", "cbpol_m.csv"))
cb = cb[["REF_AREA", "TIME_PERIOD", "OBS_VALUE"]].dropna()
cb_map = {i: ("XM" if i in EURO_HR else i) for i in UNIVERSE}
rows = {}
for iso, area in cb_map.items():
    g = cb[cb["REF_AREA"] == area].set_index("TIME_PERIOD")["OBS_VALUE"]
    if "2021-12" not in g.index:
        continue
    base = g["2021-12"]
    win = g[(g.index >= "2022-01") & (g.index <= "2023-12")]
    if len(win):
        rows[iso] = {"policy_2021m12": base,
                     "policy_peak_22_23": win.max(),
                     "d_policy_pp": win.max() - base,
                     "policy_area": area}
pol = pd.DataFrame(rows).T
panel = panel.join(pol)

# --- MIR outstanding mortgage rate change (euro area) ----------------------
mir = pd.read_csv(os.path.join(RAW, "ecb", "mir_hh_house_outstanding.csv"))
mir = mir[["REF_AREA", "TIME_PERIOD", "OBS_VALUE"]]
m21 = mir[mir["TIME_PERIOD"] == "2021-12"].set_index("REF_AREA")["OBS_VALUE"]
m23 = mir[mir["TIME_PERIOD"] == "2023-12"].set_index("REF_AREA")["OBS_VALUE"]
panel["mir_out_2021m12"] = m21.reindex(panel.index)
panel["d_mir_out_2112_2312"] = (m23 - m21).reindex(panel.index)

panel = panel.round(4)
panel.to_csv(os.path.join(PROC, "analysis_panel.csv"))

cov = {c: int(panel[c].notna().sum()) for c in
       ["d_share_pp", "d_silc_pp", "boom_hpi_15_21", "d_hh_debt_15_21",
        "dsr_2021q4", "d_policy_pp", "d_mir_out_2112_2312", "hpi_21_24",
        "d_pre_pp"]}
eba_n = panel["d_share_pp"].notna()
print("analysis panel:", len(panel), "countries;",
      int(panel['warned'].sum()), "warned")
print("coverage:", json.dumps(cov))
print("EBA outcome sample:", int(eba_n.sum()),
      f"({int((panel['warned'] & eba_n).sum())} warned, "
      f"{int((~panel['warned'] & eba_n).sum())} controls)")
print("hh debt fill via BIS:", sorted(panel.index[panel['hh_debt_source'] == 'bis_tc']))
missing_hd = sorted(panel.index[panel['hh_debt_gdp_2021'].isna()])
print("hh debt missing:", missing_hd)
print("policy-rate coverage:", int(panel['d_policy_pp'].notna().sum()),
      "| DSR coverage:", int(panel['dsr_2021q4'].notna().sum()),
      "| MIR coverage:", int(panel['d_mir_out_2112_2312'].notna().sum()))

meta = {
    "paper": "UK38", "gate": "G2-panel", "n_countries": len(panel),
    "columns": {
        "d_share_pp": "EBA IRB RRE defaulted-share change 2021Q4-2025Q2, pp",
        "d_pre_pp": "same series pre-window change 2020Q1-2021Q4, pp",
        "d_silc_pp": "EU-SILC mortgage/rent arrears change 2021-2025, pp",
        "boom_hpi_15_21": "HPI growth 2015-2021, pct (boom conditioner)",
        "hpi_21_24": "HPI change 2021-2024, pct (price-path conditioner)",
        "d_hh_debt_15_21": "household debt-to-GDP change 2015-2021, pp "
                           "(tipspd22, BIS WS_TC fill for GB and NO)",
        "dsr_2021q4": "BIS household DSR level 2021Q4 (partial coverage)",
        "d_policy_pp": "policy-rate rise 2021m12 to 2022-2023 peak, pp "
                       "(euro members incl HR mapped to XM)",
        "d_mir_out_2112_2312": "outstanding-amount mortgage rate change "
                               "2021m12-2023m12, pp (euro area only)",
    },
    "coverage": cov,
    "hh_debt_bis_fill": sorted(panel.index[panel['hh_debt_source'] == 'bis_tc']),
    "hh_debt_missing": missing_hd,
}
with open(os.path.join(RESULTS, "panel.json"), "w") as f:
    json.dump(meta, f, indent=2)
print("wrote data/processed/analysis_panel.csv and results/panel.json")
