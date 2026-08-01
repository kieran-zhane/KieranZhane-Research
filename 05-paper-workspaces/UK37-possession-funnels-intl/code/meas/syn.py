"""Reference synthetic constructions, section 2.6 of the register.

SYN-A, SYN-B, SYN-C1 and SYN-C2 are the four adjudicated restriction-test
controls and are built by calling code/v2r3/r3controls.py unchanged.
SYN-A0, SYN-FAT, SYN-THIN, SYN-NB(p) and SYN-SEAS are built here, each as the
register defines it, on the same core construction.
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
CODE = HERE.parent
sys.path.insert(0, str(CODE / "v2r3"))
sys.path.insert(0, str(CODE / "v2r2"))
sys.path.insert(0, str(CODE / "v2"))
import r2common as R                                             # noqa: E402
import r3controls as C3                                          # noqa: E402

import meascore as M                                             # noqa: E402

SEED = 0
DECAY = C3.DECAY
R_CORE_A0 = C3.R_CORE_A0
N_CORE_A0 = C3.N_CORE_A0
SC_A0 = C3.SC_A0
I_R_CORE = C3.I_R_CORE
I_N_CORE = C3.I_N_CORE
I_SC = C3.I_SC
MOVE_Q = C3.MOVE_Q
Y0, Y1 = C3.Y0, C3.Y1

SEASONAL = (1.9, 0.6, 1.0, 0.5)

# The chronology every synthetic panel carries. The relabelling quarter is the
# only window-moving change; the excluded endpoint years and the buffer are
# the ones the restriction-test register fixed.
SYN_CHRONOLOGY = {
    "moves": [{"quarter": MOVE_Q, "moves_window": True,
               "event": "the relabelled segment changes book"}],
    "integrity_candidates": [{"quarter": "2014Q2"}, {"quarter": "2015Q2"}],
    "excluded_endpoint_years": [2016, 2017, 2020, 2021],
    "buffer_quarters": 6,
    "break_set": ["2014Q2", "2016Q2", "2020Q1"],
}


def to_panel(frames, num="poss29", den="item5"):
    """Adapt a two-book frame dict to the procedure's panel shape."""
    out = {}
    for b, d in frames.items():
        f = pd.DataFrame(index=d.index)
        f["num"] = d[num].astype(float)
        f["den"] = d[den].astype(float)
        out[b] = f
    return out


def core(kind, r_fall=1.0, n_core_a0=N_CORE_A0, seed=SEED, noise="poisson",
         nb_phi=None, stock_scale=1.0, relabel=True, seasonal=False,
         move_q=MOVE_Q, sc_a0=SC_A0, i_sc=I_SC, i_r_core=I_R_CORE,
         y0=Y0, y1=Y1, planted=None):
    """The construction the four registered controls use, with the extra
    switches the register's other reference constructions need."""
    quarters = R.qlabels(y0, y1)
    n = len(quarters)
    j = np.arange(n, dtype=float)
    decay = DECAY ** j
    span = float(y1 - y0)
    yrs = j / 4.0
    A_rcore = R_CORE_A0 * stock_scale * decay
    A_ncore = n_core_a0 * stock_scale * decay
    A_sc = sc_a0 * stock_scale * decay
    i_rc = i_r_core * (r_fall ** (-yrs / span))
    m_rcore = A_rcore * i_rc / 4.0
    m_ncore = A_ncore * I_N_CORE / 4.0
    m_sc = A_sc * i_sc / 4.0
    if relabel:
        moved = np.array([q >= move_q for q in quarters])
    else:
        moved = np.zeros(n, bool)
    A_R = A_rcore + np.where(moved, A_sc, 0.0)
    A_N = A_ncore + np.where(moved, 0.0, A_sc)
    m_R = m_rcore + np.where(moved, m_sc, 0.0)
    m_N = m_ncore + np.where(moved, 0.0, m_sc)
    if planted:
        for q, size in planted:
            hit = np.array([qq >= q for qq in quarters], float)
            m_R = m_R * np.exp(size * hit)
    if seasonal:
        mult = np.array([SEASONAL[int(q[-1]) - 1] for q in quarters], float)
        m_R = m_R * mult
        m_N = m_N * mult
    rng = np.random.default_rng(seed)
    if noise == "none":
        P_R, P_N = np.maximum(m_R, 0.0), np.maximum(m_N, 0.0)
    elif noise == "nb":
        P_R = np.array([M.nb_draws(v, nb_phi, 1, rng)[0]
                        for v in np.maximum(m_R, 1e-9)])
        P_N = np.array([M.nb_draws(v, nb_phi, 1, rng)[0]
                        for v in np.maximum(m_N, 1e-9)])
    else:
        P_R = rng.poisson(np.maximum(m_R, 0.0)).astype(float)
        P_N = rng.poisson(np.maximum(m_N, 0.0)).astype(float)
    frames = {"regulated": R.synth_frame(quarters, A_R, P_R),
              "non_regulated": R.synth_frame(quarters, A_N, P_N)}
    truth = {"kind": kind, "seed": seed, "r_fall": r_fall,
             "n_core_a0": n_core_a0, "stock_scale": stock_scale,
             "relabel": bool(relabel), "seasonal": bool(seasonal),
             "noise": noise, "nb_phi": nb_phi, "move_quarter": move_q,
             "sc_a0": sc_a0, "i_sc": i_sc,
             "true_rho_everywhere": 1.0 if r_fall == 1.0 else None}
    return frames, truth


