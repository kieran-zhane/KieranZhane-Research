"""UK-19 envelope check: true extremes of the abstract's interval statistic over
the product space of the paper's OWN analysis code, derived by candidate_space.py.

# WITHDRAWN claim quoted as the claim under test; refuted here, not asserted. See attacks/WITHDRAWN.txt.
The abstract carries "We therefore report the interval 0.318 to 0.865, not a
point". Both endpoints are read off a one-at-a-time star: the specification
ladder S0..S4 is varied on the full panel only, and the four robustness cuts
(w_core >= 0.5, gca_tot >= EUR 10bn, winsorise 1/99, T >= 16) are varied at S3
only. This script forms the FULL CROSS of those same code-derived dimensions,
evaluates the identical two-stage estimator in every admissible cell, and
reports the true minimum and maximum with winning cells.

Levels are read off the pipeline source. The four pandas-filter thresholds and
the spec-call ladder tags are not reachable by the static extractors, so they
are extracted by regex over the paper's own source files inside data_derived()
callables that RAISE if the pattern is absent; nothing is typed by hand.

Estimator: the v2 basis machinery (engine.py), verified in 00_grid.py and
V2-RUN.md to reproduce the published routine to 1.2e-14. Published anchor cells
are asserted below before any extreme is reported.

Deterministic. SEED = 0. Single process, no parallelism.
"""

import json
import os
import re
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
WORKSPACES = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(WORKSPACES, "_shared-tools"))

import engine as E  # noqa: E402
import v2common as V  # noqa: E402
from a1lib import full_design  # noqa: E402
from candidate_space import (CandidateSpace, arg_default, data_derived,  # noqa: E402
                             dict_keys, function_level)

SRC04 = os.path.join(V.CODE, "04_attack.py")
SRC06 = os.path.join(V.CODE, "06_redteam_fixes.py")


def _grep(path, pattern, what):
    with open(path) as f:
        text = f.read()
    hits = re.findall(pattern, text)
    if not hits:
        raise RuntimeError(f"regex for {what} matched nothing in {path}; "
                           f"refusing to invent a level")
    return hits


# ---------------------------------------------------------------- the space
space = CandidateSpace(paper="UK-19",
                       claim="abstract interval 0.318 to 0.865 for the "
                             "staging-style share")
s04 = space.add_source(SRC04, alias="attack")
s06 = space.add_source(SRC06, alias="fixes")

anchor_spec = function_level("spec_runner", s04, "spec")
anchor_vc = arg_default(s04, "variance_components", "min_obs")

# D_spec: the first-stage registry. S0/S3/S4 from the SPECS dict in
# 06_redteam_fixes.py; the full ladder from the spec() call tags in 04_attack.py.
ladder = data_derived(
    lambda: sorted(set(_grep(SRC04, r'spec\(\s*(?:p|sub\d?|p_w)\s*,\s*"(S\d[ab]?)',
                             "spec-call ladder tags"))),
    anchor_spec,
    note="spec() call tags S0..S4 parsed from 04_attack.py source at build time")
space.add_dimension("D_spec", dict_keys(s06, "SPECS") + ladder,
                    sort_key=str)

# D_minq: minimum quarters per bank. 4 is the estimator's own floor
# (variance_components min_obs default); 16 is the continuous-reporter cut of
# 04_attack.py line `sub3 = p[p.LEI_Code.map(p.groupby("LEI_Code").size()) >= 16]`.
minq16 = data_derived(
    lambda: [int(x) for x in _grep(SRC04, r'size\(\)\)\s*>=\s*(\d+)',
                                   "continuous-reporter threshold")],
    anchor_vc,
    note="T>=16 sample-cut literal parsed from the banks_ge_16q filter line "
         "of 04_attack.py")
space.add_dimension("D_minq", arg_default(s04, "variance_components", "min_obs")
                    + minq16, sort_key=int)

# D_core: the core-lending row filter `p[p.w_core >= 0.5]`, plus its off level
# (the full panel, which is the base of every published spec() call).
space.add_dimension("D_core", data_derived(
    lambda: ["off"] + [float(x) for x in
                       _grep(SRC04, r'p\.w_core\s*>=\s*([0-9.]+)',
                             "core-lending threshold")],
    anchor_spec,
    note="w_core row-filter literal parsed from 04_attack.py; 'off' is the "
         "full panel every published spec() call uses"), sort_key=str)

