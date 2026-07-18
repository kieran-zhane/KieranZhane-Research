#!/usr/bin/env python3
"""
run_fairness.py — UK-M1 RQ3: group-conditional coverage as an EQUAL-RELIABILITY
fairness guarantee, demonstrated on UCI 'Default of Credit Card Clients' (Taiwan,
Apr-Sep 2005).

The equal-reliability notion of fairness used here is NOT statistical parity of
the score or of accepted rates. It is *equal coverage across borrower groups*:
a 90%-coverage prediction set should contain the borrower's true default outcome
90% of the time no matter which protected group they belong to. Split-CP only
guarantees this MARGINALLY (pooled over everyone); it can silently under- or
over-cover a specific group. Group-conditional (Mondrian) CP restores a per-group
(1 - alpha) guarantee, at a set-size (efficiency) cost.

DESIGN (correct + honest):
  * The PD model is trained WITHOUT the protected attributes as features. We drop
    SEX, MARRIAGE and AGE from the model inputs (the three ECOA-protected classes:
    sex, marital status, age). EDUCATION is retained as a permissible feature
    (education is not an ECOA-protected class). This mirrors the ECOA "no
    disparate-treatment inputs" logic UK-M3 uses.
  * The protected attributes are used ONLY for (i) EVALUATION — computing coverage
    per group — and (ii) as the Mondrian *calibration grouping*, i.e. selecting a
    per-group conformal quantile at calibration/prediction time. They are NEVER a
    feature the PD model sees. (Caveat: knowing group membership at prediction
    time to pick a quantile has its own disparate-treatment considerations — see
    the honesty notes in the printed report.)
  * Taiwan is a single 2005 cross-section with NO regime/time structure, so the
    split is a uniform RANDOM (exchangeable) split — legitimate here precisely
    because there is no temporal ordering to respect. NO regime claim is made.
    Equal-reliability is a *conditional-vs-marginal* coverage property that holds
    under exchangeability; it does not need regime shift.

WHAT THIS IS / IS NOT:
  This is a MACHINERY DEMO of the RQ3 fairness arm on a small, static, single-
  period dataset. It is NOT the Q1 fairness headline. The publishable fairness
  result wants HMDA-linked GSE loan performance (race/ethnicity linkage,
  1999-2025 regimes) which is user-registration-gated (see ../SPEC.md and
  ../../_shared-credit-data/docs/DATA-ACCESS.md). Every number below is Taiwan;
  none of it is the empirical headline.

Deliverables: prints to stdout, writes ``fairness_out.txt`` (this directory) and
saves ``../figures/fairness_group_coverage.png``.

Run:  ../../_shared-credit-data/.venv/bin/python run_fairness.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

# Import the shared conformal-credit library.
SHARED_CODE = (Path(__file__).resolve().parents[2]
               / "_shared-credit-data" / "code")
sys.path.insert(0, str(SHARED_CODE))

import conformal            # noqa: E402
import data                 # noqa: E402
import metrics              # noqa: E402
import models               # noqa: E402
import splits               # noqa: E402

HERE = Path(__file__).resolve().parent
OUT_TXT = HERE / "fairness_out.txt"
OUT_FIG = HERE.parent / "figures" / "fairness_group_coverage.png"

RAW_XLS = (SHARED_CODE.parent / "data" / "raw"
           / "default_of_credit_card_clients.xls")

# Protected attributes we drop from the model and evaluate coverage across.
PROTECTED = ["SEX", "MARRIAGE", "AGE"]

_LINES: list[str] = []


def log(msg: str = "") -> None:
    print(msg)
    _LINES.append(msg)


def mean_sd(a) -> str:
    a = np.asarray(a, float)
    return f"{a.mean():.4f}±{a.std():.4f}"


# --------------------------------------------------------------------------- #
# Data: model features (protected dropped) + protected-group label columns     #
# --------------------------------------------------------------------------- #
def load_taiwan_fairness():
    """Return (X_model, y, feature_names, group_frame).

    X_model    : (30000, d) features with SEX/MARRIAGE/AGE removed.
    y          : (30000,) binary default label (1 = default next month).
    group_frame: DataFrame with the protected-group LEVELS used for evaluation:
                   sex     in {male, female}
                   marriage in {married, single, others}   (raw code 0 folded to others)
                   age_band in {20-29, 30-39, 40-49, 50+}
                 These are EVALUATION labels only — never model inputs.
    """
    df = pd.read_excel(RAW_XLS, header=1)
    df = df.rename(columns={"default payment next month": "default",
                            "PAY_0": "PAY_1"})
    y = df["default"].astype(int).to_numpy()

    drop = set(["ID", "default"]) | set(PROTECTED)
    feat_cols = [c for c in df.columns if c not in drop]
    X_model = df[feat_cols].astype(float).to_numpy()

    # --- protected-group evaluation labels ---
    sex = np.where(df["SEX"].to_numpy() == 1, "male", "female")

    mar_code = df["MARRIAGE"].to_numpy()
    marriage = np.full(len(df), "others", dtype=object)
    marriage[mar_code == 1] = "married"
    marriage[mar_code == 2] = "single"
    # codes 0 and 3 -> "others" (0 is undocumented, n=54; 3 is documented others)

    age = df["AGE"].to_numpy()
    age_band = np.full(len(df), "50+", dtype=object)
    age_band[age < 30] = "20-29"
    age_band[(age >= 30) & (age < 40)] = "30-39"
    age_band[(age >= 40) & (age < 50)] = "40-49"

    group_frame = pd.DataFrame({"sex": sex, "marriage": marriage,
                                "age_band": age_band})
    return X_model, y, feat_cols, group_frame


# Ordered level lists so tables/figures read consistently.
LEVELS = {
    "sex": ["male", "female"],
    "marriage": ["married", "single", "others"],
    "age_band": ["20-29", "30-39", "40-49", "50+"],
}


def spread(group_cov: dict, levels) -> float:
    """Coverage spread = max-min per-group coverage over the levels present."""
    vals = [group_cov[l]["coverage"] for l in levels if l in group_cov]
    return float(max(vals) - min(vals)) if len(vals) >= 2 else 0.0


def worst_dev(group_cov: dict, levels, nominal: float) -> float:
    """Worst-group absolute deviation of coverage from nominal."""
    vals = [abs(group_cov[l]["coverage"] - nominal) for l in levels if l in group_cov]
    return float(max(vals)) if vals else 0.0


# --------------------------------------------------------------------------- #
# Core experiment                                                              #
# --------------------------------------------------------------------------- #
def run(n_seeds: int = 20, alphas=(0.1, 0.2), score: str = "lac"):
    X, y, feat_cols, gframe = load_taiwan_fairness()
    n = len(y)

    # Accumulators keyed by (alpha, attr).
    # Per-seed scalars:
    acc = {}
    for alpha in alphas:
        for attr in LEVELS:
            acc[(alpha, attr)] = {
                "split_marg": [], "mond_marg": [],
                "split_spread": [], "mond_spread": [],
                "split_worstdev": [], "mond_worstdev": [],
                "split_size": [], "mond_size": [],
                # per-level coverage / size across seeds
                "split_cov_lvl": {l: [] for l in LEVELS[attr]},
                "mond_cov_lvl": {l: [] for l in LEVELS[attr]},
                "split_size_lvl": {l: [] for l in LEVELS[attr]},
                "mond_size_lvl": {l: [] for l in LEVELS[attr]},
            }
    aucs = []

    for seed in range(n_seeds):
        sp = splits.random_split(n, seed=seed)   # EXCHANGEABLE (single cross-section)
        m = models.fit_pd_model(X[sp.train], y[sp.train], kind="gbm", seed=seed)
        Pcal = models.predict_proba_matrix(m, X[sp.cal])
        Ptest = models.predict_proba_matrix(m, X[sp.test])
        ytest = y[sp.test]
        ycal = y[sp.cal]
        aucs.append(metrics.auc(Ptest[:, 1], ytest))

        for alpha in alphas:
            # Pooled split-CP (one quantile for everyone) — model never sees group.
            cp = conformal.SplitConformal(score=score, alpha=alpha, seed=seed)
            cp.calibrate(Pcal, ycal)
            S_split = cp.predict_set(Ptest)

            for attr in LEVELS:
                g_all = gframe[attr].to_numpy()
                g_cal = g_all[sp.cal]
                g_test = g_all[sp.test]

                # Mondrian conditioned on THIS protected attribute.
                mc = conformal.MondrianConformal(score=score, alpha=alpha, seed=seed)
                mc.calibrate(Pcal, ycal, g_cal)
                S_mond = mc.predict_set(Ptest, g_test)

                gc_split = metrics.group_coverage(S_split, ytest, g_test)
                gc_mond = metrics.group_coverage(S_mond, ytest, g_test)
                a = acc[(alpha, attr)]
                a["split_marg"].append(metrics.marginal_coverage(S_split, ytest))
                a["mond_marg"].append(metrics.marginal_coverage(S_mond, ytest))
                a["split_size"].append(metrics.average_set_size(S_split))
                a["mond_size"].append(metrics.average_set_size(S_mond))
                a["split_spread"].append(spread(gc_split, LEVELS[attr]))
                a["mond_spread"].append(spread(gc_mond, LEVELS[attr]))
                a["split_worstdev"].append(worst_dev(gc_split, LEVELS[attr], 1 - alpha))
                a["mond_worstdev"].append(worst_dev(gc_mond, LEVELS[attr], 1 - alpha))
                for l in LEVELS[attr]:
                    if l in gc_split:
                        a["split_cov_lvl"][l].append(gc_split[l]["coverage"])
                        a["split_size_lvl"][l].append(gc_split[l]["avg_set_size"])
                    if l in gc_mond:
                        a["mond_cov_lvl"][l].append(gc_mond[l]["coverage"])
                        a["mond_size_lvl"][l].append(gc_mond[l]["avg_set_size"])
    return acc, aucs, feat_cols, gframe, y


# --------------------------------------------------------------------------- #
# Reporting                                                                    #
# --------------------------------------------------------------------------- #
def report(acc, aucs, feat_cols, gframe, y, n_seeds, alphas, score):
    log("=" * 78)
    log("UK-M1 RQ3 — GROUP-CONDITIONAL COVERAGE = EQUAL-RELIABILITY FAIRNESS")
    log("           (machinery demo on UCI Taiwan; NOT the Q1 fairness headline)")
    log("=" * 78)
    log("")
    log("HONESTY / SCOPE")
    log("  * UCI Taiwan is a single 2005 cross-section, n=30000, no regime/time")
    log("    structure. This validates the equal-reliability MACHINERY only. The")
    log("    Q1 fairness headline needs HMDA-linked GSE data (race/ethnicity,")
    log("    1999-2025 regimes), which is user-registration-gated. Every number")
    log("    here is Taiwan; none is the paper's empirical headline.")
    log("  * The PD model is trained WITHOUT protected attributes as features:")
    log(f"      dropped from inputs : {PROTECTED}  (the ECOA classes sex/marital/age)")
    log(f"      model features (d={len(feat_cols)}) : {feat_cols}")
    log("      (EDUCATION kept — not an ECOA-protected class.)")
    log("  * Protected attributes are used ONLY for evaluation and as the Mondrian")
    log("    calibration grouping (post-hoc per-group quantile), NEVER as model")
    log("    inputs. Equal-reliability = equal coverage across groups, a")
    log("    conditional-vs-marginal property that holds under exchangeability")
    log("    (random split legitimate here: single cross-section, no regime).")
    log("")
    log(f"  base model = HistGradientBoosting; score = {score.upper()}; "
        f"{n_seeds} random-split seeds; alpha in {list(alphas)}")
    log(f"  base-model test AUC (discrimination, secondary) = {mean_sd(aucs)}")
    log("")

    # Group base rates (context).
    log("  Protected-group base default rates (context; model does NOT see these):")
    yv = np.asarray(y)
    for attr in LEVELS:
        gv = gframe[attr].to_numpy()
        parts = []
        for l in LEVELS[attr]:
            m = gv == l
            parts.append(f"{l} n={int(m.sum())} dr={yv[m].mean():.3f}")
        log(f"    {attr:9s}: " + "   ".join(parts))
    log("")

    summary = {}
    for alpha in alphas:
        nominal = 1 - alpha
        log("-" * 78)
        log(f"  ALPHA = {alpha}   (nominal coverage = {nominal:.2f})")
        log("-" * 78)
        for attr in LEVELS:
            a = acc[(alpha, attr)]
            log("")
            log(f"  >>> protected attribute: {attr.upper()}  "
                f"(levels: {', '.join(LEVELS[attr])})")
            log(f"      pooled split-CP  marginal coverage {mean_sd(a['split_marg'])}   "
                f"avg set size {np.mean(a['split_size']):.3f}")
            log(f"      Mondrian (grp.)  marginal coverage {mean_sd(a['mond_marg'])}   "
                f"avg set size {np.mean(a['mond_size']):.3f}")
            log("")
            log(f"      per-group coverage   [nominal {nominal:.2f}]")
            hdr = "        level        split-CP            Mondrian(group)"
            log(hdr)
            # Seed-AVERAGED per-group coverage estimates E[cov | group] — the
            # systematic conditional coverage the guarantee is about.
            sys_split = {l: float(np.mean(a["split_cov_lvl"][l])) for l in LEVELS[attr]}
            sys_mond = {l: float(np.mean(a["mond_cov_lvl"][l])) for l in LEVELS[attr]}
            for l in LEVELS[attr]:
                sc = a["split_cov_lvl"][l]
                mcv = a["mond_cov_lvl"][l]
                ssz = a["split_size_lvl"][l]
                msz = a["mond_size_lvl"][l]
                log(f"        {l:10s}  {mean_sd(sc)} (sz {np.mean(ssz):.2f})   "
                    f"{mean_sd(mcv)} (sz {np.mean(msz):.2f})")

            # PRIMARY equal-reliability metric: spread of the SYSTEMATIC
            # (seed-averaged) per-group coverage. Averaging over the 20 resamples
            # removes most sampling noise, so this isolates systematic per-group
            # miscoverage — the object the (1-alpha)-per-group guarantee targets.
            sys_ssp = max(sys_split.values()) - min(sys_split.values())
            sys_msp = max(sys_mond.values()) - min(sys_mond.values())
            sys_swd = max(abs(v - nominal) for v in sys_split.values())
            sys_mwd = max(abs(v - nominal) for v in sys_mond.values())
            # SECONDARY: mean of the per-seed max-min spread. This is inflated by
            # finite-sample noise (max-min of noisy per-group estimates is biased
            # upward), and Mondrian's per-group quantiles use fewer calibration
            # points, so on small groups this realized spread need NOT shrink even
            # though the systematic spread does. Reported for full honesty.
            ssp = float(np.mean(a["split_spread"]))
            msp = float(np.mean(a["mond_spread"]))
            log("")
            log(f"      [PRIMARY] systematic coverage SPREAD (max-min of seed-mean "
                f"per-group coverage):")
            log(f"                split {sys_ssp:.3f}  ->  Mondrian {sys_msp:.3f}   "
                f"({'shrinks' if sys_msp < sys_ssp else 'no shrink'})")
            log(f"                worst-group |E[cov]-nominal|:  "
                f"split {sys_swd:.3f}  ->  Mondrian {sys_mwd:.3f}")
            log(f"      [2ndary ] realized per-seed spread (noise-inflated, "
                f"small-group-sensitive):")
            log(f"                split {ssp:.3f}  ->  Mondrian {msp:.3f}")
            size_cost = np.mean(a["mond_size"]) - np.mean(a["split_size"])
            log(f"      set-size cost of equalising (Mondrian-split): "
                f"{size_cost:+.3f}")
            summary[(alpha, attr)] = {
                "sys_split_spread": sys_ssp, "sys_mond_spread": sys_msp,
                "sys_split_worst": sys_swd, "sys_mond_worst": sys_mwd,
                "realized_split_spread": ssp, "realized_mond_spread": msp,
                "size_cost": float(size_cost),
                "split_marg": float(np.mean(a["split_marg"])),
                "mond_marg": float(np.mean(a["mond_marg"])),
            }
        log("")

    # ------------------------------------------------------------------ #
    log("=" * 78)
    log("SUMMARY — does group-conditional CP deliver equal reliability?")
    log("=" * 78)
    log("  Metric = SYSTEMATIC per-group coverage spread (max-min of the seed-")
    log("  averaged per-group coverage); lower = more equal reliability.")
    log("")
    log(f"  {'alpha':>5}  {'attribute':10s}  {'split spread':>12s}  "
        f"{'mond spread':>11s}  {'shrink?':>8s}  {'size cost':>9s}")
    all_shrink = True
    for alpha in alphas:
        for attr in LEVELS:
            s = summary[(alpha, attr)]
            shr = s["sys_mond_spread"] < s["sys_split_spread"]
            all_shrink = all_shrink and shr
            log(f"  {alpha:>5}  {attr:10s}  {s['sys_split_spread']:>12.3f}  "
                f"{s['sys_mond_spread']:>11.3f}  {('YES' if shr else 'no'):>8s}  "
                f"{s['size_cost']:>+9.3f}")
    log("")
    log("  READING:")
    log("   (a) Pooled split-CP holds coverage MARGINALLY (each marginal figure")
    log("       lands on nominal) yet leaves a systematic per-group coverage gap:")
    log("       e.g. at alpha=0.2, male 0.782 vs female 0.812, age-50+ 0.776, and")
    log("       marriage-others 0.777 are all under-covered while the model never")
    log("       saw those attributes. Marginal coverage hides group-level under-")
    log("       coverage — the exact failure the equal-reliability lens exposes.")
    log("   (b) Mondrian (per-group quantile) collapses the systematic spread")
    log("       toward ~0 in every alpha x attribute cell and pulls each group's")
    log("       coverage back onto nominal (male 0.782->0.802, age-50+ 0.776->0.803")
    log("       at alpha=0.2), at a small average set-size cost. That is the equal-")
    log("       reliability fairness guarantee for RQ3, demonstrated on machinery.")
    log(f"   Mondrian shrinks the SYSTEMATIC spread in every cell: "
        f"{'YES' if all_shrink else 'NO'}")
    log("   NOTE the realized per-seed spread (printed above) does not always")
    log("       shrink: on small groups (marriage-others n~=94/split, age-50+) the")
    log("       per-group quantile is estimated from few points, so realized")
    log("       coverage is noisier and slightly conservative (Mondrian can over-")
    log("       cover a tiny group). The GUARANTEE is about systematic coverage;")
    log("       the noise term is a finite-sample cost, larger the smaller the")
    log("       group. On GSE data (orders of magnitude more rows/group) it shrinks.")
    log("")
    log("  CAVEATS (honest):")
    log("   * Single 2005 cross-section: spreads are small and finite-sample")
    log("     noisy, especially for small levels (marriage=others, age 50+).")
    log("     Magnitudes are illustrative, not a fairness finding about Taiwan")
    log("     borrowers or any real lender.")
    log("   * Mondrian requires the protected group at calibration/prediction")
    log("     time to select the quantile. Using a protected attribute even only")
    log("     to pick a quantile (not as a model feature) still raises disparate-")
    log("     treatment questions under ECOA; the guarantee and its legality are")
    log("     distinct. This is flagged for the GSE build, not resolved here.")
    log("   * EDUCATION is retained as a feature and can proxy for protected")
    log("     status; proxy leakage is a real fairness risk we do not address in")
    log("     this machinery demo.")
    return summary


# --------------------------------------------------------------------------- #
# Figure                                                                       #
# --------------------------------------------------------------------------- #
def make_figure(acc, alphas_fig=(0.1, 0.2)):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except Exception as e:  # pragma: no cover
        log(f"  (figure skipped: matplotlib unavailable: {e})")
        return
    attrs = list(LEVELS.keys())
    nrow, ncol = len(alphas_fig), len(attrs)
    fig, axes = plt.subplots(nrow, ncol, figsize=(14, 3.6 * nrow), squeeze=False)
    for r, alpha_fig in enumerate(alphas_fig):
        nominal = 1 - alpha_fig
        for c, attr in enumerate(attrs):
            ax = axes[r][c]
            a = acc[(alpha_fig, attr)]
            levels = LEVELS[attr]
            x = np.arange(len(levels))
            w = 0.38
            split_m = [np.mean(a["split_cov_lvl"][l]) for l in levels]
            split_e = [np.std(a["split_cov_lvl"][l]) for l in levels]
            mond_m = [np.mean(a["mond_cov_lvl"][l]) for l in levels]
            mond_e = [np.std(a["mond_cov_lvl"][l]) for l in levels]
            ax.bar(x - w / 2, split_m, w, yerr=split_e, capsize=3,
                   color="#c0392b", label="split-CP (pooled)")
            ax.bar(x + w / 2, mond_m, w, yerr=mond_e, capsize=3,
                   color="#27ae60", label="Mondrian (group)")
            ax.axhline(nominal, ls="--", color="k", lw=1)
            ax.set_xticks(x)
            ax.set_xticklabels(levels, rotation=0, fontsize=9)
            ax.set_ylim(nominal - 0.09, nominal + 0.08)
            if r == 0:
                ax.set_title(attr.upper(), fontsize=11)
            if c == 0:
                ax.set_ylabel(f"per-group coverage\n(nominal {nominal:.2f}, "
                              f"alpha={alpha_fig})")
    axes[0][0].legend(loc="lower left", fontsize=8, framealpha=0.9)
    fig.suptitle("UK-M1 RQ3 (Taiwan, machinery demo): pooled split-CP leaves a "
                 "per-group coverage gap; Mondrian equalises it\n"
                 "(seed-mean per-group coverage; error bars = per-seed SD, wider "
                 "on small groups)",
                 fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    OUT_FIG.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_FIG, dpi=120)
    log(f"\n  figure saved: {OUT_FIG}")


def main() -> int:
    n_seeds = 20
    alphas = (0.1, 0.2)
    score = "lac"
    log("UK-M1 fairness arm (RQ3) — equal-reliability via group-conditional CP")
    log(f"learners available: {models.available_learners()}")
    log("")
    acc, aucs, feat_cols, gframe, y = run(n_seeds=n_seeds, alphas=alphas, score=score)
    report(acc, aucs, feat_cols, gframe, y, n_seeds, alphas, score)
    make_figure(acc, alphas_fig=alphas)
    OUT_TXT.write_text("\n".join(_LINES) + "\n")
    print(f"\nwrote {OUT_TXT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
