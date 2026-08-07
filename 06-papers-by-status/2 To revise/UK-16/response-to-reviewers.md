# UK-16 response to reviewers (round 1)

The draft titled "Arrears Without Possessions: The UK Mortgage Forbearance Wedge Lives
Inside the Regulatory Perimeter and Reverses Outside It" was returned by two referees,
both recommending major revision, and in parallel by an adversarial verifier whose only
task was to refute the paper's claims against its own pipeline. The verifier checked 178
claims and returned a failing verdict with two material failures (a Methods-versus-code
contradiction in the mix decomposition, and a minimum detectable effect computed under
an iid formula inconsistent with the paper's own bootstrap null) and three minor ones.
Both referees, independently and from different directions, raised the same central
objection: the paper's self-declared central finding, the non-regulated reversal quoted
in the abstract as "0.68, 47 per cent more likely", had never received the
least-favourable-cut discipline the paper applied to the statistic it replaced.

Nothing was conceded on the strength of the reports alone. Every material finding was
recomputed against the raw MLAR workbook and the MoJ court file before any text was
altered (`code/9x_redteam_fixes.py`, output in `results/redteam_fixes.json`, written up
in the Red-team corrections section of `RESULTS.md`). Most held. Two of the reviewers'
own numerical claims did not survive recomputation and are recorded below, and the
recomputation surfaced one standing-rule breach that none of the three reports found:
extending the window family in the direction referee 1 demanded lowers the fully
attacked floor below the figure the round-1 abstract carried, so the abstract now
carries a smaller number than any reviewer asked for.

The revision withdraws the reversal claim outright, restates the central finding at its
least favourable cut, changes the paper's title, corrects the decomposition convention,
the detection limit and the institutional scope, and adds a robustness grid, a baseline
sensitivity and a lagged-window family the round-1 draft lacked. The finding is
narrower, better identified and, we would argue, more useful than the version the
referees read.

## Point-by-point

### 1. The central objection: the reversal was the single most favourable cell of an uncomputed grid (referee 1 major 1, referee 2 major 2; verifier minor on the missing interval)

Finding. The abstract carried "regulated 2.55, non-regulated 0.68, 47 per cent more
likely" on one cut: flow-matched, contemporaneous 4-quarter inflow, single year 2025,
no interval, no window sensitivity, no pooling, while the aggregate statistic it
replaced carried a convention grid and its least favourable cut.

Confirmed, recomputed in full, and the claim is withdrawn. The complete within-segment
grid now exists (Table 4 panel B): stock-matched Q2, trailing 4-, 8- and 12-quarter
flow-matched windows, and lagged 4- and 8-quarter windows ending four quarters before
Y Q4, each for 2023, 2024 and 2025, with seeded Poisson intervals, pooled 2023-25
comparisons and a pooled-episode (2008-10 versus 2023-25) comparison. The non-regulated
2025 factor spans 0.53 to 0.81 across the six cuts (the quoted 0.68 was not even the
most conservative single-year cell; the stock-matched cut is 0.81). Pooled over 2023-25
against 2009 the factor is 0.98, Poisson interval 0.96 to 1.01: parity. The 2023 figure
spans 0.53 to 1.74 and crosses parity with the window. Every 2024 and 2025 cell sits
below parity, so the below-parity readings are broad, but they coincide exactly with
the years the discharged moratorium backlog lands in the possession counts while the
segment's inflow collapses from 21,794 to 13,171, and a period flow rate with a
queue-discharge numerator and a collapsing contemporaneous denominator exceeds its
steady-state value mechanically. The restated finding, carried in the abstract at its
least favourable cut: compression is confined to the regulated book (2.55 at its least
favourable 2025 cut, 3.82 pooled, interval 3.74 to 3.90) and the non-regulated book
shows no compression over the episode (0.98 pooled, parity). No behavioural reversal is
claimed. The title no longer contains the word "reverses".

### 2. The court-backlog mechanics behind the reversal's timing (referee 2 major 3)

Confirmed and incorporated rather than argued with. The revision states in Section 5.3
that the below-parity years coincide with mean claim-to-repossession time falling from
133.8 weeks (2023 Q2) to 83.1 (2026 Q1, provisional), and states explicitly that a
behavioural reversal is not identified separately from backlog discharge on present
data. The referee's proposed cohort reallocation using the MoJ lag distribution would
require apportioning UK lender possessions with an England-and-Wales court lag
distribution across a scope joint the paper measures at 8 to 22 per cent; we judged the
pooled-episode statement the honest fix and implemented that. One point in the
referee's account does not survive the full grid: the reversal is not strictly confined
to 2024-25, because the lagged-window 2023 cells (0.60, 0.53) also sit below parity.
This strengthens the breadth of the below-parity pattern and does nothing to rescue its
identification, so the conclusion is unchanged.

### 3. Methods stated a symmetric Kitagawa decomposition; the code computes a base-weighted split (verifier material 1, referee 1 major 1, referee 2 major 2)

Confirmed and corrected. `kitagawa()` in `04_attack.py` computes the rate component at
2009 shares and the mix component at year-Y rates; the round-1 Methods printed the
averaged-weight symmetric form, and the printed 64.3/16.6 per 1,000 (20.5 per cent mix
share) do not satisfy the printed equation. All three conventions are now computed for
all three years (`9x_redteam_fixes.json`, M1): for 2025 the mix component is +16.6 per
1,000 base-weighted, -17.0 under the mirror split and -0.2 under the symmetric form,
i.e. a mix share of +20.5, -21.0 or -0.2 per cent of the fall depending on basis.
Section 4.3 now states the base-weighted split the code implements and reports the
convention range; Section 5.2 and the abstract no longer quote any point mix share. The
convention-explicit objects, the mix-standardised factors (1.92 at the 2009 mix, 2.85
at the 2025 mix) and the combined attacked chain, are unaffected, as both referees and
the verifier agreed. One refinement to the reviews: the range is wider than the
"0 to 20.5 per cent" all three reports quoted, because the mirror basis is negative.

### 4. The MDE was inconsistent with the paper's own null (verifier material 2, referee 2 major 6, referee 1 minor 1)

Confirmed and corrected everywhere, including the abstract. The published 6.74 per
1,000 (22.5 per cent) came from 2.802 x sd/sqrt(11) on iid detrended residuals, while
the paper's inference uses a moving-block bootstrap whose 95 per cent null interval is
-8.12 to +8.04; a shift of 6.74 sits inside that interval and could not be rejected, so
it cannot be a minimum detectable effect. Recomputed three ways (implied SE from the
stored interval; a fresh seeded bootstrap, normal and percentile forms) the MDE is
11.56 to 11.58 per 1,000, 38.5 to 38.6 per cent of the pre-Charter mean; the
manuscript carries 11.6, 39 per cent. Referee 1's companion request, the estimate
excluding the provisional 2026 Q1 quarter, is added: shift +0.67 (+2.2 per cent), MDE
11.8 (39.4 per cent). The null verdict stands at every variant; what changes is the
design's claimed power, which was overstated by a factor of 1.7. Section 4.5 now states
that the detection limit and the inference share one null, and Section 4.5 also flags
the England-and-Wales over UK scope joint in the ITS outcome, which referee 2 noted
was measured nowhere.

### 5. The standing-rule breach the reviewers did not find: lagged windows lower the attacked floor (referee 1 major 5, outcome opposite to the referee's assurance)

Referee 1 demanded lagged inflow windows and asserted they could only raise the
flow-matched factor, concluding "there is no compliance breach". The demand was
implemented and the assurance is wrong. The lagged 8-quarter factors are 1.97/1.88/1.81
for 2023/2024/2025, exactly as the referee computed, but the lagged 4-quarter window
gives 1.55 for 2025, below the contemporaneous 1.62, and the fully attacked figure on
that window is 1.22, below the 1.30 the round-1 abstract carried as its least
favourable cut. Under the programme's standing rule the abstract now carries 1.22, and
the share of the log compression removed is quoted as 62 to 79 per cent across the
family. The duration attribution is likewise restated as a range, 36 to 53 per cent
with 48 at the exact identity, and D(Y) is relabelled an implied turnover duration with
the steady-state caveat attached, as the referee asked.

### 6. Poisson intervals manufactured precision (referee 1 major 3, referee 2 minor 9)

Confirmed and corrected. The abstract quoted "1.40 (95 per cent interval 1.37 to
1.43)" while the paper's own least favourable cut lay outside that interval. The
abstract no longer quotes any Poisson interval; convention-and-window ranges lead
everywhere, and the simulation intervals are reported in the body as the formality the
paper's own Section 4.1 says they are, with an explicit superpopulation caveat. "The
probability that the fully attacked factor lies below 1 is zero to four decimal
places" is replaced by the deterministic statement that every computed cut lies above
1, with the model-based statement conditioned on the Poisson superpopulation where it
appears. The segment factors, which carried no uncertainty at all, now carry seeded
Poisson intervals; the verifier's rough interval on the 0.681 cell (0.66 to 0.70)
reproduces exactly (0.659 to 0.704).

