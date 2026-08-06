"""Protocol-v2 positive controls for attacks A1 and A2, run BEFORE any real result.

Each control mutates the raw stream only. `raw_scan.A1Acc/a1_verdict` and
`raw_scan.A2Acc/a2_verdict` are imported unchanged, so the attack code that judges
the control is byte-identical to the attack code that judges the data.

Control support: three declared origination-quarter files (see CTRL_KEYS). The
register does not fix the control's support; the full 107-quarter, 233 GB scan is
reserved for the real runs. Declared before running, never revised.
"""
from __future__ import annotations

import json
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from raw_scan import (  # noqa: E402
    A1Acc, A2Acc, C_BAC, C_LOAN, C_MOD, C_MONTH, C_PDEF,
    a1_verdict, a2_verdict, month_int, quarters, stream,
)

SEED = 0
CTRL_KEYS = ["2005Q1", "2007Q1", "2010Q1"]
HASH_KEY = "0000000000000000"          # fixed, so draws are chunk-independent
INJECT_RATE = 1 / 2000                 # A1 claim-false, per the register
EXTEND_LOAN_RATE = 0.005               # A2 claim-false, per the register
N_PANEL_CALM = 367                     # 87 control + 280 training, per the register
OUT = Path(__file__).resolve().parents[2] / "results"


def uhash(loan: np.ndarray, month: np.ndarray) -> np.ndarray:
    """Deterministic [0,1) draw per (loan, month), independent of chunking."""
    s = pd.Series([f"{a}|{b}" for a, b in zip(loan, month)], dtype="string")
    h = pd.util.hash_pandas_object(s, index=False, hash_key=HASH_KEY).to_numpy()
    return (h % np.uint64(1_000_000)).astype(np.float64) / 1_000_000.0


def scan(keys, mutator=None, acc_kinds=("a1", "a2")):
    qs = quarters()
    a1, a2 = A1Acc(), A2Acc()
    for k in keys:
        for ch in stream(qs[k].performance):
            if mutator is not None:
                ch = mutator(ch)
            if "a1" in acc_kinds:
                a1.add(ch)
            if "a2" in acc_kinds:
                a2.add(ch)
    a2.close()
    return a1, a2


# --------------------------------------------------------------------------- #
# pass 0: quantities the mutators need, measured from the real rows            #
# --------------------------------------------------------------------------- #
def pass0(keys):
    qs = quarters()
    bac_2016: Counter = Counter()
    flagged: list = []
    n_0812 = 0
    for k in keys:
        for ch in stream(qs[k].performance):
            m = month_int(ch)
            y16 = (m >= 201601) & (m <= 201612)
            v = ch[C_BAC].to_numpy()
            nz = y16 & (v != "")
            if nz.any():
                bac_2016.update(Counter(v[nz].tolist()))
            n_0812 += int(((m >= 200801) & (m <= 201212)).sum())
            sel = (ch[C_MOD].to_numpy() == "Y") & (m < 201401) & (m > 0)
            if sel.any():
                flagged.append(pd.DataFrame(
                    {"loan": ch[C_LOAN].to_numpy()[sel], "m": m[sel]}))
    fl = (pd.concat(flagged, ignore_index=True) if flagged
          else pd.DataFrame({"loan": [], "m": []}))
    return bac_2016, fl, n_0812


