"""
UK-8 — step 2: clean raw data into analysis-ready tables in data/processed/.

Outputs
-------
data/processed/insolvency_section_quarter.csv
    England & Wales company insolvencies by SIC 2007 section x quarter,
    2016Q1-2026Q1, from Insolvency Service record-level data.
    Columns: quarter, section, section_name, n_official, n_all.
    n_official follows the Insolvency Service's recommended count
    definition (record_level/README.txt): exclude bulk cases,
    'Administration to CVL' (double-counted companies) and 'Moratorium'.
    n_all is the broader all-records definition (kept as a robustness
    variant; Rev 2, post-audit).
data/processed/insolvency_cbes_sector_quarter.csv
    Same, but aggregated to the 7 CBES Chart 4.4 sectors (2-digit SIC
    mapping) plus 'rest of economy'; also n_cvl / n_compulsory splits
    (official definition) for composition robustness.
data/processed/cbes_chart44_sectoral.csv
    CBES sectoral projections digitised from Chart 4.4 (p. 43 of the
    results PDF) by colour-segmentation of the rendered page, calibrated
    on the axis gridlines. Values are percentage-point changes in the
    cumulative 30-year impairment rate vs year 0, by scenario.
data/processed/energy_intensity_section.csv
    ONS energy intensity (reallocated, TJ per GBP million GVA) by SIC
    section, 2019 value and 2018-19 mean.
data/processed/qep_prices_quarterly.csv
    DESNZ QEP 3.4.1 quarterly non-domestic gas & electricity average
    prices (pence per kWh, excl CCL), 2004Q1-2026Q1.
"""
import os

import numpy as np
import pandas as pd
import pypdfium2 as pdfium

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
RAW = os.path.join(ROOT, "data", "raw")
PROC = os.path.join(ROOT, "data", "processed")
os.makedirs(PROC, exist_ok=True)

SECTION_NAMES = {
    "A": "Agriculture, forestry and fishing",
    "B": "Mining and quarrying",
    "C": "Manufacturing",
    "D": "Electricity, gas, steam and air conditioning supply",
    "E": "Water supply; sewerage and waste management",
    "F": "Construction",
    "G": "Wholesale and retail trade; repair of vehicles",
    "H": "Transportation and storage",
    "I": "Accommodation and food service activities",
    "J": "Information and communication",
    "K": "Financial and insurance activities",
    "L": "Real estate activities",
    "M": "Professional, scientific and technical activities",
    "N": "Administrative and support service activities",
    "O": "Public administration and defence",
    "P": "Education",
    "Q": "Human health and social work activities",
    "R": "Arts, entertainment and recreation",
    "S": "Other service activities",
    "T": "Households as employers",
    "U": "Extraterritorial organisations",
    "V": "Industry not captured",
}


# ---------------------------------------------------------------- insolvency
def clean_insolvency() -> None:
    df = pd.read_csv(
        os.path.join(RAW, "record_level", "record-level-data.csv"),
        encoding="latin-1", low_memory=False,
    )
    df = df[df["register_location"] == "England/Wales"].copy()
    df["quarter"] = pd.PeriodIndex(df["month_registered"], freq="Q").astype(str)
    df["section"] = df["sic07_1_digit"].fillna("V")
    df["bulk"] = df["is_bulk"].eq("Y")
    # Insolvency Service recommended count definition (record_level/README.txt):
    # non-bulk, excluding 'Administration to CVL' (companies counted twice)
    # and 'Moratorium' (not an insolvency entry event in published Table 1b/1c)
    df["official"] = (~df["bulk"]
                      & ~df["case_type"].isin(["Administration to CVL",
                                               "Moratorium"]))
    # drop the incomplete 2026Q2 (data run only to May 2026)
    df = df[df["quarter"] <= "2026Q1"]

    g = (df.groupby(["quarter", "section"])
           .agg(n_official=("official", "sum"),
                n_all=("company_number", "size"))
           .reset_index())
    # complete panel (fill zero quarters)
    quarters = sorted(df["quarter"].unique())
    sections = sorted(df["section"].unique())
    full = pd.MultiIndex.from_product([quarters, sections],
                                      names=["quarter", "section"]).to_frame(index=False)
    g = full.merge(g, how="left").fillna({"n_all": 0, "n_official": 0})
    g[["n_all", "n_official"]] = g[["n_all", "n_official"]].astype(int)
    g["section_name"] = g["section"].map(SECTION_NAMES)
    g.to_csv(os.path.join(PROC, "insolvency_section_quarter.csv"), index=False)
    print(f"insolvency_section_quarter.csv: {len(g)} rows "
          f"({len(quarters)} quarters x {len(sections)} sections), "
          f"{g['n_official'].sum():,} official / {g['n_all'].sum():,} all "
          f"E&W insolvencies")

    # ---- CBES Chart 4.4 sector mapping via 2-digit SIC -------------------
    div = pd.to_numeric(df["sic07_2_digit"], errors="coerce")

    def cbes_sector(d):
        if pd.isna(d):
            return "Unknown"
        d = int(d)
        if d == 19:
            return "Manufacturing (coke and petrol)"
        if d == 35:
            return "Gas, steam, electricity and AC supply"
        if 5 <= d <= 9:
            return "Petrol and gas extraction, mining and quarrying"
        if d in (10, 11, 12):
            return "Manufacturing (food)"
        if 13 <= d <= 33:
            return "Manufacturing (other)"
        if d == 1:
            return "Crop and animal production"
        if d in (2, 3):
            return "Forestry and fishing"
        return "Rest of economy"

    df["cbes_sector"] = div.map(cbes_sector)
    df["cvl_official"] = (df["official"]
                          & df["case_type"].eq("Creditors Voluntary Liquidation"))
    df["comp_official"] = (df["official"]
                           & df["case_type"].eq("Compulsory Liquidation"))
    c = (df.groupby(["quarter", "cbes_sector"])
           .agg(n_official=("official", "sum"),
                n_all=("company_number", "size"),
                n_cvl=("cvl_official", "sum"),
                n_compulsory=("comp_official", "sum"))
           .reset_index())
    sectors = sorted(df["cbes_sector"].unique())
    full = pd.MultiIndex.from_product([sorted(df["quarter"].unique()), sectors],
                                      names=["quarter", "cbes_sector"]).to_frame(index=False)
    intcols = ["n_official", "n_all", "n_cvl", "n_compulsory"]
    c = full.merge(c, how="left").fillna({k: 0 for k in intcols})
    c[intcols] = c[intcols].astype(int)
    c.to_csv(os.path.join(PROC, "insolvency_cbes_sector_quarter.csv"), index=False)
    print(f"insolvency_cbes_sector_quarter.csv: {len(c)} rows, "
          f"sectors: {sectors}")


