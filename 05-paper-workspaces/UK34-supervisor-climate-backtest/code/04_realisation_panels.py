"""UK-34 G1 step 4: build the euro-area realisation registers for the ECB
demonstration leg, exactly as pre-registered in 01.

Register A (primary): EBA transparency exercise NACE template (tr_cre item
x21301), change in the non-performing ratio (Perf_Status 2 / Perf_Status 0)
by NACE Rev 2 section, 2021-12 (TE2022 vintage) to 2024-12 (TE2025 vintage),
summed over the fixed set of euro-area (EA19 NSA) banks reporting a nonzero
sector total at both dates. Robustness: accumulated impairment ratio (item
x21302 PS0 over x21301 PS0), same window, same fixed bank set.

Register B: Eurostat sts_rb_q BKRT bankruptcy-declaration index, EA20, NSA,
live API pull cached under data/raw/; realisation = mean index 2022Q1-2024Q4
relative to mean 2021Q1-2021Q4, per activity grouping.

Outputs: data/processed/eba_section_realisation.csv,
         data/processed/eurostat_bkrt_grouping.csv,
         data/raw/eurostat_sts_rb_q_ea20_since2020.json (cache),
         results/realisation.json.
Deterministic: no sampling. SEED unused.
"""

import json
import os
import urllib.request

import pandas as pd

WS = ("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/"
      "Portfolio/Summer 2026 Research/05-paper-workspaces")
UK34 = os.path.join(WS, "UK34-supervisor-climate-backtest")
RAW = os.path.join(UK34, "data", "raw")
PROC = os.path.join(UK34, "data", "processed")
RESULTS = os.path.join(UK34, "results")
UK19_RAW = os.path.join(WS, "UK19-ifrs9-stage-discretion", "data", "raw")

EA19 = {"AT", "BE", "CY", "DE", "EE", "ES", "FI", "FR", "GR", "IE", "IT",
        "LT", "LU", "LV", "MT", "NL", "PT", "SI", "SK"}

NACE_NUM_TO_SECTION = {i + 1: s for i, s in enumerate("ABCDEFGHIJKLMNOPQRS")}

VINTAGES = {  # vintage -> (file, gca item, impairment item, period wanted)
    "TE2022": ("TE2022/tr_cre.csv", 2221301, 2221302, 202112),
    "TE2025": ("TE2025/tr_cre.csv", 2521301, 2521302, 202412),
}


def load_vintage(file, items, period):
    rows = []
    for ch in pd.read_csv(os.path.join(UK19_RAW, file), chunksize=2_000_000,
                          usecols=["LEI_Code", "NSA", "Period", "Item",
                                   "Perf_Status", "NACE_codes", "Amount"]):
        sub = ch[(ch["Item"].isin(items)) & (ch["Period"] == period) &
                 (ch["NACE_codes"] != 0) & (ch["NSA"].isin(EA19)) &
                 (ch["Perf_Status"].isin([0, 2]))]
        if len(sub):
            rows.append(sub)
    df = pd.concat(rows, ignore_index=True)
    df["section"] = df["NACE_codes"].map(NACE_NUM_TO_SECTION)
    return df


