"""UK-40 G1 step 3: build the tract-level policy-claim cell panels from the pull.

Constructions (all deterministic, SEED=0, no sampling):
  - Regime: rateMethod 'RE' (v3 RR2.0 marker) = RR2.0; documented legacy codes
    (1-9, A-W except I) = legacy; 'I' (Incomplete Data Provisional, RR2-era) and
    nulls are dropped and counted.
  - Geography: tract = censusGeoid[:11]; block group = censusGeoid (12 chars).
  - Zone groups from ratedFloodZone: V* coastal high hazard; A* other SFHA;
    X/B/C non-SFHA; else/missing O. Era from originalConstructionDate:
    pre-1975, 1975-1999, 2000 on, unknown.
  - Exposure: contract-level day-count of [effective, min(termination,
    cancellation)) inside each scoring window, in years. Earned premium =
    premium times the insured-term fraction falling inside the window.
  - W1 head-to-head window = calendar 2022 (losses and exposure), the window in
    which both regimes are at scale; the policy book is the effective-2021 and
    effective-2022 cohorts, which contain every contract on risk in 2022 given
    one-year terms (three-year policyTermIndicator counted as a diagnostic).
    W1x sensitivity = 2022-01-01 to 2023-04-01 on the same book (denominator
    truncated for 2023-effective entrants; reported as a sensitivity only).
  - Calibration leg (core states FL, NC, SC): per loss year Y in 2022-2025,
    book = cohorts effective Y-1 and Y, exposure and earned premium inside
    calendar Y, claims of loss year Y.

Outputs: data/processed/g1/panel_w1.parquet (tract x regime cells),
panel_w1_sub.parquet (x zonegroup x era subcells), panel_w1_bg.parquet
(block-group robustness), panel_year.parquet (calibration leg),
strata_w1.parquet (policy-level stratum aggregates for the selection attack),
monthly_validity.parquet (in-force regime exposure share vs claims-side regime
share by month), and results/g1_panel.json (diagnostics).
"""

import json
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
WS = Path(__file__).resolve().parents[1]
PROC = WS / "data" / "processed" / "g1"
RESULTS = WS / "results"

RR2 = "RE"
LEGACY = set("123456789") | set("ABEFGPQRSTW")
CORE = ["FL", "NC", "SC"]

POL_COLS = ["propertyState", "censusGeoid", "rateMethod",
            "totalInsurancePremiumOfThePolicy", "policyEffectiveDate",
            "policyTerminationDate", "cancellationDateOfFloodPolicy",
            "totalBuildingInsuranceCoverage", "totalContentsInsuranceCoverage",
            "ratedFloodZone", "occupancyType", "originalConstructionDate",
            "policyCount", "policyTermIndicator"]
CLM_COLS = ["state", "censusGeoid", "rateMethod", "dateOfLoss", "yearOfLoss",
            "amountPaidOnBuildingClaim", "amountPaidOnContentsClaim", "floodEvent",
            "ratedFloodZone", "occupancyType", "originalConstructionDate",
            "totalBuildingInsuranceCoverage", "totalContentsInsuranceCoverage",
            "policyCount"]

sample = json.loads((RESULTS / "g1_sample.json").read_text())
# only states that actually have at least one policy parquet on disk
STATES = [st for st in sample["core"] + sample["extras"]
          if list(PROC.glob(f"pol_{st}_*.parquet"))]

W1A, W1B = pd.Timestamp("2022-01-01"), pd.Timestamp("2023-01-01")
W1XB = pd.Timestamp("2023-04-01")

out = {"seed": SEED, "states": STATES, "diagnostics": {}}


def zonegroup(z):
    z = z.fillna("O").astype(str).str.upper()
    return np.select([z.str.startswith("V").to_numpy(bool),
                      z.str.startswith("A").to_numpy(bool),
                      z.str.startswith(("X", "B", "C")).to_numpy(bool)],
                     ["V", "A", "X"], default="O")


def era(dates):
    y = pd.to_datetime(dates, errors="coerce", utc=True).dt.year
    yv = np.asarray(pd.to_numeric(y, errors="coerce"), dtype="float64")
    return np.select([yv < 1975, yv < 2000, yv >= 2000],
                     ["pre75", "c7599", "c2000"], default="unk")


