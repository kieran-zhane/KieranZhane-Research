# UK-16 RESULTS - the arrears to possession wedge, named, attacked and dated (G1 and G2)

Every number below is computed by the pipeline in `code/` from the real downloaded files
recorded in `data/raw/MANIFEST.md`. Nothing is estimated, assumed or carried forward from
Stage 0, including the Stage-0 numbers themselves, which are recomputed here.

Scripts, all SEED=0 and deterministic, run in order:
`01_crosswalk.py` (1.3s, the mechanised local-authority boundary crosswalk),
`02_covariates.py` (3.0s, the G1 covariate layer),
`03_headline.py` (0.6s, the named statistic),
`04_attack.py` (0.4s, the attack),
`05_support.py` (1.6s, supporting findings),
`9x_redteam_fixes.py` (2s, the review-round recomputations; see the Red-team
corrections section below).
Shared modules: `mlar.py` (the footnote-stripping MLAR table 1.7 reader), `geo.py` (one
definition of the harmonised geography), `odsread.py` (the standard-library ODS reader).
Machine-readable outputs: `results/crosswalk.json`, `results/covariates.json`,
`results/headline.json`, `results/attack.json`, `results/support.json`,
`results/redteam_fixes.json`.

The full pipeline re-runs end to end in about eight seconds and produced byte-identical
JSON on a second run, checked by diff.

---

## Round 2: protocol v2 adjudication and the envelope check (2026-08-06 to 2026-08-08)

The paper went through the programme's protocol v2 (attacks/ATTACK-REGISTER-V2.md, run
recorded in attacks/V2-RUN.md, code in `code/v2/`, machine output
`results/v2_results.json`, byte-identical on a second run) and the envelope check
(attacks/ENVELOPE-CHECK.md, `code/v2/envelope_check.py`, machine output
`code/v2/_envelope.json`; 102 published cells reproduced to within 0.0015 before any
extreme was trusted). Verdicts, mechanical against bars registered in advance:

| attack | target | verdict |
|---|---|---|
| V2-A1 perimeter move at 2016Q1 | segment contrast straddling the boundary | UNDERPOWERED, terminal; both substantive OVERTURNED routes fired |
| V2-A2 truncated factorial | the published least-favourable floors | OVERTURNED |
| V2-A3 dispersion-aware intervals | separation of the published pooled series | SURVIVES |
| V2-A4 2025Q2 reclassification | stability of the terminal-year segment set | OVERTURNED |
| V2-A5 incidence timing | attribution to conduct instruments | WEAKENED |

Consequence, applied throughout this file and the manuscript: the segment/perimeter
claim set (regulated least favourable 2.55x and pooled 3.82x against non-regulated
pooled 0.98x, plus the incidence sentences) is WITHDRAWN; the mix-standardised chain
(1.40x named convention, 1.22x on the lagged 4-quarter window) is WITHDRAWN with it;
and the paper is reframed as a measurement paper on the section C aggregate, which is
invariant to the A/B boundary (A plus B equals the published C total on all six count
items in all 77 quarters). Key round-2 numbers, winning cells printed:

- 2016Q1 boundary move, measured in the series the claim uses: the regulated share of
  arrears cases steps from 0.6235 to 0.7109 in one quarter, 25.55x the derived noise
  floor; 12.3 per cent of the post-move regulated arrears denominator arrives in the
  move quarter (13.7 per cent on the move-quarter denominator). The loan-count share
  the round-1 break test used moves only 2.44x its floor, which is why that test saw
  nothing; its no-break conclusion is withdrawn. The possession-case step is 1.67x.
- Straddle against label-stable: rho (regulated over non-regulated compression,
  identical flow-matched estimator) is 3.88 pooled 2023-25 against 2009 (3.75 for
  2025) straddling the move; 1.48 within the pre-move window (2007 against 2014, cut
  w4l0); 1.91 within the post-move window (2017 against 2024; least favourable cut
  w4l4, 1.78). Straddle over best label-stable: 2.04.
- Power on the label-stable contrast: quasi-Poisson phi 80.62 (section A) and 33.57
  (section B) on the post-2016 window; SE(log rho_post) 0.2341 against the 0.20
  allowance; governing bound ratio 2.50 against 2.20; Poisson-only SE 0.0314, so
  counts-only intervals on this table are about 7.5x too narrow. UNDERPOWERED is
  terminal and may not be read as SURVIVES.
- V2-A3, recorded beside it: quasi-Poisson interval on pooled rho 3.18 to 4.74 and
  seeded block bootstrap 2.38 to 6.62, both excluding 1.00; but the quantity bounded
  straddles the documented boundary move, so separation of the published series is
  not evidence of perimeter incidence.
- 2025Q2 reclassification (V2-A4): estimated segment-level excess 272 cases (A) and
  150 (B); reversing it moves the pooled statistics by 1.1 to 5.8 per cent; excluding
  2025 moves pooled C_B from 0.983 to 1.167, outside the registered band, and the
  regulated terminal factor by 50.9 per cent (2.554 dated 2025 to 3.855 dated 2024).
  The round-1 parity reading of the non-regulated book is withdrawn as unstable to
  the year carrying the documented change.
- Timing (V2-A5): largest steps in g(t) = log(R_A/R_B): +0.608 at 2021Q1 (moratorium
  unwind), -0.545 at 2020Q2 (documented reporting quarter), -0.428 at 2020Q4; largest
  conduct-instrument step 0.427; detection floor 0.5 log points cleared (recovery
  0.919 at 0.5, 0.739 at 0.4; robust null step scale 0.1199). The divergence dates to
  a universal instrument's unwind, so the round-1 incidence sentence is withdrawn.
- Envelope confirmations: the headline convention grid (E1) is confirmed exactly at
  floor and ceiling in every year (2025: 2.484 minimum at the MLAR numerator on the
  Q3 stock, 2.652 maximum at the UK Finance numerator on the Q4 stock; all years
  2.484 to 5.161). The severity family (E1b) confirms Finding 3 in the informative
  direction at every cell (2.528 to 10.591). The flow-matched floors on the paper's
  own window family (E2) are true minima (1.966 / 1.884 / 1.547 for 2023/2024/2025);
  the family ceilings were understated because the UK Finance numerator was never
  crossed with the windows (true 4.204 / 2.615 / 1.869), favourable to no claim.