### 7. The 2009 baseline is an episode peak (referee 1 major 4)

Confirmed and incorporated. The full R(Y) series 2007-25, both conventions, is now in
Section 5.2 and `redteam_fixes.json`: the stock-matched rate peaks in 2008 (151.5 per
1,000), the flow-matched rate in 2009 (270.3), so 2009 is the most favourable
flow-matched baseline in the record. The referee's alternative-baseline figures
reproduce exactly: against 2008 the 2025 stock-matched factor is 2.86 (flow 1.19),
against 2010 it is 2.02 (1.44), against 2019 it is 0.92, against the 2015-19 mean
0.87. The manuscript now states that against the pre-COVID norm there is no compression
at all and that the paper's claim is an episode-peak comparison at matched severity,
with flow-matched factors upper bounds with respect to baseline choice.

### 8. Composition one level down: legacy owner-occupiers, buy-to-let and vintage quality (referee 2 major 4)

Incorporated as far as the data allow. Section 5.3 now states that the 2009
non-regulated arrears book blends legacy pre-2004 owner-occupiers with buy-to-let while
the 2025 book is close to pure buy-to-let, where possession is the standard remedy and
receiver routes bypass forbearance; that a within-buy-to-let comparison could show no
change at all; and, symmetrically, that the regulated book's compression partly
reflects post-MMR vintage quality, citing the latent-quality channel in Aron and
Muellbauer. The referee's proposed within-BTL rate from UK Finance monthly-band data
requires a new data pull and a months-to-balance bridge per segment; it is recorded as
revision work, not claimed. The referee's observation that the 2016 second-charge
migration biases against the (now withdrawn) reversal no longer carries weight in the
argument, and the A/B break test remains as run, on loan-count shares, with its limits
stated.

