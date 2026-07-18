#!/usr/bin/env python3
"""
baselines.py — CreditShift (UK-M2) baseline zoo + standardized regime-decay metric suite.

WHAT THIS IS
------------
The second half of the CreditShift benchmark harness: a small, reproducible
BASELINE ZOO and the STANDARDIZED METRIC SUITE that scores how much each model
degrades across a regime boundary. The suite reports three decays, all read off
the shared library's ``metrics.py``:

  * AUC decay      — discrimination lost (Δ vs the in-distribution reference regime)
  * ECE decay      — calibration lost   (expected-calibration-error rise)
  * CP coverage decay — the distribution-free coverage the model FORFEITS off the
                     calibration distribution, via ``conformal.SplitConformal``
                     (reuses UK-M1's split-conformal machinery, per SPEC dependency).

The zoo (SPEC "logistic scorecard -> GBM -> simple MLP"):
  * logistic  — StandardScaler + LogisticRegression (the regulatory scorecard)  [shared models.py]
  * gbm       — HistGradientBoostingClassifier                                   [shared models.py]
  * mlp       — StandardScaler + a small MLP (defined here; could upstream)
  * xgboost / lightgbm — added automatically if importable (optional)

TRAIN/CAL/TEST come from the licence-clean fold hash in ``build_splits.assign_fold``
— the same primitive a real GSE build uses — so this harness exercises the shipped
split logic, not an ad-hoc split.

DATA STATUS
-----------
Runs on a SYNTHETIC multi-regime panel from ``data.generate_regime_panel`` with a
KNOWN covariate shift + macro-shock concept shift. UK-M2 is data-hard-blocked
(DATA-ACCESS §4): no no-registration dataset spans even two regimes. EVERY number
printed here is a STUB VALIDATION that the metric harness computes and orders the
decays sensibly — NOT a benchmark result. The benchmark numbers require a licensed
GSE download and are produced by pointing ``build_splits.py`` at real files and
re-running this suite on the resulting frame. The synthetic-regime severity labels
(calm -> crisis) are NOT a claim about real GFC/COVID/rate-shock magnitudes.

Run:
    ../../_shared-credit-data/.venv/bin/python baselines.py
"""
from __future__ import annotations

import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

# LightGBM emits a benign "X does not have valid feature names" UserWarning when
# fit on a DataFrame and predicted on an ndarray; it does not affect results.
warnings.filterwarnings("ignore", message="X does not have valid feature names")

HERE = Path(__file__).resolve().parent
SHARED_CODE = (HERE.parent.parent / "_shared-credit-data" / "code").resolve()
if str(SHARED_CODE) not in sys.path:
    sys.path.insert(0, str(SHARED_CODE))

import conformal          # noqa: E402
import data as shared_data  # noqa: E402
import metrics            # noqa: E402
import models             # noqa: E402

import build_splits       # noqa: E402  (reuse the licence-clean fold hash)

from sklearn.neural_network import MLPClassifier  # noqa: E402
from sklearn.pipeline import Pipeline             # noqa: E402
from sklearn.preprocessing import StandardScaler  # noqa: E402

OUT_TXT = HERE / "baselines_out.txt"
OUT_FIG = HERE.parent / "figures" / "Figure_1_regime_decay.png"

# The four synthetic-severity regimes, in time order (R0 = in-distribution ref).
REGIMES = ["R0_calm", "R1_calm", "R2_stress", "R3_crisis"]
SOURCE_REGIMES = {"R0_calm", "R1_calm"}      # train + calibrate here
REF_REGIME = "R0_calm"                        # decay is measured against this

_LINES: list[str] = []


def log(msg: str = "") -> None:
    print(msg)
    _LINES.append(msg)


# --------------------------------------------------------------------------- #
# Baseline zoo                                                                 #
# --------------------------------------------------------------------------- #
def zoo_kinds() -> list[str]:
    """The zoo actually available in this environment (core three always; the
    boosted trees if importable)."""
    kinds = ["logistic", "gbm", "mlp"]
    avail = models.available_learners()
    for extra in ("xgboost", "lightgbm"):
        if avail.get(extra):
            kinds.append(extra)
    return kinds


def make_baseline(kind: str, seed: int = 0):
    """Return an unfitted classifier with ``predict_proba``. Delegates to the
    shared ``models.make_pd_model`` for everything it knows; defines the small MLP
    locally (a natural extension that could be upstreamed into models.py)."""
    if kind == "mlp":
        return Pipeline([
            ("scale", StandardScaler()),
            ("clf", MLPClassifier(hidden_layer_sizes=(32, 16), alpha=1e-3,
                                  max_iter=300, early_stopping=True,
                                  n_iter_no_change=12, random_state=seed)),
        ])
    return models.make_pd_model(kind=kind, seed=seed)


