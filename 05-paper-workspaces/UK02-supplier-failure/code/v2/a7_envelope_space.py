#!/usr/bin/env python3
"""A7 -- the margin hazard ratio over UK-2's OWN derived candidate space.

The abstract publishes one number for the margin gradient (2.73 per 500 GBP/yr,
1.95 to 3.82) and one ex-crisis pair (1.66 to 1.68), plus a floor claim over the
33-member deletion family ("stays above 1.6 in all 33"). This script does not
re-type any of those. It hands `_shared-tools/candidate_space.py` the paper's own
pipeline files, lets the module read the varying dimensions off the source, and
evaluates the REAL statistic -- exp(beta) on the margin term of the paper's own
Poisson/NB hazard model -- on every admissible cell.

Nothing is written to results/. Run:
  _shared-credit-data/.venv/bin/python code/v2/a7_envelope_space.py
"""
import json
import pathlib
import sys

import numpy as np
from scipy.stats import norm

HERE = pathlib.Path(__file__).resolve().parent
WS = HERE.parents[1]                       # UK02-supplier-failure
SHARED = WS.parents[0] / "_shared-tools"
sys.path.insert(0, str(SHARED))
sys.path.insert(0, str(HERE))

from candidate_space import (  # noqa: E402
    CandidateSpace, Cell, SkipCell, arg_default, assigned_subscript_keys,
    data_derived, for_loop_levels, keyword_literals, off_level,
)
from common import load_census  # noqa: E402

R6 = WS / "code" / "06_redteam_analysis.py"
A3 = HERE / "a3_leaveout_windows.py"
A1 = HERE / "a1_price_level_race.py"


