# UK-39 envelope check

Run 12 August 2026 with `_shared-tools/candidate_space.py` over the space derived from
this paper's own code. Script `code/v2/envelope_check.py`, console record
`code/v2/envelope.log`, machine output `code/v2/_envelope.json`. Levels are read off the
pipeline source; the enumerator refuses a hand-written list and it refused three of the
first four shapes this check was written in.

## What was on a star

A1 (`code/v2/a01.py`) computes the paper's central magnitudes in exactly three cells: one
per register, each cut at the documented event month, each on the 36-month half-window
`lib.d1` defaults to, each on the one series `a01` happens to read off the prep object.
Those three cells produce the +71.21, +97.86 and +99.34 percentage-point shifts of Table 1
and the gaps G of 69.32, 96.35 and 98.01. Nothing in the paper varies the window, the cut
rule or the measure, so nothing in the paper could say what either statistic does at any
corner of the product those choices form. Three cells are not a space.

## The space

Four dimensions. The product is 3,888 cells, 1,296 of them inadmissible because the
value-coded series exists only in the certificate register, leaving 2,592 admissible cells,
all 2,592 of which were evaluated on both statistics (coverage 1.000, no cell skipped).

| dimension | levels | derived from |
| --- | --- | --- |
| D_register | certificate, french, dutch | `a01.py:17`, the keys of the EVENTS map |
| D_measure | populated_by_month, mains_gas_flag_Y_by_month | `prep_epc.py:57`, the keys of the prep object, narrowed to the two that are measures of the demonstration field |
| D_split | documented, R-a, R-b, R-c | `a03.py:117` parse_release_date, and `a03.py:23`, `a03.py:30`, `a03.py:35`, the three pre-registered dating rules |
| D_half | 6 to 167, 162 levels | `lib.py:61`, the `half=36` default; floor from lib.supf's own min_seg, ceiling from the longest realised side of any register's series about its event |

D_half is runtime-derived (limitation L3): its floor and ceiling are computed from the
prep objects, not typed. Eight further varying constructs were found by the audit in the
four audited sources and each is dismissed with a reason in the script, from a03's
synthetic control generator to the pandas reader arguments that make the populated-cell
definition exact.

## MACHINE-READABLE EXTREMES (gate harvest)

D1 is the manufactured shift of the demonstration field in percentage points; G is
|D1 field| minus |D1 witness|, A1's own registered statistic. Both are evaluated over
every admissible cell.

| quantity | true extreme, percentage points | winning cell | cells evaluated | coverage |
|---|---:|---|---:|---:|
| D1 minimum over the full derived space | 67.9561 | D_register=certificate, D_measure=mains_gas_flag_Y_by_month, D_split=documented, D_half=89 | 2592 | 1.000 |
| D1 maximum over the full derived space | 99.6387 | D_register=dutch, D_measure=populated_by_month, D_split=documented, D_half=66 | 2592 | 1.000 |
| G minimum over the full derived space | 62.7885 | D_register=certificate, D_measure=mains_gas_flag_Y_by_month, D_split=documented, D_half=89 | 2592 | 1.000 |
| G maximum over the full derived space | 98.0643 | D_register=dutch, D_measure=populated_by_month, D_split=documented, D_half=65 | 2592 | 1.000 |

## What the star would have published

A one-at-a-time star through A1's own base cell (D_register=certificate,
D_measure=mains_gas_flag_Y_by_month, D_split=documented, D_half=36) touches 166 of the
2,592 evaluated cells, 6.40 per cent of the space. On D1 that star spans 67.9561 to
84.3918 and on G it spans 62.7885 to 82.5003. Both true minima sit inside the star, which
is luck rather than a bound. Both true maxima sit outside it: D1 by 15.2469 points and G
by 15.564 points, in each case at a Dutch cell the star cannot reach because reaching it
means moving the register and the window together.

## What this shows for the claim

The direction matters here and it is the favourable one, which is worth saying plainly
because it is not what the other papers in this programme found. A1's registered
falsification condition is OVERTURNED if any witness moves 20 points or more or if any
register's gap falls below 40, and WEAKENED if a gap falls between 40 and 55. Over the
whole derived space the smallest gap is 62.7885 points and the largest witness movement
anywhere is 5.1676 points, at D_register=certificate, D_measure=populated_by_month,
D_split=documented, D_half=89. The verdict SURVIVES is therefore attained at 2,592 of
2,592 admissible cells, not at three. The published three cells are ordinary interior
cells of that space rather than a favourable corner.

Two qualifications travel with that. First, the space's maximum is higher than anything
the paper reports, 99.6387 against a published 99.34, so the paper's numbers are not the
most impressive available and should not be replaced by the corner ones: the manuscript
reports the registered cells and the envelope beside them. Second, every extreme above
sits at D_split=documented, which says only that the three population-history dating rules
put their cuts within a month or two of the documented month on these particular
demonstration fields. It is not evidence that dating from population history is safe in
general, and Section 3.3 of the manuscript reports the registers where it is not.

## Limitations restated

The enumerator's own limitations apply and are printed in `code/v2/envelope.log`. The two
that bite here are L3, that D_half's levels are computed at run time from the data rather
than resolved from the source, and L4, that a window half-width is a continuous parameter
of which only the integer months the data admits are enumerated. The space is a lower
bound on the true specification space. Nothing outside the four audited sources
(`a01.py`, `a03.py`, `lib.py`, `prep_epc.py`) is visible to it.
