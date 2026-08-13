# UK-15 response to reviewers

Manuscript: "Who Receives Heat-Pump Subsidy in England? A Well-Powered Null, and Why an
Adoption Concentration Index Does Not Identify Subsidy Incidence".

## What the review found

Three reports were received on the G3 draft. Two referees, one an environmental and
distributional economist and one a measurement specialist, returned major revision. An
adversarial verifier, whose sole task was to try to refute the draft's claims against the
released artefacts rather than to assess its contribution, checked 92 claims and returned
CLAIM_FAILS.

The two referee reports and the verifier converge on the same two objections, which are
the ones that matter and which are answered first below. Everything else the verifier
raised is a reconciliation defect: a place where the paper quoted a number that did not
tie back to the artefact it was drawn from, or described a procedure in words the code
does not implement.

Nothing was accepted on the strength of the report alone. Every finding was recomputed
against the same artefacts the draft was built on, by a single script,
`code/9x_redteam_fixes.py`, whose output is written to `results/redteam_fixes.json` and
whose recomputation is set out in full in the Red-team corrections section of
`RESULTS.md`. The script runs in 269 seconds on the full data at SEED = 0, and it was run
twice; the two outputs are byte-identical apart from the recorded wall-clock timings.
Every number quoted in this response comes from that file or from the pipeline JSONs it
was checked against.

The outcome is unusual and should be stated plainly at the top. Six claims are withdrawn,
and one of them was a claim the paper used rhetorically in three places. No headline
conclusion changes. The deprivation null, the gas-grid collapse of the value index, the
Simpson reversal, the tenure cancellation and both detector error bounds all survive
recomputation unaltered, and two of the corrections make the underlying findings slightly
stronger rather than weaker. The paper is worse in its claims and unchanged in its
results, which is the honest description of what happened.

## The two material findings

### The ECO benchmark was contradicted by the paper's own table

The draft said, in Section 5.4 and again in the discussion, that the obligation-funded
WITHDRAWN CLAIM, quoted here as the record of its withdrawal:
scheme reaches C = -0.2484 and that this is "an order of magnitude larger in absolute
value than anything measured for heat pumps". That is false, and it is contradicted by
Table 8 three rows above the sentence, which reports a new-dwelling heat-pump index of
+0.1502 on the same frame.

Recomputing the ratio of |C_ECO| against every heat-pump index in the paper gives:

| comparator | C | ratio |
|---|---:|---:|
| within-rural heat pumps (Table A3) | -0.1778 | 1.40 |
| BUS-window new-dwelling heat pumps (Table 8) | +0.1502 | 1.65 |
| social rented heat pumps (Table 4) | -0.1243 | 2.00 |
| owner-occupied heat pumps (Table 4) | +0.1235 | 2.01 |
| pre-RHI retrofit heat pumps (Table 8) | +0.1078 | 2.30 |
| RHI-era retrofit heat pumps (Table 8) | +0.0746 | 3.33 |
| no-prior-certificate heat pumps (Table 5) | +0.0574 | 4.33 |
| aggregate BUS-window heat pumps (headline) | +0.0173 | 14.36 |

The order-of-magnitude relation holds against exactly one comparator, the aggregate, and
the aggregate is a near-zero number, so a ratio against it carries no information about
magnitude. Against the heat-pump gradients that are not near zero the multiple is between
1.40 and 2.30.

The claim is withdrawn. Section 5.4 now states the narrow version: the ECO gradient is
between 1.4 and 2.3 times the largest gradients this paper measures for heat pumps, and
14.4 times the aggregate that the paper's own headline reports, with the second figure
explicitly labelled as a ratio against a near-zero denominator. The abstract and the
conclusion carry the same two-part statement.

What survives is the argument the benchmark was there to make, and it survives because it
never required the larger claim. The point is that the flat grant carries no deprivation
signal in aggregate, in either direction, at a resolution where a targeted instrument
measured on the identical frame with the identical estimator shows one clearly, and that
heat-pump adoption is not free of gradients of comparable size but contains several which
cancel. That is now stated as the finding, and Table 4 and Table A3 are cited as the
evidence for the second half of it rather than being contradicted by the sentence above
them.

### The abstract quoted the narrower of two intervals, and the paper's explanation for the two was wrong

Two intervals for C_value = +0.1596 exist in the pipeline artefacts: +0.1408 to +0.1782
from the headline script and +0.1377 to +0.1781 from the attack script. The abstract and
the conclusion quoted the narrower one. That breaks the rule the paper itself states in
Section 5.1, and the programme rule that the least favourable cut is the one quoted.
Both now quote +0.1377 to +0.1781, and so does every other place in the manuscript where
the interval appears.

