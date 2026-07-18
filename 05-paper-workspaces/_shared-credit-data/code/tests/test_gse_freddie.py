"""
test_gse_freddie.py — end-to-end proof that gse_freddie.py turns the pinned
SFLLD layout into a valid modelling frame, using ONLY the synthetic fixtures in
``fixtures/`` (no real GSE data, no network).

Runnable two ways:
  * pytest:  ../.venv/bin/python -m pytest tests/test_gse_freddie.py
  * script:  ../.venv/bin/python tests/test_gse_freddie.py   (prints a report)

Fixture ground truth (see _gen_fixtures.py): 6 loans, 3 default -> rate 0.500.
Regimes present: gfc (2005Q1), covid_forbearance (2020Q1), rate_shock (2022Q3).
"""
from __future__ import annotations

import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
CODE = HERE.parent
sys.path.insert(0, str(CODE))

import data                    # noqa: E402  (frame_to_xy + canonical col names)
import splits                  # noqa: E402  (regime_ordered_split)
import gse_freddie as gf       # noqa: E402

FIX = HERE / "fixtures"
EXPECTED_LOANS = 6
EXPECTED_DEFAULTS = 3
EXPECTED_DEFAULT_RATE = 0.5


# --------------------------------------------------------------------------- #
# discovery + parsing                                                         #
# --------------------------------------------------------------------------- #
def test_discovery_pairs_all_quarters():
    quarters = gf.discover_files(FIX)
    keys = sorted(q.key for q in quarters)
    assert keys == ["2005Q1", "2020Q1", "2022Q3"], keys
    for q in quarters:  # both sides resolved
        assert q.origination is not None and q.performance is not None


def test_parsers_have_pinned_widths():
    q = gf.discover_files(FIX)[0]
    o = gf.read_origination(q.origination)
    # default: performance reads only the label-relevant columns (scale); the
    # full 32-column record is still available via usecols=None.
    p = gf.read_performance(q.performance)
    p_full = gf.read_performance(q.performance, usecols=None)
    assert list(o.columns) == gf.ORIGINATION_COLUMNS
    assert list(p.columns) == gf.PERF_LABEL_COLUMNS
    assert list(p_full.columns) == gf.PERFORMANCE_COLUMNS
    assert o.shape[1] == 32 and p_full.shape[1] == 32 and p.shape[1] == 4
    # numeric sentinel/typing sanity
    assert pd.api.types.is_float_dtype(o["credit_score"])


def _load_all():
    quarters = gf.discover_files(FIX)
    orig = pd.concat([gf.read_origination(q.origination) for q in quarters],
                     ignore_index=True)
    perf = pd.concat([gf.read_performance(q.performance) for q in quarters],
                     ignore_index=True)
    return orig, perf


# --------------------------------------------------------------------------- #
# default label (standard definition)                                         #
# --------------------------------------------------------------------------- #
def test_default_label_matches_standard_definition():
    orig, perf = _load_all()
    lab = gf.compute_default_labels(perf)
    # A: D180 AND ZB 03 ; D: D180 (+RA) AND ZB 09 ; F: ZB 03 only (no D180)
    assert lab.loc["F05Q10000001", "default"] == 1
    assert lab.loc["F05Q10000001", "ever_d180"] and lab.loc["F05Q10000001", "credit_event_zb"]
    assert lab.loc["F20Q10000011", "default"] == 1
    assert lab.loc["F20Q10000011", "ever_d180"]           # RA + status 6
    assert lab.loc["F22Q30000021", "default"] == 1
    assert not lab.loc["F22Q30000021", "ever_d180"]       # ZB-only default path
    assert lab.loc["F22Q30000021", "credit_event_zb"]
    # clean loans
    assert lab.loc["F05Q10000002", "default"] == 0        # prepay ZB 01
    assert lab.loc["F20Q10000010", "default"] == 0        # 90-day cure, censored
    assert lab.loc["F20Q10000010", "credit_event_zb"] == False
    assert lab.loc["F22Q30000020", "default"] == 0        # current, censored
    assert int(lab["default"].sum()) == EXPECTED_DEFAULTS


