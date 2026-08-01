# UK-37 restriction test register: the label-stable window for R2-A3

Written by the ADVERSARY under adversarial protocol v2, before any number on the
restricted window exists. Registered 2026-08-01. Not editable afterwards;
amendments are appended at the foot with reasons and dates, never overwritten.

## Blindness declaration

Read to write this register: 00-strategy/ADVERSARIAL-PROTOCOL-V2.md; UK-37
SPEC.md; UK-37 STAGE0.md; data/raw/MANIFEST.md; and
attacks/ATTACK-REGISTER-R2.md lines 32 to 90 (shared estimand, verdict scale,
rules binding the ANALYST) and lines 265 to 350 (attack R2-A3 in full).

Not opened: RESULTS.md, results/ in any part, manuscript/ in any part,
attacks/v2_results.json, attacks/v2r2_results.json, attacks/V2-RUN.md,
attacks/V2-RUN-R2.md, attacks/v2_intermediate/, attacks/v2r2_intermediate/,
attacks/ATTACK-REGISTER.md, and every script under code/. No headline number,
no attack result and no adjudication from either round has been seen. The only
magnitudes known to the ADVERSARY are the prior disclosed in SPEC.md and
repeated in the shared estimand, that rho lies between 2.6 and 3.9, and UK-16's
published figures quoted in SPEC.md and STAGE0.md.

## What this test is for, and what it cannot be

Certification round two overturned the interpretation of the England and Wales
contrast because the regulated and non-regulated MLAR labels do not hold the
same population across 2009 to 2025. The 21 March 2016 Mortgage Credit
Directive implementation brought second-charge lending inside MCOB and created
the consumer buy-to-let regime, so loans crossed between the two sub-tables for
reasons that have nothing to do with lender conduct. A compression factor whose
base year is labelled under one perimeter and whose terminal year is labelled
under another is not a measurement of enforcement behaviour.

This register fixes, in advance of computation, the windows on which the labels
are stable, the statistic computed on them, the numeric ladder that separates a
surviving compression from a collapsed one, the power floor below which the
answer is UNDERPOWERED rather than favourable, and the constructions that show
the test is capable of returning COLLAPSES.

The test is a restriction test and nothing more. It removes contamination by
the perimeter move. It does not address within-book composition (R2-A1), the
arrears denominator basis (R2-A2), lender and quarter concentration (R2-A4), or
portfolio sales across the perimeter (R2-A5). A SURVIVES here is a statement
about reclassification alone.

## Perimeter and reporting-basis dates, taken from documentation and not from data

The ANALYST prints this list from the FCA and HM Treasury documentary record
before touching the panel, and adds any MLAR reporting-instruction change inside
2007Q1 to 2026Q1 recorded in the FCA MLAR notes, enumerated from that source
rather than hand-listed.

1. 31 October 2004, Mortgage Day. First-charge owner-occupier loans originated
   before this date are not regulated mortgage contracts and sit in the
   non-regulated book for their whole life. This is a continuous runoff, not a
   dated break, and no window restriction removes it. Reported, never used to
   move a window.
2. 1 April 2014, consumer credit regulation transfers from the OFT to the FCA.
   Candidate perimeter and reporting-population date. Lands at 2014Q2.
3. 21 March 2015, opening of the MCD early-adoption period. Firms could apply
   MCD requirements from this date. Candidate smearing date for the 2016 move.
   Lands at 2015Q2.
4. 21 March 2016, MCD implementation. Second charge into MCOB, consumer
   buy-to-let regime begins. The reclassification lands in the reporting
   quarter ending 30 June 2016, that is 2016Q2, with 2016Q1 partially affected
   because it contains 21 March 2016, and 2016Q3 affected if firms adopted
   late. Treated as a break smeared across 2016Q1 to 2016Q3.
5. 1 April 2016, stamp duty land tax surcharge on additional properties. Not a
   perimeter move, but a genuine buy-to-let shock at the same date, so no
   window may treat 2016 as clean on the argument that the perimeter effect is
   separable.