# ------------------------------------------------------------- CBES chart 4.4
CBES_SECTOR_ORDER = [
    # (chart label, sector share of bank loan books end-2020 (%), SIC map)
    ("Manufacturing (coke and petrol)", 0.43, "C19"),
    ("Gas, steam, electricity and AC supply", 2.25, "D35"),
    ("Petrol and gas extraction, mining and quarrying", 1.94, "B05-09"),
    ("Manufacturing (other)", 6.90, "C13-33 excl 19"),
    ("Manufacturing (food)", 1.25, "C10-12"),
    ("Crop and animal production", 1.12, "A01"),
    ("Forestry and fishing", 0.04, "A02-03"),
]


def digitise_cbes_chart44() -> None:
    """Measure Chart 4.4 bar heights (p. 43 of the CBES results PDF).

    The chart is published as a graphic only (no data annex exists).  We
    render the page at 4x scale, segment the three scenario colours, and
    convert bar-top pixel rows to percentage points using a least-squares
    calibration on the horizontal gridlines (0, 5, 15, 25 pp detected in a
    bar-free strip of the plot area).
    """
    pdf = pdfium.PdfDocument(os.path.join(RAW, "boe_cbes_2021_results_may2022.pdf"))
    page = pdf[42]  # page 43, 0-indexed
    img = np.array(page.render(scale=4.0).to_pil().convert("RGB")).astype(int)

    # -- calibration: gridlines in a bar-free strip (x 300-420) ------------
    strip = img[1100:1900, 300:420]
    bg = np.median(strip.reshape(-1, 3), axis=0)
    diff = np.abs(strip - bg).sum(axis=2)
    rowmean = diff.mean(axis=1)
    cand = np.where(rowmean > rowmean.mean() + 2 * rowmean.std())[0] + 1100
    groups: list[list[int]] = []
    for y in cand:
        if groups and y - groups[-1][-1] <= 4:
            groups[-1].append(y)
        else:
            groups.append([y])
    centers = np.array([np.mean(g) for g in groups])
    # keep lines consistent with 5pp spacing from the solid baseline.
    # Rev 2 (post-audit): the axis tops out at 50 pp, so candidates whose
    # implied value exceeds 50 are scan-edge artefacts and must be dropped
    # (a spurious top-edge line previously entered the fit as "55 pp" and
    # tilted the scale by -2.1%); snap tolerance tightened 1.2 -> 0.8 px/pp.
    base = centers.max()                       # solid 0-pp axis (strongest, lowest)
    keep, vals = [], []
    for cy in centers:
        v = (base - cy) / 12.9  # approx px per pp, refined below
        snapped = round(v / 5) * 5
        if abs(v - snapped) < 0.8 and 0 <= snapped <= 50:
            keep.append(cy)
            vals.append(snapped)
    keep, vals = np.array(keep), np.array(vals, dtype=float)
    assert len(keep) >= 3, f"too few gridlines for calibration: {vals}"
    A = np.vstack([vals, np.ones_like(vals)]).T
    slope, intercept = np.linalg.lstsq(A, keep, rcond=None)[0]
    px_per_pp = -slope
    assert 12.0 < px_per_pp < 14.0, f"calibration off: {px_per_pp}"

    # -- bar measurement ----------------------------------------------------
    colors = {"early_action": (60, 215, 217),
              "late_action": (255, 115, 0),
              "no_additional_action": (157, 112, 254)}
    plot = img[1150:1846, 273:2107]
    series = {}
    for name, (r, g, b) in colors.items():
        mask = ((np.abs(plot[:, :, 0] - r) < 40)
                & (np.abs(plot[:, :, 1] - g) < 40)
                & (np.abs(plot[:, :, 2] - b) < 40))
        cols = np.where(mask.sum(axis=0) > 10)[0]
        bars, cur = [], [cols[0]]
        for x in cols[1:]:
            if x - cur[-1] <= 5:
                cur.append(x)
            else:
                bars.append(cur)
                cur = [x]
        bars.append(cur)
        assert len(bars) == 7, f"{name}: expected 7 bars, got {len(bars)}"
        heights = []
        for bc in bars:
            rows = np.where(mask[:, bc].any(axis=1))[0]
            top = rows.min() + 1150
            heights.append((intercept - top) / px_per_pp)
        series[name] = heights

    out = pd.DataFrame({
        "cbes_sector": [s for s, _, _ in CBES_SECTOR_ORDER],
        "sic_mapping": [m for _, _, m in CBES_SECTOR_ORDER],
        "exposure_share_pct": [e for _, e, _ in CBES_SECTOR_ORDER],
        "early_action_pp": np.round(series["early_action"], 2),
        "late_action_pp": np.round(series["late_action"], 2),
        "no_additional_action_pp": np.round(series["no_additional_action"], 2),
    })
    out.to_csv(os.path.join(PROC, "cbes_chart44_sectoral.csv"), index=False)
    print("cbes_chart44_sectoral.csv:")
    print(out.to_string(index=False))