def main():
    # ------------------------------------------------------------ Register A
    print("Register A: EBA transparency NACE template")
    frames = {}
    for v, (file, it_gca, it_imp, period) in VINTAGES.items():
        df = load_vintage(file, {it_gca, it_imp}, period)
        gca_it = df[df["Item"] == it_gca]
        frames[v] = {
            "gca": gca_it[gca_it["Perf_Status"] == 0]
                .groupby(["LEI_Code", "section"])["Amount"].sum(),
            "npe": gca_it[gca_it["Perf_Status"] == 2]
                .groupby(["LEI_Code", "section"])["Amount"].sum(),
            "imp": df[(df["Item"] == it_imp) & (df["Perf_Status"] == 0)]
                .groupby(["LEI_Code", "section"])["Amount"].sum(),
            "banks": set(gca_it["LEI_Code"].unique()),
            "period": period,
        }
        print(f"  {v} period {period}: {len(frames[v]['banks'])} EA19 banks "
              f"with NACE breakdown")

    fixed = sorted(frames["TE2022"]["banks"] & frames["TE2025"]["banks"])
    print(f"  fixed bank set (present at both 202112 and 202412): "
          f"{len(fixed)} banks")

    out_rows = []
    for sec in "ABCDEFGHIJKLMNOPQRS":
        row = {"section": sec}
        ok = True
        for v in ("TE2022", "TE2025"):
            f = frames[v]
            gca = f["gca"].loc[[(b, sec) for b in fixed
                                if (b, sec) in f["gca"].index]].sum()
            npe = f["npe"].loc[[(b, sec) for b in fixed
                                if (b, sec) in f["npe"].index]].sum()
            imp = f["imp"].loc[[(b, sec) for b in fixed
                                if (b, sec) in f["imp"].index]].sum()
            if gca <= 0:
                ok = False
                continue
            row[f"gca_{f['period']}"] = gca
            row[f"npe_ratio_{f['period']}"] = 100.0 * npe / gca
            row[f"imp_ratio_{f['period']}"] = 100.0 * imp / gca
        if ok:
            row["d_npe_ratio_pp"] = (row["npe_ratio_202412"] -
                                     row["npe_ratio_202112"])
            row["d_imp_ratio_pp"] = (row["imp_ratio_202412"] -
                                     row["imp_ratio_202112"])
            out_rows.append(row)
    eba = pd.DataFrame(out_rows)
    pd.set_option("display.width", 200)
    print(eba.round(3).to_string(index=False))
    eba.to_csv(os.path.join(PROC, "eba_section_realisation.csv"), index=False)

    # ------------------------------------------------------------ Register B
    print("\nRegister B: Eurostat sts_rb_q BKRT (live pull, cached)")
    url = ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/"
           "data/sts_rb_q?format=JSON&lang=en&geo=EA20&"
           "sinceTimePeriod=2020-Q1&s_adj=NSA&indic_bt=BKRT")
    cache = os.path.join(RAW, "eurostat_sts_rb_q_ea20_since2020.json")
    if os.path.exists(cache):
        with open(cache) as fh:
            j = json.load(fh)
        print("  using cached pull")
    else:
        req = urllib.request.Request(url,
                                     headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            j = json.load(r)
        with open(cache, "w") as fh:
            json.dump(j, fh)
        print("  live pull cached")

    dims = j["id"]
    sizes = j["size"]
    cats = {d: list(j["dimension"][d]["category"]["index"].keys())
            for d in dims}
    # unravel value dict
    recs = []
    for flat, val in j["value"].items():
        idx = int(flat)
        coord = []
        for s in reversed(sizes):
            coord.append(idx % s)
            idx //= s
        coord = list(reversed(coord))
        rec = {d: cats[d][c] for d, c in zip(dims, coord)}
        rec["value"] = val
        recs.append(rec)
    es = pd.DataFrame(recs)
    es = es[(es["indic_bt"] == "BKRT") & (es["unit"] == "I21")]
    print(f"  unit filter I21 (index 2021=100): {len(es)} values")
    es["year"] = es["time"].str.slice(0, 4).astype(int)
    base = es[es["year"] == 2021].groupby("nace_r2")["value"].mean()
    window = es[es["year"].isin([2022, 2023, 2024])] \
        .groupby("nace_r2")["value"].mean()
    nq_base = es[es["year"] == 2021].groupby("nace_r2")["value"].count()
    nq_win = es[es["year"].isin([2022, 2023, 2024])] \
        .groupby("nace_r2")["value"].count()
    bkrt = pd.DataFrame({
        "mean_index_2021": base, "n_q_2021": nq_base,
        "mean_index_2022_2024": window, "n_q_2022_2024": nq_win,
    })
    bkrt["pct_change"] = 100.0 * (bkrt["mean_index_2022_2024"] /
                                  bkrt["mean_index_2021"] - 1.0)
    print(bkrt.round(2).to_string())
    assert (bkrt["n_q_2021"] == 4).all() and (bkrt["n_q_2022_2024"] == 12).all(), \
        "incomplete quarter coverage in the Eurostat window"
    bkrt.reset_index().rename(columns={"nace_r2": "grouping"}).to_csv(
        os.path.join(PROC, "eurostat_bkrt_grouping.csv"), index=False)

    res = {
        "stage": "G1 realisation registers",
        "paper": "UK-34",
        "register_A": {
            "source": ("EBA transparency tr_cre items x21301/x21302, "
                       "vintages TE2022 (202112) and TE2025 (202412), on "
                       "disk in UK-19"),
            "fixed_ea19_bank_set": len(fixed),
            "sections_with_both_dates": eba["section"].tolist(),
            "npe_ratio_202112": {r["section"]: round(r["npe_ratio_202112"], 4)
                                 for _, r in eba.iterrows()},
            "npe_ratio_202412": {r["section"]: round(r["npe_ratio_202412"], 4)
                                 for _, r in eba.iterrows()},
            "d_npe_ratio_pp": {r["section"]: round(r["d_npe_ratio_pp"], 4)
                               for _, r in eba.iterrows()},
            "d_imp_ratio_pp": {r["section"]: round(r["d_imp_ratio_pp"], 4)
                               for _, r in eba.iterrows()},
        },
        "register_B": {
            "source": url,
            "cache": os.path.basename(cache),
            "groupings": bkrt.index.tolist(),
            "pct_change_2022_24_vs_2021": {k: round(v, 3) for k, v in
                                           bkrt["pct_change"].items()},
        },
    }
    out = os.path.join(RESULTS, "realisation.json")
    with open(out, "w") as fh:
        json.dump(res, fh, indent=2, ensure_ascii=False)
    print(f"\nWrote {out}")


if __name__ == "__main__":
    main()
