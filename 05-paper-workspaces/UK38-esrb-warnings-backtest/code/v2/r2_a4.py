"""A4 vs C4: bank-sample recomposition across EBA transparency vintages.

2021Q4 is carried by TE2022 and 2025Q2 by TE2025, so a country cell aggregates
different reporting banks at the two dates. The outcome is rebuilt on a BALANCED
bank panel: per counterparty country, only banks reporting a non-missing
exposure-class 406 original exposure at BOTH dates.

OVERTURNED if the balanced-panel unconditional mean difference falls below
+0.50 pp, or its label-permutation p rises above 0.10, or fewer than 15
countries survive the balanced panel at 80 pct 2021Q4 mass retention, or the
arrears-side unconditional contrast on the matched country set attains
permutation p below 0.05. WEAKENED if the balanced difference lies in
[0.50, 0.75] pp, or its p lies in [0.05, 0.10].
"""

import os

import numpy as np
import pandas as pd

from r2common import (EBA_RAW, OVER, SEED, SURV, WEAK, admissibility, banner,
                      hodges_lehmann, load_panel, modal, write_part)

EXP_RRE = "406"
VINT = [("TE2022", "TE2022/tr_cre.csv", "22", "202112", "t0"),
        ("TE2025", "TE2025/tr_cre.csv", "25", "202506", "t1")]
NPERM = 100000


def eba_country_map():
    """EBA Country dimension code -> ISO2, read off the TR_Metadata sheet."""
    d = pd.read_excel(os.path.join(EBA_RAW, "TE2025", "TR_Metadata.xlsx"),
                      sheet_name="Country", header=0)
    m = {}
    for _, r in d.iterrows():
        code, iso = str(r["Country"]).strip(), str(r["ISO_code"]).strip()
        if code.isdigit() and len(iso) == 2 and iso.isalpha():
            m.setdefault(code, iso.upper())
    return m


def load_bank_panel(cmap):
    frames = []
    for tag, path, pref, period, date in VINT:
        c = pd.read_csv(os.path.join(EBA_RAW, path), dtype=str,
                        encoding="latin-1",
                        usecols=["LEI_Code", "Period", "Item", "Exposure",
                                 "Country", "Amount"])
        c = c[(c["Period"] == period) & (c["Exposure"] == EXP_RRE)
              & (c["Country"] != "0")
              & (c["Item"].isin([pref + "20505", pref + "20515"]))].copy()
        c["Amount"] = pd.to_numeric(c["Amount"], errors="coerce")
        c["iso"] = c["Country"].map(cmap)
        c = c[c["iso"].notna()]
        c["kind"] = np.where(c["Item"] == pref + "20515", "defaulted", "total")
        g = (c.groupby(["iso", "LEI_Code", "kind"])["Amount"].sum()
             .unstack("kind").reset_index().rename(columns={"LEI_Code": "lei"}))
        g["date"] = date
        frames.append(g)
        print(f"    {tag} {period}: {c['LEI_Code'].nunique()} banks, "
              f"{c['iso'].nunique()} counterparty countries, {len(c):,} rows")
    b = pd.concat(frames, ignore_index=True)
    for k in ("total", "defaulted"):
        if k not in b.columns:
            b[k] = np.nan
    return b[["iso", "lei", "date", "total", "defaulted"]]


def build_outcomes(bank):
    b = bank[bank["total"].notna() & (bank["total"] > 0)].copy()
    b["defaulted"] = b["defaulted"].fillna(0.0)
    unb = (b.groupby(["iso", "date"])[["total", "defaulted"]].sum()
           .assign(share=lambda d: d["defaulted"] / d["total"] * 100))
    have = b.pivot_table(index=["iso", "lei"], columns="date", values="total",
                         aggfunc="sum")
    both = have[have.get("t0").notna() & have.get("t1").notna()].reset_index()
    keys = set(zip(both["iso"], both["lei"]))
    bal = b[[(i, l) in keys for i, l in zip(b["iso"], b["lei"])]]
    balg = (bal.groupby(["iso", "date"])[["total", "defaulted"]].sum()
            .assign(share=lambda d: d["defaulted"] / d["total"] * 100))
    rows = []
    for iso in sorted(set(b["iso"])):
        try:
            u0, u1 = unb.loc[(iso, "t0")], unb.loc[(iso, "t1")]
            b0, b1 = balg.loc[(iso, "t0")], balg.loc[(iso, "t1")]
        except KeyError:
            continue
        rows.append({"iso": iso,
                     "n_banks_balanced": int((both["iso"] == iso).sum()),
                     "mass_retained_t0": float(b0["total"] / u0["total"]),
                     "d_unbalanced_pp": float(u1["share"] - u0["share"]),
                     "d_balanced_pp": float(b1["share"] - b0["share"])})
    return pd.DataFrame(rows).set_index("iso")