# =========================================================================== 1
#  THE SPACE, DERIVED
# =========================================================================== 1
def build_space():
    sp = CandidateSpace(paper="UK-2",
                        claim="margin hazard ratio per 500 GBP/yr of decrease")
    r6 = sp.add_source(R6, alias="r6")
    a3 = sp.add_source(A3, alias="a3")
    a1 = sp.add_source(A1, alias="a1")

    # -- exposure offset: the pipeline's own OFFS loop, tuple target unpacked
    sp.add_dimension("D_offset", for_loop_levels(r6, target="off"))

    # -- margin covariate form: the margin columns load() constructs
    sp.add_dimension(
        "D_margin_form",
        assigned_subscript_keys(r6, within="load").select(
            lambda k: isinstance(k, str) and k.startswith("squeeze_"),
            why="the margin covariate columns load() constructs"))

    # -- cap-in-force dummy in / out: A1's own with_dummy switch
    sp.add_dimension("D_dummy", for_loop_levels(a1, target="wd"))

    # -- count family: fit()'s family knob defaults to None (Poisson), and the
    #    only literal dispersion the pipeline passes is alpha=1.0
    sp.add_dimension("D_family",
                     off_level("poisson", arg_default(r6, "fit", "family")),
                     keyword_literals(r6, "alpha"))

    # -- deletion window: A3's own (start, length) enumeration, recomputed from
    #    the panel length, extended by its own L = 0 member (delete nothing),
    #    which is the cell the abstract's 2.73 is read from.
    def deletion_levels():
        n = len(load_census())
        wins = [(s, L) for L in range(1, 13) for s in range(0, n - L + 1)]
        assert len(wins) == 414, len(wins)
        return [(0, 0)] + wins

    sp.add_dimension(
        "D_deletion",
        data_derived(deletion_levels,
                     anchor=for_loop_levels(a3, target="L"),
                     note="A3's contiguous (start, length) deletion enumeration "
                          "recomputed from the 40-quarter panel, plus its L=0 "
                          "member (no deletion), which is the abstract's own cell"))

    # ---------------------------------------------------------------- rules
    sp.exclude_when(
        "precap_deleted_dummy_is_singular",
        lambda c: c["D_deletion"] == (0, 12) and c["D_dummy"] is True,
        kind="degenerate",
        reason="deleting quarters 0 to 11 deletes every pre-cap quarter, so "
               "cap_in_force is identically 1 on the retained sample and the "
               "dummy column duplicates the intercept: the design is singular. "
               "A3's own refit() drops the column there, which makes dummy True "
               "and False one specification rather than two.")

    # ------------------------------------------- audited constructs, judged
    sp.dismiss("name:CRISIS",
               "the two endpoint quarters of the paper's own crisis deletion. "
               "That deletion is the (start=22, length=3) member of D_deletion, "
               "which ranges over every contiguous window the pipeline builds.")
    sp.dismiss("name:OFFS",
               "the (column, label) pairs D_offset already enumerates; the same "
               "dimension at its module-level definition site.")
    sp.dismiss("name:spec_hrs",
               "a results dictionary the script fills as it goes; its keys "
               "label printed rows, they are not levels of anything.")

    # -- the sample frames: every one is already a level of D_deletion
    sp.dismiss(
        "kw:data",
        "the frames passed as data= to smf.glm: d, no_crisis, no_q4, cap_era "
        "(plus R11's simulation frames). Each margin-gradient sample among them "
        "is a contiguous deletion D_deletion already carries -- none = (0,0), "
        "no_crisis = (22,3), no_q4 = (23,1), cap_era = (0,12) -- so claiming "
        "them again would double-count one dimension. pre_cap is not a level of "
        "the margin gradient at all: squeeze_500 is identically 0 before the cap, "
        "so the gradient is undefined there, and the pipeline never fits it.")

    # -- lags: a different estimand, published under its own labels
    sp.dismiss(
        "levels:ab18689ce8",
        "the five market covariates load() lags. Two judgements. The LAGS "
        "(_l1, _l2) are a different estimand: the manuscript reports them as "
        "L1b and L2b, one- and two-quarter-AHEAD associations, in Table C1 under "
        "their own labels, never as the contemporaneous margin gradient the "
        "abstract quotes. The three non-margin members (gas_50gbp, mom6_500, "
        "mom12_500) are rival covariates entered ALONGSIDE the margin in joint "
        "models. The manuscript declines to quote those coefficients as a "
        "gradient on stated collinearity grounds: of the price-level joint model "
        "it says they 'are not a gradient and are never quoted as one', and of "
        "the margin-plus-momentum model that the mu-weighted correlation is 0.94 "
        "to 0.95 so 'its coefficients are likewise not quoted as a contrast'. "
        "They are therefore not levels of the published statistic. This "
        "dismissal is NOT neutral: main() refits each of them and prints the "
        "numbers, and the momentum-adjusted margin gradients fall BELOW the "
        "margin-only value. A reader who rejects the manuscript's scoping should "
        "read those printed cells as part of the space.")
    sp.dismiss(
        "levels:007c98037d",
        "the two lagged formulas (squeeze_500_l1, squeeze_500_l2) re-fitted "
        "under HAC inference. Lagged estimand, dismissed with the lag family "
        "above; and HAC changes the interval, not the coefficient.")
    sp.dismiss(
        "levels:58ac822855",
        "the two formulas fed to the moving-block bootstrap, M2a and L1b. M2a "
        "is the base cell of this space; L1b is the lagged estimand dismissed "
        "above. The bootstrap resamples one specification, it does not add one.")

    # -- inference: an interval axis, not a point-estimate axis
    sp.dismiss(
        "kw:cov_type",
        "HC0 against HAC. The covariance estimator changes the standard error "
        "and therefore the published interval; it leaves the coefficient, and "
        "so the hazard ratio this space ranges over, exactly unchanged. Recorded "
        "as a stated gap: this space bounds the point estimate, not the interval.")
    sp.dismiss(
        "kw:cov_kwds",
        "the HAC bandwidth (maxlags=4, use_correction=True). Same judgement as "
        "kw:cov_type: it moves the interval, never the coefficient.")

    # -- housekeeping constructs that vary nothing about the estimate
    sp.dismiss("levels:edd6c0024f",
               "range(B) with B = 2000: the Monte Carlo replicate index of the "
               "control batteries. Replicates of one specification, not levels.")
    sp.dismiss("levels:c43b125d70",
               "the six quarters R9 prints as a hazard-dispersion table. A "
               "display slice of the panel, not a sample the model is fitted on.")
    sp.dismiss("kw:tol",
               "the relative tolerance of cmp(), which compares a computed "
               "number against a referee's expected value. A print-time "
               "agreement threshold, not an estimation choice.")
    sp.dismiss("kw:freq",
               "pandas period frequency strings ('M', 'Q') used to build the "
               "date index. A calendar type, not a specification.")
    sp.dismiss("kw:subset",
               "the column lists passed to dropna(subset=...): the pipeline's "
               "own missing-data rule, applied identically in every cell here.")
    sp.dismiss("cmp:tag",
               "tag == 'EOQ' selects which referee value to print. The two tags "
               "are the two levels of D_offset, already enumerated.")

    # -- A3's own bookkeeping
    sp.dismiss("name:PAPERWIN",
               "the paper's own deletion expressed as (start, length). It is "
               "the (22,3) level of D_deletion, and naming it separately is how "
               "one member of a family gets mistaken for the family.")
    sp.dismiss("levels:f9ea3e3869",
               "the tuple ('s','L','hr','p','ev') of dictionary keys A3 writes "
               "to its JSON output. Field names of a results record.")
    sp.dismiss("cmp:v",
               "v == 'OVERTURNED' / 'SURVIVES', the verdict strings of the "
               "adversarial protocol. Outcomes of a test, not levels of a model.")

    # -- A1's covariate vocabulary: a different statistic entirely
    sp.dismiss_many(
        ["name:LEVEL", "name:BACKWARD", "name:PURE_LEVEL", "name:COVS"],
        "A1's price-level racing family. Those covariates are raced against the "
        "margin on a dAIC statistic, which is a different claim with its own "
        "derived space (tests/test_uk02_a1_space.py, 30 admissible cells). None "
        "of them is a level of the margin hazard ratio: the margin term here is "
        "D_margin_form.")
    sp.dismiss("name:PRIMARY",
               "A1's base cell, one point of offset x sample. Both coordinates "
               "are enumerated here; this module exists so a base cell is not "
               "mistaken for a space.")
    sp.dismiss("levels:dc9af42e9e",
               "A1's own offset loop over the same two exposure columns as "
               "D_offset. One dimension, a second site.")
    sp.dismiss("levels:a8cef75a08",
               "A1's sample switch, 'full' against 'cap_era'. Both are levels "
               "of D_deletion here: full = (0,0) and cap_era = (0,12), the "
               "deletion of the twelve pre-cap quarters.")
    sp.dismiss("levels:30150e6c47",
               "A1's two control data-generating processes, run before "
               "adjudication to show the test can return each verdict. "
               "Validation runs, not specifications of the estimate.")
    return sp