- Envelope failures, both restated in Finding 1: on the data-derived window-lag grid
  (E2d; 288 admissible cells per comparison year, 156 computable, power floors of 25
  events and 500 denominator never tripped) the true flow-matched floors sit below
  the published family floors in every year: 1.779 (w=1, l=7) for 2023, 1.273 (w=1,
  l=11) for 2024, 1.259 (w=1, l=4) for 2025; restricted to w >= 4: 1.821 (w=4, l=7),
  1.518 (w=4, l=8), 1.395 (w=4, l=2), the l=2 lag never evaluated by the family.
  Parity census: 0 of 468 computable cells at or below 1.00 (cells below the
  published floors: 25 / 22 / 37 by year). The duration share of the 2025 log
  compression spans 34.8 to 53.0 per cent (floor at the UK Finance numerator, w=8,
  l=4), so the round-1 "36 to 53 per cent" family range is superseded, its floor 1.1
  points too high. The retired mix-standardised aggregate has grid minima 0.686
  (w=1, l=11, against 2024) and 0.974 (w=1, l=4, 2025) against its published floor
  of 1.220; the retired regulated floor 2.554 has grid minimum 2.179 (w=1, l=3),
  2.354 restricted to w >= 4.

Every number above is the analyst's, read from attacks/V2-RUN.md and
attacks/ENVELOPE-CHECK.md, not recomputed by hand.

---

## G1: what was added to the data layer

The Stage-0 gate left three G1 items open. All three are closed and each turned up
something the gate had not measured.

The local-authority boundary crosswalk is now mechanised in `geo.py` and verified in
`01_crosswalk.py`. It closes the 2024-and-later code join from 98.1 per cent to 100 per
cent, as Stage-0 predicted, and it also closes the FULL 2003 to 2026 window from 91.4 per
cent to 100 per cent, which Stage-0 did not attempt. Three mechanisms are involved and
they are different in kind. The 2023 reorganisation is handled on the census side by
aggregating 17 TS054 predecessor districts into the four unitaries (Cumberland,
Westmorland and Furness, North Yorkshire, Somerset), taking TS054 from 331 to 318
authorities. The 2025 re-codings of Barnsley (E08000016 to E08000038) and Sheffield
(E08000019 to E08000039) are handled on the MoJ side by SUMMING onto the legacy code,
because both codes are live within 2025: the successor code carries 18.1 per cent of
Barnsley's 2025 mortgage events and 24.4 per cent of Sheffield's, so a join that replaces
rather than sums loses 80.7 and 73.2 per cent of those authorities' years respectively,
while a join that simply drops the successor loses 19.3 and 26.8 per cent. Nationally
either error is 137 of 52,265 mortgage claims, 0.26 per cent. The third mechanism is the
one Stage-0 missed entirely: 42 further codes retired in the 2019 Dorset and Suffolk, 2020
Buckinghamshire, 2021 Northamptonshire and 2023 mergers appear on 13,432 MoJ rows carrying
174,144 mortgage events, 5.22 per cent of the 2003 to 2026 total, and they are mapped
forward. The harmonised panel preserves national totals exactly and joins 99.18 per cent
of all mortgage events to a census authority; the residual is the source's own
"Not Identified" bucket (code 1000, 27,353 events, 0.82 per cent), not a lookup failure.

The covariate layer is pulled and joined on the same 318 authorities: Bank of England
Bankstats and Interactive Database rates (Bank Rate from 1985, effective rate on the
outstanding stock of household secured lending from 1999, quoted two-year fixed and
standard variable rates from 1995), HM Land Registry UK House Price Index and Price Paid,
ONS ASHE resident median pay, and English IMD 2019. Price-to-income has a 2025 median of
9.03 across 312 authorities with an interquartile range of 7.14 to 10.93 and a range of
4.27 to 29.11; the six without a 2025 value are the Isles of Scilly (no house-price
index) and City of London, Cumberland, Westmorland and Furness, North Yorkshire and
Somerset (no ASHE 2025 pay). IMD 2019 covers 296 English authorities after harmonisation, household
weighted where a successor absorbs several districts, with three groups falling back to an
unweighted mean because their predecessors pre-date the 2021 census boundaries. Wales has
no IMD 2019, so 22 Welsh authorities carry price-to-income but not deprivation.

The HMCTS court-capacity arm did not need a separate download. The MoJ possession
statistics ODS already on disk carries mean and median weeks from mortgage claim to order,
warrant and repossession for 85 quarters, 2005 Q1 to 2026 Q1, and that is the throughput
and backlog measure. Reading it exposed a parsing trap of the same family as the MLAR one:
the published `Data_3` header repeats `MeanTime_WarrantPoss` and `MedTime_WarrantPoss`
twice, and a reader that keys on the header name without deduplication silently blanks the
warrant-to-possession column in 62 of the 85 quarters. `code/odsread.py` takes the first
occurrence only.

Two data faults were found and are recorded rather than worked around. The shared Price
Paid copy at `02-datasets/data/raw/house_prices/pp-2025.csv` is TRUNCATED: it stops at
exactly 37,748,736 bytes in the middle of a quoted field and holds 216,861 of the 907,694
transactions in the authoritative file, 23.9 per cent. The file is ordered by transaction
identifier, so the truncation is not a random sample. UK16 downloaded its own copy; the
programme should replace the shared one. And the MLAR footnote fault the gate found is
reproduced exactly by the new parser: one cell, the regulated arrears-stock value at 2015
Q1, published as the string `(a)      131507`, recovered by stripping the marker, with
section arithmetic (A plus B equals the published total) verified on all six count items
across all 77 quarters.

On the authoritative Price Paid file the 2025 raw median transaction price by district and
the UK HPI average price agree closely: Spearman 0.995 over 306 authorities, median ratio
0.995.

---

## The statistic named before the attack

Fixed in `code/03_headline.py` before any control, decomposition or standardisation was
written, and respecting the Stage-0 correction that retired the bare 4.49x:

  the severity-matched possession compression factor
  C(Y) = R(2009) / R(Y), where R(Y) = 1000 x new lender possessions during year Y divided
  by arrears cases outstanding at the end of Y Q2,

computed entirely inside MLAR table 1.7 section C, so numerator and denominator cover the
same population: UK residential loans to individuals, regulated plus non-regulated,
unsecuritised and securitised. Reference year 2009.

| year | new possessions | arrears cases at Q2 | per 1,000 | C(Y) | Poisson 95% |
|---|---:|---:|---:|---:|---|
| 2009 | 52,963 | 395,464 | 133.9 | | |
| 2023 | 5,847 | 165,365 | 35.4 | 3.79x | 3.69 to 3.89 |
| 2024 | 8,209 | 190,736 | 43.0 | 3.11x | 3.04 to 3.19 |
| 2025 | 9,418 | 177,793 | 53.0 | 2.53x | 2.47 to 2.58 |

