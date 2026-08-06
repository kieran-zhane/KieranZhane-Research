"""Positive controls for the five registered UK-16 v2 attacks.

Each attack gets a CONTROL-FALSE panel on which the claim is false by
construction and a CONTROL-TRUE panel on which it is true by construction.
The attack is run UNCHANGED on both. Failure of either gate makes the attack
inadmissible and its target claim UNTESTED.
"""
import numpy as np

from uk16v2 import Panel, SECS, qlist

QS = qlist()
N = len(QS)
QI = {q: i for i, q in enumerate(QS)}


def _noise(rng, n, sd=0.01):
    return np.exp(rng.normal(0.0, sd, n))


def _mk(poss, stock, inflow, loans=None):
    if loans is None:
        loans = {s: stock[s] * 20.0 for s in SECS}
    return Panel(QS, poss, stock, inflow, loans)


# ------------------------------------------------------------------ A1
def a1_control_false(rng):
    """Identical possession propensity in both sections (true contrast 1.00);
    a second-charge-like sub-book at 13.7 per cent of the section A arrears
    stock moves from B to A at 2016Q1, carrying 3x the arrears rate and 2x the
    possession rate of the host book."""
    p = 0.20
    hostA = 6000.0 * _noise(rng, N)
    hostB = 2000.0 * _noise(rng, N)
    stockA_host, stockB_host = 8.0 * hostA, 8.0 * hostB
    stock_X = 0.137 / (1 - 0.137) * float(stockA_host[QI["2016Q1"]])
    inflow_X = stock_X / 24.0                       # 3x the host arrears rate
    poss_X = 2.0 * p * inflow_X                     # 2x the host possession rate
    move = QI["2016Q1"]
    inA = np.zeros(N)
    inA[move:] = 1.0
    inflow = {"A": hostA + inflow_X * inA, "B": hostB + inflow_X * (1 - inA)}
    stock = {"A": stockA_host + stock_X * inA, "B": stockB_host + stock_X * (1 - inA)}
    poss = {"A": p * hostA + poss_X * inA, "B": p * hostB + poss_X * (1 - inA)}
    return _mk(poss, stock, inflow)


def a1_control_true(rng):
    """The same panel with the relabelling REMOVED and a genuine
    regulated-only compression of 3.90 imposed from 2020Q1."""
    p = 0.20
    hostA = 6000.0 * _noise(rng, N)
    hostB = 2000.0 * _noise(rng, N)
    stockA_host, stockB_host = 8.0 * hostA, 8.0 * hostB
    stock_X = 0.137 / (1 - 0.137) * float(stockA_host[QI["2016Q1"]])
    inflow_X = stock_X / 24.0
    poss_X = 2.0 * p * inflow_X
    pA = np.full(N, p)
    pA[QI["2020Q1"]:] = p / 3.90
    inflow = {"A": hostA, "B": hostB + inflow_X}
    stock = {"A": stockA_host, "B": stockB_host + stock_X}
    poss = {"A": pA * hostA, "B": p * hostB + poss_X}
    return _mk(poss, stock, inflow)


# ------------------------------------------------------------------ A2
def a2_control_false(rng):
    """Section A inflow troughs 10 to 12 quarters back from the possession
    year, planting the true minimum of C_A(2025) at 1.10 in a (w,l) cell the
    paper never evaluates, while the paper's own six cuts return about 2.55."""
    u = 0.3216
    fA = np.full(N, 1000.0)
    for q in ("2023Q1", "2023Q2", "2023Q3"):
        fA[QI[q]] = 1000.0 * u
    fB = np.full(N, 1000.0)
    pA = np.full(N, 400.0)
    pB = np.full(N, 250.0)
    for n in (1, 2, 3, 4):
        pA[QI[f"2009Q{n}"]] = 3419.8 / 4
    for y in (2023, 2024, 2025):
        for n in (1, 2, 3, 4):
            pA[QI[f"{y}Q{n}"]] = 250.0
    inflow = {"A": fA, "B": fB}
    stock = {"A": 8.0 * fA, "B": 8.0 * fB}
    return _mk({"A": pA, "B": pB}, stock, inflow)


