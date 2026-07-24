"""UK-39 G2: the manufactured-break statistic, named here BEFORE computation.

THE STATISTIC (fixed before any break test was run, per the G2 rule):
For each cleared register, ONE clean upgrade-born field was pre-named from the
G1 matrices and the schema chronology, together with the naive user-facing
series a pooled read of the register produces (missing coalesced to
absent/No, exactly what standard pandas/SQL pipelines do):

  Freddie SFLLD   borrower_assistance_status_code, population horizon 2014-01
                  naive series: monthly share of loan-months in an active
                  assistance state (code in {F,R,T})
  HMDA LAR        applicant_age_above_62, born 2018-01 (2015 HMDA rule)
                  naive series: annual share of records with applicant aged
                  62+ (two points, 2017 and 2018; discontinuity only)
  UK EPC          mains_gas_flag, born 2014-12-08 (RdSAP 9.92 go-live)
                  naive series: monthly share of certificates flagged Y
  FR DPE          surface_habitable_logement, born 2021-07 (register
                  re-versioning); naive series: monthly share of certificates
                  carrying the field, generations pooled by exact name

The statistic is the manufactured jump at the documented schema event: the
apparent structural change a naive analyst would report at the birth date,
against a documented true change of ZERO, witnessed within-register wherever
a sibling field predates the birth (Freddie: D90+ share and modification
share; EPC: mainheat_description mains-gas share; DPE: floor area under
either generation's name). The abstract carrier is the LEAST FAVOURABLE
manufactured jump across the clean registers, and the honest global rank of
the birthday break (if a genuine event outranks it, that is reported, not
suppressed).

Battery (all deterministic, SEED=0):
  1. global sup-F single mean-shift test with 15 per cent trimming and its
     top-3 breaks via binary segmentation (min segment 6);
  2. permutation p for the global sup-F (9,999 seeded permutations; a
     permutation null treats the series as exchangeable, which standard
     break tests also assume under H0; serial correlation caveat recorded);
  3. a local sup-F on the +/-36-month window centred on the documented event
     month, with its own permutation p and the local jump (post minus pre
     segment means at the detected break);
  4. the same local test on the witness series, with an MDE at 80 per cent
     power for the witness null (lesson 3f).

Inputs: results/freddie_monthly.json, epc_field_matrix.json,
        dpe_field_matrix.json, hmda_field_matrix.json
Output: results/headline.json
"""
import json
from pathlib import Path

import numpy as np

SEED = 0
B_PERM = 9_999
ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
RES = ROOT / "05-paper-workspaces/UK39-field-birthdays/results"


def supf(y: np.ndarray, trim: float = 0.15, min_seg: int = 6):
    """sup-F for a single mean shift at unknown date; returns (F, k)."""
    n = len(y)
    lo = max(min_seg, int(np.floor(trim * n)))
    hi = n - max(min_seg, int(np.floor(trim * n)))
    if hi <= lo:
        return 0.0, None
    rss0 = float(((y - y.mean()) ** 2).sum())
    best_f, best_k = 0.0, None
    cs = np.cumsum(y)
    cs2 = np.cumsum(y ** 2)
    for k in range(lo, hi):
        n1, n2 = k, n - k
        s1, s2 = cs[k - 1], cs[-1] - cs[k - 1]
        q1, q2 = cs2[k - 1], cs2[-1] - cs2[k - 1]
        rss1 = (q1 - s1 * s1 / n1) + (q2 - s2 * s2 / n2)
        if rss1 <= 0:
            rss1 = 1e-18
        f = (rss0 - rss1) / (rss1 / (n - 2))
        if f > best_f:
            best_f, best_k = f, k
    return best_f, best_k


def perm_p(y: np.ndarray, obs_f: float, rng: np.random.Generator,
           trim: float = 0.15, min_seg: int = 6, b: int = B_PERM) -> float:
    ge = 0
    for _ in range(b):
        f, _k = supf(rng.permutation(y), trim, min_seg)
        if f >= obs_f:
            ge += 1
    return (1 + ge) / (1 + b)


def binseg(y: np.ndarray, depth: int = 2, min_seg: int = 6, offset: int = 0,
           out=None):
    """Binary segmentation, returns [(F, break_index_global)] sorted by F."""
    if out is None:
        out = []
    if len(y) < 2 * min_seg + 2:
        return out
    f, k = supf(y, trim=0.0, min_seg=min_seg)
    if k is None or f <= 0:
        return out
    out.append((f, offset + k))
    if depth > 1:
        binseg(y[:k], depth - 1, min_seg, offset, out)
        binseg(y[k:], depth - 1, min_seg, offset + k, out)
    return sorted(out, key=lambda t: -t[0])


