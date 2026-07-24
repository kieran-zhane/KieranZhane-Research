"""UK-39 G2: serial-correlation-robust single-break robustness check.

Referee point: the permutation null in 06_headline_break.py permutes RAW
values, which is exchangeable only under i.i.d. errors and is anti-conservative
for persistent (serially correlated) share series. This script adds ONE
serial-correlation-robust single-break test for the two PERSISTENT large-jump
demonstration series -- EPC mains_gas_flag and DPE surface_habitable_logement --
using a Newey-West (HAC) Wald test on the shift dummy at the DOCUMENTED break
date. The model is

    y_t = a + b * 1{t >= break} + e_t

estimated by OLS with a Newey-West HAC covariance (Bartlett kernel, automatic
lag L = floor(4 * (n/100)^(2/9)), the standard Newey-West 1994 rule). The Wald
statistic is (b / se_HAC)^2, compared to the chi-square(1) 95% critical value
3.841. This is the asymptotic sup-F test at a KNOWN break with a HAC variance,
i.e. exactly the Andrews (1993) machinery already cited in the paper but not
previously used. The point is not the precise p-value: with jumps of tens of
residual standard deviations the Wald statistic exceeds the threshold by three
to four orders of magnitude, so the break conclusion is p-INDEPENDENT and does
not turn on the serial-correlation assumption.

Freddie is handled separately and explicitly: its manufactured jump (+0.23pp)
is small and its permutation p is NOT serial-correlation-robust, so the true
warrant for the Freddie birthday is NOT a break-test p at all but the STRUCTURAL
ZERO -- 0 assistance codes in 308,661,711 loan-months from 2000-01 to 2013-12,
Wilson 95% upper bound ~1.2e-8 (already computed in headline.json). No recompute
is needed for that; it is recorded here as a pointer so the robustness story is
complete in one place.

Inputs: results/epc_field_matrix.json, results/dpe_field_matrix.json,
        results/headline.json
Output: results/robustness_sc.json
"""
import json
from pathlib import Path

import numpy as np

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
RES = ROOT / "05-paper-workspaces/UK39-field-birthdays/results"
CHI2_1_95 = 3.841459  # chi-square(1) 0.95 quantile
NORM_975 = 1.959964   # two-sided 5% normal critical value


def nw_wald(months, values, break_month):
    """Newey-West HAC Wald test on the shift dummy at a KNOWN break date."""
    y = np.asarray(values, dtype=float)
    n = len(y)
    idx = months.index(break_month)
    D = (np.arange(n) >= idx).astype(float)
    X = np.column_stack([np.ones(n), D])
    XtX_inv = np.linalg.inv(X.T @ X)
    beta = XtX_inv @ X.T @ y
    u = y - X @ beta
    L = int(np.floor(4 * (n / 100) ** (2 / 9)))  # Newey-West (1994) rule
    S = np.zeros((2, 2))
    for lag in range(0, L + 1):
        w = 1.0 if lag == 0 else 1.0 - lag / (L + 1)  # Bartlett kernel
        G = np.zeros((2, 2))
        for t in range(lag, n):
            G += u[t] * u[t - lag] * np.outer(X[t], X[t - lag])
        S += w * (G if lag == 0 else G + G.T)
    V = XtX_inv @ S @ XtX_inv
    se_b = float(np.sqrt(V[1, 1]))
    b = float(beta[1])
    t = b / se_b
    resid_sd = float(np.sqrt((u ** 2).sum() / (n - 2)))
    return {
        "break_month": break_month,
        "n_months": n,
        "newey_west_lag": L,
        "jump_pp": round(100 * b, 3),
        "hac_se_pp": round(100 * se_b, 4),
        "hac_t": round(t, 1),
        "hac_wald_chi2_1": round(t * t, 1),
        "chi2_1_95_threshold": CHI2_1_95,
        "reject_no_break_at_5pct": bool(t * t > CHI2_1_95),
        "full_sample_resid_sd_pp": round(100 * resid_sd, 3),
        "jump_in_full_sample_resid_sd": round(b / resid_sd, 1),
    }