The retired figure is recomputed so its retirement is auditable: MoJ court repossessions
(England and Wales) per 1,000 MLAR arrears cases (UK) is 82.1 in 2009 against 18.3 in 2024,
4.50x (retired). Its numerator and denominator describe different populations, and the court
numerator is narrower in kind: county-court repossessions are 61.3 per cent of MLAR lender
possessions in 2009 but only 42.4 per cent in 2024, so it excludes exactly the voluntary
and out-of-court margin that forbearance pushes borrowers towards, and it does so more in
the later period.

Uncertainty. These are administrative counts of the whole population, so the Poisson
interval above is a formality of about plus or minus 2 per cent and it is not the
uncertainty that matters. The uncertainty that matters is convention. Across two
possession sources (MLAR new possessions, and the UK Finance lender series published in
MoJ Table 1, which is independent of MLAR and covers the same UK scope) and five
denominators (each quarter's stock and the four-quarter mean), the 2023 factor spans 3.55x
to 5.16x, the 2024 factor 3.08x to 3.76x and the 2025 factor 2.48x to 2.65x.

Under the standing rule the abstract carries the least favourable cut, which is 2.48x
dated 2025, not the retired 4.49x or 4.50x and not the most favourable 5.16x. That is
before the decomposition.

---

## Finding 1 (headline) - duration first, then a bounded propensity fall; the mix chain is retired

Two confounds were attacked at round 1, both fixed before any decomposition was computed
(the statistic itself was fixed earlier still, in `03_headline.py`). Round 2 changed the
status of the second: attack A (stock versus flow matching) survives with its floor
restated from the derived grid; attack B (segment composition) is RETIRED, because its
weights are section A/B shares read across the publisher's 2016Q1 boundary move (see
the Round 2 section and Finding 2), and the combined chain built on it is WITHDRAWN
with it.

Attack A, stock versus flow matching. The headline divides a flow of possessions by a
stock of arrears cases. The identity possessions/stock = (possessions/inflow) x
(inflow/stock) splits the compression factor without residual into a change in the
propensity of an entering arrears case to end in possession and a change in how long
arrears cases persist, where duration is the stock divided by the quarterly inflow.
That duration is an implied turnover ratio, equal to mean cohort duration only in
steady state; with inflow falling steeply in 2023-25 it overstates cohort mean
duration, which is one reason the duration share below is quoted as a range. The
identity was checked numerically and holds to nine decimal places in all three years;
the identity is algebra and cannot fail, so the finding is the location of the
propensity factor, not the existence of the split.

| year | possessions | arrears stock Q2 | arrears inflow | per 1,000 stock | per 1,000 inflow | duration, quarters |
|---|---:|---:|---:|---:|---:|---:|
| 2009 | 52,963 | 395,464 | 195,913 | 133.9 | 270.3 | 8.07 |
| 2023 | 5,847 | 165,365 | 81,352 | 35.4 | 71.9 | 8.13 |
| 2024 | 8,209 | 190,736 | 64,966 | 43.0 | 126.4 | 11.74 |
| 2025 | 9,418 | 177,793 | 56,478 | 53.0 | 166.8 | 12.59 |

| year | stock-matched | flow-matched | duration ratio | duration's share of the log factor |
|---|---:|---:|---:|---:|
| 2023 | 3.79x | 3.76x | 1.01 | 1% |
| 2024 | 3.11x | 2.14x | 1.45 | 33% |
| 2025 | 2.53x | 1.62x | 1.56 | 48% |

The flow-matched factor across the window family (trailing 4-, 8- and 12-quarter
windows, and lagged 4- and 8-quarter windows ending four quarters before Y Q4), with
the derived-grid floors from the round-2 envelope check beside it, winning cells
printed:

| year | 4q | 8q | 12q | lag 4q | lag 8q | family floor | grid floor, w >= 4 | grid floor, all cells |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2023 | 3.76x | 2.78x | 2.51x | 1.97x | 1.97x | 1.97x | 1.82x (w=4, l=7) | 1.78x (w=1, l=7) |
| 2024 | 2.14x | 2.19x | 1.96x | 2.22x | 1.88x | 1.88x | 1.52x (w=4, l=8) | 1.27x (w=1, l=11) |
| 2025 | 1.62x | 1.58x | 1.75x | 1.55x | 1.81x | 1.55x | 1.40x (w=4, l=2) | 1.26x (w=1, l=4) |

Attack A outcome, restated at round 2. The propensity fall is real and bounded. The
named-convention 2025 flow-matched factor is 1.62x; the floor of the paper's own
family is 1.55x (lagged 4-quarter window), confirmed by the envelope as the true
minimum of that family; the floor of the full data-derived window-lag grid is 1.40x
(exactly 1.395, at w=4, l=2, a lag the family never evaluated) restricted to windows
of at least four quarters, and 1.26x (exactly 1.259, at w=1, l=4) over all computable
cells. The window effect is not monotone in length or lag, so the floor is taken from
the whole derived space, not from any single cut. Sign: 0 of the 468 computable grid
cells across the three comparison years sit at or below parity. The duration share of
the 2025 log compression is 48 per cent at the exact identity and 34.8 to 53.0 per
cent across the derived source-and-window family (2024: 25.9 to 44.2; 2023: 0.5 to
49.2, wide because duration was flat against 2023); the round-1 "36 to 53 per cent"
range is superseded, its floor 1.1 points too high. Sampling uncertainty remains a
formality beside these convention ranges and is never the operative uncertainty.

Attack B and the combined chain, RETIRED at round 2. The mix-standardised factors
(1.92x at the 2009 mix, 2.85x at the 2025 mix), the combined chain and its floors
(1.40x on the named convention, 1.22x on the lagged 4-quarter window) are all
WITHDRAWN: the segment weights straddle the 2016Q1 perimeter move, so the
standardisation conflates a reporting change with composition. The round-1 chain
table is preserved below purely as the record of what was withdrawn; the "after B"
and "after both" columns may not be quoted.

| year | headline | after A | after B (retired) | after both (retired) | after both, trailing 8q and 12q (retired) | after both, lagged 4q and 8q (retired) |
|---|---:|---:|---:|---:|---|---|
| 2023 | 3.79x | 3.76x | 2.65x | 3.43x | 2.32x, 1.94x | 1.45x, 1.35x |
| 2024 | 3.11x | 2.14x | 2.18x | 1.78x | 1.79x, 1.48x | 1.80x, 1.37x |
| 2025 | 2.53x | 1.62x | 1.92x | 1.40x | 1.30x, 1.41x | 1.22x, 1.43x |