def overlap_years(eff, end, a, b):
    lo = eff.clip(lower=a)
    hi = end.clip(upper=b)
    return ((hi - lo).dt.days.clip(lower=0)) / 365.25


def read_state(st, kind):
    """Concatenate the per-(state, phase) parquet files (HH, CAL) for a state.
    Skips any file still being written by a concurrent pull (a fresh
    ParquetWriter target has no footer yet). Returns an empty frame if none."""
    cols = POL_COLS if kind == "pol" else CLM_COLS
    parts = []
    for p in sorted(PROC.glob(f"{kind}_{st}_*.parquet")):
        try:
            df = pd.read_parquet(p)
        except Exception:  # noqa: BLE001 - in-progress/partial parquet: skip
            print(f"    (skip in-progress {p.name})")
            continue
        if len(df):
            parts.append(df)
    return pd.concat(parts, ignore_index=True) if parts else pd.DataFrame(columns=cols)


def prep_policies(st):
    df = read_state(st, "pol")
    n0 = len(df)
    rm_raw = df["rateMethod"].astype("string")
    n_rm_null = int(rm_raw.isna().sum())
    rm = rm_raw.fillna("")  # NA -> "" so masks are plain bool (pandas 3 nullable)
    n_icode = int((rm == "I").sum())
    is_rr2 = (rm == RR2).to_numpy(bool)
    is_leg = rm.isin(list(LEGACY)).to_numpy(bool)
    df["regime"] = np.where(is_rr2, "RR2", np.where(is_leg, "legacy", "drop"))
    df["premium"] = pd.to_numeric(df["totalInsurancePremiumOfThePolicy"],
                                  errors="coerce")
    cov = (pd.to_numeric(df["totalBuildingInsuranceCoverage"], errors="coerce")
           .fillna(0)
           + pd.to_numeric(df["totalContentsInsuranceCoverage"], errors="coerce")
           .fillna(0))
    df["cov"] = cov
    geo = df["censusGeoid"].astype("string")
    n_geo_null = int(geo.isna().sum())
    df["tract"] = geo.str[:11]
    df["bg"] = geo
    df["zg"] = zonegroup(df["ratedFloodZone"].astype("string"))
    df["era"] = era(df["originalConstructionDate"])
    eff = pd.to_datetime(df["policyEffectiveDate"], errors="coerce", utc=True
                         ).dt.tz_localize(None)
    term = pd.to_datetime(df["policyTerminationDate"], errors="coerce", utc=True
                          ).dt.tz_localize(None)
    canc = pd.to_datetime(df["cancellationDateOfFloodPolicy"], errors="coerce",
                          utc=True).dt.tz_localize(None)
    term = term.fillna(eff + pd.Timedelta(days=365))
    end = term.where(~(canc.notna() & (canc > eff) & (canc < term)), canc)
    df["eff"], df["end"] = eff, end
    n_3yr = int((df["policyTermIndicator"].astype("string").fillna("") == "3").sum())
    # residual legacy codes on 2023+ effectives (STAGE0 G1 item: what are the
    # 3,919 to 13,768 national residual legacy policies per year)
    late = rm[((eff >= pd.Timestamp("2023-01-01")).to_numpy(bool))
              & (rm != RR2).to_numpy(bool)]
    late_codes = {str(k): int(v) for k, v in
                  late.value_counts(dropna=False).head(8).items()}
    keep = ((df["regime"] != "drop") & (df["premium"] > 0) & (df["cov"] > 0)
            & df["tract"].notna() & eff.notna() & end.notna() & (end > eff))
    dropped = int(n0 - keep.sum())
    df = df[keep].copy()
    df["prem_rate"] = df["premium"] / df["cov"]
    df["state"] = df["propertyState"].astype("category")
    df = df[["state", "regime", "premium", "cov", "prem_rate", "tract", "bg",
             "zg", "era", "eff", "end"]]
    for c in ("regime", "zg", "era"):
        df[c] = df[c].astype("category")
    diag = {"rows": n0, "kept": int(len(df)), "dropped": dropped,
            "icode": n_icode, "rateMethod_null": n_rm_null,
            "censusGeoid_null": n_geo_null, "term3yr": n_3yr,
            "residual_legacy_codes_2023plus": late_codes}
    return df, diag


