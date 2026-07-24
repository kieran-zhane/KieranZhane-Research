# UK33 G1 step 3: backward-priced-rigidity exposure for all six regimes on a
# single EUR/MWh scale. SEED=0.
#
# Exposure = December 2021 monthly day-ahead spot minus the trailing mean over
# the regime's revenue reset lag (regime coding from Stage-0, on disk).
# CZ/DE/ES/FR/NL from the Ember monthly wholesale CSV (EUR/MWh); GB from the
# owned UK-2 Ofgem monthly electricity day-ahead series (GBP/MWh), converted
# month by month at the ECB reference rate (EXR.M.GBP.EUR.SP00.A, on disk).

import json
from pathlib import Path

import numpy as np
import pandas as pd

np.random.seed(0)

WS = Path(__file__).resolve().parents[1]
RAW = WS / "data" / "raw"
PROC = WS / "data" / "processed"
RES = WS / "results"
UK2 = WS.parent / "UK02-supplier-failure"

print("=" * 78)
print("UK33 G1: exposure on a single EUR/MWh scale (six regimes)")
print("=" * 78)

regimes = pd.read_csv(PROC / "regime_coding.csv").set_index("jurisdiction")
print("Regime coding (Stage-0, on disk):")
print(regimes["reset_lag_months"].to_string())

emb = pd.read_csv(RAW / "ember_european_wholesale_monthly.csv")
emb.columns = ["country", "iso3", "date", "price"]
emb["date"] = pd.to_datetime(emb["date"])

fx = pd.read_csv(RAW / "ecb_gbp_eur_monthly.csv")
fx = fx[["TIME_PERIOD", "OBS_VALUE"]].rename(
    columns={"TIME_PERIOD": "month", "OBS_VALUE": "gbp_per_eur"})
fx["month"] = pd.to_datetime(fx["month"])
fx = fx.set_index("month")["gbp_per_eur"].astype(float)
print(f"\nECB GBP/EUR monthly reference rate on disk: {len(fx)} months, "
      f"Dec 2021 = {fx.loc['2021-12-01']:.4f} GBP per EUR")

gb = pd.read_csv(UK2 / "data" / "processed" / "wholesale_monthly.csv")
gb["month"] = pd.to_datetime(gb["month"])
gb = gb.set_index("month")
gb_eur = (gb["elec_gbp_mwh"] / fx).dropna()
print(f"GB electricity day-ahead (owned Ofgem series) converted to EUR/MWh: "
      f"{len(gb_eur)} overlapping months, Dec 2021 = "
      f"{gb_eur.loc['2021-12-01']:.2f} EUR/MWh "
      f"(GBP {gb.loc['2021-12-01', 'elec_gbp_mwh']:.2f})")

DEC = pd.Timestamp("2021-12-01")
rows = []
for iso, jur in [("CZE", "CZ"), ("DEU", "DE"), ("ESP", "ES"), ("FRA", "FR"),
                 ("NLD", "NL")]:
    s = emb[emb["iso3"] == iso].set_index("date")["price"].sort_index()
    lag = int(regimes.loc[jur, "reset_lag_months"])
    lag_eff = max(lag, 1)
    dec = float(s.loc[DEC])
    trail = float(s.loc["2020-12-01":"2021-11-01"].tail(lag_eff).mean())
    trail12 = float(s.loc["2020-12-01":"2021-11-01"].mean())
    rows.append(dict(jurisdiction=jur, spot_dec2021_eur=round(dec, 2),
                     reset_lag_months=lag,
                     trailing_mean_over_lag=round(trail, 2),
                     momentum_gap_lag=round(dec - trail, 2),
                     momentum_gap_12m=round(dec - trail12, 2),
                     price_source="Ember monthly EUR/MWh"))

lag_gb = int(regimes.loc["GB", "reset_lag_months"])
dec_gb = float(gb_eur.loc[DEC])
trail_gb = float(gb_eur.loc["2020-12-01":"2021-11-01"].tail(max(lag_gb, 1))
                 .mean())
trail12_gb = float(gb_eur.loc["2020-12-01":"2021-11-01"].mean())
rows.append(dict(jurisdiction="GB", spot_dec2021_eur=round(dec_gb, 2),
                 reset_lag_months=lag_gb,
                 trailing_mean_over_lag=round(trail_gb, 2),
                 momentum_gap_lag=round(dec_gb - trail_gb, 2),
                 momentum_gap_12m=round(dec_gb - trail12_gb, 2),
                 price_source="UK-2 Ofgem GBP/MWh via ECB monthly FX"))

exp = pd.DataFrame(rows).sort_values("momentum_gap_lag", ascending=False)
exp.to_csv(PROC / "exposure_g1.csv", index=False)
print("\nExposure (EUR/MWh), December 2021 spot vs trailing mean over each "
      "regime's reset lag:")
print(exp.to_string(index=False))
print(f"\nWritten: {PROC / 'exposure_g1.csv'}")

with open(RES / "g1_exposure.json", "w") as f:
    json.dump({"run_date": "2026-07-24",
               "exposure": exp.to_dict("records")}, f, indent=2)
print(f"Written: {RES / 'g1_exposure.json'}")
