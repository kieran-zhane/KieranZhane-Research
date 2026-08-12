# UK-38 envelope check: the headline over the derived product space

Instrument: `_shared-tools/candidate_space.py` v1.0, driven by
`code/v2/envelope.py`. Full printed run in `code/v2/envelope.log`, machine output
in `results/envelope.json`.

Statistic: the warned-minus-control coefficient on the change in the EBA IRB
residential real estate defaulted-loan share between the cell's base and end
quarters, conditional on the cell's conditioner subset, on the sample the cell's
reporting-bank floor leaves. Percentage points on the level scale; the rank scale
is built as a separate space because rank coefficients are not in percentage
points and a minimum over mixed units bounds nothing.

## The defect being repaired

The earlier draft explored robustness one knob at a time from a base cell, and
published the extremes of those sweeps as though they bounded the specification
space. Two knobs were swept, the conditioner set and the country sample. A third
was never a knob at all: `code/02_panel.py` fixes the base, end and pre-window
quarters as the module-level literals `P0, P1, PPRE = "202112", "202506",
"202003"`, and no robustness cut in the paper varies any of them. The event
window, the horizon and the sample floor are dimensions, not settings.

A one-at-a-time star through any base cell of the derived space reaches 207 of the
39,704 admissible cells, which is 0.52 per cent.

## The space, as derived

Sources parsed and audited: `code/02_panel.py`, `code/04_attack.py`,
`code/03_headline.py`, `code/g2_common.py`. Levels were read off the source and
the data the source reads; none was supplied.

| dimension | levels | how it was derived |
|---|---:|---|
| D_conditioner_subset | 176 | every subset up to the pipeline's own maximum size of 3, over the 10-column conditioner set that `r2common.derived_indicator_set` reads off the panel's numeric columns and their measurement dates |
| D_base_quarter | 8 | reporting quarters at or before the last pre-tightening quarter, read off `data/processed/eba_rre_country_quarter.csv`, the period the panel builder fixes as P0 |
| D_end_quarter | 22 | every reporting quarter the same panel carries, the period the panel builder fixes as P1 |
| D_bank_floor | 4 | reporting-bank floors spanning the two cells `04_attack.py` names as thin, read off the panel's own bank counts |

Full product 123,904 cells. Exclusions, each with its closed-vocabulary kind:

| rule | kind | cells |
|---|---|---:|
| end quarter at or before the base quarter | degenerate | 25,344 |
| window closes before the episode being backtested | out_of_universe | 18,424 |
| conditioner below the published coverage floor | not_published | 36,232 |
| pre-window trend undefined at the first quarter | undefined | 3,864 |
| pre-window share duplicates the base share | structural | 336 |

Admissible cells 39,704. Computable on the data at the pipeline's own minimum
sample of 20: 23,744 on the level scale and 23,990 on the rank scale. The
remainder are skipped as data gaps, with the count of countries carrying every
column recorded for each.

Constructs the audit found and this space does not claim, each dismissed in the
open, are listed in `code/v2/envelope.py` and reprinted in `code/v2/envelope.log`.
The one worth naming here is the pair of deterioration thresholds in
`03_headline.py`, which is the definition of a hit in the binary arm. That arm is
withdrawn, so the thresholds are dismissed as a knob of a retired design rather
than kept as a dimension.

## Validation against the pipeline

The base cell of the space reproduces the pipeline exactly. At conditioners
eba_t0_share_pct, boom_hpi_15_21 and d_hh_debt_15_21, base quarter 2021Q4, end
quarter 2025Q2, bank floor 0, the envelope returns -0.0200 pp with a standard
error of 0.2076 and a permutation p of 0.92427 on n 24, against the pipeline's
-0.020, 0.208 and 0.924. The unconditional cell returns +1.0038 pp, standard
error 0.4312, permutation p 0.02195, against the pipeline's +1.004, 0.431, 0.022.

## (a) The whole derived space, level scale, all 23,744 evaluated cells

| row | coefficient, pp | winning cell | permutation p | n |
|---|---:|---|---:|---:|
| minimum | -0.9235 | conditioners eba_pre_share_pct, d_pre_pp and silc_2021, base quarter 2020Q2, end quarter 2022Q2, bank floor 2 | 0.01057 | 23 |
| maximum | +5.0839 | conditioner hh_debt_gdp_2021 alone, base quarter 2020Q2, end quarter 2022Q4, bank floor 2 | 0.01602 | 24 |

Both extremes are significant at conventional levels and they have opposite signs.
The maximum is made of one country: at a bank floor of 2 Greece stays in the
sample, its defaulted share falls by 28.13 pp between those two quarters as the
legacy stock is wound down, and a specification that conditions on the level of
household debt but not on the starting defaulted share reads that wind-down as a
control-group improvement.

## (b) Restricted to the published 2021Q4 to 2025Q2 window, 247 cells

| row | coefficient, pp | winning cell | permutation p | n |
|---|---:|---|---:|---:|
| minimum | -0.5962 | conditioners eba_pre_share_pct, boom_hpi_15_21 and d_hh_debt_15_21, bank floor 3 | 0.04294 | 20 |
| maximum | +1.5519 | conditioner boom_hpi_15_21 alone, bank floor 3 | 0.00524 | 20 |

Holding the window at the values the paper published, and varying only the two
knobs the paper did sweep, the coefficient still spans 2.15 pp and is significant
at both ends with opposite signs.

## (c) Restricted to specifications carrying the starting share and a leverage or boom term, 3,456 cells

| row | coefficient, pp | winning cell | permutation p | n |
|---|---:|---|---:|---:|
| minimum | -0.6938 | conditioners eba_t0_share_pct, d_pre_pp and d_hh_debt_15_21, base quarter 2021Q4, end quarter 2024Q3, bank floor 3 | 0.07018 | 20 |
| maximum | +1.0937 | conditioners eba_t0_share_pct, hh_debt_gdp_2021 and d_hh_debt_15_21, base quarter 2021Q3, end quarter 2022Q1, bank floor 0 | 0.05814 | 25 |

This is the narrowest cut that still answers the question the earlier draft asked,
because it keeps only specifications that impose both pre-specified attacks. Even
here the coefficient spans 1.79 pp.

## (d) The whole derived space, rank scale, all 23,990 evaluated cells

| row | coefficient, rank units | winning cell | permutation p | n |
|---|---:|---|---:|---:|
| minimum | -3.2744 | conditioners d_pre_pp, hh_debt_gdp_2021 and policy_2021m12, base quarter 2021Q4, end quarter 2022Q3, bank floor 0 | 0.44554 | 24 |
| maximum | +13.8344 | conditioners d_pre_pp, hh_debt_gdp_2021 and d_hh_debt_15_21, base quarter 2021Q3, end quarter 2022Q1, bank floor 0 | 0.00017 | 25 |

## What the envelope does and does not establish

It establishes that the conditioned warned coefficient is not identified by this
design at the resolution the earlier draft claimed for it. It does not establish
that any particular cell is the right one, and it is not an argument that the
unconditional contrast is fragile: the unconditional contrast is certified
separately by attack A4 on a constant-composition bank panel and is not a member
of the conditioned family this envelope bounds.

The space is a lower bound on the true specification space. Limitations L1 to L6
of `candidate_space.py` are reprinted in `code/v2/envelope.log`; L3 applies to all
four dimensions, which are runtime-derived, and L4 applies to the bank floor,
which is continuous in principle and enumerated only at the values the data name.
