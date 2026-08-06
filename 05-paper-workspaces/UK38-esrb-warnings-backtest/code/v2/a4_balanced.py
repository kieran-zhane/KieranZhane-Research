"""A4 vs C4: bank-sample recomposition across EBA transparency vintages.

2021Q4 is carried only by TE2022 and 2025Q2 only by TE2025, so the country cell
aggregates different reporting banks at the two dates. The outcome is rebuilt on
a balanced bank panel: per counterparty country, only banks reporting a
non-missing exposure-class 406 original exposure at BOTH dates.

OVERTURNED if the balanced-panel unconditional mean difference falls below
+0.50 pp, or its label-permutation p rises above 0.10, or fewer than 15
countries survive the balanced panel at 80 pct 2021Q4 mass retention, or the
arrears-side unconditional contrast on the matched country set attains
permutation p below 0.05.
"""

import os

import numpy as np
import pandas as pd

from v2common import (EBA_RAW, OVER, SEED, SURV, WEAK, admissibility, banner,
                      fl_permutation_p, hodges_lehmann, load_panel, modal,
                      write_part)

EXP_RRE = "406"
VINT = [("TE2022", "TE2022/tr_cre.csv", "22", "202112", "t0"),
        ("TE2025", "TE2025/tr_cre.csv", "25", "202506", "t1")]
EBA_COUNTRY = {"1": "AT", "2": "BE", "3": "BG", "4": "CY", "5": "CZ", "6": "DK",
               "7": "EE", "8": "FI", "9": "FR", "10": "DE", "11": "GR",
               "12": "HU", "13": "IS", "14": "IE", "15": "IT", "16": "LV",
               "17": "LI", "18": "LT", "19": "LU", "20": "MT", "21": "NL",
               "22": "NO", "23": "PL", "24": "PT", "25": "RO", "26": "SK",
               "27": "SI", "28": "ES", "29": "SE", "30": "GB"}


def load_bank_panel():
    """Bank x country x date exposure and defaulted exposure, class 406."""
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
        c["iso"] = c["Country"].map(EBA_COUNTRY)
        c = c[c["iso"].notna()]
        c["kind"] = np.where(c["Item"] == pref + "20515", "defaulted", "total")
        g = (c.groupby(["iso", "LEI_Code", "kind"])["Amount"].sum()
             .unstack("kind").reset_index())
        g["date"] = date
        g["vintage"] = tag
        frames.append(g)
        print(f"    {tag} {period}: {c['LEI_Code'].nunique()} banks, "
              f"{c['iso'].nunique()} counterparty countries")
    b = pd.concat(frames, ignore_index=True)
    b = b.rename(columns={"LEI_Code": "lei"})
    for k in ("total", "defaulted"):
        if k not in b.columns:
            b[k] = np.nan
    return b[["iso", "lei", "date", "total", "defaulted"]]


def build_outcomes(bank):
    """Unbalanced and balanced country outcomes from a bank-level panel."""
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
        nb = int(((both["iso"] == iso)).sum())
        rows.append({"iso": iso, "n_banks_balanced": nb,
                     "mass_retained_t0": float(b0["total"] / u0["total"]),
                     "d_unbalanced_pp": float(u1["share"] - u0["share"]),
                     "d_balanced_pp": float(b1["share"] - b0["share"])})
    return pd.DataFrame(rows).set_index("iso")


def _contrast(y, w, n_perm=100000):
    beta, se, _, p = fl_permutation_p(np.asarray(y, float),
                                      np.asarray(w, float), None, n_perm=n_perm)
    a = np.asarray(y, float)[np.asarray(w, bool)]
    c = np.asarray(y, float)[~np.asarray(w, bool)]
    hl, lo, hi = hodges_lehmann(a, c)
    return {"mean_diff_pp": round(beta, 3), "se": round(se, 3),
            "perm_p": round(p, 5), "hl_pp": round(hl, 3),
            "hl_ci95": [round(lo, 3), round(hi, 3)],
            "n_warned": int(len(a)), "n_control": int(len(c))}


def run_a4(bank, arrears, warned_map, n_perm=100000):
    out = build_outcomes(bank)
    out["warned"] = [bool(warned_map.get(i, False)) for i in out.index]
    out = out[out.index.isin(warned_map)]
    full = _contrast(out["d_balanced_pp"], out["warned"], n_perm)
    m80 = out[out["mass_retained_t0"] >= 0.80]
    sub = _contrast(m80["d_balanced_pp"], m80["warned"], n_perm) if len(m80) > 2 else None
    unb = _contrast(out["d_unbalanced_pp"], out["warned"], n_perm)

    ar = arrears.reindex(out.index).dropna()
    arw = [bool(warned_map[i]) for i in ar.index]
    arr = _contrast(ar.to_numpy(), arw, n_perm) if len(ar) > 4 else None

    trig, weak = [], []
    if full["mean_diff_pp"] < 0.50:
        trig.append(f"balanced mean difference {full['mean_diff_pp']:+.3f}pp < +0.50")
    if full["perm_p"] > 0.10:
        trig.append(f"balanced permutation p {full['perm_p']:.4f} > 0.10")
    if len(m80) < 15:
        trig.append(f"only {len(m80)} countries at 80 pct mass retention < 15")
    if arr is not None and arr["perm_p"] < 0.05:
        trig.append(f"arrears contrast p {arr['perm_p']:.4f} < 0.05")
    if 0.50 <= full["mean_diff_pp"] <= 0.75:
        weak.append(f"balanced difference {full['mean_diff_pp']:+.3f}pp in [0.50, 0.75]")
    if 0.05 <= full["perm_p"] <= 0.10:
        weak.append(f"balanced p {full['perm_p']:.4f} in [0.05, 0.10]")
    verdict = OVER if trig else (WEAK if weak else SURV)
    return {"verdict": verdict, "triggers": trig, "weak_flags": weak,
            "n_countries": int(len(out)), "n_countries_80pct": int(len(m80)),
            "balanced": full, "balanced_80pct": sub, "unbalanced": unb,
            "arrears": arr,
            "per_country": {i: {"banks": int(r["n_banks_balanced"]),
                                "mass_ret": round(r["mass_retained_t0"], 3),
                                "d_bal": round(r["d_balanced_pp"], 3),
                                "d_unbal": round(r["d_unbalanced_pp"], 3)}
                            for i, r in out.iterrows()}}


