"""A6. "The decline runs through the covariance rather than the price level".

Falsification condition (A6): for a technology the claim is OVERTURNED if the
minimum concentration share over the admissible grid falls below 50 per cent;
WEAKENED if the grid range for that technology spans more than 40 percentage
points; SURVIVES only if every admissible cell is at or above 50 per cent.

Controls: a synthetic panel with exactly constant daily weights (cov identically
zero, price trending down) must return 0 per cent, hence OVERTURNED; a synthetic
panel with zero price trend and progressively concentrating weights must return
95 per cent or more, hence SURVIVES.
"""
from __future__ import annotations

import itertools

import numpy as np
import pandas as pd

from common import PROC, SEED, jdump, load_imrp_sp, load_mid_sp

STARTS, ENDS = [2017, 2018, 2019, 2020], [2023, 2024, 2025, 2026]
EXCL = [(), (2022,), (2020, 2022), (2021, 2022)]
BASES = ["simple_time_avg_imrp", "volume_weighted_mid", "fleet_generation_weighted"]
TRENDS = ["ols_slope", "endpoint_difference", "theil_sen"]


def trend(x: np.ndarray, y: np.ndarray, kind: str) -> float:
    if kind == "ols_slope":
        return float(np.polyfit(x, y, 1)[0])
    if kind == "endpoint_difference":
        return float((y[-1] - y[0]) / (x[-1] - x[0]))
    sl = [(y[j] - y[i]) / (x[j] - x[i]) for i in range(len(x)) for j in range(i + 1, len(x))]
    return float(np.median(sl))


def daily_panel(gen: pd.DataFrame) -> pd.DataFrame:
    g = gen[(gen["Reference_Type"] == "IMRP") & (gen["CFD_Generation_MWh"] > 0)].copy()
    g = g.dropna(subset=["Weighted_IMRP_GBP_Per_MWh"])
    g["rev"] = g["CFD_Generation_MWh"] * g["Weighted_IMRP_GBP_Per_MWh"]
    d = (g.groupby(["Technology", "year", "Settlement_Date"])
         .agg(G=("CFD_Generation_MWh", "sum"), R=("rev", "sum")).reset_index())
    d["P"] = d["R"] / d["G"]
    return d


def baselines(imrp: pd.DataFrame, mid: pd.DataFrame, d: pd.DataFrame) -> pd.DataFrame:
    a = imrp.groupby("year")["price"].mean().rename("simple_time_avg_imrp")
    m = mid.copy()
    m["pv"] = m["price"] * m["volume"]
    b = (m.groupby("year").apply(lambda x: x["pv"].sum() / x["volume"].sum(),
                                 include_groups=False)
         .rename("volume_weighted_mid"))
    f = (d.groupby("year").apply(lambda x: x["R"].sum() / x["G"].sum(), include_groups=False)
         .rename("fleet_generation_weighted"))
    return pd.concat([a, b, f], axis=1).reset_index()


def decompose(d: pd.DataFrame, base: pd.DataFrame, bname: str) -> pd.DataFrame:
    bs = base.set_index("year")[bname]
    rows = []
    for (tech, yr), x in d.groupby(["Technology", "year"]):
        pbar = bs.get(yr, np.nan)
        if not np.isfinite(pbar) or len(x) < 3:
            continue
        w = (x["G"] / x["G"].sum()).to_numpy()
        r = (x["P"] / pbar).to_numpy()
        cr = float((w * r).sum())
        rows.append(dict(Technology=tech, year=int(yr), cr=cr, mean_r=float(r.mean()),
                         conc=cr - float(r.mean())))
    return pd.DataFrame(rows)


def run_grid(d: pd.DataFrame, base: pd.DataFrame, techs) -> pd.DataFrame:
    dec = {b: decompose(d, base, b) for b in BASES if b in base.columns}
    rows = []
    for s, e, x, b, t in itertools.product(STARTS, ENDS, EXCL, list(dec), TRENDS):
        years = [y for y in range(s, e + 1) if y not in x]
        if len(years) < 4 or e <= s:
            continue
        for tech in techs:
            q = dec[b][(dec[b]["Technology"] == tech) & (dec[b]["year"].isin(years))]
            q = q.sort_values("year")
            if len(q) < 4:
                continue
            xs, cr, cc = q["year"].to_numpy(float), q["cr"].to_numpy(), q["conc"].to_numpy()
            tcr, tcc = trend(xs, cr, t), trend(xs, cc, t)
            share = 100.0 * tcc / tcr if tcr != 0 else np.nan
            rows.append(dict(Technology=tech, start=s, end=e, excl=str(x), baseline=b,
                             trend=t, n_years=len(q), cr_trend=tcr, conc_trend=tcc,
                             share_pct=share))
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------
def synth(mode: str) -> tuple[pd.DataFrame, pd.DataFrame]:
    """mode='false': constant daily weights, cov identically zero, price trends
    down 0.01 a year. mode='true': zero price trend, weights concentrating on
    the cheapest days. A large ballast technology with constant generation keeps
    the fleet-generation-weighted baseline equal to the simple time average."""
    rows = []
    for y in range(2017, 2027):
        dates = pd.date_range(f"{y}-01-01", f"{y}-12-31", freq="D")
        n = len(dates)
        cheap = np.arange(n) % 2 == 0
        if mode == "false":
            P = np.full(n, 100.0 * (1 - 0.01 * (y - 2017)))
            G = np.full(n, 1000.0)
        else:
            P = np.where(cheap, 80.0, 120.0)
            f = 0.50 + 0.03 * (y - 2017)          # weight on the cheap days
            G = np.where(cheap, 2000.0 * f / 0.5, 2000.0 * (1 - f) / 0.5)
        rows.append(pd.DataFrame(dict(Technology="TARGET", year=y, Settlement_Date=dates,
                                      G=G, P=P)))
        rows.append(pd.DataFrame(dict(Technology="BALLAST", year=y, Settlement_Date=dates,
                                      G=1e6, P=100.0)))
    d = pd.concat(rows, ignore_index=True)
    d["R"] = d["G"] * d["P"]
    base = pd.DataFrame(dict(year=sorted(d["year"].unique())))
    for b in BASES:
        base[b] = 100.0                            # market baseline, flat by construction
    return d, base


