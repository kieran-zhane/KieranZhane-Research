"""UK-37 G1 revision: censoring-aware Kaplan-Meier time-to-completion for the
US judicial versus non-judicial delay signature.

Two Journal-of-Financial-Stability referees showed that the delay statistic
carried by 03_us_classification.py (the plain median of D180-to-completion
months among COMPLETERS ONLY, 21 vs 11 months) is completer-conditional: it
throws away every right-censored D180 loan (the majority, since
P(completion | D180) is well under a half in both regimes) and so is not a
median time-to-completion at all, and its bootstrap CI is a degenerate
integer-month artefact rather than an interval on the delay ratio.

This script fixes that WITHOUT altering the 03 outputs (kept as a
completer-conditional sensitivity). For every D180 loan it builds a
(duration, event) pair:
  duration = whole months from default_period (the D180-entry month) to
             completion (terminal_zb in {02, 09}) if completed, else to the
             last observed performance month last_reporting (right-censored);
  event    = 1 if completed, else 0.
It estimates the Kaplan-Meier product-limit survival S(t) by hand (numpy
bincount, no new packages) per regime, reads off the KM MEDIAN time to
completion (smallest t with S(t) <= 0.5, or reports it as not-reached with
S_min when the completion curve plateaus above 0.5), and forms the delay
ratio as the ratio of KM medians. Because the median sits in the sparse
right tail, it also reports two censoring-robust magnitudes that do not
depend on the tail: a lower CDF quantile reached in both arms, and the
restricted mean survival time (RMST) to a common horizon. The delay ratio
is bootstrapped DIRECTLY (resample loans within each regime, SEED=0, 2000
draws) so the interval is on the ratio itself. The completions-per-1000-
loan-years post-D180 hazard (a censoring-robust flow rate, judicial vs
non-judicial) is recomputed here for context.

Schemes S0-S5 are exactly as 03 defines them. Output: results/us_km.json
and a run log results/us_km_runlog.txt. Deterministic: a second run gives a
byte-identical JSON.
"""

import io
import json
from contextlib import redirect_stdout

import numpy as np
import pandas as pd

from common37 import (RESULTS, SEED, JUDICIAL, AMBIGUOUS, TERRITORY,
                      load_freddie, months_between)

# ambiguous-state alternative assignment, identical to 03_us_classification.py
ALT_ASSIGN = {"HI": "non_judicial", "MA": "non_judicial", "MD": "judicial",
              "NE": "non_judicial", "RI": "non_judicial"}

N_BOOT = 2000
FALLBACK_Q_CANDIDATES = [0.40, 0.25]  # highest CDF quantile reached in both arms


def classify(fr: pd.DataFrame, scheme: str) -> pd.Series:
    """Regime label per loan, matching 03_us_classification.py exactly.

    Red-team fix (F5). The S1 practice convention assigns Maryland to the
    judicial set and the remaining four ambiguous states to non-judicial.
    The union line below was present in 03_us_classification.py and absent
    here, so Maryland fell through to the default and S1 was computed as a
    byte-identical copy of S3. Restored, and every S1 figure recomputed.
    """
    jud = set(JUDICIAL)
    if scheme == "S1_alt_practice":
        jud = jud | {s for s, a in ALT_ASSIGN.items() if a == "judicial"}
    if scheme == "S2_amb_judicial":
        jud = jud | AMBIGUOUS

    def f(st):
        if st in TERRITORY:
            return "territory"
        if scheme in ("S0_baseline", "S4_ex_covid", "S5_gfc_only") \
                and st in AMBIGUOUS:
            return "ambiguous"
        if scheme == "S1_alt_practice" and st in ALT_ASSIGN \
                and ALT_ASSIGN[st] == "non_judicial":
            return "non_judicial"
        return "judicial" if st in jud else "non_judicial"
    return fr["property_state"].map(f)


# ------------------------------------------------------- Kaplan-Meier by hand
def km_survival(dur: np.ndarray, ev: np.ndarray, T: int) -> np.ndarray:
    """Product-limit S(t) on the integer grid t = 0..T-1 (right-continuous:
    S[t] is the survival probability just after month t). Pure numpy."""
    ec = np.bincount(dur[ev == 1], minlength=T)[:T].astype(float)   # events at t
    tc = np.bincount(dur, minlength=T)[:T].astype(float)            # obs at t
    at_risk = tc[::-1].cumsum()[::-1]                               # n at risk >= t
    haz = np.divide(ec, at_risk, out=np.zeros(T), where=at_risk > 0)
    return np.cumprod(1.0 - haz)