The second half of the finding is the more serious one. The draft explained the two
intervals by saying that the two scripts run on slightly different LSOA frames, 32,834
areas against 32,843. That explanation is false. The nine extra areas carry zero
adoptions between them and 0.019 per cent of the households, and they move the point
estimate by five parts in a hundred thousand, from +0.159586 to +0.159636. They cannot
produce the gap between the two lower limits, +0.1408 from the headline script against
the +0.1377 now quoted throughout.

The actual cause is Monte Carlo error. `ci_bootstrap` draws `rng.integers(0, m, m)`, so
changing the number of areas m changes the random stream: the two runs are independent
bootstrap draws at B = 1,000, not the same draw on different data. Rerunning both frames
across twenty seeds each confirms it:

| frame | B = 1,000, seed 0 | 20 seeds, lo95 | 20 seeds, hi95 | mean se | B = 20,000, seed 0 |
|---|---|---|---|---:|---|
| 32,834 areas | +0.1408 to +0.1782 | +0.1374 to +0.1413 | +0.1753 to +0.1788 | 0.0097 | +0.1396 to +0.1778 |
| 32,843 areas | +0.1377 to +0.1781 | +0.1377 to +0.1414 | +0.1764 to +0.1797 | 0.0097 | +0.1396 to +0.1779 |

The seed-to-seed spread of either frame contains both reported intervals, the two frames
have indistinguishable mean bootstrap standard errors of 0.0097, and at B = 20,000 the
two converge to within one part in ten thousand. The frame explanation is withdrawn, the
Monte Carlo diagnosis replaces it in Section 5.1, and the consequence is now recorded as
a limitation of the inference machinery in Section 6.5: at B = 1,000 the 2.5th percentile
of the value index moves by up to 0.004 between seeds, and every interval in the paper
should be read as carrying that much simulation error on top of its sampling error.

## Point-by-point

The labels below are the ones used in the Red-team corrections section of `RESULTS.md`
and in `results/redteam_fixes.json`, so that each item in this response can be checked
against a named block of recomputed output.

### C1. The ECO benchmark

Addressed above. Withdrawn and replaced by the 1.40 to 2.30 statement, with 14.36 against
the aggregate reported separately and labelled.

### C2. The two value intervals

Addressed above. The wider interval, +0.1377 to +0.1781, is quoted throughout. The frame
explanation is withdrawn and replaced by the Monte Carlo diagnosis.

### C3. Heat-pump subtype counts

Section 3.1 quoted the superseded Stage-0 substring counters, 342,027 air source, 32,849
ground source, 431 community and 363 Welsh-language, alongside the G2 register total of
378,981. Those counters are independent substring searches over the same certificates,
they can fire more than once on the same description, and the list is not exhaustive, so
the figures do not sum to the total and were never a partition.

`hp_lodgements.parquet` carries a mutually exclusive assignment with priority community,
then water, then air, then ground, and it does sum to the total: 341,657 air source,
32,753 ground source, 2,738 water source, 431 community and 1,402 naming no source type.
The Stage-0 counters were reproduced exactly in the recomputation, and the differences
are accounted for row for row: 370 air-matching descriptions also name a water source or
a community scheme, and 96 ground-matching descriptions also match a higher-priority
category. The 363 Welsh-language descriptions are a language tag that cuts across all five
categories, not a sixth category, and are now described as such. Section 3.1 quotes the
exclusive partition, states that the Stage-0 figures are superseded, and gives the
reconciliation.

### C4. Switcher denominators

Section 5.3 said "31,047 observed switchers with a readable pre-install fuel, 28.8 per
cent on mains gas", while Table A2's rows sum to 31,165 switchers with an on-gas share of
28.68 per cent. Two denominators were in play in one sentence.

Both were recomputed. 8,938 of the 31,165 English switchers were previously on mains gas,
which is 28.68 per cent; 31,047 of those switchers have a readable prior main fuel,
giving 28.79 per cent on the readable subset; the two denominators differ by the 118
switchers with no readable prior fuel. All 8,938 on-gas switchers have a readable prior
fuel by construction, so those 118 sit in the larger denominator and cannot be on gas.
The paper now quotes 28.68 per cent, which is the figure Table A2's columns sum to, and
Table A2 carries both denominators as separate columns with the difference stated. The
two differ by at most 0.4 percentage points in any decile.