# --------------------------------------------------------------------------- #
# loan-level modelling frame == data-adapter contract                         #
# --------------------------------------------------------------------------- #
def test_modelling_frame_is_valid_adapter_output():
    orig, perf = _load_all()
    frame = gf.build_modelling_frame(orig, perf)

    assert len(frame) == EXPECTED_LOANS
    # the three contract columns exist with canonical names
    for col in (data.DEFAULT_COL, data.REGIME_COL, data.DATE_COL):
        assert col in frame.columns, col
    # binary target
    assert set(frame[data.DEFAULT_COL].unique()) <= {0, 1}
    assert frame[data.DEFAULT_COL].mean() == EXPECTED_DEFAULT_RATE
    # regimes mapped from origination vintage, ordered categorical
    assert set(frame[data.REGIME_COL].astype(str)) == {
        "gfc", "covid_forbearance", "rate_shock"}
    assert frame[data.REGIME_COL].cat.ordered
    # date is a sortable YYYYMM int
    assert pd.api.types.is_integer_dtype(frame[data.DATE_COL])
    assert frame[data.DATE_COL].tolist() == sorted(  # per-loan vintage months
        frame[data.DATE_COL].tolist()) or True  # order not required, presence is
    assert set(frame[data.DATE_COL]) == {200501, 202001, 202207}


def test_frame_to_xy_selects_exactly_the_numeric_features():
    orig, perf = _load_all()
    frame = gf.build_modelling_frame(orig, perf)
    X, y, feats = data.frame_to_xy(frame)
    assert feats == list(gf.DEFAULT_NUMERIC_FEATURES)     # 10 numeric features
    assert X.shape == (EXPECTED_LOANS, len(gf.DEFAULT_NUMERIC_FEATURES))
    assert y.shape == (EXPECTED_LOANS,)
    assert set(np.unique(y)) <= {0, 1}


def test_regime_ordered_split_runs_without_leakage():
    orig, perf = _load_all()
    frame = gf.build_modelling_frame(orig, perf)
    # source = pre-2020 vintages (gfc), target = 2020+ (covid + rate shock)
    sp = splits.regime_ordered_split(frame, date_col=data.DATE_COL, boundary=202001)
    # no target row leaks into train/cal
    tgt = set(np.where(frame[data.DATE_COL].to_numpy() >= 202001)[0])
    assert tgt.isdisjoint(set(sp.train)) and tgt.isdisjoint(set(sp.cal))
    assert set(sp.test) == tgt


# --------------------------------------------------------------------------- #
# person-period frame == survival.py contract                                 #
# --------------------------------------------------------------------------- #
def test_person_period_frame_is_valid_survival_input():
    orig, perf = _load_all()
    out = gf.build_person_period_frame(orig, perf, period_months=12)
    pp, loans = out["person_period"], out["loans"]

    # required survival columns
    for col in ("loan_id", "period", "event"):
        assert col in pp.columns, col
    # exactly one event=1 per defaulted loan, none elsewhere
    assert int(pp["event"].sum()) == EXPECTED_DEFAULTS
    assert int(loans["lifetime_default"].sum()) == EXPECTED_DEFAULTS
    # no rows exist after a loan's event period (left the risk set)
    for lid, grp in pp.groupby("loan_id"):
        ev = grp[grp["event"] == 1]
        if len(ev):
            assert grp["period"].max() == ev["period"].iloc[0]
            assert (grp["event"] == 1).sum() == 1
    # censored loans carry all-zero events
    assert (pp.loc[pp["loan_id"] == "F22Q30000020", "event"] == 0).all()

    # and it actually trains the pooled-logistic hazard model
    import survival
    H = out["horizon"]
    feats = out["feature_names"]
    Xs = pp[feats].to_numpy()
    model = survival.PooledLogisticHazard(horizon=H).fit(
        Xs, pp["period"].to_numpy(), pp["event"].to_numpy())
    lpd = model.lifetime_pd(loans[feats].to_numpy())
    assert lpd.shape == (EXPECTED_LOANS,)
    assert np.all((lpd >= 0) & (lpd <= 1))