# D_size: the loan-book row filter `p[p.gca_tot >= 10000]` plus off.
space.add_dimension("D_size", data_derived(
    lambda: ["off"] + [int(float(x)) for x in
                       _grep(SRC04, r'p\.gca_tot\s*>=\s*([0-9]+)',
                             "loan-book threshold")],
    anchor_spec,
    note="gca_tot row-filter literal (EUR m) parsed from 04_attack.py; 'off' "
         "is the full panel every published spec() call uses"), sort_key=str)

# D_tail: outcome tail fractions named anywhere in code/*.py trimming or
# winsorising calls, union {0}: the register's D3, rediscovered here.
space.add_dimension("D_tail", data_derived(
    lambda: sorted({round(x, 6) for x in V.discover_tail_fractions(V.CODE)}),
    anchor_spec,
    note="tail fractions in quantile-with-clip/between calls discovered by "
         "regex over code/*.py (04_attack.py winsorise 1/99; 05_support.py "
         "and 06_redteam_fixes.py trim 0.001/0.999)"), sort_key=float)

# ------------------------------------------------- audit dismissals, each named
space.dismiss("name:QUALITY",
              "control-column vocabulary inside ONE first-stage block; block "
              "membership is fixed by the spec registry already claimed as "
              "D_spec, and no published spec varies columns within a block")
space.dismiss("name:STRUCT",
              "as name:QUALITY: two column names inside the MIX block, not a "
              "specification switch anywhere in the pipeline")
space.dismiss("name:SEAMS",
              "calendar map indexing the vintage-seam diagnostic of Section "
              "5.14, a different statistic; it never enters the style-share "
              "estimator")
space.dismiss("kw:reps",
              "Monte Carlo draw counts for bootstrap and permutation "
              "inference; they set simulation precision, not the estimand")
space.dismiss("kw:min_obs",
              "single call-site override (min_obs=3) for the TE2025 "
              "four-quarter descriptive check, where 4 would exceed the "
              "available quarters; the abstract statistic always uses the "
              "default already claimed by D_minq")
space.dismiss("name:out",
              "the scripts' result-accumulator dicts, output plumbing with no "
              "bearing on any estimate")
space.dismiss("name:MEASURES",
              "the Table 3 benchmark-measure dictionary: it enumerates the "
              "COMPARISON measures for the persistence comparison, a different "
              "statistic from the stage-2 style share the abstract's interval "
              "carries; none of its members ever replaces s2_share in the "
              "interval statistic")
space.dismiss("name:OBJ",
              "the three objective measures of the same Table 3 comparison; "
              "as name:MEASURES, they parameterise a different statistic")
# These two were dismissed by line number and the lines have since moved, so
# they are re-keyed by the enumerator's content hashes, which do not drift when
# the source is edited above them.
space.dismiss("levels:e0da50802b",
              "the two split-half CONSTRUCTIONS at 06_redteam_fixes.py:357. The "
              "loop runs one analysis under the PUBLISHED pooled first stage and "
              "again under the CORRECTED h1-only first stage, which is the "
              "look-ahead repair that script exists to make. The published arm "
              "is retained only to report the size of the correction. A "
              "superseded specification known to look ahead is not a defensible "
              "alternative, so the envelope must not range over it")
space.dismiss("levels:d836973597",
              "column-drop housekeeping at 06_redteam_fixes.py:361, dropping "
              "stale style_h1 and s2_dev columns inside that same loop before "
              "re-merging; not a specification choice")
space.dismiss("kw:on",
              "pandas merge key plumbing, identical join keys everywhere")
space.dismiss("kw:how",
              "pandas merge join-type plumbing for assembling frames, not a "
              "specification choice of the estimator")

try:
    space.build()
except Exception as exc:  # loud listing, then fail
    print(type(exc).__name__)
    print(exc)
    raise

print(space.summary())
counts = space.counts()

# ---------------------------------------------------------------- the panel
p = V.load_panel()
MIX, QUALITY = V.control_blocks(p)
codes, banks = pd.factorize(p.LEI_Code)
y0 = p.s2_share.to_numpy(float)
Tfull = p.groupby("LEI_Code").size()
lei = p.LEI_Code.to_numpy()
w_core = p.w_core.to_numpy(float)
gca_tot = p.gca_tot.to_numpy(float)

