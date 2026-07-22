"""UK-26 G1/G2 shared machinery.

Frozen design (fixed here BEFORE any outcome comparison was run, per the G2 rule
in SPEC.md):

Event set. A failed reporter is a PPR reporter whose first Gazette insolvency
event (winding-up order, administrator appointment, CVL resolution or CVL
liquidator appointment; bounded on-disk sample, WUO and administrations 2022-01
to 2024-12, CVLs 2023 only) falls after the firm's first PPR filing. This
replicates the Stage-0 definition exactly (69 firms).

Valid signal report. A report with both Average time to pay and % Invoices not
paid within agreed terms non-null. Nil returns (no payments made) are a distinct
filed state, not missingness, and are excluded from the signal path but count as
filings for the silence analysis.

Eligibility. A failed reporter enters the headline if it has at least three
valid reports with filing date strictly before its event date. Baseline = mean
of the first two valid pre-event reports (period-end order); final = last valid
pre-event report; cutoff L_f = that final report's filing date. The
within-reporter deterioration is D = final value minus baseline value.

Matched survivors. Controls for event firm f: reporters with no Gazette event in
the on-disk sample, at least three valid reports filed on or before L_f, first
valid report period end within 366 days of f's first valid pre-event report
period end (cohort alignment), and the same SIC 2007 section as f (register
snapshot 2026-07-01) whenever f's section is known; if fewer than 5 sector
matched controls exist, matching falls back to cohort only and the event is
flagged. Control baseline and final are computed on the control's valid reports
filed on or before L_f, by the same first-two / last rule, so failed and control
paths end at the SAME calendar cutoff (the failed firm's last observed filing),
not at the event date. The event-date cutoff is the naive variant tested in the
filing-cessation attack.

Headline statistic (the abstract carrier, named before computation): the share
of eligible failed reporters whose D (average days to pay) strictly exceeds the
median D of their matched controls, against the exchangeable null of one half,
with a Wilson 95 per cent interval. Ties count against the hypothesis.

SEED=0 everywhere; all randomness from numpy default_rng(SEED).
"""

import json
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
WS = Path(__file__).resolve().parents[1]
SHARED = WS.parent / "_shared-infrastructure" / "data" / "processed"
RAW = WS / "data" / "raw" / "ppr_export_2026-07-20.csv"
PROC = WS / "data" / "processed"
OUT = WS / "results"

MIN_CONTROLS = 5
COHORT_DAYS = 366
MIN_VALID_REPORTS = 3
SILENCE_DAYS = 365          # no filing of any kind within this window = silent
DUTY_ESTABLISHED_DAYS = 550  # first filing at least this long before the
                             # reference date, so at least one half-yearly
                             # report has since fallen due

METRICS = ["avg_days", "pct_late"]
PRIMARY_METRIC = "avg_days"


def norm_number(s):
    s = str(s).strip().upper()
    if s.isdigit():
        s = s.zfill(8)
    return s


# UK SIC 2007 division -> section letter
_SECTIONS = [
    (1, 3, "A"), (5, 9, "B"), (10, 33, "C"), (35, 35, "D"), (36, 39, "E"),
    (41, 43, "F"), (45, 47, "G"), (49, 53, "H"), (55, 56, "I"), (58, 63, "J"),
    (64, 66, "K"), (68, 68, "L"), (69, 75, "M"), (77, 82, "N"), (84, 84, "O"),
    (85, 85, "P"), (86, 88, "Q"), (90, 93, "R"), (94, 96, "S"), (97, 98, "T"),
    (99, 99, "U"),
]


def sic_section(code):
    """Map a 5-digit SIC 2007 code string to its section letter."""
    if code is None or (isinstance(code, float) and np.isnan(code)):
        return None
    c = str(code).strip()
    if not c or not c[:2].isdigit():
        return None
    if c == "99999":  # none supplied / dormant
        return None
    div = int(c[:2])
    for lo, hi, s in _SECTIONS:
        if lo <= div <= hi:
            return s
    return None


def wilson(k, n, z=1.959963984540054):
    """Wilson 95 per cent interval for a binomial proportion."""
    if n == 0:
        return (float("nan"), float("nan"), float("nan"))
    p = k / n
    z2 = z * z
    centre = (p + z2 / (2 * n)) / (1 + z2 / n)
    half = (z / (1 + z2 / n)) * np.sqrt(p * (1 - p) / n + z2 / (4 * n * n))
    return (p, max(0.0, centre - half), min(1.0, centre + half))


