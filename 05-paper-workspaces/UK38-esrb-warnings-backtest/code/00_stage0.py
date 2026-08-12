"""UK-38 (W3A-6) Stage-0 identification gate.

Runs the four named identification checks from WAVE3-CREDIT-INTL.md candidate 6
against real downloaded data:

  1. The full ESRB residential real estate (RRE) warnings/recommendations
     register (2016, 2019, 2021/22) with country and date, parsed from the
     ESRB's own index pages (public legal acts), downloaded 2026-07-23.
  2. Per warned country, an open realised-distress outcome series 2022-26:
     (a) EBA transparency-exercise IRB retail secured-by-real-estate defaulted
         share by counterparty country (on disk from the UK-19 gate), and
     (b) Eurostat EU-SILC arrears on mortgage or rent (ilc_mdes06);
     and the same for the non-warned controls.
  3. First-cut contingency table warned-vs-not x deterioration-vs-not, with
     the boom-selection confounder (warnings target credit-fuelled booms)
     quantified via 2015-2021 house price growth and a matching sketch
     (common-support count).
  4. Power: the MDE for the warned/non-warned difference at the realised
     group sizes, and whether an honest null is informative.

Deterministic; no sampling; no randomness. Prints real numbers and writes
results/stage0.json.
"""

import json
import os
import re

import numpy as np
import pandas as pd
from scipy import stats

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(BASE, "data", "raw")
RESULTS = os.path.join(BASE, "results")
PROCESSED = os.path.join(BASE, "data", "processed")
os.makedirs(RESULTS, exist_ok=True)
os.makedirs(PROCESSED, exist_ok=True)

# EBA transparency vintages on disk from the UK-19 gate (referenced in place).
EBA_RAW = os.path.join(os.path.dirname(BASE), "UK19-ifrs9-stage-discretion", "data", "raw")
VINTAGES = [
    ("TE2020A", "TE2020_autumn/tr_cre_2.csv", "20"),
    ("TE2021", "TE2021/tr_cre.csv", "21"),
    ("TE2022", "TE2022/tr_cre.csv", "22"),
    ("TE2023", "TE2023/tr_cre.csv", "23"),
    ("TE2024", "TE2024/tr_cre.csv", "24"),
    ("TE2025", "TE2025/tr_cre.csv", "25"),
]
SUF_RET_TOTAL = "20505"  # Original Exposure - Retail - by type (IRB), by country
SUF_RET_DEF = "20515"    # Original Exposure - Retail of which_DEFAULTED - by type (IRB)
EXP_RRE = "406"          # Retail - Secured by real estate property

# EBA Country dimension code -> ISO2 (TR_Metadata Country sheet).
EBA_COUNTRY = {
    "1": "AT", "2": "BE", "3": "BG", "4": "CY", "5": "CZ", "6": "DK", "7": "EE",
    "8": "FI", "9": "FR", "10": "DE", "11": "GR", "12": "HU", "13": "IS",
    "14": "IE", "15": "IT", "16": "LV", "17": "LI", "18": "LT", "19": "LU",
    "20": "MT", "21": "NL", "22": "NO", "23": "PL", "24": "PT", "25": "RO",
    "26": "SK", "27": "SI", "28": "ES", "29": "SE", "30": "GB",
}

# Country-name -> ISO2 for the ESRB act titles.
NAME_TO_ISO = {
    "Austria": "AT", "Belgium": "BE", "Bulgaria": "BG", "Croatia": "HR",
    "Cyprus": "CY", "the Czech Republic": "CZ", "Czechia": "CZ",
    "Denmark": "DK", "Estonia": "EE", "Finland": "FI", "France": "FR",
    "Germany": "DE", "Greece": "GR", "Hungary": "HU", "Iceland": "IS",
    "Ireland": "IE", "Italy": "IT", "Latvia": "LV", "Liechtenstein": "LI",
    "Lithuania": "LT", "Luxembourg": "LU", "Malta": "MT",
    "the Netherlands": "NL", "Norway": "NO", "Poland": "PL", "Portugal": "PT",
    "Romania": "RO", "Slovakia": "SK", "Slovenia": "SI", "Spain": "ES",
    "Sweden": "SE", "the United Kingdom": "GB",
}