def label_perm(y, w, n_perm=NPERM, seed=SEED):
    """Explicit label-permutation test on the warned-minus-control mean
    difference. Two sided on the absolute difference."""
    y = np.asarray(y, float)
    w = np.asarray(w, bool)
    obs = y[w].mean() - y[~w].mean()
    rng = np.random.default_rng(seed)
    n, k = len(y), int(w.sum())
    idx = np.argsort(rng.random((n_perm, n)), axis=1)[:, :k]
    tot = y.sum()
    sw = y[idx].sum(axis=1)
    stat = sw / k - (tot - sw) / (n - k)
    p = (1 + np.sum(np.abs(stat) >= abs(obs) - 1e-12)) / (n_perm + 1)
    return float(obs), float(p)


def _contrast(y, w, n_perm=NPERM):
    y = np.asarray(y, float)
    w = np.asarray(w, bool)
    diff, p = label_perm(y, w, n_perm)
    hl, lo, hi = hodges_lehmann(y[w], y[~w])
    return {"mean_diff_pp": round(diff, 3), "perm_p": round(p, 5),
            "hl_pp": round(hl, 3), "hl_ci95": [round(lo, 3), round(hi, 3)],
            "n_warned": int(w.sum()), "n_control": int((~w).sum())}


def run_a4(bank, arrears, warned_map, n_perm=NPERM):
    out = build_outcomes(bank)
    out = out[out.index.isin(warned_map)]
    out["warned"] = [bool(warned_map[i]) for i in out.index]
    full = _contrast(out["d_balanced_pp"], out["warned"], n_perm)
    m80 = out[out["mass_retained_t0"] >= 0.80]
    sub = (_contrast(m80["d_balanced_pp"], m80["warned"], n_perm)
           if len(m80) > 2 and 0 < m80["warned"].sum() < len(m80) else None)
    unb = _contrast(out["d_unbalanced_pp"], out["warned"], n_perm)

    ar = arrears.reindex(out.index).dropna()
    arr = (_contrast(ar.to_numpy(), [bool(warned_map[i]) for i in ar.index],
                     n_perm) if len(ar) > 4 else None)

    trig, weak = [], []
    if full["mean_diff_pp"] < 0.50:
        trig.append(f"balanced mean difference {full['mean_diff_pp']:+.3f}pp "
                    "< +0.50")
    if full["perm_p"] > 0.10:
        trig.append(f"balanced permutation p {full['perm_p']:.5f} > 0.10")
    if len(m80) < 15:
        trig.append(f"only {len(m80)} countries at 80 pct mass retention < 15")
    if arr is not None and arr["perm_p"] < 0.05:
        trig.append(f"arrears contrast p {arr['perm_p']:.5f} < 0.05")
    if 0.50 <= full["mean_diff_pp"] <= 0.75:
        weak.append(f"balanced difference {full['mean_diff_pp']:+.3f}pp in "
                    "[0.50, 0.75]")
    if 0.05 <= full["perm_p"] <= 0.10:
        weak.append(f"balanced p {full['perm_p']:.5f} in [0.05, 0.10]")
    verdict = OVER if trig else (WEAK if weak else SURV)
    return {"verdict": verdict, "triggers": trig, "weak_flags": weak,
            "n_countries": int(len(out)), "n_countries_80pct": int(len(m80)),
            "balanced": full, "balanced_80pct": sub, "unbalanced": unb,
            "arrears": arr,
            "per_country": {i: {"banks": int(r["n_banks_balanced"]),
                                "mass_ret": round(r["mass_retained_t0"], 3),
                                "d_bal": round(r["d_balanced_pp"], 3),
                                "d_unbal": round(r["d_unbalanced_pp"], 3),
                                "warned": bool(r["warned"])}
                            for i, r in out.iterrows()}}


# ------------------------------------------------------------- controls
def synth_bank(warned_map, seed, true_warned_rise_pp, n_banks=24, n_exit=4,
               base_share=0.06, exposure=1000.0):
    """Two-vintage bank panel. Every bank's true defaulted share is unchanged
    between dates except for the registered true warned rise. In warned
    countries n_exit zero-default banks leave between vintages, so the
    UNBALANCED warned aggregate rises by base_share * n_exit / n_banks =
    +1.00 pp from composition alone while the balanced aggregate shows the true
    rise only. Bank exposures grow idiosyncratically."""
    rng = np.random.default_rng(seed)
    rows = []
    for iso, w in warned_map.items():
        ceff = rng.normal(0.0, 0.004)
        for j in range(n_banks):
            exiter = j < n_exit
            s0 = 0.0 if exiter else max(base_share + ceff
                                        + rng.normal(0, 0.004), 0.0)
            s1 = s0 + (true_warned_rise_pp / 100.0 if w else 0.0)
            e1 = exposure * float(np.exp(rng.normal(0, 0.25)))
            rows.append({"iso": iso, "lei": f"{iso}{j:02d}", "date": "t0",
                         "total": exposure, "defaulted": exposure * s0})
            if not (w and exiter):
                rows.append({"iso": iso, "lei": f"{iso}{j:02d}", "date": "t1",
                             "total": e1, "defaulted": e1 * s1})
    return pd.DataFrame(rows)


