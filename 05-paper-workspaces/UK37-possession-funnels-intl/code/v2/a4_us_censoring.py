"""ATTACK A4, adversarial protocol v2, implemented exactly as registered.

Confound: differential right-censoring, non-random portfolio exit and
classification choice in the United States cell.

POSITIVE CONTROLS RUN FIRST.
"""

import json

import numpy as np
import pandas as pd

import v2common as V

SEED = 0
H_MONTHS = 60
FORCED = ("02", "09")
AMBIG_EXIT = ("03", "15", "16", "96")
N_PERM = 1000


def km_median(dur, event):
    """Kaplan-Meier median time to event; nan if the curve never reaches 0.5."""
    dur = np.asarray(dur, dtype=float)
    event = np.asarray(event, dtype=bool)
    order = np.argsort(dur, kind="stable")
    dur, event = dur[order], event[order]
    t_un = np.unique(dur)
    S, med = 1.0, np.nan
    n = len(dur)
    at_risk = n
    for t in t_un:
        m = dur == t
        d = int(event[m].sum())
        if at_risk <= 0:
            break
        if d > 0:
            S *= (1.0 - d / at_risk)
            if np.isnan(med) and S <= 0.5:
                med = float(t)
        at_risk -= int(m.sum())
    return med, float(1 - S)


def classify(states, scheme, cls):
    """Regime per loan under one of the four registered ambiguous-state
    assignments."""
    jud = set(cls[cls["gk2011_class"] == "judicial"]["state"])
    amb = set(cls[cls["gk2011_class"] == "ambiguous"]["state"])
    alt = dict(zip(cls["state"], cls["alt_assignment"]))
    out = np.where(np.isin(states, list(jud)), "judicial", "non_judicial")
    if scheme == "amb_judicial":
        out = np.where(np.isin(states, list(amb)), "judicial", out)
    elif scheme == "amb_non_judicial":
        out = np.where(np.isin(states, list(amb)), "non_judicial", out)
    elif scheme == "amb_excluded":
        out = np.where(np.isin(states, list(amb)), "excluded", out)
    elif scheme == "amb_alt_assignment":
        a = np.array([alt.get(s, "") for s in states])
        out = np.where(np.isin(states, list(amb)), a, out)
    else:
        raise ValueError(scheme)
    out = np.where(np.isin(states, list(V.TERRITORY)), "excluded", out)
    return out