def cusum_stat(y: np.ndarray):
    n = len(y)
    e = y - y.mean()
    sd = e.std(ddof=1)
    if sd == 0:
        return 0.0, None
    w = np.cumsum(e) / (sd * np.sqrt(n))
    k = int(np.argmax(np.abs(w)))
    return float(np.max(np.abs(w))), k


def local_test(months, values, event_month, rng, half=36):
    """sup-F on +/-half months around the event; local jump at the break."""
    idx = months.index(event_month)
    lo, hi = max(0, idx - half), min(len(values), idx + half)
    y = np.asarray(values[lo:hi], dtype=float)
    f, k = supf(y, trim=0.0, min_seg=6)
    p = perm_p(y, f, rng, trim=0.0, min_seg=6)
    if k is None:
        return {"error": "no candidate break"}
    jump = float(y[k:].mean() - y[:k].mean())
    rss = (((y[:k] - y[:k].mean()) ** 2).sum()
           + ((y[k:] - y[k:].mean()) ** 2).sum())
    resid_sd = float(np.sqrt(rss / max(1, len(y) - 2)))
    n1, n2 = k, len(y) - k
    mde80 = 2.8 * resid_sd * np.sqrt(1 / n1 + 1 / n2)
    return {
        "window": [months[lo], months[hi - 1]],
        "sup_F": round(f, 1),
        "perm_p": round(p, 6),
        "break_month": months[lo + k],
        "local_jump_pp": round(100 * jump, 3),
        "pre_mean_pp": round(100 * float(y[:k].mean()), 3),
        "post_mean_pp": round(100 * float(y[k:].mean()), 3),
        "resid_sd_pp": round(100 * resid_sd, 3),
        "mde80_jump_pp": round(100 * float(mde80), 3),
    }


def battery(months, values, event_month, rng, event_label):
    y = np.asarray(values, dtype=float)
    f, k = supf(y)
    p = perm_p(y, f, rng)
    top3 = [(round(fv, 1), months[kk]) for fv, kk in binseg(y, depth=2)[:3]]
    cu, ck = cusum_stat(y)
    ev_idx = months.index(event_month)
    match = [m for _f, m in top3
             if abs(months.index(m) - ev_idx) <= 1]
    return {
        "event_month": event_month, "event": event_label,
        "n_months": len(y),
        "global_supF": round(f, 1), "global_supF_break": months[k],
        "global_perm_p": round(p, 6),
        "top3_breaks_binseg": top3,
        "cusum_stat": round(cu, 2), "cusum_argmax": months[ck],
        "birthday_in_top3_pm1": bool(match),
        "birthday_rank": next((i + 1 for i, (_f, m) in enumerate(top3)
                               if abs(months.index(m) - ev_idx) <= 1), None),
    }


def wilson_upper_zero(n: int, z: float = 1.959964) -> float:
    return (z * z) / (n + z * z)