CTRLS = {"S0": [], "S1a": ["w_dilutive"], "S1b": MIX, "S2": QUALITY,
         "S3": MIX + QUALITY, "S4": MIX + QUALITY}
Q = {}
for tag, ctl in CTRLS.items():
    Q[tag] = E.basis(full_design(p, ctl, nsa=(tag == "S4")))
    print(f"basis {tag}: {Q[tag].shape[1]} columns")


def evaluate(cell, want_diag=False):
    rows = np.ones(len(p), bool)
    if int(cell["D_minq"]) > 4:
        keep = set(Tfull.index[Tfull >= int(cell["D_minq"])])
        rows &= np.isin(lei, list(keep))
    if cell["D_core"] != "off":
        rows &= w_core >= float(cell["D_core"])
    if cell["D_size"] != "off":
        rows &= gca_tot >= float(cell["D_size"])
    rows = np.flatnonzero(rows)
    yy = y0
    t = float(cell["D_tail"])
    if t > 0:
        lo, hi = np.quantile(y0[rows], [t, 1 - t])
        yy = y0.copy()
        yy[rows] = np.clip(y0[rows], lo, hi)
    r, k = E.resid_on_basis(Q[cell["D_spec"]], yy, rows)
    vc = E.vc_fast(codes[rows], r, k, min_obs=4)
    if want_diag:
        vc["first_stage_rank"] = k
        return vc
    return vc["style_share"]


# ------------------------------------------ anchor assertions before extremes
ANCHORS = [  # (cell, published value, source)
    (dict(D_spec="S0", D_minq=4, D_core="off", D_size="off", D_tail=0.0), 0.865237),
    (dict(D_spec="S1a", D_minq=4, D_core="off", D_size="off", D_tail=0.0), 0.865126),
    (dict(D_spec="S1b", D_minq=4, D_core="off", D_size="off", D_tail=0.0), 0.612948),
    (dict(D_spec="S2", D_minq=4, D_core="off", D_size="off", D_tail=0.0), 0.868022),
    (dict(D_spec="S3", D_minq=4, D_core="off", D_size="off", D_tail=0.0), 0.551391),
    (dict(D_spec="S4", D_minq=4, D_core="off", D_size="off", D_tail=0.0), 0.474739),
    (dict(D_spec="S3", D_minq=4, D_core=0.5, D_size="off", D_tail=0.0), 0.528175),
    (dict(D_spec="S3", D_minq=4, D_core="off", D_size=10000, D_tail=0.0), 0.514598),
    (dict(D_spec="S3", D_minq=4, D_core="off", D_size="off", D_tail=0.01), 0.463039),
    (dict(D_spec="S3", D_minq=16, D_core="off", D_size="off", D_tail=0.0), 0.317738),
]
print("\nanchor reproduction against results/attack.json:")
for cell, pub in ANCHORS:
    got = evaluate(cell)
    flag = "OK" if abs(got - pub) < 5e-4 else "FAIL"
    print(f"  {cell['D_spec']:>3} minq={cell['D_minq']:>2} core={cell['D_core']} "
          f"size={cell['D_size']} tail={cell['D_tail']}: {got:.6f} vs {pub:.6f} {flag}")
    assert flag == "OK", (cell, got, pub)

# ------------------------------------------------------------------ extremes
res = space.extremes(evaluate, keep_values=True)
base = {"D_spec": "S3", "D_minq": 4, "D_core": "off", "D_size": "off",
        "D_tail": 0.0}
print("\n" + res.report(title="UK-19 envelope: staging-style share over the "
                              "paper's own product space",
                        direction="min", base_cell=base))

diag_min = evaluate(res.min_cell, want_diag=True)
diag_max = evaluate(res.max_cell, want_diag=True)
print(f"\nmin-cell diagnostics: banks={diag_min['n_banks']} obs={diag_min['n_obs']} "
      f"sd_mu={diag_min['sd_mu_pp']:.2f}pp sd_eps={diag_min['sd_eps_pp']:.2f}pp "
      f"F={diag_min['F']:.2f} on ({diag_min['df_between']},{diag_min['df_within']})")
print(f"max-cell diagnostics: banks={diag_max['n_banks']} obs={diag_max['n_obs']} "
      f"sd_mu={diag_max['sd_mu_pp']:.2f}pp sd_eps={diag_max['sd_eps_pp']:.2f}pp "
      f"F={diag_max['F']:.2f} on ({diag_max['df_between']},{diag_max['df_within']})")

