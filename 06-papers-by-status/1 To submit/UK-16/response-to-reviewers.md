# UK-16 response to reviewers and verification record (rounds 1 and 2)

This letter records two rounds of adversarial review and what each did to the paper.
Round 1: the draft titled "Arrears Without Possessions: The UK Mortgage Forbearance
Wedge Lives Inside the Regulatory Perimeter and Reverses Outside It" was returned by
two referees, both recommending major revision, and in parallel by an adversarial
verifier whose only task was to refute the paper's claims against its own pipeline
(178 claims checked, two material failures, three minor). Round 2: the revised draft
went through the programme's registered attack protocol (five attacks with
falsification bars fixed in advance, attacks/ATTACK-REGISTER-V2.md and
attacks/V2-RUN.md) and a machine-derived envelope check of every published bound
(attacks/ENVELOPE-CHECK.md, 102 published cells reproduced before any extreme was
trusted). Round 1 withdrew the reversal claim and restated the segment contrast at its
least favourable cut. Round 2 withdrew the segment contrast itself, and the paper was
reframed as a measurement paper on the aggregate pipeline. Nothing was conceded on the
strength of any report alone: every material finding, in both rounds, was recomputed
against the raw MLAR workbook and the MoJ court file before any text changed, and
where reviewer numbers did not survive recomputation that is recorded too.

## Round 2: what the registered protocol and the envelope check changed

The round-1 revision carried, as its central finding, compression confined to the
regulated book (least favourable 2025 cut 2.55, pooled 3.82) against a non-regulated
book at pooled 0.98, read as parity; every element of that claim set is withdrawn.
Four registered attacks and one envelope finding did the work; the numbers below are
in the Round 2 section of RESULTS.md and throughout the revised manuscript.

1. The comparison straddles a documented boundary move (V2-A1; verdict UNDERPOWERED,
   terminal, with both registered substantive routes returning OVERTURNED). The MLAR
   workbook dates a second-charge reclassification to 2016Q1 and states it three
   times, once each for loan counts, arrears cases and possession cases. In the
   arrears-case series, the series the claim uses, the regulated share steps by 25.55
   times the derived noise floor at that quarter, and 12.3 per cent of the post-move
   regulated arrears denominator arrives in the move quarter. The round-1 break test
   had been run on the loan-count share, where the same move is 2.44 times the noise
   floor; its no-break conclusion is withdrawn as an artefact of testing the wrong
   series. Held to label-stable windows, the segment contrast is 1.48 (pre-move) and
   1.91 (post-move) against 3.88 straddling, and the label-stable contrast fails the
   certified power floor under realised dispersion (SE of the log contrast 0.2341
   against the 0.20 allowance; quasi-Poisson phi 80.62 and 33.57; counts-only
   intervals about 7.5 times too narrow). UNDERPOWERED is terminal in this programme
   and may not be read as support for either side.
2. The terminal year carries its own documented change (V2-A4; OVERTURNED). The FCA
   reclassified arrears cases as possessions at 2025Q2. The estimated segment-level
   excess (272 cases regulated, 150 non-regulated) moves the pooled statistics by
   only 1.1 to 5.8 per cent, but excluding 2025 moves the pooled non-regulated factor
   from 0.983 to 1.167, so the parity reading was not stable to dropping the single
   year carrying the documented change, and it is withdrawn. The round-1 section-C
   stock-flow residual check (+23 against a mean absolute residual of 234) is
   superseded: a reclassification obeying the stock-flow identity is invisible to
   that residual by construction.
3. The published floors were not minima of their derived spaces (V2-A2; OVERTURNED).
   On the grid of every feasible inflow window and lag, the retired regulated 2025
   floor of 2.554 has true minimum 2.179 (one-quarter window, lag 3), and the retired
   mix-standardised aggregate floor of 1.220 has true minima 0.686 (one-quarter
   window, lag 11, against 2024) and 0.974 (2025, lag 4), so the round-1 sentence
   that every computed cut of that aggregate lies above 1 was false on the derived
   space independently of the boundary problem. Both quantities are withdrawn.
4. The incidence attribution does not survive dating (V2-A5; WEAKENED). The largest
   step in the segment log ratio is +0.608 at 2021Q1, the moratorium unwind, an
   instrument that covered both books; the largest step at any conduct-instrument
   date is 0.427. The round-1 sentence attributing the wedge to where the
   perimeter-aligned instruments bind is withdrawn.