def synth_arrears(warned_map, seed, shift, mu, sd):
    rng = np.random.default_rng(seed + 991)
    return pd.Series({i: rng.normal(mu, sd) + (shift if w else 0.0)
                      for i, w in warned_map.items()})


if __name__ == "__main__":
    banner("A4 vs C4: balanced bank panel and the arrears leg")
    panel = load_panel()
    eba = panel[panel["d_share_pp"].notna()]
    warned_map = {i: bool(v) for i, v in eba["warned"].items()}
    mu = float(panel["d_silc_pp"].mean())
    sd = float(panel["d_silc_pp"].std(ddof=1))
    print(f"  {len(warned_map)} estimation countries "
          f"({sum(warned_map.values())} warned); arrears generator mu {mu:.3f} "
          f"sd {sd:.3f}")

    cfb_v, cfa_v, ct_v = [], [], []
    for s in range(21):
        bk_f = synth_bank(warned_map, s, 0.0)
        bk_t = synth_bank(warned_map, s, 1.0)
        ar_flat = synth_arrears(warned_map, s, 0.0, mu, sd)
        ar_shift = synth_arrears(warned_map, s, 1.0, mu, sd)
        cfb_v.append(run_a4(bk_f, ar_flat, warned_map)["verdict"])
        cfa_v.append(run_a4(bk_t, ar_shift, warned_map)["verdict"])
        ct_v.append(run_a4(bk_t, ar_flat, warned_map)["verdict"])
    cfb, cfa, ct = modal(cfb_v), modal(cfa_v), modal(ct_v)
    r0 = run_a4(synth_bank(warned_map, SEED, 0.0),
                synth_arrears(warned_map, SEED, 0.0, mu, sd), warned_map)
    r1 = run_a4(synth_bank(warned_map, SEED, 1.0),
                synth_arrears(warned_map, SEED, 1.0, mu, sd), warned_map)
    r2 = run_a4(synth_bank(warned_map, SEED, 1.0),
                synth_arrears(warned_map, SEED, 0.0, mu, sd), warned_map)
    print(f"  CONTROL-FALSE banking modal {cfb}; seed0 unbalanced "
          f"{r0['unbalanced']['mean_diff_pp']:+.3f}pp balanced "
          f"{r0['balanced']['mean_diff_pp']:+.3f}pp triggers {r0['triggers']}")
    print(f"  CONTROL-FALSE arrears modal {cfa}; seed0 arrears "
          f"{r1['arrears']} triggers {r1['triggers']}")
    print(f"  CONTROL-TRUE  modal {ct}; seed0 balanced "
          f"{r2['balanced']} n80 {r2['n_countries_80pct']} arrears p "
          f"{r2['arrears']['perm_p']} triggers {r2['triggers']}")
    print(f"  CONTROL-TRUE per-seed {ct_v}")
    adm = admissibility(cfb, ct) and cfa == OVER

    print("  loading the real EBA bank-level panel")
    bank = load_bank_panel(eba_country_map())
    real = run_a4(bank, panel["d_silc_pp"], warned_map)
    print(f"  REAL countries {real['n_countries']} (at 80 pct mass "
          f"{real['n_countries_80pct']})")
    print(f"  REAL unbalanced {real['unbalanced']}")
    print(f"  REAL balanced   {real['balanced']}")
    print(f"  REAL bal 80 pct {real['balanced_80pct']}")
    print(f"  REAL arrears    {real['arrears']}")
    print(f"  REAL verdict {real['verdict']} {real['triggers']} "
          f"{real['weak_flags']}")
    for i, r in real["per_country"].items():
        print(f"    {i} {'W' if r['warned'] else 'c'} banks {r['banks']:>3} "
              f"mass {r['mass_ret']:.3f} d_bal {r['d_bal']:+7.3f} "
              f"d_unbal {r['d_unbal']:+7.3f}")
    print(f"  attack_admissible = {adm}")
    write_part("r2_a4", {"attack": "A4", "claim": "C4",
                         "control_false_verdict": cfb,
                         "control_false_banking_seeds": cfb_v,
                         "control_false_arrears_verdict": cfa,
                         "control_false_arrears_seeds": cfa_v,
                         "control_true_verdict": ct, "control_true_seeds": ct_v,
                         "control_false_seed0_banking": r0,
                         "control_false_seed0_arrears": r1,
                         "control_true_seed0": r2,
                         "attack_admissible": adm,
                         "verdict": real["verdict"] if adm else None,
                         "real": real})