def prep_claims(st):
    df = read_state(st, "clm")
    n0 = len(df)
    rm_raw = df["rateMethod"].astype("string")
    n_rm_null = int(rm_raw.isna().sum())
    rm = rm_raw.fillna("")
    is_rr2 = (rm == RR2).to_numpy(bool)
    is_leg = rm.isin(list(LEGACY)).to_numpy(bool)
    df["regime"] = np.where(is_rr2, "RR2", np.where(is_leg, "legacy", "drop"))
    geo = df["censusGeoid"].astype("string")
    df["tract"] = geo.str[:11]
    df["bg"] = geo
    df["zg"] = zonegroup(df["ratedFloodZone"].astype("string"))
    df["era"] = era(df["originalConstructionDate"])
    df["paid"] = (pd.to_numeric(df["amountPaidOnBuildingClaim"], errors="coerce")
                  .fillna(0)
                  + pd.to_numeric(df["amountPaidOnContentsClaim"], errors="coerce")
                  .fillna(0))
    df["dol"] = pd.to_datetime(df["dateOfLoss"], errors="coerce", utc=True
                               ).dt.tz_localize(None)
    df["yol"] = pd.to_numeric(df["yearOfLoss"], errors="coerce")
    fe = df["floodEvent"].astype("string")
    df["event"] = fe
    df["named"] = fe.notna()
    df["is_ian"] = fe.str.contains("Ian", na=False)
    df = df.rename(columns={"state": "state_raw"})
    df["state"] = df["state_raw"].astype("category")
    df = df[["state", "regime", "tract", "bg", "zg", "era", "paid", "dol",
             "yol", "event", "named", "is_ian"]]
    diag = {"rows": n0, "rateMethod_null": n_rm_null,
            "regime_drop": int((df["regime"] == "drop").sum()),
            "paid_zero_share": round(float((df["paid"] <= 0).mean()), 4)}
    return df, diag


def cell_agg(pol, keys, wa, wb, tag):
    """Aggregate a policy book to cells over window [wa, wb)."""
    p = pol.copy()
    p["expo"] = overlap_years(p["eff"], p["end"], wa, wb)
    p = p[p["expo"] > 0]
    term_years = ((p["end"] - p["eff"]).dt.days.clip(lower=1)) / 365.25
    p["earned"] = p["premium"] * (p["expo"] / term_years)
    p["rate_x_expo"] = p["prem_rate"] * p["expo"]
    g = (p.groupby(keys, observed=True)
         .agg(n_pol=("premium", "size"), expo=("expo", "sum"),
              earned=("earned", "sum"), rate_x_expo=("rate_x_expo", "sum"),
              premium=("premium", "sum"), cov=("cov", "sum"))
         .reset_index())
    g["score"] = g["rate_x_expo"] / g["expo"]
    g["window"] = tag
    return g


def claim_agg(clm, keys, mask, prefix):
    c = clm[mask]
    g = (c.groupby(keys, observed=True)
         .agg(**{f"{prefix}_n": ("paid", "size"),
                 f"{prefix}_paid": ("paid", "sum")})
         .reset_index())
    return g


print("=" * 78)
print("UK-40 G1 STEP 3  -  cell panel build")
print("=" * 78)

pol_all, clm_all = [], []
for st in STATES:
    pdf, pdiag = prep_policies(st)
    cdf, cdiag = prep_claims(st)
    out["diagnostics"][st] = {"policies": pdiag, "claims": cdiag}
    pol_all.append(pdf)
    clm_all.append(cdf)
    print(f"  {st}: policies kept {pdiag['kept']:,}/{pdiag['rows']:,} "
          f"(I-code {pdiag['icode']:,}, geoid null {pdiag['censusGeoid_null']:,}, "
          f"3yr {pdiag['term3yr']:,}); claims {cdiag['rows']:,} "
          f"(rateMethod null {cdiag['rateMethod_null']:,})")

pol = pd.concat(pol_all, ignore_index=True)
clm = pd.concat(clm_all, ignore_index=True)
del pol_all, clm_all

# ------------------------------------------------- W1 book and claims
book_w1 = pol[(pol["eff"] >= pd.Timestamp("2021-01-01"))
              & (pol["eff"] < pd.Timestamp("2023-01-01"))]
