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
4.50x. Its numerator and denominator describe different populations, and the court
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
dated 2025, not 4.49x, not 4.50x and not the most favourable 5.16x. That is before the
attack.

---

## Finding 1 (headline) - the attack does not overturn the wedge but removes most of it

Two confounds were attacked, both fixed before any decomposition was computed (the
statistic itself was fixed earlier still, in `03_headline.py`). The Stage-0 gate named
severity and scope as robustness axes; stock-flow matching and segment composition were
specified at the design of the attack step, and the record must not call them
gate-named. Both are exact decompositions of the headline itself.

Attack A, stock versus flow matching. The headline divides a flow of possessions by a
stock of arrears cases. The identity possessions/stock = (possessions/inflow) x
(inflow/stock) splits the compression factor without residual into a change in the
propensity of an entering arrears case to end in possession and a change in how long
arrears cases persist, where duration is the stock divided by the quarterly inflow.
That duration is an implied turnover ratio, equal to mean cohort duration only in
steady state; with inflow falling steeply in 2023-25 it overstates cohort mean
duration, which is one reason the duration share below is quoted as a range. The
identity was checked numerically and holds to nine decimal places in all three years.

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

Attack B, regulated versus non-regulated composition. The arrears book has shifted from
55.5 per cent regulated in 2009 to 77.4 per cent in 2025, and the two segments behave
completely differently. The decomposition of the 2009 to 2025 fall in the aggregate rate
into a rate component and a mix component is convention dependent, because the segment
rates cross between the two years: the base-weighted split implemented in `04_attack.py`
(2009 shares on the rate component, year-2025 rates on the mix component) assigns 16.6
per 1,000, 20.5 per cent of the fall, to the mix shift; the mirror split assigns -17.0
per 1,000; the symmetric Kitagawa split assigns -0.2, essentially zero
(`9x_redteam_fixes.py`). No single mix share is identified and none is quoted. What is
convention-explicit and unaffected is the mix-standardised factor: holding the segment
mix fixed, the compression factor is 1.92x at the 2009 mix and 2.85x at the 2025 mix,
against the headline 2.53x.

The two attacks together, flow-matched and mix-standardised:

| year | headline | after A | after B | after both | after both, trailing 8q and 12q inflow | after both, lagged 4q and 8q |
|---|---:|---:|---:|---:|---|---|
| 2023 | 3.79x | 3.76x | 2.65x | 3.43x | 2.32x, 1.94x | 1.45x, 1.35x |
| 2024 | 3.11x | 2.14x | 2.18x | 1.78x | 1.79x, 1.48x | 1.80x, 1.37x |
| 2025 | 2.53x | 1.62x | 1.92x | 1.40x | 1.30x, 1.41x | 1.22x, 1.43x |

Attack outcome: WEAKENED, not overturned. The wedge does not disappear in aggregate:
every computed cut of the fully attacked factor lies above 1. The fully attacked 2025
factor is 1.40x on the contemporaneous inflow denominator, and across the full window
family (trailing 4, 8 and 12 quarter windows, and lagged 4 and 8 quarter windows ending
four quarters before Y Q4, computed in `9x_redteam_fixes.py`) it spans 1.22x to 1.43x.
The least favourable defensible figure is 1.22x dated 2025, on the lagged 4-quarter
window, and that is what the abstract must carry; 62 to 79 per cent of the log
compression is removed across the family, 64 per cent at the named convention. Sampling
uncertainty is a formality beside these convention ranges (the seeded Poisson 95 per
cent interval on the named convention is 1.37 to 1.43, narrower than the convention
range itself) and is reported as such, not as the operative uncertainty.

The cohort-timing objection to attack A was answered rather than assumed away.
Possessions in a given year come from cohorts that entered arrears earlier. Recomputed
over trailing inflow windows of 4, 8 and 12 quarters, the flow-matched 2025 factor is
1.62x, 1.58x and 1.75x, and the fully attacked figure 1.40x, 1.30x and 1.41x; over
lagged 4 and 8 quarter windows the flow-matched factor is 1.55x and 1.81x and the fully
attacked figure 1.22x and 1.43x. The window effect is not monotone in either direction,
so the full family is reported and the least favourable cut is taken from the whole of
it. The implied duration share of the 2025 log compression is 48 per cent at the exact
identity and 36 to 53 per cent across the family, and is quoted as a range.

The narrowing the Stage-0 gate identified survives the attack and gets steeper. On the
headline the factor falls 33 per cent between 2023 and 2025; fully attacked it falls 59
per cent, from 3.43x to 1.40x.

The 2009 baseline is an episode peak, and the full series now says so. Across 2007 to
2025 the stock-matched rate peaks in 2008 (151.5 per 1,000) and the flow-matched rate in
2009 (270.3), so 2009 is the most favourable flow-matched baseline in the record:
against 2008 the 2025 stock-matched factor is 2.86x (flow-matched 1.19x), against 2010
it is 2.02x (1.44x), against 2019 it is 0.92x and against the 2015-19 mean 0.87x. There
is no compression at all against the pre-COVID norm; the compressed regime was fully in
place by 2015. The paper's claim is an episode-peak comparison at matched severity, not
a statement about today against the recent norm, and the manuscript states this.