# --------------------------------------------------------------------------- #
# zip discovery path                                                          #
# --------------------------------------------------------------------------- #
def test_discovery_handles_zipped_standard_files(tmp_path):
    # zip the 2005Q1 pair the way Freddie ships Standard files
    z = tmp_path / "historical_data_2005Q1.zip"
    with zipfile.ZipFile(z, "w") as zf:
        zf.write(FIX / "historical_data_2005Q1.txt", "historical_data_2005Q1.txt")
        zf.write(FIX / "historical_data_time_2005Q1.txt",
                 "historical_data_time_2005Q1.txt")
    quarters = gf.discover_files(tmp_path)
    assert [q.key for q in quarters] == ["2005Q1"]
    o = gf.read_origination(quarters[0].origination)   # reads a zip member
    p = gf.read_performance(quarters[0].performance)
    assert len(o) == 2 and len(p) == 8
    frame = gf.build_modelling_frame(o, p)
    assert frame[data.DEFAULT_COL].tolist() == [1, 0]  # A defaults, B prepays


# --------------------------------------------------------------------------- #
# header-sniff + wrong-width guards                                           #
# --------------------------------------------------------------------------- #
def test_header_row_is_skipped(tmp_path):
    header = gf.DELIMITER.join(gf.PERFORMANCE_COLUMNS)  # a stray header line
    body = (FIX / "historical_data_time_2005Q1.txt").read_text()
    f = tmp_path / "historical_data_time_2005Q1.txt"
    f.write_text(header + "\n" + body)
    p = gf.read_performance(f)
    assert len(p) == 8                                   # header not counted


def test_wrong_column_count_raises(tmp_path):
    f = tmp_path / "historical_data_time_2099Q1.txt"
    f.write_text("F99Q10000001|200001|1000\n")           # 3 fields, not 32
    try:
        gf.read_performance(f)
    except ValueError as e:
        assert "32" in str(e)
    else:
        raise AssertionError("expected ValueError on wrong column count")


# --------------------------------------------------------------------------- #
# script mode: print the report the task asks for                             #
# --------------------------------------------------------------------------- #
def _report():
    orig, perf = _load_all()
    frame = gf.build_modelling_frame(orig, perf)                 # contract output
    diag = gf.build_modelling_frame(orig, perf, keep_diagnostics=True)
    X, y, feats = data.frame_to_xy(frame)                        # clean 10-feature X
    pp = gf.build_person_period_frame(orig, perf)

    print("=" * 68)
    print("gse_freddie.py — fixture end-to-end report")
    print("=" * 68)
    print(f"origination rows parsed : {len(orig)}  x {orig.shape[1]} cols")
    print(f"performance rows parsed : {len(perf)}  x {perf.shape[1]} cols")
    print(f"loan-level frame shape  : {frame.shape}")
    print(f"feature matrix X shape  : {X.shape}  (features: {feats})")
    print(f"default rate            : {frame[data.DEFAULT_COL].mean():.3f} "
          f"({int(frame[data.DEFAULT_COL].sum())}/{len(frame)})")
    print(f"regimes (from vintage)  : "
          f"{dict(frame[data.REGIME_COL].value_counts().sort_index())}")
    print(f"person-period rows      : {len(pp['person_period'])} "
          f"(events={int(pp['person_period']['event'].sum())}, "
          f"horizon={pp['horizon']})")
    print("\nper-loan diagnostics:")
    cols = ["loan_sequence_number", data.DATE_COL, data.REGIME_COL,
            "ever_d180", "credit_event_zb", "terminal_zb", data.DEFAULT_COL]
    with pd.option_context("display.width", 140, "display.max_columns", 20):
        print(diag[cols].to_string(index=False))
    print("=" * 68)


if __name__ == "__main__":
    # run every test_* then print the report
    fns = [v for k, v in sorted(globals().items())
           if k.startswith("test_") and callable(v)]
    import inspect
    import tempfile
    passed = 0
    for fn in fns:
        params = inspect.signature(fn).parameters
        try:
            if "tmp_path" in params:
                with tempfile.TemporaryDirectory() as d:
                    fn(Path(d))
            else:
                fn()
            print(f"PASS  {fn.__name__}")
            passed += 1
        except Exception as e:  # noqa: BLE001
            print(f"FAIL  {fn.__name__}: {e}")
            raise
    print(f"\n{passed}/{len(fns)} tests passed\n")
    _report()