### 9. Institutional scope: two of the four named instruments covered both books (referee 2 major 5)

Confirmed and corrected. The Pre-Action Protocol applies to unregulated residential
mortgages and the 2020 stay applied to all Part 55 claims; only MCOB and the Mortgage
Charter align with the MLAR A/B boundary. The abstract, Sections 5.3, 6.2 and the
conclusion now attribute the incidence to the perimeter-aligned instruments and use the
stay's universality affirmatively: both books were stayed, and only the regulated book
compressed. The referee's instrument-by-sub-segment coverage table is partially
implemented as prose; a full table awaits the within-BTL data of point 8.

### 10. Pre-specification claims not supported by the shipped record (referee 1 major 6)

Confirmed and corrected. STAGE0.md names the severity crosswalk and scope harmonisation
as robustness axes; it does not name stock-flow matching or segment composition. All
"pre-specified" and "identified as strongest at the design gate" language for attacks A
and B is removed from the manuscript and from the `04_attack.py` docstring; the record
now says they were specified at the design of the attack step, after the statistic was
fixed in `03_headline.py`, which the file history supports. Attack C's gate provenance
is genuine and its description ("named at the Stage-0 design gate") is retained.

### 11. Minor points, all applied unless stated

- Non-monotone window claim (referee 2 minor 1): the round-1 sentence "a longer
  denominator window mechanically raises the factor" is false on the paper's own
  numbers (8-quarter 1.58 below 4-quarter 1.62); replaced by a non-monotonicity
  statement in Section 5.2 and in the `04_attack.py` narrative.
