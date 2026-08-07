# UK-17 response to reviewers

This memorandum records two verification rounds. Round 1 below is the original
referee and verifier round and is reported as it was answered at the time, with
supersession notes where round 2 later moved the ground. Round 2, reported in
its own section after the round 1 record, is a second adversarial pass under the
programme's protocol v2, whose two decisive results, the replacement of the
robustness envelope by a derived specification space and the withdrawal of the
decisive-control claim, define the manuscript now enclosed.

## Round 1

The draft titled "The Price of a Fresh Start: Abolishing a GBP90 Fee and the Take-Up of
Statutory Debt Relief in England and Wales" was read by two referees, an applied
microeconometrician and a household-finance economist, both of whom returned major
revision, and by an adversarial verifier whose sole task was to try to refute the paper's
claims. The verifier checked 63 claims across the manuscript and the project results file
and returned CLAIM_FAILS on three material findings and five minor ones.

We did not argue with any of the eight. We re-tested every one of them against the
artefacts before acting, by re-running the pipeline in a fifth script written for that
purpose (`code/9x_redteam_fixes.py`, output in `results/redteam_fixes.json`, narrated in
the Red-team corrections section of `RESULTS.md`). All eight held. Six claims are therefore
withdrawn outright, one headline sentence is replaced by a null, and the paper's central
robustness statement is restated in two dimensions rather than one.

The revision is not cosmetic. The verification pass removed the paper's most quotable
result, demoted the device that defended its headline, and cut the lowest defensible bound
on that headline from 5,314 orders to 408. We report all three in the manuscript in the
sections where the claims were made, rather than in an appendix, because the failures are
of a kind a reader is entitled to see next to the surviving numbers.

## The central decision

The two referee reports and the verification pass converge on one criticism: the paper
defended a magnitude it had not earned. It reported a robustness envelope that swept one
dimension, screened that envelope with a rule that was correlated with what it screened,
and then carried a derived measurement claim that assumed the counterfactual offsets on
own-petition bankruptcies and individual voluntary arrangements were zero, an assumption
its own Table 2, where both series come in below counterfactual, contradicts. Each of
those three moves made the headline look tighter than the design can support.

The paper was revised in round 1 so that the sign claim and the persistence claim carry
the argument, with the magnitude stated as a range whose least favourable cut was quoted
in the abstract. Round 2 note: that round 1 treatment is itself superseded; the abstract
now carries the derived specification space of Section 5.4 and no one-at-a-time range at
all, per the round 2 section below. The estimate of 9,091 excess orders over twelve
months, 24.7 per cent above counterfactual, 758 orders a month, is retained as the
primary specification and is unchanged through both rounds.

## Point-by-point

### M1. The 58 per cent claim and the overstatement factor of 2.4 (withdrawn)

Finding. The claim that 58.2 per cent of the reform-year rise in published individual
insolvency is the fee rather than distress, and that an analyst reading the official series
as a distress indicator overstates the change by a factor of 2.39 with an interval of 1.90
to 3.29, was computed by subtracting the gross DRO excess of 9,091 from the published
total. That assumes the modelled offsets on the other two debtor-initiated instruments are
exactly zero. The paper's own Table 2 says they are not: own-petition bankruptcies came in
1,343 below counterfactual and individual voluntary arrangements 6,264 below.

Re-test. Confirmed. Applying the identical estimator to the outcome the claim is about, the
published England and Wales individual-insolvency total, gives an excess of 1,786 orders
with a 95 per cent interval of -7,355 to +10,434, which spans zero, against a minimum
detectable effect of 8,863. That is 11.4 per cent of the 15,611-order published rise, with
an interval on the share of -47.1 to +66.8 per cent, and an overstatement factor of 1.13
with an interval of 0.68 to 2.98, which spans one. The debtor-initiated total gives 1,161
orders, an interval of -7,986 to +9,942, 7.4 per cent of the rise and a factor of 1.08 with
an interval of 0.66 to 2.69.

Action. The 58 per cent and the factor of 2.4 are withdrawn, along with every sentence that
reads the published series as demonstrably distorted in level. Section 5.11 now reports all
three attributions side by side in Table 12 and states which is correct and why. Section
6.3 and the conclusion are rewritten so that the measurement contribution is a null about
levels and a warning about instrument mix.