For the record, from the round-2 grid: the retired combined aggregate has derived-grid
minima of 0.686 (w=1, l=11, against 2024) and 0.974 (w=1, l=4, 2025) against its
published floor of 1.220, so the round-1 sentence that every computed cut of it lies
above 1 was false on the derived space even before the boundary problem. Both numbers
are recorded beside the withdrawal, not as claims. The Kitagawa mix-share convention
record from round 1 (base-weighted +16.6 per 1,000, mirror -17.0, symmetric -0.2; no
point mix share was ever quoted) stands as a record only and is retired along with
the rest of the segment apparatus.

The narrowing the Stage-0 gate identified survives in scope-stable form: on the
headline the factor falls 33 per cent between 2023 and 2025, and the named-convention
flow-matched factor falls 57 per cent, from 3.76x to 1.62x.

The 2009 baseline is an episode peak, and the full series now says so. Across 2007 to
2025 the stock-matched rate peaks in 2008 (151.5 per 1,000) and the flow-matched rate in
2009 (270.3), so 2009 is the most favourable flow-matched baseline in the record:
against 2008 the 2025 stock-matched factor is 2.86x (flow-matched 1.19x), against 2010
it is 2.02x (1.44x), against 2019 it is 0.92x and against the 2015-19 mean 0.87x. There
is no compression at all against the pre-COVID norm; the compressed regime was fully in
place by 2015. The paper's claim is an episode-peak comparison at matched severity, not
a statement about today against the recent norm, and the manuscript states this.

## Finding 2 (RETIRED at round 2) - the segment contrast cannot be measured across the 2016Q1 boundary

Round 1 carried this section as the paper's central finding: strong regulated-book
compression against none outside it, read as perimeter incidence. Every element of
that claim set is WITHDRAWN at round 2: the segment claim (least favourable regulated
2025 cut 2.55x, pooled 3.82x; non-regulated pooled 0.98x, read at round 1 as parity),
the incidence sentences, and the round-1 break test that licensed the split. The
reasons, each a measurement finding in its own right, are in the Round 2 section
above: the publisher moved second-charge lending from section B to section A at
2016Q1, and in the arrears series the claim uses the step is 25.55x the derived noise
floor, with 12.3 per cent of the post-move regulated arrears denominator arriving in
one quarter; the round-1 break test ran on the loan-count share, where the move is
2.44x the floor, and its no-break conclusion is withdrawn as an artefact of testing
the wrong series; label-stable windows give rho 1.48 (pre-move) and 1.91 (post-move)
against 3.88 straddling, and the label-stable contrast is UNDERPOWERED under realised
dispersion (SE 0.2341 against the 0.20 allowance), which is terminal; the 2025Q2
reclassification makes the terminal-year segment set unstable (pooled C_B moves from
0.983 to 1.167 on exclusion); and the segment divergence dates to the 2021Q1
moratorium unwind, not to a perimeter instrument (largest conduct-instrument step
0.427 against 0.608).

The round-1 tables are preserved below purely as the record of what was computed and
withdrawn; no cell of them may be quoted as a finding, because every row compares
pre-move with post-move section definitions.

| year | regulated, per 1,000 stock | non-regulated, per 1,000 stock | regulated, per 1,000 inflow | non-regulated, per 1,000 inflow |
|---|---:|---:|---:|---:|
| 2009 | 168.4 | 90.9 | 291.3 | 231.7 |
| 2023 | 22.4 | 85.4 | 49.5 | 133.1 |
| 2024 | 25.2 | 106.5 | 75.6 | 292.1 |
| 2025 | 35.9 | 111.7 | 114.1 | 340.1 |

| segment, year | stock Q2 | flow 4q | flow 8q | flow 12q | lag 4q | lag 8q |
|---|---:|---:|---:|---:|---:|---:|
| regulated 2023 | 7.51x | 5.89x | 4.80x | 4.77x | 3.77x | 4.16x |
| regulated 2024 | 6.68x | 3.85x | 4.13x | 4.07x | 4.39x | 4.18x |
| regulated 2025 | 4.70x | 2.55x | 2.67x | 3.16x | 2.79x | 3.49x |
| non-regulated 2023 | 1.06x | 1.74x | 1.06x | 0.82x | 0.60x | 0.53x |
| non-regulated 2024 | 0.85x | 0.79x | 0.78x | 0.60x | 0.76x | 0.54x |
| non-regulated 2025 | 0.81x | 0.68x | 0.59x | 0.62x | 0.53x | 0.60x |

Round-1 pooled figures, retired with the rest: flow-matched pooled 2023-25 against
2009, regulated 3.82x (seeded Poisson interval 3.74 to 3.90) and non-regulated 0.98x
(interval 0.96 to 1.01); pooled episode 2008-10 against 2023-25, regulated 3.42x and
non-regulated 0.80x. The 2009 propensity levels (regulated 168.4 against non-regulated
90.9 per 1,000 of stock; 291.3 against 231.7 per 1,000 of inflow, within 26 per cent)
and the 2025 levels (35.9 against 111.7; 114.1 against 340.1) remain descriptions of
the published tables, but the change comparison across the two dates is exactly what
the 2016Q1 move contaminates, in the arrears denominator series most of all.

Also preserved as record: the grid facts that would have forced restatement even
without the boundary problem. The derived window-lag grid gives the retired regulated
2025 factor a minimum of 2.179x at (w=1, l=3) against the published floor of 2.554x,
and 2.354x restricted to w >= 4, inside the registered weakened band; V2-A2 returned
OVERTURNED on the retired floors independently of V2-A1.

WITHDRAWN at round 1 and still withdrawn: the claims that an entering non-regulated
arrears case was 47 per cent more likely to end in possession in 2025 than in 2009 and
26 per cent more likely in 2024, each the single most favourable cell of a grid that
had not been computed. The round-1 replacement contrast is itself now withdrawn, per
the above.

The deeper composition caveat recorded at round 1 stands, and now attaches to any
future segment analysis rather than to a finding: the non-regulated book shrinks from
8.70m accounts in 2007 Q1 to 2.11m in 2026 Q1, its 2009 arrears book blending legacy
pre-2004 owner-occupier loans with buy-to-let while its 2025 book is close to pure
buy-to-let, where possession is the standard remedy; a within-buy-to-let propensity
comparison could show no change at all, and MLAR cannot run it. Institutional scope,
corrected at round 1, also stands as background: the Pre-Action Protocol applies to
unregulated residential mortgages and the 2020 possession stay applied to all Part 55
possession claims, so only MCOB and the Mortgage Charter align with the A/B boundary.
At round 2 the timing scan dates the segment divergence to the unwind of the
universal stay, which is what retired the round-1 incidence reading.