def main():
    rng = np.random.default_rng(SEED)
    fred = json.loads((RES / "freddie_monthly.json").read_text())
    epc = json.loads((RES / "epc_field_matrix.json").read_text())
    dpe = json.loads((RES / "dpe_field_matrix.json").read_text())
    hmda = json.loads((RES / "hmda_field_matrix.json").read_text())
    out = {"seed": SEED, "permutations": B_PERM, "registers": {}}

    # ---------------- Freddie ----------------
    fm = fred["monthly"]
    months = sorted(m for m in fm["total"] if "200001" <= m <= "202506")
    tot = np.array([fm["total"][m] for m in months], dtype=float)
    assist = np.array([fm["assist_active"].get(m, 0) for m in months],
                      dtype=float)
    d90 = np.array([fm["d90"].get(m, 0) for m in months], dtype=float)
    mod = np.array([fm["mod"].get(m, 0) for m in months], dtype=float)
    naive = (assist / tot).tolist()
    pre_idx = months.index("201401")
    pre_n = int(tot[:pre_idx].sum())
    pre_k = int(assist[:pre_idx].sum())
    reg = {
        "series": "share of loan-months in active assistance (F/R/T), "
                  "27-vintage pool",
        "global_battery": battery(months, naive, "201401", rng,
                                  "borrower_assistance population horizon "
                                  "2014-01 (disclosed in Release 25, "
                                  "September 2020, backfilled to 2014-01)"),
        "local": local_test(months, naive, "201401", rng),
        "pre_birth_zero": {
            "loan_months_2000_01_to_2013_12": pre_n,
            "assist_loan_months": pre_k,
            "wilson95_upper_if_zero": wilson_upper_zero(pre_n),
        },
        "witness_d90_local": local_test(months, (d90 / tot).tolist(),
                                        "201401", rng),
        "witness_mod_local": local_test(months, (mod / tot).tolist(),
                                        "201401", rng),
        "witness_d90_peak": {
            "peak_month": months[int(np.argmax(d90 / tot))],
            "peak_share_pp": round(100 * float((d90 / tot).max()), 2),
            "share_at_201401_pp": round(100 * float((d90 / tot)[pre_idx]), 2),
        },
    }
    out["registers"]["freddie"] = reg
    print("[freddie] done", flush=True)

    # ---------------- UK EPC ----------------
    md = epc["monthly_demo"]
    months = [m for m in md["months"] if md["total"][m] >= 10_000]
    tot = np.array([md["total"][m] for m in months], dtype=float)
    gasY = np.array([md["gas_flag_Y"].get(m, 0) for m in months], dtype=float)
    wit = np.array([md["witness_mains_gas"].get(m, 0) for m in months],
                   dtype=float)
    naive = (gasY / tot).tolist()
    out["registers"]["epc"] = {
        "series": "share of certificates with mains_gas_flag == 'Y', "
                  "full file",
        "global_battery": battery(months, naive, "2014-12", rng,
                                  "RdSAP 9.92 go-live 2014-12-08"),
        "local": local_test(months, naive, "2014-12", rng),
        "witness_gas_local": local_test(months, (wit / tot).tolist(),
                                        "2014-12", rng),
        "witness_gas_level": {
            "mean_2013_pp": round(100 * float(np.mean(
                [w / t for m, w, t in zip(months, wit, tot)
                 if m.startswith("2013")])), 2),
            "mean_2015_pp": round(100 * float(np.mean(
                [w / t for m, w, t in zip(months, wit, tot)
                 if m.startswith("2015")])), 2),
        },
    }
    print("[epc] done", flush=True)

    # ---------------- FR DPE ----------------
    s = dpe["monthly_demo"]["series"]
    old_tot = s["dpe-france"]["total"]
    new_tot = s["dpe03existant"]["total"]
    neuf_tot = s["dpe02neuf"]["total"]
    old_area = s["dpe-france"]["surface_thermique_lot"]
    new_area = s["dpe03existant"]["surface_habitable_logement"]
    neuf_area = s["dpe02neuf"]["surface_habitable_logement"]
    months = sorted(set(old_tot) | set(new_tot) | set(neuf_tot))
    months = [m for m in months
              if (old_tot.get(m, 0) + new_tot.get(m, 0)
                  + neuf_tot.get(m, 0)) >= 10_000 and m <= "2026-06"]
    tot = np.array([old_tot.get(m, 0) + new_tot.get(m, 0)
                    + neuf_tot.get(m, 0) for m in months], dtype=float)
    naive_n = np.array([new_area.get(m, 0) + neuf_area.get(m, 0)
                        for m in months], dtype=float)
    wit_n = naive_n + np.array([old_area.get(m, 0) for m in months],
                               dtype=float)
    out["registers"]["dpe"] = {
        "series": "share of certificates carrying surface_habitable_logement "
                  "(exact-name pooling across generations)",
        "global_battery": battery(months, (naive_n / tot).tolist(), "2021-07",
                                  rng, "register re-versioning 2021-07-01"),
        "local": local_test(months, (naive_n / tot).tolist(), "2021-07", rng),
        "witness_any_area_local": local_test(months, (wit_n / tot).tolist(),
                                             "2021-07", rng),
    }
    print("[dpe] done", flush=True)

    # ---------------- HMDA ----------------
    d = hmda["demo_applicant_age"]
    out["registers"]["hmda"] = {
        "series": d["series"],
        "two_point_discontinuity": True,
        "value_2017": 0.0, "value_2018": d["value_2018"],
        "wilson_95_2018": d["wilson_95_2018"],
        "manufactured_jump_pp": d["manufactured_jump_pp"],
        "note": d["note"],
    }

    # ---------------- headline assembly ----------------
    jumps = {
        "freddie": out["registers"]["freddie"]["local"]["local_jump_pp"],
        "hmda": d["manufactured_jump_pp"],
        "epc": out["registers"]["epc"]["local"]["local_jump_pp"],
        "dpe": out["registers"]["dpe"]["local"]["local_jump_pp"],
    }
    least = min(jumps, key=lambda k: abs(jumps[k]))
    out["headline"] = {
        "statistic": "manufactured-break magnitude at the documented schema "
                     "event, one clean upgrade-born field per register, "
                     "true change zero",
        "manufactured_jumps_pp": jumps,
        "least_favourable_register": least,
        "least_favourable_jump_pp": jumps[least],
    }
    (RES / "headline.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out["headline"], indent=1))
    for r in ("freddie", "epc", "dpe"):
        g = out["registers"][r]["global_battery"]
        l = out["registers"][r]["local"]
        print(f"{r}: top break {g['global_supF_break']} (F={g['global_supF']},"
              f" p={g['global_perm_p']}), birthday rank {g['birthday_rank']}; "
              f"local break {l['break_month']} jump {l['local_jump_pp']} pp "
              f"(p={l['perm_p']})")


if __name__ == "__main__":
    main()
