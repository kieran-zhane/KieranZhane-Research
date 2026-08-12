# UK-22 envelope check

Run 8 August 2026 with `_shared-tools/candidate_space.py` over the space derived from
this paper's own code. Script `code/v2/envelope_check.py`, output `code/v2/_envelope.json`.
Dimensions are read off the source; the tool refuses a hand-written list, and it refused
three of my first four attempts to give it one.

## The space

Four dimensions, 120 cells, all 120 admissible and all evaluated.

| dimension | levels | derived from |
| --- | --- | --- |
| D_thin | TIER_A, THIN | common.py:92-95, the two definitions the taxonomy admits |
| D_carve | grp_addr, grp_addr_open, grp_stem, grp_any, grp_any_open | every grp_ detector 02_build_panel.py assigns |
| D_k | 10, 20, 50, 100, 250, 1000 | 04_attack.py:110 |
| D_cut | 3.0, 5.0 | 04_attack.py:232 |

Fourteen further varying constructs were found by the audit and each is dismissed with a
reason in the script, from input-file vintages to a bootstrap loop.

## MACHINE-READABLE EXTREMES (gate harvest)

| quantity | statistic | published bound | true extreme | winning cell | cells | coverage |
|---|---|---|---|---|---|---|
| residual thin share, minimum | per cent of contracted capacity | 7.44 reported as the carve-out result | 4.1676 | D_thin=TIER_A, D_carve=grp_any_open, D_k=10, D_cut=3.0 | 120 | 1.000 |
| residual thin share, maximum | per cent of contracted capacity | 15.52 reported as the naive share | 12.8702 | D_thin=TIER_A, D_carve=grp_addr, D_k=10, D_cut=3.0 | 120 | 1.000 |

## What this shows, in both directions

The published 7.44 sits INSIDE the derived range rather than outside it, which makes this
the fourth paper in the programme whose headline is not escaped by its own space. The
carve-out result is a real cell, not a favourable corner.

Two qualifications the paper must carry. The 4.1676 minimum is the figure batch A's
adjudication already ruled must be withdrawn as a stated least-favourable carve-out: it is
the extreme of this space, so it may be reported as the space minimum with its cell, and
not as a bound the paper defends. And the 12.8702 maximum is BELOW the published naive
15.52, because every cell of this space applies some carve-out and a capacity cut, while
15.52 applies neither. The naive figure is therefore outside this space by construction
and should be labelled as the uncarved total rather than as an endpoint of the family.

The paper's own ATTACK 1 loop reports three detectors where the panel carries five, so
grp_addr_open and grp_stem are cells its star cannot reach. Both extremes above sit at
D_k=10 and D_cut=3.0, the loosest corner of the two swept dimensions.