5. The envelope check confirmed what survives and priced what does not. The headline
   convention grid is confirmed exactly at floor and ceiling in every year (2025:
   2.48 to 2.65), the first bound in the paper to be certified at both ends from the
   derived space; the severity family is confirmed at every cell (to 10.59); the
   flow-matched floors on the paper's own window family are true minima (1.55 for
   2025). On the full data-derived window-lag grid the flow-matched floor is lower:
   1.40 restricted to windows of at least four quarters (winning cell w=4, l=2, a lag
   the pre-registered family never evaluated) and 1.26 at the least favourable
   computable cell (w=1, l=4), with 0 of 468 computable cells at or below parity; and
   the duration-share family range quoted at round 1 (36 to 53 per cent) is
   superseded by the derived envelope, 34.8 to 53.0 per cent. The abstract now
   carries the derived-grid floors and the parity census in place of the withdrawn
   segment contrast.

Consequences for the deliverable: the title loses the perimeter clause (the round-1
revision was titled "Arrears Without Possessions: The UK Mortgage Forbearance Wedge Is
Confined to the Regulatory Perimeter"; that title is withdrawn); Section 5.3 now
reports the boundary audit as a documented measurement limit, with the data
requirement named (a publisher backcast of the pre-2016 sections or loan-level data
carrying the regulatory flag); and the target journal changes accordingly, from a
financial-stability pitch to a housing-policy measurement pitch.

## Round 1 point-by-point, with round-2 status notes

### 1. The central objection: the reversal was the single most favourable cell of an uncomputed grid (referee 1 major 1, referee 2 major 2; verifier minor on the missing interval)

Finding. The round-1 submission's abstract carried "regulated 2.55, non-regulated
0.68, 47 per cent more likely" on one cut, with no interval, no window sensitivity and
no pooling, while the aggregate statistic it replaced carried a convention grid and
its least favourable cut. Confirmed, recomputed in full, and the reversal claim was
withdrawn at round 1. The complete within-segment grid was computed (preserved in
Finding 2 of RESULTS.md): the non-regulated 2025 factor spans 0.53 to 0.81 across the
six cuts (the quoted 0.68 was not even the most conservative single-year cell; the
stock-matched cut is 0.81), pooled 2023-25 the factor is 0.98 (interval 0.96 to
1.01), and the 2023 figure spans 0.53 to 1.74, crossing 1 with the window. Round-2
status: the restated contrast (regulated compression against none outside) is itself
withdrawn, because the segment comparison straddles the 2016Q1 boundary move and the
label-stable remainder is underpowered; see the Round 2 section above. No segment
claim, positive or negative, is now carried.

### 2. The court-backlog mechanics behind the reversal's timing (referee 2 major 3)

Confirmed and incorporated at round 1. The below-parity non-regulated readings
coincide with mean claim-to-repossession time falling from 133.8 weeks (2023 Q2) to
83.1 (2026 Q1, provisional), so a behavioural reversal was never identified separately
from backlog discharge, and the paper said so. The referee's proposed cohort
reallocation using the MoJ lag distribution would apportion UK lender possessions with
an England-and-Wales court lag distribution across a scope joint the paper measures at
8 to 22 per cent; the pooled-episode statement was the honest fix. One point in the
referee's account did not survive the full grid: the below-parity cells are not
confined to 2024-25, because the lagged-window 2023 cells (0.60, 0.53) also sit below
1. Round-2 status: the whole segment grid is retired with the boundary finding, which
subsumes this point; the backlog-discharge mechanics survive as part of Finding 4 of
RESULTS.md (the aggregate narrowing is normalisation).

### 3. Methods stated a symmetric Kitagawa decomposition; the code computes a base-weighted split (verifier material 1, referee 1 major 1, referee 2 major 2)

Confirmed and corrected at round 1. The implemented split computes the rate component
at 2009 shares and the mix component at year-Y rates; the round-1 Methods printed the
averaged-weight symmetric form. All three conventions were computed for all three
years: for 2025 the mix component is +16.6 per 1,000 base-weighted, -17.0 under the
mirror split and -0.2 under the symmetric form, so no point mix share is identified
and none was quoted thereafter. One refinement to the reviews: the convention range is
wider than the "0 to 20.5 per cent" all three reports quoted, because the mirror basis
is negative (-21 per cent). Round-2 status: the mix-standardised factors (1.92 at the
2009 mix, 2.85 at the 2025 mix) and the combined chain are withdrawn outright with the
segment apparatus, since the weights straddle the 2016Q1 boundary move; the
convention-dependence record stands as a record.

### 4. The MDE was inconsistent with the paper's own null (verifier material 2, referee 2 major 6, referee 1 minor 1)

Confirmed and corrected everywhere at round 1, including the abstract. The round-1
figure of 6.74 per 1,000 (22.5 per cent of the pre-Charter mean) is withdrawn: it came
from an iid formula while the paper's inference uses a moving-block bootstrap whose 95
per cent null interval is -8.12 to +8.04, and a shift of 6.74 sits inside that
interval, so it cannot be a minimum detectable effect. The corrected MDE, computed
from the same bootstrap null the inference uses, is 11.6 per 1,000, 39 per cent of the
pre-Charter mean. The referee's companion request, the estimate excluding the
provisional 2026 Q1 quarter, is in the paper: shift +0.67 (+2.2 per cent), MDE 11.8
(39.4 per cent). The null verdict stands at every variant; what changed is the
design's claimed power, overstated by a factor of 1.7. Round-2 status: unchanged; the
Charter null with the corrected detection limit is part of the surviving claim set.

### 5. The standing-rule breach the reviewers did not find: lagged windows lower the attacked floor (referee 1 major 5, outcome opposite to the referee's assurance)

Referee 1 demanded lagged inflow windows and asserted they could only raise the
flow-matched factor. The demand was implemented at round 1 and the assurance is wrong:
the lagged 8-quarter factors are 1.97/1.88/1.81 for 2023/2024/2025, exactly as the
referee computed, but the lagged 4-quarter window gives 1.55 for 2025, below the
contemporaneous 1.62, and the combined figure on that window was 1.22, below the 1.30
the round-1 submission carried as its floor. Round-2 status: this episode is now one
instance of the general defect the envelope check measures. The combined figures
(1.40, 1.22) are withdrawn with the segment apparatus; for the surviving flow-matched
factor, the derived grid shows the same phenomenon one level deeper: the family floor
1.55 is not the floor of the full window-lag space, which is 1.40 at windows of four
quarters or more (at lag 2, which no reviewer and no earlier draft evaluated) and 1.26
over all computable cells, with the sign nonetheless surviving at every one of the 468
computable cells. The abstract carries the derived floors.

### 6. Poisson intervals manufactured precision (referee 1 major 3, referee 2 minor 9)

Confirmed and corrected at round 1. The round-1 submission quoted "1.40 (95 per cent
interval 1.37 to 1.43)" while its own least favourable cut lay outside that interval;
the abstract stopped quoting Poisson intervals, and convention-and-window ranges lead
everywhere, with the simulation intervals reported in the body as the formality the
paper itself says they are. Round-2 status: strengthened and generalised.
V2-A3 estimated the dispersion actually present (quasi-Poisson phi 80.62 and 33.57 on
the label-stable window; counts-only intervals about 7.5 times too narrow) and the
manuscript now reports dispersion-aware intervals wherever an interval appears at all;
the one separation the wider intervals still support (pooled published series, interval
on the contrast 3.18 to 4.74) is reported alongside the reason it is not perimeter
evidence (the quantity straddles the boundary move).