## Finding 2 - compression is confined to the regulated book; outside it there is none

This is the finding the attack produced and it changes what the paper is about. It was
restated at the review round after the segment factors were given the same
convention-grid discipline as the aggregate, which the round-1 draft had not done.

| year | regulated, per 1,000 stock | non-regulated, per 1,000 stock | regulated, per 1,000 inflow | non-regulated, per 1,000 inflow |
|---|---:|---:|---:|---:|
| 2009 | 168.4 | 90.9 | 291.3 | 231.7 |
| 2023 | 22.4 | 85.4 | 49.5 | 133.1 |
| 2024 | 25.2 | 106.5 | 75.6 | 292.1 |
| 2025 | 35.9 | 111.7 | 114.1 | 340.1 |

In 2009 the two entering-case propensities were within 26 per cent of each other (291.3
against 231.7 per 1,000 of inflow); by 2025 the gap is a factor of three (114.1 against
340.1), and on the stock measure the 2009 ordering has inverted. The full within-segment
grid, computed in `9x_redteam_fixes.py` with the same cuts as the aggregate:

| segment, year | stock Q2 | flow 4q | flow 8q | flow 12q | lag 4q | lag 8q |
|---|---:|---:|---:|---:|---:|---:|
| regulated 2023 | 7.51x | 5.89x | 4.80x | 4.77x | 3.77x | 4.16x |
| regulated 2024 | 6.68x | 3.85x | 4.13x | 4.07x | 4.39x | 4.18x |
| regulated 2025 | 4.70x | 2.55x | 2.67x | 3.16x | 2.79x | 3.49x |
| non-regulated 2023 | 1.06x | 1.74x | 1.06x | 0.82x | 0.60x | 0.53x |
| non-regulated 2024 | 0.85x | 0.79x | 0.78x | 0.60x | 0.76x | 0.54x |
| non-regulated 2025 | 0.81x | 0.68x | 0.59x | 0.62x | 0.53x | 0.60x |

Pooled over 2023-25 against 2009, flow-matched: regulated 3.82x (seeded Poisson 95 per
cent interval 3.74 to 3.90), non-regulated 0.98x (0.96 to 1.01), parity. Pooled episode
against pooled episode (2008-10 against 2023-25): regulated 3.42x, non-regulated 0.80x.

The regulated book compresses at every cut, every year, both eras pooled; its least
favourable 2025 cut is 2.55x. The non-regulated book shows NO compression over the
episode: pooled 2023-25 it sits at parity with 2009. Its 2024 and 2025 cells all lie
below parity (the 2025 4-quarter cell of 0.68x has Poisson interval 0.66 to 0.70, so
count noise is not the issue; convention choice is), but 2023 spans 0.53x to 1.74x and
crosses parity with the window, and the below-parity years are exactly the years in
which the discharged moratorium backlog lands in the possession counts (mean claim to
repossession falling from 133.8 weeks at 2023 Q2 to 83.1 at 2026 Q1) while the segment's
inflow collapses (21,794 in 2023 to 13,171 in 2025). A period flow rate whose numerator
carries a multi-year queue discharge and whose denominator is a collapsing
contemporaneous inflow exceeds its steady-state value mechanically, so a behavioural
reversal is not identified separately from queue arithmetic on present data.

WITHDRAWN at the review round: the round-1 claims that an entering non-regulated arrears
case was 47 per cent more likely to end in possession in 2025 than in 2009 and 26 per
cent more likely in 2024. Each was the single most favourable cell of a grid that had
not been computed, in violation of the standing least-favourable rule. The claim the
data support at every cut is the contrast: clear regulated-book compression against no
episode-level compression outside the perimeter.

The obvious objection was tested first. If MLAR had moved loans between sections A and B,
the decomposition would be measuring a reclassification. It has not: the five largest
quarterly moves in the regulated share of the loan book all fall in 2007 and 2008, the
period of rapid book growth, and the moves at the two candidate regulatory dates are 0.0032
at the 2014 mortgage market review and 0.0016 at the 2016 mortgage credit directive,
against a series standard deviation of quarterly moves of 0.0060. No definitional break is
visible. A deeper composition caveat survives the break test and is stated with the
finding: the non-regulated book shrinks from 8.70m accounts in 2007 Q1 to 2.11m in 2026
Q1, its 2009 arrears book blending legacy pre-2004 owner-occupier loans with buy-to-let
while its 2025 book is close to pure buy-to-let, where possession is the standard remedy;
a within-buy-to-let propensity comparison could show no change at all, and MLAR cannot
run it.

Institutional scope, corrected at the review round. The Mortgage Arrears Pre-Action
Protocol applies to unregulated residential mortgages as well as regulated ones, and the
2020 possession stay applied to all Part 55 possession claims; of the four institutions
the round-1 draft listed, only MCOB conduct rules and the Mortgage Charter align cleanly
with the MLAR section A/B boundary. The stay's universality is itself informative: both
books were stayed, and only the regulated book compressed, which points the incidence at
the perimeter-aligned instruments rather than the universal ones.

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
quoted without it. The round-1 figure of 6.74 per 1,000, 22.5 per cent, came from an iid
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