6. April 2017 onward, phased restriction of buy-to-let finance cost relief
   (Section 24). A real non-regulated-book shock, inside the early post window.
   Reported as a limitation, not used to move a window.
7. 26 March 2020 to 31 May 2021, COVID stay on possession proceedings and
   restriction of enforcement in England and Wales, alongside FCA payment
   deferrals which suppressed recorded arrears asymmetrically across the two
   books. Not a perimeter move, but a hard suppression of both the numerator
   and the denominator. No adjudicating window may use 2020 or 2021 as an
   endpoint.
8. June 2023, Mortgage Charter. A conduct event inside the claimed mechanism.
   It must not be excluded by any window: excluding it would remove the very
   thing the paper measures.

## The windows

### Why the pre segment ends in 2015 and the post segment starts in 2018

A window is label-stable when both of its endpoints are labelled under the same
perimeter and no reclassification occurs between them. The 2016 move therefore
splits the record into a pre segment and a post segment, and any comparison that
straddles it is inadmissible whatever it returns.

The post segment must begin far enough after the move for the reclassified
population to have worked through the arrears stock. Relabelling moves the stock
instantly, but the possessions those loans generate arrive at the end of an
enforcement pipeline: pre-action protocol, claim, order, warrant, eviction, plus
the additional delay specific to a second charge holder who must deal with the
first charge. The pipeline runs to roughly two years in normal conditions.
Adding the late-adoption quarter, 2016Q3, as the last plausible relabelling
date, the first year every quarter of which sits at least six quarters after the
last plausible relabelling is 2018. The post segment therefore begins in 2018,
which is between seven and ten quarters after the statutory date.

The pre segment ends in 2015 rather than 2016 because 2016 contains both the
perimeter move and the stamp duty surcharge. It does not end earlier because
2014 and 2015 contain the Mortgage Market Review, which is part of the conduct
mechanism the paper measures, and removing it would restrict away the finding
rather than test it.

### The registered windows

  Pre segment, primary:      base 2009, end 2015. L_pre = 6 years.
  Pre segment, fallback:     base 2009, end 2013. L_pre = 4 years.
  Bridge, excised:           2015 to 2018 (or 2013 to 2018 under the fallback).
  Post segment, primary:     base 2018, end T. L_post = T minus 2018.
  Post segment, variant:     base 2019, end T. L_post = T minus 2019.

T is the terminal year of the shared estimand: 2025 if all four quarters of 2025
are present and complete in the panel, otherwise 2024. S = T minus 2009, so
S = 16 when T = 2025 and S = 15 when T = 2024. Every endpoint year is a complete
four-quarter year and none is 2016, 2017, 2020 or 2021.

### The integrity branch that chooses between the pre variants

The 1 April 2014 consumer credit transfer and the 21 March 2015 early-adoption
opening are candidate label moves inside the primary pre segment. The ANALYST
runs the R2-A3 step 2 level-shift estimator unchanged at 2014Q2 and at 2015Q2,
that is fits log I_b,t = alpha_b + beta_b t + sum_j gamma_b,j 1[t >= break_j] +
e_b,t on the quarterly series of each book with the break set at the tested date,
and reports gamma_hat_R minus gamma_hat_N with a 95 per cent interval.

  If |gamma_hat_R minus gamma_hat_N| > 0.35 in log points at either 2014Q2 or
  2015Q2 with the 95 per cent interval on the difference excluding zero, the
  primary pre segment is contaminated and the fallback pre segment, 2009 to
  2013, becomes the adjudicating pre segment.

The trigger is 0.35 because that is the number R2-A3 already fixed for the same
estimator at 2016Q2, and using a different number for the same test at a
different date would be a free parameter. The branch is mechanical: it reads one
number against one threshold and takes no view of which pre segment is
convenient.

