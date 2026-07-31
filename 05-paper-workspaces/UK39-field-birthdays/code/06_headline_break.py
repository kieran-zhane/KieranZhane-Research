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

Battery (all deterministic, SEED=0), 15 per cent trimming (Andrews) applied
CONSISTENTLY to the global, binary-segmentation and local sup-F calls:
  1. global (root) sup-F single mean-shift test and the OLS-CUSUM, both on the
     FULL sample -> the DOMINANT break by a standard detector;
  2. binary segmentation reported in DETECTION order (root split first, then
     recursive child splits), with each F LABELLED by the subsample it was
     computed on and that subsample's residual sd. Cross-recursion-level F
     values are NOT comparable (a child F sits on a smaller residual sd than
     the root), so the battery does NOT rank breaks by raw F across levels;
  3. permutation p for the global sup-F (9,999 seeded permutations; a
     permutation null treats the series as exchangeable, which standard
     break tests also assume under H0; serial correlation caveat recorded,
     and a HAC/asymptotic robustness check is in 10_robustness_sc.py;
     NOTE: the permutation p is degenerate for the EPC, DPE and NL series,
     which attain the permutation supremum exactly. See
     9x_redteam_fixes.py, fix5_minor_corrections.permutation_p_degeneracy);
  4. a local sup-F on the +/-36-month window centred on the documented event
     month, with its own permutation p and the local jump (post minus pre
     segment means at the detected break) -- this locates and SIZES the
     birthday break even when it is a SECONDARY break globally;
  5. the same local test on the witness series, with an MDE at 80 per cent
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