# Analysis universe: EEA countries in scope of the ESRB acts plus the UK.
# (CH is in SILC but outside the ESRB's remit; excluded.)
UNIVERSE = sorted(
    ["AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR",
     "HU", "IS", "IE", "IT", "LV", "LI", "LT", "LU", "MT", "NL", "NO", "PL",
     "PT", "RO", "SK", "SI", "ES", "SE", "GB"])

out = {"paper": "UK38", "candidate": "W3A-6", "date": "2026-07-23", "checks": {}}


# ---------------------------------------------------------------------------
# Check 1: the ESRB RRE acts register from the ESRB's own pages
# ---------------------------------------------------------------------------
print("== Check 1: ESRB RRE warnings/recommendations register")

ENTRY_RE = re.compile(
    r'<dt isoDate="(\d{4}-\d{2}-\d{2})">.*?<dd><div class="title"><a[^>]*>(.*?)</a>',
    re.S)
ACT_RE = re.compile(
    r"(Warning|Recommendation) of the European Systemic Risk Board of "
    r"(\d{1,2} \w+ \d{4}) (?:on|concerning) (.*?)\s*\((ESRB/\d{4}/\d+)\)")

acts = []
for fname in ("warnings_index.html", "recommendations_index.html"):
    html = open(os.path.join(RAW, "esrb", fname), encoding="utf-8",
                errors="replace").read()
    for pub_date, title in ENTRY_RE.findall(html):
        title = re.sub(r"\s+", " ", title).strip()
        m = ACT_RE.search(title)
        if not m:
            continue
        kind, adopted, subject, ident = m.groups()
        if "residential real estate" not in subject:
            continue
        cm = re.search(r"residential real estate sector (?:of|in) (.+)$", subject)
        country = NAME_TO_ISO.get(cm.group(1).strip()) if cm else None
        acts.append({"identifier": ident, "instrument": kind,
                     "adopted": adopted, "published": pub_date,
                     "country": country, "title": subject, "page": fname})

# De-duplicate (amendment/consolidation entries repeat identifiers).
reg = {}
for a in acts:
    key = (a["identifier"], a["instrument"])
    if key not in reg:
        reg[key] = a
register = sorted(reg.values(), key=lambda a: (a["identifier"], a["instrument"]))

country_acts = [a for a in register if a["country"]]
non_country = [a for a in register if not a["country"]]
print(f"RRE acts parsed: {len(register)} ({len(country_acts)} country-specific, "
      f"{len(non_country)} not country-specific)")
for a in country_acts:
    print(f"  {a['identifier']:>14} {a['instrument']:>14} {a['country']} "
          f"adopted {a['adopted']:<17} published {a['published']}")
for a in non_country:
    print(f"  [non-country] {a['identifier']} {a['instrument']}: {a['title'][:90]}")

by_year = {}
for a in country_acts:
    y = a["identifier"].split("/")[1]
    by_year.setdefault(y, {"Warning": [], "Recommendation": []})
    by_year[y][a["instrument"]].append(a["country"])
for y in sorted(by_year):
    w, r = sorted(set(by_year[y]["Warning"])), sorted(set(by_year[y]["Recommendation"]))
    print(f"  {y}: warnings ({len(w)}): {' '.join(w) or '-'} | "
          f"recommendations ({len(r)}): {' '.join(r) or '-'}")

# Warned = any country-specific RRE act adopted on or before Dec 2021
# (published Feb 2022), i.e. strictly pre-dating the 2022 tightening.
warned = sorted({a["country"] for a in country_acts
                 if a["identifier"].split("/")[1] in ("2016", "2019", "2021")})
controls = sorted(set(UNIVERSE) - set(warned))
print(f"warned countries (union, pre-shock acts): {len(warned)}: {' '.join(warned)}")
print(f"non-warned controls (EEA+UK universe): {len(controls)}: {' '.join(controls)}")

expected = {"2016": 8, "2019": 10, "2021": 7}
counts_ok = all(
    len(set(by_year.get(y, {}).get("Warning", [])) |
        set(by_year.get(y, {}).get("Recommendation", []))) >= n - 1
    for y, n in {"2016": 8, "2019": 5, "2021": 7}.items())
out["checks"]["1_register"] = {
    "acts_country_specific": len(country_acts),
    "acts_non_country": [a["identifier"] for a in non_country],
    "by_year": {y: {k: sorted(set(v)) for k, v in d.items()}
                for y, d in by_year.items()},
    "warned_union": warned, "controls": controls,
    "register": country_acts,
}