## Finding 3 - the severity attack fails, and that is reported too

A third confound was pre-registered at the gate and run: if today's arrears book were
simply shallower, fewer possessions per arrears case would follow with no change in
behaviour. It is the opposite.

| denominator | 2009 | 2023 | 2024 | 2025 | compression 2023 / 2024 / 2025 |
|---|---:|---:|---:|---:|---|
| all arrears cases (headline) | 133.9 | 35.4 | 43.0 | 53.0 | 3.79x / 3.11x / 2.53x |
| excluding the 1.5-2.5 band | 187.8 | 45.3 | 53.6 | 65.3 | 4.15x / 3.50x / 2.87x |
| 2.5 per cent or more | 206.2 | 47.0 | 56.0 | 69.5 | 4.39x / 3.68x / 2.97x |
| 5 per cent or more | 428.3 | 70.9 | 82.7 | 100.6 | 6.04x / 5.18x / 4.26x |
| 10 per cent or more | 1,187.7 | 112.1 | 141.4 | 162.1 | 10.59x / 8.40x / 7.33x |
| excluding cases already in possession | 143.0 | 36.4 | 44.6 | 55.7 | 3.93x / 3.21x / 2.57x |

The 10-per-cent-or-more band holds 11.3 per cent of arrears cases in 2009 and 32.7 per
cent in 2025. Today's arrears book is deeper, not shallower, so conditioning on severity
raises the compression factor rather than removing it. Two honest riders. The published
arrears-case count INCLUDES cases already in possession, which is why the last row exists;
removing them changes the 2025 factor by 0.04x, a definitional tidy rather than a result,
but the 2023 and 2024 deltas are 0.14x and 0.10x, so the tidy statement is dated 2025 and
not generalised. And the severity mix is endogenous to the wedge itself, because a case
that would have been repossessed stays in the book and accumulates arrears. Attack C
therefore fails to overturn the headline and is also not counted as evidence for it.

## Finding 4 - the year-on-year narrowing is normalisation, not composition

The fourth axis the gate named. Between 2023 and 2025 the compression factor falls because
possessions rise (5,847 to 9,418, a factor of 1.61), not because arrears fall (the Q2 stock
rises by a factor of 1.08). Three pieces of evidence point the same way.

Court throughput is recovering from the moratorium backlog. Mean weeks from mortgage claim
to repossession peaked at 212.5 in 2021 Q3, was still 133.8 in 2023 Q2, and is 83.1 in
2026 Q1, a fall of 61 per cent from the peak. Claim to warrant falls from 97.4 weeks in
2022 Q4 to 55.0 in 2026 Q1.

The lender possession stock is rebuilding: 3,247 at 2022 Q4, 5,236 at 2023 Q4, 7,123 at
2024 Q4 and 9,319 at 2025 Q4, with new possessions running consistently above possession
sales throughout.

Composition cannot carry it. The regulated share of arrears cases moves only from 0.795 to
0.774 between 2023 and 2025, and the share in the 10-per-cent-or-more band from 0.315 to
0.327. Neither moves materially, and the fully attacked series narrows FASTER than the
headline, which is the signature of a flow effect rather than a mix effect.

The quarterly possession rate correlates 0.69 to 0.83 with the effective mortgage rate at
lags of nought to eight quarters, peaking at four quarters. Both series carry a long
downward drift over the window, so this is reported as description and not as
identification.

## Finding 5 (RQ2) - the Mortgage Charter interrupted time series is a null, and the trend variant is not identified

Outcome: MoJ mortgage claims per 1,000 MLAR arrears cases, quarterly. Pre-window 2013 Q1
to 2023 Q1, 36 quarters after dropping the five COVID quarters (2020 Q2 to 2021 Q2), mean
30.0, trend -0.567 per quarter, detrended standard deviation 7.98. Post-window 2023 Q3 to
2026 Q1, 11 quarters, mean 30.7.

On the level-only comparison the shift is +0.73 per 1,000, +2.5 per cent of the
pre-Charter mean, inside a seeded moving-block bootstrap 95 per cent interval of -8.12 to
+8.04. That is a null. The minimum detectable level shift at 80 per cent power and
two-sided 5 per cent, computed from the same moving-block bootstrap null the inference
uses, is 11.6 per 1,000, 39 per cent of the pre-Charter mean, and the null must never be
quoted without it. The round-1 figure of 6.74 per 1,000, 22.5 per cent (withdrawn), came from an iid
formula inconsistent with the paper's own null (a 6.74 shift would sit inside the
bootstrap interval and could not be rejected) and is withdrawn; see the Red-team
corrections section. Excluding the provisional 2026 Q1 quarter the shift is +0.67, +2.2
per cent, and the minimum detectable effect 11.8 per 1,000, 39.4 per cent.

The trend-extrapolated variant returns +14.05 per 1,000, +46.9 per cent, and it must not
be read as a Charter effect. Applying the identical estimator to a placebo date a year
before the Charter (interruption at 2022 Q1, pre-window ending 2021 Q4, 16 post quarters)
returns +12.18, +39.1 per cent. A linear counterfactual fitted through a decade of decline
and extrapolated across the moratorium unwind produces a large positive shift wherever it
is placed. The placebo is the test that shows the counterfactual, not the policy, is doing
the work.

RQ2's honest statement is therefore that the design cannot separate a Charter diversion
from the post-moratorium recovery in court activity that runs through the same window, and
that it could not have detected a diversion smaller than about two fifths of the claims
rate in any case.

## Finding 6 (RQ3) - claims load on deprivation, possessions load away from leverage

Local-authority cross-section, 2022 to 2025 pooled, on the harmonised 318 authorities.
75,726 mortgage claims and 13,268 court repossessions join to a census authority. Claims
per 1,000 mortgaged households have a median of 9.44, an interquartile range of 7.63 to
12.25 and a range of 3.29 to 32.35. Nineteen authorities record fewer than 10
repossessions across the whole episode, so possession counts are kept visible beside every
rate.