def a2_control_true(rng):
    """Inflow exactly constant across the span, so every (w,l) cell returns the
    same factor by construction, planted at 3.00 for section A."""
    fA = np.full(N, 1000.0)
    fB = np.full(N, 1000.0)
    pA = np.full(N, 250.0)
    pB = np.full(N, 250.0)
    for n in (1, 2, 3, 4):
        pA[QI[f"2009Q{n}"]] = 750.0
    inflow = {"A": fA, "B": fB}
    stock = {"A": 8.0 * fA, "B": 8.0 * fB}
    return _mk({"A": pA, "B": pB}, stock, inflow)


# ------------------------------------------------------------------ A3
def a3_control_false(real, phi, rng):
    """Both segments given the aggregate propensity path (rho = 1.00 by
    construction) with quarterly overdispersion at the observed phi."""
    inflow = {s: real.sec("inflow", s).copy() for s in SECS}
    pC = real.sec("poss", "C") / real.sec("inflow", "C")
    poss, stock = {}, {}
    for s in SECS:
        mu = pC * inflow[s]
        k = np.maximum(mu / max(phi - 1.0, 1e-6), 1e-6)
        g = rng.gamma(k, 1.0 / k)
        poss[s] = np.maximum(mu * g, 0.0)
        stock[s] = real.sec("stock", s).copy()
    return _mk(poss, stock, inflow)


def a3_control_true(rng):
    """rho = 3.90 by construction, dispersion Poisson (phi = 1)."""
    fA = np.full(N, 6000.0)
    fB = np.full(N, 2000.0)
    pA = np.full(N, 0.20)
    pA[QI["2020Q1"]:] = 0.20 / 3.90
    poss = {"A": rng.poisson(pA * fA).astype(float),
            "B": rng.poisson(0.20 * fB).astype(float)}
    stock = {"A": 8.0 * fA, "B": 8.0 * fB}
    return _mk(poss, stock, {"A": fA, "B": fB})


# ------------------------------------------------------------------ A4
def a4_control_false(rng):
    """No true segment difference (both books compress by 3.90 from 2020) plus
    a planted 2025Q2 reclassification in section B sized to generate the whole
    published segment gap on its own."""
    fA = np.full(N, 6000.0)
    fB = np.full(N, 2000.0)
    pp = np.full(N, 0.20)
    pp[QI["2020Q1"]:] = 0.20 / 3.90
    poss = {"A": pp * fA, "B": pp * fB}
    pool_idx = [QI[f"{y}Q{n}"] for y in (2023, 2024, 2025) for n in (1, 2, 3, 4)]
    want = 0.20 * float(fB[pool_idx].sum())
    X = want - float(poss["B"][pool_idx].sum())
    poss["B"][QI["2025Q2"]] += X
    stock = {"A": 8.0 * fA, "B": 8.0 * fB}
    return _mk(poss, stock, {"A": fA, "B": fB})


def a4_control_true(rng):
    """A genuine segment gap of 3.90 present from 2020 and no reclassification
    anywhere."""
    fA = np.full(N, 6000.0)
    fB = np.full(N, 2000.0)
    pA = np.full(N, 0.20)
    pA[QI["2020Q1"]:] = 0.20 / 3.90
    poss = {"A": pA * fA, "B": 0.20 * fB}
    stock = {"A": 8.0 * fA, "B": 8.0 * fB}
    return _mk(poss, stock, {"A": fA, "B": fB})


# ------------------------------------------------------------------ A5
def _a5_panel(step_q, size=0.60):
    g = np.zeros(N)
    if step_q is not None:
        g[QI[step_q]:] = size
    poss = {"A": 1000.0 * np.exp(g), "B": np.full(N, 1000.0)}
    stock = {s: np.full(N, 100000.0) for s in SECS}
    inflow = {s: np.full(N, 10000.0) for s in SECS}
    return _mk(poss, stock, inflow)


def a5_control_false(rng):
    """g(t) flat except a single 0.60 log-point step at 2016Q1."""
    return _a5_panel("2016Q1")


def a5_control_true(rng):
    """g(t) flat except a 0.60 log-point step at 2023Q3, the Charter quarter."""
    return _a5_panel("2023Q3")
