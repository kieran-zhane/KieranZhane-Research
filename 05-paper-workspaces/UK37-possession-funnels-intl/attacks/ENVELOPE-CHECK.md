# UK-37 envelope check

Filed 8 August 2026. This paper's specification envelope was derived and certified during
the v2 measurement rounds, before the shared enumerator and the submission gate existed,
so the work is older than this file. Nothing here is new analysis. It transcribes what
attacks/CERTIFICATION-REPAIR-ROUND.md certifies, into the form the gate harvests.

## Which enumeration belongs to this paper

Two candidate-space enumerations exist in this workspace and only one of them belongs to
the paper as it now stands.

The 6,720-cell enumeration in `code/12_within_perimeter.py`, over ten dimensions with
recorded provenance, belongs to the WITHDRAWN interpretive arm: the regulated against
non-regulated perimeter contrast that certification overturned. It is retained as audit
trail, it is the reference implementation the shared enumerator was validated against,
and it must not be quoted as an envelope for anything the paper now claims.

The enumeration that belongs to the current paper is the 2,754-cell variant space behind
claim C16, and the eighteen-cell dispersion grid behind C14. Both are certified.

## Machine-readable extremes (gate harvest)

| quantity | statistic | published bound | true extreme | winning cell | cells | coverage |
|---|---|---|---|---|---|---|
| variant space, smallest standard error | SE(ln rho_stable) | none published as a bound | 0.3397 | smallest SE over the enumerated variant space; no cell passes all three floors | 2754 | 1.000 |
| dispersion grid, smallest admissible phi | quasi-Poisson phi | none published as a bound | 52.30107 | quarterly, seasonals included, year fixed effects, maximum over books | 18 | 1.000 |

## Why this paper has no envelope to escape from

The defect this check exists to catch is a one-dimension-at-a-time star published as a
bound over the product space. UK-37 publishes no such bound, and that is not luck. Its
headline is that the comparison cannot be read at all: the restriction test returns
UNDERPOWERED at step 1 on the width floor, so the paper offers no interval as a bound and
has none to overstate.

Where it does report a space it reports the whole space. C16 states that no cell of the
2,754 passes all three floors and gives the smallest standard error over that space,
0.339679, which is below the 0.40 the register set as its weakening threshold, and the
claim is carried as WEAKENED for that reason rather than asserted outright. C14 gives the
minimum over the eighteen-cell dispersion grid, 52.30107, still nearly three times the
18.13 allowance, with its winning cell named.

The manuscript already carries both figures with their cells, at three sites each for the
2,754 and the 52.30107.

## What this file does not establish

It does not re-derive either space. The enumerations were certified in the measurement
rounds and are taken as given here, which is the same status the gate gives any
ENVELOPE-CHECK it harvests. The gate's own item 7 says the completeness of a derived
space is `candidate_space.py`'s job and is the assumption the envelope's authority rests
on; that applies here as everywhere.