# --------------------------------------------------------------------------- #
# One seed: fit each model on the source era, score the decay across regimes   #
# --------------------------------------------------------------------------- #
def _panel_with_ids(seed: int, n_per_regime: int, shift_strength: float,
                    crisis_bump: float) -> pd.DataFrame:
    panel = shared_data.generate_regime_panel(
        seed=seed, n_per_regime=n_per_regime, regimes=REGIMES,
        shift_strength=shift_strength, crisis_logit_bump=crisis_bump, crisis_onset=2)
    # deterministic loan ids so the shared fold hash applies (as on real data)
    panel = panel.reset_index(drop=True)
    panel[build_splits.LOAN_ID_COL] = [f"SYN{i:09d}" for i in range(len(panel))]
    return panel


def run_seed(seed: int, alpha: float, n_per_regime: int, shift_strength: float,
             crisis_bump: float, rule: build_splits.SplitRule) -> dict:
    panel = _panel_with_ids(seed, n_per_regime, shift_strength, crisis_bump)
    X, y, feat_cols = shared_data.frame_to_xy(panel)
    regime = panel[shared_data.REGIME_COL].astype(str).to_numpy()
    fold = build_splits.assign_fold(panel[build_splits.LOAN_ID_COL].to_numpy(), rule)

    source = np.isin(regime, list(SOURCE_REGIMES))
    tr = source & (fold == "train")
    ca = source & (fold == "cal")

    out: dict[str, dict] = {}
    for kind in zoo_kinds():
        model = make_baseline(kind, seed=seed)
        model.fit(X[tr], y[tr])
        P_cal = models.predict_proba_matrix(model, X[ca])
        cp = conformal.SplitConformal(score="lac", alpha=alpha, seed=seed).calibrate(P_cal, y[ca])

        per_regime = {}
        for r in REGIMES:
            # leakage-free per-regime eval on the held-out test fold
            m = (regime == r) & (fold == "test")
            Pr = models.predict_proba_matrix(model, X[m])
            yr = y[m]
            S = cp.predict_set(Pr)
            per_regime[r] = {
                "n": int(m.sum()),
                "auc": metrics.auc(Pr[:, 1], yr),
                "ece": metrics.ece(Pr[:, 1], yr),
                "coverage": metrics.marginal_coverage(S, yr),
                "set_size": metrics.average_set_size(S),
                "default_rate": float(yr.mean()),
            }
        out[kind] = per_regime
    return out


# --------------------------------------------------------------------------- #
# Aggregate over seeds                                                          #
# --------------------------------------------------------------------------- #
def aggregate(runs: list[dict], kinds: list[str]) -> dict:
    agg: dict[str, dict] = {}
    for kind in kinds:
        agg[kind] = {}
        for r in REGIMES:
            cells = [run[kind][r] for run in runs]
            agg[kind][r] = {
                k: float(np.mean([c[k] for c in cells]))
                for k in ("auc", "ece", "coverage", "set_size", "default_rate")
            }
            agg[kind][r]["auc_sd"] = float(np.std([c["auc"] for c in cells]))
            agg[kind][r]["coverage_sd"] = float(np.std([c["coverage"] for c in cells]))
            agg[kind][r]["n"] = int(np.mean([c["n"] for c in cells]))
    return agg


# --------------------------------------------------------------------------- #
# Reporting                                                                     #
# --------------------------------------------------------------------------- #
def print_decay_table(agg: dict, kinds: list[str], alpha: float) -> None:
    nominal = 1 - alpha
    log("\n" + "=" * 92)
    log("STANDARDIZED REGIME-DECAY TABLE  (synthetic stub; NOT benchmark results)")
    log("=" * 92)
    log(f"  train+calibrate on source {sorted(SOURCE_REGIMES)}; evaluate held-out test fold per regime")
    log(f"  reference regime = {REF_REGIME}; nominal CP coverage = {nominal:.2f} (alpha={alpha})")
    log(f"  split-CP (LAC) from the shared conformal library; decays are Δ vs the reference regime\n")

    for kind in kinds:
        log(f"  ── model: {kind} " + "─" * (78 - len(kind)))
        log("    {:<11s}{:>7s}{:>9s}{:>9s}{:>11s}{:>10s}{:>11s}".format(
            "regime", "n", "AUC", "ECE", "coverage", "set_sz", "dflt_rate"))
        ref = agg[kind][REF_REGIME]
        for r in REGIMES:
            c = agg[kind][r]
            tag = "  <- ref" if r == REF_REGIME else ""
            log("    {:<11s}{:>7d}{:>9.3f}{:>9.3f}{:>11.3f}{:>10.3f}{:>11.3f}{}".format(
                r, c["n"], c["auc"], c["ece"], c["coverage"], c["set_size"],
                c["default_rate"], tag))
        # change summary R0 -> R3, signed (Δ = final − reference)
        last = agg[kind][REGIMES[-1]]
        d_auc = last["auc"] - ref["auc"]        # <0 = discrimination lost
        d_ece = last["ece"] - ref["ece"]        # >0 = calibration lost
        d_cov = last["coverage"] - ref["coverage"]  # <0 = coverage lost
        cov_vs_nominal = last["coverage"] - nominal
        log("    Δ {}→{}:  ΔAUC {:+.3f}   ΔECE {:+.3f}   Δcoverage {:+.3f}"
            "   (final coverage {:.3f}, {:+.3f} vs nominal)".format(
                REF_REGIME.split('_')[0], REGIMES[-1].split('_')[0],
                d_auc, d_ece, d_cov, last["coverage"], cov_vs_nominal))
        log("")
    log("  Reading the table: the synthetic macro-shock is a feature-INDEPENDENT logit")
    log("  bump, so it barely moves AUC (a ranking metric) while calibration (ECE) and")
    log("  distribution-free coverage collapse — the exact failure a discrimination-only")
    log("  scorecard review would miss, and the reason CreditShift scores all three.")