def main() -> dict:
    # ---- controls first ------------------------------------------------------
    df_f, bf = synth("false")
    gf = run_grid(df_f, bf, ["TARGET"])
    f_min = float(np.nanmin(gf["share_pct"]))
    f_verdict = "OVERTURNED" if f_min < 50 else "SURVIVES"
    df_t, bt = synth("true")
    gt = run_grid(df_t, bt, ["TARGET"])
    t_min = float(np.nanmin(gt["share_pct"]))
    t_verdict = "SURVIVES" if t_min >= 95 else "OVERTURNED"
    ctl = dict(claim_false_min_share_pct=f_min, claim_false_cells=int(len(gf)),
               claim_false_verdict=f_verdict, claim_false_pass=bool(f_verdict == "OVERTURNED"),
               claim_true_min_share_pct=t_min, claim_true_max_share_pct=float(np.nanmax(gt["share_pct"])),
               claim_true_cells=int(len(gt)), claim_true_verdict=t_verdict,
               claim_true_pass=bool(t_verdict == "SURVIVES"))
    admissible = bool(ctl["claim_false_pass"] and ctl["claim_true_pass"])
    out = dict(attack="A6", seed=SEED, controls=ctl, admissible=admissible)
    if not admissible:
        out["verdict"] = "INADMISSIBLE"
        return out

    # ---- real attack ---------------------------------------------------------
    gen = pd.read_parquet(PROC / "gen_daily.parquet")
    d = daily_panel(gen)
    base = baselines(load_imrp_sp(), load_mid_sp(), d)
    g = run_grid(d, base, ["Offshore Wind", "Onshore Wind"])
    res, verdicts = {}, {}
    for tech in ["Offshore Wind", "Onshore Wind"]:
        q = g[g["Technology"] == tech].dropna(subset=["share_pct"])
        lo, hi = float(q["share_pct"].min()), float(q["share_pct"].max())
        wc = q.loc[q["share_pct"].idxmin()].to_dict()
        v = "OVERTURNED" if lo < 50 else ("WEAKENED" if (hi - lo) > 40 else "SURVIVES")
        # supplementary reads, not part of the adjudication
        mat = q[q["cr_trend"].abs() >= 0.002]
        paper = q[(q["start"] == 2019) & (q["end"] == 2025) & (q["excl"] == "(2022,)")
                  & (q["baseline"] == "simple_time_avg_imrp") & (q["trend"] == "ols_slope")]
        res[tech] = dict(cells=int(len(q)), min_share_pct=lo, max_share_pct=hi,
                         range_pts=hi - lo, winning_cell=wc,
                         share_below_50_pct_of_cells=float((q["share_pct"] < 50).mean()),
                         median_share_pct=float(q["share_pct"].median()),
                         q25_share_pct=float(q["share_pct"].quantile(0.25)),
                         q75_share_pct=float(q["share_pct"].quantile(0.75)),
                         material_cells=int(len(mat)),
                         material_min_share_pct=float(mat["share_pct"].min()) if len(mat) else None,
                         material_max_share_pct=float(mat["share_pct"].max()) if len(mat) else None,
                         paper_cell_share_pct=float(paper["share_pct"].iloc[0]) if len(paper) else None,
                         reported_in_paper=98.0 if tech == "Offshore Wind" else 81.0)
        verdicts[tech] = v
    out.update(by_technology=res, verdict=verdicts,
               verdict_overall="OVERTURNED" if "OVERTURNED" in verdicts.values() else
               ("WEAKENED" if "WEAKENED" in verdicts.values() else "SURVIVES"))
    return out


if __name__ == "__main__":
    import json
    print(json.dumps(jdump(main()), indent=1)[:5000])
