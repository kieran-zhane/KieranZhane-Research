# UK-22 envelope check

Run 13 August 2026 with `_shared-tools/candidate_space.py` over the space derived from
this paper's own code. Script `code/v2/envelope_check.py`, output `code/v2/_envelope.json`,
log `code/v2/envelope.log`.

THIS RUN SUPERSEDES THE 8 AUGUST 2026 RUN IN FULL. That run's statistic carried three
defects: it compared `D_thin` against a label the dimension never takes, so the TIER_A
branch was dead and all 120 cells evaluated the THIN union; it never read `D_k` at all;
and it applied the levels of the age-cut loop (3.0 and 5.0 years since incorporation,
`04_attack.py:232`) to `cap_mw`, capacity in megawatts, where they drop 20 and 23 rows
instead of 215 and 781 and wash out. Its published minimum of 4.1676 was the maximal
detector's own published value wearing a TIER_A label, its maximum of 12.8702 carried a
wrong label the same way, and its conclusion that the one-at-a-time star reaches the
extremes of the joint space was an artefact of the bugs, not a property of the design.
The shared enumerator now raises `InertDimensionError` when a grid dimension never moves
the statistic; it catches the second and third defects on the old script.

## The space

Four dimensions. The product is 120 cells; 60 are admissible and all 60 evaluate.

| dimension | levels | derived from |
| --- | --- | --- |
| D_thin | TIER_A, THIN | common.py:93-95, the two definitions the taxonomy admits |
| D_carve | grp_addr, grp_addr_open, grp_any, grp_any_open, grp_stem | every grp_ detector 02_build_panel.py assigns |
| D_k | 10, 20, 50, 100, 250, 1000 | 04_attack.py:110, the concentration-filter sweep |
| D_age_cut | 3.0, 5.0 | 04_attack.py:232, years since incorporation (renamed from D_cut so the column it tests is unambiguous) |

How the dimensions compose, decided from the paper's own code rather than left inert:

* `D_k` is live only for the two detectors whose formula contains the concentration
  filter: the statistic rebuilds the address detector at each k exactly as the paper's
  own sensitivity loop does (`04_attack.py:111-115`), uses it directly for `grp_addr`,
  and unions it with the stem detector for `grp_any`. For `grp_addr_open` (the filter
  switched off by construction), `grp_stem` (no address count enters it) and
  `grp_any_open` (their union), k enters no formula, so those cells are excluded as
  `undefined` at every k except one canonical representative. The representative is not
  typed in: it is the unique k at which the rebuilt detector reproduces the panel's
  stored `grp_addr` column on every row, which the script derives as k = 50, the
  register's own ADDR_FILTER. That identity is also the proof that the rebuild is the
  pipeline's detector and not a lookalike.
* `D_age_cut` applies the paper's own restriction `age_yrs >= cut` and, following the
  paper's own joint attack (`04_attack.py:305-315`), takes the share of the
  age-restricted register's capacity. The joint published configuration is therefore a
  cell of this space and reproduces exactly (5.7025 per cent at D_thin=THIN,
  D_carve=grp_any, D_k=50, D_age_cut=3.0).

Before enumerating, the script reproduces sixteen published quantities through its own
statistic against `results/attack.json` at that file's stored precision, including all
six concentration-filter sensitivity values (which ties the k rebuild to the pipeline),
both age cuts, the joint cell, and the primary and joint figures against an independent
re-computation on the attack's own code path to 1e-9. The run stops if any tie fails.

Fourteen further varying constructs found by the audit are each dismissed with a reason
in the script, from input-file vintages to a bootstrap loop.

## MACHINE-READABLE EXTREMES (gate harvest)

| quantity | statistic | true extreme | winning cell | cells | coverage |
|---|---|---|---|---|---|
| residual thin share, minimum | per cent of the age-restricted register's capacity | 0.6869 | D_thin=TIER_A, D_carve=grp_any_open, D_k=50 (pinned: k undefined for this detector), D_age_cut=3.0 | 60 | 1.000 |
| residual thin share, maximum | per cent of the age-restricted register's capacity | 11.3950 | D_thin=THIN, D_carve=grp_addr, D_k=10, D_age_cut=3.0 | 60 | 1.000 |

Exact values 0.686881 and 11.394990. The minimum cell is tier A alone under the maximal
detector among developers at least three years old: 3.88 GW of 564.70 GW. The maximum
cell is the strict address detector at its tightest threshold on the same register, and
at k = 10 that detector carves nothing from the three-year-old register, so the maximum
coincides with the paper's own uncarved age >= 3 test (11.39 per cent in Section 5.5).

## What this shows, in both directions

The corrected envelope minimum, 0.6869 per cent, lies BELOW every cell the paper's own
one-at-a-time attack reached; the lowest value that attack ever produced is the maximal
detector's 4.1676 per cent. The 8 August run reported that the star and the envelope
coincide at two decimal places, and that sentence is withdrawn with the run: the
coincidence was manufactured by a dead branch, an unread dimension and a wrong column,
which between them collapsed the product space back onto the published star. A star
through the base cell reaches 12 of the 60 admissible cells.

Read in the paper's favour, the correction does not move any verdict across a boundary.
The pre-specified verdict is taken on the primary detector and remains WEAKENED; the old
4.17 and the corrected 0.6869 both sit below the 5.173 per cent overturn threshold, so
the least favourable admissible cell was on the overturned side of that boundary before
the correction and remains there after it. What changes is the width of the family: the
carve-out-and-age decision spans 0.6869 to 11.3950 per cent of the restricted register,
not the 4.17 to 12.87 of the three pre-specified detectors.

Scope, stated so the numbers are not misread. Every admissible cell applies one of the
paper's own developer-age restrictions, because those are the levels the pipeline's code
defines; the naive 15.52, and the unrestricted detector rows 12.87, 7.44 and 4.17, are
therefore outside this space by construction and are points of the paper's star, not
members of the family. 4.17 per cent remains correct AS SCOPED, the least favourable of
the three pre-specified carve-outs on the full register; it is not the least favourable
specification, and the manuscript no longer presents it as one. Two of the five
detectors the panel builds (grp_addr_open, grp_stem) are still unreachable by the
paper's star, and neither supplies an extreme.