What survives is the composition result, which is unaffected: across the reform year debt
relief orders ran 9,091 above counterfactual while own-petition bankruptcies ran 1,343
below and individual voluntary arrangements 6,264 below. What also survives, and is now
stated as the operative caveat, is that the design could not have detected a level
distortion smaller than the 9,628-order minimum detectable IVA offset, so the null is a
statement about power as much as about the series.

### M2. The admissibility rule is post hoc, and it is one-sided (relabelled)

Finding. The rule that discarded a counterfactual whose forward projection implies a price
cut to zero reduced take-up was described as pre-committed, pre-specified and checkable
before the excess is seen, three descriptions withdrawn under this item. It is none of
those, and it is not independent of what it screens.

Re-test. Confirmed on both counts. The rule appears in no design document: it is absent
from `SPEC.md` and from `STAGE0.md`, and it was introduced in `code/03_attack.py` at
section 1(a2), where it is computed after the sweep excesses of section 1(a) have been
computed and printed. On independence, the screening statistic and the twelve-month excess
correlate at a Spearman of 0.983 with p below 0.0001 and a Pearson of 0.996 across the nine
linear specifications, and at a Spearman of 0.991 and a Pearson of 0.996 across the eleven
one-at-a-time cells. Both quantities are monotone functions of the same extrapolated trend.

The consequence is structural. The rule can only ever flag a specification whose
counterfactual is steep, which is precisely a specification whose estimate is low. It
cannot flag one that under-projects, however implausible the implied later effect: the
2022-01 window is retained with a screening statistic of +20,186 over fifteen months, or
1,346 orders a month, against this paper's own twenty-seven-month persistence estimate of
804 a month, and on the full cross the rule retains a cell implying an effect of +544 per
cent.

Action. Three claims are withdrawn: that the rule is pre-committed, that it is
pre-specified, and that it can be checked before the excess is seen. The rule is retained
as a column in Tables 4 and 5 and is relabelled a post hoc diagnostic describing each
counterfactual's out-of-sample behaviour, with its correlation with the estimate printed
beside it in Section 4.4. It no longer defines the headline envelope and is no longer used
to exclude low estimates. Section 6.5 lists its post hoc standing as a load-bearing
limitation rather than a footnote.

### M3. The robustness envelope was one-dimensional (restated)

Finding. All nine specifications of the fit-window sweep hold the trend linear, so the
range they produce measures the fit window and nothing else. The envelope was reported as
though it measured specification dependence in general.

Re-test. Confirmed, and the second dimension bites. On the same 96-month primary window a
quadratic trend gives 7,687 orders with an interval of 4,214 to 10,819, or +20.1 per cent,
and a cubic gives 6,421 with an interval of 408 to 11,391, or +16.3 per cent. Neither is
flagged by the diagnostic. Trend order costs 2,670 orders of the estimate on the primary
window, against a fit-window range of 3,684 orders among the unflagged linear
specifications, so the dimension the sweep held fixed moves the answer nearly as much as
the dimension it varied.

Action. Table 5a is new and reports the trend-order sweep with parameter counts and
residual degrees of freedom. The envelope is restated across the eleven one-at-a-time
perturbations of the primary specification, nine fit windows at linear trend plus quadratic
and cubic on the primary window:

| envelope | point range | lowest 95 per cent lower bound | cannot reject zero |
|---|---|---:|---:|
| linear only and unflagged, as published and now superseded | 8,212 to 11,896 | 5,314 | 0 of 7 |
| one-at-a-time, unflagged | 6,421 to 11,896 | 408 | 0 of 9 |
| one-at-a-time, all eleven | 2,605 to 11,896 | -5,270 | 1 of 11 |

At the close of round 1 the abstract quoted the least favourable cut of that restated
envelope, the fifteen-month fit window at +6.0 per cent with an interval of -5,270 to
+9,084 that cannot reject zero, and, among the cells the diagnostic does not flag, 6,421
orders at +16.3 per cent with a lower bound of 408. The 5,314 figure the abstract
previously called the least favourable cut was withdrawn then. Round 2 note: the
one-at-a-time envelope restated in this action was itself superseded by the derived
product space, and the abstract no longer quotes any one-at-a-time range or any
diagnostic-defined cell; see the round 2 section.

