"""UK32 / SUS-6 Stage-0 identification checks.

Runs the named Stage-0 checks from the SUS-6 candidate section against the real
downloaded UK Emissions Trading Registry public reports, the gov.uk UK ETS
allocation table, the EEA EU-ETS (EUTL) database, the DESNZ Functioning of the
UK carbon market reports, the EEX EUA primary-auction archive and the ECB
reference exchange rate. Prints real numbers, writes results/stage0.json.

Design under test (the post-Brexit carbon-cost wedge). For each UK ETS
installation the effective carbon cost under the UK scheme is
    UKA_price * max(verified_emissions - free_allocation, 0),
and the counterfactual under EU pricing is EUA_price * (same short position).
The wedge is (UKA_price - EUA_price) * short_position, described across sectors
and firm sizes (RQ1), bridged to firm outcomes via Companies House (RQ2), and
read for CBAM-2027 anticipation (RQ3).

The candidate section names one make-or-break check: confirm that the exact
installation-level emissions fields are actually published and open, since the
publication scope was only recently widened by the 2024 registry-data
consultation. This script answers that, plus the joins, thresholds and windows
the design needs:
  A. installation-level verified emissions observable per year (the widened
     field), externally validated against the DESNZ published scheme total
  B. installation-level free allocation observable per year
  B2. gov.uk allocation table agrees with the registry participant reports
  C. net short position (emissions - free allocation) computable by join
  D. sector classification present for the distributional cut (NACE)
  E. operator identity present for the Companies House bridge (RQ2), and
     per-year surrender status present for the RQ3 compliance-behaviour read
  F. an EU comparison group observable at activity x year (EEA/EUTL) plus an
     EU-priced control inside the UK (Northern Ireland, code XI)
  G. a materially non-zero, time-varying UKA vs EUA price wedge, built only
     from published auction clearing prices and the ECB reference rate
  H. enough post-announcement scheme years to attempt the RQ3 CBAM read

Every price number is parsed from a published source at run time. No price is
hand-entered. Public data only. Deterministic. No network. Shared venv.
"""
import hashlib
import json
import re
import warnings
from glob import glob
from pathlib import Path

import fitz
import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")  # openpyxl default-style noise on these workbooks

SEED = 0
np.random.seed(SEED)

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RESULTS = ROOT / "results"
RESULTS.mkdir(exist_ok=True)