Poisson count models with offset log(mortgaged households), HC1 standard errors,
authority-type effects, regressors standardised, on the 290 English authorities that
carry both IMD 2019 and price-to-income. The fixed effects are built on the first three
characters of the ONS code, and that prefix encodes local-authority TYPE (E06 unitary,
E07 non-metropolitan district, E08 metropolitan borough, E09 London borough), not
region; only the London prefix is a place. The round-1 label "region prefix effects" was
wrong and is corrected. One consequence is stated with the results: north-south
geography is not absorbed, so the price-to-income coefficients may partly reflect
geography, and a rerun on true ITL1 region dummies needs a code-to-region lookup that is
outside the current data layer and is recorded as revision work, not silently skipped.
HC1 sandwich errors are consistent under the overdispersion certain in authority-level
counts, which is why they are used rather than model-based Poisson errors.

| regressor | claims, rate ratio per SD | p | repossessions, rate ratio per SD | p |
|---|---:|---:|---:|---:|
| mortgaged tenure share | 1.042 | 0.070 | 0.924 | 0.016 |
| price to income | 1.094 | 0.003 | 0.748 | 0.000 |
| IMD average score | 1.338 | 0.000 | 1.223 | 0.000 |
| owned outright share | 0.979 | 0.292 | 0.988 | 0.673 |

Deprivation is the dominant gradient on both outcomes. Leverage splits them: a standard
deviation more price-to-income raises claims by 9.4 per cent but LOWERS court
repossessions by 25.2 per cent. The residual possession margin is concentrated in cheap,
deprived places, not in expensive high-leverage ones, which is consistent with borrowers
in expensive markets having the equity to sell before a bailiff arrives, and it means the
RQ3 hypothesis as stated in the SPEC (that claim rates load on local leverage) is
supported for claims and reversed for possessions. Deviance pseudo R2 for the claims model
is 0.713 on 290 authorities.

The court-capacity arm can only be run on throughput dispersion. Across the 136 courts
with at least 50 mortgage claims in 2022-25, the claim-to-order conversion has a median of
0.684 and a tenth-to-ninetieth range of 0.591 to 0.772, and the claim-to-repossession
conversion a median of 0.169 and a range of 0.120 to 0.258. Conversion is uncorrelated
with court workload (Spearman -0.052). MoJ publishes timeliness nationally only, so no
court-level backlog covariate exists in the public data; that is a limit of the source,
recorded rather than worked around.

## Finding 7 - the months-to-balance crosswalk, and why era comparisons on raw band labels are wrong

The third axis the gate named, built explicitly. CML bands count missed monthly payments;
MLAR bands are arrears as a percentage of the outstanding balance. The bridge is the
monthly payment as a percentage of balance, which for a repayment loan is
i / (1 - (1+i)^-n) and for interest-only is i.

Anchored on measured era rates (the MLAR-era effective rate on the outstanding stock of
household secured lending, and for 1991 the annual Bank Rate plus the measured 1995 to 2007
standard-variable-rate spread of 1.64 points):

| year | rate | MLAR 2.5% band, months | MLAR 10% band, months | CML 12 months, % of balance |
|---|---:|---|---|---|
| 1991 | 13.21% | 2.1 to 2.2 | 8.4 to 8.7 | 13.7 to 14.2 |
| 2009 | 3.71% | 4.2 to 4.9 | 16.9 to 19.5 | 6.1 to 7.1 |
| 2023 | 2.96% | 4.5 to 5.3 | 18.1 to 21.2 | 5.7 to 6.6 |
| 2025 | 3.88% | 4.2 to 4.8 | 16.7 to 19.2 | 6.3 to 7.2 |

Ranges are over remaining terms of 20 and 25 years; the full grid over rates of 4 to 12 per
cent, terms of 15, 20 and 25 years and interest-only is in `results/support.json`.

A fixed percentage-of-balance band is 2.2 times as many missed payments in 2025 as in 1991,
purely because the interest rate is lower. The CML twelve-month-plus band sits ABOVE the
MLAR 10-per-cent band at 1991 rates and between the 5 and 10 per cent bands at 2025 rates.
Any episode-1 comparison quoted on a raw band label is wrong by that factor. Concretely:
1991 records 823 possessions per 1,000 twelve-month-plus arrears cases against 162 per
1,000 in the MLAR 10-per-cent-or-more band in 2025, a raw ratio of 5.1x, and the 1991 band
is the deeper cut, so the raw ratio overstates the era difference. The episode-1 comparison
is reported bounded and never as a single number.

## Finding 8 - the claim-to-order conversion says 2008-10 was the outlier, not today

MoJ Table 2 gives cohort conversions: of claims issued in a year, the share that has led to
an order, a warrant and a repossession to date. The warrant and repossession columns are
right censored by cohort age (the 2025 cohort has 0.8 years of follow-up against 16.8 for
2009) and are therefore not compared across episodes. The claim-to-order conversion
completes fast enough to compare, the mean claim-to-order interval being 12.9 weeks in 2009
Q2 and 17.0 weeks in 2023 Q2.

Order conversion: 64.6 per cent for 1999-2004, 73.9 per cent for 2008-10, 62.8 per cent for
2022-24. The 11.1 point fall from the crisis to today is real, but 2008-10 is the outlier:
today's conversion is within 1.8 points of the pre-crisis norm. The conversion evidence
does not support a monotone forbearance story in which each successive institutional layer
compressed the funnel further.

Episode totals, for scale: 1990-92 saw 474,161 claims, 373,294 orders and 188,000 UK lender
possessions; 2008-10 saw 311,705 claims, 277,868 orders, 230,741 warrants, 91,861 court
repossessions and 127,400 UK lender possessions; 2022-25 saw 76,894 claims, 52,482 orders,
45,859 warrants, 13,598 court repossessions and 24,310 UK lender possessions. Warrants and
bailiff repossessions are not published for 1990-92.

## Finding 9 - the forbearance mechanism is not visible in MLAR's own forbearance measure

Share of arrears cases with a concession or arrangement, MLAR section C:

| quarter | temporary concession | formal arrangement | neither |
|---|---:|---:|---:|
| 2009 Q2 | 5.89% | 28.23% | 65.88% |
| 2013 Q2 | 4.76% | 26.21% | 69.03% |
| 2019 Q2 | 4.27% | 18.37% | 77.36% |
| 2023 Q2 | 5.95% | 11.81% | 82.24% |
| 2024 Q2 | 5.91% | 13.49% | 80.60% |
| 2025 Q2 | 4.77% | 15.61% | 79.62% |
| 2026 Q1 | 4.82% | 15.67% | 79.51% |