def a4_core(df, cls, log, label, entry_years=None):
    """The full registered A4 computation on one loan-level frame.

    df columns: property_state, entry (yyyymm), terminal_zb (str or 'NA'),
    last_reporting (yyyymm).
    """
    panel_end = int(df["last_reporting"].max())
    pe_idx = panel_end // 100 * 12 + panel_end % 100
    df = df.copy()
    df["entry_idx"] = df["entry"] // 100 * 12 + df["entry"] % 100
    df["term_idx"] = df["last_reporting"] // 100 * 12 + df["last_reporting"] % 100
    df["months"] = df["term_idx"] - df["entry_idx"]
    df["entry_year"] = df["entry"] // 100
    df["is_forced"] = df["terminal_zb"].isin(FORCED)
    df["forced_60"] = df["is_forced"] & (df["months"] <= H_MONTHS)
    df["ambiguous"] = (df["terminal_zb"].isin(AMBIG_EXIT)
                       | ((df["terminal_zb"] == "NA")
                          & (df["term_idx"] < df["entry_idx"] + H_MONTHS)))
    eq = df[df["entry_idx"] <= pe_idx - H_MONTHS].copy()
    log(f"\n--- A4 {label} ---")
    log(f"panel end {panel_end}; {len(df):,} severity entrants, "
        f"{len(eq):,} with at least {H_MONTHS} months of follow-up")

    out = {"label": label, "panel_end": panel_end,
           "n_entrants": int(len(df)), "n_equalised": int(len(eq)),
           "schemes": {}}

    # uncorrected lifetime estimator, for reference (all entrants, no
    # follow-up equalisation), on the baseline ambiguous-state treatment
    base = classify(df["property_state"].values, "amb_excluded", cls)
    unc = {}
    for g in ["judicial", "non_judicial"]:
        m = base == g
        med, _ = km_median(df.loc[m, "months"], df.loc[m, "is_forced"])
        cc = df.loc[m & df["is_forced"], "months"]
        unc[g] = {"km_median_months": med,
                  "completer_median_months": float(np.median(cc)) if len(cc) else np.nan,
                  "p_forced_lifetime": float(df.loc[m, "is_forced"].mean()),
                  "n": int(m.sum())}
    unc["duration_ratio_km"] = (unc["judicial"]["km_median_months"]
                                / unc["non_judicial"]["km_median_months"]
                                if unc["non_judicial"]["km_median_months"] else np.nan)
    unc["duration_ratio_completer"] = (
        unc["judicial"]["completer_median_months"]
        / unc["non_judicial"]["completer_median_months"]
        if unc["non_judicial"]["completer_median_months"] else np.nan)
    unc["level_gap_pp"] = 100 * (unc["judicial"]["p_forced_lifetime"]
                                 - unc["non_judicial"]["p_forced_lifetime"])
    log(f"uncorrected lifetime estimator (no follow-up equalisation): "
        f"KM median {unc['judicial']['km_median_months']} vs "
        f"{unc['non_judicial']['km_median_months']} months, ratio "
        f"{unc['duration_ratio_km']:.3f}; lifetime P(forced) "
        f"{unc['judicial']['p_forced_lifetime']:.4f} vs "
        f"{unc['non_judicial']['p_forced_lifetime']:.4f}, gap "
        f"{unc['level_gap_pp']:+.2f} points")
    out["uncorrected"] = unc

    for scheme in ["amb_judicial", "amb_non_judicial", "amb_excluded",
                   "amb_alt_assignment"]:
        eq["regime"] = classify(eq["property_state"].values, scheme, cls)
        e = eq[eq["regime"].isin(["judicial", "non_judicial"])]
        yrs = sorted(entry_years or e["entry_year"].unique())
        rows = []
        for y in yrs:
            s = e[e["entry_year"] == y]
            if len(s) == 0:
                continue
            r = {"entry_year": int(y)}
            for g, tag in [("judicial", "jud"), ("non_judicial", "non")]:
                m = s["regime"] == g
                f = s.loc[m & s["forced_60"], "months"]
                r[f"n_{tag}"] = int(m.sum())
                r[f"n_forced_{tag}"] = int(len(f))
                r[f"med_{tag}"] = float(np.median(f)) if len(f) else np.nan
                r[f"p75_{tag}"] = float(np.percentile(f, 75)) if len(f) else np.nan
                d = np.minimum(s.loc[m, "months"], H_MONTHS)
                ev = s.loc[m, "forced_60"]
                km, _ = km_median(d, ev)
                r[f"km_{tag}"] = km
                # competing-risk extremes
                amb = s.loc[m, "ambiguous"]
                r[f"p_b_{tag}"] = float(s.loc[m, "forced_60"].mean())
                r[f"p_a_{tag}"] = float((s.loc[m, "forced_60"] | amb).mean())
                r[f"amb_share_{tag}"] = float(amb.mean())
            r["dur_ratio"] = (r["med_jud"] / r["med_non"]
                              if r["med_non"] and r["med_non"] > 0 else np.nan)
            r["dur_ratio_km"] = (r["km_jud"] / r["km_non"]
                                 if r["km_non"] and r["km_non"] > 0 else np.nan)
            r["level_diff_a_pp"] = 100 * (r["p_a_jud"] - r["p_a_non"])
            r["level_diff_b_pp"] = 100 * (r["p_b_jud"] - r["p_b_non"])
            r["sign_flip"] = bool(np.sign(r["level_diff_a_pp"])
                                  != np.sign(r["level_diff_b_pp"]))
            rows.append(r)
        cov = [r for r in rows if np.isfinite(r["dur_ratio"])]
        n = len(cov)
        n_dur_below = sum(1 for r in cov if r["dur_ratio"] < 1.25)
        n_dur_below_km = sum(1 for r in cov
                             if np.isfinite(r["dur_ratio_km"]) and r["dur_ratio_km"] < 1.25)
        n_flip = sum(1 for r in cov if r["sign_flip"])
        n_big = sum(1 for r in cov if abs(r["level_diff_b_pp"]) > 10.0)
        sc = {"per_year": rows, "n_covered": n,
              "frac_dur_ratio_below_1p25": (n_dur_below / n) if n else np.nan,
              "frac_dur_ratio_km_below_1p25": (n_dur_below_km / n) if n else np.nan,
              "frac_level_sign_flip": (n_flip / n) if n else np.nan,
              "frac_level_gap_above_10pp": (n_big / n) if n else np.nan,
              "n_dur_below": n_dur_below, "n_flip": n_flip, "n_big": n_big}
        out["schemes"][scheme] = sc
        log(f"\nscheme {scheme}: {n} severity-entry years")
        log(f"{'year':>6} {'n jud':>8} {'n non':>8} {'med jud':>8} {'med non':>8} "
            f"{'ratio':>7} {'kmratio':>8} {'lvl(b)pp':>9} {'lvl(a)pp':>9} {'flip':>5}")
        for r in rows:
            log(f"{r['entry_year']:>6} {r['n_jud']:>8,} {r['n_non']:>8,} "
                f"{r['med_jud']:>8.1f} {r['med_non']:>8.1f} "
                f"{r['dur_ratio']:>7.3f} {r['dur_ratio_km']:>8.3f} "
                f"{r['level_diff_b_pp']:>9.2f} {r['level_diff_a_pp']:>9.2f} "
                f"{str(r['sign_flip']):>5}")
        log(f"  duration ratio < 1.25 in {n_dur_below}/{n} years "
            f"({sc['frac_dur_ratio_below_1p25']:.1%}); "
            f"KM form {n_dur_below_km}/{n}")
        log(f"  level sign flips between competing-risk extremes in "
            f"{n_flip}/{n} years ({sc['frac_level_sign_flip']:.1%})")
        log(f"  |level difference| above 10 points under the central "
            f"treatment in {n_big}/{n} years ({sc['frac_level_gap_above_10pp']:.1%})")
    return out, eq


