"""Positive and power-floor controls for the UK-37 restriction test.

Built exactly as attacks/RESTRICTION-TEST-REGISTER.md specifies them, and run
through r3core.run_test with no parameter changed.

Direction, stated in the register and embodied here: the relabelled
second-charge segment is LOW intensity. Moving it into the regulated book at
2016Q2 dilutes the regulated arrears denominator (raising C_R) and raises
non-regulated intensity (lowering C_N); both push a straddling rho UP.
"""

import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "v2r2"))
sys.path.insert(0, str(HERE.parent / "v2"))
import r2common as R                                             # noqa: E402

SEED = 0
DECAY = 0.985                 # per quarter, identical on all three segments
R_CORE_A0 = 200_000           # arrears cases at 2009Q1
N_CORE_A0 = 40_000
SC_A0 = 80_000
I_R_CORE = 0.050              # possessions per arrears case per year
I_N_CORE = 0.050
I_SC = 0.008
MOVE_Q = "2016Q2"             # SC reported in N to 2016Q1, in R from 2016Q2
Y0, Y1 = 2009, 2025


def build(kind, n_core_a0=N_CORE_A0, r_fall=1.0, seed=SEED, noise=True):
    """Synthetic quarterly two-book panel.

    r_fall = 1.0  -> control A: every intensity constant, true rho 1.000
                     at every window; the only event is the relabelling.
    r_fall = 3.0  -> control B: R core's intensity declines uniformly in log
                     time by a factor of 3.00 from 2009 to T; N core and SC
                     flat.
    n_core_a0 scales the non-regulated core only (controls C1 and C2).
    """
    quarters = R.qlabels(Y0, Y1)
    n = len(quarters)
    j = np.arange(n, dtype=float)
    decay = DECAY ** j
    span = float(Y1 - Y0)                     # S = 16 years
    yrs = j / 4.0                             # years elapsed at quarter start

    A_rcore = R_CORE_A0 * decay
    A_ncore = n_core_a0 * decay
    A_sc = SC_A0 * decay

    i_rcore = I_R_CORE * (r_fall ** (-yrs / span))
    m_rcore = A_rcore * i_rcore / 4.0         # quarterly possession means
    m_ncore = A_ncore * I_N_CORE / 4.0
    m_sc = A_sc * I_SC / 4.0

    moved = np.array([q >= MOVE_Q for q in quarters])
    A_R = A_rcore + np.where(moved, A_sc, 0.0)
    A_N = A_ncore + np.where(moved, 0.0, A_sc)
    m_R = m_rcore + np.where(moved, m_sc, 0.0)
    m_N = m_ncore + np.where(moved, 0.0, m_sc)

    if noise:
        rng = np.random.default_rng(seed)
        P_R = rng.poisson(np.maximum(m_R, 0.0)).astype(float)
        P_N = rng.poisson(np.maximum(m_N, 0.0)).astype(float)
    else:
        # audit path only: the construction's exact means, no draws. Used to
        # check the registered arithmetic, never to produce a control verdict.
        P_R, P_N = np.maximum(m_R, 0.0), np.maximum(m_N, 0.0)

    panel = {"regulated": R.synth_frame(quarters, A_R, P_R),
             "non_regulated": R.synth_frame(quarters, A_N, P_N)}
    truth = {"kind": kind, "seed": seed, "decay_per_quarter": DECAY,
             "r_core_arrears_2009Q1": R_CORE_A0,
             "n_core_arrears_2009Q1": n_core_a0,
             "sc_arrears_2009Q1": SC_A0,
             "intensities": {"r_core_2009": I_R_CORE, "n_core": I_N_CORE,
                             "sc": I_SC},
             "r_core_intensity_fall_2009_to_T": r_fall,
             "relabelling_quarter": MOVE_Q,
             "true_rho_pre": 1.0 if r_fall == 1.0 else float(r_fall ** (6 / span)),
             "true_compression_everywhere": (
                 "1.000 in both books over every window" if r_fall == 1.0
                 else "R core falls by a factor of %.2f from 2009 to T" % r_fall),
             "poisson_draws": "quarterly possession counts only; arrears "
                              "stocks are fixed administrative counts"}
    return panel, truth


CONTROLS = [
    ("control_A", dict(kind="A", r_fall=1.0),
     "COLLAPSES",
     "compression FALSE by construction; only the relabelling moves the "
     "reported series"),
    ("control_B", dict(kind="B", r_fall=3.0),
     "SURVIVES",
     "compression TRUE by construction; the same relabelling laid underneath"),
    ("control_C1", dict(kind="C1", r_fall=3.0, n_core_a0=2_400),
     "UNDERPOWERED",
     "control B with the non-regulated core thinned so only the width floor "
     "can bite"),
    ("control_C2", dict(kind="C2", r_fall=3.0, n_core_a0=1_200),
     "UNDERPOWERED",
     "control B with the non-regulated core thinned until the terminal cell "
     "falls below the 25-possession event floor"),
]
