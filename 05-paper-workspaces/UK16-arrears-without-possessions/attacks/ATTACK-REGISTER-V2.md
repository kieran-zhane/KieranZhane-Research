# UK-16 attack register, protocol v2

Written 2026-08-06 by the ADVERSARY under ADVERSARIAL-PROTOCOL-V2.md section 2.
Append-only from this point. Amendments are appended with reasons, never overwritten.

Blindness declaration. The ADVERSARY read SPEC.md, STAGE0.md, RESULTS.md, DATA-MANIFEST.md,
manuscript/MANUSCRIPT.md, manuscript/response-to-reviewers.md, the `Contents` and `Notes`
sheets of `data/raw/mlar-statistics-detailed-long-run.xlsx` (data dictionary), and
UK-37's `RESULTS.md` and `attacks/` registers. The ADVERSARY did NOT open `code/*.py` or
`results/*.json` for UK-16. No statistic on MLAR sheet 1.7 was computed here.

Target of this run, the claim the abstract carries:

> compression is confined to the FCA-regulated book, which compresses at every cut with a
> least favourable 2025 cut of 2.55 and a pooled 2023 to 2025 factor of 3.82, while the
> non-regulated book shows no episode-level compression, pooled factor 0.98, parity with 2009.

Supporting claims in scope: the fully attacked aggregate floor of 1.22; the definitional-break
check that licenses the segment split; the institutional-incidence claim that the wedge sits
where MCOB and the Mortgage Charter bind.

---

## TASK ONE. Audit of the attacks the paper already carries

The paper carries no attack register. Its attacks are described in RESULTS.md Findings 1 to 3,
in Methods 4.2, 4.3 and 4.4, and in response-to-reviewers points 8 and 10. Not one of them
carries a falsification condition stated as a number. Each is judged below on the single test
protocol v2 asks: was it CAPABLE of returning a result that contradicted the claim it was said
to test.

### Attack A, stock versus flow matching. NOT CAPABLE as a test; informative as a decomposition.

RESULTS.md: "The identity possessions/stock = (possessions/inflow) x (inflow/stock) splits the
compression factor without residual ... The identity was checked numerically and holds to nine
decimal places in all three years."

This is the wave-3 signature documented at UK-37: an algebraic identity presented as a control.
P/S is identically (P/F)(F/S) for any three positive numbers, so the check that "holds to nine
decimal places" is a check that division works. The attack has no threshold and therefore no
verdict function; the recorded outcome WEAKENED was a judgement about how far a number moved,
not a comparison against a registered bar. Its derived output, the flow-matched factor, could
in principle have fallen below 1, so the exercise is not wholly unfailable; but the quantity
the paper reports from it, "duration's share of the log factor", is a component of an identity
and cannot take a value that contradicts anything.

### Attack B, regulated versus non-regulated composition. NOT CAPABLE as a test.

Also a decomposition, and the paper says so. Its own headline output, the mix share, is
reported as unidentified across conventions (-17.0, -0.2, +16.6 per 1,000), which is the
correct treatment but confirms that no verdict was available from it. The mix-standardised
factor is a restatement of the headline under fixed weights, not a test of it.

### The definitional-break check that licenses the whole segment split. STRUCTURALLY UNFAILABLE. Three defects at once.

Manuscript 4.3 and 5.3: "the quarterly moves in the regulated share of the loan book are
examined at the candidate dates ... the moves at the two candidate regulatory dates are 0.0032
at the 2014 mortgage market review and 0.0016 at the 2016 mortgage credit directive, against a
series standard deviation of quarterly moves of 0.0060. No definitional break is visible."

1. HAND-WRITTEN CANDIDATE LIST. Two dates, written out. The publisher's own `Notes` sheet
   carries the dated instruction; UK-37 certified at least nine dated reporting instructions in
   the note rows, two of which land on sheet 1.7 or inside an endpoint year. The candidate space
   was never derived from the documentation it was supposed to be testing.