- Authority-type effects (verifier minor, referee 2 minor 2): the E06/E07/E08/E09
  prefix encodes authority type, not region; renamed throughout, with the consequence
  stated (north-south geography unabsorbed, leverage gradient carries a geography
  caveat). The ITL1 rerun needs a code-to-region lookup outside the current data layer
  and is recorded as revision work.
- In-possession sensitivity dated (verifier minor): deltas are 0.14 (2023), 0.10
  (2024), 0.04 (2025); the "less than 0.05" statement is now dated 2025.
- Reference 4 (referee 2 minor 4, referee 1 minor 3): updated to FSA Finalised
  Guidance FG11/15, 'Forbearance and Impairment Provisions: Mortgages', October 2011,
  with the Bank of England FSR December 2011 as carrying citation, flagged for the
  dedicated reference-verification pass.
- Absolute negative claim softened to "to our knowledge" (referee 1 minor 6).
- UK Finance possessions cannot be split by MLAR segment (referee 1 minor 5): stated,
  with the direction check that substituting UK Finance counts would raise the 2025
  attacked factor by about 3 per cent, so MLAR is the conservative source.
- 2009 segment propensities within 26 per cent of each other (referee 2 minor 10):
  stated in Section 5.3.
- Provisional flags at point of use for 2026 Q1 values (referee 2 minor 7): applied to
  the throughput and forbearance figures.
- Price-to-income coverage (referee 2 minor 8): the round-1 "317" was the house-price
  index join count; the 2025 cross-section is 312 of 318, and all six missing
  authorities are named (Isles of Scilly; City of London; the four 2023 unitaries).
  The referee's guess of a single missing authority was itself short of the truth.
- Claim-to-order interval harmonised at 12.9/17.0 weeks (referee 1 minor 12).
- Denominator includes in-possession cases now stated in Section 4.1, not only 5.4
  (referee 1 minor 11).
- Abstract self-characterisation "is an honest null" removed; the estimate, interval
  and corrected MDE speak for themselves (referee 2 minor 5). The abstract is
  shortened from about 340 to about 230 words and now carries only least favourable
  cuts; further compression to the journal's limit is a copy-edit task we will do at
  submission formatting.
- Negative-binomial robustness column (referee 1 minor 8): not rerun; Section 4.6 now
  states why HC1 sandwich errors are consistent under overdispersion. Recorded as
  revision work if the editor wants the column.
- Lag-correlation description (referee 1 minor 10) retained as description, one
  sentence, as before; we think deletion loses a reader-anticipated check.
- Deepest-band 7.33 in the abstract (referee 2 minor 6): moot; the compressed abstract
  no longer quotes it.
- Aron-Muellbauer 2011 published version (referee 1 minor 9): deferred to the
  reference-verification pass.

## Claims withdrawn

Withdrawal is the honest outcome in each case and we list them rather than leave them
to be inferred from the diff.

1. That an entering non-regulated arrears case was 47 per cent more likely to end in
   possession in 2025 than in 2009, and 26 per cent more likely in 2024. Withdrawn in
   full. Each was the single most favourable cell of an uncomputed grid; pooled over
   2023-25 the factor is 0.98, parity with 2009. The replacement claim, no
   episode-level compression outside the perimeter against compression at every cut
   inside it, is stated in point 1 above and now carries the title, abstract and
   conclusion.
2. That the non-regulated funnel "reverses" outside the perimeter, as a behavioural
   claim. Withdrawn; the below-parity single-year readings are not identified
   separately from the court-backlog discharge and the paper now says so.
3. That the least favourable fully attacked 2025 figure is 1.30. Withdrawn and
   replaced by 1.22 on the lagged 4-quarter window; the round-1 figure was the minimum
   of an incomplete family.