def binseg(y: np.ndarray, months, min_seg: int = 6, trim: float = 0.15,
           offset: int = 0, level: int = 0, max_level: int = 1, out=None):
    """Binary segmentation in DETECTION order (root split first, then children).

    Returns a list of dicts, each recording the split's F, break month, the
    SUBSAMPLE it was computed on and that subsample's residual sd. F values are
    deliberately NOT sorted across recursion levels: a child-segment F is
    computed on a smaller residual sd than the root and is not comparable to
    it. Trimming matches the global battery (15 per cent, Andrews) so that the
    root split reproduces the global single-shift sup-F exactly.
    """
    if out is None:
        out = []
    n = len(y)
    if n < 2 * min_seg + 2:
        return out
    f, k = supf(y, trim=trim, min_seg=min_seg)
    if k is None or f <= 0:
        return out
    gk = offset + k
    rss1 = (((y[:k] - y[:k].mean()) ** 2).sum()
            + ((y[k:] - y[k:].mean()) ** 2).sum())
    resid_sd = float(np.sqrt(rss1 / max(1, n - 2)))
    out.append({
        "detection_order": len(out) + 1,
        "recursion_level": level,          # 0 = root split on the full sample
        "break_month": months[gk],
        "F": round(float(f), 1),
        "subsample": [months[offset], months[offset + n - 1]],
        "subsample_n_months": n,
        "subsample_resid_sd_pp": round(100 * resid_sd, 3),
    })
    if level < max_level:
        binseg(y[:k], months, min_seg, trim, offset, level + 1, max_level, out)
        binseg(y[k:], months, min_seg, trim, offset + k, level + 1, max_level,
               out)
    return out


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
    # 15 per cent trimming (Andrews), consistent with the global battery
    f, k = supf(y, trim=0.15, min_seg=6)
    p = perm_p(y, f, rng, trim=0.15, min_seg=6)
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
    """Honest single-break battery.

    Reports the DOMINANT break (full-sample single-shift sup-F + OLS-CUSUM)
    and the binary-segmentation splits in DETECTION order with per-subsample F
    labels. It does NOT rank breaks by raw F across recursion levels, and it
    does NOT claim the birthday "outranks" a genuine break: whether the
    birthday is the dominant break is stated as a boolean, and where the
    birthday only appears as a child split, that split's F is flagged as
    computed on a subsample and therefore not comparable to the root F. The
    birthday is located and SIZED separately by the local sup-F (see main()).
    """
    y = np.asarray(values, dtype=float)
    f, k = supf(y)                       # root single-shift sup-F, 15% trim
    p = perm_p(y, f, rng)
    bs = binseg(y, months, trim=0.15)
    cu, ck = cusum_stat(y)
    ev_idx = months.index(event_month)
    root_break = months[k]
    birthday_is_dominant = abs(k - ev_idx) <= 1
    bday_node = next(
        (d for d in bs
         if abs(months.index(d["break_month"]) - ev_idx) <= 1), None)
    if bday_node is None:
        bday_summary = None
    else:
        lvl = bday_node["recursion_level"]
        bday_summary = {
            "recursion_level": lvl,
            "F_on_subsample": bday_node["F"],
            "subsample": bday_node["subsample"],
            "subsample_resid_sd_pp": bday_node["subsample_resid_sd_pp"],
            "interpretation": (
                "root split (level 0): the birthday IS the dominant break by "
                "binary segmentation" if lvl == 0 else
                "child split (level %d): this F is computed on the subsample "
                "above (smaller residual sd than the full sample) and is NOT "
                "comparable to the root single-shift F; the birthday is a "
                "SECONDARY break, not the dominant one" % lvl),
        }
    return {
        "event_month": event_month, "event": event_label,
        "n_months": len(y),
        "detector_note": "single-shift sup-F and OLS-CUSUM are computed on the "
                         "FULL sample and give the DOMINANT break; binary-"
                         "segmentation F values are computed on different "
                         "subsamples per recursion level and are NOT comparable "
                         "across levels",
        "dominant_break": root_break,
        "dominant_break_detectors": "single-shift sup-F (15% trim) and the "
                                    "root split of binary segmentation",
        "root_single_shift_supF": round(f, 1),
        "root_single_shift_break": root_break,
        "root_single_shift_perm_p": round(p, 6),
        "cusum_stat": round(cu, 2), "cusum_argmax": months[ck],
        "binseg_detection_order": bs,
        "birthday_is_dominant_break": bool(birthday_is_dominant),
        "birthday_binseg_node": bday_summary,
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
    # Honest detector reading for Freddie: the birthday is a well-detected
    # SECONDARY break, not the dominant one under any standard detector. The
    # F=1280 that a naive binseg reader would quote is a PRE-COVID CHILD-segment
    # F (small subsample residual sd); the dominant break is the 2020 COVID
    # surge. What surfaces the birthday is the schema chronology, not an F rank.
    gb = reg["global_battery"]
    reg["detector_reading"] = {
        "dominant_break": gb["dominant_break"],
        "dominant_break_supF": gb["root_single_shift_supF"],
        "dominant_break_detectors": "single-shift sup-F (2020-04), OLS-CUSUM "
                                    "(2020-03) and the binseg root split "
                                    "(2020-04) all pick the 2020 COVID "
                                    "assistance surge",
        "cusum_argmax": gb["cusum_argmax"],
        "birthday_break": reg["local"]["break_month"],
        "birthday_local_supF": reg["local"]["sup_F"],
        "birthday_is_dominant_break": gb["birthday_is_dominant_break"],
        "birthday_binseg_node": gb["birthday_binseg_node"],
        "reading": "no standard detector ranks the birthday first. Single-shift "
                   "sup-F, OLS-CUSUM and the binseg ROOT split all name the "
                   "2020 COVID surge as the dominant Freddie break (root sup-F "
                   f"{gb['root_single_shift_supF']} at {gb['dominant_break']}, "
                   f"CUSUM peak {gb['cusum_argmax']}). The birthday (2014-02) "
                   f"is a strong SECONDARY break (local sup-F "
                   f"{reg['local']['sup_F']}); the F=1280 seen for it in binary "
                   "segmentation is a CHILD-segment F computed on the pre-COVID "
                   "subsample (residual sd ~0.044pp, ~13x smaller than the "
                   "full-sample ~0.559pp), and cross-recursion-level F values "
                   "are not comparable. It is the schema chronology, not any "
                   "F-ranking, that surfaces the birthday.",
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
        print(f"{r}: dominant break {g['dominant_break']} "
              f"(root sup-F={g['root_single_shift_supF']}, "
              f"p={g['root_single_shift_perm_p']}, CUSUM {g['cusum_argmax']}), "
              f"birthday_is_dominant={g['birthday_is_dominant_break']}; "
              f"local break {l['break_month']} local sup-F {l['sup_F']} "
              f"jump {l['local_jump_pp']} pp (p={l['perm_p']})")


if __name__ == "__main__":
    main()