def loso(eq, cls, log):
    """Leave-one-state-out over every state contributing more than 5 per cent
    of severity entries in either class."""
    eq = eq.copy()
    eq["regime"] = classify(eq["property_state"].values, "amb_excluded", cls)
    e = eq[eq["regime"].isin(["judicial", "non_judicial"])]
    share = (e.groupby(["regime", "property_state"]).size()
             / e.groupby("regime").size())
    big = sorted({s for (_, s), v in share.items() if v > 0.05})

    def dur_ratio(d):
        out = {}
        for g in ["judicial", "non_judicial"]:
            f = d.loc[(d["regime"] == g) & d["forced_60"], "months"]
            out[g] = float(np.median(f)) if len(f) else np.nan
        return out["judicial"] / out["non_judicial"] if out["non_judicial"] else np.nan

    base = dur_ratio(e)
    res = {"states_above_5pc": big, "baseline_duration_ratio": base, "loso": {}}
    log(f"\nleave-one-state-out, states above 5 per cent of entries in either "
        f"class: {big}; baseline pooled duration ratio {base:.4f}")
    worst = 0.0
    for s in big:
        r = dur_ratio(e[e["property_state"] != s])
        rel = abs(r - base) / base if base else np.nan
        res["loso"][s] = {"duration_ratio": float(r), "rel_change": float(rel)}
        worst = max(worst, rel)
        log(f"  drop {s}: ratio {r:.4f} ({rel:+.2%})")
    res["max_rel_change"] = float(worst)
    res["moves_more_than_25pc"] = bool(worst > 0.25)
    return res


def permutation_control(eq, cls, log, n_perm=N_PERM, seed=SEED):
    """Registered second control: permute judicial and non-judicial state
    labels, holding state-level sample sizes fixed."""
    rng = np.random.default_rng(seed)
    eq = eq.copy()
    eq["regime"] = classify(eq["property_state"].values, "amb_excluded", cls)
    e = eq[eq["regime"].isin(["judicial", "non_judicial"])].copy()
    states = sorted(e["property_state"].unique())
    n_jud = e.loc[e["regime"] == "judicial", "property_state"].nunique()
    med_by_state = {s: e.loc[(e["property_state"] == s) & e["forced_60"], "months"].values
                    for s in states}
    forced_by_state = {s: e.loc[e["property_state"] == s, "forced_60"].values
                       for s in states}
    obs_r, obs_l = None, None

    def stat(jset):
        a = np.concatenate([med_by_state[s] for s in states if s in jset])
        b = np.concatenate([med_by_state[s] for s in states if s not in jset])
        fa = np.concatenate([forced_by_state[s] for s in states if s in jset])
        fb = np.concatenate([forced_by_state[s] for s in states if s not in jset])
        r = np.median(a) / np.median(b) if len(a) and len(b) and np.median(b) else np.nan
        return r, 100 * (fa.mean() - fb.mean())

    obs_j = set(e.loc[e["regime"] == "judicial", "property_state"].unique())
    obs_r, obs_l = stat(obs_j)
    nr, nl = [], []
    for _ in range(n_perm):
        j = set(rng.choice(states, n_jud, replace=False))
        r, l = stat(j)
        nr.append(r)
        nl.append(l)
    nr, nl = np.array(nr), np.array(nl)
    log(f"\npermutation control ({n_perm} draws, SEED=0): observed pooled "
        f"duration ratio {obs_r:.4f} against null mean {np.nanmean(nr):.4f} "
        f"[{np.nanquantile(nr, 0.025):.4f}, {np.nanquantile(nr, 0.975):.4f}], "
        f"p={float(np.nanmean(nr >= obs_r)):.4f}")
    log(f"observed pooled level difference {obs_l:+.3f} points against null "
        f"mean {np.nanmean(nl):+.3f} "
        f"[{np.nanquantile(nl, 0.025):+.3f}, {np.nanquantile(nl, 0.975):+.3f}], "
        f"p={float(np.nanmean(np.abs(nl) >= abs(obs_l))):.4f}")
    return {"observed_duration_ratio": float(obs_r),
            "observed_level_diff_pp": float(obs_l),
            "null_duration_ratio_mean": float(np.nanmean(nr)),
            "null_duration_ratio_q025": float(np.nanquantile(nr, 0.025)),
            "null_duration_ratio_q975": float(np.nanquantile(nr, 0.975)),
            "p_duration": float(np.nanmean(nr >= obs_r)),
            "null_level_diff_mean": float(np.nanmean(nl)),
            "p_level_abs": float(np.nanmean(np.abs(nl) >= abs(obs_l)))}


