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
D_split=documented, D_half=89. The witness envelope's other end is recorded for
completeness: the smallest witness movement anywhere is 0.711 points. No claim rests on
that end, since the falsification condition is one-sided and only the largest movement can
threaten it, but the run computes both and the record carries both. The verdict SURVIVES
is therefore attained at 2,592 of 2,592 admissible cells, not at three. The published
three cells are ordinary interior cells of that space rather than a favourable corner.

Two qualifications travel with that. First, the space's maximum is higher than anything
the paper reports, 99.6387 against a published 99.34, so the paper's numbers are not the
most impressive available and should not be replaced by the corner ones: the manuscript
reports the registered cells and the envelope beside them. Second, every extreme above
sits at D_split=documented, and that is not a preference among cuts but the degeneracy
adjudicated in the next section: the three population-history dating rules return the
documented month EXACTLY, not within a month or two, on every series in the space, so
D_split=documented is simply the label the enumerator prints when all four levels of a
dimension coincide. It is not evidence that dating from population history is safe in
general, and Section 3.3 of the manuscript reports the registers where it is not.

## Inert-dimension adjudication: D_split

Re-run 13 August 2026 against the guarded enumerator, which now refuses any grid dimension
that never moves the statistic and makes the author say whether that is a dead branch or a
degeneracy. `D_split` was flagged on all three functionals. It is a GENUINE DEGENERACY,
acknowledged with `inert_ok`, and the script establishes that at the branch rather than
asserting it: it aborts the run if the finding does not hold.

What was checked, in order.

1. The branches execute. `split_month` returns `p["event"]` only on the `documented`
   level; each of R-a, R-b and R-c computes a month off the cell's own series. The
   enumerator's own flag is corroborating evidence here: its inertness test skips any
   dimension that takes fewer than two levels among the evaluated cells, so for it to fire
   at all, cells at every level must have been evaluated and returned equal values.
2. The branches agree with the pipeline. Each computed month is compared against
   `a03.rule_a`, `a03.rule_b` and `a03.rule_c` called directly on the same series. An
   inline re-implementation that had drifted from the pipeline is exactly what makes a live
   dimension look dead, and it is checked rather than assumed. All four series match.
3. Only then, the finding. Every rule returns the documented month itself:

| series | documented | R-a | R-b | R-c |
|---|---|---|---|---|
| certificate, mains_gas_flag_Y_by_month | 2014-12 | 2014-12 | 2014-12 | 2014-12 |
| certificate, populated_by_month | 2014-12 | 2014-12 | 2014-12 | 2014-12 |
| french, populated_by_month | 2021-07 | 2021-07 | 2021-07 | 2021-07 |
| dutch, populated_by_month | 2021-01 | 2021-01 | 2021-01 | 2021-01 |

This is the strong reading, not the weak one. The onsets of these demonstration fields are
sharp enough that first crossing of a 1 per cent share, largest absolute month-on-month
change and the sup-F break point all land on the same month, and that month is the one the
release documents name. Because the cut is then identical in all 2,592 admissible cells,
no choice of cut rule can move D1 or G by any amount: the dimension is real, the levels are
consumed, and the statistic is invariant to them. That is a result about the manufactured
break, and Section 3.1 of the manuscript now states it, in the paragraph that reports the
envelope.

SCOPE, stated because it is easy to overclaim here. This holds for the demonstration field
of each register. Attack A3's own verdict, over ALL event-attributed candidate fields in
every register with monthly pre-event history, is WEAKENED at m = 2: there are registers
where the three rules do not agree to within one period on every attributed field. The
degeneracy is a property of these four series, not a general licence.

A SECOND, DERIVED DEGENERACY. On the witness functional |D1 witness| alone, `D_measure` is
also inert, and it is acknowledged there and only there. It is live on D1 and on G, where
the two certificate measures of the same column give 71.2102 and 84.3918 percentage points
at the base cut, a 13.18-point difference, so the statistic reads it. It reaches the
witness by one channel only, the cut month, because the witness series is a property of the
register rather than of which measure of the demonstration field is taken. D_split holds
the cut fixed, so that one channel is closed. The second degeneracy is therefore a
consequence of the first and carries no separate finding.

BASE-CELL TIE. Before any extreme was enumerated, the three published cells were
reproduced through the envelope's own statistic and compared against the pipeline's stored
A1 object in `results/v2_results.json`, on D1 field, D1 witness, G and both realised
segment lengths. Maximum absolute difference 0.0 on all three registers: 71.2102 and
-1.8915 (G 69.3187, n_pre 35, n_post 36) for the certificate register, 97.8606 and -1.5133
(G 96.3473) for the French, 99.3376 and -1.3312 (G 98.0064) for the Dutch. The check is
enforced in the script and aborts the run on any disagreement.

## Limitations restated

The enumerator's own limitations apply and are printed in `code/v2/envelope.log`. The two
that bite here are L3, that D_half's levels are computed at run time from the data rather
than resolved from the source, and L4, that a window half-width is a continuous parameter
of which only the integer months the data admits are enumerated. The space is a lower
bound on the true specification space. Nothing outside the four audited sources
(`a01.py`, `a03.py`, `lib.py`, `prep_epc.py`) is visible to it.
