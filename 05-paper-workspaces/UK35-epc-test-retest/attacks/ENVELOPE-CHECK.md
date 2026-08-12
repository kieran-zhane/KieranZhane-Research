# UK-35 envelope check

Run 2026-08-12 by the ANALYST at the measurement stage, after the protocol-v2
adjudication recorded in `attacks/V2-RUN.md`. Tool:
`_shared-tools/candidate_space.py` v1.0, driven by `code/v2/14_envelope.py`;
machine output in `code/v2/_envelope.json`. SEED = 0, single process.

This is not an attack and carries no falsification condition. It measures where
the true extremes of the derived specification space sit, and compares them with
the one-at-a-time star through the paper's own base cell, which is the shape the
earlier draft published as a range.

Reproduction before anything else. The evaluation machinery returns the paper's
own numbers at the paper's own cell: England and Wales 31.4699 per cent on
207,217 pairs, France 17.4123 per cent on 117,624 pairs. Both match
`results/headline.json` to the digit.

## 1 What the statistic is

The same-dwelling band-disagreement rate on the accumulated stock of consecutive
repeat pairs, per register. That is the quantity the abstract carries. The
matched one-month-inflow basis and the Dutch leg are withdrawn from this paper
(see `attacks/WITHDRAWN.txt`), so the envelope is built on the stock basis and on
the two registers that yield one.

## 2 The derived spaces

Every level was read off the pipeline source. `candidate_space.for_loop_levels`
refuses the pipeline's four factorial loops, because their tuple elements are
runtime boolean masks rather than resolvable literals; that refusal is real
information about the code, and the levels therefore enter through
`data_derived`, which calls the paper's own ast extractor
(`code/v2/enumerate_cuts.py`, functions `enumerate_code` and `loop_dimensions`)
and flags the dimension runtime-derived under limitation L3. Nothing is
hand-written. Sources parsed and audited:
`code/v2/a05_least_favourable.py` and `code/9x_redteam_fixes.py`. Ten varying
constructs were dismissed by key, each with its reason, and every dismissal is
printed in `_envelope.json`.

- S1, England and Wales: interval window (5) x characteristics-match strength
  (4) x transaction-type restriction (4) x reweighting scheme (3) = 240 cells,
  all admissible, all evaluated. A one-at-a-time star through the paper's base
  cell reaches 13 of 240 cells, 5.42 per cent.
- S2, France: interval window (5) x characteristics-match strength (6) x
  address-key restriction (3) x reweighting scheme (3) = 270 cells, all
  admissible, all evaluated. The star reaches 14 of 270 cells, 5.19 per cent.

The five interval windows are the ones the paper's own enumerator finds named
anywhere in `code/`: 1 to 730, 1 to 365, 1 to 90, 91 to 365 and 366 to 730 days.
No exclusion rule was written, because no combination of these levels is
impossible; a defensibility floor is a judgement about what is defensible and
never about what can exist, so the pipeline's own floors are applied after the
fact in section 4 and not as inadmissibility.

## 3 Extremes, machine readable

### S1: England and Wales stock-basis disagreement rate, 240 cells

| extreme | rate, per cent | winning cell |
|---|---:|---|
| minimum | 22.3966 | `interval_1_90d; fabric_strict; rental_second_cert_only; reweight_band` (1 to 90 days, strict fabric match, rental second certificates, band reweight; n 24,983, Kish 18,463) |
| maximum | 63.4738 | `interval_366_730d; no_characteristics_match; marketed_sale_second_cert_only; unweighted` (366 to 730 days, no characteristics match, marketed sale second certificates, unweighted; n 73,936) |

True range [22.3966, 63.4738]. The star through the base cell runs
[24.0544, 50.5849] over 13 cells, so the true minimum lies 1.6578 points below
the star floor and the true maximum 12.8889 points above the star ceiling. The
figure the earlier draft published as the least favourable defensible cut, 25.60
per cent, sits 3.2034 points above the true minimum.

### S2: France stock-basis disagreement rate, 270 cells

| extreme | rate, per cent | winning cell |
|---|---:|---|
| minimum | 12.1637 | `interval_1_90d; characteristics_plus_same_version; appartement_only; unweighted` (1 to 90 days, characteristics plus identical calculation release, appartement key only, unweighted; n 70,760) |
| maximum | 63.4006 | `interval_366_730d; no_characteristics_match; maison_only; unweighted` (366 to 730 days, no characteristics match, maison key only, unweighted; n 18,085) |

True range [12.1637, 63.4006]. The star runs [13.9905, 37.4706] over 14 cells,
so the true minimum lies 1.8269 points below the star floor and the true maximum
25.9300 points above the star ceiling. The figure the earlier draft published as
the French least favourable defensible cut, 15.06 per cent, sits 2.8963 points
above the true minimum.

## 4 The pipeline's own defensibility floors, applied after the fact

The pipeline's floors are a Kish effective n of at least 200 and at least 90 per
cent of register mass covered. Every one of the 240 England and Wales cells
clears them, so the floored extremes are the extremes above. In France 196 of
270 cells clear them, and the floored extremes are again 12.1637 and 63.4006 per
cent, at the same two cells. The floors therefore change nothing here, which is
worth recording: the earlier draft's minima were not floor-bound, they were
space-bound, and the space was the star.

## 5 What the envelope does and does not establish

It establishes that a single number for the repeat-pair disagreement rate is a
choice of cell rather than a property of the register, and it prints the cell
beside each extreme so that any reader can see which choice produced which
number. It does not establish that any cell is the right one, and it does not
certify the levels it never saw. `candidate_space.py`'s own limitations apply in
full and are reproduced in `_envelope.json`: in particular L1, that a dimension
varied outside the two audited files is invisible, L3, that all four dimensions
in both spaces are runtime-derived, and L4, that the interval window is a
continuum of which only the five values the code names are enumerated. The space
is a lower bound on the true space, and so the published range is a lower bound
on the true range.