4. That the Kitagawa mix component of the 2009-25 fall is 16.6 per 1,000, 20.5 per
   cent. Withdrawn as a point claim; the quantity is convention dependent (-17.0 to
   +16.6 per 1,000) and essentially zero under the symmetric convention the Methods
   had printed. The mix-standardised factors stand.
5. That the Charter ITS could detect a level shift of 6.74 per 1,000, 22.5 per cent.
   Withdrawn; the design's own bootstrap null implies 11.6 per 1,000, 39 per cent.
6. That the two attacked confounds were "the two identified as strongest at the design
   gate". Withdrawn as a provenance claim; the gate record does not name them.
7. That excluding in-possession cases "changes the factor by less than 0.05".
   Withdrawn as a general claim; true for 2025 only.
8. That "the wedge sits exactly where MCOB, the Pre-Action Protocol, the possession
   moratorium and the Mortgage Charter bind". Withdrawn as written; two of the four
   institutions covered both books, and the incidence claim now rests on the
   perimeter-aligned pair.

Nothing in the paper's aggregate direction is withdrawn: the headline 2.53 (2.48 least
favourable) stands, every computed cut of the attacked factor lies above 1, the
severity attack still fails in the informative direction, the Charter null stands, and
the geography result stands with its new caveat.

## Where the reviews were wrong

Three reviewer claims did not survive recomputation, and one shared framing was
incomplete. The record should show them.

1. Referee 2's segment window figures are wrong. The report states the 2025
   non-regulated factor is "roughly 0.74-0.87" on trailing 8- and 12-quarter windows,
   computed "from the paper's published counts because the code does not". The data
   give 0.59 and 0.62. Referee 1's figures (0.68/0.59/0.62 non-regulated,
   2.55/2.67/3.16 regulated) reproduce exactly. The error changes nothing downstream,
   because both referees' conclusion, that the single-cut reversal claim cannot stand,
   is confirmed by the correct grid; but the corrected cells are deeper reversals than
   referee 2 believed, not shallower.
2. Referee 1's assurance that lagged windows only raise the factor is wrong, and its
   being wrong mattered. The lagged 4-quarter window lowers the flow-matched factor to
   1.55 and the attacked figure to 1.22, below the round-1 abstract floor. The
   referee's own lagged 8-quarter figures (1.81-1.97) reproduce exactly; the
   generalisation from them did not. Had we implemented the referee's demand without
   recomputation, the paper would have carried a least favourable figure that was not
   least favourable, for the fifth time in this programme.
3. All three reports quoted the mix-share convention range as "0 to 20.5 per cent".
   The mirror basis gives -21.0 per cent, so the range is -21.0 to +20.5 per cent of
   the fall: stronger support than the reviewers claimed for their own conclusion that
   the quantity is not identified without a declared basis.
4. All three reports treated the below-parity non-regulated cells as confined to
   2024-25. On lagged windows the 2023 cells (0.60, 0.53) are also below parity. This
   broadens the pattern the reviews described while leaving its identification against
   the backlog discharge exactly as weak as they argued.

## Standing

Both referees judged the round-1 draft unpublishable as it stood, and the verifier's
two material failures were both genuine internal-consistency defects. We agree with
the diagnosis. The revision withdraws eight claims, including the one in the round-1
title; restates the central finding at the least favourable cut of a grid that now
exists; carries 1.22, 2.55, 0.98 pooled and a 39 per cent detection limit in the
abstract in place of 1.30, 0.68, 47 per cent and 22.5; and adds the baseline
sensitivity, lagged windows, segment intervals, convention-explicit decomposition and
institutional scope corrections the reports asked for. The contrast that survives,
clear regulated-book compression against no episode-level compression outside the
perimeter, is smaller than the reversal story and better than it: every cell of it is
reproducible from public data at every convention we or the reviewers could construct.

The full recomputation is deterministic at seed zero, runs in about two seconds, and is
released as `code/9x_redteam_fixes.py` with `results/redteam_fixes.json` (byte-identical
across repeated runs), so every correction in this document can be checked
independently of our description of it.