def km_quantile(S: np.ndarray, q: float):
    """Smallest t with CDF(t) = 1 - S(t) >= q, i.e. S(t) <= 1 - q.
    Returns (t, reached_bool)."""
    thr = 1.0 - q
    hit = np.where(S <= thr + 1e-12)[0]
    if len(hit) == 0:
        return None, False
    return int(hit[0]), True


def rmst(S: np.ndarray, tau: int) -> float:
    """Restricted mean survival time to horizon tau: integral_0^tau S(u) du.
    S[t] holds on [t, t+1); the state is fully occupied on [0,1) before any
    event resolves (mass at t=0 is captured by S[0]<1 already). Trapezoid on
    the unit integer grid, capped at tau."""
    tau = int(min(tau, len(S) - 1))
    # S(u)=1 on [0,0) is nil; on [t,t+1) survival = S[t]. Area = sum_{t<tau} S[t].
    return float(S[:tau].sum())


# --------------------------------------------------------------------- driver
def build_arm(d: pd.DataFrame, reg: pd.Series, rg: str):
    g = d[reg == rg]
    dur = months_between(g["default_period"].astype(int),
                         g["last_reporting"].astype(int)).to_numpy().astype(int)
    dur = np.clip(dur, 0, None)
    ev = g["completion"].to_numpy().astype(int)
    return dur, ev


def hazard_per_1000ly(dur: np.ndarray, ev: np.ndarray) -> float:
    """Completions per 1,000 loan-years of post-D180 exposure (03's flow rate;
    exposure clipped at >=1 month exactly as 03 does)."""
    ly = float(np.clip(dur, 1, None).sum()) / 12.0
    return 1000.0 * float(ev.sum()) / ly


def scheme_km(d: pd.DataFrame, scheme: str, T: int):
    reg = classify(d, scheme)
    arms = {}
    for rg in ["judicial", "non_judicial"]:
        dur, ev = build_arm(d, reg, rg)
        S = km_survival(dur, ev, T)
        med_t, med_ok = km_quantile(S, 0.50)
        arms[rg] = {"dur": dur, "ev": ev, "S": S,
                    "n": int(len(dur)), "completions": int(ev.sum()),
                    "km_median": med_t, "median_reached": med_ok,
                    "S_min": float(S.min()),
                    "max_duration": int(dur.max()),
                    "hazard_per_1000ly": hazard_per_1000ly(dur, ev)}
    # common RMST horizon: the min of the two arms' max observed durations, so
    # KM is defined up to tau in both arms (held fixed across bootstrap draws).
    tau = min(arms["judicial"]["max_duration"],
              arms["non_judicial"]["max_duration"])
    # fallback CDF quantile: highest candidate reached in BOTH arms at point est
    fb_q = None
    for q in FALLBACK_Q_CANDIDATES:
        if all(km_quantile(a["S"], q)[1] for a in arms.values()):
            fb_q = q
            break
    return reg, arms, tau, fb_q


def ratio_or_none(a, b):
    if a is None or b is None or b == 0:
        return None
    return a / b


