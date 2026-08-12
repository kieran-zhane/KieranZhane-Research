"""UK-29 envelope probe: enumerate what the pipeline varies before claiming a bound.

The abstract carries an odds ratio of 6.50 weakened to 3.12 under "the least
favourable pre-specified cut". A least-favourable cut is a claim about a space,
so the space has to be derived before the claim can stand.
"""
import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(WS.parent / "_shared-tools"))
from candidate_space import CandidateSpace, module_literal, for_loop_levels  # noqa: E402

space = CandidateSpace(paper="UK-29", claim="complaints-intensity odds ratio for verified lender exit")
for name in ("uk29lib.py", "02_headline.py", "03_attack.py"):
    p = WS / "code" / name
    if p.exists():
        space.add_source(p, alias=name.split(".")[0])
# The attack sweeps a horizon h in two places; that is the one dimension the
# pipeline genuinely varies for the headline.
atk = [s for s in space.sources if s.alias == "03_attack"][0] if hasattr(space, "sources") else None
space.add_dimension("D_horizon", for_loop_levels(space._sources["03_attack"] if hasattr(space, "_sources") else atk, target="h"))
try:
    space.build()
except Exception as exc:
    print(type(exc).__name__)
    print(str(exc)[:5000])