Data-driven break search is not admitted as a way to move a window. A break
found by searching dates rather than reading documentation may be reported, and
if it falls inside an adjudicating window with |gamma_hat_R minus gamma_hat_N| >
0.35 and an interval excluding zero, it caps the verdict at WEAKENED. It may
never be used to relocate a window or to upgrade a verdict.

## Computation

All quantities come from the assembled MLAR arrears and possessions panel that
the headline uses, with no re-derivation of the books, the arrears definition or
the possessions definition. The ANALYST prints the panel's file path and sha256
into the results object so the object is reproducible without this register.

### Notation, inherited from the shared estimand

  A_b,y  arrears cases on book b in year y, on the headline denominator
         (accounts in arrears of at least 1.5 per cent of balance), on exactly
         the headline's convention, year end or four-quarter mean
  P_b,y  new possessions on book b during year y, the four quarters summed
  I_b,y  = P_b,y / A_b,y
  b in {R, N} for regulated and non-regulated

### Segment statistics

For any pair of complete years y0 < y1:

  C_b(y0, y1)  = I_b,y0 / I_b,y1
  rho(y0, y1)  = C_R(y0, y1) / C_N(y0, y1)
               = [I_R,y0 I_N,y1] / [I_R,y1 I_N,y0]

Compute and print all four of:

  rho_pre    = rho(2009, 2015)     or rho(2009, 2013) under the fallback
  rho_bridge = rho(2015, 2018)     or rho(2013, 2018) under the fallback
  rho_post   = rho(2018, T)        or rho(2019, T) for the post variant
  rho_full   = rho(2009, T)        recomputed from the panel, never read in
                                   from the headline

and verify the tiling identity

  rho_full = rho_pre x rho_bridge x rho_post

to a residual below 1e-9 in logs. The identity holds exactly because the three
segments tile 2009 to T with no gap and the intensity ratios telescope. A
residual above tolerance means the panel was not held fixed across the four
computations and the run is void.

### The restricted headline statistic

The clean segments cover L_pre + L_post years of the S-year span. Express the
label-stable evidence on the span the claim is made over:

  delta_clean = [ln rho_pre + ln rho_post] / (L_pre + L_post)
  k           = S / (L_pre + L_post)
  rho_stable  = exp(delta_clean x S) = exp(k x [ln rho_pre + ln rho_post])

rho_stable is the compression ratio the panel supports when every year in which
the labels moved is removed and the remaining, label-stable, differential
compression is carried across the full span at its own average annual rate. It
is directly comparable with the shared verdict scale, which is set for a
full-span rho, and it neither credits nor debits the excised bridge: it assumes
the bridge behaved like the clean years, which is the neutral assumption.

Constants, for T = 2025 (S = 16): k = 16/13 = 1.230769 for the primary pair;
16/11 = 1.454545 under the pre fallback; 16/12 = 1.333333 for the post variant.
For T = 2024 (S = 15): 15/12 = 1.25, 15/10 = 1.50, 15/11 = 1.363636. The ANALYST
computes k from the formula, not from these figures.

### The variant grid, closed

Exactly four variants are computed and all four are printed, whatever they show.

  V1  pre 2009 to 2015, post 2018 to T, headline arrears convention. PRIMARY.
  V2  pre 2009 to 2013, post 2018 to T, headline arrears convention.
  V3  pre 2009 to 2015, post 2019 to T, headline arrears convention.
  V4  pre 2009 to 2015, post 2018 to T, the other arrears convention
      (four-quarter mean if the headline uses year end, year end if it uses the
      four-quarter mean).

If the integrity branch fires at 2014Q2 or 2015Q2, V2 becomes PRIMARY and V1
becomes a non-primary variant. The grid may not be enlarged. Any further window
the ANALYST computes must be printed in a clearly separated appendix table and
labelled non-adjudicating, and may not be cited anywhere as the restricted
result.

### Inference

Arrears stocks are administrative counts of a large population and are treated
as fixed. Possessions are counts and are treated as quasi-Poisson, so
Var(ln I_b,y) = phi / P_b,y.