# ---------------------------------------------------------------------------
# Check 2a: EBA country-level RRE defaulted-share series (on disk)
# ---------------------------------------------------------------------------
print("\n== Check 2a: EBA IRB retail-secured-by-real-estate defaulted share by country")


def read_any(path):
    for enc in ("utf-8", "cp1252", "latin-1"):
        try:
            df = pd.read_csv(path, dtype=str, encoding=enc)
            df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
            return df
        except UnicodeDecodeError:
            continue
    raise RuntimeError(f"no encoding worked for {path}")


parts = []
for tag, crep, pref in VINTAGES:
    c = read_any(os.path.join(EBA_RAW, crep))
    sel = c[(c["Item"].isin([pref + SUF_RET_TOTAL, pref + SUF_RET_DEF]))
            & (c["Exposure"] == EXP_RRE) & (c["Country"] != "0")].copy()
    sel["iso"] = sel["Country"].map(EBA_COUNTRY)
    sel = sel[sel["iso"].notna()]
    sel["kind"] = np.where(sel["Item"] == pref + SUF_RET_DEF, "defaulted", "total")
    g = (sel.groupby(["Period", "iso", "kind"])
         .agg(amount=("Amount", "sum"), banks=("LEI_Code", "nunique"))
         .reset_index())
    g["vintage"] = tag
    parts.append(g)
    print(f"  {tag}: rre rows {len(sel):,}, periods {sorted(sel['Period'].unique())}, "
          f"countries {sel['iso'].nunique()}")

eba = pd.concat(parts, ignore_index=True)
wide = eba.pivot_table(index=["Period", "iso"], columns="kind",
                       values="amount", aggfunc="sum").reset_index()
bankn = (eba[eba["kind"] == "total"]
         .set_index(["Period", "iso"])["banks"]).rename("banks")
wide = wide.join(bankn, on=["Period", "iso"])
wide["def_share"] = wide["defaulted"] / wide["total"]
wide = wide[wide["total"] > 0]
wide.to_csv(os.path.join(PROCESSED, "eba_rre_country_quarter.csv"), index=False)

P0, P1 = "202112", "202506"   # deterioration window: pre-shock baseline -> latest
snap = {}
for p in (P0, P1):
    d = wide[wide["Period"] == p].set_index("iso")
    snap[p] = d
print(f"  panel: {wide['Period'].nunique()} quarters {wide['Period'].min()}-"
      f"{wide['Period'].max()}, {wide['iso'].nunique()} counterparty countries, "
      f"{len(wide):,} country-quarter cells")

rows = []
for iso in UNIVERSE:
    r = {"iso": iso, "warned": iso in warned}
    for p, tagn in ((P0, "t0"), (P1, "t1")):
        if iso in snap[p].index:
            r[f"{tagn}_share"] = float(snap[p].loc[iso, "def_share"])
            r[f"{tagn}_total_meur"] = float(snap[p].loc[iso, "total"])
            r[f"{tagn}_banks"] = int(snap[p].loc[iso, "banks"])
    if "t0_share" in r and "t1_share" in r:
        r["d_share_pp"] = (r["t1_share"] - r["t0_share"]) * 100
    rows.append(r)
ebat = pd.DataFrame(rows).set_index("iso")
have_eba = ebat["d_share_pp"].notna()
print(f"  countries with both {P0} and {P1} cells: {int(have_eba.sum())}/{len(UNIVERSE)}"
      f" (missing: {' '.join(sorted(ebat.index[~have_eba]))})")
print(f"  warned with EBA series: {int((ebat['warned'] & have_eba).sum())}/{len(warned)}"
      f" | controls with EBA series: {int((~ebat['warned'] & have_eba).sum())}/{len(controls)}")
thin = ebat[have_eba & (ebat["t1_total_meur"] < 1000)]
print(f"  thin cells (<EUR 1bn total at {P1}): "
      f"{' '.join(sorted(thin.index)) or 'none'}")
print("  per-country detail (defaulted share pct, change pp, banks, EUR bn):")
for iso, r in ebat[have_eba].sort_values("d_share_pp", ascending=False).iterrows():
    print(f"    {iso} {'W' if r['warned'] else '.'} "
          f"t0 {r['t0_share']*100:5.2f} t1 {r['t1_share']*100:5.2f} "
          f"d {r['d_share_pp']:+5.2f}pp banks {int(r['t1_banks']):2d} "
          f"size {r['t1_total_meur']/1000:7.1f}")