### C5. The rural comparator was measured at the wrong grain

The referee reading this section as a measurement problem was right, and the correction is
the one the referee asked for. DESNZ table 1.5 classifies each redeeming property
individually. The draft compared it against an EPC share built by taking the majority
rural-urban class of each property's LSOA, which is not the same operation. A
property-level `rural_flag` was available in `bus_installs.parquet` the whole time and is
now used.

On the English analysis frame the property-level rural share is 57.94 per cent against
56.82 per cent under the majority rule, the two disagreeing on 1,466 of 69,259 properties:
1,120 rural properties sitting in majority-urban LSOAs and 346 urban properties in
majority-rural ones. On England and Wales, which is the population the official statistic
covers, the property-level share is 59.94 per cent of the 75,302 properties with a
readable class, against the official 48.83 per cent.

Redoing the external reweighting at property level:

| version | weight rural | weight urban | C_IMD | C_value | fall in C_value |
|---|---:|---:|---|---|---:|
| LSOA majority (superseded) | 0.8594 | 1.1850 | -0.0028 (-0.0207 to +0.0163) | +0.1359 (+0.1138 to +0.1548) | 14.9% |
| property level (used) | 0.8428 | 1.2166 | -0.0067 (-0.0247 to +0.0126) | +0.1323 (+0.1098 to +0.1514) | 17.1% |

The correction strengthens the finding slightly: the detector's rural over-representation
now accounts for 17.1 per cent of the raw value index before any conditioning, against
14.9 per cent under the superseded rule. Both reweighted deprivation indices remain nulls
and are not distinguishable from the unweighted one. The superseded figures are retained
in the text as the comparison, so that the direction of the correction is visible.

### C6. Two lodgement counts 687 apart, and two ratios four lines apart

The draft presented 83,378 and 82,691 as the same quantity, and set a ratio of 1.046
against a ratio of 0.946 without saying they are ratios of different numerators. Both
reconcile exactly:

| step | lodgements |
|---|---:|
| Stage 0, month grain 2022-05 to 2026-03, rows with a local authority code | 83,378 |
| less lodgements dated 1 to 22 May 2022 with a local authority code | -778 |
| plus window lodgements with no local authority code | +91 |
| equals G2 date-exact window lodgements | 82,691 |
| less repeat lodgements on an already-counted property | -7,298 |
| equals G2 distinct properties | 75,393 |

Over the same 79,704 official redemptions the three ratios are 1.0461 for Stage-0
month-grain lodgements, 1.0375 for date-exact window lodgements and 0.9459 for
deduplicated properties. Only the last is the ratio Table 9 uses, and none of the three is
a coverage rate, which is a scope limit recorded at the Stage-0 gate before any pipeline
was built. Section 5.5 now sets out the reconciliation before quoting either figure.

### C7. The standardisation covariate set was mislabelled

The abstract attributed the +0.0318 end of the standardised range to standardisation on
"mains-gas prevalence and rural share". That is the two-covariate model, and it returns
+0.0157 (-0.0039 to +0.0350). The +0.0318 (+0.0121 to +0.0506) figure comes from a
five-covariate model: gas share, gas share squared, rural share, flat share and mean floor
area, deviance explained 0.4523. Table 7 compounded the error by labelling that row "plus
flat share and mean floor area", which hides the quadratic gas term and reads as
cumulative on the row above.

Every row of Table 7 now names its covariates in full and carries a covariate count k, and
a note states that the rows are alternative specifications rather than a cumulative
sequence. The abstract leads with the least favourable +0.0318 cut and names the model it
comes from, then gives +0.0157 and the second gas measure's +0.0105 (-0.0086 to +0.0293)
as the two-covariate results. The verbal summary is unchanged and remains correct: between
80 and 93 per cent of the value gradient is removed depending on the covariate set.

### C8. The standardisation bootstrap is not the same object as the raw one

Section 4.4 said the bootstrap for the standardised index is applied "exactly as" for the
raw index. That is untrue. `standardised()` fits the Poisson generalised linear model once
on the full sample, holds the fitted expected counts fixed and resamples areas, so the
reported standardised intervals are conditional on the fitted model and propagate no
coefficient uncertainty. The sentence is withdrawn and replaced by a statement of what the
code actually does, and Table 7b now reports a full bootstrap that refits the model inside
every replicate, B = 1,000 at SEED = 0. The consequence for the reported intervals is
covered under "where the review was wrong" below.

### C9. The paired missingness sentence changed population mid-sentence

