# UK-7 protocol v2 run record (ANALYST)

Run 2026-08-06. Register: `attacks/ATTACK-REGISTER-V2.md` (append-only, not edited).
Code: `code/v2/`. Machine-readable output: `results/v2_results.json`.
Shared venv, `SEED=0`, Python only, public data only. No intermediate written to `results/`
exceeds 50 MB (the single output file is 31 KB).

Every attack's two positive controls were built and run **before** any real-data statistic.
Attacks failing either control are reported as INADMISSIBLE and their claim as UNTESTED,
which is not the same as true.

## 0. Pipeline reproduction, before attacking

The v2 machinery reproduces the paper's own headline cell exactly:

| quantity | window | attribution | carve-out | price | index | premium |
|---|---|---|---|---|---|---|
| `divide_by_2` | delivery-year start | 454/1075 | none | hourly IMRP | median | **£40.48165866 m** |

against the published `ar3_premium_by_plant.csv` sum of £40.48165866 m, a gap of
2.1e-14. The same cell under the other quantity convention returns **£80.96331733 m**.
The arithmetic in the paper is not in question anywhere in this run.

## 1. Control ledger

| attack | claim-FALSE case | returned | claim-TRUE case | returned | admissible |
|---|---|---|---|---|---|
| A1 | AR2-HRN-206 2025, daily output thinned 1-in-6 | LF 0.0690, OVERTURNED | same unit unthinned | LF 0.4329, SURVIVES | yes |
| A2 | price set to the indexed strike, true premium 0 | 0.0 in all 2,160 cells, OVERTURNED | synthetic 100 MW x 1,000 h, true £4.000 m | **4.0 to 8.0**, OVERTURNED | **no** |
| A3 | AR2, n=16 | 9,956 rows, 27,096,880 MWh, OVERTURNED | AR7, n=211 | 0 rows, SURVIVES | yes |
| A4 | manuscript with 3 numerals shifted 0.1 | exactly those 3 flagged, OVERTURNED | text printed from the CSVs | 38 checked, 0 flagged, SURVIVES | yes |
| A5 | 2023 IMRP | up to 8 episodes, OVERTURNED | 2023 IMRP made positive | 0 episodes, SURVIVES | yes |
| A6 | constant weights, cov identically 0 | -1.4e-12 per cent, OVERTURNED | zero price trend, concentrating weights | min 98.50 per cent, SURVIVES | yes |
| A7 | 1 GWh outlier endpoint | range 0 by 5 GWh, OVERTURNED | all cells above 1,000 GWh | 133.0 flat, SURVIVES | yes |

Six of seven attacks are admissible. A2 is not, and is reported below as inadmissible
rather than by its result.

## 2. A1. The metered basis of the headline premium. **OVERTURNED**

Registered condition: OVERTURNED if the implied load factor of any REPD-Operational AR3
plant in a full year falls below 0.195, or if the median of
`max(quantity)/generationCapacity` over the 20 AR3 BM Units is below 0.60.

Null rebuilt from raw: settled offshore CfD units, contracted MW > 50, 2024 n=23
(min 0.170, p10 0.203, median 0.412), 2025 n=24 (min 0.195, p10 0.231, median 0.429).

Seagreen is the only REPD-Operational AR3 plant. Implied load factor, full calendar years:

| year | pipeline convention (registered) | plant output vs nameplate, no divide (most generous) |
|---|---|---|
| 2023 | 0.0327 | 0.1548 |
| 2024 | **0.0301** | 0.1427 |
| 2025 | 0.0356 | 0.1684 |

Every variant of the numerator and denominator pairing falls below 0.195. Second statistic:
median `max(quantity)/generationCapacity` over the 20 BM Units is 0.110 under the pipeline
convention and 0.221 without the divide, both below 0.60. Both limbs fire.

**What is actually wrong.** The B1610 `quantity` field is energy in MWh per settlement
period, not power in MW. `code/02_clean.py` line 167 sets `mwh = quantity / 2`, which halves
every AR3 metered volume. The diagnostic is a hard ceiling: Seagreen's simultaneous
plant-level maximum is 536.27 in raw units, with 32 settlement periods inside 1 per cent of
it. Read as MW that ceiling is 0.4989 of the 1,075 MW REPD nameplate; read as MWh per
settlement period it is **0.9977** of nameplate. A wind farm's output distribution is capped
at its export capacity, not at exactly half of it. Settled offshore units above 300 MW reach
a peak daily load factor with a median of 0.981, so real farms do touch capacity.