YEARS = [2021, 2022, 2023, 2024, 2025]
MONTHS = "Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec"
MONTH_NO = {m: i + 1 for i, m in enumerate(
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
     "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])}

# DESNZ Functioning of the UK carbon market reports on disk, and the scheme
# years each one tabulates (taken from the report title, not from the numbers).
DESNZ_REPORTS = [
    ("desnz_functioning_uk_carbon_market_2021_2022.pdf", [2021, 2022]),
    ("desnz_functioning_uk_carbon_market_2023.pdf", [2023]),
    ("desnz_functioning_uk_carbon_market_2024.pdf", [2024]),
]

UKA_ROW = re.compile(
    rf"(\d{{1,2}})\s*[-\s]\s*({MONTHS})[a-z]*\s*\n\s*([\d,]{{7,}})\s*\n\s*"
    rf"£\s*([\d,]+\.\d{{2}})", re.IGNORECASE)
UKA_RANGE = re.compile(
    r"ranged (?:between|from) a low of £([\d,]+\.\d\d)[^£]{0,60}£([\d,]+\.\d\d)")


def num(v):
    """Parse a registry cell to float. 'EXCLUDED' (ultra-small-emitter / excluded
    year) and blanks become NaN; thousands separators are stripped."""
    if v is None:
        return np.nan
    s = str(v).strip()
    if s in ("", "nan", "NaN", "EXCLUDED", "N/A", "NA", "None"):
        return np.nan
    s = s.replace(",", "")
    try:
        return float(s)
    except ValueError:
        return np.nan


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ----------------------------------------------------------------------
# Price layer: parsed from published sources at run time
# ----------------------------------------------------------------------
def parse_uka_auctions():
    """UKA auction clearing prices and volumes from the DESNZ reports.

    Each report tabulates one or two scheme years, one table per page. Blocks
    are read in page order and matched to the report's own prose statement of
    the year's clearing-price range, which is the parse validation."""
    out, checks = [], []
    for fname, years in DESNZ_REPORTS:
        doc = fitz.open(RAW / fname)
        pages = [doc[i].get_text() for i in range(doc.page_count)]
        blocks = []
        for pg, text in enumerate(pages, start=1):
            rows = [(int(d), mo.title(), int(v.replace(",", "")),
                     float(p.replace(",", "")))
                    for d, mo, v, p in UKA_ROW.findall(text)]
            if len(rows) >= 10:
                blocks.append((pg, rows))
        flat = re.sub(r"\s+", " ", " ".join(pages))
        ranges = [(float(a.replace(",", "")), float(b.replace(",", "")))
                  for a, b in UKA_RANGE.findall(flat)]
        assert len(blocks) == len(years), f"{fname}: {len(blocks)} blocks, {len(years)} years"
        for (pg, rows), year, (lo, hi) in zip(blocks, years, ranges):
            px = [r[3] for r in rows]
            ok = (abs(min(px) - lo) < 0.005) and (abs(max(px) - hi) < 0.005)
            checks.append({"year": year, "source": fname, "page": pg,
                           "n_auctions": len(rows),
                           "parsed_min": min(px), "parsed_max": max(px),
                           "prose_min": lo, "prose_max": hi,
                           "prose_agrees": bool(ok)})
            for d, mo, vol, p in rows:
                out.append({"year": year,
                            "date": pd.Timestamp(year, MONTH_NO[mo], d),
                            "volume": vol, "price_gbp": p})
    return pd.DataFrame(out).sort_values("date").reset_index(drop=True), checks


def parse_eua_auctions():
    """EUA primary-auction clearing prices from the EEX public auction archive.

    Contract T3PA is the general EUA auction; EAA3 is the separate aviation
    (EUAA) product and is excluded. Only successful auctions are kept."""
    rows = []
    for y in YEARS:
        hits = glob(str(RAW / "eex_extract" / "*" /
                        f"emission-spot-primary-market-auction-report-{y}-data.xlsx"))
        if not hits:
            continue
        d = pd.read_excel(hits[0], sheet_name=0, header=None)
        hdr = d.iloc[5].tolist()
        b = d.iloc[6:].copy()
        b.columns = hdr
        b = b.dropna(subset=["Date"])
        b = b[(b["Contract"] == "T3PA") & (b["Status"] == "successful")]
        for _, r in b.iterrows():
            px = num(r["Auction Price €/tCO2"])
            vol = num(r["Auction Volume tCO2"])
            if np.isnan(px) or np.isnan(vol):
                continue
            rows.append({"year": y, "date": pd.Timestamp(r["Date"]),
                         "volume": vol, "price_eur": px})
    return pd.DataFrame(rows).sort_values("date").reset_index(drop=True)


def load_fx():
    """ECB daily reference rate, pound sterling per euro."""
    fx = pd.read_csv(RAW / "ecb_gbp_per_eur_daily.csv",
                     usecols=["TIME_PERIOD", "OBS_VALUE"])
    fx["date"] = pd.to_datetime(fx["TIME_PERIOD"])
    fx["gbp_per_eur"] = pd.to_numeric(fx["OBS_VALUE"], errors="coerce")
    return fx[["date", "gbp_per_eur"]].dropna().sort_values("date")


def vw(px, vol):
    return float((px * vol).sum() / vol.sum())


def build_price_panel(uka, eua, fx):
    """Annual UKA and EUA prices in GBP under two pre-specified conventions.

    Convention 1 (matched window): both series averaged over the span of that
    year's UK auction calendar, so 2021 is not penalised for the UK scheme
    starting in May. Convention 2 (calendar year): both series averaged over
    the whole calendar year. Both are volume-weighted by auction volume; the
    euro leg is converted at the mean ECB rate over the same window."""
    rows = []
    for y in YEARS:
        u = uka[uka["year"] == y]
        e = eua[eua["year"] == y]
        if len(u) == 0 or len(e) == 0:
            rows.append({"year": y, "uka_auctions": len(u), "eua_auctions": len(e),
                         "computable": False})
            continue
        lo, hi = u["date"].min(), u["date"].max()
        rec = {"year": y, "uka_auctions": len(u), "eua_auctions": len(e),
               "computable": True,
               "window_start": str(lo.date()), "window_end": str(hi.date())}
        for tag, em, fm in (("matched", e[(e["date"] >= lo) & (e["date"] <= hi)],
                             fx[(fx["date"] >= lo) & (fx["date"] <= hi)]),
                            ("calendar", e, fx[fx["date"].dt.year == y])):
            rate = float(fm["gbp_per_eur"].mean())
            eua_gbp = vw(em["price_eur"], em["volume"]) * rate
            uka_gbp = vw(u["price_gbp"], u["volume"])
            rec[f"{tag}_n_eua_auctions"] = int(len(em))
            rec[f"{tag}_fx_gbp_per_eur"] = round(rate, 5)
            rec[f"{tag}_uka_gbp"] = round(uka_gbp, 2)
            rec[f"{tag}_eua_gbp"] = round(eua_gbp, 2)
            rec[f"{tag}_wedge_gbp"] = round(uka_gbp - eua_gbp, 2)
        rows.append(rec)
    return pd.DataFrame(rows)


def main():
    print("=" * 80)
    print("UK32 / SUS-6  Stage-0 identification checks")
    print("The post-Brexit carbon-cost wedge (UK ETS x EUTL)")
    print("=" * 80)

    # ------------------------------------------------------------------
    # Load the UK ETS compliance report (installation-level emissions)
    # ------------------------------------------------------------------
    comp = pd.read_excel(RAW / "uk_ets_compliance_emissions_surrenders_2026.xlsx",
                         sheet_name="Data")
    n_total_accounts = len(comp)
    oha = comp[comp["Account type"] == "OPERATOR_HOLDING_ACCOUNT"].copy()
    aoha = int((comp["Account type"] == "AIRCRAFT_OPERATOR_HOLDING_ACCOUNT").sum())
    n_inst = len(oha)

    print(f"\nUK ETS compliance report: {n_total_accounts} accounts "
          f"({n_inst} stationary installations [OHA]; {aoha} aircraft operators [AOHA])")

    # ---- CHECK A: installation-level verified emissions per year ----
    print("\n[A] Installation-level verified emissions (the recently-widened field)")
    emissions_by_year = {}
    for y in YEARS:
        e = oha[f"Recorded emissions {y}"].map(num)
        n_rep = int(e.notna().sum())
        tot = float(np.nansum(e))
        emissions_by_year[y] = {"installations_reporting": n_rep,
                                "total_tco2e": int(round(tot))}
        print(f"    {y}: installations reporting = {n_rep:4d}   "
              f"total emissions = {tot:15,.0f} tCO2e")
    n_2026 = int(oha["Recorded emissions 2026"].map(num).notna().sum())
    print(f"    2026: installations reporting = {n_2026:4d}   (scheme year in progress)")

    # external validation against the DESNZ published installation total for 2024
    doc = fitz.open(RAW / "desnz_functioning_uk_carbon_market_2024.pdf")
    flat24 = re.sub(r"\s+", " ", " ".join(doc[i].get_text() for i in range(doc.page_count)))
    m = re.search(r"reportable emissions from installations in 2024 amounted to "
                  r"([\d,]+) tCO2e", flat24)
    desnz_2024 = int(m.group(1).replace(",", "")) if m else None
    reg_2024 = emissions_by_year[2024]["total_tco2e"]
    ext_gap = (reg_2024 - desnz_2024) / desnz_2024 if desnz_2024 else None
    print(f"    external validation: DESNZ 2024 report states {desnz_2024:,} tCO2e "
          f"for installations; registry sum = {reg_2024:,} tCO2e "
          f"(gap {ext_gap:+.4%})")

    # ---- CHECK D: sector (NACE) and E: operator identity ----
    n_nace = int(oha["NACE"].notna().sum())
    n_nace_distinct = int(oha["NACE"].nunique())
    n_operators = int(oha["Account Holder Name"].nunique())
    n_name_present = int(oha["Account Holder Name"].notna().sum())
    n_instid = int(oha["Operator ID"].nunique())
    tmp = oha.copy()
    tmp["em2024"] = tmp["Recorded emissions 2024"].map(num)
    top = (tmp.dropna(subset=["NACE Description"])
              .groupby("NACE Description")["em2024"].sum()
              .sort_values(ascending=False).head(6))
    tot24 = float(tmp["em2024"].sum())
    # concentration of the tail the guardrails require to be reported separately
    s = tmp["em2024"].dropna().sort_values(ascending=False)
    top10_share = float(s.head(10).sum() / s.sum())
    top50_share = float(s.head(50).sum() / s.sum())

    print("\n[D] Sector classification for the distributional cut")
    print(f"    NACE present on {n_nace}/{n_inst} installations; "
          f"{n_nace_distinct} distinct 4-digit NACE codes")
    print("    Top sectors by 2024 emissions (tCO2e):")
    for k, v in top.items():
        print(f"      {v:13,.0f}  ({v / tot24:5.1%})  {str(k)[:46]}")
    print(f"    concentration: top 10 installations = {top10_share:.1%} of 2024 "
          f"emissions; top 50 = {top50_share:.1%}")

    print("\n[E] Operator identity for the Companies House bridge (RQ2)")
    print(f"    Account Holder Name present on {n_name_present}/{n_inst}; "
          f"{n_operators} distinct operators; {n_instid} distinct installation IDs")
    surr_cols = [f"Static surrender status {y}" for y in YEARS]
    surr_present = {y: int(oha[f"Static surrender status {y}"].notna().sum()) for y in YEARS}
    surr_vals = sorted(set(str(v) for c in surr_cols for v in oha[c].dropna().unique()))
    print(f"    per-year surrender status present (RQ3): "
          f"{ {y: surr_present[y] for y in YEARS} }")
    print(f"    surrender status values: {surr_vals}")

    # ------------------------------------------------------------------
    # CHECK B: free allocation per installation-year
    # ------------------------------------------------------------------
    print("\n[B] Installation-level free allocation (OHA participant reports)")
    alloc = {}
    alloc_by_year = {}
    for y in YEARS:
        a = pd.read_excel(RAW / f"uk_ets_OHA_participants_allocations_{y}.xlsx",
                          sheet_name="Data")
        entcol = [c for c in a.columns if "Allocation Entitlement" in str(c)][0]
        a = a.rename(columns={"Installation ID": "iid", entcol: "ent"})
        a["ent"] = a["ent"].map(num)
        a["iid"] = pd.to_numeric(a["iid"], errors="coerce")
        a = a.dropna(subset=["iid"])
        alloc[y] = a[["iid", "ent"]]
        n_alloc = int(a["ent"].notna().sum())
        tot_alloc = float(np.nansum(a["ent"]))
        alloc_by_year[y] = {"rows_with_installation_id": int(len(a)),
                            "rows_with_entitlement": n_alloc,
                            "total_free_allocation": int(round(tot_alloc))}
        print(f"    {y}: rows with installation ID = {len(a):4d}   "
              f"non-null entitlement = {n_alloc:4d}   "
              f"free allocation total = {tot_alloc:15,.0f} allowances")

    # ---- CHECK B2: gov.uk allocation table cross-check ----
    print("\n[B2] gov.uk UK ETS allocation table as cross-check on free allocation")
    tab = pd.read_excel(RAW / "uk_ets_allocation_table_2021_2026.xlsx", sheet_name=0)
    tab["iid"] = pd.to_numeric(tab["Installation ID"], errors="coerce")
    tab = tab.dropna(subset=["iid"])
    alloc_xcheck = {}
    for y in YEARS:
        col = f"(C) Allocation (Total) {y}"
        t = tab[["iid", col]].rename(columns={col: "tab_ent"})
        t["tab_ent"] = t["tab_ent"].map(num)
        j = alloc[y].merge(t, on="iid", how="inner")
        j = j.dropna(subset=["ent", "tab_ent"])
        match = float((np.abs(j["ent"] - j["tab_ent"]) <= 1).mean()) if len(j) else np.nan
        tot_reg = float(alloc[y]["ent"].sum())
        tot_tab = float(t["tab_ent"].sum())
        gap = (tot_reg - tot_tab) / tot_tab if tot_tab else np.nan
        n_nonzero = int((alloc[y]["ent"] > 0).sum())
        alloc_xcheck[y] = {"joined_installations": int(len(j)),
                           "registry_installations_with_nonzero_allocation": n_nonzero,
                           "row_agreement_within_1_allowance": round(match, 4),
                           "registry_total": int(round(tot_reg)),
                           "govuk_table_total": int(round(tot_tab)),
                           "total_gap": round(gap, 5)}
        print(f"    {y}: {len(j):4d} installations join the gov.uk table "
              f"({n_nonzero:4d} registry rows carry a non-zero entitlement); "
              f"row agreement {match:6.1%};  registry total {tot_reg:12,.0f} vs "
              f"gov.uk {tot_tab:12,.0f} (gap {gap:+.3%})")

    # ------------------------------------------------------------------
    # CHECK C: net short position computable (join emissions <-> allocation)
    # ------------------------------------------------------------------
    print("\n[C] Net short position = verified emissions - free allocation "
          "(join on Installation ID)")
    short_by_year = {}
    for y in YEARS:
        e = oha[["Operator ID", f"Recorded emissions {y}"]].copy()
        e["iid"] = pd.to_numeric(e["Operator ID"], errors="coerce")
        e["em"] = e[f"Recorded emissions {y}"].map(num)
        e = e.dropna(subset=["iid"])
        m = e.merge(alloc[y], on="iid", how="inner")
        join_rate = len(m) / len(e) if len(e) else 0.0
        mm = m.dropna(subset=["em"]).copy()
        mm["ent"] = mm["ent"].fillna(0.0)
        mm["short"] = mm["em"] - mm["ent"]
        n_join_em = len(mm)
        n_short = int((mm["short"] > 0).sum())
        pos_short = float(mm.loc[mm["short"] > 0, "short"].sum())
        net_short = float(mm["short"].sum())
        tot_em = float(mm["em"].sum())
        tot_al = float(mm["ent"].sum())
        short_by_year[y] = {
            "id_join_rate": round(join_rate, 4),
            "installations_with_emissions_and_alloc": n_join_em,
            "net_short_installations": n_short,
            "net_short_share": round(n_short / n_join_em, 4) if n_join_em else None,
            "sum_positive_short_tco2e": int(round(pos_short)),
            "aggregate_net_short_tco2e": int(round(net_short)),
            "total_emissions_tco2e": int(round(tot_em)),
            "total_free_alloc_allowances": int(round(tot_al)),
            "free_alloc_share_of_emissions": round(tot_al / tot_em, 4) if tot_em else None,
        }
        print(f"    {y}: ID-join {join_rate:5.1%}  | with emissions {n_join_em:4d}  | "
              f"net-short {n_short:4d} ({n_short / n_join_em:5.1%})  | "
              f"short pos {pos_short:13,.0f}  | free alloc = {tot_al / tot_em:4.0%} of emissions")

    # ------------------------------------------------------------------
    # CHECK F: EU comparison group (EEA / EUTL aggregated) + XI control
    # ------------------------------------------------------------------
    print("\n[F] EU comparison group (EEA EU-ETS database from EUTL)")
    eea = pd.read_excel(RAW / "eea_ETS_Database_July_2026.xlsx")
    eea["year"] = eea["year"].astype(str)
    ve = eea[eea["citl_information"] == "2.1 EU-ETS Verified Emission"]
    al = eea[eea["citl_information"] == "1.1 Freely allocated allowances"]
    eu_countries_2024 = int(ve[ve["year"] == "2024"]["country_code"].nunique())
    gb_years = sorted(y for y in ve[ve["country_code"] == "GB"]["year"].unique() if y.isdigit())
    xi_years = sorted(y for y in ve[ve["country_code"] == "XI"]["year"].unique() if y.isdigit())
    has_alloc = len(al) > 0
    n_eu_activities = int(ve["main_activity_code"].nunique())
    print(f"    verified-emission metric present; free-allocation metric present = {has_alloc}")
    print(f"    countries reporting verified emissions in 2024 = {eu_countries_2024}")
    print(f"    GB (pre-Brexit EU-ETS baseline) years present   = {gb_years[0]}..{gb_years[-1]}")
    print(f"    XI (Northern Ireland, still EU-priced) years     = {xi_years[0]}..{xi_years[-1]}")
    print(f"    distinct EU main activity codes for sector matching = {n_eu_activities}")

    # how thin is the XI control in the post-Brexit window
    xi = ve[(ve["country_code"] == "XI") & (ve["year"].isin([str(y) for y in YEARS]))]
    xi_num = pd.to_numeric(xi["value"], errors="coerce")
    xi_by_year = (xi.assign(v=xi_num).groupby("year")["v"].sum().round(0).to_dict())
    xi_acts = int(xi["main_activity_code"].nunique())
    xi_cells = int(xi.groupby(["year", "main_activity_code"]).ngroups)
    print(f"    XI post-Brexit verified emissions by year (tCO2e): "
          f"{ {k: int(v) for k, v in sorted(xi_by_year.items())} }")
    print(f"    XI distinct activity codes in 2021-2025 = {xi_acts}; "
          f"activity-by-year cells = {xi_cells} "
          f"(the control is aggregate, not installation level)")

    # ------------------------------------------------------------------
    # CHECK G: UKA vs EUA price wedge, built from published auctions only
    # ------------------------------------------------------------------
    print("\n[G] UKA vs EUA price wedge (all inputs parsed from published sources)")
    uka, uka_checks = parse_uka_auctions()
    eua = parse_eua_auctions()
    fx = load_fx()
    print("    UKA auction tables parsed from the DESNZ reports "
          "(validated against each report's own stated price range):")
    for c in uka_checks:
        print(f"      {c['year']}: {c['n_auctions']:2d} auctions, parsed range "
              f"GBP {c['parsed_min']:.2f}-{c['parsed_max']:.2f}; report prose says "
              f"GBP {c['prose_min']:.2f}-{c['prose_max']:.2f}  -> agrees = {c['prose_agrees']}")
    uka_years = sorted(uka["year"].unique().tolist())
    eua_years = sorted(eua["year"].unique().tolist())
    print(f"    UKA auction years available = {uka_years}")
    print(f"    EUA auction years available (EEX, contract T3PA) = {eua_years}")
    print(f"    ECB GBP/EUR daily observations = {len(fx)} "
          f"({fx['date'].min().date()} to {fx['date'].max().date()})")

    panel = build_price_panel(uka, eua, fx)
    print("\n    Annual volume-weighted prices and wedge (GBP per tCO2e):")
    print("      year  conv       UKA     EUA    wedge   (n UKA / n EUA auctions)")
    for _, r in panel.iterrows():
        if not r["computable"]:
            print(f"      {int(r['year'])}  NOT COMPUTABLE: UKA auctions on disk = "
                  f"{int(r['uka_auctions'])}, EUA auctions = {int(r['eua_auctions'])}")
            continue
        for tag in ("matched", "calendar"):
            print(f"      {int(r['year'])}  {tag:9s} {r[f'{tag}_uka_gbp']:7.2f} "
                  f"{r[f'{tag}_eua_gbp']:7.2f} {r[f'{tag}_wedge_gbp']:+8.2f}   "
                  f"({int(r['uka_auctions'])} / {int(r[f'{tag}_n_eua_auctions'])})")

    comp_panel = panel[panel["computable"]]
    wedges = comp_panel["matched_wedge_gbp"].astype(float)
    wedge_abs_max = float(wedges.abs().max())
    wedge_sign_switch = bool((wedges > 0).any() and (wedges < 0).any())
    spread_by_year = {int(r["year"]): round(abs(float(r["matched_wedge_gbp"])
                                               - float(r["calendar_wedge_gbp"])), 2)
                      for _, r in comp_panel.iterrows()}
    conv_spread = float(max(spread_by_year.values()))
    # 2021 is a partial UK auction year: the UK scheme's first auction was
    # 19 May 2021, so a calendar-year average is not like-for-like against the
    # EU series. Report the spread with and without that year.
    full_uk_years = [y for y in spread_by_year if y != 2021]
    conv_spread_ex2021 = float(max(spread_by_year[y] for y in full_uk_years))
    missing_price_years = [int(y) for y in panel.loc[~panel["computable"], "year"]]
    print(f"\n    max |wedge| (matched window) = GBP {wedge_abs_max:.2f}/tCO2e; "
          f"sign switches over time = {wedge_sign_switch}")
    print(f"    convention spread by year (GBP/tCO2e) = {spread_by_year}")
    print(f"    max convention spread = GBP {conv_spread:.2f}/tCO2e "
          f"(GBP {conv_spread_ex2021:.2f} excluding the partial 2021 UK auction year)")
    if missing_price_years:
        print(f"    price wedge NOT computable for {missing_price_years}: no published "
              f"UKA auction table on disk (the DESNZ report for that scheme year is "
              f"not yet published)")

    # first-order size of the wedge on the real short positions, matched window
    print("\n    Order of magnitude on the real net-short positions:")
    wedge_bill = {}
    for _, r in comp_panel.iterrows():
        y = int(r["year"])
        sp = short_by_year[y]["sum_positive_short_tco2e"]
        w = float(r["matched_wedge_gbp"])
        wedge_bill[y] = round(sp * w / 1e9, 3)
        print(f"      {y}: positive short {sp:12,.0f} tCO2e x GBP {w:+7.2f} "
              f"= GBP {sp * w / 1e9:+7.3f} bn scheme-wide wedge")

    # ------------------------------------------------------------------
    # CHECK H: RQ3 CBAM-anticipation window
    # ------------------------------------------------------------------
    print("\n[H] RQ3 CBAM-2027 anticipation window")
    n_full_years = len([y for y in YEARS
                        if emissions_by_year[y]["installations_reporting"] >= 500])
    post_announce = [y for y in YEARS if y >= 2024]  # UK CBAM confirmed Dec 2023
    print(f"    complete scheme years of installation emissions = {n_full_years} "
          f"({YEARS[0]}-{YEARS[-1]})")
    print(f"    scheme years after the UK CBAM announcement (Dec 2023) = "
          f"{post_announce} -> {len(post_announce)} post-announcement years, "
          f"{n_full_years - len(post_announce)} pre")

    # ------------------------------------------------------------------
    # Verdict
    # ------------------------------------------------------------------
    e24 = emissions_by_year[2024]
    s24 = short_by_year[2024]
    conds = {
        "installation-level verified emissions observable (>=500 in 2024)":
            e24["installations_reporting"] >= 500,
        "emissions panel spans 2021-2025":
            all(emissions_by_year[y]["installations_reporting"] >= 500 for y in YEARS),
        "registry emissions total agrees with the DESNZ published 2024 total (<0.1%)":
            ext_gap is not None and abs(ext_gap) < 0.001,
        "installation-level free allocation observable":
            all(alloc_by_year[y]["rows_with_entitlement"] >= 400 for y in YEARS),
        "gov.uk allocation table agrees with the registry (>=95% of rows)":
            all(alloc_xcheck[y]["row_agreement_within_1_allowance"] >= 0.95 for y in YEARS),
        "emissions<->allocation ID join >= 0.95 (2024)":
            s24["id_join_rate"] >= 0.95,
        "net short position computable; majority net-short (2024)":
            (s24["net_short_share"] or 0) >= 0.50,
        "sector (NACE) present for the distributional cut":
            n_nace_distinct >= 20 and n_nace >= 0.9 * n_inst,
        "operator identity present for the CH bridge":
            n_operators >= 100 and n_name_present == n_inst,
        "per-year surrender status present for the RQ3 compliance read":
            all(surr_present[y] >= 500 for y in YEARS),
        "EU comparison group observable (EEA verified emissions + allocation)":
            eu_countries_2024 >= 20 and has_alloc,
        "EU-priced control inside the UK (XI / Northern Ireland) spans 2021-2025":
            all(str(y) in xi_years for y in YEARS),
        "UKA auction series parsed and validated against the reports' own prose":
            all(c["prose_agrees"] for c in uka_checks) and len(uka_checks) >= 4,
        "price wedge computable from published auctions for >=4 of 5 panel years":
            int(comp_panel.shape[0]) >= 4,
        "price wedge materially non-zero and time-varying":
            wedge_abs_max >= 5.0 and wedge_sign_switch,
        "wedge robust to the price convention across all panel years "
        "(spread < GBP 3/tCO2e)":
            conv_spread < 3.0,
        "wedge robust to the price convention in the full UK auction years "
        "2022-2024 (spread < GBP 3/tCO2e)":
            conv_spread_ex2021 < 3.0,
    }
    passed = sum(bool(v) for v in conds.values())
    total = len(conds)
    if all(conds.values()):
        verdict = "PASS"
    elif passed >= total - 2:
        verdict = "MARGINAL"
    else:
        verdict = "FAIL"

    print("\n" + "=" * 80)
    print("VERDICT CONDITIONS")
    for k, v in conds.items():
        print(f"  [{'x' if v else ' '}] {k}")
    print(f"\nSTAGE-0 VERDICT: {verdict}  ({passed}/{total} conditions met)")
    if missing_price_years:
        print(f"KNOWN GAP (not a blocker): no published UKA auction table for "
              f"{missing_price_years}; the wedge for that year is left uncomputed.")
    print("=" * 80)

    out = {
        "candidate": "SUS-6 / UK32",
        "title": "The post-Brexit carbon-cost wedge",
        "seed": SEED,
        "retrieval_date": "2026-07-22",
        "uk_registry": {
            "accounts_total": n_total_accounts,
            "stationary_installations_OHA": n_inst,
            "aircraft_operators_AOHA": aoha,
            "distinct_operators": n_operators,
            "distinct_installation_ids": n_instid,
            "nace_present": n_nace,
            "nace_distinct": n_nace_distinct,
            "surrender_status_present_by_year": surr_present,
            "surrender_status_values": surr_vals,
        },
        "emissions_by_year": emissions_by_year,
        "emissions_2026_partial_installations": n_2026,
        "external_validation_2024": {
            "desnz_report_installation_total_tco2e": desnz_2024,
            "registry_sum_tco2e": reg_2024,
            "relative_gap": round(ext_gap, 6) if ext_gap is not None else None,
        },
        "concentration_2024": {
            "top10_installation_share": round(top10_share, 4),
            "top50_installation_share": round(top50_share, 4),
            "top_sectors_tco2e": {str(k): int(round(v)) for k, v in top.items()},
        },
        "free_allocation_by_year": alloc_by_year,
        "free_allocation_crosscheck_govuk_table": alloc_xcheck,
        "net_short_by_year": short_by_year,
        "eu_comparison": {
            "eea_verified_emission_countries_2024": eu_countries_2024,
            "eea_free_allocation_metric_present": has_alloc,
            "GB_baseline_years": f"{gb_years[0]}-{gb_years[-1]}",
            "XI_northern_ireland_years": f"{xi_years[0]}-{xi_years[-1]}",
            "eu_activity_codes": n_eu_activities,
            "XI_verified_emissions_by_year": {k: int(v) for k, v in sorted(xi_by_year.items())},
            "XI_distinct_activity_codes_2021_2025": xi_acts,
            "XI_activity_by_year_cells_2021_2025": xi_cells,
        },
        "price_wedge": {
            "uka_source": "DESNZ Functioning of the UK carbon market reports, Table 1 auction outcomes",
            "eua_source": "EEX EUA primary market auction reports, contract T3PA, successful auctions",
            "fx_source": "ECB reference exchange rate, GBP per EUR, daily",
            "uka_parse_validation": uka_checks,
            "uka_auction_years": uka_years,
            "eua_auction_years": eua_years,
            "fx_observations": int(len(fx)),
            "annual_panel": json.loads(panel.to_json(orient="records")),
            "max_abs_wedge_gbp_matched": round(wedge_abs_max, 2),
            "sign_switches": wedge_sign_switch,
            "convention_spread_gbp_by_year": spread_by_year,
            "max_convention_spread_gbp": round(conv_spread, 2),
            "max_convention_spread_gbp_ex_partial_2021": round(conv_spread_ex2021, 2),
            "years_not_computable": missing_price_years,
            "scheme_wide_wedge_gbp_bn_matched": wedge_bill,
        },
        "rq3_window": {
            "complete_scheme_years": n_full_years,
            "post_cbam_announcement_years": post_announce,
        },
        "verdict_conditions": {k: bool(v) for k, v in conds.items()},
        "conditions_met": f"{passed}/{total}",
        "verdict": verdict,
    }
    with open(RESULTS / "stage0.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nwrote {RESULTS / 'stage0.json'}")
    return out


if __name__ == "__main__":
    main()