The draft wrote that the certificate mains-gas flag is missing on 57.2 per cent of
heat-pump certificates across 2012 to 2026, with 7.9 per cent in parentheses for the BUS
window. The first figure is over all heat-pump certificates and the second over BUS-window
retrofit certificates only, so the pair reads as a period effect and is not one. Computed
on all four populations:

| population | certificates | flag readable | missing |
|---|---:|---:|---:|
| all heat-pump certificates 2012-2026 | 378,981 | 162,374 | 57.16% |
| all heat-pump certificates in the BUS window | 180,119 | 76,159 | 57.72% |
| BUS-window retrofit heat-pump certificates | 82,691 | 76,157 | 7.90% |
| BUS-window new-dwelling heat-pump certificates | 97,428 | 2 | 100.00% |

The missingness is a new-dwelling artefact, not a period effect: within the window the
flag is readable on 2 of 97,428 new-dwelling certificates against 76,157 of 82,691
retrofit ones. Sections 3.4 and 6.5 now give the comparable pair, 57.2 per cent against
57.7 per cent, and then state separately that on the retrofit population the paper
actually measures the flag is missing on 7.9 per cent.

## Claims withdrawn

Withdrawal is the honest outcome for these six, and they are listed here rather than left
to be inferred from the revised text. Each is a statement the draft made that the
recomputation shows to be false, and none of them appears anywhere in the revised
manuscript except where the withdrawal itself is recorded. The Red-team corrections
section of `RESULTS.md` classifies the first two as withdrawn outright, because they were
substantive claims about the world; the remaining four are statements superseded by a
better measurement of the same thing. Both categories are withdrawals and are listed
together here, since the distinction affects why a statement was removed and not whether
it was.

WITHDRAWN CLAIM, listed here as withdrawn:
1. That the ECO concentration index of -0.2484 is an order of magnitude larger in
   absolute value than anything measured for heat pumps. False against every heat-pump
   index in the paper except its own near-zero aggregate; the true multiples are 1.40 to
   2.30 against the substantial gradients and 4.33 at the widest against any individual
   heat-pump population.

2. That the two C_value intervals arise from the headline and attack scripts running on
   different LSOA frames, 32,834 areas against 32,843. False; all nine extra areas carry
   zero adoptions and 0.019 per cent of households and move the point estimate by 5e-05.
   The cause is Monte Carlo error at B = 1,000.

WITHDRAWN CLAIM, listed here as withdrawn:
3. The Stage-0 substring subtype counts, 342,027 air source and 32,849 ground source, as
   the paper's heat-pump subtype breakdown. They are non-exclusive counters that do not
   sum to the 378,981 register total. Superseded by the exclusive partition of 341,657,
   32,753, 2,738, 431 and 1,402.

4. The 56.82 per cent LSOA-majority rural share as the like-for-like comparator against
   DESNZ table 1.5, and the external reweighting built on it, which gave C_IMD = -0.0028,
   C_value = +0.1359 and a 14.9 per cent fall. Superseded by the property-level flag,
   which gives 57.94 per cent, C_IMD = -0.0067, C_value = +0.1323 and a 17.1 per cent
   fall.

5. The abstract's attribution of the standardised value index of +0.0318 to a model on
   mains-gas prevalence and rural share. That model returns +0.0157; +0.0318 is the
   five-covariate model.

6. Section 4.4's statement that the bootstrap is applied to the standardised index exactly
   as it is applied to the raw index. The Poisson fit is held fixed, so the standardised
   intervals are conditional on the model and propagate no coefficient uncertainty.

Two further numeric statements are corrected rather than withdrawn, because in each case
the figure was right and its pairing was wrong: the value interval quoted in the abstract
and conclusion, now +0.1377 to +0.1781, and the switcher on-gas share, now 28.68 per cent
over all 31,165 switchers with 28.79 per cent over the readable subset reported alongside
it.

For completeness, and because it belongs in the same list even though it predates this
round, Section 2.1 continues to record the four framing claims dropped at the novelty
gate: that this is the first census-scale property-level measurement of GB heat-pump
diffusion; that this is the first subsidy-incidence quantification for the scheme; that
distributional monitoring of the scheme does not exist publicly; and any description of
the measured index as the audited incidence of scheme expenditure.

## Where the review was wrong

Three findings were re-tested and did not hold in the form the verifier put them, and the
record should show that as clearly as it shows the withdrawals. In two of the three the
verifier had correctly spotted that something in the paper did not add up; what it got
wrong was the diagnosis, and acting on the diagnosis rather than on the recomputation
would have introduced an error.

