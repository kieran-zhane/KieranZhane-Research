"""common.py -- v2 verification harness for UK-M3.

Reuses the RELEASED pipeline (code/run_xai_temporal_gse.py, code/models.py,
code/explainers.py) verbatim. The only change is that the parquet source path is
repointed from the vanished scratchpad copy to the canonical shared store, which
holds the identical 107 quarterly parts. Reproduction of the published numbers is
asserted in reproduce.py before any attack runs.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

WS = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/"
          "Portfolio/Summer 2026 Research/05-paper-workspaces/UKM3-xai-battery")
SHARED = WS.parent / "_shared-credit-data"
PARTS = SHARED / "data/processed/freddie_sample_parts"

sys.path.insert(0, str(SHARED / "code"))
sys.path.insert(0, str(WS / "code"))

import run_xai_temporal_gse as T          # noqa: E402
T.LOCAL = PARTS                            # repoint data source, nothing else

from run_xai_temporal_gse import (        # noqa: E402
    SEED, N_TRAIN, N_EVAL_POOL, N_RECOURSE, N_STABILITY, MODELS, METHODS,
    FEATURES, TARGET_REJECT_RATE, TOPK, TOPK_ALT, B_RETRAIN,
    load_blocks, build_base_zoo, fit_single_zoo, bootstrap_zoos,
    rejected_instances, flip_to_counterfactual,
)
from explainers import (                   # noqa: E402
    good_standing_reference, compute_attributions,
    permutation_importance_global as gimp,
)
from models import Zoo, fit_one, _positive_class_proba   # noqa: E402

OUT = WS / "results"
ATT = WS / "attacks"
CACHE = Path("/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---"
             "Kieran-s-MacBook-Air-Portfolio-Summer-2026-Research/"
             "a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/m3v2")
CACHE.mkdir(parents=True, exist_ok=True)

B_REFEREE = 10          # pre-registered bootstrap count (run_xai_referee.py)
BOOT_SEED0 = 1000


def impute_fn(Xtr_pre):
    med = np.nanmedian(Xtr_pre, axis=0)

    def impute(X):
        X = np.asarray(X, float).copy()
        bad = np.where(np.isnan(X))
        X[bad] = np.take(med, bad[1])
        return X
    return impute


def base_state():
    """Rebuild the EXACT released base state (same seeds, same slicing)."""
    pre, gfc, cutoff = load_blocks()
    pre = pre.sample(frac=1.0, random_state=SEED).reset_index(drop=True)
    gfc = gfc.sample(frac=1.0, random_state=SEED).reset_index(drop=True)

    Xpre = pre[FEATURES].to_numpy(float)
    ypre = pre["y"].to_numpy(int)
    Xtr_pre, ytr_pre = Xpre[:N_TRAIN], ypre[:N_TRAIN]
    Xev = Xpre[N_TRAIN:N_TRAIN + N_EVAL_POOL]
    yev = ypre[N_TRAIN:N_TRAIN + N_EVAL_POOL]
    Xtr_gfc = gfc[FEATURES].to_numpy(float)[:N_TRAIN]
    ytr_gfc = gfc["y"].to_numpy(int)[:N_TRAIN]

    impute = impute_fn(Xtr_pre)
    Xtr_pre, Xev, Xtr_gfc = impute(Xtr_pre), impute(Xev), impute(Xtr_gfc)
    base = build_base_zoo(Xtr_pre, ytr_pre, Xev, yev)
    return dict(base=base, Xtr_pre=Xtr_pre, ytr_pre=ytr_pre, Xev=Xev, yev=yev,
                Xtr_gfc=Xtr_gfc, ytr_gfc=ytr_gfc, cutoff=cutoff,
                pre=pre, gfc=gfc, impute=impute)


def matched_threshold(zoo, name, X_ref, reject_rate):
    """Released rule (run_xai_referee.matched_threshold), copied verbatim."""
    p = zoo.pd_orig(name, X_ref)
    return float(np.quantile(p, 1.0 - reject_rate))


def recourse_pack(base, name):
    """The released counterfactual construction for one model."""
    Xr = rejected_instances(base, name, N_RECOURSE, seed=SEED + 2)
    good_ref = good_standing_reference(base)
    cf, flipped, level = flip_to_counterfactual(base, name, Xr, good_ref)
    return Xr, cf, flipped, level, cf[flipped]


def survival(zoo, name, cf_valid, tau):
    return float(np.mean(zoo.pd_orig(name, cf_valid) < tau))
