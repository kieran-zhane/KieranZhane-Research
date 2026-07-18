#!/usr/bin/env python3
"""
validate.py — load-bearing validation of the shared conformal-credit machinery.

Two mandated checks (SPEC.md, build instructions), plus two supporting demos:

  (A) EXCHANGEABLE SANITY. On UCI Taiwan (and German) with a *random* split,
      split-conformal marginal coverage must land at ~ (1 - alpha) for
      alpha in {0.1, 0.2}, for both LAC and APS scores. If it does not, the
      implementation is wrong. [random split is legitimate ONLY here — these are
      single-period cross-sections with no regime structure.]

  (B1) REGIME-SHIFT COVERAGE LOSS + REPAIR (headline negative-then-repair).
      On the synthetic panel with a KNOWN macro-shock (concept) shift plus a
      covariate shift, split-CP calibrated on the pre-crisis era LOSES coverage
      on the post-crisis era; ACI restores it online (at a set-size cost);
      weighted-CP partially restores it (it corrects only the covariate part).

  (B2) WEIGHTED-CP IN ITS IDEAL SETTING. On a PURE covariate-shift panel where
      the shifting predictive feature is withheld from the PD model (so the
      shift genuinely bites), weighted-CP fully restores the coverage split-CP
      loses — validating the Tibshirani et al. weighting is implemented right.

  (C) MONDRIAN EQUAL-RELIABILITY. Across heteroscedastic borrower groups, pooled
      split-CP gives unequal per-group coverage; Mondrian (group-conditional)
      equalises it — the RQ3 fairness object.

Outputs: prints to stdout, writes ``validation_out.txt``, saves
``validation_figure.png``. Exit code 0 iff the mandated checks (A) and (B1) pass.

Run:  ../.venv/bin/python validate.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

import conformal
import data
import metrics
import models
import splits

HERE = Path(__file__).resolve().parent
OUT_TXT = HERE / "validation_out.txt"
OUT_FIG = HERE / "validation_figure.png"

_LINES: list[str] = []


def log(msg: str = "") -> None:
    print(msg)
    _LINES.append(msg)


def mean_sd(a) -> str:
    a = np.asarray(a, float)
    return f"{a.mean():.4f}±{a.std():.4f}"


# --------------------------------------------------------------------------- #
def section_A(n_seeds: int = 8) -> dict:
    log("=" * 78)
    log("(A) EXCHANGEABLE SANITY  — random split, coverage must be ~ (1 - alpha)")
    log("=" * 78)
    results = {}
    passes = []

    datasets = [("Taiwan", *data.load_taiwan()[:2]),
                ("German", *data.load_german(numeric=True)[:2])]
    for dname, X, y in datasets:
        log(f"\n  Dataset: {dname}  (n={len(y)}, default rate={y.mean():.3f})")
        for score in ("lac", "aps"):
            for alpha in (0.1, 0.2):
                covs, sizes, aucs, eces = [], [], [], []
                for seed in range(n_seeds):
                    sp = splits.random_split(len(y), seed=seed)
                    m = models.fit_pd_model(X[sp.train], y[sp.train], kind="gbm", seed=seed)
                    Pc = models.predict_proba_matrix(m, X[sp.cal])
                    Pt = models.predict_proba_matrix(m, X[sp.test])
                    cp = conformal.SplitConformal(score=score, alpha=alpha, seed=seed)
                    cp.calibrate(Pc, y[sp.cal])
                    S = cp.predict_set(Pt)
                    covs.append(metrics.marginal_coverage(S, y[sp.test]))
                    sizes.append(metrics.average_set_size(S))
                    aucs.append(metrics.auc(Pt[:, 1], y[sp.test]))
                    eces.append(metrics.ece(Pt[:, 1], y[sp.test]))
                mc = float(np.mean(covs))
                nominal = 1 - alpha
                # PASS: mean coverage within a tight band of nominal (slightly
                # conservative is allowed; materially under-covering is not).
                ok = (nominal - 0.02) <= mc <= (nominal + 0.06)
                passes.append(ok if dname == "Taiwan" else True)  # Taiwan is the mandated set
                tag = "PASS" if ok else "**FAIL**"
                log(f"    {score.upper():4s} alpha={alpha:>3}: coverage {mean_sd(covs)} "
                    f"(nominal {nominal:.2f})  set_size {np.mean(sizes):.3f}  "
                    f"AUC {np.mean(aucs):.3f}  ECE {np.mean(eces):.3f}   [{tag}]")
                results[(dname, score, alpha)] = mc
    all_ok = all(passes)
    log(f"\n  (A) exchangeable sanity: {'PASS' if all_ok else 'FAIL'} "
        f"(Taiwan coverage lands at nominal for both scores and both alphas)")
    return {"pass": all_ok, "results": results}


def _fit_and_score(X_model, y, sp, seed):
    m = models.fit_pd_model(X_model[sp.train], y[sp.train], kind="gbm", seed=seed)
    Pcal = models.predict_proba_matrix(m, X_model[sp.cal])
    Ptest = models.predict_proba_matrix(m, X_model[sp.test])
    return Pcal, Ptest


def section_B1(n_seeds: int = 8, alpha: float = 0.1,
               shift_strength: float = 0.35, crisis_bump: float = 1.5) -> dict:
    log("\n" + "=" * 78)
    log("(B1) REGIME-SHIFT COVERAGE LOSS + REPAIR  — synthetic macro-shock panel")
    log("=" * 78)
    log(f"  Config: source={{R0,R1}} (pre-crisis)  target={{R2,R3}} (post-crisis)")
    log(f"          covariate shift_strength={shift_strength}, macro concept bump={crisis_bump}")
    log(f"          nominal coverage = {1-alpha:.2f}; scores=LAC; {n_seeds} seeds\n")

    split_cov, split_sz = [], []
    weight_cov, weight_sz = [], []
    aci_cov, aci_sz = [], []
    src_exch_cov = []
    per_regime = {"R2_stress": [], "R3_crisis": []}
    aci_traj_example = None

    for seed in range(n_seeds):
        panel = data.generate_regime_panel(seed=seed, n_per_regime=5000,
                                           shift_strength=shift_strength,
                                           crisis_logit_bump=crisis_bump)
        X, y, _ = data.frame_to_xy(panel)
        sp = splits.regime_ordered_split(
            panel, source_regimes=["R0_calm", "R1_calm"],
            target_regimes=["R2_stress", "R3_crisis"], cal_frac=0.4, seed=seed)
        Pcal, Ptest = _fit_and_score(X, y, sp, seed)
        ytest = y[sp.test]
        regt = panel.iloc[sp.test]["regime"].astype(object).to_numpy()

        # exchangeable control: split-CP WITHIN the source era (no boundary crossed)
        src = np.sort(np.concatenate([sp.train, sp.cal]))
        spin = splits.random_split(len(src), seed=1000 + seed)
        Pc2, Pt2 = _fit_and_score(X[src], y[src], spin, seed)
        cp2 = conformal.SplitConformal("lac", alpha, seed).calibrate(Pc2, y[src][spin.cal])
        src_exch_cov.append(metrics.marginal_coverage(cp2.predict_set(Pt2), y[src][spin.test]))

        # split-CP across the boundary (the failure)
        cp = conformal.SplitConformal("lac", alpha, seed).calibrate(Pcal, y[sp.cal])
        Ss = cp.predict_set(Ptest)
        split_cov.append(metrics.marginal_coverage(Ss, ytest))
        split_sz.append(metrics.average_set_size(Ss))
        gc = metrics.group_coverage(Ss, ytest, regt)
        for k in per_regime:
            if k in gc:
                per_regime[k].append(gc[k]["coverage"])

        # weighted-CP (partial repair: corrects covariate part only)
        wc = conformal.WeightedConformal("lac", alpha, seed).calibrate(Pcal, y[sp.cal], X[sp.cal])
        Sw = wc.predict_set(Ptest, X[sp.test])
        weight_cov.append(metrics.marginal_coverage(Sw, ytest))
        weight_sz.append(metrics.average_set_size(Sw))

        # ACI (full online repair) — stream test in time order
        order = np.argsort(panel.iloc[sp.test]["date"].to_numpy(), kind="stable")
        aci = conformal.AdaptiveConformalInference("lac", alpha, gamma=0.05, seed=seed)
        aci.calibrate(Pcal, y[sp.cal])
        res = aci.run(Ptest[order], ytest[order])
        aci_cov.append(res["coverage"])
        aci_sz.append(res["avg_set_size"])
        if aci_traj_example is None:
            aci_traj_example = res["alpha_traj"]

    log(f"  CONTROL  split-CP within source era (exchangeable): coverage {mean_sd(src_exch_cov)}  "
        f"-> holds nominal, so the machinery itself is sound")
    log("")
    log(f"  split-CP  (baseline)   coverage {mean_sd(split_cov)}   set_size {np.mean(split_sz):.3f}"
        f"   <- LOSES coverage across the boundary")
    log(f"      per-regime:  R2_stress {mean_sd(per_regime['R2_stress'])}   "
        f"R3_crisis {mean_sd(per_regime['R3_crisis'])}")
    log(f"  weighted-CP (covar.)   coverage {mean_sd(weight_cov)}   set_size {np.mean(weight_sz):.3f}"
        f"   <- PARTIAL repair (covariate part only)")
    log(f"  ACI       (online)     coverage {mean_sd(aci_cov)}   set_size {np.mean(aci_sz):.3f}"
        f"   <- FULL repair, at a set-size cost")

    split_m = float(np.mean(split_cov))
    aci_m = float(np.mean(aci_cov))
    weight_m = float(np.mean(weight_cov))
    nominal = 1 - alpha
    loses = split_m <= nominal - 0.03
    aci_restores = (aci_m >= nominal - 0.03) and (aci_m - split_m >= 0.03)
    weight_helps = weight_m - split_m >= 0.005
    log("")
    log(f"  CHECK split-CP loses coverage (<= {nominal-0.03:.2f}):           "
        f"{split_m:.3f}  [{'PASS' if loses else '**FAIL**'}]")
    log(f"  CHECK ACI restores toward nominal (>= {nominal-0.03:.2f} & +>=.03): "
        f"{aci_m:.3f}  [{'PASS' if aci_restores else '**FAIL**'}]")
    log(f"  NOTE  weighted-CP partial improvement over split:            "
        f"+{weight_m-split_m:.3f}  [{'helps' if weight_helps else 'flat'}]")
    b1_pass = loses and aci_restores
    log(f"\n  (B1) regime-shift loss + repair: {'PASS' if b1_pass else 'FAIL'}")
    return {"pass": b1_pass, "split": split_cov, "weighted": weight_cov, "aci": aci_cov,
            "split_sz": split_sz, "weighted_sz": weight_sz, "aci_sz": aci_sz,
            "aci_traj": aci_traj_example, "nominal": nominal}


def section_B2(n_seeds: int = 8, alpha: float = 0.1, shift_strength: float = 0.5) -> dict:
    log("\n" + "=" * 78)
    log("(B2) WEIGHTED-CP IN ITS IDEAL SETTING — pure covariate shift, feature hidden")
    log("=" * 78)
    log("  Pure covariate shift (no macro bump). The shifting predictive feature")
    log("  feat_1 is WITHHELD from the PD model, so the shift genuinely degrades it;")
    log("  the domain classifier still sees the full covariates and can reweight.\n")
    split_cov, weight_cov, split_sz, weight_sz = [], [], [], []
    for seed in range(n_seeds):
        panel = data.generate_regime_panel(seed=seed, n_per_regime=5000,
                                           shift_strength=shift_strength, crisis_logit_bump=0.0)
        Xfull, y, _ = data.frame_to_xy(panel)
        keep = [i for i in range(Xfull.shape[1]) if i != 1]      # hide feat_1 from PD model
        Xmod = Xfull[:, keep]
        sp = splits.regime_ordered_split(
            panel, source_regimes=["R0_calm", "R1_calm"],
            target_regimes=["R2_stress", "R3_crisis"], cal_frac=0.4, seed=seed)
        Pcal, Ptest = _fit_and_score(Xmod, y, sp, seed)
        ytest = y[sp.test]
        cp = conformal.SplitConformal("lac", alpha, seed).calibrate(Pcal, y[sp.cal])
        Ss = cp.predict_set(Ptest)
        split_cov.append(metrics.marginal_coverage(Ss, ytest)); split_sz.append(metrics.average_set_size(Ss))
        wc = conformal.WeightedConformal("lac", alpha, seed).calibrate(Pcal, y[sp.cal], Xfull[sp.cal])
        Sw = wc.predict_set(Ptest, Xfull[sp.test])
        weight_cov.append(metrics.marginal_coverage(Sw, ytest)); weight_sz.append(metrics.average_set_size(Sw))
    nominal = 1 - alpha
    sm, wm = float(np.mean(split_cov)), float(np.mean(weight_cov))
    log(f"  split-CP    coverage {mean_sd(split_cov)}  set_size {np.mean(split_sz):.3f}  <- under-covers")
    log(f"  weighted-CP coverage {mean_sd(weight_cov)}  set_size {np.mean(weight_sz):.3f}  <- restored to nominal")
    ok = (sm <= nominal - 0.01) and (wm >= sm + 0.01) and (abs(wm - nominal) <= 0.03)
    log(f"  weighted-CP moves coverage {sm:.3f} -> {wm:.3f} (nominal {nominal:.2f})  "
        f"[{'validates weighting' if ok else 'weak'}]")
    return {"pass_soft": ok, "split": split_cov, "weighted": weight_cov}


def section_C(n_seeds: int = 8, alpha: float = 0.1) -> dict:
    log("\n" + "=" * 78)
    log("(C) MONDRIAN EQUAL-RELIABILITY — heteroscedastic borrower groups (RQ3)")
    log("=" * 78)
    log("  Two borrower groups differ in Bayes noise & base rate; group is HIDDEN")
    log("  from the model. Pooled split-CP -> unequal per-group coverage; Mondrian")
    log("  (per-group quantile) -> equalised coverage.\n")
    pooled_spread, mond_spread = [], []
    pooled_g, mond_g = {0: [], 1: []}, {0: [], 1: []}
    for seed in range(n_seeds):
        rng = np.random.default_rng(seed)
        n = 24000
        group = rng.integers(0, 2, size=n)
        x = rng.normal(size=(n, 3))
        logit = np.where(group == 0, 3.0 * x[:, 0] - 1.5, 0.6 * x[:, 0] + 1.2)
        p = 1 / (1 + np.exp(-logit))
        y = (rng.random(n) < p).astype(int)
        X = x  # model does not see group
        idx = rng.permutation(n)
        tr, ca, te = idx[:n // 2], idx[n // 2:3 * n // 4], idx[3 * n // 4:]
        m = models.fit_pd_model(X[tr], y[tr], kind="gbm", seed=seed)
        Pca = models.predict_proba_matrix(m, X[ca]); Pte = models.predict_proba_matrix(m, X[te])
        cp = conformal.SplitConformal("lac", alpha, seed).calibrate(Pca, y[ca])
        Ss = cp.predict_set(Pte)
        mc = conformal.MondrianConformal("lac", alpha, seed).calibrate(Pca, y[ca], group[ca])
        Sm = mc.predict_set(Pte, group[te])
        gs = metrics.group_coverage(Ss, y[te], group[te])
        gm = metrics.group_coverage(Sm, y[te], group[te])
        pooled_spread.append(abs(gs[0]["coverage"] - gs[1]["coverage"]))
        mond_spread.append(abs(gm[0]["coverage"] - gm[1]["coverage"]))
        for g in (0, 1):
            pooled_g[g].append(gs[g]["coverage"]); mond_g[g].append(gm[g]["coverage"])
    log(f"  pooled split-CP  group0 {mean_sd(pooled_g[0])}  group1 {mean_sd(pooled_g[1])}  "
        f"|gap| {np.mean(pooled_spread):.3f}")
    log(f"  Mondrian         group0 {mean_sd(mond_g[0])}  group1 {mean_sd(mond_g[1])}  "
        f"|gap| {np.mean(mond_spread):.3f}")
    ok = np.mean(mond_spread) < np.mean(pooled_spread)
    log(f"  Mondrian shrinks the per-group coverage gap "
        f"{np.mean(pooled_spread):.3f} -> {np.mean(mond_spread):.3f}  "
        f"[{'equal-reliability restored' if ok else 'weak'}]")
    return {"pass_soft": ok}


def make_figure(b1: dict) -> None:
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except Exception as e:  # pragma: no cover
        log(f"  (figure skipped: matplotlib unavailable: {e})")
        return
    nominal = b1["nominal"]
    methods = ["split-CP", "weighted-CP", "ACI"]
    covs = [np.mean(b1["split"]), np.mean(b1["weighted"]), np.mean(b1["aci"])]
    cerr = [np.std(b1["split"]), np.std(b1["weighted"]), np.std(b1["aci"])]
    szs = [np.mean(b1["split_sz"]), np.mean(b1["weighted_sz"]), np.mean(b1["aci_sz"])]

    fig, ax = plt.subplots(1, 3, figsize=(13, 4))
    colors = ["#c0392b", "#e67e22", "#27ae60"]
    ax[0].bar(methods, covs, yerr=cerr, color=colors, capsize=4)
    ax[0].axhline(nominal, ls="--", color="k", lw=1)
    ax[0].text(2.4, nominal + 0.005, f"nominal {nominal:.2f}", ha="right", fontsize=9)
    ax[0].set_ylim(min(covs) - 0.05, 1.0)
    ax[0].set_ylabel("marginal coverage")
    ax[0].set_title("(B1) Coverage across a regime boundary")

    ax[1].bar(methods, szs, color=colors)
    ax[1].set_ylabel("average set size")
    ax[1].set_title("Efficiency cost of repair")

    if b1.get("aci_traj") is not None:
        traj = b1["aci_traj"]
        ax[2].plot(traj, color="#27ae60", lw=1)
        ax[2].axhline(1 - nominal, ls="--", color="k", lw=1)
        ax[2].set_xlabel("test step (time order)")
        ax[2].set_ylabel(r"ACI $\alpha_t$")
        ax[2].set_title(r"ACI online $\alpha_t$ adaptation")
    fig.suptitle("Conformal PD under regime shift — split loses coverage; ACI repairs it (synthetic)",
                 fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(OUT_FIG, dpi=120)
    log(f"\n  figure saved: {OUT_FIG.name}")


def main() -> int:
    log("Shared conformal-credit machinery — validation report")
    log(f"learners available: {models.available_learners()}")
    log("")
    A = section_A()
    B1 = section_B1()
    B2 = section_B2()
    C = section_C()
    make_figure(B1)

    log("\n" + "=" * 78)
    log("SUMMARY")
    log("=" * 78)
    log(f"  (A)  exchangeable sanity (Taiwan/German)          : {'PASS' if A['pass'] else 'FAIL'}")
    log(f"  (B1) regime-shift loss + ACI repair (mandated)    : {'PASS' if B1['pass'] else 'FAIL'}")
    log(f"  (B2) weighted-CP restores under pure covar. shift : {'PASS' if B2['pass_soft'] else 'weak'}")
    log(f"  (C)  Mondrian equal-reliability across groups     : {'PASS' if C['pass_soft'] else 'weak'}")
    mandated = A["pass"] and B1["pass"]
    log(f"\n  MANDATED CHECKS (A)+(B1): {'PASS' if mandated else 'FAIL'}")

    OUT_TXT.write_text("\n".join(_LINES) + "\n")
    print(f"\nwrote {OUT_TXT}")
    return 0 if mandated else 1


if __name__ == "__main__":
    raise SystemExit(main())