### 7. The 2009 baseline is an episode peak (referee 1 major 4)

Confirmed and incorporated at round 1; unchanged at round 2. The full R(Y) series
2007-25 on both conventions is in the paper: the stock-matched rate peaks in 2008
(151.5 per 1,000), the flow-matched rate in 2009 itself (270.3), so flow-matched
factors against 2009 are upper bounds with respect to baseline choice. The referee's
alternative-baseline figures reproduce exactly: against 2008 the 2025 stock-matched
factor is 2.86 (flow-matched 1.19), against 2010 it is 2.02 (1.44), against 2019 it is
0.92, against the 2015-19 mean 0.87. The manuscript states that against the pre-COVID
norm there is no compression at all. The envelope stage additionally recorded the one
dismissal a referee could contest, the baseline year as a derived dimension: C(Y) is
defined with the 2009 reference, and the framing sensitivity above is the published
answer.

### 8. Composition one level down: legacy owner-occupiers, buy-to-let and vintage quality (referee 2 major 4)

Incorporated at round 1 as far as the data allow: the 2009 non-regulated arrears book
blends legacy pre-2004 owner-occupiers with buy-to-let while the 2025 book is close to
pure buy-to-let, where possession is the standard remedy and receiver routes bypass
forbearance; a within-buy-to-let comparison could show no change at all; and the
regulated book's compression partly reflects post-MMR vintage quality. Round-2 status:
the referee's deeper point is vindicated beyond its own terms. The round-1 disposal of
the referee's 2016 second-charge observation ("no longer carries weight in the
argument" because the reversal had been withdrawn) was wrong: the 2016 migration is
exactly the boundary move that retires the whole segment comparison, and the round-1
break test that kept the A/B split alive was run on the wrong series (loan counts,
where the move is 2.44 times the noise floor, against 25.55 times in the arrears
series). The within-buy-to-let composition caveat is retained in the manuscript as an
untested confound attaching to any future segment analysis; it cannot be tested on any
public source that splits arrears and possessions jointly by product and section, and
the paper says so rather than decorating it.