def a4_verdict(res, loso_res=None):
    over, weak = [], []
    for sc, d in res["schemes"].items():
        if d["frac_dur_ratio_below_1p25"] > 0.5:
            over.append(f"duration ratio below 1.25 in more than 50 per cent of "
                        f"severity-entry years under {sc}")
        elif d["n_dur_below"] >= 1:
            weak.append(f"duration ratio below 1.25 in {d['n_dur_below']} of "
                        f"{d['n_covered']} years under {sc}")
    base = res["schemes"]["amb_excluded"]
    if base["frac_level_sign_flip"] > 0.5:
        over.append("level sign flips between competing-risk extremes in more "
                    "than 50 per cent of severity-entry years")
    elif base["n_flip"] >= 1:
        weak.append(f"level sign flips in {base['n_flip']} of "
                    f"{base['n_covered']} years")
    if base["frac_level_gap_above_10pp"] > 0.5:
        over.append("absolute level difference above 10 points in more than 50 "
                    "per cent of severity-entry years under the central "
                    "competing-risk treatment")
    elif base["n_big"] >= 1:
        weak.append(f"absolute level difference above 10 points in "
                    f"{base['n_big']} of {base['n_covered']} years")
    if loso_res and loso_res.get("moves_more_than_25pc"):
        weak.append(f"leave-one-state-out moves the duration ratio by "
                    f"{loso_res['max_rel_change']:.1%} for a single state")
    if over:
        return "OVERTURNED", over
    if weak:
        return "WEAKENED", weak
    return "SURVIVES", []