# =========================================================================== 2
#  THE REAL STATISTIC
# =========================================================================== 2
D = load_census()
NQ = len(D)
Y = D["failures_domestic"].to_numpy(float)
CAPD = D["cap_in_force"].to_numpy(float)
OFFCOL = {c: np.log(D[c].to_numpy(float))
          for c in ("active_suppliers_soq", "active_suppliers")}
MARG = {c: D[c].to_numpy(float) for c in ("squeeze_500", "squeeze_clip_500")}
Z196 = 1.959963984540054


def glm_fit(X, y, log_off, alpha=0.0, tol=1e-11, maxiter=200):
    """GLM, log link, offset, NB2 variance mu + alpha*mu^2 (alpha=0 -> Poisson).

    HC0 sandwich, matching statsmodels cov_type='HC0'. Validated in main().
    """
    n, k = X.shape
    mu = np.maximum(y, 0.0) + 0.1
    eta = np.log(mu)
    beta = np.zeros(k)
    ok = False
    for _ in range(maxiter):
        mu = np.exp(np.clip(eta, -50, 50))
        w = mu / (1.0 + alpha * mu)                 # IRLS weight, log link
        z = eta - log_off + (y - mu) / mu
        A = (X.T * w) @ X
        b = (X.T * w) @ z
        try:
            new = np.linalg.solve(A, b)
        except np.linalg.LinAlgError:
            return None
        if not np.all(np.isfinite(new)):
            return None
        done = np.max(np.abs(new - beta)) < tol
        beta = new
        eta = X @ beta + log_off
        if done:
            ok = True
            break
    if not ok:
        return None
    mu = np.exp(np.clip(eta, -50, 50))
    s = (y - mu) / (1.0 + alpha * mu)               # dl/deta, per observation
    # bread = inverse OBSERVED information, -d2l/deta2 = mu(1+alpha y)/(1+alpha mu)^2,
    # which is what statsmodels' GLM sandwich uses; it equals mu when alpha = 0.
    h = mu * (1.0 + alpha * y) / (1.0 + alpha * mu) ** 2
    A = (X.T * h) @ X
    M = (X.T * (s ** 2)) @ X
    try:
        Ai = np.linalg.inv(A)
    except np.linalg.LinAlgError:
        return None
    V = Ai @ M @ Ai
    se = np.sqrt(np.maximum(np.diag(V), 0.0))
    return beta, se


