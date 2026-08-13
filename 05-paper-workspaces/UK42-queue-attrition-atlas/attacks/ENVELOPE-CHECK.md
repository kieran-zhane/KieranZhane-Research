# UK-42 envelope check

Run 13 August 2026 with `_shared-tools/candidate_space.py` over the space derived from
this paper's own code. Script `code/v2/envelope_check.py`, console log
`code/v2/envelope.log`, machine-readable output `code/v2/_envelope.json`. Dimensions are
read off `code/01_us_panel.py` and `code/02_ie_panel.py`. The enumerator refuses a
hand-written list and it refused this pipeline twice: once on the footprint loop, whose
tuple elements are runtime data frames rather than literals, and once on three varying
constructs that no dimension claimed.

## The statistic and its base cell

The quantity is the cross-design attrition ratio, the United States withdrawal rate over
the Irish exit rate at one cut. The published base cell is the paper's stated least
favourable defensible cut: the ISO-complete footprint, the signed-agreement stage, all
technologies pooled, horizon 3.1 years, the count basis, the loose Irish exit definition.

BASE-CELL REPRODUCTION, run before any enumeration was trusted. This file's own statistic
function returns a United States leg of 0.3563 and an Irish leg of 0.2143. Those are
identical, to the last printed digit, to `results/us_panel.json`
`C_committed_cif_from_ia.iso_complete.3.1.A_wd_aj` and to `results/ie_panel.json`
`tso_leg.attrition_loose_share[0]`. The quotient is 1.662622491833878 against the
pipeline's 1.662622491833878, a difference of 0.000e+00, and the paper printed it rounded
to 1.663. The reproduction is exact rather than approximate, so the envelope below is an
envelope around the pipeline's own number.

## The space

Six dimensions, 576 cells in the product, all 576 admissible, all 576 evaluated, coverage
1.000. No cell of this product is structurally impossible and none was excluded.

| dimension | levels | derived from |
| --- | --- | --- |
| D_horizon | 1.0, 2.0, 3.0, 3.1, 4.0, 5.0 | `01_us_panel.py:38`, the HORIZONS constant every cumulative incidence is read off |
| D_footprint | all_regions, iso_complete | the labels of the panel builder's own footprint loop, recovered from its tuple literals after the enumerator refused the loop |
| D_stage | q_date, ia_date | the start-date columns passed positionally to `cif_table`, read from the same syntax tree |
| D_basis | cap, count | the denominator bases passed positionally to `status_shares`, anchored on its `base == "cap"` switch |
| D_tech | pooled, Solar, Wind, Battery, Gas, Solar+Battery | the five types the committed-cohort loop names, plus the pooled level its all-technology callers use |
| D_ie_exit | LOOSE_EXIT, STRICT_EXIT | the two exit vocabularies `02_ie_panel.py:49-50` defines as module-level set literals |

Twenty-one further varying constructs were found by the audit and each is dismissed in the
script with a reason, from the workbook sheet name to the Irish name matcher's stopword
list. Five of the six dimensions are runtime-derived under limitation L3 and are flagged as
such in the report, because the enumerator has no extractor for a positional argument and
none for the union of two set literals.

A live-dimension guard runs before the extremes are read: every dimension must move the
statistic somewhere in the space or the run aborts. All six move it. This guard exists
because a dimension whose levels never reach the statistic pads the cell count while
bounding nothing.

## MACHINE-READABLE EXTREMES (gate harvest)

| quantity | true extreme over the full derived product space | winning cell | cells evaluated | coverage |
|---|---|---|---|---|
| cross-design attrition ratio, minimum over the whole product | 0.0000 | D_horizon=1.0, D_footprint=iso_complete, D_stage=ia_date, D_basis=cap, D_tech=Solar+Battery, D_ie_exit=LOOSE_EXIT | 576 | 1.000 |
| cross-design attrition ratio, maximum over the whole product | 11.1750 | D_horizon=5.0, D_footprint=iso_complete, D_stage=q_date, D_basis=cap, D_tech=Wind, D_ie_exit=STRICT_EXIT | 576 | 1.000 |

## What the star reached, and what it did not

A one-at-a-time star through the base cell touches 15 of the 576 evaluated cells, 2.60 per
cent of the space. Its range is 0.0401 to 4.9902. The true range is 0.0000 to 11.1750.
Both true extremes lie outside the star: the minimum by 0.0401 and the maximum by 6.1848.

The published figure is worse served than that comparison suggests, because the paper did
not publish the star's own maximum either. It published 1.66 as the cut that most preserves
a gap. The true maximum of 11.1750 sits 9.5124 above it. A quantity whose published least
favourable reading is 1.66 and whose true admissible range runs from 0.0000 to 11.1750
cannot carry a claim about queue design in either direction, and the paper no longer makes
one.

## Relation to attack A3

A3, registered independently in `ATTACK-REGISTER-V2.md` Part 2 and run before this
envelope, enumerated a wider grid: eleven footprints including each region separately,
seventeen technologies, eight horizons, 5,216 cells of which 1,760 are stage-matched. It
reached a stage-matched point ratio of 15.8868 at footprint MISO, technology Other, horizon
1.0, capacity basis, strict Irish definition. The envelope above is confined to the
dimensions and levels the pipeline's own source carries, so it is a lower bound on the
dispersion A3 measured, and the two agree in direction and in the identity of the
dimensions that drive the spread: the Irish exit definition, the technology and the stage.

Nothing in either exercise identifies a design effect. Both show that the cross-design ratio
is a property of the cut.