# =========================================================== POSITIVE CONTROL
def synthetic_a4(log, seed=SEED):
    """Two state groups with identical true forced-sale hazard and identical
    true timing; group J's observation window truncated 18 months earlier
    against a fixed panel end, and 25 per cent of J's pending cases converted
    into note sales."""
    rng = np.random.default_rng(seed)
    cls = pd.read_csv(V.PROC / "us_state_classification.csv")
    jud = sorted(cls[cls["gk2011_class"] == "judicial"]["state"])
    non = sorted(cls[cls["gk2011_class"] == "non_judicial"]["state"])
    N, T_END = 150000, 240
    frames = []
    for g, states, cut in [("J", jud, T_END - 18), ("N", non, T_END)]:
        entry = rng.integers(0, T_END - 1, N)
        forced = rng.random(N) < 0.35
        t_f = np.round(rng.lognormal(np.log(14.0), 0.70, N)).astype(int) + 1
        t_o = np.round(rng.lognormal(np.log(20.0), 0.90, N)).astype(int) + 1
        t = np.where(forced, t_f, t_o)
        end = entry + t
        pending = end > cut
        zb = np.where(pending, "NA", np.where(forced, "02", "01"))
        last = np.where(pending, cut, end)
        if g == "J":
            note = pending & (rng.random(N) < 0.25)
            zb = np.where(note, "15", zb)
        frames.append(pd.DataFrame({
            "property_state": rng.choice(states, N),
            "entry": [(2000 + m // 12) * 100 + (m % 12) + 1 for m in entry],
            "last_reporting": [(2000 + m // 12) * 100 + (m % 12) + 1 for m in last],
            "terminal_zb": zb}))
    df = pd.concat(frames, ignore_index=True)
    log(f"synthetic A4 panel: {len(df):,} severity entrants, group J truncated "
        f"18 months early, 25 per cent of J's pending cases converted to note "
        f"sales; true forced-sale probability 0.35 and true timing identical "
        f"in both groups")
    return df, cls


def run(log):
    out = {"attack": "A4", "seed": SEED, "H_months": H_MONTHS}
    log("=" * 78)
    log("A4 POSITIVE CONTROL 1: simulated censoring and portfolio-exit confound")
    log("=" * 78)
    sdf, cls = synthetic_a4(log)
    sres, seq = a4_core(sdf, cls, log, "SYNTHETIC CONTROL")
    sloso = loso(seq, cls, log)
    v_ctl, why_ctl = a4_verdict(sres, sloso)
    log(f"control verdict: {v_ctl}  {why_ctl}")
    unc = sres["uncorrected"]
    log(f"control precondition check: uncorrected spurious level gap "
        f"{unc['level_gap_pp']:+.2f} points (register expects at least 5), "
        f"uncorrected KM duration ratio {unc['duration_ratio_km']:.3f} and "
        f"completer-conditional duration ratio "
        f"{unc['duration_ratio_completer']:.3f} (register expects above 1.5)")
    out["positive_control_synthetic"] = {
        "verdict": v_ctl, "reasons": why_ctl,
        "uncorrected_level_gap_pp": unc["level_gap_pp"],
        "uncorrected_duration_ratio_km": unc["duration_ratio_km"],
        "uncorrected_duration_ratio_completer": unc["duration_ratio_completer"],
        "precondition_level_gap_ge_5pp": bool(abs(unc["level_gap_pp"]) >= 5.0),
        "precondition_duration_ratio_gt_1p5": bool(
            (np.isfinite(unc["duration_ratio_km"]) and unc["duration_ratio_km"] > 1.5)
            or (np.isfinite(unc["duration_ratio_completer"])
                and unc["duration_ratio_completer"] > 1.5)),
        "schemes": {k: {kk: vv for kk, vv in v.items() if kk != "per_year"}
                    for k, v in sres["schemes"].items()},
        "loso": sloso}
    out["admissible"] = bool(v_ctl == "OVERTURNED")
    log(f"\nA4 ADMISSIBLE (returns OVERTURNED on the control): {out['admissible']}")

    log("\n" + "=" * 78)
    log("A4 ON THE REAL DATA")
    log("=" * 78)
    cls = pd.read_csv(V.PROC / "us_state_classification.csv")
    fr = V.load_freddie(("property_state", "ever_d180", "terminal_zb",
                         "default_period", "last_reporting"))
    fr = fr[fr["ever_d180"] & fr["default_period"].notna()].copy()
    df = pd.DataFrame({
        "property_state": fr["property_state"].astype(str).values,
        "entry": fr["default_period"].astype("int64").values,
        "last_reporting": fr["last_reporting"].astype("int64").values,
        "terminal_zb": fr["terminal_zb"].fillna("NA").astype(str).values})
    log("severity-entry field confirmed against the shared builder "
        "(_shared-credit-data/code/gse_freddie.py, compute_default_labels): "
        "default_period is the yyyymm of the FIRST credit-event month, the "
        "earliest of the first month at CLDS >= 6 (180 days past due, with "
        "'RA' REO acquisition mapped to the sentinel 999) and the first month "
        "carrying a zero-balance code in {02, 03, 09}; ever_d180 is "
        "max(CLDS) >= 6. The sample is restricted here to ever_d180 loans, so "
        "default_period is at or before the D180 month.")
    res, eq = a4_core(df, cls, log, "REAL")
    lo = loso(eq, cls, log)
    perm = permutation_control(eq, cls, log)
    v, why = a4_verdict(res, lo)
    out["result"] = res
    out["loso"] = lo
    out["permutation_control"] = perm
    out["verdict"] = {"verdict": v, "reasons": why}
    log(f"\nA4 verdict: {v}  {why}")
    return out


if __name__ == "__main__":
    lg = V.Tee(V.INTER / "a4_log.txt")
    r = run(lg)
    with open(V.INTER / "a4.json", "w") as f:
        json.dump(r, f, indent=1, default=float)
    lg.close()