# --------------------------------------------------------------- ONS intensity
def clean_energy_intensity() -> None:
    d = pd.read_excel(os.path.join(RAW, "ons_energy_intensity_by_industry.xlsx"),
                      sheet_name="Intensity TJ£m", header=None)
    codes = d.iloc[7, 1:21].tolist()          # sections A..T
    names = d.iloc[8, 1:21].tolist()
    years = d.iloc[9:44, 0].astype(int).tolist()
    block = d.iloc[9:44, 1:21]
    block.columns = codes
    block.index = years
    block = block.apply(pd.to_numeric, errors="coerce")
    out = pd.DataFrame({
        "section": codes,
        "section_name": names,
        "intensity_2019_tj_per_gbp_m": block.loc[2019].values,
        "intensity_2018_19_mean": block.loc[[2018, 2019]].mean().values,
    })
    out.to_csv(os.path.join(PROC, "energy_intensity_section.csv"), index=False)
    print(f"energy_intensity_section.csv: {len(out)} sections")


# ------------------------------------------------------------------ QEP prices
def clean_qep() -> None:
    d = pd.read_excel(os.path.join(RAW, "desnz_qep_341_nondomestic_fuel_prices.xlsx"),
                      sheet_name="3.4.1 (excl CCL)", header=7)
    d = d.dropna(subset=["Year", "Quarter"]).copy()
    qmap = {"1st": 1, "2nd": 2, "3rd": 3, "4th": 4}
    # strip revision markers like '2024r'
    d["year"] = d["Year"].astype(str).str.extract(r"(\d{4})")[0].astype(int)
    d["q"] = d["Quarter"].astype(str).str.strip().str[:3].map(qmap)
    d = d.dropna(subset=["q"])
    d["quarter"] = d["year"].astype(str) + "Q" + d["q"].astype(int).astype(str)
    out = d[["quarter"]].copy()
    out["gas_avg_p_kwh"] = pd.to_numeric(d["Gas: Average (Pence per kWh)"],
                                         errors="coerce")
    out["elec_avg_p_kwh"] = pd.to_numeric(d["Electricity: Average (Pence per kWh)"],
                                          errors="coerce")
    out.to_csv(os.path.join(PROC, "qep_prices_quarterly.csv"), index=False)
    print(f"qep_prices_quarterly.csv: {len(out)} quarters "
          f"({out['quarter'].iloc[0]}-{out['quarter'].iloc[-1]})")


if __name__ == "__main__":
    clean_insolvency()
    digitise_cbes_chart44()
    clean_energy_intensity()
    clean_qep()