Overdispersion phi is estimated from the panel, not assumed. Fit
log P_b,q = a_b + b_b t + s_b(quarter) by quasi-Poisson on the quarterly
possession series of each book over the union of the adjudicating windows, take
phi_b as the Pearson chi-square divided by residual degrees of freedom, and set
phi = max(1, max_b phi_b). Print phi.

ln rho_stable is a linear combination of eight log possession counts, the two
books at each of the four endpoint years, with coefficients plus or minus k, so

  SE(ln rho_stable) = k x sqrt( phi x sum over the 8 cells of 1 / P_cell )

and the 95 per cent interval is exp(ln rho_stable plus or minus 1.96 SE).

SE(ln rho_bridge) = sqrt( phi x sum over its 4 cells of 1 / P_cell ), with no k.

Where any adjudicating cell has fewer than 50 possessions, register rule 2
applies: exact Poisson intervals are attached to that cell and the interval on
rho_stable is recomputed by Monte Carlo, SEED = 0, 2,000 draws, drawing each
cell from Poisson(P_cell) inflated by phi through a negative binomial with the
same mean and variance phi x mean, and the wider of the analytic and Monte Carlo
intervals governs.

Counts are printed beside every ratio, per register rule 2 and the SPEC's
small-count discipline.

## Decision rule, as numbers

The ladder is read off the lower bound of the 95 per cent interval, because
register rule 2 requires the worse of the two adjacent verdicts whenever an
interval spans a governing threshold, and reading the lower bound is exactly
that rule applied at both thresholds of the shared verdict scale. This is
conservative by construction, and the power floor bounds how conservative it can
be by capping SE at 0.20.

Order of operations, and the order is binding:

  Step 1. Power floor. Is the PRIMARY variant informative, per the next section?
          If it is not, the verdict is UNDERPOWERED and the run stops at step 4.
  Step 2. Ladder on the PRIMARY variant, using LB = the 95 per cent lower bound
          on rho_stable:

            SURVIVES    LB >= 2.20
            WEAKENED    1.50 <= LB < 2.20
            COLLAPSES   LB < 1.50

  Step 3. Conditions that can only downgrade, never upgrade:
            (a) if min(rho_pre, rho_post) < 1.20, a SURVIVES becomes WEAKENED;
            (b) if only one clean segment is adjudicable, because the other is
                missing a required field or fails the power floor, a SURVIVES
                becomes WEAKENED;
            (c) if any non-primary variant that is itself informative returns a
                worse band than the primary, the worse band governs;
            (d) if an undocumented break inside an adjudicating window shows
                |gamma_hat_R minus gamma_hat_N| > 0.35 with an interval
                excluding zero, a SURVIVES becomes WEAKENED.
          A non-primary variant may never raise the verdict. An uninformative
          variant may never lower it.
  Step 4. Print the verdict, all four variants, rho_pre, rho_bridge, rho_post,
          rho_full, the identity residual, phi, all counts, all intervals and
          the minimum detectable rho for every variant.

The 1.20 floor in step 3(a) requires each clean segment to show, on its own, at
least a fifth more compression on the regulated book than on the non-regulated
book. Over a six or seven year segment that is roughly half the annualised rate
implied by the 2.20 full-span threshold, ln(2.20)/16 = 0.0493 per year against
ln(1.20)/6.5 = 0.0280 per year. Below that a segment is not independently
corroborating, and a rho_stable carried entirely by the segment adjacent to the
bridge is exactly what smeared reclassification would produce.

### What would make me conclude the finding was substantially reclassification

Registered now, so that it cannot be renegotiated once the numbers exist.

SUBSTANTIALLY RECLASSIFICATION, and the England and Wales regulated versus
non-regulated compression contrast is withdrawn as a measurement artefact of the
21 March 2016 perimeter move, if all three hold:

  (i)   the verdict at step 3 is COLLAPSES;
  (ii)  rho_full recomputed from the panel is at or above 2.20, so the
        straddling comparison did assert the contrast;
  (iii) rho_bridge is at or above 1.80 with a 95 per cent lower bound above
        1.00.

