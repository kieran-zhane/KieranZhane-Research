"""
_gen_fixtures.py — regenerate the synthetic SFLLD fixtures.

Writes tiny, headerless, pipe-delimited files in the EXACT published Freddie
SFLLD layout (32 origination fields, 32 performance fields) under
``tests/fixtures/``. The rows are entirely SYNTHETIC — no GSE data — and exist
only to exercise ``gse_freddie.py`` end-to-end. Field ORDER is taken from
``gse_freddie`` so it can never drift from the parser.

Fixture design (6 loans across 3 origination-quarter regimes):
  2005Q1 (gfc):               A defaults via D180 + ZB '03'; B prepays ('01')  -> 0
  2020Q1 (covid_forbearance): C 90-day then cures, censored -> 0; D D180 + REO '09'
  2022Q3 (rate_shock):        E current, censored -> 0; F short-sale '03' after
                              only 90-day (tests the ZB-only default path, no D180)
Expected: 3 defaults / 6 loans = 0.500 default rate.

Run:  ../.venv/bin/python tests/_gen_fixtures.py
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))  # code/ on path for the column lists

from gse_freddie import (  # noqa: E402
    DELIMITER, ORIGINATION_COLUMNS, PERFORMANCE_COLUMNS,
)

FIX = HERE / "fixtures"
FIX.mkdir(parents=True, exist_ok=True)


def _row(values: dict, columns: list[str]) -> str:
    """Order a {col: value} dict by ``columns``; missing -> empty field."""
    out = []
    for c in columns:
        v = values.get(c, "")
        out.append("" if v is None else str(v))
    if len(out) != len(columns):  # defensive
        raise AssertionError(f"row width {len(out)} != {len(columns)}")
    return DELIMITER.join(out)


def orig_row(**kw) -> str:
    return _row(kw, ORIGINATION_COLUMNS)


def perf_row(**kw) -> str:
    return _row(kw, PERFORMANCE_COLUMNS)


def write(name: str, lines: list[str]) -> None:
    (FIX / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {name}  ({len(lines)} rows)")


# --------------------------------------------------------------------------- #
# Origination files (one per quarter)                                         #
# --------------------------------------------------------------------------- #
def _base_orig(seq, cs, fpd, mat, upb, ltv, cltv, dti, rate, state, mi, units=1):
    return orig_row(
        credit_score=cs, first_payment_date=fpd, first_time_homebuyer_flag="N",
        maturity_date=mat, msa=31080, mi_pct=mi, number_of_units=units,
        occupancy_status="P", original_cltv=cltv, original_dti=dti,
        original_upb=upb, original_ltv=ltv, original_interest_rate=rate,
        channel="R", ppm_flag="N", amortization_type="FRM", property_state=state,
        property_type="SF", postal_code=90000, loan_sequence_number=seq,
        loan_purpose="P", original_loan_term=360, number_of_borrowers="02",
        seller_name="Other sellers", servicer_name="Other servicers",
        super_conforming_flag="", pre_relief_refinance_loan_seq_num="",
        program_indicator=9, relief_refinance_indicator="",
        property_valuation_method=2, interest_only_indicator="N",
        mi_cancellation_indicator=7,
    )


write("historical_data_2005Q1.txt", [
    _base_orig("F05Q10000001", 680, 200503, 203502, 200000, 80, 80, 38, 5.875, "CA", 0),
    _base_orig("F05Q10000002", 760, 200504, 203503, 150000, 70, 70, 30, 5.750, "TX", 0),
])
write("historical_data_2020Q1.txt", [
    _base_orig("F20Q10000010", 720, 202003, 205002, 300000, 90, 90, 42, 3.500, "FL", 25),
    _base_orig("F20Q10000011", 640, 202003, 205002, 280000, 95, 95, 45, 3.750, "NV", 30),
])
write("historical_data_2022Q3.txt", [
    _base_orig("F22Q30000020", 780, 202208, 205207, 350000, 75, 75, 35, 6.500, "NY", 0),
    _base_orig("F22Q30000021", 610, 202208, 205207, 400000, 97, 97, 48, 7.000, "AZ", 35),
])


# --------------------------------------------------------------------------- #
# Performance files (one per quarter, monthly rows per loan)                  #
# --------------------------------------------------------------------------- #
def _p(seq, mrp, upb, clds, age, rate, rem=350, zb="", zbdate=""):
    return perf_row(
        loan_sequence_number=seq, monthly_reporting_period=mrp,
        current_actual_upb=upb, current_loan_delinquency_status=clds,
        loan_age=age, remaining_months_to_legal_maturity=rem,
        defect_settlement_date="", modification_flag="",
        zero_balance_code=zb, zero_balance_effective_date=zbdate,
        current_interest_rate=rate, current_non_interest_bearing_upb=0,
        ddlpi=mrp, interest_bearing_upb=upb,
    )


# 2005Q1 performance --------------------------------------------------------
A = "F05Q10000001"   # default: D180 climb then short sale (ZB 03)
B = "F05Q10000002"   # clean: voluntary payoff (ZB 01)
write("historical_data_time_2005Q1.txt", [
    _p(A, 200504, 200000, 0, 1, 5.875, 359),
    _p(A, 200704, 190000, 0, 25, 5.875, 335),
    _p(A, 200709, 189500, 5, 30, 5.875, 330),
    _p(A, 200710, 189500, 6, 31, 5.875, 329),                 # D180 reached
    _p(A, 200711, 0, 6, 32, 5.875, 328, zb="03", zbdate=200711),  # short sale
    _p(B, 200505, 150000, 0, 1, 5.750, 359),
    _p(B, 201005, 120000, 0, 61, 5.750, 299),
    _p(B, 201006, 0, 0, 62, 5.750, 298, zb="01", zbdate=201006),  # prepaid
])

# 2020Q1 performance --------------------------------------------------------
C = "F20Q10000010"   # clean: 90-day delinquency then cures, still active
D = "F20Q10000011"   # default: D180 -> REO acquisition ('RA') -> REO disp ('09')
write("historical_data_time_2020Q1.txt", [
    _p(C, 202004, 300000, 0, 1, 3.500, 359),
    _p(C, 202105, 295000, 1, 14, 3.500, 346),
    _p(C, 202106, 295000, 2, 15, 3.500, 345),
    _p(C, 202107, 295000, 3, 16, 3.500, 344),                 # 90-119d, NOT D180
    _p(C, 202110, 293000, 0, 19, 3.500, 341),                 # cured
    _p(C, 202301, 285000, 0, 34, 3.500, 326),                 # censored, active
    _p(D, 202004, 280000, 0, 1, 3.750, 359),
    _p(D, 202108, 278000, 4, 17, 3.750, 343),
    _p(D, 202109, 278000, 5, 18, 3.750, 342),
    _p(D, 202110, 278000, 6, 19, 3.750, 341),                 # D180 reached
    _p(D, 202203, 278000, "RA", 24, 3.750, 336),              # REO acquisition
    _p(D, 202206, 0, "RA", 27, 3.750, 333, zb="09", zbdate=202206),  # REO disp
])

# 2022Q3 performance --------------------------------------------------------
E = "F22Q30000020"   # clean: current, censored active
F = "F22Q30000021"   # default via ZB-only path: 90-day then short sale ('03')
write("historical_data_time_2022Q3.txt", [
    _p(E, 202209, 350000, 0, 1, 6.500, 359),
    _p(E, 202301, 348000, 0, 5, 6.500, 355),
    _p(E, 202306, 345000, 0, 10, 6.500, 350),                 # censored, active
    _p(F, 202209, 400000, 0, 1, 7.000, 359),
    _p(F, 202212, 399000, 1, 4, 7.000, 356),
    _p(F, 202301, 399000, 2, 5, 7.000, 355),
    _p(F, 202302, 399000, 3, 6, 7.000, 354),                  # 90-119d, NOT D180
    _p(F, 202303, 0, 3, 7, 7.000, 353, zb="03", zbdate=202303),  # short sale
])

print("\nfixtures regenerated in", FIX)