Consequence: on the paper's own inputs the vintage premium is **£80.96 m**, not £40.5 m.
The abstract, the highlights, Table 2, Table A3, Figure 6, section 6.1, section 7.3 and the
conclusion all carry the halved number.

Second, separate point. Even doubled, Seagreen's implied load factor is 0.14 to 0.17 against
a settled-offshore null whose 2025 minimum is 0.195. Part of that gap is real curtailment
(the raw profile sits on flat set-points for long runs), but the paper cannot describe
£40.5 m as a *measurement* of what the vintage earned while its own metered basis is a
factor of two out and unbenchmarked. Referee 3's order-of-magnitude objection, recorded as
the referee being wrong, was directionally right.

## 3. A2. The premium bound. **INADMISSIBLE, claim UNTESTED**

Claim-FALSE control passes: with the price set to each plant's own indexed strike the grid
returns 0.0 in all 2,160 cells.

Claim-TRUE control fails. On a synthetic plant of constant 100 MW output over exactly 1,000
hours at £100 against a £60 indexed strike, the true premium is £4.000 m and the registered
bound is £3.80 m to £4.20 m. The grid returns exactly two values, **4.0 and 8.0**. It is
invariant to window, attribution, carve-out, price series and indexation, as the register
expected; the entire spread comes from the quantity-convention dimension, which moves the
answer by exactly 2. Running the synthetic under the opposite anchoring of the raw field
returns 2.0 and 4.0, the same 2:1 failure.

The register's own words apply: "if the grid manufactures spread on a case with none, it is
measuring its own conventions". The quantity convention is not a convention, it is a unit
fact, and A1 has now determined which value it takes. **"Bounded £40.5-66.4 m" is UNTESTED.**
An amendment pinning the quantity convention would make A2 admissible; that is for the
ADVERSARY, not for this run.

## 4. A3. "Never activated". Three verdicts

| sub-claim | statistic | verdict |
|---|---|---|
| "none of the 22 AR3 contracts has activated" | identity join, exact and on the `AR3-` prefix, returns **0 rows**, 0 MWh | **SURVIVES** |
| "an entire auction vintage has **declined** its contract" | deferrable **9 of 22 = 0.409** contracts, **0.494** of 5,774.82 contracted MW | **OVERTURNED** (below 0.75) |
| unqualified tense of "has never activated" | snapshot 2026-07-16, earliest Pre-Start expected start 2026-07-31, gap **15 days** | **WEAKENED**, must be dated |

The join is now an identity test, not a label-string test, and it passes its own controls:
AR2 returns 9,956 rows and 27.1 TWh, AR7 returns nothing. The activation claim is certified.

What fails is the word *declined*. Nine contracts could have activated and did not: Dogger
Bank A (3), Dogger Bank B (3), Seagreen (3). The other thirteen could not: Dogger Bank C has
no registered BM Unit at all, Sofia's three contracts have cumulative metered output of
-138.6 MWh against a 1 per cent threshold of 31,886 to 53,962 MWh, four are Terminated and
three are pre-MDD Remote Island Wind with expected starts in 2028 to 2030. "An entire 2019
vintage, 5,454 MW, has declined to start" attributes a choice to contracts that are dead,
unbuilt, or not yet generating.

## 5. A4. Manuscript against the results object

Traceability, "every number in the text traces to a named CSV in the analysis folder":
**OVERTURNED**. Of 311 decimal numerals checked in the abstract, section 6 and section 7,
**19 distinct** match no value in any `data/processed/analysis/*.csv` at their own printed
precision: 40.5, 62.4, 17.1, 17.2, 12.2, 133.50, 5,454.0, 234.6, 86.2, 566.9, 30.4, -6.6,
44.9, 49.2, 51.1, 60.1, 63.4, 65.9, 73.4. They are not wrong; they are derived at the point
of writing (rounded sums, register capacity totals, portfolio-level top-up shares, the
133.50 span) and a reader cannot find them in a named CSV. The condition is 3 or more.