That combination says the entire measured contrast lives in the two and a half
years containing 21 March 2016 and is absent from thirteen label-stable years on
either side. Withdrawal then triggers the repository-wide operation the protocol
requires: a script greps the whole workspace for the withdrawn statistic's
distinctive numbers and phrases and reports every surviving instance.

PARTIALLY RECLASSIFICATION, and the headline magnitude is replaced by rho_stable
and its interval, with the perimeter move named in the abstract, if the verdict
is WEAKENED and rho_bridge is at or above 1.80 with a lower bound above 1.00.

NOT RECLASSIFICATION-DRIVEN, and the contrast is not localised at the perimeter
move, if the verdict is SURVIVES and either rho_bridge is below 1.80 or its
interval includes 1.00.

If rho_bridge is below 1.00, the relabelling worked against the claim and the
straddling headline understates the contrast. That is reported, and it changes
nothing on the ladder.

### Descriptive diagnostics that may not move the verdict

The ANALYST prints the one-quarter change at 2016Q2 in A_R and A_N against the
mean of the four preceding quarters, and the implied share of the regulated
arrears denominator that arrives at the perimeter move. These tell the reader
how large the relabelled population is. They are descriptive. In particular, a
small measured jump may not be used to argue that a COLLAPSES verdict should be
disregarded, because firms may relabel across several quarters and because a
segment small in cases can be large in intensity.

## Power floor

A variant is INFORMATIVE only if all three hold. Otherwise it is UNDERPOWERED,
and UNDERPOWERED is a terminal verdict that may never be reported as, or
softened into, a survival.

  1. Event floor. Every one of the eight adjudicating possession cells, the two
     books at each of the four endpoint years, has P_cell >= 25.
  2. Denominator floor. Every one of the eight adjudicating arrears cells has
     A_cell >= 500.
  3. Width floor. SE(ln rho_stable) <= 0.20, equivalently the ratio of the upper
     to the lower 95 per cent bound on rho_stable is at or below 2.20.
     Equivalently again, phi x sum over the 8 cells of 1/P_cell <= (0.20 / k)^2,
     which is 0.02641 for the primary pair at T = 2025.

The width floor is 0.20 because the decision has to separate 1.50 from 2.20, and
a 95 per cent interval wider than a factor of 2.20 cannot do that at any point
estimate. Rearranged, and only as an illustration of what the rule implies, if
the eight cells were of similar size and phi were 1, the primary pair would need
roughly 300 possessions per cell.

Minimum detectable rho is reported for every variant as MDE80 = exp(2.802 x SE),
the smallest true rho_stable a two-sided 5 per cent test detects against a null
of 1.00 with 80 per cent power. The width floor implies MDE80 <= 1.75, so a
variant that meets the width floor is always capable of detecting the claimed
range, and the R2-A3 clause that declares an arm uninformative where its minimum
detectable rho exceeds 2.20 is automatically satisfied. Report it regardless.

If the PRIMARY variant is not informative, the verdict is UNDERPOWERED, with one
exception in one direction only: an informative non-primary variant returning
COLLAPSES still forces COLLAPSES. Informative bad news counts; good news from a
variant that was not designated primary does not.

If both clean segments are UNDERPOWERED or UNDECIDABLE, the verdict is
UNDERPOWERED and the paper reports that the England and Wales regulated versus
non-regulated compression contrast is not separable from the 2016 perimeter move
on public MLAR data. That is an honest limitation and a publishable one, and it
is the required outcome rather than a reading of thin data in the claim's
favour.

## Positive controls

The test is inadmissible until control A returns COLLAPSES, control B returns
SURVIVES and controls C1 and C2 return UNDERPOWERED, each run through the same
code path as the real data with no parameter changed. Verdicts on all four are
printed beside the real verdict. In every control, quarterly possession counts
are generated as Poisson draws about the stated means with SEED = 0, so the
estimated phi is close to 1 and the power floor is exercised by the cell sizes
rather than by dispersion.

