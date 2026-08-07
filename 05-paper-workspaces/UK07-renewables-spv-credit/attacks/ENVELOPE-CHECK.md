# UK-7 envelope check and arithmetic settlement (ANALYST, repair stage)

Run 2026-08-07. This stage measures; the manuscript is not edited here.
Working scripts: scratchpad `uk07_arith.py`, `uk07_envelope.py` (panels rebuilt from
`data/raw/` only; no parquet intermediate and no analysis CSV used as an input; the
published `ar3_premium_by_plant.csv` read at the end as a comparison target only).
Shared venv, `SEED=0` immaterial (no randomness). Tool:
`_shared-tools/candidate_space.py` v1.0.

---

## Part 1. The arithmetic. The headline is a factor of two out; £80.96 m is right

### 1.1 Verdict

The AR3 deferral premium on the paper's own definitions (delivery-year window,
nameplate attribution, hourly IMRP, median CPI factor, no carve-out) is

**£80.9633 m, not £40.5 m.**

The abstract, highlights, introduction, Table 2, Table A3, sections 6.1, 7.3 and 9,
the cover letter, the response to reviewers, Figure 6, the visual abstract and the
docx all carry the halved number.

### 1.2 Cause

`code/02_clean.py` line 167:

    df["mwh"] = df["quantity"] / 2.0

on the docstring premise that "B1610 `quantity` is the metered output level in MW for
the settlement period". It is not. In the Elexon Insights API B1610 stream the
`quantity` field is metered energy in MWh per half-hour settlement period. Every
metered volume is therefore halved, and the premium is linear in metered volume.

### 1.3 Evidence, from the raw file alone

The unit fact is established by the data's own ceiling, recomputed independently in
this run from `data/raw/elexon_b1610_ar3.csv` (891,880 rows, 20 BMUs, 2022-07-13 to
2026-07-09):

1. **Plant-level ceiling.** Seagreen (the one REPD-Operational AR3 plant, nameplate
   1,075 MW) has a plant-level simultaneous maximum, summing its six BMUs per
   settlement period, of **536.27** raw units, with 32 settlement periods within 1
   per cent of it and **zero periods above 537.5** in four years. 537.5 MWh is
   exactly what 1,075 MW exports in half an hour. Read as MWh per settlement period
   the ceiling is 0.9977 of the physical cap; read as MW it is a hard ceiling at
   0.4989 of nameplate, which no operating wind farm has.
2. **Per-BMU ceilings.** T_SGRWO-4 max 68.353 = 0.976 of half its 140 MW registry
   capacity; T_SGRWO-5 145.846 = 0.972 of half 300 MW; T_DBBWO-1 144.170 = 0.954 of
   half 302.4 MW. Three independent units of different sizes all ceiling just under
   `generationCapacity x 0.5`, the signature of a half-hour energy field.
3. **Settled comparator.** In the LCCC settlement panel, which is unambiguously MWh,
   the 14 settled offshore units above 300 MW reach a median peak daily load factor
   of **0.981** (minimum 0.850). Real GB offshore farms do touch nameplate; a fleet
   that never exceeds half of it over four years is not a physical reading.
4. **Not a coverage artefact.** Settlement-period coverage from each plant's first
   record is 1.000 in every full plant-year (0.9945 in 2026, which ends 9 July).
   Nothing is missing that the divide could be compensating for.

### 1.4 Independent recomputation, raw inputs only

Rebuilt from raw: hourly IMRP (88,008 rows), CPI factor path (median settled
`Strike_Price / awarded_2012` per day, forward-filled; 1.3915 on 2025-01-01),
AR3 strikes and capacities verified against `lccc_auction_outcomes.csv`
(Seagreen Phase 1 and Doggerbank B £41.611 DY2024; Doggerbank A and Sofia £39.650
DY2023), plant-hour output from the raw B1610 file.

| convention | Seagreen | Dogger Bank A | Dogger Bank B | Sofia | vintage total |
|---|---|---|---|---|---|
| `quantity/2` (paper) | 18.9246 | 18.5879 | 2.9701 | -0.0010 | **40.4817** |
| `quantity` as MWh/SP | 37.8493 | 37.1758 | 5.9402 | -0.0020 | **80.9633** |

The first row reproduces the published `ar3_premium_by_plant.csv` sum of
40.48165866 to eight decimals, so the paper's arithmetic is internally exact and the
entire error is the single unit constant. The doubling is exact because the premium
is linear in volume.

**What changes and what does not.** Per-MWh quantities are ratios of two halved
numbers and are invariant: capture prices (86.72 / 74.73 / 91.06), indexed strikes
(59.21 / 56.89 / 61.35) and the per-MWh premium range (17.85 to 29.71) all stand.
What doubles: every premium in £m, and every attributed volume. Corrected Table 2
under the paper's own conventions:

| plant | attributed GWh | premium £m |
|---|---|---|
| Seagreen | 1,375.9 | 37.85 |
| Dogger Bank A | 2,083.1 | 37.18 |
| Dogger Bank B | 199.9 | 5.94 |
| Sofia | -0.3 | -0.00 |
| vintage total | | **80.96** |

Note the per-plant ordering flips: Seagreen, not Dogger Bank A, is the largest
contributor. Prior-run corollary (v2 A1): Referee 3's order-of-magnitude objection,
recorded in `RESULTS.md` 9.8 as the referee being wrong, was directionally right.

### 1.5 Every carrier of the halved numbers found in this run

- `manuscript/MANUSCRIPT.md`: abstract (40.5 and the bound), highlights bullet 1,
  section 1 (40.5, bound), section 6.1 prose (40.5, 41.1, 62.4, by-year 0.0 / 4.7 /
  17.1 / 18.7, Sofia -0.1 GWh), Table 2 (GWh and £m columns, total 40.5), the bound
  paragraph (66.4), section 7.3 (40.5, bound), section 8 limitation 4 (bound),
  section 9 (40.5), Table A3 (every cell and the total row).
- `RESULTS.md`: section 9.3 block (40.5, 41.1, 62.4, by-year, 66.4, bound), section
  9.8 row 3, Figure 6 caption entry.
- `BLOCKERS.md`: item on the attribution bound (40.5, 66.4).
- `manuscript/cover-letter.md`: "40.5 million pounds, bounded 40.5 to 66.4".
- `manuscript/response-to-reviewers.md`: five instances of 40.5, including the
  "Rebutted... two orders of magnitude" reply to R3, which must itself be rewritten.
- `manuscript/UK07.docx`: 13 instances of 40.5 and 6 of 66.4 in the extracted body
  (v2 run record section 10); rebuild, not edit.
- `figures/Figure_6_ar3_premium.png` and `manuscript/visual_abstract.png`: both
  rendered from the halved CSVs (`04_figures.py`, `visual-abstract.py` panel 3).
- `data/processed/b1610_ar3.parquet` (`mwh` column), `data/processed/analysis/
  ar3_premium_by_plant.csv` and `ar3_premium_by_plant_year.csv` (premium and GWh
  columns): regenerate after fixing `02_clean.py`.
- The cause itself: `code/02_clean.py` line 167 and its docstring.
- `results/v2_results.json` records both values as attack output; leave as record.

---

## Part 2. The envelope. The published bound fails in both directions

### 2.1 Space derivation

Derived with `_shared-tools/candidate_space.py` from the paper's own code, levels
read off the source by extractors, no hand-written list:

- sources: `code/v2/a2_premium_factorial.py` (sha256 194120b9...) and
  `code/v2/common.py` (sha256 a4fb8076...), both audited.
- dimensions (grid): `D_window` 6, `D_carve_out` 3, `D_price_series` 3,
  `D_indexation` 5, `D_attribution` 4, `D_quantity` 2. Full product **2,160**.
- one admissibility rule, kind `not_published`: the `divide_by_2_MW_to_MWh` level
  requires B1610 `quantity` to be average power in MW, a field the source does not
  publish; the ceiling evidence in Part 1 pins the unit as MWh per settlement
  period. Excludes 1,080 cells. **Admissible cells: 1,080**, all evaluated (the
  1,080 divide-by-2 cells are each exactly half their no-divide twin, so the halved
  space is reported alongside for reference).
- the anti-under-enumeration audit flagged 13 varying constructs; each was claimed
  by a dimension or dismissed with a recorded reason (pandas plumbing, the A2
  control harness, the four-plant aggregation index). Strict build passes.