The measured forbearance share is LOWER in 2023-25 than in 2009, which is the opposite of
what the paper's narrative predicts. Two readings are consistent with the data and MLAR
cannot separate them. Charter measures (term extension, switch to interest only) change the
contractual payment and so need not appear as a concession on an arrears case at all; and a
borrower helped before missing 1.5 per cent of balance never enters the arrears population,
so the most effective forbearance is invisible in a statistic conditioned on being in
arrears. This is a genuine limit on RQ2 and it must be stated wherever the concession
series is used. The performance-of-arrears-cases measure, the closest thing MLAR has to a
cure rate, is 46.4 per cent in 2009 Q2 and 48.3 per cent in 2025 Q2, so the re-entry churn
that would contaminate the attack A inflow denominator has not changed much between the two
comparison points.

## Finding 10 - the SPEC's "past £20bn" needs correcting

MLAR publishes two different lines that both get called arrears balances. The amount
actually in arrears was £2.17bn at 2009 Q2 and £2.55bn at 2025 Q2, peaking at £2.59bn in
2025 Q1, which is the maximum over the whole 2007 to 2026 MLAR window. The balances
outstanding on loans in arrears were £42.60bn at 2009 Q2 and £21.20bn at 2025 Q2, peaking
at £43.57bn in 2009 Q1.

The SPEC's phrase "arrears balances climbed past £20bn" matches the second line, and on
that line today's figure is less than half its 2009 peak, so it is not a record and must
not be presented as one. On the first line today's figure IS a record, 19 per cent above
2009 Q2. The two lines tell opposite stories and the manuscript has to name which one it
means every time it quotes a figure.

---

## Red-team corrections (review round 1)

The paper was returned by an adversarial verifier (178 claims checked, two material and
three minor failures) and two referees, both recommending major revision. Every finding
was recomputed against the raw workbooks before any text changed
(`code/9x_redteam_fixes.py`, `results/redteam_fixes.json`); the recomputation also
caught two errors in the reviews themselves and one standing-rule breach none of the
three reports found. The corrections, in order of consequence:

1. The central claim was restated at its least favourable cut. The round-1 draft
   carried the non-regulated reversal at its single most favourable cell (0.68x
   flow-matched 2025, "47 per cent more likely", withdrawn). The full six-cut grid per
   segment-year, pooled factors and seeded Poisson intervals were computed (Finding
   2). Pooled 2023-25 the non-regulated factor is 0.98x (interval 0.96 to 1.01), read
   at round 1 as parity (a reading since withdrawn); the claims "47 per cent more
   likely" (2025, withdrawn) and "26 per cent more likely" (2024, withdrawn) were
   replaced at round 1 by the segment contrast, and that replacement contrast was
   itself withdrawn at round 2 with the whole segment claim set (see the Round 2
   section and Finding 2).

2. The standing-rule breach the reviews missed: extending the window family to lagged
   windows, as referee 1 demanded, lowers the fully attacked floor. The lagged
   4-quarter cut gives 1.22x for 2025, below the 1.30x the round-1 abstract carried.
   The abstract now carries 1.22x. Referee 1's own claim that lagged windows
   systematically raise the factor (making 1.30 safe) is wrong: the lagged 4-quarter
   window lowers the flow-matched factor to 1.55x against the contemporaneous 1.62x.

3. The Kitagawa mix share was an artefact of an undeclared convention. Methods stated
   the symmetric decomposition; the code implements a base-weighted split. For 2025 the
   mix component is +16.6 per 1,000 (20.5 per cent) base-weighted, -17.0 mirror,
   -0.2 symmetric. No point mix share is quoted anywhere any more; the
   convention-explicit mix-standardised factors (1.92x/2.85x) and the attacked chain
   are unaffected.

4. The Charter MDE was computed with an iid formula inconsistent with the paper's own
   moving-block bootstrap null; the round-1 figure is withdrawn. Corrected from 6.74
   per 1,000 (22.5 per cent) to 11.6
   per 1,000 (39 per cent): the design is 1.7 times weaker than claimed. The null
   verdict stands (+0.73 sits deep inside every null interval).

5. Minor corrections, all applied: the in-possession sensitivity is dated 2025 (deltas
   0.14x in 2023, 0.10x in 2024, 0.04x in 2025); the geography fixed effects are
   authority-type effects, not region effects; the duration measure is labelled an
   implied turnover ratio and its share quoted as a range (36 to 53 per cent, 48 at
   the exact identity; the range floor was superseded at round 2 by the envelope's
   34.8); the 2009 baseline is framed as an episode peak with the full R(Y)
   series and alternative baselines shown; the "longer windows mechanically raise the
   factor" sentence was false (the 8-quarter cut sits below the 4-quarter cut) and is
   replaced by a non-monotonicity statement; the Pre-Action Protocol and possession
   stay scope statements are corrected; pre-specification language for attacks A and B
   is scoped to what the Stage-0 record actually names; price-to-income 2025 covers
   312 authorities, not 317; the claim-to-order interval is quoted as 12.9/17.0 weeks
   consistently.

Where the reviews were wrong, recorded rather than dropped: referee 2's segment window
figures (0.74 to 0.87 for the 2025 non-regulated trailing cuts) do not reproduce; the
data give 0.59 and 0.62, and referee 1's figures are the correct ones. Referee 1's
assurance that the lagged family could only raise the attacked figure is refuted by the
lagged 4-quarter cut (point 2 above). The verifier's and orchestrator's "mix share
ranges 0 to 20.5 per cent" understates the convention dependence; the mirror base gives
-21 per cent. All three reports treated "below-parity cells confined to 2024-25" as a
fact; on lagged windows the 2023 non-regulated cells (0.60x, 0.53x) also sit below
parity, which strengthens the reversal's breadth but not its identification against the
backlog discharge.

---

## Provenance, caveats and known limits

- Data. FCA and Bank of England MLAR long-run detailed tables (77 quarters, 2007 Q1 to
  2026 Q1, UK); MoJ mortgage and landlord possession statistics 2026 Q1 vintage, court CSV
  (218 courts, 1999 to 2026 Q1), LA CSV (2003 to 2026 Q1) and national tables ODS; MHCLG
  live tables 1300 and 1301 (annual, 1969 and 1990 onward); Census 2021 TS054; Bank of
  England rates; HM Land Registry UK HPI and Price Paid 2025; ONS ASHE; English IMD 2019.
  Source URLs, retrieval dates, byte counts, sha256 and licences in `data/raw/MANIFEST.md`.
  No registration, no login, no wall or CAPTCHA bypassed anywhere in this paper.