### Minor 1. The placebo count, and what it implies for every interval in the paper

Confirmed. Three of the six placebo intervals exclude zero, not two: 2016-04 on the
negative side and 2018-04 and 2023-04 on the positive. The realised two-sided
false-positive rate of this machinery on this series is therefore three in six against a
nominal 5 per cent level, and the realised positive rate is two in six, reaching +11.5 per
cent.

The consequence is larger than the count. A procedure that rejects the null on half of six
known nulls is not delivering 5 per cent coverage error, so every nominal 95 per cent
interval in this paper, including the headline interval, is an understatement of the true
uncertainty. Section 5.4 now says so in those words, and Section 6.5 carries it as the
third of seven load-bearing limitations. We also note there that the 2023-04 placebo is not
a pure placebo, because the February 2023 hub reform sits two months before it and is only
partly absorbed by the step term.

### Minor 2. The abstract quoted the more favourable bootstrap bound

Confirmed. The paper's own rule, stated in Section 4.3, is to quote the wider envelope
across the 2,000-draw and 4,000-draw runs of the identical specification. The abstract
quoted the 4,000-draw run alone, at 7,416 to 10,864 and 19.26 to 30.99 per cent. The wider
envelope is 7,409 to 10,864 and 19.24 to 30.99. Corrected throughout, and the two runs and
the rule are now stated in Section 4.3 so a reader can see that the choice moves the bound
by seven orders and nothing else.

### Minor 3. The 1,161 figure does not reconcile with its own table

Confirmed as a disclosure failure. The three separate excesses in Table 2 sum to +1,484
orders while the fourth row, the debtor-initiated total, is +1,161. The gap of 324 is
exactly the difference between the sum of the three separate counterfactuals, 115,501, and
the counterfactual of the summed series fitted directly, 115,824: under a multiplicative
log-linear model the counterfactual of a sum is not the sum of the counterfactuals. The
directly fitted figure is the one reported, because its interval is estimated on the series
it describes, and the difference is immaterial against an interval 17,929 orders wide. The
arithmetic is now stated explicitly in Section 5.1 rather than left for a reader to
discover.

### Minor 4. "Stated beside every appearance of the gross figure" was false

Confirmed. The headline, persistence, ceiling, published-total and discussion sections
and the conclusion quoted the gross figure alone, and in the revised manuscript the gross
count still appears far more often than the net count of 1,161 orders. The claim is
deleted rather than repaired, and the manuscript now states accurately where the net
figure is reported, in its net-entry, published-total and discussion sections, and
instructs the reader to carry it wherever the gross count appears.

### Minor 5. The local-authority coherence check did not check the panel

Confirmed. The 100.00 per cent figure compares the location release's own England and Wales
total row for 2024 with the long-run monthly CSV, that is, two published national totals,
and says nothing about the rows used here. Three figures are now reported in Section 3.3:
the 316 England and Wales lower-tier rows sum to 43,016, or 99.46 per cent of the national
total; the 294 English rows that actually enter the panel sum to 40,811, or 94.36 per cent
of the England and Wales total and 94.87 per cent of the lower-tier row sum; and the
residual is the 2,205 orders made in the 22 Welsh authorities that the England-only
deprivation index excludes.

## Claims withdrawn

Withdrawal is the honest outcome for six claims, and we list them here rather than leave
them to be inferred from the revised text.

1. That 58.2 per cent of the reform-year rise in published individual insolvency is the fee
   rather than distress. Withdrawn under M1. The same estimator applied to the published
   total gives 11.4 per cent with an interval of -47.1 to +66.8 per cent.
2. That an analyst reading the official series as a distress indicator overstates the
   change by a factor of about 2.4. Withdrawn under M1. The factor estimated on the total
   itself is 1.13 with an interval of 0.68 to 2.98, which spans one.
3. That the admissibility rule was pre-committed. Withdrawn under M2. It appears in no
   design document.
4. That the admissibility rule was pre-specified. Withdrawn under M2. It was introduced in
   the attack script.