The direction matters and is stated explicitly, because it is easy to get
backwards. Second-charge arrears cases are numerous and rarely end in
possession, so the relabelled segment is LOW intensity relative to the regulated
first-charge book. Moving it into the regulated book at 2016Q2 dilutes the
regulated arrears denominator and mechanically lowers regulated possession
intensity, which raises C_R; removing it from the non-regulated book raises that
book's intensity, which lowers C_N. Both effects push the straddling rho up. A
control that moves a HIGH intensity segment into the regulated book manufactures
the opposite sign and does not embody this confound.

### Control A. The compression is false by construction; the test must COLLAPSE

Synthetic quarterly panel, 2009Q1 to 2025Q4, 68 quarters, three segments, all
decaying at the same 1.5 per cent per quarter so that no differential trend
exists anywhere.

  R core, regulated first charge:  200,000 arrears cases at 2009Q1,
                                   intensity 0.050 possessions per case per year
  N core, non-regulated:            40,000 arrears cases at 2009Q1,
                                   intensity 0.050, identical to R core
  SC, second charge:                80,000 arrears cases at 2009Q1,
                                   intensity 0.008, low by construction

Every intensity is constant at every date, so the true compression is 1.000 in
both books over every window and the true rho is 1.000 everywhere. The only
event is the relabelling: SC is reported inside the non-regulated book up to
2016Q1 and inside the regulated book from 2016Q2 onward.

The reported series then carry, before the move, I_R = 0.0500 and
I_N = (2,000 + 640) / 120,000 = 0.0220; after the move, I_R =
(10,000 + 640) / 280,000 = 0.0380 and I_N = 0.0500. So C_R across the bridge is
0.0500 / 0.0380 = 1.316, C_N is 0.0220 / 0.0500 = 0.440, and

  rho_pre = 1.000, rho_post = 1.000, rho_bridge = 2.99, rho_full = 2.99

The straddling comparison returns 2.99, inside the claimed 2.6 to 3.9 prior, on
a panel in which no enforcement difference exists at any date. The restriction
test must return rho_stable = exp(1.230769 x [0 + 0]) = 1.000, LB below 1.50,
verdict COLLAPSES, and the three-part reclassification finding must fire, since
rho_full is 2.99 at or above 2.20 and rho_bridge is 2.99 at or above 1.80. All
cells carry hundreds to thousands of possessions, so the power floor is met and
cannot rescue the construction.

If control A does not return COLLAPSES, this restriction test is deleted from
the register per protocol section 2 and the confound is reported as not testable
on public MLAR data.

### Control B. The compression is true; the test must return SURVIVES

The identical panel and the identical relabelling, with a genuine regulated
compression laid on top: R core's intensity declines smoothly in log time so
that it falls by a factor of 3.00 from 2009 to T, spread uniformly across the
whole span, while N core's and SC's intensities stay flat. Counts are generated
as Poisson draws about these means with SEED = 0, so the estimated phi is close
to 1 by construction.

The construction implies, on the reported books, rho_pre = 1.510,
rho_post = 1.518, and therefore rho_stable = 2.775 with SE about 0.081, a 95 per
cent interval of about 2.37 to 3.25, and min segment 1.510 at or above the 1.20
floor. Required verdict: SURVIVES. The post segment does not recover the full
3.00 because the relabelled low-intensity segment sits inside the regulated book
throughout it and dilutes the compression there; that is a property of the world
after 2016, not an artefact of the test.

On the same panel the straddling rho_full is about 8.01 and rho_bridge about
3.49, so control B also demonstrates the intended stripping: the test discards
the relabelling inflation and keeps a real contrast of about 2.8.

A test that returns COLLAPSES on control B is broken in the other direction and
is equally inadmissible.

### Controls C1 and C2. Thin data must return UNDERPOWERED, not SURVIVES