def main():
    fr = load_freddie()
    fr["completion"] = fr["terminal_zb"].isin(["02", "09"])
    d = fr[fr["ever_d180"] & fr["default_period"].notna()].copy()
    print(f"freddie sample: {len(fr):,} loans; "
          f"D180 with default_period: {len(d):,}")

    dp = d["default_period"]
    covid_entry = (dp >= 202004) & (dp <= 202112)
    gfc_entry = (dp >= 200701) & (dp <= 201212)
    scheme_masks = {"S0_baseline": None,
                    "S1_alt_practice": None,
                    "S2_amb_judicial": None,
                    "S3_amb_nonjudicial": None,
                    "S4_ex_covid": ~covid_entry,
                    "S5_gfc_only": gfc_entry}

    T = int(months_between(d["default_period"].astype(int),
                          d["last_reporting"].astype(int)).max()) + 2

    out = {"script": "09_us_km.py", "seed": SEED, "n_boot": N_BOOT,
           "method": ("Kaplan-Meier product-limit time from D180 entry "
                      "(default_period) to completed forced sale "
                      "(terminal_zb in {02,09}); right-censored at "
                      "last_reporting for loans that never complete. Median "
                      "= smallest t with S(t)<=0.5. Delay ratio bootstrapped "
                      "directly by resampling loans within each regime."),
           "sensitivity_note": ("the completer-conditional median in "
                                "results/us_leg.json (21 vs 11 months) is "
                                "retained unchanged as a sensitivity; it is "
                                "NOT censoring-aware and is not the headline"),
           "grid_T_months": T, "schemes": {}}

    rng = np.random.default_rng(SEED)

    for scheme in scheme_masks:
        mask = scheme_masks[scheme]
        ds = d if mask is None else d[mask]
        reg, arms, tau, fb_q = scheme_km(ds, scheme, T)
        j, n = arms["judicial"], arms["non_judicial"]

        # point statistics
        delay_ratio_km = ratio_or_none(j["km_median"], n["km_median"])
        rmst_j, rmst_n = rmst(j["S"], tau), rmst(n["S"], tau)
        rmst_ratio = ratio_or_none(rmst_j, rmst_n)
        fb_j = km_quantile(j["S"], fb_q)[0] if fb_q else None
        fb_n = km_quantile(n["S"], fb_q)[0] if fb_q else None
        fb_ratio = ratio_or_none(fb_j, fb_n)
        haz_ratio = j["hazard_per_1000ly"] / n["hazard_per_1000ly"]

        # ---- direct bootstrap of the ratios (resample loans within regime) --
        med_ratios, fb_ratios, rmst_ratios = [], [], []
        med_reached_both = 0
        for _ in range(N_BOOT):
            bj = _boot_arm(j, T, tau, fb_q, rng)
            bn = _boot_arm(n, T, tau, fb_q, rng)
            mr = ratio_or_none(bj["med"], bn["med"])
            if mr is not None:
                med_ratios.append(mr)
                med_reached_both += 1
            fr_ = ratio_or_none(bj["fb"], bn["fb"])
            if fr_ is not None:
                fb_ratios.append(fr_)
            rmst_ratios.append(bj["rmst"] / bn["rmst"])

        def ci(v):
            if len(v) == 0:
                return [None, None]
            return [round(float(np.quantile(v, 0.025)), 4),
                    round(float(np.quantile(v, 0.975)), 4)]

        rec = {
            "km_median_judicial": j["km_median"],
            "km_median_nonjudicial": n["km_median"],
            "median_reached_judicial": j["median_reached"],
            "median_reached_nonjudicial": n["median_reached"],
            "S_min_judicial": round(j["S_min"], 4),
            "S_min_nonjudicial": round(n["S_min"], 4),
            "max_duration_judicial": j["max_duration"],
            "max_duration_nonjudicial": n["max_duration"],
            "delay_ratio_km": (round(delay_ratio_km, 4)
                               if delay_ratio_km is not None else None),
            "delay_ratio_km_boot95": ci(med_ratios),
            "delay_ratio_km_median_reached_frac_boot":
                round(med_reached_both / N_BOOT, 4),
            "fallback_quantile_used": fb_q,
            "fallback_quantile_month_judicial": fb_j,
            "fallback_quantile_month_nonjudicial": fb_n,
            "fallback_quantile_ratio": (round(fb_ratio, 4)
                                        if fb_ratio is not None else None),
            "fallback_quantile_ratio_boot95": ci(fb_ratios),
            "rmst_horizon_months": int(tau),
            "rmst_judicial": round(rmst_j, 3),
            "rmst_nonjudicial": round(rmst_n, 3),
            "rmst_ratio": round(rmst_ratio, 4),
            "rmst_ratio_boot95": ci(rmst_ratios),
            "hazard_per_1000ly_judicial": round(j["hazard_per_1000ly"], 1),
            "hazard_per_1000ly_nonjudicial": round(n["hazard_per_1000ly"], 1),
            "hazard_ratio_jud_over_nonjud": round(haz_ratio, 4),
            "n_judicial": j["n"], "n_nonjudicial": n["n"],
            "completions_judicial": j["completions"],
            "completions_nonjudicial": n["completions"],
        }
        out["schemes"][scheme] = rec

        mj = f"{j['km_median']}" if j["median_reached"] else \
            f">= {j['max_duration']} not reached (S_min={j['S_min']:.3f})"
        mn = f"{n['km_median']}" if n["median_reached"] else \
            f">= {n['max_duration']} not reached (S_min={n['S_min']:.3f})"
        print(f"\n{scheme}: KM median jud={mj} mo | nonjud={mn} mo")
        print(f"  delay_ratio_km="
              f"{rec['delay_ratio_km']} (boot95 {rec['delay_ratio_km_boot95']}, "
              f"median reached in both in "
              f"{rec['delay_ratio_km_median_reached_frac_boot']*100:.0f}% of draws)")
        print(f"  fallback q{int(fb_q*100)} ratio={rec['fallback_quantile_ratio']} "
              f"(jud {fb_j} vs nonjud {fb_n} mo, boot95 "
              f"{rec['fallback_quantile_ratio_boot95']})")
        print(f"  RMST({tau}mo) ratio={rec['rmst_ratio']} "
              f"(jud {rmst_j:.1f} vs nonjud {rmst_n:.1f} mo, boot95 "
              f"{rec['rmst_ratio_boot95']})")
        print(f"  hazard/1000ly jud={rec['hazard_per_1000ly_judicial']} "
              f"nonjud={rec['hazard_per_1000ly_nonjudicial']} "
              f"ratio={rec['hazard_ratio_jud_over_nonjud']}")

    # least-favourable defensible magnitudes across S0-S3 (classification cuts)
    cls_schemes = ["S0_baseline", "S1_alt_practice", "S2_amb_judicial",
                   "S3_amb_nonjudicial"]
    km_ratios = [out["schemes"][s]["delay_ratio_km"] for s in cls_schemes
                 if out["schemes"][s]["delay_ratio_km"] is not None]
    fb_ratios_cls = [out["schemes"][s]["fallback_quantile_ratio"]
                     for s in cls_schemes
                     if out["schemes"][s]["fallback_quantile_ratio"] is not None]
    rmst_ratios_cls = [out["schemes"][s]["rmst_ratio"] for s in cls_schemes]
    haz_ratios_cls = [out["schemes"][s]["hazard_ratio_jud_over_nonjud"]
                      for s in cls_schemes]
    out["summary_across_classifications"] = {
        "km_median_ratio_range": [min(km_ratios), max(km_ratios)]
        if km_ratios else None,
        "fallback_quantile_ratio_range": [min(fb_ratios_cls), max(fb_ratios_cls)]
        if fb_ratios_cls else None,
        "rmst_ratio_range": [min(rmst_ratios_cls), max(rmst_ratios_cls)],
        "hazard_ratio_range": [min(haz_ratios_cls), max(haz_ratios_cls)],
        "sign_judicial_slower_robust": bool(
            all(r > 1.0 for r in km_ratios) and
            all(r > 1.0 for r in fb_ratios_cls) and
            all(r > 1.0 for r in rmst_ratios_cls) and
            all(r < 1.0 for r in haz_ratios_cls)),
        "note": ("judicial-slower sign is robust iff every classification cut "
                 "gives KM/fallback/RMST ratio > 1 and hazard ratio "
                 "(jud/nonjud completion flow) < 1"),
    }
    s0 = out["schemes"]["S0_baseline"]
    out["least_favourable_defensible_delay"] = {
        "km_median_ratio_S0": s0["delay_ratio_km"],
        "km_median_ratio_boot95_low_S0": s0["delay_ratio_km_boot95"][0],
        "fallback_quantile_ratio_S0": s0["fallback_quantile_ratio"],
        "rmst_ratio_S0": s0["rmst_ratio"],
        "min_km_median_ratio_across_classifications":
            min(km_ratios) if km_ratios else None,
        "statement": ("the censoring-aware KM median time-to-completion is "
                      "longer in judicial states; the least-favourable "
                      "defensible magnitude is the minimum KM-median delay "
                      "ratio across the classification cuts, reported in "
                      "km_median_ratio_range"),
    }

    with open(RESULTS / "us_km.json", "w") as f:
        json.dump(out, f, indent=1)
    print(f"\nwritten: {RESULTS / 'us_km.json'}")
    print("summary across classifications:",
          json.dumps(out["summary_across_classifications"]))
    return out


def _boot_arm(arm, T, tau, fb_q, rng):
    """One bootstrap resample of a regime arm; returns median, fallback
    quantile and RMST for that draw. Resamples loans with replacement."""
    dur, ev = arm["dur"], arm["ev"]
    nloc = len(dur)
    idx = rng.integers(0, nloc, size=nloc)
    S = km_survival(dur[idx], ev[idx], T)
    med = km_quantile(S, 0.50)[0]  # None if not reached in this draw
    fb = km_quantile(S, fb_q)[0] if fb_q else None
    return {"med": med, "fb": fb, "rmst": rmst(S, tau)}


if __name__ == "__main__":
    buf = io.StringIO()
    with redirect_stdout(buf):
        main()
    log = buf.getvalue()
    print(log)
    with open(RESULTS / "us_km_runlog.txt", "w") as f:
        f.write(log)
