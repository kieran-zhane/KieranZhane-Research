"""UK-26 envelope probe: what does this pipeline actually vary?

Run first to enumerate the varying constructs the shared tool can find, before
deciding whether a specification space exists at all. If every threshold is a
fixed constant then the space is one cell, and that is the finding.
"""
import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(WS.parent / "_shared-tools"))
from candidate_space import CandidateSpace, module_literal  # noqa: E402

space = CandidateSpace(paper="UK-26", claim="silent-at-first-event share against the control rate")
com = space.add_source(WS / "code" / "common.py", alias="common")
ces = space.add_source(WS / "code" / "03_attack_cessation.py", alias="cessation")
space.add_dimension("D_metric", module_literal(com, "METRICS"))
try:
    space.build()
except Exception as exc:
    print(type(exc).__name__)
    print(str(exc)[:6000])