5. That the admissibility rule can be checked before the excess is seen. Withdrawn under
   M2. It is computed after the sweep excesses, and it correlates with them at a Spearman
   of 0.983.
6. That the least favourable cut of the design is 5,314 orders. Withdrawn under M3. Once
   trend order enters, the lowest 95 per cent lower bound among unflagged one-at-a-time
   specifications is 408.

One further claim is deleted rather than withdrawn, because it was a statement about the
manuscript rather than about the data: that the net figure is stated beside every
appearance of the gross figure. See Minor 4.

Nothing else was withdrawn in round 1. Findings 1, 4, 5, 6 and 7 of the results file are
untouched by all eight corrections: the persistence result at 804 orders a month
twenty-seven months on, the ceiling and announcement checks, the channel decomposition,
the cross-sectional substitution bound, the incidence result and the supply-side
description are all computed from series and windows that the three material findings do
not touch. Round 2 note: the closing item this list originally carried, the three
comparator rejections of a common distress shock, is superseded; round 2 overturned the
decisive-control reading of Finding 3, and the round 1 restated envelope was replaced by
the derived specification space, both per the round 2 section below.

## Where the fix pass found the verification pass wrong

The verifier was right on all eight findings, but not right about everything inside them,
and the record should show where the re-test did not go where the finding pointed.

The circularity of the diagnostic is a rank property, not a linear one. The correlation of
0.996 between the screening statistic and the estimate holds on the nine linear
specifications and on the eleven one-at-a-time cells, and we report it there. It does not
generalise to the full nine-by-three cross, where the Pearson correlation falls to 0.644
while the Spearman correlation is 0.994. The manuscript therefore quotes the rank
correlation for the cross and the Pearson figure only for the sets on which it holds. The
substantive point is unaffected, because the one-sidedness of the rule follows from the
rank ordering and not from linearity, but a reader given 0.996 as a property of the whole
grid would have been given a number the artefacts do not support.

The full cross is not a usable envelope and we declined to report it as one. Taking the
correction to its literal conclusion would make the twenty-seven-cell cross the robustness
statement. It cannot be. Short windows cannot carry high-order trends: the fifteen-month
window with a cubic trend leaves three residual degrees of freedom and its projection
diverges to a sixty-five-digit number, so only 26 of 27 cells are point-estimable; across
those 26 the excess runs from -23,661 to +38,793 with a lowest bound of -72,627 and nine
cannot reject zero; and the diagnostic retains a cell implying +544 per cent. The cross is
computed, released in the results file and described in Section 5.4, with the reason it is
uninformative stated rather than quoted as a range. Round 2 note: round 1 closed this item
by declaring the eleven one-at-a-time perturbations the operative envelope; that
declaration is withdrawn, because round 2 established that no one-at-a-time set is an
envelope of this design at all.

The 1,161 figure is not an arithmetic error. The finding was raised as a table that does
not add, and it does not, but the re-test located the gap exactly, at 324 orders, and
established that it is a property of the estimator rather than a mistake in the number. The
correction is a disclosure, not a re-estimation, and the reported figure stands.

## Round 2: adversarial reverification under protocol v2

After the round 1 revision, the paper went through a second adversarial pass under the
programme's protocol v2. Six attacks were registered against the paper's six claims, and
every attack had to classify a claim-false and a claim-true synthetic control correctly
before its result on the real series could count; an attack failing either gate is
inadmissible and its claim is recorded untested, which is not the same as true. The
register, run log and envelope check are archived in the project's attacks folder, and
the outputs in its results folder.

Two attacks were admissible, and both moved the paper.

