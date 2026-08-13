# UK-41 envelope check

Run 13 August 2026 with `_shared-tools/candidate_space.py` over the space derived from
this paper's own code. Script `code/v2/envelope_check.py`, console record
`code/v2/envelope.log`, machine output `code/v2/_envelope.json`. Levels are read off the
pipeline source; the enumerator refuses a hand-written list and it refused four of the
shapes this check was first written in, twice on unclaimed constructs and twice on
dismissal reasons it judged too short to be a judgement.

## What was on a star

The paper's surviving quantitative claim is K3 in `attacks/ATTACK-REGISTER-V2.md`, the
administrative-closure margin stated as a bounded null. Attack A9 adjudicated it
SURVIVES on a 2 x 3 grid: outcome (any SIRENE closure in the window, closure with the
parent legal unit also ceased) by control set (primary, 2016 to 2020 CatNat purge,
department purge). Six cells, spanning -2.4547 to +2.1838 per 1,000, with an upper
endpoint over the twelve intervals of +6.6877.

Everything else A9 held still, and four of the things it held still are things this
pipeline demonstrably varies elsewhere, one dimension at a time and never together:
the cohort (`06_g2_attack.py:177` loops over three), the clean-versus-all commune rule
(`06_g2_attack.py:125-126` calls the cohort builder both ways), the join concept
(`06_g2_attack.py:180` loops over the establishment and the seat commune) and the
matching rung (`06_g2_attack.py:130` runs a four-rung ladder). The horizon is a fifth,
fixed by `uk41_lib.WIN` at one, two and three years. Six cells crossed against nothing
is a star, and the arms of a star are not the corners of the product.

## Base-cell reproduction, before anything was enumerated

The base cell (`D_window=post`, `D_join=commune`, `D_cohort=flood2023`, `D_clean=True`,
`D_control=primary`, `D_outcome=any`, `D_rung=S3_full`) was recomputed through this
check's own statistic and compared with `results/v2/a9.json`. It reproduces the point
estimate -2.454716422322284 to an absolute difference of 0.000e+00, and the 400-draw
commune-cluster interval -7.172030426825327 to +1.8723024307615839 to a maximum
endpoint difference of 0.000e+00. The run aborts if either check fails.

## The space

Seven dimensions. The product is 1,440 cells; 672 are inadmissible, leaving 768
admissible cells, all 768 of which were evaluated (coverage 1.000, no cell skipped).

| dimension | levels | derived from |
| --- | --- | --- |
| D_window | pre, post, post_ext, post_1yr, pre_1yr | `uk41_lib.py:257`, the keys of the WIN map |
| D_join | commune, siege_commune | `06_g2_attack.py:180`, the exposure-column loop |
| D_cohort | flood2023, flood2022, drought2022 | `06_g2_attack.py:177`, the cohort loop |
| D_clean | True, False | `06_g2_attack.py:125`, `:126`, `:178`, the clean_only keyword |
| D_control | primary, purge1620, purgedept | `a9_closure.py:29`, the CTLSETS literal |
| D_outcome | any, restr | `a9_closure.py:28`, the OUTCOMES literal |
| D_rung | S0_raw, S1_size, S2_sector_size, S3_full | `06_g2_attack.py:130`, the matching ladder |

Two exclusion rules, both recorded with a closed-vocabulary kind and a written reason.
`pre_period_window` removes 576 cells as out_of_universe: WIN's `pre` and `pre_1yr`
entries end before the post window opens, so a cell on them measures the pre-period
placebo and not the post-window closure margin K3 is about.
`department_purge_below_the_declared_floor` removes 96 cells as degenerate: the
department purge leaves 483 control communes for the drought-2022 cohort, below
`a9_closure.py`'s own pre-declared floor of 2,000, so the matched control arm has no
denominator. No cell was excluded for being unfavourable, and the enumerator refuses a
reason that reads as a preference.

Sixty-five further varying constructs were found by the audit across the four audited
sources and each is dismissed with a reason in the script, from the INSEE
division-to-section nomenclature to the four BODACC opening-judgment columns of the
retired insolvency arm.

## MACHINE-READABLE EXTREMES (gate harvest)

The statistic is the matched establishment-closure excess per 1,000, exposed minus the
control rate direct-standardised to the exposed cell distribution, exactly as
`uk41_lib.point_estimate` computes it. Intervals are the 400-draw commune-cluster
bootstrap at the named cell.

| quantity | true extreme, per 1,000 | winning cell | cells | coverage |
|---|---:|---|---:|---:|
| closure excess, minimum over the full derived space | -24.9817 | D_window=post_ext, D_join=commune, D_cohort=flood2023, D_clean=True, D_control=purgedept, D_outcome=any, D_rung=S0_raw | 768 | 1.000 |
| closure excess, maximum over the full derived space | 25.3755 | D_window=post_ext, D_join=commune, D_cohort=flood2022, D_clean=False, D_control=purge1620, D_outcome=any, D_rung=S0_raw | 768 | 1.000 |
| closure excess, minimum inside the fully matched sub-space of 192 cells | -6.5948 | D_window=post, D_join=commune, D_cohort=flood2022, D_clean=True, D_control=primary, D_outcome=any, D_rung=S3_full | 192 | 1.000 |
| closure excess, maximum inside the fully matched sub-space of 192 cells | 8.5570 | D_window=post_ext, D_join=siege_commune, D_cohort=drought2022, D_clean=False, D_control=purge1620, D_outcome=any, D_rung=S3_full | 192 | 1.000 |