1. The central claim is restated at its least favourable cut. The round-1 draft carried
   the non-regulated reversal at its single most favourable cell (0.68x flow-matched
   2025, "47 per cent more likely"). The full six-cut grid per segment-year, pooled
   factors and seeded Poisson intervals now exist (Finding 2). Pooled 2023-25 the
   non-regulated factor is 0.98x (interval 0.96 to 1.01), parity with 2009; the claims
   "47 per cent more likely" (2025) and "26 per cent more likely" (2024) are WITHDRAWN
   and replaced by the contrast that survives every cut: regulated compression (least
   favourable 2025 cut 2.55x, pooled 3.82x) against no episode-level compression
   outside the perimeter.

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
   moving-block bootstrap null. Corrected from 6.74 per 1,000 (22.5 per cent) to 11.6
   per 1,000 (39 per cent): the design is 1.7 times weaker than claimed. The null
   verdict stands (+0.73 sits deep inside every null interval).

5. Minor corrections, all applied: the in-possession sensitivity is dated 2025 (deltas
   0.14x in 2023, 0.10x in 2024, 0.04x in 2025); the geography fixed effects are
   authority-type effects, not region effects; the duration measure is labelled an
   implied turnover ratio and its share quoted as a range (36 to 53 per cent, 48 at the
   exact identity); the 2009 baseline is framed as an episode peak with the full R(Y)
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
  attack shows that reading it as a change in possession propensity overstates the change
  by a factor of 1.56 in duration and a further 1.16 in segment mix against 2025.
- Attack A's denominator. MLAR item 1 counts cases moving into the 1.5 to 2.5 per cent
  band during the quarter, so a borrower who cures and re-enters is counted twice. If
  re-entry churn had changed materially between eras the duration measure would be
  contaminated; the performance measure in Finding 9 (46.4 per cent in 2009 Q2, 48.3 per
  cent in 2025 Q2) is the best available check and it shows little change, but it is a
  check and not a proof. The trailing-window sensitivity in Finding 1 bounds the separate
  cohort-timing problem.
- Attack B's segments. Regulated and non-regulated are MLAR's own definitions and the
  boundary was tested for a definitional break and none found. The non-regulated segment is
  nevertheless a shrinking, ageing book: its loan count falls from 8.70m in 2007 Q1 to 2.11m
  in 2026 Q1, so its composition is changing in ways the published data cannot describe, and
  the reversal in Finding 2 is a fact about that segment as published rather than a
  statement about a fixed population of loans.
- Scope joints, all measured rather than assumed. MoJ series are England and Wales, MLAR
  and the UK Finance possession series are UK, CML table 1300 is UK. The two UK-scope
  possession series agree to within 8 to 22 per cent depending on year (UK Finance over
  MLAR: 0.923 in 2009, 0.826 in 2023, 0.785 in 2024, 0.895 in 2025) and both are used, so
  the headline is never dependent on one publisher.
- Vintage. The MoJ CSVs and ODS are the 2026 Q1 snapshot. 2025 carries a revision marker
  in Table 1 and 2026 Q1 is provisional and a partial year. The FCA notes that some arrears
  cases were reclassified as possessions in 2025 Q2 as a reporting improvement; the
  aggregate stock-flow residual at that quarter is +23 cases against a mean absolute
  residual of 234 across the 76 available quarters, so the reclassification is not
  detectable at section-C level and no adjustment was made.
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

## What changes for the manuscript

1. The abstract carries a scope-explicit, dated, attacked figure: on UK MLAR data the
   possession rate per arrears case in 2009 was 2.53 times its 2025 level (3.79x against
   2023, 3.11x against 2024), and once the measure is matched flow to flow and standardised
   for the regulated and non-regulated mix, 1.40x on the named convention and 1.22x at the
   least favourable cut of the window family. The retired 4.49x and 4.50x must not appear
   except as a documented correction.
2. The paper's subject changes from "forbearance compressed the UK possession pipeline" to
   "forbearance compressed the REGULATED possession pipeline, while the non-regulated
   pipeline shows no episode-level compression at all". Finding 2 is the paper, restated
   at its least favourable cut; the single-cell reversal claims are withdrawn.
3. Roughly half of what looked like compression against 2025 is arrears cases lasting
   longer rather than fewer of them ending in possession (36 to 53 per cent across window
   conventions). Both are forbearance outcomes and the loss-given-default argument in RQ4
   needs the second, so the manuscript must carry the decomposition, not the aggregate.
4. RQ2 is a null with a 39 per cent minimum detectable effect and a failed placebo. It
   should be written as a measurement limit on what public quarterly data can detect, not
   as evidence that the Charter did nothing.
5. RQ3 gains a real result and loses its stated hypothesis: leverage raises claims and
   lowers possessions, with the authority-type caveat of Finding 6 attached.