def build_a2_sets(fl: pd.DataFrame):
    """Return (extend_set, blank_set) as sets of 'loan|YYYYMM' strings."""
    if not len(fl):
        return set(), set()
    fl = fl.sort_values(["loan", "m"], kind="stable").reset_index(drop=True)
    mi = (fl["m"] // 100) * 12 + (fl["m"] % 100) - 1
    same = fl["loan"].to_numpy()
    new = np.ones(len(fl), dtype=bool)
    new[1:] = (same[1:] != same[:-1]) | (mi.to_numpy()[1:] != mi.to_numpy()[:-1] + 1)
    # claim-true: keep only the first month of each maximal run, blank the rest
    blank = {f"{l}|{m}" for l, m, k in
             zip(fl["loan"], fl["m"], new) if not k}
    # claim-false: extend a seeded 0.5 per cent of flagged loans by two months
    loans = pd.Series(sorted(set(fl["loan"])), dtype="string")
    h = pd.util.hash_pandas_object(loans, index=False, hash_key=HASH_KEY).to_numpy()
    draw = (h % np.uint64(1_000_000)).astype(np.float64) / 1_000_000.0
    chosen = set(loans[draw < EXTEND_LOAN_RATE].tolist())
    ext = set()
    for l, m in zip(fl["loan"], fl["m"]):
        if l in chosen:
            for step in (1, 2):
                y, mm = divmod((m // 100) * 12 + (m % 100) - 1 + step, 12)
                ext.add(f"{l}|{y * 100 + mm + 1}")
    return ext, blank


# --------------------------------------------------------------------------- #
# the four mutators                                                            #
# --------------------------------------------------------------------------- #
def make_a1_false(bac_2016: Counter):
    vals = np.array([v for v, _ in sorted(bac_2016.items())])
    wts = np.array([n for _, n in sorted(bac_2016.items())], dtype=float)
    wts = wts / wts.sum()
    cum = np.cumsum(wts)

    def mut(ch):
        ch = ch.copy()
        m = month_int(ch)
        win = (m >= 200801) & (m <= 201212)
        if not win.any():
            return ch
        u = uhash(ch[C_LOAN].to_numpy(), m)
        hit = win & (u < INJECT_RATE)
        if not hit.any():
            return ch
        pick = np.searchsorted(cum, (u[hit] / INJECT_RATE))
        pick = np.clip(pick, 0, len(vals) - 1)
        col = ch[C_BAC].to_numpy().copy()
        col[hit] = vals[pick]
        ch[C_BAC] = col
        return ch
    return mut


def a1_true(ch):
    ch = ch.copy()
    m = month_int(ch)
    b = ch[C_BAC].to_numpy().copy()
    b[m < 201401] = ""
    ch[C_BAC] = b
    p = ch[C_PDEF].to_numpy().copy()
    p[m < 201601] = ""
    ch[C_PDEF] = p
    return ch


def make_a2_mut(keyset: set, mode: str):
    def mut(ch):
        ch = ch.copy()
        m = month_int(ch)
        key = np.array([f"{l}|{mm}" for l, mm in zip(ch[C_LOAN].to_numpy(), m)])
        hit = np.array([k in keyset for k in key])
        if not hit.any():
            return ch
        col = ch[C_MOD].to_numpy().copy()
        col[hit] = "Y" if mode == "set" else ""
        ch[C_MOD] = col
        return ch
    return mut


def main() -> None:
    t0 = time.time()
    print(f"controls: SEED={SEED} hash_key={HASH_KEY} keys={CTRL_KEYS}", flush=True)
    bac16, fl, n_0812 = pass0(CTRL_KEYS)
    print(f"[pass0] 2016 BAC values={dict(bac16)} rows_2008_2012={n_0812:,} "
          f"flagged_pre2014={len(fl):,}  ({time.time()-t0:.0f}s)", flush=True)
    assert bac16, "no 2016 assistance codes in the control files"
    ext, blank = build_a2_sets(fl)
    print(f"[pass0] a2 extend_rows={len(ext):,} blank_rows={len(blank):,}", flush=True)

    res = {"seed": SEED, "control_keys": CTRL_KEYS, "n_panel_calm": N_PANEL_CALM,
           "pass0": {"bac_2016_dist": {k: int(v) for k, v in bac16.items()},
                     "rows_2008_2012": int(n_0812),
                     "flagged_pre2014_rows": int(len(fl)),
                     "a2_extend_rows": len(ext), "a2_blank_rows": len(blank)}}

    a1, _ = scan(CTRL_KEYS, make_a1_false(bac16), acc_kinds=("a1",))
    res["A1_claim_false"] = a1_verdict(a1)
    print(f"[A1 claim-FALSE] {res['A1_claim_false']['verdict']} "
          f"n_pre={res['A1_claim_false']['bac']['n_pre']:,} "
          f"n_all={res['A1_claim_false']['bac']['n_all']:,} "
          f"({time.time()-t0:.0f}s)", flush=True)

    a1, _ = scan(CTRL_KEYS, a1_true, acc_kinds=("a1",))
    res["A1_claim_true"] = a1_verdict(a1)
    print(f"[A1 claim-TRUE ] {res['A1_claim_true']['verdict']} "
          f"n_pre={res['A1_claim_true']['bac']['n_pre']:,} "
          f"({time.time()-t0:.0f}s)", flush=True)

    _, a2 = scan(CTRL_KEYS, make_a2_mut(ext, "set"), acc_kinds=("a2",))
    res["A2_claim_false"] = a2_verdict(a2, N_PANEL_CALM)
    print(f"[A2 claim-FALSE] {res['A2_claim_false']['verdict']} "
          f"R_pop={res['A2_claim_false']['R_pop']} "
          f"({time.time()-t0:.0f}s)", flush=True)

    _, a2 = scan(CTRL_KEYS, make_a2_mut(blank, "clear"), acc_kinds=("a2",))
    res["A2_claim_true"] = a2_verdict(a2, N_PANEL_CALM)
    print(f"[A2 claim-TRUE ] {res['A2_claim_true']['verdict']} "
          f"R_pop={res['A2_claim_true']['R_pop']} "
          f"({time.time()-t0:.0f}s)", flush=True)

    gate = {
        "A1": (res["A1_claim_false"]["verdict"] == "OVERTURNED"
               and res["A1_claim_true"]["verdict"] == "SURVIVES"),
        "A2": (res["A2_claim_false"]["verdict"] == "OVERTURNED"
               and res["A2_claim_true"]["verdict"] == "SURVIVES"),
    }
    res["gate"] = {k: ("ADMISSIBLE" if v else "INADMISSIBLE") for k, v in gate.items()}
    OUT.mkdir(exist_ok=True)
    (OUT / "v2_controls_a1a2.json").write_text(json.dumps(res, indent=1))
    print("GATE:", res["gate"], f"total {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
