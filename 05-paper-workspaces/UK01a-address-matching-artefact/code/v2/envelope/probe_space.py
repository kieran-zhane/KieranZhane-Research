#!/usr/bin/env python3
"""Probe: what does the audit surface for UK-1a?"""
import sys
from pathlib import Path

WS = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
          "Summer 2026 Research/05-paper-workspaces")
sys.path.insert(0, str(WS / "_shared-tools"))

from candidate_space import (CandidateSpace, module_literal, for_loop_levels,  # noqa
                             keyword_literals, arg_default, off_level,
                             function_level, assigned_subscript_keys,
                             UnderEnumerationError, DiscoveryError)

P = WS / "UK01a-address-matching-artefact"

space = CandidateSpace(paper="UK-1a", claim="band F / band A OR on the filtered join")
a03 = space.add_source(P / "code" / "03_analysis.py", alias="a03")
v2c = space.add_source(P / "code" / "v2" / "_v2common.py", alias="v2common")
v2d = space.add_source(P / "code" / "v2" / "_v2design.py", alias="v2design")
a5 = space.add_source(P / "code" / "v2" / "a5_vintage.py", alias="a5")
a6 = space.add_source(P / "code" / "v2" / "a6_clustering_ladder.py", alias="a6")

for label, fn in [
    ("threshold (03 loop `n`)", lambda: for_loop_levels(a03, target="n")),
    ("df cols", lambda: assigned_subscript_keys(a03, container="df")),
    ("sic_missing default", lambda: arg_default(a03, "fit_logit", "sic_missing_category")),
    ("sic_missing kw", lambda: keyword_literals(a03, "sic_missing_category")),
    ("use_intensity default", lambda: arg_default(a03, "fit_logit", "use_intensity")),
    ("use_intensity kw", lambda: keyword_literals(a03, "use_intensity")),
    ("interact default", lambda: arg_default(a03, "fit_logit", "interact")),
    ("interact kw", lambda: keyword_literals(a03, "interact")),
    ("a5 fe kw", lambda: keyword_literals(a5, "fe")),
    ("a5 fe default", lambda: arg_default(a5, "variant", "fe")),
    ("a6 LADDER", lambda: module_literal(a6, "LADDER")),
    ("v2c primary()", lambda: function_level("reg_addr_key", v2c, "primary")),
    ("a6 refilter()", lambda: function_level("pc_primary_number", a6, "refilter")),
    ("band_col default", lambda: arg_default(v2d, "build_design", "band_col")),
    ("band_col kw", lambda: keyword_literals(a5, "band_col")),
]:
    try:
        ls = fn()
        print(f"{label:32s} -> {len(ls):3d}  {ls.levels[:14]}")
    except Exception as e:                                        # noqa: BLE001
        print(f"{label:32s} -> FAILED {type(e).__name__}: {str(e)[:160]}")