Two named reads resolve **in the paper's favour**:
- the £40.5 m headline equals the unrounded per-plant sum, 40.48166, to within £0.018 m,
  inside the £0.05 m tolerance: SURVIVES;
- the AR2 first-half-2026 gap is **4.732985** in `realized_strike_vs_reference.csv`, so the
  manuscript's +£4.73 is right and Referee 2's +4.78 verification record was wrong.

## 6. A5. The six-hour rule. **WEAKENED**

12-cell detector grid, episodes in the financing years:

| series | 2017 | 2018 | 2019 |
|---|---|---|---|
| hourly IMRP (all 4 cells) | 0 | 0 | 0 |
| MID hourly, volume-weighted (all 4 cells) | 1 | 0 | 1 |
| MID at settlement-period resolution, runs >= 12 (all 4 cells) | 1 | 0 | 1 |

The contractually specified series returns zero in every cell, so the claim is not
overturned. Every one of the eight MID cells returns a qualifying episode in 2017 and again
in 2019, so the unqualified "never once triggered" must be restated as series-specific in the
abstract and the highlights. The 2025 count reproduces exactly: 10 episodes on the pipeline's
own cell, matching the paper's 111 hours.

## 7. A6. "The decline runs through the covariance". **OVERTURNED, both technologies**

The paper's own cell reproduces: offshore **98.26** per cent (paper 98), onshore **80.89**
per cent (paper 81), at start 2019, end 2025, 2022 excluded, simple time-average IMRP
baseline, OLS slope.

Over the 513 admissible cells the share is not a stable quantity:

| technology | min | max | share of cells below 50 pc | median | IQR | material subset* |
|---|---|---|---|---|---|---|
| Offshore Wind | -466,872 pc | 289,692 pc | **18.1 pc** | 101.8 | 81.5 to 120.2 | 13.3 to 136.8 (341 cells) |
| Onshore Wind | -24,444 pc | 10,562 pc | **8.2 pc** | 76.4 | 67.0 to 144.5 | -654 to 597 (458 cells) |

\* cells whose capture-ratio trend is at least 0.002 a year, about a fifth of the reported
offshore trend, so the ratio's denominator is not near zero.

Both the minimum-below-50 condition and the 40-point range condition fire. The failure is
structural: the share is a ratio of two fitted trends whose denominator is small by
construction, so it is not bounded, changes sign, and is not a decomposition share outside
the neighbourhood of the paper's chosen cell. The underlying qualitative statement, that the
concentration term is what moves while the price term sits near 0.985, is visible in every
cell; the two percentages are not defensible as stated.

## 8. A7. The moneyness range. **SURVIVES**

| threshold GWh | 0 | 1 | 5 | 10 | 50 | 100 | 250 | 500 | 1000 | 2500 |
|---|---|---|---|---|---|---|---|---|---|---|
| range £/MWh | 133.50 | 133.50 | 133.50 | 133.50 | 133.50 | 133.50 | **133.50** | 118.87 | 118.87 | 118.87 |

The overturn floor of 100.13 is never reached at or below 500 GWh, and the 250 GWh cell
returns 133.50 against a weaken floor of 120.15. The claim is certified as registered.

For the record, the range survives only because AR4's 257.9 GWh clears the 250 GWh bar; at
500 GWh the lower endpoint becomes AR2 and the range falls 11 per cent. The generation-
weighted standard deviation of the 2025 gap is £52.96/MWh. The body's own caveat, that the
-2.95 endpoint is 0.95 per cent of the fleet and 100 per cent solar, belongs in the abstract
even though the registered test does not compel it.

## 9. Claim-level tally

| # | claim | verdict |
|---|---|---|
| 1 | measured £40.5 m merchant premium from metered output | **OVERTURNED** (A1) |
| 2 | premium bounded £40.5-66.4 m | **UNTESTED** (A2 inadmissible) |
| 3 | none of the 22 AR3 contracts has activated | **CERTIFIED** (A3) |
| 4 | an entire vintage has declined its contract | **OVERTURNED** (A3) |
| 5 | unqualified "has never activated" | **WEAKENED**, date it (A3) |
| 6 | every number traces to a named CSV | **OVERTURNED** (A4) |
| 7 | six-hour rule never once triggered 2017-2019 | **WEAKENED**, series-specific (A5) |
| 8 | 111 h across 10 episodes in 2025 | **CERTIFIED** (A5) |
| 9 | decline runs through the covariance, 98 pc / 81 pc | **OVERTURNED** (A6) |
| 10 | 2025 gaps run +130.55 to -2.95 under one template | **CERTIFIED** (A7) |