2. WRONG SERIES, WHICH MAKES THE TEST INCAPABLE OF FIRING. The test is run on the regulated
   share of the LOAN BOOK. The claim is built on the regulated share of the ARREARS book and of
   the POSSESSION counts. The workbook's `Notes` sheet states the change three separate times,
   once under loan counts, once under "Number of loan accounts in arrears" and once under
   "Number of possession cases": "most 2nd charge loans go into a separate reporting category
   (non-regulated) up to Q4 2015" and "From Q1 2016 2nd charge lending is included in the
   regulated section." Second-charge loans are a negligible share of an eleven million account
   loan book and, on UK-37's certified measurement, about 13.7 per cent of the regulated arrears
   denominator in the move quarter. A test whose statistic is two orders of magnitude smaller in
   the series it examines than in the series the claim uses cannot return "break detected"
   whatever the data contain. This is the same defect class as UK-35's truncated factorial:
   the dimension that would have produced the contradicting number was not in the test.
3. CONTROL THRESHOLD CHOSEN, NOT DERIVED. The comparison standard is the standard deviation of
   quarterly moves over the whole series, which the paper's own text says is dominated by the
   2007 and 2008 book-growth turbulence ("the five largest quarterly moves ... all fall in 2007
   and 2008"). Including the turbulence in the noise floor guarantees that a single-quarter
   definitional move passes. No power statement accompanies the null: the test never asks what
   size of break it could have detected.

The paper was told. Response-to-reviewers point 8 records a referee raising the 2016
second-charge migration, and disposes of it thus: "The referee's observation that the 2016
second-charge migration biases against the (now withdrawn) reversal no longer carries weight in
the argument, and the A/B break test remains as run, on loan-count shares, with its limits
stated." The confound was retired against the claim that was withdrawn, not against the claim
that replaced it, and the claim that replaced it is the same segment contrast measured across
the same boundary.

### The 2025Q2 reclassification check. STRUCTURALLY UNFAILABLE.

RESULTS.md and manuscript 3.6: "the aggregate stock-flow residual at that quarter is +23 cases
against a mean absolute residual of 234 across the 76 available quarters, so the
reclassification is not detectable at section-C level and no adjustment was made."

A reclassification of arrears cases into possessions obeys the stock-flow accounting identity
exactly, because a case leaving arrears for possession is what that identity is built to
absorb. The residual is therefore insensitive by construction to the event it is being used to
rule out. It is also run at section C, the total, while the claim under test is a statement
about sections A and B separately, and the noise floor quoted, 234, is ten times the statistic
it is compared with.

### Attack C, severity composition. GENUINE. It could have fired and did not.

Recomputing the compression factor on progressively deeper arrears denominators could have
driven the factor towards 1 and did the opposite, raising it to 7.33 on the deepest band. The
direction was not guaranteed by construction, the paper reports the failure plainly and
declines to count it as evidence for the headline. This is a real attack and a real result.

### The least favourable cut discipline. A TRUNCATED FACTORIAL, unresolved.

The window family is trailing lengths {4, 8, 12} crossed with lag {0, 4}, with the (12, 4) cell
absent and no lag other than 0 and 4 ever evaluated. The floor the abstract carries, 1.22
aggregate and 2.55 regulated, is the minimum of that truncated set. This is UK-35's defect
verbatim, one level down, and it is the fifth occurrence of the class the response-to-reviewers
counts in this programme: "the paper would have carried a least favourable figure that was not
least favourable, for the fifth time in this programme."

### Summary of the audit

Two of the paper's three named attacks are decompositions with no verdict function. The two
checks that license the segment split, which is the paper's central claim, are structurally
incapable of returning a contradiction: one is run on the wrong series against an inflated
noise floor from a hand-written two-date candidate list, the other on a residual that is
insensitive by construction to the event it rules out. One attack, severity composition, is
genuine and fired honestly. The least-favourable-cut machinery rests on a truncated factorial.

---

## TASK TWO. Registered attacks

House rules for the ANALYST: public data only; shared venv Python; SEED=0; deterministic; no
pip installs; every candidate space enumerated in code from the data span and the derived
floors, never written out; the winning cut printed beside every reported number. The ANALYST
may not alter any falsification condition. If an attack cannot be implemented as written, the
ANALYST records why and returns to the ADVERSARY.

Shared definitions used below. For segment s in {A regulated, B non-regulated, C total},
P_s(Y) is MLAR sheet 1.7 new possessions in calendar year Y, S_s(Y) the arrears-case stock at
Y Q2, F_s(w, l, Y) the arrears inflow summed over w quarters ending l quarters before Y Q4.
R_s = 1000 P_s / denominator, C_s(y0, y1) = R_s(y0) / R_s(y1), and
rho(y0, y1) = C_A(y0, y1) / C_B(y0, y1). The published claim is C_A(2009, 2025) >= 2.55 at its
least favourable cut, C_A pooled 2023 to 2025 = 3.82, C_B pooled = 0.98, hence rho pooled = 3.90.

Power floors, taken unchanged from UK-37's certified restriction ladder on this same table and
therefore derived rather than chosen here: an event floor of 25 on every adjudicating numerator
cell, a denominator floor of 500 on every adjudicating denominator cell, a width floor of
SE(log statistic) <= 0.20, and, when that passes, a governing-interval upper-to-lower bound
ratio <= 2.20. A run that fails a floor returns UNDERPOWERED, which is terminal and may NOT be
read as SURVIVES.

---

### V2-A1. The regulatory perimeter moved inside the comparison window

CONFOUND. The claim compares a 2009 baseline with 2023 to 2025 terminal years across a
segment boundary the publisher moved on 21 March 2016. The workbook's own `Notes` sheet dates
the move to Q1 2016 and states it three times, separately for loan counts, for arrears accounts
and for possession cases. Before the move second-charge lending sits in the non-regulated book;
after it, in the regulated book. Second-charge books carry materially higher arrears and
possession propensity than first-charge books, so the move changes both the numerator and the
denominator of both segments' rates in the same quarter, in directions that are not signed a
priori. Every quantity in the target claim straddles that move. UK-37 certified the consequence
on this exact table: a straddling contrast of 5.6965 against label-stable contrasts of 1.687458
before the change and 1.684499 after it.

EXACT COMPUTATION.
1. Documentation-first date discovery, no hand list. Parse every note row of the `Notes` sheet
   of both MLAR workbooks. Tokenise. Retain rows matching a date token
   (`(19|20)\d{2}` or `(19|20)\d{2}\s*Q[1-4]` or a month-name plus year) AND a change token
   from the derived vocabulary
   `{regulated, non-regulated, section, reclassif, included, reporting category, 2nd charge,
   second charge, possession, arrears, basis, Directive, MCOB}`. Emit the ordered set D of
   documented change quarters with the source row text beside each. Record whether 2016Q1 and
   2025Q2 are members. If either is absent, stop and return to the ADVERSARY.
2. Partition 2007Q1 to 2026Q1 at the elements of D into label-stable windows. Within each
   window take the earliest and latest complete calendar years that contain no element of D.
3. Compute rho straddling, exactly as published (y0 = 2009, y1 = 2025 and pooled 2023 to 2025),
   and rho within each label-stable window, on the identical estimator, with the winning cut
   printed. Denote rho_straddle, rho_pre, rho_post.
4. Measure the move in the series the claim actually uses. For each of the three published
   count items (loan accounts, arrears cases, possession cases) compute the quarterly first
   difference of the section A share of the section C total. Noise floor is derived, not
   chosen: m = median absolute quarterly first difference of the SAME series over all quarters
   NOT in D and not in 2007 or 2008. Report the ratio of the 2016Q1 step to m for each item.
5. Report the same for 2025Q2.

FALSIFICATION CONDITION, as numbers.
- OVERTURNED if (i) the 2016Q1 step in the section A share of ARREARS cases exceeds 5.0 x m
  (a robust outlier bar; the normal-equivalent is about 3.4 sigma, so it is conservative), AND
  (ii) rho_post < 2.00, that is the perimeter-constant contrast cannot reach the ratio implied
  by the abstract's own pair of floors, 2.55 / 0.98 = 2.60, by a margin of a fifth.
- ALSO OVERTURNED, independently, if rho_straddle / max(rho_pre, rho_post) >= 2.00, because the
  straddling comparison then asserts at least twice what either perimeter-constant comparison
  asserts.
- WEAKENED if 2.00 <= rho_post < 2.60, or if the 2016Q1 arrears-share step exceeds 5.0 x m while
  rho_post >= 2.60.
- SURVIVES if rho_post >= 2.60 AND rho_straddle / max(rho_pre, rho_post) < 1.50.
- UNDERPOWERED, terminal, if any power floor above fails on the adjudicating cells of rho_post.

CONTROL-FALSE, must return OVERTURNED. Synthetic MLAR-shaped panel, 2007Q1 to 2026Q1, two
sections, quarterly. Both sections given IDENTICAL possession propensity paths, so the true
segment contrast is exactly 1.00 at every date and the claim "compression is confined to the
regulated book" is false by construction. Then move a second-charge-like sub-book from section
B to section A at 2016Q1, sized so it is 13.7 per cent of the section A arrears stock in the
move quarter, carrying three times the arrears rate and two times the possession rate of the
host book. The attack must return OVERTURNED.

CONTROL-TRUE, must return SURVIVES. The same synthetic panel with the sub-book relabelling
REMOVED, and a genuine regulated-only compression of 3.90 imposed on section A from 2020Q1
while section B stays flat, so the claim is true by construction. The attack must return
SURVIVES.

---

### V2-A2. Every "least favourable cut" in the paper is the minimum of a truncated factorial

CONFOUND. The abstract's floors, 2.55 for the regulated segment and 1.22 for the fully attacked
aggregate, are minima over a window family of trailing lengths {4, 8, 12} crossed with lags
{0, 4} minus the (12, 4) cell. The lag dimension is truncated at 4 and the longest window is
never lagged. The programme has already had one floor move down when this family was extended
by one direction (1.30 to 1.22), which is direct evidence that the family is not exhausted.

EXACT COMPUTATION. Enumerate the candidate space in code, from the data span and the derived
floors, and never by listing:

    quarters = sorted(mlar_quarters())              # from the workbook, 2007Q1..2026Q1
    grid = []
    for w in range(1, 41):                          # window length in quarters
        for l in range(0, 41):                      # lag in quarters
            ok = True
            for seg in ("A", "B"):
                for Y in adjudicating_years():      # baseline and comparison years, from the SPEC
                    win = window(Y, w, l)
                    if win[0] < quarters[0] or win[-1] > quarters[-1]:
                        ok = False; break
                    if inflow(seg, win) < 500:      # derived denominator floor
                        ok = False; break
                    if possessions(seg, Y) < 25:    # derived event floor
                        ok = False; break
                if not ok: break
            if ok: grid.append((w, l))

Compute over the whole of `grid`, plus the stock-matched cut: C_A(Y), C_B(Y) for every
adjudicating year and pooled, and the fully attacked aggregate factor. Print the argmin cut
beside every minimum. Report separately the minimum over the paper's reported six-cut subset so
the size of the truncation is visible.

FALSIFICATION CONDITION, as numbers.
- OVERTURNED if min over `grid` of C_A at any adjudicating year-cut is <= 1.00, which
  contradicts "the regulated book compresses at every cut"; OR if min over `grid` of the
  regulated 2025 factor is < 1.50; OR if min over `grid` of the fully attacked aggregate factor
  is <= 1.00, which contradicts "every computed cut lies above 1".
- WEAKENED if min over `grid` of the regulated 2025 factor lies in [1.50, 2.50), or if the
  fully attacked aggregate minimum lies below 1.22 by 0.05 or more. In either case the abstract
  floors are wrong and must be restated at the grid minimum.
- SURVIVES if min over `grid` of the regulated 2025 factor is >= 2.50 AND the fully attacked
  aggregate minimum is >= 1.17, that is the reported floors are the minima of the derived space
  to within 0.05.
- UNDERPOWERED, terminal, if `grid` is empty or contains fewer than the six cuts the paper
  reports, since the derived space would then not contain the published family.

CONTROL-FALSE, must return OVERTURNED. Synthetic panel in which section A inflow is
concentrated 10 to 12 quarters before the possession year, so that the true minimum of C_A(2025)
sits at a (w, l) cell outside the paper's six, planted at 1.10 by construction. The attack must
return OVERTURNED. As a companion diagnostic, run the paper's six-cut subset on the same data:
it must return approximately 2.55 and miss the planted minimum, demonstrating that the defect
is what the derived grid detects.

CONTROL-TRUE, must return SURVIVES. Synthetic panel with inflow exactly constant across the
whole span, so every (w, l) cell returns the same factor by construction, planted at 3.00 for
section A. The attack must return SURVIVES with an argmin that is degenerate over the grid.

---

### V2-A3. The intervals cannot separate the values the claim asserts

CONFOUND. Every interval attached to the segment claim is a seeded Poisson simulation of the
possession counts. On complete administrative counts that measures nothing except count noise,
about plus or minus 2 per cent, and the paper says so itself. The claim, however, is a
SEPARATION claim: that 3.82 and 0.98 belong to different regimes, and that 0.98 is parity, that
is indistinguishable from 1.00 while distinguishable from compression. UK-37 certified on this
same table that the counts-only standard error of the log segment contrast is 0.0470 while the
standard error under the dispersion actually present is 0.786018, a factor of about seventeen,
with dispersion at 280.05 against a Poisson allowance of 18.13.

EXACT COMPUTATION.
1. Estimate quasi-Poisson dispersion phi_s per segment from the quarterly series: regress
   quarterly possession counts on year effects with offset log(arrears stock), take the Pearson
   chi-square over residual degrees of freedom. Estimate over the whole span and over the
   label-stable post-2016 window from V2-A1, and over the span excluding the five COVID quarters
   the paper drops elsewhere. Report all three.
2. Build 95 per cent intervals on log C_A, log C_B and log rho, pooled 2023 to 2025 against 2009,
   scaling the Poisson standard error by sqrt(phi_s).
3. Independently, a seeded moving-block bootstrap over quarters, block length 4, 5000 draws,
   SEED=0, resampling quarters within segment and recomputing the pooled factors.
4. Report the upper-to-lower bound ratio of every interval.

FALSIFICATION CONDITION, as numbers.
- OVERTURNED if the 95 per cent interval on rho INCLUDES 1.00 under either method, since the
  two books are then not separable at all; OR if the interval on C_B includes the point estimate
  of C_A; OR if the interval on C_A includes 1.00.
- ALSO OVERTURNED for the parity sub-claim if the interval on C_B has an upper-to-lower bound
  ratio above 2.20, since "parity at 0.98" is then not separable from compression or from
  reversal and may not be asserted.
- WEAKENED if the interval on rho excludes 1.00 but the interval on C_A extends below 2.55, so
  the abstract's floor is not supported once dispersion is admitted.
- SURVIVES if the interval on rho excludes 1.00 AND the interval on C_A lies entirely at or
  above 2.55 AND the interval on C_B has a bound ratio at or below 2.20, under BOTH methods.

CONTROL-FALSE, must return OVERTURNED. Synthetic panel with the two segments given identical
true propensity paths, rho = 1.00 by construction, and quarterly overdispersion set to the phi
estimated at step 1. Point estimates will wander from 1.00 by chance. The attack must return
OVERTURNED, that is the interval must cover 1.00.

CONTROL-TRUE, must return SURVIVES. Synthetic panel with rho = 3.90 by construction, dispersion
set to Poisson, phi = 1. The attack must return SURVIVES.

---

### V2-A4. The 2025Q2 arrears-to-possession reclassification lands inside an adjudicating year

CONFOUND. The FCA documents a 2025Q2 reclassification of arrears cases as possessions, and
UK-37 certified it as a documented reporting change inside the terminal endpoint year. 2025 is
one of three adjudicating years, supplies the regulated floor of 2.55, and enters both pooled
figures. The paper's check that this does not matter is the section-C stock-flow residual, a
statistic insensitive by construction to a reclassification that obeys the accounting identity,
run at the total rather than at the sections the claim is about.

EXACT COMPUTATION.
1. Print the 2025Q2 note text from the documentation-first parse of V2-A1.
2. Per segment, estimate the 2025Q2 excess in new possessions against two derived baselines: the
   segment's median new-possession count over the other three quarters of 2025 and the four
   quarters of 2024, and the segment's own 2023Q2 to 2024Q2 same-quarter level scaled by the
   segment's annual growth. Take the larger of the two excesses as the reclassification bound.
3. Recompute every adjudicating statistic three ways: as published; with 2025 dropped so the
   terminal year is 2024 and the pool is 2023 to 2024; and with the estimated 2025Q2 excess
   subtracted from possessions and added back to the arrears stock in that quarter.
4. Report the percentage move in C_A(2025), C_B(2025), C_A pooled, C_B pooled and rho pooled.

FALSIFICATION CONDITION, as numbers.
- OVERTURNED if the adjustment or the exclusion moves pooled C_B outside [0.85, 1.10], so that
  "parity at 0.98" is an artefact of the reclassification quarter; OR if it moves the regulated
  2025 factor below 1.50; OR if it moves rho pooled below 2.00.
- WEAKENED if the regulated 2025 floor moves below 2.55, or if any pooled figure moves by 10 per
  cent or more.
- SURVIVES if every adjudicating statistic moves by less than 5 per cent under both the
  adjustment and the exclusion.

CONTROL-FALSE, must return OVERTURNED. Synthetic panel with no true segment difference and a
planted 2025Q2 reclassification sized to generate the whole published segment gap on its own.
The attack must return OVERTURNED.

CONTROL-TRUE, must return SURVIVES. Synthetic panel with a genuine segment gap of 3.90 present
from 2020 and no reclassification anywhere. The attack must return SURVIVES.

---

### V2-A5. The incidence claim: does the divergence date to a conduct instrument or to the perimeter move?

CONFOUND. The abstract and the conclusion assert that the wedge "sits where MCOB conduct rules
and the Mortgage Charter bind" and that the universal instruments "cannot explain the
difference". That is an attribution to dated instruments. If the segment divergence instead
dates to 2016Q1, the attribution is to the publisher's reporting change, not to conduct
regulation.

EXACT COMPUTATION.
1. Build the quarterly series g(t) = log( R_A(t) / R_B(t) ) on the possessions-per-arrears-case
   rate, 2007Q1 to 2026Q1.
2. Detection floor first, per UK-37's mandatory rule. Plant shifts of magnitude
   0.1, 0.2, ..., 1.0 log points at every candidate quarter and record the smallest planted
   shift the procedure recovers at the correct quarter in at least 80 per cent of 1000 seeded
   replications. If that smallest recoverable shift EXCEEDS the observed maximum absolute step
   in g(t), the scan is unusable, the verdict is UNDERPOWERED and no break may be quoted.
3. If the floor clears, locate the largest absolute step in g(t) and its date, and rank all
   candidate dates by step size. Candidate dates are the elements of D from V2-A1 plus the
   instrument dates the manuscript itself names, assembled in code from the manuscript text
   rather than by hand.

FALSIFICATION CONDITION, as numbers.
- OVERTURNED if the largest absolute step in g(t) falls at 2016Q1 or 2016Q2 and exceeds the
  largest step at any conduct-instrument date by a factor of 1.50 or more.
- WEAKENED if 2016Q1 or 2016Q2 ranks in the top three steps at all.
- SURVIVES if no documented reporting quarter ranks in the top three steps AND some conduct
  instrument date holds the largest step.
- UNDERPOWERED, terminal, if the detection floor at step 2 is not cleared.

CONTROL-FALSE, must return OVERTURNED. Synthetic g(t) flat everywhere except a single step of
0.60 log points planted at 2016Q1 and nothing at any instrument date. The attack must return
OVERTURNED.

CONTROL-TRUE, must return SURVIVES. Synthetic g(t) flat everywhere except a step of 0.60 log
points planted at 2023Q3, the Charter quarter, and nothing at 2016Q1. The attack must return
SURVIVES.

---

## Declared untestable, recorded rather than decorated

The within-buy-to-let composition caveat cannot be given an attack that can fail on public data.
The claim at risk is that the 2009 non-regulated arrears book blends legacy owner-occupier with
buy-to-let while the 2025 book is close to pure buy-to-let, so the segment contrast may be
product mix rather than perimeter incidence. MLAR sheet 1.7 carries no buy-to-let split of the
arrears stock, sheet `Contents` shows no second-charge or buy-to-let arrears table, and no
public source publishes arrears cases and possessions jointly by product and by regulatory
section at quarterly frequency. Any test built from a proxy would be a test of the proxy. This
is recorded as an untested confound, which is not the same as an absent one, and the manuscript
must say so where it currently says the segment contrast is "a fact about the books as
published".

## Adjudication note for the ADJUDICATOR

Adjudication is mechanical: read the computed number, compare against the registered bar,
record SURVIVES, WEAKENED, OVERTURNED or UNDERPOWERED. An attack whose CONTROL-FALSE does not
return OVERTURNED, or whose CONTROL-TRUE does not return SURVIVES, is inadmissible and its
target claim is recorded as UNTESTED, which is not the same as supported. UNDERPOWERED is
terminal and may never be read as SURVIVES.
