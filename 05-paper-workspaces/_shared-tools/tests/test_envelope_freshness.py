#!/usr/bin/env python3
"""Fixtures for envelope_freshness.py, one per way it has actually been wrong.

Every case below is a real regression from 13 August 2026, when this checker was
iterated against the live corpus with no test of its own. Each fix broke
something else, and the corpus sweep that revealed it took a quarter of an hour,
so the loop was: change, wait, discover a new false verdict, change again. The
checker's own errors outnumbered its true findings roughly four to one.

A checker is a claim about other people's work. It needs its own falsification
test, and it needs one that runs in a second.

    python3 test_envelope_freshness.py
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from envelope_freshness import (HELPERS, match_kind,  # noqa: E402
                                normalise, roundings, sig_figs)

CASES: list[tuple[str, bool]] = []


def case(name: str, got, want) -> None:
    ok = got == want
    CASES.append((name, ok))
    if not ok:
        print(f"  FAIL  {name}\n          got  {got!r}\n          want {want!r}")


# -- the record writes a number differently from the way a script prints it ---
# Each of these was reported STALE against a paper that was correct.

# UK-11: the house style writes mathematical minus as U+2212.
case("unicode minus is matched",
     match_kind("-4.99874", normalise("| min b | −4.9987 (se 1.1325) |")),
     "exact")

# UK-11 again: some extremes are stated as magnitudes, without the sign.
case("magnitude-only record is matched as a sign convention",
     match_kind("-7.21849", "the deepest effect admitted is 7.2185 points"),
     "sign")

# UK-35: the script prints a proportion, the record publishes a percentage.
case("proportion against a percentage record is a scale convention",
     match_kind("0.223966", "true minimum 22.3966 per cent"),
     "scale")

# UK-17: large extremes carry thousands separators and a plus sign.
case("thousands separators are stripped before matching",
     match_kind("-1605906.3344270675",
                normalise("TRUE MINIMUM: -1,605,906 orders")),
     "exact")

# UK-17: percentages are quoted to one decimal, which is 3 significant figures.
case("one-decimal percentage is matched",
     match_kind("-97.21975246244321", normalise("(-97.2 per cent)")),
     "exact")

case("four-significant-figure form is matched",
     match_kind("557.7918368762057", normalise("(+557.8 per cent)")),
     "exact")

# -- and the failure that matters more: a match that should NOT happen --------

# Rounding to 2 dp falsely passed four of UK-16's extremes on coincidence.
# A false pass ships; a false failure only costs an investigation.
case("two-significant-figure coincidence does NOT match",
     match_kind("0.34758057289408684",
                "the ratio rose to 0.35 over the period"),
     None)

case("an absent value is reported absent",
     match_kind("0.5297301888088498", "nothing resembling it appears here"),
     None)

# -- zero has no significant figures -----------------------------------------
# The sig-fig filter rejected every form of zero, so a legitimate extreme of
# exactly 0 could never match. UK-07 and UK-42 were both called stale on this.
case("zero produces matchable forms", "0.0" in roundings(0.0), True)
case("zero matches a record carrying 0.0",
     match_kind("0.0", "the minimum is 0.0 at the degenerate cell"), "exact")

# -- significant-figure bookkeeping ------------------------------------------
case("sig_figs counts leading zeros correctly", sig_figs("0.00484"), 3)
case("sig_figs ignores the sign", sig_figs("-97.2"), 3)
case("sig_figs handles a large integer", sig_figs("1605906"), 7)

# Trailing zeros after a decimal point are written precision. Stripping them
# scored every form of -1.0 as one digit, so the filter rejected all of them and
# UK-08's extremes were called missing from a record printing -1.0000 and
# +0.9429. Same shape as the zero bug, one step further along.
case("trailing zeros count as written precision", sig_figs("1.0000"), 5)
case("minus one produces a matchable four-decimal form",
     "-1.0000" in roundings(-1.0), True)
case("minus one matches a record carrying -1.0000",
     match_kind("-1.0", normalise("| TRUE MIN | **-1.0000** (n=5) |")),
     "exact")
# ... and the guard must still hold at the other end.
case("a bare one-digit form still does NOT match loosely",
     match_kind("0.35", "some unrelated 0.4 appears here"), None)

# -- helper detection --------------------------------------------------------
# Naming any file the record mentions picked precompute.py for UK-1a and UK-M1,
# which compute nothing, turning three passing papers into "nothing compared".
case("precompute is a helper", bool(HELPERS.search("precompute.py")), True)
case("a9_envelope_precompute is a helper",
     bool(HELPERS.search("a9_envelope_precompute.py")), True)
case("envelope_followup is a helper",
     bool(HELPERS.search("envelope_followup.py")), True)
# ... but "space" must NOT mark a helper: UK-M1's real driver is
# a9_envelope_space.py and UK-17's is e1_product_space.py.
case("a9_envelope_space is NOT a helper",
     bool(HELPERS.search("a9_envelope_space.py")), False)
case("e1_product_space is NOT a helper",
     bool(HELPERS.search("e1_product_space.py")), False)
case("run_envelope is NOT a helper",
     bool(HELPERS.search("run_envelope.py")), False)


if __name__ == "__main__":
    failed = [n for n, ok in CASES if not ok]
    print(f"\n{len(CASES) - len(failed)} of {len(CASES)} fixture(s) pass")
    if failed:
        print("\nfailing: " + ", ".join(failed))
    raise SystemExit(1 if failed else 0)