out["checks"]["2a_eba"] = {
    "panel_quarters": int(wide["Period"].nunique()),
    "panel_countries": int(wide["iso"].nunique()),
    "window": [P0, P1],
    "countries_with_series": int(have_eba.sum()),
    "warned_with_series": int((ebat["warned"] & have_eba).sum()),
    "controls_with_series": int((~ebat["warned"] & have_eba).sum()),
    "missing": sorted(ebat.index[~have_eba]),
    "thin_lt_1bn": sorted(thin.index),
    "per_country": json.loads(ebat[have_eba].round(4).to_json(orient="index")),
}

# ---------------------------------------------------------------------------
# Check 2b: Eurostat EU-SILC arrears on mortgage or rent (ilc_mdes06)
# ---------------------------------------------------------------------------
print("\n== Check 2b: EU-SILC arrears on mortgage or rent (ilc_mdes06)")


def eurostat_frame(path, filters):
    d = json.load(open(path))
    dims = d["id"]
    sizes = d["size"]
    cats = {k: list(d["dimension"][k]["category"]["index"].keys()) for k in dims}
    mult = [int(np.prod(sizes[i + 1:])) for i in range(len(sizes))]
    recs = []
    for flat, val in d["value"].items():
        flat = int(flat)
        idx = {}
        for i, k in enumerate(dims):
            idx[k] = cats[k][(flat // mult[i]) % sizes[i]]
        if all(idx.get(k) in v for k, v in filters.items()):
            recs.append({**idx, "value": val})
    return pd.DataFrame(recs)


silc = eurostat_frame(os.path.join(RAW, "eurostat", "ilc_mdes06.json"),
                      {"hhcomp": ["TOTAL"], "rskpovth": ["TOTAL"]})
silc["geo"] = silc["geo"].replace({"EL": "GR", "UK": "GB"})
silc = silc[silc["geo"].isin(UNIVERSE)]
silc["time"] = silc["time"].astype(int)
silc.to_csv(os.path.join(PROCESSED, "silc_arrears_country_year.csv"), index=False)

S0 = 2021
arr = {}
for iso in UNIVERSE:
    g = silc[silc["geo"] == iso]
    base = g[g["time"] == S0]["value"]
    post = g[g["time"] >= 2022]
    if len(base) and len(post):
        latest = post.loc[post["time"].idxmax()]
        arr[iso] = {"base_2021": float(base.iloc[0]),
                    "latest_year": int(latest["time"]),
                    "latest": float(latest["value"]),
                    "d_arrears_pp": float(latest["value"]) - float(base.iloc[0])}
silct = pd.DataFrame(arr).T
silct["warned"] = [i in warned for i in silct.index]
missing_silc = sorted(set(UNIVERSE) - set(silct.index))
print(f"  countries with 2021 base and 2022+ endpoint: {len(silct)}/{len(UNIVERSE)} "
      f"(missing: {' '.join(missing_silc)})")
print(f"  latest survey year distribution: "
      f"{silct['latest_year'].value_counts().to_dict()}")
print(f"  warned with SILC series: {int(silct['warned'].sum())}/{len(warned)} | "
      f"controls: {int((~silct['warned']).sum())}/{len(controls)}")
for iso, r in silct.sort_values("d_arrears_pp", ascending=False).iterrows():
    print(f"    {iso} {'W' if r['warned'] else '.'} 2021 {r['base_2021']:4.1f} -> "
          f"{int(r['latest_year'])} {r['latest']:4.1f} d {r['d_arrears_pp']:+4.1f}pp")

# Union outcome coverage
covered = set(ebat.index[have_eba]) | set(silct.index)
uncovered = sorted(set(UNIVERSE) - covered)
warned_cov = sorted(set(warned) & covered)
print(f"  union outcome coverage (EBA or SILC): {len(covered)}/{len(UNIVERSE)}; "
      f"uncovered: {' '.join(uncovered) or 'none'}")
print(f"  warned covered: {len(warned_cov)}/{len(warned)}")

out["checks"]["2b_silc"] = {
    "countries_with_series": len(silct),
    "missing": missing_silc,
    "warned_with_series": int(silct["warned"].sum()),
    "latest_years": {str(k): int(v) for k, v
                     in silct["latest_year"].value_counts().items()},
    "per_country": json.loads(silct.round(2).to_json(orient="index")),
    "union_coverage": len(covered), "union_uncovered": uncovered,
}

# ---------------------------------------------------------------------------
# Check 3: first-cut contingency tables + the boom-selection confounder
# ---------------------------------------------------------------------------
print("\n== Check 3: warned x deterioration contingency, confounder, matching sketch")


def contingency(df, dcol, label, thresh=0.0):
    d = df[df[dcol].notna()]
    tab = pd.crosstab(d["warned"], d[dcol] > thresh)
    a = int(tab.loc[True, True]) if True in tab.index and True in tab.columns else 0
    b = int(tab.loc[True, False]) if True in tab.index and False in tab.columns else 0
    c = int(tab.loc[False, True]) if False in tab.index and True in tab.columns else 0
    dd = int(tab.loc[False, False]) if False in tab.index and False in tab.columns else 0
    odds, p = stats.fisher_exact([[a, b], [c, dd]])
    pw = a / (a + b) if a + b else np.nan
    pc = c / (c + dd) if c + dd else np.nan
    print(f"  {label} (deteriorated means d > {thresh}):")
    print(f"    warned:   deteriorated {a:2d} not {b:2d}  (share {pw:.2f})")
    print(f"    controls: deteriorated {c:2d} not {dd:2d}  (share {pc:.2f})")
    print(f"    Fisher exact: OR {odds:.2f}, p {p:.3f}")
    return {"a": a, "b": b, "c": c, "d": dd, "share_warned": round(pw, 3),
            "share_controls": round(pc, 3), "fisher_or": round(float(odds), 3),
            "fisher_p": round(float(p), 4)}


eba_d = ebat[have_eba].reset_index()
c3 = {}
c3["eba_gt0"] = contingency(eba_d, "d_share_pp",
                            "EBA defaulted-share change 2021Q4->2025Q2")
c3["eba_gt25bp"] = contingency(eba_d, "d_share_pp",
                               "EBA defaulted-share change, 25bp threshold", 0.25)
silc_d = silct.reset_index().rename(columns={"index": "iso"})
c3["silc_gt0"] = contingency(silc_d, "d_arrears_pp",
                             "SILC arrears change 2021->latest")

# Continuous first cut: warned vs control mean/median change
for name, df, col in (("eba", eba_d, "d_share_pp"), ("silc", silc_d, "d_arrears_pp")):
    w = df[df["warned"]][col].dropna()
    c = df[~df["warned"]][col].dropna()
    u, pu = stats.mannwhitneyu(w, c, alternative="two-sided")
    print(f"  {name}: warned median {w.median():+.2f}pp (n={len(w)}) vs control "
          f"median {c.median():+.2f}pp (n={len(c)}); Mann-Whitney p {pu:.3f}")
    c3[f"{name}_continuous"] = {
        "warned_n": int(len(w)), "warned_median_pp": round(float(w.median()), 3),
        "warned_mean_pp": round(float(w.mean()), 3),
        "control_n": int(len(c)), "control_median_pp": round(float(c.median()), 3),
        "control_mean_pp": round(float(c.mean()), 3),
        "mannwhitney_p": round(float(pu), 4)}

# The confounder: warnings target credit-fuelled booms. Quantify selection on
# 2015-2021 house price growth (prc_hpi_a, 2015=100 so growth = idx2021 - 100).
hpi = eurostat_frame(os.path.join(RAW, "eurostat", "prc_hpi_a.json"), {})
hpi["geo"] = hpi["geo"].replace({"EL": "GR", "UK": "GB"})
hpi = hpi[hpi["geo"].isin(UNIVERSE)]
hpi["time"] = hpi["time"].astype(int)
h21 = hpi[hpi["time"] == 2021].set_index("geo")["value"] - 100.0
h24 = hpi[hpi["time"] == 2024].set_index("geo")["value"]
h21_24 = (h24 / hpi[hpi["time"] == 2021].set_index("geo")["value"] - 1) * 100
boom = pd.DataFrame({"hpi_growth_2015_2021_pct": h21,
                     "hpi_change_2021_2024_pct": h21_24})
boom["warned"] = [i in warned for i in boom.index]
boom.to_csv(os.path.join(PROCESSED, "hpi_boom_correction.csv"))
bw = boom[boom["warned"]]["hpi_growth_2015_2021_pct"].dropna()
bc = boom[~boom["warned"]]["hpi_growth_2015_2021_pct"].dropna()
ub, pb = stats.mannwhitneyu(bw, bc, alternative="two-sided")
print(f"  confounder (boom selection): HPI growth 2015-2021, warned median "
      f"{bw.median():.1f} pct (n={len(bw)}) vs control median {bc.median():.1f} pct "
      f"(n={len(bc)}); Mann-Whitney p {pb:.3f}")
lo, hi = bw.min(), bw.max()
support = bc[(bc >= lo) & (bc <= hi)]
print(f"  matching sketch: warned boom support [{lo:.1f}, {hi:.1f}] pct; "
      f"{len(support)}/{len(bc)} controls inside common support "
      f"({' '.join(sorted(support.index))})")
cw = boom[boom["warned"]]["hpi_change_2021_2024_pct"].dropna()
cc = boom[~boom["warned"]]["hpi_change_2021_2024_pct"].dropna()
print(f"  shock-size conditioner: HPI change 2021-2024, warned median "
      f"{cw.median():+.1f} pct vs control median {cc.median():+.1f} pct")

c3["confounder_boom"] = {
    "hpi_growth_warned_median": round(float(bw.median()), 2),
    "hpi_growth_control_median": round(float(bc.median()), 2),
    "mannwhitney_p": round(float(pb), 4),
    "warned_support": [round(float(lo), 1), round(float(hi), 1)],
    "controls_in_support": int(len(support)),
    "controls_total": int(len(bc)),
    "hpi_corr_2021_24_warned_median": round(float(cw.median()), 2),
    "hpi_corr_2021_24_control_median": round(float(cc.median()), 2),
}
out["checks"]["3_contingency"] = c3

# ---------------------------------------------------------------------------
# Check 4: power / MDE
# ---------------------------------------------------------------------------
print("\n== Check 4: power (MDE at realised group sizes)")
za, zb = stats.norm.ppf(0.975), stats.norm.ppf(0.8)


def mde_prop(n1, n0, p0):
    # Solve (za+zb)^2 * [p1(1-p1)/n1 + p0(1-p0)/n0] = (p1-p0)^2 for p1 > p0.
    grid = np.arange(p0 + 0.001, 1.0, 0.001)
    se = np.sqrt(grid * (1 - grid) / n1 + p0 * (1 - p0) / n0)
    ok = grid[(grid - p0) >= (za + zb) * se]
    return float(ok[0] - p0) if len(ok) else np.nan


pow_out = {}
for name, tab, df_, col in (
        ("eba", c3["eba_gt0"], eba_d, "d_share_pp"),
        ("silc", c3["silc_gt0"], silc_d, "d_arrears_pp")):
    n1 = tab["a"] + tab["b"]
    n0 = tab["c"] + tab["d"]
    p0 = tab["share_controls"]
    mde_p = mde_prop(n1, n0, p0)
    pooled_sd = float(df_[col].dropna().std(ddof=1))
    mde_c = (za + zb) * pooled_sd * np.sqrt(1 / n1 + 1 / n0)
    print(f"  {name}: n_warned {n1}, n_control {n0}")
    print(f"    binary (control deterioration share {p0:.2f}): MDE "
          f"{mde_p:+.2f} i.e. detectable warned share only above {p0 + mde_p:.2f}")
    print(f"    continuous (cross-country sd {pooled_sd:.2f}pp): MDE "
          f"{mde_c:.2f}pp difference in mean change")
    pow_out[name] = {"n_warned": n1, "n_control": n0,
                     "mde_prop": round(mde_p, 3),
                     "sd_pp": round(pooled_sd, 3),
                     "mde_continuous_pp": round(float(mde_c), 3)}

n_rank = len(covered)
rho_mde = (za + zb) / np.sqrt(n_rank - 3)
# WITHDRAWN. The rank power line below is retired with the rest of the
# algebraic power construction; the surviving power statement is the
# simulated injection-recovery curve, not this identity. Retained here so the
# frozen Stage 0 outputs stay reproducible from this source.
print(f"  rank design: n {n_rank} countries -> retired algebraic rank power "
      f"figure {rho_mde:.2f} (withdrawn; the surviving power statement is the "
      f"simulated injection-recovery curve)")
pow_out["rank"] = {"n": n_rank, "min_detectable_rho": round(float(rho_mde), 3)}
out["checks"]["4_power"] = pow_out

# ---------------------------------------------------------------------------
with open(os.path.join(RESULTS, "stage0.json"), "w") as f:
    json.dump(out, f, indent=2, default=str)
print("\nwrote results/stage0.json")