Three certified, one untested, four overturned, two weakened.

## 10. Withdrawal sweep

`40.5` and `66.4` survive in `MANUSCRIPT.md`, `RESULTS.md`, `BLOCKERS.md`,
`manuscript/cover-letter.md`, `manuscript/response-to-reviewers.md`. `declined its contract`
and `declined to start` in `MANUSCRIPT.md`. `never once triggered` in `MANUSCRIPT.md`,
`RESULTS.md`, `manuscript/response-to-reviewers.md`, and `manuscript/visual-abstract.py`.
`98 %` and `81 %` in `MANUSCRIPT.md`, `RESULTS.md`, `BLOCKERS.md`,
`manuscript/response-to-reviewers.md`. `traces to a named CSV` in `MANUSCRIPT.md`.

The journal-formatted `manuscript/UK07.docx` is binary and is missed by a text grep. Its
extracted body carries `40.5` 13 times, `66.4` 6 times, `declined its contract` twice,
`never once triggered` twice, `98 %` and `81 %` four times each, and the traceability
sentence once. It must be rebuilt, not edited.

## 11. Deviations from the register as written

1. **A2 claim-true control, two anchorings.** The register does not say which unit the
   synthetic raw field is written in. It was run both ways (raw field as MW per settlement
   period, and as MWh per settlement period). It fails identically: 4.0 to 8.0, and 2.0 to
   4.0. The failure is not an artefact of the anchoring.
2. **A4 matcher.** Implemented at scale 1, sign-insensitively, against every value in
   `data/processed/analysis/*.csv`, because those files already carry the manuscript's own
   units (GBPm, GBP/MWh, GWh, MW, `*_pct`, ratios). Numerals restricted to decimals,
   excluding markdown heading numbers and Section/Table/Figure/Appendix cross-references.
   Integers without a decimal point (counts, years, "98 %") are therefore not tested, which
   is conservative in the paper's favour.
3. **A4 claim-false control, choice of the three numerals.** The register does not name
   them. They were taken as the first three distinct matched numerals in the abstract. The
   first implementation drew them from section 6 and picked up `-0.1`, whose 0.1 shift lands
   on 0.0, a value present in the CSVs and so not an error any checker could detect.
4. **Carve-out masks** are defined on the contractual hourly IMRP in every A2 cell, as
   `code/03_analysis.py` does, rather than on each cell's own price series.
5. **A6 controls** are run on a synthetic panel that carries a large constant-generation
   ballast technology, so that all three baselines (simple time average, volume-weighted MID,
   fleet-generation-weighted) coincide. The last two are otherwise undefined on a synthetic
   panel and would rescale the relative price by a year-specific constant, destroying the
   construction the control depends on.
6. **A1 statistic (i)** is reported under the register's literal pairing (attributed MWh over
   plant nameplate) and under two more generous pairings (attributed over contracted, plant
   output over nameplate). All three fall below 0.195, so the reading does not turn on the
   ambiguity.
7. **A5 `mid_sp_runs_ge12`** uses runs of at least 12 consecutive settlement periods, per the
   register; episodes are assigned to the calendar year of the run's start, as the pipeline
   does.

## 12. Inherited-defect check

The register's Part 2 found no shared code. Confirmed in this run: `code/v2/` reads only this
workspace's `data/raw` and `data/processed`, and nothing under `_shared-credit-data/` or
`_shared-infrastructure/` is imported by `code/01` to `code/04`. The UK-M1 to UK-M4
`assign_regime` failure mode has no analogue here.

The undiversified single-vendor exposure the register warned about is exactly what A1 hit.
One Elexon B1610 pull, reached by a name-based BM-Unit identification, with no second
measurement of the headline anywhere in the paper, carried a unit error through to the
abstract. The generic lesson for batch B: a quantity that is measured once, sensitivity-
tested only in directions that raise it, and never compared with anything outside its own
pipeline, is not a measurement.