### 9. Institutional scope: two of the four named instruments covered both books (referee 2 major 5)

Confirmed and corrected at round 1: the Pre-Action Protocol applies to unregulated
residential mortgages and the 2020 stay applied to all Part 55 possession claims, so
only MCOB and the Mortgage Charter align with the MLAR A/B boundary. Round-2 status:
the affirmative use of the stay's universality (both books stayed, one compressed) is
withdrawn with the segment contrast, and the timing scan points the segment divergence
at the stay's unwind itself (largest step +0.608 at 2021Q1 against a largest
conduct-instrument step of 0.427), which completes the retirement of the incidence
reading. The scope corrections themselves stand as institutional background in the
manuscript.

### 10. Pre-specification claims not supported by the shipped record (referee 1 major 6)

Confirmed and corrected at round 1. STAGE0.md names the severity crosswalk and scope
harmonisation as robustness axes; it does not name stock-flow matching or segment
composition, and all "pre-specified" language for those two was removed, with the
record stating they were specified at the design of the attack step. Attack C's gate
provenance is genuine and its description is retained. Round-2 status: unchanged; the
registered protocol of round 2 is itself the pre-specification instrument for
everything round 2 asserts, with falsification bars written before computation and
positive controls run first (five of five admissible).

### 11. Minor points from round 1, all applied unless stated

- Non-monotone window claim (referee 2 minor 1): the round-1 sentence that a longer
  denominator window mechanically raises the factor is false on the paper's own
  numbers (8-quarter 1.58 below 4-quarter 1.62); replaced by a non-monotonicity
  statement, which the round-2 grid confirms across the full space.
- Authority-type effects (verifier minor, referee 2 minor 2): the E06/E07/E08/E09
  prefix encodes authority type, not region; renamed throughout, with the consequence
  stated (north-south geography unabsorbed, the leverage gradient carries a geography
  caveat) and the ITL1 rerun recorded as revision work.
- In-possession sensitivity dated (verifier minor): deltas are 0.14 (2023), 0.10
  (2024), 0.04 (2025); the statement is dated 2025.
- Reference 4 (referee 2 minor 4, referee 1 minor 3): updated to FSA Finalised
  Guidance FG11/15, October 2011, with the Bank of England FSR December 2011 as
  carrying citation, flagged for the dedicated reference-verification pass.
- Absolute negative claim softened to "to our knowledge" (referee 1 minor 6).
- UK Finance possessions cannot be split by MLAR segment (referee 1 minor 5): moot at
  round 2 for the segment claim, which is withdrawn; the UK Finance numerator now
  enters the aggregate envelope instead, where crossing it with the window family is
  what exposed the understated family ceilings.
- Provisional flags at point of use for 2026 Q1 values (referee 2 minor 7): applied.
- Price-to-income coverage (referee 2 minor 8): the round-1 "317" was the house-price
  index join count; the 2025 cross-section is 312 of 318, and all six missing
  authorities are named. The referee's guess of a single missing authority was short
  of the truth.
- Claim-to-order interval harmonised at 12.9/17.0 weeks (referee 1 minor 12).
- Denominator includes in-possession cases stated in Section 4.1, not only 5.4
  (referee 1 minor 11).
- Abstract self-characterisation "is an honest null" removed (referee 2 minor 5); the
  estimate, interval and corrected MDE speak for themselves.
- Negative-binomial robustness column (referee 1 minor 8): not rerun; the manuscript
  states why HC1 sandwich errors are consistent under overdispersion. Recorded as
  revision work if the editor wants the column.
- Lag-correlation description (referee 1 minor 10): retained as description, one
  sentence.
- Deepest-band 7.33 (referee 2 minor 6): the round-2 abstract carries it again, now
  with the envelope confirmation that every severity cell in every year sits above
  the headline cell, which answers the referee's original precision concern in the
  informative direction.
- Aron-Muellbauer 2011 published version (referee 1 minor 9): deferred to the
  reference-verification pass.

## Claims withdrawn, both rounds

Withdrawal is the honest outcome in each case and we list them rather than leave them
to be inferred from the diff.

1. Withdrawn at round 1: the non-regulated reversal ("47 per cent more likely" in
   2025 and "26 per cent more likely" in 2024, both withdrawn), each the single most
   favourable cell of an uncomputed grid.
