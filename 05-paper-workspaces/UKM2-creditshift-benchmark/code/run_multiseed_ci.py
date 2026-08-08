"""UK-M2 CreditShift — multi-seed split-and-fit CIs (referee companion).

The paper reports analytic Wilson 95% CIs on default-class conformal coverage.
Those hold the SEED=0 draw fixed and quantify only sampling noise in the coverage
estimate. This companion quantifies a DIFFERENT uncertainty: how much the headline
moves when the arbitrary calm train/calib/control split AND the per-regime
out-of-time test draws are re-drawn, and the representative gbm is refit, from
scratch under a different seed. Over ~6 seeds it reports, for default-class
coverage (alpha=0.1) per regime, the mean, sample SD and a 95% normal CI, so the
out-of-time coverage-decay headline can be checked against split-and-fit
variation, not just one seed.

Design is byte-faithful to run_creditshift_gse.py at seed 0 (same load, label,
horizon cutoff, split sizes, per-class LAC thresholds, gbm hyper-parameters), so
the seed-0 row reproduces the paper's gbm coverage row exactly. Only the gbm is
refit each seed (the representative model); the full zoo is not re-run.

Licence: reads the LOCAL loan-level sample; writes ONLY an aggregate JSON.
Deterministic given the frame (seeds 0..N-1). Run with the shared venv.
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
SHARED = ROOT / "05-paper-workspaces/_shared-credit-data"
sys.path.insert(0, str(SHARED / "code"))
import conformal as cp        # noqa: E402
import metrics as mx          # noqa: E402

OUT = ROOT / "05-paper-workspaces/UKM2-creditshift-benchmark"
# (An earlier draft pinned a session-local temp path here; that default is
# withdrawn as unreproducible. The default is now the shared sample directory.)
DEFAULT_FRAME = SHARED / "data" / "processed" / "freddie_sample_parts"
_ap = argparse.ArgumentParser(description="CreditShift (UK-M2) multi-seed split CIs.")
_ap.add_argument("--frame", type=Path, default=DEFAULT_FRAME,
                 help="directory of loan-level parquet shards for the (sampled) licensed frame")
_ap.add_argument("--seeds", type=int, default=6, help="number of seeds (0..seeds-1)")
_args, _ = _ap.parse_known_args()
LOCAL = _args.frame
N_SEEDS = _args.seeds

# Constants held identical to run_creditshift_gse.py so seed 0 reproduces exactly.
FEATURES = ["credit_score", "mi_pct", "number_of_units", "original_cltv",
            "original_dti", "original_upb", "original_ltv",
            "original_interest_rate", "original_loan_term", "number_of_borrowers"]
LATEST = 202509
H = 36
TRAIN_REGIME = "pre_gfc"
TEST_REGIMES = ["gfc", "post_gfc_calm", "covid_forbearance", "rate_shock"]
ALPHA = 0.1                     # the headline conformal level
N_TRAIN, N_CALIB, N_CONTROL = 300_000, 60_000, 50_000
N_TEST_MAX = 60_000
Z = 1.959963984540054           # 95% two-sided normal quantile
t0 = time.time()


def yyyymm_diff(a, b):
    a = pd.to_numeric(a, errors="coerce"); b = pd.to_numeric(b, errors="coerce")
    return (a // 100 - b // 100) * 12 + (a % 100 - b % 100)


def add_months(yyyymm, delta):
    m = (yyyymm // 100) * 12 + (yyyymm % 100) - 1 + delta
    return (m // 12) * 100 + (m % 12) + 1


def proba_matrix(model, X):
    p1 = model.predict_proba(X)[:, 1]
    p1 = np.clip(p1, 1e-12, 1 - 1e-12)
    return np.column_stack([1.0 - p1, p1])


def class_cond_thresholds(Pc, yc, alpha):
    """Per-true-class LAC thresholds (label-conditional conformal), M1 pattern."""
    return {k: cp.conformal_quantile(1.0 - Pc[yc == k, k], alpha) for k in (0, 1)}


def cc_sets(Pt, qk):
    S = np.zeros_like(Pt, bool)
    for k in (0, 1):
        S[:, k] = (1.0 - Pt[:, k]) <= qk[k]
    return S


def cov_default(model, d, qk):
    """Default-class (true class 1) conformal coverage at ALPHA on panel d."""
    Pt = proba_matrix(model, d[FEATURES]); y = d["y"].values
    S = cc_sets(Pt, qk)
    cc = mx.group_coverage(S, y, y)
    return cc.get(1, {}).get("coverage")


# --------------------------------------------------------------------------- #
# Load + label once (seed-independent), exactly as the main benchmark does.     #
# --------------------------------------------------------------------------- #
COLS = FEATURES + ["default", "default_period", "date", "regime"]
df0 = pd.concat([pd.read_parquet(p, columns=COLS) for p in sorted(LOCAL.glob("*.parquet"))],
                ignore_index=True)
df0["mtd"] = yyyymm_diff(df0["default_period"], df0["date"])
df0["reg"] = df0["regime"].astype(str)
cutoff = add_months(LATEST, -H)
df = df0[df0["date"] <= cutoff].copy()
df["y"] = ((df["default"] == 1) & (df["mtd"] >= 0) & (df["mtd"] <= H)).astype(int)
obs_regimes = [r for r in TEST_REGIMES
               if (df["reg"] == r).sum() > 2000 and df.loc[df["reg"] == r, "date"].min() <= cutoff]
panel_names = ["pre_gfc_control"] + obs_regimes
print(f"loaded {len(df0):,} loans; {len(df):,} vintage<= {cutoff}; "
      f"OOT regimes={obs_regimes}; seeds=0..{N_SEEDS-1}", flush=True)

pre_all = df[df["reg"] == TRAIN_REGIME]
regime_pools = {r: df[df["reg"] == r] for r in obs_regimes}


def one_seed(seed):
    """Re-draw split + test sets, refit gbm, return default-cov per panel."""
    pre = pre_all.sample(frac=1.0, random_state=seed)
    train = pre.iloc[:N_TRAIN]
    calib = pre.iloc[N_TRAIN:N_TRAIN + N_CALIB]
    control = pre.iloc[N_TRAIN + N_CALIB:N_TRAIN + N_CALIB + N_CONTROL]
    # Per-regime out-of-time test draw, seed-keyed to the regime's canonical
    # position (identical scheme to the main run; seed 0 => byte-identical draws).
    test_sets = {r: regime_pools[r].sample(min(N_TEST_MAX, len(regime_pools[r])),
                                            random_state=seed + TEST_REGIMES.index(r) + 1)
                 for r in obs_regimes}
    # Representative gbm, refit from scratch on this seed's train block. The
    # model random_state is tied to the seed so fit-level stochasticity (the
    # internal early-stopping validation split) varies too, giving TOTAL
    # split-and-fit variation. Seed 0 => random_state 0 => the paper's gbm.
    model = HistGradientBoostingClassifier(max_depth=3, learning_rate=0.1,
                                           max_iter=300, l2_regularization=1.0,
                                           random_state=seed)
    model.fit(train[FEATURES], train["y"].values)
    Pc = proba_matrix(model, calib[FEATURES]); yc = calib["y"].values
    qk = class_cond_thresholds(Pc, yc, ALPHA)
    panels = {"pre_gfc_control": control}
    panels.update(test_sets)
    return {name: cov_default(model, d, qk) for name, d in panels.items()}


per_seed = {}
for s in range(N_SEEDS):
    ts = time.time()
    per_seed[s] = one_seed(s)
    line = "  ".join(f"{n}={per_seed[s][n]:.4f}" for n in panel_names)
    print(f"[seed {s} {time.time()-ts:.0f}s] def-cov@{ALPHA}: {line}", flush=True)


# --------------------------------------------------------------------------- #
# Aggregate: mean, sample SD, SE and 95% normal CI of the mean, plus raw spread.#
# --------------------------------------------------------------------------- #
def summarise(name):
    vals = np.array([per_seed[s][name] for s in range(N_SEEDS)], float)
    n = len(vals)
    mean = float(vals.mean())
    sd = float(vals.std(ddof=1)) if n > 1 else 0.0
    se = sd / np.sqrt(n)
    return {
        "n_seeds": n,
        "seed_values": [float(v) for v in vals],
        "mean": mean,
        "sd": sd,
        "se": se,
        # 95% normal CI of the MEAN coverage (mean +/- z * SE): the quantity the
        # 'crisis below control' headline is checked on.
        "ci95_mean": [float(mean - Z * se), float(mean + Z * se)],
        # 95% normal interval for a single seed's coverage (mean +/- z * SD):
        # the raw seed-to-seed spread, reported for transparency.
        "ci95_spread": [float(mean - Z * sd), float(mean + Z * sd)],
        "min": float(vals.min()),
        "max": float(vals.max()),
    }


summary = {name: summarise(name) for name in panel_names}

# Headline check: is each crisis regime's coverage CI (of the mean) strictly
# below the control regime's CI (of the mean)? i.e. crisis upper < control lower.
ctrl_lo = summary["pre_gfc_control"]["ci95_mean"][0]
collapse = {}
for r in obs_regimes:
    r_hi = summary[r]["ci95_mean"][1]
    collapse[r] = {
        "crisis_ci95_upper": r_hi,
        "control_ci95_lower": ctrl_lo,
        "crisis_upper_below_control_lower": bool(r_hi < ctrl_lo),
        "gap_pp": float((ctrl_lo - r_hi) * 100.0),
    }
headline_survives = bool(all(collapse[r]["crisis_upper_below_control_lower"] for r in obs_regimes))

results = {
    "analysis": "CreditShift (UK-M2) multi-seed split-and-fit CIs",
    "complements": "analytic Wilson CIs in RESULTS.md (per-draw sampling noise)",
    "quantifies": "split (train/calib/control) + per-regime OOT draw + gbm refit variation",
    "model": "gbm (HistGradientBoosting, representative)",
    "data": "Freddie SFLLD (real)",
    "alpha": ALPHA,
    "horizon_months": H,
    "cutoff_vintage": int(cutoff),
    "seeds": list(range(N_SEEDS)),
    "panels": panel_names,
    "metric": "default_class_conformal_coverage",
    "z_95": Z,
    "per_seed": {str(s): per_seed[s] for s in range(N_SEEDS)},
    "summary": summary,
    "headline_collapse_check": {
        "definition": "each crisis regime CI95(mean) strictly below control CI95(mean): crisis_upper < control_lower",
        "control_ci95_lower": ctrl_lo,
        "by_regime": collapse,
        "headline_survives": headline_survives,
    },
}

(OUT / "results").mkdir(exist_ok=True)
with open(OUT / "results/creditshift_multiseed.json", "w") as f:
    json.dump(results, f, indent=2, default=float)

print("\n--- multi-seed default-class coverage (alpha=%.2f, %d seeds) ---" % (ALPHA, N_SEEDS))
for name in panel_names:
    s = summary[name]
    print(f"{name:20s} mean={s['mean']:.4f} sd={s['sd']:.4f} "
          f"CI95(mean)=[{s['ci95_mean'][0]:.4f}, {s['ci95_mean'][1]:.4f}] "
          f"min={s['min']:.4f} max={s['max']:.4f}")
print("\nheadline check (crisis CI95-upper < control CI95-lower=%.4f):" % ctrl_lo)
for r in obs_regimes:
    c = collapse[r]
    print(f"  {r:20s} upper={c['crisis_ci95_upper']:.4f}  below_control={c['crisis_upper_below_control_lower']}  "
          f"gap={c['gap_pp']:.1f}pp")
print(f"\nHEADLINE COLLAPSE SURVIVES: {headline_survives}")
print(f"DONE in {round(time.time()-t0,1)}s -> results/creditshift_multiseed.json", flush=True)