C1, width. Control B's construction with N core scaled from 40,000 to 2,400
arrears cases at 2009Q1, SC and R core unchanged. The non-regulated endpoint
cells then carry about 760, 529, 70 and 46 possessions, every one of them above
the event floor of 25 and every arrears cell above 500, so only the width floor
can bite. SE is about 0.249, above 0.20. The true rho_stable is unchanged at
2.775. Required verdict: UNDERPOWERED. Not SURVIVES, even though the truth is
favourable and the point estimate will usually land near 2.8.

C2, count. The same, with N core scaled to 1,200 arrears cases at 2009Q1. The
terminal non-regulated cell then carries about 23 possessions, below the event
floor of 25. Required verdict: UNDERPOWERED, and the results object must name
the event floor as the failing floor, not the width floor.

C1 and C2 exist because the failure this register is written against is a thin
window read as a survival. If either returns anything other than UNDERPOWERED,
the power floor is not implemented as registered and the run is void.

## Why this test can fail

Stated now, so that no part of it can be presented later as a discovery that
rescues a verdict.

1. The MCD is both a perimeter move and a conduct intervention. Its own
   requirements on affordability, arrears handling and forbearance bit at the
   same date as the relabelling. Excising the bridge removes both. If real
   conduct-driven compression is concentrated in 2016 and 2017, this test
   attributes it to reclassification and under-reports the true contrast. The
   test cannot separate them, and no window restriction can.
2. Firms may have reclassified across several quarters, or reported second
   charge inconsistently for longer. The two-year buffer and the 2016Q3
   late-adoption allowance mitigate this; they do not eliminate it. Smearing
   biases rho_pre and rho_post toward the contaminated value, which pushes the
   verdict toward SURVIVES, and the 1.20 segment floor is the only guard.
3. COVID sits inside the post segment. The endpoint-ratio estimator avoids 2020
   and 2021 as endpoints, but if the possession pipeline had not renormalised by
   T, both books' terminal intensities are depressed, and they are depressed
   unequally because the regulated book faces the pre-action protocol and the
   Mortgage Charter while the non-regulated book's routes differ. That inflates
   rho_post for reasons that are real but are not the claimed conduct contrast.
4. The non-regulated book's possession counts may simply be too small in the
   post segment for a 0.20 standard error. That produces UNDERPOWERED, and
   UNDERPOWERED is the honest outcome, not a defect to be engineered around by
   widening the window back across 2016.
5. The stamp duty surcharge of 1 April 2016 and the Section 24 phase-in from
   April 2017 are genuine buy-to-let shocks in the bridge and the early post
   segment. They change the non-regulated book for reasons unrelated to conduct
   regulation and this test does not control for them.
6. Pre-2004 first-charge runoff out of the non-regulated book is continuous. No
   window restriction removes a continuous composition drift; that is R2-A1's
   object, not this one.
7. If the arrears denominator basis drifts differently across the two books,
   this test inherits that contamination in full. It addresses the perimeter
   move only.

## Outputs the ANALYST must produce

A single machine-readable object, attacks/restriction_test_results.json,
containing: the panel path and sha256; phi; for each of the four variants the
window endpoints, k, the eight cell counts P and A, rho_pre, rho_bridge,
rho_post, rho_full, rho_stable, the 95 per cent interval on rho_stable, SE,
MDE80, the informative flag with the failing floor named when false, and the
band; the identity residual; the level-shift results at 2014Q2, 2015Q2 and
2016Q2 with intervals; the integrity-branch outcome and which variant is
primary; the four control verdicts; and one verdict string in
{SURVIVES, WEAKENED, COLLAPSES, UNDERPOWERED} with the step of the decision rule
that produced it and every downgrade applied, named.

The ADJUDICATOR reads the lower bound and the ladder. No judgement about whether
the finding is really fine is admissible at that step.

## Amendment log

None. Amendments are appended here with date and reason and never overwrite the
text above.