- the statistic evaluated in every cell is the abstract's quantity, the vintage
  total premium in £m, computed by this run's own raw-input implementation, which
  reproduces the paper's published arms exactly before the envelope is read
  (base 40.48165866; carve-out 41.0975; full window 62.3586; unity 66.3676; all
  under the paper's own halved convention).

### 2.2 True extremes, with winning cells

Over the 1,080 admissible cells (unit pinned, correct MWh reading):

| extreme | value £m | winning cell |
|---|---|---|
| minimum | **0.0000** | window=register_expected_start, carve=none, price=imrp_hourly, index=median, attribution=nameplate |
| maximum | **242.2828** | window=earliest_metered, carve=zero_all_negative_hours, price=imrp_hourly, index=q25, attribution=unity |

Distribution: q25 61.49, median 88.88, q75 125.10, p95 232.07. The corrected base
cell, £80.96 m, sits at the 39th percentile of its own admissible space.

The minimum is an exact zero across all 180 register_expected_start cells, and only
those: every register expected start (Sofia 2026-07-31, Seagreen 2026-09-30, Dogger
Bank A 2026-11-30, Dogger Bank B 2027-01-01) postdates the end of metered data
(2026-07-09), so under the register's own window convention the deferral window is
empty and the premium is zero by construction. That cell is admissible, not
degenerate by rule: it says the measured premium depends on a window convention
under which the deferral has not yet begun. Excluding those 180 empty-window cells,
the floor is **£51.39 m** at (delivery_year_plus1, none, mid_halfhourly_volume_
weighted, q75, contracted_over_registry_gencap).

Per-window structure of the admissible space (£m):

| window | min | max |
|---|---|---|
| register_expected_start | 0.00 | 0.00 |
| delivery_year_plus1 | 51.39 | 108.83 |
| delivery_year_end | 51.43 | 109.02 |
| delivery_year_start | 59.31 | 143.83 |
| first_material_output | 81.19 | 242.07 |
| earliest_metered | 81.29 | 242.28 |

### 2.3 Against the published bound

The manuscript publishes "bounded £40.5-66.4 m". That bound was three sensitivity
arms from the base cell (carve-out 41.1, full window 62.4, all-Seagreen 66.4), all
pointing upward, with the base case itself as the floor; the v2 register (P9)
already recorded that the design could not produce a number below its own base.

- **In the paper's own halved units** the full 2,160-cell space spans
  **[0, 121.14]**: the published floor fails from below (0 < 40.5) and the
  published ceiling fails from above (121.14 > 66.4). The bound fails in both
  directions in the units the paper itself used.
- **In correct units** the admissible space spans **[0, 242.28]**. 739 of 1,080
  cells (68.4 per cent) exceed the published ceiling; 180 (16.7 per cent, the
  empty-window zeros) sit below the published floor; **only 161 cells (14.9 per
  cent) lie inside the published bound**.
- A one-at-a-time star through the corrected base cell touches 17 of 1,080 cells
  (1.6 per cent) and spans [0, 132.74]; the true maximum lies outside it by
  £109.5 m. Even the corrected version of the published ceiling (unity
  attribution, 2 x 66.37 = 132.74) is exceeded by 83 per cent at the true maximum.

**Programme defect confirmed here, in both directions.** The true extremes sit
outside the published range, and the understatement is worst on the high side, the
direction unfavourable to the paper's "modest in absolute terms" framing.

One derived level carries the same unit error the arithmetic does: the
`contracted_over_observed_peak` attribution 454/536.27 = 0.847 treats the half-hour
energy maximum as a MW peak. Restated with the true observed peak in MW
(2 x 536.27 = 1,072.5, so 454/1,072.5 = 0.4233, within 0.3 per cent of the
nameplate share), the admissible extremes are unchanged at [0, 242.28], because
neither winning cell rides on that level.

### 2.4 What an honest replacement claim looks like

Not for this stage to write into the manuscript, but the measurement the space
supports is: on the paper's stated conventions the vintage premium is £80.96 m;
across every admissible combination of the six coded conventions it ranges from £0
(a window convention under which the deferral has not begun) to £242.28 m (widest
window, carve-out applied, q25 indexation, all-Seagreen attribution), with the
stated-convention figure at the 39th percentile. "Bounded £40.5-66.4 m" is not
retrievable from the space under either unit reading and must be withdrawn
everywhere listed in 1.5.

---

## Part 3. What this run does not settle

1. **The low implied load factor stands as an open question.** Even at the correct
   unit, Seagreen's full-year plant load factors are 0.14 to 0.17 against a settled
   offshore null minimum of 0.195 (v2 A1). Coverage of the pull is complete, so the
   gap is real output behaviour (curtailment, phased CfD-unit metering scope, or
   both), not missing rows; the paper's description of the premium as a measurement
   still needs the benchmark caveat A1 imposed.
2. **A2 remains formally UNTESTED in the register.** The register's A2 grid was
   ruled inadmissible because its claim-TRUE control failed on the quantity
   dimension. This run pins that dimension as a unit fact with an admissibility
   rule and evidence; the ADVERSARY should amend the register (append-only) to
   re-admit A2 under the pinned unit, for which this file is the working.
3. **Tool limitations L1 to L6 apply** as printed in the space report: the six
   dimensions are those the paper's own code names; continuous alternatives (other
   CPI estimators, other attribution ratios) make the true space larger, so the
   envelope is a lower bound on specification uncertainty.
4. The other v2 verdicts (A3 "declined" wording, A4 traceability, A5 series-specific
   restatement, A6 covariance percentages, A7 abstract caveat) are untouched by this
   run and still need repair.
5. The submission gate was not run; nothing here is a clearance.