def keep_mask(deletion):
    s, L = deletion
    m = np.ones(NQ, bool)
    if L > 0:
        m[s:s + L] = False
    return m


def fit_cell(cell):
    """Returns (hr, lo, hi, p, nq, nev) or raises SkipCell."""
    m = keep_mask(cell["D_deletion"])
    x = MARG[cell["D_margin_form"]][m]
    if np.std(x) == 0.0:
        raise SkipCell("margin covariate has no variation on the retained sample")
    y = Y[m]
    if y.sum() < 3:
        raise SkipCell("fewer than three failures on the retained sample")
    cols = [np.ones(m.sum()), x]
    dcol = CAPD[m]
    if cell["D_dummy"] is True and dcol.std() > 0:
        cols.append(dcol)
    X = np.column_stack(cols)
    alpha = 0.0 if cell["D_family"] == "poisson" else float(cell["D_family"])
    out = glm_fit(X, y, OFFCOL[cell["D_offset"]][m], alpha=alpha)
    if out is None:
        raise SkipCell("the fit did not converge on the retained sample")
    beta, se = out
    if not np.isfinite(se[1]) or se[1] <= 0:
        raise SkipCell("the margin standard error is not finite")
    b = float(beta[1])
    if abs(b) > 30:
        raise SkipCell("the margin coefficient diverged (|beta| > 30)")
    p = float(2.0 * norm.sf(abs(b / se[1])))
    return (float(np.exp(b)), float(np.exp(b - Z196 * se[1])),
            float(np.exp(b + Z196 * se[1])), p, int(m.sum()), int(y.sum()))


def hazard_ratio(cell):
    return fit_cell(cell)[0]


# =========================================================================== 3
def validate_fitter():
    """glm_fit must reproduce the paper's own statsmodels numbers."""
    import statsmodels.api as sm
    import statsmodels.formula.api as smf
    checks = []
    for off in ("active_suppliers_soq", "active_suppliers"):
        for term in ("squeeze_500", "squeeze_clip_500"):
            for alpha in (0.0, 1.0):
                fam = (sm.families.Poisson() if alpha == 0
                       else sm.families.NegativeBinomial(alpha=alpha))
                r = smf.glm(f"failures_domestic ~ {term} + cap_in_force",
                            data=D, family=fam,
                            offset=np.log(D[off])).fit(cov_type="HC0")
                X = np.column_stack([np.ones(NQ), MARG[term], CAPD])
                beta, se = glm_fit(X, Y, OFFCOL[off], alpha=alpha)
                checks.append((off, term, alpha,
                               float(np.exp(r.params[term])), float(np.exp(beta[1])),
                               float(r.bse[term]), float(se[1])))
    print("FITTER VALIDATION against the paper's own statsmodels fitter")
    worst = 0.0
    for off, term, a, h_sm, h_me, s_sm, s_me in checks:
        d1 = abs(h_sm - h_me) / h_sm
        d2 = abs(s_sm - s_me) / max(s_sm, 1e-12)
        worst = max(worst, d1, d2)
        print(f"  {off:21s} {term:17s} alpha={a:<4} HR {h_sm:8.4f} vs {h_me:8.4f}"
              f"   SE {s_sm:.5f} vs {s_me:.5f}")
    print(f"  worst relative difference: {worst:.2e}  (statsmodels stops on a "
          f"deviance tolerance of 1e-8; this fitter iterates to 1e-11 on beta)")
    assert worst < 1e-4, "glm_fit does not reproduce the paper's fitter"
    return worst