- What the headline is and is not. It is a ratio of two published administrative counts. It
  is not a hazard, not a cohort transition probability and not a causal estimate. The
  decomposition shows that reading it as a change in possession propensity overstates the
  change by a duration factor of 1.56 against 2025; the further segment-mix adjustment
  round 1 quoted (1.16) is retired with the segment apparatus.
- Attack A's denominator. MLAR item 1 counts cases moving into the 1.5 to 2.5 per cent
  band during the quarter, so a borrower who cures and re-enters is counted twice. If
  re-entry churn had changed materially between eras the duration measure would be
  contaminated; the performance measure in Finding 9 (46.4 per cent in 2009 Q2, 48.3 per
  cent in 2025 Q2) is the best available check and it shows little change, but it is a
  check and not a proof. The trailing-window sensitivity in Finding 1 bounds the separate
  cohort-timing problem.
- Attack B's segments (RETIRED at round 2). Regulated and non-regulated are MLAR's own
  definitions, and the round-1 break test (loan-count share, no break found) is
  superseded: the boundary moved at 2016Q1 in the arrears series itself, 25.55x the
  derived noise floor (Round 2 section). The non-regulated segment is also a shrinking,
  ageing book, its loan count falling from 8.70m in 2007 Q1 to 2.11m in 2026 Q1, so its
  composition changes in ways the published data cannot describe; both problems retire
  the segment contrast rather than qualify it.
- Scope joints, all measured rather than assumed. MoJ series are England and Wales, MLAR
  and the UK Finance possession series are UK, CML table 1300 is UK. The two UK-scope
  possession series agree to within 8 to 22 per cent depending on year (UK Finance over
  MLAR: 0.923 in 2009, 0.826 in 2023, 0.785 in 2024, 0.895 in 2025) and both are used, so
  the headline is never dependent on one publisher.
- Vintage. The MoJ CSVs and ODS are the 2026 Q1 snapshot. 2025 carries a revision marker
  in Table 1 and 2026 Q1 is provisional and a partial year. The FCA documents that some
  arrears cases were reclassified as possessions in 2025 Q2 as a reporting improvement.
  The round-1 check on this (a section-C stock-flow residual of +23 cases against a mean
  absolute residual of 234 across 76 quarters) is superseded: a reclassification that
  obeys the stock-flow identity is invisible to that residual by construction. The
  round-2 segment-level estimate is 272 excess possession cases in section A and 150 in
  section B; the aggregate statistics carry the small direct effect as a stated caveat,
  and the segment statistics did not survive the exclusion test (Round 2 section).
- Small counts. Possessions are the thin tail of the funnel: 13,598 court repossessions in
  2022-25 against 91,861 in 2008-10. Every rate in this file is reported with its counts,
  the court panel is restricted to the 136 courts with at least 50 mortgage claims, and 19
  authorities with fewer than 10 repossessions are flagged rather than dropped silently.
- What the design cannot support. It cannot observe an individual loan, so no true
  cohort hazard can be estimated and the flow-matched measure is a period statistic, not a
  survival estimate. It cannot see forbearance granted before arrears begin, which is where
  the Charter mostly operates, so RQ2 is bounded from the start. It cannot separate the
  Charter from the moratorium unwind, as the placebo in Finding 5 shows. It has no
  court-level backlog covariate because MoJ publishes timeliness nationally only. It has no
  quarterly episode-1 data: MoJ Table 1 turns out to be quarterly only from 2009 Q1, so the
  1990-92 comparison remains annual and the Commons Library SN04769 backfill (host behind a
  Cloudflare bot check, no bypass attempted) is still the only route to quarterly episode 1.
  IMD 2019 covers England only, so the 22 Welsh authorities are outside the deprivation arm.
- Determinism. SEED=0 throughout. The only stochastic elements are the Poisson simulation
  in `04_attack.py` (10,000 draws), the moving-block bootstrap in `05_support.py` (5,000
  draws, block length 4), and the seeded Poisson intervals and bootstrap recomputation in
  `9x_redteam_fixes.py`, all from seeded generators. The pipeline re-ran end to end and
  produced byte-identical JSON, including `redteam_fixes.json` across three runs.
- Stage-0 numbers reproduced. The compression factor grid, the LA join rates, the MLAR
  footnote recovery and the RQ2 minimum detectable effect all reproduce the Stage-0 values
  exactly on the rebuilt pipeline, which is the check that the new parser is reading the
  same workbook the gate read.

---

## What changes for the manuscript (round 2; supersedes the round-1 list)

1. Title loses the perimeter clause. The paper is a measurement paper on the section C
   aggregate: "Arrears Without Possessions: Measuring the Compression of the UK
   Mortgage Possession Pipeline, 2009 to 2025".
2. The abstract carries: headline 2.53x against 2025 (3.79x for 2023, 3.11x for 2024),
   convention floor 2.48x with the envelope confirming both ends (2.48 to 2.65 for
   2025); duration share 48 per cent at the exact identity and 34.8 to 53.0 per cent
   across the derived family; flow-matched propensity 1.62x at the named convention
   with floors 1.55x (own family), 1.40x (derived grid, w >= 4) and 1.26x (derived
   grid, all computable cells), above parity at all 468 computable cells; severity
   rising to 7.33x on the deepest band; episode-peak dating (0.87x against the 2015-19
   norm); the Charter null +0.73 against MDE 11.6 per 1,000 (39 per cent); geography.
3. The segment split is reframed from the central finding to a documented measurement
   limit: the 2016Q1 perimeter move (12.3 per cent of the post-move regulated arrears
   denominator arriving in one quarter, 13.7 on the move-quarter denominator), the
   2025Q2 arrears-to-possession reclassification inside the terminal year, the
   UNDERPOWERED label-stable remainder, and the divergence dating to the moratorium
   unwind. No segment claim, positive or negative, is carried; the data requirement (a
   publisher backcast or loan-level data with the regulatory flag) is named instead.
4. The mix-standardised chain (1.40x named, 1.22x least favourable) is withdrawn
   everywhere, including from the abstract, with the derived-grid facts that had
   already overturned its floors (minimum 0.686 against the published 1.220) recorded
   beside the withdrawal.
5. RQ2 stays a null with a 39 per cent minimum detectable effect and a failed placebo,
   written as a detection limit on public quarterly data, not as evidence the Charter
   did nothing.
6. RQ3 (geography), the crosswalk, the funnel conversion evidence, the
   forbearance-measure limit and the two-arrears-balance-lines correction carry over
   unchanged.
7. Target journal: International Journal of Housing Policy, on the measurement and
   policy-monitoring pitch; the Journal of Financial Stability pitch is retired with
   the incidence claim.