clm_w1 = clm[(clm["dol"] >= W1A) & (clm["dol"] < W1B) & (clm["regime"] != "drop")]
clm_w1x = clm[(clm["dol"] >= W1A) & (clm["dol"] < W1XB) & (clm["regime"] != "drop")]
print(f"\n  W1 book: {len(book_w1):,} contracts "
      f"(RR2 {(book_w1['regime'] == 'RR2').sum():,}, "
      f"legacy {(book_w1['regime'] == 'legacy').sum():,})")
print(f"  W1 claims (2022 losses, regimed): {len(clm_w1):,}; "
      f"W1x (to 2023-03): {len(clm_w1x):,}")

# join diagnostic: share of W1 claims whose keys exist on the policy side,
# at tract, tract x regime cell and subcell granularity, and by regime
pol_tracts = set(book_w1["tract"].dropna().unique())
share_tract = float(clm_w1["tract"].isin(pol_tracts).mean())


def key_share(claims, book, keys):
    bidx = set(map(tuple, book[keys].astype(str).itertuples(index=False)))
    ck = list(map(tuple, claims[keys].astype(str).itertuples(index=False)))
    return float(np.mean([k in bidx for k in ck]))


share_cell = key_share(clm_w1, book_w1, ["tract", "regime"])
share_sub = key_share(clm_w1, book_w1, ["tract", "regime", "zg", "era"])
share_cell_by_regime = {
    r: key_share(clm_w1[clm_w1["regime"] == r], book_w1, ["tract", "regime"])
    for r in ("RR2", "legacy")}
share_sub_by_regime = {
    r: key_share(clm_w1[clm_w1["regime"] == r], book_w1,
                 ["tract", "regime", "zg", "era"])
    for r in ("RR2", "legacy")}
out["diagnostics"]["join_w1"] = {
    "claims": int(len(clm_w1)),
    "claim_tract_in_policy_tracts": round(share_tract, 4),
    "claim_cell_in_policy_cells": round(share_cell, 4),
    "claim_subcell_in_policy_subcells": round(share_sub, 4),
    "cell_by_regime": {k: round(v, 4) for k, v in share_cell_by_regime.items()},
    "subcell_by_regime": {k: round(v, 4) for k, v in share_sub_by_regime.items()}}
print(f"  join: {share_tract:.1%} of W1 claim tracts in policy tract set; "
      f"{share_cell:.1%} in an existing tract x regime cell "
      f"(RR2 {share_cell_by_regime['RR2']:.1%} / "
      f"legacy {share_cell_by_regime['legacy']:.1%}); "
      f"{share_sub:.1%} in an existing subcell "
      f"(RR2 {share_sub_by_regime['RR2']:.1%} / "
      f"legacy {share_sub_by_regime['legacy']:.1%})")

# ------------------------------------------------- panels
KEY = ["state", "tract", "regime"]
KEYS = ["state", "tract", "regime", "zg", "era"]
KEYB = ["state", "bg", "regime"]

for keys, cname, pname in [(KEY, "panel_w1", "w1"),
                           (KEYS, "panel_w1_sub", "w1"),
                           (KEYB, "panel_w1_bg", "w1")]:
    cells = cell_agg(book_w1, keys, W1A, W1B, pname)
    for mask, pref in [(np.ones(len(clm_w1), bool), "clm"),
                       ((~clm_w1["is_ian"]).to_numpy(), "clm_noian"),
                       ((~clm_w1["named"]).to_numpy(), "clm_nonamed")]:
        cells = cells.merge(claim_agg(clm_w1, keys, mask, pref),
                            on=keys, how="left")
    # W1x sensitivity counts on the same cells
    cells = cells.merge(claim_agg(clm_w1x, keys, np.ones(len(clm_w1x), bool),
                                  "clmx"), on=keys, how="left")
    for c in cells.columns:
        if c.startswith("clm"):
            cells[c] = cells[c].fillna(0)
    cells.to_parquet(PROC / f"{cname}.parquet", index=False)
    print(f"  {cname}: {len(cells):,} cells "
          f"({int(cells[cells.regime == 'legacy'].shape[0]):,} legacy)")

# W1x exposure variant of the tract panel (same book, longer window)
cells_x = cell_agg(book_w1, KEY, W1A, W1XB, "w1x")
cells_x = cells_x.merge(claim_agg(clm_w1x, KEY,
                                  np.ones(len(clm_w1x), bool), "clm"),
                        on=KEY, how="left")