def synth_bank(warned_map, seed, true_warned_rise_pp, n_banks=24, n_exit=4,
               base_share=0.06, exposure=1000.0):
    """Two-vintage bank panel. Bank default shares are unchanged between dates
    except for the registered true warned rise; in warned countries n_exit
    zero-default banks leave, so the UNBALANCED warned aggregate rises by about
    +1 pp from composition alone. Bank exposures grow idiosyncratically."""
    rng = np.random.default_rng(seed)
    rows = []
    for iso, w in warned_map.items():
        ceff = rng.normal(0.0, 0.004)
        for j in range(n_banks):
            exiter = j < n_exit
            s0 = 0.0 if exiter else max(base_share + ceff + rng.normal(0, 0.004), 0.0)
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
    print(f"  arrears generator: mu {mu:.3f} sd {sd:.3f} (realised d_silc_pp)")

    NP = 20000
    cf_bank_v, cf_arr_v, ct_v = [], [], []
    for s in range(21):
        bk_f = synth_bank(warned_map, s, 0.0)
        bk_t = synth_bank(warned_map, s, 1.0)
        ar_flat = synth_arrears(warned_map, s, 0.0, mu, sd)
        ar_shift = synth_arrears(warned_map, s, 1.0, mu, sd)
        cf_bank_v.append(run_a4(bk_f, ar_flat, warned_map, NP)["verdict"])
        cf_arr_v.append(run_a4(bk_t, ar_shift, warned_map, NP)["verdict"])
        ct_v.append(run_a4(bk_t, ar_flat, warned_map, NP)["verdict"])
    cfb, cfa, ct = modal(cf_bank_v), modal(cf_arr_v), modal(ct_v)
    r0 = run_a4(synth_bank(warned_map, SEED, 0.0),
                synth_arrears(warned_map, SEED, 0.0, mu, sd), warned_map, NP)
    r1 = run_a4(synth_bank(warned_map, SEED, 1.0),
                synth_arrears(warned_map, SEED, 1.0, mu, sd), warned_map, NP)
    r2 = run_a4(synth_bank(warned_map, SEED, 1.0),
                synth_arrears(warned_map, SEED, 0.0, mu, sd), warned_map, NP)
    print(f"  CONTROL-FALSE banking modal {cfb}; seed0 unbalanced "
          f"{r0['unbalanced']['mean_diff_pp']:+.3f}pp balanced "
          f"{r0['balanced']['mean_diff_pp']:+.3f}pp triggers {r0['triggers']}")
    print(f"  CONTROL-FALSE arrears modal {cfa}; seed0 arrears p "
          f"{r1['arrears']['perm_p']} triggers {r1['triggers']}")
    print(f"  CONTROL-TRUE  modal {ct}; seed0 balanced "
          f"{r2['balanced']['mean_diff_pp']:+.3f}pp p "
          f"{r2['balanced']['perm_p']} n80 {r2['n_countries_80pct']} "
          f"arrears p {r2['arrears']['perm_p']} triggers {r2['triggers']}")
    adm = admissibility(cfb, ct) and cfa == OVER
    print(f"  attack_admissible = {adm}")

    print("  loading real EBA bank-level panel")
    bank = load_bank_panel()
    arrears = panel["d_silc_pp"]
    real = run_a4(bank, arrears, warned_map)
    print(f"  REAL countries {real['n_countries']} "
          f"(at 80 pct mass: {real['n_countries_80pct']})")
    print(f"  REAL unbalanced {real['unbalanced']}")
    print(f"  REAL balanced   {real['balanced']}")
    print(f"  REAL bal 80 pct {real['balanced_80pct']}")
    print(f"  REAL arrears    {real['arrears']}")
    print(f"  REAL verdict {real['verdict']} {real['triggers']} {real['weak_flags']}")
    for i, r in real["per_country"].items():
        print(f"    {i} banks {r['banks']:>3} mass {r['mass_ret']:.3f} "
              f"d_bal {r['d_bal']:+7.3f} d_unbal {r['d_unbal']:+7.3f}")

    write_part("a4", {"attack": "A4", "claim": "C4",
                      "control_false_verdict": cfb,
                      "control_false_banking_seeds": cf_bank_v,
                      "control_false_arrears_verdict": cfa,
                      "control_false_arrears_seeds": cf_arr_v,
                      "control_true_verdict": ct, "control_true_seeds": ct_v,
                      "control_false_seed0_banking": r0,
                      "control_false_seed0_arrears": r1,
                      "control_true_seed0": r2,
                      "attack_admissible": adm,
                      "verdict": real["verdict"] if adm else None,
                      "real": real})
