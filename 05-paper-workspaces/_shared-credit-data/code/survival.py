"""
survival.py — conformalised discrete-time survival for IFRS-9 LIFETIME PD.

This is the survival arm of UK-M1. Everything here is the multi-period analogue
of the single-period conformal machinery in ``conformal.py``: instead of a
one-shot default label we model a per-period hazard, integrate it into a
LIFETIME probability of default (cumulative default over a horizon ``H``), and
put a distribution-free conformal BAND around that lifetime PD whose coverage
guarantee is for the *realised multi-period default indicator*.

--------------------------------------------------------------------------- #
WHAT IS PRODUCED                                                             #
--------------------------------------------------------------------------- #

1. ``PooledLogisticHazard`` — a discrete-time hazard model fit on PERSON-PERIOD
   rows (the textbook discrete-time-survival / pooled-logistic-hazard design,
   Allison 1982; Singer & Willett 1993). One row per (loan, period) for every
   period the loan is *at risk* (i.e. alive at the start of the period). The
   binary target is ``event`` = 1 in the period the loan defaults, 0 otherwise;
   rows after default do not exist (the loan has left the risk set). A single
   pooled classifier estimates the discrete hazard

       h_t(x) = P(default in period t | survived to start of t, x),

   with a piecewise-constant baseline hazard (one dummy per period) plus the
   static-covariate effect. The lifetime PD over horizon ``H`` for covariate
   ``x`` is the cumulative default probability

       LPD(x) = 1 - Π_{t=0}^{H-1} (1 - h_t(x)).                          (†)

2. ``ConformalLifetimePD`` — split-conformal band around (†). The nonconformity
   score is the absolute lifetime residual

       s_i = | D_i - LPD(x_i) |,                                         (‡)

   where ``D_i = 1{loan i defaults at any period within the horizon}`` is the
   REALISED multi-period default indicator. Calibrating the finite-sample
   conformal quantile ``q̂ = conformal_quantile({s_i}, alpha)`` on a held-out set
   and reporting the band

       C(x) = [ LPD(x) - q̂ ,  LPD(x) + q̂ ]  (clipped to [0,1])

   gives, for a fresh loan,  P( D ∈ C(x) ) = P( s ≤ q̂ ) ≥ 1 - alpha,   (§)
   finite-sample, distribution-free, using EXACTLY the same order-statistic
   quantile (``conformal_quantile``) as the single-period predictors. Band WIDTH
   (U - L) is the efficiency cost, the lifetime analogue of set size.

3. Repair variants for when (§) fails across a regime boundary:
   - ``WeightedConformalLifetimePD`` — covariate-shift weighted band (Tibshirani
     et al. 2019) reusing ``weighted_conformal_quantile`` + ``DomainClassifier``.
     Corrects the covariate-drift part of the break only.
   - ``aci_lifetime_band`` — Adaptive Conformal Inference (Gibbs & Candès 2021)
     on the lifetime-residual stream: streams the test vintages in time order and
     adapts alpha_t so long-run coverage tracks 1-alpha under arbitrary drift.
   (A Mondrian / regime-conditional recalibration — give the crisis regime its
   own ``ConformalLifetimePD`` once a little in-regime data exists — is exercised
   directly in ``run_survival.py``; it is just ``ConformalLifetimePD`` calibrated
   on target-era rows.)

--------------------------------------------------------------------------- #
EXCHANGEABILITY ASSUMPTION — AND WHERE IT BREAKS (the paper's point)         #
--------------------------------------------------------------------------- #

The guarantee (§) holds iff the calibration residuals {s_i} and the test
residual s are EXCHANGEABLE. For the lifetime band this means the joint law of
(x, realised-multi-period-outcome) — hence the map x ↦ P(D | x) integrated by
(†) — is the same for calibration and test loans. Concretely it requires the
per-period hazards h_t(·) that actually generate the test loans' defaults to be
the ones the model calibrated on.

Under a macro regime shift this fails EXACTLY where a lifetime-PD guarantee
matters most. A crisis adds a systematic, feature-independent term to the hazard
of every borrower profile for the periods that fall in the crisis (‘the macro
shock’). A model trained and a band calibrated on pre-crisis vintages cannot see
that term, so the deployed LPD (†) UNDER-predicts default for any vintage whose
horizon reaches into the crisis: realised D turns 1 far more often than LPD
implies, the residuals (‡) grow, q̂ calibrated pre-crisis is too small, and the
band (§) loses coverage. The break is a genuine change in the conditional law
P(D | x) (a lifetime *concept* shift), not mere covariate drift — which is why
covariate-shift weighting only partially repairs it while the online-adaptive
band restores it. This negative-then-repair result is the contribution; see
``../../UKM1-conformal-credit/SPEC.md``.

--------------------------------------------------------------------------- #
DATA — WHY A LONGITUDINAL PANEL                                              #
--------------------------------------------------------------------------- #

A *realised multi-period default indicator* only exists for a loan tracked over
several periods, so the shared cross-sectional ``data.generate_regime_panel``
(one independent borrower per regime) cannot by itself carry a lifetime-PD
coverage claim. ``generate_survival_panel`` here is the discrete-time-survival
ANALOGUE of that panel: it reuses the identical feature→risk law
(beta = [1.6, -1.1, 0.6, 0, …]), the identical macro-shock mechanism (a
feature-independent crisis logit bump), and the identical covariate-drift
direction, but expands each loan into person-period rows so a realised lifetime
outcome exists. It is seeded ONLY through ``seed`` (numpy Generator). The shared
cross-sectional panel is still used in ``run_survival.py`` as the reference the
survival panel's per-regime risk escalation is matched against.

Randomness everywhere depends ONLY on the ``seed`` argument.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

import numpy as np
import pandas as pd

from conformal import conformal_quantile, weighted_conformal_quantile
from models import DomainClassifier

# Canonical column names (mirror data.py).
FEAT_PREFIX = "feat_"
EVENT_COL = "event"          # per-period default indicator (person-period target)
COHORT_COL = "cohort"        # "source" (pre-crisis) | "target" (crisis-crossing)
LOAN_COL = "loan_id"
PERIOD_COL = "period"        # discrete period index within a loan's life, 0..H-1
LIFE_DEFAULT_COL = "lifetime_default"   # D_i realised multi-period indicator {0,1}
TRUE_LPD_COL = "true_lifetime_pd"       # ground-truth LPD used to draw the trajectory


def _sigmoid(z: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-z))


# --------------------------------------------------------------------------- #
# Longitudinal synthetic survival panel (discrete-time analogue of the shared #
# cross-sectional regime panel)                                               #
# --------------------------------------------------------------------------- #
def generate_survival_panel(
    seed: int,
    n_source: int = 8000,
    n_target: int = 8000,
    horizon: int = 6,
    n_features: int = 6,
    base_period_hazard: float = 0.02,
    crisis_period: int = 3,
    crisis_logit_bump: float = 1.8,
    shift_strength: float = 0.35,
) -> dict:
    """Simulate a discrete-time survival panel with a KNOWN macro-shock.

    Two vintages sharing one feature→risk law:
      * ``source`` (pre-crisis book): every period is calm, no macro bump; the
        exchangeable pool used for training, calibration, and the within-regime
        test.
      * ``target`` (crisis-crossing book): identical structure, but from period
        ``crisis_period`` onward a feature-INDEPENDENT ``crisis_logit_bump`` is
        added to the period-hazard logit (the macro shock), AND the static
        covariates are drifted by ``shift_strength`` along the risk-increasing
        direction (covariate shift). The lifetime concept shift is the bump; the
        covariate shift is what weighted-CP can partially grab.

    Per-period hazard (identical law to ``data.generate_regime_panel``):
        logit h_t(x) = b0 + x·beta + bump(cohort, t),
        beta = [1.6, -1.1, 0.6, 0, …],  b0 = logit(base_period_hazard).
    A loan defaults the first period its Bernoulli(h_t) fires and then leaves the
    risk set; ``D_i`` = 1 if it ever fires within the horizon.

    Returns a dict with:
      "person_period" : long DataFrame (one row per at-risk loan-period) with
                        columns loan_id, period, feat_*, cohort, event.
      "loans"         : per-loan DataFrame with loan_id, cohort, feat_*,
                        lifetime_default (D), true_lifetime_pd, default_period.
      "feature_names" : list[str]
      "horizon"       : int
      "beta"          : np.ndarray (the true coefficient vector)
    """
    rng = np.random.default_rng(seed)
    d = int(n_features)
    H = int(horizon)

    beta = np.zeros(d)
    beta[0] = 1.6
    beta[1] = -1.1
    if d > 2:
        beta[2] = 0.6
    b0 = float(np.log(base_period_hazard / (1.0 - base_period_hazard)))
    shift_dir = np.zeros(d)
    shift_dir[0] = 1.0
    shift_dir[1] = -1.0

    pp_rows = []       # person-period rows
    loan_rows = []     # per-loan summaries
    loan_id = 0
    for cohort, n in (("source", n_source), ("target", n_target)):
        # target covariates drift along the risk-increasing direction.
        mu = shift_strength * shift_dir if cohort == "target" else np.zeros(d)
        X = rng.normal(loc=mu, scale=1.0, size=(n, d))
        # Per-period, per-loan bump: only the target book, only crisis periods.
        bump = np.zeros((n, H))
        if cohort == "target":
            for t in range(crisis_period, H):
                bump[:, t] = crisis_logit_bump
        # True per-period hazards for every loan × period (ground truth).
        base_logit = b0 + X @ beta                    # (n,)
        h = _sigmoid(base_logit[:, None] + bump)      # (n, H)
        true_lpd = 1.0 - np.prod(1.0 - h, axis=1)     # (n,)

        # Simulate survival trajectories.
        u = rng.random((n, H))
        fired = u < h                                 # would default in period t if at risk
        alive = np.ones(n, bool)
        default_period = np.full(n, -1, int)
        for t in range(H):
            at_risk = alive
            fire_now = at_risk & fired[:, t]
            default_period[fire_now] = t
            # emit person-period rows for every at-risk loan this period
            idx = np.where(at_risk)[0]
            for j in idx:
                row = {LOAN_COL: loan_id + j, PERIOD_COL: t, COHORT_COL: cohort,
                       EVENT_COL: int(fired[j, t])}
                for k in range(d):
                    row[f"{FEAT_PREFIX}{k}"] = X[j, k]
                pp_rows.append(row)
            alive = alive & (~fire_now)               # defaulters leave the risk set
        lifetime_default = (default_period >= 0).astype(int)
        for j in range(n):
            lr = {LOAN_COL: loan_id + j, COHORT_COL: cohort,
                  LIFE_DEFAULT_COL: int(lifetime_default[j]),
                  TRUE_LPD_COL: float(true_lpd[j]),
                  "default_period": int(default_period[j])}
            for k in range(d):
                lr[f"{FEAT_PREFIX}{k}"] = X[j, k]
            loan_rows.append(lr)
        loan_id += n

    pp = pd.DataFrame(pp_rows)
    loans = pd.DataFrame(loan_rows)
    feats = [f"{FEAT_PREFIX}{k}" for k in range(d)]
    return {"person_period": pp, "loans": loans, "feature_names": feats,
            "horizon": H, "beta": beta}


# --------------------------------------------------------------------------- #
# Discrete-time pooled-logistic hazard model                                  #
# --------------------------------------------------------------------------- #
@dataclass
class PooledLogisticHazard:
    """Pooled-logistic discrete-time hazard with a piecewise-constant baseline.

    Fit on person-period rows: design = [standardised static features |
    period-onehot(0..H-1)], target = per-period ``event``. One shared coefficient
    vector across periods for the covariate effect; one intercept per period for
    the baseline hazard (proportional-odds discrete hazard). The lifetime PD (†)
    is the cumulative default probability over the full horizon.
    """
    horizon: int
    seed: int = 0
    C: float = 1.0
    max_iter: int = 2000
    _coef: Optional[np.ndarray] = field(default=None, init=False)
    _mu: Optional[np.ndarray] = field(default=None, init=False)
    _sd: Optional[np.ndarray] = field(default=None, init=False)

    def _design(self, X_static: np.ndarray, periods: np.ndarray) -> np.ndarray:
        Xs = (np.asarray(X_static, float) - self._mu) / self._sd
        periods = np.asarray(periods, int).ravel()
        onehot = np.zeros((len(periods), self.horizon), float)
        onehot[np.arange(len(periods)), periods] = 1.0
        return np.hstack([Xs, onehot])

    def fit(self, X_static: np.ndarray, periods: np.ndarray, event: np.ndarray
            ) -> "PooledLogisticHazard":
        from sklearn.linear_model import LogisticRegression
        X_static = np.asarray(X_static, float)
        self._mu = X_static.mean(axis=0)
        self._sd = X_static.std(axis=0)
        self._sd[self._sd == 0] = 1.0
        D = self._design(X_static, periods)
        self._clf = LogisticRegression(C=self.C, max_iter=self.max_iter,
                                       random_state=self.seed)
        self._clf.fit(D, np.asarray(event, int).ravel())
        return self

    def hazard_matrix(self, X_static: np.ndarray) -> np.ndarray:
        """Per-period hazard h_t(x) for every loan × period -> shape (n, H)."""
        if self._clf is None:
            raise RuntimeError("fit() before hazard_matrix()")
        X_static = np.asarray(X_static, float)
        n = len(X_static)
        H = self.horizon
        out = np.empty((n, H))
        for t in range(H):
            D = self._design(X_static, np.full(n, t))
            out[:, t] = self._clf.predict_proba(D)[:, 1]
        return out

    def lifetime_pd(self, X_static: np.ndarray) -> np.ndarray:
        """LPD(x) = 1 - Π_t (1 - h_t(x))  over the full horizon."""
        h = self.hazard_matrix(X_static)
        return 1.0 - np.prod(1.0 - h, axis=1)


# --------------------------------------------------------------------------- #
# Conformalised lifetime-PD band                                              #
# --------------------------------------------------------------------------- #
@dataclass
class ConformalLifetimePD:
    """Split-conformal band around the lifetime PD (†) with a finite-sample
    coverage guarantee (§) for the realised multi-period default indicator.

    Nonconformity score (‡): s = |D - LPD|. Calibrate q̂ on a held-out set with
    the standard ``ceil((n+1)(1-alpha))/n`` order statistic (``conformal_quantile``);
    the band is LPD ± q̂ clipped to [0,1]. Valid under exchangeability of the
    calibration and test lifetime residuals — which the macro shock breaks.
    """
    alpha: float = 0.1
    qhat_: float = field(default=np.nan, init=False)
    cal_scores_: Optional[np.ndarray] = field(default=None, init=False)

    @staticmethod
    def scores(lpd: np.ndarray, D: np.ndarray) -> np.ndarray:
        return np.abs(np.asarray(D, float).ravel() - np.asarray(lpd, float).ravel())

    def calibrate(self, lpd_cal: np.ndarray, D_cal: np.ndarray) -> "ConformalLifetimePD":
        self.cal_scores_ = self.scores(lpd_cal, D_cal)
        self.qhat_ = conformal_quantile(self.cal_scores_, self.alpha)
        return self

    def band(self, lpd: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        lpd = np.asarray(lpd, float).ravel()
        lo = np.clip(lpd - self.qhat_, 0.0, 1.0)
        hi = np.clip(lpd + self.qhat_, 0.0, 1.0)
        return lo, hi

    def coverage_and_width(self, lpd: np.ndarray, D: np.ndarray) -> tuple[float, float]:
        """Realised coverage P(D ∈ band) and mean band width (efficiency)."""
        lpd = np.asarray(lpd, float).ravel()
        D = np.asarray(D, float).ravel()
        lo, hi = self.band(lpd)
        covered = (lo <= D) & (D <= hi)
        return float(np.mean(covered)), float(np.mean(hi - lo))


@dataclass
class WeightedConformalLifetimePD:
    """Covariate-shift weighted lifetime band (Tibshirani et al. 2019).

    Same score (‡), but each test loan gets its own weighted quantile using
    likelihood-ratio weights from a source-vs-target domain classifier. Recovers
    the coverage lost to the COVARIATE-drift component of a regime shift; it
    cannot see the feature-independent macro (concept) component, so under a true
    macro shock it repairs only partially — the honest limitation.
    """
    alpha: float = 0.1
    seed: int = 0
    cal_scores_: Optional[np.ndarray] = field(default=None, init=False)
    X_cal_: Optional[np.ndarray] = field(default=None, init=False)

    def calibrate(self, lpd_cal, D_cal, X_cal) -> "WeightedConformalLifetimePD":
        self.cal_scores_ = ConformalLifetimePD.scores(lpd_cal, D_cal)
        self.X_cal_ = np.asarray(X_cal, float)
        return self

    def coverage_and_width(self, lpd_test, D_test, X_test) -> tuple[float, float]:
        lpd_test = np.asarray(lpd_test, float).ravel()
        D_test = np.asarray(D_test, float).ravel()
        X_test = np.asarray(X_test, float)
        dom = DomainClassifier(seed=self.seed).fit(self.X_cal_, X_test)
        w_cal = dom.weights(self.X_cal_)
        w_test = dom.weights(X_test)
        covered = np.empty(len(lpd_test), bool)
        widths = np.empty(len(lpd_test))
        for i in range(len(lpd_test)):
            qh = weighted_conformal_quantile(self.cal_scores_, w_cal, self.alpha, w_test[i])
            lo = max(0.0, lpd_test[i] - qh)
            hi = min(1.0, lpd_test[i] + qh)
            covered[i] = (lo <= D_test[i]) and (D_test[i] <= hi)
            widths[i] = hi - lo
        return float(np.mean(covered)), float(np.mean(widths))


def aci_lifetime_band(cal_scores: np.ndarray, lpd_stream: np.ndarray,
                      D_stream: np.ndarray, alpha: float = 0.1,
                      gamma: float = 0.05) -> dict:
    """Adaptive Conformal Inference on the lifetime-residual stream (Gibbs &
    Candès 2021). Streams the test loans in TIME (vintage) order; after each
    realised outcome, alpha_t <- alpha_t + gamma*(alpha - err_t), and the band is
    rebuilt from the fixed source calibration scores at the clipped level
    alpha_t. Long-run coverage tracks 1-alpha under arbitrary drift; the widened
    band is the efficiency cost. Requires TIME-ORDERED input (do not shuffle).
    """
    cal_scores = np.asarray(cal_scores, float)
    lpd = np.asarray(lpd_stream, float).ravel()
    D = np.asarray(D_stream, float).ravel()
    n = len(lpd)
    covered = np.empty(n, bool)
    widths = np.empty(n)
    traj = np.empty(n)
    alpha_t = float(alpha)
    for t in range(n):
        traj[t] = alpha_t
        a = min(max(alpha_t, 0.0), 1.0)
        qh = conformal_quantile(cal_scores, a)
        lo = max(0.0, lpd[t] - qh)
        hi = min(1.0, lpd[t] + qh)
        cov = (lo <= D[t]) and (D[t] <= hi)
        covered[t] = cov
        widths[t] = hi - lo
        err = 0.0 if cov else 1.0
        alpha_t = alpha_t + gamma * (alpha - err)
    return {"coverage": float(np.mean(covered)),
            "avg_width": float(np.mean(widths)),
            "widths": widths, "alpha_traj": traj, "covered": covered}