def sanity_checks(agg: dict, kinds: list[str], alpha: float) -> bool:
    """Soft checks that the HARNESS behaves: on this synthetic panel every model
    should (a) hold coverage ~nominal in the reference regime and (b) show a
    positive coverage decay into the crisis regime. This validates the metric
    code, not any benchmark claim."""
    nominal = 1 - alpha
    ok = True
    for kind in kinds:
        ref = agg[kind][REF_REGIME]
        crisis = agg[kind][REGIMES[-1]]
        ref_ok = abs(ref["coverage"] - nominal) <= 0.05
        decays = crisis["coverage"] < ref["coverage"] - 0.02
        ok = ok and ref_ok and decays
    return ok


# --------------------------------------------------------------------------- #
# Figure                                                                        #
# --------------------------------------------------------------------------- #
def make_figure(agg: dict, kinds: list[str], alpha: float) -> None:
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except Exception as e:  # pragma: no cover
        log(f"  (figure skipped: matplotlib unavailable: {e})")
        return
    nominal = 1 - alpha
    xs = list(range(len(REGIMES)))
    fig, ax = plt.subplots(1, 3, figsize=(14, 4.2))
    cmap = plt.get_cmap("tab10")
    for j, kind in enumerate(kinds):
        col = cmap(j)
        auc = [agg[kind][r]["auc"] for r in REGIMES]
        ece = [agg[kind][r]["ece"] for r in REGIMES]
        cov = [agg[kind][r]["coverage"] for r in REGIMES]
        ax[0].plot(xs, auc, "-o", color=col, label=kind, lw=1.6, ms=4)
        ax[1].plot(xs, ece, "-o", color=col, label=kind, lw=1.6, ms=4)
        ax[2].plot(xs, cov, "-o", color=col, label=kind, lw=1.6, ms=4)
    for a in ax:
        a.set_xticks(xs)
        a.set_xticklabels([r.replace("_", "\n") for r in REGIMES], fontsize=8)
        a.axvspan(-0.4, 1.4, color="#2ecc71", alpha=0.06)   # source era shading
    ax[0].set_title("AUC decay (discrimination)")
    ax[0].set_ylabel("ROC AUC")
    ax[1].set_title("ECE decay (calibration)")
    ax[1].set_ylabel("expected calibration error")
    ax[2].set_title("CP coverage decay")
    ax[2].set_ylabel("split-CP marginal coverage")
    ax[2].axhline(nominal, ls="--", color="k", lw=1)
    ax[2].text(len(REGIMES) - 1, nominal + 0.006, f"nominal {nominal:.2f}",
               ha="right", fontsize=8)
    ax[0].legend(fontsize=8, loc="lower left")
    fig.suptitle("CreditShift baseline zoo — standardized regime decay "
                 "(SYNTHETIC stub; green = source/calibration era)", fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    OUT_FIG.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_FIG, dpi=120)
    log(f"  figure saved: {OUT_FIG}")


# --------------------------------------------------------------------------- #
def main() -> int:
    alpha = 0.1
    n_seeds = 5
    n_per_regime = 5000
    shift_strength = 0.35
    crisis_bump = 1.5
    rule = build_splits.default_gse_rule()
    kinds = zoo_kinds()

    log("=" * 92)
    log("CreditShift (UK-M2) — baseline zoo + regime-decay metric suite")
    log("=" * 92)
    log(f"  learners available: {models.available_learners()}")
    log(f"  zoo: {kinds}")
    log(f"  config: {n_seeds} seeds, n_per_regime={n_per_regime}, "
        f"shift_strength={shift_strength}, crisis_bump={crisis_bump}, alpha={alpha}")
    log(f"  fold hash: reuses build_splits.assign_fold ({rule.version}, "
        f"salt={rule.id_salt!r})")

    runs = [run_seed(seed, alpha, n_per_regime, shift_strength, crisis_bump, rule)
            for seed in range(n_seeds)]
    agg = aggregate(runs, kinds)
    print_decay_table(agg, kinds, alpha)
    make_figure(agg, kinds, alpha)

    ok = sanity_checks(agg, kinds, alpha)
    log("=" * 92)
    log(f"  HARNESS SANITY (every model holds coverage in {REF_REGIME} and decays into "
        f"{REGIMES[-1]}): {'PASS' if ok else 'weak'}")
    log("  NOTE: synthetic stub validation of the metric suite — NOT benchmark results.")
    log("        Real numbers require a licensed GSE build (DATA-ACCESS.md §4; BUILD-STATUS.md).")

    OUT_TXT.write_text("\n".join(_LINES) + "\n")
    log(f"\n  wrote {OUT_TXT}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