Intervals at the four named cells, and at the base cell for comparison:

| cell | point per 1,000 | 95 per cent commune-cluster interval |
|---|---:|---|
| base cell, A9's primary control on any closure | -2.4547 | -7.1720 to +1.8723 |
| full-space minimum | -24.9817 | -44.0932 to -7.0673 |
| full-space maximum | +25.3755 | +13.0589 to +34.4397 |
| fully matched minimum | -6.5948 | -11.3452 to -1.9293 |
| fully matched maximum | +8.5570 | +4.6775 to +12.1088 |

Written in the bracketed form, so that a paper quoting one of them as a bound over
the family is quoting an interval this envelope certifies: the base cell carries
(-7.1720 to +1.8723), the full-space minimum (-44.0932 to -7.0673), the full-space
maximum (+13.0589 to +34.4397), the fully matched minimum (-11.3452 to -1.9293) and
the fully matched maximum (+4.6775 to +12.1088).

## What the star would have published

A one-at-a-time star through the base cell touches 13 of the 768 evaluated cells, 1.69
per cent of the space. That star spans -10.1982 to +0.8316 per 1,000. The true minimum
lies outside it, lower by 14.7835, and the true maximum lies outside it, higher by
24.5439. Against A9's own six-cell grid, which spans -2.4547 to +2.1838, the true
minimum is 22.5270 lower and the true maximum 23.1917 higher.

The direction is unfavourable at both ends, which is what this programme has found
every time the product space was derived programmatically rather than walked.

## What this shows for the claim

A9's verdict stands where A9 made it. On the six cells A9 registered, with the two
resampling schemes A9 registered, every point estimate is at or below the +7.35
reference and the mapping returns SURVIVES. Nothing here re-adjudicates that, and the
envelope does not compute the two-scheme intervals A9's mapping needs.

What the envelope does establish is the scope of the sentence the paper may write. Over
the 768 admissible cells, 68 exceed the +7.35 reference and 34 fall below -7.35, so the
closure margin is not bounded near zero across the specification space; it is bounded
near zero on the six cells that were looked at. The paper therefore states the closure
margin as an envelope with winning cells, and states A9's six-cell result as what it is,
a result on six cells.

Three readings of the extremes matter and each is stated with its cell rather than as an
adjective. First, both full-space extremes sit at `D_rung=S0_raw`, the unmatched rung,
where nothing conditions on sector, age or commune size; the fully matched sub-space of
192 cells is four times tighter, at -6.5948 to +8.5570. That is a defence of the
matching, not of the bound. Second, both full-space extremes sit at
`D_window=post_ext`, the three-year window, which is the window that reaches closest to
the register vintage and is discussed under vintage displacement below. Third, the
fully matched maximum sits at `D_join=siege_commune`, so even after full matching the
seat join can put the closure margin above A9's reference where the establishment join
does not.

## Vintage displacement, which the envelope makes visible

Every window level of this space is dated from one SIRENE stock, the vintage of
2026-07-01, so a period label in this design is also a label on that vintage's recording
state. `code/v2/vintage_check.py` measures the two things that make the confound
concrete, and writes `results/v2/vintage.json`. Recorded closures run 1,096,324 in 2021,
1,047,521 in 2022, 1,288,601 in 2023, 1,511,641 in 2024 and 1,305,314 in 2025, with a
truncated 412,483 in the 2026 stub that ends at the vintage. And SIRENE dates a large,
highly variable share of closures onto 31 December: 227,303 in 2021, 83,620 in 2022,
335,802 in 2023, 507,391 in 2024 and 232,738 in 2025, a range of 7.98 to 33.57 per cent
of that year's closures. A window boundary in this design is therefore an out-of-time
displacement as well as a date, and the closure outcome's volume is set in part by an
administrative dating convention rather than by firm behaviour. That is the most
plausible mechanism behind the envelope's width at `D_window=post_ext`, and it is
offered as a mechanism, not as a licence to delete the cell.

## Limitations restated

The enumerator's own limitations apply and are printed in `code/v2/envelope.log`. The
ones that bite here are L1, that nothing outside the four audited sources
(`uk41_lib.py`, `06_g2_attack.py`, `a9_closure.py`, `lib_v2.py`) is visible, and L4,
that the age and commune-size band edges are continuous parameters enumerated only at
the values the code names, so D_rung's four levels understate the true matching family.
The space is a lower bound on the true specification space. No dimension here is
runtime-derived, and no source was added with the audit off.