# per-spec envelope and the confound-admissible (S3/S4) envelope
by_spec = {}
for c, v in res.values.items():
    by_spec.setdefault(c["D_spec"], []).append((v, c))
print("\nper-spec envelope over the cut-cells of each specification:")
spec_rows = []
for tag in sorted(by_spec):
    vals = sorted(by_spec[tag], key=lambda z: z[0])
    lo_v, lo_c = vals[0]
    hi_v, hi_c = vals[-1]
    dlo = evaluate(lo_c, want_diag=True)
    spec_rows.append({"spec": tag, "min": lo_v, "min_cell": lo_c.label(),
                      "min_n_banks": dlo["n_banks"], "min_n_obs": dlo["n_obs"],
                      "min_sd_mu_pp": dlo["sd_mu_pp"], "min_F": dlo["F"],
                      "max": hi_v, "max_cell": hi_c.label(),
                      "n_cells": len(vals)})
    print(f"  {tag:>3}: [{lo_v:.4f}, {hi_v:.4f}]  min at {lo_c.label()} "
          f"(banks={dlo['n_banks']} obs={dlo['n_obs']} F={dlo['F']:.2f})")

adm = [(v, c) for c, v in res.values.items() if c["D_spec"] in ("S3", "S4")]
adm.sort(key=lambda z: z[0])
print("\nten lowest confound-admissible cells (spec in {S3, S4}):")
low_rows = []
for v, c in adm[:10]:
    d = evaluate(c, want_diag=True)
    low_rows.append({"style_share": v, "cell": c.label(), "n_banks": d["n_banks"],
                     "n_obs": d["n_obs"], "sd_mu_pp": d["sd_mu_pp"],
                     "F": d["F"], "df_between": d["df_between"],
                     "df_within": d["df_within"]})
    print(f"  {v:.4f}  {c.label()}  banks={d['n_banks']} obs={d['n_obs']} "
          f"F={d['F']:.2f}")

n_below = sum(1 for v, _ in adm if v < 0.317738)
n_below_230 = sum(1 for v, _ in adm if v < 0.230)
print(f"\nconfound-admissible cells below the published 0.318: {n_below} of {len(adm)}")
print(f"confound-admissible cells below the register's 0.230 threshold "
      f"(0.318 minus one jackknife SE): {n_below_230} of {len(adm)}")

allv = list(res.values.values())
n_all_below = sum(1 for v in allv if v < 0.318)
n_all_above = sum(1 for v in allv if v > 0.865)
from scipy import stats as _st  # noqa: E402
pF_min = float(_st.f.sf(diag_min["F"], diag_min["df_between"], diag_min["df_within"]))
min_F_all = min(evaluate(c, want_diag=True)["F"] for c in res.values)
print(f"cells of the full product outside the published interval: "
      f"{n_all_below} below 0.318, {n_all_above} above 0.865 (of {len(allv)})")
print(f"minimum-cell F p-value: {pF_min:.2e}; smallest F anywhere in the space: "
      f"{min_F_all:.2f}")

star = res.star_comparison(base)

out = {"space": space.to_json(), "counts": counts,
       "extremes": res.to_json(base_cell=base),
       "min_cell_diagnostics": {k: (float(v) if isinstance(v, (int, float, np.floating)) else v)
                                for k, v in diag_min.items()},
       "max_cell_diagnostics": {k: (float(v) if isinstance(v, (int, float, np.floating)) else v)
                                for k, v in diag_max.items()},
       "per_spec_envelope": spec_rows,
       "ten_lowest_confound_admissible": low_rows,
       "n_confound_admissible_below_published_min": n_below,
       "n_confound_admissible_below_register_0230": n_below_230,
       "n_confound_admissible": len(adm),
       "n_all_cells_below_0318": n_all_below,
       "n_all_cells_above_0865": n_all_above,
       "min_cell_F_p_value": pF_min,
       "smallest_F_anywhere": float(min_F_all),
       "published": {"abstract_interval": [0.318, 0.865],
                     "anchors_reproduced": len(ANCHORS)},
       "star": star}
with open(os.path.join(HERE, "envelope.json"), "w") as f:
    json.dump(out, f, indent=2, default=float)
print("\nwrote envelope.json")