2. Withdrawn at round 1: the behavioural reading of "reverses".
3. Withdrawn at round 1: the 1.30 floor, replaced then by 1.22.
4. Withdrawn at round 1: the point Kitagawa mix share (16.6 per 1,000, 20.5 per
   cent).
5. Withdrawn at round 1: the 6.74 per 1,000 (22.5 per cent) detection limit,
   replaced by 11.6 (39 per cent).
6. Withdrawn at round 1: the "identified as strongest at the design gate" provenance
   for attacks A and B.
7. Withdrawn at round 1: the undated in-possession sensitivity.
8. Withdrawn at round 1: the four-instrument incidence sentence.
9. Withdrawn at round 2: the segment contrast itself, in every form (regulated least
   favourable 2.55 and pooled 3.82, both withdrawn; non-regulated pooled 0.98 with
   its parity reading, withdrawn; the perimeter-confinement titles and sentences).
10. Withdrawn at round 2: the mix-standardised chain (1.40 named convention, 1.22
    least favourable, both withdrawn) and the sentence that every computed cut of it
    lies above 1 (derived-grid minimum 0.686).
11. Withdrawn at round 2: the round-1 no-definitional-break conclusion, an artefact
    of testing loan-count shares.
12. Withdrawn at round 2: the section-C residual dismissal of the 2025Q2
    reclassification.
13. Withdrawn at round 2: the round-1 duration-share family range (36 to 53 per
    cent, superseded), replaced by the derived 34.8 to 53.0.
14. Withdrawn at round 2: the incidence attribution to MCOB and the Charter, the
    divergence dating instead to the moratorium unwind. What survives is the aggregate
claim set in the abstract: the envelope-confirmed headline (2.53; floor 2.48), the
duration share, the flow-matched propensity floors (1.62 named; 1.55 family; 1.40 at
w >= 4; 1.26 all cells; above parity at all 468 computable cells), severity to 7.33,
the episode-peak dating, the Charter null with its 39 per cent MDE, and the
geography, crosswalk, funnel-conversion, forbearance-measure and arrears-balance
findings.

## Where the reviews were wrong, both rounds

1. Referee 2's segment window figures are wrong. The report states the 2025
   non-regulated factor is "roughly 0.74-0.87" on trailing 8- and 12-quarter windows;
   the data give 0.59 and 0.62, and referee 1's figures (0.68/0.59/0.62 non-regulated,
   2.55/2.67/3.16 regulated) reproduce exactly. The error changed nothing downstream
   at round 1, and the whole grid is retired at round 2 in any case.
2. Referee 1's assurance that lagged windows only raise the factor is wrong, and its
   being wrong mattered: the lagged 4-quarter window lowered the round-1 floor from
   1.30 to 1.22. Round 2 shows the same defect one level deeper: the never-evaluated
   lag 2 lowers the surviving flow-matched floor from 1.55 to 1.40 at four-quarter
   windows. Had either round implemented reviewer demands without recomputation, the
   paper would have carried a least favourable figure that was not least favourable.
3. All three round-1 reports quoted the mix-share convention range as "0 to 20.5 per
   cent"; the mirror basis gives -21 per cent, so the dependence was stronger than the
   reviewers claimed for their own conclusion.
4. All three round-1 reports treated the below-parity non-regulated cells as confined
   to 2024-25; the lagged 2023 cells (0.60, 0.53) also sit below 1. This broadened a
   pattern that round 2 then retired wholesale with the boundary finding.
5. The round-1 disposal of referee 2's second-charge observation (point 8 above) was
   itself an error of ours, corrected at round 2: the 2016 migration the referee
   raised is the boundary move that retires the segment comparison.

## Standing

Both referees judged the round-1 draft unpublishable as it stood; we agreed, revised,
and then subjected the revision to a registered protocol that overturned its central
finding as well. The paper now claims exactly what survived both rounds: an
envelope-confirmed aggregate compression factor with an exact duration-propensity
decomposition, a propensity fall that is real at every computable cell of its derived
space but materially smaller at its floor than any earlier draft stated, a severity
composition that moves the other way, a bounded Charter null, the geography and
era-comparison results, and a documented demonstration that the regulatory-perimeter
question the earlier drafts answered cannot be answered on the published tables, with
the data requirement named. The full recomputation is deterministic at seed zero
(`code/9x_redteam_fixes.py` and `code/v2/` with byte-identical JSON outputs across
repeated runs), so every correction in this document can be checked independently of
our description of it.