First, the envelope. The v2 pass derived the specification dimensions from the estimation
code itself and showed that the round 1 envelope, eleven one-at-a-time perturbations, was
a minimum and maximum over a hand-reachable sliver of the design: the code varies nine
dimensions, whose admissible product is 6,516 specifications, of which a one-at-a-time
star reaches 24, or 0.37 per cent. Across the full space the twelve-month excess runs
from -1,605,906 orders, at a fifteen-month window from January 2023 with a cubic trend
and no seasonality terms, a cell the registered retention rule keeps, to +38,908, at a
twenty-one-month window from July 2022 with a cubic trend on the seasonally adjusted
series; 58.5 per cent of the space lies outside the round 1 range of 2,605 to 11,896,
1,414 cells give a non-positive excess, and the round 1 minimum of 2,605 comes from a
cell the registered rule rejects as under-identified. The manuscript's abstract and
Section 5.4 now report the whole-space extremes with their winning specifications, the
space median of 9,259, within 170 orders of the headline, and the only examined family
with a strictly positive floor, fit windows starting January 2019 or earlier with a
linear trend, 1,920 cells running 3,854 to 20,297. No unconditional envelope is claimed
anywhere, because the design does not have one. The primary cell itself was rebuilt
independently, by a hand-written iteratively reweighted least squares loop sharing no
code with the pipeline, and reproduces to 4.5e-08 on 9,090.9 excess orders and 24.68 per
cent.

Second, the decisive control. The round 1 manuscript called the Breathing Space
comparison decisive at a difference-in-differences of 1.401. The v2 attack put the
control on the same trend-adjusted estimator as the treated series and the claim failed:
the control comes in at 0.826 of its own counterfactual at the registered fit window,
between 0.810 and 0.868 at all nine admissible windows, so it cannot certify that advice
demand was flat; its raw flatness is saturation. The trend-adjusted differential is
1.509 with an interval of 1.402 to 1.628 against a minimum detectable ratio of 1.113, so
the differential survives while the decisiveness does not. Section 5.5 now reports the
comparison in exactly those terms, reports Northern Ireland on the same estimator at
2.090 times its own counterfactual with a differential of 0.597 and an interval of 0.380
to 0.871, reported for scale and not inference, and reports that Scotland admits no fit
window under the ramp test. The claim that a common distress shock is decisively
rejected is withdrawn; the manuscript now says the confound is disfavoured and by how
much.

Four attacks failed a validation gate and were inadmissible, so four claims are untested
rather than confirmed, and the manuscript now says so in its Section 6.5: the
twenty-seven-month persistence figure is certified only on the linear family, because
twenty-seven-month polynomial extrapolations swallowed even a synthetic true shift; the
fee-only window comparison is not deferral-netted, and netting it on the paper's own
numbers removes the margin while the netted version fails a true-claim control at 0.870
against parity, so Section 5.7 now rests the fee attribution on the joint model alone;
the deprivation instrument's empirical minimum detectable gradient is nearer 3.2 than
the analytic 2.97 per cent per standard deviation, disclosed in Section 5.8; and the six
placebo dates are hand-chosen Aprils out of 38 admissible months, disclosed in Section
5.4. None of the four claims was shown wrong; none is described as adversarially
certified.

Three mechanical findings were also closed: two summary keys in the attack script's
output that still presented the round 1 envelope's superseded 5,314 lower bound as
current now carry explicit superseded markers, with values unchanged; every named
methods statement was verified against the code and passed; and the minimum detectable
IVA offset, stored as 9,627.76, is now rounded 9,628 everywhere, correcting three stale
roundings.

## Standing

The paper is materially weaker than the version the referees read, weaker again than the
round 1 revision, and we regard that as the correct outcome rather than a concession. Its
surviving claims are that a GBP90 fee gated roughly a quarter of the caseload of a
statutory relief instrument, 9,091 orders against the primary counterfactual with the
derived specification space centred at 9,259; that the shift is a permanent level change
still running at 804 orders a month after twenty-seven months on the linear family, and
untested beyond that family; that a common distress shock is disfavoured by three
comparators and decisively rejected by none of them; and that the composition of the
official insolvency series moved sharply across the reform while its total did not
detectably move at all. Its magnitude has no unconditional envelope and is bounded
between 3,854 and 20,297 only on the long-window linear family; its intervals are
demonstrably too narrow on machinery that returns intervals excluding zero on three of
six known nulls; and its net-entry margin is not identified on published data.

We would welcome a further round. We note that every withdrawal in both rounds was
generated by attacking the paper's own defences with the paper's own estimator or its
own code, before submission rather than after, and that the artefacts supporting every
correction, including the full per-cell product space and both synthetic control runs
for every v2 attack, are released alongside the manuscript.