def newcombe_diff(k1, n1, k2, n2):
    """Newcombe hybrid-Wilson 95 per cent interval for p1 - p2."""
    p1, l1, u1 = wilson(k1, n1)
    p2, l2, u2 = wilson(k2, n2)
    d = p1 - p2
    lo = d - np.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2)
    hi = d + np.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)
    return (d, lo, hi)


def binom_p_two_sided(k, n, p0=0.5):
    """Exact two-sided binomial p (sum of outcomes as or less likely)."""
    from scipy.stats import binom
    probs = binom.pmf(np.arange(n + 1), n, p0)
    return float(probs[probs <= binom.pmf(k, n, p0) * (1 + 1e-9)].sum())


def sign_mde(n, alpha_z=1.959963984540054, power_z=0.8416212335729143):
    """Smallest detectable departure from 0.5 for a sign statistic on n
    events at 5 per cent two-sided and 80 per cent power (normal approx,
    solved by fixed point)."""
    if n == 0:
        return float("nan")
    p = 0.75
    for _ in range(200):
        delta = (alpha_z * 0.5 + power_z * np.sqrt(p * (1 - p))) / np.sqrt(n)
        p_new = 0.5 + delta
        if abs(p_new - p) < 1e-12:
            break
        p = min(p_new, 0.999)
    return p - 0.5


def load_panel():
    """Load the processed report-level panel written by 01_panel.py."""
    return pd.read_parquet(PROC / "ppr_panel.parquet")


def load_firms():
    return pd.read_parquet(PROC / "firms.parquet")


def firm_paths(panel):
    """Per-firm sorted arrays of valid signal reports.

    Returns dict num_norm -> DataFrame sorted by period end with columns
    end, filing, avg_days, pct_late, avg_days_dm, pct_late_dm, regime, nil.
    Only valid reports (both signal fields non-null) are kept here.
    """
    valid = panel[panel["valid"]].sort_values(["num_norm", "end", "filing"])
    return {k: g.reset_index(drop=True) for k, g in valid.groupby("num_norm")}


def path_stats(g, cutoff_filing):
    """Baseline (first two valid), final (last valid) for reports filed on or
    before cutoff_filing. Returns None if fewer than MIN_VALID_REPORTS."""
    gg = g[g["filing"] <= cutoff_filing]
    if len(gg) < MIN_VALID_REPORTS:
        return None
    out = {}
    for m in METRICS + [m + "_dm" for m in METRICS]:
        base = gg[m].iloc[:2].mean()
        fin = gg[m].iloc[-1]
        out["base_" + m] = float(base)
        out["final_" + m] = float(fin)
        out["D_" + m] = float(fin - base)
    out["n_valid"] = int(len(gg))
    out["final_end"] = gg["end"].iloc[-1]
    out["final_filing"] = gg["filing"].iloc[-1]
    out["first_end"] = gg["end"].iloc[0]
    out["final_regime"] = gg["regime"].iloc[-1]
    return out


def build_matched_sets(firms, paths, cutoff_mode="last_filing"):
    """For each eligible failed firm, the control set and both sides' path
    stats under the frozen design.

    cutoff_mode: 'last_filing' (frozen primary; control cutoff = failed firm's
    last pre-event valid filing date) or 'event' (naive variant; control cutoff
    = event date, failed firm unchanged).
    """
    failed = firms[firms["failed"]].sort_values("num_norm")
    pool = firms[~firms["failed"]].sort_values("num_norm")
    sets = []
    for _, f in failed.iterrows():
        g = paths.get(f["num_norm"])
        if g is None:
            continue
        pre = g[g["filing"] < f["event_date"]]
        if len(pre) < MIN_VALID_REPORTS:
            continue
        L = pre["filing"].iloc[-1] if cutoff_mode == "last_filing" else f["event_date"]
        fstat = path_stats(pre, pre["filing"].iloc[-1])
        first_end = pre["end"].iloc[0]
        # candidate controls: cohort window on first valid report period end
        cand = pool[
            (pool["first_valid_end"].notna())
            & ((pool["first_valid_end"] - first_end).abs().dt.days <= COHORT_DAYS)
        ]
        sector_used = False
        if isinstance(f["sic_section"], str):
            cs = cand[cand["sic_section"] == f["sic_section"]]
            ctl = _control_stats(cs, paths, L)
            if len(ctl) >= MIN_CONTROLS:
                sector_used = True
            else:
                ctl = _control_stats(cand, paths, L)
        else:
            ctl = _control_stats(cand, paths, L)
        sets.append({
            "num_norm": f["num_norm"], "name": f["name"],
            "event_date": f["event_date"], "event_type": f["event_type"],
            "sic_section": f["sic_section"] if isinstance(f["sic_section"], str) else None,
            "sector_matched": sector_used,
            "cutoff": L, "failed_stats": fstat,
            "controls": ctl,
        })
    return sets