cells_x["clm_n"] = cells_x["clm_n"].fillna(0)
cells_x["clm_paid"] = cells_x["clm_paid"].fillna(0)
cells_x.to_parquet(PROC / "panel_w1x.parquet", index=False)

# ------------------------------------------------- selection strata (attack 1)
b = book_w1.copy()
b["expo"] = overlap_years(b["eff"], b["end"], W1A, W1B)
b = b[b["expo"] > 0]
strata = (b.groupby(["state", "zg", "era", "regime"], observed=True)
          .agg(n_pol=("premium", "size"), expo=("expo", "sum"),
               premium=("premium", "sum"), cov=("cov", "sum"),
               mean_rate=("prem_rate", "mean"))
          .reset_index())
strata.to_parquet(PROC / "strata_w1.parquet", index=False)

# ------------------------------------------------- monthly validity diagnostic
months = pd.date_range("2022-01-01", "2023-06-01", freq="MS")
rows = []
for m0 in months:
    m1 = m0 + pd.offsets.MonthBegin(1)
    expo = overlap_years(pol["eff"], pol["end"], m0, m1)
    sel = expo > 0
    e_rr2 = float(expo[sel & (pol["regime"] == "RR2")].sum())
    e_leg = float(expo[sel & (pol["regime"] == "legacy")].sum())
    cm = clm[(clm["dol"] >= m0) & (clm["dol"] < m1)]
    c_rr2 = int((cm["regime"] == "RR2").sum())
    c_leg = int((cm["regime"] == "legacy").sum())
    rows.append({"month": str(m0)[:7], "expo_rr2": e_rr2, "expo_leg": e_leg,
                 "expo_rr2_share": e_rr2 / max(e_rr2 + e_leg, 1e-9),
                 "clm_rr2": c_rr2, "clm_leg": c_leg,
                 "clm_rr2_share": c_rr2 / max(c_rr2 + c_leg, 1)})
mv = pd.DataFrame(rows)
mv.to_parquet(PROC / "monthly_validity.parquet", index=False)
print("\n  monthly in-force RR2 exposure share vs claims-side RR2 share:")
print(mv[["month", "expo_rr2_share", "clm_rr2_share", "clm_rr2", "clm_leg"]]
      .to_string(index=False))
out["monthly_validity"] = mv.to_dict("records")

# NOTE: the monthly exposure uses the pulled cohorts only (2021-2025 core,
# 2021-2022 extras), so 2023 tail months understate RR2 exposure for extras;
# the 2022 months are complete for all six states.

# ------------------------------------------------- calibration leg (core states)
year_panels = []
for y in range(2022, 2026):
    ya, yb = pd.Timestamp(f"{y}-01-01"), pd.Timestamp(f"{y + 1}-01-01")
    book = pol[(pol["state"].isin(CORE))
               & (pol["eff"] >= pd.Timestamp(f"{y - 1}-01-01"))
               & (pol["eff"] < yb)]
    cells = cell_agg(book, KEY, ya, yb, f"y{y}")
    cy = clm[(clm["state"].isin(CORE)) & (clm["yol"] == y)
             & (clm["regime"] != "drop")]
    for mask, pref in [(np.ones(len(cy), bool), "clm"),
                       ((~cy["named"]).to_numpy(), "clm_nonamed")]:
        cells = cells.merge(claim_agg(cy, KEY, mask, pref), on=KEY, how="left")
    for c in cells.columns:
        if c.startswith("clm"):
            cells[c] = cells[c].fillna(0)
    cells["yol"] = y
    year_panels.append(cells)
    print(f"  calibration leg {y}: {len(cells):,} cells, "
          f"{int(cells['clm_n'].sum()):,} claims attached")
pd.concat(year_panels, ignore_index=True).to_parquet(
    PROC / "panel_year.parquet", index=False)

# event census in core-state claims (for leave-one-event-out)
ev = (clm[clm["state"].isin(CORE)].groupby(["yol", "event"], dropna=False,
                                           observed=True)
      .size().reset_index(name="n").sort_values("n", ascending=False))
out["top_events_core"] = (ev.head(15)
                          .assign(event=lambda d: d["event"].astype(str))
                          .to_dict("records"))

with open(RESULTS / "g1_panel.json", "w") as f:
    json.dump(out, f, indent=2, default=str)
print("\nresults/g1_panel.json written; panels under data/processed/g1/")
