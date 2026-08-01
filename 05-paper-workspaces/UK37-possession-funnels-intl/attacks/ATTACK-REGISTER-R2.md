# UK-37 attack register, round two (rebuilt paper)

Registered 2026-07-31 by the ADVERSARY under ADVERSARIAL-PROTOCOL-V2.md.
Not editable after registration; amendments are appended with reasons, never
overwritten.

## Blindness declaration

Files opened by the ADVERSARY in preparing this register, and nothing else:
00-strategy/ADVERSARIAL-PROTOCOL-V2.md, UK37 SPEC.md, UK37 STAGE0.md,
UK37 data/raw/MANIFEST.md, plus directory listings (file names only) of the
workspace root, data/ and attacks/. RESULTS.md, results/*.json, manuscript/,
figures/, every script in code/, and the round-one register attacks/ATTACK-REGISTER.md
were not opened.

One leakage is recorded for honesty because it is used below to set thresholds.
SPEC.md and STAGE0.md, both on the permitted list, disclose UK-16's compression
factors: 2.55 to 3.82 on the regulated book across cuts, 3.79 (2023), 3.11
(2024), 2.53 (2025) against 2009, and a pooled 0.98 on the non-regulated book.
Those are UK-16's published numbers, carried into the UK-37 SPEC as the prior
claim, not UK-37 results. They are the source of the numeric thresholds in this
register. The ADVERSARY has seen no UK-37 statistic.

## The claim under test

Within England and Wales, over roughly sixteen years, mortgage possession
intensity per arrears case differs substantially between the conduct-regulated
book and the non-regulated book, with the regulated book compressing far more.
The legal system, the market and the period are held fixed, and only the
regulatory perimeter varies.

## Shared estimand, fixed here so every attack adjudicates on one object

For book b in {R = regulated, N = non-regulated} and calendar year y, all
quantities taken from the assembled MLAR arrears and possessions panel:

  A_b,y  = arrears cases on book b in year y, on the headline denominator
           (accounts in arrears of at least 1.5 per cent of balance), taken at
           year end unless the headline uses a four-quarter mean, in which case
           the attack uses the same convention
  P_b,y  = new possessions on book b during year y, summed over the four quarters
  I_b,y  = P_b,y / A_b,y, the annual possession intensity per arrears case
  C_b    = I_b,base / I_b,term, the compression factor
  rho    = C_R / C_N, the ratio of compression factors

base = 2009 (four quarters summed). term = the latest complete calendar year in
the panel, 2025 if 2025Q4 is present and complete, otherwise 2024. Every attack
below uses the same base and term as the headline unless it explicitly varies
them, and every intensity is annualised so that quarterly seasonality cannot
enter.

rho is the quantity the claim asserts is substantially above one. On the prior
disclosed in SPEC.md, rho lies between 2.6 and 3.9.

## Shared verdict scale

  SURVIVES    rho_adj >= 2.20
  WEAKENED    1.50 <= rho_adj < 2.20
  OVERTURNED  rho_adj < 1.50

2.20 retains roughly 85 per cent of the low end of the claimed range. 1.50 is
the point at which the verbal claim stops being true: at rho below 1.50 the
non-regulated book is compressing at more than two thirds of the regulated
rate, which is not the asserted contrast between compression and episode
parity. Individual attacks add their own conditions on top of this scale;
where they do, the stricter condition governs.

## Rules binding the ANALYST on all five attacks

1. Candidate sets are derived, never hand-listed. Where an attack asks for a
   minimum over cuts, the cut space is enumerated programmatically from the
   dimensions the assembly code actually varies, discovered by inspecting that
   code. The winning cut is printed beside every reported number.
2. Counts are printed beside every ratio. Where any cell in a reported ratio has
   fewer than 50 possessions, exact Poisson intervals are attached, and if the
   95 per cent interval for rho_adj spans the governing threshold the verdict is
   the worse of the two adjacent verdicts.
3. SEED=0 on every resampling step; 2,000 draws unless stated otherwise.
4. Each attack ships with its positive control run unchanged on the synthetic
   construction specified below, and the control's verdict is reported beside
   the real verdict. An attack whose control does not return OVERTURNED is
   deleted from the register and the confound is reported as untestable.
5. Where a required field does not exist in MLAR, the ANALYST records the
   absence, runs the named fallback, and if the fallback is also unavailable
   records the arm as UNDECIDABLE. An attack all of whose arms are undecidable
   is deleted from the register per protocol section 2, and the paper reports
   the confound as not testable.

---

## R2-A1. Composition inside the non-regulated book: it is not one asset class and it is not the same one in 2009 and 2025

### Confound

The non-regulated book is treated by the claim as a control group that differs
from the regulated book only in its conduct-regulatory status. It is not a
fixed portfolio at all. It is a mixture of at least three segments with
mechanically drifting weights. First, first-charge owner-occupier loans entered
into before 31 October 2004 were never regulated mortgage contracts and remain
outside MCOB for their whole life; that tranche was a large share of the
non-regulated stock in 2009 and amortises and redeems to near nothing by 2025.
Second, buy-to-let, which is the residual and by 2025 the overwhelming bulk of
the non-regulated book, is a different asset class with a different enforcement
route: the property is not the borrower's home, section 36 relief is far weaker
in practice, and lenders frequently appoint a Law of Property Act receiver
instead of taking possession. Third, second charge, bridging and credit-impaired
lending sit in the non-regulated book for part of the window.

If those segments carry different possession intensities, then the non-regulated
book's apparent episode parity is a mixture artefact: within-segment compression
of any size can be cancelled by the rising weight of a higher-intensity segment.
The contrast is then portfolio composition, not the regulatory perimeter, and
the claim's own framing sentence, that only the perimeter varies, is false.

### Computation

1. Build I_N,y and I_R,y as in the shared estimand.
2. Obtain the segment share path within the non-regulated book. Primary: MLAR's
   own buy-to-let and second-charge breakdowns at the same grain as the arrears
   and possession rows, resolved by printed table row and column labels through
   the UK-16 mlar.py column map, not by guessed field names. Fallback if MLAR
   carries no within-book segment split: s_y = BTL_balances_y / NonReg_balances_y,
   with BTL outstanding balances from the Bank of England or UK Finance published
   buy-to-let stock series and the denominator from MLAR.
3. Obtain segment-level intensities. Primary: MLAR segment rows. Fallback: UK
   Finance quarterly arrears (2.5 per cent or more of balance) and possessions
   published separately for owner-occupier and buy-to-let, 2009 to term. Where
   the fallback is used, put the arrears counts on the MLAR basis with a single
   quarter-specific scalar, r_t = MLAR_total_1.5pc_t / UKF_total_2.5pc_t, applied
   identically to both segments. Record explicitly that r_t is a level rescale
   which cancels inside every compression ratio.
4. Shift-share decomposition of the log change in I_N between base and term:
   within = sum_k sbar_k * dlog I_k, between = sum_k Ibar_k * ds_k / Ibar,
   with sbar_k and Ibar_k the base-term means. Report the composition-held-fixed
   compression factor C_N_within = exp(-within).
5. Run the identical decomposition on the regulated book, which has its own
   drift (second-charge entrants after 2016, lifetime mortgages, the changing
   mix of pre and post-2004 origination), giving C_R_within.
6. rho_adj = C_R_within / C_N_within. Report C_N_within, C_R_within, the between
   terms, the share paths and the counts.

### Falsification condition

OVERTURNED if rho_adj < 1.50. Equivalently and reported alongside: OVERTURNED if
C_N_within >= 1.80, because a non-regulated book that compresses 1.8-fold once
its composition is held fixed is not at episode parity and the claimed contrast
is a mixture artefact. WEAKENED if 1.50 <= rho_adj < 2.20.

### Positive control

Construction in which the claim is FALSE by construction. Two-segment synthetic
non-regulated book with within-segment intensities identical in base and term:
segment L (legacy owner-occupier) I_L = 0.020 possessions per arrears case per
year in both years, segment B (buy-to-let) I_B = 0.060 in both years, share of B
moving 0.20 in base to 0.80 in term. Aggregate I_N moves 0.028 to 0.052, an
apparent expansion of 0.54-fold with exactly zero within-segment change. Pair it
with a synthetic regulated book whose within-segment intensities are also
constant (so C_R_within = 1.00) but whose segment shares move in the opposite
direction hard enough to give an aggregate C_R of 3.00. The headline rho on this
panel is 3.00 / 0.54 = 5.6, apparently a strong confirmation, while the truth is
that neither book's enforcement behaviour changed at all. The attack must return
rho_adj = 1.00 and therefore OVERTURNED.

Second, two-sided control, required so the decomposition is not merely destroying
signal: the same share paths, but with true within-segment intensities set so
that C_R_within = 3.00 and C_N_within = 1.00. The attack must return
rho_adj = 3.00 and therefore SURVIVES.

### Why it can fail

MLAR may carry no within-book segment split at the arrears and possession grain,
and the UK Finance segment series may be registration-walled, in which case the
decomposition is unidentified and the arm is UNDECIDABLE. UK Finance covers
members only, and its buy-to-let possession counts include cases where a receiver
of rent was appointed, which MLAR possessions may not, so the two segment
intensities would sit on different bases and the decomposition would import that
wedge. The single rescale scalar r_t assumes the ratio of 1.5 per cent to 2.5 per
cent arrears cases is common across segments, which is false if buy-to-let
arrears are systematically shallower. A two-segment approximation to a book that
also contains second charge and bridging leaves residual composition inside each
segment, so the decomposition bounds the confound rather than removing it.

---

## R2-A2. The arrears denominator is balance-based, and the balance basis drifts differently in the two books

### Confound

The MLAR arrears denominator is not a severity measure. It is the count of
accounts whose arrears balance is at least 1.5 per cent of the outstanding loan
balance, so entry into the denominator depends on loan size, repayment type and
the contractual payment relative to balance. The non-regulated book is
disproportionately interest-only and larger-balance, so the same number of
missed payments produces a smaller arrears-to-balance ratio: cases enter the
band later and leave it sooner. Worse, this is not a fixed offset. Over the
window Bank Rate went from 0.5 per cent to 5.25 per cent and back toward 4 per
cent, and the payment-to-balance ratio moved differently on an interest-only
investor book than on a repayment owner-occupier book. The threshold that defines
the denominator therefore drifts, and drifts differentially by book, across
exactly the sixteen years being compared. A compression factor computed on a
differentially drifting denominator measures the drift.

### Computation

1. For each book and quarter extract the full arrears band vector as published,
   n_b,t = (1.5 to 2.5, 2.5 to 5, 5 to 7.5, 7.5 to 10, 10 or more per cent of
   balance) and possessions P_b,t.
2. Recompute the estimand at three denominator depths: at least 1.5 per cent
   (the headline), at least 5 per cent, and at least 7.5 per cent. Deeper bands
   are far less sensitive to the entry-threshold drift, because a case at 10 per
   cent of balance is deep on any reasonable payment-to-balance mapping. Report
   C_R, C_N and rho at each depth, with counts.
3. Mix-drift diagnostic: D_b = (share of the at-least-7.5-per-cent band among all
   at-least-1.5-per-cent cases)_b,term divided by the same share in base. Report
   log(D_R / D_N).
4. Rate mechanism check: regress the quarterly log change in A_b,t on the log
   change in a payment-to-balance proxy pi_t, book-interacted, with book fixed
   effects and Newey-West standard errors at four lags. Use MLAR's own reported
   average interest rate on each book if the panel carries it; otherwise Bank
   Rate plus a 1 percentage point spread. Report the interaction coefficient and
   its 95 per cent interval.

### Falsification condition

OVERTURNED if rho < 1.50 at ANY of the three denominator depths, and in
particular if rho at the at-least-7.5-per-cent depth is below 1.50. WEAKENED if
the minimum of rho over the three depths lies in [1.50, 2.20). SURVIVES only if
the minimum over the three depths is at least 2.20. Reported as a mandatory
abstract caveat rather than as an adjudicating condition: |log(D_R / D_N)| > 0.22,
that is, the two books' deep-share drift differing by more than 25 per cent.

### Positive control

Construction in which the claim is FALSE by construction. Synthetic panel in
which both books have the same constant true deep-severity intensity, 0.050
possessions per deep arrears case per year, in base and in term, so there is no
enforcement difference and no compression anywhere. Only the band distributions
drift: the regulated book's deep share (at least 7.5 per cent of balance) falls
from 0.40 in base to 0.13 in term, while the non-regulated book's deep share is
flat at 0.40. The headline at-least-1.5-per-cent computation then returns
C_R = 3.00 and C_N = 1.00, rho = 3.00, an apparent confirmation, while the
at-least-7.5-per-cent computation returns C_R = C_N = 1.00 and rho = 1.00. The
attack must return OVERTURNED.

Second, two-sided control: the same band drift, but with the regulated book's
true deep intensity genuinely falling threefold between base and term. The attack
must return rho at depth equal to 3.00 and therefore SURVIVES.

### Why it can fail

MLAR may publish the arrears band split only for the total book and not
separately for regulated and non-regulated, in which case the primary arm is
UNDECIDABLE and only the mix-drift diagnostic is computable. Deep-band cells on
the non-regulated book may be small, so the depth-3 ratio may be too noisy to
adjudicate; the Poisson-interval rule in the binding rules then forces WEAKENED
rather than a false SURVIVES, which is the intended behaviour but does cost
power. Some MLAR vintages count cases in possession inside the arrears stock,
which puts part of the numerator into the denominator and may do so
book-differentially. If a reporting revision changed the band boundaries or the
1.5 per cent entry test at any point in the window, the deep series is itself
spliced and the depth arm inherits that break.

---

## R2-A3. The perimeter moved, so the same loan changes book

### Confound

The claim's warrant is that only the regulatory perimeter distinguishes the two
books. That perimeter is not fixed across the window. Second-charge mortgages
were brought inside MCOB on 21 March 2016 under the Mortgage Credit Directive;
consumer buy-to-let acquired its own FCA regime on the same date; the FCA took
over consumer credit from the OFT on 1 April 2014; and pre-31-October-2004
first-charge owner-occupier loans were never regulated mortgage contracts and run
off throughout. Loans therefore migrate between the two books for reasons wholly
unrelated to lender conduct, and the migrating populations are selected on
exactly the characteristic being measured, since second-charge and legacy books
are high-intensity. A compression factor that compares the 2009-defined books
with the 2025-defined books under the same two labels is comparing different
populations.

### Computation

1. Print the perimeter and reporting-basis dates from documentation, not from the
   data: 21 March 2016 (MCD, second charge into MCOB, consumer buy-to-let
   regime), 1 April 2014 (consumer credit transfer), 31 October 2004 (Mortgage
   Day, relevant as the origin of the legacy tranche), plus every MLAR reporting
   instruction change recorded in the FCA MLAR notes within the window.
2. Level-shift test. Fit log I_b,t = alpha_b + beta_b * t + sum_j gamma_b,j *
   1[t >= break_j] + e_b,t on the quarterly series for each book. Report
   gamma_hat and its 95 per cent interval at 2016Q2 for each book, and the
   difference gamma_hat_R,2016Q2 minus gamma_hat_N,2016Q2. Report also the raw
   one-quarter jump in each book's arrears count and balance at 2016Q2 against
   the mean of the four preceding quarters.
3. Sub-window re-estimate. Compute rho on 2009 to 2015 (entirely pre-MCD) and
   separately on 2017 to term (entirely post-MCD), never on a pair that straddles
   the break. Report both, with the minimum detectable rho for each sub-window
   given its counts.
4. Maximal reallocation bound. Move the whole second-charge book across the
   perimeter in the terminal year: add second-charge arrears cases and possessions
   to the non-regulated book and subtract them from the regulated book, then
   recompute rho. Source the second-charge counts from MLAR's second-charge rows
   if present, otherwise from the Finance and Leasing Association published
   second-charge arrears and repossessions series. Report rho under this maximal
   reallocation.

### Falsification condition

OVERTURNED if rho on the pre-MCD sub-window (2009 to 2015) is below 1.50, OR if
rho under the maximal second-charge reallocation is below 1.50, OR if the
differential level shift at 2016Q2 exceeds 0.35 in log points,
|gamma_hat_R minus gamma_hat_N| > 0.35, with a 95 per cent interval on that
difference excluding zero. A differential shift that large at a date on which
nothing happened except a reclassification means the label moved the series.
WEAKENED if the pre-MCD sub-window rho lies in [1.50, 2.20).

### Positive control

Construction in which the claim is FALSE by construction. Synthetic quarterly
panel 2009 to 2024 in which both books carry constant identical possession
intensity, 0.045 per arrears case per year, at every date, so no enforcement
difference exists anywhere. Impose two purely mechanical movements: at 2016Q2 a
second-charge segment comprising 12 per cent of non-regulated arrears cases and
34 per cent of non-regulated possessions is relabelled into the regulated book;
and a legacy segment amortises out of the non-regulated book at 6 per cent a
quarter throughout. The straddling headline window then returns rho above 2.2, an
apparent confirmation. The attack must return OVERTURNED, via the pre-MCD
sub-window (rho = 1.00 there) and via the differential level shift of roughly
0.5 log points.

Second, two-sided control: identical relabelling and runoff, but with a genuine
threefold regulated compression laid on top and present in both sub-windows. The
attack must return SURVIVES.

### Why it can fail

Restricting to 2009 to 2015 removes most of the period in which the claimed
compression accumulates, so that arm may return WEAKENED from lack of sample
rather than from confounding; the minimum detectable rho must therefore be
reported for the sub-window and, where it exceeds 2.2, that arm is declared
uninformative and only the reallocation and level-shift arms adjudicate. MLAR may
not identify second charge separately, leaving the reallocation bound to rest on
an FLA series with different firm coverage and a different arrears definition.
The 2016Q2 window also contains the 1 April 2016 stamp duty surcharge on
additional properties, a genuine buy-to-let shock at the same date, so the
level-shift arm is a joint test of relabelling and that shock and cannot separate
them. Firms may have reclassified over several quarters rather than on the
statutory date, smearing the break and biasing the level-shift arm toward zero.

---

## R2-A4. A few quarters and a few lenders

### Confound

The non-regulated book is much smaller than the regulated book and much more
concentrated: a handful of specialist and closed-book lenders, and after 2015 a
set of inactive lenders and third-party servicers holding sold portfolios, can
dominate both its arrears stock and its possession count. The regulated book's
compression, meanwhile, may rest on the 2020 to 2021 possession moratorium and
payment-deferral quarters, which suspended enforcement by public order rather
than by conduct regulation. If deleting a small number of quarters, or shifting
the base and terminal anchors by a year, or attributing one quarter's excess to a
single entity, moves rho below threshold, then the claim is about a few actors or
a temporary suspension, not about a regulatory perimeter operating over sixteen
years.

### Computation

1. Enumerate the candidate cut space programmatically. Inspect the assembly code
   and derive the dimensions it actually varies: base year over the observed
   years, terminal year over the observed years, denominator depth over the
   published bands, annualisation window over the conventions the code supports,
   stock convention (year-end against four-quarter mean), and inclusion or
   exclusion of each individual calendar quarter. Do not hand-write this list;
   the register forbids it and so does protocol rule 1.
2. Leave-one-quarter-out: for each quarter q, recompute rho with q dropped from
   both books. Report min_q rho and the identity of the minimising quarter, and
   max_q |rho_minus_q minus rho| / rho.
3. Anchor matrix: recompute rho for every (base, terminal) pair with base in
   2008 to 2012 and terminal in 2021 to term. Report the full matrix and its
   minimum, with the winning cell printed.
4. Moratorium exclusion: recompute rho with 2020Q1 to 2021Q2 removed from the
   anchors and from any smoothing.
5. Entity concentration bound. MLAR is aggregated across firms, so concentration
   cannot be tested directly; bound it. Compute the negative-binomial dispersion
   of each book's quarterly possession series, and the one-lender bound: in both
   the base and the terminal year, identify the largest single-quarter
   non-regulated possession excess over its trailing four-quarter median, attribute
   that excess to a single entity, remove it, and recompute rho.
6. Because the minimum of many noisy ratios is downward-biased, calibrate the
   minimum: bootstrap the panel 2,000 times at SEED=0 under the null that the
   book-specific intensity paths are the estimated ones, recompute min over the
   derived cut set on each draw, and compare the observed minimum against the
   5th percentile of the bootstrap minima. Apply the falsification condition to
   the calibrated minimum.

### Falsification condition

OVERTURNED if the calibrated minimum of rho over the derived candidate set is
below 1.50, OR if dropping any single quarter moves rho by more than 40 per cent,
max_q |rho_minus_q minus rho| / rho > 0.40, OR if rho excluding 2020Q1 to 2021Q2
is below 1.50. WEAKENED if the calibrated minimum lies in [1.50, 2.20).

### Positive control

Construction in which the claim is FALSE by construction. Synthetic quarterly
panel in which both books carry identical constant intensity 0.050 in every
quarter, so the true rho is 1.00 at every cut, except that one injected quarter
inside the regulated book's base year carries 3.2 times the normal possession
count, an artefact quarter of the kind a single large lender's batch of
completions produces. The headline returns rho of about 3.2, an apparent
confirmation. Leave-one-quarter-out must return min_q rho = 1.00, below 1.50, and
a swing of about 69 per cent on that quarter. The attack must return OVERTURNED.

Second, two-sided control: the same panel but with the regulated book's threefold
compression spread evenly across all quarters and both anchors. The attack must
return a calibrated minimum of at least 2.2 and therefore SURVIVES.

### Why it can fail

MLAR is firm-aggregated, so the entity arm is a bound and not a test: a genuinely
concentrated non-regulated book cannot be excluded from these data at all, and
that must be written as an untestable limitation rather than reported as a passed
check. The bootstrap calibration in step 6 assumes the estimated intensity paths
are the data-generating process, which is the very thing under test, so the
calibration is conservative in one direction and circular in another. Excluding
the moratorium removes the one period in which the two books' legal treatment was
most nearly identical, which is arguably the wrong counterfactual and will be
argued so by a defender. Base years 2008 and 2009 sit inside a possession peak
whose timing differs across the two books, so the anchor matrix conflates cut
choice with cycle phase and its minimum may be a phase artefact rather than a
fragility.

---

## R2-A5. Securitisation, portfolio sales and servicing cut across the perimeter, so the regulated book sheds its worst loans rather than compressing

### Confound

MLAR is a return made by regulated firms about loans they own or administer. The
securitised, off-balance-sheet and administered-for-others splits do not follow
the regulated or non-regulated classification of the underlying contract: a
regulated mortgage contract sold into a securitisation vehicle, a closed book or
an inactive lender remains a regulated contract, but which entity reports its
arrears and its possessions, and in which section, need not stay constant. Closed
book and portfolio sales accelerated across this window. If the loans leaving the
reported regulated book are selected on distress, which is exactly what portfolio
sales of legacy and non-performing books select on, then the surviving regulated
book's possession intensity falls by attrition with no change whatsoever in
lender conduct. This produces the claimed pattern in full, and it is the most
dangerous of the five confounds because its signature is identical to the claim's.

### Computation

1. Extract MLAR's securitised, off-balance-sheet and administered splits at the
   same grain as the arrears and possession rows, for each book.
2. Recompute the estimand on three perimeters: on-balance-sheet only; on-balance-
   sheet plus securitised, which is the headline perimeter; and securitised only.
   Report C_R, C_N and rho on each, with counts.
3. Attrition measurement. For each book, decompose the log change in account
   counts across the window into new lending, from the MLAR lending rows, and all
   other exits, and compute the cumulative unexplained exit, that is exits not
   attributable to arrears cure, redemption at the book's own average redemption
   rate, or possession. Report X = unexplained_exit_R / unexplained_exit_N.
4. Attrition bound, the arm that adjudicates. Assume the arrears cases that left
   the reported regulated book carried a possession intensity equal to the 90th
   percentile of the observed book-quarter intensity distribution. Re-add them,
   both cases and implied possessions, to the regulated book in each terminal-year
   quarter, and recompute rho_bound. Print the full percentile curve of
   rho_bound against the assumed exit intensity percentile, and print the crossing
   percentile at which rho_bound first falls to 1.50.
5. External enumerator cross-check. MoJ mortgage possession claims, orders and
   repossessions for England and Wales, 1999 to 2026, count court actions
   regardless of who owns or services the loan and cannot be shed by a portfolio
   sale. Compute the MoJ repossessions-per-claim and claims-per-MLAR-arrears-case
   compression over the same base-to-term window and compare with the MLAR
   regulated-book compression.

### Falsification condition

OVERTURNED if rho_bound at the 90th percentile assumption is below 1.50, OR if
rho on the on-balance-sheet-only perimeter is below 1.50, OR if the regulated
book's cumulative unexplained exit exceeds the non-regulated book's by a factor
X > 2.0 while rho on the securitised-only perimeter is below 1.50. WEAKENED if
rho_bound lies in [1.50, 2.20), or if the MoJ cross-check shows total
repossessions-per-claim compression below 1.30 over the same window while the
MLAR regulated book shows above 2.20, which is a documented external
inconsistency that must be carried into the abstract either way.

### Positive control

Construction in which the claim is FALSE by construction. Synthetic panel in
which both books carry identical constant true intensity, 0.050 per arrears case
per year, at every date, so no conduct difference exists. Between 2015 and 2020
the regulated book sells 55 per cent of its arrears cases off the reported
perimeter, and the sold cases are selected as the highest-intensity ones, at
0.090, while the non-regulated book sells nothing. The surviving reported
regulated book's measured intensity falls from 0.050 to about 0.019, a measured
compression of roughly 2.6-fold produced entirely by attrition, and the headline
rho is about 2.6, an apparent confirmation. The attack's step 4 must re-add the
sold cases and return rho_bound of about 1.00, below 1.50, and therefore
OVERTURNED.

Second, two-sided control: the same selective sale pattern with a genuine
threefold regulated conduct compression laid on top. The attack must return
rho_bound of about 3.00 and therefore SURVIVES.

### Why it can fail

MLAR may report the securitised split for balances only and not for arrears
counts or possessions, in which case the perimeter re-estimates in step 2 are
UNDECIDABLE and only the bound and the MoJ cross-check adjudicate. The 90th
percentile in step 4 is a pre-fixed choice and a defender can argue for any other
value, which is why the whole percentile curve and the crossing percentile must
be printed rather than the single number. The unexplained-exit decomposition
requires a redemption rate that MLAR may not report by book, in which case it
must be assumed common across books, which is the assumption most favourable to
the claim. MoJ counts actions rather than accounts and its denominator is claims
rather than arrears cases, so a divergence between MoJ and MLAR is suggestive
rather than dispositive. Portfolio sales also occurred on the non-regulated side,
notably of buy-to-let books, so X may sit near 1 for reasons that do not vindicate
the claim and must not be read as clearance.

---

## Note to the ANALYST on scope

The claim under test is the England and Wales perimeter contrast. Nothing in this
register adjudicates the four-jurisdiction comparison in SPEC.md. If the abstract
carries the perimeter contrast as a headline, these five attacks bind it. If the
perimeter contrast is demoted to a supporting panel, that demotion must be
recorded and the register re-pointed at whatever statistic the abstract then
carries, by the ADVERSARY and not by the ANALYST.

## APPENDED 2026-08-01: admissibility defect in R2-A3 and R2-A5

Appended, not overwritten, per protocol v2 section 1. Found by the ADJUDICATOR of
the restriction test (a different agent from either round-two role) while checking
attacks/v2r2_results.json at source, and confirmed there.

v2r2_results.json records R2-A3 with controls.control_true = {"verdict":
"OVERTURNED", "fires": false}: the two-sided control required to show the attack
can return SURVIVES on a case where the claim is TRUE did not do so. V2-RUN-R2.md
line 65 states this openly. R2-A5's claim-true control is recorded as failing in
the same way at line 111. Both attacks are nonetheless recorded "admissible": true
and both verdicts stand in the round-two tally.

Protocol v2 section 2 says an attack must be shown capable of failing before its
result is admissible. An attack that returns OVERTURNED on a case built so the
claim is true is not discriminating; it is returning its verdict regardless. That
is the wave-3 defect class, one level further in. R2-A3's OVERTURNED verdict, which
is what closed the interpretive reading of the perimeter contrast in round two,
therefore rests on an inadmissible attack and does not stand on its own.

This does NOT reinstate the interpretive claim, for two reasons recorded here so
the point cannot later be argued the other way. First, the restriction test is
independently admissible (all four of its controls fire, under both dispersion
specifications) and returns UNDERPOWERED, which is terminal and may not be read as
a survival. Second, the reclassification R2-A3 was pointed at is established here
by an admissible route: the differential level shift is -0.46868 at 2016Q2 and
-0.5182 at 2016Q1, 13.7 per cent of the regulated arrears denominator arrives in
the single quarter of the move, and the MLAR workbook's own Notes sheet dates the
second-charge move to 2016Q1. The confound is real; the attack that named it was
not admissible evidence for it.

A separate documented reporting change was found in the same pass and is not in any
register above: sheet 1.7 carries a 2025Q2 note that some arrears cases were
reclassified as possessions. It sits inside the terminal endpoint year of every
window in this paper and damages any T = 2025 endpoint comparison on this series.