_THIN_CACHE = {}


def _thin_scale(target_min=20.0):
    if target_min in _THIN_CACHE:
        return _THIN_CACHE[target_min]
    lo, hi = 100.0, 40000.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        fr, _t = core("probe", r_fall=3.0, n_core_a0=mid, noise="none")
        p = to_panel(fr)
        c = M.cells_for(p, [2009, 2015, 2018, 2025], "mean4Q")
        mn = min(v["P"] for v in c.values())
        if mn > target_min:
            hi = mid
        else:
            lo = mid
    _THIN_CACHE[target_min] = 0.5 * (lo + hi)
    return _THIN_CACHE[target_min]


def make(name, seed=SEED, **kw):
    """Named reference construction -> (panel, chronology, truth)."""
    if name == "SYN-A":
        fr, tr = C3.build(kind="A", r_fall=1.0, seed=seed)
    elif name == "SYN-B":
        fr, tr = C3.build(kind="B", r_fall=3.0, seed=seed)
    elif name == "SYN-C1":
        fr, tr = C3.build(kind="C1", r_fall=3.0, n_core_a0=2_400, seed=seed)
    elif name == "SYN-C2":
        fr, tr = C3.build(kind="C2", r_fall=3.0, n_core_a0=1_200, seed=seed)
    elif name == "SYN-A0":
        fr, tr = core("A0", r_fall=1.0, relabel=False, seed=seed)
    elif name == "SYN-FAT":
        fr, tr = core("FAT", r_fall=3.0, stock_scale=20.0, seed=seed)
    elif name == "SYN-THIN":
        fr, tr = core("THIN", r_fall=3.0, n_core_a0=_thin_scale(), seed=seed)
    elif name.startswith("SYN-NB"):
        p = float(name.split("(")[1].rstrip(")"))
        fr, tr = core("NB", r_fall=3.0, noise="nb", nb_phi=p, seed=seed)
    elif name == "SYN-SEAS":
        fr, tr = core("SEAS", r_fall=3.0, seasonal=True, seed=seed)
    else:
        raise ValueError(name)
    tr = dict(tr)
    tr["name"] = name
    return to_panel(fr), dict(SYN_CHRONOLOGY), tr


def noiseless(name):
    if name == "SYN-A":
        fr, tr = C3.build(kind="A", r_fall=1.0, noise=False)
    elif name == "SYN-B":
        fr, tr = C3.build(kind="B", r_fall=3.0, noise=False)
    else:
        raise ValueError(name)
    return to_panel(fr), dict(SYN_CHRONOLOGY), tr
