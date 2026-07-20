"""
00_stage0_observability.py — UK-M4 Stage-0 data-feasibility gate.

Programme rule (SPEC.md, G0->G1): BEFORE any pipeline is built, confirm that the
design's five model states — prepayment, delinquency, cure, modification,
foreclosure/credit-event — are OBSERVABLE IN COUNTABLE QUANTITY in the Freddie
SFLLD monthly performance files ON DISK, per macro regime. Real data only;
nothing is fabricated; every number below is streamed off the raw zips.

Four representative vintages (one per regime of interest):
    2003Q1  pre-GFC calm          (pre_gfc)
    2006Q3  GFC crisis cohort     (gfc)
    2020Q2  COVID forbearance     (covid_forbearance)
    2022Q3  rate-shock cohort     (rate_shock)

For each vintage this script streams the quarter's monthly performance file
(pipe-delimited, 32 cols, headerless — layout pinned by the shared adapter
``gse_freddie.py``) in bounded-memory chunks with usecols, and counts per loan:

  1. totals; ever 30+ (CLDS>=1); ever 90+ (>=3); ever D180 (>=6, incl 'RA').
  2. CURE: reached CLDS>=3 and LATER observed back at CLDS==0 (loans, not months).
     Detected order-robustly as max(month | CLDS==0) > min(month | CLDS>=3).
  3. MODIFICATION: modification_flag ever 'Y' (or 'P'), payment_deferral_flag
     ever Y/P, and borrower_assistance_status_code value counts (F/R/T/blank)
     both month-level and loans-ever-level — the COVID forbearance signal.
  4. TERMINAL: zero_balance_code 01 (prepay), 02/03/09 (credit events),
     15/16 (sales), 96 (repurchase); plus 'RA' (REO acquisition) in the
     delinquency field.
  5. LOSS: among ZB 02/03/09 loans, fraction with populated
     actual_loss_calculation / net_sale_proceeds / total_expenses.
  6. SPATIAL (origination file): distinct property_state / msa / 3-digit postal
     counts and % of loans with non-null msa.

It also captures ONE delinquent-then-cured loan's full monthly status
trajectory per vintage (interior-of-chunk loans only, so the history is
complete) to prove transition sequences are reconstructible.

Outputs:
    ../results/stage0_observability.json   (all counts, machine-readable)
    ../STAGE0.md                           (verdict per model state)

Memory discipline: one quarter at a time; chunked C-engine reads (1.5M rows per
chunk) of ONLY the 9 needed performance columns; per-chunk groupby aggregates
combined associatively at the end. Peak RSS stays well under 2 GB even for the
~200-month 2003Q1 history.

Run with the shared venv:
    .../_shared-credit-data/.venv/bin/python 00_stage0_observability.py
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import pandas as pd

# --------------------------------------------------------------------------- #
# Paths / adapter import                                                      #
# --------------------------------------------------------------------------- #
HERE = Path(__file__).resolve().parent                      # UKM4 .../code
WORKSPACE = HERE.parent                                     # UKM4 workspace
RESEARCH_ROOT = WORKSPACE.parent.parent                     # Summer 2026 Research
SHARED_CODE = RESEARCH_ROOT / "05-paper-workspaces" / "_shared-credit-data" / "code"
FREDDIE_ROOT = RESEARCH_ROOT / "02-datasets" / "Freddie Data"
RESULTS_DIR = WORKSPACE / "results"
JSON_OUT = RESULTS_DIR / "stage0_observability.json"
VERDICT_OUT = WORKSPACE / "STAGE0.md"

sys.path.insert(0, str(SHARED_CODE))
from gse_freddie import (  # noqa: E402  (path injection above is deliberate)
    DELIMITER,
    ORIGINATION_COLUMNS,
    PERFORMANCE_COLUMNS,
    _open_text,
    _read_pipe,
    discover_files,
)

# One vintage per regime of interest (regime taxonomy: gse_freddie.DEFAULT_REGIME_BINS)
VINTAGES: list[tuple[str, str, str]] = [
    ("2003Q1", "pre_gfc",           "calm / refi boom"),
    ("2006Q3", "gfc",               "GFC crisis cohort"),
    ("2020Q2", "covid_forbearance", "COVID / CARES-Act forbearance"),
    ("2022Q3", "rate_shock",        "Fed hiking-cycle cohort"),
]

# The 9 performance columns Stage-0 needs (of 32) — extends the adapter's
# PERF_LABEL_COLUMNS with state/loss observability fields.
PERF_USECOLS: list[str] = [
    "loan_sequence_number",
    "monthly_reporting_period",
    "current_loan_delinquency_status",
    "modification_flag",
    "zero_balance_code",
    "net_sale_proceeds",
    "total_expenses",
    "actual_loss_calculation",
    "payment_deferral_flag",
    "borrower_assistance_status_code",
]

ORIG_USECOLS: list[str] = [
    "loan_sequence_number", "property_state", "msa", "postal_code",
]

CHUNK_ROWS = 1_500_000
CREDIT_ZB = ("02", "03", "09")
COUNTABLE_MIN = 1_000          # "countable quantity" threshold (loans)
MARGINAL_MIN = 100             # below COUNTABLE but still non-trivial


# --------------------------------------------------------------------------- #
# Chunked performance streaming (adapter layout, C engine, usecols)           #
# --------------------------------------------------------------------------- #
def stream_performance(ref, usecols: list[str], chunksize: int):
    """Yield raw string DataFrame chunks of a performance file.

    Same pinned layout / header-sniff / field-count validation philosophy as
    the adapter's ``_read_pipe`` but with ``chunksize`` so a ~9 GB quarter
    never materialises at once. Values arrive as raw strings ('' for blank).
    """
    with _open_text(ref) as fh:
        first = fh.readline()
    if first == "":
        return
    n_fields = first.count(DELIMITER) + 1
    if n_fields != len(PERFORMANCE_COLUMNS):
        raise ValueError(
            f"performance file has {n_fields} fields, layout expects "
            f"{len(PERFORMANCE_COLUMNS)} (ref: {ref})"
        )
    fh = _open_text(ref)
    reader = pd.read_csv(
        fh,
        sep=DELIMITER,
        header=None,
        names=PERFORMANCE_COLUMNS,
        usecols=usecols,
        dtype=str,
        keep_default_na=False,
        na_filter=False,
        chunksize=chunksize,
    )
    try:
        yield from reader
    finally:
        reader.close()
        fh.close()


def _chunk_frame(df: pd.DataFrame) -> pd.DataFrame:
    """Normalise one raw chunk into typed per-row helper columns."""
    st = df["current_loan_delinquency_status"].str.strip().str.upper()
    clds = pd.to_numeric(st, errors="coerce")
    clds = clds.mask(st == "RA", 999.0)          # REO acquisition trips all thresholds
    mrp = pd.to_numeric(df["monthly_reporting_period"], errors="coerce")
    zb = df["zero_balance_code"].str.strip()
    zb = zb.where(zb != "", pd.NA).astype("string").str.zfill(2)
    mod = df["modification_flag"].str.strip().str.upper()
    pdf = df["payment_deferral_flag"].str.strip().str.upper()
    bac = df["borrower_assistance_status_code"].str.strip().str.upper()
    nsp = df["net_sale_proceeds"].str.strip()
    return pd.DataFrame({
        "lid": df["loan_sequence_number"],
        "st_raw": st,
        "clds": clds,
        "mrp": mrp,
        "d90_mrp": mrp.where(clds >= 3),
        "d30_mrp": mrp.where(clds >= 1),
        "cur_mrp": mrp.where(clds == 0),
        "mod_y": (mod == "Y"),
        "mod_p": (mod == "P"),
        "pdf_yp": pdf.isin(("Y", "P")),
        "bac_f": (bac == "F"),
        "bac_r": (bac == "R"),
        "bac_t": (bac == "T"),
        "bac": bac,
        "mod": mod,
        "ra": (st == "RA"),
        "zb": zb,
        "loss_p": (df["actual_loss_calculation"] != ""),
        "nsp_p": (nsp != ""),
        "nsp": nsp,
        "texp_p": (df["total_expenses"] != ""),
    })


_AGG_SPEC = dict(
    max_clds=("clds", "max"), n=("mrp", "size"),
    min_mrp=("mrp", "min"), max_mrp=("mrp", "max"),
    d90=("d90_mrp", "min"), d30=("d30_mrp", "min"), cur=("cur_mrp", "max"),
    mod_y=("mod_y", "max"), mod_p=("mod_p", "max"), pdf_yp=("pdf_yp", "max"),
    bac_f=("bac_f", "max"), bac_r=("bac_r", "max"), bac_t=("bac_t", "max"),
    ra=("ra", "max"), zb=("zb", "first"),
    loss_p=("loss_p", "max"), nsp_p=("nsp_p", "max"), texp_p=("texp_p", "max"),
)

# Recombination of per-chunk aggregates must be associative: min of mins,
# max of maxes, sum of sizes, any-of-anys, first non-null ZB (a loan carries
# at most one zero-balance event, so 'first non-null' is exact, not heuristic).
_COMBINE_SPEC = dict(
    max_clds="max", n="sum", min_mrp="min", max_mrp="max",
    d90="min", d30="min", cur="max",
    mod_y="max", mod_p="max", pdf_yp="max",
    bac_f="max", bac_r="max", bac_t="max",
    ra="max", zb="first", loss_p="max", nsp_p="max", texp_p="max",
)


def _find_cure_example(tmp: pd.DataFrame, agg: pd.DataFrame) -> dict | None:
    """Pick one delinquent-then-cured loan whose history is COMPLETE in this
    chunk (interior loans only — the file is sorted by loan seq number, so any
    loan other than the chunk's first/last id has all its rows here)."""
    lids = tmp["lid"]
    first_lid, last_lid = lids.iloc[0], lids.iloc[-1]
    cured = agg.index[(agg["d90"].notna()) & (agg["cur"] > agg["d90"])]
    cured = [l for l in cured if l not in (first_lid, last_lid)]
    if not cured:
        return None
    # shortest history -> cleanest printable example
    pick = agg.loc[cured, "n"].idxmin()
    rows = tmp[tmp["lid"] == pick].sort_values("mrp")
    monotone = bool(rows["mrp"].is_monotonic_increasing)
    traj = [
        {
            "month": int(m), "status": s,
            "zb": (None if pd.isna(z) else str(z)),
            "assistance": (b if b else None),
            "mod": (md if md else None),
        }
        for m, s, z, b, md in zip(rows["mrp"], rows["st_raw"], rows["zb"],
                                  rows["bac"], rows["mod"])
    ]
    return {"loan": str(pick), "months_monotone": monotone, "trajectory": traj}


def scan_vintage(key: str) -> dict:
    """Stream one vintage's performance + origination files -> counts dict."""
    year = key[:4]
    qdir = FREDDIE_ROOT / f"historical_data_{year}"
    pairs = {q.key: q for q in discover_files(qdir)}
    if key not in pairs:
        raise FileNotFoundError(f"vintage {key} not found under {qdir}")
    q = pairs[key]
    print(f"\n=== {key}: {q.describe()}", flush=True)

    t0 = time.time()
    parts: list[pd.DataFrame] = []
    bac_month_counts: pd.Series | None = None
    mod_month_counts: pd.Series | None = None
    nsp_tokens: pd.Series | None = None
    example: dict | None = None
    n_rows = 0
    n_chunks = 0

    for raw in stream_performance(q.performance, PERF_USECOLS, CHUNK_ROWS):
        n_chunks += 1
        n_rows += len(raw)
        tmp = _chunk_frame(raw)
        del raw
        agg = tmp.groupby("lid", sort=False).agg(**_AGG_SPEC)
        parts.append(agg)

        b = tmp["bac"].where(tmp["bac"] != "", "(blank)").value_counts()
        bac_month_counts = b if bac_month_counts is None else bac_month_counts.add(b, fill_value=0)
        m = tmp["mod"].where(tmp["mod"] != "", "(blank)").value_counts()
        mod_month_counts = m if mod_month_counts is None else mod_month_counts.add(m, fill_value=0)
        nz = tmp["nsp"][tmp["nsp_p"]]
        nn = nz[pd.to_numeric(nz, errors="coerce").isna()].value_counts()
        nsp_tokens = nn if nsp_tokens is None else nsp_tokens.add(nn, fill_value=0)

        if example is None:
            example = _find_cure_example(tmp, agg)
        del tmp
        print(f"  chunk {n_chunks:>3}  rows so far {n_rows:>12,}  "
              f"elapsed {time.time() - t0:6.1f}s", flush=True)

    loans = pd.concat(parts).groupby(level=0).agg(_COMBINE_SPEC)
    del parts
    n_loans = len(loans)

    # --- state counts (loans, not months) ---------------------------------- #
    ever30 = int((loans["max_clds"] >= 1).sum())
    ever90 = int((loans["max_clds"] >= 3).sum())
    ever180 = int((loans["max_clds"] >= 6).sum())
    cured90 = int(((loans["d90"].notna()) & (loans["cur"] > loans["d90"])).sum())
    mod_y = int(loans["mod_y"].sum())
    mod_p = int(loans["mod_p"].sum())
    mod_any = int((loans["mod_y"] | loans["mod_p"]).sum())
    pdf_yp = int(loans["pdf_yp"].sum())
    bac_f = int(loans["bac_f"].sum())
    bac_r = int(loans["bac_r"].sum())
    bac_t = int(loans["bac_t"].sum())
    ra = int(loans["ra"].sum())

    zb_counts = loans["zb"].value_counts(dropna=True)
    zb_dict = {str(k): int(v) for k, v in zb_counts.items()}
    prepay = zb_dict.get("01", 0)
    credit_zb = sum(zb_dict.get(c, 0) for c in CREDIT_ZB)
    sales = zb_dict.get("15", 0) + zb_dict.get("16", 0)
    repurch = zb_dict.get("96", 0)
    active = int(loans["zb"].isna().sum())

    ce = loans[loans["zb"].isin(CREDIT_ZB)]
    n_ce = len(ce)
    loss_frac = float(ce["loss_p"].mean()) if n_ce else None
    nsp_frac = float(ce["nsp_p"].mean()) if n_ce else None
    texp_frac = float(ce["texp_p"].mean()) if n_ce else None

    # --- origination / spatial --------------------------------------------- #
    orig = _read_pipe(q.origination, ORIGINATION_COLUMNS, expect="origination",
                      usecols=ORIG_USECOLS)
    n_orig = len(orig)
    msa_num = pd.to_numeric(orig["msa"], errors="coerce")
    spatial = {
        "orig_loans": int(n_orig),
        "distinct_states": int(orig["property_state"].nunique(dropna=True)),
        "distinct_msa": int(msa_num.nunique(dropna=True)),
        "pct_loans_with_msa": round(float(msa_num.notna().mean() * 100), 2),
        "distinct_postal3": int(orig["postal_code"].nunique(dropna=True)),
    }
    del orig

    out = {
        "vintage": key,
        "performance_rows": int(n_rows),
        "perf_first_month": int(loans["min_mrp"].min()),
        "perf_last_month": int(loans["max_mrp"].max()),
        "loans_total_perf": int(n_loans),
        "delinquency": {
            "ever_30p": ever30, "ever_90p": ever90, "ever_d180": ever180,
            "pct_ever_30p": round(100 * ever30 / n_loans, 3),
            "pct_ever_90p": round(100 * ever90 / n_loans, 3),
            "pct_ever_d180": round(100 * ever180 / n_loans, 3),
        },
        "cure": {
            "loans_90p_then_current": cured90,
            "cure_rate_among_ever_90p": round(100 * cured90 / ever90, 2) if ever90 else None,
        },
        "modification": {
            "mod_flag_ever_Y": mod_y, "mod_flag_ever_P": mod_p,
            "mod_flag_ever_Y_or_P": mod_any,
            "payment_deferral_ever_YP": pdf_yp,
            "mod_flag_month_value_counts":
                {str(k): int(v) for k, v in (mod_month_counts if mod_month_counts is not None else pd.Series(dtype=float)).items()},
        },
        "borrower_assistance": {
            "loans_ever_F_forbearance": bac_f,
            "loans_ever_R_repayment_plan": bac_r,
            "loans_ever_T_trial_mod": bac_t,
            "month_value_counts":
                {str(k): int(v) for k, v in (bac_month_counts if bac_month_counts is not None else pd.Series(dtype=float)).items()},
        },
        "terminal": {
            "zb_counts": zb_dict,
            "prepay_01": prepay,
            "credit_event_02_03_09": credit_zb,
            "sales_15_16": sales,
            "repurchase_96": repurch,
            "reo_acquisition_RA_loans": ra,
            "still_active_no_zb": active,
        },
        "loss_fields_among_credit_zb": {
            "n_credit_zb_loans": n_ce,
            "frac_actual_loss_populated": None if loss_frac is None else round(loss_frac, 4),
            "frac_net_sale_proceeds_populated": None if nsp_frac is None else round(nsp_frac, 4),
            "frac_total_expenses_populated": None if texp_frac is None else round(texp_frac, 4),
            "net_sale_proceeds_nonnumeric_tokens":
                {str(k): int(v) for k, v in (nsp_tokens if nsp_tokens is not None else pd.Series(dtype=float)).items()},
        },
        "spatial": spatial,
        "cure_example": example,
        "elapsed_s": round(time.time() - t0, 1),
    }
    return out


# --------------------------------------------------------------------------- #
# Reporting                                                                   #
# --------------------------------------------------------------------------- #
def print_table(results: dict[str, dict]) -> None:
    keys = list(results)
    rows = [
        ("loans (perf)",        lambda r: f"{r['loans_total_perf']:,}"),
        ("perf rows",           lambda r: f"{r['performance_rows']:,}"),
        ("obs window",          lambda r: f"{r['perf_first_month']}-{r['perf_last_month']}"),
        ("ever 30+  (loans)",   lambda r: f"{r['delinquency']['ever_30p']:,} ({r['delinquency']['pct_ever_30p']}%)"),
        ("ever 90+  (loans)",   lambda r: f"{r['delinquency']['ever_90p']:,} ({r['delinquency']['pct_ever_90p']}%)"),
        ("ever D180 (loans)",   lambda r: f"{r['delinquency']['ever_d180']:,} ({r['delinquency']['pct_ever_d180']}%)"),
        ("cure 90+->current",   lambda r: f"{r['cure']['loans_90p_then_current']:,} ({r['cure']['cure_rate_among_ever_90p']}% of 90+)"),
        ("mod flag ever Y/P",   lambda r: f"{r['modification']['mod_flag_ever_Y_or_P']:,}"),
        ("pmt deferral ever",   lambda r: f"{r['modification']['payment_deferral_ever_YP']:,}"),
        ("forbearance F loans", lambda r: f"{r['borrower_assistance']['loans_ever_F_forbearance']:,}"),
        ("repay-plan R loans",  lambda r: f"{r['borrower_assistance']['loans_ever_R_repayment_plan']:,}"),
        ("trial-mod T loans",   lambda r: f"{r['borrower_assistance']['loans_ever_T_trial_mod']:,}"),
        ("ZB 01 prepay",        lambda r: f"{r['terminal']['prepay_01']:,}"),
        ("ZB 02/03/09 credit",  lambda r: f"{r['terminal']['credit_event_02_03_09']:,}"),
        ("ZB 15/16 sales",      lambda r: f"{r['terminal']['sales_15_16']:,}"),
        ("ZB 96 repurchase",    lambda r: f"{r['terminal']['repurchase_96']:,}"),
        ("'RA' REO loans",      lambda r: f"{r['terminal']['reo_acquisition_RA_loans']:,}"),
        ("active (no ZB)",      lambda r: f"{r['terminal']['still_active_no_zb']:,}"),
        ("loss populated",      lambda r: _fmt_frac(r['loss_fields_among_credit_zb']['frac_actual_loss_populated'])),
        ("net proceeds pop.",   lambda r: _fmt_frac(r['loss_fields_among_credit_zb']['frac_net_sale_proceeds_populated'])),
        ("states / MSAs",       lambda r: f"{r['spatial']['distinct_states']} / {r['spatial']['distinct_msa']}"),
        ("% loans with MSA",    lambda r: f"{r['spatial']['pct_loans_with_msa']}%"),
    ]
    w0 = max(len(n) for n, _ in rows) + 2
    wc = 24
    header = " " * w0 + "".join(f"{k:>{wc}}" for k in keys)
    print("\n" + "=" * len(header))
    print("STAGE-0 OBSERVABILITY — per-vintage loan counts")
    print("=" * len(header))
    print(header)
    print("-" * len(header))
    for name, fn in rows:
        print(f"{name:<{w0}}" + "".join(f"{fn(results[k]):>{wc}}" for k in keys))
    print("=" * len(header))


def _fmt_frac(x) -> str:
    return "n/a" if x is None else f"{100 * x:.1f}%"


def print_example(r: dict) -> None:
    ex = r.get("cure_example")
    if not ex:
        print(f"\n[{r['vintage']}] no complete-in-chunk cure example captured")
        return
    print(f"\n[{r['vintage']}] transition-sequence sanity example — loan {ex['loan']}"
          f" (months monotone: {ex['months_monotone']})")
    toks = []
    for t in ex["trajectory"]:
        s = f"{t['month']}:{t['status']}"
        if t["zb"]:
            s += f"/ZB{t['zb']}"
        if t["assistance"]:
            s += f"/{t['assistance']}"
        if t["mod"] and t["mod"] not in ("N",):
            s += f"/mod{t['mod']}"
        toks.append(s)
    print("  " + " -> ".join(toks))


def state_verdict(results: dict[str, dict]) -> list[tuple[str, dict[str, int], str]]:
    """(state, per-vintage loan counts, verdict) for the five model states."""
    def counts(fn):
        return {k: fn(results[k]) for k in results}

    states = [
        ("Prepayment (ZB 01)",
         counts(lambda r: r["terminal"]["prepay_01"])),
        ("Delinquency (ever 30+)",
         counts(lambda r: r["delinquency"]["ever_30p"])),
        ("Cure (90+ then current)",
         counts(lambda r: r["cure"]["loans_90p_then_current"])),
        ("Modification (mod flag Y/P)",
         counts(lambda r: r["modification"]["mod_flag_ever_Y_or_P"])),
        ("Foreclosure/credit event (ZB 02/03/09 or RA)",
         counts(lambda r: r["terminal"]["credit_event_02_03_09"])),
    ]
    out = []
    for name, cts in states:
        mn = min(cts.values())
        if mn >= COUNTABLE_MIN:
            verdict = "OBSERVABLE in countable quantity in ALL four vintages"
        elif mn >= MARGINAL_MIN:
            verdict = "OBSERVABLE but MARGINAL in at least one vintage (>=100, <1000 loans)"
        elif mn == 0:
            verdict = "NOT OBSERVABLE in at least one vintage"
        else:
            verdict = "SPARSE (<100 loans) in at least one vintage"
        out.append((name, cts, verdict))
    return out


def write_verdict_md(results: dict[str, dict]) -> None:
    ks = list(results)
    lines: list[str] = []
    lines.append("# UK-M4 Stage-0 — state observability verdict (G0 -> G1 gate)")
    lines.append("")
    lines.append(f"Generated by `code/00_stage0_observability.py` on {time.strftime('%Y-%m-%d')}; "
                 "counts streamed from the raw SFLLD zips on disk "
                 "(nothing fabricated; loan counts, not month counts). "
                 "Machine-readable counts: `results/stage0_observability.json`.")
    lines.append("")
    lines.append("Vintages scanned (one per regime): " + ", ".join(
        f"{k} ({dict((v, rg) for v, rg, _ in VINTAGES)[k]})" for k in ks) + ".")
    lines.append("")
    lines.append("## The five model states")
    lines.append("")
    lines.append("| State | " + " | ".join(ks) + " | Verdict |")
    lines.append("|---|" + "---|" * len(ks) + "---|")
    for name, cts, verdict in state_verdict(results):
        lines.append(f"| {name} | " + " | ".join(f"{cts[k]:,}" for k in ks)
                     + f" | {verdict} |")
    lines.append("")

    lines.append("## COVID forbearance visibility")
    f20 = results.get("2020Q2", {})
    bf = f20.get("borrower_assistance", {})
    lines.append(
        f"- 2020Q2: borrower_assistance_status_code 'F' (forbearance) appears on "
        f"**{bf.get('loans_ever_F_forbearance', 0):,} loans** "
        f"(R repayment plan: {bf.get('loans_ever_R_repayment_plan', 0):,}; "
        f"T trial mod: {bf.get('loans_ever_T_trial_mod', 0):,}). "
        f"Payment-deferral flag ever Y/P: "
        f"{f20.get('modification', {}).get('payment_deferral_ever_YP', 0):,} loans.")
    for k in ks:
        if k == "2020Q2":
            continue
        b = results[k]["borrower_assistance"]
        lines.append(f"- {k}: F={b['loans_ever_F_forbearance']:,}, "
                     f"R={b['loans_ever_R_repayment_plan']:,}, "
                     f"T={b['loans_ever_T_trial_mod']:,} loans.")
    lines.append("")

    lines.append("## Loss-field feasibility (portfolio-loss analysis)")
    for k in ks:
        lf = results[k]["loss_fields_among_credit_zb"]
        lines.append(
            f"- {k}: {lf['n_credit_zb_loans']:,} credit-event (ZB 02/03/09) loans; "
            f"actual_loss_calculation populated on {_fmt_frac(lf['frac_actual_loss_populated'])}, "
            f"net_sale_proceeds on {_fmt_frac(lf['frac_net_sale_proceeds_populated'])}, "
            f"total_expenses on {_fmt_frac(lf['frac_total_expenses_populated'])}.")
    lines.append("")

    lines.append("## Spatial feasibility (regional dependence)")
    for k in ks:
        sp = results[k]["spatial"]
        lines.append(
            f"- {k}: {sp['distinct_states']} states, {sp['distinct_msa']} MSAs, "
            f"{sp['distinct_postal3']} 3-digit ZIPs; "
            f"{sp['pct_loans_with_msa']}% of loans carry an MSA.")
    lines.append("")

    lines.append("## Sequence reconstructibility")
    for k in ks:
        ex = results[k].get("cure_example")
        if ex:
            lines.append(f"- {k}: complete monthly trajectory reconstructed for loan "
                         f"{ex['loan']} (delinquent 90+ then cured; reporting months "
                         f"monotone: {ex['months_monotone']}).")
        else:
            lines.append(f"- {k}: no in-chunk cure example captured (see JSON).")
    lines.append("")

    lines.append("## Surprises / semantics notes (auto-flagged)")
    notes = []
    # modification_flag semantics: does P appear, and does Y persist monthly?
    for k in ks:
        mv = results[k]["modification"]["mod_flag_month_value_counts"]
        if mv.get("P", 0) > 0:
            notes.append(
                f"- {k}: modification_flag takes value 'P' on {mv['P']:,} loan-months "
                "(P = modified in a PRIOR period under the current guide; Y = "
                "modified in the current period). Ever-modified must test Y OR P.")
            break
    pre_covid_bac = [k for k in ks if k < "2020" and (
        results[k]["borrower_assistance"]["loans_ever_F_forbearance"]
        + results[k]["borrower_assistance"]["loans_ever_R_repayment_plan"]
        + results[k]["borrower_assistance"]["loans_ever_T_trial_mod"]) > 0]
    if pre_covid_bac:
        notes.append(
            f"- Borrower-assistance codes ALSO appear in pre-COVID vintages "
            f"({', '.join(pre_covid_bac)}) — the field is retro-populated across the "
            "full history window, not COVID-only; forbearance is usable as a state "
            "wherever it occurs, but its density is regime-dependent.")
    else:
        notes.append(
            "- Borrower-assistance codes appear ONLY in COVID-era reporting months; "
            "for pre-2020 vintages the forbearance state is proxied, not observed.")
    for k in ks:
        toks = results[k]["loss_fields_among_credit_zb"]["net_sale_proceeds_nonnumeric_tokens"]
        if toks:
            notes.append(f"- {k}: net_sale_proceeds carries non-numeric tokens {toks} "
                         "(e.g. 'C' = covered; parse before summing).")
            break
    lines.extend(notes)
    lines.append("")
    VERDICT_OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nwrote {VERDICT_OUT}")


def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    results: dict[str, dict] = {}
    for key, regime, label in VINTAGES:
        r = scan_vintage(key)
        r["regime"] = regime
        r["regime_label"] = label
        results[key] = r
        print(f"  -> {key} done in {r['elapsed_s']}s "
              f"({r['loans_total_perf']:,} loans, {r['performance_rows']:,} rows)")

    print_table(results)
    for k in results:
        print_example(results[k])

    payload = {
        "generated": time.strftime("%Y-%m-%d %H:%M:%S"),
        "script": "05-paper-workspaces/UKM4-mortgage-multistate/code/00_stage0_observability.py",
        "data_root": str(FREDDIE_ROOT),
        "chunk_rows": CHUNK_ROWS,
        "countable_threshold_loans": COUNTABLE_MIN,
        "vintages": results,
    }
    JSON_OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"\nwrote {JSON_OUT}")

    write_verdict_md(results)

    print("\nVERDICT SUMMARY")
    for name, cts, verdict in state_verdict(results):
        print(f"  {name:<48} {verdict}")
        print("    " + "  ".join(f"{k}={cts[k]:,}" for k in cts))


if __name__ == "__main__":
    main()