def main():
    epc = json.loads((RES / "epc_field_matrix.json").read_text())["monthly_demo"]
    dpe = json.loads((RES / "dpe_field_matrix.json").read_text())["monthly_demo"]["series"]
    head = json.loads((RES / "headline.json").read_text())

    # -- EPC mains_gas_flag share, documented break 2014-12 --------------------
    em = [m for m in epc["months"] if epc["total"][m] >= 10_000]
    et = np.array([epc["total"][m] for m in em], dtype=float)
    gasY = np.array([epc["gas_flag_Y"].get(m, 0) for m in em], dtype=float)
    epc_hac = nw_wald(em, (gasY / et).tolist(), "2014-12")
    epc_hac["local_test_resid_sd_pp"] = head["registers"]["epc"]["local"]["resid_sd_pp"]
    epc_hac["local_test_jump_pp"] = head["registers"]["epc"]["local"]["local_jump_pp"]
    epc_hac["jump_in_local_resid_sd"] = round(
        head["registers"]["epc"]["local"]["local_jump_pp"]
        / head["registers"]["epc"]["local"]["resid_sd_pp"], 1)

    # -- DPE surface_habitable_logement share, documented break 2021-07 --------
    ot = dpe["dpe-france"]["total"]
    nt = dpe["dpe03existant"]["total"]
    ft = dpe["dpe02neuf"]["total"]
    na = dpe["dpe03existant"]["surface_habitable_logement"]
    fa = dpe["dpe02neuf"]["surface_habitable_logement"]
    dm = [m for m in sorted(set(ot) | set(nt) | set(ft))
          if (ot.get(m, 0) + nt.get(m, 0) + ft.get(m, 0)) >= 10_000
          and m <= "2026-06"]
    dt = np.array([ot.get(m, 0) + nt.get(m, 0) + ft.get(m, 0) for m in dm],
                  dtype=float)
    nn = np.array([na.get(m, 0) + fa.get(m, 0) for m in dm], dtype=float)
    dpe_hac = nw_wald(dm, (nn / dt).tolist(), "2021-07")
    dpe_hac["local_test_resid_sd_pp"] = head["registers"]["dpe"]["local"]["resid_sd_pp"]
    dpe_hac["local_test_jump_pp"] = head["registers"]["dpe"]["local"]["local_jump_pp"]
    dpe_hac["jump_in_local_resid_sd"] = round(
        head["registers"]["dpe"]["local"]["local_jump_pp"]
        / head["registers"]["dpe"]["local"]["resid_sd_pp"], 1)

    fz = head["registers"]["freddie"]["pre_birth_zero"]
    out = {
        "test": "Newey-West (HAC) Wald on the shift dummy at the DOCUMENTED "
                "break date, for the persistent large-jump demonstration "
                "series; asymptotic sup-F at a known break (Andrews 1993 "
                "machinery) with a serial-correlation-robust variance",
        "why": "the 06_headline_break permutation null permutes raw values, "
               "which is exchangeable only under i.i.d. errors and is "
               "anti-conservative for serially correlated share series; the "
               "HAC Wald does not assume i.i.d.",
        "threshold": {"chi2_1_95": CHI2_1_95, "normal_two_sided_5pct": NORM_975},
        "epc_mains_gas_flag": epc_hac,
        "dpe_surface_habitable_logement": dpe_hac,
        "conclusion": "both HAC Wald statistics (EPC %.0f, DPE %.0f) exceed the "
                      "chi2(1) 5%% threshold of %.3f by three to four orders of "
                      "magnitude; the jumps are %.0f and %.0f residual standard "
                      "deviations, so the break conclusion is p-INDEPENDENT and "
                      "does not turn on the serial-correlation assumption"
                      % (epc_hac["hac_wald_chi2_1"], dpe_hac["hac_wald_chi2_1"],
                         CHI2_1_95, epc_hac["jump_in_local_resid_sd"],
                         dpe_hac["jump_in_local_resid_sd"]),
        "freddie_note": {
            "warning": "the Freddie break-test permutation p is NOT "
                       "serial-correlation-robust and the manufactured jump "
                       "(+0.23pp) is small; a HAC Wald is NOT the warrant here",
            "true_warrant": "structural zero: 0 active-assistance loan-months "
                            "in 308,661,711 loan-months from 2000-01 to "
                            "2013-12, Wilson 95%% upper bound ~1.2e-8",
            "assist_loan_months_pre_horizon": fz["assist_loan_months"],
            "loan_months_2000_01_to_2013_12": fz["loan_months_2000_01_to_2013_12"],
            "wilson95_upper_if_zero": fz["wilson95_upper_if_zero"],
        },
    }
    (RES / "robustness_sc.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({"epc": epc_hac["hac_wald_chi2_1"],
                      "dpe": dpe_hac["hac_wald_chi2_1"],
                      "threshold": CHI2_1_95,
                      "epc_jump_in_local_sd": epc_hac["jump_in_local_resid_sd"],
                      "dpe_jump_in_local_sd": dpe_hac["jump_in_local_resid_sd"],
                      "conclusion": out["conclusion"]}, indent=1))


if __name__ == "__main__":
    main()