def _control_stats(cand, paths, cutoff):
    out = {}
    for num in cand["num_norm"]:
        g = paths.get(num)
        if g is None:
            continue
        st = path_stats(g, cutoff)
        if st is not None:
            out[num] = st
    return out


def headline_from_sets(sets, metric, demeaned=False):
    """The frozen headline statistic on a list of matched sets."""
    key = "D_" + metric + ("_dm" if demeaned else "")
    rows = []
    for s in sets:
        if s["failed_stats"] is None or len(s["controls"]) < MIN_CONTROLS:
            continue
        dfail = s["failed_stats"][key]
        dctl = np.array([c[key] for c in s["controls"].values()])
        med = float(np.median(dctl))
        placement = float((dctl < dfail).mean() + 0.5 * (dctl == dfail).mean())
        rows.append({
            "num_norm": s["num_norm"], "event_date": str(s["event_date"].date()),
            "D_fail": dfail, "ctl_median": med, "n_controls": len(dctl),
            "exceeds": bool(dfail > med), "placement": placement,
            "sector_matched": s["sector_matched"],
        })
    n = len(rows)
    k = sum(r["exceeds"] for r in rows)
    p, lo, hi = wilson(k, n)
    res = {
        "metric": metric, "demeaned": demeaned, "n_events": n, "k_exceed": k,
        "share": p, "wilson_lo": lo, "wilson_hi": hi,
        "binom_p": binom_p_two_sided(k, n) if n else float("nan"),
        "mean_placement": float(np.mean([r["placement"] for r in rows])) if n else float("nan"),
        "median_D_fail": float(np.median([r["D_fail"] for r in rows])) if n else float("nan"),
        "median_ctl_median": float(np.median([r["ctl_median"] for r in rows])) if n else float("nan"),
        "median_paired_diff": float(np.median([r["D_fail"] - r["ctl_median"] for r in rows])) if n else float("nan"),
        "mde_share_at_80pct_power": 0.5 + sign_mde(n) if n else float("nan"),
    }
    return res, rows


def placement_null(rows, n_draws=10000, seed=SEED):
    """Seeded null for the mean placement: each event's placement drawn
    uniformly from the achievable placements given its control count."""
    rng = np.random.default_rng(seed)
    obs = float(np.mean([r["placement"] for r in rows]))
    draws = np.empty(n_draws)
    ns = [r["n_controls"] for r in rows]
    for b in range(n_draws):
        vals = [rng.integers(0, n + 1) / n for n in ns]
        draws[b] = np.mean(vals)
    p = float((draws >= obs).mean()) if obs >= 0.5 else float((draws <= obs).mean())
    return {"observed": obs, "null_median": float(np.median(draws)),
            "null_p95": float(np.quantile(draws, 0.95)),
            "null_p05": float(np.quantile(draws, 0.05)),
            "one_sided_p": p, "n_draws": n_draws}


def bootstrap_median_diff(rows, n_draws=10000, seed=SEED):
    """Seeded bootstrap over events for the median paired difference."""
    rng = np.random.default_rng(seed)
    diffs = np.array([r["D_fail"] - r["ctl_median"] for r in rows])
    n = len(diffs)
    stats = np.empty(n_draws)
    for b in range(n_draws):
        stats[b] = np.median(diffs[rng.integers(0, n, n)])
    return {"point": float(np.median(diffs)),
            "ci_lo": float(np.quantile(stats, 0.025)),
            "ci_hi": float(np.quantile(stats, 0.975))}


def jdump(obj, path):
    def default(o):
        if isinstance(o, (np.integer,)):
            return int(o)
        if isinstance(o, (np.floating,)):
            return float(o)
        if isinstance(o, (pd.Timestamp,)):
            return str(o.date())
        if isinstance(o, (np.bool_,)):
            return bool(o)
        return str(o)
    with open(path, "w") as f:
        json.dump(obj, f, indent=2, default=default)
    print(f"written: {path}")