def main():
    worst = validate_fitter()

    sp = build_space().build()
    print("\n" + sp.summary())

    base = Cell({"D_offset": "active_suppliers_soq",
                 "D_margin_form": "squeeze_500",
                 "D_dummy": True, "D_family": "poisson",
                 "D_deletion": (0, 0)})
    res = sp.extremes(hazard_ratio)
    print("\n" + "=" * 78)
    print(res.report(title="margin hazard ratio per 500 GBP/yr of decrease",
                     direction="min", base_cell=base))

    # ---- what the abstract's own numbers are, inside this space -----------
    print("\n" + "=" * 78)
    print("THE PUBLISHED CELLS, LOCATED INSIDE THE DERIVED SPACE")
    print("=" * 78)
    named = [
        ("abstract 2.73 (SOQ, signed, no deletion)", base),
        ("EOQ 3.03", base.merge(Cell({"D_offset": "active_suppliers"}))),
        ("clipped SOQ 3.31",
         base.merge(Cell({"D_margin_form": "squeeze_clip_500"}))),
        ("clipped EOQ 3.76",
         base.merge(Cell({"D_offset": "active_suppliers",
                          "D_margin_form": "squeeze_clip_500"}))),
        ("ex-crisis SOQ 1.66 (drop 2021Q3-2022Q1)",
         base.merge(Cell({"D_deletion": (22, 3)}))),
        ("ex-crisis EOQ 1.68",
         base.merge(Cell({"D_offset": "active_suppliers",
                          "D_deletion": (22, 3)}))),
    ]
    for lab, c in named:
        hr, lo, hi, p, nq, nev = fit_cell(c)
        print(f"  {lab:42s} HR {hr:7.3f} ({lo:6.3f}-{hi:8.3f}) p {p:.3g} "
              f"[{nq}q {nev}ev]")

    # ---- sub-space reads, for honest comparison against what is published --
    vals = res.values
    IQ4 = list(D["quarter"]).index(__import__("pandas").Period("2021Q4", "Q"))

    def in_subfam(dl):
        s, L = dl
        return 3 <= L <= 8 and s <= IQ4 <= s + L - 1

    QL = [str(q) for q in D["quarter"]]

    def win(dl):
        s, L = dl
        return "no deletion" if L == 0 else (
            f"drop {QL[s]}..{QL[s + L - 1]} ({L}q)")

    def paper_scope(c):
        return (c["D_margin_form"] == "squeeze_500"
                and c["D_family"] == "poisson" and c["D_dummy"] is True)

    views = {
        "FULL derived space": lambda c: True,
        "PAPER'S OWN SCOPE: signed + Poisson + dummy, deletions in A3's "
        "33-member subfamily or none":
            lambda c: paper_scope(c) and (c["D_deletion"] == (0, 0)
                                          or in_subfam(c["D_deletion"])),
        "signed + Poisson + dummy, over A3's FULL 414-window deletion "
        "enumeration (+ none)": paper_scope,
        "signed form only, every family / dummy / deletion":
            lambda c: c["D_margin_form"] == "squeeze_500",
        "A3's 33-member crisis-deletion subfamily only, every form and family":
            lambda c: in_subfam(c["D_deletion"]),
        "no deletion at all (the headline sample), every form and family":
            lambda c: c["D_deletion"] == (0, 0),
    }
    print("\n" + "=" * 78)
    print("EXTREMES BY SUB-SPACE (every one reported with its winning cell)")
    print("=" * 78)
    view_out = {}
    for name, pred in views.items():
        sub = {c: v for c, v in vals.items() if pred(c)}
        cmin = min(sub, key=lambda c: sub[c])
        cmax = max(sub, key=lambda c: sub[c])
        n_lt1 = sum(1 for v in sub.values() if v < 1.0)
        n_lt16 = sum(1 for v in sub.values() if v < 1.6)
        view_out[name] = {"n": len(sub), "min": sub[cmin],
                          "min_cell": cmin.label(),
                          "min_window": win(cmin["D_deletion"]),
                          "max": sub[cmax], "max_cell": cmax.label(),
                          "max_window": win(cmax["D_deletion"]),
                          "n_below_1.0": n_lt1, "n_below_1.6": n_lt16}
        print(f"\n  {name}  [{len(sub)} cells]")
        print(f"     min {sub[cmin]:9.4f}   at {cmin.label()}")
        print(f"                        {win(cmin['D_deletion'])}")
        print(f"     max {sub[cmax]:9.4f}   at {cmax.label()}")
        print(f"                        {win(cmax['D_deletion'])}")
        print(f"     cells below HR 1.0: {n_lt1} of {len(sub)} "
              f"({100*n_lt1/len(sub):.1f}%);  below 1.6: {n_lt16} "
              f"({100*n_lt16/len(sub):.1f}%)")

    # ---- inference detail at the decisive cells ---------------------------
    print("\n" + "=" * 78)
    print("DETAIL AT THE DECISIVE CELLS")
    print("=" * 78)
    decisive = [
        ("TRUE MINIMUM over the space", res.min_cell),
        ("TRUE MAXIMUM over the space", res.max_cell),
        ("minimum inside A3's own 33-window subfamily",
         min((c for c in vals if in_subfam(c["D_deletion"])),
             key=lambda c: vals[c])),
        ("minimum, signed+Poisson+dummy over all 414 deletions",
         min((c for c in vals if paper_scope(c)), key=lambda c: vals[c])),
        ("minimum, paper's own scope inside the 33",
         min((c for c in vals if paper_scope(c)
              and (c["D_deletion"] == (0, 0) or in_subfam(c["D_deletion"]))),
             key=lambda c: vals[c])),
    ]
    detail = {}
    for lab, c in decisive:
        hr, lo, hi, p, nq, nev = fit_cell(c)
        detail[lab] = {"hr": hr, "lo": lo, "hi": hi, "p": p, "quarters": nq,
                       "events": nev, "cell": c.label(),
                       "window": win(c["D_deletion"])}
        print(f"  {lab}")
        print(f"     HR {hr:.4g} ({lo:.3g} to {hi:.3g}) p = {p:.3g}   "
              f"[{nq} quarters, {nev} failures]   {win(c['D_deletion'])}")
        print(f"     {c.label()}")

    # significance counts, the manuscript's own "7 of 33" framing
    print("\n  SIGNIFICANCE OVER THE SAME SUB-SPACES")
    sig_views = {
        "A3's 33, SOQ + signed + Poisson + dummy (the paper's own family)":
            lambda c: (paper_scope(c) and in_subfam(c["D_deletion"])
                       and c["D_offset"] == "active_suppliers_soq"),
        "A3's 33, every form / family / dummy / offset":
            lambda c: in_subfam(c["D_deletion"]),
    }
    sig_out = {}
    for name, pred in sig_views.items():
        cells = [c for c in vals if pred(c)]
        stats = [fit_cell(c) for c in cells]
        n_ns = sum(1 for s in stats if s[3] >= 0.05)
        n_cov = sum(1 for s in stats if s[1] <= 1.0 <= s[2])
        sig_out[name] = {"n": len(cells), "n_p_ge_05": n_ns,
                         "n_ci_covers_1": n_cov}
        print(f"    {name}")
        print(f"       {n_ns} of {len(cells)} return p >= 0.05; "
              f"{n_cov} of {len(cells)} have a 95% CI covering 1.0")

    # ---- the least-favourable IDENTIFIED cut ------------------------------
    # The two true extremes sit at cells where the clipped covariate is nearly
    # annihilated by the deletion, so they are not estimates of anything. The
    # paper's own significance criterion gives a principled identified subset.
    print("\n" + "=" * 78)
    print("THE LEAST-FAVOURABLE *IDENTIFIED* CUT (cells whose 95% CI excludes 1.0)")
    print("=" * 78)
    sig_cells = {}
    for c, v in vals.items():
        hr, lo, hi, p, nq, nev = fit_cell(c)
        if not (lo <= 1.0 <= hi):
            sig_cells[c] = (hr, lo, hi, p, nq, nev)
    ident = {}
    for name, pred in [
            ("FULL derived space", lambda c: True),
            ("A3's 33-window subfamily", lambda c: in_subfam(c["D_deletion"])),
            ("dummy IN, as Methods 5.1 requires (every form/family/offset/deletion)",
             lambda c: c["D_dummy"] is True),
            ("dummy IN and signed form (both of the paper's own requirements)",
             lambda c: c["D_dummy"] is True
             and c["D_margin_form"] == "squeeze_500"),
            ("dummy IN, inside A3's 33-window subfamily",
             lambda c: c["D_dummy"] is True and in_subfam(c["D_deletion"]))]:
        sub = {c: t for c, t in sig_cells.items() if pred(c)}
        cmin = min(sub, key=lambda c: sub[c][0])
        cmax = max(sub, key=lambda c: sub[c][0])
        ident[name] = {"n_significant": len(sub),
                       "min": sub[cmin][0], "min_cell": cmin.label(),
                       "min_window": win(cmin["D_deletion"]),
                       "min_ci": [sub[cmin][1], sub[cmin][2]],
                       "max": sub[cmax][0], "max_cell": cmax.label(),
                       "max_window": win(cmax["D_deletion"])}
        print(f"\n  {name}: {len(sub)} cells return a CI excluding 1.0")
        print(f"     min {sub[cmin][0]:8.4f} ({sub[cmin][1]:.3g} to "
              f"{sub[cmin][2]:.3g})  p {sub[cmin][3]:.3g}")
        print(f"         {cmin.label()}")
        print(f"         {win(cmin['D_deletion'])}  "
              f"[{sub[cmin][4]}q {sub[cmin][5]}ev]")
        print(f"     max {sub[cmax][0]:8.4f}   {cmax.label()}  "
              f"{win(cmax['D_deletion'])}")

    # ---- the cells the space deliberately does not range over -------------
    print("\n" + "=" * 78)
    print("CELLS OUTSIDE THE SPACE, COMPUTED SO THE EXCLUSION IS CHECKABLE")
    print("=" * 78)
    lo_soq = OFFCOL["active_suppliers_soq"]
    extra = {"gas_50gbp": D["gas_50gbp"].to_numpy(float),
             "mom6_500": D["mom6_500"].to_numpy(float),
             "mom12_500": D["mom12_500"].to_numpy(float),
             "surplus_500": D["surplus_500"].to_numpy(float),
             "entrant_share_soq": D["entrant_share_soq"].to_numpy(float)}
    adj = {}
    for name, col in extra.items():
        ok = np.isfinite(col)
        X = np.column_stack([np.ones(ok.sum()), MARG["squeeze_500"][ok],
                             CAPD[ok], col[ok]])
        out = glm_fit(X, Y[ok], lo_soq[ok])
        if out is None:
            print(f"  M2a + {name:20s} did not converge")
            continue
        b, se = out
        adj[name] = float(np.exp(b[1]))
        print(f"  M2a + {name:20s} margin HR {np.exp(b[1]):8.3f} "
              f"({np.exp(b[1]-Z196*se[1]):.3f}-{np.exp(b[1]+Z196*se[1]):.3f})")
    print("  These adjusted fits are OUTSIDE the space by the manuscript's own "
          "scoping (Sections 5.3 and 6.2 decline to quote joint coefficients as "
          "a gradient). Two of them sit BELOW the margin-only 2.73, so the "
          "exclusion is not conservative and is reported here rather than "
          "buried: a reader who admits them takes the minimum lower still.")

    payload = {"paper": "UK-2",
               "statistic": "margin hazard ratio per 500 GBP/yr of decrease",
               "fitter_validation_worst_rel_diff": worst,
               "space": sp.to_json(),
               "extremes": res.to_json(base_cell=base),
               "views": view_out,
               "adjusted_specs_outside_space": adj}
    outp = HERE / "a7_out.json"
    json.dump(payload, open(outp, "w"), indent=1, default=str)
    print(f"\nwrote {outp}")
    print("\n" + sp.limitations())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