### The conditional bootstrap intervals are not too narrow

The verifier was right that `standardised()` holds the Poisson fit fixed, and that finding
is accepted in full under C8 above. It then inferred that the reported standardised
intervals must therefore be too narrow, since they omit a source of uncertainty. That
inference is wrong, and it is wrong in the direction that matters. A full bootstrap
refitting the model inside every replicate, B = 1,000 at SEED = 0, gives narrower
intervals in all seven specifications, because a refitted expectation absorbs part of the
resampling variation in the observed counts:

| covariates | index | conditional 95% CI | full 95% CI | width ratio |
|---|---|---|---|---:|
| gas share, rural share | C_IMD* | -0.0368 to +0.0005 | -0.0355 to -0.0009 | 0.93 |
| gas share, gas share squared, rural share | C_IMD* | -0.0373 to -0.0003 | -0.0360 to -0.0020 | 0.92 |
| gas flag share, rural share | C_IMD* | -0.0349 to +0.0029 | -0.0326 to +0.0009 | 0.89 |
| five covariates | C_IMD* | -0.0408 to -0.0043 | -0.0377 to -0.0083 | 0.81 |
| gas share, rural share | C_value* | -0.0039 to +0.0350 | -0.0032 to +0.0337 | 0.95 |
| gas flag share, rural share | C_value* | -0.0086 to +0.0293 | -0.0077 to +0.0294 | 0.98 |
| five covariates | C_value* | +0.0121 to +0.0506 | +0.0175 to +0.0453 | 0.72 |

Every point estimate is unchanged to four decimal places. The conditional intervals are
therefore the conservative ones and are retained everywhere in the paper, with Table 7b
reporting both so that the reader can see the choice rather than take it on trust. One
verbal statement depends on it: under the conditional bootstrap two of the four
standardised deprivation intervals exclude zero, under the full bootstrap three do,
because the interval for C_IMD* on gas share and rural share tightens from one that just
spans zero to one that just excludes it. The conditional reading is the one the paper
states, and the difference is flagged in Section 5.3 rather than left in a table. Nothing
in the value arm changes sign or significance.

### Neither switcher denominator was miscomputed

The verifier read 31,047 against 31,165 as an internal contradiction implying that one of
the two figures was wrong. Both are correct, on different denominators, and the
recomputation confirms the arithmetic that makes them consistent: all 8,938 on-gas
switchers have a readable prior main fuel, so the 118 switchers without one enter the
larger denominator and cannot be on gas, and 8,938 over 31,165 and 8,938 over 31,047 are
both legitimate shares of a well-defined population. The defect was in the paper pairing a
count from one denominator with a percentage from the other inside a single sentence, and
that is what has been fixed. No number was recomputed as a result.

### Neither lodgement count was miscomputed either

The same applies to 83,378 against 82,691 and to 1.046 against 0.946. The verifier treated
these as arithmetic errors. Both counts are correct, they reconcile exactly through the
778 pre-window lodgements removed and the 91 window lodgements without a local authority
code added back, and 1.046 and 0.946 are ratios of lodgements and of properties
respectively over the same 79,704 redemptions. The defect was presentational, and the
remedy is the reconciliation table now given in Section 5.5 rather than a change to any
figure.

## Standing

Both referees judged the paper to need major revision, and the verifier returned
CLAIM_FAILS on the draft as a whole. Six claims are withdrawn as a result, one of them a
comparison the draft leaned on three times, and seven further numbers have been tied back
to the artefacts they came from.

What did not change is the substance. The deprivation index is still +0.0173 with a 95 per
cent bootstrap interval of -0.0005 to +0.0357 and a minimum detectable effect of 0.0255 on
69,259 adoptions across 32,844 English LSOAs. The value index is still +0.1596 and still
loses between 80 and 93 per cent of its magnitude under standardisation on covariates that
describe the physical suitability of the dwelling stock. The Simpson reversal, the tenure
cancellation of +0.1235 against -0.1243, the pro-deprived lodgement-propensity gradient of
-0.0884 and the 24.0 per cent false-positive floor on the detector are all unaltered. Two
of the corrections, the property-level rural comparator and the wider value interval, leave
the paper's own arguments marginally better supported than the version the referees read.

We note that the paper's central claim is that a summary index computed over a
population, a register and a ranking variable that do not line up will produce a number
that does not mean what it appears to mean. The largest error found in this round was a
comparison in which the paper made exactly that mistake against its own table. It is
recorded here, and in the manuscript, in that form.
